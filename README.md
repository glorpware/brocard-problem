# Brocard–Ramanujan problem

**The conjecture remains open.** Are $(4,5)$, $(5,11)$ and $(7,71)$ the only
positive integer pairs satisfying $n!+1=m^2$? Call such an $n$ a **Brown
index**. We can bound how often these indices occur. We still cannot rule
out a fourth one or prove unconditionally that there are only finitely many.

[12 December research report](docs/research/2026-12-12-overnight.md) ·
[Claim index](INDEX.md) · [Results by topic](docs/research-results.md) ·
[Proof tree](docs/brocard-proof-tree.md) ·
[Source and branch guide](docs/research/consolidation.md) · [Tools](#tools)

## What is settled

- **Known pairs and initial range.** Lean checks the three pairs and proves
  the classification through $n=100{,}000$ (P1, P4). For example,
  $7!+1=5041=71^2$. [Statements and proof ideas](branches/P-problem.md)
- **Unconditional count.** If $B(X)$ counts Brown indices up to a positive
  integer $X$, Lean checks [C5.17](lean/Brocard/Analytic/BrownPolylogCount.lean).

  $$B(X)\le 10{,}000\,(\lfloor\log_2 X\rfloor+2)^3.$$

  For $n\ge4$, set $a=(m-1)/2$. Then $a(a+1)=n!/4$. The consecutive factors
  are coprime, so each prime power goes to one side. Nearby solutions must
  assign the prime powers of a common factorial in sufficiently different ways.
  Counting possible assignments in short intervals and then summing gives
  the bound. This settles the exponent target D3.1. Even an infinite sequence
  as sparse as the powers of two would fit under this bound.
  [Counting proof](branches/C-brown-index-count.md) ·
  [Limits of the counting argument](branches/C-brown-index-count-r2.md)
- **A smaller count for square neighbors.** If $a$ or $a+1$ is square,
  a reviewed proof gives $O_\epsilon((\log X)^{11/4+\epsilon})$ indices
  through $X$ for every $\epsilon>0$. This includes $7!/4=35\cdot36$.
  The same bound holds for a larger class defined by the primes in a
  squarefree part. The general upper bound still has exponent three.
  [Counting argument](docs/research/2026-12-11-diffuse-labels.md)
- **Some pairs and triples.** The only pair at distance two or four is
  $5,7$ (C5.6, reviewed proof using the published search). No adjacent pair
  starts at $n\ge10^{15}$ (C5.10, reviewed proof). D3.27 excludes three
  solutions at prescribed even gaps beyond an explicit threshold.
  [Pairs](branches/C-analytic.md) · [Adjacent indices](branches/C-adjacent-factorial-squares.md) ·
  [Triples](branches/D-pade-triple-cutoff.md)
- **A stronger character identity.** At the three known indices a graph on
  subsets gives a representation of the alternating group of dimension
  $5,11,71$, respectively, with absolute trace one off the identity. Lean
  checks that for $n\ge9$ no virtual character of a solution's degree could
  have that property. The numerical equation itself gives a weaker local
  condition, with freedom at mixed orders.
  [Graph and formal statements](branches/V-alternating-characters.md) ·
  [Quantitative obstruction](branches/V-character-disk.md)

## What the outside approaches changed

A [comparison of 17 fields](docs/research/2026-12-11-field-survey.md)
identified three ways to test a single index. [Shifted squareclasses](branches/R-shifted-factorial-rank.md)
have few independent relations at a Brown root. [Alternating groups](branches/V-character-size.md)
force large traces at mixed orders. [Quadratic orders](branches/B-order-ranks.md)
give a sufficient exclusion test using a binary matrix and a size inequality.
The last test works on every index from 737 to 16,384 by two independent
computations. A proof covering all larger indices is missing.

Balance and many small congruences alone still admit [exponentially many
false assignments](docs/research/2026-12-11-joint-local.md). Checking
[the full unit residues](branches/A-assignment-lists.md) leaves at most three
assignments for any target. The target relevant to Brocard already allows
at most two, and one is always the empty assignment.

[Proofs, checks and limitations](docs/research/2026-12-12-evidence.md) ·
[Next experiments](docs/research/2026-12-12-overnight.md#6-next-session-in-priority-order)

## How far has the search reached?

| Range in $n$ | Evidence and limits |
| --- | --- |
| Through 100,000 | [P4](branches/P-problem.md) proves the exact pairs in Lean. |
| 100,001–110,142 | [R3.55](docs/research/R3-final-closeout.md) gives an independent interval certificate. |
| 4–1,000,000 | [U3.9](branches/U-correlated-prime-witnesses.md) supplies 999,994 exclusions. Two verifiers agree. Only 4, 5 and 7 remain. |
| Through $10^9$ | [P2.1](branches/P-problem.md) records Berndt and Galway’s published search. The project has not rerun it. |
| Through $10^{15}$ | [P2](branches/P-problem.md) is a reported search. P2.2 reproduces a wrong rejection by one modular test in an archived revision. Another prime rules out that specific index. The full range remains unverified here. |
| $10^{15}+1$ through $10^{15}+40{,}000$ | [I5.1](ai/I5.1.md) checks the first 10,000 indices. [A8.75](branches/A8-cubic-gap-deepening.md) supplies ordinary nonsquare witnesses for the next 30,000. This separate interval leaves the preceding gap open. |

## What remains open

A proof must exclude **every remaining index**. Starting from the local U3.9
certificates, a theorem covering all $n\ge1{,}000{,}001$ would suffice.
Using P2.1 moves that starting point to $10^9+1$. The [proof tree](docs/brocard-proof-tree.md)
explains four equivalent ways to exclude an individual index.

| Active question | Current progress | Missing step |
| --- | --- | --- |
| Can a split of $n!/4$ have gap one? | [T4](branches/T-simultaneous-smooth-depth.md) handles up to five supporting primes in a relaxed problem. [T6](branches/T-moving-prime-smooth-support.md) bounds support when the prescribed prime varies. | Control growing support while retaining both the required powers and the unit gap. |
| Can one certify whole intervals? | [R3](branches/R-binary-contraction.md) bounds the rank needed for certain Chinese remainder certificates. | Find certificates uniformly with a proved bound on their size. |
| Can every large nonidentity vector be rejected? | [B5.49](branches/B-order-ranks.md) checks all additional tests through 16,384. [A5.42](branches/A-counting-labels.md) constrains vectors in most short windows. | Force a rejecting prime for each surviving vector, including exceptional indices. |
| Can a Pell equation force a contradiction? | [A6](branches/A-pell-conductor-closure.md) constrains which powers of a unit can realize the factorial coefficient. | Exclude the exact coefficient for every remaining index. |
| Can external primes detect every nonsquare? | [B3.18](branches/B-local-power-audit.md) shows that even all moduli supported on primes through $2n$ miss $n=12,15,23$. | Prove a witness exists for each outstanding index without assuming nonsquareness. |


## Conditional results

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
replaced by a placeholder. Nothing here verifies them. One such assumption is the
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

The sharper reviewed [E1.29 cutoff](branches/E-abc-cutoffs.md) also assumes E1.43. Neither cutoff is close to the verified finite range.

## Evidence and authorship

The mathematics, the text, the code and the Lean proofs here were written by AI models.
OpenAI ChatGPT generated most of the mathematics, scripts and Lean proofs, and supplied AI
referee reviews of its own work. Anthropic Claude reworked and checked parts of that
material, refereed E1.6–E1.10 again and made the A8 Lean proofs build. On December 9, 2026
fresh Claude agents refereed the A10, A11, H3, K4, M4 and conditional-synthesis research
before it was merged. OpenAI Codex and independent AI referees produced the work of December 11–12. **No person has checked any of it.** What a machine has checked:
claims marked `formalized` build in Lean with only the standard axioms (this checks the Lean
statement, not that the English translation matches it). Claims marked `computed` agree
between two methods over a stated range, and `published` ones cite a source an AI read.
Claims marked `derived` have a written proof that passed an independent hostile-referee
review by an AI; the claims database records who reviewed each one and what the pass covered.


The current registry contains **1,902 claims**, including 353 formalized claims and 202 finite computations. The pinned Lean build and axiom audit cover 383 registered declarations. Some of these check only a helper lemma or state a problem.

The [source guide](docs/research/consolidation.md) identifies overlapping manuscripts, evidence limits and reproduction commands. The [claim index](INDEX.md) is generated from `claims.sql`. Standalone Lean drafts outside the registered import tree have separate verification records.

## How it is organized

| Path | What it holds |
| --- | --- |
| `claims.sql` | The source of truth: every claim, its status, sources, dependencies, reviews and computations, as a text dump of the claims database. `claims.sqlite3` is the working copy, built from it with `python3 scripts/restore_db.py` and never committed |
| `INDEX.md` | The claim tree, generated from the database (`claims index`); never edited by hand |
| `branches/` | Handwritten research notes keyed by claim ID with definitions, proofs, failed approaches, related problems, and for each Lean-backed claim a plain-language translation |
| `lean/` | Lean 4 library with registered declarations, generated imports and axiom checks, plus standalone proof drafts |
| `ai/` | Dense digests for AI sessions: `DIGEST.md` for the whole project, `<ID>.md` per claim |
| `parking-lot.md` | Side findings and dropped ideas |
| `scripts/` | `check.py` (the workspace's project check), `restore_db.py` (builds `claims.sqlite3` from `claims.sql`), `run_dataset.py`, `latex_to_md.py` (a paper's LaTeX source to bare-bones Markdown for AI sessions), `digest_progress.py` (progress of the paper digests in `docs/reference/papers/`, made by its `PROTOCOL.md`), and the scripts that reproduce the computations |
| `src/brocard_tools/` | The `claims` command and the project check |
| `docs/` | [Results by topic](docs/research-results.md), [proof tree](docs/brocard-proof-tree.md), [compact context pack](docs/fable/PACK.md), `research/` (proof and computation notes, one per topic, `<GROUP>-<topic>.md`, with the K4 figures and the two Matplotlib scripts that draw them); `data/` (small committed data and certificates, file names starting with the claim group); `guides/research-prompts.md` (how to work here); `reference/literature.md` (the literature index) |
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
uv sync --frozen --extra research         # include SymPy for optional checks
uv run claims --help                     # add claims, record evidence, change statuses
uv run claims digests                    # refresh generated claim notes
python3 scripts/fable/build_pack.py       # rebuild the compact register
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
