import Mathlib

/-!
Claim E3.142. If the sums of floor(4096 cᵢ) from the first
term through each prefix of length at most H are at least
4096, then the exponentially weighted prefix is at least one
after removing the initial power of q.

Uncompiled draft. The index i starts at zero with cᵢ
equal to a_(i+1)/(i+1). The finite test is an input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem prefix_floor (c : ℕ → ℝ) (n : ℕ)
    (h : 4096 ≤ ∑ i ∈ range n, ⌊4096 * c i⌋) :
    1 ≤ ∑ i ∈ range n, c i := by
  have ht : (4096 : ℝ) ≤ ∑ i ∈ range n, (⌊4096 * c i⌋ : ℝ) := by
    exact_mod_cast h
  have hle := ht.trans (sum_le_sum fun i _ => Int.floor_le (4096 * c i))
  rw [← mul_sum] at hle
  linarith only [hle]

theorem weighted_prefix (c : ℕ → ℝ) {q : ℝ} (hq : 0 ≤ q) (hlt : q ≤ 1)
    {H : ℕ} (hH : 0 < H)
    (h : ∀ n, 0 < n → n ≤ H → 4096 ≤ ∑ i ∈ range n, ⌊4096 * c i⌋) :
    1 ≤ ∑ i ∈ range H, c i * q^i := by
  have hs (n : ℕ) (hn : 0 < n) (hn' : n ≤ H) :
      0 ≤ (∑ i ∈ range n, c i) - 1 :=
    sub_nonneg.mpr (prefix_floor c n (h n hn hn'))
  have aux (n : ℕ) (hn : n ≤ H) :
      1 + ((∑ i ∈ range n, c i) - 1) * q^n ≤ ∑ i ∈ range n, c i * q^i := by
    induction n with
    | zero => simp
    | succ n ih =>
      have hr := hs (n+1) (by omega) hn
      have hp : q^(n+1) ≤ q^n := by
        rw [pow_succ]
        exact mul_le_of_le_one_right (pow_nonneg hq n) hlt
      have ht := mul_le_mul_of_nonneg_left hp hr
      have hi := ih (by omega)
      rw [sum_range_succ] at ht
      rw [sum_range_succ, sum_range_succ]
      linarith only [hi, ht]
  have hc := mul_nonneg (hs H hH le_rfl) (pow_nonneg hq H)
  exact (le_add_of_nonneg_right hc).trans (aux H le_rfl)

end Brocard.Draft.Frey
