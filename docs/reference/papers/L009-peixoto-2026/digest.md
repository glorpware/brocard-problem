L009 | pp 1-29 of 29 | done

# The Brocard Problem: Structural Invariants, p-Adic Density, and the Generative Sieve

## Results

[p. 2] **Theorem 1.** For any prime p > 7, (p#)^2 < p!.

[p. 3–6] For m = x_0 + k p_n#, x_0 < p_n#, k in Z, satisfying n!+1=m^2, the fundamental root obeys (11). The factorization (22) gives k=0 or (23). For k != 0 the closed forms are (28), (33). The paper excludes k=0 for n>8, and subsequently claims exclusion for n>7; see the scope note in §2 below. Excluding all k>0 is proposed as sufficient for the conjecture, not proved.

[p. 7–9] For the nontrivial case n>1, k>=1, the paper obtains b,d in Z, d<0, b>0, and sqrt(p_n#+1)<=x_0<=p_n#-1, excluding x_0=1 for the latter bounds.

[p. 9–10] **Theorem 2.** The modular integer b must be divisible by 4. Consequently, b ≡ 0 (mod 4) and the minimum valid boundary is b >= 4. [note: the positivity boundary uses the earlier exclusion x_0=1; see §3.2.2.]

[p. 10] **§3.4.1 Corollary: The Ultimate Lower Bound for x_0.** sqrt(4p_n#+1)<=x_0<=p_n#-1.

[p. 11–14] **§4.1 Definition of Triangular Numbers.** For any integer y>=1, T_y is the sum of the first y positive integers, T_y=y(y+1)/2.
- The modular constraint is b=8T_y/(p_n#); b exists iff p_n# divides 8T_y (with the stated parameterization of the root).
- Prime partition: y=k_1 u, y+1=k_2 v, uv=p_n#, gcd(u,v)=1, k_1,k_2 positive integers, k_2 v-k_1 u=1. The corollaries are b=4k_1k_2, parity routing in §5.2.2, and 4k_1k_2=n!/(p_n#) with n-smooth scales for k=0.

[p. 14–17] The consecutive positive integers y,y+1 for k=0, or Y,Y+1 globally for any k>=0, must be n-smooth; 4Y(Y+1)=n!. Exactly one of the consecutive factors absorbs the 2-adic power 2^(n-s_2(n)-2).

[p. 18] **Theorem 3. (The Triangular Equivalence of Brown Numbers)** A pair of integers (n,m) represents a valid Brown number (satisfying n!+1=m^2) if and only if one-eighth of the factorial of n is strictly a triangular number. [note: as worded the RHS does not specify m; the preceding parameterization relates it to Y by m=2Y+1.]

[p. 19–20] For the even component E=2^(ν_2(n!)-2) k of the consecutive pair, (86) bounds the odd multiplier k. Algorithm 1 constructs E and U by complementary subsets of prime-power blocks and tests |E-U|=1; it has the stated exponential worst-case search cost O(2^π(n)).

[p. 26] The weak abc conjecture implies finitely many solutions of n!+1=m^2 (Overholt 1993, [4]); no unconditional classification follows.

[p. 27–28] **§7.6.1–2.** n!+3=m^2 has zero integer solutions for all n>=4; for n>=4, n!+4=m^2 reduces to n!/4+1=C^2 with m=2C, C in Z.

## Notation

[p. 2–3] n,m natural in (1). p prime; p_n# primorial, product of primes through p_n. For factorial calculations the paper uses p_n# for the product of primes <= n (e.g. p_4#=6), not consistently the primorial of the nth prime.
(2) p_n#=prod_(i=1..n) p_i=2*3*5*...*p_n.
ϑ(p)=log(p#), log natural (ln in source); m=x_0+k p_n#, x_0 fundamental residue in [1,p_n#-1], k integer cycle multiplier. b,d modular integers in (15),(18). ν_p valuation, s_2(n) sum of binary digits of n.

[p. 11–16] T_y triangular number, y local index x_0=2y+1 (y>=1). 𝒫={2,3,5,...,p_n}; 𝒫_A,𝒫_B its disjoint parts, u,v respective products, k_1,k_2 positive scales. 𝒫_n denotes the finite set of primes up to n. n-smooth: no prime factor >n. X,D,Z Pell variables in §5.3.1. P=p_n#/2, Y=y+kP global index, m=2Y+1.

[p. 18–24] N bit-length of n!, M(N) multiplication time, π(n) number of primes <=n. E even factor, U odd factor, E_base=2^(ν_2(n!)-2), k now odd subset multiplier (not cycle multiplier); V=ν_2(n!)-2. TotalOddCore product of all odd prime-power blocks. In (88) A,B denote the two sets of prime blocks, ν_i their exponents. O=E±1 odd neighbor; X its size, y=n smoothness bound, u=log X/log y (not the earlier primorial part), ρ Dickman-de Bruijn function, P(n) model probability, 𝔼 model expected count. In §7.6, A constant shift, C=m/2.

## Proofs

[p. 1–2] **§1. Brocard Problem; Theorem 1.**
- (1) n!+1=m^2. Known Brown pairs: (4,5),(5,11),(7,71).
- (3) 2 log(p#)<log(p!) <=> (p#)^2<p!.
- (1.a) log(p#)=ϑ(p)<1.02p for all p>0 <= explicit prime-number bounds as invoked in source.
- (4) log(p!)>p log p-p for all p>=1 <= integral lower bound.
- (5) 2(1.02p)<=p log p-p suffices by (1.a),(4).
- (6) 2.04p<=p log p-p => 3.04p<=p log p.
- (7) 3.04<=log p => p>=exp(3.04)≈20.9.
- Thus all primes p>=23 satisfy the inequality; directly check p=11,13,17,19.
- [note: the statement of the Chebyshev bound in (1.a) is taken as given; the paper does not identify a specific bound/theorem from its references. Theorem 1 is stated for prime p, not arbitrary integer n.]

[p. 3–5] **§2. Modular Reduction and Factorization of the Brocard Equation.**
- (8) (x_0+k p_n#)^2=n!+1 <= definition of m.
- If k=0 then x_0=m<p_n#, hence m^2<(p_n#)^2<n!<n!+1 for n>8, using the asserted primorial inequality. For the known solutions p_4#=6, p_5#=30, p_7#=210, and 5<6,11<30,71<210, so k=0.
- (9) (x_0+k p_n#)^2=n!+1.
- (10) (x_0+k p_n#)^2 ≡ x_0^2 ≡ n!+1 (mod p_n#).
- (11) x_0^2 ≡ 1 (mod p_n#) <= p_n# | n!.
- (12) (x_0+k p_n#)^2=x_0^2+2x_0 k p_n#+k^2(p_n#)^2.
- (13) (x_0+k p_n#)^2 ≡ x_0^2 (mod k).
- [p. 4] (14) x_0^2 ≡ n!+1 (mod k) <= (9),(13); k | n!+1-x_0^2.
- (15) x_0^2=b p_n#+1 => x_0=sqrt(b p_n#+1) <= (11).
- (16) b p_n#+1 ≡ n!+1 (mod k) <= (14),(15).
- (17) b p_n# ≡ n! (mod k).
- (18) b p_n#-n!=kd => b p_n#=n!+kd, d integer; p_n# | kd.
- (19) (b p_n#+1)+k^2(p_n#)^2+2k p_n# sqrt(b p_n#+1)=n!+1 <= (12),(15).
- (20) (n!+kd)+k^2(p_n#)^2+2k p_n# sqrt(n!+kd+1)=n! <= (18),(19).
- (21) kd+k^2(p_n#)^2+2k p_n# sqrt(n!+kd+1)=0.
- (22) k[d+k(p_n#)^2+2p_n# sqrt(n!+kd+1)]=0 <= factor k.
- [p. 5] Case k=0 or
- (23) d+k(p_n#)^2+2p_n# sqrt(n!+kd+1)=0 <= zero-product rule.
- The proposed sufficient step to classify the three solutions is to prove k=0 universally; the paper argues m^2<(p_n#)^2<n!<n!+1 for hypothetical n>7 in that case.
- [note: (13)–(18) use modulus k in the nonzero case; the k=0 case is separate. Page 3 refers to Theorem 2 for the primorial inequality, although the numbered Theorem 2 concerns b modulo 4. Page 5 extends the claimed exclusion from n>8 to n>7 without a separate argument at n=8; the cited Theorem 1 concerns primes p>7. No proof excluding k>0 is supplied.]

[p. 5–6] **§2.1. Isolating d (k != 0).**
- (24) 4(p_n#)^2(n!+kd+1)=(d+k(p_n#)^2)^2 <= isolate radical in (23), square.
- (25) 4(p_n#)^2 n!+4kd(p_n#)^2+4(p_n#)^2=d^2+2dk(p_n#)^2+k^2(p_n#)^4.
- (26) 4(p_n#)^2(n!+1)=d^2-2dk(p_n#)^2+k^2(p_n#)^4=(d-k(p_n#)^2)^2.
- [p. 6] (27) ±2p_n# sqrt(n!+1)=d-k(p_n#)^2.
- (28) d=k(p_n#)^2-2p_n# sqrt(n!+1) <= negative sign for the original zero-sum equation, with positive terms balanced by d<0.

[p. 6] **§2.2. Isolating b.**
- (29) p_n# b=n!+kd <= (18).
- (30) p_n# b=n!+k[k(p_n#)^2-2p_n# sqrt(n!+1)] <= (28).
- (31) p_n# b=n!+k^2(p_n#)^2-2k p_n# sqrt(n!+1).
- (32) b=n!/(p_n#)+k^2 p_n#-2k p_n# sqrt(n!+1)/(p_n#).
- (33) b=n!/(p_n#)+k^2 p_n#-2k sqrt(n!+1).

[p. 7] **§3.1. Integer nature (b,d in Z).**
- (34) p_n# b-n!=kd => d=(p_n# b-n!)/k.
- (35) d=(x_0^2-1-n!)/k <= (15).
- (36) d in Z <= (14).
- (37) b=n!/(p_n#)+k^2 p_n#-2k sqrt(n!+1) <= (33).
- (38) b in Z <= (11),(15). First two terms of (37) integral since p_n# | n!, so 2k sqrt(n!+1) is integral; k!=0 forces n!+1 a perfect square, as asserted in source.

[p. 7] **§3.2.1. d<0.**
- (39) d=-(k(p_n#)^2+2p_n# sqrt(n!+kd+1)) <= (23).
- For n>1 and k>=1 terms in parentheses positive.
- (40) d<0.

[p. 8] **§3.2.2. b>0.**
- (41) p_n# b+1=(sqrt(n!+1)-k p_n#)^2 <= (33).
- (42) x_0=sqrt(n!+1)-k p_n# <= m=x_0+k p_n#.
- (43) p_n# b+1=x_0^2 => b p_n#=x_0^2-1.
- The paper assumes 1<x_0<p_n#, hence x_0^2-1>0 and p_n#>0.
- (44) b>0.
- [note: the fundamental residue x_0=1 satisfies (11). Nontriviality of k does not itself exclude this residue in the preceding argument; the paper's positivity claim and later lower bounds use its exclusion.]

[p. 8–9] **§3.3. Refining bounds for x_0.**
- (45) 1<=b<=p_n#-2 (excluding x_0=1) <= prior bounds on b from x_0<=p_n#-1.
- (46) p_n#<=b p_n#<=p_n#(p_n#-2).
- (47) p_n#<=b p_n#<=(p_n#)^2-2p_n#.
- [p. 9] (48) p_n#<=x_0^2-1<=(p_n#)^2-2p_n# <= (43).
- (49) p_n#+1<=x_0^2<=(p_n#)^2-2p_n#+1.
- (50) p_n#+1<=x_0^2<=(p_n#-1)^2.
- (51) sqrt(p_n#+1)<=x_0<=p_n#-1 <= take positive roots.
- The paper contrasts this bound with x_0>p_n and observes sqrt(p_n#) grows exponentially relative to p_n. [note: the earlier bound x_0>p_n is asserted here without a separate derivation.]

[p. 9–10] **Theorem 2 (§3.4).**
- (52) x_0^2=b p_n#+1. For n>=2, 2 | p_n#, so x_0 is odd.
- (53) x_0^2=(2k+1)^2=4k(k+1)+1 (k here odd-index parameter).
- [p. 10] (54) x_0^2 ≡ 1 (mod 8) <= 2 | k(k+1).
- (55) 1 ≡ b p_n#+1 (mod 8) => b p_n# ≡ 0 (mod 8).
- ν_2(p_n#)=1 <= primorial square-free.
- (56) ν_2(b)>=3-ν_2(p_n#)=3-1=2.
- (57) b ≡ 0 (mod 4), hence b>=4 for positive b.

[p. 10] **§3.4.1 Corollary: The Ultimate Lower Bound for x_0.**
- (58) b p_n#>=4p_n# <= Theorem 2.
- (59) x_0^2-1>=4p_n# => x_0^2>=4p_n#+1.
- (60) sqrt(4p_n#+1)<=x_0<=p_n#-1 <= (59),(51).

[p. 11] **§4.1. Definition of Triangular Numbers.**
- (61) T_y=sum_(i=1..y) i=1+2+3+...+y, y integer >=1.
- (62) T_y=y(y+1)/2. Sequence starts 1,3,6,10,15,21.

[p. 11–12] **§4.2. Derivation of the Constraint b=8T_y/(p_n#).**
- (63) x_0=2y+1, y>=1 <= odd x_0, with x_0=1 excluded.
- (64) b p_n#=x_0^2-1.
- (65) b p_n#=(2y+1)^2-1.
- [p. 12] (66) b p_n#=(4y^2+4y+1)-1.
- (67) b p_n#=4y^2+4y=4y(y+1).
- (68) b p_n#=4(2T_y) <= (62).
- (69) b p_n#=8T_y.
- (70) b=8T_y/(p_n#); integrality iff p_n# | 8T_y.

[p. 12–13] **§5.1. Prime Partition Property.**
- (71) 4y(y+1) ≡ 0 (mod p_n#) <= (67).
- (72) gcd(y,y+1)=1 <= consecutive integers.
- Each prime q | p_n# must divide exactly one of y,y+1: odd q by (71), q=2 by parity, never both by (72).
- [p. 13] (73) 𝒫_A={q in 𝒫:q | y}.
- (74) 𝒫_B={q in 𝒫:q | (y+1)}.
- 𝒫_A∪𝒫_B=𝒫, 𝒫_A∩𝒫_B=∅. Define u=prod_(q in 𝒫_A) q, v=prod_(q in 𝒫_B) q. Then uv=p_n#, gcd(u,v)=1, u|y, v|(y+1).
- Write y=k_1 u, y+1=k_2 v, k_1,k_2 positive integers.
- (75) k_2 v-k_1 u=1 <= subtract.

[p. 13] **§5.2.1. Exact Formula for b.**
- (76) b p_n#=4y(y+1).
- (77) b p_n#=4(k_1 u)(k_2 v) => b p_n#=4k_1 k_2 (uv).
- (78) b=4k_1 k_2 <= uv=p_n#. Recovers divisibility by 4.

[p. 14] **§5.2.2. Parity Routing and The Fate of Prime 2.**
- Case A: 2 assigned to u, u even, v odd => k_2 v odd by (75) => k_2 odd.
- Case B: 2 assigned to v, v even, u odd => k_1 u odd by (75) => k_1 odd.

[p. 14] **§5.2.3. Smoothness Constraint for k=0.**
- k=0 => 4y(y+1)=n! <= m=x_0=2y+1.
- (79) 4k_1 k_2=n!/(p_n#) <= (77).
- Only prime factors q<=n occur in the RHS, so k_1,k_2 are n-smooth.

[p. 14–15] **§5.3. Smoothness Tension (k=0).**
- Both y,y+1 n-smooth <= 4y(y+1)=n!.
- Størmer [5]: for any fixed finite prime set 𝒫_n, finitely many consecutive 𝒫_n-smooth pairs, governed by finitely many Pell equations. Does not imply global finiteness here because 𝒫_n grows with n.
- [p. 15] (80) ν_2(n!)=n-s_2(n) <= Legendre [6].
- Exactly one of y,y+1 is even and absorbs the full 2-adic power after the factor 4: it must be a multiple of 2^(n-s_2(n)-2) <= (72),(80).
- This bottleneck is not an unconditional nonexistence proof. Overholt [4] gives finiteness under weak abc (see §7.5).

[p. 15–16] **§5.3.1. Explicit Example: Størmer's Pell Equation for n=5.**
- n=5,m=11,k=0; 5!=120,p_5#=2*3*5=30.
- (5.a) 4y(y+1)=5!=120 => y(y+1)=30 => y=5,y+1=6 (positive root).
- 𝒫={2,3,5}, 𝒫_A={5},u=5, 𝒫_B={2,3},v=6; k_1=k_2=1.
- [p. 16] (5.b) k_2 v-k_1 u=1(6)-1(5)=1.
- (5.c) X=2y+1 => X^2=4y(y+1)+1 => X^2-1=n!.
- Set D=p_n#, Z^2=n!/(p_n#). For n=5, X^2-30(120/30)=1 => X^2-30(4)=1 => X^2-30(2^2)=1.
- (5.d) X^2-30Z^2=1, fundamental solution (X,Z)=(11,2); m=X=11, giving (5,11).
- The paper claims that existence depends on n!/(p_n#) being a perfect square Z^2.
- [note: this Pell form with D=p_n# is illustrated only at n=5; the paper gives no reason that this fixed choice of D is the square-free part of n! generally. The claimed necessity for all solutions is not established by the example.]

[p. 16–17] **§6.1–2. Global Smoothness Constraint (k>=0).**
- x_0=2y+1, p_n#=2P, P=p_n#/2.
- (81) m=(2y+1)+k(2P) => m=2(y+kP)+1.
- Define Y=y+kP, m=2Y+1 odd for any integer k.
- [p. 17] (82) (2Y+1)^2-1=n! => 4Y^2+4Y=n!.
- (83) 4Y(Y+1)=n!.
- Y,Y+1 n-smooth and coprime by (83), hence the 2-adic constraint of §5.3 applies globally, not only to k=0.

[p. 17–18] **Theorem 3 (§7.1).**
- From (62),(83):
- (84) 4Y(Y+1)=n! => 4Y(Y+1)/8=n!/8 => Y(Y+1)/2=n!/8.
- (85) T_Y=n!/8.
- Conversely the same identities read backwards, with m=2Y+1 as in (81)–(83), give n!+1=m^2. [note: the paper describes bidirectionality without writing out the reverse separately; the correspondence uses the triangular index of the given root, and the positive odd-root parameterization.]

[p. 18–19] **§7.2–7.2.1. Complexity and Geometric Bounding of the Diophantine Multiplier.**
- (7.a) N=Θ(n log n) <= Stirling; traditional exact square test costs O(M(N)), FFT-based baseline O(n log^2 n) per candidate as stated, memory Θ(n log n) bits.
- Use (83),(80), Legendre valuations for each odd p<=n to form the odd core and the 2-adic base.
- (7.b) Y^2<n!/4 => Y<sqrt(n!)/2 <= (83), Y positive.
- E=2^(ν_2(n!)-2) k in {Y,Y+1}, k odd.
- (86) E<=Y+1 => 2^(ν_2(n!)-2) k<=sqrt(n!)/2+1 => k<=(sqrt(n!)/2+1)/2^(ν_2(n!)-2).
- Partition π(n)-1 odd prime blocks into two coprime factors with difference 1; enumerating all subsets gives the asserted worst-case time O(2^π(n)).
- [note: this is a subset-count bound; the paper does not separately account for the bit cost of constructing, multiplying and dividing the large integers. Table 1's sieve memory O(n) refers to prime-array storage, not a proved bound on total bit storage.]

[p. 19–20] **Algorithm 1. The True p-Adic Generative Sieve.**
- Generate primes <=n.
- E_base=2^(n-s_2(n)-2) <= (80).
- For each odd prime p<=n construct its exact prime-power block in n! by Legendre.
- Iterate every subset of odd blocks; k=product of subset.
- E=E_base*k, U=TotalOddCore/k.
- If |E-U|=1, return Y=min(E,U), m=2Y+1.
- The algorithm is justified by (83) and coprimality: each odd prime block belongs wholly to one factor; the even factor contains the indicated 2-adic power.

[p. 22–23] **§7.3. Multi-p-Adic Collapse and Strict Coprime Partition.**
- gcd(Y,Y+1)=1 => for each p<=n the paper says the entire valuation ν_p(n!) must be assigned to exactly one of Y,Y+1. Prime-power blocks are indivisible.
- [note: for p=2 the earlier formulas offset the valuation by 2, owing to the external factor 4 in (83). The blanket wording on p. 22 omits this offset.]
- Conjecture (unnumbered, p. 22): the block condition significantly reduces viable parameter space compared to ordinary smooth-number distributions; no quantitative proof supplied.

[p. 23] **§7.3.1. Logarithmic Relaxation and LLL Lattice Reduction.**
- E-U=±1 => E/U≈1.
- (87) log E-log U≈0.
- (88) sum_(i in A) ν_i log p_i - sum_(j in B) ν_j log p_j≈0 <= prime-power products.
- Maps to subset sum; general subset sum NP-hard. LLL [14] runs in polynomial time and yields approximations, not guaranteed exact solutions. Proposed heuristic filter; no removal of exponential exact worst-case bound.

[p. 23–25] **§7.3.2. Asymptotic Heuristics via the Dickman-de Bruijn Function (not a proof).**
- (7.c) E(E±1)=n!/4, O=E±1, O≈sqrt(n!/4)=sqrt(n!)/2.
- [p. 24] X=O,y=n; the paper models probability P(n) for a random integer near O to be n-smooth by ρ(u), u=log X/log y [9,10].
- (7.d) log O=(1/2)log(n!)-log 2≈(1/2)(n log n-n) <= Stirling (first equality written as in source after (7.c)).
- (7.e) u=[(1/2)(n log n-n)]/log n=n/2-n/(2 log n), hence u~n/2.
- (7.f) ρ(u)≈u^(-u), so P(n)≈ρ(n/2)≈(n/2)^(-n/2), the paper's super-exponential approximation.
- Assuming independent events across n as a heuristic:
- (7.g) 𝔼_(n>=8)≈sum_(n=8..inf) (n/2)^(-n/2).
- (7.h) P(8)≈4^(-4)=1/256≈0.0039.
- (7.i) P(9)≈4.5^(-4.5)≈0.0006.
- (7.j) 𝔼_(n>=8)≈0.0039+0.0006+...≪1; total quoted approximately 0.0045 (p. 25).
- [p. 25] The author explicitly regards this as weak deterministic evidence because independence of consecutive factorials is not established.
- [note: (7.d) changes an approximation to an equality; (7.i) numerical approximation is inconsistent with its displayed power. The model gives no uniform smooth-number estimate in the varying (X,y) regime, no justified probability law for the actual constrained neighbor, and no rigorous bound on the solution count. The reported numbers and approximations are retained.]

[p. 25] **§7.4. Ramanujan-Nagell Connection.**
- x^2+7=2^n has a pure power-of-2 constraint and parity/divisibility structure in Q(sqrt(-7)) [12].
- Compare (80),(83): one of Y,Y+1 absorbs the 2-adic sponge and the other is a product of odd n-smooth primes.
- The paper presents this as a shared arithmetic tension between high valuations and coprime factors, linking it to rarity/finiteness; no transfer theorem or proof of unconditional finiteness is given.

[p. 26] **§7.4.1. Connection to Erdős-Selfridge.**
- Erdős-Selfridge [13]: the product of two or more consecutive positive integers is never a perfect power (x^p, as written).
- n!/4 is not strictly a perfect power in the author's discussion, but contains many square factors; use the block partition and aim at its square-free core using the Diophantine methodology of [13]. This is explicitly only a structural analogy, not a developed argument.

[p. 26] **§7.5. Brocard's Problem as a Consequence of abc.**
- Overholt [4] (1993): weak abc implies that n!+1=m^2 has finitely many solutions.
- (83) expresses the coprime factors and prime concentration as a consecutive-pair model. No new abc bound is derived.

[p. 26–27] **§7.6. Generalization to n!+A=m^2.**
- For m=x_0+k p_n#, replace (11) by x_0^2 ≡ A (mod p_n#); proposed extension to finiteness bounds or smooth-pair contradictions for any fixed shift.

[p. 27] **§7.6.1. Bounding the Odd Shift Equation n!+3=m^2.**
- (7.k) n!+3=m^2 => x_0^2 ≡ 3 (mod p_n#) by reduction modulo the primorial.
- For n>=2, 2|p_n#, so x_0^2 ≡ 3 (mod 2), x_0 odd, m=x_0+k p_n# odd.
- (7.l) m^2 ≡ 1 (mod 8) <= odd square property (54).
- For n>=4, ν_2(n!)=n-s_2(n)>=3 => 8|n!.
- (7.m) 0+3 ≡ m^2 (mod 8) => m^2 ≡ 3 (mod 8).
- (7.l),(7.m) contradict => no integer solutions for n>=4.

[p. 28] **§7.6.2. Recursive Reduction of Even Square Shifts.**
- (89) n!+4=m^2.
- n>=4 => 4|n!.
- (90) 4(n!/4+1)=m^2.
- 4|m^2 => m=2C, C in Z.
- (91) n!/4+1=C^2 <= divide by 4.
- The paper treats this as scaling to a 2-adically depleted factorial core; no further classification for the shift +4.

## Computations

[p. 2] Theorem 1: direct computation for p=11,13,17,19 confirms (p#)^2<p!; no timing or detailed numerical values reported.

[p. 5,15–16] Known solutions and first-cycle comparison: (4,5),(5,11),(7,71), with primorials 6,30,210 respectively. Pell worked example at n=5 is detailed in §5.3.1, including (X,Z)=(11,2).

[p. 19] Table 1. Traditional search vs. True p-Adic Sieve (claims as reported).

| Metric | Traditional Force (n!+1=m^2) | True p-Adic Sieve (4Y(Y+1)=n!) |
| --- | --- | --- |
| Memory Space | Θ(n log n) bits | O(n) (prime array storage) |
| Search Paradigm | Continuous (Numerical) | Discrete (Combinatorial Partition) |
| Primary Operation | FFT Square Root Extraction | Prime Factor Subset Matching |
| Time Complexity | Polynomial: O(n log^2 n) | Exponential: O(2^π(n)) |

[p. 20–22] §7.2.2, listing (True p-Adic Generative Sieve): Python proof of concept for n=4,...,7, no timings. Uses math and itertools.combinations.
- get_primes(n): Eratosthenes sieve initialized True for n+1 entries. For p=2,...,floor(n^0.5), if sieve[p], mark p*p,p*p+p,...<=n False; return primes from 2 through n.
- legendre_valuation(n,p): exp=0,power=p; while power<=n, add n//power to exp and multiply power by p; return exp.
- For each n in range(4,limit+1), generate primes, v_2=n-bin(n).count('1')-2, even_base=2^v_2.
- For p in primes[1:] append p^legendre_valuation(n,p) to odd_blocks; total_odd_core=prod(odd_blocks).
- For r=0,...,len(odd_blocks), for each r-subset, k=prod(subset), E=even_base*k, U=total_odd_core//k. If abs(E-U)==1, Y=min(E,U), m=2Y+1; print n,v_2,E,U,m, set match_found and break both subset loops to next n.
- Run true_padic_sieve(7). Unlike the bound in (86), implementation does not calculate the factorial or apply that bound.
- Reported output (the three matches):

| n | V | Even Sponge (E) | Odd Core (U) | m |
| --- | --- | --- | --- | --- |
| 4 | 1 | 2 | 1 | 5 |
| 5 | 1 | 6 | 5 | 11 |
| 7 | 2 | 36 | 35 | 71 |

- [note: the reported n=4 row has E=2,U=1, inconsistent with the listing's U=total_odd_core//k and m=2 min(E,U)+1. Reproducing the listed partition procedure gives n=4,V=1,E=2,U=3,m=5. The reported row is retained as printed.]
- No match reported for n=6. No range beyond n=7 tested by this listing.
- [omitted: verbatim Python listing and output formatting, pp. 21–22; all algorithmic operations, loop ranges, exit conditions and reported values are retained above.]

[p. 24–25] Dickman model arithmetic: (7.h)–(7.j), quoted values 0.0039, 0.0006 and total approximately 0.0045; heuristic, not a computational verification of nonexistence.

## Remarks

[p. 5,14–15,17] The author's proposed proof strategy is to exclude k>0; fixed-prime-set Størmer finiteness cannot be extrapolated to growing n. The 2-adic imbalance and smoothness identity alone do not prove nonexistence.

[p. 22–23] The quantitative effect of indivisible prime-power blocks on sparsity remains open. Suggested logarithmic relaxation/LLL as an approximate search or filter, with NP-hard general subset sum and exponential worst-case exact search acknowledged.

[p. 24–26] The Dickman model is explicitly heuristic and independence unproved. Ramanujan-Nagell and Erdős-Selfridge provide analogies only; the author proposes attacking the square-free core through the latter's methodology. The conditional finiteness result from weak abc is Overholt's.

[p. 26–28] Suggested extension to generalized factorial shifts n!+A=m^2 via primorial congruences, illustrated for A=3 and A=4. No general theorem establishing a finiteness bound for every A.

## Cites

[p. 28–29] References used for arguments or proposed mathematical methods (numbers from the paper; some are identified by topic rather than explicit in-text citation numbers):
- [4] M. Overholt 1993: weak abc implies finiteness for n!+1=m^2 (§5.3, §7.5).
- [5] C. Størmer 1897: finite consecutive smooth pairs for a fixed prime set via Pell equations (§5.3–5.3.1).
- [6] A. M. Legendre 1808: factorial prime valuations, including (80) and Algorithm 1.
- [7] J. B. Rosser and L. Schoenfeld 1962; [8] P. Dusart 1999: explicit estimates over primes, relevant to the Chebyshev bound invoked in Theorem 1 (specific result not identified in source).
- [9] K. Dickman 1930; [10] N. G. de Bruijn 1951: smooth-number density function used heuristically in §7.3.2.
- [12] T. Nagell 1948: Ramanujan-Nagell equation x^2+7=2^n (§7.4).
- [13] P. Erdős and J. L. Selfridge 1975: consecutive integer products not perfect powers (§7.4.1).
- [14] A. K. Lenstra, H. W. Lenstra and L. Lovász 1982: lattice basis reduction proposed for logarithmic subset matching (§7.3.1).
