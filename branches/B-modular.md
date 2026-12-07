# B — Modular methods

To exclude n it is enough to find a modulus q for which n! + 1 is not a square modulo q.

## B1 Fixed moduli

### B1.1 A fixed modulus stops excluding

Plain statement: for a modulus M > 0 and every n ≥ M, n! + 1 ≡ 1 (mod M).

Proof idea: M is one of the factors of n!, so M divides n!, and adding 1 leaves
remainder 1, which is a square.

Lean: `Brocard.eventual_local_square`.

## B2–B4 Moving primes

Primes just above n can still exclude n (Berndt–Galway 2000; Helou–Haddad 2008 use
quadratic reciprocity for infinite families). Neither source has been read here.

### B3 Wilson offset test (heuristic, not refereed)

For a prime q = n + k with k ≥ 1, Wilson's theorem gives n! ≡ (−1)^k/(k−1)! (mod q). So a
solution needs (k−1)!·((k−1)! + (−1)^k) to be a square or 0 modulo q. For k = 2 and 3
this is the condition "2 is a square mod q"; for k = 4, 5, 6 it involves 42, 138 and 30
(except q = 11 at k = 6). Example: if n + 2 is a prime ≡ 3 or 5 (mod 8), n! + 1 is not a
square.

### B3.1 Q05 (conjecture)

Every large non-solution n has a witness prime within a controlled distance. This is the
missing step that would turn the sieve into a proof.

## B5 Character matrices

For each odd prime pᵢ ≤ n, the Legendre symbol modulo pᵢ gives a linear equation over
F₂ (the field with two elements) in the unknowns yᵢ of A4.2; the prime 2 gives up to
two more through the characters modulo 4 and 8.

### B5.1 R01: a trivial kernel excludes n (heuristic, not refereed)

Derivation: let λᵢ(q) ∈ F₂ be 0 if q is a square mod pᵢ and 1 if not,
Sᵢ = Σ_{j≠i} e_j λᵢ(p_j) y_j, Tᵢ = Σ_{j≠i} e_j λᵢ(p_j) and cᵢ = λᵢ(−1). If yᵢ = 0 then
b ≡ 1 (mod pᵢ), so Sᵢ = 0. If yᵢ = 1 then a ≡ −1, so Tᵢ − Sᵢ = cᵢ. Both are
Sᵢ + (Tᵢ + cᵢ)·yᵢ = 0, giving M_n·y = 0. If only y = 0 solves it, then b = 1 and
a = n!/4, impossible for n ≥ 4. So n! + 1 is not a square. The condition is necessary,
not sufficient.

### B5.2 Row linearization identity

Plain statement: if x = 0 and s = 0, or x = 1 and t − s = c, then s = (t − c)·x, in any
commutative ring.

Proof idea: check the two cases. This is only the algebra of one row; the construction
of the matrix from Legendre symbols is not formalized.

Lean: `Brocard.binary_character_linearization`.

### B5.3 Certificate for n = 8

Plain statement: over F₂, the equations y₇ = 0, y₂ + y₅ = 0, y₂ + y₃ + y₅ = 0 and y₅ = 0
force y₂ = y₃ = y₅ = y₇ = 0.

Proof idea: y₅ = 0 and y₇ = 0 are given; the second equation then gives y₂ = 0 and the
third y₃ = 0. That these are the rows of M_8 is not formalized.

Lean: `Brocard.n8_matrix_trivial`.

### B5.4 Experiment up to n = 500 (heuristic: one method)

`scripts/modular/character_sieve.py`, results in
`../results/2026-12-06-character-sieve/`. Full rank at n = 8, 9, 13 and 27 only. The
kernel was small enough (dimension ≤ 12) to enumerate for 363 values; there only n = 4,
5, 7 have a solution. At n = 500 the kernel dimension is 17 out of 95 unknowns. The
matrix is not a faster search than computing a square root; its interest is structural.

### B5.5 Link with Rédei matrices (speculation)

M_n resembles the Rédei matrices used for class groups of quadratic fields
(Stevenhagen 1995, not read here). No equivalence is established.

## B3 Moving primes, continued

### B3.2 No fixed window of nearby moduli suffices (heuristic)

For any H take n ≡ 1 modulo lcm(2, …, H+1). Then n + j is composite for 1 ≤ j ≤ H, and
composite numbers up to 2n divide n!, so each of them sees the square 1.

### B3.3 A prime witness within 256 (heuristic, scripts removed 2026-12-07)

Every n ≤ 100000 except 4, 5, 7 has a prime q with n < q ≤ n + 256 for which n! + 1 is
not a square modulo q. Found by a search for such primes, and every certificate was
re-checked by computing n! mod q a different way; both scripts were removed, so the claim
is heuristic until it is computed again. Windows of 4, 16, 64 and
128 exclude 14135, 54929, 96856 and 99911 values.

### B3.4 The first offset (heuristic)

If q = n + 1 is prime, n! + 1 ≡ 0 (mod q), so a solution needs q² | n! + 1: q must be a
Wilson prime for that exact power.

## B5 Character matrices, continued

### B5.6 Character rows from the two local conditions

Plain statement: take any character χ into an abelian group and a split of the other
blocks. If the local block lies in the lower factor the upper product is 1, and if it
lies in the upper factor the remaining product is −1. Both cases are one linear equation
in the choice made at the local block.

Proof idea: apply χ to each product, which turns it into a weighted sum of the values of
χ on the primes; then check the two cases.

Lean: `Brocard.Characters.assignment_row` (with `weighted_product`). It takes the two
local product identities as hypotheses; their derivation from b = a + 1 is not here.

### B5.7–B5.10 The upper square class (heuristic)

- B5.7 (unreviewed): write b = d·v² with d squarefree. The even-exponent coordinates can be eliminated
  from the quadratic matrix, so it directly constrains d, and d = 1 exactly when the Pell
  index is even (A6.16).
- B5.8 (unreviewed): when D ≡ 3 (mod 4) and 4 | n!/4, a nontrivial d gives an element of 4-rank in the
  class group of Q(√−D) (Stevenhagen's criterion, not read here). So 4-rank zero forces
  even index.
- B5.9 (one method): the projected kernel is zero for every 475 ≤ n ≤ 4000. Combined with
  B5.7 a solution there would have even index. Dimension 1 occurs at 22 smaller n, last
  at 474.
- B5.10 (unreviewed): rows from primes not dividing 2D can never settle all classes: they leave at
  least (2 log 2 − 1 + o(1))·π(n) dimensions. A witness search must first use the primes
  dividing 2D.

## B6 Higher-order characters

### B6.1 False survivors on a positive density (heuristic: source not read)

Fix an even H and impose all characters of order dividing H. Using Sobolewski's
distribution theorem for one prime, explicit wrong splits pass for a set of n of lower
density at least 1/(2H). All of them have b < a, so adding the size condition b > a
removes them.

### B6.2 Order dividing 60 (heuristic: one method)

For 4 ≤ n ≤ 350 only the three true solutions pass (orders 2, 6, 12 leave 609071, 301 and
39 wrong or true splits). At n = 787 the wrong split b = 2^780 passes all of them.

### B6.3 Conditional density one (heuristic)

A November 2026 preprint on several primes at once would make such false survivors occur
for almost all n. Its authors report no independent referee.

## B5, continued

### B5.11 The class-group quotient (heuristic: source not read)

Let C be the class group of Q(√−D) and S_n the subgroup generated by the odd split primes
up to n. The possible square classes of b number at most |C/(2C + C[2] + S_n)|. Through
n = 100, among 22 indices meeting the hypotheses only n = 58 keeps a nontrivial class; at
n = 61 the 4-rank is 2 and the primes 5 and 13 still remove everything.

## B7 Primes near 2n

### B7.1 Half-factorial identity

Plain statement: for a prime p = 2h + 1, (−1)^h·(h!)² ≡ −1 (mod p).

Proof idea: in Wilson's theorem pair each j ≤ h with p − j ≡ −j.

Lean: `Brocard.HalfWilson.signed_half_factorial`.

### B7.2 Two families of nonsolutions

Plain statement: n! + 1 is not a square if 2n + 3 is a prime ≡ 7 (mod 12), or if n > 0
and 2n + 5 is a prime ≡ 5 (mod 12).

Proof idea: reflection expresses n! modulo the prime through h!, whose square is known by
B7.1; in both cases n! + 1 is then a nonsquare residue.

Lean: `Brocard.HalfWilson.shifted_prime_excludes`.

### B7.3 A test that never excludes

Plain statement: for a prime p = 2h + 1 ≡ 1 (mod 4), (h + 3)! + 1 is a square modulo
every power of p.

Proof idea: modulo p it equals ((5 + 3·h!)/4)², with a nonzero root (including p = 17);
Hensel lifting carries a nonzero root to every power.

Lean: `Brocard.HalfWilson.third_right_all_prime_powers`.

### B7.4 Two further square classes

Plain statement: with i² = −1, if 4F = 3i then 8(F + 1) = (3 + i)², and if 15G = −8i then
15(G + 1) = (4 − i)².

Proof idea: expand both sides.

Lean: `Brocard.HalfWilson.reflected_square_classes`.

### B7.5 Shifts with a square norm

Plain statement: ((2s − 1)!!)² + 4^s is a square exactly when s = 2 or s = 3, where
(2s − 1)!! is the product of the odd numbers up to 2s − 1.

Proof idea: check small s; for s ≥ 5 the number lies strictly between two consecutive
squares.

Lean: `Brocard.HalfWilson.square_norm_shifts`.

### B7.6–B7.8

- B7.6 (heuristic, scripts removed 2026-12-07): four reflection rules give 18,033
  certificates at 17,488 indices 4 ≤ n ≤ 100000, re-checked by computing each n! mod p
  directly. These indices were already covered by B3.3; the point is the explicit rules.
- B7.7 (heuristic): the four families together have (2 + o(1))·X/log X indices up to X.
- B7.8 (heuristic): for any other fixed shift, both candidate values are nonsquares for a
  set of primes of density 1/8 (Chebotarev, degree-eight field); growing windows give
  more than any multiple of X/log X certificates. This does not improve counting bounds.

## B8 Second Legendre matrix, for the doubled case

Here a·b = n!/4, b = a + 1, b = t², and c is the squarefree part of t.

### B8.1 Row condition for the square root

Plain statement: at a prime p ≡ 1 (mod 4), if t = c·r² and t² ≡ 1 (mod p), then the
Legendre symbol (c/p) is 1.

Proof idea: t is 1 or −1 modulo p, both squares when p ≡ 1 (mod 4).

Lean: `Brocard.Descent.root_class_row` (with `square_of_square_one`).

### B8.2 Exponents of a block of t

Plain statement: for coprime a and t, a prime of t has exponent in a·t² twice its exponent
in t; and if a + 1 = t², a prime p with odd exponent in a·t² gives t² ≡ 1 (mod p).

Proof idea: an odd exponent cannot come from t², so the prime divides a.

Lean: `Brocard.Descent.odd_row_mod` (with `upper_block_valuation`, `upper_block_mod_four`).

### B8.3 The matrix row

Plain statement: if a + 1 = t², t = c·r², and the prime p ≡ 1 (mod 4) has odd exponent in
a·t², then (c/p) = 1.

Proof idea: combine B8.1 and B8.2.

Lean: `Brocard.Descent.consecutive_root_character`.

### B8.4–B8.7

- B8.4 (heuristic): rows are primes p ≡ 1 (mod 4) with odd exponent, columns primes with
  exponent 2 mod 4. Full column rank makes b a fourth power, which is too small a mass
  for large n; so a large doubled solution needs a nonzero kernel.
- B8.5 (conjecture): the blocks in the kernel support weigh
  eventually at most c·log(n!/4) with c < 1/4. This would exclude the doubled case
  beyond some point.
- B8.6 (heuristic): there are asymptotically more rows, (log 2/2)·π(n), than columns,
  (π/8 − log 2/4)·π(n) ≈ 0.219·π(n). That says nothing about independence.
- B8.7 (heuristic: mostly one method): full column rank for 666 ≤ n ≤ 10000; the last
  nonzero kernels are at 664 and 665.

## B8, continued

### B8.8 Sign at a prime 3 mod 4

Plain statement: for a prime p ≡ 3 (mod 4), if t = c·r² and t² ≡ 1 (mod p), then t ≡ (c/p).

Proof idea: the Legendre symbol of t is that of c and distinguishes 1 from −1.

Lean: `Brocard.PrimeMatrix.endpoint_sign`.

### B8.9 Fourth-power rows

Plain statement: let p divide t, t = k·c·r² and k²·U = t²(t² − 1) with k ≠ 0. Then −U ≡ c²r⁴ (mod p). If
also p ≡ 1 (mod 4) and p does not divide r, (−U)^((p−1)/4) is the Legendre symbol (c/p).

Proof idea: cancel the power of p, then apply Euler's criterion.

Lean: `Brocard.PrimeMatrix.quartic_diagonal`.

### B8.10 Terminal primes

Plain statement: a prime with 2p ≤ n < 3p and n < p² has exponent 2 in n!.

Proof idea: Legendre's formula has one term, equal to 2.

Lean: `Brocard.PrimeMatrix.terminal_exponent`.

### B8.11 Rank from a second moment

Plain statement: suppose the k-element subsets of Q have at most 2^R signatures, each
subset x has W(signature of x, x) equal to the binomial coefficient C(P, j), and for each
signature y the sum of W(y, x)² over all subsets x is at most B. Then C(|Q|, k)·C(P, j)² ≤
2^R·B. That R is the binary rank of the symbol matrix and that W obeys these bounds are
assumptions.

Proof idea: count subsets per signature class.

Lean: `Brocard.PrimeMatrix.subset_rank_bound`. The large-sieve
bound is a hypothesis.

### B8.12–B8.15

- B8.12 (heuristic): rows from primes that may divide t give full column rank at 9,992 of
  9,997 indices up to 10000; with orientation and size tests only n = 7, t = 6 survives.
- B8.13 (heuristic: source not read): by Heath-Brown's large sieve the terminal submatrix
  has rank at least of order n^(1/2 − η)·log n.
- B8.14 (heuristic: one full implementation here, 334 rows re-checked): the terminal
  matrix has full column rank for 577 ≤ n ≤ 16000 and at 20000, 50000, 100000, 200000.
- B8.15 (heuristic): under GRH distinct kernel words are far apart. This says nothing
  about the distance to the all-ones word, which is what the doubled case needs (G8).
