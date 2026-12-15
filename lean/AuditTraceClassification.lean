-- --- Imports --- --

import drafts.TraceClassification.Source
import Lean.Util.CollectAxioms
import Lean.Util.FoldConsts
import Lean.Elab.Command

/-!
Claims E8.22 and E8.23. Check the integer separator,
the original problem and the dependencies of both final trace proofs.

For the isolated build, see docs/research/trace-classification.md.
This audit must run without importing the previous classification.
-/

set_option autoImplicit false

open Brocard.Draft.ConditionalHeight
open Brocard.Draft.ConditionalHeight.Traces
open Brocard.Draft.TraceClassification

-- --- Literal statements --- --

----------------------------------------------------------------
/-- Check the two products and the direction of the parity switch. -/
example (N : ℕ) :
    threshold N =
      2 ^ (if 2 ∣ N.factorization 2 then 85 else 92 : ℕ) *
      (∏ p ∈ N.primeFactors, p) ^ 7 *
      (∏ p ∈ N.primeFactors with N.factorization p = 1, p) ^ 4 := by
  rw [threshold, allowance, Nat.radical_eq_prod_primeFactors, simplePart]

----------------------------------------------------------------
example {m N : ℕ} (hN : 2 ^ 68 ≤ N) (hm : m ^ 2 = 4 * N + 1) :
    ProductBound (2 * m) → N < threshold N :=
  quarter_lt_threshold hN hm

----------------------------------------------------------------
example {n N : ℕ} (hn : 100000 ≤ n) (hF : n.factorial = 4 * N) :
    threshold N < N :=
  threshold_lt_quarter hn hF

----------------------------------------------------------------
example {n m : ℕ} (hn : 100000 ≤ n) (hs : n.factorial + 1 = m ^ 2) :
    2 ^ 36 ≤ 2 * m ∧ ¬4 ∣ 2 * m ∧ 3 ^ 5 ∣ (2 * m - 2) * (2 * m + 2) ∧
      ¬ProductBound (2 * m) := by
  obtain ⟨hk, hd, ht, hf⟩ := candidate_breaks_trace hn hs
  have hp := disc_pos (by omega : 2 < 2 * m)
  exact ⟨hk, hd, (Nat.prime_three.pow_dvd_iff_le_factorization hp.ne').mpr ht, hf⟩

----------------------------------------------------------------
example : ProductCriterion → Brocard.Conjecture := conjecture_of_product

----------------------------------------------------------------
example : Height → Brocard.Conjecture := conjecture_via_trace

----------------------------------------------------------------
example {n m : ℕ} :
    n.factorial + 1 = m ^ 2 ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) :=
  pairs_via_trace

----------------------------------------------------------------
example : {n : ℕ | ∃ m : ℕ, n.factorial + 1 = m ^ 2} = {4, 5, 7} :=
  conjecture_from_trace

-- --- Axioms and dependencies --- --

#print axioms log_margin
#print axioms quarter_lt_threshold
#print axioms threshold_lt_quarter
#print axioms candidate_breaks_trace
#print axioms pairs_of_product
#print axioms conjecture_of_product
#print axioms conjecture_via_trace
#print axioms product_from_source
#print axioms pairs_via_trace
#print axioms conjecture_from_trace

open Lean Elab Command

----------------------------------------------------------------
/-- Follow types and values in both draft trees, including private helpers.
Record dependencies at the library boundaries without traversing those libraries. -/
private def draftUses (env : Environment) (root : Name) : CommandElabM NameSet := do
  let mut seen : NameSet := {}
  let mut pending := #[root]
  while !pending.isEmpty do
    let name := pending.back!
    pending := pending.pop
    if seen.contains name then continue
    seen := seen.insert name
    let some idx := env.getModuleIdxFor? name | continue
    let origin := env.header.moduleNames[idx]!
    unless (`drafts.TraceClassification).isPrefixOf origin ||
        (`drafts.ConditionalHeight).isPrefixOf origin do continue
    let some decl := env.find? name | throwError "missing draft declaration {name}"
    for dep in decl.getUsedConstantsAsSet.toArray do
      pending := pending.push dep
  return seen

----------------------------------------------------------------
/-- A file containing the old cost bound also supplies a shared identity.
Test which declarations the final proof actually reaches. -/
private def checkRoute (env : Environment) (root : Name) : CommandElabM Unit := do
  let used ← draftUses env root
  for name in #[``product_from_source, ``product_of_height, ``height_from_source,
      ``canonical_tests, ``candidate_breaks_trace, ``quarter_lt_threshold,
      ``threshold_lt_quarter, ``factorial_gap, ``Brocard.pairs_up_to_100000] do
    unless used.contains name do throwError "{root} did not reach {name}"
  for name in #[``ConsecutiveBound, ``cost_bound, ``local_test, `Brocard.solution_iff_consecutive,
      `Brocard.Draft.ConditionalHeight.no_large_of_consecutive_bound,
      `Brocard.Draft.ConditionalHeight.pairs_of_consecutive_bound,
      `Brocard.Draft.ConditionalHeight.conjecture_of_consecutive_bound,
      `Brocard.Draft.ConditionalHeight.no_large_solution,
      `Brocard.Draft.ConditionalHeight.pairs_of_height,
      `Brocard.Draft.ConditionalHeight.conjecture_of_height,
      `Brocard.Draft.ConditionalHeight.pairs_from_source,
      `Brocard.Draft.ConditionalHeight.conjecture_from_source] do
    if used.contains name then throwError "{root} depends on {name}"
  logInfo m!"Checked the trace dependencies of {root}"

set_option maxHeartbeats 0 in
run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  for m in env.header.modules, data in env.header.moduleData do
    unless (`drafts.TraceClassification).isPrefixOf m.module do continue
    for decl in data.constants do
      match decl with
      | .axiomInfo _ => throwError "direct axiom {decl.name}"
      | .thmInfo _ =>
        for ax in ← collectAxioms decl.name do
          unless allowed.contains ax do throwError "unexpected axiom {ax} in {decl.name}"
      | _ => pure ()
  checkRoute env ``pairs_via_trace
  checkRoute env ``conjecture_from_trace
