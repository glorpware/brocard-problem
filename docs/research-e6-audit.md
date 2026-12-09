# E6 research and verification audit

Date: 2026-12-09. Branch: `research/E6-factorial-elliptic-denominators`.
Base: `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d` (`main`).

## Selection and initial publication

The requested repository was read through its README, claim digest, research
instructions, relevant E-series arguments, claim tooling, and remote branch
inventory. All 23 pre-existing branch refs were considered, including empty
branches reserved for other work. Research branch heads were compared with
`main`; ahead-of-main changed-file lists were inspected, including the broad
`research/conditional-brocard-synthesis` branch. No inspected branch was
developing the fixed E1.21 curve's exact factorial denominator periods and
their unconditional height consequences.

The nearest predecessor, `research/E1-explicit-abc-classification`, was
already contained in the base. Its E1.21 argument establishes existence in
the coupled-square family but does not develop the local denominator
periods pursued here. The active exceptional-prime, dyadic-correlation,
factorial-discrepancy, smooth-base, even-product, and local-blindness
branches were treated as occupied. The chosen scope was recorded as E6;
it does not assert novelty in the mathematical literature.

The topic was selected for the availability of an explicit rational
point, a fully recorded Mordell–Weil group, exact elliptic-divisibility
theorems, and independent finite checks. Confidence concerns the ability
to obtain rigorous information about this auxiliary family, not a claim
that this route will resolve the original Brocard conjecture.

Direct HTTPS cloning lacked shell credentials. A separate clone with
`--no-hardlinks --no-checkout` was therefore made from an existing local
checkout of the same repository, whose `origin/main` matched the remote
SHA above. Its origin was set to the requested GitHub repository. The new
remote research ref was created through the authenticated GitHub connector
at that unchanged SHA **before any research edits**. Thus the branch was
published empty immediately, without adding an artificial empty commit.
The remote inventory was checked again before publication of the results;
`main` and the reserved E6 ref still had the base SHA.

The repository's AGENTS.md was followed. Its two referenced external files,
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`, were not
present in this environment. Their contents were not assumed. The in-repo
requirements concerning evidence, pinned formal verification, explicit abc
dependencies, and preservation of `main` remain applicable. No E6 result
uses abc, and no new claim is promoted to `formalized`.

## Deliverables and evidence status

The [complete research report](../branches/E-factorial-elliptic-denominators.md)
contains the statements, proofs, primary references, computational range,
and limitations. Claims and dependencies are recorded in `claims.sql` and
the generated `INDEX.md`; the E6 digest and parent summaries were updated.

| Claim | Recorded status | Evidence |
| --- | --- | --- |
| E6 | heuristic | Research parent grouping the separately assessed children |
| E6.1 | derived | Explicit doubling and halving; published full Mordell–Weil group; independent mathematical review |
| E6.2 | derived | Exact local valuation theorem and lcm assembly; independent mathematical review |
| E6.3 | derived | Factorial divisibility and elementary absorption proof; independent mathematical review |
| E6.4 | derived | Canonical-height argument and truncated factorial-mass bound; independent mathematical review |
| E6.5 | computed | Deterministic certificate, two local methods, rational crosscheck, independent computation review |
| E6.6 | derived | Application of the published perfect-power finiteness theorem with all hypotheses checked; independent mathematical review |

The full Mordell–Weil generation used for completeness is taken from
LMFDB 576.c3 and its underlying data and reliability documentation. A
descent or saturation computation was not rerun. This dependency is explicit
in the report and mathematical review.

## Parallel work and independent review

Five subagents contributed, within the available concurrency limit:

| Subagent | Responsibility |
| --- | --- |
| research_scout | Elliptic-divisibility literature, local lifting, and mathematical proof checks |
| elliptic_computation | Exact arithmetic implementation, finite certificate, and focused tests |
| elliptic_formal | Standalone auxiliary Lean theorems and their axiom audit |
| hostile_math_review | Independent examination of E6.1–E6.4 and E6.6, started without the authoring conversation |
| hostile_code_review | Independent arithmetic and source review, started without the authoring conversation |

The primary agent integrated the arguments, checked primary sources,
reran the Lean compilation, recorded registry evidence, and ran the final
repository checks. The two independent reviews are retained:

- [Mathematical review](reviews/E6-mathematical-review.md): passed, with
  the external full-group input and limited formal scope retained.
- [Computational review](reviews/E6-computational-review.md): passed
  after one helper input-ordering defect was fixed and regression-tested.
  The generated certificate was unaffected because generation supplied
  sorted records. The reviewer regenerated it byte for byte and separately
  checked all 167 odd-prime ranks and initial valuations by affine
  arithmetic modulo prime powers.

## Reproducible finite computation

From the repository root:

```sh
python3 scripts/geometry/elliptic_factorial_denominators.py \
  --prime-bound 1000 --factorial-bound 1000 --direct-bound 100 \
  --output /tmp/elliptic-factorial-denominators.json
cmp /tmp/elliptic-factorial-denominators.json \
  docs/computations/elliptic-factorial-denominators.json
```

The committed script uses only the Python standard library. The checked
range contains 168 primes, with 167 independent odd-prime rank comparisons
and a separately proved dyadic case. Exact rational addition and integer
elliptic-divisibility coordinates agree through index 100, yielding
16,800 denominator-valuation comparisons. The coordinate comparison is
for reduced x and the positive integer tuple; the sign of y is not
independently recomputed by the integer recurrence.

The certificate records all local data and a digest of all 1,001 periods
through n = 1000. Independent assembly reproduced that complete sequence.
The sole initial valuation above one in this range is at p = 211, with
rank 53 and valuation 2. No extrapolation outside the recorded range is
asserted.

| Object | SHA-256 |
| --- | --- |
| Committed JSON certificate | `a7fbf7f6573a7af6f5ef0076590f52af136476d41c59febc21a665e20de8b7d8` |
| Complete period sequence, ASCII lines `n:R_n\n` | `2125debad86471056abf525be19aa3a46c87981e3d8a8b64986e9ed1cca26932` |
| Direct coordinate sequence, encoding documented in the script | `97770fcb9d8357f0c7faf6413dfa44cb854d82ff470e88d57e0ef8a66d515ea8` |

## Lean verification and its limits

The repository pins Lean 4.24.0. The executable used reports commit
`797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. The new standalone source imports
Lean itself and does not require a new Mathlib build. With that toolchain:

```sh
lean --version
lean lean/FactorialEllipticDenominators.lean
```

Compilation passed both in the primary run and independent review. The
file's 12 theorem declarations each have a printed axiom audit; their
dependencies are confined to `propext`, `Classical.choice`, and `Quot.sound`.
No `sorryAx` or added axiom is used. Source SHA-256:

    e1bd222454cb97a87165e36c39af170a68ac4a32a46e4b08188a2f3984af2451

The checked statements are auxiliary polynomial identities, a divisor
before fraction reduction, finite tuple arithmetic, and lcm assembly from
explicit local-period hypotheses. They do **not** formalize the full
elliptic group law, Mordell–Weil completeness, valuation lifting,
no-cancellation proof, canonical-height bounds, or perfect-power theorem.
The complete pre-existing Lean project was not rebuilt in this run. No
new claim was assigned a formalized status on the strength of these
auxiliary results.

## Repository checks

The final repository checks use Python 3.14.6 and the pinned development
dependencies in `pyproject.toml`. Commands are shown in portable form:

```sh
PYTHONPATH=src python -m brocard_tools.cli index
python3 -I scripts/check.py
PYTHONPATH=src python -m pytest -q
ruff check .
ruff format --check scripts/geometry/elliptic_factorial_denominators.py \
  tests/test_elliptic_factorial_denominators.py
PYTHONPATH=src mypy
git diff --check
```

| Check | Result |
| --- | --- |
| Claim registry, digests, generated files, and repository consistency | 0 errors, 0 warnings |
| Default full pytest suite | 81 passed, including 10 focused E6 tests |
| Ruff lint, whole repository | Passed |
| Ruff formatting, both new Python files | Passed |
| Strict mypy | Passed, 69 source files |
| Diff whitespace check | Passed |

The default pytest selection excludes integration, network, and GUI markers
as configured in the repository. The standalone Lean compilation above is
a separate check. A final read-only review of the publication summaries
caught a missing upper prime bound in the short E6 digest; it was corrected
to 5 <= p <= n. The full proof and implementation already used that range.

## Sources actually consulted

The report links the exact locations used: Nowroozi–Siksek (2024),
Proposition 5 and its following paragraph and Theorem 3; LMFDB 576.c3,
its underlying record and reliability page; Milne's *Elliptic Curves*,
doubling and Lutz–Nagell, canonical heights, and Hasse's bound; Sutherland's
MIT 18.783 Fall 2025 Lecture 5, Theorem 5.21 and Lemma 5.24; and NIST DLMF
27.2 for the prime number theorem. These were read for the hypotheses used,
not treated as search-snippet evidence. The mathematical and computational
review documents state which dependencies each reviewer checked.

The results establish a constructive and quantitative description of the
fixed auxiliary family. They exclude no new Brocard index, give no
numerical onset for the asymptotic bounds, and do not classify the finitely
many perfect-power exceptions.
