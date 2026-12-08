L020 | pp 1-6 of 6 | done

# Asymptotic order of the square-free part of n!

## Results
[p. 3] **Theorem 1.** For each n in N let n! = a_n b_n^2, where a_1 = b_1 = 1 and a_n is square-free for all n >= 1. Then

- log a_n = n log 2 + O(sqrt(n)).
- log b_n = (1/2)n log n - ((1 + log 2)/2)n + O(sqrt(n)).

[p. 4] The square-free part t_n of binom(2n,n) satisfies log t_n = 2n log 2 + O(sqrt(n)).

[p. 4] **Lemma 1.** Let k >= 1 and p be a prime integer. If n >= k(k+1), then p^k || n! <=> n/(k+1) < p <= n/k.

[p. 5] For fixed k >= 1, the logarithm of the product of primes occurring to the kth power in n! is n/(k(k+1)) + O_k(n/log n). The asymptotic proportion of the square-free part of n! contributed by primes with exponents 1, 3, ..., 2k-1 is

(1 - 1/2 + 1/3 - 1/4 + ... + 1/(2k-1) - 1/(2k))/log 2.

[note: The proportion is of logarithms, not a ratio of products or counts of primes.]

## Notation
[p. 1] p, q are primes; p^α || n means p^α divides n exactly. a_n, b_n are as in Theorem 1; a_n is the product of the primes occurring to odd exponents in n!, including those of exponent 1. All primes <= n occur in n!; for p < q their respective exponents α, β satisfy α >= β. Some exponents may be absent, but exponent 1 always occurs. [note: The last assertion needs a nonempty factorial prime factorization; n = 1 has none.]

[p. 2] For each whole number n, integer lower and upper square roots:
- (2.a) r_-(n) = prod_(p^α || n) p^floor(α/2).
- (2.b) r_+(n) = prod_(p^α || n) p^ceil(α/2).

If n = ab^2 and cn = d^2 with a and c square-free, then
- (2.c) b = r_-(n), d = r_+(n), a = c = r_+(n)/r_-(n).

The functions r_± are multiplicative, extend to integer kth roots, and relate to the integer conductor or square-free core.

[p. 2] For every n >= 1,
- (3.a) θ_n = r_+(n+1)/r_-(n+1), the square-free part of n+1.

[p. 3] binom(2n,n) = t_n s_n^2, with t_n square-free.

[p. 4] α_p is the exponent of p in n!.

[p. 5] For x > 0, θ(x) = sum_(2<=p<=x) log p (Chebyshev's function, [1]); distinct from θ_n.

## Proofs
[p. 2] **Recurrence (1) (Section 3).**
- a_(n+1)b_(n+1)^2 = (n+1)n! = (n+1)a_n b_n^2; n+1 = θ_n c^2 for some integer c <= definition.
- θ_n a_n b_n^2 = a_(n+1)b_(n+1)^2 <= substitution as printed. [note: The displayed equality drops the factor c^2 from n+1 = θ_n c^2.]
- If p | (θ_n,a_n), p occurs to odd powers in both n! and n+1, hence to an even power in (n+1)!; p does not divide a_(n+1) <= parity of exponents.
- If p occurs in exactly one of θ_n and a_n, it occurs in a_(n+1) <= parity of exponents.
- Thus the recurrence is

(1) a_(n+1) = a_n θ_n/(a_n,θ_n)^2.

[p. 3] **Theorem 1 (Section 4).**
- b_(2n)^2 a_(2n) = (2n)! = (n!)^2 s_n^2 t_n <= central binomial coefficient decomposition.
- t_n = a_(2n) for all n in N <= uniqueness of square-free part.
- (4.a) There exists a real c > 0 such that for every ε > 0 and all sufficiently large n, (c-ε)sqrt(n) < 2 log s_n < (c+ε)sqrt(n) <= main result of [7].
- log s_n = O(sqrt(n)) <= (4.a).

[p. 4]
- (4.b) n! ≈ sqrt(2πn)(n/e)^n <= Stirling [8].
- (4.c) log n! = n log n - n + O(log n) <= (4.b).
- log a_(2n) = log binom(2n,n) - 2 log s_n = 2n log(2n) - 2n - 2n log n + 2n + O(sqrt(n)) = 2n log 2 + O(sqrt(n)) <= t_n = a_(2n), (4.a), (4.c).
- log a_(2n+1) = log a_(2n) + log θ_(2n) - 2 log(a_(2n),θ_(2n)) = log a_(2n) + O(log n) <= (1), θ = O(n) as written in the paper.
- log a_(2n+1) = (2n+1) log 2 + O(sqrt(n)) <= preceding two steps.
- log a_n = n log 2 + O(sqrt(n)) <= even and odd cases.
- 2 log b_n = n log n - n - n log 2 + O(sqrt(n)) = n log n - (1+log 2)n + O(sqrt(n)) <= (4.c), n! = a_n b_n^2.
- log b_n = (1/2)n log n - ((1+log 2)/2)n + O(sqrt(n)) <= division by 2.
- log t_n = 2n log 2 + O(sqrt(n)) <= t_n = a_(2n).

[p. 4] **Lemma 1 (Section 5).**
- Assume n/(k+1) < p <= n/k. Then k <= n/p < k+1, hence k = floor(n/p).
- k <= n/(k+1) < p <= hypothesis n >= k(k+1) and lower endpoint.
- floor(n/p^2) < (k+1)/p <= 1 <= preceding bounds.
- floor(n/p^2) = 0 <= preceding step.
- (5.a) α_p = sum_(j=1..inf) floor(n/p^j) = floor(n/p) = k <= Legendre's formula and floor(n/p^2) = 0.

[p. 5]
- Conversely assume p^k || n!. Then k = floor(n/p) + ... <= Legendre's formula.
- floor(n/p) <= k => n/(k+1) < p => k < p <= hypothesis n >= k(k+1).
- k < n/(k+1) and n/p^2 <= k/p < 1 (as printed). [note: The strict inequality k < n/(k+1) need not hold at the allowed endpoint n = k(k+1); the inequality n/p^2 <= k/p is not justified by floor(n/p) <= k and can fail.]
- floor(n/p^2) = 0, k = floor(n/p) => p <= n/k <= preceding step and Legendre's formula.
- Both directions give the stated equivalence.

[p. 5] **Prime-exponent contributions (Section 5, unnumbered).**
- (5.b) For x >= 563, x(1 - 1/(2 log x)) < θ(x) < x(1 + 1/(2 log x)) <= [6].
- (5.c) If n >= n_k, |θ(n/k) - θ(n/(k+1)) - n/(k(k+1))| <= n/(k log(n/k)) <= (5.b). [note: n_k is not specified numerically.]
- (5.d) log prod_(n/(k+1)<p<=n/k) p = sum_(n/(k+1)<p<=n/k) log p = θ(n/k) - θ(n/(k+1)) = n/(k(k+1)) + O_k(n/log n) <= Lemma 1, definition of θ, (5.c); k fixed.
- The paper then says that the asymptotic order of the product is n/(k(k+1)) as n -> inf. [note: (5.d) concerns the logarithm of the product, not the product itself.]
- The asymptotic proportion due to primes with exponents 1, 3, ..., 2k-1 is (1 - 1/2 + 1/3 - 1/4 + ... + 1/(2k-1) - 1/(2k))/log 2 <= sum of (5.d) over those exponents, Theorem 1.
- Exponent 1 contributes (1/2)/log 2, about 72%; exponents 1 or 3 contribute (7/12)/log 2, about 84% <= preceding formula.

## Computations
[p. 1] Sample prime factorizations:
- 10! = 2^8 * 3^4 * 5^2 * 7.
- 20! = 2^18 * 3^8 * 5^4 * 7^2 * 11 * 13 * 17 * 19 (exponent 3 absent, 2 and 4 present).
- 30! = 2^26 * 3^14 * 5^7 * 7^4 * 11^2 * 13^2 * 17 * 19 * 23 * 29.
- 40! = 2^38 * 3^18 * 5^9 * 7^5 * 11^3 * 13^3 * 17^2 * 19^2 * 23 * 29 * 31 * 37.

[p. 2] Direct computation is avoided: at n = 400, n! has over 800 digits. Recursively evaluate a_n starting at a_1 = 1 via (3.a) and (1), without factoring n!.

[p. 3] Plot log a_n against n (Figure 1, displayed through n = 400): approximately linear dependence with fluctuations. Runtime and numerical data not supplied. [omitted: individual plotted trace, Figure 1, p. 3]

## Remarks
[p. 1-2] The questions posed are the size of the square-free part of n! and the contribution from exponent-1 primes; Theorem 1 and Section 5 answer them. The introduction describes the order of a_n as 2^n. [note: The precise estimate proved is for log a_n, as in Theorem 1.]

[p. 4] The result for t_n relates to Erdős's solved conjecture [5] that binom(2n,n) is not square-free for n > 4, and to parity of exponents in n! [2]. No further open problem or proposed improvement is stated.

## Cites
[p. 6]
- [1] Apostol 1976: definition of Chebyshev's θ.
- [5] Granville and Ramaré 1996: solved Erdős conjecture on non-square-free central binomial coefficients for n > 4 (context).
- [6] Rosser and Schoenfeld 1962: explicit Chebyshev bound (5.b).
- [7] Sárközy 1985: asymptotic estimate (4.a) for the square part of the central binomial coefficient.
- [8] MathWorld, Stirling's Series (http://mathworld.wolfram.com/StirlingsSeries.html): Stirling approximation (4.b); no author or year given.
