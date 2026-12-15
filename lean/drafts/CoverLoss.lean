import Mathlib

/-!
Claims B8.136 and B8.143. Reducing precision cannot increase the log
moment. Dropping the primes outside a prefix costs at most half the
squared tilt times the sum of the squared tail weights.

Uncompiled draft. The prime estimates giving a vanishing loss for
the chosen prefix, and the local estimates, are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset Real

variable {ι : Type*}

theorem moment_mono (s : Finset ι) (b r : ι → ℝ) (t : ℝ)
    (hr : ∀ i ∈ s, |r i| ≤ 1) :
    ∑ i ∈ s, log (cosh (t * (r i * b i))) ≤ ∑ i ∈ s, log (cosh (t * b i)) := by
  apply sum_le_sum
  intro i hi
  apply log_le_log (cosh_pos _)
  rw [cosh_le_cosh, mul_left_comm, abs_mul]
  exact mul_le_of_le_one_left (abs_nonneg _) (hr i hi)

theorem tail_loss (s : Finset ι) (b : ι → ℝ) (t : ℝ) :
    (∑ i ∈ s, log (cosh (t * b i))) ≤ (t ^ 2 / 2) * ∑ i ∈ s, b i ^ 2 := by
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  calc
    _ ≤ (t * b i) ^ 2 / 2 :=
      (log_le_iff_le_exp (cosh_pos _)).mpr (cosh_le_exp_half_sq _)
    _ = _ := by ring

theorem prefix_loss {s S : Finset ι} [DecidableEq ι] (hs : s ⊆ S) (b : ι → ℝ) (t : ℝ) :
    (∑ i ∈ S, log (cosh (t * b i))) - (∑ i ∈ s, log (cosh (t * b i))) ≤
      (t ^ 2 / 2) * ∑ i ∈ S \ s, b i ^ 2 := by
  rw [← sum_sdiff hs, add_sub_cancel_right]
  exact tail_loss _ _ _

end Brocard.Draft.Cover
