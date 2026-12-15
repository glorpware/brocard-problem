# Concentration of the divisibility condition above the square root

This estimates the principal part of [the first character estimate](2026-12-11-growing-orders.md) (1). It does not impose the local condition on $-U_p$.

## Statement

Fix $b>0$. There is $\sigma=\sigma(b)>0$ with the following property. Let $X$ be a large integer and take

$$
P=X^\alpha,\quad 1/2-\sigma\le\alpha<1,\quad
  2\le H\in\mathbb Z,\quad K=X/(HP)\ge X^b.
$$

Write $\mathcal P$ for the primes in $(P,2P]$, $D=|\mathcal P|$ and $e_p(n)=v_p(n!/4)$. For any complex weights $|\gamma_p|\le1$ fixed independently of $n$, there is $\delta=\delta(b)>0$ such that

$$
\frac1X\sum_{X\le n<2X}
 \left|\frac1D\sum_{p\in\mathcal P}\gamma_p
       (H\mathbf1_{H\mid e_p(n)}-1)\right|^2
 \ll_b X^{-\delta}.                                                   \tag{1}
$$

In particular for fixed $0<u<1/2$ and fixed $1/2<\alpha<1-u$ this works uniformly for a single prescribed $2\le H\le X^u$, with an exceptional set that may depend on $H$. Take $\gamma_p=1/\gcd(H,p-1)$ to obtain the principal term in [the first character estimate](2026-12-11-growing-orders.md), with relative error saving a power outside an exceptional proportion saving a power. Indeed $H<P$ for that range, so the divisor argument of [the first character estimate](2026-12-11-growing-orders.md) §2 bounds the average of these weights below by $X^{-o(1)}$.

## Exponential sums used below

For $X^b\le K\le X$ and $K^{1/2}\le |t|\le X^2$ we claim uniformly for real $|a|\le K/8$ and every subinterval $J\subseteq[K/4,3K]$ that

$$
\left|\sum_{k\in J\cap\mathbb Z}\exp(-it\log(k+a))\right|
 \ll_b K^{1-c},\qquad c=c(b)>0.                                     \tag{2}
$$

Here is a proof to include the uniformity of the constants. If a real phase $g$ on an interval of length at most $3K$ satisfies
$\lambda\le|g''|\le C\lambda$ with $0<\lambda<1$ and continuous second derivative, the exponential sum of $\exp(ig(k))$ is $O_C(K\sqrt\lambda+1/\sqrt\lambda)$. Indeed $g'$ is monotone. The inverse images of the $\sqrt\lambda$-neighborhoods of $2\pi\mathbb Z$ meet the interval in $O_C(1+K\lambda)$ pieces of length $O(1/\sqrt\lambda)$ each. On each complementary piece drop the final summand. The successive phase differences lie monotonically in one gap between these neighborhoods. Telescope after dividing $\exp(ig(k+1))-\exp(ig(k))$ by $\exp(i(g(k+1)-g(k)))-1$. Both the supremum and total variation of $(\exp(iv)-1)^{-1}$ on that gap are $O(1/\sqrt\lambda)$ by the cotangent formula. Adding the contributions proves the bound.

Choose an integer $r\ge0$ such that $K^{1/2}\le |t|/K^r\le K^{3/2}$. Then $r\le R=\lceil 2/b\rceil$. Use $L=\lfloor K^{1/(8R)}\rfloor$. For a sequence $z_k$ supported on an integer interval of length at most $3K+1$ and bounded by one,

$$
\left|\frac1K\sum_k z_k\right|^2
 \ll L^{-1}+\frac1L\sum_{h=1}^{L-1}\left|\frac1K\sum_k z_{k+h}\overline z_k\right|.
$$

Average the sum over $L$ consecutive shifts, apply Cauchy–Schwarz over the union of the supports and expand. After $r$ applications, each phase is an $r$-fold forward difference of $-t\log(x+a)$ with steps $1\le h_i<L$ on an interval where the translates stay in $J$. Its second derivative has magnitude comparable, with constants depending on $b$ only, to

$$
\frac{|t|\prod_i h_i}{K^{r+2}},
$$

by integrating the derivative of order $r+2$ over the step box. The size lies between constants times $K^{-3/2}$ and $K^{-3/8}$. The second derivative estimate bounds each final normalized sum by $O_b(K^{-3/16})$. Taking square roots at most $R$ times proves (2), for example with $c=2^{-R}/(8R)$.

## Mellin separation

Put $Y=X/P=HK$. We work at real $x=X\exp(s)$, $0\le s<\log 2$. With $\sigma<1/12$, the only possible digits are $\lfloor x/p\rfloor$ and $d=\lfloor x/p^2\rfloor$. For now fix a nonnegative integer $d\le 2X/P^2$. For any such $d$ and $p$, the indicator of $H\mid\lfloor x/p\rfloor+d$ equals

$$
\sum_{K/4\le k\le 3K}\mathbf1_{[0,1)}(x/p-Hk+d)
$$

for sufficiently large $X$, since $Y/2\le x/p\le 2Y$ and $d/Y\le 2/P$.

Fix a small $\kappa>0$. Bracket $\mathbf1_{[0,1)}$ between smooth nonnegative functions $w_-,w_+$ bounded by one, supported in $[-1,2]$, with integrals $1+O(X^{-\kappa/2})$ and derivatives of order $j$ bounded by $O_j(X^{j\kappa/2})$. One may convolve the indicators of intervals with both endpoints moved inward or outward by $X^{-\kappa/2}$ with a smooth probability density of that radius. For $w$ either bracket, let

$$
M_d(y)=H\left(\sum_{K/4\le k\le3K}-\int_{K/4}^{3K}dk\right)
                   w(y-Hk+d).
$$

Here and below the difference operator applies to the whole expression following it. On $[Y/2,2Y]$ the integral term with its factor $H$ is exactly $\int w$. The Fourier transform of $M_d(Y\exp(s))$ on the real $s$ line, with kernel $\exp(-its)$, is

$$
B_d(t)=\int w(v)
    \left(\sum_{K/4\le k\le3K}-\int_{K/4}^{3K}dk\right)
   \frac{\exp(-it\log((k+(v-d)/H)/K))}{k+(v-d)/H}\thinspace dv.                 \tag{3}
$$

Indeed $Hk+v-d$ is positive on the whole support. Both $a=(v-d)/H$ and $-d/H$ are $o(K)$ uniformly.

For $|t|\le K^{1/2}$, approximating the sum by the integral in (3) costs $O((1+|t|)/K)$ by the supremum and integral of the absolute derivative. For $K^{1/2}<|t|\le X^2$, estimate the sum by (2) and partial summation, and the integral by $O(1/|t|)$ by evaluating the antiderivative. Hence

$$
|B_d(t)|\ll_b X^{-\eta},\qquad \eta=bc,\quad |t|\le X^2.            \tag{4}
$$

For $T=YX^\kappa$ and $|t|>T$, integration by parts $A$ times in $v$ gives

$$
|B_d(t)|\ll_{A}(Y X^{\kappa/2}/|t|)^A.
$$

Each differentiation in the integration by parts has at most the cost of the $w$ derivative and a factor $O(Y/|t|)$ from the reciprocal phase derivative. In particular the integral of $|B_d|^2$ over that tail is $O(X^{-100})$ by taking $A$ sufficiently large.

## The second moment

For any subcollection $\mathcal Q\subseteq\mathcal P$ set

$$
E_{\mathcal Q,d}(s)=D^{-1}\sum_{p\in\mathcal Q}\gamma_p M_d(X\exp(s)/p).
$$

Its transform is $B_d(t)$ times $D^{-1}\sum_{p\in\mathcal Q}\gamma_p\exp(-it\log(p/P))$. The integral of the squared modulus of the latter over $[-T,T]$ is

$$
\ll D^{-2}(T+P\log P)|\mathcal Q|.
$$

Expand the square and sum each off-diagonal row using $|\log(p/q)|\gg|p-q|/P$. Take $0<\kappa<1/4$ so that $T\le X^2$. By Plancherel, (4) and the tail bound,

$$
\int_\mathbb R |E_{\mathcal Q,d}(s)|^2\thinspace ds
 \ll_b D^{-2}X^{-2\eta}(T+P\log P)|\mathcal Q|+O_b(X^{-100}).         \tag{5}
$$

Constants may depend on $\kappa$ once chosen in terms of $b$.

We may take the supremum over all consecutive strings $\mathcal Q$ in the ordered prime list inside the integral at a cost of $O(\log^2 X)$ over the full-list right side of (5), with a negligible tail. Pad the list with zero coefficients to a power of two. Each string decomposes into at most two dyadic intervals at each level, by taking the maximal dyadic intervals it contains. The square of its sum is therefore at most $O(\log X)$ times the sum of squares over all dyadic intervals at all levels. Apply (5) and use disjointness at each level. The total number of intervals is $O(D)$.

At each $x$, the primes with $\lfloor x/p^2\rfloor=d$ form such a consecutive string. Sum the supremum bound in root mean square over $O(1+X/P^2)$ possible $d$. Since $D\asymp P/\log P$ by the prime number theorem, the resulting root mean square is

$$
\ll_b X^{-\eta+3\sigma+\kappa/2+o(1)}.
$$

Choose $\sigma,\kappa>0$ sufficiently small in terms of $b$ so that $3\sigma+\kappa/2<\eta$. The integral terms removed in $M_d$ contribute exactly $(\int w)D^{-1}\sum_p\gamma_p$. For $0\le\gamma_p\le1$ the two brackets thus prove (1) with a power saving, first with continuous measure $ds=dx/x$ on $[X,2X)$. This measure dominates $dx/(2X)$. The exact expression in (1) is constant on every $[n,n+1)$ there because both floors are, so the discrete assertion follows. Split a complex coefficient into the positive and negative parts of its real and imaginary parts to finish.

## Inputs and scope

For Plancherel, see Rajesh K. Srivastava (2026), [*Fourier Analysis*, MA746, IIT Guwahati, §2.8, Theorem 2.30](https://fac.iitg.ac.in/rksri/MA746%20Fourier%20Analysis%20Lecture%20notes%202025.pdf#page=70), substituting $t=2\pi\xi$ in the frequency integral. The prime number theorem in [NIST DLMF §27.2(i)](https://dlmf.nist.gov/27.2#E3) is used only for the size of the prime set. The same proof applies to any set of $D=P^{1-o(1)}$ integers in the band, replacing $e_p$ by the indicated sum of floors. No bounds for prime counts in short intervals are used.
