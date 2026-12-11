# Brown-index counting: evidence and handoff

Investigation label: 2026-12-10. Repository:
`glorpware/brocard-problem`. Dedicated branch:
`research/chatgpt-brown-packing-20261210-r3`.

## Result and evidence status

All logarithms are natural. The strongest Brown estimate established in
this investigation is the unconditional written deduction

\[
B(X)\le \frac{8}{3(\log 2+\tfrac12\log 3)^2}(\log X)^3
       +O((\log X)^2),\qquad X\longrightarrow\infty.
\]

The coefficient is approximately 1.727462255817899. In particular,
`B(X)=O((1+log X)^3)`. The initial explicit theorem needs no unproved
hypothesis: for integers `N>=64` and `0<=H<=N/(10 log(2N))`, a closed
window `[N,N+H]` contains at most `4 log N-1` Brown indices. The manuscript
also supplies an explicit all-X bound with `B(63)` replaceable by 63,
so the proof does not depend on a finite search.

Separately, for every fixed integral polynomial P of degree at least two
and fixed nonzero integer s, the number of indices `n<=X` for which
`P(x)=s n!` has an integral witness is `O_{P,s}((1+log X)^3)`.
Repeated roots, nonmonic polynomials, negative signs and bad primes are
included. Constants are not uniform in P or s. If P has no simple complex
root, the note proves eventual exclusion by a Bertrand-prime valuation
argument, even when its multiplicities have greatest common divisor one.

| Records | Status | What the evidence covers |
|---|---|---|
| C5.40–46 | derived | Full written proofs, checked by a fresh independent AI referee |
| C5.47 | computed | Agreement of two exact programs over the explicitly stated common finite scope |
| C5.48–49 | derived | Separate fresh independent AI review of both refinements and their proof inputs |
| Three declarations in FactorialPairGcdR3.lean | Pinned build and axiom audit | Integer signed-divisibility and nonvanishing core only |

The claims register keeps C5.40 `derived`, with its auxiliary Lean state
recorded separately. No logarithmic estimate, packing theorem, p-adic
clustering theorem, or global counting theorem is claimed to be formalized.
All mathematical authors and reviewers in this investigation were AI
agents. There has been no human mathematical review or journal refereeing.
No priority or optimality claim is made.

## Base selection and missing material

The verified base is
`1b9187c444631a7887f18b80a284ffe490832830`, tree
`28983856e8e79864e2f0d87906ee303d082375ba`, the current default `main`
when inspected. GitHub repository metadata and a complete twelve-head
branch listing established this remote state. The new branch was created
at this SHA and its remote ref was read back. Earlier Brown-named refs
were already occupied, so the collision-checked `-r3` suffix was used.

The requested checkpoint
`9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495` was not available: GitHub's
commit and comparison endpoints returned 404, its named research ref was
absent, and `git cat-file -e` did not find it in twelve authorized local
project snapshots. **Ancestry to that checkpoint was not established.**
The default-branch fallback in the user brief was therefore used explicitly.

The current attachment list was empty. The supplied user message, which
contains the reconstructible argument and named research leads, is
attributed input; no unavailable attachment is represented as read. At
the selected SHA, both proposed counting notes, all four named analytic
Lean modules and `docs/fable/PACK.md` were absent. The new scoped pack
does not purport to restore the checkpoint's full map. Missing claim IDs
are listed individually in [provenance.json](provenance.json); in particular
the checkpoint's adjacent-pair cutoff, archive-routine counterexample,
small-discriminant results and later polynomial-Pell records were not
imported as verified repository facts.

The base held 1,296 claims and 1,533 dependency edges. This investigation
adds ten records and eight edges, yielding 1,306 claims and 1,541 edges.
Existing claim records are preserved. The affected index and Lean import
and audit lists were generated through project tooling; `ai/DIGEST.md`,
`ai/C5.md`, the README and the scoped pack link the new work.

## Proof architecture and the decisive objections

The Brown proof freezes `T=N!/4` for the whole window. Every full prime
power of T lies entirely in one of the coprime neighbors. Choose the signed
root from `a,-a-1` so that the dyadic block divides it. Distinct indices
give distinct integers, though not necessarily distinct sign rows. Equal
assignments imply divisibility of their difference by the corresponding
product of prime powers. The signed height bound gives pairwise weighted
inner product at most `E=H log(2N)+4 log 2`. The aligned dyadic coordinate
has weight `w2=(N-s2(N)-2)log 2`.

Expanding the squared norm of the sum of the rows gives
`K^2 w2 <= K M + K(K-1)E`, hence the local logarithmic bound whenever
`E<w2`. Actual integer blocks, including every truncated final block,
give the global cubic logarithm. Conditioning on the sign at 3 costs two
classes and replaces the aligned weight by `w2+w3`; optimizing a fixed
block-width parameter yields the displayed coefficient.

The strongest objections checked were these:

1. **Negative representatives and the power of two.** The height estimate
   covers both representatives; the modulus loses exactly the factor four.
   The independent arithmetic derivation proves `g^2 | Ru-v`, proves the
   linear expression nonzero, and handles all four side intersections.
2. **Distinctness and vacuous cases.** Only the integers must be distinct.
   At base N=5 the actual indices 5 and 7 have identical rows. Empty and
   singleton families and every terminal block are included explicitly.
3. **Repeated roots.** A degree-d polynomial need not have at most d roots
   modulo a prime power. For example `X^2=0 mod p^e` has
   `p^floor(e/2)` residue roots. The extension uses p-adic root clusters
   with multiplicity-weighted depths instead.
4. **Bad primes.** Deleting their whole factorial parts can lose an
   N-scale quantity larger than the proposed gain. The compactness and
   Hensel argument instead loses a fixed total `sum C_p log p`, independent
   of N. The exceptional set uses the squarefree radical's discriminant,
   including cross-factor resultants.
5. **A necessary repaired hypothesis.** The first integrated standalone
   one-distinct-root corollary omitted degree at least two. The fresh
   referee supplied `P(X)=X, s=1` as a counterexample. The statement,
   proof and claim record now include the restriction. The report retains
   the initial defect and its repair; the register records the corrected
   manuscript's passed reviews.
6. **Finiteness does not follow.** The abstract packing cap is attained
   by balanced synthetic sign matrices and cannot rule out a singleton.
   An infinite set such as `{2^(k^2): k>=1}` obeys a far smaller counting
   bound. A pointwise obstruction or incompatible lower growth theorem
   is still needed for unconditional Brown finiteness.

## Independent review record

The first wave had three distinct assignments at the common base:

- [Arithmetic report](arithmetic-report.md): the worker received the
  isolated arithmetic brief without the proposed counting bound or proof
  sketch. It derived the signed divisibility and intersection restrictions.
- [Packing report](packing-report.md): abstract weighted signs, parity
  extremizers, synthetic data and integer-block summation.
- [Literature and scope report](literature-scope-report.md): primary
  counting hypotheses, larger-sieve comparison, root multiplicities and
  the bad-prime obstruction in the fixed-polynomial extension.

A fresh worker then read the integrated manuscripts and their mathematical
inputs before seeing author verdicts or the earlier reports. Its
[hostile review](hostile-review.md) passed C5.40–46 after the degree repair.
Its final addendum checks the four wording clarifications and the Lean-scope
paragraph, and reverses all five edits in memory to recover the previous
reviewed hashes exactly. The [separate refinement review](refinement-review.md)
passes C5.48–49, with no necessary correction. That reviewer likewise
consulted no previous verdicts. The Lean gate and finite replay were separate
verification assignments.

Final reviewed SHA256 values:

| File | SHA256 |
|---|---|
| branches/C-brown-index-count-r3.md | 36ab3f7d3bf368b094d4d834b8aadcef577c36588f5ef0ff88a121c0c2421f3f |
| branches/C-polynomial-factorial-count-r3.md | 6c31c4365a82d44581a44260573748eb37b7e27c567ef78c2a2f18971b98c6d5 |
| branches/C-brown-packing-refinements.md | b92562750e0bc99490c46aa2e91c29004dc57e776534d116797e00143e44abb2 |
| hostile-review.md | 071f738efc2c5f26c6b18d793be72ec93ab351c89c298c8fe0ffafc522db4551 |

The retained hostile-review copy removes five Markdown hard-break trailing
spaces to satisfy `git diff --check`; all other report bytes are unchanged.
Its original reviewer-produced SHA256 was `a41f4318349ddc7186ed32b5899f9a6b71150b3874ffe9d7bdccd2388738542c`.
The mathematical manuscript hashes above are unchanged.

## Finite computations and Python tests

The primary and independent programs agree on 2,634 admissible weighted sign
families and 5,268 error choices, nine balanced equality constructions
with K=2 through 10, and 171 rational cap choices. Both use exact arithmetic
for this shared scope. The independent checker first completed its own
96,525-family enumeration before reading the primary source; only then
was a comparison adapter written. Its 8,472 signed quadratic pairs, 76
degenerate cases, known Brown examples and local Vandermonde examples
are supplementary one-program diagnostics. The primary Decimal block
diagnostics are likewise finite checks, not an all-range proof.

Both scripts were rerun successfully with CPython 3.14.10. Their SHA256
values are:

| File | SHA256 |
|---|---|
| scripts/analytic/check_sign_packing.py | 7e999bd2b46a4d31a4dbd2e28a8fc93ce28005f79a87785af61d164de70c58f6 |
| scripts/analytic/verify_brown_packing.py | ea154b75e15be2ee1c98b707823860ca54754e8839774bec37e29a2ef75331fe |
| packing-check-results.json | e2e5f62780ee0a8c45aa28dc1ee8e56dd8ddbcdea646dc9ad58433b957c682e7 |
| independent-replay.json | 0ca9aecc5bf6147e1be5676bf6361cecbe11228ed65edb4254ad852f6d07a4e2 |

The primary retained JSON reproduced byte for byte. The independent replay's
mathematical payload reproduced exactly; its final metadata points to the
committed primary script and hash. This distinction is recorded because
the initial independent run used its scratch source path.

The complete default Python suite ran under the required Python >=3.14
with the project's pinned pytest 9.2.0: **483 passed, 1 deselected in
61.08 seconds**, exit 0. The default configuration excludes tests marked
integration, network or gui; Lean was checked separately below. An earlier
51-test focused run also passed under host Python 3.12, but the reported
full-suite result is the compatible 3.14 run.

Reproduce from the project root with Python 3.14 or later:

```sh
python3 -I scripts/check.py
python3 scripts/analytic/check_sign_packing.py
python3 scripts/analytic/verify_brown_packing.py --compare scripts/analytic/check_sign_packing.py
PYTHONPATH=src python3 -m pytest -q
```

The actual full-suite invocation added the isolated pytest dependency
directory to `PYTHONPATH` and used the provisioned CPython 3.14.10 executable;
neither installation changed the repository's runtime dependencies.
The final repository consistency check returned **0 errors, 0 warnings**;
its stdout is [repository-check.txt](repository-check.txt). An earlier
integration check identified the required node-digest metadata header;
that formatting issue was corrected before the successful final check.
[test-results.json](test-results.json) records the executed test commands
and their observed summaries.

## Pinned Lean gate

The project pins `leanprover/lean4:v4.24.0`, Lean commit `797c613`,
and mathlib revision `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`.
All nine dependency revisions in `lake-manifest.json` were verified.
The auxiliary module build and targeted standard-axiom audit passed.
The first full build passed all 7,689 jobs without errors or warnings.
After the final header-only source edit, the exact-source incremental
full build and both final audits also passed.

The three added public declarations are:

```text
Brocard.Analytic.factorial_pair_gcd_core
Brocard.Analytic.factorial_pair_linear_ne_zero
Brocard.Analytic.factorial_pair_gcd_core_nonzero
```

Each targeted audit reports only `propext`, `Classical.choice` and
`Quot.sound`. The generated whole-register audit requests 337 distinct
declarations for 337 Lean-backed claims, including the third declaration
above for C5.40. The audit coverage is the registered declarations, not
every auxiliary declaration in every module. The extra targeted audit
covers all three declarations added here.

| Final command | Exit | Duration | Scope |
|---|---:|---:|---|
| lake build | 0 | 13.78 s | Full default target, 7,689 jobs; final source rebuilt |
| lake env lean Audit.lean | 0 | 83.77 s | All 337 requested registered declarations |
| lake env lean FactorialPairAudit.lean | 0 | 5.08 s | All three new auxiliary declarations |

There were zero missing declarations, extra declarations or rejected axiom
sets. All 385 Lean source files in the isolated build project matched the
final shared checkout before and after the gate. The complete source
inventory is [final-source-sha256.json](final-source-sha256.json); this is
an input-integrity inventory and does not assert that standalone draft
files outside the default target were compiled. The exact final new
module hash is `b8e3c0c01a0c8080c6582c29ad845f297fafe8f29fe7a34c4cd9019ef6515955`.

[verification-evidence.json](verification-evidence.json) retains the exact
commands, versions, dependency revisions, durations and output hashes.
[final-full-axiom-report.json](final-full-axiom-report.json) gives every
reported axiom set, parsed and judged with the project's own functions.
The completed logs are [final-full-build.log](final-full-build.log),
[final-full-axioms.log](final-full-axioms.log) and
[final-factorial-pair-axioms.log](final-factorial-pair-axioms.log).
Earlier interrupted runs are not success evidence. The recorded absolute
paths identify the isolated session build; the copied files here preserve
the exact log bytes and source hashes.

Reproduce using the pinned toolchain from the `lean` directory:

```sh
lake build
lake env lean Audit.lean
lake env lean ../docs/research/brown-packing-2026-12-10/FactorialPairAudit.lean
```

After this gate the integrator used `database.set_lean_state` and
`database.write_dump` to mark only C5.40's declaration built. The broader
claim remains `derived`. Regenerating the imports and audit list left
their already-audited bytes unchanged.

## Literature scope

The primary BPZ theorem and sharper remark were read at the
[arXiv text](https://arxiv.org/html/2204.08423v1) and indexed journal pages
hosted by Oxford. Theorem 1.1 covers fixed integral P of degree at least
two and fixed nonzero integral s, with exponent 33/34 in dyadic intervals;
Remark 1.4 supplies `12 sqrt(2)-16+epsilon`. No squarefreeness or monicity
restriction is present. Citation:
[DOI 10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021).

The Brown inequality is also a direct specialization of
[Gallagher, A larger sieve, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf).
Use every level `p^j | T`, each with weight `log p`, one occupied residue
class at dyadic levels and at most two at odd levels. The resulting ratio
is exactly `(M-E)/(w2-E)`. The manuscript proves the needed inequality
directly rather than making the sieve paper a proof dependency.

The later-literature search included primary 2025 papers by Novakovic and
Naciri, a restricted 2024 publisher abstract and a 2026 function-field
publisher abstract. The detailed report states which texts were actually
opened, which were only indexed and which proofs were not audited. No
retrieved primary theorem displaced the unrestricted published benchmark.
This is a limited literature search, not an exhaustive priority determination.
Unopened 2026 indexed metadata was not used as mathematical evidence.

## Checkout and delivery limitations

The fresh isolated worktree was created at the selected full base SHA with
the requested `git worktree add -b` workflow. Restored tracked bytes were
verified against Git object hashes. Ten unrelated binary U3 certificate
parts returned connector payloads whose bytes did not match the tracked
hashes; those files were excluded from the sparse worktree and preserved
unchanged in its index and the remote base tree. No claim is made to have
replayed those binary certificates. Their paths and hash mismatches are
recorded in provenance.json.

The owner's full workspace and its checker were unavailable: the referenced
workspace AGENTS.md and rules files were not present in this environment.
The repository checker, complete default Python suite and pinned Lean gate
are the checks performed here. No stronger workspace-wide check is claimed.

Ordinary git HTTPS and gh authentication were unavailable, while the
connected GitHub Git-data API was writable. Delivery therefore uses the
reviewed staged file set, Git blobs and a tree based on the verified base,
a commit whose sole parent is that base, and a non-forced ref update with
the expected previous SHA. The returned commit must be read back from
GitHub before reporting successful delivery. The final chat handoff gives
that remote-confirmed SHA and its branch and commit URLs. No merge or
publication is included.

## Remaining mathematical task

The count leaves the existence of an isolated large Brown solution open.
In the factorial Pell formulation, the coefficient must equal the prescribed
factorial-derived value; divisibility or a return at a conductor does not
settle that equality. This investigation neither proves unrestricted
finiteness nor supplies a largest Brown index. It also does not close the
finite interval required by the missing adjacent-pair classification work.

The next useful result would be a pointwise obstruction valid for every
sufficiently large index, or a structural theorem forcing any infinite
family of Brown indices to violate the established counting bound.
