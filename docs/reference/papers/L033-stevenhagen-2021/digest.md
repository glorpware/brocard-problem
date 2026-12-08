L033 | pp 1-27 of 27 | done

# Rédei reciprocity, governing fields, and negative Pell

## Results

[p. 1] §1. Domain of the trilinear Rédei symbol. For a,b,c in Q*/Q*^2 require

(1) (a,b)_p = (a,c)_p = (b,c)_p = 1 for every prime p, including inf.

(2) gcd(Δ(a),Δ(b),Δ(c)) = 1.

Δ(a) is the discriminant of Q(sqrt(a)); Δ(1)=1.

[p. 2] **Theorem 1.1.** For a,b,c in Q*/Q*^2 satisfying (1),(2), the symbol [a,b,c] is linear in each argument and satisfies [a,b,c]=[b,a,c]=[a,c,b]. Values may be taken in {±1} or additively in F_2.

[p. 3] **Theorem 2.1.** r_2=t-1, where t is the number of prime divisors of D.

[p. 5] **Theorem 3.1.** The 4-rank of C equals r_4=r_2-rank_(F_2) R_4.

[p. 7] **Conjecture 3.2.** The set D^- of discriminants of quadratic fields with fundamental unit of norm -1 has natural density sum_(e>=0) P(e)/(2^(e+1)-1)=1-α≈.580577559 inside the set D of discriminants of quadratic fields containing elements of norm -1. Here P(e)=α prod_(j=1..e)(2^j-1)^(-1), e>=0, α as in (21). The conjecture concerns relative natural density in D, not in all discriminants.

[p. 7] **Theorem 4.1.** The 8-rank of C equals r_8=r_4-rank_(F_2) R_8.

[p. 19] **Theorem 7.9.** For a,b,c in Q*/Q*^2 satisfying (1),(2), the symbol (44) is well-defined, linear in each argument, and satisfies [a,b,c]=[b,a,c]=[a,c,b] in F_2.

[p. 24] **Theorem 9.1.** A governing field Ω_(8,d) for the 8-rank of C(dp) exists, and one can take for it the maximal exponent 2 extension of Ω_(4,d) unramified outside 2d. Here d is a fixed squarefree integer, p a variable prime.

[p. 25] **Theorem 10.1.** Let D=d_1 d_2 be a decomposition of the second kind for D in D, and K ⊂ F_(d_1,d_2) a corresponding unramified extension as in Lemma 4.2(1). Then F_(d_1,d_2) is totally real iff [d_1,d_2,-1]=(d_1/d_2)_4+(d_2/d_1)_4=0 in F_2.

## Notation

[p. 1] Q* = nonzero rationals; Q*^2 = rational squares. Squareclasses represented by unique squarefree integers (including sign); (a,b)_p = quadratic Hilbert symbol. In §5, Q denotes an arbitrary field of characteristic !=2, G_Q its absolute Galois group. F_2 is identified with {±1} by 0 ↔ +1, 1 ↔ -1; sums in F_2 correspond to products of signs. Ordinary Legendre/Kronecker symbols written (a/p); biquadratic symbols (c/a)_4 defined in (38).

[p. 3] d!=1 squarefree, K=Q(sqrt(d)), D in {d,4d} its discriminant, O_K its integers, I fractional ideals, P^+ principal ideals with a generator of positive norm. C=Cl_K^+=I/P^+ (narrow class group), Cl_K ordinary class group; F_inf=[(sqrt(d))]. ε_d fundamental unit for real K. C[2^k] = elements annihilated by 2^k; C[2^inf] all 2-power torsion; r_(2^k)=dim_(F_2)(C[2^k]/C[2^(k-1)])=dim_(F_2)(2^(k-1)C/2^k C) for k>=1. These ranks are nonincreasing and eventually zero.

[p. 4] H narrow Hilbert class field, C=Gal(H/K) by Artin isomorphism; H_2 genus field (maximal subfield of H abelian over Q), H_4 narrow 4-Hilbert class field, C_hat=Hom(C,Q/Z). p_i^* signed prime discriminants, p_i their underlying primes, fraktur p_i ramified prime ideals above them. χ_d Dirichlet/genus characters, ψ quartic characters; character values additive in Q/Z, with (1/2)Z/Z identified with F_2. Art(ideal, extension) denotes Artin symbol; primes of number fields indicated by fraktur symbols 𝔭, 𝔪, 𝔠.

[p. 5] α:F_2^t -> C[2] (12), A_D nonzero generator of its kernel; γ:C/2C -> F_2^t (13); φ_4, R_4 (15); φ_8, R_8 (22). α is also used for the density constant (21), distinguished by context.

[p. 6] D (calligraphic in source) = discriminants of quadratic fields containing elements of norm -1; D^- subset having fundamental unit of norm -1; D(e) subset of D with r_4=e; D^-(e)=D^-∩D(e). P_n(e), P(e) random symmetric-matrix corank probabilities. Ordinary D without set context denotes a field discriminant.

[p. 9] E biquadratic intermediate field (quadratic when a=b); F cyclic quartic over K, dihedral of degree 8 over Q for distinct nontrivial squareclasses a,b. Prime on β,γ denotes quadratic conjugation. D_4 dihedral group of order 8. F_t quadratic twist; T_(a,b) allowable twisting subgroup (43); K_a=Q(sqrt(a)); Δ(a) discriminant, t_(Δ(a)) its discriminantal 2-part (5). In local computations O is the integer ring of K_a, ord_𝔭 normalized valuation, e_(𝔭/p) ramification index. F_(a,b) a minimally ramified F (Definition 7.6); [a,b,c]_(F,p) local symbol (45)–(48).

## Proofs

[p. 1] §1. Introduction.

- (1),(2) give the domain; include p=inf in products over p|c, with inf|c meaning c<0. The defining cyclic quartic field is symmetric in a,b; exchange of b,c requires quadratic reciprocity over Q(sqrt(a)). Minimal dyadic ramification is essential (Definitions 7.5–7.6).
- Theorem 1.1: statement in Results; proof in §8.
- Negative Pell problem studied in §3 and §10:

(3) x^2-d y^2=-1, x,y in Z.

[p. 3] §2. The 2-rank.

(4) 0 -> <F_inf> -> C -> Cl_K -> 0.

- F_inf is trivial for imaginary K or real K with N(ε_d)=-1. For real K with N(ε_d)=1, it has order 2, so #C=2#Cl_K.
- Factor D into signed prime discriminants:

(5) D=prod_(i=1..t) p_i^*=t_D prod_(p|D, p odd) p^*, p^*=(-1)^((p-1)/2)p≡1 (mod 4), t_D in {1,-4,±8}.

- For even D the paper denotes t_D by 2^*. For 𝔭_i|p_i, 𝔭_i^2=(p_i), hence [𝔭_i] in C[2].

**Theorem 2.1.** r_2=t-1, with t the number of prime divisors of D.

Proof 1 (ambiguous ideal classes) [p. 4]:
- Gal(K/Q)=<σ>; norm N=1+σ annihilates C => σ acts by inversion.
- C[2]=C[σ-1] generated by t classes [𝔭_i], subject to exactly one relation <= Galois cohomology (as invoked in paper).
- dim C[2]=t-1.

Proof 2 (genus characters):
- C=Gal(H/K) by Artin; Gal(H/Q)≅C⋊<σ> <= split surjection to Gal(K/Q), σ acting by inversion.
- Maximal abelian quotient:

(6) Gal(H_2/Q)=Gal(H/Q)^ab=C/2C × <σ>.

(7) H_2=Q(sqrt(p_i^*): i=1,...,t).

- t independent square roots in (7) => Gal(H_2/Q) has dimension t, with C/2C=Gal(H_2/K) of dimension t-1.
- Basis of quadratic characters:

(8) χ_(p_i^*): Gal(H_2/Q) -> Gal(Q(sqrt(p_i^*))/Q)≅F_2.

- For subset S⊂{1,...,t}, d_1=prod_(i in S)p_i^*, χ_(d_1)=sum_(i in S)χ_(p_i^*); restrict to C/2C to get element of

(9) C_hat=Hom(C,Q/Z).

- χ_(d_1)=χ_(d_2) on C, where d_2=D/d_1. A discriminantal decomposition is an unordered pair of quadratic discriminants satisfying

(10) D=d_1 d_2.

(11) E=K(sqrt(d_1))=Q(sqrt(d_1),sqrt(d_2))=K(sqrt(d_2)).

- (10) represents genus character χ_(d_1)=χ_(d_2) in C_hat[2] and corresponding finitely unramified quadratic extension (11) in H.

[p. 5] §3. The 4-rank and negative Pell.

(12) α:F_2^t -> C[2], e_j ↦ [𝔭_j], surjective.

- ker α=F_2 A_D; unique nontrivial relation between classes of ramifying primes determines whether F_inf is trivial, hence whether N(ε_d)=-1 when D>0.

(13) γ:C/2C=Gal(H_2/K) -> Gal(H_2/Q)=F_2^t, injective.

- Coordinate i of γ(𝔞) is action of Art(𝔞,H/K) on sqrt(p_i^*); product sqrt(p_i^*)=sqrt(D) fixed => image sum-zero hyperplane. Dually C_hat[2] generated by χ_(p_i^*) subject to single relation

(14) χ_D=sum_(i=1..t)χ_(p_i^*)=0 on C.

- χ_D on Gal(H_2/Q) has kernel C/2C. Unlike A_D, this relation is uniform in D.
- φ_4:C[2]->C/2C; ker φ_4=C[2]∩2C of dimension r_4.

(15) R_4:F_2^t --α--> C[2] --φ_4--> C/2C --γ--> Gal(H_2/Q)=F_2^t.

**Theorem 3.1.** r_4=r_2-rank_(F_2) R_4.

- 1+r_4=1+dim ker φ_4=dim ker R_4=t-rank R_4 <= α surjective with 1-dimensional kernel, γ injective.
- Substitute r_2=t-1.

- R_4=(ε_ij)_(i,j=1..t); for i!=j its entries are action of Art(𝔭_j,H/K) on sqrt(p_i^*):

(16) ε_ij=χ_(p_i^*)([𝔭_j])=(p_i^*/p_j) in F_2 (Kronecker if p_j=2).

- ε_jj=sum_(i!=j)ε_ij since columns sum to 0; rows as vectors add to 0.

[p. 6] Negative Pell and the density model.

(17) x^2-d y^2=-1.

- For real K, N(ε_d)=-1 iff (17) solvable in integers x,y. Smallest solution from continued fraction of sqrt(d) (odd period required) or unit-finding algorithms [9].
- d=D≡5 (mod 8): if ε_d lies in O_K=Z[(1+sqrt(d))/2] but not Z[sqrt(d)], the smallest integer solution corresponds to ε_d^3; conjecturally this happens for fraction 2/3 of squarefree D≡5 (mod 8) [22].
- Rational solvability equivalent to K having an element of norm -1, i.e.

(18) (d,-1)_p=(D,-1)_p=1 for all p<=inf.

- Equivalent to d (or D) positive with no prime factors 3 mod 4. D is thin: # {D<X in D} ~ c X/sqrt(log X), explicit c≈.348>0 [17, Satz 3].
- For D in D, t_D in {1,8}, p_i^*=p_i by (5); (7) yields

(19) D in D <=> H_2 totally real.

(20) D in D^- <=> H totally real.

- (20) <= (4): total reality of normal H equivalent to F_inf acting trivially on H.
- For D in D, F_inf=α((1)_(i=1..t)) in C[2]∩2C. V=α^(-1)(C[2]∩2C), dimension r_4+1, contains all-ones vector; α|_V onto, kernel F_2 A_D.
- D in D^- iff A_D=all-ones. Numerical evidence [2] suggests A_D random nonzero in V => conditional probability (2^(r_4+1)-1)^(-1).
- D(e) consists of fields with corank R_4=e+1 <= Theorem 3.1; quadratic reciprocity + (16) gives symmetric R_4 with rows and columns summing to zero.
- Its (1,1)-minor determines R_4 and is modeled as a random symmetric (t-1)×(t-1) matrix. Average t grows as loglog D.

[p. 7]
- P_n(e) fraction of the binom(n+1,2) symmetric n×n matrices over F_2 with corank e; P(e)=lim_(n->inf)P_n(e).
  [note: the source says binom(n+1,2) matrices, not 2^binom(n+1,2).]

(21) α=prod_(j odd)(1-2^(-j))=prod_(j=1..inf)(1+2^(-j))^(-1)≈.419422441.

- P(0)=α, P(e)=α prod_(j=1..e)(2^j-1)^(-1), e>=0.
- Predicted density of D^-(e) in D(e) = 1/(2^(e+1)-1) for every nonnegative integer e.

**Conjecture 3.2.** The set D^- of discriminants of quadratic fields with fundamental unit of norm -1 has natural density sum_(e=0..inf)P(e)/(2^(e+1)-1)=1-α≈.580577559 inside the set D of discriminants of quadratic fields containing elements of norm -1.

- [6] proves D(e) has density P(e) in D.
- For e=0, H is normal and of odd degree over totally real H_2 => H totally real => D(0)⊂D^-.
- Thus α is a lower bound for lower density of D^- in D; improvement requires controlling H for e>=1.

[p. 7] §4. The 8-rank.

- φ_8:C[2]∩2C -> 2C/4C between vector spaces of dimension r_4. ker φ_8 dimension r_8; 2C/4C=Gal(H_4/H_2).

(22) R_8:ker R_4 --α--> C[2]∩2C --φ_8--> 2C/4C=Gal(H_4/H_2)≅F_2^(r_4).

- Domain ker R_4 has dimension r_4+1; no canonical basis of target.

**Theorem 4.1.** r_8=r_4-rank_(F_2) R_8.

- r_8=dim ker φ_8=codim im φ_8 in 2C/4C; im R_8=im φ_8 <= restriction of α surjective.
- Explicit construction of H_4/H_2 via r_4 independent cyclic quartic extensions K⊂F in H [14]; Gal(F/Q) dihedral of order 8, E=F∩H_2=Q(sqrt(d_1),sqrt(d_2)).
- D=d_1d_2 is of the second kind when E arises as F∩H_2 this way: χ=2ψ for quartic character ψ of C defining F.

[p. 8] **Lemma 4.2.** For a quadratic character χ in C_hat[2] defining E=Q(sqrt(d_1),sqrt(d_2)) as in (10),(11), χ in 2C_hat iff each of the following holds:
1. There exists cyclic quartic extension K⊂F inside H containing E.
2. χ_(d_1)∘R_4=χ_(d_2)∘R_4 is the zero map.
3. All ramified primes of K split completely in K⊂E.
4. For i=1,2 and prime p|d_i, ( (D/d_i)/p )=1.

- χ=2ψ iff χ vanishes on C[2] <= finite abelian group duality.
- C[2] generated by classes of ramifying primes 𝔭|D=d_1d_2 (12) => (1) iff (2) iff (3) <= Artin and (15).
- Each 𝔭 divides exactly one d_i; for 𝔭|p|d_1, split in E=K(sqrt(d_2)) iff (d_2/p)=1 (Kronecker if p=2); symmetric for d_2 => (4).

**Remark 4.3.** χ=2ψ determines ψ in C_hat[4]/C_hat[2]; E⊂F determined only up to twisting by an unramified quadratic character. The extension H_2⊂H_2 F, not E⊂F, is unique.

- Basis of ker R_4 (dimension r_4+1) maps via α to [𝔪_j] in C[2]∩2C, j=1,...,r_4+1. These span subject to relation A_D; Art(𝔪_j,H/K) trivial on H_2.
- Choose ψ_i (i=1,...,r_4) spanning C_hat[4]/C_hat[2] and corresponding K⊂F_(4,i). χ_i=2ψ_i come from vectors in F_2^t spanning ker R_4^T together with all-ones vector <= Lemma 4.2(2).
- H_2F_(4,i) span H_4 over H_2. R_8 matrix r_4×(r_4+1) with

(23) η_ij=ψ_i([𝔪_j])=Art(𝔪_j,H_2F_(4,i)/K) in Gal(H_2F_(4,i)/H_2)=F_2.

- Knowing A_D permits deletion of redundant column => r_4×r_4 matrix for φ_8.

[p. 9] **Definition 4.4.** Let D=d_1d_2 be a decomposition of the second kind, K⊂F corresponding as in Lemma 4.2(1), and m|D the squarefree norm of an integral ideal 𝔪 in K with [𝔪] in C[2]∩2C. Then
(4.a) [d_1,d_2,m]=Art(𝔪,H_2F/K) in Gal(H_2F/H_2)=F_2.
- 𝔪 is a product of distinct ramified primes, determined by norm m; class of ψ modulo quadratic characters determined by E. Thus (4.a) describes entries (23); additive convention for matrix, multiplicative convention for local quadratic symbols.

[p. 9] §5. Computing Rédei symbols.

**Lemma 5.1.** Let Q have characteristic !=2, Q⊂Q(sqrt(a)) quadratic. For nonsquare β in Q(sqrt(a))* of norm Nβ=b in Q*, let F be the normal closure of the quartic extension Q(sqrt(a),sqrt(β))/Q. Then:
1. If squareclass b not in {1,a}⊂Q*/Q*^2, F quadratic over Q(sqrt(a),sqrt(b)), cyclic of degree 4 over Q(sqrt(ab)), dihedral of degree 8 over Q.
2. If squareclass b=a, F quadratic over Q(sqrt(a)) and cyclic of degree 4 over Q.
3. If squareclass b=1, F quadratic over Q(sqrt(a)) and noncyclic abelian of degree 4 over Q.
Conversely every F with properties (1), (2) or (3) arises from some β in Q(sqrt(a)) of norm b.
- Proof: basic Galois theory (paper supplies no further steps).

**Corollary 5.2.** Let a,b in Q* and E=Q(sqrt(a),sqrt(b)) be as in Lemma 5.1(1). A quadratic extension E⊂F is cyclic over Q(sqrt(ab)) and dihedral of degree 8 over Q iff there exists nonzero solution (x,y,z) in Q^3 to x^2-a y^2-b z^2=0 such that β=x+y sqrt(a) in Q(sqrt(a)), α=2(x+z sqrt(b)) in Q(sqrt(b)), ββ' in b Q*^2, αα' in a Q*^2, and F=E(sqrt(β))=E(sqrt(α)). Given F=E(sqrt(β)), any other quadratic extension of E dihedral over Q is F_t=E(sqrt(tβ)) for unique t in Q*/<a,b,Q*^2>.

[p. 10] Proof:
- Write β=x+y sqrt(a) in Lemma 5.1(1); F=Q(sqrt(a),sqrt(β),sqrt(β'))=E(sqrt(β)).
- Also contains square root of nonsquare α:

(24) (sqrt(β)+sqrt(β'))^2=(sqrt(x+y sqrt(a))+sqrt(x-y sqrt(a)))^2=2(x+z sqrt(b))=α in Q(sqrt(b))*.

- Hence F is also the normal closure of Q(sqrt(b),sqrt(α)).
- Center Z(D_4)=F_2; D_4/Z(D_4)=F_2×F_2. Extending Q⊂E to D_4 extension means lifting G_Q -> F_2×F_2 to f:G_Q->D_4.
- Any other lift f_t=χ_t f for quadratic character χ_t:G_Q->Z(D_4)=F_2 corresponding to Q(sqrt(t)).
- Field F_t=E(sqrt(tβ)); unique t modulo E*^2∩Q*=<a,b,Q*^2>.

**Corollary 5.3.** For E=Q(sqrt(a)) as in Lemma 5.1, a quadratic extension E⊂F is cyclic over Q iff there is nonzero solution (x,y,z) in Q^3 to x^2-a y^2-a z^2=0 with F=E(sqrt(α)), α=x+y sqrt(a) in Q(sqrt(a)), αα' in a Q*^2. Given one F, every other such extension is F_t=E(sqrt(tα)) for unique t in Q*/<a,Q*^2>.
- Proof analogous to dihedral case.

**Remark 5.4.** D_4 of order 8 is the Heisenberg group U_3(F_2) of upper triangular 3×3 matrices; extending Q⊂Q(sqrt(a),sqrt(b)) to D_4-extension is an embedding problem treatable by Massey symbols [12]. Basic Galois theory suffices here.

- For second-kind D=d_1d_2 apply Corollary 5.2 with (a,b)=(d_1,d_2):

(25) F=F(x,y,z)=E(sqrt(δ_2))=E(sqrt(δ_1)).

- δ_2=x+y sqrt(d_1) in Q(sqrt(d_1))*, δ_1=2(x+y sqrt(d_1)) in Q(sqrt(d_1))* (as printed).
  [note: δ_1 as printed on p. 10 differs from the expression 2(x+z sqrt(d_2)) given by (24).]

(26) x^2-d_1 y^2-d_2 z^2=0.

[p. 11]
- Scaling (x,y,z) by t in Q* twists F, allowing K⊂F unramified. Primitive integral solution yields unramified extension at all odd primes; some t in {±1,±2} removes dyadic ramification (Corollary 7.4).

**Example 5.5.** K=Q(sqrt(-205)), D=-4·5·41=-820, t=3,r_2=2.
- R_4=[[1,0,0],[1,0,0],[0,0,0]], columns for 𝔭_2,𝔭_5,𝔭_41, rows for sqrt(-4),sqrt(5),sqrt(41); H_2=Q(i,sqrt(5),sqrt(41)).
- r_4=1; [𝔭_5],[𝔭_41] span C[2]∩2C; unique second-kind decomposition -20·41.
- x^2+20y^2-41z^2=0, primitive solution (12,1,2), δ=12+2 sqrt(-5), Nδ=2^2·41; δ primitive outside 2, δ≡(1+sqrt(-5))^2 (mod 4).
- δ has unramified square root over E=Q(sqrt(-5),sqrt(41)); primitive ±6+sqrt(-5) give extensions ramified over 2.
- (17,2,3) gives δ_0=17+4 sqrt(-5), Nδ_0=3^2·41, δ_0≡1 (mod 4), unramified square root.
- δδ_0=164+82 sqrt(-5)=-[sqrt(41)(1-sqrt(-5))]^2 in -1·E*^2; E(sqrt(δ_0))=E(sqrt(tδ)), t=-1; H_4=H_2(sqrt(δ_0))=H_2(sqrt(δ)).
- (sqrt(-5·41))=𝔭_5 𝔭_41 trivial in C; either class generates C[2]∩2C. R_8=[-20,41,5]=[-20,41,41].
- δ,δ_0≡2 modulo every prime above 5 in H_2, quadratic nonresidue => 𝔭_5,𝔭_41 not totally split in H_4 => r_8=0, C[2^inf]≅Z/2Z×Z/4Z.
- D=-4·205 not of second kind but x^2+4y^2-205z^2=0 has infinitely many rational points, e.g. (3,7,1). None gives unramified quartic extension K⊂F(x,y,z).

[p. 12]
- Nontrivial rational solvability of (26) iff all finite Hilbert symbols (d_1,d_2)_p=1 (infinite one follows by product formula).
- At p∤D=d_1d_2 (including 2) symbol=1. For odd p|d_1, (d_1,d_2)_p=(d_2/p)=1, same as Lemma 4.2(4).
- If 2|d_1, then d_2≡1 (mod 4):

(27) (d_1,d_2)_2=(d_2/2)^ord_2(d_1)=1.

- For t_D=-4, d_2≡5 (mod 8), e.g. -820=-4·205, (27) holds but (d_2/2)=-1; Lemma 4.2(4) fails. Thus solvable conic need not give unramified F; leads to Definition 7.5.

[p. 12] §6. Discovering Rédei reciprocity.

- K=Q(sqrt(-p)), p odd prime. r_2=1 iff p≡1 (mod 4), D=-4p (otherwise C odd); r_4=1 iff (p/2)=(2/p)=1, i.e. p≡1 (mod 8). Assume latter.
- (sqrt(-p)) principal; nonprincipal 𝔭_2 generates C[2]=C[2]∩2C. R_8=[-4,p,2]. r_8=1 iff 𝔭_2 splits completely in H_4(-p).
- Solve x^2+4y^2-pz^2=0, z=1. π=x+2iy, Nπ=p; H_4(-p)=Q(i,sqrt(π),sqrt(conj(π))) over E=Q(i,sqrt(p)).
- 𝔭_2 splits into 4 primes in K⊂H_4(-p) iff (1+i) splits into 4 primes in Q(i)⊂H_4(-p).
- [-4,p,2] is Kronecker symbol (π/(1+i)) in Q(i), equal to ( (1+i)/p ) <= class field theory or quadratic reciprocity over Q(i); well-defined for p≡1 (mod 8).

(28) r_8=1 <=> p splits completely in Q(ζ_8,sqrt(1+i)).

- Q(ζ_8,sqrt(1+i))=Q(i,sqrt(2),sqrt(1+i)) dihedral over Q by Lemma 5.1(a,b)=(-1,2); exponent-2 abelian over Q(i), quadratic over Q(i,sqrt(2)), cyclic over Q(sqrt(-2)). Analogous structure of H_4(-p), with 2 replaced by p.
- Thus suggestive identity

(29) [-4,p,2]=[-4,2,p].

[p. 13]
- Right side not defined by Definition 4.4. Pass to squareclasses: [-1,p,2]=[-1,2,p]. Q(sqrt(-2))⊂E=Q(i,sqrt(2))⊂F=E(sqrt(1+i)) cyclic quartic, totally ramified over 2; primes p≡1 (mod 8) totally split in E, split or inert in E⊂F according to symbol.
- Swap -1,p by symmetry and ask whether equals [2,p,-1], Frobenius at inf in H_4(2p). For p≡1 (mod 8), H_4(2p) quadratic over real Q(sqrt(2),sqrt(p)), exponent-2 abelian over Q(sqrt(2)).
- H_4(2p) real iff conductor over Q(sqrt(2)) is p rather than p·inf. Ray class group (Z[sqrt(2)]/pZ[sqrt(2)])*/<-1,1+sqrt(2)> => total reality iff 1+sqrt(2) square modulo p.
- Equivalent to total splitting in Q(ζ_8,sqrt(1+sqrt(2)))=Q(ζ_8,sqrt(1+i)) by (24) for (a,b)=(-1,2),(x,y,z)=(1,1,1).

(30) [-1,p,2]=[-1,2,p]=[2,p,-1].

- With appropriate definition all permutations agree. Original [16] definition lacks [-1,2,p] and makes [p,2,-1] always trivial.

[p. 13] §7. Rédei symbols.

- Represent nontrivial a,b in Q*/Q*^2 by squarefree integers:

(31) Q(sqrt(ab))=K⊂E=Q(sqrt(a),sqrt(b)).

- (31) quadratic, Q⊂E unramified outside Δ(a),Δ(b). Pairwise condition (a,b)_p=1 for all primes equivalent to nonzero rational solution to

(32) x^2-a y^2-b z^2=0.

[p. 14]
- Corollaries 5.2,5.3 yield cyclic quartic

(33) K=Q(sqrt(ab))⊂F=F(x,y,z)=E(sqrt(β))=E(sqrt(α)), β=x+y sqrt(a), α=2(x+z sqrt(b)).

- Dihedral over Q if a!=b; cyclic over Q if a=b. Unique up to rational quadratic twists (choice of factor 2 in α asymmetric).

(34) F_t=F(tx,ty,tz)=E(sqrt(tβ))=E(sqrt(tα)).

- First a=b!=1 squarefree: K=Q, E=Q(sqrt(a)). Since (a,-a)_p=1, condition (a,a)_p=1 iff (a,-1)_p=1 all p => Δ(a) in D by (18).
- χ_a=sum_(p|a)χ_p, χ_2=χ_8 for Q(sqrt(2)). For odd p|a, p≡1 (mod 4); choose ψ_p order 4 mod p and ψ_2 order 4 on (Z/16Z)*.

(35) ψ_a=sum_(p|a)ψ_p.

- Quartic character of conductor a (8a if a even), 2ψ_a=χ_a; defines cyclic quartic F_(a,a) containing E.
- E⊂F ramified at all p|a, no others for (35). Choice of ψ_a up to addition of χ_p for p|a and χ_(-1) if a even; ψ_1 trivial.

(36) T_(a,a)⊂Q*/Q*^2 generated by squareclasses of odd p=p^*|a and, for even a, -1,2.

- Minimal F_(a,a) unique up to these twists. Require

(37) gcd(Δ(a),Δ(c))=1 and (a,a)_p=(a,c)_p=1 for every p.

[p. 15]
- χ_t(c)=0 for t in T_(a,a): for a even, gcd condition gives c≡1 (mod 4), Hilbert condition gives c≡1 (mod 8) => χ_2(c)=χ_(-1)(c)=0; for odd p|a, (a,c)_p=1 iff χ_p(c)=0.

(38) ψ_a(c)=(c/a)_4 in F_2.

(39) ψ_a(c)=Art(c,F_(a,a)/Q) in Gal(F_(a,a)/E)=F_2.

- Artin in cyclotomic Q(ζ_a) (Q(ζ_(8a)) if a even); independent of character choice. Extend to subgroup generated by c satisfying (37).

**Definition 7.1.** For a,c in Q*/Q*^2 satisfying (37), define [a,a,c]=ψ_a(c)=(c/a)_4 in F_2 by (38).

- Distinct squarefree a,b in Z\{1}; assume

(40) (a,b)_p=1 for all primes p.

- (31) ramifies only at primes 𝔭|gcd(Δ(a),Δ(b)), totally ramified in all cyclic quartic extensions K⊂F of (33). For odd p not dividing gcd, remove ramification by twist F_(p^*) when necessary.

**Proposition 7.2.** Let a,b in Z\{1} distinct squarefree, p odd prime with p∤Δ(b), K=Q(sqrt(ab))⊂F=E(sqrt(β)) as in (33).
1. If p|Δ(a), K⊂F is unramified over p.
2. If p∤Δ(a), exactly one of K⊂F and K⊂F_(p^*) is unramified over p.

- E=K(sqrt(b))=K_a(sqrt(b)) unramified over K and K_a at primes over p; K⊂F unramified over p iff K_a⊂F unramified.
- F=K_a(sqrt(β),sqrt(β')), ββ'=x^2-a y^2=bz^2. Odd p: unramified iff β,β' have even valuations at all 𝔭|p.
- ord_𝔭(ββ')=e_(𝔭/p) ord_p(bz^2)=2e_(𝔭/p)ord_p(z).

[p. 16]
- p|Δ(a): e=2, ord_𝔭(ββ')=2ord_𝔭(β)≡0 (mod 4) => (1).
- p∤Δ(a): e=1, ord_𝔭(β)≡ord_𝔭(β') (mod 2), ord_𝔭(p^*β)=ord_𝔭(β)+1 => (2).
- Twisting by p^* changes ramification only at p, so can remove all undesired odd ramification. At 2 twists ±1,±2 suffice as follows.

**Proposition 7.3.** Let a,b in Z\{1} distinct squarefree, b=Δ(b)≡1 (mod 4), K=Q(sqrt(ab))⊂F=E(sqrt(β)) as in (33).
1. If Δ(a) odd, Q⊂F_t unramified at 2 for unique t in {±1,±2}.
2. If Δ(a) even and Δ(b)≡1 (mod 8), K⊂F_t unramified over 2 for exactly two t in {±1,±2}.
3. If Δ(a) even and Δ(b)≡5 (mod 8), K⊂F_t ramified over 2 for all t in Q*, and Δ(a)≡4 (mod 8).

Proof:
- Consider K_a⊂F=K_a(sqrt(β),sqrt(β')). Up to squares β a 2-unit if Δ(a) even; if Δ(a) odd exactly one of β,2β is a 2-unit. Twist by 2 if needed. A 2-unit has unramified square root iff square mod 4.
- 2∤Δ(a): (O/4O)* order 4 or 12 as 2 split or inert, squares index 4. Kernel of surjective N:(O/4O)*->(Z/4Z)* generated by squares and -1. ββ'≡b≡1 (mod 4O) => β,β' in ker N, square for unique sign => (1).
- 2|Δ(a): (O/4O)*=(O/𝔭^4O)* order 8; squares order 2, index 4. O=Z[sqrt(a)], norm induces N:(O/4O)*->(Z/8Z)* with image of order 2 generated by 1-a mod 8 if a≡±2 (mod 8) even, by 5 mod 8 if a≡-1 (mod 4).
- a even: ker N noncyclic order 4 generated by -1 and squares. Since 5 mod 8 not in image, b≡1 (mod 8); β in ker N. Exactly one of F,F_(-1) and exactly one of F_2,F_(-2) unramified => (2).
- a≡-1 (mod 4), Δ(a)≡4 (mod 8):

(41) τ=(1+sqrt(a))^2/2=(1+a)/2+sqrt(a).

- τ≡sqrt(a) (mod 4O) for a≡-1 (mod 8), ≡2+sqrt(a) for a≡3 (mod 8); τ^2≡-1 (mod 4O), order 4 generates ker N.
- b≡1 (mod 8): β in ker N; twist 2 replaces β by β/τ up to squares and moves into ±1 mod 4O (squares); either both F,F_(-1) or both F_2,F_(-2) unramified => (2).

[p. 17]
- b≡5 (mod 8): neither twisting by -1 nor 2 moves β or β' into ker N => K_a⊂F and K⊂F_t ramified for all t in Q*, proving (3).
- Alternative (3): ramified prime over 2 in K inert in K⊂E, if unramified in K⊂F_t then over Q ramification index 2 and residue degree 4. Dihedral group of order 8 has no cyclic quotient of order 4 (paper's argument).
- Case (3) impossible for D=Δ(a)Δ(b) satisfying Lemma 4.2: if D even, 2 splits in one of Q(sqrt(a)),Q(sqrt(b)) by (4) of lemma.

**Corollary 7.4.** Let (x,y,z) be a primitive integral solution of (26) for D=d_1d_2 satisfying Lemma 4.2. There exists t in {±1,±2} with F_t=Q(sqrt(d_1),sqrt(d_2),sqrt(tx+ty sqrt(d_1))) unramified and cyclic of degree 4 over Q(sqrt(D)).
- For primitive solution and odd p, β=x+y sqrt(d_1), α=2(x+z sqrt(d_2)) not divisible by p, hence units at some primes above p in Q(β), Q(α); extension unramified outside 2.
- Twist t in {±1,±2} by Proposition 7.3(1),(2) to remove ramification at 2.

- In Proposition 7.3(3), a≡-1 (mod 4), b≡5 (mod 8), F⊗Q_2 dihedral degree 8 over Q_2, quadratic over

(42) E⊗Q_2=Q_2(sqrt(a),sqrt(b))=Q_2(i,sqrt(5)).

- Cyclic over Q_2(sqrt(-5)) if a≡-1 (mod 8); over Q_2(i) if a≡-5 (mod 8).
- Cannot avoid ramification in E⊗Q_2⊂F⊗Q_2; twist by 2 if needed, generator of Q_2*/<a,b,Q_2*^2>=Q_2*/<-1,5,Q_2*^2>≅Z/2Z.
- Twist replaces β by τβ via (41); make β trivial in (O/2O)*=<τ mod 2O>=<sqrt(a) mod 2O> of order 2. Change sign (does not change F⊗Q_2) to reach β≡1 (mod 𝔭^3) for 𝔭|2.
- β≡1 (mod 𝔭^4) would give unramified extension; β≡1 (mod 𝔭^3) ensures conductor 2 of local biquadratic extension over Q_2(sqrt(a)), minimal for ramified biquadratic extension.
- F⊗Q_2=Q_2(i,sqrt(5),sqrt(x)), x=1+2i for a≡-1 (mod 8), x=3+2 sqrt(-5) for a≡-5 (mod 8).

**Definition 7.5.** In ramified case Proposition 7.3(3), a≡-1 (mod 4), b≡5 (mod 8), K⊂F is 2-minimally ramified iff the local biquadratic extension Q_2(sqrt(a))⊂F⊗Q_2 has conductor 2.
- Equivalent to F=E(sqrt(β)) with β in 1+2O⊂K_a*. Twist t in {±1,±2} achieving this is unique up to sign.

**Definition 7.6.** For a,b in Q*/Q*^2\{1}, K⊂F of (33) from nonzero rational solution to (32) is minimally ramified over E if it is:
1. Unramified over all odd primes p∤gcd(Δ(a),Δ(b)).
2. Unramified over 2 when Δ(a)Δ(b) odd or one of Δ(a),Δ(b)≡1 (mod 8).
3. 2-minimally ramified when (Δ(a),Δ(b))≡(5,4) or (4,5) (mod 8).

[p. 18]
- a=b recovers unramified outside primes dividing a. Any F can be twisted to minimally ramified F_(a,b), not unique.
- Define finite twisting subgroup

(43) T_(a,b)⊂Q*/Q*^2,

generated by odd signed primes p^* in discriminantal factorizations (5) of Δ(a),Δ(b), together with -1 and 2 when both discriminants even, and unique nontrivial discriminantal 2-part t_(Δ(a)) or t_(Δ(b)) in {-4,±8} when exactly one even. Agrees with (36) for a=b.

**Lemma 7.7.** For a,b in Q*/Q*^2\{1} satisfying (40), there exists F=F(x,y,z) in (33) minimally ramified over E. For such F and t in Q*/Q*^2, K⊂F_t minimally ramified iff t in T_(a,b).

- Existence <= preceding constructions.
- Not both discriminants even: (8) identifies t in T_(a,b) exactly with Dirichlet characters of Q⊂Q(sqrt(t)) that become unramified over E, preserving minimal ramification.
- Both even: t_a=t_b!=1 has no dyadic restriction under Definition 7.6; generators -1,2 allow all quadratic twists of 2-power conductor (as in paper).

**Definition 7.8.** For nontrivial a,b,c in Q*/Q*^2 satisfying (1),(2), take K=Q(sqrt(ab))⊂F_(a,b) minimally ramified over E=Q(sqrt(a),sqrt(b)) as in Definition 7.6. Define

(44) [a,b,c]=Art_c(F_(a,b)/K) in Gal(F_(a,b)/E)=F_2:
- Art(𝔠,F_(a,b)/K) if c>0;
- Art(𝔠·inf,F_(a,b)/K) if c<0.

Here 𝔠 integral O_K-ideal of norm |c_0|, c_0 the squarefree integer in class c, inf an infinite prime of K. If any of a,b,c trivial, define [a,b,c]=0.

[p. 19] **Theorem 7.9.** For a,b,c in Q*/Q*^2 satisfying (1),(2), (44) well-defined, linear in each argument, and [a,b,c]=[b,a,c]=[a,c,b] in F_2.
- Proof of reciprocity and linearity in §8, independence Corollary 8.2. A symbol is said to be defined iff (1),(2) hold.

**Proposition 7.10.** Let D=d_1d_2 be a decomposition of the second kind as in Definition 4.4. Then [d_1,d_2,-d_1d_2] in F_2 is defined and equals 0.
- Multiply (d_1,d_2)_p=1 by trivial (d_1,-d_1)_p and (-d_2,d_2)_p => (d_1,-d_1d_2)_p=(-d_1d_2,d_2)_p=1. Condition (2) obvious since Δ(d_1),Δ(d_2) coprime.
- D<0: principal (sqrt(D)) norm -D trivial in C(D) => Artin trivial in any unramified abelian K⊂F. If D odd, 𝔠=(sqrt(D)) squarefree norm -D; even, 𝔠=(sqrt(D)/2) squarefree norm -D/4. Use (44) with c=-D>0.
- D>0: class of (sqrt(D))=F_inf, Art(𝔠,F/K)=Art(inf,F/K). If D odd use 𝔠=(sqrt(D)); if even use (sqrt(D)/2). c=-D<0 => (44) is square of Art(inf,F/K), identity. Hence symbol zero.

[p. 19] §8. Proving Rédei reciprocity.

- Original definition [16] omits inf, so [a,b,-c]=[a,b,c], and requires at least one of Δ(a),Δ(b) odd; [-1,2,p] undefined. [16, Satz 4] has extra dyadic conditions; for bc<0 symbols both defined only with Δ(a) lacking prime factors 3 mod 4, differ by product of four quadratic/biquadratic symbols.
- [5, Lemma 5.1.2] incorrectly claims (1),(2) ensure F unramified at every p∤gcd(Δ(a),Δ(b)); [18, Proposition 2.1] omits infinite and dyadic subtleties. Definition 7.6 supplies needed correction.

[p. 20] Local description of (44).
- Take nontrivial squarefree a,b,c satisfying (1),(2), F minimally ramified over E, exists by Lemma 7.7.
- For p|c, (1) gives p split or ramified in Q(sqrt(a)),Q(sqrt(b)); (2) gives unramified in at least one => prime 𝔭_K|p degree 1, splits in K⊂E.
- 𝔭_K unramified in K⊂F for odd p|c by Definition 7.6(1),(2). For 2|c, say Δ(b) odd; (b,c)_2=(Δ(b),2)_2=1 => Δ(b)≡1 (mod 8) => Definition 7.6(2).
- Art(𝔭_K,F/K) in Gal(F/E) central in Gal(F/Q) (is center if dihedral), independent of 𝔭_K|p.

(45) [a,b,c]_(F,p)=Art(𝔭_K,F/K) in Gal(F/E) for p|c; identity if p∤c.

- c<0 implies a,b>0 by (1) at inf. E real; [a,b,c]_(F,inf)=Art(inf,F/K) in Gal(F/E) generates decomposition group at every infinite prime. For c>0 identity.

(46) [a,b,c]=prod_(p<=inf)[a,b,c]_(F,p) in Gal(F/E).

- Only p|c, including inf for c<0, contribute.
- Since 𝔭_K splits in E, local symbol equals Art(𝔭_E,F/E). Norm of 𝔭_E to K_a is degree-1 prime 𝔭 over p, unramified in at least one of K_a(sqrt(β)), K_a(sqrt(β')); conjugate 𝔭 if necessary.

(47) [a,b,c]_(F,p)=Art(𝔭,K_a(sqrt(β))/K_a) in {±1}.

- Thus local Legendre symbol (β/𝔭); when 𝔭 unramified in this quadratic extension and π uniformizer,

(48) [a,b,c]_(F,p)=(β,π)_𝔭 in {±1}.

[p. 21]
- c<0: [a,b,c]_(F,inf)=(β,-1)_𝔭 at real 𝔭.
- For swap b,c, take F=E(sqrt(β)) and F'=E'(sqrt(γ)) minimal, K=Q(sqrt(ab)), K'=Q(sqrt(ac)), E'=Q(sqrt(a),sqrt(c)); β,γ in K_a* have norm squareclasses b,c, F,F' normal closures over Q.

**Lemma 8.1.** Let a,b,c in Q*/Q*^2 be nontrivial satisfying (1),(2); F=E(sqrt(β)), F'=E'(sqrt(γ)) minimally ramified extensions of K=Q(sqrt(ab)), K'=Q(sqrt(ac)) as above. For all rational primes p<=inf,

(49) [a,b,c]_(F,p)·[a,c,b]_(F',p)=prod_(𝔭|p in Q(sqrt(a)))(β,γ)_𝔭.

Proof (local case analysis):
- Denote sides by L_p,R_p, symmetric in b,c. Can conjugate β (or γ) without changing R_p: R_p R'_p=prod_(𝔭|p)(b,γ)_𝔭=(b,c)_p=1.

- p=inf: at most one negative a,b,c by (1).
  - All positive: L_inf=1, β,γ each totally positive or totally negative; two real Hilbert symbols equal => R_inf=1.
  - Only a negative: L_inf=R_inf=1 (unique complex prime).
  - a>0, exactly one of b,c negative, say c: L_inf is complex conjugation on F/E, +1 for β totally positive, -1 for β totally negative; γ has one positive and one negative embedding, so product of Hilbert symbols at both real primes gives same value.

- Finite p: squarefree a,b,c, at most two divisible by p by (2). If p|b, split or ramified in K_a; up to squares β a uniformizer at 𝔭_1|p and, if split, a unit at 𝔭_2|p. If p∤b, β a p-unit up to squares by minimal ramification; for odd p, K_a(sqrt(β))/K_a unramified over p. Analogous for c,γ.
- Odd p:
  - p∤bc: L_p=1=R_p since Hilbert symbol of two units at odd 𝔭 is 1.
  - p divides exactly one of b,c, say c: β unit with unramified square root, γ uniformizer at 𝔭_1. By (48),

(50) L_p=[a,b,c]_(F,p)=(β,γ)_(𝔭_1).

  - If split, both β,γ units at 𝔭_2 => second symbol 1, so L_p=R_p in split and ramified cases.
  - p|b,c: p∤a and p split in K_a. Conjugate β if needed to get β unit at 𝔭_1 and uniformizer at 𝔭_2, γ uniformizer at 𝔭_1 and unit at 𝔭_2.

[p. 22]

(51) L_p=[a,b,c]_(F,p)·[a,c,b]_(F',p)=(β,γ)_(𝔭_1)(β,γ)_(𝔭_2)=R_p.

- p=2: 2∤b (even 2∤Δ(b)) not enough for K⊂F or square root of β over K_a unramified.
  - b≡1 (mod 4): unramified except a≡-1 (mod 4),b≡5 (mod 8) by Definition 7.6.
  - b≡-1 (mod 4): β a 2-unit up to squares. If Δ(b) even and 2 split in K_a, K_a(sqrt(β))/K_a unramified at one prime over 2, ramified at other. Analogous for c,γ.
- bc odd: L_2=1; β,γ 2-units. (b,c)_2=1 implies at least one, say b, ≡1 (mod 4).
  - c≡-1 (mod 4): (a,c)_2=1 implies a not ≡-1 (mod 4), so K⊂F unramified at 2; Hilbert symbols 1 since γ unit, β square root unramified.
  - c≡1 (mod 4): same conclusion if a not ≡-1 (mod 4) or one of b,c≡1 (mod 8); one unit has unramified square root.
  - Remaining a≡-1 (mod 4), b≡c≡5 (mod 8): both K_a⊂F,F' ramified at 𝔭|2. By Definition 7.5, sqrt(β) extension of Q_2(sqrt(a)) conductor 2, γ≡1 (mod 𝔭^2)=(mod 2) => (β,γ)_𝔭=1. Thus R_2=1=L_2.
- Exactly one of b,c even, say c: (a,c)_2=(b,c)_2=1 => a,b not ≡5 (mod 8).
  - b≡1 (mod 8): K⊂F and K_a⊂K_a(sqrt(β)) unramified over 2. γ uniformizer at 𝔭_1|2, unit at 𝔭_2 if split. L_2=[a,b,c]_(F,2)=(β,γ)_(𝔭_1)=R_2 as for odd p.
  - b≡-1 (mod 4): Δ(b),Δ(c) both even => a≡1 (mod 8), (2)=𝔭_1𝔭_2 in K_a. Each sqrt(β),sqrt(γ) extension ramified at one prime and unramified at other. Conjugate to make sqrt(β) unramified at 𝔭_1, sqrt(γ) unramified at 𝔭_2. Up to squares γ uniformizer at 𝔭_1, β unit at 𝔭_2 => L_2=[a,b,c]_(F,2)=(β,γ)_(𝔭_1)=(β,γ)_(𝔭_1)(β,γ)_(𝔭_2)=R_2.
- b,c both even: Δ(a) odd, (a,b)_2=(a,2)_2=1 => a≡1 (mod 8), split. Choose sqrt(β) unramified at 𝔭_1, sqrt(γ) unramified at 𝔭_2; β uniformizer at 𝔭_2, γ at 𝔭_1 up to squares. L_2=[a,b,c]_(F,2)[a,c,b]_(F',2)=(β,γ)_(𝔭_1)(β,γ)_(𝔭_2)=R_2. All cases covered.

[p. 23] Proof of Theorem 1.1 (also Theorem 7.9).
- Sum in F_2 of [a,b,c] and [a,c,b] corresponds multiplicatively to prod_(𝔭<=inf)(β,γ)_𝔭 over all primes of K_a <= (46), Lemma 8.1.
- Product=1 by Hilbert product formula => [a,b,c]=[a,c,b].
- Exchange a,b by symmetric field construction => full symmetry.
- Linearity in c from product of order-2 Artin symbols at p|c; by symmetry linear in every argument.

**Corollary 8.2.** Value of (44) identical for all K⊂F_(a,b) minimally ramified over Q(sqrt(a),sqrt(b)).
- By Theorem 1.1, equals [a,c,b], independent of choice of F_(a,b).
- Alternative direct proof: F's differ by t in T_(a,b) (Lemma 7.7); twisting changes symbol by χ_t(c)=0 by (1),(2).
- Local factors [a,b,c]_(F,p) can depend on F.
- Canonical field: G_(a,b) multiquadratic obtained by adjoining sqrt(t), t in T_(a,b); calligraphic F_(a,b)=F G_(a,b), compositum of all minimal extensions by Lemma 7.7, uniquely determined by a,b. Then

(52) [a,b,c]=Art_c(calligraphic F_(a,b)/K) in Gal(calligraphic F_(a,b)/G_(a,b))=F_2:
- Art(𝔠,calligraphic F_(a,b)/K) if c>0;
- Art(𝔠·inf,calligraphic F_(a,b)/K) if c<0.

- This canonical field may be large; local Legendre symbols (47) easier for proofs and computations.

[p. 23] §9. Governing fields.

- Fix squarefree integer d; p variable prime. A normal number field Ω_(8,d) governs 8-rank of narrow class group C(dp) of Q(sqrt(dp)) if primes p,p' not dividing d, coprime to its discriminant, with same Frobenius conjugacy class in Gal(Ω_(8,d)/Q), give isomorphic C(dp)/C(dp)^8 and C(dp')/C(dp')^8.

[p. 24] **Theorem 9.1.** A governing field Ω_(8,d) for the 8-rank of C(dp) exists, and one can take the maximal exponent 2 extension of Ω_(4,d) unramified outside 2d.

- Ω_(2,d)=Q(i) governs 2-rank by Theorem 2.1.
- Ω_(4,d)=Q(i,{sqrt(p): p|d prime}) governs 4-rank by (16), Theorem 3.1.
- For p,p' unramified with equal Artin in Gal(Ω_(4,d)/Q), R_4=R'_4 with compatible indexing of primes in dp,dp'. Then R_8,R'_8 can be compared entry by entry using (22),(23): [d_1,d_2,m] ↔ [d'_1,d'_2,m'] by replacing p with p' in every argument, D=d_1d_2 in {dp,4dp}.
- Switch d_1,d_2 to have p∤d_1. If p|m add zero symbol [d_1,d_2,-d_1d_2] from Proposition 7.10:

(53) [d_1,d_2,m]=[d_1,d_2,-d_1d_2/m]=[d_1,d_2,dp/m], p∤(dp/m).

  [note: the source writes dp/m in the last expression although -d_1d_2/m has the opposite sign up to squares for D in {dp,4dp}; retained as printed.]
- Hence may assume p∤d_1m, corresponding entry [d_1,d'_2,m], d'_2=p'd_2/p.
- Reciprocity [d_1,d_2,m]=[d_1,m,d_2] (Theorem 1.1) => dependence on p as Artin argument in field fixed by d_1,m.
- Choose μ in Q(sqrt(d_1)) of norm in m Q*^2 giving minimally ramified extension of Q(sqrt(md_1)) by (33) for (a,b)=(d_1,m). Then [d_1,m,d_2]=[d_1,m,d'_2] whenever p,p' have same splitting behavior in Ω_(4,d)(sqrt(μ)).
- Ω_(4,d)⊂Ω_(4,d)(sqrt(μ)) unramified outside 2d. Compositum for every entry is a governing field; equal Frobenius conjugacy classes => R_8=R'_8; contained in stated maximal exponent-2 extension.
- Chebotarev gives densities of primes with prescribed 2-,4-,8-ranks. [20] original result; [5] short proof.
- [4] conjectures governing field Ω_(2^k) for 2^k-rank all k>=1. For cyclic 2-part, [10,11] 16-rank density error terms too small for governing-field expectation; unlikely for k>=4. [19] controls average higher ranks by governing families rather than individual K.

[p. 25] §10. The negative Pell equation.

- (20) reduces Conjecture 3.2 to total reality of H for D in D. H_2 totally real; H_4 compositum over H_2 of cyclic quartic K⊂F_(d_1,d_2), for basis of second-kind decompositions by Lemma 4.2, Corollary 7.4.
- Archimedean character of F_(d_1,d_2) equals [d_1,d_2,-1]=Art(inf,F_(d_1,d_2)/K) by (44). Defined since d_1,d_2 in D => (d_1,-1)_p=(d_2,-1)_p=1 for all p.

**Theorem 10.1.** Let D=d_1d_2 be a decomposition of the second kind for D in D, K⊂F_(d_1,d_2) corresponding unramified extension as in Lemma 4.2(1). F_(d_1,d_2) totally real iff [d_1,d_2,-1]=(d_1/d_2)_4+(d_2/d_1)_4=0 in F_2.

- Add [d_1,d_2,-d_1d_2]=0 (Proposition 7.10) to [d_1,d_2,-1].
- [d_1,d_2,-1]=[d_1,d_2,d_1d_2]=[d_1,d_2,d_1]+[d_1,d_2,d_2] <= linearity.
- =[d_1,d_1,d_2]+[d_2,d_2,d_1] <= reciprocity.
- =(d_2/d_1)_4+(d_1/d_2)_4 <= Definition 7.1.
- H_4 real iff r_4 such symbols vanish for basis of C_hat[2]∩2C_hat. [6] proves simultaneous vanishing for fraction 2^(-e) of D(e).
- D(e) density P(e) => density of D in D with H_4 totally real is

(10.a) sum_(e=0..inf)2^(-e)P(e)=sum_(e=0..inf)2^(-e)α prod_(j=1..e)(2^j-1)^(-1)=2/3 <= [21, Corollary 4.4].

- Upper density P_bar of D^- <=2/3≈.667.
- If r_8=0, H_4 totally real also sufficient for D in D^-: remaining extension H/H_4 odd. D(0) automatically r_4=r_8=0 => lower density P_under >=P(0)=α≈.419.

[p. 26]
- For D in D(1), unique nontrivial second-kind D=d_1d_2; symmetric R_4 kernel spanned by d_1,d_2. By Definition 7.1, reciprocity, R_8=([d_1,d_2,d_1], [d_1,d_2,d_2])=((d_2/d_1)_4,(d_1/d_2)_4).
- r_8=0 and H_4 totally real iff by Theorems 4.1,10.1

(54) (d_2/d_1)_4=(d_1/d_2)_4=1 in F_2.

- Fraction 1/4 of D(1) has both biquadratic symbols nontrivial [7]. Lower density >= P(0)+(1/4)P(1)=(5/4)α≈.524.
- For e>=2 R_8 involves more than biquadratic symbols. [3], adapting [18,19], proves density (in D) of D with r_4=e, r_8=0, H_4 real equals 2^(-e(e+3)/2) α, extending e=0,1. Hence

(10.b) .538≈sum_(e=0..inf)2^(-e(e+3)/2)α <= P_under <= P_bar <= 2/3≈.667.

- Conjecture predicts P_under=P_bar=1-α=.581. Remaining 12.8% with r_8>0 needs control. At press (March 2021), Koymans and Pagano announced extension of Smith's [19] techniques to these discriminants and proof of full Conjecture 3.2; proof not given in this paper.

## Computations

[p. 6] Numerical evidence for random nonzero A_D is cited from [2]; the paper gives no range or runtime. The heuristic model uses exact limiting symmetric matrix probabilities (21), not a newly reported finite computation.

[p. 11] Example 5.5 is an explicit hand computation of R_4, cyclic quartic field generators and R_8 for D=-820, yielding r_2=2,r_4=1,r_8=0, C[2^inf]≅Z/2Z×Z/4Z. Both conic solutions (12,1,2),(17,2,3), norm, congruence, twist, and obstructed decomposition are given in §5 above; no runtime specified.

[p. 12] The p≡1 (mod 8) example (28)–(30) is a symbolic splitting criterion, not a prime-range computation.

[p. 26] Density constants evaluated in (21), Conjecture 3.2, (10.a), (10.b); no new large-scale computations or timings given.

## Remarks

[p. 2] Galois cohomology is unnecessary for this reciprocity proof; it may be needed for generalizations. Author asks whether variants of the natural trilinear map have cryptographic interest as in [1]. For prime arguments 1 mod 4, the symbol is an arithmetic Milnor invariant [13, §8.2], described as triple Massey product useful for pro-2 extensions [8].

[p. 6] The fraction 2/3 conjecture for fundamental units outside Z[sqrt(d)] when D≡5 (mod 8) is attributed to [22].

[p. 23] Canonical compositum in (52) avoids choosing a minimally ramified field but may be too large for computations; (47)–(48) preferable.

[p. 24] Governing fields conjectured for all 2^k by [4]; author considers individual governing fields unlikely for k>=4; family-level governing behavior is the alternative.

[p. 26] Published bounds .538 to 2/3 at writing; March 2021 announcement of full negative Pell density theorem. This is the paper's historical status, not an update beyond it.

## Cites

[p. 26–27] References used by the arguments and mathematical remarks:
- [1] Boneh & Silverberg 2003: multilinear forms in cryptography (question about variants).
- [2] Bosma & Stevenhagen 1996: numerical evidence for distribution of A_D.
- [3] Chan, Koymans, Milovic & Pagano 2019: simultaneous rank/real H_4 densities, lower bound (10.b).
- [4] Cohn & Lagarias 1983: governing-fields conjecture.
- [5] Corsman 2007: improved symbol including infinity, short governing-field proof; Lemma 5.1.2 incorrect dyadic claim.
- [6] Fouvry & Klüners 2010: densities P(e), simultaneous vanishing, proof of Theorem 10.1 on pp. 2061–2064.
- [7] Fouvry & Klüners 2010: fraction 1/4 in D(1) for (54).
- [8] Gärtner 2014: application to arithmetically mild pro-2 groups.
- [9] Lenstra 2008: algorithms for Pell/unit finding.
- [10] Milovic 2017: 16-rank density in Q(sqrt(-8p)), p≡-1 (mod 4).
- [11] Koymans & Milovic 2019: spins and x^2-2py^2=-1, 16-rank density behavior.
- [12] Mináč & Tân 2017: unipotent Galois embeddings/Massey products.
- [13] Morishita 2012, §8.2: arithmetic Milnor invariant interpretation.
- [14] Rédei & Reichardt 1934: construction of unramified quartic fields and 4-rank.
- [15] Rédei 1934: 4-rank via relative quadratic symbols.
- [16] Rédei 1939: original symbol, Satz 4 reciprocity and restrictions.
- [17] Rieger 1965, Satz 3: asymptotic cX/sqrt(log X), c≈.348.
- [18] Smith 2016: 4-Selmer and 8-class group statistics; Proposition 2.1 needs infinite/dyadic corrections; techniques used in [3].
- [19] Smith 2017: family-level governing and higher rank distributions, techniques extended in [3] and March 2021 announcement.
- [20] Stevenhagen 1989: original governing-field theorem for 8-rank.
- [21] Stevenhagen 1993: negative Pell conjecture, Corollary 4.4 density evaluation.
- [22] Stevenhagen 1996: conjecture for fraction 2/3 of units for D≡5 (mod 8).
