# The typical cost of moving primes through two detectable orders

Let $n\ge4$, $N=n!/4$, $R=\operatorname{rad}(N)$, $e_p=v_p(N)$, and let $1<a<b$ be any coprime split $ab=N$. For each prime $p\le n$ take $G_p(t)=p+\sum_{i=1}^{k}w_{p,i}t^i$ with integral coefficients and $F_x(t)=\prod_{p\mid x}G_p(t)^{e_p}$. Fix $k\ge2$ and let $\mu_k(a,b)$ be the minimum of $\max |w_{p,i}|$ subject to

$$
F_b-F_a=b-a+O(t^{k+1}),\qquad
 w_{p,i}\ne0\quad\text{for some } p\le n,\ 1\le i\le k/2.
$$

The second condition demands movement in at least one prime early enough to see the square of its first term. It imposes no movement of either full product. An empty minimum is infinity. Write

$$
B_\ast(n)=\log\log n\cdot\log\log\log n,\qquad
 I=\int_0^1\log(2\lfloor1/u\rfloor+1)\thinspace du
   =\sum_{r\ge1}\frac{\log(2r+1)}{r(r+1)} .
$$

**Theorem.** Uniformly in the split and $k\ge2$,

$$
\mu_k(a,b)\ll B_\ast(n)
$$

for all sufficiently large $n$. For every fixed $0<c<1/(2I)$, outside a set of indices $n$ of natural density zero one has, simultaneously for *all* splits and all $k\ge2$,

$$
\mu_k(a,b) > c B_\ast(n).
$$

For those same typical indices, preserving the gap with coefficients bounded by $cB_\ast(n)$ actually fixes both products through $k$, for every $k$, without any upper bound on the order. The estimate concerns ordinary factorial indices. There is no reason a sparse sequence of Brown indices must meet the typical set.

## 1. Keeping the denominators of the factorial slopes small

For $z\to\infty$, all but $o(\pi(z))$ primes $p\le z$ have every prime factor of $p-1$ at most $y=z/(\log z)^3$. Here is an elementary upper sieve proof using only the prime number theorem, for instance with the [error quoted here](2026-12-11-stable-bands.md). The excluded primes have the shape $p=hq+1$ with $1\le h\le(\log z)^3$ and $q>y$ prime. Let $T$ be the smallest even integer at least $40\log\log z$, and put $v=z^{1/(4T)}$. Sieve the integers $1\le q\le z/h$ by the primes $(\log z)^3<r\le v$. At each such $r$ the conditions $q\ne0$ and $hq+1\ne0$ exclude two distinct classes. Every candidate passes since $v<y$ eventually.

Truncate inclusion-exclusion after $T$ primes. It gives an upper bound because for an integer violating $l>0$ conditions the contribution is $(-1)^T\binom{l-1}T\ge0$. Every set of $j$ primes contributes $2^j$ classes by the Chinese remainder theorem. The total endpoint error is $O((T+1)(2v)^T)=O(z^{1/2})$. The proportion in the main term differs from $\prod_r(1-2/r)$ by at most

$$
(2\sum_r 1/r)^{T+1}/(T+1)!\ll (\log z)^{-5}
$$

by the next Bonferroni bound and $\sum_{r\le v}1/r\le (1+o(1))\log\log z$. Partial summation of the prime number theorem also gives $\sum_{(\log z)^3<r\le v}1/r=(1+o(1))\log\log z$. The product is at most $(\log z)^{-2+o(1)}$. Summing the resulting bounds $O(z^{1/2})+(z/h)(\log z)^{-2+o(1)}$ over $h$ proves the assertion.

If $D$ is the least common multiple of $p-1$ over the retained primes, then

$$
\log D\le\pi(y)\log z=o(z/\log z).
$$

## 2. A small motion at every index

Take $z=C B_\ast(n)$ with a sufficiently large absolute $C$. At least one of the two sides contains a set $S$ of at least $(1/2-o(1))z/\log z$ retained primes. For $p\in S$,

$$
e_p=n/(p-1)+O(\log n)
$$

by Legendre's formula. Each subset sum of the $e_p$ lies within $O(z\log n)$ of $n$ times a multiple of $1/D$ in $[0,z]$. Thus the number of possible integer sums is

$$
O((zD+1)(1+z\log n))=\exp((1+o(1))\log\log n).
$$

But $2^{|S|}$ exceeds this for $C>2/\log 2$. Subtracting two colliding subsets gives $u_p\in\lbrace-1,0,1\rbrace$, supported on $S$, not all zero, with $\sum e_pu_p=0$.

Put $s=\lfloor k/2\rfloor$ and let $G_p/p$ equal the truncation of $\exp(6u_p t^s)$ through order $k$. Only the powers $1,2,3$ of $t^s$ may occur beyond the constant, with integral coefficients of magnitude at most 36. Both products are constant through $k$ by the zero sum. Some prime moves at order $s$, and the cost is at most $36z$.

## 3. Necessary restrictions at the first two orders

Work on $X\le n<2X$, with $X$ a large integer. Set $L=\log X$, $M=\log L$ and $B=c B_\ast(2X)$. Suppose every coefficient is bounded by $B$. If all primes are fixed the conclusion is immediate. Otherwise let $s$ be the first positive order with any moving prime. Every coefficient of positive degree of $F_x$ through degree $2s$ is divisible by $x/\gcd(x,\operatorname{rad}(x)^2)$, since expansion replaces at most two constant factors. In absolute value it is at most

$$
x(nB+(nB)^2),
$$

since $\sum_{p\mid x}e_p/p\le n$ by comparison to $\sum_{j\ge2}n/(j(j-1))$. Any nonzero common coefficient must therefore have magnitude at least $N/R^2$. This exceeds $a(nB+(nB)^2)$ for large $n$, by $b\ge\sqrt N$, Stirling and $\log R=O(n)$. So both products are constant through $\min(k,2s)$. This already proves the last assertion of the theorem if early movement is excluded.

Suppose $2s\le k$. Write $w_p=w_{p,s}$. Then

$$
\sum_{p\le n} e_p w_p/p =0,\qquad
 w_p\ne0\ \text{for at least one prime}.
 \tag{1}
$$

Moreover,

$$
p\nmid w_p\quad\Longrightarrow\quad p^2\mid e_p .
 \tag{2}
$$

Indeed, in the localization at $p$ all other factors $G_q/q$ are integral units as series. Thus $(G_p/p)^{e_p}$ is integral there through $2s$, as $F_x/x=1+O(t^{2s+1})$ on that side. The coefficient at $s$ forces $p\mid e_p$ when $p\nmid w_p$. At $2s$ the linear contribution $e_pw_{p,2s}/p$ is then integral and the other term is $\binom{e_p}{2}w_p^2/p^2$. This forces $v_p(e_p)\ge2$ for odd $p$, and even $v_2(e_2)\ge3$ at two.

## 4. An atom bound for combinations of factorial valuations

Let $s\ge1$ distinct primes $p\le V$, $V\ge2$, and nonzero integer weights $A_p$ be fixed for the interval (their sizes need not be bounded). In this section $s$ denotes the number of primes. For uniform integers $n\in[X,2X)$, and every integer $b_0$,

$$
\Pr\left(\sum A_p v_p(n!)=b_0\right)
 \ll \sqrt{s+V}\sqrt{\frac{s\log(2V)}{\log X}}
 \tag{3}
$$

with an absolute constant. Here is the precise modification of the digital Fourier argument of [the proof of A7.17, §1](2026-12-11-growing.md).

Use Fourier inversion on $[0,1)$ at frequency $\tau$. The prime factors in the mean are $g_p(n)=\mathrm e(A_p\tau v_p(n!))$, where $\mathrm e(t)=\exp(2\pi i t)$. At one chosen prime $p_\ast$ let $\rho=\Vert A_{p_\ast}\tau\Vert_{\mathbb R/\mathbb Z}$. For any $k\ge1$ the mean of $g_{p_\ast}(n)\mathrm e(\omega n)$ on $0\le n<p_\ast^k$ is $O(\exp(-c_1 k\rho^2))$ uniformly in real $\omega$. In fact, with $p=p_\ast$, the digit phases satisfy $\omega_{i+1}=p\omega_i+A_p\tau$. Thus at least one of two consecutive distances to the integers is at least $\rho/(2p)$. Its geometric mean is bounded in modulus by $1-c_2\rho^2$. For distance $x\in[\rho/(2p),1/p]$ use the decreasing sine ratio from (11) in that proof at the left endpoint, at most $\cos(\pi\rho/4)$ since $p\ge2$. For $x>1/p$ use $1/(2px)\le1/2$.

Use the differencing and carry argument of [the proof of A7.17, §1](2026-12-11-growing.md) with interval length $X$, $H=\lfloor X^{1/(4s)}\rfloor$ and $\nu=c_3\rho^2/\log(2V)$, for an absolute $c_3>0$ sufficiently small. If $\rho^2\log X/(s\log(2V))$ is bounded the desired bound on this Fourier integrand below follows trivially by enlarging its constant. Otherwise $H^\nu\ge8$ and $V^s\le X^{1/8}$ as there. Take $H^{1+\nu}\le L_p=p^{k_p}<p H^{1+\nu}$. Only the single-prime Fourier bound at $p_\ast$ is needed. It gives $O(L_{p_\ast}^{-4\nu})$, while at each prime the high digit terms cancel off the carry set. The cyclic autocorrelation and Cauchy–Schwarz step then gives

$$
\left|\frac1X\sum_{X\le n<2X}\prod_p g_p(n)\right|
 \ll\sqrt{s+V}\exp\left(-c_4\frac{\rho^2\log X}{s\log(2V)}\right).
$$

The absolute constants do not depend on $\rho$ since only geometric digit means, the inequality $H^\nu\ge8$, and the same finite sum and carry bounds enter. Integrating gives (3) since $A_{p_\ast}\tau$ is uniform modulo one.

## 5. Counting the necessary short vectors

Let $Z=\sqrt M$. The proportion of indices in $[X,2X)$ with $p^2\mid e_p$ at some $Z<p\le n$ is $O(1/Z)$. Indeed $p$ is odd eventually, $1\le e_p\le 2X/(p-1)$, and any one valuation occurs for at most $p$ indices since it strictly increases at every multiple of $p$. Count only positive multiples of $p^2$ and sum $2X/(p(p-1))$ over $p>Z$.

Outside that exceptional set, (2) forces $p\mid w_p$ for $p>Z$, so $w_p=0$ for $p>B$. There are at most

$$
(2\lfloor B\rfloor+1)^{\pi(Z)}
 \prod_{p\le B}(2\lfloor B/p\rfloor+1)
 =\exp((Ic+o(1))M)
$$

possible vectors. For the product, the prime number theorem gives the integral defining $I$ on any interval $p/B\ge\eta>0$. The tail $p\le\eta B$ contributes $O(\eta(1+|\log\eta|) B/\log B)+o(B/\log B)$ to its logarithm by dyadic subdivision down to $\sqrt B$ and the crude bound below that point. Also $B/\log B\sim c M$ and $\pi(Z)\log(2B+1)=o(M)$.

Multiply (1) by the product of primes through $B$ and move the fixed correction from $e_2=v_2(n!)-2$ to the right. Every nonzero vector then gives an event of the form (3), with $V=B$ and $s\le\pi(B)$. Its probability is at most $\exp((-1/2+o(1))M)$. The union bound tends to zero by $Ic<1/2$. This proves the theorem on dyadic intervals, and summing them gives natural density one.
