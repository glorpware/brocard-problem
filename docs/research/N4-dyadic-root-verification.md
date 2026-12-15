# N4 dyadic root and syndrome continuation: verification and handoff

This handoff records the research branch at its published tip. The [evening integration review](evening-integration-2026-12-10.md) gives the subsequent proof reviews, build results and corrections.

Date: 2026-12-10. Branch research/n4-factor-assignment-obstruction.
Starting head: e661c5d7a45f4f5f4861faaabddb59fe6e8ce44e. No writes targeted main.

[Rebuild the exact archived reports](../computations/README.md) using the checked headers and the row generators. The ranges below describe the original runs.

## Evidence scope

N4.58–N4.63 have complete written proof candidates, retained as heuristic
pending an independent hostile-referee review. N4.64 and N4.65 are computed.
N4.66 is a scalar Lean source draft; no proof of the complete modular-root
theorem or growing-depth theorem has been machine checked. No abc or GRH.
N4.61 uses the elementary Mertens estimate (Axler 2024, printed page 5,
equations 18 and 19; source text and rendered page inspected) and an
averaged valuation envelope uniform in growing power-of-two depth.
N4.62 alone uses N4.51's still-unreviewed density law.

## Exact checks executed

Complete first-level signed-core audit executed in the available V8
JavaScript environment in six batches 4–3000, 3001–5000, 5001–6500,
6501–7000, 7001–7500, 7501–8000. An attempted 6501–8000 run timed out;
the three smaller replacements all completed, with full coverage verified.
The initial version of the script was then extended with quartic rescue
and rerun at each of the 43 first-depth ineligible indices above 7; all
common row fields were reproduced exactly. The final script incorporates
that extension. Full projected and full reversed-coordinate solvers
agree on every signed core (9022). Diagonal/valuation constructions are
independently checked. Newton-Hensel and bit-lift/known-root methods
agree on every eligible root reconstruction; all ordinary-prefix
survivors contained in dyadic survivors when eligible; exact gap sets
agree with ordinary CRT and the integer square test for every index.
Direct subset controls through 50, 8340 eligible synthetic root cases,
and sharpness/counterexamples checked. The 43 rescue indices have 51
parent cores, 44 children and 43 trivial dyadic completions, no Brown pair.

The third syndrome audit was executed in four batches 4–3000,
3001–5500, 5501–7000, 7001–8000. Every retained row satisfied the
row-sum identity; the character-only kernel and signature fibers
agree on all signed counts and noncanonical counts with the dual
complete scan. All 2997 previous complete CRT rows and 7997 previous
free-mass rows were cross-checked as described in the chapter.

Node 22+ wrapper reproduction (no npm dependencies):
```sh
node scripts/side/n4_dyadic_root_audit.mjs 4 3000
node scripts/side/n4_dyadic_root_audit.mjs 3001 5000
node scripts/side/n4_dyadic_root_audit.mjs 5001 6500
node scripts/side/n4_dyadic_root_audit.mjs 6501 7000
node scripts/side/n4_dyadic_root_audit.mjs 7001 7500
node scripts/side/n4_dyadic_root_audit.mjs 7501 8000
node scripts/side/n4_core_syndrome_audit.mjs 4 3000
node scripts/side/n4_core_syndrome_audit.mjs 3001 5500
node scripts/side/n4_core_syndrome_audit.mjs 5501 7000
node scripts/side/n4_core_syndrome_audit.mjs 7001 8000
```
The report JSON is the aggregate of the executed function outputs,
not a raw single Node CLI output. The Node CLI wrapper itself was
not executed here. The optional fourth command-line token after the
script's two range arguments is a comma-separated selection (third
script argument) for targeted rescues. All integer decisions are exact
(BigInt for large quantities, bounded exact Number integers for small
prime operations). There is an explicit nullity guard at 16 in the
finite code; it never triggers in the audited ranges. It is not a
mathematical bound on general nullity.

## Artifact blob identifiers

| Artifact | Git blob SHA |
| --- | --- |
| Manuscript | 82a697ba2fbcf4c44ad0d976dfeaa3cd68953c3f |
| Root audit script | 6a896bed8e35f0d8ebc64c429858122bb3f6bddb |
| Root audit report | ce39d6502089f111ccd34d99f7403c8c52ba8a74 |
| Syndrome script | 1a9ab6468fc6a406d3e02d847bca93e610def21a |
| Syndrome report | ff2b36375557fc487185dc67c58c1fc705d28908 |
| Lean draft | 53c22e4b68e224c41a46500e11702d450d873830 |
| claims.sql | 1d0cd09f3ffc8c5b4462bb5d64e4611d5ad569fe |
| INDEX.md | ca1a423095fd7b4d2d46e7e634fd2d17784bd057 |
| lean/Brocard.lean | 0e16802461eae54faa9f08b8649d1a4517894fff |
| lean/Audit.lean | 3c6c0ace4ae97b17a7cf344ad5bd5d38cd67af18 |

The SQL registry additions were parsed and round-tripped, and every
dependency endpoint checked. The three old generated views were
reproduced byte for byte using the repository renderer's exact format
and ordering rules before generating the new views. The full SQLite
checker, full pytest suite, pinned Lean build and axiom gate were not run:
no complete local repository checkout or pinned Lean installation was
available. Workspace-level AGENTS/rules files were unavailable. Independent
subagents were unavailable in this run; no self-review is reported as
a hostile referee pass. No general improvement to direct square-testing
complexity is asserted.

## Next target

Prove quantitative bounds on the character-only nullity and on
membership of the 2-character column in the projected column space
at odd dyadic exponent. The finite threshold 475 is not a theoretical
cutoff. Explore row-rich rectangular matrices, local signature
distribution, and kernel conductor separation, rather than assuming
the observed rank persists. The dyadic root terminal method can be
used at any depth meeting its exact size inequality.
