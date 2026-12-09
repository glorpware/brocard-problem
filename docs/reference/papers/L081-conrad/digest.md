L081 | pp 1-9 of 9 | done
# Pell's Equation, I

## Results
[p. 2]

- Theorem 2.3 (Lagrange, 1768). For every positive nonsquare integer d, x^2 - dy^2 = 1 has a nontrivial solution.
- [p. 3] Theorem 3.1. Triangular-square numbers correspond to positive integral solutions x, y of x^2 - 2y^2 = 1.
- [p. 5] Theorem 4.1. If X^2 - dY^2 = 1 has solutions (x,y) and (x',y'), the coefficients of (x + y sqrt(d))(x' + y' sqrt(d)) also form a solution.
- [p. 5] Corollary 4.2. If (x,y) solves X^2 - dY^2 = 1, the coefficients of (x + y sqrt(d))^n also solve it for every n in Z. In particular a nontrivial solution implies infinitely many solutions.
- [p. 6] Lemma 5.1. If x^2 - dy^2 = 1 and x + y sqrt(d) > 1, then x > 1 and y > 0.
- [p. 6] Lemma 5.2. Suppose x^2 - dy^2 = 1 and a^2 - db^2 = 1, where a,b >= 0. Then a + b sqrt(d) < x + y sqrt(d) <=> a < x and b < y.
- [p. 6] Theorem 5.3. Suppose x^2 - dy^2 = 1 has a positive integral solution (x_1,y_1) with y_1 minimal among positive integral solutions. Every integral solution is generated, up to sign, by x + y sqrt(d) = ±(x_1 + y_1 sqrt(d))^n for some n in Z and some sign.
- [p. 8] Theorem 6.4. Finding positive integers a,b satisfying (6.1) is equivalent to solving x^2 - 6y^2 = 3 in positive integers x,y other than (3,1).

(6.1) a^2 + (a+1)^2 = b^2 + (b+1)^2 + (b+2)^2

## Notation
[p. 1]

- d: positive nonsquare integer throughout Pell's equation x^2 - dy^2 = 1. Solutions (x,y) are integral. Trivial solutions (±1,0) are exactly those with x = ±1 or y = 0; positive solutions have x,y > 0.
- [p. 2] A triangular number is a positive integer representable by dots in an equilateral triangle; more generally for k >= 3, a k-gonal number is one representable by dots in a regular k-gon. The first term 1 is degenerate; successive triangular numbers add a side.
- [p. 3] T_n, S_n, P_n: nth triangular, square and pentagonal numbers. Their arithmetic-progression definitions and closed forms are

(3.a) T_n = 1 + 2 + ... + n = sum_(k=1..n) k = n(n+1)/2.

(3.b) S_n = 1 + 3 + ... + (2n-1) = sum_(k=1..n) (2k-1) = n^2.

(3.c) P_n = 1 + 4 + ... + (3n-2) = sum_(k=1..n) (3k-2) = n(3n-1)/2.

- A triangular-square number is a positive integer equal to T_m and S_n for some m,n; a square-pentagonal number is one equal to S_m and P_n for positive integers m,n.
- [p. 5] The coefficients of x + y sqrt(d), x,y in Z, are x and y.
- [p. 6] (x_1,y_1): positive solution of x^2 - dy^2 = 1 with y_1 minimal; x_1 is also minimal by Lemma 5.2.
- [p. 7] x^2 - dy^2 = n, n in Z minus {0}, is a generalized Pell equation; n = -1 is a negative Pell equation.

## Proofs
[p. 1]

### §1. Introduction

- Nontrivial solution can be made positive <= change the sign of x or y as needed.
- If d = c^2 with c in Z (d positive), x^2 - dy^2 = x^2 - (cy)^2 = 1 => x = ±1, y = 0 <= only squares differing by 1 are 0 and 1.

### §2. Examples of solutions
[p. 1]

(2.a) x^2 = dy^2 + 1.

- Test y = 1,2,3,... until dy^2 + 1 is a perfect square, whose positive square root is x.

**Example 2.1.**
- For d = 2 and 1 <= y <= 15, the square values occur at y = 2 and 12: 2y^2 + 1 = 9 = 3^2 and 289 = 17^2, giving (3,2) and (17,12) <= (2.a); table in Computations.

**Example 2.2.**
- For d = 3 and 1 <= y <= 15, square values occur at y = 1,4,15, giving (2,1), (7,4), (26,15) <= (2.a); table in Computations.

**Theorem 2.3 (Lagrange, 1768).** [p. 2]
- Statement in Results. Proof deferred by the author to Part II.
- The search (2.a) terminates for every positive nonsquare d <= Theorem 2.3; no bound on search duration supplied here.
- Minimal positive solutions can be very large even relative to d, notably d = 13 versus 12,14 and d = 61,109 versus neighboring values (see Computations).

### §3. Triangular-square numbers
[p. 2]

- Triangular, square and pentagonal sequences start respectively 1,3,6,10; 1,4,9,16; 1,5,12,22 <= diagrams showing successive dot configurations.
- [p. 3] (3.a)-(3.c) <= sum of terms in an arithmetic progression.
- Besides 1, 36 = T_8 = S_6 (first ten values in Computations).
[omitted: illustrative dot diagrams, pp. 2-3; values and arithmetic definitions retained.]

**Theorem 3.1.** [pp. 3-4]
- Statement in Results.
- T_m = S_n <=> m(m+1)/2 = n^2 <=> m^2 + m = 2n^2 <= (3.a), (3.b).
- m^2 + m = 2n^2 <=> (m+1/2)^2 - 1/4 = 2n^2 <=> (2m+1)^2 - 1 = 2(2n)^2 <=> (2m+1)^2 - 2(2n)^2 = 1 <= complete the square.
- All steps reversible: with x = 2m+1 odd and y = 2n even, T_((x-1)/2) = S_(y/2) <=> x^2 - 2y^2 = 1.
- m >= 1 corresponds to x >= 3, but x > 0 suffices <= x = 1 forces y = 0, not positive.
- x^2 = 2y^2 + 1 => x odd; write x = 2m+1 with m in Z.
- 4m^2 + 4m + 1 - 2y^2 = 1 => y^2 = 2m^2 + 2m => y even.
- Thus both parity constraints are automatic, yielding the desired correspondence for positive x,y.

**Example 3.2.** [p. 4]
- (3,2), (17,12) solve x^2 - 2y^2 = 1 => (m,n) = (1,1),(8,6) <= x = 2m+1, y = 2n.
- T_1 = S_1 = 1; T_8 = S_6 = 36.

**Square-pentagonal exercise.** [p. 4]
- Finding S_m = P_n for positive integers m,n is equivalent to solving x^2 - 6y^2 = 1 in positive integers with x one less than a multiple of 6. The derivation is left as practice by the author.
- First three positive solutions: (5,2), (49,20), (485,198). Only first and third satisfy x ≡ -1 (mod 6); they give 1 = S_1 = P_1 and 9801 = S_99 = P_81, respectively.

### §4. New solutions from old solutions
[p. 4]

(4.1) 17 + 12 sqrt(2) = (3 + 2 sqrt(2))^2.

(4.2) (3 + 2 sqrt(2))^3 = 99 + 70 sqrt(2), (3 + 2 sqrt(2))^4 = 577 + 408 sqrt(2), (3 + 2 sqrt(2))^5 = 3363 + 2378 sqrt(2).

- (99,70), (577,408), (3363,2378) all solve x^2 - 2y^2 = 1.

(4.3) 7 + 4 sqrt(3) = (2 + sqrt(3))^2 and 26 + 15 sqrt(3) = (2 + sqrt(3))^3.

(4.4) (x + y sqrt(d))(x' + y' sqrt(d)) = (xx' + dyy') + (xy' + yx') sqrt(d).

- [p. 5] Closure under multiplication <= both xx' + dyy' and xy' + yx' are integers. Analogue for d = -1: (x+yi)(x'+y'i) = (xx'-yy') + (xy'+yx')i.
- Footnote 1: replacing sqrt(d) by cube_root(2) need not yield closure: (1 + cube_root(2))(1 - cube_root(2)) = 1 - cube_root(4) != x + y cube_root(2) for any x,y in Z.
- Uniqueness of coefficients: x + y sqrt(d) = x' + y' sqrt(d) with all coefficients integral and y != y' => sqrt(d) = (x-x')/(y'-y) rational, contradiction <= d nonsquare. Hence y = y' and x = x'.

**Theorem 4.1.** [p. 5]
- Statement in Results.
- (xx + dyy')^2 - d(xy' + yx')^2 = (x^2 x'^2 + 2dxx'yy' + d^2 y^2 y'^2) - d(x^2 y'^2 + 2xx'yy' + y^2 x'^2) <= expansion as printed from (4.4). [note: the first xx is printed without the prime; the coefficient in (4.4) is xx'.]
- = x^2 x'^2 + d^2 y^2 y'^2 - dx^2 y'^2 - dy^2 x'^2 <= cancel cross terms.
- = x^2(x'^2 - dy'^2) - dy^2(x'^2 - dy'^2) = x^2 - dy^2 = 1 <= both input pairs are solutions.

**Corollary 4.2.** [p. 5]
- Statement in Results.
- n >= 1: coefficients of (x + y sqrt(d))^n are solutions <= repeated Theorem 4.1.
- If (x,y) != (±1,0), x + y sqrt(d) != ±1; powers for n >= 1 distinct => infinitely many solutions.
- n < 0: put n = -N and (x + y sqrt(d))^N = x_N + y_N sqrt(d), x_N,y_N in Z; x_N^2 - dy_N^2 = 1 <= positive-power case.
- (x + y sqrt(d))^(-N) = 1/(x_N + y_N sqrt(d)) = (x_N - y_N sqrt(d))/(x_N^2 - dy_N^2) = x_N - y_N sqrt(d) <= rationalize; (x_N,-y_N) solves Pell.
- n = 0: coefficients are (1,0).

**Example 4.3.** [p. 5]
- (3 + 2 sqrt(2))^4 = 577 + 408 sqrt(2) => (3 + 2 sqrt(2))^(-4) = 577 - 408 sqrt(2) <= Corollary 4.2.
- Without the Pell condition negative powers need not have integral coefficients: (5 + 2 sqrt(2))^(-1) = 5/17 - (2/17)sqrt(2).

### §5. All solutions to a Pell equation
[p. 6]

- Generally x + y sqrt(d) < x' + y' sqrt(d) is not equivalent to x < x' and y < y'; e.g. 1 + 2 sqrt(2) < 7 - sqrt(2).

**Lemma 5.1.** [p. 6]
- Statement in Results.

(5.a) 1/(x + y sqrt(d)) = x - y sqrt(d) whenever x^2 - dy^2 = 1.

- x + y sqrt(d) > 1 > x - y sqrt(d) > 0 <= (5.a).
- 2y sqrt(d) > 0 => y > 0 => y >= 1 <= first and last expressions compared; integrality.
- x > y sqrt(d) >= sqrt(d) > 1 <= positive conjugate, y >= 1.
- Pell hypothesis matters: 5 - sqrt(2) > 1 and -2 + 3 sqrt(2) > 1 are counterexamples without it.

**Lemma 5.2.** [p. 6]
- Statement in Results.
- a < x and b < y => a + b sqrt(d) < x + y sqrt(d) <= sqrt(d) > 0.
- Conversely, a + b sqrt(d) < x + y sqrt(d); a >= 1 <= a >= 0 and a^2 - db^2 = 1 exclude a = 0.
- x + y sqrt(d) > 1 => x,y positive <= a >= 1, b >= 0 and Lemma 5.1.
- x - y sqrt(d) < a - b sqrt(d) <= reciprocate positive quantities using (5.a).
- (a+x) + (b-y)sqrt(d) < (a+x) + (y-b)sqrt(d) <= add inequalities.
- b-y < y-b => 2b < 2y => b < y <= subtract a+x and divide by sqrt(d).
- a^2 = 1 + db^2 < 1 + dy^2 = x^2 => a < x <= nonnegative b, positive a,x.

**Theorem 5.3.** [pp. 6-7]
- Statement in Results.
- Coefficients of (x_1 + y_1 sqrt(d))^n for n in Z solve Pell <= Corollary 4.2; negation also solves it. [note: the source's forward implication prints -(x + y sqrt(d))^n for the negated power, instead of using the subscripted coefficients as in the preceding sentence.]
- Conversely let x,y be integers with x^2 - dy^2 = 1. First assume both positive: x + y sqrt(d) > 1, and powers (x_1 + y_1 sqrt(d))^n for n = 0,1,2,... increase from 1 to inf.

(5.1) (x_1 + y_1 sqrt(d))^n <= x + y sqrt(d) < (x_1 + y_1 sqrt(d))^(n+1), for some integer n >= 0.

- 1 <= (x + y sqrt(d))(x_1 + y_1 sqrt(d))^(-n) < x_1 + y_1 sqrt(d) <= divide (5.1) by (x_1 + y_1 sqrt(d))^n.
- [p. 7] The coefficients of (x + y sqrt(d))(x_1 - y_1 sqrt(d))^(-n) are a Pell solution <= Theorem 4.1, Corollary 4.2. The paper sets this product equal to a + b sqrt(d) for a,b in Z and obtains (5.2). [note: the printed conjugate factor has exponent -n, inconsistent with the preceding divided inequality; (5.a) gives (x_1 + y_1 sqrt(d))^(-n) = (x_1 - y_1 sqrt(d))^n.]

(5.2) 1 <= a + b sqrt(d) < x_1 + y_1 sqrt(d).

- If 1 < a + b sqrt(d), then a,b > 0 <= Lemma 5.1.
- b < y_1 <= (5.2), Lemma 5.2; contradiction to minimal y_1.
- Hence 1 = a + b sqrt(d) => x + y sqrt(d) = (x_1 + y_1 sqrt(d))^n (using the quotient in the divided inequality).
- n != 0, hence n >= 1 <= x >= 1, y >= 1.
- If x,y are not both positive, α := x + y sqrt(d) is not in (1,inf) <= Lemma 5.1.
- If α != ±1, then α in (0,1), (-1,0), or (-inf,-1); exactly one of 1/α, -1/α, -α lies in (1,inf).
- 1/α = x - y sqrt(d), -1/α = -x + y sqrt(d), -α = -x - y sqrt(d); each has Pell-solution coefficients <= (5.a), sign changes.
- The number in (1,inf) has positive coefficients <= Lemma 5.1; therefore ±α^(±1) = (x_1 + y_1 sqrt(d))^N for some N >= 1 and appropriate signs <= positive case.
- Thus α = ±(x_1 + y_1 sqrt(d))^(±N); α = ±1 covered by N = 0.

**Example 5.4.** [p. 7]
- Least-y positive solution for d = 2 is (3,2); all positive solutions are the coefficients of (3 + 2 sqrt(2))^n, n >= 1 <= Theorem 5.3.

**Example 5.5.** [p. 7]
- Least-y positive solution for d = 3 is (2,1); all positive solutions are the coefficients of (2 + sqrt(3))^n, n >= 1 <= Theorem 5.3.

**Example 5.6.** [p. 7]
- Least-y positive solution for d = 5 is (9,4); all positive solutions are the coefficients of (9 + 4 sqrt(5))^n, n >= 1 <= Theorem 5.3.

### §6. Generalized Pell equations
[p. 7]

(6.a) x^2 = dy^2 + n, n in Z minus {0}.

- Search y = 1,2,... until dy^2 + n is a square. For n = -1 and 1 <= y <= 15, d = 2 gives (1,1),(7,5); d = 3 gives no solutions (tables in Computations). Modular contradictions can establish nonexistence of integral solutions, not merely failure of a finite search.

**Example 6.1.** [p. 8]
- x^2 - 3y^2 = -1 => x^2 ≡ -1 (mod 3), impossible <= squares mod 3 are 0,1. Thus no integral solution.

**Example 6.2.** [p. 8]
- x^2 - 5y^2 = 2 => x^2 ≡ 2 (mod 5), impossible. Likewise x^2 - 5y^2 = 3 and x^2 - 5y^2 = 7 have no integral solution by reduction mod 5.

**Example 6.3.** [p. 8]
- x^2 - 5y^2 = 6 => x^2 ≡ 6 (mod 5), which has solutions; no contradiction.
- Reduce mod 3 instead: x^2 - 5y^2 ≡ 0 (mod 3) => x^2 ≡ 5y^2 ≡ 2y^2 (mod 3).
- Only solution mod 3 is (0,0) <= squares mod 3 are 0,1 and one can be twice the other only when both are 0.
- 3 | x and 3 | y => 9 | (x^2 - 5y^2) => 9 | 6, contradiction. No integral solution.

**Theorem 6.4.** [p. 8]
- Statement and (6.1) in Results.
- (6.1) <=> 2a^2 + 2a + 1 = 3b^2 + 6b + 5 <=> 2(a^2+a) = 3(b^2+2b)+4 <= expand and collect.
- <=> 2((a+1/2)^2 - 1/4) = 3((b+1)^2 - 1) + 4 <= complete squares.
- <=> (2a+1)^2 - 1 = 6((b+1)^2 - 1) + 8 <=> (2a+1)^2 - 6(b+1)^2 = 3.
- Steps reversible: a,b >= 1 <=> x^2 - 6y^2 = 3 with odd x = 2a+1 >= 3 and y = b+1 >= 2.
- x^2 = 6y^2 + 3 odd => x odd, so parity condition automatic.
- The omitted positive solution in the statement is (3,1).

**Multiplication with a Pell solution.** [p. 8]
- If x + y sqrt(d) corresponds to a solution of x^2 - dy^2 = n, its product with a number corresponding to a solution of x^2 - dy^2 = 1 gives a further solution of x^2 - dy^2 = n (in the coefficients). Proof analogous to Theorem 4.1; details left to reader.

**Example 6.5.** [pp. 8-9]
- (3,1) solves x^2 - 6y^2 = 3 and (5,2) solves x^2 - 6y^2 = 1.
- (3 + sqrt(6))(5 + 2 sqrt(6)) = 27 + 11 sqrt(6) => (27,11) solves x^2 - 6y^2 = 3; check 27^2 - 6*11^2 = 3.
- 2a+1 = 27 => a = 13; b+1 = 11 => b = 10; hence 13^2 + 14^2 = 10^2 + 11^2 + 12^2 <= (6.1), Theorem 6.4.
- [p. 9] Mental calculation in Figure 1 (Bogdanov-Belsky, 1895): (10^2+11^2+12^2+13^2+14^2)/365 = 2(13^2+14^2)/365 = 2(169+196)/365 = 2*365/365 = 2 <= preceding identity, so compute only two squares instead of five.
[omitted: reproduction of painting, p. 9; mathematical blackboard exercise and method retained.]

## Computations
[p. 1]

Search method for Pell and generalized Pell equations: tabulate dy^2 + 1 or dy^2 + n for positive integers y; mark perfect squares and take x as the positive square root. No implementation or timings reported.

Examples 2.1-2.2, y = 1,...,15:

| y | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2y^2+1 | 3 | 9 | 19 | 33 | 51 | 73 | 99 | 129 | 163 | 201 | 243 | 289 | 339 | 393 | 451 |
| 3y^2+1 | 4 | 13 | 28 | 49 | 76 | 109 | 148 | 193 | 244 | 301 | 364 | 433 | 508 | 589 | 676 |

Squares for d = 2: y = 2,12; for d = 3: y = 1,4,15.

[p. 2] Smallest positive solutions x,y for all nonsquare d from 2 to 24:

| d | x | y |
|---:|---:|---:|
| 2 | 3 | 2 |
| 3 | 2 | 1 |
| 5 | 9 | 4 |
| 6 | 5 | 2 |
| 7 | 8 | 3 |
| 8 | 3 | 1 |
| 10 | 19 | 6 |
| 11 | 10 | 3 |
| 12 | 7 | 2 |
| 13 | 649 | 180 |
| 14 | 15 | 4 |
| 15 | 4 | 1 |
| 17 | 33 | 8 |
| 18 | 17 | 4 |
| 19 | 170 | 39 |
| 20 | 9 | 2 |
| 21 | 55 | 12 |
| 22 | 197 | 42 |
| 23 | 24 | 5 |
| 24 | 5 | 1 |

Minimal positive solutions for larger d (illustrating extreme sizes):

| d | x | y |
|---:|---:|---:|
| 60 | 31 | 4 |
| 61 | 1766319049 | 226153980 |
| 62 | 63 | 8 |
| 108 | 1351 | 130 |
| 109 | 158070671986249 | 15140424455100 |
| 110 | 21 | 2 |

[p. 3] First ten polygonal numbers, from (3.a)-(3.c):

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| T_n | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 | 45 | 55 |
| S_n | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 | 100 |
| P_n | 1 | 5 | 12 | 22 | 35 | 51 | 70 | 92 | 117 | 145 |

[p. 4] Powers in (4.1)-(4.3) generate further Pell solutions; all values are in Proofs. Square-pentagonal examples also in Proofs.

[p. 7] Negative Pell equation, n = -1, y = 1,...,15:

| y | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2y^2-1 | 1 | 7 | 17 | 31 | 49 | 71 | 97 | 127 | 161 | 199 | 241 | 287 | 337 | 391 | 449 |
| 3y^2-1 | 2 | 11 | 26 | 47 | 74 | 107 | 146 | 191 | 242 | 299 | 362 | 431 | 506 | 587 | 674 |

Squares for d = 2: y = 1,5; none for d = 3. Example 6.1 proves no solution for d = 3 for any integer y.

## Remarks
[p. 2]

- Proof of Lagrange's existence theorem (Theorem 2.3) is deferred to Part II; search for a positive Pell solution terminates but can require very large y.
- [p. 4] Exercise: prove the square-pentagonal correspondence; work out the example solutions (stated in Proofs).
- [p. 8] Exercise: prove the generalized Pell multiplication rule by the method of Theorem 4.1.
- [p. 9] The painting application replaces five squarings by two using the equal sums of squares; no open conjecture or explicit algorithmic improvement beyond the paper's methods is stated.

## Cites
[p. 2]

- Lagrange, 1768: existence of a nontrivial solution for every positive nonsquare d (Theorem 2.3). The proof is deferred to Part II; the source gives no numbered reference for it.
