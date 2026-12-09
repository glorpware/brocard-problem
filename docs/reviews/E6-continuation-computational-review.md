# Independent E6 continuation computational and formal-source review

Date: 2026-12-09
Reviewer: ChatGPT subagent `hostile_code_review`, independent of the implementation authors
Repository: `/workspace/scratch/81fe59bd0005/brocard-problem-exploration`

## Verdict

**E6.10 finite computation: PASS. New computational source quality: PASS. Seven auxiliary Lean lemmas and their declared formal scope: PASS.** No material code defect or unresolved range inflation was found in the reviewed continuation.

This review covers the new local-extension implementation, its tests and certificate, section E6.10 of the refinement report, and `FactorialEllipticHeightBounds.lean`. It does not substitute for the separate review of the full written height, stabilization, or complex-multiplication arguments. No repository files were edited by this reviewer.

## Reviewed files and identities

| File | SHA-256 |
| --- | --- |
| `scripts/geometry/elliptic_factorial_local_extension.py` | `eefb2b2b802f81205e80952cfb6e06ee027b0ca2657f928c59fb4a73885013d1` |
| `tests/test_elliptic_factorial_local_extension.py` | `ef5cc2b32d7ab66d773fa856d4ae9cf1450c4dc27275b1b89c3d17ef12fabf49` |
| `lean/FactorialEllipticHeightBounds.lean` | `b2886e5ae206db338f8ecfc4a193e6196cd55f8b2b0c21d0f1132d06d9c1fe79` |
| `docs/computations/elliptic-factorial-local-extension.json` | `23d50f3bf622c91ea7860fcd8d47c794156e0166ed70064314aff56d29d5f966` |

The canonical local-table digest is:

```text
a6080a45831b046ff889546251d55e8b2e82045dc3c971d677b1ce7a5cb634c7
```

The referenced original certificate retains SHA-256:

```text
a7fbf7f6573a7af6f5ef0076590f52af136476d41c59febc21a665e20de8b7d8
```

## Reproduction and exact coverage

I loaded the new script in a fresh Python process, called `build_report(100000, reference)`, serialized it using its declared compact JSON encoding, and compared the resulting bytes with the committed certificate. They were identical. The reproduction completed in approximately 4.11 seconds in the provided environment.

| Recorded check | Verified coverage |
| --- | --- |
| Complete local table | All 9,592 primes at most 100,000 |
| Two good-prime rank algorithms | 9,590 primes, excluding 2 and 3 |
| Two modular initial-valuation implementations | 9,589 primes, excluding 2, 5, and 7 |
| Quotients assembled by prime exponents | All 99,998 integers from 3 through 100,000 |
| Direct lcm comparison in the certificate-producing run | All 998 integers from 3 through 1,000 |
| Agreement with the original certificate | 168 local records and 40 selected periods |

The only recorded initial valuation greater than one is `(p, rank, valuation, group_order) = (211, 53, 2, 212)`. There are exactly 21 recorded ranks divisible by 211; the first is `(2531, 211, 1, 2532)`.

The period formula through 100,000 follows from the local records and exact exponent assembly. The current report correctly distinguishes this from separately constructing every enormous integer `R_n`, and distinguishes the 998 direct-lcm comparisons from the larger quotient range. It makes no claim that the absence of further exceptional primes extends beyond the bound.

## Rank algorithms and minimality

The CM formula agrees with the stated primary source, [Walsh, Theorem 2.1](https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_55_from184to188.pdf). At split good primes the code selects `p = a^2 + b^2` with `a = 1 mod 4` and positive even `b`. Since `-36` is a nonzero square at those primes, its quartic character is either 1 or -1, and the implemented trace is the corresponding `2a` or `-2a`. At inert good primes the trace is zero. The singular prime 3 is excluded from this routine.

Method A factors the CM group order divided by four and reduces this annihilating candidate with binary Jacobian multiplication. Dividing by four is justified by the full rational two-torsion and the fact that Q is doubled. The initial annihilation check prevents use of a candidate that does not annihilate Q; factor removal establishes minimality.

Method B does not read the CM count or the output of Method A. It uses affine additions and inversions to search the exact integer bound

```text
(p + 1 + isqrt(4*p)) // 4.
```

This is a valid integer upper bound from Hasse and the image of doubling. The baby table is injective unless an earlier identity is found. Giant block `j` represents the interval `(j-1)w+1` through `jw`; therefore increasing giant blocks make the first collision the least positive annihilating index. The early cases where the order is smaller than or equal to `w` are handled separately.

These are distinct arithmetic and search implementations, although they necessarily share the curve, point, and mathematical group-order bounds. Their design is consistent with the factor-reduction and baby-step/giant-step methods in [Sutherland, Algorithms 7.4 and 7.9](https://math.mit.edu/classes/18.783/2021/LectureNotes7.pdf).

A further division-polynomial check verifies both `psi_r(Q) = 0` and `psi_(r/q)(Q) != 0` for every prime divisor q of r. Given annihilation, these proper-divisor checks are sufficient for minimality. All decisions use exact integer arithmetic; no floating-point rounding enters the bounds or order tests.

## Initial valuations and bad-prime scope

The normalized division-polynomial implementation never divides by `2y(Q)`. The Ward implementation uses the modular inverse of `W_2 = -70` and is therefore deliberately omitted at 2, 5, and 7. Its initial values are independently represented by exact integer constants; the normalized implementation evaluates the small polynomials directly at Q. The two implementations use equivalent division-sequence identities with different normalization and modular arithmetic paths. They should not be described as independent mathematical theorems.

Adaptive precision begins at `p^2`. If the residue is zero, the code increases the precision until it is nonzero. A nonzero residue modulo `p^e` determines the exact valuation below e, so the procedure neither assumes initial valuation one nor truncates a larger valuation to two. The exceptional prime 211 exercises the additional-precision branch. Termination at the legitimate ranks uses the established fact that Q is nontorsion.

At good primes, the denominator interpretation uses the multiplication-coordinate formula and the coprimality of its numerator and division-polynomial denominator, as in [Sutherland, Theorem 5.21 and Lemma 5.24](https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf). This good-reduction explanation is not applicable at 3.

The bad-prime interpretation instead reuses the earlier exact witnesses and E6.2. In particular, the new modular evaluations at 3 check the polynomial valuation, while the exact denominator `b_3 = 2639802` and comparison with the original certificate justify calling it the denominator valuation. I independently recomputed this witness with rational chord-and-tangent arithmetic: its denominator is exactly `2639802^2`, divisible by `3^2` but not `3^4`. At 2 the direct witness is `b_1 = 2`; at 5 and 7 it is `b_2 = 140`. The current E6.10 coverage table expressly records the reuse of the witness at 3.

## Period assembly and validation boundaries

The exponent computation accumulates all factors of the incoming local ranks, including contributions at exceptional primes from other ranks. At each arrival it verifies that those exponents fit the compressed factorial budget. Between arrivals that budget is nondecreasing. For ordinary initial valuation one the mandatory local power fills the relevant budget, so only exceptional initial valuations need enter the final deficit calculation. The special factors at 2 and 3 agree with their separately established local laws.

The `exact_period` helper filters the relevant records once and uses that same sequence for coverage validation and assembly. It does not reintroduce the early-break/input-ordering defect found in the original E6 computation. The new regression explicitly covers the irrelevant leading record `[5, 2, 3]`.

The tests also cover direct point counts, both finite-field coordinates under Jacobian/affine comparison, torsion and infinity, minimality, exceptional adaptive precision, small exact factorial valuations, the 421/422 transition, agreement with the prior certificate, deterministic reporting, and invalid inputs. Repository-wide pytest, Ruff, formatting, and mypy execution are recorded separately by the parent audit; I did not duplicate those full runs.

## Additional independent checks performed for this review

The following checks read the certificate but did not call the implementation under review:

1. Trial-division prime enumeration independently confirmed complete ordered coverage of all 9,592 primes.
2. Exhaustive quadratic-residue point counts confirmed the recorded group orders at 37 selected primes. The deterministic selection included the exceptional prime, every cross-rank witness, the first, last, and largest-rank cases above 1,000 in each odd residue class modulo eight, and the final ten primes.
3. At the same 37 primes, fresh affine arithmetic modulo `p^4` independently checked the first return to infinity and the initial denominator valuation. All intermediate affine denominators were units. At the recorded rank the final slope denominator had the stated valuation and its numerator was a unit, excluding cancellation. No division-polynomial or Ward evaluator was used in these checks.
4. I independently rebuilt the factorial and local-lcm prime exponents at every index from 3 through 100,000 by factoring successive integers and updating all affected exponents. This calculation did not use the implementation's exception-only shortcut or its Legendre routine. The complete deficit map was empty through 421 and exactly `{211: 1}` from 422 through 100,000 at all 99,998 indices.
5. Exact rational addition independently reconfirmed the bad-prime witness at 3 and direct inspection reconfirmed all 21 cross-rank records and their first occurrence.

The selected primes were:

```text
211, 1009, 1013, 1019, 1031, 2531, 4219, 9283, 12659,
14347, 16879, 21943, 22787, 27851, 34603, 35447, 39667,
53171, 63299, 65831, 70051, 77647, 81023, 85243, 91151,
93683, 99833, 99877, 99881, 99901, 99907, 99923, 99929,
99961, 99971, 99989, 99991.
```

All these independent checks passed. They address the new count-sign, larger-rank, cancellation, and exponent-assembly risks without repeating the previous full E6 review.

## Lean verification and limitations

The following command succeeded:

```text
/workspace/scratch/9f13839eec98/lean-runtime/lean-4.24.0-linux/bin/lean lean/FactorialEllipticHeightBounds.lean
```

All seven declarations compiled and their `#print axioms` output contained only `propext`, `Classical.choice`, and/or `Quot.sound`; no `sorryAx` or custom mathematical axiom appeared:

- `doubling_height_multiplier`
- `positive_index_square_gap`
- `square_sum_cost_bound`
- `iterated_height_upper`
- `iterated_height_lower`
- `one_sided_height_separation`
- `uniform_quadratic_height_bounds`

The first lemma concerns the displayed homogeneous numerator. Its identification with the reduced numerator remains an external hypothesis supplied by the written mathematics. The other lemmas establish polynomial, finite-recurrence, or ordered-ring implications under explicit hypotheses. Neither the file nor the current report claims that these results formalize logarithms, infinite limits, canonical-height quadraticity, local lifting, the effective onset, or the CM argument. This scope is accurate.

## Findings and disposition

No material defect remains in the assigned computational or formal-source scope. Two missing plus signs seen in an early version of the surrounding E6.11 exposition were reported and corrected by the parent; they were documentation corrections outside the new implementation and did not affect the certificate. The current report's exact count table and its explicit reuse of the bad-prime witness remove the principal potential scope ambiguities.

### Concise review text

> Independent continuation code and formal-source review passed. The complete 100,000-prime-bound certificate reproduces byte for byte. The CM sign convention, integer Hasse/4 bound, independent Jacobian/factor-reduction and affine-BSGS rank algorithms, minimality checks, adaptive modular valuations, and cumulative cross-rank contributions were checked. Separate prime enumeration confirmed all 9,592 rows; direct point counts and affine arithmetic modulo p^4 passed at 37 targeted primes; independent incremental exponent assembly confirmed all 99,998 quotient values. Bad-prime denominator data explicitly reuse exact witnesses, including b3=2639802. Lean 4.24.0 compiled and audited all seven auxiliary lemmas with standard axioms only. The documented finite ranges and limited formal scope are accurate. No blocking findings remain.
