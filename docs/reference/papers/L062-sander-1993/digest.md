L062 | pp 1-5 of 5 | done
# Prime power divisors of binomial coefficients: Reprise

## Results
[p. 2] Proposition. For each positive integer j and all sufficiently large n, there is a prime p with p^j || binom(2n,n), i.e. p^j is the highest power of p dividing binom(2n,n).

[p. 3] Lemma (= Proposition 2 in [2]). For 0 < σ_i <= 1 (1 <= i <= j), exp(c_1 j (log(2j))^3) <= P <= x^(1/j), and 0 < ε <= 1/12,
|card{p <= P : {x/p^i} < σ_i (1 <= i <= j)} - σ_1...σ_j π(P)| <= c_2^j (P^(1-c_3 ε v_6(j)(log P/log x)^2) + P^((j+2)/2+ε) x^(-1/2)) (log x)^(4j),
where c_2,c_3 are positive absolute constants and v_i(j) = 1/(j^i (log(2j))^2).

[p. 3] Theorem. For sufficiently large n there are s = s(n) primes p_1,...,p_s with s(n) >> (log n/(loglog n)^3)^(1/10) such that p_j^j || binom(2n,n) (1 <= j <= s(n)).

## Notation
[p. 2-3] p: prime; p^j || a: exact prime power divisor (p^j | a, p^(j+1) does not divide a); {x}: fractional part of real x; card: cardinality; π(P): number of primes <= P; n_i: digits of n in base p; e(x) = exp(2πix) for real x; v_i(j) as in Lemma. K_j(n) is defined in (1.a). log is natural; >> and << are Vinogradov bounds.

## Proofs

### Proposition
[p. 2] Prior result [1]: for each fixed positive integer j, every sufficiently large n has some prime p with p^j | binom(2n,n).
(1.a) K_j(n) = card{n^(1/(j+1)) < p < (3n/2)^(1/(j+1)) : {n/p^i} > 2/3 (2 <= i < j), {n/p} < 1/3}.
- K_j(n) > 0 for sufficiently large n <= [1], Theorem 3; method of [1], §5.
(1.b) n = n_j p^j + ... + n_1 p + n_0 for some prime p with p/2 < n_i < p (1 <= i <= j) and 0 <= n_0 < p/3 <= (1.a), K_j(n)>0, as asserted in the paper.
[note: the source prints 2 <= i < j in (1.a). For j >= 2 this excludes the fractional-part condition for i=j, which would control n_(j-1); the claimed digit bounds in (1.b) do not follow as written. The range is retained, not repaired.]
[p. 3]
- Exactly j carries when adding n+n in base p: none at digit n_0, a carry at each n_i (1 <= i <= j) <= (1.b).
(1) p^j || binom(2n,n) <= Kummer's lemma ([1], Lemma 9).

### Lemma (= Proposition 2 in [2])
[p. 3] The bound in Results is cited from [2], Proposition 2, as a corollary of an upper bound for exponential sums
sum_(p<=P) e(x(h_1/p^(j_1) + ... + h_r/p^(j_r))).
- e(x) = exp(2πix) for real x.
- [omitted: underlying exponential-sum estimate and proof of Lemma not reproduced in the source; referred to [2], p. 3.]

### Theorem
[p. 3] Follow [2], Proposition 3.
- Let j > C_0 and n >= N_0 = C^(j^10(log j)^3), with C_0,C positive absolute constants.
- Apply Lemma with x=n>=N_0, ε=1/12 and P=n^(1/(j+1)) resp. P=(3n/2)^(1/(j+1)).
(1.c) |K_j(n) - (1/3)^j (π((3n/2)^(1/(j+1))) - π(n^(1/(j+1))) )| <= c_4^j n^(1/(j+1)-c_5 v_9(j)) (log n)^(4j), with c_4,c_5 positive absolute constants.
[note: the factor (1/3)^j in the printed estimate corresponds to j conditions of width 1/3, whereas (1.a) as printed has only j-1 conditions for j>=2. Also (1.a) uses an open upper endpoint and the displayed π difference includes it if prime. Both expressions are retained.]

[p. 4]
(1.d) π((3n/2)^(1/(j+1))) - π(n^(1/(j+1))) > c_6 n^(1/(j+1))/log n, with c_6 positive absolute constant (stated without proof).
(1.e) K_j(n) >= c_7^j n^(1/(j+1))/log n - c_4^j n^(1/(j+1)-c_5 v_9(j)) (log n)^(4j), with c_7 positive absolute constant <= (1.c), (1.d).
- K_j(n)>0 <= (1.e), j>C_0, n>=N_0, argument of [2], Proposition 3 (as cited).
(2) p_j^j || binom(2n,n) for some prime p_j <= same argument as (1).
- WLOG n > C^((C_0+1)^10(log(C_0+1))^3).
- (2) holds for each j>C_0 with C^(j^10(log j)^3) <= n <= preceding argument.
- Equivalently, (2) holds for all j with C_0 < j << (log n/(log j)^3)^(1/10), with the implicit upper-bound constant chosen sufficiently small.
- Sufficient: C_0 < j << (log n/(loglog n)^3)^(1/10).
- For j <= C_0, (2) holds for n sufficiently large (fixed-j Proposition).
- This proves Theorem.

## Computations
[p. 2-4] No numerical computations reported.

## Remarks
[p. 4] Remark. The Proposition and Theorem extend by the same methods to binom(m,k) for m sufficiently large and |m-k| "small" in comparison with m (see [1]); no quantitative range or proof given here.
[p. 1] Digitization cover and terms of use; no mathematics. [p. 5] References and affiliation; no additional mathematics.

## Cites
[p. 5] [1] Sander 1992, Prime power divisors of binomial coefficients: prior fixed-j divisibility result; §5 method; Theorem 3 (positivity of K_j(n) as cited); Lemma 9 (Kummer's lemma); extension to general binomial coefficients.
[2] Sander, On the order of prime powers dividing binom(2n,n), listed as to appear (no year given): Proposition 2 (Lemma); Proposition 3 (proof method and positivity estimate).
