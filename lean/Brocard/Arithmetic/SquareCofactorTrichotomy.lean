import Brocard.Arithmetic.SquareCofactorDivisors

/-!
Claim A9.15: under a cap of two on admissible Pell indices, the admissible set
is empty, the singleton `{1}`, or `{1, 2}`. In particular, index two cannot occur
without index one. The analytic/abc argument supplying the cap is not a hypothesis
hidden inside this file: it is the explicit argument `hcap` below.
-/

namespace Brocard.Packing

open Pell

/-- The exact shape of the positive indices whose Pell coordinates divide a
given square part, assuming those indices are at most two. -/
theorem pell_cofactor_index_trichotomy {D : ℤ} (u : Pell.Solution₁ D) (Y : ℤ)
    (hcap : ∀ j : ℕ, 0 < j → (u ^ j).y ∣ Y → j ≤ 2) :
    {j : ℕ | 0 < j ∧ (u ^ j).y ∣ Y} = ∅ ∨
      {j : ℕ | 0 < j ∧ (u ^ j).y ∣ Y} = {1} ∨
      {j : ℕ | 0 < j ∧ (u ^ j).y ∣ Y} = {1, 2} := by
  by_cases htwo : (u ^ 2).y ∣ Y
  · right
    right
    ext j
    simp only [Set.mem_setOf_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
    constructor
    · rintro ⟨hj, hdiv⟩
      have hj2 := hcap j hj hdiv
      omega
    · rintro (rfl | rfl)
      · exact ⟨by decide, dvd_trans (divides_at_multiple u (one_dvd 2)) htwo⟩
      · exact ⟨by decide, htwo⟩
  · by_cases hone : (u ^ 1).y ∣ Y
    · right
      left
      ext j
      simp only [Set.mem_setOf_eq, Set.mem_singleton_iff]
      constructor
      · rintro ⟨hj, hdiv⟩
        have hj2 := hcap j hj hdiv
        have hne : j ≠ 2 := by rintro rfl; exact htwo hdiv
        omega
      · rintro rfl
        exact ⟨by decide, hone⟩
    · left
      ext j
      simp only [Set.mem_setOf_eq, Set.mem_empty_iff_false, iff_false]
      rintro ⟨hj, hdiv⟩
      have hj2 := hcap j hj hdiv
      have hjcases : j = 1 ∨ j = 2 := by omega
      rcases hjcases with rfl | rfl
      · exact hone hdiv
      · exact htwo hdiv

end Brocard.Packing
