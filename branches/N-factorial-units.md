# Quadratic and higher unit symbols of an actual factorial

**Precise link.** Use $N=n!/4$, $e_p=v_p(N)$, $U_p=N/p^{e_p}$ and $\lambda_p=\log p/(p-1)$. The sample consists of $Z\ge X^\theta$ consecutive indices in $[X,2X)$, for fixed $0<\theta\le1$, optionally in one fixed arithmetic progression. Write $L=\log X$, $M=\log L$, $H=\lfloor aL/M\rfloor$ when $\theta>1/2$ for a sufficiently small fixed $a>0$, and $H=\lfloor L^{\theta/2}\rfloor$ otherwise. A norm here is a root mean square. These are averages over ordinary indices. At a Brown solution they do not justify substituting independent random symbols.

### N4.74 Quadratic characters through and beyond the index

**Plain statement:** For $0<\alpha<B$ fixed and $X^\alpha\le P\le X^B$, the norm of $(\log P)/P$ times $\sum_{P<p\le2P}\gamma_p(e_p)(-U_p/p)$ is $O_{\alpha,B,\theta}(H^{-1/2})$, where the parentheses are Legendre symbols and $|\gamma_p(j)|\le1$ are arbitrary functions fixed before sampling. In particular for almost all sampled indices asymptotically half the primes between $2X$ and $4X$ see $n!$ as a square.

**Proof idea:** In [the quadratic proof](../docs/research/2026-12-11-factorial-unit-law.md) put the prime signs into vectors. A pair of rows at distance $h\le H$ tests the product of $h$ consecutive integers except at the few crossing primes. Amplify the prime sum by raising it to a power proportional to $h$, then use the multiplicative large sieve to bound the number of exceptional squareclasses. The first integer of the product alone limits how often each squareclass can occur. The remaining rows in each short block have a bounded Gram matrix, which gives the estimate.

### N4.75 The middle prime estimate

**Plain statement:** For any interval of $Z$ indices $n\ge4$ and $4\le P\le Z$, the norm in N4.74 is $O(P^{-1/12}+((1/P+P/Z)\log^2(2P))^{1/4})$.

**Proof idea:** Average over shifts shorter than $P^{1/3}$ and use Cauchy–Schwarz. In the arising correlations a noncrossing prime tests a polynomial with distinct roots. Bound the zero mode at each prime by the complete character estimate. The other modes are separated, so a geometric sum and a Gram matrix row bound suffice. The average cost of crossing a multiple of the prime is small.

### N4.76 The first recovery modulus fluctuates on scale n

**Plain statement:** For $\log(X/Z)=o(\sqrt{L/M})$, let $W'$ consist of the full odd-prime blocks where $e_p$ is odd or $(-U_p/p)=-1$. Then $(\log W'-(3/4)\log(n!))/n$ tends in law and second moment to $1/4-\log 2+\sum_{p>2}\lambda_p(B_p-3/4)$ for independent Bernoulli variables of parameter $3/4$, with no atoms and full support.

**Proof idea:** Expand the block indicator into a parity term and terms containing the unit sign. N4.74–75 make the distant unit terms negligible in mean square. A7.18 evaluates the parity terms, including the negative shift at large primes. The omitted dyadic block supplies a second shift. A7.17 gives the limiting small-prime choices, and distinct finite sums and small tail variance give the support and continuity. This concerns the modulus of B5.20, whose exceptional tail at doubled solutions lies outside the fixed-scale limit.

## Beyond quadratic signs

Fix an integer $m\ge2$ (a power exponent here, independent of any square root). Let $\mathcal F_m(n)$ consist of primes $p\le n$, $p\nmid2m$ with $m\mid e_p$ and $-U_p$ an $m$-th power modulo $p$. Their product with full exponents is $V^{(m)}$. Write $\rho_p=1/\gcd(m,p-1)$ away from $2m$ and zero otherwise. Let $\bar\rho$ be its average over reduced residues modulo $2m$. See [Higher residue symbols and actual free blocks](../docs/research/2026-12-11-cyclotomic-units.md) for all proofs.

### N4.77 A short list by cyclotomic reciprocity

**Plain statement:** For fixed $r\mid m$, $r>1$, choose characters $\chi_p$ of exact order $r$ on any subset of the primes in a band of N4.74 that support them. For each $1\le h\le H$, at most $\exp(O_{m,\alpha,B}(hM))$ positive $r$-th-power-free $d\le(2X)^h$ have $|\sum_p\chi_p(d)|>(\pi(2P)-\pi(P))/H$, summing over the chosen subset.

**Proof idea:** For $r>2$ choose a prime ideal in the cyclotomic field above each rational prime so its residue symbol realizes the desired character. Hilbert reciprocity makes the symbol on principal ideals periodic on the integer lattice with rational period $r^3d$. Fixing the exponents above $r$ leaves mutually orthogonal Fourier vectors by varying one residue at an unramified prime. Separate the chosen ideals by ideal class and raise the sum to a multiple of the class number. All products now have generators in a controlled box, so Bessel's inequality and elementary spacing of rational frequencies bound the high moment. The quadratic case is the list estimate in N4.74.

### N4.78 Higher character means

**Plain statement:** Both N4.74's norm estimate and N4.75 hold with the Legendre symbols replaced by $\chi_p(-U_p)$ for arbitrary nontrivial multiplicative characters modulo $p$ of order dividing $m$, with constants also allowed to depend on $m$. Arbitrary primes may be omitted.

**Proof idea:** Group primes by exact order $r$ and use the full band size as normalizer. For two nearby factorials, reduce the valuations of their quotient modulo $r$ and use N4.77. In a fiber with this kernel fixed, the first integer in the quotient has kernel supported on primes of the given kernel and primes through the shift. Counting $r$-th powers with that support is sufficient for the row estimate. For smaller primes the argument of N4.75 already applies to these characters.

### N4.79 Concentration of the free prime count

**Plain statement:** On every sample above, $|\mathcal F_m(n)|/\pi(n)$ tends in mean square to $\bar\rho\sum_{j\ge1}1/(mj(mj+1))$. At $m=2^k$ this applies to the free set defined by the explicit test in N4.50 and strengthens the first-moment assertion of N4.55.

**Proof idea:** Expand the power test into characters and omit primes below a small fixed fraction of $X$. The nonprincipal terms on the rest vanish in mean square by N4.78. Count primes of each fixed positive valuation in reduced progression classes for the principal term. Arbitrarily large valuations can be discarded because the resulting primes are a vanishing fraction of the total.

### N4.80 A joint limit for the surviving mass

**Plain statement:** Under $\log(X/Z)=o(\sqrt{L/M})$, the variable $(\log V^{(m)}-(\bar\rho/m)\log N)/n$ tends in law and second moment to $C_m+\sum_{p\nmid2m}\lambda_p(B_{m,p}-\rho_p/m)$ with $C_m$ given in [§3](../docs/research/2026-12-11-cyclotomic-units.md) and independent Bernoulli variables of parameter $\rho_p/m$. Finitely many such limits hold jointly by using the same uniform valuation and unit data at each prime, with $\bar\rho/m=(1+2\cdot4^{-k})/(3\cdot2^k)$ at $m=2^k$.

**Proof idea:** Split the mass into nonprincipal, centered valuation and progression contributions. N4.78 controls the first tail, and the proof of A7.16 with period $mp$ controls the intermediate centered valuations. The largest primes contribute a deterministic bias evaluated by summing over each floor value using the prime number theorem in progressions. A modification of the single-prime digit argument gives simultaneous uniformity of fixed valuation residues and units. Truncate and then let the truncation grow to obtain the limiting mass at ordinary indices.

## Very short intervals and sparse prime sets

Use $L=\log X$, $M=\log L$, $R=\log Z$ on any sample of $Z$ consecutive integers in $[X,2X)$. Except where stated otherwise, $R/M\to\infty$ suffices here. The bounds hold also after restriction to one fixed progression. See [the full proof](../docs/research/2026-12-11-short-fibers.md).

### N4.81 A local bound independent of the product size

**Plain statement:** For $1\le h\le\log Z$, $r\ge2$ an integer and fixed $d>0$, at most $O(Z^{63/64})$ sampled indices have $(n+1)\cdots(n+h)$ equal to $d$ after reducing every prime exponent modulo $r$ to the least nonnegative residue. The constant is absolute.

**Proof idea:** A prime divisor of $d$ above $Z^{1/8}$ alone restricts the index to few residues. If the primes above $h^2$ have large product, take a subproduct of controlled size and count by the Chinese remainder theorem. Otherwise the reduced first factor uses only $O((\log Z)^2)$ possible primes. Count by spacing when this reduced factor is small, and by a reciprocal divisor sum when it is large.

### N4.82 Factorial units averaged over a sparse prime set

**Plain statement:** For $D_0\ge1$ selected primes in $(P,2P]$ with $X^\alpha\le P\le X^B$, the root mean square of their average $\gamma_p(e_p)\chi_p(-U_p)$ is $O_{m,\alpha,B}(\sqrt{(M+\log(P/D_0))/R})$. Here $0<\alpha<B$ and $m\ge2$ are fixed, each character is nontrivial of order dividing $m$, and the functions bounded by one and the primes are chosen before sampling.

**Proof idea:** Normalize the moment argument of N4.74 and N4.77 by the actual set size. The number of exceptional kernels for a distance $h$ grows at most exponentially in $h(M+\log(P/D_0))$. N4.81 controls the multiplicity of each kernel on the interval itself. In short blocks of indices, remove the endpoints of exceptional pairs and apply the Gram matrix argument to the remaining rows.

### N4.83 Counting tests at many levels at once

**Plain statement:** Put $t_j=\omega(f_j)$ as in B5.16. For $J\ge2$ with $J(M+J)=o(R)$, the maximum of $|2^{j-1}t_j/\pi(n)-(1-\log 2)|$ for $2\le j\le J$ tends to zero in mean square.

**Proof idea:** Each test requires a prime in the classes $\pm1\bmod 2^j$ with positive even valuation and positive negative-unit symbol. Count the unsigned primes of each bounded even valuation by the prime number theorem in progressions and bound the tail. For the sign, N4.82 gives a squared error $O((M+j)/R)$ after normalization. Sum those errors and take the deterministic errors directly in the maximum. This counts available tests without deciding which ones reject a given vector.

### N4.84 No fixed prime prefix suffices

**Plain statement:** For $Z\ge X^\theta$ with fixed $\theta>0$ and small enough fixed $c>0$, choose any set of odd primes through $c\sqrt{L M}$. If $h$ of them are $\pm1\bmod8$, the probability none divides $f_3$ is $(1+o(1))(3/4)^h$.

**Proof idea:** At an eligible residue class, one of four parity and unit combinations places the prime in the conductor. Use A7.17 on the entire list. For sufficiently small $c$, the error is negligible compared with the probability that none lies in the conductor. B5.13 guarantees a nonzero ramified vector, so an absolute cutoff of this size cannot guarantee its rejection.
