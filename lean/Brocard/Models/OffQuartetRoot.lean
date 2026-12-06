import Mathlib

/-!
Claim R1.4: for F ≥ 3 and m = 1 + F², F divides m² − 1 but 4m + 5 is not a square.
-/

namespace Brocard.Quartet

/-- The irreducible extra square test can fail for every modulus, even at roots
    of unity which lift to the four-factor family modulo that modulus. -/
theorem modular_impostor (F : ℕ) (h : 3 ≤ F) :
    F ∣ (1+F^2)^2-1 ∧ ¬ ∃ u : ℕ, u^2 = 4*(1+F^2)+5 := by
  constructor
  · use F*(2+F^2)
    have he : (1+F^2)^2 = 1 + F*(F*(2+F^2)) := by ring
    omega
  · rintro ⟨u, hu⟩
    by_cases hs : u ≤ 2*F
    · nlinarith [Nat.pow_le_pow_left hs 2]
    · have ht : 2*F+1 ≤ u := by omega
      nlinarith [Nat.pow_le_pow_left ht 2]

end Brocard.Quartet
