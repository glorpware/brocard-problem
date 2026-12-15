# A limitation on transferring integer and smooth estimates to primes

Arguments, dilations and variables in sums are integers. The examples below concern logical implications between estimates on arrays. They do not have the differential identities of the reciprocal functions. Exact identities of that kind remain available for attacking the actual prime problem.

We construct real arrays whose deviations from $n/m^i$ are $O(P^{1/4})$, a uniform relative $P^{-3/4+o(1)}$ on all early digits in our examples. The arrays have the integer parity cancellation of the trajectory method, the smooth prime and bilinear estimates needed for the cumulative Fourier argument, and small-dilation parity cancellation all the way to a fixed power of $P$. They can even satisfy cancellation against every bounded multiplicative weight at order $P/\log P$. Yet the full parity product is $+1$ at **every** prime. The examples work throughout the gap $J^2(\log J)^2\ll l=o(J^3)$, where $l=\log P$ and $n=P^J$.

The main arithmetic fact for the construction is an elementary model using three prime factors in place of one. In particular it works without ruling out exceptional real zeros.

## 1. A signed weight invisible to linear phases

There are absolute constants $c,\delta>0$ such that for every sufficiently large integer $P$ there is a real weight $A(m)$ on $(P,2P]$ with the following properties.
* $|A(m)|\le1$ and $A(p)=1$ on primes.
* $A(m)=0$ whenever $m$ has any prime factor $\le P^\delta$.
* Uniformly over real $\alpha$ and subintervals $I\subseteq(P,2P]$,

$$
\left|\sum_{m\in I} A(m)\mathrm e(\alpha m)\right|
 \ll P\exp(-c\sqrt{l}). \tag{1}
$$

Here $\mathrm e(t)=\exp(2\pi\mathrm i t)$. Take $\delta=10^{-4}$, $b=1/5$, $H=\log(b/\delta)$ and let $\mathcal R$ be the primes in $(P^\delta,P^b]$. Define

$$
A(m)=\mathbf1_{m\ \mathrm{prime}}-
 \frac{1}{H^2\log m}\sum_{r,s\in\mathcal R}\sum_{p\ \mathrm{prime}:\ rsp=m}\log p. \tag{2}
$$

In this sum $p>P^{1-2b}$ is uniquely determined by $m$ if present, and the other factors give at most two ordered pairs. Thus the first two claims are immediate. For (1), first prove the estimate with weight $(\log m)A(m)$ on every subinterval. Partial summation gives the desired bound.

### 1.1. Major arcs

The only external analytic input is the classical prime number theorem in arithmetic progressions with its exceptional term retained, as in A. Strömbergsson (Uppsala University, [fall 2008 edition](https://www2.math.uu.se/~ast10761/analtalt08/analtalt08.html)), [*Analytic Number Theory — Lecture Notes Based on Davenport's Book*, Theorem 15.1, p. 222, and (528), p. 230](https://www2.math.uu.se/~ast10761/analtalt08/www_notes.pdf#page=222). In the notation needed here, for each modulus $q$ and each unit $d$ modulo $q$ the measure of primes weighted by $\log p$ up to $X$ in that class has cumulative main term

$$
\frac{X-\chi(d) X^\beta/\beta}{\varphi(q)}
$$

and error $O(X\exp(-c_0\sqrt{\log X}))$ with absolute constants. The second term is omitted unless there is an exceptional real nonprincipal character $\chi$ modulo $q$ with its exceptional zero $\beta$. These are fixed for the modulus, and $3/4<\beta<1$. We only need $P^\delta\le X\le2P$, $q\le R=\exp(c_1\sqrt l)$ for sufficiently small absolute $c_1>0$. Write $E=\exp(-c_0\sqrt{\delta l})$.

Consider $\alpha=a/q+u$ with $(a,q)=1$, $q\le R$, $|u|\le2R/P$. Write

$$
C_q=\frac{1}{\varphi(q)}\sum_{d\bmod q}^\ast\mathrm e(ad/q),\qquad
 D_q=\frac{1}{\varphi(q)}\sum_{d\bmod q}^\ast\chi(d)\mathrm e(ad/q),
$$

where the star denotes units and all expressions involving $\chi$ are omitted if necessary. Both have modulus at most one. For $r,s\in\mathcal R$ the progression theorem and partial summation give

$$
\sum_{p:\ rsp\in I}(\log p)\mathrm e(\alpha rsp)
 {}=
 \frac{1}{rs}\int_I\mathrm e(ut)
 \left(C_q-\chi(rs)D_q(t/(rs))^{\beta-1}\right)dt
 +O\left(\frac{P}{rs}q R E\right). \tag{3}
$$

The sum is over primes. All prime factors here exceed $q$. Multiplication by $rs$ permutes the unit classes, giving the factor $\chi(rs)$ since $\chi$ is real. The smooth exponential has variation $O(R)$ on the integration interval. The corresponding formula for the first term of $(\log m)A(m)$ is exactly (3) with $rs=1$.

The same progression theorem gives

$$
\sum_{r\in\mathcal R}\frac1r=H+O(E),\qquad
 \sum_{r\in\mathcal R}\frac{\chi(r)}{r^\beta}
 =-H+O(q E P^{b(1-\beta)}). \tag{4}
$$

For the first identity use $q=1$ and partial summation with $1/(t\log t)$. For the second, the log-weighted sum against $\chi$ has main term $-X^\beta/\beta$ by character orthogonality and error $O(qXE)$. Partial summation with $t^{-\beta}/\log t$ gives $-H$ as main term, with the displayed error since $\int_{P^\delta}^{P^b}dt/(t\log t)=H$ is bounded independently of $P$.

On summing (3) in $r,s$ the two terms use the squares of the respective sums in (4). In the exceptional term the extra factor $t^{\beta-1}$ compensates both powers of $P^{b(1-\beta)}$, since $2b<1$. Thus after division by $H^2$ the main terms agree with those at $rs=1$ to total error $O(P R^2 E)$. The summed remainders in (3) satisfy the same bound. Choose $c_1$ sufficiently small so this is $O(P\exp(-c\sqrt l))$. In effect the three exceptional signs multiply to the original exceptional sign.

### 1.2. Minor arcs

Outside those arcs, Dirichlet approximation with denominator bound $\lfloor P/R\rfloor$ gives a reduced fraction $a/q$ with $R<q\le P/R$ and $|\alpha-a/q|\le q^{-2}$. The following details recall the elementary linear-phase estimates. On blocks of at most $q/2$ consecutive integers $h$, the points $h\alpha\bmod1$ are separated by at least $1/(2q)$, by the rational approximation. Thus for $T,U\ge1$

$$
\sum_{1\le h\le T}\min(U,\Vert h\alpha\Vert^{-1})
 \ll (T/q+1)(U+q\log(2q)). \tag{5}
$$

Here $\Vert\cdot\Vert$ denotes distance from the nearest integer. If $T\le q/2$, comparison with the point 0 removes the term $U$ on the right, by the same separation. These bounds follow by ordering distances from 0 and summing the harmonic series.

For a dyadic bilinear sum with $x\asymp X$, $y\asymp Y$, $XY\asymp P$, $xy\in I$, and coefficients $a_x,b_y$ with squared sums $\ll X l^B,Y l^B$ for some absolute $B$, Cauchy–Schwarz in $x$ and the geometric sum on each overlap interval give

$$
\left|\sum a_x b_y\mathrm e(\alpha xy)\right|^2
 \ll XY l^{2B}\left(X+\sum_{1\le h\le O(Y)}\min(O(X),\Vert h\alpha\Vert^{-1})\right).
$$

Indeed $h$ is a difference of two $y$ values and each shifted sum of coefficient products costs $O(Y l^B)$ by Cauchy–Schwarz. Thus (5) bounds the square by

$$
\ll P^2 l^{2B+1}(X^{-1}+Y^{-1}+q^{-1}+q/P).
$$

This suffices for the three-prime sum by taking $x=rs$, $y=p$. The coefficient on $x$ is at most two and both variables exceed $P^\delta$. All dyadic decompositions here cost at most powers of $l$.

For the prime sum replace its log weight on primes by the von Mangoldt function $\Lambda$ at cost $O(\sqrt{P} l^2)$ for higher prime powers. Use the convolution identity

$$
\Lambda=\Lambda_{\le}+\mu_{\le}\ast\log-\Lambda_{\le}\ast\mu_{\le}\ast1+
 \Lambda_{>}\ast(\mu_{>}\ast1)
$$

with cutoff $P^{1/3}$, Möbius function $\mu$, and constant function $1$. It follows by expansion using $1\ast\Lambda=\log$ and $1\ast\mu$ equal to the convolution identity. The first term vanishes here. The last uses the bilinear bound with both variables $\gg P^{1/3}$. Its coefficients are bounded by $O(l)$ and by the divisor count, whose squared sum to $Y$ is $O(Y\log^3(2Y))$ by summing $Y/[d,e]$ over pairs of divisors, writing out their gcd. For the other two terms the geometric sum and partial summation cost at most

$$
O\left(l^2\sum_{d\le P^{2/3}}\min(2P/d,\Vert d\alpha\Vert^{-1})\right).
$$

Here $|(\Lambda_{\le}\ast\mu_{\le})(d)|\le\log d$. In a dyadic range $d\asymp D$ entirely below $q/2$, (5) without $U$ costs $O(q\log(2q))$. Otherwise $D\gg q$, so (5) with $U\asymp P/D$ costs $O(P/q+D\log(2q))$. This proves the claimed saving on the minor arcs, completing (1).

## 2. Arrays matching the estimates

For positive integers $P,J$, take $n=P^J$, $J\to\infty$, and $J^2(\log J)^2\ll l=o(J^3)$. We may take the lower implied factor as large as desired. Put $U=l/J^2$, so $U=o(J)$ and $U=o(\sqrt l)$. Write $F_i(m)=n/m^i$ and $g(t)=(-1)^{\lfloor t\rfloor}$. There exist deterministic arrays $Y_i(m)$ with

$$
Y_J(m)=F_J(m)<1,\qquad |Y_i(m)-F_i(m)|\le 2P^{1/4}\quad (1\le i<J)
$$

satisfying the following estimates simultaneously. Write $S_i(m)=g(Y_i(m))$ and $f(m)=\prod_{i\le J}S_i(m)$. All linear twists $\theta$ are real, and the intervals are arbitrary subintervals of the stated range.

1. **Prime parity.** $f(p)=1$ at every prime in $(P,2P]$.
2. **Integer parities.** For every subset $S\subseteq\lbrace1,\ldots,J\rbrace$ meeting $\lbrace1,\ldots,J-1\rbrace$,

$$
\left|\sum_{m\in I}\mathrm e(\theta m)\prod_{i\in S}S_i(m)\right|
 \ll P\exp(-c\sqrt l).
$$

3. **Small dilations.** For distinct positive integers $v,w\le P^\delta$, on any interval $I'$ with $vx,wx\in(P,2P]$,

$$
\left|\sum_{x\in I'}\mathrm e(\theta x) f(vx) f(wx)\right|
 \ll (P/v)\exp(-c\sqrt l).
$$

In particular this implies the two-dilation formula of [A7.30–31](2026-12-11-small-dilations.md) in this range with the same error after reducing $c$. Indeed the nontrivial constant there is $\le2^{-J(J-1)/2}$ and $\sqrt l=o(J^2)$. The diagonal formula holds identically.
4. **Smooth phases.** Let $T(m)=\mathrm e(\sum_{i\le J}\alpha_i Y_i(m))$ for any real coefficients with $|\alpha_i|\le\exp(U)$, with at least one $i<J$ satisfying $|\alpha_i|\ge\exp(-U)$. Uniformly for $1\le v\le 2P^{2/3}$ and $vx\in(P,2P]$ one has

$$
\left|\sum_{x\in I'}\mathrm e(\theta x) T(vx)\right|\ll (P/v)\exp(-cJ),\qquad
 \left|\sum_{p\in I}(\log p)\mathrm e(\theta p) T(p)\right|\ll P\exp(-cJ).
$$

The first bound also holds with the extra factor $\overline{T'(wx)}$ for any distinct positive integer $w\le 2P^{2/3}$ and $wx\in(P,2P]$, where the coefficients of $T'$ need only satisfy the upper bounds. These estimates are stronger than the smooth input at scale $\exp(-cU)$.
5. **Later weights in integer sums.** For $j<J$, integer $0<|k|\le \exp(U)$ and arbitrary period-two complex functions $g_i$ bounded by 1 and with Lipschitz constants at most $\exp(U)$,

$$
\left|\sum_{m\in I}\mathrm e(\theta m+kY_j(m)/2)\prod_{i>j}g_i(Y_i(m))\right|
 \ll P\exp(-c\sqrt l).
$$

To see this take independent random vectors for different $m$. For a fixed $m$ start with the product of uniform probability measures on the intervals

$$
[2\lfloor F_i(m)/2\rfloor,\ 2\lfloor F_i(m)/2\rfloor+2K),\quad i<J,\qquad K=\lfloor P^{1/4}/2\rfloor.
$$

Use the joint density

$$
1+A(m)\prod_{i<J}g(Y_i(m))
$$

relative to that product. This is nonnegative, integrates to 1, and forces the first assertion. For every nonempty proper subset of the early indices the expected sign product is zero. For the full set it is $A(m)$. This gives the expected integer bounds by (1). When $v,w$ in assertion 3 are distinct with a common nonempty interval, both exceed 1 since $v/w\in(1/2,2)$. Consequently $A(vx)=A(wx)=0$ by support, so those products have zero expectation.

For assertion 4 the contribution from density 1 to the expectation of $T(m)$ is $O(\exp(U)/K)$ by integrating a single nonnegligible frequency. The other contribution is $O((4/5)^{J-1})$. Indeed for every real $t$ the absolute value of

$$
\frac1{2K}\int_0^{2K} g(y)\mathrm e(t y)\thinspace dy
$$

is at most $4/5$ for large $K$. Factor the integral into a normalized integral on one period and the mean of $\mathrm e(2t r)$ over $0\le r<K$. If $\Vert2t\Vert>K^{-1/2}$ the second factor is $O(K^{-1/2})$. Otherwise the first is at most $2/\pi+O(K^{-1/2})$ by integration at the nearest half-integer and the Lipschitz bound in $t$ on that period. Independence between distinct arguments gives the two-dilation assertion as well. The factors $\log p$ cost only $O(l)=\exp(o(J))$.

For assertion 5 the expectation from density 1 vanishes by the first nonzero harmonic. The other expectation vanishes if $j>1$. For $j=1$ it is $A(m)$ times a constant of modulus at most one times $g_J(F_J(m))$, by periodicity over the integer number of periods with even endpoints. This last function has variation $\le\exp(U)$ since $F_J$ is monotone in $(0,1)$. Thus (1) and partial summation give the required estimate for the expectation.

Here are details ensuring simultaneous choices. For either a one-argument test or a two-argument test with distinct dilations, let $X=P/v$, taking $v=1$ for tests on $m$ itself. There are $O(X)$ terms and $X\gg P^{1/3}$. In the two-argument case join two terms if they share an argument. Each term has at most two neighbors since the maps $x\mapsto vx$ and $x\mapsto wx$ are injective. By greedy three-coloring, each color is a sum of independent variables. For bounded complex summands of modulus $\le 2l$, fluctuations greater than $X P^{-1/100}$ thus have probability at most $O(\exp(-P^{1/4}))$ for all large $P$. For example, on each color and real or imaginary part separately, a centered variable $D$ has $\mathbb E\exp(tD)\le\exp(O(t^2 l^2))$ for $|t|\le 1/(4l)$ by Taylor expansion. Multiply these bounds and apply Markov's inequality with $t$ a sufficiently small constant times $P^{-1/100}/l^2$, of either sign.

It suffices to union bound over $\exp(P^{o(1)})$ tests. Intervals, subsets, dilations and integer harmonics clearly fit that count. For real phases use step $(n P^{10})^{-1}$ in the coefficient ranges and in $\theta\bmod1$. The log cardinality is $O(J\log(nP))=P^{o(1)}$ and the normalized approximation error is $O(P^{-5})$ by the bounds on the arguments. For each Lipschitz function in assertion 5 use the values at a mesh of width $\le\exp(-4\sqrt l)$ on one period, rounded to the same precision in both parts. Retaining one admissible function per occupied list of rounded values gives log cardinality $O(\sqrt l\exp(4\sqrt l))=P^{o(1)}$ per function, and uniform error $O(\exp(U-4\sqrt l))$. These errors, even after telescoping $J$ factors and paying a logarithm, fit the claimed bounds with a sufficiently small $c$. This proves existence of the arrays. The stated relative closeness follows from $F_i(m)\ge P2^{-J}$ for $i<J$.

Finally assertion 3 gives the bilinear and multiplicative bounds of §4 of [A7.30–31](2026-12-11-small-dilations.md) with $Q=P^\delta$, $Z=\exp(c\sqrt l)$. The sieve error there remains negligible since $Q^4\ll (P/Q^3)/\log P$. In particular the arrays have

$$
\sup_{|h|\le 1,\ h\ \mathrm{multiplicative}}
 \left|\sum_{m\in I}h(m)\mathrm e(\theta m) f(m)\right|\ll P/\log P.
$$

This order is attained on the full interval at $\theta=0$ by taking a completely multiplicative function equal to 0 at primes $\le P$ and to 1 at larger primes, by the prime number theorem. Thus even an improvement of the small-dilation scale to a small fixed power, together with the other estimates listed, does not imply cancellation in the full prime parity sum.
