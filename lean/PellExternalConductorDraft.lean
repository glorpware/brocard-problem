import Mathlib

/-!
Claim A6.71 auxiliary only. Unbuilt standalone draft: no Lean runtime or axiom
audit was available. These polynomial identities give the scaled coordinates
of a norm-one square root when the half-trace is a nonzero square.
They do not prove the finite-field square criterion or class-number identity.
-/

namespace Brocard.ExternalConductor

theorem scaledSquareRoot {K : Type*} [CommRing K] (a b d t : K)
    (hn : a^2 - d*b^2 = 1) (ht : t^2 = 2*(a+1)) :
    (a+1)^2 - d*b^2 = t^2 ∧
    (a+1)^2 + d*b^2 = a*t^2 ∧
    2*(a+1)*b = b*t^2 := by
  constructor
  · linear_combination hn - ht
  constructor
  · linear_combination -hn - a*ht
  · linear_combination -b*ht

end Brocard.ExternalConductor
