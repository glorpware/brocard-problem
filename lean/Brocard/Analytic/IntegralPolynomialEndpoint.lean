import Brocard.Analytic.PolynomialFactorialCount

/-!
Claim C5.24. The counting conclusion for a fixed polynomial holds at
every real endpoint X ≥ 1, with one constant per equation. We transfer
the single-prime determinant proof of C5.46, without using local lifts
at all primes.
-/

namespace Brocard.PolynomialCount

open Polynomial Filter Asymptotics Finset

theorem all_endpoints {Q : ℕ → Prop}
    (h : indexCount Q =O[atTop] (fun X : ℝ => (1 + Real.log X)^3)) :
    ∃ C : ℝ, 0 < C ∧ ∀ X : ℝ, 1 ≤ X → indexCount Q X ≤ C * (1 + Real.log X)^3 := by
  classical
  obtain ⟨C,hC,hb⟩ := h.exists_pos
  obtain ⟨Y,hY⟩ := eventually_atTop.1 hb.bound
  refine ⟨max C Y, hC.trans_le (le_max_left _ _), ?_⟩
  intro X hX
  have hl := Real.log_nonneg hX
  by_cases hxy : Y ≤ X
  · have hh := hY X hxy
    simp only [Real.norm_of_nonneg (by unfold indexCount; positivity : 0 ≤ indexCount Q X),
      Real.norm_of_nonneg (by positivity : 0 ≤ (1 + Real.log X)^3)] at hh
    exact hh.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity))
  have ht : indexCount Q X ≤ X := by
    apply le_trans _ (Nat.floor_le (by linarith : 0 ≤ X))
    unfold indexCount
    apply Nat.cast_le.mpr
    apply (card_filter_le _ _).trans
    rw [Nat.card_Icc]; omega
  exact ht.trans ((le_of_not_ge hxy).trans ((le_max_right C Y).trans
    (le_mul_of_one_le_right (by positivity) (one_le_pow₀ (by linarith)))))

theorem integral_polynomial_all_endpoints (P : ℤ[X]) {s : ℤ}
    (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    ∃ C : ℝ, 0 < C ∧ ∀ X : ℝ, 1 ≤ X →
      indexCount (Hit P s) X ≤ C * (1 + Real.log X)^3 :=
  all_endpoints (integral_polynomial_count P hd hs)

end Brocard.PolynomialCount
