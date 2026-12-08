This project belongs to the workspace in `~/workspace`. Read `~/workspace/AGENTS.md` first, and follow it.

Read `~/workspace/rules/mathematics.md`.

This project investigates the Brocard–Ramanujan conjecture, that n! + 1 = m² has no solutions beyond n = 4, 5, 7. The conjecture's Lean statement comes from Formal Conjectures, not a new definition.

For research runs: write and record the mathematical evidence and Lean proof source before
committing and pushing the research branch. Build and audit with the pinned toolchain
before promoting any claim to `formalized`. If build access is unavailable, explicitly
record that blocker, keep proof attempts at `draft`/`heuristic`, and do not claim a
successful verification. Preserve `main` unless the owner explicitly requests a merge.

Use ordinary integer abc as a standing hypothesis for subsequent research. Its precise
Lean formulation is `Brocard.AbcBound` in `lean/Brocard/Geometry/AbcFiniteness.lean`. Apply
established theorems under this hypothesis, carrying any other hypotheses and their
quantifiers. Keep `habc : Brocard.AbcBound` explicit in formal statements, and identify
abc-dependent conclusions in the claims database and prose. A numerical bound on the abc
constant, an effective version, or a stronger conjecture requires its own evidence.
