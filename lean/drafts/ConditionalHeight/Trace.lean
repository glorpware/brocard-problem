-- --- Imports --- --

import drafts.ConditionalHeight.Local
import drafts.ConditionalHeight.LogBounds

/-!
Claim E8.5. Assume H. If N = a(a + 1) is at least 2^72 and divisible by 3^5,
then log N is at most the weighted prime cost of N plus 72.

Uncompiled draft of (2). The single correction at 3 is retained before rounding.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

open Finset Real

-- --- Gain and trace bounds --- --

----------------------------------------------------------------
/-- Separate log N, the weighted cost and the unique correction at three. -/
private theorem sum_gain {N : ℕ} (hN : 0 < N) (h₃ : 5 ≤ N.factorization 3) :
    (∑ p ∈ N.primeFactors, gain p (N.factorization p) * log p) =
      7 / 30 * log N - 1 / 15 * cost N - 7 / 10 * log 3 := by
  have hp₃ : 3 ∈ N.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_three, Nat.dvd_of_factorization_pos (by omega), hN.ne'⟩
  have hcorr :
      (∑ p ∈ N.primeFactors, (if p = 3 then (7 : ℝ) / 10 else 0) * log p) =
        7 / 10 * log 3 := by
    rw [sum_eq_single_of_mem 3 hp₃]
    · norm_num
    · intro p _ hp
      simp [hp]
  rw [← hcorr, Real.log_nat_eq_sum_factorization N, Finsupp.sum, Nat.support_factorization,
    cost, Finset.mul_sum, Finset.mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro p hp
  have he := ((Nat.prime_of_mem_primeFactors hp).factorization_pos_of_dvd
    hN.ne' (Nat.dvd_of_mem_primeFactors hp)).ne'
  rw [gain, ite_eq_right he]
  ring

----------------------------------------------------------------
/-- Use the squared trace to reduce its logarithm to the scale of log N. -/
private theorem trace_log {k N : ℕ} (hk : 0 < k) (hN : 0 < N) (h : k ^ 2 ≤ 32 * N) :
    log k / 3 + 3 ≤ log N / 6 + 4 := by
  have h' : (k : ℝ) ^ 2 ≤ 2 ^ 5 * (N : ℝ) := by
    have h'' : k ^ 2 ≤ 2 ^ 5 * N := by simpa only [show (2 : ℕ) ^ 5 = 32 by decide] using h
    exact_mod_cast h''
  have hl := log_le_log (by positivity) h'
  rw [log_mul (by norm_num) (by positivity), log_pow, log_pow] at hl
  norm_num at hl
  linarith only [hl, log_two_bounds.2]

-- --- The arithmetic consequence of H --- --

----------------------------------------------------------------
/-- The intermediate arithmetic hypothesis (2), independent of the language of jets. -/
def ConsecutiveBound : Prop :=
  ∀ a : ℕ, 2 ^ 72 ≤ a * (a + 1) → 5 ≤ (a * (a + 1)).factorization 3 →
    log ((a * (a + 1) : ℕ) : ℝ) ≤ cost (a * (a + 1)) + 72

----------------------------------------------------------------
/-- Apply H with the exponents of the consecutive product. -/
theorem cost_bound (H : Height) : ConsecutiveBound := by
  intro a hn h₃
  have ha : 0 < a := by
    by_contra! h
    have : a = 0 := by omega
    simp [this] at hn
  have hN : 0 < a * (a + 1) := by positivity
  have hk : 2 ^ 36 ≤ 4 * a + 2 := by
    by_contra! h
    have hsq := Nat.pow_le_pow_left h.le 2
    norm_num at hn hsq
    nlinarith
  have hu : (4 * a + 2) ^ 2 ≤ 32 * (a * (a + 1)) := by nlinarith
  have hg := H (4 * a + 2) (a * (a + 1)) hk hN h₃ (by
    intro p hp
    exact @local_test a ha p hp)
  rw [sum_gain hN h₃] at hg
  linarith only [hg, trace_log (by positivity) hN hu, log_three_bounds.2]

end Brocard.Draft.ConditionalHeight
