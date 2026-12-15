# A uniform minimality test for the two signed models

Use the signed curve of [AD1 and AD8](E-archimedean-degree.md).
This is an AI-written algebraic argument for the minimality step.
The calculation of the conductor and the comparison of periods
in the source manuscript require additional facts.

### E3.87 A certificate of minimality over a discrete valuation ring

**Plain statement:** Over a discrete valuation ring $R$ with fraction
field $K$, let $W$ be an integral Weierstrass equation. If $c_4$ and
$\Delta$ generate the unit ideal of $R$, no admissible change over $K$
to another integral equation can decrease the order of its discriminant.
Both models (5) and (45) of the degree manuscript have this certificate
for $A=32w$ with $w\in R$. In arbitrary residue or field
characteristic we take $a_1=1,a_3=0$ and use the polynomial triples
$(a_2,a_4,a_6)=(-8w,-2w,0)$ and $(16w,2w(A+6),2w(8w+1))$
respectively.

**Proof idea:** Take a Bézout identity for $c_4^3$ and $\Delta$.
Both have weight twelve, so applying the same coefficients after a
change expresses the inverse twelfth power of the scale as an integer.
This is exactly the factor multiplying the discriminant.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.minimal_by_coprime`](../lean/drafts/MinimalByBezout.lean) — The two applications are signed_minimal and quotient_minimal.

**Proof.** Write $a c_4^3+b\Delta=1$ in $R$. Such $a,b$ exist by cubing
a Bézout relation for $c_4,\Delta$ and collecting the multiples of
$\Delta$. Under $x=s^2X+r,\ y=s^3Y+s^2tX+u$ with $s\ne0$, the transformed
invariants are $c_4'=s^{-4}c_4$ and $\Delta'=s^{-12}\Delta$ by substitution.
These are also the identities `WeierstrassCurve.variableChange_c₄` and
`WeierstrassCurve.variableChange_Δ` in the pinned
[Mathlib source](https://github.com/leanprover-community/mathlib4/blob/f897ebcf72cd16f89ab4577d0c826cd14afaafc7/Mathlib/AlgebraicGeometry/EllipticCurve/VariableChange.lean#L206-L218).
Thus $s^{-12}=a(c_4')^3+b\Delta'\in R$ if the new coefficients are
integral. This proves $\Delta'\in\Delta R$. For singular equations the
ideal inclusion still holds, with no assertion of an elliptic curve.

For (5), put $N=A(A+1)$. By the [invariant identities](../lean/Brocard/Geometry/FactorialFreyIdentities.lean)
`Brocard.FactorialFrey.original_invariants` and `quotient_invariants`
under E3.3 we have $c_4=N+1$
and $256\Delta=N^2$. The identity $(1-N)c_4+256\Delta=1$ suffices.
For (45), $c_4=A^2-14A+1$, $\Delta=-2w(A+1)^4$. Modulo $2w$ the
coefficient $c_4$ is one, and modulo $A+1$ it equals $16$, whose
inverse there is $-2w$. These identities are valid over any $R$ and
show that $c_4$ is coprime to both factors of the discriminant. No
division by two is used in the certificates.
