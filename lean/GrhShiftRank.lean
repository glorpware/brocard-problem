import Mathlib

/-! R1.35. Given the analytic size bounds for a squarefree part and the minimum
size of a relation component, these lemmas certify the integer rounding and
the number of disjoint components that fit among the nonsquare probes. -/

namespace Brocard.ShiftRank

/-- A squarefree part above the analytic threshold needs this many shared primes
if each shared prime has logarithm less than twice the logarithm of the index. -/
theorem degree_of_log_bounds {n D d : ℕ} (hn : 1 < (n : ℝ))
    (hlower : Real.sqrt (((n : ℝ) + 1) / 2) < Real.log D)
    (hupper : Real.log D ≤ d * (2 * Real.log n)) :
    ⌊Real.sqrt (((n : ℝ) + 1) / 2) / (2 * Real.log n)⌋₊ + 1 ≤ d := by
  have hpos : 0 < 2 * Real.log n := mul_pos (by norm_num) (Real.log_pos hn)
  apply Nat.succ_le_of_lt
  apply (Nat.floor_lt (div_nonneg (Real.sqrt_nonneg _) hpos.le)).2
  exact (div_lt_iff₀ hpos).2 (hlower.trans_le hupper)

/-- If each disjoint component occupies at least h+1 nonsquare probes, at most
the total number of probes divided by h+1 components can carry relations. -/
theorem component_count {α β : Type*} [DecidableEq β] (components : Finset α)
    (vertices : α → Finset β) (probes : Finset β) (h : ℕ)
    (hdisjoint : (components : Set α).PairwiseDisjoint vertices)
    (hsize : ∀ i ∈ components, h + 1 ≤ (vertices i).card)
    (hcover : components.biUnion vertices ⊆ probes) :
    components.card ≤ probes.card / (h + 1) := by
  apply (Nat.le_div_iff_mul_le (Nat.succ_pos h)).2
  calc
    components.card * (h + 1) = ∑ _i ∈ components, (h + 1) := by simp
    _ ≤ ∑ i ∈ components, (vertices i).card := Finset.sum_le_sum hsize
    _ = (components.biUnion vertices).card := (Finset.card_biUnion hdisjoint).symm
    _ ≤ probes.card := Finset.card_le_card hcover

end Brocard.ShiftRank

#print axioms Brocard.ShiftRank.degree_of_log_bounds
#print axioms Brocard.ShiftRank.component_count
