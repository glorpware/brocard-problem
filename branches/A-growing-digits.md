# A7 · Quantitative distribution of factorial exponents

This is a **precise** connection to digital sums. Put $N=n!/4$ for $n\ge4$, $e_p=v_p(N)$, $b_p=e_p\log p/n$ and $L=\log n$. All logarithms are natural. Write $\mathrm e(x)=\exp(2\pi i x)$, $R=L^{3/4}(\log\log L)^{1/4}$, and $Y=\exp(CR)$ with a sufficiently large absolute $C$. All assertions with this cutoff are asymptotic. See [the full proof with sources](../docs/research/2026-12-11-growing-digits.md).

### A7.8 Fourier cancellation with a growing number of factorial digits

**Plain statement:** For fixed $A,B>0$ there is $D>0$ such that $\sum_{p\in I} b_p\mathrm e(\alpha e_p)\ll_{A,B}L^{-B}$ for every interval $I\subseteq(Y,n/L^D]$ and real $\alpha$ at distance at least $L^{-A}$ from every integer.

**Proof idea:** Smooth the discontinuities of each Legendre floor and count the affected integers separately. For large primes apply Sander's estimate with at most five powers. For smaller primes the first reciprocal power controls a positive proportion of the derivatives. Karatsuba's bound and a bilinear decomposition save enough to sum the cost of the Fourier coefficients even as the number of digits grows.

### A7.9 Factorial valuation mass in arbitrary residue classes

**Plain statement:** Uniformly for $0\le a\le b\le1$, integers $h\ge1$ and any residue $u$, the fraction of $\log N$ from blocks $p^{e_p}$ with $n^a<p\le n^b$ and $e_p\equiv u\bmod h$ is $(b-a)/h+O((\log\log L/L)^{1/4})$. This holds also for $n!$ in place of $N$.

**Proof idea:** For small $h$ expand the residue class indicator and apply A7.8. For large $h$ use a short squared exponential sum that is one on the desired class and nonnegative elsewhere. Its nonzero frequencies stay separated from the integers. Restore omitted bands by bounding their total mass. This makes the qualitative target of A7.5 quantitative.

### A7.10 A single asymptotic exclusion for higher powers on either side

**Plain statement:** For every sufficiently large $n$, if $a(a+1)=N$ with $a$ a positive integer then neither $a$ nor $a+1$ can be an exact $h$-th power for any integer $h\ge3$.

**Proof idea:** The two factors are coprime. A power can contain only full blocks with exponent divisible by $h$. By A7.9 these contribute at most one third plus a vanishing fraction, while either factor needs half the logarithmic mass up to a vanishing error. The argument allows $h$ to vary with $n$ and leaves squares open.

### A7.11 A uniform small-prime cutoff for square recovery

**Plain statement:** Write $N=AE$ with odd-exponent blocks in $A$ and even-exponent blocks in $E$. Let $G$ be the product of the blocks of $A$ at primes through $Y^3$. Eventually $E<A G^2+G$, so when $N=t^2(t^2-1)$ the cofactor $E/t^2$ is determined by $E\bmod G$.

**Proof idea:** Apply A7.8 to parity. The imbalance in the logarithms of $E$ and $A$ comes almost entirely from primes through $Y$. The odd mass between $Y$ and $Y^3$ alone more than compensates for that imbalance in the inequality. By B8.28 the cofactor is smaller than $G$ and equal to the residue. A recovered cofactor must still be checked in the exact equation.
