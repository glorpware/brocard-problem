import Mathlib
import Brocard.Arithmetic.ThreeSuccessive

/-!
Claim A8.3: in N = r(r + 1)²(r + 2), if an odd prime divides r + 1 and has exponent 2 mod 4
in N, then its exponent in r + 1 is odd.
-/

namespace Brocard.QuarticDepth

/-- A prime of valuation 2 modulo 4 assigned to the middle divides its squarefree part. -/
theorem two_mod_four_middle {N r p : ℕ} (hr : 0 < r) (hp : 2 < p)
    (hN : N = r * (r+1)^2 * (r+2)) (hm : p ∣ r+1)
    (hclass : N.factorization p % 4 = 2) : (r+1).factorization p % 2 = 1 := by
  obtain ⟨h₁,_,h₃⟩ := at_most_one (r := r) hp
  have hl := Nat.factorization_eq_zero_of_not_dvd (fun h => h₁ h hm)
  have hh := Nat.factorization_eq_zero_of_not_dvd (h₃ hm)
  have hv := three_valuations (p := p) hr hN
  omega

end Brocard.QuarticDepth
