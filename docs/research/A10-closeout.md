# A10 signed-square research — final handoff

Date: 2026-12-10. Branch: `research/unclaimed-direction-2026-12-10`.
Research phase closed; remaining mathematical questions are explicitly open.
The research was conducted on this branch. Its results entered `main` in the
[December 10 integration](branch-integration-2026-12-10.md).

## Scope and commit lineage

Base main: 560e24a4f789da5a76ce2b73696b039e8d1effcf.
The branch was first created at this exact base, before research changes.

| Research commit | Claims | Main proof note |
| --- | --- | --- |
| 8851218ff70263f0a51377f128e923369e724d71 | A10.51–59 | [Signed square windows](../../branches/A-signed-square-windows.md) |
| 720afd817136d2474ba674baee2d6fb9ab652590 | A10.60–72 | [Arbitrary-depth local calculus](../../branches/A-signed-shift-depth.md) |
| 3444647a2bd7ad6aac4d07c3a60e30c9e66bc2d5 | A10.73–86 | [Class-field, frontier and mass extension](../../branches/A-class-field-shift-obstructions.md) |

The closeout adds this consolidated record, navigation and the required
claim-ID marker in the A10.86 Lean docstring; no theorem statement or
computational output is changed.

The initial selection audit and subsequent scope change are documented in
[A10-branch-selection.json](A10-branch-selection.json) and
[A10-verification.md](A10-verification.md). The standalone lower-only
analytic argument was removed when the concurrent structural-obstruction
branch published A10.40–49. The final A10.51–86 range is distinct from
those claim IDs. Related work exists on other branches, especially
the local-square-capacity and prime-support-frameworks investigations.
Do not assume independent branches can be merged without resolving
shared registry/index/documentation edits. This branch makes no
changes to their remote refs.

## Mathematical handoff

- A10.51–59: signed local classification for 2 <= |c| < n under Dirichlet
  GRH (B3.15). Sharp starting indices for full local tests and prime-only
  tests; optimal fixed supplements 39200 (signed) and 288 (positive).
  Sufficiency for special shifts and necessity of the supplement sizes
  are unconditional. The analytic necessity/coverage arguments use GRH.
- A10.60–67: proposed exact local failure-depth formulas, local-density
  products, uniform density approximation, and the special-shift radius
  u <= n/3 for n >= 16. The unbounded-depth construction concerns
  unrestricted shifts at fixed n, not the earlier bounded window.
- A10.68–71: refined radical-sensitive GRH witness estimates and
  quadratic window; unconditional Linnik and large-sieve bounds;
  separate global radical constraints under ordinary abc.
- A10.73–76: written unconditional positive linear classification via
  ordinary ideal classes and principal-ideal Artin relations. It extends
  to odd positive c < 2n for n >= 16 and selected small-discriminant
  quadratic shifts. The negative analogue encounters infinite-place
  ramification; it leaves the exceptional prime family unresolved.
  This does not remove GRH from the fixed-supplement/prime-only
  conclusions of A10.56–58.
- A10.78–79: proposed second-order Wilson formula and common sharp
  subsequence of the two special-shift frontiers; finite cubic scan
  through n=100000. No full-limit theorem.
- A10.80–84: proposed forced factorial-block capacity for actual
  integer configurations; finite scan n=8..5000, u<=32; fixed-character
  mass asymptotic and 57 positive interval certificates with a negative
  control. The explicit n>=2^38 tail for u<=32 assumes Dirichlet GRH.
  The new capacity calculation does not cover the whole intermediate
  range 5001..2^38-1. Positive mass is not universal.
- A10.85: proposed unconditional sieve count O(sqrt(N) log(2N)^(2/3)).
  A count of locally admissible shifts is not a count of Brown solutions.
- A10.72 and A10.86: auxiliary algebraic Lean drafts, not formalizations
  of the analytic or p-adic arguments.

Local passage means existence of residues for every supported modulus,
not a common integer solution. The Brocard–Ramanujan conjecture remains
open. No priority or novelty claim is made.

## Final claim status

Exactly 36 additional claim nodes, A10.51–86:

| Evidence status | Count | IDs |
| --- | ---: | --- |
| published | 1 | A10.51 (the external analytic input) |
| derived | 4 | A10.52, 55, 56, 58 (prior independent AI referee passes) |
| computed | 8 | A10.54, 57, 63, 66, 77, 79, 81, 83 |
| heuristic | 23 | All other new claims, including four Lean drafts |
| formalized | 0 | None newly promoted |

The heuristic status of the later written proofs is deliberate:
independent hostile-referee review is required before derived status.
The two original referee reports are preserved:
[signed classification](../reviews/A10-chebotarev-fresh-referee.md)
and [optimal power basis](../reviews/A10-power-basis-review.md).
The project-wide build/audit criterion still applies to all four drafts,
including A10.53 and A10.59 with their earlier successful targeted builds.
The two later drafts A10.72 and A10.86 have not been compiled.

## Computation artifacts and final replay

All eight scripts and eight corresponding JSON outputs were read back from
the remote Git tree. Each pair is present and unchanged from its introducing
research commit. The Git blob IDs below refer to the complete stored bytes.

| Experiment | Script blob | Report blob | Fresh closeout replay |
| --- | --- | --- | --- |
| power-basis | 06af69514dd31831ae7102522bb872a7208eb171 | 88c249a0fe7abc2b9d13d7250e4efd4a53c6eded | Earlier recorded run retained |
| signed-windows | e3606f4e985d697fe0cc327c1ac6d592c254648a | 57bc17ffacd3fa6302579c29b9d0354fa9d4f7dd | Earlier recorded run retained |
| local-depth | 05a6c16721cba1e0bae1d09904ec40061fd6b3f3 | 9411d94a64d721de98d83d995939be87c7628aca | Earlier recorded run retained |
| special-frontier | acb4491cd1bfff5d84975544a090930dcbb9aa28 | b0ddf26bfe55578855761747a211107209da8a3b | Earlier recorded run retained |
| raw-witness | 33d0303d5481c660a87dc2719468bcc5b5565d8e | 2c22bbca9cda75372121611360e8cc59bd24d686 | Byte-for-byte PASS |
| frontier-cubic | ae9f7d1f148667cc7a1de38f002c1b1014ac5422 | 362286b4d789c32bce57451eb60178f9cc3d709a | Byte-for-byte PASS |
| mass | 9e61d314542660f8d053b2c50e459d4357ef3a12 | 5b5fc2a011105d85660ca4b28fd84cc383dee028 | Byte-for-byte PASS |
| mass-constants | c206479ae774ecbbc5d65b10a63e0d7c8cece8b3 | b191b46303ccffa23e87e4b785c3f8401ee7c86f | Byte-for-byte PASS |

The last four scripts were recovered from this continuation's local
research directory. All four local script and report Git hashes matched
the remote tree. They compiled with Python 3.13.5 and were re-executed
using the complete recorded ranges. All four fresh outputs matched the
original JSON files using cmp. No new output files need to be committed.
The earlier four scripts were not re-executed in this closeout; their
prior runs and immutable source/output pairs are preserved.

Reproduction from a full checkout, without overwriting committed reports:

```sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 scripts/arithmetic/a10_power_basis.py --output "$tmp/A10-power-basis.json"
python3 scripts/arithmetic/a10_signed_windows.py --output "$tmp/A10-signed-windows.json"
python3 scripts/arithmetic/a10_local_depth.py --output "$tmp/A10-local-depth.json"
python3 scripts/arithmetic/a10_special_frontier.py --through 5000 --output "$tmp/A10-special-frontier.json"
python3 scripts/arithmetic/a10_raw_witness.py --through 500000 --prime-cap 512 --output "$tmp/A10-raw-witness.json"
python3 scripts/arithmetic/a10_frontier_cubic.py --through 100000 --t-cap 512 --edge-prime 10000 --output "$tmp/A10-frontier-cubic.json"
python3 scripts/arithmetic/a10_mass.py --through 5000 --u-through 32 --output "$tmp/A10-mass.json"
python3 scripts/arithmetic/a10_mass_constants.py --u-through 32 --periods 32 --prime-cutoff 4096 --output "$tmp/A10-mass-constants.json"
for file in "$tmp"/A10-*.json; do
  cmp "$file" "docs/data/$(basename "$file")"
done
```

Earlier detailed records:
[initial verification](A10-verification.md),
[depth continuation](A10-depth-continuation-verification.md),
[class-field continuation](A10-class-field-continuation-verification.md).

## Closeout consistency audit and limitations

A read-only connector-based audit of the complete nontruncated remote
tree at 3444647a checked all 848 claim rows, 79 computation rows,
789 dependency rows, 208 review rows and 655 source rows. Claim and
evidence primary keys, references, parent IDs, status evidence, and
registered branch/Lean paths were consistent. The index and Lean
root/audit files were reconstructed from the dump using the repository's
ordering rules and matched byte for byte. All digest names and size
limits, depth-at-most-two digest status entries, and Lean file ownership
were checked. The 36 new proof sections and 12 relevant node digests
were checked for required labels/headers. The four new Lean files
contained the registered declaration names and no sorry in the
comment-stripped text. One documentation issue was found: the
ShiftNeighborNorm.lean header did not name Claim A10.86. The closeout
corrects that marker without changing its theorem or proof.

This is a scoped static audit, not an execution of scripts/check.py
against a full local checkout. Direct Git authentication/checkout is
unavailable here because github.com cannot be resolved from the
runtime; the authenticated GitHub connector provides remote read/write
access. The prior workspace and its parent rules are not mounted.
The pinned Lean toolchain and independent subagent capability are not
available. No full repository pytest run, new Lean compilation,
complete axiom audit, or independent new referee pass is claimed.
No earlier reported successful verification is represented as a
verification of this final revision. The original full-build blocker
(exit 137 in an unchanged module) remains documented in
[A10-verification.md](A10-verification.md).

The full project gates remain to be run in a complete checkout:
```sh
python3 scripts/restore_db.py
uv sync --frozen
python3 -I scripts/check.py
uv run pytest -q
uv run ruff check scripts/arithmetic/a10_*.py
uv run ruff format --check scripts/arithmetic/a10_*.py
uv run mypy scripts/arithmetic/a10_*.py
uv run claims lean-verify
(cd lean && lake env lean AuditAll.lean)
```
Only promote claims after satisfying the evidence rules.

## Integration priorities

1. Review A10.74–76 first: the class-field ramification, principal
   ideal relations and factorial stability hypotheses; explicitly
   preserve the distinction between real and imaginary extensions.
2. Review A10.60–69, especially the dyadic loss of one bit, singular
   depth and fixed-vs-moving-window density quantifiers.
3. Review A10.78 and A10.80–85, including the interval error bounds,
   the effective GRH tail and the distinction between factorial
   capacity and actual integer solutions.
4. Run the complete pinned Lean and Python verification gates. Resolve
   the common-file merge conflicts with other research branches without
   reusing claim IDs or changing historical evidence statuses.
5. Subsequent research (not a condition of archival closeout):
   unconditional closure of the exceptional negative window,
   asymptotics of the two special-shift frontiers, and the mass-sign
   distribution and finite-gap reduction.

This exploration is finalized as an archived research branch with
reproducible evidence and explicit limitations, not as a solution of
the underlying conjecture.
