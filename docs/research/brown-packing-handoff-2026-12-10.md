# Brown index packing: reviewed research handoff

## Result and evidence status

This branch records an unconditional written proof of

$$
B(X)=\operatorname{card}\lbrace n\in\mathbb Z_{>0}:n\le X,
n!+1=m^2\text{ for some }m\in\mathbb Z\rbrace
\ll(1+\log X)^3\qquad(X\ge1).
$$

It also records a separate extension: for every fixed polynomial
$P\in\mathbb Z[x]$ of degree at least two and fixed
$s\in\mathbb Z\setminus\lbrace0\rbrace$,

$$
\operatorname{card}\lbrace n\in\mathbb Z_{>0}:n\le X,
P(x)=s n!\text{ for some }x\in\mathbb Z\rbrace
\ll_{P,s}(1+\log X)^3.
$$

These are **`derived` claims** in the project's vocabulary: written
deductions that passed fresh independent AI hostile review. They are not
classified as `published` or `formalized`, and no person has reviewed them
in this investigation. The six new records are C5.20–C5.25.

No abc, GRH, announcement, or search cutoff enters either proof. Neither
bound proves finiteness, identifies the largest solution, or classifies all
Brown indices. The polynomial implied constant and threshold depend on
the entire fixed polynomial and multiplier; no uniformity for varying
coefficients, degree, or multiplier is asserted.

The exact reviewed manuscripts are retained unchanged, including their
submission-stage headings. The completed review status is recorded here,
in the referee reports, and in `claims.sql`.

## Source and base selection

Repository: `glorpware/brocard-problem`.

Research branch:
[`research/chatgpt-brown-packing-20261210-review2`](https://github.com/glorpware/brocard-problem/blob/main/docs/research/brown-packing-handoff-2026-12-10.md).

Selected base:
[`1b9187c444631a7887f18b80a284ffe490832830`](https://github.com/glorpware/brocard-problem/commit/1b9187c444631a7887f18b80a284ffe490832830).

Base tree: `28983856e8e79864e2f0d87906ee303d082375ba`.

The authenticated GitHub integration returned `main` as the default branch
and the selected SHA as its current head. The GitHub commit endpoint
confirmed the tree above. The branch listing contained the existing
`research/chatgpt-brown-packing-20261210` at that same SHA; the new suffix
was absent and the integration successfully created the new branch at
the selected base. No existing branch was moved.

The checkpoint named in the brief,
`9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495`, was **not available**:
GitHub's commit endpoint returned HTTP 422, `No commit found for SHA`;
`research/factorial-pell-surfaces` was absent from the live branch list;
and the accessible repository object stores did not contain the commit.
Therefore ancestry from that checkpoint could not be established. This
run uses the explicitly authorized default-branch fallback. It does not
claim that the selected base descends from the missing checkpoint.

The GitHub branch and tree observations are preserved in
[`brown-packing-provenance.json`](../data/brown-packing-provenance.json).
The local Git tree was reconstructed and verified against the exact
GitHub tree hash. Available baseline files were accepted only after their
Git blob hashes matched the selected tree; further proof, tooling, and
test files were fetched at the pinned SHA. The final materialized
baseline subset contains 677 hash-verified files. Missing unrelated
baseline files remain absent locally; they are preserved in the remote
tree by using the verified base tree when committing the reviewed changes.

An isolated worktree was created using the required command:

```sh
branch='research/chatgpt-brown-packing-20261210-review2'
base_sha='1b9187c444631a7887f18b80a284ffe490832830'
workdir='/workspace/scratch/038dbe1e0741/brown-packing'
git worktree add -b "$branch" "$workdir" "$base_sha"
```

The local origin is
`https://github.com/glorpware/brocard-problem.git`.
Shell Git has no GitHub credential in this host; authenticated repository
reads and final writes use the GitHub integration. The delivery procedure
creates a tree and commit, advances only this dedicated ref with an
expected-head check, and reads the ref back. A push is reported to the
owner only after the returned commit SHA and remote ref SHA agree.

### Authoritative files and missing material

`AGENTS.md`, `README.md`, `ai/DIGEST.md`, the baseline `claims.sql`, and
the relevant proof records were read. The owner-workspace
`~/workspace/AGENTS.md`, `~/workspace/rules/mathematics.md`, and its
workspace checker are not present on this host.

The baseline contains 1,296 claims and 1,533 dependency edges. It does
not contain `docs/fable/PACK.md`, either draft counting note named in
the brief, or any of these four modules:

- `FactorialPairGcd.lean`
- `WeightedSignPackingEnergy.lean`
- `BrownWindowData.lean`
- `DivisorPacking.lean`

In particular C5.10–C5.11, P2.2, B8.32–B8.33, N4.67–N4.69,
I3.9–I3.11, and R4.19–R4.28 are unavailable at this base. Their descriptions
in the owner's brief remain attributed inputs, not imported verified
claims. The present proof does not depend on them. New identifiers start
at C5.20 to avoid reusing the unavailable C5.9–C5.11 range.

Both supplied attachments, `Pasted text.txt` and `Pasted text(1).txt`,
were read completely and contained the same 12,509-byte research brief.
An exact text copy is retained as
[`brown-packing-owner-brief-2026-12-10.md`](brown-packing-owner-brief-2026-12-10.md),
SHA-256 `2ab8b3af6fc576a2b025cad4fecabfebdd4537d08aeb8712acf49a958f146cde`.
No separate candidate manuscript was attached. No contemporaneous
uncommitted work from another session was adopted.

## Proof map and objections tested

| Claim | Content | Logical inputs | Evidence |
| --- | --- | --- | --- |
| C5.20 | Exact signed agreement/disagreement gcd identities; squared-gcd divisibility and nonvanishing | Consecutive-factor identity A1.1 | Independent blind arithmetic derivation, fresh hostile review, two finite methods |
| C5.21 | Weighted aligned-coordinate packing, with empty-case and parity qualifications | Squared-norm expansion | Independent abstract derivation, fresh hostile review, two exact finite methods; scalar Lean source remains draft |
| C5.22 | At most `4 log N` Brown indices in the closed interval `N..N+H` for `N>=64`, `H<=N/(10 log(2N))` | C5.20, C5.21 | Fresh hostile review of all constants and signed choices |
| C5.23 | `B(X)=O((1+log X)^3)` | C5.22, explicit integer covering | Fresh hostile review of last blocks, floors, ceilings, and dyadic sum |
| C5.24 | Same order for every fixed `P,s` of the stated scope | Factorization, simple-root lifting, weighted Cauchy–Schwarz, Vandermonde divisibility | Separate fresh hostile review, including repaired endpoint statements |
| C5.25 | Failure of arbitrary one-good-prime grouping after bad primes are discarded | Exact leading-coefficient calculation | Separate fresh hostile review; explicit example `P=x(x-2)` |

The Brown proof orients the roots so the entire power of two in `N!/4`
has the same assignment. Agreement products divide a nonzero signed-root
difference. The absolute bound valid for **both** signed representatives
gives the pair ceiling `H log(2N)+4 log 2`. The squared norm of the sum
then supplies the row bound. A full integer cover is essential: a closed
block of diameter `h` advances the next starting point by `h+1`.

The most serious arithmetic objections were checked explicitly: root
signs, the missing power of two that would arise from encoding at the
wrong modulus, distinct indices versus distinct codewords, same-index
antipodes, anchors above an encoded index, and the zero-row case. The
`N=5` codeword collision is retained as a concrete warning against a
stronger unjustified injectivity claim. None defeats the stated theorem.

For the polynomial extension, the initial one-prime shortcut is genuinely
insufficient in the stated generality. Removing a fixed set of bad primes
loses order `N` mass. With `P=x(x-2)`, discarding 2 and grouping at 3
gives `N log(3/4)/4<0`, even before allowing a positive window length.
Repeated roots also supply depth `ceil(v_p(N!)/e)`, not the full exponent.

The repaired proof keeps root multiplicities in a weighted collision
estimate. A sufficiently large **fixed finite set** of good primes gives
an order `N` gain larger than the complete bad-prime loss. The set and
number of label groups depend only on `P,s`. The final review required
explicit statements for `N>=max(S)`, `K=0`, and the integer cover; those
were added and reread before approval. The one-distinct-root case is
separated and excluded eventually by a prime of factorial valuation one.

## Independent work and exact reviewed objects

The first wave used three workers on the same selected SHA. The arithmetic
worker received only the isolated arithmetic question, without the proposed
bound or proof sketch. The packing worker received the scalar packing
problem and window estimates. The literature worker checked primary
sources and the polynomial scope. Their reports are retained in
`docs/reviews/brown-*-independent-2026-12-10.md` and
`docs/reviews/brown-literature-scope-2026-12-10.md`.

Two subsequently launched fresh referees received the integrated
manuscripts and named inputs without the preceding workers' reports or
verdicts. Both reconstructed the proofs and returned a per-claim pass.

| Reviewed manuscript | SHA-256 | Fresh report |
| --- | --- | --- |
| `branches/C-brown-index-count-reviewed.md` | `4395cd27d081b48ba54560c6c6f31804939ebc0a76066fbf9f9d8b8babf396f8` | [Brown hostile review](../reviews/brown-count-hostile-2026-12-10.md) |
| `branches/C-polynomial-factorial-count-reviewed.md` | `9cb4641e6e82f3145713200660eb6a71ce1821a2a8441d3439b09cfd74928cf2` | [Polynomial hostile review](../reviews/polynomial-count-hostile-2026-12-10.md) |

Additional constant optimizations and an abstract sharpness discussion in
the packing worker's report are supplemental research notes. The registered
Brown theorem uses the simpler, independently reviewed `4 log N` bound.

## Verification and reproduction

| Check | Actual result | Scope |
| --- | --- | --- |
| `python3 -I scripts/check.py` | **0 errors, 0 warnings** | Claim evidence, generated indexes, branch translations, source ownership, digests, database consistency; not a Lean build |
| Focused tooling tests with Python 3.14.10 and pytest 9.2.0 | **52 passed** | Database, CLI, rendering/checker, Lean-tool wrapper, database restore |
| Arithmetic worker replay and independent CRT replay | **5,545 ordered root pairs agree**, all moduli 1–256 | Exact assignment/gcd identities; the independent programs enumerate residues versus unitary-divisor CRT roots |
| Rational packing replay and independent doubled-integer replay | **3,165 eligible ceiling checks agree** | 81 weight choices, 256 row subsets per choice, 1,947 eligible subsets; empty/singleton and zero-weight cases included |
| Further exact checks | **3,720 signed squared-gcd cases passed** | `-100<=u<=100`, excluding 0 and -1, all integer ratios 2–1000 whose paired quadratic has integer roots |
| Integer-cover checks | **12,936 blocks passed** | Dyadic exponents 6–60, including a singleton last block; endpoint checks are exact, decimal logs select diameters |
| Repeated-root stress test | **20 cases passed** | `x^2 mod p^e`, `p=2,3,5,7`, `1<=e<=5`; full-depth root-count shortcut rejected |
| Pinned Lean build and declaration audit | **Unavailable** | `claims lean-verify` stops with `FileNotFoundError: lake`; no Lean or elan executable is installed. No changed claim was promoted to `formalized` |
| Full legacy test suite | **Not completed** | Collection stops on a missing unrelated baseline script in this partial materialization (`scripts/side/character_core_crt.py`). This is not reported as a full-suite pass |
| Owner-workspace checker | **Unavailable** | This host is not the owner's full workspace; checker and referenced workspace rules are absent |

The initial Python 3.12 tooling pass also had 52 passing tests; Python
3.14.10 was then provisioned and the focused suite rerun successfully to
respect the project's Python requirement. The original baseline's report
of 484 tests and its earlier Lean audits is not reused as verification of
this branch.

The new Lean file contains
`Brocard.Analytic.weighted_sign_packing_of_energy` and
`Brocard.Analytic.weighted_sign_packing_card_bound`. It has no `sorry` or
custom axiom declaration, but remains **uncompiled draft source**. It
formalizes neither the factorial encoding nor the full counting theorem.

Reproduce the mathematical finite checks with standard-library Python:

```sh
python3 scripts/analytic/brown_assignment_replay.py
python3 scripts/analytic/weighted_sign_packing_check.py
python3 scripts/analytic/brown_packing_independent_verify.py
```

Their retained outputs are the three `docs/data/brown-*-replay.json` files.
The focused test command, in an environment with the pinned pytest, is:

```sh
PYTHONPATH=src python3 -m pytest -q tests/test_database.py tests/test_cli.py tests/test_render_and_check.py tests/test_lean.py tests/test_restore_script.py
```

All claim changes were made through the project's `brocard_tools.database`
functions, with its normal evidence checks and dump writer. The generated
`INDEX.md`, `lean/Brocard.lean`, and `lean/Audit.lean` were regenerated;
the C5 digest and main digest were refreshed. There is no compact fable
pack at the selected base to refresh. An independent before/after row
comparison found every original database row preserved: six claims, four
dependency edges, six reviews, two finite-computation evidence records,
and ten source records were added.

## Literature and remaining obstruction

The primary journal version of Bui–Pratt–Zaharescu, Theorem 1.1 and Remark
1.4, was read and confirms the benchmark in C5.1. Gallagher's original
Theorem 1 was read to check the prime-power weighting. The later-literature
scope search is documented separately; it is not an exhaustive priority
certification. The cubic logarithm is registered as this branch's reviewed
deduction, not as a theorem attributed to either source.

At one row, the Brown packing inequality is just `w_2<=M`. This remains
compatible with a single arbitrarily large Brown solution. An infinite
exponentially sparse set can also satisfy every counting estimate proved
here. A further unconditional result would need an eventual obstruction
to an individual solution, an upper bound for its index, or a proved
mechanism that forces enough nearby solutions to contradict the count.
No such implication is claimed in this branch.
