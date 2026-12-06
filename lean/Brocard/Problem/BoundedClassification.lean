import Mathlib
import Lean.Elab.Term
import Brocard.Problem.KnownSolutions

/-!
Claim P3: for n ≤ 1000, n! + 1 = m² holds exactly for the pairs (4, 5), (5, 11) and
(7, 71). The kernel checks a square-root certificate for every n.
-/

namespace Brocard

open Lean Elab Term in
elab "brocard_root_certificates%" bound:num : term => do
  let mut factorial := 1
  let mut roots : Array Nat := #[]
  for index in [:bound.getNat + 1] do
    if index > 0 then
      factorial := factorial * index
    roots := roots.push (Nat.sqrt (factorial + 1))
  return toExpr roots.toList

set_option maxRecDepth 100000 in
private def rootCertificates : List ℕ := brocard_root_certificates% 1000

/-- Check one certificate per factorial while carrying the current factorial forward. -/
private def check : List ℕ → ℕ → ℕ → Bool
  | [], _, _ => true
  | r :: rest, n, f =>
    decide (n = 4 ∨ n = 5 ∨ n = 7 ∨ r ^ 2 < f + 1 ∧ f + 1 < (r+1)^2) &&
      check rest (n+1) ((n+1)*f)

private theorem check_sound (roots : List ℕ) (start n m : ℕ)
    (good : check roots start start.factorial = true)
    (lo : start ≤ n) (hi : n < start + roots.length) (h : IsSolution n m) :
    n = 4 ∨ n = 5 ∨ n = 7 := by
  induction roots generalizing start with
  | nil => simp at hi; omega
  | cons r rs ih =>
    simp only [check, Bool.and_eq_true, decide_eq_true_eq] at good
    by_cases here : n = start
    · subst start
      rcases good.1 with h4 | h5 | h7 | ⟨hlo, hhi⟩
      · exact Or.inl h4
      · exact Or.inr (Or.inl h5)
      · exact Or.inr (Or.inr h7)
      · have hr := Nat.eq_sqrt'.mpr ⟨hlo.le, hhi⟩
        unfold IsSolution at h
        rw [h, Nat.sqrt_eq'] at hr
        rw [hr, h] at hlo
        exact (Nat.lt_irrefl _ hlo).elim
    · apply ih (start+1)
      · simpa only [Nat.factorial_succ] using good.2
      · omega
      · simp only [List.length_cons] at hi
        omega

set_option maxRecDepth 100000 in
set_option maxHeartbeats 10000000 in
private theorem interval_check : check rootCertificates 0 1 = true := by decide +kernel

set_option maxRecDepth 100000 in
private theorem certificate_count : rootCertificates.length = 1001 := by decide +kernel

/-- Every solution with factorial index at most 1000 has index 4, 5, or 7. -/
theorem classify_up_to_1000 {n m : ℕ} (hn : n ≤ 1000) (h : IsSolution n m) :
    n = 4 ∨ n = 5 ∨ n = 7 := by
  apply check_sound rootCertificates 0 n m interval_check (Nat.zero_le n) _ h
  rw [certificate_count]
  omega

private theorem solution_root_unique {n a b : ℕ} (ha : IsSolution n a)
    (hb : IsSolution n b) : a = b := by
  have hp : a ^ 2 = b ^ 2 := Eq.trans (Eq.symm ha) hb
  simpa only [Nat.sqrt_eq'] using congrArg Nat.sqrt hp

/-- Exact classification of the ordered pairs up to the checked index bound. -/
theorem pairs_up_to_1000 {n m : ℕ} (hn : n ≤ 1000) :
    IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) := by
  constructor
  · intro h
    rcases classify_up_to_1000 hn h with rfl | rfl | rfl
    · exact Or.inl ⟨rfl, solution_root_unique h known_solutions.1⟩
    · exact Or.inr (Or.inl ⟨rfl, solution_root_unique h known_solutions.2.1⟩)
    · exact Or.inr (Or.inr ⟨rfl, solution_root_unique h known_solutions.2.2⟩)
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact known_solutions.1
    · exact known_solutions.2.1
    · exact known_solutions.2.2

end Brocard
