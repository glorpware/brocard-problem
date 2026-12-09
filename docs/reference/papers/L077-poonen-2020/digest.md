L077 | pp 1-14 of 14 | done

# A p-adic approach to rational points on curves

## Results

[p. 4] **Mordell conjecture** ([13], first proved in [6]). Let X be a smooth projective geometrically connected curve of genus g over Q. If g > 1, then X(Q) is finite.

[p. 10] **Theorem 4.5.** Each representation H^i(X_(bar(Q)), Q_p) as in §4.7 (X a smooth projective variety over Q, i in Z_(>=0)) is unramified outside a finite set S and pure of weight i (cf. [5, Théorème 1.6]).

[p. 11] **Theorem 4.7** (cf. [6, proof of Satz 5]). Fix a nonnegative integer d, a prime p, a finite set S of primes and an integer w. There are finitely many isomorphism classes of semisimple d-dimensional Q_p-representations of G_Q unramified outside S and pure of weight w.

[p. 13] **Remark 5.1.** Using [1], Lawrence–Venkatesh prove that certain higher-dimensional affine varieties F (moduli spaces of smooth hypersurfaces in projective space) have their integral points contained in a subvariety of F of lower dimension.

## Notation

[p. 2–12]

- k a field; A^n(k), P^n(k) affine and projective n-space of k-points; X(k) the k-points of X. X_L denotes base change to L; bar(F) an algebraic closure of F.
- X a smooth projective geometrically connected curve over Q (unless otherwise specified); g its genus; J its Jacobian; E an elliptic curve. π_1 fundamental group (base point implicit); [a,b] := aba^(-1)b^(-1).
- G a finite group; α a surjection π_1(X - {x}) -> G; Y_(x,α) its ramified cover, Y_x their disjoint union; φ: Y -> X the Kodaira–Parshin family; KP: x |-> Y_x.
- p, q, ℓ primes; Z_p p-adic integers, Q_p their fraction field, |·|_p p-adic absolute value, F_p = Z/pZ; π_n the reduction Z_p -> Z/p^n Z. G_F := Gal(bar(F)/F); I_p inertia; Frob_p Frobenius or a lift. S a finite set of primes, S_0 the primes excluded for smooth reduction.
- μ_m m-th roots of unity; T, V their inverse limit and scalar extension in §4.4; χ cyclotomic character; E[m] m-torsion; T_p E, V_p E Tate module and its scalar extension; V_p J analogous for J. V a Q_p-representation; V_q its restriction to G_(Q_q) when V is global; d dimension, w weight.
- H^i(X_(bar(Q)), Q_p) denotes étale cohomology in §4.7; H^1_et explicitly denotes it in §§2,5. 𝒱 = H^1_et ∘ KP maps rational points to global representation classes; 𝒱_p the local analogue; V_x the representation attached to Y_x (global or local according to the domain).

## Proofs

### 1. The Mordell conjecture

[p. 1–2] **§1.1. Rational points on curves.**

- Infinitely many integer solutions of x^2 + y^2 = z^2 with gcd(x,y,z)=1 <=> infinitely many rational points on x^2 + y^2=1 (e.g. (3/5,4/5), (5/13,12/13), ...).
- Each rational-slope line through (-1,0) meets the circle at a second rational point <= quadratic over Q with one rational root.
- A nonsingular conic over Q with one rational point has infinitely many <= same argument.
- Fermat: x^4 + y^4 = z^4 has no positive integer solutions <=> rational points of x^4 + y^4=1 are {(±1,0),(0,±1)}.
- Rational points of x^4 + y^4=17 are (±2,±1) and (±1,±2) <= [7].
- For any fixed d >= 4 and a in Q^×, x^d + y^d = a has finitely many rational points <= Mordell conjecture (see Example 1.3).

[p. 2] **§1.2. Projective space.** For a field k and n in Z_(>=0):

(1.2.a) A^n(k) := k^n; P^n(k) := (k^(n+1) - {0})/k^×.

- (a_0,...,a_n) ~ (λa_0,...,λa_n) for λ in k^×; class (a_0:...:a_n).
- Points with a_i != 0 have a unique representative with coordinate i equal to 1 => P^n(k) is covered by n+1 overlapping copies of A^n(k).
- P^n(R) and P^n(C) are compact for the topology from the Euclidean topologies on the affine charts.
- Two distinct lines in P^2(k) meet in exactly one point.

[p. 2–3] **§1.3. Projective varieties.** Polynomials f_1,...,f_m in k[x_1,...,x_n] define X in A^n with

(1.3.a) X(k) := {a in A^n(k) : f_1(a)=...=f_m(a)=0}.

Some definitions of variety impose additional conditions, e.g. not a union of two strictly smaller varieties (p. 2, n. 1).

- Homogeneity (all monomials of equal total degree; e.g. x_0^5 x_1^2 - x_0^4 x_1^3 + 9x_1^7 of degree 7) makes f(a)=0 invariant under scaling.
- Homogeneous f_1,...,f_m in k[x_0,...,x_n] define X in P^n with

(1.3.b) X(k) := {(a_0:...:a_n) in P^n(k) : f_1(a)=...=f_m(a)=0}.

- The n+1 affine patches of X arise by setting x_i=1 in the f_j <= projective affine charts.

[p. 3] **§1.4. Smooth varieties.** A variety Y in A^n cut out by f_1,...,f_(n-r) is obviously smooth of dimension r if for every field extension L ⊃ k and every a in Y(L),

(1.4.a) rank ((∂f_i/∂x_j)(a)) = n-r, where the matrix is in M_(n-r,n)(L).

X affine or projective is smooth of dimension r if it admits a cover by subvarieties isomorphic to such Y (precise covering notion not given in the paper).
- For X smooth of dimension r over R (respectively C), X(R) (respectively X(C)) is a smooth R-manifold (respectively C-manifold) of dimension r <= implicit-function Jacobian criterion.

[p. 3] **§1.5. Genus of a curve.**
- X smooth projective of dimension 1 over Q, geometrically connected (over an algebraically closed extension, nonempty and not a disjoint union of two strictly smaller varieties).
- X(C) is a compact connected Riemann surface <= smoothness, projectivity, geometric connectedness.
- X(C) as a real manifold is compact connected oriented of dimension 2, homeomorphic to a g-holed torus for g in Z_(>=0) <= classification of such manifolds. g is the genus of X.

[p. 3] **Remark 1.1.** g also equals the dimension of holomorphic 1-forms on X(C); algebraically one may use Kähler differentials or dim H^1(X, O_X).

[p. 3] **Example 1.2 (The Riemann sphere).** X=P^1 => X(C)=P^1(C)=C ∪ {inf}, homeomorphic to a sphere <= inverse stereographic projection. Thus g=0.

[p. 3] **Example 1.3 (Plane curves).** If X in P^2 is a smooth projective curve defined by a degree d homogeneous polynomial,

(1.5.a) g=(d-1)(d-2)/2.

[p. 3] **Example 1.4 (Conic sections).** A nondegenerate conic is a smooth degree 2 curve in P^2; g=0 <= Example 1.3.

[p. 3–4] **Example 1.5 (Elliptic curves).** An elliptic curve is a smooth degree 3 curve y^2 z - x^3 - Axz^2 - Bz^3=0 in P^2 with A,B in Q. Setting z=1 gives the affine patch y^2=x^3+Ax+B. g=1 <= Example 1.3.

[p. 4] **Example 1.6 (Hyperelliptic curves).** Let f(x) in Q[x] be nonconstant with no repeated factors. Then y^2=f(x) defines a smooth curve in A^2, isomorphic to an affine patch of a smooth projective geometrically connected curve X. If deg f=2g+1 or 2g+2, then X has genus g.

[p. 4] **Remark 1.7.** Determining rational points on a general curve reduces to the problem for a smooth projective geometrically connected curve (cf. [16, Remark 2.3.27]).

[p. 4] **§1.6. Mordell conjecture** ([13], first proved in [6]). Let X be a smooth projective geometrically connected curve of genus g over Q. If g > 1, then X(Q) is finite. Proof outline in §§2–5.

[p. 4] **Remark 1.8.** Qualitative classification:
- g=0: X(Q) infinite if nonempty; lines and conics (every genus 0 curve is isomorphic to one of these, p. 4, n. 2).
- g=1: X(Q) can be finite or infinite; elliptic curves, ...
- g>1: X(Q) finite; plane curves of degree >= 4, ...

[p. 4] **Remark 1.9.** All three proofs (Faltings [6], Vojta [18], Lawrence–Venkatesh [12]) generalize from Q to number fields (finite extensions of Q, e.g. Q(sqrt(5))).

[p. 5] **Remark 1.10.** Lawrence–Venkatesh is the first complete p-adic proof. Chabauty [4] proves Mordell under the additional hypothesis rank J(Q) < g. Kim [9,10] replaces J by the nilpotent fundamental group of X; this approach with well-known conjectures implies Mordell. It has explicitly determined X(Q) for some X beyond previous methods [2], and may work for every X of genus > 1.

[p. 5] **Remark 1.11.** All proofs so far are ineffective in the sense that they do not prove an algorithm exists taking the defining polynomials of X of genus > 1 and returning all of X(Q); at best they give a computable upper bound on #X(Q) in terms of X (see [15]).

### 2. Overall strategy of the Lawrence–Venkatesh proof

[p. 5] X smooth projective geometrically connected over Q with genus > 1.

(1) X(Q) --KP--> {curves} --H^1_et--> {Q_p-representations of G_Q}.

The last two sets consist of isomorphism classes. KP sends x to Y_x, the fiber of a surjective morphism Y -> X from a 2-dimensional variety (§3; [14]); H^1_et sends a curve to its étale cohomology (§4). Write 𝒱 for their composition.

- X(Q) finite <= 𝒱 has finite image and finite fibers (§5).

### 3. A family of curves

[p. 6] **§3.1. Fundamental group of a punctured Riemann surface.** Let X be a compact Riemann surface of genus g.

(3.1.a) π_1(X) ≃ ⟨a_1,b_1,...,a_g,b_g | [a_1,b_1]...[a_g,b_g]⟩,

where [a,b]:=aba^(-1)b^(-1).
- X is homeomorphic to a 4g-gon with appropriate edge identifications => (3.1.a) <= Seifert–van Kampen. Equivalently quotient the free group on 2g generators by the normal subgroup generated by the product of g commutators.
- For B a finite subset of X of size r, more generally

(3.1.b) π_1(X-B) ≃ ⟨a_1,b_1,...,a_g,b_g,c_1,...,c_r | [a_1,b_1]...[a_g,b_g] c_1...c_r⟩.

[p. 6] **§3.2. Analytic construction of a family of ramified covers.**
- Fix X and a finite group G. For x in X, a surjection α: π_1(X-{x}) -> G defines a finite covering space of X-{x}.
- Complete it to a finite ramified cover Y_(x,α) -> X, branches possibly joining over x.
- Finitely many α <= π_1(X-{x}) finitely generated, G finite.
- Eliminate dependence on a particular α by

(3.2.a) Y_x := disjoint union_(α) Y_(x,α).

This is a disconnected ramified cover of X. In the variant of [12] G has trivial center and α ranges over conjugacy classes of surjections; the isomorphism type of Y_(x,α) depends only on the conjugacy class (p. 6, n. 3).
- Y_x varies continuously with x; total space Y is a 2-dimensional compact complex manifold with proper submersion φ: Y -> X, φ^(-1)(x)=Y_x.

[p. 6] **§3.3. An algebraic family of curves.**
- For X smooth projective connected over C, Y_(x,α) -> X arises from an algebraic morphism of algebraic curves <= Riemann existence theorem.
- A 2-dimensional variety Y with φ: Y -> X has the disconnected curves (3.2.a) as fibers.
- If X is defined over Q then φ can be defined over Q <= sufficiently canonical construction. This is a Kodaira–Parshin family (details in [12, §7], not proved here).

[p. 7] **Remark 3.1.** X is both the base of Y -> X and the curve of which each fiber Y_x is a ramified cover.

### 4. Galois representations

[p. 7] **§4.1. The field of p-adic numbers.** Let p be prime.

(4.1.a) Z_p := inverse limit_n Z/p^n Z; Q_p := Frac(Z_p).

- Elements of Z_p are sequences (a_1,a_2,...) with a_n in Z/p^n Z, compatible under the reduction Z/p^(n+1) Z -> Z/p^n Z (a_(n+1) |-> a_n). E.g. (3 mod 5, 13 mod 5^2, 38 mod 5^3, ...) in Z_5.
- Z_p is a domain of characteristic 0. For n >= 1, π_n: Z_p -> Z/p^n Z, (a_i) |-> a_n, is surjective, ker π_n=p^n Z_p; ker π_1=pZ_p is its unique maximal ideal and Z_p/pZ_p=F_p.
- The π_n^(-1)(a), n >= 1, a in Z/p^n Z, form a topology basis; Q_p has the unique group topology with Z_p as open subgroup carrying its topology.

[p. 7] **Remark 4.1.** Equivalent construction:
- |p^n a/b|_p := p^(-n) for a,b,n in Z and p ∤ a,b.
- Complete Q under |·|_p to obtain Q_p; extend |·|_p to Q_p.
- Z_p={x in Q_p : |x|_p <= 1}; the absolute-value metric gives the topologies of Z_p and Q_p.

The inverse limit works with infinitely many congruences simultaneously in characteristic 0, with analogues of real analysis. Number fields such as Q are global fields; Q_p is a local field.

[p. 7–8] **§4.2. The absolute Galois group of Q.**
- bar(Q) is the subfield of C of zeros of nonzero polynomials in Q[x] (algebraic closure).
- K ⊃ Q in bar(Q) is finite if dim_Q K is finite, and Galois if generated by all zeros of a collection of polynomials in Q[x]. Over arbitrary k require distinct zeros in bar(k) (p. 8, n. 4).
- Q(cuberoot(2)) is not Galois; Q(cuberoot(2), e^(2πi/3)cuberoot(2), e^(4πi/3)cuberoot(2)) is. bar(Q) is the union of its finite Galois subextensions K.
- Gal(K/Q) is the automorphisms of K fixing Q pointwise (automatic over Q, p. 8, n. 5). Set G_Q := Gal(bar(Q)/Q).
- Restrict each automorphism to each finite Galois K; conversely a compatible family defines an automorphism of bar(Q) =>

(4.2.a) G_Q ≃ inverse limit_(finite Galois K ⊃ Q) Gal(K/Q).

The inverse limit gives G_Q a topology.

[p. 8] **Remark 4.2.** For any field F one can similarly construct bar(F) and the topological group G_F.

[p. 8] **§4.3. Global p-adic Galois representations.** For a finite-dimensional Q_p-vector space V of dimension r, Aut V ≃ GL_r(Q_p) with its topology induced by Q_p. A Q_p-representation of G_Q is such a V with Q_p-linear action whose homomorphism ρ: G_Q -> Aut V is continuous.

[p. 8] **§4.4. The cyclotomic character.** For m a positive integer,

(4.4.a) μ_m := {z in bar(Q) : z^m=1}.

- μ_m is cyclic of order m under multiplication, hence a free Z/mZ-module of rank 1, with G_Q-action.
- Fix prime p. T := inverse limit_n μ_(p^n) under ζ |-> ζ^p is free of rank 1 over Z_p, with G_Q-action.
- V := T ⊗_(Z_p) Q_p is 1-dimensional, with continuous G_Q-action <= definitions. This representation is the cyclotomic character.

[p. 9] **§4.5. Galois representations associated to elliptic curves.** Let E be an elliptic curve over Q.
- E is a group variety; E × E -> E gives an abelian group E(bar(Q)), so e.g. 3P:=P+P+P.
- For each m >= 1, E[m] := {P in E(bar(Q)) : mP=0} is free of rank 2 over Z/mZ.
- T_p E := inverse limit_n E[p^n] under P |-> pP is free of rank 2 over Z_p (Tate module).
- V_p E := T_p E ⊗_(Z_p) Q_p has dimension 2. G_Q acts continuously on E[p^n], T_p E and V_p E by the action on E(bar(Q)) => V_p E is a 2-dimensional Q_p-representation.

[p. 9] **§4.6. Galois representations associated to higher-genus curves.** For X smooth projective geometrically connected of genus g over Q, X has no group law X × X -> X if g != 1, but its Jacobian J does. The construction in §4.5 gives a 2g-dimensional Q_p-representation V_p J of G_Q.

[p. 9] **§4.7. Galois representations from étale cohomology.** For X a smooth projective variety over Q and i in Z_(>=0), H^i(X_(bar(Q)), Q_p) is a Q_p-representation of G_Q (étale cohomology is not defined in the paper).

[p. 9] **Example 4.3.** For an elliptic curve E, H^1(E_(bar(Q)), Q_p) is dual to V_p E. For X,J as in §4.6, H^1(X_(bar(Q)), Q_p) is dual to V_p J.

[p. 9] **§4.8. Semisimple representations.** Let V be a Q_p-representation of G_Q.
- Irreducible iff V != 0 and no invariant subspace W with 0 ⊊ W ⊊ V.
- Semisimple iff a direct sum of irreducibles.
- Maschke's theorem [17, §1.4, Theorem 2]: every C-representation of a finite group is semisimple. This fails for F_p-representations of finite groups of order divisible by p and need not hold for Q_p-representations of G_Q (Example 4.4).

[p. 9] **Example 4.4.**
- Let χ: G_Q -> Q_p^× be the cyclotomic character. log_p: Q_p^× -> Q_p (multiplicative to additive; [11, IV.2]) gives a nontrivial continuous homomorphism λ := log_p ∘ χ: G_Q -> Q_p.
- On V := Q_p ⊕ Q_p (column vectors) let g in G_Q act by the matrix with rows (1, λ(g)), (0, 1).
- The only invariant subspace of V is Q_p ⊕ 0 => V is not semisimple. [note: the source says "only invariant subspace"; the statement concerns nonzero proper invariant subspaces, since 0 and V are also invariant.]

[p. 10] **§4.9. The absolute Galois group of Q_p.**
- Z -> Z_p injective extends uniquely to Q -> Q_p and nonuniquely to bar(Q) -> bar(Q_p); fix one such embedding.
- G_(Q_p) := Gal(bar(Q_p)/Q_p) injects into G_Q by σ |-> σ restricted to bar(Q) <= bar(Q_p) generated by bar(Q) and Q_p. Its image is a decomposition group, identified with G_(Q_p).
- |·|_p extends uniquely to bar(Q_p); bar(Z_p) := {x in bar(Q_p) : |x|_p <= 1} is a subring with unique maximal ideal m := {x in bar(Q_p) : |x|_p < 1}; bar(Z_p)/m = bar(F_p).
- G_(Q_p) preserves |·|_p, hence acts on bar(F_p). The induced homomorphism onto G_(F_p) has kernel I_p (inertia):

(4.9.a) 1 -> I_p -> G_(Q_p) -> G_(F_p) -> 1, with G_(Q_p) ⊂ G_Q.

- Frob_p in G_(F_p) is x |-> x^p on bar(F_p). It generates a dense subgroup <= generates each finite quotient Gal(F_(p^n)/F_p). Frob_p also denotes any lift to G_(Q_p) or its image in G_Q.

[p. 10] **§4.10. Local Galois representations.** Let p,q be primes. A Q_p-representation V of G_(Q_q) is a finite-dimensional Q_p-vector space with continuous action of G_(Q_q).
- V unramified iff I_q acts trivially; then its action is described by the single automorphism Frob_q|_V in GL(V) for any lift Frob_q in G_(Q_q) <= (4.9.a), density of Frobenius.
- Given w in Z, such an unramified V is pure of weight w iff the characteristic polynomial of Frob_q|_V lies in Z[x] and all its complex zeros have absolute value q^(w/2).

[p. 10] **§4.11. Properties of representations coming from geometry.**
- For global V, restriction to G_(Q_q) gives V_q for each prime q.
- For a finite set S of primes, V unramified outside S iff V_q unramified for every q not in S.
- For w in Z, such a V pure of weight w iff V_q is pure of weight w for every q not in S.

[p. 10] **Theorem 4.5.** Each representation H^i(X_(bar(Q)), Q_p) as in §4.7 is unramified outside a finite set S and pure of weight i (cf. [5, Théorème 1.6]). Proof not given.

[p. 10–11] **Remark 4.6.** Define X by polynomials over Z; reduction mod ℓ gives a variety over F_ℓ, smooth for all primes ℓ outside a finite set S_0. In Theorem 4.5 one may take S=S_0 ∪ {p}.

[p. 11] **§4.12. Theorem 4.7** (cf. [6, proof of Satz 5]). Fix a nonnegative integer d, a prime p, a finite set S of primes and an integer w. Then the set of isomorphism classes of semisimple d-dimensional Q_p-representations of G_Q unramified outside S and pure of weight w is finite.
- Faltings combines Hermite's finiteness theorem and Chebotarev's density theorem; proof not given here.

### 5. The Lawrence–Venkatesh proof of the Mordell conjecture

[p. 11–12] **§5.1. From rational points to representations.** Let X be smooth projective geometrically connected over Q of genus > 1. Choose G finite suitably for §5.2 ([12] uses G=F_q ⋊ F_q^× for a suitable large prime q). Let φ: Y -> X be the associated Kodaira–Parshin family (§3).
- KP sends each x in X(Q) to the smooth projective curve Y_x := φ^(-1)(x) over Q; H^1_et sends each smooth projective curve C over Q to H^1_et(C_(bar(Q)), Q_p).
- The composition (1) is

(5.1.a) 𝒱: x |-> Y_x |-> V_x := H^1_et((Y_x)_(bar(Q)), Q_p),

where the intermediate and final values denote isomorphism classes.
- All V_x have the same dimension.
- The V_x are semisimple by a difficult theorem of Faltings; to avoid using that theorem Lawrence–Venkatesh independently prove semisimplicity for all but finitely many x in X(Q) using Hodge–Tate weights (p. 11, n. 6; argument not given here). The latter suffices.
- All V_x are unramified outside one S independent of x <= Remark 4.6 with S_0 for the entire family Y -> X.
- All V_x are pure of weight 1 <= Theorem 4.5 with i=1.
- 𝒱 has finite image <= Theorem 4.7 for the common dimension, p, S, w=1, with finitely many exceptional x allowed as in n. 6.
- It remains to show that each isomorphism class has only finitely many preimages.

[p. 12] **§5.2. Variation in a p-adic family of local Galois representations.**
- Extend the local family from rational to p-adic points. For x in X(Q_p) define

(5.2.a) V_x := H^1_et((Y_x)_(bar(Q_p)), Q_p),   𝒱_p: x |-> V_x,

as a Q_p-representation of G_(Q_p).
- The square commutes: X(Q) -> X(Q_p) (inclusion), 𝒱 and 𝒱_p horizontal to global and local isomorphism classes respectively; the right vertical map is restriction from G_Q to G_(Q_p).
- 𝒱 has finite fibers if 𝒱_p has finite fibers <= commutative square and inclusion.
- Relate variation of V_x on X(Q_p) to variation of the Hodge filtration on the corresponding de Rham cohomology <= p-adic Hodge theory.
- The latter variation is governed by solutions of a system of differential equations with coefficients algebraic functions on X over Q <= Gauss–Manin connection.
- The same differential equations govern the variation of the Hodge filtration for the complex projective family Y_C -> X_C.
- Monodromy of the Kodaira–Parshin family over C lower-bounds that variation.
- Topological computation (mapping class groups, Dehn twists, etc.) gives sufficiently large monodromy => enough variation of the local representations, hence finite fibers of 𝒱_p (as asserted in the exposition).
- X(Q) finite <= finite image (§5.1) and finite fibers of 𝒱.

The exposition gives only this chain of implications; the p-adic comparison, differential equations, monodromy computation and quantitative sufficiency argument are not supplied in the source.

[p. 13] **Remark 5.1.** Lawrence–Venkatesh's approach extends beyond rational points on curves: using Bakker–Tsimerman [1], they prove that certain higher-dimensional affine varieties F (moduli spaces of smooth hypersurfaces in projective space) have few integral points, i.e. contained in a subvariety of F of lower dimension.

## Computations

[p. 1–2, 12] No numerical search, range of enumeration or running time reported. Explicit rational points on x^4+y^4=1 and x^4+y^4=17 are cited in §1.1; the monodromy computation is described but not presented in §5.2.

## Remarks

[p. 5] Remark 1.10: Kim's approach may succeed for all X of genus > 1; Remark 1.11: existence of a general algorithm listing all rational points on such a curve is not established by the proofs (see [15]).

## Cites

[p. 13–14] Reference numbers follow the supplied LaTeX-derived Markdown; the PDF uses author–year labels.

- [1] Bakker–Tsimerman 2019: Ax–Schanuel for variations of Hodge structures; integral-point application (Remark 5.1).
- [2] Balakrishnan–Dogra–Müller–Tuitman–Vonk 2019: explicit Chabauty–Kim beyond earlier methods (Remark 1.10).
- [4] Chabauty 1941: Mordell with rank J(Q) < g (Remark 1.10).
- [5] Deligne 1974, Théorème 1.6: purity (Theorem 4.5).
- [6] Faltings 1983, proof of Satz 5: Mordell, finiteness of global representations (Theorem 4.7), semisimplicity (§5.1, n. 6).
- [7] Flynn–Wetherell 2001: rational points on x^4+y^4=17 (§1.1).
- [9] Kim 2005 and [10] Kim 2009: nilpotent fundamental-group approach (Remark 1.10).
- [11] Koblitz 1984, IV.2: p-adic logarithm (Example 4.4).
- [12] Lawrence–Venkatesh 2019-10-25, arXiv:1807.02721v3, §7: Kodaira–Parshin family, semisimplicity and local variation proof (§§3,5).
- [13] Mordell 1922: conjecture (§1.6).
- [14] Parshin 1971: Kodaira–Parshin construction (§2).
- [15] Poonen 2002: algorithmic problem (Remark 1.11).
- [16] Poonen 2017, Remark 2.3.27: reduction to smooth projective geometrically connected curves (Remark 1.7).
- [17] Serre 1977, §1.4, Theorem 2: Maschke's theorem (§4.8).
- [18] Vojta 1991: alternative proof (Remark 1.9).
