ALGEBRA — AN ENGLISH WIKI FOR ALGEBRA I AND II
Version 1.1.1 · 2026-12-01

OPEN THE WIKI
  Open index.html in this folder, or dist/index.html directly.
  No server, installation, or Internet connection is needed for reading.
  Keep the entire dist folder together: its scripts, assets, and source files
  are required. If using the ZIP, extract it before opening index.html.

COVERAGE
  84 topic pages in 8 chapters:
    Group Theory                         23 lecture sections
    Ring Theory                          11 topic pages
    Field Theory                         15 lecture sections
    Category Theory                       6 lecture sections
    Modules                              13 topic pages
    Tensor Products                       4 lecture sections
    Algebraic Equations                    8 lecture sections
    Further Topics                        4 supplement sections

  Includes the lecture sections from both courses and the two Algebra II
  supplementary manuscripts. Original English prose, formulas, statement numbering,
  and 125 diagrams are retained.
  Each topic has an English study guide, key points, keywords, and related
  links. Search, concept and statement indexes, course filters, bookmarks,
  reading status, proof folding, and a dark theme work across both courses.
  Underlined terms in the notes and guides link directly to definitions.
  The concept index and Definitions used here list provide the same links.

  Three editorial pages and Further explanations in existing topics have
  their own statement numbers, definition links, and TeX downloads.
  See history.md in the repository for release notes.

  Open Course materials from Sources & corrections for separate downloads of
  exercises and worked solutions, exam notes, slide errata, and the standalone
  Algebra I wiki. The materials index is at dist/materials/index.html in the
  repository and materials/index.html in the portable archive.

SOURCES AND EDITING
  Algebra I: 2025 Spring; Algebra II: 2025 Fall; SNU graduate courses.
  Lecture by Prof. Dohyeong Kim; notes by Juhyeok Choi.
  Supplementary notes: Juhyeok Choi.
  Copyright in the supplied source materials remains with their authors.

  source/ holds snapshots of the lecture manuscripts. The same files are
  available for download in dist/source/.
  Source labels distinguish overlapping numbering and supplementary versions.
  Supplementary notes are kept separately so their extra material is retained.
  The reference bibliography is included as source/algebra2/references.bib.

  Editorial corrections appear alongside the affected passages and in the
  Sources & corrections index. The Resultants study guide supplements the
  one-sentence source section with a determinant formula and an example. Empty proof blocks in the
  lecture notes are identified explicitly.
  Diagrams are reconstructed as HTML/SVG with expandable original TikZ source;
  spacing may differ from a TeX rendering.

  Bookmarks, theme, and reading status are saved in this browser only.
  The unified wiki uses separate storage from the earlier Algebra I wiki.

PROJECT FILES
  dist/         Finished, portable wiki
  web/          HTML, CSS, and JavaScript interface source
  source/       Original TeX source snapshots
  content/      English guides, cross-links, and correction notes (JSON)
  build_wiki.py TeX-to-wiki builder
  diagrams.py   Diagram renderer
  _work/        Validation scripts and reports

REBUILDING
  Requires Python 3.10+ and Pandoc. Reading the finished wiki needs neither.
  Run from the parent Algebra_Wiki folder:
    python Algebra/build_wiki.py
    python Algebra/validate.py
    python Algebra/test_definition_links.py
    python Algebra/_work/audit_diagrams.py
    node Algebra/validate_math.cjs
    node Algebra/_work/qa-app.cjs
    node Algebra/_work/qa-definition-links.cjs
    node Algebra/_work/qa-editorial.cjs

  Pandoc is found on PATH, from PANDOC_PATH, or from the existing Algebra I
  wiki's bundled converter. Formula QA uses the original wiki's MathJax
  development package by default; set MATHJAX_DIR to another mathjax-full/js
  directory if moving this project elsewhere. The reader's MathJax runtime
  is already bundled under dist/assets/ and is independent of those tools.

  Preserve source snapshots. Edit content metadata and editorial manuscripts,
  then rebuild. New sections
  also need guides and related links. Preserve source IDs to keep links stable.
  Refresh the portable archive with:
    python Algebra/package_local.py

VALIDATION
  Source coverage, numbering, all block anchors, internal links, diagram
  coverage, source hashes, and local assets are checked by validate.py.
  validate_math.cjs checks formulas with MathJax. _work/qa-app.cjs exercises
  routes and interactions using a DOM emulator; it is not a browser renderer.

LICENSE
  MathJax 3.2.2 is bundled under its Apache 2.0 license:
    dist/assets/mathjax/LICENSE
