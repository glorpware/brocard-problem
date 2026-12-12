# Two determinants for consecutive Brown indices

**PRO-11. Unconditional candidate with two independent AI reviews.**
If $n\ge10^9$ is an integer, at least one of $n!+1$ and $(n+1)!+1$
is nonsquare. With the published search [P2.1](../../ai/P2.1.md)
this leaves just $4,5$ as consecutive Brown indices. We did not
rerun that search. Neither the reported $10^{15}$ computation, GRH,
abc nor any announcement is used.

The idea is to let **each small prime choose one of two determinants**.
In a determinant whose columns are parameterized by $(l,j)$ we keep
$l$ and $l\log\gamma-j\log\eta$ simultaneously small. At a prime
where $\gamma$ is a sign to high precision, all columns fall into a
few groups. Within a group the entries are nearly functions of $j$
alone. This forces divisibility by a large prime power. We add the gains
at the different primes before comparing with the real and denominator
costs. Those costs also add favorably because the two denominators
share a single budget of $\log n$.

## 1. Data at a putative pair

Let $n\ge10^9$, $L=\log n$, $L_0=\log(10^9)$ and $R=n+1$. Suppose
$x^2=1+n!$, $y^2=1+R n!$ with $x,y$ positive integers. Since
$(x\sqrt R)^2-y^2=n$ and $x>n$, $R$ is nonsquare. Put
$D=\operatorname{sf}(R)$, $K=\mathbb Q(\sqrt D)$ and

$$
 \gamma_\pm=\frac{y+x\sqrt R}{\sqrt R\pm1},\qquad
 t_\pm=\log\gamma_\pm .
$$

Both ratios have norm one and are positive. As $x/2<\gamma_\pm<3x$,
the integral estimates $n(L-1)<\log(n!)\le nL$ give
$.46nL<t_\pm<.501nL$.

Let $B_\pm$ be the log norm of the denominator ideal of $\gamma_\pm$
in the maximal order. Then
$$
                        B_++B_-\le L .                         \tag{1}
$$
In fact the traces are $2(Rx\mp y)/n$. At every odd prime power
$p^e\parallel n$, at least one numerator is divisible by $p^e$, since
$R\equiv1$ and $x,y$ are signs modulo $p^e$. At $2^e\parallel n$
the same conclusion holds, since the roots are signs at least modulo
$2^{v_2(n!)-1}$, and $v_2(n!)-1\ge e$. Thus the product of the
two reduced trace denominators divides $n$. For a norm-one element,
negative valuations occur only at split primes, on one of the two
places. There its trace has precisely that negative valuation, by
adding the inverse. This proves (1).

At each prime $p\le59$ assign one sign by the following rule. Take
$a,b=\pm1$ matching $y,x$ respectively modulo $p^{v_p(n!)}$ for
odd $p$, or modulo $2^{v_2(n!)-1}$ at two. The rule uses the
factorizations of $x^2-1,y^2-1$ and the fact that their neighbors
differ by two. For $a=b$ use $\gamma_+$ and for $a=-b$ use $\gamma_-$.
Normalize all local valuations $v$ by $v(p)=1$. At **every** place
over this prime the chosen ratio satisfies

$$
 v(\gamma-b)\ \ge\ v_p(n!)-1-\frac{L}{\log p}
 \ \ge\ \frac{.99999 n}{p-1}.                                \tag{2}
$$

The first loss includes division by $\sqrt R\pm1$, of absolute norm
$n$. The second inequality follows from
$v_p(n!)\ge n/(p-1)-1-L/\log p$ and
$(2+2L/\log2)58/n<.00001$. This is where the factorial enters.

## 2. Units and parameters

Let $\Delta$ be the fundamental discriminant, $\chi$ its quadratic
character and $H$ the logarithm of the least norm-one unit above one
in $K$. Write $+$, $-$ and $0$ for split, inert and ramified primes.
If $D\le7$ then $H<5$ by the explicit units $3+2\sqrt2,2+\sqrt3,
9+4\sqrt5,5+2\sqrt6,8+3\sqrt7$ for $D=2,3,5,6,7$.

Choose a row in the table. The first column describes
$\chi(2),\chi(3),\chi(5),\chi(7)$ in that order, with omitted entries
unrestricted. When 2 is unramified and $D$ is composite or $\le7$,
use the row labeled “small” for its sign at two irrespective of the
other primes. Otherwise, when 2 is unramified, $D$ is an odd prime
above 7 and all four signs are nonzero. The last column gives parameters
for (8) below. Entries for $g$ are upper bounds, so an unused splitting
fact can be ignored.

| Signs or case | $c$ | $m_0$ | $u$ | $g_2,g_3,g_5,g_7$ |
| --- | ---: | ---: | ---: | --- |
| $++++$ | .501 | 36 | 1.4 | 2,2,4,6 |
| $+++-$ | .435 | 36 | 1.4 | 2,2,4,8 |
| $++-$ | .390 | 40 | 1.6 | 2,2,6,8 |
| $+-+$ | .300 | 44 | 1.6 | 2,4,4,8 |
| $+--$ or $+$ small | .252 | 50 | 1.8 | 2,4,6,8 |
| $-+$ | .210 | 52 | 1.4 | 6,2,6,8 |
| $--$ or $-$ small | .130 | 60 | 1.6 | 6,4,6,8 |
| $0+$ | .284 | 48 | 1.5 | 4,2,6,8 |
| $0-$ or $00$ | .180 | 56 | 1.7 | 4,4,6,8 |

We prove in §6 that
$$
                      H\le T=c\sqrt n\,L.                     \tag{3}
$$
The regulator bound uses only the quadratic class number formula,
elementary splitting and the stated character estimates. Let $\eta$
be a power of the least norm-one unit with $s=\log\eta=wT$,
$1/2<w\le1$, using exponent $\lfloor T/H\rfloor$.

**An assigned ratio cannot be a unit.** Indeed, if $\gamma$ is a
unit with an assigned $p$, write $\gamma=\xi^a$ with
$\xi=\exp H$ the least norm-one unit above one. The trace of $\xi$
is an integer at least 3, so $H>.9$ and $1\le a<n^2$.
There exists $E\le60$ with $v(\xi^E-1)>1/(p-1)$. First take $p-1$
at split primes, $p+1$ at inert primes by norm one and 2 at ramified
primes by reduction of the norm. This gives valuation at least $1/2$.
Multiply the exponent by 4 at 2 or by 3 at 3. The binomial expansion
raises the valuation past the threshold. Above it the same expansion
gives $v(z^b-1)=v(z-1)+v_p(b)$ for positive integer $b$.
As $0<|N_{K/\mathbb Q}(\xi^E-1)|<\exp(EH)$, (2) requires
$$
 \frac{.99999 n\log p}{p-1}
 \le v(\xi^{2aE}-1)\log p
 \le 60H+\log(2a)<.07n ,
$$
impossible since $.99999\log59/58>.07$. The upper bound follows from
(3) at $10^9$ and monotonicity of $L/\sqrt n$.
If a ratio has no assigned prime it needs no determinant. For every
ratio with at least one assignment, $\gamma,\eta$ are multiplicatively
independent since $\eta$ is a unit and $\gamma$ is not.

## 3. A nonzero minor with controlled real size

Use the same integers for both ratios,
$$
 m=\lfloor m_0 L/L_0\rfloor,\quad M=\lceil un/m\rceil,\quad
 N=mM,\quad X=\sqrt{NT/(2L)},\quad Y=\sqrt{NL/(8T)} .
$$
Thus $4XY=N$, $LX=2TY$, $un\le N\le1.000001un$ and
$$
 Y\ge105,\quad Y\le1.4 n^{1/4},\quad X>10^6,\quad (m+1)/X<.0001 .
$$
These follow by substitution using $.13\le c\le.501$ and
$1.4\le u\le1.8$. The upper estimates involving logarithms divided
by a power of $n$ are largest at the initial endpoint.

For a ratio with an assignment, drop its sign subscript. Consider
the matrix with rows $0\le k<M,\ 0\le e<m$ and integer columns $(l,j)$
having entries
$$
                        \binom jk(\gamma^l\eta^{-j})^e .       \tag{4}
$$
Write $[z]$ for a nearest integer. Use columns in $E_1+E_2$ with
$$
 \begin{aligned}
 E_1&=\{(l,[lt/s]):0\le l<m\},\\
 E_2&=\{(l,[lt/s]+i): |l|\le\lceil X-1/2\rceil,\
                           |i|\le\lceil Y-1/2\rceil\}.
 \end{aligned}
$$
The second set has at least $N$ points, all with distinct second
coordinates, since $t/s>.9\sqrt n>2Y+2$. The first set has $m$
distinct values of $\gamma^l\eta^{-j}$ by independence.

Here is the zero estimate, a direct version of Bugeaud and Laurent's
[Lemma 6](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=8).
A row dependence would give a nonzero polynomial
$P(J,Z)=\sum_{e\in I} Q_e(J)Z^e$ with $I\subseteq\{0,\ldots,m-1\}$
and each $Q_e$ nonzero of degree below $M$, vanishing at all the indicated
points $(j,\gamma^l\eta^{-j})$. The matrix
$((\gamma^l\eta^{-j})^e)_{(l,j)\in E_1,e\in I}$ has full column
rank by Vandermonde. Choose $|I|$ independent rows. Multiply each
entry of this square submatrix by $Q_e(J+j)$ and take its determinant.
Its leading coefficient is the previous nonzero determinant times
the product of the leading coefficients. Its degree is at most
$m(M-1)<N$. But at every $(l',j')\in E_2$ the vector
$((\gamma^{l'}\eta^{-j'})^e)_{e\in I}$ is in its kernel at $J=j'$,
a contradiction. Choose $N$ distinct columns giving a nonzero minor
$\mathcal D$ of (4). This choice is made once, before estimating it
at any place.

**Second moments.** In these columns $|l|\le X+m$ and
$|j-lt/s|\le Y+1.5$. With the sum over the chosen columns,
$$
 \left(\frac1N\sum l^2\right)^{1/2}\le\frac{1.035X}{\sqrt3},
 \qquad
 \left(\frac1N\sum (j-lt/s)^2\right)^{1/2}\le\frac{1.035Y}{\sqrt3}.
                                                               \tag{5}
$$
For each $l$ sum the squares of all allowed offsets in that unit-spaced
translated lattice. Integrating the square on each surrounding unit
interval majorizes the center square. Thus the sum is at most
$2(Y+2)^3/3$. There are at most $2X+2m+1$ possible $l$'s. Similarly
the first sum is at most $(2Y+4)2(X+m+1)^3/3$. Divide by $4XY$ and
use $1.0001(1+2/105)^3<1.035^2$ and
$(1+2/105)1.0001^3<1.035^2$.

Put $J_*=(X+m)t/s+Y+1.5+M$. We have
$$
 \frac{J_*}{M}
 \le \frac{.52m n^{1/4}}{w\sqrt{2cu}} .                        \tag{6}
$$
Indeed $Xt/(sM)\le.501m n^{1/4}/(w\sqrt{2cu})$ and
$(Y+1.5)/M<.001$. The factor multiplying $.52$ exceeds 4,000.
Consequently in each determinant term the binomials, including
negative $j$, have product at most $\prod_{k=0}^{M-1}(J_*^k/k!)^m$.
Its log is at most $NM(\log(J_*/M)+1.5)/2$, by integrating the
increasing function $z\log(eJ_*/z)$ from 0 to $M$, using
$k!\ge(k/e)^k$ with Euler's number in this inequality.

## 4. Local divisibility at every assigned prime

Fix $p\le59$ assigned to $\gamma$, and a place over $p$. Put
$\delta=1$ at unramified primes, $\delta=1/2$ at ramified primes.
At odd unramified primes let $h=(p-\chi(p))/2$, so that
$\eta^{-h}$ is a sign $\tau$ modulo the maximal ideal. At ramified
primes take $h=1$, since the norm reduces to the square. At unramified
2 take $h=1$ if split, $h=3$ if inert, and $\tau=1$.
Thus $U=\tau\eta^{-h}$ satisfies $v(U-1)\ge\delta$.

Write $j=j_0+ha$, $0\le j_0<h$. Group columns by $j_0$ and the
sign $b^l\tau^a$ from (2). There are at most $G=2h$ groups. Up to
an error of valuation at least $P=.99999 n/(p-1)$, the entries on
a group are
$$
 \binom{j_0+ha}k C^e (U^e)^a
 =\sum_{d\ge0} C^e (U^e-1)^d
             \binom{j_0+ha}k\binom ad ,
$$
where $C$ is the constant unit $b^l\tau^a\eta^{-j_0}$ on that group.
Indeed integral powers, including negative powers, preserve a congruence
between local units. The series converges for each integer $a$. The vector
on this group in the $d$th term is a scalar times evaluation of a
polynomial of degree at most $k+d$ in $a$, with integral values.
Its entries have valuation at least $\delta d$.

Expand the determinant by **rows**, writing each as an error vector
plus these vectors separately supported on the groups. One may first
truncate and then pass to the limit. Suppose a nonzero term uses $r$
ordinary rows and $N-r$ error rows. For the $r_i$ ordinary rows on
group $i$, order their degree bounds. These must be at least
$0,1,\ldots,r_i-1$ respectively, by independence in a space of
polynomials. Thus the sum of their bounds across groups is at least
$(r^2/G-r)/2$. The sum of their $k$'s is at most
$rM-r/2-r^2/(2m)$, by taking the $r$ largest indices with $m$ copies
each. At multiples of $m$ this is exact, and between multiples the
concave quadratic dominates linear interpolation.

Each term therefore has valuation at least
$$
 (N-r)P+\delta\left(\frac{r^2}{2G}+\frac{r^2}{2m}-rM\right)
 \ \ge\ (N-r)P+\frac{r^2}{2g_p}+\frac{r^2}{2m}-rM ,            \tag{7}
$$
where $g_p\ge G/\delta$ and $r^2/(2m)-rM\le0$. Use the table at
$2,3,5,7$ and $g_p=p+1$ otherwise. This includes every possible
ramified case, since then $G/\delta=4$.

Dividing by $N^2$, put $a_p=.9999/(u(p-1))\le P/N$ and
$$
 \begin{aligned}
 F_p(m)&=\max\left(0,\min_{0\le z\le1}
 \left[(1-z)a_p+\frac{z^2}{2g_p}+\frac{z^2-2z}{2m}\right]\right)\\
 &=\begin{cases}
 \max(0,(1/g_p-1/m)/2)& a_p\ge1/g_p,\\
 \max(0,a_p-(a_p+1/m)^2/(2/g_p+2/m))& a_p<1/g_p.
 \end{cases}                                                 \tag{8}
 \end{aligned}
$$
We can take the maximum with zero since all entries are integral
at this place. The minimum form proves $F_p(m)\ge F_p(m_0)$,
as $z^2-2z\le0$. Every place over this $p$ satisfies
$v(\mathcal D)\ge N^2 F_p(m_0)$.

## 5. The product formula and the contradiction

Normalize each place's contribution by its local degree divided by
two, with the factor $\log p$ at finite places using $v(p)=1$.
For a determinant term with exponents $e_i$ in column order, let
$\bar e=(m-1)/2$. The centered list has mean square $(m^2-1)/12$.
At the two real places the log contributions from the powers in (4)
are opposite for each fixed term. Bounding the determinant by $N!$
times a largest term at each place, the contributions of $\bar e$
still cancel in their mean, since the columns are fixed. The remaining
part in that mean is at most
$$
       (m/\sqrt{12})\sqrt{N\sum_i(l_i t-j_i s)^2}
       \le 1.035 Nm sY/6
$$
by Cauchy–Schwarz and (5).

At a finite prime outside the assignment the binomials are integral.
If there is any denominator, the two places are split and the
valuations of $\gamma$ are opposite. Bounding each place by its worst
term and centering as above, the total possible denominator cost is
at most $1.035 Nm B X/6$, where $B$ corresponds to this ratio
in (1). Indeed the bound for $|\sum_i(e_i-\bar e)l_i|$ is
$1.035 Nm X/6$, and the weighted sum of the absolute valuations
of $\gamma$ times $\log p$ is exactly $B$. Unassigned primes with
positive contribution can only strengthen the lower bound.

Use the product formula for the nonzero minors and add over the at
most two ratios with assignments. Each prime on the left occurs once,
at the assigned ratio, with total local weight one. By (1), (5)–(8),
after division by $N^2$ we obtain
$$
 \begin{aligned}
 \sum_{p\le59} F_p(m_0)\log p
 &\le \frac{2\log N}{N}
 +\frac{\log(.52m n^{1/4}/(w\sqrt{2cu}))+1.5}{m}
 +\frac{1.035 m}{6N}(LX+2sY)\\
 &\le .00001+
 \frac{\log(.52m_0/(w\sqrt{2cu}))+1.5}{m_0}
 +\frac{L_0(1+1/m_0)}{4m_0}\\
 &\qquad+\frac{1.035 m_0}{6}\sqrt{\frac{2c}u}
               \frac{L_0}{(10^9)^{1/4}}\frac{1+w}2 .          \tag{9}
 \end{aligned}
$$
In the second line we used $L/m\le L_0(1+1/m_0)/m_0$ and the decrease of
$(\log(.52m/(w\sqrt{2cu}))+1.5)/m$. The last term uses $LX=2TY$,
$N\ge un$ and the decrease of $L^2\exp(-L/4)$. The final upper
bound is convex in $w$, so the endpoints $1/2,1$ suffice.

Here are strict lower bounds on the left and strict upper bounds on
the final right side, in the order of §2. The opposite inequalities
contradict (9).

| Row | Left exceeds | Right below |
| ---: | ---: | ---: |
| 1 | .908 | .879 |
| 2 | .879 | .839 |
| 3 | .827 | .805 |
| 4 | .800 | .768 |
| 5 | .773 | .734 |
| 6 | .845 | .772 |
| 7 | .754 | .664 |
| 8 | .824 | .804 |
| 9 | .743 | .704 |

## 6. Proof of the regulator bounds

Let $h^+$ be the narrow class number. The ordinary real quadratic
class number formula gives
$$
                  h^+ H=\sqrt\Delta\,L(1,\chi).
$$
Indeed, if the least unit above one has norm $-1$, the narrow and
ordinary class numbers agree and $H$ is twice the ordinary regulator.
Otherwise the narrow class number is twice the ordinary one, by the
signs in the two real embeddings, and $H$ is the ordinary regulator.

Here is the elementary part of the genus bound we need. For $b$ distinct
prime divisors of $\Delta$, the products of the corresponding ramified
prime ideals give at least $2^{b-1}$ distinct narrow classes. Use all
$2^b$ subsets and note that each ideal square is generated by a positive
rational. If a subset product has totally positive generator $z$, with
product of underlying primes $d$, then $z^2/d$ is a totally positive
unit. There are just two classes of such units modulo squares of
**totally positive** units. The kernel of the subset map to narrow
classes injects into these two classes. Indeed multiplying two subsets
removes their shared ideal squares by positive rational generators,
so the map on the kernel is well-defined and multiplicative. If $z^2/d$
is a square of a totally positive unit, then $\sqrt d$ up to sign is
totally positive in $K$, impossible for a nonsquare positive rational
in a quadratic field. This proves injectivity since $d$ is squarefree.

If 2 ramifies then $\Delta=4D$, and $h^+\ge2$ except at $D=2$.
If both 2 and 3 ramify, $h^+\ge4$ except at $D=3,6$.
If 2 is unramified then $\Delta=D$ and $h^+\ge2$ for composite $D$.
The even primitive bounds of Ramaré, Corollaries 1 and 3, give
$L(1,\chi)\le\frac12\log\Delta$ and, for even conductor,
$L(1,\chi)\le\frac14\log\Delta+\frac12\log2$.
Since $\sqrt{R/n}<1.000001$ and $\log R<L+.000001$,
these prove (3) in rows 1 and 8, the $+$ small case of row 5,
and the $00$ case of row 9. Use the explicit units of §2 for $D\le7$.

### Using inert primes

We derive the other bounds. Set $q=\Delta$ and $Q$ a squarefree product
of at most two primes, at most one ramified. Write $a$ for the number of its prime factors,
$a'$ for the number not dividing $q$, $f=\prod_{p\mid Q}(1-1/p)$ and
$P=\prod_{p\mid Q}(1-\chi(p)/p)$. Let $\kappa=1$ for odd $q$, 4 for
even $q$. Then
$$
 P L(1,\chi)\le f\left(
 \tfrac12\log(\kappa R)+\log\frac{2^{a'}}{2f}
 +\sum_{p\mid Q}\frac{\log p}{p-1}+1.0001\right).               \tag{10}
$$

To prove this, the exponential cutoff at $Z>0$ has error
$$
 \left|L(1,\chi)-\sum_{j\ge1}\chi(j)e^{-j/Z}/j\right|
 \le\frac{\sqrt q}{2Z}.                                         \tag{11}
$$
Indeed the discrete Fourier coefficients of the primitive character,
with the factor $1/q$, have modulus at most $1/\sqrt q$. For
completeness, the unnormalized coefficients on the units have equal
modulus by substitution. Those at nonunits vanish by multiplying the
variable by a unit congruent to one modulo the proper reduced
denominator of the frequency on which the character is nontrivial.
Such a unit exists by primitivity. Parseval gives the value. The
coefficients are real by evenness and sum to zero since $\chi(0)=0$.
Put $z=1/(2Z)$. At frequency $1\le k<q$ the cosine sum for the
difference in (11) is
$$
         -z+\tfrac12\log(1+\sinh^2 z/\sin^2(\pi k/q)).
$$
This follows by the logarithm series with radial limits. The constant
term cancels. The remaining nonnegative terms sum to
$\log(\sinh(qz)/(q\sinh z))\le qz$, by factoring $X^q-1$ over the
roots of unity at $X=e^{-2z}$ and at 1 after removing $X-1$.
This proves (11).

Now smooth the series restricted by $\gcd(j,Q)=1$ at
$Z=2^{a'}\sqrt{\kappa R}/(2f)$. By inclusion-exclusion and (11)
at $Z/d$ for $d\mid Q$, the error is at most
$2^{a'}\sqrt q/(2Z)\le f$. Majorize the remaining character values
by 1. The smoothed positive sum is
$$
 \sum_{d\mid Q}\frac{\mu(d)}d\left(-\log(1-e^{-d/Z})\right)
 \le f\left(\log Z+\sum_{p\mid Q}\frac{\log p}{p-1}\right)
                +\frac{2^a}{2Z}.
$$
Here $0\le-\log(1-e^{-t})+\log t\le t/2$ for $t>0$, using
$2\sinh(t/2)\ge t$. The last error divided by $f$ is
$2^{a-a'}/\sqrt{\kappa R}<.0001$ in the cases used below.
This proves (10).

Divide the resulting bound for $H$ by $\sqrt n L$. Each upper bound is
largest at $10^9$ since $\log(R/n)$ and $\sqrt{R/n}$ decrease and
the additive constants are positive. The following entries are upper
bounds with room for rounding.

| Row | $Q$ | $\kappa$ | $a'$ | lower bound for $h^+$ | $H/(\sqrt n L)$ below |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 7 | 1 | 1 | 1 | .435 |
| 3 | 5 | 1 | 1 | 1 | .390 |
| 4 | 3 | 1 | 1 | 1 | .300 |
| 5, $+--$ | 15 | 1 | 2 | 1 | .252 |
| 6 | 2 | 1 | 1 | 1 | .210 |
| 7, $--$ | 6 | 1 | 2 | 1 | .130 |
| 7, $-$ small, $D>7$ | 2 | 1 | 1 | 2 | .130 |
| 9, $0-$ | 6 | 4 | 1 | 2 | .180 |

This establishes (3) and completes the contradiction.


## 7. Scope and sources

This is an informal AI proof with independent AI review. The calculation
proves an analytic exclusion starting at $10^9$. At smaller indices we
use the published computation through $10^9$, including the right endpoint
when the smaller index is $10^9-1$. Indeed the listed $4,5,7$ give
$5^2,11^2,71^2$ after adding one to their factorials. Only $4$ and $5$
are adjacent. The nonsquare $6!+1=721$ lies strictly between $26^2$
and $27^2$. No conclusion about a fourth isolated Brown index follows.
The [extension to small multipliers](2026-12-12-multiplier-determinants.md)
identifies a more general obstruction.

* B. C. Berndt and W. F. Galway (2000), [On the Brocard–Ramanujan
  Diophantine equation $n!+1=m^2$](https://doi.org/10.1023/A:1009873805276),
  *Ramanujan Journal* **4**, 41–42, p. 41 at (2), for the finite prefix.
* Y. Bugeaud and M. Laurent (1996), [Minoration effective de la distance
  $p$-adique entre puissances de nombres algébriques](https://doi.org/10.1006/jnth.1996.0152),
  *J. Number Theory* **61**, 311–342, Lemme 6, pp. 8–9 in the
  [author PDF](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=8).
  Section 3 gives its own short proof of the case needed. Compare the
  [previous one-prime bound](2026-12-12-regulator-gap.md).
  Neither their numerical logarithm theorem nor the older threshold
  [C5.77](../../ai/C5.77.md) enters the proof above.
* R. Bernardini, [Upper bounds on class numbers of real quadratic
  fields](https://arxiv.org/abs/2506.21301), eq. (1.1) in the preprint,
  [*Monatsh. Math.* (2026)](https://doi.org/10.1007/s00605-026-02202-5),
  for the ordinary class number formula. The conversion to narrow
  classes and the lower bound for $h^+$ are given in §6.
* O. Ramaré (2001), [Approximate formulae for $L(1,\chi)$](https://doi.org/10.4064/aa100-3-2),
  *Acta Arith.* **100**, 245–266, [p. 248, Corollaries 1 and 3](https://www.impan.pl/shop/publication/transaction/download/product/83550#page=4).
  The estimates (10) and (11) are derived here for the other rows.

The [evidence log](2026-12-12-complementary-evidence.md) gives the
numerical checks, pinned base and reviews. The argument does not
claim priority or formal verification.
