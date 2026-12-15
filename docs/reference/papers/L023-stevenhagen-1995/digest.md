L023 | pp 1-16 of 16 | done

# Rédei-matrices and applications

## Results

[p. 2] For cyclic fields of prime degree l, genus theory gives r_1(C)=t-1, where t is the number of ramified rational primes. Rédei–Fröhlich computes r_2(C), hence the central l-class field, from rational prime data.

[p. 4] **Theorem 1 (Rédei–Fröhlich).** Let K/Q be cyclic of prime degree l, group <σ>, conductor f. Let χ:(Z/fZ)* -> F_l generate its character group, using additive values. For the distinct prime factors p_1,...,p_t of f, decompose χ=sum_(i=1..t) χ_i. The l-primary part C of the narrow class group has (σ-1)^2-rank

(1.a) r_2(C)=t-1-rank_(F_l) R,

where R=(a_ij)_(i,j=1..t), a_ij ∈ F_l, is the Rédei matrix:

(1.b) a_ij=χ_i(p_j) for i!=j; sum_(i=1..t) a_ij=0 for each j.

[p. 5] **Lemma 3.** Suppose l>2 and the l-class group C of K in Theorem 1 has r_2(C)=r. Then l^r | h_n^+, with n the conductor of K.

[p. 6] **Theorem 4.** Let n be divisible by t distinct primes ≡1 (mod l), each an l-th power modulo all the others. Then l^(t-1) | h_n^+. [note: the statement has no l>2 restriction; its preceding argument invokes Lemma 3, and the text immediately afterward treats l=2 separately.]

**Theorem 5.** Let p,q be primes ≡1 (mod 4), mutual quadratic residues, with (p|q)_4=(q|p)_4 (fourth power residue symbols). Then h_(pq)^+ is even.

[p. 7] **Problem 6.** Let 𝒟(-1) ⊂ 𝒟 be the real quadratic discriminants for which the negative Pell equation is solvable. Decide whether the following limit exists and, if so, determine it:

(6.a) lim_(X->inf) #{D ∈ 𝒟(-1): D<=X}/#{D ∈ 𝒟: D<=X}.

**Lemma 7.** The negative Pell equation is solvable for a quadratic discriminant D iff the narrow 2-Hilbert class field of Q(sqrt(D)) is real.

[p. 8] **Lemma 8.** For D ∈ 𝒟 the negative Pell equation is solvable if the Rédei matrix of Q(sqrt(D)) has maximal rank.

**Proposition 9.** For integer n>=1 and prime power q, the number of nonsingular symmetric n x n matrices over F_q is

(9.a) A_n(q)=q^binom(n+1,2) prod_(1<=k<=n, k odd)(1-q^(-k)).

For every r ∈ {0,1,...,n}, the number of rank-r matrices is [n r]_q A_r(q), where [n r]_q counts r-dimensional subspaces of an n-dimensional F_q-vector space.

[p. 9] At fixed t, the lower density of 𝒟_t(-1) in 𝒟_t is at least α_t>α_inf=.4194224... (see (9.d)–(9.e)).

[p. 10–12] Higher Rédei maps R_k compute r_(k+1)(C) by rank subtraction. At k=l=2 they admit an explicit description by unramified cyclic quartic extensions associated to decompositions of the second kind. For fixed t the lower and upper densities of 𝒟_t(-1) in 𝒟_t are bounded respectively by α_t+β_t/4 from below and 1-β_t/2 from above, with β_t=α_t for t even and β_t=(1-2^(1-t))α_t for t odd. The bounds tend to .52428... and .79029... as t->inf. These are not bounds on (6.a).

[p. 13] Note added in proof: (6.a) is conjectured to exist and equal 1-α_inf=.5805775582... [29].

## Notation

[p. 2–3]

- K/Q cyclic of prime degree l, G=Gal(K/Q)=<σ>; C is the l-primary part of the class group (narrow for l=2). Unramified means unramified at all finite primes.
- Z_l: l-adic integers; N=sum_(g ∈ G) g; ζ_l: primitive l-th root of unity; A=Z_l[G]/(N) ≅ Z_l[ζ_l] by σ↦ζ_l. A is a DVR, maximal ideal A^(σ-1)=(σ-1)A, residue field F_l. M^a denotes the image of multiplication by a, M[a] its kernel.
- A finite A-module M ≅ prod_(i=1..s) A/A^((σ-1)^n_i), n_i ∈ Z_(>=1); r_k(M)=#{i:n_i>=k}=dim_(F_l)(M^((σ-1)^(k-1))/M^((σ-1)^k)). These ranks determine M up to isomorphism; r_1(M)=s, r_k(M) decreases and is eventually 0.
- H: unramified l-class field, Gal(H/K) ≅ C by the Artin map. H_k corresponds to C/C^((σ-1)^k). H_1: genus field; H_2: central l-class field.
- t: number of ramified rational primes p_i, equivalently prime factors of the conductor f; 𝔭_i: ramified prime of K over p_i; [𝔭_i]: its ideal class.
- X=<χ>: Dirichlet character group of K. In multiplicative notation χ=prod_(i=1..t) χ_i, χ_i of order l and conductor a power of p_i (equal to p_i iff p_i!=l); Q(χ_i): cyclic field associated to χ_i. In Theorem 1 character values are written additively in F_l.
- C^G=C[σ-1]: ambiguous ideal classes; φ:C[σ-1] -> C/C^(σ-1): natural map. R=R_1: first Rédei map. Maximal rank of R means rank_(F_l) R=t-1.
- F_n=Q(ζ_n+ζ_n^(-1)): maximal real subfield of the n-th cyclotomic field; h_n^+: its class number.

[p. 7–9]

- Initially D>1 squarefree, ε_D fundamental unit of Q(sqrt(D)), N the norm to Q. Subsequently D is a quadratic discriminant; solvability means integral solutions of x^2-Dy^2=-4.
- 𝒟: real quadratic discriminants not divisible by any prime ≡3 (mod 4). 𝒟_t: those with exactly t distinct prime divisors. 𝒟(-1): solvable members of 𝒟; 𝒟_t(-1)=𝒟_t ∩ 𝒟(-1).
- For D ∈ 𝒟, R'_D=R' is the (t-1) x (t-1) minor of R with the last row and column removed.
- [n r]_q: Gaussian binomial coefficient; α_t, α_inf: nonsingularity proportions and their limit in (9.d)–(9.e); β_t: proportion with r_2(C)=1 in (10.e).

[p. 10–12]

- D=prod_(i=1..t) d_i: factorization into prime-power discriminants. V={prod_(i=1..t) d_i^e_i : e_i ∈ {0,1}} is the t-dimensional F_2-space of discriminantal divisors, canonical basis d_i; V*=Hom(V,F_2). R_1*:V=V** -> V* is dual to R_1:V -> V*.
- A decomposition D=D_1 D_2 with D_1 ∈ ker R_1* is a decomposition of the second kind. γ_(D_1): square root of x+y sqrt(D_1) for the primitive integral solution of (10.c) chosen with suitable 2-adic behavior. σ_d: Artin symbol of the class associated to d ∈ V.

## Proofs

[p. 2–5] **Theorem 1 and genus theory.**

- N annihilates C <= ideal norm to Q followed by extension is principal. Thus C is an A-module.
- (1.c) H_1 is the maximal unramified extension of K abelian over Q, Gal(H_1/Q) ≅ G x C/C^(σ-1) <= class field theory.
- (1.d) X_1=prod_(i=1..t) <χ_i> is the character group of H_1 <= genus theory/local conductor factorization.
- |Gal(H_1/K)|=l^(t-1); r_1(C)=t-1 <= (1.c), (1.d), |G|=l.
- |C^G|=|C/C^(σ-1)| <= equality of orders of Tate cohomology Hhat^0(G,C)=C^G and Hhat^1(G,C)=C/C^(σ-1) for finite C and cyclic G, N=0.
- C^G generated by [𝔭_1],...,[𝔭_t]; |C^G|=l^(t-1), so exactly one relation independent of [𝔭_i^l]=0. [note: generation of ambiguous classes asserted without detailed proof on p. 3.]
- (1.e) As abelian groups C/C^((σ-1)^2) ≅ C/C^4 for l=2; for l>2 it is ≅ C/C^(σ-1) x C^(σ-1)/C^((σ-1)^2). The l-rank of C/C^l is sum_(k=1..l-1) r_k(C).
- r_2(C)=dim_(F_l) ker φ <= module decomposition; φ:C[σ-1] -> C/C^(σ-1) is linear over F_l.
- ρ:F_l^t -> C[σ-1], e_j↦[𝔭_j], is surjective, dim ker ρ=1 <= ambiguous class description.
- H_1=compositum_(i=1..t) Q(χ_i); each χ_i identifies Gal(Q(χ_i)/Q) with F_l; direct sum of χ_i identifies Gal(H_1/Q) with F_l^t <= (1.d).
- Define R:F_l^t --ρ--> C[σ-1] --φ--> C/C^(σ-1) --Artin iso--> Gal(H_1/K) ⊂ Gal(H_1/Q) --⊕χ_i--> F_l^t.
- (2) r_2(C)=dim_(F_l) ker φ=dim_(F_l) ker R-1=t-1-rank_(F_l) R <= dim ker ρ=1.
- R(e_j) represents the Artin symbol of 𝔭_j in Gal(H_1/K). For i!=j its restriction to Gal(Q(χ_i)/Q) is the Artin symbol of p_j, whose χ_i-value is χ_i(p_j); a_jj is not directly defined this way because χ_j(p_j) and that Artin symbol are undefined.
- (1.b) <= ⊕χ_i sends Gal(H_1/K) to the hyperplane sum_(i=1..t) a_i=0. Thus the sum of the rows of R is zero, R singular, rank R=t-1 iff r_2(C)=0.
- H_2 is the largest unramified extension E of H_1 normal over Q with central extension 0 -> Gal(E/H_1) -> Gal(E/Q) -> Gal(H_1/Q) -> 0. For Ω=Gal(H_2/Q), [Ω,Ω] is central, equivalently [Ω,[Ω,Ω]]=0; Ω has lower central series of length at most 2 [7].
- (1.f) Gal(H_2/K) ≅_A (A/A^(σ-1))^(r_1-r_2) x (A/A^((σ-1)^2))^r_2 <= module structure.
- As abelian groups (1.f) ≅ (Z/2Z)^(r_1-r_2) x (Z/4Z)^r_2 if l=2; ≅ (Z/lZ)^(r_1+r_2) if l>2.

[p. 5] **Lemma 3.**

- K ⊂ F_n <= l>2, K real of conductor n.
- H_1=H ∩ F_n <= genus field description.
- H_2 F_n/F_n is unramified abelian of degree [H_2:H_1]=l^r <= base change and (1.f).
- l^r | h_n^+ <= class field theory.

[p. 5–6] **Theorem 4.**

- Choose K/Q of degree l with t specified conductor primes and R=0 <= each chosen prime an l-th power modulo every other, (1.b). Use such a subfield of F_n.
- r_2(C)=t-1 <= Theorem 1; l^(t-1) divides the real cyclotomic class number for that conductor <= Lemma 3; the divisibility passes to h_n^+. [note: argument given briefly in source; see l=2 qualification in Results and below.]
- Infinitely many pairwise coprime n for each fixed t <= Dirichlet's theorem on primes in arithmetic progressions.
- Fix t-1 admissible primes. For each earlier prime p, let E_p be the compositum of the degree-l subfield of Q(ζ_p), Q(ζ_l) and Q(p^(1/l)).
- A new prime satisfies the required conditions iff it splits completely in every E_p <= mutual power-residue conditions and ≡1 (mod l).
- [E_p:Q]=(l-1)l^2; the E_p are linearly disjoint over Q(ζ_l) (for odd l, as qualified below).
- (4.a) Dirichlet density of permissible t-th primes = 1/((l-1)l^(2(t-1))) <= Čebotarev applied to the compositum.
- 3 | h_(13p)^+ for primes p in an explicit set of density 1/18 <= l=3, t=2, fixed prime 13.
- For odd l, [3] uses cohomology following [9]; same results for t=2,3, stronger for large t. Neither method gives a nontrivial result when t=1.

[p. 6–7] **Theorem 5 and the l=2 qualification.**

- Need H_1 real <= requirement that K be real quadratic and every odd prime divisor of its discriminant ≡1 (mod 4).
- Only 2^(r-1) | h_n^+ follows by the modified Lemma 3 argument; to obtain 2^r | h_n^+ must show H_2 real, sometimes possible by Scholz's method [25].
- The E_p have smaller degree than the odd-l formula <= quadratic reciprocity; the density computation must be adapted.
- For the two primes in Theorem 5, R=0 <= mutual quadratic residuacity and (1.b); equality of fourth power symbols supplies the needed realness criterion (cf. p. 12).
- [omitted: detailed adaptation at l=2 and proof of the realness criterion in Theorem 5, not worked out in source, p. 6.]
- Theorem 5 is stronger than the result in [3]. Taking q=13 yields even h_(13p)^+ for a collection of primes p of Dirichlet density 1/16 (claim on p. 2; density details not given). With n=pq=5*29=145, h_145^+ is even; see Computations.

[p. 7] **Problem 6 and the change to discriminants.**

- (6.b) For squarefree D>1, x^2-Dy^2=-1 solvable in integers iff N ε_D=-1.
- Solvable => a unit of norm -1, hence ε_D cannot have norm +1.
- N ε_D=-1 => integral solution from ε_D^3, since ε_D^3 ∈ Z[sqrt(D)] even when ε_D does not.
- For quadratic discriminant D use x^2-Dy^2=-4. Solvable => D positive, -1 a quadratic residue modulo every prime divisor of D => D ∈ 𝒟.
- Problem 6 is the density relative to this necessary local-condition set, not to all real quadratic discriminants.

[p. 7–8] **Lemma 7.**

- Both conditions are equivalent to K=Q(sqrt(D)) real and its narrow Hilbert class field equal to its ordinary Hilbert class field <= class field theory.
- In the quadratic case l=2, H_k corresponds to C/C^(2^k). Solvability for D iff all H_k are real, k>=1 <= Lemma 7, C finite.
- H_1 real iff D ∈ 𝒟 <= H_1 generated over K by adjoining square roots of (-1)^((p-1)/2) for each odd p | D, as written in the paper. [note: the printed radicand lacks the factor p of the prime discriminant; compare the description H_1=Q(sqrt(d_1),...,sqrt(d_t)) on p. 11.]
- For H=H_1, this condition suffices.

[p. 8] **Lemma 8.**

- rank R=t-1 => r_2(C)=0 <= Theorem 1.
- H_1=H_2 => H=H_1 <= module structure, finite C.
- H_1 real for D ∈ 𝒟 => H real => solvable <= Lemma 7.
- For D ∈ 𝒟_t, R is symmetric t x t over F_2 with zero row and column sums <= quadratic reciprocity; R' has size (t-1) x (t-1).
- (8.a) For each symmetric (t-1) x (t-1) matrix S, lim_(X->inf) #{D ∈ 𝒟_t:D<=X and R'_D=S}/#{D ∈ 𝒟_t:D<=X} exists and is independent of S.
- (8.a) equivalent to uniform distribution of the vector of binom(t,2) Legendre symbols (p_i|p_j) for D=p_1...p_t, as written in the source; [note: even discriminants need prime-power factors rather than the printed squarefree product.] Proof by induction on t in [22] and [5]; alternate notion of density in [17]. [omitted: proof of uniform distribution, referred to these works, p. 8.]

[p. 8–9] **Proposition 9.**

- For q=2 the result is in [22]; elementary induction on n for general q in [13]. To translate their formula use
  (9.b) [n r]_q=prod_(i=1..n)(q^i-1)/(prod_(i=1..r)(q^i-1) prod_(i=1..n-r)(q^i-1)).
- Symmetric matrices correspond bijectively to symmetric bilinear forms on V=F_q^n.
- Giving such a form of rank r amounts to choosing its (n-r)-dimensional radical W and a nondegenerate symmetric form on V/W.
- Number of forms of rank r=[n r]_q A_r(q) <= count of W equals [n r]_q.
- (9.c) sum_(r=0..n) [n r]_q A_r(q)=q^binom(n+1,2) <= total symmetric matrices.
- Compute A_n(q) inductively via (9.c); suffices to check (9.a) satisfies (9.c), done in [5]. [omitted: verification of product formula or induction details, delegated to [5], [13], p. 9.]
- For q=2, n=t-1, A_(t-1)(2)=2^binom(t,2) α_t, with
  (9.d) α_t=prod_(j=1..floor(t/2))(1-2^(1-2j)).
- Maximal rank R iff R' nonsingular <= zero row/column sums. Density of these D in 𝒟_t is α_t <= (8.a), Proposition 9.
- (9.e) liminf_(X->inf) #{D ∈ 𝒟_t(-1):D<=X}/#{D ∈ 𝒟_t:D<=X} >= α_t > α_inf=prod_(j>=1)(1-2^(1-2j))=.4194224... <= Lemma 8.
- Equivalent graph-incidence formulation of the Rédei matrix in [5], [11], [17].

[p. 10–12] **Higher levels (§4, unnumbered).**

- With R=R_1 as in Theorem 1 define higher maps for k>=2:
  (10.a) R_k:ker R_(k-1) -> C[σ-1] ∩ C^((σ-1)^(k-1)) --can--> C^((σ-1)^(k-1))/C^((σ-1)^k).
- (10.b) r_(k+1)(C)=dim_(F_l) ker R_k-1=r_k(C)-rank_(F_l) R_k <= same reasoning as (2).
- For k=1 the target quotient embeds canonically in F_l^t <= explicit Dirichlet character description of H_1. At k>=2 the fields H_k are no longer in general abelian over Q; no comparable explicit general description or density result. The case k=l=2 has a more explicit theory [22], [7].
- V -> C[2] surjective, d_i↦[𝔭_i] where 𝔭_i divides d_i; H_1 generated over Q by sqrt(d_i), Gal(H_1/Q)=V* <= Kummer theory.
- R_1:V -> V*. Its kernel consists of d whose Artin symbol σ_d ∈ Gal(H/K) acts trivially on H_1. The kernel of dual R_1* consists of d such that sqrt(d) is fixed by Artin symbols of all ideals of class of order 2; D is always in ker R_1*.
- D=D_1 D_2 is of the second kind iff D_1 ∈ ker R_1*, characterized by D_1 square modulo each prime divisor of D_2 and conversely (2 requires special attention). [omitted: precise 2-adic conditions not specified, p. 11.]
- (10.c) x^2-D_1 y^2-D_2 z^2=0 has nonzero rational solutions <= Legendre's theorem and second-kind conditions.
- Choose primitive integral solution (x,y,z) with well-chosen 2-adic behavior. E=K(γ_(D_1)) is quadratic over Q(sqrt(D_1),sqrt(D_2)), cyclic quartic and unramified over K <= Rédei construction. [omitted: proof of cyclicity, ramification and exact 2-adic choice; cited construction, p. 11.]
- E/K depends on solution but E H_1=H_1(γ_(D_1)) does not. Elements of Gal(H_2/H_1) determined by their action on γ_(D_1), D_1 ∈ ker R_1*, giving Gal(H_2/H_1) ⊂ (ker R_1*)*.
- (10.d) R_2:ker R_1 -> C[2] ∩ C^2 -> C^2/C^4 --iso--> Gal(H_2/H_1) ⊂ (ker R_1*)*. Domain and final space both of dimension 1+r_2(C); choosing bases yields matrix entries given by action of σ_d on γ_(d'), d ∈ ker R_1, d' ∈ ker R_1*.
- r_3(C)=r_2(C)-rank_(F_l) R_2 >=0 <= (10.b), R_2 always singular (here l=2). For D ∈ 𝒟, R_1=R_1* <= symmetry.
- Entries are quadratic symbols of quadratic irrationals, computable using identities in [22], [8]; rational expressions usually depend on chosen solution of (10.c), obstructing density in terms of prime divisors alone. Special cases [14]–[16]; [26] gives densities for C/C^8 with t-1 prime divisors fixed, the last varying; for t=2 recovers older results.

[p. 12] **Refined density using r_2(C)=1 (unnumbered).**

- Already solvable on a subset of density α_t in 𝒟_t from r_2(C)=0; enlarge by considering r_2(C)=1 [21], [25].
- (10.e) β_t=density of {D ∈ 𝒟_t:r_2(C)=1} in 𝒟_t = α_t if t even, (1-2^(1-t))α_t if t odd <= Proposition 9. lim_(t->inf) β_t=lim_(t->inf) α_t=α_inf.
- Exactly one nontrivial second-kind decomposition D=D_1 D_2 for such D (unordered). The printed matrix is
  (10.f) $R_2=\begin{pmatrix}(D_1/D_2) _ 4&(D_1/D_2) _ 4\cr(D_1/D_2) _ 4&(D_2/D_1) _ 4\end{pmatrix}$,
  interpreting biquadratic symbols ±1 as elements of F_2. [note: as printed the first column and first row repeat (D_1/D_2)_4; this matrix can have rank 2 for unequal symbols, contradicting the rank-one claim and singularity above. Kept literally.]
- Four possibilities for the two symbols, each of density β_t/4 inside 𝒟_t. [omitted: derivation of the displayed R_2 and equidistribution of the two biquadratic symbols, asserted without proof, p. 12.]
- If both symbols +1, R_2=0 and H_2 is strictly smaller than H. Otherwise rank R_2=1 and H=H_2 <= 8-rank formula. [note: the printed text repeats (D_1/D_2)_4 twice in its condition; subsequent cases refer to the two distinct symbols.]
- Printed realness criterion:
  (10.g) H_2 real iff (D_1|D_2)_4 (D_1|D_2)_4=1.
  [note: the printed product repeats the same symbol and so does not express equality of the two distinct symbols, as required by the following argument. The text invokes a generalization of the Theorem 5 argument but does not give details.]
- Case split according to the subsequent text: unequal symbols => H=H_2 totally complex, Pell not solvable, density β_t/2; both -1 => solvable, density β_t/4; both +1 => H_2 proper in H, no decision by this test.
- (10.h) At fixed t, lower density of 𝒟_t(-1) in 𝒟_t >= α_t+β_t/4; upper density <=1-β_t/2 <= union of the known solvable subsets, exclusion of the nonsolvable subset.
- As t->inf the two bounds rapidly converge respectively to (5/4)α_inf=.52428... and 1-α_inf/2=.79029....

[p. 13] **Cyclic 2-class group example (unnumbered).**

- K=Q(sqrt(-p)), p prime ≡1 (mod 4); D=-4p, t=2, C nontrivial cyclic 2-group <= genus theory.
- 4 | |C| iff p ≡ mod 8 <= Theorem 1. [note: the source prints the congruence without its residue; not supplied here.]
- 8 | |C| iff p splits completely in Q(ζ_8,sqrt(1+i)), nonabelian of degree 8 over Q <= quoted 8-rank theory.
- Evidence for 16 | |C| on a set of primes of density 1/16; infinitude not proved by the available techniques in the paper. Related to the 2-adic behavior of ε_p in Q(sqrt(p)) [27].

## Computations

[p. 1–2, 6–7]

- Under GRH, h_n^+ is 1 or very small for all n<200 with at least two distinct prime divisors [31]. For n<200 not a prime power, there are two values with h_n^+>1. Theorem 5 gives even h_145^+ for 145=5*29; Odlyzko discriminant lower bounds give h_145^+=2 [31].
- Real cyclotomic divisibility examples: explicit collections of primes p of Dirichlet density 1/16 for 2 | h_(13p)^+ and 1/18 for 3 | h_(13p)^+ (Theorems 5 and 4). These are density results, not numerical experiments.

[p. 9, 12–13]

- α_inf=.4194224... from infinite product (9.e), already computed in [22]; limiting bounds .52428... and .79029... from (10.h).
- [2], [27]: numerical data on higher 2-power ranks, chiefly cyclic C; evidence for density 1/16 of primes p ≡1 (mod 4) giving 16 | |C| for Q(sqrt(-p)).
- [1]: extensive computer calculations confirming the heuristics of the note added in proof. The paper does not give algorithm, ranges, sample sizes, timings or tables for these external computations. [omitted: numerical datasets and calculation details not reproduced in the source, pp. 1, 7, 13.]

## Remarks

[p. 1–2] The Rédei–Fröhlich method addresses primes l dividing the extension degree using class field theory, yielding family-density results. The Kolyvagin–Rubin approach discussed in the introduction handles l coprime to the degree; effective Čebotarev is needed for deterministic algorithms using auxiliary primes, and practical computation was restricted to small degrees. Whether small real cyclotomic class numbers are typical is left open.

[p. 6–7] No comparable algebraic divisibility result for prime conductor (t=1); in particular no construction here of infinite families of primes p with h_p^+ even [28].

[p. 7, 10, 13] At the time of writing, existence of (6.a), and even whether its liminf and limsup are in (0,1), was open. Although 𝒟=union_(t>=1) 𝒟_t and 𝒟(-1)=union_(t>=1) 𝒟_t(-1), each 𝒟_t has density zero in 𝒟; fixed-t density bounds (9.e), (10.h) do not imply the corresponding global bounds. The author expects a global lower bound at least α_inf but has no proof. The limiting fixed-t lower bound in (10.h) exceeds the suggested value 1/2 [17].

[p. 10–13] Explicit descriptions of H_k for k>=2 and general density statements beyond first-level ranks are lacking; k=l=2 is exceptional. Distribution of r_k(C) for k>=4 is largely unknown. The infinitude problem for 16 | |C| in the cyclic example remains open in this paper.

[p. 13] **Note added in proof.** The conjecture for Problem 6 is 1-α_inf=.5805775582... [29]; heuristics extend to quadratic orders [30], with computational support [1]. These are the paper's historical assertions, not a later status update.

## Cites

[p. 14–15] Only references used for mathematical results, arguments or evidence (original numbering; [4] is absent in the printed bibliography).

- [1] Bosma, Stevenhagen 1994: density computations for real quadratic units supporting the heuristic.
- [2] Cohn, Lagarias 1983: numerical/governing-field results for quadratic class-group 2-invariants.
- [3] Cornell, Rosen 1984: cohomological real cyclotomic class-number divisibility comparison.
- [5] Cremona, Odoni 1989: fixed-t equidistribution, symmetric-matrix counting identity and graph interpretation.
- [6] Fröhlich 1954: generalization of Rédei's method.
- [7] Fröhlich 1954: central class fields and the higher-level construction.
- [8] Fröhlich 1960: rational identities for nonabelian decomposition symbols.
- [9] Furuta 1972: cohomological method underlying [3].
- [11] Hurrelbrink 1990: negative-norm density result/graph reformulation.
- [13] MacWilliams 1969: symmetric-matrix count over finite fields by induction.
- [14] Morton 1982; [15] Morton 1982; [16] Morton 1983: special quadratic 8-rank density results.
- [17] Perlis 1990: density formulation, graph approach and suggested 1/2 value.
- [18] Rédei, Reichardt 1934; [19] Rédei 1935: quadratic 4-rank theory.
- [21] Rédei 1936: refinement using the 8-rank.
- [22] Rédei 1939: equidistribution, matrix counting at q=2, α_inf, second-kind decompositions and higher symbols.
- [25] Scholz (year not printed): realness and negative Pell criteria.
- [26] Stevenhagen 1990: C/C^8 densities with all but one ramified prime fixed.
- [27] Stevenhagen 1993: higher 2-divisibility and fundamental-unit behavior.
- [28] Stevenhagen 1994 (listed as forthcoming): prime cyclotomic class-number parity.
- [29] Stevenhagen 1993: conjectured negative Pell density.
- [30] Stevenhagen 1995 (listed as forthcoming): extension of the heuristic to quadratic orders.
- [31] van der Linden 1982: real abelian class-number computations, including discriminant bounds.

[p. 16] Blank apart from download footer; no mathematical content.
