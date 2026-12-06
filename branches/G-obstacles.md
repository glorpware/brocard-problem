# G — Obstacles and negative results

Kept so that later work does not go round them again.

| Claim | Approach | Why it stops |
| --- | --- | --- |
| G1 | Fixed modular congruences | For n ≥ M, n! + 1 ≡ 1 (mod M): see B1.1 |
| G2 | Treating n! + 1 as a random integer | Arithmetic sequences need not behave randomly; it proves nothing |
| G3 | Finiteness of smooth neighbors for a fixed prime set (Størmer) | The prime set grows with n, and the bounds are not uniform |
| G4 | Computer search | A finite check cannot prove the statement for all n |
| G9 | Finiteness of starts for each product length | Any of those finite sets may contain 1 |
| G10 | A pseudosquare gives a root modulo n! | It does not fix the multiple of n! |
| G11 | Divisors of n!/4 that are relatively close | Brocard needs a difference of exactly 1 |
| G12 | The smooth law of random coprime splits | It is flat for differences up to the next prime (I4.1) |
| G13 | Randomizing the multiplier in m² − n!·j² = 1 | Pell solutions have density zero |
| G14 | Testing k-th powers modulo primes only | 16 passes every prime and fails modulo 32 (J2.4) |
| G15 | The density of primes 1 mod 4 alone, for fourth powers | The main terms cancel (J5.10) |
| G16 | Numerical Gamma or logarithm tests of n! + 1 = m² | The needed precision is about 1/n! (K1.2, K2.4) |
| G17 | Inert primes for n! = x² − d·t² with d = +1 | 1 is a residue of every prime; this is the class of the original problem (M2.1) |
| G18 | One-prime character sums for cube gaps above n²/4 | Two large primes fit in the shift and the modulus is composite (M1.10) |
| G19 | A norm-field obstruction for squares around n! with weights a, b | It sees only the squarefree part of ab; 1:2 has integer brackets and 2:1 has none (N3.3, N3.5) |
| G20 | Tests at powers of primes up to n, to show a root is not from four consecutive factors | 4m + 5 is automatically a local square there (R1.9) |
| G21 | Matching every prime exponent of n! | A coprime cofactor above 1 exists at every n ≥ 4 (R2.4) |
| G22 | Distribution laws for random splits of n!/4 | Their finest width is far above what a gap of 1 needs (R4.3) |

Also: lattice reduction on the logarithmic sums needs rigorous error bounds, and a binary
character kernel becomes large as n grows (B5.4), so rank alone cannot finish the job.

### G5 Q01 is stronger than needed (heuristic)

Q01 (claim A6.4) could be false while the conjecture is true, so evidence against Q01 is
not evidence against the conjecture.

## Formalization record

The conversation's first Lean file was never compiled by its author. Compiled here on
Lean 4.24.0 with Mathlib v4.24.0, everything in it builds except the definition
`pellOfSolution` (two type mismatches), replaced by `Brocard.exists_pell_solution`.

### G6 Fixed-order character sieves (blocked)

Characters of any bounded order leave false survivors on a positive density of n (B6.1,
not refereed). A sieve has to use size or ordering, or orders that grow with n.

## Formalization record, response 2

Edition II reports 33 declarations with standard axioms. Its new modules are kept here,
one theorem per file; all built on the first attempt on the pinned versions.

### G7 The right shift by three (blocked)

For p = 2h + 1 ≡ 1 (mod 4), (h + 3)! + 1 is a square modulo every power of p (B7.3,
checked in Lean). Higher powers of that prime can never turn it into a certificate.

## Formalization record, response 3

Edition III reports 80 audited declarations. Its 47 new ones are kept here, one claim per
file. Two private or cross-module helpers needed an added import; one helper
(`midpoint_zero`) was made public so two files can share it. No statement was changed.

### G8 Rank of the second matrix alone (blocked)

A code of dimension one can consist of the zero word and the all-ones word, so a large rank
does not stop a kernel vector from containing almost every prime. The needed statement is a
lower bound on the omitted weight (response 4).

## Formalization record, response 4

Edition IV reports 61 new audited declarations (141 in all). They are kept here one claim
per file. One private helper (`inert_factor_budget`) was made public so two files can share
it. No statement was changed.

## Formalization record, response 5

Edition V reports 39 new declarations (198 in all); they are kept here one claim per file.
Two changes of text, none of statement: `<m` and `≤m` got a space (they parse as one token
under a full Mathlib import), and `known_seven` became `known_solutions.2.2`. The edition's
`verify.py` replay was not copied; `scripts/variants/check_offsets.py` replaces it.

## Formalization record, response 6

Edition VI reports 26 new declarations; no statement or proof text was changed. Its
`discover.py` (SymPy) was replaced by `scripts/probability/frontier_search.py` (standard
library), which reproduces its certificates exactly; `plot_density.py` (matplotlib, a
picture only) was not copied.

## Formalization record, response 7

Edition VII reports 23 new theorems; they are split into 19 claim files with no statement
or proof text changed. Its C++ Wilson scan and its checker that calls the GMP library were
replaced by `wilson_residues.py`, `check_wilson.py` and `check_prime_atlas.py` in
`scripts/generalized/`; their tables equal the edition's.

## Formalization record, response 8

Edition VIII reports 15 new theorems; they are in 8 claim files, with no statement or proof
text changed. Its C++ strip scans and GMP check were replaced by Python programs in
`scripts/gamma/`. `gamma_study.py`, `half_phase.py` and `recognize.py` need mpmath, which
is not installed: the integer columns of the half-phase table are reproduced by
`half_phase_counts.py`; the inverse-index and tail tables are not reproduced.
`plot_law.py` (a picture) was not copied.

## Formalization record, response 9

Edition IX reports 16 new theorems; they are in 15 claim files (one is a helper of
another), with no statement or proof text changed. The shared factorial lemma is imported
from claim J2.2's file.

## Formalization record, response 10

Edition X reports 17 new theorems; each has its own claim file, with no statement or
proof text changed (two private lemmas go with N2.9).

## Formalization record, response 11

Edition XI reports 34 new theorems; they are in 27 claim files (helper lemmas go with the
theorem that uses them), with no statement or proof text changed.
