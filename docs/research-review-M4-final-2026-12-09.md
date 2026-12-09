# M4 final research review, 9 December 2026

Branch: `research/M4-smooth-base-classification`.
Starting commit: `dee825370bf77590dd40ded354a2ac418d6c168e`.

This final round removes the prime-support ceiling from the bounded-gap
problem. It proves an explicit finite index domain for every prescribed
maximum gap and an unconditional asymptotic lower bound on the gap itself.
The exact algebraic foundations are checked in Lean. The analytic deductions
and complete enumeration have distinct evidence levels.

The mathematical notes, programs and formal source were written by AI agents.
Independent reviews below were also performed by separate AI agents; no human
verification is claimed. All new conclusions in this round are unconditional.

## Research responsibilities and review

- The primary agent developed and implemented the polynomial-inverse
  enumerator, proposed the arbitrary-amplification strengthening, reviewed
  the written proof and primary-source statements, replayed the combined Lean
  audit, and integrated the claim registry and research documents.
- The theory agent developed the effective gap cutoff and analytic argument,
  read the primary literature, wrote `docs/m4-final-theory.md`, and separately
  reviewed both complete computational implementations.
- The independent computation agent implemented an integer-root enumerator,
  independently verified the source inequalities, and served as hostile
  referee for the theory and primary computation.
- The Lean agent implemented and compiled the new formal statements and
  independently reviewed the analytic deductions relative to their cited
  external inputs.

The existing branch remained reserved for M4; the live branch inventory was
checked again before this round. No other branch is part of this change.

## Mathematical review: passed

Reviewed theory snapshot:

```text
2a2adbd71aa35d5da141535482898f3f84deb8c7dca22c521858e08e1f175441
docs/m4-final-theory.md
```

The independent computation and Lean agents checked the factorial exponent
barrier, prime valuation alternatives, exact interval filter, explicit cutoff,
weighted prime product, quantifier order, and asymptotic inversion. The primary
agent also checked these arguments and the relevant Rosser--Schoenfeld
statements in the primary paper. The reviews found no remaining blocker.

The initial proposed strengthening that every base prime divides `R-1`, or
exceeds the index gap, was rejected. The already-known tuple with base 201 and
gap 3 disproves it. The final proof uses exact valuation alternatives and does
not use that false premise. The theory notes retain the counterexample.

For every positive integer amplification `a`, the key exact implication is:
if `B|F` and `v_q(F)+a*v_q(B)<=i` for each selected prime, then
`B^a | (R-1)*(b^d-1)^a` and `B^a < (R-1)^(a+1)`. It is proved both in
writing and in Lean. Choosing a fixed `a` after the requested error tolerance
avoids an unjustified exchange of limits. The final analytic conclusion is

\[
\forall\varepsilon>0\;\exists n_0(\varepsilon)\;
\forall\text{ eligible solutions with }n\ge n_0:
\quad t>(1-\varepsilon)n\log\log n/\log n.
\]

The equivalent upper-index formulation is uniform for sufficiently large
`t`. Neither asymptotic formulation supplies a numerical threshold. The
separate explicit domain `n<max(563,10*T*bit_length(10*T))` is available for
every bounded-gap computation. These deductions have `derived` status.

## Computational review: passed

Reviewed source snapshots:

```text
fe82adb9fd06c8cf33e1481e8ef9fc2d34da6f77f8b8d149c54be59e0aeb1a2a
scripts/distances/gap_pairs.py
b25b05c6e0b5e34b7459dae45dbb44ccb4ce5cc4675ee081205555a5aab29835
scripts/distances/gap_pairs_independent.py
```

Both implementations enumerate the upper exponent `k=i+d`, whose finite
range is supplied by M4.24. They share that mathematical parametrization but
use different inversions and final verification paths; no enumeration code
is imported from one into the other.

| Step | Primary | Independent |
| --- | --- | --- |
| Strict index cutoff | Enlarged `max(1024,16*T*bit_length(16*T))` | `max(563,10*T*bit_length(10*T))` |
| Prime recognition | Sieve | Exact trial division |
| Initial interval filter | Explicit omitted-prime product | Incremental interval product and gcd |
| Factorial valuations | Legendre sums | Incrementally strip each successive integer |
| Weighted filter | Amplifications 1,2,3 | Amplification 1 |
| Forced-prime filter | Factorial blocks absent from `R-1` with exponent below the minimum first exponent | Full difference blocks with total exponent below that minimum |
| Base candidate | Least integer with `b^k-b>=D` | `floor_kth_root(D)+1` |
| Large inverse | Integer upper Newton for `x^k-x-D` with exact correction | Integer Newton for `D^(1/k)` with exact termination |
| Final test | Strip full base powers from `D`, test cofactor plus one | Test `b^k-D` as a power of the base |

Both use exact binary search in the remaining inverse ranges. Both also skip
repeated bases using independently implemented exact jumps. This is valid
because a fixed base has at most one possible upper exponent:
`D<b^k<=2D`. The first exponent may be one, and alternate proper-power base
descriptions are retained. No numerical base ceiling, floating-point decision,
probable-prime test, or factorization oracle is used.

The complete initial candidate transcript is sorted ASCII `n,t\n`, hashed
before the different weighted prefilters. Matching hashes therefore refer to
that shared domain, not to the subsequent implementation-specific rejection
sets. The complete compact outputs are in
`docs/certificates/M4-bounded-gaps.json`.

Both final implementations completed gaps through 20, 50 and 100 and returned
exactly the same four tuples. They agreed on the complete initial candidate
transcript at each bound. Their different later filters and filter order
produce different remaining workloads, as expected.

| Maximum gap | Initial candidates | Primary power-test pairs | Independent power-test pairs |
| ---: | ---: | ---: | ---: |
| 20 | 2,278 | 968 | 947 |
| 50 | 15,997 | 6,247 | 6,212 |
| 100 | 70,395 | 25,248 | 25,135 |

The complete gap 100 runs took approximately 288 seconds for the primary and
276 seconds for the independent implementation. The primary used Python 3.14.6
through uv; the independent run used Python 3.12.16. Both outputs are exact
integer records. The largest initial candidate index was 1548, and their shared
transcript SHA-256 is
`b9da0310ad29f4237b8061758a9801e2f3759757df4e3ee7ca4e69a0c7a903bf`.
The full 20/50 per-gap counters and solution lists agree with the corresponding
prefixes of the completed 100 run.

The forced-prime filter follows directly from the valuation identity. If
`j=floor(log_R F)+1<=i` and a prime has total multiplicity `E<j` in
`D=F(R-1)`, that prime cannot divide the base. Its full prime-power block
therefore divides `H=b^d-1<R-1`. The primary implementation uses the
subcase in which the prime does not divide `R-1`; the independent program
uses the full multiplicity in `D`. Both decisions are exact.

The theory referee also executed exhaustive direct-power comparisons for all
`D=1,...,20000`, 400 constructed cases covering proper-power bases and shift
boundaries, 324 large exact inverse checks through 4096 bits, and an independent
check that all 1,427 primary weighted rejections among 3,000 small factorial
pairs had no representation. The independent computation referee separately
checked 1,920 small base cases, 25 large polynomial-boundary triples and 270
constructed cross-method pairs. These are supplemental checks performed
during review. After the final forced-prime filter was added, the theory
referee also checked 9,800 generic integer pairs, verifying all 5,506 primary
and 5,531 independent rejections with the unfiltered solver. The committed tests and complete-run JSON records are the
reproducible project evidence.

Exploratory runs at gaps 50 and 100 were stopped after identifying repeated
small-base work, large-root inversion and forced-prime omissions as avoidable
costs. Complete gap 20
replays of the optimized programs preserved the original transcript and
solutions. Only completed final-run outputs support the recorded classifications.
The full classification retains `computed` status; its enumeration is not
a Lean certificate.

## Formal verification: passed within the stated scope

Four new claim anchors are checked in four source modules:

- M4.18, `positive_shift_exponent_multiplier_bound`, in `M4GapBounds.lean`.
- M4.19, `squarefree_valuation_obstruction`, in `M4SquarefreeObstruction.lean`.
- M4.20, `weighted_valuation_obstruction`, in `M4WeightedObstruction.lean`.
- M4.24, `power_difference_bracket`, in `M4PowerBracket.lean`.

The new files also prove the exact divisibility companions and the factorial
square barrier. These helper declarations are covered by the full imported
project dependency-closure audit, including private and generated declarations.

The pinned environment remains Lean 4.24.0 and Mathlib commit
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The inherited workspace rule
files referenced by `AGENTS.md` remain absent; the checked-in research and
evidence requirements were followed.

The Lean agent compiled the new modules and audited their closure. The primary
agent then independently rebuilt all seven M4 modules from both rounds and
replayed the expanded `lean/AuditM4.lean`. The combined target build completed
1105 jobs without warnings. The recorded combined audit is:

```text
projectModules=15
theoremOrAxiomDeclarations=324
privateDeclarations=21
directProjectAxioms=[]
transitiveAxioms=[propext, Quot.sound, Classical.choice]
```

All ten separately printed public declarations, including divisibility
companions, have only these standard axioms. No `sorry`, `native_decide`, or
new project axiom was introduced. The full output is
`docs/certificates/M4-final-lean-audit.txt`.

This verifies the new algebraic statements and the complete imported M4
project dependency closure. **The real logarithm arguments, published analytic
inputs, asymptotic conclusion and complete enumeration are not formalized by
this audit.** A full-repository build and global `AuditAll.lean` were not
retried in this round; the earlier diagnostic timeout remains documented in
the first-round report. No full-project build success is claimed.

All 100 Python tests passed. Ruff passed, and mypy passed on 75 source files.
The final repository consistency check passed with zero errors and zero
warnings; publication verifies that the remote tree equals the staged local tree.

## Reproduction

```sh
python3 scripts/restore_db.py
uv sync --frozen
uv run python scripts/distances/gap_pairs.py --gap-bound 100
uv run python scripts/distances/gap_pairs_independent.py --gap-bound 100
uv run pytest
uv run ruff check
uv run mypy
python3 -I scripts/check.py
cd lean
lake build Brocard.Distances.M4UnitaryReduction \
  Brocard.Distances.M4SupportRecovery Brocard.Distances.M4ThreeSmoothPairs \
  Brocard.Distances.M4GapBounds Brocard.Distances.M4SquarefreeObstruction \
  Brocard.Distances.M4WeightedObstruction Brocard.Distances.M4PowerBracket
lake env lean AuditM4.lean
```

The restore step is needed only if the working database does not already
exist. The `lake` binary must belong to the pinned toolchain. The earlier
prime-support classification and its exact records are retained separately.

## Remaining question

Every fixed gap now has an effectively finite search with unrestricted base
support. The remaining unrestricted problem permits the gap itself to grow.
Neither the finite computations nor the asymptotic necessary condition proves
the absence or existence of further solutions in that range. The earlier
abc-dependent uniqueness deduction is unchanged and remains a separate claim.
