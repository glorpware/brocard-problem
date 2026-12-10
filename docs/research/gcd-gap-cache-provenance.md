# Reusing matching Lean build artifacts

On 2026-12-09, after the running Lake build had been interrupted and its
exit status collected, matching project artifacts were copied into this
task's private build directory. No files were copied while a build was running.
No source, trace hash, dependency hash, or compiled artifact was rewritten.

## Eligibility and checks

The cache came from
`/workspace/scratch/b029ff0a2823/a10-lake/build`, belonging to another
checkout of this same repository. Its `lean-toolchain`, `lake-manifest.json`,
and `lakefile.toml` were byte-identical to this checkout. All source files
shared by the two `lean/Brocard` trees were byte-identical: 257 modules.
Every transitive project import of these modules was also in that identical
set. The old cache contained all seven required artifacts for each module.

Every inspected trace identifies Lean 4.24.0, commit
`797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, with `autoImplicit=false`.
The Mathlib manifest pins revision
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. As an additional direct check,
the old and freshly compiled `.olean` and `.ilean` files for AbcFiniteness,
UpperHalfPrime, and FactorialNotPower were byte-identical; their dependency
and output hashes also agreed. Only source-path captions and build-log
paths differed.

## Copy procedure

The selection used source byte equality and closure under `Brocard.*`
imports. For each eligible module with an incomplete destination artifact
set, the following files were copied without alteration, preserving their
metadata:

- `lib/lean/<module>.olean`, `.ilean`, `.trace`, `.olean.hash`, `.ilean.hash`;
- `ir/<module>.c` and `.c.hash`.

Each copied file was checked for SHA-256 equality with its source. Complete
artifact sets already present in the destination were retained. The
generated `Brocard` root, audit files, five old-only A10 modules, and the
two new J8 modules were excluded. Stale setup files with absolute paths
were not copied.

The pinned Lake implementation (`Lake.Build.Common.checkHashUpToDate` and
`Module.recBuildLean`) recomputes input/dependency hashes before accepting
these saved traces. Path captions are not mixed into the dependency hash.
The original traces were retained, so any stale source or dependency hash
will cause a normal rebuild. This procedure does not force acceptance or
change the verifier's evidence requirements.

## Recorded counts

- Eligible source-identical modules: 257.
- Newly seeded modules: 240.
- Complete destination module sets retained: 17.
- Files copied: 1680; bytes copied: 66989139.
- SHA-256 of the sorted module-name/source-SHA-256 manifest: `73df3e74f3474de2b9fd14d80d1705bc63491eac8993b0f0d7d588a34fcc582c`.

This is build-cache provenance, not a fresh recompilation claim for every
unchanged module. The full registered-project verifier and axiom audits
are run subsequently and recorded separately in the verification report.
