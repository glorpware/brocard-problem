import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Positivity

/-!
Claim M4.10: an exact unitary-divisor parametrization of two integers translated
by one positive shift into powers of the same base. This does not assume abc.

The unitary-divisor reduction appears in Dubickas and Sha, "Multiplicative
dependence of the translations of algebraic numbers" (2018), Section 4.5,
Algorithm 1, DOI 10.4171/RMI/1043. The present statement retains both exponents
and the positive-shift condition explicitly.
-/

namespace Brocard.CommonBase

private theorem base_power_coprime_pred {b i d : ℕ} (hb : 2 ≤ b) (hd : 1 ≤ d) :
    (b ^ i).Coprime (b ^ d - 1) := by
  apply Nat.coprime_of_dvd
  intro q hq hqi hqd
  have hqb : q ∣ b := hq.dvd_of_dvd_pow hqi
  have hqpow : q ∣ b ^ d := hqb.trans (dvd_pow_self b (by omega))
  have hpow : 1 ≤ b ^ d := le_trans (by omega : 1 ≤ b) (Nat.le_pow (by omega))
  have hdiv := Nat.dvd_sub hqpow hqd
  have heq : b ^ d - (b ^ d - 1) = 1 := by omega
  exact hq.not_dvd_one (heq ▸ hdiv)

/-- Positive shared shifts correspond exactly to unitary divisors `X` of the
unshifted difference, with `X > F` and `1 + (G-F)/X` a further power of the base.
The two explicit factors avoid any division convention at zero. -/
theorem shared_shift_iff_unitary {F G p b i d : ℕ} (hFG : F < G)
    (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d) :
    (F + p = b ^ i ∧ G + p = b ^ (i + d)) ↔
      ∃ X H : ℕ, X = b ^ i ∧ H + 1 = b ^ d ∧ G - F = X * H ∧
        F < X ∧ p = X - F ∧ X.Coprime H := by
  constructor
  · rintro ⟨h₁, h₂⟩
    have hpow : 1 ≤ b ^ d := le_trans (by omega : 1 ≤ b) (Nat.le_pow (by omega))
    refine ⟨b ^ i, b ^ d - 1, rfl, by omega, ?_, by omega, by omega,
      base_power_coprime_pred hb hd⟩
    rw [Nat.mul_sub, mul_one, ← pow_add, ← h₂, ← h₁]
    omega
  · rintro ⟨X, H, hX, hH, hD, hFX, hpX, _⟩
    have h₁ : F + p = X := by omega
    refine ⟨h₁.trans hX, ?_⟩
    rw [pow_add, ← hX, ← hH, Nat.mul_add, mul_one]
    omega

end Brocard.CommonBase
