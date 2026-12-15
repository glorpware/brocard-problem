import Mathlib

/-!
Claim E3.118. If the dyadic pieces have total weight at least
b n and every prime in piece j has weight at most 4 n L / Y j,
one piece has at least d Y j / (L (j+1)^2) primes for 16d ≤ b.

Uncompiled draft. The input weights and sizes may be arbitrary
real numbers satisfying the displayed budgets. No equidistribution
in each dyadic interval is assumed.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset

private lemma reciprocal_budget (m : ℕ) :
    ∑ j ∈ range m, 1 / ((j : ℝ) + 1) ^ 2 ≤ 2 - 1 / (m : ℝ) := by
  induction m with
  | zero => norm_num
  | succ m ih =>
    rw [sum_range_succ, Nat.cast_succ]
    cases m with
    | zero => norm_num
    | succ k =>
      have hp : (0 : ℝ) < ↑(Nat.succ k) := by positivity
      have he : 1 / ((Nat.succ k : ℝ) + 1) ^ 2 ≤
          1 / (Nat.succ k : ℝ) - 1 / ((Nat.succ k : ℝ) + 1) := by
        field_simp
        <;> nlinarith
      linarith only [ih, he]

theorem dense_interval (m : ℕ) (wt count Y : ℕ → ℝ)
    {n L b d : ℝ} (hn : 0 < n) (hL : 0 < L) (hb : 0 < b)
    (hd : 0 ≤ d) (hd' : 16 * d ≤ b)
    (hy : ∀ j ∈ range m, 0 < Y j)
    (hwt : ∀ j ∈ range m, wt j ≤ (4 * n * L / Y j) * count j)
    (htot : b * n ≤ ∑ j ∈ range m, wt j) :
    ∃ j ∈ range m, d * Y j / (L * ((j : ℝ) + 1) ^ 2) ≤ count j := by
  by_contra hs
  push_neg at hs
  have he : (∑ j ∈ range m, wt j) ≤
      4 * n * d * ∑ j ∈ range m, 1 / ((j : ℝ) + 1) ^ 2 := by
    rw [mul_sum]
    apply sum_le_sum
    intro j hj
    have hp := hy j hj
    refine (hwt j hj).trans ((mul_le_mul_of_nonneg_left (hs j hj).le
      (by positivity : 0 ≤ 4 * n * L / Y j)).trans ?_)
    apply le_of_eq
    field_simp <;> ring
  have hu : ∑ j ∈ range m, 1 / ((j : ℝ) + 1) ^ 2 ≤ 2 :=
    (reciprocal_budget m).trans (sub_le_self _ (by positivity))
  linarith only [htot, he, mul_le_mul_of_nonneg_left hu (by positivity : 0 ≤ 4 * n * d),
    mul_le_mul_of_nonneg_right hd' hn.le, mul_pos hb hn]

end Brocard.Draft.CrossResidue
