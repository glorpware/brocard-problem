import Mathlib

/-!
Claim I2.1: if Q divides F and m² − 1 and 2|m² − F − 1| ≤ Q, then m² = F + 1.
-/

namespace Brocard.Dilation

/-- A centered cell in an arithmetic progression contains only its target.
The two divisibilities encode the factorial and modular square-root constraints. -/
theorem cell_recovers_hit {F m Q : ℤ} (hQ : 0 < Q) (hF : Q ∣ F)
    (hm : Q ∣ m^2-1) (hcell : 2*|m^2-F-1| ≤ Q) : m^2 = F+1 := by
  have hd : Q ∣ m^2-F-1 := by
    convert dvd_sub hm hF using 1
    ring
  have h := Int.eq_zero_of_abs_lt_dvd hd (by omega : |m^2-F-1| < Q)
  linarith

end Brocard.Dilation
