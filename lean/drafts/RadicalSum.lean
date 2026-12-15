import Mathlib

/-!
Claims E3.105 and E3.106. The two isotropic dimension bounds
force the sum of radical dimensions to be at least Z + 2. Deducting
the four rational two-torsion dimensions gives the bound Z - 2
on the sum of the two ranks and the two dimensions of doubles.

Uncompiled draft. The two individual dimension bounds and the
Kummer identifications are inputs. Z counts odd primes that are
3 modulo 4 and have positive even valuation.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem radical_sum {ca cb fa fb ta tb da db ea eb sa sb Z wp wn : ℕ}
    (hcount : ca + cb = fa + fb + ta + tb + Z)
    (hp : ca + da + 1 + 2 * sb ≤ wp + fb + db + tb + eb)
    (hn : cb + db + ea + 2 * sa ≤ wn + fa + da + ta + 1)
    (het : eb ≤ ea) (hs : 1 ≤ sa + sb) :
    Z + ea + 2 * sa + 2 * sb ≤ wp + wn + eb ∧ Z + 2 ≤ wp + wn := by
  omega

theorem survivors {Z wp wn rp rn dp dn : ℕ} (hw : Z + 2 ≤ wp + wn)
    (hp : wp = rp + 2 + dp) (hn : wn = rn + 2 + dn) :
    Z ≤ rp + dp + rn + dn + 2 := by
  omega

end Brocard.Draft.Frey
