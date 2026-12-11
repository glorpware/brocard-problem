import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.Tactic.Ring

/-! Claim N4.69. For two consecutive integers with specified squarefree parts,
four times their product is an explicit integral norm in both quadratic rings.
The identities hold without a squarefreeness hypothesis. -/

namespace Brocard.FactorialCores

/-- Four times a consecutive product with square factors removed from both
neighbors is an explicit norm in each signed quadratic ring. -/
theorem paired_norms (A B u v a : ℤ) (ha : A * u ^ 2 = a)
    (hb : B * v ^ 2 = a + 1) :
    ((⟨0, 2 * u⟩ : Zsqrtd (-A)) * ⟨1, u⟩).norm = 4 * a * (a + 1) ∧
    ((⟨0, 2 * v⟩ : Zsqrtd B) * ⟨1, v⟩).norm = 4 * a * (a + 1) := by
  constructor
  · rw [Zsqrtd.norm_mul]
    change (0 * 0 - (-A) * (2*u) * (2*u)) * (1*1 - (-A)*u*u) = _
    calc
      _ = 4 * (A * u^2) * (A * u^2 + 1) := by ring
      _ = _ := by rw [ha]
  · rw [Zsqrtd.norm_mul]
    change (0 * 0 - B * (2*v) * (2*v)) * (1*1 - B*v*v) = _
    calc
      _ = 4 * (B * v^2 - 1) * (B * v^2) := by ring
      _ = _ := by rw [hb]; ring

end Brocard.FactorialCores
