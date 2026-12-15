# Closing the mixed five-prime case by interpolation determinants

## Statement and inputs

Let $n\ge100000$ and let $p,q,t\in[5,n]$ be distinct primes. There
are no positive integers $i,j,k,r_0,s_0$ satisfying

$$
X=2^i3^j t^k,\quad Y=p^{r_0}q^{s_0},\quad |X-Y|=1,\qquad
 i\ge v_2(n!)-2,\quad j\ge v_3(n!).
$$

Together with T4.4 this excludes the mixed arrangement for every $n\ge9$.
The case with three primes opposite a pure $2^i3^j$ remains separate.

The proof uses the real logarithm estimate in
[the height analysis](T4-logarithm-bounds.md) and an elementary
interpolation determinant. It needs neither T4.5's composite-logarithm
cutoff nor a scan of larger prime pairs. The explicit parameters permit a
determinant whose dimension exceeds some of the available local depths
after normalization. The cost of exceeding those depths enters quadratically.
A second saving comes from estimating all prime exponents in a determinant
term jointly with its real absolute value.

The interpolation matrix and the rank argument follow Bugeaud and Laurent,
[author copy, Lemmes 6–7](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf),
and the simultaneous use of several places follows Bugeaud,
[Compositio Mathematica 132 (2002), Section 3](https://doi.org/10.1023/A:1015825809661).
The rank argument is included below. The binomial expansion with a variable
number of error rows, the bounds for the two signed bases, and the numerical
specialization are deductions here. No priority claim is made.

### Height and depth reductions

Set $H=\log\max(X,Y)$, with natural logarithms throughout.
By T1.13 and the first height bound in Section 2.1 of the height analysis,
$n<10^{23}$ and $H<e^{51}$. Hence $r_0+s_0<2^{74}$, since
$(r_0+s_0)\log 5\le H$ and $74\log2>51$.
For $n\le10^6$ the sharper estimate is $r_0+s_0<2^{63}$.
Indeed the real logarithm bound gives
$H<2^{68}\log 2$ and

$$
(r_0+s_0)\min(\log p,\log q)\le H
 <1.4\cdot30^8 5^{9/2}\log2\log3\log p\log q\log t
      (1+68\log2).
$$

Cancel the smaller of the two logarithms on the left. The two remaining
moving factors are each below $13.816$, so the bound follows by using
$0.694,1.099,2.237$ as strict upper bounds for
$\log 2,\log 3,\sqrt5$. The right side after cancellation is below
$0.977\cdot 2^{63}$.

Legendre's digit formula, with $\log n<53$, gives
$i>n-80$ and $j>n/2-50$. Indeed the number of digits in base
$\ell$ is at most $1+\log n/\log\ell$, and
$53<77\log2,\ 53<49\log3$.

### Parity of the common divisor

Write $d=\gcd(r_0,s_0)$. If $d$ is even, $Y=Z^2$ for an odd
integer $Z$ and $X=Y-1$ by reduction modulo 8. The consecutive coprime
integers $(Z-1)/2,(Z+1)/2$ have product $X/4$. Both exceed 1 by the
lower bound on $i$. At least one is a prime power $a^m$, since
the union of their prime divisors is $\lbrace2,3,t\rbrace$. The opposite member
contains at least one of 2 or 3, say $\ell$, with its entire valuation
in $X/4$. Thus $\ell\ne a$ and
$v_\ell(a^{2m}-1)\ge\min(i-2,j)>49000$.
Yet $m\log2\le H<e^{51}$, so $m<2^{75}$. The base $a^2$ is 1 modulo 8
if $\ell=2$, and 1 modulo 3 if $\ell=3$. Elementary valuation lifting
therefore gives

$$
v_\ell(a^{2m}-1)=v_\ell(a^2-1)+v_\ell(m)<154+75,
$$

using $2\log n<106<154\log2$. This is impossible.

Consequently $d$ is odd. Write $u=r_0/d,\ v=s_0/d,\ W=p^u q^v$,
and choose $\sigma\in\lbrace1,-1\rbrace$ so that $Y-\sigma=X$.
Every unit modulo 24 squares to 1, so $W\equiv W^d=Y\equiv\sigma\bmod24$.
Since $d$ is odd, $(\sigma W)^d=\sigma Y$. Lifting from
$\sigma W\equiv1\bmod24$, and using $v_3(d)<47$, yields

$$
v_2(\sigma W-1)\ge n-200,\qquad
 v_3(\sigma W-1)\ge n/2-200.                                    \tag{1}
$$

### Two choices of rational bases

After possibly exchanging the primes, $u$ is odd. If $v$ is odd too,
then $p\equiv\pm q\bmod24$. If $v$ is even, then
$p\equiv\pm1\bmod24$. In each row choose the signs independently so
that $\alpha,\beta$ are both 1 modulo 24, interpreting rational units
by inverting their denominators.

| Case | $\alpha$ | $\beta$ | $b_1$ | $b_2$ |
| --- | --- | --- | --- | --- |
| I, $v$ odd | $q^2$ | $\pm q/p$ | $(u+v)/2$ | $u$ |
| II, $v=2w$ | $\pm q^2/p$ | $\pm 1/p$ | $w$ | $u+w$ |

In either case $\alpha^{b_1}\beta^{-b_2}=\sigma W$, since the absolute
value is $W$ and the residue is 1 modulo 24. The exponents $b_1,b_2$
are positive, coprime by $\gcd(u,v)=1$, and each is at most $u+v$.
The bases are multiplicatively independent by their valuations at $p,q$.
For each local prime at least one exponent is invertible modulo its
powers. The choice can differ between the two places.

## The determinant and its rank

Take $L=32$, and $a,K$ from the table at the end. Define

$$
N=KL,\quad R=a+3,\quad S=2R,\quad
 x_{rs}=b_2r+b_1s,\quad y_{rs}=\alpha^r\beta^s.
$$

Use the $N$ rows $0\le k<K,\ 0\le l<L$, and the $RS$ columns
$0\le r<R,\ 0\le s<S$, with entries

$$
\binom{x_{rs}}k y_{rs}^{\thinspace l}.
$$

The full grid is the sum of the two zero-based rectangular grids
$E_1,E_2$ of sizes $4\times8$ and $a\times(2a-1)$.
The $y$-values on $E_1$ are distinct by multiplicative independence.
The $x$-values on $E_2$ are distinct as well. Indeed a collision
would force $b_1<a$ and $b_2<2a-1$ by coprimality. In case I,
$u+v=2b_1$, and in case II, $u+v=b_1+b_2$.
Thus $\log W<4a\log n$. In every parameter row
$4a\log n+1<(n-200)\log2$, contradicting (1) since
$0<|\sigma W-1|\le2W$.

A nonzero linear dependence among the rows would give a nonzero polynomial
$P(X,Y)=\sum_{l\in J}Q_l(X)Y^l$, where $\deg Q_l<K$ and the nonzero
coefficients have indices $J\subseteq\lbrace0,\ldots,L-1\rbrace$. The binomial
polynomials are a basis in degree below $K$. This polynomial would vanish
at every column point. From $E_1$ select a set $I$ of $|J|$ points
such that the matrix $(y_e^l) _ {e\in I,l\in J}$ is nonsingular. Such
rows exist since the complete Vandermonde matrix on $E_1$ is invertible.
Form the determinant of
$(Q_l(X+x_e)y_e^l) _ {e,l}$. Its leading coefficient is the selected
minor times the product of the leading coefficients of the $Q_l$,
so it is nonzero and its degree is at most $(K-1)L$.
At each $X=x_f$ for $f\in E_2$, however, this matrix annihilates
the nonzero vector $(y_f^l) _ {l\in J}$ by the sum-grid property.
There are $a(2a-1)>(K-1)L$ distinct such roots, a contradiction.

Fix any nonzero $N\times N$ minor and write $D$ for its determinant.
We bound the same rational number at both small primes and at infinity.

## The local estimate with a variable number of error rows

Fix $\ell=2$ or 3 and write $c=v_\ell(24)$.
Let $V$ be the corresponding lower bound in (1), evaluated at the
lower endpoint of the numerical row. In particular $V$ is integral.
Choose $z\equiv1\bmod\ell^c$ such that

$$
\alpha\equiv z^{b_2},\qquad \beta\equiv z^{b_1}\pmod{\ell^V}.
$$

To see this, if $\ell\nmid b_2$, let $z=\alpha^m$ with $m b_2$
equal to 1 modulo $\ell^V$. Principal units 1 modulo $\ell^c$
have order dividing $\ell^V$ modulo $\ell^V$, by lifting or the
order of the subgroup. The relation in (1) gives the second congruence
after raising $\alpha^{b_1}\equiv\beta^{b_2}$ to the $m$-th power.
If $\ell\mid b_2$, interchange the roles using $\ell\nmid b_1$.
In particular $y_{rs}\equiv z^{x_{rs}}\bmod\ell^V$.

By multilinearity in the rows, write each row as a main row with entries
$\binom{x}{k} z^{lx}$ and an error row divisible by $\ell^V$.
The main row has a finite expansion on the selected columns

$$
\binom{x}{k}z^{lx}
   =\sum_{m\ge0}(z^l-1)^m\binom{x}{k}\binom{x}{m}.
$$

Only $m\le\max x_{rs}$ need be used. The product of the binomial
polynomials is a nonnegative integral combination of $\binom{x}{j}$
for $j\le k+m$, by counting pairs of subsets by the size of their
union. A coefficient belonging to index $m$ therefore has valuation
at least $cm$. For a nonzero term in the determinant expansion with
$h$ error rows, the $N-h$ remaining indices $j$ must be distinct,
since repeated binomial rows give zero. Therefore their sum is at least
$(N-h)(N-h-1)/2$. The sum of $k$ over all rows is $N(K-1)/2$.
Every such term has valuation at least

$$
hV+\frac c2\big((N-h)(N-h-1)-N(K-1)\big).
$$

No analytic convergence or division by factorials is involved in this
local estimate. Taking the minimum over $h$, discarding the nonnegative
term $ch$ after doubling, and completing the square gives

$$
\frac{2v_\ell(D)}{N}\ \ge\space
 cK(L-1)-\frac{\max(0,cN-V)^2}{cN}.                              \tag{2}
$$

For example, in the first parameter row the binary depth available is
$99800$, whereas $3N=134400$. The quadratic penalty in (2) is what
permits this choice of dimension.

## Bounding the numerator at infinity

Let $B$ be the bit ceiling in the table, $T=(R+S)2^B$, and $M$
the upper endpoint of the index interval. All $x_{rs}<T$.
For a nonzero binomial entry one has

$$
\log\binom{x}{k}\le k\log(T/K)+K.
$$

For $k>0$ use $k!\ge(k/e)^k$ by integrating $\log x$, then
$k\log(K/k)\le K-k$. The case $k=0$ is immediate.
The sum of these upper bounds in any determinant term is
$N((K-1)\log(T/K)/2+K)$.

We now bound the numerator contribution of the column powers. For each
column write $|y_{rs}|=p^{f_p(r,s)}q^{f_q(r,s)}$. In cases I and II
respectively the two linear forms are

$$
(-s,\ 2r+s),\qquad (-r-s,\ 2r).
$$

For any form $f=Ar+Cs$, let
$\Vert f\Vert_\ast=\sqrt{(A R/S)^2+C^2}$. For a permutation assigning row
indices $l_j$ to the selected columns indexed by $j$, write

$$
M_f=\frac{L-1}{2}\sum_j f_j,\qquad
 E_f=\sum_j l_j f_j-M_f,\qquad
 J_\ast=\frac{NLS}{12}\sqrt{RS/N}.
$$

The center $M_f$ depends only on the selected columns, and
$|E_f|\le J_\ast\Vert f\Vert_\ast$. Indeed subtract the full-grid mean of $f$
before applying Cauchy–Schwarz, since the coefficients
$l_j-(L-1)/2$ sum to zero. Their sum of squares is $N(L^2-1)/12$.
The selected centered values have sum of squares at most the full-grid
sum $RS(A^2(R^2-1)+C^2(S^2-1))/12$, proving the bound.

The only possible denominator primes of $D$ are $p,q$.
Write $P=\log p,\ Q=\log q$. Every nonzero permutation term has
$p$-valuation at least $M_{f_p}-J_\ast\Vert f_p\Vert_\ast$ and likewise at $q$.
Thus the same is true of the sum. At infinity, the column contribution
to the logarithm of the absolute value of each term is at most
$P M_{f_p}+Q M_{f_q}+J_\ast\Vert P f_p+Q f_q\Vert_\ast$.
Since only $p,q$ can divide the denominator, the quantity

$$
\log|D|-P v_p(D)-Q v_q(D)
$$

is the logarithm of the absolute numerator of $D$ after removing
all factors of $p,q$.
It is at least $v_2(D)\log2+v_3(D)\log3$.
Subtracting the lower bounds at $p,q$ from the real upper bound
cancels both centers. The remaining contribution from the column powers
is at most

$$
J_\ast\left(P\Vert f_p\Vert_\ast+Q\Vert f_q\Vert_\ast+\Vert P f_p+Q f_q\Vert_\ast\right)
 \le J_\ast(2+\sqrt2)\log M .
$$

For the last step, the expression in parentheses is convex in
$(P,Q)$ and is bounded by its largest corner value on
$[0,\log M]^2$. After dividing by $\log M$, the four values are
$0,2\Vert f_p\Vert_\ast,2\Vert f_q\Vert_\ast,\Vert f_p\Vert_\ast+\Vert f_q\Vert_\ast+\Vert f_p+f_q\Vert_\ast$.
Since $R/S=1/2$, their maximum in case I is $2+\sqrt2$, and in
case II it is $1+\sqrt5$.

Finally there are at most $N!\le N^N$ permutation terms. The resulting
upper bound is

$$
\frac2N\big(v_2(D)\log2+v_3(D)\log3\big)
 \le 2\log N+(K-1)\log(T/K)+2K+G\log M,\quad
 G\ge\frac{LS}{6}\sqrt{RS/N}\thinspace(2+\sqrt2).                       \tag{3}
$$

## Numerical contradiction

All intervals below include both endpoints, with $L=32$.
The last two columns bound the same normalized logarithm from below by
(2), summed with the corresponding logarithmic weights, and from above
by (3).

| Index interval | $B$ | $a$ | $K$ | $N$ | $G$ | Lower | Upper |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $100000$ to $140000$ | 63 | 150 | 1400 | 44800 | 5700 | 131708 | 130572 |
| $140000$ to $10^6$ | 63 | 180 | 2000 | 64000 | 6820 | 187139 | 184296 |
| $10^6$ to $10^7$ | 74 | 400 | 9900 | 316800 | 14870 | 975021 | 761038 |
| $10^7$ to $10^{23}$ | 74 | 1200 | 89000 | 2848000 | 44200 | 8765343 | 7029498 |

The [scalar verifier](../../scripts/arithmetic/mixed_determinant.py)
checks the parameter and collision inequalities, the Cauchy–Schwarz
majorants by squaring, and the directed rational bounds. Run
`uv run --frozen python scripts/arithmetic/mixed_determinant.py`
from the repository root. It uses
$0.693<\log2<0.694,\ 1.098<\log3,\ \log N<15,\ T/K\le2^{B-1}$.
The respective upper bounds on $\log M$ are
$11.85,13.82,16.12,53$. Positive Taylor sums for the exponential
and the positive series for the inverse hyperbolic tangent suffice.
Each lower bound exceeds its upper bound. No prime enumeration or
construction of the large matrices is required.

The proof excludes a necessary local configuration derived from the
mixed arrangement. Its use of the real height estimate and the parity
reduction depends on the original support hypothesis. It does not give
an exponent bound for unrestricted support, and it makes no claim of a
resolution of the Brocard–Ramanujan equation.
