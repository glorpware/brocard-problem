# Committed data and certificates

Small data files that claims cite, kept in Git so that a rerun can be compared byte for
byte. AI models wrote the programs and produced every file: OpenAI ChatGPT in the research
runs of December 2026, and Anthropic Claude (claude-fable-5-2) for the reruns of the merge
review on 2026-12-09. No person has checked them. Each file name starts with its claim
group. The exact command is in the linked page; larger inputs are outside Git and listed
in [`assets.json`](../../assets.json).

| File | Claims | Written by | Command and meaning |
| --- | --- | --- | --- |
| `A10-raw-witness.json` | A10.77 | `scripts/arithmetic/a10_raw_witness.py` | [Positive raw and ordinary witnesses](../../branches/A-class-field-shift-obstructions.md) |
| `A10-frontier-cubic.json` | A10.79 | `scripts/arithmetic/a10_frontier_cubic.py` | [Cubic frontier and singular edges](../../branches/A-class-field-shift-obstructions.md) |
| `A10-mass.json` | A10.81 | `scripts/arithmetic/a10_mass.py` | [Global block-capacity scan](../../branches/A-class-field-shift-obstructions.md) |
| `A10-mass-constants.json` | A10.83 | `scripts/arithmetic/a10_mass_constants.py` | [Rigorous fixed-character mass signs](../../branches/A-class-field-shift-obstructions.md) |
| `A10-local-depth.json` | A10.63 | `scripts/arithmetic/a10_local_depth.py` | [Local depth and finite densities](../../branches/A-signed-shift-depth.md) |
| `A10-special-frontier.json` | A10.66 | `scripts/arithmetic/a10_special_frontier.py` | [Two-band special-shift frontier](../../branches/A-signed-shift-depth.md) |
| `a10-exceptional-prime-lifting.json` | A10.29, A10.30 | `scripts/arithmetic/exceptional_prime_lifting.py` | [Local classification](../../branches/A-exceptional-prime-lifting.md) |
| `a10-exceptional-prime-coupling.json` | A10.36, A10.37 | `scripts/arithmetic/exceptional_prime_coupling.py` | [Companion test and norm primes](../../branches/A-exceptional-prime-coupling.md) |
| `A10-power-basis.json` | A10.57 | `scripts/arithmetic/a10_power_basis.py` | [Minimal additional powers](../../branches/A-signed-square-windows.md) |
| `A10-signed-windows.json` | A10.54 | `scripts/arithmetic/a10_signed_windows.py` | [Signed scans and prime powers](../../branches/A-signed-square-windows.md) |
| `a11-dyadic-profiles.json` | A11.21 | `scripts/arithmetic/dyadic_profiles.py` | [Dyadic profiles](../../branches/A-dyadic-squarefree.md) |
| `h3-even-product-certificates.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/even_product_certificates.py` | [Even products](../../branches/H-even-products.md) |
| `h3-even-product-verification.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/verify_even_products.py` | [Even products](../../branches/H-even-products.md) |
| `k4-counts-1000000.json` | K4.4 | `scripts/gamma/k4_verify.py` | [Computation note](../research/K4-computation.md) |
| `k4-pairs-1000000.json` | K4.17 | `scripts/gamma/k4_pairs_verify.py` | [Pair computation note](../research/K4-pair-computation.md) |
| `m4-smooth-bases.json` | M4.9, M4.14 | `scripts/distances/smooth_pairs.py` and `smooth_pairs_independent.py` | [Bounded prime support](../../branches/M-smooth-base-classification.md) |
| `m4-bounded-gaps.json` | M4.23 | `scripts/distances/gap_pairs.py` and `gap_pairs_independent.py` | [Unrestricted bases](../../branches/M-unrestricted-gap-classification.md) |
| `r3-prefix-basis-100001-110000.json` | R3.23 | `scripts/arithmetic/generate_prefix_lattice.py` (needs fpylll, which is not approved here, so the file was not regenerated in the merge review); verified by `prefix_lattice_certificate.py` and `prefix_lattice_dual.py` | [Prime-prefix roots](../../branches/R-prime-prefix-roots.md) |
