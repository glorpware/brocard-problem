# A10.51–A10.59: verification record

10 December 2026 · [Proof of the signed classification](../../branches/A-signed-square-windows.md)
· [Optimal fixed tests](../../branches/A-signed-square-windows.md#a1058-optimal-fixed-tests-for-signed-and-positive-shifts)
· [Initial branch comparison](A10-branch-selection.json)

## Scope and source

This work started from `560e24a4f789da5a76ce2b73696b039e8d1effcf`.
The initial remote branch was created at that exact commit before edits.
No unmerged A10 changes were present at selection. The final check found
[a concurrent lower-square investigation](https://github.com/glorpware/brocard-problem/blob/ee5f41b5b85694b08dd5e80a36ed4b1b1713ff9c/branches/A-chebotarev-window.md)
using A10.40–49, which explicitly leaves upper-square distances open.
The lower-only proof and its separate computation were therefore removed
from this branch. A10.51–59 deal with upper shifts, the signed local
classification and optimal fixed tests. The analytic source is shared;
the argument here does not depend on any unmerged claim. A10.17 previously
recorded a finite pattern; A10.2 covered a shorter lifting range.
The new work addresses the full range, both directions and sharp thresholds.

The research assumes Dirichlet GRH (B3.15) exactly where stated. It uses
Bach–Sorenson Theorem 5.1 as published; the original numerical derivation
of its constants was not rerun. No announced theorem, ordinary abc or
numerical abc constant is needed. No peer review or proof of GRH is implied.

## Review and evidence

- [Signed shift review](../reviews/A10-chebotarev-fresh-referee.md):
  primary source, field and conductor argument, independent residue sieve,
  exceptional rows, actual factorials for small indices, and lifting.
- [Optimal test review](../reviews/A10-power-basis-review.md):
  independent finite check, controls for arbitrary prime powers and exact
  conditions on one fixed modulus. The review includes the upper-only
  threshold 61 and the three optimal lists with maximum power 32.

These are AI reviews of written deductions. The registry separates the
published analytic theorem, conditional deductions, computations, and
the two auxiliary Lean statements. Only necessity in the signed local
classification and the corresponding unbounded sufficiency of test lists
use GRH. The lower bounds on test sizes use explicit finite counterexamples
and unconditional lifting at the other primes.

## Reproduction

In a fresh checkout use `python3 scripts/restore_db.py` once. For development
tools use `uv sync --frozen`. The research scripts require only the Python
standard library. Run from the repository root:

```sh
python3 scripts/arithmetic/a10_power_basis.py --output docs/data/A10-power-basis.json
python3 scripts/arithmetic/a10_signed_windows.py --output docs/data/A10-signed-windows.json
python3 -I scripts/check.py
uv run pytest -q
uv run ruff check scripts/arithmetic/a10_*.py
uv run ruff format --check scripts/arithmetic/a10_*.py
uv run mypy scripts/arithmetic/a10_*.py
```

The two outputs were reproduced byte for byte on Python 3.14.6.
The 279 default tests passed. The project checker, Ruff and mypy passed
for their scopes above. The exact file hashes are:

| File | SHA-256 |
| --- | --- |
| A10-power-basis.json | `07500b476e0f7787448a5019c833f1961c30852c8ae6e16b8810aca10fee05c2` |
| A10-signed-windows.json | `def342240b06f5f5138cc22e7c01ce03c70fbe26851857959b22b12f3c144177` |

## Lean

Lean 4.24.0 (commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`), pinned
Mathlib. From `lean/` with the project dependencies available:

```sh
lake build Brocard.Arithmetic.SignedShiftBudget Brocard.Arithmetic.QuadraticGapCutoff
lake env lean --stdin <<'LEAN'
import Brocard.Arithmetic.SignedShiftBudget
import Brocard.Arithmetic.QuadraticGapCutoff
#print axioms Brocard.RootShift.signed_shift_budget
#check Brocard.RootShift.signed_shift_budget
#print axioms Brocard.Chebotarev.quadratic_gap_cutoff
#check Brocard.Chebotarev.quadratic_gap_cutoff
LEAN
```

Both targets built successfully (2,027 Lake jobs including dependencies).
The following output was obtained by running the commands in the Lean
block via standard input:

```text
'Brocard.RootShift.signed_shift_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
Brocard.RootShift.signed_shift_budget {n u q : ℕ} (hn : 8 ≤ n) (hu : 1 ≤ u) (hs : u ^ 2 ≤ n) (hq : Nat.Prime q) (hqn : q ≤ n) : (4 * u) ^ 2 * q ∣ n.factorial
'Brocard.Chebotarev.quadratic_gap_cutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
Brocard.Chebotarev.quadratic_gap_cutoff {x : ℝ} (hx : 262144 ≤ x) : (32 * Real.log x + 84) ^ 2 < x
```

**Project-wide blocker:** the unrestricted build during this investigation did not complete. A
single-thread retry recorded `Lean exited with code 137` while building
the unchanged `Brocard.Geometry.SharpPrimorialWindow` (job 7392/7640).
The full run was then stopped; after the scope change only targeted builds were repeated. The cause of termination was not established.
There is no completed project-wide axiom audit for this revision.
Under the repository rules A10.53 and A10.59 therefore remain
`heuristic` with Lean state `draft`; their targeted checks do not qualify
for promotion to `formalized`. The informal proofs are in the branch note.
Run `uv run claims lean-verify` in a suitably provisioned checkout before
any promotion. None of the analytic or local classification theorems is
represented as fully formalized.
