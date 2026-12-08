import Mathlib.Algebra.Order.Floor.Div
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Finset.Sort
import Mathlib.Tactic.ByContra

/-! Claim C5.5. A finite packing bound from two even backward offsets. -/

namespace Brocard.Analytic

open Finset

private theorem ordered_three {F : Finset ℕ} (hF : 2 < F.card) :
    ∃ a ∈ F, ∃ b ∈ F, ∃ c ∈ F, a < b ∧ b < c := by
  let i : Fin F.card := ⟨0, by omega⟩
  let j : Fin F.card := ⟨1, by omega⟩
  let k : Fin F.card := ⟨2, hF⟩
  exact ⟨_, F.orderEmbOfFin_mem rfl i, _, F.orderEmbOfFin_mem rfl j,
    _, F.orderEmbOfFin_mem rfl k, (F.orderEmbOfFin rfl).strictMono (show i < j from Nat.zero_lt_one),
    (F.orderEmbOfFin rfl).strictMono (show j < k from Nat.lt_succ_self 1)⟩

private theorem short_gap {u h a c : ℕ} (hh : 0 < h) (ha : u ≤ a) (hc : u ≤ c)
    (heq : (a - u) / h = (c - u) / h) : c - a < h := by
  have ea := Nat.mod_add_div (a - u) h
  have ec := Nat.mod_add_div (c - u) h
  rw [heq] at ea
  have hr := Nat.mod_lt (c - u) hh
  omega

/-- If every ordered pair of positive even offsets below the block width
occurs at most `T` times, then each block contributes at most four further
endpoints, the first two of each parity. -/
theorem short_interval_packing (S : Finset ℕ) {u H h T : ℕ} (hh : 0 < h)
    (hS : ∀ n ∈ S, u ≤ n ∧ n < u + H)
    (hpair : ∀ a b : ℕ, 0 < a → a < b → b < h → a % 2 = 0 → b % 2 = 0 →
      (S.filter fun n => b ≤ n ∧ n - a ∈ S ∧ n - b ∈ S).card ≤ T) :
    S.card ≤ 4 * (H ⌈/⌉ h) + h ^ 2 * T := by
  classical
  let offsets := (range h ×ˢ range h).filter fun k : ℕ × ℕ =>
    0 < k.1 ∧ k.1 < k.2 ∧ k.1 % 2 = 0 ∧ k.2 % 2 = 0
  let ends := fun k : ℕ × ℕ =>
    S.filter fun n => k.2 ≤ n ∧ n - k.1 ∈ S ∧ n - k.2 ∈ S
  let good := offsets.biUnion ends
  have hoff : offsets.card ≤ h ^ 2 := by
    simpa [pow_two] using card_le_card (filter_subset _ (range h ×ˢ range h))
  have hgood : good.card ≤ h ^ 2 * T := by
    refine (card_biUnion_le_card_mul offsets ends T ?_).trans (Nat.mul_le_mul_right T hoff)
    intro k hk
    rcases mem_filter.mp hk with ⟨hr, ha, hab, hea, heb⟩
    exact hpair k.1 k.2 ha hab (mem_range.mp (mem_product.mp hr).2) hea heb
  have hgS : good ⊆ S := by
    intro n hn
    obtain ⟨k, _, hend⟩ := mem_biUnion.mp hn
    exact (mem_filter.mp hend).1
  let bad := S \ good
  let color := fun n : ℕ => ((n - u) / h, n % 2)
  let colors := range (H ⌈/⌉ h) ×ˢ range 2
  have hcolors : ∀ n ∈ bad, color n ∈ colors := by
    intro n hn
    obtain ⟨hlo, hhi⟩ := hS n (mem_sdiff.mp hn).1
    have hcover : H ≤ h * (H ⌈/⌉ h) := (ceilDiv_le_iff_le_mul hh).mp le_rfl
    apply mem_product.mpr
    refine ⟨mem_range.mpr ((Nat.div_lt_iff_lt_mul hh).mpr ?_), mem_range.mpr (Nat.mod_lt _ (by decide))⟩
    rw [Nat.mul_comm]
    omega
  have hbad : bad.card ≤ 4 * (H ⌈/⌉ h) := by
    by_contra! hmany
    have hcap : colors.card * 2 < bad.card := by
      simp only [colors, card_product, card_range]
      omega
    obtain ⟨color₀, _, hfiber⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to hcolors hcap
    obtain ⟨a, ha, b, hb, c, hc, hab, hbc⟩ := ordered_three hfiber
    obtain ⟨ha₁, ha₂⟩ := mem_filter.mp ha
    obtain ⟨hb₁, hb₂⟩ := mem_filter.mp hb
    obtain ⟨hc₁, hc₂⟩ := mem_filter.mp hc
    have haS := (mem_sdiff.mp ha₁).1
    have hbS := (mem_sdiff.mp hb₁).1
    have hcS := (mem_sdiff.mp hc₁).1
    have hca := Prod.mk.inj (ha₂.trans hc₂.symm)
    have hcb := Prod.mk.inj (hb₂.trans hc₂.symm)
    have hgap := short_gap hh (hS a haS).1 (hS c hcS).1 hca.1
    have hpar₁ : a % 2 = c % 2 := hca.2
    have hpar₂ : b % 2 = c % 2 := hcb.2
    apply (mem_sdiff.mp hc₁).2
    apply mem_biUnion.mpr
    refine ⟨(c - b, c - a), ?_, ?_⟩
    · apply mem_filter.mpr
      exact ⟨mem_product.mpr ⟨mem_range.mpr (by omega), mem_range.mpr hgap⟩,
        by dsimp; omega⟩
    · apply mem_filter.mpr
      dsimp
      exact ⟨hcS, by omega, (by simpa only [Nat.sub_sub_self (by omega : b ≤ c)] using hbS),
        (by simpa only [Nat.sub_sub_self (by omega : a ≤ c)] using haS)⟩
  have hcount : bad.card + good.card = S.card := card_sdiff_add_card_eq_card hgS
  omega

end Brocard.Analytic
