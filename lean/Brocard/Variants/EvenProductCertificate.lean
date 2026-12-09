import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Ring
import Lean.Elab.Term

/-!
Claim H3.9.

Reusable kernel lemmas for exact polynomial-square certificates.  A rational
polynomial approximation is represented by its integer numerator and scale.
Strict bracketing between consecutive integer squares excludes every square.
-/

namespace Brocard.Windows

/-- No integer square lies strictly between consecutive integer squares. -/
theorem no_square_between {b q : ℕ} (hl : b^2 < q^2)
    (hu : q^2 < (b+1)^2) : False := by
  have hbq : b < q := by_contra fun h =>
    (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hl
  have hqb : q < b+1 := by_contra fun h =>
    (not_lt_of_ge (Nat.pow_le_pow_left (by omega) 2)) hu
  omega

/-- An exact bracket for a square-scaled value excludes any square value. -/
theorem not_square_of_scaled_bracket (value scale lower y : ℕ)
    (hl : lower^2 < scale^2*value)
    (hu : scale^2*value < (lower+1)^2) : value ≠ y^2 := by
  intro h
  have hs : (scale*y)^2 = scale^2*value := by rw [h]; ring
  exact no_square_between (b := lower) (q := scale*y) (by omega) (by omega)

/-- Exact, executable square-bracket certificates for consecutive starts. -/
def checkProductRoots (length : ℕ) : List ℕ → ℕ → Bool
  | [], _ => true
  | root :: rest, start =>
    decide (root^2 < start.ascFactorial length + 1 ∧
      start.ascFactorial length + 1 < (root+1)^2) &&
      checkProductRoots length rest (start+1)

/-- Soundness of the finite checker, independently of how roots are proposed. -/
theorem checkProductRoots_sound (length : ℕ) (roots : List ℕ) (start a y : ℕ)
    (good : checkProductRoots length roots start = true)
    (lo : start ≤ a) (hi : a < start + roots.length) :
    a.ascFactorial length + 1 ≠ y^2 := by
  induction roots generalizing start with
  | nil => simp at hi; omega
  | cons root rest ih =>
    obtain ⟨hfirst,hrest⟩ := Bool.and_eq_true_iff.mp good
    by_cases here : a = start
    · subst start
      have hb : root^2 < a.ascFactorial length + 1 ∧
          a.ascFactorial length + 1 < (root+1)^2 := by
        simpa only [decide_eq_true_eq] using hfirst
      intro h
      exact no_square_between (h ▸ hb.1) (h ▸ hb.2)
    · apply ih (start+1) hrest (by omega)
      simp only [List.length_cons] at hi
      omega

/-- Batched certificates keep the elaborator and kernel expression depth bounded. -/
def checkProductRootBatches (length : ℕ) : List (List ℕ) → ℕ → Bool
  | [], _ => true
  | batch :: rest, start =>
    checkProductRoots length batch start &&
      checkProductRootBatches length rest (start+batch.length)

/-- Soundness of independently checked consecutive batches. -/
theorem checkProductRootBatches_sound (length : ℕ) (batches : List (List ℕ))
    (start a y : ℕ) (good : checkProductRootBatches length batches start = true)
    (lo : start ≤ a) (hi : a < start + (batches.map List.length).sum) :
    a.ascFactorial length + 1 ≠ y^2 := by
  induction batches generalizing start with
  | nil => simp at hi; omega
  | cons batch rest ih =>
    obtain ⟨hfirst,hrest⟩ := Bool.and_eq_true_iff.mp good
    by_cases hnear : a < start+batch.length
    · exact checkProductRoots_sound length batch start a y hfirst lo hnear
    · apply ih (start+batch.length) hrest (by omega)
      simp only [List.map_cons, List.sum_cons] at hi
      omega

/-- Assemble a checked batch with the remaining checked batches. -/
theorem checkProductRootBatches_cons {length start : ℕ} {batch : List ℕ}
    {rest : List (List ℕ)} (h : checkProductRoots length batch start = true)
    (hs : checkProductRootBatches length rest (start+batch.length) = true) :
    checkProductRootBatches length (batch::rest) start = true :=
  Bool.and_eq_true_iff.mpr ⟨h,hs⟩

/- Propose root certificates outside the trusted proof.  Every proposed
integer is subsequently checked by `checkProductRoots` in the kernel. -/
open Lean Elab Term in
elab "even_product_root_batches%" length:num start:num count:num batchSize:num : term => do
  if batchSize.getNat == 0 then throwError "positive batch size required"
  let mut roots : Array Nat := #[]
  let mut batches : Array (List Nat) := #[]
  for offset in [:count.getNat] do
    let a := start.getNat + offset
    roots := roots.push (Nat.sqrt (a.ascFactorial length.getNat + 1))
    if roots.size == batchSize.getNat then
      batches := batches.push roots.toList
      roots := #[]
  if !roots.isEmpty then batches := batches.push roots.toList
  return toExpr batches.toList

end Brocard.Windows
