# Exceptional factorials and zeros at bounded height

The deductions are conditional precisely where stated.
No abc or announcement hypothesis is required. This is a question about **all** indices
where a modulus is small. Actual Brown indices already satisfy the much smaller count C5.17.

## Statement

Let $X$ be large, $L=\log X$, $R=L^{3/4}$. For $X\le n<2X$, write
$n!=D_n s_n^2$ with $D_n$ squarefree. Let $W' _ n$ be the product of the full odd-prime powers
of $n!$ at primes $p$ with $p\mid D_n$ or $(-D_n/p)=-1$. Fix $C_0\ge0$. Call $n$
exceptional when

$$
\log W' _ n\le \tfrac12\log(n!)+C_0 nR.
$$

This includes every $n$ with $4W' _ n(W' _ n+1)\le n!$, hence every Brown index with
square upper neighbor $(m+1)/2=t^2$ by [B5.20](../../branches/B-order-descent.md).

Fix $1/2\le B<1$ and write $\tau=1-B$. For $u<v$ with $D_u\ne D_v$ use the
primitive quadratic character $\chi_{uv}$ of the real quadratic field of
$\sqrt{v!/u!}$. Say this pair passes the test at height $T$ if every nonreal
nontrivial zero $\rho$ of $L(s,\chi_{uv})$ with $0<|\Im\rho|\le T$ satisfies
$1-B\le\Re\rho\le B$. Real zeros are unrestricted.

There are constants $C,K>0$ depending only on $C_0,B$ for which the following
hold for all sufficiently large $X$.

1. For $\sqrt{\tau(1-\tau)}\le T\le\sqrt L$ put

   $$g=\frac{\tau T^2}{T^2+\tau^2},\qquad H=X^g e^{-CR}.$$

   Among any three exceptional indices of distinct factorial squareclasses with
   largest minus smallest at most $H$, some pair fails the test at height $T$.
   Consequently if all relevant pairs pass, there are at most three exceptional
   indices in any interval of diameter $H$, and at most
   $O(1+ZX^{-g}e^{CR})$ in any interval of $Z$ consecutive integers in $[X,2X)$.
   In particular $B=1/2,T=1$ gives $g=2/5$ and the global dyadic count
   $O(X^{3/5} e^{CR})$ under just this fixed-height assumption. Taking
   $T=L^{1/8}$ instead gives $gL=\tau L+O(R)$.
2. If two exceptional indices of distinct factorial squareclasses differ by
   at most $X^\tau e^{-CR}$, their pair fails the test at height $e^{KR}$.
   Thus under Dirichlet GRH B3.15, taking $B=1/2$, any two exceptional indices
   this close must be $r^2-1,r^2$. The corresponding interval bound is
   $O(1+Z X^{-1/2}e^{CR})$.

The forcing statements are unconditional alternatives. They do not prove that the
tests pass. Each counting corollary assumes the tests only for pairs of exceptional
indices of distinct classes within the indicated distance in $[X,2X)$. In either
case $\log q\le\log 4+(v-u)\log(2X)$ for the conductor $q$ of $\chi_{uv}$.
Indeed the field has squarefree radicand $\operatorname{sf}(v!/u!)>1$ and
discriminant $q=r$ for $r=\operatorname{sf}(v!/u!)\equiv1\bmod4$, and $q=4r$
otherwise. The Kronecker symbol $(q/\cdot)$ is primitive by [MV, §9.3, Theorem 9.13].
At an odd prime not dividing $v!/u!$, the character is $(\frac{v!/u!}{p})$.

## 1. What two and three exceptional indices force

Write $e_p(n)=v_p(n!)$, $U_p(n)=n!/p^{e_p(n)}$ and $w_p=\log p/p$.
As in B5.38, equation (2) of the exceptional-pairs note, every exceptional index obeys

$$
\sum_{\substack{3\le p\le n,\ 2\mid e_p(n)\cr(-U_p(n)/p)=-1}}
 w_p\le A R                                                       \tag{1}
$$

for a constant $A=A(C_0)$. Indeed A7.13 gives logarithmic mass
$\frac12\log(n!)+O(nR)$ at the odd-valuation odd primes. At even valuations
$(-U_p(n)/p)=(-D_n/p)$. Replacing $e_p(n)\log p/n$ by $w_p$ in a sum costs
$O(1)$ from first-floor errors and the convergent higher-power contribution.

Choose a fixed $J>12A+10$, and consider the interval of logarithms
$I=[L-JR,L-R]$ of length $V=(J-1)R$. Then uniformly for these $n$,

$$
\sum_{\log p\in I} w_p=V+O(1),\qquad
 \sum_{\log p\in I,\ 2\mid e_p(n)}w_p=V/2+O(1).                   \tag{2}
$$

The first follows from $\sum_{p\le x}\log p/p=\log x+O(1)$ as in B5.38.
The second follows from A7.13's parity estimate and the same weight transfer.
The band is above its lower cutoff and below $n/(\log n)^D$ for every fixed $D$,
and $e_p(n)=\lfloor n/p\rfloor$ there for all large $X$.

Suppose two or three indices lie between $u$ and $v$, with $v-u\le\sqrt X$.
The primes of the band dividing $v!/u!$ have weight at most
$(v-u)\log(2X)e^{JR}/X=o(1)$. At all other primes of the band, the exponents
agree at all these indices, and for each two $i<j$ of distinct classes,

$$
\chi_{ij}(p)=z_i(p)z_j(p),\qquad z_i(p)=(-U_p(i)/p)\in\lbrace-1,1\rbrace.
$$

For two exceptional indices of distinct classes, putting
$I_u=\lbrace x\in I:\lfloor ue^{-x}\rfloor\ \text{is even}\rbrace$, we thus have

$$
\sum_{\log p\in I_u} w_p\chi_{uv}(p)\ge V/2-4AR+O(1).             \tag{3}
$$

For three exceptional indices of distinct classes we have the stronger unmasked
statement

$$
\sum_{\log p\in I} w_p\sum_{i<j}\chi_{ij}(p)\ge V-12AR+O(1).       \tag{4}
$$

Indeed $z_1z_2+z_1z_3+z_2z_3\ge-1$ for any three signs. On the common even
rows outside the three bad sets in (1), the sum is $3$. The omitted crossing
primes cost $o(1)$ even if charged at the trivial bound of $3$ in absolute value.
Both right sides are bounded below by a positive constant times $R$ eventually.

## 2. A one-sided Gaussian estimate

Write $G_D(y)=(4\pi D)^{-1/2}e^{-y^2/(4D)}$ with $D>0$ a smoothing parameter.
Let $\chi$ be a primitive nonprincipal quadratic character of conductor $q$ passing
the zero test at $T>0$. For $d>D$, put $\lambda=d-D$, $M=2+T+D^{-1}$.
With an absolute constant $C_1$ we have the one-sided bound

$$
\sum_{m\ge1}\frac{\chi(m)\Lambda(m)}m G_D(\log m-d)
 \le C_1M^2\left[
    \log(qM)\big(e^{-\tau d+D\tau^2}+e^{-DT^2}\big)
    +e^{-\lambda}\right].                                         \tag{5}
$$

Here $\Lambda$ is the von Mangoldt function. We give details since real zeros
could prevent using a two-sided estimate.

Set

$$
w(x)=e^{-D/4}\left[G_D(x-\lambda)+G_D(x+\lambda)\right],\qquad
 P(z)=e^{D(z^2-1/4)}(e^{\lambda z}+e^{-\lambda z}).
$$

The bilateral transform $\int w(x)e^{zx}\thinspace dx$ is $P(z)$ by Gaussian integration.
By [MV, Theorem 12.13, (12.20)–(12.22)], with $F(y)=2\pi w(-2\pi y)$,

$$
2\sum_{m\ge1}\frac{\chi(m)\Lambda(m)}{\sqrt m}w(\log m)
 =w(0)\log q-\sum_\rho P(\rho-1/2)
  +O\negthinspace\left(e^{-D/4}(D^{-1/2}+D^{-1})\right).                    \tag{6}
$$

The test and its derivative have Gaussian tails, so the exponential integrability
and variation hypotheses hold for each choice of parameters. It is smooth, even,
and continuous at zero. The nonprincipal character contributes no pole terms.
The remaining gamma terms are bounded by absolute constants times
$\Vert w\Vert_\infty+\Vert w'\Vert_\infty$ since the integral kernel in (12.22) decays
exponentially at infinity and has a simple singularity at zero. These two norms
are $O(e^{-D/4}D^{-1/2})$ and $O(e^{-D/4}D^{-1})$ respectively.

Multiply (6) by $e^{-\lambda/2}$. The left side becomes twice the sum in (5)
plus the reflected expression

$$
2e^{-\lambda}\sum_{m\ge1}\frac{\chi(m)\Lambda(m)}m
             G_D(\log m+\lambda-D).
$$

The latter is $O(e^{-\lambda}(1+D^{-1/2}))$, since the positive weights
$\Lambda(m)/m$ have uniformly bounded sum on every unit interval of logarithms
by the Chebyshev bound [PNT]. Summing a Gaussian's supremum over such intervals
costs $O(1+D^{-1/2})$ by monotonicity on each side.

Real zeros contribute nonpositively on the right, since $P$ is positive on the
real axis. For every other zero put $s=1/2-|\Re\rho-1/2|$ and $t=\Im\rho$.
Then

$$
e^{-\lambda/2}|P(\rho-1/2)|\le 2\exp(-sd+Ds^2-Dt^2).
$$

The exponent decreases for $0\le s\le1/2$. For $|t|\le T$ we have $s\ge\tau$,
and for $|t|>T$ use $s\ge0$. The normalized conductor and error terms contain
$e^{-d/2+D/4}\le e^{-\tau d+D\tau^2}$ as well.

By [MV, Theorem 14.5 and Corollary 14.7], the number of zeros up to absolute
height $Y\ge4$ with multiplicities is $O(Y\log(qY))$, including both signs
and endpoints by taking twice the count at $Y+1$ for this real character.
If an upper endpoint is below four, take the count at four. Thus the low zeros cost $O(M\log(qM)e^{-\tau d+D\tau^2})$. For $|t|>T$
use the intervals $(T+jM,T+(j+1)M]$ of absolute heights, $j\ge0$. Since
$DM^2\ge1$, the Gaussian is bounded there by $e^{-DT^2-j^2}$. Summing gives
$O(M\log(qM)e^{-DT^2})$, also justifying absolute convergence in (6).
This proves (5).

## 3. Broad tests require only bounded heights

Take the parameters in part 1 of the statement and set

$$
\theta=\frac{\tau}{T^2+\tau^2},\qquad D=\theta(L-2JR).
$$

We have $0<\theta\le1$, $D\gg_B1$, $M^2=O_B(L)$ and $\lambda\ge JR$ on $d\in I$.
For each of our three characters
$\log(qM)\ll L X^g e^{-CR}$. Also

$$
-\tau d+D\tau^2\le -gL+\tau JR,\qquad
 -DT^2=-gL+2gJR.
$$

Hence if every pair passes, the right side of (5) tends to zero uniformly
for $d\in I$, taking $C=20J$ throughout. Integrating gives an upper bound $o(R)$.

For any interval of logarithms $I$, replacing $\int_I G_D(x-d)\thinspace dd$ by
$\mathbf1_I(x)$ costs $O(1+\sqrt D)$ after summing against $\Lambda(m)/m$
at $x=\log m$. Indeed the absolute error is bounded by the Gaussian tail
beyond the distance to the closer endpoint, hence by a constant times the sum
of $e^{-(x-a)^2/(8D)}$ over the two endpoints $a$. Use the unit interval
bound again. Here $1+\sqrt D=o(R)$. Inside $I$ the proper prime powers
cost $o(1)$, since $\sum_p\sum_{k\ge2}\log p/p^k$ converges.
Consequently each pair gives $\sum_{\log p\in I}w_p\chi_{ij}(p)\le o(R)$,
contradicting (4).

## 4. Resolving parity for a single pair

For part 2 use $D=e^{-4JR}$ and $T=e^{3JR}$, so $K=3J$ and $M^2\ll e^{8JR}$.
This time $\log(qM)\ll L X^\tau e^{-CR}$,
$-\tau d+D\tau^2\le-\tau L+\tau JR+1$, $DT^2=e^{2JR}$ and
$\lambda\ge L-JR-1$. Again (5) gives a uniform upper bound $o(1)$.
Integrate over $I_u$ of (3).

There are $O(e^{JR})$ boundary points of $I_u$, all in $I$, since
$u e^{-(L-JR)}\le2e^{JR}$. At distance greater than $L\sqrt D$
from these boundaries the error in replacing the smoothed indicator by
$\mathbf1_{I_u}$ has total weighted cost $O(e^{JR}e^{-L^2/16})$: extract
the factor $e^{-L^2/16}$ from each endpoint Gaussian bound in §3 and sum
the remaining Gaussian over unit log intervals. For distances at most
$L\sqrt D$ from an endpoint $a$, the integer count is
$O(1+e^a L\sqrt D)$ and each weight $\Lambda(m)/m$ is $O(Le^{-a})$.
Thus all these neighborhoods together cost at most

$$
O\left(e^{JR}\left(L e^{JR}/X+L^2\sqrt D\right)\right)=o(1).
$$

This also covers integers exactly on boundaries. Removing proper prime powers
as before gives $\sum_{\log p\in I_u}w_p\chi_{uv}(p)\le o(R)$,
contradicting (3).

Finally, by A11.5 or [ES], two factorials at indices $u<v$ have equal squareclass
if and only if $v=u+1$ is a square. Indeed $v!/u!$ would have to be a square.
In a window of diameter at most $\sqrt X$ there is at most one such duplicate
pair by square spacing. Thus at most two classes allow at most three indices,
and a single class allows at most two. Splitting any interval into pieces of
the asserted diameters proves the two counting bounds. The duplicate exception
cannot be ignored in the argument. For example $15!$ and $16!$ have the same
class and $W' _ {15}=W' _ {16}$ because multiplying by $16$ leaves all odd-prime
exponents and the squareclass unchanged. This illustrates the degeneracy only.

## Inputs checked

* B5.38, §§1–3 of [exceptional pairs](2026-12-11-exceptional-pairs.md), and A7.13,
  §5 of [digit estimates](2026-12-11-budgeted-digits.md), give the mass inputs.
  The low-zero approach in N4.70, [the zero strip](2026-12-11-weil-strip.md),
  motivates the use of (6). None of its analytic conclusions is assumed.
* [MV] Hugh L. Montgomery and Robert C. Vaughan, *Multiplicative Number Theory I.
  Classical Theory*, Cambridge University Press (2006), [DOI](https://doi.org/10.1017/CBO9780511618314).
  [§9.3, Theorem 9.13 and proof, pp. 295–297](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf#page=16),
  [§12.2, Theorem 12.13, (12.20)–(12.22), p. 410](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/16.0_pp_397_418_Explicit_formulae.pdf#page=14),
  [§14.1, Theorem 14.5 and Corollary 14.7, pp. 454–456](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/18.0_pp_452_462_Zeros.pdf#page=3).
* [ES] Paul Erdős and J. L. Selfridge, [*The product of consecutive integers
  is never a power*](https://users.renyi.hu/~p_erdos/1975-46.pdf#page=1),
  Illinois J. Math. 19 (1975), 292–301, Theorem 1, p. 292,
  [DOI](https://doi.org/10.1215/ijm/1256050816).
* [PNT] NIST Digital Library of Mathematical Functions,
  [§27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3).
  In particular $\sum_{m\le y}\Lambda(m)\ll y$ by summing the prime contributions
  for each power. This weaker bound suffices in §§2–4.
