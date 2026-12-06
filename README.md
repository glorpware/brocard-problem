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

Converted so far: responses 1–3 of 12.

- **Open:** the conjecture itself, and even whether there are finitely many solutions.
- **Claimed but not verified:** every sufficiently large solution is the first or second
  solution of its Pell equation (A6.14), and neither neighbor m − 1, m + 1 of a large
  solution is a perfect power (A8.10). Both are informal arguments resting on an unread
  published theorem, with no numerical bound.
- **Checked in Lean:** no other solution up to n = 1000 (P3); elementary lemmas about the
  factors and the Pell equation; two infinite families of n that are not solutions (B7.2);
  and "only (4, 5) has a square neighbor" **assuming** two published prime bounds (A8.8).
- **Computed (two methods):** no other solution up to n = 100000 (P4); far below the
  published searches (P2).
- **Not verified:** every literature result is a lead whose source has not been read here.

### Where to look next

The doubled case n! = 4t²(t² − 1): bounding the weight of the second matrix's kernel
support below a quarter would exclude it for large n (B8.5). For index 1, the class-group
quotient of B5.11. These are the conversation's judgment, not probabilities.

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
