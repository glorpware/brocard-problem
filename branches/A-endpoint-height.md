# An explicit height bound at the limiting exponent

For the [full unit target](A-unit-height.md) let $H=\max(|u|,|v|)$
be the height of the primitive representative, with $uv$ prime to
the modulus $N>1$. A split $ab=N$ into coprime positive integers
is accepted when $a\mid vb-u$ and $b\mid ua+v$. We study two distinct
accepted splits at $H\ge2$. This AI-written argument uses no analytic
number theory or unproved hypothesis.

Keep $R=N/H^4$, $X=R^4/H$ and put $\lambda=(5+\sqrt{21})/2$. Thus
$\lambda^2=5\lambda-1$ and $19/4<\lambda<115/24$, by squaring.
Here is a finite version of the reduction from
[A4.60–63](A-further-height.md), including the accuracy of the ratios.

### A4.69 Explicit data for the two-assignment recurrence

**Plain statement:** Suppose $R>8192$ and $X>64$. Normalize the
assignments as in [A4.54](A-double-height.md). They give exactly
the positive initial data required by [A4.67](A-exchange-integrality.md),
with the logarithms satisfying (1) of
[A4.68](A-exchange-growth.md) and

$$
s_0-\lambda s_1 \ \ge\space
 \frac{\lambda-3}{5}(\lambda\log X-\log R)
       +\tfrac32m+13\gamma-54/R .                            \tag{1}
$$

**Proof idea:** The first quotients have definite signs once both
size parameters are large. This bounds the relative errors in the
two expressions for the modulus and in the exchange equations.
Comparing their logarithms fixes the first two differences to
high accuracy, and gives a lower bound on the drop in the means.
An exact cancellation in the second difference would force the
two original moduli to coincide.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.first_drop`](../lean/drafts/UnitExchangeDrop.lean) — The inequality for the means from the errors in the logarithms of the two products.

**Proof.** In the range here [A4.52–53](A-unit-height.md) excludes
equal quotient signs. Use positive $u,v$ and the notation of A4.60,
including $S=KL$, $T=S/R$, and $q=(hj-K^2 L)/f$. By A4.55,

$$
e K^2,\ f L^2 < R^3/X,\qquad 0\le h<e/(LR),\qquad
 1\le j < f/(KR)+1/R\le 2f/(KR).
$$

Indeed $f/(KR)>1-1/R$. The zero cases $h=0$ and $q=0$ are
excluded by the first two paragraphs of the proof of A4.60. The
first uses only $R>2$ and $X>8$ along with the arithmetic in
[A4.57](A-third-exchange.md). The second gives $SX<8$.
Thus $p=(hj+KL^2)/e>0$.

**Excluding $q>0$.** In this case $hj>fq$, so $h>KRq/2$ and
$e>SR^2q/2$. This gives $K^3Lq<2R/X$, so
$KL^2/e<2L/(R^2q)<4/(RX)<1/2$. Hence
$hj\ge ep/2$, $j>LRp/2$, $f>SR^2p/4$, $KL^3p<4R/X$.
Now

$$
K^2pq/h<2Kp/R<8/X,\qquad L^2pq/j<2Lq/R<4/X.
$$

Use the algebraic divisibilities (3) of A4.60 and the common
divisor bounds there. Absorbing the first ratio into the left side of
$h\le(h,K^2)(pq+KL^4)$ gives
$Rq<4\min(K^2,p^2)L^4$. If $pq=K^4L$ this implies
$RK^3<4KL^3p<16R/X$, impossible. Otherwise the other divisibility
gives $Rp<4q^2 K^4$ in the same way. Multiplying yields
$R^2<16pqS^4<128R^2/X^2$, impossible. We may put $d=-q>0$.
The remaining hypotheses of A4.67 now follow from A4.54,
the algebraic part of A4.59 and A4.61.

**Controlling the errors.** First $fd=K^2L-hj<K^2L$ gives
$dj<2T$. Since $K,L<R^{3/2}/\sqrt X$, we have

$$
hj/e<2f/(KLR^2)<2K/R^2<2/\sqrt{RX}<1/2.
$$

Hence $ep=KL^2+hj<2KL^2$ and $ph<2T$. Consequently
$hj/(K^2 L)<4L/R^2<4/\sqrt{RX}<1/2$, so $fd>K^2 L/2$.
Using the bounds on $eK^2,fL^2$ gives

$$
K<\frac{pR}{XT^2},\qquad L<\frac{2dR}{XT^2}.
$$

Thus $K,L<4R/(XT)<8R/X<R/8$ since $T>1/2$. This puts
$hj/(K^2L),hj/(KL^2)$ below $1/(2R)$. It follows that

$$
\left|\log\frac{ep}{KL^2}\right|,\quad
 \left|\log\frac{fd}{K^2L}\right|<1/R.                       \tag{2}
$$

Also $ph<(1+1/(2R))T$, $dj<T/(1-1/R)$ by the original bounds on
$h,j$. Thus $T>99/100$. In the bound for $L$ replace 2 by
$1/(1-1/(2R))$ using the improved lower bound for $fd$. These
inequalities give

$$
K,L<2R/X<R/32.                                             \tag{3}
$$

Since $e>LR$ and $f>KR/2$, both $K^2/(efL)$ and $L^2/(efK)$
are below $1/(2R)$. Therefore

$$
\left|\log\frac{uh}{efL}\right|,\quad
 \left|\log\frac{vj}{efK}\right|<1/R.                       \tag{4}
$$

From A4.55 we have $ReK^2<vu^4/H^4$ and $RfL^2<uv^4/H^4$.
Thus $ve/u^2,uf/v^2<1/R$, and $K/(uv),L/(uv)<1/R$ as well.
The exact factorizations there give

$$
\left|\log\frac{NeK^2}{vu^4}\right|,\quad
 \left|\log\frac{NfL^2}{uv^4}\right|<6/R.                   \tag{5}
$$

For instance the first ratio is
$(1-ve/u^2)(1-ve/u^2-K/(uv))$. Both estimates use
$|\log(1+x)|\le2|x|$ for $|x|\le1/2$.

**Substitution.** Write $U=\log(H/u)$, $V=\log(H/v)$,
$\gamma=U+V$, $\sigma=U-V$, $r=\log R$, $\xi=\log X$, $t=\log T$.
Use $m=\log(pd)$ and $\theta=\log(p/d)$ as in A4.68. In particular
$m$ here denotes a logarithm. The four equations are

$$
\begin{aligned}
 \log K &= r-\xi-2t+\log p-4U-V+\delta_K,\\
 \log L &= r-\xi-2t+\log d-U-4V+\delta_L,\\
 \log h &= t-\log p-4V+\delta_h,\\
 \log j &= t-\log d-4U+\delta_j,
\end{aligned}
$$

where $|\delta_K|,|\delta_L|\le7/R$ by (2) and (5), and
$|\delta_h|,|\delta_j|\le8/R$ by (2), (4), (5). For example
$ph/T=(ep/(KL^2))(NfL^2/(uv^4))(uh/(efL))(v/H)^4$.
Adding the top two and using $KL=RT$ gives

$$
|r-2\xi-5t+m-5\gamma|\le14/R,\qquad
 |s_1-t+m/2+2\gamma|\le8/R .
$$

Thus $r-5s_1\ge2\xi+3m/2+15\gamma-54/R>7$. With $s_0=(r+t)/2$
we obtain

$$
\left|s_0-\lambda s_1-
 \frac{\lambda-3}{5}(\lambda\xi-r)
 -\frac{3\lambda+1}{10}m-(3\lambda-1/2)\gamma\right|\le54/R,
$$

since $(\lambda-1/2)14/5+8\lambda<54$. This proves (1).

Subtracting instead gives errors at most $14/R$ and $16/R$ in the
first two conditions of A4.68. Therefore

$$
|4\Delta_0+3\Delta_1-\theta|\le104/R<e^{-4s_1}
$$

since $s_1\ge0$, $r-5s_1>7$ and $e^7>104$. If $3\Delta_1=\theta$, then $|\log(K/L)|\le26/R$.
For unequal integers $K,L$ this logarithm has magnitude at least
$1/\max(K,L)>32/R$ by (3), so $K=L$. But then $K\mid h$ from
$uh=efL-K^2$ and $(K,u)=1$, whereas $0<h<2T=2K^2/R<K$.
This proves all the required initial estimates.

### A4.70 A two-assignment bound with a specified constant

**Plain statement:** At every primitive unit representative of height
$H\ge2$ with two distinct accepted assignments,

$$
N<2H^{(21+\sqrt{21})/6}.
$$

The exponent is smaller than $695/163$ in A4.66. For smaller heights
the constant-one bound in A4.59 can give a smaller upper bound.

**Proof idea:** A violation and the previous constant-one bound
would force both parameters above the cutoffs in A4.69. The first
two logarithmic means would then decrease too quickly. A4.67
allows the use of A4.68 at every depth, ruling this out.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.two_assignment_bound`](../lean/drafts/UnitHeightEndpoint.lean) — The cutoffs, explicit constant and exponent, assuming the estimate in A4.59 and the logarithmic data and upper bound in A4.68–69.

**Proof.** We have $(21+\sqrt{21})/6=4+1/(\lambda-1)$ and
$\lambda(\lambda-1)=4\lambda-1$. Suppose
$R\ge2H^{1/(\lambda-1)}$. By [A4.59](A-third-exchange.md),

$$
R^{7/2}<H\le (R/2)^{\lambda-1},\qquad
 R^{\lambda-9/2}>2^{\lambda-1}.
$$

Since $\lambda<115/24$, we have
$\lambda-1>13(\lambda-9/2)$, giving $R>2^{13}=8192$.
Then $X\ge 2^{\lambda-1}R^{5-\lambda}>2^{64-12\lambda}>64$.
Also $\lambda\log X-\log R\ge(4\lambda-1)\log2$. As
$\log2>2/3$ by integrating $1/x$ above its tangent at $3/2$,

$$
\frac{\lambda-3}{5}(4\lambda-1)\log2-\frac{54}R
 \gt\frac{7}{20}\cdot18\cdot\frac23-\frac{54}{8192}>4.
$$

A4.69 contradicts A4.68, with integrality supplied by A4.67.
The exponent comparison follows by squaring
$\sqrt{21}<747/163$, since $747^2-21\cdot163^2=60$.

This is a restriction on height at multiplicity two. It neither
asserts sharpness nor applies to the original target of height one.
