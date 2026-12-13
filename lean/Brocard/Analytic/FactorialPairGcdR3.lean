import Brocard.Problem.Statement

/-!
Claim C5.40. The integer common-divisor core for two signed
consecutive-factor roots.

The pinned build and standard-axiom audit are recorded in
docs/research/brown-packing-2026-12-10/verification.md. The statements below
concern only an integer quadratic relation. They do not assert a factorial
specialization, a prime-block encoding, a height bound, or a counting theorem.
-/

namespace Brocard.Analytic

private theorem signed_quadratic_linear_identity {R u v : ℤ}
    (hrel : v * (v + 1) = R * u * (u + 1)) :
    R * u - v = v ^ 2 - R * u ^ 2 := by
  nlinarith only [hrel]

/-- A common integer divisor has its square dividing the linear expression.
No sign, positivity, or nonzero assumptions are needed for this divisibility. -/
theorem factorial_pair_gcd_core {R u v g : ℤ}
    (hrel : v * (v + 1) = R * u * (u + 1))
    (hgu : g ∣ u) (hgv : g ∣ v) :
    g ^ 2 ∣ R * u - v := by
  obtain ⟨a, ha⟩ := hgu
  obtain ⟨b, hb⟩ := hgv
  refine ⟨b ^ 2 - R * a ^ 2, ?_⟩
  calc
    R * u - v = v ^ 2 - R * u ^ 2 := signed_quadratic_linear_identity hrel
    _ = g ^ 2 * (b ^ 2 - R * a ^ 2) := by
      rw [ha, hb]
      ring

/-- For a multiplier greater than one and a nonzero first root, the linear
expression cannot vanish. Both roots may have either sign. -/
theorem factorial_pair_linear_ne_zero {R u v : ℤ}
    (hrel : v * (v + 1) = R * u * (u + 1))
    (hR : 1 < R) (hu : u ≠ 0) :
    R * u - v ≠ 0 := by
  intro hz
  have hv : v = R * u := by omega
  have hfactor : R * (R - 1) * u ^ 2 = 0 := by
    rw [hv] at hrel
    nlinarith only [hrel]
  have hR0 : R ≠ 0 := by omega
  have hR1 : R - 1 ≠ 0 := by omega
  exact (mul_ne_zero (mul_ne_zero hR0 hR1) (pow_ne_zero 2 hu)) hfactor

/-- The divisibility and nonvanishing facts used before an absolute-value
bound is taken. This is the algebraic core, with no factorial hypotheses. -/
theorem factorial_pair_gcd_core_nonzero {R u v g : ℤ}
    (hrel : v * (v + 1) = R * u * (u + 1))
    (hgu : g ∣ u) (hgv : g ∣ v)
    (hR : 1 < R) (hu : u ≠ 0) :
    g ^ 2 ∣ R * u - v ∧ R * u - v ≠ 0 :=
  ⟨factorial_pair_gcd_core hrel hgu hgv,
    factorial_pair_linear_ne_zero hrel hR hu⟩

/-- Divisibility is unconditional. Only excluding zero needs restrictions on
the multiplier and the first root. -/
theorem signed_divisor_square {R u v g : ℤ}
    (hrel : v * (v + 1) = R * u * (u + 1))
    (hgu : g ∣ u) (hgv : g ∣ v) :
    g ^ 2 ∣ R * u - v ∧ (1 < R → u ≠ 0 → R * u - v ≠ 0) :=
  ⟨factorial_pair_gcd_core hrel hgu hgv, factorial_pair_linear_ne_zero hrel⟩

end Brocard.Analytic
