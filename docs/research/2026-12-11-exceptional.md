# A second descent for the exceptional triple

Use the notation of [the triple proof](2026-12-11-triple-restrictions.md) and suppose $m=0$. In particular
$h=D$, $s=r^2$, $r^3>4D^2$, $rG=B^3-D$,
$G=B+DC$ and $N=GBC$. Put

$$
q=(r^3-D^2)/B,\qquad
 K=(r^5-q^2-Drq-2D^2r^2)/D^5 .
$$

Then $q,K$ are positive integers and

$$
r>D,\qquad r^7>D^5 B,\qquad r\le q^3+D^5.
$$

In particular

$$
D^5\le r/2 \quad\Longrightarrow\quad
 G<2^{1/8} B^{21/8}.
$$

Indeed $q$ is a positive integer by the earlier divisibility.
Since $s=DBt$ and $t\le1$, we have $r^2\le DB$ and $q<Dr$.
Also $\gcd(D,r)=\gcd(D,q)=1$ by $rG+D=B^3$,
$qB+D^2=r^3$ and $\gcd(B,D)=1$.
By the cyclic formulas

$$
u=(r^2+DG)/B,\qquad v=rB,\qquad
 u-v=D^5 h_{12}h_{23}.
$$

The last equality follows from
$u-v=D(1-x)(1-y)(1-xy)/(xy)$.
Multiplying the first two formulas by $r$ gives
$r(u-v)=D B^2-r^2 B+q$. Substituting $Bq=r^3-D^2$ yields

$$
r q^2 (u-v)=D^5+(Dr-q)(r^5-q^2-Drq-2D^2r^2).
$$

Since $Dr-q$ is coprime to $D$, the expression $K$ is integral.
It is positive because $q<Dr$ and $4D^2<r^3$. Thus $D^5<r^5$.
Dividing by $D^5$ gives

$$
r q^2 h_{12}h_{23}=1+(Dr-q)K,
$$

so $qK\equiv1\pmod r$. If $q=K=1$, then
$r^5-D^5=1+Dr+2D^2r^2$. But $r-D\ge1$ gives
$r^5-D^5\ge r^4+D r^3+D^2r^2+D^3r+D^4>1+Dr+2D^2r^2$
by $r>D$. Hence $r<qK<r^8/(BD^5)$ as claimed.

Finally $r\mid q^3+D^5$, since modulo $r$ we have
$q^3B^3\equiv-D^6$, $B^3\equiv D$ and $D$ is a unit.
Thus $r\le q^3+D^5<r^9/B^3+D^5$. If $D^5\le r/2$ then
$r^8>B^3/2$, and the asserted bound on $G$ follows by $G<B^3/r$.

## A uniform lower bound on the loss product in a triple

In the notation above, every triple satisfies

$$
N<B^{25/4},\qquad\text{equivalently}\qquad B>N^{4/25}.
$$

For $m<0$, the bound $G<B^{11/5}$ and $C<G$ give
$N<B^{27/5}$. Suppose then that $m=0$. Recall

$$
h=D,\quad rG=B^3-D,\quad qB=r^3-D^2,\quad
 D^5\mid r^5-q^2-Drq-2D^2r^2,\quad
 w=(q^3+D^5)/r\in\mathbb Z_{>0}.
$$

In particular $q,r,w$ are each coprime to $D$, and
$\gcd(w,q)=1$. Multiplying the congruence by $w^5$,
using $rw\equiv q^3\pmod{D^5}$ and canceling $q^2$ gives

$$
D^5\mid q^{13}-w^5-Dq^2w^4-2D^2 q^4 w^3 .                \tag{1}
$$

We claim $r\le D^4 q^3$. Otherwise

$$
1\le w<D/q^3+1/D^4.
$$

For $D\ge2$, we have $q^3<16D/15$, so $q^3<D^4$.
Consequently $w q^3\le D$, actually strictly less by coprimality.
If $q\ge2$ then $q^{13}<D^5$ and

$$
w^5+D q^2w^4+2D^2 q^4 w^3
 <D^5(q^{-15}+q^{-10}+2q^{-5})<D^5.
$$

Thus (1) would force equality of these two positive quantities,
impossible modulo any prime dividing $q$.

Still with $D\ge2$, suppose $q=1$. Then

$$
w^5+D w^4+2D^2 w^3-1=kD^5,\qquad 0<k<4.
$$

If $w\le2$, then $w/D\le2/3$, giving
$k<(2/3)^5+(2/3)^4+2(2/3)^3=224/243<1$.
Otherwise, since $w\mid D^5+1$, reduction modulo $w$
gives $k\equiv1\pmod w$, so $k=1$. But then

$$
-1=D^5-2D^2 w^3-Dw^4-w^5
   =(D^2+Dw+w^2)(D^3-D^2w-w^3),
$$

which is impossible.

For $D\ge2$ this proves the claim. For $D=1$, the integer $w=(q^3+1)/r$ is exactly $f$ in the [parity descent](2026-12-11-descent.md), with $e=q$. Thus $w\ge2$, giving $r\le q^3$.
Once the claim holds, $B^3<r^9/q^3\le D^4 r^8$, giving

$$
N=BGC<BG^2/D<B^7/(D r^2)<B^{25/4}.
$$

## A uniform gap at the opposite end

In the same exceptional case $m=0$ write $\delta=Dr-q$, a positive integer coprime to $D$. Since $\gcd(r,q)=1$, $q\mid r^3-D^2$ and $r\mid q^3+D^5$, we have $rq\mid\delta^3-D^5$. In fact

$$
\delta^3\ge D^5+rq .
$$

At $D=1$ the [parity proof](2026-12-11-descent.md) gives $BG$ even, $4\nmid N$ and $C\equiv1\bmod4$. If $\delta=1$ then $B=r^2+r+1$ is odd and $G=(r+1)(B^2+B+1)$. Thus $G\equiv2\bmod4$ forces $r\equiv1$ and $B\equiv3\bmod4$, contrary to $G-B\equiv1$. Hence $\delta^3>D^5$. At $D\ge2$ equality is excluded by coprimality.

Assume $\delta^3<D^5$, so $D\ge2$ and $rq\le D^5-\delta^3$. Since $r\ge D+1$, we have $q\ge Dr/2$. Indeed $\delta<D^{5/3}$ and $2D^{2/3}\le D+1$ for $D\ge5$ by factoring $z^3-2z^2+1=(z-1)(z^2-z-1)$ at $z=D^{1/3}$. When $D=2,3,4$ we have $\delta\le3,6,10$ respectively. At $D=2$, $\delta,r$ are odd. If $\delta=3$ then $rq\ge9>5$. If $\delta=1$ then $rq$ divides 31, impossible since $r\ge5$ gives $rq\ge45$, and $r=3$ gives 15.

For $D\ge3$ the exact identity $1+\delta K=rq^2h_{12}h_{23}$ and $0<K<r^5/D^5$ give

$$
\delta(D^5-\delta^3)\ \ge\ \delta rq
  \ >\ \left(1-\frac1{rq^2}\right)D^5 (q/r)^3
  \ \ge\ \frac{26}{27}\frac{D^8}{8}.
$$

But $z(1-z^3)$ on $[0,1]$ has maximum $3/4^{4/3}<1/2$. Take $z=\delta/D^{5/3}$. The upper bound $D^{20/3}/2$ is strictly smaller than the last expression for all $D\ge3$, since $3^{4/3}>54/13$. This proves the claim.
