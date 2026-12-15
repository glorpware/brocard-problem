import Mathlib

/-!
Claim E3.77, finite step. For signs indexed by a binary row space, a
quadratic large sieve bound forces a lower bound on the size of the space.

Uncompiled draft. The large sieve inequality is an explicit hypothesis.
In the prime application B is the analytic bound from Heath-Brown's
Theorem 1 and V is the binary row span, including all sums of prime rows.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset

/-- Test the sieve with every sign row and keep the diagonal terms. -/
theorem rank_of_sieve {α β V : Type*} [Fintype V] [AddCommGroup V]
    [Module (ZMod 2) V] [Module.Finite (ZMod 2) V]
    (M : Finset α) (T : Finset β) (hT : T.Nonempty)
    (row : α → V) (sign : V → β → ℝ)
    (hs : ∀ b t, sign b t * sign b t = 1) {B : ℝ}
    (hsieve : ∀ c : β → ℝ,
      ∑ d ∈ M, (∑ t ∈ T, c t * sign (row d) t) ^ 2 ≤ B * ∑ t ∈ T, (c t) ^ 2) :
    (M.card : ℝ) * T.card ≤ 2 ^ Module.finrank (ZMod 2) V * B := by
  classical
  let S (d : α) (b : V) := (∑ t ∈ T, sign b t * sign (row d) t) ^ 2
  have hdiag (d : α) : (T.card : ℝ) ^ 2 ≤ ∑ b : V, S d b := by
    have h := single_le_sum (f := S d) (fun b _ => sq_nonneg _)
      (mem_univ (row d))
    simpa [S, hs] using h
  have hrow (b : V) : ∑ d ∈ M, S d b ≤ B * T.card := by
    simpa [S, pow_two, hs] using hsieve (sign b)
  have hc : Fintype.card V = 2 ^ Module.finrank (ZMod 2) V := by
    rw [Module.card_eq_pow_finrank (K := ZMod 2), ZMod.card]
  have hpos : (0 : ℝ) < T.card := by exact_mod_cast card_pos.mpr hT
  apply le_of_mul_le_mul_right _ hpos
  calc
    (M.card : ℝ) * T.card * T.card = ∑ _d ∈ M, (T.card : ℝ) ^ 2 := by
      rw [sum_const, nsmul_eq_mul, pow_two, mul_assoc]
    _ ≤ ∑ d ∈ M, ∑ b : V, S d b := sum_le_sum fun d _ => hdiag d
    _ = ∑ b : V, ∑ d ∈ M, S d b := sum_comm
    _ ≤ ∑ _b : V, B * T.card := sum_le_sum fun b _ => hrow b
    _ = 2 ^ Module.finrank (ZMod 2) V * B * T.card := by
      rw [sum_const, card_univ, hc, nsmul_eq_mul, Nat.cast_pow, mul_assoc]
      norm_num

end Brocard.Draft.CrossResidue
