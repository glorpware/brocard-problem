import Mathlib

/-!
Claim R1.3: an integer polynomial taking values ±1 at points at least 3 apart takes equal
values there.
-/

namespace Brocard.Quartet

/-- Integer polynomial signs at points three or more apart must agree if both
    values are ±1. Uses mathlib's divided-difference congruence. -/
theorem distant_signs (Q : Polynomial ℤ) {a b : ℤ} (hab : a+3 ≤ b)
    (ha : Q.eval a = 1 ∨ Q.eval a = -1)
    (hb : Q.eval b = 1 ∨ Q.eval b = -1) :
    Q.eval a = Q.eval b := by
  obtain ⟨c, hc⟩ := Polynomial.sub_dvd_eval_sub b a Q
  change Q.eval b - Q.eval a = (b - a) * c at hc
  rcases ha with h | h <;> rcases hb with j | j <;> rw [h, j] at hc ⊢ <;> try rfl
  all_goals
    exfalso
    by_cases hneg : c < 0
    · have hh : 1 ≤ -c := by omega
      nlinarith [mul_le_mul_of_nonneg_left hh (show 0 ≤ b-a by omega)]
    · by_cases hz : c = 0
      · subst c
        norm_num at hc
      · have hh : 1 ≤ c := by omega
        nlinarith [mul_le_mul_of_nonneg_left hh (show 0 ≤ b-a by omega)]

end Brocard.Quartet
