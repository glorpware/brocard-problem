-- --- Imports --- --

import Brocard.V.AlternatingExclusion

/-!
Claim V5.12. A solution n! + 1 = m² with n ≥ 396 gives a prime 5 ≤ q ≤ 4⌊√n⌋.
Set P = 3^⌊(n − q)/3⌋. Every virtual character of degree m on the alternating group
on n letters with absolute value one at all elements of orders 3 and q has squared
absolute value at least P − 1/(P − 1) at some element of order exactly 3q.
-/

namespace Brocard.Alternating

open Multiplicative

-- --- Orders of the block shifts --- --

----------------------------------------------------------------
/-- Any nonzero tuple of shifts of triples has order three. -/
private theorem order_triples {r : ℕ} {x : Fin r → ZMod 3} (hx : x ≠ 0) :
    addOrderOf x = 3 := by
  letI : Fact (Nat.Prime 3) := ⟨by decide⟩
  refine addOrderOf_eq_prime ?_ hx
  funext i
  change (3 : ℕ) • x i = 0
  simpa only [ZMod.card] using (card_nsmul_eq_zero (x := x i))

----------------------------------------------------------------
/-- Any nonzero shift of the prime block has order q. -/
private theorem order_prime_shift {q : ℕ} (hq : q.Prime) {y : ZMod q} (hy : y ≠ 0) :
    addOrderOf y = q := by
  letI : Fact q.Prime := ⟨hq⟩
  letI : NeZero q := ⟨hq.ne_zero⟩
  refine addOrderOf_eq_prime ?_ hy
  simpa only [ZMod.card] using (card_nsmul_eq_zero (x := y))

----------------------------------------------------------------
/-- Injectivity preserves the least common multiple of the two orders. -/
private theorem order_blocks {H : Type} [Group H] {q r : ℕ}
    {φ : Multiplicative ((Fin r → ZMod 3) × ZMod q) →* H} (hφ : Function.Injective φ)
    (x : Fin r → ZMod 3) (y : ZMod q) :
    orderOf (φ (ofAdd (x, y))) = Nat.lcm (addOrderOf x) (addOrderOf y) := by
  rw [orderOf_injective φ hφ, orderOf_ofAdd_eq_addOrderOf, Prod.addOrderOf_mk]

-- --- An element of exact mixed order --- --

----------------------------------------------------------------
/-- Restriction to r disjoint triples and one disjoint q-cycle is sufficient.
The same prime q works for every pair of representations. -/
theorem exists_large_trace_order_three_mul {n m : ℕ} (hn : 396 ≤ n) (hs : IsSolution n m) :
    ∃ q : ℕ, q.Prime ∧ 5 ≤ q ∧ q ≤ 4 * n.sqrt ∧ q + 3 ≤ n ∧
      ∀ V W : FDRep ℂ (alternatingGroup (Fin n)),
        V.character 1 - W.character 1 = (m : ℂ) →
        (∀ g, orderOf g = 3 ∨ orderOf g = q → ‖V.character g - W.character g‖ = 1) →
        ∃ g, orderOf g = 3 * q ∧
          (3 : ℝ) ^ ((n - q) / 3) - 1 / ((3 : ℝ) ^ ((n - q) / 3) - 1) ≤
            ‖V.character g - W.character g‖ ^ 2 := by
  obtain ⟨q, hq, hq5, hsmall, hqn, hproduct⟩ := exists_large_mixed_trace hn hs
  letI : NeZero q := ⟨hq.ne_zero⟩
  let r := (n - q) / 3
  obtain ⟨φ, hφ⟩ := exists_prime_blocks_embedding (n := n) (r := r) hq hq5
    (by dsimp [r]; omega)
  refine ⟨q, hq, hq5, hsmall, hqn, ?_⟩
  intro V W hm hpure
  let U := FDRep.of (V.ρ.comp φ)
  let T := FDRep.of (W.ρ.comp φ)
  have htrace (z) : virtualTrace U T z =
      V.character (φ (ofAdd z)) - W.character (φ (ofAdd z)) := by rfl
  have hzero : virtualTrace U T 0 = (m : ℂ) := by rw [htrace, ofAdd_zero, map_one, hm]
  have h₃ (x : Fin r → ZMod 3) (hx : x ≠ 0) : ‖virtualTrace U T (x, 0)‖ = 1 := by
    rw [htrace]
    apply hpure
    left
    rw [order_blocks hφ, order_triples hx]
    simp
  have hq' (y : ZMod q) (hy : y ≠ 0) : ‖virtualTrace U T (0, y)‖ = 1 := by
    rw [htrace]
    apply hpure
    right
    rw [order_blocks hφ, order_prime_shift hq hy]
    simp
  obtain ⟨x, y, hx, hy, hlarge⟩ := hproduct (Fin r → ZMod 3) (ZMod q)
    (by simp [r, ZMod.card]) (ZMod.card _) U T hzero h₃ hq'
  refine ⟨φ (ofAdd (x, y)), ?_, ?_⟩
  · have hc : Nat.Coprime 3 q := (by decide : Nat.Prime 3).coprime_iff_not_dvd.mpr
      (fun h => (by omega : 3 ≠ q) ((Nat.prime_dvd_prime_iff_eq (by decide) hq).mp h))
    rw [order_blocks hφ, order_triples hx, order_prime_shift hq hy, hc.lcm_eq_mul]
  · rw [htrace] at hlarge
    exact_mod_cast hlarge

end Brocard.Alternating
