import Mathlib
import Brocard.Models.LeastRoot

/-!
Claim R3.6: the least root does not decrease when the modulus grows.
-/

namespace Brocard.RootTransport

/-- The positive-root minimum can only increase as the modulus grows. -/
theorem first_mono {M a : ℕ} (hM : 0 < M) (ha : 0 < a) :
    firstRoot M hM ≤ firstRoot (M*a) (Nat.mul_pos hM ha) := by
  obtain ⟨hp,hd⟩ := first_spec (Nat.mul_pos hM ha)
  exact first_le hM hp (dvd_trans (dvd_mul_right _ _) hd)

end Brocard.RootTransport
