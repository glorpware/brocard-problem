# Committed data and certificates

Small data files that claims cite, kept in Git so that a rerun can be compared byte for
byte. AI models wrote the programs and produced every file: OpenAI ChatGPT in the research
runs of December 2026, and Anthropic Claude (claude-fable-5-2) for the reruns of the merge
review on 2026-12-09. No person has checked them. Each file name starts with its claim
group. The exact command is in the linked page; larger inputs are outside Git and listed
in [`assets.json`](../../assets.json).

| File | Claims | Written by | Command and meaning |
| --- | --- | --- | --- |
| `a10-exceptional-prime-lifting.json` | A10.29, A10.30 | `scripts/arithmetic/exceptional_prime_lifting.py` | [Local classification](../../branches/A-exceptional-prime-lifting.md) |
| `a10-exceptional-prime-coupling.json` | A10.36, A10.37 | `scripts/arithmetic/exceptional_prime_coupling.py` | [Companion test and norm primes](../../branches/A-exceptional-prime-coupling.md) |
| `a10-chebotarev-window.json`, `a10-chebotarev-witnesses.csv` | A10.41–A10.43 | `scripts/arithmetic/chebotarev_window.py` and `chebotarev_window_independent.py` | [GRH window proof](../../branches/A-chebotarev-window.md): complete 3,292-row prime certificate and exact scalar checks; the finite calculation is unconditional |
| `a10-pollack-witnesses.json` | A10.93–A10.94 | `scripts/arithmetic/pollack_witness_scan.py` | [Signed witnesses](../../branches/A-pollack-witnesses.md): full two-method scans and row hashes; byte-for-byte closeout replay |
| `a10-pollack-companion.json` | A10.95 (supplementary check) | `scripts/arithmetic/pollack_companion_check.py` | [Elementary companion argument](../../branches/A-pollack-witnesses.md#a1095-elementary-elimination-of-nonsquarefree-companions): 1,214 exact rows; replay matched |
| `a11-dyadic-profiles.json` | A11.21 | `scripts/arithmetic/dyadic_profiles.py` | [Dyadic profiles](../../branches/A-dyadic-squarefree.md) |
| `h3-even-product-certificates.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/even_product_certificates.py` | [Even products](../../branches/H-even-products.md) |
| `h3-even-product-verification.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/verify_even_products.py` | [Even products](../../branches/H-even-products.md) |
| `k4-counts-1000000.json` | K4.4 | `scripts/gamma/k4_verify.py` | [Computation note](../research/K4-computation.md) |
| `k4-pairs-1000000.json` | K4.17 | `scripts/gamma/k4_pairs_verify.py` | [Pair computation note](../research/K4-pair-computation.md) |
| `m4-smooth-bases.json` | M4.9, M4.14 | `scripts/distances/smooth_pairs.py` and `smooth_pairs_independent.py` | [Bounded prime support](../../branches/M-smooth-base-classification.md) |
| `m4-bounded-gaps.json` | M4.23 | `scripts/distances/gap_pairs.py` and `gap_pairs_independent.py` | [Unrestricted bases](../../branches/M-unrestricted-gap-classification.md) |
| `r3-prefix-basis-100001-110000.json` | R3.23 | `scripts/arithmetic/generate_prefix_lattice.py` (needs fpylll, which is not approved here, so the file was not regenerated in the merge review); verified by `prefix_lattice_certificate.py` and `prefix_lattice_dual.py` | [Prime-prefix roots](../../branches/R-prime-prefix-roots.md) |
