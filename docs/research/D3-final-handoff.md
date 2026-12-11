# D3 research closeout and handoff

This handoff records the status at the close of the Padé investigation. C5.17 subsequently settled D3.1’s numerical counting target with a cubic-logarithmic bound. The Padé-specific estimates retain the evidence status recorded below. [Current counting proof](../../branches/C-brown-index-count.md)

Date: 2026-12-10. Dedicated branch:
research/D3-pade-local-nonvanishing.
Scope: finish and preserve the D3 exploration, not merge into main.
No new theorem or new Brown index exclusion is asserted by this closeout.

## Commit lineage

- Base and initial empty reservation: 560e24a4f789da5a76ce2b73696b039e8d1effcf.
- First research commit: 83f67d2d622ee6bae28e2ba4087d70d96d662d96
  (local Wronskians, degree-one intervals, reduced determinant, exact certificates).
- First expansion: 8885c53bfb4ca8539bc2355b49d065520560f3e2
  (weighted integer boxes, five-function counting candidate, maximal minors).
- Second expansion: 3da4f21576f9008c651f675ae4e6e84d641e6c39
  (pointwise bounds, interval/error envelopes, full polynomial modules).
- This closeout is a child of the second expansion. Its actual Git commit ID
  is obtained from the branch ref after publication, not embedded circularly
  in this document.

## 1. What the investigation achieved

All D3.1–D3.25 claims and their evidence statuses are retained in claims.sql.
The project-wide index remains unchanged by the closeout (834 claims).

| Claims | Result and boundary | Evidence status |
|---|---|---|
| D3.1 | Improve the published counting exponent | conjecture |
| D3.2, D3.4–5 | Local analytic zero bounds; sharp integer reciprocal endpoints for the degree-one ECT family | derived, first-run independent AI review |
| D3.3 | Global fixed-sign argument fails | refuted |
| D3.6 | 70 maximal-order triples and nine degree-one certificates | computed |
| D3.7–10 | Reduced determinant, exceptional-point bound, counterexample and exceptional-denominator divisibility | derived, first-run independent AI review |
| D3.11–15 | Weighted-box height lemma, uniform 5/6 counting proof candidate, multicolumn and minor arithmetic | heuristic |
| D3.16 | 135 maximal-minor configurations and large leading-prime counterexample | computed |
| D3.17–23 | Near-maximal pointwise/cluster bounds, explicit triple cutoff, interval/error envelopes, balanced module basis | heuristic |
| D3.24 | 100 canonical and 50 weighted-lattice configurations, scalar checks | computed |
| D3.25 | Derivative-free counting conditional on a new short-module height hypothesis | heuristic; hypothesis unproved |

The strongest general counting candidate is the unconditional-in-input
uniform O(H^(5/6)) bound on solution indices in an interval of length H,
for Brocard and fixed polynomial-factorial equations. It has a written
proof and author self-checks but has not received the independent review
required by repository policy. The 2023 Bui–Pratt–Zaharescu benchmark is
O(N^(33/34)), optimized to exponent 12 sqrt(2)-16+epsilon, as stated in
[Theorem 1.1 and Remark 1.4](https://arxiv.org/html/2204.08423v1).
A worldwide novelty or priority claim is not made. The paper is the
comparison benchmark, not a proof of the new statements.

The proposed logarithmic same-parity cluster exclusion and explicit
fixed-even-gap triple cutoff are separate local results; they do not
exclude a pair in general. The full approximant module has a proposed
balanced rational polynomial basis with monomial determinant, but
constructing a full generating family of small integer height remains
open. D3.25's conditional 4/5+epsilon and subpolynomial counts must not
be reported as established. No abc or announced conjectural input is
used for these D3 deductions, except that D3.25 explicitly assumes its
own unproved uniform module-height hypothesis. Brocard classification,
unconditional finiteness, and exclusion of an isolated further index
remain open.

## 2. Research files

- [Integrated D branch](../../branches/D-approximation.md).
- [Original local theory](D3-local-wronskians-theory.md),
  [selected determinant](D3-pade-determinant.md), and
  [denominator arithmetic](D3-arithmetic-exceptions.md).
- [Original computational notes](D3-computation.md);
  [local referee](D3-local-referee.md) and
  [determinant referee](D3-determinant-referee.md).
- [Weighted five-function proof candidate](D3-weighted-five-function-count.md)
  and [multicolumn/minor arithmetic](D3-multicolumn-minors.md).
- [Near-maximal pointwise and occurrence bounds](D3-near-maximal-rank.md),
  [scale-dependent interval and error counts](D3-scale-and-error-counts.md),
  [full modules and weighted lattice experiments](D3-approximant-modules.md).

## 3. Final reproducibility check

The local retained files from the second expansion are available in the
current research environment. The three script Git blob IDs exactly match
their previously committed versions. The following complete JSON stdout
files are now committed, in addition to the earlier summary and its
recorded reproduction hashes. Their Git blob IDs match the retained
local files, including their trailing newline. These are per-configuration
results, not a claim that the JSON alone stores every lattice vector.
The exact vector and determinant tests are executed by the scripts.

| File (under docs/data/) | SHA-256 |
|---|---|
| [D3-module-basis.json](../data/D3-module-basis.json) | b1a067e44490f8c28a4199e1e8b9c6bf141283f62d92ba48a612700f30d7e64b |
| [D3-short-lattice.json](../data/D3-short-lattice.json) | 25bb2d7e880b1887d8b2e9e96cf51b45e30b927e0a1db565085d5df335fe94b8 |
| [D3-budget-checks.json](../data/D3-budget-checks.json) | 48d07135a42b800c62186abe66a3af39705029e238fedae16b7bfc8d6818f732 |

Fresh checks during closeout (Python 3.13.5):
- All three retained scripts compile with py_compile.
- Replayed all 100 canonical basis configurations and all scalar checks:
  nine error-budget choices, endpoint rational margins, and 998 cluster
  constants. Both complete regenerated outputs compare byte for byte
  with the earlier outputs.
- Replayed three weighted lattice cases, chosen as one largest prior
  coefficient-bit-length case at degree four for each t=3,4,5.
  Lists of indices: (0,7,9), (0,3,5,9), (0,1,3,7,9), respectively.
  The exact kernel equations, short-vector counts, rational rank
  certificates, reduced monomial determinants and coefficient bit
  lengths agree with the original recorded cases.
- The full weighted 50-case run was performed in the previous expansion.
  It was not replayed in full during closeout; the retained complete output
  was checked for exact integrity. The earlier finite 70- and 135-triple
  computations also have their original scripts, data and evidence and
  were not rerun in this closeout.
- An exploratory local LLL trial using a different implementation failed
  and is not part of the evidence; the documented exact Fraction LLL
  script is the retained research method. No claim depends on discarded
  transient caches, temporary stdout copies or abandoned scratch trials.

Reproduction from the branch root:
    python3 scripts/approximation/pade_module_basis.py > /tmp/D3-module-basis.json
    cmp /tmp/D3-module-basis.json docs/data/D3-module-basis.json
    python3 scripts/approximation/pade_short_lattice.py > /tmp/D3-short-lattice.json
    cmp /tmp/D3-short-lattice.json docs/data/D3-short-lattice.json
    python3 scripts/approximation/pade_budget_checks.py > /tmp/D3-budget-checks.json
    cmp /tmp/D3-budget-checks.json docs/data/D3-budget-checks.json
    sha256sum docs/data/D3-module-basis.json docs/data/D3-short-lattice.json docs/data/D3-budget-checks.json

The weighted lattice run uses exact rational arithmetic and can be slow.
See [summary](../data/D3-module-experiment-summary.json) for the original
scope and hashes. The earlier reproduction instructions remain in the
individual research notes.

## 4. Mathematical and integration audit

The final author review revisited the weighted box input/output product,
the r-scaled Taylor integrality, removal of inactive columns, rational
Wronskian numerator, Hasse clearing, Cauchy disk and negative evaluation
margins, prescribed-pattern packing, near-maximal rounding and actual
zero multiplicity, the fixed-gap scalar budget, and the weak-Popov
pivot/generation argument. It did not establish an independent referee
pass and no evidence status was promoted.

The algebraic rank and height conditions must remain separate.
The pointwise theorem requires sufficiently large n and its stated
denominator threshold; t and r are fixed. The uniform 5/6 candidate
uses relaxed-order forms, not an asserted small maximal-order basis.
Origin and singular points remain excluded from regular-rank bounds.
Finite lattice successes do not bound an asymptotic successive minimum.

The closeout also repairs integration defects introduced by the expansions:
- Global AI digest reduced from 4356 to 4092 UTF-8 bytes (cap 4096).
- D3 node digest reduced from 3967 to 2581 UTF-8 bytes (cap 3072).
- Final summary notation repaired; the near-maximal lemma's order
  condition is explicitly t-1<=m<t(d+1).
- Full output files linked in the data index and registered as sources.
- Reconstructed the entire generated INDEX.md byte for byte from the
  updated claim rows; 834 claims with no status changes. Parsed the
  committed SQL rows and checked uniqueness of primary keys, all claim
  references, status and source enums, format version and evidence
  requirements, and top-level digest coverage using the repository
  checker's logic. Checked Plain statement/Proof idea labels of all
  D3 derived-claim sections. This was a targeted check in the connector
  environment, not execution of SQLite's actual engine or the full
  workspace checker.

Verification limitations:
The present environment cannot access the full authenticated Git checkout
via direct Git (DNS failure); authenticated GitHub connector reads/writes
are available. The pinned Lean 4.24.0 installation, project-wide test
environment, Ruff/mypy and independent subagent facility are unavailable.
No new full repository test, lint, type-check, Lean build or human review
is claimed. The first run's 284-test pass and seven compiled standalone
Lean integer lemmas remain historical evidence, not closeout results.
The later scalar drafts remain uncompiled and are not integrated as
formalized claims. On integration, run the full project check, Ruff,
mypy, Python tests and pinned Lean audit as appropriate, and have a
fresh reviewer inspect the analytic proof candidates before promotion.

## 5. Handoff to a future reviewer

Priority 1: independently referee D3.11–13 against the primary BPZ paper,
including every degree/height and denominator budget. If correct,
formalize finite packing and arithmetic components; retain correct
scope for the analytic estimates. Review D3.17–23 next. Do not silently
promote conjectures or heuristic claims.

Priority 2: prove or disprove a uniform full-module short-height theorem
from D3.25; control the appropriate last successive minimum in the
saturated, degree-weighted Taylor lattice, or directly produce a short
generating family whose evaluation rank is full at the required points.
The single-vector box proof does not give a basis of equally short rows.
The canonical weak-Popov construction has monomial determinant but
failed the all-row height test on every one of its 100 finite cases;
saturation plus exact LLL succeeded in the smaller 50-case grid.
Neither finding is an asymptotic theorem.

Priority 3: if height control cannot be obtained, characterize an
obstruction using dual lattice bounds, minor content and valuation
profiles. Keep explicit numerical and theoretical evidence separate.
The goal is a better unconditional counting or exclusion theorem;
no new research branch reservation is needed to interpret this handoff.

The branch is to be preserved for later review and integration, without
merging into main in the closeout.
