import Mathlib

/-!
Claim J4.1: if p is prime, k ≥ 2 and n! + p = m^k, then n < 2p.
-/

namespace Brocard.PrimeShift

/-- In the middle range the base is divisible by the prime shift. -/
theorem shift_dvd_base {n p m k : ℕ} (hp : p.Prime) (hn : p ≤ n)
    (h : n.factorial + p = m^k) : p ∣ m := by
  apply hp.dvd_of_dvd_pow (n:=k)
  rw [← h]
  exact dvd_add (Nat.dvd_factorial hp.pos hn) (dvd_refl p)

/-- A fixed prime shift and every genuine exponent share this explicit index cutoff. -/
theorem index_lt_twice {n p m k : ℕ} (hp : p.Prime) (hk : 2 ≤ k)
    (h : n.factorial + p = m^k) : n < 2*p := by
  by_contra! hn
  have hm := shift_dvd_base hp (by omega) h
  have hd := Nat.dvd_factorial hp.pos (le_refl p)
  have hs : p^2 ∣ n.factorial := by
    rw [pow_two]
    exact ((Nat.mul_dvd_mul hd hd).trans (Nat.factorial_mul_factorial_dvd_factorial_add p p)).trans
      (Nat.factorial_dvd_factorial (by omega))
  have hsum := (pow_dvd_pow_of_dvd hm 2).trans (pow_dvd_pow m hk)
  rw [← h] at hsum
  have hbad := Nat.le_of_dvd hp.pos ((Nat.dvd_add_right hs).1 hsum)
  have hlarge := hp.one_lt
  nlinarith only [hbad, hlarge]

end Brocard.PrimeShift
