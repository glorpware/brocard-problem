import Mathlib

/-!
Claim E3.87. If c₄ and Δ of an integral equation are coprime then
the equation is minimal over a discrete valuation ring. The signed
Frey model and its degree-two quotient both have this certificate.

Uncompiled draft. Minimality uses Mathlib's multiplicative valuation
on the fraction field. This calculation does not give a conductor.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open WeierstrassCurve

section Integral

variable {R : Type*} [CommRing R] {K : Type*} [Field K] [Algebra R K]

/-- Every change to another integral equation has integral inverse twelfth power. -/
theorem inverse_scale_integral (W : WeierstrassCurve R) (h : IsCoprime W.c₄ W.Δ)
    (C : VariableChange K) (hi : WeierstrassCurve.IsIntegral R (C • W.baseChange K)) :
    ∃ r : R, algebraMap R K r = (↑(C.u⁻¹) : K) ^ 12 := by
  obtain ⟨a, b, hab⟩ := (show IsCoprime (W.c₄ ^ 3) W.Δ from h.pow_left)
  obtain ⟨V, hV⟩ := hi.integral
  have hc : algebraMap R K V.c₄ = (↑(C.u⁻¹) : K) ^ 4 * algebraMap R K W.c₄ := by
    calc
      _ = (V.baseChange K).c₄ := (map_c₄ _ _).symm
      _ = (C • W.baseChange K).c₄ := by rw [hV]
      _ = _ := by simp only [variableChange_c₄, baseChange, map_c₄, Units.val_pow_eq_pow_val]
  have hd : algebraMap R K V.Δ = (↑(C.u⁻¹) : K) ^ 12 * algebraMap R K W.Δ := by
    calc
      _ = (V.baseChange K).Δ := (map_Δ _ _).symm
      _ = (C • W.baseChange K).Δ := by rw [hV]
      _ = _ := by simp only [variableChange_Δ, baseChange, map_Δ, Units.val_pow_eq_pow_val]
  refine ⟨a * V.c₄ ^ 3 + b * V.Δ, ?_⟩
  have hm := congrArg (algebraMap R K) hab
  simp only [map_add, map_mul, map_pow, map_one] at hm
  rw [map_add, map_mul, map_mul, map_pow, hc, hd]
  linear_combination (↑(C.u⁻¹) : K) ^ 12 * hm

end Integral

open IsDiscreteValuationRing IsDedekindDomain.HeightOneSpectrum

section Minimal

variable {R : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
variable (K : Type*) [Field K] [Algebra R K] [IsFractionRing R K]

theorem minimal_by_coprime (W : WeierstrassCurve R) (h : IsCoprime W.c₄ W.Δ) :
    IsMinimal R (W.baseChange K) := by
  letI : WeierstrassCurve.IsIntegral R (W.baseChange K) := ⟨W, rfl⟩
  refine ⟨⟨by rw [one_smul]; infer_instance, ?_⟩⟩
  intro C hc _
  letI : WeierstrassCurve.IsIntegral R (C • W.baseChange K) := hc
  obtain ⟨r, hr⟩ := inverse_scale_integral W h C hc
  rw [one_smul]
  change (valuation_Δ_aux R (C • W.baseChange K)).val ≤ (valuation_Δ_aux R (W.baseChange K)).val
  rw [valuation_Δ_aux_eq_of_isIntegral, valuation_Δ_aux_eq_of_isIntegral]
  simp only [variableChange_Δ, Units.val_pow_eq_pow_val]
  rw [← hr, map_mul]
  exact mul_le_of_le_one_left zero_le' (valuation_le_one (maximalIdeal R) r)

end Minimal

section Models

variable {R : Type*} [CommRing R]

/-- The parameter A = 32w keeps both models polynomial over R. -/
def signedModel (w : R) : WeierstrassCurve R := ⟨1, -8 * w, 0, -2 * w, 0⟩

def quotientModel (w : R) : WeierstrassCurve R :=
  ⟨1, 16 * w, 0, 2 * w * (32 * w + 6), 2 * w * (8 * w + 1)⟩

theorem signed_coprime (w : R) : IsCoprime (signedModel w).c₄ (signedModel w).Δ := by
  refine ⟨1 - 32 * w * (32 * w + 1), 256, ?_⟩
  simp only [c₄, Δ, b₂, b₄, b₆, b₈, signedModel]
  ring

theorem quotient_coprime (w : R) : IsCoprime (quotientModel w).c₄ (quotientModel w).Δ := by
  let A := 32 * w
  have hc : (quotientModel w).c₄ = A ^ 2 - 14 * A + 1 := by
    simp only [c₄, b₂, b₄, quotientModel, A]
    ring
  have hd : (quotientModel w).Δ = -(2 * w) * (A + 1) ^ 4 := by
    simp only [Δ, b₂, b₄, b₆, b₈, quotientModel, A]
    ring
  rw [hc, hd]
  have h₁ : IsCoprime (A ^ 2 - 14 * A + 1) (2 * w) :=
    ⟨1, 16 * (14 - A), by dsimp only [A]; ring⟩
  have h₂ : IsCoprime (A ^ 2 - 14 * A + 1) (A + 1) :=
    ⟨-(2 * w), 1 + 2 * w * (A - 15), by dsimp only [A]; ring⟩
  exact h₁.neg_right.mul_right h₂.pow_right

variable [IsDomain R] [IsDiscreteValuationRing R]
variable (K : Type*) [Field K] [Algebra R K] [IsFractionRing R K]

theorem signed_minimal (w : R) : IsMinimal R ((signedModel w).baseChange K) :=
  minimal_by_coprime K _ (signed_coprime w)

theorem quotient_minimal (w : R) : IsMinimal R ((quotientModel w).baseChange K) :=
  minimal_by_coprime K _ (quotient_coprime w)

end Models

end Brocard.Draft.Frey
