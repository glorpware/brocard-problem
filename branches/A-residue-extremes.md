# A7 · The cost of tracking digits and the largest residue discrepancy

## Which signs can be recorded together?

**Precise link.** One attempt to extend the integer cancellation estimate A7.21 to bilinear sums is to match all the shifted floor signs after a dilation. We show that this can require almost all the information in the original integer. The conclusion concerns matching particular arrays of signs at **composite** arguments. [Proof and model](../docs/research/2026-12-11-dilation-blocks.md).

For positive integers $J,m$ take $X=2^m$, $y=\log X$, $V=\lfloor X^{1/\sqrt2}\rfloor$, $P=VX$ with $J\to\infty$ and $J^2\log J=o(y)$. Choose $n$ uniformly among integers in $[P^J,2P^J)$ and choose one or two integer multipliers $v$ independently and uniformly in $(V,5V/4]$. At integer $9X/8<x\le3X/2$ and integer $|h|\le J^K$, $K\ge3$ fixed, record one entry for a set of indices $B$ by multiplying $(-1)^{\lfloor n/[v(x+h)]^i\rfloor}$ over all chosen $v$ and $i\in B$. Use $b$ sets and $t$ consecutive shifts. The next estimates hold simultaneously over the stated choices of sets and shifts for all but a proportion $O_{A,K}(J^{-A})$ of samples, $A\ge1$ fixed.

### A7.23 Separation for individual floors

**Plain statement:** Suppose $y\le c_0J^3$, with $c_0$ sufficiently small. Take $b=\lceil Cy/J^2\rceil$ distinct singleton sets from indices $2$ through $\lfloor J/100\rfloor$ and $t=\lfloor cJ^2\rfloor$, for suitable absolute $C$ large and $c$ small. The arguments split into $\exp(o(y))$ parts within which every two distinct $x$ differ on at least $bt/100$ entries.

**Proof idea:** A nonzero short list of small integer labels on consecutive shifts has some nonvanishing low moment. The irrational relative scale of the multiplier separates distinct Taylor exponents. A partition of arguments keeps two such expansions from cancelling. Average a polynomial majorant over $n$ to control nonconstant Fourier terms, then take a union bound over close arrays.

### A7.24 Separation for groups and an entropy lower bound

**Plain statement:** If $y\log^2 J=o(J^3)$ take $t=\lfloor c_A J^2/\log^2 J\rfloor$ for sufficiently small $c_A$ depending on $A,K$, $b=\lceil100y/t\rceil$, and any disjoint groups in $\lbrace2,\ldots,J-1\rbrace$ each meeting the early range of A7.23. The same separation holds after dropping at most a fraction $J^{-A}$ of arguments. Under either estimate a partition predicting the arrays with fewer than $bt/300$ wrong entries with probability $1-o(1)$ for a law with point masses at most $J^{A/2}/X$ needs entropy at least $(1-o(1))\log X$, even given information of entropy $o(\log X)$.

**Proof idea:** Discard arguments close to a floor discontinuity and approximate each sign by a short Fourier sum. Every selected group includes a low index that enforces the frequency separation despite the presence of the other digits. Use a nonnegative product with constant coefficient one that grows exponentially at close pairs of arrays. Two accurately predicted arrays in the same part cannot come from different arguments. The maximal point mass bound therefore forces the asserted entropy. The proof leaves the product of all later signs as a single observable open.

## A sharp scale for randomly sampled indices

Put $L=\log X$. Take $n$ uniformly in any interval of at least $\exp(K L^{3/4})$ consecutive integers in $[X,2X)$, for sufficiently large absolute $K$. Write $E_p=v_p(n!/4)$, $b_p=E_p\log p/n$, $C_n=\log(n!/4)/n$ and $\lambda_p=\log p/(p-1)$. The A7.9 discrepancy is

$$
\mathcal D_n=\sup_{\substack{h\ge1,\ u\bmod h\cr0\le a\le b\le1}}
 \left|\frac1{C_n}\sum_{n^a<p\le n^b} b_p\mathbf1_{E_p\equiv u\bmod h}
                  -\frac{b-a}{h}\right|.
$$

The integer modulus, residue and band may depend on $n$. [Complete proof and description of the limit](../docs/research/2026-12-11-uniform-law.md).

### A7.25 Small primes and moving Fourier parameters

**Plain statement:** For any fixed number of distinct primes $p\le2L$ and arbitrary real $\omega,\alpha_p$, if some $\alpha_p$ has distance at least $L^{-3/10}$ from the nearest integer then $|\mathbb E\exp(2\pi\mathrm i(\omega n+\sum\alpha_p E_p))|\le\exp(-L^{1/10})$ for all large $X$. Fixed lists of exponents therefore converge jointly modulo any fixed integer to independent uniform residues.

**Proof idea:** In the digit expansion at one prime at least one of two successive phases is separated at the required scale. This contracts every Fourier coefficient on a long complete block, even with a linear twist. After differencing, truncate the carries and use CRT to factor the means over residues. Parseval bounds the mean square of the remaining cyclic correlation at the selected prime.

### A7.26 A simultaneous dyadic estimate

**Plain statement:** For $4\le P\le\exp(C_0L^{3/4})$ with $C_0$ the cutoff constant in the proof, the root mean square of the supremum of $|\sum_{p\in I}\lambda_p(\mathbf1_{E_p\equiv u\bmod h}-1/h)|$ over all $h,u$ and intervals $I\subseteq(P,2P]$ is $O(P^{-1/200})$.

**Proof idea:** For small moduli use Fourier expansion and an interval decomposition. For large moduli the exact digit sums of many matching primes would have to lie on a common line modulo the modulus. At small primes use the moving-frequency estimate to bound the probability of such tuples. At larger primes condition successively on the bottom digits, tracking compatibility of the congruences modulo $p-1$. See §3 for the two ranges.

### A7.27 Only the two ends matter in the limit

**Plain statement:** For each fixed $r\ge2$ the $L^r$ norm of the supremum of $|\sum_{p\in I} b_p(\mathbf1_{E_p\equiv u\bmod h}-1/h)|$ over all $h,u$ and $I\subseteq(B,n/B]$ goes to zero as $X\to\infty$ followed by $B\to\infty$. The full discrepancy $C_n\mathcal D_n$ has $L^r$ norm $O(r)$, with an absolute constant.

**Proof idea:** Sum A7.26 over the small bands after interpolating with the trivial estimate. Use A7.13 in the middle and a short Fourier majorant for large moduli. Near $n$ only the first floor matters and complete groups have mass asymptotic to $1/(j+1)$ for floor value $j$. For the discrepancy the residual uncentered trend is affine in the log coordinate, so both extrema are attained to small error on the two ends.

### A7.28 The sharp sampled discrepancy and its law

**Plain statement:** Uniformly in the allowed sampling intervals, $(\log n)\mathcal D_n$ converges in law and in all positive moments to an unbounded random variable almost surely at least $\log2+(\log3)/2$, with a uniformly bounded positive exponential moment. Thus the root mean square of $\mathcal D_n$ is asymptotic to a positive constant divided by $\log X$. Replacing $n!/4$ by $n!$ gives the same limiting law.

**Proof idea:** For bounded moduli the finite small-prime residues converge by A7.25 and the largest prime bands have a deterministic limit. To let the modulus escape, rule out three simultaneous matches using a determinant of digit sums and a divisor count. Two matching primes can still contribute the combined weights at two and three. Couple the finite endpoint laws with independent uniform profinite residues and use A7.27 to pass to the limit. The event that every small exponent is even gives unbounded support. The law leaves individual exceptional indices uncontrolled.

## Integer parity with small dilations

Use $L=\log n$, $M=\log L$, $C(LM)^{2/3}\le l=\log P\le L/M$, $J=\lfloor L/l\rfloor$ as in A7.21. Define $g_i(m)=(-1)^{\lfloor n/m^i\rfloor}$ and $f=\prod_{i=1}^J g_i$. For sufficiently small fixed $\eta,\kappa>0$ and sufficiently large $C$, put $Q=\exp(\eta l/J^2)$ and $Z=\exp(\kappa l/(J^2 M))$. See [the improved entropy argument](../docs/research/2026-12-11-trajectory-offsets.md) and [the dilation formulas](../docs/research/2026-12-11-small-dilations.md).

### A7.29 Shifted sample positions and the cost of periods

**Plain statement:** The integer estimates A7.21–22 hold with error $O(P/Z)$. In the abstract estimate (8) of the trajectory proof, $l\ge C_0 J^2 M V$ suffices for $V\ge M$, and the even periods may have $\sum_{s\le d}\log q_s\le cl/8$ in place of the old individual upper bounds, with $c$ as in (7).

**Proof idea:** Pick an admissible position within a small distance of each nominal sampling point, separately for each argument. This concentrates the branching entropy being charged at each update within logarithmic width $O(M)$. Average the update grid over translations to pay only a small fraction of the full entropy. The initial partition pays for each period just once. The refined cells then contradict the lower information bound from one late coefficient exactly as in the trajectory proof.

### A7.30 Main term for a pair of small dilations

**Plain statement:** For $v,w\le Q$ positive integers with reduced ratio $a/b$, let $B_r=(ab)^{-r(r+1)/2}$ for odd $ab$, zero otherwise. On any interval with $vx,wx\in(P,2P]$, summing $\mathrm e(\theta x) f(vx)f(wx)$ over integers gives $B_{J-1}$ times the sum with both $f$ replaced by $g_J$, up to $O(P/(vZ))$ uniformly for real $\theta$. When $n/P^J>P^{9/10}$ the main term can be replaced by $B_J$ times the plain exponential sum.

**Proof idea:** Expand the earliest pair of signs after smoothing. A nonzero combined frequency controls the later phases by a common polynomial with suitable even periods, using A7.29. If the reduced ratio would require too large a period, the earlier constant frequencies needed to get there are absent. A second derivative bound handles the final moving terms. A zero combined frequency contributes an explicit mean for the two dilations, whose product gives the stated factor.

### A7.31 Bilinear sums and arbitrary multiplicative weights

**Plain statement:** For $I\subseteq(P,2P]$ an interval, $1\le D\le Q/2$ and arbitrary coefficients bounded by one, the bilinear sum of $c_v d_x\mathrm e(\theta vx) f(vx)$ over $D<v\le2D$, $vx\in I$ is $O(P(D^{-1/2}+Z^{-1/2}))$. For any multiplicative $h$ bounded by one, the sum of $h(m)\mathrm e(\theta m)f(m)$ on $I$ is $O(P/\log Q)$.

**Proof idea:** Apply Cauchy–Schwarz in the longer variable. The pair main terms sum to $O(D)$ in coefficient size by grouping ratios. For multiplicative weights, split at a largest small prime, bound repeat factors separately and insert a square sieve weight for forbidden primes. Common dilation by the resulting divisors preserves the reduced pair and allows exact reassembly of the main term. The bound still exceeds prime scale by order $J^2$.

## What is missing from a transfer to primes?

**Precise link.** If the same estimates on perturbed arrays of digit arguments allow parity $+1$ at every prime, an argument to reach parity cancellation on primes needs more input. Use integers $P,J$, $n=P^J$, $l=\log P$ with $J\to\infty$ and $J^2(\log J)^2\ll l=o(J^3)$. Set $U=l/J^2$, $M=\log\log n$. All tests below allow subintervals of $(P,2P]$ and real linear twists. See [the real arrays](../docs/research/2026-12-11-prime-transfer-barrier.md) and [the integer numerators](../docs/research/2026-12-11-common-numerator-barrier.md) for precise uniformities.

### A7.32 A signed substitute for prime detection

**Plain statement:** There is a real weight $A$ bounded by one, equal to one at primes and supported on integers with no prime factor through $P^{1/10000}$, with every linear exponential sum $O(P\exp(-c\sqrt l))$. This holds for every sufficiently large integral $P$.

**Proof idea:** Subtract from the primes a weighted model using three prime factors, of which two lie in a fixed range of powers of $P$. On major arcs use the progression formula with the real exceptional term retained. Its two short-factor moments reproduce the required exceptional contribution, since the two negative signs cancel. On minor arcs split the prime weight by the Vaughan identity and use rational separation. Partial summation removes a logarithm.

### A7.33 Real arrays with prime parity fixed

**Plain statement:** There are real arrays at distance at most $2P^{1/4}$ from $n/m^i$, with the last digit argument unchanged, satisfying all five tests of the real-array proof. These include integer parity cancellation even under small dilations, smooth prime and bilinear cancellation, and correlation $O(P/\log P)$ with every bounded multiplicative weight of modulus at most one, yet full parity is $+1$ at every prime.

**Proof idea:** Perturb the digit arguments independently before weighting by one plus $A(m)$ times the full sign. This forces prime parity and leaves every proper marginal unchanged. The coefficient from each sign in a smooth test contracts even close to half-integer frequencies. The support of $A$ makes distinct small dilations orthogonal in expectation. Concentration on finitely many approximating tests and the A7.31 sieve finish the argument.

### A7.34 Smooth estimates on individual progressions

**Plain statement:** For the genuine arguments $n/m^i$ the smooth prime and integer estimates (4) of the integer-numerator proof hold with right sides divided by $q$ on any one residue class modulo $q$ with $\log q\le100\lfloor\sqrt M\rfloor^2 U$. The paired dilations use the same coefficient vector, with first nonzero coefficient at an index below $J$.

**Proof idea:** A derivative of the first frequency dominates the later ones even on progression segments. Its size after scaling to the segment gives the same exponential saving by the Karatsuba derivative test. In the last bilinear term of the Vaughan decomposition, the two outside variables must agree modulo $q$ and the inner variable lies in a single residue class. This pays for the denominator after Cauchy–Schwarz.

### A7.35 Coherent digits at each integer still allow maximal prime bias

**Plain statement:** There are integers $n_m$ with $0\le n-n_m\le2m^{J-1}$, $n_m\equiv n\bmod 2m^{\lfloor\sqrt M\rfloor}$, for which $n_m/m^i$ satisfy all tests (2)–(5) of the integer-numerator proof and have full parity $+1$ at all primes. The numerator may vary between arguments.

**Proof idea:** Vary the numerator by a multiple of the indicated modulus, coupling the later base $m$ digits to independent continuous digits. Tilt the probability by the full parity as in A7.33. To handle real frequencies, use interpolation to separate sparse near-resonances from intervals with small-denominator rational approximations. On the latter intervals use A7.34 on each residue class and sum by parts. The shared coefficient vector in the two-dilation bound matters, since $Y_1(2x)-3Y_1(3x)/2$ is integral by the prefix congruence. A finite approximation and concentration argument gives simultaneous choices.
