# A11 research and verification record

Research branch: `research/A11-dyadic-squarefree-correlations`.
Starting commit: `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`.
Date: 2026-12-09.

The branch was published at the unchanged starting commit before research
began. The work concerns joint factorial-valuation parity at dyadic indices.
Its mathematical statements are in
[the support continuation](../branches/A-dyadic-squarefree.md) and
[the growing-profile note](a11-growing-profiles.md), with the separate
[complete-block mass proof](a11-block-mass.md).

## Authorship and review

All new mathematics, prose, code and Lean source in this iteration were
produced by ChatGPT AI agents. No human review is claimed, and no mathematical
novelty or priority is claimed. The main agent integrated the work and reviewed
the arguments. A separate analytic author and a separate short-interval author
reviewed each other's complete proof drafts. A third agent developed the Lean
arithmetic proofs. The computation program has a separate read-through review.

| Claim group | Evidence | Review scope |
| --- | --- | --- |
| A11.3 | Written proof; independent AI hostile-referee review passed | All-scale Legendre cutoff; exact XOR map; Sander Theorem 2 parameters; weighted Fourier and Abel arguments; global arbitrary-subset error; band-cover limit order; endpoint uniformity for fixed s |
| A11.4, A11.13–A11.18 | Written proofs; independent AI hostile-referee review passed | Exact cells; clipped prime universes; strict square-root boundary; tail control; rational coefficients; closed forms; growing-dimension and prime-count quantifiers; common-kernel limit |
| A11.5 | Published theorem application; independent AI hostile-referee review passed | Same squareclass iff the integer factorial ratio is square; exact Erdős–Selfridge hypotheses; adjacent-square converse; no exceptions for 2<=a<b |
| A11.19–A11.20 | Written proofs; independent AI hostile-referee review passed | General short-interval input; strict cell inclusion even at equality; square-root cutoff; BHP constant and integer criterion; distinct witnesses; binary subset-product count |
| A11.6–A11.12 | Targeted Lean build and axiom audits passed; full gate blocked, statuses remain draft/heuristic | Exact finite residue, interval and scalar implications; external analytic theorems remain outside these statements |
| A11.21 | Two independent complete-list computations | All stated finite cases; quotient identity above the cutoff; rational coefficient enclosures and integer logarithm bounds |

The analytic reviewer found missing literal plus signs in the draft displays
(26), (28) and (29). The proof text was additive throughout; the displayed
formulas were repaired and re-read before the final pass. The growing-profile
review requested an explicit normalization by the largest index `T` in its
full-universe coefficient formula; that clarification was incorporated.
No unresolved inference was reported in these reviewed statements.

The original A11.4 database entry bundled the two-factorial overlap formula
with a growing-pattern clause. The overlap is now separately `derived`;
A11.19 records the growing-pattern theorem with its full hypotheses. This
separation prevents a fixed-dimensional proof from silently certifying a
uniform statement.

The additional A11.3 investigation resolved the apparent conflict between
equal block masses and unequal prime-support masses. The measures are
different. The proof uses the bitwise XOR of the contributions from the
individual Legendre terms; it does not posit independence of actual prime
valuations. Both the author and reviewer found an apparent mixed-coordinate
boundary-strip omission on printed p. 16 of Sander's box-distribution proof.
The final qualitative proof therefore includes a sufficient direct route
from the paper's exponential-sum Theorem 2 via weighted Fourier convergence.
It does not rely on that printed subtraction or claim to repair the full
quantitative theorem. This route was independently reviewed and passed.

## Primary sources checked

- **Erdős–Selfridge (1975), printed p. 292:** Theorem 1 and the introductory
  equation (1), including `n>=0`, `k>=2`, `ell>=2`. The author and an
  independent reviewer opened and rendered this primary page. The theorem
  excludes a square factorial ratio when the index gap is at least two;
  the adjacent case is elementary. A11.5 is a classical theorem application,
  not a novelty claim or a Lean formalization of Erdős–Selfridge.
  [Primary paper](https://www.renyi.hu/~p_erdos/1975-46.pdf).
- **Sander (1992), printed pp. 2, 13, 14 and 16:** the parameter conventions,
  exponential-sum Theorem 2, joint-distribution Theorem 3 and the printed
  boundary discussion. The sufficient dependency for A11.3 is Theorem 2
  with the direct qualitative weighted Fourier proof in Section 8 of the
  block-mass note. No growing-s block-mass estimate is claimed.
  [Primary-paper scan](https://d-nb.info/1211032906/34).
- **Rosser–Schoenfeld (1962), printed p. 71:** Theorem 9 (3.32),
  `theta(x) < 1.01624 x`, and Theorem 11 (3.33)–(3.34), including the exact
  constant `R=515/(sqrt(546)-sqrt(322))^2` and the domain `x>=2`. Both the
  author and the independent analytic reviewer inspected the rendered
  original page. [DOI](https://doi.org/10.1215/ijm/1255631807) ·
  [Original paper](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
- **Baker–Harman–Pintz (2001), Theorem 1, p. 532:** the closed prime interval
  `[x-x^(21/40),x]` for all sufficiently large real `x`, and the following
  effectiveness remark. The primary statement and page image were checked
  independently. No numerical value of its threshold is supplied or inferred
  here. [DOI](https://doi.org/10.1112/plms/83.3.532) ·
  [Original paper](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf).

These are published theorem inputs. The research does not claim to re-prove
their full analytic arguments or to formalize them in Lean.

## Reproducible finite computation

Run from the repository root:

```sh
python scripts/arithmetic/dyadic_profiles.py \
  --output docs/computations/a11-dyadic-profiles.json
```

The program compares complete per-profile prime lists, not merely counts or
hashes. Method A uses an Eratosthenes prime sieve and Legendre's formula at
each factorial index. Method B independently constructs a linear
smallest-prime-factor sieve and factors successive multipliers, updating the
parity of the accumulating factorial. It uses no Legendre evaluation.

The exact finite coverage is:

- Every `1<=n<=300`, every `1<=s<=5`, both `p<=n` and `p<=2^(s-1)n`:
  **3,000 complete-list comparisons**.
- `n=1000,10000,100000`, each with `s=2,3,5`, restricted to `p<=n`:
  **nine additional tables**. The largest factorial index is 1,600,000.
- In all these cases, each prime with `p^2>2^(s-1)n` also satisfies the
  exact quotient-profile identity.

The JSON contains prime counts, hashes of the already-compared complete
lists, integer bounds on `128 log_2(product of profile primes)`, and exact
rational enclosures of the limiting coefficients with denominator dividing
`2^80`. Each coefficient uses 4,096 terms and the proved rational tail
bounds. Floating-point logarithms and midpoint values are marked as
diagnostic and decide none of the equality checks or enclosures.

The result was reproduced identically under Python 3.12.16 and the project's
Python 3.14.6 environment. Its SHA-256 is:

```text
7d3f517504a363374aad9fa4513b6ed3e6efa03fa0a4bf074d5b6e4f3e8bb2ed
```

The tests also compare small cases to literal factorial construction and
trial division, check the strict `p^2=T` boundary, verify the prime-universe
and bit-order conventions, recover the original A11.2 example, and compare
integer logarithm bounds to the exact product's bit length. These are finite
checks; the asymptotic results rest on the reviewed proofs.

## Lean build and axiom scope

The pinned environment is Lean **4.24.0** and Mathlib commit
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The existing pinned dependency
cache was reused with a separate project build directory. No dependency
versions or theorem hypotheses were changed to obtain a build.

The imports of the existing `DyadicDigits.lean` and `AllProfiles.lean` were
narrowed to the modules actually used; their theorem statements and proof
bodies were preserved. The seven new files each contain one public theorem.
They cover binary residues, factorial profiles, prime-cell realization,
rational endpoints, the residue-three criterion, its exact cells, and the
integer cell-width margin. The prime existence hypothesis in A11.8 is an
explicit argument. A11.12 is the scalar comparison, without a hidden
Baker–Harman–Pintz premise.

The targeted build **passed all 1,049 jobs**. Its declaration audit passed
for **11 declarations**: the seven new theorems and four existing A11
dependencies. The only transitive axioms reported were `propext`,
`Classical.choice` and `Quot.sound`; no `sorryAx` or other additional axiom
was reported. The binary-residue and integer-margin theorems do not need
`Classical.choice`.

The **full project build did not complete**. The aggregate import maps
approximately 4.77 GB of compiled dependencies. Process measurements showed
severe file-backed page-fault thrashing: in one 20-second interval, physical
reads rose from 0.325 GB to 15.794 GB and major faults from 147 to 26,240,
while resident memory stayed around 160–182 MB. The run was interrupted
without a proof-error report. A retry reused the cache from a prior
successful project build after checking all nine package revisions and
7,341 cached artifact hashes, with zero mismatches. A temporary paging-advice
experiment also failed to complete the aggregate build within the monitored
run. No theorem hypotheses, compiler binary or dependency versions were
changed.

Consequently, the full registered audit and `AuditAll.lean` were **not run
successfully for this branch**, and **A11.6–A11.12 remain `heuristic` with
Lean state `draft`**. The targeted checks do not substitute for the
repository's required full gate, and no new claim is labelled `formalized`.
The analytic claims have their separate passed written-proof reviews.

The [structured verification record](computations/a11-lean-verification.json),
[targeted build output](computations/a11-lean-targeted-build.txt), and
[targeted axiom output](computations/a11-lean-targeted-audit.txt) preserve
the successful evidence and the full-gate limitation. Reproduce the targeted
checks from `lean/`:

```sh
lake build Brocard.Arithmetic.DyadicProfileBits \
  Brocard.Arithmetic.DyadicProfileResidue \
  Brocard.Arithmetic.DyadicProfileCells \
  Brocard.Arithmetic.DyadicProfileRationalCell \
  Brocard.Arithmetic.DyadicProfilePairResidue \
  Brocard.Arithmetic.DyadicProfilePairCells \
  Brocard.Arithmetic.DyadicProfilePowerMargin \
  Brocard.Arithmetic.AllProfiles
lake env lean AuditA11.lean
```

Reproduce the project build and audits from `lean/` with the pinned toolchain:

```sh
lake build
lake env lean Audit.lean
lake env lean AuditAll.lean
```

The project guidance refers to `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md`; those parent files were absent in this
environment. The repository's own instructions, claim-status validation and
checks were available and followed.

## Python and registry verification

Using the versions pinned by `uv.lock`: Python 3.14.6, pytest 9.2.0,
Ruff 0.17.6 and mypy 2.4.1:

- **81 tests passed**, including the ten new A11 tests.
- Ruff lint passed; all **195** checked Python files were formatted.
- Strict mypy checking passed for **69** source files.

```sh
python -m pytest -q
python -m ruff check
python -m ruff format --check
python -m mypy
python -I scripts/check.py
```

The claim registry and generated index, root import file and registered
audit file are synchronized. A11.3–A11.5 and A11.13–A11.20 are `derived`
with independent passed reviews; A11.21 is `computed` with two independent
methods; A11.6–A11.12 retain their draft/heuristic states. The project checker
reports **0 errors and 0 warnings**, and `git diff --check` passes.

## Remaining mathematical limits

The support theorems describe factorial squareclasses and their correlations.
They do not supply a contradiction to an isolated solution of `n!+1=m^2`.
The power-range profile-existence theorem has a nonnumerical threshold from
its published prime input; the subexponential growing-dimension mass theorem
has a different and stronger conclusion in a smaller range. Neither can be
substituted for the other. Any future claim about assigning full prime-power
blocks to adjacent factors needs an additional argument that retains the
unit difference between those factors.
