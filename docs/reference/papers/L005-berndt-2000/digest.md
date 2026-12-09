L005 | pp 1-2 of 2 | done

# On the Brocard–Ramanujan Diophantine Equation n! + 1 = m^2

## Results
[p. 1] Integral solutions of the Brocard–Ramanujan equation:

(1) n! + 1 = m^2

The only n yielding solutions up to n = 10^9 are 4, 5, 7.

[p. 2] Overholt [7]: (1) has finitely many solutions if the weak form of Szpiro's conjecture holds.

The generalized equation is

(3) n! + k = m^2

Dabrowski [3]: for each fixed nonsquare k, (3) has finitely many solutions. More precisely, every solution satisfies n < the least prime p with (k|p) = -1.

For k a square, (3) has finitely many solutions if the weak form of Szpiro's conjecture holds [3].

For k = s^2, 2 <= s <= 50, up to n = 10^5, each k gives zero or one solution (as counted in the paper); the largest solution n in this range is given by 11! + 18^2 = 6318^2.

## Notation
[p. 1] (a|p): Legendre symbol, p prime.

[p. 2] N_0(n) = prod_(p|n) p, over primes p dividing n.

## Proofs
[p. 1] **(1): computational exclusion via (2).**

- Every integral solution of (1) satisfies (2) for each prime used <= n! + 1 = m^2, hence a square or zero modulo p.

(2) (n! + 1|p) = 1 or 0.

- A computational "solution" is an n satisfying (2) for each of the first 40 primes p after 10^9.
- Only n = 4, 5, 7 satisfy this test up to n = 10^9 <= computations modulo p.
- No further solutions of (1) up to n = 10^9 <= necessary condition (2).

[p. 2] **(3): fixed k.**

- For each fixed nonsquare k, every solution has n less than the least prime p with (k|p) = -1 <= Dabrowski [3].
- Thus only finitely many solutions for each such k <= preceding bound.
- For square k, finiteness follows conditionally on the weak form of Szpiro's conjecture <= Dabrowski [3].

The proofs of the cited results of Overholt [7] and Dabrowski [3] are not reproduced in the paper.

## Computations
[p. 1] Search for "solutions" of (2) up to n = 10^9: test modulo the first 40 primes after 10^9; C program; about 32 hours on a SUN SPARCstation 5 workstation. Only n = 4, 5, 7 pass.

[p. 2] Search for solutions of (3) with k = s^2, 2 <= s <= 50, up to n = 10^5: zero or one solution for each k; maximum n = 11 (11! + 18^2 = 6318^2). Method and runtime for this second search are not specified.

## Remarks
[p. 1] The question of further solutions of (1) beyond n = 4, 5, 7 remains open in the paper. Earlier claims: Gérardin [4] (1906) argued that if m > 71, then m has at least 20 digits; Gupta [5] (1935) reported no further solutions up to n = 63.

[p. 2] Weak form of Szpiro's conjecture (a special case of the ABC conjecture): there exists a constant s such that for all pairwise relatively prime positive integers a, b, c with a + b = c,

|abc| <= N_0(abc)^s.

This conjecture is unproved in the paper. The authors single out square k in (3) for further study, since nonsquare k already admit the finite bound above.

## Cites
[p. 2] [3] Dabrowski 1996: finite bound for nonsquare k in (3); conditional finiteness for square k.

[p. 2] [7] Overholt 1993: conditional finiteness for (1).
