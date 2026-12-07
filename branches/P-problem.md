# P — The problem

For which natural numbers n is n! + 1 a perfect square? Here n! = 1·2·…·n. A pair (n, m)
with n! + 1 = m² is a **solution** (the values of m are often called Brown numbers).
The question is due to Brocard (1876, 1885) and Ramanujan (1913).

## Claims

### P The Brocard–Ramanujan conjecture

Status: conjecture. Open as of December 2026; even finiteness is unproved.

Plain statement: n! + 1 is a square exactly when n is 4, 5 or 7.

Proof idea: none. The Lean file only states the conjecture; it proves nothing about it.

Lean: `Brocard.Conjecture`, the same statement as `Erdos398.erdos_398` in Google
DeepMind's Formal Conjectures.

### P1 The three known solutions

Plain statement: (4, 5), (5, 11) and (7, 71) solve n! + 1 = m².

Proof idea: evaluate both sides: 24 + 1 = 25, 120 + 1 = 121, 5040 + 1 = 5041.

Lean: `Brocard.known_solutions`.

### P2 Reported computations

Status: heuristic. The authors’ report of the larger search was consulted on 2026-12-08. The computation has not been independently repeated here.
Berndt and Galway (2000) report no other solution up to n = 10⁹. Epstein and Glickman
(2020, software at github.com/jhg023/brocard) report the same up to n = 10¹⁵.

### P3 No other solution up to n = 1000

Plain statement: for n ≤ 1000, n! + 1 = m² holds exactly for the pairs (4, 5), (5, 11)
and (7, 71).

Proof idea: for each n a program proposes r, the integer square root of n! + 1. Lean's
kernel then checks r² < n! + 1 < (r + 1)² for every n other than 4, 5, 7, which shows
n! + 1 is not a square. The three solutions give the other direction.

Lean: `Brocard.pairs_up_to_1000`.

### P4 No other solution up to n = 100000 (heuristic, scripts removed 2026-12-07)

For every n ≤ 100000 other than 4, 5, 7 there is a prime q modulo which n! + 1 is not a
square (B3.3). The certificates were found by one program and re-checked by another that
computes n! mod q differently. Both shorten the product with Wilson's theorem. This repeats a small part of published searches (P2).
