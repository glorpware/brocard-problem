import Brocard.Analytic.RationalPolynomialCount
import Brocard.Analytic.IntegralPolynomialEndpoint

/-!
Claim C5.18. Fixed rational coefficients, nonzero rational multiplier,
integer witness. Restrict the witnesses in C7.3 and write the cubic
bound with log(2X), as in the first version of the paper.
-/

namespace Brocard.PolynomialCount

open Polynomial Finset Filter Asymptotics

def IntegerHit (P : ℚ[X]) (s : ℚ) (n : ℕ) : Prop :=
  ∃ x : ℤ, P.eval (x : ℚ) = s * n.factorial

theorem indexCount_mono {Q U : ℕ → Prop} (h : ∀ n, Q n → U n) (X : ℝ) :
    indexCount Q X ≤ indexCount U X := by
  classical
  unfold indexCount
  apply Nat.cast_le.mpr
  apply card_le_card
  intro i hi
  exact mem_filter.mpr ⟨(mem_filter.mp hi).1, h i (mem_filter.mp hi).2⟩

theorem rational_coefficients_count (P : ℚ[X]) {s : ℚ}
    (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    LogWindow (IntegerHit P s) ∧
      indexCount (IntegerHit P s) =O[atTop] (fun X : ℝ => Real.log (2 * X)^3) := by
  have hsub : ∀ n, IntegerHit P s n → RatHit P s n := by
    rintro n ⟨x,hx⟩
    exact ⟨x,hx⟩
  obtain ⟨_,⟨c,B,hc,hB,hw⟩,hg⟩ := rational_polynomial_count P hd hs
  constructor
  · refine ⟨c,B,hc,hB,?_⟩
    intro N hn S hS
    apply hw N hn S
    intro i hi
    obtain ⟨h1,h2,h3⟩ := hS i hi
    exact ⟨h1,h2,hsub i h3⟩
  obtain ⟨C,hC,hall⟩ := all_endpoints hg
  apply IsBigO.of_bound (8 * C)
  filter_upwards [eventually_ge_atTop (1 : ℝ)] with X hX
  have hx : 0 < X := by linarith
  have hl := Real.log_nonneg hX
  have hle : 1 + Real.log X ≤ 2 * Real.log (2 * X) := by
    rw [Real.log_mul (by norm_num) hx.ne']
    linarith [Real.log_two_gt_d9]
  have hl' : 0 < Real.log (2 * X) := by linarith
  rw [Real.norm_of_nonneg (show 0 ≤ indexCount (IntegerHit P s) X by
    unfold indexCount; positivity), Real.norm_of_nonneg (by positivity : 0 ≤ Real.log (2 * X)^3)]
  calc
    _ ≤ C * (1 + Real.log X)^3 := (indexCount_mono hsub X).trans (hall X hX)
    _ ≤ C * (2 * Real.log (2 * X))^3 := by gcongr
    _ = _ := by ring

end Brocard.PolynomialCount
