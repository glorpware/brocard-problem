import Mathlib
import Brocard.Generalized.FactorialIndexCap

/-!
Claim M3.3: v_q(n!) ≤ a forces n < q·(a+1).
-/

namespace Brocard.CommonBase

/-- A witness bounds the index by the next multiple-count threshold. -/
theorem index_of_witness {q a n : ℕ} (hq : q.Prime)
    (h : padicValNat q n.factorial ≤ a) : n<q*(a+1) := by
  haveI : Fact q.Prime := ⟨hq⟩
  by_contra! hn
  have hv := (padicValNat_dvd_iff_le (Nat.factorial_ne_zero n)).mp
    (Brocard.PowerShift.prime_power_in_factorial hq hn)
  omega

end Brocard.CommonBase
