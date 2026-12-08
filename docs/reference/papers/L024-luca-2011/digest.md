L024 | pp 1-10 of 10 | done
# On the largest prime factor of x^2-1

## Results

[p. 1] Problem: determine all positive integers x satisfying

(1) P(x^2-1)<100.

[p. 6] **Theorem 1.**
- a) The largest three solutions of (1): x=19182937474703818751, 332110803172167361, 99913980938200001.
- b) The largest solution of P(x^4-1)<100: x=4217.
- c) The largest solution of P(x^6-1)<100: x=68.
- d) The largest n for which P(x^(2n)-1)<100 has an integer solution x>1: n=10, the solution being x=2.
- d) The largest n for which P(x^(2n)-1)<100 has an integer solution x>2: n=6, the solution being x=6.
- e) (1) has 16167 solutions.
- f) The greatest power n of the fundamental Pell solution (x_1+y_1 sqrt(d))^n leading to a solution of (1) is (2+sqrt(3))^18, i.e. n=18 for d=3. This d also gives the most solutions, namely 10.

[note: the source labels both exponent assertions d). The uploaded source is arXiv:1005.1533v1; the supplied citation reports an erratum to the computation. The erratum is not supplied; all results below are those of this version.]

[p. 6-7] **Theorem 2.** Write (1) as

(4.a) x^2-1=2^(a_1)*...*97^(a_25).

- a) The solution with the largest number of a_i!=0 is x=9747977591754401; 17 of the a_i are nonzero.
- b) The solution with the largest sum_(i=1..25) a_i is x=19182937474703818751; sum_(i=1..25) a_i=47.
- c) The single largest a_i among all solutions is a_1=27, corresponding to x=4198129205249.

[p. 7] **Conjecture 3.** (Dabrowski [4].) For the first k primes p_1,...,p_k the Diophantine equation

(4.b) x^2-1=p_1^(α_1)*...*p_k^(α_k)

has exactly 28 solutions (x;α_1,...,α_k) in positive integers, as follows:
- a) (3;3).
- b) (5;3,1), (7;4,1), (17;5,2).
- c) (11;3,1,1), (19;3,2,1), (31;6,1,1), (49;5,1,2), (161;6,4,1).
- d) (29;3,1,1,1), (41;4,1,1,1), (71;4,2,1,1), (251;3,2,3,1), (449;7,2,2,1), (4801;7,1,2,4), (8749;3,7,4,1).
- e) (769;9,1,1,1,1), (881;5,2,1,2,1), (1079;4,3,1,2,1), (6049;6,3,2,1,2), (19601;5,4,2,2,2).
- f) (3431;4,1,1,3,1,1), (4159;7,3,1,1,1,1), (246401;8,6,2,1,1,2).
- g) (1429;3,1,1,1,1,1,1), (24751;5,2,3,1,1,1,1), (388961;6,4,1,4,1,1,1).
- h) (1267111;4,3,1,1,3,1,1,2).

[4] proves Conjecture 3 for k<=5.

[p. 7] **Theorem 4.** Conjecture 3 is true for k<=25.

[p. 8] **Corollary 5.** Let t=19182937474703818751 and s=473599589105798 be the largest odd and largest even solutions of (1), respectively.
- a) The largest consecutive 100-smooth integers are x and x+1, where x=(t-1)/2 is the largest solution of P(x(x+1))<100.
- b) The largest consecutive even 100-smooth integers are t-1 and t+1.
- c) The largest consecutive odd 100-smooth integers are s-1 and s+1.
- d) The largest triangular 100-smooth integer is (t^2-1)/8.

[p. 8] **Corollary 6.** The largest integer x satisfying

(4.c) P(x(x+1)...(x+n))<100

for a given n is given by the table:

| n | x |
|---:|---:|
| 1 | 9591468737351909375 |
| 2 | 407498958 |
| 3 | 97524 |
| 4 | 7565 |
| 5 | 7564 |
| 6 | 4896 |
| 7 | 4895 |
| 8 | 284 |

## Notation

[p. 1] P(n): largest prime factor of integer n, with P(0)=P(±1)=1; only positive x are considered.

[p. 3] S={2,3,5,7,11,13,17,19,23,29,31,37,...,97}, all primes p<=100, |S|=25; p_i the ith prime in S; P(S) in the algorithm is the power set (not the largest-prime-factor function).

[p. 7] Positive integer n is K-smooth iff P(n)<=K.

[p. 1-3] d: squarefree Pell parameter; x_1+y_1 sqrt(d): fundamental solution of x^2-dy^2=1; x_n+y_n sqrt(d)=(x_1+y_1 sqrt(d))^n for positive integer n. η=x_1+y_1 sqrt(d), ζ=x_1-y_1 sqrt(d); u_n=y_n/y_1 (n>=0).

[p. 3-5] R_d: regulator of the ring of integers of Q(sqrt(d)); mR_d: multiple returned by Buchmann's algorithm (m=1 under GRH); ord_p y: p-adic valuation; z: S-part of y_m or y_i, as specified by the step; v=prod_(i=1..25) p_i. p_n/q_n in step 6: convergents of sqrt(d) (p_n there denotes the numerator). In logarithmic tests a≈b iff |a-b|<0.5.

## Proofs

[p. 1-2] **§1. Introduction: Pell reduction in the earlier methods [6,7].**
- [6]: 869 positive integer solutions of P(x(x+1))<=41; equivalent to odd positive y=2x+1 with P(y^2-1)<=41. [7]: 156 positive integer solutions of P(x^2+1)<100.
- For positive integer x with P(x^2±1)<=K, K=41 for -, K=100 for +, write

  (2) x^2±1=d y^2, d squarefree, P(dy)<=K.
- For -, 13 possible primes p<=41 divide d; for +, p<=100 and p=2 or p≡1 (mod 4), 12 possible primes.
- x^2-dy^2=∓1 <= (2).
- Possible x lie among first coordinates of solutions of at most 2^13-1=8191 Pell equations.
- For a fixed Pell equation, (y_n/y_1)_(n>=1) is a real-root Lucas sequence; for n>6, y_n has a prime factor >=n-1 <= Primitive Divisor Theorem [3], or the general Lucas-sequence result [1].
- It suffices to check the first 42 (respectively 100) x-components of the relevant Pell equations in [6] (respectively [7]).
- For (1), 25 primes p<100 => 2^25-1 equations x^2-dy^2=1, largest d of 37 decimal digits; some fundamental solutions have hundreds of millions of decimal digits. Continued fractions alone are too slow; compute a regulator multiple, then a compact fundamental-solution representation, then certify completeness without GRH (§3).

[p. 3] **§2. Application of the Primitive Divisor Theorem: finite search range for (1).**
- x^2-1=d y^2 <=> x^2-dy^2=1, with

  (2.a) d=2^(a_1)*3^(a_2)*...*97^(a_25), a_i∈{0,1} for i=1,...,25, not all zero <= (1).
- There are 2^25-1 choices of d. [note: the convention P(0)=1 admits x=1; the reduction and positive-power enumeration as written do not address this degenerate case.]
- (2.b) x_n+y_n sqrt(d)=η^n, x_n-y_n sqrt(d)=ζ^n; (x,y)=(x_n,y_n) for some positive integer n <= Pell equation.
- (2.c) x_n=(η^n+ζ^n)/2, y_n=(η^n-ζ^n)/(2 sqrt(d)) <= (2.b).
- (2.d) y_1 | y_n; u_n=y_n/y_1=(η^n-ζ^n)/(η-ζ), so (u_n)_(n>=0) is a Lucas sequence of the first kind with real roots η,ζ <= (2.c).
- n>12 => u_n has a primitive prime divisor p with p≡±1 (mod n) <= Carmichael [3].
- n>98 => some p>=101 divides u_n => n<=98 necessary for (1) <= (2.d), (2.a).
- [note: §1 states the real-root primitive-divisor bound for n>6; §2 invokes n>12. Both thresholds are retained.]

[p. 3-5] **§3. The algorithm: certification of the search.**
- For every d of (2.a), compute mR_d via Buchmann [2]; unconditionally a multiple of R_d, m=1 if GRH holds.
- Construct a compact representation of x_m+y_m sqrt(d) via [8]; see (3) and steps 2-4 in Computations.
- Compute z=prod_(i=1..25) p_i^(ord_(p_i) y_m) via modular arithmetic [9].
- Suppose m>1 and a missed solution y_k is S-smooth for some k not a multiple of m.
- y_1 | y_k => y_1 is S-smooth <= (2.d).
- y_1 | y_m => y_1 | z => y_1<z, as stated in the paper.
- y_1 is the denominator of a convergent p_n/q_n of sqrt(d) with p_n^2-dq_n^2=1 <= fundamental Pell solution.
- Contradiction if every convergent with q_n<z has p_n^2-dq_n^2!=1.
- Thus either m=1 or for every positive integer k, y_k has a prime factor >100; the search is claimed unconditional, and y_m=z implies m=1 (source's conclusion).
- [note: y_1 | z alone implies y_1<=z, not necessarily y_1<z; the stated continued-fraction check omits equality. The inference y_m=z => m=1 is also not justified by the divisibility argument. These claims are reproduced, not repaired.]
- (3.a) R_d=log(x_1+y_1 sqrt(d))≈log(2 y_1 sqrt(d))=log 2+log sqrt(d)+log y_1 <= x_1≈y_1 sqrt(d).
- y_1=z detected by |R_d-log 2-log sqrt(d)-log z|<0.5; if y_1!=z, y_1>=101*z => log y_1>4.61+log z. 10 digits of precision used.
- [note: R_d is defined as the maximal-order regulator; (3.a) identifies it with the logarithm of the norm-one integral Pell unit without explaining the possible difference. The comparison with y_1 also presumes z is its S-part; step 5 initially defines z from y_m.]
- Repeat the valuation/logarithm test for i=2,...,98, replacing R_d by i R_d (step 8).
- (3.b) p | y_k => p | y_(lk) for every positive integer l. Hence if y_2 has a prime factor >100, skip y_4,y_6,...; similarly for any rejected k.

[p. 6] **Theorem 1.**
- Enumerate (1) by §2 and §3 => parts a), e), f) by search.
- Part b): find largest square among all x in the enumeration; c): largest cube; d) (both occurrences): corresponding power search, etc. <= same list of x.
- [note: numerical search results are reported by the authors; no output list is reproduced in the supplied paper.]

[p. 6-7] **Theorem 2.**
- Compute the extrema of the number of nonzero exponents, sum of exponents and individual exponents of (4.a) by computer search using §3.

[p. 7] **Conjecture 3.**
- [4] proves the range k<=5 (proof not given here); Theorem 4 gives k<=25. No proof for arbitrary k is given.

[p. 7] **Theorem 4.**
- Factor x^2-1 for every solution x of (1) <= §3.
- The resulting data confirm Conjecture 3 for k<=25 <= first 25 primes are all <100.

[p. 8] **Corollary 5.**
- Follows from the largest odd solution t and largest even solution s in the results of §3 (paper says it follows trivially).
- For a), use the consecutive-pair relation y=2x+1 from §1 and the pair ((y-1)/2,(y+1)/2) in the proof of Corollary 6.
- b), c), d) are stated without further proof.

[p. 8] **Corollary 6.**
- Form the list of all consecutive 100-smooth pairs <= for every odd solution x of (1), ((x-1)/2,(x+1)/2) is a consecutive 100-smooth pair.
- Search for overlaps in the pair list to find k consecutive 100-smooth integers => the table of maximal starting x for (4.c).

## Computations

[p. 3-5] Eight-step search (all 2^25-1 choices of d). For all D∈P(S):
1. d=prod_(p∈D) p. [note: the pseudocode says all D∈P(S); §2 excludes the empty set.]
2. Compute mR_d via Buchmann's subexponential algorithm [2].
3. Compute a compact representation of x_m+y_m sqrt(d) using [8].
4. For i=1,...,25 compute ord_(p_i) y_m.
5. z=2^(ord_(p_1) y_m)*...*97^(ord_(p_25) y_m).
6. Compute all convergents p_n/q_n of sqrt(d) with q_n<z; check whether p_n^2-dq_n^2=1 (GRH-removal check).
7. If R_d-log 2-log sqrt(d)≈log z, m=1 and x_1 is a solution.
8. Inside the successful step-7 branch, for i=2,...,98: for j=1,...,25 compute ord_(p_j) y_i; set z=2^(ord_(p_1) y_i)*...*97^(ord_(p_25) y_i); if i R_d-log 2-log sqrt(d)≈log z, x_i is a solution.

[p. 4] Compact representation of β∈Q(sqrt(d)):

(3) β=prod_(j=1..k) (α_j/d_j)^(2^(k-j)),

where d_j∈Z, α_j=(a_j+b_j sqrt(d))/2∈Q(sqrt(d)), a_j,b_j∈Z, j=1,...,k, and k, α and d_j have O(log sqrt(d)) digits (source's notation). The standard fundamental Pell solution representation has O(sqrt(d)) digits, hence is impracticable here; see [5] for details.

[p. 4-5] Valuation computation using [9]:
- Compute y_m mod v, v=prod_(i=1..25) p_i; y_m≡0 (mod v) => all 25 primes divide y_m.
- For all primes now known to divide y_m compute y_m mod p_i^c, starting c=15; while y_m≡0 (mod p_i^c), double c and repeat.
- Form z from valuations. Usually z is relatively small: step 6 needs only about 10 convergents.
- Step 7: tolerance 0.5, 10 digits of precision, logarithmic separation >4.61 when y_1!=z (see §3 proof).
- Step 8: reduce the fundamental solution modulo the appropriate integer before powering modulo that integer, rather than forming the full power; skip multiples of rejected indices by (3.b).

[p. 5-6] Cost: Intel Xeon E5430, about 12 CPU days for regulators and 3 CPU days for the remaining computations. The authors describe step 2 as the only nonpolynomial part of the per-d computation, dominating runtime and making it subexponential.
- For P(x^2-1)<K, approximately K/log K primes up to K <= prime number theorem.
- Loop count stated as 2^(K log K).
- Product of these primes of size O(e^K); step 2 runs in O(exp(sqrt(K log K))).
- Total time stated as O(exp(K/log K+sqrt(K log K))).
- [note: the stated loop count 2^(K log K) is inconsistent with K/log K primes, the subset enumeration, and the final complexity expression. Retained as printed.]

[p. 6-8] Results: Theorems 1-2, 4 and Corollaries 5-6. Largest x has 20 decimal digits; second largest 18; then 5 solutions of 17 digits and 10 of 16 digits, all odd. Largest even solution has 15 digits. The search gives all consecutive K-smooth pairs for any K<=100; difficulty grows exponentially with K as stated at the end of §3.

## Remarks

[p. 9] The authors suggest extending the irreducibility results of Shorey and Tijdeman [10], which rely on Lehmer [6], by substituting the present results for e.g. Lemma 2.1 of [10]; likely a wider range.

[p. 9] **Remark.** Tables produced by the computations are available, according to the paper, at http://web.math.hr/~fnajman.

[note: the digest covers the uploaded ten-page v1, not a corrected computation or an independent verification. Page 10 contains affiliations and addresses only.]

## Cites

[p. 9]
- [1] Bilu, Hanrot, Voutier 2001: general primitive divisor theorem for Lucas and Lehmer numbers.
- [2] Buchmann 1990: subexponential class-group/regulator algorithm, exact under GRH as used here.
- [3] Carmichael 1913: primitive divisors of real-root Lucas sequences and the search-index bound in §2.
- [4] Dabrowski 2009 (preprint): Conjecture 3 and proof for k<=5.
- [5] Jacobson Jr., Williams 2009: compact representations and Pell-equation background.
- [6] Lehmer 1964: earlier smooth consecutive-integer/Pell search up to 41, basis for [10].
- [7] Luca 2004: earlier analogous search for P(x^2+1)<100.
- [8] Maurer 2000: regulator approximation and compact fundamental-unit computation.
- [9] Najman (to appear, as cited): modular arithmetic on compact representations.
- [10] Shorey, Tijdeman 2009 (preprint): Schur-type irreducibility extensions using [6], especially Lemma 2.1.
