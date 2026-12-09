L008 | pp 1-8 of 8 | done
# On the Brocard–Ramanujan Equation with 7-Free Integers and Prime Powers

## Results
[p. 1] The Brocard–Ramanujan equation is
(1) n! + 1 = x^2.

[p. 2] **Theorem 1.** The following statements hold.
- (i) For any given integer k >= 2, there are only finitely many integer solutions (n,x) of (1) with x ± 1 a k-free number. Specifically, there are at most the three solutions (4,5), (5,11), (7,71) with x ± 1 a 7-free integer.
- (ii) For any given integer l >= 2, there are only finitely many integer solutions (n,x) of (1) with x ± 1 having fewer than l prime divisors. Specifically, there is at most the solution (4,5) with x ± 1 a prime power.

[p. 6] **Theorem 2.** Let k,l,m be positive integers, k,l >= 2. Let P be a polynomial in m variables with integer coefficients and define S = {x_1*...*x_m*P(x_1,...,x_m) ± 1 | x_1,...,x_m in F_k P_l}. Then (1) has only finitely many integer solutions with x in S.

## Notation
[p. 2] π(n) = number of primes <= n; ν_p(n) = largest power of the prime p dividing n [note: the Legendre formula below uses ν_p as the exponent, not the power]; floor(x) = integer part of x.

[p. 3] For positive integers x with prime factorization x = prod_(i in I) p_i^α_i:
- ω(x) = |I| = number of distinct prime factors.
- K(x) = max_(i in I) α_i = maximum exponent.
- k-free means K(x) < k.
- [note: K(1) is not defined by the displayed maximum over an empty set; the paper does not specify a convention.]

[p. 5] For positive integers k,l >= 2:
- F_k = {x in N | K(x) < k}.
- P_l = {x in N | ω(x) < l}.
- F_k P_l = {yz | y in F_k, z in P_l}; larger than F_k union P_l.

## Proofs
[p. 2] **Preliminary results** (Section 2, [8]).

(2.a) π(n) ~ n/log(n) as n -> inf (prime number theorem).

(2.b) n/log(n) <= π(n) <= 3n/(2 log(n)), for all n >= 2 (Chebyshev refinement).
[note: the stated lower bound fails at n=2; only the upper bound is used below.]

(2.c) n! ~ n^n exp(-n) sqrt(2πn) as n -> inf (Stirling).

(2.d) (n/e)^n <= n! <= n^n, for all n >= 1.

(2.e) ν_p(n!) = sum_(i=1..inf) floor(n/p^i) (Legendre).

[p. 3]
(2.f) ν_p(n!) <= sum_(i=1..inf) n/p^i = n/(p-1) <= (2.e).

(2.g) If p^α | n!, then p <= n and α <= n/(p-1) <= (2.f), prime factorization (for a prime power divisor).

[p. 3] **Lemma 1.** Let n,x be positive integers. If x | n!, then x <= exp(3nK(x)/2).

- x = prod_(i in I) p_i^α_i <= prime factorization.
- α_i <= K(x) for all i in I => x <= prod_(i in I) p_i^K(x).
- p_i <= n and |I| <= π(n) <= x | n!, (2.g), definition of π.
- x <= n^(K(x)|I|) <= n^(K(x)π(n)) <= n^(3nK(x)/(2 log(n))) = exp(3nK(x)/2) <= (2.b).
- [note: the displayed proof uses log(n) in a denominator although n=1 is allowed; K(1) is unspecified.]

[p. 3] **Lemma 2.** Let n,x be positive integers. If x | n!, then x <= n^(n/a)*(aω(x)+1)^(nω(x)), for any positive integer a.

- x = prod_(i in I) p_i^α_i, |I| = ω(x), p_i <= n, α_i <= n/(p_i-1) for all i in I <= x | n!, (2.g).
- For a positive integer a, define J = {i in I | p_i <= aω(x)+1}.

[p. 4]
- sum_(i in J) α_i <= sum_(i in I) n/(p_i-1) <= sum_(i in I) n = nω(x) <= p_i >= 2, (2.g).
- sum_(i in I minus J) α_i <= sum_(i in I minus J) n/(p_i-1) <= sum_(i in I minus J) n/(aω(x)) <= sum_(i in I) n/(aω(x)) = n/a <= definition of J.
- x = prod_(i in I) p_i^α_i = (prod_(i in J) p_i^α_i)*(prod_(i in I minus J) p_i^α_i) <= (aω(x)+1)^(sum_(i in J) α_i)*n^(sum_(i in I minus J) α_i) <= (aω(x)+1)^(nω(x))*n^(n/a) <= bounds on primes and sums.
- [note: the displayed sum argument divides by ω(x), which is zero for x=1; this case is not separated in the proof.]

[p. 4] **Proof of Theorem 1.**
- For ε = ±1 and x >= 3, simultaneously handle both signs using
(3.a) (x-ε)(x+ε) <= 2(x-ε)^2.

(i)
- Let k be a positive integer. Suppose (n,x) solves (1), x >= 3, and x-ε is k-free: K(x-ε) < k.
- x-ε | n! = (x-ε)(x+ε) <= (1).
- x-ε <= exp(3nK(x-ε)/2) <= exp(3nk/2) <= Lemma 1.
- n! = (x-ε)(x+ε) <= 2(x-ε)^2 <= 2 exp(3nk) <= (3.a).
- (n/e)^n <= n! <= 2 exp(3nk) => (2) <= (2.d), nth root.
(2) n <= 2 exp(3k+1).

[p. 5]
- Thus finitely many solutions.
- If x ± 1 is 7-free, the paper writes "i.e., k <= 6"; (2) gives n <= 2 exp(19) < 10^9.
- [note: the paper's k-free definition is K(x-ε) < k; 7-free implies K(x-ε) <= 6, not k <= 6. The proof replaces K by k before (2). The source's numerical specialization is retained.]
- Possible solutions (4,5), (5,11), (7,71) <= computational result [2].

(ii)
- Let l be a positive integer and ε = ±1. Suppose (n,x) solves (1), x >= 3, and x-ε has fewer than l prime divisors: ω(x-ε) < l.
- x-ε <= n^(n/4)*(4ω(x-ε)+1)^(nω(x-ε)) <= n^(n/4)*(4l+1)^(nl) <= Lemma 2 with a=4.
- n! = (x-ε)(x+ε) <= 2(x-ε)^2 <= 2n^(n/2)*(4l+1)^(2nl) <= (3.a).
- (n/e)^n <= n! <= 2n^(n/2)*(4l+1)^(2nl) <= (2.d).
- n/e <= 2sqrt(n)*(4l+1)^(2l) <= nth root.
(3) n <= 4e^2*(4l+1)^(4l).
- (3) bounds n, hence finitely many solutions.
- If x ± 1 is a prime power, (3) gives n <= 4e^2*9^8 < 10^9, as printed.
- [note: 4e^2*9^8 is approximately 1.2723*10^9, so the printed comparison with 10^9 is false. The stated specialization alone does not justify the appeal to the reported computational range.]
- Possible solution (4,5) <= computational result [2], as claimed in the paper.

[p. 6] **Proof of Theorem 2** (Section 4).
- Theorem 1 gives finiteness for S = {x_1 ± 1 | x_1 in F_k union P_l}; S has nonzero natural density, since the natural density of F_k is 1/ζ(k) ([8], ζ the Riemann zeta function). Enlarge S by using variables in F_k P_l.
- Q = X_1*...*X_m*P(X_1,...,X_m)*(X_1*...*X_m*P(X_1,...,X_m) ± 2).
- Write Q = sum_((i_1,...,i_m) in L) a_(i_1,...,i_m)*X_1^i_1*...*X_m^i_m, with L a finite subset of N^m and all a_(i_1,...,i_m) in Z.
- Total degree d = max_((i_1,...,i_m) in L) (i_1+...+i_m).
- M = sum_((i_1,...,i_m) in L) |a_(i_1,...,i_m)|.
- For all positive integers x_1,...,x_m, by the coefficient sum and total degree:
(4) Q(x_1,...,x_m) <= M*(max_(1<=i<=m) x_i)^d.
- Assume (n,x) is a positive integer solution of (1) with x in S, i.e. x = x_1*...*x_m*P(x_1,...,x_m) ± 1 for some x_1,...,x_m in F_k P_l.
- n! = Q(x_1,...,x_m) <= (1), definition of Q with the corresponding sign.

[p. 7]
(5) n! <= M*(max_(1<=i<=m) x_i)^d <= (4).
- Choose i_0 such that x_(i_0) = max_(1<=i<=m) x_i, and y in F_k, z in P_l with x_(i_0) = yz.
- y | n!, z | n! <= y,z | x_(i_0), and x_(i_0) | Q(x_1,...,x_m) = n! by the product factor of Q.
- y <= exp(3kn/2) <= Lemma 1, K(y) < k.
- z <= n^(n/(2d))*(2dl+1)^(ln) <= Lemma 2 with a=2d, ω(z) < l.
- n! <= M*(exp(3kn/2)*n^(n/(2d))*(2dl+1)^(ln))^d <= (5), x_(i_0)=yz.
- (n/e)^n <= n! <= M*(exp(3kn/2)*n^(n/(2d))*(2dl+1)^(ln))^d <= (2.d).
- M is a positive integer, M^(1/n) <= M.
- n/e <= M exp(3kd/2) sqrt(n)*(2dl+1)^(dl) <= nth root.
- n <= M^2 exp(3kd+2)*(2dl+1)^(2dl) => finitely many solutions.
- [note: the statement allows the zero polynomial; the displayed proof assumes d>0 (a=2d) and M>0. The proof also explicitly restricts to positive (n,x), while the statement says integer solutions.]

## Computations
[p. 1, 5] No new computation is described. Berndt and Galway [2] are reported to have searched up to 10^9; no algorithm or runtime is specified here. Only (n,x) = (4,5), (5,11), (7,71) are known. Section 3 uses this range to restrict the 7-free and prime-power cases; see the notes on the numerical specializations in the proof of Theorem 1.

## Remarks
[p. 5] **Remark.** Let (u_m) be the Fermat (respectively Mersenne) numbers. Since u_m-1 (respectively u_m+1) is a prime power, n!+1 = u_m^2 has the unique solution (n,m)=(4,1) (respectively no solutions).

[p. 7] **Remark on the Resolution of the Brocard–Ramanujan Problem.** For a suitable multivariate polynomial P, does the set S of Theorem 2, with variables running through F_k P_l, contain all odd positive integers except perhaps a few, for sufficiently large k,l? An affirmative answer would resolve the Brocard–Ramanujan problem according to Theorem 2.

## Cites
[p. 8]
- [2] Berndt and Galway 2000: reported search of (1) up to 10^9, used for the explicit solution restrictions in Theorem 1 (pp. 1, 5).
- [8] Hardy and Wright 1979 (5th ed.): classical prime-counting, factorial and valuation results (Section 2, pp. 2–3); natural density of F_k (p. 6).
