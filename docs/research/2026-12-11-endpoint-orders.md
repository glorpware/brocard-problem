# An oscillating endpoint for global powers

Use the split $N=n!/4=ab$ with $a,b$ positive and coprime. For $H\ge2$ let $\mathcal B_H(n)$ count splits with $1<b<a$, with $b$ an integer $H$-th power, passing at each prime of $N$ all the unit-character tests of order dividing $H$ as in [the first character estimate](2026-12-11-growing-orders.md) §1. These are all false assignments for the equation $b=a+1$. The global power requirement is extra.

For large integers $X$, put $L=\log X$, $M=\log L$. Let $H=H(X)\ge2$ be any prescribed integer with

$$
t=\log(\sqrt X/H),\qquad t/M\longrightarrow\infty .
$$

Then outside $o(X)$ integers $n\in[X,2X)$,

$$
2t-O(\sqrt{tM})\ \le\ \log\log_2(1+\mathcal B_H(n))\ \le\ 2t,        \tag{1}
$$

where $\log_2$ is to base two and all other logarithms are natural. This permits $H$ as large as $\sqrt X$ divided by an arbitrarily slowly growing superpolylogarithmic factor. The exceptions may depend on $H$.

**Endpoint.** Write $H_n=\operatorname{lcm}(1,\ldots,\lfloor\tfrac12\log n\rfloor)$ at sufficiently large $n$. Then the set

$$
\lbrace n:\mathcal B_{H_n}(n)>0\rbrace                                       \tag{2}
$$

has lower natural density zero and upper natural density one. The same holds if we require only the individual character tests of order at most $\tfrac12\log n$, still with the global $H_n$-th power condition. The implication from the stronger tests to those individual tests is immediate since each such order divides $H_n$. Conversely, for unit characters, each character of order dividing $H_n$ decomposes into primary parts, each a power of that character with prime-power order at most $\tfrac12\log n$. This follows by the Chinese remainder theorem on the order.

## 1. Cutting down the possible local indices

Set

$$
u=\sqrt{tM},\quad U=\lceil e^u\rceil,\quad T=X/(HU),\quad B=e^{u/32}.
$$

Thus $M=o(u)$ and $u=o(t)$. In particular $T/\sqrt X=e^{t-u+o(1)}$. Let $d_p=\gcd(H,p-1)$ for primes $p$. Uniformly for $T/(10L^2)\le y\le 4T$ we claim

$$
\sum_{p\le y}\log d_p\ll y M/L.                                   \tag{3}
$$

Indeed expand over prime powers $\ell^j\mid H$ with weight $\log\ell$. For $\ell^j>L^3$ use the trivial bound $y/\ell^j$ for primes $p\equiv1\bmod\ell^j$. The cost is at most $y(\log H)/L^3$. For $m=\ell^j\le L^3$ one has the elementary upper sieve bound
$\operatorname{card}\lbrace p\le y:p\equiv1\bmod m\rbrace\ll y/(m\log y)$, uniformly here. Summing gives (3) by $\sum_{\ell\le L^3}\log\ell/(\ell-1)\ll M$ and $\log y\asymp L$.

For completeness let $J=\lfloor y/m\rfloor$, $Q=\lfloor J^{1/3}\rfloor$ and let $S$ be the set of positive $i\le J$ for which $mi+1$ is a prime above $Q$. For every squarefree $q\le Q$ coprime to $m$ the periodic function

$$
g_q(i)=\prod_{\ell'\mid q}
 \left(1-\ell'\thinspace\mathbf1_{\ell'\mid mi+1}\right)
$$

equals one on $S$, has normalized Fourier coefficients supported on the reduced fractions of denominator $q$ and has squared coefficient sum $\varphi(q)$. The product runs over primes. This is the single-prime geometric sum followed by the Chinese remainder theorem, including $q=1$. Sum over $i\in S$, apply Cauchy–Schwarz at each $q$, then sum over these $q$. The additive large sieve gives

$$
|S|^2\sum_{\substack{q\le Q,\ (q,m)=1\cr q\ \mathrm{squarefree}}}
           1/\varphi(q)\le(J+Q^2)|S|.
$$

The sum is at least $\sum_{j\le Q,\ (j,m)=1}1/j\gg\log Q$, by grouping the latter terms according to their radical and summing the geometric series on each support. Coprimality here omits just multiples of one prime. Adding back at most $Q$ primes proves the bound. The sieve used is K. S. Kedlaya, [*Notes on analytic number theory*, §16.1, Theorem 16.1](https://kskedlaya.org/ant/chap-largesieve2.html), online edition accessed December 2026. We use [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3) for prime counts and their partial summations.

## 2. Turning two primes into eligible factorial blocks

Call a prime $p$ bad if $d_p>B$. For the positive integers $x\in[T/3,2T]$ consider the products $r p$ of primes supplied by K. Matomäki and J. Teräväinen (2023), [*Almost primes in almost all short intervals II*](https://doi.org/10.1090/tran/8869), Trans. Amer. Math. Soc. 376, 5433–5459, [Theorem 1.1, p. 1 of the preprint](https://arxiv.org/pdf/2207.05038#page=1). Applied with upper bound $\lceil 2T\rceil$, it gives at least $c(\log x)^{1.1}$ distinct products in

$$
(x,x+(\log x)^{2.1}],\qquad
       (\log x)^{1.09}<r\le(\log x)^{1.1}
$$

for all but $o(T)$ such $x$, with an absolute $c>0$. Here $L\le r\le L^2$ eventually. The number of products in $[T/3,3T]$ with $L\le r\le L^2$ and $p$ bad is

$$
\ll\sum_{L\le r\le L^2,\ r\ {\rm prime}}
 \frac{T M}{r L\log B}=o(T/L)                                       \tag{4}
$$

by (3) and partial summation for the reciprocal prime sum on this range. Each such product can be counted at $O(L^{2.1})$ different $x$. Markov's inequality shows that at all but $o(T)$ integers $x$ the conclusion still holds with a smaller absolute constant after removing all bad $p$.

Take any integer $U\le j<2U$ and $n\in[X,2X)$. Put

$$
z=n/(Hj),\qquad h=T/(100 H U L^2).
$$

We have $T/2<z<2T$, $h=o(T)$ and $h=\exp(2t-2u-O(M))$, which dominates every fixed power of $L$. For this $j$, at all but $o(X)$ values of $n$, at least $h/4$ of the integers $x\in[z-h,z-h/2]$ are good starting points in the preceding statement. Indeed each bad starting point affects at most $1+Hjh$ integers $n$. The total number of bad incidences is $o(ThHU)=o(Xh)$ uniformly in $j$. For any such good $n$ we therefore obtain $\gg h/L$ distinct products $r p\in[z-h,z]$ with $p$ not bad, by summing the counts and dividing by $O(L^{2.1})$ for multiplicity.

For each of these products,

$$
p\in\mathcal P=\lbrace p\ \mathrm{prime}: T/(5L^2)<p\le 3T\rbrace,\qquad
 0\le n-Hjrp\le 2HUh < p.
$$

Since $p>\sqrt{2X}$, this gives the exact identity

$$
e_p(n)=\lfloor n/p\rfloor=Hjr.                                    \tag{5}
$$

Averaging over the choices of $j$, all but $o(X)$ indices are good for at least $U/2$ of them. At a fixed $n,p$, (5) fixes $jr$, and $r\le L^2$, so at most $L^2$ pairs are counted for this prime. We have proved

$$
\operatorname{card}\lbrace p\in\mathcal P:H\mid e_p(n),\ d_p\le B\rbrace
       \gg Uh/L^3\gg T/(HL^5)                                      \tag{6}
$$

at all but $o(X)$ indices. Using many distinct scale factors $j$ is important. Taking only one would lose $U$ in (6).

## 3. Imposing the unit test and counting

The indicator for $-U_p(n)$ to be an $H$-th power modulo $p$ is the mean of the $d_p$ characters of order dividing $H$. Restrict throughout to $d_p\le B$ and $p\in\mathcal P$. The principal contribution on the left of (6), after this additional condition is imposed, is at least a constant times $T/(H L^5 B)$ at the stated indices.

For the other characters use (2) of [the window estimate](2026-12-11-windows.md) with coefficients $1/d_p$ on the indicated nonprincipal characters and zero elsewhere. We record explicitly why its proof applies without a fixed power gap here. Decompose $\mathcal P$ into dyadic bands $(P,2P]$ with at most a partial last band, starting at $T/(5L^2)$ and setting unused coefficients to zero. Uniformly on the bands,

$$
K=X/(HP)\gg U,\qquad K\ll UL^2,\qquad
 R=P^2/(4X)\gg\exp(2t-2u)/L^4 .
$$

These satisfy every inequality in the proof of that bound for large $X$. In particular $R,K\to\infty$, $2K<P$, $H<P$, $P^2>2X$, and the shifted character roots from distinct $k$ remain distinct as sets. No saving by a fixed power of $X$ is needed in the window count or in the complete character sum. The prime count in the full band is $\asymp P/\log P$ uniformly. As $R\ge U$ eventually and $\log P\asymp L$, the root mean square of the **unnormalized** nonprincipal sum on one band is

$$
\ll (P/H) U^{-1/8} L .
$$

Summing by the triangle inequality gives $O((T/H)e^{-u/8} L)$, which is $o(T/(H L^5 B))$. Chebyshev proves that at all but $o(X)$ indices there are at least

$$
c_1 T/(H L^5 B)=\exp(2t-O(u))
$$

eligible primes passing both conditions, for some absolute $c_1>0$. All are larger than $H$. As in [the first character estimate](2026-12-11-growing-orders.md) §5, take $b$ to be any nonempty product of their entire blocks. The unit test lifts since $p\nmid H$. The global $H$-th power property of $b$ implies all tests at primes dividing $a$. The local property of $-U_p$ implies all tests at primes dividing $b$ because $b/p^{e_p}$ is also an $H$-th power. We have $\log b\ll n M=o(\log N)$ by summing $\log p/p$ over $\mathcal P$. Hence $1<b<a$.

The lower bound follows. For the upper bound count all prime blocks through $n$ whose exponent is divisible by $H$. By (5) of [the window estimate](2026-12-11-windows.md) the expected count is $O(X/(H^2 L))$ here. Thus with probability $1-O(1/L)$ their number is at most $X/H^2=e^{2t}$. The empty subset is not counted, so $\log_2(1+\mathcal B_H(n))\le e^{2t}$. This proves (1).

## 4. Both natural-density extremes

Set $\psi(y)=\sum_{p^k\le y}\log p=\log \operatorname{lcm}(1,\ldots,\lfloor y\rfloor)$. Use Littlewood's oscillation theorem $\psi(y)-y=\Omega_\pm(\sqrt y\log\log\log y)$, as stated by R. P. Brent, D. J. Platt and T. S. Trudgian (2022), [*The mean square of the error term in the prime number theorem*](https://doi.org/10.1016/j.jnt.2021.09.016), J. Number Theory 238, 740–762, [§1, p. 740](https://maths-people.anu.edu.au/~brent/pd/rpb274-final.pdf#page=1).

Take arbitrarily large $y$ with $\psi(y)\le y-\sqrt y$. Set $Y=\lfloor e^{2y}\rfloor$, $H=\exp(\psi(y))$. For each fixed integer $j\ge1$, the dyadic range starting at $X=\lceil Y/2^j\rceil$ satisfies $t\ge\sqrt y-O_j(1)$. Applying (1) at each such range and using $H_n\mid H$ for $n\le Y$ proves upper density one in (2), first truncating to any fixed number of ranges and then increasing that number. The same construction supplies exponentially many free blocks on the $\sqrt{\log Y}$ scale.

Conversely, take arbitrarily large $y$ with $\psi(y)\ge y+\sqrt y$. Set $Y=\lfloor e^{2y+\sqrt y}\rfloor$, $H=\exp(\psi(y))$. Now $H\mid H_n$ for $e^{2y}\le n\le Y$. Each of the same fixed dyadic ranges has $X/H^2\to0$. By (5) of [the window estimate](2026-12-11-windows.md) even one prime block of positive exponent divisible by $H$ is absent at all but $o(X)$ indices there. The range below $e^{2y}$ costs a vanishing fraction of $Y$. This proves lower density zero, even when dropping the unit tests and the order $b<a$ in this last bound.

This oscillation is about a specified construction of false assignments. It does not bound survivors without the global power property or change the count of Brown indices.
