# From a second alternating form to exact order four

Use [E3.102](E-signed-radical.md) and its notation. Thus $b=a+1$,
$a>0$, $32\mid ab$, and there is an odd prime $3\bmod4$ with
odd valuation in $ab$. For $D=\pm1$ let $E_D,C_D$ be the curves
in [E3.93](E-twist-pairing.md), with isogenies $\phi:E_D\to C_D$
and $\widehat\phi:C_D\to E_D$. Write $X_E,X_C$ for the two-primary
parts of the Tate–Shafarevich groups over $\mathbb Q$. The argument
also works for $D=1$ without the odd prime assumption provided
$ab$ is nonsquare, using [E3.66, 72, 75](E-selmer-growth.md) instead.
These are AI-written deductions.

### E3.127 The next image and an orthogonal summand

**Plain statement:** Write $W_D=\operatorname{Sel} _ 2(E_D)$ for
the first radical under E3.102 and
$L_k=\operatorname{im}(\operatorname{Sel} _ {2^k}(C_D)\to \operatorname{Sel} _ 2(C_D))$. The ordinary Cassels–Tate form on
$W_D$ descends through $\phi$ to $L_2$ with radical $L_3$ there.
If it has binary rank $s$, then

$$
s=\dim L_2-\dim L_3,\qquad
 (\mathbb Z/4\mathbb Z)^s\ \text{splits off orthogonally in }X_C.
$$

The summand can be made orthogonal to any fixed nondegenerate
elementary summand of $X_C[2]$. No primitive vector in the
order-four summand has a half in $X_C$.

**Proof idea:** On Tate–Shafarevich groups $\phi$ identifies $X_E$
with $2X_C$. On the rational part the vanishing of the first
isogeny Selmer group makes the map onto. Annihilation by the second form is exactly
divisibility by two on $X_E$, hence divisibility by four on $X_C$.
Lift a nonsingular block through $\widehat\phi$ and use adjointness
to check its pairing modulo four.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.torsion_layer`](../lean/drafts/TorsionLayer.lean) — The image of doubles of four-torsion as quadruples of eight-torsion, given the maps and their properties.
- [`Brocard.Draft.Frey.perfect_lift`](../lean/drafts/PerfectLift.lean) — Lifting invertibility to a finite endomorphism when doubles and two-torsion both equal the kernel of reduction.

**Proof.** By E3.102 and its proof, $\operatorname{Sel} _ \phi(E_D)=0$,
$\phi$ is injective on $X_E$, $\widehat\phi$ maps $X_C$ onto $X_E$
and $\phi(X_E)=2X_C$. Write $q:W_D\to\operatorname{Sel} _ 2(C_D)$
for the map induced by $\phi$ on two-torsion. On rational points
$C_D(\mathbb Q)/\phi E_D(\mathbb Q)$ injects into the zero Selmer
group. Thus $q$ has every rational class in its image. The Kummer
sequences map onto $X_E[2]$ and $X_C[2]$. The image of $q$ above
the rational classes is therefore

$$
\phi(X_E[2])=2X_C[4].
$$

More precisely it is the full inverse image of this subgroup.
Likewise $L_k$ is the full inverse image of $2^{k-1}X_C[2^k]$,
since reduction on rational classes is surjective. Hence
$q(W_D)=L_2$, and $\ker q$ consists of rational classes by
injectivity on $X_E$. The ordinary form, pulled back from $X_E$,
descends to $L_2$.

Use [Fisher, Theorem 3.1](https://arxiv.org/pdf/1509.03234#page=6)
for multiplication by two. The radical on $X_E[2]$ is
$X_E[2]\cap 2X_E=2X_E[4]$, without any finiteness assumption.
Its image under $\phi$ is $4X_C[8]$, so the radical on $L_2$
is $L_3$. This gives the claimed rank. This form on $L_2$ comes from
$E_D$. The ordinary form on $C_D$ vanishes on $L_2$ by the
first radical calculation.

Choose $x_1,\ldots,x_s$ spanning a complement to the radical on
$X_E[2]$ and choose $y_i\in X_C$ with $\widehat\phi y_i=x_i$.
We have $2y_i=\phi x_i$ and $4y_i=0$. The doubles are independent,
so the $y_i$ generate a free module of rank $s$ over
$\mathbb Z/4\mathbb Z$. If required, subtract the pairing
projections onto the prescribed elementary summand. Its elements
are killed by $\widehat\phi$ since $\phi$ is injective and
$\phi\widehat\phi=[2]$. This leaves both relations unchanged.

For the resulting lifts, adjointness [Fisher, Theorem 3.1(i)] gives

$$
2\langle y_i,y_j\rangle_C
 =\langle\phi x_i,y_j\rangle_C=\langle x_i,x_j\rangle_E.
$$

In units of $1/4$ modulo one the matrix on the lifts is invertible
modulo two, hence invertible modulo four. Thus on their finite
span the pairing is perfect. Subtracting the unique representative
of each restricted pairing functional splits off this span, even
if the ambient group is infinite. A primitive vector has a nonzero
coordinate modulo two, so projection rules out a half.

For the source, see Tom Fisher, *Higher descents on an elliptic
curve with a rational 2-torsion point*, Mathematics of Computation
86 (2017), 2493–2518, [§1, exact sequences and §3, Theorem 3.1](https://arxiv.org/abs/1509.03234).
The count alone is also implicit in [§18 of the original manuscript](../docs/research/web-frey-two-selmer-growth.md).
The construction above specifies how to lift a given nondegenerate
block, and which further image its classes miss.
