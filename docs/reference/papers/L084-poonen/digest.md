L084 | pp 1-4 of 4 | done

# A local-global principle for densities

## Results
[p. 1] Fix g >= 1, a_j ∈ Z. Seek the density of genus g curves having a Q_v-point at every place v of Q:

(1) y^2 = f(x) = a_(2g+2)*x^(2g+2) + a_(2g+1)*x^(2g+1) + ... + a_2*x^2 + a_1*x + a_0.

[p. 2] **Lemma 1.** Suppose U_inf ⊆ R^d, R_+ * U_inf = U_inf, μ_inf(∂U_inf) = 0. Put U_inf^1 = U_inf ∩ [-1,1]^d, s_inf = 2^(-d)*μ_inf(U_inf^1). For each finite prime p suppose U_p ⊆ Z_p^d, μ_p(∂U_p) = 0; put s_p = μ_p(U_p). Assume

(2) lim_(M->inf) ρ̄({a ∈ Z^d : a ∈ U_p for some finite prime p > M}) = 0.

Define P : Z^d -> 2^(M_Q) by P(a) = {v ∈ M_Q : a ∈ U_v}. Then:

1. sum_(v ∈ M_Q) s_v converges.
2. For every 𝔖 ⊆ 2^(M_Q), ν(𝔖) := ρ(P^(-1)(𝔖)) exists and ν is a measure on 2^(M_Q).
3. ν is concentrated on finite subsets of M_Q: for each finite S ⊆ M_Q,

(3) ν({S}) = prod_(v ∈ S) s_v * prod_(v ∉ S) (1-s_v),

and if 𝔖 ⊂ 2^(M_Q) consists of infinite subsets of M_Q, ν(𝔖) = 0.

**Lemma 2.** Suppose f,g ∈ Z[x_1,...,x_d] are relatively prime. Let S_M(f,g) = {a ∈ Z^d : some finite prime p > M divides both f(a) and g(a)}. Then lim_(M->inf) ρ̄(S_M(f,g)) = 0.

**Remark.** Lemmas 1 and 2 give a formula for the density of a ∈ Z^d with relatively prime f(a),g(a), in terms of the number of common zeros of f(a) ≡ g(a) ≡ 0 in F_p^d for each p. The same applies to {a ∈ Z^d : gcd(f_1(a),...,f_n(a)) = 1} if f_i ∈ Z[x_1,...,x_d] define a subvariety of A_C^d of codimension >= 2. This generalizes [HSM].

[p. 3] **Lemma 3.** Fix g >= 1. Let R_M consist of a = (a_0,...,a_(2g+2)) ∈ Z^(2g+3) for which (1) is a curve X of genus g with X(Q_p) = ∅ for some finite prime p > M. Then lim_(M->inf) ρ̄(R_M) = 0.

**Density and prescribed local failures (unnumbered).** With d = 2g+3, choose U_p (resp. U_inf) to consist of coefficient tuples over Z_p (resp. R) for which (1) has genus g and no Q_p-point (resp. real point). Write s_(g,v) for the corresponding s_v and ρ_g for the density sought in (1). For every g >= 1:

(3.a) ρ_g = prod_(v ∈ M_Q) (1-s_(g,v)) (convergent product).

(3.b) 0 < s_(g,v) < 1 for every v, and 0 < ρ_g < 1.

For every finite S ⊆ M_Q and g >= 1, genus g curves X/Q of form (1) with {v ∈ M_Q : X(Q_v) = ∅} = S exist and have positive density. The method generalizes: for any number field K, finite set S of non-complex places of K and g >= 1, there exists a genus g curve X/K of form (1) with {v ∈ M_K : X(K_v) = ∅} = S.

For g = 0 the prescribed-failure results fail: #S must additionally be even.

## Notation
[p. 1] **Definition.** For v = (v_1,...,v_d) ∈ Z^d, |v| := max_i |v_i|. For S ⊆ Z^d define

(1.a) ρ(S) := lim_(N->inf) #{v ∈ S : |v| <= N}/(2N+1)^d,

if the limit exists. Upper density ρ̄(S) and lower density ρ̲(S) replace lim by limsup and liminf, respectively.

Δ(a_0,...,a_(2g+2)): discriminant of f in (1).

[p. 2] 2^S: power set of S. M_K: places of a number field K; M_Q = {inf} ∪ {p : p prime}. Q_v: completion of Q at v (Q_inf = R). μ_inf: standard Lebesgue measure on R^d; μ_p: Haar measure on Z_p^d of total mass 1. ∂U: boundary of U. U_inf^1, s_v, P, ν: as in Lemma 1.

[p. 3] Pol_n: affine space of polynomials of degree <= n. F̄_p: algebraic closure of F_p. In the proof of Lemma 3, f,g are also used for the two polynomials in the coefficient variables vanishing on V, distinct from their earlier roles as the polynomial in (1) and the genus.

## Proofs
[p. 1] **Introduction and Definition.**
- Genus g in (1) <=> Δ(a_0,...,a_(2g+2)) != 0 (as stated in the paper).
- Excluding the discriminant-zero locus does not change the density <= its density in Z^(2g+3) is zero.
- For finitely many local conditions (e.g. at R, Q_2, Q_17, with no restrictions elsewhere), local probabilities combine independently <= weak approximation.

[p. 2] **Lemma 1.**
- U_inf^1 is measurable <= it is the union of its open interior and a subset of a null set (footnote 1).
- All conclusions <= [PSt, Lemma 20]. [omitted: proof not reproduced in the paper, p. 2]
- The nontrivial hypothesis for infinitely many places is (2).

**Lemma 2.**
- Apply [Ek, Theorem 1.2] to the subscheme of A_Z^d given by f = g = 0 <= Section 3 (p. 3). [omitted: proof of the cited theorem not reproduced in the paper, p. 3]

**Remark (relatively prime values).**
- Lemma 2 supplies the large-prime condition (2) for common divisibility of f(a),g(a); Lemma 1 yields the density from local common-zero counts.
- The codimension >= 2 condition extends this to f_1,...,f_n as stated. [omitted: detailed derivation of the generalization not supplied, p. 2]

[p. 3] **Lemma 3.**
- For p large compared to g, X(Q_p) = ∅ => f(x) mod p is a (non-square) constant times the square of a polynomial <= [PSt, Lemma 15].
- V := Zariski closure of the image of Pol_(g+1) -> Pol_(2g+2), h -> h^2. For g >= 1, codim(V in Pol_(2g+2) = A^(2g+3)) >= 2.
- There exist relatively prime f,g ∈ Z[a_0,...,a_(2g+2)] vanishing on V <= codim >= 2.
- For all but finitely many p, if a ∈ Z^(2g+3) and f(x) mod p is a square in F̄_p[x], then p | f(a) and p | g(a) <= vanishing on V.
- For M large enough to exclude the exceptional primes and the primes not large compared to g, R_M ⊆ S_M(f,g) <= preceding steps (the constant times a square is a square over F̄_p).
- lim_(M->inf) ρ̄(R_M) = 0 <= Lemma 2.
- Footnote 2: the image of the squaring map is already Zariski closed; not needed in the proof.

**Density and prescribed local failures.**
- With the above U_v, (2) holds <= Lemma 3.
- (3.a) <= Lemma 1, (3) with S = ∅, and the discriminant-zero locus has density zero.
- 0 < s_(g,v) < 1 for all g >= 1 and all v (asserted easy). [omitted: proof of the strict local bounds not supplied, p. 3]
- 0 < ρ_g < 1 <= (3.a), strict local bounds and convergence in Lemma 1(1).
- Prescribed finite S over Q, with positive density <= Lemma 1, (3) and the strict local bounds.
- Prescribed finite set of non-complex places over K <= generalization of the method. [omitted: details of number-field generalization not supplied, p. 3]
- For g = 0, (2) breaks down; proof of Lemma 3 fails since the image of Pol_1 -> Pol_2 no longer has codimension >= 2. The evenness requirement on #S is stated as known.

## Computations
[p. 3] No numerical computations reported; local probabilities are not explicitly evaluated.

## Remarks
[p. 2] [PSt] applies the method to densities of hyperelliptic curves whose Jacobians have Shafarevich-Tate group of non-square order, if finite.

[p. 3] Section 3 (notes added in revision): [Ek] develops related methods with different applications; Lemma 2 follows from [Ek, Theorem 1.2]. No explicit open conjecture or proposed quantitative improvement.

## Cites
[p. 3] [Ek] Ekedahl 1991: infinite Chinese remainder theorem, Theorem 1.2 implies Lemma 2 for f = g = 0.

[p. 4] [HSM] Hafner, Sarnak and McCurley 1993: relatively prime polynomial values; prior result generalized in the Remark.

[PSt] Poonen and Stoll 1998: The Cassels-Tate pairing on polarized abelian varieties (preprint); Lemma 20 supplies Lemma 1, Lemma 15 supplies the local obstruction in Lemma 3.
