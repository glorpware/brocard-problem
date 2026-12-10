# R3 binary interval certificates: evidence and handoff

Date: 2026-12-10. Branch: `research/r3-binary-interval-certificates`.
Base commit: `fbbc55d9492c906d889f8704c818c675826cd9e4`.

## Result and verified scope

A binary-aware support certificate succeeds on a lattice where excluding all
short vectors is mathematically impossible. For interval **50–64**, cutoff 17,
and the largest admissible power-of-two scale $T=2^{16}$, a nonbinary lattice
vector has squared norm **11**, below the old budget **22**, while all seven
binary dual-support intervals lie strictly in $(-65536,65536)$. Their largest
absolute endpoint is **51920**. Both old verifiers are inconclusive; both new
verifiers accept the binary certificate.

Keeping the exact signed rounding errors extends the same fixed prefix to
**50–66**, at its largest allowed scale $2^{10}$. An independent enumeration
of its 128 unitary splits shows that **66 is the exact largest endpoint this
modulus can exclude**. Endpoint 67 has an admissible prefix assignment and is
correctly retained. This is a prefix-root statement, not an assertion that 67
is a Brocard solution.

Twelve consecutive members of an explicitly defined recurrence certify
**50–167**, a union of 118 indices. The original **100001–110000** interval is
reverified as a positive control. These computations do not extend the known
global search range and do not prove a uniform recurring family.

The proof, coordinate distinctions, exact endpoint calculations, recurrence and
limitations are in [the branch note](../../branches/R-binary-interval-certificates.md).
The new claim IDs are **R3.40–R3.43**. Earlier R3 records, including the existing
R3.25–R3.39 root-transport work, are preserved.

## Files and trust boundary

| File | Role |
|---|---|
| `scripts/arithmetic/prefix_binary_certificate.py` | Primary exact verifier; triangular fraction-free inverse; Legendre prime powers |
| `scripts/arithmetic/prefix_binary_independent.py` | Independent verifier; imports no project code; full fraction-free Gauss–Jordan inverse; counts prime factors across the factorial |
| `scripts/arithmetic/generate_binary_prefix.py` | Deterministic standard-library exact-rational LLL discovery; publishes only a verified basis |
| `scripts/arithmetic/check_binary_prefix_controls.py` | Independent unitary-split oracle, original-method comparison, surviving assignments, damaged inputs, regeneration and optional large positive control |
| `docs/data/r3-binary-basis-50-64.json` | Main coarse-box certificate, seven dimensions |
| `docs/data/r3-binary-basis-50-66.json` | Signed-support certificate, seven dimensions |
| `docs/data/r3-binary-basis-50-67.json` | Deliberately inconclusive admissible-assignment control |
| `docs/data/r3-binary-family/` | Twelve recurring-family matrices |
| `docs/data/r3-binary-validation.json` | Complete recorded finite evidence, timings and diagnostics |
| `lean/Brocard/Arithmetic/BinaryIntervalCertificate.lean` | Unbuilt scalar arithmetic draft; no complete formalized interval certificate |

The JSON matrices are untrusted inputs. Each verifier reconstructs the factorial
blocks, height and weights, checks row membership and full covolume, and checks
the exact inverse multiplication before accepting strict support inequalities.
Discovery and LLL correctness are outside the trust boundary. The verifiers
enumerate **zero assignment masks**. The small oracle enumerates masks only as
independent validation, with an explicit limit of sixteen blocks.

## Reproduction

Run from the repository root. Every research script below uses only the Python
standard library. No optional package needs installation.

```sh
# Main separation: old all-vector conditions both fail at these same parameters.
python3 -I scripts/arithmetic/prefix_binary_certificate.py --mode box
python3 -I scripts/arithmetic/prefix_binary_independent.py \
  docs/data/r3-binary-basis-50-64.json --mode box

# Signed rounding reaches the exact final possible endpoint for M(50,17).
python3 -I scripts/arithmetic/prefix_binary_certificate.py \
  docs/data/r3-binary-basis-50-66.json --mode signed
python3 -I scripts/arithmetic/prefix_binary_independent.py \
  docs/data/r3-binary-basis-50-66.json --mode signed

# This command must reject as inconclusive: a valid prefix assignment survives.
python3 -I scripts/arithmetic/prefix_binary_certificate.py \
  docs/data/r3-binary-basis-50-67.json

# Regenerate the main basis; omitting --bits selects the maximum admissible scale.
python3 -I scripts/arithmetic/generate_binary_prefix.py \
  --first 50 --last 64 --prime-cutoff 17 --output /tmp/r3-binary-50-64.json
python3 -I scripts/arithmetic/prefix_binary_independent.py /tmp/r3-binary-50-64.json

# Complete reproduction, including all controls and the original interval.
python3 -I scripts/arithmetic/check_binary_prefix_controls.py \
  --regenerate --baseline --output /tmp/r3-binary-validation.json

# Existing certificate verifiers, retained without modification.
python3 -I scripts/arithmetic/prefix_lattice_certificate.py
python3 -I scripts/arithmetic/prefix_lattice_dual.py

# Repository evidence, source ownership and generated-file consistency gate.
python3 -I scripts/check.py
```

The full control command asserts agreement, exact scope and regeneration; a
failure exits unsuccessfully. Execution times are measurements rather than
deterministic outputs. The saved JSON includes all exact box endpoints and
individual rejection diagnostics.

The repository metadata check completed with **0 errors and 0 warnings** after
recording the new evidence and regenerating the index, import list and audit list.

## Validation and observed cost

Measured using Python **3.12.16**, on the execution host recorded in the JSON.
The repository's separate development environment requests Python 3.14 or newer;
its dependency pins were not changed. Times below are in-process wall time,
including reading the input and rebuilding the arithmetic, excluding interpreter
startup. They are representative measurements, not performance guarantees.

| Input and mode | Primary | Independent | Matrix bytes |
|---|---:|---:|---:|
| 50–64, both support tests | 0.000358 s | 0.000302 s | 628 |
| 50–66, both support tests | 0.000267 s | 0.000240 s | 628 |
| 100001–110000, binary box | 5.86 s | 9.43 s | 85070, existing certificate |

The twelve small family matrices were regenerated in approximately **4.52 s**
in the recorded full run. Each small certificate check was below one millisecond
in that run. The basic matrix phase uses $O(k^3)$ exact arithmetic operations
and the support phase $O(k^2)$, with integer bit sizes and factorial construction
costs accounted for separately. This is not a complexity bound polynomial in
the binary encoding length of the endpoints.

The full run checked:

- Both new implementations on both demonstrations and all twelve family inputs.
- The independent unitary-split minimum root on the small examples.
- A genuine assignment at each known solution $(n,a)=(4,2),(5,5),(7,35)$.
- The endpoint-67 prefix root with bits $(0,1,1,1,1,1)$, modular multiple
  $k=2$, and rounded residual $z=1$.
- Eight distinct damaged inputs: membership, covolume, singularity, boolean
  header, boolean coordinate, row length, endpoint height and invalid scale.
- Preservation of an existing destination when generation is inconclusive.
- Exact regeneration of the main, signed, surviving-control and twelve family
  matrices by standard-library rational LLL.
- The existing 109-dimensional positive control by both old verifiers and both
  new binary-box verifiers. Original bounds **945511366** and **89950** still
  exceed the candidate budget **3133**.

Separate review runs also checked both old methods on all twelve family matrices;
they pass there. The main and signed demonstrations are the strict separations.

SHA-256 of the committed demonstration inputs:

```text
50-64  5675f381f8b61b312c6d31df6706fb4d255e2bc7e385bc04c70f42edcab00fb4
50-66  20c10daff24364ff45941d1e8d04d4809baca1f1bac1a9e678f01afc05d27327
50-67  f5880129dfdd9a1ac6e25821578a288904b6b0a3b39d6e299185d342d4cc83a1
```

## Evidence status and review provenance

R3.40 is a written theorem with recorded separate hostile-referee passes.
R3.41 is `computed`, supported by two independent verifiers and an independent
small CRT oracle over the explicitly stated finite ranges. R3.42 remains a
`heuristic` research target. R3.43 and its Lean source remain `heuristic` and
`draft`; no new claim is marked `formalized`.

All reviews were by AI agents, with inherited session context. No human review
or fresh blind review is claimed:

| Reviewer role | Outcome and scope |
|---|---|
| Separate rules/Lean agent | Passed R3.40 mathematical proof and R3.42 conditional inference; independently reconstructed short vectors and the survivor. Authored the scalar Lean draft, so its Lean review concerns scope rather than independent code verification. |
| Separate independent-verifier agent | Passed R3.40 and R3.41; authored the second verifier, reviewed the primary verifier, reran controls, and independently confirmed the minimum root with a recursive CRT oracle. |
| Separate theory/generator agent | Passed a later hostile-review pass on the completed proof, implementation and controls; contributed to discovery and authored the generator, so this is not an independent original derivation. |

The reviewers caught the initially proposed claim-ID collision before any
database write; the new claims were allocated unused IDs R3.40–R3.43.

## Environment and remaining limitations

The required repository files and evidence rules were read. The referenced
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` do not exist in this
environment, and searches of the connected repositories did not locate them.
Available project rules, the research guide and the database's evidence checks
were followed. This missing shared-rule context is recorded rather than invented.

Authenticated repository access used the GitHub connector. Command-line HTTPS
clone lacked credentials. The latest `main` ref and exact base commit/tree were
read through the connector; a local shallow checkout was reconstructed with
matching Git hashes. All fetched source blobs were checked against their Git
SHA-1. The named branch was created at the recorded base; `main` was not changed.

Lean 4.24.0, Lake, Elan, the pinned Mathlib build and the expected build cache are
unavailable. The draft's future scoped command is:

```sh
cd lean
lake env lean Brocard/Arithmetic/BinaryIntervalCertificate.lean
```

After compilation, audit `#print axioms Brocard.binaryIntervalMultiple_eq_zero`
under the pinned project. Neither compilation nor this axiom audit was performed.
Regenerating the project's Lean import and audit lists is metadata maintenance,
not evidence of a successful build. The pinned pytest, Ruff and mypy development
tools are also unavailable; the standard-library control suite and repository
metadata checker were used.

This strengthening is **not** exhaustive enumeration in another form: the
supplied proof object is a matrix and its support bounds, with polynomially
many arithmetic operations in the matrix dimension. Its limits are different:
efficient discovery in large dimensions and a uniform support-width theorem
remain open. An optional 109-dimensional Sympy LLL discovery probe was stopped
before it returned a basis; it is not counted as a mathematical failure or
as evidence against the recurring family. Sympy is not needed by any committed
reproduction command. No certificate continuation beyond 110000, no effective
abc onset, and no solution of Brocard's conjecture is claimed.
