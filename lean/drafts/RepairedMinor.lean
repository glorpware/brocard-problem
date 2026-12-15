import drafts.PairingMinor

/-!
Claim E3.97. After correcting row parity with one exceptional
coordinate, the regular minor and the even exceptional block
are still jointly nondegenerate.

Uncompiled draft. The modified row block Y can be arbitrary.
The matrix entries and both invertible regular maps are inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

/-- The second equation kills the first coordinate even with an added term Y u. -/
theorem repaired_minor {ι U B : Type*} [Fintype ι]
    [AddCommGroup U] [AddCommGroup B] [Module (ZMod 2) U] [Module (ZMod 2) B]
    (J : B ≃ₗ[ZMod 2] U) (Jt : U ≃ₗ[ZMod 2] B)
    (Y : U →ₗ[ZMod 2] U)
    (X : (ι → ZMod 2) →ₗ[ZMod 2] U) (Xt : U →ₗ[ZMod 2] (ι → ZMod 2))
    (he : Even (Fintype.card ι)) (u : U) (b : B) (z : ι → ZMod 2)
    (h₁ : Y u + J b + X z = 0) (h₂ : Jt u = 0)
    (h₃ : ∀ i, Xt u i + ((∑ j, z j) - z i) = 0) :
    u = 0 ∧ b = 0 ∧ z = 0 := by
  have hu : u = 0 := Jt.injective (h₂.trans (map_zero Jt).symm)
  exact combined_minor J Jt X Xt he u b z (by simpa [hu] using h₁) h₂ h₃

/-- The full positive bound and the two cases of the negative bound.
This form keeps the loss of two on the right to avoid truncated subtraction. -/
theorem signed_sum {j k a b x y : ℕ} (hpar : b % 2 ≤ a % 2)
    (hp : 2 * j + 2 * (b / 2) ≤ x)
    (hn : 2 * k + a + a % 2 ≤ y + 2) :
    2 * (j + k) + a + b ≤ x + y + 2 := by
  omega

end Brocard.Draft.CrossResidue
