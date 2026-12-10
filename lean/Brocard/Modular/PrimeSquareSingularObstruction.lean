import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Group.Even

/-! Claim U1.9. A number divisible by a prime, but not its square, cannot
be a square. This is the elementary singular obstruction used by the scan. -/

namespace Brocard.PrimeJets

/-- The first nonzero singular digit excludes a natural square. -/
theorem prime_square_singular_obstruction {p F : ℕ} (hp : p.Prime)
    (hfirst : p ∣ F) (hsecond : ¬ p ^ 2 ∣ F) : ¬ IsSquare F := by
  rintro ⟨m, hm⟩
  have hpm : p ∣ m := hp.dvd_of_dvd_pow (n := 2) (by simpa [pow_two, hm] using hfirst)
  apply hsecond
  simpa [hm, pow_two] using pow_dvd_pow_of_dvd hpm 2

end Brocard.PrimeJets
