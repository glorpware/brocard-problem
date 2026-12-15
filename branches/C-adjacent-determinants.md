# Consecutive Brown indices and other small multipliers

**Precise connection.** Call $n$ a Brown index if $n!+1$ is a square. If $n$ and $n+1$ are both Brown, the quadratic multiplier $R=n+1$ gives two ratios that lie close to signs at the small primes. [Two determinants](../docs/research/2026-12-12-adjacent-determinants.md) use the local information simultaneously. The large-index result reaches the published cutoff. With [P2.1](../ai/P2.1.md) it leaves only the adjacent pair **4 and 5**. No conclusion that every additional index must have a neighbor is available.

The results are unconditional AI deductions with independent AI reviews and a separate numerical certificate. The full classification has no Lean declaration. The [earlier one-prime cutoff](C-exponent-tests.md) and [previous adjacent estimates](C-adjacent-factorial-squares.md) remain independent comparisons.

### C5.82 · How many powers does one determinant term cost?

**Plain statement:** Over a field with additive valuation $v$ take an $mM$-square matrix with row indices $(k,e)$, $0\le k<M$, $0\le e<m$. Group the columns into $G$ sets and give each column an evaluation point. Each of $r$ selected rows is polynomial on each group with degree at most $k+d$ for some nonnegative integer $d$ depending on the row. If entries have valuation at least $\delta d$ on the selected rows and $P$ elsewhere, with $0<\delta\le1$, $m,G>0$ and $g\ge G/\delta$, then

$$
v(\det)\ge(mM-r)P+r^2/(2g)+r^2/(2m)-rM .
$$

**Proof idea:** In a nonzero determinant the selected rows of degree below $t$ belong to a space of dimension at most $Gt$. This bounds the sum of their allowed degrees from below. Each $k$ occurs at most $m$ times, bounding their sum from above. Subtract, rescale and apply the entrywise valuation bound in each permutation term. A zero determinant has infinite valuation.

**Lean:** `Brocard.Distances.determinant_term_valuation` in [DegreeCost.lean](../lean/Brocard/Distances/DegreeCost.lean) · [Application to one term of the expansion, (7)](../docs/research/2026-12-12-adjacent-determinants.md#4-local-divisibility-at-every-assigned-prime).
This theorem takes the polynomial and valuation bounds as hypotheses. It leaves the construction, infinite expansion and minimization to the informal proof.

### C5.83 · Finite checks of the simultaneous determinant bounds

**Plain statement:** The numerical inequalities for the two determinant proofs, including all nine rows of (9) at both endpoints, the twelve regulator cases, and the 17 primes through 59, pass two exact rational checks. The analytic proofs supply monotonicity and the passage to all large n.

**Proof idea:** The certificate evaluates the left side by direct summation and summation by parts. It evaluates the right side by intervals and then by clearing a fourth root. The regulator check uses both collected logarithms and the uncollected Möbius divisor sum. The [script](../scripts/distances/adjacent_determinants.py) and [perturbation tests](../tests/test_adjacent_determinants.py) check finite inequalities, leaving the uniform argument in the proof.

[Details](../docs/research/2026-12-12-adjacent-determinants.md).

### C5.84 · A splitting-sensitive bound for the norm-one regulator

**Plain statement:** For n≥10⁹ and a squarefree integer 2≤D≤n+1 let H be the log of the least norm-one unit above one in Q(√D). Then H≤c√n log n, with c=.501,.435,.390,.300,.252,.210,.130,.284,.180 according to the nine splitting and small-field cases of §2 in order.

**Proof idea:** Write the class number formula with the narrow class number and the norm-one regulator. Products of ramified ideals give a lower bound for the former. Ramaré’s bounds handle four splitting cases. For the other eight, remove selected Euler factors and smooth the series with an exponential cutoff whose error follows from a finite Fourier sum.

[Details](../docs/research/2026-12-12-adjacent-determinants.md).

### C5.85 · Simultaneous determinants exclude adjacent Brown indices from one billion

**Plain statement:** For every integer n≥10⁹ at least one of n!+1 and (n+1)!+1 is nonsquare. Unconditional and independent of a finite prefix.

**Proof idea:** Assign each of the first seventeen primes to one of the two ratios, choosing the one close to a sign. For each ratio with an assignment, build a nonzero minor with columns indexed by pairs of exponents that nearly cancel in the real embedding. At each assigned prime a row expansion supported on a few groups forces a high order of divisibility by a degree count. The two minors together have a single denominator budget. The product formula and C5.84 then give contradictory inequalities in every splitting case.

[Details](../docs/research/2026-12-12-adjacent-determinants.md).

### C5.86 · Classification of adjacent Brown indices

**Plain statement:** The only positive integer n for which n!+1 and (n+1)!+1 are both squares is n=4. This uses the published search through 10⁹ in P2.1, with no reliance on a report through 10¹⁵.

**Proof idea:** If the smaller index is below a billion, the larger is at most a billion. The published list in that interval is $4,5,7$, giving just one consecutive pair. C5.85 excludes every larger start, including equality at the cutoff.

[Details](../docs/research/2026-12-12-adjacent-determinants.md).


### C5.87 · Small multipliers cannot both give squares

**Plain statement:** Let n≥10⁹, L=log n and F a positive integer with n(L−1)−3L≤log F≤nL+3L and v_p(F)≥n/(p−1)−1−4L/log p at all primes p≤59. No positive integers a<b with ab≤n+1 give squares 1+aF and 1+bF.

**Proof idea:** Use $(ay+x\sqrt{ab})/(\sqrt{ab}\pm a)$ in place of the two ratios for consecutive indices. The reduced trace denominators together divide $b-a$ by the product identity for $bx\pm ay$, even when the integers have common prime factors. The prescribed valuations of $F$ suffice for the sign choice at all seventeen primes. C5.84 applies with the upper bound $n+1$ for the squarefree part.

[Details](../docs/research/2026-12-12-multiplier-determinants.md).

### C5.88 · A gap between roots of one without coprimality

**Plain statement:** For n≥10⁹ two distinct positive integer multipliers a,b giving squares 1+a n!, 1+b n! have ab>n+1. If gcd(a,b)≤n³ then ab/gcd(a,b)²>n+1. The latter bound also holds for distinct divisors a,b of n! through n+1 yielding squares 1+n!/a and 1+n!/b. In particular at a Brown index n, every positive root z of 1 modulo n! above √(n!+1) satisfies z²≥1+(n+2)n!.

**Proof idea:** The same depth and size inequalities hold for $F=q\thinspace n!/r$ with $q,r\le n^3$ and $r\mid n!$. Absorb a common divisor in the numerator or the least common multiple of two divisors in the denominator. The next root of one after a Brown root comes from a distinct integer multiplier, so the first inequality applies.

[Details](../docs/research/2026-12-12-multiplier-determinants.md).

### C5.89 · An asymptotic product threshold of n to the power two minus epsilon

**Plain statement:** For fixed A>0 and sufficiently large n let 1≤a<b≤n^A, 1≤q,r≤n^A be integers with r|n! and F=q n!/r. Write L=log n, λ=log L, μ=log λ and B=max(1,log(b−a)). If both 1+aF and 1+bF are squares, D=sf(ab)>1 and the log H of the least norm-one unit above one in Q(√D) satisfies BH>10^(-3)nμ⁴/λ². Thus D ≫_A (h⁺)² n² μ⁸/(L⁴ λ⁴) with narrow class number h⁺. Any two distinct positive multipliers giving squares for F=n! have product >n^(2−ε) eventually for each ε>0.

**Proof idea:** Now let the number of primes used grow, taking those through the square root of the exponent count in the matrix. Choose the number of rows just above $n$ and a comparison height inversely proportional to the logarithmic denominator bound. If the regulator fell below that height, the prime gain would have leading coefficient at least $1/4$ on the $\mu$ scale, versus less than $0.182$ for every cost combined. The narrow class number formula then gives the discriminant restriction.

[Details](../docs/research/2026-12-12-multiplier-determinants.md).

### C5.90 · Large multipliers with small difference and small squarefree part

**Plain statement:** For n,F as in C5.87 no positive integers a<b with b≤n^10, b−a≤n and sf(ab)≤n+1 give simultaneous squares 1+aF and 1+bF.

**Proof idea:** The small difference bounds the two trace denominators together, and the small squarefree part bounds the regulator. The larger multiplier changes the real height only by order $\log n$. Even including the increased norm in the local division, the precision needed in the seventeen-prime test survives.

[Details](../docs/research/2026-12-12-multiplier-determinants.md).


### C5.103 · Exact area saving from powers modulo units

**Plain statement:** In a real quadratic field let γ>1, η>0 be independent norm-one elements. Write t=log γ, s=log η, a_p,b_p their valuations at one place per split prime, B_γ=∑|a_p|log p and area 𝒜=∑|t b_p−s a_p|log p. For independent finite vectors 𝒜≥t log(2)log(3)/B_γ. For γ nonunit and proportional vectors the minimum over η is HB′_γ, where H is the least positive norm-one unit log and B′_γ=B_γ d/h, h the largest power exponent modulo positive norm-one units and d the largest actual power exponent among positive norm-one elements.

**Proof idea:** Use two split primes where the determinant of the valuations is a nonzero integer. The triangle inequality gives the lower bound. On a rational line the realizable finite vectors form a cyclic group. Lift a generator and write both elements as powers of that generator times powers of the least norm-one unit above one. The area is then a multiple of an integer determinant whose smallest nonzero magnitude follows from Bézout.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).

### C5.104 · A multiplier bound using powers modulo units

**Plain statement:** For sufficiently large simultaneous squares as in C5.89, let γ±=(ay+x√(ab))/(√(ab)±a) with x²=1+aF,y²=1+bF positive roots. Use C5.103 with B′=0 on units. Then H max(1,B′₊+B′₋)>10^(−3)nμ⁴/λ². The sum of areas for arbitrary positive norm-one auxiliaries each independent of its own ratio is ≫_A nμ⁴/λ². This last result is an area bound, without a lower bound for individual determinants.

**Proof idea:** Choose an auxiliary element whose power is the given ratio to an integer power times a unit. In the new coordinates the finite contributions cancel except for one linear combination of the exponents. A congruence on the second coordinate keeps the original exponents integral. The resulting lattice supplies a nonzero minor of controlled height with the same local gains. The larger upper bound for the binomial cost still gives a strict contradiction.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).

### C5.105 · The bases of the reduced trace denominators

**Plain statement:** In C5.104 take a=1, F=n!, n+1≤b=R≤n^A, A>1 fixed, D=sf(R). Let r₊,r₋ be the positive integer bases of the reduced trace denominators of γ± written as powers of maximal exponent, with base 1 for denominator 1. Then √D log(4D) max(1,log(r₊r₋))>nμ⁴/(12000λ²) for all sufficiently large n.

**Proof idea:** Divide the valuations of each nonunit denominator by their gcd and form the corresponding fractional ideal with signed exponents. Its narrow order divides the gcd and the narrow class number. This bounds the greatest power exponent modulo units from below. C5.67 bounds the actual exponent by twelve. The class number formula then cancels the class number from the final inequality.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).

### C5.106 · One denominator suffices at the dyadic assignment

**Plain statement:** Under C5.104, for the ratio γ assigned at 2 by matching the signs of y and x, the inequality H max(1,B′_γ)>10^(−6)n/λ² holds for all sufficiently large n. This uses only the one assigned determinant.

**Proof idea:** Use the lattice in C5.104 at the single prime 2. Increase the number of exponents to the ceiling of $128\log\log n$. Even with the cost allowance for two minors the limiting upper bound is below $1/20$, while the local lower bound tends to $(\log 2)/12$.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).

### C5.107 · Multipliers one above a power times a power of two

**Plain statement:** Fix any positive odd integer c and ε>0. At a sufficiently large Brown index n, no multiplier R=1+2^j c^k with j,k nonnegative integers and n+1≤R≤n²/(log n)^(2+ε) makes 1+R n! a square. This includes R=1+b^k for every fixed base b≥2. The onset may depend on the fixed base and ε.

**Proof idea:** The ratio assigned at 2 has an odd trace denominator. At every odd prime dividing the fixed base, one reduced denominator takes the entire prime power. Its maximal-power base is therefore at most $c$. The single-ratio bound and the narrow ideal argument now require a larger squarefree part than the stated range permits.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).


### C5.108 · A uniform estimate at every prime through log n

**Plain statement:** In C5.104, for every prime p≤log n let γ be the ratio assigned at p by matching signs of y and x. Uniformly for sufficiently large n, H max(1,B′_γ)>10^(−6)n/((p+1)⁴λ²).

**Proof idea:** Use the determinant at one prime and scale its exponent count proportionally to $(p+1)\log\log n$. The allowable unit height shrinks by a fourth power of $p+1$. The lattice still supplies sufficiently many columns uniformly for $p\le\log n$. After multiplying by $p+1$, the lower and upper bounds are on opposite sides of $1/8$.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).

### C5.109 · Exclusion for three small primes with arbitrary powers

**Plain statement:** Fix ε>0 and δ=min(1,ε/16). At any sufficiently large Brown index n, no integer n+1≤R≤n²/(log n)^(2+ε) makes 1+R n! a square if R−1 has at most three distinct prime factors, all ≤(log n)^δ. This includes all products of arbitrary powers of any three fixed primes as R−1.

**Proof idea:** Every prime in the two trace denominators occurs on just one side. One denominator therefore uses at most one prime. A prime from the opposite side assigns its determinant to this first ratio. Its denominator is a power with a small base, so the narrow class bound contradicts C5.108. If both denominators are one, use the prime 2.

[Details](../docs/research/2026-12-12-auxiliary-heights.md).
