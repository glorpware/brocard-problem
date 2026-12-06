# Brocard problem exploration

Research on the Brocard–Ramanujan conjecture: the equation n! + 1 = m² has exactly three
solutions in positive integers, (n, m) = (4, 5), (5, 11) and (7, 71), and no others are
known. Whether there are more is open. The repository collects what is known and what has
been tried: reformulations, computations, related problems and Lean proofs, each claim with
a status that says how well it is established.

The first content is a conversion, one response at a time, of a saved ChatGPT research
conversation. Nothing from it counts as established until it has been checked here.

## AI disclosure

The mathematics, the text, the code and the Lean proofs here were written by AI models:
first in the ChatGPT conversation, then converted and reworked by Claude. **No person has
checked them.** What a machine has checked: claims marked `formalized` build in Lean with
only the standard axioms (this checks the Lean statement, not that the English
translation matches it). Everything else is unverified.

## State

Converted: all 12 responses.

- **Open:** the conjecture itself, and even whether there are finitely many solutions.
- **Checked in Lean:** no other solution up to n = 1000 (P3); for n ≥ 32 a square below
  the root m cannot be closer than n/2 + 1 unless at distance 0 or 1 (A10.16); infinite
  families of nonsolutions (B7.2); lemmas about the factors, the Pell equation and
  character matrices. Some conclusions are conditional on published prime bounds (A8.8).
- **Probability:** two explicit models give the chance at n of roughly 1/(2√n!) or
  2^π(n)/√n! (branch I). These are model outputs, not facts about any particular n.
- **Computed:** no solution for 10¹⁵ < n ≤ 10¹⁵ + 10000 (I5.1).
- **Generalized, n! + A = m^k (branch J):** a prime shift p forces n < 2p (formalized).
  For k ≥ 3 an argument in the repository gives 2|m^k − n!| > n; it uses published
  estimates that have not been read here, so it is not established.
- **Gamma and logarithms (branch K):** formalized: no shift makes three consecutive
  factorials powers of one base, and the exact precision a logarithmic test would need.
- **Distances to powers (branch M):** formalized: two factorials can reach powers of one
  base only within explicit index bounds, with the complete list for base 2; and 7! is
  exactly 127 from the nearest cube. A paper argument, not yet reviewed, says no later
  factorial does better per unit of n.
- **Side problems (branch N):** formalized: |7! − m⁴| ≥ 944; a shift p that makes two
  neighbouring factorials in a k-th power ratio into k-th powers satisfies (n−1)! < p²,
  and the smallest such shifts are −10044 and 11664. The bounds for even powers near n!
  at all n are unreviewed paper proofs.
- **Shift 1 (branch R):** formalized: the known solutions are products of four
  consecutive integers; if every prime exponent of n! is matched exactly, the leftover
  factor is 1 or at least the next prime after n. Local tests at primes up to n cannot
  distinguish the four-factor family (unreviewed).
- **Elsewhere (branch S):** another repository states in Lean that a 27-state Turing
  machine halts exactly if there is a further solution (read, not built here).
- **Variants:** for fixed non-square offsets, products of 6 or 8 consecutive integers and
  related equations, several complete answers are proved or computed (branch H).
- **Computed (two methods):** no other solution up to n = 100000 (P4); square distances up
  to 10⁸ (A10.17); neighbors near perfect powers up to n = 2^256 (A8.18).
- **Claimed but not verified:** large solutions have Pell index 1 or 2 (A6.14); perfect-power
  restrictions on the neighbors (A8.10, A8.17). These rest on unread published theorems.
- **Not verified:** apart from the pages listed as read in `docs/reference/literature.md`,
  every literature result is a lead whose source has not been read here.

### Where to look next

An effective cubic exclusion for the normalized neighbors, and a lower bound on the weight
that every vector of the doubled case's matrix must omit. These are the conversation's
judgment, not probabilities.

## How it is organized

The rules are in the workspace's `rules/mathematics.md`. In short:

| Path | What it holds |
| --- | --- |
| `claims.sql` | The source of truth: every claim, its status, sources, dependencies, reviews and computations, as a text dump of the claims database. `claims.sqlite3` is the working copy, built from it with `python3 scripts/restore_db.py` and never committed |
| `INDEX.md` | The claim tree, generated from the database (`claims index`); never edited by hand |
| `branches/` | One file per research branch, written by hand: definitions, proofs, failed approaches, related problems, and for each Lean-backed claim a plain-language translation |
| `lean/` | The Lean 4 project. One theorem per file, in a tree that follows the index |
| `ai/` | Dense digests for AI sessions: `DIGEST.md` for the whole project, `<ID>.md` per claim |
| `parking-lot.md` | Side findings and dropped ideas |
| `scripts/` | `check.py` (the workspace's project check), `restore_db.py` (builds `claims.sqlite3` from `claims.sql`), `run_dataset.py`, and the scripts that reproduce the computations; `scripts/<branch>/edNN/` are the conversation's own scripts, unmodified |
| `src/brocard_tools/` | The `claims` command and the project check |
| `docs/` | How to work here (`guides/research-prompts.md`) and the literature index (`reference/literature.md`) |
| `tests/` | Tests of the tooling |

Large results live outside the repository, in `../results/`: one SQLite database per
computation, each with a README giving the command, commit and inputs.

### Claim statuses

formalized (Lean-checked) · published (source read, theorem cited) · derived (informal
proof, passed a hostile-referee review) · computed (finite check, two independent
methods, range stated) · heuristic · conjecture · refuted or blocked. The database refuses
a status its evidence doesn't support. A finite computation is never a proof.

## Tools

```sh
python3 scripts/restore_db.py            # in a fresh checkout: build claims.sqlite3 from claims.sql
uv sync                                  # create the environment (a symlink into ~/.cache/ws)
uv run claims --help                     # add claims, record evidence, change statuses
uv run claims index                      # regenerate INDEX.md
uv run claims lean-files                 # regenerate lean/Brocard.lean and lean/Audit.lean
uv run claims lean-verify                # build the Lean project and audit its axioms
python3 -I scripts/check.py              # project check (the workspace checker runs it too)
uv run pytest                            # tests of the tooling
uv run ruff format && uv run ruff check && uv run mypy
```

Lean 4.24.0 and the matching Mathlib are pinned in `lean/lean-toolchain` and
`lean/lake-manifest.json`; Lean is installed with elan (in `~/.elan`, not on `PATH`).
`lean/.lake` is a symbolic link to a build folder in `~/.cache/ws`, never part of the
repository. To set it up in a fresh checkout:

```sh
C=~/.cache/ws/brocard-problem-exploration
mkdir -p $C/lake && ln -s $C/lake lean/.lake
cd lean && MATHLIB_CACHE_DIR=$C/mathlib-cache ~/.elan/bin/lake exe cache get
```
