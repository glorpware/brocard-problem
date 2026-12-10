import Mathlib

/-!
Claim V1.3. If W divides four times the lower factor x²−1 in
F = 4x²(x²−1), the mass test W² > 4F is impossible.
-/

namespace Brocard.Carries

theorem double_bound {A W F : ℕ} (ha : 0 < A) (hf : F = 4 * (A + 1) * A)
    (hw : W ∣ 4 * A) : W ^ 2 < 4 * F := by
  have h := Nat.le_of_dvd (by omega : 0 < 4 * A) hw
  calc
    W ^ 2 ≤ (4 * A) ^ 2 := Nat.pow_le_pow_left h 2
    _ < 4 * F := by rw [hf]; nlinarith

end Brocard.Carries
