L094 | pp 1-24 of 24 | done

# The Grunwald–Wang theorem and isomorphic radical extensions: why 2 is the evil prime

## Results

[p. 6] Question 1.1.1. Let K be a number field. If a ∈ K^× is an n-th power in K_p for all but finitely many primes p of K, is a an n-th power in K? Not always (Examples 1.1.2–3).

[p. 7] Question 1.1.4. For irreducible X^n−a and X^n−b over K with roots α and β, if K(α) ≅ K(β) over K, must b^j/a be an n-th power in K for some integer j coprime to n? See Question 3.1.1, Theorems 3.1.4 and 3.4.5.

[p. 9] Theorem 2.1.1 (Hasse's existence theorem). K a number field, S a finite set of primes of K, n_p ∈ N given for each p ∈ S. There exists a cyclic extension L/K of degree lcm_(p∈S) n_p such that n_p | [L_p:K_p] for each p ∈ S, where L_p is the completion at any place above p.

[p. 10] Claim 2.1.2 (“Grunwald's theorem”, false). K a number field, S a finite set of primes of K, cyclic extensions E_p/K_p given for each p ∈ S. There exists cyclic L/K of degree lcm_(p∈S)[E_p:K_p] with L_p ≅ E_p over K_p for each p ∈ S. Counterexample 2.1.3: K=Q, S={2}, E_2/Q_2 unramified of degree 8.

[p. 11] Theorem 2.2.1. Let K be a number field, S a finite set of primes of K, C_K its idèle class group, m the greatest integer with η_m ∈ K, η_m := ζ_m+ζ_m^(-1). Given a local continuous character χ_p on G_(K_p)^ab of finite order n_p for each p ∈ S, there exists a continuous finite order character χ of G_K^ab restricting to χ_p on G_(K_p)^ab for all p ∈ S, of order lcm_(p∈S) n_p except exactly when all of the following hold (then the order can be arranged to be 2 lcm_(p∈S) n_p):
1. A := {−1, 2+η_m, −2−η_m} is not a subset of K^2;
2. 2^(m+1) | n;
3. S_0 := {primes p of K : p | 2 and A is not a subset of K_p^2} ⊂ S.
[note: the source prints η_m using ζ_m, not ζ_(2^m); n is not explicitly defined in the statement, and ⊂ is printed in condition 3. These are retained, not repaired. The statement says "except exactly when" without a condition on the individual characters beyond their orders.]

[p. 13] Theorem 2.2.2. K a number field, S a finite set of places of K, n ∈ N. P(n,S):={x ∈ K : x ∈ K_p^n for all p ∉ S}. Then P(n,S)=K^n except in the special case of Theorem 2.2.1, when P(n,S)=K^n ∪ (2+η_m)^(n/2) K^n.

[p. 13] Corollary 2.2.3. Let a ∈ Q, n ∈ N. Then a is an n-th power in Q_p for all but finitely many primes p ∈ Q iff (1) a is an n-th power in Q, or (2) 8 | n and a=2^(n/2)b^n for some b ∈ Q.

[p. 14] Question 3.1.1. Let K be a field of characteristic 0 and a,b ∈ K^× such that X^n−a and X^n−b are irreducible over K for some n ∈ N. Assume a root of each generates K-isomorphic degree-n extensions. Is b^j/a necessarily an n-th power in K for some integer j coprime to n?

[p. 15] Theorem 3.1.2. K a field of characteristic 0, n>1, a ∈ K^×. X^n−a irreducible over K iff a is not a p-th power in K for all primes p|n and, when 4|n, a ∉ −4(K^×)^4.

[p. 15] Theorem 3.1.4. K a field of characteristic 0, integer n>1, a,b ∈ K^× such that X^n−a and X^n−b are irreducible over K and a single root of each generates K-isomorphic degree-n extensions. Then b^j/a is an n-th power in K for some positive integer j coprime to n if any of the following hold:
[p. 16]
1. K ∩ Q(ζ_n)=K;
2. Q ⊊ K ∩ Q(ζ_n) ⊊ K and either (a) n odd and for each prime p|n either µ_p(K)=1 or q not ≡1 (mod p) for every other prime q|n; (b) n a power of 2 and i ∈ K;
3. K ∩ Q(ζ_n)=Q and either (a) 8 ∤ n; (b) one of −a or −b is not a square in K.
[note: case (1) is printed as K ∩ Q(ζ_n)=K, although the proof invokes the hypothesis that K contains the n-th roots of unity; no correction is made.]

[p. 16] Theorem 3.2.1 (Hilbert's Theorem 90). For a Galois extension of fields L/K, H^1(L/K,L^×)=1.

[p. 16] Corollary 3.2.2. Fix n ∈ N. For any field K of characteristic 0 with separable closure Kbar and G_K:=Gal(Kbar/K), K^×/(K^×)^n ≅ H^1(Kbar/K,µ_n) naturally in K, where µ_n denotes the n-th roots of unity in Kbar.

[p. 17] Proposition 3.2.3. In the setting of Question 1.1.4, b^j/a is an n-th power in K for some positive integer j coprime to n if K contains the n-th roots of unity.

[p. 18] Lemma 3.3.1. Fix f>=0 and let p^e be the order of µ_(p^f)(K). Let L:=K(ζ_(p^f)). Then H^i(L/K,µ_(p^f)) is trivial for all i>0 if either p is odd or e>=2.

[p. 19] Proposition 3.3.3. Choose n>1. Assume µ_n(K)=µ_m(K) for a proper divisor m|n such that n/m has the same odd prime factors as n and, if 4|n, then 4|m; in particular, if 4|n then i ∈ K (as stated). Then φ:K^×/(K^×)^n -> K(ζ_n)^×/(K(ζ_n)^×)^n is injective if for each prime p|n either µ_p(K)=1 or q not ≡1 (mod p) for all other primes q|n.
[note: 4|m and equality of the two groups of roots of unity do not by themselves say that K contains µ_4; the implication to i ∈ K is printed in the source.]

[p. 21] Lemma 3.4.1. If 4|n and −a is a square in K, there are distinct quadratic subextensions of K(α)/K (under the standing hypotheses of Question 1.1.4 and K ∩ Q(ζ_n)=Q in §3.4).

[p. 22] Theorem 3.4.5. In the setting of Question 1.1.4, if K ∩ Q(ζ_n)=Q then b^j/a is an n-th power for some positive integer j coprime to n iff a and b do not arise from the constructions in Example 3.4.3 and Example 3.4.4. In particular, the answer is affirmative if 8 ∤ n or if one of −a or −b is not a square in K.

## Notation

[p. 6] K^×=nonzero elements of K; K^n={x^n:x ∈ K}; K_p completion at a prime/place p; ζ_n primitive n-th root of unity; i=sqrt(−1). N denotes natural numbers. [p. 7] α^n=a, β^n=b; K(α), K(β) are degree-n extensions when the respective polynomials are irreducible; roots may be chosen in a common algebraic closure. [p. 10] C_d cyclic group of order d; ord_p(n) exponent of prime p in n; (2|n) Jacobi symbol (n odd), (2|p) Legendre symbol (p odd prime). [p. 11] G_K absolute Galois group, G_K^ab abelianization; I_K idèle group, C_K idèle class group; η_m, A, S_0 as in Theorem 2.2.1. Hom_cont means continuous homomorphisms. [p. 12] X^1_S(K,µ_n) (printed as a Cyrillic Sha-like X) denotes the kernel of (2.3); P(n,S) as in Theorem 2.2.2. [p. 16] Kbar separable closure of K; µ_n the Galois module of n-th roots of unity in Kbar, µ_n(K)=roots in K; H^i(L/K,M) group cohomology for Gal(L/K); Hhat^i Tate cohomology. [p. 18] N_(L/K) field norm; Δ(x)=σ(x)/x for cyclic generator σ; ϕ Euler totient (distinct from map φ).

## Proofs

### 1.1 Motivation

[p. 6] Question 1.1.1 (statement above).
- Nonzero integer a is a square in Z if a is a quadratic residue mod p for all but finitely many p <= quadratic reciprocity.
- For all odd p ∤ a, a is an n-th power in Q_p iff a is an n-th power mod p <= Hensel's lemma (as stated).
[note: the printed Hensel claim does not exclude p|n.]

[p. 6] Example 1.1.2. K=Q, n=8, a=16.
- 16=2^4=(−2)^4=(1+i)^8.
- 16 is an eighth power mod odd prime p if one of {−1,2,−2} is a quadratic residue mod p.
- At least one of {−1,−2,2} is a quadratic residue at every odd prime p => 16 is an eighth power mod p and in Q_p (Hensel).
[p. 7]
- 16 is not an eighth power in Q.

[p. 7] Example 1.1.3. K=Q(sqrt(7)), n=8, a=16.
- 16 ∈ Q_p^8 for all odd primes p <= Example 1.1.2.
- Q_2(sqrt(7))=Q_2(i) => 16 ∈ K_p^8 also at 2; both archimedean completions are R, where 16 has an eighth root.
- 16 is not an eighth power in Q(sqrt(7)) => counterexample with no omitted places.

[p. 7] Question 1.1.4 (statement above). Sufficiency of the proposed condition:
- X^n−a, X^n−b irreducible over K; b^j/a=c^n for c ∈ K^× and gcd(j,n)=1.
- Condition symmetric: a^(j')/b ∈ (K^×)^n for j' ≡ j^(-1) (mod n).
- (β^j/c)^n=a => choose α=β^j/c, K(α) ⊂ K(β); degrees both n => equality.

[p. 7] Example 1.1.5. K=Q, n=8, a=−1, b=−16.
- X^8+1 irreducible over Q <= Eisenstein (as cited).
- For root x of X^8+16, z=(1/2)x^2 satisfies Φ_8(z)=z^4+1=0 => z primitive eighth root, x^2=2z, Q(z)=Q(ζ_8).
- If x ∈ Q(ζ_8), then 2z square there => iz=z^3 square since iz=−2z/(1+i)^2.
[p. 8]
- z^3 primitive eighth root; its square root is primitive sixteenth root => impossible by degrees [Q(ζ_16):Q]>[Q(ζ_8):Q].
- Therefore x quadratic over quartic Q(ζ_8) => [Q(x):Q]=8, X^8+16 irreducible.
- Root α of X^8+1 with α^4=i gives i ∈ Q(α); β=(1+i)α gives Q(α)=Q(β), β^8=16α^8=−16.
- b^j/a=(−1)^(j+1)2^(4j) never an eighth power in Q for odd j ∈ Z.

[p. 8] Example 1.1.6. K=Q, n=16, a=−1, b=−256.
- X^16+1 irreducible by Eisenstein; X^16+256 irreducible by analogous argument to Example 1.1.5.
- Root α of X^16+1 with α^8=i gives i ∈ Q(α); β=(1+i)α => Q(α)=Q(β), β^16=256α^16=−256.
- b^j/a=(−1)^(j+1)2^(8j) never a sixteenth power in Q for odd j ∈ Z.
[omitted: details of the analogous irreducibility argument for X^16+256 not supplied, p. 8.]

### 2.1 The Story

[p. 9] Theorem 2.1.1 (Hasse's existence theorem; exact statement in Results). It follows from the corrected Theorem 2.2.1, [6,12]; the published deduction from Claim 2.1.2 used a false premise [10, pp. 27–28]. [omitted: detailed deduction not given, pp. 9–11.]

[p. 10] Claim 2.1.2 (false; statement in Results). Refuted by the following.

[p. 10] Example 2.1.3. K=Q, S={2}, E_2 unramified extension of Q_2 of degree 8. There are no cyclic extensions L/Q of degree 8 with L_2 ≅ E_2 over Q_2.
- Suppose L_2 ≅ E_2. By Kronecker–Weber, K ⊂ Q(ζ_n) for some n ∈ N (printed K); take minimal such n. Since (2) is unramified in L/Q, inertia groups in Gal(Q(ζ_n)/Q) give n odd.
[note: the printed containment is K rather than L, despite K=Q; retained.]
- Gal(L/Q) ≅ C_8 => surjective f:(Z/nZ)^× -> C_8. Define g:C_8 -> C_8/C_4={1,−1} sending 1 to Jacobi symbol (2|n).
- 2 mod n corresponds to Frob_2 at 2Z; L_2 ≅ E_2 => f(2)=1, a generator σ of C_8.
- g surjective and f(2) generator => (2|n)=g(f(2))=−1.
(2.1.3.a) (2|n)=prod_(prime q|n) (2|q)^(ord_p(n)).
[note: exponent ord_p(n) is printed with p rather than q.]
- Hence (2|p)=−1 for some prime p|n => p ≡ ±3 (mod 8) <= quadratic reciprocity.
- (Z/nZ)^×=prod_(prime q|n)(Z/q^(ord_q(n))Z)^× => induced surjective f_p:(Z/pZ)^× -> C_8 on direct factor (Z/pZ)^× of (Z/p^(ord_p(n)))^×. Paper asserts f_p(2) still generates C_8.
- C_8 ≅ (Z/pZ)^×/ker f_p => p ≡1 (mod 8).
- 2 square in (Z/pZ)^× => f_p(2) ∈ C_4, contradicting f_p(2) generating C_8.
[note: the paper does not justify the chosen Jacobi character factoring through f, nor why the particular p with (2|p)=−1 has surjective f_p with f_p(2) generating C_8. The argument is retained as printed.]

[p. 10] Remark 2.1.4. Alternative proof of Example 2.1.3:
- 16 is a norm locally at all odd p <= Example 1.1.2; also at even places (printed wording; R_(>0) divisible).
- For a cyclic L/Q as in Example 2.1.3, the product formula for the norm residue symbol gives 16 a norm at Q_2.
[p. 11]
- E_2/Q_2 of degree 8 cannot be unramified, since ord_2(16) not divisible by 8.
[note: source says “even places” when referring to R; distinction from the place 2 is implicit in the argument.]

### 2.2 The Theorem

[p. 11] Theorem 2.2.1 (exact statement in Results; [1, Ch. X, Thm. 5], [6,12]). Its link to the powers formulation:
- χ:G_K -> µ_n(C) ≅ Z/nZ factors as χ^ab:G_K^ab -> Z/nZ.
- Global Artin map C_K -> G_K^ab induces bijection between open subgroups of finite index and isomorphisms of associated quotients.
[p. 12]
(2.2.1.a) Hom_cont(G_K^ab,Z/nZ) ≅ Hom_cont(C_K,Z/nZ)=Hom_cont(C_K/C_K^n,Z/nZ).
- C_K^n closed in C_K, C_K/C_K^n compact profinite <= compactness of norm-one idèle class group, equivalently main class-group and unit-group finiteness theorems.
- Local Artin maps compatible => Theorem 2.2.1 concerns surjectivity of
(2.1) Hom_cont(C_K/C_K^n,Z/nZ) -> prod_(p∈S) Hom_cont(K_p^×/(K_p^×)^n,Z/nZ).
- Hom_cont(−,Z/nZ) exact on profinite abelian groups killed by n, valued in discrete Z/nZ-modules, satisfies double duality => surjectivity of (2.1) iff injectivity of
(2.2) prod_(p∈S) K_p^×/(K_p^×)^n -> C_K/C_K^n.
- Define X^1_S(K,µ_n):=ker of
(2.3) K^×/(K^×)^n -> prod_(p∉S) K_p^×/(K_p^×)^n.
- Diagram: 1 -> K^× -> I_K -> C_K -> 1, with vertical n-th power maps t^n to same exact row.
- Cokernel row K^×/(K^×)^n -> I_K/I_K^n -> C_K/C_K^n -> 1; vertical projection from first two terms to identical prod_(p∉S) K_p^×/(K_p^×)^n (bottom row 1 -> product -> product -> 1).
- Exact sequence of kernels of vertical maps:
(2.2.1.b) X^1_S(K,µ_n) -> prod_(p∈S) K_p^×/(K_p^×)^n -> C_K/C_K^n.
- ker(2.2) is a quotient of X^1_S(K,µ_n).
[p. 13]
- Paper says “kernel of (2.3)” is a quotient of X^1_S(K,µ_n) and with extra work equal [9, Ch. 6]. [note: earlier text and (2.2.1.b) concern ker(2.2), while X^1_S is already defined as ker(2.3); the printed reference to (2.3) is retained.]
- Thus X^1_S encodes failure of local-to-global n-th powers away from S and also captures surjectivity of (2.1).
[omitted: detailed exactness/double-duality proof and proof of equality of the kernels not supplied, pp. 12–13.]

[p. 13] Theorem 2.2.2 (statement in Results; [1, Ch. X, Thm. 1]).
- n=2^e r, e=ord_2(n)>=0, r odd. Separate K(ζ_(2^e))/K cyclic and noncyclic.
- Cyclic case (e.g. e<=2): P(n,S)=K^n by considering subfields.
- Noncyclic case characterized in the source by K(ζ_(2^(m+1)))/K having three quadratic subextensions K(i), K(η_(m+1)), K(iη_(m+1)).
- If a ∈ P(n,S) \ K^n then a ∈ K^r and a ∈ P(2^e,S) => a ∉ K^(2^e); obstruction in 2-power cyclotomic extensions.
- K(ζ_(2^(m+1)))/K induces local extension of K_p of degree <=2 for each p∉S_0.
- For each p∉S_0, one of {−1,2+η_m,−2−η_m} is a square in K_p, by definition of S_0 as stated; paper says each has (2+η_m)^(n/2) as its n-th power.
[note: the sentence asserting the same n-th power for the three displayed quantities is printed this way; the special-case computation requires distinguishing quantities from their square roots/products. Also S_0 was defined only among primes dividing 2.]
- (2+η_m)^(n/2) ∈ K_p^n for all p∉S_0, but only an (n/2)-th power globally => ker(2.3) of order 2 in K^×/(K^×)^n in special case. Failure only up to factor 2.
[omitted: full proof of cyclic case, characterization of noncyclic case, necessity and exhaustiveness of the exceptional class not given; the paper sketches the obstruction and refers to [1], p. 13.]

[p. 13] Corollary 2.2.3 (statement in Results).
- For K=Q, Q(ζ_m)/Q noncyclic precisely when 8|m (as stated), due to Q(ζ_8) having quadratic subextensions Q(i), Q(sqrt(2)), Q(sqrt(−2)).
[note: the stated cyclicity characterization for general m is not correct as written; the preceding discussion concerns 2-power cyclotomic fields.]
- Theorem 2.2.2 => stated two alternatives over Q.
- X^8−16 | X^n−2^(n/2) in Q[x] for any integer n>=8 (as printed) => all counterexamples over Q effectively arise from Example 2.1.3.
[note: the printed divisibility is claimed for any n>=8, not just 8|n.]

### 3.1 First Steps

[p. 14] Question 3.1.1 (statement in Results; [4], generalization from Q). Define
(3.1.1.a) φ:K^×/(K^×)^n -> K(ζ_n)^×/(K(ζ_n)^×)^n.
- When K contains primitive ζ_n, Proposition 3.2.3 answers affirmatively by Kummer theory.
- If X^n−a and X^n−b remain irreducible over K(ζ_n), the same isomorphism extends to K(ζ_n)-isomorphic radical extensions. Apply Proposition 3.2.3 there; if φ injective, b^j/a ∈ (K(ζ_n)^×)^n implies b^j/a ∈ (K^×)^n.

[p. 15] Theorem 3.1.2 (irreducibility criterion, exact statement in Results; [8, Ch. VI, Thm. 9.1]). [omitted: proof of the criterion not supplied except Remark 3.1.3, p. 15.]

[p. 15] Remark 3.1.3. Necessity of a ∉ −4(K^×)^4 in Theorem 3.1.2: if n=4m, m ∈ Z, a=−4c^4 with c ∈ K^×,
(3.1.3.a) X^(4m)+4c^4=(X^(2m)+2cX^m+2c^2)(X^(2m)−2cX^m+2c^2).
- Hence X^n−a reducible over K.
- Given irreducibility over K, a ∉ K^p for all prime p|n and a ∉ −4(K^×)^4 when 4|n (Theorem 3.1.2).
- Injectivity of φ => a ∉ K(ζ_n)^p for all such p, a ∉ −4(K(ζ_n)^×)^4 if 4|n (as asserted).
- Therefore irreducible over K(ζ_n) by Theorem 3.1.2; likewise for b. Hence φ injective suffices for Question 1.1.4 by (3.1.1.a).
- Kernel of φ controlled by Galois cohomology (§3.2–3.3); odd prime powers, and powers of 2 if i∈K, give trivial relevant groups. General odd n requires congruence restrictions; noncyclic 2-power cyclotomic extensions obstruct injectivity.

[p. 15] Theorem 3.1.4 (statement in Results).
[p. 16]
- Case (1) amounts to Proposition 3.2.3.
- Cases (2a), (2b): Proposition 3.3.3 => φ injective => both polynomials remain irreducible, reduce to Case (1) over K(ζ_n).
- Case (3): Theorem 3.4.5.
[note: literal hypothesis of Case (1) and Kummer hypothesis differ, as noted in Results.]

[p. 16] Remark 3.1.5. Arguments generally algebraic; may relax statements to fields K of characteristic not dividing some integer n. Restriction to characteristic 0 avoids additional hypotheses and notation.

[p. 16] Remark 3.1.6. Case (2a) of Theorem 3.1.4 is much wider for odd n than restrictive K ∩ Q(ζ_n)=Q in Case (3). Seek analogous condition for n ∈ 8Z allowing K ∩ Q(ζ_n) != Q; seems difficult.

### 3.2 Kummer Theory Preliminaries

[p. 16] Theorem 3.2.1 (Hilbert's Theorem 90 [2, Ch. V, Prop. 3]; exact statement in Results). [omitted: proof not supplied, p. 16.]

[p. 16] Corollary 3.2.2 (statement in Results).
[p. 17]
- Short exact sequence of G_K-modules 1 -> µ_n -> Kbar^× --t^n--> Kbar^× -> 1.
- Long exact cohomology sequence; H^1(G_K,Kbar^×)=0 by Theorem 3.2.1 => exact
(3.2.2.a) (Kbar^×)^(G_K) --t^n--> (Kbar^×)^(G_K) -> H^1(Kbar/K,µ_n) -> 0.
- (Kbar^×)^(G_K)=K^× => K^×/(K^×)^n ≅ H^1(Kbar/K,µ_n), natural in K by construction.

[p. 17] Proposition 3.2.3 (statement in Results).
- If µ_n ⊂ K, G_K acts trivially on µ_n.
(3.2.3.a) K^×/(K^×)^n ≅ H^1(G_K,µ_n) ≅ Hom(G_K,µ_n).
- Cocycles continuous => homomorphisms open kernel; any φ ∈ Hom(G_K,µ_n) yields cyclic Galois E/K of degree d|n via ker φ, with specified Gal(E/K) ≅ µ_d.
- Any two isomorphisms related via (Z/nZ)^× ->> (Z/dZ)^×; ker φ^k=ker φ when gcd(k,n)=1 => each cyclic subgroup of K^×/(K^×)^n uniquely determines a cyclic extension.
- Conversely, cyclic L/K degree d|n admits Gal(L/K) ≅ µ_d ⊂ µ_n.
- In Question 1.1.4, irreducible X^n−a and X^n−b generate K-isomorphic degree-n extensions => a,b generate same subgroup of K^×/(K^×)^n. Hence b^j/a an n-th power for some positive j coprime to n.

### 3.3 Lifting to Cyclotomic Extensions

[p. 17] Use (3.1.1.a): φ injective iff H^1(K(ζ_n)/K,µ_n) trivial <= Corollary 3.2.2 and inflation-restriction. First study m=p^e, n=p^f, e<f, requiring 2<=e if p=2 (i ∈ K), then general m|n.

[p. 18] Lemma 3.3.1 (statement in Results). Remark 3.3.2. Need e>=2 for p=2 because Gal(L/K) may otherwise be noncyclic.
- If p odd or e>=2, L/K cyclic Galois of degree ϕ(p^f)/ϕ(p^e) (=p^(f−e) when e>0), as asserted.
- e>0 (and e>=2 if p=2): choose generator σ:ζ_(p^f) -> ζ_(p^f)^(1+p^e).
- e=0 (so p>2): choose generator σ:ζ_(p^f) -> ζ_(p^f)^ℓ, ℓ ∈ (Z/p^f Z)^×.
[note: for e=0 the paper assumes Gal(L/K) is the whole cyclotomic group, which need not follow from the order of µ_(p^f)(K) for arbitrary K; the printed degree and generator are preserved.]
- Cyclic periodicity: H^i(L/K,µ_(p^f)) ≅ Hhat^(−1) for positive odd i, ≅ Hhat^0 for positive even i. Put Δ(x)=σ(x)/x.
(3.3.1.a) Hhat^(−1)(L/K,µ_(p^f))=ker(N_(L/K)|µ_(p^f))/Δ(µ_(p^f)).
(3.3.1.b) Hhat^0(L/K,µ_(p^f))=ker(Δ|µ_(p^f))/N_(L/K)(µ_(p^f)).
- Claim both ker N and Δ(µ_(p^f)) equal µ_(p^(f−e)).
- e=0: N_(L/K)(x) ∈ µ_(p^f)(K)=µ_(p^e)(K)={1} for all x ∈ µ_(p^f) => ker N=µ_(p^f). Also Δ(x)=x^(ℓ−1) automorphism since ℓ−1 ∈ (Z/p^f Z)^× (ℓ not ≡1 mod p, being generator of (Z/p^f Z)^× and thus of (Z/pZ)^× for f>0) => Δ(µ_(p^f))=µ_(p^f).
- e>0: x ∈ µ_(p^f),
(3.1) N_(L/K)(x)=prod_(τ∈Gal(L/K)) τ(x)=prod_(j∈Z/p^(f−e)Z) σ^j(x)=prod_(j∈Z/p^(f−e)Z) x^(1+j p^e)=x^(p^(f−e)+(p^(f−e)−1)p^f/2).
[note: σ^j is not in general exponentiation by 1+j p^e; the product may enumerate the same automorphisms but the termwise equality is as printed.]
- p odd, e>0: (p^(f−e)−1)p^f/2 ≡0 (mod p^f) => N_(L/K)(x)=x^(p^(f−e)) => ker N=µ_(p^(f−e)).
[p. 19]
- p=2, e>=2:
(3.3.1.c) 2^(f−e)+(2^(f−e)−1)2^f/2=2^(f−e)(1+2^(f−1)−2^(e−1)).
- Thus N_(L/K)(x)=x^(2^(f−e)(1+2^(f−1)−2^(e−1))); factor 1+2^(f−1)−2^(e−1) odd => x ∈ ker N iff x^(2^(f−e))=1 => ker N=µ_(2^(f−e)).
- e>0: Δ(µ_(p^f))={σ(x)/x:x ∈ µ_(p^f)}={x^(p^e):x ∈ µ_(p^f)}=µ_(p^(f−e)).
- Both cases => Hhat^(−1)=1 by (3.3.1.a).
- ker Δ={x ∈ µ_(p^f):σ(x)=x}=µ_(p^f)(K)=µ_(p^e).
- e=0: N_(L/K)(x)=1 for all x. e>0,p=2: (3.1), odd factor (3.3.1.c) => N_(L/K)(µ_(p^f))=µ_(p^e). e>0,p>2: N_(L/K)(x)=x^(p^(f−e)) => same image.
- Hence Hhat^0=1 by (3.3.1.b) => H^i=1 for all i>0.

[p. 19] Proposition 3.3.3 (statement in Results).
- n=prod_(i=1..k) p_i^(f_i) for distinct primes p_i, f_i ∈ N; m=prod_(i=1..k)p_i^(e_i), 0<=e_i<=f_i; L:=K(ζ_n).
- By Corollary 3.2.2 and inflation-restriction, ker φ ≅ H^1(L/K,µ_n). (Source says φ is identified with the kernel of the restriction map H^1(K,µ_n) -> H^1(L,µ_n).)
- µ_n=direct_sum_(i=1..k) µ_(p_i^(f_i)) =>
(3.3.3.a) H^1(L/K,µ_n) ≅ direct_sum_(i=1..k) H^1(L/K,µ_(p_i^(f_i))).
- Thus φ injective iff all H^1(L/K,µ_(p_i^(f_i))) trivial.
- Fix i ∈ {1,...,k}. Write m=p_i^(e_i)s, n=p_i^(f_i)r with r,s ∈ N coprime to p. E:=K(ζ_(p_i^(f_i))), N:=Gal(L/E) normal in G:=Gal(L/K).
[p. 20]
- Low-degree spectral sequence:
(3.3.3.b) 1 -> H^1(E/K,µ_(p_i^(f_i))^N) --Inf--> H^1(L/K,µ_(p_i^(f_i))) --Res--> H^1(L/E,µ_(p_i^(f_i)))^(G/N) -> H^2(E/K,µ_(p_i^(f_i))^N).
- H^1(E/K,µ_(p_i^(f_i)))=H^2(E/K,µ_(p_i^(f_i)))=1 <= Lemma 3.3.1; when p_i=2 and 4|n, i ∈ K forces e_i>=2 (the source invokes Lemma 3.3.1 also for the other cases).
- Restriction gives isomorphism
(3.3.3.c) H^1(L/K,µ_(p_i^(f_i))) ≅ H^1(L/E,µ_(p_i^(f_i)))^(G/N)
=Hom(Gal(L/E),µ_(p_i^(f_i)))^(G/N)=Hom(Gal(L/E),µ_(p_i^(f_i))(K)).
- Since f_i>0, paper states trivial iff µ_(p_i)(K)=1 or p_i ∤ [L:E]; latter holds when p_j not ≡1 (mod p_i) for every j!=i, since L=E(ζ_s) has E-degree dividing ϕ(s).
[note: s denotes the prime-to-p_i part of m in the preceding paragraph, whereas r is the prime-to-p_i part of n; the source prints L=E(ζ_s). The group of roots of unity of order p_i and the extension degree alone do not generally give the claimed iff without controlling Gal(L/E); in the cyclotomic setting Gal(L/E) is abelian.]
- Apply to every i => injectivity under the stated condition.
- Consequences stated: K has real embedding and n odd => affirmative, since µ_p(K)=1 for all primes p|n; also affirmative if n power of 2 or if n odd with q not ≡1 (mod p) for all distinct prime factors p,q of n.
[note: unqualified power-of-2 consequence conflicts with counterexamples in §1.1 and §3.4; Proposition 3.3.3 has extra hypotheses.]
- Injectivity fails whenever both µ_p ⊂ K and p | [K(ζ_n):K(ζ_(p^ord_p(n)))] for any prime p|n (as stated).
- Hence a different approach needed in that case; Proposition 3.3.3 yields Case (2) of Theorem 3.1.4.

### 3.4 Disjointness from Cyclotomic Fields

[p. 20] Throughout §3.4 assume K ∩ Q(ζ_n)=Q. If 8|n and 2-power cyclotomic extensions noncyclic over K, lifting approach fails; [3] answers Question 1.1.4 in this setting.
[p. 21]
- When n even, uniqueness of quadratic subextension of K(α)/K suffices for affirmative answer. Unique when ord_2(n)=1 by degree considerations, or when −a is not a square in K (asserted).
[omitted: proof of uniqueness for −a not square and proof that uniqueness suffices not supplied, p. 21.]

[p. 21] Lemma 3.4.1 (statement in Results).
- −a square and a not square (n even and X^n−a irreducible) => −1 not square. Write −a=h^2, h ∈ K^×.
- X^n−a=(X^(n/4))^4+h^2 irreducible => neither 2h nor −2h square in K by Theorem 3.1.2.
- (α^(n/4))^4=−h^2 => (α^(n/4))^2=±ih.
- Since ∓i=2/(1±i)^2,
(3.4.1.a) α^(n/4)=±sqrt(2h)/(1±i) for some pair of signs.
- K(i,sqrt(2h))=K(α^(n/4)), quartic over K.
- Neither −1 nor 2h square => K(i)/K and K(sqrt(2h))/K quadratic; compositum quartic => distinct.

[p. 21] Remark 3.4.2. Obstruction in [3] from distinct quadratic subextensions of K(α)/K resembles obstruction to Grunwald–Wang local-global principle (Theorem 2.2.2) from distinct quadratic subextensions of K(ζ_n)/K when K(ζ_(2^e))/K is noncyclic, 2^e the 2-part of n and 8|n. If both −a and −b squares, group-theoretic analysis of subextensions via Galois closures can sometimes salvage affirmative answer, but two classes give negative answers.

[p. 21] Example 3.4.3. Suppose 8|n, h ∈ K^× is not a p-th power in K for any odd prime p|n and all of ±h, ±2h are not squares in K. Set g:=2^(n/4)h, a:=−h^2, b:=−g^2=2^(n/2)a.
- K ∩ Q(ζ_8)=Q and Q(ζ_8) contains Q(i), Q(sqrt(2)), Q(sqrt(−2)) => −1,±2 not squares in K.
- ±g and ±2g are not squares in K either.
[p. 22]
- X^n−a and X^n−b irreducible over K <= Theorem 3.1.2.
- α^(n/2) square root of −h^2=α^n => i∈K(α).
- β=(1+i)α => β^n=2^(n/2)α^n=b, K(α)=K(β).
- b^j/a not an n-th power in K for any j coprime to n [3, Example 2.3].
- K=Q example: X^8+h^2 and X^8+16h^2 for any odd squarefree integer h.
[note: “any odd squarefree integer” includes h=±1 under the usual convention, contrary to the nonsquare assumptions on ±h; literal example retained.]
[omitted: proof of failure of b^j/a to be an n-th power referred to [3, Example 2.3], not supplied, p. 22.]

[p. 22] Example 3.4.4. Suppose 16|n, h ∈ K^× is not a p-th power in K for any odd prime p|n. Set g:=2^(n/8)h, a:=−h^4, b:=−g^4=2^(n/2)a, e=ord_2(n)>=4.
- If both ±h are not 2^(e−3)-th powers in K, both are at most 2^(e−4)-th powers in K.
- Let f,f' be maximal integers such that h ∈ K^(2^f) and h ∈ K^(2^(f')) (as printed). Then h=s^(2^f), −h=(s')^(2^(f')) for nonsquares s,s' ∈ K^×.
[note: the second membership is printed h, while the subsequent identity uses −h.]
- If f>0, h=(−s)^(2^f) => −s not square in K by maximality of f.
- If f'>0, h=−(s')^(2^(f')), with ±s' both nonsquares in K by same argument.
- If f=f'=0, −s=s' not square in K.
- Thus h=±s^(2^f) for a sign, s ∈ K^× and integer 0<=f<=e−4, with ±s both nonsquares in K. In this case make additional assumption that neither of ±2s is a square in K.
- Since ±2 not squares in K, h^4 and g^4 cannot be written h^4=4k^4 or g^4=4ℓ^4, k,ℓ ∈ K^×.
- X^n−a and X^n−b irreducible over K <= Theorem 3.1.2.
- α^(n/2)=±ih^2 => i∈K(α).
- β=(1+i)α => β^n=2^(n/2)α^n=b, K(α)=K(β).
- b^j/a not an n-th power in K for any j coprime to n [3, Example 2.4].
- K=Q example: X^16+h^4 and X^16+256h^4 for any odd squarefree integer h.
[omitted: proof of failure of b^j/a to be an n-th power referred to [3, Example 2.4], not supplied, p. 22.]

[p. 22] Theorem 3.4.5 (statement in Results).
- Induction on ord_2(n), avoiding Examples 3.4.3 and 3.4.4.
- E.g. if ord_2(n)>=4 and a=−h^2 with one of ±h square in K (avoiding Example 3.4.3), the subextensions of K(α)/K of degree divisible by 8 are precisely K(α^m) for m|n with 8|n/m.
- These subextensions uniquely determined by degree over K => induction using n/2 and K(α^2)/K, with care to avoid Example 3.4.4.
[omitted: full induction, proof of the subextension classification, and all other cases of exhaustiveness; thesis supplies only the above sketch and cites the unpublished note [3], p. 22.]

## Computations

[p. 6–8, 10, 21–22] No computer search, algorithmic experiment, computational range or running time reported. Explicit examples only: a=16,n=8 over Q and Q(sqrt(7)); no cyclic degree-8 extension of Q with the unramified degree-8 completion at 2; isomorphic radicals X^8+1 and X^8+16, X^16+1 and X^16+256; parametric families X^8+h^2 and X^8+16h^2, X^16+h^4 and X^16+256h^4 for odd squarefree h (as qualified above).

## Remarks

[p. 16] Remark 3.1.5: generalize to characteristic not dividing n. Remark 3.1.6: seek a condition for n∈8Z with K ∩ Q(ζ_n)!=Q analogous to Case (2a) for odd n.
[p. 20] Where µ_p ⊂ K and p divides the cyclotomic relative degree in §3.3, injectivity fails; a different method is needed.
[p. 21–22] Remark 3.4.2 and Theorem 3.4.5: investigate quadratic subextensions and Galois closures; even when both −a and −b are squares, two specific exceptional families must be excluded from an affirmative result under K ∩ Q(ζ_n)=Q. The full classification proof is external, not reproduced by the thesis.

## Cites

[p. 23–24] Original numbering, references used by mathematical statements or arguments:
- [1] Artin and Tate 1968: class field theory, Ch. X Thms. 5 and 1 (character and powers versions of Grunwald–Wang).
- [2] Cassels and Fröhlich 2010: Ch. V Prop. 3, Hilbert's Theorem 90.
- [3] Conrad 2011 (unpublished note): classification under K ∩ Q(ζ_n)=Q, quadratic subextensions, counterexamples (Examples 2.3–2.4 of note).
- [4] Delanoy 2017 (version 2017-04-13, question posed in 2014): isomorphism problem for two radical extensions.
- [5] Grunwald 1933: original false existence claim and deduction of Hasse's theorem.
- [6] Hasse 1950: corrected existence theorem, implies Hasse's existence theorem.
- [7] Hilbert 1894/95: Theorem 90, cited for the result's naming.
- [8] Lang 2005: Ch. VI Thm. 9.1, irreducibility criterion for X^n−a.
- [9] Luedtke 2013: Ch. 6, equality of the obstruction kernels.
- [10] Roquette 2006: pp. 27–28, Hasse's existence theorem and deduction from Grunwald's claim.
- [11] Wang 1948: counterexample to Grunwald's theorem.
- [12] Wang 1950: corrected theorem and connection to local-global powers.
- [13] Whaples 1942: nonanalytic proof of the original false claim.
