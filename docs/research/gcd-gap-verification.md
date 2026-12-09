# J8 verification and provenance

Research date: 2026-12-09. Base commit:
`0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`.
Research branch: `research/abc-radical-gap-profile`.

## Current verification state

The complete mathematical proofs are recorded in
[the branch note](../../branches/J-gcd-gap-frontier.md), the
[rounding and radical proof](gcd-gap-rounding-proof.md), and the
[exact-gcd construction](gcd-gap-construction.md).

- J8.3–J8.6 have accepted independent written-proof reviews.
- J8.7 has a two-method finite computation with all exact comparisons passing.
- J8.1 and J8.2 are `formalized`, with Lean state `built`. Both final modules
  compiled under the pinned toolchain. Their individual axiom audit passed
  with only `propext`, `Classical.choice`, and `Quot.sound`; the
  [exact output](gcd-gap-new-axioms.txt) is retained.
- The integrated Lake build passed. `claims lean-verify` successfully audited
  all **259** registered Lean declarations.
- `AuditAll.lean` passed across **260** project modules, **1,561** theorem or
  axiom declarations, and **389** private declarations. It found **no direct
  project axioms** and only the three standard transitive axioms above.

The [build and audit output](gcd-gap-build-audit.txt) records all three
successful gates. Both claims were promoted only after these checks passed.
The initial research commit preserved their draft status while the integrated
verification was outstanding. Unchanged project modules use the
[source- and dependency-matched cache](gcd-gap-cache-provenance.md); this is
not a claim of freshly recompiling every legacy proof.

### Audit-parser correction

The individual J8.2 report exposed an existing verifier issue: Lean wraps its
axiom list over several lines, but the parser inspected one line at a time.
That parser omitted the declaration rather than accepting a forbidden axiom.
`src/brocard_tools/lean.py` now reads complete reports across line breaks and
preserves their order. Six additional regression cases cover wrapped standard
and forbidden axioms, a line break before the opening bracket, malformed
adjacent records, truncated output, and repeated-report order. The accepted
axiom set is unchanged. The normal registered verifier was rerun with the
corrected parser and exited successfully.

## Pinned proof environment

- Lean: `leanprover/lean4:v4.24.0`, compiler commit
  `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`.
- Mathlib revision: `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`, as pinned
  in `lean/lake-manifest.json`.
- J8.1: `Brocard.GcdGapFrontier.factorial_power_gap_of_abc`, in
  `lean/Brocard/Geometry/GcdGapFrontier.lean`.
- J8.2: `Brocard.GcdGapFrontier.eventually_factorial_power_gap_of_abc`, in
  `lean/Brocard/Geometry/UniformGcdGap.lean`.

Both statements take `habc : Brocard.AbcBound` explicitly. The hypothesis
is an argument of each theorem, not a new Lean axiom. The first theorem proves
the finite inequality, including the prime support and gcd normalization.
The second proves the uniform eventual bound for every base and exponent.
They do not formalize the complete limiting-region or optimization proofs.

## Independent review

Three subagents contributed research and exchanged independent reviews.
Each result has a reviewer who did not author its proof:

| Scope | Independent evidence |
| --- | --- |
| J8.3 uniform rounded construction | [Research-map review](gcd-gap-profile-review.md), [Lean-feasibility review](gcd-gap-lean-referee.md) |
| J8.4 exact-gcd region | [Abc-theory review](gcd-gap-construction-review.md), [Lean-feasibility review](gcd-gap-lean-referee.md) |
| J8.5 radical stability and rigidity | [Research-map review](gcd-gap-profile-review.md), [Lean-feasibility review](gcd-gap-lean-referee.md) |
| J8.6 exact radical-budget minima | [Research-map review](gcd-gap-profile-review.md), [Lean-feasibility review](gcd-gap-lean-referee.md) |

The reviewers checked the endpoint $(\gamma,\delta)=(1,1)$, strict signs,
the exact gcd identity, quantifier order, fixed-degree restrictions, the
single-occurrence factor two, and the distinction between $\rho=0$ and a
limiting radical quality of zero. A stray display character and two domain
clarifications were corrected. These are AI reviews; no human review is claimed.

## Finite computations and Python verification

The [computation report](../computations/gcd-gap-frontier/README.md) records
7,550 independent exact construction comparisons, 15,100 signed gaps,
45,056 exhaustive root cases, and the complete parameter range. The
canonical exact-output SHA-256 is
`ff80abc885662d1e427abffa1e230af44289f09eba68a41629644c50ef9b6f2b`.
The approximation columns in the CSV are not used to accept any claim.

The repository's Python suite passed: **77 tests**, Python **3.14.6**, pytest
**9.2.0**. Repository-wide Ruff passed, and strict Mypy passed on all **69**
configured source files. The two new computation scripts also passed separately.
The exact range computation was run with the command recorded in its README.

## Reproduction

With the pinned toolchain and dependencies installed:

```sh
python3 scripts/restore_db.py  # only in a fresh checkout without claims.sqlite3
uv sync
uv run python scripts/generalized/gcd_gap_frontier.py --limit 300 \
  --extra 500 1000 2000 --output docs/computations/gcd-gap-frontier
uv run pytest
uv run ruff check .
uv run mypy
uv run mypy scripts/generalized/gcd_gap_frontier.py \
  scripts/generalized/gcd_gap_reference.py
uv run claims lean-verify
cd lean
lake env lean AuditAll.lean
```

The integrated checker is `python3 -I scripts/check.py` from the repository
root. It checks the SQL snapshot, evidence requirements, generated files,
proof ownership, translations and digest limits.
After the status promotion it completed with **0 errors and 0 warnings**.

## Repository and access provenance

The new remote branch was created before research edits, with exactly the
base commit and no extra commit. Direct private-repository Git authentication
was unavailable. The local clone therefore used an existing local Git object
cache; the authenticated GitHub connector independently confirmed that its
`main` commit matched the current remote. Remote publication uses the connector.

The repository's `AGENTS.md` was read. Its referenced
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent in
this environment; their absence was disclosed before research. The available
repository instructions, research guide, evidence schema and checker were
followed. The task uses ordinary abc as the standing explicit hypothesis and
does not modify `main`.

The branch-overlap audit is in the
[construction note](gcd-gap-construction.md#6-literature-and-branch-overlap-audit).
It assesses recorded branch tips and documents, not the private intentions
of researchers on empty branches. No mathematical-literature priority is claimed.
