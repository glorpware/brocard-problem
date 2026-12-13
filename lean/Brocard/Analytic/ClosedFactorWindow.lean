import Brocard.Analytic.UniformBrownWindow

/-!
Claim C5.22. A closed window of integer endpoints starting at N ≥ 64
and of width at most N / (10 log(2N)) has at most 4 log N Brown indices.
The same bound holds with any choice of signed representative per index.
Both choices are included in the exact equivalence with integer factors.
-/

namespace Brocard.Analytic

open Finset

/-- Recover a positive square root from either signed representative. -/
theorem FactorRoot.solution {i : ℕ} {u : ℤ} (h : FactorRoot i u) (hi : 4 ≤ i) :
    IsSolution i (2 * u + 1).natAbs := by
  have he : (i.factorial : ℤ) + 1 = ((2 * u + 1).natAbs : ℤ) ^ 2 := by
    rw [Int.natCast_natAbs, sq_abs, h.factorial hi]
    ring
  unfold IsSolution
  exact_mod_cast he

theorem brown_iff_factor_root {i : ℕ} (hi : 4 ≤ i) :
    (∃ m, IsSolution i m) ↔ ∃ z, FactorRoot i z := by
  constructor
  · rintro ⟨m, hm⟩
    obtain ⟨a, _, _, ha⟩ := factor_roots_of_solution hi hm
    exact ⟨a, (ha a).mpr (Or.inl rfl)⟩
  · rintro ⟨z, hz⟩
    exact ⟨_, hz.solution hi⟩

/-- We count indices, so the two signed representatives do not double a row. -/
noncomputable def brownWindow (N H : ℕ) : Finset ℕ := by
  classical
  exact (Icc N (N + H)).filter (fun i => ∃ m, IsSolution i m)

theorem mem_brownWindow {N H i : ℕ} :
    i ∈ brownWindow N H ↔ N ≤ i ∧ i ≤ N + H ∧ ∃ m, IsSolution i m := by
  classical
  simp [brownWindow, and_assoc]

theorem closed_factor_window {N H : ℕ} (hN : 64 ≤ N)
    (hH : (H : ℝ) ≤ N / (10 * Real.log (2 * N))) :
    ((brownWindow N H).card : ℝ) ≤ 4 * Real.log N ∧
    ∀ S : Finset ℕ, (∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ z, FactorRoot i z) →
      (S.card : ℝ) ≤ 4 * Real.log N := by
  have hc := twice_log_window hN hH (brownWindow N H)
    (fun _ hi => mem_brownWindow.mp hi)
  have he : ((brownWindow N H).card : ℝ) ≤ 4 * Real.log N := by
    linarith [log_four_le_log_index hN]
  refine ⟨he, ?_⟩
  intro S hS
  have hsub : S ⊆ brownWindow N H := by
    intro i hi
    obtain ⟨hl, hu, hz⟩ := hS i hi
    exact mem_brownWindow.mpr ⟨hl, hu, (brown_iff_factor_root (by omega)).mpr hz⟩
  exact le_trans (Nat.cast_le.mpr (card_le_card hsub)) he

end Brocard.Analytic
