# C10 · Moving signs and nearby solution indices

**Precise link.** At a Brown index $i$, write $i!/4=u_i(u_i+1)$ and $S_i=\log\min(\operatorname{sf}(u_i),\operatorname{sf}(u_i+1))$, using the product of primes of odd exponent. A doubled index has $u_i+1$ square and $S_i=0$. Give a full prime power sign $s_i(p)=-1$ on the factor with smaller squarefree part and $+1$ on the other. Put $Y_i(p)=-(-1)^{v_p(i!)}$, $w_p=(\log p)/p$, $L=\log N$ and $M=\log L$. An odd valuation forces the positive sign except at primes dividing the small squarefree part.

### C10.15 Moving the first Legendre floor reverses the signs

**Plain statement:** For $d=\lfloor NM^2/L\rfloor/N$, consider any $k=O(L/M)$ indices in $[N,N+dN]$ and primes in a subinterval of $[N^\eta,N^{1-\eta}]$ for fixed $0<\eta<1/10$. In any bounded function of these $k$ valuation signs, replacing each first floor $\lfloor i/p\rfloor$ by $\lfloor i/p+i/N\rfloor$ changes the $w_p$-weighted sum by less than any fixed negative power of $L$, uniformly for functions bounded by one.

**Proof idea:** In [the moving parity proof, §1](../docs/research/2026-12-11-doubled.md) extend the function to the cube by independent interpolation. This makes the smoothing error at most a sum of individual errors. In each Fourier term either the translation has small phase or the first inverse power controls all relevant derivatives. Repeated differencing and convolution give enough cancellation over primes to pay for expanding all coordinates.

### C10.16 Far pairs and an obstruction to improving the error

**Plain statement:** In C10.15, for indices at distance greater than $N^{1-\eta/2}$ the weighted sign correlation is $O_\eta(Ld^2)$. The weight of simultaneous failures of the translation to reverse two signs is also $O_\eta(Ld^2)$, and the correlation error has the right order for arbitrary indices.

**Proof idea:** Only one small reduced rational ratio of first frequencies can escape cancellation. Its numerator and denominator are both at least a constant times $1/d$, which bounds the sum over its multiples. For sharpness take indices $qQ$ and $(q+2)Q$ with $q$ odd and $Q$ as in [§5](../docs/research/2026-12-11-doubled.md). The first waves alone occur in the indicated band and have mean product $1/(q(q+2))$.

### C10.17 Retaining half the moving diagonal

**Plain statement:** Fix $0\le a<1$ and a set of Brown indices with $S_i\le i^{a+o(1)}$. Under C10.15 with $\eta<(1-a)/4$, weight each full block by its logarithm, one coordinate of squared weight $\log p$ per layer. For coefficients $0\le c_i\le1$ the squared length of the sum of these signed rows on $N^{a+\eta}\le p\le N^{1-\eta}$ is at least $(1-a-2\eta)NL\sum c_i^2/2-o(NLk)$.

**Proof idea:** A stable positive projection and the pair bound limit the number of near neighbors of any row. Near pairs of valuation signs have nonnegative correlation up to $o(L)$ by separating their displacement scale, and C10.16 handles far pairs. C10.15 then splits the energy of their weighted sum equally between its positive and negative parts, to lower order. The actual signs dominate the valuation signs outside a negligible set, so the positive part survives. See [§§2–3](../docs/research/2026-12-11-doubled.md).

### C10.18 Counting when either squarefree part is small

**Plain statement:** Under the hypothesis of C10.17 the limsup of the count through $X$ times $(\log\log X)^2/(\log X)^3$ is at most $(1+a)\pi^2/12$.

**Proof idea:** For the highest primes the stable odd bands of C10.8 give a common projection. On the disjoint middle band C10.17 restores part of each diagonal term. Integrate both constraints against a nonnegative cosine translated in rank order, as in [§4](../docs/research/2026-12-11-doubled.md). The upper bound telescopes the logarithms of factorial ratios and summation over consecutive windows gives the constant. The same side need not be smaller at each index.

### C10.19 Prime cancellation for competing reciprocal powers

**Plain statement:** Let $Y=\exp(C L^{3/4})$ with $C$ sufficiently large. On any interval within $(P,2P]$, $Y/2\le P\le N$, the sums of $\exp(2\pi\mathrm i\sum_{s=1}^J A_s/x^s)$ on integers and on primes weighted by $\log p$ are $O(P\exp(-b(\log P)^3/L^2))$ for some absolute $b>0$, whenever $J\le2L/\log P$ and $P^{.45}\le\max_s |A_s|P^{-s}\le N^3$ for real $A_s$.

**Proof idea:** Apply the convolution and derivative test of A7.12. Instead of choosing a single dominant power, interpolate each normalized derivative as a polynomial in the reciprocal variable. Its largest coefficient gives a bound for the length of the set where that derivative is too small. Delete those short intervals and apply the derivative estimates on each remaining interval. See [the sharp gap proof, §1](../docs/research/2026-12-11-sharp-gap.md).

### C10.20 Correlation with bounded error at every small displacement

**Plain statement:** Uniformly for integers $1\le h\le N/Y$ and real $Y\le y\le N$, the sum of $w_pY_N(p)Y_{N+h}(p)$ over $y<p\le N$ equals $\log(N/\max(y,h))+O(1)$. The two corresponding single sums are $O(1)$.

**Proof idea:** On $p\le h^{2/3}$ approximate each sign separately under a second moment bound, with a cap to prevent the first two frequencies from almost canceling. C10.19 handles simultaneous phases even with coinciding sizes. Above that range changes in the higher floors cost little. Replace the first-floor product by its integral and average one square wave against its translate, freezing the displacement for one period at a time. See [§§2–3](../docs/research/2026-12-11-sharp-gap.md).

### C10.21 A lower bound for gaps between two small-part solutions

**Plain statement:** For any Brown indices $N,N+h$ with $h>0$ and $N$ sufficiently large, $y\max(y,h)\gg N$ for all $y\ge\max(Y,S_N,S_{N+h})$. In particular if both $S$ are at most $N^a$ for fixed $0<a<1/2$, then $h\gg N^{1-a}$, while two square-neighbor solutions have $h\gg N/Y$.

**Proof idea:** For $h\le N/Y$ the common positive layers have weight $N(L+O(1))/4$ by expanding both indicators and using the product divisibility bounds. Above $y$, odd valuations force both signs except at primes of bounded total $w_p$ mass. Insert C10.20 to count the forced common positive layers. Exponentiating gives [the result](../docs/research/2026-12-11-sharp-gap.md), immediate also for the other displacements.


## Recovering more of the diagonal

For the rest of this branch fix $B>0$, $0<\gamma\le1/4$. Count Brown indices satisfying

$$
S_i\le\exp(B(\log i)^{1-\gamma}).
$$

Use any $k\le L$ of them in $[N,N+N/L]$, and put $\alpha=C L^{-\gamma}$ for a sufficiently large constant. Let $\mu$ give prime $p\le N$ mass $w_p/L$ and write $U=\sum_i Y_i$, $V=\sum_i s_i$ over the chosen indices. See [the four-index argument](../docs/research/2026-12-11-four-motion.md) for the ratio constraint and [the higher-product argument](../docs/research/2026-12-11-high-motion.md) for general tuple sizes.

### C10.22 Higher products of the moving signs

**Plain statement:** For each fixed $r\ge1$ the $\mu$-integral of a product of $r$ distinct chosen valuation signs is $O_r(\alpha)$. Each valuation sign differs from its actual sign in mass $O(\alpha)$, and distinct indices have distance at least $N\exp(-\alpha L)$.

**Proof idea:** Above $\exp(\alpha L)$ the actual sign dominates the valuation sign except on exponentially small mass. The two individual averages there are small by C10.20, balance of the split and the small mass below the cutoff. This bounds the absolute difference. Use C10.5 for products of actual signs of order at least three, with the direct balance and divisibility estimates in smaller orders. The gap follows from C10.21 anchored at the smaller index.

### C10.23 A rational relation forced by nearly equal pair sums

**Plain statement:** Let $L^{-\gamma/2}\le\delta\le1/2$. Suppose two disjoint pairs of chosen indices have sums within $N^{1-\delta}$ of one another and positive within-pair differences $d,e$. There exist coprime positive integers $a,b$ with $ab\ll1/\delta$ and $|bd-ae|\le4N\exp(-3\alpha L)$.

**Proof idea:** Expand the first floor of each valuation sign in odd harmonics of bounded size growing as $L^{2/5}$. The near equality produces a positive contribution on the highest band of primes. Controlling the lower bands needs either a separate second-floor calculation or the cancellation in C10.19. By C10.22 this contribution needs a counterterm. All possible counterterms on the first floor lie over one reduced ratio by the gap, and their total coefficient is $O(1/(ab))$. This gives the stated constraint.

### C10.24 A fourth moment and a smaller exponent

**Plain statement:** The number of qualifying indices through $X$ is $O_{B,\gamma}((\log X)^{3-\gamma/2}(\log\log X)^2)$. In particular the power is $23/8$ when $\gamma=1/4$.

**Proof idea:** C10.23 fixes the other pair up to order once the first pair and the rational ratio are given. This bounds the number of near coincidences of pair sums. On successive strips of prime sizes the close sums then give a fourth moment bound for $U$, and the other frequencies cancel by C10.19 or the first-floor integral. Any cancellation in passing from $U$ to $V$ costs energy on small primes because the full rows are balanced. Add the common positive bands at large primes and compare with the upper bound from pairwise divisibility.

### C10.25 Common tests for tuples without a short relation

**Plain statement:** Fix an integer $s\ge2$ and let $C_s\alpha\le\delta\le1/2$ with $C_s$ sufficiently large. Among ordered $s$-tuples of chosen indices with sums in an interval of length $N^{1-\delta}$, at most $O_s(1/\delta)$ have every nonzero integer linear combination with coefficients of absolute value at most a suitable fixed $Q_s$ larger in absolute value than $N^{1-\delta/4}$.

**Proof idea:** On a high band the signs use just one floor. Test all tuple products against a common phase at the target sum. A fixed smoothing leaves a contribution from the first harmonic in each position, while the assumption discards every other short combination. After identifying permutations, distinct products have small inner products on the full range by C10.22. Apply Cauchy–Schwarz against the common phase restricted to the band.

### C10.26 Near equal sums of arbitrary fixed length

**Plain statement:** Fix $s\ge2$ integral and $\Delta=L^{-\gamma(1-1/s)}$. For every $\Delta\le\delta\le1/2$ the number of pairs of ordered $s$-tuples with sums within $N^{1-\delta}$ is $O_s(k^s/\delta)$, including repetitions.

**Proof idea:** C10.25 handles the tuples without an internal relation. For each of the boundedly many possible relations majorize the two short intervals using two nonnegative Fourier kernels. Interpolate between second and full moments and apply Hölder on the nonzero coordinates of the relation. After dividing counts by $k^s$, the cost is the count at $\delta/4$ raised to $(s-2)/(s-1)$, regardless of the support size. This strict contraction lets the trivial bound at a coarser scale suffice.

### C10.27 A count with exponent approaching eleven quarters

**Plain statement:** For every fixed integer $s\ge2$ the count of qualifying indices through $X$ is $O_{B,\gamma,s}((\log X)^{3-\gamma+\gamma/s}(\log\log X)^{1+1/s})$. In particular for every fixed $\epsilon>0$ the count where either neighbor is a square is $O_\epsilon((\log X)^{11/4+\epsilon})$.

**Proof idea:** With $\Delta$ as in C10.26 use the primes from $\exp(10\alpha LM)$ to $N^{1-2\Delta}$. C10.26 bounds the $2s$-th moment of $U$ there by $O_s(k^sM^{2s+1})$. When replacing $U$ by $V$, divide at a threshold for $|U|$ and pay for the tail with this moment. The small-prime squared norm of $V$ absorbs the remaining error, retaining all but a small fraction of the diagonal. The disjoint highest odd bands now force $k\ll_s L\Delta M^{1+1/s}$, and summing windows proves the count. The proof takes $s$ fixed before the limit and says nothing about the complementary family with larger $S_i$.

## Relations between the labels of neighboring solutions

For the next four statements take distinct Brown indices $i_1,\ldots,i_k$ in $[N,N+H]$ with $1\le H\le N/L^2$, $L=\log N$, $M=\log L$. At each choose either one of the two consecutive factors, and write $d_j$ for its squarefree part. Here the chosen factor always gets the negative sign. Put $D=\operatorname{sf}(N!)$. [Proofs for gaps and ranks](../docs/research/2026-12-11-motion-gap.md).

### C10.28 Odd products on the full parity range

**Plain statement:** For fixed $k$ and $\exp(C_k L^{3/4})\le y\le N$ with $C_k$ sufficiently large, every product of an odd number of distinct valuation signs $Y_{i_j}$ has weighted sum $O_k(1)$ over $y<p\le N$. The pair sums are $\log(N/\max(y,|i_j-i_l|))+O(1)$ for $j\ne l$. These estimates hold without assuming the indices are solutions.

**Proof idea:** Approximate each square wave on the reciprocal powers by a bounded polynomial. The first harmonics in an odd product cannot cancel because the indices are close and the first frequencies odd. C10.19 gives uniform control even when several reciprocal powers have comparable coefficients. For pairs use the frequency cap of C10.20, permitted by the window length.

### C10.29 A weighted product of all pairwise gaps

**Plain statement:** Under C10.28 let each $\log d_j\le y$, or more generally let the total $w_p$ mass above $y$ on each label be at most a fixed $B$. For $c_j\ge0$, $\lambda=\min_{\epsilon_j=\pm1}|\sum_j c_j\epsilon_j|$, we have $2\sum_{j<l}c_jc_l\log(N/\max(y,|i_j-i_l|))\le(\sum_jc_j^2-\lambda^2)\log y+O_{k,B}((\max c_j)^2)$. In particular $\prod_{j<l}(N/\max(y,|i_j-i_l|))\ll_{k,B} y^{\lfloor k/2\rfloor}$.

**Proof idea:** On the attainable sums $t$ of the weighted signs, $(t^2-\lambda^2)\mathbf1_{t>0}$ is nondecreasing. Compare this function on the valuation signs above $y$ to its value on the actual signs over all primes, paying only bounded error after normalization. C10.28 removes the odd part on the first range and C10.5 removes the nonconstant terms for actual signs. The even part on the first range supplies all pairwise gaps.

Take $r\ge2$ independent vectors $(b_v,a_{v1},\ldots,a_{vk})$ over the two-element field. Write $q_v=\operatorname{sf}(D^{b_v}\prod_j d_j^{a_{vj}})$, $S=\log\operatorname{rad}(\prod_v q_v)$.

### C10.30 Rank required in a short cluster

**Plain statement:** For fixed $k$, $\max(H,S)\gg_k N^{1-2^{1-r}}$. For $H\le N/(L^2M)$ the implied constant can be absolute and $k,r$ may grow. In particular for fixed $a<1/2$ and $H\le N^a$, at most one nonzero vector has $\log q_v\le N^a$, so the squareclass rank of $D,d_1,\ldots,d_k$ is at least $k$.

**Proof idea:** Above the window length simultaneous odd valuation at the two endpoints forces it throughout the window. Away from the product support the sign word there must solve $r$ affine equations. An expansion of the indicator and C10.5 bound the mass by $2^{-r}L$ up to an error controlled by C10.6. Compare to the endpoint mass from C10.28, which here requires only two indices. Exponentiating gives the power of $N$.

### C10.31 Rank and gaps for three solutions

**Plain statement:** Let $k=3$, $N=\min i_j$, $2\le r\le4$ and $y=\max(S,\exp(C_3 L^{3/4}))\le N$. Then $y\prod_{j<l}\max(y,|i_j-i_l|)\gg N^{4-2^{3-r}}$. Three equal chosen squarefree parts would require $H\ge N^{2/3-o(1)}$, regardless of their common size.

**Proof idea:** Use the same affine equations on primes of odd valuation at all three indices. Expand the product of the three indicator functions and apply C10.28. This retains information on each gap even below the full interval length. For three equal labels take the two independent products comparing the first to each other one.

## A fourth-root approximation at a pair

Now choose one factor $A$ at $n-h$ and one $B$ at $n$, both Brown indices, $h\ge2$. Let $u=\operatorname{sf}(AB)$. [Proofs and small control](../docs/research/2026-12-11-quartic-pair.md).

### C10.32 An obstruction for a moving rational center

**Plain statement:** Let $a,b$ be positive integers, $E=\max_{0\le j<h}|a-b(n-j)|$ and fix $0<c<1/16$. For all sufficiently large $n$, if $(h+2)\log(32E)\le c\log a$ then $(a/b)^h u^2$ cannot be a rational fourth power. Thus when $4\mid h$ and $(h+2)\log(32(h-1))\le c\log n$, the two labels differ.

**Proof idea:** The gcd of the chosen factors has logarithm one quarter of $\log((n-h)!)$ up to an error $O(h\log n)$. Dividing it out and taking square roots of the remaining square parts gives a much smaller denominator. The fourth-power assumption would yield an exceptionally accurate rational approximation to a fourth root of a product at $1/a$. A Padé construction following D3.26 gives two independent rows after sufficiently few differentiations. The resulting integer inequality contradicts the approximation at the stated margin.

### C10.33 Independence across a short gap divisible by four

**Plain statement:** Fix $0<c_0<1/(2\log2)$. If $4\mid h$ and $h\le c_0\log\log n$, eventually the four neighboring squareclasses at the two indices are linearly independent after deleting square singletons. At most one singleton is square.

**Proof idea:** C10.32 eliminates every two-label relation across the indices. A four-label relation would make the factorial ratio square, impossible from the difference of the two square equations at such a small gap. A triple relation forces one remaining label to equal the squarefree part of the factorial ratio. A5.27 requires more primes above $\sqrt n$ in this label than there are positions of the necessary parity in the gap. A pair within one index has product in the nonsquare factorial class.

## Small reciprocal weight after common exceptions

For the next three entries, take $L=\log N$ and a Brown index $i\in[N,N+N/(100L)]$. Write $d_i$ for the squarefree part of either neighbor of $i!/4$, chosen separately at each index, and $W(S)=\sum_{p\in S}\log p/p$. Allow a common exceptional set $\Omega$ of primes through $N$, and write $R_i=\lbrace p\le N:p\mid d_i\rbrace\setminus\Omega$. See [the proof](../docs/research/2026-12-11-diffuse-labels.md).

### C10.34 A common exceptional set and individual sparse errors

**Plain statement:** Suppose $W(\Omega)\le B L^{1-\gamma}$ and $W(R_i)\le B L^{(1-\gamma)/2}$ for fixed $B>0$, $0<\gamma\le1/4$. The number of such indices on the window is $O_{B,\gamma,\epsilon}(L^{1-\gamma+\epsilon})$ for each $\epsilon>0$.

**Proof idea:** Align the dyadic block by retaining one of two orientations. Outside the exceptional set only one direction of sign error requires a prime in the label. This still gives a gap and enough fixed-order joint bounds to run the high-moment argument. Restore the exact factorial measure and retain half the energy on the complement, including the dyadic atom. Its contribution beats the pair-error constant. Taking the moment order large enough gives the power saving.

### C10.35 Qualitative endpoint of the weight test

**Plain statement:** If $W(\Omega)=o(L)$ and $W(R_i)=o(\sqrt L)$ uniformly over the counted family, the number on this window is $o(L)$.

**Proof idea:** First bound the exceptional mass by a small fixed fraction. Use a finite Fourier approximation of the moving signs, with the truncation depending on this fraction, so no growing logarithm is lost in the fourth moment. The same dyadic comparison then costs a vanishing fraction as the chosen mass fraction decreases. Take the large-index limit first.

### C10.36 Global count including labels of large size

**Plain statement:** For fixed $B,\epsilon>0$, Brown indices $i\le X$ with some $d_i$ such that $\sum_{p\mid d_i,\ p>\exp(B(\log i)^{3/4})}\log p/p\le B(\log i)^{3/8}$ number $O_{B,\epsilon}((\log X)^{11/4+\epsilon})$. A uniform $o(\sqrt{\log i})$ bound on the weight of the whole prime support gives $o((\log X)^3)$.

**Proof idea:** Include all primes through the largest small-prime cutoff on the window in the common exceptional set. This spends $O_B(L^{3/4})$ weight, leaving C10.34 applicable. Use $O(j)$ windows between $e^j$ and $e^{j+1}$ and sum. Apply C10.35 with empty exceptional set for the second count. The hypothesis on the tail permits including even all primes between $i/2$ and $i$.
