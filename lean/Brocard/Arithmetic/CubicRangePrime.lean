import Mathlib
import Brocard.Arithmetic.UpperPrimeFromOddPart

/-!
Claim A10.14: the same conditions with 64·l ≤ n³ give a prime p ≡ 5 or 7 (mod 8) above n/2
that divides l exactly once.
-/

namespace Brocard.RootShift

private theorem cubic_exponential (k : ℕ) : (k+4)^3 ≤ 64 * 5^k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [pow_succ]
    change (k+1+4)^3 ≤ 64 * (5^k * 5)
    nlinarith [Nat.zero_le (k^3), Nat.zero_le (k^2)]

/-- A prime of odd valuation witnessing the -2 obstruction lies above n/2
and occurs to valuation one whenever 64l ≤ n³. It may exceed n. -/
theorem large_prime_cubic {l n m w : ℕ} (hl : 0<l) (hsize : 64*l≤n^3)
    (hB : Brocard.IsSolution n m) (hw : m=w^2+(l+1))
    (h : (ordCompl[2] l)%8=5 ∨ (ordCompl[2] l)%8=7) :
    ∃ p : ℕ, p.Prime ∧ p ∣ l ∧ n<2*p ∧ (p%8=5 ∨ p%8=7) ∧ padicValNat p l=1 := by
  obtain ⟨p,hp,hd,ho,hr⟩ := odd_part_witness h
  letI : Fact p.Prime := ⟨hp⟩
  have hp5 : 5≤p := by omega
  have hval := (inert_factor_budget hl hB hw hd ho hr).2.2
  let e := padicValNat p l
  have heo : Odd e := ho
  have hdv : n/p ≤ e := by
    have hh := padicValNat_factorial_mul (p:=p) (n/p)
    rw [padicValNat_mul_div_factorial] at hh
    dsimp [e]
    omega
  have hn : n < (e+1)*p := (Nat.div_lt_iff_lt_mul (by omega : 0<p)).mp (by omega)
  have hone : e=1 := by
    by_contra hh
    have he3 : 3≤e := by obtain ⟨v,hv⟩ := heo; omega
    let k := e-3
    have hk : e=k+3 := by dsimp [k]; omega
    have hpow : 5^k≤p^k := Nat.pow_le_pow_left hp5 k
    have hash : (e+1)^3 ≤ 64*p^k := by
      rw [hk]
      exact (cubic_exponential k).trans (Nat.mul_le_mul_left _ hpow)
    have hpowle : p^(k+3) ≤ l := by
      rw [←hk]
      exact Nat.le_of_dvd hl pow_padicValNat_dvd
    have ub := Nat.mul_le_mul_right (p^3) hash
    have ub' : ((e+1)*p)^3≤64*l := by
      rw [mul_pow]
      rw [pow_add] at hpowle
      exact ub.trans (by nlinarith)
    have lt : n^3 < ((e+1)*p)^3 := Nat.pow_lt_pow_left hn (by decide)
    omega
  refine ⟨p,hp,hd,?_,hr,hone⟩
  simpa [hone] using hn

end Brocard.RootShift
