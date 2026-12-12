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


### B3.40 · Wilson run law with unbounded polynomial weights

**Plain statement:** In B3.37 let P and Q be the actual and Poisson laws of marked configurations ν. For every fixed positive integer m the sum over all ν of (1+∑_{i,r}(r+1)ν_{i,r})^m |P(ν)−Q(ν)| tends to 0. So do summed absolute differences of fixed order factorial moment measures with fixed polynomial weights in the marks.

**Proof idea:** In a dyadic segment, detect ranks of tuples by primes of the increments. Sampling from preceding blocks bounds the number of ways to add a block of small relative rank. The resulting moments control both the starts removed in the first proof and very long runs, uniformly at every fixed order. Truncating at a fixed weighted configuration size now permits the use of B3.37 and then removal of the truncation.

[Details](../docs/research/2026-12-12-wilson-moments.md).

### B3.41 · Joint moments of maximal runs and overlapping words

**Plain statement:** In B3.37 let N count maximal runs of length ≥h and Z overlapping length-h negative words. With λ=J2^(−h−1), their joint law in total variation and all fixed mixed moments agree up to o(1) with (K,∑_{i=1}^K G_i) where K is Poisson(λ) and the G_i are independent of K and one another with Pr(G_i=j)=2^(−j) for j≥1. E Z=2λ+o(1), Var Z=6λ+o(1).

**Proof idea:** A maximal run with mark $r$ contributes $r+1$ overlapping words. Independent site counts combine to a single Poisson count with independent geometric contributions. All moments transfer by B3.40, and the geometric contributions have first and second moments 2 and 6.

[Details](../docs/research/2026-12-12-wilson-moments.md).

### B3.42 · Convergence of centered moments with the lattice phase

**Plain statement:** In B3.38 every fixed moment of L_p−⌊log₂ J⌋ differs by o(1) from that of the integer variable T_u with Pr(T_u<b)=exp(−u2^(−b−1)) for integers b and u=J2^(−⌊log₂ J⌋).

**Proof idea:** Count occurrences of a shorter prescribed word on a subinterval with long independent blocks. The character mean-square bound and the rank estimates imply an absence probability of order at most $2^l/J+J^{-c}$ for words of length $l$ between half and all of $\log_2 J$, for some $c>0$. This controls the lower tail while B3.40 controls the upper tail. B3.38 handles each fixed finite set of lattice values.

[Details](../docs/research/2026-12-12-wilson-moments.md).
