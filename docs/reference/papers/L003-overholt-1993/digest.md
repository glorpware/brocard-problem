L003 | pp 1-1 of 1 | done

# The Diophantine Equation n! + 1 = m^2

## Results
[p. 1]

The positive integer solutions (m,n) = (5,4), (11,5), (71,7) are known; no others seemed to be known.

Weak form of Szpiro's conjecture (1.a): there exists a constant s > 0 such that, for all nonzero mutually prime integers a,b,c with a+b=c, |abc| <= N_0(abc)^s.

**Proposition.** If the weak form of Szpiro's conjecture is true, n! + 1 = m^2 has only finitely many solutions in positive integers m and n.

## Notation
[p. 1]

N_0(n) = prod_(p | n) p for nonzero integer n, where p is prime (radical of n).

## Proofs
[p. 1]

**Proposition.**
- m is odd <= n! + 1 = m^2 (n = 1 gives no solution).
- m = 2k+1 => n! = 4k(k+1) <= substitution.
- Assume n >= 4 <= only finitely many smaller n.
- a = 1, b = k, c = k+1: nonzero mutually prime, a+b=c <= consecutive k,k+1.
- n^n e^(-n) <= n!/4 = k(k+1) <= factorial bound and factorization.
- k(k+1) <= N_0(k(k+1))^s <= (1.a).
- N_0(k(k+1))^s = N_0(n!/4)^s = (prod_(p<=n) p)^s <= n! = 4k(k+1), n >= 4 (division by 4 removes no prime divisor).
- (prod_(p<=n) p)^s <= 4^(ns) <= Chebyshev-type result in elementary prime number theory.
- n <= 4^s e <= combine bounds, take n-th roots.
- Finitely many positive integer solutions <= bounded n.

## Computations
[p. 1]

None reported.

## Remarks
[p. 1]

Finding all solutions is Brocard's problem. Using Szpiro's conjecture instead of the abc conjecture simplifies the proof.

## Cites
[p. 1]

None used in the proof; the Chebyshev-type result is invoked without a specific reference.
