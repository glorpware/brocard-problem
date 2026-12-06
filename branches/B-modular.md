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

## B3 Moving primes, continued (response 2)

### B3.2 No fixed window of nearby moduli suffices (heuristic)

For any H take n ≡ 1 modulo lcm(2, …, H+1). Then n + j is composite for 1 ≤ j ≤ H, and
composite numbers up to 2n divide n!, so each of them sees the square 1.

### B3.3 A prime witness within 256 (computed)

Every n ≤ 100000 except 4, 5, 7 has a prime q with n < q ≤ n + 256 for which n! + 1 is
not a square modulo q. Found by `moving_primes.py`; every certificate re-checked by
`verify_witnesses.py`, which computes n! mod q a different way. Windows of 4, 16, 64 and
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

- B5.7: write b = d·v² with d squarefree. The even-exponent coordinates can be eliminated
  from the quadratic matrix, so it directly constrains d, and d = 1 exactly when the Pell
  index is even (A6.16).
- B5.8: when D ≡ 3 (mod 4) and 4 | n!/4, a nontrivial d gives an element of 4-rank in the
  class group of Q(√−D) (Stevenhagen's criterion, not read here). So 4-rank zero forces
  even index.
- B5.9 (one method): the projected kernel is zero for every 475 ≤ n ≤ 4000. Combined with
  B5.7 a solution there would have even index. Dimension 1 occurs at 22 smaller n, last
  at 474.
- B5.10: rows from primes not dividing 2D can never settle all classes: they leave at
  least (2 log 2 − 1 + o(1))·π(n) dimensions. A witness search must first use the primes
  dividing 2D.

## B6 Higher-order characters (response 2)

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
