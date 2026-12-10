# Handoff: explicit exponent-64 Padé triple cutoff

Branch: `research/side-pade-triple-cutoff`.
Base main: `1b9187c444631a7887f18b80a284ffe490832830`.
Reservation: `600d7ce39638eaccbcd7298ff8de709f8b3fabd3`.
Proof and exact-program milestone: `88cfaa21785673e87fd16213036c268ace0ad530`.
Merging is left to the owner. No other branch was modified.

## Strongest result

For positive even gaps beta1<beta2 and B=beta2-1,

\[
 n\ge(16B)^{64B}
 \quad\Longrightarrow\quad
 n,n-\beta_1,n-\beta_2\text{ are not all Brocard indices.}
\]

This is an unconditional written proof with two independent AI
hostile-referee passes. It improves the prior unreviewed exponent-96
cutoff. For example, n,n-6,n-12 are excluded together once n>=176^704,
instead of the old 176^1056 endpoint. The proof also gives an explicit
threshold above which every window of fixed integer width W contains
at most four solution indices.

The qualitative fixed-window phenomenon was already established by
Berend–Osgood (1992), Lemma 2. BPZ (2023) gives the published counting
benchmark. The work here supplies explicit constants and verified
repository evidence, without a global novelty claim.

## What changed in the registry

| Claim | Final status | Scope |
| --- | --- | --- |
| D3.11 | derived | Full weighted-box construction and five-function specialization, independently reviewed |
| D3.20 | derived | Earlier exponent-96 cutoff, now a consequence of D3.27 |
| D3.26 | derived | Finite Padé inequality with exact Hasse denominator and inactive-column treatment |
| D3.27 | derived | Exponent-64 triple theorem and explicit window corollary |
| D3.28 | computed | 5,292 dual coefficient identities and 13 independently checked scalar values |

D3.26 depends on D3.11; D3.27 depends on D3.26; D3.20 now depends
on D3.27 instead of the broad unreviewed D3.17 claim. No mathematical
theorem depends on the finite experiment as a substitute for proof.
D3.12–D3.13, the full D3.17, D3.19 and D3.25 retain their previous
heuristic status. No new `formalized` status is recorded.

Immediately before registration, all live branch heads and complete
claim-database patches against main were inspected. D3.26–D3.28 were
unused and no active branch modified D3 claims. The exact heads and
inspection results are in
[D3-triple-registration-heads.json](../data/D3-triple-registration-heads.json).
The new isogeny, exponent-capacity and signed-witness plans were also
read; their deliverables are mathematically distinct.

## Proof and reviews

- [Self-contained proof](D3-explicit-triple-cutoff.md): weighted integer
  boxes, Wronskian multiplicity, exact denominator, factorial reduction,
  complete endpoint arithmetic and limitations.
- [Independent review records](D3-triple-cutoff-reviews.md): two agents
  separately accepted the complete new theorem. The reviewed authored
  snapshot is retained in the proof milestone, with SHA-256
  `bccac140674eb262f4816dd90fb03a88f4b1136b4fb9da5b2daf1d0f80f71b17`.
- [Branch claim summaries](../../branches/D-pade-triple-cutoff.md).

The decisive bound is

\[
 1\le3n^{-31n/20000}+n^{-3n/5000}<1.
\]

It follows from d=floor(343n/1000), delta=ceil(d/(5B)), a uniform
height estimate log H<(6/25)d log n, the full prefactor exponent
below (29/20)d, and remainder decay above (35/12)d. Floors, ceilings,
the minimum B=3 and all growing-parameter dependencies are retained.

## Reproduction

The standalone programs require only Python's standard library. From
the repository root:

```sh
python scripts/analysis/verify_pade_hasse.py --check docs/data/D3-pade-hasse-verification.json
python scripts/analysis/pade_triple_budget.py --check docs/data/D3-pade-triple-budget.json
python scripts/analysis/verify_pade_triple_budget.py --check docs/data/D3-pade-triple-budget.json
```

The first command compares a dense rational differential recurrence with
an independent sparse shifted-binomial expansion. Its 5,292 identities
cover r={2,3,4,6}, B=1..6, J=0..B, k=0..6, monomials of degrees
0..4, a signed polynomial and zero. The separate 29 active-subset
rank regressions are exact-elimination diagnostics; the uniform rank
theorem rests on the written proof.

The second command reproduces the Fraction-based scalar certificate.
The third imports neither that producer nor Fraction: it uses integer
pairs, gcd reduction and cross multiplication, and also checks uniform
endpoint polynomial implications by positive translated coefficients.
Its retained output is
[D3-pade-triple-budget-integer.json](../data/D3-pade-triple-budget-integer.json).

Retained controls show the precise failure of weaker normalizations:

- With r=2, B=J=1, P=1, k=1, the unscaled normalized Hasse value is 1/2.
- Replacing r^(2k) with r^k gives 3/2 at k=2 in that example.
- With r=2, B=3, J=1, P=1, k=1, the cleared polynomial is
  2-10z+12z^2. The shortened degree exponent d+k is insufficient;
  at 1/7 it leaves 40/7, whereas the correct exponent gives 40.
- The first conservative degree choice d=floor(17n/50) left a positive
  second-error budget 19n/5000 under the retained coarse bounds.
  This is a failed budget, not a counterexample to the older theorem;
  the revised degree in the proof makes both terms negative.

The mathematical artifacts and retained results are listed with hashes
in [D3-triple-validation.json](../data/D3-triple-validation.json).
The root agent reran all three commands, verified byte-for-byte
reproduction, and confirmed rejection of a deliberately corrupted scalar
certificate. All 1,299 registry records satisfy the tool's evidence
requirements; foreign keys, generated index, changed translations and
materialized digests were checked.

## Formalization and environment limits

[PadeTripleBudget.lean](../../lean/Brocard/Approximation/PadeTripleBudget.lean)
contains the exact final linear scalar implication, without `sorry` or
new axioms. It is an **uncompiled draft**: Lean, Lake, elan and the pinned
Lean 4.24.0 executable are unavailable. It does not formalize the analytic
Padé theorem and is not imported into the registered build root.

The checkout is sparse, reconstructed from exact main objects. Direct
Git credentials are unavailable, while the authenticated GitHub connector
supports publication. Published tree hashes, commit objects and remote
branch heads were read back. A full project check and Lean axiom audit
were not run; targeted validation is not presented as those gates.

## What remains open

This theorem excludes sufficiently late prescribed triples; it allows
isolated solutions and arbitrarily sparse hypothetical infinite sets.
It does not extend any numerical Brocard search range, establish
unconditional finiteness, or verify the proposed 5/6 counting bound.

The important remaining Padé obstruction is uniform height control of a
complete family of short approximants that has full rank at the evaluation
point, as posed in D3.25. That could reduce or remove the derivative
denominator cost. The present branch settles the finite rank/denominator
implication but does not prove that height hypothesis.
