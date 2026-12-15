# Quadratic characters at the square-root scale

Use $P,Q,L_0$ from [E3.76](E-cross-residue-rank.md) and write
$r=\operatorname{rank} _ {\mathbb F_2}L_0$. Here $ab=N=n!/4$ is any
positive coprime split, $n\ge8$, until we specify a Brown index
($b=a+1$). The odd prime factors of $a$ form $P$. The odd prime
factors of $b$ that are $1\bmod4$ or have odd valuation form $Q$.
Their matrix entries are $[q/p]$ for $p\in P,q\in Q$.
Their union contains **every** odd prime through $n$ that is $1\bmod4$
or has odd factorial valuation. Call these primes eligible.

Except for the weighted prime count, this AI argument assumes
**[Dirichlet GRH, B3.15](B-witness-scales.md)**. Every nontrivial zero of every primitive Dirichlet
$L$-function, including zeta, has real part $1/2$. This is an
independent conditional argument. We do not infer this hypothesis
from the announcement. No version of abc is used.

### E3.88 Smoothed mass of eligible primes

**Plain statement:** For fixed $c\ge1$ put
$w_c(p)=(\log p)\log(cn/p)$ for primes $p\le cn$ and
$W_c(U)=\sum_{p\in U,\ p\le cn}w_c(p)$. The total mass of primes
through $cn$ is $(c+o(1))n$. The eligible mass is $(E(c)+o(1))n$,
where

$$
E(c)=\tfrac12\left(1+\log c+
 \int_0^1 {\bf1} _ {\lfloor1/t\rfloor\ {\rm odd}}\log(c/t)\thinspace dt\right).
$$

In particular put

$$
D=\frac{2E(4/3)-4/3}{\sqrt{4/3}}>\frac{11}{20},\qquad
 A=\frac{E(3)}{\sqrt3}>\frac{19}{20}.
$$

**Proof idea:** Above any fixed positive fraction of $n$, Legendre's
valuation formula has just one term for large $n$. Count separately
in two fixed progressions on the resulting intervals. A convergent
tail estimate handles the small primes and also gives simple lower
bounds for the constants.

**Proof.** By the prime number theorem in fixed progressions the
weighted sum on $(sn,tn]$ in either odd class modulo four, divided by
$n$, tends to $\tfrac12\int_s^t\log(c/u)\thinspace du$ for fixed $0<s<t\le c$.
Use partial summation, as in the [JVR references, R3](../docs/research/web-joint-valuation-residue-support.md).
The primes below $\delta n$ contribute
$O_c(\delta n(1+\log(1/\delta)))$ by the Chebyshev bound
$\sum_{p\le x}\log p\ll x$ on successive dyadic intervals.
Above $\delta n$, $v_p(n!)=\lfloor n/p\rfloor$ eventually. Truncate
at $\delta$ and then let it decrease to zero. This also proves the
formula for total mass by integrating up to $c$.

For a short check on the constants, write $F_c(t)=t(1+\log(c/t))$.
Keep the first odd band $(1/2,1]$ and at least half the mass below
$1/3$. Indeed the masses of the consecutive bands indexed by $j\ge3$
are integrals of $\log(cu)/u^2$ on $[j,j+1]$, a decreasing sequence.
Thus the integral in $E(c)$ is at least
$F_c(1)-F_c(1/2)+F_c(1/3)/2$. Substitution gives the stated strict
inequalities. For instance use $0.693<\log2<0.694$,
$1.098<\log3<1.099$, $\sqrt{4/3}<1.155$, $\sqrt3<1.733$.
The logarithm bounds follow by summing
$2\sum_{i=0}^6 z^{2i+1}/(2i+1)$ for $z=(x-1)/(x+1)$ with remainder
at most $2z^{15}/(15(1-z^2))$.

### E3.89 A character estimate uniform in the chosen products

**Plain statement:** Assume Dirichlet GRH. For fixed $c\ge1$ and
$C>0$, any nonprincipal real Dirichlet character modulo $M$ with
$\log M\le C\sqrt n$ satisfies

$$
\left|\sum_{p\le cn} w_c(p)\chi(p)\right|
 \le\sqrt{cn}\log M+o_{c,C}(n).                              \tag{1}
$$

In particular if $\chi=1$ on a set of primes of mass at least
$(E(4/3)-o(1))n$ at $c=4/3$, then
$\log M\ge(D-o(1))\sqrt n$, with no upper bound required on $M$.

**Proof idea:** In the smoothed explicit formula, a second estimate
at $x=n$ bounds the contribution from zeros with a leading coefficient
one. Prime powers and dropped Euler factors have smaller total weight.
Give every prime outside the tested set the worst possible sign.

**Proof.** Let $f\mid M$ be the primitive conductor. In
[Lamzouri, Li and Soundararajan, Lemma 2.3](https://arxiv.org/pdf/1309.3595v3#page=7)
take $x=n$. The prime-power term there is $O(\log^2 n)$ even
using only $\Lambda(j)\le\log j$, and the two parity error terms
are bounded. In their notation this gives

$$
2|\Re B(\chi^\ast)|\le
 (1+O(n^{-1/2}))\log f+O(\log^2 n)
$$

for the primitive inducing character $\chi^\ast$. Their
[Lemma 2.2](https://arxiv.org/pdf/1309.3595v3#page=5)
at $x=cn$ bounds the absolute real part of the logarithmically
smoothed von Mangoldt sum by

$$
(2\sqrt x+2+\log x)|\Re B(\chi^\ast)|
 +O(\log f\log x+\log^2 x).
$$

The sum is real. Proper prime powers cost $O_c(\sqrt n\log^3 n)$ by
counting possible bases for each exponent. Removing the primes
dividing $M$ costs $O_c(\log n\log M)$. This proves (1), uniformly,
including bounded conductors. The second assertion follows by taking
twice the stated mass minus the total in E3.88. It suffices to
consider $\log M\le 2\sqrt n$, since $D\le\sqrt{4/3}$.

**Source.** Y. Lamzouri, X. Li and K. Soundararajan, *Conditional
bounds for the least quadratic non-residue and related problems*,
Mathematics of Computation 84 (2015), [DOI](https://doi.org/10.1090/S0025-5718-2015-02925-1).
Use the [corrected version](https://arxiv.org/abs/1309.3595v3),
§2, Lemmas 2.2–2.3, equations (2.4)–(2.6). No estimate from §6
is needed.

### E3.90 Many products with one sign pattern

**Plain statement:** Assume Dirichlet GRH. Let $U,V$ be $P,Q$ in
either order. If $|U|\ge n^{y-o(1)}$ for fixed $1/2<y\le1$ and
$W_3(V)\ge(\mu-o(1))n$ for a fixed $\mu>0$, then

$$
\liminf\frac r{\sqrt n}\ \ge\space
 \frac{\mu(y-1/2)}{2\sqrt3\log 2}.                          \tag{2}
$$

**Proof idea:** Form products from $U$ in one binary row class.
On every prime in $V$ the product characters agree. Their squared
sum is nonnegative everywhere. Bound each off-diagonal correlation
by (1) with a modulus supported on at most twice the number of
factors. This pays for products with order $\sqrt n/\log n$ factors.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.character_class_bound`](../lean/drafts/CharacterPacking.lean) — Weighted sign class bound allowing zeros outside the set of agreement. The correlation bound is an input.

**Proof.** Fix $0<\lambda<\mu/(2\sqrt3)$ and put
$k=\lfloor\lambda\sqrt n/\log n\rfloor$. For each product $d$ of
$k$ distinct members of $U$, use the character $(\thinspace\cdot\thinspace/d)$ if
$U=P$ and $(d/\thinspace\cdot\thinspace)$ if $U=Q$, restricted to odd arguments.
These are real characters modulo $4d$ by quadratic reciprocity,
extended by zero on nonunits. Their signs on $V$ have at most
$2^r$ patterns by the same binary linear argument as E3.77, using
the transpose if needed. Let $\mathcal D$ be a largest class and
$J=|\mathcal D|$. We have

$$
J\ge2^{-r}\binom{|U|}{k},\quad
 \log\binom{|U|}{k}\ge(\lambda(y-1/2)-o(1))\sqrt n.             \tag{3}
$$

For $d\ne e$ the product character modulo $4de$ is nonprincipal.
There is an odd prime dividing exactly one product. At that prime
choose a nonsquare, impose one at all other odd primes and one
modulo four, and use the Chinese remainder theorem. The logarithm of
this modulus is at most $2\lambda\sqrt n+O(1)$. Write $\chi_d$ for
the chosen character. By positivity and (1),

$$
J^2 W_3(V)
 \le \sum_{p\le3n} w_3(p)\left(\sum_{d\in\mathcal D}\chi_d(p)\right)^2
 \le J(3+o(1))n+J(J-1)(2\sqrt3\thinspace\lambda+o(1))n.
$$

The error is uniform over all pairs. Hence $J$ is bounded as
$n\to\infty$ for this fixed $\lambda$. Use (3) and then let
$\lambda$ increase to obtain (2).

### E3.91 A uniform lower bound at Brown indices

**Plain statement:** Under Dirichlet GRH, at all sufficiently large
Brown indices,

$$
r\ge (D-o(1))\frac{\sqrt n}{\log n}
 \gt\frac{11}{20}\frac{\sqrt n}{\log n}.
$$

With the descent of FS1 and FS7, the two-primary Tate–Shafarevich
group in E3.79 therefore has an orthogonal elementary summand of
dimension at least $2r$. If $b$ is square, the stronger rank
estimate $r\ge(I/(4\sqrt3\log 2)-o(1))\sqrt n$ holds with
$I=2E(3)-1-\log3$.

**Proof idea:** When both sides have many primes, (2) suffices.
If one side is small then the other carries nearly all eligible
prime mass. A short dependence on the small side would give a
nonprincipal character identically one on the large side. Even
without a dependence the actual neighbor supplies a character,
except for an upper square. In that case the regular columns alone
already occur in large numbers.

**Proof.** Write $m_0=\min(|P|,|Q|)$. If $m_0\ge n^{3/4}$, take
$V$ with the greater mass at $c=3$. It has at least half the eligible
mass. Thus (2) with $y=3/4$ gives $r\gg\sqrt n$.

For an upper square all odd valuations belong to $a$ and $Q$
consists of the regular upper primes. The weight proof of
[E3.86](E-rank-spacing.md) with $v=0$ gives $|Q|\ge n^{1-o(1)}$.
In detail, for any fixed $0<s<1$, the primes of even valuation
$1\bmod4$ above $n^s$ contribute $(1-s)/4+o(1)$ of the logarithmic
factorial weight, and $a$ has room for only $o(1)$ weight of even
valuation. The block size bound gives $|Q|\gg_s n^s$. The odd-valuation primes
alone, across both progressions, contribute $(I+o(1))n$ to $W_3(P)$
by the integral in E3.88. In particular $|P|\ge n^{1-o(1)}$.
Take $U=Q,V=P,y=1,\mu=I$ in (2), which proves the assertion
for an upper square and rules it out in the remaining case.

If $m_0<n^{3/4}$, call the smaller side $U$ and the other $V$.
Then $W_{4/3}(V)\ge(E(4/3)-o(1))n$, since one prime costs
$O(\log^2 n)$. If $r<|U|$, some nonempty subset of at
most $r+1$ rows on that side has sum zero over the binary field. For their product
$d$ the character of E3.90 is nonprincipal and equals one on $V$.
By E3.89,

$$
(r+1)\log n+\log4\ge\log(4d)\ge(D-o(1))\sqrt n.               \tag{4}
$$

This part holds for arbitrary coprime splits. If $r=|U|$,
use instead the character of the squarefree part of $-a$ for $U=P$
or of $b$ for $U=Q$. It is nonprincipal since $-a<0$, or since $b$
is nonsquare in this case. All its odd conductor primes are in $U$
because all upper odd valuations are eligible. Its modulus is at most
$8n^{|U|}$. On $V$ it takes value one by $-a\equiv1\bmod b$ or
$b\equiv1\bmod a$. Apply E3.89 again. The descent conclusion is
the minor argument of E3.79.

### E3.92 How rarely the rank can fall below a fixed square-root bound

**Plain statement:** Assume Dirichlet GRH and fix
$0\le c<A/(8\log2)$. Along any coprime splits with $r\le c\sqrt n$,

$$
\min(|P|,|Q|)\le n^{\alpha+o(1)},\qquad
 \alpha=\tfrac12+2c(\log2)/A.
$$

For two such Brown indices $n<m$ tending to infinity,
$\liminf m/n\ge5(1-\alpha)/2$, a strict gap for $c<A/(20\log2)$.
Throughout $0\le c<A/(8\log2)$ there are $O_c(\log X)$ such Brown
indices through $X$. Along any strictly increasing sequence of Brown
indices with $r=o(\sqrt n)$, the lower limit of successive ratios
is at least $5/4$.

**Proof idea:** First use (2) with the heavier side, which has at
least half the available mass. This forces the smaller side to have
a power saving in cardinality. Use (2) again now that nearly all
the mass is on the other side. The resulting cutoff controls the
comparison of the two progressions in E3.84. The progression
$1\bmod4$ alone gives a count for the whole range of constants.

**Proof.** Pass to any subsequence where
$\log\max(1,m_0)/\log n\to y$. If $y=1$, the greater mass and (2)
give $c\ge A/(8\log2)$, impossible. For $1/2<y<1$ the smaller
side has mass $o(n)$ at $c=3$ in the notation of E3.88. The larger
side therefore has mass at least $(E(3)-o(1))n$. By (2) we have
$c\ge A(y-1/2)/(2\log2)$, proving the bound. Values $y\le1/2$
already satisfy it. The same proof with a vanishing upper bound
gives $y\le1/2$ for $r=o(\sqrt n)$.

For any fixed $\alpha<s<1$, the smaller side has negligible
logarithmic factorial weight above $n^s$ by the block size bound.
Thus at each of the two indices almost all eligible weight above
this cutoff is on one designated side. As in
[E3.84](E-rank-spacing.md), on any subsequence of bounded ratios
with limit $z$ the common weight is at least
$(1-s)/2+(1-s)/8-o(1)$. By [B8.101](B-support-spacing.md)
it is at most $z/4+o(1)$. Let $s$ decrease to $\alpha$.
This gives a strict multiplicative gap for $\alpha<3/5$.

For the count, throughout the stated range $\alpha<3/4$. All
primes $1\bmod4$ are eligible. On one of the neighbors there are at
most $m_0\le n^{\alpha+o(1)}$ of them. Use [B8.106](B-band-bias.md)
with this progression and every valuation residue, so the selected
fraction within the progression is one. This proves the claimed count.
Under the descent hypotheses outside this exceptional set a nondegenerate
subspace of dimension greater than $2c\sqrt n$ splits off as in E3.79.
