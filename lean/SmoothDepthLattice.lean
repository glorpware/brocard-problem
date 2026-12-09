import Lean

/-! Integer certificate behind the exclusion of bounded exponents in a
two-dimensional congruence lattice. The analytic input and finite prime
enumerations in the research note are separate. -/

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
