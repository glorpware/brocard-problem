import Lean

/-! Auxiliary implication for claim T1.15; the exponent-box exclusions of T1.14,
T1.20 and T1.21 use the same step.

Plain statement: in a two-dimensional lattice of covolume d, a point whose
determinants with both basis rows are multiples of d and smaller than d in absolute
value is the zero point (`exclude_lattice_box`). This is the integer step of the
exponent-box exclusion. The analytic input and the finite prime enumerations are
separate.

This file is a standalone check of auxiliary implications. It is not imported by
`Brocard.lean`, so it is outside `lake build`, `Audit.lean`, `AuditAll.lean` and the
project check, and no claim's `formalized` status rests on it. To compile it by
hand, run `lake env lean SmoothDepthLattice.lean` in the `lean` folder. The theorems are
elementary steps; the claims named above have written proofs that use them. -/

namespace Brocard.SmoothDepth

theorem small_multiple {d z : Int} (hd : 0 < d) (hlo : -d < z) (hhi : z < d)
    (hz : d ∣ z) : z = 0 := by
  obtain ⟨k, rfl⟩ := hz
  by_cases hk : k = 0
  · simp [hk]
  by_cases hp : 0 < k
  · have h := Int.mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (Int.le_of_lt hd)
    simp at h
    omega
  · have h := Int.mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) (Int.le_of_lt hd)
    simp at h
    omega

/-- Two determinant multiples of size strictly below the covolume vanish,
and independent basis vectors then force the candidate itself to vanish. -/
theorem exclude_lattice_box {d u v r s x y : Int} (hd : 0 < d)
    (hdet : u * s - v * r = d)
    (h₁ : d ∣ x * v - y * u) (h₂ : d ∣ x * s - y * r)
    (h₃ : -d < x * v - y * u) (h₄ : x * v - y * u < d)
    (h₅ : -d < x * s - y * r) (h₆ : x * s - y * r < d) :
    x = 0 ∧ y = 0 := by
  have ha := small_multiple hd h₃ h₄ h₁
  have hb := small_multiple hd h₅ h₆ h₂
  have hx : d * x = 0 := calc
    d * x = u * (x * s - y * r) - r * (x * v - y * u) := by rw [← hdet]; grind
    _ = 0 := by simp [ha, hb]
  have hy : d * y = 0 := calc
    d * y = v * (x * s - y * r) - s * (x * v - y * u) := by rw [← hdet]; grind
    _ = 0 := by simp [ha, hb]
  exact ⟨(Int.mul_eq_zero.mp hx).resolve_left (by omega),
    (Int.mul_eq_zero.mp hy).resolve_left (by omega)⟩

end Brocard.SmoothDepth

#print axioms Brocard.SmoothDepth.small_multiple
#print axioms Brocard.SmoothDepth.exclude_lattice_box
