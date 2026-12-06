import Mathlib
import Brocard.Problem.Statement

/-!
Claim A10.3: for n ≥ 383 and 2 ≤ s ≤ 1000, a solution m is never w² + s.
-/

namespace Brocard.RootShift

/-- Every candidate below a Brown root survives each direct residue test. -/
theorem lower_shift_congruence {n m w s q : ℕ} (hq : 0<q) (hn : q ≤ n)
    (h : Brocard.IsSolution n m) (hw : m = w^2+s) :
    ((w%q)^2+s)^2 % q = 1 % q := by
  have hfac : n.factorial ≡ 0 [MOD q] := Nat.modEq_zero_iff_dvd.mpr (Nat.dvd_factorial hq hn)
  have modm : m^2 ≡ 1 [MOD q] := by
    change n.factorial+1=m^2 at h
    rw [← h]
    exact hfac.add_right 1
  rw [hw] at modm
  exact ((((Nat.mod_modEq w q).pow 2).add_right s).pow 2).trans modm

private def rejects (s q : ℕ) : Bool :=
  (List.range q).all fun r => decide (((r^2+s)^2)%q ≠ 1%q)

private def moduli : List ℕ := [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,
  61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,
  167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,
  271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,367,373,379,383]

private theorem moduli_bounds : moduli.all (fun q => decide (0<q ∧ q≤383))=true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 10000000 in
private theorem small_gap_table :
    (List.range 999).all (fun j => moduli.any (rejects (j+2))) = true := by decide +kernel

/-- Fully kernel-verified modest version of the larger independent numeric gap table. -/
theorem no_small_square_below {n m w s : ℕ} (hn : 383 ≤ n)
    (h : Brocard.IsSolution n m) (hs : 2 ≤ s) (hs' : s ≤ 1000) : m ≠ w^2+s := by
  intro hw
  have hh := List.all_eq_true.mp small_gap_table (s-2) (List.mem_range.mpr (by omega))
  have hh' : moduli.any (rejects s)=true := by simpa [Nat.sub_add_cancel hs] using hh
  obtain ⟨q,hq,hrej⟩ := List.any_eq_true.mp hh'
  have bounds := List.all_eq_true.mp moduli_bounds q hq
  simp only [decide_eq_true_eq] at bounds
  have hz := List.all_eq_true.mp hrej (w%q) (List.mem_range.mpr (Nat.mod_lt w bounds.1))
  exact (of_decide_eq_true hz) (lower_shift_congruence bounds.1 (bounds.2.trans hn) h hw)

end Brocard.RootShift
