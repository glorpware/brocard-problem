import Mathlib
import Brocard.Arithmetic.ThreeSuccessive

/-!
Claim A8.2: in N = r(r + 1)²(r + 2) with r > 0, an odd prime with odd exponent in N does
not divide r + 1, and one of r, r + 2 carries its whole power.
-/

namespace Brocard.QuarticDepth

/-- An odd valuation forces one neighbor to carry the whole block. -/
theorem odd_block_on_neighbor {N r p : ℕ} (hr : 0 < r) (hp : 2 < p)
    (hN : N = r * (r+1)^2 * (r+2)) (ho : N.factorization p % 2 = 1) :
    (r+1).factorization p = 0 ∧
      (r.factorization p = N.factorization p ∨ (r+2).factorization p = N.factorization p) := by
  have hv := three_valuations (p := p) hr hN
  obtain ⟨h₁,h₂,h₃⟩ := at_most_one (r := r) hp
  by_cases hm : p ∣ r+1
  · have hl := Nat.factorization_eq_zero_of_not_dvd (fun h => h₁ h hm)
    have hh := Nat.factorization_eq_zero_of_not_dvd (h₃ hm)
    omega
  have hm' := Nat.factorization_eq_zero_of_not_dvd hm
  refine ⟨hm', ?_⟩
  by_cases hl : p ∣ r
  · have hh := Nat.factorization_eq_zero_of_not_dvd (h₂ hl)
    exact Or.inl (by omega)
  · have he := Nat.factorization_eq_zero_of_not_dvd hl
    exact Or.inr (by omega)

end Brocard.QuarticDepth
