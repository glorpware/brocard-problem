# A7 · The cost of tracking digits and the largest residue discrepancy

## Which signs can be recorded together?

**Precise link.** One attempt to extend the integer cancellation estimate A7.21 to bilinear sums is to match all the shifted floor signs after a dilation. We show that this can require almost all the information in the original integer. The conclusion concerns matching particular arrays of signs at **composite** arguments. [Proof and model](../docs/research/2026-12-11-dilation-blocks.md).

For positive integers $J,m$ take $X=2^m$, $y=\log X$, $V=\lfloor X^{1/\sqrt2}\rfloor$, $P=VX$ with $J\to\infty$ and $J^2\log J=o(y)$. Choose $n$ uniformly among integers in $[P^J,2P^J)$ and choose one or two integer multipliers $v$ independently and uniformly in $(V,5V/4]$. At integer $9X/8<x\le3X/2$ and integer $|h|\le J^K$, $K\ge3$ fixed, record one entry for a set of indices $B$ by multiplying $(-1)^{\lfloor n/[v(x+h)]^i\rfloor}$ over all chosen $v$ and $i\in B$. Use $b$ sets and $t$ consecutive shifts. The next estimates hold simultaneously over the stated choices of sets and shifts for all but a proportion $O_{A,K}(J^{-A})$ of samples, $A\ge1$ fixed.

### A7.23 Separation for individual floors

**Plain statement:** Suppose $y\le c_0J^3$, with $c_0$ sufficiently small. Take $b=\lceil Cy/J^2\rceil$ distinct singleton sets from indices $2$ through $\lfloor J/100\rfloor$ and $t=\lfloor cJ^2\rfloor$, for suitable absolute $C$ large and $c$ small. The arguments split into $\exp(o(y))$ parts within which every two distinct $x$ differ on at least $bt/100$ entries.

**Proof idea:** A nonzero short list of small integer labels on consecutive shifts has some nonvanishing low moment. The irrational relative scale of the multiplier separates distinct Taylor exponents. A partition of arguments keeps two such expansions from cancelling. Average a polynomial majorant over $n$ to control nonconstant Fourier terms, then take a union bound over close arrays.

### A7.24 Separation for groups and an entropy lower bound

**Plain statement:** If $y\log^2 J=o(J^3)$ take $t=\lfloor c_A J^2/\log^2 J\rfloor$ for sufficiently small $c_A$ depending on $A,K$, $b=\lceil100y/t\rceil$, and any disjoint groups in $\{2,\ldots,J-1\}$ each meeting the early range of A7.23. The same separation holds after dropping at most a fraction $J^{-A}$ of arguments. Under either estimate a partition predicting the arrays with fewer than $bt/300$ wrong entries with probability $1-o(1)$ for a law with point masses at most $J^{A/2}/X$ needs entropy at least $(1-o(1))\log X$, even given information of entropy $o(\log X)$.

**Proof idea:** Discard arguments close to a floor discontinuity and approximate each sign by a short Fourier sum. Every selected group includes a low index that enforces the frequency separation despite the presence of the other digits. Use a nonnegative product with constant coefficient one that grows exponentially at close pairs of arrays. Two accurately predicted arrays in the same part cannot come from different arguments. The maximal point mass bound therefore forces the asserted entropy. The proof leaves the product of all later signs as a single observable open.

## A sharp scale for randomly sampled indices

Put $L=\log X$. Take $n$ uniformly in any interval of at least $\exp(K L^{3/4})$ consecutive integers in $[X,2X)$, for sufficiently large absolute $K$. Write $E_p=v_p(n!/4)$, $b_p=E_p\log p/n$, $C_n=\log(n!/4)/n$ and $\lambda_p=\log p/(p-1)$. The A7.9 discrepancy is
$$
 \mathcal D_n=\sup_{\substack{h\ge1,\ u\bmod h\\0\le a\le b\le1}}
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
