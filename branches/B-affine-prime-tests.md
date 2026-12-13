# Simultaneous tests at nearby primes

**Precise link.** [PRO-10](../docs/research/2026-12-12-pro-10-independent.md)
asks whether checking all powers of the first few exterior primes can
rule out every nonsquare. The answer remains negative for many forms at
once. Read the [combined proofs](../docs/research/2026-12-12-affine-prime-tests.md) for the parameters and the
repair to the distribution argument. These are unconditional informal
arguments. No numerical onset is known.

Throughout, $s,a$ are positive integers, $\log_j$ is the $j$-fold natural
logarithm and $p_K(n)$ is the $K$th prime above $n$. Passing through $y$
means having a root modulo every positive integer supported on primes
at most $y$. This is equivalent to local solvability in every indicated
ring of $p$-adic integers, by compactness and the Chinese remainder theorem.

### C7.4 A uniform quadratic factorial count

**Plain statement:** For large $X$ and any $1\le s,a\le\exp(X/1000)$ at most $O((\log X)^2)$ indices $X/2\le j<2X$ have $s j!+a^2$ square. The constant is absolute.

**Proof idea:** Work in short blocks starting at $N$, of length about $X/(24\log(4X))$. For each prime $p\le N$ a signed root must agree with $a$ or $-a$ modulo the $p$-part of $N!/\gcd(N!,2a)$. Give the sign coordinate weight equal to the logarithm of this modulus. Normalize at 2, where the common coordinate has weight above $N/4$. For two indices the product of matching moduli divides the difference of the signed roots, giving inner product below $N/8$. Bound the squared norm of the sum from below at 2 and from above by the pair estimates. This allows $O(\log X)$ indices in each of $O(\log X)$ blocks. Compare C7.2, whose constants can depend on the polynomial.

**Lean:** [`Brocard.Analytic.Affine.uniform_quadratic_factorial_count`](../lean/Brocard/Analytic/AffineSquareCount.lean) gives at most \(372(\log X)^2\) indices for every real \(X\ge512\). The same file proves the bound for \(x^2=sj!+b\) for integers \(s\ne0,b\) of absolute value at most \(\exp(X/64)\). For \(b\ne0\), it uses one actual root \(z\) per window. For every prime-power block \(q\mid N!/4\), one of \(2b(x-z),2b(x+z)\) vanishes modulo \(q\). This allows both signs of the constant, including nonsquares.

For \(b=0\) a square forces \(D_j\mid s\). For \(X\ge2048\) this is impossible by [A5.1](A-arithmetic.md#a51-size-of-the-squarefree-kernel), since \(\log |s|\ge j/4\ge X/8\). Smaller \(X\) in the stated range need only the interval length bound. Completing the square therefore gives the same count for \(Ax^2+Bx+C=sj!\) when \(4As\ne0\) and both \(|4As|\) and \(|B^2-4AC|\) are at most \(\exp(X/64)\), including zero discriminant.

### B3.55 Exactly which constant terms allow simultaneous false positives

**Plain statement:** Fix $K\ge1$. For a fixed finite nonempty family of $s n!+c$ with integral $c$, infinitely many $n$ make every member positive, nonsquare and locally square through $p_K(n)$ exactly when every $c$ is a positive square. In this case $k,H$ depending only on $K$ suffice for $\gg_{\mathcal F,K} X/(\log X)^k$ starts up to $X$ passing through $n+H\ge p_K(n)$.

**Proof idea:** An odd valuation of $c$ persists, a negative square fails at 3 and for $c=0$ the internal valuations force an actual square. For sufficiency choose the square offsets of L12 large enough for $K$ prime hits before fixing the family. For $p=n+h$ selected and prime, Wilson transfers the test to $(h-1)![a^2(h-1)!+s]$. Put each selected prime in square residue classes at all odd factors of those constants and in 1 modulo 8, using the small prime divisors of the square offsets. Block all other positions by fresh primes. Apply B3.26 at this fixed admissible progression, lift nonzero squares, and subtract actual squares by C7.4. L11 shows the quantifier matters since some $s n!+1$ for $1\le s\le n+1$ fails at $p_1(n)$ by counting residues and Bertrand.

### B3.56 Limit of the square-divisor tuple

**Plain statement:** For $y\ge3$ let $W=\prod_{p\le y}p$, $H=W^4$ and $k=2^{\pi(y)-1}$. If $Q$ is divisible by every prime through $H-1$ and $Q\le(\log T)^A$ with $A>0$ fixed, then $\log k\ll_A\log_3 T/\log_4 T$ for sufficiently large $T$.

**Proof idea:** The offsets $(2Wd)^2$ for $d\mid W/2$ have maximum $H$. The imposed divisibility costs $\log Q\gg H$ by the elementary prime estimates in L15. Thus $H\ll_A\log_2 T$ and $4\sum_{p\le y}\log p=\log H$ bounds $y$ by $O_A(\log_3 T)$. Now use $\pi(y)\ll y/\log y$. Other admissible tuples need not have this restriction.

### B3.57 Common endpoints suffice for the progression estimate

**Plain statement:** The prime distribution estimate needed for B3.26 in the simultaneous affine construction follows at common endpoints. It suffices to control the average over conductors for each endpoint, uniformly, with no sum of separate endpoint maxima.

**Proof idea:** Exclude a prime factor of a possible exceptional conductor. Use the zero-free bound at small conductors and the mean value estimate of Akbary and Hambrook at larger conductors, splitting into dyadic ranges. Account separately for the principal term. In partial summation the endpoints for each form are independent of the moduli in the average, so maxima over residue classes can be taken inside the integral. The original justification after (U14) in PRO-10 did not give the stronger placement of maxima. The combined proof states the estimates actually used.

### B3.58 Growing boxes of factorial nonsquares in narrow intervals

**Plain statement:** Put $L=\log X$, $R=\log L$, $H=\lfloor R^{1/4}\rfloor$, $u=\lfloor(\log H/2)^{1/3}\rfloor$. For each fixed $\eta>0$ and all sufficiently large $X$, at least $X\exp(-R^{1+\eta})$ starts in $[X/2,X)$ have every $s(n+i)!+a^2$, $0\le i<u$, $1\le s,a\le u$, nonsquare and passing through $n+u+\lceil R\rceil$. The full intervals are disjoint, with no primes in $(n,n+u]$ and $\gg\min(1,\eta)\log R$ in $(n+u,n+H]$.

**Proof idea:** Keep offsets at which an exceptional prime causes no odd valuation in the tests. Average translations over squareclasses so enough offsets pass all character tests together. Retain a smaller admissible family and impose congruences blocking every other position. B3.26 gives many translates containing prime clusters. Wilson's formula, lifting and C7.4 give the assertion. This implies PRO-10-L13 for each fixed family, since even an arbitrarily small fixed multiple of $\log_3 n$ eventually exceeds $\log_3 n/\log_4 n$.

### B3.59 More prime hits in wider intervals

**Plain statement:** In B3.58 take $H=\lfloor L^{1/4}\rfloor$ with $u$ defined from this $H$. There are at least $X\exp(-L^{1/3})$ such disjoint intervals with $\gg\log L$ exterior prime hits through $n+H$, and every entry passes through $n+u+\lfloor L^{1/3}/(5R)\rfloor$.

**Proof idea:** Run the averaging argument with the larger offset range. The shortened modulus has logarithm at most $(1/5+o(1))L^{1/3}$ and the chosen dimension fits the uniform prime theorem. The extra count loss in B3.26 and the subtraction for actual squares both fit the stated budget. The blocker at position 1 separates the intervals. B3.27 gives greater freedom to prescribe different signs for a fixed number of rows.

### B3.60 Exact exponent range for all supported upper-neighbor tests

**Plain statement:** Both B3.58 and B3.59 can also require the following. Put $g=\lfloor c_0\log H\rfloor$ for an absolute $c_0>0$, $G=s(n+i)!/a^2$ per entry and $E=v_2(G)$. For every positive $k$ supported through $g$, $4T^k(T^k-1)=G$ has a root modulo every modulus supported through the stated endpoint exactly when $k\mid 2^{E-4}\prod_{3\le p\le g}p^{v_p(G)-1}$, the product over primes. No integer root exists.

**Proof idea:** Refine the offset choice to give each shift a separate prime factor and keep one more prime for the common factorial signs. This permits simultaneous compatible signs and a power map of index at most two at the exterior primes. The two local roots in the intermediate variable have nonsquare product there. At interior primes extract powers near 1, losing one digit per factor of the prime, down to depth two at 2 and one elsewhere. Above the stated range a single prime power obstructs both units and nonunits. An integer solution would square the original entry.

### B3.61 Three affine forms at the first six exterior primes

**Plain statement:** For $n!+1,n!+4,2n!+1$ and $10\le n\le1200$, simultaneous initial pass depths among the first six exterior primes were 0, 1, 2, 3 respectively at 1088, 89, 13, 1 indices. Only 241 reached three. Among all 460 singular local cases over $4\le n\le1200$, four passed.

**Computation:** Run the PRO-10 Appendix D program in the [replay](../docs/research/2026-12-12-pro-sources.md). It compares integer valuations and Euler powers against increasing modular precision and square tables. A zero residue alone gives no decision. The direct and modular methods agree including the failures at $(23,47)$ and $(562,563)$ for the original form with exterior valuation two.
