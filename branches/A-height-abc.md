# Two small relative differences in a unit fiber

We use primitive unit representatives of height $H\ge2$ and two
distinct accepted assignments as in [A4.75](A-unit-constant.md).
Write $R=N/H^4$, $X=R^4/H$. The two comparisons A4.76–77 are
unconditional. From A4.78 we assume **ordinary integer abc**,
in exactly the form of
[Brocard.AbcBound](../lean/Brocard/Geometry/AbcFiniteness.lean).
All arguments here are AI-written.

### A4.76 The sign and size of the first difference

**Plain statement:** Along any sequence of such pairs with
$R,X\to\infty$, normalize as in [A4.60](A-further-height.md)
and put $d=-q$, $T=KL/R$. Then eventually

$$
0<1-\frac{d h^3 K^4}{p j^3 L^4}
 \ll \frac{hj}{KL\min(K,L)}
 \ll \frac1{X^3 T^6\min(h,j)}.                              \tag{1}
$$

**Proof idea:** Keep the separate errors when taking logarithms of
the formulas for the modulus. In a certain combination one error
can have an adverse sign, but it is negligible compared to the sum
of the two main errors. This fixes the sign as well as the size.
The height bounds for each modulus then give the last estimate.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.first_relative_difference`](../lean/drafts/UnitHeightRatio.lean) — The sign and upper bound from the exact logarithmic combination under explicit small error estimates.

**Proof.** By A4.60 and [A4.55](A-double-height.md) the signs and
size conditions hold eventually. Put $w=1+K/f^2$. The inequalities

$$
h<e/(LR),\quad 1\le j<wf/(KR),\quad
 K^2e,L^2f<R^3/X
$$

give $f>K(R-1)$, $w=1+o(1)$ and

$$
X j T^2/w<K<R/(XTh),\qquad X h T^2<L<wR/(XTj).
                                                               \tag{2}
$$

These are the same substitutions as in (3) of
[A4.74](A-height-logarithms.md). They require no bound on $H$
beyond the definitions of $X,R$. We have $ph,dj\ll T$ and
$T\gg1$ by [A4.62](A-further-height.md), so $K,L=o(R)$.

Use the errors $\alpha_i,\kappa_i,\eta_i$ of A4.74. Its exact
identity (5) writes the log of the fraction in (1) as

$$
\alpha_1-\alpha_2-\kappa_1+\kappa_2+3(\eta_1-\eta_2).
$$

Let $D=hj/(KL\min(K,L))$. This tends to zero by (2), which also
gives the last inequality in (1). Since the two arguments of
the $\kappa$ logarithms are $1+hj/(KL^2)$ and $1-hj/(K^2L)$,
we have $\kappa_1-\kappa_2\asymp D$. The elementary factor
estimates preceding (5) and immediately following it in A4.74 give

$$
|\alpha_1|+|\alpha_2|\ll 1/(R\min(K,L)^2)=o(D).
$$

Indeed $KL=RT$ and $\min(K,L)\gg X T^2\min(h,j)$.
Also $\eta_1<0<\eta_2$ and

$$
|\eta_1|+|\eta_2|\ll (K+L)/(R^2\min(K,L)^2)=o(D)
$$

using $K,L=o(R)$. This proves (1), in fact with the first upper
bound also a lower bound up to a positive constant.

### A4.77 Replacing the fourth powers by their quotients

**Plain statement:** In the same setting suppose the integers

$$
A=(hj^4-pd^2)/K,\qquad B=(jh^4-p^2d)/L
$$

are positive and $c=pd^2/(hj^4)$, $c'=p^2d/(jh^4)$ tend to zero.
Then eventually

$$
0<\left|1-\frac{d B^4 j^9}{p A^4 h^9}\right|\ll c+c'.       \tag{3}
$$

**Proof idea:** The first difference is smaller than either of the
two relative errors. If the second difference vanished, $c'/c$
would be a rational fourth power strictly below one. Its denominator
then separates it from one by enough to contradict the first bound.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.fourth_power_separation`](../lean/drafts/UnitHeightFourthSeparation.lean) — The fourth-power denominator and the lower bound for the first error if the second fraction equals one.

**Proof.** Denote the fractions in (1) and (3) by $Y$ and $Z$.
The equations defining $A,B$ give

$$
Y=Z((1-c)/(1-c'))^4 .
$$

Both $c,c'\gg T^{-5}$ since $h,j\ll T$. Equation (1) gives
$1-Y=o(T^{-6})$, which proves the upper estimate in (3).
If $Z=1$, then $Y<1$ forces $c>c'$, and

$$
\frac{c'}{c}=\frac{p j^3}{d h^3}
       =\left(\frac{B j^3}{A h^3}\right)^4 .
$$

The reduced denominator of $B j^3/(A h^3)$ is at most
$(d h^3)^{1/4}\ll T$. Thus $1-c'/c\gg1/T$ by integer separation,
giving $c-c'\gg T^{-6}$. But $1-Y\ge(c-c')/(1-c')$,
a contradiction. This proves (3).

### A4.78 An abc bound for a relative difference

**Plain statement:** Assume ordinary integer abc. If $x,y$ are
distinct positive integers and $M=\max(x,y)$, then for every
$\epsilon>0$

$$
M<K_\epsilon\big(\operatorname{rad}(xy)|x-y|\big)^{1+\epsilon} .       \tag{4}
$$

Consequently, along a sequence with $X\to\infty$, $M\le X^{O(1)}$,
and $\operatorname{rad}(xy)\le W$, we have
$\liminf \log_X(W|1-y/x|)\ge0$.

**Proof idea:** Divide by the actual gcd to get a coprime
abc triple. Clearing the gcd saves at least as much on the
difference as it costs on the larger endpoint. Taking arbitrarily
small fixed abc exponents gives the assertion about relative errors.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.relative_gap_of_abc`](../lean/drafts/UnitHeightAbcGap.lean) — The ordered endpoint bound after cancelling the gcd. GapExponent.nonneg gives the consequence for arbitrarily large logarithmic scales.

**Proof.** Use ordinary abc in the form of the project definition.
For every fixed $\epsilon>0$ there is a constant $K_\epsilon$ such
that positive pairwise coprime $a+b=c$ satisfy
$c<K_\epsilon\operatorname{rad}(abc)^{1+\epsilon}$, where
$\operatorname{rad}$ is the product of distinct prime divisors.
Enlarge the constant to at least one. Apply this with
$g=(x,y)$, $a=\min(x,y)/g$, $b=|x-y|/g$, $c=M/g$.
Then $\operatorname{rad}(abc)\le\operatorname{rad}(xy)|x-y|/g$.
Multiplication by $g$ leaves a factor $g^{-\epsilon}\le1$, proving
(4). For $M\le X^C$ we obtain

$$
W|1-y/x|\ge W|x-y|/M>
 K_\epsilon^{-1/(1+\epsilon)} X^{-C\epsilon/(1+\epsilon)} .
$$

Take the lower limit of base $X$ logarithms for fixed $\epsilon$
before letting $\epsilon$ decrease to zero. No numerical abc
constant or effectiveness is assumed.

### A4.79 A smaller two-assignment exponent under ordinary abc

**Plain statement:** Assume ordinary integer abc. For each fixed
$\epsilon>0$ and every primitive unit representative of height
$H\ge2$ admitting at least two distinct assignments,

$$
N\ll_\epsilon H^{\thinspace4+51/197+\epsilon}.
$$

Here $4+51/197=839/197$ is below $(21+\sqrt{21})/6$ of A4.75.
No explicit constant or effective cutoff is asserted.

**Proof idea:** The first relative difference (1) forces a large
entry among $h,j$ under abc. This excludes negative fourth-power
quotients. A zero would save prime factors in the same abc bound,
forcing both entries to be large, which the zero equation forbids.
Now the second relative difference (3) forces another inequality.
Combining these constraints gives the exponent.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.conditional_exponent`](../lean/drafts/UnitHeightConditional.lean) — The ordinary abc obstruction for the limiting exponents, including the zero case. Constructing HeightLimits remains a written argument.

**Proof.** Suppose there were a sequence with $H\to\infty$ and
$R\ge H^{51/197+\epsilon}$. Then $X=R^4/H\to\infty$ and

$$
\log_X R\le \frac{1}{4-1/(51/197+\epsilon)}<51/7 .
$$

By A4.60 and A4.62 we may use all the positive quantities of
A4.76. Pass to a subsequence along which the base $X$ logarithms
of $R,T,K,L,h,j,p,d$ have limits. Write $[z]=\lim\log_X z$ and set

$$
r=[R],\quad t=[T],\quad i=[h],\quad j_\ast=[j],\quad
 \alpha=\max(i,j_\ast),\quad b=\min(i,j_\ast),\quad P=[p],\quad Q=[d].
$$

These logarithms are bounded since $K,L=o(R)$,
$T=KL/R\gg1$ and $ph,dj\ll T$. These eight limits are nonnegative.
From (2) and these estimates,

$$
\begin{aligned}
  &t\ge\alpha,\qquad P\le t-i,\qquad Q\le t-j_\ast,\\
  &[K]\ge1+2t+j_\ast,\qquad [L]\ge1+2t+i,\qquad
  r\ge2+3t+\alpha+b,
 \end{aligned}
\tag{5}
$$

using $[K]+[L]=r+t$.

**First use of abc.** The endpoints of $Y$ in (1) have radical
of their product at most $W=pdhjKL$. Both endpoints are bounded
by fixed powers of $X$. By (1) and A4.78,

$$
0\le P+Q+2(i+j_\ast)-\min([K],[L])\le\alpha-1 .                \tag{6}
$$

Thus $\alpha\ge1$ and $t<(51/7-3)/3=10/7$.

**Signs and zeros.** By (2),

$$
\frac{pd^2}{K}\ll\frac{T}{X h j^3},\qquad
 \frac{p^2d}{L}\ll\frac{T}{X j h^3}.
$$

Both tend to zero since $t-1-\alpha<0$. So $A,B$ of A4.77
are nonnegative by integrality in [A4.61](A-further-height.md).
If either is zero infinitely often, restrict to those indices.
Then every prime dividing $pd$ divides $hj$ by the zero equation.
We may therefore omit $pd$ from $W$ and obtain as in (6)

$$
0\le 2(i+j_\ast)-\min([K],[L])\le2\alpha+b-1-2t\le b-1.
$$

But the zero equation requires $5b\le3(t-b)$ since both $P,Q$
are at most $t-b$. This is impossible for $b\ge1$ and $t<10/7$.
Hence $A,B\ge1$ eventually. Since the subtracted terms divided by
the respective moduli tend to zero, $c,c'$ in A4.77 tend to zero.

**Second use of abc.** The two quotient equations now give

$$
[A]=i+4j_\ast-[K]\le i+3j_\ast-1-2t,\qquad
 [B]=j_\ast+4i-[L]\le j_\ast+3i-1-2t .
$$

In particular

$$
\alpha+3b\ge1+2t,\qquad [A]+[B]\le4(\alpha+b)-2-4t.         \tag{7}
$$

Use A4.78 on the endpoints of (3) with $W=pdhjAB$.
By (5)–(7),

$$
\begin{aligned}
 [W]&\le4(\alpha+b)-2-2t,\\
 \max([c],[c'])&\le
 \max(3t-2i-6j_\ast,3t-2j_\ast-6i)=3t-2\alpha-6b .
 \end{aligned}
$$

Equation (3) thus gives $0\le t+2\alpha-2b-2$.
Together with (7) this forces $8\alpha\ge8+t$. Hence
$t\ge\alpha\ge1+t/8$, so $t\ge8/7$. Finally (5) and (7) yield

$$
r\ge2+3t+\alpha+(1+2t-\alpha)/3
   \ge3+15t/4\ge51/7 ,
$$

a contradiction. The bounded heights are covered by A4.75.
This proof does not use an announced strengthening of abc.
It leaves the minimum-height-one target open.
