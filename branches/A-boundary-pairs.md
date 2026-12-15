# Two assignments at the edges of the block decomposition

Work with the [full unit target](A-unit-height.md). Let $N>1$ be a
product of pairwise coprime integer blocks greater than one. A target
$t$ is represented by $u/v$, with $u,v$ nonzero coprime integers
prime to $N$ and $u\equiv tv\bmod N$. Write $H=\max(|u|,|v|)$ and
$H_N(t)$ for the minimum such height. A split $ab=N$ using whole
blocks is accepted when $a\mid vb-u$ and $b\mid ua+v$.

Take two different accepted splits in increasing order of $b$. Write

$$
(a_1,b_1)=(GV,BU),\qquad (a_2,b_2)=(BV,GU),\qquad C=UV.
$$

Here $G,B,U,V$ are pairwise coprime positive integers, $G>B$, and
$N=GBC$. The products $U,V$ are common to both $b$'s and both $a$'s
respectively. By [A4.3](A-assignment-lists.md) equality of targets
amounts to

$$
C\mid G-B,\qquad G\mid 1+CB^2,\qquad B\mid1+CG^2.       \tag{1}
$$

Complementing both assignments and restoring the order interchanges
$U,V$ and sends $(u,v)$ to $(-v,u)$. These arguments are AI-written.

### A4.80 A sharp height bound for nested assignments

**Plain statement:** When the blocks assigned to the first $b$ are
a subset of those assigned to the second, $B=1$, $G=C+1$ and
$N=C(C+1)$. Every representative of height $H\ge2$ satisfies
$H\ge C+U+V$, in particular $N<H^2$ and, for $C>1$,
$H\ge C+\sqrt{4C+1}$.

**Proof idea:** Two accepted splits give an integral basis for
the congruence on the coordinates. A large coefficient or a gap
of at least three between the common products gives the bound
directly. For smaller gaps, parity and coprimality exclude the
few shorter combinations.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Pair.nested_height`](../lean/drafts/UnitHeightNested.lean) — The normalized height estimate for U>V, e nonzero and f positive, including the small pairs.

**Proof.** With $B=1$, (1) gives $G=C+1$. Arrange $U\ge V$ by
complementation. Define

$$
e=(vU-u)/(GV),\qquad f=(uV+v)/(GU).
$$

They are integers by acceptance, and

$$
u=fU^2-eV,\qquad v=eV^2+fU.                            \tag{2}
$$

If $e=0$, primitivity gives $|v|=1$ and $U\mid u$ forces $U=1$,
impossible at height at least two. The same reasoning gives $f\ne0$.
Negate both coordinates if necessary to take $f>0$. If $U=V$ then
$U=V=1$ and $N=2$ forces both coordinates odd, hence $H\ge3$.

Write $g=U-V\ge1$. Then $(V+1)H\ge fGU$. For $f\ge2$ this gives
$H\ge2G>C+U+V$. For $g\ge3$ use

$$
GU-(V+1)(C+U+V)=V\big(U(g-2)-V-1\big)>0.
$$

Thus take $f=1$, $g=1$ or $2$. For $e\le-1$, (2) gives
$u\ge U^2+V\ge C+U+V$. For $e=1$ we would have $u=v=G$ if $g=1$.
If $g=2$ both $U,V$ are odd by coprimality, so $u,v$ would both be
even. This leaves $e\ge2$. Now $v\ge2V^2+U\ge C+U+V$ if
$V\ge g+1$. The remaining coprime pairs are $(U,V)=(2,1),(3,1)$.
For the first, $(u,v)=(4-e,2+e)$ and $H<5$ forces $e=2$.
For the second, $(u,v)=(9-e,3+e)$ and $H<7$ forces $e=3$.
Neither is primitive. Finally $(U+V)^2=4C+g^2$ when $C>1$.

### A4.81 Attainment for consecutive common products

**Plain statement:** For every integer $k\ge2$, set $U=k+1$, $V=k$,
$C=k(k+1)$, $G=C+1$ and $N=CG$. With $U,V,G$ as blocks or any
refinement into pairwise coprime blocks, there exists a target with
exactly two assignments and minimum height $C+2k+1=C+\sqrt{4C+1}$.
Along this family $N/H_N(t)^2\to1$.

**Proof idea:** Choose the coefficients $e=-1$ and $f=1$ in (2).
The sum and difference of the resulting coordinates prove
primitivity. Both split tests hold, and the target cannot have
height one. The nested bound then gives minimality.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Pair.nested_example`](../lean/drafts/UnitHeightNestedExample.lean) — Primitivity, the four tests, height and exclusion of the two height-one classes.

**Proof.** Put

$$
u=U^2+V=C+2k+1,\qquad v=U-V^2=-C+2k+1<0 .
$$

Both are odd. Their difference is $2C$, their sum $2(2k+1)$
and $\gcd(C,2k+1)=1$, so they are primitive and units modulo $C$.
Modulo the odd integer $G$ the coordinates are $2k,2(k+1)$,
again units. The identities $vU-u=-GV$, $uV+v=GU$ give one test
for each split. Since $G\equiv1\bmod C$ they also give the tests
modulo $U$ and $V$. [A4.10](A-assignment-lists.md) excludes a third
assignment. Both $|u-v|,|u+v|$ lie in $[1,2C]$ with $2C<N$.
Thus $t\ne\pm1$, and A4.80 proves the assertion. The ratio follows
by dividing numerator and denominator by $C^2$. At $k=1$ the same
formula gives $5/1$ modulo six, of minimum height one.

### A4.82 Complementary assignments and an exact minimum

**Plain statement:** Complementary pairs ($C=1$) occur exactly for
$(G,B)$ obtained from $(2,1)$ by repeating $(G,B)\mapsto(3G-B,G)$,
when the factors are unions of blocks. They have precisely two
assignments at $t=G+B\bmod N$. Choose $s=\pm1$ with
$G+B\equiv2s\bmod5$. Then

$$
H_N(t)=(2(G+B)+s)/5,\qquad
 4N=5H_N(t)^2-2sH_N(t)+1.
$$

**Proof idea:** Replacing the larger factor by a smaller quotient
preserves the two divisibilities and forces a quadratic identity.
The sum of the factors represents a square root of minus one.
The associated integer lattice has an orthogonal basis of equal
length. No shorter representative in the maximum norm is possible.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.UnitHeight.Pair.complement_invariant`](../lean/drafts/UnitHeightComplement.lean) — Descent to the invariant for the complementary pair.
- [`Brocard.Draft.UnitHeight.Pair.complement_minimum`](../lean/drafts/UnitHeightComplement.lean) — The minimum-height lower bound for every representative and the norm identity, given the cleared coordinate formulas.

**Proof.** Use (1) with $C=1$. For $B=1$ we must have $G=2$.
For $B\ge2$ put $D=(B^2+1)/G$. Then $0<D<B$, and
$GD\equiv1\bmod B$ implies $D^2\equiv-1\bmod B$. Hence $(B,D)$
satisfies the same conditions. The ratio $(G^2+B^2+1)/(GB)$
equals $(G+D)/B$, unchanged by this descent. Its base value is
three. Conversely the indicated iteration preserves $G^2+B^2+1=3GB$,
coprimality and the strict order. This proves the classification.

Let $T=G+B$. The target is $T$ since $T\equiv B\bmod G$ and
$GT\equiv-1\bmod B$. As $T^2+1=5N$, complementation preserves
the target. It fixes no assignment, so the upper bound three
in [A4.28](A-assignment-lists.md) leaves exactly two.
Now $T^2\equiv4\bmod5$, which gives the unique sign $s$.
The integers $u=(2T+s)/5$ and $v=(2-sT)/5$ satisfy

$$
u-Tv=sN,\qquad su+2v=1,\qquad u^2+v^2=N.
$$

They are nonzero and primitive, hence also units modulo $N$ by
the first equation and $T^2\equiv-1\bmod N$. Since $T\ge3$,
$u\ge|v|$. For any representative $(x,y)$ both $ux+vy$ and
$uy-vx$ are divisible by $N$ by reduction modulo $N$.
Write the quotients as $a,b$. Then

$$
x=au-bv,\qquad y=av+bu,\qquad x^2+y^2=N(a^2+b^2).
$$

If $\max(|x|,|y|)<u$, we would have $0<x^2+y^2<2N$, forcing
$a^2+b^2=1$. These four rotations all have height $u$, a
contradiction. Substitute $2v=1-su$ to get the formula for $4N$.
The sequence is unbounded and $N/H_N(t)^2\to5/4$.

### A4.83 A cubic bound when the common blocks lie on one side

**Plain statement:** For any two different assignments at height
$H\ge2$, put $m=\min(U,V)$. Then $B<2Hm$ and
$N\le Hm B(Bm+1)<4H^3m^4$. In particular $N<4H^3$ if all common
blocks lie on the same side of the two splits.

**Proof idea:** Both changed products divide one difference of
coordinate multiples. Its size bounds the smaller changed product
in terms of the smaller common product. One of the original
congruences then bounds the entire modulus.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Pair.side_bound`](../lean/drafts/UnitHeightSide.lean) — The strict loss and modulus bounds for normalized common products and distinct absolute coordinates.

**Proof.** Complement if necessary to have $U=m$. The two tests
$GV\mid vBU-u$ and $BV\mid vGU-u$, with $(B,G)=1$, give

$$
BG\mid v(B+G)U-u.
$$

If the right side is zero then $H\ge(B+G)U$. Otherwise
$BG\le H((B+G)U+1)\le2HGU$ since $G\ge B+1$.
Equality throughout would force $|u|=|v|=H$, contrary to
primitivity. Thus $B\le2Hm-1$. Also $vBU-u$ cannot vanish,
since that would force $BU=1$ by the unit condition and $H=1$
by primitivity. Hence $GV\le H(BU+1)$, and multiplication by
$BU$ proves the claim using $Bm+1\le2Hm^2$.
