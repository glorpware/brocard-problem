# Brocard–Ramanujan | LLM research context

Corpus: brocard-problem-exploration (claims.sql blob 9077088a90a7), 2026-12-10. Scope: project knowledge. Read §§1–3 for proof planning. The register gives stable IDs, evidence and recorded dependency edges for every claim. Literature and unverified side leads follow. Symbols inside register entries can be local to their branch.

## 1. Target and logical reductions

Brown(n) ≡ ∃m∈ℕ, m²=n!+1. Target ∀n, Brown(n) ⇔ n∈{4,5,7}. For each integer X≥1, Lean bounds the number of Brown indices through X by 10000(⌊log₂ X⌋+2)³ [C5.17 F]. Unconditional finiteness open. P1 gives m=5,11,71. P4 Lean through 10⁵; R3.23 one lattice certificate over [100001,110000]; P2.1 published through 10⁹. Epstein and Glickman report a search to 10¹⁵ [P2]. At n=562942503673650 an archived reducer fed the true predecessor gives a false first-prime rejection. A different prime, n+23, independently excludes this index [P2.2]. An effective upper endpoint plus a certified overlapping prefix suffices. Density zero, pair repulsion, an infinite excluded family and ineffective finiteness each leave room for an isolated fourth solution.

Throughout this map n≥4, F=n!, N=F/4, L=F+1, F=DY² (D squarefree), b_p=p^v_p(N), H=max{h:h(h+1)≤N}, P_n=∏_{p≤n}p. All reductions refer to the same factorial index n.

- **Split ↔ adjacency.** m=2a+1, a(a+1)=N. Coprimality puts each b_p wholly on one side. Conversely an ordered partition (U,V) of all blocks solves iff V=U+1. Near equality of log weights loses the unit gap. [A1.1,A3.1,G11,G22]
- **CRT ↔ height one.** Each ordered split gives r=0 mod U, r=−1 mod V. Least positive root among all classes solves iff r(r+1)/N=1, equivalently r≤H. For partial modulus M|N, least positive root >H suffices to exclude; a surviving short root may miss omitted blocks or have excess valuations at tested primes. [A4,R3.1–3,R3.19–24]
- **Pell ↔ prescribed coefficient.** Positive integral norm-one units in ℤ[√D] are powers of η, the least norm-one unit >1 in this order (D>1). Brown(n) iff some power has coefficient Y. In ℤ[√F] equivalently the positive norm-one regulator is asinh(√F). Exact gates become circular when extracting the input already decides the square test. A6.37 gives an independent sufficient exclusion if local scalar orders of a global unit force a multiple larger than the permissible exponent. [A6.1,A6.37,E3.4]
- **Outside prime ↔ nonsquareness.** ¬Brown(n) iff ∃p with odd v_p(L); such p>n. A quadratic nonresidue witness also suffices. For fixed modulus eventually F≡0, L≡1. For p=n+k prime, Wilson reduces the character test to (k−1)!((k−1)!+(−1)^k). For odd p, zeros require valuation AND unit part. [B1.1,B3,B3.17]
- **Conductor ↔ outside ramification.** For n≥8, L=d r² with d squarefree, rational j=256(N+1)³/N². Minimum conductor in the j-fibre = P_n d² and divides every conductor there. Thus extra bad prime in every curve ⇔ nonsquareness. Needed: a family-specific lower obstruction to conductor P_n independent of factoring L. Keep d=sf(L) distinct from D=sf(F). [E3.1–3]
- **Conditional arithmetic.** Ordinary integer abc ⇒ finitely many Brown indices [E1.1] and eventual nearest-perfect-power assertions [E1.5]. Its existential constants supply no search endpoint. E1.43 is a standing, announced hypothesis: c≤K_j rad(abc)^(1+1/(j+1)) for coprime a+b=c, a,b>0, integer j≥0, K_j=2^(2^(2^(12j+90))); at j=0 it implies n<2^(2^90−88) [E1.22]. E1.29 sharpens this to n<2·2^T/(T−96.213475204445), T=2^90 (written proof). Under ordinary abc alone, E1.24 gives log U/log L→1 for the product U of exterior primes of exact valuation 1. B3.15 (Dirichlet GRH) is separate. Other announced hypotheses require their precise version, constants and exceptional sets before use. F-status on a conditional theorem certifies the implication.

## 2. Intersections that carry information

1. **Global unit → local signs → capacity.** For nonempty S⊆supp N take ℓ₂=4, ℓ_p=p otherwise; c=2^[2∈S]∏_{odd p∈S,p∤D}p. c|Y and ∏ℓ_p|Dc². All prescribed local signs lift independently. A positive global unit with a nonidentity scalar residue in ℤ[c√D] leaves only all-plus and its own vector: one common exponent parity. Plus assigns b_p to a, minus to a+1. For each vector, plus product U and minus product V need U(U+1)≤N, V(V−1)≤N. If both vectors fail, n is excluded. Descent guarantees a minus sign for the generator when S=supp N. [R4.10–11,R4.14]
2. **Partial certificates ↔ missing height theorem.** Every sufficiently large nonsolution has a certifying S of mass T=∏_{p∈S}b_p satisfying √N<T≤2^(2n)√N. Conditional premise ¬Brown(n) matters. Independently, for q=4^k, k≥2, a common unit selects q−1 or q: at q−1 let E be the product on the dyadic side and O the other; at q these are qE,O. Select q−1 iff O≥√q·E. Large side ≥q^(1/4)√N, with T≤N^(3/4) for k≥10. A preassigned infinite family is n=p−2≥2^19, p prime ≡3,5 mod 8: Wilson gives L≡2 mod p, hence nonsquareness and a partial certificate by R4.15. In a certifying suborder the coordinate bit lengths are controlled by h_S log η, h_S the first exponent with c|y(η^j). A polynomial-size power-product encoding proves short verification, while a bound polynomial in log F on the expanded coordinate bit lengths on an explicit infinite family is open. [R4.15–17]
3. **Lift obstruction.** For each fixed modulus M and height bound B, a seed a(a+1)=Nt₀², gcd(t₀,N)=1, yields r>B with r≡a mod M,N and r(r+1)=Nt², t>1 coprime to N. Both sides preserve every exact p-valuation at p|N. This happens at the nonsolution n=10. A criterion invariant under these dilations needs another condition forcing t=1. The witnesses depend on M. [R4.12 F,G13,G21]
4. **Support and power subclasses.** Sorting complete blocks bounds factor capacity; at any large solution both factors need ≳2 exp(γ−1/2)√n/log n distinct primes [R4.6–7]. For doubled Pell solutions, small odd-exponent prefixes can recover the omitted cofactor [B8.28]. A second moment over two primes bounds their number through X by O_ε(X^(11/12+ε)) [B8.32]. It gives the same exponent on [X,3X/2] when either neighbor has squarefree part ≤Q and log Q=o((log X)²/loglog X) [B8.33]. The normalized cubic-neighbor tail log n≥13500 is excluded [A8.61]. Neither handles arbitrary index-one units. V1.7 gives fundamentality in the binomial order for a finite range and eventually, leaving the coefficient condition. A bound for units in one order must be transported before use in another.
5. **Smooth neighbors ↔ loss of factorial mass.** Require v_p(a(a+1))≥v_p(N) for p=2,3 and n-smoothness; drop the other block depths. With ≤5 distinct supporting primes the n-smooth relaxation permits exactly n=4,…,8 [T4.10]; arbitrary support remains. Under ordinary abc the two depths alone eventually force a prime >n [E1.25]. For H(B) the largest lower member of a consecutive positive B-smooth pair, an unconditional bound limsup log H(B)/(B log B)<1/2 would yield finiteness [T1.1]; fixed-prime-set S-unit finiteness gives no uniform rate as B grows.
6. **Counting versus coverage.** For fixed nonzero s and fixed integer polynomial P of degree≥2 the number of n≤X with s n!=P(x) is O_{P,s}(X^(33/34)) [C5.1 P]. By C5.4–6, two positive Brown indices separated by 2 or 4 must be 5 and 7. C5.9 excludes consecutive Brown indices starting at n≥10¹⁸. C5.10 lowers the cutoff unconditionally to 10¹⁵ with a seven-adic estimate. C5.11 formalizes its real logarithmic inequality. P2.1 leaves starts 10⁹<n<10¹⁵ to check. If the reported search [P2] is correct, 4,5 are the only consecutive pair. The cubic-logarithmic bound [C5.17 F] implies O(X^(1/2)) for Brown indices, meeting D3.1’s target of an exponent below 12√2−16. The separate Padé approach [D2–3] still needs uniform bounds on coefficient heights and control of exceptional configurations. I3.9 gives simultaneous Wilson witnesses for blocks of every prime length. I3.10 gives full squareclass rank to almost every growing block at its stated scale. In any divergent offset window a density-one set of primes witnesses a run of any fixed length [I3.11]. A proof for every n still needs a witness for each prescribed index. Under Dirichlet GRH, B3.11 bounds witness size conditional on nonsquareness. B3.18 gives nonsquares passing every modulus supported through 2n. U1–3 refine outside-prime tests using reflected complementary factorials and precision at singular residues. W1.1–2 record a gcd identity and a provisional short-window multiplicative independence argument (h); even multiplicative independence permits individual squares.

7. **Factorial Pell surfaces.** With x=n−h and x!=ds², Brown(n) requires V=s. The marked infinity difference has order two for h=4 and infinite order for h=6. Thus six factors give no nonconstant polynomial unit on any twist. On an integer fiber, write dP₆(x)=Da². In the maximal integral basis the target coefficient is C=δas. For disjoint odd unramified conductor blocks the cyclic gluing kernel has order gcd(rᵤ,rᵥ), and every ambient quadratic character kills it. The return exponent is lcm(rᵤ,rᵥ). At full conductor the first coefficient must equal C. At n=10 its quotient by C is 4301, despite exact internal valuations. [R4.12,R4.19–28,A6.37,A6.48–49]

8. **Factorial norms of the two neighbors.** Write a=Au², a+1=Bv² for squarefree A,B>0. N4.69 checks the explicit integral norm identities. They exhibit n! as an ideal norm in ℚ(√−A) and, for B>1, ℚ(√B). Across X≤n≤3X/2, only O_t((log X)^ceil(2t)) such field discriminants can have |Δ|≤X^t for fixed t>0 [N4.67]. This limits the twists in B8.33. Under Dirichlet GRH, every quadratic field admitting n! as an ideal norm has log|Δ|>0.17√n for sufficiently large n [N4.68]. Both results allow large discriminants.

9. **Cubic-logarithmic counts.** For integers Y≥64 and 0≤H≤Y, each Brown index i in [Y,Y+H] yields a distinct signed factor xᵢ of i!/4. For every prime-power block q of Y!/4, xᵢ is 0 or −1 modulo q. Orient all xᵢ to be 0 at the power of two. The product of blocks on which two witnesses agree divides their difference. Its size bounds the weighted sign correlations [C5.13,C5.15–16]. Lean gives at most 8 log Y indices when H log(2Y)≤Y/16, then sums over dyadic intervals [C5.17,C5.19]. The written proof gives 4 log Y when H log(2Y)≤Y/10 and includes a second proof using a squared gcd [C5.12 F,C5.14 D]. For fixed P∈ℚ[T] of degree d≥2 and s∈ℚ×, a separately reviewed determinant argument gives O_{P,s}((log(2X))³) positive indices n≤X with P(x)=s n! for x∈ℤ. A polynomial change of basis extracts factorial powers from the Vandermonde determinant. At a fixed prime, roots in one residue class supply extra divisibility [C5.18 D].

## 3. Proof obligations and reuse

| Intended payoff | Next mathematical implication to seek | Failure already isolated |
|---|---|---|
| Uniform CRT tail | Lower-bound heights of binary block assignments on a covering sequence of index intervals; R3.23 supplies a finite common-modulus prototype. R3.20 gives a floor: every fixed cutoff c√n with c<exp(γ−1/2) eventually fails. Under ordinary abc the first successful cutoff is n^(1/2+o(1)), and one prefix eventually covers [x,bx] for each fixed 1<b<2 [R3.24]. For a full lattice basis with d non-anchor blocks and leading Gram determinants Δᵢ, R3.23 uses Δᵢ/Δᵢ₋₁>d+(1+⌊d/2⌋)² in every row. It suffices to exclude only short binary assignment vectors. | A short vector need not encode an admissible split. A bound for one interval leaves its complement. |
| Partial Pell with controlled height | Bound h_S log η on certifying sets in an explicit infinite subfamily, or force local scalar depth incompatible with the permissible index. A6.38–39 turn necessary 2,3-adic depths of specified unit powers into first plateaus of narrow class numbers. | A local unit lacks global exponent parity. Large block mass alone does not determine signs. Compact encoding does not bound the expanded coordinates. |
| Unconditional smooth-depth contradiction | Use the simultaneous depths and smooth support to bound all four allocations of 2 and 3, with uniformity as the support grows. | Extra smooth factors can preserve both depths. Fixed-support theorems do not control the growing rank. |
| Outside-prime / conductor coverage | Force one odd valuation or negative character per outstanding index, or deduce unavoidable extra ramification without using sf(L) as an input. | A large prime divisor can have even valuation; positive density leaves exceptional n. |
| Reuse across variants | Carry back the precise feature used: A11.5 classifies equal factorial kernels; H4.3 separates adjacent square-multiplier indices; T2 distinguishes a prescribed Mordell coordinate from positive rank; V2–4 and J,K,M,N vary shift, exponent or product. | A theorem for a fixed base, fixed k, altered shift or a function-field factorial needs a transfer implication. |

I4.9 locates the probabilistic obstruction exactly: for a uniform ordered block split the mass in its Brown-scale window is 2^(1−π(n))·1_{Brown(n)}. A limiting continuous density loses the very atom one needs to resolve.

Reasoning workflow: state the desired conclusion and quantifiers → choose the weakest sufficient obligation → retrieve its dependency closure below → identify the datum discarded by the reduction → confront G and refuted rows → record the missing lemma with hypotheses. For a proposed lemma record what class of hypothetical solutions it eliminates, what survives, and which route can address that remainder. Prefer the weakest implication that covers the remainder; a lower bound uniform in n has a different payoff from a stronger estimate on one subclass. Project references for longer proofs: docs/brocard-proof-tree.md, docs/conditional-synthesis.md, branches/ and claims.sql.

## 4. Claim register

Branch line ranges: P 57–68 · A 70–410 · B 412–501 · C 503–531 · D 533–569 · E 571–643 · F 645–655 · G 657–683 · H 685–776 · I 778–820 · J 822–907 · K 909–958 · M 960–1030 · N 1032–1145 · R 1147–1286 · S 1288–1299 · T 1301–1349 · U 1351–1400 · V 1402–1460 · W 1462–1481. Load one branch by heading, then follow ←IDs across branches. Each row is ID STATUS and the registry statement. Use an ID as a lookup key; read the row and its direct dependencies together. ← lists all direct registry links, including contextual links to the problem; an empty list means no edge recorded. A dependency on P alone does not assume the conjecture. Symbols reset at branch boundaries. “scope” gives recorded computation ranges; “reason” gives a blocker or counterexample. Compare older provisional formulations with later, more specific entries (e.g. A5.2 → A11.5).

F = Lean-checked claim, including implications with hypotheses. D = AI-refereed written deduction. P = published or external result with source inspected. C = finite computation with two recorded methods. h = heuristic, research direction or provisional deduction. ? = conjecture or standing hypothesis. X = refuted assertion. B = blocked approach. Evidence codes describe individual rows. The project credits AI for the research text, code and Lean proofs; Lean checks F declarations, and P identifies an inspected external statement.

1326 rows; 1571 dependency edges. F 321 · D 269 · P 15 · C 152 · h 530 · ? 12 · X 6 · B 21.

Branch lookup: P The Brocard–Ramanujan conjecture · A Arithmetic reformulations · B Modular methods · C Analytic number theory · D Diophantine approximation · E Algebraic and arithmetic geometry · F Alternative models · G Obstacles and negative results · H Variants, bounds and simpler equations · I Probability models and sampling · J The generalized equation n! + A = m^k · K Gamma, exponential and logarithm · M Distances from factorials to powers · N Side problems around factorials · R What is special about the shift 1 · S Related work in other repositories · T Connections to smooth numbers, elliptic curves and generalized factorials · U Reflected prime divisors of factorial successors · V Diophantine equations and combinatorial factorials · W Prime overlap and independence of factorial successors.

### P | The Brocard–Ramanujan conjecture (8)

```text
P ? n! + 1 is a square only for n = 4, 5, 7.
P1 F The three known solutions — (4,5), (5,11), (7,71) solve n! + 1 = m². ←P
P2 h Reported search: no other solution up to n = 10^15 — External computations report no further solution up to 10^15; not replicated.
P2.1 P Berndt and Galway found exactly the indices 4, 5 and 7 for n!+1=m² through n=10^9 by testing square residues modulo forty primes above the search range. ⦿src Berndt and Galway, Ramanujan J. 4 (2000), 41–42 p. 41, paragraph 2, congruence (2) and the reported exhaustive search
P2.2 C At n=562942503673650 and first prime p=562942504864393 of partition 36892 in the May 2, 2020 revision, exact factorial input gives a passing Legendre symbol +1, while the archived update gives −1. A separate prime n+23 excludes this particular n. ⦿scope One index n=562942503673650, first modulus p=562942504864393 and independent modulus q=n+23
P3 F No other solution up to n = 1000 (Lean) — For n ≤ 1000 the solutions are exactly (4,5), (5,11), (7,71). ←P1
P4 F No other solution up to n = 100000 — For all natural n,m with n≤100000, n!+1=m² holds exactly for (4,5), (5,11) and (7,71). ←P3,P4.1
P4.1 F If f=n! mod M, p divides M, p is prime and 3 mod 4, and w is nonzero mod p with f+1+w²=0 mod p, then n!+1 cannot be a square.
```

### A | Arithmetic reformulations (337)

```text
A h Rewrite the equation through factorizations of n!.
A1 h Consecutive coprime factors — n!/4 = a(a+1) with gcd(a, a+1) = 1.
A1.1 F For n ≥ 2: n! + 1 = m² iff n! = 4a(a+1) and m = 2a+1 for some a. ←P
A2 h Unitary divisors — The factor a is a unitary divisor of n!/4.
A3 h Prime-power partitions — Split the prime-power blocks of n!/4 into two products differing by 1.
A3.1 F For coprime a, b, a prime power dividing ab divides a or b.
A3.2 h A solution needs log(b/a) ≈ 2/√(n!) from only 2^π(n) splits; suggests rarity.
A3.3 ? m² − 1 supported on exactly the first r primes has exactly 28 solutions.
A3.4 F A prime p with n/2 < p ≤ n divides n! exactly once.
A4 h Chinese remainder lift — Congruences modulo each block together decide the split.
A4.1 F For a ≥ 1, b ≥ 2: ab | b−a−1 implies b = a+1.
A4.2 h Discrete logarithms turn the problem into linear congruences in 0/1 unknowns. ←A3.1,A4.1
A5 h Squarefree kernel of n! — Write n! = D_n Y_n² with D_n squarefree.
A5.1 h log D_n = n log 2 + O(√n) (Broughan).
A5.2 h D_n = D_m with m > n forces m = n+1 with m a square. ←A11.5
A5.3 h The complete prime-power blocks of even exponent in n! have log-size (1/2+o(1)) log n!.
A5.4 h For large solutions sf(a) > n^δ, and sf(b) is 1 or > n^δ, for some δ > 0.
A5.5 F p dividing a(a+1) once: a = cu² gives −c square mod p; a+1 = cu² gives c square.
A5.6 h For a solution other than the three known: sf(a) > 600, and sf(b) = 1 or > 600. ←A5.5,A5.7,P3
A5.7 h For 1001 ≤ n ≤ 16·10^9 and squarefree d ∉ {0,1}, |d| ≤ 600, some prime p in (n/2, n] has (d/p) = −1.
A6 h Pell equation reduction — A solution is a Pell solution with prescribed y = Y_n.
A6.1 F If n! + 1 = m² and n! = D y², then m² − D y² = 1. ←P
A6.2 h The index k of a solution satisfies k ≤ (log n − 1)/log 2 + o(1). ←A5.1,A6.1
A6.3 h If d ≥ 2 divides the index, n! = (t²−1)·U_{d−1}(t)². ←A6.1
A6.4 ? For all large n, x₁(D_n) > √(n!+1). Would imply finiteness. ←A6.1
A6.5 C For 29 ≤ n ≤ 1000 the fundamental solution already exceeds √(n!+1). ⦿scope 29 <= n <= 1000 / 29 ≤ n ≤ 1000 ←A6.1
A6.6 F If p | t²−1 and p divides the y of (t+√(t²−1))^k, then p | k.
A6.7 F For x, y > 0: x^k ≤ y of the (k+1)-th power.
A6.8 F x of u² plus 1 equals 2x²; n = 7 is the double of (6,1).
A6.9 F n! = 4t²(t²−1) iff n!+1 = (2t²−1)².
A6.10 F F ≥ 0, L < 3F and kF ≤ L give k ≤ 2.
A6.11 F E = r + r²O with r < O gives E mod O = r and E / O = r².
A6.12 F If a prime p ≡ 3 mod 4 divides D, then x² − Dy² ≠ −1.
A6.13 F If every n ≥ 7 has a prime ≡ 3 mod 4 in (n/2, n], then n! ≠ 4t²(t²+1). ←A3.4
A6.14 h For all large solutions n!+1 = m², the Pell index k is 1 or 2. No cutoff known. ←A5.3,A6.6,A6.7,A6.10
A6.15 h x² − D_n y² = −1 has positive solutions exactly for n = 2, 6. ←A3.4,A6.12
A6.16 h A solution has even Pell index iff (m+1)/2 is a square. ←A6.8
A6.17 h For large solutions no prime ℓ ≥ 5 divides the Pell index.
A6.18 h For sufficiently large solutions the index is ≤ 2 also among totally positive units of the full ring of integers. ←A6.14
A6.19 h Even index forces t ≤ T_n; this excludes the even index for 11,715 of the n in 4..20000.
A6.20 h n! = 4t²(t²−1) only at n = 7 for 4 ≤ n ≤ 10000. ←A6.9
A6.21 h n!/4 = cu²(cu²±1) has finitely many solutions for fixed c (c nonsquare for −).
A6.22 F (x(u)+1)(x(uw²)+1) is a square; same parity.
A6.23 h If n! = (t²−1)V_k(t)², the product O₅ of full odd-valuation prime blocks p ≥ 5 divides (t²−1)k², and O₅^k ≤ k^(2k)n!. Uses Sanna Corollary 1.7. ←A6.3
A6.24 h For every n ≥ 4, a Brocard solution has positive integer-coordinate Pell index k in {1,2,3,6}. Explicit prime mass inequalities exclude divisors 4, 9 and all primes q ≥ 5; finite portion A6.25. ←A6.3,A6.25
A6.25 C Two rational methods certify the six prefix bounds used in A6.24. At 4 ≤ n ≤ 1023 the capacity filters reject all 4093 relevant (n,d) pairs; direct square/trace searches independently find no solution at these degrees. ⦿scope Primes ≤ 1024, r in {5,7,8,9,11,13}; 4093 admissible index-degree pairs with 4 ≤ n ≤ 1023 ←A6.3
A6.26 h If 3 | k, then e₃ ≥ 3 and 16M(n)³ < n!, where M contains the full 2-block, the indicated 3-block, and full odd-valuation blocks for primes ≥ 5. ←A6.3
A6.27 C Two exact integer valuation scans find no n in 4 ≤ n ≤ 10^7 surviving the necessary conditions of A6.26. Finite conclusion, conditional on that written implication. ⦿scope 4 ≤ n ≤ 10000000 ←A6.26
A6.28 h For all sufficiently large n, the positive integer-coordinate Pell index of a Brocard solution is at most 2. Uses exact loss A6.23 and Sander Theorem 3; no numerical cutoff. ←A6.23
A6.29 F If q ≥ 17, ℓ ≥ 11 and (q−2)(ℓ−1) ≤ (q−1)M ≤ 4q+(41/5)(ℓ−3), then False.
A6.30 h If log n≥95000, the odd-valuation factorial mass on three explicit bands satisfies W≥n((854393751/2560000000)log n−8). Uses derivative orders 3,4,5 and averaged Vaughan Type II separations; rational constants checked, analytic assembly unreviewed.
A6.31 h For every n with log n≥95000 (in particular n≥2^140000), every Brown solution has integer-coordinate Pell index at most 2. Combines A6.23 and A6.30; does not depend on A6.24. ←A6.23,A6.30,A6.33
A6.32 C Both exact C++ valuation scans return no n surviving the necessary conditions of A6.26 for 4≤n≤100000000. The plateau and SPF methods also use different integer weight computations. 497 cumulative exact-factorial regressions agree. ⦿scope 4 ≤ n ≤ 100000000 ←A6.26,A6.27
A6.33 F For real n>0, t≥95000, F≤nt, W≥n((854393751/2560000000)t−8), and L≤n, one has F/3<W−2L.
A6.34 h For t=log n≥7440, W=Σ_{p≥5, v_p(n!) odd} v_p(n!) log p satisfies W≥n(t/3−1). Adaptive Vaaler parity minorant, derivative orders 1..7 per leading frequency, geometric Type II scale summation, and direct endpoint bands. Eight exact rational interval certificates pass including the unbounded tail. ←A6.30
A6.35 h For log n≥7440 (in particular n≥2^10736), every Brown solution has integer-coordinate Pell index k≤2. Uses the full 2-block at k=3 and exact Lucas odd-block loss at k≥4, together with A6.34. Supersedes the candidate boundary of A6.31. ←A6.23,A6.26,A6.34,A6.36
A6.36 F For reals n>0,t≥7440,F≤n(t−.99),W≥n(t/3−1),2L≤n/100,A≥0 and natural k with kA≤F, if k=3 implies W+.69n≤A and k≥4 implies W−2L≤A, then k≤2.
A6.37 D For F=Ds², a Brown solution with Pell index k forces the local scalar order of every global positive integral norm-one unit modulo every divisor of s to divide k. An LCM exceeding the integer height bound excludes n. ←A6.1
A6.38 D At a Brown index, every global positive norm-one unit has b₂≥n/2−O(log n) and b₃≥n/4−O(log n) in specified powers of index at most three; an exact local divisibility test is available. ←A6.37
A6.39 D For p=2,3 the first j≥1 with equal consecutive narrow class numbers at conductors p^j and p^{j+1} over Z[√D] equals b_p for the fundamental positive norm-one unit. ←A6.38
A6.40 D For n>=4, write n!=Ds^2 with D squarefree, c=ceil(sqrt(D+1)), and K=max{j:T_j(c)^2<=n!+1}. Then K<n. With u=v2(s), v=v3(s), one has 2^(u-1)>n for every n>=12 and 3^v>n for every n>=15. These unconditional finite inequalities supply explicit early-plateau thresholds. ←A3.4,A6.37
A6.41 D For every n>=12 with n!=Ds^2 and D squarefree, D=3 mod 8 and h+(16D)=h+(4D) imply that n!+1 is not a square. In the tower Z[2^j sqrt(D)], the fundamental positive norm-one unit has r2=2 and b2=2, so t_(2^u)=2^(u-1)>K for u=v2(s). Initial class numbers can be certified by reduced forms without calculating a Pell unit or regulator. The family excludes Pell index one; its infinitude is not asserted. ←A6.38,A6.39,A6.40
A6.42 D For every n>=15 with n!=Ds^2 and D squarefree, D=3 mod 9 and h+(36D)=h+(4D) imply that n!+1 is not a square. At ramified 3 the initial ratio gives r3=3; the factor 1+4(D/3)y^2 is 2 mod 3, giving b3=1 and t_(3^v)=3^v>K for v=v3(s). The tower has absolute conductor f0*3^j, f0=2 if D=1 mod 4 and 1 otherwise. The class numbers are independently certifiable without a Pell-unit/regulator input. Pell index one is excluded; infinitude is not asserted. ←A6.38,A6.39,A6.40
A6.43 C Two independent exact implementations agree on all 85 order class numbers and 30864 reduced states for n in {4,5,7,8,9,10,11,12,13,14,15,18,21,22,29}. They certify the early-plateau families at n=13,21,22,29, preserve the known solutions, and exclude n=8,9,10,12,13,14,18,21,22,29 by strict finite order-height inequalities. At n=11,15 the joint test is inconclusive. Neither method constructs a fundamental Pell unit or regulator. Six deliberately corrupted certificates are rejected. This is a finite method check, not an enlarged search range. ⦿scope 85 orders, 30864 reduced states; n=4,5,7,8,9,10,11,12,13,14,15,18,21,22,29; 6 targeted corruption regressions ←A6.37,A6.38,A6.39,A6.41,A6.42
A6.44 X Proposed criterion: for a squarefree factorial kernel D divisible by 3, h+(36D)=h+(4D) implies b3=1. This depth criterion is false: at n=12, D=231, the triadic class-number sequence at levels 0..3 is 8,8,24,24, so r3=3 and b3=2. ⦿reason Counterexample n=12,D=231: H3,0..3=(8,8,24,24), so b3=2. Independently enumerated in A6.43 and reviewed in docs/research/A6-plateau-referee.md. The triadic order equals its cap 3; this refutes the depth shortcut, not A6.42. ←A6.39,A6.43
A6.45 P For squarefree D>1, the real quadratic maximal-order field F=Q(sqrt(D)) is 3-rational if and only if D is not 6 modulo 9 and the ordinary class number of Q(sqrt(-3D)) is prime to 3. In the 3-rational case a maximal-order full fundamental unit xi has (xi^q-1)/3 a 3-adic unit when 3 is unramified, q=2 for D=1 mod3 and q=8 for D=2 mod3, and (xi^2-1)/sqrt(D) a 3-adic unit when D=3 mod9. These are the published inputs of Gras Example1.5 and Section5.1.3, not numerical inputs obtained from a Pell solver. ⦿src Georges Gras, On p-rationality of number fields. Applications - PARI/GP programs, Publications mathematiques de Besancon2019/2,29-51, DOI10.5802/pmb.35, Example1.5 (printed p32), Section5.1.3 (printed p42)
A6.46 D Assume squarefree D>1, D!=6 mod9, and 3 does not divide the ordinary class number of Q(sqrt(-3D)). Let epsilon generate the positive norm-one units of Z[sqrt(D)], and let r3,b3 be its first scalar rank and seed depth. If eta is the maximal-order positive norm-one generator and epsilon=eta^e, then e=1 except when D=5 mod8, where e is 1 or 3. For 3 not dividing D one has r3 in {1,2}, b3=1+v3(e); for D=3 mod9 one has (r3,b3)=(3,1) if e=1 and (1,1) if e=3. Thus h+(4D*3^(2j)) first plateaus at a positive level at most2, and at1 outside the possible unramified conductor-index-three case. The real tower has absolute conductor f0*3^j, f0=2 for D=1 mod4 and1 otherwise. ←A6.39,A6.45
A6.47 D Write n!=Ds^2 for n>=4 and v=v3(s). Assume D!=6 mod9 and 3 does not divide h(Q(sqrt(-3D))). Define lambda=0 for D=3 mod9 and D!=5 mod8; lambda=1 for D=3 mod9 and D=5 mod8, or 3 not dividing D and D!=5 mod8; lambda=2 for 3 not dividing D and D=5 mod8. Then B3=3^max(v-lambda,0) divides the exact triadic scalar order. With the integer Chebyshev cap K of A6.37, B3>K excludes n!+1 being a square, including Pell index one. All members with n>=24 are excluded; lambda0 allows n>=15 and lambda<=1 allows n>=18. The class number is certified in an imaginary maximal order, independently of any real unit or regulator. Infinitude and unrestricted coverage are not claimed. ←A6.37,A6.40,A6.46
A6.48 D For the fundamental positive norm-one unit of Z[sqrt(D)], select nonempty S of primes dividing s and put w_p=vp(s)>0, R=lcm(r_p:p in S), e_p=w_p-b_p+vp(r_p). There exists a positive Pell exponent k with vp(y_k)=w_p for every p in S if and only if b_p<=w_p and vp(R)<=e_p for all p. When compatible all such exponents are k=k_min*a, k_min=R*product(p^(e_p-vp(R)):p in S), gcd(a,product(S))=1. A Brown index is excluded by incompatibility or k_min>K. This uses fundamental-unit ranks and depths certified by class numbers; it does not apply to arbitrary uncalibrated global units. For p=2,3 the extra cross-rank failure, beyond overshoot, is r2=1,r3=2,b2=v2(s). ←A6.37,A6.38,A6.39
A6.49 D Let n!=Ds^2, S a nonempty set of primes dividing s, f=product(p^vp(s):p in S), H(f)=h+(4Df^2), C_D(f)=f product(1-chi_(4D)(p)/p:p|f), and t_f=C_D(f)H(1)/H(f). For p|f, H(pf)/H(f) is1 or p. If one ratio is p, n!+1 is not a square: every positive unit of Z[f sqrt(D)] already belongs to Z[pf sqrt(D)], giving excessive coefficient divisibility. If every ratio is1, exactly the exponents k=t_f*a, gcd(a,f)=1, have the selected valuations. In particular a single-prime ratio H(p^(w+1))=p H(p^w), w=vp(s)>0, excludes without determining the eventual plateau. ←A6.39,A6.48
A6.50 D For squarefree D>1, prime p>=5 dividing D, and H(p)=H(1) with H(f)=h+(4Df^2), the fundamental integer-order unit has r_p=p, b_p=1, H(p^j)=H(1) for every j>=0, and t_(p^w)=p^w for w>=1. The first ramified binomial step has a unique valuation-one term; this argument is invalid at p=3 without the separate residue check. For n!=Ds^2 and p|s, p^vp(s)>K is a finite exclusion including Pell index one. For every p>=5 and n>=4p, p^floor(vp(n!)/2)>n>K, giving a uniform sufficient factorial family recognized by odd vp(n!) and the independent initial equality. ←A6.39,A6.40
A6.51 D At an odd ramified prime p|D, H(p)/H(1) is1 or p. Either p does not divide H(p), or H(p)<pG with any proved G<=H(1), forces H(p)=H(1). For squarefree D>1 and nu the number of distinct odd prime factors of4D, genus theory gives G=2^(nu-1) when D=1 mod4 and G=2^nu otherwise. Thus the p>=5 plateau family can be certified by one independently computed conductor-p class number. More generally, if H(f)<=U is independently certified then C_D(f)G>KU suffices for exclusion via t_f=C_D(f)H(1)/H(f). No real-unit-derived regulator may be used as the purported independent certificate. ←A6.37,A6.39,A6.50
A6.52 C Two distinct complete-form enumerations agree for 44 imaginary quadratic fields (2514254 primitive reduced positive forms),42 real orders (1960861 reduced states),every factorial index4..50,18 odd-ramified(n,p)cases, and controlsD5,21,42. The mirror finite criterion excludes exactly the16 recorded indices9,20,21,22,24,25,29,30,31,32,38,39,41,42,45,50 in this census;16 of18 ramified pairs satisfy their strict finite exclusion. Compact manifests retain complete-set hashes, exact counts and real cycle covers, all regenerated by the verifier. Six corruptions are rejected. No real fundamental unit or regulator enters the positive certificates; no new Brocard search range is claimed. ⦿scope Every n4..50;44 imaginary mirror fields/2514254 reduced positive forms;42 real orders/1960861 reduced states;18 odd-ramified pairs;D5,21,42 controls ←A6.47,A6.50,A6.51
A6.53 C For all15 indices in the A6.43 certificate, re-derive fundamental ranks and depths from the class numbers and compare the exact minimum-index formula with direct enumeration of every exponent1..K. All12 nonsolution indices in that finite packet are excluded;4,5,7 remain admissible. At n11,D77,s720, b3=3>v3(s)=2; at n15,D1430,s30240,r2=1,b2=v2(s)=5 forces odd k while r3=2 forces even k. These are exact valuation contradictions; the old divisibility-only L=2<=K=3 statements remain true. Formula and enumeration also agree on7776 synthetic profiles with ranksr2 in{1,2},r3 in{1,2,3},seed and target depths1..6, testing exponents1..60. ⦿scope 15 A6.43 factorial indices;7776 synthetic rank/depth/target profiles with each exponent1..60 ←A6.43,A6.48,A6.49
A6.54 X Proposed simplification: a three-free imaginary mirror class number gives the same triadic scalar rank and seed depth in Z[sqrt(D)] as in the maximal order. False: D5 has h(-15)=2 but integer unit9+4sqrt5 has r3=2,b3=2 instead of maximal seed depth1; D21 has h(-7)=1 but integer unit55+12sqrt21 has r3=1 instead of maximal rank3. The possible index-three conductor loss is necessary. ⦿reason D5 andD21 have mirror class numbers2 and1, but integer-order depths/ranks change through conductor2; independently verified control towers in A6.52. ←A6.46,A6.52
A6.55 X Proposed simplification: for every squarefree positive D,3 not dividing h(Q(sqrt(-3D))) forces b3<=2 in Z[sqrt(D)]. False: D42=6 mod9 has mirror discriminant-56 and class number4, while its fundamental integer unit13+2sqrt42 has r3=3,b3=3. The independently counted triadic tower is4,4,12,36,36. This is a field-level counterexample to the omitted residue qualification; it is not asserted that D42 is a factorial kernel. ⦿reason D42 mirrorh4 and realtower4,4,12,36,36 giveb3=3; independent A6.52 count and minimal unit13+2sqrt42 establish counterexample. ←A6.45,A6.52
A6.56 X Proposed criterion: for a squarefree factorial kernel D=3 mod8, a base narrow class group of exponent2 (one class per genus) forces h+(16D)=h+(4D). False: n18,D12155 has five prime discriminant factors and h+(4D)=16, hence class group(C2)^4, but h+(16D)=32. For comparison n13,D3003 has the same genus rank and h+(4D)=16 yet h+(16D)=16. Base genus data do not determine the first conductor-layer equality. ⦿reason n18,D12155: h+(4D)=16 equals genus lowerbound16, but h+(16D)=32. Both counts independently certified by A6.43; narrowgenusrank4 by StevenhagenThm2.1. ←A6.43
A6.57 P For squarefree D>1 and fundamental discriminant Delta, primitive even quadratic chi, ordinary maximal class number h and full maximal fundamental unit xi, L_p(1,chi)=(1-chi(p)/p)*2h*log_p(xi)/sqrt(Delta). Odd and dyadic normalizations as in cited sources. Used symbolically, not to evaluate a regulator. ⦿src Fellini, arXiv:2410.20934v3, Theorem 2.6; Washington Theorem 5.24 as quoted ⦿src Kazalicki 2011, Acta Arithmetica 147, 51–72, pp.70–71, dyadic class number formula; author PDF https://web.math.pmf.unizg.hr/~mkazal/reprints/values.pdf ⦿src D. Shanks, P. Sime and L. Washington (1999), Zeros of 2-adic L-functions and congruences for class numbers and fundamental units, Mathematics of Computation 68, 1243–1255. §1, p. 1244, displayed 2-adic class number formula
A6.58 P Kubota-Leopoldt interpolation L_p(1-m,chi)=-(1-psi(p)*p^(m-1))*B_(m,psi)/m for primitive twist psi. With chi(c)=-1 and gcd(c,p Delta)=1, -2 L_p(1,chi)=integral chi(a)/a dE_(1,c), where F=d*p^j, d=Delta/p^vp(Delta), Delta|F, p|F (4|F at 2), and 0<=a<F. The cylinder weight is (c-1)/2 minus least residue of -a/F mod c. Sources in note. ⦿src Knospe and Washington 2021, Dirichlet series expansions of p-adic L-functions, Equation (2), Theorem 3.1 ⦿src Fellini, arXiv:2410.20934v3, Theorem 2.3, interpolation
A6.59 h Let H=h+(Delta), e=[O_max^+:O_0^+] on positive norm-one unit groups (index of integer subgroup), ell_p=v_p(L_p(1,chi)), and beta=epsilon^k=x+y sqrt(D) with w=v_p(y)>0. Then v_p(k)=w+v_p(H)-v_p(e)-[p does not divide D]-ell_p for odd p; v_2(k)=w+v_2(H)-1-ell_2. Applies also to seed power and yields b3<=ell3+1+[D=5 mod8], including ramified D=6 mod9. For Brown y=s, the genus divisor and e in {1,3} imply conservative divisors B_p, whose lcm>K excludes all k including one. Written proof awaiting independent review. ←A6.37,A6.39,A6.46,A6.57
A6.60 h Compute L_p(1,chi) modulo p^t by regularized measure, or at odd p interpolate using m=(p-1)*p^(t-1)/2 and twice m, clearing denominators and Euler factor exactly. Nonzero triadic residue mod 3^t ensures b3<=t+1 and B3>=3^max(0,v3(s)-t-1); for t=1,2,3,4 all satisfying n>=24,30,36,42 respectively excluded by K<n. No mirror class-number coprimality or ramified residue condition, no proof of infinite membership. Written proof pending review. ←A6.40,A6.58,A6.59
A6.61 h Split signed prime discriminants into coprime blocks A,B. Represent each residue by Bi+Aj mod AB, sweep monotone wrap threshold and prefix character moments to evaluate polynomial sums in O(M m^2+(A+B)m) modular operations after table/factorization overhead. For measure isolate p-power in A and maintain prefix character sums by residue mod regularizer c. Scope and implementation bounds in note. No unrestricted complexity claim. ←A6.58,A6.60
A6.62 C All 52 indices 4..55: 92 triadic row-precision comparisons via Bernoulli interpolation and independent measure, two Bernoulli degrees, small direct checks, independent factorial split and height brackets. Fourteen dyadic cases n4..17 (different c and literal measure), two quintic cases n15,16 (two degrees and measure), four small real orders by two enumerations and cycle counts. Triadic flags 40 indices, combined arithmetic flags 49 with only 4,5,7 surviving; interpretation as exclusion uses unreviewed A6.59. Retained CSV and replay hashes. ⦿scope 4<=n<=55; 92 triadic residues; dyadic n4..17; quintic n15,16; four small real orders ←A6.58,A6.60,A6.61
A6.63 h At n10 the independently computed B2=2 and B3=3 each <=K=4, but lcm=6>K. At n6 and n11 the independently counted maximal and conductor-two narrow class numbers give e=3, v3(H)=0, and exact triadic locks require v3(k)=-1. Combined selected prime tests flag every n4..55 except 4,5,7. No enlargement of established Brocard search range. Written deduction pending independent review. ←A6.59,A6.62
A7 h Prime exponents of n! — How log n! is shared among the exponents v_p(n!).
A7.1 F n < p^J gives (p−1)·v_p(n!) ≤ n ≤ (p−1)·(v_p(n!)+J).
A7.2 F v_p(n!) = r gives n < (r+1)p and (p−1)r ≤ n.
A7.3 F n < h(p−1) and v_p(n!) mod h = r give v_p(n!) = r.
A7.4 F Eventually for each modulus and for all large moduli implies eventually for all.
A7.5 h The share of log n! in v_p ≡ r mod h, n^a < p ≤ n^b, is (b−a)/h + o(1), uniformly for 0≤a≤b≤1, integer h≥1 and 0≤r<h. A8.46 gives fixed h and A7.7 the uniform tail from Sander Theorem 3; written proof awaits independent review. ←A5.3,A7.1,A7.4,A7.7,A8.46
A7.6 h Eventually the exponents v_2(n!), v_3(n!), 1 carry the most weight; the error in A7.5 is not o(1/log n). ←A7.2
A7.7 h For every epsilon>0 there exist H,n0 such that for n>=n0, h>=H and 0<=r<h, the share of log(n!) of primes p<=n with v_p(n!) congruent to r mod h is at most epsilon. Proof uses Sander Theorem 3 at X=n/h on fixed interior power bands, a fixed torus grid, and the O(n) mass of any single positive valuation. Together with A8.46 this supplies uniformity in A7.5. Independent review pending. ←A7.2,A7.3,A8.46
A8 h Powers and square classes next to a solution — What m−1, m+1 and, in the doubled case, t−1, t, t+1 can be.
A8.1 F A prime above 2 divides at most one; exponents add.
A8.2 F In r(r+1)²(r+2), an odd prime with odd exponent lies wholly in r or r+2. ←A8.1
A8.3 F An odd prime in r+1 with exponent 2 mod 4 in N has odd exponent in r+1. ←A8.1
A8.4 F mass(B) − deficit(C) ≤ mass(B ∩ C).
A8.5 F In r(r+2) an odd prime's power lies in one factor. ←A8.1
A8.6 F n! = r(r+2) and a prime p ≡ 5 mod 8 in (n/2, n]: neither r nor r+2 is a square. ←A3.4
A8.7 F If every n > 1000 has such a prime, a square among m±1 forces (n,m) = (4,5). ←A1.1,A8.6,P3
A8.8 F The same conclusion from two bounds of Ramaré–Rumely, stated as hypotheses. ←A8.7
A8.9 h Among solutions, m−1 or m+1 is a square exactly for (n,m) = (4,5). ←A8.8
A8.10 h For large solutions neither m−1 nor m+1 is w^h, for any exponent h ≥ 2. ←A7.5,A8.9
A8.11 h At a large solution of n! = 4t²(t²−1), none of t−1, t, t+1 is a perfect power. ←A7.5,A8.2,A8.3,A8.4
A8.12 h Capacity and largest-prime bounds for each 4 ≤ n ≤ 2500; 1,066 pass the first test.
A8.13 F Let n! + 1 = m², q ≥ 3 odd, p a prime in (n/2, n] with p − 1 = qd and p not dividing c. If 2^d and c^d differ modulo p, neither m − 1 nor m + 1 is c·u^q. ←A1.1,A3.4
A8.14 F p | Φ_k(u) gives p | k or k | p−1.
A8.15 F Only 2,3 in h, 8 ∤ h, 9 ∤ h: h | 12.
A8.16 F No reals satisfy n>0, α≥0, n(z−1)≤L, αL−2≤V, V≤z+nU, U≤βz+e, n(α+e)+z+2<n(α−β)z.
A8.17 h For every solution and u, h ≥ 2: (m−1)/2 = u^h forces h = 3, and (m+1)/2 = u^h forces h ∈ {2,3,4,6,12}. ←A8.14,A8.15,A8.16,P3
A8.18 h m±1 = c·u^q (q ≤ 13 odd prime, c ≤ 30 q-power-free, c ≠ 2, u ≥ 2) only 71+1 = 9·2³, for n ≤ 2^256. ←A8.13
A8.19 h Under GRH, the classification of A8.18 holds for every n. ←A8.18
A8.20 h Let n ≥ 4, N=n!/4, e_p=v_p(N), C=∏_{3|e_p}p^e_p and D=∏_{p≡2 (mod 3), 3∤e_p}p^e_p. If N=x(x±1) and x=u³ with u≥1, then N≤2C² and D⁶≤128N. Written elementary proof, not independently refereed; it is the case q=3 of the formalized A8.29 and A8.30 (which assume u≥2; u=1 is impossible since N≥6), not yet stated as a Lean corollary. ←A1.1,A3.1,A8.14,A8.23,A8.27,A8.29,A8.30
A8.21 C For every 4≤n≤10^6, exact integer log bounds for A8.20 leave only nine simultaneous survivors (15, 26, 40, 41, 160, 282, 283, 346, 347); none is a Brown index and none has a cubic unitary divisor adjacent to its complement. Two algorithms agree. The finite cubic-neighbor exclusion uses A8.20, the case q=3 of the formalized A8.29–A8.30. ⦿scope 4 <= n <= 1000000 ←A8.20
A8.22 F For M>0, q>0 with gcd(q,φ(M))=1, an element a of ZMod M satisfying a^q=1 equals 1.
A8.23 F Let N=u^q*v with u≥2, v>0 consecutive to u^q, q odd prime, p prime with q∤p and q∤p−1. If q∤e=v_p(N), then p^e divides u+1 when v=u^q+1, and divides u−1 when v+1=u^q. ←A8.22
A8.24 F For N=u^q*v=n!/4 with u≥2 and positive consecutive v, q odd prime, p<q prime, n≤2^L and 2^b≤p, either q divides e=v_p(N) or b*e*(2q)≤nL+2q. ←A8.23
A8.25 F For n≥24, n≤2^L, N=n!/4=u^q*v, u≥2, v>0 consecutive to u^q, q odd prime and q>2L: q divides e2,e3,e5 and e2=2e3=4e5. ←A7.1,A7.2,A8.24
A8.26 C For 24≤n≤10^7 the two integer enumerations agree on 101335 pairs (n,q) with q prime, q>2 ceil(log2 n), q dividing gcd(e2,e3,e5), e2=2e3=4e5. The A8.24 tests at p=7,11,13,17 leave none. The exclusion of large exponents uses the formalized A8.24–A8.25. ⦿scope 24 <= n <= 10000000 ←A8.24,A8.25
A8.27 F If N=u³v with u≥2, v>0 consecutive to u³, C>0, u³|C and D|u+1 or D|u−1, then N≤2C² and D⁶≤128N. Does not establish the prime-product divisibility bridge in A8.20.
A8.28 F For any natural N and decidable predicate P, the product over selected prime blocks is nonzero and its factorization is N.factorization filtered by P.
A8.29 F For N=u^q*v, u≥2, q>0, v>0 consecutive to u^q, C_q the product of blocks with q|e_p, N≤2C_q². ←A3.1,A8.28
A8.30 F With q odd prime in the normalized setting, D_q the product of blocks for q∤p, q∤(p−1), q∤e_p, D_q^(2q)≤2^(2q+1)N. ←A8.23,A8.28
A8.31 F For N=u^q*v with u≥2, v>0 consecutive to u^q, q odd prime, B_q the product over p=q or q|(p−1), N^(q−1)≤2^(3q−1) B_q^(2q). ←A8.14,A8.28
A8.32 F For natural f with (i+1)f(i)≤n for every i, m<2^k implies sum over i<m of f(i)≤nk.
A8.33 F If 2^(t+3)≤n, then 2^(n(t+1)+3)≤n!.
A8.34 F If n!=4N, q≤n is an odd prime, L≥4 and n≤2^L, then B_q^(2q)≤2^(nL(L+1)). ←A7.2,A8.28,A8.32
A8.35 F For n!=4N, N=u^q*v with u≥2 and v>0 consecutive to u^q, q odd prime, L≥4, 2^(L−1)≤n≤2^L, (q−1)(L−3)≤L(L+1)+2, and q≤2L for L≥8. Dividing by L−3 gives q≤L+5+14/(L−3), which the Lean theorem does not state. No prime-distribution hypothesis. ←A7.2,A8.31,A8.33,A8.34
A8.36 C For 4≤n≤10^6 two exact integer algorithms agree on all power-capacity candidate pairs: 225 with q=3 and two with q=5 (n=35,63); no other odd prime q. General linear and cyclotomic filters leave nine cubic pairs, with empty exact residual square and divisor checks. Finite exclusion relies on the formalized A8.29–A8.31. ⦿scope 4 <= n <= 1000000; all odd prime q, no artificial cutoff ←A8.29,A8.30,A8.31
A8.37 C For q=5,7,11,13, sum of log p/(p−1) over primes p≤1024 with p=q or p≡1 mod q is <9/5. Two independently enumerated rational upper bounds pass; the finite margin constants and 1692 partial-summation samples also pass. ⦿scope q in {5,7,11,13}; primes p <= 1024
A8.38 F For q in {5,7,11,13}, the rational sum over the primes p≤1024 with p=q or p≡1 (mod q) of 7(floor(log₂ p)+1)/(10(p−1)) is <9/5. Checked by the Lean kernel (decide +kernel) after rewriting log₂ and primality into computable forms. ←A8.37
A8.39 F If n≥2 and n!=4N, log N≥n(log n−2).
A8.40 F For n>0 and n!=4N, log B_q(n)/n ≤ sum over primes p≤n with p=q or q|(p−1) of log p/(p−1). ←A7.2,A8.28
A8.41 F For r>0, α,β≥0 and P≤αr+β√r, P/r−P/(r+1)≤α(log(r+1)−log r)+2β(1/√r−1/√(r+1)).
A8.42 F For nonnegative w and prefix sums P(j)≤αj+β√j for j≥m>0, α,β≥0, sum of w(i)/i for m<i≤m+k is ≤α(1+log(m+k)−log m)+2β/√m. ←A8.41
A8.43 F For real q≥5, n≥200, q≤n, ℓ≥13, (q−1)(ℓ−2)≤(3q−1)/n+2qM, and q≤13 or q≥17: contradiction if M≤13ℓ/50+16/25 in the first range and (q−1)M≤2q+41(ℓ−3)/10 in the second.
A8.44 F If n≥10^6, n!=4N, N=u^q v, u≥2, v>0 consecutive to u^q, q odd prime, M=log B_q/n, and the two A8.43 upper bounds hold for the respective exponent ranges, then q=3. Analytic upper bounds are explicit hypotheses. ←A7.2,A8.31,A8.39,A8.43
A8.45 h For every n≥4, if n!+1=m² and (m−1)/2 or (m+1)/2 is u^q with u≥2 and q an odd prime, then q=3. Written unconditional argument: A8.31 plus explicit Ramaré–Rumely and Brun–Titchmarsh estimates for n≥10^6; dual finite scan A8.36 below cutoff. Independent review pending. A8.44 is formalized, but the analytic mass-bound assembly that supplies its hypotheses is not. ←A8.31,A8.36,A8.37,A8.39,A8.40,A8.42,A8.44
A8.46 h For every fixed integer q≥3, only finitely many n≥4 can satisfy n!/4=u^q v with u≥2 and positive v=u^q±1. The proof uses the fixed-modulus factorial valuation mass asymptotic deduced from Sander (1992), Theorem 3, not moving-modulus uniformity. No explicit cutoff or independent review. ←A8.29
A8.47 F For real F,W, if F>112 log 2, 6W≤F+7 log 2 and 96W≥17F then contradiction. Applied with F=log(n!/4) and W the forced inert mass in two bands, the mass condition suffices to exclude a cubic neighbor. The scalar implication is checked in Lean. ←A8.30
A8.48 h For the fixed bands (n^(11/32),n^(15/32)] and (n^(17/32),n^(31/32)], the logarithmic mass W of primes p≡2 mod 3 with 3∤v_p(n!) is (3/16+o(1))log(n!/4). Draft proof of restricted prime-phase estimate using Vaughan and derivative order 12; numerical constants and independent review remain missing. Integer pointwise diagnostic is not an interval certificate. ←A8.30,A8.47
A8.49 h There exists one n0 such that for every n>=n0 and integer k>=3 no N=n!/4=u^k v with u>=2 and positive v=u^k±1 exists. From uniform A7.5 and A8.29; does not depend on A8.45. No numerical n0 for this all-k argument. ←A7.5,A8.29
A8.50 h For n>=2^(2^30), N=n!/4 cannot be u^3(u^3±1), u>=2. Written argument with explicit Vaughan and twelfth-derivative constants, finite Fourier minorant, and Ramaré–Rumely bounds. Analytic assembly unreviewed and not Lean-checked; enormous remaining finite gap. ←A8.30,A8.47,A8.48,A8.53
A8.51 h If p divides u in N=u^3 v with v=u^3±1>0, then the p-free part of N is a cube modulo p^3; in particular the unit is ±1 modulo 9 for p=3 and a cube modulo p for p≡1 mod 3. Mask the eligible blocks using these tests to sharpen A8.29. The Lean declaration proves the modular core given the prime-free factorization. ←A8.28,A8.29
A8.52 C For all 4<=n<=500, the exact old and refined capacity products and eligible prime lists agree between the digit-recursion and direct factorial-division methods. Original capacity leaves 45 indices; refined capacity leaves [34,40,41,347]. Six of the nine A8.21 joint survivors are rejected by the refined capacity alone. ⦿scope 4 <= n <= 500; all primes p <= n ←A8.51
A8.53 F For real n>=0, t>=2^29, F<=n*t and W>=n*((37191/204800)*t-44), one has 17F<=96W. This is only the numerical last step of A8.50; scalar source built and audited.
A8.54 D For n≥2^(2^18), N=n!/4 cannot be u³(u³±1), u≥2. The longer Type II variable and narrower bands of total width 53/100 allow third derivatives. Written derivation independently reviewed by an AI referee; the analytic estimates have no Lean proof. ←A8.30,A8.48,A8.50,A8.55
A8.55 F For real n≥0, t≥2^17, F≤nt and W≥n((657041/3840000)t−44), one has F+6n≤6W. The theorem assumes the analytic mass estimates.
A8.56 C On all 4<=n<=100000000, a prime-specific Legendre plateau sweep and an incremental smallest-prime-factor scan agree exactly on all cube, linear and joint survivor lists (integer 64-log2 weights). 225 cube survivors, largest 882902; 17 linear survivors; nine joint survivors [15,26,40,41,160,282,283,346,347]. Both exact residual methods give no hits. 497 small-index direct regression checks agree. The finite mathematical implication uses A8.29 and A8.30. ⦿scope 4 <= n <= 100000000; q=3 ←A8.21,A8.29,A8.30
A8.57 D For N=n!/4, n≥4, the forced divisor D exceeds 1. There is exactly one residue r_k≡1 mod D with r_k⁶−r_k³≡N mod D^k. For D^k>N, a solution |t|≥2 exists iff 7 min(r_k,D^k−r_k)^6≤8N. For n≥22500, k=ceil(5 log n) suffices. ←A8.23,A8.58
A8.58 F For coprime integers D,3 and x,y≡1 mod D, the values x⁶−x³ and y⁶−y³ are congruent modulo D^k iff x and y are, for all natural k. Companion lemmas give the linear and quadratic inverse congruences.
A8.59 C For the nine A8.56 survivors, composite lifting and prime-digit enumeration with CRT agree. All fail the exact necessary size test by depth two, except n=15 at depth three. ⦿scope Nine candidates 15,26,40,41,160,282,283,346,347; depths 1 to first rejection ←A8.56,A8.57
A8.60 D For primes p>3, local obstructions at n=p−2 and p−3 to 4(t⁶−t³)≡n! mod p have joint natural densities 5/9 (both fail), 1/18 (only p−2 fails), 1/9 (only p−3 fails), and 5/18 (both pass), among rational primes. ←I3.3
A8.61 D The written argument excludes n!/4=u³(u³±1), u≥2, whenever log n≥13500, hence for all n≥2^20000. It uses the summed separation weights, a Fourier coefficient norm and explicit progression estimates. Independently AI-reviewed; analytic assembly has no Lean proof. ←A8.30,A8.54,A8.62
A8.62 F For n≥0, t≥13500, F≤nt and W≥n((12951323/76800000)t−6), one has F+6n≤6W.
A8.63 P For a rational prime p, p=x^2+27y^2 for integers x,y iff p is 1 modulo 3 and 2 is a cube modulo p. Wewers, university lecture notes (2014), Corollary 3.5.13, statement and proof inspected; published is the repository source-read status. ⦿src Stefan Wewers, Algebraic Number Theory, Ulm university lecture notes, version 9 February 2014. Corollary 3.5.13 and proof, printed page 119; provisional/incomplete notes, source-read status only
A8.64 D Let p>3 be prime, 3 divide p-1 and 2^((p-1)/3) not equal 1 modulo p. At n=p-1 there is no signed solution n!=4(t^6-t^3). For N=n!/4 and the full A8.57 divisor D, 7*min(r_k,D^k-r_k)^6>8N whenever D^k>N; for n>=22500, k=ceil(5 log n) suffices. Unconditional; cubic subclass only. ←A8.57
A8.65 D If q>=1, 3 does not divide q and p=3q^2+1 is prime, then n=3q^2 has no cubic adjacent factor of n!/4, for either sign. Uses the classical cubic-residue criterion A8.63 and an elementary proof of uniqueness of the required prime representation. No infinitude claim for these prime values; unconditional and restricted to the cubic subclass. ←A8.63,A8.64
A8.66 D For n=3*2^m with integer m>=6, the full forced divisor contains 2^(n-4) and D^(m+1)>n!/4. If n satisfies A8.64, its forced size inequality fails at k=m+1 and all later depths. In particular this holds for n=3*4^h, h>=3, n+1 prime. The subfamily 13<=h<=9500 lies wholly in 10^8<n<exp(13500); h>=25 is also above 10^15+10000. No earlier-depth claim. ←A8.57,A8.64,A8.65
A8.67 C Seventeen selected p=3*2^m+1 are independently certified prime by Proth/Python and full Lucas/GMP C++ methods. Full cubic residues agree: fifteen exclude the cubic subclass, eleven are even-m square-family instances, and m=41,209 are passing controls. All fifteen are in 10^8<n<exp(13500), thirteen above 10^15+10000. Exact exponent margins certify decision depth m+1; no huge factorial or forced root was computed. ⦿scope m in {30,36,41,66,189,201,209,276,353,408,438,534,2208,2816,3168,3189,3912}; p=3*2^m+1; selected inputs only ←A8.64,A8.66
A8.68 D For each K>=3, N=26*3^(3+2^(K-2)) has full D=2, no signed cubic solution and s_K=3; for each K>=2, N=28*3^(3+2^(2K-2)) has full D=4 and the same properties with representative -3. These nonfactorial families pass the necessary size test at arbitrary prescribed depth. Separately N=16777972,D=4,k=12 has a unique small representative -3 and passes despite M=N-756, but f(-3)!=N. Unitarity gives only s_2>=D-1 without further arithmetic. ←A8.57
A8.69 C Sieve/Legendre plus composite-digit lifting and direct factorization plus full-derivative Newton doubling agree on all 27 canonical roots at depths 1..3 for [15,26,40,41,160,282,283,346,347]. First rejection is 3 at 15 and 2 at the others. Both methods agree on 15 nonfactorial constant-distance cases, seven unique-candidate false positives and one next-depth exact-decision transition; complete payloads are byte-identical. No additional factorial range is scanned. ⦿scope 27 roots for nine A8.59 indices at k=1,2,3; 15 explicit nonfactorial family parameters; seven nonfactorial unique-candidate false positives; one next-depth transition ←A8.57,A8.59,A8.68
A8.70 F If p is prime, 3 divides p−1 and 2^((p−1)/3) differs from 1 modulo p, then 4(t^6−t^3) differs from −1 modulo p for every t. The companion theorem excludes the corresponding signed integer equation at n=p−1.
A8.71 D For L=log n>=18, log D>(n/3)log(L/2); for L>=32, log D>(n/3)log(16L). Thus the corresponding ceil(3L/log(L/2)) or ceil(3L/log(16L)) guarantees D^k>N, an exact-decision depth under A8.57. If the cubic equation is excluded independently, the size test fails by that depth. Written unconditional proof using Bennett et al.. ←A8.57
A8.72 D For fixed d=p-n>=1, the natural density of primes giving cubic obstruction is 1/3 at d=1, 2/3 at d=3, and 11/18 for d=2 or d>=4 unless w^3-3w=-4(-1)^d(d-1)!-2 has an integer solution, in which case 2/3. Kummer classes of the two discriminant roots give an exact trace criterion. ←A8.60,A8.64
A8.73 C For d=2..512, both integer cube bracketing and independent monotone polynomial search find zero hits of w^3-3w=-4(-1)^d(d-1)!-2. Both pass 588 signed trace and neighbor controls. This verifies the integer test only, not the general field argument. ⦿scope d=2..512; 511 trace targets; signed 3<=|w|<=100 with exact and +/-1 targets (588 controls) ←A8.72
A8.74 D For fixed H>=3, with E_H the number of trace hits at d=4..H, the count of distinct cubic-witness indices in [X,2X) is asymptotic to (11H-4+E_H)X/(18 log X), and those with a cubic witness but no ordinary square witness in the same window to (2H+5+E_H)X/(18 log X). A8.73 gives E_H=0 through 512. Fixed H only. ←A8.72,A8.73,B3.9
A8.75 C For every n=1000000000010001..1000000000040000, two methods agree on the first cubic and square witness offsets within 2048. Maximal cubic offset 842, maximal ordinary square offset 929; both unexcluded lists empty. Ordinary nonsquare witnesses separately exclude unrestricted solutions on this interval. 905 exact primes; complete rows byte-identical. No result claimed for the larger incomplete attempt. ⦿scope n=1000000000010001..1000000000040000, inclusive; prime offsets 1..2048 ←A8.64,B3
A8.76 D For every n with natural logarithm at least 5500, neither orientation of n!/4 = u³(u³ ± 1) is possible for u ≥ 2. The two-band third-derivative proof tightens the reviewed logarithmic cutoff of 13500 in A8.61. A8.77 verifies the scalar bounds. ←A8.30,A8.61,A8.77
A8.77 C Two rational exponential upper enclosures certify normalized scalar margin over 1/6+1/5500 greater than 1/10000. Floor(10^9 times margin) is 116664 and 116704 respectively. Checks the derivative constants, monotonic hypotheses, band and AP-error margins; not an independent proof of analytic assembly. ⦿scope T=5500, H=2^19, two fixed rational bands and all 3 leading-coordinate error groups; explicit uniform monotonic checks
A8.78 D For N>0 not a q-th power, q an odd prime, put Delta=1+4N. If Delta is nonsquare, E=Q(sqrt(Delta)), K=E(zeta_q), and k=[K:Q], the two discriminant roots have independent q-power classes over K, and natural prime obstruction density for t^(2q)-t^q=N is 1/2+(q-1)^2/(q^2*k). A rational-denominator argument excludes equal classes via the monic trace polynomial. If Delta is square and neither signed root is a q-th power, density is (q-1)/q^2; otherwise there is an integer solution and no modular obstruction. For factorial N=n!/4, n>=4, q=3 the densities are 11/18, 2/9, and 0 respectively. Local-global criterion in this polynomial family, not a proof of absence of solutions. ←A8.72
A8.79 D Write m=d-1. The exceptional equation is (w-1)^2(w+2)=4*(-1)^m*m!. For m>=4, each prime-power block of odd exponent in 4m! except p=3 divides w+2; when v_3(m!) is even and >=4, the block 3^(v_3(m!)-2) also divides w+2. Their product B must satisfy B^3<=16m!. A11.3 gives asymptotic odd-exponent mass 1/2 versus necessary <=1/3+o(1), so only finitely many trace exceptions are possible. Non-effective eventual bound; no global finite classification. ←A8.72,A11.3
A8.80 C Two exact prime-valuation capacity scans agree on the same 203 survivors for m=4..10^7 and m=4..10^8; largest 174241. Independent GMP factorial/cube-root substitution and trial-prime Wilson plus exhaustive modular enumeration reject all survivors and m=1,2,3 (206 cases); maximum first modular witness offset 145. Thus no integer trace solution for d=2..100000001. This is a trace equation scan, not a Brocard solution scan. ⦿scope m=1..100000000; trace offset d=m+1 ←A8.79
A8.81 D For p>3 the three residues -1,1,-1/2 for 4(t^6-t^3) fail in precisely zero, two or three of the tests, never one. Joint natural densities of failure sets empty, {2,3}, {1,3}, {1,2}, {1,2,3} are 5/18,7/18,1/9,1/18,1/6 respectively. Uses common sqrt(2), two independent Kummer coordinates and Chebotarev; actual factorial indices require n>=4. ←A8.60,A8.72,A8.73
A8.82 C Two exact field/quotient-ring modular tests and Proth plus full Lucas primality certificates agree on the three-offset patterns at all 17 primes of A8.67. Exhaustive signed residue controls agree at all 301 primes 5..2000. In addition to the 15 prior offset-one exclusions, obtain 19 distinct offset-two/three cubic exclusions with n=3*2^m+1-d; all 10^8<n<exp(5500), 15 above 10^15+40000. Ordinary square test passes at these particular witness primes; no general Brocard exclusion. ⦿scope 17 selected primes from A8.67 and all 301 primes 5..2000 ←A8.67,A8.81
A8.83 D For m>=6, n=3*2^m-1 or 3*2^m-2 with m not congruent to 2 mod 3, 2^v_2(n!/4) divides forced D and D^(m+1)>N. This gives exact-decision rejection depth <=m+1 for 13 of the 19 new certified exclusions; the six others retain the general A8.57 bound. All 13 exponent inequalities checked exactly. No claim of first failing digit. ←A8.57,A8.82
A8.84 ? For every number field L, every nontrivial zero of its Dedekind zeta function with real part strictly between zero and one has real part 1/2. Unproved hypothesis; stronger than Dirichlet GRH as used here. Conditional deductions A8.85 and A8.86 explicitly require it.
A8.85 D Assume A8.84. For n>=4 with n!+1 square but neither normalized adjacent factor a cube, there is an unramified prime n<p<=(370n+600)^2 obstructing the cubic equation. Construct degree <=36 Galois field from coprime cubefree roots and sqrt(primorial); absolute discriminant <=3^90*4^18*rad(6N)^66. Apply explicit Bach-Sorenson Chebotarev. Combined with B3.11 for nonsquare discriminant gives conditional polynomial witness ceiling for every cubic nonsolution, not a classification of all indices. ←A8.78,A8.84,B3.11
A8.86 D Assume A8.84. For H=floor(X^(1/3)), X integer tending to infinity, average witness counts per n in [X,2X) are asymptotic to (11/18)H/log X, and for cubic failure with quadratic pass at the same prime to (1/9)H/log X. The liminf proportions with at least one such witness are >=11/18 and >=2/9 respectively. Uniform Chebotarev via degree <=36 and log discriminant O(d log(2d)), finite exceptional offsets by A8.79, L1 prime short-interval concentration. Not absence of quadratic witnesses elsewhere, density one, or universal coverage. ←A8.72,A8.79,A8.84
A9 h Square-cofactor equation n! = s²(x²−1) — Precise generalization: s = 1 is the original equation.
A9.1 F a² | n! for 0 < 2a ≤ n; if a² | F then F+a² = z² iff z = ax for some x with F+a² = a²x².
A9.2 F Coordinates of z³; gcd(A, 4A+3) = gcd(A, 3).
A9.3 F F = A(su)², v_p(u) = v_p(k) assumed: p^{v_p F} | A(sk)².
A9.4 F Ordered inequalities forcing log s ≥ L/8 − 3e/4 at index 3.
A9.5 F s²A^k ≤ F, O ≤ A(sk)², D ≤ A give O·D^{k−1} ≤ F·k².
A9.6 F 10! = s²(x²−1) only for (15,127), (240,8).
A9.7 h For large n, index ≤ 2 when s ≤ (n!)^{1/8−η}; always index ≤ (1/(2 log 2)+o(1)) log n. ←A5.3,A9.3,A9.5
A9.8 C 16 triples (n,s,x) for 4 ≤ n ≤ 35, the last at n = 27. ⦿scope 4<=n<=35; positive s and x>=2
A9.9 F y(u^i) | y(u^j) iff i | j.
A9.10 F n! = DY², D squarefree, (m,Y) = 1st or 2nd power of the fundamental Pell solution, n! = s²(x²−1), x ≥ 2: s = 1 or sx = m+1. ←A6.8,A9.9
A9.11 h At a large solution, the number of representations n! = s²(x²−1) equals the number of divisors of its Pell index. ←A6.14,A9.10
A9.12 D Unconditionally limsup M(n)/sqrt(log n)<=sqrt(2*zeta(2)*zeta(3)/(zeta(6)*log2))=2.3681287722..., where M(n) counts positive n!=s²(x²-1). Complete LCM/totient and fixed-band PNT proof. Finite-range assertions are separate in A9.18. ←A9.9,A9.17
A9.13 D For n!=D Y² with nonzero squarefree D and Y>0,s>0,x>=2, n!=s²(x²-1) iff there is a positive Pell y with Y=sy and first coordinate x. ←A9.10
A9.14 D If Y is the K-th fundamental integer-coordinate Pell denominator, each n!=s²(x²-1) is equivalent to a unique positive j|K with x=x_j and Y=s y_j. ←A9.9,A9.13
A9.15 D For a Pell point u and integer Y, if every positive j with y(u^j)|Y has j<=2, that set is empty, {1}, or {1,2}. ←A9.9
A9.16 D Assuming Brocard.AbcBound, exists N such that for every n>=N all positive n!=s²(x²-1) have integer-coordinate Pell index at most2, hence at most2 representations. For integer B>=max(1,K_(1/100)), 2^100 D_n^150>=B^100 rad(n!)^101 is a sufficient pointwise condition. No numerical B or N is asserted. ←A9.13,A9.15,A9.19,E1.1
A9.17 D For finite divisor-closed S, lcm(y_k:k in S)=product(C_k:k in S), C_k=product_(d|k)y_d^mu(k/d) positive integers. For S={k:y_k|Y}, M>=1, sum_(k>1 in S)phi(k)<=[log(Y/y1)+(M-1)/(4D y1²)]/log(alpha). ←A9.9
A9.18 C For4<=n<=5000, n!=s²(x²-1),s>=1,x>=2 has exactly16 representations on14 indices; no representations28..5000, last n27, maximum multiplicity2 at7,10. Two exact full-range algorithms agree; independent square-divisor enumeration agrees through50. ⦿scope 4<=n<=1000; direct square-divisor validation through50 / 4<=n<=5000 (4997 indices); independent square-divisor enumeration4..50 ←A9.13
A9.19 D For natural D,R,B,x, 16D³<x², (x+1)^100<(2B)^100R^101 and B^100R^101<=2^100D^150 are inconsistent. Exact rational helper proves (3/2)(H32-H16)-101/100=18289200427/2750543864640>0.
A9.20 h Assuming Brocard.AbcBound, uniformly for sufficiently large n all a>=1,b>=2,q,k>=2 with n!=a^q(b^k-1) have (q,k) in {(2,2),(3,2),(4,2),(5,2),(6,2),(2,3),(2,4),(3,4)}. Necessary only; no numerical cutoff. ←A9.23,E1.1,E1.8
A9.21 h Assuming ordinary abc, eventually a cube square-cofactor has integer-coordinate Pell index 1; cofactor perfect powers of exponent>=4 are impossible, and if the cofactor is a square or cube the trace is not a perfect power. For arbitrary cofactor trace powers of exponent>=3 are impossible. ←A9.16,A9.20
A9.22 h Assuming ordinary abc, eventually any cofactor representation at D_n congruent to 5 mod8 requires D_n to be Eisenstein: no odd A,B solve A²-D_n B²=4. Half-integral norm-one generator forces an integral index divisible by 3 in the maximal order. ←A9.16
A9.23 h For rational n>0,L, the hypotheses 17*n/100<=L and (2997/1000)*L<=101*n/200 are inconsistent. Scalar certificate only.
A9.24 C For 4<=n<=30 and a,b,q,k>=2, n!=a^q(b^k-1) has exactly 23 tuples, last n=27. With a=1, separately the only (n,b,k) are (4,5,2),(5,11,2),(7,71,2); q arbitrary. ⦿scope 4<=n<=30, a,b,q,k>=2; pure powers at a=1 compared separately ←A9.20
A9.25 h Unconditionally, for A>=0,H>=1 every target (e,u) of (v2(n!) mod2, odd part mod8) has count H/8 with absolute error <=12 sqrt(H) in [A,A+H). D_n=5 mod8 iff (e,u)=(0,5); at H=2^(7+24j) its prefix count is H/8+4*4096^j, proving the sqrt order is sharp. ←A9.31
A9.26 h For each fixed odd prime p each of the four local squareclasses has count H/4+O_p(H^beta) in [A,A+H), uniform in A, beta=max(1/2,log(p-2)/log p)<1. Ramified/split/inert densities 1/2,1/4,1/4 at each fixed odd p; no joint independence asserted.
A9.27 C Two methods agree on all ordered local squareclass states for 0<=n<2^20 at p=2,3,5,7,11,13,17,19,23,31; binary vector and matrix certificates agree t=0..28; all aligned dyadic blocks through length2^14 in prefix satisfy the squared discrepancy bound. ⦿scope 0<=n<1048576; p=2,3,5,7,11,13,17,19,23,31; binary finite matrices t=0..28 ←A9.25,A9.26
A9.28 h For squarefree D=5 mod8, D>=21, sqrt(D) CF first positive norm4 before norm1 iff non-Eisenstein; D=5,13 explicit witnesses. Independently the omega=(1+sqrt(D))/2 CF first positive norm-one convergent error has even denominator iff Eisenstein. Norm error equals (-1)^(i+1) Q_(i+1)/Q_0. Bounded interruption inconclusive. ←A9.18,A9.22
A9.29 C For2<=n<=85 eleven indices D_n=5 mod8; Eisenstein at37,41, non-Eisenstein at6,11,20,30,40,47,69,80,81. Two exact continued-quotient methods agree; D80=D81. Separate trial to150 unresolved at ten additional eligible indices, not classified. ⦿scope All n=2..85 (11 eligible D_n=5 mod8); bounded trial 2..150 ←A9.28
A9.30 h Assume Brocard.AbcBound. For cofactor rep Pell index k, ordinary class number h_n > k sqrt(Delta_n)L(1,chi)/(2(log(4K)+(1+eps)log rad(n!))) for any fixed eps>0 and K>=1 corresponding abc constant. On unbounded admissible sequences k/2-o(1)<=n h_n/(sqrt(Delta_n)L)<=1/log2+o(1), log h_n/n->(log2)/2. No unconditional class-number estimate along factorial sequence or numeric cutoff. ←A9.12,A9.16,A9.22,E1.1
A9.31 h For seven signed four-vector recurrences, V28=4096 V4; component squares <=4*2^t for 0<=t<28; signed first-component sum at t7 for target(0,5) equals32. Scalar certificate only, not the factorial or interval theorem.
A9.32 h Real quadratic maximal order, field discriminant Delta, regulator r, principal integral I!=conjugate(I), M=norm(I). For all integer v>=2, 2r+floor(v²/2)log M>=v log(Delta/4). If log(Delta/4)/log M>=3/2, r>=log²(Delta/4)/(4log M)-log M/16. Independent multiple relations extend to a weighted box packing. Unconditional. ←A9.37
A9.33 h Assume Brocard.AbcBound. Uniformly along growing cofactor reps of Pell index k=1,2, all non-invariant principal ideal norms M obey log M/n>=c_k-o(1), c1=(5log2-2)/12, c2=(3log2-1)/4. All nontrivial relations of distinct split prime ideals have weighted l1 norm >=(c_k-o(1))n; half margin for relations modulo Cl[2]. Sharp only within relaxed scalar distance model, no existence of short relations asserted. ←A9.12,A9.16,A9.30,A9.32,A9.37
A9.34 h Assume Brocard.AbcBound. For y=Y_n/s, rho=prod(p|y,p not dividing D_n)p, E=y/rho<2^(1+eps)K sqrt(D_n) R_n^eps. Uniform log E/n<=log2/2+o(1); same cap for sum of v_p(y)log p over each fixed finite prime set. Odd s forces odd part of E=exp(o(n)) and v_p(s)=n/(2(p-1))+o(n) for every fixed odd p. Fixed coprime prime-pair exclusions. ←A9.13,A9.16
A9.35 h Assume Brocard.AbcBound, Pell index2. For fixed finite prime set S, retain odd p with (-D_n/p)!=1 and 2 when D_n!=7 mod8; sum retained v_p(y_2)log p/n<=(1-log2)/2+o(1). Hence v2(s)/n>=1-1/(2log2)-o(1) if D_n!=7 mod8; v3(s)/n>=1/4-(1-log2)/(2log3)-o(1) if D_n=0 or1 mod3. Odd s requires D_n=7 mod8 eventually. ←A9.13,A9.16
A9.36 C At every2<=n<=1000, both exact methods agree on epsilon_n<=rad(n!)^e for e=1..16, fundamental maximal-order unit of either norm. 15,984 threshold classifications. Reg(K_n)>13log R_n for42..1000 and >16log R_n for44..1000. No tail assertion. ⦿scope 2<=n<=1000, integer thresholds e=1..16 for maximal-order fundamental unit ←A9.28
A9.37 h For d,r,m rational, d>=6931/10000, each system r<=10001/10000,m<=122/1000,5d<=2r+12m and r<=5001/10000,m<=269/1000,3d<=2r+4m is inconsistent. Exact finite diagnostics on 182 fields and 1,306,332 packing tests; draft scalar lemma only.
A10 h Squares near the root m — Which w² can lie close to a solution m.
A10.1 F w² = m+c and neither c±1 a square mod p ≤ n is impossible.
A10.2 F For u ≥ 1, c = u²±1, n ≥ 12u: (w²−c)²−1 ≡ n! is solvable mod every p^k, p ≤ n.
A10.3 F n ≥ 383, 2 ≤ s ≤ 1000: m ≠ w²+s.
A10.4 F s²−1 = N+x², gcd(x,N) = 1, a Jacobi symbol of −s±1 at N is −1, m = w²+s, n!+1 = m²: n < N. ←A10.1
A10.5 F p prime with odd exponent in u > 0, n! = (w²+u)t and p ∤ t give v_p(n!) ≤ v_p(u).
A10.6 F m = w²+p+1, p | w: n! ≡ 2p mod p²; (p+k)!/p ≡ −k!.
A10.7 F For n ≥ 7, m+3 ≠ z⁶. ←A10.1
A10.8 F n!+1 = m², m = w²+p+1, p+2 ≤ n, q a proper prime divisor of p+2 with 2 nonsquare mod q: v_q(p+2) is even. ←A10.5
A10.9 F n!+1 = m², m = w²+p+1, p prime, p | w, n = p+k, j+k+1 = p: k! ≡ −2 mod p, p ≤ 2j!+1, p ≤ k!+2. ←A10.6
A10.10 F n ≥ 32, 0 < a ≤ n: 16a | n!.
A10.11 F n!+1 = m², m = w²+s, s ≥ 2, 2^(v₂(s∓1)+4) | n!: the odd part of s−1 is 5 or 7 mod 8. ←A1.1
A10.12 F Odd part 5 or 7 mod 8 gives p ≡ 5, 7 mod 8 with odd exponent.
A10.13 F n!+1 = m², m = w²+l+1, 0 < l ≤ n, odd part of l is 5 or 7 mod 8: l is a prime above n/2, 5 or 7 mod 8, dividing w. ←A10.5,A10.12
A10.14 F 64·l ≤ n³ still gives such a prime above n/2 dividing l once. ←A10.13
A10.15 F n!+1 = m², m = w²+s, n ≥ 32, 2 ≤ s < n: s = p+1 with p prime > n/2, p ≡ 5,7 mod 8, p | w, (n−p)! ≡ −2 mod p. ←A10.8,A10.9,A10.10,A10.11,A10.13
A10.16 F n ≥ 32, m = w²+s, s ≥ 2: 2s > n+2. ←A10.15
A10.17 h For n ≥ 383, every lower shift 2..10^8 is excluded by a prime ≤ 383, and every upper shift in that range other than u²±1 by a prime ≤ 379. ←A10.1
A10.18 h For a solution with n > 1000: m − ⌊√m⌋² > max(10^8, n/2+1). ←A8.9,A10.16,A10.17
A10.19 h A lower distance s < n lies in [(n+3+J)/2, n+1−K] with J, K ~ log n / log log n. ←A10.9,A10.18
A10.20 h For a solution beyond the known three none of m+1, …, m+14 is a square; for every solution m+2 is not a square. ←A10.1
A10.21 h 981 pairs (n,p) with n ≤ 20000 pass the Wilson test, 357 also the norm test; such p have density zero. ←A10.8,A10.15
A10.22 h For a solution with m+c a square, |c| ≥ 2 and c not a positive u²±1: |c|+1 ≫ n^{1/10} (Linnik, Xylouris); under ERH log(|c|+2) ≫ √n.
A10.23 F For n! + 1 = m², m = w² + p + 1, p ≠ 0 and p | w, write w = pz. Then n! = p(p+2) + p²z²(2(p+1)+p²z²), and (n!−p(p+2))/p² = z²(2(p+1)+p²z²). ←A10.15
A10.24 F For n ≥ 32 and a Brocard root m = w²+s with 2 ≤ s < n, A10.15 supplies p prime, s = p+1, n < 2p, p ≡ 5 or 7 mod 8 and p | w. The normalized displacement A = (n!−p(p+2))/p² has A/2 square modulo p, including zero. ←A10.15,A10.23
A10.25 F For n!+1=m², m=w²+p+1, odd prime p and p|w, padicValInt p ((n!−p(p+2))/p²) = 2·padicValNat p (w/p). The totalized zero valuation convention is explicit. ←A10.23
A10.26 D For odd p, V∈Z_p with V≡2p mod p² and A=(V−p(p+2))/p², (w²+p+1)²=V+1 has a root in pZ_p iff A=0 or v_p(A) is even and its leading unit divided by 2 is a square mod p. A failed nonzero A is first obstructed modulo p^(v_p(A)+3). For (−2/p)=−1 this covers all roots; failure of the older Wilson condition is first seen modulo p². ←A10.23,A10.25
A10.27 D For every odd p, h≥1 and A mod p^h, 2(p+1)z²+p²z⁴=A has as many roots as 2y²=A. More generally the finite fibers of z²(a+pB(z²)) and ay² agree for p∤a and B∈Z[T]. A zero target has p^floor(h/2) roots; a target of even valuation 2e<h has 2p^e roots exactly when its normalized unit is a square. ←A10.23
A10.28 D The quartic image modulo p^h has 1+(p−1)/2·sum_{e=0}^{floor((h−1)/2)}p^(h−2e−1) elements. Its normalized Haar measure in Z_p is p/(2(p+1)); this is a coefficient-space statement, not an equidistribution assertion for factorial values. ←A10.26,A10.27
A10.29 C For 32≤n≤100000, prime p≡5,7 mod 8 and p+2≤n<2p, two independent complete scans agree on 4326 Wilson candidates, 1517 after companion norm, and 797 after the third digit and full local criterion. The unique singular Wilson pair is (42565,31357), with v_p(A)=1 and first failure p⁴. Historical 1001≤n≤20000 counts 981,357,188 are reproduced. ⦿scope 32≤n≤100000; p prime, p≡5 or 7 mod 8, p+2≤n<2p ←A10.8,A10.15,A10.24,A10.26
A10.30 C Every one of the 4326 Wilson candidates in A10.29 has a least A10.1 witness q≤107 with q≤n and both −p and −p−2 nonsquare modulo q. Additional exclusions beyond these shift tests are zero in 32≤n≤100000. ⦿scope 32≤n≤100000; p prime, p≡5 or 7 mod 8, p+2≤n<2p ←A10.1,A10.29
A10.31 F For odd prime p, integers A,a with p∤a and 2a²≡A mod p, every k≥0 admits z≡a mod p with z²(2(p+1)+p²z²)≡A mod p^k. The Lean statement covers finite nonsingular lifting; it does not assert uniqueness or the full singular classification.
A10.32 F For natural n,m,w,p,q,k, q prime, q | p+2 and 2 nonsquare modulo q, n!+1=m² and m=w²+p+1 imply q^k | w²+p+2 and -(p+2) square modulo q^k whenever q^k | n!. No primality or size assumption on p is needed.
A10.33 D In the A10.15 window, for each inert companion prime q | p+2 with r=v_q(p+2), v_q(n!)>r and local solubility is equivalent to r even and -(p+2)/q^r square modulo q. Failure first occurs at q^(r+1). All moduli supported on primes at most n are soluble exactly when A10.1, the complete companion conditions and A10.26 all pass. ←A10.15,A10.26,A10.32
A10.34 D For an actual A10.15 configuration, every M_r=(2r+1)p−2r², 1≤r<p, has a prime divisor q_r>n with M_r=c_r q_r and c_r positive odd below 2r+1. In particular p,3p−2,5p−8,7p−18,9p−32,11p−50 are prime, and p mod 120 lies in {47,71,77,101}. For any prime p≡5,7 mod8 a simultaneous witness divides 3p−2. ←A10.1,A10.15,A10.33
A10.35 D For natural n,m,w,t with t≥2, n!+1=m² and m+1=w²+t² imply n<2t+3. If t is odd and 3∤t, n<2t−3; if 3|t, v_3(n!)≤2v_3(t) and n≤6v_3(t)+2. Hence for n≥3 and s=t²−1, 4(s+1)>(n−3)². In the close A10.15 window p+2 cannot be square. ←A10.1,A10.15
A10.36 C On all 4326 Wilson pairs with 32≤n≤100000, two exact methods agree: 1517 old companion survivors, 1258 full companion survivors, 671 after the exceptional test, then 135, 38, 21, 7, 5 after the first five auxiliary primality tests. Every original candidate is already A10.1-excluded; no extra finite coverage is claimed. ⦿scope All4326 original Wilson pairs,32≤n≤100000; every new field and all five auxiliary values ←A10.29,A10.30,A10.33,A10.34
A10.37 C The Wilson pair (119191,115781) passes the full companion condition and has certified simple roots at all 27 odd primes through 107 plus the dyadic square certificate. It fails the exceptional test at p³ with A mod p=1348 and A/2 mod p=674 nonsquare; its least A10.1 witness is 149. Two prime-only scans through 10^6 agree on 39292 eligible primes and 46 least witnesses above 107. ⦿scope Targeted pair(119191,115781); all prime witnesses≤149; all27 odd primes≤107 / All39292 primes p≤1000000 with p≡5,7 mod8; witnesses≤1000 ←A10.26,A10.33
A10.38 D For every finite set Q of odd primes, infinitely many primes p≡7 mod8 have -p≡1 mod q for every q in Q. Consequently Q cannot supply an A10.1 witness for every prime in the exceptional residue classes. The construction asserts no factorial Wilson condition or prime pattern. ←A10.1
A10.39 h Under the hypotheses H and C of A10.34 (so for every actual A10.15 configuration), for 0≤j≤(p−3)/2 the integer N_j=p(p+2)−(p−1−2j)²=4(j+1)p−(2j+1)² has a prime divisor q_j>n, and N_j=c_j q_j with c_j odd and 0<c_j<4(j+1). In particular, for p>7, 4p−1 and 8p−9 are prime and 12p−25 is a prime or 7 times a prime. The Jacobi symbol (−p/N_j) is −1 for every odd prime p. ←A10.1,A10.33,A10.34
A10.40 P Under Dedekind GRH, for a Galois extension L/K, conjugacy class C in G, absolute discriminant Delta_L and absolute degree n_L, the unramified prime-power sum satisfies |(|G|/|C|) psi_C(x)-x| <= sqrt(x)[(log(x)/(2pi)+2)log(Delta_L)+(log(x)^2/(8pi)+2)n_L] for all real x>=1. Grenie-Molteni Theorem 1.1, equation (1.5). ⦿src L56 Theorem 1.1 equation (1.5), PDF pp.1-2: psi_C excludes ramified prime powers
A10.41 D Conditional on Dirichlet GRH B3.15, every odd prime p>=65536 admits an odd prime q<p, q not dividing p(p+2), with Legendre(-p,q)=Legendre(-p-2,q)=-1. No residue-class restriction on p. The written proof subtracts all prime-power contributions based at divisors of 2p(p+2). ←A10.40,B3.15
A10.42 C For every prime p<=65535 with p mod 8 in {5,7}, the least odd prime q<=1000 making -p and -p-2 nonsquares exists. There are 3292 rows; only (p,q)=(5,13),(7,19),(13,37) have q>=p. The maximum least witness is 137 at p=36767. Two independent complete enumerations agree. No GRH or factorial assertion is part of this finite claim. ⦿scope All primes p<=65535 with p mod 8 in {5,7}; odd witness primes q<=1000
A10.43 D Conditional on Dirichlet GRH B3.15, for natural n,m,w,s with n>=32, n!+1=m^2, m=w^2+s and s>=2, one has s>=n. Proof via A10.15, the conditional analytic tail A10.41, and finite certificate A10.42. Offsets 0 and 1 are outside the statement. ←A10.1,A10.15,A10.41,A10.42,B3.15
A10.44 h For Q(t)=(163/192)t^2+(1769/192)t+22, Q(56/5)=46337/200<256; for t>=0, Q(t)/2-((163/96)t+1769/192)>0; for u>=0, Q(56/5+u)<256(1+u/2+u^2/8). This is only scalar arithmetic, not the analytic bound or GRH.
A10.45 h Assume that every prime p>=17 with p mod 8 in {5,7} has a prime q<p making -p and -p-2 nonsquares in ZMod q. Then natural n,m,w,s with n>=32, n!+1=m^2, m=w^2+s and s>=2 satisfy n<=s. The witness property is an explicit Lean argument; neither GRH nor Chebotarev is formalized by this implication. ←A10.1,A10.15
A10.46 D Conditional on Dirichlet GRH B3.15, every n!+1=m^2 and m=w^2+s with natural n,m,w and integer s>=2 satisfies n<(64 log(s)+93)^2, equivalently s>exp((sqrt(n)-93)/64). Natural logarithms; no asymptotic qualification. A degree-four or degree-eight multiquadratic field forces all raw-radicand divisors to ramify. ←A10.1,A10.49,B3.15
A10.47 D Conditional on Dirichlet GRH B3.15, there is no natural tuple n,m,w,s with n>=100000, n!+1=m^2, m=w^2+s and 2<=s<n. Bach-Sorenson gives q<(16 log(s)+38)^2<n; raw nonresidues or a nonsquare leading unit at a squarepart divisor exclude both cases. This proof uses neither A10.15 nor A10.42. ←A10.1,A10.49,B3.15
A10.48 D Conditional on Dirichlet GRH B3.15, the natural tuples (n,m,w,s) with n!+1=m^2, m=w^2+s and 2<=s<n consist exactly of (5,11,3,2). Uses the independent analytic tail A10.47 and the existing certified finite classification P4; no new finite prime certificate is needed. ←A10.47,B3.15,P4
A10.49 P Under the ERH assumptions on the relevant Dedekind zeta functions, every specified Frobenius class of a Galois number field K different from Q is attained by an unramified rational prime q <= (4 log(Delta_K)+(5/2)[K:Q]+5)^2. Specialization to base field Q of Bach-Sorenson Theorem 5.1; ERH is an explicit hypothesis, not a proved assertion. ⦿src L40 Theorem 5.1, printed p.1729 (PDF p.13); Section 2 printed p.1720 for zeta assumptions
A10.51 P Assume B3.15. For every nontrivial finite abelian L/Q of degree d and absolute discriminant D, each Frobenius element occurs at an unramified rational prime q ≤ (4 log D + 5d/2 + 5)². Bach–Sorenson Theorem 5.1 and the Dirichlet factorization of the Dedekind zeta function. ⦿src Eric Bach and Jonathan Sorenson, Explicit bounds for primes in residue classes, Mathematics of Computation 65 (1996), 1717–1735 Section 2, p. 1720, equations (2.2)–(2.3); Theorem 5.1, p. 1729 (PDF page 13). ←B3.15
A10.52 D Assume B3.15. For every integer c with |c| ≥ 2 not of the form u² ± 1 (u ≥ 1), there is an odd prime q < (32 log(|c|+1)+84)² with c−1 and c+1 both nonsquares modulo q. Thus n!+1=m² and W²=m+c imply √n < 32 log(|c|+1)+84. ←A10.1,A10.51,B3.15
A10.53 h For every real x ≥ 262144, (32 log x + 84)² < x. This unconditional scalar estimate was checked separately from the conditional number-field argument.
A10.54 C For 2 ≤ |c| ≤ 262143, all 523262 shifts other than the 1022 positive square neighbours have an odd witness ≤ 263. Exactly eight need a prime power at max(32,|c|+1). All 682 nonspecial pairs in 8 ≤ n ≤ 31, 2 ≤ |c| < n have a prime-power obstruction supported on primes ≤ n. At n=7 the special shift 3 fails modulo 32. ⦿scope 2 ≤ |c| ≤ 262143, both signs; prime search through 512 and prime powers for the residual rows / 8 ≤ n ≤ 31 and 2 ≤ |c| < n; control n=7,c=3 modulo 32
A10.55 D Unconditionally, n ≥ 8, 2 ≤ |c| < n, c = u² ± 1 for u ≥ 1 imply (4u)²q divides n! for each prime q ≤ n. Thus (W²−c)² ≡ n!+1 is soluble modulo every positive integer supported on primes ≤ n. This uses the general simple_branch_lifts lemma in the file of A10.2, not the wrapper with n ≥ 12u. ←A10.2,A10.59
A10.56 D Assume B3.15. For every n ≥ 8 and integer 2 ≤ |c| < n, the congruence (W²−c)² ≡ n!+1 has a root for each positive modulus supported on primes ≤ n iff c = u² ± 1 for some positive integer u. For tests only at primes ≤ n, the sharp uniform threshold is 73 for signed shifts and 61 for positive shifts. Counterexamples at (7,3) (60,36) and (72,−41) prove sharpness. The roots can depend on the modulus; the converse does not assert an integer root. ←A10.52,A10.53,A10.54,A10.55,B3.15
A10.57 C For 8≤n≤72, 2≤|c|<n, excluding special shifts, exactly 305 pairs pass every prime through n (97 positive, 208 negative). All fail at 25,32 or 49. Each of {9,32}, {25,32}, {9,16,25,49} excludes all positive survivors. ⦿scope Signed 8≤n≤72, positive 8≤n≤60; 2≤|c|<n. Prime powers through 49.
A10.58 D Assume B3.15. Supplement primes through n with one fixed 7-smooth modulus M. For all n≥8 and 2≤|c|<n the surviving shifts are exactly u²±1 (u≥1) iff 39200 divides M. For 2≤c<n this holds iff 288, 800 or 176400 divides M. Minimum numbers of extra prime powers are three and two respectively, even allowing arbitrary bases tested when ≤n. Necessity is unconditional. ←A10.55,A10.56,A10.57,B3.15
A10.59 h For natural n≥8, u≥1 with u²≤n and q≤n prime, (4u)²q divides n!. This unconditional lemma is the divisibility step in A10.55; the lifting and CRT are separate.
A10.60 h For n≥8, T=n!+1 and H=c²−T, the square targets c±r in Z_p (r²=T) yield the exact first failing exponent at every p≤n. Odd singular targets are decided by v_p(H) and χ_p(2cH/p^v); at 2 the quartic test loses one bit and is decided by parity, valuation and the odd unit modulo 8. ←A10.72
A10.61 h Fix n≥8. With S_p=χ_p(2)+χ_p(−2), the local density at odd p is d_p=(3p²+(2+S_p)p+1)/(4p(p+1)), and d_2=1/3. The natural density as the integer shift range grows is the product over p≤n. ←A10.60
A10.62 h For fixed n≥8, finite-depth square densities are geometric sums, with explicit corrections at every p. If D_k is the product of depth-k local densities and D the full product, 0≤log(D_k/D)≤36·2^(−k) for k≥3. As n→∞, D_1~C_1(3/4)^(π(n)−1)log n and D~C_2(3/4)^(π(n)−1)(log n)^(−1/3), with positive constants. ←A10.61
A10.63 C For 8≤n≤40, p≤n, 1≤k≤8 and p^k≤4096, norm-valuation and independent residue-image methods agree on 508428 residue rows in 1146 modulus cases; 25675 rows also agree with literal quartic enumeration. Exact finite-depth density counts agree. ⦿scope n=8..40; p≤n; k=1..8; p^k≤4096 ←A10.60,A10.61,A10.62
A10.64 h For n≥16 and 1≤u≤n, c=u²+ε (ε=±1), the only possible failing primes are odd p|u with n/3<p≤n and χ_p(2ε)=−1. For p>n/2 first failure is p²; for n/3<p≤n/2 put u=jp, r=n−2p and L=j²−εr! mod p. A nonzero nonsquare L fails at p³; a nonzero square passes; zero is decided by the exact norm-valuation test. Every u≤n/3 passes all supported moduli. ←A10.60
A10.65 h For each ε=±1 let b_ε(n) be the least u≤n whose special shift fails a supported prime power, or n+1 if none. Then b_ε(n)>n/3 for n≥16, liminf b_ε(n)/n=1/3, limsup≤1/2, and b_ε(n) is prime for all sufficiently large n. No unconditional uniform lifting radius αn with α>1/3 is possible. ←A10.64
A10.66 C For 16≤n≤5000, 1≤u≤n, ε=±1, independent Wilson-block and Hensel-lifting methods agree on 1103668 prime-specific failures. First failing exponents 2,3,4,5 occur 807225,295123,1315,5 times. A separate all-prime replay through n=160 agrees. ⦿scope 16≤n≤160; 1≤u≤n; ε=±1; all p≤n / 16≤n≤5000; 1≤u≤n; ε=±1; all prime-specific failures in the two bands of A10.64 ←A10.60,A10.64
A10.67 h For any fixed n≥8, finitely many supported moduli cannot decide all integer shifts: arbitrarily deep first failures occur at p=3 after satisfying the finite tests. For infinitely many fixed n for each ε=±1, the same obstruction holds even within c=u²+ε with unrestricted u. ←A10.60
A10.68 h Assume B3.15. For nonspecial |c|≥2 let R=rad_odd(c²−1), U the product of odd raw divisors missing from both quadratic squareclasses. An odd simultaneous nonresidue witness q satisfies sqrt(q)<8log R+27 or +38 when U=1 (c even or odd), and <16log R+48 or +70 when U>1. A shift passing prime tests through n must satisfy the corresponding bound with sqrt(n). ←A10.51,B3.15
A10.69 h Assume B3.15. For n≥2^20 and 2≤|c|≤n²+1, full local passage is equivalent to c=u²±1, 1≤u≤n, passing the two-band tests of A10.64. In 2≤|c|≤floor(n/3)²+1 passage is equivalent simply to being special. The asymptotic radius coefficient 1/9 cannot be increased uniformly. ←A10.64,A10.65,A10.68,B3.15
A10.70 h An effective absolute constant C from Linnik gives a simultaneous nonresidue prime q<C(8R)^5 for every nonspecial |c|≥2, R=rad_odd(c²−1). For any interval of N shifts the number passing primes through n is at most (Q²+2πN)/(1+sum_{p≤Q}w_p/(p−w_p)) for 11≤Q≤n, where w_p counts forbidden residues. This gives O(sqrt(N)log N) when floor(sqrt N)≤n. ←A10.61
A10.71 h Assume ordinary integer abc with constant K_δ. For an actual solution with W²=m+u²+ε, put A=m+ε=(W−u)(W+u), B=m−ε, D=u²+2ε, g=gcd(W−u,W+u), h=gcd(B,D). Then rad(A)>((W+u)/(gK_δ))^(1/(1+δ))/rad(2u) and rad(B)>(W²/(hK_δ))^(1/(1+δ))/(rad(D)rad(W)). These are separate necessary constraints, not a numerical cutoff. ←E1.1
A10.72 h If r²=T, then (w²−c)²−T=(w²−c−r)(w²−c+r) and (c−r)(c+r)=c²−T. Lean source supplied as unbuilt draft; the p-adic and analytic arguments are separate.
A10.73 h For n≥8 and 2≤|c|<n, passage at p≤n implies c−1 or c+1 is a square in Q_p, except possibly odd p>n/2 with |c−1|=p or |c+1|=p. For n≥16 and 2≤|c|<2n this implication holds at 2 and odd p≤√(|c|+1). ←A10.60
A10.74 h For positive nonspecial c≥2, put Δ=disc Q(√(c²−1)), B=√Δ/2. There is p<c−1, p≤max(2,B), at which neither c±1 is a square in Q_p. Either 2 is such a witness, or an odd divisor p of c²−1 with p≤√(c+1) is one, or an ordinary simultaneous nonresidue q≤B exists. ←A10.86
A10.75 h For n≥8 and 2≤c<n, full factorial-supported local passage iff c=u²±1, u≥1. For n≥16 and 2≤c<2n, the same equivalence holds if Δ≤4n², including every odd c. For n≥4096 and 2≤c≤n²+1, nonspecials with Δ≤4n²/9 fail. ←A10.55,A10.64,A10.73,A10.74
A10.76 h For s≥2 some prime dividing 2(s−1) makes both −s±1 nonsquares in Q_p. If n≥8, 2≤s<n and c=−s passes fully, s−1 is a prime above n/2 congruent to 5 or 7 mod 8. This does not exclude the exceptional negative window. ←A10.73,A10.74
A10.77 C Over 2≤c≤500000, both methods agree on least raw and least ordinary nonzero-symbol witnesses for all 498586 nonspecial positive shifts. Maxima 167 and 263; raw strictly earlier in 448799. Prioritized alternatives: 333325 dyadic, 165245 ordinary within Minkowski bound, 16 small singular. ⦿scope 2≤c≤500000, prime cap 512 ←A10.74
A10.78 h For n=2p+r, u=jp, j=1,2, χ_p(2ε)=−1, singular j²−εr!≡0 mod p, a nonzero K=(j²−εr!)/p−2εr!(H_r−W_p) mod p gives first failure p⁴. For every p≥13 prime, p≡5 mod 8, both frontiers equal p at at least one of n=3p−1,3p−2; hence liminf max(b_−,b_+)/n=1/3. ←A10.60,A10.64,A10.65
A10.79 C For 16≤n≤100000, t=3p−n≤512, both methods agree on the least eligible cubic-witness prime for each sign. Found for 99422 minus, 99429 plus, and 98891 both. Direct factorial check of 2494 eligible singular edge rows through prime 10000. ⦿scope 16≤n≤100000, 1≤3p−n≤512; edge primes≤10000 ←A10.78
A10.80 h If n≥8, m²=n!+1 and w²=m+u²+ε (ε=±1, c≥2), put A=m+ε, B=m−ε, D=u²+2ε. Then M=2^(E₂−1) times every odd factorial block p^E_p for which D is nonsquare mod p^E_p divides A; B divides N=n!/M. Thus (M−ε)²≤n!+1≤(N+ε)².
A10.81 C For 8≤n≤5000, 1≤u≤32 and ε=±1 with c≥2, both methods agree: 314148 of 314559 configurations excluded, 411 unresolved; last unresolved n=614, u=21, ε=−1. ⦿scope 8≤n≤5000, u≤32, eligible signs ←A10.80
A10.82 h Let d=sf(u²+2ε), Δ=4d, χ primitive quadratic, M_d=∏_{p≤n,χ(p)≠1}p^v_p(n!). Actual special configurations require M_d|2DA. For fixed d, (2log M_d−log(n!))/n→Λ_d=L′(1,χ)/L(1,χ)+2∑_{χ(p)=−1}log p/(p²−1)+∑_{p|Δ}log p/(p−1). If Λ_d>0, log D≤(Λ_d/2−δ)n is eventually excluded for fixed d, δ>0. ←A10.80
A10.83 C Two interval methods enclose Λ_d for the 57 distinct classes from u≤32, both eligible signs; all have lower bound ≥0.203. Minimum lower endpoint d=439, [0.203,0.231]. Negative control d=2599 (u=51, ε=−1), [−0.350,−0.324]. ⦿scope u≤32 both eligible signs, u=51 minus control; 32 periods, inert cutoff 4096 ←A10.82
A10.84 h Assume Dirichlet GRH B3.15. For n≥2^38, no actual special configuration w²=m+u²+ε, m²=n!+1 with 1≤u≤32 and c≥2 exists. Effective character error and certified mass signs; finite gap after capacity scan is not covered. ←A10.82,A10.83,B3.15
A10.85 h For N consecutive shifts, prime survivors through n number O(√N(log(2N))^(2/3)) when floor √N≤n. For intervals of length O(n²), O(n(log n)^(2/3)). Use the full squarefree multiplicative denominator and Wirsing; unconditional, not individual exclusion. ←A10.61,A10.70
A10.86 h For c∈ℤ, (c−1)²−(c²−1)=−2(c−1) and (c+1)²−(c²−1)=2(c+1). Lean source is unbuilt draft; Artin reciprocity not formalized.
A10.87 P For a finite group of primitive characters with conductor f and exponent dividing k, a length-at-most-L integral form with principal coefficient ±1 has a nonvanishing prime q not dividing f of size O_{k,L,epsilon}(W^(1/4) f^epsilon), where W is the larger positive/negative weight. Pollack Theorem 1.4; unconditional. ⦿src Paul Pollack (2014), Prime splitting in abelian number fields and linear combinations of Dirichlet characters, Int. J. Number Theory 10(4), 885–903, Definition 1.3 and Theorem 1.4, author PDF pp.2–3; Section 4, pp.11–14; theorem and final comparison inspected as PDF images
A10.88 h For nonspecial signed c with |c|>=2, write R=odd radical(c^2-1), S=odd squarefree kernel(c^2-1). For each epsilon>0 there is an odd prime q with both raw Legendre symbols (c-1/q)=(c+1/q)=-1 and q=O_epsilon(S^(1/4)R^epsilon). In particular q=O_eta(|c|^(1/2+eta)) for each eta>0. Written deduction awaiting independent referee. ←A10.87
A10.89 h For every 0<delta<2 there exists N_delta such that for n>=N_delta and 2<=|c|<=n^(2-delta), prime passage, full local passage, and c=u^2±1 with u positive are equivalent. Thus actual lower-square offsets s>=2 exceed n^(2-delta) eventually. Also q<p for all sufficiently large odd primes p for the pair -p,-p-2. No numerical onset or exact finite exceptional classification; awaiting independent referee. ←A10.1,A10.2,A10.88
A10.90 h For fixed K,gamma>0, nonspecial prime-passing shifts 2<=|c|<=n^K satisfy S >>_{K,gamma} n^(4-gamma), with S as in A10.88. Written deduction awaiting independent referee. ←A10.88
A10.91 P For 0<theta<1/2 and nonprincipal primitive real characters of conductor D>=max(exp(1/theta),exp(11.2)), L(1,chi)>0.655 theta D^(-theta) with at most one exception; Tatuzawa Theorem 2. ⦿src Tikao Tatuzawa (1951), On a Theorem of Siegel, Japanese Journal of Mathematics 21, 163–178, Theorem 2, printed p.164 (indexed original theorem-page text inspected; full endpoint inaccessible at closeout) ⦿src T. Tatuzawa (1951), On a Theorem of Siegel, Japanese Journal of Mathematics 21, 163–178, doi:10.4099/jjm1924.21.0_163 Theorem 2, printed p. 164. Original theorem page reopened in the integration review: https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en#page=2
A10.92 h Replace the only nonprincipal positive character lower bound in Pollack's proof by Tatuzawa's bound. Proposed effective tail for fixed epsilon outside at most one positive discriminant, with at most one exceptional odd prime p for c=-p-1 by injectivity of squarefree kernel(p(p+2)); general exceptional offsets lie in one Pell family. Constants not tracked, independent referee pending. ←A10.87,A10.88,A10.91
A10.93 C For all 2880940 primes p<=10^8 with p mod 8 in {5,7}, the least raw odd witness q<=1000 exists; only (5,13),(7,19),(13,37) have q>=p. Maximum least q=331, first at p=42490573. Independent full/segmented prime enumeration and Euler/explicit squares agree row by row. ⦿scope Primes p<=100000000, p mod 8 in {5,7}; odd q<=1000 ←A10.42
A10.94 C For all 19999998 signed shifts 2<=|c|<=10^7, only the 6323 positive special shifts lack a raw odd witness q<=1000. Largest least q=293 at c=-6641898 for negative shifts and 307 at c=5126644 for nonspecial positive shifts. Independent residue-class marking and explicit square sets agree. ⦿scope All signed integers c with 2<=|c|<=10000000; odd q<=1000 ←A10.1
A10.95 h If p prime with p mod 8 in {5,7}, p+2<=n, n!+1=m^2, m=w^2+p+1, then p+2 is squarefree. A negative-norm Jacobi construction yields an odd prime q<p and a finite prime-power obstruction otherwise. Supplementary finite check of 1214 companions through 100000. Written proof awaiting independent referee. ←A10.8,A10.15
A10.96 h If n!+1=m^2 and there exists a prime q<=n with neither c-1 nor c+1 square in ZMod q, then m+c is not a square in the integers. Lean draft, unbuilt in closeout. ←A10.1
A11 h Factorials at n, 2n, 4n, … — Joint behaviour of exponents across dyadic indices.
A11.1 F T < p²: v_p((T/2^i)!) mod 2 is digit i of T/p.
A11.2 F Each pattern at 10000!, …, 160000! occurs at a prime in (2500, 5000]. ←A11.1
A11.3 D For each fixed s>=1, uniformly over r<2^s and 0<=a<=b<=1, the mass sum of v_p(n!) log p over n^a<p<=n^b with the specified dyadic factorial-parity profile, divided by log(n!), tends to (b-a)/2^s. In particular every fixed-s profile has complete-block share 2^(-s)+o_s(1). No uniformity for growing s is claimed. Uses Sander (1992) Theorem 2 as published input.
A11.4 D For D_n the squarefree part of n!, log gcd(D_n,D_2n)=(3log(2)/2-pi/4)n+o(n). The former growing-pattern clause is now separately stated with hypotheses in A11.19. ←A11.1,A11.13,A11.17
A11.5 D For 2 ≤ a < b: D_a = D_b iff b = a+1 is a square. ←A5
A11.6 F For natural x,r,s with r<2^s, equality of all s quotient-parity digits of x and r is equivalent to x mod 2^s=r.
A11.7 F For prime p with T<p², the parities of (floor(T/2^i))!, 0<=i<s, equal the bits of r<2^s iff floor(T/p) mod 2^s=r. ←A11.1,A11.6
A11.8 F If every r<2^s has a prime p with T<p² and (2^s+r)p<=T<(2^s+r+1)p, every profile occurs, with T<2^(s+1)p and 2^s p<=T. ←A11.7
A11.9 F For natural T,j,p with j>0: jp<=T<(j+1)p iff T/(j+1)<p<=T/j over the rationals.
A11.10 F For prime p with 2n<p², both v_p(n!) and v_p((2n)!) are odd iff floor(2n/p) mod 4=3. ←A11.1
A11.11 F For prime p with 2n<p², both factorial valuations are odd iff some j>=0 satisfies (4j+3)p<=2n<(4j+4)p. ←A11.10
A11.12 F For natural q,T,k with q>0, k<2q and (2q)^59<=T^19, one has k^19(k+1)^40<T^19. This is the scalar comparison used at prime-interval exponent 21/40.
A11.13 D For fixed s>=1, A=2^(s-1), q=2A and 0<lambda<=A, profile r has logarithmic weight n C_{s,r}(lambda)+o(n), where C is the explicit clipped quotient-cell series in (8); every coefficient is positive and their sum is lambda. ←A11.7
A11.14 D For restricted primes p<=n, theta(x)<=Cx and |theta(x)-x|<=delta x on [n/M,n] imply |W/n-c|<=C sqrt(A/n)+delta(2+log M)+(C+1)/M, M>=2 integer; c>1/(6A) gives the displayed relative bound. A finite clipped-endpoint bound also handles arbitrary cutoffs. ←A11.7,A11.13
A11.15 D Let R=515/(sqrt(546)-sqrt(322))². For each fixed 0<c<1/sqrt(R), W/(n c_{s,r}) and N/(c_{s,r} n/log n) tend uniformly to 1 over A=2^(s-1)<=exp(c sqrt(log n)) and every r<2A. Weights and prime counts use p<=n. ←A11.14,A11.16
A11.16 D For c=A sum_{j>=0}1/((k0+qj)(k0+qj+1)), q=2A, first-J sum P and K=k0+qJ, J>=1: P+1/(2K)<=c<=P+1/(2(K-q+1)). Restricted coefficients satisfy c>1/(6A).
A11.17 D The four restricted coefficients for profiles 00,01,10,11 are 2-pi/4-3log(2)/2, pi/4+log(2)/2-1, pi/4-log(2)/2, 3log(2)/2-pi/4. The full-universe 01 coefficient adds 1. Hence log sf((2n)!/n!)~pi n/2 and log lcm(D_n,D_2n)~(3log(2)/2+pi/4)n. ←A11.13,A11.16
A11.18 D For q=2^s, G_s=gcd(D_n,...,D_{2^(s-1)n}), log G_s~g_s n at fixed s, with pi²/(12q)<g_s<=pi²/(12(q-1)). If s(n)->infinity in the A11.15 range, log G_s(n)~pi² n/(12*2^s(n)). ←A11.13,A11.15
A11.19 D If every x>X0 has a prime in [x-x^alpha,x], 0<alpha<1, then n>=max(4,4X0) and q=2^s<=2^(2alpha-3)n^(1-alpha) realize all profiles at distinct primes in (n/4,n/2], with p²>qn/2. BHP gives alpha=21/40, hence q<=2^(-39/20)n^(19/40), equivalently 2^78 q^40<=n^19; X0 has no numerical value supplied here. ←A11.7,A11.8,A11.9,A11.12
A11.20 D Under A11.19, every nonempty product of the s dyadic factorials has at least 2^(s-1) distinct odd-valuation primes in (n/4,n/2]; its squarefree part is greater than (n/4)^(2^(s-1)). ←A11.19
A11.21 C Complete prime lists agree for 1<=n<=300, 1<=s<=5, both p<=n and p<=2^(s-1)n (3000 cases), and for n=1000,10000,100000 with s=2,3,5 and p<=n. The large-prime quotient formula agrees in every tested case. Rational coefficient enclosures and integer log brackets accompany the tables; displayed decimals are diagnostic. ⦿scope n=1..300, s=1..5, two prime universes (3000 cases); n in {1000,10000,100000}, s in {2,3,5}, p<=n (9 tables) ←A11.7,A11.16
A11.22 C For every 4<=n<=60000 and every s>=1 with 2^78*(2^s)^40<=n^19 (266955 pairs, 2^s up to 32), every length-s parity profile of n!,(2n)!,...,(2^(s-1)n)! occurs at a prime in (n/4,n/2], and every prime of that band has p^2>2^(s-1)n. Finite check; A11.19 gives this only above an unspecified threshold. ⦿scope 4<=n<=60000, every s>=1 with 2^78*(2^s)^40<=n^19 (266955 pairs) ←A11.7
A12 h Arithmetic derivations on adjacent factorial factors — For N=n!/4=a(a+1) and m=2a+1, an integer-valued Leibniz derivative with D(a)=D(a+1) satisfies D(N)=mD(a) and N/rad(N) divides D(a). The proposed short-vector obstruction remains open. ←A1.1
```

### B | Modular methods (86)

```text
B h Exclude n by showing n!+1 is not a square modulo something.
B1 h Fixed moduli — What a fixed modulus can and cannot exclude.
B1.1 F For n ≥ M > 0, n! + 1 ≡ 1 (mod M).
B1.2 D For every n>=4 and positive Q whose prime divisors are at most n, n!+1 is a square modulo Q, with no bound on the prime-power exponents. Equivalently it is a square in Z_p at every prime p<=n. ←B1.1
B2 h Moving prime moduli — Use primes just above n as moduli (quadratic-residue sieve).
B3 F Wilson reduction for a prime above the index — For p=n+k prime and k≥1, n!+1 is square modulo p exactly when (k−1)!((k−1)!+(−1)^k) is square modulo p, including zero residues.
B3.1 ? Research question: specify a growth bound H(n) so every sufficiently large index already assumed a nonsolution has a witness prime n<p<=n+H(n). Such a bound controls certification cost; its nonsolution premise does not prove all n>=8 are nonsolutions. The universal H(n)=n test from n=8 is refuted by B3.18, while eventual versions remain separate.
B3.2 F For every H,T there exists n≥T such that for all 1≤j≤H, n+j is composite, n+j divides n!, and n!+1≡1 modulo n+j. ←B3.5
B3.3 C For 0≤n≤100000 outside {4,5,7}, a prime q in (n,n+215] witnesses that n!+1 is nonsquare modulo q. The width 215 is necessary at n=99888, whose first witness is q=100103. ⦿scope 0..100000 inclusive, all primes n<q≤n+256 ←B3
B3.4 h If q = n+1 is prime, a solution needs (q−1)! + 1 ≡ 0 mod q².
B3.5 F If n≥8 and m is composite with 2≤m≤2n, then m divides n!.
B3.6 D For integer X≥8 and 1≤H≤X, at least X−H(π(2X+H)−π(X))−O(X^(33/34)) nonsolutions n in [X,2X) have n!+1≡1 mod m for every positive m≤n+H. Their proportion tends to one for H=o(log X), with liminf≥1−c when H=floor(c log X), 0<c<1. ←B3.5
B3.7 C The first n outside {4,5,7} with no prime nonresidue witness in (n,n+256] is 462915. Its first prime witness is 463181, at offset 266. The dual scan covers every n from 0 to 462915. ⦿scope 0..462915 inclusive, all primes n<q≤n+320
B3.8 F For n=462915, n!+1 is nonsquare and for every positive m≤n+265 its residue is a square modulo m. The companion declaration gives residue 17390, a nonsquare at the prime 463181 of offset 266. ←B3,B3.5
B3.9 D Unconditionally for each fixed integer D≥2, the number of witnessed n in [X,2X) and the incidence count are each asymptotic to (D−1)X/(2 log X). ←B3
B3.10 D Under Dirichlet GRH, D=floor(c log X) gives witness incidence count asymptotic to cX/2 and limsup distinct witnessed fraction ≤min(1,c/2). ←B3,B3.15,C5.1
B3.11 D Under Dirichlet GRH any nonsquare L=n!+1, n≥4, admits a prime n<p≤3(log L)² with (L/p)=−1. If L=d r² with d squarefree, a separate application gives d>exp(sqrt(n/3)). ←B3.15
B3.12 D The Jacobi probe from P(n,n!) equals the one from P(n,−1), using positive odd parts. A positive quadratic modulus below (n+1)² isolates at most one prime >n.
B3.13 h A fixed Wilson window and finitely many n²+a⁴ probes admit infinitely many common residue-one indices. For n²+1 and width o(log X), a positive dyadic proportion of nonsolutions pass all probes unconditionally. ←B3.5,B3.6
B3.14 C For 41≤n≤2000 six quadratic moduli give negative symbols at 1855 indices; combined with the width-eight Wilson window they cover 1901 of 1960. ⦿scope 41≤n≤2000, six shifts, 11760 comparisons ←B3.12
B3.15 ? Every zero of every Dirichlet L-function L(s,χ) in the strip 0<Re(s)<1 has real part 1/2. It would follow from the ERH over number fields of the December 2026 announcement, which has no claim node and whose statement was not opened.
B3.16 X Proposed assertion: every n>=8 admits a prime n<p<=2n for which n!+1 is a quadratic nonresidue, or is zero modulo p and nonsquare modulo p^2. Even the version permitting arbitrary powers of these primes fails. ⦿reason B3.18 gives n=12,15,23, each a nonsquare but square modulo every positive modulus supported on primes <=2n. This refutes the asserted range from n=8; it does not refute an eventual theorem with a larger separately specified threshold. ←B3.18
B3.17 D For A>0 and odd prime p, write A=p^v*u with p not dividing u. A is square modulo every power of p iff v is even and u is square modulo p. Otherwise its first failing exponent is exactly v+1.
B3.18 D For each n in {12,15,23}, n!+1 is not an integer square but is a square modulo every positive modulus whose prime divisors are at most 2n. Exact residues, singular valuation/unit data and exterior nonresidue certificates are recorded. ←B1.2,B3.17
B3.19 C Two independent methods agree on all 72576 pairs (n,p) with 8<=n<=1000 and n<p<=2n prime. Prime-test survivors are {12,14,15,23}; prime-square and all-prime-power survivors are {12,15,23}. Of 268 zero residues, 266 have valuation one; (12,13) and (562,563) have valuation two and opposite unit-square outcomes. ⦿scope 8<=n<=1000; all primes n<p<=2n; 72576 pairs ←B3,B3.17
B3.20 h For a prime p and natural A,u, if A is congruent to p^2*u modulo p^3 and u is nonsquare modulo p, no natural square is congruent to A modulo p^3. Companion declarations certify that 23!+1 passes 47^2 but fails 47^3 and 562!+1 passes 563^2 but fails 563^3. This formal claim covers the cubic core, not the whole p-adic criterion B3.17.
B4 h Quadratic reciprocity exclusions — Infinite families of n excluded by reciprocity.
B5 h Character matrices — Quadratic characters give linear conditions on the split.
B5.1 h If the F₂ character matrix M_n has zero kernel, n!+1 is not a square. ←A1.1,A3.1,B5.2
B5.2 F x=0 with s=0, or x=1 with t−s=c, gives s = (t−c)x.
B5.3 F The stated n=8 equations over F₂ force all four variables to 0. ←B5.1
B5.4 h Among 4 ≤ n ≤ 500 the matrix has full rank exactly at n = 8, 9, 13, 27. ←B5.1
B5.5 h M_n may relate to Rédei matrices and genus theory.
B5.6 F For any character, both cases of a block combine into one linear row. ←B5.2
B5.7 h Even-exponent blocks can be eliminated; d = squarefree part of b, d = 1 iff even index. ←A6.16,B5.1
B5.8 h If D ≡ 3 mod 4, 4 | n!/4 and the 4-rank of Q(√−D) is 0, a solution has even index. ←B5.7
B5.9 h For 475 ≤ n ≤ 4000 the projected kernel is zero, so a solution would have even index. ←B5.7
B5.10 h Split-prime rows alone leave ≥ (2 log 2 − 1 + o(1))·π(n) dimensions.
B5.11 h The square classes of b are at most |C/(2C+C[2]+S_n)|, S_n from small split primes. ←B5.7
B6 h Higher-order characters — Characters of order dividing H at each prime-power block.
B6.1 h For fixed even H, false assignments pass on a set of lower density ≥ 1/(2H); all the constructed ones have b < a.
B6.2 h For 4 ≤ n ≤ 350 only the true solutions pass; n = 787 has the false survivor b = 2^780. ←B5.6
B6.3 h If a 2026 joint-distribution preprint holds, false survivors occur for almost all n. ←B6.1
B7 h Primes near 2n — Reflection around the midpoint of (p−1)!.
B7.1 F p = 2h+1: (−1)^h (h!)² ≡ −1.
B7.2 F n!+1 is no square if 2n+3 is prime ≡ 7 mod 12, or 2n+5 prime ≡ 5 mod 12 (n>0). ←B7.1
B7.3 F p = 2h+1 ≡ 1 mod 4: (h+3)!+1 is a square mod every p^k. ←B7.1
B7.4 F Identities for the other two exceptional shifts.
B7.5 F ((2s−1)!!)² + 4^s is a square iff s = 2, 3.
B7.6 h Four rules give 18,033 certificates at 17,488 indices 4 ≤ n ≤ 100000. ←B7.2
B7.7 h Their union has (2+o(1))·X/log X indices up to X. ←B7.2
B7.8 h For a fixed shift s ∉ {2,3}, both candidates are nonsquares for density 1/8 of primes. ←B7.1,B7.5
B8 h Second Legendre matrix (doubled case) — Constraints on the squarefree part of t when b = t².
B8.1 F p ≡ 1 mod 4, t = cr², t² ≡ 1: (c/p) = 1.
B8.2 F Odd exponent of p in at² with a+1 = t² gives t² ≡ 1 mod p.
B8.3 F a+1 = t² = (cr²)², p ≡ 1 mod 4 with odd exponent: (c/p) = 1. ←B8.1,B8.2
B8.4 h Full column rank makes b a fourth power, so a large doubled solution needs a nonzero kernel. ←A6.9,B8.3
B8.5 ? Eventually the blocks in the kernel support weigh at most c·log(n!/4) with c < 1/4. ←B8.4
B8.6 h Rows (log 2/2+o(1))π(n); columns (π/8 − log 2/4+o(1))π(n).
B8.7 h Full column rank for 666 ≤ n ≤ 10000; nonzero kernel last at 664, 665. ←B8.3
B8.8 F p prime ≡ 3 mod 4, t = cr², t² ≡ 1 mod p: t ≡ (c/p) mod p.
B8.9 F p ≡ 1 mod 4, p | t, p ∤ r, t = kcr², k ≠ 0, k²U = t²(t²−1): (−U)^((p−1)/4) ≡ (c/p).
B8.10 F 2p ≤ n < 3p, n < p²: v_p(n!) = 2.
B8.11 F ≤2^R signatures, peaks C(P,j), second moments ≤ B: C(|Q|,k)·C(P,j)² ≤ 2^R·B.
B8.12 h With the new rows only n = 7, t = 6 survives 4 ≤ n ≤ 10000. ←B8.8,B8.9
B8.13 h Terminal-submatrix rank ≫ n^{1/2−η} log n. ←B8.10,B8.11
B8.14 h Full column rank for 577 ≤ n ≤ 16000 and at 20000, 50000, 100000, 200000.
B8.15 h Under GRH, two distinct kernel words differ in ≫ √n/log² n places. ←B8.13
B8.16 h For N=n!/4, E the even-exponent block product, and L the product of minimum block weights of pairwise disjoint odd supports in the row space of H, E²≤NL² excludes b=t², b(b−1)=N. ←B8.3,B8.17
B8.17 F For N,E,b,L natural, b,L>0, N+b=b², bL≤E, E²≤NL² are inconsistent.
B8.18 C For 4≤n≤2000, even capacity leaves 849 indices, rank-only leaves 64, and both disjoint odd-row packing and exact weighted kernel optimization leave the same 41. ⦿scope 4 ≤ n ≤ 2000, inclusive ←B8.16
B8.19 h For a doubled solution and a fixed kernel support S, t=Uk with k a unitary divisor of V. Forced lower primes p≡3 mod 4 determine k modulo F; (Uk)^4>N. If F≥V there is at most one positive cofactor. ←B8.3,B8.8,B8.16,B8.20
B8.20 F If 0<k,l≤V≤F and k≡l mod F, then k=l.
B8.21 C For 4≤n≤4000, even capacity leaves 1672 indices, exact kernel budget leaves 41, and both residual CRT and direct prime-power testing leave only n=6,7. Of 62 budget-viable kernel words, 39 have F≥V. ⦿scope 4 ≤ n ≤ 4000 inclusive (also replayed 4 ≤ n ≤ 2000) ←B8.18,B8.19
B8.22 h If t is even in N=t²(t²−1), then e=v₂(N) is even and positive, and N/2^e≡2^e−1 mod 8. If t is odd then e≥3. This excludes n=6; of the CRT survivors only n=7 remains. ←B8.21
B8.23 D For fixed h,d,a,b and reduced s mod d, the e_p≡r mod h, p≡s mod d blocks in (n^a,n^b] have mass ((b−a)/(h φ(d))+o(1)) log(n!/4). ←A7.1
B8.24 D B8.23 implies log F0=(1/4+o(1)) log N and log V=(1/8+o(1)) log N; F0>V eventually, even using forced odd-exponent primes in any fixed power band of width >1/2. ←B8.19,B8.23
B8.25 D Along hypothetical large doubled solutions, omitted even-block mass is o(log N); the selected Q mass in each fixed band and reduced progression is ((b−a)/(4φ(d))+o(1)) log N. For each ε>0 the support has ≥n^(1−ε) coordinates eventually. ←A8.4,B8.16,B8.23
B8.26 F For N>1 and positive reals F,V, log F≥log N/4−log N/64 and log V≤log N/8+log N/64 imply V<F and V³<F². ←B8.24
B8.27 C For 4≤n≤10000 the two exact product methods agree: F0<V at 261 indices (last 9817), F0=V only at 6, F0²<V³ at 1651 indices (last 9984). ⦿scope 4 ≤ n ≤ 10000 inclusive ←B8.19
B8.28 D For N=n!/4=AW², A the full odd-exponent blocks, any doubled solution has a unitary divisor z=W/t and W²=A z⁴+z². If G|A and W²<A G²+G, W² mod G recovers z². The least qualifying prime prefix eventually ends at y=n^{o(1)} and has product G=N^{o(1)}. ←B8.23
B8.29 F If b>0, E=br, EO+b=b², D|O and E<OD²+D in the naturals, then E=Or²+r, E mod D=r and E/D=(O/D)r².
B8.30 C For 4≤n≤10000, 4135 indices pass capacity. Single square, folded and prefix choices cover 2369, 3229 and 4129; each leaves (n,z)=(6,1),(7,1) among covered indices. Six prefix cases remain uncovered. ⦿scope 4≤n≤4000 inclusive; exhaustive unitary-divisor cross-check on covered/capacity cases through 128 / 4≤n≤10000 inclusive; exhaustive unitary-divisor cross-check on covered/capacity cases through 128 ←B8.28
B8.31 F At each n in {6,10,48,49,54,78,79} the integer n!+1 is not a square. The modular certificate uses modulus 457.
B8.32 D For every ε>0 there are O_ε(X^(11/12+ε)) indices n≤X with n!=4t²(t²−1). In particular the bound applies to Brown indices with even integer-coordinate Pell exponent. ←A6.8,A6.9,B8.23,B8.25
B8.33 D If log Q=o((log X)²/loglog X), for every ε>0 at most O_(ε,Q)(X^(11/12+ε)) Brown indices X≤n≤3X/2 have min(sf(a),sf(a+1))≤Q, a(a+1)=n!/4. For log Q≤c(log X)²/loglog X with fixed c>0 the exponent is at most 11/12+4c+ε. Unconditional. ←B8.23,B8.32,N4.67
```

### C | Analytic number theory (25)

```text
C h Size, smoothness and distribution arguments.
C1 h Stirling asymptotics — Size of n! against nearby squares.
C2 h Smooth consecutive integers — a and a+1 are n-smooth; uniformity in n is the obstacle.
C3 h Distribution of factorial residues — How n! mod q behaves for primes q near n.
C4 h Prime gaps — Whether nearby primes give deterministic obstructions.
C5 h Counting solutions — Upper bounds on how many n ≤ N can solve.
C5.1 P For fixed nonzero integer s and integer polynomial P of degree at least two, the number of n≤N with s n!=P(x) for an integer x is O_{P,s}(N^(33/34)), or O_{P,s,ε}(N^(12√2−16+ε)) for fixed ε>0. ⦿src Bui, Pratt and Zaharescu, Adv. Math. 422 (2023), 109021 §1, Theorem 1.1 and Remark 1.4
C5.2 h For each fixed r ≥ 2 there are finitely many solutions. ←A5.3
C5.3 h In n! = C(x−a)^r ∏(x−b_i) with r(r−1) simple factors, each has a large exponent defect. ←A7.5
C5.4 D For I=[u,u+H) inside [N,2N), K=N/log N, M=floor(N^θ), 1/1000≤θ<17−12√2, the solution count is Oθ(min(H,1+H^(2/3)K^(1/3)/M)) for H≤floor(K) and Oθ(H/M) otherwise. The density is O((log N)^(−1/3)) uniformly for H≥N^(31/34). ←C5.5
C5.5 F For finite S in [u,u+H), if each pair of even offsets 0<a<b<h occurs together at at most T endpoints of S, then |S|≤4 ceil(H/h)+h²T for h≥1.
C5.6 D If n!+1 and (n+d)!+1 are squares with positive n and d in {2,4}, then (n,d)=(5,2). The roots at indices 5 and 7 are 11 and 71. ←C5.7,C5.8,P2.1
C5.7 F For any Brocard solutions at indices n and n+d, if 2^(k+1) divides n! then each root independently is congruent to +1 or −1 modulo 2^k.
C5.8 F For real n≥10^9 and ℓ=log(n+4), 10000 ℓ(ℓ+0.35)(ℓ−5.7)² < 0.99 n.
C5.9 D For every n≥10^18 at least one of n!+1 and (n+1)!+1 is nonsquare, unconditionally. The argument leaves a finite gap above the published search. ←C5.7
C5.10 D For every integer n≥10^15 at least one of n!+1 and (n+1)!+1 is nonsquare, unconditionally. Together with the reported Epstein–Glickman search this would leave only the consecutive indices 4,5; the analytic bound is independent of the reported computation. ←C5.9,C5.11
C5.11 F For every real n≥10^15, writing L=log n, one has 87.04 L² (L/2−log L+log(6/0.272))² < 0.93√n.
C5.12 F For signed integers u≠0, v, R>1 with v(v+1)=Ru(u+1), gcd(u,v)²≤R|u|+|v|. Either signed member of each consecutive pair can be chosen.
C5.13 F Suppose K rows of signs of total nonnegative weight M agree at coordinate weight w, and each off-diagonal weighted inner product is at most E<w. Then K(w−E)≤M−E.
C5.14 D For integer N≥64 and 0≤H≤N/(10 log(2N)), the closed interval [N,N+H] contains at most 4 log N Brown indices. The unrestricted number of Brown indices up to X is O((1+log X)³), unconditionally. ←A1.1,C5.12,C5.13
C5.15 F For distinct integers of diameter at most U, in classes 0 or −1 at pairwise coprime positive moduli q and all zero at one q₀, let M=Σ log q and E=2 log U−M. If E<log q₀ then their count K satisfies K(log q₀−E)≤M−E. ←C5.13
C5.16 F For Brown indices in [N,N+H] with N≥64 and H≤N, there are distinct signed integers in classes 0 or −1 at every prime power of N!/4, all 0 at the dyadic block, with diameter ≤4√(N!/4) exp(H log(2N)/2). ←A1.1
C5.17 F For every natural X, the number of n∈[0,X] with n!+1 a perfect square is at most 10000 (floor(log₂ X)+2)³, with the natural integer logarithm defined as 0 at X=0. The bound holds without hypotheses. ←C5.15,C5.16,C5.19
C5.18 D Fix a rational polynomial P of degree d≥2 and nonzero rational s. The number of positive n≤X such that P(x)=s n! for an integer x is O_(P,s)((log(2X))³). For some c,C>0 depending only on P,s, at most C log N such indices lie in [N,N+cN/log N] for sufficiently large N.
C5.19 F Suppose any finite set of indices satisfying P in [N,N+H] has size at most 8 log N when N≥64, H≤N and H log(2N)≤N/16. Then any finite set of such indices in [0,2^k] has size at most 10000(k+1)³.
```

### D | Diophantine approximation (33)

```text
D h Solutions give very good rational approximations.
D1 h Continued fractions — The fundamental Pell solution is a convergent of √D_n.
D2 h Simultaneous approximation — Several solutions approximate several square roots at once.
D2.1 h If n and n+h solve, m_{n+h}² − P_h(n) m_n² = 1 − P_h(n), P_h = (n+1)…(n+h).
D2.2 h For solutions at n and n+h with roots u, v: gcd(u,v)² divides (n+1)…(n+h) − 1. ←D2.1
D3 h Padé approximants — The method behind the power-saving bound.
D3.1 D The number of Brown indices up to X is O(X^(1/2)), with 1/2 strictly below 12√2−16. The unrestricted cubic-logarithmic bound resolves this numerical target. ←C5.17
D3.2 D For 1≤A<B, W(1,f_A,f_B)>0 on z<1/B, f_J=∏_{j=1}^J(1−jz)^(−1/2). Every nontrivial real linear combination has at most two zeros there with multiplicity.
D3.3 X The determinant for 1, z, f_3, z f_3 keeps one sign on its domain. ⦿reason it is 12·f² at z = 0 and negative at z = 1/4
D3.4 D For distinct nonnegative J_i, t≥1, B=max J_i≥1, d≥0, N=t(d+1), S=N(N−1)/2, C=2d+B+(4B−2)max(N−2,0), U=N!((B+1)! C)^S, every ordered prefix of size r of z^k f_{J_i}, 0≤k≤d, is ECT on 0<z≤1/(2 max(B,U)): nontrivial real combinations have at most r−1 zeros counted with multiplicity.
D3.5 D For J≥1 and integer n>J, (1,z,f_J,z f_J) is ECT on [0,1/n] iff n≥n0(J). Here n0=J+1 except for J=3,4,5,6,7, where it is respectively 13,7,7,8,9. On [0,1/J) ECT holds exactly for J=1,2. ←D3.4
D3.6 C For odd 1≤A<B≤9 and d=0..6 all 70 Taylor systems of order ≥3d+2 have nullity one, exact degree d in each component, exact order 3d+2 and reduced degree 2B−3. No minimal determinant vanishes at 1/n for integer n>B. Degree-one integer-polynomial certificates for J=3..11 verify the threshold translations and preceding signs. ⦿scope Odd 1≤A<B≤9, d=0..6: 70 configurations; all integers n>B via finite prefix plus polynomial tail. J=3..11: nine degree-one configurations. ←D3.7
D3.7 D For 1≤A<B≤M and nonzero integer P_i of degrees ≤d, m=ord₀(P₀+P₁f_A+P₂f_B)≥2, the BPZ determinant with T=2Q_M factors as Q_B(Q_M/Q_B)³ z^(m−2) E, where E is nonzero integral of degree ≤3d+2B−1−m. At nonzero Q_M-regular points this bounds the sum of determinant orders. Actual order a gives rank three through row a+2.
D3.8 D For 1≤A<B≤M and d≥B−1 a nonzero integer triple of degrees ≤d with Taylor order ≥3d+2 exists. Every such triple has all components nonzero, reduced degree ≤2B−3, and rank three by derivative order 2B−1 at every nonzero point with Q_M nonzero. No coefficient-height improvement is assumed. ←D3.7
D3.9 D Given 1≤A<B, rational 0<α<1/B and d≥2, three nonzero integer polynomials of degrees ≤d with constant polynomial gcd can force the selected determinant to vanish at α to order ≥d−1 for every M≥B with Q_M(α)≠0. No high origin order is required. ←D3.7
D3.10 D For 1≤A<B and integer P_i of equal exact degree d with leading coefficients c_i, the integral numerator 8Q_B²W(P₀,P₁ f_A,P₂ f_B)/(f_A f_B) has degree 3d+2B−3 and leading coefficient C=−AB(B−A)(B!)²c₀c₁c₂. The product of exceptional integers n>B raised to their reciprocal-zero multiplicities divides |C|. ←D3.7
D3.11 h For t distinct factorial-product functions f_J=Q_J^(-1/r), r≥2, the weighted integer-box inequality (1) of D3-weighted-five-function-count gives an integral vector with Taylor order ≥m and weighted coefficient bounds. For five functions m=3d, T=2r²B, C=5(d+1)2^B+1, the intercept H=r^(2d) C³ T^d suffices for all component and remainder coefficients. No conjectural input.
D3.12 h For all Y≥0 and H≥1, the number of Brocard indices in (Y,Y+H] is O(H^(5/6)), unconditionally, with uniform constant in Y and H. A prescribed pattern of five solutions with four distinct positive even backward gaps β_i≤N^(1/6) occurs at most 1000(β_4−1) times in each relative window of length N/100 inside [N,2N), for all sufficiently large N. Complete written proof candidate, not independently refereed. ←D3.11
D3.13 h For fixed nonzero integer s and P∈Z[x] of degree r≥2, the number of indices in (Y,Y+H] admitting s n!=P(x) is O_{P,s}(H^(5/6)), uniformly in Y≥0,H≥1. Uses r-scaled integrality, sign/translation normalization, five-function rank budget and 4r+1 disjoint blocks. ←D3.11
D3.14 h For s nonzero polynomial blocks with nested distinct branch indices J_i, let L=∏_{j≤B}(1−jz)^(a_j b_j), where b_j=#J_i≥j and a_j=s−b_j. The integer numerator r^S L W/∏ f_i has degree ≤Σd_i+deg L−S, S=s(s−1)/2; subtract m−s+1 for high origin order m≥s−1. For equal exact degrees its leading coefficient is the signed product of branch factors, pairwise index differences and leading coefficients, yielding reciprocal denominator divisibility. At dimension-count order with sufficient d, residual degree ≤floor(s²/4)B−S. ←D3.7
D3.15 h For full-row-rank maximal-order scaled Taylor matrices, signed maximal minors divided by their gcd give the primitive kernel. p divides that gcd iff modular rank drops; odd-prime coordinate valuations are unchanged by rescaling to z. For odd p, g_J(w)=Q_J(4w)^((p−1)/2) g_J(w^p) in F_p[[w]]. Rank alone cannot determine primitive coordinates when the gcd is divisible by p.
D3.16 C For all odd 1≤A<B≤11 and d=0..8 (135 triples), two Taylor constructions and two exact kernel algorithms agree; all have full row rank and three exact degree-d blocks. 1485 modular rank checks give 296 drops, all matching minor-gcd divisibility. 130 triples have a leading prime >B and 126 have a leading prime >3d+2+B. The A=1,B=3,d=2 leading coefficient 58761=9·6529 refutes universal B-smoothness. ⦿scope All odd 1≤A<B≤11; integer d=0..8; 135 configurations; primes p≤31 for modular checks ←D3.15
D3.17 h For fixed t,r,mu>0 with b=1+1/mu<t, sigma=t/b−1 and S=t(t−1)/2, if B log(2r²B)≤c log n with c<sigma²/(4S), sufficiently large n and x≥n^{C0(B²+1)} exclude max|p_i−x f_{J_i}(1/n)|≤x^(−mu). Exact Hasse denominator retains degree d+K(B−1). ←D3.11,D3.14
D3.18 h For fixed t,r,mu as D3.17, B=N^o(1), windows of length o(N), and uniform factorial-scale approximation errors x^(−mu+o(1)), h<(4S/sigma²+epsilon) B log(2r²B)/log N for all sufficiently large N. If the bound is below 1 no occurrence is possible. ←D3.17
D3.19 h For fixed t≥3 and c<(t−2)²/(8t(t−1)), sufficiently large n cannot be the largest of t same-parity Brown indices in a backward span c log n/log log n. At most four Brown indices in intervals of this scale for c<1/48. Does not exclude close pairs. ←D3.17
D3.20 h For distinct positive even backward gaps beta1<beta2, B=beta2−1≥3, n≥(16B)^(96B) excludes all three of n,n−beta1,n−beta2 being Brown indices, by D3.17 scalar evaluation budgets. No new individual index search. ←D3.17
D3.21 h For t functions and theta strictly below the D3.11 height ceiling, a Brown interval I of length 1≤H≤N in [N,2N] has O(1+max(H^(t/(t+1)),H N^(−theta))) indices. Minimize t=3,4,5 for a piecewise envelope; for H=N^o(1) use D3.18 for O(1+H^(3/4)(log(8H log N)/log N)^(1/4)). ←D3.12,D3.18
D3.22 h For fixed positive s0,a0,C0 and integer r≥2, mu>0, count n admitting integer x>0 with |s0 n!−a0 x^r|≤C0 x^(r−1−mu). For b=1+1/mu, t>b, b<q<t, a=max(0,(q²−t)/(2(t−q))), every theta<(q−b)/(q+ba) with theta≤1/(t+1) gives O(N^(1−theta)); explicit optimizer and nine rational cases; no stronger general Brown global exponent than 5/6. ←D3.11,D3.17
D3.23 h The order-m approximant module over Q[w] for g0=1 has an incremental weak-Popov basis of determinant c w^m. Row degrees sum to m and lie between (m−D_B)/t and m/t+(t−1)D_B/t, D_B=binom(t,2)(B−1)+t−1. For fixed q<t,m=floor(qd),B=o(d) all degrees≤d eventually. Full rational Taylor-kernel span generates the module and ensures full evaluation rank at every w≠0. ←D3.17
D3.24 C 100 canonical bases (t=3,4,5, odd positive indices≤9, d=4,8,12,16) pass determinant and ODE checks and degree cap; 0 have every row within the one-vector real threshold. For the 50-case d=4,6 weighted saturated kernel plus exact LLL grid, short vectors generate the entire module in every case; checked by polynomial reduction/determinant interpolation and independently by rational kernel-span ranks and canonical degree cap. Nine rational error budgets and 998 cluster constants checked. ⦿scope t=3,4,5, all positive odd branch lists <=9; canonical d=4,8,12,16 (100); weighted d=4,6 (50); 9 rational budgets and t=3..1000 scalar identities ←D3.23
D3.25 h If full approximant modules are uniformly generated by integer degree≤d forms with intercept log I≤(a_t(q)theta+o(1))d log N for B≤N^theta,d comparable to N,m=floor(qd), then K=0 excludes every t-index same-residue cluster in span N^theta below the height ceiling. For Brown indices t=5 gives O(N^(4/5+epsilon)); if the hypothesis holds for all fixed t and eligible theta, O_epsilon(N^epsilon). This new height hypothesis is unproved; finite experiments do not establish it. ←D3.22,D3.23
D4 h Linear forms in logarithms — Blocked by the growing number of primes.
D5 h Subspace theorem — Uniformity in the growing prime set is the obstacle.
```

### E | Algebraic and arithmetic geometry (69)

```text
E h abc, S-units, curves and norm forms.
E1 h abc and Szpiro — Conditional finiteness from radical bounds.
E1.1 F Assuming the abc conjecture, only finitely many natural numbers n have the property that n! + 1 is a square. ←A1.1
E1.2 F Assume abc. For every ε>0 there is K≥1 such that the following holds for all integers n≥0, m≥1, k≥2 with X=m^k distinct from F=n!. Set g=gcd(F,X), H=max(F,X), a=1/(1+ε) and R=rad(F). Then |X−F| ≥ g^(1−a) H^(a−1/k)/(K^a R). ←V3.10
E1.3 F Assume abc. For every real η>0 there is N≥2 such that |m^k−n!| ≥ (n!)^(1−1/k−η) for all n≥N, m≥1 and k≥2. ←E1.2,J1.2
E1.4 F For fixed k≥2 let d_k(n) be the minimum of |m^k−n!| over positive integers m. Under abc, log d_k(n)/log(n!) tends to 1−1/k as n tends to infinity. ←E1.3,J1.2
E1.5 F Assume abc. For all sufficiently large n the nearest positive perfect powers strictly below and above n! are the squares of floor(sqrt(n!)) and ceil(sqrt(n!)), respectively. Neither square has a representation as m^k with k≥3. ←E1.3,J1.2
E1.6 D Assume abc with constant K≥1 for ε=1/999. If n! = x^k + y^k or n! + y^k = x^k for positive integers x,y and k≥5, then n < max(363058741, 125 log K), uniformly in k. In particular only degrees 3 and 4 can occur among higher-power representations at sufficiently large n.
E1.7 D For n≥0, positive integers x,y and any even k≥4, n!=x^k+y^k holds exactly when n=2 and x=y=1. Unconditional.
E1.8 D Fix k≥2 and put C_k=n!/G_k^k, where G_k^k is the largest kth power dividing n!. Then log(C_k)/n→log k and log(rad C_k)/n→Σ_{j≥1, k∤j}1/[j(j+1)]. For k=3,4, eventually (a−2/k)log C_k<log rad(C_k) for every 0<a≤1. The scalar height-radical inequality alone permits this quotient.
E1.9 D Suppose n!=x³±y³>0 with x,y positive. Let G³ be the largest cube divisor, C=n!/G³, h=G/gcd(x,y), and I(z) the full part of z supported on primes 2 mod 3. Then h/I(h)^3≥I(C)/(dC)^(1/3), with d=4 for sums and 1 for differences. Along representations with n→∞, liminf log(h/I(h)^3)/n≥log(3)/6 unconditionally. Assuming abc, limsup log(h)/n≤1−log(3)/3. ←E1.8
E1.10 D For every n≥7000000, if n!=x³±y³ with x,y positive, then h/I(h)^3>exp(n/10), where G³ is the largest cube divisor of n!, h=G/gcd(x,y), and I(z) retains every prime power dividing z with prime 2 mod 3. In particular gcd(x,y)<G exp(−n/10). ←E1.9
E1.11 F For K a natural number satisfying AbcUnitBound and n≥2, any solution satisfies n! < 4K²P(n)³ ≤ 4K²64ⁿ, where P is the primorial. ←A1.1
E1.12 F For natural s and n≥100001+s, 4(10^137979·39^s)²64ⁿ < n!.
E1.13 F If a valid real abc constant at ε=1/2 is at most 10^137979, the Brocard conjecture holds. At most 10^137979·39^s suffices to exclude n≥100001+s. ←E1.11,E1.12,P4
E1.14 F For n≥30, n! P(n+30)³ < (n+30)! P(n)³. A strict lower bound on n!/P(n)³ propagates from any full window of 30 indices starting at B≥30.
E1.15 F For 100001≤n≤100030, 4(10^163347)²P(n)³ < n!.
E1.16 F If some real C satisfies AbcHalfBound C and C≤10^163347, the only indices are 4, 5 and 7. The consecutive-triple bound with integer K=10^163347 also suffices. ←E1.11,E1.14,E1.15,P4
E1.17 C On 100001≤n≤100030, Q(n)=n!/(4P(n)³) has its unique minimum at n=100003, with 10^326694 < Q(100003) < 10^326696. ⦿scope 100001 ≤ n ≤ 100030 inclusive
E1.18 D For fixed integral binary forms with squarefree product of degree D≥3 and primitive coordinates, under abc multiplicities ≥k_i at primes above n imply H^(δ−η)∏S_i^(1/k_i) ≪ 4^n uniformly in the labels. Here δ=D−2−Σd_i/k_i and S_i is the part supported at primes ≤n.
E1.19 D Assume ordinary abc and E1.18 hypotheses, with n! dividing the nonzero product. Positive δ gives finitely many projected (n,u,v) uniformly in the k_i. At δ=0, H exceeds (n!)^A eventually for each fixed A>0. ←E1.18
E1.20 D For coprime a,b>0 and n!|b, a²−6b²=c² and a²+6b²=d^k have finitely many positive solutions for each fixed k≥3 unconditionally. Under abc finiteness holds simultaneously in k≥3, also for a²±6(n!)b² with gcd(a,n!b)=1 and the same assigned powers. ←E1.19
E1.21 D Unconditionally for every M≥1 infinitely many coprime a,b>0 have M|b and both a²±6b² squares. Under abc, for M=n! all such points eventually satisfy max(a²,b²)>(n!)^A for every fixed A>0. ←E1.19
E1.22 F Assume the announced rational slope-two abc (E1.43 at j=0) with K=2^(2^(2^90)). With T=2^90 every solution satisfies (T−99)n<2·2^T+2 and n<2^(T−88). The Lean theorem takes the inequality as a hypothesis. ←A1.1,E1.43
E1.23 D The restricted consecutive-pair inequality at exponent 2 with C≤10^141698 on the solution tail suffices for classification. The primorial comparison has its unique tail minimum at n=100003. ←A1.1,P4
E1.24 F Under ordinary abc, for L=n!+1 and U the product of primes with v_p(L)=1, log U/log L→1 and log(L/U)/log L→0. For L=d·r², log d/log L→1. ←E1.1
E1.25 D Under abc, if a(a+1) carries the factorial valuations of 2 in n!/4 and of 3 in n!, then liminf log(radical above n)/n≥S−1 and liminf P⁺/n≥S, S=log 2+(log 3)/2. In particular no such n-smooth pairs exist for sufficiently large n. ←E1.26
E1.26 F With R=rad(a(a+1)), a+1≤K R^(1+ε) implies a(a+1)/R<K²R^(1+2ε).
E1.27 D Under ordinary abc, for each fixed 0<λ<1 the simple prime divisors of L=n!+1 above λ log L have log mass of lower limiting proportion at least 1−λ. The largest simple prime has liminf P/log L≥1. ←E1.24
E1.28 D For positive n-smooth neighbours at n≥8, lower bounds by the valuations of n!/4 at 2,3 imply n<2^(2^186+7) under the announced rational abc (E1.43 at j=8). Requiring the ten primes through 29 gives n<2^(2^90+6) under E1.43 at j=0, with no height bound. ←E1.25,E1.26,E1.43
E1.29 D Under the announced rational abc (E1.43 at j=0), with T=2^90 and M=2^T, every solution satisfies n<2M/(T−96.213475204445). The necessary height test passes below U− and fails above U+, with relative separation <20001/T³. ←E1.22,E1.43
E1.30 D The sharp decimal exponent for sqrt(n!)/(2P_n²) on n>110000 is 158162 and on n>10^9 is 3414290746. For slopes 1 to 2 the latter minimum changes from index 10^9+1 to 10^9+9 at one explicit crossing. The value at 110000 is confirmed by two exact methods; the value beyond 10^9 rests on one exact method (a second needs a package that is not approved here). ←E1.23,P2.1,P4,R3.23
E1.31 D For b≤CP_n^s, H=2log C+log4−1 and c=1.00000075, every solution satisfies n<H/W₀(H exp(−1−2sc)). ←E1.23
E1.32 D An ABC polynomial lift of degree d retaining only the radical of X(X+1) introduces at least d−1 uncontrolled radical degrees. At slope two all nonlinear lifts have nonpositive surviving height coefficient in the degree-only comparison.
E1.33 D Under the announced rational abc (E1.43 at j=0; T=2^90, M=2^T): if rad(m)^3≤m then n<3M/(2(T−98)). Above that endpoint a root has a prime q>n of multiplicity one or two. ←E1.22,E1.43
E1.34 D Under the announced rational abc at exponent two (E1.43 with j=0; T=2^90, M=2^T): beyond (3M+6)/(2(T−98)), each of m−3,m,m+3 must have its own outside prime of multiplicity one or two. The three factors exhaust the quadratic substitutions with one uncontrolled degree. ←E1.32,E1.33,E1.43
E1.35 h Assuming Baker’s explicit abc conjecture, the power comparison leaves 35 candidate n≥4, all ≤47, and only 4,5,7 solve the equation. ←P1
E1.36 D Conditional on the separate 2022 IUT-dependent product inequality at epsilon one, n≤26380143507842888441252793716.
E1.37 h For all q≥5 and rational diagonal rescalings, the MordellPlaneCurves bound on y²=d x^q+1 cannot exclude an index in the still open range below 2^(2^90). ←E1.22
E1.38 D Assuming Zhou’s additional coefficient-eight product inequality the last comparison survivor is 2721. Coefficients 55 beyond 110000 or 5023 beyond 10^9 suffice on the restricted family. ←P2.1,P4,R3.23
E1.39 D For n-smooth neighbours carrying at least the factorial valuations at p≤sqrt(n), the announced rational abc (E1.43 at j=0; T=2^90, M=2^T) forces n<4M/(T−108). For the prefix through n/log₂n the bound is n<2M/(T−185). ←E1.22,E1.26,E1.43
E1.40 D Under the announced rational abc (E1.43; K₈ at j=8, and j=0 with M=2^(2^90)=log₂K₀): for n-smooth neighbours with the prescribed depths, the primes 2,3 give n<70log₂K₈, primes through 29 give n<54M, and primes through 31 give n<10M. ←E1.28,E1.43
E1.41 D Factorial lower valuations through n/2 in n-smooth neighbours suffice to transfer exactly the comparison (1+sqrt(1+n!))/2≤CP_n^s from b≤C rad(ab)^s for C,s≥1. ←E1.26
E1.42 h The rank-two subspace estimate reaches its approximation exponent at (a,b), but no remaining index can meet the archive height threshold. In the Pell-unit encoding all odd-prime radical savings return in the normalized discriminant. ←A6.1,E1.22
E1.43 ? For every integer j>=0 and all coprime positive integers a+b=c: c <= K_j * rad(abc)^(1+1/(j+1)) with K_j = 2^(2^(2^(12j+90))). Announced without a published proof; the released archive states it in Lean with a proof placeholder. A standing hypothesis of this project (AGENTS.md), not verified here.
E1.44 ? For all coprime positive integers u+v=w: w < rad(uvw)^2. Only the case v=1 is used: a+1 ≤ rad(a(a+1))^2 for every positive integer a (in Lean, Brocard.UnitAbcAtTwo 1). A hypothesis of its own: neither ordinary abc nor E1.43 implies it. No source was opened for it.
E1.45 h Assume E1.44 for consecutive pairs. Then every solution of n!+1=m² has n≤148 (E1.31 with C=1, s=2: n(log n−1−4·1.00000075)<log 4−1), and with P4 the solutions are exactly n=4,5,7. Written 2026-12-09; awaits a hostile-referee pass. ←E1.31,E1.44,P4
E2 h S-unit equations — Bounds depend on a prime set that grows with n.
E3 h Frey elliptic curves — y² = x(x−a)(x+1) has conductor supported on primes ≤ n.
E3.1 D For every n≥8 put n!+1=d r² with d positive squarefree and N=n!/4. The minimum conductor over all rational elliptic curves with j=256(N+1)^3/N² is primorial(n) d²; it divides every conductor in the fibre. ←E3.3
E3.2 D For n≥8 with even A satisfying A(A+1)=n!/4, two 2-isogenous semistable curves have conductor P_n and signed minimal discriminants (n!/64)² and −A(A+1)^4/16. A restricted exponent-seven Szpiro bound supplies the stated sufficient constants. ←A1.1
E3.3 F For the displayed integral model with dr²=4N+1, its polynomial invariants satisfy c4=d(N+1) and 256Δ=N²d³.
E3.4 D For n≥4, Z[√(n!)] is generated over Z by a unit iff n is Brown. Its positive norm-one regulator equals asinh(√(n!)) exactly then. ←A6.1
E3.5 h Under Dirichlet GRH, 1/2−o(1)≤L(1,χ_{4n!})≤2+o(1). At Brown indices h⁺(4n!) log(n!)/√(n!) lies between 2−o(1) and 8+o(1). ←B3.15,E3.4
E3.6 h Under Dirichlet GRH the geometric mean of L(1,χ_{4n!}) for X<n≤2X tends to one. For log H/log X→β>1/2, H≤X, the absolute average logarithm has limsup at most log(1/β). ←B3.15,E3.5
E4 h Hyperelliptic curves — Chebyshev-factorial equations from higher Pell indices.
E5 h Norm forms — Norm-form generalizations of the equation.
E6 h Constructive factorial divisibility on the coupled-square curve — For E:y^2=x^3-36x and Q=2(12,36), investigate exact denominator periods, constructive factorial divisibility, unconditional heights, and perfect-power denominators.
E6.1 D Unconditionally, every positive primitive tuple a^2-6b^2=c^2, a^2+6b^2=d^2 comes uniquely from the reduced x-coordinate of rQ for r>=1, where Q=(25/4,-35/8). Uses the recorded full Mordell-Weil group of LMFDB 576.c3 and explicit halving identities. ←E1.21
E6.2 D Unconditionally, n! divides b_r iff R_n divides r, where R_n is the lcm of 2^max(v2(n!)-1,0), 3^v3(n!), and rho_p*p^max(vp(n!)-lambda_p,0) for primes 5<=p<=n. Here rho_p=ord(Q mod p), lambda_p=vp(b_rho_p), and rho_p divides #E(F_p)/4<p. ←E6.1
E6.3 D Unconditionally, R_n divides n! for every n>=0, and R_n divides 3n!/rad(n!) for n>=3. Hence both indicated multiples of Q construct primitive coupled-square tuples with n! dividing b. In particular log R_n<=log(n!)-n+o(n). ←E6.2
E6.4 D Unconditionally log R_n>=(1/3)log(n!)-O(n). The least H=max(a^2,b^2) over all primitive coupled-square tuples with n! dividing b satisfies (2/3)log(n!)-O(n)<=log log H<=2log(n!)-2n+o(n). Thus for every epsilon>0, eventually every such tuple has H>=exp((n!)^(2/3-epsilon)). No numerical onset is asserted. ←E6.1,E6.2,E6.3
E6.5 C Finite exact checks cover 168 primes p<=1000, all R_n for 0<=n<=1000, and rational multiples 1<=r<=100. Two methods agree at all 167 odd local ranks; the dyadic rank is checked directly. The unique lambda_p>1 is p=211 with rho=53, lambda=2. R_n=3n!/rad(n!) for 3<=n<=421, and that value divided by211 for 422<=n<=1000. ⦿scope p<=1000; 0<=n<=1000; 1<=r<=100; 16800 local valuation comparisons ←E6.2,E6.3
E6.6 D Unconditionally, only finitely many positive primitive tuples a^2-6b^2=c^2,a^2+6b^2=d^2 have b=u^k with u>=2,k>=2, uniformly over exponents. Application of Nowroozi-Siksek Theorem3 to Q: nonintegral, positive discriminant, real identity component. Hence an unspecified factorial-index cutoff excludes such b. No complete list or effective cutoff is claimed. ←E6.1,E6.2
E6.7 D Unconditionally, with kappa=lim 4^(-j) h_x(2^j Q), every r>=1 satisfies 0<kappa*r^2-log H_r<log(4)/3<1/2 and 3<kappa<4. Heights strictly increase at every positive index, so H_min(n)=H_R_n for every n>=0 and (5/2)R_n^2<log H_min(n)<4R_n^2. ←E6.1,E6.2,E6.4
E6.8 D Unconditionally log R_n>(1/3)log(n!)-2n for n>=8. For 0<epsilon<=2/3, n>=ceil(exp(1+4/epsilon)) ensures H>exp((n!)^(2/3-epsilon)) for every primitive coupled-square tuple with n! dividing b. Prime counting also gives log R_n>=(1/3)log(n!)+(1/3)n log log n-O(n). The explicit onset is not asserted for the stronger E6.11 exponent. ←E6.2,E6.3,E6.7
E6.9 D Let D_n=3n!/(rad(n!)*R_n), n>=3. For each good q, v_q(D_n)=lambda_q-1 for every n>=2q*lambda_q. If q>=17 and lambda_q=2, v_q(D_n)=min(max(v_q(n!)-1,0),1) at every n>=3. Thus the certified lambda_211=2 gives v_211(D_n)=1 for every n>=422, and R_n divides 3n!/(211*rad(n!)) there. No assumption on later exceptional primes. ←E6.2,E6.3,E6.5
E6.10 C Finite certificate covers all 9592 primes<=100000, with two rank methods at 9590 good primes and two modular valuation methods at 9589 primes; 2,5,7 use exact small witnesses and bad-prime ranks use E6.2. The only initial valuation above one is p=211, rank=53, valuation=2. D_n=1 on 3..421 and 211 on 422..100000; 99998 quotient indices and 998 direct-lcm crosschecks. Twenty-one ranks contain 211; the first is p=2531, rank=211. No uniqueness assertion beyond the bound. ⦿scope All 9592 primes<=100000; 99998 quotient indices; direct lcm at all 3<=n<=1000 ←E6.2,E6.3,E6.9
E6.11 D Unconditionally, lambda_p log p=O(p) at p=1 mod 4, via a Gaussian annihilator ideal and absolute heights over Q(i). Combined with O(p^2) at p=3 mod 4 and fixed-progression Mertens sums, log R_n>=(5/12)log(n!)+(5/12)n log log n-O(n). Hence log log H_min(n)>=(5/6)log(n!)+(5/6)n log log n-O(n), and H>=exp((n!)^(5/6-epsilon)) eventually for every epsilon>0. No abc or GRH; no numerical onset for this stronger exponent. ←E6.1,E6.2,E6.7
```

### F | Alternative models (7)

```text
F h Other settings that mirror the problem.
F1 h Subset sum and number partition — Choose prime-power blocks to balance two products.
F2 h Lattice reduction and constraint solving — Attack the lifted system with lattices or SAT/ILP.
F3 h Binary linear codes — Study dimension and weights of the kernel of M_n.
F4 h Carlitz factorials — The analogue over polynomials on finite fields.
F4.1 P For X²−1=Π_C(qk) over F_q[T], in odd characteristic k=0 and X²=2; in characteristic two a solution exists exactly when all base-q digits of k are even. ⦿src L19 Propositions 2.2–2.3, Corollary 3.8 and Theorem 3.9 (normalized index)
F5 h Bhargava factorials — Generalized factorials attached to sets of integers.
```

### G | Obstacles and negative results (23)

```text
G h Why several natural approaches stop.
G1 B Fixed congruences cannot settle it — Any finite list of moduli fails for large n. ⦿reason B1.1: for n ≥ M every modulus M sees the square 1 ←B1.1
G2 B Random-square heuristics — Probability estimates are not proofs. ⦿reason arithmetic sequences need not behave like random integers
G3 B Fixed prime support — Størmer-type finiteness for fixed primes is not uniform. ⦿reason the prime set grows with n
G4 B Finite computation — No search can prove there is no further solution. ⦿reason the claim is universal
G5 h Q01 may be stronger than needed — Q01 can fail while the conjecture holds.
G6 B Fixed-order character sieves — Adding characters of bounded order alone. ⦿reason B6.1 (unrefereed): false assignments persist; size must be used
G7 B The right shift by three — Using (h+3)! + 1 modulo p = 2h+1 ≡ 1 mod 4. ⦿reason B7.3 (Lean): it is a square modulo every power of p
G8 B Rank of the second matrix alone — High rank does not exclude a kernel vector with almost all coordinates 1. ⦿reason a code of corank one can contain the all-ones word; the needed bound is on distance
G9 B Finiteness for each product length — It does not say which lengths work from 1. ⦿reason each finite set may still contain the start 1
G10 B A pseudosquare is not a solution — It fixes a root mod n!, not the multiplier. ⦿reason the congruence allows any multiple of n!
G11 B Relative closeness of divisors — It does not give a difference of exactly 1. ⦿reason the factors have size about √n!/2
G12 B Extending the split density to a difference of 1 — The smooth law cannot be pushed to the scale of the problem. ⦿reason the exact distribution is constant for differences up to the next prime
G13 B Dilating the exact equation — Asking m² − n!·j² = 1 for random j has density 0. ⦿reason these are Pell solutions, too sparse to calibrate anything, even at n = 7
G14 B Prime moduli alone miss power obstructions — 16 is an eighth power modulo every prime; only a modulus 32 excludes it. ⦿reason J2.4: needs prime-power moduli.
G15 B Prime density alone for the quartic case — The density 1/2 of primes 1 mod 4 cancels the main term exactly. ⦿reason Needs the second-order bias (J5.10, unreviewed) or explicit estimates.
G16 B Numerical Gamma or logarithm attack on the square case — Separating n! from n! + 1 needs relative precision below 1/n!. ⦿reason K1.2 and K2.4: the real index moves by about 1/(n! log n).
G17 B Inert primes for the class d = +1 — The method of M2.1 needs a prime at which d is a non-residue. ⦿reason 1 is a residue of every prime; that class holds the original problem (t = 1).
G18 B One-prime character sums past n²/4 — The method of M1.10 uses a single exceptional prime in the shift. ⦿reason Above n²/4 two primes over n/2 fit in the shift and the modulus is composite.
G19 B Rational norms cannot see integrality — N3.3 depends only on the squarefree part of ab, yet weights 1:2 have integer brackets (n = 2, 3, 4) and 2:1 has none. ⦿reason An obstruction from the norm field treats both ratios alike. ←N3.3,N3.5
G20 B Local tests of the four-factor pattern — For n≥9 and n! | m²−1, every square-residue test of 4m+5 modulo a prime power with p≤n accepts. ⦿reason R1.9 and the reviewed classification R1.13–R1.16 prove local squareness at all these prime powers. Such tests cannot force integer membership in the four-factor family; a global condition or a prime beyond n supplies additional information. ←R1.4,R1.9
G21 B Exact internal exponents — Matching every exponent of n! does not force m² − 1 = n!. ⦿reason A coprime cofactor larger than 1 exists at every n ≥ 4. ←R2.4
G22 B Typical splits and the single gap — Distribution results for random splits stop far above the width of gap 1. ⦿reason Even under RH the limit law reaches only widths exp(−n^θ), θ < 1/2 (unconditionally exp(−(log n)^b), b < 3/2); gap 1 needs about 1/√(n!). ←R4.3
```

### H | Variants, bounds and simpler equations (88)

```text
H h Related problems that vary the offset, the factors or the product.
H1 h Squares near n! — Which offsets A = x² − n! can be small.
H1.1 F x² = n! + A and p ≤ n prime: A is a square mod p.
H1.2 F p prime ≤ n, 1 ≤ t, 3t ≤ n, x² = b·n!+d·t²: d is a square mod p. ←A10.2
H1.3 F Entries at most m with m² < D: equal residues force equal fractions.
H1.4 F n ≥ 6, t ≤ n, n! + t² = x²: x = ty and n! = t²(y² − 1).
H1.5 F Offsets |A| ≤ 36 passing mod 16, 9, 5 are squares.
H1.6 h For n ≥ 6 the square residues mod n! in [−n², n²] are exactly the squares. ←H1.1,H1.2,H1.3,H1.4
H1.7 h The statement of H1.6 for 6 ≤ n ≤ 2047. ←H1.6
H1.8 h n ≥ 6, A a square mod n! but not a square: 100|A| ≥ 119n², equality only at n = 10. ←H1.6
H1.9 F −119 is a square mod 10! but 10! − 119 is not.
H1.10 h For 6 ≤ n ≤ 2047, square residues mod n! with 100|A| < 119n² are squares. ←H1.8
H1.11 h n ≥ 6: n! − ⌊√n!⌋² ≥ 11n²/9, equality only at n = 6. ←H1.6,H1.16
H1.12 h n ≥ 6: a nonsquare A = x² − n! > 0 is at least 5n², equality only at n = 6. ←H1.6
H1.13 h H1.11 and H1.12 for 6 ≤ n ≤ 2047. ←H1.11,H1.12
H1.14 F A uniform lower bound c·n² forces c ≤ 11/9.
H1.15 F 6! + 180 = 30² with 180 not a square.
H1.16 F No naturals with h ≥ 2048, 8h² ≤ 15c+285h, 2c ≤ D, D < (h+1)².
H1.17 F den > 0 and den·n² ≤ num·A for n ≥ 6: n ≤ max(5, √(num·A/den)).
H1.18 h A nonsquare offset satisfies |A| ≥ n^{4√e−δ} for large n; under ERH log|A| ≫ √n. ←H1.1
H1.19 h For n ≥ 1: of 9,930 shifts, 9,430 have no solution, 469 one, 29 two, and two (505, 2529) three. ←H1.1
H2 h Square offsets and factor pairs of n!/4 — n! + t² = x² corresponds to n!/4 = uv with t = v − u; K(n) is the least t.
H2.1 F 4H + t² = m² iff H = u(u+t), m = 2u + t.
H2.2 F n ≥ 7: some t with n! + t² square and 4n(n−1)t² ≤ n!. ←H2.1
H2.3 F The lifted offset q·t stays minimal below spacing.
H2.4 h For q ≥ 3: max(K(q²−1), K(q²)) ≥ q. ←H2.1,H2.3
H2.5 h K(n)/√n! ≤ exp(−(log n)²/(2 log 2) + O(log n log log n)).
H2.6 h For every b, K*(n) ≪ √n!·n^{−b}, K* the least difference over coprime pairs. ←H2.1
H2.7 h Exact minima for n ≤ 60 (all) and n ≤ 150 (coprime). ←H2.1
H3 h Consecutive products P_k(a) + 1 = y² — Fix the length k and vary the start a.
H3.1 F a(a+1) + 1 is never a square for a ≥ 1.
H3.2 F P_4(a) + 1 = (a² + 3a + 1)².
H3.3 F For a ≥ 1: P_6(a) + 1 = y² iff a = 2, y = 71.
H3.4 F For a ≥ 1, P_8(a) + 1 is never a square.
H3.5 h For a ≥ 1, a(a+1)(a+2)+1 is a square only for a = 2, 4, 55 (integral points of y² = x³ − x + 1).
H3.6 h By genus and Faltings.
H3.7 D For every even integer k >= 6, every positive integer a and integer y with product(a+j, 0<=j<k)+1=y^2 satisfy a < 2^(5k) k^(k+1), hence a <= (64k)^(k+2). Unconditional.
H3.8 C For k in {10,12,14,16,20,24,28,32}, no positive integer a and integer y satisfy product(a+j, 0<=j<k)+1=y^2. Exact polynomial tail certificates and two independent complete finite sieves cover all starts; unconditional. ⦿scope k=10:1..20276; k=12:1..87; k=14:1..20606983; k=16:1..1014; k=20:1..56145; k=24:1..464066; k=28:1..50749688; k=32:1..397277281 ←H3.9,H3.18
H3.9 F For natural value, scale, lower and y, lower^2 < scale^2*value < (lower+1)^2 implies value != y^2. Auxiliary kernel lemmas prove complete coverage of finite consecutive root-bracket batches.
H3.10 F For every positive natural a and natural y, a.ascFactorial 12 + 1 != y^2; equivalently no integer square occurs at a positive start. ←H3.9
H3.11 F For every positive natural a and natural y, a.ascFactorial 10 + 1 != y^2; equivalently no integer square occurs at a positive start. ←H3.9
H3.12 F For every positive natural a and natural y, a.ascFactorial 16 + 1 != y^2; equivalently no integer square occurs at a positive start. ←H3.9
H3.18 C For each k in {10,12,14,16,20,24,28,32}, every start 1<=a<A_k is excluded, with A_k respectively 20277,88,20606984,1015,56146,464067,50749689,397277282. This is only the bounded component of H3.8. ⦿scope k=10:1..20276; k=12:1..87; k=14:1..20606983; k=16:1..1014; k=20:1..56145; k=24:1..464066; k=28:1..50749688; k=32:1..397277281
H3.19 D Suppose D>=1, Z=sum z_i X^i has positive integer coefficients, 2z_0>D, D^2 F=Z^2-sum b_j X^j with b_j>=0 not all zero and residual degree<degree Z. Put C=max_j ceil(b_j/(2z_{j+1})) and s(a)=1+((Z(a)-1) mod D). For any positive integer a with F(a) a square, a*s(a)<C. The exceptional set is the explicit finite union of progressions modulo D.
H3.20 C For every positive integer a and integer y, product(a+j,0<=j<18)+1 != y^2. The denominator certificate D=65536, C=153119304160 excludes all but 28879693 explicitly enumerated starts, and two independent exact sieves exclude that entire finite set. Unconditional; complete proof not formalized in Lean. ⦿scope All 65536 residue classes modulo 65536; exactly 28879693 positive starts satisfying a*s(a)<153119304160; maximum 153119297181 ←H3.19,H3.21
H3.21 C The complete exceptional set a>=1, a*(1+((Z_18(a)-1) mod65536))<153119304160 has 28879693 starts, largest153119297181, and no solution to P_18(a)+1=y^2. Two independent finite computations agree on empty modular survivor lists. ⦿scope All 65536 residue classes modulo 65536; exactly 28879693 positive starts satisfying a*s(a)<153119304160; maximum 153119297181
H3.22 D For integer polynomials D^2 F=Z^2-B, D>=1, deg Z=m>=1, all z_i>0, b_i>=0 and nonzero B of degree<m, put C=max_i ceil(b_i/(2z_(i+1))). If 1<=J<2z_0 and A=ceil(C/J), every F(a)=y^2 with integers a>=1,y either has a<A or has j=Z(a)-D|y| with 1<=j<J, D dividing Z(a)-j, and 2jZ(a)-j^2=B(a). The written argument is unconditional and reviewed. Lean verification is pending.
H3.23 D For every modulus p>=2, any actual gap j=Z(a)-D|y| from F(a)=y^2 has residue in S_p={Z(u)-Dv mod p:0<=u,v<p, v^2=F(u) mod p}. A complete finite modular cover excluding all 1<=j<J therefore excludes every a>=A under H3.22. No invertibility of D modulo p, density assumption, or conjecture is needed. ←H3.22
H3.24 C For each k in {22,26,30}, every positive integer a and integer y satisfy a(a+1)...(a+k-1)+1 != y^2. Exact polynomial identities, the reviewed reductions H3.22-H3.23, and two independent exhaustive finite computations H3.25 give complete coverage of all starts. This computation is unconditional. Wada (2003) already published k=22 and k=26. No claim of priority or Lean verification is made. ⦿scope k=6: starts 1<=a<5, gaps 1<=j<5; k=8: starts 1<=a<2, gaps 1<=j<3; k=10: starts 1<=a<142, gaps 1<=j<143; k=22: starts 1<=a<21270178, gaps 1<=j<21270179; k=26: starts 1<=a<1974259594, gaps 1<=j<1974259594; k=30: starts 1<=a<151857648325, gaps 1<=j<151857648325 ←H3.22,H3.23,H3.25
H3.25 C Two exact independent programs agree on coefficient identities and complete half-open start/gap intervals [1,A),[1,J). For k=22: A=21270178,J=21270179; k=26: A=J=1974259594; k=30: A=J=151857648325. Every target start and gap survivor list is empty. Controls k=6,8,10 recover only (a,|y|)=(2,71) for k=6. No unexamined range is inferred from a sample. ⦿scope k=6: starts 1<=a<5, gaps 1<=j<5; k=8: starts 1<=a<2, gaps 1<=j<3; k=10: starts 1<=a<142, gaps 1<=j<143; k=22: starts 1<=a<21270178, gaps 1<=j<21270179; k=26: starts 1<=a<1974259594, gaps 1<=j<1974259594; k=30: starts 1<=a<151857648325, gaps 1<=j<151857648325 ←H3.22,H3.23
H3.26 D Under the identity and signs of H3.22, if deg Z=m>=2 and deg B<=m-2, put C2=max_i ceil(b_i/(2z_(i+2))). For 1<=J<2z_0 the least positive A satisfying JA^2>=C2 ensures every square at a>=A has 1<=j<J. At lengths divisible by four the centered product plus one is even and the unique monic polynomial square-root part is even, forcing this degree drop. Signs and nonvanishing still require checking. This argument is unconditional. ←H3.22
H3.27 C For each k in {36,40,44,48}, every positive integer a and integer y satisfy a(a+1)...(a+k-1)+1 != y^2. The unconditional proof combines H3.26 and H3.23 with two independent exact computations covering all starts below the cutoff and all admissible gaps. No uniform conclusion about growing lengths or Lean verification is claimed. ⦿scope k=36: starts 1<=a<29303669, gaps 1<=j<29303670; k=40: starts 1<=a<67185740, gaps 1<=j<67185740; k=44: starts 1<=a<5257473336, gaps 1<=j<5257473336; k=48: starts 1<=a<10822384101, gaps 1<=j<10822384101 ←H3.23,H3.26
H3.28 D Pairing formal square-root factors modulo four proves D=1 for 8|k, D=2^v2((k/4)!) for k=4 mod 8, D=2^v2(k!) for k=2 mod 4.
H3.29 D For k=2 mod 4, v2(z_i)=v2(k!)-v2((k-2i)!). For k>=6 the image of Tj modulo 2^s, 3<=s<=v2(k!), is exactly a single class modulo eight; j specifies one start class modulo D/2. ←H3.28
H3.30 h For even k>=8, d=1 or 2 according to parity of k/2, T^d D(Q-sqrt(F)) lies strictly above a positive rational Lambda with explicit error O(a^-2); B positive on real a>=1 and degree k/2-d. Cut-integral proof pending fresh hostile review; no uniform cutoff in k. ←H3.28
H3.31 D For k=2 mod 4 and k>=6, U=TZ-Lambda, E=T^2 B-2 Lambda TZ+Lambda^2, Lambda chosen by leading cancellation. Verified positive coefficients and degree drop yield Lambda<Tj<Lambda+K/a^2, K=max ceil(E_i/U_(i+2)). ←H3.23,H3.29
H3.32 D If D=1, gcd of the first m+1 polynomial values divides all Z(a), by Newton differences. Square implies j congruent to +/-1 modulo 2^min(v2(g),v2(k!)-1). ←H3.26,H3.28
H3.33 C Exact centered-gap certificates and two completed modular scans exclude all positive starts for k=34,38,42. No conjecture used. Proof pending fresh hostile review; not Lean-certified. ⦿scope k34 A=5732058891, tail count=5732058889; k38 A=132997795282, tail count=132997795282; k42 A=4143651725396, tail count=4143651725394. Prefix 1<=a<A; scaled gap progression mod8. ←H3.31,H3.35
H3.34 C Exact quadratic certificates and compressed gap progression scans exclude all positive starts for k=52,56,64. Two completed implementations agree. No conjecture used; not Lean-certified. ⦿scope k52 A=1194491967674, tail count=1194491967673; k56 A=270705243206, tail count=270705243203; k64 A=642593707951, tail count=642593707951. Prefix 1<=a<A; gap moduli 2,1024,1073741824. ←H3.23,H3.26,H3.32,H3.35
H3.35 C Both traversal engines complete every target prefix and tail progression, all survivor lists empty. Independently reconstructed polynomial coefficients and phased table digests match full-run records. Exact results in docs/data/h3-centered-extension-summary.json; controls and replay in branch note. ⦿scope All six target domains, plus controls k6,22,30; coefficient reconstructions even k2..80 and 120 small-domain direct-mask controls per engine.
H3.36 h For every complete residue system b_i modulo L=2^r, r>=3, write sqrt(prod_i(1+b_i u))=sum_j s_j u^j and m=L/2. All s_j are 2-adically integral, v2(s_m)=m-2, and v2(s_j)>=m-1 for j>m. Translation yields v2(Q_L(a))=L/2-2 for every integer a. Written induction pending independent hostile review. ←H3.28,H3.32
H3.37 ? For k=2^r h with r>=3 and h odd, conjecturally v2(Q_k(a))=k/2-3h+s_2(h) for every integer a, where s_2 is binary digit sum. The case h=1 has a written proof; the general formula, including odd multiples of eight, remains conjectural. ←H3.36
H3.38 C For all multiples of 8 through 1024, centered exact modular square-root coefficients and first degree+1 evaluations verify Q_k(a)=2^e modulo 2^(e+1), e=k/2-3h+s_2(h), for all integer a by Newton differences. Independent uncentered verification agrees for all 128 lengths through 1024. ⦿scope Every multiple of 8 from 8 through 1024; all integer starts via finite differences. Independent overlap through 512. / k=8,16,...,1024 (128 lengths) ←H3.28,H3.32
H3.39 D With S=(2a+k-1)^2, e=(k/2) mod 2, W=T^e Z and Y2=D^2 T^(2e) F, any integral multiplier M and integral nonconstant part H give r=M T^e(Z-D|y|)-H integer at a square. Let C be the constant Laurent part, V=MW-H-C, E=V^2-M^2Y2. On the tail require M and V positive, E nonzero, and deg E < deg V. Then the exact error r-C=E/(V+M sqrt(Y2)) admits rigorous leading-term or shifted-coefficient bounds and modular projection onto a finite interval. ←H3.23,H3.28
H3.40 D For each even k>=6 a weighted pigeonhole construction gives an effectively computable nonzero polynomial E_k with rational coefficients and degree O(k log k) such that every square solution at a>=32k^2 is a root of E_k((2a+k-1)^2). This is an existence and finite-candidate result, not a polynomial-time algorithm, not an exclusion of all tail roots, and not used by the numerical certificates. ←H3.39
H3.41 C Two exact finite-certificate implementations exclude all positive starts for even k=46,48,...,128 and k=144,160,192. There are 41 newly excluded lengths relative to H3.35. Combining earlier results classifies every positive even length through 128: k=4 is identically square; k=6 has only a=2; all others are excluded. Smallest unclassified even length is 130. No abc assumption. ⦿scope Even k=46,48,...,128, plus 144,160,192; controls 6,8,22. ←H3.1,H3.2,H3.3,H3.4,H3.8,H3.20,H3.24,H3.27,H3.33,H3.39,H3.43
H3.42 C Degree-24 multiplier at A=32378 gives zero possible integer tail values in both exact bound constructions. Both modular scans of starts 1..32377 find no survivors; direct integer square-root checks of every start independently find no squares. ⦿scope k=46, A=32378, degree-24 multiplier, all 32377 prefix starts; zero tail candidates. ←H3.39,H3.43
H3.43 C All 49 exact multiplier inputs, including controls and repeated k=46, independently replay through both polynomial reconstructions, exact bounds and disjoint modular tables/engines. All 98 full-report SHA-256 digests match. Every tail is exhausted, only genuine prefix solution is the k=6 control. Prefix positions per method: 15553034329; tail A: 188450460; tail B: 20288959. No reliance on floating-point search. ⦿scope 49 multiplier inputs; 98 full reports. 15553034329 prefix positions per method, 188450460 A and 20288959 B tail positions. ←H3.39
H4 h Several solutions near each other — Constraints between solutions at nearby indices.
H4.1 F Solutions at n and n+4 satisfy a sum-of-squares identity. ←H3.2
H4.2 F F+1 = m², r ≥ 2, r²F+1 a square: r ≥ 2m, sharp.
H4.3 F n + 1 = r²: not both n and n+1. ←H4.2
H4.4 F 7! and P_7(8) are one below squares, 14! is not.
H4.5 F Pairwise coprime q_i dividing x−s_x, y−s_y, z−s_z with c·s_x+s_y+s_z = t: ∏q_i | cx+y+z−t.
H4.6 F A degree-3 polynomial identity.
H4.7 F For signs a,b,c,d: 8·[a+b+c+d = 0] = 3 − Σ(pairwise products) + 3abcd.
H4.8 h For all sufficiently large n, three solutions within relative width < 1/14 would realize all eight sign patterns with positive weight. ←H4.5,H4.6,H4.7
H5 h Bounds on solutions of the original equation — Counting, quality and gap statements about further solutions.
H5.1 F n! = 4ab: ab and n! have the same primes.
H5.2 F |√R·y − x|·x ≤ (R+1)H.
H5.3 D Q > 9.86 from n > 10^9, and Q ~ (log n)/2. ←H5.1
H5.4 h Each large [N, 2N) holds a solution-free block of length ≫ N^{1/34}. ←C5.1
H5.5 h n ≥ 4: n! − ⌊√n!⌋² > n (elementary).
H5.6 h The BPZ count holds for |x² − n!| ≤ H(n) with log H = o(n log n). ←H5.2
H5.7 D Unconditionally at a solution n!+1=m^2 with n>=4, K(d)=max_p v_p(d) for either d=m-1,m+1 satisfies K(d)>[log(n)-1-log(2)/n]/2.03248. At n>=10^9 each of m-1,m+1,(m-1)/2,(m+1)/2 has a prime exponent at least 10. Combined with the published range P2.1, the only positive solutions with either m-1 or m+1 10-free are (4,5),(5,11),(7,71). No abc hypothesis or reported 10^15 range is used. ←A1.1,P1,P2.1
H6 h Pseudosquares: when a nonsquare passes all tests — J(n): least |d| that is a square mod n! but not a square.
H6.1 h n^{4√e−ε} < J(n) ≤ L_n ≤ 4^{(1+o(1))π(n)}, L_n the least n-pseudosquare. ←H1.18
H6.2 h For 6 ≤ n ≤ 25, the least size of a nonsquare integer that is a square mod n!, also among positive integers and for units.
```

### I | Probability models and sampling (39)

```text
I h What 'the probability that n is a solution' can mean, with exact laws for each chosen experiment.
I1 h Sampling actual integers — Draw n or m from a stated law.
I1.1 F At matched cutoffs, weights transfer.
I1.2 F Successful roots at least double. ←I1.1
I1.3 F Mass 1/(n(n+1)); known masses 17/168, 11557/281160.
I1.4 h B(X)/X → 0; for roots 3/Y ≤ P ≪ (log Y/log log Y)^c/Y. ←C5.1,I1.1
I1.5 h Given a complete search to K ≥ 7: 17/168 ≤ P ≤ 17/168 + 1/(K+1). ←I1.3,P4
I1.6 h P ~ L/log X with L = Σ 1/n over solutions ≥ 83/140. ←I1.4
I2 h Random-dilation models for the next solution — Move the square-root phase of n! at random, keeping the cell sizes.
I2.1 F A centered cell recovers m² = F + 1.
I2.2 F Width in square-root coordinates times sum of ends is Q.
I2.3 F q ≥ 2 pushes displacement beyond 3/2.
I2.4 h p_n ~ 1/(2√n!) (spacing) or 2^{π(n)}/√n! (factorial primes); indices are independent except pairs q²−1, q². ←I2.1,I2.2,I2.3
I2.5 h 0.3692% (spacing) and 11.57% (factorial primes). ←I2.4
I2.6 h Below 10^(−7.27·10^15) in both models. ←I2.4
I3 h Sampling that keeps the small primes — Experiments conditioned on arithmetic information.
I3.1 h Sampling Y ≡ 1 near n!+1 gives P_n = (1 + 1/(8n²) + …)·2^{π(n)}/√n!.
I3.2 F p prime, j+k+1 = p: k!+1 is a square mod p iff j!(j!−(−1)^j) is. ←A10.9
I3.3 F p prime ≥ 3: (p−2)!+1 is a square mod p iff (p−3)!+1 is. ←I3.2
I3.4 F p prime ≥ 8: one of (p−4)!+1, (p−6)!+1, (p−8)!+1 is a square mod p. ←I3.2
I3.5 h Neighbor tests follow independent fair signs on a basis of squareclasses; offsets 1..8 all survive with density 1/32. ←I3.2
I3.6 D For any finite set of odd primes ℓ, the Legendre signs of W_{ℓ−1}W_ℓ at a varying prime are jointly uniform. The number of sign changes has the binomial limiting distribution. ←I3.2
I3.7 h Under ordinary abc the Wilson squareclasses in any block of length h≤c√J starting at J are independent for large J and fixed c<2. For c<√2 each entire-block row has a private simple prime. ←E1.24,I3.2
I3.8 C W_8,…,W_507 are independent over Q*/Q*². A prime witnesses all 500 corresponding consecutive indices with relative prime density 2^−500. ⦿scope 8≤j≤507 (plus two control intervals) ←I3.2
I3.9 D For every prime q, prime witnesses for all indices p−2q through p−q−1 have relative prime density 2^(−r), where r is the squareclass rank of W_q,…,W_(2q−1). ←I3.2,I3.6
I3.10 D For fixed 0<c<1/√2, H=floor exp(c√(log N loglog N)), all but o(N) starts J∈[N,2N] have full squareclass rank H on W_J,…,W_(J+H−1). Every fixed such block realizes every sign pattern with relative prime density 2^(−H). ←I3.6
I3.11 D For fixed h≥1 and any integer D(p)→∞ with D(p)<p−1, relative density one of primes have a length-h consecutive negative Wilson run at offsets j∈[1,D(p)]. ←I3.2,I3.10
I4 h Random coprime splits of n!/4 — Assign each whole prime power to a side by a fair coin.
I4.1 F Difference ≤ n forces difference 1. ←H5.1
I4.2 F Small unequal multipliers break consecutiveness.
I4.3 F Fair signed weights shifted by z, V = Σaᵢ²: second moment z²+V, fourth z⁴+6z²V+3V²−2Σaᵢ⁴.
I4.4 D For uniform ordered coprime splits uv=n!/4, n>=4, X_n=log(v/u)/n under common prime signs converges in L2 and almost surely to X=sum_p epsilon_p log(p)/(p-1). Its symmetric density is strictly positive everywhere, non-Gaussian, and holomorphic on |Im z|<pi/4. No numerical f(0) is certified. The marginal laws therefore converge in distribution. ←I4.3,I4.6
I4.5 C For every 4<=n<=64, two integer methods agree on all ordered counts for |X_n|<=log2, |X_n|<=log(3/2), max(u,v)/min(u,v)<=2, |v-u|<=n, and the minimum gap. All 61 rows cover 2,017,940 assignments; the last window is nonempty only for n=4,5,7 in this range. Earlier 100/150 ranges are not reproduced. ⦿scope Every integer n=4..64 inclusive; 61 rows, 2,017,940 ordered assignments ←A3.1,H5.1
I4.6 D For n>=4, the common-sign mean-square error is the exact square-sum of Legendre digit-sum coefficient errors plus the prime tail, and E_n~(log(2*pi)-EulerGamma)*log(n)/n. The inside constant is log(2*pi)-EulerGamma-1; the tail constant is 1. The correction from n!/4 is retained exactly. No finite cutoff or optimal-coupling claim. ←I4.3
I4.7 D Writing M=||f||_infinity, for 0<E_n<1 the Kolmogorov distance is at most M*sqrt(2*E_n*log(1/E_n))+2*E_n=O(log(n)/sqrt(n)), by the subGaussian common-sign error bound. If w_n>0 eventually, w_n->0 and log(n)/sqrt(n)=o(w_n), then sup_x |Pr(x<X_n<=x+w_n)/w_n-f(x)|->0. This covers fixed0<b<1 of R4.3 exponential-log widths, not its full b<3/2 range. The universal Chebyshev bound is retained. ←I4.4,I4.6
I4.8 C Prime summation through 1,000,000 with rigorous all-integer tail bounds gives V in [1.385590022766,1.385810522561] and fourth cumulant in [-0.735050140612,-0.735050140611]. Independent directed Decimal arithmetic checks all 64 finite and limiting moment, tail, and finite coefficient-error enclosures in the certificates. ⦿scope All 78,498 primes<=1,000,000; 5 moments at n=4,10,20,50,100,1000,10000,100000,1000000; 5 limiting moment enclosures, 2 tails, 2 finite coefficient-error quantities at n=10,100,1000,10000,100000,1000000; 64 intervals total ←I4.3,I4.4,I4.6
I4.9 D For n>=4, X_n has 2^pi(n) distinct atoms each of mass 2^-pi(n). Positive h_n with 2^pi(n)*h_n->0 cannot have normalized symmetric window probabilities converging to f(x)>0 at fixed x. With N=n!/4 and h_n=(2/n)asinh(n/(2sqrt(N))), the window probability equals 2^(1-pi(n))*1_{n!+1 square}; h_n~1/sqrt(N). The literal unit-gap width is ~1/(n*sqrt(N)). ←A1.1,A3.1,H5.1,I4.1,I4.4
I5 h Exact exclusions beyond the reported search — Witness primes setting actual probabilities to zero.
I5.1 C Each such n has a prime p > n with n!+1 a nonsquare mod p; twelve of the fourteen original witness primes suffice. ⦿scope 10^15 < n ≤ 10^15 + 10000 ←H1.1
```

### J | The generalized equation n! + A = m^k (82)

```text
J h Factorials near perfect powers: signed shifts A, prime shifts p, all exponents.
J1 h Domain and exceptional values — Which cases are elementary.
J1.1 F z·m^h = 1, h>0 gives m = ±1.
J1.2 F n! is not a k-th power for n, k ≥ 2.
J1.3 h For k ≤ 1 or |m| ≤ 1 the solutions are described by p = m^k − n! directly. ←J1.1
J2 h Valuation obstructions — What the primes of the shift force.
J2.1 F A prime of A fixed below F has exponent divisible by k.
J2.2 F n < q(t+1) if k does not divide t. ←J2.1
J2.3 F If k ≠ 0, a^k | F and m^k = F + a^k then a | m.
J2.4 D For each integer p and fixed k≥2, x^k≡p mod n! is soluble for every n if and only if p is a kth power in Z. For p>1, indices n≥max_{q|p} q(v_q(p)+1) require k|gcd_{q|p}v_q(p). ←J2.1
J3 h Higher powers keep away from factorials — The case k ≥ 3.
J3.1 F k ≥ 3 is divisible by 4 or an odd prime.
J3.2 F If h > 0 and 2h ≤ n then h² | n!.
J3.3 F The two quartic bounds force n < 2A.
J3.4 h For n ≥ 0, |m| ≥ 2, k ≥ 3: 2|m^k − n!| > n. So a fixed shift A needs only n < 2|A|. ←J1.2,J2.1,J3.1,J3.2,J3.3,J3.5,J3.6
J3.5 h No exception to J3.4 with n ≥ 27183.
J3.6 h For 8 ≤ n ≤ 27182, no n! + A is a d-th power with |A| = |s|^d ≤ n/2, |s| ≥ 2, d ∈ {3,4,5,7,11,13}, where for d = 4 only A = +s⁴ was sieved.
J3.7 h If |m| ≥ 2, k ≥ 2, 2|A| ≤ n and n! + A = m^k, then k = 2 and A is a positive square. ←J3.4
J3.8 h For |A| ≤ 200, n ≤ 399, k ≥ 3, |m| ≥ 2 there are 119 signed solutions on 67 shifts; the only one with n ≥ 7 is 7! − 127 = 17³. That none has n ≥ 400 rests on J3.4.
J3.9 h For 1 ≤ n ≤ 27182, 2n·T(n)² ≤ n! fails only at n = 1, 2, 5, where T(n) is the part of n! from primes 1 mod 4.
J4 h Prime shifts — n! + p = m^k with p a positive prime.
J4.1 F k ≥ 2 and n! + p = m^k give n < 2p.
J4.2 F Every prime factor q of m has n < 2q. ←J4.1
J4.3 F (p+r)! + p = m^k gives r! ≡ 1 mod p. ←J4.1
J4.4 F (−1)^j·j! ≡ −1 for j + r + 1 = p. ←J4.3
J4.5 F e^a | k and e^(a+1) | n! give p^(e−1) ≡ 1.
J4.6 h For n ≥ 4 and k even, p > n; p > n^β for large n and any β < 4√e. ←H1.13,J4.1
J4.7 h For all primes p ≤ 1000 and all n, k ≥ 2, m ≥ 2: 45 representations n! + p = m^k, on 40 pairs (n,p), all with n ≤ 6. ←J4.1,J4.2
J4.8 C For p ≤ 10⁶ the Wilson quotient is 0 mod p exactly at 5, 13, 563 and 1 mod p exactly at 2, 3, 11, 107, 4931. ⦿scope primes p ≤ 10^6
J4.9 h For p < 2·10^13 the solutions with n ∈ {p, p+1, 2p−2} are (n,p,m,k) = (2,2,2,2), (3,2,2,3), (3,3,3,2), (4,3,3,3), (5,5,5,3). Above 10^6 this uses a published search that was not rerun. ←J4.3,J4.6,J4.8
J4.10 h No solution has n = p + r with 2 ≤ r ≤ 11; for 3 ≤ j ≤ 12 and p ≤ n = 2p − j only (3,3,3,2) and (5,5,5,3). ←J4.3,J4.4
J4.11 ? For fixed n, k ≥ 2, m^k − n! is prime for infinitely many m.
J4.12 h For fixed n ≥ 2, infinitely many A with n! + A a square have at most two prime factors, both above n.
J4.13 h Prime values of m^k − n! for m ≤ 2000 in 12 slices are close to the heuristic prediction. ←J4.11
J5 h Shifts that are powers — n! = m^k − a^k.
J5.1 F u^q = v^q mod r, u ≠ v gives q | r − 1.
J5.2 F q-adic gain of exactly one.
J5.3 F (m−a)³ ≤ 4(m³−a³) for a ≤ m.
J5.4 F M ≤ 3g²(m−a) gives M³ ≤ 108g⁶F. ←J5.3
J5.5 F u² + v² ≤ 2T gives F ≤ 4g⁴T².
J5.6 F 10! + 36⁴ = 48⁴ with gcd 12.
J5.7 h For q an odd prime or 4, along solutions of n! = m^q − a^q the gcd of m and a grows like a power of n!; so a fixed shift has finitely many indices for all k ≥ 3. ←J2.1,J5.1,J5.2,J5.4,J5.5
J5.8 h For 2 ≤ n ≤ 30 the only n! = m³ − a³ (m + a ≥ 0) or m⁴ − a⁴ (m, a ≥ 0) are 2! = 1³ − (−1)³ and 10! = 48⁴ − 36⁴.
J5.9 h n! + 1 = m^k has no solution with k ≥ 3 (published; not read here).
J5.10 h log(n!/T(n)²)/n → C4 ≈ 1.3962 > log 4, so large solutions of n! + a⁴ = m⁴ have a⁴ > 4^n. ←J5.5
J6 h Counting when the shift is random — Uniform p in an interval.
J6.1 h The number of successful shifts in an interval is an exact Möbius sum; on [n!, 2n!) the probability is about (√2 − 1)/√(n!).
J6.2 h Of the shifts 0 ≤ p < 10!, 831 give a power with k ≥ 2 and 53 with k ≥ 3; no |p| ≤ 100 gives one. ←J6.1
J7 h Arbitrary integer shifts under abc — Research group for the equation n!+p=m^k, fixed or varying integer p, and the distribution of prime divisors in its shifts.
J7.1 D For F=n!, X=m^k, D=|X−F|>0, H=max(F,X), g=gcd(F,X), under abc the radical above n is at least (H/g)^(a−1/k)/(K^aR_n). The product D·s_n(D), where s_n uses primes above n occurring exactly once, is eventually ≥F^(1−η) uniformly in k≥2.
J7.2 D Under abc, for fixed h≥2 the least positive composite shift to a power of exponent ≥h has log-size relative to log(n!) tending to 1−1/h. For the least powerful shift to any perfect power, and least square shift to a square, the limiting exponent is 1. ←H2.2,J7.1
J7.3 D Under abc, every fixed nonzero p permits finitely many triples across k≥2, m≥2. For positive shifts ≤X and k≥h fixed below, the largest admissible index is asymptotic to h/(h−1) log X/log log X, also for composite shifts. For powerful shifts and k≥2 the coefficient is 1. ←J1.2,J7.2
J7.4 D Under abc for fixed k≥2 and either adjacent kth power m^k, the log-products of primes >n of multiplicity one in D=|m^k−n!| and m divided by log(n!) tend to 1−1/k and 1/k. The log of gcd(D,n!) divided by log(n!) tends to zero. ←J7.1
J7.5 D Under abc a single N works for all n≥N, m≥1 and k≥10: the product of distinct q>n dividing |m^k−n!| exceeds exp(n/1000) and some such prime exceeds 1.001n. ←J7.1
J7.6 D Assume abc. For n,k≥2, Q the product of distinct q>n dividing |m^k−n!| and 0<η<1, log Q ≥ (1−η)n log min(k,n)−O_η(n). Leading coefficient 1 is attained by positive shifts for each sequence k→∞ with k≤n. Along n,k→∞ the minimum log Q below n! is asymptotic to n log min(k,n); above n! it is asymptotic to n log k for k≤n and k log(floor((n!)^(1/k))+1) for k≥n. ←J7.1
J8 h Gap size, common divisors and radical budgets at fixed degree — Fixed-degree factorial gap research: exact limiting region in gcd/gap exponents; conditional lower bounds and unconditional constructions.
J8.1 F Assuming Brocard.AbcBound, for each epsilon>0 there is C>=1 uniformly in n>=0,m>0,k>=2 with m^k!=n!, such that D >= g^(1-a+1/k) H^(a-1/k)/(C^a primorial(n)), a=1/(1+epsilon), g=gcd(n!,m^k), H=max(n!,m^k), D=|m^k-n!|. ←E1.1,J7.1
J8.2 F Assuming Brocard.AbcBound, for every eta>0 eventually for every m>0 and k>=2, |m^k-n!| >= (n!)^(1-1/k-eta) gcd(n!,m^k)^(1/k), with a single threshold in n for all m,k. ←J1.2,J8.1
J8.3 D Fix k>=2. Under ordinary abc, h=product_{p<=n}p^floor(gamma v_p(n!)/k) and m_minus=h floor((n!/h^k)^(1/k)), m_plus=m_minus+h satisfy log gcd(n!,m_plus/minus^k)/log(n!)=gamma+o(1) and log |m_plus/minus^k-n!|/log(n!)=1-1/k+gamma/k+o(1), uniformly gamma in [0,1]. Strict signs and m_plus/minus^k/n! ->1 hold unconditionally. ←J1.2,J8.2
J8.4 D For each fixed k>=2, every pair 0<=gamma<=1, 1-1/k+gamma/k<=delta<=1 is realized unconditionally, on both sides, by integer powers m^k/n! ->1 with log gcd(n!,m^k)/log(n!) ->gamma and log |m^k-n!|/log(n!) ->delta. The constructed gcd is exactly h^k. Under ordinary abc this is the entire set of limiting pairs. Endpoints gamma=1 and delta=1 are included. ←J8.2
J8.5 D Assume ordinary abc, fixed k>=2, m^k/n!->1, logarithmic gcd/gap limits gamma,delta, and sigma=delta-(1-1/k+gamma/k). The sum log((m^k/g)^(1/k)/r_n(m))+log((D/g)/r_n(D)), divided by log(n!), has limsup<=sigma. Replacing r_n by the product s_n of primes >n occurring once gives <=2sigma. At sigma=0 the base and gap radicals have exponents (1-gamma)/k and (1-gamma)(1-1/k), including s_n and the full >n parts. ←J7.1,J8.3,J8.4
J8.6 D Fix k>=2 and 0<rho<=1. The least gaps A_plus/minus on either side of n! with rad(D)<=D^rho exist eventually unconditionally. Under ordinary abc, log A_plus/minus/log(n!) -> (k-1)/(k-1+rho). Matching upper limits are unconditional. rho=0 is excluded: its exact constraint forces D=1, eventually impossible under abc. ←J7.1,J8.4,J8.5
J8.7 C Two independent integer methods agree on all 7550 rounded constructions (15100 signed gaps) for every 2<=n<=300 and n=500,1000,2000; k=2,3,4,5,8; gamma=0,1/4,1/2,3/4,1. Strict brackets, divisibility and finite rounding bounds pass. Newton roots additionally agree with exhaustive enumeration on 45056 cases. No abc or asymptotic verification is claimed. ⦿scope n=2..300,500,1000,2000; k=2,3,4,5,8; gamma=0,1/4,1/2,3/4,1; both signs; 7550 constructions,15100 signed gaps; 45056 exhaustive root cases ←J8.3
J8.8 h For n>=2,k>=2,d|n!, admissibility is b_p=v_p(d)=a_p=v_p(n!) or k|b_p for every p<=n. With h=prod p^ceil(b_p/k), Q=prod_{b_p<a_p}p, gcd(n!,m^k)=d iff h|m and gcd(m/h,Q)=1. Count on (A,B] by signed divisors of Q with floor-difference error at most 2^omega(Q). Unconditional written proof; independent review and full Lean proof pending. ←J2.1
J8.9 h For uniform m in any W consecutive positive integers, gcd(n!,m^k) has total variation distance at most min(1,prod_p(2ceil(a_p/k)+1)/(2W)) from the independent capped geometric product with exponents min(a_p,kV_p), P(V_p>=j)=p^-j. Exact full-period law. Log error budget O(n/log n) uniformly in k; fixed-k leading coefficient sum_{j>=1}log(2ceil(j/k)+1)/(j(j+1)). Unconditional; written proof awaiting review. ←J8.8
J8.10 h Fix k>=2, b=1-1/k, b<delta<=1, T=(n!)^delta/n, lambda=delta-b, Gamma=k lambda. In either signed shell T/2<D<=T, an admissible stratum of gcd exponent gamma<Gamma has count (n!)^(lambda-gamma/k+o(1)). P(G>=(n!)^gamma)=(n!)^(-gamma/k+o(1)) for 0<=gamma<Gamma unconditionally. Under abc higher fixed exponents gamma>Gamma are eventually absent and log E G^q/log(n!) -> Gamma max(0,q-1/k) for each fixed real q. No nonemptiness at the exact boundary. Awaiting independent review. ←J8.2,J8.3,J8.8,J8.9
J8.11 h Under ordinary abc, in the J8.10 shells each fixed q<1/k has actual moment asymptotic to the independent capped-geometric product moment. For fixed 0<q<1/k, r=kq, log E G^q ~ (n/k)^r/(r log n) using PNT. No uniformity in q at endpoints. Written proof awaiting review. ←J8.9,J8.10
J8.12 h Unconditionally in intervals with E_{n,k}/W->0 (J8.9 error budget), if log max(1,n/k)/log n -> theta, then log G/(k log n) converges in distribution to theta times the standard Dickman variable. Fixed-k J8.10 shells give theta=1. Uses Bhattacharjee-Molchanov Theorem 3.6 and a uniform bounded expected truncation error before log normalization. Growing k requires the width condition. Written proof awaiting review. ←J8.9
J8.13 h For fixed k>=2, 0<rho<=1, delta_*=(k-1)/(k-1+rho)<delta<=1 in J8.10 shells, the log-count exponent of rad(D)<=D^rho is between lambda-(1-rho)delta/k (unconditional) and lambda-max(0,1-rho delta/b)/k (abc). At delta=delta_* the count is subfactorial under abc, possibly empty. Every sequence attaining the radical-budget minimum exponent has gcd exponent (1-rho)delta_* under abc. Awaiting independent review. ←J7.1,J8.2,J8.5,J8.6,J8.10
J8.14 C All 659624 stratum-interval counts agree with direct gcd enumeration, across 115 factorial-degree pairs (n=2..24, k=2,3,4,5,8), 623 intervals and 135815 enumerated bases. Independently enumerated prime-local residues check all masses; 48 full-period intervals and 230 integer moment checks pass. Finite only. ⦿scope n=2..24; k=2,3,4,5,8; five specified intervals per pair plus full period when P<=5000; 623 intervals, 659624 stratum comparisons ←J8.8,J8.9
J8.15 h Fix k>=2 and an odd prime p not dividing k. The set G of indices with n! a kth power in Q_p is characterized by k|v_p(n!) and the p-free unit being a kth power modulo p. G has density 1/(k gcd(k,p-1)) and bounded gaps. Elementary digit completion and finite-group convolution proof; independent review and formalization pending.
J8.16 h Fix k>=2, X=m^k, F=n!, g=gcd(F,X), D=|X-F|>0, X/F->1, L=log F; S_n(z) is its full p<=n part. For limits gamma=log g/L, delta=log D/L, A=(log S_n(m)-log g/k)/L, B=(log S_n(D)-log g)/L, put c=(1-gamma)/k and sigma=delta-(1-c). The exact region under ordinary abc is 0<=gamma<=1, 1-c<=delta<=1, A,B>=0, A+B<=sigma. All points have unconditional exact-valuation CRT constructions on both sides along each fixed local good-index set. Written proof awaiting independent review. ←J1.2,J7.1,J8.4,J8.5,J8.15
J8.17 h Under ordinary abc with the hypotheses of J8.16, the full limiting gap radical exponent range at each allowed gamma,delta is (k-1)c<=r_D<=delta-gamma; the base radical range is 1-delta<=r_m<=c, c=(1-gamma)/k. The entire face r_m+r_D=1-gamma is attained on either side; construction uses A+B=sigma and has negligible repeated rough prime mass. Full joint radical region off the face is not classified. Written proof awaiting independent review. ←J8.16
J8.18 C 140007 local factorial-unit states over n=0..20000 and seven configurations agree by digit formula, quotient iteration and direct stripping. All 1792 prescribed suffix completions and 6384 construction parameter combinations agree; 392 eligible constructions give 784 signed gaps, 4984 local skips and 1008 scale skips. Exact gcd, smooth parts and two-sided integer gap inequalities pass. Finite evidence only. ⦿scope n=0..20000 in seven (p,k) local configurations; seven high prefixes and every target state; 57 factorial indices times 4 degree-prime pairs times 4 gamma values times 7 allocations ←J8.15,J8.16
J8.19 h If Howe-Huffman-Kohlmeyer-Kruer hexagon:2611.00310v1 Theorem 1.1 holds as stated, the set of n with at least one odd p<=n, p not dividing fixed k, for which n! has a kth root in Q_p has natural density one. J8.16 constructions work uniformly over such choices of p, so J8.17 inherits density-one indices under abc. External statement inspected, proof not independently audited; core J8.15-17 do not depend on it. ←J8.15,J8.16,J8.17
J8.20 h Ordinary integer abc. Fix k>=2 and J8.16 CRT parameters gamma<1, c=(1-gamma)/k, sigma=delta-1+c, A,B>=0, s=sigma-A-B>0, u=c-A, v=delta-gamma-B. In either signed progression shell of W=F^(s+o(1)) candidates, U=m_{>n} is squarefree for all but o(W) candidates. Small squares use an elementary sieve; fixed blocks and Granville Theorem 5 for the fixed homogeneous form Z product_i(X+iZ) control large squares. Written proof awaiting independent review. ←J8.16
J8.21 h With J8.20 parameters, for each fixed 0<eta<s/2 all but o(W) candidates have squarefree U=m_{>n}; V=D_{>n} is either squarefree or has exactly one repeated prime ell, of valuation two, with F^(s-eta)<ell<=F^(s+o(1)). Uses uniform abc total log loss bound (s+o(1))log F and the congruence sieve. Normalized radical pairs concentrate near {(u,v),(u,v-s)}; neither frequency is established in general. Written proof awaiting review. ←J8.5,J8.16,J8.20
J8.22 h Unconditionally, for every integer Y>=1 and nonzero integer a, the number of positive integral pairs t,z satisfying t^2-a*z^2=Y and sqrt(Y)/2<=t<=3sqrt(Y)/2 is at most 6 tau(Y), uniformly in a; for positive a the bound is 2 tau(Y). Counts integral ideals of norm Y and bounds the number of generators per ideal by roots of unity or a norm-one real unit ratio; positive square a is handled by factoring. Written proof awaiting review.
J8.23 h For the finite n-smooth modulus and normalized quotient setup in the branch note, W near-root progression terms have at most O(W/n+sqrt(U_max)+tau(Y)*V_max^(1/3)) rough-square-repeat exceptions in base or quadratic gap. In the J8.20 shells with k=2, v<3s implies both rough parts squarefree for 1-o(1) of candidates, unconditionally. Every point in the abc-admissible radical region with 3r_m+2r_D>3(1-gamma) is thereby attained on both sides along each fixed good-index set; nonempty strict region iff delta>(3+gamma)/4. No necessity of the new sufficient inequality is claimed. Awaiting independent review. ←J8.16,J8.22
J8.24 h Unconditionally for k=2, fixed gamma in [0,1), (3+gamma)/4<delta<=1, let h=prod p^floor(gamma*v_p(F)/2), Y=F/h^2, c=(1-gamma)/2, H=floor(F^(delta-1+c)/n). Each of the H-integer intervals (floor(sqrt Y)+H,floor(sqrt Y)+2H] and (floor(sqrt Y)-2H,floor(sqrt Y)-H] contains (1+o(1))*H*prod_{p<=n}(1-1/p) bases t coprime to R with both t and |t^2-Y| squarefree; gcd(F,(ht)^2)=h^2. Holds at all sufficiently large n. At gamma=0 the minimum positive signed gap with m,D squarefree and gcd(m,F)=1 has limsup log gap/log F<=3/4 unconditionally and liminf>=1/2 under ordinary abc. Awaiting review. ←J8.2,J8.23
J8.25 h Assume ordinary abc AND the bounded-degree truncated counting inequality (12) in the branch note, a specialization of Vojta's Conjecture 2.3 for P^1 and distinct fixed rational targets, degree at most k, with constants uniform over fields. For fixed k>=2 and positive slack s, all but o(W) candidates in J8.20 shells have both rough parts squarefree. Fixed blocks of algebraic points alpha=(Y^(1/k)-t)/M have subfactorial field discriminant and sufficient height, and large rational primes in the norm contribute exactly one degree-one prime ideal. With J8.17 this gives the entire joint radical region 0<=gamma<=1, 1-c<=delta<=1, 0<=r_m<=c, 0<=r_D<=delta-gamma, r_m+r_D>=1-gamma. The all-index minimum gap with m,D squarefree and gcd(m,F)=1 then has exponent 1-1/k on both sides. Additional conjecture is not assumed to follow from ordinary abc. Awaiting review. ←J8.4,J8.5,J8.16,J8.17,J8.20
J8.26 C Exact arithmetic compares two enumeration methods on 192000 norm-equation cells (1<=Y<=1200, 1<=|a|<=80), finding 17217 positive solutions and verifying both norm count bounds. Trial factoring versus progression congruences and complementary cofactor enumeration agree on every rough-square hit across 607 intervals and 14229 candidate positions; 135 large-gap-prime hits, 34222 cofactor cells and 717 norm solutions. Repeated runs give identical JSON. Finite tests only. ⦿scope 1<=Y<=1200, 1<=|a|<=80; factorial n=4..13, signed quadratic near-root progression test cases ←J8.22,J8.23
```

### K | Gamma, exponential and logarithm (46)

```text
K h What the real functions add to n! + p = m^k.
K1 h Logarithmic certificates — The equation read through log.
K1.1 F p/m^k ≤ k log m − log n! ≤ p/n!.
K1.2 F |log B − log A| < log((A+1)/A) iff B = A.
K1.3 F A strict log inequality is equivalent to the equation. ←K1.2
K2 h Inverting the factorial — The real index X with Γ(X+1) = y.
K2.1 F For n ≥ 1 and n! ≤ Y ≤ (n+1)!, Γ takes Y exactly once on [n+1, n+2].
K2.2 F Two log quotients enclose the offset.
K2.3 h For y ≥ 2 the real index lies in an interval of width < 0.0301 given by Lambert W, so only one integer index is possible.
K2.4 h For fixed h ≠ 0, the solution of Γ(x+1) = n! + h has x − n ~ h/(n! log n).
K2.5 h Uniform bases give an exponential law for the index deficit; weights 1/m give uniform fractional parts; exact hits are rare by the 33/34 count. ←C5.1
K2.6 h For p = 1, k = 2, J = 200 the uniform probability of phase below 1/2 is 0.209984 or 0.790120 at two cutoffs. The harmonic case (weights 1/m) was not computed. ←K2.5
K3 h Small and smooth shifts — Bounds from the primes of the shift.
K3.1 h For H = |p| ≥ 2 and k ≥ 3: n < max(6 log H, max over q | H of the first index whose factorial has q^(v_q(H)+1)). ←J2.1,J3.4
K3.2 h For 0 ≤ n ≤ 4158 neither n! + 2^1000 nor n! − 2^1000 is m^k with |m| ≥ 2, k ≥ 3.
K3.3 h For every n ≥ 0, neither n! + 2^1000 nor n! − 2^1000 is a higher power (from K3.1 and K3.2). ←K3.1,K3.2
K3.4 h If 2 ≤ |p| ≤ n² and n! + p = m^k with k ≥ 3, then |p| has a prime factor above n/3. ←K3.1
K3.5 h Along solutions whose shift has primes at most B: liminf log|p|/n ≥ log B/(B−1). ←J5.10
K3.6 h For n ≥ 8, a solution with |p| ≤ n and k ≥ 3 has |p| prime in (n/2, n]. ←J3.4
K3.7 h Primes q ≤ n < 2q with 8 ≤ n ≤ 100000 and q³ | n! ± q give 16 signed pairs, and no n! ± q among them is a higher power.
K3.8 h For n ≤ 100000 the only higher powers n!+p = m^k with |p| ≤ n, |m| ≥ 2 are 3!+2 = 2³, 4!+3 = 3³, 5!+5 = 5³ (K3.6, K3.7). ←K3.6,K3.7
K3.9 h For large n every |b^j − n!| is at least the part of n! on the primes of b; for a prime q and n ≥ 3, |q^j − n!| ≥ q^(v_q(n!)).
K4 h Relative distance to powers of a fixed base — Sample n, ask whether some b^j is within d·n! of n!.
K4.1 D For each fixed real b>1, uniformly over 0<=d<1, the count for 1<=n<=N of some integer j>=0 with |b^j-n!|<=d n! is N min(1,log((1+d)/(1-d))/log b)+O_b(N^(2/3)). Saturation is exact at d>=(b-1)/(b+1). ←K4.2,K4.8
K4.2 D For every fixed real b>1, the normalized interval discrepancy of log_b(n!) modulo one for n=1,...,N is O_b(N^(-1/3)); the bound is uniform in the target arc, not in a growing base.
K4.3 D For fixed real b1,b2>1 with irrational log b1/log b2, the pair of factorial logarithmic phases is equidistributed on the two-dimensional torus. Fixed relative-proximity events at one index have product limiting frequency. No quantitative joint rate is asserted. ←K4.1,K4.2
K4.4 C For 1<=n<=10^6 and closed tolerance 1/10 with j>=0, the counts are 289359 for base 2, 182010 for base 3, and 52876 for both at the same n. Three methods agree for eight declared rational tolerances, with tables at four cutoffs: two interval methods that share the Python Decimal logarithm agree on all 16 million marginal indicators, and an integer-only method with no logarithm reproduces every count and every stream digest. ⦿scope All 1<=n<=1000000; b=2,3; d in {1/10000,1/1000,1/100,1/20,1/10,1/4,1/2,3/4}; snapshots at 1000,10000,100000,1000000 ←K4.8
K4.5 D For fixed real b>1,c>0 and 0<alpha<1/3, the count for 1<=n<=N of some j>=0 with |b^j-n!|<=c n^(-alpha)n! is 2c N^(1-alpha)/((1-alpha)log b)+O_{b,c,alpha}(N^(2/3)+N^(1-3alpha)). Each one-sided window has half the leading constant. ←K4.2,K4.8
K4.6 D For fixed real b>1 and integer r>=1, along log_b N modulo one tending to tau on the circle, uniformly sampled starting indices n<=N give block-phase law (U+j(tau+log_b T) modulo one)_{j<r}, with U,T independent uniforms. These are all cluster laws; no global weak limit exists for r>=2, and r>=3 laws lie on the two-dimensional progression torus. ←K4.2
K4.7 D For fixed real b>1 and 0<d0,d1<(b-1)/(b+1), the simultaneous proximity frequency of n! and (n+1)! to powers of b equals P(log_b N modulo one)+o(1), with an explicit continuous nonconstant P. Its cluster set is a nondegenerate interval. The explicit Fourier-series truncation error after K terms is at most log b/(2 pi^3 K^2). ←K4.1,K4.6,K4.8
K4.8 F For real F>0,b>1,0<=d<1 and natural j, |b^j-F|<=d F iff (log F+log(1-d))/log b<=j<=(log F+log(1+d))/log b.
K4.9 D For each fixed real b>1 and integer r>=1, weighting the factorial block starting at n by 1/(n H_N) gives the global limiting law (U+jV modulo one)_{j<r}, U,V independent uniform circle variables. Distinct positions are pairwise independent, but r>=3 blocks are not mutually independent. Adjacent proximity events have product logarithmic density. ←K4.6
K4.10 D For fixed real b>1, let x_n=log_b(n!), tau_N=log_b N modulo one, and mu_tau be the law of (U,U+tau+log_b T modulo one), U,T independent uniforms. The supremum over all circular arcs I,J of the difference between the n=1,...,N adjacent empirical rectangle frequency and mu_tau_N(I x J) is O_b(N^(-1/3)(log(2N))^(2/3)), uniformly in arc positions, lengths and endpoints. The implied constant is not numerically evaluated. ←K4.6
K4.11 D For fixed real b>1, adjacent relative tolerances d_0,N,d_1,N held fixed throughout each horizon n<=N give count N P_b,d_0,N,d_1,N(tau_N) +O_b(N^(2/3)(log(2N))^(2/3)), uniformly for 0<=d_i,N<1. If the corresponding arc-length product dominates N^(-1/3)(log(2N))^(2/3), the relative asymptotic follows. For equal tolerance d_N=c N^(-alpha), c>0 and 0<alpha<1/6, the cluster set of the count divided by N^(1-2alpha) is [4c^2/((log b)(b-1)),4bc^2/((log b)(b-1))], with the triangular transition at the density jump described in the proof. This does not assert a theorem for tolerances varying as c n^(-alpha) within the sum. ←K4.8,K4.10
K4.12 D For finitely many fixed real bases b_i>1, factorial phases converge to Haar measure on the connected subtorus annihilated by all integer relations among 1/log b_i. Full joint independence is equivalent to rational independence of these reciprocal logarithms. Pairwise irrational logarithmic ratios do not imply independence of three or more bases; an explicit real-base counterexample is given. No independence assertion is made for the integer triple 2,3,5. ←K4.18
K4.13 D For fixed multiplicatively independent integer bases b1,b2>=2, the joint factorial-phase rectangle discrepancy is O_b1,b2(1/log N). The proof gives a finite bound with explicit constants for every N,H>=1 using elementary separation of distinct integer powers and an explicit second-derivative sum estimate. The constants are conservative and no optimal rate is asserted: for bases 2 and 3 the finite bound equals the trivial value 1 for every N<=10^13.
K4.14 D For fixed real bases b1,b2>1 and specified c>0,kappa>=1, assume |h1/log b1+h2/log b2|>=c max(|h1|,|h2|)^(-kappa) for every nonzero integer pair (h1,h2). Then joint rectangle discrepancy is O_b1,b2,c,kappa(N^(-1/(kappa+2))(log(2N))^(4/(kappa+2))), with an explicit finite constant in the proof. The hypothesis is verified for the real-base example e,exp(1/sqrt(2)) with kappa=1, but is not established here for the integer pair 2,3.
K4.15 D For fixed b>1, block length r>=1 and any fixed real s, sample factorial blocks with normalized weights n^(-s). For s<1 all cluster laws are (U+j(tau+log_b T_s) modulo one) for j<r, T_s independent of uniform U with density (1-s)t^(-s); r>=2 has no global limit. For s=1 the limit is progression Haar (U+jV), with U,V independent uniforms. For s>1 the limit is the exact atomic measure zeta(s)^(-1) sum n^(-s) delta_z_n, with total-variation error at most N^(1-s)/((s-1)zeta(s)). ←K4.6,K4.9
K4.16 D For fixed b>1 and r>=1, every real sequence s_N tending to one from either side gives progression-Haar convergence under normalized weights n^(-s_N). For each fixed integer character h, put A=sum h_j and B=sum j h_j. Uniformly for N>=2 and 3/4<=s<=5/4, its moment differs from the indicator of A=B=0 by O_b,r,h(|s-1|+1/log N). No condition on (s_N-1)log N is needed; this is a fixed-character estimate, not an asserted rate for discontinuous event probabilities. ←K4.6
K4.17 C For starting indices 1<=n<=1000000, bases 2 and 3, and eight declared rational relative tolerances, two interval methods that share the Python Decimal logarithm agree on all 16000000 adjacent-pair indicators and 16000016 marginal indicators, including factorial index 1000001, and an integer-only method with no logarithm reproduces the pair counts and stream digests at all 134 recorded horizons. At tolerance 1/10 the adjacent counts are 77276 in base 2 and 28819 in base 3. The interval methods made eight exact fallback calls and left no unresolved case. ⦿scope All starting indices 1<=n<=1000000, using factorials through 1000001; b=2,3; d in {1/10000,1/1000,1/100,1/20,1/10,1/4,1/2,3/4}; 134 snapshot horizons: 1000, 10000, 100000, 1000000 and the integer grids floor(2^18(1+k/64)), floor(3^11(1+2k/64)), 0<=k<=64 ←K4.8
K4.18 F For any finite index set and real coefficients c_i, bases b_i and value F, with the total real logarithm and division of Lean, sum c_i/log b_i=0 implies sum c_i*(log F/log b_i)=0. The accompanying finite-sum factorization sum c_i*(log F/log b_i)=log F*sum c_i/log b_i is also proved.
K5 h Consecutive indices — One base, one shift, neighboring n.
K5.1 F n ≥ 2, D > 1, nD(E−1) = (n+1)²(D−1): (D,E) = (n+1,n+2) or ((n+1)²,n+3).
K5.2 F For n ≥ 1, b ≥ 2, integer p: n!+p, (n+1)!+p, (n+2)!+p are not all powers of b. ←K5.1
K5.3 F x > 0, D > 1: a shift p gives ratios D, E of three shifted Γ values iff (D−1)(x+1)² = xD(E−1) and Γ(x+1)+p = xΓ(x+1)/(D−1).
K5.4 h For n ≥ 2, T_n | T_(n+1) | T_(n+2) only for p = 0, or p = −(n+1)n!/(n+2) with n+2 composite and at least 6. ←K5.1
```

### M | Distances from factorials to powers (67)

```text
M h How close can a power be to n!, and which shifts give powers.
M1 h Distance to the nearest cube — D(n) = min over integers m of |n! − m³|.
M1.1 F min(F − z³, (z+1)³ − F) ≤ |F − m³| for all integers F, z, m.
M1.2 F |7! − m³| ≥ 127 for every integer m. ←M1.1
M1.3 F |7! − m³| = 127 iff m = 17.
M1.4 F If C·n < |n! − m³| for all n ≥ 7 and all m, then C < 127/7.
M1.5 h For 7 ≤ n ≤ 1237 and all m: 7·|n! − m³| ≥ 127n, with equality only at n = 7, m = 17. ←M1.1
M1.6 h For n < 100 the only |m| ≥ 2 with 49|m³ − n!| ≤ 100n give 3!+2, 4!+3, 5!+5, 6!+9.
M1.7 C Among primes q < 10^8, only 2, 3, 5, 7 are cubes modulo 9 and modulo every prime ℓ ≡ 1 (mod 3) with ℓ < min(q, 1000) and ℓ ≤ ⌈49q/100⌉ (the mod 9 test once ⌈49q/100⌉ ≥ 6). ⦿scope primes q < 10^8, 5761455 of them
M1.8 h min over n ≥ 7 of D(n)/n is 127/7, attained only at 7! − 17³ = 127. ←M1.2,M1.3,M1.5,M1.9
M1.9 h D(n) > 100n/49 for every n ≥ 7, by cubic reciprocity and a lattice count in the Eisenstein integers. ←K3.4,M1.6,M1.7
M1.10 h D(n) > n²/4 for all sufficiently large n; no starting index is given. An earlier Fourier argument gives D(n) > n^A for each A < e^(2/3). ←M1.9
M1.11 C For every odd prime d ≤ 97, no prime q in (10^5, 10^12] passes the d-th power residue tests. Checked by a screen, a replay with five more moduli sharing its walking loop, and a control: the survivors number exactly the odd d-th powers prime to the moduli. ⦿scope primes q in (10^5, 10^12], 24 degrees / 24 degrees: survivor counts
M1.12 h A further solution with |p| ≤ min(n, 10^12) and k ≥ 3 would need every odd prime factor of k to be at least 101. ←K3.6,M1.11,M1.13
M1.13 h For n ≤ 10^6 and |p| ≤ n the only higher powers are 3!+2, 4!+3, 5!+5. The 17 candidate pairs were rechecked here; that there are no others above n = 10^5 was not reproduced. ←K3.6,K3.7
M1.14 h At distance t from n = (3q−1)/2 a solution needs q | ((2t−1)!!)² ∓ 4^t, so each fixed t ≥ 1 allows finitely many primes; for t ≤ 8 only 5!+5 = 5³ results. ←K3.6
M1.15 h The odd primes q ≤ 100000 with ((q−1)/2)!² ≡ ±1 (mod q²) are 3, 11, 31, 47, 53.
M1.16 h n = 2q−1 with shift −q needs q to be a Wilson prime, so there is no higher power for q < 2·10^13. ←J4.8
M1.17 h For fixed d with τ divisors, at most O(H^(1/τ)) shifts |p| ≤ H give m^k with d | k at indices n ≥ C·H^(1/τ).
M2 h Shifts that are d times a square — n! + d·t² = x² with d a fixed signed squarefree number.
M2.1 h For |d| dividing 210 and d ≠ 1 every solution of n! = x² − d·t² with t ≥ 1 has n ≤ 32, with no bound on t. ←M2.2
M2.2 h For n < 1000 (indices with an odd inert valuation excluded), the 31 classes have 154 pairs (x, t) with x ≥ 2, t ≥ 1 for d < 0, and 282 Pell orbit seeds for d > 0 (the seed (1, 0) is counted at both n = 0 and n = 1).
M2.3 h For d < 0 these classes give 159 solutions with an even exponent (5 above 2). ←M2.1
M2.4 h For d > 1 | 210 and t uniform in 1…T, the chance that some n! + d·t² is a square is (h/log ε)·(log T)/T + O(1/T), h orbits and ε the Pell unit; for d = 2 the values 1, 2!, 10! have limiting weights 1/4, 1/4, 1/2. ←M2.1
M2.5 h For d = 2 and n among 0, 1, 2, 10 the successful t up to 10^3, 10^6, 10^12 number 9, 24, 56; across the 15 positive classes, for n < 1000, only 3 values of t serve two factorials. ←M2.2
M3 h Index bounds for a fixed shift — How large n can be when n! + p = m^k, k ≥ 3.
M3.1 F q^(v_q(n!)) ≤ 2^n for every prime q.
M3.2 F q prime: if q^a ≤ 2^n implies some prime r dividing q^a has v_r(n!) ≤ v_r(q^a), then v_q(n!) ≤ a. ←M3.1
M3.3 F v_q(n!) ≤ a implies n < q(a+1).
M3.4 h For H = |p| ≥ 2, k ≥ 3: n < max(log₂ H, max over q | H of the first index with q^(v_q(H)+1) | n!). Improves the 6·log H of K3.1; a prime-power shift q^a gives v_q(n!) ≤ a. ←J2.2,M3.2,M3.5
M3.5 h n! > 4·2^n·T² holds for all n ≤ 6·10^6 except 1–7 and 17, where T is the part of n! on primes 1 (mod 4).
M3.6 h For q ≤ 13 prime, 1 ≤ a ≤ 256, both signs and every n with v_q(n!) ≤ a, n! ± q^a = m^k with |m| ≥ 2, k ≥ 3 has 19 signed solutions, all with n ≤ 6.
M3.7 h Those 19 are all solutions with a shift ±q^a in that range, at any n. ←M3.4,M3.6
M3.8 h If v_q(p) < v_q(n!) for every q | p, then every odd prime power dividing k is at most (2+o(1)) log n; a negative shift allows no even k for n ≥ 3. ←J2.3
M4 h Two factorials, one base — n! + p = b^i and m! + p = b^j with the same p > 0 and b.
M4.1 F F(R−1) = b^i(b^d − 1).
M4.2 F A prime q of b divides the difference exactly i·v_q(b) times. ←M4.1
M4.3 F Some prime of b divides R − 1. ←M4.1
M4.4 F The two indices differ by less than some prime of b. ←M4.3
M4.5 F A divisor of n! coprime to b is below R − 1. ←M4.1
M4.6 F P ≥ 2, primes of b ≤ P < q prime, n,t,p > 0, n!+p = b^i, (n+t)!+p = b^(i+d): n < 4Pq. ←J2.2,M4.4,M4.5
M4.7 F P ≥ 2, primes of b ≤ P, n,t,p > 0, n!+p = b^i, (n+t)!+p = b^(i+d): n < 8P². ←M4.6
M4.8 F Positive indices and shift p > 0: only (n, p) = (2, 2) and (4, 8) give two different powers of 2. ←M4.2,M4.4,M4.5
M4.9 C For positive n,t,p,i,d and b>=2 with all base primes at most 100, exactly (2,1,2,2,2,1), (3,1,3,3,2,1), (4,1,8,2,5,2), (5,3,81,201,1,1) solve the shared-power equations. Two exact complete enumerations agree on all 8619 support candidates. ⦿scope All base primes <= 100; n<8P^2,t<P by existing bounds; exact monotone certificates cover the unvisited tail; b,p,i,d initially unbounded. ←M4.4,M4.5,M4.7,M4.13,M4.17
M4.10 F For natural F<G, p>0, b>=2, d>=1 and i>=0, the shared-power equations are equivalent to G-F=XH, X=b^i>F, H+1=b^d, p=X-F and gcd(X,H)=1.
M4.11 F If F+p=b^i and FR+p=b^(i+d), b>=2 and d>=1, then b^i is the product over primes q dividing b of q^v_q(F(R-1)). ←M4.2
M4.12 F For positive n,t,p,i,d and b>=2 with all base primes at most 3, the only tuples (n,t,p,b,i,d) are (2,1,2,2,2,1), (3,1,3,3,2,1), (4,1,8,2,5,2). ←M4.3,M4.4,M4.5,M4.6
M4.13 D If all candidates have n<N,t<=T and base primes<=P, then C_P(n0!) >= (N+T-1)^T excludes every n>=n0, where C_P removes all primes<=P from n!. ←M4.4,M4.5,M4.7
M4.14 C For positive n,t,p,i,d and b>=2 with all base primes at most 500, exactly (2,1,2,2,2,1), (3,1,3,3,2,1), (4,1,8,2,5,2), (5,3,81,201,1,1) solve the shared-power equations. Two exact complete enumerations agree on all 984894 support candidates. ⦿scope All base primes <= 500; n<8P^2,t<P by existing bounds; exact monotone certificates cover the unvisited tail; b,p,i,d initially unbounded. ←M4.4,M4.7,M4.10,M4.11,M4.13,M4.17
M4.15 D Unconditionally n(log n-1-A(S))+1<t log(n+t), A(S)=sum_{q in support(b)} log q/(q-1). For every epsilon>0 there is P0 such that, for every P>=P0 and uniformly over all solutions with primes(b)<=P, n<(1+epsilon)P log P/log log P. Along solutions n->infinity, liminf P log n/(n log log n)>=1 for the largest base prime P. These two asymptotic statements also follow from M4.22 with t<P (M4.4). The earlier clause for t=o(n/log n) is dropped: by M4.22 no such sequence of solutions exists. ←M4.4,M4.5,M4.7
M4.16 D Assuming ordinary integer abc, there exists M such that for every 1<=n<m with m>=M, at most one positive shift p makes n!+p and m!+p powers of a common integer base>=2. The base may depend on p and has unrestricted prime support. No numerical M is supplied. This is Dubickas-Sha (2018) Corollary 4.7, equivalently Bugeaud-Luca (2006) Theorem 6.1, specialized to D=m!-n!: the only property of factorials used is that m!-n! tends to infinity. ←M4.10
M4.17 D For nonempty exact support S, let e_q=v_q(D)>0, Q=product q^e_q, g=gcd e_q, c=product q^(e_q/g). A positive shared shift exists iff Q>F and 1+D/Q=c^v for v>=1. All descriptions are p=Q-F, b=c^h,i=g/h,d=v/h with positive h dividing gcd(g,v). ←M4.10
M4.18 F For natural F,R,p,b,i,d with F,p>0,b>=2,d>=1,i<=d,F+p=b^i,FR+p=b^(i+d), F<R-1. Thus (n!)^2<(n+t)! whenever d>=i, including i=1. ←M4.1
M4.19 F For a positive common shift F+p=b^i,FR+p=b^(i+d), b>=2,d>=1,F>0: if B|F is squarefree and i does not divide v_q(F) for every prime q|B, then B divides (R-1)(b^d-1) and B<(R-1)^2. ←M4.2,M4.18
M4.20 F For a positive common shift with F>0,b>=2,d>=1, let a>=1 and B|F. If v_q(F)+a*v_q(B)<=i for each prime q|B, then B^a divides (R-1)(b^d-1)^a and B^a<(R-1)^(a+1). ←M4.2,M4.18
M4.21 D For every positive factorial pair with arbitrary base, n>=563 implies n<5*t*log(n+t). For every T>=1 all pairs with 1<=t<=T satisfy n<max(563,10*T*(floor(log_2(10*T))+1)); no bound on the base, shift, exponents, or base prime support is assumed. ←M4.18,M4.19
M4.22 D For every epsilon>0 exists n0(epsilon) such that all positive factorial pairs with n>=n0 satisfy t>(1-epsilon)*n*loglog(n)/log(n), uniformly over all other parameters, with unrestricted base support. Equivalently for every epsilon>0 exists T0(epsilon) such that t>=T0 implies n<(1+epsilon)*t*log(t)/loglog(t). No numerical threshold or existence statement is asserted. ←M4.18,M4.20,M4.21
M4.23 C For positive integers n,t,p,i,d and integer b>=2 with 1<=t<=100, the complete tuples (n,t,p,b,i,d) solving n!+p=b^i,(n+t)!+p=b^(i+d) are (2,1,2,2,2,1),(3,1,3,3,2,1),(4,1,8,2,5,2),(5,3,81,201,1,1). The base and its prime factors have no ceiling. ⦿scope All n>=1,1<=t<=20,p,i,d>=1,b>=2; unrestricted base support; rigorous n<1600, independently enlarged primary n<2880. / All n>=1,1<=t<=100,p,i,d>=1,b>=2; unrestricted base support; rigorous n<10000, independently enlarged primary n<17600. ←M4.18,M4.19,M4.20,M4.21,M4.24,M4.25
M4.24 F For b>=2,i,d>=1,k=i+d and D=b^k-b^i, (b-1)^k<D<b^k and 2^(k-1)<=D.
M4.25 D For any positive F,D, every positive shift to two common-base powers is found by 2<=k<=bit_length(D) and the unique candidate b=floor(D^(1/k))+1, followed by exact power and positivity tests. Equivalently use the least b>=2 with b^k-b>=D and strip b from D. Each base has at most one possible upper exponent; exact repeated-base jumps, polynomial/root Newton inversions preserve completeness. For factorial pairs, the M4.20 weighted and the forced-prime prefilters also preserve completeness. ←M4.2,M4.5,M4.10,M4.20,M4.24
M5 h Squares above and beside n! — K(n) = least a > 0 with n! + a² a square; P(n) = distance to the nearest square.
M5.1 C For 2 ≤ n ≤ 5000 and s = ⌊√n!⌋, (s+j)² − n! with 1 ≤ j ≤ n is a square 33 times, never for n ≥ 19; the nearest square is within (n!)^(1/5) only at n = 2, 4, 5, 7. ⦿scope 2 ≤ n ≤ 5000
M5.2 h The n ≤ X with a square within (n!)^(1/5) of n! number O(X^(999/1000)); tighter tolerances give savings 1/50 and 1/34.
M5.3 h Assuming the abc conjecture, log K(n) / log n! tends to 1/2.
M6 h Cube-root phase and sampling — What the cube gap says about fractional parts.
M6.1 h For n ≥ 7 the distance of (n!)^(1/3) to the nearest integer exceeds 100n/(49(3r²+3r/2+1/4)), r = (n!)^(1/3). ←M1.9
M6.2 h With |p| ≤ ⌊100n/49⌋ and X ≥ 6, exactly four pairs (n ≤ X, p) give cubes, so the three uniform experiments have different exact probabilities. ←M1.6,M1.9
```

### N | Side problems around factorials (110)

```text
N h Even powers near n!, shared shifts, square brackets, and the distribution of the solutions of n! = m² − t².
N1 h Even powers near n! — D_k(n) = min over integers m of |n! − m^k|.
N1.1 F For even k, z ≥ 0 and any integers F, m: min(F − z^k, (z+1)^k − F) ≤ |F − m^k|.
N1.2 F |7! − m⁴| ≥ 944 for every integer m. ←N1.1
N1.3 F |7! − m⁴| = 944 iff m = 8 or m = −8.
N1.4 h D4(n) > 11n²/9 for 5 ≤ n ≤ 400, D6(n) > 11n²/9 for 7 ≤ n ≤ 400, and for 7 ≤ n ≤ 400 7·D_k(n) ≥ 944n (k = 4, 6) with equality only at n = 7.
N1.5 h No prime q < 10^6 with q ≡ ±1 (mod 8) is a nonzero square modulo every prime ℓ ≡ 1 (mod 4) with ℓ < 1300 and 10ℓ ≤ 9q.
N1.6 h For 2 ≤ n ≤ 5000 the least D4(n)/n⁴ is 1/32 (n = 4 only) and the least D6(n)/n⁴ is 1/144 (n = 6 only).
N1.7 C For n < 400 the only m ≥ 2 and even k ≥ 4 with 9|m^k − n!| ≤ 11n² give 3! + 10 = 2⁴, 4! − 8 = 2⁴ and 6! + 9 = 3⁶. ⦿scope n < 400
N1.8 C For 400 ≤ n ≤ 100000 and primes q with 2q ≤ n < 3q, q⁴ divides n! + q² only at (n, q) = (10447, 4451) and (70929, 35221), and there exactly q⁴. ⦿scope 400 ≤ n ≤ 100000 / the two hits: exactly q^4
N1.9 h D4(n) > 11n²/9 for n ≥ 5, and the least D4(n)/n over n ≥ 7 is 944/7, only at n = 7. ←H1.11,H1.12,N1.2,N1.3,N1.4,N1.5
N1.10 h D6(n) > 11n²/9 for n ≥ 7 with least D6(n)/n = 944/7 at n = 7. For |m| ≥ 2 and k divisible by 4 or 6, |m^k − n!| ≤ n² only for 4! − 8 = 2⁴ and 6! + 9 = 3⁶. ←M1.7,M1.9,M3.4,N1.4,N1.9
N1.11 h |m^k − n!| > n²/9 for all n, |m| ≥ 2 and even k ≥ 4. Through n = 100000 the only hits with |m^k − n!| ≤ n² are the two of N1.10. ←M3.4,N1.7,N1.8,N1.9,N1.10
N1.12 h D4(n) > n⁴/81 and D6(n) > n⁴/81 for all sufficiently large n; no starting index. ←M1.10,M3.4,N1.13
N1.13 h For each δ > 0 and large n: if n! + h is a square and h is not a nonnegative square, then rad|h| > n^(4√e − δ); if also |h| ≤ n^A, the squarefree part of h does too. ←H1.18
N1.14 h Under GRH for Dedekind zeta functions, for each fixed k ≥ 3: liminf log D_k(n)/√n > 0 (at least 1/16 if 4 | k, and 1/(4(r−1)(3r−2)) for an odd prime r | k).
N2 h One shift for two factorials — n! + p = x^k and (n+1)! + p = y^k, where n + 1 = a^k.
N2.1 F 0 ≤ u < v gives v^r ≤ v^(r+1) − u^(r+1).
N2.2 F u, v ≥ 0 distinct: max(u,v)^r ≤ |u^(r+1) − v^(r+1)|. ←N2.1
N2.3 F x^k = F + p, y^k = a^k·F + q (x, y, a ≥ 0): y = ax and q = a^k·p, or |q − a^k·p| ≥ max(y, ax)^(k−1). ←N2.2
N2.4 F x² = F + p, y² = a²F + p give (ax − y)(ax + y) = (a² − 1)p.
N2.5 F With a ≥ 2, x, y ≥ 0, p ≠ 0: ax + y ≤ (a² − 1)|p|. ←N2.4
N2.6 F k ≥ 2, N ≥ 2, a ≥ 0, x ≥ 0, y ≥ 1, p ≠ 0, a^k = N + 1, x^k = F + p, y^k = (N+1)F + p: F < N·p². ←N2.3
N2.7 F k ≥ 2, j ≥ 1, a^k = j + 2, p ≠ 0 and (j+1)! + p, (j+2)! + p both k-th powers of integers: j! < p². ←N2.6
N2.8 F No integers x, y have y³ − x³ = 35280.
N2.9 F In the setting of N2.7 with a ≥ 2 and |p| ≤ 11664: (j, a, k) = (7, 3, 2) and p = −10044 or 11664. ←N2.7,N2.8
N2.10 F 8! − 10044 = 174², 9! − 10044 = 594², 8! + 11664 = 228², 9! + 11664 = 612².
N2.11 h With n ≥ 3, n + 1 = a^k and 0 < |p| ≤ 10^12, exactly 137 shifts make n! + p and (n+1)! + p both k-th powers: 54 at n = 8 and 83 at n = 15, all squares. ←N2.7
N2.12 h If m!/n! with m > n ≥ 0 is a k-th power > 1 (k ≥ 2), then m = n + 1; so the least shared shift over all such pairs is that of N2.9. ←N2.9
N3 h Square brackets around n! — x² = n! − a·t < n! < y² = n! + b·t with coprime weights a, b and t > 0.
N3.1 F Rationals with x² = F − a·t and y² = F + b·t satisfy b·x² + a·y² = (a+b)·F.
N3.2 F For a ≠ 0 over ℚ: some t (of any sign) gives x² = F − at and y² = F + bt iff bx²+ay² = (a+b)F. ←N3.1
N3.3 F a + b ≠ 0, u ≠ 0, ab = d·u²: the conic has a rational point iff F = X² + d·Y² has one.
N3.4 F x² + y² = 2F is solvable over ℚ iff X² + Y² = F is. ←N3.3
N3.5 h Over the indices n < 1000 passing the inert-prime test there are 661 brackets with x, y > 0 for coprime a, b ≤ 12; 74 of the 91 ratios occur; the largest index is 28. 170 intervals give an inert prime in (n/2, n] for every n from 1000 to 100Q². ←N3.3
N3.6 h The 661 brackets of N3.5 are all brackets with x, y > 0 and a, b ≤ 12 at every n. ←N3.5
N3.7 h The only positive squares equidistant from a factorial are 12² and 36² about 6!. ←N3.5
N3.8 h d(n), the least squarefree d > 0 with n! a norm from Q(√−d), has d(10) = 3, d(50) = 62, d(99) = d(100) = 1262777 (full table in results). ←N3.3
N3.9 h c·n^δ ≤ d(n) ≤ 2^(n/2 + O(√n)) with absolute c, δ > 0. ←N3.3
N3.10 h Under GRH for Dirichlet L-functions: exp(c·√n) ≤ d(n) ≤ exp((2(log 2)² + o(1))·n/log n). ←B3.15,N3.9
N4 h Distribution of the solutions of n! = m² − t² — Statistics over all positive solutions of m² = n! + t², and over x² + y² = (n!)^k.
N4.1 C Complete gcd spectra for m>t>=1, m²-t²=n!, agree by independent methods for 4<=n<=30. All g<=n are checked for 4<=n<=5000; the small-gcd table fails exactly at the initial indices 4,...,11. All g<=floor(n²/25) are checked for 12<=n<=1000, and 166 prime-square sharpness witnesses are checked. Large scans compare exact count formulas, not every individual representation. ⦿scope 12<=n<=1000, every integer 1<=g<=floor(n²/25) / 4<=n<=30, complete positive representation gcd spectra; additional direct square scan for 4<=n<=10 / 4<=n<=5000, every integer 1<=g<=n
N4.2 D For n>=12 and 1<=g<=n, the number of positive m>t with m²-t²=n! and gcd(m,t)=g is B=2^(pi(n)-1), except zero for g=p prime in (n/2,n], and B/2 for g=p or 2p with n/3<p<=n/2 prime. The proof is elementary and does not use Nagura. ←N4.8
N4.3 D Under uniform sampling of positive representations m>t>=1 of m²-t²=n!, for n>=12 P(gcd<=n)=(n-pi(n)+pi(floor(n/3)))*2^pi(n)/tau(n!/4). Its logarithm is -(c0-log 2+o(1))*n/log n, c0=sum_{j>=2}log(j)/(j(j-1)). For integer 1<=K<=floor(n/3), gcd conditioned on gcd<=K is exactly uniform. ←N4.2,N4.8
N4.4 h For uniform positive representations of m²−t²=n!, H=n!/4, b_p=log(p)/(2(p−1)), independent uniform U_p on [−1,1], X=sum b_p U_p and Y=−sum b_p(|U_p|−1/2). E log G=(log H)/4−κn+o(n), κ=(log 2+π²/8−1)/4. The exactly centered shift/gcd pair converges in every finite L^r under the common-quantile coupling to (|X|,Y); written proof awaiting independent referee. ←N4.9
N4.5 h x² + y² = (n!)^k with x, y > 0: for odd k exactly n = 2, 6; for even k ≥ 2 exactly n ≥ 5.
N4.6 h For 4 ≤ n ≤ 10 the lattice points on x² + y² = (n!)², grouped by n!/gcd(x, y), match the Gaussian-prime formula.
N4.7 h For a uniform lattice point on x² + y² = (n!)², the angle and (log C − μ_n)/n, C the primitive hypotenuse, converge to an independent pair: uniform angle and a non-Gaussian W. ←N4.6
N4.8 D For n>=4, g>=1, put L=n!/g² when integral. The number R_n(g) of positive m>t>=1 with m²-t²=n! and gcd(m,t)=g is 2^(omega(L)-1) if g²|n! and (v2(L)=0 or v2(L)>=3), and zero otherwise. There are tau(n!/4)/2 representations; R_n(1)=2^(pi(n)-1).
N4.9 D For a uniform divisor u of H=n!/4, v=H/u and g=gcd(u+v,|u-v|), each odd-prime valuation is min(j,e-j), with j uniform on 0,...,e. At two, the central split j=e/2 has gcd valuation e/2+1. The exact real moment sums factor into local finite sums; the gcd support size is product_{p^e||H}(floor(e/2)+1). ←N4.8
N4.10 D For n>=12 and real 1<=X<=n²/25, S_n(X)/B_n=floor(X)-sum_{n/2<p<=X}floor(X/p) -(1/2)sum_{n/3<p<=min(n/2,X)}floor(X/p), B_n=2^(pi(n)-1). Primes above n are included. The constant 1/25 is asymptotically optimal for this classification: n=5p-1,g=p² has actual count B_n/2 instead of the extrapolated B_n. ←N4.8
N4.11 D For n>=12, all real X>=1 satisfy 0<=Psi(X,n/2)-S_n(X)/B_n<=X*E_n, where E_n=q2^-1+sum_{3<=p<=n/3}q_p^-1+(1/2)sum_{n/3<p<=n/2}(p^-1+p^-2), q2=2^floor((v2(n!)-1)/2), q_p=p^ceil(vp(n!)/2). E_n=(log(3/2)/2+o(1))/log n. This is a uniform absolute error bound. ←N4.8,N4.10
N4.12 D For each fixed alpha>0, S_n(n^alpha)/(2^(pi(n)-1)*n^alpha)=rho(alpha)+O_alpha(1/log n). Uniform representation sampling gives P(G<=n^alpha)=2^pi(n)*n^alpha/tau(n!/4) times that bracket; conditionally G/n^alpha converges to Uniform[0,1]. The logarithmic probability is -(c0-log 2+o(1))*n/log n; the same logarithmic rate holds for any T_n>=1 with log T_n=o(n/log n). ←N4.3,N4.11
N4.13 h For every natural r, (2*r+5)^2<=25*3^r. Auxiliary scalar source only: Lean 4.24.0 and lake are unavailable in this run, so the draft has not been built or audited. It does not formalize the complete factorial gcd arguments.
N4.14 h Closed local rational moments for A=a−2J and the gcd exponent B include the midpoint correction at 2. Cov(X_n²,Y_n)<0 for n>=6; Cov(X²,Y)=−sum b_p³/12<0 and Cov(X,Y)=0. Both signed marginals have negative fourth cumulants. Written proof awaiting referee. ←N4.4,N4.9
N4.15 h The characteristic function of (X,Y) decays exponentially in Euclidean frequency, by prime bands with uniformly nonzero local variance. The signed joint law has a positive real-analytic density everywhere; folding gives the law of (|X|,Y) on the positive half-plane. Written proof awaiting referee. ←N4.4,N4.14
N4.16 h For any nonempty mixture of admissible gcd strata g<=T_n with log T_n=o(n), the signed log ratio converges to sum b_p sigma_p for independent fair signs, with L² coupling error O(sqrt(log n/n)+log T_n/n). The shift converges weakly to its absolute value. If a statistic of the gcd has a weak limit it is asymptotically independent of the shift. In particular G/n^alpha conditioned on G<=n^alpha has joint product limit Uniform[0,1] times the folded sign law, for fixed alpha>0. ←N4.4,N4.8,N4.12
N4.17 C Direct rational sums agree with closed local moments for a=1,...,2000 in both parity modes (4000 vectors). For 4<=n<=24 all 316712 positive representation gcd/ratio records agree by two methods; 42 global rational moment vectors and 3229 gcd-stratum coefficient-loss checks pass. ⦿scope Every a=1..2000 in both parity modes / Every n=4..24 with weights 1 and p / Every positive representation, n=4..24 inclusive ←N4.8,N4.9
N4.18 h For real b,c,s with c<=b and |s|<=1, |b*s−c*s|<=b−c. Auxiliary source for the conditional sign coupling only.
N4.19 h H=n!/4, e=v2(H), U_n the odd unitary divisors of H, d_n=max_{D in U_n,D>1} max(v2(D-1),v2(D+1)). A Brown pair requires d_n>=e; D=1 cannot yield a gap of one. For d_n<e, d_n+1 is the least excluding power-of-two exponent for all nonempty odd block assignments. ←N4.8
N4.20 h Capped signed depth is computed by normalized modular half-products and inverse products with reversed-bit prefix matching, or by base-5 discrete logs and complementary subset sums. Both exclude the empty-empty combination and treat cap saturation as inconclusive above the cap. Written algorithm correctness arguments pending independent review. ←N4.19
N4.21 C Two exact methods agree for every n=4,...,180; cap=min(v2(n!/4),64). At 4<=n<=8 the depth equals the full cap e; at every 9<=n<=180 it is strictly below the cap, and hence the exact depth d_n is obtained and is less than e. No unrestricted conclusion. ⦿scope Every n=4,...,180; precision cap min(e,64), e=v2(n!/4) ←N4.20
N4.22 h For odd unitary D of H put R_n(k)=min signed residue modulo 2^k over D>2^(k-1), with empty-set sentinel 2^(k-1)+1. Primitive t exceeds P_n=min(R_n(e)-1,2^(e-1)-1,floor sqrt((H-1)/4)). For arbitrary positive m,t with m²−t²=n!, t²<2^(e-1), H>4t², put r=v2(gcd(m,t)); then v2(t)=r and R_n(e-2r)<=(t/2^r)^2. Taking the least odd ceiling square root and the minimum over allowed r gives A_n of equation (2), with every positive t>A_n. Written proof pending review. ←N4.8,N4.19
N4.23 C Actual full integer products and independently factored modular products with saturated sizes agree on every one of 1056 queried (n,k) residues for 4<=n<=70. The resulting certificate values satisfy A_n>=n for 26<=n<=70 and A_n>=n² for 46<=n<=70. At n=70 P_n=127775076387908 and A_n=262143. These are certificate values, not exact least gaps. ⦿scope Every n=4,...,70, all 1056 queried (n,k) pairs of the certificate ←N4.22
N4.24 h For natural d,a,h, if 1<=d and h<=a then d*h²<=(d*a)². Auxiliary proof source only; no full formalization of the gcd-adaptive reduction.
N4.25 h H=n!/4, D odd unitary, E=H/D, sign s=D−E=±1. Each odd-prime character row is S_i+(T_i+c_i)y_i=((1−s)/2)c_i over F2, including the 2-block in T_i. Every even-exponent zero diagonal column is independently free; diagonal-one even coordinates are forced. Retain odd rows and free-column rows to get projected matrix A_n and nullity q_n; per sign at most 2^q_n core assignments with common free set F_n. A_n 1=c+(e mod 2)ell for ell the retained 2-character column, so negative sign is feasible for even e and for odd e iff ell is in the column span. ←A1.1,B5.1
N4.26 h For an odd prime p<=n with even a_p=v_p(n!), membership in F_n is equivalent to the Legendre symbol of −prod_j d_j! modulo p being +1, where d_j are base-p digits of n. Strip the powers of p and iterate the Wilson block product. For p>sqrt(n), n=kp+r with k even, the test is the symbol of −k!r!. ←N4.25
N4.27 h For each sign s compute max v2(D−s) over nonempty odd unitary D satisfying N4.25, with empty sentinel 0. Both signs below e exclude a Brown pair. Per affine core D0 search free blocks for product s/D0 modulo powers of 2, by modular product joins or base-5 additive logs with reversed-bit prefix matching. Time O*(2^(q_n+ceil(f_n/2))) and space O*(2^q_n+2^ceil(f_n/2)); hash version expected time. PNT gives f_n<=(1−log2+o(1))*pi(n). If q_n=o(pi(n)), time exponent at most (1−log2)/2 times pi(n), but the nullity hypothesis is unproved. ←N4.20,N4.25
N4.28 h In each nonempty affine family D=D0 times a subset of free blocks, maximal product U=D0*prod(free blocks), minimal L=D0 when D0>1 or the smallest free block otherwise. Positive sign requires U²>H; negative sign requires L²<H. Remove failing cores before computing signed dyadic depth; retain sign. This is a family-level necessary filter, not simultaneous exact size testing of every modular survivor. ←N4.25,N4.27
N4.29 C For all 1197 n=4..1200, independent affine elimination, modular product and additive-log MITM methods agree before and after sign-sensitive size filtering. 127463 odd-prime rows and 42757 even-exponent digit membership checks; 124187 nonempty actual odd unitary assignments through n=50 checked directly. Character/dyadic survivors 4,5,6,7; after size only 4,5,7. q=0 for 475..1200; max f=42; max restricted depth=48 at 1118, cap64, e1110. Finite evidence only. ⦿scope All 124187 nonempty odd unitary assignments for n=4..50, both signs; additional 8522 assignments including empty at n=4..35 / All 42757 even-exponent odd-prime occurrences for n=4..1200 / Every n=4..1200, both signs, cap=min(e,64); all free sets and cores; both depths before and after endpoint filter ←N4.26,N4.27,N4.28
N4.30 h For natural H,D,E,L,U, if D>0, D*E=H and L<=D<=U then E<D implies H<U*U and D<E implies L*L<H. Auxiliary source for N4.28 only.
N4.31 h H=n!/4=D*E, D odd unitary, s=D−E=±1. At odd p_i choose additive character ell_i modulo d_i=2^v2(p_i−1). With S_i=sum_{j!=i}a_j ell_i(p_j)y_j, T_i=sum_{p!=p_i}a_p ell_i(p), the necessary character constraints are exactly S_i+(ell_i(−1)−T_i)y_i=ell_i(s) mod d_i. Dyadic congruence D=s mod 2^e is equivalent to the mod-4 sign bit and base-5 log of sign-normalized D equal to zero mod 2^(e−2), with e=1,2 handled separately. ←N4.20,N4.25
N4.32 h At each depth k, solve residual congruence rows of order at least 2^k by subtracting fixed integer contributions and dividing by 2^(k−1). Free active exponents are divisible by 2^(k−1). Columns with exponent divisible by 2^k have zero off-diagonal bits, so each is independently free or determined by its unique diagonal row after fixing low-valuation coordinates. Consistent parent has 2^q_k children, q_k projected binary nullity. Freeze even low-valuation zero columns. At K=1+max v2(a_j) no free coordinates remain; check all remaining higher bits directly. Full ranks at every reached stage exclude the positive sign and leave at most one negative assignment. ←N4.31
N4.33 h Full lifting takes O*(2^sum_{j<=K}q_j) time; stopping at fixed k and applying a signed dyadic MITM exclusion test takes O*(2^(sum_{j<=k}q_j+ceil(|F_k|/2))). For fixed integer d>=2, the proportion of odd primes with d|v_p(n!) tends to beta_d=sum_{j>=1}1/(dj(dj+1))<pi²/(6d²), so |F_k|<=(beta_{2^k}+o(1))*pi(n) for fixed k. Conditional on sum of nullities=o(pi(n)), hybrid exponent at most beta_{2^k}/2 times pi(n); no rank asymptotic proved. ←N4.27,N4.32
N4.34 C All 1997 indices 4..2000, 327253 odd-prime row occurrences; pure odd-prime 2-power character tests leave 113 signed nonempty assignments at 97 indices (last 1552). Full dyadic-compatible assignment sets agree between two constructions, leaving exactly 4,5,7; size and actual gap confirm those three. Direct enumeration checks 248374 nonempty signed assignments through 50. Combined lifting has max two simultaneous cores and one child per parent at 1975 indices, all 1553..2000 included. Four tests pass, including 500 synthetic matrices. No eventual claim. ⦿scope 500 deterministic synthetic binary congruence systems with mixed power-of-two row orders, plus focused carry, forced column and factorial sign tests / All 248374 nonempty signed odd unitary assignments for n=4..50 / Every n=4..2000, both signs, full odd-prime 2-power characters and full dyadic modulus ←N4.31,N4.32
N4.35 h For natural a,b,d with d!=0, Nat.ModEq (2*d) (a*d) (b*d) iff Nat.ModEq 2 a b. Auxiliary cancellation step only.
N4.36 h For O=odd-prime odd-exponent columns and R={p in O:p=3 mod 4}, r=|R|, the principal binary matrix satisfies M+M^T=cc^T+diag(c), c=indicator R, of rank 2 floor(r/2). The projected nullity q<=|O|−floor(r/2); PNT in fixed residue classes yields q<=(3 log(2)/4+o(1))*pi(n). With the mod-4 sign row, homogeneous kernel projection onto R is self-orthogonal and has dimension <=floor(r/2). No eventual full rank follows. ←N4.25,N4.31
N4.37 h Gallagher PNT, with the exceptional-zero contribution removed in the favorable direction, implies an absolute delta>0 such that for all sufficiently large n every odd squarefree 1<d<=floor(n^delta)/4 has Legendre symbol −1 at at least a quarter of the terminal primes n/2<p<=n. Thus every nonzero projected kernel word has squarefree support product above this threshold; likewise the symmetric difference of distinct same-sign cores. Terminal code on any disjoint prefix with product <=floor(n^delta)/4 is injective with minimum relative weight >=1/4. No numerical delta or full-matrix rank asymptotic asserted. ←N4.25
N4.38 D Write H=ABV where A,B are the two fixed block products of a quadratic-character core, V the free-block product, pairwise coprime. D=Au,E=Bv,uv=V,gcd(u,v)=1. For m|AB and m²>V, m_A=gcd(A,m),m_B=m/m_A. Residues of u modulo (m_A,m_B) are (−sBV,s/A); those of v are (−s/B,sAV). CRT gives both residues; min(u,v)<=sqrt(V)<m forces one cofactor equal to its canonical residue. Test both as positive unitary divisors of V not exceeding sqrt(V), deduplicate, and check exact gap. At most two candidates per core; no subset search under the strict threshold. ←N4.25,N4.31
N4.39 h Using B8.23 fixed-band valuation mass, log(V_even)=(1/2+o(1))*log H and V<=V_even. Thus (H/V)²>V eventually. For every fixed 1/2<alpha<=1 the fixed-block prefix through n^alpha also has m²>V eventually. N4.38 then gives a complete Brocard decision algorithm with time O*(2^q) for first-level projected nullity q, independent of the free-subset dimension; no uniform subexponential rank theorem or unrestricted exclusion follows. ←B8.23,N4.38
N4.40 C Every n=4..3000: two exact core constructions and CRT residue reconstructions agree for 3378 signed cores, 462913 odd-exponent column occurrences. Fixed envelope V_even³<H² for all; the least fixed prefix modulus m<V at 2766 indices. 3003 unitary congruence candidates including trivial D=1; for 8..3000 only the trivial assignment. Actual gaps give (4,5),(5,11),(7,71). Brute 252 free assignments through 50; 1866 synthetic signed tests, including 1210 with m<=V and 13 two-candidate cases. 221621 nonzero exploratory terminal-code words checked by Walsh transform and XOR. q=0 at 2987 indices, q=1 at 10 (last 474). Five focused tests and byte-identical smoke prefix passed. Finite results only. ⦿scope 252 free-subset assignments across signed cores n=4..50, and 1866 synthetic signed tests satisfying m²>V / All 221621 nonzero subsets of exploratory odd-prime prefix with product<=n², n=4..3000 / Every n=4..3000, 3378 signed first-level cores; 462913 odd-exponent column occurrences ←N4.36,N4.38
N4.41 h For natural u,v,m, u*v<m*m implies u<m or v<m. Auxiliary scalar size implication only.
N4.42 h For fixed epsilon in (0,1/4) there is delta>0 with Q=floor(n^delta). Uniformly for m=2^k and odd squarefree d>1 with max(4,m)d<=Q, primes n/2<p<=n, p=1 mod m have nonresidue log mass for (d/p) at least (1-2 epsilon)(theta(n)-theta(n/2))/(2 phi(m)). A possible exceptional real zero strengthens this inequality. Aggregate Fourier inversion gives simultaneous small-prefix signatures, with at most one exceptional direction. ←N4.37
N4.43 h With Q as in N4.42, distinct signed first-level projected cores differ on a prime support product d with 4d>Q, even across opposite signs. At lifting level k>=2 every nonzero projected kernel word has 2^k d>Q. Small-prime column sets inside the conductor budget are independent; combining with reciprocity bounds the first nullity by |O_1|-|S|+floor(|O_3|/2) for independent S subset O_1 with the mod-4 row. The self-orthogonal projection also admits two disjoint information sets. ←N4.32,N4.36,N4.42
N4.44 h Using B8.23, after fixed k>=1 lifting stages the free product V has log V <= (2^-k+o(1))log H. The product M_alpha of fixed blocks at p<=n^alpha has log M_alpha >= (alpha(1-2^-k)+o(1))log H. Thus M_alpha^2>V eventually for fixed alpha>1/(2(2^k-1)); N4.38 then gives at most two completions per reached core. No uniformity for growing k is asserted. ←B8.23,N4.32,N4.38,N4.39
N4.45 C For every n=4..3000, two terminal classifiers agree on all 6756 canonical residues of 3378 signed N4 cores: 3732 fail r^2<=V, eight fail r|V, zero fail gcd(r,V/r)=1, and 3016 pass before 13 duplicate completions leave 3003 assignments. For n>=8 in this finite range, 377 of 378 nontrivial cores fail both size tests; only the negative core at n=1440 fails both divisibility tests. Six further nondivisor residues (n=55,79,159,509,578,1985) are second-completion attempts in the empty positive core. Only D=1,E=H survives for n=8..3000; exact gaps retain (4,5),(5,11),(7,71). All eight nondivisor residues are nonsquares, which alone is a unitary-divisor obstruction, not a proof of ordinary nondivisibility. ⦿scope All n=4..3000; 3378 signed cores; 6756 residues; 520 exhaustive terminal controls; 252 brute free assignments through50. ←N4.25,N4.38,N4.40
N4.46 D Unconditionally, let V be an odd square, e>=3 and m=2^e. A unitary divisor u of V with u=1 mod m is either 1 or at least (2^(e-1)-1)^2. Thus V below that threshold leaves only u=1. If only V<m^2 is assumed, uv=V with gcd(u,v)=1 and u=1 mod m implies u=1 or v=1 with V=1 mod m; it excludes proper nontrivial splits, not the endpoint. Ordinary divisibility is insufficient: V=29241=3^4*19^2,m=256 has secondary residue57<=sqrt(V) dividing V, but gcd(57,V/57)=57. The endpoint V=49,m=16 retains u=1 and49. These algebraic controls are not factorial indices. ←N4.38
N4.47 D Unconditionally, for every k>=1 and n=9^k+2, a3=v3(n!)=(n-3)/2 is even and -H/3^a3=1 mod3, so 3 is genuinely free in the original positive empty N4 core. Refine that core by assigning every other free block to E, leaving A=1,V=3^a3,B=H/V. With m=2^(v2(n!)-2), the two CRT residues are (1,V) for k>=2 since V<m, and (1,17) at n=11 where V=81,m=64. The secondary residue always fails size; only u=1 remains. The infinite family is defined independently of the test. This excludes only the specified refined assignment class, not full original cores or Brocard solutions at these indices. ←N4.25,N4.26,N4.38
N4.48 D Unconditionally, for every n>=256 let S=F_n intersect {3,5,7}, where F_n is the actual N4 free set. In the positive empty core, assign all free blocks outside S to E. For V=product_(p in S) p^vp(n!) and e=v2(n!)-2, every unitary divisor u of V satisfying u=1 mod2^e equals1. Proof: V^24<2^(45n), while s2(n)<=n/16-4 implies V<(2^(e-1)-1)^2; apply N4.46. Only this refined core is excluded. The family n=9^k+2, k>=3, guarantees the retained set contains a genuinely free 3-block infinitely often; arbitrary larger free sets and other signed cores remain open. ←N4.25,N4.46,R4.6
N4.49 F For natural u,V,m, the conditions u≤V<m and u%m=1 imply u=1. ←N4.47
N4.50 h For fixed k>=1, odd p<=n is free at level k iff 2^k divides a_p and -U_p(n)/4 is a gcd(2^k,p-1)-th power modulo p, with U_p the stripped factorial unit. For fixed 0<=a<b<=1 the Cesaro mean of log free-block mass in n^a<p<=n^b divided by log H is (b-a)c_k, c_k=(1+2*4^(-k))/(3*2^k). The candidate proof uses factorial character sums over complete p-blocks and PNT in fixed progressions; it also gives a mean bound on intervals in [X,2X] of length X^(1-o(1)). S={n>=8:V_1^3<=H} has lower density at least 1/4 by Markov. A sign-transition argument without factorial character-sum input gives limsup mean log V_1/log H<=3/8. Written proof awaiting independent review. ←N4.26,N4.32
N4.51 h For each fixed k>=1 and 0<=a<b<=1, log of the product of level-k free blocks in n^a<p<=n^b, divided by log H, converges in natural density to (b-a)c_k with c_k=(1+2*4^(-k))/(3*2^k). Candidate proof combines B8.23 fixed-band valuation mass and an explicit two-prime mixed-character autocorrelation estimate followed by a weighted second moment. Also local density on intervals in [X,2X] of length X^(1-o(1)); no pointwise or uniform-growing-depth claim. No independent review yet. ←B8.23,N4.50
N4.52 h For r=1,2 define P_{k,r} as least prime cutoff with fixed-block prefix product M_k(n;P)^r>V_k. For fixed k, log P_{k,r}/log n converges in density to c_k/[r(1-c_k)] (failure to exist treated as infinity). At depth one this is 1/3 for one-way and 1/6 for two-way. When modulus>V, a single canonical u reconstructs at most one unitary split. Uses candidate density law N4.51; no uniform eventual prefix bound claimed. ←N4.38,N4.44,N4.51
N4.53 h Let H=ABV, A,B,V pairwise coprime positive, B even, D=Au,E=Bv, uv=V a unitary split, m=AB, H>V(V+1). Among survivors D-E congruent s mod m, s=+/-1, exact gap is equivalent to min(D,E)>V. On S={n>=8:V_1^3<=H}, independently defined from free digits, full fixed modulus rejects every nontrivial completion of the original positive empty core. For n>=256 in S, canonical negative complement A=H/(2^e V),B=2^e,s=-1 fails size, hence congruence; when e is even it is the complementary canonical core. Candidate S has density one by N4.51 (lower density >=1/4 by N4.50). For fixed alpha>1/3 the same canonical-core rejection holds in density with fixed-block prefix through n^alpha. Not exclusion of all signed cores. Written proof awaiting review. ←N4.25,N4.38,N4.50,N4.51,N4.52
N4.54 h At fixed k, in density, any Brown-compatible signed core must have both log A/log H and log B/log H between 1/2-c_k-o(1) and 1/2+o(1); both fixed sides have more than n^alpha distinct primes for every fixed alpha<(1/2-c_k)/(1-c_k) outside a density-zero exceptional set. Uses actual complete block sizes and N4.51 prefix mass, not rank alone. No pointwise uniform exclusion. ←N4.51,N4.52,R4.6
N4.55 h For fixed k, the mean of |F_k|/pi(n) over indices n<=X tends to beta_(2^k) mu_k, where beta_d=sum_{j>=1}1/(dj(dj+1)) and mu_k=(1+2*4^(-k))/3. At k=1 this is (1-log 2)/2. Candidate proof uses factorial character sums on incomplete p-blocks with p of order X and valuation bands; also local means over intervals of length >=X^(7/8+epsilon) in [X,2X]. This is only a cardinality mean, not concentration or rank. Awaiting independent review. ←N4.33,N4.50
N4.56 C For all n=4..8000, two methods agree on 17241768 free-membership tests at depths 1..4 over 4310442 odd-prime cells. 2997 prior N4.40 rows agree on free count and minimal two-way prefix. All 7997 indices have V_1^2<H; 7712/7993 indices n>=8 have V_1^3<=H. All full fixed moduli exceed V at all four depths. Maximal two-way prefixes 113,11,7,2 and one-way prefixes 1223,53,17,17. Independent canonical-negative classifiers agree on 3999 even-e indices, only n=7 gives exact gap. At n=1440 the old two residues have forbidden prime factors 283 and 53, and both full-modulus residues exceed V. 7878 abstract signed cases check the full-modulus dichotomy by direct enumeration versus CRT. Known Brown controls retained. This is not a full scan of all signed cores beyond 3000. ⦿scope n=4..8000; k=1..4; all 3999 even-e canonical negative cases; 7878 abstract cases ←N4.45,N4.50,N4.53
N4.57 F For natural x,y,m,V with xy=mV, m>0 and y≥m, one has x≤V. ←N4.53
N4.58 h For k>=1, e>=k+2, d=2^k, E=2^e, M=2^(e-k), an odd r has a d-th root mod E iff r=1 mod 2^(k+2); the roots form exactly two classes ±z mod M with one normalized z=1 mod4. If r_u r_v=W^d mod E then both or neither soluble; a root of r_v is W/z mod M. Proof by v2(t^(2^k)-1)=v2(t-1)+k for t=1 mod4 and counting. Polynomial constructive Newton-Hensel and bit-lifting methods. Written proof awaiting independent review. ←N4.31
N4.59 h For any signed level-k core H=ABV, A odd, 2^e|B, V=W^(2^k) with unitary split u=x^d,v=y^d, assume e>=k+2 and M^2>W with M=2^(e-k). At most four complete assignments satisfy the signed dyadic gap congruence; testing the two normalized root classes per orientation for squared size and unitary divisibility reconstructs all of them. Exact gap still checked. Sharp at W=M^2-1,A=1,B=2^e,s=+1. W=35,e=4,k=1 exhibits a cofactor missed outside the old ordinary threshold; W=153 exhibits failure outside the new threshold. No odd-prime CRT or residual subset enumeration needed. Awaiting independent review. ←N4.32,N4.38,N4.58
N4.60 h For every n>=256, k=floor(log2(log2 n)), d=2^k, all level-k signed cores have V_k<2^(2d(e-k)) and e>=k+2. The ceiling depth suffices for n>=16. Proof uses Legendre e=n-s2(n)-2 and n!<=n^n/2^floor(n/2). Thus N4.59 terminates all residual assignments at that depth with <=4 tests per core, irrespective of rank, without odd-prime CRT. This is not a small-nullity theorem or overall runtime improvement. Written proof awaiting review. ←N4.32,N4.59
N4.61 h Uniformly in integers d=2^k>=2, X>=3, the mean over X<=n<2X of log V_k(n)/n is <=(log X)/d+O(1) with absolute constant. Count residue classes of t+vp(t!) mod d on aligned p-blocks, then use Legendre and Mertens. Consequently for fixed eps>0, k(n)=ceil((1/2+eps)log2(log2 n)) gives at most O_eps(X[(log X)^(-2eps)+(log X)^(-1/2-eps)]) failures of the N4.59 threshold through X. No fixed-depth mass law, B8.23, abc, GRH or character independence needed. Written proof awaiting review. ←N4.59,R4.7
N4.62 h For fixed k, product m of fixed blocks including 2^e, e>=k+2, d=2^k, m'=m/d, if (m')^(2d)>V, root-class enumeration plus two-way reconstruction returns all unitary splits congruent at m, at most 4 product_(odd p|m) gcd(d,p-1) root tests. Under the N4.51 candidate density law the least root prefix exponent in density is c_k/[2d(1-c_k)], factor d below the ordinary two-way exponent. Extra branching may offset modulus reduction. No runtime improvement or growing-depth density prefix claim. ←N4.38,N4.51,N4.52,N4.58,N4.59
N4.63 h Let P be N4.25 projected character-only matrix on odd-exponent odd columns, K=ker P, J(x)=(c_O^Tx,ell_O^Tx) the mod8 signature, T=J(K). For e>=3 the signed nullity is q=dim K-dim T. Positive count 2^q (noncanonical 2^q-1). Even e negative feasible iff (1,0)+J(1) in T; odd e require Pz=ell soluble, then (1,0)+J(1+z) in T. Feasible negative count 2^q; early e omit unavailable rows. If P full column rank and ell outside image at odd e, only canonical cores occur; negative exactly when e even and odd part H is 7 mod8 (for e>=3). No eventual rank or affine inconsistency proved. Written proof awaiting review. ←N4.25,N4.36
N4.64 C All 7997 n=4..8000: two full signed-core methods agree on 9022 cores, 22 noncanonical (20 above7), last474. 8964 first-depth eligible cores, 5385 despite old dyadic threshold failing; 1014 fail root size, 7950 yield only trivial assignment. For 43 first-depth ineligible indices n>=8, dual quartic lift of 51 parents gives 44 children and 43 trivial, zero nontrivial dyadic survivors. Thus all n=8..8000 rejected using character rows and dyadic roots alone. Ordinary prefix CRT and integer square root agree; exact known pairs retained. 2997 prior full-core and 7997 prior free-mass rows compared; 8340 eligible synthetic cases checked by enumeration. No asymptotic inference. ⦿scope n=4..8000; complete first-level core sets; k1..4 threshold tests; 43 quartic rescues; 10436 synthetic cases (8340 eligible) ←N4.32,N4.40,N4.56,N4.59,N4.60
N4.65 C All 7997 n=4..8000: third character-only kernel/affine ell solver reconstructs same signed nullities and canonical/noncanonical counts as N4.64. Maximum character-only nullity2; 24 deficient indices last474; 15 nonzero dyadic image. Odd-e ell consistent 13 indices last186, 7 pass dyadic signature last148. For all 475..8000 P full column rank and odd-e ell outside image, hence only canonical cores; negative in even-e odd-part-7 state 944 times. Finite, not eventual rank theorem. ⦿scope All n=4..8000 ←N4.63,N4.64
N4.66 F For natural x,y,W,M, if xy=W and W<M² then x<M or y<M. ←N4.59
N4.67 D Fix A>0. Across X≤n≤3X/2, at most O_A((log X)^ceil(2A)) fundamental discriminants of absolute value ≤X^A can admit n! as an integral ideal norm. Applies to each nontrivial signed squarefree neighbor field. ←N4.69
N4.68 D Assume Dirichlet GRH including RH. For sufficiently large n, each quadratic field with n! an integral ideal norm has log|Δ|>0.17√n. Applies to Q(√−A) and Q(√B) for a=A u², a+1=Bv², a(a+1)=n!/4, B>1 for the real field. ←B3.15,N4.69
N4.69 F For integers with Au²=a and Bv²=a+1, both 2u√(−A)(1+u√(−A)) and 2v√B(1+v√B) have norm 4a(a+1) in their integral quadratic rings.
```

### R | What is special about the shift 1 (136)

```text
R h Models of n! + 1 = m²: the four-factor identity, the least admissible root, and balanced factorizations of n!/4.
R1 h Four consecutive factors — 4! = 1·2·3·4, 5! = 2·3·4·5 and 7! = 7·8·9·10 are products of four consecutive integers.
R1.1 F t(t+1)(t+2)(t+3) + 1 = (t² + 3t + 1)² for natural t.
R1.2 F For m ≥ 2: m = t² + 3t + 1 with t > 0 iff 4m + 5 is a square. ←R1.1
R1.3 F An integer polynomial with values ±1 at a and b, b ≥ a + 3, takes the same value.
R1.4 F For F ≥ 3 and m = 1 + F²: F divides m² − 1 and 4m + 5 is not a square.
R1.5 F If e² = 1 then a² + 2am + 1 − (a+e)² = 2a(m − e).
R1.6 F The values a² + 2am + 1 have second difference 2.
R1.7 h For 4 ≤ n ≤ 9 every square root of 1 modulo n! is t² + 3t + 1 modulo n! for some t; at n = 9 there are 32 roots and 1024 = 32² parameters.
R1.8 h For all n ≥ 4 each root of m² = 1 mod n! is hit; for n ≥ 9 there are 4^(π(n)+1) parameters, and at such a fixed n the share of admissible m ≤ X that are exactly of the family is about 2^(π(n)+1)/√X. ←R1.1,R1.7
R1.9 D For every n≥9 and every integer m with n! | m²−1, 4m+5 is square in Z_p for every prime p≤n, equivalently modulo every positive power of each prime. The least eventual cutoff is9; n=8,m=40321 fails modulo27. ←R1.4,R1.16
R1.10 h For n ≥ 24, n! | m² − 1 and 2 ≤ a ≤ ⌊n/3⌋ − 1, a² + 2am + 1 is a square in Z_p for every p ≤ n. ←R1.5,R1.6
R1.11 h A product of k consecutive terms X(X+1)…(X+k−1) plus a real constant is the square of a polynomial only for k = 2 (constant 1/4) and k = 4 (constant 1). ←R1.3
R1.12 h A solution n! + 1 = m² with n ≥ 8 and m = t² + 3t + 1 would need t − 1 ≥ 10^3000. ←R1.1
R1.13 D A fixed F in Z[X] is eventually a square in every Z_p for p≤n on every m≥2 with n! | m²−1 iff F=0 or its orders at ±1 are even and both first nonzero Taylor coefficients are positive integer squares. The branch proves an equivalent constructive normal form. Unconditional. ←R1.14,R1.15
R1.14 D For F=(X−s)^(2r_s)G_s and G_s(s)=a_s²>0 at s=±1, set t_p=max_s v_p(a_s). If v_2(n!)≥2t_2+4 and v_p(n!)≥2t_p+1 for each odd p dividing a_1 a_(−1), every integer m with n! | m²−1 has F(m) square in Z_p for every p≤n. Legendre valuations give a finite sufficient tail cutoff. Unconditional.
R1.15 D A failed endpoint condition in R1.13 gives one fixed prime p such that at every n≥p there are arbitrarily large positive m with n! | m²−1 but F(m) nonsquare in Z_p. Explicit candidates m=s+n! p^(k−v_p(n!)) realize the required valuation or unit obstruction. Unconditional.
R1.16 D Nonconstant AX+B is eventually locally blind iff A=(u²−v²)/2,B=(u²+v²)/2 for distinct positive same-parity u,v. For primitive A,B the roots are odd coprime, and at n≥2 the property holds exactly when v_p(n!)>2v_p(uv) for every odd p|uv with p≤n. The least eventual cutoff is the maximum inverse-Legendre threshold. Fixed finite families, rational probes A/B via AB, and the all-n family 1+(X²−1)Q are also covered. Unconditional. ←R1.13,R1.14
R1.17 C Two implementations agree on all 16,807 polynomials of degree≤4 with coefficients in [−3,3]: 505 accepted nonzero, one zero, 16,301 rejected with actual factorial-admissible witnesses. They check 236,462 accepted local residues and 47 primitive affine probes with odd coprime 1≤v<u≤21, examining 5,836,520 affine residue classes each. Ranges, precisions and hashes are in the certificate. Finite evidence only. ⦿scope All 7^5 coefficient vectors in [−3,3]^5. At accepted cutoffs6,8,9, (p,k)=(2,8),(3,6),(5,4),(7,3),(11,2),(13,2), only p≤n. Affine roots odd coprime 1≤v<u≤21; every 2≤n≤its sufficient cutoff (max57), every prime p≤n; precisions stated in R1.17. ←R1.13,R1.14,R1.15,R1.16
R1.18 h For n≥4, nonconstant AX+B with nonzero square endpoint roots u,v, let e_p=v_p(n!), a_p=v_p(A), t_p=max(v_p(u),v_p(v)). Universal squareness at p≤n iff e_p+a_p≥2t_p+1 for odd p, or e_2+a_2≥2t_2+4 for p=2. Constant squares pass. Unreviewed written proof. ←R1.14,R1.16
R1.19 h For n≥12 let q_n be the least prime >n/3. All integer polynomials H with nonzero square endpoints u²,v² and max(u,v)<q_n pass the universal local square tests at every p≤n; sharp at q_n. Minimum coefficient l1 norm of a failing such polynomial is q_n². The family a²+2aX+1 passes for all 2≤a≤q_n−2 and fails at a=q_n−1. Unreviewed written proof. ←R1.18
R1.20 h For F=S²D with square-free nonconstant D over Q, integer U D+V D'=C≠0, e=v_p(n!), r=v_p(C), K=max(e,r+1)+r+4, universal local squareness of F at p≤n iff D(x) is square mod p^K for every x mod p^K with x²≡1 mod p^e. Zero and constant D handled separately. Unreviewed written proof. ←R1.13
R1.21 h A fixed square system of integer polynomials P(X,Y) with integral endpoint zeros at ±1 and nonzero Y-Jacobian determinants Δ_s has integral p-adic solutions for every factorial-congruence candidate at every p≤n for all sufficiently large n. With t_p=max_s v_p(Δ_s), sufficient e_p≥2t_p+1 at odd p|Δ_1Δ_-1 and e_2≥2t_2+2, n≥4. Endpoint local solvability necessary by compactness; not sufficient at singular fibers. Unreviewed written proof. ←R1.14
R1.22 C For every 4≤n≤24, 1≤v≤u≤25 of equal parity, and p≤n prime, direct square-residue enumeration agrees with the affine valuation inequality in all 20,618 prime decisions across 3,549 index/probe pairs; 5,269,324 projected residues checked, 1,662 passing and 1,887 failing pairs. For n=12..24 the least failing u in the grid equals q_n. Finite evidence only. ⦿scope 4≤n≤24, 1≤v≤u≤25 of equal parity; every prime p≤n; precision 2t+2 odd p, 2t+3 dyadic, t=max(vp(u),vp(v)); exact projected local roots. ←R1.18,R1.19
R1.23 h For n≥12, q least prime >n/3, 2≤a≤q−2, m≥2, n!|m²−1, H=a²+2am+1, G=gcd(m+a,a²−1): G=gcd(m+a,n!) is the full small-prime part of m+a; G²=gcd(H,n!)=gcd(H,m²−1) is the full small-prime part of H. R=H/G²>1 is n-rough; H locally square at p≤n. If H=z², x=(m+a−z)/2,y=(m+a+z)/2 have xy=(m²−1)/4 and gcd(x,y)=G. Unconditional, written proof pending review. ←R1.14,R1.19
R1.24 h With R1.23 notation, I=2..q−2, v=|I|, nu=v−#distinct squarefree parts of a in I. At most v−nu probes are integer squares. Each prime >n divides at most two probes; pairwise rough gcd is 1 or one prime dividing ab−1. Rank r of their rational squareclasses ≥ceil(nu/2); at least ceil(v/2) distinct rough primes occur. PNT and squarefree count give r≥((1−6/pi²)/6−o(1))n uniformly. Unconditional written proof. ←R1.23
R1.25 h For Q=(m²−1)/n!, graph Γ(n,Q) on I has edge a<b when p>n divides ab−1 and 4Qn!≡(a−b)² mod p. Actual rough sharing edges lie in Γ. With maximum matching size mu_G, distinct rough primes ≥max(ceil(v/2),v−mu_G), squareclass rank ≥max(ceil(nu/2),nu−mu_G). Exact nullity of nonzero parity rows counts unmarked components of actual double-support graph. Γ(n,1) is determined by n alone. Unconditional written proof, not an exclusion. ←R1.24
R1.26 h Fix n≥12 and one admissible residue r0 modulo n!. For m=r0+t n!, all probes a∈I have a private prime >n of valuation one, hence full squareclass rank, for a density-one set of t. Exceptional fraction among 0≤t<T is O_n(1/log log T) by a finite CRT sieve. No claim at the Brown height or for growing n. Unconditional written proof. ←R1.23,R1.24
R1.27 C For all n=12..30, all roots m in [2,n!−1] and all lifts r+n! of roots r∈[1,n!−1], all 2≤a≤q_n−2: two methods agree on 13,376 root classes, 26,733 candidates, 195,730 probes, 652,609 pair checks. 26,732 full ranks, one square probe n=13,m=10119155201,a=3 with Q=16444027613. Exact smooth gcds checked. Finite evidence only. ⦿scope All n=12..30, all roots m≥2 below n! and all lifts r+n!, r in [1,n!−1]; every 2≤a≤q_n−2. ←R1.23,R1.24,R1.25
R1.28 C For every n=12..600 and 2≤a<b≤q_n−2, two methods agree on Γ(n,1) labeled edges across 4,009,791 pairs. 1,441 edges summed over 589 indices, 104 empty graphs, maximum 11 at n=572; rank bound using edge count improves ceil(nu/2) at 570 indices. No maximum matching or new Brown-pair exclusion claimed. Finite evidence only. ⦿scope All n=12..600, all 2≤a<b≤q_n−2, Q=1. ←R1.25
R1.29 h For R1.23 shifted probes, nontrivial positive squarefree parts D_a exceed n² by reciprocity and pigeonhole; Lau–Wu cubefree nonresidue bound gives D_a>n^(4 sqrt(e)−δ) for every fixed δ>0 eventually. Nonzero-row relation supports lie in the 2-core, eventually 4-core, of Γ(n,Q). With k=2 or eventually4, t nonzero rows, v_k,e_k core sizes, rank≥t−min(floor(t/(k+1)),floor(v_k/(k+1)),floor(e_k/binom(k+1,2))). Uniform eventual rank≥(4(1−6/pi²)/15−o(1))n. Unreviewed written proof. ←R1.23,R1.24,R1.25
R1.30 h Each potential edge label p carries the two dyadic bits and odd-prime Legendre bits for primes≤n. Stack its signature in the two endpoint blocks to form C_Γ. The relation space on nonzero actual probe rows injects into ker C_Γ; rank≥t−nullity(C_Γ). Trivial kernel or empty local pruning residual certifies independence, even without acyclicity. Unreviewed written proof. ←R1.29
R1.31 h For large n, uniform Q over the product of primes n<p<L² gives independent Bernoulli contributions with probabilities M_p/p, M_p inverse pairs in I. Mean∼n/(18 log n), variance≤mean, cycle probability O((log log n/log n)²). Actual graph in a fixed admissible m progression has the same law; potential graph there doubles the probabilities. No implication for the distinguished cofactor Q=1. Unreviewed written proof. ←R1.25
R1.32 h For n≥12,Q≥1,a∈I, existence of a positive root m²=Qn!+1 with H_a square is equivalent to positive integer t satisfying 4t(t+1)(t+a)(t+a+1)=a²Qn!. Mod p for odd p∤a the joint system and quartic are equivalent. Witness primes with base root soluble but quartic insoluble have Dirichlet density 1/8 for nonsquare Qn!+1, 1/4 for square base and nonsquare positive probe, and are absent for square probe. Chebotarev, no uniform witness-size bound. Unreviewed written proof. ←R1.1,R1.23
R1.33 C For all 12≤n≤1800, two graph constructions agree on full labeled Γ(n,1) lists; two core algorithms and character-kernel/pruning tests certify empty 2- and 4-cores and trivial character kernels. 1789 graphs, 11276 edges, 106 empty, max22 at1723, max degree3. Prior graph lists through600 agree exactly. Finite evidence. ⦿scope All integers 12≤n≤1800, Q=1; every unordered pair of distinct offsets in I=2..q_n−2 and every possible prime label p>n. ←R1.28,R1.29,R1.30
R1.34 C Every one of 541918 pairs 12≤n≤1800, 2≤a≤q_n−2, Q=1 has a prime n<p≤n+1536 where F+1 is square but both probe branches are nonsquare; direct quartic image enumeration verifies each witness. Max witness offset887; 7974 small-field checks and four integer controls pass. Combined with R1.29 and R1.33 gives conditional full rank, not a new Brown-pair exclusion. Finite evidence. ⦿scope Every n=12..1800,a=2..q_n−2,Q=1; primes n<p≤n+1536 where n!+1 is square modulo p. Plus all odd primes≤43, a=1..p−1 and f=0..p−1, and four integer controls. ←R1.32,R1.33
R2 h The least multiplier and exact exponents — R(n) is the least m ≥ 2 with n! | m² − 1; R*(n) also asks (m²−1)/n! coprime to n!.
R2.1 F Q > 0 coprime to n! is 1 or at least the first prime above n.
R2.2 F If m² = n!·Q + 1 with Q > 0 coprime to n!, then n! + 1 = m² or m² ≥ p₊·n! + 1. ←R2.1
R2.3 F If m² − 1 = n!·Q, Q > 0 coprime to n!: Q ≤ n gives n! + 1 = m², and Q > 1 gives m² ≥ 1 + (n+1)!. ←R2.1
R2.4 F For n ≥ 4 some m ≥ 2 and Q > 1 coprime to n! satisfy m² = n!·Q + 1.
R2.5 F 71² = 7·6! + 1 with 7 coprime to 6!, and 7 is the first prime above 6. ←R2.1
R2.6 h R(n), R*(n) and their cofactors for 4 ≤ n ≤ 120 and n = 125, 130, …, 150; the least cofactor is 1 only at n = 4, 5, 7.
R2.7 h No solution with n ≥ 8 exists iff R*(n) ≥ √(p₊(n)·n! + 1) for every n ≥ 8. By the counting theorem, the n ≤ N violating this are o(N). ←R2.2
R2.8 h Among m ≤ X with n! | m² − 1 (n fixed), the exponents of p ≤ n in the cofactor tend to independent geometric variables; exact matching has probability ∏(1 − 1/p). ←R2.6
R2.9 h β = liminf log R(n)/log n! lies in [1/2, 1] and equals 1/A, A = limsup log D(m)!/log m. The abc conjecture would give β = 1. ←R2.4
R2.10 h For each K the number of n ≤ N with U(n) = (R(n)² − 1)/n! ≤ K is O_K(N^(33/34)).
R3 h Lifting roots from one factorial to the next — With M_n = n!/4 and m = 2x + 1, the equation is x(x+1) = M_n; J is the quotient x(x+1)/M for the least positive root x of M | x(x+1).
R3.1 F For M > 0: x(x+1) = M is solvable iff the least positive root has quotient 1.
R3.2 F x(x+1) = M is solvable iff the least root r has r(r+1) < 2M. ←R3.1
R3.3 F For n ≥ 2 and n! = 4M > 0: n! + 1 is a square iff the quotient at M is 1. ←R3.1
R3.4 F If Y < r(r+1) for the least root r at M, no multiple T ≤ Y of M, T > 0, is x(x+1). ←R3.1
R3.5 F For x(x+1) = M·j, M > 0: M·a | x(x+1) iff a | j.
R3.6 F The least root at M·a is at least the one at M. ←R3.1
R3.7 F The least root is unchanged at M·a iff a | J(M). ←R3.5,R3.6
R3.8 F If a | J(M) then a·J(M·a) = J(M). ←R3.7
R3.9 F For M, t > 0 and a ≤ M: M·a < y(y+1) with y = x + t·M.
R3.10 F For 0 < a ≤ M: x(x+1) = M·a is solvable iff some 0 < x < M has M | x(x+1) and quotient a.
R3.11 F If x(x+1) = Mj then (x+tM)(x+tM+1) = M(j + (2x+1)t + Mt²).
R3.12 F In a commutative ring with x(x+1) = 0: j + (2x+1)t = 0 iff t = −j(2x+1).
R3.13 F In an integral domain with 4M = −1: (x+tM)(x+tM+1) = 0 iff t = 4x or t = 4(x+1).
R3.14 F For a prime p ≥ 5, 4x ≠ 4(x+1) modulo p.
R3.15 F If (p−1)! = 4M then 4M = −1 modulo p.
R3.16 F A composite N ≥ 9 divides (N−1)!/4.
R3.17 C For M_n=n!/4 and 4<=N<=137, let h be the least integer >=4 with M_h^2>=M_N. Every candidate 0<x<M_h with M_h dividing x(x+1) and x(x+1)<=M_N either gives a Brown solution or first fails divisibility by M_s for some h<s<=min(N,h+4). The size bound is essential. The only endpoint survivors are (N,m)=(4,5),(5,11),(7,71). ⦿scope All targets 4<=N<=137, with full candidate paths through134 and minimum-root boundary checks135..137 ←R3.9,R3.10
R3.18 h The anchor is h = N/2 + (log 2)N/(2 log N) + O(N/log² N). The abc conjecture would give log r(M_h)/log M_h → 1, so each least root excludes indices up to about 2h. ←R3.4
R3.19 D A nonsolution is equivalent to the existence of an excluding prime prefix. A modulus M>1 with k prime blocks has a positive root at most min(M−1, floor(M/k)). ←R3.1,R3.4
R3.20 D A fixed c<exp(γ−1/2) gives no certificate at c√n eventually. Ordinary abc implies the first successful cutoff is n^{1/2+o(1)}. ←E1.26,R3.19
R3.21 h An adjacent-triple error o(log R/loglog R) gives Y(n)~exp(γ−1/2)√n. The further Robert–Stewart–Tenenbaum upper bound gives at most one extra prime beyond the size crossing and O(X/log X) delays in [X,2X]. ←R3.20
R3.22 C Among 994 nonsolutions from 4 through 1000, 912 use the first size-admissible prime and the other 82 use the next. ⦿scope 4≤n≤1000 ←R3.19
R3.23 C M(100001,599) has no positive pronic root through H(110000). One basis excludes every index from 100001 through 110000 without abc. ⦿scope base 100001 through endpoint 110000, all 109 prime-power allocations counted as 2^109 masks ←R3.19
R3.24 D For fixed 1<b<2 ordinary abc eventually permits one prefix through x^α, b/2<α<1, to cover [x,floor(bx)]. No divisibility prefix at x can reach 2x by this height comparison. ←R3.19,R3.20
R3.25 F For positive naturals M,A with A<=M and D dividing A, if a finite list contains every positive r<M with M dividing r(r+1) and r(r+1)<=M*A, and its size-bounded quotient-divisibility survivor filter at D is empty, then no natural x satisfies x(x+1)=M*A. Completeness is an explicit hypothesis; this statement does not verify generated Python lists. ←R3.10
R3.26 F For naturals M,N>0, N dividing M, x(x+1)=M*j, and t<N, M*N divides (x+t*M)(x+t*M+1) iff t is the canonical residue of -j(2*x+1) modulo N. ←R3.5,R3.11,R3.12
R3.27 F Assuming Brocard.AbcBound, for every positive natural k there exists one natural K such that for every natural M and positive natural r with M dividing r(r+1), M^(k+1)<=K^k*rad(M)^(k+1)*r^(k+1)*(r+1). The constant is uniform in M and r, unknown numerically, and the hypothesis is explicit. This formalizes an existing abc root-height argument, not a new effective bound. ←E1.1
R3.28 F For naturals x,j,t with x(x+1)=1260*j and t<8, 10080 divides (x+1260*t)(x+1260*t+1) iff t is the canonical residue of -j(2*x+5) modulo8. ←R3.5,R3.11
R3.29 D For every s>=5 and canonical x modulo M_(s-1)=(s-1)!/4 with M_(s-1) dividing x(x+1), let j=x(x+1)/M_(s-1). Every canonical lift y=x+t*M_(s-1) has digit t=4*x or4*(x+1) modulo s if s is prime; t=-j*(2*x+1) modulo s if s is composite other than8; and t=-j*(2*x+5) modulo8 at s=8. These are all lifts and are distinct. Consequently M_n has exactly2^pi(n) canonical consecutive-product roots for n>=4, paired by x->M_n-1-x. ←R3.13,R3.14,R3.15,R3.16,R3.26,R3.28
R3.30 F The explicit positive integer x in Brocard.RootTransport.four_step_counterexample_at_138 satisfies M79^2<M138<=M80^2, x<M80, 0<x(x+1)<M138, M84 divides x(x+1), and M85 does not divide x(x+1), where Mn=n!/4. Thus its minimal anchor is80 and its death delay is5. The explicit witness is not a Brocard solution. This statement does not assert first-target minimality.
R3.31 C With the size-bounded candidate definition of R3.17, the least target N>=4 admitting a nonsolution candidate of death delay greater than4 is N=138. The explicit witness has anchor80 and first fails at85. This minimum is a finite two-method computation; the witness itself is separately formalized in R3.30 after the pinned full build and registered axiom audit. ⦿scope 4<=N<=138; full paths4..134 and exact least-positive roots at83!/4 and84!/4 for boundary135..138 ←R3.17,R3.30
R3.32 D For every h>=4 and L>=1, set P=product(h+i,i=1..L), q=h+L, x=2*q*P-1, M=2*x, J=q*P, A=(q+1)*P. Then 0<x<M, 0<A<=M, and x(x+1)=M*J<M*A. The fixed candidate survives multipliers h+1 through h+L and first fails at h+L+1, with no exact hit at those targets. M is not asserted to equal h!/4; this refutes a bound from generic transport identities alone, not a uniform bound for factorial moduli. ←R3.5
R3.33 C For strict nonsolution candidates at the minimal factorial anchor, two exact least-positive-root searches agree for 4<=s<=170, yielding the complete maximum lifetime profile for targets 4<=N<=290. The first six-step failure of the five-step cap is N=213 (anchor122, death128); the only targets with delay6 are 213,256,259,267,274,276,285,286. None requires7 in this range. The explicit witness has a standalone unbuilt Lean draft; the finite result is computed. ⦿scope All exact least-positive roots for 4<=s<=170, maximum strict candidate death delays for all 4<=N<=290 ←R3.17,R3.34
R3.34 h Let M_s=s!/4, r_s the least positive root of M_s|x(x+1), h=h(N) the minimal anchor, and D(N) the maximum nonsolution death delay (0 if empty). Then D(N)=min{h<=s<=N:r_s(r_s+1)>=M_N}-h. Equality at this first empty strict index detects a solution. At fixed h the largest target suffices for a proposed cap. Written proof, awaiting independent review; standalone Lean auxiliary draft unbuilt. ←R3.25
R3.35 h Unconditionally, set a_s=log(M_s/r_s)/log s, A=limsup a_s and L=limsup D(N). A and L are finite simultaneously; when finite L-1<=A<=L+1/2. Equivalently a bounded lifetime is equivalent to r_s>=c*M_s/s^C eventually for some c>0,C>=0. Neither boundedness nor unboundedness is established. Written proof awaiting independent review. ←R3.34
R3.36 h Assuming Brocard.AbcBound, R3.27 implies log(M_s/r_s)=o(s log s), by first fixing k and then taking k arbitrarily large in its uniform constant inequality. Consequently D(N)=o(h(N))=o(N). No numerical cutoff or uniform constant cap follows. Unreviewed written argument; no new formalization. ←R3.27,R3.35
R3.37 h Under the additional unproved hypothesis log(M_s/r_s)~c*s/log s for fixed c>0, the last nonempty and first empty strict-survivor comparisons give D(N)~c*h(N)/(log h(N))^2, hence unbounded actual factorial lifetimes. Ordinary abc does not supply the additional hypothesis. Written implication awaiting independent review. ←R3.34,R3.35
R3.38 C With M_s=s!/4, a 2100-digit positive CRT root reconstructed from the archived 75-prime allocation satisfies M_842^2<M_1527<=M_843^2, x<M_843, M_1526<x(x+1)<M_1527, M_850|x(x+1), and M_851 does not divide x(x+1). The first death is 851 and anchor 843, so D(1527)>=8. Two exact reconstructions and direct divisibility agree. This is an existence certificate from a restricted search, not a minimum or complete lifetime profile. Standalone Lean draft unbuilt. ⦿scope One explicit target N=1527, modulus index850, anchor843, death851; existence only ←R3.25,R3.34
R3.39 h Unconditionally let n-H>max(n/2,24H!) and nonempty S consist of primes in [n-H,n]. Let x_S be the canonical CRT root with -1 on S and zero on other blocks of M=n!/4. For r=min(x_S,M-1-x_S) and d=n-min S, r>=M/(6n), and if d>=3,d!=4 then r>=M/(4d!). Proof uses Wilson normalized weights c_p/p=k_p/(n-p)!+4/(p(n-p)!), rational spacing and positive errors. Checked every eligible subset through n=2000 (1515 subsets). Universal proof unreviewed; not a bound for unrestricted roots. ←R3.15,R3.35
R3.40 D Unconditionally, anchored binary CRT coordinates and either strict inverse-column box bounds or exact signed-rounding support bounds exclude all positive prefix roots through the endpoint height. A supplied basis is checked by exact arithmetic without enumerating assignments. ←R3.19
R3.41 C Two independent exact verifiers certify M(50,17) through H(64) by binary boxes and through H(66) by signed support, despite actual nonbinary vectors below the old budget. A separate 128-split oracle proves endpoint 66 maximal; admissible assignments at 67 and Brown indices 4,5,7 survive. Twelve family intervals cover 50 through 167; the existing 100001 through 110000 certificate is a positive control. ⦿scope M(50,17) through endpoint64 and66, admissible endpoint67; Brown controls4,5,7; 8 damaged matrices; twelve intervals covering50..167; positive control100001..110000 / M(50,17), indices 50–64, scale 2^15 ←R3.40
R3.42 h For x_next=ceil(11*x/10), intervals [x,x_next-1], cutoff min(x,first prime p with p^5>=x^3), and maximal admissible power-of-two scale, a uniform dual-support certificate construction remains open. Ordinary abc and R3.24 imply eventual exact prefix-root exclusion, not success of this sufficient test or an effective onset. ←R3.24,R3.40
R3.43 F For binary integer coefficients, if the column pairing is a multiple of T>0 and its support including the bounded residual lies strictly between −T and T, the pairing is zero.
R3.44 h One integer multiplier with all nonanchor residues separated from the signed height interval and no wraparound certifies an interval. Partial elimination can be iterated. ←R3.40
R3.45 C Multiplier -633 certifies 50–65 for M(50,17); two arithmetic paths show no initial positive-peeling step at 66 for any anchor. A 1948-bit multiplier certifies 100001–110064 for M(100001,599). Both endpoint-successor controls reject. ⦿scope M(50,17): 50–65, exhaustive initial peeling at 66; M(100001,599): 100001–110064 ←R3.23,R3.44
R3.46 h Strict exact signed support forces integer linear forms on the binary assignment and modular multiple to vanish, independent of lattice scale. Rank deficiency one permits direct kernel-ray reconstruction. ←R3.40,R3.44
R3.47 C For M(24,23) through endpoint 36 with 2-block anchor, the complete 19 admissible nonzero signed forms up to sign have rank eight in dimension nine. Exact kernel-ray reconstruction excludes the interval; independent unitary-split oracle confirms the least root. ⦿scope M(24,23), H_36, all c=1..508 and floor/ceil choices ←R3.46
R3.48 h Assuming ordinary integer abc, for fixed 1<beta<2 and beta/2<alpha<1, cutoff y comparable to s^alpha, s<=t<=beta*s and maximal power-of-two scale, the minimum nonzero weighted CRT norm divided by W L^2 tends uniformly to infinity. Uses Granville's fixed squarefree polynomial radical bound; no effective onset or uniform reduction guarantee. ←R3.20,R3.24,R3.40
R3.49 C For M(32,19) through 41, maximal scale 2^20, weighted Gram lower bound 17396544/4667 exceeds budget 3424 although an actual nonbinary lattice row has old squared norm 22 <= 23. Two exact matrix methods and a direct bounded-integer-coordinate oracle agree. ⦿scope M(32,19), interval 32–41, scale 2^20 ←R3.23,R3.40
R3.50 F If uᵢ≥r for each selected index and wᵢ,uᵢ,r are natural numbers, then r²Σwᵢ≤Σwᵢuᵢ². ←R3.40
R3.51 h Full signed forms with sum h_i=cJ have the same strict support condition for every anchor: sum positive parts of M h_i-c e_i plus c(H+1)<M. At fixed positive c, rounding upwards the fixed number of largest remainders minimizes that condition; sorting replaces exponential rounding-choice enumeration. ←R3.46
R3.52 h Differences of valid unit-exchange forms force equality of two assignment bits. The optimal-rounding exchange graph has one nontrivial component at most, determines the affine hull of all valid forms at fixed c, and transports monotonically under contraction. Any fixed finite multiplier set has an order-independent least closed partition. Full collapse excludes the interval. ←R3.44,R3.51
R3.53 C M(50,17) through 66 collapses using 15,15; M(24,23) through 36 using 30,4,1,1. Independent anchored form enumeration agrees with sorted exchange construction, including all anchors and one-multiplier censuses. For first indices 8..80, prime cutoffs 5..min(s,31), exact last excludable endpoint and 1<=cap<=3000, two methods agree: 390 of 401 prefixes fully collapse; 11 stall with no initial exchange. ⦿scope M(50,17) H66; M(24,23) H36; every anchor and eligible c; 401 prefixes at exact last excludable endpoint with 8<=s<=80, prime 5<=y<=min(s,31), 1<=cap<=3000 ←R3.45,R3.47,R3.52
R3.54 h A rounded CRT row transports between positive scales T,U preserving standard coefficients (u,-kappa); bases map to bases. Reverse-dual nearest plane uses primal Gram–Schmidt recurrence and only the last row of T B inverse for multiplier extraction. Floating-point reduction is discovery, not proof. ←R3.23,R3.40,R3.52
R3.55 C For M(100001,599), one positive multiplier of 1287 bits contracts all 109 blocks. New verifier and two prior integer/rational multiplier verifiers agree on exclusion of 100001..110142, and reject 110143 for this multiplier. Extends the internally certified R3.45 interval by 78 indices, not the global published search. ⦿scope M(100001,599), interval 100001..110142, successor 110143 ←R3.44,R3.52,R3.54
R3.56 h Unconditionally, the normalized weighted squared shortest length is at most q_i^2(ell_i/W+1/(4 L^2)) for every nonanchor block. For fixed beta/2<alpha<1 this gives log upper bound O(s^(1-alpha) log s)=o(lattice dimension), too small for the sufficient generic fixed-delta LLL Gram-length guarantee, not a practical failure theorem. ←R3.48
R3.57 h Assuming ordinary abc, fixed beta/2<alpha<1 and cutoff y comparable to s^alpha, the nonzero exact anchored CRT lattice has uniform liminf centered squared distance at least 1+8(1-beta/(2 alpha)); binary points have distance at most 1-ell_0/W+delta. Uses only adjacent-integer abc and bad-bit mass. No effective onset or generic reduction guarantee. ←R3.20,R3.24,R3.48
R3.58 F Every integer u outside {0,1} satisfies (2u−1)²≥9. ←R3.57
R3.59 C For all eleven initial stalls of R3.53 at their exact last excludable endpoint, the complete signed-form system and binary reconstruction leave no height-admissible nonzero point. M(45,29) through 66 has 12 forms of rank 8 and no nonzero binary kernel point; the other ten have 1–31 binary survivors before height comparison. Two methods agree. Bounded diagnostic, not an efficient uniform discovery result. ⦿scope Exactly the eleven archived no-first-exchange cases of R3.53; cap<=3000, at most eleven blocks ←R3.46,R3.51,R3.53
R4 h Balanced splits of n!/4 — Give each prime-power block of n!/4 to u or v at random; S = log(v/u)/n.
R4.1 h At n = 150, 6812 of the 2^35 ordered coprime splits have max/min ≤ 1 + 1/22500, and 1452 of them put the blocks of 2 and 3 together; 21 such (n, M) rows up to n = 150.
R4.2 h In the band of R4.1 at n = 150 all 8 side patterns of 2, 3, 5 occur and 14 of the 16 through 7. ←R4.1
R4.3 h P(|S − x| ≤ h_n)/(2h_n) → f(x) uniformly, for h_n → 0 with h_n ≥ exp(−(log n)^b), b < 3/2 (under RH: h_n ≥ exp(−n^θ), θ < 1/2).
R4.4 h At such widths, asymptotically, every side pattern of the primes up to c·√n extends to a balanced split for c below e^(γ − 1/2) = 1.080…, and not for c above it. ←R4.3
R4.5 h The set of x approached by some split at gap-1 resolution for infinitely many n is a dense G_δ of Hausdorff dimension 0; 0 belongs iff there are infinitely many solutions. ←R4.3
R4.6 D For n>=4 and N=n!/4=a(a+1), sort the complete prime-power blocks of N by integer size. If the product of the k largest blocks is less than floor(sqrt(N)), both neighbors have more than k prime divisors. The same maximum-product test holds after forcing and forbidding specified blocks; incompatible even/odd minimum counts exclude the partition. ←A1.1,A3.1
R4.7 D Unconditionally, for every epsilon>0 there exists n0(epsilon) such that every solution n!/4=a(a+1) with n>=n0 and d in {a,a+1} satisfies omega(d)*log(n)/sqrt(n)>=2*exp(gamma-1/2)-epsilon. This is an implication at every sufficiently large hypothetical solution, not an assumption of infinitely many solutions. ←A1.1,A7.2
R4.8 D For a fixed finite set S of primes, put W(S)=sum_{p in S} log(p)/(p-1). For every epsilon>0, every sufficiently large solution n!/4=a(a+1) and either d coprime to product(S) satisfy omega(d)*log(n)/sqrt(n)>=2*exp(gamma-1/2+W(S))-epsilon. The threshold depends on S and epsilon. This yields the stated distinct constants for the even and odd factors and the two allocations of 3. ←A3.1,R4.7
R4.9 C Two independent exact methods agree on full-block support capacities at the thirteen indices 4,5,6,7,8,12,15,23,50,100,500,1000,10000. At n=100,1000,10000 the generic/even/odd minima are respectively (4,4,7),(10,10,17),(26,26,45). Among the sampled indices the count condition alone excludes 6 and 8. This is a sampled table, not an interval scan. ⦿scope Exactly n in {4,5,6,7,8,12,15,23,50,100,500,1000,10000}; exhaustive subset oracle additionally checks 4<=n<=30 ←R4.6
R4.10 F For a positive nonsquare d, L≥2 dividing d, and any integral norm-one unit w with positive x and nonnegative y, if x(w) differs from 1 modulo L, every unit v of the same kind has x(v) congruent to 1 or x(w) modulo L. Both residues occur.
R4.11 D For n≥4, write n!=DY² with D squarefree. On a nonempty selected set S of primes of N=n!/4, use moduli p for odd p and 4 for p=2. Put c=2^[2 selected] times the selected odd primes outside D. Every sign tuple is locally soluble with second coordinate Y/c. A positive norm-one unit in Z[c√D] with a nonidentity residue determines the two possible global sign tuples. A Brown split can realize a tuple only if its plus and minus block products U,V satisfy U(U+1)≤N and V(V−1)≤N. If neither candidate fits, the index is excluded. At full support the nonidentity tuple gives a solution exactly if V=U+1. ←A1.1,A3.1,A6.1,B1.2,R4.10
R4.12 F At any fixed solution n≥4 with a(a+1)=N=n!/4, for each fixed M≥1 there are infinitely many r>a with r≡a modulo M and N, and r(r+1)=Nt² with t>1 and gcd(t,N)=1. Every factorial block keeps its side and exact valuation in N. The converse fails at n=10: the dilated pair with r=4096575 and t=4301 recurs to arbitrary fixed precision, while 10!+1 is nonsquare. ←A1.1
R4.13 C For 4≤n≤50 and n!=DY², test 2 and the odd primes dividing D. At 1≤z≤1000, 2z≠Y, a positive unit x+z√(4D) with nonidentity first-coordinate residue exists at 17 indices. The two block-capacity tests exclude exactly n=8,12,22 in this experiment. ⦿scope 4≤n≤50 inclusive, 1≤z≤1000 and 2z≠Y, S={2} union the odd primes of D ←R4.11
R4.14 F For positive nonsquare d=4h with 4 not dividing h, the first coordinate of the fundamental positive norm-one unit is nonidentity modulo four or is minus one at some odd prime of h.
R4.15 D For every fixed 1/2<theta<1, all sufficiently large factorial nonsolutions admit a nonidentity, off-target unit whose two assignments fail on a set of block mass at most N^theta. One can take sqrt(N)<T<=2^(2n)sqrt(N); n>=2^19 suffices for theta=3/4. No certificate of this kind can have T<=sqrt(N). ←R4.11,R4.14
R4.16 D For q=4^k, k>=2, the shared Pell sign assignment selects q-1 or q with one side at least q^(1/4) sqrt(N); k>=10 gives a partial certificate of mass at most N^(3/4). Also n=p-2, p=3 or 5 mod 8, n>=2^19, is an infinite preassigned family. ←B3,H4.3,R4.15
R4.17 D A certifying prime set has a polynomially verifiable power-product witness of length O((log n!)^2). Its smallest explicit witness has maximum coordinate bit length comparable to 1+log(epsilon_S), bounded above by exp(O(n)). A polynomial bound for explicit coordinates on an infinite family remains open. ←R4.10,R4.15
R4.18 C For n=4..18 with T^4<=N^3, the numbers of certifying subsets are 0,0,0,0,2,3,2,0,0,0,3,0,4,19,4. At 16 the three blocks at 2,7,13 suffice; no admissible subset certifies 15. ⦿scope 4<=n<=18, every nonempty proper prime subset with T^4<=N^3, no coordinate cutoff ←R4.11,R4.15
R4.19 D For four factors the difference of the two points at infinity has order two over Qbar. The least degree of U in a nonconstant polynomial Pell solution is two. Among positive squarefree d a nonconstant rational solution exists exactly for d=1, with integral solution (X²+5X+5,1). ←R1.1
R4.20 D The marked image on b²=(t+225)(t+25)(t+9) is 2(0,225), of infinite order. Every nonzero twist of P6 has only the polynomial norm-one pairs (±1,0) over Qbar, hence also over Q for rational twists. ←R4.19,R4.25,R4.26
R4.21 D For any real quadratic maximal order and coprime conductors u,v, the narrow class group at uv surjects onto the fiber product over the maximal order. Its kernel is cyclic of order gcd(r_u,r_v), where r_c is the scalar order of the totally positive generator mod c. ←R4.27
R4.22 D For odd coprime conductors away from the field discriminant the cyclic gluing kernel lies in the squares of the narrow class group. Its intrinsic sign character exists iff its order is even. Every nontrivial kernel admits faithful detection by restriction of a higher-order ambient complex character. ←R4.21
R4.23 D Write n=x+6, x!=d s², d P6(x)=D a² nonsquare, D squarefree, C=δas with δ=[O_K:Z[√D]]. Brown(n) iff B_(r_C)=C in the maximal integral basis, with B_j the coefficient of ε^j for the maximal order’s totally positive generator ε>1. Disjoint odd unramified blocks force lcm ranks and exact depths. At n=10 the first return has excess 4301. ←E3.4,R4.12,R4.21,R4.24,R4.28
R4.24 F For natural x,h,d,s,m with x!=d s², m²=(x+h)!+1 iff m²=d P_h(x) s²+1.
R4.25 F Over a field, if w≠0 and v²=w(w−1)(w−9)(w−25), the coordinates t=−225/w and b=225v/w² satisfy b²=(t+225)(t+25)(t+9).
R4.26 F For homomorphisms of additive commutative groups with push(d)=t and pull(t)=2d, ord(t) divides ord(d), and ord(d) divides 2 ord(t), using order zero for infinite order.
R4.27 F For a pair of monoid elements the j-th power is the identity iff lcm(ord(u),ord(v)) divides j.
R4.28 F For a strictly increasing natural coefficient sequence B, r>0, and C dividing B_j iff r divides j for all j, some positive index attains C iff B_r=C.
```

### S | Related work in other repositories (8)

```text
S h What a search around google-deepmind/formal-papers turned up.
S1 h The problem as a halting question — A small Turing machine that halts exactly if there is a further solution.
S1.1 P The repository google-deepmind/cryptids states in Lean that a 27-state, 2-symbol machine halts iff n! + 1 is a square for some n > 7, and iff its BrocardConjecture is false. Not built or run here. ⦿src L145 Cryptids/Semantics/Brocard27.lean: halts_brocard27_iff_exists_square, halts_brocard27_iff_not_brocard ←P
S2 h PaperLib — A shared Lean library of formalized papers.
S2.1 P PaperLib has declarations tagged megatheorem that are stated without proof and backed by an axiom, which #print axioms reports for every dependent theorem. ⦿src L144 README
S3 h Factorials modulo a prime — The residues of 1!, 2!, …, (p−1)! modulo p.
S3.1 h The number of distinct residues k! mod p, 1 ≤ k < p, is at least of order p^(8/15). An unreviewed manuscript; its Lean part assumes an incidence theorem of Stevens and de Zeeuw.
S3.2 P For random sequences with no two equal neighbours, drawn from about n/λ values (0 < λ ≤ 1), the share of n marked values hit exactly k times is close to λ^k e^(−λ)/k! for almost all sequences. It is a statement about the model, not about factorials. ⦿src L147 Theorem 1
```

### T | Connections to smooth numbers, elliptic curves and generalized factorials (45)

```text
T h Research map connecting the integer problem to uniform height estimates, arithmetic geometry and solved comparison families.
T1 h Extremal heights of smooth neighbours — Compare the height of the two consecutive factors with the largest pair supported on primes at most B. ←C2,E2
T1.1 D If limsup log H(B)/(B log B) < 1/2, then only finitely many factorials are one below a square. Lehmer’s table also excludes 23 ≤ n ≤ 42 directly. ←A1.1
T1.2 C In the corrected 100-smooth catalogue, for 4≤n≤100 the 2- and 3-adic lower bounds and n-smoothness allow exactly n=4..8. The full-support, top-band, lower-height and exact dyadic test leaves only lower neighbours 2,5,35 at 4,5,7. ⦿scope 4≤n≤100, all 13374 catalogue pairs; independent enumeration through bound 41 ←A1.1
T1.3 C For 9≤n≤100 the clipped depth region is exactly the union below (1,1/2) and (4/5,1). ⦿scope 97-index published catalogue, feasible region on 9 through 100 ←T1.2
T1.4 C The largest common factorial depth fraction on 101..200 for the 348865 listed 200-smooth pairs is 17/96. Completeness of this larger file is conjectural. ⦿scope 348865 listed pairs, smoothness and depths at 101..200 ←T1.3
T1.5 C The two depths force a prime >10n below 128Q_n at 101..1000, and a prime >1200000 below 8Q_110001 throughout 110001..120000. ⦿scope 459900 candidates at 900 indices; 31 common candidates for 10000 indices ←T1.2
T1.6 D For n≥4 a two-depth n-smooth pair with a prime-power member occurs only at n=4..8; complete table in branch. ←T1.2
T1.7 D With same-side depths and squarefree opposite member, only (n,X,Y)=(5,6,5),(7,36,35). For n≥10000 the opposite repeat excess exceeds exp(0.24n). ←T1.2
T1.8 D Existence at one squarefree kernel is equivalent to smoothness of D times the coefficient of the least Pell power attaining both local depths. ←A6.38,T1.2
T1.9 D One prescribed 2-depth forces Pell index at most two eventually under ordinary abc; the 3-depth gives at most three. Under the announced rational abc (E1.43 at j=0, M=2^(2^90)) the 2-depth with index ≥6 forces n<9M and the 3-depth with index ≥8 forces n<4M. ←E1.22,E1.43,T1.8
T1.10 D All two-depth pairs with squarefree kernel ≤10^6 occur only at n=4..8. The local index cap alone excludes n≥32 in this finite kernel range. ←T1.2,T1.8
T1.11 D For n≥9 both depths force D>max{10^6,20n,(n log2/(4log n))²}. With only the 2-depth this holds from n=16. ←T1.9,T1.10
T1.12 h Under Dirichlet GRH the single 2-depth forces liminf sqrt(D)loglog(n)/n ≥ log(2)/(12e^γ), with explicit bound for n≥10^7. ←B3.15,E3.4,T1.9,T1.11
T1.13 D Unconditionally, for n>=100 a two-depth n-smooth pair with s supporting primes has n<3*30^(s+3)*s^(9/2)*(log n)^(s-1); so an unbounded family needs at least (1-o(1))log(n)/loglog(n) supporting primes. The split-allocation bound is T1.23. ←T1.2
T1.14 D Four-prime support gives n<10^8; in the split case the analytic cutoff is 4·10^6 and the discrete-log bound gives n≤197. ←T1.6,T1.10,T1.13
T1.15 D For either allocation, every n-smooth pair with both factorial depths and at most four distinct primes has n≤8, without an assumed height bound or abc. ←T1.6,T1.10,T1.14
T1.16 h With a two-prime member opposite a prescribed p∈{2,3,5} and b≤n!, n<25 million, with no abc hypothesis (two-logarithm bound of Bugeaud–Laurent). Without a height bound, under the announced rational abc (E1.43 at j=0): n<3.1·10^60, or n<2.4·10^58 for split 2,3, by the same bound; Yu’s bound as quoted in the branch file, not checked against a source, would give n<5·10^42 and n<2.8·10^40. ←E1.22,E1.43,T1.13
T1.17 D Same-side 2,3 depths in n-smooth neighbours force n<17 log₂ K₄ under the announced rational abc (E1.43 at j=4). ←E1.28,E1.40,E1.43
T1.18 h At smoothness cap cn, ordinary abc puts missing prime weight plus repetition beyond the two prescribed powers below (c−S+o(1))n. This gives many simple primes and the sidewise critical weights. ←E1.25,E1.26
T1.19 h Stewart’s uniform cyclotomic estimate bounds gcd of the two exponents on a same-side 2,3-only member. Digit-sum collisions give infinitely many exclusions for every fixed extra 2,3 multiplier.
T1.20 D All split-allocation pairs with at most five distinct primes and no height bound satisfy n≤8, unconditionally. ←T1.2,T1.6,T1.8,T1.13,T1.14
T1.21 D All five-prime pairs are excluded on 9..401. With a same-side member 2^i 3^j the exclusion reaches 10^8; any such surviving opposite member has a prime exceeding 10^8. ←T1.10,T1.13,T1.15,T1.20
T1.22 h One factorial-sized depth gives unconditional finiteness when the opposite neighbour has fixed prime support. More generally the support-size and prime-log product obey a quantitative tradeoff. ←T1.13
T1.23 h If the factorial powers of 2 and 3 divide opposite neighbours, an unbounded two-depth n-smooth family needs at least (2-o(1))log(n)/loglog(n) supporting primes; more precisely the neighbour opposite a prescribed power has at least (1-o(1))log(n)/loglog(n) prime divisors when s=n^o(1). ←T1.13
T2 h Mordell curves and rational sums of cubes — Write n! = d u³ with d cube-free and use the prescribed first coordinate on Y² = X³ + d².
T2.1 F For integers d ≠ 0 and u, d u³ + 1 is a square iff there is an integral point on Y² = X³ + d² with X = d u.
T2.2 D For n ≥ 3 a solution yields a non-torsion point on the Mordell curve for the cube-free part of n!. Positive rank alone does not determine an index. ←T2.1
T2.3 F For rational m,d,u with u ≠ 0 and m² − 1 = d u³, there are rational a,b with a³+b³ = 2d.
T3 h Generalized factorials and orders of finite linear groups — Bhargava’s factorial of a geometric progression agrees with the general linear group order at prime powers. Normalizing gives a polynomial specializing to the ordinary factorial at 1. ←F5
T3.1 F For all integers q ≥ 2, (q²−1)(q²−q)+1 is an integer square exactly when q=3. ←T3
T4 h Simultaneous 2- and 3-adic depth on a two-prime neighbour — Five-prime same-side case; full-kernel lattice, real height bounds, finite certificates, m-adic cutoff and a separate conditional comparison.
T4.1 D For A>=3,B>=1 the local square-log condition modulo M=2^(A-2)3^(B-1), together with the sign character mod12, detects Y=±1 mod 2^A3^B. The full exponent-kernel index is 2M/gcd(ad-bc,2a,2b,Mc,Md,2M).
T4.2 D Consecutive integers with at most five supporting primes including 2 and 3 have every exponent below 2^66, 2^67 or 2^68 when all supporting primes are at most 10000, 100000 or 1000000 respectively. No abc hypothesis.
T4.3 C For every 5<=p<q<=100000 prime, the square-condition kernel at binary depth 95 and ternary depth 48 contains no nonzero vector in [-2^67,2^67]^2. Parity omitted; 45979255 unordered prime pairs. ⦿scope Every 5<=p<q<=100000 prime; 9590 primes and 45979255 pairs; signed exponent square [-2^67,2^67]^2; depths A=95,B=48 ←T4.1
T4.4 D Consecutive n-smooth positive integers carrying v2(n!)-2 and v3(n!) in their product and supported on at most five primes do not exist for 9<=n<=100000. At any n>=9 such a pair must have an actual prime above 100000. Uses T1.6, T1.15, T1.20, T1.21 and T4.1-T4.3. ←T1.6,T1.15,T1.20,T1.21,T4.1,T4.2,T4.3
T4.5 D If X=2^i*3^j*t^k and Y=p^r*q^s=X±1 with five distinct primes <=n, positive exponents and i>=v2(n!)-2,j>=v3(n!), then n<1000000. Uses the simultaneous m-adic estimate with m=24 after primitive-exponent normalization. ←T1.13
T4.6 D Assuming E1.43 at j=0 (announced, no published proof), an n-smooth two-prime member opposite a prescribed factorial depth at p=2,3 or 5 forces n<1.2e36. With split prescribed 2,3 depths on the two neighbours the bound is n<1.3e34. The other support is unrestricted. ←E1.43
T4.7 C For distinct primes p,q in [5,10^6] no nonzero integer vector (r,s) in the closed square of radius 2^78 satisfies p^r q^s congruent to either sign modulo 2^296. Negative powers denote inverses. ⦿scope Distinct primes 5..1000000, all 3080771760 unordered pairs, closed signed exponent square of radius 2^78. Input congruence to either sign modulo 2^296. ←T4.1
T4.8 D For n>=9 no n-smooth consecutive pair has one member 2^i 3^j t^k at the two prescribed factorial depths and the other p^r q^s with five distinct primes and positive exponents. Two proof routes are supplied. ←T1.13,T1.21,T4.2,T4.4,T4.5,T4.7
T4.9 D If n>=10^8, i,j>=0, h=log(2^i 3^j)>=1.24n and 5<=p<=n is prime, then v_p(2^i 3^j ±1) log p < (h-1)/3. No upper bound on h or smoothness assumption is needed.
T4.10 D For n>=4, consecutive positive n-smooth integers whose product is divisible by 2^(v2(n!)-2) 3^v3(n!) and has at most five distinct prime factors exist exactly for n=4,5,6,7,8. This classifies indices only. ←T1.6,T1.15,T1.20,T1.21,T4.8,T4.9
T4.11 D For n>=10^8 and X=2^i 3^j of log height h>=1.24n, each p in [5,n] contributes <4(h-1)/log n to log(X±1). If Y=X±1 is n-smooth and coprime to 6, omega(Y)>log n/4. Along unbounded factorial-depth sequences liminf omega(Y)/log n >= 1/log 3 + 1/(2 log 2). See the proof for the height-dependent subpower and polynomial refinements. ←T4.9
T4.12 D For n>=304, if consecutive positive n-smooth X,Y have 2^(v2(n!)-2) 3^v3(n!) dividing X and Y has exactly two distinct prime divisors, then omega(XY)>=7. ←T1.13,T4.7,T4.8
T4.13 D For positive i,j, X=2^i 3^j and n-smooth Y=X±1, along every sequence with n tending to infinity, limsup log(X)(log n)^2/n^2 <= 40 log 2. No factorial depths required. ←T4.8,T4.9,T4.11
```

### U | Reflected prime divisors of factorial successors (46)

```text
U h Study the primes p>n that divide n!+1 and the first precision at which a square test rejects.
U1 h Factorial and harmonic residues at reflected indices — Organize the complementary factorial tail by valuation, leading squareclass and reflection about (p−1)/2.
U1.1 h If p is prime and n+k+1=p, T=(p−1)…(p−k) is prime to p and (n!+1)T=T−1+pW_p where W_p=((p−1)!+1)/p.
U1.2 h In any commutative ring, D=FT and T a unit imply F is a square iff TD is a square.
U1.3 D Let n≥4, p>n prime, D=T(n!+1), v=v_p(D). Rejection first occurs at v+1 for odd v or nonsquare leading unit of TD; otherwise never. The integer n!+1 is square iff every external prime accepts at every depth. ←U1.1,U1.2
U1.4 D For k=p−1−n, A=(−1)^k k!, singularity is p | A−1. Then (n!+1)/p ≡ W_p+(A−1)/p−H_k mod p. For odd k this pairs the singular indices n,k, but need not pair double divisibility. ←U1.1
U1.5 D For p>n≥4, k=p−1−n>0, a new obstruction beyond p requires k!≥n+k for odd k and k!≥n+k+2 for even k. The common threshold is asymptotic to log n/log log n. ←U1.3,U1.4
U1.6 D On X≤n≤2X, X≥4 integral, 1≤k=p−1−n≤H, singular incidences are at most (H log 2+H(H+1)log H/2)/log(X+1). For H=o(√X), higher precision can improve the test at only o(X) indices, including k=0. ←U1.3,U1.4
U1.7 D For fixed H≥1, X large, 0≤k≤H, improvements of the first prime at depth two count exactly the non-Wilson primes X<p≤2X+1. Whole-window gains differ by o(X/log X). At all depths replace Wilson primes by the locally square predecessors. ←U1.3,U1.5
U1.8 C For 4≤n≤100000 and n<p≤n+256, depth two improves the first prime at 9593 indices (9587 at p=n+1); further depths improve it only at 23 and 562. At every precision the maximum finite offset stays 215 uniquely at 99888. ⦿scope 4≤n≤100000, n<p≤n+256 prime ←U1.3,U1.4,U1.9
U1.9 h A natural number divisible by a prime p but not by p² cannot be a square.
U1.10 h For natural a,r and p=2(a+r)+1, 4^r times (a+1)⋯(a+2r) equals the product of p²−(2j−1)² for 1≤j≤r.
U1.11 D For an odd prime p and distinct odd indices a<b with a+b=p−1 and p|a!+1, both successors vanish modulo p² iff H_a=W_p modulo p and p² divides ((2r−1)!!)²−(−1)^((p+1)/2)4^r, r=(b−a)/2. Signed transfer and spacing bounds are given in the note. ←U1.4,U1.10,U1.16
U1.12 D If 0≤x<x+d<p, p odd prime, x!≡(x+d)! and H_x≡H_(x+d) modulo p, then p divides the nonzero resultant R_d of ∏(X+j)−1 (j=1…d) and its derivative. For even d and 2x+d+1≠p, p² divides R_d. Its absolute value is at most d^d(d^d+1)^(d−1).
U1.13 D At p=2n+1≥5 prime, p≡3 mod 8, a square n!+1 requires n!≡−1 and W_p+2q_p(2)≡0 modulo p. At sign −1 for p≡3 mod 4, the leading unit when v_p(B_p)=1 is B_p/(2p) mod p, with B_p=W_p+2q_p(2)+p q_p(2)². ←B7.1,U1.3
U1.14 C For odd p≤100000 prime and 0≤n<p, 454396535 pairs give seven p² divisibilities of n!+1. The only odd singular rows satisfying H_n=W_p mod p are (n,p)=(5,11),(23,47), both self-reflected. ⦿scope All odd primes p≤100000; 0≤n<p ←U1.4
U1.15 C Among 39320 primes 11≤p≤10^6, p≡3 mod 4, W_p+2q_p(2) vanishes modulo p only at 11,31,47. In the class 3 mod 8, only n=(p−1)/2=5 passes the test modulo p². ⦿scope 11≤p≤1000000 prime, p≡3 mod 4 ←U1.13
U1.16 h In a commutative ring where 2 is a unit, if G−1=Q(F−1), then F=G=0 iff F+G=0 and Q=1.
U1.17 C For odd positive a<b, a+b=p−1 with p prime and 1≤(b−a)/2≤26, p² cannot divide both a!+1 and b!+1. Thus p dividing one of these successors excludes simultaneous squares. Finite radii certificate plus U1.11. ⦿scope All radii 1..26; p unrestricted via the central product restriction ←U1.11
U1.18 D For fixed odd r≥3, p>2r+1 prime congruent to 1 mod 4, simultaneous squares at (p−1)/2±r require the Legendre symbol of (2r−1)!! to be +1. The −1 classes have relative density 1/2. For fixed even r≥2 a sufficient pattern excludes a set of relative density 1/4 among primes 3 mod 4. ←U1.11
U2 h Central polynomial jets, harmonic moments and unary prime witnesses — Extend reflected factorial arithmetic to both signs, higher moments, all-prime radius certificates, and individual exclusion by near-midpoint primes.
U2.1 h For p=2h+1 prime, B=h!, a=h−r, b=h+r and P_r(X)=∏(X+2j−1), P_r(−p)a!=(−2)^r B and 2^r b!=B P_r(p). These give exact unit-square transports and reciprocal odd moment expansions. ←U1.10
U2.2 h With e=(−1)^(h+1), L=P_r(0), z=L/2^r, M=(1−eB²)/p, c=(ez²−1)/p when p|L²−e4^r, the digits of a!²−1,b!²−1 are 2S−M∓c mod p. If (2/p)=−1, a nonzero digit excludes an individual successor irrespective of factorial sign. ←U1.11,U2.1
U2.3 h For r≥1, p>2r+1 and singular endpoint, p divides L²−e4^r. Radius asymptotically at least (1−o(1))log p/log log p for p=3 mod 4 and (1/2−o(1)) times that scale for p=1 mod 4. In a dyadic prime window r≤H, unsigned singular incidences O(H² log(2H)/log X). ←U2.2
U2.4 h Equal signed factorial residues and t reciprocal-power sums at x,x+d<p force p^t|Res(Q_d−1,Q_d'), Q_d(X)=∏(X+j); if d even and not reflected, p^(2t) divides. For fixed t gap lower bounds follow from U1.12. ←U1.12
U2.5 h For each d≠4 the resultant Res(Q_d+1,Q_d') is nonzero. Q_4+1=(X²+5X+5)² gives exactly two opposite-sign gap-four unsigned factorial-harmonic collisions for each p>5 with (5/p)=1; their second harmonic moment difference is 10 mod p, so adding it removes the persistent exception. ←U2.4
U2.6 h Assuming ordinary abc, D=|L_r²±4^r| has log(D/rad D)=o(r log r); along distinct odd reflected simultaneous double lifts with p→∞, r/(log p/log log p)→∞. No numerical onset. ←U1.11
U2.7 h Given one odd reflected endpoint vanishes modulo p^j, the other does iff central transfer holds. At j=3,4 the criterion is C_r≡p²L_r²∑(2i−1)^−2 modulo p^j. ←U1.11,U2.1
U2.8 C C_r=L_r²−4^r is squarefree for r in {28,30,32,34,38}. Complete factors and 204 recursive order witnesses certify no simultaneous p² divisibility for odd reflected endpoints at these radii for any prime. Not a contiguous extension. ⦿scope r=28,30,32,34,38; all primes via squarefree constants ←U1.11
U2.9 C For 1≤r≤256, 2r+1<p≤10^6 and p in the correct class mod 4, only (3,17),(4,11),(52,107) have p²|C_r. Both successors are 2 mod p in each case and transfer at p³ fails. ⦿scope 1≤r≤256, 2r+1<p≤1000000, correct p mod 4 ←U2.7
U2.10 C Across all 1709600811 pairs (n,p) for odd primes p≤200000, 0≤n<p, seven p² hits and only two odd negative resonant rows, both midpoints. Two nontrivial off-midpoint unsigned resonances at p=61,467 have even endpoints and opposite signs. ⦿scope All odd primes p≤200000, 0≤n<p / All odd primes p≤200000, 0≤n<p; closeout ←U1.14,U2.2
U2.11 h For fixed r≥2, p=3 mod 4 and p>2r+1, the condition χ(L(L−2^r))=χ(L(L+2^r))=−1 excludes (h−r)!+1 independently of the sign of h!. Relative density exactly 1/4 in this prime class; upper densities classified separately. ←U2.1
U2.12 h The individual lower tests for 2≤r≤H certify (1/4+o(1))HX/log X indices in [X,2X] for H=floor(log log X/log log log X). Under standard Dirichlet GRH, H=floor(log X/256) gives liminf certified fraction ≥1/2048 using p=2(n+r)+1. No independence of prime pairs assumed. ←U2.11
U2.13 C For 4≤n≤100000, 1≤r≤64, p=3 mod 4 and p>2r+1, dual-method scan yields 285334 certificates at 95221 distinct indices; lower 78742, upper 77311. Not a new global cutoff. ⦿scope 4≤n≤100000, 1≤r≤64, p=3 mod 4, p>2r+1 / 4≤n≤100000, 1≤r≤64, p=3 mod 4, p>2r+1; closeout ←U2.11
U2.14 h The odd progression n=1 mod 3 is an independent set of relative density 1/3 even in the maximal reflected-prime graph. Every finite anchor set has a positive-density CRT progression with no prime-sum edges to anchors; unary exclusions are essential. ←U1.18
U3 h Correlated unary witnesses and Gaussian squareclasses — Extend U2 to both prime residue classes, exact local correlations, wider window density bounds, finite classification and lifted harmonic states.
U3.1 h For p>2r+1, z=L_r/2^r, i=1 when p=3 mod 4 or i²=−1 when p=1 mod 4, the lower and upper sign-independent tests are χ(z(z±i))=−1 both and χ(1±iz)=−1 both. For r≥4 in p=1 mod 4 the three independent Gaussian squareclasses give relative endpoint density 1/4, intersection 1/8, union 3/8. Small radii classified separately. ←U2.1,U2.11
U3.2 h For same-parity r,s≥2 the joint conditional acceptance of the four characters among locally prime-admissible classes is a rational 16-term Fourier expansion with local factors 1,0,−χ(±2(s−r))/(q−2),−1/(q−2). This is not a prime-pair theorem. ←U2.11
U3.3 h For distinct same-parity r,s in [H,2H), H≥3, |α_rs−1/16|≤15/[16(H−1)]. For fixed k admissible radii joint local probability is 4^−k+O_k(H^−1/2). Assuming ordinary abc through U2.6 the respective errors decay exponentially in H; no prime-tuple independence asserted. ←U2.6,U3.2
U3.4 C All same-parity pairs 2≤r<s≤16: α=0 at (2,4),(2,10),(2,16), maximum 39767543/265116321 at (2,6); exact rational CRT calculations, factorization comparison and small-modulus enumeration. Not actual prime counts. ⦿scope 2≤r<s≤16, r=s mod 2; 49 pairs / 49 same-parity pairs 2≤r<s≤16; closeout ←U3.2,U3.3
U3.5 h Assume ordinary Dirichlet GRH. For H=floor(X^(1/3)), lower p=3 mod 4 sign-independent witnesses at 2≤r≤H certify liminf at least 1/4 of X≤n<2X via uniform single-prime character estimates and L1 short-interval prime counts. All-prime variant additionally assumes Dedekind GRH for U3.1 fields. Wider window than U2.12. ←U2.12,U3.1
U3.6 ? For fixed k, each of 4^k character products, distinct admissible same-parity radii H≤r<2H, H=floor(log² X) or floor(λ log X), summed absolute deviations of weighted prime-tuple counts from X S(2r) β_r,ε/log^k X are o(X H^k/log^k X). Exact definitions and exceptional-prime exclusions in U3 note. Additional unproved hypothesis, not implied by GRH or ordinary fixed-shift HL. ←U3.2
U3.7 h Under U3.6 and U3.3, factorial moments of the lower p=3 mod 4 witness count in [H,2H) are asymptotic to (H/(4 log X))^k. For H=floor(log² X), k≤2 suffice for density-one exclusion; for H=floor(λ log X), all fixed k imply Poisson(λ/4). Not unconditional. ←U3.3,U3.6
U3.8 h For every fixed C>0 infinitely many n have no prime with |p−(2n+1)|≤2C log n, by unbounded normalized prime gaps. Hence no such fixed window of reflected prime tests can reject every large index. Does not imply solutions at those indices.
U3.9 C For 4≤n≤1000000, both prime classes and 1≤r≤256 with p>2r+1, 76226749 endpoint decisions, 19080374 certificates, 999994 individual exclusions independently verified; exactly 4,5,7 remain. Exhaustive scan maximum first radius 180 uniquely at n=158315, p=316991. Generated per-index CSV SHA256 recorded. ⦿scope 4≤n≤1000000, both prime classes, radii≤256; closeout / 4≤n≤1000000; both prime classes; 1≤r≤256; p>2r+1 ←U3.1
U3.10 h For p odd prime, factorial and t harmonic moment equalities modulo p^j at x,x+d<p (1≤t<p), force p^(jt)|Res(Q_d−1,Q_d'); doubled exponent for even non-reflected gap. Mixed precision f(x)=0 mod p² and f'(x)=0 mod p already implies p²|Disc(f). No single-solution implication. ←U2.4,U2.5
```

### V | Diophantine equations and combinatorial factorials (55)

```text
V h Which multiplicative obstructions persist when the factorial or the two powers vary?
V1 h Carries and Pell units — Detect when a Brown unit generates the positive norm-one units in a smaller quadratic order.
V1.1 F With h=⌊n/2⌋ and B=binom(2h,h) times n for odd n, or binom(2h,h) for even n, a Brown solution is equivalent to B(h!)²+1=m².
V1.2 F For prime p dividing A but not k, if every common divisor of A,U divides k then p^e | AU² implies p^e | A.
V1.3 F If A>0, F=4(A+1)A and W | 4A, then W²<4F.
V1.4 D Under weight v_p(n!) log p / log(n!), the number v_p(n!/(⌊n/2⌋!)²) has limiting law Σ_{j≥1} Binomial(j,1/2)/(j(j+1)). Its positive part has probability log 2. ←A11.3,V1.9
V1.5 D For n≥100, n!=Ct² with C,t positive, let W_C be the complete prime powers of n! over the primes of C, multiplied together. If W_C²>4n!, any Brown unit must be fundamental in ℤ[√C]. ←A6.6,V1.2,V1.3
V1.6 C For C=n!/(⌊n/2⌋!)², W_C²>4n! holds exactly at n≥3 in 1..10000000. ⦿scope n=1..10000000 ←V1.9
V1.7 D For 4≤n≤10^7 and separately for all sufficiently large n, n!+1 is square iff the least positive norm-one unit greater than 1 in ℤ[√(n!/(⌊n/2⌋!)²)] has second coordinate ⌊n/2⌋!. ←P3,V1.1,V1.4,V1.5,V1.6
V1.8 D For any fixed η∈(0,1/2), at every sufficiently large Brown index n, write n!/(⌊n/2⌋!)²=Df² with D squarefree. The Brown unit is fundamental in ℤ[d√D] except for at most a fraction 2^(−n^(1/2−η)) of d|f. ←V1.4,V1.5
V1.9 F For prime p, the excess of v_p(n!) over twice v_p(⌊n/2⌋!) counts odd Legendre quotients.
V1.11 h At every sufficiently large Brown index, for each fixed δ>0 there exists a prime p|f, p≤n^δ, such that the Brown unit is fundamental in Z[p√D]. ←V1.4,V1.5,V1.8
V1.12 h Three band mass errors and eleven signed digit-sum errors bounded by 1/408 imply log W_B/log(n!)≥49/96, sufficient for n≥100. No explicit analytic onset. ←V1.4,V1.5
V1.13 h For every n≥2^16, adding all even-valuation primes p≤floor(4√n) to the squarefree Pell support gives W_C²>4n!, so any Brown unit is fundamental in Z[d√D], with d≤4^(4√n). With V1.4, eventually log d=O(n^δ) for every fixed δ>0. ←V1.4,V1.5
V1.14 h The increasing prime prefix attaining W_C²>4n! minimizes fractional cost by monotone factorial valuations; its multiplier is at most p_last times the minimum admissible support multiplier. ←V1.5
V1.15 C For 100≤n≤5000, two methods agree on every selected prefix; counts with 0,1,2,3,4 added primes are 2883,1601,398,17,2; maximum multiplier 210, maximum selected prime 7, first attained at 4128. ⦿scope 100..5000 ←V1.14
V2 h Powerful signed factorial sums — Use primes occurring once in the smallest factorial to bound subsequent indices.
V2.1 D In a powerful signed sum of distinct factorials, smallest index j≥2, each partial sum divided by j! is divisible by every prime p in (j/2,j] with 2p at most the next index, taken as infinity at the end.
V2.2 D Any powerful signed sum of r distinct factorials with smallest index j→∞ requires r≥(0.475−o(1)) log j / log log j. ←V2.1
V2.3 D No powerful signed sum of two or three distinct factorials has smallest index ≥800000. ←V2.1
V2.4 C On 2≤j<800000 the upper-half prime test leaves seven pairs and fourteen additional signed triples outside those pairs. None of the fourteen is a square. ⦿scope 2≤j<800000, j<k<2p₀, k<n<2q at first failed band prime q ←V2.1
V2.5 D For k>j≥2 the only powerful values of k!±j! are 3!−2!, 3!+2!, 5!+4! and 13!−10!. The first three alone are perfect powers. ←V2.1,V2.3,V2.4
V2.6 D For n>k>j≥2 all squares n!±(k!±j!) reduce to n!+3!−2!, n!+5!+4!, 4!−3!−2! or 6!−5!−4!. The first two families require independent square tests. ←V2.1,V2.3,V2.4,V2.5,V2.10
V2.10 F For naturals a≤b and p | a, p² ∤ a, p² | b, both b+a and b−a are divisible by p but not by p².
V2.11 h Assume ordinary abc. For every η>0, eventually no n!+a²=m² with 1≤a≤(n!)^(1/2−η). For n-smooth a the gcd g satisfies g>√(n!)/(2Kε P_n^(1+ε)).
V2.12 h Assume ordinary abc. For A_min(n)=min positive a with n!+a² a square, log A_min(n)/log(n!)→1/2. ←V2.11
V2.13 h For N=n−4≥2^16, A_min(n)/√(n!)≤2 N^(−(log₂ N)/2+log₂ log₂ N). The last four factorial terms divided by 4 are consecutive factors; apply L43 Theorem 2 at the adjusted divisor target. ←H2.1,V2.12
V2.14 h For K*(n) the least difference of a coprime factor pair of n!/4, K*(n)/√(n!)=O(n^(−19/40)) unconditionally. Under ordinary abc, log K*(n)/log(n!)→1/2. No effective onset. ←H2.1,V2.11
V2.15 C For 4≤n≤100000, n!+1 is square only at n=4,5,7; n!+4 is never square; n!+144 is square only at n=7, root 72. Two Wilson-offset methods agree on all least witnesses within offset 512. ⦿scope n=4..100000; a=1,2,12; 1≤p−n≤512 ←B3,V2.6
V3 h Powers near multinomial coefficients — Compare growing alphabets, repeated letters and the factorial row.
V3.1 D For fixed c>0 and any multinomial B of weight N with log B≥cN, the fraction of log B contributed by each reduced class mod d equals 1/φ(d)+o(1) uniformly over compositions and d≥2.
V3.2 D Fix c>0. Uniformly for multinomials B of weight N with log B≥cN, eventually B−1 cannot be a perfect power and B+1=m^k with k≥2 requires k=2 or 4. ←V3.1
V3.3 D For fixed q≥2, B=(qr)!/(r!)^q has log rad(B)/log B → (1−Σ_{j≥1}1/(qj(qj+1)))/log q. The ratio limit is below 1−1/k exactly for q≥7, or q≥4 and k≥3, or q≥3 and k≥5, for k≥2.
V3.4 D Assume ordinary abc. Some δ>0 gives |B−m^k|≥B^δ for all sufficiently large weights, every m≥1 and every balanced multinomial and exponent in the strict ranges of V3.3. Also all compositions with largest part ≤N/8 and all k≥2. ←V3.3,V3.10
V3.5 D F=n!(n!+2) satisfies rad(F)=o(F) and F+1=(n!+1)². Under ordinary abc, a limsup of log rad(F)/log F below 1/2 suffices for eventual exclusion for F→∞ and this boundary is sharp. ←V3.10
V3.6 C For q≥2,r≥1,qr≤2048 the only positive square shifts +1 occur at (q,r)=(3,3),(4,1),(5,1),(7,1). The only −1 hit is (2,1). ⦿scope 13889 ordered pairs with qr≤2048, both signs
V3.10 F Under ordinary integer abc, for ε>0 there exists K≥1 such that for all B,m≥1, k≥2, B≠m^k, with g=gcd(B,m^k), H=max(B,m^k), a=1/(1+ε), the distance is ≥g^(1−a)H^(a−1/k)/(K^a rad B).
V3.11 h For fixed part count and limiting proportions u, log rad(C)/N→λ(u), the length of the positive first-floor valuation set; log C/N→H(u).
V3.12 h For maximal part ≤1427N/10000, eventually (log C)/2−log rad(C)≥N/60000 uniformly. Ordinary abc implies a uniform positive power-gap exponent for all k≥2. ←V3.10
V3.13 h For parts (100r,100r,100r,100r,100r,100r,93r,7r), the limiting radical exponent exceeds 1/2. Rational certificates give λ−H/2>7/10000. No square-shift example is claimed. ←V3.11
V3.14 h Uniform radical half-log margin ≥N/(2·10^6) eventually at cap 0.1427045; ordinary abc gives uniform power gaps. At proportions (2855×6,2668,202)/20000 the radical functional exceeds half the entropy by >10^−5. Thus 0.1427045≤c*≤0.14275. ←V3.10,V3.11,V3.12,V3.13
V4 h Factorials as signed sums of cubes — Test both signs without a coprimality hypothesis on the positive bases.
V4.1 D For n≥6, a signed cube representation forces the squarefree part d of 3Q into the column kernel of V4.1 and the listed allocation, character and size tests. An exact quadratic test then recovers the bases. ←V4.10
V4.2 D The first system has asymptotically (s₃/2−5/12)n/log n more rows than columns, with s₃=Σ_{3∤j}1/(j(j+1))>5/6. No rank conclusion. ←V4.1
V4.3 C For positive bases only 2!=1³+1³ through n=800. For 801..2000 a representation of either sign requires d=1. ⦿scope n=6..800 both signs, 801..2000 d>1, smaller indices by hand ←V4.1
V4.4 D For a signed cubic representation at n≥7000000, hd/I(h)^3>exp(n/3) in V4 notation. Along representations with n→∞ the normalized logarithm has liminf at least (log 3)/6+1/4. Unconditional. ←E1.8,E1.9,E1.10,V4.1
V4.5 D When d=1, write B=3z² for the primitive norm. Then (z/p)=1 at p≡11 mod 12 with 3∤e_p or p≡1 mod 12 with e_p=1. This constrains the parity of half the residual norm exponents. ←V4.1,V4.10
V4.6 C For 0≤n≤2000 and positive bases with unrestricted gcd, only 2!=1³+1³ occurs. There is no difference of two positive cubes. ⦿scope 6≤n≤2000 for d=1, combined with V4.3 for other classes and small indices ←V4.3,V4.5
V4.10 F For all integers u,v, 4(u²−uv+v²)=(u+v)²+3(u−v)².
V4.11 h Assume ordinary abc. Along signed cubic factorial representations tending to infinity, W_k=product of p≠3 in primitive norm with k∤v_p(B) has liminf log W_k/n≥0.02 uniformly in k≥3; for k=4 the liminf exceeds 0.032. In the first trivial class W_4=sf(z). ←V4.1,V4.5
V4.12 C On 2001≤n≤5000, the necessary character, allocation and size tests exclude 2475 indices, with no survivors through 4343; 525 remain unresolved. Combined with V4.6, only 2!=1³+1³ and no positive difference through 4343. ⦿scope 2001..5000, signed cubes, both character systems ←V4.1,V4.5,V4.6
V4.13 h If the primitive cubic norm is B=3w^k with k a positive power of two ≥2, then for every odd p>3 dividing the primitive linear factor and satisfying 2k|p−(−3/p), (w/p)=1. The zero square class enables descent to B=3z^(2k); nonzero classes need further checks. ←V4.1,V4.5,V4.10
V4.14 h For fixed k=2^j≥2, the normalized row-minus-column count in V4.13 has liminf >1/(12k) in units n/log n. No deterministic rank inference or growing-k uniformity. ←V4.2,V4.13
V4.15 h For w=dz² and fixed Eisenstein prime orientations, forced p with 4k|p−(−3/p) gives (z/p)=r_0^(−M_p/4) times the product of (q/p) over flipped q|d. This is a joint affine system in root support and orientation bits. ←V4.13
V4.16 C For 4344≤n≤10000 the three kernel levels and allocation/height checks exclude all 5657 indices by two methods. Combined with V4.6 and V4.12 the only positive cube sum through 10000 is 2!=1³+1³ and no positive difference exists. ⦿scope 4344..10000; levels k=1,2,4, signed cubes ←V4.1,V4.12,V4.13
```

### W | Prime overlap and independence of factorial successors (16)

```text
W h Study prime valuations shared among shifted factorials and independence modulo powers.
W1 h Unconditional gcd and overlap bounds — Exact gcd identities control overlap among factorial successors.
W1.1 h For 1≤i<j, gcd(i!+1,j!+1)=gcd(i!+1,j!/i!−1)≤√(j!+1); adjacent terms are coprime.
W1.2 h For fixed 0<c<√2, the terms n!+1 with N≤n≤N+floor(c√N) are multiplicatively independent for sufficiently large N, unconditionally. ←W1.1
W2 h Square-class independence and kernel separation — Prime multiplicities and quadratic character estimates; hypotheses specified by each child.
W2.1 h Under ordinary abc each term in the W1.2 window has a private simple prime divisor; independence modulo every k follows. ←E1.24,W1.2
W2.2 h Under ordinary abc the terms N!+1 through (N+floor(c√N))!+1 are independent modulo every k≥2 for fixed 0<c<2 and sufficiently large N. ←E1.24,W1.1
W2.3 h Under ordinary abc, for all sufficiently large n, d_n>√(n!+1) and d_n differs from every earlier squarefree kernel. ←E1.24,W1.1
W2.4 h Unconditionally, along nonsquare indices d_n≥n^(4√e−o(1)); under Dirichlet GRH, n≥3000 implies d_n=1 or d_n>exp(√n). ←B3.15
W2.5 h Eventually nonsquare terms in five consecutive indices are independent modulo squares unconditionally; under GRH windows of width floor(c N^(1/4)/√log N), c<2, suffice. Equal nontrivial kernels have gap at least 7 eventually, or asymptotically ≥√n/log n under GRH. ←W1.1,W2.4
W3 h Higher Wilson digits and finite prime valuations — Archive of the session's work overlapping concurrent U1.
W3.1 h For p|n!+1, k=p−1−n and C=((-1)^k k!−1)/p, (n!+1)/p≡W_p+C−H_k modulo p. ←B3
W3.2 C For odd primes p≤50000 and 1≤n<p, 121008174 entries agree; 11504 incidences p|n!+1, seven with valuation exactly two, no higher valuation in this range. ⦿scope odd primes p≤50000, 1≤n<p ←W3.1
W4 h Sparse prime factorizations — Prime support and p-adic logarithm size constraints.
W4.1 h Proposed deduction from Yu as summarized by Bugeaud: fixed r distinct prime factors implies P≥exp(c_r(n/log n)^(1/r)); variable-r refinement awaits checking the explicit theorem. Elementary prime-power special case q≥2^(n−O(log n)).
W5 h Research synthesis and open parity target — Preserve overlap with other branches and distinguish prime-factor size from parity; effective odd valuation theorem remains open.
```

## 5. Literature keys

Locators for the project bibliography. An indexed work can be an unread lead. The P rows identify the inspected statement and its locator; other source applications and reading status are recorded in claims.sql and docs/reference/literature.md.

```text
L01 H. Brocard (1876), Question 166, Nouv. Corresp. Math. 2, 287; (1885), Question 1532, Nouv. Ann. Math. 4, 391
L02 S. Ramanujan (1913), Question 469, J. Indian Math. Soc.
L03 M. Overholt (1993), The Diophantine equation n! + 1 = m², Bull. London Math. Soc. 25, 104.
L04 A. Dąbrowski (1996), On the Diophantine equation x! + A = y², Nieuw Arch. Wisk. 14, 321–324
L05 B. C. Berndt, W. F. Galway (2000), On the Brocard–Ramanujan Diophantine equation n! + 1 = m², Ramanujan J. 4, 41–42.
L06 C. Helou, L. Haddad (2008), A note on a problem of Brocard–Ramanujan, Ramanujan J. 17, 155–161.
L07 A. Dąbrowski (2012), On the Brocard–Ramanujan problem and generalizations, Colloq. Math. 126, 105–110.
L08 A. M. Naciri (2025), On the Brocard–Ramanujan equation with 7-free integers and prime powers, Integers 25, A71.
L09 L. V. Peixoto (2026), The Brocard problem: structural invariants, p-adic density, and the generative sieve, preprint.
L10 D. Berend, C. F. Osgood (1992), On the equation P(x) = n! and a question of Erdős, J. Number Theory 42, 189–193.
L11 F. Luca (2002), The Diophantine equation P(x) = n! and a result of M. Overholt, Glasnik Matematički 37(57), 269–273.
L12 A. Gica, L. Panaitopol (2005), On a problem of Brocard, Bull. London Math. Soc. 37, 502–506.
L13 D. Berend, J. E. Harmse (2006), On polynomial-factorial Diophantine equations, Trans. Amer. Math. Soc. 358, 1741–1779.
L14 A. Dąbrowski, M. Ulas (2013), Variations on the Brocard–Ramanujan equation, J. Number Theory 133, 1168–1185.
L15 W. Takeda (2021), On the finiteness of solutions for polynomial-factorial Diophantine equations, Forum Math. 33, 361–374.
L16 H. M. Bui, K. Pratt, A. Zaharescu (2023), Power savings for counting solutions to polynomial-factorial equations, Adv. Math. 422, 109021.
L17 A. M. Naciri (2024), On the variant Q(n!) = P(x) of the Brocard–Ramanujan Diophantine equation, Ramanujan J. 65, 1791–1798.
L18 S. Novaković (2025), A note on some polynomial-factorial Diophantine equations, Glasnik Mat. 60, 21–38.
L19 W. Takeda (2026), Brocard–Ramanujan problem for polynomials over finite fields, Finite Fields Appl. 110, 102731.
L20 K. A. Broughan (2002), Asymptotic order of the square-free part of n!, Integers 2, A10.
L21 D. H. Lehmer (1964), On a problem of Størmer, Illinois J. Math. 8.
L22 P. Erdős, J. L. Selfridge (1975), The product of consecutive integers is never a power, Illinois J. Math. 19, 292–301
L23 P. Stevenhagen (1995), Rédei-matrices and applications, in Number Theory (Paris 1992–1993), 245–260.
L24 F. Luca, F. Najman (2011), On the largest prime factor of x² − 1, Math. Comp. 80, 429–435 (an erratum to the computation is reported)
L25 M. Bagui (2026), Computational approaches to the Brocard–Ramanujan equation, preprint.
L26 J. W. Sander (1992), Prime power divisors of binomial coefficients, J. Reine Angew. Math. 430, 1–20. Theorem 2, p. 13 (used by A11.3); Theorem 3, p. 14.
L27 Ma Yicen (2026), Weighted equidistribution of factorial prime valuations in fixed power bands, preprint.
L28 R. Breusch (1932), on Bertrand's postulate in residue classes, Math. Z. 34
L29 P. Erdős (1935), Über die Primzahlen gewisser arithmetischer Reihen
L30 P. Erdős, R. Obláth (1937), on factorial Diophantine equations
L31 J. Thorner, A. Zaman (2019), A unified and improved Chebotarev density theorem, Algebra Number Theory 13, 1039–1068.
L32 B. Sobolewski (2019), On the last nonzero digits of n! in a given base, Acta Arith. 191, 173–189.
L33 P. Stevenhagen (2022), Rédei reciprocity, governing fields, and negative Pell.
L34 É. Fouvry, F. Jouve (2013), A positive density of fundamental discriminants with large regulator.
L35 K. Liu, J. Wu, Z. Yang, A variant of the prime number theorem.
L36 S. Laishram, F. Luca, M. Sias (2020), On members of Lucas sequences which are products of factorials.
L37 D. Taşçı, E. Sevgi (2017), Pell and Pell–Lucas numbers associated with the Brocard–Ramanujan equation.
L38 A. Alvarado, A. Koutsianas, B. Malmskog, C. Rasmussen, C. Vincent, M. West, A robust implementation for solving the S-unit equation.
L39 L. Hajdu, Á. Papp (2018), On asymptotic density properties of the sequence of factorials.
L40 E. Bach, J. Sorenson (1996), Explicit bounds for primes in residue classes.
L41 D. Berend, G. Kolesnik (2007), Regularity of patterns in the factorization of n!.
L42 R. Crandall, K. Dilcher, C. Pomerance (1997), A search for Wieferich and Wilson primes.
L43 D. Berend, J. E. Harmse (1993), Gaps between consecutive divisors of factorials.
L44 B. Saffari, R. C. Vaughan (1977), On the fractional parts of x/n and related sequences II.
L45 W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer (2026), Joint distribution of factorial units and valuations in translated intervals, preprint.
L46 C. Sanna (2016), The p-adic valuation of Lucas sequences, Fibonacci Quart. 54, 118–124. Theorem 1.5, Corollary 1.7.
L47 O. Ramaré, R. Rumely (1996), Primes in arithmetic progressions, Math. Comp. 65, 397–425. Theorems 1–2.
L48 F. Lemmermeyer, Higher descent on Pell conics I, preprint.
L49 M. Elia (2013), A note on the sequence ((p−1)/2)! mod p.
L50 M. A. Bennett, G. Martin, K. O'Bryant, A. Rechnitzer (2018), Explicit bounds for primes in arithmetic progressions, Illinois J. Math. 62, 427–532. Theorem 1.2.
L51 J.-C. Schlage-Puchta, The exponents in the prime decomposition of factorials
L52 A. Gérardin (1906), Contribution à l'étude de l'équation 1·2·…·z+1 = y², Nouv. Ann. Math. 6, 222–226.
L53 R. M. Pollack, H. N. Shapiro (1973), The next to last case of a factorial diophantine equation, Comm. Pure Appl. Math. 26, 313–325.
L54 H. L. Montgomery, R. C. Vaughan (1973), The large sieve, Mathematika 20, 119–134.
L55 H. W. Lenstra Jr., C. Pomerance (2011), Primality testing with Gaussian periods, Lemma 10.1.
L56 L. Grenié, G. Molteni (2019), An explicit Chebotarev density theorem under GRH, J. Number Theory 200, 441–485. Theorem 1.1 (1.5), Corollary 1.2.
L57 D. R. Heath-Brown (1995), A mean value estimate for real character sums, Acta Arith. 72, 235–275.
L58 T. Xylouris (2011), On the least prime in an arithmetic progression, Acta Arith. 150, 65–91.
L59 T. Xylouris (2018), Linniks Konstante ist kleiner als 5, Chebyshevskii Sbornik 19, 80–94. Theorem 1
L60 S. Akiyama, F. Luca (2013), On the least common multiple of Lucas subsequences, Acta Arith. 161.
L61 P. T. Bateman (1972), The distribution of values of the Euler function, Acta Arith. 21, 329–345.
L62 J. W. Sander (1993), Prime power divisors of binomial coefficients: reprise, J. Reine Angew. Math. 437, 217–220
L63 R. C. Baker, G. Harman, J. Pintz (2001), The difference between consecutive primes II, Proc. London Math. Soc. 83, 532–562. Theorem 1
L64 P. Erdős, R. L. Graham (1976), On products of factorials, Bull. Inst. Math. Acad. Sinica 4
L65 D. H. Bailey, J. M. Borwein (2005), Experimental mathematics: examples, methods and implications.
L66 M. Ulas, Some observations on the Diophantine equation y² = x! + A and related results.
L67 P. Pollack, Bounds for the first several prime character nonresidues.
L68 E. Bach (1990), Explicit bounds for primality testing and related problems, Math. Comp. 55.
L69 C. Pomerance, I. E. Shparlinski, On pseudosquares and pseudopowers, §1.1.
L70 R. F. Lukes, C. D. Patterson, H. C. Williams (1996), Some results on pseudosquares.
L71 J. P. Sorenson, Sieving for pseudosquares and pseudocubes in parallel.
L72 J. B. Rosser, L. Schoenfeld (1962), Approximate formulas for some functions of prime numbers, (3.5)–(3.6); A11 also uses Theorems 9 and 11, p. 71
L73 P. Dusart, thesis on estimates for prime-counting functions, Proposition 1.7(v)
L74 Lecture notes on quadratic reciprocity and characters:
L75 E. J. Barbeau, Consecutive integer products close to squares (exercises).
L76 LMFDB, elliptic curve 92.a1.
L77 B. Poonen, p-adic approaches to rational and integral points on curves.
L78 A. Epstein, J. Glickman (2020), report of a search to n = 10^15.
L79 A. S. Besicovitch (1940), On the linear independence of fractional powers of integers.
L80 P. Garrett, Fourier series and Weyl equidistribution, Theorem 3.2.1.
L81 K. Conrad, Pell's equation I, §3.
L82 K. Kedlaya, Notes on analytic number theory, primes in arithmetic progressions.
L83 C. Borgs, J. Chayes, S. Mertens, C. Nair, Proof of the local REM conjecture for number partitioning.
L84 B. Poonen, M. Stoll, A local-global principle for densities.
L85 C. Pomerance, Very short primality proofs.
L86 Yi Liu (2013), Brocard's problem and variations, thesis, University of Waikato.
L87 E. Costa, R. Gerbicz, D. Harvey, A search for Wilson primes.
L88 H. Iwaniec (1978), Almost-primes represented by quadratic polynomials.
L89 Bunyakovskii conjecture, Encyclopedia of Mathematics.
L90 P. T. Bateman, R. A. Horn (1962), A heuristic asymptotic formula concerning the distribution of prime numbers.
L91 R. Jakimczuk (2011), On the distribution of perfect powers.
L92 K. Kedlaya, Notes on analytic number theory, error bounds in the prime number theorem.
L93 NIST Digital Library of Mathematical Functions, §25.15.
L94 R. Zhang, honors thesis (Grunwald–Wang example).
L95 Formal Conjectures, Erdős problem 399.
L96 Feng Qi (2014), Integral representations and complete monotonicity related to the remainder of Burnside's formula.
L97 P. Diaconis (1977), The distribution of leading digits and uniform distribution mod 1.
L98 S. W. Graham, G. Kolesnik (1991), Van der Corput's method of exponential sums, London Math. Soc. Lecture Note Series 126, Cambridge University Press (publisher's excerpt).
L99 H. L. Montgomery, R. C. Vaughan, Multiplicative number theory II (unpublished manuscript on the author's page; 494 pages, PDF dated 2024-07-23, retrieved 2026-12-09, SHA-256 65dff4963c90ac009e61a0f7d3f9010743bad1f8a18514c005974f08c4c2abad; theorem numbers of a draft can move).
L100 L. Kuipers, H. Niederreiter, Uniform distribution of sequences.
L101 S. Gerhold, F. Hubalek, Ž. Tomovski (2020), Asymptotics of some generalized Mathieu series, Appendix B.
L102 NIST Digital Library of Mathematical Functions, chapters 4 and 5.
L103 C. Xu (2019), The distributional asymptotics mod 1 of logarithms.
L104 Z. Cai, A. J. Hildebrand, J. Li, A local Benford law for a class of arithmetic sequences.
L105 P. Berrizbeitia, S. Müller, H. C. Williams, Pseudopowers and primality proving.
L106 K. S. Williams (1974), Mertens' theorem for arithmetic progressions, J. Number Theory 6, 353–359.
L107 M.-C. Chang (2009), Burgess inequality in F_p², Geom. Funct. Anal. 19, 1001–1016.
L108 L. B. Pierce, J. Xu (2020), Burgess bounds for short character sums evaluated at forms, Algebra Number Theory 14.
L109 K. Conrad, Gauss and Jacobi sums on finite fields and Z/mZ.
L110 K. Conrad, Pell's equation II.
L111 P. X. Gallagher (1971), A larger sieve, Acta Arith. 18, 77–81.
L112 M. Z. Garaev, F. Luca, I. E. Shparlinski, Character sums and congruences with n!.
L113 L. J. Mordell (1961), The congruence ((p−1)/2)! ≡ ±1 (mod p).
L114 OEIS A277167.
L115 C. Pomerance, notes on the AKS test (Brun–Titchmarsh inequality, Lemma 11.1).
L116 D. Goldfeld, The abc conjecture.
L117 J. Males, Topics in modular forms (lecture notes).
L118 M. A. Bennett, On some exponential equations of S. S. Pillai, Canad. J. Math.
L119 X. Li, The smallest prime that does not split completely in a number field.
L120 Mathematics Stack Exchange 3739723, Perfect powers nearest to factorials.
L121 P. X. Gallagher (1970), A large sieve density estimate near σ = 1, Invent. Math. 11.
L122 T. Tao, 254A Notes 7: Linnik's theorem on primes in arithmetic progressions.
L123 H. L. Montgomery, R. C. Vaughan, Multiplicative Number Theory I, chapter 13.
L124 M. Stoll, Introductory Number Theory (lecture notes), §18.
L125 M. D. Vose (1988), The distribution of divisors of N!, Acta Arith. 50, 203–209.
L126 P. Erdős, S. W. Graham, A. Ivić, C. Pomerance (1996), On the number of divisors of n!.
L127 J. Nagura (1952), On the interval containing at least one prime number.
L128 P. Kurlberg, I. Wigman, On probability measures arising from lattice points on circles.
L129 MIT 18.782 lecture notes 3, quadratic reciprocity.
L130 P. Stevenhagen, H. W. Lenstra, Chebotarëv and his density theorem.
L131 K. S. Kedlaya, notes on error bounds in the prime number theorem.
L132 NIST Digital Library of Mathematical Functions, §5.5, §27.2(i) and §27.12.
L133 L. Habsieger (2019), Explicit bounds for the Diophantine equation A!B! = C!, Fibonacci Quart. 57.
L134 A. A. K. Majumdar (2010), Wandering in the World of Smarandache Numbers, ch. 4.
L135 K. Conrad, Hensel's lemma, expository note, University of Connecticut (undated).
L136 H. Pasten, J. T.-Y. Wang, on Büchi's problem, introduction.
L137 E. Kowalski, lecture notes, the smooth explicit formula.
L138 M. J. Mossinghoff, T. S. Trudgian, A. Yang, Explicit zero-free regions for the Riemann zeta-function.
L139 F. Saidak, appendix on the zero count.
L140 Y. Bugeaud (2012), Distribution Modulo One and Diophantine Approximation.
L141 M. Waldschmidt, on the abc conjecture.
L142 Forum discussion of four consecutive integers and Brocard's problem.
L143 A. V. Sutherland (2013), MIT 18.782 Introduction to Arithmetic Geometry, lecture 8 (1 October 2013), Hensel lifting.
L144 Google DeepMind, formal-papers (PaperLib), README.
L145 Google DeepMind, cryptids, `Cryptids/Semantics/Brocard27.lean`.
L146 Xiyu Hu, A super-square-root lower bound for factorial residues modulo a prime (manuscript and partial Lean; unreviewed).
L147 C. Cobeli, A. Pitrop, A. Zaharescu (2024), Non-equal neighboring model for factorials (mod p), Filomat 38:13, 4711–4726.
L148 Google DeepMind, padic-ml, README.
L149 Tandi, Gonzalez-Hendrix, Brown (2026), a 43-state machine for Brocard's problem, as cited by L145's repository; not read.
L150 Jerzy Browkin (2008), A weak effective abc-conjecture
L151 David Cushing and J. E. Pascoe (2016), Powerful numbers and the ABC-conjecture
L152 Pierre Dusart (2018), Explicit estimates of some functions over primes
L153 James Maynard (2013), On the Brun–Titchmarsh theorem
L154 Héctor Pasten (2024), The largest prime factor of $n^2+1$ and improvements on subexponential ABC
L155 Erik Mulder, Bruno Sterner and Wessel van Woerden (2026), Large smooth twins from short lattice vectors
L156 Jan Nekovář, Elliptic Curves
L157 Michael A. Bennett and Amir Ghadermarzi (2015), Mordell’s equation: a classical approach
L158 Somnath Jha, Dipramit Majumdar and B. Sury (2025), Binary cubic forms and rational cube sum problem
L159 Manjul Bhargava (2000), The factorial function and generalizations
L160 Yann Bugeaud and Michel Laurent (1996), Minoration effective de la distance p-adique entre puissances de nombres algébriques
L161 S. Tengely, M. Ulas (2018), Power values of sums of certain products of consecutive integers and related results, preprint.
L162 W. D. Banks, A. J. van der Poorten (2004), Squares from products of integers, Australian Mathematical Society Gazette 31, 40–42.
L163 (not read) A. Levin (2008), Variations on a theme of Runge: effective determination of integral points on certain varieties, J. Théor. Nombres Bordeaux 20(2), 385–417.
L164 J. Arias de Reyna (2024), Explicit van der Corput's d-th derivative estimate, arXiv:2407.02094v1.
L165 A. Dubickas, M. Sha (2018), Multiplicative dependence of the translations of algebraic numbers, Rev. Mat. Iberoam. 34(4), 1789–1808. Corollary 4.7, p. 1803; Algorithm 1, p. 1805.
L166 Y. Bugeaud, F. Luca (2006), On Pillai's Diophantine equation, New York J. Math. 12, 193–217. Theorem 6.1, p. 206.
L168 R. Cluckers, A. Herremans (2007), The fundamental theorem of prehomogeneous vector spaces modulo p^m (with an appendix by F. Sato), Bull. Soc. Math. France 135(4), 475–494.
L169 D. Vogan, Beginning number theory, course note, MIT (undated).
L170 S. Charlton, Primes – Handout 3: Jacobi symbols, course handout, Universität Hamburg (course folder primes_17).
L171 A. V. Sutherland (2015), MIT 18.785 Number theory I, lecture 17 (10 November 2015), Dirichlet characters and primes in arithmetic progressions.
L172 H. Batte, M. Ddamulira, J. Kasozi, F. Luca (2024), On a problem of Pillai involving S-units and Lucas numbers, arXiv:2401.06555v1. Theorem 2.1 and Lemma 2.2 (secondary quotations of Matveev and Bugeaud–Laurent).
L173 Alpöge's 41 Lean files described, Draft 0.5, 7 December 2026 (description page of the archive released with the December 2026 announcement; AI-written by its own account).
L174 N. Abe (2000), On the Diophantine equation x(x+1)...(x+n)+1=y², Proc. Japan Acad. Ser. A Math. Sci. 76(2), 16–17.
L175 H. Wada (2003), On the Diophantine equation x(x+1)...(x+n)+1=y² (17≤n=odd≤27), Proc. Japan Acad. Ser. A Math. Sci. 79(5), 99–100.
L176 Yu. F. Bilu, M. Kulkarni, B. Sury (2004), The Diophantine equation x(x+1)...(x+(m−1))+r=yⁿ, Acta Arith. 113(4), 303–308.
L177 Bugeaud–Mignotte–Siksek (2006) Classical and modular approaches to exponential Diophantine equations I. Fibonacci and Lucas perfect powers
L178 Y. Bugeaud (2002) Linear forms in two m-adic logarithms and applications to Diophantine problems
L179 K. C. Chim (2025) Lower bounds for linear forms in two p-adic logarithms
L180 J. Kollár (2020), Pell surfaces, Acta Math. Hungar. 160, 478–518. §4, ¶¶23–28, on the marked divisor and polynomial Pell solutions.
L181 G. S. Kopp and J. C. Lagarias (2025), Ray class groups and ray class fields for orders of number fields, Essential Number Theory 4, 1–65. §6.2, Theorem 6.5, on change of order with prescribed infinite places.
```

## 6. Open leads and discarded ideas

Historical idea IDs are prefixed with idea/ to distinguish them from claims. Text is a lead, including any suggested implication. Use the register for the current evidence and for superseding claims. × marks a discarded entry.

```text
idea/H01 Fundamental units of the factorial discriminants D_n are systematically large → A6.4
idea/H02 The continued-fraction period of √D_n may inherit constraints from the exponents in n!
idea/H03 Connect the character matrix to Rédei matrices and genus theory → B5.5
idea/H04 Study dimension, weights and support of the binary kernel → B5.4
idea/H05 Solve the lifted system with SAT, SMT or integer programming → A4.2
idea/H06 Unusually small logarithmic gaps between prime-power partitions → A3.2
idea/H07 Divisibility and primitive prime divisors of Pell sequences
idea/H08 Joint bounds for consecutive smooth integers with prescribed exponents
idea/H09 Attach a Frey curve to a + 1 = b
idea/H10 Hyperelliptic curves from the Chebyshev-factorial equations → A6.3
idea/H11 Distribution of factorial residues modulo primes just above n
idea/H12 Do nearby prime offsets give deterministic obstructions? → B3.1
idea/H13 Explicit Padé approximants for the quadratic case → D3.1
idea/H14 Compatible p-adic sign assignments of factorial prime powers → A4.2
idea/H15 Compare ordinary, Bhargava and Carlitz factorials
idea/H16 Uniformity conjectures for polynomial-factorial intersections
idea/H17 Which exponent profiles allow Catalan-type obstructions?
idea/H18 Compare bit complexity of modular witnesses, Pell searches and partition certificates
idea/H19 Reusable Mathlib results for highly divisible sequences
idea/H20 Probabilistic models that include the correlations between residues
idea/K01 Prime support of Y_n lies in p ≤ n/2
idea/K02 For a fixed nonsquare shift A > 0, n! + A = y² has finitely many solutions, by a prime with (A/p) = −1
idea/K03 For norm-one units, class number and regulator relations bound a product, not the regulator from below
idea/K04 An independent research log already treats unitary divisors: github.com/wustep/maths (problems/brocard)
idea/K05 Compare the parity of the Pell index in Z[√D] and in the full ring of integers; the quotient at 2 can have order three
idea/K06 Study the signed lower-order error of the even-exponent mass; the leading term sits exactly at the boundary for the quartic → A6.14
idea/K07 Measure which ramified and unramified rows eliminate each nontrivial square class → B5.9
idea/K08 For S-unit generalizations choose exponent profiles with a long run of primes occurring once → A6.13,A5.4
idea/K09 Sander's result came from carries in base p of binomial coefficients
idea/K10 Wilson-prime condition at the first offset, and the composite-offset obstruction, matter for growing windows → B3.2,B3.4
idea/K11 Compare log R_n with (1/4)·log n!, keeping the exact 2-adic correction
idea/K12 Lucas-sequence and Pell-number variants of the equation are solved (Laishram–Luca–Sias; Taşçı–Sevgi)
idea/K13 Use class-number information on the actual sign of h! (±1 when p ≡ 3 mod 4)
idea/K14 Move the four exceptional square-class identities to n! + A by studying A² + c², a Pythagorean family
idea/K15 A rate for the uniform error in A7.5; the lower bound is of order 1/log n
idea/K16 Count nontrivial characters left by the class-group test rather than collecting regulators; record the last nonzero kernel and its weight → B5.11,B8.7
idea/K17 Simultaneously enforce the differences 1 and 2 among t − 1, t, t + 1
idea/K18 Schlage-Puchta studied valuations at two fixed primes as n varies (L51), a different measure from A7
idea/K19 An effective upper bound for the factorial mass with exponent divisible by 3 would give an effective cubic exclusion (c = 2, q = 3 is blind to the residue test)
idea/K20 Fixed tail lengths of the exceptional prime can be classified by factoring k! + 2 or 2·j! ∓ 1 → A10.15
idea/K21 For index one there is no second cofactor witness; look at mutual quadratic symbols of the factorial's ramified primes
idea/K22 A fixed finite menu of offsets x = s − k cannot give norm certificates for all s → A10.4
idea/K23 Replacing squares by sixth powers helps only for some shifts (c = 3 works)
idea/K24 The square-root count of cofactor solutions already occurs for artificial integers D·(y·lcm U_j)² → A9.12
idea/K25 Prove that the closest coprime factors of n!/4 differ by more than a given number on an explicit subsequence
idea/K26 Make explicit how small a prime detecting a nonsquare shift can be → H1.18
idea/K27 Classify all starts for product lengths 5 and 7
idea/K28 How far apart are local and actual square offsets beyond the small extremal cases
idea/K29 Bui–Pratt–Zaharescu §8 announces an extension to much larger errors
idea/K30 Calibrate the models against families that keep the forced primes and contain many squares
idea/K31 At which scale does the split density start to describe finite n
idea/K32 Further linear dependencies between squareclasses of nearby indices → I3.4
idea/K33 A prior on the truth of the conjecture would need stated alternatives and a likelihood
idea/K34 Extend the certified exclusions further past 10^15
idea/K35 Best constant c in \|m^k − n!\| > c·n for k ≥ 3; it lies in [1/2, 2/3] if J3.4 holds
idea/K36 Infinitely many primes m^k − n! at fixed n, k
idea/K37 The family n! ± j! = m^k (e.g. 5! + 4! = 12²) → V2.5,V2.6,V2.15
idea/K38 The half-index argument for squares at positive square shifts → V2.11,V2.14,V2.15
idea/K39 Settle prime shifts with \|p\| ≤ n at every index
idea/K40 Lower the 6 in the index bound, or improve the N^(−1/3) rate. Update 2026-12-09: K4.10 extends the N^(−1/3) rate (with (log 2N)^(2/3)) to adjacent pairs; the exponent 1/3 itself is not improved, and the computed deviations look like N^(−1/2) (see the K4 entries of 2026-12-09).
idea/K41 A third base in the independence law. Update 2026-12-09: answered in general by K4.12 (Haar measure on the relation subtorus; full independence exactly when the 1/log b_i are rationally independent). Still open: whether 1/log 2, 1/log 3, 1/log 5 are rationally independent.
idea/K42 Reproduce the inverse-Gamma numerical tables
idea/K43 Make the starting index of the n²/4 cube gap effective
idea/K44 A fifth-power analogue of the cube gap
idea/K45 Repeated powers of a base with primes above 100 (L118)
idea/K46 Are the perfect powers nearest to n! always squares for n ≥ 8? (L120)
idea/K47 Least prime not splitting completely (L119)
idea/K48 Extend the prime strip (K3.7, M1.12) to n = 10^6, the half-factorial primes (M1.15) to 10^7 and the square window (M5.1) to n = 50000
idea/K49 The all-index minimum of D4(n)/n⁴, and a starting index for D4(n) > n⁴/81
idea/K50 Handle two large primes squared in the shift just above (n/3)⁴
idea/K51 A bracket criterion that keeps integrality and size
idea/K52 Control shifts or angles at a microscopic scale, not only typical size
idea/K53 Bound v_q(n!/q² + 1) for n/3 < q ≤ n/2, or find a reciprocity obstruction
idea/K54 A shared-shift search without the perfect-power-ratio hypothesis
idea/K55 A lower bound for R*(n) at the exceptional indices
idea/K56 A witness prime above n that 4m + 5 is not a square, for a solution m
idea/K57 The behaviour of splits between the shrinking-band widths and gap 1, and at the critical constant of R4.4
idea/K58 Do unsuccessful root paths always die within a bounded number of steps of the anchor? → R3.30,R3.31
idea/K59 Search PaperLib's files for linear forms in logarithms, Burgess bounds, primes in progressions, Padé and Pell results
idea/K60 An invariant of the 27-state machine that rules out halting
idea/K61 Study 1!, 2!, 3!, … modulo p as an orbit of fractional linear maps
idea/K62 p-adic optimization of the local constraints a(a+1) = n!/4
idea/K63 Adapt E1.2 to integers all of whose prime exponents are at least k
idea/K64 Test whether the residual prime mass forced into cyclotomic factors for k=3 and k=4 improves the abc defect estimate → E1.8,E1.9,E1.10
idea/K65 Collect shared Chebyshev endpoints before bounding their errors, or optimize the number of valuation bands → E1.6,E1.10
idea/K66 Determine which divisors of the maximal cube root can satisfy the exact inequality in E1.9 together with the companion quadratic factor equation
idea/K67 For quartic differences, use the allocation of primes between the three factors of $u^4-v^4$
idea/K68 E1.8 holds at every n ≥ 2 for k = 3, since every exponent of C₃ is at most 2 and so C₃ ≤ rad(C₃)²; for k = 4 at a = 1 it reads ∏_{r_p=3} p < ∏_{r_p=1} p, with no failure for 2 ≤ n ≤ 10⁶ (float sweep; exact to n = 200)
idea/K69 In E1.6, bounding the Chebyshev errors per endpoint θ(n/i) instead of per band raises the certified k = 5 floor from 8833 to 10460 millionths, and k = 5 already works from J = 89
idea/K70 Extend the exhaustive search for n! = x³ ± y³ (x, y ≥ 1): only 2! = 1³ + 1³ occurs for n ≤ 40 (search over divisors x ± y of n!, then the quadratic factor) → V4.3,V4.6,V4.12,V4.16,V4.13,V4.4,V4.11
idea/K71 State A8.20 in Lean as the case q = 3 of A8.29–A8.30 → A8.20
idea/K72 Reuse the A8.38 certificate pattern for other finite checks: replace `Nat.log 2` by a structural halving count and primality by trial division up to √bound, then `decide +kernel` → A8.37,A8.21,A8.36
idea/K73 Formalize the A8.45 assembly with Ramaré–Rumely Theorems 1–2 (L47) and the Montgomery–Vaughan bound (L153 p. 2) as exact hypotheses, then referee it → A8.44
idea/K74 Referee A10.39 (even half of the norm family: 4p−1 and 8p−9 prime), then extend the cofactor analysis to larger j
idea/K75 Upper-bound sieve for primes p with p, 3p−2, 5p−8, 7p−18, 9p−32, 11p−50 all prime: at most O(X/(log X)^6) up to X (exponent 8 with A10.39) → A10.21
idea/K76 Empty the close lower-square window under GRH: the missing prime q ≤ n with (−p/q)=(−p−2/q)=−1 is a Chebotarev condition in Q(√−p, √(−p−2)); an explicit GRH bound of size O(log² p) (Bach–Sorenson type; unverified lead, paper not read) is far below p → A10.40,A10.49,B3.15
idea/K77 Every prime p with 13 < p ≤ 10^6 and p ≡ 5, 7 (mod 8) has an A10.1 witness below p (largest least witness 199); so the hypotheses H and C of A10.34 have no known instance with p > 5 (p = 5 with 7 ≤ n ≤ 12 is one; p = 7 and p = 13 fail C)
idea/K78 Formalize A10.35 and the companion criterion C (from A10.32 with k = r+1 and v_q(n!) > r) in Lean, and add "p+2 is not a square" and C to the window theorem A10.15
idea/K79 For any lower distance s, a prime q ≡ 3 (mod 4), q ≠ 3, of odd exponent in 4s−5 is an A10.1 witness (checked for s < 20000); general family (2ab)²(s+1) − (a²+2b²)² → A10.4,A10.34,A10.35
idea/K80 Share one finite Hensel lemma between `ExceptionalNonsingular.lean` (`polynomial_simple_lifts`) and `SimpleBranchLifts.lean` (`polynomial_lift`)
idea/K81 Lean proofs for more even lengths: k = 20 needs 56,145 kernel-checked starts with the existing batch files (k = 10 took 20,276); formalizing H3.19 cuts k = 10 to 542 starts and makes k = 14 reachable (89,495 exceptions instead of 20,606,983) → H3.8
idea/K82 Several lattice steps instead of one (the reduction in Tengely–Ulas §4): for j = 1…J with j ≡ s(a) mod D solve the polynomial equation D²F(a) = (Z(a) − j)² exactly, then scan only a < C/J → H3.22,H3.25
idea/K83 Observed, unproved: the denominator D_k of the polynomial part of √P_k is 1 when 8 divides k (k = 8, 16, 24, 32, 40, 48, 56, 64), 2^(v₂(k!)) when k ≡ 2 mod 4 (k = 6…38), and 2, 8, 16, 2⁷, 2⁸ for k = 12, 20, 28, 36, 44
idea/K84 Observed, unproved: all coefficients of the residual R_k are ≤ 0 and all of Z_k are > 0 (even k ≤ 40 and k = 44, 48, 56, 64), so R_k has no positive root. If proved for all even k ≥ 6, step 3 of H3.7 (the Cauchy bound) is unnecessary and step 4 gives roughly a ≤ S + 2^(k−1)·S^(r+1)
idea/K85 Next even lengths: the ordinary cutoffs are 550,700,734,443 at k = 40 (D = 1) and 158,629,153,700 at k = 36 (D = 2⁷); k = 22, 26, 30, 34, 38 need the multi-step reduction first → H3.24,H3.27
idea/K86 Cleanup: `Brocard.Windows.no_square_between` (`lean/Brocard/Variants/EvenProductCertificate.lean`) restates Mathlib's `Nat.not_exists_sq'` from `Mathlib.Data.Nat.Sqrt`; private copies also sit in `ProductsOfSix`, `ProductsOfEight` and `SevenFourteen`. Prove `not_square_of_scaled_bracket` from the Mathlib lemma and drop the copies
idea/K87 Observed rate of A11.3: at n = 2·10^6 the two s = 1 block-mass shares are 0.42 and 0.58, and the shares do not move monotonically toward 2^(−s) → A11.3
idea/K88 All dyadic profiles occur at primes in (n/4, n/2] for every n ≤ 60000 and every s with 2^78·(2^s)^40 ≤ n^19 (266,955 pairs, exact, two methods) → A11.19
idea/K89 An effective A11.19 from an explicit short-interval theorem plus a finite computation
idea/K90 A wider growing range for the relative mass law A11.15 under the Riemann hypothesis
idea/K91 Lean targets that need no analysis: the rational enclosure A11.16 (telescoping), the half-count behind A11.20, and A11.5 with Erdős–Selfridge as an explicit hypothesis
idea/K92 What the two-scale profile constants force for the squarefree kernels of the two factors in n!/4 = a(a+1)
idea/K93 sf(C(2n, n)) = D_2n, because v_p(C(2n, n)) ≡ v_p((2n)!) mod 2; with log D_n ~ n log 2 (A11.17, equation (19)) this gives log sf(C(2n, n)) ~ log C(2n, n)
idea/K94 Formalize the forced-prime filter and the gcd form of the candidate rule in Lean (a prime q with v_q(D) < ⌊log_R F⌋+1 is absent from the base, so its block divides b^d−1 < R−1; interval primes not dividing R−1 divide b^d−1) → M4.23
idea/K95 Replace the Rosser–Schoenfeld input of M4.21 by a Chebyshev-type lower bound for the product of primes in (n/2, n] from the central binomial coefficient
idea/K96 Compute one explicit threshold n0(ε) for M4.22, for example ε = 1/2 with amplification a = 2 or 3, from the constants in (18) of `docs/research/M4-final-theory.md`
idea/K97 Run the candidate stage alone to gap 1000 or more and record the largest candidate index against T → M4.21
idea/K98 Treat first exponent i = 1 separately: it forces (n!)² < (n+t)!, and for d = 1 the equation is b(b−1) = (n+t)! − n!
idea/K99 State which of M4.10, M4.11, M4.17, M4.24 survive for negative shifts and what replaces b^d − 1 < R − 1 → M4.5,M4.18
idea/K100 Side finding: the asymptotic parts of M4.15 are consequences of M4.22 with t < P; only its two explicit inequalities carry content of their own → M4.15
idea/K101 Chain common-modulus lattice certificates upward from 110001 in the style of R3.23 → R3.24
idea/K102 Commit independent standard-library verifiers for T1.10, T1.14, T1.15 and T1.20 as tests
idea/K103 Put Bugeaud–Laurent (1996), Bugeaud–Mignotte–Siksek Theorem 9.4 or Matveev (2000), Yu's theorem and Lehmer (1964) into `docs/reference/papers/` and quote the statements verbatim → T1.16,T1.22,T1.23,T1.13,T1.21
idea/K104 Next open case of the prescribed-depth classification: five primes with both powers on one side, `2^i 3^j q^k` against `r^u t^v` (two moving bases, a lattice in three exponents) → T1.15,T1.21
idea/K105 The exact comparison `n! < 4·P_n^4` holds at 85 indices n≥4, the last being 114 (one method only, from the referee pass) → E1.45
idea/K107 Record the announced ERH over number fields as a claim once its statement has been opened, and make Dirichlet GRH (B3.10, B3.11, E3.5, E3.6, T1.12) depend on it
idea/K108 The inequality `c < rad(abc)^2` (E1.44) has no source recorded → E1.45
idea/K109 Make K4.14 unconditional for integer bases: an effective lower bound for \|h1 log b2 + h2 log b1\| of Baker type (Baker–Wüstholz 1993; for 2, 3 Rhin's irrationality measure of log 3/log 2) gives the Diophantine hypothesis with an explicit kappa → K4.13
idea/K110 Independence of the bases 2, 3, 5 (rational independence of 1/log 2, 1/log 3, 1/log 5) appears to follow from the four exponentials conjecture, through a 2×2 determinant with rows (log 5, −h3 log 2) and (log 3, h1 log 3 + h2 log 2) → K4.12
idea/K111 The true discrepancy of log_b(n!) mod 1 looks like N^(−1/2), not N^(−1/3): at N = 10^6 the base-3 count at tolerance 1/10 deviates from its main term by about 650, and the pair frequencies deviate from the K4.7 profile by at most 1.6·10^−3 over the 132 horizons ≥ 10^5 → K4.2
idea/K112 Extend the moving-tolerance method of K4.5 (tolerance c·n^(−α) changing at every index) to adjacent pairs, for α < 1/6 → K4.11
idea/K113 Make the integer-only method (scripts/gamma/k4_integer.py) one of the two compared methods inside the K4 drivers, replacing one Decimal-logarithm method
idea/K114 The explicit bound (5.1) of K4.13 is trivial for bases 2, 3 up to N = 10^13 (0.95 at 10^14, 0.46 at 10^20, 0.11 at 10^50) → K4.13
idea/K115 Standard-library second method for the E1.30 constants at 10^9
idea/K116 Pure-Python LLL for the basis generation → R3.23
idea/K117 State the R3.23 reduction in Lean (short lattice vector ⇒ no root up to the height)
idea/K118 Replace `Decimal.ln` in `height_threshold.py` by an integer series enclosure
idea/K119 Integration-marked tests for the long computations (R3.22 to 1000, T1.5, T1.10, T1.14, T1.20, T1.21) with negative controls
idea/K120 A conductor check for E3.1 without PARI/GP (Tate's algorithm in the standard library for n=8..40) → E3.1
idea/K121 The default tables folder is `../data/smooth-pair-tables` relative to the checkout that holds the script; from `worktrees/<name>` that is `worktrees/data/…`, which does not exist
idea/K122 The two C++ verifiers of T1.15 and T1.21 need g++, GMP (gmpxx) and OpenMP; only their header comments say so
idea/K106 × The 10^9-frontier constants of E1.30 (10^3848571756, 10^3631431251, 10^3414290746) were confirmed only in floating point in the referee pass; the exact values at the 110000 frontier were recomputed exactly → Duplicate of K115, entered on the same day
```

Discarded extrapolation without an idea ID: R3.17’s four-step path persists through target 137 and fails at 138 [R3.30–31].
