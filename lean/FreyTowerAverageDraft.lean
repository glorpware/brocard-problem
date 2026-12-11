import Mathlib

/- Unbuilt standalone scalar draft for E3.25. Does not formalize Tate
   uniformization, path enumeration, field degrees, or the Szpiro hypothesis. -/

namespace Brocard.FactorialFrey

def towerUpAverage : ℕ → ℚ
  | 0 => 1
  | r + 1 => towerUpAverage r + (1 / 2 : ℚ) ^ (r + 2)

theorem towerUpAverage_formula (r : ℕ) :
    towerUpAverage r = 3 / 2 - (1 / 2 : ℚ) ^ (r + 1) := by
  induction r with
  | zero => norm_num [towerUpAverage]
  | succ r ih =>
    rw [towerUpAverage, ih]
    simp only [pow_succ]
    ring

theorem tower_exponent_scalar (z : ℚ) :
    (4 * (3 / 2 - z / 2) + z) / 2 = 3 - z / 2 := by
  ring

end Brocard.FactorialFrey
