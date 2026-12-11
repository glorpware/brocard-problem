import Mathlib

/-!
Auxiliary identity for D3.32. Draft, not compiled here.
This is the algebraic square-product step only, not the Runge theorem.
-/

namespace Brocard.Approximation

theorem paired_square_product (D a b U V : ℤ) :
    (U * (D * a^2 * U)) * (V * (D * b^2 * V)) =
      (D * a * b * U * V)^2 := by
  ring

end Brocard.Approximation
