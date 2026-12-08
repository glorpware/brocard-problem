L022 | pp 1-10 of 10 | done

# The product of consecutive integers is never a power

## Results

[p. 1]

Theorem 1. The product of two or more consecutive positive integers is never a power.

(1) (n+1)...(n+k) = x^l has no integer solution with k >= 2, l >= 2, n >= 0 (restrictions implicit throughout).

Theorem 2. Let k,l,n be integers with k >= 3, l >= 2 and n+k >= p^(k), where p^(k) is the least prime >= k. Then some prime p >= k satisfies α_p != 0 (mod l), where α_p is the exponent of p in (n+1)...(n+k).

## Notation

[p. 1]

- l: power exponent; π(x): number of primes <= x; p^(k): least prime >= k; α_p = v_p((n+1)...(n+k)).
- [p. 2] Under the counterexample assumption, a_i and x_i are defined by (3), a_i lth-power free, with prime factors < k; x_i positive. Equivalently a_i consists of the prime exponents of n+i reduced modulo l. Until the change of notation on p. 4, i indexes the original consecutive factors.
- [p. 4] In Sections 2 and 3 renumber the a_i so that a_1 < a_2 < ... < a_k.
- [p. 6] f(k,m): number of a_i with all prime factors among the first m primes.
- [p. 7] q_1 < ... < q_r: r largest primes <= sqrt(k); F(k,r): number of a_i with no prime factor > sqrt(k) and at most one prime factor (with multiplicity) among the q_i.
- (a,b) denotes gcd; [x] in the source is floor(x). φ is Euler's totient.

## Proofs

### Theorem 1 from Theorem 2

[p. 1]
- For k = 2, consecutive factors are coprime and cannot both be lth powers.
- For n <= k the largest prime factor of (n+1)...(n+k) occurs to exponent 1 <= Bertrand's postulate. Under the hypotheses of Theorem 2 this prime is >= k.
- Thus Theorem 2 implies Theorem 1, and its own proof may assume n > k.

### Theorem 2: counterexample reduction (Section 1)

[p. 2]
- Suppose Theorem 2 false: all prime factors p >= k occur to exponents divisible by l; take n > k.
- Some prime p > k divides the product <= Sylvester–Schur [3]. It divides only one factor; hence n+k >= (k+1)^l.
(2) n > k^l.
- Remove lth powers from each factor; the assumption rules out primes >= k in the remaining factors.
(3) n+i = a_i x_i^l, 1 <= i <= k, a_i lth-power free, all its prime factors < k.

### Lemma 1

[p. 2]

Lemma 1. For any l' < l, the products a_(i_1)...a_(i_l') (i_1 <= ... <= i_l') are all distinct. In fact the ratio of two such products cannot be an lth power of a rational unless the indices match.

- It suffices to prove the stronger assertion for l'=l-1 (pad shorter products by identical factors).
(4) prod_(s=1..l-1) (n+i_s) != prod_(s=1..l-1) (n+j_s) if the multisets differ.
- (4) <= cancel identical factors; gcd(n+i,n+j) < k for unequal i,j, so the gcd of any uncancelled factor with the opposite product is at most the product of the pairwise gcds, < k^l < n. No such factor divides the opposite product.
- Suppose, for rational t,
(5) prod_(s=1..l-1) a_(i_s) = (prod_(s=1..l-1) a_(j_s)) t^l.
- If index multisets differ, assume the first product in (4) is larger (interchange if needed); put t=u/v with gcd(u,v)=1 and u,v positive (take absolute value if necessary).
- By (3), prod_(s=1..l-1) (n+i_s) = (prod_(s=1..l-1) a_(i_s)) x^l/u^l; similarly the j-product = (prod_(s=1..l-1) a_(j_s)) y^l/v^l.
- [p. 3] x=u prod_(s=1..l-1) x_(i_s), y=v prod_(s=1..l-1) x_(j_s).
- A = (prod_(s=1..l-1) a_(i_s))/u^l = (prod_(s=1..l-1) a_(j_s))/v^l is a positive integer <= (5), gcd(u,v)=1. Thus Ax^l > Ay^l, x >= y+1.
(6) prod_(s=1..l-1) (n+i_s) - prod_(s=1..l-1) (n+j_s) >= A((y+1)^l-y^l) > Al y^(l-1).
- Ay^l = prod_(s=1..l-1) (n+j_s) > n^(l-1).
(7) prod_(s=1..l-1) (n+i_s) - prod_(s=1..l-1) (n+j_s) > Al(n^(l-1)/A)^((l-1)/l) >= l n^((l-1)^2/l).
(8) prod_(s=1..l-1) (n+i_s) - prod_(s=1..l-1) (n+j_s) < (n+k)^(l-1)-n^(l-1) < kl n^(l-2).
- Last inequality in (8) immediate for l=2. For l>=3 it suffices to have k n^(l-2) > sum_(i=2..l-1) binom(l-1,i)n^(l-1-i)k^i, i.e. 1 > sum_(i=2..l-1) binom(l-1,i)(k/n)^(i-1).
- binom(l-1,i) < l^i/2^(i-1); n>k^l, k>=3, l>=3 imply n>kl and n>kl^2.
- sum_(i=2..l-1) binom(l-1,i)(k/n)^(i-1) < l sum_(i=2..inf) (kl/(2n))^(i-1) = kl^2/(2n-kl) < kl^2/n < 1.
- (7),(8) require k > n^(1/l), contradicting (2). Therefore (5) forces matching subscripts; Lemma 1 follows.

### Lemma 2

[p. 3]

Lemma 2. By deleting a suitably chosen subset of π(k-1) of the numbers a_i (1 <= i <= k), the remaining k'=k-π(k-1) satisfy
(9) a_(i_1)...a_(i_k') | (k-1)!.

- For each prime p <= k-1 omit an a_m for which n+m has maximal p-adic exponent (if omissions coincide, omit additional entries to attain the specified count).
- [p. 4] For 1 <= i <= k, i != m, v_p(n+i)=v_p(i-m) <= maximal choice of m and gcd of the two terms.
- If p^α || a_(i_1)...a_(i_k'), then p^α | (k-m)!(m-1)! <= preceding equality, (3).
- (k-m)!(m-1)! | (k-1)!, so p^α | (k-1)! for every prime of the remaining product; (9).
- Renumber as in Notation. To prove Theorem 2 for l it suffices to prove it for a divisor of l; hence consider prime l only.

### Theorem 2 continued: l > 2 (Section 2)

[p. 4]

#### 2.1. k >= 30000

[p. 4]
- For positive integers b_1 < ... < b_r <= x whose products b_i b_j (i<=j) are distinct, [4] gives (best possible apart from c_1):
(10) r < π(x) + c_1 x^(3/4)/(log x)^(3/2).
- (10) is inadequate here for small r; use Lemma 3.

### Lemma 3

[p. 4]

Definition (rectangle). A subgraph consisting of two pairs of vertices, each member of one pair adjacent to both members of the other.

Lemma 3. A bipartite graph G with s white and t black vertices, containing no rectangle, has at most s+binom(t,2) edges.

- Definition (V-subgraph): one vertex adjacent to each of two others.
- At most one V-subgraph per unordered pair of black endpoints <= no rectangle.
- Let s_i count white vertices of valence i, so sum_(i>=1) s_i=s. [note: the displayed identity in the paper assumes no isolated white vertices; isolated vertices may be discarded for the bound.]
(11) sum_(i>=2) s_i binom(i,2) <= binom(t,2).
- E = sum_(i>=1) i s_i = s+sum_(i>=2)(i-1)s_i <= s+sum_(i>=2)s_i binom(i,2) <= s+binom(t,2) <= (11).

### Theorem 2 continued: 2.1 (application of Lemma 3)

[p. 4]
- Let 1 <= u_1 < ... < u_s <= x and 1 <= v_1 < ... < v_t <= x be such that each positive integer <= x is expressible as u_i v_j.
- [p. 5] For b_1 < ... < b_r <= x with distinct pair products, connect u_i to v_j if u_i v_j=b_m for some m; a rectangle gives equal pair products from opposite edges, impossible.
(12) r <= s+binom(t,2) <= Lemma 3.
- By Lemma 1, (12) applies to a_1<...<a_k. In view of (9), contradiction follows if the product of the smallest k-π(k) a's exceeds k!.
(13) prod_(i=1..k-π(k)) a_i > k! if k>=30000.
- Lower bounds:
(14) a_i >= i.
(15) a_i >= 3.5694(i-304).
(16) a_i >= 4.3402(i-1492).
- Of these, (14) sharpest for i<=422; (15) for 422<i<=6993; (16) for i>6993.
- (13) at k=30000 <= these three bounds and Stirling's formula; (16) ensures (13) for k>30000. [note: detailed Stirling calculation and propagation to all larger k not supplied.]

[p. 5] Derive (15):
- Take V={positive integers <=36 with no prime factor >7}; t=25, v_1=1, v_25=36.
- For U covering all integers m<=x through products U*V, include U_1={m<=x with all prime factors >7}.
- If 7|m, write m=dd', d largest divisor of m with no prime factor >7. If d not in V then d>=42, so x>=m>=42d' and 7d'<=x/6. Include U_2={positive integers <=x/6 with least prime factor 7}.
- Similarly for 5|m, take d largest divisor with no prime factor >5; d not in V requires d>=40, so 5d'<=x/8. Include U_3={integers <=x/8 with least prime factor 5}.
- Include U_4={integers <=x/14 with least prime factor 3}, U_5={positive even integers <=x/20}.
- [p. 6] U=U_1 union ... union U_5; every positive m<=x has a representation m=u_i v_j with u_i in U,v_j in V.
- |U_2|=(φ(30)/30)(x/42)+ε_2(x)=2x/315+ε_2(x), ε_2(x)<=14/15.
- Other errors: ε_1(x)<=53/35, ε_3(x)<=2/3, ε_4(x)<=1/2, ε_5(x)<=0.
- s=|U|=sum_(i=1..5)|U_i|=(8/35+2/315+1/120+1/84+1/40)x+sum_(i=1..5) ε_i(x) < (353/1260)x+4.
- (12) => number of a_i <= x is < 353x/1260+304; yields (15).

[p. 6] Derive (16):
- V={positive integers <=100 with no prime factor >11}, t=55.
- U consists of integers <=x with all prime factors >11; integers with least prime factors 11,7,5,3 bounded respectively by x/10,x/15,x/21,x/35; and positive even integers <=x/54.
- First subset count 16x/77+ε_0(x), ε_0(x)<=194/77. Other error terms as before; total error <7. Hence (16) <= (12).
- Contradiction for k>=30000,l>2 by (13) and Lemma 2.

#### 2.2. k=3

[p. 6]
- For (1), put m=n+2: (n+1)(n+2)(n+3)=m(m^2-1); since gcd(m,m^2-1)=1 both would be lth powers; impossible since m^2 and m^2-1 would both be lth powers.
- For Theorem 2 assume α_p ≡ 0 (mod l) for all p>=3; all a_i are powers of 2.
- If n even, gcd(n+1,n+3)=1 => a_1=a_2=1 after sorting, contrary to Lemma 1.
- If n odd, gcd(n+1,n+3)=2 => a_1=1,a_2=2,a_3=2^α with 1<α<l (otherwise repeat); then a_1^(α-1)a_3=a_2^α contradicts Lemma 1.

#### 2.3. 4 <= k <= 1000, l=3

[p. 6]
- Select f(k,m) a_i supported on first m primes. Rational quotients supported on those primes have 3^m classes modulo rational cubes, by reducing prime exponents modulo 3.
- There are f(k,m)(f(k,m)-1) formally distinct ordered ratios a_i/a_j with i!=j.
- Two such ratios in one cube class would give (5) with two factors each, contradicting Lemma 1; sufficient:
(17) f(k,m)(f(k,m)-1) > 3^m.
- [p. 7] Lower bound for f(k,m) from divisibility of k consecutive integers by primes < k outside the first m. The authors verify (17) with the following (k-range,m):
  - 4<=k<=10: 2
  - 10<k<=28: 3
  - 28<k<=77: 4
  - 77<k<=143: 5
  - 143<k<=340: 6
  - 340<k<=646: 7
  - 646<k<=1000: 8
- Method could extend beyond k=1000 but fails before k=10000. [note: detailed lower-bound calculations not supplied.]

#### 2.4. 1000 < k < 30000, l=3

[p. 7]
- Choose q_1<...<q_r and F(k,r) as in Notation.
- Quotients of two such selected numbers have 3^(π(q_1)-1) R distinct classes modulo rational cubes, R=r^2+r+1 (each numerator and denominator contains at most one of the q_i).
- As in (17), sufficient for a collision contradicting Lemma 1:
(18) F(k,r)(F(k,r)-1) > 3^(π(q_1)-1)(r^2+r+1).
- Omit at most floor(k/p)+1 entries per prime sqrt(k)<p<k, and at most floor(k/(q_i q_j))+1 per forbidden product q_i q_j (including squares).
(18.a) F(k,r) >= k-sum_(sqrt(k)<p<k) (floor(k/p)+1)-sum_(1<=i<=j<=r) (floor(k/(q_i q_j))+1)
    >= k-sum_(sqrt(k)<p<k) (floor(k/p)+1)-floor((k/2)(sum_(i=1..r) 1/q_i^2+(sum_(i=1..r) 1/q_i)^2))-binom(r+1,2).
- Example k=175^2=30625,r=31,q_1=29: (18.a) verifies (18).
- For 1000<k<30000 verify (18), taking q_1 around k^0.3. [note: individual r choices and checks not supplied.]

#### 2.5. 4 <= k <= 30000, l>3

[p. 7]
- Use products rather than ratios. For the f(k,m) selected as in Section 2.3, the number of nondecreasing (l-1)-tuples is binom(f(k,m)+l-2,l-1).
(19) binom(f(k,m)+l-2,l-1) > l^m.
- [p. 8] There are l^m lth-power-free numbers supported on the first m primes. Thus (19) forces collision modulo lth powers, contrary to Lemma 1/(5).
- For 4<=k<=1000, m from Section 2.3, direct computation verifies (17) implies (19).
- Similarly for F(k,r) from Section 2.4:
(20) binom(F(k,r)+l-2,l-1) > l^(π(q_1)-1) binom(l+r-1,l-1).
- LHS counts formal products of l-1 a's. RHS counts lth-power-free numbers with prime factors <=sqrt(k) and at most l-1 factors among q_i, counted with multiplicity. (20) forces a collision by (5).
- For 1000<k<30000 with r as in Section 2.4, (20) holds when (18) holds. [note: details of computations and inequalities for l>3 not supplied.]
- Sections 2.1–2.5 exhaust l>2.

### Theorem 2 continued: l=2 (Section 3)

[p. 8]
- Now a_i are square-free and distinct (Lemma 1). The product itself was already known not to be a square by Rigge and Erdős [6,1]; here prove some p>=k has odd exponent.
- Restore the omitted square-free a_i of Lemma 2: each prime p<k can divide at most one of the omitted terms to an exponent in excess of the bound v_p((k-1)!) because deleting the term of maximal p-valuation suffices for that prime.
(21) prod_(i=1..k) a_i | (k-1)! prod_(p<k) p.

#### 3.1. k>=71

[p. 8]
- 12 of every 36 consecutive integers divisible by 4 or 9; thus at most 24 square-free. Since the a_i are distinct and square-free:
(22) prod_(i=1..k) a_i > k! (3/2)^k for k>=64.
- v_p((p^m)!)=(p^m-1)/(p-1) for positive integer m and prime p.
- Let α=v_2((k-1)!), β=v_3((k-1)!); deduce α>=k-1-log_2 k and β>=(k-1)/2-log_3 k.
- Let γ=v_2(a_1...a_k), δ=v_3(a_1...a_k); counting odd valuations in consecutive integers gives γ<=(k+log_2(3k+1))/3 and δ<=(k+1+2 log_3(2k+1))/4.
- [p. 9] (21) => a_1...a_k <= (k-1)! 2^(γ-α) 3^(δ-β) prod_(p<k) p. Together with (22) and the four exponent bounds, for k>=64:
(23) (3/2)^k 2^(2k/3) 3^(k/4) < (14/3)k^2 prod_(p<k) p.
- prod_(p<k) p < 3^k => (23) fails for k>=297.
- prod_(p<k) p < e^k for k<=10^8 <= Theorem 18 of [7] => (23) fails for k>=71 (using preceding bound for k>10^8).
- Contradiction. [note: detailed derivations of (22), γ and δ bounds, and numerical threshold checks are not supplied.]

#### 3.2. k<71

[p. 9]
- k=3: at most two square-free a_i supported on primes <3, impossible to be distinct.
- k=4: only possibility a_1=1,a_2=2,a_3=3,a_4=6; their product=6^2. Then by (3) the product of four consecutive integers must be a square, but
(23.a) (n+1)(n+2)(n+3)(n+4)=(n^2+5n+5)^2-1.
- 5<=k<=20: count a_i supported on primes <=3. If at least 5, distinctness impossible (only 4 square-free choices).
- Works unless k=6 and 5|n+1, or k=8 and 7|n+1 and 5|n+2. In either exception four consecutive integers have square product, impossible by k=4.
- 20<k<=56: at least 9 a_i supported on primes <=5, impossible (only 8 square-free choices).
- 56<k<=176: at least 21 a_i supported on primes <=7, impossible (only 16 square-free choices).
- Further examples of extension: 176<k<=416 gives at least 42 a_i supported on primes <=11; 416<k<823 gives at least 65 supported on primes <=13.
- [note: the counting checks and the four-factor selection in the two exceptions are asserted, not detailed.]
- All remaining k covered, completing Theorem 2 and hence Theorem 1.

## Computations

[p. 5]
- Section 2.1: verify (13) by piecewise bounds (14)–(16) at k=30000 with Stirling's formula; asserted extension by (16). Count U subsets in (15),(16) using residue-class counts (explicit bounds above). No detailed product calculation or time reported.
- [p. 7] Section 2.3: verify (17) over 4<=k<=1000 for the seven m-ranges above, via bounds for f(k,m). Section 2.4: verify (18) from (18.a) over 1000<k<30000, q_1 about k^0.3; also k=30625,r=31,q_1=29. [note: no per-k lower bounds, parameter table, code, runtime or explicit numeric margin reported.]
- [p. 8] Section 2.5: verify implications (17)=>(19) and (18)=>(20) for the corresponding ranges and l>3. No detailed computations or time reported.
- [p. 9] Section 3: check (22) for k>=64, failure of (23) at the stated thresholds, and counts in Section 3.2. No code or time reported.
- [p. 10] Table of examples for the final distinct-pair-products problem: retained in Remarks; the source gives no values of n, restrictions on the exponents α or α_j, computational procedure or runtime.

## Remarks

[p. 1–2]
- Unnumbered conjecture strengthening Theorem 2: if k>=4 and n+k>=p^(k), at least one prime >k divides (n+1)...(n+k) to exactly the first power. The k>=4 restriction is motivated by binom(50,3)=140^2.
- [p. 8] Expect more general inequalities than (19),(20), giving a more elegant method valid for all k.

[p. 9] Section 4.
- Expect the method to prove that the product of consecutive odd integers is never a power, probably more simply.
- More generally, for every positive integer d expect an integer t_d such that (n+d)(n+2d)...(n+td) is never a perfect power for t>t_d. Without t_d the authors say this fails since x(x+d)(x+2d)=y^2 has infinitely many solutions. [note: the latter sentence does not specify which variables are fixed.]
- For fixed t the authors assert their methods prove finiteness of solutions of
(24) (n+d_1)...(n+d_k)=x^l, 1=d_1<...<d_k<=k+t.
- t=0: no solution by Theorem 1; t=1: solutions 4!/3, 6!/5, 10!/7; perhaps no others. How fast must t grow as a function of k, or of k and l, to yield infinitely many solutions?
- Thue–Siegel implies finitely many solutions of (24) for fixed d_k,l with l>2. For fixed k the authors expect lim_(l->inf) d_k=inf. [note: finiteness proof for fixed t and proof of the claimed Thue–Siegel application not supplied.]

[p. 10]
- Let a_i^(l) be the largest divisor of n+i that is lth-power free and has all prime factors <k (wording as printed). For 1<=i<=k, the authors say their l=2 proof implies the a_i^(2) are not all distinct when k!=4,6,8; an easy argument excludes k=8 as well. To what extent for l>2? For how many consecutive i can a_i^(l) be distinct? [note: this definition as printed says largest divisor, not the residual factor in (3); the two notions need not coincide. The easy argument for k=8 is not given.]
- Redefine a_i as the largest divisor of n+i with all prime factors <k (no power-free restriction). Theorem 2 proof implies that for any n>=0 and k>=30000 the products a_i a_j cannot all be distinct. Very likely this holds already for k>=16.
- For 3<=k<16 it suffices to check k=3,5,7,11,13,15. The paper's example table (unspecified α,α_j as printed; entries in original index order):

| k | a_1,...,a_k |
|---|---|
| 3 | 2, 1, 2^α |
| 5 | 12, 1, 2, 3^α1, 2^α2 |
| 7 | 60, 1, 2, 3, 2^α1, 5^α2, 2*3^α3 |
| 11 | 90, 7^α1, 2^α2, 3, 2, 5^α3, 12, 1, 14, 3^α4, 40 |
| 13 | 90, 11^α1, 2^α2, 3, 14, 5^α3, 12, 1, 2, 3^α4, 40, 7^α5, 66 |
| 15 | 104, 11^α1, 18, 7^α2, 20, 3, 2, 1, 3*2^α3, 5, 14, 3^α4, 44, 13^α5, 6*5^α6 |

## Cites

[p. 1–10]
- [1] Erdős 1939: preceding square-case result and distinctness of the a_i; also prior finiteness for fixed l.
- [3] Erdős 1934: Sylvester–Schur prime > k in k consecutive integers when n>k; used for (2).
- [4] Erdős 1968–69: multiplicative distinct-pair-products bound (10), sharp apart from c_1.
- [6] Rigge (year not stated in the paper's bibliography): square-case theorem; sharper special case of Theorem 2.
- [7] Rosser and Schoenfeld 1962, Theorem 18: prod_(p<k) p < e^k for k<=10^8; used in (23).
- Bertrand's postulate (unnumbered reference): reduction n<=k and Theorem 1.
- Thue–Siegel theorem (unnumbered reference): finiteness assertion for (24) with d_k,l fixed and l>2.
