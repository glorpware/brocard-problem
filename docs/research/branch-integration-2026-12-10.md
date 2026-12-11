# December 10 research branch integration

The baseline is `560e24a`. All 28 remote tips were inspected. The 16 branches with work outside that history contributed 384 claim records, plus revisions to earlier claims. The discussion survey added A12. The combined index has 1,197 claims.

## Branch disposition

| Remote branch | Reviewed tip | Integration |
| --- | --- | --- |
| `main` | `560e24a` | Already in the baseline by ancestry. |
| `paper-digests` | `ec78b7b` | Already in the baseline by ancestry. |
| `research/A6-pell-index-restriction` | `6096bee` | Already in the baseline by ancestry. |
| `research/A8-cubic-factor-capacity` | `a69d115` | Already in the baseline by ancestry. |
| `research/A9-square-cofactor-packing` | `9d85f27` | 25 new claims (A9) plus supporting source and evidence. |
| `research/B8-weighted-kernel-support` | `25026c7` | Already in the baseline by ancestry. |
| `research/C5-short-interval-counts` | `1a332cd` | Already in the baseline by ancestry. |
| `research/D3-pade-local-nonvanishing` | `4ea93dd` | 22 new claims (D3) plus supporting source and evidence. |
| `research/E1-explicit-abc-classification` | `073d6d4` | Already in the baseline by ancestry. |
| `research/E6-factorial-elliptic-denominators` | `c290297` | 12 new claims (E6) plus supporting source and evidence. |
| `research/H3-multistep-even-products` | `4923dcf` | 22 new claims (H3) plus supporting source and evidence. |
| `research/I3-correlated-wilson-windows` | `0beec2f` | Already in the baseline by ancestry. |
| `research/I4-random-coprime-split-law` | `9237eee` | 4 new claims (I4) plus supporting source and evidence. |
| `research/J7-generalized-integer-shifts` | `23209bf` | Already in the baseline by ancestry. |
| `research/N4-factorial-gcd-spectrum` | `e82a157` | 37 new claims (N4) plus supporting source and evidence. |
| `research/P4-certified-factorial-sieve` | `cbd5af9` | Already in the baseline by ancestry. |
| `research/R1-polynomial-local-blindness` | `b443939` | 22 new claims (R1) plus supporting source and evidence. |
| `research/R3-factorial-root-transport` | `f51d374` | 15 new claims (R3) plus supporting source and evidence. |
| `research/T-cross-field-connections` | `7161d82` | Already in the baseline by ancestry. |
| `research/abc-radical-gap-profile` | `ce33805` | 27 new claims (J8) plus supporting source and evidence. |
| `research/branch-review-2026-12-10` | `560e24a` | Already in the baseline by ancestry. |
| `research/diophantine-factorial-combinatorics` | `9bd6dae` | 55 new claims (V, V1, V2, V3, V4) plus supporting source and evidence. |
| `research/local-square-capacity` | `9991973` | 11 new claims (B1, B3, H5, R4) plus supporting source and evidence. |
| `research/prime-support-frameworks-2026-12-10` | `f136330` | 46 new claims (U, U1, U2, U3) plus supporting source and evidence. |
| `research/shifted-factorial-prime-independence` | `7297497` | 16 new claims. The original V–V5 groups use W–W5 here to preserve both independent lines of research. |
| `research/smooth-neighbour-height-bound` | `2c13313` | 14 new claims (T4) plus supporting source and evidence. Literature keys L174–L176 on this branch use L177–L179 here. |
| `research/structural-obstruction-2026-12-10` | `7d3ef1b` | 20 new claims (A10) plus supporting source and evidence. |
| `research/unclaimed-direction-2026-12-10` | `ecdaaf2` | 36 new claims (A10) plus supporting source and evidence. |

## Verification

Lean 4.24.0 and the pinned Mathlib built all 7,678 jobs. All 326 registered declarations passed their axiom checks. The whole-project audit covered 2,410 declarations in 327 modules, including 744 private declarations. It found zero direct project axioms and only `propext`, `Quot.sound` and `Classical.choice` as transitive axioms. The build required two repairs to draft auxiliary proofs, in A9.31 and N4.13. Compiling a scalar lemma leaves the broader research claim at its recorded evidence status.

Independent reviews compared added files, claim rows, dependencies, sources, reviews, computation records and Lean imports with the branch snapshots. The H3 certificate reductions received a fresh proof review. H3.39 requires a positive denominator on its tail. H3.38 now has independent finite-difference checks for all 128 multiples of eight through 1,024. The I4.4 statement now makes common prime signs explicit for both modes of convergence. See the [discussion evidence and attachment comparisons](discussion-evidence-2026-12-10.md).

The original branch reports give the state of their individual runs. The combined index and this verification record describe the integrated tree.

## Computational coverage

A reviewer compared all 79 new or revised computed statements with the SQL snapshots at the 16 branch tips. Fresh numerical replays or independent certificate checks covered 58 claims. Among these, both H3 higher-order implementations reproduced all 98 hashes for 49 inputs. Each covered 15,553,034,329 prefix positions. The two tail algorithms covered 188,450,460 and 20,288,959 candidate positions respectively. The sole solution was the length-six control. A10.93–94 reproduced the retained full Pollack scan. U3.9 had all 999,994 exclusions independently verified.

| Scope of fresh checks | Claims |
| --- | --- |
| Numerical replays or independent certificates | A9.8/.24/.27/.29/.36, A10.42/.54/.57/.63/.66/.77/.79/.81/.83/.93/.94, B3.19, D3.6/.16/.24, E6.5/.10, H3.38/.41/.42/.43, I4.5/.8, J8.7/.14/.18/.26, N4.1/.17/.21/.23, R1.17/.22/.27/.28/.33/.34, R3.38, R4.9, U1.8/.14/.17, U2.8/.10/.13, U3.4/.9, V1.15, V2.4/.15, V3.6, V4.3, W3.2 |
| Partial replay or retained certificate checks | A9.18, H3.24/.25/.27/.33/.34/.35, N4.29, R3.17/.31, T4.3 |
| Full range supported by the branch's recorded computation | N4.34/.40, R3.33, T4.7, U1.15, U2.9, V1.6, V4.6/.12/.16 |

For H3.33–35 the archived target domains total 12,780,344,996,786 positions per engine. The integration review checked their recorded coverage. For A9.18 it replayed indices through 35 and checked all 16 archived solutions. For N4.29 it matched rows through 1,150 and confirmed all 1,197 rows through 1,200 were present. The R3 boundary discovery was replayed at 135–138. The T4.3 review checked the source and output manifest, determinant and extremal vector.

## Software checks at integration commit `8e143ce`

From that staged tree, a fresh working database restored successfully, the project checker reported zero findings and Python 3.14.6 passed all 459 default tests with one integration test deselected. The full Lean verification was run separately. The workspace checker reported two unrelated inbox-age warnings and zero errors.

At integration, Ruff reported 1,070 diagnostics in 68 imported files, and strict mypy reported 507 diagnostics in 34 files. Those files matched source blobs present before integration. The axiom parser and its merged regression tests passed their targeted Ruff checks. The [project README](../../README.md) gives the checks to run against the current tree.
