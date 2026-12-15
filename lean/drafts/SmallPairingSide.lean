import Mathlib

/-!
Claims E3.154 and E3.155. A small elementary dimension bounds
both the regular rank and the exceptional count. If the counts
are large on both sides, both elementary blocks are large and
one sign also has the asserted four-to-two image.

Uncompiled draft. The input image bound follows from the
sum of the two radical dimensions. The asymptotic counts are
not part of this translation.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

/-- Natural subtraction implements the positive parts in E3.96. -/
theorem small_pairing_side {j t r U H b : ℕ} (hsum : t + r = U)
    (hsupply : H + 2 + b ≤ U)
    (hd : 2 * (j - 1) + 2 * ((t - 1) / 2) ≤ H) :
    t ≤ H + 2 ∧ 2 * j ≤ H + 2 ∧ b ≤ r := by
  omega

theorem both_large_blocks {jp jn a b Z wp wn H : ℕ}
    (ha : H + 2 < a) (hb : H + 2 < b)
    (hw : Z + 2 ≤ wp + wn) (hp : 1 ≤ wp) (hn : 1 ≤ wn) :
    H < 2 * (jp - 1) + 2 * ((b - 1) / 2) ∧
    H < 2 * (jn - 1) + 2 * ((a - 1) / 2) ∧
    (Z ≤ 2 * (wp - 1) ∨ Z ≤ 2 * (wn - 1)) := by
  omega

end Brocard.Draft.Frey
