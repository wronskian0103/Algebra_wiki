# Algebra I lecture slide corrections

Page numbers refer to the PDF pages. The topic numbers on the slides differ from the wiki section numbers after the additional topics lecture.

## Groups

| Lecture and PDF page | Corrected reading |
| --- | --- |
| 12.5. Q&A, question 1, p. 2 (`12.5-QnA.pdf`) | In the minimal-counterexample proof of Sylow existence, a noncentral element with conjugacy class of size prime to $p$ would have a proper centralizer whose order contains the full $p$-part of $\lvert G\rvert$. A Sylow $p$-subgroup **of that centralizer** would be a Sylow $p$-subgroup of $G$. The centralizer itself may have order divisible by other primes. |
| 22. Free groups, p. 8 (`22-free-groups.pdf`) | The normal closure of a set of commutators lies in the commutator subgroup. Taking all pairwise commutators of the generators gives equality. For example, imposing only $[x,y]=1$ on the free group on $x,y,z$ still allows a surjection onto the free group on $x,z$ by sending $y$ to the identity. |
| 23. Coproduct of groups, p. 7 (`23-coproduct-of-groups.pdf`) | For an index-$k$ subgroup of a free group of rank $n$, the covering graph has $k$ vertices and $nk$ edges. A spanning tree uses $k-1$ edges, leaving $nk-k+1$ free generators. |

## Rings and fields

| Lecture and PDF page | Corrected reading |
| --- | --- |
| 25. Monoid rings, p. 5 (`25-monoid-rings.pdf`) | The free commutative monoid on $X$ consists of finitely supported functions $X\to\mathbb N_0$. A monomial has only finitely many factors, even when $X$ is infinite. |
| 26. Some topics, p. 2 (`26-some-topics.pdf`) | Thompson's question about a conjugacy class $C$ satisfying $C^2=G$ concerns finite **nonabelian** simple groups. In a cyclic group of prime order every conjugacy class and its square are singletons. |
| 26. Some topics, p. 4 (`26-some-topics.pdf`) | The trivial units of a group algebra $k[\Gamma]$ are the elements $cg$ with $c\in k^\times$ and $g\in\Gamma$. The unit conjecture predicted that these exhaust the units for torsion-free $\Gamma$. Gardam found a counterexample over $\mathbb F_2$. [Original paper](https://arxiv.org/abs/2102.11818) |
| 27. Localization, p. 6 (`27-localization.pdf`) | The projection $A\times B\to A$ inverts the idempotent $e=(1,0)$. Use its powers as denominators. Inverting every element of the ideal $(e)$ would invert zero. For the total quotient ring of a nonzero commutative ring use the non-zero-divisors, meaning elements whose multiplication map is injective. |
| 30. Factorization, pp. 5–6 (`30-factorization-noetherian-property.pdf`) | The factorization assertions concern a Noetherian **domain** and its nonzero nonunits. In $k\times k$, every nonunit with nonzero first coordinate is a unit multiple of $e=(1,0)$ and factors into two nonunits since $e^2=e$. Thus $e$ has no factorization into irreducibles under the stated definition. |
| 31. UFD and PID, pp. 5–6 (`31-UFD-PID.pdf`) | For the examples on these slides, take Euclidean functions with values in the nonnegative integers. On nonzero polynomials over a field, degree takes the value zero on constants. On the Gaussian integers, use the integer norm $N(a+bi)=a^2+b^2$. |
| 38. Algebraically closed fields, p. 3 (`38-algebraically-closed-fields.pdf`) | For a nonconstant complex polynomial, $\lvert f(z)\rvert\to\infty$ as $\lvert z\rvert\to\infty$. If $f$ had no zero, $1/f$ would be entire and bounded, hence constant by Liouville's theorem. Over $\mathbb R$ the irreducible polynomials have degree **one or two**. |
| 42. Primitive element theorem, p. 6 (`42-primitive-element-theorem.pdf`) | If $k'$ is generated over the base by the coefficients of the minimal polynomial $g_E$ of $\alpha$ over $E$, then $[K:E]=\deg(g_E)=[K:k']$. Indeed $g_E$ is still irreducible over $k'\subseteq E$ and $k'(\alpha)=K$. The tower law now gives $E=k'$. |
| 43. Finite fields, p. 8 (`43-finite-fields.pdf`) | For a generator $\alpha$ of $\mathbb F_{q^m}^\times$, the equality $\sigma_q^i(\alpha)=\alpha$ holds exactly when $q^m-1$ divides $q^i-1$, since $\sigma_q^i(\alpha)=\alpha^{q^i}$. |
| 46. More on Galois extensions, p. 9 (`46-more-one-Galois-extensions.pdf`) | The discriminant of $X^3+aX+b$ is $-4a^3-27b^2$. The criterion distinguishing $A_3$ from $S_3$ by its square class assumes an irreducible **separable** cubic in characteristic different from two. |
| 49. Constructibility, p. 4 (`49-constructibility.pdf`) | For an odd prime $p$, the regular $p$-gon is constructible precisely when $p-1$ is a power of two, so $p=2^n+1$. The real coordinate is $\cos(2\pi/p)$. For $p=7$ its degree is three, ruling out a straightedge-and-compass construction. |

## Commutator survey

Kappe and Morse’s 2005 survey describes cases of the Ore conjecture that were open when it was written (printed p. 6, PDF p. 7). Liebeck, O’Brien, Shalev and Tiep proved the conjecture in 2010. Every element of a finite nonabelian simple group is a commutator. Survey, PDF p. 7 (`On_commutators_in_groups.pdf`) · [Published proof](https://ems.press/journals/jems/articles/3979)
