# M4 research review, 9 December 2026

Branch: `research/M4-smooth-base-classification`.
Starting commit: `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`.

This is the first-round record, published at commit `dee8253`. The
[final-round extension](research-review-M4-final-2026-12-09.md) records the
subsequent unrestricted-base results and expanded audit. Counts below retain
the initial verification scope; the current `AuditM4.lean` includes both rounds.

The investigation covers positive common shifts of two factorials to powers of
the same integer base, with particular attention to bounded prime support.
The mathematical notes, programs and Lean source were written by AI agents.
The independent reviews below were also by AI agents; no human verification
is claimed.

## Research and review responsibilities

- The primary agent wrote the included-support enumeration, integrated the
  claim registry and prose, and independently checked the mathematical
  arguments and source statements.
- The independent computation agent wrote the omitted-support/primitive-base
  enumeration without importing the primary algorithm. It then served as
  hostile referee for the primary implementation and the theory notes.
- The theory agent found and read the primary literature, wrote
  `docs/m4-theory-notes.md`, and separately reviewed both computational
  implementations.
- The Lean agent wrote the new formal statements and proof source, and
  prepared the pinned toolchain and Mathlib environment for compilation.

No branch other than the reserved research branch is part of this change.

## Written mathematical review: passed

The independent referee reviewed the complete theory-note snapshot with SHA-256
`ea259f4984a47ed4ba56342664692a308a8ea89af840820b8faf5011378b0f05`.
Its conclusions were:

1. **Unitary-divisor reduction and canonical bases.** The proof is necessary
   and sufficient, includes first exponent one and nonprimitive bases, retains
   the essential edge case `Q=D`, and counts multiple descriptions of one
   shift only once. The empty support cannot satisfy `Q>F>=1`.
2. **Exact finite bounds.** The prime-to-support factor divides `b^d-1` and
   is strictly below `R-1`. The monotone tail certificate remains valid when
   its threshold is met with equality. Both implementation caps are valid.
3. **Analytic support bounds.** The integral lower bound for `log(n!)`,
   Legendre upper bounds, and the Rosser–Schoenfeld correction series have
   the required signs. The threshold in the asymptotic result depends on
   epsilon and is uniform in all solutions thereafter. The inversion and the
   short-gap corollary preserve this quantifier order.
4. **Conditional uniqueness.** Distinct shifts yield distinct upper powers,
   satisfying the nondegeneracy hypothesis of Bugeaud–Luca Theorem 6.1.
   Finitely many exceptional differences imply a single eventual upper-index
   cutoff, uniformly in the lower index. No numerical cutoff is supplied.

During review the wording of the unitary-divisor equivalence was tightened to
bind the shift explicitly as `p=Q-F`. The tail proof was sharpened to the actual
primary cap `(N+T-1)^T`. The final snapshot above includes both corrections.
The referee independently inspected the relevant statements in
Dubickas–Sha, Bugeaud–Luca, and Rosser–Schoenfeld.

This establishes `derived` status for M4.13, M4.15, M4.16 and M4.17. The last
of these is an attributed specialization and reconstruction of the published
primitive-base method. The abc dependency is confined to M4.16.

## Independent computation: passed

The two implementations differ in all three principal steps:

| Step | Primary | Independent |
| --- | --- | --- |
| Factorial valuations | Legendre sums | Incrementally strip each successive integer |
| Support enumeration | Recursively include full blocks, prune by exact suffix product | Iteratively enumerate omitted blocks below an exact product ceiling |
| Common-base test | Every divisor of the valuation gcd; exact repeated division by the reconstructed base | Primitive root; exponent fixed by one prime valuation, then whole-power equality; reconstruct all alternate bases |

Both use integer arithmetic throughout. No floating-point sieve or arbitrary
ceiling on the base, shift, or exponents is used. The tail certificates have
different bounds, providing an additional check of the cutoffs.

For `P=100,200,500`, the final tuples agree, and the complete surviving
support transcripts have matching counts and SHA-256 digests. The common transcript contains sorted ASCII rows `n,t,Q\n` and is
hashed incrementally. The complete compact outputs, exact tail integers and
transcript hashes are in `docs/certificates/M4-smooth-bases.json`.

The P500 independent run visits 2,097,297 index pairs and checks 984,894
admissible supports. Its final implementation completed in approximately
159 seconds with peak resident memory 62,668 KiB. An initial version retained
the full transcript in memory; streaming the checksums reduced that memory
cost while preserving both checksum encodings. A complete P500 replay of the
final version produced exactly the same JSON record.

The theory agent's separate review of both programs also passed. It checked
the included-support suffix bound, the strict omission limit `(Qall-1)//F`,
full prime-power blocks, both tail inequalities, and all exponent descriptions.
The independent referee additionally compared full transcripts for every
`P=2,...,20` and checked the primary subset recursion against exhaustive subsets
at every threshold from 1 through 2520 for the blocks 8, 9, 5 and 7.

M4.9 is restored to `computed`; M4.14 records the extension to 500-smooth
bases. The latter is not a Lean certificate for the full enumeration.

## Formal verification

The new proof sources are M4.10 (`M4UnitaryReduction.lean`), M4.11
(`M4SupportRecovery.lean`) and M4.12 (`M4ThreeSmoothPairs.lean`). The full
classification theorem for prime support `{2,3}` has no bound on its initial
base, shift or exponents. The other two formal statements give structural
identities used by the enumeration.

The pinned environment is Lean 4.24.0 and Mathlib commit
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The inherited workspace rule files
named by `AGENTS.md` are absent in this execution environment; the checked-in
research and evidence rules were followed.

All three target modules compiled successfully with this pinned environment;
the final target build completed 1056 jobs with no warnings. The private
`three_smooth_witnesses` theorem also checks all six factorial equalities for
the three solution tuples. The new claims M4.10–M4.12 have `formalized` status
on the basis of that compilation and the audit below.

`lean/AuditM4.lean` audits every theorem and axiom declaration in the complete
imported project dependency closure, including private and generated proof
declarations. It also reports the three public declarations separately.
The recorded output is `docs/certificates/M4-lean-audit.txt`:

```text
projectModules=11
theoremOrAxiomDeclarations=276
privateDeclarations=18
directProjectAxioms=[]
transitiveAxioms=[propext, Quot.sound, Classical.choice]
```

All three public theorems separately have only these standard axioms. No new
axiom, `sorry`, or `native_decide` was introduced. The primary agent replayed
the scoped audit successfully after the Lean agent's independent run.

This is targeted verification of all new formal statements and their complete
project dependency closure. **A full repository rebuild was attempted but did
not complete within the 180-second diagnostic run; the full `AuditAll.lean`
was therefore not repeated.** Existing unrelated theorem states retain their
previous recorded verification. No full-project build success is claimed.

Loading the blanket `Mathlib` import was excessively slow in this environment.
The imports in eight existing files in the M4 dependency closure were narrowed
to the modules they use: `DifferenceIdentity`, `DifferenceValuation`,
`PrimeInMultiplier`, `CoprimeDivisorBound`, `IndexSpan`, `SmoothBaseCutoff`,
`FactorialIndexCap`, and `ValuationLock`. Their theorem statements and proof
bodies are unchanged, and all eight compiled in the successful target build.

All 83 Python tests passed with the pinned Python 3.14.6 environment. Ruff
passed, mypy passed on 71 source files, and the project consistency check passed
with zero errors and zero warnings. The new computation code was also checked
against small exhaustive cases and the two independent full transcripts.

## Reproduction

```sh
python3 scripts/restore_db.py
uv sync --frozen
uv run python scripts/distances/smooth_pairs.py --prime-bound 100
uv run python scripts/distances/smooth_pairs_independent.py --prime-bound 100
uv run python scripts/distances/smooth_pairs.py --prime-bound 500
uv run python scripts/distances/smooth_pairs_independent.py --prime-bound 500
uv run pytest
uv run ruff check
uv run mypy
python3 -I scripts/check.py
cd lean
lake build Brocard.Distances.M4UnitaryReduction \
  Brocard.Distances.M4SupportRecovery Brocard.Distances.M4ThreeSmoothPairs
lake env lean AuditM4.lean
```

In an existing checkout, the restore step is unnecessary if its working
`claims.sqlite3` already exists. The `lake` binary must belong to the pinned
toolchain. For a separate full-project check, run `lake build`,
`lake env lean Audit.lean`, and `lake env lean AuditAll.lean`; these additional
full-project checks are not reported as completed in this review.

## Interpretation

The mathematical conclusions, evidence status and limitations are stated in
`branches/M-smooth-base-classification.md`. The computation bounds prime
support rather than base magnitude. The general algorithm is credited to
Dubickas–Sha, not claimed as new. Positive shifts are essential to the finite
factorial bounds. The asymptotic estimates are necessary conditions, and the
abc theorem is an eventual uniqueness statement, with no numerical cutoff or
existence conclusion. None of these proves the Brocard–Ramanujan conjecture.
