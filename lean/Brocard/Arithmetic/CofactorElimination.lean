import Mathlib

/-!
Claim A9.5: from s²A^k ≤ F, O ≤ A(sk)² and D ≤ A follows O·D^(k−1) ≤ F·k², with no s.
-/

namespace Brocard.Stability

/-- Eliminate the square cofactor: the remaining prime-block budget already
bounds the index in terms of the squarefree kernel D. -/
theorem eliminate_cofactor {F A s O k D : ℕ} (hk : 1 ≤ k)
    (hD : D ≤ A) (hg : s^2*A^k ≤ F) (ho : O ≤ A*(s*k)^2) :
    O*D^(k-1) ≤ F*k^2 := by
  calc
    O*D^(k-1) ≤ (A*(s*k)^2)*A^(k-1) :=
      Nat.mul_le_mul ho (Nat.pow_le_pow_left hD _)
    _ = (s^2*A^k)*k^2 := by
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
      simp only [Nat.succ_sub_one, pow_succ A]
      ring
    _ ≤ F*k^2 := Nat.mul_le_mul_right _ hg

end Brocard.Stability
