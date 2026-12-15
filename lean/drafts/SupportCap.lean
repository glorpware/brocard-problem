import Mathlib

/-!
Claim B8.122. Two sets of size K bound all contributions above the
rank 2K. A common cap reaches the remaining weight up to the sum
of the rounding errors.

Uncompiled draft. Indices start at zero. The inputs are the
logarithmic weights and the cost Z in logarithmic units.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Finset

/-- The upper bound holds after any reordering caused by trimming. -/
theorem cap_upper {L K : ℕ} {Z : ℝ} (w x : ℕ → ℝ) (hk : 2 * K ≤ L)
    (hx : ∀ i, x i ≤ w i)
    (hZ : ∀ S : Finset ℕ, S ⊆ range L → S.card ≤ K → ∑ i ∈ S, x i ≤ Z) :
    (∑ i ∈ range L, x i) - 2 * Z ≤ ∑ i ∈ Ico (2 * K) L, w i := by
  have h₁ := hZ (range K) (range_mono (by omega)) (by simp)
  have h₂ := hZ (Ico K (2 * K))
    (by intro i hi; exact mem_range.mpr ((mem_Ico.mp hi).2.trans_le hk))
    (by rw [Nat.card_Ico]; omega)
  have h₃ : ∑ i ∈ Ico (2 * K) L, x i ≤ ∑ i ∈ Ico (2 * K) L, w i :=
    sum_le_sum fun i _ => hx i
  rw [range_eq_Ico] at h₁ ⊢
  have hl := sum_Ico_consecutive x (Nat.zero_le K) (show K ≤ 2 * K by omega)
  have hr := sum_Ico_consecutive x (Nat.zero_le (2 * K)) hk
  linarith only [h₁, h₂, h₃, hl, hr]

/-- Here B is the logarithm of the cap and e bounds each rounding loss. -/
theorem cap_lower {L K : ℕ} {Z B : ℝ} (w x e : ℕ → ℝ) (hk : 2 * K ≤ L)
    (hx : ∀ i < 2 * K, B - e i ≤ x i)
    (ht : ∀ i ∈ Ico (2 * K) L, x i = w i) (hZ : Z ≤ K * B) :
    (∑ i ∈ Ico (2 * K) L, w i) - (∑ i ∈ range (2 * K), e i) ≤
      (∑ i ∈ range L, x i) - 2 * Z := by
  have h₁ : ∑ i ∈ range (2 * K), (B - e i) ≤ ∑ i ∈ range (2 * K), x i :=
    sum_le_sum fun i hi => hx i (mem_range.mp hi)
  have h₂ : ∑ i ∈ Ico (2 * K) L, x i = ∑ i ∈ Ico (2 * K) L, w i :=
    sum_congr rfl ht
  rw [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul] at h₁
  push_cast at h₁
  have h₃ := sum_Ico_consecutive x (Nat.zero_le (2 * K)) hk
  simp only [range_eq_Ico] at h₁ ⊢
  linarith only [h₁, h₂, h₃, hZ]

end Brocard.Draft.Support
