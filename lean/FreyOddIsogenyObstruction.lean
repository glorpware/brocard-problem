import Mathlib

/-!
# Auxiliary algebra for the integral-parameter rational 3-isogeny obstruction

Auxiliary draft source for Claims E7.1-E7.3.

STATUS: DRAFT SOURCE, UNBUILT.

Target: the repository pin Lean 4.24.0 / mathlib v4.24.0. No Lean compiler or
project build was available when this source was written. The declarations
below are proof attempts with complete tactic bodies; their elaboration and
axiom audits have not been executed. No formalized claim rests on this file.

The scope is the polynomial expression
  psi3 A x = 3*x^4 + 4*(1-A)*x^3 - 6*A*x^2 - A^2,
its ring identities, its special rational evaluations, and the extraction of
a rational square from a rational zero.

This file does not establish that this expression is mathlib's division
polynomial of a Weierstrass curve. It does not formalize the rational-root
theorem, the classification of integral square products, or any statement
about rational isogenies. It assumes no abc or announcement hypothesis.

From the repository's `lean` directory, a future explicit check can use
  lake env lean FreyOddIsogenyObstruction.lean
The commands at the end request the dependency audit when that check runs.
-/

set_option autoImplicit false

namespace Brocard.FreyOddIsogenyObstruction

section RingIdentities

variable {R : Type*} [CommRing R]

/-- The explicit quartic to be compared with the third division polynomial. -/
def psi3 (A x : R) : R :=
  3 * x^4 + 4 * (1 - A) * x^3 - 6 * A * x^2 - A^2

/-- The cubic right-hand side of the affine equation. -/
def curveRhs (A x : R) : R :=
  x * (x - A) * (x + 1)

/-- The derivative of the cubic right-hand side, as an explicit polynomial. -/
def tangentNumerator (A x : R) : R :=
  3 * x^2 + 2 * (1 - A) * x - A

/-- Completing the square in the parameter A gives a cube of x(x+1). -/
theorem psi3_completed_square (A x : R) :
    psi3 A x =
      4 * (x * (x + 1))^3 - (A + x^2 * (2 * x + 3))^2 := by
  unfold psi3
  ring

/-- The numerator obtained by setting the duplication x-coordinate equal to x. -/
theorem psi3_duplication_numerator (A x : R) :
    4 * curveRhs A x * (3 * x + 1 - A) - (tangentNumerator A x)^2 =
      psi3 A x := by
  unfold curveRhs tangentNumerator psi3
  ring

/-- An algebraic reformulation of a zero of the quartic. -/
theorem psi3_eq_zero_iff_completed_square (A x : R) :
    psi3 A x = 0 ↔
      (A + x^2 * (2 * x + 3))^2 = 4 * (x * (x + 1))^3 := by
  rw [psi3_completed_square, sub_eq_zero]
  exact eq_comm

/-- Evaluation at the first root of the cubic. -/
theorem psi3_at_zero (A : R) :
    psi3 A 0 = -A^2 := by
  unfold psi3
  ring

/-- Evaluation at the fixed root -1 of the cubic. -/
theorem psi3_at_neg_one (A : R) :
    psi3 A (-1) = -(A + 1)^2 := by
  unfold psi3
  ring

/-- Evaluation at the parameter-dependent root of the cubic. -/
theorem psi3_at_parameter (A : R) :
    psi3 A A = -(A^2 * (A + 1)^2) := by
  unfold psi3
  ring

/-- Factorization at the singular parameter A=0. -/
theorem psi3_parameter_zero_factorization (x : R) :
    psi3 0 x = x^3 * (3 * x + 4) := by
  unfold psi3
  ring

/-- Factorization at the singular parameter A=-1. -/
theorem psi3_parameter_neg_one_factorization (x : R) :
    psi3 (-1) x = (x + 1)^3 * (3 * x - 1) := by
  unfold psi3
  ring

end RingIdentities

section RationalIdentities

/-- At x=1/3 the two parameter roots are -1 and 5/27. -/
theorem psi3_at_one_third (A : ℚ) :
    psi3 A (1 / 3) = -((A + 1) * (A - 5 / 27)) := by
  norm_num [psi3] <;> ring

/-- At x=-4/3 the two parameter roots are 0 and -32/27. -/
theorem psi3_at_neg_four_thirds (A : ℚ) :
    psi3 A (-(4 / 3)) = -(A * (A + 32 / 27)) := by
  norm_num [psi3] <;> ring

/-- The complete rational parameter alternatives at x=1/3. -/
theorem psi3_at_one_third_eq_zero_iff (A : ℚ) :
    psi3 A (1 / 3) = 0 ↔ A = -1 ∨ A = 5 / 27 := by
  rw [psi3_at_one_third, neg_eq_zero, mul_eq_zero]
  constructor
  · rintro (h | h)
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)
  · rintro (h | h)
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)

/-- The complete rational parameter alternatives at x=-4/3. -/
theorem psi3_at_neg_four_thirds_eq_zero_iff (A : ℚ) :
    psi3 A (-(4 / 3)) = 0 ↔ A = 0 ∨ A = -(32 / 27) := by
  rw [psi3_at_neg_four_thirds, neg_eq_zero, mul_eq_zero]
  constructor
  · rintro (h | h)
    · exact Or.inl h
    · exact Or.inr (by linarith)
  · rintro (h | h)
    · exact Or.inl h
    · exact Or.inr (by linarith)

/-- A rational c whose cube is one quarter of a square is itself a square. -/
theorem isSquare_of_square_eq_four_cube (c w : ℚ)
    (h : w^2 = 4 * c^3) : IsSquare c := by
  by_cases hc : c = 0
  · exact ⟨0, by simpa using hc⟩
  · refine ⟨w / (2 * c), ?_⟩
    rw [← pow_two, div_pow, h]
    field_simp [hc] <;> ring

/-- A rational zero supplies the square-product condition used in the arithmetic proof. -/
theorem psi3_root_product_isSquare (A x : ℚ) (h : psi3 A x = 0) :
    IsSquare (x * (x + 1)) := by
  exact isSquare_of_square_eq_four_cube (x * (x + 1))
    (A + x^2 * (2 * x + 3))
    ((psi3_eq_zero_iff_completed_square A x).mp h)

end RationalIdentities

end Brocard.FreyOddIsogenyObstruction

-- These commands request future audits; no audit output has been produced yet.
#print axioms Brocard.FreyOddIsogenyObstruction.psi3
#print axioms Brocard.FreyOddIsogenyObstruction.curveRhs
#print axioms Brocard.FreyOddIsogenyObstruction.tangentNumerator
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_completed_square
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_duplication_numerator
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_eq_zero_iff_completed_square
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_zero
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_neg_one
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_parameter
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_parameter_zero_factorization
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_parameter_neg_one_factorization
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_one_third
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_neg_four_thirds
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_one_third_eq_zero_iff
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_at_neg_four_thirds_eq_zero_iff
#print axioms Brocard.FreyOddIsogenyObstruction.isSquare_of_square_eq_four_cube
#print axioms Brocard.FreyOddIsogenyObstruction.psi3_root_product_isSquare
