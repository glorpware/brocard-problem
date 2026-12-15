# How far apart must small multipliers be?

**PRO-11.** For $n\ge10^9$ and a Brown index $n$, no other positive
integer $b\le n+1$ makes $1+b\thinspace n!$ a square. This removes any coprimality
condition on $b$ in that range. In fact **any two** distinct positive
multipliers giving squares have product $>n+1$, even after dividing both
by their greatest common divisor if that divisor is at most $n^3$.
The asymptotic bound in §3 raises the product threshold to $n^{2-o(1)}$.
These are unconditional AI deductions with independent AI review. They concern pairs, so a lone
fourth Brown index remains possible.

## 1. A finite theorem for general inputs

Let $n\ge10^9$ be an integer, $L=\log n$ and $F$ a positive integer with

$$
n(L-1)-3L\le\log F\le nL+3L,\qquad
 v_p(F)\ge n/(p-1)-1-4L/\log p\quad(p\le59\text{ prime}).
 \tag{12}
$$

There are no positive integers $a<b$, $ab\le n+1$, for which both

$$
x^2=1+aF,\qquad y^2=1+bF                      \tag{13}
$$

have positive integer roots.

**Proof.** We reduce to the estimates of
[Two determinants for consecutive Brown indices](2026-12-12-adjacent-determinants.md),
retaining its equation numbers (1)–(11). Set $R=ab$, $d=b-a$.
Since $(x\sqrt R)^2-(ay)^2=ad\le n$ and $x>n$, $R$ cannot be a
square. In $K=\mathbb Q(\sqrt R)$ put

$$
\gamma_\pm=\frac{a y+x\sqrt R}{\sqrt R\pm a}.
$$

These have norm one since both numerator and denominator have norm
$-ad$. They are positive. As $ay<x\sqrt R$,

$$
x/2<\gamma_\pm<2x\sqrt b/(\sqrt b-\sqrt a)\le4bx .
$$

Thus $.46nL<\log\gamma_\pm<.501nL$ by (12), using
$F<x^2\le2(n+1)F$.

The traces are $2(bx\mp ay)/d$. In fact (1) holds with
$\log d$ in place of $L$, without any assumption at the primes of $d$.
Indeed

$$
(bx-ay)(bx+ay)=d(a+b+abF).
$$

For each $p^e\parallel d$ at least $e$ powers of $p$ cancel in total
from the two fractions, counting at most $e$ per numerator. As in (1)
the reduced trace denominators measure the full denominator ideals.

Take signs $\sigma,\tau$ matching $y,x$ respectively at a prime
$p\le59$, to precision $v_p(F)$ for odd $p$ and $v_2(F)-1$ at two.
Use the plus ratio if the signs agree and the minus ratio otherwise.
Subtracting $\tau$ leaves numerator
$a(y-\sigma)+\sqrt R(x-\tau)$ over $\sqrt R\pm a$.
At every place above $p$ the valuation is at least

$$
v_p(F)-1-L/\log p\ge .99999 n/(p-1),
$$

by $ad\le n$ and $(2+5L/\log2)58/n<.00001$. This is (2).

To apply §6 of the adjacent proof, use the **upper bound** $R_0=n+1$
everywhere that $R$ bounds the radicand or the conductor, including
the cutoff $Z=2^{a'}\sqrt{\kappa R_0}/(2f)$ in (10). The character,
its actual conductor and splitting conditions are those of $K$.
This matters when $ab$ is tiny. The error after division by $f$
is bounded by $2/\sqrt{R_0}<.0001$ uniformly. The explicit units
for small $D$ are unchanged. Hence the same row of (3) applies for
the observed splitting. Sections 2–5 now use only the estimates just
verified, so (9) gives exactly the same contradiction. $\square$

## 2. Consequences and controls

For $n\ge10^9$ and integers $1\le q,r\le n^3$ with $r\mid n!$, the choice $F=q\thinspace n!/r$
satisfies (12) by the integral and valuation bounds of the adjacent
proof. This proves the opening assertion by taking $q$ to be the
common divisor and $r=1$. It also proves the following.

* If $n$ is Brown, any positive $z>x=\sqrt{n!+1}$ with
  $z^2\equiv1\bmod n!$ satisfies $z^2\ge1+(n+2)n!$. In
  [R2.2](../../ai/R2.2.md) the next prime gives a further lower bound
  on the multiplier when it is coprime to $n!$. In that case the
  combined threshold is $\max(n+2,p_+(n))$, where $p_+(n)$ is the
  least prime above $n$. Here every multiplier is tested, even $2$
  and $n+1$.
* For a Brown index $n$ there is no square $1+n!/r$ with
  $2\le r\le n+1$ dividing $n!$. Take $F=n!/r$ and $(a,b)=(1,r)$.
  More generally, if $r,s\mid n!$ are distinct and at most $n+1$,
  simultaneous squares $1+n!/r,1+n!/s$ require
  $rs/\gcd(r,s)^2>n+1$. Use $F=n!/\mathrm{lcm}(r,s)$ and reorder
  the two coefficients. The least common multiple is below $n^3$.
* At $n=4$ the pair $a=1,b=5$ gives $25,121$, so the size condition
  on $n$ cannot simply be dropped. For general $F$ the real bounds
  alone give no contradiction even at arbitrarily large $n$. For example
  $(x,y)$ from $y+x\sqrt2=(1+\sqrt2)^{2j+1}$ give $F=x^2-1$ with
  multipliers $1,2$. Consecutive positive values have bounded log gaps
  by the recurrence, so the real band in (12) contains one for every
  large $n$. At least one of the local depths must fail.

## 3. An asymptotic bound for the product

Fix $A>0$. Let $1\le a<b\le n^A$, $F=q\thinspace n!/r$ with
$1\le q,r\le n^A$, $r\mid n!$ and all parameters integral.
Set

$$
L=\log n,\quad \lambda=\log L,\quad \mu=\log\lambda,\qquad
 B=\max(1,\log(b-a)).
$$

For all sufficiently large $n$ depending only on $A$, (13) requires
$R=ab$ nonsquare and

$$
BH>10^{-3} n\thinspace\frac{\mu^4}{\lambda^2},             \tag{14}
$$

where $H$ is the log of the least norm-one unit above one in
$\mathbb Q(\sqrt R)$. In particular, with $D=\operatorname{sf}(ab)$ and narrow class number $h^+$,

$$
ab\ge D\gg_A \frac{(h^+)^2 n^2\mu^8}{L^4\lambda^4}.              \tag{15}
$$

This strengthens the scale $n/\lambda^2$ of the earlier
[one-prime estimate](2026-12-12-regulator-gap.md) in the common
range, up to the factor of at most two between the two regulator
conventions. We give no numerical onset for (14).

**Proof.** The algebra of §1 still applies, since $ad\le n^{2A}<x$.
It gives $B_++B_-\le B$ and $t_\pm=\log\gamma_\pm\sim nL/2$ uniformly.
Set

$$
c=10^{-3},\qquad T=\frac{cn\mu^4}{B\lambda^2},\qquad
 m=\lceil 16\lambda/\mu\rceil,\quad M=\lceil n/m\rceil,\quad
 N=mM,\quad P_\ast=\lfloor\sqrt m\rfloor.
$$

Assign all primes $p\le P_\ast$ as before. At every place above each
assigned prime, the available precision is at least

$$
\frac n{p-1}-2-\frac{(1+3A)L}{\log p}\ \ge\ \frac{N}{p+1}.
$$

Indeed $N<n+m$, and $2n/(p^2-1)\gg n/m\gg_A L+m$ with the
last ratio tending to infinity. The losses account for $r$ and the
norm $ad$.

Suppose $H\le T$. If an assigned ratio were a unit, let it be
$\xi^i$ with $\log\xi=H$. Again $H>.9$ and $i<n^2$. The lifting
argument in §2 of the adjacent proof uses an exponent
$E\le 4(p+1)$ and gives

$$
\frac{N\log p}{p+1}\le 4(p+1)T+\log(2i).
$$

This is impossible uniformly since $mT/n=O(\mu^3/\lambda)=o(1)$.
For the remaining ratios choose a power $\eta$ with
$s=\log\eta\in(T/2,T]$ and build the same two minors as in (4),
omitting any ratio with no assignments. Take

$$
X=\sqrt{NT/(2B)},\qquad Y=\sqrt{NB/(8T)} .
$$

Here $4XY=N$, $BX=2TY$, $m/X=o(1)$,
$Y\asymp B\lambda/\mu^2\to\infty$ and
$(t_\pm/s)/Y\gg L\lambda/\mu^2\to\infty$. These verify all conditions
for the nonvanishing proof and (5), even with $1+o(1)$ replacing
$1.035$. With $J_\ast$ as in (6), taken as the larger bound if necessary,

$$
J_\ast/M\ll 1 + m L\lambda/\mu^2,\qquad
  \log(J_\ast/M)\le(1+o(1))\lambda.
$$

Indeed $Xt_\pm/(sM)\ll mL\sqrt{n/(BT)}$ and $Y/M=o(1)$.
All limits are uniform since $1\le B\le 1+AL$.

For odd $p\le P_\ast$ use $g_p=p+1$ in (7), also valid at ramified
odd primes. Use $g_2=6$. The normalized precision is at least
$1/g_p$, so (8) gives the gain $(1/g_p-1/m)/2$ for all these
primes once $m\ge6$. Thus their total contribution is at least

$$
\frac12\sum_{p\le P_\ast}\left(\frac1{g_p}-\frac1m\right)\log p
 \ge \tfrac12\log P_\ast-O(1)
 = (1/4+o(1))\mu .
$$

For the inequality use
$\log(P_\ast!)\le P_\ast\sum_{p\le P_\ast}\log p/(p-1)$ and the convergence
of $\sum_{j\ge2}(\log j)/j^2$. The subtracted sum is at most
$P_\ast\log P_\ast/m=o(1)$.

But the same product formula as in (9) bounds that contribution by

$$
\frac{2\log N}N+\frac{\log(J_\ast/M)+1.5}{m}
       +(1+o(1))\frac m{6N}(BX+2TY)
 \ \le\ \left(\frac1{16}+\frac{16\sqrt{2c}}6+o(1)\right)\mu.
$$

The coefficient is below $1/4$, a contradiction. This proves (14).
The class number formula and Ramaré's estimate cited in §7 of the
adjacent proof give $h^+ H\le\sqrt D\log(4D)$ since the discriminant
is at most $4D$. Now $B\ll_A L$ and $\log(4D)\ll_A L$, giving (15).
$\square$

Consequently the first two distinct positive multipliers, if present,
have product $>n^{2-\epsilon}$ for each fixed $\epsilon>0$ and all
sufficiently large $n$. Indeed the complementary case puts both
multipliers below $n^2$, so one can take $A=2$ for $F=n!$.
In particular at a large Brown index, no second multiplier through
$n^{2-\epsilon}$ is possible. This still misses $(n+1)(n+2)$, where
a small explicit quadratic unit separately helps. For a fixed gap
three the product is of order $n^3$, so (15) alone does not close it.

If $n,n+3$ are both Brown indices with $n$ sufficiently large and
$u^2\mid(n+1)(n+2)(n+3)$, equation (15) with $A=4$ gives

$$
u\le\sqrt{(n+1)(n+2)(n+3)/D}
 \ll \frac{\sqrt n\thinspace(\log n)^2(\log\log n)^2}{h^+(\log\log\log n)^4} .
$$

One may replace $h^+$ here by the elementary lower bound
$2^{\omega(D)-1}$ from §6 of the adjacent proof, where $\omega$ counts
distinct prime factors. This allows a wide range of square factors. The exact square exclusions
[C5.51](../../ai/C5.51.md) use additional structure.

## 4. A finite version with small squarefree part

The finite theorem still holds under (12) if the condition $ab\le n+1$
is replaced by the three conditions

$$
b\le n^{10},\qquad b-a\le n,\qquad
      \operatorname{sf}(ab)\le n+1.                         \tag{16}
$$

This allows both multipliers to be large when their difference and
the squarefree part of their product are small.

Indeed $ad\le n^{11}<x$. The estimate $x/2<\gamma_\pm<4bx$ and
$F<x^2\le2n^{10}F$ still imply the two log bounds, since

$$
\frac12[n(L-1)-3L]-\log2>.46nL,\qquad
 \frac12(nL+13L+\log2)+10L+\log4<.501nL
$$

at $10^9$ and thereafter by division by $nL$. The trace denominators
still cost at most $\log d\le L$. Division by $\sqrt R\pm a$ can now
cost $11 L/\log p$ in valuation. The required local estimate follows
from the monotonicity of $(p-1)/\log p$ and

$$
\frac{58}{n}(2+15L/\log59)<.00001
$$

at $10^9$ and thereafter. Finally the proof of (3) uses exactly the
same cutoff $R_0=n+1$ as in §1 since it is the squarefree part that
bounds the fundamental discriminant up to the factor $\kappa$.
This proves the assertion.

A useful control is $D=1$, where the difference-of-squares argument
suffices without a regulator estimate. If the restriction on the
difference is removed, a large trace denominator can overwhelm the bound
in (9). The previous proof has no such uniform conclusion.
