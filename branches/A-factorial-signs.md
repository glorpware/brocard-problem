# What the signed factorial weighs

**Precise link.** Put $N=n!/4=AE$ for $n\ge4$. Each prime $p$ contributes one whole block $p^{e_p}$ with $e_p=v_p(N)$, to $A$ for odd $e_p$ and to $E$ otherwise. Write $b_{n,p}=e_p\log p/n$, $\lambda_p=\log p/(p-1)$, $U_p=N/p^{e_p}$, $c=\log 2-1$ and $Z_n=\log(E/A)/n$. A doubled solution has $N=t^2(t^2-1)$ with $t\ge2$ an integer, so $t^2\mid E$ and $Z_n>0$. This proof of a necessary condition uses coprimality. It does not impose that sign on general Brown solutions.

The [signed-block proof](../docs/research/2026-12-11-parity.md) and [digit proof](../docs/research/2026-12-11-growing.md) use an ordinary sample of $n$ on any $M\ge X^\theta$ consecutive integers in $[X,2X)$, for fixed $0<\theta\le1$, optionally in one fixed arithmetic progression. The limits concern this sample, including the nonsolutions. Write $R=\sqrt{\log X/\log\log X}$ and $Y_0=\sqrt{\log X\log\log X}$.

### A7.15 A constant bias at the upper primes

**Plain statement:** For every fixed $0<\alpha<1$, $B>0$ and periodic function $F$ of mean zero on integers, there is $D>0$ such that uniformly for $n^\alpha\le y\le n/(\log n)^D$, the sum of $b_{n,p}F(e_p)$ over $p>y$ equals $\sum_{j\ge1}F(j)/(j+1)+O((\log n)^{-B})$. For $F(j)=(-1)^j$ this constant is $c$, so the smaller primes must compensate for this deficit at any large doubled solution.

**Proof idea:** Group the primes above $n/(\log n)^D$ by their single floor. For the other primes smooth the jumps of each periodic factor and dominate the discarded neighborhoods by positive polynomials. Sander's prime sum estimate saves against the resulting frequencies. Where the last floor changes too slowly, split into its constant intervals first. Only the terms with power savings have to pay for all these intervals.

### A7.16 A second moment for intermediate primes

**Plain statement:** For $4\le Y<U\le M/4$ on any $M$ consecutive nonnegative indices, the root mean square of $\sum_{Y<p\le U}\lambda_p(-1)^{v_p(n!)}$ is $O(\log^{5/2}(2Y)/\sqrt Y+\sqrt{U/M}\log^{5/2}(2U))$.

**Proof idea:** On each band $(P,2P]$ retain frequencies through $P/2$ of the first floor wave of period $2p$. Parseval bounds what was lost. Split each pair sum where either higher floor changes. For distinct primes the frequency numerator $hq-kp$ cannot vanish at the retained frequencies. Summing its reciprocal and then the weights gives the bound.

### A7.17 Independent digits at a growing list of primes

**Plain statement:** On the ordinary sample, the parity of $e_p$ and the Legendre sign of $-U_p$ for odd $p$, with parity and $U_2\bmod 8$ at two, jointly differ in total variation from independent uniform coordinates by $O(\exp(-c_1 R))$ through $p\le\kappa Y_0$, for suitable $c_1,\kappa>0$. At any fixed finite list of primes one may retain the whole odd unit modulo $p$ in the limiting assertion.

**Proof idea:** For $s$ distinct primes through $V$, any nontrivial product of the local characters has mean over $M$ consecutive indices bounded by $O(\sqrt{s+V}\exp(-c_0\log M/(s\log(2V))))$, even with a linear additive twist. Prove contraction on complete digit strings using consecutive ratios at odd primes and isolated bit pairs at two. Apply one differencing step to localize the carries. The cyclic correlations factor by the Chinese remainder theorem, and the Fourier bound for one nontrivial factor suffices. Fourier inversion on the product of the local groups gives the stated total variation estimate.

### A7.18 The distribution of excess even mass at actual indices

**Plain statement:** In the ordinary sample $Z_n$ tends in law and second moment to $c+\sum_p\lambda_p\sigma_p$ for independent fair signs $\sigma_p$, jointly with any fixed set of the coordinates in A7.17 using the same limiting parities. The distribution is atomless with full support, and the limiting fraction with $Z_n\le0$ is strictly between $1/2$ and one.

**Proof idea:** Use A7.15 for the part above $X^{\theta/2}$ and A7.16 for the remaining tail. The coefficients at the small primes approach $\lambda_p$, so A7.17 handles every finite truncation. Unique factorization makes the finite signed sums distinct. Divergence of the sum of the coefficients together with convergence of their squared sum gives full support. The sign series is symmetric before the negative shift.

### A7.19 Controlling the omitted local data

**Plain statement:** Between $\kappa Y_0$ and $\exp R$, take any real function of the two signs at each prime, bounded by three and fixed before sampling. The sum weighted by $\lambda_p$, centered by the independent local means, exceeds any fixed $\delta>0$ in absolute value with probability $O_\delta(\exp(-c_\delta R))$ for some $c_\delta>0$.

**Proof idea:** In a dyadic band expand a high even moment into local characters. The terms trivial after joining repeated primes give the entire independent moment. Bound this moment by an exponential generating function and the remaining terms by the twisted estimate in A7.17. Decrease the moment order with the band index to retain exponential savings on all bands.

### A7.20 The two large tails and local conditioning

**Plain statement:** For $z\to\infty$ with $\exp z=o(Y_0)$ the negative logarithm of $\Pr(\pm Z_n>z)$ is asymptotic to $A_\pm e^z/z$, with the explicit constants of [equation (17)](../docs/research/2026-12-11-growing.md). Given any prescribed pattern of A7.17 through $P\to\infty$ with $P=o(Y_0)$, its probability is asymptotic to the independent probability and $Z_n=c+\sum_{p\le P}\lambda_p(-1)^{e_p}+o(1)$ in conditional probability, uniformly over patterns.

**Proof idea:** A7.15–19 transfer the probabilities to a sum of independent signs with a fixed tolerance and exponentially small additive error. Tilt this sum using parameter $T/\log T$ with $T$ proportional to $e^z$. The variance under the tilt tends to zero, giving a matching lower bound to the exponential moment upper bound. Let the tolerance decrease after the limit. The error in the comparison is negligible even after division by the probability of one pattern of the permitted length.
