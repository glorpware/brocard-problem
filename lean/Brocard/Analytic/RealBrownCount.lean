import Brocard.Analytic.BrownPolylogCount
import Brocard.Analytic.ClosedFactorWindow

/-!
Claim C5.14. A closed integer window starting at N ≥ 64 with width at
most N / (10 log(2N)) has at most 4 log N Brown indices. The unrestricted
count through a real X ≥ 1 is bounded by an absolute multiple of
(1 + log X)³. The integer endpoint is the floor, including when X is integral.
-/

namespace Brocard.Analytic

open Finset Filter Asymptotics

/-- Count positive indices up to a real endpoint. Zero is excluded by the equation. -/
noncomputable def brownCount (X : ℝ) : ℝ := (brownIndicesThrough ⌊X⌋₊).card

theorem positive_brown_index {n m : ℕ} (hm : IsSolution n m) : 0 < n := by
  by_contra! h
  have he : 2 = m ^ 2 := by simpa [IsSolution, show n = 0 by omega] using hm
  by_cases h' : m < 2
  · interval_cases m <;> norm_num at he
  · nlinarith

theorem mem_brown_real {X : ℝ} (hX : 0 ≤ X) {n : ℕ} :
    n ∈ brownIndicesThrough ⌊X⌋₊ ↔ 0 < n ∧ (n : ℝ) ≤ X ∧ ∃ m, IsSolution n m := by
  classical
  unfold brownIndicesThrough
  rw [mem_filter, mem_range, Nat.lt_succ_iff, Nat.le_floor_iff hX]
  constructor
  · rintro ⟨hl, m, hm⟩
    exact ⟨positive_brown_index hm, hl, m, hm⟩
  · exact fun h => h.2

theorem brown_count_nonneg (X : ℝ) : 0 ≤ brownCount X := Nat.cast_nonneg _

theorem brown_count_mono : Monotone brownCount := by
  classical
  intro X Y h
  apply Nat.cast_le.mpr
  apply card_le_card
  intro n hn
  obtain ⟨hu, hm⟩ := mem_filter.mp hn
  exact mem_filter.mpr ⟨mem_range.mpr ((mem_range.mp hu).trans_le
    (Nat.succ_le_succ (Nat.floor_mono h))), hm⟩

theorem brown_count_explicit {X : ℝ} (hX : 1 ≤ X) :
    brownCount X ≤ 80000 * (1 + Real.log X) ^ 3 := by
  have hx : 1 ≤ ⌊X⌋₊ := Nat.le_floor (by simpa using hX)
  have he : (2 : ℝ) ^ ⌊X⌋₊.log2 ≤ X := by
    apply le_trans _ (Nat.floor_le (by linarith : 0 ≤ X))
    exact_mod_cast Nat.log2_self_le (by omega : ⌊X⌋₊ ≠ 0)
  have hl := Real.log_le_log (by positivity) he
  rw [Real.log_pow] at hl
  have hk : (⌊X⌋₊.log2 : ℝ) + 2 ≤ 2 * (1 + Real.log X) := by
    have hh := mul_le_mul_of_nonneg_left
      (show (1 : ℝ) / 2 ≤ Real.log 2 by linarith [Real.log_two_gt_d9])
      (Nat.cast_nonneg ⌊X⌋₊.log2)
    linarith only [hl, hh]
  calc
    _ ≤ 10000 * ((⌊X⌋₊.log2 : ℝ) + 2) ^ 3 := by
      unfold brownCount
      exact_mod_cast brown_index_count ⌊X⌋₊
    _ ≤ 10000 * (2 * (1 + Real.log X)) ^ 3 := by gcongr
    _ = _ := by ring

/-- The order bound at infinity follows from the uniform inequality for X ≥ 1. -/
theorem brown_count_isBigO :
    brownCount =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  apply IsBigO.of_bound 80000
  filter_upwards [eventually_ge_atTop (1 : ℝ)] with X hX
  rw [Real.norm_of_nonneg (brown_count_nonneg X),
    Real.norm_of_nonneg (pow_nonneg (add_nonneg zero_le_one (Real.log_nonneg hX)) 3)]
  exact brown_count_explicit hX

/-- Joint local and global bounds. The endpoint and the window parameters
are unrelated, and no search threshold enters either assertion. -/
theorem local_global_brown_count :
    (∀ N H : ℕ, 64 ≤ N → (H : ℝ) ≤ N / (10 * Real.log (2 * N)) →
      ((brownWindow N H).card : ℝ) ≤ 4 * Real.log N) ∧
    (∀ X : ℝ, 1 ≤ X → brownCount X ≤ 80000 * (1 + Real.log X) ^ 3) ∧
    brownCount =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) :=
  ⟨fun _ _ hN hH => (closed_factor_window hN hH).1,
    fun _ hX => brown_count_explicit hX, brown_count_isBigO⟩

end Brocard.Analytic
