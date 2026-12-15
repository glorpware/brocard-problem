import Mathlib

/-!
Claim B8.135. If a sum with decreasing precision fractions passes
the strict test, at least one untrimmed prefix must also pass.

Uncompiled draft. The signed terms are already in precision order.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

private theorem prefix_bound {u : ℝ} (x r : ℕ → ℝ) (hr : Antitone r) (n : ℕ)
    (h : ∀ k ≤ n, |∑ i ∈ range k, x i| ≤ u) :
    |(∑ i ∈ range n, r i * x i) - r n * (∑ i ∈ range n, x i)| ≤ (r 0 - r n) * u := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h₁ := ih fun k hk => h k (by omega)
    have h₂ := mul_le_mul_of_nonneg_left (h (n + 1) le_rfl)
      (sub_nonneg.mpr (hr (Nat.le_succ n)))
    rw [sum_range_succ (fun i => r i * x i),
      show (∑ i ∈ range n, r i * x i) + r n * x n -
          r (n + 1) * (∑ i ∈ range (n + 1), x i) =
        ((∑ i ∈ range n, r i * x i) - r n * (∑ i ∈ range n, x i)) +
          (r n - r (n + 1)) * (∑ i ∈ range (n + 1), x i) by
        rw [sum_range_succ x]; ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr (hr (Nat.le_succ n)))]
    linarith only [h₁, h₂]

theorem prefix_hit {u : ℝ} (x r : ℕ → ℝ) (hr : Antitone r) (n : ℕ)
    (h₀ : r 0 ≤ 1) (hn : 0 ≤ r n)
    (hit : u < |∑ i ∈ range n, r i * x i|) :
    ∃ k ≤ n, u < |∑ i ∈ range k, x i| := by
  by_contra! h
  have hu : 0 ≤ u := (abs_nonneg _).trans (h 0 (Nat.zero_le n))
  have h₁ := prefix_bound x r hr n h
  have h₂ := mul_le_mul_of_nonneg_left (h n le_rfl) hn
  let a := ∑ i ∈ range n, r i * x i
  let b := r n * (∑ i ∈ range n, x i)
  have hb : |b| ≤ r n * u := by
    dsimp only [b]
    rw [abs_mul, abs_of_nonneg hn]
    exact h₂
  have ht : |a| ≤ |a - b| + |b| := by simpa only [sub_add_cancel] using abs_add_le (a - b) b
  change u < |a| at hit
  change |a - b| ≤ _ at h₁
  linarith only [h₁, ht, hb, hit, mul_le_mul_of_nonneg_right h₀ hu]

end Brocard.Draft.Cover
