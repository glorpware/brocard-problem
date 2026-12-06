# A — Arithmetic reformulations

Notation: a solution has n! + 1 = m². For n ≥ 4 write a = (m − 1)/2 and b = a + 1, so
a·b = n!/4. For an integer x, a **prime-power block** is the full power pᵉ of a prime p
dividing x.

## A1 Consecutive coprime factors

### A1.1 Equivalence with two consecutive factors

Plain statement: for n ≥ 2, n! + 1 = m² holds exactly when n! = 4a(a + 1) and m = 2a + 1
for some natural number a. The two factors a and a + 1 have no common prime.

Proof idea: n! is even for n ≥ 2, so m² is odd and m = 2a + 1. Expanding gives
m² = 4a(a + 1) + 1, so n! = 4a(a + 1). The converse is the same identity read backwards.
Consecutive integers are always coprime.

Lean: `Brocard.solution_iff_consecutive` (with `solution_odd`, `consecutive_coprime`).

## A2–A3 Unitary divisors and prime-power partitions

Because a and a + 1 are coprime, a is a **unitary divisor** of n!/4 (it shares no prime
with the cofactor), and solving the equation means splitting the prime-power blocks of
n!/4 into two products that differ by 1. Example: 7!/4 = 2²·3²·5·7 = 35 · 36.

### A3.1 Each prime-power block goes to one side

Plain statement: if a and b are coprime and a prime power pᵉ divides a·b, then pᵉ
divides a or pᵉ divides b.

Proof idea: p can divide at most one of a and b. If it divides a, then pᵉ is coprime to
b, so pᵉ divides a. Otherwise pᵉ is coprime to a, so pᵉ divides b.

Lean: `Brocard.prime_power_partition`.

### A3.2 Logarithmic partition model (heuristic)

log(b/a) = Σ ±eₚ log p over primes p ≤ n, where eₚ is the exponent of p in n!/4 and the
sign says which side the block is on. A solution needs this signed sum to be about
2/√(n!), while there are only 2^π(n) sign choices (π(n) = number of primes up to n).
This suggests solutions are rare. It is not a proof: arithmetic coincidences are not
ruled out.

### A3.3 Dąbrowski's stronger-looking problem (conjecture)

m² − 1 = p₁^α₁ ⋯ p_r^α_r with every αᵢ > 0, pᵢ the i-th prime, is conjectured to have
exactly 28 solutions. It keeps "all small primes occur" and drops the exact factorial
exponents. Source not read here (L07).

## A4 Chinese remainder lift

### A4.1 The full-modulus congruence forces adjacency

Plain statement: for integers a ≥ 1 and b ≥ 2, if a·b divides b − a − 1 then b = a + 1.

Proof idea: the number b − a − 1 lies strictly between −ab and ab. The only multiple of
ab in that open interval is 0.

Lean: `Brocard.full_modulus_exact`.

### A4.2 R02: an exact mixed-modulus system (heuristic, not refereed)

Let yᵢ = 1 if block i of N = n!/4 lies in b, else 0. For an odd block pᵢ^eᵢ take a
generator g of the units modulo it and discrete logarithms L_ij = log_g(p_j). The
congruence b − a − 1 ≡ 0 modulo that block becomes
Σ_{j≠i} e_j L_ij y_j ≡ (Σ_{j≠i} e_j L_ij − log_g(−1))·yᵢ modulo φ(pᵢ^eᵢ)
(the block at 2 uses the two cyclic parts of its unit group). All rows together give
N | b − a − 1, and A4.1 then gives b = a + 1 once y ≠ 0. The difficulty moves into
solving linear congruences with different moduli in 0/1 unknowns. Not implemented.

## A5 The squarefree kernel of n!

Write n! = D_n·Y_n² with D_n squarefree: D_n is the product of the primes with odd
exponent in n!.

- **A5.1** (heuristic: source not read) Broughan (2002) proves log D_n = n log 2 + O(√n).
- **A5.2** (heuristic) D_{n+1} is the squarefree part of D_n·(n+1). If D_n = D_m with
  m > n, then (n+1)(n+2)⋯m is a square; Erdős–Selfridge (1975, not read here) says a
  product of two or more consecutive integers is never a power, so m = n+1 is a square.

## A6 Pell equation reduction

The equation x² − D·y² = 1 is a **Pell equation**; its positive solutions are the powers
of the **fundamental solution** (x₁, y₁), the smallest one with y₁ > 0.

### A6.1 A solution gives a Pell solution

Plain statement: if n! + 1 = m² and n! = D·y², then (m, y) satisfies m² − D·y² = 1.

Proof idea: substitute D·y² for n! in m² = n! + 1.

Lean: `Brocard.exists_pell_solution`, which returns an element of Mathlib's
`Pell.Solution₁ D`.

So a solution needs (m, Y_n) = (x₁, y₁)^k for some index k ≥ 1; in particular x₁ ≤ √(n!+1)
and y₁ divides Y_n. For the known solutions k = 1, 1, 2 (n = 4, 5, 7).

### A6.2 Logarithmic bound on the index (heuristic, not refereed)

Since (x₁ + y₁√D_n) > 2√D_n and its k-th power m + √(n!) is less than 2√(n!+1),
k < log(2√(n!+1)) / log(2√D_n). With A5.1 and Stirling's formula this gives
k ≤ (log n − 1)/log 2 + O(log n / √n). It does not exclude k = 1.

### A6.3 R05: higher indices give Chebyshev equations (heuristic)

If d ≥ 2 divides k and t is the x-coordinate of the (k/d)-th Pell solution, then
m = T_d(t) and n! = (t² − 1)·U_{d−1}(t)², where T and U are the Chebyshev polynomials.
For even k: n! = 4t²(t² − 1). Every prime in (n/2, n] must divide t² − 1. Whether the
general theorems of Berend and Harmse (L13) apply to these polynomials is unchecked.

### A6.4 Q01 (conjecture)

For all sufficiently large n, x₁(D_n) > √(n! + 1). It would imply that there are only
finitely many solutions. It is stronger than needed and may be false (see G5).

### A6.5 Experiment up to n = 1000 (heuristic: one method)

`scripts/arithmetic/pell_fundamental.py`, results in
`../results/2026-12-06-pell-fundamental/`. Of the 997 values 4 ≤ n ≤ 1000: 977 have a
fundamental solution above the bound, 6 have y₁ not dividing Y_n, 11 have no power with
y = Y_n, and 3 are the known solutions. From n = 29 on, size alone excludes every n.
This matches the conversation's figures. It is one algorithm, so not yet `computed`.

## More factorial facts (response 2)

### A3.4 A prime in the upper half occurs once

Plain statement: a prime p with n/2 < p ≤ n divides n! exactly once.

Proof idea: p is itself one of the factors of n!. The next multiple, 2p, is larger than
n, and p² is too.

Lean: `Brocard.factorial_valuation_one_upper_half`.

### A5.3 Even-exponent blocks carry half the mass (heuristic: source not read)

Let E(n) be the product of the full prime powers pᵉ in n! with e even. Then
log E(n) = (1/2 + o(1))·log n!. The argument splits primes into ranges where Legendre's
formula has a fixed number J of terms and uses Sander's theorem (1992, Theorem 3) on the
joint distribution of the fractional parts of (n/2)/pʲ.

### A5.4 Squarefree parts of the factors (heuristic)

sf(x) is the product of the primes with odd exponent in x. For all large solutions,
sf(a) > n^δ and sf(b) is 1 or > n^δ for an unspecified δ > 0. Otherwise a quadratic
field of small discriminant would have no inert prime in (n/2, n], against the
effective Chebotarev theorem of Thorner and Zaman (2019).

## The Pell index (response 2)

Notation: a solution is the k-th power of the fundamental solution (t, y₁); k is its
**index**. U_{k−1}(t) is the Chebyshev polynomial with y_k = y₁·U_{k−1}(t).

### A6.6 A shared prime divides the index

Plain statement: let u = t + √(t² − 1). If p divides t² − 1 and also the y-coordinate of
u^k, then p divides k.

Proof idea: modulo p the number under the root vanishes, so the y-coordinate of u^k
reduces to k·t^(k−1). Since t² ≡ 1, t is invertible, hence p divides k.

Lean: `Brocard.shared_divisor_divides_index`.

### A6.7 Growth of Pell powers

Plain statement: for a Pell solution (x, y) with x > 0 and y > 0, the y-coordinate of
its (k+1)-th power is at least x^k.

Proof idea: induction on k, using y_{k+1} = x·y_k + y·x_k and positivity of both terms.

Lean: `Brocard.pell_y_growth`.

### A6.8 A doubled point has a square upper factor

Plain statement: the square of a Pell solution (x, y) has x-coordinate X with
X + 1 = 2x². So (X + 1)/2 is a square.

Proof idea: X = x² + D·y², and D·y² = x² − 1. The solution 7!+1 = 71² is the square of
(6, 1) for D = 35.

Lean: `Brocard.pell_double_upper` (with `seven_is_double`).

### A6.9 Quartic form of the doubled case

Plain statement: n! = 4t²(t² − 1) holds exactly when n! + 1 = (2t² − 1)².

Proof idea: expand the square.

Lean: `Brocard.quartic_iff`.

### A6.10 Last inequality of the index argument

Plain statement: if F ≥ 0, L < 3F and k·F ≤ L, then k ≤ 2.

Proof idea: k ≥ 3 would give k·F ≥ 3F > L. The hard part, L < 3F for large n, is not in
this lemma.

Lean: `Brocard.index_le_two`.

### A6.11 Quotient and remainder test

Plain statement: if E = r + r²·O with r < O, then E divided by O has remainder r and
quotient r².

Proof idea: Euclidean division, since 0 ≤ r < O.

Lean: `Brocard.residual_digits` (converse reconstruction: `residual_reconstruct`).

### A6.12 A negative Pell obstruction

Plain statement: if a prime p ≡ 3 (mod 4) divides D, then x² − D·y² = −1 has no integer
solution.

Proof idea: modulo p the equation reads x² ≡ −1, and −1 is not a square modulo such p.

Lean: `Brocard.negative_pell_of_prime_dvd`.

### A6.13 The companion quartic

Plain statement: assume every n ≥ 7 has a prime p ≡ 3 (mod 4) with n/2 < p ≤ n. Then
n! = 4t²(t² + 1) has no solution. Equivalently, the lower factor a of a solution is
never a square.

Proof idea: p divides n! once (A3.4), so it divides t² + 1 and not t, making −1 a square
modulo p, which is impossible. Values n < 7 are checked directly. The prime theorem
(Breusch 1932, not read here) is a hypothesis of the Lean statement.

Lean: `Brocard.factorial_plus_quartic_of_breusch`.

### A6.14 Large solutions have index 1 or 2 (heuristic, not refereed)

The main result claimed by response 2. Put A = t² − 1, so n! = A·U². Growth (A6.7) gives
A^k ≤ n!. Every prime with odd exponent in n! divides A, and by A6.6 its whole block
does unless it divides k. Primes in three ranges of exponents give
log A ≥ (69/200 + o(1))·log n!, more than one third, so k ≤ 2 (A6.10). It rests on
Sander's theorem, gives no numerical bound on n, and neither remaining case is excluded.
Ma's 2026 preprint states a stronger distribution result. A bound k ≤ 6 follows from
Berend–Harmse instead.

### A6.15–A6.18 Related deductions (heuristic)

- A6.15: x² − D_n·y² = −1 is solvable only for n = 2 and 6.
- A6.16: a solution has even index exactly when b = (m + 1)/2 is a square.
- A6.17: a second proof, via primes ≡ ±1 (mod ℓ), that no prime ℓ ≥ 5 divides k.
- A6.18: the index bound also holds in the full ring of integers; if D ≡ 5 (mod 8) and
  the unit has half-integer coordinates, no large solution can come from that field.

### A6.19 Capacity test (heuristic: one method)

If the index is even then t divides a product built from the even-exponent blocks, giving
a bound T_n; the equation needs 4T_n²(T_n² − 1) ≥ n!. This fails for 11,715 of the
19,997 values 4 ≤ n ≤ 20000. It says nothing about the limit.

### A6.20 Doubled case up to n = 10000 (computed)

n! = 4t²(t² − 1) only at n = 7 (t = 6) for 4 ≤ n ≤ 10000: checked by integer square
roots and, independently, by the prime witnesses of B3.3. The quotient-remainder test
A6.11 alone decides all but six values (10, 48, 49, 54, 78, 79).

### A6.21 Fixed-coefficient models (heuristic)

n!/4 = (cu²)(cu² + 1) has finitely many solutions for each fixed c, and
n!/4 = (cu²)(cu² − 1) for each fixed nonsquare c, by the missing-inert-prime argument.

### A6.5, continued (computed)

From n = 29 to 1000 the fundamental solution exceeds √(n! + 1): two scans with different
stopping tests agree (`pell_fundamental.py`, `pell_quotient.py`). The second also
reaches n = 5000 with the same outcome, matching the conversation's C++ output.
