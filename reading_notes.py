"""Display editorial corrections at their source anchors and in statement previews."""
from collections import defaultdict
from html import escape, unescape
import re


def excerpt(text, references=None, limit=240):
    """Shorten plain text without leaking conversion tokens or cutting TeX in half."""
    if references:
        for key, link in references.items():
            if key in text:
                text = text.replace(key, unescape(re.sub('<[^>]+>', '', link)))
    text = re.sub(r'WIKIDIAGRAM\d+', '(diagram)', text)
    if len(text) <= limit:
        return text
    boundary = text.rfind(' ', 0, limit + 1)
    cut = boundary if boundary > 0 else limit
    for match in re.finditer(r'\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|\$[^$]+\$', text):
        if match.start() < cut < match.end():
            if match.end() - limit <= 100 or not text[:match.start()].strip():
                return text[:match.end()] + (' …' if match.end() < len(text) else '')
            return text[:match.start()].rstrip() + ' …'
    return text[:cut].rstrip() + ' …'


def correction_markup(text):
    # Protect math from the prose definition linker. MathJax handles the delimiters.
    return re.sub(r'\$[^$]+\$', lambda m: '<span class="math inline">' + m[0] + '</span>', escape(text))


def annotate_source(section, issues):
    """Keep the original passage available alongside the corrected reading."""
    notes = defaultdict(list)
    original = section['id'] + '--original'
    blocks = {b['id']: b for b in section['blocks']}
    for issue in issues:
        target = issue.get('target', original)
        if target != original and target not in blocks:
            raise ValueError('Unknown correction target: ' + target)
        notes[target].append(issue)

    for target, items in notes.items():
        paragraphs = ''.join('<p>' + correction_markup(i['correction']) + '</p><p>'
                             + correction_markup(i['reason']) + '</p>' for i in items)
        label = 'Editorial correction' if len(items) == 1 else 'Editorial corrections'
        panel = f'<aside class="source-correction" aria-label="{label}"><strong>{label}</strong>{paragraphs}</aside>'
        if target == original:
            section['html'] = panel + section['html']
            continue

        block = blocks[target]
        block['excerpt'] = excerpt('Correction · ' + ' '.join(i['correction'] for i in items))
        tag = 'details' if block['kind'] == 'proof' else 'section'
        at = section['html'].index('id="' + target + '"')
        end = section['html'].index('</summary>' if tag == 'details' else '</header>', at)
        end = section['html'].index('>', end) + 1
        if tag == 'details':
            section['html'] = section['html'][:at] + section['html'][at:end].replace(
                '<summary>Proof', '<summary>Proof · corrected reading', 1) + panel + section['html'][end:]
        else:
            section['html'] = section['html'][:end] + panel + section['html'][end:]
