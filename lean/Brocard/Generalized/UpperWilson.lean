import Mathlib
import Brocard.Generalized.MiddleWilson
import Brocard.Arithmetic.WilsonEdges

/-!
Claim J4.4: the reflected form of the congruence r! ≡ 1.
-/

namespace Brocard.PrimeShift

/-- A second reflection at the upper end of the index interval. -/
theorem upper_wilson {j r p m k : ℕ} [Fact p.Prime] (hk : 2 ≤ k)
    (hjr : j+r+1=p) (h : (p+r).factorial+p=m^k) :
    (-1 : ZMod p)^j * (j.factorial : ZMod p) = -1 := by
  have hreflect := Brocard.WilsonEdges.reflect_factorials hjr
  rw [middle_wilson hk h, mul_one] at hreflect
  exact hreflect

end Brocard.PrimeShift
