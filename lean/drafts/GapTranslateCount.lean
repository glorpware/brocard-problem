import Mathlib

/-!
Claim W1.13. A set of k hits in an interval of span H, with at most
b d pairs at each positive gap d, satisfies
(D+1) k ≤ H + D + 1 + b (D+2 choose 3) for every natural D.

Uncompiled draft. The proof uses the union of the first D+1 translates.
The remaining rounding step is in GapTranslateOptimum.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset

private def shift (T : Finset ℕ) (r : ℕ) := T.image fun i => i + r

private def cover (T : Finset ℕ) : ℕ → Finset ℕ
  | 0 => ∅
  | r + 1 => shift T r ∪ cover T r

private theorem shift_card (T : Finset ℕ) (r : ℕ) : (shift T r).card = T.card :=
  card_image_of_injective _ fun _ _ h => Nat.add_right_cancel h

variable {T : Finset ℕ} {b : ℕ}

private theorem shift_pair
    (hg : ∀ d : ℕ, 0 < d → (T.filter fun i => i + d ∈ T).card ≤ b * d)
    (j d : ℕ) (hd : 0 < d) :
    (shift T (j + d) ∩ shift T j).card ≤ b * d := by
  let s := T.filter fun i => i + d ∈ T
  have hs : shift T (j + d) ∩ shift T j ⊆ shift s (j + d) := by
    intro x hx
    obtain ⟨hl, hr⟩ := mem_inter.mp hx
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hl
    obtain ⟨k, hk, h⟩ := mem_image.mp hr
    have he : i + d = k := by omega
    exact mem_image.mpr ⟨i, mem_filter.mpr ⟨hi, he.symm ▸ hk⟩, rfl⟩
  exact (card_le_card hs).trans ((shift_card s (j + d)).trans_le (hg d hd))

private theorem shift_previous
    (hg : ∀ d : ℕ, 0 < d → (T.filter fun i => i + d ∈ T).card ≤ b * d)
    (r : ℕ) :
    2 * (shift T r ∩ cover T r).card ≤ b * r * (r + 1) := by
  have h (j : ℕ) (hj : j ≤ r) :
      2 * (shift T r ∩ cover T j).card + b * j ^ 2 ≤ b * j * (2 * r + 1) := by
    induction j with
    | zero => simp [cover]
    | succ j ih =>
      have he := ih (by omega)
      have hd : 0 < r - j := by omega
      have hp := shift_pair hg j (r - j) hd
      rw [Nat.add_sub_of_le (by omega : j ≤ r)] at hp
      rw [cover, inter_union_distrib_left]
      have hsum := card_union_le (shift T r ∩ shift T j) (shift T r ∩ cover T j)
      have hx : b * (r - j) + b * j = b * r := by
        rw [← mul_add, Nat.sub_add_cancel (by omega : j ≤ r)]
      nlinarith only [he, hp, hsum, hx]
  nlinarith only [h r le_rfl]

private theorem translate_cost
    (hg : ∀ d : ℕ, 0 < d → (T.filter fun i => i + d ∈ T).card ≤ b * d)
    (r : ℕ) :
    6 * r * T.card + b * r ≤ 6 * (cover T r).card + b * r ^ 3 := by
  induction r with
  | zero => simp [cover]
  | succ r ih =>
    have h := card_union_add_card_inter (shift T r) (cover T r)
    rw [shift_card] at h
    rw [cover]
    nlinarith only [ih, h, shift_previous hg r]

private theorem cover_interval {n H : ℕ} (ht : T ⊆ Icc n (n + H)) (r : ℕ)
    {x : ℕ} (hx : x ∈ cover T r) : n ≤ x ∧ x < n + H + r := by
  induction r with
  | zero => simp [cover] at hx
  | succ r ih =>
    rw [cover, mem_union] at hx
    rcases hx with hx | hx
    · obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
      have hi' := mem_Icc.mp (ht hi)
      omega
    · have h := ih hx
      omega

theorem six_choose (D : ℕ) :
    6 * (D + 2).choose 3 = D * (D + 1) * (D + 2) := by
  have h := Nat.ascFactorial_eq_factorial_mul_choose' D 3
  rw [show D + 3 - 1 = D + 2 by omega, show Nat.factorial 3 = 6 by decide] at h
  rw [← h]
  simp only [Nat.ascFactorial_succ, Nat.ascFactorial_zero]
  ring

theorem translate_count {n H : ℕ} (ht : T ⊆ Icc n (n + H))
    (hg : ∀ d : ℕ, 0 < d → (T.filter fun i => i + d ∈ T).card ≤ b * d)
    (D : ℕ) : (D + 1) * T.card ≤ H + D + 1 + b * (D + 2).choose 3 := by
  have hs : cover T (D + 1) ⊆ Ico n (n + H + (D + 1)) :=
    fun _ hx => mem_Ico.mpr (cover_interval ht _ hx)
  have hc := card_le_card hs
  rw [Nat.card_Ico] at hc
  have hc' : (cover T (D + 1)).card ≤ H + D + 1 := by omega
  have h := congrArg (fun z => b * z) (six_choose D)
  nlinarith only [translate_cost hg (D + 1), hc', h]

end Brocard.Draft.FactorialGaps
