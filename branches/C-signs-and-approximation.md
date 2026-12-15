# C10 · What weighted prime signs can tell us

Use natural logarithms. A Brown index $i$ has $i!+1=m^2$. Its prime-power blocks in $T_i=i!/4$ go to the two consecutive factors, one sign $s_i(p)$ for each prime, with weight $w_p(i)=v_p(T_i)\log p$ and total $M_i=\log T_i$. Unless stated otherwise, orient the even side positive. A sign correlation at anchor $N\le\min I$ is $C_I=\sum_{p\le N} w_p(N)\prod_{i\in I}s_i(p)$. A model may assign signs without being a Brown solution.

### C10 Simultaneous sign tests, restrictions and controls

**Plain statement:** Test whether larger products of signs or finer pair estimates can force fewer Brown indices. This precise relaxation loses the size of the simultaneous integer representatives.

### C10.1 Pair conditions allow cubic growth in the logarithm

**Plain statement:** There are infinitely many selected indices numbering at least a constant times $(\log X)^3$ through every large $X$, with dyadic sign positive, single-row imbalance at most $\exp(-\log^2 i/(1000\log\log i))$ and pair correlation at anchor $i<j$ at most $(M_j-M_i)/2$ in absolute value.

**Proof idea:** [Build clusters](../docs/research/2026-12-11-factorial-signs.md) on spaced shells. Assign Walsh signs on the early primes, distributing prime weights nearly evenly among the sign columns. Use linear algebra and rounding to absorb the residual errors. A reserve of closely spaced logarithmic differences permits very fine adjustments of individual balances. These sign rows respect the prime powers but need not give consecutive factors.

### C10.2 A signed autocorrelation estimate in rank order

**Plain statement:** For a continuous compactly supported piecewise linear real function $f$ with nonzero integral, put $B(u)=\int f(v)f(v+u)\thinspace dv$, $\rho_f=(\int B)^2/(4B(0)J)$ with $J\ge\int|u B(u)|\thinspace du$, and $c=\log2+(\log3)/2$. The Brown count through $X$ is at most $2(\log X)^3/(3c^2\rho_f)+O_f((1+\log X)^2)$ with a fixed choice of $J$.

**Proof idea:** [Order the indices](../docs/research/2026-12-11-signed-kernel.md) in logarithmic shells and separate the signs at 3. Tensor the prime-layer vectors with short interval indicators to divide each inner product by the larger index. The off-diagonal bounds telescope in a squared logarithm. Pair the resulting Gram matrix with an autocorrelation on the ranks. The aligned coordinates at 2 and 3 supply a lower bound. Optimizing the scale and summing shells gives the claim.

### C10.3 A coefficient below 0.532706

**Plain statement:** The number of Brown indices through $X$ is bounded above by $0.532706(\log X)^3+O((1+\log X)^2)$.

**Proof idea:** In C10.2 use a signed linear spline on the [specified integer data](../docs/research/2026-12-11-signed-kernel.md#exact-kernel-certificate). Its autocorrelation is a sum of translates of one cubic spline. Integrate the translates and bound their absolute first moment term by term. The rational ratio exceeds $0.8107017514$, and positive logarithm series give the stated coefficient. This improves the coefficient in the project's symmetric cosine draft, keeping the cubic power of the logarithm.

### C10.4 Fourier positivity survives a small signed perturbation

**Plain statement:** For the cosine on $[-1,1]$ given by $\cos(\pi x/2)$, add a small constant negative value just beyond both ends on intervals of fixed length in $(0,1/10]$ and take zero elsewhere. For its autocorrelation $B$, the Fourier transform of $K(u)=B(u)-|u|\thinspace|B(u)|$ stays strictly positive and $\int K/B(0)>8/\pi^2$ for all sufficiently small positive perturbation sizes.

**Proof idea:** At zero perturbation a Gram representation gives strict positivity at bounded frequencies. A point mass in the second derivative controls the high frequencies. The negative part of the perturbed autocorrelation has second derivative tending to zero in total variation. The [first-order gain](../docs/research/2026-12-11-signed-kernel.md#separate-check-of-the-fourier-positivity-idea) in the integral exceeds the possible loss from this negative part. C10.3 uses a separate rational certificate.

### C10.5 Integer bounds on all higher sign correlations

**Plain statement:** For $k\ge3$ distinct Brown indices with $N\le\min I$, let $V=\log T_N$, $e=\log(8\max_{i\in I} i!/N!)$ and $s=\lceil k/2\rceil-1$. Then $|C_I|\le(1+o(1))\sqrt{2sVe}$ uniformly as $N\to\infty$ when $se=o(V)$, with the finite version in the proof's equation (1).

**Proof idea:** Take the product of the square roots on the selected indices and approximate its Taylor series at zero by [integer Padé polynomials](../docs/research/2026-12-11-joint-signs.md). Counting integer vectors gives both the order of contact and a height bound. A nonzero norm polynomial with small coefficients cannot vanish at the large factorial argument. Prime powers on the two signs divide the two resulting nonzero integers to high order. Optimize the order to bound the imbalance. The finite size hypothesis matters even at the known triple.

### C10.6 Few solutions on shorter intervals

**Plain statement:** Write $L=\log N$, $M=\log L$ and $T=\log M$. For any fixed $c>0$, the interval $[N,N+cNT^2/(L^2M)]$ contains $O_c(M)$ Brown indices. On $[N,N+cNT^2/L^2]$ the count is at most $L^{1/r+o(1)}$ for each fixed integer $r\ge2$ and $0<c<1/(2r-2)$.

**Proof idea:** [Group subsets](../docs/research/2026-12-11-joint-signs.md#parity-collisions-of-low-weight-words) of the indices according to their product signs on the first primes. Positivity gives a lower bound using the total weight of those primes. Apply C10.5 to symmetric differences within one group. For the shorter interval take subsets in a small fixed fraction of the available rows to balance entropy and correlation. For the longer one take exactly $r$ rows. These interval results alone do not improve C10.3 globally.

### C10.7 A regular model passing the joint tests

**Plain statement:** Sign rows of order $(\log X)^3$ through $X$ can satisfy C10.1 and every instance of the finite inequality in C10.5 when its size condition holds, over all subsets and admissible anchors.

**Proof idea:** [Take regular spacings](../docs/research/2026-12-11-regular-signs.md) on separated shells. A triangular binary permutation keeps the contributions of heavy primes small even for higher products. Gaussian signs with specified small pair correlations on two staggered partitions cancel the near-pair errors. Concentration controls all the subsets simultaneously. Finish the individual balances on a reserved supply of primes. This is a counterexample to the sufficiency of those tests for improving the global exponent, without any assertion about the true number of solutions.

### C10.8 Stable bands for small squarefree parts

**Plain statement:** Fix $0<\delta\le1$ and $C>0$. Count Brown indices through $X$ where either factor of the consecutive split has squarefree part at most $\exp(Cn/(\log n)^\delta)$. The limsup after multiplying this count by $(\log\log X)^2/(\log X)^3$ is at most $1.644666/\delta^2$.

**Proof idea:** [Use prime bands](../docs/research/2026-12-11-stable-bands.md) with small odd exponents unchanged in a short interval. Orient away from the small squarefree part so all but a small total weight points the same way. Project onto one line and shrink each row to equalize the projection. This permits signed autocorrelations in the rank bound. Summing successive intervals gives the estimate, which includes the case of a squared upper neighbor.

### C10.9 A biased assignment in any fixed set of exponent bands

**Plain statement:** Let $0<\delta\le1$, $0<\eta<1/2$ and $\sum_{k\le x,k\in\mathcal K}1/(k+1)\sim d\log x$ for a fixed set of positive integers with $d>0$. Count Brown indices where one side receives at least fraction $1/2+\eta$ of block weight with exponent in $\mathcal K$ through $(\log n)^\delta$. The limsup under the normalization of C10.8 is at most $1/(48\rho_f\eta^4d^2\delta^2)$ for the spline in C10.3.

**Proof idea:** The prime number theorem gives the same leading weight for the full selected bands and their stable portion. Orient the majority side consistently. Its projection on the stable direction retains at least a fraction $2\eta-o(1)$ of full alignment. The squared projection enters twice in the [counting estimate](../docs/research/2026-12-11-stable-bands.md), giving the fourth power.

### C10.10 Exact check of the signed profile

**Plain statement:** For the specified 135 integer spline values the scaled moments $(S,3b,30J)$ are $(3772416400,144642660,2730638790132)$. The target ratio fails on replacing the values by their absolute values.

[Run the certificate](../scripts/analytic/signed_rank_kernel.py) with `python3 -I scripts/analytic/signed_rank_kernel.py`. The two autocorrelation calculations use ordinary sums and packed integer multiplication.

### C10.11 A height obstruction on an elliptic quotient

**Plain statement:** For $a=N+1$, $Q=(1+4t)(1+4at)(1+4a(a+1)t)$ and fixed integer $\delta\ge1$, take integer polynomials $A,B$ of degrees at most $d,d-2$, not both zero. If $A+B\sqrt Q$ has order at least $2d-\delta$ at zero on the positive branch, its coefficient logarithmic height is at least a constant depending on $\delta$ times $d^2\log a$ for sufficiently large $a$ and sufficiently large powers of two $d$.

**Proof idea:** Repeated doubling on the [elliptic quotient](../docs/research/2026-12-11-height-obstruction.md) forces quadratic height growth of the designated point. Check the bad specializations and control cancellation by resultants. A small coefficient pair would supply a function whose zero at the point leaves a bounded residual divisor. Its points would have low height. Their sum contradicts the doubling bound. This tests the three actual factorial ratios independently of their being solutions.

### C10.12 A restriction on polynomial coefficients of a universal approximation

**Plain statement:** A rational linear combination of products of the $k\ge2$ formal square roots $\sqrt{1+R_i t}$, with polynomial coefficients in independent $R_2,\ldots,R_k$ and $R_1=1$, vanishes to order $m\ge1$ identically in those parameters. Then each coefficient monomial has total degree at least $\lceil(\lfloor m/2\rfloor-k+1)/2\rceil$.

**Proof idea:** [Group by homogeneous degree](../docs/research/2026-12-11-nested-jets.md#a-restriction-on-a-universal-padé-argument) in the independent ratios. Taking a square norm separates the first radical at low degrees. Replace the other variables by squares minus one. Their polynomial must have high multiplicity at the all-one point, bounding its degree from below. This does not forbid using quotients of successive ratios.

### C10.13 Exact dyadic pivots of nested square-root products

**Plain statement:** Put $s_i=(\sqrt{1+4R_i t}-1)/2$ and list products of distinct $s_i$ in binary mask order. For $1\le m\le2^k$ the determinant of their first $m$ Taylor columns in orders $0,\ldots,m-1$ is nonzero for positive integral $R_1$ and positive even integral successive ratios $R_{i+1}/R_i$. Its exact power of two is given by the prefix formula in the proof.

**Proof idea:** Count how often each Taylor degree from the last variables can recur in a nonzero determinant term. This gives a common monomial divisor. Modulo two the square-root recursion produces only powers of two. Group rows and columns by bit count and use triangular factorization of a [Moore matrix](../docs/research/2026-12-11-nested-jets.md). Exactly one monomial realizes all minimum exponents at once. The result controls the Taylor order and leaves the large-point value open.

### C10.14 Exact replay of the dyadic pivots

**Plain statement:** On the nine specified increasing ratio lists, the prefix formula agrees with the valuations of 104 determinants, including 50 direct replays. All 255 maximal minors over the prefixes for ratios $(1,2,8)$ obey the monomial divisor bound.

[Run the replay](../scripts/approximation/square_root_jets.py) with `python3 -I scripts/approximation/square_root_jets.py`. Odd ratios and repeated roots are negative controls.
