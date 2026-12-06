import Mathlib

/-!
Claim R1.5: a² + 2am + 1 differs from (a+e)² by 2a(m−e) when e² = 1.
-/

namespace Brocard.Quartet

/-- All the local square tests arise by substituting a modular sign. -/
theorem probe_difference (a m e : ℤ) (he : e^2 = 1) :
    a^2+2*a*m+1 - (a+e)^2 = 2*a*(m-e) := by
  linear_combination -he

end Brocard.Quartet
