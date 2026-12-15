# A third divisibility for opposite signs

Keep the notation and hypotheses of [A4.54–55](A-double-height.md).
We test the lower threshold for exclusion $N^7\ge H^{30}$, or $H\le R^{7/2}$
for $R=N/H^4$. Thus $R>1$. In particular

$$
eK^2,\ fL^2 < R^{5/2},\qquad
 R e K^2<\min(v,u-1),\quad R f L^2<\min(u,v-1).       \tag{1}
$$

This AI-written argument is elementary. It applies to full unit
targets at height $H\ge2$ and has no implication of nonexistence
for a second assignment at height one.

### A4.57 Removing a zero in the first pair

**Plain statement:** Under the proposed threshold the two integers
$uh=efL-K^2$ and $vj=efK+L^2$ are both positive.

**Proof idea:** A zero would give a square factorization of $K^2$.
The resulting coordinates satisfy a congruence between a cube
and a fifth power modulo one of the square roots. The size bounds
turn this congruence into equality. A cubic in the original coordinates
then has no root in the permitted progression.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.cube_eq_fifth`](../lean/drafts/UnitHeightZero.lean) — The cube congruence and its consequence under the size bounds.

**Proof.** Here $j>0$, and $h\ge0$ since $K^2<u$. Suppose $h=0$.
Then $e=1$ because $e\mid K^2$ and $(e,K)=1$. By $(f,L)=1$ write
$f=r^2,\ L=g^2,\ K=rg$ with $r,g$ coprime positive integers. Since
$v$ is prime to $g$, the second equation gives

$$
j=gw,\quad vw=r^3+g^3,\quad
 wRr^2g^4<r^3+g^3-w,\qquad R>r^{4/5}g^{8/5}.           \tag{2}
$$

Here $w$ is a positive integer coprime to $g$ and the estimates follow
from (1). We have $r>g$. For $r\le g$ and $g\ge2$ the right side is
less than $2g^3\le g^4$. For $r=g=1$ it is at most one.

By A4.54 we have $uv\equiv-g^2\bmod r^2$. Multiplying by $w$ gives
$gu\equiv-w\bmod r^2$. Also $u^2\equiv v\bmod r$ since $Kb=u^2-v$.
Thus **$r\mid w^3-g^5$**. For $g=1$, (2) gives $w<r^{1/5}$.
For $g\ge2$ it gives $w<2r^{1/5}/g^{28/5}$, so
$r>w^5 g^{28}/32$. In either case both $w^3,g^5$ are below $r$.
Consequently $w^3=g^5$, and coprimality gives $w=g=1$.

Now $r\ge2$, $v=r^3+1$ and $u\equiv-1\bmod r^2$. Expanding the two
expressions for $Nr^2$ from A4.55 gives

$$
(u^2-v)(vu^2-v^2-ru)=(v^2-ur^2)(uv^2-u^2r^2+v).
$$

Subtract and divide by $uv$, using $r^4+r=rv$. The result is

$$
D(u)=u^3-v^3+2uv(r^2-1)-ru^2+r+r^2=0.
$$

For $u\le v-r^2-2$ we have $v^3-u^3\ge3uv(v-u)$, so $D(u)<0$.
In the progression only $u=v-2$ and $u>v$ remain.
On $u\ge v-2$ the polynomial increases strictly, since $v-2>r$
and the derivative is positive. We have $D(v)>0$. At $u=v-2$,

$$
D(u)=(2r^2-8)uv-ru^2+r+r^2-8
$$

is positive for $r\ge3$ and equals $-100$ for $r=2$. This excludes
every allowed $u$.

### A4.58 Removing nonpositive second quotients

**Plain statement:** Put $S=KL$, $p=(hj+KL^2)/e$ and
$q=(hj-K^2 L)/f$. Under the same threshold $p,q$ are positive
integers. If $S>1$ then $R>2$ and $f\ge2$.

**Proof idea:** The bounds on $h,j$ control $S$ closely enough to
prevent the second quotient from being negative. If it vanishes,
the coprimality of $e,K$ gives a better upper bound on $e$.
This leaves only $K=L=1$, where four small values suffice.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.second_bound`](../lean/drafts/UnitHeightSecond.lean) — The cubic estimate for R > 2. The integer implication is second_nonneg.

**Proof.** By A4.54 and A4.57 the quotients are integers and $p>0$.
With $t=1+K/f^2$, the first pair and (1) give

$$
1\le h<\frac{e}{LR},\qquad
 1\le j<\frac{f}{KR}+\frac1{fR}=\frac{t f}{KR}.
$$

Consequently

$$
K^2L<R^{3/2},\qquad KL^2<tR^{3/2},\qquad
 S^3<t R^3,\qquad 1/t>1-1/(fR).                      \tag{3}
$$

For the last inequality use $K<f^2/(fR-1)$.

Suppose first $S>1$. If $R\le2$ then $K=1,L=2$ by (3), and
$f=1,\ e\le5$ by (1). Since $R>2^{2/3}>3/2$, the bounds force
$h=j=1$. Now $e>LR$ and $e\mid5$, hence $e=5$ and $u=v=9$,
impossible. Thus $R>2$, forcing $f\ge2$ by the bound on $j$.
In particular $t<4/3$.

If $q<0$ then $f+hj\le KS$. By (3) we have
$S-R\le R(t-1)/3=RK/(3f^2)$, from concavity of the cube root.
Use $f>KR-K/f$ to get

$$
1\le hj\le KS-f<\frac{K^2R}{3f^2}+\frac Kf
 <\frac{t^2}{3R}+\frac tR<\frac{26}{27},
$$

a contradiction. If $q=0$ then $hj=K^2L$, and $ep=KL(K+L)$
gives $e\mid L(K+L)$ since $(e,K)=1$. Thus
$1\le h<(K+L)/R$. Combining the bounds gives

$$
S^3 < (K+L)t\sqrt R <\tfrac43(S+1)^{3/2},
$$

using $j<tR^{3/2}/(KL^2)$ and $K+L\le S+1$.
This fails at $S=2$ and $S^2/(S+1)$ increases thereafter.

Finally suppose $S=1$. Then $q\ge0$. If $q=0$, we have $h=j=1$
and $e\mid2$, hence $e=2$ as $e>R$. Now $u=2f-1$, $v=2f+1$
and $R<2-1/f$ by (1). Thus

$$
2f+1\le R^{7/2}<(2-1/f)^{7/2}<12.
$$

We have $f\ge2$ as $R>1$. For $f=2,3,4,5$ the reverse inequality
$(2f+1)^2 f^7>(2f-1)^7$ follows by substitution. This finishes the proof.

### A4.59 The third divisibility and a stronger two-assignment test

**Plain statement:** For every primitive unit representative of height
$H\ge2$ of a target with two distinct assignments, $N^7<H^{30}$.
This improves the exponent $13/3$ in A4.56 to $30/7$.

**Proof idea:** A third reduction of the product of the exchange
equations gives a positive multiple of $h$. Except at unit quotients
the previous step makes both terms too small. For unit quotients use
the second divisibility at this same depth to determine $p,q$ exactly.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.third_pair`](../lean/drafts/UnitHeightThird.lean) — Both multiples including their nonunit factors. The last reduction at K = L = 1 is unit_case.

**Proof.** Suppose instead that $N^7\ge H^{30}$. Use A4.52–53 to exclude
a same-sign pair and complement as in A4.56. Thus A4.57–58 apply.
Reducing $efpq=(hj+KL^2)(hj-K^2L)$ modulo $h$ and $j$ and multiplying
by $L$ and $-K$ respectively gives

$$
h\mid K^2(pq+KL^4),\qquad j\mid L^2(pq-K^4L).          \tag{4}
$$

This step does not cancel any unproved unit.

If $S=1$, we have $uvhj=e^2f^2-1$ and $uv>R^2ef$. Therefore

$$
0<pq=\frac{h^2j^2-1}{ef}<\frac{hj}{R^2}<j,
$$

where $h<e/R<R^{3/2}$. By (4), $pq=1$ and $h\mid2$.
Hence $p=q=1$, $e=hj+1$, $f=hj-1$, $u=hj^2-2/h$ and $v=h^2j$.
For $h=1$ we get $e>v$, impossible. For $h=2$,

$$
2j^2-1=u\le H\le R^{7/2},\qquad R<v/e=4j/(2j+1)<2.
$$

This gives $j\le2$. At $j=1$ the coordinate $u=1$ fails (1).
At $j=2$ we have $H=8$ but $(8/5)^7<8^2$. This disposes of $S=1$.

Suppose $S>1$. From $q>0$ we have $hj>f$. The previous bounds then give

$$
e>SR^2/t,\qquad h>KR/t,\qquad
 1\le p<\frac{tf}{SR^2}+\frac{tL}{R^2}.
$$

Together with (1) these imply

$$
K^3 L<t\sqrt R,\qquad KL^3(1/t-L/R^2)<\sqrt R.       \tag{5}
$$

We first show $R>16$. Since $t<4/3$, if $K\ge2$ the first
inequality already gives this. Otherwise $L\ge2$. For $2<R\le4$
the first inequality forces $L=2$. Then $1/t-L/R^2>3/4-1/2=1/4$,
contradicting the second. For $R>4$ we have
$1/t>7/8$ and $L/R^2<t/R^{3/2}<1/6$, so $\sqrt R>8(7/8-1/6)>4$.

We may now use $t<16/15$, $L/R^2<1/60$ and
$1/t-L/R^2>9/10$. Thus both $K^3L$ and $KL^3$ are below
$(10/9)\sqrt R$. Using $q<hj/f$ gives

$$
\frac{K^2pq}{h}<\frac{tKp}{R}
 < \frac{t^2}{L^3\sqrt R}+\frac{t^2 S}{R^3}<\frac13,
$$

since $S<(10/9)\sqrt R$. Moreover

$$
\frac{K^3L^4}{h}<\frac{tK^2L^4}R
 <\frac{16}{15}\left(\frac{10}{9}\right)^2\frac14<\frac13.
$$

Indeed, if $L\ge2$ write $K^2L^4=(KL^3)^2/L^2$, and if $L=1$
use $(K^3L)^2/K^4$ with $K\ge2$. This places the first multiple
in (4) strictly between zero and $h$, the final contradiction.

The pair of divisibilities (4) retains the nonunit factors. Further
iteration would need to control those factors and any vanishing
quotient. The argument does not assert an optimal exponent.
