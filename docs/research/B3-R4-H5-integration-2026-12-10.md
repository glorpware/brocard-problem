# Local square tests and factorial factor capacity

This integration records the audit of the supplied Brocard research against
repository revision `560e24a4f789da5a76ce2b73696b039e8d1effcf`. It corrects one
false universal target, records stronger counterexamples, and adds unconditional
restrictions on the factors of a hypothetical solution. It does not extend the
repository's search record or settle the Brocard–Ramanujan conjecture.

## Where the results are recorded

| Claims | Result | Evidence |
| --- | --- | --- |
| B1.2 | Every prime at most the factorial index admits roots at all powers | Written proof, including the prime 2 |
| B3.16 | The proposed universal test on primes in `(n,2n]`, including its square-power alternative, is false | Refuted by B3.18 |
| B3.17 | Complete odd-prime valuation and unit criterion; first failing power | Written proof |
| B3.18 | The nonsquares at 12, 15 and 23 are squares modulo every modulus supported on primes at most `2n` | Exact certificates and lifting proof |
| B3.19 | Full local profiles for 72,576 pairs with `8 <= n <= 1000`, `n < p <= 2n` | Two independent computations |
| B3.20 | A nonsquare unit after removing a prime square obstructs a root modulo the prime cube | Lean source for the precise subclaim and its two factorial examples |
| H5.7 | Each neighbor requires a growing maximum prime exponent; 10-free classification | Written proof using the published search P2.1 |
| R4.6 | Exact maximum-product bounds for prescribed prime-power allocations | Written proof |
| R4.7–R4.8 | Necessary support of order `sqrt(n)/log(n)`, refined by forbidden small primes | Written proof, fixed-set quantifiers |
| R4.9 | Exact support capacities at thirteen specified indices | Two independent computations; no interval-coverage claim |

The complete statements and proofs are in
[the local-power audit](../../branches/B-local-power-audit.md),
[the exponent bound](../../branches/H-bounded-exponents.md), and
[the factor-support note](../../branches/R-factor-support.md).
`claims.sql` records the evidence status and dependencies of each statement;
`INDEX.md` is generated from that database. The validation and referee records
below describe the scope of the checks.

## Corrections to the supplied research

The supplied conversation is historical research input, not an independently
verified source. Most of the following errors occur in that input; they are not
attributed to the repository's current claims.

| Supplied passage | Finding | Consequence |
| --- | --- | --- |
| `conversation.md`, lines 4163–4175, 4980–5010, 5163–5173 | A prime in `(n,2n]` need not detect a nonsquare, even with arbitrary prime powers | B3.16 is explicitly refuted; 12, 15, 23 are counterexamples |
| Lines 3684–3694 and 4644–4654 | The discriminant of `u(u+delta)=O` is `1+4O`, not `1+4 delta O`; for `-u²+delta u=O` it is `1-4O` | Both corrected tests reproduce `n!+1` modulo the corresponding `2^E +/- 1`; there is no new obstruction from this substitution |
| Lines 4213–4233 | For fixed `n`, the quadratic character has the fixed numerator `n!+1` | Uniformity becomes difficult as `n` and its conductor vary; the fixed-index character itself exists |
| Line 2074 | Smooth neighbors and a rough middle integer are only necessary | At `n=8`, the triple `(10,11,12)` has these properties but `11²-1 != 8!` |
| Later sign-vector descriptions | At powers of 2 of exponent at least three, the roots of 1 comprise four classes | An odd-prime two-sign model must retain the special 2-adic component |
| `branches.md`, lines 43–45 and 116 | Factorial growth and uncalibrated probability language do not exclude a free square root | Keep the exact height and factorial-valuation conditions; probabilistic intuition remains heuristic |

The Wilson-tail identity already formalized as B3 is retained. Removing integer
square factors from its numerator can create exceptional prime bases. For offset
six, `120*121 = 30*22²`; the exceptional prime 11 cannot be tested by the kernel
30 alone. The new regression test preserves the known solution `5!+1=11²`.
For nonzero square residues at odd primes, Hensel lifting always succeeds.
Only a singular zero can introduce an additional prime-power obstruction.

The finite example at `n=23` distinguishes three questions. Its first prime
nonresidue is 59. The least prime base with an obstruction at any power is 47.
The first failing power at that base is `47³`: `47²` still accepts zero. The
analogous Wilson-prime example `(n,p)=(562,563)` also first fails at the cube.
Ordering prime bases is different from ordering the numerical moduli.

There is one related correction to current repository wording: B3.1 previously
said that bounding a witness for every large **nonsolution** would turn the sieve
into a proof. That premise already assumes nonsquareness. The amended text
distinguishes certificate cost from a witness theorem covering every candidate
index. The small counterexamples do not refute an eventual interval theorem with
a separately specified threshold, nor the unrestricted existence of a witness
for a nonsquare.

## Relation to the existing research

The normalizations `n!/4=a(a+1)`, complete prime-power allocation, Wilson reduction,
Pell reformulations, least-root criteria and conditional abc finiteness are
already developed in the repository. They are used with their existing scope.

R4.7 is a cardinality consequence of the same prime-mass estimate underlying
the unconditional part of R3.20. R4.8 removes a fixed finite prime set from that
mass and records the resulting constant. It does not assume ordinary abc or
the announcement hypotheses. Its forbidden set is fixed before taking the
limit; no uniformity for a set growing with `n` is asserted. The exact capacity
table supplies necessary conditions, not evidence that a compatible adjacent
factor pair exists.

H5.7 combines the classical bound `theta(x)<1.01624*x` with the published
Berndt–Galway computation through one billion. The resulting 10-free consequence
is unconditional in that published-input sense. The historical search was not
rerun here. A 17-free version would additionally require the independently
reported range through `10^15` (P2), whose local status remains `heuristic`.
The 7-free result of Naciri is prior context, not a claim of novelty for H5.7.

The numerical work is deliberately a reproducible audit of local mechanisms.
It is smaller than the repository's existing certified range. None of these
additions closes the open interval in the
[proof dependency tree](../brocard-proof-tree.md).

## Reproduction

Use the versions pinned by `uv.lock`, `lean/lean-toolchain`, and
`lean/lake-manifest.json`.

```sh
uv sync --frozen
uv run --frozen python scripts/modular/local_square_audit.py --limit 1000
uv run --frozen python scripts/arithmetic/factor_capacity.py
uv run --frozen pytest -q
uv run --frozen ruff format --check
uv run --frozen ruff check
uv run --frozen mypy
python3 -I scripts/check.py
```

The two survey scripts print JSON without writing files. To regenerate the
committed evidence, add `--output docs/data/b3-local-square-audit-1000.json` or
`--output docs/data/r4-factor-capacity.json`, respectively. The production checks
raise explicit exceptions and remain active under `python -O`.

For B3.19, method A uses exact factorials, a prime sieve and Euler's criterion;
method B uses trial primality, Wilson tails, explicit square sets and modular
factorial products at increasing powers. They agree on complete valuations and
unit residues, not just the final survivor lists. Canonical profile SHA256:
`224101cc29ebb40d52f68d9248393c6ef88c73655edf474709b0b91559e2fc61`.

For R4.9, method A uses Legendre valuations, sorted block products and an integer
square root. Method B factors every integer through `n`, uses cardinality dynamic
programming, and compares squares directly. The indices are exactly
`4,5,6,7,8,12,15,23,50,100,500,1000,10000`. An exhaustive subset oracle separately
checks every index from 4 through 30. Canonical table SHA256:
`7b24190dafe86faab91338b8d17be5f195cb92e3aacfaba2d89f99e7e79fa5c5`.

## Provenance and review scope

The supplied files were identified by SHA256:

| Input | SHA256 |
| --- | --- |
| `conversation.md` | `5637b1081e5b26df49ac7aea6b3a1712107d374a84010d17c2501086e02e05be` |
| `branches.md` | `9acae7ad0fa2b626ceb2fae2e8ac4fa990003c348caaaf0a86d842df5bbc500d` |
| `exported_details.md` | `9ccaf582a03db980f4b2c83fb1a86f7fac6f1731b4b46bad48cf8d9aa24134b6` |

The original conversation is not required to reproduce any mathematical
certificate committed here. The native branch notes carry the complete
arguments, and the source catalogue records the primary literature used.

OpenAI ChatGPT agents prepared the mathematical audit, the computational
implementations, and the integration. A separate agent reviewed the integrated
proofs and their source dependencies; the parent agent also checked the proofs
and reran the repository checks. This is AI review, not human review. The claims
database and [integration review record](B3-R4-H5-referee-2026-12-10.md) identify
which arguments passed the independent review. Lean checks apply to their exact
formal statements; the p-adic and asymptotic written arguments are separate.

## Integration validation

The [validation record](../data/b3-r4-h5-integration-validation.json) lists the
checks and artifact hashes. All 300 Python tests passed, including 21 new tests.
The repository checker, Ruff and strict mypy also passed.

The new module compiled under Lean 4.24.0 with pinned Mathlib. A separate
`#print axioms` run on all five public declarations reported only
`propext`, `Classical.choice` and `Quot.sound`. The whole-project build stopped
making progress after 47 project modules. The reduced-parallelism retry also
stalled and was interrupted before either whole-project audit could run.
B3.20 therefore remains **heuristic / Lean draft**. No previous verification
record is taken as verification of this branch.

To repeat the module check and run the required project checks in a fresh checkout:

```sh
python3 scripts/restore_db.py
(cd lean && lake exe cache get && lake env lean Brocard/Modular/PrimeCubicUnit.lean)
uv run --frozen claims lean-verify
(cd lean && lake env lean AuditAll.lean)
```

The restore command is needed only if the working database does not yet exist.
After a clean build and both audits, check the exact statement of B3.20 before
changing its status. Regenerate the index and update the verification record
if the build state changes.
