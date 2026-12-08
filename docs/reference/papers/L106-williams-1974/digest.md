L106 | pp 1-7 of 7 | done

# Mertens' Theorem for Arithmetic Progressions

## Results

[p. 4] Throughout: integer k >= 1, integer 1 <= l <= k, (l,k)=1; x -> inf.

**Theorem 1.** prod_(p<=x, p≡l(mod k)) (1-1/p) = (e^(-c) k/φ(k) prod_(χ!=χ_0) (K(1,χ)/L(1,χ))^(χ̄(l)))^(1/φ(k)) (log x)^(-1/φ(k)) + O((log x)^(-1/φ(k)-1)).

φ(k) is Euler's totient; the character product is over all nonprincipal characters mod k; the O-constant depends only on k.

[p. 5] **Theorem 2.** For l ≡ 1, 5, 7, 11, 13, 17, 19, 23 (mod 24),

prod_(p<=x, p≡l(mod 24)) (1-1/p) = (α_l e^(-c))^(1/8) (prod_(p≡l(mod 24)) (1-1/p^2))^(1/2) (log x)^(-1/8) + O((log x)^(-9/8)),

where

- α_1 = 2π^4/(9c_1 c_2 c_3), α_5 = 2c_1 c_2/c_3, α_7 = c_2 c_3/(2c_1), α_11 = 2c_1 c_3/c_2.
- α_13 = 2c_1 c_3/c_2, α_17 = 9c_2 c_3/(8c_1), α_19 = 8c_1 c_2/c_3, α_23 = π^4/(8c_1 c_2 c_3).
- c_1 = log(1+sqrt(2)), c_2 = log(2+sqrt(3)), c_3 = log(5+2sqrt(6)).

[p. 6] **Theorem 3.** sum_(m<=x, p|m => p≡l(mod k)) 1/m ~ (1/Γ(1+1/φ(k))) (φ(k)/k prod_(χ!=χ_0) (L(1,χ)/K(1,χ))^(χ̄(l)))^(1/φ(k)) (log x)^(1/φ(k)), as x -> inf.

## Notation

[p. 1] p runs over primes, (l,k) denotes gcd, c is Euler's constant; φ is Euler's totient.

[p. 2] χ: Dirichlet character mod k; χ_0: principal character; χ̄: complex conjugate; s=σ+it. k_χ(n), n=1,2,..., is completely multiplicative.

(2.1) k_χ(p) = p(1-(1-χ(p)/p)(1-1/p)^(-χ(p))).

[p. 3] K(s,χ) and L(s,χ) are Dirichlet series.

(2.g1) K(s,χ) = sum_(n>=1) k_χ(n)/n^s.

(2.5) L(s,χ) = sum_(n>=1) χ(n)/n^s.

[p. 6] T is a set of primes; τ=τ(T)>0; Γ is the gamma function.

## Proofs

### 1. Introduction

[p. 1] Earlier formulas:

(1.1) prod_(p<=x) (1-1/p) = e^(-c)(log x)^(-1) + O((log x)^(-2)) (Mertens).

(1.2) prod_(p<=x, p≡l(mod 4)) (1-1/p) = (β_l e^(-c) prod_(p≡l(mod 4)) (1-1/p^2))^(1/2) (log x)^(-1/2) + O((log x)^(-3/2)), l=1,3, β_1=π, β_3=π/2 (Uchiyama 1971 [5]).

### 2. Dirichlet series K(s,χ)

[p. 2]

- (2.a) k_χ(p) = sum_(n>=2) (1/p^(n-1)) (χ(p) χ(p)(χ(p)+1)...(χ(p)+n-2)/(n-1)! - χ(p)(χ(p)+1)...(χ(p)+n-1)/n!) <= binomial expansion in (2.1).
- (2.b) k_χ(p) = sum_(n>=2) χ(p)(χ(p)+1)...(χ(p)+n-2)(n-1)(χ(p)-1)/(p^(n-1)n!) <= (2.a).
- (2.c) k_χ(p) = χ(p)(χ(p)-1)/(2p) + χ(p)(χ(p)-1) sum_(n>=3) ((χ(p)+1)...(χ(p)+n-2)/(p^(n-1)(n-1)!)) ((n-1)/n) <= separate n=2 in (2.b).
- (2.d) |χ(k)+j| <= j+1 for j=2,3,...; |(χ(p)-1)(χ(p)+1)| = |χ(p)^2-1| <= 2. [note: the source prints χ(k), not χ(p), in the first inequality despite applying it to the last sum.]
- (2.e) |k_χ(p)| <= 1/p + sum_(n>=3) (1/p^(n-1))((n-1)/n) <= 1/p + sum_(n>=3) 1/p^(n-1) = 1/(p-1) <= (2.c), (2.d), |χ(p)|<=1.
- (2.2) |k_χ(p)/p^s| <= 1/((p-1)p^σ) (< 1 for σ>0) <= (2.e).
- (2.f) sum_p |sum_(n>=1) (k_χ(p)/p^s)^n| <= sum_p sum_(n>=1) (1/((p-1)p^σ))^n = sum_p 1/((p-1)p^σ-1) <= (2^(σ+1)/(2^σ-1)) sum_p 1/p^(σ+1) < +inf for σ>0 <= (2.2), geometric series.

[p. 3]

- (2.g) prod_p (1-k_χ(p)/p^s)^(-1) = prod_p (1+sum_(n>=1) (k_χ(p)/p^s)^n) converges absolutely for σ>0 <= (2.f).
- K(s,χ) in (2.g1) converges absolutely for σ>0 and equals prod_p (1-k_χ(p)/p^s)^(-1) <= complete multiplicativity, (2.f), (2.g).
- (2.3) K(1,χ) = sum_(n>=1) k_χ(n)/n = prod_p (1-k_χ(p)/p)^(-1) != 0 <= absolute convergence and nonzero factors.
- (2.h) sum_(p>=x) |k_χ(p)|/p = O(1/x) <= (2.2) at s=1.
- (2.4) prod_(p<=x) (1-k_χ(p)/p)^(-1) = K(1,χ)+O(1/x) <= (2.3), (2.h), standard product-tail argument.
- For χ!=χ_0, (2.5) converges for σ>0 and (2.i) L(1,χ) = sum_(n>=1) χ(n)/n = prod_p (1-χ(p)/p)^(-1) != 0 (known Dirichlet L-series facts).
- (2.6) For χ!=χ_0, prod_(p<=x) (1-χ(p)/p) = 1/L(1,χ)+O(1/log x), as x -> inf <= [3, §109].

### 3. Theorem 1

[p. 4]

- (3.a) sum_χ χ(p)χ̄(l) = φ(k) if p≡l(mod k), 0 otherwise <= character orthogonality.
- (3.1) prod_(p<=x, p≡l(mod k)) (1-1/p)^φ(k) = prod_χ (prod_(p<=x) (1-1/p)^χ(p))^χ̄(l) <= (3.a).
- For χ!=χ_0, prod_(p<=x) (1-1/p)^χ(p) = prod_(p<=x) (1-χ(p)/p) prod_(p<=x) (1-k_χ(p)/p)^(-1) = (1/L(1,χ)+O(1/log x))(K(1,χ)+O(1/x)) <= (2.1), (2.4), (2.6).
- (3.2) For χ!=χ_0, prod_(p<=x) (1-1/p)^χ(p) = K(1,χ)/L(1,χ)+O(1/log x) <= preceding step.
- (3.3) prod_(p<=x) (1-1/p)^χ_0(p) = e^(-c) k/φ(k) (log x)^(-1) + O((log x)^(-2)) <= (1.1), omit primes dividing k from the Mertens product.
- Theorem 1 <= (3.1), (3.2), (3.3), multiply the finitely many factors and take the φ(k)-th root.

### 4. Theorem 2

[p. 5]

- (4.a) For real χ mod k, k_χ(p)=0 if χ(p)=1 or 0, and k_χ(p)=1/p if χ(p)=-1 <= (2.1).
- (4.1) K(1,χ) = prod_(χ(p)=-1) (1-1/p^2)^(-1) <= (2.3), (4.a).
- All characters mod k are real iff k divides 24. Take k=24; the other cases can be deduced from this.
- (4.b) φ(24)-1=7 nonprincipal characters. Their +1 and -1 residue classes mod 24 are as follows (0 on nonunits):

| Character | +1 | -1 |
| --- | --- | --- |
| χ_1 | 1, 7, 13, 19 | 5, 11, 17, 23 |
| χ_2 | 1, 5, 13, 17 | 7, 11, 19, 23 |
| χ_3 | 1, 5, 7, 11 | 13, 17, 19, 23 |
| χ_4 | 1, 11, 13, 23 | 5, 7, 17, 19 |

[p. 6] (4.b), continued:

| Character | +1 | -1 |
| --- | --- | --- |
| χ_5 | 1, 7, 17, 23 | 5, 11, 13, 19 |
| χ_6 | 1, 5, 19, 23 | 7, 11, 13, 17 |
| χ_7 | 1, 11, 17, 19 | 5, 7, 13, 23 |

- K(1,χ_i), 1<=i<=7, follow immediately <= (4.1), (4.b).
- (4.c) L(1,χ_1)=π/(2sqrt(3)), L(1,χ_2)=π/3, L(1,χ_3)=π/sqrt(6), L(1,χ_4)=c_2/sqrt(3), L(1,χ_5)=2sqrt(2)c_1/3, L(1,χ_6)=c_3/sqrt(6), L(1,χ_7)=π/(3sqrt(2)) <= [2, Theorem 217].
- Theorem 2 <= substitute (4.1), (4.b), (4.c) into Theorem 1.

### 5. Theorem 3

[p. 6]

- (5.a) If T is a set of primes with sum_(p<=x, p∈T) (log p)/p ~ τ log x as x -> +inf, where τ=τ(T)>0, then sum_(m<=x, p|m => p∈T) 1/m ~ (e^(-cτ)/Γ(τ+1)) prod_(p<=x, p∈T) (1-1/p)^(-1) as x -> +inf <= Rieger [4].
- Set T={p prime: p≡l(mod k)}; then τ=1/φ(k).
- Theorem 3 <= (5.a), invert Theorem 1's asymptotic and substitute τ=1/φ(k); the factors involving e^(-c/φ(k)) cancel.

## Computations

[p. 5-6] Theorem 2 explicitly evaluates the leading constants for the eight reduced residue classes mod 24, by (4.1), the seven real character tables (4.b) and the L-values (4.c). No numerical computations, search bounds or run times are reported.

## Remarks

[p. 4] Improve the error in Theorem 1 by using the prime number theorem for (1.1) and the prime number theorem for arithmetic progressions for (2.6).

[p. 5] The real-character cases k|24 other than k=24 can be deduced from k=24.

[p. 7] Bateman points out an alternative proof of Theorem 3 via [3, §§181, 183]; the proof is not given.

## Cites

[p. 3-7]

[2] Landau 1958: Elementary Number Theory, Theorem 217, the seven L(1,χ_i) values used in Theorem 2.

[3] Landau 1953: Primzahlen, 2nd ed., §109 for (2.6); §§181, 183 for the indicated alternative proof of Theorem 3.

[4] Rieger 1969: Zahlentheoretische Anwendung eines Taubersatzes mit Restglied, Math. Ann. 182, 243-248; (5.a).
