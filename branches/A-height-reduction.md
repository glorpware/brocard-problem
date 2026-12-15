# Checking the full range of the two-assignment exponent

Use the full unit targets of [A4.52](A-unit-height.md), with primitive
representative of height $H\ge2$ and modulus $N>1$. Throughout this
note suppose two distinct assignments are accepted and

$$
N\ge H^{(21+\sqrt{21})/6}.
$$

The aim is to extract the sign and size conditions for the integer
recursion, down to the smallest possible heights. This argument is
AI-written and uses no analytic hypotheses.

Put $\lambda=(5+\sqrt{21})/2$, $\beta=\lambda-4<19/24$,
$R=N/H^4$, $X=R^4/H$ and $F=R^\beta$. Since
$(21+\sqrt{21})/6=4+1/(\lambda-1)$ we have

$$
R>1,\quad H\le R^{\lambda-1}<R^{19/5},\quad
 X\ge R^{5-\lambda}>R^{5/24},\quad XF\ge R.
$$

By [A4.53–55](A-double-height.md) normalize the signs as there.
We use $K,L,e,f,u,v>0$, $(K,uve)=(L,uvf)=1$, $u\ne v$ and

$$
\begin{aligned}
 uh&=efL-K^2,& vj&=efK+L^2,\\
 ep&=hj+KL^2,& fq&=hj-K^2L,\\
 R eK^2&<\min(v,u-1),& R fL^2&<\min(u,v-1).
\end{aligned}                                                   \tag{1}
$$

Thus $eK^2,fL^2<H/R\le R^2 F$ and $h\ge0$. Set
$S=KL$, $T=S/R$ and $w=1+K/f^2$. The first line gives

$$
h<e/(LR),\qquad 1\le j<f/(KR)+1/(fR)=wf/(KR).              \tag{2}
$$

### A4.73 Reducing to a negative quotient

**Plain statement:** Under the proposed violation, $h,p$ are
positive, $S>1$, $R>3$ and $q<0$.

**Proof idea:** The zero case for the first quotient still gives
an equality between a cube and a fifth power. The cases $KL=1$
and $R\le3$ reduce to small integer comparisons. A positive
second quotient would make two products small. The two congruences
modulo $h$ and $j$ require at least one of them to be large.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.positive_quotient_impossible`](../lean/drafts/UnitHeightPositiveQuotient.lean) — The three final alternatives after the common divisor estimates, with the small zero-quotient comparison in small_zero_quotient.

**The first zero.** If $h=0$, the arithmetic from
[A4.57](A-third-exchange.md) gives
$e=1$, $f=r^2$, $L=g^2$, $K=rg$ and $j=gz$ with

$$
vz=r^3+g^3,\quad Rzr^2g^4<r^3+g^3-z,\quad
 (z,g)=1,\quad r\mid z^3-g^5 .
$$

Here $r>g$ as in A4.57. Also $Xr^2g^4<R^3$ by (1).
For $g=1$ we have $z<r/R$, hence $z^3<r/X<r$.
For $g\ge2$ we have $z<2r/(Rg^4)$, hence
$1\le z^3<8r/(Xg^{16})<r$. This forces $g^5<r$ as well.
The congruence gives $z=g=1$ and the progression argument at
the end of A4.57 excludes this. Thus $h,p\ge1$. In particular

$$
K^2 L h< R F,\qquad K L^2 j < w R F .                       \tag{3}
$$

**Unit quotients.** If $S=1$, then $q\ge0$. For $q=0$,
$h=j=1$, $e=2$ and $u=2f-1$, $v=2f+1$, with $f\ge2$ and
$R<2-1/f$. Therefore $2f+1<(2-1/f)^{19/5}<16$.
For $2\le f\le7$ direct substitution gives
$(2f+1)^5 f^{19}>(2f-1)^{19}$, a contradiction. If $q>0$,
the proof of [A4.59](A-third-exchange.md) for $S=1$ works since
$h<e/R<RF<R^2$. Explicitly, $0<pq<hj/R^2<j$ and $j\mid pq-1$.
This forces $p=q=1$, $h\mid2$ and $h=1$ would give $e>v$.
For $h=2$ we have $u=2j^2-1$, $v=4j$ and $R<4j/(2j+1)$.
Then $H<16$, so $j\le2$. At $j=1$ we have $u=1$, and at $j=2$
we would have $8\le H<(8/5)^4$, both impossible.

**The smallest range.** Suppose $S>1$ and $R\le3$.
Since $RF<3^{43/24}<36/5$, (3) gives $K\le2$.

- If $K=2$ then $L=1$ and $4<RF<R^2$ by (3), so $R>2$.
  By (2), $f\ge4$ since $f/2+1/f\le11/6$ for $1\le f\le3$.
  We have $h<2$. If $q>0$, then $hj>fq$ implies $h>KRq/w$, so
  $K^3Lq<wF$, impossible since $w\le9/8$ and $F<3$.
  If $q<0$, $f\le4-hj\le3$. If $q=0$, $hj=4$ but $j$ is
  odd by $vj=2ef+1$.
- Let $K=1$, $L\ge2$. If $f=1$, $R<2$ and $4\le L^2<R^2 F<8$,
  so $L=2$ and $R>8/5$. We have $j=1$ and $Re<v=e+4$,
  so $e\le6$ and $h=1$. Then $e\mid5$ and $e>LR$ force $e=5$
  and $u=v=9$.
- If $K=1$ and $f\ge2$, $w\le5/4$ gives $L^2<9$, so $L=2$.
  Hence $R>2$ since $R^2 F>4f\ge8$. Here $j=1$, by (2)
  for $f=2$ and by (3) with $w\le10/9$ for $f\ge3$.
  Also $h<18/5$. Thus $fq=h-2$ has magnitude below $f$,
  forcing $h=2$ and $e\mid6$. This contradicts $e>2LR$.

**Larger ratios.** Henceforth $R>3$. By (2), $f>K(R-1)>2K$.
For $K=1$ we have $f\ge3$, for $K=2$ we have $f\ge5$, and for
$K\ge3$ we have $K/f^2<1/(4K)$. Thus $w\le10/9$.
If $q=0$, then $hj=K^2L$, $ep=KL(K+L)$, and $(e,K)=1$
gives $e\le L(K+L)$. Hence $h<(K+L)/R$ and $K+L>R>3$.
Using (3) for $j$ gives

$$
S^3<w(K+L)F<\tfrac{10}9(S+1)^2 ,
$$

impossible for $S\ge3$.

Suppose $q>0$. With $a=wL/R^2$, equations (1) and (2) imply

$$
h>KRq/w,\quad e>SR^2 q/w,\quad
 KL^2/e<a,\quad j>LR(p-a).
$$

Consequently

$$
K^3 L q <wF,\qquad KL^3(p-a)<wF,\qquad
 a<w^2 R^{\beta-2}.                                         \tag{4}
$$

For the last estimate use $L<wF$. Since $3^{5/24}>5/4$,
we have $a<1/3$. At least one of $K^3 L,KL^3$ is at least eight,
so $F>24/5>7^{19/24}$. Now $R>7$, giving $w\le50/49$.
Indeed $f>6K$ and $f\ge7$ when $K=1$. Since $7^{5/24}>7/5$,
we get $a<0.11$. Thus $F>8(0.89)(49/50)>6.8>11^{19/24}$.
It follows that

$$
R>11,\qquad w\le122/121,\qquad R/F>13/8,\qquad a<0.06.
$$

For $w$ use $f>10K$ and $f\ge11$ when $K=1$.

By the algebraic divisibilities and common divisor bounds of
[A4.60](A-further-height.md),

$$
h\le\min(K^2,p^2)(pq+KL^4),\qquad
 j\le\min(L^2,q^2)|pq-K^4L|\ \text{ if }pq\ne K^4L.
$$

If $L=1$, then $K\ge2$ and the first inequality gives

$$
R<w(Kp+K^2/q)<w^2(1/0.94+1/2)F<13F/8
$$

by (4), a contradiction. If $L\ge2$, we have

$$
K^2pq/h<w Kp/R<\frac{w^2 F}{0.94 L^3 R}<1/10,\qquad
 L^2pq/j<Lq/(0.94 R)<1.
$$

Hence $Rq<(10/9)w\min(K^2,p^2)L^4$. If $pq=K^4L$, then
$RK^3<(10/9)w p K L^3<(10/9)w^2 F/0.94<R$.
Otherwise $pq<K^4L$ since $j>L^2pq$, so $Rp<q^2K^4/0.94$.
Multiplication now gives

$$
R^2<(10/9)w p q S^4/0.94
     <(10/9)w^3 F^2/0.94^2<(13 F/8)^2 .
$$

Both alternatives contradict $R/F>13/8$. Thus $q<0$.
