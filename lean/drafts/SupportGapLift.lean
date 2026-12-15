import Mathlib

/-!
Claim B8.98. At depth k the lifted exchange test is equivalent to
divisibility of the signed gap by the kth power of the unmoved cofactor.

Uncompiled draft. Here V = q z, a D = U z, E = q a, and the prescribed
sign is σ. The equivalence does not require the factors to be positive.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- This sequence depends only on the two reference blocks. -/
def residue (U V : ℤ) : ℕ → ℤ
  | 0 => 0
  | k + 1 => V * residue U V k ^ 2 - U

private theorem next_error {b q U z a G : ℤ} (h : b + U * z = q * b ^ 2 - a * G)
    (k : ℕ) :
    ∃ T S : ℤ, b - residue U (q * z) (k + 1) * z =
      q ^ (k + 1) * T - a * (1 + q * S) * G := by
  induction k with
  | zero =>
    refine ⟨b ^ 2, 0, ?_⟩
    rw [residue, residue]
    linear_combination h
  | succ k ih =>
    obtain ⟨T, S, ht⟩ := ih
    let R := residue U (q * z) (k + 1)
    refine ⟨T * (b + R * z), (1 + q * S) * (b + R * z), ?_⟩
    rw [residue, pow_succ q (k + 1)]
    dsimp only [R]
    linear_combination h + q * (b + residue U (q * z) (k + 1) * z) * ht

/-- The gap test works for either sign and includes depth zero. -/
theorem gap_lift_iff {q U z a D σ : ℤ} (hz : z ≠ 0) (ha : IsCoprime q a)
    (hD : a * D = U * z) (hσ : σ ^ 2 = 1) (k : ℕ) :
    (q * z) ^ k ∣ z ^ k * (σ * a - residue U (q * z) k * z) ↔
      q ^ k ∣ q * a - D - σ := by
  rw [mul_pow, mul_comm (q ^ k), mul_dvd_mul_iff_left (pow_ne_zero _ hz)]
  cases k with
  | zero => simp
  | succ k =>
    have h : σ * a + U * z = q * (σ * a) ^ 2 - a * (q * a - D - σ) := by
      linear_combination -hD - q * a ^ 2 * hσ
    obtain ⟨T, S, ht⟩ := next_error h k
    have hc : IsCoprime q (1 + q * S) := ⟨-S, 1, by ring⟩
    have hunit : IsCoprime (q ^ (k + 1)) (a * (1 + q * S)) :=
      (ha.mul_right hc).pow_left
    rw [ht, dvd_sub_right (dvd_mul_right _ T)]
    exact ⟨hunit.dvd_of_dvd_mul_left, fun hd => dvd_mul_of_dvd_right hd _⟩

/-- Every exact assignment passes every lift, even when q = 1. -/
theorem exact_passes {q U z a D σ : ℤ} (hz : z ≠ 0) (ha : IsCoprime q a)
    (hD : a * D = U * z) (hσ : σ ^ 2 = 1) (he : q * a - D = σ) (k : ℕ) :
    (q * z) ^ k ∣ z ^ k * (σ * a - residue U (q * z) k * z) := by
  rw [gap_lift_iff hz ha hD hσ, he, sub_self]
  exact dvd_zero _

/-- A small signed gap is fully detected by the congruence. -/
theorem exact_of_small_gap {q U z a D σ : ℤ} (hz : z ≠ 0) (ha : IsCoprime q a)
    (hD : a * D = U * z) (hσ : σ ^ 2 = 1) (k : ℕ)
    (hsize : |q * a - D - σ| < q ^ k)
    (htest : (q * z) ^ k ∣ z ^ k * (σ * a - residue U (q * z) k * z)) :
    q * a - D = σ := by
  have hd := (gap_lift_iff hz ha hD hσ k).mp htest
  by_contra hne
  exact hsize.not_ge (Int.le_of_dvd (abs_pos.mpr (sub_ne_zero.mpr hne))
    ((dvd_abs _ _).mpr hd))

end Brocard.Draft.Support
