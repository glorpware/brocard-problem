# December 10 review of five research branches

The five published tips below add 99 claims to the 1,197 on [the preceding main](https://github.com/glorpware/brocard-problem/commit/fbbc55d9492c906d889f8704c818c675826cd9e4). The combined registry contains 1,296. The mathematical arguments and computations received AI review and machine checks as described below. The Brocard–Ramanujan conjecture remains open.

| Published research branch | Exact tip | Added claims |
| --- | --- | --- |
| `research/a6-pell-class-number-plateaus` | [5a04bd0](https://github.com/glorpware/brocard-problem/commit/5a04bd0953db4832d3f5925cd8134afc569e1008) | A6.40–63 |
| `research/a8-cubic-forced-residue-gap` | [4fb7e25](https://github.com/glorpware/brocard-problem/commit/4fb7e25cdd9d55af7951feee3b4705046c55c44f) | A8.63–86 |
| `research/n4-factor-assignment-obstruction` | [8f54081](https://github.com/glorpware/brocard-problem/commit/8f54081f920a2e90cac254f252a7b8f1c2392a1d) | N4.45–66 |
| `research/r3-binary-interval-certificates` | [9e36cd9](https://github.com/glorpware/brocard-problem/commit/9e36cd9bcf5ad27f9f5e567d2a851128c8c8944c) | R3.40–59 |
| `research/brocard-structure-and-representations` | [2378fe4](https://github.com/glorpware/brocard-problem/commit/2378fe482ea81649c42520db9f77841cc53a0afd) | R4.10–18 |

## Source fingerprints

These are SHA-256 hashes of the complete original export bytes. The last column identifies the latest research commit reported in each export. The structure branch had no accompanying export.

| Markdown export | Bytes | SHA-256 | Last reported commit |
| --- | ---: | --- | --- |
| `ChatGPT-Analyze Cubic Brocard Cases 4-20261210-2117.md` | 80,204 | `0e41039d5070b7e88fad52de136e99ab152211aa7ad8ef90df4c0e3cf02bb156` | `4fb7e25` |
| `ChatGPT-Investigate Binary Lattice Certificates 4-20261210-2118.md` | 77,407 | `6142f43036a057a1cb5b50588ac38166daeab1cbc494efa388f7c1380125f7b9` | `9e36cd9` |
| `ChatGPT-Investigate N4 Factor Assignments 3-20261210-2121.md` | 59,699 | `0989a828fa11ca8c9b4ea1be451a0acdfd80f720026d7b63c2fb18a0e1b70786` | `e661c5d` |
| `ChatGPT-Pell Class Number Plateaus 4-20261210-2119.md` | 92,159 | `42c99ad63520599cae14c5d2a59041b592ce945371bf3837c09d97f19335bc7d` | `5a04bd0` |

## Findings by source

**Pell class numbers.** The export and all four branch rounds agree on the finite results. A fresh replay of the 52 indices from 4 through 55 reproduced 92 triadic comparisons, 14 dyadic rows and two quintic rows. The triadic test flags 40 indices. The combined computation flags 49 and leaves 4, 5 and 7. The joint formula now handles a zero valuation with the trivial rank equal to one. A6.48 states the existence of an exponent, A6.58 specifies the allowed cylinder moduli, and A6.57 cites the general dyadic formula. A6.59–61 and A6.63 retain heuristic status. The strengthened replay rejects altered divisors and incomplete precision chains before applying any exclusion. [Pell results and sources](../../branches/A-pell-padic-plateaus.md)

**Cubic factors.** Two independent AI referees checked A8.76, which excludes $n!/4=u^3(u^3\pm1)$ for integers $u\ge2$ and $\log n\ge5500$. The previous reviewed cutoff was 13,500. A8.77 verifies lower bounds on the analytic margin. The seven computational records replayed. The trace-equation screen through $10^8$ tested 206 residual and boundary cases, and offset 3 retains its separate rank-one case. Two implementations agreed on 30,000 factorial indices from $10^{15}+10001$ through $10^{15}+40000$. The largest witness offsets were 842 for cubic factors and 929 for ordinary squares. The 17 prime certificates prove primality of the values $3\cdot2^m+1$ at the selected exponents. The rejection in the family $n=3\cdot4^h$ uses primality of $n+1$. The individual prime-witness bound A8.85 and the density bound A8.86 both assume Dedekind GRH. [Cubic cutoff and computational evidence](../../branches/A8-cubic-gap-deepening.md) · [Rank and trace conditions](../../branches/A8-cubic-rank-and-trace.md)

**Binary lattice certificates.** The export includes a preliminary vector of squared norm 15 absent from the saved example. Regenerating the basis on 50–64 at scale $2^{15}$ gives $(0,0,-1,0,-1,3,-2)$. Two box verifiers accept with maximum support $32144<32768$. R3.41 now records that check alongside the archived norm-11 example at its own scale. A fresh referee checked the proof of R3.40. The 1,287-bit R3.55 multiplier certifies all 10,142 indices from 100,001 through 110,142. Its first failing endpoint is 110,143. U3.9 already supplies independent prime witnesses throughout 4–1,000,000, including that endpoint. The R3.59 replay now requires all 11 distinct archived stalls. [Binary evidence and replay commands](R3-final-closeout.md) · [Project bounds](../reducing-the-upper-bound.md)

**N4 factor assignments.** The export ends during the third discussion. The published tip supplies the completed N4.58–66 arguments and data. Two signed-core constructions agree on all 7,997 indices from 4 through 8,000 and on 9,022 signed cores. The quartic fallback uses 51 parent records across 43 indices. The canonical-negative count of 1,003 includes 1,002 even-exponent cases with odd part 7 modulo 8, plus $n=7$, where $315\equiv3\pmod4$. All five N4 programs replayed. The earlier N4.56 census examines canonical assignments, and the density and uniform-depth proposals retain heuristic status. [N4 arguments and census](../../branches/N4-dyadic-root-and-core-syndromes.md)

**Pell block structure.** Both R4 programs reproduced the published branch. Bounded witnesses exclude 8, 12 and 22 in the scan through 50, and two algorithms agree on every certifying nonempty proper subset for $4\le n\le18$ under the tested block-product bound $T^4\le(n!/4)^3$. [Bounded witnesses](../../branches/R-pell-block-signs.md) · [Partial families](../../branches/R-pell-block-families.md)

## Combined verification

Lean 4.24.0 built the project. Its axiom audit checked 336 registered declarations and all 2,475 declarations of theorem or axiom kind across the 337 imported project modules. The latter audit found zero direct project axioms and only the three permitted transitive axioms. Five standalone files passed a separate audit of 18 auxiliary theorems. Seven claims gained formalized status at the scope of their actual declarations — A8.70, N4.49, N4.57, N4.66, R3.43, R3.50 and R3.58. Ten cubic arguments gained derived status after written proof review, including A8.76. [Generated claim index](../../INDEX.md) · [Registered Lean audit](../../lean/Audit.lean)

The Python suite passed all 484 tests, including the compiled integration test. Regression cases cover altered Pell data, repeated binary stalls and missing cubic witnesses. The project checker also verifies the database, digests and generated index. Across the project's Python sources, tests and scripts, Ruff reports 1,218 diagnostics and strict mypy reports 954. The same checks on the combined published code before integration corrections reported 1,231 and 999, respectively.
