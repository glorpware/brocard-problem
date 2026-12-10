# V final handoff — factorial Diophantine and combinatorial connections

Closed as an exploratory workstream on 2026-12-10. This means the work
has been recorded and handed off, not that the Brocard–Ramanujan problem
has been solved or that every candidate argument has been independently
verified. Preserve main; merge only by the owner's decision.

## Research history and inventory

| Research commit | Scope |
| --- | --- |
| [6d6b50e](https://github.com/glorpware/brocard-problem/commit/6d6b50e5d301fd6948c7ef104df348adb949f2c9) | [V overview](../../branches/V-connections.md), binomial Pell orders, signed factorial shifts, multinomial powers, cubic norms |
| [5ceb1e0](https://github.com/glorpware/brocard-problem/commit/5ceb1e0fd4b90d7b8dfbf8e7c567409d349a18a6) | [V deepening](../../branches/V-deepening.md): small prime conductors, square-shift scale, entropy–radical functional, weighted cubic kernels |
| [92221cf](https://github.com/glorpware/brocard-problem/commit/92221cfdf7434048c09317a572c2fee3bf05b133) | [V recursive descent](../../branches/V-recursive-descent.md): Eisenstein norm tower, effective elementary conductor construction, divisor gaps, square-shift scan, refined entropy cap |

The original branch point is 560e24a4f789da5a76ce2b73696b039e8d1effcf.
The finalization commit updates the documentation, records reproducible
data and describes the evidence, without adding mathematical claims or
promoting their status.

| Evidence status | V records | All project records at finalization |
| --- | ---: | ---: |
| formalized | 7 | 291 |
| published | 0 | 6 |
| derived | 18 | 130 |
| computed | 9 | 57 |
| heuristic | 21 | 351 |
| conjecture | 0 | 10 |
| refuted | 0 | 1 |
| blocked | 0 | 21 |
| total | 55 | 867 |

Five of the V heuristic records organize the research; the other sixteen
are the written deductions from the two follow-up rounds. None has a
completed independent hostile-referee review. The seven formalizations
and eighteen derived records are from the first round, whose evidence is
preserved in [claims.sql](../../claims.sql). No human review or claim of
mathematical priority is made.

## Findings and scope

**V1, direct relevance to Brocard.** With \(F=n!=Ds^2\), \(D\) squarefree,
the binomial Pell order with radicand \(C=F/(\lfloor n/2\rfloor!)^2\)
has the support mass necessary for primitivity through \(10^7\) and
eventually (V1.4–V1.8). There is no numerical onset for the eventual
binomial theorem. V1.11 is a candidate asymptotic reduction to a single
prime conductor; V1.13 is a candidate effective different-order
construction using even-valuation primes through \(\lfloor4\sqrt n\rfloor\)
for \(n\ge65536\). V1.15's greedy scan through 5000 has maximum multiplier
210. Primitivity does not bound the height of the generator, and does
not by itself exclude an additional Brown solution.

**V2, signed factorials and square shifts.** V2.5 classifies the powerful
values of \(k!\pm j!\), \(k>j\ge2\): 4, 8, 144, and \(13!-10!\).
The last is not a perfect power. V2.6 reduces signed triple squares
to the two fixed positive square shifts and two isolated solutions.
V2.15 checks both fixed shifts through 100000: \(n!+4\) has no square
for \(4\le n\le100000\), while \(n!+144\) is square only at \(n=7\).
The same scan recovers the three known Brown indices in that interval.
This is not a new Brown search frontier. V2.11–12 give candidate
uniform small-square-shift exclusion and the least-shift logarithmic
scale under ordinary abc. V2.13 adapts Berend–Harmse Theorem 2 with
a parity-preserving factorization, giving a relative upper bound.
The theorem statement was rechecked on printed p. 571 in the
[primary PDF](https://www.numdam.org/article/AIF_1993__43_3_569_0.pdf#page=4).
V2.14 is a candidate coprime divisor-pair construction using
the Baker–Harman–Pintz prime-gap exponent. Relative bounds are not
absolute exclusions of gap one.

**V3, entropy and radical thresholds.** The first-round claims include
unconditional asymptotic exponent restrictions for sufficiently large
multinomials with exponential size, and abc-dependent power gaps.
V3.11–V3.14 extend the candidate scalar radical criterion to general
proportions and constrain its sharp uniform cap to
\([0.1427045,0.14275]\). The rational lower/upper certificates replay.
The upper-cap example disproves a proposed *radical margin*, not a
claim that an adjacent square actually occurs. The asymptotic analytic
assembly remains unrefereed. All abc-dependent conclusions concern
ordinary integer abc; none uses the announced explicit inequality.

**V4, cubic norm descent.** V4.3/V4.6 provide the earlier bounded
classification to 2000. V4.12 then leaves exactly 525 unresolved
indices in 2001..5000 (first 4344); V4.16 excludes all indices from
4344 through 10000, conditional only on correctness of its written
mathematical reductions, not on abc. Thus the finite sieve gives only
\(2!=1^3+1^3\) and no positive difference of cubes through 10000,
allowing unrestricted gcd. The newer recursive Eisenstein argument
V4.13 is still a candidate proof, and a finite computation agreeing
in two implementations does not independently establish its shared
mathematical assumptions. V4.14's asymptotic surplus of rows does not
prove full rank; V4.15's affine lift was tested on small residue rings
but is not implemented as a complete factorial sieve. V4.11's
weighted support obstruction assumes ordinary abc. No unbounded cubic
classification is claimed.

## Final replay and structural audit

The available local environment was Python 3.13.5. The six follow-up
scripts and two test files were checked against their remote Git
blob hashes. The local copies were replayed in a clean staging
directory. All seven targeted Python tests passed. All four full
follow-up scans and both rational certificate scripts passed:

| Replay | Result |
| --- | --- |
| V1.15, n=100..5000 | Every greedy prefix agrees; 4901 indices, maximum d=210 |
| V2.15, n=4..100000 | Identical first-witness arrays and hit lists for a=1,2,12 |
| V3.12–14 and V4.11 numerical certificates | Exact rational comparisons passed |
| V4.12, n=2001..5000 | Byte-identical stdout to prior run, including 525 unresolved indices |
| V4.16, n=4344..10000 | Byte-identical stdout to prior run, no unresolved indices |

The normalized [data file](../data/v-followup-results.json) preserves
counts, full unresolved ranges in inclusive interval form, source
blob hashes, finite hit lists, and certified rational margins. The
first-round expensive searches were not rerun in finalization.

A connector-side structural audit of the remote tree at 92221cf
parsed all claim, source, computation, dependency and referee INSERT
records. It found no duplicate keys or missing referenced claims,
no missing required evidence records for their current statuses,
no missing registered branch/Lean files, and no unregistered Lean
module under lean/Brocard. It reconstructed the index, Lean imports
and registered axiom audit exactly, and checked the required section
labels for V derived/formalized records. Digest sizes were within the
repository caps. This was a structural comparison, not a run of the
actual SQLite/Lean project checker. The finalization only changes
documentation and adds data/source records; the registered theorem
set and claim index are unchanged.

The last recorded full build and audit is the one at 6d6b50e
(Lean 4.24.0, pinned Mathlib; 7645 jobs; 2292 declarations in 294
modules audited; three standard axioms only; 289 Python tests passed).
Those results are historical, not verification of the follow-up tree.
The two standalone Lean drafts remain uncompiled, outside the
registered root and audit. The original workspace rule files, full
pinned checkout/toolchain, Python 3.14, ruff, mypy and independent
subagent launcher were unavailable during finalization. No full
repository checker, lint/type-check pass, new Lean build/axiom audit,
or independent hostile-referee pass is asserted. The later Python
scripts still need the pinned static checks.

The original local exploration directory is a staging area, not a
complete Git checkout. The substantive scripts, reports, claims,
draft lemmas, tests and normalized outputs have been preserved on
the research branch. Superseded exploratory scratch implementations,
temporary process files and Python/pytest caches are deliberately
not added to Git.

## Reproduction

Run from the root in the pinned workspace environment. The follow-up
commands also ran successfully in Python 3.13.5 during finalization.
Do not use Python -O, because some checks use assertions.

    uv run python scripts/v_carry_mass.py --limit 10000000
    uv run python scripts/v_factorial_shifts.py
    uv run python scripts/v_combinatorics.py
    uv run python scripts/v_power_differences.py
    uv run python scripts/v_cubic_lift.py
    uv run python scripts/v_cubic_kernel.py --first 2001 --last 5000
    uv run python scripts/v_cubic_tower.py --first 4344 --last 10000
    uv run python scripts/v_pell_conductors.py --first 100 --last 5000
    uv run python scripts/v_square_shift_sieve.py --limit 100000 --width 512
    uv run python scripts/v_entropy_radical.py
    uv run python scripts/v_entropy_cap.py
    uv run pytest -q tests/test_v_next.py tests/test_v_third.py

Before merging or promoting any candidate proof, run the project-wide
pinned checks and complete independent review of the analytic
arguments and common mathematical reductions.

    uv run pytest -q
    uv run ruff check
    uv run ruff format --check
    uv run mypy
    python3 -I scripts/check.py
    uv run claims lean-verify
    (cd lean && lake env lean AuditAll.lean)

## Handoff priorities

1. Review V1.11–V1.14 and the dependency on V1.4; test actual
   global unit witnesses and obtain a regulator bound, not merely
   an order supporting primitivity.
2. Review V4.13–V4.15 and verify their use in V4.16, then implement
   the affine lift for nonzero supports. Seek deterministic weighted
   kernel bounds rather than relying on excess equation counts.
3. Review the uniform entropy/radical majorization and asymptotic
   steps (V3.11–V3.14); optimize the sharp cap and distinguish it
   from actual Diophantine thresholds.
4. Review V2.11–V2.14 and the use of the published divisor-gap
   theorem. An absolute bound is needed; relative gap estimates
   are not sufficient for Brocard.
5. Formalize candidate elementary lemmas and run the pinned
   toolchain before promoting any record. Maintain the explicit
   ordinary abc hypothesis for the conditional deductions.

The investigation is complete as a recorded branch; the central
conjecture and the remaining mathematical questions are not settled.
