# M4: exact parametrization and further consequences

Research notes, 9 December 2026. These proofs were written during the
`research/M4-smooth-base-classification` investigation. Statuses and reviews
are recorded in the claims database; sections 3 to 5 were refereed on
2026-12-09 by a fresh Claude agent. No result below is asserted to be new to
the literature.

Throughout, a factorial pair means

\[
n!+p=b^i,\qquad (n+t)!+p=b^{i+d},
\tag{1}
\]

with integers \(n,t,p,i,d\ge1\), \(b\ge2\). Put \(F=n!\),
\(G=(n+t)!\), \(R=G/F\), and \(D=G-F=F(R-1)>0\).
The positive shift condition is essential. The base need not be prime or bounded
in magnitude.

## 1. Relation to published work

The general problem of translating two integers to multiplicatively dependent
integers is studied by Dubickas and Sha [DS]. Their Section 4.5, Algorithm 1,
enumerates unitary divisors of the difference and tests powers of their primitive
bases. The method below is that same elementary reduction, specialized to
positive factorial shifts and restricted prime support. The factorial index
bounds M4.4 and M4.7 supply a finite global domain absent from a search over a
single difference.

Here an integer \(c\ge2\) is *primitive* if it is not \(a^h\) for integers
\(a\ge2,h\ge2\). This terminology concerns the base, and does not mean that
the two exponents have greatest common divisor one.

## 2. Unitary-divisor characterization

This reduction holds for any positive integers \(F<G\), with \(D=G-F\).
The positive shifts making \(F+p\) and \(G+p\) powers of a common integer
base are exactly \(p=Q-F\), where \(Q\) ranges over divisors of \(D\)
satisfying

\[
Q>F,\qquad \gcd(Q,D/Q)=1,
\qquad Q=c^g,\qquad 1+D/Q=c^v
\tag{2}
\]

for integers \(c\ge2,g,v\ge1\).
The greatest-common-divisor condition is included to expose the enumeration;
it also follows from the two power equalities in (2).

**Proof.** Subtracting the shifted equations gives
\(D=b^i(b^d-1)\). Thus \(Q=b^i=F+p\) divides \(D\), exceeds \(F\),
and is coprime to \(D/Q=b^d-1\). Take \(c=b,g=i,v=d\).
Conversely, from (2) set \(p=Q-F>0\). Then
\(F+p=c^g\) and
\(G+p=D+Q=Q(1+D/Q)=c^{g+v}\), as required. ∎

A divisor coprime to its complementary divisor is called a unitary divisor.
Consequently, a prime-power block in \(D\) is either wholly included in
\(Q\) or wholly omitted. For a chosen nonempty support \(S\), write

\[
e_q=v_q(D)>0\quad(q\in S),\qquad Q_S=\prod_{q\in S}q^{e_q}.
\tag{3}
\]

Every solution with exact base support \(S\) has \(Q=Q_S\), and therefore
has the unique shift \(p=Q_S-F\). Different base/exponent descriptions for
the same support do not create different shifts.

### Canonical reconstruction of all base descriptions

For (3) let

\[
g=\gcd_{q\in S}e_q,\qquad c=\prod_{q\in S}q^{e_q/g}.
\tag{4}
\]

The integer \(c\) is primitive and \(Q_S=c^g\). There is a solution with
this support precisely when \(Q_S>F\) and
\(1+D/Q_S=c^v\) for an integer \(v\ge1\). If this happens, all base and
exponent descriptions are

\[
b=c^h,\qquad i=g/h,\qquad d=v/h,
\qquad h\mid\gcd(g,v),\quad h\ge1.
\tag{5}
\]

**Proof of completeness.** The exponents in the prime factorization of \(c\)
have greatest common divisor one, so \(c\) cannot be a proper integer power.
If \(b^i=Q_S=c^g\), prime factorization gives
\(i\,v_q(b)=g(e_q/g)\) for all \(q\in S\). Taking greatest common divisors
of these equalities gives \(i h=g\), where
\(h=\gcd_{q\in S}v_q(b)\). Substituting back gives
\(v_q(b)=h(e_q/g)\), hence \(b=c^h\). The equation
\(b^d=1+D/Q_S=c^v\) then forces \(hd=v\). This proves (5); every divisor
listed in (5) plainly gives a valid description. ∎

This is also why a single primitive-base power test per support is sufficient.
It is the relevant part of [DS, Algorithm 1]; retaining (5) explicitly makes
the output a classification of all tuples, rather than only primitive bases.

## 3. Exact factorial filters and a terminating search

For any finite set of primes \(S\), define the part of \(F\) outside \(S\) by

\[
C_S(F)=\frac{F}{\prod_{q\in S}q^{v_q(F)}}.
\]

For a solution whose base has support \(S\), M4.5 gives

\[
C_S(n!)<R-1.
\tag{6}
\]

If every prime divisor of the base is at most an integer \(P\ge2\), the
smaller quantity

\[
C_P(n!)=\frac{n!}{\prod_{q\le P,\ q\ \mathrm{prime}}q^{v_q(n!)}}
\]

also satisfies (6). A direct proof of (6) is useful: \(C_S(F)\) divides
\(D=b^i(b^d-1)\) and is coprime to \(b^i\), so it divides \(b^d-1\).
Since \(b^i=F+p>F\), subtraction gives
\(b^d-1=D/b^i<R-1\). The divisor is positive and \(b^d-1>0\), so (6)
follows.

### Monotone tail certificate

Let \(N\) and \(T\) be positive integer bounds such that every candidate
solution has \(n<N\), \(t\le T\). The existing M4.4 and M4.7 allow
\(N=8P^2\), \(T=P-1\). If at some index \(n_0\) one has

\[
C_P(n_0!)\ge (N+T-1)^T,
\tag{7}
\]

then there is no solution with \(n\ge n_0\).

**Proof.** The sequence \(C_P(n!)\) is nondecreasing: at each step it is
multiplied by the positive integer obtained by removing the primes at most
\(P\) from \(n+1\). If \(n_0\le n<N\), then

\[
R=\prod_{j=1}^{t}(n+j)\le(n+t)^t\le(n+T)^T\le(N+T-1)^T.
\]

Thus (7) implies \(C_P(n!)\ge R>R-1\), contrary to (6). Indices \(n\ge N\)
are already excluded by the original bound. ∎

This certificate uses only integer arithmetic. It is not an extrapolation from
observed growth. It can be combined with the sharper per-pair test
\(C_P(n!)<R-1\) before any support enumeration.
The primary implementation uses the cap \((8P^2+P-2)^{P-1}\); the independent
implementation uses the larger, also valid cap \((8P^2+P)^P\).

### Why the full enumeration is finite

There are finitely many allowed \((n,t)\), and finitely many supports
\(S\subseteq\{q\le P:q\text{ prime}\}\). Each support fixes \(Q_S\) and
\(p\). Equations (4) and (5) leave finitely many descriptions of the base and
exponents. Thus this method classifies all solutions for any fixed allowed prime
set, although \(b,p,i,d\) were initially unbounded. It does not merely verify
solutions whose base is below a chosen numerical ceiling.

## 4. A stronger bound on the largest base prime

All logarithms in this section are natural. Define

\[
A(S)=\sum_{q\in S}\frac{\log q}{q-1},\qquad
A(P)=\sum_{q\le P,\ q\ \mathrm{prime}}\frac{\log q}{q-1}.
\]

Every solution of (1) with exact support \(S\) satisfies

\[
n\bigl(\log n-1-A(S)\bigr)+1<t\log(n+t).
\tag{8}
\]

**Proof.** Legendre's formula gives \(v_q(n!)\le n/(q-1)\). Comparison with
the integral of \(\log x\) gives
\(\log(n!)\ge n\log n-n+1\). Therefore

\[
\log C_S(n!)
=\log(n!)-\sum_{q\in S}v_q(n!)\log q
\ge n\bigl(\log n-1-A(S)\bigr)+1.
\]

On the other hand, (6) yields
\(\log C_S(n!)<\log(R-1)<\log R\le t\log(n+t)\).
Combining the inequalities proves (8). ∎

The same inequality holds with \(A(P)\) if all base primes are at most
\(P\), since \(A(S)\le A(P)\).

### An explicit prime-sum input

Let \(\gamma\) denote Euler's constant. Rosser and Schoenfeld [RS, Theorem 6,
(3.22)] prove, for \(P\ge319\),

\[
\sum_{q\le P}\frac{\log q}{q}
<\log P+E+\frac{1}{2\log P}.
\]

Their identity (2.8) states

\[
E=-\gamma-\sum_q\frac{\log q}{q(q-1)}.
\]

The convergent correction series has positive terms. Adding its partial sum
therefore gives

\[
A(P)<\log P-\gamma+\frac{1}{2\log P}.
\tag{9}
\]

Substitution in (8) yields the explicit necessary condition

\[
n\left(\log\frac nP+\gamma-1-\frac{1}{2\log P}\right)+1
<t\log(n+t),\qquad P\ge319.
\tag{10}
\]

No abc assumption occurs in (8)--(10). The published input is (9); its
deduction and the application to factorial pairs are the written arguments here.

### Uniform asymptotic index bound

For every real \(\varepsilon>0\), there exists \(P_0\) such that, for every
integer \(P\ge P_0\), every solution of (1) with all base primes at most
\(P\) satisfies

\[
n<(1+\varepsilon)\frac{P\log P}{\log\log P}.
\tag{11}
\]

**Proof.** Equation (9) implies that for all sufficiently large \(P\),
\(A(P)\le\log P+2\). Use (8) with \(t<P\) and put \(x=n/P\). It follows
that

\[
x(\log x-3)-\log(x+1)<\log P.
\tag{12}
\]

The function \(f(x)=x(\log x-3)-\log(x+1)\) is strictly increasing on
\([e^3,\infty)\), because
\(f'(x)=\log x-2-1/(x+1)>0\) there. Set
\(x_0=(1+\varepsilon)\log P/\log\log P\). Then \(x_0\to\infty\), and

\[
\frac{f(x_0)}{\log P}\longrightarrow1+\varepsilon>1.
\]

For sufficiently large \(P\), both \(x_0\ge e^3\) and
\(f(x_0)>\log P\) hold. Equation (12) and monotonicity force \(x<x_0\),
which proves (11). ∎

If \(P\) is the largest prime divisor of the base, then along any sequence
of solutions with \(n\to\infty\),

\[
\liminf\frac{P\log n}{n\log\log n}\ge1.
\tag{13}
\]

To check the inversion, M4.7 gives \(P>\sqrt{n/8}\), hence \(P\to\infty\).
When \(P\ge n\), the ratio in (13) tends to infinity. Otherwise
\(\log P\le\log n\) and
\(\log\log P=\log\log n+O(1)\). Rearranging (11), and then letting
\(\varepsilon\downarrow0\), proves (13).

### Small index gaps (superseded: the statement is empty)

The statement below is proved correctly, but no sequence satisfies its
hypothesis. The later result M4.22
([final theory notes](M4-final-theory.md), equation (21)) gives
\(t>(1-\varepsilon)n\log\log n/\log n\) for all solutions with large \(n\),
which excludes \(t=o(n/\log n)\); M4.21 leaves finitely many solutions for
each fixed gap. It is kept for the record and is no longer part of M4.15.

Along any sequence of solutions with \(n\to\infty\) and
\(t=o(n/\log n)\), the actual largest prime divisor \(P\) of the base obeys

\[
\liminf\frac Pn\ge e^{\gamma-1}.
\tag{14}
\]

**Proof.** Again \(P\to\infty\) by M4.7. Since \(t=o(n/\log n)\),
\(\log(n+t)\sim\log n\) and \(t\log(n+t)/n\to0\). Divide (10) by
\(n\) and rearrange to get

\[
\log\frac nP<1-\gamma+o(1).
\]

Exponentiation proves (14). ∎

These are necessary conditions. They do not prove existence of a pair close to
either bound, and do not give a new solution of Brocard's equation.

## 5. Under abc, two distinct shifts are eventually impossible

Assume the ordinary integer abc conjecture. There exists an integer \(M\)
such that, for every pair of positive integers \(n<m\) with \(m\ge M\),
there is at most one positive integer \(p\) for which \(n!+p\) and \(m!+p\)
are powers of a common integer base at least two. There is no restriction on the
prime divisors of the base in this statement. The base may depend on \(p\).

**Proof.** Bugeaud and Luca [BL, Theorem 6.1] prove, under ordinary abc, that
there are only finitely many positive integer sextuples
\((a,b,x_1,x_2,y_1,y_2)\) with

\[
a^{x_1}-a^{x_2}=b^{y_1}-b^{y_2},\qquad
a,b>1,\quad x_1\ne x_2,\quad a^{x_1}\ne b^{y_1}.
\tag{15}
\]

If distinct shifts \(p\ne p'\) work for the same factorial pair, their two
representations produce (15): choose the upper exponents for \(x_1,y_1\)
and the lower exponents for \(x_2,y_2\). Both sides are
\(D=m!-n!>0\), and their upper powers are \(m!+p\ne m!+p'\).
There are consequently only finitely many possible exceptional differences
\(D\). But

\[
m!-n!\ge m!-(m-1)!=(m-1)(m-1)!\longrightarrow\infty
\]

as \(m\to\infty\), uniformly for \(1\le n<m\). Choose \(M\) beyond
all exceptional differences to obtain the conclusion. ∎

Equivalently, one can apply [DS, Corollary 4.7], which states that the number
of primitive representations \(D=g^y-g^x\), \(g\ge2,y>x\ge1\), is at
most one for all sufficiently large \(D\), under abc. Normalization to a
primitive base does not change the shift. Different presentations of the same
\(p\) are not two shifts and are deliberately excluded.

This is a specialization of the cited published result to \(D=m!-n!\), not a
proof of unconditional uniqueness: [DS, Corollary 4.7] already gives the
conclusion for every sufficiently large integer \(D\), and the only property of
factorials used is that \(m!-n!\) tends to infinity. No numerical value of \(M\) is supplied here. In
particular, the conditional statement does not replace the exact finite search
or resolve all pairs of factorial indices.

## Sources inspected

- **[DS]** A. Dubickas and M. Sha, *Multiplicative dependence of the
  translations of algebraic numbers*, Revista Matemática Iberoamericana 34
  (2018), no. 4, 1789--1808, DOI
  [10.4171/RMI/1043](https://doi.org/10.4171/RMI/1043).
  [Publisher PDF](https://ems.press/content/serial-article-files/38742).
  Read Section 4, specifically the primitive-representation convention,
  Corollary 4.7, Theorem 4.8, and Algorithm 1. Algorithm 1 was also inspected
  in the page image, p. 1805.
- **[BL]** Y. Bugeaud and F. Luca, *On Pillai's Diophantine equation*, New York
  Journal of Mathematics 12 (2006), 193--217.
  [Publisher PDF](https://nyjm.albany.edu/nyjm/j/2006/12-12.pdf).
  Read the statement and surrounding proof of Theorem 6.1, p. 206 onward.
- **[RS]** J. B. Rosser and L. Schoenfeld, *Approximate formulas for some
  functions of prime numbers*, Illinois Journal of Mathematics 6 (1962),
  64--94, DOI [10.1215/ijm/1255631807](https://doi.org/10.1215/ijm/1255631807).
  [Scan inspected](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
  Read equation (2.8), p. 65, and Theorem 6, equations (3.21)--(3.24), p. 70;
  the latter page was also checked in its image.

The external results are used only with their stated hypotheses. The abc input
in [BL] is the usual integer abc conjecture, equivalent to the repository's
standing positive-integer formulation after rearranging signs. The analytic
prime bounds in [RS] are unconditional. None of these references supplies a
numerical abc constant or a factorial classification by itself.
