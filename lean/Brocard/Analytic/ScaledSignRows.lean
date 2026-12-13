import Brocard.Analytic.WeightedSignPackingEnergy

/-!
Claim C8.2. Vectors with coordinates √wₚ times a sign have the undivided
bound K(w−E) ≤ M−E when one coordinate of weight w is aligned. For odd
K ≥ 3 the same bound holds with K+1. Empty families are allowed.
-/

namespace Brocard.Analytic

open Finset

/-- State the inner product on the actual scaled rows, allowing zero weights.
No choice of a positive sign at the aligned coordinate is needed. -/
theorem scaled_sign_packing {ι π : Type*} (rows : Finset ι) (coords : Finset π)
    (sign : ι → π → ℝ) (weight : π → ℝ) (p₀ : π) (E : ℝ)
    (hp : p₀ ∈ coords) (hw : ∀ p ∈ coords, 0 ≤ weight p)
    (hu : ∀ i ∈ rows, ∀ p ∈ coords, sign i p ^ 2 = 1)
    (ha : ∀ i ∈ rows, ∀ j ∈ rows, sign i p₀ = sign j p₀)
    (hpair : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j →
      ∑ p ∈ coords, (Real.sqrt (weight p) * sign i p) * (Real.sqrt (weight p) * sign j p) ≤ E)
    (hgap : E < weight p₀) :
    let M := ∑ p ∈ coords, weight p
    (rows.card : ℝ) * (weight p₀ - E) ≤ M - E ∧
      (Odd rows.card → 3 ≤ rows.card → ((rows.card : ℝ) + 1) * (weight p₀ - E) ≤ M - E) := by
  classical
  have h : SignPacking rows coords {p₀} sign weight E := by
    refine ⟨singleton_subset_iff.mpr hp, hw, hu, ?_, ?_⟩
    · intro i hi j hj p hp'
      rw [mem_singleton.mp hp']
      exact ha i hi j hj
    intro i hi j hj hij
    apply le_trans (le_of_eq _) (hpair i hi j hj hij)
    apply sum_congr rfl
    intro p hp'
    rw [mul_mul_mul_comm (Real.sqrt _) (sign i p), ← pow_two, Real.sq_sqrt (hw p hp')]
  have hbound := h.parity_bound (by simpa using hgap)
  simp only [sum_singleton] at hbound
  refine ⟨(le_div_iff₀ (sub_pos.mpr hgap)).mp hbound.1, ?_⟩
  intro ho hn
  have hodd := (le_div_iff₀ (sub_pos.mpr hgap)).mp (hbound.2 ho (by omega))
  linarith only [hodd]

end Brocard.Analytic
