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
