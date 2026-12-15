<details>
<summary><strong>71² = 7! + 1</strong> · How it started</summary>

AI slop maths for Brocard's conjecture made by a fool (me). I wanted to see if available models would be capable of proving it with some guidance, but openai beat me to it.

I like this one because I found it myself back in high school by being a huge nerd who knew her factorials and noticed that 71²=7!+1 (which in itself looks nice because of the 7 and 1 symmetry) and then that 5!+1=11² and 4!+1=5². Couldn't find more, and a quick online search broke my poor heart. what a funny unsolved problem.

Anyway, dumping this, if anyone on this planets wants to look at it. I'll update from time to time may, to deliver something that can be understood by a human, maybe there's something interesting in all the unrelated explorations.

</details>

# Brocard–Ramanujan problem

**Which factorials are one less than a perfect square?**

To get $n!$, multiply the integers from $1$ to $n$. For example,
$4! = 1\cdot2\cdot3\cdot4 = 24$. Add one and you get $25$, a square.
The same thing happens at $5$ and $7$. Why skip $6$? Because $6!+1=721$
falls between $26^2$ and $27^2$.

| $4! + 1$ | $5! + 1$ | $7! + 1$ |
| :---: | :---: | :---: |
| $25 = 5^2$ | $121 = 11^2$ | $5041 = 71^2$ |

**These are the only three solutions.** Over the natural numbers (including zero),
the only pairs $(n,m)$ satisfying $n!+1=m^2$ are $(4,5)$, $(5,11)$ and $(7,71)$.

> [!NOTE]
> Lean 4.36.0 checked the [full proof](docs/research/height-verification.md)
> in a separate build. It uses an estimate from OpenAI’s work on Beal’s
> conjecture and requires no unproved number-theoretic assumptions.
>
> AI systems wrote and reviewed the research. No human review is recorded.

[Proof idea](#why-there-is-no-fourth-solution) · [Lean check](#what-lean-checked) · [Explore](#beyond-the-proof) · [Tools](#tools)

## Why there is no fourth solution

Subtract one from $71^2$ and factor the difference of squares. Then halve both factors.

$$
\begin{aligned}
7! &= 71^2-1 = 70\cdot72,\\
\frac{7!}{4} &= 35\cdot36.
\end{aligned}
$$

The result is a pair of **consecutive numbers**. They share no prime divisor,
so every copy of a given prime stays on one side. Here $35=5\cdot7$ and $36=2^2\cdot3^2$.

The [same trick](lean/Brocard/Arithmetic/ConsecutiveFactors.lean) works for
any solution with $n\ge 4$. The factorial is even, so $m$ is odd.
Halving $m-1$ and $m+1$ gives consecutive integers $a$ and $a+1$.

$$
N=\frac{n!}{4}=a(a+1).
$$

Can we split the prime powers of $N$ into two groups whose products differ
by exactly one? The proof handles two ranges.

- **Through 100,000**, a [sieve checked in Lean](lean/Brocard/Problem/CertifiedSieve.lean)
  rules out all other indices by testing which remainders a square can have.
- **From 100,000 onward**, the two descriptions of $N$ give contradictory
  bounds. The factorial accumulates repeated prime factors faster than the
  bound for consecutive integers allows.

<details>
<summary><strong>The two bounds</strong> · Where the height inequality enters</summary>

Let $R$ be the product of the distinct primes dividing $N$. Let $S$ be
the product of the primes that occur exactly once. In the example above,
$R=2\cdot3\cdot5\cdot7=210$ and $S=5\cdot7=35$.

For a hypothetical solution with $n\ge100{,}000$, both rows would apply.

| Description of $N$ | Consequence |
| --- | --- |
| [Consecutive factors](docs/research/conditional-height.md#2-from-a-trace-to-consecutive-factors) | $N\le e^{72}R^7S^4$ |
| [A quarter of a factorial](docs/research/conditional-height.md#4-the-analytic-comparison) | $N>e^{72}R^7S^4$ |

Look at the prime $2$. Whether it occurs twice or a thousand times, it
contributes just $2^7$ to the upper bound. In $N$ itself, each extra copy
doubles the product.

The [upper bound](docs/research/conditional-height.md) follows from a
height inequality called **H**. The [proof of H](docs/research/height-sources.md)
applies OpenAI’s cyclic estimate to the quadratic unit
$t=m+\sqrt{n!}$ and to $-t$. Using both signs accounts for either choice
of factor for each prime power.

The [complete argument](branches/E8-conditional-height.md) connects these steps.
Of the [two approaches to H](docs/research/conditional-height-sources.md),
Lean uses the cyclic one. For a different view, see the
[equivalent trace inequality](docs/research/height-traces.md), the
[proof of equivalence](docs/research/height-jets.md) and the
[finite checks](docs/research/height-range.md).

</details>

## What Lean checked

Lean is a proof assistant. It checks each step against definitions, earlier
theorems and allowed axioms. Here it checked both the
[exact pairs](lean/drafts/ConditionalHeight/SourceClassification.lean)
and the [original problem statement](lean/Brocard/Problem/Statement.lean).

The [verification record](docs/research/height-verification.md) explains how
the statements were compared. [Six checkers](docs/research/height-verification.md#kernel-replay)
accepted the exported proof. To repeat the check, follow the
[isolated build instructions](docs/research/height-verification.md#reproduction).

<details>
<summary><strong>Why does the index still say “conjecture”?</strong></summary>

[P](ai/P.md) records the question in the default library.
[E8.21](ai/E8.21.md) records the answer. Its registry status is `derived`.
The Lean verification ran separately, so the default library’s count of
formalized claims excludes it.

The [height audit](lean/AuditHeight.lean) used Lean and Mathlib 4.36.0.
A [compatibility patch](lean/patches/README.md) adapts 43 of the 798 imported
OpenAI modules. The [last full audit of the default library](lean/AuditAll.lean)
used Lean 4.24.0. The proof export depends only on `propext`,
`Classical.choice` and `Quot.sound`.

</details>

## Beyond the proof

**How big a prime do you need to spot a nonsquare?**

The number $12!+1$ is a nonsquare. Yet every time you divide it by a
positive integer built from primes up to $24$, some square gives the same
remainder. [Lean checks this](branches/B-local-power-audit.md) for
$n=12,15,23$ with primes up to $2n$.

Browse the [results by topic](docs/research-results.md) or follow the
[proof tree](docs/brocard-proof-tree.md) to see which results depend on
one another. Earlier notes that call the problem open predate the height proof.

<details>
<summary><strong>How close together could solutions be?</strong></summary>

Call $n$ a **Brown index** if $n!+1$ is a square. The following pair
results use the published search through one billion and are independent
of the height proof.

- [Only 4 and 5 are consecutive](docs/research/2026-12-12-adjacent-determinants.md).
- [At distance two or four](branches/C-analytic.md), the only pair is $5,7$.
- [At distance three](docs/research/2026-12-12-regulator-gap.md), if $n$ and $n+3$
  both work and there is a square from $n$ through $n+4$, the pair must be $4,7$.

There are also [bounds for triples](branches/D-pade-triple-cutoff.md) and
independent ways to estimate the number of solutions.

- The [counting argument](branches/C-brown-index-count.md) bounds the number
  of Brown indices up to $X$ by [a cubic in the logarithm](lean/Brocard/Analytic/BrownPolylogCount.lean).
  See the [sharper polynomial](lean/Brocard/Analytic/DyadicPolynomial.lean),
  [short intervals](lean/Brocard/Analytic/UniformBrownWindow.lean),
  [growth compared with powers of X](lean/Brocard/Approximation/SubpowerCount.lean)
  and [limits of this approach](branches/C-brown-index-count-r2.md).
- An [AI-reviewed refinement](branches/C-autocorrelation-bounds.md) gives
  an upper bound with leading term $0.532687(\ln X)^3$. When one neighbor is a square,
  as $36$ is in the example, [a smaller exponent works](docs/research/2026-12-11-diffuse-labels.md).

</details>

<details>
<summary><strong>Can a test rule out one index at a time?</strong></summary>

A [survey of 17 fields](docs/research/2026-12-11-field-survey.md)
connects [shifted factorials](branches/R-shifted-factorial-rank.md),
[quadratic orders](branches/B-placement-comparison.md) and
[alternating groups](branches/V-character-size.md).
A [graph construction](branches/V-alternating-characters.md) recovers the
three roots $5,11,71$ as dimensions of representations of alternating groups. The [obstruction](branches/V-character-disk.md)
uses a stronger condition than the factorial equation alone supplies.

Other approaches include [Pell equations](branches/A-signed-exponents.md),
[interval certificates](branches/R-binary-contraction.md),
[finite rank tests](branches/B-pro-rank.md) and
[the size of each factor’s prime support](branches/B-neighbor-support.md).
Two proposals use [Bernoulli numbers](branches/A-web-factorial-order.md)
and [restrictions on both factors](branches/E-web-residual-mass.md).

A [test based on Wilson’s theorem](branches/B-wilson-run-law.md) can rule
out groups of nearby indices. Even the [refined argument](branches/B-wilson-smooth-density.md)
leaves open how to find a rejecting prime for a prescribed index.
[Further work on higher powers](branches/B-wilson-valuation-rank.md) awaits
independent review. Some of those arguments assume the abc conjecture.

</details>

<details>
<summary><strong>Which ways of splitting the prime powers can fool a test?</strong></summary>

Some [splits pass the balance and congruence tests](branches/B-quotient-tuning.md)
even when the factors are not consecutive. A separate argument bounds
[how many guesses suffice](branches/B-reconstruction-cover.md) to reconstruct
a candidate. The [unit map](branches/A-assignment-lists.md) limits the choices.
A proposed [class group test](branches/E-class-character-twist.md)
accepts every input from $8$ onward.

The [binary residue matrix](branches/E-factorial-endpoint.md)
captures restrictions on which primes can go together. The arguments
study [both signs](branches/E-sign-endpoint.md),
[exceptional ranks](branches/E-count-by-rank.md) and
[higher pairings](branches/E-many-order-four.md).
The [example at 4,096](branches/E-4096-fourth.md) fails the factorial test.

</details>

## How far has the search reached?

The proof uses the check through **100,000**. A separate search covered
100 million consecutive indices just above $10^{15}$.

<details>
<summary><strong>Search ranges, certificates and caveats</strong></summary>

| Range of $n$ | What was checked |
| --- | --- |
| Through 100,000 | [Lean proof P4](branches/P-problem.md) of the exact pairs. |
| 100,001–110,142 | [Independent interval certificate](docs/research/R3-final-closeout.md). |
| 4–1,000,000 | [Two verifiers](branches/U-correlated-prime-witnesses.md) agree on 999,994 exclusions. |
| $2^3$ through $2^{128}$ | [126 powers of two](docs/research/2026-12-12-field-supplement.md) only. |
| Through $10^9$ | [Berndt and Galway’s published search](ai/P2.1.md). The project did not rerun it. |
| Through $10^{15}$ | [Reported search](ai/P2.md), never reproduced here in full. [One archived test](ai/P2.2.md) rejected an index incorrectly. A different prime excludes that index. |

[Two computations](ai/P2.3.md) also excluded all 100 million indices
immediately **after** $10^{15}$. This separate interval includes the
[first 40,000 checks](ai/I5.1.md) in the [cubic gap study](branches/A8-cubic-gap-deepening.md).
It does not verify the preceding search.

</details>

## Conditional results

Some earlier arguments assume the abc conjecture or hypotheses about zeta
zeros. The final proof is independent of both.

<details>
<summary><strong>What follows from abc or hypotheses about zeta zeros?</strong></summary>

The [ordinary abc conjecture](branches/E-geometry.md) implies that only
finitely many indices work. It supplies no numerical cutoff.

For a separate investigation the project [assumed](AGENTS.md) a December
2026 announcement by Levent Alpöge and an unnamed colleague.
The [explicit abc inequality](branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)
has no published proof in the project record. Even the
[sharper cutoff](branches/E-abc-cutoffs.md) leaves a gap.
See the [conditional synthesis](docs/conditional-synthesis.md).

Under different unproved hypotheses about zeta zeros, the
[quartic-field argument](docs/research/2026-12-12-cubic-exception.md)
classifies pairs up to distance 43 and the
[three-exponent argument](docs/research/2026-12-12-three-exponents.md)
reaches 89. Both rely on the published search through $10^9$.
Either would still allow an isolated fourth index.

</details>

## Reading the archive

Use the [claim index](INDEX.md) to look up a result and its status. The [paper index](docs/reference/papers/) links the
digests and original sources.

<details>
<summary><strong>What do the 2,794 claim records mean?</strong></summary>

| Status | Count | Evidence |
| --- | ---: | --- |
| Formalized | 462 | Lean checked the registered result in the default library. |
| Derived | 1,265 | An independent AI reviewer checked an informal proof. |
| Computed | 253 | Two methods agreed over a stated finite range. |
| Published | 17 | The cited source was read. |
| Heuristic | 750 | Usually an unproved idea. Individual records also list separate checks. |
| Conjecture | 20 | A question or hypothesis, including the original target. |
| Blocked | 21 | The approach reached a specific obstacle. |
| Refuted | 6 | A counterexample or contradiction rules it out. |

**693 records link to Lean.** The default audit covers 464 declarations.
Another 229 records cite files under [drafts](lean/drafts/).
Some drafts are partial or uncompiled. Lean checked a
[second route to the three pairs](docs/research/trace-classification.md)
in an isolated build using the same cyclic estimate. See the
[formalization notebook](docs/research/lean-ideas.md).

</details>

<details>
<summary><strong>Where are the papers, reviews and unfinished ideas?</strong></summary>

- **Research notes.** The [source guide](docs/research/consolidation.md)
  connects the [literature](docs/reference/literature.md),
  [proofs by claim](branches/) and [evidence checks](docs/research/2026-12-12-evidence.md).
- **Other experiments.** Explore [consecutive products](docs/research/2026-12-12-complementary.md),
  [ten research proposals](docs/research/2026-12-12-pro-integration.md),
  [the overnight report](docs/research/2026-12-12-overnight.md)
  and the [parking lot](parking-lot.md).
- **Reviews.** Claude and Codex contributed to the AI reviews. See
  [ten earlier manuscripts](docs/research/2026-12-14-web-integration.md),
  [their source records](docs/research/2026-12-14-web-sources.md),
  [six later investigations](docs/research/2026-12-15-six-branches.md)
  and their [remaining questions](docs/research/2026-12-15-six-branches.md#next-tests).
- **Project records.** Read the [public history](docs/public-history.md),
  [AI digests](ai/) and [research prompts](docs/guides/research-prompts.md).

</details>

## Tools

For the full classification, use the [Lean reproduction guide](docs/research/height-verification.md#reproduction).
For the project checks and the default library, start at the repository root.

<details>
<summary><strong>Restore the database and run the tests</strong></summary>

In a fresh checkout, use Python 3.14 and the `uv` package manager.
The first command creates a local `claims.sqlite3` from [claims.sql](claims.sql).
It refuses to overwrite an existing database.

```sh
python3 scripts/restore_db.py
python3 -I scripts/check.py
uv sync --frozen --extra research
uv run claims --help
uv run pytest
uv run ruff format --check
uv run ruff check
uv run mypy
```

The [claims tools](src/brocard_tools/) manage the registry.
The [rebuild guide](docs/computations/README.md) explains how to regenerate
reports and a compact research pack. [assets.json](assets.json) lists
external inputs and checksums.

</details>

<details>
<summary><strong>Regenerate files and check the default Lean library</strong></summary>

These commands regenerate files and run the default audit with Lake,
[Lean](lean/lean-toolchain) and [Mathlib](lean/lakefile.toml) 4.36.0.
**`lean-verify` updates `claims.sqlite3` and rewrites `claims.sql`.**

```sh
uv run claims digests
uv run claims index
uv run claims lean-files
uv run claims lean-verify
```

For other tasks, see the [scripts](scripts/), [tests](tests/) and
[paper conversion tool](scripts/latex_to_md.py).

</details>
