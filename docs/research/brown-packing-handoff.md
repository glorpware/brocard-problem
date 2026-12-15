# Brown counting: research branch handoff

## Result and evidence boundary

The research establishes the unconditional written bound

$$
B(X)\ll(1+\log X)^3,
\qquad
\limsup_{X\to\infty}\frac{B(X)}{(\log X)^3}
\le\frac{8}{3(\log2+\tfrac12\log3)^2}
=1.72746226\ldots.
$$

The separate polynomial argument gives

$$
\operatorname{card}\lbrace1\le n\le X:P(x)=s\thinspace n!\text{ for some }x\in\mathbb Z\rbrace
\ll_{P,s}(1+\log X)^3
$$

for every fixed `P` in `Z[X]` of degree at least two and every fixed
nonzero integer `s`. Constants are not uniform in changing polynomials.
The rational-coefficient extension requires fixed denominators.

The final register marks C6.1–C6.8 `derived`, following the fresh independent
AI review, and C6.9 `computed` over the retained finite ranges. C6 is an
organizing record. They do not establish
unconditional finiteness, the list of all Brown indices, or a pointwise
exclusion for an isolated large solution. No new theorem is represented
as Lean-verified, externally peer-reviewed, or already published.

Primary manuscripts:

- [Brown assignments, packing, integer blocks and optimized coefficient](../../branches/C-brown-index-count-fourier.md).
- [Polynomial evaluation determinant, multiplicities and exact scope](../../branches/C-polynomial-factorial-count-fourier.md).

## Base, remote reservation, and ancestry

Repository: <https://github.com/glorpware/brocard-problem>.

Research branch: `research/chatgpt-brown-packing-20261210`.

Selected base: `1b9187c444631a7887f18b80a284ffe490832830`.

Selected tree: `28983856e8e79864e2f0d87906ee303d082375ba`.

The GitHub repository API identified `main` as the default branch. Its
branches API returned the above full SHA for `main` and eight research
heads; the Git commit API independently returned the above tree. All eight
research heads were compared to this main: each was ahead with main as
its merge base. Their changed paths did not contain the two proposed
counting manuscripts or the named four Lean modules. The open-PR query
returned no pull requests. Exact heads and comparisons are recorded in
[the provenance manifest](brown-packing-provenance.json).

GitHub returned HTTP 422, "No commit found for SHA", for the requested
checkpoint `9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495`. The branch
`research/factorial-pell-surfaces` was absent from the returned heads.
The checkpoint was also absent from all eight existing Git checkouts
inspected in the authorized workspace. Therefore **no ancestry from that
checkpoint is claimed**. This is the explicitly authorized default-branch
fallback, not an assertion that a local tracking ref proves remote state.

The new name was absent from the live head list. The connected GitHub
integration created the new ref at exactly the selected base, and a
separate Git-ref read confirmed that value. The shell lacked authenticated
access to the private repository. Publication consequently uses the
authorized GitHub tree/commit/ref API with an expected-old-SHA check;
the final remote ref is read again before reporting successful delivery.

The existing local repositories were partial materializations. A fresh
local Git object store was populated only with blobs whose Git hashes
matched the selected tree, and the requested `git worktree add -b` command
created an isolated worktree at the selected base. Further needed source
files were fetched at that exact SHA and hash-verified. Every original
file used for the project checker and this investigation has the selected
version. Unrelated unavailable documents or binary data were not fabricated,
and are preserved unchanged through the remote base tree on publication.

## Inputs that were available, and those that were missing

`AGENTS.md`, `README.md`, `ai/DIGEST.md`, the claim dump, and the relevant
branch and tooling files were read at the base. The base contains 1,296
claims. The referenced owner's `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md` are absent in this environment.
`docs/fable/PACK.md` is absent from the selected Git tree, so there was
no existing compact pack to regenerate. The new `ai/C6.md` is the compact
map for this work.

The two recent supplied text inputs, `Pasted text.txt` and
`Pasted text(1).txt`, were read in full. Both contain the same research
brief reproduced in the user message. They are attributed input for the
candidate Brown proof, not an additional checkout or evidence that a
draft had been registered, reviewed, or compiled.

At this base, C5.1, C5.6, P2.1 and E1.1 exist. The later records
C5.9–C5.11, P2.2, B8.32–B8.33, N4.67–N4.69, I3.9–I3.11 and
R4.19–R4.28 are absent. The input's descriptions of those records were
not silently imported with their claimed statuses. None is needed by
the new counting proofs. In particular, neither the claimed adjacent-pair
cutoff nor coverage from `10^9` to `10^15` enters the proof.

The files `FactorialPairGcd.lean`, `WeightedSignPacking.lean`,
`BrownWindowData.lean`, and `DivisorPacking.lean` are absent from
`lean/Brocard/Analytic/` at the base. This was established before assigning
any formal-source work.

## Independent work and review

The first wave used three isolated workers with the same base SHA:

1. The arithmetic worker received the requested isolated brief without
   the proposed bound or proof sketch. It independently derived exact
   assignment-gcd identities, the extra valuations coming from the
   factorial difference, signed height restrictions, and small-index
   assignment collisions. Its [report](../reviews/brown-count-arithmetic.md)
   distinguishes different indices, different signed roots of one index,
   and identical assignment vectors.
2. The packing worker independently derived the weighted binary Plotkin
   inequality and its parity refinement. It constructed actual closed
   integer blocks, checked all finite endpoint exceptions in its sharper
   local constant, and developed the adaptive one- and two-prime
   asymptotic constants. See [its report](../reviews/brown-count-packing.md).
3. The literature worker checked the primary BPZ paper and later sources,
   compared larger-sieve and Vandermonde methods, and independently
   developed the polynomial determinant proof. See [its report](../reviews/brown-count-literature.md).

A fourth, fresh worker reviewed the complete manuscripts without first
reading those author reports or their verdicts. It initially accepted the
Brown proof and identified four missing addition signs in the polynomial
displayed formulas, with explicit counterexamples to the malformed
versions. It also required an explicit integer hypothesis on `H`.
The author corrected those items and clarified the abstract lemma when
`P(x)=0`; the complete corrected manuscript was returned for rereview.
The journal volume was reconciled to **422**, article 109021.

The [fresh review](../reviews/brown-count-hostile-review.md) records the
final verdict and its precise scope. The final register promotes a written
claim to `derived` only after a passed hostile-referee record exists.
These are independent AI reviews, not human or journal refereeing.

## Proof map

| Record | Mathematical content | Dependencies used in the new argument |
|---|---|---|
| C6.1 | Signed factorial blocks, agreement divisibility, squared-gcd cross-check | A1.1; elementary arithmetic |
| C6.2 | Weighted sign packing, with the empty case separated | Self-contained Gram expansion |
| C6.3 | Explicit short window and integer dyadic covering | C6.1, C6.2 |
| C6.4 | Optimized cubic logarithmic coefficient using primes 2 and 3 | C6.1, C6.2, C6.3 |
| C6.5 | `M^J` divides `a^J` times the Vandermonde determinant; exact floor sum | Self-contained evaluation-basis proof; established machinery attributed to Konyagin–Steger |
| C6.6 | Multiplicity-aware root-class lifting and extra valuation in an integer quotient | C6.5; elementary simple-root lifting |
| C6.7 | Eventual exclusion for a polynomial perfect power | Bertrand's theorem; exact factorial valuation |
| C6.8 | Fixed-polynomial local, dyadic and cumulative counting | C6.5, C6.6, C6.7 |
| C6.9 | Finite consistency and regression checks | The exact programs and stated ranges below; not an infinite theorem |

The benchmark C5.1 is used for comparison, not as a premise of the new
counting theorem. No path in this proof map passes through abc, GRH,
an announcement hypothesis, or a presumed extended Brown search.

## Validation and reproduction

Run from the repository root:

```sh
python3 scripts/brown_count_arithmetic_replay.py
python3 scripts/analysis/brown_packing_synthetic.py
python3 scripts/analysis/brown_polynomial_replay.py
python3 -I scripts/check.py
```

The exact retained results, command exit codes, source hashes and test
environment are recorded in [the validation record](../data/brown-count-validation.json).
All four replay programs completed with exit code 0. After registration and
regeneration, `python3 -I scripts/check.py` reported **0 errors and 0 warnings**.
The register contains 1,306 claims, including the ten new C6 records; no
existing evidence status was changed. The regenerated Lean import and audit
manifests are byte-identical to the selected base.

The arithmetic replay checks 193,420 distinct modular-root pairs for
`2<=Q<=160`, roots in `[-160,160]`, including 2,310 antipodal pairs.
Brute congruence enumeration and a binary CRT construction agree on 620
residue roots. Its separate exact factorial scan through 1,000 recovers
the three known Brown indices and supports 23 signed-pair checks across
baselines 4 through 7. This is not an enlargement of the published search.

The packing replay inspects 131,328 sign-code subsets across three
explicit weight profiles, compares Gram and weighted-Hamming sums,
checks sharp examples with 2–10 rows, certifies the finite window
margins for every `64<=N<=127` using rational logarithm intervals,
and checks 30,421 blocks across 330 clipped dyadic intervals, including
116 final singleton blocks. It uses no factorial values or Brown search.

The polynomial replay independently compares integer elimination of the
evaluation matrix with the exact Vandermonde product, checks the
nonzero integer quotient and its conditioned-prime valuation, and retains
failure controls for bad primes and omitted leading coefficients. Its
exact case counts and ranges are in the validation record: 524,416 floor
identities, 524,160 normalized floor bounds, 1,752 congruence determinants,
2,358 good-prime quotient cases, and 82,886 root-class pair congruences.
It independently reproduces all 56 recorded author-range valuation cases
and confirms six invalid controls. The fresh reviewer's separately written
program also passes 1,857 determinant cases, 2,150 strengthened local cases,
41,419 signed CRT pairs, and 65,535 weighted-sign subsets.

The relevant existing tooling tests are:

```sh
python3 -m pytest -q tests/test_database.py tests/test_cli.py \
  tests/test_render_and_check.py tests/test_restore_script.py tests/test_lean.py
```

They passed **52 tests** under Python **3.12.16** and pytest **9.2.0**,
with one pre-existing environment plugin deprecation warning. The actual
invocation added `src` and the temporary pytest installation to `PYTHONPATH`.
The repository declares Python `>=3.14`; this session's test runtime was
3.12.16. The test report states that difference rather than calling the
runtime pinned. The historical 484-test result was not rerun or inherited
as a new result of this branch.

### Lean and workspace gates

The repository pins `leanprover/lean4:v4.24.0`. No Lean or Lake executable
was found on PATH or at the documented `~/.elan/bin` paths. No pinned
Lean build or standard-axiom audit was performed, and no new claim is
promoted to `formalized`.

The standalone [WeightedSignPackingDraft.lean](../../lean/WeightedSignPackingDraft.lean)
contains no-sorry source for the scalar rearrangement and its zero-case
wrapper. Its exact declarations are
`WeightedSignPackingDraft.scalar_bound` and
`WeightedSignPackingDraft.nat_zero_or_bound`. The file explicitly says
**DRAFT / UNBUILT** and proves only consequences of an assumed scalar
Gram inequality. It does not formalize the factorial arithmetic, the
Gram construction, the global count, or the polynomial proof. It is
outside the registered `Brocard/` modules, so it does not expand the
existing formalized-claim audit by implication.

The owner's full workspace and its checker are absent. The available
project checker was run instead; its actual result is recorded separately.
Generated claim indexes and Lean import/audit manifests are regenerated
through project tooling. With no new registered Lean declaration, the
regenerated Lean manifests are byte-identical to the selected base.

## Remaining mathematical work

The count allows an infinite sequence of widely separated indices.
The elementary example `2^(2^k)` demonstrates the logical gap between
these local/global counting inequalities and finiteness. A pointwise
arithmetic exclusion, or a total bound independent of `X`, remains
necessary. An exact prescribed Pell coefficient still demands more than
divisibility or a first full-conductor return. Neither manuscript claims
to resolve that obstruction.

The polynomial proof also identifies what a naive extension must not do:
it must retain root multiplicities, the nonmonic factor `a^J`, and all
bad-prime valuations in the factorial modulus; it must subtract the
conditioned prime's already-counted valuation in the determinant quotient.
These scope conditions are part of the theorem, not numerical heuristics.

Publication scope is this dedicated research branch. It does not include
merging into main, rewriting another branch, or publishing a paper.
