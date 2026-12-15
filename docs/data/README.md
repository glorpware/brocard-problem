# Committed data and certificates

This directory holds small data files cited by claims. The programs and
outputs come from OpenAI ChatGPT and Codex research runs in December 2026
and Anthropic Claude (`claude-fable-5-2`) reruns for the merge review on
2026-12-09. No human review is recorded. Most names start with their claim
group. Follow the links below for commands. Larger inputs outside Git are
listed in [`assets.json`](../../assets.json).

OpenAI Codex (`gpt-6.2-astra`) reproduced the A10 Chebotarev report with the
[documented command](../../branches/A-chebotarev-window.md). The source hash identifies
the maintained verifier. All 3,292 witness rows and the exact scalar results agree
with the integration snapshot at `8e143ce`.

| File | Claims | Written by | Command and meaning |
| --- | --- | --- | --- |
| [c-signed-spline.json](c-signed-spline.json) | C10.59–60 | OpenAI Codex (`gpt-6.3-astra`, owner-supplied ID) | Left half of the [signed kernel](../../branches/C-autocorrelation-bounds.md) including its center. Generate on standard output with `nice -n 19 ionice -c3 python3 -I scripts/analytic/spline_search.py` (Python 3.14.6). Verify with `python3 -I scripts/analytic/signed_spline.py`. |
| [u-reflected-gap.json](u-reflected-gap.json) | U1.25–26 | OpenAI Codex (`gpt-6.3-astra`, owner-supplied ID). For the reflected-pair spacing test, derive Bézout identities and recursive full-order certificates at even gaps through 16. | [Two integer replays and scope](../../branches/U-reflected-gap.md). Run `python3 -I scripts/modular/reflected_gap.py`. |
| [pro-replays-1212.json](pro-replays-1212.json) | PRO-01 to PRO-10, source and replay evidence | OpenAI Codex (`gpt-6.3-astra`, owner-supplied attribution) | [Source hashes, commands and scope](../research/2026-12-12-pro-sources.md#how-to-reproduce-the-experimental-checks) |
| [wilson-frontier-1212.json](wilson-frontier-1212.json) | P2.3 | OpenAI Codex (`gpt-6.3-astra`, owner-supplied attribution) | [Two replays and provenance for 100 million indices above 10¹⁵](../research/2026-12-12-complementary-evidence.md) |
| [D3-minor-arithmetic.json](D3-minor-arithmetic.json) | D3.16 | Binomial convolution and ODE; Bareiss minors and rational RREF | [135 maximal-order triples and prime-support tests](../research/D3-multicolumn-minors.md#4-exact-finite-experiment-and-smoothness-obstruction-d316) |
| [D3-pade-certificates.json](D3-pade-certificates.json) | D3.6–D3.8, D3.10 | Python exact Taylor recurrence; independently verified by binomial convolution | [70 triples and all reciprocal tails](../research/D3-computation.md) |
| [D3-degree-one-certificates.json](D3-degree-one-certificates.json) | D3.5–D3.6 | Two exact derivative and Taylor methods | [Nine sharp degree-one thresholds](../research/D3-computation.md) |
| [D3-lean-audit.txt](D3-lean-audit.txt) | Auxiliary arithmetic for D3.5 | Lean 4.24.0 core | [Standalone build and scope](../research/D3-computation.md) |
| [D3-branch-reservation.json](D3-branch-reservation.json) | Research provenance | GitHub branch inventory at selection | [Scope and reservation](../research/D3-computation.md) |
| `A10-raw-witness.json` | A10.77 | `scripts/arithmetic/a10_raw_witness.py` | [Positive raw and ordinary witnesses](../../branches/A-class-field-shift-obstructions.md) |
| `A10-frontier-cubic.json` | A10.79 | `scripts/arithmetic/a10_frontier_cubic.py` | [Cubic frontier and singular edges](../../branches/A-class-field-shift-obstructions.md) |
| `A10-mass.json` | A10.81 | `scripts/arithmetic/a10_mass.py` | [Global block-capacity scan](../../branches/A-class-field-shift-obstructions.md) |
| `A10-mass-constants.json` | A10.83 | `scripts/arithmetic/a10_mass_constants.py` | [Rigorous fixed-character mass signs](../../branches/A-class-field-shift-obstructions.md) |
| `A10-local-depth.json` | A10.63 | `scripts/arithmetic/a10_local_depth.py` | [Local depth and finite densities](../../branches/A-signed-shift-depth.md) |
| `A10-special-frontier.json` | A10.66 | `scripts/arithmetic/a10_special_frontier.py` | [Two-band special-shift frontier](../../branches/A-signed-shift-depth.md) |
| `a10-exceptional-prime-lifting.json` | A10.29, A10.30 | `scripts/arithmetic/exceptional_prime_lifting.py` | [Local classification](../../branches/A-exceptional-prime-lifting.md) |
| `a10-exceptional-prime-coupling.json` | A10.36, A10.37 | `scripts/arithmetic/exceptional_prime_coupling.py` | [Companion test and norm primes](../../branches/A-exceptional-prime-coupling.md) |
| `a10-chebotarev-window.json`, `a10-chebotarev-witnesses.csv` | A10.41–A10.43 | `scripts/arithmetic/chebotarev_window.py` and `chebotarev_window_independent.py` | [GRH window proof](../../branches/A-chebotarev-window.md): complete 3,292-row prime certificate and exact scalar checks; the finite calculation is unconditional |
| `a10-pollack-witnesses.json` | A10.93–A10.94 | `scripts/arithmetic/pollack_witness_scan.py` | [Signed witnesses](../../branches/A-pollack-witnesses.md): full two-method scans and row hashes; byte-for-byte closeout replay |
| `a10-pollack-companion.json` | A10.95 (supplementary check) | `scripts/arithmetic/pollack_companion_check.py` | [Elementary companion argument](../../branches/A-pollack-witnesses.md#a1095-elementary-elimination-of-nonsquarefree-companions): 1,214 exact rows; replay matched |
| `A10-power-basis.json` | A10.57 | `scripts/arithmetic/a10_power_basis.py` | [Minimal additional powers](../../branches/A-signed-square-windows.md) |
| `A10-signed-windows.json` | A10.54 | `scripts/arithmetic/a10_signed_windows.py` | [Signed scans and prime powers](../../branches/A-signed-square-windows.md) |
| `a11-dyadic-profiles.json` | A11.21 | `scripts/arithmetic/dyadic_profiles.py` | [Dyadic profiles](../../branches/A-dyadic-squarefree.md) |
| `b3-local-square-audit-1000.json` | B3.19 | `scripts/modular/local_square_audit.py` | [Local-power audit](../../branches/B-local-power-audit.md): 72,576 pairs with `8<=n<=1000`, `n<p<=2n`; two complete independent methods |
| `b3-r4-h5-integration-validation.json` | B1.2, B3.16–B3.20, H5.7, R4.6–R4.9 | Integration verification record | [Commands, provenance and scope](../research/B3-R4-H5-integration-2026-12-10.md) |
| `h3-even-product-certificates.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/even_product_certificates.py` | [Even products](../../branches/H-even-products.md) |
| `h3-even-product-verification.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/verify_even_products.py` | [Even products](../../branches/H-even-products.md) |
| `h3-multistep-certificates.json` | H3.24, H3.25 | `scripts/variants/multistep_even_products.py` and `multistep_masks.cpp` | [Multistep products](../../branches/H-multistep-even-products.md#reproduction) |
| `h3-multistep-verification.json` | H3.24, H3.25 | `scripts/variants/verify_multistep_even_products.py` | [Multistep products](../../branches/H-multistep-even-products.md#reproduction) |
| `h3-multistep-quadratic-certificates.json` | H3.27 | `scripts/variants/multistep_even_products.py` | [Multistep products](../../branches/H-multistep-even-products.md#reproduction) |
| `h3-multistep-quadratic-verification.json` | H3.27 | `scripts/variants/verify_multistep_even_products.py` | [Multistep products](../../branches/H-multistep-even-products.md#reproduction) |
| `k4-counts-1000000.json` | K4.4 | `scripts/gamma/k4_verify.py` | [Computation note](../research/K4-computation.md) |
| `k4-pairs-1000000.json` | K4.17 | `scripts/gamma/k4_pairs_verify.py` | [Pair computation note](../research/K4-pair-computation.md) |
| `m4-smooth-bases.json` | M4.9, M4.14 | `scripts/distances/smooth_pairs.py` and `smooth_pairs_independent.py` | [Bounded prime support](../../branches/M-smooth-base-classification.md) |
| `m4-bounded-gaps.json` | M4.23 | `scripts/distances/gap_pairs.py` and `gap_pairs_independent.py` | [Unrestricted bases](../../branches/M-unrestricted-gap-classification.md) |
| `r3-prefix-basis-100001-110000.json` | R3.23 | `scripts/arithmetic/generate_prefix_lattice.py` (needs fpylll, which is not approved here, so the file was not regenerated in the merge review); verified by `prefix_lattice_certificate.py` and `prefix_lattice_dual.py` | [Prime-prefix roots](../../branches/R-prime-prefix-roots.md) |
| `D3-module-experiment-summary.json` | D3.24 | `scripts/approximation/pade_module_basis.py`, `pade_short_lattice.py`, `pade_budget_checks.py` | [Module experiments](../research/D3-approximant-modules.md); 100 canonical and 50 weighted cases, full-output hashes and reproduction commands |
| `D3-module-basis.json` | D3.24 | `scripts/approximation/pade_module_basis.py` | Exact retained stdout, 100 canonical cases |
| `D3-short-lattice.json` | D3.24 | `scripts/approximation/pade_short_lattice.py` | Exact retained stdout, 50 saturated weighted-lattice cases |
| `D3-budget-checks.json` | D3.20–22, D3.24 | `scripts/approximation/pade_budget_checks.py` | Exact retained stdout, nine error budgets, five endpoint margins, 998 cluster constants |
| `v-followup-results.json` | V1.15, V2.15, V3.12–14, V4.11–12, V4.16 | `scripts/v_pell_conductors.py`, `v_square_shift_sieve.py`, `v_entropy_radical.py`, `v_entropy_cap.py`, `v_cubic_kernel.py`, `v_cubic_tower.py` | [Final V handoff](../research/V-final-handoff.md): normalized replay outputs and exact rational margins, with source blob hashes; unresolved ranges are inclusive. |
| `r4-factor-capacity.json` | R4.9 | `scripts/arithmetic/factor_capacity.py` | [Factor support](../../branches/R-factor-support.md): two methods at thirteen explicitly listed indices from 4 to 10000; no interval-coverage claim |
| `T4-same-side-primary-100000.json` | T4.3, T4.4 | `scripts/arithmetic/same_side_support_lattice.cpp` | [Square-log CRT and Gauss certificate](../research/T4-computation-audit.md) |
| `T4-same-side-audit-100000.json` | T4.3, T4.4 | `scripts/arithmetic/audit_same_side_support.cpp` | [Polynomial maps and determinant certificate](../research/T4-computation-audit.md) |
| `T4-height-comparisons.json` | T4.2, T4.5, T4.6 | `scripts/arithmetic/smooth_height_certificates.py` | [Exact rational comparisons](../research/T4-logarithm-bounds.md) |
| `T4-reproduction.json` | T4.1–T4.6 | `scripts/arithmetic/check_same_side_results.py` | [Output comparison, extremal witness and source hashes](../research/T4-computation-audit.md) |
| `T4-mixed-primary-1000000.json` | T4.7, T4.8, T4.12 | `scripts/arithmetic/mixed_depth.cpp` | [Binary logs and opposite residues](../research/T4-binary-certificates.md) |
| `T4-mixed-audit-1000000.json` | T4.7, T4.8, T4.12 | `scripts/arithmetic/audit_mixed_depth.cpp` | [Principal-unit maps and matrix transitions](../research/T4-transducer.md) |
| `t4_summed/` original manifest and six result files | Unregistered summed-height/rank-three drafts | `scripts/arithmetic/t4_summed/` (four original programs) | [Proof draft and exact commands](../research/T4-summed-height-rank-three.md) |
| `t4_summed/quick-replay.txt`, `t4_summed/final-replay.json` | Final replay evidence, no claim promotion | `scripts/arithmetic/t4_summed/replay.sh` and separately replayed full commands | [Final handoff and replay scope](../research/T4-final-handoff.md) |
