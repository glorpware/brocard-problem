# Common divisors in the two-assignment height bound

Use the primitive coordinates and the two accepted assignments of
[A4.54–55](A-double-height.md). We improve the **asymptotic** exponent
for two assignments. [A4.59](A-third-exchange.md) retains the advantage
of constant one. Neither argument addresses the height-one target.
This AI-written argument is elementary. All implied constants are absolute.

Suppose along a sequence that

$$
R=N/H^4\longrightarrow\infty,\qquad X=R^4/H\longrightarrow\infty.
$$

The reduction to opposite signs in A4.53–55 gives $u,v,K,L,e,f>0$,
$(K,uve)=(L,uvf)=1$, and integers $h,j,p,q$ such that

$$
\begin{aligned}
 Kb&=u^2-ve, & Lc&=v^2-uf,\\
 uh&=efL-K^2, & vj&=efK+L^2,\\
 ep&=hj+KL^2, & fq&=hj-K^2L.
\end{aligned}                                                    \tag{1}
$$

Indeed $K,L$ are prime to the coordinates by the first pair and
$(ef,uv)=1$. Set $S=KL$. The size bounds give

$$
eK^2,\ fL^2 < H/R=R^3/X,\qquad
 0\le h<e/(LR),\qquad 1\le j< f/(KR)+1/(fR)\le f/(KR)+1/R.
                                                               \tag{2}
$$

For $R\ge2$ we have $f/(KR)>1-1/R\ge1/2$ since $j\ge1$, so
$j\le 2f/(KR)$. At the third step A4.59
gives, by (1) alone,

$$
h\mid K^2(pq+KL^4),\qquad j\mid L^2(pq-K^4L).                 \tag{3}
$$

### A4.60 Signs at the larger scale

**Plain statement:** If both $R$ and $X$ tend to infinity then
eventually $h,p>0$ and $q<0$. The key bounds on the retained factors
are $(h,K^2)\le p^2$ and $(j,L^2)\le q^2$ whenever $q\ne0$.

**Proof idea:** A zero in the first pair still forces a short cube
congruence, and a vanishing $q$ is incompatible with the size of $S$.
For positive $q$, compare the two multiples in (3) after removing only
actual common divisors. These common divisors are bounded by the squares
of the next quotients. The exceptional zero of the second multiple
can be ruled out with the first alone.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.common_divisors`](../lean/drafts/UnitHeightCommonDivisor.lean) — The retained common divisors divide the squares of the next quotients.

**Proof.** If $h=0$ the arithmetic of A4.57 before its size estimates
gives $e=1$, $f=r^2$, $L=g^2$, $K=rg$, $j=gw$,
$vw=r^3+g^3$, $(w,g)=1$, $r\mid w^3-g^5$. We still have
$Rwr^2g^4<r^3+g^3-w$, hence $r>g$ for $R>2$. Now
$R^3>X r^2g^4$, so

$$
1\le w < 2r^{1/3}/(X^{1/3}g^{16/3}).
$$

Thus $w^3,g^5<r$ for $X>8$. As in A4.57 we get $w=g=1$,
and its final progression argument is unchanged. Hence $h,p>0$.

If $q=0$, then $hj=K^2L$ and $ep=KL(K+L)$. Coprimality gives
$e\le L(K+L)$, so $1\le h<(K+L)/R$. Using (2) for $j$ gives

$$
S^3<2(K+L) R/X.
$$

Since $2S\ge K+L>R$ this would give $SX<8$. If $q\ne0$, then
$(h,K)\mid p$ from $ep=hj+KL^2$, since $(K,e)=1$.
Thus $(h,K^2)\le(h,K)^2\le p^2$. Likewise $(j,L^2)\le q^2$.

Assume $q>0$. First $hj>fq$ gives $h>KRq/2$, so
$e>SR^2q/2$. Consequently $K^3 Lq<2R/X$ and $KL^2/e=o(1)$.
Hence $hj\ge ep/2$ eventually, $j>LRp/2$ and $f>SR^2p/4$. Thus

$$
K^3 Lq,\quad KL^3p \ll R/X,\qquad
 \frac{K^2pq}{h}+\frac{L^2pq}{j}\ll \frac{Kp+Lq}{R}\ll 1/X.      \tag{4}
$$

By the first divisibility in (3),
$h\le(h,K^2)(pq+KL^4)$. Absorb the $pq$ term by (4) and obtain

$$
Rq \ll \min(K^2,p^2)L^4.
$$

If $pq=K^4 L$ this gives $RK^3\ll p K L^3\ll R/X$, impossible.
Otherwise (3) similarly gives $Rp\ll q^2 K^4$. Multiplying yields
$R^2\ll pq S^4\ll R^2/X^2$, again impossible.

### A4.61 Two fourth-power congruences

**Plain statement:** Under the integral equations (1) and the stated
coprimalities, without size or sign conditions,

$$
K\mid h j^4-p q^2,\qquad L\mid j h^4+p^2 q.                   \tag{5}
$$

In particular no factor of $h$ or $j$ is required in front.

**Proof idea:** Substitute the last line of (1) into the middle line
modulo $K$ or $L$. Multiply a difference by the corresponding sum.
Use the first line to replace the squared coordinate. The extra factor
that this leaves can be incorporated using the last line, with no
cancellation of a possible nonunit.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.fourth_pair`](../lean/drafts/UnitHeightFourth.lean) — Both fourth-power congruences, with explicit coprimality hypotheses.

**Proof.** Modulo $K$ we have $uh\equiv efL$ and $fq\equiv hj$.
Thus $h(uq-eLj)\equiv0$. Multiplying by $uq+eLj$ gives
$hve(q^2-e j^3)\equiv0$ since $u^2\equiv ve$ and $L^2\equiv vj$.
Cancel $ve$ and multiply by $j$. Replacing $hj$ in the first
term by $ep$ and cancelling $e$ gives the first assertion.

Modulo $L$ one has $vj\equiv efK$ and $ep\equiv hj$,
so $j(vp-fKh)\equiv0$. Multiplication by $vp+fKh$ gives
$juf(p^2+f h^3)\equiv0$ since $v^2\equiv uf$ and $K^2\equiv-uh$.
Cancel $uf$, multiply by $h$, replace $jh$ by $fq$ in the first term
and cancel $f$.

### A4.62 Size in the negative case

The second cofactor $N/c$ from A4.54 no longer occurs. Use $d$ for
the magnitude of a negative quotient from here on.

**Plain statement:** With $q=-d<0$ and $h>0$, set $T=KL/R$.
Then $ph,dj\ll T$, $T\gg1$,

$$
K\gg X T^3/d,\qquad L\gg X T^3/p,\qquad X^2 T^5\ll R p d.     \tag{6}
$$

If either integer in (5) is nonzero then $X^{9/2}\ll R$.

**Proof idea:** A negative quotient makes $f d$ comparable to
$K^2 L$. The other equation then controls $e p$. Use the individual
height bounds to make both moduli large. A nonzero multiple in (5)
forces a lower bound on $T$, whichever of its two terms dominates.

**Proof.** Since $f d=K^2L-hj<K^2L$, (2) gives $dj<2T$ and
$T>1/2$. Also $hj/e<j/(LR)\ll K/R^2$. For the needed uniform
bound observe from (2) that $K\le R^{3/2}/\sqrt X$, so $hj/e=o(1)$.
Thus $ep\le2 K L^2$ and $ph\le2T$ eventually. Now
$hj/(K^2L)\ll T^2/(KS)=T/(KR)=L/R^2=o(1)$ by (2). Therefore

$$
ep\sim K L^2,\qquad f d\sim K^2 L.
$$

As $f L^2\asymp S^2 L/d<R^3/X$, we have $L\ll d R/(X T^2)$
and so $K\gg X T^3/d$. The other estimate follows symmetrically.
Multiplication gives the last bound of (6).

If $h j^4-p d^2\ne0$, then

$$
X T^3/d\ll K\le\max(h j^4,p d^2),\qquad
 X\ll \frac{T^2}{p d^3}+\frac{p d^3}{T^3}.                      \tag{7}
$$

If the second summand dominates then $X\ll T$, since $p,d\ll T$.
With $pd\ll T^2$ in (6) this gives $X^5\ll R$. Otherwise
$X p d\ll T^2$, so $T\gg\sqrt X$ and
$R\gg X^2 T^5/(p d)\gg X^3 T^3\gg X^{9/2}$.
For $j h^4-p^2 d\ne0$ exchange $(K,h,p)$ with $(L,j,d)$ in
(6)–(7).

### A4.63 An asymptotic two-assignment bound

**Plain statement:** For every primitive unit representative of height
$H\ge2$ with at least two distinct accepted assignments,

$$
N^{34}\ll H^{145}.
$$

The exponent $145/34$ is below $30/7$. No onset or explicit constant
is claimed.

**Proof idea:** If both fourth-power differences vanish, the ratio
of the next quotients is a cube. Substituting it into the two formulas
for $N$ forces $K/L$ so close to one that the integers are equal.
This would make $h$ divisible by a larger integer. In all other cases
the preceding size bound suffices.

**Proof.** A sequence violating the claimed big-O bound would satisfy
$R^{34}/H^9=X^9/R^2\to\infty$, hence $R,X\to\infty$.
By A4.60–62 the only remaining possibility along such a sequence is

$$
h j^4=p d^2,\qquad j h^4=p^2d,\qquad p/d=(h/j)^3.             \tag{8}
$$

We record the accuracy needed below. By (6), $K,L\ll R/(XT)$,
so $K,L=o(R)$. The proof of A4.62 gives

$$
e=\frac{KL^2}{p}(1+O(1/R)),\qquad
 f=\frac{K^2L}{d}(1+O(1/R)).
$$

Indeed $hj/(K L^2)\ll K/R^2$ and $hj/(K^2 L)\ll L/R^2$.
Also $K^2/(efL),L^2/(efK)\ll1/R$ by (2) and $h,j\ge1$,
since $e>LR$ and $f\ge KR/2$ while $K,L=o(R)$. Thus

$$
\frac uv=\frac{L j}{K h}(1+O(1/R)).                           \tag{9}
$$

From A4.55 we have
$e K^2<vu^4/N$ and $f L^2<uv^4/N$. In particular
$ve/u^2,uf/v^2\le1/R$.
Also $K u/(v u^2),L v/(u v^2)\le1/R$ by (2) and the coordinate
bounds $R eK^2<v$, $R fL^2<u$. Expanding the exact products in
A4.55 therefore gives

$$
N e K^2=v u^4(1+O(1/R)),\qquad
 N f L^2=u v^4(1+O(1/R)).
$$

Dividing gives $(u/v)^3=(K/L)(d/p)(1+O(1/R))$.
Using (8)–(9) yields $(K/L)^4=1+O(1/R)$. Because $L=o(R)$,
we must have $K=L$ eventually. Now $K\mid h$ by (1) and $(u,K)=1$,
whereas $h\ll T$ and $K\gg XT^2$ by (6). This contradiction finishes
the proof.
