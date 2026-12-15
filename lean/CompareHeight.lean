-- --- Imports --- --

import Lake.Check.Compare
import Lake.Check.Axioms

/-!
Claims P, E8, E8.1 and E8.21. Compare the statements in two Lean exports without
importing the proofs. The first comes from HeightReference. The second comes
from SourceClassification. Lake also checks the dependencies of the four
statements, the kernel primitives and the three standard axioms. Run a kernel
on the second export separately as described in docs/research/height-verification.md.
-/

set_option autoImplicit false

open Lean LeanExport

-- --- Targets --- --

----------------------------------------------------------------
/-- The same primitives as in Lean 4.36.0's Lake.Check.primitiveTargets
and builtinTargets with Quot.sound allowed. -/
private def primitives : Array Name :=
  #[`Nat.add, `Nat.sub, `Nat.mul, `Nat.pow, `Nat.gcd, `Nat.div, `Nat.mod, `Nat.beq, `Nat.ble,
    `Nat.land, `Nat.lor, `Nat.xor, `Nat.shiftLeft, `Nat.shiftRight, `String.ofList, `Char.ofNat,
    `List, `eagerReduce, `Nat, `String, `String.mk, `Char, `optParam, `autoParam, `semiOutParam,
    `outParam, `Quot, `Quot.mk, `Quot.lift, `Quot.ind]

----------------------------------------------------------------
private def permitted : Array Name := #[`propext, `Classical.choice, `Quot.sound]

----------------------------------------------------------------
private def statement (reference : ExportedEnv) (name : Name) : Except String Expr := do
  let some (.defnInfo decl) := reference.constMap[name]? |
    throw s!"Expected a reference definition named {name}"
  unless decl.levelParams.isEmpty && decl.type == mkSort .zero do
    throw s!"Expected a closed proposition named {name}"
  return decl.value

-- --- Compare types and all definitions used in them --- --

----------------------------------------------------------------
private def compareProof (reference proof : ExportedEnv) : Except String Nat := do
  let targets := #[
    (`Brocard.Draft.ConditionalHeight.conjecture_of_height,
      ← statement reference `Brocard.HeightReference.conditional),
    (`Brocard.Draft.ConditionalHeight.height_from_source,
      mkConst `Brocard.Draft.ConditionalHeight.Height),
    (`Brocard.Draft.ConditionalHeight.pairs_from_source,
      ← statement reference `Brocard.HeightReference.pairs),
    (`Brocard.Draft.ConditionalHeight.conjecture_from_source, mkConst `Brocard.Conjecture)]
  let mut required := primitives
  for (name, expected) in targets do
    let some (.thmInfo decl) := proof.constMap[name]? | throw s!"Missing theorem {name}"
    unless decl.levelParams.isEmpty && decl.type == expected do
      throw s!"Wrong theorem statement for {name}"
    required := required ++ expected.getUsedConstants
  -- No definition holes. Compare every constant reachable from the types.
  Lake.Check.compareAt reference proof permitted #[] required
  Lake.Check.checkAxioms proof (targets.map Prod.fst) #[] permitted
  let mut count : Nat := 0
  for (name, decl) in proof.constMap do
    match decl with
    | .axiomInfo _ =>
      unless permitted.contains name do throw s!"Unexpected axiom {name}"
    | .thmInfo _ => count := count + 1
    | _ => pure ()
  return count

-- --- Negative controls --- --

----------------------------------------------------------------
/-- Require failure if a reference statement or a definition used in it is replaced by True.
Each control uses a fresh in-memory copy. The proof export stays unchanged. -/
private def checkRejections (reference proof : ExportedEnv) : IO Unit := do
  for (name, reason) in
      [(`Brocard.HeightReference.pairs, "Wrong theorem statement"),
       (`Brocard.Conjecture, "Const does not match"),
       (`Brocard.Draft.ConditionalHeight.Height, "Const does not match")] do
    let some (.defnInfo decl) := reference.constMap[name]? |
      throw <| IO.userError s!"Missing {name}"
    -- Fix: a line break after the key ends the insertion inside a structure update.
    let replacement := ConstantInfo.defnInfo { decl with value := mkConst `True }
    let altered := { reference with constMap := reference.constMap.insert name replacement }
    match compareProof altered proof with
    | .ok _ => throw <| IO.userError s!"Incorrectly accepted an alteration of {name}"
    | .error msg =>
      unless msg.startsWith reason do throw <| IO.userError s!"Unexpected rejection {msg}"
      IO.println s!"Rejected changed reference {name}: {msg}"

-- --- Command line --- --

----------------------------------------------------------------
private def readExport (path : String) : IO ExportedEnv :=
  IO.FS.withFile path .read fun handle => parseStream (.ofHandle handle)

----------------------------------------------------------------
def main (args : List String) : IO Unit := do
  if args == ["--builtins"] then
    IO.println (String.intercalate " " ((primitives ++ permitted).toList.map Name.toString))
    return
  let [first, second] := args | throw <| IO.userError "Expected reference and proof exports"
  let reference ← readExport first
  let proof ← readExport second
  let count ← IO.ofExcept (compareProof reference proof)
  IO.println s!"Read {count} theorem declarations in the proof export."
  IO.println "Matched four theorem types, their definitions, primitives and permitted axioms."
  checkRejections reference proof
