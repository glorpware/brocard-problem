import drafts.SupportLattice

/-!
Claim B8.118. If V^(k+1) exceeds 2R Z^(2k+2) and the numerator
bound H satisfies H V ≤ R Z, the slope of a passing vector is unique.

Uncompiled draft. This is the exact power comparison. The growth of
the prime tails and the choice of the cutoff remain in prose.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

theorem precision_bound {R H V Z : ℤ} {k : ℕ} (hv : 0 < V) (hz : 0 < Z)
    (hh : H * V ≤ R * Z) (h : 2 * R * Z ^ (2 * k + 2) < V ^ (k + 1)) :
    2 * H * Z ^ (2 * k + 1) < V ^ k := by
  apply lt_of_mul_lt_mul_right _ hv.le
  calc
    _ = H * V * (2 * Z ^ (2 * k + 1)) := by ring
    _ ≤ R * Z * (2 * Z ^ (2 * k + 1)) :=
      mul_le_mul_of_nonneg_right hh (by positivity)
    _ = 2 * R * Z ^ (2 * k + 2) := by
      rw [show 2 * k + 2 = (2 * k + 1) + 1 by omega, pow_succ Z (2 * k + 1)]
      ring
    _ < V ^ (k + 1) := h
    _ = _ := pow_succ V k

theorem unique_at_depth {R H V Z z w b c r : ℤ} {k : ℕ} (hv : 0 < V)
    (hh : H * V ≤ R * Z) (h : 2 * R * Z ^ (2 * k + 2) < V ^ (k + 1))
    (hz : 0 < z) (hw : 0 < w) (hzZ : z ≤ Z) (hwZ : w ≤ Z)
    (hb : |b| ≤ H) (hc : |c| ≤ H)
    (h₁ : V ^ k ∣ z ^ k * (b - r * z)) (h₂ : V ^ k ∣ w ^ k * (c - r * w)) :
    z * c = w * b :=
  lifted_unique (precision_bound hv (hz.trans_le hzZ) hh h) hz hw hzZ hwZ hb hc h₁ h₂

end Brocard.Draft.Support
