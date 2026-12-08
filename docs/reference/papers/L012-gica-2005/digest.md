L012 | pp 1-5 of 5 | done

# ON A PROBLEM OF BROCARD

## Results
[p. 1]
Brocard's assertion [1]:
(1) n! + 1 = m^2
has only three natural solutions (n,m): (4,5), (5,11), (7,71). Open in the paper.

**Conjecture 1 (The abc conjecture of Szpiro).** There exists s > 0 such that for all relatively prime natural numbers a,b,c, if
(2) a + b = c,
then |abc| < N_0(abc)^s. Denote this conjecture by (S) [3].

Overholt [4]: (1) has finitely many solutions assuming (S).
Dąbrowski [2]: assuming (S), for every natural A,
(3) n! + A = m^2
has finitely many solutions.

[p. 2]
**Theorem 2.** Let 0 < ε < 1 and P be a polynomial of degree 2 with integer coefficients. Then
(7) (n)_k = P(m),
where m,n,k are natural numbers and n >= k > εn, has only finitely many solutions, provided (S) holds.
For k = n this is n! = P(m), generalizing (3).

**Lemma 3.** Let h be an integer that is not a perfect square, and ε a real number with 0 < ε < 1. There exists C_1 such that for all n > C_1 there is at least one prime p in (εn,n] with (h|p) = -1.

## Notation
[p. 1]
- N_0(n), n in Z*: product of distinct prime factors of n.
- 1. For natural n >= k >= 1, (n)_k = n(n-1)...(n-k+1).
- 2. For prime p > 2 and integer k with (k,p) = 1, (k|p) is the Legendre symbol; (a,b) denotes gcd.

[p. 2]
- 3. For x > 0 and integers a,b with a > 0 and (a,b) = 1, π(x,a,b) counts primes <= x of form b + an for integer n; φ is Euler's totient. By [5], as x -> inf:
(4) π(x,a,b) ~ (1/φ(a)) x/log x.
- 4. Finsler inequality, for x > 0:
(5) prod_(p prime <= x) p < 4^x.
- 5. For integer n >= 1:
(6) log n! > n log n - n.

## Proofs
[p. 2]
### Lemma 3 (§2)
- First find a progression b + an, n in N, a,b in N*, (a,b) = 1, containing infinitely many primes p with (h|p) = -1.
- Case h > 0: write h = p_1 p_2 ... p_r t^2, r >= 1, p_1 < p_2 < ... < p_r primes.
- Subcase p_1 = 2: choose b in N* satisfying, by CRT,
(8) b ≡ 5 (mod 8); b ≡ 1 (mod p_i), i = 2,3,...,r.
- a = 8p_2...p_r, (b,a) = 1 <= (8).
- Infinitely many primes in b + an, n in N <= Dirichlet's theorem.
- For prime p = b + am with p > a, p > t:
  (h|p) = (prod_(i=1..r) (p_i|p))(t^2|p) = (2|p) prod_(i=2..r) (p_i|p).

[p. 3]
- (2|p) = (-1)^((p^2-1)/8) = -1 <= (8), supplementary law.
- (p_i|p) = (p|p_i)(-1)^(((p-1)/2)((p_i-1)/2)) = (p|p_i) = (b|p_i) = (1|p_i) = 1, i = 2,...,r <= quadratic reciprocity, (8).
- (h|p) = -1 <= preceding product.
- Subcase p_1 > 2: choose d with (d|p_1) = -1; choose b in N* by CRT:
(9) b ≡ 1 (mod 4); b ≡ d (mod p_1); b ≡ 1 (mod p_i), i = 2,3,...,r.
- a = 4p_1 p_2...p_r, (b,a) = 1 <= (9).
- For prime p = b + am with p > a, p > t, (h|p) = -1 <= same reciprocity and product argument using (9).
- Case h < 0: primes of the preceding progressions are of form 4s + 1; apply the positive case to -h when -h is not a square. (-h|p) = (-1|p)(h|p) = (-1)^((p-1)/2)(h|p) = (h|p) = -1.
- Remaining case h = -t^2: take a = 4, b = 3 and prime p = b + an with p > t^2. Then (h|p) = (-1|p)(t^2|p) = -1.
- lim_(n->inf) (π(n,a,b) - π(nε,a,b)) log n/n = lim_(n->inf) π(n,a,b) log n/n - lim_(n->inf) [π(nε,a,b) log(nε)/(nε) * ε/log(nε) * log n] = 1/φ(a) - ε/φ(a) > 0 <= (4), 0 < ε < 1. Here nε = n*ε.
- lim_(n->inf) (π(n,a,b) - π(nε,a,b)) = inf <= preceding limit.
- Thus exists C_1 > 0 such that n > C_1 gives π(n,a,b) - π(nε,a,b) >= 1 and a prime p = b + am with nε < p <= n, (h|p) = -1 (the preceding prime-size thresholds are exceeded for sufficiently large n).

### Theorem 2 (§3)
[p. 3]
- P = αX^2 + βX + γ with α,β,γ integers, α != 0; infinitely many solutions require α > 0.
- Complete the square in (7):
(10) 4α*(n)_k = (2αm + β)^2 + 4αγ - β^2.
- Put Δ = β^2 - 4αγ. Three cases.

**(i) Δ = 0.**
- For any solution, by (10):
(11) 4αn(n-1)...(n-k+1) = (2αm + β)^2.

[p. 4]
- Exists C_2 such that for n > C_2 a prime p lies in (n(1-ε/2),n] <= Lemma 3.
- C_3 = max(2/ε, 4α/(1-ε/2), C_2). Suppose n > C_3.
- n >= p > n(1-ε/2) > 4α <= Lemma 3 and n > C_3.
- p > n - k/2 <= k > εn; hence 2p > 2n - k >= n.
- n-k+1 <= n-εn+1 < n(1-ε/2) < p <= n, k > εn and n > 2/ε.
- p | 4α*(n)_k but p^2 does not divide it <= p in the product interval, 2p > n, p > 4α; contradiction to (11).
- Every solution has n <= C_3, hence finitely many solutions.

**(ii) Δ = δ^2 for some integer δ > 0.**
- Factor (7):
(12) (n)_k = (α_1 m + β_1)(α_2 m + β_2),
  where α_1,α_2,β_1,β_2 are integers, α_1β_2 != α_2β_1 and α_1α_2 != 0.
- α_2β_1 - α_1β_2 + α_1(α_2 m + β_2) = α_2(α_1 m + β_1).
- Put a' = α_2β_1 - α_1β_2, b' = α_1(α_2 m + β_2), c' = α_2(α_1 m + β_1), d = (a',b').
- d <= |α_1β_2 - α_2β_1| and d | c' <= preceding identity.
- Put a = a'/d, b = b'/d, c = c'/d. Then:
(13) a + b = c with (a,b) = 1.
- N_0(abc) = N_0(α_1α_2(α_1β_2 - α_2β_1)(n)_k/d^3) <= (12), (13). [note: the difference of cross-products has the opposite sign to a'; N_0 ignores sign.]
- C_4 = |α_1α_2(α_1β_2 - α_2β_1)|; (n)_k | n! gives N_0(abc) <= N_0(C_4 n!).
- N_0(n!) = prod_(p <= n) p; by (5):
(14) N_0(abc) <= C_4*4^n.
- |abc| = |C_4*(n)_k/d^3| >= (n)_k/C_4^2 = n!/((n-k)! C_4^2) <= d <= C_4.
- For n > k, log(n-k)! <= (n-k)log(n-k) < (1-ε)n log n; for n = k, log(n-k)! < (1-ε)n log n as well. [note: the strict inequality as printed for n = k fails at n = k = 1.]
- log n! - log(n-k)! > n log n - n - (1-ε)n log n = n(ε log n - 1) <= (6) and preceding bound.
- Hence:
(15) log(abc) > n(ε log n - 1) - 2 log C_4.
  [note: (15) prints log(abc), not log|abc|. The construction in (13) does not impose positivity on a,b,c as required by Conjecture 1; the paper does not spell out sign normalization before applying (S).]
- n(ε log n - 1) - 2 log C_4 < s(log C_4 + n log 4) <= (S), (13), (14), (15).
- log n < (1 + s log 4)/ε + (2+s)log C_4/(εn) <= (1 + s log 4 + (2+s)log C_4)/ε <= rearrangement and n >= 1.
- Thus only finitely many n.

**(iii) Δ != δ^2 for all integers δ.**
- C_4 = max(C_3, |Δ|/(1-ε/2)); suppose n > C_4. [note: C_4 is reused for a different constant from case (ii); the application of Lemma 3 here requires its threshold for h = Δ and interval parameter 1-ε/2, but the earlier C_2 was not specified with h = Δ.]
- Exists prime p in (n(1-ε/2),n] with (Δ|p) = -1 <= Lemma 3.
- p | (n)_k <= same interval argument as (i); p > |Δ| <= n > C_4.
- (2αm + β)^2 ≡ Δ (mod p) <= (10).
- (p,Δ) = 1, hence (Δ|p) = 1, contradiction.
- Necessarily n <= C_4.
- In all three cases n ranges over a finite set; consequently finitely many triples (m,n,k) <= n >= k > εn and (7), P of degree 2.

## Computations
[p. 4]
None reported.

## Remarks
[p. 4]
**Remark 4.** The conjecture (S) is used only in case (ii).

## Cites
[p. 5]
- [1] Brocard 1876: assertion for (1) (Question 1532).
- [2] Dąbrowski 1996: finiteness of solutions of (3) assuming (S).
- [3] Lang 1990: Szpiro's formulation of abc, Conjecture 1.
- [4] Overholt 1993: finiteness of solutions of (1) assuming (S).
- [5] de la Vallée Poussin 1896: prime number theorem for arithmetic progressions (4), used in Lemma 3.
