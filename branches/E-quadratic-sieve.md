# Quantitative control for products of primes

We need the loss in the quadratic large sieve when the products
in [E3.77](E-cross-residue-rank.md) have size exponential in a
power of $n$. The following argument uses the signed integer
sum in [E3.108–110](E-coprime-sieve.md) and an induction on the
shorter of two lengths.

The starting point for this investigation was D. R. Heath-Brown,
*A mean value estimate for real character sums*, Acta Arithmetica
72 (1995), 235–275, [Theorem 1, p. 237](https://doi.org/10.4064/aa-72-3-235-275)
and Z. Liu, *Explicit quadratic large sieve inequality*, Acta
Arithmetica 223 (2026), 227–252,
[DOI](https://doi.org/10.4064/aa250722-27-1),
[arXiv:2505.09637v2, §1.2 and §§2.1–2.3](https://arxiv.org/pdf/2505.09637v2#page=5).
We read their statements and the decomposition and recursion in
Liu. The idea of removing small squarefree parts before estimating
the transformed sum comes from that method. We give the argument
for our bound here, including the treatment of the common divisors.
The estimates for the two remainders below do not take a recursive
sieve inequality from either paper as a premise.

For $X,Y\ge1/2$ use $m\sim X$ to mean $X<m\le2X$ and similarly
for $n\sim Y$. Let $\mathcal B(X,Y)$ be the maximum over two
chosen odd classes modulo four of

$$
\sup_{\sum_n |a_n|^2=1}\ \sum_{m\sim X}^{\ast}
  \left|\sum_{n\sim Y}^{\ast} a_n(m/n)\right|^2 . \tag{1}
$$

The rows and columns are odd squarefree integers in the specified
classes. The coefficients may be complex, and an empty rectangle
has value zero. Quadratic reciprocity gives a constant sign
under transposition, even with common factors where both symbols
are zero. The Euclidean operator norm equals that of the
transpose, so $\mathcal B(X,Y)=\mathcal B(Y,X)$.

Fix $0<\theta\le1/8$, and put

$$
H(L,Z)=L Z^\theta+Z L^\theta+
    \min(L,Z)^{1+2\theta},\qquad
 D_\rho(X)=\max_{1\le m\le2X}\sum_{d\mid m}d^{-\rho}.
$$

All constants in E3.111–112 are absolute.

### E3.111 A bound using shorter character sums

**Plain statement:** Let $X\ge4$, $1\le Y\le X$, $1/2\le L\le X/2$
and suppose $\mathcal B(U,V)\le F H(U,V)$ whenever
$U,V\ge1/2$ and $\min(U,V)\le X/2$, with $F\ge1$.
Let $\mathcal S$ be any set of positive squarefree integers
in $(L,2L]$, including either parity. For $T>0$, $j=0,1$, and
coefficients $b$ on odd squarefree integers in $(Y,2Y]$ of
one class modulo four, put

$$
\begin{aligned}
 S_j={}&\sum_{\substack{u,v\sim Y\cr(u,v)=1}}^{\ast}
 b_u\overline{b_v}(uv)^{-j/2}
 \sum_{s\in\mathcal S}(s/(uv))
 \sum_{d\mid uv}\mu(d)
 R\left(\frac{T(uv)^{j/2}}{d\sqrt s}\right).
 \end{aligned}
$$

Then for $0<\rho\le1/2$ and $\rho\le t\le1-\rho$,

$$
|S_j|\ll
 \frac{F D_\rho(X)^2}{\rho}\thinspace
 Y^{-j}\left(\frac{TY^j}{\sqrt L}\right)^t
 \sum_{c\le2Y}H(L,Y/c)
          \sum_{\substack{u\sim Y\cr c\mid u}}^{\ast}|b_u|^2 . \tag{2}
$$

**Proof idea:** Separate the positive arguments of $R$ by the
integral in E3.110. On a coprime pair the divisor sum factors
into two independent coefficient weights. Then remove the
coprimality restriction and apply the shorter estimate to each
common multiple condition. The new shorter variable is the
squarefree part $s$, even when the original indices were large.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.QuadraticSieve.coprime_expansion`](../lean/drafts/CoprimeExpansion.lean) — Möbius inversion after separating the weights, including arbitrary complex coefficients.
- [`Brocard.Draft.QuadraticSieve.bilinear_norm`](../lean/drafts/BilinearNorm.lean) — The weighted complex product estimate from the two shorter squared norms.

**Proof.** At $z=t+i\lambda$ in (3) of E3.110 the factor
$T^zs^{-z/2}$ has modulus at most $T^t L^{-t/2}$.
Because $(u,v)=1$, we can absorb the remaining weights into
two coefficient sequences

$$
b_u^+=b_u u^{j(z-1)/2}\sum_{d\mid u}\mu(d)d^{-z},
 \qquad
 b_v^-=\overline{b_v}v^{j(z-1)/2}\sum_{d\mid v}\mu(d)d^{-z}.
$$

Each entry at index $u$ has modulus at most
$|b_u|Y^{j(t-1)/2}D_\rho(X)$. It is only **after** this
factorization that we replace the coprimality indicator by
$\sum_{c\mid u,\ c\mid v}\mu(c)$. Thus the weight on a
noncoprime pair in this expanded sum is still the product
of two separate divisor sums.

For fixed $c$, the two inner sums use $u=ch$ or $v=ch$ with
$h\sim Y/c$ odd squarefree. Unless $c$ is odd squarefree
there is nothing to bound. The class of $h$ modulo four is
fixed. In each sum $(s/(ch))=(s/c)(s/h)$. Drop the common
factor of modulus at most one in bounding their product by
Cauchy–Schwarz over $s$. For each sequence we have

$$
\sum_{s\in\mathcal S}\left|
     \sum_{h\sim Y/c}^{\ast} b_{ch}^{\pm}(s/h)
     \right|^2
 \le 4 F H(L,Y/c)\sum_{h\sim Y/c}^{\ast}|b_{ch}^{\pm}|^2 .
$$

Indeed split $s$ into its two odd classes modulo four, or
$s=2s'$ with $s'$ in either odd class. In the latter sums
absorb $(2/h)$ into the coefficients and use rows of length
$L/2$. A nonempty even part requires $L\ge1$, and
$H(L/2,Y/c)\le H(L,Y/c)$. All four rectangles qualify by
the assumed short-length estimate. Coefficients outside the
original support, in particular those with $(h,c)>1$, are zero.

Insert the entry bounds and sum over $c$. Integration against
$|G_t(\lambda)|$ costs $O(1/\rho)$ by E3.110. All sums in
this use of the integral are finite, proving (2).

### E3.112 The shorter scales leave a margin

**Plain statement:** Take $X\ge4$, $X^{1+\theta}\le M\le X^2$,
$K=(X^2/M)(\log X)^2\le X/2$, $\theta/2\le\rho<\theta$ and
$\beta=2\theta(\theta-\rho)$. For $1\le\Delta\le X$, $Y=X/\Delta$,
$1\le c\le 2Y$, $Z=Y/c$, $1/2\le L\le K$, set

$$
w=\frac{Y}{\sqrt{ML}},\qquad
 A=\frac M Y \min(w^\rho,w^{1-\rho}),\qquad
 B=(M/L)^{\rho/2}.
$$

Then

$$
B\le A,\qquad A H(L,Z)
 \le 3 M X^{\theta-\beta}(\log X)^2(\Delta c)^{-\rho}.
 \tag{3}
$$

Here $H$ is the explicit function defined just after (1).

**Proof idea:** One choice of Mellin exponent controls the term
linear in $Z$. The other power gives an upper bound involving
$\sqrt{ML}$ for the remaining terms. Interpolate the symmetric
minimum using powers of both lengths. This keeps a negative
power of each divisor for the later sum.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.scale_margin`](../lean/drafts/ShorterScale.lean) — The complete exponent comparison in logarithmic coordinates, including the two divisor powers.

**Proof.** Write $l=\log X\ge1$. Dividing $B$ by the two
candidates in $A$ gives $(Y/M)^{1-\rho}$ and
$(Y/M)^\rho(L/M)^{1/2-\rho}$, both at most one. First,

$$
\frac A M ZL^\theta
 \le c^{-1}\Delta^{-\rho}(X/\sqrt M)^\rho L^{\theta-\rho/2}
 \le (\Delta c)^{-\rho}X^{\theta-\theta^2}l^{2\theta-\rho}.
$$

Here we used $L\le X^2 l^2/M$ and $X^2/M\le X^{1-\theta}$.
Also $\beta\le\theta^2$.

For the other terms use $w^{-1}\le\Delta l$ to get
$A/M\le(\Delta l)^\rho/\sqrt{ML}$, and note that
$\sqrt{L/M}\le X^{-\theta}l$. Consequently

$$
\frac A M LZ^\theta\le
 \Delta^{\rho-\theta}c^{-\theta}l^{1+\rho}
 \le(\Delta c)^{-\rho}X^{2\rho-\theta}l^{1+\rho}.
$$

We used $\Delta\le X$, $2\rho\ge\theta$. Now
$2\rho-\theta=\theta-2(\theta-\rho)\le\theta-\beta$.
Lastly,

$$
\begin{aligned}
 \frac A M\min(L,Z)^{1+2\theta}
 &\le \frac A M L^{1+2(\theta-\rho)}Z^{2\rho}\\
 &\le(\Delta c)^{-\rho}
    X^{-\theta+2(1-\theta)(\theta-\rho)+2\rho}
     l^{1+\rho+4(\theta-\rho)} .
 \end{aligned}
$$

The last exponent of $X$ equals $\theta-\beta$. All displayed
powers of $l$ are at most two. This proves (3).

### E3.114 A recursive inequality with a single divisor cost

**Plain statement:** Take the parameters in E3.112 and assume
the shorter estimates of E3.111 for the given $X,F$. For any
$P$ with $X\le P\le M$, we have

$$
\mathcal B(P,X)\ll M+
 F M X^{\theta-\beta}\rho^{-1}(\log X)^3D_\rho(X)^4 .
 \tag{4}
$$

The implied constant is absolute. In particular $P$ need not
be separated from $X$.

**Proof idea:** Majorize the original rows by a nonnegative
Gaussian retaining only large squarefree parts. Apply the
coprime identity before summing. Each pair then has a
squarefree conductor, and (2) of E3.109 gives two short
remainder sums. The bound (3) here supplies two more negative
divisor powers. Summing them costs two additional copies of
$D_\rho$, independently of the number of possible divisors.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.divisor_cost`](../lean/drafts/DivisorCost.lean) — The bound for the two nested divisor sums after collecting terms by coefficient index.

**Proof.** Fix a unit coefficient vector in (1) for lengths
$P,X$. Its squared sums are unchanged at negative $m$ in
place of $m$, since every column lies in the same odd class
modulo four. For each original row $P<m\le2P$, the squarefree
part of $m$ is $m>K$ and the Gaussian $e^{-\pi(m/M)^2}$
is at least $e^{-4\pi}$. Extend to all nonzero signed integer
rows $m$ with $s(m)>K$ using this weight and apply E3.108.
For negative rows one can simply use the identity on $|m|$,
as $(m/u)(m/v)=(|m|/u)(|m|/v)$ on each resulting pair.
Indeed $n_1=\Delta u,n_2=\Delta v$ were in the same class,
so $u,v$ are in the same class. Thus we are left, up to the
absolute factor $e^{4\pi}$, with the sum over $\Delta,u,v$
in E3.108, weighted by the sum on the left of (2) of E3.109 at
$q=uv$. We treat $q=1$ separately.

For $\Delta>X$ only $u=v=1$ can occur. These diagonal
terms contribute $O(M)$ in total by the unit norm and
$\sum_{m\ne0}e^{-\pi(m/M)^2}\le M$, comparing a decreasing
function with its integral. For $\Delta\le X$ put $Y=X/\Delta$.
Both $u,v$ exceed one and $q=uv$ is odd squarefree, congruent
to one modulo four and at most $4X^2$. Thus (2) of E3.109 applies
with, say, error $O(X^{-6})$. Each ordered pair of original
indices occurs once and $(\sum_n|a_n|)^2\le2X$, so the total
error is $O(X^{-5})$.

Group the positive squarefree integers $s\le K$ in that
formula by $s\sim L$ for $L=1/2,1,2,\ldots$ up to $K$, keeping
the cutoff in the last group. There are $O(\log X)$ groups.
With $b_u=a_{\Delta u}$, the two terms for fixed $\Delta,L$
are $M S_1$ at $T=1/\sqrt M$ and $-S_0$ at $T=\sqrt M$.
In (2) here, use whichever of $t=\rho,1-\rho$ is better in
the first case and $t=\rho$ in the second. The respective
prefactors $M Y^{-1}(TY/\sqrt L)^t$ and $(T/\sqrt L)^t$
are precisely $A,B$ of (3). Both lengths in every appeal to
E3.111 are in its range as $L\le K\le X/2$ and $1\le Y\le X$.

Apply (3) and sum. Apart from the common factor
$O(F M X^{\theta-\beta}(\log X)^3 D_\rho(X)^2/\rho)$ the cost
is at most

$$
\begin{aligned}
 &\sum_{\Delta\le X}\sum_{c\le2X/\Delta}
    (\Delta c)^{-\rho}
    \sum_{\substack{u\sim X/\Delta\cr c\mid u}}^{\ast}
          |a_{\Delta u}|^2\\
 &\quad\le\sum_n |a_n|^2
     \left(\sum_{d\mid n}d^{-\rho}\right)^2
 \le D_\rho(X)^2 .
 \end{aligned}
$$

Indeed for each $n=\Delta u$ both $\Delta$ and $c$ divide $n$,
and we may drop $c\mid n/\Delta$ in favor of $c\mid n$.
This proves (4).

### E3.115 A uniform bound for the quadratic large sieve

**Plain statement:** With the absolute $C$ from
[E3.113](E-sieve-threshold.md), put

$$
X_\theta=\exp\exp\left(\frac{\log(1/\theta)+C}{\theta}\right).
$$

For all sufficiently small $\theta>0$, uniformly for $P,X\ge1/2$,

$$
\mathcal B(P,X)\le C_1 X_\theta H(P,X) . \tag{5}
$$

Here $C_1$ is absolute.

**Proof idea:** If one side of the rectangle is short enough, use
the entrywise bound. If one side exceeds the square of the other,
Gaussian summation alone suffices. In between, lengthen the row
interval if necessary to use (4). Above the threshold in E3.113
the savings there dominate all the divisor and logarithm costs,
so the induction holds with the same constant at every step.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.uniform_induction`](../lean/drafts/UniformInduction.lean) — Induction from the short and long ranges and the absorbed recursive estimate at the enlarged scale.

**Proof.** By symmetry take $P\ge X$. For $X\le X_\theta$,
Cauchy–Schwarz and the number of entries give
$\mathcal B(P,X)\le 4PX$. Since $H(P,X)\ge P X^\theta\ge P/2$,
this suffices for any $C_1\ge8$.

For $X>X_\theta$ and $P\ge X^2$ we have the direct estimate

$$
\mathcal B(P,X)\ll P+X^2 .
$$

Use the majorization at the start of E3.114 at scale $P$ but
include every nonzero signed row. The diagonal is $O(P)$.
For each off-diagonal pair the Gaussian transformation in the
proof of E3.109, before truncation, bounds the absolute value of
its character sum by

$$
\frac P{\sqrt q}\sum_{r\ne0} e^{-\pi(Pr/q)^2}
 \le\sqrt q\le2X.
$$

This uses the integral of the decreasing Gaussian on the positive
axis. The sum of absolute coefficient products is at most $2X$.
This proves the estimate with an absolute constant for arbitrarily
large $P$. Enlarge $C_1$ accordingly.

Set $F=C_1 X_\theta$. Induct on the upper limits $2^j X_\theta$,
$j=0,1,\ldots$, for the **shorter** length $X$, uniformly in
the other length. For the remaining cases at a new step, we have
$X>X_\theta$, $X\le P<X^2$, and the induction hypothesis includes
every pair with shorter length at most $X/2$. Take

$$
M=\max(P,X^{1+\theta}),\qquad
 \rho=\theta(1-1/\log(1/\theta)),\qquad
 \beta=2\theta(\theta-\rho).
$$

Then $K/X\le X^{-\theta}(\log X)^2\le1/2$ for all sufficiently
small $\theta$ by E3.113, since $\beta/2\le\theta$. Use (4)
and both bounds in E3.113 to get

$$
\mathcal B(P,X)\le C_2 M+o(1) F M X^\theta ,
$$

where $C_2$ is absolute and the limit is uniform as $\theta\to0$,
independently of $j$. Now $M X^\theta$ is either $P X^\theta$
or $X^{1+2\theta}$, hence is at most $H(P,X)$. Choose also
$C_1\ge 2C_2$ and take $\theta$ small enough for the second term
to be bounded by $F H(P,X)/2$. This closes the induction.

### E3.116 The loss at equal lengths

**Plain statement:** Write $\log_j$ for the $j$-fold iterated
natural logarithm. Uniformly as $T\to\infty$, for arbitrary
complex coefficients on the positive odd squarefree integers
through $T$,

$$
\begin{aligned}
 \sum_{m\le T}^{\ast}\left|\sum_{n\le T}^{\ast}a_n(m/n)\right|^2
 &\le T \exp\left(
 (2\log_3 T-2\log_4 T+O(1))\frac{\log T}{\log_2 T}
 \right)\sum_{n\le T}^{\ast}|a_n|^2 .
 \end{aligned} \tag{6}
$$

The same holds with $(n/m)$ instead, and for arbitrary subsets
on either side. The constant in $O(1)$ is absolute.

**Proof idea:** Use a slightly larger exponent than the one
which puts the threshold at $T$. The logarithm of the constant
in (5) then fits within the last error in (6). Combining the
intervals and the residue classes only costs powers of $\log T$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.block_norm`](../lean/drafts/BlockNorm.lean) — Combining bounds on pairs of blocks with their explicit row and column counts.

**Proof.** Put $s=\log_2 T$, $h=\log s$ and use in (5)

$$
\theta=\frac{h-\log h+C+2}{s}.
$$

Then $\theta\to0$ and $\log(1/\theta)=h-\log h+o(1)$. Thus for
all sufficiently large $T$,

$$
\log_2 X_\theta\le s-1/\theta,\qquad
 \log(C_1 X_\theta)\le \log C_1+e^{-1/\theta}\log T
 \ll \frac{\log T}{s},
$$

since $1/\theta\ge h$ eventually. Partition each side into
intervals $(2^{j-1},2^j]$ for $j=0,\ldots,\lceil\log T/\log 2\rceil$
and the two odd classes. Discard unwanted rows and extend column
coefficients by zero. For each pair of blocks $H(P,X)\le3T^{1+2\theta}$
since both lower endpoints are at most $T$. Apply Cauchy–Schwarz
over the column blocks in each row and then sum over row blocks.
This gives a total squared norm at most
$O((\log T)^2 C_1 X_\theta T^{1+2\theta})$. The transpose has the
same norm, and inserting $\theta$ gives (6).
