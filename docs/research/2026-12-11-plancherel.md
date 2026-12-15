# The constant in the largest symmetric-group degree

OpenAI Codex (GPT-6), December 2026. A separate input to the lower bound for the mean square of mixed traces. This does not classify Brown indices. No abc or announcement assumption is involved.

## Statement and source inputs

Write $D_n$ for the largest irreducible complex degree of $S_n$. [Amol Aggarwal and Dor Elboim, *On the maximal dimension of an irreducible representation of the symmetric group*, preprint (2026), Theorem 1, p. 2](https://arxiv.org/pdf/2605.25995v1#page=2) prove

$$
\log (\sqrt{n!}/D_n)=(d+O(1/\log n))\sqrt n
$$

for an absolute $d>0$. Here we derive the limit, including an explicit integral for its value, from the Poissonized kernel theorem below. The error rate in that preprint is separate. We use the hook formula as stated in their §2.1, Eq. (2.2), also [derived in the diagram argument](2026-12-11-profile.md). We make no priority claim.

For $u\ge1$, put $a=\lfloor u\rfloor$, $b=u-a$ and

$$
J(u)=\log u-(1-b)\log a-b\log(a+1).
$$

For $0<r\le1$ let

$$
C(r)=-r\log r+2r\sum_{k=1}^\infty J(k/r),\qquad C(0)=0.
$$

The formula obtained here is

$$
\boxed{d=\pi\int_0^1 C(r)\sin(\pi r)\thinspace dr.} \tag{1}
$$

In particular $C(1-r)=C(r)$ and $C(r)\ge-r\log r$. The series is absolutely and uniformly convergent as $0\le J(u)\le 1/(8\lfloor u\rfloor^2)$ by linear interpolation with the second derivative of the logarithm.

The other source is [Alexei Borodin, Andrei Okounkov and Grigori Olshanski, *Asymptotics of Plancherel measures for symmetric groups*, J. Amer. Math. Soc. 13 (2000), 481–515, DOI 10.1090/S0894-0347-00-00337-4](https://doi.org/10.1090/S0894-0347-00-00337-4). We use [§1.2 and Theorem 2, pp. 4–5 of the arXiv version](https://arxiv.org/pdf/math/9905032v2#page=4), and [Definition 3.2 and Proposition 3.4, p. 20](https://arxiv.org/pdf/math/9905032v2#page=20), with Eq. (3.2) taken at $z=n$. For a positive integer $n$ take the probability law on partitions $\lambda$ of arbitrary size $m$

$$
\mathbb P_n(\lambda)=e^{-n}\frac{n^m}{m!}\frac{(\dim\lambda)^2}{m!}.
$$

Write $D(\lambda)=\lbrace\lambda_i-i:i\ge1\rbrace$ with zeros appended to the partition. By Theorem 2 the probability that any finite set $B$ of integers is contained in $D(\lambda)$ equals the determinant of the principal submatrix on $B$ of a real symmetric kernel $K_n$. By Proposition 3.4 the entries for any fixed integer difference $j$ satisfy

$$
K_n(i,i+j)\longrightarrow S_r(j),\qquad S_r(0)=r,\quad S_r(j)=\frac{\sin(\pi rj)}{\pi j}\quad (j\ne0), \tag{2}
$$

whenever $i/\sqrt n\to x\in(-2,2)$ and $r=\arccos(x/2)/\pi$. Only interior limits are needed. We do not apply a fixed-size correlation estimate to an event at a growing number of sites.

## 1. Stability of the largest probability in a finite determinantal law

On $M$ sites, a law of a random subset $X$ has kernel $K$ if $\Pr[B\subseteq X]=\det K_{B,B}$ for every subset $B$. Here all kernels are Hermitian. Inclusion-exclusion determines the law and shows $\det(I-K) _ {B,B}=\Pr[B\cap X=\varnothing]$. Thus $0\le K\le I$ by nonnegative principal minors. Write $a(K)$ for the greatest probability of any **exact** subset. Let $\Vert A\Vert_F^2=\sum_{i,j}|A_{ij}|^2$. We need the following stability property as $M$ tends to infinity.

**Lemma.** For a kernel $K$ and an orthogonal projection $Q$ on $M$ sites, if $\Vert K-Q\Vert_F^2=o(M)$, then

$$
\log a(K)=\log a(Q)+o(M). \tag{3}
$$

For projection $P=VV^\ast$ with $V$ having $s$ orthonormal columns, the law is on size $s$ subsets, with probabilities $|\det V_{B,:}|^2$. Indeed Cauchy–Binet gives their generating polynomial as $\det(V^\ast ZV)$ for diagonal variables $Z$. Setting $Z=I+T$ gives $\det(I+TP)$, whose squarefree monomial coefficients are the indicated inclusion probabilities. More generally take independent Bernoulli choices of the eigenvectors of $K$, using their eigenvalues as probabilities, then use the projection onto the chosen span. This produces the law of $K$ since each principal determinant is multilinear in the eigenvalues by Cauchy–Binet.

If $P\le R$ are projections of ranks $s,s+t$, expanding a largest minor for $R$ along the $t$ added orthonormal columns and using Cauchy–Schwarz gives

$$
a(R)\le \binom{s+t}{t}a(P).
$$

The sum of squares of all minors of the $t$ added columns is one. Complementation gives $a(P)\le\binom{M-s}{t}a(R)$ as well. In particular changing a nested span by $o(M)$ dimensions changes the logarithm by $o(M)$.

First prove (3) for two projections $P,Q$. Their rank difference is bounded by $\Vert P-Q\Vert_F^2$, by expanding the square and using $\operatorname{tr}(PQ)\le\min(\operatorname{rank}P,\operatorname{rank}Q)$. By the nested-span comparison and triangle inequality we may adjust the smaller to the larger rank. At common rank $s$ there is a unitary $U$ carrying $P$ to $Q$ with $\Vert U-I\Vert_F^2\le2\Vert P-Q\Vert_F^2$. To see this take singular vector bases of their two ranges with mutual inner products $\delta_{ij}\cos\theta_i$, $0\le\theta_i\le\pi/2$. Rotate the respective mutually orthogonal two-planes and act identically elsewhere. This costs $4\sum_i(1-\cos\theta_i)$ in squared distance to identity, while $\Vert P-Q\Vert_F^2=2\sum_i\sin^2\theta_i$.

For each $s$-set $A$, $|\det U_{A,B}|^2$ as $B$ ranges over the $s$-sets is a probability law by the projection formula. The random variable $Y=|B\setminus A|$ under this law has expectation $\sum_{i\in A,j\notin A}|U_{ij}|^2\le\Vert U-I\Vert_F^2=o(M)$ uniformly in $A$. Its generating function is $\det(I+(z-1)P' _ {A^c,A^c})$ for the projection $P'=U^\ast\mathbf 1_AU$, where $\mathbf 1_A$ is diagonal. Thus $\mathbb E e^{vY}\le\exp((e^v-1)\mathbb E Y)$ by the eigenvalues of the compressed projection. For fixed $v>0$, Cauchy–Schwarz gives

$$
\left(\sum_B |\det U_{A,B}|\right)^2\le\mathbb E e^{vY}\sum_B e^{-v|B\setminus A|}\le \exp(o(M))(1+e^{-v/2})^M.
$$

The last step counts the symmetric difference, twice $|B\setminus A|$. Let $M$ tend to infinity and then $v$ to infinity. Every such row sum is at most $\exp(o(M))$, uniformly. Applying Cauchy–Binet to $UV$ gives $\sqrt{a(Q)}\le\exp(o(M))\sqrt{a(P)}$, and $U^\ast$ gives the reverse comparison.

For general $K$ take $P$ by rounding each eigenvalue to the nearer of 0 and 1. In an eigenbasis of $K$, the quantity $\Vert K-Q\Vert_F^2$ is the sum of $(1-Q_{ii})\lambda_i^2+Q_{ii}(1-\lambda_i)^2$, so $\Vert K-P\Vert_F^2=o(M)$. Thus (3) holds for $P,Q$. In the Bernoulli mixture, the number $Y$ of eigenvector choices differing from $P$ has expectation at most $\sqrt M\Vert K-P\Vert_F=o(M)$. The probability of taking $P$ is at least $\exp(-2\mathbb EY)$ since each change probability is at most $1/2$. Hence $a(K)\ge e^{-o(M)}a(P)$. For any fixed $0<\delta<1/2$, each choice with $Y\le\delta M$ has greatest probability at most $a(P)\exp(2M H(\delta))$ by comparing both projections with their common eigenvector span, where $H(u)=-u\log u-(1-u)\log(1-u)$ and $\binom{M}{j}\le e^{M H(j/M)}$. The other choices have total probability at most $\exp(-v\delta M+(e^v-1)\mathbb EY)$, negligible relative to $a(P)\ge2^{-M}$ for fixed sufficiently large $v$. Let $\delta\downarrow0$ after taking limits to finish (3).

## 2. A finite Fourier projection

On $L$ consecutive sites, take the rank $s$ projection $Q_{L,s}$ onto consecutive orthonormal Fourier columns, multiplied at site $i$ by a common phase to center the frequencies at zero. Its entry at difference $j$ is $\sin(\pi sj/L)/(L\sin(\pi j/L))$ off the diagonal and $s/L$ on it. We claim, uniformly over $0\le s\le L$,

$$
-\frac1L\log a(Q_{L,s})= C(s/L)+o(1). \tag{4}
$$

At $s=0$ this is immediate. Otherwise on sites $0\le x_0<\cdots<x_{s-1}<L$, extend by $x_{i+s}=x_i+L$. The log probability from the Fourier Vandermonde determinant is

$$
-s\log L+\sum_{k=1}^{s-1}\sum_{i=0}^{s-1}f_L(x_{i+k}-x_i),\qquad f_L(t)=\log(2\sin(\pi t/L)).
$$

By concavity the sum for each $k$ is maximal when the integer gaps are floors and ceilings of their mean $kL/s$. All these choices occur simultaneously for $x_i=\lfloor iL/s\rfloor$. With $J_L(u)$ equal to $f_L(u)$ minus its linear interpolant on the integers, and $J_L=0$ at the integers themselves, this gives

$$
-\log a(Q_{L,s})=-s\log(s/L)+s\sum_{k=1}^{s-1}J_L(kL/s),
$$

using $\prod_{k=1}^{s-1}2\sin(\pi k/s)=s$ from the roots of unity. For $1\le k\le s/2$, the interpolation error is $O(k^{-2})$ uniformly, since the endpoints of the interpolating interval are at distance at least $k$ from $0,L$ and $|f_L''(t)|\le \pi^2/(4\min(t,L-t)^2)$. The opposite end is symmetric. When $s/L\to r>0$, for each fixed $k$ the error tends to $J(k/r)$ since $f_L(t)-\log(2\pi/L)\to\log t$ on compact positive intervals. The tails are uniformly summable, with any central unpaired term tending to zero. If $s/L\to0$ the displayed sum times $s/L$ tends to zero as well. This proves (4) by compactness, including the endpoints. Complementary Fourier projections also have consecutive frequencies modulo $L$, and changing their starting frequency only changes site phases. Thus $C(r)=C(1-r)$.

## 3. Approximation on an interval of order $\sqrt n$

Take $R=\lceil 10\sqrt n\rceil$, $I=\lbrace-R,\ldots,R-1\rbrace$, $M=2R$, and write $K$ for the compression of $K_n$ to $I$. Let $r(x)$ be the function in (2), extended by 1 for $x\le-2$ and 0 for $x\ge2$. Split $I$ into consecutive blocks of length $L=\lfloor n^{1/4}\rfloor$, plus any remainder. Put on each full block the Fourier projection from §2 with $s$ nearest $Lr(x)$ at the scaled midpoint $x$ of the block (site index divided by $\sqrt n$). Use zero on the remainder. Let $Q$ be this direct sum.

We show $\Vert K-Q\Vert_F^2=o(M)$. On any compact subinterval of $(-2,2)$, (2) is uniform for each fixed difference by a subsequence argument. The same local limit holds for $Q$ at all sites except $O_j(M/L+L)=o(M)$ crossing a block boundary or in the remainder. For each interior site $i$, the squared row norm of $K$ is at most $K_{ii}$ since $0\le K\le I_M$, and that of $Q$ is $Q_{ii}$. As $\sum_{j\in\mathbb Z}S_r(j)^2=r$ by Fourier Parseval for the indicator of an interval of length $r$ in the unit circle, fixed differences capture all but $O(1/B)$ of the limiting row norm squared for $|j|\le B$, uniformly in $r$. Indeed the omitted squared terms sum to $O(1/B)$. Comparing first within $B$, then bounding the tails of both rows by this estimate, gives mean squared row difference $o(1)$ on compact subintervals. Parseval here also follows from finite Fourier orthogonality using the explicit rows in §2 and the same $O(1/B)$ bound for the omitted cyclic differences.

For the exterior we need only the total expected size. From $D(\lambda)$, relative to $\lbrace-1,-2,\ldots\rbrace$, the sum of occupied nonnegative positions and of the absolute values of unoccupied negative positions equals $|\lambda|$ (subtract the sums of $\lambda_i-i$ and $-i$ through any index beyond the number of rows). Its expectation is $n$. On the interior $|i|\le(2-\eta)\sqrt n$ the normalized contribution tends by (2) to $2\int_0^{2-\eta} x r(x)\thinspace dx$, which tends to one as $\eta\downarrow0$ by integration by parts. Hence the expected number of deviations from the reference set at $|i|\ge2\sqrt n$ is $o(\sqrt n)$ since each costs at least $2\sqrt n$. This controls the total squared row distance from the reference projection there, using $K^2\le K$ and $(I_M-K)^2\le I_M-K$. The projection $Q$ agrees there except for $O(L)$ sites. The remaining edge strips have $O(\eta M+1)$ sites and bounded squared row distances, so letting $\eta\downarrow0$ proves the approximation.

The block law is a product since inclusion probabilities factor. Combining (3), (4) and Riemann sums gives

$$
\frac{-\log a(K)}{\sqrt n}\longrightarrow\int_{-2}^2 C(r(x))\thinspace dx. \tag{5}
$$

## 4. Recovering the full law

If both first row and first column lengths are at most $R$, the interval restriction determines the whole partition since $D(\lambda)$ outside $I$ then agrees with the reference set. The mass excluded by this condition is negligible. Indeed for any partition of $m$ with first row length $b$, removing it gives a partition $\nu$ with $\dim\lambda\le\binom{m}{b}\dim\nu$, by the hook formula (the first row contributes a hook product at least $b!$). Sum the squared inequality over $\nu$, using $\sum_{|\nu|=m-b}(\dim\nu)^2=(m-b)!$. Averaging over the Poisson size gives a bound $n^b/(b!)^2$ for the first-row probability at $b$. Transposition gives the same column bound. Thus the excluded mass is at most

$$
2\sum_{b>R}\frac{n^b}{(b!)^2}\le 2\sum_{b>R}(e/10)^{2b}=o(2^{-M}),
$$

since $b!\ge(b/e)^b$. This is negligible relative to $a(K)\ge 2^{-M}$. Therefore the greatest probability of a full partition lies between $a(K)-o(2^{-M})$ and $a(K)$.

## 5. Passing to each fixed size

### Statement and inputs

Let $D_j$ be the greatest irreducible complex degree of the symmetric group
$S_j$, with $D_0=1$, and $P_j=D_j^2/j!$. Write

$$
A_n=\max_\lambda\mathbb P_n(\lambda),\qquad
\mathbb P_n(\lambda)=e^{-n}n^{|\lambda|}
   \left(\frac{\dim\lambda}{|\lambda|!}\right)^2,\qquad
p_n(j)=e^{-n}n^j/j!
$$

for positive integers $n$, allowing all partition sizes in the maximum. Set

$$
d_\ast=\pi\int_0^1 C(r)\sin(\pi r)\thinspace dr ,
\qquad
C(r)=-r\log r+2r\sum_{k\ge1}J(k/r),\quad C(0)=0,
$$

where $J$ is the logarithm minus its linear interpolant on positive integers.
Then

$$
\log(\sqrt{n!}/D_n)=(d_\ast+o(1))\sqrt n. \tag{6}
$$

Indeed (5) and the tail estimate give
$\log A_n=-(2d_\ast+o(1))\sqrt n$ by $x=2\cos(\pi r)$.
Put $R=\lceil10\sqrt n\rceil$, $M=2R$. The probability that the first
row or column exceeds $R$ is $o(2^{-M})$ and $A_n\ge 2^{-M}(1-o(1))$.
In particular, for all large $n$, every maximizer fits the $R$ by $R$ square.

The kernel input is the one in (2), from Alexei Borodin, Andrei Okounkov and
Grigori Olshanski, *Asymptotics of Plancherel measures for symmetric groups*,
J. Amer. Math. Soc. 13 (2000), 481–515, [§1.2 and Theorem 2](https://arxiv.org/pdf/math/9905032v2#page=5)
and [Definition 3.2 and Proposition 3.4](https://arxiv.org/pdf/math/9905032v2#page=20).
On the sites $0,\ldots,M-1$, consider the random set of $\lambda_i-i+R$
that lie in this interval, using appended zeros. For a set $U$ of sites the
probabilities of complete occupancy and complete vacancy on $U$ are
$\det K_{U,U}$ and $\det (I-K) _ {U,U}$, respectively, with $0\le K\le I$.
For any fixed integer $j$, uniformly on $|i-R|\le\sqrt n$,

$$
K_{i,i+j}=S_{\rho_i}(j)+o(1),\qquad
\rho_i=\pi^{-1}\arccos((i-R)/(2\sqrt n)),\qquad
S_\rho(j)=
\begin{cases}
\rho&j=0,\\
\sin(\pi\rho j)/(\pi j)&j\ne0 .
\end{cases}
$$

This uniformity follows from the sequential limit by compactness, as in §3.

### How close the maximizing size is

We have $A_n=\max_{j\ge0}p_n(j)P_j$ with the maximum attained since
$p_n(j)\to0$ for fixed $n$ as $j\to\infty$ and $0<P_j\le1$.
At $j=n$, $\log p_n(n)=-O(\log n)$ by integral bounds for $\log n!$.
Consequently

$$
\log P_j\le \log A_j-\log p_j(j)=-2d_\ast\sqrt j+o(\sqrt j)
\qquad(j\to\infty). \tag{7}
$$

Let $\lambda$ be any maximizing partition for $A_n$ and $m=|\lambda|$.
The bound $p_n(m)\le\exp(-nI(m/n))$ follows from $m!\ge(m/e)^m$,
with $I(t)=t\log t-t+1$ and $I(0)=1$. Thus $m/n\to1$ since $I$ has
its unique minimum zero at 1, tends to infinity at infinity, and
$p_n(m)\ge A_n=\exp(-O(\sqrt n))$.
Now (7) at $j=m$ shows

$$
0\le nI(m/n)\le-\log p_n(m)=\log P_m-\log A_n
  \le 2d_\ast(\sqrt n-\sqrt m)+o(\sqrt n)=o(\sqrt n).
$$

Since $I''(t)=1/t$ near 1, it follows that

$$
h=|n-m|=o(n^{3/4})=o(M^{3/2}). \tag{8}
$$

### There are many adjacent particles and vacancies

Write $X=\lbrace\lambda_i-i+R:1\le i\le R\rbrace$ for the maximizing configuration.
It contains exactly $R$ sites in $[0,M)$ since $\lambda$ fits the square.
Call the sites of $X$ occupied and the rest vacant. In the interval
$|i-R|\le\sqrt n$ there are at least $cM$ adjacent pairs of each
orientation, occupied then vacant and vacant then occupied, for some
absolute $c>0$ and all sufficiently large $n$.

To prove this, assume along a subsequence that there are $o(M)$ changes
of occupancy in that interval. Choose a status occurring at least half
the time. Its set $U$ has at least a constant times $M$ sites and is a
union of $o(M)$ intervals.
Take $L=K_{U,U}$ if this status is occupied, and $L=(I-K) _ {U,U}$ otherwise.
Then $A_n\le \det L$, since the chosen maximizing partition realizes
the required status on $U$. We have $0\le L\le I$ and $L_{ii}\le3/4$
for all large $n$ since $1/3\le\rho_i\le2/3$.

We claim $\operatorname{tr}(L-L^2)=o(M)$. For any fixed integer $B\ge1$,
discard sites within $B$ of the endpoints of the component intervals.
There are $o(M)$ discarded sites for fixed $B$. Each contributes at most 1.
For every remaining site $i$ we have

$$
0\le (L-L^2) _ {ii}\le L_{ii}-\sum_{|j|\le B}|L_{i,i+j}|^2
  \le O(1/B)+o(1).
$$

Indeed $S_\rho(j)$ and $\mathbf1_{\lbrace j=0\rbrace}-S_\rho(j)$ are Fourier
coefficients of an interval of length $\rho$ on the unit circle and its
complement. Their squared sums are their values at zero by Parseval, and
the omitted sums are $O(1/B)$ uniformly by the displayed formula for
$S_\rho$. First let $n\to\infty$ and then $B\to\infty$, proving the claim.

The trace bound $\operatorname{tr}L\le3|U|/4$ shows that at least $|U|/7$
eigenvalues are at most $7/8$. Their sum is bounded by
$8\operatorname{tr}(L-L^2)=o(M)$. By arithmetic and geometric means
their product is at most $o(1)^{|U|/7}$, with the remaining eigenvalues
at most 1. This contradicts $A_n=\exp(-O(M))$. Hence the number of
changes is bounded below by a positive constant times $M$. The two
orientations alternate, proving the assertion after decreasing $c$.

### The cost of moving particles

Every $R$-element subset $Y$ of $[0,M)\cap\mathbb Z$ gives a partition
$\lambda(Y)$ fitting the square by writing its entries $y_1>\cdots>y_R$
and setting $\lambda(Y) _ i=y_i+i-R$. This partition has size
$\sum_{y\in Y}y-\binom R2$. The hook formula in Vandermonde form gives

$$
\frac{\dim\lambda(Y)}{|\lambda(Y)|!}
=\frac{\prod_{i<j}(y_i-y_j)}{\prod_{i=1}^R y_i!}.
$$

See Amol Aggarwal and Dor Elboim, *On the maximal dimension of an
irreducible representation of the symmetric group*, preprint (2026),
[§1, p. 2, formula following Theorem 1](https://arxiv.org/pdf/2605.25995v1#page=2).
Padding with a zero row increments every existing $y_i$ by one and adds
a final zero. Both numerator and denominator acquire the same factor
$\prod_i(y_i+1)$.

For integer $d\ne0$ put $H(d)=\log(|d|/M)$ and set $H(0)=0$.
Put $w(i)=i\log n-2\log(i!)$. Up to a constant depending only on $n,R$,
the log probability of $\lambda(Y)$ is

$$
F(Y)=\sum_{i\in Y}w(i)+\sum_{i,j\in Y} H(i-j).
$$

At the maximizing set $X$ define $V(i)=w(i)+2\sum_{j\in X}H(i-j)$.
For an occupied site $a$ and a vacant site $b$, maximality gives

$$
0\ge F((X\setminus\lbrace a\rbrace)\cup\lbrace b\rbrace)-F(X)
 = V(b)-V(a)-2H(a-b).
$$

In particular every occupied $V(a)$ is at least every vacant $V(b)$,
since $H(a-b)<0$. Choose a common threshold between these two ranges.

For adjacent sites $|V(i+1)-V(i)|=O(\log M)$ uniformly. The change in
$w$ is $\log n-2\log(i+1)$. For the other sum use
$\sum_{d=-M+1}^{M-2}|H(d+1)-H(d)|\le4\log M$ by telescoping on either
side of zero and including the two jumps next to zero. Therefore every
site next to one of the opposite status lies within $O(\log M)$ of that
common threshold in potential.

For sets of removed particles $A\subseteq X$ and new particles
$B\subseteq([0,M)\cap\mathbb Z)\setminus X$ of equal cardinality $k$, all next to sites
of the opposite status in the original configuration, set
$X'=(X\setminus A)\cup B$. Expanding the quadratic expression for $F$ gives

$$
F(X')-F(X)\ge -O(k\log M)
  -\sum_{U\in\lbrace A,B\rbrace}\ \sum_{\substack{i,j\in U\cr i\ne j}}
      \log\frac{M}{|i-j|}. \tag{9}
$$

The linear contribution is $\sum_B V-\sum_A V$, with the threshold
canceling. The interaction between the two different sets is
$-2\sum_{a\in A,b\in B}H(a-b)\ge0$.

### Exact adjustment of the size

If $m=n$ no changes are needed. Otherwise let $s=\operatorname{sgn}(n-m)$.
Let $T$ consist of occupied sites $t$ in the central interval with $t+s$
vacant in the same interval. We proved $|T|\ge cM$. Choose pairs $t,t'\in T$
with $s(t'-t)\ge0$. Each pair removes the particle at $t$ and inserts one
at $t'+s$, changing size by $s(|t'-t|+1)$. We allow $t=t'$ within a
pair. No site of $T$ is used in two pairs. All removals and insertions
are relative to the original $X$, so the sources are distinct, the
targets are distinct, and the two sets are disjoint.

Start with a remaining unsigned change $r=h$, subtracting the length
$|t'-t|+1$ at each step. Put $q=1+\lceil2h/(cM)\rceil=o(\sqrt M)$
by (8). While $r\ge M$, exclude from $T$ all sites within distance
$cM/(32q)$ of either endpoint $t,t'$ of each pair already chosen.
Through $q$ such steps this removes at most $2q(2cM/(32q)+1)<cM/2$
sites for large $n$. Choose the extremes of the remaining set in the
required order. The length is at least $cM/2$ and at most $M$, so this
stage uses at most $q$ pairs. Among these pairs the sources have mutual
distances at least $cM/(32q)$, as do the targets.

When $0<r<M$, exclude only the already used sites of $T$. Divide
$[0,M)\cap\mathbb Z$ into at most $\lceil M/r\rceil\le2M/r$ consecutive
intervals of at most $r$ sites apiece. While $cM/2$ unused sites remain,
one interval contains at least $cr/4$ of them. Its extremes in the required
order give a length in $[cr/4,r]$, including length 1 when there is just
one usable site in it. Thus the remaining change decreases geometrically
until it is zero, in $O(\log M)$ steps. The availability assumption
persists since even $2q+O(\log M)$ used sites are $o(M)$.

For each of the two sets in (9), sort the sites from the first stage.
Sites separated by $j$ positions in that order are at distance at least
$jcM/(32q)$. Their total ordered-pair contribution for that stage is at most

$$
2q\sum_{j=1}^q \log\frac{32q}{cj}=O(q^2)=o(M),
$$

using $q!\ge(q/e)^q$. Pairs including any site from the second stage
contribute $O((q+\log M)\log^2 M)=o(M)$ even at unit distance.
The first term in (9) is $o(M)$ as well. Hence $|\lambda(X')|=n$ and

$$
\log P_n\ge \log\mathbb P_n(\lambda(X'))
   \ge \log A_n-o(M)=-2d_\ast\sqrt n+o(\sqrt n).
$$

The first inequality uses $p_n(n)\le1$. Together with (7) this proves (6).

### Optional explicit bounds

The formula yields $2/3<d_\ast<3/4$. In fact Parseval at $\rho=1/2$ gives
$1/2=1/4+(2/\pi^2)\sum_{j\ge1,\ j\ {\rm odd}}j^{-2}$, so
$\sum_{j\ge1}j^{-2}=\pi^2/6$. On $0<r\le1/2$, $\lfloor k/r\rfloor\ge2k$,
hence

$$
0\le C(r)+r\log r\le2r\sum_{k\ge1}\frac{1}{32k^2}=\frac{\pi^2r}{96}.
$$

Using $C(r)=C(1-r)$ and integrating by parts gives

$$
d_0\le d_\ast\le d_0+\pi/48,\quad
d_0=-2\pi\int_0^{1/2}r\log r\sin(\pi r)\thinspace dr
 =\frac2\pi\left(\log2-1+\int_0^{\pi/2}\frac{\sin t}{t}\thinspace dt\right).
$$

The sine series bounds the final integral between
$\pi/2-\pi^3/144$ and $\pi/2-\pi^3/144+\pi^5/19200$.
Use $31/10<\pi<22/7$, from the inscribed regular dodecagon
$\pi>3(\sqrt6-\sqrt2)$ and
$\int_0^1 x^4(1-x)^4/(1+x^2)\thinspace dx=22/7-\pi>0$.
For $\log 2=2\sum_{j\ge0}3^{-(2j+1)}/(2j+1)$ the first three terms
give the lower bound $\ell=2(1/3+1/81+1/1215)$, and bounding all
denominators $2j+1$ for $j\ge2$ by 5 from below gives the upper bound
$u=1123/1620$. Put $p=22/7$. Since $t/6-t^3/144$ decreases for $t\ge3$,

$$
\frac{\pi}{2}(d_0-2/3)\ge \ell-1+p/6-p^3/144
=\frac{1027}{833490}>0.
$$

Also

$$
d_0+\pi/48\le 1-\frac{2(1-u)}{p}
-\frac{(31/10)^2}{72}+\frac{p^4}{9600}+\frac{p}{48}
=\frac34-\frac{5242091}{1711432800}<\frac34.
$$

For the mixed-trace application the fixed-size upper bound (7) already
supplies the exponent $d_\ast$ in the energy lower bound. Independently,
the same sum of reciprocal squares sharpens the elementary upper
estimate for the number of partitions to
$\log p(n)\le un+\pi^2/(6u)$ for $u>0$ by the generating-function
argument in the energy proof. Taking $u=\pi/\sqrt{6n}$ gives the upper
exponent $(\pi\sqrt{2/3}+o(1))\sqrt n$ on the energy. Neither estimate
requires the existence of further Brown indices or excludes them.
