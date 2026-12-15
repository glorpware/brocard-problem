L041 | pp 1-12 of 12 | done

# Regularity of patterns in the factorization of n!

## Results
[p. 2]

Question 1.1. ([6, p. 77]) For any fixed l, does some n have e_2(n), e_3(n), e_5(n), ..., e_(p_l)(n) all even? Answered affirmatively in [1].

Theorem A. [1] For any primes p_1, ..., p_k, there exist infinitely many positive integers 1 = n_0 < n_1 < n_2 < ... such that for each j, e_(p_1)(n_j), ..., e_(p_k)(n_j) are even, and n_(j+1) - n_j <= C, i = 1, 2, ..., where C is effectively computable. [note: the gap uses index j but its printed range uses i.] In [1] evenness can be replaced by divisibility by any fixed integer m; the same holds for the factorizations of n!, (2n)!, ..., (an)!.

Theorem B. [10] Let p_1, ..., p_l be any primes, m_1, ..., m_l positive integers, and a_1, ..., a_l integers with p_j ∤ m_j and 0 <= a_j <= m_j - 1 for 1 <= j <= l.

(2.a) |{0 <= n < N: e_(p_j)(n) ≡ a_j (mod m_j), 1 <= j <= l}| = N/(m_1 ... m_l) + O(N^(1-δ)), δ = 1/(120 l^2 p^(3m) m^2), p = max_(1<=i<=l) p_i, m = max_(1<=i<=l) m_i.

[p. 3] For Theorem 2.1, p_1, ..., p_l are distinct primes; m_1, ..., m_l are arbitrary positive integers (may assume >= 2). Use the four cases for α_j, k_j, u_j, β_j and the maxima m̄, q̄ in Notation.

Theorem 2.1. For any integers a_1, ..., a_l,

(3) |{0 <= n <= N-1: e_(p_j)(n) ≡ a_j (mod m_j), j = 1, 2, ..., l}| = N/(m_1 ... m_l) + O(N^(1-δ)),

where δ = 4/(q̄^2 m̄^2 l log q̄ + 8l + 8).

[p. 4] Example 2.2. For (e_2(n) mod 2)_(n>=0), the error in (3) is bounded by 1. The situation is similar for (e_p(n) mod p)_(n>=0) for any prime p.

Example 2.3. For (e_3(n) mod 2)_(n>=0), the error in (3) is Ω(sqrt(N)).

Theorem 2.4. In the setup of Theorem 2.1, for every positive integer m >= 2 and integer a,

(4) |{0 <= n <= N-1: n ≡ a (mod m), e_(p_j)(n) ≡ a_j (mod m_j), j = 1, 2, ..., l}| = N/(m m_1 ... m_l) + O(N^(1-δ)),

where δ = 4/(q̄^2 m̄^2 l log q̄ + 8l + 8).

[p. 5] Example 2.5. According to Theorem 2.4,

(5) {0 <= n <= N-1: n ≡ 0 (mod 6), e_2(n) ≡ 0 (mod 2)} = N/6 + O(N^(1-1/(32 log 2+4))).

[note: (5) lacks cardinality bars and gives N/6, although (4) with these moduli has denominator 6*2. Both are retained as printed.] By [11] the error in (5) is actually O(N^(log_4 3)); it is always positive and bounded between two positive constant multiples of N^(log_4 3).

Theorem 2.6. Let q_1, ..., q_l >= 3 be pairwise relatively prime integers. For each j <= l let f_j and f_(l+j) be completely q_j-additive integer-valued functions and m_j, m_(l+j) relatively prime positive integers satisfying

(6) gcd(m_j, f_j(2)-2f_j(1), ..., f_j(q_j-1)-(q_j-1)f_j(1)) = 1,

and

(7) gcd(m_(l+j), f_(l+j)(2)-2f_(l+j)(1), ..., f_(l+j)(q_j-1)-(q_j-1)f_(l+j)(1)) = 1.

Let M = max_(1<=j<=l) m_j m_(l+j). For any integers m >= 2 and a, a_1, ..., a_(2l),

(8) |{0 <= n <= N-1: n ≡ a (mod m), f_1(n) ≡ a_1 (mod m_1), ..., f_(2l)(n) ≡ a_(2l) (mod m_(2l))}| = N/(m m_1 ... m_(2l)) + O(N^(1-δ)),

where δ = 4/(q̄^2 M^2 l log q̄ + 8l + 8).

[p. 6] Lemma 3.1. Let q >= 3 be an integer, f_1 and f_2 integer-valued completely q-additive functions, m_1 and m_2 relatively prime positive integers such that gcd{m_j, f_j(2)-2f_j(1), ..., f_j(q-1)-(q-1)f_j(1)} = 1, j = 1, 2. Let h_1, h_2 be integers, not both 0, with 0 <= h_j <= m_j-1, and K = q^s, Q = q^t for some 1 <= s <= t. Then

(9) (1/(KQ)) sum_(k=0..K-1) |sum_(n=0..Q-1) e((h_1/m_1)(f_1(n+k)-f_1(n)) + (h_2/m_2)(f_2(n+k)-f_2(n)))| <= exp(-8s/(q^2 m_1^2 m_2^2)).

## Notation
[p. 1] For nonnegative integers n, e_p(n) is the multiplicity of the prime p in n!.

(1) n! = 2^e_2(n) 3^e_3(n) 5^e_5(n) ... p_l^e_(p_l)(n), l = π(n) (number of primes <= n here).

[p. 2]

(2) e_p(n) = floor(n/p) + floor(n/p^2) + ...

[p. 3] For j = 1, ..., l, write m_j = p_j^α_j k_j with gcd(k_j,p_j) = 1.

- Case 1. α_j = 1, k_j = 1: u_j = 2, β_j = 2.
- Case 2. α_j >= 2, k_j = 1: u_j = 1, β_j = α_j.
- Case 3. α_j = 0, k_j > 1: u_j is the least positive integer with (p_j^u_j - 1)/(p_j-1) ≡ 0 (mod k_j); β_j = u_j.
- Case 4. α_j >= 1, k_j > 1: u_j as in Case 3, β_j = lcm(α_j,u_j).
- All cases: m̄ = max_(1<=j<=l) m_j, q̄ = max_(1<=j<=l) p_j^β_j. [note: m_j = 1 is discarded by the assumption m_j >= 2; no fifth case is given.]

[p. 5] σ_2(n): binary sum of digits. A function f: N ∪ {0} -> C is completely q-additive for integer q >= 2 if f(0) = 0 and f(aq+b) = f(a)+f(b) for integers a >= 1, 0 <= b <= q-1. Thus its digit values specify it. In Theorem 2.6, q̄ is used for the largest base q_j [note: the paper does not separately redefine q̄ in Theorem 2.6].

[p. 6] e(x): exponential exp(2πix); ||x|| denotes distance to the nearest integer (notation implicit in the exponential sums and the bound on p. 8).

## Proofs
[p. 2] Question 1.1, Theorem A and Theorem B.
- Question 1.1 and Theorem A <= [1]; the two extensions of Theorem A above are also in [1].
- Theorem B <= [10]. No proofs of A or B are supplied here.

[p. 4] Example 2.2.
- 4 | n => e_2(n+1) = e_2(n), e_2(n+2) = e_2(n+3) = e_2(n)+1.
- Each block of 4 consecutive terms beginning at an index divisible by 4 therefore has two zeros and two ones modulo 2; error in (3) <= 1 in absolute value.
- Similar situation for e_p(n) mod p for any prime p (no details given).

[p. 4] Example 2.3.
- e_3(9n+r) = floor((9n+r)/3)+floor((9n+r)/9)+floor((9n+r)/27)+... = 3n+floor(r/3)+n+e_3(n) ≡ e_3(n)+floor(r/3) (mod 2), r = 0, ..., 8 <= (2).
- Six of the nine floor(r/3) are 0 modulo 2, three are 1.
- Let a_s, b_s count zeros, ones in (e_3(n) mod 2)_(0<=n<=9^s-1). Then a_(s+1) = 6a_s+3b_s, b_(s+1) = 3a_s+6b_s.
- a_s = (9^s+3^s)/2, b_s = (9^s-3^s)/2 <= recurrence.
- Error in (3) is Ω(sqrt(N)) (at N = 9^s).

[p. 4] Theorem 2.4.
- The proof is similar to Theorem 2.1 (as stated; not separately developed).

[p. 5] Example 2.5.
- (5) is attributed to Theorem 2.4; see note on its main term above.
- e_2(n) = floor(n/2)+floor(n/2^2)+... = n-σ_2(n).
- n ≡ 0 (mod 2) => e_2(n) ≡ σ_2(n) (mod 2).
- Error term claimed in (5): O(N^(log_4 3)), always positive and between two positive constant multiples of N^(log_4 3) <= [11].
- Similar results for other primes and evidence that such primes are exceptional: [4,5,7,8].

[p. 6] Lemma 3.1.
- Write S for the left side of (9). For u = 0, 1, put

(9.a) S_(K,Q)(u) = (1/(KQ)) sum_(k=0..K-1) |sum_(n=0..Q-1) e((h_1/m_1)(f_1(n+k+u)-f_1(n)) + (h_2/m_2)(f_2(n+k+u)-f_2(n)))|; S = S_(K,Q)(0).

- Expand S_(Kq,Qq)(u) by writing the two summed indices kq+i, nq+j, with 0 <= i,j <= q-1, 0 <= k <= K-1, 0 <= n <= Q-1: the phase inside e is sum_(b=1..2) (h_b/m_b)(f_b(kq+i+nq+j+u)-f_b(nq+j)); prefactor 1/(KQq^2), sums over i,k, then absolute value of sum over j,n.
- Split inner j sum at j = q-i-u. For 0 <= j <= q-i-u-1, the phase is sum_(b=1..2) (h_b/m_b)(f_b(k+n)-f_b(n)+f_b(i+j+u)-f_b(j)); for q-i-u <= j <= q-1 it is sum_(b=1..2) (h_b/m_b)(f_b(k+n+1)-f_b(n)+f_b(i+j+u-q)-f_b(j)) <= complete q-additivity.
- Triangle inequality and separation of the n,j sums give S_(Kq,Qq)(u) <= α(0,u) S_(K,Q)(0) + α(1,u) S_(K,Q)(1).

[p. 7]

(9.b) α(v,u) = (1/q^2) sum_(i=0..q-1) |sum_(j=max{0,vq-i-u}..min{q-1,(v+1)q-i-u-1}) e((h_1/m_1)(f_1(i+j+u)-f_1(j)) + (h_2/m_2)(f_2(i+j+u)-f_2(j)))|, v,u ∈ {0,1}.

[note: (9.b) is the printed coefficient; unlike the carried part of the expansion on p. 6, it does not subtract q from i+j+u when v = 1.]

- X_(K,Q) = (S_(K,Q)(0), S_(K,Q)(1))^T and A = $\begin{pmatrix}\alpha(0,0)&\alpha(1,0)\cr\alpha(0,1)&\alpha(1,1)\end{pmatrix}$ => X_(Kq,Qq) <= A X_(K,Q).

(10) β(v,u) = (1/q^2) sum_(i=0..q-1) sum_(j=max{0,vq-i-u}..min{q-1,(v+1)q-i-u-1}) 1.

- α(v,u) <= β(v,u), v,u ∈ {0,1}; aim to prove, with ε = 8/(q^2 m_1^2 m_2^2),

(11) α(0,0) <= β(0,0)-ε,

(12) α(0,1) <= β(0,1)-ε.

- Σ, the i = 1 portion of q^2 α(0,0), equals |sum_(j=0..q-2) e((h_1/m_1)(f_1(j+1)-f_1(j)) + (h_2/m_2)(f_2(j+1)-f_2(j)))|.
- Assume h_1 != 0 (the other nonzero character can be treated by exchanging the two functions). Choose the least integer r >= 2 with h_1(f_1(r)-r f_1(1)) ≢ 0 (mod m_1). Such r exists in the digit range: otherwise f_1(j)-j f_1(1) ≡ 0 (mod m_1/gcd(m_1,h_1)), j = 1, ..., q-1, contradicting the gcd hypothesis.
- Σ <= q-3 + |e((h_1/m_1)f_1(1)+(h_2/m_2)f_2(1)) + e((h_1/m_1)(f_1(r)-f_1(r-1))+(h_2/m_2)(f_2(r)-f_2(r-1)))| = q-3+|1+e((h_1/m_1)(f_1(r)-f_1(r-1)-f_1(1))+b/m_2)|, where b = h_2(f_2(r)-f_2(r-1)-f_2(1)).

[p. 8]
- h_1 f_1(j) ≡ h_1 j f_1(1) (j = 2, ..., r-1) <= minimality of r (mod m_1).
- For a = h_1(f_1(r)-f_1(r-1)-f_1(1)), a ≡ h_1(f_1(r)-r f_1(1)) ≢ 0 (mod m_1).
- ||a/m_1+b/m_2|| >= 1/(m_1 m_2) <= gcd(m_1,m_2) = 1 and at least one of a,b nonzero (here a nonzero modulo m_1).
- Σ <= q-3+2 cos(π/(m_1 m_2)) <= q-1-8/(m_1^2 m_2^2).
- α(0,0) <= β(0,0)-8/(q^2 m_1^2 m_2^2) <= estimate Σ and bound remaining i terms trivially; (11).
- (12) similarly.
- α(0,0)+β(1,0) <= β(0,0)+β(1,0)-ε = 1-ε <= (11), (10).
- α(0,1)+β(1,1) <= β(0,1)+β(1,1)-ε = 1-ε <= (12), (10).
- Take the comparison matrix A = $\begin{pmatrix}\alpha(0,0)&\beta(1,0)\cr\alpha(0,1)&\beta(1,1)\end{pmatrix}$; then X_(Kq,Qq) <= A' X_(K,Q). [note: printed definition uses A, subsequent inequalities A'.]
- Start with K_1 = 1, Q_1 = q^(t-s); iterate s times to get X_(K,Q) <= (A')^s X_(K_1,Q_1) <= (A')^s (1,1)^T.
- S_(K,Q)(0) <= (1-ε)^s <= exp(-8s/(q^2 m_1^2 m_2^2)) <= [9, Lemma 5], giving (9).

[p. 9] Proof of Theorem 2.6.
- N(a) denotes the left side of (8). Orthogonality of characters:

(8.a) N(a) = (1/(m m_1 ... m_(2l))) sum_(r=0..m-1) sum_(h_1=0..m_1-1) ... sum_(h_(2l)=0..m_(2l)-1) sum_(n=0..N-1) e(r(n-a)/m) e(sum_(j=1..2l) (h_j/m_j)(f_j(n)-a_j)).

- h_1 = ... = h_(2l) = 0 portion = (1/(m m_1 ... m_(2l))) sum_(r=0..m-1) sum_(n=0..N-1) e(r(n-a)/m) = N/(m m_1 ... m_(2l))+O(1).
- For fixed h_1, ..., h_(2l), not all 0, put S = |sum_(n=0..N-1) e(rn/m) e(sum_(j=1..2l) (h_j/m_j) f_j(n))|; suppose h_1 != 0.
- s_1 = floor(((1-2δ(l+1))/l) (log N/log q_1)), K = q_1^s_1; t_j = floor(((1-2δ)/l) (log N/log q_j)), Q_j = q_j^t_j, j = 1, ..., l.

(8.b) |S|^2 <= 2N^2/K + (4N/K) sum_(k=0..K-1) |sum_(n=0..N-1) e(sum_(j=1..2l) (h_j/m_j)(f_j(k+n)-f_j(n)))| <= van der Corput's inequality.

- Set S_(N,K) = (1/(KN)) sum_(k=0..K-1) |sum_(n=0..N-1) e(sum_(j=1..2l) (h_j/m_j)(f_j(k+n)-f_j(n)))|.
- Divide n ∈ {0, ..., N-1} into residue classes modulo Q_1 ... Q_l, with r_j = n mod Q_j. Each tuple (r_1,...,r_l) occurs N/(Q_1 ... Q_l)+O(1) times <= pairwise relative primality of bases.
- R_0 = {(r_1,...,r_l): 0 <= r_j < Q_j-K, j = 1, 2, ..., l}; R_1 its complement.

[p. 10]
- |R_1| <= K Q_1 ... Q_l (1/Q_1+...+1/Q_l).
- For tuples in R_0 and r_(l+j) = r_j, 1 <= j <= l, f_j(k+n)-f_j(n) = f_j(k+r_j)-f_j(r_j), j = 1, ..., 2l <= complete q_j-additivity without carry beyond Q_j.
- S_(N,K) = (1/(KN)) sum_(k=0..K-1) |sum_((r_1,...,r_l)∈R_0) e(sum_(j=1..2l) (h_j/m_j)(f_j(k+r_j)-f_j(r_j))) (N/(Q_1 ... Q_l)+O(1))| + O(K/Q_1).
- Extend to all tuples and factor into the l pairs of functions:

(8.c) S_(N,K) = (1/(K Q_1 ... Q_l)) sum_(k=0..K-1) |prod_(j=1..l) sum_(r_j=0..Q_j-1) e((h_j/m_j)(f_j(k+r_j)-f_j(r_j)) + (h_(l+j)/m_(l+j))(f_(l+j)(k+r_j)-f_(l+j)(r_j)))| + O(K/Q_1 + Q_1 ... Q_l/N).

- S_(N,K) <= (1/(K Q_1)) sum_(k=0..K-1) |sum_(r_1=0..Q_1-1) e((h_j/m_j)(f_j(k+r_j)-f_j(r_j)) + (h_(l+j)/m_(l+j))(f_(l+j)(k+r_j)-f_(l+j)(r_j)))|. [note: the last printed bound drops the preceding O(K/Q_1 + Q_1 ... Q_l/N) and uses j rather than 1 in the summand, although the sum is over r_1 and h_1 != 0 was chosen.]
- Estimate the last sum by Lemma 3.1; the paper ends the proof here. [note: the final comparison of the chosen powers of N with δ, including the preceding error terms, is not written out.]

[p. 10] Proof of Theorem 2.1.
- For j = 1, ..., l define completely q_j-additive f_j by f_j(n) = 0 for n = 0,1,... when k_j = 1, and otherwise by its digit values

(13) f_j(n) = e_(p_j)(n), n = 0,1,...,q_j-1.

- Complete q_j-additivity and (13) uniquely determine f_j. [note: q_j is used here without an explicit assignment in this proof; the common base p_j^β_j is stated on p. 12.]
- Set v_j = (p_j^α_j-1)/(p_j-1), j = 1, ..., l; g_j(n) = e_(p_j)(n)+v_j n, n = 0,1,...

[p. 11]
- Set q_(l+j) = p_j^α_j if α_j >= 2, q_(l+j) = p_j^2 if α_j = 1. Define completely q_(l+j)-additive f_(l+j) for α_j > 0 by

(14) f_(l+j)(n) = g_j(n), n = 0,1,...,q_(l+j)-1.

- If α_j = 0, f_(l+j)(n) = 0, n = 0,1,... . [note: q_(l+j) is not assigned for α_j = 0.] The paper omits details of the cases where f_j or f_(l+j) vanish identically, using the main definitions (13), (14).
- Claim:

(15) f_(l+j)(n) ≡ g_j(n) (mod q_(l+j)), 1 <= j <= l, n = 0,1,...

- (15) trivial for integers up to q_(l+j) (as stated). Induct on n, writing n = c q_(l+j)+d, integers c >= 1, 0 <= d <= q_(l+j)-1.
- Expand c = sum_(i=0..t) c_i p_j^i, d = sum_(i=0..α_j-1) d_i p_j^i in base p_j.
- f_(l+j)(n) = f_(l+j)(c)+f_(l+j)(d) ≡ sum_(i=0..t) c_i (p_j^i-1)/(p_j-1)+v_j c+e_(p_j)(d)+v_j d (mod q_(l+j)) <= additivity, induction, (14), (2).
- Last expression ≡ sum_(i=0..t) c_i (p_j^i-1)/(p_j-1)+sum_(i=0..t) c_i (p_j^(α_j+i)-p_j^i)/(p_j-1)+v_j c q_(l+j)+e_(p_j)(d)+v_j d (mod q_(l+j)); the second sum is the printed sum of c_i p_j^i (p_j^α_j-1)/(p_j-1).
- This equals sum_(i=0..t) c_i (p_j^(α_j+i)-1)/(p_j-1)+sum_(i=0..α_j-1) d_i (p_j^i-1)/(p_j-1)+v_j(c q_(l+j)+d) ≡ e_(p_j)(c q_(l+j)+d)+v_j(c q_(l+j)+d) (mod q_(l+j)) <= (2), establishing (15) as claimed.
- [note: the expansion of d, shift by α_j digits and modulus in this induction treat q_(l+j) as p_j^α_j, although q_(l+j) = p_j^2 was defined when α_j = 1. The argument for that case and the congruence modulo p_j^2 in (15) are not justified by this calculation.]
- q = prod_(j=1..l) q_(l+j). For a = 0,1,...,q-1 define R(a) = {0 <= n <= N-1: n ≡ a (mod q), e_(p_j)(n) ≡ a_j (mod m_j), j = 1, ..., l}.
- With a-vector = (a_1,...,a_l), let N(a-vector) be the left side of (3). N(a-vector) = sum_(a=0..q-1) |R(a)|, so it suffices to show

(16) |R(a)| = N/(q m_1 ... m_l)+O(N^(1-δ)).

- Put b_j = a mod q_(l+j), 1 <= j <= l.

[p. 12]
- R(a) = {0 <= n <= N-1: n ≡ a (mod q), f_j(n) ≡ a_j (mod k_j), f_(l+j)(n) ≡ a_j+v_j b_j (mod q_(l+j)) for all j}.
- [note: no proof is given here for replacing e_(p_j)(n) modulo k_j by f_j(n) modulo k_j. Also the displayed description of R(a) uses q_(l+j) rather than the required p_j^α_j in the case α_j = 1.]
- β_j divisible by u_j and α_j => both f_j and f_(l+j) are completely p_j^β_j-additive, as asserted. [note: α_j may be 0; when α_j = 1 the definition of q_(l+j) uses exponent 2, whereas β_j in Case 4 need not be divisible by 2.]
- Verify Theorem 2.6: since u_j >= 2, each q_j >= 3; k_j and p_j^α_j (the paired moduli in that theorem) are relatively prime. [note: u_j = 1 in Case 2; the text here uses u_j >= 2 without distinguishing that case.]
- f_j(p_j) = e_(p_j)(p_j) = 1, f_j(n) = 0 for n < p_j => (6).
- f_(l+j)(p_j)-p_j f_(l+j)(1) = e_(p_j)(p_j)+v+j p_j-p_j(e_(p_j)(1)+v_j) = 1 => (7). [note: the middle term is printed v + j p_j, not v_j p_j; the digit-value verification presupposes the nonzero-function cases.]
- The q_j are pairwise relatively prime since the p_j are distinct.
- Apply Theorem 2.6 with moduli k_j and p_j^α_j to get (16); summation over a proves (3). [note: (16) is inferred using the original m_j = k_j p_j^α_j although the preceding set equality used q_(l+j) as modulus; the discrepancy is left as printed.]

## Computations
[p. 4] No machine computation, implementation, search range or runtime reported. The exact block counts in Examples 2.2 and 2.3 (lengths 4 and 9^s) are derived analytically above; Example 2.5 uses [11] for a sharper error.

## Remarks
[p. 2] [10] suggested removing p_j ∤ m_j; Theorem 2.1 establishes the claimed general result and improves δ.

[p. 3–4] The authors expect that O(N^(1-δ)) in Theorem 2.1 can be improved, but in general the error cannot be bounded by every positive power of N (Example 2.3); in some cases it is bounded by a constant (Example 2.2).

[p. 5] Remark 2.7. It is probably possible to treat the case where (6) and (7) do not hold, as in [9]; this is unnecessary for the application. Several functions for each modulus can also be handled.

## Cites
[p. 12] (Uses are on pp. 2, 5, 8.)
- [1] Berend 1997: affirmative answer to Question 1.1, Theorem A and its extensions.
- [4] Coquet 1983; [5] Drmota & Skałba 2000; [7] Grabner 1993; [8] Grabner, Herendi & Tichy 1996: comparable rarefied digital-sum results for other primes and the exceptional character of such primes, cited in Example 2.5.
- [6] Erdős & Graham 1980, p. 77: Question 1.1.
- [9] Kim 1999: joint distribution of completely q-additive functions; Lemma 5 for the matrix iteration in Lemma 3.1; treatment of cases without (6), (7) suggested in Remark 2.7.
- [10] Luca & Stănică 2003: Theorem B and suggested generalization.
- [11] Newman 1969: binary digit parity on multiples of three, sharp error estimates cited in Example 2.5.
