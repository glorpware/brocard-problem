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
| `a11-dyadic-profiles.json` | A11.21 | `scripts/arithmetic/dyadic_profiles.py` | [Dyadic profiles](../../branches/A-dyadic-squarefree.md) |
| `h3-even-product-certificates.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/even_product_certificates.py` | [Even products](../../branches/H-even-products.md) |
| `h3-even-product-verification.json` | H3.8, H3.18, H3.20, H3.21 | `scripts/variants/verify_even_products.py` | [Even products](../../branches/H-even-products.md) |
| `k4-counts-1000000.json` | K4.4 | `scripts/gamma/k4_verify.py` | [Computation note](../research/K4-computation.md) |
| `k4-pairs-1000000.json` | K4.17 | `scripts/gamma/k4_pairs_verify.py` | [Pair computation note](../research/K4-pair-computation.md) |
| `m4-smooth-bases.json` | M4.9, M4.14 | `scripts/distances/smooth_pairs.py` and `smooth_pairs_independent.py` | [Bounded prime support](../../branches/M-smooth-base-classification.md) |
| `m4-bounded-gaps.json` | M4.23 | `scripts/distances/gap_pairs.py` and `gap_pairs_independent.py` | [Unrestricted bases](../../branches/M-unrestricted-gap-classification.md) |
| `r3-prefix-basis-100001-110000.json` | R3.23 | `scripts/arithmetic/generate_prefix_lattice.py` (needs fpylll, which is not approved here, so the file was not regenerated in the merge review); verified by `prefix_lattice_certificate.py` and `prefix_lattice_dual.py` | [Prime-prefix roots](../../branches/R-prime-prefix-roots.md) |
| `T4-same-side-primary-100000.json` | T4.3, T4.4 | `scripts/arithmetic/same_side_support_lattice.cpp` | [Square-log CRT and Gauss certificate](../research/T4-computation-audit.md) |
| `T4-same-side-audit-100000.json` | T4.3, T4.4 | `scripts/arithmetic/audit_same_side_support.cpp` | [Polynomial maps and determinant certificate](../research/T4-computation-audit.md) |
| `T4-height-comparisons.json` | T4.2, T4.5, T4.6 | `scripts/arithmetic/smooth_height_certificates.py` | [Exact rational comparisons](../research/T4-logarithm-bounds.md) |
| `T4-reproduction.json` | T4.1–T4.6 | `scripts/arithmetic/check_same_side_results.py` | [Output comparison, extremal witness and source hashes](../research/T4-computation-audit.md) |
| `T4-mixed-primary-1000000.json` | T4.7, T4.8, T4.12 | `scripts/arithmetic/mixed_depth.cpp` | [Binary logs and opposite residues](../research/T4-binary-certificates.md) |
| `T4-mixed-audit-1000000.json` | T4.7, T4.8, T4.12 | `scripts/arithmetic/audit_mixed_depth.cpp` | [Principal-unit maps and matrix transitions](../research/T4-transducer.md) |
| `t4_summed/` original manifest and six result files | Unregistered summed-height/rank-three drafts | `scripts/arithmetic/t4_summed/` (four original programs) | [Proof draft and exact commands](../research/T4-summed-height-rank-three.md) |
| `t4_summed/quick-replay.txt`, `t4_summed/final-replay.json` | Final replay evidence, no claim promotion | `scripts/arithmetic/t4_summed/replay.sh` and separately replayed full commands | [Final handoff and replay scope](../research/T4-final-handoff.md) |
