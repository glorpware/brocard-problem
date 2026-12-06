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
