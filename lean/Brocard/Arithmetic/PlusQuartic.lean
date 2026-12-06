import Mathlib
import Brocard.Arithmetic.UpperHalfPrime

/-!
Claim A6.13: assuming every n ≥ 7 has a prime p ≡ 3 (mod 4) with n/2 < p ≤ n, the equation
n! = 4t²(t² + 1) has no solution. The prime theorem is a hypothesis, not proved here.
-/

namespace Brocard

/-- A prime congruent to 3 modulo 4 that occurs exactly once in N
excludes N = 4*t^2*(t^2+1). -/
theorem plus_quartic_of_prime_once {p N : ℕ} [hp : Fact p.Prime]
    (hclass : p % 4 = 3) (hdiv : p ∣ N) (honce : ¬p^2 ∣ N)
    (t : ℕ) : N ≠ 4 * t^2 * (t^2 + 1) := by
  intro he
  have hN : N = (2 * t)^2 * (t^2 + 1) := by rw [he]; ring
  rw [hN] at hdiv honce
  rcases hp.out.dvd_mul.mp hdiv with hsq | hplus
  · have ht : p ∣ 2 * t := hp.out.dvd_of_dvd_pow hsq
    exact honce (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd ht 2) _)
  · have hz := (ZMod.natCast_eq_zero_iff (t^2 + 1) p).mpr hplus
    push_cast at hz
    exact ZMod.mod_four_ne_three_of_sq_eq_neg_one (y := (t : ZMod p))
      (eq_neg_of_add_eq_zero_left hz) hclass

/-- Factorial specialization with the exact-once and residue-class witnesses supplied. -/
theorem factorial_plus_quartic_of_witness {p n : ℕ} [hp : Fact p.Prime]
    (hclass : p % 4 = 3) (hle : p ≤ n) (honce : ¬p^2 ∣ n.factorial)
    (t : ℕ) : n.factorial ≠ 4 * t^2 * (t^2 + 1) :=
  plus_quartic_of_prime_once hclass (Nat.dvd_factorial hp.out.pos hle) honce t

/-- A witness in (n/2,n] suffices, with its factorial valuation derived above. -/
theorem factorial_plus_quartic_of_interval_prime {p n : ℕ} [hp : Fact p.Prime]
    (hclass : p % 4 = 3) (hle : p ≤ n) (hhalf : n < 2*p) (t : ℕ) :
    n.factorial ≠ 4 * t^2 * (t^2 + 1) := by
  apply factorial_plus_quartic_of_witness hclass hle _ t
  rw [hp.out.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero n),
      factorial_valuation_one_upper_half hp.out hle hhalf]
  decide

/-- Global quartic exclusion, conditional only on the indicated classical
prime-in-interval assertion. The small factorials are handled internally. -/
theorem factorial_plus_quartic_of_breusch
    (primes : ∀ n : ℕ, 7 ≤ n → ∃ p : ℕ,
      p.Prime ∧ p % 4 = 3 ∧ p ≤ n ∧ n < 2*p) (n t : ℕ) :
    n.factorial ≠ 4 * t^2 * (t^2 + 1) := by
  by_cases hn : 7 ≤ n
  · obtain ⟨p, hp, hclass, hle, hhalf⟩ := primes n hn
    letI : Fact p.Prime := ⟨hp⟩
    exact factorial_plus_quartic_of_interval_prime hclass hle hhalf t
  · intro he
    have hfac : n.factorial ≤ 720 :=
      (Nat.factorial_le (show n ≤ 6 by omega)).trans (by decide)
    have ht : t ≤ 3 := by
      by_contra h
      have ht2 : 4^2 ≤ t^2 := Nat.pow_le_pow_left (by omega) _
      have hb := Nat.mul_le_mul (Nat.mul_le_mul_left 4 ht2) (Nat.add_le_add_right ht2 1)
      omega
    interval_cases n <;> interval_cases t <;> contradiction

end Brocard
