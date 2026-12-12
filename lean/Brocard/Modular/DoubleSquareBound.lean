import Brocard.Modular.FirstModulusLadder

/-!
Claim B5.26. Suppose F > 0, m² = F+1, m+1 = 2t² and t+1 = 2z². Then 2W′ divides t−1
and F ≥ 16W′(W′+1)(2W′+1)², where W′ is the modulus of B5.25. Equality holds exactly
when t = 2W′+1.
-/

namespace Brocard.Descent

/-- A square upper factor supplies an integral preceding step, including at the boundary. -/
lemma square_upper_step {F m t : ℕ} (hm : F + 1 = m ^ 2) (ht : m + 1 = 2 * t ^ 2) :
    ∃ a : ℕ, F = ladderStep a ∧ m = 2 * a + 1 ∧ a + 1 = t ^ 2 := by
  let a := t ^ 2 - 1
  have he : m = 2 * a + 1 := by unfold a; omega
  refine ⟨a, ?_, he, by unfold a; omega⟩
  exact Nat.add_right_cancel (hm.trans (by rw [he, ladderStep_add_one]))

/-- When m² = F+1 and (m+1)/2 is a square, the lower factor (m−1)/2 is a multiple
of W′. Thus a positive F must be at least 4W′(W′+1). -/
lemma square_upper_bound {F m t : ℕ} (hF : 0 < F) (hm : F + 1 = m ^ 2)
    (ht : m + 1 = 2 * t ^ 2) :
    firstModulus F ∣ (m - 1) / 2 ∧ 4 * firstModulus F * (firstModulus F + 1) ≤ F := by
  obtain ⟨a, he, ha, hs⟩ := square_upper_step hm ht
  have h := firstModulus_dvd_and_bound (a := a) (j := 1) hF he
    ((isSquare_iff_exists_sq _).mpr ⟨t, hs⟩)
  rw [show (m - 1) / 2 = a by omega]
  exact ⟨h.1, h.2.1⟩

/-- Suppose F > 0, m² = F+1, m+1 = 2t² and t+1 = 2z². Then 2W′ divides t−1
and F ≥ 16W′(W′+1)(2W′+1)², where W′ is the modulus of B5.25. Equality holds exactly
when t = 2W′+1. -/
theorem double_square_bound {F m t z : ℕ} (hF : 0 < F) (hm : F + 1 = m ^ 2)
    (ht : m + 1 = 2 * t ^ 2) (hz : t + 1 = 2 * z ^ 2) :
    let W := firstModulus F
    2 * W ∣ t - 1 ∧ 16 * W * (W + 1) * (2 * W + 1) ^ 2 ≤ F ∧
      (16 * W * (W + 1) * (2 * W + 1) ^ 2 = F ↔ t = 2 * W + 1) := by
  obtain ⟨b, hb, _, hbt⟩ := square_upper_step hm ht
  obtain ⟨a, ha, hat, haz⟩ := square_upper_step hbt hz
  have he : F = ladderStep^[2] a := by rw [hb, ha]; rfl
  obtain ⟨hd, hle, heq⟩ := firstModulus_dvd_and_bound hF he
    ((isSquare_iff_exists_sq _).mpr ⟨z, haz⟩)
  have hpoly (x : ℕ) :
      16 * x * (x + 1) * (2 * x + 1) ^ 2 = ladderStep^[2] x := by
    change _ = ladderStep (ladderStep x)
    unfold ladderStep
    ring
  dsimp only
  rw [hpoly, heq, show t - 1 = 2 * a by omega]
  exact ⟨mul_dvd_mul_left 2 hd, hle, by omega⟩

/-- The nonfactorial value 97²−1 attains the bound. The selected prime 3 already
accounts for the entire modulus because the deepest lower factor is 3. -/
lemma double_square_boundary :
    let F := 9408
    let W := firstModulus F
    F + 1 = 97 ^ 2 ∧ 97 + 1 = 2 * 7 ^ 2 ∧ 7 + 1 = 2 * 2 ^ 2 ∧
      W = 3 ∧ 16 * W * (W + 1) * (2 * W + 1) ^ 2 = F := by
  have hp : Nat.Prime 3 := by decide
  have hF : (9408 : ℕ) ≠ 0 := by decide
  have hd : 3 ∣ (9408 : ℕ) := by decide
  have hr : firstRow 9408 3 :=
    (firstRow_iff_of_squarefree hp hF (show 9408 = 3 * 56 ^ 2 by decide)
      hp.squarefree).mpr (Or.inl dvd_rfl)
  have hmem : 3 ∈ firstPrimes 9408 := Finset.mem_filter.mpr
    ⟨Nat.mem_primeFactors.mpr ⟨hp, hd, hF⟩, by decide, hr⟩
  have hdiv : 3 ∣ firstModulus 9408 := (Nat.dvd_ordProj_of_dvd hF hp hd).trans
    (Finset.dvd_prod_of_mem (fun p => ordProj[p] 9408) hmem)
  have hrev : firstModulus 9408 ∣ 3 :=
    (firstModulus_dvd_and_bound (a := 3) (j := 2) (by decide : 0 < 9408)
      (by rfl) ⟨2, by decide⟩).1
  dsimp only
  rw [Nat.dvd_antisymm hrev hdiv]
  decide

end Brocard.Descent
