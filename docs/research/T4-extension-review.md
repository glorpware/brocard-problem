# T4 extension review and evidence boundaries

Research and reviews on 2026-12-10. These were AI reviews of written
arguments and code. Each hostile referee started without the derivation
conversation. The reports below record which portions were checked,
including extra checks that are not part of the committed test suite.
No human verification, priority claim or project-wide Lean audit is implied.

| Claims | Scope of review and outcome |
| --- | --- |
| T4.7 | Both proof criteria, code paths, precision and enumeration passed. A fresh reviewer independently compiled and ran both full programs. Both JSON outputs matched byte for byte. [Tests and reproduction](T4-binary-certificates.md). |
| T4.8 | The finite route passed including the T1.21 overlap and the T4.5 local-logarithm hypotheses. A separate reviewer passed the determinant route including sign normalization, removal of the common divisor, rank, error rows, rational denominators and the centered joint estimate. |
| T4.9 | The local lemma and application passed including the case of a zero exponent, possible divisibility of the lattice modulus by the moving prime, hexagon area, translation, rational height, valuation and all endpoint bounds. |
| T4.10 | The allocation review checked that the prime-power case invokes T1.6 and the pure finite range invokes T1.21. The large pure and mixed parts were independently reviewed as above. The proof uses prior T1 results with their recorded evidence. |
| T4.11 | A separate review passed the weighted construction, saturation of the lattice index, truncation and line count, square completion, rank, asymptotics and the finite constants. Another reviewer checked the polynomial-height extension. |
| T4.12 | The six-prime specialization passed with both parities of the common divisor, the 296-bit threshold and the three arithmetic margins. |
| T4.13 | Two reviews passed the six-family height proof. One referee then checked the large-prime refinement with three families, including its uniformity and the gap of 7/1500, yielding the final coefficient of 40 log 2. |

## Numerical cross-checks

The mixed-case reviewer checked the journal statement and definitions of
Bugeaud–Mignotte–Siksek, Theorem 9.4, as well as the interpolation sources
linked in [the proof](T4-mixed-determinant.md). The exponent cancellation
with outward endpoints gives a ratio below 0.977. The reviewer reported
126,888 local lifts from small primitive tuples, 336 exact toy minors and
2,520 centered assignments. The four certified gaps are 1,136, 2,843,
213,983 and 1,735,845. In the six-prime application they are 45,275,
1,966,301 and 7,576,771. The pure finite bound has strictly negative
endpoint differences smaller than −0.378 and −0.608.

Run the following from the root for the recorded analytic inequalities.
The programs use rational series bounds, not floating-point decisions.

```sh
uv run --frozen python scripts/arithmetic/smooth_height_certificates.py
uv run --frozen python scripts/arithmetic/depth_transfer.py
uv run --frozen python scripts/arithmetic/mixed_determinant.py
uv run --frozen python scripts/arithmetic/six_mixed.py
uv run --frozen python scripts/arithmetic/check_same_side_results.py
```

The last command checks the earlier saved T4.3 results and hashes. The
[new computation note](T4-binary-certificates.md) gives the two full-run
commands. Neither the scalar scripts nor the output comparison alone
checks all the written proofs.

## Lean boundary

The two standalone files compiled directly with Lean 4.24.0,
commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`.

```sh
lean lean/SimultaneousSmoothDepth.lean
lean lean/DepthTransfer.lean
```

The four earlier and five additional axiom queries reported subsets of
`propext`, `Classical.choice` and `Quot.sound`. They verify elementary
integer implications, including the opposed-residue criterion and
the error-row valuation inequalities. They do not certify the
interpolation matrices, external logarithm theorems, enumerations or
classification. These files are outside the imports of the main project.
No claim was promoted to `formalized`.
