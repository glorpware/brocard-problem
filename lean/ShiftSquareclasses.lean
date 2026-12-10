/- R1.23–R1.25 draft algebraic helpers. Not built or axiom-audited.
The complete gcd, height, rank and graph theorems are not formalized. -/
import Mathlib

namespace Brocard.ShiftSquareclasses

theorem probe_identity (a m : ℤ) :
    a ^ 2 + 2 * a * m + 1 = (m + a) ^ 2 - (m ^ 2 - 1) := by
  ring

theorem shared_prime_identity (a b m : ℤ) :
    b * (a ^ 2 + 2 * a * m + 1) -
        a * (b ^ 2 + 2 * b * m + 1) = (a - b) * (a * b - 1) := by
  ring

theorem scaled_probe_gap (d u w m : ℤ) :
    u ^ 2 * ((d * w ^ 2) ^ 2 + 2 * (d * w ^ 2) * m + 1) -
      w ^ 2 * ((d * u ^ 2) ^ 2 + 2 * (d * u ^ 2) * m + 1) =
      (w ^ 2 - u ^ 2) * (d ^ 2 * u ^ 2 * w ^ 2 - 1) := by
  ring

theorem cofactor_edge_identity (a b m : ℤ) :
    4 * (m ^ 2 - 1) - (a - b) ^ 2 =
      (2 * m - a - b) * (2 * m + a + b) + 4 * (a * b - 1) := by
  ring

end Brocard.ShiftSquareclasses
