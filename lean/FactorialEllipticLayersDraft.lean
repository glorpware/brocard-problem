/-!
E6 fourth-round auxiliary proof attempts.
DRAFT: not compiled or imported. No axiom audit or complete formalization.
Darmon–Merel is represented only by a hypothesis in the implication below.
-/
import Mathlib

namespace Brocard.E6LayersDraft

theorem square_average (a b c d : ℤ)
    (hc : c^2 + 6*b^2 = a^2) (hd : d^2 = a^2 + 6*b^2) :
    c^2 + d^2 = 2*a^2 := by
  linarith

theorem power_average (a c d A C D k : ℕ)
    (ha : a = A^k) (hc : c = C^k) (hd : d = D^k)
    (h : c^2 + d^2 = 2*a^2) :
    C^(k*2) + D^(k*2) = 2*A^(k*2) := by
  rw [ha, hc, hd] at h
  simpa only [pow_mul] using h

theorem no_all_powers_of_no_ap (a c d k : ℕ)
    (hca : c < a) (had : a < d)
    (h : c^2 + d^2 = 2*a^2)
    (hDM : ∀ A C D : ℕ, C^k < A^k → A^k < D^k →
      C^(k*2) + D^(k*2) ≠ 2*A^(k*2)) :
    ¬ ∃ A C D : ℕ, a = A^k ∧ c = C^k ∧ d = D^k := by
  rintro ⟨A, C, D, ha, hc, hd⟩
  exact hDM A C D (by simpa only [ha, hc] using hca)
    (by simpa only [ha, hd] using had)
    (power_average a c d A C D k ha hc hd h)

theorem high_layer_prime (p m i : ℕ)
    (hp : 2*m ≤ p) (hm : 2^i ≤ m) :
    2^(i+1) ≤ p := by
  rw [pow_succ]
  omega

theorem layer_exponent_identity (s h : ℤ) :
    (s-h)*(s+h+3) = s*(s+3)-h*(h+3) := by
  ring

theorem repeated_exponent_bound (e : ℕ) (he : 2 ≤ e) :
    e ≤ 2*(e-1) := by
  omega

end Brocard.E6LayersDraft
