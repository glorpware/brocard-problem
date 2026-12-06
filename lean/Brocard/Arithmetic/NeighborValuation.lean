import Mathlib
import Brocard.Arithmetic.ThreeSuccessive

/-!
Claim A8.5: in N = r(r + 2), the whole power of an odd prime lies in the factor it divides.
-/

namespace Brocard.QuarticDepth

/-- The full odd-prime block in the two actual neighbors of a Brown root
belongs to precisely the chosen side whenever p divides that side. -/
theorem brown_neighbor_valuation {N r p : ℕ} (hr : 0 < r) (hp : 2 < p)
    (hN : N = r * (r+2)) :
    (p ∣ r → N.factorization p = r.factorization p) ∧
    (p ∣ r+2 → N.factorization p = (r+2).factorization p) := by
  rw [hN, Nat.factorization_mul (by omega) (by omega), Finsupp.add_apply]
  have hd := (at_most_one (r := r) hp).2.1
  constructor
  · intro hl
    simp [Nat.factorization_eq_zero_of_not_dvd (hd hl)]
  · intro hh
    simp [Nat.factorization_eq_zero_of_not_dvd (fun h => hd h hh)]

end Brocard.QuarticDepth
