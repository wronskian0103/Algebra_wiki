# 선형대수를 제외한 Algebra Wiki 보강 계획

- 작성일: 2026-10-27
- 기준: Algebra Wiki 1.0.0, 커밋 [c7be546](https://github.com/wronskian0103/Algebra_wiki/commit/c7be5465c00817d6aec7bdfb4732d5a6e892c832)
- 근거: [개념 충족도 점검 보고서](exam-coverage.html)
- 이번 산출물: 실제 페이지 반영 전에 검토할 **배치·집필·구현 계획**
- 향후 위키에 집필할 본문 언어: **영어**

이 문서는 1.0.0판을 기준으로 작성한 계획이다. 실제로 반영된 페이지와 보충 절은 [1.1.0 변경 기록](../history.md)에 정리되어 있다.

## 1. 권장 구성

**새 독립 페이지는 3개만 만들고, 나머지는 기존 절의 편집 보충 설명으로 배치한다.** 기존 8개 장을 유지하며, 강의 원문 81개 절의 번호·주소·내용은 보존한다.

| 새 페이지의 영문 제목 | 장과 읽기 순서 | 제안하는 고정 ID | 역할 |
| --- | --- | --- | --- |
| Formal Power Series Rings | Chapter 2 Ring Theory, [s30] 다음·[s31] 이전 | ed-formal-power-series | 역극한 소개를 가역원·order·아이디얼 분류와 연결 |
| Noetherian Modules and Surjective Endomorphisms | Chapter 5 Modules, [a2s09] 다음·[a2s10] 이전 | ed-noetherian-modules | 환의 ACC에서 일반 가군 이론과 Hopfian 성질로 확장 |
| Submodules of Free Modules over a PID | Chapter 5 Modules, [a2s15] 다음·[a2s16] 이전 | ed-free-pid-modules | 유한 rank 결과와 구별되는 임의 rank 정리 및 projective 가군의 자유성 |

이 배치에서는 원본 81개 절과 편집 보충 페이지 3개를 합쳐 **84개 주제 페이지**가 된다. Ring Theory는 10개에서 11개, Modules는 11개에서 13개가 되며 다른 장의 페이지 수는 그대로다. 페이지 안에 들어가는 보충 설명은 별도 주제 페이지 수에 포함하지 않는다.

Cohen 판정법과 일반형 Nakayama는 충분한 정의·정리·증명을 갖춘 보충 소절로 작성한다. 짧게 줄여 학습 가이드의 요약 문장에만 넣는 방식은 피한다. 독립 페이지를 늘리는 대신 현재 주제와 바로 이어 읽도록 한다.

### 기존 페이지 안에서의 표시 위치

기존 절의 새 본문은 **Source notes가 끝난 뒤, Related sections 앞의 “Further explanations” 영역**에 모은다. 원문과 구별되는 **Editorial supplement** 표시를 붙인다.

아래 표에 적은 원본 블록은 “이 설명을 읽기 전에 확인할 내용”이다. 원문 HTML의 중간을 잘라 새 정리를 끼워 넣는다는 뜻은 아니다. 각 보충 설명의 첫 문장에 해당 원본으로 가는 링크를 두고, Study guide와 On this page에서 보충 설명으로 바로 이동하게 한다.

- 정의·정리·증명은 기존 위키와 같은 블록과 접히는 증명 형식을 사용한다.
- 새 정리는 정리 색인에도 포함하고, 새 정의에는 용어 링크를 연결한다.
- 이미 있는 명제는 원문 링크를 사용한다. 같은 명제를 다른 페이지에서 반복 증명하지 않는다.
- 기출 번호와 문제별 대응표는 이 계획서와 Exams의 점검 보고서에 둔다. 위키에서는 일반 정리·설명·표준 예제로 서술한다.

## 2. 전체 배치표

| 계획 ID | 보강 내용 | 본문을 둘 위치 | 표시 형식 | 주된 관련 문항 |
| --- | --- | --- | --- | --- |
| N01 | Noetherian 가군·유한 생성 가군·Hopfian 성질 | 새 페이지 ed-noetherian-modules, Chapter 5 | 독립 편집 페이지 | R6(b), R10 |
| N02 | Cohen의 Noetherian 판정법 | [s29], Noetherian 동치 [s29--b002]/[s29--b003]와 연결 | Cohen's Criterion for Noetherian Rings 소절 | R6(a) |
| N03 | Jacobson radical·일반형 Nakayama | 정의는 [s27], 일반형 정리는 [a2s19] | 서로 연결된 두 보충 소절 | R2(a), R2(b) |
| N04 | 형식적 멱급수의 구체적 성질 | 새 페이지 ed-formal-power-series, Chapter 2 | 독립 편집 페이지 | R3, 2025-I Q3 |
| N05 | 임의 rank 자유 PID 가군의 부분가군 | 새 페이지 ed-free-pid-modules, Chapter 5 | 독립 편집 페이지 | 2025-II Q5 |
| N06 | 국소화의 아이디얼 대응·역원 첨가·PID/UFD 보존 | 대응과 역원 첨가는 [s28], 보존 정리는 [s30] | 두 페이지의 짧은 보충 소절 | R4(b), 2026-I Q2 |
| N07 | 단순 가군과 극대 왼쪽 아이디얼 | [a2s08], 동형정리 [a2s08--b009]와 연결 | Simple Modules and Maximal Left Ideals 소절 | 2024-II Q6 |
| N08 | 정규 가군의 direct summand와 멱등원 | [a2s09], splitting 정리 [a2s09--b016]과 연결 | Idempotents and Direct Summands 소절 | 2024-II Q4 |
| N09 | Center·class equation·Cauchy·core·가해성의 표준 따름정리 | [s05], [s07], [s08], [s13]에 분산 | 각 주제의 짧은 보충 소절·색인 보강 | G1, G2, G4-G8 |
| N10 | 아벨화의 보편성·자유곱·Ab/가군 pushout | 아벨화는 [s13], 자유곱은 [s23], pushout은 [a2s09] | 보편성을 비교하는 보충 소절 | 2025-I Q1-Q2 |
| N11 | 유한 생성 아벨군의 cancellation·character duality | 소거는 [s18], character와 evaluation은 [s20] | 따름정리와 구별 주석 | G3, G9 |
| N12 | Projective·injective·flat 가군의 폐쇄성 | Projective 텐서곱은 [a2s18], Hom과 flat 폐쇄성은 [a2s19] | 짧은 따름정리 묶음 | 2025-I Q5, 2026-I Q4 |
| N13 | Torsion과 colimit/limit | [a2s17], 기존 완비화 [s21--b009]와 연결 | Torsion under Colimits and Inverse Limits 소절 | 2025-II Q4, 2026-I Q5 |
| N14 | 다중 이차확대와 중간체 수 | 구성은 [s44], 수체의 상한은 [s41] | 예제와 짧은 따름정리 | 2024-II Q3 |
| N15 | 임의 대수적 확대의 분리성·순수 비분리성·고정체 | 정의는 [s40]/[s43], 고정체 결과는 [s45] | 유한 경우와 범위를 구별한 보충 소절 | 2025-I Q6 |
| N16 | Nilradical의 기존 정리·교정 증명으로 가는 연결 | [a2s29] | 기존 내용으로의 안내·색인 | R5 |
| N17 | 가정·관례·오기의 정리 | 관련 절의 정의·교정 노트, 기출 원문 해석은 Exams | 범위 주석·기존 교정 정돈 | 점검 보고서의 E 판정 문항 |

N01-N05를 핵심 공백 보강으로 먼저 집필한다. N06-N15는 이미 있는 이론의 연결·일반화·표준 응용을 정리하고, N16-N17은 중복 집필을 막고 정확한 가정으로 읽게 하는 안내·교정 작업이다.

## 3. 환·가군의 주요 공백: 무엇을 집필할 것인가

### N01. Noetherian Modules and Surjective Endomorphisms

**배치:** Chapter 5에서 [a2s09]의 몫·직합·완전열을 익힌 뒤, [a2s10]의 아벨 범주를 읽기 전의 새 페이지다. [s29]의 환 ACC와 연결한다.

본문은 다음 순서로 구성한다.

1. **Definition: Noetherian module.** 부분가군의 상승열이 안정된다는 정의. 임의의 단위원환 위 왼쪽 가군을 허용한다.
2. **Proposition: ACC and finite generation of submodules.** ACC와 모든 부분가군의 유한 생성성의 동치. 각 방향의 증명을 쓴다.
3. **Proposition: Submodules, quotients, and extensions.** 부분가군·몫가군·확장, 유한 직합에 대한 폐쇄성을 완전열로 정리한다.
4. **Theorem: Finitely generated modules over a left Noetherian ring.** 유한 생성 가군을 $R^n$의 몫으로 나타내어 증명한다.
5. **Lemma: Surjective endomorphisms are automorphisms.** $\ker f\subseteq\ker f^2\subseteq\cdots$의 안정화와 전사성을 결합한다. Hopfian이라는 용어도 정의한다.
6. **Corollary: A left Noetherian ring is directly finite.** $ab=1\Rightarrow ba=1$을 왼쪽 정규 가군의 오른쪽 곱셈으로 증명한다.

**연결과 중복 방지:**

- [a2s15--b005]는 PID 특수 경우로 남겨 두고 새 일반 정리로 링크한다.
- [a2s10--b008]의 유한 생성 가군 범주에 대한 주장에는 새 페이지를 선행 설명으로 연결한다. “Noetherian category”라는 원문의 표현은 “Noetherian ring”이라는 의도를 교정 노트로 명확히 한다.
- 무한 직합까지 Noetherian성을 보존한다고 쓰지 않는다.
- Hopfian의 역을 일반적으로 주장하지 않는다.
- $x\mapsto bx$를 왼쪽 $R$-선형이라고 잘못 쓰지 않는다. 사용할 사상은 $x\mapsto xb$다.

**새 페이지의 예시:** $R^n$과 유한 생성 quotient; 무한 자유 아벨군의 증가하는 부분가군 열. 특정 기출 문제의 전체 풀이 형식으로 만들지 않는다.

### N02. Cohen's Criterion for Noetherian Rings

**배치:** Chapter 2의 [s29]. 논리적으로는 Noetherian 동치 [s29--b002]/[s29--b003]를 읽은 뒤의 보강이며, factorization 내용과 구별된 보충 소절로 둔다.

**추가할 블록:**

- 정리: 가환 단위원환의 모든 소 아이디얼이 유한 생성이면 그 환은 Noetherian이다.
- 증명 준비: 유한 생성이 아닌 아이디얼들의 chain의 합집합도 유한 생성이 아님을 설명하고, Zorn을 적용한다.
- 핵심 보조논증: 유한 생성이 아닌 아이디얼 중 극대인 $I$는 소 아이디얼이어야 한다.
- 결정적 생성원 계산:
  \[
  I+(a)=(a,u_1,\ldots,u_r),\quad (I:a)=(v_1,\ldots,v_s)
  \quad\Longrightarrow\quad
  I=(u_1,\ldots,u_r,av_1,\ldots,av_s).
  \]
- 마지막 모순으로 정리를 완결한다.

**범위:** 가환환과 단위원을 명시한다. 정역이나 사전 Noetherian 가정을 넣지 않는다. 이 정리는 새 Noetherian 가군 페이지에 의존하지 않으므로 환론 절에서 독립적으로 읽을 수 있다.

### N03. The Jacobson Radical and Nakayama's Lemma

두 개의 짧은 보충 설명으로 나눈다. 정의와 일반 정리를 서로 다른 곳에 중복 작성하지 않는다.

**A. [s27] Local Rings: “The Jacobson Radical and Units”**

- $J(R)$을 모든 극대 아이디얼의 교집합으로 정의한다.
- $a\in J(R)$이면 $1-a$가 가역이라는 보조정리를 증명한다.
- 더 일반적으로 $\mathfrak a\subseteq J(R)$이면 $1+\mathfrak a$의 모든 원소가 가역임을 정리한다.
- 국소환에서는 $J(R)=\mathfrak m$임을 명시한다.
- 관련 원본은 극대 아이디얼·국소환 정의 [s27--b003]와 field quotient 설명 [s27--b006]이다.

**B. [a2s19]: “Nakayama's Lemma over the Jacobson Radical”**

- 기존 국소환 버전 [a2s19--b029]와 증명 [a2s19--b030]을 선행 링크로 사용한다.
- 가환 단위원환 $R$, 유한 생성 $M$, $\mathfrak a\subseteq J(R)$에 대해 $M=\mathfrak aM\Rightarrow M=0$을 진술한다.
- 생성원을 행렬로 쓰고 adjugate를 적용해 $\det(I-C)M=0$을 얻는다. $\det(I-C)\in1+\mathfrak a$의 가역성으로 마무리한다.
- $M=N+\mathfrak aM\Rightarrow M=N$을 $M/N$에 적용하는 따름정리로 작성한다.
- 국소환의 residue field 위 생성원 판정을 연결한다.

**주의:** Noetherian성이나 $N$의 유한 생성성은 필요하지 않다. 가군 $M$의 유한 생성 가정은 유지한다. 기존 국소환 정리를 새 정리처럼 두 번 증명하지 않는다.

### N04. Formal Power Series Rings

**배치:** Chapter 2에서 PID와 Euclidean domain [s30] 다음의 새 페이지다. 가역원·국소성·아이디얼 분류를 한 페이지에서 읽도록 한다. Chapter 1에 있는 역극한 소개 [s21--b017]는 이 페이지로 연결한다.

**본문 순서:**

1. 계수열과 convolution으로 $k[[t]]$를 정의하고, 유한 support인 부분환이 $k[t]$임을 설명한다.
2. 기존 $\varprojlim k[t]/(t^n)$ 표현과의 자연스러운 식별을 짧게 연결한다. 역극한의 보편성을 다시 전개하지 않는다.
3. 가역원 판정 $a_0\ne0$과 역원의 계수 재귀를 증명한다.
4. 0이 아닌 급수의 $\nu(f)$를 정의하고 $\nu(fg)=\nu(f)+\nu(g)$로 정역임을 확인한 뒤 $f=t^{\nu(f)}u$를 증명한다.
5. 극대 아이디얼이 $(t)$ 하나임을 보인다.
6. 모든 0이 아닌 아이디얼이 $(t^n)$임을 최소 order로 증명하여 PID임을 결론낸다.

**가정과 연결:**

- 기본 본문은 **체 $k$ 위**에서 쓴다. 일반 계수환에서도 같은 local/PID 결론이 자동 성립한다고 확장하지 않는다.
- $t$는 형식 변수이며 해석학적 수렴을 사용하지 않는다.
- [s25--b004]/[s25--b006]의 monoid ring·다항식 표현, [s27]의 국소환, [s30]의 PID를 선행 링크로 둔다.
- Discrete valuation의 용어를 덧붙이더라도, 이번 보강에 완비 이산부치체 이론 전체를 포함하지 않는다.

### N05. Submodules of Free Modules over a PID

**배치:** Chapter 5의 [a2s15] 다음 새 페이지. 원본의 유한 rank 정리 [a2s15--b003]와 [s18--b007]에는 일반화로 가는 링크를 둔다.

**집필 순서:**

1. **범위 비교:** 유한 rank 부분가군 정리, 임의 rank 부분가군 정리, 유한 생성 torsion-free 정리는 서로 다른 명제임을 먼저 표로 구별한다.
2. **정리:** 가환 PID $R$와 임의 집합 $I$에 대해 $\bigoplus_{i\in I}Re_i$의 모든 부분가군은 자유다.
3. **증명:** 기저를 well-order하고 $F_\alpha$, $N_\alpha=N\cap F_\alpha$를 만든다. 다음 좌표로의 사영 이미지가 0이 아닌 주 아이디얼이면 생성원의 lift를 택해 successor 단계에서 $N_{\alpha+1}=N_\alpha\oplus Rx_\alpha$로 분리한다. 이미지가 0이면 $N_{\alpha+1}=N_\alpha$다. Limit 단계는 유한 support를 사용한다.
4. **따름정리:** PID 위 모든 projective 가군은 자유다. [a2s12--b001]의 “자유 가군의 direct summand” 판정을 사용한다.
5. **아벨군 특수화:** $R=\mathbb Z$인 경우와 projective 아벨군을 연결한다.

**반드시 구별할 내용:**

- 자유 가군은 직합이며 임의 직적이 아니다.
- 모든 torsion-free 가군이 자유인 것은 아니다. $\mathbb Q$ over $\mathbb Z$를 짧게 언급한다.
- 유한 생성 가군의 invariant-factor 분류를 모든 가군으로 확대하지 않는다.
- 자유 가군들의 임의 증가 합집합이 자유라고 주장하지 않는다. 증명에서 만든 호환되는 좌표 분해가 중요하다.
- 통상적인 선택공리/well-order를 사용하는 증명임을 짧게 표시한다.

## 4. 기존 환·가군 절에 넣을 연결 정리

### N06. Localization: Ideals, Inverses, and Factorization

**[s28]에 둘 내용:**

- 가환 단위원환 $A$와 1을 포함하는 곱셈적 집합 $S$를 명시한다.
- “Extension and Contraction of Ideals”: $S^{-1}A$의 모든 아이디얼 $J$는 contraction의 extension임을 분수로 증명한다.
- 원래 환의 아이디얼 $I$에는 $S^{-1}I$를 contraction하면 saturation이 생긴다는 점을 설명한다. 원래 환의 모든 아이디얼과 일대일 대응한다고 쓰지 않는다.
- 기존 소 아이디얼 대응 [s28--b005]와 위의 모든 아이디얼 계산을 구별한다.
- “Localization by Adjoining an Inverse”: $A[y]/(fy-1)\cong A[f^{-1}]$를 [s26--b006]의 보편성으로 증명한다.

**[s30]에 둘 내용:**

- “Localizations of PIDs and UFDs”.
- PID 보존은 위의 모든 아이디얼 extension 계산을 사용한다.
- UFD 보존은 뒤집히는 소인자가 단위가 되고, 남은 소인자가 소수로 유지됨을 설명한다.
- 정역과 $0\notin S$를 명시한다. 국소화가 체가 되는 경우도 허용한다.
- UFD 정의 [s29--b007], 소수 원소 [s29--b009], Gauss [s32]로 연결한다.

구체적인 $\mathbb Z[x]$의 국소화는 표준 예제로 사용할 수 있지만, 기출의 개별 아이디얼 계산을 풀이집처럼 나열하지 않는다.

### N07. Simple Modules and Maximal Left Ideals

**배치:** [a2s08]의 보충 설명. 동형정리 [a2s08--b009]를 전제로 한다.

- Simple module은 0이 아닌 가군으로 정의한다.
- 임의의 단위원환과 단순 왼쪽 가군 $M$에서 $m\ne0$을 택하고 $R\to M$, $r\mapsto rm$을 사용해 $M\cong R/L$을 보인다.
- $L$은 극대 **왼쪽** 아이디얼이며, 역방향도 증명한다.
- 가환환에서는 극대 아이디얼로 동형류를 분류할 수 있음을 annihilator로 설명한다.
- 짧은 예: 대수적으로 닫힌 체 $k$에 대해 $k[t,t^{-1}]$의 단순 가군은 $a\in k^\times$에서의 evaluation으로 얻어진다. [s28]의 국소화와 $k[t]$의 인수분해로 설명한다.

비가환환에서는 $R/L$을 항상 quotient ring으로 쓰지 않고 왼쪽 가군의 quotient로 쓴다. 서로 다른 극대 왼쪽 아이디얼이 언제나 서로 다른 단순 가군 동형류를 준다고 주장하지 않는다.

### N08. Idempotents and Direct Summands of the Regular Module

**배치:** [a2s09], splitting 판정 [a2s09--b016]과 그 증명에 연결한다. 멱등원의 정의는 [s24--b004]를 재사용한다.

- 왼쪽 $R$-선형 projection $p:R\to R$에 대해 $e=p(1)$, $p(r)=re$를 쓴다.
- $e^2=e$, $\operatorname{im}p=Re$, $\ker p=R(1-e)$를 증명한다.
- 역방향과 유한 개 direct summand에 대응하는 직교 멱등원 분해를 정리한다.
- **부분가군의 projectivity와 그 포함사상의 splitting은 다르다**는 주석을 둔다. $2\mathbb Z\subset\mathbb Z$를 간단한 반례로 사용한다.
- [s24]의 환의 곱 분해와 연결하되, 그때는 central idempotent 조건이 필요함을 분명히 한다. 오른쪽 정규 가군에서는 $eR$가 나타남도 구별한다.

2024-II Q4(a)의 잘못된 명제를 새 정리로 집어넣지 않는다. 위키에는 올바른 일반 정리와 개념 구별을 싣고, 기출 문장의 문제는 Exams 보고서에 남긴다.

### N12. Closure Properties of Projective, Injective, and Flat Modules

**이 묶음 전체에서 $R$은 가환 단위원환으로 가정한다.** 텐서곱과 $\operatorname{Hom}_R$에 주는 $R$-가군 구조가 이 가정에 의존함을 먼저 표시한다.

**[a2s18] Tensor-Hom adjunction의 보충:**

- Projective 가군 두 개의 텐서곱은 projective라는 따름정리.
- [a2s12--b001]과 [a2s18--b011]로 증명한다. 두 Hom 완전함수의 합성과 adjunction을 사용한다.

**[a2s19] flat 가군의 보충:**

- Flat 가군의 텐서곱과 직합이 flat임을 tensor associativity·직합 분배와 완전성으로 증명한다.
- 가환 단위원환을 가정하고, 유한 생성 가정을 불필요하게 넣지 않는다.
- Kernel의 flatness는 이미 [a2s19--b015]에 있으므로 재증명하지 않고, 자유 가군에서 flat 가군으로 가는 전사의 kernel이라는 따름정리만 연결한다.
- 임의 직적도 flat이라고 확장하지 않는다.
- 그 뒤 projective $P$와 injective $I$에 대해 $\operatorname{Hom}_R(P,I)$가 injective라는 따름정리를 둔다. [a2s19--b006]의 projective ⇒ flat과 [a2s13--b001], [a2s18--b011]을 연결한다. Flatness를 배운 뒤 읽도록 이 위치를 선택하며, 별도 homological algebra 장을 만들지 않는다.

표시 순서는 [a2s19]에서 flatness 관련 보충을 먼저, N03의 일반형 Nakayama를 그 뒤에 둔다.

### N13. Torsion under Colimits and Inverse Limits

**배치:** [a2s17]의 direct sum/quotient와 inverse limit 구성 [a2s17--b010]에 연결한 보충 소절.

- 가환 정역 위 torsion 가군의 직합과 quotient가 torsion임을 증명한다.
- 따라서 일반적인 colimit도 torsion임을 정리한다. Directed system에서는 한 단계의 대표원소를 쓰는 더 짧은 설명도 덧붙인다.
- 유한 개 소멸자의 곱이 0이 아니라는 데 정역 가정이 쓰임을 명시한다.
- Inverse limit에는 같은 결론이 성립하지 않는다는 예로 기존 $\mathbb Z_p=\varprojlim\mathbb Z/p^n\mathbb Z$ [s21--b009]를 사용한다.
- 호환 원소 $(1\bmod p^n)_n$의 위수가 무한임을 설명한다.

기존 완비화 정의는 반복하지 않는다. Inverse limit의 완전성이나 derived limit 이론으로 범위를 넓히지 않는다.

## 5. 군론·보편성·체론의 배치

### N09. Finite Group Actions: Named Consequences

| 기존 절 | 보충 소절의 영문 제목 | 넣을 내용과 증명 방향 |
| --- | --- | --- |
| [s05], 특히 [s05--b011] | Coset Actions and the Core of a Subgroup | $\operatorname{core}_G(H)$의 교집합 표현, 잉여류 작용의 kernel, 최대 정규부분군 성질을 연결. 유한 index의 factorial bound와 최소 소인수 index의 정규성 |
| [s07] | Centers, Centralizers, and the Class Equation | 중심·중심화군을 독립된 정의로 찾기 쉽게 정리하고, 켤레작용의 안정자에서 class equation 유도. 계수 공식은 유한 군에 한정 |
| [s08] | The Center of a Finite p-Group | 비자명한 유한 $p$-군의 중심 정리를 class equation으로 증명 |
| [s08], [s08--b007]과 연결 | Cauchy's Theorem | Sylow 존재를 사용해 일반 Cauchy를 얻는 짧은 증명. 이 보충 증명을 Sylow 존재 증명의 전제로 다시 사용하지 않기 |
| [s13] | Solvability and Extensions | 가해 정규부분군과 가해 몫으로부터 전체 군의 가해성을 derived series 또는 series lifting으로 증명 |

$G/Z(G)$가 순환이면 $G$는 아벨이라는 따름정리는 [s07]에 둔다. 중심·core의 정의는 임의 군에 가능하지만, class equation의 위수 계산과 최소 소인수 논증은 유한 군이라는 범위를 분명히 한다.

기존 증명 안에 있는 정의와 결과를 새로 발견한 것처럼 중복 집필하지 않는다. 독립적인 표제어·정리·정의 목적지를 제공하는 것이 이 묶음의 주목적이다.

### N10. Abelianization, Free Products, and Pushouts

세 위치로 역할을 나눈다.

1. **[s13]: “Abelianization and Its Universal Property”.** Commutator quotient와 아벨 몫을 주는 정규부분군들의 교집합이라는 정의가 같음을 짧게 설명한다. [s13--b006]을 대표 정리로 유지한다.
2. **[s23]: “Abelianization of Free Products”.** 임의 아벨군으로 가는 사상의 보편성을 비교하여 자유곱의 아벨화와 직합을 연결한다.
3. **[a2s09]: “Pushouts of Abelian Groups and Modules”.** 공통 정의역을 갖는 두 사상 $f_i:M\to M_i$에 대해
   \[
   (M_1\oplus M_2)/\operatorname{im}(f_1,-f_2)
   \]
   를 구성하고 pushout의 존재·유일성을 증명한다. 아벨군은 $R=\mathbb Z$인 특수 경우로 제시한다.

Pushout의 구체적 계산은 가군·직합·몫이 모두 소개된 [a2s09]를 대표 위치로 선택한다. Chapter 4의 [a2s06]에는 이 보충으로 가는 짧은 링크만 두고 같은 증명을 반복하지 않는다. [s23--b005]에서도 Ab/가군의 계산을 보려면 이곳으로 이동하도록 한다.

일반 왼쪽 가군의 pushout에는 환의 가환성이나 $f_i$의 단사성이 필요하지 않다. 전체 adjoint-colimit 정리를 먼저 배워야만 이해할 수 있도록 구성하지 않는다.

### N11. Cancellation and Character Duality

**[s18]: “Cancellation for Finitely Generated Abelian Groups”**

- 유한 생성 가정 아래 자유 rank와 각 소수 거듭제곱 순환 인자의 중복도를 비교하는 증명을 쓴다.
- [s18--b010], [s18--b012], [s19]를 연결한다.
- Invariant-factor 목록을 단순히 이어 붙인 뒤 항별로 소거하는 설명은 피한다.
- 임의 아벨군이나 임의 환 위 projective 가군에 대한 cancellation을 주장하지 않는다.

**[s20]: “Character Groups, Self-Duality, and Evaluation”**

- 유한 순환군의 character와 유한 직합으로 유한 아벨군의 자기쌍대성을 설명한다.
- 일반 군의 1차원 character는 아벨화를 통해 인수분해한다는 짧은 따름정리를 [s13]에 연결한다.
- **유한 아벨군 $G$에 대해** $G\cong\widehat G$의 비표준적 동형과 $G\cong\widehat{\widehat G}$의 표준 evaluation 동형을 구별한다.
- $\mathbb C^\times$를 쓰는 표기와 기존 $\mathbb Q/\mathbb Z$ 표기의 유한 character에 대한 관계를 설명한다.

일반 기약표현·character table·Maschke/Schur 정리는 이번 집필 범위에 넣지 않는다.

### N14. Multiquadratic Extensions and Intermediate Fields

**[s44], 기존 예 [s44--b013]의 보충:**

- 표수 $\ne2$인 체의 square class와 독립성을 필요한 만큼 정의한다.
- 독립적인 square class $a_1,\ldots,a_m$에 대해 monomial basis와 차수 $2^m$을 먼저 증명한다.
- 각 제곱근의 독립적인 부호변환으로 Galois 군 $(C_2)^m$을 얻는다.
- 유리수체에서는 서로 다른 소수들의 square-class 독립성을 소인수 지수의 홀짝으로 설명한다.
- [s45--b001]에 연결하여 중간체를 해석한다. $m\ge2$일 때 이차 중간체 $2^m-1$개와 양 끝의 두 체로 적어도 $2^m+1$개임을 설명한다.

**[s41]: “A Bound on Intermediate Fields of a Number Field”**

[s41--b009]의 단순 확대 상한과 [s41--b011]의 원시원 정리를 연결하는 짧은 따름정리만 추가한다. 이미 있는 $2^n$ 상한을 다시 증명하거나, 필요하지 않은 정규폐포 차수 계산을 새 필수 개념으로 넣지 않는다.

### N15. Beyond Finite Algebraic Extensions

정의와 결과를 현재 체론의 세 절에 나누어 둔다.

| 위치 | 보충 제목 | 내용 |
| --- | --- | --- |
| [s40], 원소의 분리성 [s40--b008]과 유한 확대 정의 [s40--b012] 연결 | Separable Algebraic Extensions | 임의 대수적 확대의 각 원소가 분리적이라는 일반 정의. 유한 경우 embedding count 정의와의 관계 |
| [s43], [s43--b008]/[s43--b009] 연결 | Purely Inseparable Algebraic Extensions | 표수 $p>0$의 원소별 $p$-거듭제곱 조건과 켤레의 유일성. 표수 0에서는 자명 확대만 해당 |
| [s45], 유한군 Artin 정리 [s45--b013]과 범위 구별 | Fixed Fields of Algebraic Normal Extensions | 대수적 정규 확대 $K/k$와 $G=\operatorname{Aut}(K/k)$에 대해 $K/K^G$의 분리성과 $K^G/k$의 순수 비분리성 |

**고정체 정리의 증명 계획:**

- 각 원소의 $G$-orbit이 유한함을 대수성에서 얻는다.
- 서로 다른 orbit 원소로 만든 다항식의 계수가 $K^G$에 속하고 중근이 없음을 보인다.
- [s37--b012]와 [s39--b002]의 embedding extension·정규성을 사용해 고정 원소의 $k$-켤레가 하나뿐임을 보인다.
- 기약다항식의 도함수와 $p$-거듭제곱 대입으로 순수 비분리성을 결론낸다.

무한 군 $G$에 유한군 Artin 정리의 차수 공식을 그대로 적용하지 않는다. 무한 확대의 비분리차수를 무한 cardinal의 나눗셈으로 정의하지 않는다. 기존 유한 버전의 정의·정리를 유지하면서 일반 정의의 적용 범위를 명확히 한다.

## 6. 이미 있는 내용과 가정·오기의 처리

### N16. Nilradical은 새로 만들지 않는다

[a2s29--b001]의 정의, [a2s29--b002]의 일반 radical 정리, 기존 교정 노트의 국소화 증명으로 충족된다.

향후 변경은 학습 가이드·정리 색인·용어 링크에서 이 정리와 교정 증명을 쉽게 찾게 하는 정도다. Nilradical라는 이름 때문에 새로운 독립 페이지나 중복 증명을 만들지 않는다.

### N17. 추가할 수학과 구별할 주석

| 대상 | 위키에서 할 일 | Exams에 남길 내용 |
| --- | --- | --- |
| [s10--b001]의 Sylow 문장 | “order dividing p” 오기를 기존 교정 방식으로 설명 | 새 이론의 누락으로 분류하지 않음 |
| [a2s10--b008] | Noetherian ring에 대한 의도와 일반 가군 증명을 N01에 연결 | 원문 용어·빈 증명 때문에 일반 정리를 오해하지 않도록 표시 |
| [s39]의 normal extension | N15에서 대수적 확대라는 범위를 명시 | 유한 확대라고 임의로 제한하지 않기 |
| [a2s22]의 lying-over | 이미 있는 kernel 조건 교정으로 연결 | 새 going-up 이론 전체가 필요한 문항으로 확대하지 않기 |
| Projective 부분가군과 direct summand | N08의 올바른 정리와 $2\mathbb Z$ 반례 | 2024-II Q4(a)의 원문이 거짓이라는 검토 유지 |
| Simple module·$p$-군·injective/projective 예시 | 정의와 정리에 0 제외·유한성·비자명성의 정확한 조건 표시 | G5, R7(b) 등의 원문 가정 검토 유지 |
| Ring homomorphism | 기존 1 보존 관례를 눈에 띄게 연결 | 2025-II Q2의 관례별 해석 |
| Tensor-Hom | 가환환 또는 적절한 bimodule 조건 명시 | R8의 생략된 관례 |
| $S_n$의 Galois 실현 | 기존 유한군 고정체 구성으로 안내 | F10의 밑체 양화 문제; 일반 inverse Galois 문제를 새 필수 범위로 넣지 않음 |

이미 등록된 교정 노트는 중복 추가하지 않는다. 강의 원본 TeX의 문장을 조용히 고쳐 출처를 바꾸는 대신, 기존 위키의 원문·교정 구분을 유지한다.

**R9(c), F11의 실근 개수:** 해당 절 [s33]/[s47]의 짧은 선행 지식 주석으로 중간값정리·Rolle/미분의 사용을 안내할 수 있다. 해석학 장이나 별도의 기출 풀이 페이지는 만들지 않는다. 선형대수 주제는 이 계획의 집필·구현 범위에서 모두 제외한다.

## 7. 페이지와 정의 링크에 반영하는 방법

### 7.1. 원문과 편집 원고를 분리한다

권장하는 추가 파일의 구성을 다음처럼 잡는다. 모두 **향후 구현 대상**이며, 이번 계획 작성 단계에서 생성하는 위키 파일은 아니다.

- content/editorial/manifest.json: 새 페이지와 기존 절의 보충 설명 배치·고정 ID·출처·원고 경로.
- content/editorial/pages/formal-power-series.tex
- content/editorial/pages/noetherian-modules.tex
- content/editorial/pages/free-pid-modules.tex
- content/editorial/insets/s29/cohen-criterion.tex
- content/editorial/insets/s27/jacobson-radical.tex
- content/editorial/insets/a2s19/general-nakayama.tex
- content/editorial/insets/각-호스트-절-ID/각-보충-주제.tex: 나머지 소절도 같은 규칙으로 분리.
- content/definition-terms-editorial.json: 새 정의의 대표 용어·별칭·목적지.

본문 변환에는 기존 Pandoc·수식·정리·증명 장식을 재사용한다. 별도 편집 원고를 원래 강의노트 작성자의 원문으로 표시하지 않는다. 새 페이지의 본문 제목은 Editorial notes로 두고, 기존 페이지의 보충은 Further explanations로 구분한다.

현재 content 폴더의 JSON 메타데이터는 **이미 있는 절을 보완할 뿐 새 절을 생성하지 않는다.** 따라서 실제 구현 시에는 manifest를 읽어 3개 새 절을 만들고, 기존 절에 편집 보충을 붙이는 builder 확장이 필요하다. Manifest를 content의 하위 폴더에 두어 기존 메타데이터 로더와 섞이지 않게 한다.

페이지 내 원고는 **한 파일당 한 호스트·한 보충 주제**로 작성한다. Manifest에는 각 항목의 고정 ID, 호스트 절, 원고 경로, 호스트 안의 표시 순서, 선행 원본 블록을 지정한다. 한 묶음 원고를 여러 절에 통째로 반복 삽입하지 않는다.

호스트의 원본 본문과 원본 블록은 유지하고, 편집 보충에는 별도의 editorialHtml·editorialBlocks를 둔다. 새 편집 블록마다 origin, sourceId, 원고 경로를 기록한다. 정의 로더와 정리 색인은 **블록의 출처를 우선** 사용해야 한다. 예를 들어 s29 안의 Cohen 정리를 원본 Algebra I 강의노트의 정리로 인용해서는 안 된다.

전체 본문·블록을 순회하는 공통 함수를 두어 정의 목적지, 정리 색인, 검색의 searchText, 앵커 검사, 링크 검사, 수식 검증이 편집 보충까지 읽도록 한다. 화면에만 새 설명이 표시되고 검색·검증에는 빠지는 구현을 막는다. 원본의 TeX 환경 수와 원본 블록 수를 비교하는 기존 검사는 별도로 유지한다.

### 7.2. 주소와 번호를 고정한다

- 기존 s01-s48, a2s01-a2s29, supp01-supp04의 ID와 모든 원본 블록 앵커를 유지한다.
- 새 절의 ID에는 절/블록 구분자인 이중 하이픈을 넣지 않는다.
- 새 페이지의 표시 번호는 E2.1, E5.1, E5.2 같은 편집 보충 번호로 분리한다. 원본의 절 번호를 뒤로 밀지 않는다.
- 예시 고정 앵커: ed-noetherian-modules--def-noetherian, ed-free-pid-modules--thm-submodule, s29--ed-cohen-theorem, s27--ed-jacobson-radical.
- 새 정의·정리의 ID도 명시적으로 정하고 공개 후 유지한다. 원고의 위쪽에 단락을 추가했다는 이유로 이미 공개된 편집 블록의 주소가 바뀌지 않게 한다.
- 새 페이지의 과목 맥락은 해당 장의 Algebra I/II를 따르되, 출처는 별도의 Editorial supplement로 표시한다. 실제 강의자료 4개와 편집 원고를 구별한다.

### 7.3. 용어의 대표 정의를 한 곳으로 정한다

대표 정의의 예정 위치는 다음과 같다.

| 용어 | 대표 위치 |
| --- | --- |
| Noetherian module, Hopfian module | ed-noetherian-modules |
| Jacobson radical | [s27]의 새 편집 정의 |
| Formal power series, order of a power series | ed-formal-power-series |
| Simple module, maximal left ideal | [a2s08]의 새 편집 정의 |
| Core of a subgroup | [s05]의 새 편집 정의 |
| Center, centralizer | [s07]의 정의 정돈 |
| Separable algebraic extension | [s40]의 일반 정의; finite separable extension은 기존 유한 버전으로 연결 |
| Purely inseparable algebraic extension | [s43]의 원소별 정의 |

같은 용어를 두 파일에 서로 다른 목적지로 중복 등록하지 않는다. 특히 Noetherian ring/module, finite/arbitrary algebraic extension처럼 뜻이나 범위가 다른 표현을 구분한다. 기존 링크의 목적지를 바꾸더라도 예전 앵커 자체는 남겨 외부 링크와 북마크가 깨지지 않게 한다.

새 블록을 만든 뒤 기존 definition linker를 전체 본문·학습 가이드·편집 보충에 실행한다. 검색·정의 색인·정리 색인에도 새 내용을 포함한다. 편집 블록의 정의를 원본 강의노트의 정리 번호나 출처로 잘못 인용하지 않도록 출처 표시도 확인한다.

### 7.4. 관련 링크와 읽기 흐름

- related 목록에는 현재 구조에 맞게 **절 ID만** 넣는다. 특정 정리로 가는 링크는 본문·가이드·선행 정리 안내에서 블록 앵커를 사용한다.
- 원본별로 해석되는 TeX 참조를 다른 출처의 정리에 그대로 사용하지 않는다. 교차 출처 링크는 명시적인 wiki 앵커로 연결한다.
- 새 세 페이지를 읽기 순서에 합친 뒤 Contents, 이전/다음, 검색, 북마크가 같은 순서를 따르게 한다.
- Further explanations는 On this page에 표시하고, 각 소절의 정의·정리까지 직접 이동할 수 있게 한다.
- 출처 페이지에는 편집 보충임을 명시하고 실제 편집 원고를 제공한다. content/editorial의 원고를 dist/editorial로 복사하고, 새 페이지·각 보충 소절에서 해당 원고를 내려받게 한다. 호스트의 원본 TeX 다운로드와 편집 원고의 다운로드를 구별한다. 원래 강의자료의 저자·강의자 표기는 그대로 둔다.

## 8. 의존성과 집필 순서

| 단계 | 먼저 확보할 내용 | 이 단계에서 작성할 항목 | 완료 기준 |
| --- | --- | --- | --- |
| 1 | 기존 정의·정리와 교정 노트 점검 | N17, N16 | 새 이론과 단순 오기·기존 내용의 재발견을 구별 |
| 2 | 환의 Noetherian성·소 아이디얼·극대 아이디얼 | N02, N03의 Jacobson 정의, N04, N06 | 각 정리의 가정과 독립적인 증명 경로 확정 |
| 3 | 가군의 몫·직합·완전열 | N01, N07, N08, N10의 pushout | 일반 환과 PID 특수 경우의 범위 구별 |
| 4 | 자유 가군·projective 판정·PID | N05, N03의 일반형 Nakayama | 임의 rank 증명 완결; determinant proof의 가환성·유한 생성 조건 확인 |
| 5 | Tensor-Hom·flatness·극한 | N12, N13 | 기존 정리를 인용하는 부분과 새 따름정리를 구별 |
| 6 | 기존 군 작용·유한 아벨군·유한 체론·embedding extension | N09, N10의 군론 부분, N11, N14, N15 | 반복 증명 없이 각 대표 위치로 연결 |
| 7 | 영어 원고와 고정 앵커 확정 | 전체 표시·용어 링크·검색/색인 | 수학 검토와 기술 검증을 통과한 로컬 미리보기 확보 |
| 8 | 실제 반영 작업 시 수행 | 생성물 갱신과 배포 | 검증한 원고와 배포된 파일이 일치 |

N01은 N02의 Cohen 판정법을 전제로 하지 않는다. N05는 유한 생성 분류를 무한 경우에 사용하는 것이 아니라 독립적인 좌표 filtration 증명이다. N15는 유한군 Artin 차수 공식을 무한 군에 적용하지 않는다. 이 세 의존성 오류를 집필 검토에서 특별히 확인한다.

## 9. 실제 반영 시의 검증 항목

### 수학 검토

- 새 정의·정리마다 가환성, 정역, 단위원, 유한성, 유한 생성, rank의 범위를 표시한다.
- 정리의 핵심 방향을 “표준적이다”로 생략하지 않는다. Cohen의 생성원 계산과 임의 rank의 successor/limit 단계를 완결한다.
- 기존 결과를 사용하는 곳에는 실제 블록으로 연결한다.
- 중복되는 예제의 최종 답을 나열하기보다 재사용할 수 있는 정리와 증명을 제공한다.

### 원본 보존과 표시

- 원래 TeX 4개 파일의 hash를 유지한다.
- 원본 81개 절·997개 블록의 존재와 앵커를 별도 회귀 검사한다.
- 편집 원고는 새 출처로 검증한다. 원본의 coverage 검사를 느슨하게 바꾸어 통과시키지 않는다.
- 원본과 편집 블록의 번호·정리 색인·출처를 구별한다.
- 문서 수·장별 개수·전체 통계의 고정 수치를 새 데이터에 맞추되, 원본 기준 검사는 유지한다.

### 기능과 배포

- 새 페이지 및 기존 절 안의 보충 앵커 직접 진입, 뒤로 가기, 반복 클릭, 접힌 증명 열기를 점검한다.
- 새 용어와 복수형·별칭의 정의 링크가 맞는 뜻으로 연결되는지 확인한다.
- 호스트 안의 편집 블록도 검색·정리 색인·정의 목적지·링크 검사·수식 검사에 모두 포함되는지 확인하고, 해당 블록의 출처가 Editorial supplement로 표시되는지 검사한다.
- 수식·기존 참조·검색·과목 필터·정리 색인·오프라인 자료를 검증한다.
- 수학·링크·수식 검증 후 로컬에서 다시 빌드하고, 실제 반영 단계에서는 생성된 dist까지 함께 갱신한다. GitHub Pages는 dist를 게시하므로 원고 파일만 바꾸는 것으로 끝내지 않는다.
- 영어 README의 페이지 수·기능 설명은 실제 반영이 완료된 내용에 맞추어 갱신한다. 현재 1.0.0 기준 점검 보고서는 기준 시점의 기록으로 보존하고, 보강 후 충족도는 별도로 확인한다.

## 10. 이번 계획의 경계

선형연산자·행렬 표준형·대각화·스펙트럼 정리는 포함하지 않는다. 일반 character table 이론, Resultants 보충, 무한 Galois topology, Ext/Tor, semisimple ring의 구조 분류도 이번 기출 공백을 메우기 위한 필수 항목으로 추가하지 않는다.

향후 실제 페이지의 내용은 영어로 작성하되, 기존의 Exercise/Solutions 절을 복원하지 않는다. 이 문서에는 어느 장·절에 어떤 정의·정리·증명을 둘지와 반영 절차를 정리했으며, **이번 단계에서 위키 본문이나 GitHub를 변경하지 않는다.**

[a2s06]: ../index.html#a2s06
[a2s08]: ../index.html#a2s08
[a2s08--b009]: ../index.html#a2s08--b009
[a2s09]: ../index.html#a2s09
[a2s09--b016]: ../index.html#a2s09--b016
[a2s10]: ../index.html#a2s10
[a2s10--b008]: ../index.html#a2s10--b008
[a2s12--b001]: ../index.html#a2s12--b001
[a2s13--b001]: ../index.html#a2s13--b001
[a2s15]: ../index.html#a2s15
[a2s15--b003]: ../index.html#a2s15--b003
[a2s15--b005]: ../index.html#a2s15--b005
[a2s16]: ../index.html#a2s16
[a2s17]: ../index.html#a2s17
[a2s17--b010]: ../index.html#a2s17--b010
[a2s18]: ../index.html#a2s18
[a2s18--b011]: ../index.html#a2s18--b011
[a2s19]: ../index.html#a2s19
[a2s19--b006]: ../index.html#a2s19--b006
[a2s19--b015]: ../index.html#a2s19--b015
[a2s19--b029]: ../index.html#a2s19--b029
[a2s19--b030]: ../index.html#a2s19--b030
[a2s22]: ../index.html#a2s22
[a2s29]: ../index.html#a2s29
[a2s29--b001]: ../index.html#a2s29--b001
[a2s29--b002]: ../index.html#a2s29--b002
[s05]: ../index.html#s05
[s05--b011]: ../index.html#s05--b011
[s07]: ../index.html#s07
[s08]: ../index.html#s08
[s08--b007]: ../index.html#s08--b007
[s10--b001]: ../index.html#s10--b001
[s13]: ../index.html#s13
[s13--b006]: ../index.html#s13--b006
[s18]: ../index.html#s18
[s18--b007]: ../index.html#s18--b007
[s18--b010]: ../index.html#s18--b010
[s18--b012]: ../index.html#s18--b012
[s19]: ../index.html#s19
[s20]: ../index.html#s20
[s21--b009]: ../index.html#s21--b009
[s21--b017]: ../index.html#s21--b017
[s23]: ../index.html#s23
[s23--b005]: ../index.html#s23--b005
[s24]: ../index.html#s24
[s24--b004]: ../index.html#s24--b004
[s25--b004]: ../index.html#s25--b004
[s25--b006]: ../index.html#s25--b006
[s26--b006]: ../index.html#s26--b006
[s27]: ../index.html#s27
[s27--b003]: ../index.html#s27--b003
[s27--b006]: ../index.html#s27--b006
[s28]: ../index.html#s28
[s28--b005]: ../index.html#s28--b005
[s29]: ../index.html#s29
[s29--b002]: ../index.html#s29--b002
[s29--b003]: ../index.html#s29--b003
[s29--b007]: ../index.html#s29--b007
[s29--b009]: ../index.html#s29--b009
[s30]: ../index.html#s30
[s31]: ../index.html#s31
[s32]: ../index.html#s32
[s33]: ../index.html#s33
[s37--b012]: ../index.html#s37--b012
[s39]: ../index.html#s39
[s39--b002]: ../index.html#s39--b002
[s40]: ../index.html#s40
[s40--b008]: ../index.html#s40--b008
[s40--b012]: ../index.html#s40--b012
[s41]: ../index.html#s41
[s41--b009]: ../index.html#s41--b009
[s41--b011]: ../index.html#s41--b011
[s43]: ../index.html#s43
[s43--b008]: ../index.html#s43--b008
[s43--b009]: ../index.html#s43--b009
[s44]: ../index.html#s44
[s44--b013]: ../index.html#s44--b013
[s45]: ../index.html#s45
[s45--b001]: ../index.html#s45--b001
[s45--b013]: ../index.html#s45--b013
[s47]: ../index.html#s47
