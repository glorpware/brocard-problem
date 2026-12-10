# R What is special about the shift 1

Three models of n! + 1 = m²: the product of four consecutive integers, the least root that
passes the divisibility, and balanced factorizations of n!/4. Claim statuses are in
[INDEX.md](../INDEX.md). None of them excludes a further solution.

[R4.6–R4.9: exact block capacity and necessary support in each factor](R-factor-support.md)
give unconditional restrictions for the balanced-factor model, including a finite
table checked by two methods.

## R1 Four consecutive factors

The three known solutions come from one identity.

### R1.1 The identity

Plain statement: for every natural t: t(t+1)(t+2)(t+3) + 1 = (t² + 3t + 1)².

Proof idea: pair the outer and the inner factors.

Lean: `Brocard.Quartet.four_consecutive`. With t = 1, 2, 7 it gives 4!, 5! and 7!.

### R1.2 Testing membership

Plain statement: an integer m ≥ 2 equals t² + 3t + 1 for some t > 0 exactly when 4m + 5 is a square.

Proof idea: 4(t² + 3t + 1) + 5 = (2t + 3)²; conversely a square root of 4m + 5 is odd, so
it is 2t + 3.

Lean: `Brocard.Quartet.root_iff_square`.

### R1.3 Distant signs agree

Plain statement: if an integer polynomial takes values in {1, −1} at integers a and b with b ≥ a + 3, the two values are equal.

Proof idea: b − a divides the difference of the values.

Lean: `Brocard.Quartet.distant_signs`.

### R1.4 A root off the family

Plain statement: for F ≥ 3 and m = 1 + F²: F divides m² − 1, and 4m + 5 is not a square.

Proof idea: for F ≥ 3, 4m + 5 = 4F² + 9 lies strictly between the consecutive squares
(2F)² and (2F+1)².

Lean: `Brocard.Quartet.modular_impostor`.

### R1.5 Difference from a square

Plain statement: for integers with e² = 1: a² + 2am + 1 − (a + e)² = 2a(m − e).

Proof idea: expand.

Lean: `Brocard.Quartet.probe_difference`.

### R1.6 Second difference

Plain statement: the values a² + 2am + 1 at a, a+1, a+2 have second difference 2.

Proof idea: expand.

Lean: `Brocard.Quartet.probe_second_difference`.

- R1.7 (heuristic, scripts removed 2026-12-07), R1.8 (unreviewed): for n ≥ 4, modulo n!
  every admissible root comes from the family, so the divisibility tests cannot tell
  members from non-members.
- R1.10 (unreviewed): a whole run of related values (n ≥ 24) holds at every prime up to n.
- R1.11 (unreviewed): only products of 2 (adding 1/4) or 4 (adding 1) consecutive numbers
  give such polynomial identities.
- R1.12 (unreviewed): a new solution inside the family would have t above 10^3000 (Habsieger's bound,
  source not read).

### R1.9 Local tests cannot see the four-factor family

Plain statement: for every n ≥ 9 and every integer m with n! dividing m² − 1,
the integer 4m + 5 is a square in Z_p for every prime p ≤ n, equivalently
modulo every positive power of each such prime. The least eventual cutoff is 9.

Proof idea: the primitive affine probe has endpoint squares 9 and 1. R1.16
shows that its only exceptional odd prime is 3, requiring v₃(n!) ≥ 3;
this first holds at n = 9. The dyadic condition holds for every odd m.
At n = 8, m = 40321 is admissible but 4m + 5 ≡ 18 modulo 27 is not a square.
The written proof passed independent AI review.
[Full classification, proof and evidence](R-polynomial-local-blindness.md)

## R2 The least multiplier and exact exponents

U(n) = (R² − 1)/n! for the least R ≥ 2 with n! dividing R² − 1. A solution is U(n) = 1.

### R2.1 The cofactor gap

Plain statement: a positive Q coprime to n! is either 1 or at least the first prime above n.

Proof idea: its smallest prime factor exceeds n.

Lean: `Brocard.ExactMultiplier.gap`.

### R2.2 Brown or far

Plain statement: if m² = n!·Q + 1 with Q > 0 coprime to n!, then n! + 1 = m², or m² is at least p₊·n! + 1, where p₊ is the first prime above n.

Proof idea: R2.1.

Lean: `Brocard.ExactMultiplier.exact_square_gap`.

### R2.3 Small cofactor means solution

Plain statement: if m² − 1 = n!·Q with Q > 0 coprime to n!: Q ≤ n implies n! + 1 = m², and Q > 1 implies m² ≥ 1 + (n+1)·n!.

Proof idea: R2.1.

Lean: `Brocard.ExactMultiplier.exact_square_sub`.

### R2.4 A coprime cofactor always exists

Plain statement: for every n ≥ 4 there are m ≥ 2 and Q > 1, coprime to n!, with m² = n!·Q + 1.

Proof idea: take m = n!/2 + 1.

Lean: `Brocard.ExactMultiplier.factorial_impostor`.

### R2.5 The gap is attained

Plain statement: 71² = 7·6! + 1, 7 is coprime to 6!, and 7 is the first prime above 6.

Proof idea: arithmetic.

Lean: `Brocard.ExactMultiplier.sharp_at_six`.

- R2.6 (heuristic, scripts removed 2026-12-07): the least roots at 123 indices up to 150.
- R2.7 (unreviewed): the conjecture is the same as saying that the least root with exact exponents is
  never small from n = 8 on. This restates the problem; it does not bring it closer.
- R2.8 (unreviewed): random admissible roots have independent geometric excess exponents.
- R2.9, R2.10 (unreviewed): the least root is usually much larger than √(n!) (abc; counting theorem).

## R3 Lifting roots

Write m = 2x + 1 and M = n!/4, so the equation is x(x+1) = M. J(M) is the quotient
r(r+1)/M for the least positive r with M dividing r(r+1).

### R3.1 The least root detects a hit

Plain statement: for M > 0: x(x+1) = M has a solution exactly when J(M) = 1.

Proof idea: a solution is a root, and no smaller root can give a positive multiple below M.

Lean: `Brocard.RootTransport.hit_iff_height_one`.

### R3.2 A window

Plain statement: for M > 0: x(x+1) = M has a solution exactly when the least root r has r(r+1) < 2M.

Proof idea: J(M) is a positive integer.

Lean: `Brocard.RootTransport.hit_iff_first_window`.

### R3.3 Brown in these terms

Plain statement: for n ≥ 2 and n! = 4M with M > 0: n! + 1 is a square exactly when J(M) = 1.

Proof idea: the substitution m = 2x + 1 and R3.1.

Lean: `Brocard.RootTransport.brown_iff_height_one`.

### R3.4 One root excludes many targets

Plain statement: let M > 0 and Y < r(r+1) for its least root r. Then no positive multiple T ≤ Y of M has the form x(x+1).

Proof idea: such an x would be a smaller root.

Lean: `Brocard.RootTransport.exclude_multiples`.

### R3.5 Survival

Plain statement: if M > 0 and x(x+1) = M·j, then M·a divides x(x+1) exactly when a divides j.

Proof idea: cancel M.

Lean: `Brocard.RootTransport.survival_iff`.

### R3.6 Monotone

Plain statement: for M, a > 0 the least root at M·a is at least that at M.

Proof idea: a root modulo M·a is one modulo M.

Lean: `Brocard.RootTransport.first_mono`.

### R3.7 Plateaus

Plain statement: for M, a > 0: the least root at M·a equals that at M exactly when a divides J(M).

Proof idea: R3.5 and R3.6.

Lean: `Brocard.RootTransport.plateau_iff`.

### R3.8 Quotient on a plateau

Plain statement: for M, a > 0 with a dividing J(M): a·J(M·a) = J(M).

Proof idea: same root, larger modulus.

Lean: `Brocard.RootTransport.plateau_height`.

### R3.9 A nonzero digit is large

Plain statement: for M, t > 0, a ≤ M and y = x + t·M: M·a < y(y+1).

Proof idea: y ≥ M.

Lean: `Brocard.RootTransport.nonzero_lift_delay`.

### R3.10 The anchor

Plain statement: for 0 < a ≤ M: x(x+1) = M·a has a solution exactly when some 0 < x < M has M dividing x(x+1) with quotient a.

Proof idea: a solution must be below M.

Lean: `Brocard.RootTransport.anchor_iff`.

### R3.11 Digit identity

Plain statement: if x(x+1) = M·j then (x + tM)(x + tM + 1) = M·(j + (2x+1)t + M·t²).

Proof idea: expand.

Lean: `Brocard.RootTransport.digit_identity`.

### R3.12 One digit at old primes

Plain statement: in a commutative ring with x(x+1) = 0: j + (2x+1)t = 0 exactly when t = −j(2x+1).

Proof idea: 2x + 1 is its own inverse there.

Lean: `Brocard.RootTransport.old_digit`.

### R3.13 Two digits at a new prime

Plain statement: in an integral domain with 4M = −1: (x + tM)(x + tM + 1) = 0 exactly when t = 4x or t = 4(x+1).

Proof idea: one of the two factors vanishes.

Lean: `Brocard.RootTransport.new_prime_digits`.

### R3.14 The two digits differ

Plain statement: for a prime p ≥ 5 and any x modulo p: 4x ≠ 4(x+1).

Proof idea: 4 is not 0 modulo p.

Lean: `Brocard.RootTransport.distinct_prime_digits`.

### R3.15 Wilson at the new prime

Plain statement: if p is prime and (p−1)! = 4M, then 4M = −1 modulo p.

Proof idea: Wilson's theorem.

Lean: `Brocard.RootTransport.wilson_relation`.

### R3.16 Composite steps

Plain statement: a composite N ≥ 9 divides (N−1)!/4.

Proof idea: show that 4N divides (N−1)! by placing the factors of N, with a spare 4,
inside the factorial; small cases directly.

Lean: `Brocard.RootTransport.composite_step`.

- R3.17 (computed, reproduced and extended): every size-admissible nonsolution
  candidate dies within four steps through target 137. The first failure is
  target 138, with anchor 80 and death at 85. The explicit witness has its own
  Lean statement. [Definitions, proofs and evidence](R-factorial-root-transport.md)
- R3.18 (unreviewed): where the anchor lies, and what abc would imply.

## R4 Balanced splits

Each prime power of n!/4 goes to u or to v; a solution is a split with |v − u| = 1.

- R4.1, R4.2 (heuristic, scripts removed 2026-12-07): exact counts of nearly balanced
  splits up to n = 150.
- R4.3 (unreviewed): a local limit law down to widths exp(−(log n)^b), b < 3/2.
- R4.4 (unreviewed): the primes up to about 1.08·√n can be placed freely in a balanced split.
- R4.5 (unreviewed): which log-ratios are hit infinitely often; 0 is the open case.
- The limiting share 0.239 of splits with the blocks of 2 and 3 together (given balance)
  is a floating-point estimate, not a certified value.
- G22: all of this stays far above the width that one unit of gap needs.

[Least roots of factorial prime-power prefixes](R-prime-prefix-roots.md)


The separate [I4 study](I4-random-coprime-splits.md) now proves the positive
analytic limit law, an exact coupling error asymptotic, and a local law for
positive widths w_n→0 with log(n)/√n=o(w_n). It also proves a discrete
obstruction at the gap scale and reproduces finite counts only for 4≤n≤64.
This covers the fixed 0<b<1 part of R4.3 for the normalized variable; it does
not verify its full b<3/2 range, R4.4–R4.5, the older range to 150, or the
numerical share 0.239. Those claims retain their existing statuses.
