L143 | pp 1-4 of 4 | done

# MIT 18.782 Introduction to Arithmetic Geometry, Lecture #8

## Results

[p. 1] §8.1. Completions of Q.

Theorem 8.1. The completion Q̂ of Q with respect to the p-adic absolute value |·|_p is isomorphic to Q_p. More precisely, there is an isomorphism π : Q_p -> Q̂ satisfying |π(x)|_p = |x|_p for all x ∈ Q̂. [note: the quantified domain Q̂ is as printed, although π has domain Q_p.]

[p. 2] Remark 8.2. Z_p, the ring of integers of Q_p, is the topological closure (completion) of Z in Q_p, not the integral closure of Z in Q_p (roots in Q_p of monic polynomials over Z). The latter is countable because there are only countably many integer polynomials, whereas Z_p is uncountable. Z_p is integrally closed in Q_p: every root in Q_p of a monic polynomial over Z_p belongs to Z_p. Thus Z_p contains the integral closure of Z in Q_p and is its completion.

[p. 2] §8.2. Root-finding in p-adic fields.

Lemma 8.3. Let (S_n) be an inverse system of finite nonempty sets with compatible maps f_n : S_(n+1) -> S_n. The inverse limit S = lim_inv S_n is nonempty.

Theorem 8.4. For any f ∈ Z_p[x], the following are equivalent:
- (a) f has a root in Z_p.
- (b) f mod p^n has a root in Z/p^n Z for all n >= 1.

[p. 3] Definition 8.5. Let f ∈ R[x] have degree at most d and a ∈ R. The (degree d) Taylor expansion of f about a is

(8.5.a) f(x) = f_d*(x-a)^d + f_(d-1)*(x-a)^(d-1) + ... + f_1*(x-a) + f_0,

with f_0,...,f_d ∈ R.

Definition 8.6. For f(x) = sum_(n=0..d) a_n*x^n ∈ R[x], its formal derivative f' is the polynomial

(8.6.a) f'(x) = sum_(n=1..d) n*a_n*x^(n-1) ∈ R[x].

Lemma 8.7. Let a ∈ R and f ∈ R[x]. Then f(a) = f'(a) = 0 iff a is at least a double root of f, i.e. f(x) = (x-a)^2*g(x) for some g ∈ R[x].

[p. 4] §8.3. Hensel's lemma.

Theorem 8.8 (Hensel's lemma). Let a ∈ Z_p and f ∈ Z_p[x]. Suppose f(a) ≡ 0 (mod p) and f'(a) not ≡ 0 (mod p). Then there is a unique b ∈ Z_p with f(b) = 0 and b ≡ a (mod p).

## Notation

[p. 1] R (real field in §8.1) is the completion of Q for |·|_inf. Q̂ is the completion of Q for |·|_p; Q_p is the fraction field of Z_p. v_p denotes the p-adic valuation; |·|_p the p-adic absolute value. Z_p^× denotes the units of Z_p.

(8.1.a) Z_p = {x ∈ Q_p : |x|_p <= 1}.

(8.1.b) Each a ∈ Z_p is represented uniquely by a sequence (a_n) of integers a_n ∈ [0,p^n-1] with a_(n+1) ≡ a_n (mod Z/p^n Z).

[p. 2] lim_inv denotes inverse limit; (Z/pZ)[x] is isomorphic to F_p[x]. For §8.2's Taylor expansion and derivative, R denotes a commutative ring with multiplicative identity 1 (footnote 1).

[p. 3] f_i are Taylor coefficients at a (Definition 8.5); f^(n) means n successive formal derivatives (Definition 8.6).

## Proofs

[p. 1] Theorem 8.1.
- For any x ∈ Q_p, x ∈ Z_p or x^(-1) ∈ Z_p <= (8.1.a); it suffices to define a ring homomorphism Z_p -> Q̂.
- Represent a ∈ Z_p by (a_n) as in (8.1.b). For every ε > 0 choose integer N with p^(-N) < ε; then |a_m-a_n|_p < ε for all m,n >= N <= compatible residues. Thus (a_n) is Cauchy in Q for |·|_p.
- Define π(a) as the equivalence class of (a_n) in Q̂; π is a ring homomorphism <= componentwise addition and multiplication of representative sequences.
- If v_p(a) = m, then a_n = 0 for n <= m, and v_p(a_n) = m for all n > m. Thus |a_n|_p is eventually constant and

(8.1.c) |a|_p = lim_(n->inf) |a_n|_p = |π(a)|_p

  <= valuation of representatives and definition of |·|_p on Q̂.
- Extend π from Z_p to Q_p by π(x^(-1)) = π(x)^(-1) for all x ∈ Z_p. Consistent on Z_p^× because π is a ring homomorphism. [note: as printed, this prescription does not explicitly exclude x = 0.]
- The resulting field homomorphism π : Q_p -> Q̂ is injective. To show it is an isomorphism, suffice to show Q_p complete, permitting the embedding Q̂ -> Q_p <= Corollary 7.17.
- Let (x_n) be Cauchy in Q_p. Fix ε > 0; choose N so |x_n-x_N|_p < ε for all n >= N. Then |x_n|_p <= max_(n<=N) |x_n|_p + ε, so (x_n) is bounded.
- For some fixed power p^r of p, y_n = p^r*x_n ∈ Z_p for every n.
- For each integer i >= 1 choose N so |y_n-y_N| < p^(-i) for all n >= N; hence v_p(y_n-y_N) >= i. [note: absolute-value subscript p is absent in this displayed inequality in the source.]
- Let a_i be the unique integer in [0,p^i-1] with y_n ≡ a_i (mod Z/p^i Z) for all n >= N. Necessarily a_(i+1) ≡ a_i (mod p^i).
- The sequence (a_1,a_2,...) defines a ∈ Z_p <= (8.1.b). By construction y_n -> a and x_n -> a/p^r. Thus Q_p is complete.

Consequence: equivalently define Q_p as the completion of Q for |·|_p and Z_p by (8.1.a), or Z_p as the completion of Z for |·|_p.

[p. 2] Remark 8.2. Countability argument and integrally closed assertion retained in Results; no separate proof of integral closedness is supplied.

[p. 2] Lemma 8.3.
- If every f_n is surjective, choose any s_1 ∈ S_1 and for n >= 1 any s_(n+1) ∈ f_n^(-1)(s_n). Then (s_n) ∈ S.
- Otherwise put T_(n,n) = S_n and for m > n let

(8.3.a) T_(m,n) = f_n(f_(n+1)(...f_(m-1)(S_m)...)),

  the image of S_m in S_n.
- For fixed n, ... ⊆ T_(m,n) ⊆ T_(m-1,n) ⊆ ... ⊆ T_(n+1,n) ⊆ T_(n,n) = S_n. All are finite nonempty; all but finitely many inclusions are equalities.
- E_n = intersection_m T_(m,n) is therefore a nonempty subset of S_n.
- Restrict f_n to E_(n+1) -> E_n. The resulting inverse system (E_n) has finite nonempty sets and surjective maps <= stabilization of the images in (8.3.a).
- Apply the surjective case to (E_n); its inverse limit lies in S, so S is nonempty.

[p. 2] Theorem 8.4.
- (a) => (b): apply projection Z_p -> Z/p^n Z to the root and all coefficients of f.
- (b) => (a): let S_n be the roots of f in Z/p^n Z. Restrict reduction maps Z/p^(n+1) Z -> Z/p^n Z to obtain an inverse system (S_n) of finite nonempty sets.
- S = lim_inv S_n ⊆ lim_inv (Z/p^n Z) = Z_p is nonempty <= Lemma 8.3; its elements are roots of f.

[p. 3] Definition 8.5 (existence and uniqueness of coefficients).
- Expand f(y+z) in R[y,z]:

(8.5.b) f(y+z) = f_d(y)*z^d + f_(d-1)(y)*z^(d-1) + ... + f_1(y)*z + f_0(y).
- Coefficients in z uniquely determined; substitute y = a, z = x-a to obtain (8.5.a), with f_i = f_i(a) ∈ R.
- This agrees with the derivative-based Taylor expansion over the real or complex fields.

[p. 3] Definition 8.6 (properties).
- Formal differentiation (8.6.a) satisfies the usual identities:

(8.6.b) (f+g)' = f'+g'.

(8.6.c) (fg)' = f'g+fg'.

(8.6.d) (f ∘ g)' = (f' ∘ g)g'.
- Over a characteristic-zero field,

(8.6.e) f(x) = (f^(d)(a)/d!)*(x-a)^d + ... + (f^(2)(a)/2)*(x-a)^2 + f'(a)*(x-a) + f(a).

  f^(n)(a) is necessarily divisible by n!, so the coefficients lie in R.
- In every characteristic,

(8.6.f) f_0 = f(a), f_1 = f'(a).

[p. 3] Lemma 8.7.
- Reverse: f(x) = (x-a)^2*g(x) => f(a) = 0. By (8.6.c), f'(x) = 2(x-a)*g(x)+(x-a)^2*g'(x) => f'(a) = 0.
- Forward: let d = max(deg f,2); degree d Taylor expansion:

(8.7.a) f(x) = f_d*(x-a)^d + f_(d-1)*(x-a)^(d-1) + ... + f_2*(x-a)^2 + f_1(x)*(x-a) + f_0.

  [note: f_1(x) as printed, although Definition 8.5 uses the constant f_1.]
- f(a) = f'(a) = 0 => f_0 = f(a) = 0 and f_1 = f'(a) = 0 <= (8.6.f).
- Factor:

(8.7.b) f(x) = (x-a)^2*(f_d*(x-a)^(d-2) + f_(d-2)*(x-a)^(d-3) + ... + f_2).

  [note: f_(d-2) in the second term is as printed, inconsistent with the f_(d-1) term of (8.7.a).] This has the required form.

[p. 4] Theorem 8.8.
- Apply Newton's method in Z_p to the approximate root a: let a_1 = a and for n >= 1 define

(1.a) a_(n+1) = a_n-f(a_n)/f'(a_n).
- Induct on n with hypotheses

(1) f'(a_n) not ≡ 0 (mod p),

(2) f(a_n) ≡ 0 (mod p^n).
- From (1), f'(a_n) ∈ Z_p^×, so (1.a) is well-defined and a_(n+1) ∈ Z_p.
- By (1),(2),(1.a),

(2.a) a_(n+1) ≡ a_n (mod p^n).
- Consequently (a_n mod p^n) defines b ∈ Z_p with f(b) = 0 and b ≡ a_1 ≡ a (mod p); equivalently (a_n) is Cauchy in Z_p with limit b.
- Base n = 1: (1),(2) are the theorem's assumptions.
- Inductive step: assume (1),(2) at n. Then f'(a_(n+1)) ≡ f'(a_n) (mod p^n) <= (2.a); reducing mod p, f'(a_(n+1)) ≡ f'(a_n) not ≡ 0 (mod p). Thus (1) at n+1.
- Let d = max(deg f,2); expand f about a_n by (8.5.a). Reverse the order and use (8.6.f):

(2.b) f(x) = f(a_n)+f'(a_n)*(x-a_n)+(x-a_n)^2*g(x), g ∈ Z_p[x].
- Substitute x = a_(n+1): f(a_(n+1)) = f(a_n)+f'(a_n)*(a_(n+1)-a_n)+(a_(n+1)-a_n)^2*g(a_(n+1)).
- By (1.a), f'(a_n)*(a_(n+1)-a_n) = -f(a_n). Thus

(2.c) f(a_(n+1)) = (a_(n+1)-a_n)^2*g(a_(n+1)).
- By (2.a),(2.c), f(a_(n+1)) ≡ 0 (mod p^(2n)). Since 2n >= n+1, f(a_(n+1)) ≡ 0 (mod p^(n+1)); hence (2) at n+1.
- Uniqueness: a_(n+1) (and hence b) is congruent mod p^(n+1) to the unique root of f mod p^(n+1) congruent to a_n mod p^n. The source asserts there can be only one such root since a_n is a simple root of f mod p^n, as (1) implies f'(a_n) not ≡ 0 (mod p^n). [note: the source states this uniqueness step without a separate calculation of the lifts.]

## Computations

[p. 4] No numerical experiment, range of tested instances, or runtime is reported. The constructive algorithm is Newton iteration (1.a), with well-definedness and congruence guarantees (1),(2),(2.a),(2.c). Root-finding in Z_p thus reduces, under Theorem 8.8's hypotheses, to simple-root finding in F_p and lifting to every p^n.

## Remarks

[p. 4] Stronger Hensel lemmas weaken the hypothesis f'(a) not ≡ 0 (mod p) to allow nonsimple approximate roots. The sequence (a_n) converges to a root of f faster than the induction hypothesis (2) indicates. The problem set is to prove stronger and more effective variants and investigate applications.

## Cites

[p. 1-2] No numbered bibliography. Internal dependencies:
- Corollary 7.17 (preceding lecture): embedding the completion into a complete extension, used in Theorem 8.1.
- Lecture 3: root-finding in (Z/pZ)[x] isomorphic to F_p[x].
