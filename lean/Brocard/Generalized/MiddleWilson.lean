import Mathlib
import Brocard.Generalized.PrimeShiftCutoff

/-!
Claim J4.3: if (p+r)! + p = m^k with k ≥ 2 then r! ≡ 1 mod p.
-/

namespace Brocard.PrimeShift

private theorem cast_rising (p r : ℕ) :
    (((p+1).ascFactorial r : ℕ) : ZMod p) = (r.factorial : ℕ) := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [Nat.ascFactorial_succ, Nat.factorial_succ, Nat.cast_mul, Nat.cast_mul, ih]
    push_cast
    simp [add_comm]

/-- With n=p+r the shifted equation forces r! = 1 modulo p.
The statement also works without separately assuming r<p. -/
theorem middle_wilson {r p m k : ℕ} [Fact p.Prime] (hk : 2 ≤ k)
    (h : (p+r).factorial + p = m^k) : (r.factorial : ZMod p) = 1 := by
  have hp := (Fact.out : Nat.Prime p)
  have hm := shift_dvd_base hp (by omega) h
  have hsum := (pow_dvd_pow_of_dvd hm 2).trans (pow_dvd_pow m hk)
  rw [← h] at hsum
  have hfac : p.factorial = p * (p-1).factorial := by
    have hs : p-1+1=p := Nat.sub_add_cancel hp.one_le
    calc p.factorial = (p-1+1).factorial := congrArg Nat.factorial hs.symm
         _ = p * (p-1).factorial := by rw [Nat.factorial_succ, hs]
  rw [← Nat.factorial_mul_ascFactorial, hfac, pow_two] at hsum
  have heq : p ∣ (p-1).factorial * (p+1).ascFactorial r + 1 := by
    apply (Nat.mul_dvd_mul_iff_left hp.pos).mp
    convert hsum using 1
    ring
  have hmod := (ZMod.natCast_eq_zero_iff _ p).2 heq
  rw [Nat.cast_add,Nat.cast_mul,Nat.cast_one,cast_rising,ZMod.wilsons_lemma] at hmod
  linear_combination -hmod

end Brocard.PrimeShift
