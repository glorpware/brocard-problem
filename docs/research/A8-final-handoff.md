# A8 cubic forced-residue exploration — final handoff

This handoff records the research branch at its published tip. The [evening integration review](evening-integration-2026-12-10.md) gives the subsequent proof reviews, build results and corrections.

Date: 2026-12-10. Research complete for this assigned exploration, not a
complete solution to the cubic subclass or the Brocard–Ramanujan problem.
Branch: research/a8-cubic-forced-residue-gap. Main was not modified.

Immutable original base: fbbc55d9492c906d889f8704c818c675826cd9e4.
Research history before this final documentation/formatting commit:

- 482f3ae0bbef7adb796b469e0fcb3bd0962088f5: A8.63–70, signed Wilson family,
  power-of-two depth, finite certificates, forced-residue limitations.
- 3d921495668d2b293ce255a40a200723ecfc6859: A8.71–77, quotient-band depth,
  fixed-offset rank, 30,000-index frontier, candidate analytic cutoff.
- 611aeb936ecc9405bbe3413e2dfdd5ae223a192a: A8.78–86, integral Kummer rank,
  trace parity capacity, triple Wilson tests, conditional witness bounds.

All three research commits are ancestors of the finalization commit. The
original base is the unchanged main reference at the final audit. Read
the final branch reference (not an invented self-referential commit SHA)
to identify the resulting handoff commit.

## 1. What the exploration established, and its status

Write N=n!/4 for n>=4 and f(t)=t^6-t^3. A signed integer t with
|t|>=2 satisfies f(t)=N exactly when one of the normalized consecutive
factors of N is a cube. The full forced divisor D is as in A8.57; for
r_k its unique lifted residue in the class 1 mod D, put
s_k=min(r_k,D^k-r_k). The condition 7*s_k^6<=8N is necessary; the
reviewed exact-decision equivalence uses D^k>N. A unique small candidate
alone is not sufficient. Neither a witness for this cubic subclass nor
the Kummer classification implies unrestricted Brocard exclusion.

| Claims | Evidence status | Result and boundary |
| --- | --- | --- |
| A8.63 | published (source-read) | Classical criterion for 2 to be cubic modulo p; opened Wewers lecture notes, not a new journal-reviewed theorem. |
| A8.64–66 | derived | Signed Wilson obstruction at n=p-1; n=3q^2 with 3 not dividing q and n+1 prime; power-of-two subfamily n=3*2^m, m>=6, rejection by depth m+1 if Wilson rejects. Reviewed by a fresh AI referee, not a human. |
| A8.67 | computed | 17 selected exponents $m$ for which $3\cdot2^m+1$ is prime; 15 offset-one exclusions, two passing controls. The family with 13<=h<=9500 and n=3*4^h, n+1 prime is specified by .65–66, not enumerated. No infinitude claim. |
| A8.68 | derived | Arbitrarily prescribed depths with small residues for nonfactorial inputs, both signs; unique-candidate false positive. This is a limitation of general lift arguments, not a factorial counterexample. |
| A8.69 | computed | Both methods agree on 27 roots at the nine historical survivors, 15 synthetic constant-distance cases, seven unique-candidate false positives, one next-depth transition. |
| A8.70 | heuristic, Lean draft | Two modular declarations compiled and passed scoped axiom audit in the first session; full integrated Lean gate not run. |
| A8.71 | heuristic | Written sufficient full-decision depth O(log n/log log n); for L=log n>=32, ceil(3L/log(16L)); no first-failing-digit theorem. |
| A8.72–74 | heuristic (.72,.74), computed (.73) | Exact fixed-offset density/trace criterion and fixed-width asymptotic; two-method trace checks d=2..512, now subsumed by .80. |
| A8.75 | computed | All 30,000 indices 10^15+10001..10^15+40000 have cubic witness offsets <=842 and separately ordinary quadratic witnesses <=929. |
| A8.76–77 | heuristic (.76), computed (.77) | Written candidate cubic tail log n>=5500 and dual exact rational scalar certificate. Analytic assembly remains unreviewed; reviewed A8.61 cutoff is still log n>=13500. |
| A8.78–79 | heuristic | Written local-global and exact prime-density classification for integral odd-prime powers, and parity capacity giving non-effective eventual exclusion of Wilson trace exceptions. |
| A8.80 | computed | Trace m=1..10^8 (d=m+1): 203 parity survivors for m>=4; all 206 residual/boundary cases fail both exact and modular checks. Not a new scan of the cubic factorial equation. |
| A8.81–83 | heuristic (.81,.83), computed (.82) | Triple offset correlation, 19 further distinct cubic-specific witnesses, 13 neighboring-index depth margins. |
| A8.84–86 | conjecture (.84), heuristic (.85,.86) | Dedekind GRH explicitly assumed in .85/.86: conditional polynomial witness ceiling for square-discriminant cubic nonsolutions; growing-window liminf lower bounds 11/18 and 2/9. No density-one/all-index claim. |

In total A8.63–86 comprise 24 added claims: one published/source-read,
four derived, seven computed, eleven heuristic (one has a Lean draft),
and one conjecture. No additional formalized claim. All pre-existing
claims and evidence records have been preserved. The mathematical
research in the three notes remains the detailed source of the
arguments; this is a finalization audit, not a new independent referee.

## 2. Exact coverage and noncoverage

- Existing A8.56 dual scan excludes the cubic subclass through 10^8;
  it was not rerun or extended as a continuous cubic scan in this branch.
  The nine historical joint capacity survivors were independently replayed.
- A8.67 and A8.82 together certify 34 distinct selected cubic exclusions
  at indices of the form 3*2^m+1-d for d in {1,2,3}, over the 17 listed exponents $m$ for which $3\cdot2^m+1$ is prime. These are additions relative to the selected set,
  not a claim that no other branch or prior result covers them. The
  previously passing offset-one controls are not relabeled as failures.
  The offset-two and offset-three witnesses pass the ordinary square
  test at those particular primes. The selected indices are all in
  10^8<n<exp(5500); no huge factorial/residue was constructed.
- A8.75 extends I5.1's independently certified frontier immediately above
  10^15 by 30,000 indices, so the two separate adjacent intervals cover
  10^15<n<=10^15+40000. The ordinary witnesses on the new interval give
  unrestricted Brocard exclusion by their own quadratic test.
  The prior reported search below 10^15 was not independently audited.
- A8.80 concerns only the trace equation
  (w-1)^2(w+2)=4*(-1)^m*m!; no integer solutions for m=1..10^8
  by the capacity and exact residual tests. The non-effective eventual
  exclusion in .79 still leaves a possible finite middle range.
- The reviewed analytic cubic tail is log n>=13500. The arithmetic
  margins for the proposed log n>=5500 pass, but they alone do not
  justify replacing the reviewed cutoff. Neither cutoff plus the finite
  work closes the cubic gap. The GRH-conditioned results do not close it.

## 3. Reproduction and retained evidence

The earlier notes contain complete commands, source locators, and
proofs:

- [First session verification](A8-forced-residue-gap-verification.md)
  and [hostile-referee report](../reviews/A8-forced-residue-gap-referee.md).
- [A8.63–70](../../branches/A8-cubic-forced-residue-gap.md).
- [A8.71–77](../../branches/A8-cubic-gap-deepening.md).
- [A8.78–86](../../branches/A8-cubic-rank-and-trace.md).

For A8.67, .69, .70, follow the first session verification commands,
including both exact prime methods, both forced-root methods,
eleven malformed-certificate rejection checks, and the scoped
Lean commands. The first session retained the full two identical
root-regression JSON payloads, complete prime records and TSV,
certificate negative tests, Lean scope JSON and axiom log.

Run subsequent independent finite checks from the repository root
with Python (tested 3.13.5 for continuations), C++20/g++14.2.0 and
GMP. Method B of cubic_frontier.py also requires SymPy (tested 1.14.0).
Run Python without -O so assertions remain enabled.

    out=$(mktemp -d)
    python3 scripts/arithmetic/cubic_wilson_rank.py --limit 512
    python3 scripts/arithmetic/cubic_tail_5500.py
    python3 scripts/arithmetic/cubic_frontier.py a --count 30000 --rows "$out/a.csv" > "$out/a.json"
    python3 scripts/arithmetic/cubic_frontier.py b --count 30000 --rows "$out/b.csv" > "$out/b.json"
    cmp "$out/a.csv" "$out/b.csv"
    cmp "$out/a.json" "$out/b.json"
    cmp "$out/a.json" docs/data/A8-cubic-frontier-30000.json
    g++ -std=c++20 -O3 -Wall -Wextra -Wconversion scripts/arithmetic/trace_capacity.cpp -o "$out/trace_capacity"
    "$out/trace_capacity" 100000000 > "$out/trace-survivors.txt"
    cmp "$out/trace-survivors.txt" docs/data/A8-trace-survivors-100m.txt
    g++ -std=c++20 -O3 -Wall -Wextra -Wconversion scripts/arithmetic/trace_residual.cpp -lgmpxx -lgmp -o "$out/trace_residual"
    (printf '1\n2\n3\n'; cat "$out/trace-survivors.txt") | "$out/trace_residual" > "$out/trace-residual.csv"
    cmp "$out/trace-residual.csv" docs/data/A8-trace-residual.csv
    python3 scripts/arithmetic/wilson_triples.py --output "$out/wilson-triples.json"
    cmp "$out/wilson-triples.json" docs/data/A8-wilson-triples.json

The 30,000-row frontier tables are reproducible scratch outputs, not
duplicated in Git. The summary and complete prime/row digests are
committed. The original 100,000-index frontier attempt was incomplete
and is not part of the coverage. Compiled binaries, scratch outputs,
and the working SQLite database are not research source artifacts.

| Retained or regenerated output | SHA-256 |
| --- | --- |
| A8-forced-residue-primary.json and independent.json | 1c51c3f30a29628705a2db3668fdb9501b65020f6f763305177871d5aec86a83 |
| Frontier 30,000-row CSV, both methods | b7f384a1b549a4887e8f7537897d2bfa3fb5c08d03d9d2b24b86eb140460ae97 |
| A8-cubic-frontier-30000.json | 14ac6e578287ce7ced1054db1296ad47be852937f997c0804dc40b3e8098a932 |
| A8-trace-survivors-100m.txt | d4552024b1c1ec7cbb7979fa5294c7e9ff2080c358e9dfa8f54131a182cb8a37 |
| A8-trace-residual.csv | 0ccf03469e3a3194dd43d313f181906687a7ba8727b69d1c1b5bc0582c44423e |
| A8-wilson-triples.json | 06bce264dcaa3b649fbbe8eedc3c6a30b08c403271c752e1454a0ea2e50efb0c |

## 4. Final-session checks actually executed

In addition to the earlier recorded runs, the following completed
during finalization:

1. Compared the remote main/branch references and full recursive tree;
   before finalization, branch was exactly three commits ahead of main
   and 41 paths differed. Compared the locally retained six new
   computation scripts and four datasets (frontier summary, trace
   survivors, trace residual, Wilson triples) by Git blob identity to
   the immutable research head. The first-session primary/independent
   root JSONs have the same committed Git blob identity. Compared
   both existing frontier CSVs and summaries byte-for-byte, and
   checked their stated SHA-256 values.
2. Fresh C++20 compilations with -Wall -Wextra -Wconversion produced
   no warnings. Reran the dual parity-capacity scan at 100,000,000,
   yielding 203 survivors with max 174241, matching the retained
   list and hash. Reran the two residual methods on all 206 inputs:
   no roots, maximum modular witness offset 145, same residual file.
3. Reran the 511-target trace test through d=512 and 588 controls;
   exact output row SHA256
   c3b99554bf6b29189a33838b9a3f6ba59ce89f73028fee955f82a03f2284bf4d.
   Reran the 5500 scalar script: floor(1e9*margin) 116664 and 116704,
   both strictly above the required 1/10000 rational margin.
4. Fresh Wilson triples replay: 301 small-prime exhaustive controls,
   17 exact Proth/Lucas certificates with two modular algorithms,
   matching JSON. Verified the 13 neighboring-index exponent
   inequalities by integer comparisons and e2 divisibility at
   the remaining six. Python byte compilation of the retained
   continuation scripts passed.
5. Compared all original base records against the research head:
   claims 1197 -> 1221, dependencies 1330 -> 1373, sources 1196 ->
   1254, computations 169 -> 176, reviews 392 -> 396, meta 1 -> 1.
   No original row changed or disappeared. Checked claim IDs,
   parent existence, dependency references and acyclicity, status
   evidence requirements, branch/Lean file existence, unique Lean
   file ownership, and byte-identical regenerated index and
   Lean root/audit lists. Validated translation labels for the
   new derived and Lean-backed claims. This is a connector-side
   targeted structural audit, not execution of the full checker.
6. Detected and corrected four formatting errors introduced by
   previous continuations: ai/DIGEST.md 4142 -> 4086 bytes (cap
   4096), ai/A8.md 3357 -> 2871 bytes (cap 3072), and required
   ID/status headers of ai/A8.71.md and ai/A8.78.md. The compressed
   summaries retain the pointers to all research notes and claims;
   the original descriptions are in history and claims.sql.
   Rechecked digest size limits across the tree and affected
   ID/status headers after repairs. No mathematical claim or
   evidence status changed in finalization.

No fresh rerun of the dual 30,000-index frontier algorithms or
first-session full computations/Lean scoped check in this final
session; retained bytes and earlier evidence were verified instead.
A fresh check of the cited third-derivative estimate (Arias de Reyna,
arXiv:2407.02094v1, Theorem 11 (15)–(16)) did not constitute an
independent review of the analytic assembly.

## 5. Remaining integration and research tasks

The parent workspace instruction files and pinned build environment
remain unavailable in this container; Git HTTPS transport failed DNS.
The connected GitHub service provides immutable reads and atomic commit
and fast-forward ref updates with expected-head protection. There is no
local Git checkout in this runtime. The full repository checker,
Python suite/Ruff/mypy, full pinned Lean build and integrated axiom
audit were not run during finalization. A8.70's earlier scoped compile
and standard-axiom audit stand as recorded; the two standalone Lean
drafts are unbuilt. No new independent AI/human referee was available.

Integration owner should run the full project validation from a proper
checkout with the pinned environment, and reconcile any additional
findings before merging. Do not mark the written deductions derived
without independent hostile review, or formalized without the full
pinned gate. Do not replace the reviewed cutoff with 5500 on scalar
evidence alone.

The high-value unresolved research targets are:

- Independently review A8.71, .72, .74, .76, .78, .79, .81, .83, .85,
  .86. In particular check the Type I/II and Fourier estimates of .76.
- Obtain an explicit factorial odd-valuation mass lower bound that
  bridges A8.80's finite trace range to the eventual exclusion of .79.
- Establish genuinely shallow forced-residue repulsion using additional
  factorial arithmetic. A8.68 rules out a purely general lifting-depth
  inference; A8.71 and .83 are full-decision bounds, not first-digit
  estimates.
- Improve uniform witness coverage without assuming nonsolution or
  independence of prime tuples; .78 and .85 certify nonsolutions only
  once their existence is guaranteed. Conditional .86 is not density
  one. Treat all ordinary abc or GRH-based arguments as conditional.
- Preserve the original base and all three research commits. No merge,
  push to main, or request to promote evidence status is included in
  this finalization.

The assigned exploration is handed off with its exact bounds,
reproduction sources and known limitations. No novelty or priority
claim, all-index cubic exclusion, or Brocard proof is asserted.
