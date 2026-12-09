# K4 final research round: quantitative laws, several bases, and sampling

Research date: **9 December 2026**. Branch:
**research/K4-factorial-log-discrepancy**. Starting commit:
**8c917711c72549c8e9c4e9da50c7b905cdc10032**.

This final round extends the [first-round results](K4-verification.md).
It adds eight reviewed mathematical claims and one certified finite computation.
The branch remains separate from main. All statements are independent of abc.
K4.14 is an implication whose faster discrepancy rate requires the explicitly
stated Diophantine lower bound; that lower bound is not established here for
the integer pair 2,3. No novelty or priority claim is made.

## Completed results

| Claim | Result | Recorded evidence status |
| --- | --- | --- |
| K4.10 | Adjacent-pair rectangle error $O_b(N^{-1/3}(\log(2N))^{2/3})$, uniform in all arc positions, lengths and endpoints | derived |
| K4.11 | Shrinking windows fixed across each horizon; relative asymptotic when arc area dominates the discrepancy; complete cluster interval and triangular jump transition | derived |
| K4.12 | Joint law for every finite family of fixed real bases: Haar measure on the subtorus of reciprocal-logarithm relations | derived |
| K4.13 | Explicit finite bounds and unconditional $O_{b_1,b_2}(1/\log N)$ joint discrepancy for two multiplicatively independent integer bases | derived |
| K4.14 | Polynomial discrepancy under a specified reciprocal-logarithm Diophantine lower bound | derived, with the additional hypothesis explicit |
| K4.15 | Complete classification of fixed weights $n^{-s}$ for every real $s$: rotating laws, progression Haar, or an exact atomic law | derived |
| K4.16 | Every real exponent sequence $s_N\to1$ gives the same progression-Haar limit, with a uniform fixed-character estimate | derived |
| K4.17 | All 16 million adjacent proximity indicators through one million starting indices agree between the two numerical methods | computed |
| K4.18 | Exact finite-sum reciprocal-log resonance, with two checked algebraic Lean identities | derived; Lean state draft pending whole-project gate |

Here derived denotes complete written mathematics with the repository's
recorded independent AI review. It does not assert human peer review,
publication, novelty, or formalization of the full analytic arguments.

## Quantitative adjacent laws and shrinking windows

For $x_n=\log_b(n!)$ and $\tau_N=\log_bN\bmod1$, the adjacent empirical law
is approximated by the law of $(U,U+\tau_N+\log_bT\bmod1)$, with independent
uniform $U,T$. The new bound holds uniformly over every arc pair. The proof
retains the Fourier-frequency dependence of the initial cutoff, treats the
resonant line separately, and uses a product minorant whose sign is valid.
Its full unoptimized cutoff estimate is written out.

The shrinking-pair theorem uses a tolerance $d_N$ **held fixed for every
starting index in the horizon**. It does not assert the same conclusion for
a tolerance $d_n$ varying within the sum. In the equal-window case,
$d_N=cN^{-\alpha}$ with $0<\alpha<1/6$ gives

$$
\operatorname{Clust}_{N\to\infty}
\frac{A_N(d_N,d_N)}{N^{1-2\alpha}}
=
\left[\frac{4c^2}{(\log b)(b-1)},
      \frac{4bc^2}{(\log b)(b-1)}\right].
$$

Thus a single constant leading coefficient is generally unavailable.
The proof identifies the transition near the jump of the increment density.
In particular, at horizons $\lceil b^j\rceil$, the count normalized by
$N\ell_N^2$ tends to $(b+1)\log b/(2(b-1))$.
The exponents $1/3$ and $1/6$ are method bounds, not asserted optimal thresholds.

[Complete quantitative proof](K4-quantitative-pairs.md) ·
[Independent review](K4-quantitative-pairs-review.md)

## Several bases: the correct independence criterion

The joint factorial phases for bases $b_i>1$ have limiting Haar measure on
the torus annihilated by integer relations among the numbers $1/\log b_i$.
Full joint independence is equivalent to rational independence of these
reciprocal logarithms.

Pairwise irrational logarithmic ratios suffice for each pair but not for
a larger family. The explicit real-base example with reciprocal logarithms
$(1,\sqrt2,1+\sqrt2)$ has limiting law $(U,V,U+V\bmod1)$: each pair is
independent, but the triple has an exact relation. This does not resolve
joint independence of the integer bases 2,3,5.

For two independent integer bases, distinct integer powers provide an
elementary separation bound for every mixed coefficient. The resulting
finite discrepancy inequality has explicit numerical constants and yields
an unconditional logarithmic rate. Its constants are conservative; no
useful finite-horizon precision is inferred solely from its asymptotic form.

A separate theorem derives a polynomial rate from a stated Diophantine
lower bound. It includes a real-base example verified by an elementary
quadratic norm, but imports no uninspected linear-forms theorem and makes
no such verification for bases 2,3.

[Complete multiple-base proof](K4-multiple-bases.md) ·
[Independent review](K4-multiple-bases-review.md)

## The sampling transition

For normalized weights $n^{-s}$ with a fixed real exponent, the limits are:

| Regime | Limiting behavior |
| --- | --- |
| $s<1$, including negative $s$ | Horizon-dependent progression laws with increment $\tau+\log_bT_s$ and density of $T_s$ equal to $(1-s)t^{-s}$ |
| $s=1$ | Progression Haar, with pairwise independent uniform coordinates |
| $s>1$ | The exact atomic law $\zeta(s)^{-1}\sum_{n\ge1}n^{-s}\delta_{z_n}$ |

The stronger transition theorem allows any real sequence $s_N\to1$, from
either side and without a condition on $(s_N-1)\log N$. For each fixed
integer character $h$, set $A=\sum_jh_j$ and $B=\sum_jjh_j$. Uniformly for
$N\ge2$ and $3/4\le s\le5/4$, its moment differs from
$\mathbf1_{A=B=0}$ by

$$
O_{b,r,h}\left(|s-1|+\frac1{\log N}\right).
$$

This proves convergence to progression Haar under every such triangular
weight sequence. The target moment is one for nonzero resonant characters
as well. The estimate is for each fixed character; no quantitative rate
for discontinuous event probabilities is inferred from it.

[Complete weighting proof](K4-weighted-sampling.md) ·
[Independent review](K4-weighted-sampling-review.md)

## Certified adjacent computation

Both unchanged interval implementations decide every marginal factorial
event separately. The new driver then forms and compares the adjacent
events, retaining separate previous masks and count accumulators.
For bases 2 and 3 and the eight declared rational tolerances, the run compares
**16,000,000 adjacent indicators** and **16,000,016 marginal indicators**.
The latter include the extra factorial at index 1,000,001.

At tolerance $1/10$:

| Last starting index | Base 2 adjacent pairs | Base 3 adjacent pairs |
| ---: | ---: | ---: |
| 1,000 | 75 | 28 |
| 10,000 | 943 | 340 |
| 100,000 | 7,699 | 3,114 |
| 1,000,000 | 77,276 | 28,819 |

All 134 recorded horizons, complete stream digests, source hashes and exact
fallback cases are retained. The methods agree at each individual index.
The same eight small-index cases use the exact integer oracle; there are
no unresolved or probabilistically classified cases.
The run used Python 3.14.6 and took approximately 155 seconds.

![Certified finite counts and the limiting profiles](figures/K4-certified-adjacent-pairs.png)

The finite counts are certified under the documented arithmetic assumptions.
The curve and plotted coordinates use ordinary floating-point rendering,
with 1,024 Fourier modes; the analytic tail bound excludes roundoff.
The original K4.4 scripts and certificate are unchanged.

[Computation record](K4-pair-computation.md) ·
[Certificate](../../data/K4_pairs_1000000.json) ·
[Independent review](K4-pair-computation-review.md)

## Lean identities and the remaining project gate

The new source [LogResonance.lean](../../lean/Brocard/Gamma/LogResonance.lean)
proves that a finite linear combination of logarithmic phases factors as

$$
\sum_i c_i\frac{\log F}{\log b_i}
=\log F\sum_i\frac{c_i}{\log b_i}.
$$

Multiplying a zero reciprocal-log sum by $\log F$ gives the exact resonance.
The proof uses finite distributivity and commutativity. Under Lean's total
real logarithm and division the identities hold for arbitrary real inputs,
including an empty finite set or a zero denominator. Their analytic application
specializes to $F>0$, bases greater than one, and integer coefficients.

Using the pinned Lean 4.24.0 toolchain and pinned Mathlib revision
f897ebcf72cd16f89ab4577d0c826cd14afaafc7, the following commands succeeded:

    cd lean
    lake build Brocard.Gamma.LogResonance
    lake env lean AuditK4Round2.lean

The build reported 1,827 jobs. Both declarations,
Brocard.FactorialPhase.sum_log_phases_eq_log_mul_sum and
Brocard.FactorialPhase.reciprocal_log_resonance, depend only on the standard
axioms propext, Classical.choice, and Quot.sound. There are no placeholders
or new axioms in these declarations.

After the repository checker required the exact claim-name prefix in the
module comment, that comment alone was changed from K4.18 to Claim K4.18.
The targeted build and both axiom audits were rerun successfully on the
final bytes. The independent review records both source fingerprints.

The [independent review](K4-resonance-review.md) checks the source/English
match and algebra, including the boundary cases. The targeted compilation
does not check the analytic Haar or discrepancy theorems.

The repository-wide build/audit gate was not rerun. Available writable cache
space remained insufficient for the full dependency cache alongside the
pinned toolchain. K4.8 and K4.18 therefore retain Lean state draft and status
derived. No new claim is marked formalized. Existing formalized claims keep
their earlier verification records; this round does not claim to reverify them.

## Reviews, exact source versions, and integration

The three research agents wrote separate proof notes and cross-reviewed
one another's work. The root agent independently read all three mathematical
notes, constructed the adjacent certificate and Lean identities, and
integrated the records. The new numerical driver and Lean source received
separate reviews by other agents.

| Review record | Claims | Outcome |
| --- | --- | --- |
| K4-quantitative-pairs-review.md | K4.10, K4.11 | PASS |
| K4-multiple-bases-review.md | K4.12, K4.13, K4.14 | PASS |
| K4-weighted-sampling-review.md | K4.15, K4.16 | PASS |
| K4-pair-computation-review.md | K4.17 | PASS |
| K4-resonance-review.md | K4.18 | PASS |

The final [independent integration audit](K4-integration-review.md) also
passed. It checked the SQL integrity, exact generated-file rendering,
unchanged prior registry rows, dependency closures, mathematical qualifiers,
reviewed-source reconstruction, frozen numerical reports and local links.
It distinguishes these independent checks from the root's executed test
suite and targeted Lean builds.

Each review identifies the exact reviewed source fingerprints and its scope.
After review, only evidence-status prose in the three analytic notes was
updated. The [annotation manifest](../../data/K4_round2_review_annotations.json)
contains the exact old and new strings and both hashes. Reversing those
replacements reconstructs the reviewed bytes exactly. Mathematical statements,
proofs and source attribution did not change.

The source record identifies precisely which statements of Montgomery–Vaughan
and Arias de Reyna were inspected. The explicit constants assembled here are
distinguished from the source theorems.
[Literature record](../reference/literature.md#additional-k4-final-round-inputs-inspected-on-2026-12-09)

## Automated checks and reproduction

The integrated code passed **87 Python tests**, including six new pair tests.
The latter compare the exact complete pair stream through starting index 500,
test the horizon-one endpoint explicitly, check the exact snapshot grid,
and reject invalid horizons. Ruff lint and formatting passed; strict mypy
passed for 74 source files. Both numerical reports' source hashes match their
current scripts.

After registry integration, the repository checker passed with **zero errors
and zero warnings**. The generated index and Lean import/audit files reflect
the nine new claims. The registry totals are 45 derived and 26 computed
claims; the numbers of formalized and heuristic claims are unchanged.
Whitespace checks and both AI digest size limits passed.

From a fresh checkout:

    python3 scripts/restore_db.py
    uv sync --frozen
    uv run python -I scripts/k4_pairs_verify.py --through 1000000 --output data/K4_pairs_1000000.json
    uv run pytest -q
    uv run ruff check
    uv run ruff format --check
    uv run mypy
    python3 -I scripts/check.py

The optional plot uses a separate Python environment with Matplotlib:

    python3 docs/research/plot_k4_pairs.py

The parent workstation files referenced by AGENTS.md remained unavailable in
this environment. The repository instructions and evidence gates were followed;
no absent file was treated as authorization to weaken a verification gate.

## Remaining boundaries after this final round

This round completes its analytic, computational and targeted Lean objectives.
It does not establish:

1. An improved one-dimensional discrepancy exponent beyond K4.2, or optimality
   of any exponent or logarithmic factor used here.
2. An adjacent shrinking-window theorem with tolerances changing at every
   individual index, or a uniform theorem for growing block lengths.
3. Full joint independence for the integer triple 2,3,5, or a polynomial
   Diophantine lower bound for the pair 2,3.
4. Control at relative scale $1/n!$, a varying square base, or any new
   exclusion of solutions of $n!+1=m^2$.
5. Whole-project Lean verification or formalization of the complete analytic
   arguments.

The stronger quantitative statements concern fixed bases and explicitly
specified sampling rules. The additional conditional conclusion remains
separate from the unconditional ones in the registry and summaries.
