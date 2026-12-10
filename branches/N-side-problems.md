# N Side problems around factorials

Even powers near n!, one shift shared by two factorials, squares on both sides of n!, and
statistics of the solutions of n! = m² − t². Claim statuses are in [INDEX.md](../INDEX.md).
No claim here settles whether n! + 1 is a square again.

## N1 Even powers near n!

D_k(n) is the smallest |n! − m^k| over all integers m.

### N1.1 Two even powers are enough

Plain statement: for even k, an integer z ≥ 0 and any integers F, m: |F − m^k| is at least the smaller of F − z^k and (z+1)^k − F.

Proof idea: |m| is at most z or at least z+1, and an even power only sees |m|.

Lean: `Brocard.QuarticMinimum.even_bracket`.

### N1.2 Fourth powers at n = 7

Plain statement: for every integer m, |7! − m⁴| ≥ 944.

Proof idea: N1.1 with z = 8.

Lean: `Brocard.QuarticMinimum.factorial_seven_bound`.

### N1.3 Equality

Plain statement: for an integer m, |7! − m⁴| = 944 exactly when m = 8 or m = −8.

Proof idea: 7⁴ and 9⁴ are already too far.

Lean: `Brocard.QuarticMinimum.factorial_seven_equality`.

These three are about n = 7 only. The bounds for all n are on paper:

- N1.4–N1.6 (heuristic, scripts removed 2026-12-07), N1.7, N1.8 (computed): the finite
  ranges the proofs need.
- N1.9 (unreviewed): D4(n) > 11n²/9 for n ≥ 5, so the least D4(n)/n from n = 7 on is 944/7. A small
  shift is forced to be q² for one prime q near n/3 to 1.1n; then too many slopes would
  have a square norm modulo q. It uses the square-window bounds H1.11 and H1.12, which
  are unreviewed.
- N1.10 (unreviewed): the same for sixth powers, with cubic reciprocity. Together: for degrees
  divisible by 4 or 6 the only powers within n² of n! are 4! − 8 and 6! + 9. Its cube
  sieve below 10^8 is the computation M1.7.
- N1.11 (unreviewed): for every even degree from 4, the distance exceeds n²/9; the window up to n² is
  settled only through n = 100000.
- N1.12 (unreviewed): D4 and D6 exceed n⁴/81 from an unknown index on (published character-sum bounds).
- N1.13 (unreviewed): a nonsquare shift that makes n! + h a square has a large radical. The case
  h = 1 is a square shift, so it says nothing about Brocard's equation.
- N1.14 (unreviewed): assuming GRH, D_k(n) > exp(c·√n) for every fixed k ≥ 3.

## N2 One shift for two factorials

Here n + 1 = a^k, so the two factorials differ by a perfect k-th power factor, and we
ask for n! + p and (n+1)! + p to be k-th powers with the same p.

### N2.1 Gap between powers

Plain statement: for integers 0 ≤ u < v and any r: v^(r+1) − u^(r+1) ≥ v^r.

Proof idea: u^(r+1) ≤ u·v^r and u + 1 ≤ v.

Lean: `Brocard.RatioGap.gap_of_lt`.

### N2.2 Distinct powers are far apart

Plain statement: for distinct integers u, v ≥ 0: |u^(r+1) − v^(r+1)| ≥ max(u, v)^r.

Proof idea: N2.1 with the larger one as v.

Lean: `Brocard.RatioGap.separated_powers`.

### N2.3 Offsets scale or separate

Plain statement: let x, y, a ≥ 0, k = r+1, x^k = F + p and y^k = a^k·F + q. Then either y = ax and q = a^k·p, or |q − a^k·p| ≥ max(y, ax)^(k−1).

Proof idea: y^k − (ax)^k = q − a^k·p; apply N2.2.

Lean: `Brocard.RatioGap.offset_dichotomy`.

### N2.4 A shared square shift factors

Plain statement: for integers with x² = F + p and y² = a²F + p: (ax − y)(ax + y) = (a² − 1)·p.

Proof idea: expand a²x² − y².

Lean: `Brocard.RatioGap.square_factorization`.

### N2.5 Its size

Plain statement: if also a ≥ 2, x, y ≥ 0 and p ≠ 0, then ax + y ≤ (a² − 1)·|p|.

Proof idea: the factor ax − y in N2.4 is a nonzero integer.

Lean: `Brocard.RatioGap.square_size`.

### N2.6 Cutoff for a common shift

Plain statement: let k ≥ 2, N ≥ 2, a^k = N + 1, a, x ≥ 0, y ≥ 1, p ≠ 0, x^k = F + p and y^k = (N+1)·F + p. Then F < N·p².

Proof idea: N2.3 forces y^(k−1) ≤ N·|p|, and y^k ≤ y^(2(k−1)).

Lean: `Brocard.RatioGap.common_shift_cutoff`.

### N2.7 Cutoff for two factorials

Plain statement: let k ≥ 2, j ≥ 1, a^k = j + 2 and p ≠ 0. If (j+1)! + p and (j+2)! + p are both k-th powers of integers, then j! < p².

Proof idea: N2.6 with N = j+1 when (j+1)! + p ≥ 0; otherwise |p| is already larger than (j+1)!.

Lean: `Brocard.RatioGap.factorial_pair_cutoff`.

### N2.8 No cubes at 8! − 7!

Plain statement: no integers x, y satisfy y³ − x³ = 35280.

Proof idea: u = y − x and v = y + x lie in a small box, which the kernel checks.

Lean: `Brocard.RatioGap.no_seventh_cube_difference`.

### N2.9 The least shared shifts

Plain statement: in the setting of N2.7 with a ≥ 2: if 0 < |p| ≤ 11664 then n = j + 1 = 8, k = 2, a = 3 and p is −10044 or 11664.

Proof idea: N2.7 gives j < 12; the remaining three pairs are settled by a square test modulo 4, by N2.8 and by a finite table.

Lean: `Brocard.RatioGap.least_shared_shifts`.

### N2.10 Both occur

Plain statement: 8! − 10044 = 174², 9! − 10044 = 594², 8! + 11664 = 228², 9! + 11664 = 612².

Proof idea: arithmetic.

Lean: `Brocard.RatioGap.least_witnesses`.

- N2.11 (heuristic, scripts removed 2026-12-07): all 137 shared shifts with |p| ≤ 10^12,
  by two enumerations.
- N2.12 (unreviewed): for any two factorials whose ratio is a k-th power, the indices are adjacent.
  This is the Erdős–Selfridge theorem, whose source has not been read here.

## N3 Squares on both sides of n!

A bracket is x² = n! − a·t and y² = n! + b·t with coprime weights a, b, t > 0 and x, y > 0 (brackets with x = 0 also exist at
small n and are not counted).

### N3.1 A bracket lies on a conic

Plain statement: for rationals with x² = F − a·t and y² = F + b·t: b·x² + a·y² = (a+b)·F.

Proof idea: eliminate t.

Lean: `Brocard.NormRay.weighted_identity`.

### N3.2 And back

Plain statement: for rationals with a ≠ 0: some t gives x² = F − a·t and y² = F + b·t exactly when b·x² + a·y² = (a+b)·F.

Proof idea: take t = (F − x²)/a.

Lean: `Brocard.NormRay.bracket_iff_conic`.

### N3.3 The conic is a norm equation

Plain statement: for rationals with a + b ≠ 0, u ≠ 0 and a·b = d·u²: b·x² + a·y² = (a+b)·F has a rational solution exactly when X² + d·Y² = F has one.

Proof idea: two explicit linear changes of variables.

Lean: `Brocard.NormRay.conic_iff_quadratic_norm`.

### N3.4 Equal distances

Plain statement: x² + y² = 2F is solvable in rationals exactly when F is a sum of two rational squares.

Proof idea: N3.3 with a = b = 1.

Lean: `Brocard.NormRay.rational_midpoint_iff`.

- N3.5 (heuristic, scripts removed 2026-12-07): all brackets with a, b ≤ 12 at the indices
  below 1000 that pass the inert-prime test, by two representation algorithms, plus the
  covering intervals.
- N3.6 (unreviewed): so that list is complete, given the prime-count bound of Bennett et al. above
  100Q² (not read here). N3.7: only 12² and 36² are equidistant from a factorial.
- N3.8 (heuristic, scripts removed 2026-12-07): the least imaginary quadratic field in
  which n! is a norm, n ≤ 100.
- N3.9, N3.10 (unreviewed): its size, unconditionally and under GRH.
- G19: the field cannot tell weights 1:2 from 2:1, though only one has integer brackets
  in the computed range.

## N4 Statistics of the solutions

- N4.1 (computed): complete gcd spectra through n = 30, the small-gcd table
  through n = 5000, and the quadratic table through n = 1000 have reproducible
  independent checks. The large ranges compare exact counts, not every representation.
- N4.2–N4.3 (derived): an elementary proof of the g ≤ n table and its exact
  small-gcd probability. N4.8–N4.12 (derived): the complete gcd formula, local
  moment product, sharp quadratic range g ≤ n²/25, uniform smooth-number
  comparison, and Dickman profile for every fixed polynomial gcd window.
  [Definitions, proofs and evidence](N4-factorial-gcd-spectrum.md).
- N4.13: Lean checks the auxiliary scalar inequality.
- N4.4, N4.14–N4.16 (heuristic, written proofs awaiting independent referee):
  joint limit of logarithmic shift size and gcd, negative mixed covariance,
  positive analytic signed density, and an independent conditional sign law
  in small-gcd windows. N4.17 (computed): exact local moments and all
  gcd/ratio records through n=24. N4.18: Lean checks the scalar weight-loss inequality.
  [Joint-law continuation](N4-factorial-gcd-joint-law.md). Neither the count
  nor the limit results decide whether t = 1 occurs.
- N4.19–N4.20 and N4.22 (heuristic; written proofs awaiting independent
  review): signed 2-adic depth of odd full-block products, two exact
  meet-in-the-middle algorithms, and size-sensitive gcd-adaptive gap
  exclusion. N4.21 (computed): depth strictly below the available
  modulus exponent for every n=9..180. N4.23 (computed): 1,056
  matching residue queries through n=70, giving all-gcd exclusion
  windows. N4.24: Lean checks the scalar target bound.
  [Dyadic-gap continuation](N4-dyadic-gap-certificates.md).
- N4.25–N4.28 (heuristic; written proofs awaiting independent review):
  sign-preserving character-affine decomposition, local digit criterion,
  reduced dyadic MITM and signed size-family endpoints. N4.29 (computed):
  dual scan through 1200 leaves only 4, 5, 7 after the size filter; N4.30
  gives a Lean-checked factor size bound. The finite projected-rank observation
  is not an asymptotic theorem.
  [Character-dyadic continuation](N4-character-dyadic-certificates.md).
- N4.31–N4.33 (heuristic; written proofs awaiting independent review):
  signed higher-order character equations, recursive binary lifting and a
  free-column capacity bound at every fixed precision. N4.34 (computed):
  two exact paths through n=2000 leave only 4, 5, 7 after full dyadic checks;
  at most two simultaneous cores in the combined lift. Lean checks multiplier cancellation in N4.35. [Character-lifting continuation](N4-character-lifting.md).
- N4.36–N4.39 (heuristic; written proofs awaiting independent review):
  reciprocity rank and kernel projection, small-conductor terminal-row
  obstruction, two-way CRT reconstruction and eventual fixed-block modulus
  dominance. N4.40 (computed): dual scan through 3000, 3378 signed cores;
  only the trivial congruence candidate survives at every n=8..3000.
  Lean checks the small-side inequality in N4.41. [Structural continuation](N4-structural-character-crt.md).
  [Final research record](../docs/research-N4-final-2026-12-10.md).
- N4.42–N4.44 (heuristic; written proofs awaiting independent review):
  uniform terminal-prime signatures in moving power-of-two progressions,
  conductor separation across both signs and at subsequent lifts, refined
  self-orthogonal code constraints, and fixed-depth prefix modulus dominance.
  [Structural supplement](N4-terminal-signature-supplement.md).
- N4.5 (unreviewed): which powers of n! are hypotenuses squared.
- N4.6 (heuristic, scripts removed 2026-12-07), N4.7: for a random point on x² + y² =
  (n!)², the direction and the size of the reduced triangle become independent.
