L085 | pp 1-8 of 8 | done

# Very short primality proofs

## Results

[p. 2] Theorem 1. Every prime p has a primality proof verifiable using (5/2+o(1))*log_2 p multiplications mod p. Unconditional; the assertion concerns verification, not the time needed to find the proof.

[p. 4–5] For a prime p>3 and integers a,b satisfying (2.1), define E^p_(a,b) by (2.2). The background statements used are:

Theorem 2.1. #E^p_(a,b)=p+1-t, with |t|<=2sqrt(p).

Theorem 2.2. For every even integer t with |t|<=2sqrt(p), there is an elliptic curve E^p_(a,b) of order p+1-t.

Theorem 2.3. E^p_(a,b) is cyclic or a direct sum of two cyclic groups.

[p. 5] Theorem 3.1. Let n,a,b,k be positive integers satisfying

(3.1) gcd(6b(a^2-4b),n)=1, a<=n, b<=n.

(3.2) n>34, 2sqrt(n)<2^k<4sqrt(n).

Let P=(x_0,y_0,z_0) in Z^3, with 0<=x_0,y_0,z_0<n, satisfy (2.2) mod n. Let (x_i,z_i) be the integer pair, 0<=x_i,z_i<n, obtained by applying (2.3) mod n to (x_0,z_0) i times. If gcd(z_(k-1),n)=1 and z_k=0, then n is prime.

Theorem 3.2. Let n,a,b,k be positive integers satisfying (3.1),(3.2); let k=k_1+k_2 with positive integers k_1,k_2. Suppose P=(x_0,y_0,z_0), Q=(u_0,v_0,w_0) satisfy (2.2) mod n, all coordinates in [0,n-1]. Let (x_i,z_i) and (u_i,w_i) be the respective sequences of integer pairs in [0,n-1]^2 from iterating (2.3) mod n on (x_0,z_0) and (u_0,w_0). If

(3.3) gcd(z_(k_1-1),n)=1, z_(k_1)=0, gcd(w_(k_2-1),n)=1, w_(k_2)=0,

(3.4) gcd(x_(k_1-1)*w_(k_2-1)-u_(k_2-1)*z_(k_1-1),n)=1,

then n is prime.

[p. 6] Type 1 certificate: for a prime n>34, data a,b,k,P satisfying Theorem 3.1. Type 2 certificate: data satisfying Theorem 3.2.

Theorem 3.3. If n>34 is prime, it has a type 1 or type 2 primality certificate. Verification takes (7/2)*log_2 n+O(1) multiplications mod n, (5/2)*log_2 n+O(1) additions mod n, and one gcd computation with n and a natural number <n^7.

[p. 7–8] Remarks 2–3 reduce 7/2 to 5/2 in Theorem 1; Remark 4 states that both certificate types exist for every prime n>34.

## Notation

[p. 1–3] log: natural logarithm; log_2: base 2. p,q,r: primes when so specified; n: candidate integer. gcd(u,v) is written (u,v) in the paper. ERH: Extended Riemann Hypothesis. Certificate length measured primarily in modular multiplications.

[p. 4] Z/p: field of residues mod p, p>3 prime. For integer a,b,

(2.1) b(a^2-4b) != 0 mod p.

(2.2) y^2*z=x^3+a*x^2*z+b*x*z^2.

E^p_(a,b): triples (x,y,z) in (Z/p)^3 other than (0,0,0), satisfying (2.2), with homogeneous coordinates ((x,y,z) and (cx,cy,cz) represent the same point if c!=0). This is an Abelian group under elliptic-curve addition; identity 0=(0,1,0). A point with z=0 equals 0. o(P): group order of point P; #E: size of the group.

(2.3) x'=(x^2-b*z^2)^2, z'=4*x*z*(x^2+a*x*z+b*z^2).

For P=(x,y,z) on the curve with y,z!=0, 2P=(x',y',z') with (2.3); y' not needed (formula not supplied). For z!=0, y^2=(x^3+a*x^2*z+b*x*z^2)/z. If y=0, 2P=0; if z=0, P=0 and 2P=0. Points of order 2 are exactly the points with y=0. In particular (0,0,1) has order 2, and (2.2) is the general form of an elliptic curve with a point of order 2.

[p. 5–7] For u in Z, bar(u) denotes its residue mod p in Z/p. Iterated pairs as in Theorems 3.1–3.2. (b/p): Legendre symbol. For b=c^2 with c!=0 in Z/p, x-tilde=x/c (Remark 2).

## Proofs

### Section 1. Earlier certificate constructions and complexity.

[p. 1]
- Lucas criterion: p prime iff some g satisfies

(1.1) g^(p-1) ≡ 1 (mod p) and g^((p-1)/q) != 1 (mod p) for every prime q | p-1.

- Pratt [8]: recursively certify primality of the prime divisors q of p-1 using (1.1). Total number of primes in the recursion O(log p); verification O(log^2 p) modular multiplications with moduli <=p, hence O(log^4 p) bit operations with naive multiplication or O(log^(3+ε) p) for every ε>0 with fast multiplication. Thus prime recognition is in NP; finding a short certificate may take exponential time.
- For Fermat number p=2^(2^k)+1, k>=1, Pepin's test: p prime iff

(1.2) 3^((p-1)/2) ≡ -1 (mod p).

- Verification of (1.2) requires 2^k-1=floor(log_2 p)-1 squarings mod p.
- For odd prime q, Mersenne number p=2^q-1 prime iff s_(q-1) ≡ 0 (mod p), where s_1=4 and s_(j+1) ≡ s_j^2-2 (mod p) (Lucas–Lehmer test).

[p. 2]
- Lucas–Lehmer verification uses q-2=floor(log_2 p)-1 squarings mod p and as many subtractions.
- Goldwasser–Kilian [4]: if composite candidate p has prime factor r<=sqrt(p), a certificate would give an elliptic curve over Z/r with more points than Hasse–Weil permits. The basic step is iterated O(log p) times; existence for every prime conjectural in the paper, but for most primes such certificates can be found in expected polynomial time. When they exist, length O(log^2 p) multiplications with moduli <=p. Pomerance's construction below needs no iteration of the basic certificate step.
- Miller [6], conditional on ERH: p>p_0 prime iff it passes strong pseudoprime tests to all bases b with 1<b<c_0*log^2 p; Bach [1] permits c_0=2, p_0=13.
- Each strong pseudoprime test uses O(log p) multiplications mod p, giving O(log^3 p) verification under ERH. [omitted: algorithm for the strong pseudoprime test, not specified by the author, p. 2.]

### Theorem 1.

[p. 2] Use Theorems 3.1–3.3 (existence and verification) and Remarks 2–3 (5-multiplication doubling and existence with b a nonzero square). The gcd cost is discussed in Remark 1. Detailed steps below.

### Lemma 2.1.

[p. 4] If P=(x,y,z) in E^p_(a,b), then o(P)=2 iff z!=0 and z'=0, where z' is given by (2.3).

- P=0 iff z=0; assume z!=0.
- o(P)=2 iff y=0 <= group doubling.
- y=0 iff x^3+a*x^2+b*x*z^2=0 iff z'=0 <= (2.2),(2.3), z!=0. [note: the middle expression is printed without z in the a*x^2 term; (2.2) has a*x^2*z. Retained as printed.]

### Lemma 2.2.

[p. 4] For P=(x_0,y_0,z_0) in E^p_(a,b), let (x_i,z_i) in (Z/p)^2 be the pair obtained by applying (2.3) i times to (x_0,z_0). Set z_(-1)=1. Then o(P)=2^k iff z_k=0 and z_(k-1)!=0.

- k=0: identity criterion z_0=0; k=1: Lemma 2.1.
- k>1: suppose z_k=0, z_(k-1)!=0. Then all z_0,...,z_(k-1)!=0 <= z=0 stays zero under (2.3).
- z_1!=0 => P has neither order 1 nor order 2, so (2.3) computes the first and third coordinates of 2P; some y_1 exists with 2P=(x_1,y_1,z_1).
- z_2!=0 => 2P has neither order 1 nor order 2; 4P=(x_2,y_2,z_2) for some y_2.

[p. 5]
- Iterate: for i<=k-1, there is y_i in Z/p with 2^i*P=(x_i,y_i,z_i).
- z_(k-1)!=0 and z_k=0 => o(2^(k-1)*P)=2 <= Lemma 2.1; hence o(P)=2^k.
- Conversely, if o(P)=2^k, k>1, the doubling formula gives 2^(k-1)*P=(x_(k-1),y_(k-1),z_(k-1)); this point has order 2, hence z_(k-1)!=0 and z_k=0 <= Lemma 2.1.

### Theorems 2.1–2.3.

[p. 5]
- Theorem 2.1: Hasse–Weil specialized to even-order elliptic curves over prime fields.
- Theorem 2.2: specialization of Waterhouse [13], building on Deuring [3]; see Schoof [10].
- Theorem 2.3: elementary group structure theorem for elliptic curves over finite fields; Tate [12].
- [omitted: proofs of the three cited background theorems, not reproduced in the paper, p. 5.]

### Theorem 3.1.

[p. 5]
- Assume n composite; take prime divisor p<=sqrt(n).
- p>3 and (2.1) holds over Z/p <= (3.1).
- Let bar(P)=(bar(x_0),bar(y_0),bar(z_0)). It satisfies (2.2) over Z/p; iterating (2.3) i times on (bar(x_0),bar(z_0)) gives (bar(x_i),bar(z_i)) <= p|n.
- bar(z_(k-1))!=0 and bar(z_k)=0 <= gcd(z_(k-1),n)=1 and z_k=0. In particular bar(z_0)!=0, since zero remains zero under (2.3).
- o(bar(P))=2^k <= Lemma 2.2.
- 2^k>p+1+2sqrt(p) <= (3.2), p<=sqrt(n).
- Contradiction to #E^p_(a,b)<=p+1+2sqrt(p) (Theorem 2.1). Therefore n prime.

### Theorem 3.2.

[p. 6]
- Assume n composite, p<=sqrt(n) a prime divisor. As in Theorem 3.1, reduction gives bar(P),bar(Q) in E^p_(a,b) with orders 2^k_1,2^k_2, respectively <= (3.3), Lemma 2.2.

(3.4.a) 2^(k_1-1)*bar(P)=(bar(x_(k_1-1)),0,bar(z_(k_1-1))), 2^(k_2-1)*bar(Q)=(bar(u_(k_2-1)),0,bar(w_(k_2-1))).

- These two order-2 points differ <= (3.4), homogeneous coordinates.
- Thus E^p_(a,b) contains a subgroup isomorphic to Z/(2^k_1) × Z/(2^k_2): the cyclic subgroups generated by bar(P),bar(Q) have trivial intersection because their unique nonzero order-2 points differ.
- #E^p_(a,b)>=2^(k_1+k_2)=2^k; contradiction to Theorem 2.1 via (3.2) as before.

### Theorem 3.3.

[p. 6] Verification cost.
- On input x,z, compute x^2,z^2,b*z^2,x*z,a*x*z mod n (5 multiplications).
- x' from (2.3): subtract b*z^2 from x^2, then square (1 addition/subtraction, 1 multiplication).
- z' from (2.3): add x^2+a*x*z+b*z^2 (2 additions), multiply by x*z (1 multiplication), double twice to multiply by 4 (2 additions).
- Total per doubling: 7 multiplications and 5 additions mod n.
- k=(1/2)*log_2 n+O(1) <= (3.2); total k doublings also for type 2 because k_1+k_2=k.
- Hence (7/2)*log_2 n+O(1) multiplications, (5/2)*log_2 n+O(1) additions, and one gcd computation with n and a natural number <n^7 as stated. [note: the paper gives the gcd count and bound in the theorem, without separately detailing the combined gcd operand in the proof.]

[p. 6] Existence.
- For odd n in the stated range there is a unique power 2^k with 2sqrt(n)<2^k<4sqrt(n), so some integer m satisfies

(3.5) n+1-2sqrt(n)<m<n+1+2sqrt(n), m ≡ 0 (mod 2^k).

- If n prime, an elliptic curve E^n_(a,b) of order m exists <= Theorem 2.2, (3.5).
- If some P has o(P)=2^k, Lemma 2.2 gives Theorem 3.1's conditions: type 1 certificate.
- If there are P,Q and positive integers k_1,k_2 with k_1+k_2=k, o(P)=2^k_1, o(Q)=2^k_2, and 2^(k_1-1)*P!=2^(k_2-1)*Q, Lemma 2.2 and homogeneous coordinates give Theorem 3.2's conditions: type 2 certificate.
- At least one alternative holds <= 2^k|m and Theorem 2.3.

## Computations

[p. 1–3, 6–7] No numerical experiments, computed tables, search ranges or run times are reported. The paper gives theoretical verification-operation counts (Section 1, Theorem 3.3, Remarks 1–3), not a procedure or complexity bound for finding the certificates.

## Remarks

[p. 1–2] Open questions about earlier certificates: infinitely many Fermat primes is unknown (conjecturally false); infinitely many Mersenne primes conjectured; infinitely many primes with O(log p) Pratt certificate length conjecturally exist but not known. Universal existence of Goldwasser–Kilian certificates was conjectural in the paper.

[p. 2–3] Lower bounds and open questions (Section 1).
- Some c_1>0 and infinitely many primes p (e.g. all p≡3 mod 4) require at least c_1*log^3 p multiplications mod p for the Miller ERH-conditional certificate.
- If a high power of 2 divides p-1, it is conceivable that a strong pseudoprime test uses only O(loglog p) multiplications mod p, the stated absolute minimum; hence for all primes p Miller's certificate length is at least c_2*log^2 p*loglog p. Author guesses the universal lower bound is of order log^3 p.
- Goldwasser–Kilian: iteration replaces p by prime q≈p/2, or in variants q≈p/m with m=O(log^c_3 p) for some c_3. In the first version length >=c_4*log^2 p modular multiplications with moduli >=sqrt(p); in the latter >=c_5*log^2 p/loglog p multiplications.
- For some c_6>0 a Pratt certificate always has length >=c_6*log p multiplications mod p; existence of infinitely many primes whose Pratt certificates do not have length O(log p) is unproved.
- Linnik's theorem gives c_7>0 and infinitely many primes p such that p-1 has >=c_7*log p/loglog p distinct prime factors. Verifying (1.1) might appear to take order log^2 p/loglog p multiplications mod p; Yao [14] reduces this to O((log p/loglog p)^2), and further reduction to O(log p) is not ruled out.
- Another approach: chains of primes p=q_0,q_1,...,q_t with q_(i+1)|q_i-1 for i=0,...,t-1 and q_t>p^δ. If for some fixed δ>0 there exist such chains with arbitrarily large t, infinitely many primes p have Pratt certificates not of length O(log p) multiplications with moduli between p^δ and p. Existence of such long chains is conjectured by the author.
- More specifically, heuristic conjecture: some c_9>0 and infinitely many primes p=q_0 admit a chain of length t>c_9*log p/loglog p with q_t>p^(1/2). This would give infinitely many primes requiring Pratt certificates of length >=c_9*log^2 p/loglog p modular multiplications with moduli >=p^(1/2). [omitted: heuristic argument for this chain-length conjecture, explicitly not presented, p. 3.]
- Possible optimality of Theorem 1 apart from factor 5/2: weak conjecture would assert some c_10>0 and infinitely many primes p such that every primality certificate for p uses >=c_10*log p multiplications mod p; strong version would assert this for all primes p. Author declines to conjecture either, lacking heuristic support and direct numerical evidence (cf. [11]). Modular multiplication is used as the length unit because its exact complexity is uncertain and it dominates known certificates.

### Remark 1.

[p. 6]
- With naive multiplication, Theorem 3.3's gcd operation costs time comparable to O(1) multiplications mod n; comparison with fast multiplication is less direct.
- gcd can be computed in O(log^2 n) bit operations by naive methods or O(log n*(loglog n)^2*logloglog n) bit operations using Schönhage [9].

### Remark 2.

[p. 7] Suppose p>3 prime and (b/p)=1.
- Choose c in Z/p with b=c^2, c!=0; put x-tilde=x/c.
- Homogeneity lets (2.3) be replaced by

(2.3)' x'=c^(-3)*(x^2-c^2*z^2)^2=c*(x-tilde^2-z^2)^2,
       z'=4*c^(-3)*x*z*(x^2+a*x*z+c^2*z^2)=4*x-tilde*z*(x-tilde^2+a*c^(-1)*x-tilde*z+z^2).

- Consider (cf. [7],[2])

(3.6) u'=(u^2-v^2)^2, v'=4*u*v*(u^2+a*c^(-1)*u*v+v^2).

- Iterate (2.3)' i times on (x,z) to get (x_i,z_i), and (3.6) i times on (u,v) to get (u_i,v_i). If u=x-tilde, v=z, then u_i=x_i/c, v_i=z_i.
- Thus (3.6) may replace (2.3) or (2.3)' in Theorems 3.1–3.2.
- Montgomery [7]: compute u-v, (u-v)^2, u+v, (u+v)^2, (u-v)^2*(u+v)^2; the last equals u' (3 multiplications, 2 additions).
- 4*u*v=(u+v)^2-(u-v)^2, and u^2+a*c^(-1)*u*v+v^2=(u+v)^2+((a*c^(-1)-2)/4)*4*u*v.
- Given precomputed (a*c^(-1)-2)/4 mod n, obtain v' in 2 more multiplications and 2 more additions.
- Total per doubling: 5 multiplications and 4 additions mod p.
- For prime n>34 satisfying Theorem 3.1 or 3.2 with (b/n)=1, verification length (5/2+o(1))*log_2 n multiplications mod n.

### Remark 3.

[p. 7] Every prime n>34 has a type 1 or type 2 certificate with (b/n)=1, hence by Remark 2 a certificate of length (5/2+o(1))*log_2 n multiplications mod n.
- Let m be as in (3.5); then 8|m <= n>34 and (3.2).
- E^n_(a,b) of order m has a point P of order 4 <= Theorem 2.3 and 8|m.
- Write 2P=(α,0,1); substitute x -> x+α in (2.2) to assume 2P=(0,0,1).
- If (s,t,1) is on E^n_(a,b) and 2(s,t,1)=(u,v,1), then u=(s^2-b)^2/(4t^2) <= (2.2),(2.3).
- Apply to P=(s,t,1): u=0, hence s^2-b ≡ 0 (mod n), so (b/n)=1 <= nonsingularity.
- Use this curve in the existence argument of Theorem 3.3 and apply Remark 2 => Theorem 1 for primes >34; finitely many smaller primes do not affect the asymptotic count.

### Remark 4.

[p. 7–8] Every prime n>34 has both a type 1 and a type 2 certificate.
- Schoof [10], Proposition 2.2 and Theorems 4.6,4.9 imply that Theorem 2.2 remains valid with either extra condition: E^n_(a,b) does not contain Z/2 × Z/2, or E^n_(a,b) contains Z/2 × Z/2.
- Use (3.5), 2^k|m, 8|m and Theorem 2.3 as in Theorem 3.3: the first extra condition yields type 1; the second yields type 2 (one may choose independent cyclic subgroups of orders whose product is 2^k).
- Schoof's Theorem 4.9 is applied to 2-torsion despite its stated restriction to u-torsion with odd u; its proof works for all u over a prime field, according to the author.

## Cites

[p. 8]
- [1] Bach 1985: explicit Miller ERH bounds c_0=2, p_0=13.
- [2] Chudnovsky & Chudnovsky 1985: related formal-group primality/factorization transformations, (3.6).
- [3] Deuring 1941: precursor of Waterhouse's result underlying Theorem 2.2.
- [4] Goldwasser & Kilian 1986: elliptic-curve primality certificates, existence and complexity comparison, Hasse–Weil contradiction.
- [6] Miller 1976: ERH-conditional strong pseudoprime criterion.
- [7] Montgomery 1987: transformation (3.6) and 5-multiplication, 4-addition doubling.
- [8] Pratt 1975: NP primality certificates via (1.1), O(log p) primes in the recursion.
- [9] Schönhage 1971: fast gcd complexity (Remark 1).
- [10] Schoof, to appear (as cited): background for Theorem 2.2 and Proposition 2.2, Theorems 4.6,4.9 for Remark 4.
- [11] Shanks 1985: context for numerical evidence on lower bounds for primality-proof lengths.
- [12] Tate 1974: elliptic-curve group structure, Theorem 2.3.
- [13] Waterhouse 1969: curve existence with prescribed order, Theorem 2.2.
- [14] Yao 1976: simultaneous evaluation of powers for Pratt certificate complexity.
