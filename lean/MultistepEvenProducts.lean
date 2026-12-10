import Mathlib.Tactic

/-!
# Multistep square-root gap: unbuilt proof source

Research source written on 2026-12-10. This file has not been compiled with
the repository's pinned Lean 4.24.0 and Mathlib. It is outside the generated
`Brocard.lean` and axiom audit. Its status is draft, not formalized. It contains
no `sorry` or new axiom, but that is not a substitute for compilation and audit.

The lemmas isolate the integer algebra of the multistep reduction. They do not
verify polynomial coefficient certificates, modular tables, interval coverage,
or any complete classification of products of consecutive integers.
-/

namespace Brocard.MultistepDraft

/-- A nonnegative square root between two explicit squares has a short,
strictly positive gap below the upper endpoint. -/
theorem short_gap_of_squared_bounds
    (q Z B J : ℤ) (hq : 0 ≤ q) (hB : 0 < B) (hJ : 0 < J)
    (hZ : 0 < Z) (hsq : q ^ 2 = Z ^ 2 - B)
    (hlower : (Z - J) ^ 2 < q ^ 2) :
    0 < Z - q ∧ Z - q < J ∧ 2 * (Z - q) * Z - (Z - q) ^ 2 = B := by
  have hqZ : q < Z := by
    by_contra h
    have hZq : Z ≤ q := le_of_not_gt h
    have hprod : 0 ≤ (q - Z) * (q + Z) :=
      mul_nonneg (sub_nonneg.mpr hZq) (by omega)
    nlinarith
  have hgap : Z - q < J := by
    by_cases hcase : J ≤ Z
    · have hJq : Z - J < q := by
        by_contra h
        have hqJ : q ≤ Z - J := le_of_not_gt h
        have hprod : 0 ≤ (Z - J - q) * (Z - J + q) :=
          mul_nonneg (by omega) (by omega)
        nlinarith
      omega
    · omega
  refine ⟨by omega, hgap, ?_⟩
  nlinarith [hsq]

/-- The gap is an integer in `1,...,J-1`, has the forced denominator
congruence, and solves the exact shifted-polynomial equation. -/
theorem square_gap_reduction_nonnegative
    (D F Z B J y : ℤ) (hD : 0 < D) (hy : 0 ≤ y)
    (hF : F = y ^ 2) (hB : 0 < B) (hJ : 0 < J) (hZ : 0 < Z)
    (hidentity : D ^ 2 * F = Z ^ 2 - B)
    (hbracket : (Z - J) ^ 2 < D ^ 2 * F) :
    ∃ j : ℤ, 0 < j ∧ j < J ∧ D ∣ Z - j ∧ 2 * j * Z - j ^ 2 = B := by
  have hq : 0 ≤ D * y := mul_nonneg (le_of_lt hD) hy
  have hscaled : (D * y) ^ 2 = D ^ 2 * F := by
    rw [hF]
    ring
  have hsq : (D * y) ^ 2 = Z ^ 2 - B := hscaled.trans hidentity
  have hbound : (Z - J) ^ 2 < (D * y) ^ 2 := by
    rw [hscaled]
    exact hbracket
  obtain ⟨hpos, hlt, heq⟩ :=
    short_gap_of_squared_bounds (D * y) Z B J hq hB hJ hZ hsq hbound
  refine ⟨Z - D * y, hpos, hlt, ?_, heq⟩
  refine ⟨y, ?_⟩
  ring

/-- Negative integer roots yield the same nonnegative square root and the
same reduction. No sign restriction on the original root is needed. -/
theorem square_gap_reduction
    (D F Z B J y : ℤ) (hD : 0 < D)
    (hF : F = y ^ 2) (hB : 0 < B) (hJ : 0 < J) (hZ : 0 < Z)
    (hidentity : D ^ 2 * F = Z ^ 2 - B)
    (hbracket : (Z - J) ^ 2 < D ^ 2 * F) :
    ∃ j : ℤ, 0 < j ∧ j < J ∧ D ∣ Z - j ∧ 2 * j * Z - j ^ 2 = B := by
  by_cases hy : 0 ≤ y
  · exact square_gap_reduction_nonnegative D F Z B J y hD hy hF hB hJ hZ
      hidentity hbracket
  · have hneg : 0 ≤ -y := by omega
    have hFneg : F = (-y) ^ 2 := by nlinarith [hF]
    exact square_gap_reduction_nonnegative D F Z B J (-y) hD hneg hFneg
      hB hJ hZ hidentity hbracket

end Brocard.MultistepDraft
