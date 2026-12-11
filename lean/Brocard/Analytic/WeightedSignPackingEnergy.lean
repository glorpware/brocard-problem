import Mathlib

/-!
# Weighted sign-packing scalar consequence

Claim C5.21.

The weighted sign-vector argument supplies an expanded energy inequality:
the aligned coordinate contributes K ^ 2 * w, each diagonal entry contributes
M, and each distinct ordered pair contributes at most E.

This file proves only the scalar consequence of that energy inequality. It
does not construct the sign vectors, prove their arithmetic pair bound, or
formalize the parity refinement or the global counting argument.

Proof-source status: draft. The pinned Lean 4.24.0 toolchain was unavailable
when this source was written; no successful build or axiom audit is claimed.
-/

namespace Brocard.Analytic

/-- The scalar packing bound after the nonempty-family energy inequality.

The positive row count is needed to cancel K; the strict gap E < w
is needed to divide by the aligned mass minus the pairwise ceiling.
-/
theorem weighted_sign_packing_of_energy
    {K M E w : ℝ}
    (hK : 0 < K)
    (hE : E < w)
    (henergy : K ^ 2 * w ≤ K * M + K * (K - 1) * E) :
    K ≤ (M - E) / (w - E) := by
  have hden : 0 < w - E := sub_pos.mpr hE
  apply (le_div_iff₀ hden).2
  by_contra hcontra
  have hstrict : 0 < K * (K * (w - E) - (M - E)) :=
    mul_pos hK (sub_pos.mpr (lt_of_not_ge hcontra))
  nlinarith only [henergy, hstrict]

/-- Natural row counts, including the empty family.

The mass condition w ≤ M handles the empty case. It is automatic when
M is the sum of nonnegative coordinate weights and w is one of them.
-/
theorem weighted_sign_packing_card_bound
    (K : ℕ) {M E w : ℝ}
    (hE : E < w)
    (hwM : w ≤ M)
    (henergy :
      (K : ℝ) ^ 2 * w ≤ (K : ℝ) * M + (K : ℝ) * ((K : ℝ) - 1) * E) :
    (K : ℝ) ≤ (M - E) / (w - E) := by
  by_cases hK : K = 0
  · subst K
    simp only [Nat.cast_zero]
    exact div_nonneg
      (sub_nonneg.mpr (le_trans (le_of_lt hE) hwM))
      (le_of_lt (sub_pos.mpr hE))
  · have hKr : (0 : ℝ) < (K : ℝ) := by
      exact_mod_cast (Nat.pos_of_ne_zero hK)
    exact weighted_sign_packing_of_energy hKr hE henergy

end Brocard.Analytic
