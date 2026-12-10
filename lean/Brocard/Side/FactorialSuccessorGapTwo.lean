import Brocard.Side.FactorialSuccessorGcd
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic

/-!
Claim W1.3 — Common divisors two indices apart

The gcd of i! + 1 and (i+2)! + 1 equals the gcd of i! + 1 and i²+3i+1.
An odd divisor d of i! + 1 divides the later successor exactly when
(2i+3)² is congruent to 5 modulo d.
-/

namespace Brocard.FactorialSuccessor

/-- Two factorial steps give the explicit polynomial i² + 3i + 1. -/
theorem gcd_gap_two (i : ℕ) :
    (i.factorial + 1).gcd ((i + 2).factorial + 1) =
      (i.factorial + 1).gcd (i ^ 2 + 3 * i + 1) := by
  rw [gcd_eq_tail (by omega : i ≤ i + 2)]
  have hprod : (i + 2).factorial = ((i + 2) * (i + 1)) * i.factorial := by
    rw [Nat.factorial_succ (i + 1), Nat.factorial_succ i, Nat.mul_assoc]
  rw [hprod, Nat.mul_div_cancel _ (Nat.factorial_pos i)]
  congr 1
  have h : (i + 2) * (i + 1) = i ^ 2 + 3 * i + 1 + 1 := by ring
  omega

/-- W1.3. The quadratic gcd formula holds at every natural index. For an
odd divisor of the first successor, the specified square residue is an exact
criterion for divisibility of the successor two steps later. -/
theorem gap_two_overlap (i : ℕ) :
    (i.factorial + 1).gcd ((i + 2).factorial + 1) =
      (i.factorial + 1).gcd (i ^ 2 + 3 * i + 1) ∧
    ∀ d : ℕ, Odd d → d ∣ i.factorial + 1 →
      (d ∣ (i + 2).factorial + 1 ↔ (2 * i + 3) ^ 2 ≡ 5 [MOD d]) := by
  refine ⟨gcd_gap_two i, ?_⟩
  intro d hodd hd
  have hdiv : d ∣ (i + 2).factorial + 1 ↔ d ∣ i ^ 2 + 3 * i + 1 := by
    simpa [Nat.dvd_gcd_iff, hd] using (congrArg (d ∣ ·) (gcd_gap_two i)).to_iff
  have hid : (2 * i + 3) ^ 2 = 5 + 4 * (i ^ 2 + 3 * i + 1) := by ring
  rw [hdiv, Nat.ModEq.comm, hid, Nat.modEq_iff_dvd' (by omega), Nat.add_sub_cancel_left]
  have hc : d.Coprime 4 := hodd.coprime_two_right.pow_right 2
  exact ⟨fun h => dvd_mul_of_dvd_right h _, hc.dvd_of_dvd_mul_left⟩

end Brocard.FactorialSuccessor
