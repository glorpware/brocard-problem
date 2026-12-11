/- Claim E3.24
Algebraic source for the four extra quotient discriminants in
`branches/E-frey-two-isogeny-optimality.md`.

Status: draft, not compiled in this environment. Lean 4.24.0, Lake, and the
pinned Mathlib build are unavailable. These identities alone do not prove
global minimality, completeness of an isogeny component, or any Szpiro bound.
-/

import Mathlib

namespace Brocard.FactorialFrey

/-- The raw discriminants of the two square-case and two fourth-power-case
    nondual quotients, before minimalization at 2. -/
theorem twoIsogenyExtraDiscriminants (t s : ℚ) :
    (16 * ((t + 1) ^ 4) ^ 2 *
        ((2 * (t ^ 2 - 6 * t + 1)) ^ 2 - 4 * (t + 1) ^ 4) =
      -1024 * t * (t - 1) ^ 2 * (t + 1) ^ 8) ∧
    (16 * ((t - 1) ^ 4) ^ 2 *
        ((2 * (t ^ 2 + 6 * t + 1)) ^ 2 - 4 * (t - 1) ^ 4) =
      1024 * t * (t + 1) ^ 2 * (t - 1) ^ 8) ∧
    (16 * ((s + 1) ^ 8) ^ 2 *
        ((2 * ((s + 1) ^ 4 - 2 * (s - 1) ^ 4)) ^ 2 -
          4 * (s + 1) ^ 8) =
      -2048 * s * (s ^ 2 + 1) * (s - 1) ^ 4 * (s + 1) ^ 16) ∧
    (16 * ((s - 1) ^ 8) ^ 2 *
        ((2 * ((s - 1) ^ 4 - 2 * (s + 1) ^ 4)) ^ 2 -
          4 * (s - 1) ^ 8) =
      2048 * s * (s ^ 2 + 1) * (s + 1) ^ 4 * (s - 1) ^ 16) := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

end Brocard.FactorialFrey
