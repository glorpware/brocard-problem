# H Variants, bounds and simpler equations

Related problems that change one ingredient of n! + 1 = m². Claim statuses are in
[INDEX.md](../INDEX.md).

[H5.7: prime-exponent bounds and the 10-free classification](H-bounded-exponents.md)
uses the published search through one billion and an explicit prime-product bound.

## H1 Squares near n!

Here A = x² − n! is the offset of a square from the factorial. A = 1 is the open problem;
changing A to a number that is not a square gives something that can be solved.

### H1.1 Prime test

Plain statement: if x² = n! + A and p ≤ n is prime, then A is a square modulo p.

Proof idea: p divides n!, so x² ≡ A.

Lean: `Brocard.FactorialWindow.offset_square_mod`.

### H1.2 Cancelling a square

Plain statement: if x² = b·n! + d·t² with t ≥ 1, 3t ≤ n and p ≤ n prime, then d is a square
modulo p.

Proof idea: t²·p divides n!, so t divides x and t² cancels.

Lean: `Brocard.FactorialWindow.kernel_square_mod_multiple`.

### H1.3 Distinct fractions

Plain statement: if reduced fractions a/b and c/e have all entries at most m, m² < D and a·e ≡ c·b
(mod D), then they are equal.

Proof idea: both products are below D, so the congruence is an equality.

Lean: `Brocard.FactorialWindow.reduced_box_injective`.

### H1.4 Square offsets normalize

Plain statement: if n ≥ 6, 1 ≤ t ≤ n and n! + t² = x², then x = t·y with n! = t²(y² − 1).

Proof idea: show t² divides n!, by cases on whether t is small, prime or composite.

Lean: `Brocard.FactorialWindow.normalize_quadratic_window`.

### H1.5 The base window

Plain statement: among integers −36 … 36, those that are squares modulo 16, 9 and 5 are exactly
0, 1, 4, 9, 16, 25, 36.

Proof idea: the kernel checks all 73 values.

Lean: `Brocard.FactorialWindow.six_local_table`.

### H1.9 The point at n = 10

Plain statement: 130109² + 119 is divisible by 10!, while 10! − 119 lies strictly between
1904² and 1905².

Proof idea: direct evaluation.

Lean: `Brocard.SharpBoundary.ten_actual_bracket`. The
congruence is `ten_local_endpoint` in the same file.

### H1.14 No better constant

Plain statement: if c·n² ≤ n! − ⌊√n!⌋² for every n ≥ 6, then c ≤ 11/9.

Proof idea: at n = 6 the right side is 44 = (11/9)·36.

Lean: `Brocard.SharpBoundary.coefficient_ceiling`.

### H1.15 The upper point

Plain statement: 6! + 5·6² = 30², and 180 is not a square.

Proof idea: direct evaluation.

Lean: `Brocard.SharpBoundary.six_upper`.

### H1.16 The counting step

Plain statement: no natural numbers h, D and count satisfy h ≥ 2048, 8h² ≤ 15·count +
285h, 2·count ≤ D and D < (h+1)². That count is a number of fractions in a character's
kernel, with D its modulus, is not part of the Lean statement.

Proof idea: they force a quadratic in h to be negative.

Lean: `Brocard.SharpBoundary.box_contradiction`.

### H1.17 Search limit

Plain statement: if den > 0 and den·n² ≤ num·A holds whenever n ≥ 6, then n ≤ max(5,
⌊√(⌊num·A/den⌋)⌋).

Proof idea: take square roots.

Lean: `Brocard.SharpBoundary.index_cap`.

### H1.6–H1.19: the bounds themselves

- H1.6 (heuristic): for n ≥ 6 the only squares modulo n! between −n² and n² are the
  squares. Proof on paper: a nonsquare would give a quadratic character equal to 1 on all
  primes up to n, whose kernel would be too large (H1.3); small n by certificates.
- H1.8 (heuristic): the best constant for that window is 119/100, attained at n = 10.
- H1.11 (heuristic): n! − ⌊√n!⌋² ≥ 11n²/9, equality at 6! − 26² = 44.
- H1.12 (heuristic): a nonsquare x² − n! > 0 is at least 5n², equality at 30² − 6! = 180.
  The middle range relies on Sorenson's pseudosquare table, not rerun here.
- H1.7, H1.10, H1.13 (heuristic, scripts removed 2026-12-07): the three statements above
  hold for 6 ≤ n ≤ 2047.
- H1.18 (heuristic, source not read): for large n a nonsquare offset has size at least
  n^(4√e − δ), about n^6.59.
- H1.19 (heuristic, scripts removed 2026-12-07): among the 9,930 nonsquare A with |A| ≤
  5000, n! + A = x² has no solution for 9,430, one for 469, two for 29 and three for A =
  505 and 2529. The second method needs no unproved bound: an odd prime p with A a
  nonsquare mod p gives n < p (H1.1), and p ≤ 43 always suffices here.

## H2 Square offsets and factor pairs

For n ≥ 4, n! + t² = x² means n!/4 = u·v with t = v − u. Brocard asks for t = 1.
K(n) is the least such t; K*(n) is the least with u, v coprime.

### H2.1 Offsets are factor differences

Plain statement: for H > 0: 4H + t² = m² exactly when H = u·v with 0 < u ≤ v, v = u + t and
m = u + v.

Proof idea: m and t have the same parity; take u = (m − t)/2.

Lean: `Brocard.DivisorGap.offset_iff_factors`.

### H2.2 A balanced pair

Plain statement: for n ≥ 7 there is t > 0 with n! + t² a square and 4n(n−1)·t² ≤ n!.

Proof idea: induct in steps of two, giving the larger new factor to the smaller side.

Lean: `Brocard.DivisorGap.explicit_offset_bound`.

### H2.3 Lifting

Plain statement: if F + t² = m², q²F + s² = M², s ≤ q·t and (q·t)² < 2qm − 1, then M = q·m and
s = q·t.

Proof idea: consecutive squares near q·m are too far apart for another one.

Lean: `Brocard.DivisorGap.isolated_lift`.

### H2.4–H2.7

- H2.4 (heuristic): for q ≥ 3 at least one of K(q² − 1), K(q²) is at least q.
- H2.5 (heuristic, source not read): K(n)/√n! tends to 0 faster than any power of n.
- H2.6 (heuristic): K*(n) is at most √n!/n^b for any fixed b. So relative closeness of
  coprime factors cannot decide Brocard, which needs an absolute difference of 1 (G11).
- H2.7 (heuristic: one search, brute force only to n = 24): at n = 10, K = 15 and
  K* = 1033.

## H3 Fixed length, varying start

P_k(a) = a(a+1)…(a+k−1). Brocard is a = 1 with k varying.

### H3.1 Length 2

Plain statement: for a ≥ 1, a² < a(a+1) + 1 < (a+1)², so it is never a square.

Proof idea: expand.

Lean: `Brocard.Windows.two_bracket`.

### H3.2 Length 4

Plain statement: P_4(a) + 1 = (a² + 3a + 1)² for every a.

Proof idea: expand.

Lean: `Brocard.Windows.four_identity`.

### H3.3 Length 6

Plain statement: for a ≥ 1, P_6(a) + 1 = y² exactly when a = 2 and y = 71.

Proof idea: for a ≥ 22 two consecutive squares surround 256·(P_6(a)+1); smaller a are checked.

Lean: `Brocard.Windows.six_classification`.

### H3.4 Length 8

Plain statement: for a ≥ 1, P_8(a) + 1 is never a square.

Proof idea: an exact identity places the next square above P_8(a) too far away; a ≤ 3 checked.

Lean: `Brocard.Windows.eight_no_solution`.

### H3.5–H3.6 (heuristic)

- H3.5 (unreviewed): length 3 has exactly a = 2, 4, 55 (55·56·57 + 1 = 419²), from a curve database.
- H3.6 (unreviewed): for each k ≥ 5 there are only finitely many starts (Faltings).

The even-length work is continued in
[H3 certified even products](H-even-products.md). H3.7 (derived) has a refereed
elementary proof of the stronger uniform bound a < 2^(5k) k^(k+1). H3.8
(computed) excludes k = 10, 12, 14, 16, 20, 24, 28, 32: beyond an explicit
cutoff by a refereed written proof, and below it by a finite computation with
two independent programs and a third check (H3.18). Lengths 10, 12 and 16 are
also checked completely in Lean (H3.10–H3.12). The page also holds the
denominator refinement H3.19 (derived) and its use at k = 18 (H3.20, computed,
with the finite part H3.21).

## H4 Solutions near each other

### H4.1 Lag four

Plain statement: if n! + 1 = m² and (n+4)! + 1 = M², then with Q = n² + 5n + 5,
M² + (m − Q)² = (mQ − 1)² + 1.

Proof idea: (n+4)!/n! = Q² − 1.

Lean: `Brocard.Windows.lag_four`.

The same factorial quotient supplies the quadratic unit in the proof that no two
solution indices differ by four. [Proof of C5.6](C-analytic.md#c56)

### H4.2 Square multipliers

Plain statement: if F + 1 = m², r ≥ 2 and r²F + 1 is a square, then r ≥ 2m.

Proof idea: the square below (rm)² is already too small unless r ≥ 2m.

Lean: `Brocard.Windows.square_multiplier_lower`. `square_multiplier_attained` shows r = 2m works.

### H4.3 Adjacent indices

Plain statement: if n + 1 = r² with r ≥ 2, then n and n + 1 are not both solutions.

Proof idea: r is at most m, contradicting r ≥ 2m.

Lean: `Brocard.Windows.adjacent_square_multiplier`.

### H4.4 The pair 7 and 14

Plain statement: 7! + 1 = 71² and 8·9·…·14 + 1 = 4159², but 14! + 1 is not a square.

Proof idea: two squares of consecutive integers surround 14! + 1.

Lean: `Brocard.Windows.seven_fourteen`.

### H4.5 Signed combinations

Plain statement: if pairwise coprime numbers q_i divide x − s_x(i), y − s_y(i), z − s_z(i) and
c·s_x + s_y + s_z = t for every i, then the product of the q_i divides cx + y + z − t.

Proof idea: each q_i divides the combination; coprimality multiplies them.

Lean: `Brocard.Windows.linear_block_product`.

### H4.6 Three signs

Plain statement: for a, b, c = ±1, eight times [a + b + c = 1] equals
3 + a + b + c − ab − ac − bc − 3abc.

Proof idea: check the eight cases.

Lean: `Brocard.Windows.triple_slice`.

### H4.7 Four signs

Plain statement: for four signs, eight times [their sum is 0] equals 3 − (sum of pairwise products)
+ 3abcd.

Proof idea: check the sixteen cases.

Lean: `Brocard.Windows.four_slice`.

### H4.8 (heuristic)

Three solutions with indices within a factor 1 + δ, δ < 1/14, would need every one of the
eight assignments of factorial primes to carry positive weight. This does not exclude them.

## H5 Bounds on further solutions

### H5.1 Same primes

Plain statement: if n ≥ 4 and n! = 4ab, then ab and n! have the same set of prime divisors.

Proof idea: 8 divides n!, so 2 divides ab.

Lean: `Brocard.KnownBounds.normalized_prime_support`.

### H5.2 Two perturbed roots

Plain statement: if R ≥ 0, R·G = F, x, y ≥ 0, |x² − F| ≤ H and |y² − G| ≤ H, then |√R·y −
x|·x ≤ (R+1)·H.

Proof idea: multiply by the conjugate and use the triangle inequality.

Lean: `Brocard.KnownBounds.moving_square_error`.

### H5.3 A further solution has high abc quality

**Plain statement:** A further solution with $n>10^9$ gives a consecutive abc triple of quality greater than 9.86. Along any hypothetical unbounded sequence of solutions the quality is asymptotic to $(\log n)/2$.

**Proof idea:** Its exact radical is the primorial through $n$ and its height exceeds $\sqrt{n!}/2$. The explicit global Chebyshev bound of Platt and Trudgian supplies the constant. Stirling and the prime number theorem give the asymptotic. [Derivation and sources](E-conditional-abc.md#the-quality-required-of-a-fourth-solution-h53)

### H5.4–H5.6 (heuristic)
- H5.4 (unreviewed): long stretches without solutions follow from the counting bound C5.1.
- H5.5 (unreviewed): n! − ⌊√n!⌋² > n for n ≥ 4, by an elementary proof (weaker than H1.11).
- H5.6 (unreviewed): factorials within a slowly varying distance of a square are rare.

## H6 Pseudosquares

J(n) is the least size of a nonsquare integer (either sign) that is a square modulo n!.

- H6.1 (heuristic): J(n) lies between n^(4√e − ε) and 4^((1+o(1))π(n)).
- H6.2 (heuristic, scripts removed 2026-12-07; both tests run inside one program): J(6) =
  44, J(10) = 119, J(25) = 18191. At n = 7, −80 passes every congruence but 7! − 80 is not
  a square.
