import Mathlib
import Brocard.Arithmetic.UpperHalfPrime

/-!
Claim A8.6: if r(r + 2) = n! and a prime p ≡ 5 (mod 8) lies in (n/2, n], neither r nor
r + 2 is a square.
-/

namespace Brocard.QuarticDepth

/-- A prime that occurs exactly once at p=5 mod 8 rules out a square
on either actual neighbor of the Brown root, without analytic assumptions. -/
theorem neighbors_not_squares_of_once {N r p : ℕ} [inst : Fact p.Prime]
    (hN : N = r * (r+2)) (hclass : p % 8 = 5) (hd : p ∣ N) (honce : ¬p^2 ∣ N) :
    (¬IsSquare r) ∧ (¬IsSquare (r+2)) := by
  have hne : p ≠ 2 := by omega
  rw [hN] at hd honce
  constructor
  · rintro ⟨w, hw⟩
    rcases inst.out.dvd_mul.mp hd with hl | hh
    · rw [hw] at hl honce
      have hpw := inst.out.dvd_of_dvd_pow (n := 2) (by simpa [pow_two] using hl)
      exact honce (dvd_mul_of_dvd_left (by simpa [pow_two] using pow_dvd_pow_of_dvd hpw 2) _)
    · have hz := (ZMod.natCast_eq_zero_iff _ p).mpr hh
      rw [hw] at hz
      push_cast at hz
      have hsq : IsSquare (-2 : ZMod p) := ⟨w, by linear_combination -hz⟩
      have := (ZMod.exists_sq_eq_neg_two_iff hne).mp hsq
      omega
  · rintro ⟨w, hw⟩
    rcases inst.out.dvd_mul.mp hd with hl | hh
    · have hz := (ZMod.natCast_eq_zero_iff _ p).mpr hl
      have hwz := congrArg (fun x : ℕ => (x : ZMod p)) hw
      push_cast at hwz
      have hsq : IsSquare (2 : ZMod p) := ⟨w, by linear_combination hwz - hz⟩
      have := (ZMod.exists_sq_eq_two_iff hne).mp hsq
      omega
    · rw [hw] at hh honce
      have hpw := inst.out.dvd_of_dvd_pow (n := 2) (by simpa [pow_two] using hh)
      exact honce (dvd_mul_of_dvd_right (by simpa [pow_two] using pow_dvd_pow_of_dvd hpw 2) _)

/-- Specialization to factorial neighbors, with the prime in (n/2,n] supplied. -/
theorem factorial_neighbors_not_squares {n r p : ℕ} [inst : Fact p.Prime]
    (hN : n.factorial = r * (r+2)) (hclass : p % 8 = 5)
    (hle : p ≤ n) (hhalf : n < 2*p) : (¬IsSquare r) ∧ (¬IsSquare (r+2)) := by
  apply neighbors_not_squares_of_once hN hclass (Nat.dvd_factorial inst.out.pos hle)
  rw [inst.out.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero n),
    Brocard.factorial_valuation_one_upper_half inst.out hle hhalf]
  decide

end Brocard.QuarticDepth
