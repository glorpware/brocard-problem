# G — Obstacles and negative results

Kept so that later work does not go round them again.

| Claim | Approach | Why it stops |
| --- | --- | --- |
| G1 | Fixed modular congruences | For n ≥ M, n! + 1 ≡ 1 (mod M): see B1.1 |
| G2 | Treating n! + 1 as a random integer | Arithmetic sequences need not behave randomly; it proves nothing |
| G3 | Finiteness of smooth neighbors for a fixed prime set (Størmer) | The prime set grows with n, and the bounds are not uniform |
| G4 | Computer search | A finite check cannot prove the statement for all n |

Also: lattice reduction on the logarithmic sums needs rigorous error bounds, and a binary
character kernel becomes large as n grows (B5.4), so rank alone cannot finish the job.

### G5 Q01 is stronger than needed (heuristic)

Q01 (claim A6.4) could be false while the conjecture is true, so evidence against Q01 is
not evidence against the conjecture.

## Formalization record

The conversation's first Lean file was never compiled by its author. Compiled here on
Lean 4.24.0 with Mathlib v4.24.0, everything in it builds except the definition
`pellOfSolution` (two type mismatches), replaced by `Brocard.exists_pell_solution`.
