import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Order.Fin.Basic
import Mathlib.Tactic.ByContra
import Mathlib.Tactic.NormNum

/-!
Claim A4.4: Give each column of a finite binary matrix an integer factor greater than one.
If for every pair of rows in order the product on columns changing from zero to one exceeds
the product on columns where they agree, there are at most five rows.
-/

namespace Brocard

/-- A column contributes one for a gain, minus one for agreement and zero for a loss. -/
private def assignmentScore (a b : Bool) : ℤ :=
  (if a < b then 1 else 0) - (if a = b then 1 else 0)

/-- Combine the ordered pairs of six rows. The coefficient of the pair (0, 5) is zero. -/
private def assignmentCertificate {R : Type*} [Semiring R] (m : Fin 6 → Fin 6 → R) : R :=
  12 * m 0 1 + 6 * m 0 2 + 6 * m 0 3 + 3 * m 0 4 +
  6 * m 1 2 + 10 * m 1 3 + 7 * m 1 4 + 4 * m 1 5 +
  8 * m 2 3 + 5 * m 2 4 + 2 * m 2 5 + 9 * m 3 4 + 6 * m 3 5 + 6 * m 4 5

/-- Check the integer inequality on all 64 possible columns. -/
private lemma assignment_column_nonpos (x : Fin 6 → Bool) :
    assignmentCertificate (fun i j => assignmentScore (x i) (x j)) ≤ 0 := by
  simp only [assignmentCertificate]
  generalize x 0 = a, x 1 = b, x 2 = c, x 3 = d, x 4 = e, x 5 = f
  revert a b c d e f
  decide +kernel

/-- A column keeps the same inequality when multiplied by a nonnegative real weight. -/
private lemma assignment_column_mul_nonpos (x : Fin 6 → Bool) (w : ℝ) (hw : 0 ≤ w) :
    assignmentCertificate (fun i j => (assignmentScore (x i) (x j) : ℝ) * w) ≤ 0 := by
  have hc : assignmentCertificate (fun i j => (assignmentScore (x i) (x j) : ℝ)) ≤ 0 := by
    have h := assignment_column_nonpos x
    simp only [assignmentCertificate] at h ⊢
    exact_mod_cast h
  simpa only [assignmentCertificate, add_mul, mul_assoc] using
    mul_nonpos_of_nonpos_of_nonneg hc hw

/-- Strictly positive margins on all ordered pairs make the certificate positive. -/
private lemma assignment_certificate_pos (m : Fin 6 → Fin 6 → ℝ)
    (h : ∀ i j, i < j → 0 < m i j) : 0 < assignmentCertificate m := by
  unfold assignmentCertificate
  repeat' first | apply add_pos | exact mul_pos (by norm_num) (h _ _ (by decide))

/-- The sum by columns is nonpositive, whereas the sum by pairs would be positive. -/
private lemma no_six_assignment_rows {ι : Type*} [Fintype ι] (w : ι → ℝ)
    (hw : ∀ k, 0 ≤ w k) (x : Fin 6 → ι → Bool)
    (h : ∀ i j, i < j → (∑ k with x i k = x j k, w k) < ∑ k with x i k < x j k, w k) :
    False := by
  have hm (i j : Fin 6) (hij : i < j) :
      0 < ∑ k, (assignmentScore (x i k) (x j k) : ℝ) * w k := by
    simpa only [assignmentScore, Int.cast_sub, apply_ite Int.cast, Int.cast_one, Int.cast_zero,
      sub_mul, ite_mul, one_mul, zero_mul, Finset.sum_sub_distrib, sub_pos, Finset.sum_filter]
      using h i j hij
  have ht := assignment_certificate_pos _ hm
  have hs := Finset.sum_nonpos (s := Finset.univ) fun k _ =>
    assignment_column_mul_nonpos (fun i => x i k) (w k) (hw k)
  simp only [assignmentCertificate, Finset.sum_add_distrib, ← Finset.mul_sum] at hs
  exact (not_lt_of_ge hs) ht

/-- If every earlier-to-later gain product exceeds the agreement product, at most five
binary rows are possible. No coprimality assumption is needed for this bound. -/
theorem assignment_card_le_five {ι : Type*} [Fintype ι] {n : ℕ} (F : ι → ℕ)
    (hF : ∀ k, 1 < F k) (x : Fin n → ι → Bool)
    (h : ∀ i j, i < j → (∏ k with x i k = x j k, F k) < ∏ k with x i k < x j k, F k) :
    n ≤ 5 := by
  by_contra! hn
  have h₆ : 6 ≤ n := hn
  have hone (k : ι) : (1 : ℝ) < F k := by exact_mod_cast hF k
  have hpos (k : ι) : (0 : ℝ) < F k := zero_lt_one.trans (hone k)
  apply no_six_assignment_rows (fun k => Real.log (F k))
    (fun k => Real.log_nonneg (hone k).le) (fun i => x (i.castLE h₆))
  intro i j hij
  have hp :
      (∏ k with x (i.castLE h₆) k = x (j.castLE h₆) k, (F k : ℝ)) <
      ∏ k with x (i.castLE h₆) k < x (j.castLE h₆) k, (F k : ℝ) := by
    exact_mod_cast h _ _ ((Fin.castLE_lt_castLE_iff h₆).mpr hij)
  have hl := Real.log_lt_log (Finset.prod_pos fun k _ => hpos k) hp
  rw [Real.log_prod _ _ (fun k _ => (hpos k).ne'),
    Real.log_prod _ _ (fun k _ => (hpos k).ne')] at hl
  exact hl

end Brocard
