L051 | pp 1-6 of 6 | done

# The exponents in the prime decomposition of factorials

## Results
[p. 1]

**Theorem 1.1.** Let p,q be distinct primes and d,α,β integers with d >= 3. If ((q-1)α)/((p-1)β) is not a perfect d-th power, the system ν_p(n!) = αx^d, ν_q(n!) = βy^d has only finitely many solutions.

[p. 2] **Theorem 1.2.** Let p,q be distinct primes and π_1,π_2 finite sets of primes; write (p-1)/(q-1) = a/b with a,b coprime. Assume at least one of:
1. a has a prime divisor outside π_2, or b has a prime divisor outside π_1;
2. π_1 ∩ π_2 ⊆ {p}, or π_1 ∩ π_2 ⊆ {q}.

Then an effectively computable integer n_0 exists such that every integer n whose ν_p(n!) has all prime divisors in π_1 and whose ν_q(n!) has all prime divisors in π_2 satisfies n < n_0.

[p. 2] **Proposition 1.3.** If n is an integer with ν_2(n!) a power of 2 and ν_3(n!) having only prime divisors 2 and 3, then n ∈ {1,2,3,6,7,10,11,18,19}.

[note: The list includes n = 1, for which ν_2(1!) = 0, not a power of 2; the proposition states only a necessary condition.]

## Notation
[p. 1]

- ν_p(n): largest k with p^k | n, i.e. the exponent of the prime p in n.
- [p. 2] s_p(n): sum of the base-p digits of n.
- π_1,π_2: finite prime sets; π = π_1 ∪ π_2.
- a/b = (p-1)/(q-1) in lowest terms (Theorem 1.2).
- e_i,f_i: exponents in the respective factorizations of ν_p(n!),ν_q(n!) in Lemma 2.6; in Lemma 2.5 they instead index powers in additive digit expansions.
- Λ: linear form in logarithms, specified locally; log is natural.

## Proofs
[p. 1]

### Consequence of Theorem 1.1 (Shevelev [5])
[p. 1]

- Shevelev: for primes p < q with p = 2 or (q-1)/(p-1) not a power of 2, only finitely many n have both ν_p(n!) and ν_q(n!) powers of 2.
- Assume (q-1)/(p-1) is not a power of 2.
- Some d exists such that ((p-1)α)/((q-1)β) is not a d-th power whenever α,β are powers of 2.
- Apply Theorem 1.1 to all (α,β) = (2^a,2^b), 1 <= a,b <= d: every power of 2 is 2^a x^d for some 1 <= a <= d.
- Finitely many solutions for each of finitely many pairs => Shevelev's result.
- Theorem 1.1 is ineffective (Roth).

[note: The displayed ratio in this deduction uses p-1 and q-1 in the opposite order to Theorem 1.1. The proof explicitly assumes the non-power-of-2 ratio case; it gives no separate argument for p = 2.]

### Lemma 2.1.
[p. 2]

ν_p(n!) = (n-s_p(n))/(p-1).

- Known by elementary counting; no detailed proof supplied.

### Lemma 2.2.
[p. 2]

s_p(n) <= (p-1)+(p-1)log n/log p.

- Known by elementary counting; no detailed proof supplied.

### Theorem 2.3. (Thue–Siegel–Roth)
[p. 2]

For irrational algebraic α and every ε > 0, there are only finitely many rational numbers p/q with |α-p/q| < 1/q^(2+ε).

- Invoked as a known theorem.

### Proof of Theorem 1.1.
[p. 2]

- Suppose ν_p(n!) = αx^d, ν_q(n!) = βy^d.
- (1.1.a) ((q-1)αx^d)/((p-1)βy^d) = (n-s_p(n))/(n-s_q(n)) = 1+O(log n/n) <= Lemmas 2.1, 2.2.
- (1.1.b) |x/y - (((q-1)α)/((p-1)β))^(1/d)| ≪ log n/n ≪ log y/y^d ≪ 1/y^2.5.
- [p. 3] Theorem 2.3 => either finitely many y (hence n), or (((q-1)α)/((p-1)β))^(1/d) rational; latter excluded by hypothesis.

[note: (1.1.a) is printed with the factors q-1 and p-1 reversed relative to Lemma 2.1, and the approximation in (1.1.b) uses the displayed root rather than its reciprocal. The proof is transcribed, not repaired. The statement also does not specify nonzero/positive α,β or the domains of x,y.]

### Theorem 2.4.
[p. 3]

Let α_1,...,α_k be algebraic numbers generating a number field of degree <= d, α_i of height A_i, and n_1,...,n_k integers in [-B,B]. Assume Λ = n_1 log α_1 + ... + n_k log α_k != 0. Then

(2.4.a) |Λ| >= exp(-(16nd^2)^(2(n+2)) log A_1 log A_2 ... log A_k log B).

- Baker's estimate; [1] for the constants.

[note: The bound prints n in (16nd^2) and 2(n+2), although k is the number of logarithms and n is not defined in the theorem.]

### Lemma 2.5.
[p. 3]

Let p,q be distinct primes and m an integer. A constant c = c(p,q) exists such that at most finitely many n have both s_p(n),s_q(n) <= c loglog n/logloglog n.

- Assume s_p(n),s_q(n) <= m; write n = sum_(i=1..k) p^e_i = sum_(j=1..ℓ) q^f_j, with e_1 >= e_2 >= ... >= e_k, f_1 >= f_2 >= ... >= f_ℓ.
- Suppose an integer x > n^(2/3) and δ > 0 give an interval [x^(1-δ),x] containing none of the powers p^e_i,q^f_j.
- Let i_0 be the largest index with p^e_(i_0) > x, j_0 the largest with q^f_(j_0) > x.
- Set a = p^(e_1-e_(i_0)) + ... + p^(e_(i_0-1)-e_(i_0)) + 1, b = q^(f_1-f_(i_0)) + ... + q^(f_(i_0-1)-f_(i_0)) + 1.
- (2.1) |a p^e_(i_0) - b q^f_(j_0)| <= m(p^e_(i_0+1)+q^f_(j_0+1)) <= 2m x^(1-δ).
- If a p^e_(i_0) - b q^f_(j_0) = 0, then q^f_(j_0) | a (distinct primes).
- But a <= p^e_1/x <= x^(1/2), and q^f_(j_0) >= x => contradiction.
- Thus Λ = e_(i_0) log p - f_(j_0) log q + log(a/b) != 0.
- (2.5.a) |Λ| > exp(-(48)^10 log p log q log(log n/log 2) max(log a,log b)) > exp(-C(p,q) log(n/x) loglog n) <= Theorem 2.4.
- WLOG a p^e_(i_0) - b q^f_(j_0) > 0.
- (2.5.b) Λ <= (a p^e_(i_0)-b q^f_(j_0))/(b q^f_(j_0)) <= 2m x^(1-δ)/(n-2m x^(1-δ)) <= 2m exp(-log(n/x)-δ log x) <= (2.1).
- Contradiction provided δ log x > C log(n/x) loglog n.
- (2.5.c) x_1 = n/p, log(x_i/x_(i+1)) = C log(n/x_i) loglog n.
- As long as x_i > n^(2/3), interval [x_(i-1),x_i] contains at least one power p^e_i or q^f_j => after at most 2m steps the sequence drops below n^(2/3).
- [p. 4] Put y_i = n/x_i; (2.5.c) gives y_(i+1) = y_i^(1+C loglog n).
- y_i = p^((1+C loglog n)^i), hence y_i < n^(1/3) for i < c loglog n/logloglog n => claim.

[note: The printed b uses i_0, not j_0; existence of both truncation indices and treatment of empty tails are not specified. The bound a <= p^e_1/x ignores the other summands. The last inequality of (2.5.b) and the contradiction condition are stated without further justification of the denominator and the factor 2m. The interval endpoints in the recurrence argument are printed in descending order; the displayed closed form for y_i has exponent i although y_1 = p. The passage from the step count 2m to the final c is left implicit.]

### Lemma 2.6.
[p. 4]

For distinct primes p,q and finite sets of primes π_1,π_2, an effectively computable n_0 exists such that if n > n_0 and all prime divisors of ν_p(n!) lie in π_1 and all those of ν_q(n!) lie in π_2, then

(2.2) ((p-1)/(q-1))·(ν_p(n!)/ν_q(n!)) = 1 and s_p(n) = s_q(n).

- With the support assumptions, for some nonnegative integers e_i,f_i:

(2.3) ((p-1)/(q-1)) prod_(p_i∈π_1) p_i^e_i prod_(p_i∈π_2) p_i^(-f_i) = (n-s_p(n))/(n-s_q(n)) = 1+O(log n/n).

- If LHS of (2.3) != 1, let Λ = log(LHS) != 0.
- p_i^e_i,p_i^f_i <= n => all coefficients <= log n/log 2.
- Set π = π_1 ∪ π_2 and assume p < q.
- (2.6.a) |Λ| >= exp(-(16|π|+16)^(2|π|+4) (prod_(p_i∈π) log p_i) log(log n/log 2) log(q-1)) >= (log n)^(-C(p,q,π)) <= Theorem 2.4.
- Λ ≪ log n/n <= (2.3); comparing bounds gives effective upper bound for n in the nonzero case.
- If LHS of (2.3) = 1, both fractions equal 1 => (2.2).

### Proof of Theorem 1.2.
[p. 4]

- Reduce to (2.2) <= Lemma 2.6.
- (1.2.a) (a/b)·(ν_p(n!)/ν_q(n!)) = ((p-1)/(q-1))·(ν_p(n!)/ν_q(n!)) = 1.
- Case (1): coprimality of a,b and (1.2.a) => every prime divisor of a divides ν_q(n!), so belongs to π_2; similarly every prime divisor of b belongs to π_1 => contradiction.
- Case (2): WLOG π_1 ∩ π_2 = {p}, adding p to both sets if necessary.
- Write ν_p(n!) = xp^u, ν_q(n!) = yp^v with p ∤ xy.
- axp^u = byp^v <= (1.2.a). Since x,y coprime and p ∤ xy, x | b, y | a => finitely many x,y; fix x_0,y_0.
- [p. 5] ν_p(n!) = x_0 p^u => n = (p-1)x_0 p^u+s_p(n) <= Lemma 2.1.
- s_p(n) <= s_p((p-1)x_0)+s_p(s_p(n)) <= subadditivity of digit sums.
- Lemma 2.2 => s_p(n) bounded by a constant.
- s_q(n) = s_p(n) <= (2.2) => s_q(n) bounded too.
- Lemma 2.5 => n bounded, completing case (2).

### Theorem 3.1.
[p. 5]

Let α_1,α_2 be multiplicatively independent positive integers, b_1,b_2 ∈ Z with b_1,b_2 != 0. Put Λ = b_1 log α_1 + b_2 log α_2. Then

(3.1.a) log |Λ| >= -24.34 max(log b' + 0.14,21)^2 log α_1 log α_2,

where b' = b_1/log α_2 + b_2/log α_1.

- Special case of Laurent–Mignotte–Nesterenko [4].

[note: As printed b' uses signed b_1,b_2 without absolute values; log b' need not be defined under the stated hypotheses.]

### Proof of Proposition 1.3.
[p. 5]

- Direct inspection for n <= 1000 gives the claim.
- For n > 1000, make the error in (2.3) explicit:

(3.a) (n-s_2(n))/(n-s_3(n)) >= (n-log n/log 2-1)/n = 1-log(2n)/(n log 2).

(3.b) (n-s_2(n))/(n-s_3(n)) <= n/(n-2 log n/log 3-2) <= 1+1.9 log n/n.

- All prime factors of p-1,q-1 lie in π_1 ∪ π_2 in this case => Λ = a log 2+b log 3.
- With notation of Lemma 2.6, Λ = (e_1-f_1-1) log 2+f_2 log 3; 2^e_1 <= n, 2^(f_1+1)3^f_2 <= n => b' <= 2 log n/(log 2 log 3) <= 2.63 log n.
- Either Λ = 0 (i.e. (2.2)), or by Theorem 3.1:

(3.c) exp(-18.54 max(loglog n+1.11,21)^2) <= 1.9 log n/n.

- (3.c) => n < e^8187, hence f_2 <= 7452.
- Exhaustive search possible, but with |π_1 ∪ π_2| = 2 use continued fractions: small Λ makes (e_1-f_1-1)/f_2 a very good approximation to log 3/log 2.
- (3.d) |log 3/log 2-p/q| > 0.04/q^2 for all q <= 20000 <= best approximations via continued fractions.
- Λ <= 1.9 log n/n implies:

(3.e) 1/(25 f_2^2) < |(e_1-f_1-1)/f_2-log 3/log 2| <= 1.9 log n/(n f_2 log 2) <= 3.02/n <= 1.51·2^(-f_1)3^(-f_2).

- Drop factor 2^(-f_1) on RHS of (3.e) => f_2 <= 7.
- For that range replace 0.04 in (3.d) by 0.32 => n <= 471.
- [p. 6] Thus any n satisfying the proposition is already in its list or satisfies (2.2).
- ν_2(n!) a power of 2 and n > 3 => n = 2^k+2 or 2^k+3, respectively s_2(n) = 2,3.
- By (2.2), solve 2^k+2 = 3^x+3^y or 2^k+3 = 3^x+3^y+3^z.
- Second case: LHS not divisible by 3 => z = 0 => case 1.
- Assume x >= y. Then 3^y divides RHS => 3^(y-1) | k-1.
- (3.f) |k/x-log 3/log 2| <= (k-2)/(x·2^k).
- The earlier continued-fraction argument is said to exclude solutions of (3.f) with x > 5.
- Conclusion as printed: (2.2) gives no further solutions <= 1000, completing the proof.

[note: The displayed +f_2 log 3 in Λ disagrees with the negative exponent in (2.3) and the minus sign in the approximation in (3.e). The cases of zero logarithm coefficients (in particular f_2 = 0) are not explicitly treated. The estimate 3.02/n in (3.e) is not justified by the preceding bounds; the text does not show how (3.f) or exclusion of all x > 5 follows. The final <= 1000 repeats the already checked range rather than explicitly ruling out n > 1000. These statements and constants are retained as printed.]

## Computations
[p. 5]

- Direct inspection: n <= 1000; resulting list in Proposition 1.3. Algorithm, timings and detailed output not supplied.
- Nonzero Λ: explicit digit-sum bounds (3.a),(3.b) and two-log estimate (3.c) yield n < e^8187 and f_2 <= 7452.
- Continued fractions of log 3/log 2: reported lower bound 0.04/q^2 for all denominators q <= 20000; (3.e) gives f_2 <= 7, improved constant 0.32 gives n <= 471. No convergent list, implementation or timings supplied.
- [p. 6] For Λ = 0, reduction to (3.f) and the claimed cutoff x <= 5; no separate computation details supplied.

## Remarks
[p. 2]

- The effective bound n_0 in Theorem 1.2 is too large for naive enumeration. If π_1 ∪ π_2 consists of two primes p_1,p_2, discard n not close to a power of p_1 and p_2, then search via continued fractions.
- The author suspects conditions (1),(2) of Theorem 1.2 can be weakened or deleted: Lemma 2.6 still forces s_p(n) = s_q(n) for sufficiently large n, presumably rare, while n must be close to an integer supported on a fixed finite prime set.
- [p. 6] More than two logarithms gives much weaker numerical bounds. Adding 5 to π_1 in Proposition 1.3 would raise the initial upper bound to e^(6.54·10^19), with e_1 <= 9.44·10^19 and e_2 <= 4.07·10^19. The analogous continued-fraction search would require more complicated LLL-based algorithms for more than two logarithms.

## Cites
[p. 6]

- [1] Baker and Wüstholz 1993: constants in the linear-form estimate (Theorem 2.4).
- [4] Laurent, Mignotte and Nesterenko 1995: two-logarithm bound (Theorem 3.1).
- [5] Shevelev 2007: earlier simultaneous-power-of-2 finiteness result generalized by Theorem 1.1.
