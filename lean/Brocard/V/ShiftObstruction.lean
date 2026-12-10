import Mathlib

/-!
Claim V2.10. If p occurs once in a and at least twice in b,
then it occurs once in b+a and b-a.
-/

namespace Brocard.Carries

theorem shift_obstruction {a b p : ℕ} (hab : a ≤ b) (ha : p ∣ a)
    (ha2 : ¬ p ^ 2 ∣ a) (hb2 : p ^ 2 ∣ b) :
    (p ∣ b + a ∧ ¬ p ^ 2 ∣ b + a) ∧ (p ∣ b - a ∧ ¬ p ^ 2 ∣ b - a) := by
  have hb := dvd_trans (dvd_pow_self p (by decide : 2 ≠ 0)) hb2
  refine ⟨⟨dvd_add hb ha, fun h => ha2 ?_⟩, ⟨Nat.dvd_sub hb ha, fun h => ha2 ?_⟩⟩
  · simpa using Nat.dvd_sub h hb2
  · simpa only [Nat.sub_sub_self hab] using Nat.dvd_sub hb2 h

end Brocard.Carries
