import Mathlib

/-!
Claim J2.3: if k ≠ 0, A = a^k divides F and m^k = F + A, then a divides m.
-/

namespace Brocard.PowerShift

/-- Extraction of the fixed base in the exceptional perfect-power stratum. -/
theorem normalize_perfect_shift {F m a : ℤ} {k : ℕ} (hk : k≠0)
    (hF : a^k ∣ F) (h : m^k=F+a^k) :
    ∃ z : ℤ, m=a*z ∧ F=a^k*(z^k-1) := by
  have hm : a^k ∣ m^k := h ▸ dvd_add hF (dvd_refl _)
  obtain ⟨z,hz⟩ := (Int.pow_dvd_pow_iff hk).mp hm
  refine ⟨z,hz,?_⟩
  rw [hz,mul_pow] at h
  linear_combination -h

end Brocard.PowerShift
