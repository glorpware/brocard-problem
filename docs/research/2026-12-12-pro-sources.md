# PRO-01 to PRO-10 source record and replay

The ten links below point to **edited AI manuscripts**. For the project's
assessment, see the [guide to the ten reports](2026-12-12-pro-integration.md)
and the [claim index](../../INDEX.md). The papers preserve the reasoning, unsuccessful
approaches and historical self-assessments of their authors. A statement
in a paper does not acquire project status by import.

## What reached the repository

On 12 December 2026 the input consisted of two distinct manuscripts and one
private conversation export for each of ten assignments. The review matched
these by content, including code, quotations and commit identifiers. Three
later versions had the filename suffix `(1)` and seven did not. All 30 inputs
were preserved byte for byte in the owner's project data outside Git.
The [replay ledger](../data/pro-replays-1212.json) identifies the twenty
manuscripts by SHA-256. It contains no conversations. Earlier assignment
instructions, permissions and delivery accounts are historical records.

The common parent of all ten checkpoints was
`d3214ab3cca2a42008a472f947825ba8df06fa7b`.
The local integration starts from PRO-13 at
`d775bc2c6bf7b25c11a79ee5bffb134274b8957e` and keeps all eight reviewed
heads and both other checkpoints as parents. Each incoming commit touches
only the corresponding manuscript. Every head has just the listed checkpoint
as its parent. The clickable numbers in the first column open the integrated
copies.

| PRO | PR | First commit | Reviewed head or source of continuation |
| --- | --- | --- | --- |
| [01](2026-12-12-pro-01-quadratic-rank.md) | [#4](https://github.com/glorpware/brocard-problem/commit/553b5ece14e23777eb871a7c791df1fd4b11b567) | `c920ac2a4adaa2e0854399c5f870fb011031a2d3` | `553b5ece14e23777eb871a7c791df1fd4b11b567` |
| [02](2026-12-12-pro-02-fundamental-unit.md) | [#3](https://github.com/glorpware/brocard-problem/commit/2f09db31d93503e42b484c2c4c549a220fb8d81a) | `d80856c3cbcabb5e5349da7d6dcb762d11b80c36` | `2f09db31d93503e42b484c2c4c549a220fb8d81a` |
| [03](2026-12-12-pro-03-binomial-pell.md) | [#5](https://github.com/glorpware/brocard-problem/commit/86563c9bc61abb24707e19b854f8bba318ad4ba6) | `9b333ca651cf9ac48946a8fe5a225866dbf78c5b` | `86563c9bc61abb24707e19b854f8bba318ad4ba6` |
| [04](2026-12-12-pro-04-square-neighbor.md) | No ref | `66e36521e1b9f16184280401acfd890302ecbadc` | Later download |
| [05](2026-12-12-pro-05-higher-reciprocity.md) | No ref | `6fe2be9a55c992b3fb06704e2a883926af0bff42` | Later download |
| [06](2026-12-12-pro-06-automorphic.md) | [#9](https://github.com/glorpware/brocard-problem/commit/f4c8ae28f55edc1e357f8ceb7036b62422e40005) | `4a5562012cb9a91191138669778845400ebdb03f` | `f4c8ae28f55edc1e357f8ceb7036b62422e40005` |
| [07](2026-12-12-pro-07-factoradic.md) | [#8](https://github.com/glorpware/brocard-problem/commit/0a582f3d0dab4173364fe01b678fceea7d5f3540) | `846dce9d8edce32d402c341f532dee280da4f4c3` | `0a582f3d0dab4173364fe01b678fceea7d5f3540` |
| [08](2026-12-12-pro-08-integral-points.md) | [#2](https://github.com/glorpware/brocard-problem/commit/14456a609827b90588f3b6c201368c79dcaf9ce1) | `afe088adf87f925916312bcaa7ce32bf051427cf` | `14456a609827b90588f3b6c201368c79dcaf9ce1` |
| [09](2026-12-12-pro-09-exact-structures.md) | [#7](https://github.com/glorpware/brocard-problem/commit/fe6ed2633bc1d615d390c3946448c468749f6d7f) | `80a6d311a44c5b9c6caa2f84bcb77d2d5d571424` | `fe6ed2633bc1d615d390c3946448c468749f6d7f` |
| [10](2026-12-12-pro-10-independent.md) | [#6](https://github.com/glorpware/brocard-problem/commit/20060103507436b14841997f5016ba41585faf02) | `2920319fadafd59503cd7160a842c97bd5bc4a33` | `20060103507436b14841997f5016ba41585faf02` |

All eight pull requests were open at intake and still open with unchanged
heads at the final comparison on 12 December. Their summaries, limitations
and checks were compared with the files. The two inspections returned
no discussion or inline comments on them. The older PR #1 was already merged
and outside this series. The branch names follow `research/pro-NN-topic`,
with the same number and topic as the filename. The eight final blobs are
byte-identical to the corresponding later downloads. The ten early downloads
differ from the checkpoints in delivery details, plus minor typography
in PRO-10. PRO-04 and PRO-05 left readable checkpoint objects without a
branch or pull request. The final downloaded versions include substantial
work absent from those objects. The local merge takes both continuations
from the downloads and preserves the earlier Git objects.

## Changes that matter to a reader

These comparisons include the exports. The table gives precedence to the
later mathematical arguments only where they survived review. Earlier
guesses and proposed jobs in a conversation do not count as experiments.

| PRO | What the continuation changed | Review decision or correction in this copy |
| --- | --- | --- |
| 01 | L1–6 studied the odd kernel. L7–10 add a condition at 2, the size argument, lifting and continued fractions. | The survivor at 736 concerns the odd tests alone. At 727 both screens still pass. §9.6 now distinguishes rejecting lists from full eligible lists. Both lists were compared again below. |
| 02 | L10–19 add short periods, prescribed signs, many offsets and digit frequencies. The large primitive-unit example at 6 belongs to the modified family. | Appendix A originally ended its search at the predicted return even if no return occurred. A false first return of 1 for the second coefficient of powers of $3+2\sqrt2$ modulo 4 now fails. Also corrected the endpoint in L11 and the small cases in L14 and L19. |
| 03 | L9–11 move the simulation into the original field, refine exponent tests and extend the hierarchy. The later appendices treat the previously capped cases. | The class 233 modulo 486 controls only one precision. The exponent 1205 has an unwanted factor 5. The corrected example uses 4121 modulo 17010. Appendix A now extracts all eight programs. |
| 04 | L10–14 parameterize an omitted factor and find two quartic obstructions at different offsets. | Keep the three consecutive factors separate. The first-precision test on forced factors alone has a different scope from the test on every selected factor. L13 now names the field of the nonsquare explicitly. The finite tail ends at 10000. |
| 05 | L13–17 settle the proposed class-group test at 40. | The class **is** divisible by four in the narrow group. An obstruction occurs at eight. The earlier prospective rejection at four must be dropped. The placement comparison ends at 50. |
| 06 | L7–10 cover abelian and coupled fields, twists and the level-210 obstruction. | §§2.3–4 clarify the finite scope and remove an unnecessary inertia assertion. In §12.2 the old test compared an expression with itself. Summing the local terms now detects a wrong return of 1156 in place of 1155 beyond the initial scan. |
| 07 | L9–15 bound the global-sign prefix, classify some false runs and test binary intervals. | The step at four is exceptional. Whole prime powers carry the signs. The second least-root algorithm can discard large lifts because it needs only the minimum. Interval certificates and exact minima have different ranges. |
| 08 | L7–10 compute intrinsic conductors, classify abstract twists, and specify a missing height estimate. | The abstract classification supersedes a preliminary bound on multiplicity. Restrict the map in §3.3 to its domain. In §9.1 distinguish plane degree $r$ from covering degree $r^2$. |
| 09 | L11–18 settle the full factorial moment question and add ring, derivative and field tests. | The smaller integral Gram problem remains a separate condition. Three derivative examples above 200 break the early pattern. L9 takes $m>0$. L13 uses a commutative ring and its quotient still records the group order. |
| 10 | L10–15 replace an initial character-sum construction with simultaneous affine tests and examine packing and Catalan coefficients. | In §4.8.4 a bound at a common endpoint cannot be interchanged with separate maxima. Use the [corrected distribution argument](2026-12-12-affine-prime-tests.md#audit-of-the-original-distribution-step) and its explicit hypotheses. The suggested larger count remains a question. Appendix G is an uncompiled Lean draft. |

## How to reproduce the experimental checks

An isolated source check needs only the standard library. The replay used
CPython 3.14.6, SymPy 1.14.0 for the programs importing it, and GNU C++
13.3.0. All the Python and C++ programs in earlier drafts were retained
in the continuations. Original source hashes in the articles refer to
the delivered bytes. The local edition formats Markdown Python blocks,
changes the two checks just described in 02 and 06, fixes an extraction
example in 03 and makes the stated prose and whitespace repairs. Of
70 Python programs, 68 have the same parsed syntax tree as supplied.
Both C++ sources are byte-identical. No Lean fragment is part of the replay.

`python3 -I scripts/review/pro_sources.py` verifies 72 source blocks by
SHA-256 without running them. The ledger records the 71 Python invocations
and their output hashes. The extractor writes only to a new directory.
The following commands run the inspected programs sequentially from the
repository root. Allow space for both raw streams. Retain the intermediate
files to inspect a failure. The generated list can be read before running
it. Leave Python assertions enabled for the manuscript checks.

```bash
set -euo pipefail
repo=$PWD
tmp=$(mktemp -d)
python3 -I scripts/review/pro_sources.py --extract "$tmp/work"
python3 -I scripts/review/pro_sources.py --commands > "$tmp/replay.sh"
cd "$tmp/work"
g++ -O3 -std=c++20 -Wall -Wextra pro01_independent/column_euler.cpp -o column_euler
g++ -O3 -std=c++20 -Wall -Wextra pro01_cont_rank/table_rows.cpp -o table_rows
lo=1
for hi in 8192 16384 32768
do
    ./column_euler "$hi" "$lo" records > "columns$hi.txt" 2> "columns$hi.log"
    ./table_rows "$hi" "$lo" > "rows$hi.jsonl" 2> "rows$hi.log"
    lo=$((hi+1))
done
python3 -I -B "$repo/scripts/modular/pro_quadratic_stream.py" . > comparison.txt
bash -eu "$tmp/replay.sh"
python3 -I "$repo/scripts/review/pro_sources.py" --outputs .
```

The final two lines should read

```text
verified output hashes 76
verified sources 72 Python runs 71
```

The 76 checks cover 71 logs, two short record streams, a dyadic output,
a continued-fraction certificate and the comparison transcript. Separately,
the streaming comparator checks all six input hashes. PRO-01 runs its
own full-record comparator on 1–8192. The independent
[streaming comparison](../../scripts/modular/pro_quadratic_stream.py)
checks every index in all three ranges, including empty test sets,
individual products, **both** prime lists and the three known solutions.
The two inputs use tables of squares and row elimination on one side,
Euler powers and column reduction on the other. The dyadic postprocessors
need only the first range because the odd filter has no later survivor.
The two short runs of the Python row program cover 1–1024 and 16385–16448.

| Indices | Nonidentity words | Indices with a survivor | Least rejected fraction from 737 | First attaining index |
| --- | ---: | ---: | ---: | ---: |
| 1–8192 | 16255 | 157 | 1/9 | 876 |
| 8193–16384 | 16380 | 0 | 25/81 | 8606 |
| 16385–32768 | 32528 | 0 | 50/142 | 17887 |

There are 42 empty test sets in the first range. The 157 indices include
2 and 3. Beyond 736 equality at one ninth occurs exactly at 876, 926
and 1543 through 32768. This finite check concerned 65163 nonidentity
words. It gives no eventual rank or distance bound.

For PRO-02 through PRO-10 all 56 supplied programs ran successfully.
Fifty-five matched their quoted output exactly. The matrix program in
PRO-09 printed Python 3.14.6 in place of 3.12.16 and the same mathematical
results. The local hashes include the actual version string. Replaying a
calculation checks reproducibility. Only agreement of independent methods
on the specified outputs warrants `computed`. Printing two summaries of one
calculation, or verifying a predicted inequality on examples, has a weaker
meaning. Every imported report also received a separate, fresh AI proof
review. No human review or formal verification of this intake is recorded.
