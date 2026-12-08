L006 | pp 1-7 of 7 | done

# A note on a problem of Brocard-Ramanujan

## Results

[p. 1] Solve, for positive integers m,n:

(1) n! + 1 = m^2.

Brocard claimed these were the only solutions: (n,m) = (4,5), (5,11), (7,71).

[p. 4-5] **Theorem 1.5.** For an integer r >= 2, put m = (r-1)!((r-1)! + (-1)^r) = 2^e b, b positive odd. Define E(r) and q in the four cases of Applications 1.4:

- e even, b ≡ 1 (mod 4): E(r) = N(b), q = b.
- e even, b ≡ -1 (mod 4): E(r) = {±(b(a-1)+a) : a ∈ N(b)}, q = 4b.
- e odd, b ≡ 1 (mod 4): E(r) = {-b^2(a±1)+a : a ∈ N(b)} ∪ {-b^2(c±3)+c : c ∈ R(b)}, q = 8b.
- e odd, b ≡ -1 (mod 4): E(r) = {±(b^2(u-a)+a) : a ∈ N(b), u = 1,3}, q = 8b.

(1.5.a) C(r) = qZ + E(r) = {qz+x : z ∈ Z, x ∈ E(r)}.

1. For every prime p > r in C(r), (p-r)!+1 is nonsquare.
2. |E(r)| = φ(q)/2.
3. For positive integer N, let Q(N) count integers n < N for which n!+1 is nonsquare. As N -> inf, Q(N) is asymptotically at least N/(2 ln N).

[p. 5-6] **Examples 1.6.** The union C(3,4) = C(3) ∪ C(4) yields asymptotically at least 3N/(4 ln N) integers n < N with n!+1 nonsquare; unions of several C(r) can further improve the estimate. The explicit residue sets and argument are below.

[p. 6] **Criterion 2.1.** For a positive integer n, if some prime p >= n+2 makes the consecutive integers (p-n-1)! and (p-n-1)! + (-1)^(n+1) have opposite Legendre characters modulo p, then n!+1 is nonsquare.

**Characterization 2.2.** Let n be a positive integer.

1. If there are nonzero integers m,s and an odd prime factor p of n!+1-m^2*s with (s|p) = -1, then n!+1 is nonsquare. [note: as printed; the proof assumes p does not divide m, which is not a stated hypothesis.]
2. Conversely, if n!+1 is nonsquare and ±s are nonsquare integers relatively prime to n!+1, there exist a nonzero integer m and an odd prime factor p of n!+1-m^2*s with (s|p) = -1.

[p. 6-7] **Applications 2.3.** For positive integer n, the following congruences on a prime factor p of n!+1-m^2*s, for some nonzero integer m and the specified s, imply (s|p) = -1 and hence, as stated, n!+1 nonsquare (subject to the note on Characterization 2.2(1)):

| Case | s | p |
| --- | --- | --- |
| (1) | -1 | ≡ -1 (mod 4) |
| (2) | 2 | ≡ ±3 (mod 8) |
| (2) | -2 | ≡ -1 or -3 (mod 8) |
| (3) | 3 | ≡ ±5 (mod 12) |
| (3) | -3 | ≡ -1 (mod 3) |
| (4) | 5 | ≡ ±2 (mod 5) |
| (4) | -5 | ≡ -1, -3, -7 or -9 (mod 20) |
| (5) | 6 | ≡ ±7 or ±11 (mod 24) |
| (5) | -6 | ≡ -1, -5, -7 or -11 (mod 24) |
| (6) | 7 | ≡ ±5, ±11 or ±13 (mod 28) |
| (6) | -7 | ≡ -1, -2 or 3 (mod 7) |

[note: the statement says prime p, not odd prime p. The congruences for s = -3 and s = 5 allow p = 2, outside the paper's Legendre/Jacobi-symbol convention and Characterization 2.2.]

## Notation

[p. 2-3]

- (a|b): Jacobi symbol for integer a and positive odd integer b; Legendre symbol when b is prime ([6]).
- φ: Euler totient; v_p(b): p-adic valuation. A reduced residue system modulo positive integer n consists of φ(n) pairwise incongruent integers relatively prime to n.
- For odd positive nonsquare b, R(b) (resp. N(b)) comprises the members x of a reduced residue system modulo b with (x|b) = 1 (resp. -1). By Lemma 1.2, |R(b)| = |N(b)| = φ(b)/2. If b ≡ -1 (mod 4), (-1|b) = -1, hence R(b) = -N(b) = {-x : x ∈ N(b)}. [note: equality is understood modulo b for arbitrary representatives; Applications 1.4(5) also uses R(b), N(b) when b is square.]
- m_r = (r-1)!((r-1)! + (-1)^r); in Applications 1.4 and Theorem 1.5, m = 2^e b with odd positive b.

## Proofs

[p. 2] **Lemma 1.1.** For every odd prime p and integer 2 <= r <= p-1:

(1.1.a) ((p-r)!+1|p) = (m_r|p), where m_r = (r-1)!((r-1)!+(-1)^r).

- (p-r)! = prod_(i=r..p-1)(p-i) ≡ prod_(i=r..p-1)(-i) ≡ (-1)^(p-r)*(p-1)!/(r-1)! (mod p) <= definition.
- (p-1)! ≡ -1 (mod p) <= Wilson's theorem.
- (p-r)! ≡ (-1)^r/(r-1)! (mod p) <= p odd, p does not divide (r-1)!.
- Let a = (r-1)!, a' an inverse of a modulo p; (p-r)!+1 ≡ a'*(a+(-1)^r) (mod p).
- ((p-r)!+1|p) = (a|p)*(a+(-1)^r|p) = (m_r|p) <= (a'|p) = (a|p), multiplicativity.

[p. 2-3] **Lemma 1.2.** For odd positive nonsquare b, any reduced residue system modulo b contains exactly φ(b)/2 integers a with (a|b) = -1.

- Choose p | b with v_p(b) ≡ 1 (mod 2); write b = p^v_p(b)*c with c positive and p not dividing c. Both p,c odd.
- p has (p-1)/2 quadratic nonresidues; choose one n. There exists a with a ≡ n (mod p), a ≡ 1 (mod c) <= Chinese remainder theorem.
- (a|b) = (a|p)^v_p(b)*(a|c) = (n|p)^v_p(b)*(1|c) = (-1)^v_p(b) = -1.
- If R is a reduced residue system modulo n, then aR = {ax : x ∈ R} is also one. [note: the proof prints modulus n here, but the summation argument concerns a reduced residue system modulo b.]
- sum_(x∈R)(x|b) = sum_(x∈R)(ax|b) = (a|b)*sum_(x∈R)(x|b) = -sum_(x∈R)(x|b); thus the sum is 0.
- Equal counts of -1 and 1, each φ(b)/2 <= all symbols on a reduced residue system are ±1.

[p. 3] **Lemma 1.3.** Let m = 2^e b be a positive nonsquare integer with b positive odd. For an odd prime p not dividing m:

(1.3.a) (m|p) = (-1)^(e*(p^2-1)/8 + ((b-1)/2)*((p-1)/2))*(p|b),

where (p^2-1)/8 = k(k+1)/2 with k = (p-1)/2.

- (m|p) = (2|p)^e*(b|p) <= multiplicativity.
- (b|p) = (-1)^(((b-1)/2)*((p-1)/2))*(p|b); (2|p) = (-1)^((p^2-1)/8) <= quadratic reciprocity and supplement for Jacobi symbols [6].
- Substitute to obtain (1.3.a).

[p. 3-4] **Applications 1.4.** Retain Lemma 1.3's notation and hypotheses.

(1) e ≡ 0 (mod 2), b ≡ 1 (mod 4):

- (m|p) = (p|b) <= (1.3.a).
- (m|p) = -1 <=> p ≡ a (mod b) for some a ∈ N(b) <= definition.

(2) e ≡ 0 (mod 2), b ≡ -1 (mod 4):

- (m|p) = (-1)^((p-1)/2)*(p|b) <= (1.3.a).
- (m|p) = -1 <=> p ≡ ±(b(a-1)+a) (mod 4b) for some a ∈ N(b).
- Case p ≡ 1 (mod 4): need (p|b) = -1, so p ≡ a (mod b), a ∈ N(b); these simultaneous congruences give p ≡ b(a-1)+a = a(b+1)-b (mod 4b).
- Case p ≡ -1 (mod 4): need (p|b) = 1, so p ≡ c (mod b), c ∈ R(b); R(b) = -N(b), hence p ≡ -a (mod b), a ∈ N(b); the congruences give p ≡ -(b(a-1)+a) (mod 4b).

(3) e ≡ 1 (mod 2), b ≡ 1 (mod 4):

- (m|p) = (-1)^((p^2-1)/8)*(p|b) <= (1.3.a).
- (m|p) = -1 <=> p ≡ -b^2(a±1)+a (mod 8b) for some a ∈ N(b), or p ≡ -b^2(c±3)+c (mod 8b) for some c ∈ R(b).
- Case p ≡ ±1 (mod 8): need (p|b) = -1, so p = bx+a ≡ ±1 (mod 8), a ∈ N(b).
- b^2 ≡ 1 (mod 8) <= b odd; thus x ≡ b(-a±1) (mod 8), i.e. p ≡ -b^2(a±1)+a (mod 8b).
- Case p ≡ ±3 (mod 8): need (p|b) = 1, so p ≡ c (mod b), c ∈ R(b); likewise p ≡ -b^2(c±3)+c (mod 8b).

(4) e ≡ 1 (mod 2), b ≡ -1 (mod 4):

- (m|p) = (-1)^((p^2-1)/8+(p-1)/2)*(p|b) <= (1.3.a).
- (m|p) = -1 <=> p ≡ ±(b^2(u-a)+a) (mod 8b) for some a ∈ N(b), u ∈ {1,3}.
- Case p ≡ 1 or 3 (mod 8): need (p|b) = -1, so p ≡ a (mod b), a ∈ N(b); p = bx+a ≡ u (mod 8), u ∈ {1,3}, gives p ≡ b^2(u-a)+a (mod 8b) <= same argument as (3).
- Case p ≡ -1 or -3 (mod 8): need (p|b) = 1, hence p ≡ -a (mod b), a ∈ N(b), since R(b) = -N(b); p ≡ -u (mod 8) gives p ≡ -(b^2(u-a)+a) (mod 8b).

(5) In each of cases (1)-(4) the set of primes meeting its conditions is nonempty, and p can be chosen ≡ 1 (mod 4).

- b nonsquare unless e ≡ 1 (mod 2), b ≡ 1 (mod 4) <= m = 2^e b nonsquare, b odd.
- In (1),(2),(4), |N(b)| = φ(b)/2, so N(b) is nonempty <= Lemma 1.2.
- In (3), if b square, R(b) is an entire reduced residue system modulo b and nonempty; if b nonsquare, Lemma 1.2 applies.
- Hence in every case an odd prime p with (m|p) = -1 exists; suitable choices of a,c,u and signs also allow p ≡ 1 (mod 4). [note: existence of primes in the resulting reduced classes, including the condition modulo 4 in case (1), is implicit.]

(6) If |m| is a nonsquare integer, there exists a positive integer l ≡ 1 (mod 4), relatively prime to m, such that every prime p ≡ l (mod 4m) has (m|p) = -1.

- For m > 0, use (5); the modulus in (1) divides 4m, as does that in (2), and 8b | 4m in (3),(4).
- For p ≡ 1 (mod 4), (-m|p) = (-1|p)*(m|p) = (m|p); thus also the case m < 0, -m nonsquare.

[p. 4-5] **Theorem 1.5.** Statement and definitions in Results.

- (1) ((p-r)!+1|p) = (m|p) for prime p > r <= Lemma 1.1.
- m is the product of two positive consecutive integers; these are coprime and cannot both be squares, so m nonsquare.
- p ∈ C(r) <=> (m|p) = -1 <= Applications 1.4(1)-(4), (1.5.a).
- (p-r)!+1 nonsquare <= Legendre symbol -1.
- (2) |E(r)| = φ(q)/2 <= direct verification in the four cases (the paper gives no details).
- (3) Fix integer r > 2. C(r) contains half the reduced residue classes modulo q <= (2).
- Each prime p > r in C(r) gives n = p-r with n!+1 nonsquare <= (1).
- Q(N) asymptotically at least N/(2 ln N) <= prime numbers equidistributed in reduced residue classes for fixed q, prime number theorem.

[p. 5-6] **Examples 1.6.** The three values r = 2,3,4 fall in Applications 1.4(3).

- r = 2 or 3: m = 2, e = b = 1, q = 8, E(2) = E(3) = {±3}; C(2) = C(3) = 8Z+{±3}.
- r = 4: m = 42, e = 1, b = 21, q = 8*21 = 168.
- R(21) = {1,4,5,16,17,20}; N(21) = {2,8,10,11,13,19}.
- E(4) = F ∪ (-F), F = {5,23,31,37,43,55,59,65,67,71,73,83}, -F = {-x : x ∈ F}; C(4) = 168Z+E(4).
- Let C(3,4) = C(3) ∪ C(4). For every prime p > 3 in C(3,4), at least one of (p-3)!+1, (p-4)!+1 is nonsquare <= Theorem 1.5(1).
- Choose n = p-3 or n = p-4 accordingly to obtain a bijection from those primes to a set of positive n with n!+1 nonsquare. [note: one value must be chosen if both qualify; the two shifts give distinct parities for odd primes.]
- C(3,4) minus {3} = 168Z+E(3,4) <= congruence computations, as printed.
- E(3,4) = G ∪ (-G), G = {5,11,13,19,23,29,31,37,43,53,55,59,61,65,67,71,73,83}.
- [note: the preceding set equality is not literal, since C(3) contains nonprime integers divisible by 3 other than 3. It represents the relevant prime classes p > 3; only reduced classes modulo 168 are needed for the counting argument.]
- |E(3,4)| = 2|G| = 36 = (3/4)*φ(168); C(3,4) contains three quarters of the reduced residue classes modulo q = 168.
- Hence at least 3N/(4 ln N) integers n < N with n!+1 nonsquare asymptotically <= argument of Theorem 1.5(3).
- Taking unions of several C(r) can further improve the asymptotic estimate.

[p. 6] **Criterion 2.1.** Statement in Results.

- Take r = p-n; 2 <= r <= p-1 <= (n positive, p >= n+2).
- (-1)^r = (-1)^(n+1) <= p odd.
- ((p-r)!+1|p) = (m_r|p) = -1 <= Lemma 1.1, the opposite characters of the two consecutive factors.
- Therefore n!+1 nonsquare.

**Characterization 2.2.** Statement in Results.

(1)

- n!+1 ≡ m^2*s (mod p) <= p | n!+1-m^2*s.
- (n!+1|p) = (m^2*s|p) = (s|p) = -1 <= as printed. [note: the equality to (s|p) requires p not dividing m; if p divides m, the left-hand symbol is 0.]
- Hence n!+1 nonsquare (conditional on that equality).

(2)

- Choose l_1,l_2 ≡ 1 (mod 4) so that prime p ≡ l_1 (mod 4(n!+1)) gives (n!+1|p) = -1, and prime p ≡ l_2 (mod 4s) gives (s|p) = -1 <= Applications 1.4(6).
- gcd(4(n!+1),4s) = 4; l_1 ≡ l_2 ≡ 1 (mod 4) => there exists l satisfying l ≡ l_1 (mod 4(n!+1)), l ≡ l_2 (mod 4s) <= CRT.
- A prime p ≡ l (mod 4(n!+1)s) satisfies both congruences, so (n!+1|p) = (s|p) = -1. [note: existence of a prime in this reduced class is implicit.]
- Take integer s' with ss' ≡ 1 (mod p), so (s'|p) = (s|p).
- (s'*(n!+1)|p) = (s|p)*(n!+1|p) = 1 <= multiplicativity.
- There exists integer m with m^2 ≡ s'*(n!+1) (mod p), i.e. n!+1 ≡ m^2*s (mod p); m nonzero since the symbol is 1.
- Thus p is a prime factor of n!+1-m^2*s with (s|p) = -1.

[p. 6-7] **Applications 2.3.** All six cases, including signs, in Results.

- For each specified s, quadratic reciprocity gives the stated classes of primes p with (s|p) = -1.
- Apply Characterization 2.2(1) to obtain the stated criteria. [note: they inherit its missing condition p not dividing m; the application also needs odd p, as noted in Results.]

## Computations

[p. 2] Prior computation cited: Berndt-Galway (2000) [1] excluded further solutions of (1) for n <= 10^9. No method details or runtime given here.

[p. 5-6] Explicit residue computations for r = 2,3,4 and their union are recorded in Examples 1.6; no runtime given.

[p. 7] Preliminary computations suggest k(n) is unbounded (definition below); algorithm, range, runtime and numerical values are not reported.

## Remarks

[p. 7] **3 Remark on a different approach.** For integer n > 0, set:

(3.a) h(n) = (sqrt(n!+1)-1)/2.

- n!+1 is square <=> h(n) is an integer.
- (3.b) (sqrt(n!)-1)/2 < h(n) < sqrt(n!)/2.
- h(n) integer <=> h(n) = floor(sqrt(n!)/2) <= (3.b).
- n!+1 square <=> (3.c) <= (3.a) and preceding equivalence.

(3.c) n! = 4*floor(sqrt(n!)/2)*(floor(sqrt(n!)/2)+1).

Set:

(3.d) k(n) = n! - 4*floor(sqrt(n!)/2)*(floor(sqrt(n!)/2)+1).

Then n!+1 is square for only finitely many n <=> k(n) != 0 for large enough n. The preliminary computations suggest unbounded k(n); its study is proposed as an alternative approach. No proof of unboundedness or eventual nonvanishing is given.

## Cites

[p. 2-3]

- [1] Berndt, Galway 2000: prior exclusion up to n = 10^9; methodological inspiration.
- [6] Ireland, Rosen 1990: Jacobi symbol properties, quadratic reciprocity and its supplement (Lemma 1.3).
