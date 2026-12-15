# A quartic height test for triple fibers

For $N>1$ a product of pairwise coprime blocks greater than one,
put $ab=N$ by assigning each block to one of the two factors.
A target $u/v$ has coprime nonzero integer coordinates, both prime to
$N$. It accepts a factorization when $a\mid vb-u$ and $b\mid ua+v$.
Let $H=\max(|u|,|v|)$. We use the definitions of
[TD1 and TD9](../docs/research/web-full-unit-triple-descent.md).
The calculations below are AI-written. They concern arbitrary unit
targets, including moduli that are not factorials.

### A4.52 A congruence for same-sign assignments

**Plain statement:** Suppose $H\ge2$ and $N\ge H^4$. For accepted
assignments with positive quotient $K=(u^2a-v^2b+uv)/N$, normalize
$v>0$ and put $e=(vb-u)/a$. Then all the products $Ke$ are the
same positive integer, at most $v$.

**Proof idea:** A first cancellation bounds $b$ by $u^2/K$.
A second identity fixes $NKe$ modulo $v$. The size bound places
all the integers $Ke$ in a single interval of length $v-1$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Positive.common_product`](../lean/drafts/UnitHeightProducts.lean) — The bound is product_le.

**Proof.** The two defining congruences give the divisibility by
$ab=N$ because $a,b$ are coprime. Put $U=|u|$, $V=v$. Directly,

$$
Kb=u^2-Ve,\qquad Ne=b(Vb-u).
$$

If $e=0$ then $u=Vb$ forces $V=b=1$ by primitivity and the unit
condition, impossible. If $e<0$, then $N\le b(u-Vb)\le U^2/(4V)$,
also impossible. Thus $e\ge1$ and $b<U^2/K$. In particular $U^2>V$.
Now

$$
NKe=(u^2-Ve)(Vb-u)\equiv-u^3\pmod V,
 \qquad 0<Ke<\frac{VU^4/K+U^3}{N}\le V/K+1/H.
 \tag{1}
$$

Therefore $1\le Ke\le V$. As $N$ is a unit modulo $V$, the residue
determines the product even for $V=1$.

### A4.53 At most two assignments at the fourth-power threshold

**Plain statement:** Any target with at least three assignments satisfies
$N<H^4$. This holds in particular at its minimum rational height.
It strengthens the bound $N^2<4H^9$ of TD9 for triple fibers.

**Proof idea:** Two assignments would have the same sign of $K$.
After complementing if necessary, use A4.52 to equate their products
$Ke$. Subtract the resulting cubic equations in $e$. A size estimate
excludes larger quotients. The remaining pair of quotients forces
$|u|=7$, which improves the estimate enough to finish.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.UnitHeight.Positive.factors_unique`](../lean/drafts/UnitHeightCollision.lean) — An integer version of the argument bounds the error after clearing denominators. For K = 2 it gives |u| = 7 and 32ve < 343, hence ve ≤ 10.
- [`Brocard.Draft.UnitHeight.Assignment.at_most_two`](../lean/drafts/UnitHeightFiber.lean) — This handles primitive coordinates with v > 0 and |u| ≠ v. The height-one case is separate.

**Proof.** Height one gives the classes $1,-1$,
which coincide modulo two. For $+1$,
$N\mid a-b+1$ leaves $b=1$ or $b=a+1$, each unique, and
complementation handles $-1$. For $H\ge2$, $K=0$ would imply
$u\mid v^2b$ and $v\mid u^2a$, so both coordinates would be units
in $\mathbb Z$. The function
$K(b)=u^2/b-v^2b/N+uv/N$ is strictly decreasing. A triple gives
two distinct nonzero quotients of the same sign. The substitution
$(a,b,u,v)\mapsto(b,a,-v,u)$ reverses their signs. Negating both
coordinates together preserves the quotients. Thus take $K>L>0$,
$V=v>0$.

Assume $N\ge H^4$. Write $t=Ke=Lf$ as in A4.52. Then
$1\le L<K\le t\le V\le H$ and $f/e=K/L=z>1$.
Multiplying (1)'s identity by $t$ gives

$$
Nt^2=Ve(u^2-Ve)^2-ut(u^2-Ve).
$$

The same expression with $f$ in place of $e$ has the same value.
Subtract and divide by $V(e-f)\ne0$ to obtain

$$
u^4-2u^2V(e+f)+V^2(e^2+ef+f^2)+ut=0. \tag{2}
$$

Put $\alpha=Ve/U^2$ and $p=UV/H^2$. Primitivity gives
$U\ne V$, so $p\le1-1/H$. From (1),

$$
\alpha<\frac{p^2}{K^2}+\frac{p}{KH^2}<\frac1{K^2},
 \qquad \frac{t}{U^3}<\frac{UV/K+1}{N}\le\frac1{H^2}.
$$

Indeed $p^2+pK/H^2\le p(p+1/H)\le p<1$. After division by $u^4$,
the left side of (2) is

$$
1-2(1+z)\alpha+(1+z+z^2)\alpha^2+t/u^3.
$$

For $K\ge3$ it exceeds $1-2(K+1)/K^2-1/H^2\ge0$, impossible.

For $K=2$ we have $L=1$, $f=2e$. Reducing (2) modulo $U$
gives $U\mid7V^2e^2$. Since $ae=Vb-u$ and $U$ is coprime to
$Vb$, it is also coprime to $e$. Hence $U=7$ by $U^2>V$.
If $H=7$ then $V\le6$, and otherwise $H\ge8$, so $p\le7/8$ in
both cases. Now $\alpha<49/256+1/98<5/24$. On $[0,5/24]$,
$1-6\alpha+7\alpha^2$ decreases to $31/576>1/49$.
Even subtracting $t/U^3<1/H^2\le1/49$ cannot yield zero.

**Scope.** The conclusion is an upper bound on the size of a fiber.
For $N=n!/4$, $n\ge4$, with one block per complete prime power, a
second assignment at target one is equivalent to the Brocard case
$ab=n!/4$, $b=a+1$. The argument leaves that assignment possible.
No existence or optimality of the fourth power is claimed.
