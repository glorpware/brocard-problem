# Guide to the research sources

[Summary](../../README.md) · [Results by topic](../research-results.md) · [Claim index](../../INDEX.md)

The project stores proofs in `branches/` and evidence in `docs/`. A Git branch
name in a handoff identifies where a study originated. Use the commit below
to recover the source as reviewed, including the original claim numbers and
file hashes. For example, `git show 94423c2:branches/C-brown-index-count.md`
retrieves the original projective manuscript. Current IDs and evidence levels
come from `claims.sql`.

## Six branches from 14 December

The [integration guide](2026-12-15-six-branches.md) maps the five papers
and three sets of structural drafts to their source commits and permanent
claim numbers. The original texts are available at the six non-first
parents of `c6084ec`. The current texts include review corrections and
links to the follow-ups. All Lean work in this batch is uncompiled.

## Ten PRO investigations

Read the [assessment by claim](2026-12-12-pro-integration.md) and
[version comparison](2026-12-12-pro-sources.md) together. The latter
links all eight PRs, identifies the two continuations delivered without
branches and explains the corrections and exact replay. The local
intake commit has identifier
`808ce3280b6447815dfa521cd52e74b43baebefd`. Its first parent is PRO-13.
The next ten parents preserve one reviewed tip per investigation,
including the earlier checkpoints for 04 and 05. The twenty delivered
manuscripts and ten private exports are distinct from the earlier
39-file collection below. No private chat was added to the repository.

## Parallel counting arguments

Start with [C5.17](../../branches/C-brown-index-count.md), the Lean proof
for all Brown indices. The other manuscripts study variants, constants and
limits of the argument. They count overlapping sets of indices. Their bounds
cannot be multiplied as independent probabilities.

| Source tip | Current IDs | Brown manuscript | Polynomial manuscript |
| --- | --- | --- | --- |
| `22453f2` | C5.9–19 | [Lean count](../../branches/C-brown-index-count.md) | [Determinant proof](../../branches/C-polynomial-factorial-count.md) |
| `408dfb8` | C6, C6.1–9 | [Fourier packing](../../branches/C-brown-index-count-fourier.md) | [Multiplicity](../../branches/C-polynomial-factorial-count-fourier.md) |
| `94423c2` | Original C6 and C6.1–5 → C8 and C8.1–5. C7 unchanged | [Scalar limits](../../branches/C-brown-index-count-r2.md) | [Projective counts](../../branches/C-polynomial-factorial-count-r2.md) |
| `9965e52` | C5.40–49 | [Modular tests](../../branches/C-brown-index-count-r3.md) | [Fixed polynomials](../../branches/C-polynomial-factorial-count-r3.md) |
| `749b267` | Original C6 and C6.1–6 → C9 and C9.1–6 | [Local conditions](../../branches/C-brown-index-count-r4.md) | [Repeated roots](../../branches/C-polynomial-factorial-count-r4.md) |
| `ff6b3e7` | C5.20–25 | [Symmetric windows](../../branches/C-brown-index-count-reviewed.md) | [Stable valuations](../../branches/C-polynomial-factorial-count-reviewed.md) |

The first five tips used the same two manuscript filenames. Only the first
retains those names. The files `FactorialPairGcdR2.lean`, `FactorialPairGcdR3.lean`
and `FactorialPairGcdR4.lean` preserve three additional versions of
`FactorialPairGcd.lean`. The last tip's `WeightedSignPacking.lean` now has
the suffix `Energy`. The projective study's C6-prefixed notes and data now
start with C8. Its arithmetic verifier is `verify_c8_brown_packing.py`.
The r4 synthetic script is `brown_packing_synthetic_r4.py`. JSON receipts
retain original names and hashes.

## Other studies

| Tip | Where to read | Scope |
| --- | --- | --- |
| `c31cb1a` | [R3.60–66](../../branches/R-binary-contraction.md) | Certificate rank and interval length |
| `06bb75b` | [W1](../../branches/W-shifted-factorial-independence.md) | Prime overlap in short factorial windows |
| `22453f2` | [P2.2](../../branches/P-problem.md), [R4](../../branches/R-factorial-pell-surfaces.md) | Search arithmetic, Pell surfaces, adjacent pairs and norms |
| `2e75bd0` | [R1.35–41](../../branches/R-grh-shift-rank.md) | Conditional rank bounds and signed heights |
| `0a991b3` | [A10.97–117](../../branches/A-effective-signed-witnesses.md) | Effective witnesses with a possible exception, upper strip and residue tests |
| `3d31776` | [H5](H5-final-handoff.md) | Gap packing and capacity limits |
| `fc2a298` | [E7](E7-final-handoff.md) | Odd isogenies and cubic fields |
| `54a2b3a` | [E3](../../branches/E-frey-two-isogeny-optimality.md) | Rational 2-isogeny maximum and towers |
| `571a24c` | [T6](T6-final-handoff.md) | Moving prime support |
| `afb6f00` | [D3.26–39](../../branches/D-pade-triple-cutoff.md) | Explicit triple cutoff, power classes and scalar margins |
| `b396a15` | [A6.64–79](A6-conductor-final-closeout.md) | Pell dilation and conductor profiles |
| `faf86a7` | [T1.24–26](../../branches/T-prime-power-single-depth.md), [W4.2–17](../../branches/W-low-height-factorial-packing.md) | Prime-power neighbors, sparse support and multipliers |

The pending W4 SQL packets and A10 registration notes are evidence of the
original submissions. The index now includes W4.6–17 and A10.105–117.
Their unreviewed deductions remain heuristic. The finite comparisons have
separate records. The A10 review snapshot's Pollack reference points to
[the witness argument](../../branches/A-pollack-witnesses.md).
E3.36 moved from `lean/FreyOddNeutralityDraft.lean` into
[the Lean library](../../lean/Brocard/Geometry/FreyOddNeutrality.lean).

The verification tools come from `e785822`, and the [research pack](../computations/README.md#research-context-pack)
uses the generator from `09dd957` with the current registry. Six disconnected
local tips have identical trees in the previous main history. The pairs are
`631fb35/6d15709` (papers), `4e1fd04/560e24a` (local main), `da68938/56b22c9`
(A6), `a814878/a69d115` (A8), `f6d8aa8/25026c7` (B8) and `ea7dd72/1a332cd` (C5).
The merged history preserves both sides without restoring superseded code.

## Evidence from the 39 supplied files

The private dataset `2026-12-11-brocard` contains a file-by-file topic map,
original bytes, SHA-256 checksums and a manifest for all 16 ZIP members.
The 27 ChatGPT exports comprise 14 earlier discussions and the 13 remote
studies mapped above. The other 12 files comprise four July conversation
files, two reports with their two ZIP packages, a C++ scanner and its output,
a plot, and the U3 certificate table.

- The [discussion review](discussion-evidence-2026-12-10.md) maps the July
  proposal and December follow-ups to the corrected local counterexamples,
  allocation constraints, prime-valuation scans and literature leads.
  [The evening review](evening-integration-2026-12-10.md) covers the four later
  exports, including the truncated N4 discussion.
- [The scan and figure](shifted-factorial-primes-2026-12-10/README.md)
  concern prime incidences and depth. A repeated prime factor does not
  imply a square. The [local-square package](local-square-capacity-attachments/attachment_audit.md)
  explains why passing every test in a bounded window can still fail.
- Both [U3 verifiers](U-closeout.md) accepted the supplied CSV with SHA-256
  `ca5e9b1e229c3e735961cde1f39db4e39436fb04e7f60fbebad84cc017b4a5c1`.
  Run `python3 scripts/modular/u_verify_archive.py certificates.csv` and
  `python3 scripts/modular/u3_verify.py certificates.csv` with the file path
  substituted. The largest selected radius was 180 at index 158315.

## Reproducing the checks

Use the [setup commands](../../README.md#tools) with Python 3.14.6 and Lean
4.24.0. Run `python3 scripts/fable/build_pack.py --check` after rebuilding the
working database. Use `uv run pytest -m 'not network and not gui'` to include
the C++ sieve check. The merged registry has 1,516 claims and 1,831 direct
dependencies. The pinned build and standard-axiom audit cover 361 registered
declarations. Only 331 claims carry formalized status. Some declarations
prove a supporting identity or state a conjecture.

The Python files have been formatted and typed. Recorded source hashes apply
to the originals at their cited revisions. Comparisons used unchanged inputs
and checked mathematical output separately from source digests, timing and
environment metadata. The replays include the A10 and W4 finite reports,
Brown packing checks, the Padé Hasse checks and the Frey catalogue. The full
native p-adic runs and the full moving-prime order census were not repeated.
A passing replay confirms the specified finite comparison. It does not certify
a general proof or supply human review.
