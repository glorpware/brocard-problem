import Mathlib

/-!
Claim B8.144. Reversing the signs of each pair among three given
blocks guarantees a score at least twice the sum of the two smaller
weights minus the allowed imbalance. A single reversal already
gives twice the corresponding weight minus the imbalance.

Uncompiled draft. The limiting weights and converse bound are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

theorem one_reversal {h X ε : ℝ} (a : ℝ) (hx : |X| ≤ h) (he : |ε| = 1) :
    2 * a - h ≤ |X - 2 * (ε * a)| := by
  have ht := abs_sub X (X - 2 * (ε * a))
  rw [sub_sub_cancel, abs_mul, abs_mul, he, one_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2)] at ht
  linarith only [ht, hx, le_abs_self a]

theorem pair_reversals {a b c h X ε δ η : ℝ} (hab : b ≤ a) (hbc : c ≤ b)
    (hx : |X| ≤ h) (he : |ε| = 1) (hd : |δ| = 1) (hn : |η| = 1) :
    2 * (b + c) - h ≤ max |X - 2 * (ε * a + δ * b)|
      (max |X - 2 * (ε * a + η * c)| |X - 2 * (δ * b + η * c)|) := by
  have alt : ∀ x : ℝ, |x| = 1 → x = 1 ∨ x = -1 := by
    intro x hx'
    exact sq_eq_one_iff.mp (by rw [← sq_abs, hx', one_pow])
  have pair : ε = δ ∨ ε = η ∨ δ = η := by
    rcases alt _ he with h | h <;> rcases alt _ hd with k | k <;>
      rcases alt _ hn with l | l <;> simp [h, k, l]
  rw [le_max_iff, le_max_iff]
  rcases pair with e | e | e
  · left
    rw [← e, ← mul_add]
    exact le_trans (by linarith only [hab, hbc]) (one_reversal (a + b) hx he)
  · right; left
    rw [← e, ← mul_add]
    exact le_trans (by linarith only [hab]) (one_reversal (a + c) hx he)
  · right; right
    rw [← e, ← mul_add]
    exact one_reversal (b + c) hx hd

end Brocard.Draft.Cover
