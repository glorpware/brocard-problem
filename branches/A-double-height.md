# Opposite quotient signs at one unit target

Use [the full target definition](A-unit-height.md). The height $H$ of
a chosen representative $u/v$ is $\max(|u|,|v|)$. Its coordinates are
primitive, nonzero, and units modulo $N>1$. We consider $H\ge2$.
For any accepted split $ab=N$ the quotient
$(u^2a-v^2b+uv)/N$ is a nonzero integer by A4.37.

The same-sign argument of A4.52–53 excludes two assignments of
the same quotient sign when $N\ge H^4$. Here we examine **opposite**
signs in that range. Complementing both assignments sends
$(u,v)$ to $(-v,u)$ and reverses the signs. Negating the two
coordinates changes neither sign. Thus we can arrange $u,v>0$.
In particular $u\ne v$ by primitivity. Label the assignments
$(a,b)$ of quotient $K>0$ and $(c,d)$ of quotient $-L<0$.
The arguments are AI-written and use no analytic hypotheses.

### A4.54 Two successive pairs of congruences

**Plain statement:** Put $e=(vb-u)/a$ and $f=(uc+v)/d$. There are
integers $h,j$ satisfying

$$
uh=efL-K^2,\qquad vj=efK+L^2.                       \tag{1}
$$

In turn $e\mid hj+KL^2$ and $f\mid hj-K^2L$.

**Proof idea:** Each signed assignment expresses the same modulus
twice. Reducing the identities modulo the target coordinates gives
the first pair after cancellation. Multiplying those relations and
reducing modulo the assignment parameters gives the second pair.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Positive.opposite_congruences`](../lean/drafts/UnitHeightOpposite.lean) — Both rounds of divisibility after complementation.

**Proof.** Both $e$ and $f$ are positive integers. For $e$ this is
A4.52, and $f$ is positive by definition and integral by acceptance.
The two quotient identities give

$$
Kb=u^2-ve,\quad Lc=v^2-uf,\qquad
 Ne=b(vb-u),\quad Nf=c(uc+v).                         \tag{2}
$$

Both $e,f$ are coprime to $uv$ by their defining identities and
primitivity. Also $b,c$ are units modulo $uv$.

Modulo $u$, the first assignment gives $NK^2\equiv v^3e$,
by multiplying $Ne$ by $K^2$ and cancelling $e$. The second
gives $NfL\equiv v^3$. Thus $u\mid efL-K^2$.
Modulo $v$, (2) gives $NeK\equiv-u^3$ and
$NL^2\equiv u^3 f$. Hence $v\mid efK+L^2$.

Now $K\equiv uv\bmod e$ since $Kb\equiv u^2$ and
$vb\equiv u\bmod e$. Similarly $L\equiv-uv\bmod f$.
In particular $K$ is a unit modulo $e$ and $L$ a unit modulo $f$.
The product $uvhj$ is congruent to $-K^2L^2$ modulo $ef$.
Reducing first modulo $e$ and then modulo $f$ gives the two
claimed divisibilities. No coprimality between $e$ and $f$ is needed.

### A4.55 Size of the two quotients

**Plain statement:** Put $R=N/H^4\ge1$. Then

$$
R eK^2<\min(v,u-1),\qquad R fL^2<\min(u,v-1).       \tag{3}
$$

**Proof idea:** The positive quotient gives a strict bound directly.
For the negative quotient, first bound $L$ crudely. The size of $u$
from the positive quotient then absorbs the extra term on the other
side. The distinct coordinates leave at least one unit of slack.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Positive.opposite_bounds`](../lean/drafts/UnitHeightSlack.lean) — All four inequalities after clearing the height denominator.

**Proof.** The first half of (2) gives
$NeK^2=(u^2-ve)(vu^2-v^2e-Ku)<vu^4$, since both factors are
positive. Hence $u^4>H^3$. The second half yields

$$
NfL^2=(v^2-uf)(uv^2-u^2 f+vL)<uv^4+v^3L.
$$

Consequently $L^2<H+L/H$. First $L\le H$, since for $L>H\ge2$
we have $H+L/H<2L\le L^2$. Then $L^2\le H$ by integrality.
Now $vL\le H^{3/2}<u^2\le u^2f$, so $NfL^2<uv^4$.

Dividing by $H^4$ gives the bounds $v,u$ respectively and
implies $u,v\ge2$. To get the additional slack, if $u=H$ use
$v\le u-1$. Otherwise $vu^4/H^4\le u^4/H^3\le u-1$ since
$u^3\le(u-1)(u+1)^2$ for $u\ge2$. The same argument with the
coordinates exchanged finishes (3).

### A4.56 A height obstruction for two assignments

**Plain statement:** For every primitive unit representative of height
$H\ge2$ admitting two distinct assignments, $N^3<H^{13}$. In
particular, away from the height-one classes this holds at the minimum
rational height. The theorem leaves the Brocard target at height one
untouched.

**Proof idea:** If the proposed inequality fails then the scale $R$
is large enough to control a second application of the congruences.
The first pair forces $h,j$ positive. The second pair requires a
positive multiple of $e$ in a short interval. All cases except unit
quotients give a contradiction immediately. For unit quotients
both congruences together leave just two small numerical cases.

**Proof.** Suppose $N^3\ge H^{13}$, so that $R^3\ge H$. The preceding
same-sign result reduces the argument to A4.54–55. In particular

$$
K^2e,\ L^2 f < H/R\le R^2,\qquad K,L<R.
$$

By (1) we have $j\ge1$ and $h\ge0$ because $K^2<u$. If $h=0$
then $e\mid K^2$ forces $e=1$ by coprimality. But then

$$
v\le fK+L^2\le fKL^2+1<R fL^2+1<v,
$$

a contradiction. Thus $h\ge1$. Equations (1) and (3) give

$$
h<\frac{e}{LR},\qquad j<\frac{f/K+1/f}{R}.
$$

Hence $e>LR$, $K^2 L<R$, and

$$
\frac{KL^2}{e}<\frac{KL}{R}<\frac1K,\qquad
 \frac{hj}{e}<\frac1{KL^3}+\frac1{LfR^2}.            \tag{4}
$$

If $K\ge L$, the second estimate improves to $hj/e<1/(KL^3)$.
Indeed

$$
uvhj=e^2f^2KL+ef(L^3-K^3)-K^2L^2\le e^2f^2KL.
$$

Use $uv>R^2efK^2L^2$ from (3) and $fL^2<R^2$.

For $K\ge L$ with $K\ge2$, (4) with this improvement gives
$0<hj+KL^2<e$, impossible. If $K<L$ then $L\ge2$ and $R>L$.
The bound for $j$ forces $f\ge2$, since $f=1$ would give $j<2/R$.
For $K=1$ we have $KL/R<1/\sqrt f\le1/\sqrt2<3/4$.
For $K\ge2$ we already have $KL/R<1/K\le1/2$. Now
$hj/e<1/8+1/16$, so the same positive multiple is again below $e$.

Finally let $K=L=1$. Then
$0<hj=(e^2 f^2-1)/(uv)<ef/R^2<\min(e,f)$.
Since $f\mid hj-1$, we obtain $h=j=1$, and $e\mid hj+1$
forces $e=2$. Thus $u=2f-1$, $v=2f+1=H$, and $f\ge2$.
By (3), $Rf<2f-1$, so $R<2$ and $2f+1<8$. For $f=2,3$ we have
$(2f-1)^3<(2f+1)f^3\le R^3f^3$, contradicting the same bound.

This gives successive height exponents $5,13/3,4$ for the existence
of one, two and three assignments at height at least two. Only the
first exponent is known here to be optimal. No existence of triples
is asserted.
