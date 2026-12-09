L091 | pp 1-9 of 9 | done
# On the Distribution of Perfect Powers

## Results
[p. 1] Nyblom [3]: N(x) ~ sqrt(x). The paper obtains
N(x) = sqrt(x) + x^(1/3) + x^(1/5) - x^(1/6) + x^(1/7) + o(x^(1/7)).
Consequently sqrt(x) + x^(1/3) < N(x) < sqrt(x) + x^(1/3) + x^(1/5).
[note: the inequalities are stated without an explicit threshold on x; they follow asymptotically.]

[p. 2] Theorem 4. If x >= 4 and p_1,...,p_m are the primes <= floor(log_2 x), then for k >= m,
N(x) = |union_(i=1..k) A_(p_i)(x)|.
Also A_(p_i)(x) = {1} for i >= m+1.

[p. 3] Theorem 5. Let p_n be the n-th prime, where n >= 2 is an arbitrary but fixed positive integer. Then
(3) N(x) = sum_(k=1..n-1) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n-1, p_(i_1)*...*p_(i_k)<p_n) x^(1/(p_(i_1)*...*p_(i_k))) + g(x)x^(1/p_n),
where lim_(x->inf) g(x) = 1. The inner sum ranges over the k-element subsets {i_1,...,i_k} of {1,...,n-1} with product p_(i_1)*...*p_(i_k) < p_n.

[p. 8] Theorem 6. Consider the n open intervals (0,1^2), (1^2,2^2),...,((n-1)^2,n^2). Let S(n) count those containing some perfect power. Then lim_(n->inf) S(n)/n = 0. Thus almost all these open intervals are empty.

[p. 8] Theorem 7. Consider the n open intervals (0,1^2), (1^2,2^2),...,((n-1)^2,n^2). Let F(n) count the perfect powers in these intervals. Then F(n) ~ n^(2/3).

## Notation
[p. 1] A perfect power is a natural number m^n with m a positive integer and n >= 2. N(x) counts distinct perfect powers <= x, including 1 (A001597).
[p. 2] |A| is the cardinality of A; A_n(x) = {k^n : k in N, k^n <= x}, n >= 2. floor(.) is the integer-part function. [n_1,...,n_m] is the least common multiple of its arguments. p_n is the n-th prime (p_1 = 2, p_2 = 3, p_3 = 5, p_4 = 7, p_5 = 11, p_6 = 13,...).
[p. 3] log_2 x = log x/log 2; in Theorem 5, k = floor(log_2 x)+1 before k is reused as a summation index; p_m is the largest prime <= floor(log_2 x).
[p. 4] S(x) = max{n+1,k} in the proof of Theorem 5 (distinct from S(n) in Theorem 6).
[p. 5] B(x), C(x) are defined by (19), (20).
[p. 8] S(n), F(n) as in Theorems 6 and 7.

## Proofs
[p. 2] Lemma 1. (Inclusion-exclusion principle.) For a given finite collection of sets A_1,...,A_n,
(1.a) |union_(i=1..n) A_i| = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) |A_(i_1) ∩ ... ∩ A_(i_k)|,
where the inner sum ranges over all k-element subsets {i_1,...,i_k} of {1,...,n}.
- Proof <= [1, p. 233] or [2, p. 84].

[p. 2] Lemma 2. |A_n(x)| = floor(x^(1/n)), where floor(.) is the integer-part function.
- k^n <= x <=> k <= x^(1/n) <= taking the n-th root.
- |A_n(x)| = floor(x^(1/n)) <= counting k.

[p. 2] Lemma 3. For any set of m >= 2 positive integers {n_1,...,n_m}, all > 1,
(3.a) intersection_(i=1..m) A_(n_i)(x) = A_([n_1,...,n_m])(x),
where [n_1,...,n_m] is their least common multiple.
- Proof <= Nyblom [4]; not reproduced in the paper.

[p. 2] Theorem 4 (statement in Results).
- Proof <= Nyblom [4]; not reproduced in the paper.

[p. 3] Preliminary identities:
(1) (a+b)^n = sum_(k=0..n) binom(n,k)a^(n-k)b^k.
(2) |a_1+...+a_r| <= |a_1|+...+|a_r|, for real a_1,...,a_r.

[p. 3] Theorem 5 (statement (3) in Results).
- Let x >= 4, k = floor(log_2 x)+1 = floor(log x/log 2)+1, and p_1,...,p_m be all primes <= floor(log_2 x); n >= 2 fixed.
- (4) p_1 < ... < p_m <= floor(log_2 x) < floor(log_2 x)+1 = k <= p_(m+1) < p_(m+2) < ... <= definition of k,m.
- For i >= m+1, 1 < x^(1/p_i) <= x^(1/k) < x^(1/(log x/log 2)) = 2 <= (4).
- |A_(p_i)(x)| = 1, hence A_(p_i)(x) = {1} for i >= m+1 <= Lemma 2. k and m are increasing functions of x (paper's wording).
- (5) p_m < k <= (4).
- (6) m < p_m <= p_m is the m-th prime.
- (7) m < k <= (5), (6).
- (8) p_m < p_k <= (7).

[p. 4]
- First relation: m < k <= n < n+1; hence p_m < p_k <= p_n < p_(n+1).
- Second relation: m <= n < n+1 <= k; hence p_m <= p_n < p_(n+1) <= p_k.
- Third relation: n < n+1 <= m < k; hence p_n < p_(n+1) <= p_m < p_k.
- Set S(x) = max{n+1,k}.
- (9) |union_(i=1..n) A_(p_i)(x)| <= N(x) < |union_(i=1..n) A_(p_i)(x)| + sum_(i=n+1..S(x)) |A_(p_i)(x)| = |union_(i=1..n) A_(p_i)(x)| + sum_(i=n+1..S(x)) floor(x^(1/p_i)) <= |union_(i=1..n) A_(p_i)(x)| + (S(x)-n)floor(x^(1/p_(n+1))) <= the three relations, Theorem 4, Lemma 2 (x >= 4).
- There exists x_0 such that x >= x_0 implies the third relation holds <= n fixed, m increases.
- S(x)-n is either 1 or k-n < k-1 = floor(log x/log 2) <= log x/log 2.
- (10) S(x)-n <= log x/log 2 <= x >= 4 and previous step.
- (11) |union_(i=1..n) A_(p_i)(x)| <= N(x) < |union_(i=1..n) A_(p_i)(x)| + (log x/log 2)x^(1/p_(n+1)) <= (9), (10).
- (12) |union_(i=1..n) A_(p_i)(x)| = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) |A_(p_(i_1))(x) ∩ ... ∩ A_(p_(i_k))(x)| <= Lemma 1.
- (12.a) A_(p_(i_1))(x) ∩ ... ∩ A_(p_(i_k))(x) = A_([p_(i_1),...,p_(i_k)])(x) = A_(p_(i_1)*...*p_(i_k))(x) <= Lemma 3, distinct primes.

[p. 5]
- (13) |A_(p_(i_1))(x) ∩ ... ∩ A_(p_(i_k))(x)| = |A_(p_(i_1)*...*p_(i_k))(x)| = floor(x^(1/(p_(i_1)*...*p_(i_k)))) <= (12.a), Lemma 2.
- (14) |union_(i=1..n) A_(p_i)(x)| = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) floor(x^(1/(p_(i_1)*...*p_(i_k)))) = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) x^(1/(p_(i_1)*...*p_(i_k))) - sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) (x^(1/(p_(i_1)*...*p_(i_k))) - floor(x^(1/(p_(i_1)*...*p_(i_k))))) <= (12), (13).
- (15) 0 <= x^(1/(p_(i_1)*...*p_(i_k))) - floor(x^(1/(p_(i_1)*...*p_(i_k)))) < 1 <= floor.
- (16) |sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) (x^(1/(p_(i_1)*...*p_(i_k))) - floor(x^(1/(p_(i_1)*...*p_(i_k)))))| <= sum_(k=1..n) sum_(1<=i_1<...<i_k<=n) 1 = sum_(k=1..n) binom(n,k) <= sum_(k=0..n) binom(n,k) = (1+1)^n = 2^n <= (15), (1), (2).
- (17) sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) (x^(1/(p_(i_1)*...*p_(i_k))) - floor(x^(1/(p_(i_1)*...*p_(i_k))))) = O(1) <= (16), n fixed.
- (18) |union_(i=1..n) A_(p_i)(x)| = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) x^(1/(p_(i_1)*...*p_(i_k))) + O(1) <= (14), (17).
- (19) B(x) = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n, p_(i_1)*...*p_(i_k)<p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))).
- (20) C(x) = sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n, p_(i_1)*...*p_(i_k)>p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))) = o(x^(1/p_(n+1))) <= each product > p_(n+1), n fixed.

[p. 6]
- (21) sum_(k=1..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n) x^(1/(p_(i_1)*...*p_(i_k))) = B(x)+C(x) <= (19), (20) (no product equals the prime p_(n+1)).
- (22) |union_(i=1..n) A_(p_i)(x)| = B(x)+C(x)+O(1) <= (18), (21).
- B(x)+C(x)+O(1) <= N(x) < B(x)+C(x)+O(1)+(log x/log 2)x^(1/p_(n+1)) <= (22), (11).
- (23) C(x)+O(1) <= N(x)-B(x) < C(x)+O(1)+(log x/log 2)x^(1/p_(n+1)) <= previous step.
- (23.a) -ε < (N(x)-B(x))/(log x * x^(1/p_(n+1))) < 1/log 2 + ε (ε > 0) <= (23), (20).
- (24) N(x) = B(x)+O(log x * x^(1/p_(n+1))) <= (23.a).
- (25) For k = 1,...,n, sum_(1<=i_1<...<i_k<=n, p_(i_1)*...*p_(i_k)<p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))) = sum_(1<=i_1<...<i_k<=n, p_(i_1)*...*p_(i_k)<p_n) x^(1/(p_(i_1)*...*p_(i_k))) + sum_(1<=i_1<...<i_k<=n, p_n<=p_(i_1)*...*p_(i_k)<p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))) <= split at p_n.
- (26) For k = 1,...,n-1, sum_(1<=i_1<...<i_k<=n, p_(i_1)*...*p_(i_k)<p_n) x^(1/(p_(i_1)*...*p_(i_k))) = sum_(1<=i_1<...<i_k<=n-1, p_(i_1)*...*p_(i_k)<p_n) x^(1/(p_(i_1)*...*p_(i_k))) <= product < p_n excludes p_n.
- (27) For k = 2,...,n, sum_(1<=i_1<...<i_k<=n, p_n<=p_(i_1)*...*p_(i_k)<p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))) = sum_(1<=i_1<...<i_k<=n, p_n<p_(i_1)*...*p_(i_k)<p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))) <= a product of >=2 distinct primes cannot equal p_n.
- (28) For k = 1, sum_(1<=i_1<=n, p_n<=p_(i_1)<p_(n+1)) x^(1/p_(i_1)) = x^(1/p_n) <= consecutive primes.

[p. 7]
- B(x) = sum_(k=1..n-1) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n-1, p_(i_1)*...*p_(i_k)<p_n) x^(1/(p_(i_1)*...*p_(i_k))) + x^(1/p_n) + sum_(k=2..n) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n, p_n<p_(i_1)*...*p_(i_k)<p_(n+1)) x^(1/(p_(i_1)*...*p_(i_k))) <= (19), (25)-(28).
- (29) B(x) = sum_(k=1..n-1) (-1)^(k+1) sum_(1<=i_1<...<i_k<=n-1, p_(i_1)*...*p_(i_k)<p_n) x^(1/(p_(i_1)*...*p_(i_k))) + x^(1/p_n) + o(x^(1/p_n)) <= remaining products > p_n.
- (3) <= (29), (24).

[p. 7] Examples, each with lim_(x->inf) g(x) = 1:
- (30) n = 2: N(x) = sqrt(x) + g(x)x^(1/3) <= Theorem 5.
- n = 3: N(x) = sqrt(x) + x^(1/3) + g(x)x^(1/5) <= Theorem 5.
- n = 4: N(x) = sqrt(x) + x^(1/3) + x^(1/5) - x^(1/6) + g(x)x^(1/7) <= Theorem 5.
- sqrt(x) + x^(1/3) < N(x) < sqrt(x) + x^(1/3) + x^(1/5) <= n = 4 example.
- n = 5: N(x) = sqrt(x) + x^(1/3) + x^(1/5) - x^(1/6) + x^(1/7) - x^(1/10) + g(x)x^(1/11) <= Theorem 5.

[p. 8] Theorem 6 (statement in Results).
- N(x) = sqrt(x) + f(x)sqrt(x), lim_(x->inf) f(x) = 0 <= Nyblom [3].
- N(n^2) = n + f(n^2)n <= substitution; the n squares are 1^2,2^2,...,n^2.
- 0 <= S(n) <= N(n^2)-n = f(n^2)n <= each nonempty interval contains >=1 non-square perfect power.
- 0 <= S(n)/n <= f(n^2) <= divide by n.
- lim_(n->inf) S(n)/n = 0 <= lim_(x->inf) f(x) = 0.

[p. 8] Theorem 7 (statement in Results).
- N(n^2) = n + g(n^2)n^(2/3) <= (30); the n squares are 1^2,2^2,...,n^2.
- F(n) = N(n^2)-n = g(n^2)n^(2/3) ~ n^(2/3) <= definition of F(n), lim_(x->inf) g(x) = 1.

## Computations
[p. 1] First terms of A001597: 1, 4, 8, 9, 16, 25, 27, 32, 36, 49, 64, 81, 100, 121, 125, 128,...
[p. 7] Symbolic examples n = 2,3,4,5 are in Proofs. No computational algorithm, experimental range or runtime reported.

## Remarks
[p. 8] No open questions or suggested improvements stated.

## Cites
[p. 9] [1] Hardy and Wright (1960): inclusion-exclusion, p. 233 (Lemma 1).
[2] LeVeque (1958): inclusion-exclusion, p. 84 (Lemma 1).
[3] Nyblom (2006): N(x) ~ sqrt(x) (Introduction, Theorem 6).
[4] Nyblom (2008): exact counting via inclusion-exclusion; LCM intersection (Lemma 3), prime-exponent union (Theorem 4).
