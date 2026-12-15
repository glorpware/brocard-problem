# Estimates for the negative exchange quotient

Take the full unit target with two accepted assignments of
[A4.54](A-double-height.md). Assume $H\ge2$, $R=N/H^4>3$ and
$H\le R^{\lambda-1}$, where $\lambda=(5+\sqrt{21})/2$.
Keep $X=R^4/H$, $F=R^{\lambda-4}$, $S=KL$, $T=S/R$ and
$w=1+K/f^2$. Assume the signs $h,p>0$, $q=-d<0$ after reducing
to positive coordinates as in [A4.60](A-further-height.md).
This AI-written argument is elementary.

### A4.74 Controlling the initial logarithms

**Plain statement:** These hypotheses force $R>512$. With the
logarithms of [A4.69](A-endpoint-height.md), we then have
$3\Delta_1\ne\theta$, $|4\Delta_0+3\Delta_1-\theta|<e^{-4s_1}$
and

$$
\begin{aligned}
 |\Delta_0-\theta+3\sigma|,\quad|\Delta_1+\theta-4\sigma|
 &< 0.75/R,\qquad \max(h,j)<R/100,\\
 s_0-\lambda s_1 &>
 (3\lambda+1)m/10+(3\lambda-1/2)\gamma-3/R.
\end{aligned}                                                     \tag{1}
$$

**Proof idea:** Each modulus controls the other one through
their product. This puts an upper bound on the smaller input
integers, strong enough to enumerate the cases up to $R=512$.
For larger ratios we keep the separate errors on the two sides
of each product identity. Some cancel when the logarithms are
combined, and integer separation rules out equality.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.small_nonunit_inputs`](../lean/drafts/UnitHeightSmallCases.lean) — The fourth-power divisibilities for hj > 1 after the size reductions. The two comparisons for hj = 1 are small_unit_inputs and small_unit_comparison.

**Size bounds.** By [A4.55](A-double-height.md),

$$
eK^2,fL^2<H/R=R^3/X\le R^2F,\quad h<e/(LR),\quad
 1\le j<f/(KR)+1/(fR)=wf/(KR).
$$

In particular $f>K(R-1)>2K$, giving $w\le10/9$ (use $f\ge3$
at $K=1$, $f\ge5$ at $K=2$). Hence

$$
K^2Lh<R^2/X,\quad KL^2j<wR^2/X,\quad
 T^3hj<wR/X^2<wR^{7/12}.                                   \tag{2}
$$

Here $X\ge R^{5-\lambda}>R^{5/24}>5/4$. We claim that $dj<T$.
At first $fd=K^2L-hj$ gives $dj<wT$. But $T<R/w^2$ by (2)
since $w^7<R^{29/12}$. Thus $Kd<KR/w<f$, giving
$dj<T-hj/(KR)+d/(fR)<T$. In particular $T>1$.

Substituting $KL=RT$ twice into (2) gives

$$
X j T^2/w<K<R/(XTh),\qquad
 X h T^2<L<wR/(XTj).                                       \tag{3}
$$

Thus $2\le K,L<8R/9$ and $L>h$. The case $K=L$ is impossible,
since $K$ would divide $uh=efL-K^2$ and therefore $h$.
Also $ep=hj+KL^2$ gives

$$
ph<T+hj/(LR)<T(1+1/(RX T^2)),                              \tag{4}
$$

using $j<T$ and (3).

**An exact cancellation.** Use the following six errors, writing
$U=\log(H/u)$, $V=\log(H/v)$, $\sigma=U-V$, $\gamma=U+V=|\sigma|$.

$$
\begin{array}{ll}
 \alpha_1=\log(NeK^2/(vu^4)),&\alpha_2=\log(NfL^2/(uv^4)),\\
 \kappa_1=\log(1+hj/(KL^2)),&\kappa_2=\log(1-hj/(K^2L)),\\
 \eta_1=\log(1-K^2/(efL)),&\eta_2=\log(1+L^2/(efK)).
\end{array}
$$

The two $\alpha$'s are negative by A4.55. Substitution in the
four logarithmic identities of A4.69 gives the exact errors

$$
\delta_K=\alpha_1-\kappa_1,\quad \delta_L=\alpha_2-\kappa_2,
 \quad\delta_h=\kappa_1+\alpha_2+\eta_1,\quad
 \delta_j=\kappa_2+\alpha_1+\eta_2 .
$$

Here only the identities from A4.69 are used, independently of
the cutoffs there. Thus, with $\Delta_0=\log(K/L)$,
$\Delta_1=\log(h/j)$, $\theta=\log(p/d)$, we have

$$
4\Delta_0+3\Delta_1-\theta
 =\alpha_1-\alpha_2-\kappa_1+\kappa_2+3(\eta_1-\eta_2).       \tag{5}
$$

In the exact products for $\alpha_1,\alpha_2$ the factors are
$(1-ve/u^2)(1-ve/u^2-K/(uv))$ and
$(1-uf/v^2)(1-uf/v^2+L/(uv))$. By A4.55

$$
ve/u^2<1/(RK^2),\quad uf/v^2<1/(RL^2),\quad
 K/(uv)<1/(R^2 K L^2),\quad L/(uv)<1/(R^2 L K^2).
$$

Also $K^2/(efL)<wK/(R^2L^2)$ and $L^2/(efK)<wL/(R^2K^2)$.
Use $|\log(1+z)|\le |z|/(1-|z|)$ throughout when $|z|<1$.
It follows from $2\le K,L<8R/9$ that
$|\alpha_i|<0.62/R$ and $|\eta_i|<0.27/R$.
For example the first bound uses
$(1/2+1/(8R))/(1-1/(4R)-1/(8R^2))<0.62$.

In particular $h=j=p=d=1$ is impossible. Indeed in this case
$|\kappa_i|<0.6/R$ since $KL^2,K^2L\ge2RT$.
Equation (5) gives $4|\Delta_0|<(0.62+1.2+1.62)/R$ because
the $\alpha$'s have like sign. But unequal integers give
$|\Delta_0|\ge1/\max(K,L)>1/R$.

**Small integer cases.** If $R\le16$, then
$T^3hj<(10/9)16^{7/12}<5.7$. Hence $dj<T<1.8$, so $d=j=1$.
By (4), $ph<T+h/6$. If $h\ge2$, then $T<1.5$ by the same cubic
bound and $5h/6<1.5$, impossible. Thus $h=1$ and $p<1.8+1/6<2$,
the excluded case.

Now take $16<R\le512$. Then $w<201/200$, $X>7/4$ and
$T^3hj<(201/200)512^{7/12}<39$. Put $J=\max(ph,dj)$.
By (4), $J<(29/28)T$, so $J^3hj<44$, giving $J\le3$.
By [A4.61](A-further-height.md) we have

$$
K\mid hj^4-pd^2,\qquad L\mid jh^4-p^2d.                    \tag{6}
$$

- Suppose $hj=1$. Then $J=2$ or $3$, and both differences
  in (6) are negative. Thus $S\le(J^3-1)^2$. On the other hand
  $T>J-1/16$ by the first inequality in (4), and (2) gives
  $S^7=R^7 T^7>T^{43}/w^{12}$. This is impossible since
  $(J-1/16)^{43}>(201/200)^{12}(J^3-1)^{14}$ for $J=2,3$.
- Otherwise $J=2$. If $h=1,j=2$, then $d=1$ and $p\le2$.
  Thus $L\mid 2-p^2$ forces $L\le2$, inconsistent with (3)
  since $T>dj=2$. If $h=2,j=1$ we have $p=1$, $d\le2$ and
  $K\mid2-d^2$, likewise impossible since $T>56/29$.
- Finally $h=j=2$ forces $p=d=1$. Both differences in (6)
  then equal $2\cdot2^4-1=31$. Since 31 is prime and $K,L\ge2$,
  we get $K=L=31$, already excluded.

**Sharper errors for $R>512$.** Now $X>18/5$, $w<201/200$, and
(3) gives $4\le K,L<0.28R$. In particular

$$
|\alpha_i|<0.13/R,\qquad |\eta_i|<0.018/R,\qquad
 |\kappa_i|<0.281/R.
$$

For the first two bounds use the same estimates as above with
the improved range for $K,L$. For the third,

$$
\frac{hj}{KL^2}<\frac1{XRT^2},\qquad
 \frac{hj}{K^2 L}<\frac{w(1+1/(RX))}{XRT^2}<\frac{0.28}R
$$

by $j<T$, (3) and (4). Hence (5) has magnitude below $0.8/R$.
This excludes $3\Delta_1=\theta$ by the same integer separation
as before. Also $T<1.01R^{7/36}$ and $\max(h,j)<1.01T$
by (2) and (4). Thus $\max(h,j)<R/100$ and
$(hj)^2<(1.01)^8 R^{7/9}<R$. This proves the estimate with
$e^{-4s_1}=(hj)^{-2}$.

We have $|\delta_K|,|\delta_L|<0.42/R$ and
$|\delta_h|,|\delta_j|<0.43/R$. Taking differences and using the
like signs of the $\alpha$'s gives errors below
$(0.13+2(0.281)+2(0.018))/R<0.75/R$ as claimed.
For the sums, put $m=\log(pd)$, $r=\log R$, $\xi=\log X$,
$t=\log T$. Thus $s_0=(r+t)/2$ and

$$
|r-2\xi-5t+m-5\gamma|<0.84/R,\qquad
 |s_1-t+m/2+2\gamma|<0.43/R .
$$

Substitution as in A4.69 costs at most
$((\lambda-1/2)0.84/5+\lambda(0.43))/R<3/R$.
Since $\lambda\xi\ge\lambda(5-\lambda)r=r$, the term
$(\lambda-3)(\lambda\xi-r)/5$ is nonnegative. This proves (1).
