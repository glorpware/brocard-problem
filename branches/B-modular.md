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
