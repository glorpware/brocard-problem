import Brocard.Modular.CompositeDividesFactorial

/-! Claim B3.2. Arbitrarily late factorial indices have an entire prescribed
window of composite offsets which divide the factorial. -/

namespace Brocard

/-- At arbitrarily large n, all the moduli n+1 through n+H are composite
and give the residue of the square 1 for n!+1. -/
theorem composite_offset_window (H T : ℕ) :
    ∃ n : ℕ, T ≤ n ∧ ∀ j : ℕ, 1 ≤ j → j ≤ H →
      ¬(n + j).Prime ∧ n + j ∣ n.factorial ∧
      (n.factorial + 1) % (n + j) = 1 % (n + j) := by
  let W := (H + 1).factorial
  let t := T + H + 8
  let n := t * W + 1
  have hW : 1 ≤ W := Nat.factorial_pos _
  have ht : t ≤ t * W := by simpa using Nat.mul_le_mul_left t hW
  refine ⟨n, by dsimp [n, t] at *; omega, ?_⟩
  intro j hj hH
  obtain ⟨b, hb⟩ := Nat.dvd_factorial (Nat.succ_pos j) (Nat.succ_le_succ hH)
  change W = (j + 1) * b at hb
  have hbpos : 0 < b := by
    by_contra! hz
    simp [show b = 0 by omega] at hb
    omega
  have htb : 0 < t * b := Nat.mul_pos (by dsimp [t]; omega) hbpos
  have hprod : n + j = (j + 1) * (t * b + 1) := by
    dsimp only [n]
    rw [hb]
    ring
  have hc : ¬(n + j).Prime := by
    rw [hprod]
    exact Nat.not_prime_mul (by omega) (by omega)
  have hd : n + j ∣ n.factorial := composite_dvd_factorial (by dsimp [n,t] at *; omega)
    (by dsimp [n,t] at *; omega) (by dsimp [n,t] at *; omega) hc
  refine ⟨hc, hd, ?_⟩
  obtain ⟨k, hk⟩ := hd
  rw [hk, Nat.add_comm, Nat.add_mul_mod_self_left]

end Brocard
