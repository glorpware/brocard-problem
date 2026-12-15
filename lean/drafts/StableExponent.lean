import Mathlib

/-!
Claims B8.149 and B8.151. An integer in the stable interval has
the same quotient throughout the index window and exceeds the
moving lower endpoint when the cutoff factor is large enough.

Uncompiled draft. For primes above the square root there is only
one Legendre floor. The distribution of primes is a separate input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

theorem stable_exponent {p N H i k J : ℕ} (hlo : k * p ≤ N)
    (hhi : N + H < (k + 1) * p) (hi : N ≤ i) (hj : i ≤ N + H)
    (hcut : k + 1 ≤ J) :
    i / p = k ∧ i < J * p := by
  have h := hj.trans_lt hhi
  exact ⟨Nat.div_eq_of_lt_le (hlo.trans hi) h,
    h.trans_le (Nat.mul_le_mul_right p hcut)⟩

end Brocard.Draft.Support
