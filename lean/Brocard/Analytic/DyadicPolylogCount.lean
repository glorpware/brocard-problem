import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Claim C5.19. A logarithmic count on short intervals beginning at 64
gives a cubic bound in the dyadic exponent on the whole interval from
zero through a power of two. -/

namespace Brocard.Analytic

open Finset

/-- The short-interval hypothesis used in the dyadic covering. -/
abbrev LocalLogCount (P : ℕ → Prop) : Prop :=
  ∀ (N H : ℕ) (S : Finset ℕ), 64 ≤ N → H ≤ N →
    (H : ℝ) * Real.log (2 * (N : ℝ)) ≤ (N : ℝ) / 16 →
    (∀ n ∈ S, N ≤ n ∧ n ≤ N + H) → (∀ n ∈ S, P n) →
    (S.card : ℝ) ≤ 8 * Real.log N

/-- The exponent of any upper bounding power of two bounds the natural log. -/
private theorem log_le_dyadic {n k : ℕ} (hn : 0 < n) (hk : n ≤ 2 ^ k) :
    Real.log n ≤ k := by
  have htwo : Real.log 2 ≤ 1 := by
    linarith [Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2)]
  calc
    _ ≤ Real.log ((2 : ℝ) ^ k) :=
      Real.log_le_log (by exact_mod_cast hn) (by exact_mod_cast hk)
    _ = (k : ℝ) * Real.log 2 := Real.log_pow _ _
    _ ≤ _ := by simpa using mul_le_mul_of_nonneg_left htwo (Nat.cast_nonneg k)

/-- A quotient assigns each nonnegative integer to one interval of length
`d` with the left endpoint included and the right endpoint excluded. -/
private theorem quotient_block (n d : ℕ) (hd : 0 < d) :
    d * (n / d) ≤ n ∧ n < d * (n / d) + d := by
  have heq := Nat.mod_add_div n d
  have hrem := Nat.mod_lt n hd
  omega

/-- Split a dyadic slab into equally spaced blocks whose endpoints satisfy
the short-interval hypothesis. -/
private theorem dyadic_slab_count (P : ℕ → Prop) (hlocal : LocalLogCount P)
    (m : ℕ) (hm : 6 ≤ m) (S : Finset ℕ)
    (hS : ∀ n ∈ S, 2 ^ m < n ∧ n ≤ 2 ^ (m + 1)) (hP : ∀ n ∈ S, P n) :
    S.card ≤ (16 * (m + 2)) * (8 * (m + 1)) := by
  let a := 2 ^ m
  let b := 16 * (m + 2)
  let h := a / b
  let block (n : ℕ) := (n - (a + 1)) / (h + 1)
  let start (r : ℕ) := a + 1 + (h + 1) * r
  have ha : 64 ≤ a := (Nat.pow_le_pow_right (by decide : 0 < 2) hm)
  have hb : 0 < b := by dsimp [b]; omega
  have hspan : a < b * (h + 1) := by
    have heq := Nat.mod_add_div a b
    have hrem := Nat.mod_lt a hb
    dsimp [h]
    rw [Nat.mul_succ]
    omega
  have hblock (n : ℕ) (hn : n ∈ S) :
      start (block n) ≤ n ∧ n ≤ start (block n) + h := by
    have hlo : a < n := (hS n hn).1
    have hquot := quotient_block (n - (a + 1)) (h + 1) (Nat.succ_pos h)
    change a + 1 + (h + 1) * ((n - (a + 1)) / (h + 1)) ≤ n ∧
      n ≤ a + 1 + (h + 1) * ((n - (a + 1)) / (h + 1)) + h
    omega
  have hmaps : S.toSet.MapsTo block (range b) := by
    intro n hn
    have hhi : n ≤ a * 2 := by simpa [a, pow_succ] using (hS n hn).2
    apply mem_range.mpr
    have hdiff : n - (a + 1) ≤ a := by omega
    exact (Nat.div_lt_iff_lt_mul (Nat.succ_pos h)).mpr (hdiff.trans_lt hspan)
  have hfiber (r : ℕ) :
      (S.filter (fun n => block n = r)).card ≤ 8 * (m + 1) := by
    let F := S.filter (fun n => block n = r)
    by_cases he : F.Nonempty
    · obtain ⟨n, hn⟩ := he
      obtain ⟨hnS, hnr⟩ := mem_filter.mp hn
      have hN : start r ≤ 2 ^ (m + 1) := by
        rw [← hnr]
        exact (hblock n hnS).1.trans (hS n hnS).2
      have hlow : a ≤ start r := by dsimp [start]; omega
      have hNpos : 0 < start r := by omega
      have htwice : 2 * start r ≤ 2 ^ (m + 2) := by
        calc
          _ ≤ 2 * 2 ^ (m + 1) := Nat.mul_le_mul_left _ hN
          _ = _ := by simp only [pow_succ]; omega
      have hlog : Real.log (2 * (start r : ℝ)) ≤ ((m + 2 : ℕ) : ℝ) := by
        simpa using log_le_dyadic (by omega : 0 < 2 * start r) htwice
      have hlen : h * (16 * (m + 2)) ≤ start r := (Nat.div_mul_le_self a b).trans hlow
      have hlenR : (h : ℝ) * (16 * ((m + 2 : ℕ) : ℝ)) ≤ start r := by exact_mod_cast hlen
      have hshort : (h : ℝ) * Real.log (2 * (start r : ℝ)) ≤ (start r : ℝ) / 16 := by
        have hh := mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg h)
        linarith
      have hbound := hlocal (start r) h F (ha.trans hlow) ((Nat.div_le_self a b).trans hlow)
        hshort (fun j hj => by
          obtain ⟨hjS, hjr⟩ := mem_filter.mp hj
          simpa only [← hjr] using hblock j hjS)
        (fun j hj => hP j (mem_filter.mp hj).1)
      have hcount : (F.card : ℝ) ≤ 8 * ((m + 1 : ℕ) : ℝ) := by
        linarith [log_le_dyadic hNpos hN]
      exact_mod_cast hcount
    · have hzero := Finset.not_nonempty_iff_eq_empty.mp he
      change F.card ≤ _
      simp [hzero]
  calc
    _ = ∑ r ∈ range b, (S.filter (fun n => block n = r)).card :=
      card_eq_sum_card_fiberwise hmaps
    _ ≤ ∑ _r ∈ range b, 8 * (m + 1) := sum_le_sum (fun r _ => hfiber r)
    _ = _ := by simp [b]

/-- A logarithmic bound for sets in the prescribed short intervals implies
an explicit cubic bound for a set of indices through any power of two. -/
theorem dyadic_polylog_count (P : ℕ → Prop) (hlocal : LocalLogCount P)
    (k : ℕ) (S : Finset ℕ) (hmax : ∀ n ∈ S, n ≤ 2 ^ k) (hP : ∀ n ∈ S, P n) :
    S.card ≤ 10000 * (k + 1) ^ 3 := by
  have hrange (j : ℕ) (A : Finset ℕ) (hA : ∀ n ∈ A, n ≤ 2 ^ j) :
      A.card ≤ 2 ^ j + 1 := by
    simpa using card_le_card (t := range (2 ^ j + 1)) (fun n hn => mem_range.mpr (by
      have := hA n hn
      omega))
  induction k generalizing S with
  | zero =>
    have := hrange 0 S hmax
    simpa using this.trans (by decide : 2 ^ 0 + 1 ≤ 10000 * (0 + 1) ^ 3)
  | succ m ih =>
    by_cases hm : 6 ≤ m
    · let A := S.filter fun n => n ≤ 2 ^ m
      let B := S.filter fun n => ¬ n ≤ 2 ^ m
      have hA := ih A (fun _ hn => (mem_filter.mp hn).2) (fun n hn => hP n (mem_filter.mp hn).1)
      have hB := dyadic_slab_count P hlocal m hm B
        (fun n hn => ⟨Nat.lt_of_not_ge (mem_filter.mp hn).2, hmax n (mem_filter.mp hn).1⟩)
        (fun n hn => hP n (mem_filter.mp hn).1)
      have hsplit : A.card + B.card = S.card := filter_card_add_filter_neg_card_eq_card _
      rw [← hsplit]
      exact (Nat.add_le_add hA hB).trans (by nlinarith)
    · have hpow : 2 ^ (m + 1) ≤ 64 :=
        Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : m + 1 ≤ 6)
      have hb := (hrange _ S hmax).trans (Nat.add_le_add_right hpow 1)
      calc
        _ ≤ 64 + 1 := hb
        _ ≤ 10000 * 1 ^ 3 := by decide
        _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) 3)

end Brocard.Analytic
