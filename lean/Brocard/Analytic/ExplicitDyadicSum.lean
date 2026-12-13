import Brocard.Analytic.RealBrownCount

/-!
Claim C5.23. Count Brown indices through real X by summing closed
integer blocks in the half-open slabs [2^j, 2^(j+1)). The resulting
explicit sum from j = 6 to floor(log₂ X) is cubic in the logarithm.
-/

namespace Brocard.Analytic

open Finset Filter Asymptotics


/-- Width and count constants are independent of N, H and the set of
witnesses. Using arbitrary finite subsets allows truncated last windows. -/
def WindowCount (Q : ℕ → Prop) (L C : ℕ) : Prop :=
  ∀ (N H : ℕ), 64 ≤ N → (H : ℝ) ≤ N / (L * Real.log (2 * N)) →
    ∀ S : Finset ℕ, (∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ Q i) →
      (S.card : ℝ) ≤ C * Real.log N

/-- The window length does not shrink as the left endpoint moves right. -/
theorem window_mono {A N K : ℕ} (hK : 0 < K) (hA : 64 ≤ A) (hN : A ≤ N) :
    (A : ℝ) / (K * Real.log (2 * A)) ≤ N / (K * Real.log (2 * N)) := by
  have ha : (0 : ℝ) < A := by exact_mod_cast (show 0 < A by omega)
  have han : (A : ℝ) ≤ N := by exact_mod_cast hN
  have hn := ha.trans_le han
  have hl : 1 ≤ Real.log (2 * A) := by
    have := Real.log_le_log ha (by linarith : (A : ℝ) ≤ 2 * A)
    linarith [log_four_le_log_index hA]
  have hl' : 1 ≤ Real.log (2 * N) := hl.trans (Real.log_le_log
    (by positivity) (by linarith))
  have hs := Real.log_le_sub_one_of_pos (show (0 : ℝ) < (2 * N) / (2 * A) by positivity)
  rw [Real.log_div (by positivity) (by positivity)] at hs
  have hh := (le_div_iff₀ (by positivity : 0 < 2 * (A : ℝ))).mp
    (show Real.log (2 * N) - Real.log (2 * A) + 1 ≤ (2 * (N : ℝ)) / (2 * A) by
      linarith only [hs])
  have hlA : 0 < Real.log (2 * A) := by linarith
  have hlN : 0 < Real.log (2 * N) := by linarith
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  have h : (A : ℝ) * Real.log (2 * N) ≤ N * Real.log (2 * A) := by
    linarith only [hh, mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr han)]
  linarith only [mul_le_mul_of_nonneg_left h (Nat.cast_nonneg K)]

theorem admissible_mono {A N : ℕ} (hA : 64 ≤ A) (hN : A ≤ N) :
    (A : ℝ) / (10 * Real.log (2 * A)) ≤ N / (10 * Real.log (2 * N)) := by
  simpa using window_mono (by decide : 0 < 10) hA hN

/-- Use a width h and stride h+1. The last fiber can be a singleton, and
the input may already be truncated at any endpoint. -/
theorem WindowCount.slab {Q : ℕ → Prop} {A K C : ℕ}
    (hw : WindowCount Q K C) (hK : 0 < K) (hA : 64 ≤ A) (S : Finset ℕ)
    (hS : ∀ i ∈ S, A ≤ i ∧ i < 2 * A ∧ Q i) :
    (S.card : ℝ) ≤ (K * Real.log (2 * A) + 1) * (C * Real.log (2 * A)) := by
  let L := Real.log (2 * A)
  let h := ⌊(A : ℝ) / (K * L)⌋₊
  let b := A / (h + 1) + 1
  let block (n : ℕ) := (n - A) / (h + 1)
  let start (r : ℕ) := A + (h + 1) * r
  have ha : (0 : ℝ) < A := by exact_mod_cast (show 0 < A by omega)
  have hl : 0 < L := Real.log_pos (by
    have : (64 : ℝ) ≤ A := by exact_mod_cast hA
    linarith)
  have hfloor : (h : ℝ) ≤ A / (K * L) := Nat.floor_le (by positivity)
  have hwidth : (A : ℝ) < K * L * ((h : ℝ) + 1) := by
    rw [mul_comm]
    exact (div_lt_iff₀ (by positivity : 0 < K * L)).mp (Nat.lt_floor_add_one _)
  have hb : (b : ℝ) ≤ K * L + 1 := by
    have hh : ((A / (h + 1) : ℕ) : ℝ) * ((h : ℝ) + 1) ≤ A := by
      exact_mod_cast Nat.div_mul_le_self A (h + 1)
    have hle := (mul_le_mul_iff_left₀ (show (0 : ℝ) < (h : ℝ) + 1 by positivity)).mp
      (hh.trans hwidth.le)
    simpa [b] using add_le_add_left hle 1
  have hblock (n : ℕ) (hn : n ∈ S) :
      start (block n) ≤ n ∧ n ≤ start (block n) + h := by
    have hlo := (hS n hn).1
    have hdiv := Nat.mod_add_div (n - A) (h + 1)
    have hrem : (n - A) % (h + 1) < h + 1 := Nat.mod_lt (n - A) (Nat.succ_pos h)
    unfold start block
    omega
  have hmaps : S.toSet.MapsTo block (range b) := by
    intro n hn
    have hu := (hS n hn).2.1
    exact mem_range.mpr (Nat.lt_succ_iff.mpr (Nat.div_le_div_right (by omega : n - A ≤ A)))
  have hfiber (r : ℕ) : ((S.filter fun n => block n = r).card : ℝ) ≤ C * L := by
    let F := S.filter fun n => block n = r
    by_cases he : F.Nonempty
    · obtain ⟨n, hn⟩ := he
      obtain ⟨hnS, hnr⟩ := mem_filter.mp hn
      have hN : start r < 2 * A := by
        rw [← hnr]
        exact (hblock n hnS).1.trans_lt (hS n hnS).2.1
      have hlow : A ≤ start r := Nat.le_add_right _ _
      have hshort : (h : ℝ) ≤ start r / (K * Real.log (2 * start r)) :=
        hfloor.trans (window_mono hK hA hlow)
      have hc := hw _ _ (hA.trans hlow) hshort F (by
        intro j hj
        obtain ⟨hjS, hjr⟩ := mem_filter.mp hj
        rw [← hjr]
        exact ⟨(hblock j hjS).1, (hblock j hjS).2, (hS j hjS).2.2⟩)
      have hl' : Real.log (start r) ≤ L := Real.log_le_log
        (by exact_mod_cast (show 0 < start r by omega)) (by exact_mod_cast hN.le)
      exact hc.trans (mul_le_mul_of_nonneg_left hl' (by positivity))
    · have hzero := not_nonempty_iff_eq_empty.mp he
      change (F.card : ℝ) ≤ _
      rw [hzero, card_empty, Nat.cast_zero]
      positivity
  calc
    _ = ∑ r ∈ range b, ((S.filter fun n => block n = r).card : ℝ) := by
      rw [card_eq_sum_card_fiberwise hmaps, Nat.cast_sum]
    _ ≤ ∑ _r ∈ range b, C * L := sum_le_sum (fun r _ => hfiber r)
    _ = (b : ℝ) * (C * L) := by simp
    _ ≤ (K * L + 1) * (C * L) := mul_le_mul_of_nonneg_right hb (by positivity)

theorem brown_slab_count {A : ℕ} (hA : 64 ≤ A) (S : Finset ℕ)
    (hS : ∀ i ∈ S, A ≤ i ∧ i < 2 * A ∧ ∃ m, IsSolution i m) :
    (S.card : ℝ) ≤ 20 * (Real.log (2 * A)) ^ 2 + 2 * Real.log (2 * A) := by
  have hw : WindowCount (fun i => ∃ m, IsSolution i m) 10 2 := by
    simpa only [WindowCount, Nat.cast_ofNat] using
      (fun N H => @twice_log_window N H)
  have hh := hw.slab (by decide) hA S hS
  push_cast at hh
  linarith only [hh]

/-- The logarithm of the right endpoint of slab j. -/
noncomputable def slabLog (j : ℕ) : ℝ := ((j : ℝ) + 1) * Real.log 2

theorem slab_log_eq (j : ℕ) :
    Real.log (2 * ((2 ^ j : ℕ) : ℝ)) = slabLog j := by
  unfold slabLog
  push_cast
  rw [Real.log_mul (by norm_num) (by positivity), Real.log_pow]
  ring

theorem brown_dyadic_prefix {t : ℕ} (ht : 6 ≤ t) (S : Finset ℕ)
    (hS : ∀ i ∈ S, i < 2 ^ t ∧ ∃ m, IsSolution i m) :
    (S.card : ℝ) ≤ 63 + ∑ j ∈ Ico 6 t, (20 * (slabLog j) ^ 2 + 2 * slabLog j) := by
  induction t, ht using Nat.le_induction generalizing S with
  | base =>
    have hsub : S ⊆ Ico 1 64 := by
      intro i hi
      obtain ⟨hl, m, hm⟩ := hS i hi
      exact mem_Ico.mpr ⟨positive_brown_index hm, hl⟩
    have hh := card_le_card hsub
    rw [Nat.card_Ico] at hh
    simp only [Ico_self, sum_empty, add_zero]
    exact_mod_cast (show S.card ≤ 63 from hh)
  | succ k hk ih =>
    let U := S.filter fun n => n < 2 ^ k
    let V := S.filter fun n => ¬n < 2 ^ k
    have hU := ih U (fun n hn => ⟨(mem_filter.mp hn).2, (hS n (mem_filter.mp hn).1).2⟩)
    have hV := brown_slab_count (A := 2 ^ k) (Nat.pow_le_pow_right (by decide : 0 < 2) hk) V
      (fun i hi => by
        obtain ⟨hiS, hne⟩ := mem_filter.mp hi
        obtain ⟨hu, hm⟩ := hS i hiS
        rw [pow_succ'] at hu
        exact ⟨le_of_not_gt hne, hu, hm⟩)
    rw [slab_log_eq] at hV
    have hsplit : U.card + V.card = S.card := filter_card_add_filter_neg_card_eq_card _
    rw [← hsplit, Nat.cast_add, sum_Ico_succ_top hk]
    linarith only [hU, hV]

/-- At powers of two the last included slab starts exactly at X. -/
theorem real_dyadic_cutoff {X : ℝ} (hX : 64 ≤ X) :
    6 ≤ ⌊Real.logb 2 X⌋₊ ∧ X < (2 : ℝ) ^ (⌊Real.logb 2 X⌋₊ + 1) := by
  have hx : 0 < X := by linarith
  constructor
  · apply Nat.le_floor
    rw [Real.le_logb_iff_rpow_le (by norm_num : (1 : ℝ) < 2) hx, Real.rpow_natCast]
    norm_num
    exact hX
  · rw [← Real.rpow_natCast, ← Real.logb_lt_iff_lt_rpow (by norm_num : (1 : ℝ) < 2) hx]
    simpa using Nat.lt_floor_add_one (Real.logb 2 X)

/-- The factor 20 uses the 2 log N estimate on each block. -/
theorem sharp_dyadic_sum {X : ℝ} (hX : 64 ≤ X) :
    brownCount X ≤ 63 + ∑ j ∈ Ico 6 (⌊Real.logb 2 X⌋₊ + 1),
      (20 * (slabLog j) ^ 2 + 2 * slabLog j) := by
  obtain ⟨ht, hx⟩ := real_dyadic_cutoff hX
  apply brown_dyadic_prefix (by omega)
  intro i hi
  obtain ⟨_, hu, hm⟩ := (mem_brown_real (by linarith : 0 ≤ X)).mp hi
  exact ⟨by exact_mod_cast hu.trans_lt hx, hm⟩

/-- The bound as stated in the reviewed manuscript, including real endpoints. -/
theorem explicit_dyadic_sum :
    (∀ X : ℝ, 64 ≤ X → brownCount X ≤ 63 + ∑ j ∈ Ico 6 (⌊Real.logb 2 X⌋₊ + 1),
      (40 * (((j : ℝ) + 1) * Real.log 2) ^ 2 + 4 * ((j + 1) * Real.log 2))) ∧
    (∀ X : ℝ, 1 ≤ X → brownCount X ≤ 80000 * (1 + Real.log X) ^ 3) ∧
    brownCount =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  refine ⟨?_, fun _ h => brown_count_explicit h, brown_count_isBigO⟩
  intro X hx
  apply (sharp_dyadic_sum hx).trans
  apply add_le_add_left
  apply sum_le_sum
  intro j _
  change 20 * (slabLog j) ^ 2 + 2 * slabLog j ≤ 40 * (slabLog j) ^ 2 + 4 * slabLog j
  have hh : 0 ≤ slabLog j := by unfold slabLog; positivity
  linarith [sq_nonneg (slabLog j)]

end Brocard.Analytic
