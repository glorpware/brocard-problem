# Brocard problem exploration

The Brocard–Ramanujan conjecture asks whether $(4,5)$, $(5,11)$ and $(7,71)$
are the only positive integer pairs $(n,m)$ satisfying $n!+1=m^2$. This repository
records reformulations, computations, related problems and Lean proofs. Each claim
has an evidence status.

[Consecutive smooth integers with prescribed powers](docs/prescribed-smooth-neighbours.md) · [Reducing the upper bound](docs/reducing-the-upper-bound.md) · [Proof dependency tree and current research priorities](docs/brocard-proof-tree.md) · [Conditional synthesis](docs/conditional-synthesis.md) · [U1–U3 prime-support closeout and reproducibility](docs/research/U-closeout.md)

[Local square tests and factor-capacity integration](docs/research/B3-R4-H5-integration-2026-12-10.md)

[Exponent-layer capacity extension (research draft)](docs/research/H-exponent-capacity-extension.md) · [Final research closeout and reproducibility evidence](docs/research/local-square-capacity-closeout-2026-12-10.md)

## Working hypothesis

Research in this repository assumes the ordinary integer abc conjecture. For every
$\varepsilon>0$ it supplies a constant $K_\varepsilon>0$ such that for positive
integers $a,b,c$ with $a+b=c$ and $\gcd(a,b)=1$, one has $c<K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$,
where the radical is the product of the distinct prime divisors. Results proved
from this hypothesis may be used directly within that scope, with their other
hypotheses and recorded verification status. The Lean proofs take
`Brocard.AbcBound` as an explicit argument.

Under this assumption there are finitely many Brocard indices (E1.1), and the
nearest perfect powers on either side of a sufficiently large factorial are
squares (E1.5). The exact list of indices remains open. The ordinary conjecture
specifies no numerical value for $K_\varepsilon$.
[Definition, deductions and evidence](branches/E-geometry.md)

By the owner's decision the project also assumes the statements of the December 2026
announcement by Levent Alpöge and an unnamed colleague. They were announced without a
published proof, and the released Lean archive gives each statement with its proof
replaced by a placeholder. Nothing here verifies them. The one used so far is the
explicit rational abc inequality, recorded as the hypothesis E1.43 (status
`conjecture`): $c\le K_j\operatorname{rad}(abc)^{1+1/(j+1)}$ with
$K_j=2^{2^{2^{12j+90}}}$, for every integer $j\ge0$. Conditional on E1.43 at $j=0$,
every Brocard index satisfies $n<2^{2^{90}-88}$ (E1.22; Lean checks the deduction with
the inequality as an explicit hypothesis). The constant $K_0$ is far larger than the
$10^{141698}$ that would close the certified search (E1.23), so the classification
stays open. Each result that uses an announced statement says so and names it.
[E1.43: statement, source and dependent claims](branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)
· [Research synthesis and priorities](docs/conditional-synthesis.md)
· [Working rule](AGENTS.md)

## AI disclosure

The mathematics, the text, the code and the Lean proofs here were written by AI models.
OpenAI ChatGPT generated most of the mathematics, scripts and Lean proofs, and supplied AI
referee reviews of its own work. Anthropic Claude reworked and checked parts of that
material, refereed E1.6–E1.10 again and made the A8 Lean proofs build. On December 9, 2026
fresh Claude agents refereed the A10, A11, H3, K4, M4 and conditional-synthesis research
before it was merged. **No person has checked any of it.** What a machine has checked:
claims marked `formalized` build in Lean with only the standard axioms (this checks the Lean
statement, not that the English translation matches it). Claims marked `computed` agree
between two methods over a stated range, and `published` ones cite a source an AI read.
Claims marked `derived` have a written proof that passed an independent hostile-referee
review by an AI; the claims database records who reviewed each one and what the pass covered.

The [December 10 integration review](docs/research/branch-integration-2026-12-10.md) accounts for all 28 remote branches. The integrated Lean build and axiom audit cover 2,410 declarations in 327 modules.

The [discussion evidence](docs/research/discussion-evidence-2026-12-10.md) identifies source attachments, finite certificate checks and literature leads. The [claim index](INDEX.md) records the current status of each result. The full Lean audit covers the compiled Brocard modules. Standalone files under `lean/` have the individual checks recorded in their research notes.

## State

The exact classification remains open. P4 verifies all indices through 100,000 in Lean. I5.1 separately checks the interval immediately above $10^{15}$ through $10^{15}+10,000$. Under ordinary abc, the project proves finiteness. The explicit upper bound in E1.22 also needs the quantitative hypothesis E1.43. These results leave an interval between the verified searches and the conditional cutoff.

The U3 certificate supplies modular witnesses for 999,994 of the 999,997 indices from 4 through 1,000,000. Its three remaining indices are 4, 5 and 7. The local-square study also identifies a limitation of a prime window: at indices 12, 15 and 23 every modulus supported on primes through twice the index admits a square root. [Certificate verification](docs/research/discussion-evidence-2026-12-10.md) · [Local obstructions](branches/B-local-power-audit.md)

The [research results by branch](docs/research-results.md) give the full statements, proof qualifications and finite ranges. The [claim index](INDEX.md) lists the evidence status for each result.

### Where to look next

The highest-priority target is a practical bound for consecutive $n$-smooth integers
carrying just the powers of 2 and 3 in $n!/4$. Under ordinary abc these two valuations
already force a prime above $n$ for all large $n$ (E1.25, derived), with no numerical
onset. Unconditionally, at most five distinct prime divisors in the product
are possible exactly for the indices 4 through 8 (T4.10), for either
allocation and with no upper height restriction. For $n\ge304$, if
both powers lie on one member and its neighbour has exactly two distinct
prime divisors, at least seven primes are required in the union (T4.12).
When one member is $X=2^i3^j$, the new determinant estimates give
$\log X=O(n^2/(\log n)^2)$ even with unrestricted opposite support
(T4.13). The general case with at least six primes is still open.
[Proofs, independent computations and remaining cases](branches/T-simultaneous-smooth-depth.md).
The 100-smooth catalogue gives the false-positive indices 6 and 8 for testing
stronger criteria (T1.2, computed). A second route extends the lattice certificate R3.23
to a uniform bound over index intervals. The elliptic-curve model restates the problem
through the smallest possible conductor (E3.1, derived).
[Ranked questions and prior research](docs/conditional-synthesis.md) ·
[Proof dependency tree](docs/brocard-proof-tree.md) ·
[Two-prime theorem](branches/E-two-prime-obstruction.md) ·
[Prescribed smooth neighbours](docs/prescribed-smooth-neighbours.md)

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
| `scripts/` | `check.py` (the workspace's project check), `restore_db.py` (builds `claims.sqlite3` from `claims.sql`), `run_dataset.py`, `latex_to_md.py` (a paper's LaTeX source to bare-bones Markdown for AI sessions), `digest_progress.py` (progress of the paper digests in `docs/reference/papers/`, made by its `PROTOCOL.md`), and the scripts that reproduce the computations |
| `src/brocard_tools/` | The `claims` command and the project check |
| `docs/` | Research overviews, including the [results by branch](docs/research-results.md); `research/` (proof and computation notes, one per topic, `<GROUP>-<topic>.md`, with the K4 figures and the two Matplotlib scripts that draw them); `data/` (small committed data and certificates, file names starting with the claim group); `guides/research-prompts.md` (how to work here); `reference/literature.md` (the literature index) |
| `assets.json` | Large input files kept outside Git (path, size, SHA-256); working copies go to the ignored `assets/fetched/` |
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
uv sync --extra research                 # also install SymPy for the U2 and U3 replays
uv run claims --help                     # add claims, record evidence, change statuses
uv run claims digests                    # regenerate node digests from the claim data
uv run claims index                      # regenerate INDEX.md
uv run claims lean-files                 # regenerate lean/Brocard.lean and lean/Audit.lean
uv run claims lean-verify                # build the Lean project and audit its axioms
python3 -I scripts/check.py              # project check (the workspace checker runs it too)
python3 -I scripts/latex_to_md.py SRC OUT.md --source-label 'Source: arXiv:…'  # paper source to Markdown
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
