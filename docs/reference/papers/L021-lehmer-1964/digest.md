L021 | pp 1-23 of 23 | done

# On a problem of Størmer

## Results

[p. 1-2] §1. Given t primes q_1 < ... < q_t, find every pair (S,S+1) in the multiplicative set Q. Such a pair requires q_1 = 2; equivalently seek triangular numbers in Q. Størmer [2] gives a finite constructive procedure with 3^t - 2^t Pell equations, hence at most 3^t - 2^t pairs; there are 23 pairs for q_i = 2,3,5,7. His lemma: if x^2 - Dy^2 = 1 and every prime factor of y divides D, (x,y) is the fundamental solution. Thue [7] gives finiteness nonconstructively; Nagell [3] reports a bound 3^(2t+1) via Diophantine cubics. The present procedure uses only 2^t - 1 Pell equations and gives at most (q_t+1)(2^t-1)/2 pairs if q_t > 3.

[p. 3] Lemma 1 (Law of Apparition). w(2) = 2; w(p) = p if p | Dy_1. For any other prime p, w(p) | (p-ε)/2, where ε = (D|p) ≡ D^((p-1)/2) (mod p).

[p. 4] Lemma 2. If p > 3 is prime and p | Dy_1, then U_p ≡ p (mod p^2).

[p. 4] Lemma 3 (Law of Repetition). Let λ >= 0 and k be an integer not divisible by the prime p. If p^a, a > 0, is the highest power of p dividing U_m, then p^(a+λ) is the highest power of p dividing U_(kmp^λ).

[p. 5] Lemma 4. If G_n has an intrinsic prime factor p, p is the largest prime factor of n. If n > 3, p^2 does not divide G_n.

[p. 5-6] Lemma 5. If n > 3, y_n is divisible by a prime >= 2n-1.

[p. 6-7] Theorem 1. Let 2 = q_1 < q_2 < ... < q_t be t primes, Q = {prod_(i=1..t) q_i^α_i : α_i >= 0}, and Q' be the 2^t-1 square-free members of Q other than 2. If S is an integer and S,S+1 belong to Q, then S = (x_n-1)/2 for a solution (x_n,y_n) of

(12) x^2 - 2Δy^2 = 1

with

(13) Δ ∈ Q', 1 <= n <= M, y_n ∈ Q.

Conversely every solution of (12) subject to (13) gives S = (x_n-1)/2 and S+1 in Q.

[p. 7] Theorem 2. Let q_1 < ... < q_t be t primes, Q the set they generate, Q' all square-free members of Q. If S,S+2 belong to Q, then S = x_n-1 for a solution (x_n,y_n) of

(15) x^2 - Dy^2 = 1

with

(16) 1 < D ∈ Q', 1 <= n <= M, y_n ∈ Q.

Conversely every solution of (15) subject to (16) gives S = x_n-1 and S+2 in Q.

[p. 7-8] Theorem 3. Let q_1 < ... < q_t be odd primes, Q the set they generate, Q' all square-free members of Q of the form 8m+5. If S,S+4 belong to Q, then S = ξ_n-2, where (ξ_n,η_n) is the n-th solution in order of magnitude of

(17) ξ^2 - Dη^2 = 4

with

(18) D ∈ Q' such that (17) has a solution in odd integers (ξ,η); 1 <= n <= M, n != 0 (mod 3), η_n ∈ Q.

Conversely, if (ξ_n,η_n) is a solution of (17) in odd integers subject to (18), then S = ξ_n-2 and S+4 both belong to Q.

[p. 8] Theorem 4. For d = 1,2, let N_d(t) count pairs differing by d whose product has prime factors restricted to a set of t primes with largest q_t. Then N_d(t) <= M(2^t-1).

[p. 8] Theorem 5. Let N_4(t) count pairs of odd numbers differing by 4 whose product has prime factors from a set of odd primes

(19) q_1 < q_2 < ... < q_t.

Then N_4(t) <= h*2^t*(M+1/2)/3, where:
- h = 1/2 if (19) contains a prime of form 8n+5 and at least one of form 8n+3 or 8n+7;
- h = 1 if (19) contains at least one prime of form 8n+5 but none of form 8n+3 or 8n+7;
- h = 1/2 if (19) contains primes of both forms 8m+3 and 8m+7 but none of form 8m+5;
- h = 0 otherwise.

[p. 8] Theorem 6 (Hua [6]). Let D be a positive nonsquare integer ≡ 0 or 1 (mod 4), (ξ_1,η_1) the least positive solution of

(20) ξ^2 - Dη^2 = 4.

Let θ = (ξ_1+η_1*sqrt(D))/2. Then log θ < (2+log D)*sqrt(D)/2.

[p. 8-9] Lemma 6. Let D be a positive nonsquare integer and (x_n,y_n) the n-th multiple solution of (1). If D ≡ 0,1 (mod 4), let (ξ_n,η_n) be the n-th solution of (20). Then

(21) log(x_n+y_n*sqrt(D)) < n*(2+log(4D))*sqrt(D),

(22) log((ξ_n+η_n*sqrt(D))/2) < n*(2+log D)*sqrt(D)/2.

[p. 9] Theorem 7. Let S_1 be the largest S for which S(S+1) has all prime factors in q_1 < ... < q_t. Then log S_1 < M*(2+log(8P))*sqrt(2P)-log 4, where P = q_1*...*q_t.

[p. 9] Theorem 8. Let S_2 be the largest S for which S(S+2) has all prime factors in 3 <= q_1 < ... < q_t. Then log S_2 < M*(2+log(4P))*sqrt(P)-log 2, where P = q_1*...*q_t.

[p. 9-10] Theorem 9. Let S_4 be the largest S for which S(S+4) has all prime factors in 3 <= q_1 < ... < q_t. If S_4 exists, then log S_4 < M'*(log 2+(2+log P')*sqrt(P')/2)-log 2, where P' is the largest product of q's congruent to 5 modulo 8, and M' is the largest integer <= (q_t+1)/2 not divisible by 3.

## Notation

[p. 1-3] Q = {q_1^α_1*...*q_t^α_t : α_i >= 0, i = 1,...,t}; Q' has the different meanings specified in Theorems 1-3. M = max(3,(q_t+1)/2). P = q_1*...*q_t; P', M' as in Theorem 9. N_d(t), S_d as in Theorems 4-5, 7-9 (S is the smaller number of a pair; N in the tables is the larger).

[p. 2-3] §2. For positive nonsquare D,

(1) x^2 - Dy^2 = 1.

(x_1,y_1) is the fundamental (least positive) solution, found by continued fractions of sqrt(D) [5].

(1.a) x_n+y_n*sqrt(D) = (x_1+y_1*sqrt(D))^n, n = 0,1,2,...

(1.b) α = x_1+y_1*sqrt(D), β = x_1-y_1*sqrt(D); α+β = 2x_1, αβ = 1, α-β = 2y_1*sqrt(D); 2x_n = α^n+β^n, 2y_n*sqrt(D) = α^n-β^n.

(1.c) U_n = y_n/y_1 = (α^n-β^n)/(α-β).

The following identities follow from (1.a)-(1.c):

(2) x_(2n) = 2x_n^2-1.

(3) U_(2n) = 2x_n*U_n.

(4) x_(m±n) = x_m*x_n ± D*y_m*y_n.

(5) U_(m±n) = x_n*U_m ± x_m*U_n.

(6) U_n = sum_(i>=0) binom(n,2i+1)*D^i*y_1^(2i)*x_1^(n-1-2i).

(7) x_n = sum_(i>=0) binom(n,2i)*D^i*y_1^(2i)*x_1^(n-2i).

(8) U_(mn) = sum_(i>=0) binom(n,2i+1)*D^i*U_m^(2i+1)*y_1^(2i)*x_m^(n-1-2i).

(8.a) For prime p >= 2, w(p) = w is the least positive j with p | U_j (existence: Lemma 1). By (5) the indices j for which p | U_j form a module, so p | U_n <=> w | n.

[p. 4-5] §3. G_n is the factor of U_n defined by

(8.b) G_1 = 1, G_2 = α+β = 2x_1 = U_2, G_3 = α^2+αβ+β^2 = U_3.

(8.c) For n > 1, G_n = prod_h (α-β*exp(2πih/n)), over the φ(n) positive h < n coprime to n (i in exp is the imaginary unit). G_n is integral by symmetry in α,β and in primitive n-th roots of unity.

(8.d) U_n = prod_(δ|n) G_δ.

A prime factor p of G_n is intrinsic if p | n and extrinsic otherwise.

[p. 8-9] θ as in Theorem 6; for (20), the n-th solution satisfies

(20.a) (ξ_n+η_n*sqrt(D))/2 = θ^n.

## Proofs

[p. 3-4] Lemma 1.
- U_1 = 1, U_2 = 2x_1 => w(2) = 2.
- If p | Dy_1, (6) gives

(9) U_n ≡ n*x_1^(n-1) (mod p).
- x_1^2 = 1+Dy_1^2 ≡ 1 (mod p) <= (1). Thus (9) first vanishes for n = p, so w(p) = p.
- Otherwise p > 2, p does not divide Dy_1. By (6), n = p, and divisibility of intermediate binomial coefficients by p,

(10) U_p ≡ D^((p-1)/2)*y_1^(p-1) ≡ ε (mod p).
- Similarly by (7),

(11) x_p ≡ x_1^p ≡ x_1 (mod p).
- U_(p-ε) = U_p*x_1-ε*x_p ≡ x_1*(U_p-ε) ≡ 0 (mod p) <= (5), (10), (11).
- x_(p-ε) = x_p*x_1-ε*D*y_p*y_1 ≡ x_1^2-ε^2*D*y_1^2 ≡ 1 (mod p).
- 2x_((p-ε)/2)^2-1 = x_(p-ε) ≡ 1 (mod p) <= (2). Therefore p does not divide x_((p-ε)/2).
- 2*x_((p-ε)/2)*U_((p-ε)/2) = U_(p-ε) ≡ 0 (mod p) <= (3).
- p | U_((p-ε)/2) => w(p) | (p-ε)/2 <= (8.a).

[p. 4] Lemma 2.
- U_p ≡ p*x_1^(p-1)+binom(p,3)*D*y_1^2*x_1^(p-3) (mod Dy_1^2) <= (6) with n = p. [note: modulus Dy_1^2 as printed; the displayed congruence alone does not establish the next modulus p^2.]
- Since p > 3, p | Dy_1 and p does not divide x_1, U_p ≡ p*x_1^(p-1) ≡ p (mod p^2).
- The condition p > 3 is necessary: U_3 = 15 if D = 3, and U_3 = 99 if D = 6.

[p. 4] Lemma 3.
- It suffices to prove λ = 0 and 1, then repeat λ = 1.
- λ = 0: U_(km) ≡ k*U_m*x_m^(k-1) (mod U_m^3) <= (8) with n = k. Since gcd(U_m,x_m) = 1 and p does not divide k, U_(km) and U_m have the same highest power p^a.
- λ = 1: U_(kmp) ≡ kp*U_m*x_m^(kp-1) (mod U_m^3) <= (8) with n = kp.
- Hence p^(a+1) | U_(kmp), but p^(a+2) does not divide it.

[p. 5] Lemma 4.
- d = gcd(G_n,n); if d = 1, nothing to prove.
- If d > 1, choose a prime p | d and w = w(p). p | G_n | U_n => w | n <= (8.a), (8.d).
- Write n = kwp^λ, λ >= 0, p not dividing k.
- If k > 1, U_n/U_(n/k) = prod_(δ|n, δ not dividing n/k) G_δ is an integer divisible by G_n, hence by p.
- Lemma 3 implies p does not divide U_n/U_(n/k), contradiction. Therefore k = 1 and n = wp^λ, λ >= 0.
- p >= w <= Lemma 1; therefore p is the largest prime factor of n.
- Suppose n > 3 and p^2 | G_n. If λ > 0, U_(wp^λ)/U_(wp^(λ-1)) is divisible by G_n and hence p^2, contrary to Lemma 3.
- Thus λ = 0 and n = w; p | n => p <= w, but p >= w. Hence p = w = n > 3.
- G_n = G_p = U_p is not divisible by p^2 <= Lemma 2 (and Lemma 1, w(p) = p).

[p. 5-6] Lemma 5.
- Factor n = prod_(i=1..t) p_i^α_i, largest prime p_t. φ(n) = prod_(i=1..t) p_i^(α_i-1)*(p_i-1) >= p_t-1.
- |G_n| = prod_h |α-β*exp(2πih/n)| > (α-β)^φ(n) = (2y_1*sqrt(D))^φ(n) > 2^(p_t-1) >= p_t <= (8.c), (1.b).
- G_n has an extrinsic prime factor p* <= Lemma 4 and |G_n| > p_t.
- Put w = w(p*); p* | G_n | U_n => w | n.
- If w < n, G_n divides U_n/U_w = prod_(δ|n, δ not dividing w) G_δ, hence p* divides U_n/U_w.
- p* divides neither n nor w (extrinsic); Lemma 3 implies p* does not divide that ratio, contradiction.
- Therefore w = n; p* != w because p* does not divide n. By Lemma 1, n | (p*±1)/2; thus p* >= 2n-1.
- p* | G_n | U_n | y_n (= U_n*y_1) => claim.

[p. 6-7] Theorem 1.
- Converse: if (12),(13) hold, x_n odd and y_n even; for S = (x_n-1)/2, S(S+1) = (x_n^2-1)/4 = 2Δ*(y_n/2)^2 ∈ Q. Both factors are in Q.
- Forward: if S(S+1) ∈ Q, it is even, so

(14) S(S+1) = 2*q_1^α_1*...*q_t^α_t.
- Write α_i = ε_i+2β_i, ε_i = 0,1 (i = 1,...,t). Put x = 2S+1, y = 2*q_1^β_1*...*q_t^β_t ∈ Q, Δ = q_1^ε_1*...*q_t^ε_t ∈ Q'.
- 4S^2+4S = x^2-1 = 2Δy^2 <= (14). Thus (x,y) solves (12); it is some (x_n,y_n), n >= 1, with y_n ∈ Q. [note: the exclusion Δ = 2 is implicit in the paper's reduction, since the coefficient 2Δ must be nonsquare for a positive Pell solution.]
- If n > M, Lemma 5 gives a prime p | y_n with p >= 2n-1 > 2M-1 >= q_t. This contradicts y_n ∈ Q, so n <= M.

[p. 7-8] Theorem 2.
- The proof is stated to be similar to Theorem 1, using Lemma 5; no separate steps are supplied.

[p. 7-8] Theorem 3.
- The proof is stated to be similar to Theorem 1, using Lemma 5; no separate steps are supplied. [note: the norm-4 equation and its index restriction in (18) are stated without a separate detailed derivation.]

[p. 8] Theorem 4.
- By Theorems 1-2, each relevant Pell equation contributes at most M pairs; there are at most 2^t-1 equations => N_d(t) <= M(2^t-1).

[p. 8] Theorem 5.
- The paper obtains its counting bounds from Theorems 1-3 by bounding the number of Pell equations and indices per equation. It states the four h cases and bound without separately working out the count for Theorem 5.

[p. 8] Theorem 6.
- Quoted from Hua [6]; no proof reproduced in the source.

[p. 9] Lemma 6.
- (22) <= (20.a) and Theorem 6.
- (2x,y) solves ξ^2-4Dη^2 = 4 iff (x,y) solves (1).
- log(x_n+y_n*sqrt(D)) = n*log(x_1+y_1*sqrt(D)) = n*log((2x_1+y_1*sqrt(4D))/2).
- Theorem 6 with D replaced by 4D gives log(x_n+y_n*sqrt(D)) < n*(2+log(4D))*sqrt(D), i.e. (21).

[p. 9] Theorem 7.
- Theorem 1 gives S_1 with coefficient 2Δ, Δ ∈ Q', Δ <= P, and n <= M.
- 2S_1 = x_n-1 < (x_n+y_n*sqrt(2Δ))/2 <= (x_M+y_M*sqrt(2Δ))/2.
- log 4+log S_1 < M*(2+log(8Δ))*sqrt(2Δ) <= (21).
- Δ <= P => stated inequality.

[p. 9] Theorem 8.
- Same argument as Theorem 7, from Theorem 2 and (21); source gives no separate calculation.

[p. 9-10] Theorem 9.
- Follows from Theorem 3 and (22); source gives no separate calculation.

## Computations

[p. 2, 10-11] §6. The author computed all consecutive pairs for q_i the i-th prime, i <= t = 13 (q_13 = 41), on the IBM 704 at Berkeley. Time not specified.
- Enumerate the Pell equations in Theorem 1, calculate the least positive solution via continued fractions; test only the required multiples, n <= M.
- Multiprecision arithmetic is necessary even for small D; addition, multiplication and square-root routines may handle numbers spanning many hundreds of machine words.
- After obtaining (x_1,y_1), compute successive solutions by

(22.a) x_(m+1) = 2x_1*x_m-x_(m-1), y_(m+1) = 2x_1*y_m-y_(m-1).
- Test y ∈ Q by stripping all powers of each q_i: accept if the quotient becomes 1, otherwise reject.
- y_1 | y_n for all n and y_m | y_(km) (cf. (8)). If y_1 is not in Q, skip all multiples; if y_m is not in Q, skip y_(km). These tests were incorporated in the routine to reduce multiprecision work.
- Long continued-fraction periods risk making the computation impractical. The longest period encountered was 7922 for D = 43464323361030 = 2*3*5*11*13*17*19*23*29*31*37*41.

[p. 10] Table A. Exact values for the first t primes; S_1(t) is the smaller member of the largest pair. In contrast to these values, Theorems 4 and 7 give N_1(13) <= 172011 and S_1(13) < 10^(10^9.925).

| t | q_t | N_1(t) | S_1(t) |
|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 3 | 4 | 8 |
| 3 | 5 | 10 | 80 |
| 4 | 7 | 23 | 4374 |
| 5 | 11 | 40 | 9800 |
| 6 | 13 | 68 | 123200 |
| 7 | 17 | 108 | 336140 |
| 8 | 19 | 167 | 11859210 |
| 9 | 23 | 241 | 11859210 |
| 10 | 29 | 345 | 177182720 |
| 11 | 31 | 482 | 1611308699 |
| 12 | 37 | 653 | 3463199999 |
| 13 | 41 | 869 | 63927525375 |

[p. 11-12] §7. Table descriptions. N is the larger member of the pair. In each A table, t is the index of the largest prime divisor of N(N-d) among all primes (including 2). Each B table gives N > 10^5 and signed exponents of the prime factorization of N/(N-d); blank entries are zero. Positive exponents belong to N and negative ones to N-d (the tabulated pairs are coprime). Factorizations for N < 10^5 can be supplied from [8].
- Table I: all 869 N > 1 with N(N-1) having no prime factor > 41; IA groups by largest prime, IB supplies exponent vectors for the 251 N > 10^5. Example in IB: N = 116964, exponents 2 at 2, 4 at 3, -3 at 7, -1 at 11, 2 at 19, -1 at 31; hence 116963 = 7^3*11*31, 116964 = 2^2*3^4*19^2.
- Table II: all 101 odd N > 1 with N(N-2) having no prime factor > 31; IIA groups by largest prime, IIB gives factorizations of N/(N-2) for N > 10^5.
- Table III: all 99 odd N > 3 with N(N-4) having no prime factor > 31; IIIA groups by largest prime, IIIB gives factorizations of N/(N-4) for N > 10^5.

[p. 13-15] Table IA (t <= 13, largest prime factor of N(N-1) the t-th prime): p. 13 t = 1,...,10 (start); p. 14 t = 10 (end), 11,12; p. 15 t = 13. Largest N = 63927525376. [omitted: individual entries of Table IA, pp. 13-15; counts and maxima retained in Table A.]

[p. 15-21] Table IB (N > 100000, largest prime factor of N(N-1) <= 41), in increasing N. Largest row: N = 63927525376; signed exponents at primes 2,3,5,7,11,13,17,19,23,29,31,37,41 respectively 13,-3,-3,-7,4,1,0,0,-1,0,0,0,1. [omitted: remaining individual rows of Table IB except the §7 example, pp. 15-21.]

[p. 22] Tables IIA (odd N > 1, largest prime factor of N(N-2) the t-th prime, t <= 11) and IIB (odd N > 100000, prime factors <= 31, factorization of N/(N-2)). Largest N = 287080367. IIB has 8 rows. [omitted: individual entries and exponent vectors of Tables IIA-IIB, p. 22.]

[p. 23] Tables IIIA (odd N > 3, largest prime factor of N(N-4) the t-th prime, t <= 11) and IIIB (odd N > 100000, prime factors <= 31, factorization of N/(N-4)). Largest N = 10439037. IIIB has 10 rows. [omitted: individual entries and exponent vectors of Tables IIIA-IIIB, p. 23.]

## Remarks

[p. 1] Examples of the arithmetic uses: 9800 = 2^3*5^2*7^2, 9801 = 3^4*11^2. The nonzero quantity K = log 63927525376-log 63927525375 = 13 log 2-3 log 3-3 log 5-7 log 7+4 log 11+log 13-log 23+log 41 is < 1.56427*10^(-11), nonzero by unique factorization. The pair (3024,3025) yields (55,6) solving x^2-14y^3 = 1, an example of Ax^n-By^m = 1.

[p. 10-11] The bounds of Theorems 4,5,7-9 are very weak (Table A). For D with continued-fraction period greater than sqrt(D), y_1 is apt to exceed exp(π^2*sqrt(D)/log 4096); such a period for a large D in the first-13-prime run would have forced abandonment. Apparently a product D of small primes tends to have unusually short periods; this is an observation, not a proved bound.
- Proposed improvement for long periods: compute continued-fraction convergents modulo m_1,m_2,..., each m a suitable product of powers of q_i fitting in a single machine word. This finds the highest powers of q_i dividing y_1 without computing the full y_1.
- If the period has length K, y_1 exceeds the K-th Fibonacci number. Compare that lower bound with the product of the actual powers of the q_i dividing y_1; if the Fibonacci number exceeds this product then y_1 must have a prime factor > q_t. The author expects this almost always for long periods.

## Cites

[p. 1-2, 7, 12]
- [2] Størmer 1897: finite constructive algorithm using Pell equations, fundamental-solution lemma, gap 2.
- [3] Nagell 1958: bound via Diophantine cubics and gap 4.
- [4] Lehmer 1929: theory of multiple Pell solutions via Lucas's U_n.
- [5] Dickson 1920, vol. 2, ch. 12: continued fractions for the fundamental Pell solution.
- [6] Hua 1942: least-solution bound (Theorem 6), used in Lemma 6 and the upper bounds.
- [7] Thue 1908: nonconstructive finiteness of the pairs.
- [8] British Association for the Advancement of Science 1935, Mathematical Tables 5: factorizations of integers below 100000 for the small tabulated pairs.
