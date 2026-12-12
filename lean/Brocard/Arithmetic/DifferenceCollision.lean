import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Algebra.Ring.Divisibility.Basic
import Mathlib.Tactic.Linarith

/-!
Claim A4.12: For positive integer factor pairs of N with b₁ < b₂, their
differences b − a agree modulo N exactly when b₁ = 1 and b₂ = a₂ + 1,
or a₂ = 1 and a₁ = b₁ + 1. No coprimality assumption is needed.
-/

namespace Brocard

/-- Only the two endpoint pairs can collide with an adjacent pair. -/
theorem difference_collision_iff {a₁ b₁ a₂ b₂ N : ℤ}
    (ha₁ : 0 < a₁) (hb₁ : 0 < b₁) (ha₂ : 0 < a₂) (hb₂ : 0 < b₂)
    (h₁ : a₁ * b₁ = N) (h₂ : a₂ * b₂ = N) (hb : b₁ < b₂) :
    N ∣ (b₂ - a₂) - (b₁ - a₁) ↔
      (b₁ = 1 ∧ b₂ = a₂ + 1) ∨ (a₂ = 1 ∧ a₁ = b₁ + 1) := by
  constructor
  · intro hd
    have ha : a₂ < a₁ := by
      by_contra! h
      have hlt : a₁ * b₁ < a₂ * b₂ :=
        lt_of_lt_of_le (mul_lt_mul_of_pos_left hb ha₁)
          (mul_le_mul_of_nonneg_right h hb₂.le)
      omega
    have hma : a₁ ≤ N := by
      nlinarith only [h₁, mul_nonneg ha₁.le (show 0 ≤ b₁ - 1 by omega)]
    have hmb : b₂ ≤ N := by
      nlinarith only [h₂, mul_nonneg (show 0 ≤ a₂ - 1 by omega) hb₂.le]
    have hgap := Int.eq_zero_of_abs_lt_dvd (dvd_sub hd (dvd_refl N))
      (abs_lt.mpr ⟨by omega, by omega⟩)
    by_cases h : b₁ = 1
    · rw [h, mul_one] at h₁
      exact Or.inl ⟨h, by omega⟩
    by_cases k : a₂ = 1
    · rw [k, one_mul] at h₂
      exact Or.inr ⟨k, by omega⟩
    have ht : 2 * a₁ ≤ N := by
      nlinarith only [h₁, mul_nonneg ha₁.le (show 0 ≤ b₁ - 2 by omega)]
    have hu : 2 * b₂ ≤ N := by
      nlinarith only [h₂, mul_nonneg (show 0 ≤ a₂ - 2 by omega) hb₂.le]
    omega
  · intro h
    suffices (b₂ - a₂) - (b₁ - a₁) = N by rw [this]
    rcases h with ⟨h, _⟩ | ⟨h, _⟩
    · rw [h, mul_one] at h₁
      omega
    · rw [h, one_mul] at h₂
      omega

end Brocard
