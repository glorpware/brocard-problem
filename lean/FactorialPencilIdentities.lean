import Lean

/-!
Polynomial equalities used by tangent doubling on the translated cubic
`y² = t³ + A t² + B t`. They avoid division and also hold at a branch point.
Interpreting them as affine coordinates of a double requires `y ≠ 0`.
-/

namespace Brocard

universe u

/-- Clearing the tangent denominator on the translated cubic gives a square. -/
theorem translated_duplication_numerator {R : Type u} [Lean.Grind.CommRing R]
    (t A B : R) :
    (3 * t ^ 2 + 2 * A * t + B) ^ 2 -
        4 * (t ^ 3 + A * t ^ 2 + B * t) * (2 * t + A) =
      (t ^ 2 - B) ^ 2 := by
  grind

/-- At each root e of X³ − 36X, the translated duplication numerator is a square. -/
theorem congruent_six_duplication_at_root {R : Type u} [Lean.Grind.CommRing R]
    (x y e : R) (hy : y ^ 2 = x ^ 3 - 36 * x) (he : e ^ 3 = 36 * e) :
    (3 * x ^ 2 - 36) ^ 2 - 4 * y ^ 2 * (2 * x + e) =
      ((x - e) ^ 2 - (3 * e ^ 2 - 36)) ^ 2 := by
  rw [hy]
  grind

/-- The two homogeneous quartic factors differ by the square of 12UV. -/
theorem congruent_six_pythagorean_identity {R : Type u} [Lean.Grind.CommRing R]
    (U V : R) :
    (U ^ 2 - 36 * V ^ 2) ^ 2 + (12 * U * V) ^ 2 =
      (U ^ 2 + 36 * V ^ 2) ^ 2 := by
  grind

end Brocard

#print axioms Brocard.translated_duplication_numerator
#print axioms Brocard.congruent_six_duplication_at_root
#print axioms Brocard.congruent_six_pythagorean_identity
