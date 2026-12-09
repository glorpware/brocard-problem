# K4 first-round research record and verification scope

This record covers K4.1–K4.9 and the first completed research commit,
8c91771. The [final-round record](K4-final-round.md) covers K4.10–K4.18.
In particular, K4.14's faster joint-base rate has an explicit additional
Diophantine hypothesis; the unconditional scope below concerns this first round.

Research date: **9 December 2026**. Branch:
`research/K4-factorial-log-discrepancy`. Starting commit:
`0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`.

The branch was published empty before the research began. The work below is
confined to K4. Main and the other research branches were not modified.
All statements in this research pass are unconditional; none needs the standing
abc hypothesis. No novelty or priority claim is made.

## Results and evidence

| Claim | Result | Recorded status | Evidence |
| --- | --- | --- | --- |
| K4.1 | Fixed relative-tolerance frequency, including uniform error and saturation | derived | Complete written proof and independent review |
| K4.2 | Normalized discrepancy $O_b(N^{-1/3})$ | derived | Trigamma curvature, second derivative estimate, Erdős–Turán; independent review |
| K4.3 | Qualitative joint distribution for two fixed bases without a common power | derived | Fourier criterion with all quantifiers stated; independent review |
| K4.4 | Every declared marginal event through one million; 16 million comparisons | computed | Two rigorous numerical methods, exact integer controls, source and stream hashes |
| K4.5 | Asymptotic for genuinely varying tolerances $c n^{-\alpha}$, $0<\alpha<1/3$ | derived | Moving-endpoint proof with closed-endpoint correction; independent review |
| K4.6 | All cluster laws of fixed consecutive factorial blocks | derived | Complete Fourier asymptotics and weak-convergence argument; independent review |
| K4.7 | Nonconvergence and explicit oscillation of adjacent proximity frequencies | derived | Convolution, Fourier formula, nonzero first mode, tail bound; independent review |
| K4.8 | Exact relative-window/logarithmic-window equivalence | derived; Lean draft state | Written review, successful targeted pinned Lean build and axiom audit; whole-project gate pending |
| K4.9 | Logarithmic index weights give pairwise independence and a progression law | derived | Partial summation and exact Fourier characterization; independent review |

The status names have the repository's meanings. In particular, `derived`
denotes reviewed written mathematics. It does not mean that the entire argument
has been formalized in Lean, checked by a human, or established as a novel result.

## Independent reviews and source fingerprints

The analytic authors cross-reviewed the other author's note. A third agent
constructed the numerical certificates and independently reviewed the exact
window theorem written by the integration agent. The integration agent also
read the analytic arguments and interval implementations. The numerical code
received a separate mathematical/code review.

- [Phase-law review](K4-phase-laws-review.md): K4.1, K4.2, K4.3, K4.5; passed.
- [Correlation review](K4-correlations-review.md): K4.6, K4.7, K4.9; passed.
- [Computation review](K4-computation-review.md): finite scope and certificate
  algorithms for K4.4; passed.
- [Window review](K4-window-review.md): English/Lean equivalence and hypotheses
  for K4.8; passed.

The review records identify exact reviewed hashes. After the analytic reviews,
the two proof notes received only status annotations linking the successful
reviews and changing references to proposed registry entries into recorded
entries. Their mathematical statements, formulas, and arguments were unchanged.
The hashes in those reviews identify the pre-annotation proof versions.
During the final integration audit, both original analytic reviewers reversed
those metadata edits in memory and reproduced their recorded hashes exactly.
The independent integration audit also passed: registry statements, statuses,
dependencies, references, numerical fingerprints, and the illustration agree
with the reviewed evidence.

Primary sources were inspected at the theorem/equation locations listed in
the notes and [literature record](../reference/literature.md#k4-sources-inspected-on-2026-12-09).
The source citations distinguish classical inputs from deductions made here.
The local pinned Mathlib tree was searched for existing discrepancy, factorial
Benford, and relevant logarithm lemmas. Its logarithm API supplies K4.8; no
complete analytic formalization is claimed from that search.

## Numerical verification

The complete run used **Python 3.14.6** and compared all **16,000,000** marginal
indicators for $1\le n\le10^6$, bases 2 and 3, and eight declared rational
tolerances. Both methods agree at each index, rather than only on totals.
The exact integer oracle also checked the initial 256 indices during the run;
the focused tests extend that comparison to 1,000.

The closed-event counts at tolerance $1/10$ are:

| Last index | Base 2 | Base 3 | Both bases at the same index |
| ---: | ---: | ---: | ---: |
| 1,000 | 286 | 176 | 45 |
| 10,000 | 2,894 | 1,775 | 507 |
| 100,000 | 29,019 | 18,074 | 5,253 |
| 1,000,000 | 289,359 | 182,010 | 52,876 |

These exactly reproduce the recorded historical counts. The two complete event
streams have the same SHA-256:

```text
f24045dda7cf0e52a2cd292c90f0523e029bfb3d7aed27c86d353d0cf8b701fd
```

The [JSON report](../../data/K4_counts_1000000.json) records the source hashes,
four cutoffs, eight exact tolerances, interval parameters, and all exact
fallbacks. The [computation note](K4-computation.md) proves the enclosures and
explains the shared reliance on Python's correctly rounded Decimal logarithm.
The arithmetic code is reproducible and reviewed, but is not checked by the
Lean kernel. A finite comparison supplies no unrestricted exclusion.

## Lean verification and the remaining gate

The official Lean **4.24.0** release was used, with core commit
`797c613eb9b6d4ec95db23e3e00af9ac6657f24b` and the repository's pinned Mathlib
revision `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`.

The following target completed successfully, including all its dependencies:

```sh
cd lean
lake build Brocard.Gamma.RelativePowerWindow
lake env lean AuditK4.lean
```

The build reported 1,829 jobs. The audit output was:

```text
'Brocard.FactorialPhase.relative_power_window_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

There are no placeholders or new axioms in the new theorem. It checks exactly
the deterministic logarithmic-window equivalence and none of the distribution
theorems or numerical certificates.

The registry's `claims lean-verify` implementation requires a successful
**whole-project** build and audit before recording `lean_state=built`.
That complete gate was not rerun: the available writable cache space was
insufficient to provision the full Mathlib/project cache in addition to the
pinned toolchain. The targeted imports and theorem did fit and were checked.
Accordingly, K4.8 remains **derived with `lean_state=draft`**, and no new claim
was promoted to `formalized`. Existing formalized claims retain their prior
verification records; this research pass does not claim to reverify them.

To discharge the remaining gate in an environment with the full cache:

```sh
uv run claims lean-verify
```

Only after that succeeds should K4.8 be promoted to `formalized`. Formalizing
the complete analytic proofs is a larger, distinct task.

## Reproduction and project checks

From a fresh checkout, restore the working claim database and use the pinned
Python environment:

```sh
python3 scripts/restore_db.py
uv sync --frozen
uv run python -I scripts/k4_verify.py --through 1000000 --output data/K4_counts_1000000.json
uv run pytest -q
uv run ruff check
uv run ruff format --check
uv run mypy
python3 -I scripts/check.py
```

The initial checkout passed all 71 existing Python tests and the project
checker before changes. The integrated branch passed these checks:

| Check | Result |
| --- | --- |
| Python tests | 81 passed, including 10 new certificate tests |
| Ruff lint | Passed |
| Ruff formatting | Passed |
| Strict mypy | Passed; 72 source files |
| Repository claim, source, digest, and generated-file checks | 0 errors, 0 warnings |
| Git whitespace check | Passed |

The ten focused certificate tests cover the independent exact oracle, signed
intervals, threshold equality, values just outside thresholds, and independence
from ambient decimal precision.

The referenced workstation-only files `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md` were not present in this environment. The
repository's own instructions, enforced claim-status rules, and research
protocol were followed. This absence was not treated as permission to weaken
any verification or evidence requirement.

## Illustration of the sampling distinction

![Adjacent factorial proximity under uniform and logarithmic sampling](figures/K4-adjacent-proximity.png)

The solid curve is the K4.7 asymptotic profile for base 2 with relative
tolerance $d_0=d_1=1/10$. The dashed line is the K4.9 logarithmic-density
limit $\ell^2$, where $\ell=\log(11/9)/\log 2$. The horizontal phase
repeats when the horizon doubles. This is a plot of the proved limiting
formula, not measured finite-count data.

[The rendering script](plot_k4_profile.py) uses 1,024 Fourier modes and
ordinary floating-point arithmetic. The analytic tail bound is below
$1.1\times10^{-8}$ in absolute proportion, but does not certify numerical
rounding or pixel placement. Matplotlib is an optional dependency only for
this illustration; the research computations require the standard library.

## Remaining mathematical questions

The research objectives above are complete within their stated evidence scope.
The following stronger questions remain open in this branch:

1. Improve the discrepancy rate or establish useful shrinking-window results
   at or beyond $\alpha=1/3$. The present exponent is not proved optimal.
2. The final round addresses quantitative joint-base rates in K4.13 and K4.14.
   The former is unconditional for independent integer bases; the latter
   requires its stated Diophantine lower bound. Joint windows changing with
   each individual index still require further reasoning.
3. The final round supplies a uniform rate for adjacent arc events in K4.10
   and shrinking horizon windows in K4.11. Block lengths growing with the
   horizon and adjacent tolerances changing with each index remain outside
   the established results.
4. Connect fixed-base relative-window information to a genuinely new arithmetic
   constraint on a varying square base. A $1/n!$ window is beyond this method's
   established range, and no Brocard classification is claimed.
