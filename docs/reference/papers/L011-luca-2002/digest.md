L011 | pp 1-5 of 5 | done

# The Diophantine Equation P(x) = n! and a Result of M. Overholt

## Results
[p. 1] Fix P ∈ Z[X] of degree d >= 2; x ∈ Z, n a positive integer.
(1) P(x) = n!

Brocard's problem is the special case
(2) x^2 - 1 = n!

[p. 2] Proposition 1. The ABC-conjecture implies that (1) has only finitely many solutions (x,n).

The ABC-Conjecture. For every ε > 0 there is a constant C(ε) depending only on ε such that, for three coprime nonzero integers A,B,C with A+B=C,
(4) max(|A|,|B|,|C|) < C(ε) N(ABC)^(1+ε).

Related results cited by the paper:
- [p. 1] The set of positive n admitting an integer x in (1) has density zero [1].
- P(X) = X^d: no solutions with |x| > 1. P(X) = X^d ± 1 with d >= 3 prime: no solutions with |x| > 1 [5].
- [p. 2] Overholt [7]: (2) has finitely many solutions assuming the weak ABC-conjecture in the following form: there exists e > 0 such that for all integers x,y with x^3 != y^2,
(3) |x^3-y^2| < N(x^3-y^2)^e.
[note: the strict inequality as printed fails for |x^3-y^2| = 1.]
- Dabrowski [4]: for fixed nonzero integer A and P(X) = X^2+A, (1) has finitely many integer solutions (x,n) unconditionally when A is not a perfect square, and finitely many positive integer solutions (x,n) under weak ABC when A is a perfect square.
[note: the polynomial is printed with +A, whereas the cited paper's title uses n!+A=y^2; the sign convention is inconsistent.]

## Notation
[p. 2] N(k) = prod_(p|k) p, the algebraic radical of a nonzero integer k (p prime).
P has coefficients a_0,...,a_d, with a_0 != 0; c,y,b_i,z,c_i,Q are the normalization quantities in (5)-(8).
[p. 3] C_1,C_2,... are designated computable positive constants depending only on a_0,...,a_d and possibly the small ε chosen later. R,R_1,j are defined in (11)-(14).
[p. 4] D is the gcd defined before (17); N without an argument denotes the radical in (18), in addition to the function N(k).

## Proofs
[p. 2] Proposition 1.
- Write P in terms of its coefficients.
(5) P(X) := a_0 X^d + a_1 X^(d-1) + ... + a_d.
- Multiply (1) by d^d a_0^(d-1); set c := d^d a_0^(d-1), y := a_0 d x, b_i := d^i a_0^(i-1) for i = 1,...,d.
(6) y^d + b_1 y^(d-1) + ... + b_d = c n!
[note: the printed b_i lacks the factor a_i required by the multiplication.]
- b_1 is a multiple of d; set z := y+b_1/d to remove the degree-(d-1) term; c_i are integer coefficients computable from a_i and d, i = 2,...,n <= (6).
(7) z^d + c_2 z^(d-2) + ... + c_d = c n!
(8) Q(X) := X^d + c_2 X^(d-2) + ... + c_d.
[note: the printed range for c_i ends at n, but (7)-(8) end at d.]

[p. 3]
- For sufficiently large |z|, the leading term dominates <= (8).
(9) |z|^d/2 < |Q(z)| < 2 |z|^d.
- There are C_1,C_2 such that for solutions (z,n) of (7),
(10) |d log |z| - log(n!)| < C_1, for |z| > C_2.
  <= (7), (9). Assume |z| > C_2, choosing C_2 large enough relative to C_1 that (10) implies n > c for such integers z,n.
- Define R ∈ Z[X] by
(11) Q(X) = X^d + R(X).
- Case R = 0:
(12) z^d = c n!
- No integer solutions (z,n) of (12) for n > 2c: the interval (n/2,n) contains a prime > c, appearing with exponent 1 in c n!; hence c n! cannot be a perfect power. Finiteness for R = 0 <= this bound, (10).
[note: c can be negative, so the printed n > 2c does not in general ensure the prime is coprime to c.]
- Case R != 0: take the largest j <= d with c_j != 0. Divide (7) by z^(d-j).
(13) z^j + c_2 z^(j-2) + ... + c_j = (c n!)/z^(d-j).
(14) R_1(X) := R(X)/X^(d-j) = c_2 X^(j-2) + ... + c_j ∈ Z[X].
- Choose constants C_3 and C_4 >= C_2 with
(15) 0 < |R_1(z)| < C_3 |z|^(j-2), for |z| > C_4.
- Can take C_3 := |c_2|+1. Assume |z| > C_4; rewrite (13) using (14).
(16) z^j + R_1(z) = (c n!)/z^(d-j).

[p. 4]
- Let D := gcd(z^d,R_1(z)); every prime dividing D divides c_j <= (14).
- Divide (16) by D.
(17) z^j/D + R_1(z)/D = (c n!)/(z^(d-j) D).
[note: the printed D uses z^d rather than z^j; D need not divide z^j, so the integrality of (17) and the coprimality required for ABC are not established.]
- Apply (4) to A := z^j/D, B := R_1(z)/D, C := (c n!)/(z^(d-j) D), with C_5 depending only on ε.
(18) |z|^j/D < C_5 N((z^j R_1(z) c n!)/D^3)^(1+ε).
- Denote the radical on the RHS of (18) by N.
[note: the radical argument printed in (18) omits the factor z^(d-j) in the denominator of ABC; (22) bounds the radical of the product of the three terms of (17), not necessarily the printed N.]
- Bound the radicals of the three terms of (17):
(19) N(z^j/D) <= N(z^j) <= |z|.
(20) N(R_1(z)/D) <= |R_1(z)|/D < C_3 |z|^(j-2)/D.
  <= (15).
(21) N((c n!)/(D z^(d-j))) <= N(c n!) = N(n!) = prod_(p<=n) p < 4^n.
  <= n > c, elementary estimate prod_(p<=n) p < 4^n.
[note: n > c alone need not imply N(c n!) = N(n!) when c < 0.]
- Multiply the bounds <= (19)-(21).
(22) N <= N(z^j/D) N(R_1(z)/D) N((c n!)/(D z^(d-j))) < C_3 |z|^(j-1) 4^n/D.
- Set C_6 := C_5 C_3^(1+ε). Then
(22.a) |z|^j/D < C_6 (|z|^(j-1) 4^n/D)^(1+ε) <= (18), (22).
(22.b) |z|^j < C_6 (|z|^(j-1) 4^n)^(1+ε)/D^ε <= C_6 |z|^((j-1)(1+ε)) 4^(n(1+ε)).
(23) |z|^(1+ε-εj) < C_6 4^(n(1+ε)).
- Choose ε := 1/(2d) <= 1/(2j).
(23.a) |z|^(1/2) < |z|^(1+ε-εj) < C_6 4^(n(1+ε)) <= (23).
(24) log |z| < C_7 n + C_8.

[p. 5]
- C_7 := 2(1+ε) log 4, C_8 := 2 log C_6 <= logarithms in (23.a).
- Set C_9 := d C_7, C_10 := d C_8 <= (24).
(25) d log |z| < C_9 n + C_10.
- Set C_11 := C_1+C_10.
(25.a) log(n!) < C_1 + d log |z| < C_9 n + C_11 <= (10), (25).
- n < C_12 <= (25.a), Stirling's formula.
- |z| < C_13 <= n < C_12, (10).
- Thus finitely many integer (x,n) in (1) <= both cases, the affine substitutions (6)-(7), and bounded |z| (including the excluded bounded-|z| cases).
[note: the constants are designated computable by the paper, but C_5 depends on the conjectural ABC constant; no explicit numerical bound for n is provided.]

## Computations
[p. 1] Cited computation [2]: among n < 10^9, the largest n for which (2) admits a positive integer x is 7. The method and running time are not given here. No new computation is reported.

## Remarks
[p. 1-2] Finiteness for (2) is presented as likely, possibly with no positive solutions for n > 7; its proof here is conditional. The paper generalizes Overholt's conditional result for (2) to all integer polynomials of degree at least 2, using full ABC instead of weak ABC.

## Cites
[p. 1-2] [1] Berend and Osgood 1992: density-zero result for (1).
[2] Berndt and Galway 2000: computational result for (2), n < 10^9.
[4] Dabrowski 1996: unconditional and weak-ABC conditional finiteness for the shifted square equation, as reported above.
[5] Erdos and Oblath 1937: no |x| > 1 solutions for P(X) = X^d ± 1, d >= 3 prime.
[7] Overholt 1993: weak ABC implies finiteness of solutions to (2).
