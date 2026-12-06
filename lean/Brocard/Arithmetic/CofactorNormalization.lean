import Mathlib

/-!
Claim A9.1: a² divides n! when 0 < 2a ≤ n; and when a² divides F, F + a² is a square z²
exactly when z = ax with F + a² = a²x².
-/

namespace Brocard.Stability

/-- Each a up to n/2 has its square in n!, using the factors a and 2*a. -/
theorem small_shift_square_dvd {a n : ℕ} (ha : 0 < a) (hn : 2*a ≤ n) :
    a^2 ∣ n.factorial := by
  have hi : 0 < 2*a := by omega
  have hj : a ≤ 2*a - 1 := by omega
  have hd := Nat.dvd_factorial ha hj
  have hfac : (2*a).factorial = (2*a) * (2*a-1).factorial := by
    calc
      (2*a).factorial = ((2*a-1)+1).factorial := by rw [Nat.sub_add_cancel hi]
      _ = (2*a) * (2*a-1).factorial := by rw [Nat.factorial_succ, Nat.sub_add_cancel hi]
  apply dvd_trans _ (Nat.factorial_dvd_factorial hn)
  rw [hfac, pow_two]
  exact Nat.mul_dvd_mul (by exact ⟨2, by omega⟩) hd

/-- Under the square-divisor hypothesis, the shifted root is a multiple of the shift. -/
theorem normalize_shift {F a z : ℕ} (hdiv : a^2 ∣ F) :
    F + a^2 = z^2 ↔ ∃ x : ℕ, z = a*x ∧ F + a^2 = a^2*x^2 := by
  constructor
  · intro h
    have hd : a^2 ∣ z^2 := h ▸ dvd_add hdiv dvd_rfl
    obtain ⟨x, hx⟩ := (Nat.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hd
    exact ⟨x, hx, by rw [h, hx, mul_pow]⟩
  · rintro ⟨x, hx, h⟩
    simpa [hx, mul_pow] using h

end Brocard.Stability
