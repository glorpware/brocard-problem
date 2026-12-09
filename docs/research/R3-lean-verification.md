# R3 targeted Lean verification

The five formal statements added by this research branch compiled successfully
and passed a transitive axiom audit on 2026-12-09. This note records the targeted
verification. The full-project build, generated registry audit and
`AuditAll.lean` verification are recorded separately by the integration reviewer;
they are not claimed as part of this targeted run.

## Pinned environment

| Component | Verified version |
| --- | --- |
| Lean | 4.24.0 |
| Lean revision | `797c613eb9b6d4ec95db23e3e00af9ac6657f24b` |
| Mathlib revision | `f897ebcf72cd16f89ab4577d0c826cd14afaafc7` |
| Compilation option | `autoImplicit=false` |

These versions match `lean/lean-toolchain`, `lean/lake-manifest.json`, and the
project's Lake configuration. The targeted run used the pinned compiler with
cached dependencies and isolated build output. The final source files contain
no `sorry`, no new axiom declarations, and no `native_decide`. The concrete
finite computations use kernel-checked `decide`.

## Statements and verification scope

All declaration names below are in namespace `Brocard.RootTransport`, and all
module files are under `lean/Brocard/Models/`.

| Claim | Module | Declaration | Exact scope |
| --- | --- | --- | --- |
| R3.25 | `AnchorSurvivorCertificate.lean` | `anchor_survivor_certificate` | An empty positive, size-bounded survivor list excludes a target, **assuming completeness** of the supplied eligible anchor-root list. It does not verify any Python-generated list. |
| R3.26 | `CompositeLiftDigit.lean` | `composite_lift_digit` | For `N` dividing `M`, the displayed residue is the unique canonical digit `t < N` lifting an integer root whose quotient is supplied. |
| R3.27 | `AbcRootHeight.lean` | `root_height_bound_of_abc` | **Conditional on ordinary integer abc.** For each positive integer `k`, one constant `K` works uniformly for every positive congruence root and modulus. |
| R3.28 | `ExceptionalEightLiftDigit.lean` | `exceptional_eight_lift_digit` | Exact canonical-digit equivalence for the exceptional transition from modulus 1260 to 10080. |
| R3.30 | `FourStepCounterexample.lean` | `four_step_counterexample_at_138` | Checks the explicit positive witness, its anchor-size inequalities, its target-size bound, divisibility at index 84, and failure at 85. It does not assert that 138 is the first failing target. |

In R3.27, `habc : Brocard.AbcBound` is an explicit theorem argument. It is not
introduced as an axiom. The theorem supplies an existential natural constant
for each `k`; it supplies no numerical abc constant, effective cutoff, or
uniform candidate-lifetime bound.

The complete factorial lift classification R3.29 is a separately reviewed
written assembly. The first-target minimality statement R3.31 rests on the
independent finite computations. Neither assertion is silently included in the
scope of these five Lean declarations.

## Axiom audit

The reusable audit source is
[`AuditRootTransport.lean`](../../lean/AuditRootTransport.lean). The captured
output and environment record are in
[`r3-targeted-lean-audit.txt`](../evidence/r3-targeted-lean-audit.txt).

R3.25, R3.26, R3.27 and R3.28 depend only on the project's accepted standard
axioms `propext`, `Classical.choice` and `Quot.sound`. R3.30 depends only on
`propext`. These lists include the transitive dependencies of the private
helpers used by each main theorem. The final targeted compilation and audit
command exited successfully with code 0.

## Standard reproduction

With the pinned Lean toolchain and package dependencies available, run from the
repository's `lean/` directory:

```sh
lake build Brocard.Models.AnchorSurvivorCertificate Brocard.Models.CompositeLiftDigit Brocard.Models.AbcRootHeight Brocard.Models.ExceptionalEightLiftDigit Brocard.Models.FourStepCounterexample
lake env lean AuditRootTransport.lean
```

For complete project integration, the corresponding commands are:

```sh
lake build
lake env lean Audit.lean
lake env lean AuditAll.lean
```

The second command group is a reproduction instruction for the separate
integration verification, not a description of what this targeted run did.

## Completed integration verification

The independent integration reviewer subsequently completed the full pinned
build and both project audits on 2026-12-09. The default build passed with
7,614 jobs. The generated audit found all 262 expected registered declarations,
with no missing declarations or nonstandard axiom dependencies. The all-project
audit covered 1,551 theorem declarations in 263 modules, including 377 private
declarations. It found no direct project axioms, and its complete transitive
axiom set was `propext`, `Quot.sound`, and `Classical.choice`.

All commands exited successfully, with no warnings or errors. The five new
modules were compiled individually before the complete default build; Lake
validated the reused traces of unchanged modules. The complete environment,
commands, output, and completion record are archived in
[`r3-lean-full-verification.txt`](../evidence/r3-lean-full-verification.txt).
