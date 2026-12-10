# Exact common divisors and the attainable gap region

Research note, 2026-12-09. Written by the research-map subagent. This note supplies
an unconditional construction for the J8 research direction. The converse uses
the standing abc hypothesis and the already recorded J7.1 inequality. The
asymptotic proof below is a written proof, not a Lean verification.

## 1. Statement

Fix an integer `k >= 2`. For every pair of real numbers satisfying

\[
0\le\gamma\le1,\qquad
1-\frac1k+\frac\gamma k\le\delta\le1,
\tag{1}
\]

there exist positive integer sequences \(m_-(n),m_+(n)\), defined for every
sufficiently large integer \(n\), such that, on writing \(F=n!\),

\[
m_-^k<F<m_+^k,\qquad m_\pm^k/F\longrightarrow1,
\]

\[
\frac{\log\gcd(F,m_\pm^k)}{\log F}\longrightarrow\gamma,
\qquad
\frac{\log|m_\pm^k-F|}{\log F}\longrightarrow\delta.
\tag{2}
\]

The two common divisors in (2) are exactly the same explicitly constructed
\(k\)-th power \(h_n^k\). This existence theorem is **unconditional**. It includes
\(\gamma=1\), where (1) forces \(\delta=1\), and \(\delta=1\) with every other
allowed value of \(\gamma\). Even at these endpoints the shifts are \(o(F)\).

Assuming ordinary abc, (1) is also necessary for any convergent pair of these
logarithmic ratios along a sequence with \(m^k/F\to1\) and \(m^k\ne F\).
Consequently the closed triangle in (1) is exactly the set of limiting pairs,
under abc, separately above and below the factorial. This is an assertion for
each fixed degree; no uniformity in a growing \(k\) is asserted.

## 2. Elementary inputs

Put

\[
R=\prod_{p\le n}p,\qquad L=\log F.
\]

The standard elementary bound \(R\le4^n\) and the last
\(\lfloor n/2\rfloor\) factors of \(n!\) show

\[
\frac{\log R}{L}\to0,\qquad \frac{\log n}{L}\to0.
\tag{3}
\]

For example \(F\ge(n/2)^{\lfloor n/2\rfloor}\), so \(L/n\to\infty\).
These are the only growth estimates used. The prime number theorem is unnecessary.
The primorial bound is also the estimate used by Luca in equation (21), page 272,
of [*The Diophantine equation P(x)=n! and a result of M. Overholt*](https://hrcak.srce.hr/file/7833).

If \(0\le\theta\le1\), define

\[
h=\prod_{p\le n}p^{\lfloor\theta v_p(F)/k\rfloor}.
\]

Then \(h^k\mid F\), and the error in replacing each exponent by its floor gives

\[
0\le\theta L-k\log h<k\log R.
\tag{4}
\]

At \(\theta=0\) the left side is zero; the strict upper bound holds because
\(R>1\) for \(n\ge2\). No asymptotic statement about the largest power divisor
of a factorial is needed.

## 3. Construction and finite estimates

By (3), for all sufficiently large \(n\),

\[
0<c_n:=\frac{k\log(nR^2)}L<1.
\]

Set

\[
\theta_n=\min(\gamma,1-c_n),\qquad
h=\prod_{p\le n}p^{\lfloor\theta_n v_p(F)/k\rfloor},
\qquad y=F^{1/k}/h.
\tag{5}
\]

Here \(0\le\theta_n\le1\), \(\theta_n\to\gamma\), and (4) gives

\[
\frac{\log h}L\to\frac\gamma k.
\tag{6}
\]

The small reduction from one in (5) is necessary at the endpoint \(\gamma=1\):
it leaves enough room to prescribe a coprime quotient on both sides. Specifically,
\(h\le F^{\theta_n/k}\) and \(1-\theta_n\ge c_n\) imply

\[
y\ge F^{c_n/k}=nR^2.
\tag{7}
\]

Define the positive real displacement

\[
B=R+\frac{F^{\delta-1+1/k}}{nh}.
\tag{8}
\]

Then \(B\ge R\), and since \(\delta\le1\),

\[
\frac By=\frac Ry+\frac{F^{\delta-1}}n
\le\frac1{nR}+\frac1n\le\frac{3}{2n}.
\tag{9}
\]

For \(n\ge6\), therefore, \(2B\le y/2\). Choose the following integers:

\[
t_+=1+R\left\lceil\frac{y+B-1}R\right\rceil,
\qquad
t_-=1+R\left\lfloor\frac{y-B-1}R\right\rfloor.
\tag{10}
\]

The elementary floor and ceiling inequalities give

\[
y+B\le t_+<y+B+R\le y+2B,
\]

\[
y-2B\le y-B-R<t_-\le y-B.
\tag{11}
\]

In particular both \(t_\pm\) are positive, both are congruent to one modulo
\(R\), and \(t_-<y<t_+\). Define \(m_\pm=ht_\pm\).

Every prime factor of \(F\) divides \(R\). Thus
\(\gcd(F,t_\pm)=1\). Because \(h^k\mid F\), prime valuations give the exact
identity

\[
\gcd(F,m_\pm^k)=\gcd(F,h^kt_\pm^k)=h^k.
\tag{12}
\]

Notice that (12) does not require \(h\) to be coprime to \(F/h^k\).

From (9) and (11), \(t_\pm/y\to1\), whence
\(m_\pm^k/F=(t_\pm/y)^k\to1\), with the required strict signs. For a finite
comparison of their gaps use

\[
|t^k-y^k|=|t-y|\sum_{i=0}^{k-1}t^{k-1-i}y^i.
\]

For \(t=t_\pm\), (11) implies \(B\le|t-y|\le2B\) and
\(y/2\le t\le3y/2\). Consequently

\[
k2^{-(k-1)}hB F^{1-1/k}
\le |m_\pm^k-F|
\le2k(3/2)^{k-1}hB F^{1-1/k}.
\tag{13}
\]

All inequalities (7)--(13) hold for every sufficiently large \(n\), with no
Diophantine conjecture.

## 4. Taking logarithms, including the boundary cases

Let

\[
e=\delta-\left(1-\frac1k+\frac\gamma k\right)\ge0.
\]

The two terms on the right of (8) have logarithms divided by \(L\) tending
respectively to \(0\) and

\[
\delta-1+1/k-\gamma/k=e.
\]

For any positive reals \(u,v\),
\(\max(u,v)\le u+v\le2\max(u,v)\). Hence

\[
\frac{\log B}L\to\max(0,e)=e.
\tag{14}
\]

This reasoning remains valid when \(e=0\): the second term in (8) may grow,
decrease or stay bounded, and the primorial term still supplies the correct
logarithmic exponent. By (12), (6) and (13)--(14),

\[
\frac{\log\gcd(F,m_\pm^k)}L\to\gamma,
\qquad
\frac{\log|m_\pm^k-F|}L
\to1-1/k+\gamma/k+e=\delta.
\]

This proves the unconditional existence theorem for the entire closed triangle.

## 5. Conditional converse and the role of J7

Let \(g=\gcd(F,m^k)\), \(D=|m^k-F|>0\), and \(H=\max(F,m^k)\).
J7.1 gives, for every fixed \(a=1/(1+\varepsilon)\) with \(1/k<a<1\), an
abc constant \(K\ge1\) such that

\[
r_n(D)\ge\frac{(H/g)^{a-1/k}}{K^aR}.
\]

All prime factors of \(g\) are at most \(n\), so \(r_n(D)\le D/g\). Therefore

\[
D\ge\frac{H^{a-1/k}g^{1-a+1/k}}{K^aR}.
\tag{15}
\]

Suppose \(m^k/F\to1\), \(\log g/L\to\gamma\), and \(\log D/L\to\delta\).
Then \(\log H/L\to1\), and (15) gives

\[
\delta\ge a-1/k+(1-a+1/k)\gamma.
\]

Take \(a\uparrow1\), after taking the limit for each fixed \(a\), to get the
lower boundary in (1). Since \(1\le g\le F\), \(0\le\gamma\le1\).
Since \(D/F\to0\) and \(D\) is a positive integer, \(0\le\delta\le1\).
This proves necessity. The same argument applies along any subsequence giving
a limiting pair; it makes no claim that the two ratios always converge.

Equation (15), already implicit in J7.1 and used in J7.2, is the conditional
input. The additional content here is the full attainable region, exact common
divisors, construction for both signs, and the endpoint handling. E1.2's earlier
inequality has a weaker gcd factor and is not sufficient by itself for (15).

## 6. Literature and branch-overlap audit

The recommended claim location is a fresh **J8** subtree. On the inspected main
commit `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`, J8 is unused. This note makes
no claim of novelty in the mathematical literature.

Relevant existing repository claims are E1.2--E1.4 (conditional gap bounds and
unrestricted nearest powers), J7.1 (the stronger radical/gcd input), J7.4
(the zero-gcd-exponent nearest-power endpoint), and J7.6 (a different scale,
the large-prime radical when the power exponent grows). N4.4 concerns a heuristic
distribution for square-shift representations \(m^2=F+t^2\), not the present
deterministic spectrum of arbitrary gaps. None is a claim of the full triangle.

The initial GitHub comparison against main was inspected for every named branch
on 2026-12-09. The branches with commits ahead of main had the following scopes:

| Branch | Observed unique scope |
| --- | --- |
| `research/A10-exceptional-prime-lifting` | Exceptional prime valuation lifting and coupling |
| `research/A11-dyadic-squarefree-correlations` | Dyadic valuation profiles and correlations |
| `research/H3-certified-even-products` | Certificates for products of consecutive integers |
| `research/K4-factorial-log-discrepancy` | Factorial phases, adjacent correlations, multiple bases |
| `research/M4-smooth-base-classification` | Two factorials at a common power base and their index gaps |
| `research/conditional-brocard-synthesis` | Smooth depths, Pell and prefix-root obstructions, abc cutoffs, conductors |
| `paper-digests` | Literature digests and credit metadata only |

The A6, A8, B8, C5, E1, J7, P4 and T research branches were behind main with no
unique commits. I3, I4, R1 and `research/independent-paths-2026-12-09` were identical
to main. An empty branch cannot reveal uncommitted work; the audit establishes
absence of a competing **recorded** topic, not knowledge of every concurrent
researcher's intentions.

The refreshed inventory is preserved in
[gcd-gap-branch-audit.json](gcd-gap-branch-audit.json). Three additional
branches, `research/A9-square-cofactor-packing`,
`research/E6-factorial-elliptic-denominators`, and
`research/R3-factorial-root-transport`, were still at the unchanged main commit.
The R1 branch had advanced to `55e49e8347db143f51551d74547a7d47cdb34fc2`.
Its comparison and opening theorem statements were inspected: that work
classifies polynomial square probes at factorial roots in the p-adic integers.
It does not develop the J8 gcd-gap spectrum or radical-constrained minimum.
No recorded overlapping topic was found in the refreshed inventory.

A final read-only check at 21:47 UTC on the same date found new commits on
E6 (`87251313a340`), I4 (`8d48a1772581`), and R1 (`d9902aed8f28`). Their theorem
files were inspected. E6 concerns factorial divisibility of elliptic
denominators, I4 random complete prime-block allocations of the factorial,
and R1 polynomial local-square probes and their index dependence. None states
the J8 spectrum or radical-budget minimum. The new branch
`research/N4-factorial-gcd-spectrum` was still identical to main. Its title
suggests possible future overlap, but it contained no new result to compare.
The inherited N4 questions concern square shifts $m^2=F+t^2$ and
$\gcd(m,t)$; on that restricted subfamily, the J8 common divisor is
$\gcd(F,m^2)=\gcd(m,t)^2$. This is a mathematical connection, not evidence
of a duplicate committed theorem. J8's arbitrary-gap constructions do not
impose that the gap is a square. The final inventory is retained in the audit
JSON; the audit does not infer uncommitted intentions from empty branch names.

Primary sources consulted:

- Florian Luca, *The Diophantine equation P(x)=n! and a result of M. Overholt*,
  Glasnik Mat. 37(57) (2002), 269--273,
  [PDF](https://hrcak.srce.hr/file/7833). Proposition 1 concerns finiteness for
  each fixed polynomial. Equation (21) supplies the elementary primorial bound.
- David Cushing and J. E. Pascoe, *Powerful numbers and the ABC-conjecture*,
  [arXiv:1611.01192](https://arxiv.org/abs/1611.01192), Theorem 4.1. It treats
  bounded distances from factorials to powerful numbers. Section 6, problem 6,
  also distinguishes integers exceeding their radical squared from powerful
  integers. Those are relevant background for J8.6, without supplying the
  prescribed common-divisor spectrum or the sharp logarithmic minimum here.

Targeted searches for factorial/power/abc/gcd gap results did not reveal a
statement of this exact region. That search is not a proof of novelty. The
result is a modest structural extension of the repository's J7 machinery; it
does not improve the unspecified cutoff for the original unit shift.
