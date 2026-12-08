# Brocard problem exploration

Research on the Brocard–Ramanujan conjecture: the equation n! + 1 = m² has no solutions in
positive integers other than (n, m) = (4, 5), (5, 11) and (7, 71). Whether it does is
open. The repository collects what is known and what has been tried: reformulations,
computations, related problems and Lean proofs, each claim with a status that says how
well it is established.

## AI disclosure

The mathematics, the text, the code and the Lean proofs here were written by AI models.
OpenAI ChatGPT generated most of the original mathematics, scripts and Lean proofs,
including the abc branch (E1) and the odd-exponent results (A8.20–A8.45), and supplied AI
referee reviews. Anthropic Claude reworked and checked that material, refereed E1.6–E1.10
again and made the A8 Lean proofs build. **No person has checked them.** What a machine
has checked: claims marked `formalized` build in Lean with only the standard axioms (this checks the Lean statement, not that the English translation
matches it). Claims marked `computed` agree between two methods over a stated range, and
`published` ones cite a source an AI read. Claims marked `derived` have a written proof that
passed an independent hostile-referee review.

## State

- **Exact solution pairs through 100,000 (P4, checked in Lean).** For every
  natural $n\le100000$, the only pairs satisfying $n!+1=m^2$ are $(4,5)$,
  $(5,11)$ and $(7,71)$. Lean verifies modular certificates for this bounded
  classification. [Proof and certificate design](branches/P-problem.md#p4-proof)

- **How far a modular search must look (B3).** Through $n=100000$, the
  least uniform width that finds a prime witness for every nonsolution is
  **215**, attained only at $n=99888$. The first nonsolution missed by width
  256 is **462915**. Its first witness is the prime **463181**, at offset 266.
  Two independent computations agree on the first witness at every index in
  the stated ranges. For growing $X$, a proportion tending to one of all
  indices $n$ in $[X,2X)$ are nonsolutions whose factorial plus one is
  congruent to 1 modulo every positive modulus through $n+H$, whenever
  $H=o(\log X)$. [Finite witnesses](branches/B-modular.md#b33) · [Density bound](branches/B-modular.md#b36) · [First width-256 failure](branches/B-modular.md#b37)

- **Absolute odd-exponent restriction (written proof, heuristic):** explicit Ramaré–Rumely
  and Brun–Titchmarsh estimates give contradictions for all odd primes q≥5 and n≥10^6;
  the replayed dual A8.36 scan covers smaller n. Thus only q=3 can remain for normalized
  odd-prime-power neighbors, if the written argument is accepted (A8.37–A8.45).
  Published theorem statements were inspected. The conditional final contradiction
  (A8.44) is checked in Lean; the analytic assembly that supplies its hypotheses is not,
  and no independent review is recorded.

- **Uniform odd-exponent bound (checked in Lean):** for a normalized
  odd-prime-power neighbor and L=ceil(log₂ n)≥4, (q−1)(L−3)≤L(L+1)+2, in particular
  q≤2L for n>128 (A8.31–A8.35). Elementary cyclotomic and dyadic bounds, no prime-
  distribution assumption. Dual scans through n=10^6 cover all odd prime q, leaving
  nine cubic pairs with empty residual checks (A8.36). No unrestricted conclusion.

- **Large odd prime exponents (computed filter):** through n = 10^7, two integer-only
  methods agree on 101,335 valuation candidates with q > 2ceil(log₂ n); tests at
  7, 11, 13, 17 leave none. The implication uses A8.24–A8.25, which are checked in Lean.

- **Cubic normalized neighbors (computed filter):** through n = 10^6, two integer-only
  capacity scans leave the same nine indices, all below 350, and exact residual checks
  find none. The finite exclusion uses A8.20, the case q = 3 of the Lean-checked A8.29–A8.30
  (not yet stated as its own Lean corollary); the unrestricted conjecture remains open.

- **Open:** the conjecture itself, and even whether there are finitely many solutions.
- **Other Lean results:** for n ≥ 32 a square below
  the root m cannot be closer than n/2 + 1 unless at distance 0 or 1 (A10.16); two
  exclusion criteria from primes near 2n (B7.2; that each applies infinitely often is
  Dirichlet's theorem, not part of the Lean statement); lemmas about the factors, the Pell
  equation and character matrices. Some conclusions are conditional on published prime
  bounds (A8.8).
- **Assuming abc (E1.1–E1.5):** only finitely many indices solve Brocard’s equation.
  More generally, for each η > 0 and all sufficiently large n, every positive integer m
  and every k ≥ 2 satisfy |mᵏ − n!| ≥ (n!)^(1 − 1/k − η). Consequently, the closest
  perfect power on each side of n! is eventually the adjacent square. All five are
  checked in Lean, with abc as an explicit hypothesis. The proofs give no numerical
  cutoff. [Proofs and verification](branches/E-geometry.md)
- **Sums and differences of equal powers (E1.6–E1.8).** Assuming abc, every
  positive-base representation n! = xᵏ ± yᵏ with k ≥ 5 requires
  n < max(363058741, 125 log K), where K is the abc constant at ε = 1/999.
  Unconditionally, the only even-power sum with k ≥ 4 is 2! = 1ᵏ + 1ᵏ.
  At large n the conditional classification therefore leaves cubic sums, cubic
  differences and quartic differences. [Proofs](branches/E-geometry.md#e16-conditional-exponent-cap-for-sums-and-differences-of-powers)
- **Common divisor for cubes (E1.9–E1.10).** Let G³ be the largest cube
  dividing n!. If n ≥ 7,000,000 and n! = x³ ± y³ for positive integers x,y,
  then gcd(x,y) < G exp(−n/10), unconditionally. The proof uses the primes
  congruent to 2 modulo 3 that must divide the sum or difference of the
  reduced bases. E1.6–E1.10 passed two independent AI proof reviews (ChatGPT and
  Claude) and have no Lean declarations. [Proof and explicit constants](branches/E-geometry.md#e19-the-common-divisor-in-cubic-representations)
- **Probability:** two explicit models give the chance at n of roughly 1/(2√n!) or
  2^π(n)/√n! (branch I). These are model outputs (the analysis behind them is unreviewed),
  not facts about any particular n.
- **Generalized, n! + A = m^k (branch J):** a prime shift p forces n < 2p (formalized).
  For k ≥ 3 and |m| ≥ 2 an argument in the repository gives 2|m^k − n!| > n; it uses
  published estimates that have not been read here, so it is not established.
- **Gamma and logarithms (branch K):** formalized: for n ≥ 1 no shift makes n!, (n+1)!,
  (n+2)! all powers of one base b ≥ 2, and the exact precision a logarithmic test would
  need.
- **Distances to powers (branch M):** formalized: if one positive shift takes two
  factorials to different powers of one base, bounds in the base's largest prime limit the
  indices, with the complete list for base 2; and 7! is exactly 127 from the nearest cube.
  A written argument here, not yet reviewed, says no later factorial does better per unit
  of n.
- **Side problems (branch N):** formalized: |7! − m⁴| ≥ 944; a shift p that makes two
  neighbouring factorials in a k-th power ratio into k-th powers satisfies (n−1)! < p²,
  and the smallest such shifts are −10044 and 11664. The bounds for even powers near n! at
  all n are unreviewed written proofs.
- **Shift 1 (branch R):** formalized: a product of four consecutive integers plus 1 is a
  square (the three known solutions have this form); if every prime exponent of n! is
  matched exactly, the leftover factor is 1 or at least the next prime after n. For n ≥ 9
  local tests at primes up to n cannot distinguish the four-factor family (unreviewed).
- **Elsewhere (branch S):** another repository states in Lean that a 27-state Turing
  machine halts exactly if there is a further solution (read, not built here).
- **Other branches:** a counting bound from the literature (C5.1), a refuted approach
  (D3.3), other models (F) and a list of blocked approaches (G). A search up to n = 10¹⁵ is reported
  elsewhere and was not repeated here (P2).
- **Variants:** for fixed non-square offsets, products of 6 or 8 consecutive integers and
  related equations, several complete answers are proved or found by computation
  (branch H).
- **Earlier computations, now heuristic:** no further solution
  for 10¹⁵ < n ≤ 10¹⁵ + 10000 (I5.1); for n ≥ 383 no solution has a square w² with
  m − w² from 2 to 10⁸, or w² − m in that range and not of the form u² ± 1 (A10.17);
  neighbors near perfect powers up to n = 2^256 (A8.18). For these and other claims,
  scripts of the computation were removed on 2026-12-07, so two methods no longer stand in
  the repository; each becomes `computed` again when two methods reproduce it.
- **Claimed but not verified:** large solutions have Pell index 1 or 2 (A6.14);
  perfect-power restrictions on the neighbors (A8.10, A8.17). These rest on unread
  published theorems.
- **Not verified:** apart from the pages listed as read in `docs/reference/literature.md`,
  every literature result is a lead whose source has not been read here.

### Where to look next

An effective cubic exclusion for the normalized neighbors, and a lower bound on the weight
that every vector of the doubled case's matrix must omit. This is a judgment, not a
probability.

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
| `scripts/` | `check.py` (the workspace's project check), `restore_db.py` (builds `claims.sqlite3` from `claims.sql`), `run_dataset.py`, `latex_to_md.py` (a paper's LaTeX source to bare-bones Markdown for AI sessions), and the scripts that reproduce the computations |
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
