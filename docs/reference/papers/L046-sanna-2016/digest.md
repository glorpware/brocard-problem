L046 | pp 1-8 of 8 | done

# The p-Adic Valuation of Lucas Sequences
[p. 1]

## Results
[p. 3]

Throughout, (u_n) is the nondegenerate Lucas sequence defined in Notation, p is prime, and n is a positive integer unless stated otherwise.

**Theorem 1.5.** If p ∤ b, then ν_p(u_n) equals:
- ν_p(n) + ν_p(u_p) - 1 if p | Δ, p | n;
- 0 if p | Δ, p ∤ n;
- ν_p(n) + ν_p(u_(pτ(p))) - 1 if p ∤ Δ, τ(p) | n, p | n;
- ν_p(u_(τ(p))) if p ∤ Δ, τ(p) | n, p ∤ n;
- 0 if p ∤ Δ, τ(p) ∤ n.

If p | b, then p ∤ u_n for every positive integer n (Lemma 2.1(i)).

**Corollary 1.6.** If p >= 3 and p ∤ b, then for every positive integer n, ν_p(u_n) equals:
- ν_p(n) + ν_p(u_p) - 1 if p | Δ, p | n;
- 0 if p | Δ, p ∤ n;
- ν_p(n) + ν_p(u_(τ(p))) if p ∤ Δ, τ(p) | n;
- 0 if p ∤ Δ, τ(p) ∤ n.

**Corollary 1.7.** If p >= 5 and p ∤ b, then for every positive integer n, ν_p(u_n) equals:
- ν_p(n) if p | Δ;
- ν_p(n) + ν_p(u_(τ(p))) if p ∤ Δ, τ(p) | n;
- 0 if p ∤ Δ, τ(p) ∤ n.

## Notation
[p. 2]

- a,b relatively prime integers; f(X) = X^2 - aX - b; u_0 = 0, u_1 = 1, u_n = a u_(n-1) + b u_(n-2) for integers n >= 2.
- α,β the complex roots of f; α+β = a, αβ = -b; Δ = a^2+4b = (α-β)^2.
- Nondegenerate: b != 0 and α/β not a root of unity; hence α != β and Δ != 0.
- ν_p(x): p-adic valuation; p || x denotes exact divisibility by p; (x|p): Legendre symbol.
- F_n: Fibonacci numbers; ℓ(p) = min{k >= 1 : p | F_k}.
- [p. 3] For all nonnegative integers n:
  
  (1.1) u_n = (α^n - β^n)/(α-β).
- [p. 4] τ(p) = min{k >= 1 : p | u_k}, the rank of apparition (defined if p ∤ b by Lemma 2.1(iii)).
- (2.a) Companion sequence: v_0 = 1, v_1 = a, v_n = a v_(n-1) + b v_(n-2) for integers n >= 2; v_n = α^n + β^n for all nonnegative integers n. [note: the printed v_0 = 1 contradicts the displayed root formula, which gives 2 at n = 0; the proof of Lemma 4.1 uses r_0 = 2.]
- (2.b) In the nondegenerate case u_n != 0 and v_n != 0 for all positive integers n; ν_p(u_n) is finite.
- (2.c) For the binomial formula, take α = (a+sqrt(Δ))/2, β = (a-sqrt(Δ))/2.
- ũ_m, f̃, Δ̃: Lucas sequence, characteristic polynomial and discriminant obtained by replacing roots α,β with α^n,β^n as in Lemma 2.3; n may vary.

## Proofs
[p. 2]

### Theorem 1.1. [3]
[p. 2] For each positive integer n and each prime p != 2,5:
- ν_2(F_n) = 0 if n ≡ 1,2 (mod 3);
- ν_2(F_n) = 1 if n ≡ 3 (mod 6);
- ν_2(F_n) = 3 if n ≡ 6 (mod 12);
- ν_2(F_n) = ν_2(n)+2 if n ≡ 0 (mod 12);
- ν_5(F_n) = ν_5(n);
- ν_p(F_n) = ν_p(n)+ν_p(F_(ℓ(p))) if n ≡ 0 (mod ℓ(p)), and 0 if n not≡ 0 (mod ℓ(p)).

Proof in [3], not supplied here.

### Lemma 1.2. (Lifting-the-exponent lemma)
[p. 2] For all odd primes p, all integers c,d with p ∤ cd and p | c-d, and every positive integer n, ν_p(c^n-d^n) = ν_p(n)+ν_p(c-d).

No proof supplied in the paper.

### Corollary 1.3.
[p. 3] If α,β are integers and p is an odd prime with p ∤ b and p | Δ, then ν_p(u_n) = ν_p(n) for every positive integer n.
- p ∤ αβ, p | α-β <= αβ = -b, Δ = (α-β)^2.
- ν_p(u_n) = ν_p(α^n-β^n) - ν_p(α-β) = ν_p(n) <= (1.1), Lemma 1.2.

### Theorem 1.4. [6]
[p. 3] For each prime p with p ∤ abΔ:
- ν_p(u_n) = ν_p(ξ_p + n/τ(p)) + ν_p(u_(τ(p))) if n ≡ 0 (mod τ(p));
- ν_p(u_n) = 0 if n not≡ 0 (mod τ(p));

where τ(p) is the least positive integer with p | u_(τ(p)), and ξ_p is given by the p-adic logarithm of (αβ^(-1))^τ(p) - 1, with α,β considered as elements of the quadratic extension Q_p(sqrt(Δ)).

Proof in [6], not supplied here.

### Theorem 1.5.
[p. 8] Statement in Results.
- Cases p | Δ <= Lemma 4.3.
- Cases p ∤ Δ, τ(p) | n <= Lemma 4.4 (see note there).
- Case p ∤ Δ, τ(p) ∤ n => ν_p(u_n) = 0 <= Lemma 2.1(iv).

### Corollary 1.6.
[p. 8] Statement in Results.
- For p >= 3 with p ∤ Δ and τ(p) | n, ν_p(u_(pτ(p))) = ν_p(u_(τ(p)))+1 <= Lemma 3.2 (p >= 5 or p = 3, 3 ∤ Δ).
- For p ∤ n, ν_p(n) = 0; combine the two cases with τ(p) | n <= Theorem 1.5, Lemma 3.2. Other cases unchanged.

### Corollary 1.7.
[p. 8] Statement in Results.
- For p >= 5, p ∤ b, p | Δ, ν_p(u_p) = 1 <= Lemma 3.1.
- For p | Δ, ν_p(u_n) = ν_p(n) for p | n and for p ∤ n <= Corollary 1.6. Other cases unchanged.

### 2. Preliminaries on Lucas sequences
[p. 4] Reduction to the nondegenerate case:
- Degenerate (a,b) ∈ {(±2,-1), (±1,-1), (0,±1), (±1,0)} <= [5, pp. 5-6].
- In these cases (u_n) is eventually periodic with values in {0,-1,+1}, or equals (n)_(n>=0), or equals ((-1)^(n-1)n)_(n>=0); valuation study trivial.

### Lemma 2.1.
[p. 4] Let p be prime.
- (i) If p | b, then p ∤ u_n and p ∤ v_n for each positive integer n.
- (ii) u_p ≡ (Δ|p) (mod p), where (·|p) is the Legendre symbol. [note: the statement says all primes; the usual Legendre symbol is defined for odd primes.]
- (iii) If p ∤ b, then τ(p) := min{k >= 1 : p | u_k} is well-defined and is the rank of apparition of p in (u_n).
- (iv) If p ∤ b, then for each positive integer n, p | u_n <=> τ(p) | n.
- (v) If p ∤ b, then τ(p) = p <=> p | τ(p) <=> p | Δ.

Basic divisibility facts; no proof supplied in the paper.

### Lemma 2.2.
[p. 4] For every positive integer n:

(2.d) 2^(n-1) u_n = sum_(k=0..floor((n-1)/2)) binom(n,2k+1) a^(n-(2k+1)) Δ^k.
- (2.d) <= (1.1), (2.c), binomial theorem.

### Lemma 2.3.
[p. 4] For all positive integers k,n, u_(kn) = ũ_k u_n, where (ũ_m)_(m>=0) is the Lucas sequence with characteristic polynomial f̃(X) = X^2 - v_n X + (-b)^n. Moreover gcd(v_n,(-b)^n) = 1, (ũ_m) is nondegenerate, and the discriminant of f̃ is Δ̃ = u_n^2 Δ.
- α̃ := α^n, β̃ := β^n are roots of f̃ <= (2.a), α^n β^n = (αβ)^n = (-b)^n.
- (ũ_m) nondegenerate <= original nondegeneracy.
- Δ̃ = (α̃-β̃)^2 = (((α^n-β^n)/(α-β)) * (α-β))^2 = u_n^2 Δ != 0 <= (1.1).
- [p. 5] u_(kn) = (α^(kn)-β^(kn))/(α-β) = ((α̃^k-β̃^k)/(α̃-β̃))*((α^n-β^n)/(α-β)) = ũ_k u_n <= (1.1).
- gcd(v_n,(-b)^n) = 1 <= Lemma 2.1(i).

### Lemma 3.1.
[p. 5] If p >= 5 is prime, p ∤ b and p | Δ, then ν_p(u_p) = 1.
- (3.1) 2^(p-1) u_p ≡ sum_(k=0..floor((p-1)/2)) binom(p,2k+1) a^(p-(2k+1)) Δ^k ≡ p a^(p-1) + binom(p,3) a^(p-3) Δ + ... ≡ p a^(p-1) (mod p^2) <= Lemma 2.2, p | Δ, p >= 5 => p | binom(p,3).
- p ∤ a <= p | Δ = a^2+4b, p ∤ b, p >= 5.
- ν_p(u_p) = ν_p(2^(p-1)u_p) = 1 <= (3.1).

### Lemma 3.2.
[p. 5] If p is prime and p ∤ b, then

(3.2) ν_p(u_(pτ(p))) >= ν_p(u_(τ(p))) + 1,

with equality if either p >= 5, or p = 3 and 3 ∤ Δ.
- u_(pτ(p)) = ũ_p u_(τ(p)), f̃(X) = X^2 - v_(τ(p)) X + (-b)^τ(p), Δ̃ = u_(τ(p))^2 Δ <= Lemma 2.3.
- ν_p(u_(pτ(p))) = ν_p(u_(τ(p)))+ν_p(ũ_p); p | u_(τ(p)) => p | Δ̃ => p | ũ_p <= Lemma 2.1(ii); hence (3.2).
- If p >= 5, ν_p(ũ_p) = 1 <= Lemma 3.1, so equality.
- Suppose now p >= 3 and 3 ∤ Δ (as printed; the remaining equality case is p = 3). ũ_p = ũ_3 = v_(τ(3))^2 - (-b)^τ(3).
- If 3 | a, then τ(3) = 2 and ũ_3 = (a^2+2b)^2-b^2 = (a^2+b)(a^2+3b).
- 3 ∤ a^2+b, 3 || a^2+3b => ν_3(ũ_3) = 1.
- If 3 ∤ a, then b ≡ 4b not≡ -a^2 ≡ -1 (mod 3), hence b ≡ 1 (mod 3) and τ(3) = 4.
- ũ_3 = (a^4+4a^2 b+2b^2)^2-b^4 = (a^2+b)(a^2+3b)(a^4+4a^2 b+b^2).
- 3 ∤ (a^2+b)(a^2+3b), 3 || a^4+4a^2 b+b^2 = (a^2+2b)^2-3b^2 => ν_3(ũ_3) = 1.
- Equality in (3.2) also in this case.

### Lemma 3.3.
[p. 6] Let (r_n)_(n>=0) be a linearly recurring sequence of order k >= 2, with integers r_0,...,r_(k-1), a_1,...,a_k, given by

(3.3) r_n = a_1 r_(n-1) + ... + a_k r_(n-k)

for each integer n >= k. Suppose there exists a prime p with p ∤ a_k and

(3.4) min{ν_p(a_j) : 1 <= j < k} > max{ν_p(r_m)-ν_p(r_n) : 0 <= m,n < k}.

Then ν_p(r_n) = ν_p(r_(n mod k)) for every nonnegative integer n.
- Induct on n: n = 0,...,k-1 obvious. For n >= k assume the result for all smaller nonnegative integers.
- For each j = 1,...,k-1, ν_p(a_j r_(n-j)) = ν_p(a_j)+ν_p(r_((n-j) mod k)) > ν_p(r_((n-k) mod k))-ν_p(r_((n-j) mod k))+ν_p(r_((n-j) mod k)) = ν_p(r_((n-k) mod k)) = ν_p(r_(n-k)) = ν_p(a_k r_(n-k)) <= (3.4), induction, p ∤ a_k.
- ν_p(r_n) = ν_p(a_k r_(n-k)) = ν_p(a_k r_((n-k) mod k)) = ν_p(r_(n mod k)) <= (3.3), unique lowest valuation, induction.

### Lemma 4.1.
[p. 6] If p is prime, p ∤ b and p | Δ, then for every positive integer n, ν_p(u_(pn)) = ν_p(u_n) + (1 if p | n; ν_p(u_p) if p ∤ n).
- u_(pn) = ũ_p u_n, f̃(X) = X^2 - v_n X + (-b)^n, Δ̃ = u_n^2 Δ => ν_p(u_(pn)) = ν_p(u_n)+ν_p(ũ_p) <= Lemma 2.3.
- If p >= 5, p | Δ̃ => ν_p(ũ_p) = ν_p(u_p) = 1 <= Lemma 3.1.
- If p = 2 or p = 3, define r_0 := p and r_n := ũ_p(n) for each positive integer n (ũ_p depends on n).
- p = 2: r_n = ũ_2 = v_n for all integers n >= 0 (as printed; see (2.a)); r_n = a r_(n-1)+b r_(n-2) for all integers n >= 2.
- 2 | a <= 2 | Δ = a^2+4b; 2 ∤ b by hypothesis.
- ν_2(r_n) = ν_2(r_(n mod 2)) = (ν_2(r_0) = 1 if 2 | n; ν_2(r_1) = ν_2(u_2) if 2 ∤ n) <= Lemma 3.3.
- p = 3: for every positive integer n, from (1.1):

(4.1) r_n = u_(3n)/u_n = (α^(3n)-β^(3n))/(α^n-β^n) = α^(2n)+β^(2n)+(αβ)^n.

- [p. 7] Since r_0 = 3, (4.1) also holds for n = 0 as printed. [note: only the expanded right-hand expression is defined at n = 0; the quotients have zero denominators.]
- Third-order recurrence characteristic polynomial: (X-α^2)(X-β^2)(X-αβ) = X^3 - u_3 X^2 - b u_3 X + b^3 <= (4.1).
- r_n = u_3 r_(n-1) + b u_3 r_(n-2) - b^3 r_(n-3) for every integer n >= 3; r_0 = 3, r_1 = u_3, r_2 = (a^2+3b)u_3.
- 3 ∤ a <= 3 | Δ = a^2+4b, 3 ∤ b; ν_3(r_1) = ν_3(r_2) = ν_3(u_3).
- Lemma 3.3 applies: ν_3(r_n) = ν_3(r_(n mod 3)) = (ν_2(r_0) if n ≡ 0 (mod 3); ν_2(r_1) if n ≡ 1 (mod 3); ν_2(r_2) if n ≡ 2 (mod 3)) = (1 if 3 | n; ν_3(u_3) if 3 ∤ n). [note: the three intermediate subscripts are printed as 2, inconsistent with the preceding and following 3-adic valuations.]
- Substitute ν_p(ũ_p) = ν_p(r_n) into the initial valuation identity.

### Lemma 4.2.
[p. 7] If p is prime, p ∤ b and p | Δ, then for every nonnegative integer v, ν_p(u_(p^v)) equals 0 if v = 0, and v+ν_p(u_p)-1 if v > 0.
- Induct on v. Cases v = 0,1 trivial.
- If v >= 2, then p | p^(v-1); ν_p(u_(p^v)) = ν_p(u_(p*p^(v-1))) = ν_p(u_(p^(v-1)))+1 = (v-1)+ν_p(u_p)-1+1 = v+ν_p(u_p)-1 <= Lemma 4.1, induction.

### Lemma 4.3.
[p. 7] If p is prime, p ∤ b and p | Δ, then for every positive integer n, ν_p(u_n) = ν_p(n)+ν_p(u_p)-1 if p | n, and 0 if p ∤ n.
- Write n = m p^v, integer v >= 0, positive integer m with p ∤ m.
- f̃(X) = X^2 - v_m X + (-b)^m; u_n = ũ_(p^v) u_m, u_(pm) = ũ_p u_m, p | Δ̃ = u_m^2 Δ <= Lemma 2.3.
- τ(p) = p ∤ m <= Lemma 2.1(v); p ∤ u_m <= Lemma 2.1(iv); ν_p(u_n) = ν_p(ũ_(p^v)).
- If v = 0, ν_p(u_n) = ν_p(ũ_1) = ν_p(1) = 0.
- If v >= 1, ν_p(u_n) = ν_p(ũ_(p^v)) = v+ν_p(ũ_p)-1 = v+ν_p(u_(pm))-ν_p(u_m)-1 = v+ν_p(u_p)-1 = ν_p(n)+ν_p(u_p)-1 <= Lemmas 4.2, 4.1.

### Lemma 4.4.
[p. 8] If p is prime, p ∤ b, p ∤ Δ and τ(p) | n, then for every positive integer n:

ν_p(n) = (ν_p(n)+ν_p(u_(pτ(p)))-1 if p | n; ν_p(u_(τ(p))) if p ∤ n).

[note: the left-hand side is printed as ν_p(n), not ν_p(u_n); the proof and Theorem 1.5 give the latter.]
- Write n = mτ(p), m a positive integer; f̃(X) = X^2 - v_(τ(p)) X + (-b)^τ(p).
- u_n = ũ_m u_(τ(p)), u_(pτ(p)) = ũ_p u_(τ(p)), p | Δ̃ = u_(τ(p))^2 Δ <= Lemma 2.3.
- p ∤ τ(p), ν_p(m) = ν_p(n) <= p ∤ Δ, Lemma 2.1(v).
- If p | n, then p | m; ν_p(u_n) = ν_p(ũ_m)+ν_p(u_(τ(p))) = ν_p(m)+ν_p(ũ_p)-1+ν_p(u_(τ(p))) = ν_p(m)+ν_p(u_(pτ(p)))-ν_p(u_(τ(p)))-1+ν_p(u_(τ(p))) = ν_p(n)+ν_p(u_(pτ(p)))-1 <= Lemma 4.3.
- If p ∤ n, then p ∤ m; ν_p(u_n) = ν_p(ũ_m)+ν_p(u_(τ(p))) = ν_p(u_(τ(p))) <= Lemma 4.3.

## Computations
[p. 8] None reported.

## Remarks
[p. 4] Theorem 1.5 and Corollaries 1.6, 1.7 generalize Theorem 1.1 and Corollary 1.3 by a little computation (not displayed). Young [7, Corollary 1 and Proposition 2] can also be used to prove Theorem 1.5; the paper instead uses integer congruences rather than p-adic analysis in the ring of integers of a quadratic extension of Q_p. No open questions are stated.

## Cites
[p. 2] [3] Lengyel 1995: Fibonacci valuation formulas, Theorem 1.1.

[p. 3] [6] Ward 1962: p-adic second-order recurrences, Theorem 1.4.

[p. 4] [5] Ribenboim 2000, pp. 5-6: classification of degenerate Lucas sequences.

[p. 4] [7] Young 1994, Corollary 1 and Proposition 2: alternative route to Theorem 1.5.
