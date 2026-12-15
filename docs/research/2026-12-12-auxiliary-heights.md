# Can another auxiliary number improve the determinant argument?

**PRO-11.** Unconditional AI deductions with two independent AI reviews. This note refines
[the multiplier estimate (14)](2026-12-12-multiplier-determinants.md)
and identifies the exact saving from taking roots **modulo units**.
The lower bound below concerns a two-dimensional height calculation.
It does not rule out other ways of estimating a determinant.

## 1. Which auxiliary numbers can give small area?

Let $K$ be a real quadratic field, with a chosen real embedding.
Let $\xi>1$ generate its positive norm-one units and $H=\log\xi$.
For each split prime $p$ choose one place, using the same choices
throughout. For a positive norm-one element $\gamma\in K$, let
$a_p$ be its integer valuation at that place. Its valuation at the
other place is $-a_p$, and at nonsplit primes the valuation vanishes.
Write $B_\gamma=\sum_p|a_p|\log p$ for the log norm of the denominator
ideal. Assume $t=\log\gamma>0$. For an independent positive norm-one
$\eta$, with coordinates $b_p$ and $s=\log\eta$, set

$$
\mathcal A(\gamma,\eta)=\sum_p|t b_p-s a_p|\log p .
$$

Independence throughout means multiplicative independence. Each summand
is the area from the real coordinate and one finite coordinate.

If the two finite vectors are linearly independent, then

$$
\mathcal A(\gamma,\eta) \ge \frac{t\log2\log3}{B_\gamma}.       \tag{17}
$$

Indeed choose $p,q$ with $|a_p b_q-a_q b_p|\ge1$. Multiply by
$t\log p\log q$, insert and subtract $s a_p a_q$ inside the determinant
after multiplying by $t$, and use the triangle inequality. If $\gamma$
is a unit the area is instead at least $t\log2$, since $\eta$ cannot
also be a unit.

Suppose $\gamma$ is a nonunit. The finite vectors realized by positive
norm-one elements on the rational line through $(a_p)$ form a cyclic
group. Indeed projection on any nonzero coordinate of the line embeds
that group into $\mathbb Z$. Take $\alpha$ realizing the generator
oriented towards $(a_p)$. Write

$$
\gamma=\alpha^h\xi^e,\qquad h\ge1,\qquad
 d=\gcd(h,e),\qquad B' _ \gamma=\frac{d}{h} B_\gamma .
$$

Here $h$ is the greatest exponent for which $\gamma$ is a power modulo
positive norm-one units. Replacing $\alpha$ by a unit multiple in this
group changes $e$ by a multiple of $h$. In particular $d$ is intrinsic
and is the largest exponent of an actual power in this group. We have
$h\le B_\gamma/\log2$, $B' _ \gamma\ge d\log2$. For all $\eta$ with
proportional finite vectors write $\eta=\alpha^q\xi^j$. Then

$$
\mathcal A(\gamma,\eta)
     =\frac{B_\gamma}{h}|h j-e q|H .
$$

The minimum for independent $\eta$ in this family is exactly $B' _ \gamma H$
by Bézout. The choice $\eta=\xi$ alone would give $B_\gamma H$.
Here is a concrete check in $\mathbb Q(\sqrt2)$. Take
$\xi=3+2\sqrt2$ and $\alpha=(11+6\sqrt2)/7$, both positive of
norm one. The former is the least such unit above one because the
ring is $\mathbb Z[\sqrt2]$ and $x^2-2y^2=1$ allows no integer $x=2$.
The trace $22/7$ puts the sole nonzero coordinate of $\alpha$ at
7 with absolute value one. Thus $\gamma=\alpha^h\xi$ and
$\eta=\alpha$ have area $H\log7$, against $hH\log7$ for $\eta=\xi$.
The choice $\eta=(27+10\sqrt2)/23$ has trace $54/23$, giving
independent finite vectors instead. These examples test the two
cases of the area argument and impose no factorial assumption.

## 2. A necessary height bound with the smaller denominators

Use the hypotheses and variables of
[the multiplier proof, §3](2026-12-12-multiplier-determinants.md).
Fix $A>0$, take positive integers $a<b\le n^A$, $F=q_0 n!/r_0$ with
positive integers $q_0,r_0\le n^A$, $r_0\mid n!$, and suppose
$x^2=1+aF$, $y^2=1+bF$ with positive integer roots. For large $n$,
$R=ab$ is nonsquare, $K=\mathbb Q(\sqrt R)$ and

$$
\gamma_\pm=(a y+x\sqrt R)/(\sqrt R\pm a),\qquad
 \widetilde B=\max(1,B' _ {\gamma_+}+B' _ {\gamma_-}),
$$

where a unit contributes zero to $\widetilde B$ before the maximum.
Set $L=\log n$, $\lambda=\log L$, $\mu=\log\lambda$. We claim that
uniformly for sufficiently large $n$,

$$
\widetilde B H>10^{-3}n\mu^4/\lambda^2.               \tag{18}
$$

Since $B_{\gamma_+}+B_{\gamma_-}\le\log(b-a)$ by the trace identity, this
includes (14) and can increase its lower bound for $H$.

**Proof.** Follow the original argument under the contrary assumption
$H\le T=c n\mu^4/(\widetilde B\lambda^2)$ with $c=10^{-3}$. Its
parameters are

$$
m=\lceil16\lambda/\mu\rceil,\quad M=\lceil n/m\rceil,\quad
 N=mM,\quad P_\ast=\lfloor\sqrt m\rfloor,\quad
 X=\sqrt{NT/(2\widetilde B)},\quad Y=\sqrt{N\widetilde B/(8T)} .
$$

The prime assignments through $P_\ast$, the lower precision $N/(p+1)$
and the exclusion of any assigned unit in the multiplier proof only
use $T\le c n\mu^4/\lambda^2$ for the regulator. They still apply.
We have $1\le\widetilde B\ll_A L$ and $t_\pm\sim nL/2$ uniformly.

For each ratio receiving an assignment use $h,d,e,\alpha$ of §1
separately. Choose the largest integer $u\le T/H$ congruent to
$1\bmod h$. Thus $U=uH$ satisfies $T/(h+1)< U\le T$. Choose $q,j_0$
with

$$
h j_0-e q=d u,\qquad \gcd(q,h)=1 .
$$

Indeed $q$ is prescribed modulo $h/d$ by the reduced equation and
is coprime to that modulus. For any remaining primes dividing $h$ but
not $h/d$ impose $q\equiv1$ at those primes. The Chinese remainder
theorem gives the choice, also when $h/d=1$.
Now $\eta=\alpha^q\xi^{j_0}$ is independent of $\gamma$ and
$\eta^h=\gamma^q\xi^{du}$. In particular $\eta$ is a local unit at
every assigned prime. No lower bound for $\log\eta$ is needed.

Use the entries $\binom jk(\gamma^l\eta^{-j})^i$ of
[the adjacent argument, (4)](2026-12-12-adjacent-determinants.md)
with $0\le k<M,\ 0\le i<m$. Use the coordinates

$$
z=hl-qj,\qquad j\equiv-q^{-1}z\pmod h,
 \qquad
 \log(\gamma^l\eta^{-j})=(zt-jdU)/h .
$$

For $h=1$ the congruence imposes no condition. The finite vector
of the column base is $(z a_p/h) _ p$. This exact cancellation at finite
places is the reason for using the congruence.

For each integer $z$ choose $J_z$ nearest to $zt/(dU)$ in the
indicated congruence class. Use columns in the sum of two sets in
$(z,j)$ coordinates,

$$
E_1=\lbrace(z,J_z):0\le z<m\rbrace,\qquad
 E_2=\lbrace(z,J_z+hv): |z|\le\lceil dX-1/2\rceil,\space
                         |v|\le\lceil Y/d-1/2\rceil\rbrace.
$$

Both $z,v$ are integers. This change back to $(l,j)$ is additive
on the congruence lattice. Here $h\ll_A L$ and

$$
dX\gg_A n\mu^2/(L\lambda),\qquad
 Y/d\gg\lambda/\mu^2\to\infty,\qquad
 \frac{t}{h U Y}\gg_A\frac{L\lambda}{h\mu^2}\to\infty .
$$

The middle estimate uses $\widetilde B\ge d\log2$. Thus the second
set has at least $4(dX)(Y/d)=N$ points with distinct $j$, since
successive centers differ by $t/(dU)\gg hY/d$ with ratio tending
to infinity. The first set has $m$ distinct column bases by
independence. The nonvanishing proof of §3 of the adjacent argument
now applies without change.

Choose a nonzero minor. For its $N$ columns the root mean squares of
$z$ and of $(j-zt/(dU))/h$ are bounded respectively by

$$
(1+o(1))\thinspace dX/\sqrt3,\qquad(1+o(1))\thinspace Y/(d\sqrt3).
$$

Indeed $|z|\le dX+m$ and the other coordinate has absolute value
at most $Y/d+3/2$ and lies on a translated unit lattice for each $z$.
Integrating the squares over surrounding unit intervals as in (5)
gives the bounds since $m/(dX)=o(1)$ and $d/Y=o(1)$.
A bound for $|j|+M$ is

$$
J_\ast=(dX+m)t/(dU)+h(Y/d+3/2)+M .
$$

Consequently $J_\ast/M\ll_A1+m L\lambda(h+1)/\mu^2$ by substitution,
and $\log(J_\ast/M)\le(2+o(1))\lambda$. Take the larger bound if two
minors are needed.

The local grouping in §4 of the adjacent argument uses its own
residue period, unrelated to the index $h$ in this note. It needs only that
$\eta$ has norm one and is a local unit at the assigned places.
It uses $j$ as the polynomial variable up to an affine change,
irrespective of the lattice restriction. Thus (7)–(8) and the lower
prime sum of the multiplier proof still give $(1/4+o(1))\mu$ after
division by $N^2$. The new real root mean square costs at most
$(1+o(1))UY/\sqrt3$ per minor. The finite cost uses
$B_\gamma/h$ times the root mean square of $z$, at most
$(1+o(1)) B' _ \gamma X/\sqrt3$. Centering the exponents and applying
the product formula as in §5 there gives the upper bound

$$
\frac{2\log N}N+\frac{\log(J_\ast/M)+1.5}{m}
   +(1+o(1))\frac m{6N}(\widetilde B X+2TY)
 \le \left(\frac18+\frac{16\sqrt{2c}}6+o(1)\right)\mu .
$$

Even with the doubled logarithmic allowance the coefficient is below
$1/4$, since $1/500<(3/64)^2$. This proves (18).

## 3. What changing the auxiliary element cannot save

For either ratio in §2, independent finite vectors imply
$\mathcal A\gg_A n$ by (17), and a unit ratio implies
$\mathcal A\gg nL$. For two nonunit ratios with proportional finite
vectors for their respective auxiliary choices, their total area is at
least $(B' _ {\gamma_+}+B' _ {\gamma_-})H\ge(\log2)\widetilde B H$.
Thus **every** pair of independent auxiliary choices, one for each
ratio in its own two-element calculation, has total area
$\gg_A n\mu^4/\lambda^2$. If $H\ge n$ the lower bound is $\gg_A n$
already from §1. The statement concerns the sum. It does not give the same bound for each
individual area or bound the actual size of a minor from below. Cancellation within determinants or other local gains
could escape this limitation.

## 4. A consequence for multipliers one above a power

Take $a=1$, $b=R$, $F=n!$, $n+1\le R\le n^A$ with $A>1$ fixed.
For the two trace denominators $d_\pm$ in lowest terms, write each
$d_\sigma>1$ as $r_\sigma^{c_\sigma}$ with $c_\sigma$ maximal and
$r_\sigma,c_\sigma$ positive integers. Set $r_\sigma=1$ when $d_\sigma=1$.
Then for all sufficiently large $n$ a pair of squares requires

$$
\sqrt{\operatorname{sf}(R)}\thinspace\log(4\operatorname{sf}(R))\thinspace
 \max(1,\log(r_+ r_-)) >
       \frac{n\mu^4}{12000\lambda^2}.                          \tag{19}
$$

To see this take a nonunit ratio $\gamma$ and suppress its sign.
The trace denominator has valuation $|a_p|$ at every split prime, so
$c_\sigma$ is the gcd of their nonzero absolute values. Form the
fractional ideal with valuations $a_p/c_\sigma,-a_p/c_\sigma$ there,
zero elsewhere. Its $c_\sigma$-th power is $(\gamma)$. Its order $k$
in the narrow class group thus divides both $c_\sigma$ and the narrow
class number $h^+$. A totally positive generator of its $k$-th power
has norm one, because the ideal has norm one. Hence $h\ge c_\sigma/k$
in §1. Also $d\le12$ by [C5.67](2026-12-12-full-exponent.md), since
$\log R\le A\log n\le\sqrt n/45$ eventually. Thus
$B' _ \gamma\le 12h^+\log r_\sigma$.
Combining (18) with
$h^+H\le\sqrt{\operatorname{sf}(R)}\log(4\operatorname{sf}(R))$
as in [the multiplier proof, §3](2026-12-12-multiplier-determinants.md)
proves (19), including the cases with unit ratios.

For example, fix any odd integer $c>1$ and any $\epsilon>0$. At a
sufficiently large Brown index $n$, **no** integer $k\ge1$ with

$$
n+1\le R=1+c^k\le n^2/(\log n)^{2+\epsilon}
$$

can give another square $1+Rn!$. Indeed all primes dividing $c$ are
odd and at most $n$. At $p\mid c$ the trace numerators
$2(Rx\mp y)$ cannot both vanish modulo $p$ since $x,y$ are signs
there. Their product is divisible by $R-1$ by the trace identity.
So exactly one denominator receives the whole $p$-power, and
$r_+r_-\le c$. The left side of (19) is then
$O_c(n/(\log n)^{\epsilon/2})$, too small.
This is a restriction on a second square. It does not demand that a
Brown index provide such a multiplier.

## 5. One fixed prime removes the parity restriction

There is a stronger consequence for a single prescribed ratio. Use
the hypotheses of §2 and let $\gamma$ be **the ratio assigned at 2**
by the sign rule of the multiplier proof. Write $B_\ast=\max(1,B' _ \gamma)$
with the same convention for units. For sufficiently large $n$ we have

$$
H B_\ast>10^{-6} n/\lambda^2.                            \tag{20}
$$

This drops the factor $\mu^4$ but does not charge the other ratio.

Suppose otherwise. In §2 use

$$
c=10^{-6},\qquad T=\frac{cn}{B_\ast\lambda^2},\qquad
 m=\lceil128\lambda\rceil,\quad M=\lceil n/m\rceil,\quad N=mM.
$$

Use only the determinant assigned at 2. At this prime the precision is
$n-O_A(L)\ge N/3$ by the same sign calculation. A unit is impossible
by the lifting bound in the multiplier proof since $T=o(n)$.
Take $X,Y$ as before with $B_\ast$ instead of $\widetilde B$ and the new
$T$. Keep the same congruence choice. Here

$$
dX\gg_A n/(L\lambda),\qquad
 Y/d\gg\lambda,\qquad
 \frac{t}{h U Y}\gg_A\frac{L\lambda}{h}\to\infty .
$$

Thus the nonzero minor and its two mean square estimates remain valid.
Also $J_\ast/M\ll_A1+m L\lambda(h+1)$, giving the same upper estimate
$(2+o(1))\lambda$ for its logarithm. In (7) of the adjacent proof
choose $g_2=6$. The normalized precision is at least $1/6$, so by (8)
the local gain is at least
$(1/6-1/m)\log(2)/2$. The upper bound from §2, still allowing
the cost of two minors, is at most

$$
1/64+128\sqrt{2c}/6+o(1)<1/20
$$

eventually, using $\sqrt2<3/2$. This contradicts $\log2/12>1/20$
(for example integrate $1/x$ on $[1,2]$ using the tangent at $3/2$).
This proves (20).

Return to $a=1$, $F=n!$, $b=R\in[n+1,n^A]$. If
$R-1=2^j c^k$ for nonnegative integers $j,k$ and a positive odd
integer $c$ with all its prime factors at most $n$, then

$$
\sqrt{\operatorname{sf}(R)}\thinspace\log(4\operatorname{sf}(R))\thinspace
 \max(1,\log c)>\frac{n}{12\cdot10^6\lambda^2}.                \tag{21}
$$

Indeed the assigned ratio is a local unit at 2, so its trace denominator
is odd. For $k>0$ the odd prime powers are allocated whole as in §4.
Thus this denominator is 1 or a $k$-th power whose $k$-th root divides
$c$. For $k=0$ it is 1. Its primitive base is at most $c$ in every
case. The single-ratio estimate of §4 then gives
$B_\ast\le12h^+\max(1,\log c)$. The same class number bound proves (21).

In particular for **any fixed positive odd $c$** and $\epsilon>0$,
a sufficiently large Brown index $n$ admits no second square with
multiplier

$$
n+1\le 1+2^j c^k\le n^2/(\log n)^{2+\epsilon}.
$$

This includes $1+b^k$ for every fixed integer $b\ge2$ by separating
its power of two. It is an eventual exclusion, without an effective
starting point.

## 6. Three distinct small primes and arbitrary exponents

In fact let $\epsilon>0$ be fixed and $\delta=\min(1,\epsilon/16)$.
At every sufficiently large Brown index $n$, no integer multiplier

$$
n+1\le R\le n^2/(\log n)^{2+\epsilon}
$$

gives a square $1+Rn!$ if $R-1$ has at most three distinct prime
factors and each is at most $(\log n)^\delta$. In particular this
allows **arbitrary** powers of any three fixed primes. They need not
include 2.

We first make the single-prime estimate uniform. Under the hypotheses
of §2 let $p\le L$ be any prime, $P=p+1$, and take the ratio assigned
at $p$. With $B_\ast=\max(1,B' _ \gamma)$ we claim

$$
HB_\ast>\frac{10^{-6} n}{P^4\lambda^2}.            \tag{22}
$$

Assume the contrary and use

$$
T=\frac{10^{-6}n}{P^4 B_\ast\lambda^2},\qquad
 m=\lceil128P\lambda\rceil,\quad M=\lceil n/m\rceil,\quad N=mM .
$$

The precision is at least $n/(p-1)-O_A(L)\ge N/P$ uniformly, since
$2n/(p^2-1)\gg n/L^2$ dominates $O_A(L+m)$. For an assigned unit
the lifting argument would require
$(N/P)\log p\le4P T+O_A(L)=o(n/P)$, an impossibility.

Take the same lattice as in §5 with this $T$ and $B_\ast$. Now

$$
dX\gg_A n/(P^2 L\lambda),\qquad Y/d\gg P^2\lambda,\qquad
 \frac{t}{hUY}\gg_A\frac{P^2L\lambda}{h}.
$$

Thus the nonvanishing and second moment estimates still hold
uniformly, since $m/(dX)=o(1)$ and $h\ll_A L$. The binomial estimate
has

$$
J_\ast/M\ll_A 1+mP^2 L\lambda(h+1),\qquad
 \log(J_\ast/M)\le(5+o(1))\lambda
$$

by $P\le L+1$. Choose $g_p=2P$, valid for every splitting type.
Multiply both sides of the comparison of §5 by $P$. The local lower
bound from (8) becomes

$$
(1/4-P/(2m))\log p>1/8
$$

eventually. The product formula, using the upper estimate of §2 with
$B_\ast$ in place of $\widetilde B$, gives at most

$$
5/128+128\sqrt{2\cdot10^{-6}}/6+o(1)<1/8 ,
$$

since $P\log N/N=o(1)$. This proves (22).

Return to $a=1$, $F=n!$, $b=R$ as in the statement of this section.
The reduced trace denominators divide $R-1$ and have disjoint prime
supports. Indeed at each prime of $R-1$ the assigned ratio is a
local unit by the precision estimate. One denominator therefore has
at most one distinct prime factor. If either denominator is nontrivial,
choose the smaller support, breaking a tie arbitrarily, and let $p$
be a prime dividing the **other** denominator. The assigned ratio
at this prime must be the one with smaller or equal support.
If both denominators equal one, take $p=2$. In either case
$P\ll L^\delta$ and the assigned ratio's primitive denominator base is
1 or a prime at most $L^\delta$. By §4 we get $B_\ast\ll h^+\lambda$.
The class number bound therefore gives

$$
HB_\ast\ll \sqrt R\log(4R)\lambda\ll n\lambda/L^{\epsilon/2}.
$$

This contradicts (22), since
$\lambda^3 L^{4\delta-\epsilon/2}\to0$. The limit is uniform in
the prime choices and their exponents. The restriction on $R-1$ is
essential to this deduction, as four primes might split two against
two with unrelated exponents on both sides.

## Sources and checks

The proof takes the sign rule, determinant estimates and unit lifting
from [C5.82–90](../../branches/C-adjacent-determinants.md). The bound on
$d$ in §§4–6 uses the unconditional [C5.67](../../ai/C5.67.md).
For the narrow class number calculation see
[§6 of the adjacent proof](2026-12-12-adjacent-determinants.md#6-proof-of-the-regulator-bounds)
and the following sources.

* R. Bernardini (2026), [Upper bounds on class numbers of real quadratic
  fields](https://arxiv.org/abs/2506.21301), eq. (1.1),
  [*Monatsh. Math.*](https://doi.org/10.1007/s00605-026-02202-5).
* O. Ramaré (2001), [Approximate formulae for](https://doi.org/10.4064/aa100-3-2) $L(1,\chi)$,
  *Acta Arith.* **100**, 245–266, Corollary 1, p. 248.

All comparisons here are analytic or exact rational inequalities.
No additional finite search or Lean verification is claimed. See the
[review record](2026-12-12-complementary-evidence.md).
