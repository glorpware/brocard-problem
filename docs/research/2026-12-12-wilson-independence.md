# Independent Wilson signs on every sufficiently late square-root block

## 1. Statement

Write $W_j=j!(j!-(-1)^j)$ as in B3. For each fixed $c>0$, set
$H=\lfloor c\sqrt N\rfloor$. The $H+1$ rows $W_N,\ldots,W_{N+H}$
are independent in the group of positive rational numbers modulo
squares in the ranges below.

| Starts $N$ | Unconditional | Assuming ordinary integer abc |
|---|---|---|
| Every sufficiently large $N$ | $c<\sqrt{7/3}$ | $c<\sqrt{14/3}$ |
| All but $o(X)$ starts in $[X,2X)$ | $c<1/\sqrt{1-\log 2}$ | $c<\sqrt{2/(1-\log 2)}$ |

The unconditional range $c<\sqrt2$ already follows from the elementary
expansion in §2 and the prime number theorem. Section 3 increases this
range by bounding how many transitions an alleged relation can use.
Section 4 treats the conditional column separately. The arguments work
for any choice of signs in $j!(j!\pm1)$, even varying with $j$.

For each **fixed** block covered, every sign pattern has limiting
relative prime density $2^{-H-1}$. In particular the all-negative
pattern for the Wilson signs gives that density of primes certifying
every index $p-1-N-H,\ldots,p-1-N$ as a nonsolution of Brocard's
equation. The block is fixed before the prime cutoff tends to infinity.
This gives no uniform bound on the first prime and no test at a
prescribed index. It complements
[the moving prime law](2026-12-12-wilson-law.md).

## 2. A signed expansion with a common squarefree part

Let $F\ge6$ be an integer. Let $1=A_1<\cdots<A_{2m}=L$ be positive
divisors of $L$, with each successive ratio at least $32$. Let
$\sigma_i\in\{-1,1\}$. We claim

$$
 \prod_{i=1}^{2m}(FA_i)(FA_i+\sigma_i)\text{ square}
 \quad\Longrightarrow\quad F<(4L)^m .
 \tag{1}
$$

The expansion is related to the approach in D3.34–35. We give the
argument from scratch since we need both signs and the two separate
products can have a nontrivial common squarefree part.

Suppose the product is square. Then for a squarefree $S$ and positive
integers $B,C$,

$$
 \prod_i A_i=S B^2,\qquad
 \prod_i(FA_i+\sigma_i)=S C^2 .
$$

Indeed $F^{2m}$ is square, so the two displayed products have the
same valuation parities. Also $B\mid L^m$ since
$B^2\mid\prod A_i\mid L^{2m}$. Write

$$
 G(z)=\prod_i(1+\sigma_i z/A_i)^{1/2}
     =\sum_{d\ge0}g_d z^d,\qquad C=B F^m G(1/F).
$$

Use the square roots with constant term one and set
$b_d=|\binom{1/2}{d}|$. We have $4^d b_d\in\mathbb Z$ by the
Catalan identity $4^d b_d=2\binom{2d-2}{d-1}/d$ for $d\ge1$.
Hence $(4L)^d g_d$ is integral. For $0\le e\le d$ we have
$b_{d-e}\le4^e b_d$, by the ratios of successive terms. Separating
the first factor gives

$$
 \left|g_d-\binom{1/2}{d}\sigma_1^d\right|
 \le b_d\left(\prod_{i\ge2}(1-4/A_i)^{-1}-1\right)
 \le b_d\left((1-4/31)^{-1}-1\right)<b_d/2.
$$

We used $b_e\le1$ on the other factors and
$\sum_{i\ge2}4/A_i\le4/31$. Thus the first omitted term after degree
$m$ in $G(1/F)$ has magnitude greater than
$b_{m+1}F^{-m-1}/2$. The later terms together have magnitude at most
$2 b_{m+1}F^{-m-1}/(F-1)$, which is strictly smaller for $F\ge6$.

The truncated value $B F^m\sum_{d=0}^m g_d F^{-d}$ has denominator
dividing $(4L)^m/B$. Its nonzero distance to $C$ is at most
$2 B b_{m+1}/(F-1)<B/F$, since $b_{m+1}\le1/8$ for $m\ge1$.
Comparing with the lattice spacing $B/(4L)^m$ proves (1).

Now suppose some nonempty subset of the factorial rows has square
product. For large $N$ a prime in $((N+H)/2,N]$ exists by the prime
number theorem and has valuation one on every row. Thus the subset
size is $2m$ for some $m\ge1$. Use $F$ equal to the smallest selected
factorial and $FA_i$ the selected factorials in order. All successive
ratios exceed $N$, and the divisibility hypotheses hold. We get

$$
 \log N!\le\log F<m(\log4+H\log(N+H)).
 \tag{2}
$$

This rules out a relation whenever $\limsup mH/N<1$, using
$\log N!\sim N\log N$ by integral comparison. In particular
$m\le(H+1)/2$ suffices for $c<\sqrt2$. For any fixed number of
selected rows the same argument gives independence in every interval
of diameter $o(N)$ for large $N$.

## 3. Counting possible pairs of selected rows

Pair the selected indices in order. For each pair $a<b$ take the
increments $a+1,\ldots,b$. Their union $\mathcal T$ consists of
$m$ runs separated by at least one unused position, all inside
$(N,N+H]$. On prime coordinates $q\le N$ the shifted factors are
units. The factorial factors of a pair give the parities of the
increments from $a+1$ through $b$. Hence the product of the integers
in $\mathcal T$ has even valuation at every prime $q\le N$.

We may assume $c>1$ by monotonicity of independence in the block
length. Then $H^2>N+H$ eventually. A prime $q>H$ dividing an
increment can occur there only once, and in no other increment. Thus
any member of $\mathcal T$ is either $H$-smooth, meaning all its
prime factors are at most $H$, or a prime greater than $N$. The latter
case accounts for $o(H)$ positions uniformly. For fixed $z$ first
discard multiples of primes through $z$, using periodicity. The upper
proportion left is at most $\prod_{q\le z}(1-1/q)+o_z(1)$ over primes
$q$, and the product tends to zero by the harmonic series.

### 3.1. A uniform estimate for nonconsecutive smooth integers

In any interval of consecutive integers inside $(N,N+H]$ of length
$M\asymp H$, let $\mathcal R$ be a set of $H$-smooth integers
containing no consecutive pair. We claim

$$
 |\mathcal R|/M\le3/7+o(1).
 \tag{3}
$$

All estimates here are uniform when $M/H$ is bounded below by a
fixed positive constant. Use the uniform average $\mathbb E$ on
the interval. Define the two weights

$$
 T(n)=\sum_{q\le H}\frac{v_q(n)\log q}{\log H},\qquad
 U(n)=\sum_{q\le\sqrt H,\ q\mid n}\frac{\log q}{\log H}
$$

with sums over primes. We have $T\ge U$, $T=2+o(1)$ on $\mathcal R$,
and $\mathbb E T=1+o(1)$. For the last estimate, count the multiples
of each $q^a\le N+H$ with error at most one. The total normalized
rounding error is at most
$\pi(H)\log(N+H)/(M\log H)=o(1)$. Terms with $a\ge2$ in the main
sum contribute $O(1/\log H)$ since $\sum_{q}\log q/(q(q-1))$
converges. The first powers give the assertion by partial summation
of the prime number theorem.

Put $Z=U-\mathbb E U$. Then, using cyclic shifts of the interval,

$$
 \mathbb E U=\tfrac12+o(1),\qquad
 \mathbb E Z^2=\tfrac18+o(1),\qquad
 \mathbb E Z(n) Z(n+d)=o(1)
 \quad\text{for each fixed }d\ne0 .
 \tag{4}
$$

Indeed for distinct primes $q,r\le\sqrt H$, simultaneous divisibilities
at any fixed shift have frequency $1/(qr)+O(1/M)$ by the Chinese
remainder theorem, first using ordinary shifts. Their total rounding
error is $O(\pi(\sqrt H)^2/M)=o(1)$. For equal primes and zero shift
the main variance is
$\sum_{q\le\sqrt H}(\log q)^2(1/q-1/q^2)/(\log H)^2=1/8+o(1)$,
again by partial summation. At nonzero fixed shift only primes
dividing $d$ can occur on both sides, so the diagonal contribution
and the subtracted $1/q^2$ terms are $o(1)$. The cyclic correction
is negligible since $U$ is bounded uniformly.

Let $a(n)$ be the indicator of $\mathcal R$ and put $r=\mathbb E a$.
For cyclic indices form $V(n)=\sum_{d\ge0}(-1/2)^d Z(n-d)$.
Then $Z(n)=V(n)+V(n-1)/2$ and $\mathbb E V^2=1/6+o(1)$ by (4),
first truncating the absolutely convergent series and then letting
its cutoff grow. We obtain

$$
 \begin{aligned}
 \mathbb E(aZ)
 &=\mathbb E\big((a(n)+a(n+1)/2-3r/2)V(n)\big)\\
 &\le \sqrt{r(5-9r)/24}+o(1).
 \end{aligned}
$$

Here $\mathbb E a(n)a(n+1)\le1/M$ even with cyclic indexing. On
the other hand $\mathbb E((1-a)U)\le\mathbb E((1-a)T)=1-2r+o(1)$.
Thus $\mathbb E(aZ)\ge(3r-1)/2+o(1)$. Any limiting $r>1/3$
satisfies $63r^2-41r+6\le0$, whose larger root is $3/7$.
This proves (3).

Choose one increment per run of $\mathcal T$ and discard primes.
The remaining representatives satisfy (3), so
$m\le(3/7+o(1))H$. Equation (2) now gives the first entry of the
unconditional column.

### 3.2. Almost all starts

Put $r_0=1-\log 2$. For fixed $c>1$ and every $\epsilon>0$, all but
$o(X)$ integers $N\in[X,2X)$ have the following property.
In **every** subinterval $I$ of $(N,N+H]$, at most
$r_0|I|+\epsilon H$ integers are $H$-smooth.

To verify this choose $y=2(c+1)\sqrt X$ and let $f$ indicate
$y$-smooth numbers. This function is multiplicative and takes values
in $[0,1]$. Its mean on $[X,2X]$ tends to $r_0$. Each integer there
can have at most one prime divisor $q>y$, and counting multiples
gives the complementary mean
$\sum_{y<q\le2X}1/q+O(\pi(2X)/X)=\log2+o(1)$ over primes, by partial
summation. Choose a small fixed $\delta>0$ and use a grid of cells
of length $D=\lfloor\delta\sqrt X\rfloor$ starting at $N+1+jD$
with $0\le j\le 3(c+1)/\delta$. Apply Matomäki–Radziwiłł, Theorem 1,
at scale $X$, to $f$, length parameter $D-1$ and tolerance $\delta$.
For each shift all but $o(X)$ starts have cell mean at most
$r_0+\delta+o(1)$. Starts with translated endpoints outside $[X,2X]$
cost $O_{c,\delta}(\sqrt X)$, and the difference in normalization
is $O(1/D)$. There are only boundedly many cells for fixed $\delta$.
Cover $I$ by cells with at most $2D$ added positions and use $H\le y$.
Taking $\delta$ sufficiently small in terms of $\epsilon,c$ proves
the property.

Now $m\le(r_0+\epsilon+o(1))H$ outside $o(X)$ starts, by using the
entire interval in this property and discarding the primes as before.
Choose $\epsilon$ small enough that $(r_0+\epsilon)c^2<1$ in the
claimed range and apply (2).

## 4. The conditional column

In this section assume ordinary integer abc in the project formulation
Brocard.AbcBound. No explicit constant and no announcement hypothesis
are needed. The use of a median here is related to I3.7. We include
the full deduction and the improved constants.

Let $\mathcal A$ be the set of selected row indices in the alleged
relation. In any subinterval $I$ of the row range, there are at most
twice as many selected indices as there are runs of $\mathcal T$
meeting $I$ enlarged by one position on either side. Each selected
index is adjacent to or in its paired increment run. Choose one
representative in this enlarged interval from each meeting run.
These representatives are nonconsecutive. Thus for every fixed
$\epsilon>0$ and all sufficiently large $N$,

$$
 |\mathcal A\cap I|\le 2r|I|+\epsilon H
 \tag{5}
$$

simultaneously for all $I$, using $r=3/7$. Indeed apply §3.1 when
$|I|\ge\epsilon H/2$, absorb the $o(H)$ primes and endpoint terms,
and use the trivial bound for smaller $I$. For almost all starts
we can take $r=r_0$ instead by §3.2 with a smaller tolerance.

Let $j\in\mathcal A$ be its lower middle member in sorted order.
Its total distance to the chosen
indices is minimal, so comparison with the center $N+H/2$ gives

$$
 \sum_{i\in\mathcal A}|i-j|
 \le (r/2+O(\epsilon)+o(1))H^2 .
$$

Indeed integrate the number of chosen indices at distance greater
than $t$ from the center over $0\le t\le H/2$. Apply (5) to the two
outer intervals of total length $H-2t+O(1)$.

Write $f_i=i!+\sigma_i$. By abc the product $U_j$ of primes of
valuation exactly one in $f_j$ has $\log U_j\sim j\log j$. For
either sign, abc applied to the two consecutive integers $j!,f_j$
and one gives, for every fixed $\gamma>0$,

$$
 \log\operatorname{rad}(f_j)
 \ge\frac{\log j!-\log K_\gamma}{1+\gamma}
       -\sum_{q\le j}\log q
$$

over primes $q$. The last sum is $O(j)$ by the prime number theorem.
Let $\gamma$ decrease after taking limits and use
$f_j/U_j\le(f_j/\operatorname{rad}(f_j))^2$. The estimate is uniform
for $N\le j\le N+H$.

These simple primes exceed $j$. Removing those which can divide any
factorial in the block costs at most $H\log(N+H)$ in log mass.
For $i\ne j$,

$$
 \log\gcd(f_i,f_j)\le |i-j|\log(N+H)+\log2
$$

because a common divisor divides the ratio of the larger factorial
to the smaller, plus or minus one. Removing primes shared with any
other selected shifted factorial costs at most
$(r/2+O(\epsilon)+o(1))H^2\log(N+H)$ by the median estimate.
For $c<\sqrt{2/r}$ choose $\epsilon$ small enough. Positive log
mass remains, producing an odd valuation in the purported square.
This proves the conditional column.

## 5. Prime densities and sources

For an independent fixed block the product of each nonempty subset
is a nonsquare. Expand a prescribed sign word in quadratic characters
as in I3.6. Each nonconstant term has mean zero at primes by the
prime number theorem in fixed progressions, and the finitely many
primes dividing any row are negligible. This proves the claimed
density. The computation of the width and the density are separate.

* For prime counts and partial summation we use
  [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2.E3).
  For fixed-modulus character cancellation see R. C. Vaughan,
  [Math 568, Chapter 11, Corollary 18, (31), p. 375](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf#page=37).
  For any fixed nonprincipal character the von Mangoldt sum there
  is $o(x)$, giving the prime average by removing prime powers and
  partial summation.
* The only short-interval input for the almost-all entries is
  K. Matomäki and M. Radziwiłł (2016),
  *Multiplicative functions in short intervals*, Ann. of Math. 183,
  1015–1056,
  [Theorem 1, pp. 1015–1016](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p06-p.pdf),
  [DOI](https://doi.org/10.4007/annals.2016.183.3.6). Its uniformity
  in the multiplicative function, length and tolerance is used.
