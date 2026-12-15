# N4 factor-assignment obstruction: verification and handoff

Date: 2026-12-10.

Branch: `research/n4-factor-assignment-obstruction`.

Base fetched from `origin/main`:
`fbbc55d9492c906d889f8704c818c675826cd9e4`.

Base tree: `981c77d7e21cb856eccab1ed538f9b194f616d54`.

The named research branch was created remotely at that exact base before the
research changes. No merge or update of `main` is part of this work. The final
commit is a child of the recorded base and is published with an expected-head
guard on the research branch.

## Result and mathematical scope

The [manuscript](../../branches/N4-factor-assignment-obstruction.md) records:

- **N4.45, computed:** a complete ordered-predicate audit of the original
  reconstruction for every index 4 through 3000. Size rejects 3732 residues;
  ordinary divisibility rejects eight; the unitary gcd rejects none. Of 378
  nontrivial cores at indices at least 8, only the negative core at 1440
  reaches divisibility. The eight exact failure certificates are retained.
- **N4.46, derived:** a sharp dyadic square bound and a proper-split exclusion
  under dyadic modulus dominance. An explicit counterexample shows that the
  combined unitary filter cannot be replaced by ordinary divisibility.
- **N4.47, derived:** for every `n=9^k+2`, `k>=1`, the 3-block is genuinely
  free, and a refinement leaving only that block unresolved has its
  nontrivial completion rejected by the size predicate.
- **N4.48, derived:** for every `n>=256`, the positive empty-core refinement
  retaining only actual free blocks at 3, 5 and 7 has only the trivial
  dyadic-congruence survivor.
- **N4.49, heuristic/draft:** auxiliary Lean source for `u<=V<m` and
  `u%m=1` implying `u=1`. This source is not a formalization of the full
  infinite-family theorem.

The elementary N4.38 CRT lemma has also been promoted from heuristic to
derived after a separate AI hostile review. Its audit does not promote
N4.25's full character construction or N4.39's analytic input by association.

The uniform theorems concern explicitly restricted assignment classes. They
do not establish that the indices `9^k+2` are all nonsolutions, exclude every
original N4 core, or extend the Brocard search range. None uses abc, the
project's additional standing hypotheses, a probabilistic rank model, or a
finite-to-infinite extrapolation. The original controls `(4,5)`, `(5,11)`,
`(7,71)`, and the two-completion nonsolution at `n=6` remain in the data.

## Instructions and source retrieval

Read `README.md`, repository `AGENTS.md`, `ai/DIGEST.md`,
`docs/guides/research-prompts.md`, the relevant N4 chapters, R4.6, and the
claim rows restored from `claims.sql`. The external workspace files
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` referenced by
the repository were absent from the exposed workspace; the corresponding
`/workspace` paths were absent too. The repository's status checks and
available research instructions were followed. This absence is not an
independent verification of any missing instruction file.

Direct Git HTTPS cloning lacked credentials. The authorized GitHub connector
provided the exact main commit, complete recursive tree, and repository
files. All 192 tree objects and the base commit were reconstructed locally
and checked against their Git object hashes; local `origin/main` points to
that exact commit. Of 1408 tracked file blobs, 1398 were materialized with
matching hashes. Ten unrelated `docs/data/u3-certificates/part-01.bin`
through `part-10.bin` responses did not match their expected binary hashes,
so those responses were discarded. Their original index/tree entries remain
unchanged; no certificate file is deleted or replaced by this branch.
None of the checks below requires those files. This is not a claim that a
complete binary checkout or a full repository test suite was verified.

The GitHub branch list and open-PR/issue lists were checked at reservation.
At that time the only remote branch was `main`, and both open lists were
empty. All mutations in this task are confined to the named research branch.

## Independent review

The mathematical author and finite-audit implementer worked separately from
the `crt_referee` agent. The referee checked hidden assumptions, strict
boundaries, both completion orientations, actual factorial controls,
counterexamples, the base-three free-block proof, and the exact binary and
factorial inequalities. It subsequently read the completed manuscript and
found no mathematical transcription errors.

[The review](../reviews/N4-factor-assignment-referee.md) gives explicit passed
verdicts and scope for N4.38 and N4.46–N4.48. This is independent AI review,
not human review or machine proof verification. The claims database records
the reviewer, review date and covered statements.

## Reproducible finite checks

The pinned Python environment was installed successfully with
`uv sync --frozen`: CPython 3.14.6, pytest 9.2.0, Ruff 0.17.6 and mypy 2.4.1.
The standard-library research programs also ran under the initially exposed
Python environment. Final scoped tests and the new audit replay used the
pinned environment.

### Original N4.40 replay

```sh
uv run python scripts/side/character_core_crt.py --through 3000 \
  --brute-through 50 --output /tmp/n4-original-crt-3000.csv
cmp /tmp/n4-original-crt-3000.csv docs/computations/character-core-crt.csv
```

The complete 2997-row CSV was reproduced, with SHA-256
`ab80dc17eb6a02e87b969d6d604b3ac6792901460f2d92e62d00c31aed17cd7e`.
It retains 3378 signed cores, 3024 small residues, 3003 complete assignments,
252 brute free assignments through 50, and only the three known solutions.
The existing synthetic reconstruction checks also ran.

### New terminal audit

[Rebuild and verify the report](../computations/README.md) from the recorded parameters.

```sh
uv run python scripts/side/n4_factor_assignment_audit.py \
  --through 3000 --brute-through 50 \
  --output docs/computations/n4-factor-assignment-audit.json
```

The two terminal classifiers agree on all **6756** real residues and **520**
small predicate controls. The latter include **39** nonunitary cases, a stage
not exercised by the actual factorial scan. The new report's counts of
cores, small residues, complete assignments and exact solutions agree with
the original CSV at every one of the **2997** indices. Full reruns, including
the pinned-environment replay after formatting, reproduced the JSON byte
for byte.

The script discloses its shared character-core reduction. Its independent
terminal method uses valuation extraction and an integer-square-root cutoff,
not the original remainder/gcd code. It also checks direct free-subset
enumeration through 50, the signed exact gap against the square identity,
and a separate integer-square-root test of `n!+1` at every index. Regression
assertions about the sole trivial survivor are explicitly limited to the
previously checked range `8<=n<=3000`, allowing future extensions to report
a different result.

### Proof controls and restricted families

```sh
uv run python scripts/side/n4_factor_assignment_lemmas.py \
  --through 3000 --family-through 6 \
  --output docs/computations/n4-factor-assignment-lemmas.json
```

Executed results:

| Check | Result |
| --- | ---: |
| CRT reconstruction versus direct unitary enumeration | 32156 signed cases agree |
| Cases with two distinct completions | 1260 |
| Cases with modulus at most `V` | 12320 |
| Dyadic unitary-square factor controls, `e=3..12` | 16352 |
| Least nontrivial square threshold | Checked for `e=3..13` |
| Arithmetic family | `k=1..6`: 11, 83, 731, 6563, 59051, 531443 |
| Refined `{3,5,7}` assignments, `n=256..3000` | All 5523 subsets checked at 2745 indices |
| Separate exact R4.6 capacity comparisons | All 2745 pass |
| Binary digit inequality | Every `n=256..100000` checked |

The family check compares the closed valuation formula against Legendre
sums and direct multiplication of the stripped 3-free factors. The
three-prime check compares actual factorial complements with the digit-unit
formula, then enumerates every restricted subset. These are finite controls;
the uniform conclusions are supplied by the written proofs.

### Tooling and source checks

```sh
uv run pytest -q tests/test_character_core_crt.py tests/test_database.py \
  tests/test_render_and_check.py tests/test_cli.py \
  tests/test_restore_script.py tests/test_factor_capacity.py
uv run ruff check scripts/side/n4_factor_assignment_audit.py \
  scripts/side/n4_factor_assignment_lemmas.py
uv run ruff format --check scripts/side/n4_factor_assignment_audit.py \
  scripts/side/n4_factor_assignment_lemmas.py
uv run mypy --follow-imports=skip scripts/side/n4_factor_assignment_audit.py
uv run mypy scripts/side/n4_factor_assignment_lemmas.py
uv run python -I scripts/check.py
git diff --check
```

The six selected pytest modules passed **61 tests**. Ruff and both stated
type-check commands passed. The project checker reported **0 errors and
0 warnings**, including status evidence, generated views, proof translations,
Lean registration, digest size limits and SQL/working-copy consistency.
Whitespace checking passed. This is a scoped test run, not the full project
test suite or a whole-repository lint/type pass.

Initial attempts are distinguished from the final checks: the initial
system Python had no pytest, so the five existing CRT test functions were
first invoked directly. After installing the pinned environment the actual
pytest invocation passed. The first audit-script mypy invocation followed
the existing untyped `character_core_crt.py` and reported inherited errors;
the successful scoped command above explicitly skips imported legacy modules.
New-script lint/type findings were fixed before the successful checks.

## Retained data and checksums

| File | SHA-256 |
| --- | --- |
| `scripts/side/n4_factor_assignment_audit.py` | `b9f9d7f797e679fce61fc33ccd722cdf1a0d4e2d5a92327d077c0da9890b593c` |
| `scripts/side/n4_factor_assignment_lemmas.py` | `eeffa2643104546ad08e2a7789d240c3394ddc503d9c579be24631ff40655755` |
| `docs/computations/n4-factor-assignment-audit.json` | `7bbec8dabdc3de9031a54fa48d2efa1e3b1dbc7f4c2ac375b71577b083615385` |
| `docs/computations/n4-factor-assignment-lemmas.json` | `4b1d23ed3c2f5175a510568ca6ea6abdbb9ab57b4541dafaa7dd824094d8e400` |

The complete audit retains the eight exact divisibility-failure certificates,
all per-index counts, all nontrivial-core classifications and small-index
controls. The compact lemma output retains the independent arithmetic
checks. All research source, proofs, review, data and claim records are
included in the research commit.

## Lean and remaining verification obligations

The pinned Lean 4.24.0 toolchain was not installed in the exposed environment.
No Lean build, `claims lean-verify`, or full axiom audit was performed in this
run. The new source is therefore registered as **draft**, with claim status
**heuristic**; no claim was promoted to formalized. The generated Lean import
and audit lists include the draft so a later pinned build can check it.
The current Mathlib documentation for `Nat.mod_eq_of_lt` was inspected as an
API reference; it does not constitute a pinned-version build.

The remaining mathematical gap is the unrestricted original free product,
nonzero positive cores, negative cores, and arbitrary fixed-block prefix
moduli. Even a surviving congruence assignment must still satisfy the exact
signed gap. No uniform rejection of every original core has been proved,
including on the infinite family `9^k+2`.
