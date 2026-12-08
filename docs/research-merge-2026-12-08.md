# Research merge review — 2026-12-08

The owner requested review and consolidation of all research branches into main.
This merge preserves all research commits, without squashing, deleting branches or
extending any computational search.

## Scope

- Previous main: `5758b1e76185008489a42a60c3e6514b4217c06a`.
- E1 explicit abc classification and coupled binary forms:
  `073d6d49c3f56f76bd5374619e9282ff9e1842a3`.
- J7 generalized integer shifts: `23209bf646c2d3f0a1f778d701b48412661f7235`.

The two outstanding research branches form a linear chain of three commits
above the previous main, with 40 changed paths. The other six research branch
tips were already ancestors of main. The separate `paper-digests` branch is
not a research branch and retains its independent literature-digest workflow.

## Mathematical review

The review covered the new E1.11–E1.21, J2.4, and J7.1–J7.6 statements,
their proofs, and the distinctions among their evidence statuses.

- E1.11–E1.16 retain their previously recorded Lean verification. A bound on
  the numerical abc constant is an additional hypothesis, not a consequence
  of ordinary abc. E1.17 remains a finite computation.
- E1.18–E1.21 retain written-proof status. Granville (1998), Theorem 5
  (p. 994), and Darmon–Granville (1995), Proposition 2.1 (p. 523), were
  rechecked in their original sources. The hypotheses on fixed forms,
  primitive coordinates, simple roots and exponents are maintained.
  The elliptic-curve construction does not use abc for existence; its
  height restriction does.
- J2.4 is unconditional. J7.1–J7.6 use the normalized coprime abc triple,
  keep its gcd and prime-support restrictions, and distinguish fixed
  from growing exponents. The unrestricted exponent k=1 and signed
  unit-base exceptions must not be included in the nontrivial finiteness
  assertions. The asymptotic thresholds are not claimed effective.
- No invalid inference was identified in this review. This is AI review,
  not a human referee report or a new kernel verification of the full
  written proofs. No status was promoted during the merge.

## Structural checks

The committed SQL records were parsed and checked independently against the
repository's documented rules. The 669 claims have 257 registered Lean files
and declarations, 255 of which have `formalized` status. The generated index,
Lean import root and Lean axiom-audit file matched independent regeneration
exactly. All registered proof and branch files exist; no library Lean file
is unowned. The 46 required statement/proof translations in the four changed
branch notes were checked for their required sections and labels. Changed
AI digests satisfy the size and status-header restrictions. No `sorry`,
`admit`, `axiom`, `native_decide` or `unsafe` token occurs in the eight new
Lean files after removal of comments. These are structural checks, not a
substitute for running the project's checker or the Lean kernel.

## Build scope and reproduction

The earlier explicit-abc commit `41002b2863ad2007125bbd0bd86e1f217783f03a`
has a recorded clean Lean 4.24.0 build, full axiom audit (1,536 theorem
declarations, standard axioms only) and 71 passing Python tests. The
subsequent standalone files `FactorialPencilIdentities.lean` and
`ShiftValuationBands.lean` have recorded standalone Lean checks; they are
not imported by the registry-generated Brocard root and do not establish
the complete research arguments.

A new build and test-suite run were not performed during this merge:
the current execution environment has no Lean installation and cannot
clone the repository or obtain the pinned Mathlib; no push CI run or
status was available for the reviewed J7 commit. No experimental factorial
range test was run.

To repeat full verification on a checkout with the pinned toolchain and
Mathlib installed, use the repository's existing setup instructions, then:

```sh
python3 scripts/restore_db.py
python3 -I scripts/check.py
uv run pytest
uv run claims lean-verify
cd lean
lake env lean AuditAll.lean
lake env lean FactorialPencilIdentities.lean
lake env lean ShiftValuationBands.lean
```

Ordinary integer abc remains the standing research assumption, with
`habc : Brocard.AbcBound` explicit in formal statements. This merge does
not settle the exact Brocard classification under ordinary abc alone.
