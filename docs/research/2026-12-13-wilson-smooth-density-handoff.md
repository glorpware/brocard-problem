# Wilson smooth-density research: handoff and reproduction

**Date:** 13 December 2026. **Branch:**
`research/wilson-smooth-density-2026-12-13`.
**Base:** `0acb26efcfa7d6e9c902a3749310f7c8682d4a7e` on `main`.

The selected open subproblem was to extend the uniform width of independent
signed Wilson rows. The completed work improves two supporting smooth-number
density bounds, proves the resulting Wilson consequences, and identifies an
exact equality model for the new prime-cost lower bound. Brocard's problem
remains open. The improvement in the constants is modest; the explicit cost
function and its proof supply a reusable refinement.

## Results

| Quantity | Earlier value | Value proved here |
| --- | ---: | ---: |
| Nonconsecutive smooth density | $17/40=0.425$ | $4247/10000=0.4247$ |
| Unrestricted smooth density | $4/9\approx0.444444$ | $2211/5000=0.4422$ |
| Full-block width, unconditional | $c<\sqrt{40/17}\approx1.533930$ | $c<\sqrt{10000/4247}\approx1.534472$ |
| Full-block width, assuming ordinary abc | $c<\sqrt{80/17}\approx2.169305$ | $c<\sqrt{20000/4247}\approx2.170071$ |
| Fixed-spacing width | $c<3/2$ | $c<\sqrt{5000/2211}\approx1.503802$ |

For full blocks the width is $\lfloor c\sqrt N\rfloor$; for fixed minimum
spacing $s$, it is $\lfloor c\sqrt{sN}\rfloor$. The statements hold for
all sufficiently large $N$, with no numerical onset. The density estimates
are uniform in subintervals whose length is a fixed positive fraction of the
block. The arbitrary signs in $j!(j!+\sigma_j)$ may vary with $j$.

The ordinary-abc statement is explicitly conditional on `Brocard.AbcBound`.
No numerical abc constant or stronger announced theorem is used. The other
results are unconditional.

## Proof and evidence

- [Complete proof](2026-12-13-wilson-smooth-density.md), including exact
  hypotheses, moment calculations, the prime-cost inequality, and all transfers.
- [Independent hostile review](2026-12-13-wilson-smooth-density-review.md),
  covering B3.73–78 and B3.80 and the scalar checks of B3.79.
- [Claim translations](../../branches/B-wilson-smooth-density.md), with
  authoritative records, dependencies and reviews in `claims.sql`.
- [Exact inputs](../data/wilson-smooth-density-parameters.json),
  [primary certificate](../data/wilson-smooth-density-primary.json), and
  [independent certificate](../data/wilson-smooth-density-independent.json).
- [Supporting Lean draft](../../lean/drafts/WilsonSmoothDensity.lean),
  explicitly uncompiled and outside the registered import tree.

The registry gains **seven `derived` claims and one `computed` claim**, B3.73–80.
All 2,261 earlier claim rows and their evidence are preserved. No status is
promoted to `formalized`. The `derived` status means a written proof passed
an independent AI referee; it is not a human review or a kernel check.

The primary checker uses exact rational intervals for the atanh series of
the logarithm and the reduced margin formula. The independently written
checker uses the positive series for $-\log(1-z)$, the original residual
expression, and integration of the cost in two pieces. Their gap intervals
agree and prove strict lower bounds $14/10^6$ and $20/10^6$. The referee
also obtains positive margins using rational midpoint and trapezoid sums
for $\int 1/x\thinspace dx$, without a logarithm series.

The seven regression tests compare those distinct formulations, compare
series bounds with convex quadrature, reject unsupported lower densities
and inflated margins, reject a nonzero filter without a spacing hypothesis,
and exercise singular-denominator and logarithm-domain failures.

## Reproduction

The original seven tests and both checkers ran under Python 3.12.16.
The integrated checkers use the standard library. Use the project's
Python 3.14 environment for the expanded pytest suite. Run the following
in the repository root to check each stored output without replacing it.

```sh
set -o pipefail
python3 -I scripts/variants/wilson_density_certificate.py | cmp - docs/data/wilson-smooth-density-primary.json
python3 -I scripts/variants/wilson_density_certificate_independent.py | cmp - docs/data/wilson-smooth-density-independent.json
uv run pytest -q tests/test_wilson_density_certificate.py
```

The review contains a standalone third arithmetic replay. No optimization
package or floating-point acceptance criterion is needed to reproduce a result.
Floating numerical searches and a discretized linear program were used only
to discover the analytic cost; they are not dependencies of the proofs.

On 14 December the integration checks rejected missing or duplicated
profiles, misleading names, nonzero filters on unrestricted sets
and nonpositive target margins. The two valid reports remain byte-for-byte
identical. The JSON validation log describes the original branch run.

For claim tooling in a fresh checkout with no working database, use
the repository's standard commands.

```sh
python3 scripts/restore_db.py
uv run claims index
uv run claims digests
python3 -I scripts/check.py
```

Only the added claim digests and the full generated index changed here.
The registered Lean root and axiom-audit files are unchanged.

## Execution limits and next formalization step

The available workspace has no `lean`, `lake` or `elan` executable, including
at the documented `~/.elan/bin` paths. Therefore **no Lean build or axiom audit
was run**. The project pins Lean 4.24.0 and Mathlib revision
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The logarithm lemma used by the draft
was checked in that pinned source. The draft records the pair entropy identity,
its inequality, the extension to more factors, and the rational improvement
of the constants; it does not formalize the asymptotic analytic argument.

In a checkout with the pinned dependencies available, the next concrete check
is, from `lean/`:

```sh
lake env lean drafts/WilsonSmoothDensity.lean
```

This must succeed and the printed axioms must be inspected before describing
even those supporting lemmas as verified. Formalizing the full new analytic
theorems remains separate work.

Command-line Git had no authenticated credentials, so repository material was
read through the authorized GitHub connector. The work used a partial local
snapshot; the final Git tree is based on the complete remote base tree and
changes only the listed research files. Full repository tests, Ruff, mypy,
and the full project checker were not run in this partial snapshot. They are
distinct from the successful standalone checks and registry consistency checks.

The root `AGENTS.md` was read. Its referenced `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md` were absent locally; the corresponding
`/workspace` paths were absent too. The repository's own instructions,
documented evidence standards, and claim-status guards were followed. This
absence was not represented as a successful read of those external files.

## Selection, coordination, and remaining problem

At selection there were no open issues or pull requests. The eight remote
research branches all had zero commits ahead of `main`; each was an ancestor
already incorporated into the base. Their topics were quadratic rank,
fundamental units, binomial Pell, automorphic methods, factoradic roots,
integral points, exact structures, and the independent report. The new branch
was reserved at the base before developing this continuation.

Initial scouts checked the rank and fixed-gap directions to avoid redoing
results already in the integrated reports. The selected Wilson continuation
has a precise quantitative target and independent finite checks. Separate
agents derived the analytic prime cost and performed the hostile audit. No
literature priority or human authorship is claimed.

B3.80 shows that the new lower bound is attained in an abstract model using
singletons and paired prime logarithms. It does not show that integers realize
this model. Further improvements must use information missing from that
relaxation, such as stronger spatial constraints, additional prime ranges,
or higher moments. A numerical onset also remains open. None of the new bounds
forces a witness for every remaining factorial index or eliminates an isolated
fourth Brown index.
