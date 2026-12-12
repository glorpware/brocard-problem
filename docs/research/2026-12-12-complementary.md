# Can two factorials plus one both be squares?

**Complementary research, 12 December 2026** · [Project summary](../../README.md) · [Evidence and reproduction](2026-12-12-complementary-evidence.md) · [Claim index](../../INDEX.md)

**The Brocard–Ramanujan conjecture remains open.** Write *Brown index* for
a positive integer $n$ such that $n!+1$ is a square. We still know only
$4,5,7$. The main advance toward classification here concerns **two**
indices. If $n,n+3$ are both Brown indices and there is a perfect square
anywhere in $[n,n+4]$, they must be $4,7$. Without that extra condition a
large pair would force a zero very close to 1 of a specific type of
quartic Dedekind zeta function. No such exclusion has been proved here.

| Question | Strongest result here | Limit |
| --- | --- | --- |
| What if two indices are close? | No adjacent pair starts at $n\ge 2.5\cdot10^{14}$. At distance three a large pair forces the zero described below. | The published prefix ends at $10^9$. Even a complete spacing theorem would allow an isolated fourth index. |
| Can extra hypotheses classify close pairs? | Two different generalized Riemann hypotheses (GRH) classify pairs through distances **43** and **89**. | Both are unproved. Dirichlet GRH alone leaves a fourth-power case. |
| What about a product of $k$ consecutive integers? | H3.37 holds for every multiple of eight. For even $k\to\infty$ at most $(9/8+o(1))k$ positive starts work. | The factorial is the particular start 1. |
| What do prime witnesses look like? | Long runs of exclusions by a random prime have a Poisson law, with an explicit oscillation for the longest run. | The probability is over primes. It gives no guaranteed witness for a chosen $n$. |
| What did exact computation exclude? | Every $n$ from **1,000,000,000,000,001 through 1,000,000,100,000,000**, inclusive. Two methods agree at each of the 100 million indices. | This is a separate interval. The preceding reported search to $10^{15}$ still lacks independent verification here. |

These results use neither abc nor the announced December hypotheses.
Every use of GRH is indicated. Classifications with a small initial
range use [Berndt and Galway (2000), p. 41](https://doi.org/10.1023/A:1009873805276),
as recorded in [P2.1](../../ai/P2.1.md). Their search was not rerun.
The work and independent reviews are by AI. Lean checks the coloring
step R4.29. The other proofs in this report are informal.

## 1. Two indices put severe restrictions on one small field

PRO-11 starts with a multiplier $R\ge n+1$ and two positive integer roots

$$
 x^2=1+n!,\qquad y^2=1+R n!,\qquad y^2-Rx^2=1-R.
$$

For a pair of Brown indices $n,n+j$, take $R=(n+1)\cdots(n+j)$. The
equation on the right has the small solution $(x,y)=(1,1)$ for every
$R$. What distinguishes the factorial solution is the simultaneous depth
of $x$ and $y$ near signs at every small prime.

### Small units give actual exclusions

For $n\ge10^9$ and nonsquare $R$, let $H$ be the log of the least unit
greater than one in the full ring of integers of $\mathbb Q(\sqrt R)$,
allowing either norm. Write $L=\log n$ and
$r=15+1.2\log(L/\log(10^9))$. The [regulator bound, C5.50](2026-12-12-regulator-gap.md)
is

$$
 \log(R-1)\max(H,8)>\frac{n}{215r^2}>48L^2 .
$$

At the prime 7, divide $y+x\sqrt R$ by the matching signed expression
$\pm1\pm\sqrt R$. The quotient has norm one and is extremely close to
one at a place above 7. A small regulator would allow a short multiplicative
relation with a unit. The proof bounds its valuation using Bugeaud and
Laurent's estimate and handles multiplicative dependence separately.

For $1\le j\le6$ this forces **every** unit greater than one to exceed
$n^7$. A square multiplier is already impossible by the spacing of
ordinary squares. At distance three, put $t=n+2$, so $R=t^3-t$.

- If one of the three factors is a square, remove it. The two remaining
  factors differ by one or two and give a small unit.
- If $n$ or $n+4$ is a square, multiply by that square. Four consecutive
  factors starting at $a$ multiply to $(a^2+3a+1)^2-1$. This gives a
  small unit in the **same** field.
- At $n=4$ one has $R=210$ and the small unit is $29+2\sqrt{210}$.
  The large-index bound does not apply. This check explains why the
  small-range qualification matters.

[C5.51](2026-12-12-regulator-gap.md#6-effective-exclusions-at-distances-three-five-and-six)
also excludes distance-five pairs when $n+1$ or $n+5$ is a square, or
$n+3$ is a square prime to 3. At distance six the regulator and class
number tests remain, without a corresponding complete family of exclusions.

**Why the most natural extension fails.** A polynomial identity for
the unit would avoid searching individual fields. For consecutive roots
the [polynomial Pell classification, R4.29–31](2026-12-12-polynomial-units.md)
gives such a unit over the complex numbers exactly at lengths two and
four. Every even length at least six resists even polynomial substitution
and removal of square factors. For $t=c+\lambda(T-b)^2$ with rational
parameters and $\lambda\ne0$, the squarefree part of $t^3-t$ admits such
a unit precisely when $c=0,\pm1,\pm2$. These are the five positions
above. Specializations to integers can still have small units for other
reasons. The [Lean proof](../../lean/Brocard/Models/PellColoring.lean)
checks the finite coloring lemma used in this argument.

### Keeping track of both signs

Set
$$
 \gamma_\pm=\frac{y+x\sqrt R}{\sqrt R\pm1}.
$$
Both have norm one. Outside the exceptional primes, $x,y$ reduce to
signs at every prime through $n$, hence at least one ratio reduces to
a sign. Even when neither ratio is a unit, only a controlled set of
denominators can occur. The [four-factor decomposition, C5.52](2026-12-12-cross-factors.md)
makes this exact. Splitting $n!/4$ between the two neighbors at each root
gives four coprime cells $A,B,C,D$ and $pq=R$ such that

$$
 (x-1)/2=AB,\quad(x+1)/2=CD,\quad
 (y-1)/2=pAC,\quad(y+1)/2=qBD.
$$

Then $k=qD^2-pA^2$ and $\ell=pC^2-qB^2$ are positive and $k\ell=R-1$.
At $4,7$ the cells are $(1,2,1,3)$, $p=35$, $q=6$, $k=19$ and $\ell=11$.
[Quadratic character sums](2026-12-12-cross-factors.md) and a
[Gaussian integer refinement](2026-12-12-gaussian.md) restrict the
squarefree parts of $(y\pm x)/2$ for large pairs at distance three.
Their onsets are not numerical.

For $\log R\le\sqrt n/45$, [odd exponents](2026-12-12-odd-exponents.md)
and [even exponents](2026-12-12-full-exponent.md) together show that
**every positive power exponent** of either ratio in $\mathbb Q(\sqrt R)$
divides 12 or 10. Consequently if a ratio is a unit, $H>\log(n!)/24$.
This has a concrete payoff. In the range $n+1\le R\le(n/14)^2$, a unit
would violate the class number bound, so neither $k$ nor $\ell$ can
divide four. They are also coprime there. [C5.77–78](2026-12-12-adjacent-quotients.md)
give the adjacent cutoff and rule out any further adjacent pair beginning
at a prime power. An arbitrary adjacent start between the published
prefix and that cutoff is still possible.

## 2. A hypothetical pair would force zeta zeros near one

To test whether a ratio is a power modulo a prime, adjoin an appropriate
root to a field containing the roots of unity. The power test becomes a
splitting test. Factorial divisibility means that two lists of splitting
primes together must cover all the small primes apart from controlled
exceptions. The key is to bound the discriminants in terms of the small
multiplier $R$ even though the roots themselves are enormous.

### An unconditional implication

[C5.63 and C5.79](2026-12-12-cubic-exception.md) work over
$T=\mathbb Q(\sqrt2)$. They construct a group of at most 16 squareclasses
and one pattern of quadratic signs missing at every prime ideal of norm
at most $n$ away from $2R(R-1)$. For $n\ge10^9$ and
$n+1\le R\le n^{4.01}$, including distance three, a simultaneous solution
forces a zero $\rho$ of the Dedekind zeta function of one of the
quartic fields $T(\sqrt v)$ satisfying

$$
 \boxed{1-\frac{10}{\log n}<\Re\rho<1,\qquad
                   |\Im\rho|<\frac{170}{\log n}.}
$$

The real part exceeds $1/2$ and the height is below 8.21. Combine the
zeta formulas with the signs of the missing pattern. The small prime
terms almost cancel. The pole at 1 survives with coefficient one.
A positive weight supported between $n^{3/5}$ and $n$ suppresses zeros
outside the rectangle enough that they cannot account for the pole.
See the [unconditional identities and estimates in §5](2026-12-12-cubic-exception.md#5-a-zero-close-to-one-for-the-cubic-gap).

The fields depend on the pair. Even very low height in **varying**
fields is an obstacle. A finite check in one chosen field will not
settle it. Under Dirichlet GRH, at most four mixed-signature quartic
fields up to isomorphism remain for each pair, with dihedral Galois
closures of order eight. The same proof gives a further asymptotic
restriction (C5.81). For every fixed $q$, sufficiently large hypothetical
pairs force at least $q$ **distinct nonreal** zero positions among these
fields within $C(q)/\log n$ of 1. This uses a limit and gives no
numerical $C(q)$ or onset. It does not assert that all these zeros are
in the displayed rectangle.

### Which unproved inputs give which bounds?

Each row is a separate sufficient hypothesis. Here $n\ge10^9$ and
$n,n+j$ are Brown indices. The rightmost column includes P2.1 for
smaller starts. “Through” means that among pairs of **indices** at those
distances the entire list is $(4,5),(5,7),(4,7)$.

| Dedekind zeta functions assumed to obey GRH | Required spacing | Classification through |
| --- | --- | --- |
| [C5.58, two radical extensions and their base](2026-12-12-two-radicals.md) | $j>\sqrt n/(12\log^2 n)$ | 6 |
| [C5.61, Galois fields of degree a power of two at most 32](2026-12-12-bounded-fields.md) | $j>\sqrt n/(108\log n)$ | 14 |
| [C5.64, quartic fields containing $\sqrt2$](2026-12-12-cubic-exception.md) | $j>\sqrt n/(35\log n)$ | 43 |
| [C5.69, Galois fields of degrees 2, 4, 6, 20, 42 with cyclic normal subgroup and cyclic quotient](2026-12-12-three-exponents.md) | $j>\sqrt n/(17\log n)$ | 89 |

The last argument chooses an exponent from $3,5,7$ that works for both
ratios. If 7 is needed, one ratio is already a cube and the other a
fifth power. This saves enough in the discriminant estimate to offset
the larger degree. The proof for powers of two uses a strict
[deficit for the factorial weight of primes $\pm1\bmod16$](2026-12-12-quarter.md).
The [finite-height version, C5.80](2026-12-12-cubic-exception.md#growing-gaps-and-the-height-of-the-zero)
shows that for each fixed $0<\epsilon<1/2$ the quartic hypothesis only
below height $2/\epsilon$ suffices for $j>n^{1/2-\epsilon}/\log n$
eventually.

**Dirichlet GRH alone.** If $\log R\le\sqrt n/107$, the
[remaining case, C5.71](2026-12-12-dirichlet-gap.md), requires one
ratio to be $z^4$ with $z=\sqrt2\,v$ and $v\in\mathbb Q(\sqrt R)$ of
norm $1/2$. Every prime congruent to 3 or 5 modulo eight must then
have even valuation in $R$. At distance three $n+2$ is a multiple of
eight or $\pm1\bmod16$. The exact valuation test leaves a set of
density zero for each fixed gap. It still leaves **814** starts among
the first million after $10^{15}$. All 814 fail the separate square
test for $n!+1$ in P2.3. [Trace restrictions](2026-12-12-traces.md)
and [fifth powers](2026-12-12-fifth-power.md) narrow the algebraic
case further. For every fixed $\delta>0$, an unconditional
[odd valuation lemma](2026-12-12-dirichlet-gap.md#3-finding-an-odd-valuation-uniformly-in-growing-intervals)
rules out $n^\delta\le j\le\sqrt n/(108\log n)$ for large $n$ **when
combined with Dirichlet GRH**. That does not include a fixed gap.

## 3. What changes if we vary the start of the product?

PRO-12 studies $P_k(a)=a(a+1)\cdots(a+k-1)$ and the set of positive
starts $S_k$ with $1+P_k(a)$ square. The original problem asks whether
$1\in S_k$. Write $Q_k$ for the polynomial part of the expansion of
$\sqrt{P_k(X)}$ at infinity, with positive leading coefficient.

**The previous conjecture H3.37 holds.** For $k=2^r h$ with $r\ge3$,
$h$ odd and positive, and $s_2$ counting ones in binary,

$$
 v_2(Q_k(a))=d=k/2-3h+s_2(h)\qquad(a\in\mathbb Z).
$$

The [proof](2026-12-12-dyadic.md) gives more. Replace the consecutive
shifts with any list having $h$ representatives in each class modulo
$2^r$. For its polynomial part $Q_b$ and even for $r=2$, the polynomial
$2^{-d}Q_b(a+2^{r-2}T)$ has integral coefficients and reduces to
$1+T+T^2$ modulo two. Pairing shifts and controlling the change of a
representative makes induction work. A tempting extension to the whole
Laurent expansion fails. At $k=56$ the coefficient at index 32 has
valuation 9 while $d=10$. Weighted bounds replace the false extension.
They give precise restrictions on the local difference between the
polynomial part and a square root and shorten the length-48 certificate
to a prefix ending at 820,473. Length 48 was already classified.

**How many starts can work?** For even $k\ge6$ a lattice of
[integer-valued polynomials](2026-12-12-integer-valued.md) gives a
deterministic enumeration in time polynomial in the numerical value
of $k$. [Short bands](2026-12-12-short-bands.md) reduce the number of
candidate starts to $O(k(\log k/\log\log k)^2)$. These are complexity
proofs. No practical speedup is claimed or needed for the count.

A [common-product argument](2026-12-12-linear-count.md) treats short
ranges of starts in either parity. For even lengths, centering the
product makes its argument a square. Enforcing integer values only on
these arguments reduces the cost of the lattice constraints. Comparing
many short polynomials and controlling their common roots gives
[H3.54–56](2026-12-12-sublinear.md). As $k\to\infty$ through even lengths,

$$
 |S_k|\le (9/8+o(1))k,\qquad
 \sum_{a\in S_k}\log a\le
 \left(\frac{5+3\sqrt3}{4}+o(1)\right)k\log k.
$$

For **any** $o(k)$ members the constant in the sum falls to $1/4$.
This also bounds the largest start by $k^{(1/4+o(1))k}$. The small
and superpolynomial ranges each have $o(k)$ starts. The intervening
range of polynomial size is the obstacle to a sublinear total.

## 4. How a prime excludes a group of consecutive indices

For PRO-13, choose a prime $p$ uniformly among primes in $[X,2X)$.
Look backwards at $n=p-1-i$ for $i=1,\ldots,J$. A negative Legendre
symbol for $n!+1$ rules out that index. A string of six negative signs
contains two overlapping words of length five but only one maximal run.

The [Wilson run theorem, B3.35–38](2026-12-12-wilson-law.md) takes
$J\to\infty$ with $J=o(\log X/\log\log X)$, fixes an integer $b$ and
sets $h=\lfloor\log_2 J\rfloor+b$. Put a point at $(i,r)$ for every
maximal run starting at $i$ with length exactly $h+r$, $r\ge0$. The
joint law of **all** the site counts has total variation distance
$o(1)$ from independent Poisson counts with means $2^{-h-r-2}$.
In particular, for the longest run $L_p$,

$$
 \Pr(L_p<h)=\exp(-J2^{-h-1})+o(1).
$$

The mean in the exponent oscillates with the binary scale of $J$.
There is no single limiting centered law on the scale in B3.38.

Wilson's theorem turns each test into the squareclass of
$i!(i!-(-1)^i)$. These are not independent coin tosses. The proof
bounds the combined contribution of dependent blocks and of exceptional
quadratic characters, then recovers the law by counting run beginnings.
In [the finite comparison](../../ai/B3.39.md) over 1,033 primes, $J=32$
and $h=5$ gave **472 runs** and **872 overlapping words**. The longest
run had length 14, starting at $i=11$ for $p=10709$. The computation tests
the distinction between the two statistics. It does not prove the law.

[The 100-million-index calculation](2026-12-12-complementary-evidence.md)
uses this same reflection identity but needs no probabilistic assertion.
Every rejection has a definite prime and a negative symbol. The witness
can be reconstructed from the block and the ordinal of that prime.

## 5. Next investigations

The ranking is a research judgment. The scores run from one (low) to
five (high). The third score estimates the chance of a useful partial
result. They do not measure the probability of solving Brocard's problem.

| Priority and next test | Relevance to classification | Feasibility | Partial progress | Lean feasibility |
| --- | ---: | ---: | ---: | ---: |
| 1. Remove the mixed-signature obstruction by exploiting the squareclasses over $\mathbb Q(\sqrt2)$ before invoking a zero hypothesis. Test whether their missing signs are compatible with the Euler products of the four fields simultaneously. | 4 | 2 | 4 | 2 |
| 2. At $a=1$, combine the exact dyadic inverse H3.46 with an independent restriction at an odd prime on the **same** Laurent residual. A uniform contradiction here could address a single index. | 5 | 2 | 4 | 4 |
| 3. Lower the adjacent cutoff by bounding the numerator and denominator of each trace separately. Test the difficult case where both coprime factors of $n$ are large. | 3 | 3 | 4 | 3 |
| 4. Improve the even-length count by controlling proportional polynomial approximants in the range of polynomial-size starts. | 2 | 3 | 4 | 2 |
| 5. Establish stronger Wilson statistics without discarding rare configurations. To reach the original problem, the quantifiers would then have to change from a random prime to a prescribed index. | 2 | 3 | 4 | 2 |

The main risk in all three projects is a change of quantifier. A theorem
about a second solution, a count of starts, or a typical prime can be
true even if a single very large Brown index exists. A complete proof
still needs a pointwise argument or a verified covering of every
remaining possibility.
