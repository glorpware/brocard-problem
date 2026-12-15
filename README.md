AI slop maths for Brocard's conjecture made by a fool (me). I wanted to see if available models would be capable of proving it with some guidance, but openai beat me to it. I like this one because I found it myself back in high school by being a huge nerd who knew her factorials and noticed that 71²=7!+1 (which in itself looks nice because of the 7 and 1 symmetry) and then that 5!+1=11² and 4!+1=5². Couldn't find more, and a quick online search broke my poor heart. what a funny unsolved problem. Anyway, dumping this, if anyone on this planets wants to look at it. I'll update from time to time may, to deliver something that can be understood by a human, maybe there's something interesting in all the unrelated explorations.

# Brocard–Ramanujan problem

**Lean checked the exact classification in an isolated build.** For natural
numbers $n,m$, the only pairs satisfying $n!+1=m^2$ are $(4,5)$, $(5,11)$
and $(7,71)$. We call such an $n$ a **Brown index**. The
[proof and verification record](docs/research/height-verification.md)
give the theorem statements, assumptions, commands and checks.

For $n\ge100{,}000$, a solution would make $N=n!/4$ the product of the
consecutive integers $(m-1)/2$ and $(m+1)/2$. Let $R$ be the product of
the distinct primes dividing $N$ and $S$ the product of those occurring
just once. [The quadratic height inequality H](docs/research/conditional-height.md)
would force $N\le e^{72}R^7S^4$. An explicit factorial estimate gives
$N>e^{72}R^7S^4$ throughout this range. P4 covers the smaller indices.

[The proof of H](docs/research/height-sources.md) uses a cyclic estimate
from OpenAI's Beal work. Applying it to a quadratic unit and its negative
handles either choice of consecutive factor for each prime power.
The [4.36.0 compatibility patch](lean/patches/README.md) adapts 43 of
the 798 imported OpenAI modules.
The final result [E8.21](ai/E8.21.md) needs no abc or other number-theoretic
hypothesis. It is AI-authored with AI review and no recorded human check.
The default library still registers [P](ai/P.md) as the conjecture statement.
The optional verification leaves that registration unchanged.

[Conditional classification E8](docs/research/conditional-height.md) ·
[Six branches, residue rank and reconstruction](docs/research/2026-12-15-six-branches.md) ·
[Ten earlier papers and their limits](docs/research/2026-12-14-web-integration.md) ·
[Review of PRO-01 through PRO-10](docs/research/2026-12-12-pro-integration.md) ·
[Pairs, consecutive products and prime witnesses](docs/research/2026-12-12-complementary.md) ·
[Overnight research report](docs/research/2026-12-12-overnight.md) ·
[Claim index](INDEX.md) · [Results by topic](docs/research-results.md) ·
[Proof tree](docs/brocard-proof-tree.md) ·
[Source and branch guide](docs/research/consolidation.md) · [Tools](#tools)

## What is settled

The results below also have arguments independent of the cyclic estimate.

- **Known pairs and initial range.** Lean checks the three pairs and proves
  the classification through $n=100{,}000$ (P1, P4). For example,
  $7!+1=5041=71^2$. [Proofs](branches/P-problem.md)
- **Unconditional count.** If $B(X)$ counts Brown indices up to a positive
  integer $X$, Lean checks [C5.17](lean/Brocard/Analytic/BrownPolylogCount.lean).

  $$B(X)\le 10{,}000\thinspace(\lfloor\log_2 X\rfloor+2)^3.$$

  For real $X\ge64$, Lean also checks a [tighter explicit cubic polynomial](lean/Brocard/Analytic/DyadicPolynomial.lean)
  in $\lfloor\log_2 X\rfloor$. The count is [little-o of every fixed positive power](lean/Brocard/Approximation/SubpowerCount.lean) of $X$.

  For $n\ge4$, set $a=(m-1)/2$. Then $a(a+1)=n!/4$. The consecutive factors
  are coprime, so each prime power goes to one side. Nearby solutions must
  assign the prime powers of a common factorial in sufficiently different ways.
  For integers $N\ge64$ and $0\le H\le N/(10\log(2N))$, [Lean proves](lean/Brocard/Analytic/UniformBrownWindow.lean)
  that there are at most $2\log N$ Brown indices in the closed interval $[N,N+H]$.
  A [reviewed refinement](branches/C-autocorrelation-bounds.md) gives
  $B(X)\le0.532687(\log X)^3+O((1+\log X)^2)$.
  [Counting proof](branches/C-brown-index-count.md) ·
  [Limits of the counting argument](branches/C-brown-index-count-r2.md)
- **A smaller count for square neighbors.** If $a$ or $a+1$ is square,
  a reviewed proof gives $O_\epsilon((\log X)^{11/4+\epsilon})$ indices
  through $X$ for every $\epsilon>0$. This includes $7!/4=35\cdot36$.
  The same bound holds for a larger class defined by the primes in a
  squarefree part. The general counting argument gives exponent three.
  [Counting argument](docs/research/2026-12-11-diffuse-labels.md)
- **Which prime powers can go together?** At a large Brown index, the
  [binary residue matrix](branches/E-factorial-endpoint.md)
  has rank $\gg n^{1/4}(\log\log n)^2/(\log n)^3$.
  [Both signs](branches/E-sign-endpoint.md) force large pairings.
  [E3.153–156](branches/E-count-by-rank.md) bound the number of
  exceptions to larger dimensions. The
  [proposed class group quotient test](branches/E-class-character-twist.md)
  admits every input $n\ge8$, including nonsolutions.
- **Beyond the first pairing.** In a [related family](branches/E-many-order-four.md),
  both signs admit many Tate–Shafarevich factors of orders two and
  four. At $B=4096$ the [positive group](branches/E-4096-fourth.md)
  also has two of order sixteen. This example fails the factorial test.
- **Which gaps are settled?** The only consecutive Brown indices are
  **4 and 5** (C5.86). Two interpolation determinants exclude starts
  at or above $10^9$ and a published search covers the rest. The only
  pair at distance two or four is $5,7$ (C5.6). A pair $n,n+3$
  with a perfect square anywhere from $n$ through $n+4$ must be $4,7$
  (C5.51). That argument needs the square condition. E8.21 gives the
  same conclusion without it. D3.27 excludes three
  solutions at prescribed even gaps beyond an explicit threshold.
  [Pairs](branches/C-analytic.md) · [Adjacent indices](docs/research/2026-12-12-adjacent-determinants.md) ·
  [Distance three](docs/research/2026-12-12-regulator-gap.md) ·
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
force large traces at mixed orders. [Quadratic orders](branches/B-placement-comparison.md)
require one specific nontrivial squareclass to pass all the stated quadratic tests.
This removes the earlier size hypothesis. Two computations find no such
survivor from 728 through 32,768. A proof for all larger indices is missing.

[Fixed lists](branches/B-reconstruction-cover.md) have a sharp leading
cost under balance and congruence tests. [False assignments](branches/B-quotient-tuning.md)
pass both at optimal leading support. The [unit map](branches/A-assignment-lists.md)
allows three assignments at most, two at Brocard's target including
the empty one.

[Proofs, checks and limitations](docs/research/2026-12-12-evidence.md) ·
[Current priorities](docs/research/2026-12-15-six-branches.md#next-tests)

The [complementary investigations](docs/research/2026-12-12-complementary.md)
settle the odd-part valuation formula H3.37 for every length divisible by
eight. For even $k\ge6$ the number of positive starts $a$ with
$1+a(a+1)\cdots(a+k-1)$ square is at most $(11/10+o(1))k$ as $k$ grows.
The factorial asks about the specific start $a=1$. The [Wilson run
law](branches/B-wilson-run-law.md) describes how a prime chosen at random
excludes groups of nearby indices. For each fixed $0<c<\sqrt{10000/4247}$,
[the reviewed Wilson refinement](branches/B-wilson-smooth-density.md)
gives squareclass independence for every sufficiently late block
$[N,N+\lfloor c\sqrt N\rfloor]$. Its
[continuations](branches/B-wilson-valuation-rank.md) investigate independence
modulo all powers. These later arguments await independent review.
These Wilson results give no witness at a prescribed index.

Two proposals target one index. [A6.158](branches/A-web-factorial-order.md)
tests a whole interval of primes through Bernoulli numbers.
[E2.44](branches/E-web-residual-mass.md) constrains both factors even
without the gap of one. Neither gives an exclusion for every large index.

## How far has the search reached?

| Range in $n$ | Evidence and limits |
| --- | --- |
| Through 100,000 | [P4](branches/P-problem.md) proves the exact pairs in Lean. |
| 100,001–110,142 | [R3.55](docs/research/R3-final-closeout.md) gives an independent interval certificate. |
| 4–1,000,000 | [U3.9](branches/U-correlated-prime-witnesses.md) supplies 999,994 exclusions. Two verifiers agree. Only 4, 5 and 7 remain. |
| Powers of two, $2^3$ through $2^{128}$ | [V5.80](docs/research/2026-12-12-field-supplement.md) gives a prime nonresidue witness for each of 126 indices. This is a sparse family. |
| Through $10^9$ | [P2.1](branches/P-problem.md) records Berndt and Galway’s published search. The project has not rerun it. |
| Through $10^{15}$ | [P2](branches/P-problem.md) is a reported search. P2.2 reproduces a wrong rejection by one modular test in an archived revision. Another prime rules out that specific index. The project has not reproduced that search in full. |
| $10^{15}+1$ through $10^{15}+100{,}000{,}000$ | [P2.3](ai/P2.3.md) excludes every index. Two methods agree on each first rejecting prime above its block. This separate interval includes the first 40,000 checks of [I5.1](ai/I5.1.md) and [A8.75](branches/A8-cubic-gap-deepening.md). This computation covers only the indicated interval. |

## Independent approaches

The [proof tree](docs/brocard-proof-tree.md) gives four equivalent tests.
An independent proof could start at $1{,}000{,}001$ using U3.9 or at $10^9+1$ using P2.1.

| Active question | Current progress | Missing step |
| --- | --- | --- |
| Can a split of $n!/4$ have gap one? | With P2.1, [B8.55–56](branches/B-neighbor-support.md) require at least 3,630 distinct primes on each side. | Control growing support while retaining both the powers and the gap. |
| Can one certify whole intervals? | [R3](branches/R-binary-contraction.md) bounds the rank needed for certain Chinese remainder certificates. | Find certificates uniformly with a proved bound on their size. |
| Can the necessary squareclass be rejected? | [B6.32](branches/B-placement-comparison.md) identifies the word. [B5.56–57](branches/B-pro-rank.md) bound the finite survivors. | Find a rejecting row at or below $n$ even at exceptional indices. |
| Can a Pell equation force a contradiction? | [A6.116–119](branches/A-signed-exponents.md) leave maximal-order exponents $1,2,3,6$, with explicit bounds for $3,6$. | Exclude the exact coefficient, including possible cubic exceptions. |
| Can external primes detect every nonsquare? | [B3.18](branches/B-local-power-audit.md) shows that even all moduli supported on primes through $2n$ miss $n=12,15,23$. | Prove a witness exists for each outstanding index without assuming nonsquareness. |


## Conditional results

Either of [two spectral estimates](docs/research/conditional-height-sources.md)
implies H, which suffices for [E8](docs/research/conditional-height.md).
The [complete proof](branches/E8-conditional-height.md) uses the cyclic estimate.

The [trace inequality](docs/research/height-traces.md) is equivalent to H
by the [normalized jet construction](docs/research/height-jets.md).
Independent checks include an elementary estimate through trace $2^{53}$
and [finite searches](docs/research/height-range.md) through $2^{100}$.

The [ordinary abc assumption](branches/E-geometry.md) implies finiteness
(E1.1). It also implies that the nearest perfect powers on either side of a
sufficiently large factorial are squares (E1.5). For positive integers
$a+b=c$ with $\gcd(a,b)=1$ and any $\varepsilon>0$ it gives
$c<K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$, with no numerical
$K_\varepsilon$. The radical is the product of distinct prime divisors. Lean
takes `Brocard.AbcBound` explicitly.

The project also [assumes](AGENTS.md) the December 2026 announcement by
Levent Alpöge and an unnamed colleague. Their announcement has no published
proof. The Lean archive contains proof placeholders.
[E1.43](branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)
assumes $c\le K_j\operatorname{rad}(abc)^{1+1/(j+1)}$ for every integer $j\ge0$,
with $K_j=2^{2^{2^{12j+90}}}$. At $j=0$, Lean checks the implication
$n<2^{2^{90}-88}$ (E1.22). $K_0$ exceeds the $10^{141698}$ needed to
close the search (E1.23). The sharper [E1.29 cutoff](branches/E-abc-cutoffs.md)
also assumes E1.43 and leaves a gap. [Research synthesis](docs/conditional-synthesis.md).

Two different sets of **unproved zeta hypotheses** give explicit spacing.
The [quartic-field argument](docs/research/2026-12-12-cubic-exception.md)
requires GRH only for quartic fields containing $\sqrt2$ and classifies
pairs through distance 43. The [three-exponent argument](docs/research/2026-12-12-three-exponents.md)
uses C5.69 to reach distance 89. Both use P2.1 below $10^9$ and leave an
isolated fourth index possible. Neither argument uses abc.

## Evidence and authorship

All work is AI-authored. Claude reviewed A10, A11, H3, K4, M4 and the
conditional synthesis on December 9. Codex and AI referees contributed
December 11–12. The Wilson work has a separate review.
The [December 14 record](docs/research/2026-12-14-web-sources.md)
lists 176 proposals and two open questions.
[December 15](docs/research/2026-12-15-six-branches.md) covers six
branches and follow-ups. Its Lean drafts are uncompiled.
**No human review is recorded.**

Of **2,792 claims**, 462 are formalized, 1,265 reviewed deductions
and 253 finite computations. **691 claims link to Lean.** The earlier
[library audit](lean/AuditAll.lean) covered 464 registered declarations,
including the 462 formalized claims. Another 227 claim records cite files
under `lean/drafts`. Some are partial or uncompiled. The separate
[E8 audit](lean/AuditHeight.lean) covers the 23 height files under the
4.36.0 pins. Its results are recorded with those claims, outside the
default library’s formalization count.

[Replay guide](docs/research/consolidation.md) ·
[Public history](docs/public-history.md) ·
[Formalization notebook](docs/research/lean-ideas.md).

## How it is organized

| Path | What it holds |
| --- | --- |
| `claims.sql` | Claim registry and evidence. Restore the untracked `claims.sqlite3` from it. |
| `INDEX.md` | Claim tree generated by `claims index` |
| `branches/` | Definitions, proofs, failures and plain-language translations keyed by claim ID |
| `lean/` | Lean library, imports, axiom checks and standalone drafts |
| `ai/` | Project digest and one note per claim |
| `parking-lot.md` | Side findings and discarded ideas |
| `scripts/` | Reproduction, checks, registry and conversion tools |
| `src/brocard_tools/` | The `claims` command and project checker |
| `docs/` | [Results](docs/research-results.md), [proof tree](docs/brocard-proof-tree.md), [paper digests and original sources](docs/reference/papers/), [rebuild reports and context pack](docs/computations/README.md), [research guides](docs/guides/research-prompts.md), [literature](docs/reference/literature.md), proofs, small datasets and certificates |
| `assets.json` | Paths, sizes and checksums for external inputs cached in `assets/fetched/` |
| `tests/` | Tooling and research tests |

Large results live outside Git in `../results/`. Each computation has a
SQLite database and a README recording its command, commit and inputs.

### Claim statuses

formalized (Lean-checked) · published (source read, theorem cited) · derived (informal
proof reviewed by an independent AI referee) · computed (finite check, two independent
methods, range stated) · heuristic · conjecture · refuted or blocked. The database refuses
a status its evidence doesn't support. A finite computation is never a proof.

## Tools

```sh
python3 scripts/restore_db.py            # initialize a fresh checkout
uv sync --frozen --extra research         # optional SymPy
uv run claims --help                     # registry commands
uv run claims digests                    # refresh generated claim notes
python3 scripts/fable/build_pack.py       # rebuild the compact register
uv run claims index                      # regenerate INDEX.md
uv run claims lean-files                 # regenerate lean/Brocard.lean and lean/Audit.lean
uv run claims lean-verify                # Lean build and axiom audit
python3 -I scripts/check.py              # project check (the workspace checker runs it too)
python3 -I scripts/latex_to_md.py SRC OUT.md --source-label 'Source: arXiv:…'  # paper source to Markdown
uv run pytest                            # offline tests
uv run ruff format && uv run ruff check && uv run mypy
```

`lean/lean-toolchain` selects Lean 4.36.0. `lean/lakefile.toml` selects Mathlib
v4.36.0, and `lean/lake-manifest.json` locks the exact dependency revisions.
The most recent audit of the entire default library used Lean 4.24.0.
The [isolated height build](docs/research/height-verification.md#reproduction)
used 4.36.0 and its own axiom audit. It covers the E8 proof, its
dependencies and the optional calculations described there.

Lean is installed with elan in `~/.elan`. The commands below use its full path.
`lean/.lake` is a symbolic link to a build folder in `~/.cache/ws`, never part of the
repository. To set it up in a fresh checkout:

```sh
C=~/.cache/ws/brocard-problem-exploration
mkdir -p $C/lake && ln -s $C/lake lean/.lake
cd lean && MATHLIB_CACHE_DIR=$C/mathlib-cache ~/.elan/bin/lake exe cache get
```
