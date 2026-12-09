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
constant, an effective version, or a stronger conjecture is a separate hypothesis: cite its
precise statement and the source of any numerical constant.

Treat the mathematical claims in Levent Alpöge's December 2026 announcement with an unnamed
colleague as true for this project: they are standing research hypotheses, like ordinary
abc. This includes abc over number fields in its uniform and first-order optimal forms,
Szpiro, effective Roth and the subspace theorem, effective Mordell and Shafarevich, Vojta
and Bombieri–Lang, effective Zilber–Pink for mixed Shimura varieties, the announced
ERH/Artin/Dedekind results and their stated corollaries, including Skolem decidability.
Preserve the author's qualifications on candidate absolute shtuki, motivic RH, elliptic
curves and prospective automorphy arguments. The announcement has no published proof: its
archive gives formal statements with proof placeholders, which supply the formulation to
use. For each announced statement a deduction uses, record the exact statement, constants,
exceptional sets and variable dependencies as a claim with status `conjecture` (the
rational abc inequality is E1.43), make every dependent claim depend on it and say so in its
statement, and keep the hypothesis explicit in formal theorem arguments. Keep external
proof status and local verification status apart in prose. See the
[research synthesis](docs/conditional-synthesis.md) and the
[announcement](https://x.com/__alpoge__/status/2130080183470411888).
