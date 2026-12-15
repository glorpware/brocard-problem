# Full squareclass rank for negative factorial differences

Write $L=\log n$ and $M=\log L$. Let $0<c<1/(16\log2)$ be fixed. For all sufficiently large $n$, **uniformly for every positive integer $F$ divisible by $n!$**, the integers

$$
t^2-F,\qquad 1\le t\le T=\lfloor c n L^2/M\rfloor,
$$

are independent in $\mathbf Q^\times/\mathbf Q^{\times2}$. In particular this holds on $F=n!$, and on $F=m^2-1$ whenever $m\ge2$ and $n!\mid m^2-1$. This concerns the beginning of the sequence of square differences, well below $\sqrt F$. The shifted probes $H_a=(m+a)^2-F$ in R1.45 are a different range. This theorem does not force any relation at a Brown root or exclude such a root. It uses no zero hypothesis, no abc and no bound on $F/n!$.

## Proof

Write $D_t={\rm sf}(F-t^2)>0$ for the squarefree part. Here $F>T^2$ since $F\ge n!$. For any prime $p\le n/3$,

$$
t^2-F=p^{2v_p(t)}\left[(t/p^{v_p(t)})^2-F/p^{2v_p(t)}\right].
$$

The bracket is a nonzero square modulo $p$ for odd $p$, or 1 modulo 8 at 2. Indeed $v_p(F)\ge \lfloor n/p\rfloor$ which dominates $2v_p(t)+3$ for $p\le n^{2/3}$ since $v_p(t)=O(L)$, and for $n^{2/3}<p\le n/3$ one has $t<p^2$ and $\lfloor n/p\rfloor\ge3$. Consequently $D_t\equiv7\pmod8$, so in particular $D_t>1$, all its primes exceed $n/3$, and $(-D_t/p)=1$ for odd primes through $n/3$. By quadratic reciprocity and the supplement at 2, $(u/D_t)=1$ for every prime $u\le n/3$.

Suppose a nonempty set $I$ gives a relation, and let $k=|I|$. All terms are negative, so $k$ is even and $\prod_{t\in I}(F-t^2)$ is a square. Every prime $p\mid D_t$ for $t\in I$ must also divide $D_s$ for some other $s\in I$. Thus $p\mid(t-s)(t+s)$, whence $p\le2T$. No bound on how many times it occurs is assumed.

Take fixed $0<\eta<1$. R1.52, with parameters $1-\eta$ and $K=2$, bounds by $n^{1-\eta+o(1)}$ the number of possible $D_t$ on the relation with

$$
\log D_t\le\frac{(1-\eta)L^2}{2\log 2}.
$$

Any one such value occurs $O(1+T/n)$ times, since for any one of its prime divisors $p>n/3$ the congruence $t^2=F\pmod p$ has at most two roots. Hence the number of exceptional positions is $o(n)$. Every other position has at least $(1-\eta+o(1)) L/(2\log2)$ distinct prime divisors of $D_t$, because $\log(2T)\sim L$.

On the other hand, the total number of incidences $(t,p)$, $t\in I$ and $p\mid D_t$, is at most

$$
2\sum_{n/3<p\le2T}\left(\frac{T}{p}+1\right)
 \le(4+o(1))\thinspace\frac{TM}{L}.
$$

Indeed the prime number theorem gives $\pi(2T)=O(T/L)$ and partial summation gives the reciprocal sum $\pi(2T)/(2T)-\pi(n/3)/(n/3)+\int_{n/3}^{2T}\pi(x)x^{-2}\thinspace dx$. The endpoints are $O(1/L)$ and the integrand is uniformly $(1+o(1))/(xL)$, with $\log(6T/n)\sim2M$. Thus

$$
k\le\left(\frac{8c\log2}{1-\eta}+o(1)\right)n. \tag{1}
$$

Here is the opposing lower bound. Put $k=2u$, $P(X)=\prod_{t\in I}(X-t^2)$ and $\prod_{t\in I}(1-t^2 z)^{1/2}=\sum_{j\ge0}f_j z^j$ with constant term 1. Then $4^jf_j$ is integral by the binomial series (the coefficients of $\sqrt{1+4z}$ are integral by the recursion for $(\sqrt{1+4z}-1)/2$). Since the binomial coefficients of exponent $1/2$ have magnitude at most 1, $\sum_{j\ge0}|f_j|/(2T^2)^j\le2^k$. For $S(X)=\sum_{j=0}^u f_j X^{u-j}$, and $F>2T^2$,

$$
|4^u(\sqrt{P(F)}-S(F))|\le 4^u 2^k(2T^2)^{u+1}/F.
$$

If $k\le(1/2-\delta)n$ for fixed $\delta>0$, this bound is less than 1 for all sufficiently large $n$ since $\log F\ge\log(n!)\sim nL$ and $\log T\sim L$. The expression inside the absolute value is an integer, so $P(F)=S(F)^2$. However $4^k(P-S^2)$ is a nonzero integer polynomial because $P$ has simple roots. Its sum of absolute coefficients is at most

$$
4^k\left((1+T^2)^k+2^{2k}(2T^2)^{2u}\right)
 \le(32 T^2)^k+ (8T^2)^k < F
$$

for those same $k$ and large $n$. Divide out the largest power of $X$ that divides this polynomial. Its remaining constant term is nonzero and of absolute value less than $F$, but would have to be divisible by $F$. This is a contradiction. So every nonempty relation has $k>(1/2-\delta)n$. Choosing $\eta$ and then $\delta$ sufficiently small in (1) proves the result.

## Scope and checks

At $n=4,5,7$ a Brown root has $m^2-F=1$ and the earlier probes $H_2=25,49,289$ respectively. Those offsets are near $\sqrt F$. The theorem is asymptotic in $n$ and makes no numerical range claim there. Distinct indices matter, since the same value twice always gives a relation. Positivity of $F$ and $F\ge n!$ give both the real sign and the size needed for the expansion. If the factorial condition is removed, even $F=t^2+s^2$ with $s,t$ distinct positive integers makes two terms $-s^2,-t^2$ dependent. The small-prime condition cannot be deduced from large size alone. For instance $F=1+3z^2$ at $t=1$ makes $D_t=3$ for arbitrarily large $F$.

The character estimate is R1.52. The expansion at infinity uses the idea of R1.47 with monic polynomial. The two outside facts are the prime number theorem and quadratic reciprocity with its supplement, [NIST DLMF §27.2(i), eq. 27.2.3](https://dlmf.nist.gov/27.2#E3) and [§27.9, eqs. 27.9.1–3](https://dlmf.nist.gov/27.9#E1).

See the [finite replay](2026-12-11-probe-computations.md) for two independent checks of the initial cases and coefficient bounds.
