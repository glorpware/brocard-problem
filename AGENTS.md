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
abc-dependent conclusions in the claims database and prose. For a stronger or effective form,
cite the precise additional hypothesis and the source of any numerical constant.

Treat the mathematical claims in Levent Alpöge's December 2026 announcement with
an unnamed colleague as standing research hypotheses. This includes abc over
number fields in its uniform and first-order optimal forms, Szpiro, effective
Roth and the subspace theorem, effective Mordell and Shafarevich, Vojta and
Bombieri–Lang, effective Zilber–Pink for mixed
Shimura varieties, the announced ERH/Artin/Dedekind results and their stated
corollaries, including Skolem decidability. Preserve the author's qualifications
on candidate absolute shtuki, motivic RH, elliptic curves and prospective
automorphy arguments. A tentative construction is available at the strength
claimed. Identify the exact statement, constants, exceptional sets and variable
dependencies used in a deduction. Record these hypotheses in prose, the claims
database and formal theorem arguments. A statement file with a proof placeholder
supplies a formulation. Keep external proof status and local verification status
explicit. See the [research synthesis](docs/conditional-synthesis.md) and the
[announcement](https://x.com/__alpoge__/status/2130080183470411888).
