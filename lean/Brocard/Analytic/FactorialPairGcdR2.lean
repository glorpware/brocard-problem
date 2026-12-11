import Mathlib

/-!
Claim C8.5: the integer kernel for the factorial-pair square-gcd restriction.

Draft proof source. The pinned Lean 4.24.0 toolchain and Lake are unavailable in
the current environment; this file has not been compiled or axiom-audited.

The hypotheses apply to either signed root of x * (x + 1) = i! / 4 and to
R = j! / i! for distinct indices i < j. No conjectural input is used.
-/

namespace Brocard.Analytic

/-- A common divisor of two consecutive-factor roots has its square dividing
the nonzero linear difference. The roots may have either sign. -/
theorem factorial_pair_gcd_square {u v R g : ℤ}
    (hu : u ≠ 0) (hR : 1 < R)
    (heq : v * (v + 1) = R * (u * (u + 1)))
    (hgu : g ∣ u) (hgv : g ∣ v) :
    g ^ 2 ∣ R * u - v ∧ R * u - v ≠ 0 := by
  have hdiff : R * u - v = v ^ 2 - R * u ^ 2 := by
    nlinarith only [heq]
  constructor
  · obtain ⟨a, ha⟩ := hgu
    obtain ⟨b, hb⟩ := hgv
    refine ⟨b ^ 2 - R * a ^ 2, ?_⟩
    calc
      R * u - v = v ^ 2 - R * u ^ 2 := hdiff
      _ = g ^ 2 * (b ^ 2 - R * a ^ 2) := by
        rw [ha, hb]
        ring
  · intro hz
    have hv : v = R * u := (sub_eq_zero.mp hz).symm
    have hvanish : R * (R - 1) * u ^ 2 = 0 := by
      calc
        R * (R - 1) * u ^ 2 =
            (R * u) * (R * u + 1) - R * (u * (u + 1)) := by ring
        _ = 0 := by
          simpa only [hv] using (sub_eq_zero.mpr heq)
    have hR0 : R ≠ 0 := by omega
    have hRm1 : R - 1 ≠ 0 := by omega
    exact (mul_ne_zero (mul_ne_zero hR0 hRm1) (pow_ne_zero 2 hu)) hvanish

end Brocard.Analytic
