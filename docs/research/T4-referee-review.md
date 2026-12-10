# T4 fresh hostile-referee review

Review date: 2026-12-10. Reviewer: ChatGPT, fresh independent agent
`/root/hostile_referee`, started without inherited conversation context.
The reviewer was instructed to find the first invalid inference, inspect
primary sources, test boundary cases and check both verifier implementations.
It edited no files. This is an AI review, not a human review or a Lean build.

## Mathematical and source verdict

The revised written arguments passed. The reviewer separately approved:

| Item | Reviewed scope |
| --- | --- |
| T4.1 | Additional binary level, common-sign bit, group orders, exact index and full basis; zero/nonunit coefficients and `B=1` |
| T4.2 | Matveev/Bugeaud–Mignotte–Siksek Theorem 9.4 in the primary PDF, rational bases and signed exponents, height monotonicity, all three exponent ceilings |
| T4.3 implementation | Digit lifting and exponentiation check; complete kernel construction; Gauss reduction; polynomial-map precision and kernels; successive intersections; determinant exclusion; pair enumeration |
| T4.4 coverage | All support allocations, subject to completion of the full sweeps and explicit T1.6 dependency |
| T4.5 | Bugeaud's local hypotheses, distinction between modulus 24 and parameter 15, gcd normalization, ratio-base transformation, LTE losses, and both endpoint comparisons |
| T4.6 | Chim's rational specialization, reciprocal base, degree/ramification/inertia parameters, `g` factor, the `p=5` coefficient, fixed floors, height regimes and explicit E1.43 hypothesis |

## Findings resolved

The full classification requires **T1.6** directly to exclude a same-side
four-versus-one prime-support allocation. T1.15, T1.20 and the stated
large-range part of T1.21 do not by themselves cover that allocation.
The classification proof and claim dependencies now name T1.6 explicitly.

The local equivalence is valid when `Y=1`, but its valuation proof must
handle that case separately before discussing `Y-1`. The proof now does so.

The composite-modulus logarithm estimate initially raised an applicability
question: coprime primitive exponents need not each be coprime to 6.
The final proof uses an explicit rational change of bases when needed.
The reviewer checked that the second exponent becomes their sum, coprime
to 6; the local valuations, multiplicative independence and height bounds
are preserved. The final bound does not rely on the unresolved version.

## Independent checks performed by the reviewer

- Enumerated unit residues at `3<=A<=6`, `1<=B<=4`; the logarithmic and
  parity conditions select exactly the common signs modulo `2^A3^B`.
- Checked the primitive-exponent transformation for coprime positive
  exponent pairs through 99.
- Recomputed the Matveev height ratios: below `0.700635`, `0.694224`,
  and `0.608626` for prime ceilings `10^4`, `10^5`, and `10^6`.
- Recomputed Bugeaud coefficient bounds `1908.6383<1910` and
  `1626.2954<1630`, and index endpoint ratios below `0.874041` and
  `0.933713`.
- Recomputed the conditional Chim endpoint ratios below `0.791835`
  and `0.915136`.
- Reran all 46 rational comparisons and matched the saved JSON exactly.
- Ran both verifier binaries at prime ceiling 31 and index 100. Both
  passed all 36 pairs with equal minimum squared norm
  `5301017648774359222631854272380590068853284913281`.
- Ran the negative control at prime ceiling 31 and index 9. Both returned
  status 1, failed all 36 certificates, and reported minimum squared norm 2.

## Execution and formal-verification boundary

The initial referee report was issued while the full prime-100000 sweeps
were still running. Its mathematical and source pass did **not** certify
unfinished computations. The completed output inspection is recorded
separately in the reproduction data and any subsequent review entry.

### Completed-run follow-up

The same independent referee subsequently inspected both completed full-domain
outputs, the classification proof with the explicit T1.6 dependency, and all
seven manifest hashes. **T4.3 and T4.4 passed the completed-run inspection.**
It independently generated the 9,590 primes by trial division and grouped
them into 60 classes by the two local valuations
`v2(p^2-1)-3`, `v3(p^2-1)-1`. These classes reproduced the 15,254,583
nonunit pairs and smallest lattice index. At `(55457,80513)`, the valuation
pairs `(3,2)` and `(5,3)` force the full index `M/72`, equal to the
recorded determinant. Both extremal rows satisfy the direct signed modular
power conditions. The two outputs agree on the exact minimum norm; the
reviewer independently checked the reduced-basis inequalities and the
determinant margin. This was an inspection with additional independent
checks, not a third exhaustive lattice sweep.

### Lean boundary

The referee granted no Lean verification. After that review, the primary
research session located an existing pinned Lean 4.24.0 distribution and
compiled the standalone auxiliary source. All four individual axiom
queries passed with only the standard axioms. No project-wide build,
project-wide audit, or formalized classification is claimed.
