# A growing power bound on both signed squarefree cores

## 1. The bound

Write $L=\log n$, $M=\log L$. Fix

$$
0<c<1/(8\log 2),\qquad \theta=2c\log 2<1/4.
$$

For all sufficiently large $n$ and every nonprincipal primitive quadratic Dirichlet character $\chi$ with

$$
q=\operatorname{cond}\chi\le n^{c M},\qquad
 p\mid q\Longrightarrow p\le n,
$$

we claim

$$
\sum_{\substack{p\le n,\ p\ {\rm odd}\cr v_p(n!)\ {\rm odd}\cr\chi(p)=-1}}
       \frac{\log p}{p}
  \gg_c \frac{L^{1-2\theta}}{M^2}.                              \tag{13}
$$

This strengthens the fixed-power exclusion of [the dilation argument](2026-12-11-dilated-difference.md). That note gives the larger mass $\gg_A L$ under its more restrictive size bound $n^A$. In particular, if $ab=n!/4$ is any positive coprime split passing the quadratic row tests of that note, then

$$
\operatorname{sf}(a)> n^{c\log\log n},\qquad
 \operatorname{sf}(b)=1\quad\text{or}\quad
 \operatorname{sf}(b)> n^{c\log\log n}.                         \tag{14}
$$

Indeed apply (13) with $c$ increased slightly to absorb the discriminant factor 4. Every Brown split passes the tests. In the counting convention of (14) the constant can be taken arbitrarily close to $0.18033\ldots$ from below. This rules out a range of possible squarefree parts at every sufficiently large index. It does not exclude the doubled case or show existence of any further solution.

We prove the bound by changing the dilation weights, then truncating the Euler product at small primes. This produces a **finite sum of nonnegative terms** up to estimated errors. The last step is to show that just the prime terms already exceed the size of the original sum.

## 2. Cancellation with a varying number of differences

Keep the notation and estimates of [the dilation argument](2026-12-11-dilated-difference.md) §§2–4 with

$$
K=\lceil2cM+4\rceil,\quad D=2^K\asymp L^\theta,\quad
 \beta=1/(200D),\quad B=\lfloor n^\beta\rfloor,\quad
 \gamma=\beta/10,\quad\rho=\beta/20,\quad H=\lfloor n^{\beta/2}\rfloor .
$$

Thus the bound on $p\mid q$ here is even slightly smaller than in that note. Take

$$
\delta=\beta/10^5,\qquad
 n^{1-\gamma}\le X\le4n.
$$

We now prove for all intervals $I\subseteq[1,X]$ and real differentiable functions $f$ on $I$ with $\int_I|f'|\le n^{3\delta}$ and continuous derivative,

$$
\sup_{f,I}\left|\sum_{x\in I}\chi(x)\mathrm e(f(x))\right|
 \ll_{c,J} X L^{-J} \qquad\text{for every fixed }J>0.           \tag{15}
$$

When $q\le n^{3\rho}$ this follows by periodicity and partial summation. The point about the phase is to avoid paying its variation **after** taking $2^t$-th roots.

Here are all changes and uniform losses in the proof of (9) of [the dilation argument](2026-12-11-dilated-difference.md).

* Choose $q_0$ as there with $C_K=(2D)^3$ for the small-product case. The discarded prime powers have log product $O(C_K)=O(L^{3\theta})=o(\rho L)$ by the prime number theorem and $\theta<1/4$. Thus enough prime factors remain. The packing gives $t\le K$ as before.
* Take $\mathcal B$ to consist of **primes** in $(B,2B]$ not dividing $q$. By the prime number theorem and $\omega(q)\ll L M$, $|\mathcal B|\gg B/\log B$. Use the weight in (10) of that note with each summand multiplied by $\mathrm e(f(y/b))$. The identity still holds with the twisted sum on the right. Every $y\le Y=2BX$ has at most $\log Y/\log B\ll D$ eligible prime divisors. Hence every intermediate differenced weight is bounded by $(C D)^D=\exp(O(D M))$, including on the translated intervals. In particular its square is $n^{o(\rho)}$, since $D M=o(\rho L)$. The same bound $\exp(O(D M))$ works in (12) in place of $n^{o(1)}$: for each admissible least common multiple $r$ the number of tuple entries that can be chosen at any position is at most $D$, as $r$ is a product of at most $D$ such primes. Sum $D^D/r$ over all $r\le(2B)^D$. The crude number of tuples is still at most $(2B)^D=n^{1/200+o(1)}$.
* Apply (11) of that note with complex conjugation retained. For any one expanded tuple in the last sum the phase is a signed sum of at most $D$ translates and rescalings $f((y+s_\varepsilon)/b_\varepsilon)$, each evaluated inside $I$. On its intersection interval the integral of the absolute derivative of the sum is at most $D n^{3\delta}$. By partial summation the complete-period plus remainder bounds for that progression may both be multiplied by $O(1+D n^{3\delta})\le n^{4\delta}$. Indeed those bounds hold on every subinterval with the original upper length $Y/r+1$.
* For $q_0\le n^{2\rho}$ composed of primes $p\ge(2D)^3$, the bound $D/\sqrt p+D^2/p\le p^{-1/6}$ holds, so the normalized complete sum in absolute value has mean at most $D q_0^{-1/6}$. The normalized remainder contributes at most $n^{4\delta}(2B)^D q_0/Y$. For a single prime $p\ge n^\rho$ the bad-shift fraction is at most $D^2(p^{-1}+H^{-1})$. Use the unexpanded bound $\exp(O(D M))$ for the normalized sums there. In the good case the normalized complete estimate is $D/\sqrt p$ and the remainder is $\ll (1+D)p^{3/4}$ per tuple before the phase loss, by the translate argument with degree at most $2D$. This costs $\ll n^{4\delta}(2B)^D(1+D)p^{3/4}/Y$ after normalization. These remainder bounds save a fixed positive power of $n$, since $p\le n$.

In both cases the last average $U_t$ is therefore at most $n^{-\rho/10}$ for large $n$. Indeed the complete-period terms after summation over tuple weights are at most $n^{4\delta+o(\rho)}n^{-\rho/6}$ and $4\delta<\rho/100$. The earlier averages satisfy

$$
U_{j-1}^2\le C\big(n^{o(\rho)}/H+U_j\big)
$$

with an absolute constant $C$. Taking square roots successively, or bounding the two terms by twice their maximum, gives $U_0\ll \exp(-\rho L/(10D))$. The products of constants have bounded logarithms by the geometric series. Since $\rho L/D\gg L^{1-2\theta}$, the dilation normalization loss $O(\log B)$ is harmless. This proves (15).

## 3. Separating the top band

Put

$$
\mathcal I=(n^{1-2\delta},n^{1-\delta}],\qquad z_p=(-1)^{v_p(n!)} .
$$

We have

$$
\sum_{p\in\mathcal I}\chi(p)z_p/p=o(\delta),\qquad
 \sum_{p\in\mathcal I}1/p\sim\delta .                           \tag{16}
$$

For the first assertion use the proof of (6)–(7) in [the Euler-product argument](2026-12-11-positive-jumps.md) with this varying $\delta$. To make the uniformity explicit, cut the band into pieces of $(P,2P]$ with $P\in\mathcal I$ or its left endpoint, starting at that endpoint. Take the convolution cutoff $n^{3\delta}$. For a fixed nonzero integer frequency $h$ the long-variable phase $h n/(2vx)$ has variation $O_h(n^{2\delta})\le n^{3\delta}$ and $X=2P/v\ge n^{1-8\delta}$. Use (15) directly, removing any $\log x$ by partial summation. The corresponding untwisted first-derivative estimate still gains $\gg_h n^\delta$ before logarithmic losses. In the bilinear estimate replace the elementary pointwise divisor bound by $\sum_{x\le 2U}\tau(x)^2\ll U L^3$, from counting pairs of divisors $a=g r,b=g s$ with $\gcd(r,s)=1$ and summing $2U/(g r s)$ over $g,r,s\le2U$. The squared bound per box is then $\ll_h P^2 L^5 n^{-\delta/2}$, by exactly the same split at $|v-w|=V n^{-\delta/2}$. All these savings beat every power of $L$. The fixed-accuracy continuous approximations to the square wave, followed by letting that accuracy tend to zero, give $o(P)$ uniformly on each subinterval. By partial summation against $1/(p\log p)$ the cost per piece is $o(1/L)$. There are $O(1+\delta L)$ pieces. The second assertion follows by the same dyadic partial summation from the prime number theorem, or from $\sum_{p\le x}\log p/p=\log x+O(1)$.

Use also the digit estimate of [the uniform digit estimate](2026-12-11-growing-digits.md) (1) with $\alpha=1/2$. For

$$
\lambda=\delta/(100 M),\qquad y=n^\lambda,\qquad
 Z=n^{1-\delta}
$$

we have uniformly on all intervals $I\subseteq(y,Z]$

$$
\left|\sum_{p\in I}z_p/p\right|\ll_{c,J} L^{-J}
       \qquad\text{for every fixed }J>0 .                       \tag{17}
$$

Indeed $\lambda L\gg_c L^{1-\theta}/M$ exceeds any fixed multiple of $L^{3/4}(\log\log L)^{1/4}$ eventually, since $\theta<1/4$. Also $n^{-\delta}$ beats any negative power of $L$. Changing $v_p(n!)\log p/n$ to $\log p/p$ costs at most $O(n^{-\delta}+\log y/y)$ by Legendre and the prime number theorem, with the digit-count error $O(L/\log p)$ summed on the band using $\pi(Z)\ll Z/L$. Divide by $\log p$ by partial summation.

## 4. A rough sum with small absolute value

Consider the sum over positive integers

$$
S=\sum_{\substack{m\in\mathcal I\cr p\mid m\ \Rightarrow\ p>y}}\frac{\chi(m)}m.
$$

We claim $S=O_c(L^{-10})$. Use inclusion-exclusion over $d\mid\prod_{p\le y}p$. For $d\le n^\delta$ the inner sum of $\chi(k)/k$ over $dk\in\mathcal I$ is $O_c(L^{-20})$ by (15) with phase zero and partial summation over dyadic pieces, taking $J=22$. The smallest scale is at least $n^{1-3\delta}$. The outside sum of $1/d$ costs $O(L)$. For the remaining $d$,

$$
\sum_{\substack{d\mid\prod_{p\le y}p\cr d>n^\delta}}\frac1d
 \le e^{-\delta/\lambda}
       \prod_{p\le y}(1+p^{-1+1/\log y})\ll L^{-100}\log y .
$$

Indeed $p^{1/\log y}-1\ll(\log p)/\log y$ here, so the extra sum in the logarithm is bounded. Use $\sum_{p\le y}1/p=\log\log y+O(1)$ and the trivial $O(L)$ bound for each remaining inner sum. The two elementary Mertens estimates used here also follow by expanding $\log(\lfloor x\rfloor!)$ as a sum over prime powers. Replacing $\lfloor x/p^j\rfloor$ by $x/p^j$ costs $O(x)$ by the prime number theorem, and $\sum_p\sum_{j\ge2}\log p/p^j$ is finite. Partial summation gives the reciprocal estimate.

## 5. Replacing prime weights by nonnegative ones

For arbitrary real weights $w(p)$ on $y<p\le Z$ with $|w(p)|\le2$, write

$$
\mathcal E(w;I)=\sum_{k\ge0}\frac1{k!}
    \sum_{\substack{y<p_1,\ldots,p_k\le Z\cr p_1\cdots p_k\in I}}
    \prod_{j=1}^k\frac{w(p_j)}{p_j}
$$

including the empty product when appropriate. For any bounded interval $I$ the sum is finite. Then

$$
S=\mathcal E(\chi;\mathcal I)+O(L/y).
$$

Indeed the coefficients agree on squarefree integers and the absolute discrepancy on the remaining integers is bounded by the sum of $1/m$ over $m\le Z$ divisible by $p^2$ for some $p>y$, which is $O(L/y)$.

Put

$$
b(p)=\max(0,\chi(p)+z_p),\qquad
 E=\sum_{\substack{y<p\le Z\cr z_p=-1,\ \chi(p)=-1}}\frac1p.
$$

Thus $0\le b(p)\le1+z_p$. The error $e(p)=b(p)-\chi(p)-z_p$ is zero unless $z_p=-1$ and $\chi(p)\ne1$. It equals 2 when $\chi(p)=-1$ and 1 when $\chi(p)=0$. Hence $\sum e(p)/p\le2E+O(L M/y)$. Interpolate by $w_s=(1-s)\chi+s b$ for $0\le s\le1$. Differentiating the finite sum gives

$$
\mathcal E(b;\mathcal I)-\mathcal E(\chi;\mathcal I)
 =\int_0^1\sum_{y<p\le Z}\frac{z_p+e(p)}p\thinspace
          \mathcal E(w_s;\mathcal I/p)\thinspace ds .                    \tag{18}
$$

For the $z_p$ part expand the other factors first, so that the range for $p$ is always an interval. Apply (17) with $J=20$. The cost of the other factors in absolute value is at most $\exp(2\sum_{p\le Z}1/p)\ll L^2$. Thus this part is $O_c(L^{-18})$.

For the other part of (18) we use the uniform bound

$$
|\mathcal E(w_s;\mathcal I/p)|\ll 1+\delta/\lambda.             \tag{19}
$$

For its proof let $g_s(m)$ be the coefficients for $|w_s|$, meaning that $\mathcal E(|w_s|;I)=\sum_{m\in I}g_s(m)/m$. These nonnegative coefficients vanish off integers with all prime factors in $(y,Z]$ and on such integers equal $\prod_{p^j\parallel m}|w_s(p)|^j/j!$. Thus $g_s(1)=1$ and

$$
g_s(m)\log m=\sum_{\substack{p\mid m\cr y<p\le Z}}|w_s(p)|\log p\thinspace g_s(m/p).
$$

For $y\le T\le Z$, $|w_s(p)|\le 1+s z_p$, so by (17) and Mertens,

$$
\sum_{m\le T}\frac{g_s(m)}m
 \le \exp\left(\sum_{y<p\le T}\frac{|w_s(p)|}p\right)
 \ll \log T/\log y .
$$

Summing the logarithmic identity, using $\sum_{p\le x}\log p\ll x$ for the inner prime sum, gives

$$
\sum_{m\le T}g_s(m)\log m
 \ll T\sum_{k\le T}\frac{g_s(k)}k
 \ll T\log T/\log y .
$$

In each $(T/2,T]$ with $y\le T\le Z$ this yields $\sum g_s(m)/m\ll1/\log y$. There are $O(1+\delta L)$ pieces in $\mathcal I/p$, stopping below $y$ with only 1 possibly contributing. This proves (19).

Since all terms of $\mathcal E(b;\mathcal I)$ are nonnegative, the estimates yield

$$
\sum_{p\in\mathcal I}\frac{b(p)}p\ll_c
        L^{-10}+(1+\delta/\lambda)E.                           \tag{20}
$$

On the other hand $b(p)=1+\chi(p)z_p-e(p)$, as is seen by checking $z_p=1$ and $-1$, including the case $\chi(p)=0$. Thus by (16)

$$
\sum_{p\in\mathcal I}\frac{b(p)}p
 =(1+o(1))\delta-\sum_{p\in\mathcal I}\frac{e(p)}p
 \ge (1+o(1))\delta-2E-O(LM/y).
$$

This proves $E\gg_c\lambda$ from (20). Multiplying by $\log y$ proves (13).

## 6. Scope and dependencies

The exact reciprocal sum over large prime factors makes the digit error additive even for products of many primes. A negative prime weight with odd valuation has a direct cost in (18), so a failure of only a few quadratic rows is covered as well. The exponent in (14) is restricted by $\theta<1/4$. The proof does not give the much larger scale $\log q\gg\sqrt n$ in the GRH argument N4.68. It makes no use of Dirichlet GRH or any announcement.

All inputs beyond elementary inequalities are those of [the dilation argument](2026-12-11-dilated-difference.md) (in particular the complete prime-field polynomial Weil bound), [the Euler-product argument](2026-12-11-positive-jumps.md) §3 (Vaughan's identity proved there), and [the uniform digit estimate](2026-12-11-growing-digits.md) (1). The independent fixed-power argument through the weak limit is not needed for this quantitative bound.
