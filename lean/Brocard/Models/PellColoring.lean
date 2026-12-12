import Mathlib.Algebra.CharP.Two
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.ZMod.Basic

/-!
Claim R4.29. Let p be odd with 2p ≤ d < 3p and give indices 0 through d−1
colors tᵢ modulo two. Suppose adjacent colors agree at odd starting indices
and |S| tᵢ + ∑_{j ∈ S} tⱼ has one value across all residue classes S modulo p
and all i in S. Then all colors agree, provided that when d = 2p we also
have t₀ = t_q for some p < q < d.
-/

namespace Brocard.FactorialPell

open Finset

/-- Every residue class contains the first two representatives and possibly a third. -/
private theorem residue_shape {d p r : ℕ} (hlo : 2 * p ≤ d) (hhi : d < 3 * p) (hr : r < p) :
    (range d).filter (fun j => j % p = r) =
      if r + p + p < d then {r, r + p, r + p + p} else {r, r + p} := by
  ext i
  rw [mem_filter, mem_range]
  have shape : i < d ∧ i % p = r ↔ i = r ∨ i = r + p ∨ i = r + p + p ∧ i < d := by
    constructor
    · rintro ⟨hi, hmod⟩
      have hdiv : i / p < 3 := (Nat.div_lt_iff_lt_mul (by omega)).2 (hi.trans hhi)
      have heq := Nat.mod_add_div i p
      generalize i / p = k at heq hdiv
      rcases (by omega : k = 0 ∨ k = 1 ∨ k = 2) with h | h | h <;> rw [h] at heq <;> omega
    · rintro (rfl | rfl | ⟨rfl, _⟩) <;>
        exact ⟨by omega, by simp only [Nat.add_mod_right, Nat.mod_eq_of_lt hr]⟩
  rw [shape]
  split <;> simp only [mem_insert, mem_singleton] <;> omega

/-- Stepping by p adds the common value c. A triple forces c to vanish. -/
private theorem residue_shift {d p r : ℕ} {t : ℕ → ZMod 2} {c : ZMod 2}
    (hlo : 2 * p ≤ d) (hhi : d < 3 * p) (hr : r < p)
    (h : let S := (range d).filter (fun j => j % p = r)
         ∀ i ∈ S, S.card • t i + ∑ j ∈ S, t j = c) :
    t (r + p) = c + t r ∧ (r + p + p < d → c = 0 ∧ t (r + p + p) = t r) := by
  dsimp only at h
  rw [residue_shape hlo hhi hr] at h
  split at h
  · have hnot : r ∉ ({r + p, r + p + p} : Finset ℕ) := by
      simp only [mem_insert, mem_singleton]
      omega
    have hne : r + p ≠ r + p + p := by omega
    have hcard : ({r, r + p, r + p + p} : Finset ℕ).card = 3 := by
      rw [card_insert_of_notMem hnot, card_pair hne]
    -- In a triple 3 • t i = t i, so comparing two equations cancels the class sum.
    simp only [hcard, three_nsmul, CharTwo.add_self_eq_zero, add_zero] at h
    have h₀ := h r (by simp)
    have h₁ := add_right_cancel ((h (r + p) (by simp)).trans h₀.symm)
    have h₂ := add_right_cancel ((h (r + p + p) (by simp)).trans h₀.symm)
    have hc : c = 0 := by
      rw [← h₀, sum_insert hnot, sum_pair hne, h₁, h₂,
        CharTwo.add_self_eq_zero, add_zero, CharTwo.add_self_eq_zero]
    exact ⟨by rw [hc, zero_add, h₁], fun _ => ⟨hc, h₂⟩⟩
  · rename_i hshort
    have hne : r ≠ r + p := by omega
    have h₀ := h r (by simp)
    rw [card_pair hne, CharTwo.two_nsmul, zero_add, sum_pair hne] at h₀
    exact ⟨CharTwo.eq_add_iff_add_eq.mpr ((add_comm _ _).trans h₀), fun hlt => (hshort hlt).elim⟩

/-- Let p be odd with 2p ≤ d < 3p and give indices 0 through d−1 colors tᵢ modulo two.
Suppose adjacent colors agree at odd starting indices and |S| tᵢ + ∑_{j ∈ S} tⱼ
has one value across all residue classes S modulo p and all i in S. Then all
colors agree, provided that when d = 2p we also have t₀ = t_q for some p < q < d. -/
theorem coloring_constant {d p : ℕ} (t : ℕ → ZMod 2) (c : ZMod 2)
    (hp : Odd p) (hlo : 2 * p ≤ d) (hhi : d < 3 * p)
    (hreal : ∀ i : ℕ, Odd i → i + 1 < d → t i = t (i + 1))
    (hmod : ∀ r < p, let S := (range d).filter (fun j => j % p = r)
                     ∀ i ∈ S, S.card • t i + ∑ j ∈ S, t j = c)
    (hjoin : d = 2 * p → ∃ q, p < q ∧ q < d ∧ t 0 = t q) :
    ∀ i < d, t i = t 0 := by
  have shift := fun r hr => residue_shift hlo hhi hr (hmod r hr)
  have first : ∀ i < p, t i = t 0 := by
    intro i hi
    induction i with
    | zero => rfl
    | succ i ih =>
      have hi' : i < p := by omega
      refine Eq.trans ?_ (ih hi')
      rcases (Nat.even_or_odd i).symm with hodd | heven
      · exact (hreal i hodd (by omega)).symm
      -- At even i, apply the real sign test one block later and cancel c.
      have step := hreal (i + p) (heven.add_odd hp) (by omega)
      rw [show i + p + 1 = i + 1 + p by omega, (shift i hi').1, (shift (i + 1) hi).1] at step
      exact (add_left_cancel step).symm
  have hc : c = 0 := by
    -- Exactly at length 2p there is no triple, so use the link between the two blocks.
    rcases hlo.eq_or_lt with heq | hlt
    · obtain ⟨q, hq, hqd, hsame⟩ := hjoin heq.symm
      have hstep := (shift (q - p) (by omega)).1
      rw [Nat.sub_add_cancel hq.le, first (q - p) (by omega), ← hsame] at hstep
      exact add_right_cancel (hstep.symm.trans (zero_add _).symm)
    · exact ((shift 0 (by omega)).2 (by omega)).1
  intro i hi
  by_cases h : i < p
  · exact first i h
  by_cases h₂ : i < 2 * p
  · have hstep := (shift (i - p) (by omega)).1
    rwa [Nat.sub_add_cancel (by omega), hc, zero_add, first (i - p) (by omega)] at hstep
  · have hr : i - p - p < p := by omega
    have hstep := ((shift _ hr).2 (by omega)).2
    rwa [show i - p - p + p + p = i by omega, first _ hr] at hstep

end Brocard.FactorialPell
