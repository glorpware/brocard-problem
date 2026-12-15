import Mathlib

/-!
Claim E3.122. An upper bound H for the exceptional count
charges at most 2n in weight above H log n. With the prescribed
two cutoffs, the remaining regular weight is at least n.

Uncompiled draft. We normalize all weights by n. U and V
are log(c X) and log(H log n). The tail estimate and the
combined capacity after losses are explicit inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset

theorem regular_weight {α : Type*} (T : Finset α) (w : α → ℝ)
    {H L U V d κ cap A : ℝ} (hh : 0 < H) (ht : T.card ≤ H)
    (hw : ∀ p ∈ T, w p ≤ 2 / H)
    (hshift : 2 * (U - d) + V = L)
    (hsave : 3 ≤ L / 2 - d / 2 + κ - cap)
    (hbudget : (L - U) / 2 + (L - V) / 4 + κ ≤ cap + A + ∑ p ∈ T, w p) :
    1 ≤ A := by
  have he : ∑ p ∈ T, w p ≤ ∑ _p ∈ T, 2 / H := sum_le_sum hw
  rw [sum_const, nsmul_eq_mul, ← mul_div_assoc] at he
  have hu : (T.card : ℝ) * 2 / H ≤ 2 := (div_le_iff₀ hh).mpr (by linarith)
  linarith only [hshift, hsave, hbudget, he, hu]

end Brocard.Draft.CrossResidue
