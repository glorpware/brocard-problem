L133 | pp 1-9 of 9 | done

# Explicit bounds for the diophantine equation A!B! = C!

## Results

[p. 1] (2) A!B! = C!. Nontrivial solution: positive integers, A <= B <= C-2. Conjecture (Surányi): only (6,7,10). Known: none other for C <= 10^6 [2]; C-B <= 5 loglog C [5]; C-B <= (1/log 2 + o(1)) loglog C [1]; solutions != (6,7,10) have C < 5(B-A) and B-A >= 10^6 [7].

[p. 2] For a nontrivial solution (A,B,C) != (6,7,10):

Theorem 1. For any real t > -1 - (1+2 loglog 2)/log 2 = -1.3851..., A <= log(B+1)/log 2 + 2 loglog(B+1)/log 2 + t when B is sufficiently large. Moreover A <= log(B+1)/log 2 + 2 loglog(B+1)/log 2 + 2.1221.

Theorem 2. For any real u > -(1+loglog 2)/log 2 = -0.9139..., C-B <= loglog(B+1)/log 2 + u when B is sufficiently large. Moreover C-B <= loglog(B+1)/log 2 + 1.819.

Theorem 3. For any real v < 1 + (2+3 loglog 2)/log 2 = 2.299..., B-A > C - log(C+1)/log 2 - 3 loglog(C+1)/log 2 + v when B is sufficiently large. Moreover B-A > C - log(C+1)/log 2 - 3 loglog(C+1)/log 2 - 3.9411.

[p. 3] Theorem 4. B >= 10^3000, and
- A <= log(B+1)/log 2 + 2 loglog(B+1)/log 2 - 1.3479,
- C-B <= loglog(B+1)/log 2 - 0.8803,
- B-A > C - log(C+1)/log 2 - 3 loglog(C+1)/log 2 + 2.2282.

Remark 5. Surányi's conjecture holds for C < 10^3000 (was 10^6).

The "moreover" parts use B >= 10^6, from [7].

## Notation

s_a(n): digit sum of n in base a. Ψ = Γ'/Γ. γ: Euler's constant.
A_t = log(B+1)/log 2 + 2 loglog(B+1)/log 2 + t.
R(A,B) = logΓ(A+B+2 - log(A+1)/log 2 - log(B+1)/log 2) - logΓ(A+1) - logΓ(B+1).

## Proofs

[p. 2] (3) C >= A+B+1 - log(A+1)/log 2 - log(B+1)/log 2
- v_p(n!) = (n - s_p(n))/(p-1) <= Legendre
- p = 2 in (2): s_2(A) + s_2(B) = A+B-C + s_2(C), s_2(C) >= 1; with Lemma 1 => (3)
- [note: the paper writes v_p(A), v_p(B), v_p(C) in this step where s_p is meant]

[p. 3] Lemma 1. For integers a >= 2, n >= 0: s_a(n) <= (a-1) log(n+1)/log a.
- s_a(n) = (a-1)b + r, 0 <= r <= a-2 => n >= sum_(i<b) (a-1)a^i + r a^b = (r+1)a^b - 1
- x - (a-1) log(x+1)/log a is convex, 0 at x = 0 and x = a-1 => <= 0 on [0, a-1] => r <= (a-1) log(r+1)/log a
- => s_a(n) <= (a-1) log((r+1)a^b)/log a <= (a-1) log(n+1)/log a

Gamma facts ([3] pp. 15, 22):
- (4) Ψ(z) = -γ + sum_(k>=0) (1/(k+1) - 1/(z+k)); Ψ'(z) = sum_(k>=0) 1/(z+k)^2
- (5) logΓ(x) = (x - 1/2) log x - x + log(2π)/2 + 2 int_0^inf arctan(t/x)/(e^(2πt) - 1) dt
- (6) 0 <= logΓ(x) - x(log x - 1) - log(2π/x)/2 <= 1/(12x) <= (5), 0 <= arctan(t/x) <= t/x
- (7) -1/(12x^2) <= Ψ(x) - log x + 1/(2x) <= 0 <= (5) differentiated, 0 <= 1/(t^2+x^2) <= 1/x^2

[p. 4] Lemma 2. For real t > -1 - (1+2 loglog 2)/log 2 = -1.3851... there is C(t,B+1) with R(A_t,B) >= C(t,B+1) log(B+1) and lim_(B->inf) C(t,B+1) = t + 1 + (1+2 loglog 2)/log 2 > 0. Moreover C(2.1221,B+1) > 0 for B >= 10^6.
- B >= 2: log(A_t+1) <= loglog(B+1) - loglog 2 + (2 loglog(B+1) + (t+1) log 2)/log(B+1)
- => the argument of the first logΓ in R(A_t,B) is > B+1 for B >= 35
- B >= 35, mean value with Ψ increasing (4), then (7): logΓ(that argument) - logΓ(B+1) >= (loglog(B+1)/log 2 + t + 1 + loglog 2/log 2 + φ_1(t,B+1)) log(B+1), where
  φ_1(t,x) = -(2 loglog x + (t+1) log 2)/(log 2 log x) - (1/log x)(1/(2x) + 1/(12x^2))(loglog x/log 2 + t + 1 + loglog 2/log 2 - (2 loglog x + (t+1) log 2)/(log 2 log x))
- (6) => logΓ(x) <= x(log x - 1) for x >= 6.448; A_t >= 6.448 for B >= 23 and every allowed t =>
  logΓ(A_t+1) <= (loglog(B+1)/log 2 - (1+loglog 2)/log 2 + φ_2(t,B+1)) log(B+1), where
  φ_2(t,x) = (2 loglog x + (t+1) log 2)/(log 2 log x) * (loglog x - loglog 2 + (2 loglog x + (t+1) log 2)/log x)
- subtract, B >= 35: C(t,B+1) = t + 1 + (1+2 loglog 2)/log 2 + φ_1(t,B+1) - φ_2(t,B+1); φ_1, φ_2 -> 0 => the limit
- t >= -1, x >= 10^6: -C(t,x) <= an explicit function decreasing in x [omitted: its formula, with constants 0.2634 + 0.0672(t+1), p. 6] => C(2.1221,10^6) > 0.000016

[p. 6] Lemma 3. If (A,B,C) solves (2) then R(A,B) <= 0; R is increasing in A for 1 <= A <= B.
- R(A,B) <= log C! - log A! - log B! = 0 <= (3), logΓ increasing
- ∂²R/∂A∂B = (1 - 1/((A+1) log 2))(1 - 1/((B+1) log 2)) Ψ'(...) >= 0 <= (4)
- => ∂R/∂A(A,B) >= ∂R/∂A(A,A) = γ/((A+1) log 2) + sum_(k>=0) (k/((A+1) log 2) + A + 1 - 2 log(A+1)/log 2 + 1/log 2) / ((k+A+1)(k+2A+2-2 log(A+1)/log 2)) > 0 when A+1 >= max(2 log(A+1)/log 2 - 1/log 2, log(A+1)/log 2), true for A >= 1

Theorem 1.
- Lemma 3 => R(Ā,B) > 0 implies A < Ā
- Lemma 2 => R(A_t,B) > 0 for large B (first part); B >= 10^6 [7] and C(2.1221,B+1) > 0 (second part)

[p. 7] Theorem 2.
- log A! = log(C!/B!) >= (C-B) log(B+1)
- A <= A_t and the bound on logΓ(A_t+1) in Lemma 2's proof => C-B <= loglog(B+1)/log 2 - (1+loglog 2)/log 2 + φ_2(t,B+1); φ_2 -> 0 (first part)
- each term of φ_2 is positive and decreasing for t >= -1, x >= 10^6; -(1+loglog 2)/log 2 + φ_2(2.1221,10^6) < 1.819 (second part)

Theorem 3.
- B-A = (C-A) - (C-B), Theorems 1 and 2 => B-A >= C - log(B+1)/log 2 - 3 loglog(B+1)/log 2 - 3.9411 => second part; first part the same way
- [note: the proof gives log(B+1); the statement has log(C+1), which is weaker since C > B]

[p. 8] Lemma 4. For a nontrivial solution with k = C-B in {2,3,...,20}: B = B_k(A) := ceil((A!)^(1/k) - (k+1)/2).
- A! = prod_(i=1..k) (B+i) = prod_i sqrt((B+i)(B+k+1-i)) < (B + (k+1)/2)^k <= AM-GM => B > (A!)^(1/k) - (k+1)/2
- MAPLE: prod_(i=1..k) (B+i) - (B + (k-1)/2)^k is a polynomial in B-1 with nonnegative coefficients and positive at B = 1, for 2 <= k <= 12 => B < (A!)^(1/k) - (k-1)/2
- [note: the statement says k <= 20, the proof checks only k <= 12; only k <= 12 is used below]

Theorem 4.
- Theorems 2, 3 with B <= 10^1000 => A <= 3346, k <= 12 => no solution for 10^6 <= B <= 10^1000 (Computations)
- B >= 10^1000: C(-1.2979,10^1000), φ_2(1.2979,10^1000) => A <= A_(-1.2979), C-B <= loglog(B+1)/log 2 - 0.8362
- 10^1000 <= B <= 10^3000 => A <= 9993, k <= 11 => no solution
- C(-1.3479,10^3000), φ_2(1.3479,10^3000) => the inequalities of Theorem 4
- [note: φ_2 is evaluated at +1.2979 and +1.3479 beside C at -1.2979 and -1.3479; the signs look inconsistent]

## Computations

[p. 8] MAPLE, 40000-digit precision (all digits of A!): A! != prod_(i=1..k) (B_k(A)+i) for all A <= 10000, 2 <= k <= 12; about 28 hours. With Lemma 4 this rules out every candidate with A <= 10000, k <= 12.

## Remarks

[p. 8] Only the 2-adic valuation (Lemma 1, applied to both A! and B!, rarely sharp for both) and Stirling are used; better orders of magnitude need more arithmetic input, e.g. p-adic valuations for p >= 3. A smarter search than the basic check above would push 10^3000 much further.

## Cites

- [1] Bhat, Ramachandra 2010: C-B <= (1/log 2 + o(1)) loglog C (improved by Theorem 2)
- [2] Caldwell 1994: no solution except (6,7,10) for C <= 10^6
- [3] Erdélyi et al. 1953, vol. 1, pp. 15, 22: (4), (5)
- [5] Erdős 1993: C-B <= 5 loglog C
- [7] Hajdu, Papp, Szakács 2018: solutions != (6,7,10) have B-A >= 10^6, C < 5(B-A); gives B >= 10^6
