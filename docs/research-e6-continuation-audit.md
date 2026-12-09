# E6 continuation: research and verification audit

Date: 2026-12-09. Research branch:
research/E6-factorial-elliptic-denominators.

Base commit: 87251313a340492930107f13e89ec7480fbcdcf8.
This continues the same reserved topic and branch. The initial empty
publication and clone provenance are documented in the
[first E6 audit](research-e6-audit.md). The remote branch inventory was
checked again at the start of this continuation. Its E6 head matched
the local checkout, and main remained at
0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d.

The repository instructions remain applicable. The two absent external
workspace instruction files noted in the original audit were not
invented or substituted. No conclusion here assumes abc or GRH.

## Results and evidence status

The [complete continuation report](../branches/E-factorial-elliptic-refinements.md)
contains the proofs and definitions.

| Claim | Status | Result |
| --- | --- | --- |
| E6.7 | derived | Explicit one-sided canonical-height error, strict monotonicity at every positive index, and the exact minimum at every factorial index |
| E6.8 | derived | An explicit factorial-period bound and an explicit onset for the earlier height exponent |
| E6.9 | derived | Exact local deficits, an effective stabilization threshold at each fixed prime, and the permanent correction at 211 |
| E6.10 | computed | Exact local records through prime 100000 and all quotient indices through 100000 |
| E6.11 | derived | Gaussian annihilator ideals give the linear split-prime valuation bound, improving the height exponent to 5/6 minus epsilon |

The new leading lower coefficient for log R_n relative to log(n!) is
5/12, with an additional (5/12)n log log n term and an O(n) loss.
The upper coefficient remains one. The explicit numerical onset
belongs to the earlier 2/3-minus-epsilon height bound; no onset for
the stronger 5/6-minus-epsilon result was calculated.

The full Mordell–Weil group dependency from E6.1 remains explicit.
No saturation calculation was repeated. No new Brocard index is
excluded, and no mathematical novelty claim is made.

## Parallel investigation and independent review

Five subagents contributed:

| Subagent | Responsibility |
| --- | --- |
| research_scout | Exact deficit stabilization, complex multiplication, analytic summation, and primary-source checks |
| elliptic_computation | Scalable finite-field and modular algorithms, the extension certificate, and nine focused tests |
| elliptic_formal | Effective-height proofs and seven auxiliary Lean theorems |
| hostile_math_review | Independent review of E6.7, E6.8, E6.9, and E6.11 |
| hostile_code_review | Independent arithmetic, implementation, certificate, and auxiliary-formal-source review |

The primary agent derived and integrated the Gaussian annihilator
construction, checked the primary source statements, wrote the
research report, inspected the implementation, recorded claim evidence,
and reran repository and Lean checks.

The mathematical reviewer did not participate in drafting the new proofs
and did not use the author or scout notes. The review explicitly checks
the local-unit conditions, the degree-two absolute-height normalization,
Streng's canonical-height convention, the unconditional part of Zhao's
Mertens discussion, and both prime cutoffs. Two missing plus signs in
the initial mathematical displays were corrected and reread.
No substantive invalid inference remained.

The computation reviewer found no new material defect. Independent
trial division confirmed all 9,592 primes. Separate point counts and
affine arithmetic modulo p^4 checked 37 selected primes, including
all 21 ranks containing 211, the exceptional prime, boundary and
maximum-rank cases, and the final ten primes. A separate incremental
factorial and lcm-exponent calculation reproduced all 99,998 quotients
without using the implementation's exception-only shortcut.

The full reviews are retained:

- [Mathematical review](reviews/E6-continuation-mathematical-review.md)
- [Computational and formal-source review](reviews/E6-continuation-computational-review.md)

## Exact finite certificate

The new script is self-contained and does not modify or import the
original E6 computation script. It avoids constructing huge rational
multiples or enormous full integer divisibility-sequence terms at the
larger ranks.

| Check | Result |
| --- | --- |
| Prime coverage | All 9,592 primes through 100000 |
| Independent good-prime rank methods | 9,590 agreements |
| Independent modular valuation recurrences | 9,589 agreements |
| Small valuation witnesses | b_1 = 2 at 2; b_2 = 140 at 5 and 7 |
| Bad-prime ranks | Previously proved E6.2 data |
| Bad-prime denominator interpretation at 3 | Exact b_3 = 2639802, independently recomputed |
| Quotients from prime exponents | All 99,998 indices from 3 through 100000 |
| Direct integer-lcm quotient crosscheck in the script | All 998 indices from 3 through 1000 |
| Independent reviewer exponent assembly | All 99,998 indices from 3 through 100000 |
| Agreement with earlier certificate | All 168 local rows and 40 selected periods |
| Full certificate regeneration | Byte-for-byte identical |

Rank method A uses Walsh's CM point count, factor removal, and Jacobian
scalar multiplication. Method B uses a separate affine baby-step/giant-step
implementation with an integer Hasse bound. Division polynomials give
an additional minimality certificate. Initial valuations are compared
using normalized division polynomials and an independently implemented
Ward recurrence, with the listed small-prime exceptions.

The calculation modulo 3 does not establish a good-reduction theorem at
that prime: its rank and denominator interpretation reuse the exact
previously proved witness. The reported 9,589 recurrence comparisons
include the modular comparison at 3.

The local table still has only the exceptional record
(211, 53, 2, 212), in column order prime, rank, initial valuation,
group order. This uniqueness is asserted only through 100000.
The factor 211 persists for all n at least 422 by E6.9, independently
of whether future exceptional primes occur.

Reproduce from the repository root:

~~~sh
python3 scripts/geometry/elliptic_factorial_local_extension.py \
  --bound 100000 --output /tmp/elliptic-factorial-local-extension.json
cmp /tmp/elliptic-factorial-local-extension.json \
  docs/computations/elliptic-factorial-local-extension.json
~~~

Certificate SHA-256:

    23d50f3bf622c91ea7860fcd8d47c794156e0166ed70064314aff56d29d5f966

Canonical local-table SHA-256, with the encoding stated in the certificate:

    a6080a45831b046ff889546251d55e8b2e82045dc3c971d677b1ce7a5cb634c7

## Lean verification scope

The new [standalone source](../lean/FactorialEllipticHeightBounds.lean)
contains seven auxiliary theorems. It was compiled independently by the
authoring agent, primary agent, and computation reviewer with the pinned
Lean 4.24.0 toolchain. Each declaration's printed axiom audit contains
only propext, Classical.choice, and Quot.sound, with no sorryAx.

The source checks the integer doubling multiplier, the square-index gap,
the polynomial cost bound, finite fourfold recurrence inequalities, and
abstract ordered-ring consequences of explicit height bounds. It does
not formalize logarithmic limits, canonical-height quadraticity,
Mordell–Weil completeness, formal-group valuation lifting, the Gaussian
ideal argument, or the analytic prime sums.

There are now 19 auxiliary theorems across the two E6 standalone files.
No new claim is promoted to formalized. The entire pre-existing Lean
project was not rebuilt in this continuation.

~~~sh
lean --version
lean lean/FactorialEllipticHeightBounds.lean
~~~

New Lean source SHA-256:

    b2886e5ae206db338f8ecfc4a193e6196cd55f8b2b0c21d0f1132d06d9c1fe79

## Repository validation

Python 3.14.6 and the pinned development dependencies were used.

| Check | Result |
| --- | --- |
| Full default pytest selection | 90 passed, including nine new extension tests |
| Whole-repository Ruff lint | Passed |
| Formatting of both new Python files | Passed |
| Strict mypy | Passed, 71 source files |
| Diff whitespace check | Passed |
| Final registry, digest, and generated-file check | 0 errors, 0 warnings |

The default test selection excludes integration, network, and GUI
markers, as configured by the repository. The standalone Lean run
above is separate. Tests cover both finite-field coordinates, CM counts
against exhaustive counts through 300, the exceptional prime, ranks
containing 211, modular recurrences, coverage, and input boundaries.
The final consistency pass followed corrections to the required claim
heading labels and compression of the E6 digest to its 3072-byte limit.

~~~sh
PYTHONPATH=src python -m brocard_tools.cli index
python3 -I scripts/check.py
PYTHONPATH=src python -m pytest -q
ruff check .
ruff format --check scripts/geometry/elliptic_factorial_local_extension.py \
  tests/test_elliptic_factorial_local_extension.py
PYTHONPATH=src mypy
git diff --check
~~~

## Primary sources actually consulted

The report and literature register identify exact locations in Milne's
canonical-height development, Streng's formal-group and CM-height
results, Zhao's ordinary and twisted Mertens estimates, Walsh's
point-count formula, and Sutherland's point-order and division-polynomial
algorithms. The Gaussian PID step is proved directly by Euclidean
division in the report. Zhao's later GRH-dependent sign results are
not inputs to E6.11.
