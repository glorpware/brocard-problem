import Brocard.Analytic.PolynomialFactorialCount

/-!
Claim C7.2. Local and global counts for integral polynomial equations.
The local bound below also holds at the larger width c N / log N,
after shrinking the fixed constant. The global count has real endpoints.
-/

namespace Brocard.PolynomialCount

open Polynomial Finset Filter Asymptotics Brocard.Analytic

/-- The witness can vary from one index to the next. No dependence of
either positive constant on the window is allowed. -/
def LogWindow (Q : ℕ → Prop) : Prop :=
  ∃ c B : ℝ, 0 < c ∧ 0 < B ∧ ∀ N : ℕ, 64 ≤ N →
    ∀ S : Finset ℕ,
      (∀ i ∈ S, N ≤ i ∧ (i : ℝ) ≤ N + c * N / Real.log N ∧ Q i) →
        (S.card : ℝ) ≤ B * Real.log N

theorem log_window {Q : ℕ → Prop} {K C : ℕ}
    (hK : 0 < K) (hC : 0 < C) (hw : WindowCount Q K C) : LogWindow Q := by
  let c := (2 * (K : ℝ))⁻¹
  have hc : 0 < c := by unfold c; positivity
  refine ⟨c,C,hc,by positivity,?_⟩
  intro N hN S hS
  have hn : (2 : ℝ) ≤ N := by exact_mod_cast (by omega : 2 ≤ N)
  have hn0 : 0 < (N : ℝ) := by linarith
  have hl : 0 < Real.log N := Real.log_pos (by linarith)
  have hlog : Real.log (2 * N) ≤ 2 * Real.log N := by
    rw [Real.log_mul (by norm_num) (by positivity)]
    linarith [Real.log_le_log (by norm_num) hn]
  have hlog' : 0 < Real.log (2 * N) := Real.log_pos (by linarith)
  let H := ⌊c * N / Real.log N⌋₊
  have hh : (H : ℝ) ≤ N / (K * Real.log (2 * N)) := by
    apply (Nat.floor_le (by positivity : 0 ≤ c * N / Real.log N)).trans
    calc
      _ = N / (K * (2 * Real.log (N : ℝ))) := by
        unfold c
        field_simp
      _ ≤ _ := by gcongr
  apply hw N H hN hh
  intro i hi
  obtain ⟨hlo,hhi,hq⟩ := hS i hi
  have hg : i - N ≤ H := by
    apply Nat.le_floor
    rw [Nat.cast_sub hlo]
    linarith
  exact ⟨hlo,by omega,hq⟩

theorem integral_polynomial_windows (P : ℤ[X]) {s : ℤ} (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    (∃ K C : ℕ, 0 < K ∧ 0 < C ∧ WindowCount (Hit P s) K C) ∧
    LogWindow (Hit P s) ∧
    indexCount (Hit P s) =O[atTop] (fun X : ℝ => (1 + Real.log X)^3) := by
  have h := polynomial_local_count P hd hs
  refine ⟨h,?_,integral_polynomial_count P hd hs⟩
  obtain ⟨_,_,hK,hC,hw⟩ := h
  exact log_window hK hC hw

end Brocard.PolynomialCount
