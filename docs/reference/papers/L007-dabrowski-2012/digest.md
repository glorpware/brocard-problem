L007 | pp 1-6 of 6 | done

# On the Brocard–Ramanujan problem and generalizations

## Results

[p. 1] §1. Introduction.

(1) n! + 1 = y^2.

Conjecturally its only positive integer solutions (y,n) are (5,4), (11,5), (71,7). No others for n < 10^9 [2]; a weak ABC conjecture implies finitely many solutions [12].

(1.a) For fixed nonzero integer A, n! + A = y^2 has finitely many solutions if A is not a square; weak ABC implies finiteness if A is a square [5].

(2) n! + B^2 = y^2.

For 2 <= B <= 50 and n <= 10^5, [2] found 0 or 1 solution for each B; [14] found 27 values of B with at least two solutions.

(1.b) P(y) = n!, with P an integer polynomial of degree >= 2, is studied in [8]. More generally P(x) = H_n, with P an integer polynomial of degree >= 2 and (H_n) highly divisible; examples H_n = n! and H_n = p_1...p_n [1].

[p. 2] §2.1. Formulation of the conjecture.

(2.1.a) x^k ± 1 = p_1...p_n, k >= 2, has no integer solutions (Lucas [10]).

**Conjecture 1.** The equation

(3) y^2 - 1 = p_1^α_1 ... p_k^α_k

has exactly 28 solutions (y; α_1,...,α_k) in positive integers:

- (a) (3; 3).
- (b) (5; 3,1), (7; 4,1), (17; 5,2).
- (c) (11; 3,1,1), (19; 3,2,1), (31; 6,1,1), (49; 5,1,2), (161; 6,4,1).
- (d) (29; 3,1,1,1), (41; 4,1,1,1), (71; 4,2,1,1), (251; 3,2,3,1), (449; 7,2,2,1), (4801; 7,1,2,4), (8749; 3,7,4,1).
- (e) (769; 9,1,1,1,1), (881; 5,2,1,2,1), (1079; 4,3,1,2,1), (6049; 6,3,2,1,2), (19601; 5,4,2,2,2).
- (f) (3431; 4,1,1,3,1,1), (4159; 7,3,1,1,1,1), (246401; 8,6,2,1,1,2).
- (g) (1429; 3,1,1,1,1,1,1), (24751; 5,2,3,1,1,1,1), (388961; 6,4,1,4,1,1,1).
- (h) (1267111; 4,3,1,1,3,1,1,2).

The 21 solutions in (a)-(e) exhaust (3) for k <= 5, by elementary arguments and [4]. [p. 4] Computations of [9] confirm Conjecture 1 for k <= 25.

[p. 4] §2.2. Some applications.

(i) Conjecture 1 gives an exact description of the solutions of (2). Examples: B = 1: (y,n) = (5,4), (11,5), (71,7); B = 2: none; B = 3: (27,6); B = 4: none. Consequently, conjecturally at most one solution for each 2 <= B <= 50.

(ii) Ivorra-Kraus conjecture [7] as stated in the paper:

(2.2.a) ax^p + by^p = cz^p,

where p >= 5 is prime, a,b,c are pairwise coprime integers and a+b, a-b, b-a do not belong to cZ^2. There exists f(a,b,c) such that for p > f(a,b,c), (2.2.a) has no primitive solutions (x,y,z).

[note: The source prints cz^p here, but the title of [7] and Conjecture 2 below use the exponent 2.]

**Conjecture 2.** Let p_r be the rth prime. Assume p_1^α_1 ... p_r^α_r, with α_1,...,α_r positive integers, does not belong to the set of 28 numbers in Conjecture 1. There exists a positive constant f = f(p_1,...,p_r; α_1,...,α_r) such that for any prime p > f,

(2.2.b) x^p + (p_1^α_1 ... p_r^α_r)y^p = z^2

has no primitive solutions.

[p. 5] §2.3. Generalizations.

(i) Variant of Conjecture 1 for primitive P(y) in Z[y], degree >= 2, different from (x+a)^n; example P(y) = y^(2m) + 1, for which the variant is easily verified. Application: explicit description of solutions of P(y) = n! [8].

(ii) Marques [11]: F_1 F_2 ... F_n + 1 = F_m^2 has no solution in positive integers n,m. See Question in Remarks for the variant of (3).

[p. 5] §3. Sums of squares in the sequence n! + A.

Lagrange: every nonnegative integer is a sum of four integer squares. Here A is fixed positive (§1, p. 2).

§3.1. Sums of three squares.

(3.1.a) A natural number n is a sum of three integer squares iff n is not of the form 4^l (8k+7), k,l nonnegative integers [13, Chapter 11,4].

For any n != 3, n! + 1 is a sum of three squares; hence n! + 1 = x^2 + y^2 + z^2 has infinitely many nonnegative integer solutions.

**Theorem.**

(a) Assume 4 does not divide A and n >= 4. Then n! + A is a sum of three squares iff A ≡ 1,2 (mod 4) or A ≡ 3 (mod 8).

(b) Assume A = 8k + 4 and n >= 8. Then n! + A is a sum of three squares iff k != 4m + 3.

(c) Assume A = 8k and v_2(n!) >= 3 + v_2(A). Then n! + A is a sum of three squares iff k != 2^(2l-3)(8m+7).

§3.2. Sums of two squares.

(3.2.a) A natural number n is a sum of two integer squares iff each prime factor of n of the form 4m+3 has even exponent [13].

For n >= 4 and A ≡ 3,6,7 (mod 8), n! + A is not a sum of two squares.

## Notation

[p. 1] p_i: ith prime; (H_n): sequence of integers, highly divisible in (1.b). A: fixed integer shift; B: square-shift parameter in (2).

[p. 2] k: number of consecutive primes starting at 2 in (3); α_i: positive prime exponents; q_i: fixed primes in the auxiliary equations; α,β,γ,δ,ε: exponents of 2,3,5,7,11, respectively.

[p. 4] P(n): largest prime factor of n (distinct from the polynomial P in §1 and §2.3); primitive (x,y,z): xyz != 0 and gcd(x,y,z) = 1; cZ^2: c times an integer square.

[p. 5] (F_n)_(n>=1): Fibonacci sequence; v_2: 2-adic valuation.

## Proofs

[p. 2] §2.1. Conjecture 1, verification for k <= 5.

- (2.1.b) q_1^α_1 ... q_s^α_s - q_(s+1)^α_(s+1) ... q_t^α_t = 1, q_1,...,q_t fixed primes: auxiliary families <= elementary considerations and Theorems 1-3 of [4].
- k = 1,2: included in the verification, but no details supplied by the paper.
- k = 3: y^2 - 1 = 2^α 3^β 5^γ => one of the following three equations:
  (2.1.c) 2^(α-2) - 3^β 5^γ = ±1;
  (2.1.d) 3^β - 2^(α-2) 5^γ = ±1;
  (2.1.e) 5^γ - 2^(α-2) 3^β = ±1.
- (2.1.c), sign -: no solution <= reductions mod 3 and mod 5.
- (2.1.c), sign +: α = 2t <= reductions mod 3 and mod 5.
- [p. 3] (α,β,γ) = (6,1,1), y = 31 <= preceding case (paper gives no further intermediate steps).
- (2.1.d), γ = 1 or 2: two solutions, 3^4 - 2^4 * 5 = 1, 3^2 - 2 * 5 = -1.
- (2.1.d), γ >= 3: use 3^β x^n - 2^(α-2)y^n = ±1 and [4, Theorem 1].
- (2.1.e): similarly, 5^2 - 2^3 * 3 = 1 and 5 - 2 * 3 = -1.
- k = 4: seven equations:
  - (i) 2^(α-2) - 3^β 5^γ 7^δ = ±1.
  - (ii) 3^β - 2^(α-2) 5^γ 7^δ = ±1.
  - (iii) 5^γ - 2^(α-2) 3^β 7^δ = ±1.
  - (iv) 7^δ - 2^(α-2) 3^β 5^γ = ±1.
  - (v) 2^(α-2) 3^β - 5^γ 7^δ = ±1.
  - (vi) 2^(α-2) 5^γ - 3^β 7^δ = ±1.
  - (vii) 2^(α-2) 7^δ - 3^β 5^γ = ±1.
- (iii),(iv),(v) <= [4] directly; (i),(ii),(vi),(vii) require additional equations before [4].
- (i), sign -: no solution <= reductions mod 3 and mod 5.
- (i), sign +: α even; reduce to six equations 2^m - 3^β = ±1, 2^m - 5^γ = ±1, ..., 2^m - 5^γ 7^δ = ±1, then [4].
- k = 5: 15 equations, from 2^(α-2) - 3^β 5^γ 7^δ 11^ε = ±1, ..., to 7^δ 11^ε - 2^(α-2) 3^β 5^γ ± 1. [note: The source lacks an equality sign in the last displayed expression.]
- First equation, sign -: no solution.
- First equation, sign +: reduce to 14 equations, 2^t - 3^β = ±1, ..., 2^t - 7^δ 11^ε = ±1 (first ten); then 2^t - 3^β 5^γ 7^δ = ±1, 2^t - 3^β 5^γ 11^ε = ±1, 2^t - 3^β 7^δ 11^ε = ±1, 2^t - 5^γ 7^δ 11^ε = ±1.
- First ten <= [4] directly; each remaining four leads to six equations to which [4] applies.
- Alternative k = 5 method (MWRANK and MAGMA), example:
  (2.1.f) 5^c - 2^a 3^b 7^d 11^e = -1, a,b,c,d,e positive integers.
- a = 1 <= (2.1.f); c odd <= mod 3; c = 6m+3 <= mod 7; b+d odd <= mod 5.
- Four auxiliary equations result:
  - (i) x^3 - 2*7 y^2 = -1; Y^2 = X^3 + 14^3 has integral points (-7,±49), (70,±588), (-14,0) <= MAGMA.
  - (ii) x^3 - 2*7*11 y^2 = -1; Y^2 = X^3 + 11^3 * 14^3 has integral points (330,±6292), (-7,±1911), (-154,0) <= MAGMA.
  - [p. 4] (iii) x^3 - 2*3 y^2 = -1; Y^2 = X^3 + 6^3 has rank 0 <= MWRANK; hence only integral point (-6,0), according to the paper.
  - (iv) x^3 - 2*3*11 y^2 = -1; Y^2 = X^3 + 66^3 has rank 0 <= MWRANK; hence only integral point (-66,0), according to the paper.
- No positive integer solution to (2.1.f) <= collect (i)-(iv). [note: The paper does not spell out the back-substitution or torsion checks for the rank-zero curves.]
- The 21 solutions (a)-(e) exhaust k <= 5 <= preceding method. [note: The paper gives selected examples, not the full case calculations for k = 4,5 or the full application of [4]. No completeness proof for arbitrary k is given.]

[p. 4] §2.2. Applications.

- (i) Exact description of (2), examples and the bound of one solution for 2 <= B <= 50 <= Conjecture 1 (as asserted by the author); consistent with [2]. [note: No reduction proving this implication is supplied in the paper.]
- (ii) Conjecture 2 <= combine Ivorra-Kraus conjecture [7] and Conjecture 1. [note: No detailed derivation is supplied; see the exponent discrepancy in (2.2.a).]

[p. 5] §2.3. Generalizations.

- Polynomial example and its application are stated without further proof; Fibonacci equation is excluded by [11].

[p. 5] §3.1. Three-square Theorem.

- n! + 1 representable for n != 3, and infinitely many nonnegative integer solutions <= criterion (3.1.a).
- Theorem (a)-(c) <= criterion (3.1.a). [note: The paper states the three cases without displaying their separate derivations.]

[p. 5] §3.2. Two-square exclusion.

- n! + A not a sum of two squares for n >= 4 and A ≡ 3,6,7 (mod 8) <= criterion (3.2.a) (as stated; no further steps supplied).

## Computations

[p. 1] [2]: numerical search (1), n < 10^9; only three known solutions. Search (2), 2 <= B <= 50, n <= 10^5; zero or one solution per B. [14]: 27 values of B with >= 2 solutions to (2); range not stated.

[p. 2] Verification k <= 5: elementary case reductions plus [4], Theorems 1-3; 21 solutions (a)-(e). [p. 3-4] Alternative example (2.1.f): MAGMA enumerates integral points in (i),(ii), MWRANK computes ranks in (iii),(iv); excludes positive solutions as above. No commands, versions or running times reported.

[p. 4] M. Wieczorek: numerical search (3), y <= 10^8; seven additional solutions (f)-(h). No algorithm or running time reported.

[p. 4] Luca-Najman [9]: all solutions to P(x^2-1) < 100; confirms (3) for k <= 25. No algorithm or running time given in this paper.

[p. 6] All n <= 50 listed for which n! + 1 is a sum of two squares: 1,4,5,7,8,11,12,17,25,26,27,28,29,37,38,41,48. No algorithm or running time reported.

## Remarks

[p. 2] §2.1. Remark.
(i) Conjecture 1 concerns y^2 - 1 = H_n with (H_n) not highly divisible.
(ii) Unknown whether ABC implies finiteness of positive integer solutions of (3).
(iii) Conjecture 1 seems unattackable at present (as of the paper).

[p. 4] §2.2(i). Remark. The exact description of solutions of (2) also follows from a (weak) effective ABC conjecture of Browkin [3].

[p. 5] §2.3(ii). Question. Describe all positive integer solutions (m; α_1,...,α_k) of

(2.3.a) F_m^2 - 1 = F_(p_1)^α_1 ... F_(p_k)^α_k.

[p. 5] §3.1. Question. Describe the nonnegative integer solutions of n! + A = x^2 + y^2 + z^2 (A fixed).

[p. 5-6] §3.2. The remaining residue cases beyond the exclusion in Results are harder.

Question. Is the set of integer solutions of n! + 1 = x^2 + y^2 infinite?

Question. Describe the nonnegative integer solutions of n! + A = x^2 + y^2 (A fixed).

## Cites

[p. 6] References used above (numbers as in paper).

- [1] Berend and Harmse 2005: polynomial equations with highly divisible sequences.
- [2] Berndt and Galway 2000: numerical searches for (1) and (2).
- [3] Browkin 2008: weak effective ABC conjecture for the description of (2).
- [4] Bugeaud, Mignotte and Siksek 2008: Theorems 1-3 for multiparameter Diophantine equations, in particular Theorem 1 in the γ >= 3 case.
- [5] Dąbrowski 1996: finiteness for fixed nonzero shifts A, conditional on weak ABC for square A.
- [7] Ivorra and Kraus 2006: conjecture used for Conjecture 2.
- [8] Luca 2002: polynomial-factorial equation P(y) = n!.
- [9] Luca and Najman 2011: largest-prime-factor bound P(x^2-1) < 100.
- [10] Lucas 1878: impossibility of x^k ± 1 = p_1...p_n for k >= 2.
- [11] Marques 2011: Fibonacci version, no positive integer solutions.
- [12] Overholt 1993: weak ABC implies finiteness of (1).
- [13] Sierpiński 1987: three-square criterion (Chapter 11,4) and two-square criterion.
- [14] Ulas, submitted (no year given in source): 27 values of B with multiple solutions of (2).
