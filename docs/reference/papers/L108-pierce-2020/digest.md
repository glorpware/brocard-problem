L108 | pp 1-28 of 28 | done

# Burgess bounds for short character sums evaluated at forms

## Results

[p. 2] **Condition 1.1 ((Δ,q)-admissible).** Fix a prime q and integer Δ >= 1. A form F in Z[x_1,...,x_n] is (Δ,q)-admissible if, for its reduction f in F_q[x_1,...,x_n], writing f = g^Δ h with g,h in F_q[x_1,...,x_n] and h Δ-th power-free over F_q, there is no A in GL_n(F_q) such that h(x A) belongs to F_q[x_2,...,x_n]. Thus h cannot be made independent of at least one variable by a linear change of variables.

For fixed Δ >= 2, if F = G^Δ H over Z with H Δ-th power-free and nondegenerate under GL_n(Z), admissibility holds for all but finitely many primes q (Lemma 3.4). Example for any D: x_1^D + ... + x_n^D. Such forms are generic among forms of degree <= D since the excluded forms depend on fewer parameters.

[p. 2] **Theorem 1.1.** Let χ be a non-principal multiplicative Dirichlet character of order Δ modulo a prime q, and fix n >= 2. For each r >= 1 define Θ = Θ_(n,r) = floor((r-1)/(n-1)). Let H = (H_1,...,H_n) in R_(>=1)^n, with maximum H_max and minimum H_min. As long as H_max H_min < q^(1+1/(2Θ)), for all degree D (Δ,q)-admissible forms F in Z[x_1,...,x_n], uniformly in N = (N_1,...,N_n), and for every integer r >= 1,

(1.4) |S(F;N,H)| << ||H||^(1-1/(2r)) H_min^(-1/(2r)) q^((nΘ+1)/(4rΘ)) (log q)^(n+1).

The implied constant depends only on D,Δ,n,r and otherwise is independent of F. [note: the source states r >= 1 even when Θ=0, for which these expressions are undefined.]

For n=1 the method with Θ_(1,r)=r recovers (1.1) up to the logarithmic power. Rational functions f_1/f_2 can be treated by regarding them as f_1 f_2^(Δ-1). The upper restriction on the lengths accords with the complementary Fourier method of §8.1.

[p. 2] **Corollary 1.2.** Under Theorem 1.1's hypotheses, let H=(H,...,H) with H < q^(1/2+1/(4Θ)). Then for all degree D (Δ,q)-admissible F in Z[x_1,...,x_n], uniformly in N=(N_1,...,N_n), for every integer r >= 1,

(1.5) |S(F;N,H)| << H^(n-(n+1)/(2r)) q^((nΘ+1)/(4rΘ)) (log q)^(n+1).

The implied constant depends only on D,Δ,n,r and otherwise is independent of F.

[p. 2] **Corollary 1.3.** For each n >= 2 and r >= 1, Theorem 1.1 with n,r provides |S(F;N,H)|=o_(n,r,Δ,D)(||H||) for all H=(H,...,H), H=q^β, if

(1.6) 1/2 - (Θ-1)/(2Θ(n+1)) < β <= 1/2+1/(4Θ),

where Θ=Θ_(n,r)=floor((r-1)/(n-1)). The range contains a nonempty interval β<1/2 as soon as r>=2n-1 (Θ>1). It always requires β>β_n, where

(1.7) β_n=1/2-1/(2(n+1)).

For H=q^(β_n+κ) with small κ, the nontrivial bound ||H|| q^(-δ_n) gives savings approximately δ_n ≈ (n+1)^2 κ^2/(4(n-1)).

[p. 3] **Corollary 1.4.** For each n>=2 and r>=1, Theorem 1.1 with n,r gives |S(F;N,H)|=o_(n,r,Δ,D)(||H||) for all H=(H_1,...,H_n) with H_min H_max < q^(1/2+1/(2Θ)), provided H_min>=||H||^(c_0/n) for some 0<c_0<=1 and ||H||^(1/n)=q^β with

(1.8) 1/2-(c_0 Θ-1)/(2Θ(n+c_0)) < β <= 1/2+1/(4Θ),

where Θ=Θ_(n,r)=floor((r-1)/(n-1)). This range includes a nonempty interval β<1/2 as soon as r >= (1/c_0+1)(n-1)+1, so that c_0 Θ>1. It always requires ||H||^(1/n)=q^β with

(1.9) β > β_(n,c_0)=1/2-c_0/(2(n+c_0)) >= 1/2-1/(2(n+1)).

Alternatively Theorem 1.1 gives a nontrivial upper bound if ||H|| H_min >> q^(n/2+κ) for some small κ. As κ->0 the bound ||H|| q^(-δ_n) has savings approximately δ_n ≈ (n+c_0)^2 κ^2/(4(n-1)). [note: the product restriction in Corollary 1.4 is printed as q^(1/2+1/(2Θ)), whereas Theorem 1.1 uses q^(1+1/(2Θ)); the corollary's stated r threshold and floor condition are retained as printed. See also the use of κ in §7.2.]

## Notation

[p. 1] q prime; χ non-principal multiplicative Dirichlet character of order Δ (zero extended); F a homogeneous form of degree D in n variables over Z. For N,H in R^n, H_i>=1 in Theorem 1.1:

(1.2) S(F;N,H)=sum_(x in Z^n, N_i<x_i<=N_i+H_i for every i) χ(F(x)).

||H||=prod_i H_i (trivial bound for the sum as stated in the paper); H_min=min_i H_i, H_max=max_i H_i. β_n is defined by

(1.3) β_n=1/2-1/(2(n+1)).

[note: with real endpoints the lattice count may exceed the product of lengths.]

[p. 5] Vectors are row vectors; (N,N+H]=prod_i (N_i,N_i+H_i]; vector inequalities, scalar multiplication/division and reductions modulo p are coordinatewise. A<<B means an upper bound by a constant times B; constants may depend on n,r,D,Δ and possibly arbitrarily small ε>0, not N,H,q. Subscripts specify allowable dependence. The bar on a field denotes algebraic closure, k^s its separable algebraic closure; # denotes cardinality. A_k^d denotes affine d-space over k.

[p. 8] d-th power-free over Z: each nonconstant irreducible factor over Z (equivalently over Q by Gauss's lemma) has multiplicity <d. Over a field k: F=c prod_(i=1..ℓ) F_i^(a_i), c in k^×, each a_i<d, with F_i irreducible and pairwise non-associate (no two differ by a unit factor). The perfect d-th power condition allows a nonzero constant factor over k as in Lemma 3.1.

[p. 10] For a permutation π of {1,...,n}, F_π(X_1,...,X_n)=F(X_(π(1)),...,X_(π(n))). Further notation (4.1)-(4.5), (5.5.a), (6.4) is introduced where used.

## Proofs

### §1. Introduction and bounds

[p. 1] Classical input for a non-principal χ modulo a prime q: S(N,H)=sum_(N<m<=N+H) χ(m).

(1.1) |S(N,H)| <<_r H^(1-1/r) q^((r+1)/(4r^2)) log q, every integer r>=1 [Bur57].

- H=q^(1/4+κ), κ>0: |S(N,H)|=o(H) for appropriate r <= (1.1).
- For H=q^(1/4+κ), (1.1) gives savings δ=(4κr-1)/(4r^2); maximizing in r, take nearest integer to 1/(2κ), yielding δ≈κ^2 as κ->0 (p. 2).
- Theorem 1.1 is proved in §§5-7; Corollary 1.2 follows by substituting ||H||=H^n and H_min=H. Corollaries 1.3 and 1.4 are proved in §7.2.
[p. 4]

(1.10) F(x)=prod_(i=1..n) L_i(x), L_i integral linear forms independent over F_q: the special multilinear setting of the prior literature. The paper's result is not restricted to this form. Historical survey §1.3 otherwise not reproduced.

### §2. Method of proof: an overview

[p. 5] Classical one-dimensional Burgess method: dissect into sums of length H/p for primes p of size P, then average the starting positions; positivity permits completing the m-sum modulo q.

(2.1) sum_m max_(k<=2H/P) |S(m,k)|^(2r).

(2.2) sum_(m mod q) |S(m,k)|^(2r).

[p. 6]

(2.3) sum_(x_1,...,x_(2r) in (0,k]) sum_(m mod q) χ(F_x(m)), with F_x(m)=(m+x_1)(m+x_2)^(Δ-1)...(m+x_(2r))^(Δ-1) (alternating exponents).

- (2.2) equals (2.3) by expansion. A non-perfect Δ-th power F_x modulo q gives O(q^(1/2)) by Weil; otherwise O(q). Balancing their contributions chooses P. Menchov-Rademacher passes from (2.2) to (2.1).
- For n dimensions the corresponding estimates are:
(2.4) |S(F;N,H)| << (log P) P^(n-1/(2r)) ||H||^(-1/(2r)) [sum_(m, |m_i|<=2q) max_(k<=2H/P) |S(F;m,k)|^(2r)]^(1/(2r)).
(2.5) sum_(m mod q) |S(F;m,k)|^(2r) <= sum_(x^(1),...,x^(2r) in (0,k]) |sum_(m mod q) χ(F_{x}(m))|.
(2.6) F_{x}(X)=prod_(i=1..2r) F(X+x^(i))^(δ(i)), δ(i)=+1 for odd i, Δ-1 for even i.
(2.7) |sum_(m mod q) χ(F_{x}(m))|.
- The leading form in (2.6) defines a highly singular projective variety, so nonsingular or particular singular Weil estimates [Kat02, RL05, RL06] do not suffice. The stratification instead permits intermediate sizes between O(q^(n/2)) and O(q^n).
- Good(k): tuples {x} with (2.7) <= C q^(n/2); Bad_j(k), 1<=j<=n: tuples with C q^((n+j-1)/2) < (2.7) <= C q^((n+j)/2).
(2.8) sum_(m mod q) |S(F;m,k)|^(2r) <= C #Good(k) q^(n/2) + C sum_(j=1..n) #Bad_j(k) q^((n+j)/2).
- #Good(k)<=||k||^(2r); the other counts need stratification.

[p. 7] **Theorem 2.1.** Let n=2 and r,Δ,D>=1 be fixed. There exist C=C(n,r,D) and C''=C''(n,r,Δ,D) such that for any prime q, any non-principal multiplicative Dirichlet character χ of order Δ modulo q, and any (Δ,q)-admissible F in Z[x_1,x_2], for every tuple k=(k,k),

(2.1.a) #{{x^(1),...,x^(2r)} in (0,k]^(2r): |sum_(m mod q) χ(F_{x}(m))|>C q^((n+j-1)/2)} <= C'' times { k^(4r) if j=0; k^(3r+1) if j=1; k^(2r) if j=2 }.

- This is the n=2 equal-sided illustration of Theorem 4.4. For j=1, r>=2 gives generic square-root cancellation since 3r+1<4r.
- [note: the stated Theorem 2.1 does not explicitly restrict deg F or k<=q, although Theorem 4.4 and its setup involve D and k<=q.]

For a subscheme X of A_(F_q)^R of codimension ϖ, U the sum of degrees of its irreducible components, B_i subsets of F_q, B=prod_(i=1..R) B_i,

(2.9) I_X(B)=#(X(F_q) intersect prod_(i=1..R) B_i).

Trivially I_X(B)<=||B||=prod_i |B_i|. In dimension R=2, codim X=1, a bound ||B||^(1/2) need not hold: for |B_1|≈1 and |B_2| large, X can lie along the B_2 direction, so I_X(B)>>|B_2|=||B|| |B_1|^(-1)≈||B||. For

(2.10) 1<=|B_1|<=...<=|B_R|<inf,

(2.11) I_X(B)<=U ||B|| |B_1|^(-1)...|B_ϖ|^(-1) [Xu18, Lemma 1.7].

Hence stratification saves only shortest sides in general. Section 6 must reorder side lengths before using (2.11).

### §3. Preliminaries

[p. 8] **Lemma 3.1.** Let k be a field and k^s its separable algebraic closure (k^s=bar(k) if k is perfect, in particular finite). For any F in k[x_1,...,x_n], F is a perfect d-th power over k up to a nonzero multiplicative constant iff it is a perfect d-th power over k^s. Likewise F is d-th power-free over k iff it is d-th power-free over k^s.

- Power-free over k^s => power-free over k immediately.
- Write F=c prod_i F_i^(a_i) with a_i<d and F_i pairwise non-associate irreducibles. Over k^s, each F_i=prod_(j=1..b_i) G_(i,j) with distinct non-associate irreducibles <= [Xu18, Lemma 3.15(2)] (square-free).
- For distinct i,i', F_i and F_i' share no factor over k^s <= [Xu18, Lemma 3.15(3)]. Therefore all G_(i,j) are pairwise non-associate.
- F=c prod_(i,j) G_(i,j)^(a_i), all exponents <d => F power-free over k^s.
- If F is a perfect d-th power over k^s then every a_i divisible by d, so F=c G^d over k with G=prod_i F_i^(a_i/d). The converse for a perfect d-th power follows by extension (up to the constant as in the statement).

[p. 8] **Lemma 3.2** ([Xu18, Lemma 3.20]). Let F in Z[x_1,...,x_n], x=(x_1,...,x_n) a row vector of indeterminates. Equivalent:
1. There exists 0!=m in bar(Q)^n with F(x)≡F(x+m).
2. There exists 0!=m in Z^n with F(x)≡F(x+m).
3. There exists A in GL_n(Z) with F(x A) in Z[x_2,...,x_n].
4. As a morphism A_Z^n -> A_Z^1, F factors through a linear map A_Z^n -> A_Z^(n-1): an integral n×(n-1) matrix B and f in Z[x_2,...,x_n] exist with F(x)≡f(x B).
5. For almost all primes q (all but finitely many), the reduction of F modulo q is invariant under some nontrivial translation in bar(F_q)^n.
6. For infinitely many primes q, the reduction of F modulo q is invariant under some nontrivial translation in bar(F_q)^n.

- Quoted from Xu; no proof in this paper.

[p. 8] **Lemma 3.3.** Let k be a perfect field, F in k[x_1,...,x_n], with deg F<char k if char k>0. Let x=(x_1,...,x_n) be the row vector of indeterminates. Equivalent:
1. There exists 0!=m in bar(k)^n with F(x)≡F(x+m).
2. There exists 0!=m in k^n with F(x)≡F(x+m).
3. There exists A in GL_n(k) with F(x A) in k[x_2,...,x_n].
4. As a morphism A_k^n -> A_k^1, F factors through a linear map A_k^n -> A_k^(n-1): an n×(n-1) matrix B over k and f in k[x_1,...,x_n] exist with F(x)≡f(x B). [note: the source specifies f in k[x_1,...,x_n] in (4), although the proof uses f in k[x_2,...,x_n].]

[p. 9] Proof (1)=>(2):
- Take m≠0 with m_1≠0 WLOG; iteration gives F(x+t m)-F(x)≡0 for t in Z (or the prime field k_0 when char k>0).
- In char 0 infinitely many roots; in char p>0, t^p-t divides the polynomial in t, whose degree is <p. Hence in bar(k)[x,t],
(3.1) F(x+t m)-F(x)=0.
- Let E=k(m_1,...,m_n). Since k perfect, E/k separable, so some t in E has Tr_(E/k)(t) !=0. Componentwise trace v=Tr_(E/k)(t m/m_1) in k^n is nonzero.
- For each σ in Gal(E/k), F(x+σ(t m/m_1))≡F(x) <= (3.1) and coefficients in k. Consequently F(x+Tr_(E/k)(t m/m_1))≡F(x) <= composing translations. [note: the paper writes Gal(E/k) for a separable E not assumed normal.]
- (2)=>(3): by iteration and degree as above F(x+t m)=F(x). GL_n(k) acts transitively on nonzero vectors (extend each to a basis), so choose A with m=(1,0,...,0) A. Then G(x)=F(x A) obeys G(x+(1,0,...,0))=G(x).
(3.2) G(x_1,x_2,...,x_n)-G(0,x_2,...,x_n)
has every integer as root in x_1 (in char>0 every element of k_0).
- In char 0 (3.2) identically zero by infinitely many roots; in char p>0 it is divisible by x_1^p-x_1, so degree <p implies identically zero. Thus F(x A)=G(0,x_2,...,x_n) in k[x_2,...,x_n].
- (3)=>(4): F(x A)=f(x_2,...,x_n) => F(x)=f((x A^(-1))_2,...,(x A^(-1))_n). Take B the last n-1 columns of A^(-1).
- (4)=>(1): nontrivial kernel of B:k^n->k^(n-1) gives 0!=m in k^n, m B=0; F(x)=f(x B)=f((x+m)B)=F(x+m), which gives (2) and (1).

[p. 9] **Lemma 3.4.** Fix Δ>=1. Let F in Z[x_1,...,x_n] factor as F=G^Δ H with G,H in Z[x_1,...,x_n], H Δ-th power-free over Z, and H nondegenerate over Z (no A in GL_n(Z) with H(x A) in Z[x_2,...,x_n]). Then for all but finitely many primes q, F is (Δ,q)-admissible.
[p. 10]
- Reduce F,G,H to f,g,h in F_q[x_1,...,x_n]. h Δ-th power-free outside finite Q_1 <= [Xu18, Lemma 3.22].
- Since H is nondegenerate, h invariant under a nonzero translation in bar(F_q)^n only for a finite set Q_2 <= Lemma 3.2(3),(6).
- Let Q_3={primes q<=deg F}. Outside Q_1 union Q_2 union Q_3, f=g^Δ h with h Δ-th power-free and no change of variables in GL_n(F_q) removing an indeterminate <= Lemma 3.3(3); hence Condition 1.1. The specific implication used does not actually need q>deg F.

[p. 10] **Lemma 3.5.** Fix Δ>=1 and prime q. For a (Δ,q)-admissible form F, F_π is (Δ,q)-admissible for every permutation π of n elements.
- From f=g^Δ h get f_π=g_π^Δ h_π. Permutation preserves Δ-th power-freeness.
- h_π can be made independent of one variable by GL_n(F_q) iff h can (compose invertible changes). Thus admissibility preserved.

### §4. The stratification of complete character sums

[p. 10] For n,r>=1, set

(4.1) θ_j = {0 if j=0; j floor((r-1)/(n-1)) if 1<=j<=n-2; r-1 if j=n-1; nr if j=n}.

Using dimension 2r in place of Xu's r gives

(4.2) θ_1=floor((2r-1)/(2n-2))=floor((r-1)/(n-1)),

and θ_j=j θ_1 for 1<=j<=n-1 in the comparison with Xu; in particular θ_(n-1)=floor((2r-1)/2)=r-1. Xu permits θ_j>=jθ_1; this slight increase does not improve the application substantially by (7.14). [note: the exact θ_(n-1) in (4.1) need not equal (n-1)θ_1; (4.2) is only meaningful for n>1.]

[p. 11] **Theorem A** ([Xu18, Theorem 1.1]). Fix integers n,r,Δ,D>=1. There exist integers C=C(n,r,D)>=1, C'=C'(n,r,Δ,D)>=1, and a finite set S=S(n,r,Δ,D) of primes as follows.

Let κ be a finite field, bar(κ) its algebraic closure. For each 1<=i<=2r let χ_i:κ^×->C^× be a multiplicative character (χ_i(0)=0), d_i=ord(χ_i) | Δ>0, and let F_i in κ(x_1,...,x_n) be a d_i-th power-free rational function of degree <=D such that

(4.3) T_(F_i)={m in bar(κ)^n : F_i(x)≡F_i(x+m)}

is finite for every i. Define

(4.4) S(x^(1),...,x^(2r))=sum_(m in κ^n) prod_(i=1..2r) χ_i(F_i(m+x^(i))).

Whenever char κ notin S, there are subschemes A_κ^(2nr)=X_0 superset X_1 superset ... superset X_n such that for each 1<=j<=n:
1. Sum of degrees of irreducible components of X_j <= C'.
2. dim X_j <= 2nr-θ_j, θ_j from (4.1).
3. |S(x^(1),...,x^(2r))| <= C (#κ)^((n+j-1)/2) for every tuple in A^(2nr)(κ) \ X_j(κ).
- Quoted from [Xu18]; its proof's four ingredients and bootstrapping are described in §4.4.

[p. 11] **Remark 4.1.1.** X_j may depend on F_i, but C,C',θ_j depend only on their maximum degree D (with the other parameters fixed). C=(4r(D+1)+1)^n <= [Kat01, Thm. 11] as cited in [Xu18,p.3] with 2r instead of r. C' (and C'' below) depends only on n,r,D,Δ and is not explicitly determined, see [Xu18,p.3], Corollary 4.3.
- Although principal χ_i was not excluded explicitly, it would force d_i=1, F_i constant by power-freeness, hence T_(F_i) infinite, impossible under Theorem A or Corollary B.

For 1<=k_1<=...<=k_n<inf define

(4.5) B_(n,r,j)(k)=
- 1, j=0;
- k_1^(θ_j)=k_1^(j floor((r-1)/(n-1))), j=1,...,n-2;
- k_1^(θ_(n-1))=k_1^(r-1), j=n-1;
- (k_1...k_(n/2))^(2r), j=n and n even;
- (k_1...k_((n-1)/2))^(2r) k_((n+1)/2)^r, j=n and n odd.

For θ_n=nr, Xu's original notation n_0,η corresponds to nr=(n/2)2r (n even: n_0=n/2, η=0) or nr=((n-1)/2)2r+r (n odd: n_0=(n-1)/2, η=r), with dimension parameter 2r.

[p. 11] **Corollary B** ([Xu18, Corollary 1.8]). Fix integers n,r,Δ,D>=1. There exist integers C=C(n,r,D)>=1, C'=C'(n,r,Δ,D)>=1 and finite set S=S(n,r,Δ,D) of primes. Let κ be a finite field with algebraic closure bar(κ). For each 1<=i<=2r let χ_i:κ^×->C^× be a multiplicative character extended by χ_i(0)=0, d_i=ord(χ_i) | Δ>0, and let F_i in κ(x_1,...,x_n) be a d_i-th power-free rational function of degree <=D with T_(F_i) as in (4.3) finite for every i. Let B_i subsets of κ with 1<=|B_1|<=...<=|B_n|<inf, B=prod_(i=1..n) B_i subset κ^n. Whenever char κ notin S, for every 1<=j<=n,

[p. 12]

(4.6) # { (x^(1),...,x^(2r)) in B^(2r): |S(x^(1),...,x^(2r))| > C (#κ)^((n+j-1)/2) } <= C' ||B||^(2r) B_(n,r,j)(|B_1|,...,|B_n|)^(-1).

- Quoted; use (2.11) for X_j of Theorem A, in the box consisting of 2r copies of each B_i in order. The codimension bounds give (4.5).

[p. 12] **Theorem 4.1.** Let κ=F_q with q prime. Theorem A holds on replacing the hypothesis that for each 1<=i<=2r the form F_i is d_i-th power-free and T_(F_i) is finite by: each form F_i is (d_i,q)-admissible and deg F_i<q.
- Proof in §4.4 below.

[p. 12] **Corollary 4.2.** Let κ=F_q, q prime. Corollary B holds on replacing the hypothesis that for each 1<=i<=2r the form F_i is d_i-th power-free and T_(F_i) is finite by: each form F_i is (d_i,q)-admissible.
- Proof in §4.3.

[p. 12] **Corollary 4.3.** Given n,r,Δ,D in either Corollary B or Corollary 4.2, one may take S=S(n,r,Δ,D) empty at the expense of replacing C'=C'(n,r,Δ,D) by a possibly larger C''=C''(n,r,Δ,D).
- Proof in §4.3.

[p. 12] **Theorem 4.4.** Fix integers n,r,Δ,D>=1. There are constants C=C(n,r,D), C''=C''(n,r,Δ,D) as follows. Fix prime q, let χ be a multiplicative Dirichlet character of order Δ modulo q, F in Z[x_1,...,x_n] (Δ,q)-admissible, F_{x}(X) as in (2.6). For every 1<=j<=n and tuple k=(k_1,...,k_n) in Z^n with 1<=k_1<=...<=k_n<=q,

(4.7) # { (x^(1),...,x^(2r)) in (0,k]^(2r): |sum_(m mod q) χ(F_{x}(m))| > C q^((n+j-1)/2) } <= C'' ||k||^(2r) B_(n,r,j)(k)^(-1),

B_(n,r,j)(k) defined by (4.5).
- In (4.4) take F_i=F of degree D, χ_i=χ for odd i, conjugate χ for even i, and B_i=(0,k_i]. Then (2.6) yields precisely the sum (4.4), and (4.7) <= Theorem 4.1 and Corollaries 4.2,4.3. [note: the statement itself does not explicitly say deg F=D, though the preceding application does.]

[p. 12] **Remark 4.2.1.** Trivial upper bound in (4.7): ||k||^(2r). For r>=n, the exponent floor((r-1)/(n-1)) in B_(n,r,1) is positive, so among tuples {x} in (0,k]^(2r), violations of square-root cancellation number O(||k||^(2r) k_1^(-1)); this is a saving as long as k_1 is at least a positive power of ||k||.
- (4.7) applies (2.11) in R=2nr with each side (0,k_i] repeated 2r times. For j<=n-1, θ_j<=2r: only factors of k_1 saved. For j=n, θ_n=nr: factors of k_i for 1<=i<=ceil(n/2) are saved. This explains (4.5).
(4.8) ||k||^(2r) B_(n,r,j)(k)^(-1) >= 1.

[p. 13] **Remark 4.2.2.** Conjecturally larger θ_j might strengthen Theorem 4.4; even the conjecturally best values do not significantly change the main result (§8.2). Necessarily θ_n<=nr, hence θ_j<=nr for j<=n in the stratification.
- Xu proves for all finite extensions k/κ and tuples outside X_n(k), |S_k(x^(1),...,x^(2r))|<=C (#k)^(n-1/2), with sum over m in k^n and each χ_i replaced by χ_i composed with N_(k/κ).
- All tuples with |S_k|>C (#k)^(n-1/2) must lie in X_n(k).
- Consider x^(j)=x^(j+r), j=1,...,r: (#k)^(nr) such tuples, each with |S_k|=(#k)^n as asserted in the paper, >C (#k)^(n-1/2) for sufficiently large #k.
- Thus dim X_n>=nr and codim bound θ_n<=nr. [note: the asserted full sum value ignores potential zeros and relies on cancellation of paired characters; it is retained as printed.]

### §4.3. Deduction of the corollaries

[p. 13] Proof of Corollary 4.2:
- Theorem 4.1 => Corollary 4.2 as Theorem A => Corollary B. If deg F_i>=char κ for some i, use the trivial bound for all tuples in A^(2nr)(κ):
(4.9) |S(x^(1),...,x^(2r))| <= (#κ)^(2nr)=q^(2nr)<=D^(2nr).
- Enlarge C' to at least D^(2nr); use (4.8). No deg F_i<q restriction remains.

Proof of Corollary 4.3:
- For q in S(n,r,Δ,D), trivial bound C' (#B)^(2r)<=C' q^(2nr) on RHS of (4.6).
- Replace C' by C''(n,r,Δ,D)=max{ C', q^(2nr): q in S(n,r,Δ,D) }. Then (4.6) holds with S empty. The proof uses the analogue of (4.8) for B.

### §4.4. Proof of Theorem 4.1

[p. 13] Write F_i=G_i^(d_i) tilde(F_i) with tilde(F_i) d_i-th power-free. Admissibility and deg F_i<q give finite T_(tilde(F_i)). The proof of Xu needs power-free plus finite translation set only for one initial counting input; replace that input by Proposition 4.5.

(4.10) S(x^(1),...,x^(2r))=sum_(m in κ^n) prod_(i=1..2r) χ_i(F_i(m+x^(i))).

For tuples (m^(1),...,m^(2s)) in κ^(2ns), i=1,...,2r define

(4.10.a) T_i(m^(1),...,m^(2s))=sum_(x in κ^n) χ_i(F_(i,{m})(x)),

F_(i,{m})(x)=prod_(j=1..s) F_i(m^(j)+x) prod_(j=s+1..2s) F_i(m^(j)+x)^(d_i-1).

The four ingredients from [Xu18]:
- (I) Prop. 1.2: moment identity
(4.11) sum_((x^(1),...,x^(2r)) in κ^(2nr)) |S(x^(1),...,x^(2r))|^(2s) = sum_((m^(1),...,m^(2s)) in κ^(2ns)) prod_(i=1..2r) T_i(m^(1),...,m^(2s)).
- [p. 14] LHS=M_κ(r,s); define M_k(r,s) over finite extensions k/κ by replacing χ_i by χ_i composed with norm N_(k/κ).
- (II) Prop. 1.5: relates M_k(r,s) over finite extensions to dim X_j.
- (III) Prop. 1.6(a): number of tuples m in k^(2ns) for which F_(i,{m}) is a perfect d_i-th power in bar(k)(x_1,...,x_n) is O((#k)^(ns)).
- (IV) Prop. 1.6(b): uniformly in finite extensions and tuples, if F_(i,{m}) is not a perfect d_i-th power in bar(k)(x_1,...,x_n),
(4.12) sum_(x in k^n) χ_i(N_(k/κ)(F_(i,{m})(x)))=O((#k)^(n-1/2)).
- Initial savings for T_i except O((#k)^(ns)) exceptional tuples <= (III),(IV); use trivial O((#k)^n) on exceptions.
- (4.11) transfers average savings for T_i to M_k(r,s), (II) to lower codim X_j. Each T_i is itself a sum of the shape (4.10) with appropriate parameters; apply this stronger stratification to T_i and bootstrap to the final result.
- Only the first use of (III), [Xu18, §2.3], requires F_i d_i-th power-free and finite T_(F_i). Proposition 4.5 under admissibility and deg F_i<q replaces (III); hence Theorem A and Corollary B follow under the new hypotheses. The rest of the cited bootstrap proof is not reproduced in the paper.

[p. 14] **Proposition 4.5.** Let κ=F_q with q prime and fix a rational function F in κ(x_1,...,x_n), (d,q)-admissible, with deg F<q. Fix s in N. For each finite extension k/κ, the number of tuples (m^(1),...,m^(2s)) in k^(2ns) for which F_{m}(x) is a perfect d-th power over bar(κ) is at most O((#k)^(ns)).
- Factor F=G^d tilde(F) with G,tilde(F) in κ(x_1,...,x_n), tilde(F) d-th power-free and deg tilde(F)<char κ.
- Admissibility => no A in GL_n(F_q) with tilde(F)(x A) in F_q[x_2,...,x_n]. Hence Lemma 3.3 applies as in the source since deg tilde(F)<q: T_(tilde(F))={0}, in particular finite. [note: Proposition 4.5 states rational functions although Condition 1.1 and Lemma 3.3 are stated for polynomials/forms.]
- Apply the following quoted lemma.

[p. 14] **Lemma 4.6** ([Xu18, Lemma 3.16]). Fix r,D>=1. There exists C_0=C_0(r,D) as follows. Let κ be a finite field and κ_0 its prime field. Let H in κ(x_1,...,x_n) be a d-th power-free rational function of degree <=D with T_H={m in bar(κ)^n:H(x)≡H(x+m)} finite. For any finite extension k/κ and {a_i}_(i=1..2r) subset Z with gcd(d,a_i)=1 for each i, let P_H be the set of tuples (m^(1),...,m^(2r)) in k^(2nr) for which prod_(i=1..2r) H(x+m^(i))^(a_i) is a perfect d-th power over bar(κ). Then

[p. 15]

(4.13) #P_H <= C_0 (#k)^(nr) (#T_H)^r.
- Quoted without proof in the paper.
- Continue Proposition 4.5: for such exponents,
prod_i F(x+m^(i))^(a_i) = prod_i tilde(F)(x+m^(i))^(a_i) [prod_i G(x+m^(i))^(a_i)]^d.
- Thus this product is a perfect d-th power iff the product for tilde(F) is. P_F=P_(tilde(F)), and #P_F<=C_0 (#k)^(nr) by (4.13) since #T_(tilde(F))=1. Use r=s and the exponents 1,d-1 from (4.10.a) to prove Proposition 4.5, completing Theorem 4.1.

### §5. Initiation of the Burgess argument

[p. 15] Use Lemma 3.5 to permute variables without changing admissibility, and assume

(5.1) H_1<=H_2<=...<=H_n,

so H_min=H_1, H_max=H_n. Fix prime p not dividing q, p<=H_min.
- Split into residue classes modulo p: x=a q+p m with a,m in Z^n, 0<=a_i<p, m_i in (N_i',N_i'+H_i'], where N_i'=(N_i-a_i q)/p, H_i'=H_i/p.
- S(F;N,H)=sum_(a mod p) sum_(m in (N',N'+H']) χ(F(a q+p m)) = χ(p^D) sum_(a mod p) S(F;N',H') <= periodicity, homogeneity and multiplicativity.
- |S(F;N,H)|<=sum_(a mod p) |S(F;N',H')|.
- Average over Pset={primes P<p<=2P:p does not divide q}, #Pset>>P/(log P). Choose P with
(5.2) P<=H_i, 1<=i<=n.
(5.3) |S(F;N,H)|<= (#Pset)^(-1) sum_(p in Pset) sum_(a mod p) |S(F;N',H')|.
- N',H' depend on a,p. Next average starting positions and lengths independently of them.

[p. 16] **Lemma 5.1.** For any K<=L,
(5.1.a) |S(F;M,K)|<=2^(2n)||L||^(-1) sum_(m in (M-L,M]) max_(k<=2L) |S(F;m,k)|.
- For m_i<=M_i, inclusion-exclusion:
S(F;M,K)=sum_(δ in {0,1}^n) (-1)^(σ(δ)) S(F;m,M-m+(1-δ)·K), σ(δ)=sum_i δ_i.
- For each i, K_i<=L_i and M_i-L_i<m_i<=M_i imply 0<=M_i-m_i+(1-δ_i)K_i<=2L_i. Thus for such m, |S(F;M,K)|<=2^n max_(k<=2L)|S(F;m,k)|.
- At least L_i/2 integers in (M_i-L_i,M_i], hence at least 2^(-n)||L|| possible m; average to get (5.1.a). [note: the counting assertion uses L_i>=1, as in the application, not stated explicitly in the lemma.]
- Apply Lemma 5.1 to (5.3), L_i=H_i/P>=1:
(5.4) |S(F;N,H)|<= (#Pset)^(-1) sum_(p in Pset) sum_(a mod p) 2^(2n)||H||^(-1) P^n sum_(m in (N'-H/P,N']) max_(k<=2H/P) |S(F;m,k)|.
- Rearrange:
(5.5) |S(F;N,H)|<= (#Pset)^(-1) 2^(2n)||H||^(-1) P^n sum_m A(m) max_(k<=2H/P)|S(F;m,k)|,
where
(5.5.a) A(m)=#{(a,p): p in Pset, a=(a_1,...,a_n), 0<=a_i<p, (N_i-a_i q)/p-H_i/P < m_i <= (N_i-a_i q)/p for i=1,...,n}.

[p. 16] **Lemma 5.2.** A(m) vanishes unless |m_i|<=2q for each i. Moreover, if

(5.6) H_i P<q, 1<=i<=n,

then sum_m A(m)<<P||H|| and sum_m A(m)^2<<P||H||.
- Proof deferred to §7.3.
- Hölder twice in (5.5):
|S(F;N,H)|<< (#Pset)^(-1)||H||^(-1)P^n (sum_m A(m))^(1-1/r) (sum_m A(m)^2)^(1/(2r)) [sum_(m, |m_i|<=2q) max_(k<=2H/P)|S(F;m,k)|^(2r)]^(1/(2r)).
- Lemma 5.2 and #Pset>>P/log P give
(5.7) |S(F;N,H)|<< (log P) P^(n-1/(2r))||H||^(-1/(2r)) [sum_(m, |m_i|<=2q) max_(k<=2H/P)|S(F;m,k)|^(2r)]^(1/(2r)).
- Periodicity permits reducing the inner m-sum to complete residues modulo q (bounded multiplicity).
[p. 17] First estimate the non-maximal moment: S(F;m,k)=sum_(x in (m,m+k])χ(F(x))=sum_(x in (0,k])χ(F(m+x)). Expand, and take absolute values after summing over m:
(5.8) sum_(m mod q)|S(F;m,k)|^(2r) <= sum_(x^(1),...,x^(2r) in (0,k]) |sum_(m mod q) χ(F_{x}(m))|, with F_{x} from (2.6).

### §6. Stratification and a Menchov-Rademacher argument

[p. 17] §6.1. For 1<=k_1<=...<=k_n<=q, let Y_j={{x} in (0,k]^(2r): |sum_(m mod q)χ(F_{x}(m))| > C q^((n+j-1)/2)}, 1<=j<=n. Put Y_0=(0,k]^(2r), Y_(n+1)=empty. Thus Y_0 superset ... superset Y_(n+1), #Y_j<=C''||k||^(2r)B_(n,r,j)(k)^(-1) <= Theorem 4.4 (also trivial for j=0).
- Decompose into disjoint Y_j\Y_(j+1) in (5.8):
(6.1) sum_(m mod q)|S(F;m,k)|^(2r) <= sum_(j=0..n) sum_({x} in Y_j\Y_(j+1)) |sum_(m mod q)χ(F_{x}(m))| <= sum_(j=0..n)(#Y_j) C q^((n+(j+1)-1)/2) <= CC''||k||^(2r) sum_(j=0..n) q^((n+j)/2)B_(n,r,j)(k)^(-1).

**Lemma 6.1.** Fix n,r,D,Δ>=1, prime q, multiplicative Dirichlet character χ of order Δ modulo q. For all degree D (Δ,q)-admissible forms F in Z[X_1,...,X_n] and every k=(k_1,...,k_n) with 1<=k_1<=...<=k_n<=q,

(6.2) sum_(m mod q)|S(F;m,k)|^(2r) <<_(n,r,D,Δ) ||k||^(2r) sum_(j=0..n) q^((n+j)/2) B_(n,r,j)(k)^(-1),

with B from (4.5), implied constant independent of q,χ,F,k.
- This is (6.1).

[p. 18] §6.2. **Proposition 6.2.** If 1<=K_1<=...<=K_n<=q, then

(6.3) sum_(m, |m_i|<=2q) max_(k<=K) |S(F;m,k)|^(2r) <<_(n,r,D,Δ) ||K||^(2r) (log K_n)^(2nr) sum_(j=0..n) q^((n+j)/2) tilde(B)_(n,r,j)(K)^(-1),

with constant depending on n,r,D,Δ but independent of q,χ,K, and

(6.4) tilde(B)_(n,r,j)(K) =
- 1, j=0;
- K_1^(θ_j), j=1,...,n-1;
- (K_1...K_(n/2))^(2r-1), j=n and n even;
- (K_1...K_((n-1)/2))^(2r-1) K_((n+1)/2)^r, j=n and n odd.

Only j=n loses a power (for the first floor(n/2) coordinates) relative to (4.5); in n=1 there is no such decay loss. [note: log K_n=0 at K_n=1 in the literal statement; no adjustment is made.]

[p. 18] §6.3. Proof of Proposition 6.2 (dyadic decomposition):
- Suffices to take K_i=2^(t_i), t_1<=...<=t_n. Fix m and choose a maximizing k<=K.
- Each k_i=sum_(δ_i in D_i) 2^(t_i-δ_i), D_i a set of distinct nonnegative integers δ_i<=t_i. Put t=(t_i), δ=(δ_i); 2^(t-δ) coordinatewise. For δ_i in D_i set (V_(m,δ))_i=2^(t_i-δ_i) v_(m,δ,i), where v_(m,δ,i)=sum_(e_i in D_i, e_i<δ_i) 2^(δ_i-e_i)<2^(δ_i).
- S(F;m,k)=sum_(δ_i in D_i) S(F;m+V_(m,δ),2^(t-δ)) by the dyadic box partition.
- Take absolute values, enlarge the δ ranges to 0<=δ_i<=t_i. Hölder with T=prod_i(t_i+1); enlarge v to all integers 0<=v_i<2^(δ_i):
|S(F;m,k)|^(2r)<=T^(2r-1) sum_(0<=δ_i<=t_i) sum_(0<=v_i<2^(δ_i)) |S(F;m+2^(t-δ)·v,2^(t-δ))|^(2r).
[p. 19]
(6.5) sum_(|m_i|<=2q) max_(k<=K)|S(F;m,k)|^(2r) <= T^(2r-1) sum_(0<=δ_i<=t_i) sum_(0<=v_i<2^(δ_i)) sum_(m,|m_i|<=2q) |S(F;m+2^(t-δ)·v,2^(t-δ))|^(2r).
- By periodicity the last bound is << T^(2r-1) sum_δ ||2^δ|| sum_(m mod q)|S(F;m,2^(t-δ))|^(2r). [note: the following unnumbered display in the paper puts k<=2K on the LHS with the same RHS, whereas (6.5) and the conclusion use k<=K.]

[p. 19] §6.4. Continue Proposition 6.2 (non-maximal bound):
- For fixed δ, order t_i-δ_i via a permutation σ with
(6.6) t_(σ(1))-δ_(σ(1))<=...<=t_(σ(n))-δ_(σ(n)).
- For any x let x_σ=(x_(σ(1)),...,x_(σ(n))). Then
S(F;m,2^(t-δ))=S(F_(σ^(-1));m_σ,2^(t_σ-δ_σ)).
- m_σ still runs over all residue tuples mod q; F_(σ^(-1)) remains admissible by Lemma 3.5. Now apply Lemma 6.1, uniform in F. Also ||2^(t_σ-δ_σ)||=||2^t|| ||2^δ||^(-1).
(6.7) sum_(|m_i|<=2q) max_(k<=K) |S(F;m,k)|^(2r) <<_(n,r,D,Δ) T^(2r-1) sum_δ ||2^δ|| ||2^(t_σ-δ_σ)||^(2r) sum_(j=0..n) q^((n+j)/2) B_(n,r,j)(2^(t_σ-δ_σ))^(-1)
= T^(2r-1)||2^t||^(2r) sum_(j=0..n) q^((n+j)/2) sum_δ ||2^δ||^(-(2r-1)) B_(n,r,j)(2^(t_σ-δ_σ))^(-1)
<= T^(2r)||K||^(2r) sum_(j=0..n) q^((n+j)/2) max_(0<=δ_i<=t_i) {||2^δ||^(-(2r-1)) B_(n,r,j)(2^(t_σ-δ_σ))^(-1)}.
- n=1, θ_1=r: q^(n/2)2^(-δ(2r-1)) + q^n 2^(-δ(2r-1))(2^(t-δ))^(-r) <= q^(n/2)+q^n 2^(-rt)=q^(n/2)+q^n K^(-r).
- For n>=2 apply Lemma 6.3 below to (6.7). Since T^(2r)<=2^(2nr)(log_2 K_n)^(2nr), this yields (6.3).

[p. 19] **Lemma 6.3.** For K=2^t with t_1<=...<=t_n and each δ<=t, let σ order t_σ-δ_σ as in (6.6). Then

(6.3.a) ||2^δ||^(-(2r-1)) B_(n,r,j)(2^(t_σ-δ_σ))^(-1) <=
- 1 if j=0;
- K_1^(-θ_j) if j=1,...,n-1;
- (K_1...K_(n/2))^(-(2r-1)) if j=n, n even;
- (K_1...K_((n-1)/2))^(-(2r-1)) K_((n+1)/2)^(-r) if j=n, n odd.

### §6.5. Proof of Lemma 6.3: rearrangement

[p. 20] Set L=log_2(||2^δ||^(2r-1) B_(n,r,j)(2^(t_σ-δ_σ))) temporarily (the quantity inverted in Lemma 6.3). The cases:
- j=0: B=1 and ||2^δ||^(-(2r-1))<=1.
- 1<=j<=n-1: L=(2r-1)sum_i δ_(σ(i))+θ_j(t_(σ(1))-δ_(σ(1))) = θ_j t_(σ(1))+(2r-1-θ_j)δ_(σ(1))+(2r-1)sum_(i=2..n) δ_(σ(i)) >= θ_j t_(σ(1)) <= use θ_j<=r-1 and δ_i>=0. Hence 2^(-L)<=2^(-θ_j t_(σ(1)))<=2^(-θ_j t_1)=K_1^(-θ_j).
- j=n, n even: L=(2r-1)sum_i δ_(σ(i))+2r sum_(i=1..n/2)(t_(σ(i))-δ_(σ(i))).
- Set Θ_(n,i)=2r for i<=n/2, 0 otherwise.
(6.8) L = sum_i Θ_(n,i)t_(σ(i)) + sum_i (2r-1-Θ_(n,i))δ_(σ(i))
>= sum_i Θ_(n,i)t_(σ(i)) + sum_(i:2r-1-Θ_(n,i)<0)(2r-1-Θ_(n,i))t_(σ(i)) + sum_(i:2r-1-Θ_(n,i)>=0)(2r-1-Θ_(n,i))·0
= sum_(i:2r-1-Θ_(n,i)<0)(2r-1)t_(σ(i)) + sum_(i:2r-1-Θ_(n,i)>=0) Θ_(n,i)t_(σ(i)).
- Because 0<=δ_i<=t_i, negative coefficients use δ=t rather than δ=0; equality can occur with δ_i=t_i for i<=n/2 and δ_i=0 for i>n/2. This explains the maximal-moment loss, which cannot occur for n=1.
- Even n: first sum i<=n/2, second vanishes.

[p. 20] **Lemma 6.4 (Rearrangement inequality).** Let t_1<=...<=t_n be a fixed non-decreasing sequence of real numbers and a_1>=...>=a_n a fixed non-increasing sequence of real numbers. For every permutation σ of {1,...,n} and every 1<=M<=n,

(6.9) sum_(i=1..M) a_i t_i <= sum_(i=1..M) a_i t_(σ(i)).
- Proof in §7.3. [note: as printed the lemma does not require the a_i nonnegative; the truncated-sum reduction in its proof uses that property. The uses here have nonnegative a_i.]

[p. 21] Continue Lemma 6.3:
- Even n: apply (6.9), M=n/2, to (6.8). L >= (2r-1)sum_(i=1..n/2)t_i, so 2^(-L)<=(K_1...K_(n/2))^(-(2r-1)).
- Odd n: L=(2r-1)sum_i δ_(σ(i)) + 2r sum_(i=1..(n-1)/2)(t_(σ(i))-δ_(σ(i))) + r(t_(σ((n+1)/2))-δ_(σ((n+1)/2))). Set Θ_(n,i)=2r for i<= (n-1)/2, Θ_(n,(n+1)/2)=r, Θ_(n,i)=0 for i>(n+1)/2.
- (6.8) with these weights gives L >= (2r-1)sum_(i=1..(n-1)/2)t_(σ(i))+r t_(σ((n+1)/2)).
- Apply (6.9) to this non-increasing weight sequence: L>=(2r-1)sum_(i=1..(n-1)/2)t_i+r t_((n+1)/2).
- Therefore 2^(-L)<=(K_1...K_((n-1)/2))^(-(2r-1)) K_((n+1)/2)^(-r). All cases of Lemma 6.3 proved.

### §7. Conclusion of the Burgess argument

[p. 21] Proof of Theorem 1.1, continued:
- Apply Proposition 6.2 to (5.7) with K=2H/P, H ordered by (5.1), K_n<=H_n<q as stated in paper.
(7.1) |S(F;N,H)|^(2r) <<_(n,r,Δ,D) (log q)^(2r(n+1)) P^(2nr-1)||H||^(-1)(||H||/P^n)^(2r) sum_(j=0..n) q^((n+j)/2) tilde(B)_(n,r,j)(H/P)^(-1)
<= (log q)^(2r(n+1))||H||^(2r-1)P^(-1)q^(n/2) sum_(j=0..n) q^(j/2) tilde(B)_(n,r,j)(H/P)^(-1).
- n=1: θ_0=0, θ_1=r, the j-sum is 1+q^(1/2)(H_1/P)^(-r). Balance with integer P:
(7.2) (1/2) H_1 q^(-1/(2r)) <= P <= H_1 q^(-1/(2r)).
- The paper then recovers |S(F;N,H)|<<||H||^(1-1/r) q^((r+1)/(4r^2)) log q, (1.1). [note: logarithmic power as printed, despite (7.1).]

[p. 22] **Lemma 7.1.** For 1<=K_1<=...<=K_n,
sum_(j=0..n) q^(j/2) tilde(B)_(n,r,j)(K)^(-1) <<_(n,r) 1
precisely when
(7.3) q^(1/2) K_1^(-θ_1)<=1.
Under this assumption the j=0,1 terms dominate.
- Proof in §7.3. [note: “precisely when” and the claimed necessity are as printed; boundedness up to a constant is not identical to the exact inequality (7.3).]
- By (7.1) and Lemma 7.1 assuming (7.3):
|S(F;N,H)|^(2r)<<_(n,r,Δ,D)(log q)^(2r(n+1))||H||^(2r-1)P^(-1)q^(n/2)(1+q^(1/2)(H_1/P)^(-θ_1)).
- Balance j=0 and j=1 with integer P chosen as
(7.4) H_1/(2 q^(1/(2θ_1)))<=P<=H_1/q^(1/(2θ_1)), θ_1=floor((r-1)/(n-1)), n>=2.
- (5.2) P<=H_i is immediate. (5.6) H_iP<q for every i holds if H_n H_1<q^(1+1/(2θ_1)).
- Thus |S(F;N,H)|^(2r)<<_(n,r,Δ,D)||H||^(2r-1) H_1^(-1) q^(n/2+1/(2θ_1))(log q)^(2r(n+1)).
- Take 2r-th roots, substitute H_1=H_min, H_n=H_max, Θ=θ_1:
|S(F;N,H)|<<_(n,r,Δ,D)||H||^(1-1/(2r)) H_1^(-1/(2r)) q^((nθ_1+1)/(4rθ_1))(log q)^(n+1), proving (1.4).

[p. 22] §7.1. Role of stratification.
- If only X_1 known, outside X_1(F_q) get |S(x^(1),...,x^(2r))|<=Cq^(n/2); inside get trivial q^n. Number inside <=C''||k||^(2r) k_1^(-θ_1) for the exceptional tuples by j=1 of (4.7).
- Replace (6.1),(6.2) by sum_(m mod q)|S(F;m,k)|^(2r)<<||k||^(2r) C q^(n/2)+C''||k||^(2r)q^n k_1^(-θ_1). Worst growth q^n combined with least saving k_1^(-θ_1).
- Menchov-Rademacher and subsequent steps give |S(F;N,H)|^(2r)<<(log q)^(2r(n+1))||H||^(2r-1)P^(-1)q^(n/2)(1+q^(n/2)tilde(B)_(n,r,1)(H/P)^(-1)).
- Last factor=1+q^(n/2)(H_1/P)^(-θ_1), choose P=H_1 q^(-n/(2θ_1)), smaller than (7.4). Hence
(7.5) |S(F;N,H)|<<||H||^(1-1/(2r))H_1^(-1/(2r))q^((nθ_1+n)/(4rθ_1))(log q)^(n+1),
worse than Theorem 1.1 by q^((n-1)/(4rθ_1)).

### §7.2. Proof of Corollaries 1.3 and 1.4

[p. 23] Treat simultaneously (c_0=1 for Corollary 1.3).
(7.6) |S(F;N,H)|<<||H||^(1-1/(2r))H_min^(-1/(2r))q^((nΘ+1)/(4rΘ))(log q)^(n+1), Θ=floor((r-1)/(n-1)), r>=1.
- Let ||H||^(1/n)=q^β, H_min >> ||H||^(c_0/n)=q^(c_0β), 0<c_0<=1, n>=2. Specify β<=1/2+1/(4Θ) for Theorem 1.1 as in paper.
- The bound nontrivial when (1-1/(2r)) nβ-c_0β/(2r)+(nΘ+1)/(4rΘ)<nβ, i.e.
(7.7) β>β_(n,r):=(nΘ+1)/(2Θ(n+c_0))=1/2-(c_0Θ-1)/(2Θ(n+c_0)).
- Θ>1/c_0 gives β_(n,r)<1/2. In particular c_0=1: Θ>1 when (r-1)/(n-1)>=2, i.e. r>=2n-1.
- For all r>=1 as stated, 1/2-(c_0Θ-1)/(2Θ(n+c_0)) > 1/2-c_0/(2(n+c_0)) >= 1/2-1/(2(n+1)).
- Express savings in (7.6) (up to its log factor) as ||H||q^(-δ) with
(7.8) δ=(n+c_0)β/(2r)-(nΘ+1)/(4rΘ).
- Approximate Θ=(r-1)/(n-1) (exact n=2, good for large r). Then δ=f_(a,b,c)(r)=a/r-(br-c)/(r(r-1)), a=(n+c_0)β/2, b=n/4, c=1/4.
- Stationary value:
(7.9) r=(a-b)^(-1){(a-c) ± sqrt((a-c)^2-(a-c)(a-b))}.
- For r>0 at the desired maximum require a-b>0, i.e.
(7.10) β>β_(n,c_0):=n/(2(n+c_0))=1/2-c_0/(2(n+c_0)).
- Set β=β_(n,c_0)+κ for small κ>0. Then δ=δ_n(κ)≈(n+c_0)κ/(2r)-1/(4rΘ) by (7.8).
- Choose integer nearest r≈(n-1)/(κ(n+c_0)) by (7.9) as κ->0. Using Θ≈r/(n-1), r->inf,
(7.11) δ_n≈(n+c_0)^2 κ^2/(4(n-1)).
- Alternative formulation in paper:
||H|| H_min >> ||H||^(1+c_0/n) >> (q^(n(1+c_0/n)))^(1/2-c_0/(2(n+c_0))) = q^(n/2+c_0(1-c_0)/(2(n+c_0))).
- Hence a nontrivial bound for ||H||H_min>>q^(n/2+κ) for small κ. [note: the exponent in the displayed equality is printed as n/2+c_0(1-c_0)/(2(n+c_0)); the exact algebra of the preceding power yields n/2. The κ in the exponent threshold for the product and the increment of β are not distinguished in the concluding statement. The strict vs weak upper endpoints in Theorem 1.1 and the corollaries are retained.]

### §7.3. Proof of technical lemmas

[p. 24] Proof of Lemma 5.2 (based on [HB13, §4], related to [HBP15, Pie16]):
- First property (support |m_i|<=2q) follows from A(m)'s definition (5.5.a) as stated in the paper; A(m) a nonnegative integer so sum_m A(m)<=sum_m A(m)^2. [note: support as stated presupposes a suitable reduction of the starting points modulo q; the definition alone with arbitrary N does not imply it.]
- Expand second moment:
(7.12) sum_m A(m)^2 = sum_m # {p,p',a,a': m_i <= (N_i-a_i q)/p < m_i+H_i/P, m_i <= (N_i-a_i' q)/p' < m_i+H_i/P for all i}
<< (prod_i H_i/P) # {p,p',a,a': 0<=|(N_i-a_i q)/p-(N_i-a_i' q)/p'|<=H_i/P for all i}
= ||H|| P^(-n) sum_(p,p' in Pset) M(p,p') (up to the implied constant),
where M(p,p') counts pairs a,a' with 0<=a_i<p, 0<=a_i'<p' satisfying the indicated difference inequalities.
- p=p': |(N_i-a_i q)-(N_i-a_i' q)|<=p H_i/P<=2H_i, so |a_i-a_i'|<=2H_i/q<2, using H_i<q. For each a at most 3^n choices of a', giving M(p,p)<<P^n and sum_(p=p' in Pset) M(p,p')<<P^(n+1).
- p!=p': for each i Bertrand gives a prime l_i with q/H_i<l_i<=2q/H_i (H_i<q). Let M_i=floor(N_i l_i/q) or floor(N_i l_i/q)+1, so l_i does not divide M_i, |N_i l_i/q-M_i|<=1, |N_i-q M_i/l_i|<=q/l_i.
- Thus M(p,p')<<# {a,a': |(q M_i/l_i-a_i q)/p-(q M_i/l_i-a_i' q)/p'|<=H_i/P+q/(l_i p)+q/(l_i p') for all i}
<<# {a,a': |(p'-p)M_i-(a_i p'-a_i' p)l_i|<=12P for all i}.
- Given p,p' and integer δ, for each i at most one pair a_i,a_i' in their prescribed ranges has a_i p'-a_i' p=δ (distinct primes).
- Hence sum_(p!=p' in Pset) M(p,p')<<# {p!=p' in Pset, u=(u_1,...,u_n), |u_i|<=12P: M_i(p'-p) ≡ u_i (mod l_i) for every i}.
- l_i does not divide M_i, so for each i the residue of p'-p modulo l_i is uniquely determined. Since P<l_i by (5.6), the paper takes this to determine p'-p uniquely in Z, hence p' after freely choosing p. Counting u then gives sum_(p!=p') M(p,p')<<P^(n+1). [note: with |p'-p|<P and l_i>P the interval may contain two representatives of a residue; the source's uniqueness claim is retained, and bounded multiplicity suffices for its order bound.]
- Insert both cases in (7.12): sum_m A(m)^2<<||H||P, and likewise first moment, finishing Lemma 5.2.

[p. 24] Proof of Lemma 6.4:
- Reduce to permutations preserving {1,...,M}, equivalently M=n: for i<=M with σ(i)>M, t_i<=t_(σ(i)), hence the paper asserts these indices contribute no more to LHS than RHS. [note: the argument as printed does not establish this for negative a_i.]
[p. 25]
(7.13) Choose σ minimizing a_1 t_(σ(1))+...+a_n t_(σ(n)), breaking ties by the greatest number of fixed points.
- If σ not identity, choose least i with σ(i)!=i. Then σ(i)>i, t_(σ(i))>=t_i; let k satisfy σ(k)=i, then k>i and a_k<=a_i.
- (t_(σ(i))-t_i)(a_i-a_k)>=0, so a_i t_(σ(i))+a_k t_i >= a_i t_i+a_k t_(σ(i)).
- Define σ'(u)=u for u<=i, σ'(k)=σ(i), σ'(u)=σ(u) for remaining u>i, u!=k. The displayed inequality shows (7.13) does not increase; σ' also minimizes but has at least one more fixed point, contradiction.
- Thus σ identity minimizes (7.13), giving the rearrangement inequality in the paper.

[p. 25] Proof of Lemma 7.1:
(7.14) 1+sum_(j=1..n-1) q^(j/2)K_1^(-θ_j)
=1+sum_(j=1..n-2)q^(j/2)K_1^(-jθ_1)+q^((n-1)/2)K_1^(-(r-1))
<=1+sum_(j=1..n-1)(q^(1/2)K_1^(-θ_1))^j,
θ_1=floor((r-1)/(n-1)).
- θ_(n-1)=r-1 >= (n-1)floor((r-1)/(n-1))=(n-1)θ_1. Under (7.3) j>=2 terms dominated by j=0,1. If (7.3) fails, the middle expression is >>1 as stated.
- j=n, n even>=2:
q^(n/2)(K_1...K_(n/2))^(-(2r-1)) <= q^(n/2)K_1^(-(2r-1)n/2) <= (q^(1/2)K_1^(θ_1))^n,
using K_i>=K_1 and (2r-1)n/2 >= n(r-1)/(n-1) >= nθ_1.
- j=n, n odd>=3:
q^(n/2)(K_1...K_((n-1)/2))^(-(2r-1)) K_((n+1)/2)^(-r) <= q^(n/2)K_1^(-((2r-1)(n-1)/2+r)) <= (q^(1/2)K_1^(θ_1))^n,
since (2r-1)(n-1)/2+r >= n(r-1)/(n-1) >= nθ_1 for n>=2.
- In both cases the source concludes <<1 under (7.3), proving Lemma 7.1. [note: the last powers of K_1 in both displayed upper bounds are printed with +θ_1, while the immediately preceding negative powers and exponent comparisons give -θ_1, which is the sign needed with (7.3).]

### §8. Appendix

[p. 25] §8.1. Fourier methods for incomplete sums that are not short.
- When each H_i>>q^(1/2), complete the sum:
S(F;N,H)=sum_(a mod q) χ(F(a)) sum_(x in Z^n, x_i in (N_i,N_i+H_i]) 1_(x≡a mod q).
- Orthogonality: 1_(x≡a mod q)=q^(-n) sum_(k mod q) e_q(k·(x-a)).
[p. 26]
- The paper writes
(8.1.a) S(F;N,H)=q^(-n) sum_(k mod q) sum_(a mod q) χ(F(a)) e_q(-k·a) Ξ_1(a_1/q)...Ξ_n(a_n/q),
where Ξ(α)=min{H_i,||α||^(-1)}, ||α|| distance to nearest integer.
- Under suitable smoothness of F over F_q, seek a Weil-strength estimate O(q^(n/2)) on the inner mixed character sum for generic k; this is deep, cf. [Kat06]. Expected resulting estimate O(q^(-n/2)||H||+q^(n/2)(log q)^n), stated to be o(||H||) when all H_i>>q^(1/2). Hybrid methods for sides on both sides of q^(1/2) relate to [Pie06, HBP12]. [note: (8.1.a) is printed as an equality with weights depending on a_i/q and the min expression instead of the Fourier coefficients depending on k_i/q; it is retained. The claimed little-o for merely >>q^(1/2) also lacks a quantitative growing margin over the logarithmic factor.]

[p. 26] §8.2. Conditional results: assuming a stronger stratification result.
- Currently θ_0=0, θ_n=nr; for 1<=j<=n-1 the paper writes
(8.1) θ_j=j floor((r-1)/(n-1))≈j (r-1)/(n-1).
[note: for j=n-1, (4.1) uses r-1 rather than j floor((r-1)/(n-1)).]
- Suppose Theorem A (and the admissible version, Theorem 4.1 and corollaries) could take
(8.2) θ_j^sharp=jr, 1<=j<=n,
linear interpolation between endpoints; almost achieved for n=2.
- Then Theorem 4.4 holds with B^sharp_(n,r,j)(k) for 0<=j<=n and k_1<=...<=k_n:
  - 1 if j=0;
  - (k_1...k_(j/2))^(2r) if j>=1 even;
  - (k_1...k_((j-1)/2))^(2r) k_((j+1)/2)^r if j>=1 odd.
- Repeating the argument with this B^sharp gives the analogue of (7.1):
(8.3) |S(F;N,H)|^(2r)<<_(n,r,Δ,D)(log q)^(2r(n+1))||H||^(2r-1)P^(-1)q^(n/2) sum_(j=0..n) q^(j/2) tilde(B)^sharp_(n,r,j)(H/P)^(-1),
where for k ordered:
  - tilde(B)^sharp=1, j=0;
  - (k_1...k_(j/2))^(2r-1) if j>=1 even;
  - (k_1...k_((j-1)/2))^(2r-1) k_((j+1)/2)^r if j>=1 odd.
- With H_1<=...<=H_n choose integer P with H_1/(2q^(1/(2r-1)))<=P<=H_1/q^(1/(2r-1)), balancing j=0 and j=2.
- Then q^(j/2)tilde(B)^sharp_(n,r,j)(H/P)^(-1)<=1 for j=0,...,n <= ordering and definition.
[p. 27]
- (8.3) gives |S(F;N,H)|<<_(n,r,Δ,D)||H||^(1-1/(2r)) H_1^(-1/(2r)) q^((nΘ^sharp+1)/(4rΘ^sharp))(log q)^(n+1), with Θ^sharp=(2r-1)/2=r-1/2.
- Nontrivial for H satisfying analogues of (1.6),(1.8) with Θ^sharp instead of Θ. As n->inf, quantify near β_n=1/2-1/(2(n+1)): for β=β_n+κ, savings ||H||q^(-δ) with δ=(n+1)κ/(2r)-1/(4rΘ^sharp)≈(n+1)κ/(2r)-1/(4r^2).
- Max δ≈(n+1)^2κ^2/4 at r≈1/(κ(n+1)).
- This conditional stratification improves savings near β_n but not the threshold β_n. Even the strongest possible codimensions θ_j^flat=nr for every 1<=j<=n would not substantially improve the bound or change β_n; paper states analogous computations without giving them.

## Computations

[p. 23] No numerical experiments or computer calculations are reported. The symbolic optimization of r and savings is in (7.7)-(7.11), with the conditional optimization on pp. 26-27 in §8.2.

## Remarks

[p. 4] Open question: for arbitrary (Δ,q)-admissible forms F, obtain a nontrivial bound when every H_i is as short as q^(1/4+κ), κ>0 (the classical Burgess threshold). This is already achieved in special multilinear and binary quadratic cases, not established here in general.

[p. 5] A subsequent paper is announced for mixed sums sum_(x in (N,N+H]) e(g(x))χ(F(x)) with real polynomial g and arbitrary admissible F.

[p. 11-13] Remark 4.1.1: C' and C'' not explicitly computed; Remark 4.2.2: stronger stratification codimensions may be sought, with nr an upper limit. See exact remarks and proofs above. The full stratification, not just its first exceptional stratum, is what saves the factor in (7.5).

[p. 25-27] §8.1 proposes complementary Fourier and hybrid methods. §8.2 shows that improved stratification alone, even at its conjectural best, does not move β_n.

## Cites

[p. 1-28] Source citation keys retained; only references used in mathematical arguments or method comparisons above:
- [Bur57] Burgess 1957: classical Burgess bound (1.1).
- [Xu18] Xu 2018: Lemma 1.7 box count (2.11); Lemma 3.15(2),(3) square-freeness and disjoint factorization over separable closure; Lemmas 3.20,3.22 translation equivalences and reduction of power-freeness; Theorem 1.1 and Corollary 1.8 stratification; Propositions 1.2,1.5,1.6(a),(b), §2.3 moment bootstrap; Lemma 3.16 perfect-power tuple count.
- [Kat01] Katz 2001: Theorem 11, explicit constant C in Remark 4.1.1.
- [Kat02] Katz 2002; [RL05] Rojas-León 2005; [RL06] Rojas-León 2006: scope of earlier nonsingular and singular Weil estimates, obstacle in §2.
- [GM10] Gallagher–Montgomery 2010; [HB13] Heath-Brown 2013; [Pie16] Pierce 2016: Burgess method in §§5-7; [HB13, §4] support and multiplicity argument in Lemma 5.2, related to [HBP15] Heath-Brown–Pierce 2015 and [Pie16].
- [Men23] Menchov 1923; [Rad22] Rademacher 1922: dyadic maximal-moment device (§6).
- [Kat06] Katz 2006: example of deep Weil-strength bound for multivariate mixed character sums (§8.1).
- [Pie06] Pierce 2006; [HBP12] Heath-Brown–Pierce 2012: related hybrid regimes (§8.1).

[p. 28] References and affiliations only; omitted as directed by the protocol.
