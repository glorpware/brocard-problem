import Brocard.Distances.M4UnitaryReduction
import Brocard.Distances.M4SupportRecovery
import Brocard.Distances.M4ThreeSmoothPairs
import Brocard.Distances.M4GapBounds
import Brocard.Distances.M4SquarefreeObstruction
import Brocard.Distances.M4WeightedObstruction
import Brocard.Distances.M4PowerBracket
import Lean.Util.CollectAxioms
import Lean.Elab.Command

/-!
Audit every theorem in the imported M4 project dependency closure, including
private helpers and generated declarations. Build the seven imported M4 target
modules, then run `lake env lean AuditM4.lean` from the Lean project.
-/

open Lean Elab Command

-- A module-origin test also includes private and generated theorems, even when
-- the declaration name is outside the project's public namespace.
run_cmd do
  let env ← getEnv
  let mut roots : Array Name := #[]
  let mut mods := 0
  let mut direct : Array Name := #[]
  let mut privateCount := 0
  for (im, data) in env.header.modules.zip env.header.moduleData do
    unless (`Brocard).isPrefixOf im.module do continue
    mods := mods + 1
    for decl in data.constants do
      match decl with
      | .thmInfo _ | .axiomInfo _ =>
        roots := roots.push decl.name
        if isPrivateName decl.name then privateCount := privateCount + 1
        if let .axiomInfo _ := decl then direct := direct.push decl.name
      | _ => pure ()
  if roots.isEmpty then throwError "No project theorem declarations were imported"
  let (_, state) := ((roots.forM CollectAxioms.collect).run env).run {}
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  let extra := state.axioms.filter (!allowed.contains ·)
  logInfo m!"projectModules={mods} theoremOrAxiomDeclarations={roots.size} privateDeclarations={privateCount} directProjectAxioms={direct} transitiveAxioms={state.axioms}"
  if !extra.isEmpty || !direct.isEmpty then
    for name in roots do
      let bad := (← collectAxioms name).filter (!allowed.contains ·)
      if !bad.isEmpty then logError m!"{name} uses {bad}"
    throwError "Axiom audit failure: unexpected dependencies {extra}, or direct project axioms {direct}"

#print axioms Brocard.CommonBase.shared_shift_iff_unitary
#print axioms Brocard.CommonBase.recover_power_from_support
#print axioms Brocard.CommonBase.three_smooth_positive_pairs
#print axioms Brocard.CommonBase.positive_shift_exponent_multiplier_bound
#print axioms Brocard.CommonBase.factorial_exponent_gap_barrier
#print axioms Brocard.CommonBase.squarefree_valuation_obstruction
#print axioms Brocard.CommonBase.squarefree_valuation_obstruction_dvd
#print axioms Brocard.CommonBase.weighted_valuation_obstruction
#print axioms Brocard.CommonBase.weighted_valuation_obstruction_dvd
#print axioms Brocard.CommonBase.power_difference_bracket
