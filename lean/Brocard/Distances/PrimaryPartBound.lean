import Mathlib

/-!
Claim M3.1: the largest power of a prime q dividing n! is at most 2^n.
-/

namespace Brocard.CommonBase

/-- The full part of a factorial supported on a single prime never exceeds 2^n. -/
theorem primary_factor_le_two_pow {q : ℕ} (hq : q.Prime) (n : ℕ) :
    q ^ padicValNat q n.factorial ≤ 2^n := by
  haveI : Fact q.Prime := ⟨hq⟩
  have hqpos := hq.pos
  have ha := (q-1).lt_two_pow_self
  have hbase : q ≤ 2^(q-1) := by omega
  calc q ^ padicValNat q n.factorial ≤ (2^(q-1))^padicValNat q n.factorial :=
         Nat.pow_le_pow_left hbase _
       _ = 2^((q-1)*padicValNat q n.factorial) := by rw [pow_mul]
       _ ≤ 2^n := by
         apply Nat.pow_le_pow_right (by decide)
         rw [sub_one_mul_padicValNat_factorial]
         exact Nat.sub_le _ _

end Brocard.CommonBase
