# Reducing the fourth-power differences once more

Use [A4.60–63](A-further-height.md), with $R=N/H^4$, $X=R^4/H$
and $T=KL/R$. We consider a primitive unit representative of height
$H\ge2$ that accepts two distinct assignments, in the sense of
[A4.52](A-unit-height.md). This AI argument is elementary. All implied
constants are absolute. It does not apply to the height-one target.

### A4.64 A further reduction keeping the common factors

**Plain statement:** Suppose $K,L,e,f,u,v,h,j,p,d$ are positive
integers with

$$
uh=efL-K^2,\quad vj=efK+L^2,\quad
 ep=hj+KL^2,\quad fd=K^2L-hj,
 \qquad (K,ue)=(L,vf)=1.
$$

Assume also that $A,B$ are positive integers satisfying

$$
KA=hj^4-pd^2,\qquad LB=jh^4-p^2d.
$$

Then, for $D=(h,p^3d)$,

$$
h\mid p^3d(AB^4+p^8d^5),\quad
 h\le D(AB^4+p^8d^5),\quad D^4\le (AB)^9.                \tag{1}
$$

**Proof idea:** In the third divisibility replace the two moduli
by the fourth-power differences. This bounds $h$ except for a common
factor $D$. The two moduli share only factors whose fourth powers
divide $AB$. The equation for $LB$ bounds everything still lost to $D$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.fifth_exchange`](../lean/drafts/UnitHeightFifth.lean) — Both inequalities and the reduction modulo h. The draft uses Bézout to keep the shared factors.

**Proof.** By (3) of A4.60, with $q=-d$,
$h\mid K^2(KL^4-pd)$. Since $(h,K)\mid p$ by $ep=hj+KL^2$
and $(e,K)=1$, we have $(h,K^2)\mid p^2$. Thus
$h\mid p^2(KL^4-pd)$. Multiply by $AB^4$, then use
$KA\equiv-pd^2$ and $LB\equiv-p^2d$ modulo $h$. This gives the
first divisibility of (1). Cancel the actual common divisor $D$ with
$p^3d$ and use positivity to get the second assertion.

Let $g=(K,L)$. The equations for $uh,vj$ and the coprimalities give
$g\mid h,j$. Similarly $g^2\mid p,d$. Thus $g^5$ divides $KA$ and
$LB$. Dividing by $g$ and using $(K/g,L/g)=1$ gives $g^4\mid AB$.
Also $(h,L)\mid K^2$ by the equation for $uh$, so $(h,L)\mid g^2$.

Now $D^2$ divides both $h^3$ and $(LB)^3$. For the latter, expand
$(jh^4-p^2d)^3$. Every term containing $h^4$ suffices, and
$D^2\mid p^6d^2$ handles the last one. Hence

$$
D^2\le (h,LB)^3\le ((h,L)B)^3\le g^6 B^3.
$$

Square this and use $g^4\le AB$ and $B\le AB$ to obtain (1).

### A4.65 Positivity of both differences near the threshold

**Plain statement:** Along any sequence of two assignments with
$R,X\to\infty$ and $R=o(X^5)$, the fourth-power differences
in A4.61 are eventually both positive. Put $q=-d$, $M=pd$,
$Y=T^2/X$, $F=ph/T$ and $G=dj/T$. Then

$$
A\ll YFG^4/(pd^3),\qquad B\ll YF^4G/(p^3d),\qquad F,G\ll1. \tag{2}
$$

**Proof idea:** If a fourth-power difference is nonzero, its positive
term must account for the entire modulus because its negative term
is too small. The bound from even one difference restricts the product
$pd$. An exact zero would then make the other difference too small as
well. Simultaneous zero is already excluded by A4.63.

**Proof.** A4.53–55 and A4.60 reduce the problem to the positive
variables above with $q=-d$. By A4.61 the numbers $A,B$ defined by
the two fourth-power differences are integers. They cannot both vanish
infinitely often. Indeed the argument from (8) to the end of A4.63 only
uses $R,X\to\infty$ and (6) of A4.62. Its contradiction is $K\mid h$
with $0<h<K$. By A4.62,

$$
F,G\ll1,\quad K\gg XT^3/d,\quad L\gg XT^3/p,\qquad
 R\gg X^2T^5/M.                                           \tag{3}
$$

In particular $M\ll T^2$, hence $T=o(X)$. Since $p,d\ll T$,

$$
pd^2/K\ll pd^3/(XT^3)\ll T/X=o(1),\qquad p^2d/L=o(1).
$$

Consequently $A,B\ge0$. Bounding them by $hj^4/K,jh^4/L$ proves
(2). Since at least one is positive, $M\ll Y$ and
$R\gg X^3T^3$. Thus $T=o(X^{2/3})$, so $M=o(\sqrt T)$.
Both $K,L\gg XT^3/M\gg X^2T$, which grows faster than $T^4$.
If $A=0$, then $hj^4=pd^2\le M^2$, so
$jh^4\le(hj^4)^4\le M^8=o(T^4)$. This forces $B=0$.
The same reasoning exchanges the two differences. This proves positivity.

### A4.66 An improved asymptotic height bound

**Plain statement:** For every primitive unit representative of
height $H\ge2$ with at least two distinct accepted assignments,

$$
N^{163}\ll H^{695}.
$$

The exponent $695/163$ improves $145/34$ by $5/5542$. The
constant is unspecified. A4.59 still gives $N^7<H^{30}$ with
constant one.

**Proof idea:** A violation would place both differences in the
positive range of A4.65. Bound the two terms in (1) separately.
The smaller of two estimates for the common factor $D$ is essential
when the term $p^8d^5$ is large. Combine the resulting bound with (3).

**Proof.** A sequence violating the assertion has
$X^{43}/R^9=R^{163}/H^{43}\to\infty$, hence $R,X\to\infty$
and $R=o(X^{43/9})$. Apply A4.65, so $A,B\ge1$ and $Y\gg1$.
We claim that $TM^2\ll Y^5$.

Indeed multiply (1)'s bound on $h$ by $p/F$. For its first term,
use $D\le p^3d$ and (2) to get

$$
\frac pF DAB^4\ll
 \frac{Y^5 F^{16} G^8}{p^9d^6}\ll Y^5/M^2 .
$$

For the second, $p^2 M=p^3 d\ll YF^4 G$ since $B\ge1$.
Consequently

$$
\frac pF D p^8d^5=\frac{D p^4 M^5}{F}\ll D Y^2 M^3.
$$

Here $D\le p^3d\ll Y$ and
$D^4\le(AB)^9\ll (Y^2/M^4)^9$ by (1)–(2). Thus

$$
D M^5\ll Y^{4/9}\left(Y^{9/2}/M^9\right)^{5/9}M^5
       =Y^{53/18}\ll Y^3 .
$$

This proves the claim without any assumption that $F$ or $G$
is bounded below. Substitution of $Y=T^2/X$ yields
$T^9\gg X^5 M^2$. Hence by (3)

$$
R^9\gg X^{18}T^{45}/M^9\gg X^{43}M\ge X^{43},
$$

contradicting the violation. We use the reduction modulo $h$.
For comparison, the same substitution with $A^4B$ in the second
divisibility of A4.60 gives $j\mid pd^3(A^4B-p^5d^8)$. Its right
side has no evident strict positivity.
