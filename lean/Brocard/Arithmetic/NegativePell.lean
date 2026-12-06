import Mathlib

/-!
Claim A6.12: if a prime p ≡ 3 (mod 4) divides D, then x² − D·y² = −1 has no integer
solution.
-/

namespace Brocard

/-- A ramified prime that is 3 modulo 4 obstructs negative norm. -/
theorem negative_pell_mod_prime {p : ℕ} [Fact p.Prime] (hclass : p % 4 = 3)
    (D x y : ZMod p) (hD : D = 0) : x^2 - D * y^2 ≠ -1 := by
  intro he
  apply ZMod.mod_four_ne_three_of_sq_eq_neg_one (y := x) _ hclass
  simpa [hD] using he

/-- The integral negative Pell equation has no solution when such a prime divides D. -/
theorem negative_pell_of_prime_dvd {p : ℕ} [Fact p.Prime] (hclass : p % 4 = 3)
    {D : ℤ} (hpD : (p : ℤ) ∣ D) (x y : ℤ) : x^2 - D * y^2 ≠ -1 := by
  intro he
  have hD : (D : ZMod p) = 0 := by
    obtain ⟨c, rfl⟩ := hpD
    simp
  apply negative_pell_mod_prime hclass (D : ZMod p) (x : ZMod p) (y : ZMod p) hD
  have hx := congrArg (Int.castRingHom (ZMod p)) he
  simpa only [map_sub, map_mul, map_pow, map_neg, map_one] using hx

end Brocard
