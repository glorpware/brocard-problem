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
