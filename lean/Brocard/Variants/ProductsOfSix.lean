import Mathlib

/-!
Claim H3.3: the product of six consecutive integers from a ≥ 1, plus 1, is a square only
for a = 2 (71²).
-/

namespace Brocard.Windows

def sixApprox (a : ℕ) := 16*a^3 + 120*a^2 + 230*a + 74

/-- Two consecutive integer squares surround the scaled six-term block
and its unit shift at once. -/
theorem six_bracket (a : ℕ) (ha : 22 ≤ a) :
    (sixApprox a)^2 < 256*a.ascFactorial 6 ∧
    256*(a.ascFactorial 6+1) < (sixApprox a+1)^2 := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le ha
  simp [sixApprox, Nat.ascFactorial]
  constructor <;> ring_nf <;> omega

private theorem no_square_between {b q : ℕ} (hl : b^2 < q^2)
    (hu : q^2 < (b+1)^2) : False := by
  have hbq : b < q := by_contra fun h => (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hl
  have hqb : q < b+1 := by_contra fun h => (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hu
  omega

private def sixSmallRoot (a : ℕ) : ℕ :=
  [1, 26, 71, 141, 245, 388, 576, 815, 1111, 1470, 1898, 2401, 2985, 3655, 4419, 5282, 6250, 7329, 8525, 9844, 11292, 12874][a]?.getD 0

private theorem six_small : ∀ a : Fin 22, 0 < a.val → a.val=2 ∨ 
    ((sixSmallRoot a)^2 < a.val.ascFactorial 6+1 ∧
     a.val.ascFactorial 6+1 < (sixSmallRoot a+1)^2) := by decide +kernel

theorem six_classification (a y : ℕ) (ha : 0<a) :
    a.ascFactorial 6 + 1 = y^2 ↔ a=2 ∧ y=71 := by
  constructor
  · intro h
    by_cases hbig : 22 ≤ a
    · obtain ⟨hl,hu⟩ := six_bracket a hbig
      have hsq : (16*y)^2 = 256*(a.ascFactorial 6+1) := by rw [h]; ring
      exact False.elim (no_square_between (b:=sixApprox a) (q:=16*y) (by omega) (by omega))
    · rcases six_small ⟨a,by omega⟩ ha with ha2 | ⟨hl,hu⟩
      · change a=2 at ha2
        subst a
        have hh : 71^2=y^2 := h
        exact ⟨rfl,by nlinarith⟩
      · change (sixSmallRoot a)^2 < a.ascFactorial 6+1 at hl
        change a.ascFactorial 6+1 < (sixSmallRoot a+1)^2 at hu
        exact False.elim (no_square_between (h ▸ hl) (h ▸ hu))
  · rintro ⟨rfl,rfl⟩
    decide

end Brocard.Windows
