import Brocard.Geometry.ExplicitAbcClassification
import Brocard.Geometry.PrimorialBlock
import Brocard.Geometry.SharpPrimorialWindow

/-!
Claim E1.16. The exact primorial in the consecutive-factor bound
admits a larger specified abc constant than the exponential majorant.
-/

namespace Brocard

theorem conjecture_of_abc_unit_window {K : ℕ} (hK : AbcUnitBound K)
    (hwin : ∀ j : ℕ, 100001 ≤ j → j < 100001 + 30 →
      4 * K ^ 2 * primorial j ^ 3 < j.factorial) : Conjecture := by
  apply conjecture_of_no_solution_above_sieve
  intro n m hn hs
  have hlow := primorial_tail_of_window (by decide : 30 ≤ 100001) hwin n hn
  exact Nat.lt_asymm hlow (factorial_lt_of_abc_unit_primorial hK (by omega) hs)

theorem conjecture_of_abc_unit_163347 (hK : AbcUnitBound (10 ^ 163347)) :
    Conjecture :=
  conjecture_of_abc_unit_window hK (fun _ hlo hhi => sharp_primorial_window hlo (Nat.le_of_lt_succ hhi))

theorem conjecture_of_abc_half_163347 {C : ℝ} (hC : AbcHalfBound C)
    (hle : C ≤ ((10 ^ 163347 : ℕ) : ℝ)) : Conjecture :=
  conjecture_of_abc_unit_163347 (abcUnitBound_of_abcHalfBound hC hle)

private theorem unit_witness_of_tail {n m K : ℕ} (hn : 2 ≤ n) (hs : IsSolution n m)
    (ht : 4 * K ^ 2 * primorial n ^ 3 < n.factorial) :
    ∃ a : ℕ, m = 2 * a + 1 ∧
      K ^ 2 * UniqueFactorizationMonoid.radical (a * (a + 1)) ^ 3 < (a + 1) ^ 2 := by
  obtain ⟨a, hf, hm⟩ := (solution_iff_consecutive hn).mp hs
  refine ⟨a, hm, ?_⟩
  have hd : a * (a + 1) ∣ n.factorial := ⟨4, by rw [hf, mul_comm]⟩
  have hr : UniqueFactorizationMonoid.radical (a * (a + 1)) ≤ primorial n := by
    rw [← radical_factorial_eq_primorial]
    exact Nat.le_of_dvd (Nat.radical_pos _)
      (UniqueFactorizationMonoid.radical_dvd_radical hd (Nat.factorial_ne_zero n))
  rw [hf, mul_assoc 4] at ht
  calc
    _ ≤ K ^ 2 * primorial n ^ 3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr 3)
    _ < a * (a + 1) := Nat.lt_of_mul_lt_mul_left ht
    _ < (a + 1) ^ 2 := by nlinarith

/-- A hypothetical further solution itself supplies the exceptional consecutive
triple; this conclusion takes no abc hypothesis. -/
theorem exceptional_unit_triple_of_solution {n m : ℕ} (hn : 100001 ≤ n)
    (hs : IsSolution n m) : ∃ a : ℕ, m = 2 * a + 1 ∧
      (10 ^ 163347 : ℕ) ^ 2 * UniqueFactorizationMonoid.radical (a * (a + 1)) ^ 3 <
        (a + 1) ^ 2 := by
  apply unit_witness_of_tail (by omega : 2 ≤ n) hs
  exact primorial_tail_of_window (by decide : 30 ≤ 100001)
    (fun _ hlo hhi => sharp_primorial_window hlo (Nat.le_of_lt_succ hhi)) n hn

end Brocard
