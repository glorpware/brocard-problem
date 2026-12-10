import Mathlib

/-! Claim R3.50: elementary weighted mass budget for high coordinates.
Unbuilt draft; not a formalization of the CRT lattice or abc argument. -/

namespace Brocard

open scoped BigOperators

theorem binary_bad_mass_budget {ι : Type*} (S : Finset ι) (w u : ι → ℕ)
    {r : ℕ} (h : ∀ i ∈ S, r ≤ u i) :
    r ^ 2 * (∑ i ∈ S, w i) ≤ ∑ i ∈ S, w i * u i ^ 2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  calc
    r ^ 2 * w i = w i * r ^ 2 := Nat.mul_comm _ _
    _ ≤ w i * u i ^ 2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (h i hi) 2)

end Brocard
