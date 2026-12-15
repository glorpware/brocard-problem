# R1.42–57 · How many nearby differences of squares can coexist?

**Precise connection.** Fix integers $n\ge4$, $m\ge2$ with $n!\mid m^2-1$. Put $L=\log n$, $M=\log L$ and $H_a=(m+a)^2-(m^2-1)=a^2+2am+1$. The offsets are distinct positive integers. A relation is a subset whose $H_a$ multiply to a square. Under symmetric difference these form a binary vector space, of dimension equal to the number of offsets minus the rank of the probes modulo rational squares. Unless specified, we use $2\le a<n$. Brown means $m^2=n!+1$.

The [height-dependent argument](../docs/research/2026-12-11-probe-rank.md) gives the strongest estimate for Brown. The [character count](../docs/research/2026-12-11-short-conductors.md) is uniform even at arbitrary heights. [R1.35](R-grh-shift-rank.md) assumes the generalized Riemann hypothesis for Dirichlet characters and additionally controls the minimum support of a relation among nonsquares. The arguments here are unconditional and permit short relations. For the arithmetic motivation see [R1.23–28](R-global-shift-squareclasses.md).

### R1.42 A basis read from the odd prime exponents

**Plain statement:** For $n\ge12$ the relations have a basis of disjoint nonempty subsets, and primes through $n$ can only exclude vertices. On the interval $2\le a\le\sqrt n$ every relation consists of individually square probes.

**Proof idea:** A prime through $n/3$ sees a square even after removing its forced power. In the next range the two possible offsets reduce to different squared multiples after dividing out $p^2$, so only one can have odd valuation. An external prime can give at most two roots and those two offsets multiply to one modulo the prime. Join the two corresponding vertices, or mark the vertex if there is only one. Take the unmarked connected components. The product test rules out every edge in the shorter range. See the [height-dependent argument, §4](../docs/research/2026-12-11-probe-rank.md).

### R1.43 Simultaneous signs at one shifted root

**Plain statement:** On offsets from 2 through $H$, take $Z=m-\epsilon$ with $\epsilon=\pm1$ and $V=\log Z\to\infty$. Each prime dividing $Z$ admits a sign character on the relation space, with absolute bias weighted by $v_p(Z)\log p$ at most $O(k\sqrt{V\log(2H)})$ on every nonempty relation of size $k$.

**Proof idea:** Normalize the square root of the product by the product of $a+\epsilon$. At primes where these denominators are small enough the local choice of sign multiplies correctly. Extend from the good subspace by a basis. For each relation, approximate its square root by two integer polynomials at a rational argument. A coefficient bound on their polynomial norm prevents zero evaluation. The total discarded local weight is at most the logarithm of the common denominator. See [§§2–3](../docs/research/2026-12-11-probe-rank.md) and [the extension to all heights](../docs/research/2026-12-11-runge.md).

### R1.44 A short list of small products

**Plain statement:** Suppose $\log m\le C_0 nL$ with $C_0$ fixed. For any fixed $A>0$, there are at most $n^{o(1)}$ relations of size at most $c\sqrt n\thinspace M/L$ on offsets $2\le a\le n^A$, for a sufficiently small $c=c(A,C_0)>0$.

**Proof idea:** Choose the side $m\pm1$ which receives more of the weight at primes up to $L$. Group the small relations according to their signs on these primes, with fewer than any fixed power of $n$ groups eventually. Within a group, average the characters and square. The small primes contribute order $nM$, whereas each distinct pair has a small difference whose bias is less than half that contribution. Only $O(L/M)$ members per group are possible.

### R1.45 Near independence at Brown height

**Plain statement:** If $\log m\le C_0 nL$ for fixed $C_0$, the squareclass rank of $H_2,\ldots,H_{n-1}$ is $n-2-O_{C_0}(\sqrt n\thinspace L/M)$. In particular this holds at every Brown root.

**Proof idea:** The basis from R1.42 gives disjoint supports. At the cutoff of R1.44 the number of small basis supports is negligible. There are at most $n$ divided by that cutoff larger supports. This counts singleton squares as well as products.

### R1.46 Nearby factor pairs

**Plain statement:** If $\log H=o(n/(LM^2))$, at a Brown root there are at most $\log_2 L-\log_2(2\log 2)+o(1)$ offsets $2\le a\le H$ with square $H_a$. This counts every unordered positive factor pair of $n!/4$ whose sum lies in $[m+2,m+H]$.

**Proof idea:** Select a family of $O(M)$ singleton relations and use the sign $\epsilon$ for which $m-\epsilon$ contains almost the whole power of two. Average the signed biases over their span after multiplying by the character at two. The mass at that character includes the whole dyadic contribution, and nontrivial biases contribute only $o(n)$. This bounds the number of characters by $(1+o(1))L/(2\log 2)$. The difference of the factors squares to the probe. See [§5](../docs/research/2026-12-11-probe-rank.md), including the subspace version.

### R1.47 A square test at infinity

**Plain statement:** Let $I$ be a nonempty even set of $k$ distinct offsets from 2 through $n$ whose product is a square. If it is a relation, then $m\le(32n^2 W)^k$ with $W=8\operatorname{lcm} _ {a\in I}a$, even without factorial divisibility.

**Proof idea:** Expand the square root of the product at infinity. Its polynomial part has bounded denominator since the leading coefficient is square. Beyond the stated height the first omitted terms are too small to separate two distinct multiples of the reciprocal denominator. Exact equality would produce an integer root of a nonzero polynomial whose coefficients are too small. The [proof and controls](../docs/research/2026-12-11-runge.md) explain why repeated or unrestricted offsets would fail.

### R1.48 Smooth offsets at any height

**Plain statement:** For fixed $0<\delta<1/2$, restrict to offsets with all prime factors at most $n^\delta$. The space of relations has dimension $O_\delta(n^{2\delta}/L^3)$ with no upper bound on $m$.

**Proof idea:** The log of the common denominator in R1.47 is $O_\delta(n^\delta)$. Hence no nonempty short union of components can have even size and a square product of its offsets. Assign each component a vector recording these parity conditions. Counting distinct sums of a fixed number of the smaller vectors gives the bound.

### R1.49 An even cover with auxiliary binary labels

**Plain statement:** In the setting of [the weighted graph lemma](../docs/research/2026-12-11-kikuchi.md), $\gg r L^\beta M$ labeled records, each with a fixed number of positions of alphabet sizes $O(r L^{w_i})$ and an arbitrary $r$-bit signature, admit a nonempty even cover of size $O(r)$ with zero signature sum. Here $r,L\to\infty$, $M=\log L$, the weights are fixed in $(0,\beta]$ and their sum is strictly below $2\beta$.

**Proof idea:** Freeze a central position and any letters that occur too frequently in groups. Pair records within each group and let each pair toggle subsets of the remaining alphabets. Discard incidences where too many possible moves use the same record. Many paths then have distinct labels, and counting their sets forces a collision in final state and total signature. The symmetric difference has the required even multiplicities.

### R1.50 A second argument at arbitrary height

**Plain statement:** The dimension is at most $(3/8+o(1))nM/L$ without an upper bound on $m$. This method controls which prime factors can appear in the relation at infinity.

**Proof idea:** For $\log m\le n^2/L^3$ apply R1.43 at two and count short disjoint components. Above that height divide the largest primes of the offsets into bands, giving heavier weights to larger alphabets. Too many components would supply a family of low total weight for R1.49. Its even cover would contradict R1.47. The [direct graph proof](../docs/research/2026-12-11-runge.md) gives coefficient $1/2$ before this refinement.

### R1.51 A repeated squareclass forces spacing

**Plain statement:** If $\log m/(\log n)^2\to\infty$, then no single squareclass occurs more than $O(n^{9/10})$ times on offsets from 1 through $n$, uniformly in the squareclass. This also applies to the square class itself.

**Proof idea:** Three occurrences in a short interval give simultaneous rational approximations to two nearby square roots with a common denominator. A matrix of three linear forms from formal residues is invertible by examining its leading determinant coefficient. After clearing denominators the forms are smaller than the growth required by a nonzero integer. This bounds the original height and thus spaces triples. See [the precise condition on three offsets](../docs/research/2026-12-11-binomial.md).

### R1.52 A sparse family of quadratic characters

**Plain statement:** Fix $K\ge1$ and $c>0$. There are at most $n^{c+o(1)}$ squarefree $1<d\le\exp(cL^2/(2\log 2))$ with prime factors in $(n/3,n^K]$ whose Jacobi symbol is one at every prime through $n/3$.

**Proof idea:** Compare characters on an interval longer than the prescribed run. Factor the product conductor into pieces and use a shift that removes one piece at a time. At the last piece average the repeated-root exceptions to the finite-field square-root estimate. For common factors use inclusion-exclusion. The shared smooth test set forces an upper bound on the number of these almost orthogonal rows. See [the complete argument](../docs/research/2026-12-11-short-conductors.md).

### R1.53 Almost full rank regardless of the multiplier

**Plain statement:** Uniformly for every $m\ge2$ with $n!\mid m^2-1$ the dimension is at most $(4\log 2+o(1))n/L$. On subsets of offsets up to $T\le n$ with $\log T\sim\theta L$, $0<\theta\le1$ fixed, the same bound holds with numerator $T$.

**Proof idea:** At an unmarked vertex the squarefree part of the probe divides a product of $ab-1$ over its neighbors. Its prime factors are at most $n^2$, and the small primes must be quadratic residues. R1.52 makes low-degree vertices with nonsquare probes rare, since each nontrivial value occurs at most twice. High-degree components are large and disjoint. R1.51 bounds the leftover singleton squares.

## Finite replays

These computations give controls on the hypotheses. They cannot establish a limiting rank.

### R1.54 Exact relation spaces in a complete interval of residues

**Plain statement:** On $4\le n\le12$ and every $2\le m\le n!$ with $n!\mid m^2-1$, the largest relation dimension is three. The only Brown roots in this range occur at $4,5,7$.

**Proof idea:** Run `python3 -I scripts/arithmetic/probe_relations.py`. Compare every subset product with a square test, then independently factor and eliminate the valuation equations. Check multiplication of local signs on their good subspaces. See [the full table](../docs/research/2026-12-11-probe-rank.md).

### R1.55 Evaluation at the height bound and component recovery

**Plain statement:** All 122 neutral sets of even size two through eight among offsets 2 through 15 pass the height test at the bound plus one. The component calculation matches 844,800 subset tests on 317 roots for $12\le n\le14$.

**Proof idea:** Run `python3 -I scripts/approximation/runge.py`. Compare two expansions at infinity and direct integer evaluation. Compare greatest-common-divisor splitting with exhaustive square tests. A path whose endpoint is marked tests the exclusion rule.

### R1.56 Formal residues and repeated classes

**Plain statement:** Ninety matrices for $0<h_1<h_2\le6$ and orders 1 through 6 pass the determinant and series checks. There are 669 repeated triples on $2\le m\le100$, $1\le a\le100$, including 87 nonsquare triples.

**Proof idea:** Run `python3 -I scripts/approximation/binomial.py`. Compare the sum of local expansions with the series obtained at infinity. Bound 180 scaled matrices by dyadic intervals and exact radical comparisons. Count triples by grouping squarefree parts and independently by testing products for each possible first offset.

### R1.57 Differencing and common divisors

**Plain statement:** The six grids in the character replay contain 8,188 terminal polynomials, with 2,443 having a collision at a terminal prime. Among the 861 pairs from the test family of 42 characters, 16 share a prime.

**Proof idea:** Run `python3 -I scripts/approximation/short_conductors.py`. Compare repeated roots with signed relations among shifts. On the first 600 arguments compare direct correlations from square tables with inclusion-exclusion and modular powering. The grids include nontrivial upper bounds for the proportion of collisions.
