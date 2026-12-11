# Brown index packing: provenance, evidence, and handoff

Research brief dated 2026-12-10. Repository:
`glorpware/brocard-problem`. Dedicated branch:
`research/chatgpt-brown-packing-20261210-r4`.

## Base selection before edits

- Selected base: **`1b9187c444631a7887f18b80a284ffe490832830`**.
- Its tree is **`28983856e8e79864e2f0d87906ee303d082375ba`**. The live
  GitHub repository endpoint identified `main` as the default branch; the
  live branches endpoint identified this exact commit as `main` and as
  all four preexisting Brown-packing refs. The Git commit endpoint confirmed
  the commit's tree and six parents. The available local Git object has the
  same commit and tree identifiers.
- Requested checkpoint: `9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495`.
  GitHub's commit endpoint returned HTTP 422, “No commit found for SHA”.
  The comparison endpoint returned HTTP 404. The research ref
  `research/factorial-pell-surfaces` was absent from the live branch list.
  A read-only `git cat-file -e` search of accessible repository checkouts
  did not locate the checkpoint either. **No ancestry to that checkpoint
  was established or assumed.** The user's default-branch fallback applies.
- Live Brown refs before this run were `research/chatgpt-brown-packing-20261210`,
  `...-r2`, `...-r3`, and `...-review2`, all at the selected base. The new
  `...-r4` name was absent remotely and passed the local ref collision check.
- The exact requested `git worktree add -b "$branch" "$workdir" "$base_sha"`
  procedure created a fresh worktree. The GitHub integration created the
  new branch at the selected SHA; a subsequent live ref read returned the
  same SHA. No previous branch or main was changed.
- The eight other live research refs were inventoried and compared with
  main. They concern signed witnesses, exponent capacity, two-isogenies,
  sparse support, Padé cutoffs, and exact Pell dilation; they do not supply
  the missing Brown notes or establish ancestry to the absent checkpoint.
  There were no open pull requests when checked.

## Sources and baseline scope

Read `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/C.md`,
`docs/guides/research-prompts.md`, the applicable branch notes, and the
authoritative `claims.sql` at the selected SHA. The instructions referenced
at `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` are not
present in this environment. `docs/fable/PACK.md` is absent from the base.

The saved attachments **Pasted text.txt** and **Pasted text(1).txt**, both
12,509 bytes, contain the supplied *Counting Brown indices* brief. They do
not contain the original uncommitted proof-note files. Their mathematical
sketch is attributed research input, not an inherited verified theorem.

The selected base contains 1,296 claims and 1,533 dependency edges. It
contains C5.1, C5.6, P2.1 and E1.1. It does **not** contain the brief's
C5.10–11, P2.2, B8.32–33, N4.67–69, I3.9–11 or R4.19–28. Their stated
contents were not imported or promoted. In particular, the claimed
adjacent-pair cutoff and the archived-program counterexample were not
independently verified in this run and are not inputs to the counting proof.

The two proposed counting notes and all four named modules
`FactorialPairGcdR4.lean`, `WeightedSignPacking.lean`, `BrownWindowData.lean`,
and `DivisorPacking.lean` were absent from the selected Git tree. Existing
local research drafts in other worktrees were not substituted for committed
baseline evidence. The new notes reconstruct and extend the supplied sketch.

The user specifically requests unconditional results. Neither the project's
standing abc hypothesis nor its standing announcement hypotheses are used
in any C9 mathematical deduction.

## Deliverables and evidence map

| Record | Content | Verification scope |
| --- | --- | --- |
| C9.1 | Signed roots, full prime-power assignments, nonzero differences, and the four gcd-square identities | Written arithmetic proof; isolated arithmetic review and integrated hostile review |
| C9.2 | Weighted sign packing, including odd-cardinality improvement | Written proof; independent synthetic construction and integrated hostile review |
| C9.3 | Brown window bound and explicit global cubic-logarithmic bound | Written proof with integer blocks and constants; integrated hostile review |
| C9.4 | All-prime closest-root lemma with multiplicity and bounded bad-prime loss | Separate written proof; literature/scope audit and integrated hostile review |
| C9.5 | Cubic-logarithmic count for fixed integral polynomial–factorial equations | Separate determinant proof, with pure-linear-power exception handled by valuation one; integrated hostile review |
| C9.6 | General common-divisor-square identity in Lean | Source draft only; no compiled or axiom-audited status |

The claim register records the actual final evidence statuses. A passing
AI referee review is the project's requirement for `derived`; it is not a
human review or external publication. Finite checks support the audited
steps on their stated inputs and do not prove the infinite theorem.

The primary published benchmark is Bui–Pratt–Zaharescu, *Advances in
Mathematics* 422 (2023), 109021, Theorem 1.1 and Remark 1.4,
DOI `10.1016/j.aim.2023.109021`. The literature worker checked the final
statement against the arXiv text. Gallagher's *A larger sieve*, Acta
Arithmetica 18 (1971), 77–81, Theorem 1, supplies the prime-power
collision-counting framework. The specific counting deductions here have
their own supplied proofs. The later-literature search and its retrieval
limits are recorded in the literature report. No priority claim is made.

## Verification log

The baseline checkout was sparse and lacked many tracked files locally.
The first project check therefore reported missing Lean sources. The
recovery used existing Git blobs or local copies only after checking that
their Git blob hash matched the selected base tree. It restored 615 tracked
files, including all registered Lean modules and the test sources; 44
standalone Lean files remain unavailable locally. They are not removed
from the branch tree. After recovery, the **baseline** project checker
reported `0 error(s), 0 warning(s)`.

The final mathematical and project checks passed as follows. The exact
commands, parameters, hashes and JSON outputs are retained under
`docs/data/brown-packing-r4/` and in the individual review reports.

| Check | Actual result | Scope |
| --- | --- | --- |
| `python3 -I scripts/check.py` | `0 error(s), 0 warning(s)` after registration | Claim evidence, generated indexes/imports/audit source, branch translations and digests |
| Pytest 9.2.0 on `test_database.py`, `test_render_and_check.py`, `test_cli.py` | 42 passed; one external anyio deprecation warning | Relevant unchanged project tooling; not the full historical 484-test suite |
| Arithmetic producer | 4,215 signed polynomial triples; 16 supplied Brown pair/baseline cases; seven complementary-root cases | Exact finite identities in the stated box; no new Brown search range |
| Packing producer | 2,514 admissible systems from 21,090 row subsets; 11 equality constructions; 39,330 integer blocks; 999,937 parameter values | Exact synthetic packing and boundary checks, independent of factorial existence |
| Independent verifier | 11,492,328 exact assertions; 249,186 weighted multisets; 10,069,825 local same-color pair checks | Separately written finite tests, including repeated roots, nonmonic coefficients, bad primes, ties and negative thresholds |
| Producer-output replay | Both producer JSON files reproduced byte for byte | Independent execution and comparison, with further independently implemented arithmetic checks |
| Fresh hostile mathematical referee | Passed C9.1–C9.5; no correction requested | Written infinite proofs, with the two manuscript hashes below; authors' verdicts were not read first |

Assertion counts are not counts of distinct mathematical inputs; the
independent report gives their precise relationship. Tie, equality and
negative-threshold counts overlap. No numerical output is promoted into a
proof of the asymptotic theorem.

Reviewed SHA-256 hashes:

- `branches/C-brown-index-count-r4.md`:
  `01176923c0e9219ea60b3d1d58bc3beee281e7101f4ef83045c78cdb49e8a83e`.
- `branches/C-polynomial-factorial-count-r4.md`:
  `17762bf05bf17d3595debb4955a9c35ad6612acf7d2a52713541ca1e0cd5ff87`.
- `docs/reviews/brown-packing-r4-hostile.md`:
  `b0d8446492d5b61f4dcd8ec0c6bf0029ef77831b3590b965314903cf7b245d70`.

C9.1–C9.5 are now `derived`, backed by that independent AI referee record.
C9.6 remains `heuristic`, with Lean state `draft`. The resulting register
contains 1,303 claims and 1,538 dependency edges. The claim index, affected
digests, Lean import root and axiom-audit source were regenerated; the
absent `docs/fable/PACK.md` has no available generator or inherited content
to refresh.

The repository is not the owner's full workspace, so its external workspace
checker cannot be run. There is no installed Lean/Lake binary or pinned
Mathlib cache in this environment. No pinned Lean build or standard-axiom
audit was performed, and no new claim is `formalized`.

## GitHub delivery method

The shell checkout's origin is
`https://github.com/glorpware/brocard-problem.git`; shell
authentication is unavailable. The writable GitHub integration is used
for publication. Only the reviewed investigation files are staged. Their
blob hashes and the complete staged tree are compared to the objects
created by the integration, keeping the selected base tree for every
unchanged file, including unavailable local standalone Lean sources.

The commit has the selected base as its sole parent. The new research ref
is advanced with an expected-head check, then read back to compare its
commit SHA with the created commit. The delivery receipt is reported with
the exact branch and commit URLs in the conversation; it is not fabricated
inside the commit that it describes. Main and the other research branches
are preserved.

## Remaining obstruction and next research question

The packing theorem constrains several nearby solutions. It has no
single-index contradiction: for one row, the norm inequality is just
\(w_2\le\log(N!/4)\). An infinite sequence of sufficiently separated
indices can satisfy all the counting conclusions. Thus unconditional
finiteness and the complete list remain open in this branch.

A useful next step is to derive an isolated-solution obstruction from
the exact Pell coefficient or prescribed factorial valuations, or to
show that any sufficiently large solution forces a cluster violating
C9.3. Neither implication is established by the present proof. No finite
search interval was enlarged and no adjacent-pair classification gap was
closed. Merging and publication are outside the authorized delivery scope.
