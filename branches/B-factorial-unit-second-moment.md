# Counting Brown indices by the squarefree parts of their neighbors

For $n\ge4$ write $F=n!$. A Brown solution gives $F/4=a(a+1)$ with $a=(\sqrt{F+1}-1)/2$. The two neighbors are coprime, so each prime-power block of $F/4$ lies wholly on one side. The squarefree part $\operatorname{sf}(t)$ retains exactly the primes occurring to odd order in $t$.

### B8.32 A power-saving count for doubled Pell solutions

**Plain statement:** For every $\varepsilon>0$, the number of indices $n\le X$ with $n!=4t^2(t^2-1)$ for an integer $t$ is $O_\varepsilon(X^{11/12+\varepsilon})$. This includes every Brown solution of even Pell index in the order $\mathbb Z[\sqrt{\operatorname{sf}(n!)}]$ by A6.8–9. The general count in C5.1 has exponent $12\sqrt2-16+\varepsilon$. The improvement here uses the square on the larger side of the split.

**Proof idea:** Almost all even-exponent block mass must lie in $t^2$. At those blocks the unit remaining after division by the prime power has a prescribed quadratic character. Averaging over indices makes this joint bias rare. Two distinct primes suffice for the second moment. The following estimate also allows fixed signs depending on the prime, which will be needed in B8.33.

Work on $X\le n<2X$, with fixed $1/2<\alpha<\beta<1$, and let $\mathcal P$ consist of the odd primes in $(X^\alpha,(2X)^\beta]$. Put $e_p=v_p(n!)$, $U_p(n)=n!/p^{e_p}$, $w_p=\log(p)/p$, and let $\chi_p$ denote the Legendre symbol. Here $p^2>2X$ for large $X$, so $e_p=\lfloor n/p\rfloor$. For any fixed real coefficients $|d_p|\le1$, consider

$$
T(n)=\sum_{p\in\mathcal P} w_p d_p\thinspace1_{2\mid e_p}\thinspace\chi_p(U_p(n)).
$$

For $p\ne q$ expand both even-parity indicators by $1_{2\mid e}=(1+(-1)^e)/2$. Each of the four sequences $g(n)$ has modulus one: it is the product of the two stripped factorial characters times one of the four parity signs. Difference at lag $h$, $1\le h<H=\lfloor X^{(1-\beta)/3}\rfloor$. Except on $O(hX^{1-\alpha})$ indices crossing a multiple of $p$ or $q$, the parity signs cancel and the quotient of each stripped factorial is $P_h(n)=\prod_{i=1}^h(n+i)$ modulo that prime. Thus the correlation on the shortened interval is the incomplete sum of $\chi_p(P_h(n))\chi_q(P_h(n))$, up to that error. This holds on any subinterval of $[X,2X)$, with the same bounds.

As $h<\min(p,q)$, the roots are distinct and simple at each prime. Every complete additive twist of this character polynomial is $O(h\sqrt p)$ modulo $p$, including frequency zero, by the mixed Weil bound. The Chinese remainder theorem factors every completed sum modulo $pq$ into the two prime sums. Fourier completion over an interval of length at most $X<pq$ costs $O(\log(pq))$, by the geometric sum bound for each frequency. The correlation is $O(h^2 X^\beta\log X)$ since $\alpha+\beta>1$. The van der Corput inequality now gives

$$
\left|\frac1X\sum_{X\le n<2X}g(n)\right|^2
 \ll H^{-1}+H^2 X^{\beta-1}\log X .
$$

The same proof with normalization by $X$ bounds sums over shorter subintervals (or extend the sequence by zero). Constants are independent of $p,q,d_p$. This uses the mixed sum in the proof of Garaev–Luca–Shparlinski's Theorem 1. Its factorial-sum theorem need not be applied at the composite modulus. N4.51 uses related correlations for free-block mass. [Garaev, Luca and Shparlinski, §2, proof of Theorem 1](https://arxiv.org/pdf/math/0403422#page=5)

Expand $\sum_n |T(n)|^2$. Bound the diagonal by $X\max w_p\sum w_p$ and the off-diagonal by $O(X^{1-(1-\beta)/6}\sqrt{\log X}(\sum w_p)^2)$. Since $\sum w_p=O(\log^2 X)$ even without prime density and $\max w_p=O(X^{-\alpha}\log X)$, for any fixed $\lambda>0$ the count with $T(n)\ge\lambda\log X$ is at most $O_{\alpha,\beta,\lambda}(X^{1-(1-\beta)/6}\log^3 X)$.

For the doubled case take $d_p=\chi_p(-1)$. If $p\mid t$ then $e_p$ is even and $-U_p(n)\equiv4(t/p^{e_p/2})^2\bmod p$. B8.23 shows the even blocks in $(n^\alpha,n^\beta]$ carry $((\beta-\alpha)/2+o(1))\log(F/4)$ in logarithmic mass $\sum e_p\log p$. B8.25 gives omitted even mass $o(\log(F/4))$ over *all* primes. Thus negative contributions anywhere in the fixed outer band are negligible. Replacing $e_p\log p/n$ by $w_p$ on this band costs at most $O(X^{\beta-1}\log X)$ in total. Stirling's formula gives $T(n)\ge(\beta-\alpha)\log X/3$ eventually. Take $\beta$ sufficiently close to $1/2$ for the stated exponent, choose $\alpha$ strictly between, and sum dyadically. The constants and the onset may depend on $\varepsilon$.

### B8.33 The same exponent for small squarefree neighbors

**Plain statement:** Let $Q(X)\ge1$ with $\log Q(X)=o((\log X)^2/\log\log X)$. Among $X\le n\le 3X/2$, at most $O_{\varepsilon,Q}(X^{11/12+\varepsilon})$ Brown indices have $\min(\operatorname{sf}(a),\operatorname{sf}(a+1))\le Q(X)$. In particular this holds for every fixed polynomial bound. Both sides and nonsquare neighbors are allowed. There is no cutoff or scarcity assertion here for indices with two larger squarefree parts.

**Proof idea:** Small squarefree part forces almost all even block mass onto that neighbor, giving the character bias of B8.32 with a different sign at each prime. The estimate there is uniform for a fixed twist. One cannot sum it over every integer up to $Q$. The common terminal prime interval of N4.67 bounds the number of twists that could actually occur.

Let $s$ be the small squarefree part and put $M=\log(F/4)$. The odd-exponent blocks assigned to this side are supported on primes dividing $s$. Their mass is $o(M)$ uniformly: for $p\le(\log X)^3$ bound $e_p$ by $n/(p-1)$ and use $\sum_{p\le z}\log p/(p-1)=O(\log z)$. For larger $p\mid s$ their mass is at most $2n\log s/(\log X)^3$. The side has log size $M/2+O(1)$ since the two neighbors are consecutive. The total even mass is $(1/2+o(1))M$ by B8.23, including the harmless change at 2. Consequently the even blocks omitted by this side carry $o(M)$ in total.

For the smaller side $a=su^2$, an odd selected prime of even valuation gives $U_p(n)\equiv4s(u/p^{e_p/2})^2\bmod p$. For the larger side $a+1=su^2$, the sign is reversed. Use $d_p=\chi_p(s)$ or $\chi_p(-s)$ respectively. The preceding argument for the fixed band yields the same positive threshold. Primes dividing $s$ have odd valuation, so their zero twist values do not affect the estimate.

For the union over twists, each $s$ supplies a field as in N4.67 with absolute discriminant at most $4Q$, apart from the single rational case $s=1$ on the larger side. The choice of signature determines which side. Use the finite sieve inequality there with $k=\max(1,\lceil 2\log(4Q)/\log X\rceil)$, $P\asymp X/\log X$ and $t=O(k+1)$. Its denominator is nonzero for large $X$. The ratio $\binom Pk/\binom{P-t}k$ is $\exp(O(kt/(P-t-k)))=1+o(1)$. Since $(4Q)^2\le X^k$ and $\binom Pk\ge(P/k)^k$, the number of eligible fields is $O((C k\log X)^k)$ with an absolute $C$. Its logarithm is $o(\log X)$ under the hypothesis. Multiply the uniform second-moment bound by $X^{o(1)}$ and take $\beta$ close enough to $1/2$. For the larger scale $\log Q\le c(\log X)^2/\log\log X$ with fixed $c>0$, the same calculation adds at most $4c+o(1)$ to the exponent.
