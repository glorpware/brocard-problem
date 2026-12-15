# Isolating factorial rows by jumps at two primes

**PRO-13.** Let $W_j=j!(j!+\sigma_j)$ for arbitrary fixed choices
$\sigma_j\in\lbrace1,-1\rbrace$. For the families of §2 and the first assertion
of §3, the matrix of prime valuations has an integer left inverse.
Hence those rows are independent modulo **every** $h$-th power, $h\ge2$.
The last result of §3 concerns squareclasses.
The prime counts at the end use the square case only.

## 1. A prime pair that reads a single endpoint

Write

$$
\alpha_0=19/99,\qquad \beta_0=80/99,\qquad \gamma_0=61/99 .
$$

Fix $0<\epsilon<1/10$ and a sufficiently large integer $X$.
Consider a set of positive indices with largest member $X$, all indices
at least $X^{\beta_0+\epsilon}$, at most $X^{\alpha_0-\epsilon}$
members, and all other members below $X-X^{\gamma_0+\epsilon}$.
There are primes $p_-<p_+$ below every index such that

$$
v_{p_-}(W_j)-v_{p_+}(W_j)=\mathbf1_{j=X}
$$

on the entire set. In fact there are $\gg_\epsilon X^{\alpha_0-\epsilon/2}/\log X$ choices of disjoint prime pairs.

This varies the small fixed multiplier in the rank argument of
[the moment proof, §2.3](2026-12-12-wilson-moments.md).
Let $\alpha=\alpha_0-\epsilon/2$, $Y=X^\alpha$ and take as multipliers
the primes $k\in[Y,2Y]$. Put $t=X/k$. Choose primes on either side of
$t$ within $3t^{21/40}$ of it. Indeed apply Baker–Harman–Pintz to
$t-1$ and $t+2t^{21/40}$. These primes exceed $\sqrt X$ for large
$X$ and are less than $X^{\beta_0+\epsilon}$, since
$1/2<1-\alpha<\beta_0+\epsilon$.

Both shifted factors are units at the two primes for every row, in
the sense that either choice of sign gives a unit. Thus each valuation
is exactly $\lfloor j/p_\pm\rfloor$. For $j=X$ the two values differ
by exactly one, since $k t^{21/40}=o(t)$ and the primes strictly
straddle $X/k$.

A smaller $j$ can have differing floors only if $a p_-\le j<a p_+$
for some $1\le a\le k$. This implies

$$
\left|\frac jX-\frac ak\right|\ll
 X^{-\frac{19}{40}(1-\alpha)}
      =o(Y^{-2}) .
$$

Indeed $(19/40)(1-\alpha_0)=2\alpha_0$. The case $a=k$ is excluded
by the gap below $X$, because $1-2\alpha_0=\gamma_0$.
All the remaining fractions are reduced and those with different
prime denominators are separated by at least $1/(4Y^2)$. Consequently
one smaller row can invalidate at most one multiplier. The prime
number theorem gives $\gg Y/\log Y$ multipliers and the number of
rows is $o(Y/\log Y)$, proving the claim. The prime intervals
themselves are disjoint, since distinct centers are at least
$X/(4Y^2)$ apart while $t^{21/40}\ll X^{(21/40)(1-\alpha)}= o(X/Y^2)$.

## 2. Sparse families longer than a linear interval

Let $U$ tend to infinity. Take any subset of the integers in
$[U^{\beta_0+\epsilon},U]$ with minimum spacing at least
$U^{\beta_0+\epsilon}$. For each initial segment with maximum $X$,
the cardinality is at most $1+X/U^{\beta_0+\epsilon} \le1+X^{\alpha_0-\epsilon}$. Apply §1 with $\epsilon/2$.
The smallest member and the last gap, if present, satisfy its hypotheses.
In increasing order of the indices, the differences of valuations give
a triangular integer matrix with diagonal one. Its inverse is integral.
Thus the matrix of valuations itself has an integer left inverse.
Any product $\prod_j W_j^{m_j}$ with integer exponents that is an
$h$-th power of a rational number has every $m_j$ divisible by $h$.

Here the matrix has one column per index and one row per prime.
Only finitely many rows are needed for the left inverse.
For instance, take any collection of sixth powers in
$[N,N^{1+\lambda}]$ for fixed $0<\lambda<1/32$. The gaps are at least
$6N^{5/6}$ and $(1+\lambda)(\beta_0+\epsilon)<5/6$ for a sufficiently
small fixed $\epsilon>0$. Thus the result applies with $U=N^{1+\lambda}$.

## 3. Shorter intervals and all growing spacings

For fixed $1<b<2$ consider any indices in $[N,bN]$ with minimum
spacing at least $4N^{21/40}$. For all sufficiently large $N$ these also give an integer left inverse.
Indeed choose a prime $q$ strictly between $bN/2$ and $N$, which exists
by the prime number theorem for large $N$. Its valuation is one in
every column. For a prefix with at least two members and last index
$X$, take a prime $p$ in
$[X/2-(X/2)^{21/40},X/2]$. It is above half the preceding index and
hence above $N/2$. Its defining lower bound also exceeds $X/3$ for
large $N$. Its valuation is two in column $X$ and one in each
earlier column. Subtract the row of $q$ and use triangularity as before,
starting from the row of $q$ itself.

Together with the [averaging argument](2026-12-12-wilson-spacing.md),
this gives the following squareclass statement. Let $s=s(N)$ tend to
infinity through integers with $s\le N$. Fix $0<c<\sqrt3$. Take any
subset of indices in $[N,N+\lfloor c\sqrt{sN}\rfloor]$ of minimum
spacing $s$ or more. For all sufficiently large $N$ their signed
rows $W_j$ are independent modulo rational squares. For $s\le N^{3/4}$
apply the averaging result along this subsequence. For
$N^{3/4}<s<N^{9/10}$ the interval has length $o(N)$ and the preceding
argument applies with $b=3/2$. Finally when $s\ge N^{9/10}$ take
$U=3N$ and $\epsilon=3/100$ in §2. Both the least index and the spacing
exceed $U^{\beta_0+\epsilon}$. Only the last two arguments here give
all powers.

The squareclass conclusions give the usual independence for quadratic
characters at a varying prime by the fixed-family argument in
[the independence note](2026-12-12-wilson-independence.md). First fix
an admissible finite family. Then let the testing prime tend to
infinity. No rate uniform in the family, and no estimate for a single
prescribed prime, follows.

## Sources

* R. C. Baker, G. Harman and J. Pintz (2001),
  [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532),
  Proc. London Math. Soc. 83, 532–562, Theorem 1, p. 532.
* NIST [DLMF §27.2(i)](https://dlmf.nist.gov/27.2#E3), (27.2.3),
  for the prime number theorem.
