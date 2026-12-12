# Independent factorial signs in every late block

**Precise connection.** A nonsquare modulo an odd prime rules out a Brown index. By Wilson's theorem a test at $p-1-j$ can be read from $j!(j!-(-1)^j)$ modulo $p$ when $p>j+1$. The algebra of these witnesses works for a much longer fixed block than our [moving-prime law](B-wilson-run-law.md) can currently treat. Fixing the block before taking the limit over primes is essential.

These are independently reviewed AI deductions. Only B3.46 and the second threshold in B3.49 assume ordinary integer abc. See [I3.7](../ai/I3.7.md) for a related private-prime heuristic and [I3.10](../ai/I3.10.md) for the earlier almost-all range. The private-prime claim about every row of the entire block does not follow from independence.

### B3.43 · A signed expansion with two matching squarefree parts

**Plain statement:** Let F≥6 and m≥1 be integers. Let 1=A₁<⋯<A_{2m}=L be positive integral divisors of L with every successive ratio at least 32. For arbitrary signs σ_i, if ∏_{i=1}^{2m}(FA_i)(FA_i+σ_i) is a square then F<(4L)^m.

**Proof idea:** The two products of the unshifted ratios and the shifted terms have a common squarefree part. Divide it out and expand the square root in powers of $1/F$. The first factor dominates each coefficient because of the spacing between successive ratios. The first omitted term cannot cancel and comparison with the denominator of the truncation gives the bound.

[Details](../docs/research/2026-12-12-wilson-independence.md).

### B3.44 · Nonconsecutive smooth integers in short intervals

**Plain statement:** Fix c>1 and H=⌊c√N⌋. In any interval of M consecutive integers in (N,N+H], M/H bounded below by a fixed positive number, at most (3/7+o(1))M integers can be selected that are H-smooth with no two selected consecutive. Uniform as N→∞.

**Proof idea:** Average a weight counting small prime powers and another counting prime divisors through $\sqrt H$. The latter, after centering, has variance tending to $1/8$ and asymptotically zero correlation at fixed nonzero shifts. The restriction on adjacent selections bounds its correlation with the selection indicator. The two inequalities for the selected proportion give the upper root $3/7$.

[Details](../docs/research/2026-12-12-wilson-independence.md).

### B3.45 · Every late block has independent Wilson rows

**Plain statement:** Let H=⌊c√N⌋ with c>0 fixed. For arbitrary signs σ_j, j!(j!+σ_j) on N≤j≤N+H are independent modulo rational squares for all large N when c<√(7/3). For c<1/√(1−log 2) this holds for all but o(X) starts N∈[X,2X).

**Proof idea:** An odd number of rows is detected by a prime near $N$. Pair an even selection in order and take all increments in each pair. A prime above $H$ and at most $N$ in an increment would occur only once, an impossibility. Discarding a negligible number of primes leaves a nonconsecutive smooth representative for almost every pair. Use B3.44 or the Matomäki–Radziwiłł short-interval theorem for their number and B3.43 for the opposing lower bound.

[Details](../docs/research/2026-12-12-wilson-independence.md).

### B3.46 · Wider independent blocks under ordinary integer abc

**Plain statement:** Assuming Brocard.AbcBound (ordinary integer abc), the two independence conclusions of B3.45 hold respectively for c<√(14/3) and c<√(2/(1−log 2)). No explicit abc constant or announcement hypothesis is required.

**Proof idea:** The bound for selected representatives holds in every subinterval with a small additive allowance. A median selected index minimizes the total distance to all others. Ordinary abc forces almost all the logarithmic size of its shifted factorial to come from simple prime factors. The distance bound limits the losses to other factors, leaving an odd valuation.

[Details](../docs/research/2026-12-12-wilson-independence.md).

### B3.47 · The sign law of an independent fixed block

**Plain statement:** Fix any independent block of H+1 rows as in B3.45. Every pattern of Legendre signs has relative prime density 2^(−H−1). With σ_j=−(−1)^j, the all-negative pattern simultaneously excludes p−1−N−H through p−1−N for such primes p>N+H+1. The block is fixed before the prime limit.

**Proof idea:** Expand the indicator of the desired pattern in quadratic characters. Independence makes every nonconstant term nonprincipal, so its prime average vanishes by the prime number theorem for fixed progressions. Only finitely many primes divide a given fixed product.

[Details](../docs/research/2026-12-12-wilson-independence.md).


### B3.48 · A 17/40 bound for separated smooth representatives

**Plain statement:** With the intervals, smoothness and nonconsecutiveness of B3.44, the upper bound improves to (17/40+o(1))M, uniformly as N tends to infinity.

**Proof idea:** Retain the squared residual in the cyclic covariance argument. Each selected integer supplies a disjoint pair of positions, so the residual bounds its small-prime contribution. Too few primes between $\sqrt H$ and $H$ are available to keep that contribution close to its predicted value throughout the selection. The resulting lower bound contradicts the upper bound at density $17/40$.

[Details](../docs/research/2026-12-12-wilson-spacing.md).

### B3.49 · A longer independent block at every large start

**Plain statement:** Fix c>0 and let H=⌊c√N⌋. For all sufficiently large N and arbitrary signs σ_j, the rows j!(j!+σ_j) on N≤j≤N+H are independent modulo rational squares if c<√(40/17). Under ordinary integer abc the same holds for c<√(80/17).

**Proof idea:** Take one smooth representative from each increment run of a putative square relation, apart from the negligible exceptional primes. B3.48 bounds the number of runs, while B3.43 gives a competing lower bound. Under abc the same uniform estimate on subintervals improves the total distance to a median selected index as in B3.46.

[Details](../docs/research/2026-12-12-wilson-spacing.md).

### B3.50 · Independence with a fixed minimum spacing

**Plain statement:** Under B3.44 without nonconsecutiveness the count is at most (4/9+o(1))M. Fix an integer s≥1 and 0<c<3/2. For all sufficiently large N, every subset of [N,N+⌊c√(sN)⌋] with minimum spacing ≥s gives independent Wilson rows j!(j!+σ_j) modulo rational squares, for arbitrary signs.

**Proof idea:** Cauchy–Schwarz on the complement of the selection replaces the disjoint-pair inequality. The lower bound from large primes still applies, now giving an upper density of $4/9$. Each selected pair spans at least $s$ increments, almost all smooth in aggregate. The competing bound on the number of pairs forces $c^2\ge9/4$ in the limit.

[Details](../docs/research/2026-12-12-wilson-spacing.md).

### B3.51 · Averaging for growing spacings

**Plain statement:** For integers s=s(N)→∞ with s≤N^(1−ε), fixed ε>0 and 0<c<√3, all sufficiently large N have the following property. Every subset of [N,N+⌊c√(sN)⌋] with spacing ≥s gives independent signed Wilson rows modulo rational squares for arbitrary signs.

**Proof idea:** Average the small-prime weight over shifts much shorter than the minimum spacing. This changes little on a union with few runs. A large sieve bound proved by summing geometric series makes the average nearly constant in mean square. Optimizing the prime cutoff along each convergent subsequence bounds the increment density by $1/3+o(1)$, contradicting the signed expansion.

[Details](../docs/research/2026-12-12-wilson-spacing.md).

### B3.52 · Two primes can isolate the last index

**Plain statement:** Fix 0<ε<1/10. For large X take ≤X^(19/99−ε) indices in [X^(80/99+ε),X] with largest X and all others below X−X^(61/99+ε). There are ≫_ε X^(19/99−ε/2)/log X disjoint pairs of primes p<q below the least index such that v_p(W_j)−v_q(W_j) equals 1 at X and 0 elsewhere for W_j=j!(j!+σ_j) with any signs σ_j.

**Proof idea:** Choose many prime multipliers $k$ and straddle $X/k$ by primes using Baker–Harman–Pintz. Valuations at these primes reduce to floors. A second index where the floor changes would give a close rational approximation with denominator $k$. The endpoint gap excludes the fraction one and the separation of reduced fractions lets each smaller index block at most one multiplier.

[Details](../docs/research/2026-12-12-wilson-jumps.md).

### B3.53 · An integer left inverse for sparse factorial families

**Plain statement:** For W_j=j!(j!+σ_j) with arbitrary signs, columns indexed by j and rows by prime valuations, there is an integer left inverse in each family for large U. Take any subset of [U^(80/99+ε),U] with spacing ≥U^(80/99+ε), fixed 0<ε<1/10. Alternatively take any subset of [U,bU] with spacing ≥4U^(21/40), fixed 1<b<2. Thus ∏W_j^e_j a rational hth power forces h to divide each integer e_j for every h≥2.

**Proof idea:** Apply the preceding construction to each initial segment, leaving slack in the exponents. The resulting differences of valuation rows give a triangular matrix with diagonal one. For the shorter intervals use a prime just below half the segment maximum and subtract a row of all ones. The inverse stays integral, so reduction works even for composite exponents.

[Details](../docs/research/2026-12-12-wilson-jumps.md).

### B3.54 · Squareclass independence at every growing spacing through N

**Plain statement:** For integers s=s(N)→∞ with s≤N, fixed 0<c<√3 and all sufficiently large N, every subset of [N,N+⌊c√(sN)⌋] with spacing ≥s gives independent signed Wilson rows modulo rational squares. For each fixed admissible family of r independent rows, every pattern of quadratic signs has prime density 2^(−r).

**Proof idea:** Use averaging up to $N^{3/4}$. For the next range the width is sublinear and the large spacing allows a prime near half each maximum. From $N^{9/10}$ on, the first family of B3.53 with upper endpoint $3N$ covers the interval. Character orthogonality and the prime number theorem for fixed progressions then give the prime density.

[Details](../docs/research/2026-12-12-wilson-jumps.md).
