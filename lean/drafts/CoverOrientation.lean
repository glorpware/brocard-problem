import drafts.SupportCorrect

/-!
Claim B8.134. The absolute logarithmic test passes precisely when one of the
two complementary error products is small enough. Given the corresponding
congruences, a convergent of the guessed residue recovers one signed root.

Uncompiled draft. The input congruences are those in B8.130.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

open Real

private theorem error_log {M R T : ℤ} (hM : 0 < M) (hR : 0 < R) (hT : 0 < T) :
    log (2 * (R : ℝ)) < log M - 2 * log T ↔ 2 * R * T ^ 2 < M := by
  have ht : 0 < (T : ℝ) := by exact_mod_cast hT
  have hr : 0 < (R : ℝ) := by exact_mod_cast hR
  have hm : 0 < (M : ℝ) := by exact_mod_cast hM
  have hp : log ((T : ℝ) ^ 2) = 2 * log T := by rw [log_pow]; norm_num
  rw [lt_sub_iff_add_lt, ← hp, ← log_mul (by positivity) (by positivity),
    log_lt_log_iff (by positivity) hm]
  norm_cast

theorem either_size {M R T V : ℤ} (hR : 0 < R) (hT : 0 < T) (hV : 0 < V)
    (h : M = T * V) :
    log (2 * (R : ℝ)) < |log M - 2 * log T| ↔
      2 * R * T ^ 2 < M ∨ 2 * R * V ^ 2 < M := by
  have hm : 0 < M := by rw [h]; exact mul_pos hT hV
  have hl : log M = log T + log V := by
    rw [h, Int.cast_mul, log_mul (by positivity) (by positivity)]
  have he : -(log M - 2 * log T) = log M - 2 * log V := by linarith only [hl]
  rw [abs_eq_max_neg, lt_max_iff, he, error_log hm hR hT, error_log hm hR hV]

theorem recover_either {M R T V C s : ℤ} (hR : 0 < R) (hT : 0 < T) (hV : 0 < V)
    (h : M = T * V) (hs : |s| ≤ R) (hs' : |1 - s| ≤ R)
    (ht : M ∣ T * (s - C)) (hv : M ∣ V * (1 - s - C))
    (hb : log (2 * (R : ℝ)) < |log M - 2 * log T|) :
    ∃ a : ℤ, (a = s ∨ a = 1 - s) ∧
      ∃ i : ℕ, (C : ℚ) - M * ((C : ℝ) / M).convergent i = (a : ℚ) := by
  rcases (either_size hR hT hV h).mp hb with h₁ | h₂
  · exact ⟨s, Or.inl rfl, recover_integer hT hs h₁ ht⟩
  · exact ⟨1 - s, Or.inr rfl, recover_integer hV hs' h₂ hv⟩

end Brocard.Draft.Support
