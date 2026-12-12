# Verification record for PRO-11, PRO-12 and PRO-13

[Research report](2026-12-12-complementary.md) · [Claim index](../../INDEX.md)

OpenAI Codex (GPT-6, commit attribution `gpt-6.3-astra` supplied by the
owner) produced these results with parallel AI researchers and separate
AI referees. No human review is recorded. The local base was
`d517a72ca06b4c6d4c8a125b5493a8b3b966ace7` on 12 December 2026.
The research branch is `research/brocard-complementary-1212`. Its
starting point includes the earlier [overnight report](2026-12-12-overnight.md).
These investigations complement the ten assigned prompts. They assume
no results from those tasks. The open-ended tenth prompt could of course
reach related conclusions.

## P2.3. Replaying a separate interval above the reported search

Use the repository root and Python 3.14. For each block we test primes
**above its right endpoint** in increasing order. The first prime means
the first in that list, which can differ from the least witness above
an individual index. [The script](../../scripts/distances/wilson_frontier.py)
chooses the list by sieving. For the second calculation every used
modulus must also have a Lucas witness of full order with the complete
factorization of $p-1$. The computations deliberately share the
candidate list to make the two ordinal streams comparable. Omission of
a candidate could delay a rejection but cannot create a false witness.

1. For $d=p-1-n$, Wilson gives $n!\equiv(-1)^{d+1}/d!\pmod p$.
   Compute $d!$ by walking backwards in $n$. Euler's criterion tests
   $d!(d!+(-1)^{d+1})$, differing from $n!+1$ by a nonzero square.
2. Start at the low index $a$ and invert the direct product
   $(a+1)\cdots(p-1)$ to get $a!$ modulo $p$ with a minus sign.
   Walk forwards by multiplying by the next integer and use a binary
   Jacobi symbol on the untreated factorial plus one.
3. Accept the block only when every byte of the two arrays agrees, all
   bytes are nonzero and the lengths and ordinal ranges are correct.
   The [saved JSON](../data/wilson-frontier-1212.json) gives the indices,
   offsets, counts, an example in the last round and a SHA-256 per block.
   Recomputing the arrays is the verification. The checksums alone do not
   prove nonsquareness.

The run used two low-priority processes, with the following arguments.
Each process printed one JSON object per line. A single process can
also run all ten blocks. No block depends on a previous checkpoint.

```bash
python3 -I scripts/distances/wilson_frontier.py --blocks 1 3 5 7 9
python3 -I scripts/distances/wilson_frontier.py --blocks 2 4 6 8 10
```

We sorted the ten records by their first index and checked every join.
The combined length is $10^8$. Exactly 49,998,440 entries used the
first prime. The maximum ordinal was 31. The 259 prime entries across
the ten lists count a prime once per block in which it was used.
For example, the last round of block four reaches
$n=1{,}000{,}000{,}033{,}881{,}388$. To compare a replay with the
archive, save the two output streams as `odd.jsonl` and `even.jsonl`
outside the project, in the same directory as each other, and run
the following with those two paths as arguments.

```python
import json
import sys
from pathlib import Path

rows = [
    json.loads(line)
    for path in sys.argv[1:]
    for line in Path(path).read_text().splitlines()
]
rows.sort(key=lambda row: row["first"])
assert rows == json.loads(Path("docs/data/wilson-frontier-1212.json").read_text())
assert len(rows) == 10
for b, row in enumerate(rows):
    assert row["first"] == 10**15 + b * 10**7 + 1
    assert row["last"] == 10**15 + (b + 1) * 10**7
    assert row["tested"] == sum(row["counts"]) == 10**7
    assert len(row["prime_offsets"]) == len(row["counts"])
assert sum(row["counts"][0] for row in rows) == 49_998_440
assert max(len(row["counts"]) for row in rows) == 31
```

The [tests](../../tests/test_wilson_frontier.py) include genuine squares,
small nonsolutions and deliberate failures. Neither the old implementation
examined in [P2.2](../../ai/P2.2.md) nor a probability estimate is an
input. P2.3 gives no certification of indices at or below $10^{15}$.

## Other exact computations and controls

```bash
python3 -I scripts/distances/pair_arithmetic.py
python3 -I scripts/distances/adjacent_determinants.py
python3 -I scripts/distances/gap_three_norms.py --large
uv run --no-sync python scripts/variants/dyadic_laurent_check.py
python3 -I scripts/analytic/wilson_clumps.py
```

- [Determinant inequalities, C5.83](../../scripts/distances/adjacent_determinants.py).
  The program prints “17 primes, 9 determinant rows, 12 regulator cases OK”.
  The 97 symbolic cases include overlap between allowed sign patterns.
  The first pass bounds logs by the odd-power series for twice the inverse
  hyperbolic tangent and roots by scaled integer square roots. The second
  uses the positive series for $-\log(1-t)$ and rational bisection. The
  quadratic minimum in (8) is obtained directly and by minimizing in the
  proportion of error rows. The prime sum is checked directly and by
  parts. The right side in (9) is checked at $w=1/2,1$ both by intervals
  and by clearing fourth roots. The regulator bounds also use the uncollected
  Möbius divisor sum. The two methods check the endpoint estimates for
  (12) and (16) and the strict leading-coefficient inequality used to
  prove (14) in the multiplier proof. Analytic monotonicity,
  the limit argument and the product formula are in the manuscripts.
  The narrowest separation in (9) exceeds $0.02035$, in row 8. Raising
  the printed left bound in row 9 to $0.7431$ or reducing the printed
  right bound in row 8 to $0.8039$ deliberately fails the tests.
- [Pair arithmetic](../../scripts/distances/pair_arithmetic.py) uses
  two rational series for logarithms with tail enclosures. They agree
  on the bins of four finite character truncations at moduli 16 and 9.
  Trial division and Wilson's primality test check the small prime list.
  The script checks the required primes for the 98 even lengths 6–200,
  thirteen primorial comparisons and the stated numerical margins in
  the script. It also checks the cells by gcds and prime-power assignments
  on all 2,541 odd pairs $5\le x\le101$, $x<y\le2001$ with
  $(x^2-1)\mid(y^2-1)$. These are algebraic controls. The inequalities
  between endpoints and the analytic estimates require the written proofs.
- [Gap-three filter, C5.76](../../scripts/distances/gap_three_norms.py).
  One method removes numbers containing a prime $3,5\bmod8$ to odd
  exponent. The other enumerates $|a^2-2b^2|$ with
  $0\le b\le\sqrt{\mathrm{high}}$, $a\ge0$. Compare every bit on
  $[\mathrm{first}+1,\mathrm{last}+3]$ and every triple, including
  overlaps. A represented number $w$ has a representative in this
  range since multiplication by $1+\sqrt2$ and a sign arranges
  $\sqrt w\le a+b\sqrt2<(1+\sqrt2)\sqrt w$. Then
  $|b|\le((1+\sqrt2)+(1+\sqrt2)^{-1})\sqrt w/(2\sqrt2)=\sqrt w$
  by monotonicity of $t+1/t$ for $t\ge1$. Absolute values of the
  coordinates preserve the norm. No converse norm theorem is needed
  to reproduce the finite comparison.

| Starts $n$ included | Terms passing | Triples passing | Also no square in $[n,n+4]$ |
| --- | ---: | ---: | ---: |
| 1 through 100,000 | 21,472 | 584 | 527 |
| $10^9+1$ through $10^9+10^5$ | 15,200 | 189 | 189 |
| $10^{15}+1$ through $10^{15}+10^6$ | 117,412 | 814 | 814 |

The two square exclusions compare adjacent integer square roots and
independently generate the five starts at every square. The small
window is a control. The GRH reduction has size hypotheses. These
columns measure its arithmetic filter, irrespective of GRH. At $n=6$,
$R=504$ passes the valuation test although $6!+1=721$ is nonsquare.

- [Dyadic checks, H3.48](../../scripts/variants/dyadic_laurent_check.py).
  The length-48 certificate reconstructed by both methods gives strictly
  positive coefficient counts $(5,17,15,17)$ at 820474. Binomial expansion
  and Horner translation agree. At 820473 the positivity test fails.
  This failure is about the certificate, with no assertion of a solution
  there. The algebra digest is
  `16e5f0b54fc3b0374c5bb4ac31d3a388f5d94ff1ee4aa140d2ee508b3d4b6579`.
  Further controls cover $k=4,8,\ldots,128$ and 232, two families of shifts,
  tail indices 1–16 and five lift bits per class for both signs at
  consecutive shifts with $8\mid k$. In particular $k=56$ gives 10 at
  the midpoint and 9 at index 32. The earlier finite prefix was not rerun.
- [Wilson runs, B3.39](../../scripts/analytic/wilson_clumps.py).
  Trial division, direct factorial residues, tables of squares and run
  grouping agree with a sieve, reflection, Euler powers and site enumeration.
  The prime range $10000\le p<20000$ gives 33,056 symbols and nine
  settings on each of 1,033 primes, hence 9,297 configurations.
  The only zero is $(p,i)=(14557,29)$ and both adjacent signs are positive.
  A dynamic program and independent binomial counting agree on the
  binary-word comparison. At $J=32,h=5$, exactly 628, 340, 63 and 2
  primes have respectively 0, 1, 2 and 3 runs of length at least five.
  They give 472 runs in total, versus 872 overlapping words. The control
  with the longest run is $(p,i)=(10709,11)$, length 14.

## Independent review and provenance

Each referee worked in a separate context without the authors'
conversation. The names below abbreviate session paths beginning
`/root/`. Hash prefixes identify the versions given to the referees
where recorded. The proof files have since had cross-references, status
labels and clarifications edited. The supplement to the quartic argument
is incorporated as §5. [Claim records](../../INDEX.md) identify sources,
dependencies, review scopes and any hypotheses. The reviewed arguments
are AI deductions. A second AI review is fallible. C5.58, C5.61,
C5.64, C5.69 and C5.95 remain assumptions. B3.46 and the wider threshold in
B3.49 are conditional on ordinary abc. C5.99–101 use Dirichlet GRH.
The exclusions in C5.96, C5.98 and C5.101–102 require the unproved
local growth estimates. The product comparison in C5.98 itself is
unconditional.

| Claims | Subject | AI referees | Reviewed version |
| --- | --- | --- | --- |
| P2.3 | [witness script](../../scripts/distances/wilson_frontier.py) | `review_frontier` | `da28ad9a` |
| R4.29–31 | [polynomial-units](2026-12-12-polynomial-units.md) | `referee_polynomial` | `f4a967a5` |
| C5.50 | [regulator-gap](2026-12-12-regulator-gap.md) | `referee_regulator` | §§1–5 |
| C5.51 | [regulator-gap](2026-12-12-regulator-gap.md) | `referee_polynomial` | `1712c104` |
| C5.52 | [cross-factors](2026-12-12-cross-factors.md) | `referee_cross`, `review_torus` | `e062dcea` |
| C5.53–54 | [cross-factors](2026-12-12-cross-factors.md) | `referee_cross` | `e062dcea` |
| C5.55 | [gaussian](2026-12-12-gaussian.md) | `referee_gaussian` | `7be9d14b` |
| C5.56 | [quarter](2026-12-12-quarter.md) | `review_mass16` | `840429ed` |
| C5.57 | [two-radicals](2026-12-12-two-radicals.md) | `referee_two_radicals` | `a198f2b4` |
| C5.59 | [two-radicals](2026-12-12-two-radicals.md) | `referee_two_radicals` | `a198f2b4` |
| C5.60 | [bounded-fields](2026-12-12-bounded-fields.md) | `review_torus` | `171a9eef` |
| C5.62 | [bounded-fields](2026-12-12-bounded-fields.md) | `review_torus`, `review_torus_analytic` | `171a9eef` |
| C5.63 | [cubic-exception](2026-12-12-cubic-exception.md) | `review_quartic` | `405aba1f` |
| C5.65 | [cubic-exception](2026-12-12-cubic-exception.md) | `review_quartic` | `405aba1f` |
| C5.66 | [odd-exponents](2026-12-12-odd-exponents.md) | `review_odd_exponents`, `review_threeexp` | `b3ad2a9b` |
| C5.67 | [full-exponent](2026-12-12-full-exponent.md) | `review_full_exponents` | `2c1654ee and ddff778b` |
| C5.68 | [three-exponents](2026-12-12-three-exponents.md) | `review_threeexp` | `dbb3de77` |
| C5.70 | [three-exponents](2026-12-12-three-exponents.md) | `review_threeexp` | `dbb3de77` |
| C5.71–73 | [dirichlet-gap](2026-12-12-dirichlet-gap.md) | `review_dirichlet_pair` | `f947a2bc` |
| C5.74 | [traces](2026-12-12-traces.md) | `review_traces` | `04fc2048` |
| C5.75 | [fifth-power](2026-12-12-fifth-power.md) | `review_full_exponents` | `6d6ba654` |
| C5.77–78 | [adjacent-quotients](2026-12-12-adjacent-quotients.md) | `review_adjacent` | `23d4fa1c` |
| C5.79–81 | [cubic-exception](2026-12-12-cubic-exception.md) | `review_quartic_zeros` | `3ed3de6f (supplement to d427c658)` |
| H3.36–37 | [dyadic](2026-12-12-dyadic.md) | `referee_dyadic` | `755e3449` |
| H3.44–48 | [dyadic](2026-12-12-dyadic.md) | `referee_dyadic` | `755e3449` |
| H3.49–50 | [integer-valued](2026-12-12-integer-valued.md) | `review_integer_lattice`, `review_integer_algorithm` | `1967548e` |
| H3.51 | [short-bands](2026-12-12-short-bands.md) | `review_short_bands` | `59457d03` |
| H3.52–53 | [linear-count](2026-12-12-linear-count.md) | `review_linear_count` | `66851ee2` |
| H3.54–56 | [sublinear](2026-12-12-sublinear.md) | `review_sublinear` | `ce84832a` |
| B3.35 | [wilson-law](2026-12-12-wilson-law.md) | `referee_wilson_analytic` | `3c5d61d` |
| B3.36–38 | [wilson-law](2026-12-12-wilson-law.md) | `referee_wilson_analytic`, `referee_wilson_rank` | `3c5d61d` |
| C5.82 | [adjacent-determinants](2026-12-12-adjacent-determinants.md) | `review_det`, `review_det_alt` | `b2e5436e` |
| C5.84–86 | [adjacent-determinants](2026-12-12-adjacent-determinants.md) | `review_det`, `review_det_alt` | `b2e5436e` |
| C5.87–89 | [multiplier-determinants](2026-12-12-multiplier-determinants.md) | `review_multipliers`, `review_multiplier_checks` | `de69b0dc → 71b5b932` |
| C5.90 | [multiplier-determinants](2026-12-12-multiplier-determinants.md) | `review_multiplier_checks` | `71b5b932` |
| C5.91 | [zero-counts](2026-12-12-zero-counts.md) | `review_jensen` | `ce37537a` |
| C5.92–93 | [zero-counts](2026-12-12-zero-counts.md) | `review_jensen` | `ce37537a + 6c06f883` |
| C5.94 | [zero-counts](2026-12-12-zero-counts.md) | `review_jensen` | `ce37537a` |
| C5.96 | [zero-counts](2026-12-12-zero-counts.md) | `review_jensen` | `ce37537a + 6c06f883` |
| C5.97–98 | [zeta-products](2026-12-12-zeta-products.md) | `review_products` | `194e2de9` |
| H3.57 | [winding](2026-12-12-winding.md) | `review_winding` | `e6088984` |
| B3.40–42 | [wilson-moments](2026-12-12-wilson-moments.md) | `review_runs2` | `89e44aa0` |
| B3.43–47 | [wilson-independence](2026-12-12-wilson-independence.md) | `review_window2` | `bb2d96b2` |
| C5.99–102 | [prime-bias](2026-12-12-prime-bias.md) | `review_cubic_push` | `38ed7e75` |
| B3.48–49 | [wilson-spacing](2026-12-12-wilson-spacing.md) | `review_wilson_push` | `0f7672a3` |
| B3.50 | [wilson-spacing](2026-12-12-wilson-spacing.md) | `review_wilson_push` | `185f17a7` |
| B3.51 | [wilson-spacing](2026-12-12-wilson-spacing.md) | `review_wilson_push` | `f1737904` |
| B3.52–54 | [wilson-jumps](2026-12-12-wilson-jumps.md) | `review_sparse_1212` | `3caeae60` |
| C5.103–105 | [auxiliary-heights](2026-12-12-auxiliary-heights.md) | `review_auxiliary_heights`, `review_area_second` | `d7db24f9` |
| C5.106–107 | [auxiliary-heights](2026-12-12-auxiliary-heights.md) | `review_auxiliary_heights`, `review_area_second` | `9402a0f1` |
| C5.108–109 | [auxiliary-heights](2026-12-12-auxiliary-heights.md) | `review_auxiliary_heights`, `review_area_second` | `ce859210` |

The independent referee `review_multiplier_checks` also reviewed the
C5.83 program and its tests (`1cda1619` and `e4bf138d`). The two
adjacent-pair reviewers checked the original published prefix on p. 41
and the analytic proof through §6. The bibliography was added afterward.
The independent referee `review_frontier` also checked the norm filter.
The integration reviewer `review_integration` independently matched the
archive to the two logs, regenerated the prime lists and checked the ten
last-round examples. This was an additional spot check. The same reviewer
identified an error outside the scheduled range of the dyadic checker.
A truncated tail can stop before its predicted first equality. The
checker now accepts that case only if no earlier equality occurs. A
regression at $k=8$ checks both sides of the cutoff $q=4$. The 33
scheduled lengths give the same results. Computed status rests on
exact agreement of the two indicated methods.
A final round of independent AI review covered the two determinant
arguments and the published prefix (`final_adversary_1212`), the
product and prime-bias arguments (`final_analytic_1212`) and the
implementation and corrected dyadic tails (`final_impl_1212`).
These reviews identified wording changes about the asymptotic test,
convergence of prime measures and the strict tail criterion. No human
or complete formal review of these arguments is recorded.

R4.29 is formalized. Its human translation is in
[the polynomial unit branch](../../branches/R-polynomial-unit-criterion.md).
The pinned Lean version is 4.24.0 with mathlib revision
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The build and axiom
audit passed for **385** registered declarations. The coloring lemma
`Brocard.FactorialPell.coloring_constant` uses only the standard axioms.
This formalizes a step of R4.30. For C5.82 the theorem
`Brocard.Distances.determinant_term_valuation` proves the lower bound
(7) for a determinant term with the [specified polynomial and valuation
hypotheses](../../branches/C-adjacent-determinants.md). Neither the
construction and expansion of the determinants nor the adjacent-pair
classification, polynomial unit classification or zero estimates have
been formalized here.

## Local validation

Use the existing pinned environment and dependencies. Restore the
working database from the committed SQL on a fresh checkout. No network
access or installation is required when the caches are available.

```bash
python3 -I scripts/restore_db.py
python3 -I scripts/check.py
python3 -I scripts/fable/build_pack.py --check
uv run --no-sync ruff format --check
uv run --no-sync ruff check
uv run --no-sync mypy
uv run --no-sync pytest -q
uv run --no-sync pytest -q -m integration tests/test_multistep_even_products.py
uv run --no-sync pytest -q tests/test_{wilson_frontier,dyadic_laurent_check,gap_three_norms,wilson_clumps,pair_arithmetic,adjacent_determinants}.py --cov=scripts --cov-report=term-missing:skip-covered
LEAN_NUM_THREADS=1 uv run --no-sync claims lean-verify
```

The project checker reported zero errors and zero warnings. The first
test run caught a stale generated research register. Rebuilding the
register from the database fixed the mismatch. Formatting, lint and strict
mypy passed, with 402 source files checked by mypy. All 793 default tests
passed. The one integration test excluded by the default command passed
separately. The 90 tests aimed at the six scripts covered 99% of the
statements in each. The sole unexecuted line per script under coverage
was its direct entry point, exercised in the separate command-line runs.
Deliberate faults include nonbinary mask flags, a false square boundary,
incorrect character-sum bins, changed run symbols and missing witnesses.

The first audit ran under the workspace RAM pool with 12 GiB reserved
and three Lean threads. The incremental audit including C5.82 used
6 GiB and one Lean thread. Both ran at low process priority. The two large interval
processes each used a 1 GiB reservation. The worktree used its own
source directory for Python imports. The registry check tests project
consistency and the Lean audit checks the registered declarations.
Neither checks the truth of an informal proof.
