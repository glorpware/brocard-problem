# Independent mathematical review: R1.13–R1.16

- Date: 2026-12-09.
- Reviewer: OpenAI ChatGPT subagent `scout_analytic`, acting separately from
  the drafting subagent `scout_arithmetic`.
- Disposition: **passed**, for the written statements and proofs identified
  below. This is an AI review, not a human review or a Lean verification.
- Reviewed file: `branches/R-polynomial-local-blindness.md`.
- SHA-256 of the complete draft reviewed:
  `cc9d03852f1c97df4e15f621cbe434034664bc8643eba9f61af264721f1090fa`.
- Scope: R1.13, including its constructive normal form and congruence
  corollary; R1.14; R1.15; and all five parts of R1.16.
- The integrated R1.9 statement in `branches/R-unit-shift-models.md` was
  also checked as the all-integer `4X + 5` corollary of R1.16.
- Excluded from this mathematical review: any subsequent computation record
  R1.17, claims of computational range, or compilation of the Lean source.

## Statement and quantifier audit

The property being classified quantifies over every sufficiently large
nonnegative factorial index, every integer candidate at least 2 satisfying
`n! | m² − 1`, and every prime at most the index. A local square means a
square in the complete ring `Z_p`, equivalently solvability modulo every
positive power of that prime. Replacing this by a test modulo the prime
alone would invalidate the stated multiplicity criterion. The draft makes
the stronger meaning explicit.

The polynomial is fixed before the eventual cutoff is chosen. The cutoff
can depend on its endpoint coefficients. The result consequently does not
assert a common cutoff for an unbounded family of polynomials depending on
the factorial index. The finite-family extension retains this order of
quantifiers.

The zero polynomial is treated separately. For a nonzero polynomial,
successive division by the monic factor `X − s` supplies an integral
stripped polynomial with nonzero endpoint coefficient; valuations of that
coefficient are therefore finite. This prevents both undefined square
roots and the incorrect treatment of a simple endpoint zero as harmless.

## Proof audit

### R1.13: classification and normal form

The equivalence follows from the sufficient theorem and the constructive
failure theorem, with no assumption of an actual Brocard solution. The
condition on the first nonzero coefficient is a positive *integer* square.
The converse correctly handles a negative square coefficient using its
2-adic unit, so omission of the real place does not create a gap in this
classification.

After stripping both even endpoint factors, the remaining endpoint values
are positive integer squares: the stripped factors contribute only even
powers of 2. Their positive roots have the same parity, since the two
integer polynomial values are congruent modulo 2. Thus the proposed affine
interpolant has integer coefficients. The difference from its square is
divisible by `X² − 1` in `Z[X]`. This does not require the factors
`X − 1` and `X + 1` to be comaximal in `Z[X]`: divide by one monic factor,
evaluate the quotient at the other root, and use that `Z` has no zero
divisors before dividing by the second factor.

The requirement that both interpolated roots be nonzero is necessary and
is stated. In particular, `X² − 1` cannot be admitted by choosing a zero
interpolant. Evaluation of the normal form proves the claimed square
congruence modulo `n!` at every index, without the eventual cutoff. The
draft correctly separates this weaker finite-modulus assertion from the
all-prime-powers assertion.

### R1.14: effective sufficiency

The notation uses `c_s = a_s²` with positive integer `a_s`. Therefore the
factor 2 in the thresholds `2 v_p(a_s)` is correct. If the notation had
instead used `a_s` for the coefficient itself, the same displayed bounds
would have been unnecessarily strong; the draft avoids this ambiguity.

At an odd prime, only one of the two factors `m − 1, m + 1` can be
divisible by the prime, so its full factorial valuation belongs to one
endpoint distance. At 2, one loses one valuation because exactly one
factor has valuation 1. The threshold includes this loss and the three
binary digits required to stabilize an odd square unit modulo 8.

The polynomial difference is divisible by the input difference. After
removing `p^(2 v_p(a_s))`, the remaining value is congruent to a nonzero
square modulo an odd prime, or to an odd square modulo 8. It is therefore
nonzero and locally square. Multiplication by the even endpoint power
preserves the property. The separately excluded integer inputs `±1` also
satisfy the sufficient conclusion, as claimed.

The exceptional-prime list is finite, includes primes not yet below a
proposed starting index, and uses nondecreasing factorial valuations.
Consequently its first simultaneous satisfaction is a genuine tail
cutoff. The elementary upper bound follows from `v_p(n!) ≥ floor(n/p)`.
No assertion of optimality is made for this general cutoff.

### R1.15: constructive necessity

For each fixed index, the witness sequence is integral and its distance
from the chosen sign has valuation exactly the prescribed integer `k`.
It satisfies the full factorial congruence, not merely its component at
the obstructing prime. Its terms become arbitrarily large and positive.

Once `k` exceeds the coefficient valuation, the stripped factor has that
same valuation. If the endpoint order is odd, parity of `k` forces an
odd total valuation. If that order is even and the coefficient has an odd
prime valuation, the parity obstruction persists. If all prime valuations
are even but the coefficient is negative, its normalized 2-adic unit is
7 modulo 8; multiplication by an even power changes it by an odd square,
which is 1 modulo 8. These cases exhaust every nonzero integer coefficient
that is not a positive square. The finite witness moduli exceed the
valuation by the requisite one or three digits.

### R1.16: affine probes and extensions

The affine parameterization follows by solving its two nonzero endpoint
square equations. Primitivity forces the endpoint roots to be odd and
coprime; for odd roots the converse follows because the intercept is odd
and every common odd prime would divide both roots.

In the primitive case the slope is divisible by 4, so an admissible odd
input gives a value congruent to 1 modulo 8 at every index at least 2.
At an odd exceptional prime, coprimality of the roots makes the slope a
unit. The sufficient valuation bound is then sharp: the displayed linear
congruence is solvable because its right side is divisible by exactly the
required common power and its remaining coefficient is invertible. It
forces the probe value to have odd valuation while preserving the whole
factorial congruence.

The condition `p ≤ n` is essential for the exact single-index criterion.
A new exceptional prime can make that property fail after it initially
holds. The proof of the least eventual cutoff is valid because a prime
attaining the maximum is already present at the preceding index, where
the required valuation has not yet been reached.

The added all-integer sufficient conclusion is valid: none of the
valuation arguments uses the sign or size of the input. The trivial
endpoints are checked separately. For the dyadic shortcut, reduction of
the polynomial modulo `X² − 1` gives a linear remainder whose slope is
divisible by 4 when both endpoint values are odd squares. Every odd
integer input therefore gives 1 modulo 8. In the stated special family
`1 + (X² − 1)Q`, the value is also 1 modulo every relevant odd prime.
Consequently that family passes all the local tests at every index at
least 2, with no exceptional starting range. This refinement is included
in the review disposition.

For finite families, the Chinese remainder theorem combines the roots
for each individual probe separately. The draft correctly does not claim
compatibility with additional relations between different chosen roots.
For rational probes with nonzero denominator polynomial, multiplying by
its square preserves every `Q_p` square class. The infinitely many
constructive counterexamples avoid its finitely many integer zeros. The
case of an identically zero numerator is included by the zero-polynomial
case of the classification.

## Boundary and counterexample checks

The following cases were checked independently of the drafting agent.

- A constant positive square and the zero polynomial pass; a constant
  negative square fails at 2.
- `(X − 1)²` passes and `X − 1` fails, demonstrating the need for the
  vanishing-order condition.
- `X² − 1` is zero modulo `n!` at every admissible input but fails the
  stronger classification.
- `(X − 1)²(4X + 5)` has the required even orders and positive-square
  stripped coefficients.
- For `4X + 5`, the exact cutoff is 9. At `n = 8`, `m = 40321` is
  admissible and `4m + 5 = 161289 ≡ 18 (mod 27)`, a nonsquare residue.
- The constructive affine formula independently produced `m = 80641`
  at `n = 8`, with `4m + 5 ≡ 27 (mod 81)`, and `m = 52251091201`
  at `n = 11`, with `60m + 61 ≡ 1331 (mod 14641)`. Both inputs satisfy
  their full factorial congruences and both displayed residues have odd
  valuation. These isolated arithmetic checks are review aids, not a
  separate claim of a large computational range.

## Sources and formalization boundary

The reviewer opened the primary source independently:
[Keith Conrad, Hensel's Lemma](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf),
Example 2.9 on page 4 and Theorem 4.5 on page 7. These give the unit-square
criteria used in the proof. No attribution of the complete classification
to that source is made.

The reviewer also inspected the pinned Mathlib v4.24.0 files
[Polynomial/Div.lean](https://github.com/leanprover-community/mathlib4/blob/v4.24.0/Mathlib/Algebra/Polynomial/Div.lean)
and
[Padics/Hensel.lean](https://github.com/leanprover-community/mathlib4/blob/v4.24.0/Mathlib/NumberTheory/Padics/Hensel.lean).
The existing declarations `Polynomial.sub_dvd_eval_sub`,
`padic_polynomial_dist`, and `hensels_lemma` provide relevant formalization
inputs. The auxiliary source `lean/PolynomialLocalBlindness.lean` does not
state or prove the complete p-adic classification. Its separate build and
axiom-audit outcome must not be substituted for a verification of
R1.13–R1.16.

The final offline auxiliary build was attempted with Lean 4.24.0 and the
exact pinned Mathlib source commit
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. It exited with status 1 at the
first import: `unknown module prefix 'Mathlib'`. The required compiled
Mathlib modules were unavailable after dependency-cache setup stopped
following workspace disk exhaustion. No helper declaration was verified
and no axiom report was produced. The
[command and output](R1-lean-auxiliary-build.txt) record this unsuccessful
attempt. The complete written proofs retain their independent review;
the auxiliary Lean source remains a draft.

## Consequence and limitation

The proof establishes a complete classification of the stated universal
local property. A passing polynomial adds no exclusion through any prime
power supported on primes at most the factorial index once its cutoff
has been reached. A failing polynomial excludes some congruence
candidates. Neither assertion determines whether an actual Brown pair
exists: the constructive counterexamples generally lie far above the
factorial square root, and the requirement that a probe be an integer
square is not itself proved necessary for Brocard solutions. The draft
states these limitations explicitly. No unproved prime-distribution
result, numerical abc constant, or stronger conjecture is used.
