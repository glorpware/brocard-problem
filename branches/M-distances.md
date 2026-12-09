# M Distances from factorials to powers

How close can a power be to n!, and which shifts p make n! + p = m^k? Claim statuses are
in [INDEX.md](../INDEX.md). The original equation (p = 1, k = 2) is not settled by any
claim here: cubes are not squares, and the square classes below exclude d = +1.

## M1 Distance to the nearest cube

D(n) is the smallest |n! − m³| over all integers m.

### M1.1 Two cubes are enough

Plain statement: for all integers F, z, m: |F − m³| is at least the smaller of F − z³ and (z+1)³ − F.

Proof idea: cubing is increasing, so every m ≤ z or ≥ z+1 is farther.

Lean: `Brocard.CubeMinimum.bracket_bound`.

### M1.2 At n = 7

Plain statement: for every integer m, |7! − m³| ≥ 127.

Proof idea: M1.1 with z = 17.

Lean: `Brocard.CubeMinimum.factorial_seven_bound`.

### M1.3 Equality

Plain statement: for an integer m, |7! − m³| = 127 exactly when m = 17.

Proof idea: the cubes of 16 and 18 are already too far.

Lean: `Brocard.CubeMinimum.factorial_seven_equality`.

### M1.4 The constant cannot be larger

Plain statement: for a rational C: if C·n < |n! − m³| for every n ≥ 7 and every integer m, then
C < 127/7.

Proof idea: put n = 7, m = 17.

Lean: `Brocard.CubeMinimum.strict_linear_slope_lt`.

These four say nothing about n > 7. The lower bound for all n is on paper only:

- M1.5, M1.6 (heuristic, scripts removed 2026-12-07), M1.7 (computed): the finite ranges
  its proof needs.
- M1.9 (unreviewed): D(n) > 100n/49 for all n ≥ 7. A small shift is forced to be a prime q; then q
  would be a cube modulo so many primes that cubic reciprocity gives more than a third of
  all residues of the Eisenstein integers modulo q trivial cubic character.
- M1.8 (unreviewed): the best constant is 127/7. It also needs Sorenson's pseudocube table to 10^27,
  which was neither read nor recomputed here.
- M1.10 (unreviewed): D(n) > n²/4 from some unknown index on (two published character-sum bounds).
  The obstacle to going further is G18.

### Prime shifts

- M1.11 (computed): no prime between 10^5 and 10^12 passes the d-th power residue tests
  for any odd prime d ≤ 97.
- M1.12, M1.13 (unreviewed): so a new solution with |p| ≤ min(n, 10^12) needs a large exponent. This
  rests on a scan through n = 10^6 that was reproduced here only through 10^5 (K3.7).
- M1.14 (unreviewed): near the midpoint n = (3q−1)/2 only finitely many primes can occur at each fixed
distance. M1.15 (heuristic, scripts removed 2026-12-07): the half-factorial primes through
100000.
- M1.16, M1.17 (unreviewed): the Wilson-prime boundary line, and a sieve bound on how many shifts work.

## M2 Shifts d·t²

n! + d·t² = x² asks whether n! is the norm x² − d·t².

- M2.1 (unreviewed): for the 31 signed squarefree d dividing 210 (not +1), only indices up to 32 occur,
  whatever t is. A prime at which d is a non-residue and which divides n! once forbids it.
- M2.2 (heuristic, scripts removed 2026-12-07): solutions below index 1000 by two
  different algorithms; for d < 0 only those with x ≥ 2 (a few with x = 0 or 1 exist and
  are not listed).
- M2.3 (unreviewed): the solutions with even exponent when d < 0.
- M2.4, M2.5 (unreviewed): sampling t uniformly gives an exact frequency law; for d = 2 there are 56
  successful t up to 10^12.

d = +1 is excluded for a reason (G17): it is the class of the original equation.

## M3 Index bounds for a fixed shift

### M3.1 One prime's share

Plain statement: for a prime q and any n, the largest power of q dividing n! is at most 2^n.

Proof idea: Legendre's formula gives v_q(n!) ≤ n/(q−1), and q ≤ 2^(q−1).

Lean: `Brocard.CommonBase.primary_factor_le_two_pow`.

### M3.2 Removing the size condition

Plain statement: let q be prime. Suppose that whenever q^a ≤ 2^n there is a prime r dividing q^a with
v_r(n!) ≤ v_r(q^a). Then v_q(n!) ≤ a, with no size condition.

Proof idea: if v_q(n!) > a then q^a is below q^(v_q(n!)) ≤ 2^n, so the hypothesis applies.

Lean: `Brocard.CommonBase.prime_power_witness`. The hypothesis is the
analytic part and is not proved in Lean.

### M3.3 From valuation to index

Plain statement: if q is prime and v_q(n!) ≤ a, then n < q(a+1).

Proof idea: n ≥ q(a+1) would put a+1 factors q into n!.

Lean: `Brocard.CommonBase.index_of_witness`.

- M3.4 (unreviewed): n < max(log₂|p|, a threshold from the primes of p), for k ≥ 3. It needs published
  estimates (not read) and M3.5.
- M3.5, M3.6 (heuristic, scripts removed 2026-12-07): the finite comparison behind M3.4,
  and the 19 solutions with p = ±q^a (q ≤ 13, a ≤ 256) among indices with v_q(n!) ≤ a.
  M3.7 extends that to all n.
- M3.8 (unreviewed): when every prime of p occurs less often in p than in n!, the exponent k is
  restricted.

## M4 Two factorials, one base

Notation: F = n!, m = n + t, R = m!/n!, and F + p = b^i, F·R + p = b^(i+d).

### M4.1 Difference identity

Plain statement: for naturals with F + p = b^i and F·R + p = b^(i+d): F·(R−1) = b^i·(b^d − 1).

Proof idea: subtract.

Lean: `Brocard.CommonBase.difference_identity`.

### M4.2 Exact valuation

Plain statement: if q is a prime dividing b, b ≥ 2 and d ≥ 1, then v_q(F·(R−1)) = i·v_q(b).

Proof idea: b^d − 1 is prime to q.

Lean: `Brocard.CommonBase.difference_valuation`.

### M4.3 A base prime in R − 1

Plain statement: if F > 0 and p > 0, some prime divides both b and R − 1.

Proof idea: otherwise b^i would divide F, but b^i = F + p > F.

Lean: `Brocard.CommonBase.prime_in_multiplier`.

### M4.4 The indices are close

Plain statement: if p > 0, n! + p = b^i and (n+t)! + p = b^(i+d), then some prime of b exceeds t.

Proof idea: the prime of M4.3 cannot be among the factors of R.

Lean: `Brocard.CommonBase.factorial_pair_span`.

### M4.5 Coprime divisors

Plain statement: if R > 1, p > 0, F > 0 and C divides F and is coprime to b, then C < R − 1.

Proof idea: C divides b^d − 1, which is smaller than R − 1.

Lean: `Brocard.CommonBase.coprime_divisor_lt`.

### M4.6 Smooth bases

Plain statement: let P ≥ 2, q a prime above P, every prime of b at most P, n, t, p > 0, with the two
equations of M4.4. Then n < 4Pq.

Proof idea: a power of q at least as large as R divides n! and is coprime to b, against M4.5.

Lean: `Brocard.CommonBase.smooth_base_pair_cutoff`.

### M4.7 Square bound

Plain statement: under the same conditions, without q: n < 8P².

Proof idea: Bertrand gives a prime q in (P, 2P].

Lean: `Brocard.CommonBase.smooth_base_pair_square_cutoff`.

### M4.8 Base two

Plain statement: if n, t, d ≥ 1, p > 0, n! + p = 2^i and (n+t)! + p = 2^(i+d), then
(n, t, p, i, d) is (2, 1, 2, 2, 1) or (4, 1, 8, 5, 2).

Proof idea: M4.4 gives t = 1, M4.3 makes n even, M4.5 gives n < 5; M4.2 then fixes i,
hence p and d.

Lean: `Brocard.CommonBase.binary_positive_pairs`.

### M4.9 Complete computation for 100-smooth bases

Two independent exact implementations restore the classification whose scripts
were removed on 2026-12-07. With positive indices and shift, and every prime
divisor of the base at most 100, the only tuples (n,t,p,b,i,d) are
(2,1,2,2,2,1), (3,1,3,3,2,1), (4,1,8,2,5,2), and (5,3,81,201,1,1).
The two methods agree on all 8,619 admissible prime-support candidates as well
as on the four final tuples. The initial bound n < 80000 is completed by exact
monotone tail certificates, so no numerical ceiling on the base or shift is
assumed. This result has `computed` status.

[M4 continuation](M-smooth-base-classification.md) gives the support reduction,
the complete 3-smooth Lean theorem, the extension to 500-smooth bases, stronger
unconditional support-growth bounds, and an abc-conditional uniqueness result.

## M5 Squares above and beside n!

- M5.1 (computed): for 2 ≤ n ≤ 5000, take the first n integers m above √(n!). m² − n! is
  itself a square 33 times, never for n ≥ 19. Hence for 19 ≤ n ≤ 5000 any a with
  n! + a² a square exceeds √(2n√(n!) + n²).
- M5.2 (unreviewed): near squares (within (n!)^(1/5)) are rare, adapting Bui–Pratt–Zaharescu.
- M5.3 (unreviewed): under abc, the least such a has size (n!)^(1/2+o(1)).

For the shift −2^1000, a square n! − 2^1000 = m² would write n! as the sum of two squares
m² + (2^500)²; results of Erdős–Obláth on such sums (not read here) may rule this out.

## M6 Cube-root phase and sampling

- M6.1 (unreviewed): M1.9 keeps (n!)^(1/3) away from integers, but only by about (n!)^(−2/3).
- M6.2 (unreviewed): three ways of drawing a pair (n, p) give three different probabilities.
