# Aggregate heights and counts of very large starts

**PRO-12. Unconditional. Independently reviewed by an AI referee.** For even $k\ge6$ let

$$
\mathcal S_k=\lbrace a\in\mathbb Z_{>0}:F(a)=1+\prod_{i=0}^{k-1}(a+i)
             \text{ is a square}\rbrace.
$$

As $k$ tends to infinity through even integers,

$$
\begin{aligned}
 |\mathcal S_k|&\le (9/8+o(1))k,\\
 \sum_{a\in\mathcal S_k}\log a
 &\le\left(\frac{5+3\sqrt3}{4}+o(1)\right)k\log k.
 \end{aligned}
\tag{1}
$$

In the superpolynomial range the constant in the height bound decreases.
For **any** function $b(k)\to\infty$,

$$
\sum_{\substack{a\in\mathcal S_k\cr a\ge k^{b(k)}}}\log a
 \le (1/4+o(1))k\log k .                                    \tag{2}
$$

Thus the number of these very large starts is at most
$(1/4+o(1))k/b(k)=o(k)$. More generally, if $\mathcal T_k$ consists
of **any** $j=j(k)=o(k)$ successful starts, then

$$
\prod_{a\in\mathcal T_k}a\le k^{(1/4+o(1))k}.
$$

Indeed, take $b(k)=\sqrt{k/(j+1)}$ in (2). The $j$ starts contribute
at most $jb(k)\log k=o(k\log k)$ below the cutoff. In particular,
if $j\ge1$ and the $j$-th largest start exists, it is at most
$k^{(1/4+o(1))k/j}$.

This leaves the possibility of linearly many
starts of polynomial size. The [local count](2026-12-12-linear-count.md#1-short-intervals-of-starts-have-a-large-common-product)
already gives $o(k)$ below $k^2/(\log k)^3$.

The proof bounds the product of integer roots of auxiliary polynomials.
It also counts how many different approximations can have those roots.
Reflection puts the starts into a square argument, which halves the
degree of the input polynomial up to rounding. At odd primes, imposing
integer values only on square arguments also reduces the cost of the
congruences. We vary the truncation length separately from the degree.
Sections 1–3 alone give constant $1/2$ in (2) and the weaker constants $5/4$ and
$(3+\sqrt6)/2$ in (1). Sections 4–5 use many vectors to improve both. Section 6 controls the
degree of the auxiliary polynomial to improve (2).

## 1. Centering and the integer-valued lattice

Put $m=k/2$, $e=m\bmod 2$, $n=(m+e)/2$, $u=2a+k-1$ and $S=u^2$. Then

$$
\mathcal F(S)=S^e\left(\prod_{i=1}^m(S-(2i-1)^2)+4^m\right)
              =4^m u^{2e} F(a).
$$

A successful start gives an integer square at $S$. Also $\mathcal F$
is monic of degree $2n$ and cannot be a rational-function square.
Substituting $S=(2a+k-1)^2$ would make $F$ a rational-function square,
excluded by the factorization at zero in the
[single-tail proof, §2](2026-12-12-integer-valued.md#2-one-short-vector-for-the-entire-tail).

With $R=4k^2$, write the positive square root at infinity as

$$
Y(S)=S^n\sum_{j\ge0}c_jS^{-j},\qquad c_0=1.
$$

For $|z|\le1/R$ the product $\prod_i(1-(2i-1)^2z)$ has modulus
at least $(3/4)^m$, larger than $|4^m z^m|$. The normalized analytic
square root of their sum has modulus at most $2^m$ on this disk.
Thus $|c_j|\le 2^m R^j$ by Cauchy's estimate, and $4^jc_j$ is integral
by the binomial expansion as in the
[single-tail proof, §1](2026-12-12-integer-valued.md#1-laurent-series-and-a-lattice-of-multipliers).

Take $d\ge1$, $N=d+1$, $C=4^{n+d}$, $L=C2^mR^n$. For a rational
polynomial $q(S)=\sum_{i=0}^d q_i S^i$ put

$$
M=Cq,\qquad V(q)=[CqY] _ {\ge0},\qquad
 L_j(q)=[S^{-j}]CqY=C\sum_i q_i c_{n+i+j}\quad(j\ge1).
$$

Here $[\ ] _ {\ge0}$ means the polynomial part. For integral $q$, $V(q)$
has integer coefficients.

Fix $0\le\lambda\le1$. For odd primes $p\le\lambda N$ take
$s_p=\lfloor\lambda N/p\rfloor$, $h_p=(p+1)/2$ and $D=\prod p^{s_p}$.
Use the lattice of $q=g/D$ for integral $g$ of degree at most $d$
such that both $g$ and $V(g)$ vanish modulo $D$ at every integer square.
Thus $M$ and $V(q)$ are integer-valued on those arguments.
The case $\lambda=0$ gives $D=1$.

The index of $\mathbb Z^N$ in this lattice is at least

$$
I=\prod_{p}p^{s_pN-h_p s_p(s_p+1)},                         \tag{3}
$$

where the product uses the same primes as $D$. Indeed there are $h_p$
square residues modulo $p$ including zero, by pairing each nonzero root
with its negative. Cycle through representatives $t_0,t_1,\ldots$ of
these residues periodically. In the monic integral basis
$\prod_{i<j}(S-t_i)$, the degree $j$ element takes values divisible
by $p^{\lfloor j/h_p\rfloor}$ at every square. Consequently the number
of polynomial functions on squares modulo $p^s$, in any degree, is
at most $p^{h_p s(s+1)/2}$. Apply this to both polynomials and take
the kernel on the $p^{sN}$ coefficient vectors. Multiplication over
primes by the Chinese remainder theorem proves (3).

For fixed $\lambda$ this gives

$$
\log I\ge (\lambda-\lambda^2/2)N^2\log N-O(N^2),\qquad
 \log D\le\lambda N\log N+O(N).                             \tag{4}
$$

For $\lambda>0$, expanding each exponent in (3) gives
$(\lambda-\lambda^2/2)N^2/p+O(N+N^2/p^2)$.
Use $\sum_{p\le t}\log p=O(t)$ and
$\sum_{p\le t}(\log p)/p\ge\log t-O(1)$ as proved in the linked
single-tail argument. The $1/p^2$ error sums absolutely after weighting
by $\log p$, and $D$ divides $\lfloor\lambda N\rfloor!$.
For $\lambda=0$ both assertions hold directly.

## 2. Capturing the roots and their product

Choose a real cutoff $A$ for $S$ with $T=A/R\ge2$ and an integer
$1\le r\le d$. Set $H=T^r/(8NL)$. Embed the lattice above by

$$
q\longmapsto
 \big((q_iR^i/H) _ {0\le i\le d},\ (4rL_j(q)/A^j) _ {1\le j\le r}\big).
$$

Its covolume in the span is at most

$$
U=2^N N^{N/2} I^{-1} R^{dN/2}H^{-N}T^{r(r-1)/2}.             \tag{5}
$$

In fact, factoring $R^i/H$ out of column $i$ leaves the identity above
and entries bounded by $4rHLT^{-j}\le T^{r-j}$ in lower row $j$.
The product of these row factors bounds their contribution to every
maximal minor. The remaining determinant has modulus at most $N^{N/2}$
by Hadamard, and the number of minors is at most $2^{2N}$.
Cauchy–Binet and (3) give (5).

If $(2\sqrt N)^N U<1$, the cube argument of the single-tail proof gives
a nonzero vector of Euclidean length less than one. For all $S\ge A$,

$$
|MY-V(q)|\le \frac14+NLH\sum_{j>r}T^{-j}
            =\frac14+\frac{1}{8(T-1)}<1.
$$

Every successful start with $u^2\ge A$ therefore gives a root of

$$
E(S)=D^2(V(q)^2-M^2\mathcal F)\in\mathbb Z[S].
$$

The polynomial is nonzero by the nonsquare property. Its degree is at
most $n+d-1$ since $MY-V(q)$ has only negative powers and $MY+V(q)$
has degree at most $n+d$ at infinity.

For the product bound, write $\Vert P\Vert_R=\sum_j |[S^j]P|R^j$.
This norm is submultiplicative. We have

$$
\Vert M\Vert_R\le CNH,\qquad \Vert V(q)\Vert_R\le(n+d+1)NLH,\qquad
 \Vert\mathcal F\Vert_R\le 2^{2m} R^{2n}.
$$

The second bound follows by estimating each weighted coefficient using
$|q_i|R^i\le H$ and the estimate on $c_j$. For the third, expand the
defining product in absolute values and use $(5/4)^m+k^{-2m}\le 2^{2m}$.
In particular $\Vert E\Vert_R\le D^2(n+d+2)^2 T^{2r}$.

Divide $E$ by its largest power of $S$. The constant term remaining
is a nonzero integer of modulus at most $\Vert E\Vert_R$. The product of all
distinct positive integer roots divides this constant term by successive
division by monic linear factors. Since $a\mapsto u^2$ is injective
for positive starts and $a\le u$, this proves

$$
\sum_{\substack{a\in\mathcal S_k\cr u^2\ge A}}\log a
 \le \log D+r\log T+\log(n+d+2).                            \tag{6}
$$

## 3. Parameters

Take $d=\lceil ck\rceil$, $r=\lfloor xd\rfloor$ with fixed $c>0$,
$0<x\le1$ and $\log T=(2\tau+o(1))\log k$ for fixed $\tau\ge1$.
Then $\log R=(2+o(1))\log k$ and $\log L=(1/2+o(1))k\log k$.
By (4) and (5),

$$
\frac{\log((2\sqrt N)^N U)}{k^2\log k}
 \le c/2-c^2 J+o(1),\qquad
 J=\lambda-\lambda^2/2+\tau(2x-x^2)-1 .
$$

Thus for $J>0$ and $c>1/(2J)$ the construction works for large $k$.
It gives at most $(1/4+c+o(1))k$ tail starts and, by (4) and (6),
a tail sum of logarithms at most
$(c(\lambda+2\tau x)+o(1))k\log k$. In the next two applications, take the
limsup for fixed $c$ first and then let $c$ decrease to $1/(2J)$.

For the preliminary bounds in (1) choose $A=(k^2/(\log k)^3)^2$, so $\tau=1$.
Any start omitted from this tail is below $k^2/(\log k)^3$.
The [short interval estimate](2026-12-12-linear-count.md#1-short-intervals-of-starts-have-a-large-common-product)
gives $O(k/\log k)$ such successful starts and hence $O(k)$ for their
sum of logarithms. For the count use $\lambda=x=1$, giving $J=1/2$.
For the product use $\lambda=x=\sqrt{2/3}$, giving $J=\sqrt6-2$
and $(\lambda+2x)/(2J)=(3+\sqrt6)/2$.

For the preliminary estimate toward (2), fix any $\tau>1$, choose $A=k^{2(1+\tau)}$ and set
$\lambda=0$, $x=1/\sqrt\tau$. Then $J=2\sqrt\tau-2>0$. We get

$$
\limsup_{k\to\infty}
 \frac{\sum_{a\in\mathcal S_k,\ a\ge k^{1+\tau}}\log a}{k\log k}
 \le \frac{\sqrt\tau}{2(\sqrt\tau-1)}.                      \tag{7}
$$

The starts in (2) form a subset of this range for every fixed $\tau$
once $k$ is sufficiently large. Letting $\tau\to\infty$ gives constant $1/2$
without requiring uniform error estimates in $\tau$.

## 4. Counting the short vectors

Use the cutoff $A=(k^2/(\log k)^3)^2$ of §3 with $\tau=1$.
Write $s$ for the number of successful tail starts and
$\sigma=\sum_{a\in\mathcal S_k,\ u^2\ge A}\log a/(k\log k)$.
Let $\mathcal Q$ be all the vectors of our embedded lattice of length
less than one, including zero. Set

$$
B=c(\lambda+2x),\qquad
 Z=c^2(\lambda-\lambda^2/2+2x-x^2-1)-c/2 .
$$

For fixed parameters with $Z>0$,

$$
\log |\mathcal Q|\ge (Z+o(1))k^2\log k.                    \tag{8}
$$

Indeed, project a cube of side $1/(2\sqrt N)$ in the span onto a
fundamental parallelepiped by lattice translations. The average number
of preimages is at least $(2\sqrt N)^{-N}/U$. Choose a fiber of at
least average size and subtract one of its members from all the others
and itself. This gives distinct lattice vectors of length at most $1/2$.
The bound on $U$ in §3 yields (8).

For each such vector form the integral polynomial pair
$(P,Q)=(DM,DV(q))$. The estimates in §2 give

$$
\Vert P\Vert_R\le k^{(B-1/2+o(1))k},\qquad
 \Vert Q\Vert_R\le k^{(B+o(1))k}.                                 \tag{9}
$$

Every pair satisfies $P(S)Y(S)-Q(S)=0$ at the same $s$ arguments.
For two pairs consider $P_1Q_2-P_2Q_1$. It has degree at most $d-1$
because the terms involving $P_1P_2Y$ cancel and each
$P_iY-Q_i$ has only negative powers at infinity. If any such determinant
is nonzero, we have

$$
s\le d-1,\qquad \sigma\le B-1/4+o(1).                      \tag{10}
$$

The second inequality follows from (9) by bounding the product of its
integer roots as in (6). In particular $u^2\ge a^2$ accounts for the
factor two in the logarithms.

**If every determinant vanishes**, all the pairs have the form

$$
(P,Q)=W(P_0,Q_0),\qquad W\in\mathbb Z[S],
$$

where $P_0,Q_0$ are integral, $P_0\ne0$, and $P_0Y-Q_0$ vanishes at all
$s$ arguments. To see this, reduce the common ratio $Q/P$ of nonzero
pairs over $\mathbb Q[S]$. Include in both polynomials of that reduced
pair one factor $S-S_i$ for each tail argument $S_i$ at which the
reduced pair fails the equality. Every multiplier of the reduced pair
has to vanish at each such $S_i$, so division still gives polynomial
multipliers over $\mathbb Q$. Scale the resulting pair to have integer
coefficients of joint greatest common divisor one. Now the multipliers
are integral. Otherwise, clearing the least common denominator of one
multiplier and reducing modulo a prime dividing that denominator would
give the product of two nonzero polynomials equal to zero over a field.

Let $f=\deg P_0$ and let $-\ell$ be the leading exponent of
$P_0Y-Q_0$ at infinity. This difference is nonzero by the nonsquare
property. Since there is a nonzero pair, $\ell\ge1$ and every multiplier
has degree at most $\ell-1$. In particular $Q_0$ has degree $n+f$.
The nonzero polynomial $Q_0^2-P_0^2\mathcal F$ has degree at most
$n+f-\ell$ and vanishes at the $s$ arguments, so

$$
f\ge s-n+\ell.                                               \tag{11}
$$

To bound the number of possible multipliers, define for nonzero
$G$ of degree $h$ with leading coefficient $g_h$ and complex roots
$z_i$ counted with multiplicity

$$
J_R(G)=|g_h|\prod_i\max(R,|z_i|).
$$

This is multiplicative and $J_R(G)\le\Vert G\Vert_R\le2^h J_R(G)$.
For the first inequality replace each factor $S-z_i$ with $|z_i|<R$
by $R-\overline{z_i}S/R$. The modulus on $|S|=R$ stays unchanged and
the modulus of the new constant term is $J_R(G)$, at most the maximum
modulus on that circle. The second follows by multiplying the weighted
norms of the factors.

Put $K=\max(k^{k/2}J_R(P_0),J_R(Q_0))$. For each multiplier write
$W=\sum_i w_i S^i$. By (9), multiplicativity and $\deg W\le d=O(k)$,

$$
|w_i|\le R^{-i}k^{(B+o(1))k}/K.                             \tag{12}
$$

This holds also for the zero multiplier. We have two useful lower bounds

$$
K\ge k^{k/2}R^f,\qquad K\ge k^{(\sigma-o(1))k}.                    \tag{13}
$$

The first follows from integrality. For the second, the norm of
$Q_0^2-P_0^2\mathcal F$ is at most $K^2 k^{o(k)}$ by the two inequalities
for $J_R$, the degree bounds and $\Vert\mathcal F\Vert_R\le k^{(1+o(1))k}$.
The product of its positive integer roots is at least $k^{2\sigma k}$
and at most that norm.

## 5. Two choices of parameters

**Count.** Take $\lambda=x=8/9$ and fixed $c>9/8$. Thus
$B=8c/3$ and $Z=13c^2/27-c/2>0$. Suppose $s\ge d$.
Every determinant vanishes by (10). With $t=\min(\ell,d-f+1)$,
each multiplier has degree at most $t-1$ and $f\ge d-n+t$ by (11).
Each vector determines a different multiplier.
By (12) and the first bound of (13),

$$
\begin{aligned}
 \log |\mathcal Q|
 &\le\left(\sum_{i=0}^{t-1}(Bk-k/2-2f-2i)+o(k^2)\right)\log k\\
 &\le\left(t((2c/3)k-3t)+o(k^2)\right)\log k\\
 &\le (c^2/27+o(1))k^2\log k .
 \end{aligned}
$$

In the first line each coefficient contributes the logarithm of at
most one plus twice the bound in (12), using $K\ge k^{k/2}R^f$
from its definition. The individual exponents in this sum
are positive since $f+i\le d$ and $B-1/2-2c>0$.
In the second line the $-k/2$ term cancels with $2n=k/2+O(1)$.
The last line maximizes the quadratic over real $t$.
This contradicts (8) since $Z-c^2/27=4c^2/9-c/2>0$.
Hence $s<d$ for large $k$. Taking the limsup and letting $c$ decrease
to $9/8$ gives the count in (1), including the negligible prefix of §3.

**Height.** Choose any fixed $B>(6+3\sqrt3)/4$, and set
$c=(B-1/2)/2$, $\lambda=x=B/(3c)$. These parameters are in the allowed
range, and

$$
Z=(B-1/2)^2/4-B^2/6>1/64.
$$

If every determinant vanishes, (12) and the second bound of (13) give

$$
\log |\mathcal Q|
 \le \left(\sum_{i=0}^d\max(0,(B-\sigma)k-2i)+o(k^2)\right)\log k
 \le \left(\frac{\max(0,B-\sigma)^2}{4}+o(1)\right)k^2\log k .
$$

The last inequality sums a decreasing arithmetic progression, with
an $O(k)$ endpoint error. Comparing with (8) gives
$\sigma\le B-2\sqrt Z+o(1)\le B-1/4+o(1)$. The same last bound holds
when some determinant is nonzero by (10). Let $B$ decrease to
$(6+3\sqrt3)/4$ after taking the limsup. Including the negligible
prefix proves the height assertion of (1).

## 6. Retaining the degree in the very large range

Here we prove that when $d/k$ is small, the Laurent difference
$MY-V(q)$ cannot start arbitrarily far down its series. This matters
because every root contributes a factor of at least $R$ to $J_R(E)$,
including the roots that do not come from successful starts.

**Moment estimate.** Fix a sufficiently small absolute $\delta>0$.
Put $l=\lfloor\delta k\rfloor$, $N_0=k-1$ and
$\rho(s)=\sqrt{\prod_{i=0}^{k-1}|s-i|}$. For a polynomial $p$ set

$$
\mathcal I(p)=\sum_{j=0}^{m-1}(-1)^j
    \int_{2j}^{2j+1}p(s)\rho(s)\thinspace ds.
$$

For all sufficiently large $k$ depending on $\delta$, every nonzero
real polynomial $p$ of degree $D_0\le l/100$ has

$$
\mathcal I(p h_1)\ne0
 \quad\text{for some }h_1\text{ of degree at most }D_0+2l+1.  \tag{14}
$$

Normalize $\max_{[0,N_0]}|p|=1$. Take $h_1=p h$ where

$$
h(s)=\left(\frac{N_0-2s}{k}\right)^{1-e}
 \prod_{r=1}^l\frac{(b_r-s)(N_0-b_r-s)}{k^2},\qquad
 b_r=2r-1/2.
$$

On the first $l$ cuts $[2j,2j+1]$ the sign of $h$ is $(-1)^j$,
since the first $j$ factors $b_r-s$ are negative. Reflection multiplies
$h$ by $(-1)^{1-e}=(-1)^{m-1}$, so the last $l$ cuts also contribute
nonnegatively. On $[0,N_0]$ we have $|h|\le1$.

We compare the end contributions with the middle. Write $v=\log(1/\delta)$.
The implied constants below are absolute for $k$ sufficiently large
depending on $\delta$. If $j=\lfloor s\rfloor$ then

$$
\rho(s)\le\sqrt{(j+1)!(N_0-j)!}
           =\sqrt{k!}\binom{k}{j+1}^{-1/2}.
$$

By reflection it suffices to bound the middle on $2l\le s\le N_0/2$.
For $s\le\sqrt\delta\thinspace k$, each $|b_r-s|/k\le\sqrt\delta$.
Also $\binom{k}{j+1}\ge\binom{k}{2l}\ge(k/(2l))^{2l}$.
Thus $\rho |h|\le\sqrt{k!}\exp(-3lv/2+O(l))$ there.
For $s\ge\sqrt\delta\thinspace k$, use instead the binomial at
$\lfloor\sqrt\delta\thinspace k\rfloor$ and $|h|\le1$. This gives the same
bound since $\sqrt\delta/4>3\delta/2$ for small $\delta$.
The total absolute middle contribution is at most

$$
k\sqrt{k!}\exp(-3lv/2+O(l)).                                \tag{15}
$$

For a lower bound take $E_1$ to be the union of the middle halves
$[2j+1/4,2j+3/4]$ of cuts contained in $[0,l/4]$.
Its length is at least $l/32$ for large $l$. On this set,
$|h|\ge\exp(-lv-O(l))$. Indeed each $|b_r-s|$ is at least $1/2$,
and in increasing order the $i$-th distance is at least $i/2$ since
the $b_r$ are spaced by two. Thus their product is at least $l!/2^l$.
All the reflected factors divided by $k$ and the possible central
factor have modulus at least $1/2$ here. Also, with $j=\lfloor s\rfloor$,

$$
\rho(s)\ge\tfrac14\sqrt{j!(N_0-j-1)!}
  =\tfrac14\sqrt{(k-2)!}\binom{k-2}{j}^{-1/2}
  \ge \frac{\sqrt{k!}}{4k}\exp(-lv/8-O(l)).
$$

The first bound keeps the two nearest distances and bounds every
remaining one below by its distance from the nearer endpoint of the
unit interval. The last uses $j\le l/4$ and
$\binom{k-2}{j}\le (\exp(1)k/j)^j$ for $j>0$.

We use the interpolation bound

$$
\int_{E_1} p^2\thinspace ds\ge \frac{|E_1|}{2}
   \left(\frac{|E_1|}{C_1 k}\right)^{2D_0}
$$

for an absolute $C_1$. On a subset of length at least $|E_1|/2$,
$|p|$ is at most the square root of twice its mean square over $E_1$.
Choose $D_0+1$ points there with mutual spacing at least
$|E_1|/(8(D_0+1))$ by successively excluding neighborhoods of this
radius. In increasing order the Lagrange interpolation denominators
are bounded below by the spacing to power $D_0$ times
$i!(D_0-i)!$ for $0\le i\le D_0$. Numerators on $[0,N_0]$ are at
most $k^{D_0}$. Summing and using
$\sum_i1/(i!(D_0-i)!)=2^{D_0}/D_0!$ proves the assertion by the
normalization of $p$.

Consequently just $E_1$ contributes at least

$$
\frac{|E_1|\sqrt{k!}}{8k}
 \exp\big(-(1+1/8+2/100)lv-O(l)\big).
$$

For sufficiently small fixed $\delta$ and then sufficiently large $k$
this exceeds (15). This proves (14).

**Application at infinity.** Write $P_k(X)=\prod_{i=0}^{k-1}(X+i)$.
For a real polynomial $p$ the coefficient of $X^{-i-1}$ in
$p(-X)\sqrt{P_k(X)}$ is $(-1)^{i+1}\mathcal I(s^ip(s))/\pi$ for $i\ge0$.
Indeed take the product of principal square roots of $X+j$, with
positive values on the positive real axis. The upper and lower boundary
values at $X=-s$ differ by $2\mathrm i(-1)^j\rho(s)$ on
$2j<s<2j+1$ and agree elsewhere. Integrating
$X^i p(-X)\sqrt{P_k(X)}$ around a large circle and deforming to the
cuts gives the formula, with the upper sides traversed toward more
negative $X$. Small endpoint circles have vanishing integrals by
boundedness. This is the cut representation used in the
[centered moment argument](../../branches/H-centered-gap-extension.md#h330-uniform-positive-residual-and-centered-laurent-bound).

Let $-h_0$ be the leading exponent of $MY-V(q)$ for a nonzero short
vector from §2. Substitute $S=(2X+k-1)^2$ and set
$p(-X)=(2X+k-1)^e M(S)$. Suppose $2d+e\le l/100$.
Since $Y(S)=2^m(2X+k-1)^e\sqrt{P_k(X)+1}$ on the positive ray and
$\sqrt{P_k+1}-\sqrt{P_k}=O_k(X^{-m})$, we have

$$
p(-X)\sqrt{P_k(X)}-2^{-m}V(q)(S)
 =O(X^{-2h_0})+O(X^{D_0-m}),\qquad D_0=\deg p .
$$

If $2h_0>D_0+2l+2$, the coefficients of $X^{-i-1}$ would vanish
through $i=D_0+2l+1$, since $m-D_0>D_0+2l+2$ for small $\delta$.
This contradicts (14), so $h_0\le 2l$ for large $k$. Hence

$$
\deg E=n+\deg M-h_0\ge n-2l.                               \tag{16}
$$

Here $MY+V(q)$ has the same leading term as $2MY$.

Finally use the parameters of (7) for sufficiently large fixed $\tau$
and $c$ sufficiently close to $1/(2J)$ from above, so that
$2d+e\le l/100$. For the $s$ successful starts in the tail $u^2\ge A$,
multiplicativity of $J_R$ and integrality of $E$ give

$$
R^{\deg E-s}\prod_{u^2\ge A,\ a\in\mathcal S_k} u^2
 \le J_R(E)\le\Vert E\Vert_R .
$$

By (6) and $u^2\ge A$, one has $s/k\le 2c\tau x/(1+\tau)+o(1)$,
using the product estimate there for $u$ in place of $a$.
Now (16) and the bound on $\Vert E\Vert_R$ in §2 show that the limsup of the
normalized sum in (7) is at most

$$
2c\tau x\left(1+\frac{1}{1+\tau}\right)-\frac14+2\delta.
$$

First let $c$ decrease to $1/(2J)$. For any $b(k)\to\infty$, the tail
in (2) is included in this range for each fixed $\tau$ eventually.
Let $\tau\to\infty$ and finally $\delta\to0$. This proves (2).

Neither argument excludes the factorial start $a=1$, whose logarithm
is zero. A sublinear count for all starts would require additional
control in the range from $k^2/(\log k)^3$ to $k^{O(1)}$.
