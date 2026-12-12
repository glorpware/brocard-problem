# How far can one prime witness nonsquares?

**Precise connection.** A negative Legendre symbol for $(p-1-i)!+1$ rules out the index $n=p-1-i$. A maximal run of negatives gives consecutive exclusions by the same prime. Here $p$ is sampled uniformly from the primes of $[X,2X)$. None of the probability statements guarantees a witness for a prescribed index. These are unconditional AI deductions with independent AI review, plus a separate finite check. No Lean declarations for these limits.

Let $J$ grow with $X$ subject to $J=o(\log X/\log\log X)$. Use the [Wilson identity](../ai/B3.md) to replace each factorial test by the sign of $W_i=i!(i!-(-1)^i)$ at $p$ for $1\le i\le J$. The symbols are nonzero for sufficiently large $X$.

### B3.35 · Almost all short products cancel

**Plain statement:** Take at most $J^K$ distinct squareclasses, each the product of at most $K\log J$ rows, for fixed $K$. For any $B,\epsilon>0$, all but $O(J^\epsilon)$ nontrivial classes have mean sign $O((\log X)^{-B})$. Any prescribed sign pattern on $O(\log J)$ positions of rank $\rho$ modulo squares has probability $O(2^{-\rho})$.

**Proof idea:** Products can be large while each prime factor is small. Chang's character bound gives cancellation on intervals, including for the products of different characters. A quadratic sieve weight then bounds a pattern probability with no exceptional set. For the stronger mean estimate, a pair of divisor sums detects a zero unusually close to one. An almost-orthogonality estimate bounds the number detected, and contour integration controls the rest.

[Details](../docs/research/2026-12-12-wilson-law.md).

### B3.36 · Disjoint blocks and discarded starts

**Plain statement:** For $h=\lfloor\log_2 J\rfloor+b$ with fixed integer $b$, one can discard starts costing only $O_b(\delta)+o(1)$ expected runs of length at least $h$. On disjoint retained blocks of lengths $h+O(1)$ as in the proof, both rank deficiency and any one specified nontrivial squareclass cost a negative power of $J$ in the sum of rank weights $2^{-\rho}$.

**Proof idea:** For most starts every transition has a large supply of distinct prime coordinates. If all of them have appeared in earlier blocks, very few starts remain possible. Even the first such block must add many dimensions outside a small set of exceptional earlier configurations. Compare pairs of tuples to bound the weight of an individual class. A separate local rank bound makes the missing starts harmless, including at the boundary.

[Details](../docs/research/2026-12-12-wilson-law.md).

### B3.37 · Locations and exact lengths

**Plain statement:** For p uniform among primes in [X,2X), J→∞, J=o(log X/log log X) and fixed integer b, put h=⌊log₂ J⌋+b. For i=1,...,J record a point (i,r) if a maximal run of negative symbols of (p−1−i)!+1 modulo p starts there with exact length h+r, r≥0. The whole configuration is within o(1) total variation of independent Poisson site counts with means 2^(−h−r−2). Its mean total is J2^(−h−1)+o(1).

**Proof idea:** Expand simultaneous pattern indicators into quadratic characters. B3.36 pays for all exceptional classes in B3.35. When complete run patterns overlap, either they are incompatible or their shorter prefixes are disjoint, which controls their total contribution. Truncated inclusion-exclusion compares the retained finite configurations with independent Bernoulli sites, then with Poisson counts. Bounds on first moments allow the discarded starts and large excess lengths back in. This does not claim convergence of every untrimmed higher moment.

[Details](../docs/research/2026-12-12-wilson-law.md).

### B3.38 · The longest run

**Plain statement:** In B3.37, for the longest run L_p, Pr(L_p<h)=exp(−2^(−b−1) u)+o(1) with u=J/2^⌊log₂ J⌋. Every limiting phase u∈[1,2] occurs at J=⌊log X/(log log X)²⌋. The centered length has no single limiting distribution on that scale.

**Proof idea:** The event is that no site occurs. Add the Poisson intensities over positions and lengths, then take the exponential of the negative total. The integer threshold keeps the fractional phase. The chosen window size eventually takes each integer value, giving subsequences with different phases and hence different limits. This sharpens the tightness result [B3.24](../ai/B3.24.md).

[Details](../docs/research/2026-12-12-wilson-law.md).

### B3.39 · A finite check

On the 1033 primes in [10000,20000), the 33056 symbols at offsets i=1,...,32 include one zero at (14557,29). The unique longest negative run at J=32 has length 14 at (p,i)=(10709,11). For J=32 and h=5 there are 472 maximal runs of length ≥5 and 872 overlapping words of length 5.

Run `python3 -I scripts/analytic/wilson_clumps.py`. A direct factorial recurrence with a square table agrees with Wilson reflection and Euler's test. Grouping by sign and enumerating each starting site agree. The one zero breaks any run passing through it. Two exact counts of all binary words provide a separate fair-sign comparison for each of the nine windows. In particular positions one and two cannot behave independently at fixed size, since $W_1=W_2=2$.
