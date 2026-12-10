import Lean

/-!
Standalone auxiliary proof for the simultaneous 2-adic/3-adic exponent lattice.

Plain statement: a point in the integer span of two independent lattice rows is
zero if its determinants with both rows are strictly smaller in absolute value
than the positive determinant of the rows. This is the exact scalar implication
used by the determinant certificate in docs/research/T4-simultaneous-lattice-proof.md.

Verification status: compiled directly with the pinned Lean 4.24.0 on 2026-12-10.
The four #print axioms checks below use only the standard axioms. This file is
not imported by Brocard.lean and is outside lake build, Audit.lean, AuditAll.lean
and the project check. It supplies no formalized status for the full T4 claims.

The modular-log equivalence, full-kernel spanning criterion, analytic exponent
bound and finite prime-pair enumeration are outside this auxiliary statement.
-/

namespace Brocard.SimultaneousSmoothDepth

/-- An integer multiple strictly between the negative and positive modulus is zero. -/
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

/-- Span coordinates make both candidate-row determinants multiples of the basis determinant. -/
theorem determinant_multiples_of_span {d u v r s x y m n : Int}
    (hdet : u * s - v * r = d)
    (hx : x = m * u + n * r) (hy : y = m * v + n * s) :
    d ∣ x * v - y * u ∧ d ∣ x * s - y * r := by
  constructor
  · exact ⟨-n, by grind⟩
  · exact ⟨m, by grind⟩

/-- Two small determinant multiples vanish and then force the candidate to vanish. -/
theorem exclude_by_determinants {d u v r s x y : Int} (hd : 0 < d)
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

/-- The certificate's span hypotheses imply the determinant divisibility hypotheses. -/
theorem exclude_spanned_box {d u v r s x y m n : Int} (hd : 0 < d)
    (hdet : u * s - v * r = d)
    (hx : x = m * u + n * r) (hy : y = m * v + n * s)
    (h₃ : -d < x * v - y * u) (h₄ : x * v - y * u < d)
    (h₅ : -d < x * s - y * r) (h₆ : x * s - y * r < d) :
    x = 0 ∧ y = 0 := by
  obtain ⟨h₁, h₂⟩ := determinant_multiples_of_span hdet hx hy
  exact exclude_by_determinants hd hdet h₁ h₂ h₃ h₄ h₅ h₆

end Brocard.SimultaneousSmoothDepth

#print axioms Brocard.SimultaneousSmoothDepth.small_multiple
#print axioms Brocard.SimultaneousSmoothDepth.determinant_multiples_of_span
#print axioms Brocard.SimultaneousSmoothDepth.exclude_by_determinants
#print axioms Brocard.SimultaneousSmoothDepth.exclude_spanned_box
