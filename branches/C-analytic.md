# C — Analytic number theory

Topics recorded by response 1, with no result of our own yet: Stirling asymptotics (C1);
smooth consecutive integers (C2: a and a+1 have no prime above n; results for a fixed
prime set, Størmer and Lehmer, do not carry over to a growing one); distribution of n!
modulo primes (C3); prime gaps (C4).

## C5 Counting solutions

### C5.1 Power-saving bound (heuristic: source not read)

Bui, Pratt and Zaharescu (2023), Theorem 1.1: for a polynomial P, the number of n ≤ N
for which n! = P(x) has an integer solution is O(N^(33/34)), with a sharper exponent
12√2 − 16 + ε. For P(x) = x² − 1 this bounds the number of solutions of the problem
but does not give finiteness. Related problem, **precise**: the case P(x) = x² − 1 is
exactly ours.

### C5.2 A neighbor equation (heuristic)

n! = x^r(x + 1) has finitely many solutions for each fixed r ≥ 2: the factor x^r needs a
share r/(r+1) of the factorial's logarithm, while blocks with exponent divisible by r
carry only about 1/r (A5.3 for general moduli). No effective bound.

### C5.3 The model at the capacity threshold (heuristic)

In n! = C·(x − a)^r·∏(x − b_i) with r(r − 1) further simple factors, the powered factor
uses exactly the available share 1/r. So every simple factor must have a large part whose
exponents are not divisible by r (response 3).
