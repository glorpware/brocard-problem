import Mathlib.NumberTheory.Padics.PadicVal.Basic

/-!
Claim J2.1: if q^(t+1) divides F and q^t exactly divides A and m^k = F + A, then k divides t.
-/

namespace Brocard.PowerShift

/-- Once a prime power dividing the shift exactly is inside the factorial,
its multiplicity must be a multiple of the exponent. -/
theorem valuation_lock {q k t : ℕ} (hq : q.Prime) {F A m : ℤ}
    (hF : (q:ℤ)^(t+1) ∣ F) (hA : (q:ℤ)^t ∣ A)
    (hex : ¬ (q:ℤ)^(t+1) ∣ A) (h : m^k=F+A) : k ∣ t := by
  letI : Fact q.Prime := ⟨hq⟩
  have hm : (q:ℤ)^t ∣ m^k := h ▸ dvd_add ((pow_dvd_pow _ (Nat.le_succ t)).trans hF) hA
  have htop : ¬(q:ℤ)^(t+1) ∣ m^k := by
    intro H
    apply hex
    simpa [h] using dvd_sub H hF
  have hn0 : m^k ≠ 0 := fun h0 => htop (h0 ▸ dvd_zero _)
  have hlo := ((padicValInt_dvd_iff t (m^k)).mp hm).resolve_left hn0
  have hhi : ¬ t+1 ≤ padicValInt q (m^k) := fun H =>
    htop ((padicValInt_dvd_iff _ _).mpr (Or.inr H))
  have hval : t = padicValInt q (m^k) := by omega
  by_cases hzero : m=0
  · subst m
    cases k with
    | zero => simp [padicValInt] at hval; simp [hval]
    | succ k => simp at hn0
  · refine ⟨padicValNat q m.natAbs, ?_⟩
    simpa [padicValInt, Int.natAbs_pow, padicValNat.pow _ (Int.natAbs_ne_zero.mpr hzero)] using hval

end Brocard.PowerShift
