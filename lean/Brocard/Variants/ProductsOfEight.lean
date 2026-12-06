import Mathlib

/-!
Claim H3.4: the product of eight consecutive integers from a ≥ 1, plus 1, is never a square.
-/

namespace Brocard.Windows

def eightRoot (a : ℕ) := a^4 + 14*a^3 + 63*a^2 + 98*a + 28

theorem eight_gap_identity (a : ℕ) :
    a.ascFactorial 8 + 16*(2*a+7)^2 = (eightRoot a)^2 := by
  simp [Nat.ascFactorial,eightRoot]
  ring

theorem eight_lower (a : ℕ) (ha : 4 ≤ a) :
    (a^4+14*a^3+63*a^2+98*a+27)^2 < a.ascFactorial 8 := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le ha
  simp [Nat.ascFactorial]
  ring_nf
  omega

/-- The root given in eight_gap_identity is the first square above the block. -/
theorem eight_next (a y : ℕ) (ha : 4≤a) (hy : a.ascFactorial 8 < y^2) :
    eightRoot a ≤ y := by
  have hl := eight_lower a ha
  by_contra! h
  unfold eightRoot at h
  have hh := Nat.pow_le_pow_left (Nat.le_of_lt_succ h) 2
  omega

private theorem no_square_between {b q : ℕ} (hl : b^2 < q^2)
    (hu : q^2 < (b+1)^2) : False := by
  have hbq : b < q := by_contra fun h => (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hl
  have hqb : q < b+1 := by_contra fun h => (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hu
  omega

private def eightSmallRoot (a : ℕ) : ℕ :=
  [1, 200, 602, 1346][a]?.getD 0

private theorem eight_small : ∀ a : Fin 4, 0 < a.val → 
    ((eightSmallRoot a)^2 < a.val.ascFactorial 8+1 ∧
     a.val.ascFactorial 8+1 < (eightSmallRoot a+1)^2) := by decide +kernel

theorem eight_no_solution (a y : ℕ) (ha : 0<a) : a.ascFactorial 8 + 1 ≠ y^2 := by
  intro he
  by_cases hbig : 4≤a
  · have hn := eight_next a y hbig (by omega)
    have hs := Nat.pow_le_pow_left hn 2
    have hgap := eight_gap_identity a
    have hi : 0<(2*a+7)^2 := by positivity
    omega
  · obtain ⟨hl,hu⟩ := eight_small ⟨a,by omega⟩ ha
    change (eightSmallRoot a)^2 < a.ascFactorial 8+1 at hl
    change a.ascFactorial 8+1 < (eightSmallRoot a+1)^2 at hu
    exact no_square_between (he ▸ hl) (he ▸ hu)

end Brocard.Windows
