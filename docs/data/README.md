# Committed data and certificates

Small data files that claims cite, kept in Git so that a rerun can be compared byte for
byte. AI models wrote the programs and produced every file: OpenAI ChatGPT in the research
runs of December 2026, and Anthropic Claude (claude-fable-5-2) for the reruns of the merge
review on 2026-12-09. No person has checked them. Each file name starts with its claim
group. The exact command is in the linked page; larger inputs are outside Git and listed
in [`assets.json`](../../assets.json).

| File | Claims | Written by | Command and meaning |
| --- | --- | --- | --- |
| [D3-minor-arithmetic.json](D3-minor-arithmetic.json) | D3.16 | Binomial convolution and ODE; Bareiss minors and rational RREF | [135 maximal-order triples and prime-support tests](../research/D3-multicolumn-minors.md#4-exact-finite-experiment-and-smoothness-obstruction-d316) |
| [D3-pade-certificates.json](D3-pade-certificates.json) | D3.6–D3.8, D3.10 | Python exact Taylor recurrence; independently verified by binomial convolution | [70 triples and all reciprocal tails](../research/D3-computation.md) |
| [D3-degree-one-certificates.json](D3-degree-one-certificates.json) | D3.5–D3.6 | Two exact derivative and Taylor methods | [Nine sharp degree-one thresholds](../research/D3-computation.md) |
| [D3-lean-audit.txt](D3-lean-audit.txt) | Auxiliary arithmetic for D3.5 | Lean 4.24.0 core | [Standalone build and scope](../research/D3-computation.md) |
| [D3-branch-reservation.json](D3-branch-reservation.json) | Research provenance | GitHub branch inventory at selection | [Scope and reservation](../research/D3-computation.md) |
| `a10-exceptional-prime-lifting.json` | A10.29, A10.30 | `scripts/arithmetic/exceptional_prime_lifting.py` | [Local classification](../../branches/A-exceptional-prime-lifting.md) |
| `a10-exceptional-prime-coupling.json` | A10.36, A10.37 | `scripts/arithmetic/exceptional_prime_coupling.py` | [Companion test and norm primes](../../branches/A-exceptional-prime-coupling.md) |
| `a11-dyadic-profiles.json` | A11.21 | `scripts/arithmetic/dyadic_profiles.py` | [Dyadic profiles](../../branches/A-dyadic-squarefree.md) |
| `h3-even-product-certificates.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/even_product_certificates.py` | [Even products](../../branches/H-even-products.md) |
| `h3-even-product-verification.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/verify_even_products.py` | [Even products](../../branches/H-even-products.md) |
| `k4-counts-1000000.json` | K4.4 | `scripts/gamma/k4_verify.py` | [Computation note](../research/K4-computation.md) |
| `k4-pairs-1000000.json` | K4.17 | `scripts/gamma/k4_pairs_verify.py` | [Pair computation note](../research/K4-pair-computation.md) |
| `m4-smooth-bases.json` | M4.9, M4.14 | `scripts/distances/smooth_pairs.py` and `smooth_pairs_independent.py` | [Bounded prime support](../../branches/M-smooth-base-classification.md) |
| `m4-bounded-gaps.json` | M4.23 | `scripts/distances/gap_pairs.py` and `gap_pairs_independent.py` | [Unrestricted bases](../../branches/M-unrestricted-gap-classification.md) |
| `r3-prefix-basis-100001-110000.json` | R3.23 | `scripts/arithmetic/generate_prefix_lattice.py` (needs fpylll, which is not approved here, so the file was not regenerated in the merge review); verified by `prefix_lattice_certificate.py` and `prefix_lattice_dual.py` | [Prime-prefix roots](../../branches/R-prime-prefix-roots.md) |
| `D3-module-experiment-summary.json` | D3.24 | `scripts/approximation/pade_module_basis.py`, `pade_short_lattice.py`, `pade_budget_checks.py` | [Module experiments](../research/D3-approximant-modules.md); 100 canonical and 50 weighted cases, full-output hashes and reproduction commands |
| `D3-module-basis.json` | D3.24 | `scripts/approximation/pade_module_basis.py` | Exact retained stdout, 100 canonical cases |
| `D3-short-lattice.json` | D3.24 | `scripts/approximation/pade_short_lattice.py` | Exact retained stdout, 50 saturated weighted-lattice cases |
| `D3-budget-checks.json` | D3.20–22, D3.24 | `scripts/approximation/pade_budget_checks.py` | Exact retained stdout, nine error budgets, five endpoint margins, 998 cluster constants |
