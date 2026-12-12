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
