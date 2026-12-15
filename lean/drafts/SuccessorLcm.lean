import drafts.FactorialSuccessorSharp

/-!
Claim W1.11, product statement. Among all blocks of nine consecutive
factorial successors, just the block beginning at 14 has product not
dividing the square of the least common multiple. There a single extra
factor of 23 suffices.

Uncompiled draft. The general valuation estimate is also useful for
larger windows. The exceptional block is a fixed calculation.
-/

set_option autoImplicit false

namespace Brocard.Draft.ShortBlocks

open Finset

/-- Count indices, allowing arbitrary positive prime valuations at those indices. -/
theorem prod_dvd_lcm_pow {ι : Type*} (s : Finset ι) (f : ι → ℕ) {k : ℕ}
    (hf : ∀ i ∈ s, f i ≠ 0)
    (hk : ∀ p : ℕ, p.Prime → (s.filter fun i => p ∣ f i).card ≤ k) :
    s.prod f ∣ s.lcm f ^ k := by
  have hl := lcm_ne_zero_iff.mpr hf
  rw [← Nat.factorization_le_iff_dvd (prod_ne_zero_iff.mpr hf) (pow_ne_zero _ hl)]
  intro p
  by_cases hp : p.Prime
  · rw [Nat.factorization_prod_apply hf, Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]
    let t := s.filter fun i => p ∣ f i
    have hs : t ⊆ s := filter_subset _ _
    calc
      _ = ∑ i ∈ t, (f i).factorization p := by
        symm
        apply sum_subset hs
        intro i hi hnot
        exact Nat.factorization_eq_zero_of_not_dvd fun h => hnot (mem_filter.mpr ⟨hi, h⟩)
      _ ≤ ∑ _i ∈ t, (s.lcm f).factorization p := by
        apply sum_le_sum
        intro i hi
        exact (Nat.factorization_le_iff_dvd (hf i (hs hi)) hl).mpr (dvd_lcm (hs hi)) p
      _ = t.card * (s.lcm f).factorization p := by rw [sum_const, smul_eq_mul]
      _ ≤ _ := Nat.mul_le_mul_right _ (hk p hp)
  · rw [Nat.factorization_eq_zero_of_non_prime _ hp]
    exact Nat.zero_le _

def successor (i : ℕ) := i.factorial + 1

theorem nine_hits {a p : ℕ} (ha : a ≠ 14 ∨ p ≠ 23) (hp : p.Prime) :
    ((Ico a (a + 9)).filter fun i => p ∣ successor i).card ≤ 2 := by
  let t := (Ico a (a + 9)).filter fun i => p ∣ successor i
  have hno {x y z : ℕ} (hx : x ∈ t) (hy : y ∈ t) (hz : z ∈ t)
      (hxy : x < y) (hyz : y < z) : False := by
    obtain ⟨hx', hdx⟩ := mem_filter.mp hx
    obtain ⟨hz', hdz⟩ := mem_filter.mp hz
    rw [mem_Ico] at hx' hz'
    obtain ⟨hp23, hx14, _, hz22⟩ := (unique_triple hp hxy hyz (by omega)).mp
      ⟨hdx, (mem_filter.mp hy).2, hdz⟩
    omega
  by_contra! h
  obtain ⟨x, hx, y, hy, z, hz, hxy, hxz, hyz⟩ := two_lt_card.mp h
  rcases lt_or_gt_of_ne hxy with h₁ | h₁
  · rcases lt_or_gt_of_ne hyz with h₂ | h₂
    · exact hno hx hy hz h₁ h₂
    rcases lt_or_gt_of_ne hxz with h₃ | h₃
    · exact hno hx hz hy h₃ h₂
    · exact hno hz hx hy h₃ h₁
  · rcases lt_or_gt_of_ne hxz with h₂ | h₂
    · exact hno hy hx hz h₁ h₂
    rcases lt_or_gt_of_ne hyz with h₃ | h₃
    · exact hno hy hz hx h₃ h₂
    · exact hno hz hy hx h₃ h₁

/-- The nonexceptional assertion is uniform in the starting index. -/
theorem nine_product {a : ℕ} (ha : a ≠ 14) :
    (Ico a (a + 9)).prod successor ∣ (Ico a (a + 9)).lcm successor ^ 2 := by
  apply prod_dvd_lcm_pow
  · exact fun i _ => Nat.succ_ne_zero _
  · exact fun p hp => nine_hits (Or.inl ha) hp

/-- Failure of divisibility and the exact missing factor. -/
theorem exceptional_product :
    (Ico 14 23).prod successor ∣ 23 * (Ico 14 23).lcm successor ^ 2 ∧
    ¬(Ico 14 23).prod successor ∣ (Ico 14 23).lcm successor ^ 2 := by
  decide +kernel

end Brocard.Draft.ShortBlocks
