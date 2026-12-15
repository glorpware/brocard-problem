-- --- Imports --- --

import drafts.ConditionalHeight.SourceClassification
import drafts.ConditionalHeight.Normalized
import drafts.ConditionalHeight.JetTower
import drafts.ConditionalHeight.AbcTrace
import drafts.ConditionalHeight.Printed
import Lean.Util.CollectAxioms
import Lean.Elab.Command

/-!
Claim E8. Check the exact statements and the dependencies of the optional
height proofs. The natural-number target is written out again to check
the link to the original question. This audit uses the isolated build
in docs/research/height-verification.md. It has no part in the proofs.
-/

set_option autoImplicit false

open Brocard.Draft.ConditionalHeight

-- --- Interfaces and endpoint --- --

----------------------------------------------------------------
example : Height → Brocard.Conjecture := conjecture_of_height

----------------------------------------------------------------
example : OAI.NumberTheory.Beal.Cyclic.Global OAI.NumberTheory.Beal.Cyclic.Shape.Local →
    Height := height_of_cyclic

----------------------------------------------------------------
example : Height := height_from_source

----------------------------------------------------------------
example {n m : ℕ} :
    n.factorial + 1 = m ^ 2 ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) :=
  pairs_from_source

----------------------------------------------------------------
example : {n : ℕ | ∃ m : ℕ, n.factorial + 1 = m ^ 2} = {4, 5, 7} :=
  conjecture_from_source

-- --- Check the original quantifiers and gain table in (H) --- --

----------------------------------------------------------------
-- The paper uses finitely supported exponents on primes and a piecewise gain.
-- This equivalence checks both the encoding by a positive integer and the
-- location of the choice of sign. It takes no proof of either height bound.
example : Height ↔
    ∀ (k : ℕ) (e : ℕ →₀ ℕ), (∀ p ∈ e.support, p.Prime) → 2 ^ 36 ≤ k → 5 ≤ e 3 →
      (∀ (p : ℕ) [Fact p.Prime] (z : PadicAlgCl p), z ^ 2 + 1 = (k : PadicAlgCl p) * z →
        if e p = 0 then J z 0 0
        else ∃ ε : PadicAlgCl p, (ε = 1 ∨ ε = -1) ∧
          J (z - ε) ((e p : ℝ) / 2) ((e p : ℝ) / 2 - 1)) →
      (∑ p ∈ e.support,
        (if e p = 1 then (-1 / 2 : ℝ)
         else if p = 3 then 7 * ((e p : ℝ) - 5) / 30
         else 7 * ((e p : ℝ) - 2) / 30) * Real.log p) ≤ Real.log k / 3 + 3 := by
  have gains (e : ℕ →₀ ℕ) (h₃ : 5 ≤ e 3) :
      (∑ p ∈ e.support, gain p (e p) * Real.log p) =
      ∑ p ∈ e.support,
        (if e p = 1 then (-1 / 2 : ℝ)
         else if p = 3 then 7 * ((e p : ℝ) - 5) / 30
         else 7 * ((e p : ℝ) - 2) / 30) * Real.log p := by
    apply Finset.sum_congr rfl
    intro p hp
    -- Fix: compare the gains directly. Simplifying the products creates a log-zero case.
    apply congrArg (fun x : ℝ => x * Real.log p)
    have hn := Finsupp.mem_support_iff.mp hp
    by_cases h : p = 3
    · subst p
      simp [gain, weight, hn, show e 3 ≠ 1 by omega]
      ring
    · by_cases he : e p = 1 <;> simp [gain, weight, hn, h, he] <;> ring
  constructor
  · intro H k e hs hk h₃ ht
    rw [← gains e h₃]
    obtain ⟨N, he⟩ := Nat.factorizationEquiv.surjective ⟨e, hs⟩
    have hfac : N.val.factorization = e := congrArg Subtype.val he
    subst e
    exact H k N.val hk N.property h₃ ht
  · intro H k N hk _ h₃ ht
    rw [← Nat.support_factorization, gains N.factorization h₃]
    exact H k N.factorization (fun _ hp => Nat.prime_of_mem_primeFactors hp) hk h₃ ht

-- --- Conditional argument --- --

#print axioms Brocard.pairs_up_to_100000
#print axioms Brocard.solution_iff_consecutive
#print axioms local_test
#print axioms cost_bound
#print axioms cost_le_majorant
#print axioms factorial_gap
#print axioms no_large_solution
#print axioms pairs_of_height
#print axioms conjecture_of_height

-- --- Adapter and proof of the premise --- --

#print axioms height_of_cyclic
#print axioms OAI.NumberTheory.Beal.Cone.costs
#print axioms OAI.NumberTheory.Beal.Spectral.inequality
#print axioms OAI.NumberTheory.Beal.Cyclic.localBridge
#print axioms OAI.NumberTheory.Beal.Cyclic.global_of_spectral
#print axioms source_global
#print axioms height_from_source
#print axioms pairs_from_source
#print axioms conjecture_from_source

-- --- Independent calculations --- --

#print axioms Printed.weighted_total
#print axioms Traces.height_through_53
#print axioms Traces.failure_charge
#print axioms Traces.finite_failing_traces
#print axioms Traces.height_of_small_constant
#print axioms Traces.normalized_of_towers
#print axioms Traces.exists_jet_from_source
#print axioms Traces.normalized_from_source
#print axioms Traces.tests_iff_from_source
#print axioms Traces.height_iff_arithmetic_from_source
#print axioms Traces.product_of_height
#print axioms Traces.height_iff_product_from_source

----------------------------------------------------------------
-- Regression test for the real coercion of the natural radical. Both products
-- and the adjustment at two are repeated directly from the statement of (T).
example (k : ℕ) (hk : 2 ^ 36 ≤ k) (hd : ¬4 ∣ k) (h₃ : 3 ^ 5 ∣ (k - 2) * (k + 2)) :
    let Δ := (k - 2) * (k + 2)
    let m := max ((k - 2).factorization 2) ((k + 2).factorization 2)
    let a := if 2 ∣ k then if 2 ∣ m then Δ / 4 else Δ / 16 else Δ
    let R := ∏ p ∈ a.primeFactors, p
    let S := ∏ p ∈ a.primeFactors with a.factorization p = 1, p
    (a : ℝ) ^ 7 ≤ Real.exp 90 * (k : ℝ) ^ 10 * 3 ^ 21 * (R : ℝ) ^ 14 * (S : ℝ) ^ 8 := by
  have he := (Nat.prime_three.pow_dvd_iff_le_factorization
    (Traces.disc_pos (by omega : 2 < k)).ne').mp h₃
  have h := Traces.product_of_height height_from_source k hk hd he
  have ha : Traces.A k =
      if 2 ∣ k then
        if 2 ∣ Traces.high k 2 then Traces.disc k / 4 else Traces.disc k / 16
      else Traces.disc k := by
    by_cases h₂ : 2 ∣ k
    · by_cases hm : 2 ∣ Traces.high k 2 <;> norm_num [Traces.A, Traces.discard, h₂, hm]
    · simp [Traces.A, Traces.discard, h₂]
  rw [Traces.ProductBound, Nat.radical_eq_prod_primeFactors, Traces.simplePart, ha] at h
  exact h

-- --- Check all imported theorems of the three source trees --- --

open Lean Elab Command

----------------------------------------------------------------
/-- Report imports by file origin regardless of the namespaces used for declarations. -/
private def trees : Array Name := #[`Brocard, `drafts.ConditionalHeight, `OAI]

----------------------------------------------------------------
/-- Walk the modules in reverse import order to collect just one stage and its imports.
This lets one audit with all the optional imports reproduce the smaller build counts. -/
private def reportStage (env : Environment) (root : Name) (expected : Array Nat) :
    CommandElabM Unit := do
  let mut needed : NameSet := {}
  needed := needed.insert root
  let mut counts : Array Nat := Array.replicate trees.size 0
  -- Fix: without types the message interpolation can force the counters to MessageData.
  let mut theorems : Nat := 0
  let mut privateCount : Nat := 0
  for (m, data) in (env.header.modules.zip env.header.moduleData).reverse do
    unless needed.contains m.module do continue
    for imp in data.imports do
      needed := needed.insert imp.module
    let some i := trees.findIdx? (fun g => g.isPrefixOf m.module) | continue
    counts := counts.modify i (· + 1)
    for decl in data.constants do
      if let .thmInfo t := decl then
        theorems := theorems + 1
        if isPrivateName t.name then privateCount := privateCount + 1
  logInfo m!"{root} modules={counts}, theorems={theorems}, private={privateCount}"
  unless counts == expected && theorems > 0 do
    throwError "Unexpected imports for {root}. Check the source inventory."

-- Include helpers by their module of origin. Looking at names alone could miss
-- private declarations and theorems declared in a different namespace.
set_option maxHeartbeats 0 in
run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  let mut counts : Array Nat := Array.replicate trees.size 0
  let mut theorems : Nat := 0
  let mut privateCount : Nat := 0
  let mut used : NameSet := {}
  for m in env.header.modules, data in env.header.moduleData do
    let some i := trees.findIdx? (fun g => g.isPrefixOf m.module) | continue
    counts := counts.modify i (· + 1)
    for decl in data.constants do
      match decl with
      | .axiomInfo _ => throwError "direct axiom {decl.name} in {m.module}"
      | .thmInfo _ =>
        theorems := theorems + 1
        if isPrivateName decl.name then privateCount := privateCount + 1
        for ax in ← collectAxioms decl.name do
          unless allowed.contains ax do throwError "unexpected dependency {ax} in {decl.name}"
          used := used.insert ax
      | _ => pure ()
  logInfo m!"{trees} modules={counts}, theorems={theorems}, private={privateCount}"
  logInfo m!"Transitive axioms {used.toArray}"
  unless counts == #[7, 23, 798] && theorems > 0 do
    throwError "Unexpected module or theorem counts. Check the imports and source inventory."
  reportStage env `drafts.ConditionalHeight.Classification #[6, 8, 0]
  reportStage env `drafts.ConditionalHeight.Cyclic #[0, 5, 4]
  reportStage env `drafts.ConditionalHeight.Upstream #[0, 6, 798]
  reportStage env `drafts.ConditionalHeight.SourceClassification #[6, 12, 798]
  reportStage env `drafts.ConditionalHeight.Normalized #[0, 11, 11]
