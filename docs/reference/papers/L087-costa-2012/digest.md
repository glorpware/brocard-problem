L087 | pp 1-24 of 24 | done

# A search for Wilson primes

## Results

[p. 1] Wilson's theorem: (p-1)! ≡ -1 (mod p) for prime p. A Wilson prime has w_p=0, equivalently (p-1)! ≡ -1 (mod p^2). The search finds only 5, 13, 563 for p<2*10^13.

**Theorem 1.** The Wilson quotients w_p for 2<=p<=N may be computed in time N log^(3+ε) N.

[p. 2] **Theorem 2.** Let M<N and assume N-M>sqrt(N) log N loglog N. The Wilson quotients w_p for M<p<=N may be computed in time M log^(2+ε) M + (N-M+sqrt(N)) log^(3+ε) N and space O(N-M).

[p. 6] **Proposition 3.** Primes p<=N may be enumerated in time O(N log^2 N loglog N) and space O(N log N loglog N).

**Proposition 4.** Primes M<p<=N may be enumerated in time O((N-M+sqrt(N)) log^2 N loglog N) and space O((N-M+sqrt(N)) log N loglog N).

[p. 8] **Proposition 5.** Let S>0 be an integer with at most B bits. Then N! mod S may be computed in time N log^(2+ε) N and space O(B+sqrt(N) log N loglog N).

[p. 13] **Proposition 6.** Let C=(1/p) sum_(j=1..e-1) [(1-ω^j)^p-(1-ω^j)] ∈ Z_p. Then (p-1)!/(f!)^e ≡ -Γ_p(1/e)^e (1+pC) (mod p^2).

[p. 15] **Proposition 7.** S(χ)^e ∈ K. Regarding K as embedded in Q_p via ζ_e -> ω, we have -Γ_p(1/e)^e = (-S(χ))^e/p.

**Proposition 8.** (S(χ)^e) = prod_(1<=c<e, gcd(c,e)=1) σ_(c^(-1))(P)^c (equality of ideals).

**Proposition 9.** Suppose P is principal, with generator θ. Let β=prod_(1<=c<e, gcd(c,e)=1) σ_(c^(-1))(θ)^c ∈ O_K. Then S(χ)^e=ζ_e^i β for some 0<=i<e.

[p. 15-16] **Theorem 10.** Let p ≡ 1 (mod e), where e is even. Assume K=Q(ζ_e) has class number 1. Given as input:
- a primitive e-th root of unity in F_p^*, represented by an integer 1<=ω_0<p;
- a generator θ of P=(p,ζ_e-ω_0), represented as θ=g(ζ_e) for g ∈ Z[x] of degree <φ(e);
- f! mod p^2;

then (p-1)! mod p^2 may be computed using O(e^2+e log p) arithmetic operations on integers with O(log p) bits.

## Notation

[p. 1-2] w_p is the residue of ((p-1)!+1)/p modulo p in -p/2<=w_p<p/2. π(x)=#{p<=x : p prime}; X^ε means X^o(1) as X->inf. Time counts steps on a multitape Turing machine [27] unless specified otherwise. log_2 is base 2.

[p. 7-11] U_(i,j): successive disjoint integer intervals forming a binary partition; A_(i,j)=prod_(k ∈ U_(i,j)) k; S_(i,j)=prod_(p ∈ U_(i,j), p prime) p^2; W_(i,j): factorial of the left endpoint (floored), reduced modulo S_(i,j). Stage 1 computes the initial factorial mod the product of prime squares; Stage 2 distributes the remaining factors through the trees.

[p. 11-15] e even divisor of p-1, f=(p-1)/e. Stage 3 recovers (p-1)! mod p^2 from f! mod p^2. ω primitive e-th root in Z_p; Γ_p: Z_p -> Z_p^* the p-adic gamma function. ζ_e primitive e-th root in K=Q(ζ_e); O_K=Z[ζ_e]; ω_0 ∈ Z congruent to ω mod p; P=(p,ζ_e-ω_0), degree-one prime above p, O_K/P ≅ F_p. χ:F_p^* -> K^* is the (-f)-th power of the Teichmüller character: χ(u) ≡ u^(-f) (mod P). ζ_p primitive p-th root; S(χ)=sum_(j=1..p-1) χ(j)ζ_p^j ∈ K(ζ_p). For c ∈ (Z/eZ)^*, σ_c:ζ_e -> ζ_e^c; c^(-1) is inverse mod e. N(X)=field norm, N(P)=ideal norm. φ(e)=Euler totient; φ_e(x)=cyclotomic polynomial.

## Proofs

### [p. 7-8] Theorem 1

- (T1.a) Enumerate primes p<=N in time N log^(2+ε) N <= Proposition 3.
- d=ceil(log_2 N); for 0<=i<=d, 0<=j<2^i, U_(i,j)={k ∈ Z : jN/2^i<k<=(j+1)N/2^i}. Each level partitions 0<k<=N; U_(i,j)=U_(i+1,2j) disjoint union U_(i+1,2j+1) for i<d; |U_(d,j)|=0 or 1.
- A_(i,j)=A_(i+1,2j) A_(i+1,2j+1), O(2^(-i) N log N) bits; A_(d,j)=1 if empty, k if singleton {k}.
- Compute A bottom-up by product tree [5]: time per level 2^i(2^(-i)N log N) log^(1+ε) N=N log^(2+ε) N; over d levels N log^(3+ε) N.
- Similarly compute S by product tree in time N log^(3+ε) N (actually N log^(2+ε) N <= sum_(p<=N) log p=O(N)).
- (T1.b) W_(i,j) ≡ prod_(0<=r<j) A_(i,r) ≡ floor(jN/2^i)! (mod S_(i,j)).
- W_(0,0)=1; descend tree using:
(2) W_(i+1,2j) ≡ W_(i,j) (mod S_(i+1,2j)).
(3) W_(i+1,2j+1) ≡ W_(i,j) A_(i+1,2j) (mod S_(i+1,2j+1)).
- All W cost N log^(3+ε) N <= same per-level size bounds as A,S.
- For p<=N, j=ceil(2^d p/N)-1: U_(d,j)={p}, S_(d,j)=p^2 and W_(d,j)=(p-1)! mod p^2. Read off w_p.

### [p. 10-11] Theorem 2

- L=N-M; enumerate primes via Proposition 4 on subintervals of length K=floor(L/(log N loglog N)).
- Sieve space O((K+sqrt(N)) log N loglog N)=O(L+sqrt(N) log N loglog N)=O(L).
- Storage of primes O((π(N)-π(M)) log N)=O(L) <= π(N)-π(M)=O(L/log L) [19, Thm. 6.6], L>sqrt(N) log N loglog N.
- Enumeration time L log^(2+ε) N + (L/K)sqrt(N) log^(2+ε) N = L log^(2+ε) N + sqrt(N) log^(3+ε) N.
- S=S_(0,0)=prod_(M<p<=N) p^2 has B=O(L) bits; product tree time L log^(2+ε) N, space O(L).
- Stage 1: compute M! mod S by Proposition 5, time M log^(2+ε) M, space O(L+sqrt(N) log N loglog N)=O(L). (Full product tree for M! instead costs M log^(3+ε) M because log M!=Θ(M log M), p. 8.)
- Stage 2: d=ceil(log_2 L); U_(i,j)={k ∈ Z : M+jL/2^i<k<=M+(j+1)L/2^i} for 0<=i<=d, 0<=j<2^i; A,S as above.
- W_(i,j)=M! prod_(0<=r<j) A_(i,r) mod S_(i,j)=floor(M+jL/2^i)! mod S_(i,j).
- Begin W_(0,0)=M! mod S_(0,0). Descend by (2),(3), overwrite W_(i,j) by its two children. W at each level occupies O(L).
- Top ℓ=floor(2 log_2 log N) levels: recompute A,S when needed, discarding lower-level intermediate values ([35, Lemma 2.1]). For (3), paper says compute A_(i+1,2j+1) only mod S_(i+1,2j+1) by reduction during product tree. [note: p. 11 names right-child A, whereas (3) uses left-child A_(i+1,2j).]
- Top levels cost L log^(3+ε) N each (extra log N from recomputation); total L log^(3+ε) N loglog N=L log^(3+ε) N.
- At level ℓ, for each j build whole subtrees beneath A_(ℓ,j), S_(ℓ,j); space O(log(A_(ℓ,j)) log N)=O(2^(-ℓ)L log^2 N)=O(L). Lower levels time L log^(2+ε) N per level, total L log^(3+ε) N.
- Extract w_p from W_(d,j) as in Theorem 1; add enumeration, Stage 1 and Stage 2 costs.

### [p. 5-6] Arithmetic and sieve preliminaries

- (2.a) N-bit integer multiplication, and division X/Y (Y>0) with Q=floor(X/Y), R=X mod Y, take time N log^(1+ε) N and space O(N) <= FFT [31,15], division [5].
- RAM sieve of Eratosthenes: precompute q<=sqrt(N) prime, initialize bit array length N-M and strike multiples. Unit-time access and O(log N)-bit operations: sum_(q<=sqrt(N), q prime) ceil((N-M)/q) <= sum_q ((N-M)/q+1) = O((N-M) loglog N+sqrt(N)) <= Mertens. Not this bound on Turing model; use merge sort [11,32].

### [p. 6] Proposition 3

- Enumerate primes q<=sqrt(N) by trial division: O(sqrt(N)) candidates, O(N^(1/4)) tests each, time N^(3/4+ε).
- Generate multiples of each q up to N: d=sum_(q<=sqrt(N), q prime) floor(N/q)=O(N loglog N).
- Successive multiple by one O(log N)-bit addition; list generation time and space O(d log N).
- Merge sort list: time O(d log d log N)=O(N log^2 N loglog N), space O(d log N)=O(N log N loglog N).
- Complement in 1<=x<=N in one pass, O(d log N). [note: as printed, striking all multiples includes q itself and the complement includes 1; the source does not state the usual exceptions.]

### [p. 6-7] Proposition 4

- Generate q<=sqrt(N) by Proposition 3, time O(sqrt(N) log^2 N loglog N), space O(sqrt(N) log N loglog N).
- For each q generate multiples in M<x<=N starting at q ceil((M+1)/q), naive arithmetic O(log^2 N) per q, total O(sqrt(N) log^2 N).
- d<=sum_(q<=sqrt(N), q prime) ceil((N-M)/q)<=sum_q ((N-M)/q+1)=O((N-M) loglog N+sqrt(N))=O((N-M+sqrt(N)) loglog N).
- Sort and complement as Proposition 3.

### [p. 8-10] Proposition 5

- N!=prod_(j=1..r) p_j^(e_j). Legendre:
(4) e_j=floor(N/p_j)+floor(N/p_j^2)+...+floor(N/p_j^floor(log N/log p_j)) <= N/(p_j-1).
- d=ceil(log_2(N+1)), N<2^d; binary e_j=sum_(i=0..d-1) 2^i f_(i,j), f_(i,j) ∈ {0,1}.
(5) N!=A_0 A_1^2 A_2^4 ... A_(d-1)^(2^(d-1)), A_i=prod_(j=1..r) p_j^(f_(i,j)).
- p_j-1>2^(-i)N => e_j<2^i => f_(i,j)=0 <= (4); hence A_i=prod_(p_j<=2^(-i)N+1) p_j^(f_(i,j)), log A_i<=sum_(p<=2^(-i)N+1) log p=O(2^(-i)N).
- Claim: A_i mod S costs (2^(-i)N+sqrt(N)) log^(2+ε) N time, O(B+sqrt(N) log N loglog N) space.
- Partition 1<k<=2^(-i)N+1 into T_1,...,T_m of length L=floor(max(sqrt(N),B/(log N loglog N))) except possibly last.
- Enumerate primes of each T_r by Proposition 4: space O((L+sqrt(N)) log N loglog N)=O(B+sqrt(N) log N loglog N). Full intervals cost (L+sqrt(N)) log^(2+ε) N=L log^(2+ε) N each; at most 2^(-i)N/L intervals; last length <=2^(-i)N. Total (2^(-i)N+sqrt(N)) log^(2+ε) N.
- Compute f_(i,j) via (4): each prime costs (log N/log p) log^(1+ε) N=log^(2+ε) N; total π(2^(-i)N) log^(2+ε) N=2^(-i)N log^(2+ε) N (as written).
- Buffer primes with f_(i,j)=1. At B bits (B/log N primes), or after last interval, multiply via product tree, clear buffer and multiply into A_i mod S. Space O(B). Assume B=O(log N!)=O(N log N). Time product trees (log A_i) log^(2+ε) B=2^(-i)N log^(2+ε) N; modular multiplications floor((log A_i)/B) B log^(1+ε) B=2^(-i)N log^(1+ε) N.
- C_i=A_i A_(i+1)^2 ... A_(d-1)^(2^(d-1-i)), 0<=i<=d-1; C_(d-1) ≡ A_(d-1) (mod S), C_i ≡ A_i C_(i+1)^2 (mod S) for 0<=i<=d-2.
- Compute A_(d-1), C_(d-1), A_(d-2), C_(d-2),...,A_0,C_0 mod S. C_0 ≡ N! (mod S) <= (5).
- log C_i=O(2^(-i)N+2(2^(-i-1)N)+...+2^(d-1-i)(2^(-d+1)N))=O(2^(-i)N log N); hence C_i costs 2^(-i)N log^(2+ε) N to compute.
- For integers X,Y of <=M bits, XY mod S from X mod S and Y mod S costs M log^(1+ε) M: no modular reduction if XY<S, otherwise one reduction bounded by constant times full multiplication. Space O(B), discarding previous A_i,C_i.
- Sum over i: N log^(2+ε) N; space as claimed.

### [p. 12-14] Proposition 6

All congruences in this proof mod p^2 unless marked mod p. Adapted from [4, Thm. 9.3.1].
- M=p^2-(p^2-1)/e=p^2-f(p+1), M ≡ 1/e (mod p^2), 1<=M<p^2.
- Γ_p(1/e) ≡ Γ_p(M) ≡ -prod_(1<=j<M,p∤j) j <= gamma definition and properties [22, Ch. 14].
- Γ_p(1/e) ≡ -(prod_(k=0..ceil(M/p)-1) prod_(r=1..p-1)(kp+r)) / (prod_(j=M..ceil(M/p)p-1) j).
- ceil(M/p)=p-f+floor(f/p)=p-f. Therefore
  Γ_p(1/e) ≡ -(prod_(k=0..p-f-1) prod_(r=1..p-1)(kp+r))/(prod_(j=p^2-fp-f..p^2-fp-1) j).
- For k ∈ Z, prod_(r=1..p-1)(kp+r)/(p-1)! ≡ prod_r(1+kp/r) ≡ 1+kp sum_(r=1..p-1) 1/r ≡ 1.
- Thus prod_(k=0..p-f-1) prod_(r=1..p-1)(kp+r) ≡ ((p-1)!)^(p-f).
- Denominator ≡ prod_(j=-fp-f..-fp-1) j = (-1)^f prod_(r=1..f)(r+fp).
- (6.a) prod_(r=1..f)(r+fp)/f! ≡ prod_(r=1..f)(1+fp/r) ≡ 1+fp sum_(r=1..f) 1/r.
- For 1<=j<=e-1, ((1-ω^j)^p-(1-ω^j))/p = (1/p)sum_(k=1..p-1) binom(p,k)(-ω^j)^k = sum_k [(p-1)(p-2)...(p-k+1)/(k(k-1)...1)](-ω^j)^k ≡ -sum_k ω^(jk)/k (mod p).
- C ≡ -sum_(k=1..p-1) (1/k) sum_(j=1..e-1) (ω^k)^j (mod p).
- Inner sum=-1+e if e|k, -1 otherwise.
- (6.b) C ≡ -sum_(k=1..p-1) 1/k - e sum_(r=1..f) 1/(er) ≡ -sum_(r=1..f) 1/r (mod p). [note: p. 14 prints minus on first sum, although expansion of the preceding line gives plus; the full sum vanishes mod p.]
- Γ_p(1/e) ≡ -((p-1)!)^(p-f) (-1)^f/(f!(1-fpC)) <= (6.a),(6.b).
- ((p-1)!)^p ≡ -1 <= Wilson.
- Γ_p(1/e)^e ≡ ((p-1)!)^(-ef)/((f!)^e(1-fpC)^e) ≡ ((p-1)!)^(-p+1)/((f!)^e(1-efpC)) ≡ -(p-1)!/((f!)^e(1+pC)) <= ef=p-1, e even. Rearrange.

### [p. 15] Proposition 7

- S(χ)^e ∈ K <= [22, Ch. 1, Thm. 1.3(i)].
- Apply Gross–Koblitz [22, Ch. 15, Thm. 4.3] with r=1, q=p, a=p-1-f, raise to e-th powers: -Γ_p(1/e)^e=(-S(χ))^e/p.

### [p. 15] Proposition 8

- Raise both sides of Stickelberger factorization [22, Ch. 1, Thm. 2.2] to power e.

### [p. 15] Proposition 9

- S(χ)^e and β differ by unit of O_K <= Proposition 8.
- σ_(-1)(β)=prod_c σ_(-c^(-1))(θ)^c=prod_c σ_(c^(-1))(θ)^(e-c), c ranging over 1<=c<e coprime to e.
- β σ_(-1)(β)=prod_c σ_(c^(-1))(θ)^e=N_(K/Q)(θ)^e=N(P)^e=p^e.
- Every complex embedding of β has absolute value p^(e/2); S(χ)^e likewise [22, p. 4]. Thus S(χ)^e/β is a unit with absolute value 1 in every embedding, hence root of unity [36, Lemma 1.6]. Since e even, all roots of unity of K are powers of ζ_e.

### [p. 16] Theorem 10

- Arithmetic operation = addition or multiplication modulo p, p^2 or p^3.
- Lift ω_1=ω_0^(p^2) mod p^3=ω mod p^3: O(log p) operations.
- Tabulate ω_1^i for 0<=i<e: O(e); compute C by Proposition 6: O(e log p).
- (10.a) γ=image of β/p in Z_p = (1/p) prod_(1<=c<e,gcd(c,e)=1) g(ω^(c^(-1)))^c. Compute γ mod p^2 with O(e^2) operations.
- (10.b) ω^(-i)(p-1)! ≡ (-f!)^e γ (1+pC) (mod p^2) for some 0<=i<e <= Propositions 6,7,8,9. O(log e) further operations.
- Compare mod p with tabulated powers of ω to find i <= (p-1)! ≡ -1 (mod p).
- Big-O estimates only indicate practical scaling (finitely many admissible e). Finding θ is the bottleneck, not included in bound. For ω_0 select random 1<=x<=p-1; x^f mod p has order e with probability φ(e)/e>=1/e. Test order with at most e operations in Z/pZ; repeat.

## Computations

### [p. 3-5] Other identities and computational context

- Beeger [2]: w_p ≡ B_(p-1)-(p-1)/p (mod p), B_k Bernoulli number.
(1) (p-1)! ≡ (-1)^((p-1)/2) (((p-1)/2)!)^2 (2^p-1) (mod p^2) [3,26].
- If p ≡ 1 (mod 4), p=a^2+b^2 with a ≡ 1 (mod 4), then binom((p-1)/2,(p-1)/4) ≡ (1+(2^(p-1)-1)/2)(2a-p/(2a)) (mod p^2) [8]. With (1), compute only ((p-1)/4)!; analogous e=6 identities [10].
- [10] computes N! mod p^2 in N+O(N^(2/3)) additions and O(N^(2/3)) multiplications. Strassen-type single quotient algorithm time p^(1/2+ε), improved by factor log p [6], still exponential in log p. Unpublished Carlisle–Crandall–Rodenkirch method computes prime exponents of N!, then multiplies prime powers mod p^2, O(N/log N) multiplications.
- Heuristic [14]: uniform w_p mod p => probability 1/p of Wilson prime, expected count below X=sum_(p<X)1/p=loglog X+c+o(1), c=0.2615... Mertens constant. Suggests infinitely many, very rare.

### [p. 2, 11-12] Time-space and factorial-length tradeoff

- PNT π(x)~x/log x => Theorem 1 time essentially log^4 p per prime on average, no improvement for single w_p.
- Stage 2 of Theorem 2 likewise essentially log^4 p per prime. Stage 1 average time p/(N-M) log^3 p; not polynomial in log p at fixed RAM. Choose successive intervals as large as RAM permits.
- Even e with class number 1 [36, Ch. 11]: 2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,48,50,54,60,66,70,84,90.
- Assign each p to largest listed e dividing p-1. For T set of assigned primes in M<p<=N, modified Stage 1 computes floor(M/e)! mod prod_(p ∈ T) p^2 by Proposition 5; modified Stage 2 produces f! mod p^2 for each; Stage 3 recovers full factorial.
- For fixed RAM, Stage 1 should dominate as N grows; expected linear factor e savings there. Stage 2 remains significant for larger e; prime density decreases nonlinearly with e; widen interval to keep number of primes roughly constant. Stage 3 cost grows with e; no theoretical bound given, only a few percent of total in search.
- Assume linear speedup e and ignore Stage 3. Let S permissible e, Q_S=LCM(S), b_S(k)=max{e ∈ S:k ≡ 1 (mod e)} for k ∈ (Z/Q_SZ)^*. Expected relative cost R_S=(1/φ(Q_S)) sum_(k ∈ (Z/Q_SZ)^*) 1/b_S(k).
- S={2}: Q_S=2, R_S=1/2. S={2,4,6}: Q_S=12, R_S=(1/6+1/4+1/6+1/2)/4=13/48; gain factor 24/13≈1.85 over e=2.
- Full S: Q_S=6983776800=2^5*3^3*5^2*7*11*13*17*19; brute force R_S=22695187978681/201921527808000≈0.112, gain ≈2.41 over [10].

### [p. 16-17] Theorem 10 example

- p=3333331, e=18, f=185185, ω_0=1819843.
- ω ≡ 1819843+1422487p+90367p^2 (mod p^3); C ≡ 418399 (mod p) from Proposition 6.
- Generator θ=g(ζ_e), g(x)=-5x^5-10x^4+7x^3+3x^2+10x-4.
- γ=(1/p)g(ω)g(ω^11)^5g(ω^13)^7g(ω^5)^11g(ω^7)^13g(ω^17)^17 ≡ 1628187+503367p (mod p^2).
- f! ≡ 461190+275007p (mod p^2).
- ω^(-i)(p-1)! ≡ (-f!)^e γ(1+pC) ≡ 1780730+2171988p (mod p^2).
- ω_0^3 ≡ -1780730 (mod p) as printed; i=3, (p-1)! ≡ 3333330+27003p (mod p^2); w_p=27004. [note: the printed comparison is retained; the root to compare with the residue in (10.b) is ω^(-i).]

### [p. 17-19] Algorithm 1: Heuristic cyclotomic GCD

Input X,Y ∈ O_K, precomputed S of small norm elements; output generator of (X,Y). In application X=p, Y=ζ_e-ω_0, output θ. Assumes class number 1 and that GCD is irreducible of large known norm p. Termination not proved. Lattice reduction [9] (Pari/GP [34]) slower in tests.

- While X != 0 and Y != 0:
  - If N(X)<N(Y), swap X,Y (line 2).
  - Q <- element of O_K near X/Y (3); Z <- X-QY (4).
  - If N(Z)<N(Y), X <- Z (5).
  - Else choose random U ∈ S (7); if U|Y, Y <- Y/U, otherwise X <- XU (8).
- If X=0 return Y, else return X (11).
- Use exact coefficients in basis 1,ζ_e,...,ζ_e^(d-1), d=φ(e)=[K:Q]. First signed 64-bit, ignoring overflows, check output divides both p and ζ_e-ω_0; restart on failure or timeout. After several failures use arbitrary precision; if terminates, output guaranteed correct in intended application; restart after timeout.
- Multiplication: naive polynomial product reduced mod φ_e(x). Division X/Y=X prod_(σ!=1) σ(Y)/N(Y), N(Y)=prod_σ σ(Y) ∈ Z. Automorphisms by cyclic coordinate permutation and reduction mod φ_e(x).
- Maintain double precision τ(V)=(τ_1(V),...,τ_(d/2)(V)), one of each pair of conjugate complex embeddings τ_i, conjugate(τ_i). Norm comparisons approximate using coordinates. For Q, approximate τ_i(X)/τ_i(Y), invert τ to approximate X/Y ∈ K tensor_Q R, round coordinates to nearest integers.
- N(X/Y-Q)<1 => norm descends; if fails, try nearby integer coordinates Q'. May be no such Q' (not norm-Euclidean, e.g. Q(ζ_32) [25]).
- S consists of elements with norm q, q smallest prime q≡1 (mod e): conjugates of generator of a prime ideal dividing q O_K. Since GCD norm p much larger than q, if U|Y then U∤X, division preserves GCD; otherwise multiplication of X by U preserves GCD. Heuristic: random perturbation makes UX/Y more uniformly distributed mod integer lattice; chance of good Q; no proof.
- Unit balancing: X=sum_(i=0..d-1)c_i ζ_e^i declared unbalanced if (1/d)sum_i |c_i|>10|N(X)|^(1/d). Constant 10 empirical, no theoretical justification. Large powers of units have norm 1 and large coefficients.
- L:O_K minus {0}->R^(d/2), a->(log|τ_i(a)|)_i. Dirichlet unit theorem: image of O_K^* full-rank lattice in hyperplane sum_(i=0..d/2-1)t_i=0. Vector (log|τ_i(X)|-(1/d)log|N(X)|)_i lies there.
- With precomputed unit generators (e.g. Pari), use real linear algebra to choose unit u whose log vector approximates the above vector; X <- u^(-1)X preserves GCD, |τ_i(u^(-1)X)| near |N(X)|^(1/d), so coefficients reasonably small (not guaranteed to pass threshold). [37] inspires balancing.

### [p. 2-3, 19-22] Search and validation

- All primes p<2*10^13 tested; no additional Wilson primes. Retain only |w_p|<=p/50000, ~0.004% of examined primes: 27039026 residues, 247 MB. All residues would require TB storage.
- Table 1 (p. 3): 10^6<p<2*10^13, |w_p|<=10. Pairs (p,w_p):
  (56151923,-1), (11774118061,-1), (14296621,2), (87467099,-2), (16556218163369,2), (8315831,3), (93559087,-3), (51802061,4), (258818504023,4), (1239053554603,-4), (1987272877,5), (4036677373,-5), (5609877309359,-6), (10746881,-7), (11892977,-7), (39198017,-7), (1767839071,8), (29085907,9), (67133912011,9), (42647052491,10), (935606702249,-10).
- Table 2 (p. 3): p<2*10^13, |w_p/p|<=1.5*10^(-11). Pairs:
  (5,0), (13,0), (563,0), (16556218163369,2), (5609877309359,-6), (14875476519749,-38), (15395725531427,46), (1239053554603,-4), (4663421363459,28), (7746014299613,47), (11273815078217,88), (7338481259891,-62), (17475368544847,154), (13561740531809,120), (9461354987597,94), (13707091918909,143), (935606702249,-10), (1108967825921,12), (2170161095393,25), (16690620863071,203), (2462223083147,-35), (17524177394317,256), (10865903332033,159), (16880979600449,253).
- C/OpenMP with GMP [17]; for operands around >10^7 bits use custom parallel NTT multiplication. Split integer into chunks of several words, polynomial over Z, reduce mod several 62-bit primes q, FFT multiplication mod q then CRT. Use 3-6 primes, length 2^k 3^ℓ, 0<=ℓ<=6, [18] optimized FFT arithmetic, [1] memory locality. Parallelize within integer arithmetic, not separate intervals per core: Stage 1 average time per prime inversely proportional to available RAM; with n separate intervals each gets 1/n RAM and runs at 1/n speed.
- Katana: two 1-GB operands; GMP 178s, peak RAM 9.1GB; custom 121s, 5.3GB; 8 cores 20s, same RAM (~6x speedup).
- Four months on six clusters, >1.1 million CPU hours. Table 3 (p. 21): cluster / architecture / cores and GHz / RAM GB / core-hours:
  Cardiac / AMD Barcelona / 16,2.3 / 32 / 465000;
  Bowery / Intel Nehalem / 12,2.67-3.07 / 48,96,256 / 263000;
  Union Square / Intel Xeon / 8,2.33 / 16,32 / 154000;
  Tensor / Intel Xeon / 8,3.0 / 16,24 / 145000;
  Katana / Intel Xeon / 12,2.8-3.06 / 24,96,144 / 123000;
  Vayu / Intel Nehalem / 8,2.93 / 24 / 13000.
- Table 4 (p. 21): Stage 1 464000, Stage 2 655000, Stage 3 44000 core-hours. Stage 1 not yet dominant overall; for e=2 with 32GB RAM dominates around p=5*10^12, threshold increases with e and RAM.
- Master server assigns e and interval M<p<N via HTTP; serialize intermediate state and resume because block computations exceed job scheduler time limits; changing cluster availability complicates load balancing.
- Check every proposed (p-1)! mod p^2 is -1 mod p; check (-f!)^e γ is e-th root of unity mod p, verifying GCD and factorial at least modulo p.
- Independent program [6], time p^(1/2+ε), identity (1), NTL [33], no Section 3 results. All 27039026 retained residues agree. Katana, Tensor and Condor idle UNSW machines; 440000 CPU hours.

## Remarks

[p. 4] The heuristic distribution is not a proof of infinitude. [p. 6] Turing-model sieve bound is not optimal. [p. 11-12] Theoretical savings of the shortened-factorial strategy hard to analyze; no bound for total Stage 3 cost. [p. 17-19] No termination proof for the heuristic cyclotomic GCD or perturbation argument; balancing test empirical. [p. 20] Future research: aggregate RAM via fast HPC interconnects so multiple nodes act as a single computational unit; unknown whether this improves Wilson prime search.

## Cites

[p. 22-24] Only references used by the retained mathematics, algorithms or computations (numbering of the paper).

- [1] Bailey 1990: FFT memory locality.
- [2] Beeger 1913: Bernoulli-number congruence for Wilson quotients.
- [3] Beeger 1920: congruence (1).
- [4] Berndt–Evans–Williams 1998: Thm. 9.3.1, proof of Proposition 6.
- [5] Bernstein 2008: division and product trees.
- [6] Bostan–Gaudry–Schost 2007: single-prime factorial algorithm and independent verification.
- [8] Chowla–Dwork–Evans 1986: binomial coefficient mod p^2.
- [9] Cohen 1993: lattice reduction for ideal generator problem.
- [10] Crandall–Dilcher–Pomerance 1997: shortened factorials e=4,6; addition-heavy algorithm.
- [11] Diem 2011: merge sort in Turing model.
- [14] Fröberg 1963: Wilson quotient distribution heuristic.
- [15] Fürer 2009: fast multiplication.
- [17] Granlund, GMP 5.0.5: multiprecision arithmetic.
- [18] Harvey 2012: fast NTT arithmetic.
- [19] Iwaniec–Kowalski 2004: Thm. 6.6, short-interval prime count.
- [22] Lang 1990: Ch. 14 p-adic gamma properties; Ch. 1 Thm. 1.3(i), Thm. 2.2, p. 4 Gauss sums; Ch. 15 Thm. 4.3 Gross–Koblitz.
- [25] Lenstra 1979/80: Q(ζ_32) not norm-Euclidean.
- [26] Mathews 1961: congruence (1) without proof.
- [27] Papadimitriou 1994: multitape Turing machine complexity.
- [31] Schönhage–Strassen 1971: FFT multiplication.
- [32] Schönhage–Grotefeld–Vetter 1994: sieve on tapes and factorial algorithm.
- [33] Shoup, NTL 5.5.2: polynomial arithmetic.
- [34] PARI Group, Pari/GP 2.3.5 (2010): ideal generators and units.
- [35] von zur Gathen–Shoup 1992: Lemma 2.1, space-saving tree strategy.
- [36] Washington 1997: Ch. 11 class-number-one cyclotomic fields, Lemma 1.6 root-of-unity criterion.
- [37] Wikström 2005: balancing elements in rings of integers.
