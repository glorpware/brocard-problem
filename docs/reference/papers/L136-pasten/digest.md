L136 | pp 1-24 of 24 | done

# Extensions of Büchi's higher powers problem to positive characteristic

## Results

[p. 2]

**Theorem A (Büchi's problem in characteristic zero).** Let K be a function field in one variable over an algebraically closed field k of characteristic zero, or the field of meromorphic functions over k=C. Let n>=2 be an integer. There exists M depending only on K,n such that if F ∈ K[X] \ k[X] is monic of degree n and F(b) is an n-th power in K for at least M values b ∈ k, then F is an n-th power in K[X].

[p. 3]

**Theorem 1.** Let K be a function field in one variable of genus g_K over an algebraically closed field k of characteristic p>0. Let n>=2 be an integer and assume

p > M := 4n(n-1) max{g_K-1,0}+11n^2-10n-3.

For any monic F ∈ K[X] \ k[X] of degree n the following are equivalent:
(i) F(1),...,F(M) are n-th powers in K;
(ii) F(m) is an n-th power in K for each m=1,2,...;
(iii) F is an n-th pseudo-power (Definition 4.5).

[p. 4]

**Theorem 2.** Let n>=2 be an integer, p>11n^2-10n-3 a prime and q a power of p. There is no algorithm that, given a system S of equations a_1 X_1^n+...+a_r X_r^n=b with coefficients a_i,b ∈ F_p[t], decides whether S has a solution in F_q(t).

**Theorem 3.** Let K be a function field of genus g_K over an algebraically closed field k, C its associated smooth projective curve. Let n>=2 and M be positive integers with

M > 4n max{g_K-1,0}+11n-3.

Let F ∈ K[X] \ k[X] be monic of degree n. Write F=PH, P ∈ k[X] monic, H ∈ K[X] monic and not divisible by any nonconstant polynomial in k[X]. Let G_1,...,G_l ∈ K[X] be the distinct monic irreducible factors of H and k_1,...,k_l>=1 with H=prod_(j=1..l) G_j^(k_j). If char K=p>0, assume each G_j (1<=j<=l) is separable over K and G_j ∉ K^p[X]. Let µ>=max_j k_j be an integer and β_1,...,β_M distinct elements of k. If for every 1<=i<=M the zero multiplicity of F(β_i) ∈ K at every point p ∈ C(k) is divisible by µ (µ divides inf by convention), then µ=k_1=...=k_l and H=G^µ where G=G_1...G_l.

[p. 17]

**Theorem 5.1.** There is a positive-existential L_(t,n)-formula µ_n[x,y,z] with free variables x,y,z depending only on n such that, if char κ=p>M:=11n^2-10n-3, then µ_n defines multiplication in κ(t): κ(t) |= µ_n[f,g,h] iff fg=h.

**Corollary 5.2.** If p>M and q is a power of p, the positive existential theory of F_q(t) over L_(t,n) is undecidable. Hence no algorithm decides whether a given finite system of equations

a_1 X_1^n+...+a_r X_r^n+c_1 Y_1+...+c_k Y_k=b

with a_i,c_i,b ∈ F_p[t] and unknowns X_i,Y_i has a solution in F_q(t).

## Notation

[p. 5]

K=k(C), C smooth projective, k algebraically closed, char k=p>=0, g=g_K. For a point p ∈ C(k), choose uniformizer t_p; v_p=ord_p:K->Z ∪ {inf}. (The letter p also denotes characteristic.)

(2.a) h_K(f)=sum_(p ∈ C(k)) -min{0,v_p(f)}, degree of pole divisor; equals degree of zero divisor if f!=0.

h_K([x_0:...:x_n])=sum_(p ∈ C(k)) -min{v_p(x_0),...,v_p(x_n)}, independent of representatives; h_K(f)=h_K([1:f]).

[p. 6] Kbar algebraic closure, α ∈ Kbar nonconstant, L/K a finite algebraic extension containing α, C_L smooth projective with L=k(C_L), genus g_L; π_L:C_L->C.

(1) v_q(f)=e_q v_p(f), f ∈ K, q ∈ C_L(k), p=q|K, e_q ramification index.

(2) [L:K] v_p(f)=sum_(q ∈ π_L^(-1)(p)) v_q(f), f ∈ K.

h(α)=h_L(α)/[L:K]=(1/[L:K]) sum_(q ∈ C_L(k)) -min{0,v_q(α)}; independent of L by (1), [5], Ch. II §1. h_K(f)=h(f) for f ∈ K. h([α_0:...:α_n])=h_L([α_0:...:α_n])/[L:K], independent of representatives and choice of L containing all α_i.

For A(X)=a_n X^n+...+a_0 ∈ K[X], a_n!=0, v_p(A)=min{v_p(a_0),...,v_p(a_n)}; h(A)=h_K([a_0:...:a_n])=-sum_p v_p(A).

(3) v_p(AB)=v_p(A)+v_p(B), A,B ∈ K[X], p ∈ C(k) (Gauss's lemma).

(4) h(AB)=h(A)+h(B), by (3).

(5) h(A)=deg A * h(α) if A irreducible in K[X], α a zero of A (roots conjugate, equal height).

For finite S̃ ⊆ C_L(k), β ∈ L nonzero, v_q^+(β)=max{0,v_q(β)}; Nbar_(L,S̃)(β)=sum_(q ∈ C_L(k) \ S̃) min{1,v_q^+(β)}, counts distinct zeros outside S̃.

[p. 7] Nbar_(L,S̃)(β)<=h_L(β). Nbar_(S̃)(β)=Nbar_(L,S̃)(β)/[L:K]<=h(β), normalized truncated counting function. For S on C use L=K. Write Nbar when S empty. L(D) denotes the Riemann-Roch space for divisor D; (α)_inf is pole divisor.

[p. 8] A ∈ K[X] monic separable (= without repeated roots), A=A_1...A_m product of distinct monic separable irreducible polynomials in K[X]; pairwise distinct roots u_j ∈ Kbar, 1<=j<=deg A. Δ_A(u_i)=prod_(j!=i)(u_i-u_j).

[p. 12] In §4 char K=p>0, k algebraically closed. For G=a_d X^d+...+a_0 ∈ K[X] and positive integer w, define G^[w]=a_d^w X^d+...+a_0^w. For tuple W=(w_1,...,w_r) of positive integers, G^[W]=prod_(i=1..r) G^[w_i], |W|=sum_i w_i (length). In applications w_i=p^(e_i), e_i>=0. Not to be confused with ordinary G^|W|.

[p. 13] Frobenius factorization: expression F=P prod_(i=1..c) G_i^[W_i] from Proposition 4.4.

[p. 16] In §5 κ is a field of characteristic p>0, k its algebraic closure, t transcendental over κ (hence over k), K=k(t), n>=2. |= means satisfaction. Unary predicate P_n(f) holds in κ(t) iff f is an n-th power in κ(t) (only image, not graph of power map). L_(t,n)={0,1,+,=,P_n,t·}; t· interpreted as multiplication by t, no general multiplication symbol.

[p. 17]

(10) (·)^(l):K[X]->K[X], F -> F^(l)=t^(l deg F) F(X/t^l), l ∈ Z.

(a_0 X^n+a_1 X^(n-1)+...+a_n)^(l)=a_0 X^n+t^l a_1 X^(n-1)+...+t^((n-1)l) a_(n-1) X+t^(nl) a_n.

[p. 19-20] Δ^(j) forward difference operator of order j on sequences in an abelian group of length >=j+1. Δ^(0)s=s for length>=1. For s=(s_1,...,s_n) of length>=j+2 (j>=0), Δ^(j+1)s=((Δ^(j)s)_2-(Δ^(j)s)_1,...,(Δ^(j)s)_(n-j)-(Δ^(j)s)_(n-j-1)). E.g. for s length 4, Δ^(1)s=(s_2-s_1,s_3-s_2,s_4-s_3), Δ^(2)s=(s_3-2s_2+s_1,s_4-2s_3+s_2).

## Proofs

### 1. Introduction

[p. 2-3] Theorem A is a cited result [1,10,11]; M≪_K n^5 in [1] (also p-adic meromorphic functions), M≪_K n^2 in [11] (also µ-powerful values, all zeros of F(b) having multiplicity >=µ). No proof given here. Improved linear bound for function fields follows from Theorem 3 below.

[p. 3-4] Proof locations: Theorem 1 follows from Proposition 4.6 and Theorem 4.7; Theorem 2 from Corollary 5.2 at end of §5; Theorem 3 in §3.

### 2. Preliminaries on value distribution

#### Proposition 2.1.

[p. 6] For f,g ∈ Kbar, h(f+g)<=h(f)+h(g), h(fg)<=h(f)+h(g). If f!=0, h(1/f)=h(f). If b ∈ k and f+b!=0 (in particular if f nonconstant), h(f+b)=h(f).

- All follow from pole/zero divisor degrees in a common finite extension containing f,g.

#### Theorem 2.2.

[p. 7] Let p>=0 be characteristic of K, S a set containing finitely many points of C(k), b_1,...,b_q distinct elements of k. If f ∈ K \ kK^p, then

(q-2)h_K(f)<=sum_(i=1..q) Nbar_S(f-b_i)+2g_K-2+|S|.

- Cited truncated second main theorem: [22], Theorem 1 with m=n=1, f_0=f,f_1=1,L_i=X-b_iY.

#### Proposition 2.3.

[p. 7] Let C_L smooth projective over k of genus g_L, L=k(C_L) finite over K. Assume {α_1,...,α_m} a basis of L/K with each α_i ∈ L(D) for some D ∈ Div(C_L). Then

g_L-1<=[L:K](g_K-1)+deg D.

- Cited [19], Proposition 3.11.1.

#### Proposition 2.4.

[p. 7] Let α nonconstant algebraic over K, [K(α):K]=m, L=K(α), C_L smooth projective over k of genus g_L with L=k(C_L). Then

g_L-1<=m(g_K-1)+(m-1)h_L(α).

- {1,α,...,α^(m-1)} is a basis; take D=(m-1)(α)_inf, deg D=(m-1)deg(α)_inf=(m-1)h_L(α).
- Apply Proposition 2.3.

#### Theorem 2.5.

[p. 7] Let α nonconstant algebraic over K, L=K(α); assume α is not a p-th power in L if char K=p>0. Let m=[L:K], C_L corresponding smooth projective curve, S̃ finite set of points of C_L(k), b_1,...,b_q distinct in k. Then

(q-2m)h(α)<=sum_(i=1..q) Nbar_(S̃)(α-b_i)+2(g_K-1)+|S̃|/m.

[p. 8]
- (q-2)h_L(α)<=sum_i Nbar_(L,S̃)(α-b_i)+2g_L-2+|S̃| <= Theorem 2.2 over L.
- (q-2)h_L(α)<=sum_i Nbar_(L,S̃)(α-b_i)+2m(g_K-1)+2(m-1)h_L(α)+|S̃| <= Proposition 2.4.
- Divide by m: (q-2)h(α)<=sum_i Nbar_(S̃)(α-b_i)+2(g_K-1)+2(m-1)h(α)+|S̃|/m. Rearrange.

#### Proposition 2.6.

[p. 8] Suppose char K=p>0. Let α ∉ k be algebraic over K, L=K(α), P(X) ∈ K[X] its monic minimal polynomial. Then P ∉ K^p[X] iff α is not a p-th power in L.

- Write P=X^d+c_(d-1)X^(d-1)+...+c_0. If P ∈ K^p[X], choose b_i ∈ K, c_i=b_i^p; H=X^d+b_(d-1)X^(d-1)+...+b_0 and β ∈ Kbar a root.
- H(β)=0 => P(β^p)=0 by taking p-th powers. β^p is conjugate of α, so choose K-automorphism σ of Kbar with σ(β^p)=α.
- u=σ(β): u^p=α, K(α)⊆K(u); H(u)=0 => [K(u):K]<=deg H=deg P=[K(α):K]. Thus K(α)=K(u) and α∈L^p.
- Conversely α=v^p, v∈K(α) => K(v)=K(α), so minimal polynomial H=X^d+b_(d-1)X^(d-1)+...+b_0 of v has degree d.
- H(v)=0 => Q(α)=0 with Q=X^d+b_(d-1)^p X^(d-1)+...+b_0^p ∈ K^p[X]. Q monic, deg Q=d=deg P => P=Q.

#### Lemma 2.7.

[p. 8] With assumptions on A,A_i,u_j in Notation, for each 1<=j<=deg A,

h(Δ_A(u_j))<=(2 deg A-2) max_(1<=i<=deg A) h(u_i).

[p. 9]
- WLOG j=1. h(prod_(i!=1)(u_1-u_i))<=sum_(i=2..deg A) h(u_1-u_i)<=sum_(i=2..deg A)(h(u_1)+h(u_i))<=(2 deg A-2) max_i h(u_i) <= Proposition 2.1.

#### Lemma 2.8.

[p. 9] Keep assumptions on A,A_i,u_j. Suppose α=u_1 a root of A_1 with α∉k, L=K(α), π:C_L->C the finite ramified covering for K⊆L.
(i) Δ_A(α) ∈ L and nonzero.
(ii) If q∈C_L(k), v_q(Δ_A(α))=0, v_q(α)>=0, v_q(A)>=0 and v_q(α-β)>0 for some β∈K, then v_q(A_1(β))=v_q(α-β), v_q(A_i(β))=0 for each i!=1. Consequently v_q(α-β)>=v_p(A_1(β))>0, v_p(A_i(β))=0 for each i!=1, p=π(q).

- Let u_1,...,u_r be distinct roots of A_1. A'_1(X)=sum_(j=1..r) prod_(i ∈ {1,...,r} \ {j})(X-u_i) => A'_1(u_1)=prod_(j=2..r)(u_1-u_j).
- A_2(u_1)...A_m(u_1)=prod_(j>r)(u_1-u_j) (empty products=1).

(6) Δ_A(α)=A'_1(α) A_2(α)...A_m(α).

- (i) follows: factors over K evaluated in L, distinct roots => nonzero.
- For (ii), all A_i monic => v_q(A_i)<=0; v_q(A)>=0 and (3) => v_q(A_i)=0 all i. Coefficients regular at q and v_q(α)>=0 => v_q(A_i(α)),v_q(A'_i(α))>=0 for 1<=i<=m.
- (6) and v_q(Δ_A(α))=0 give

(7) v_q(A'_1(α))=v_q(A_2(α))=...=v_q(A_m(α))=0.

- v_q(β)>=0 from v_q(α)>=0 and v_q(α-β)>0. A_i(α)-A_i(β) multiple of α-β by element regular at q:

(8) v_q(A_i(α)-A_i(β))>=v_q(α-β)>0, 1<=i<=m.

- A_i(β)=A_i(α)-(A_i(α)-A_i(β)); (7),(8) imply v_q(A_i(β))=0 for 2<=i<=m.
- A_1(α)=0 => A_1(β)=A'_1(α)(β-α)+(A''_1(α)/2)(β-α)^2+... . [note: ordinary Taylor notation with division by 2 is printed although characteristic may be 2; argument requires regular coefficients in expansion in β-α.]
- [p. 10] v_q(A'_1(α))=0 by (7) => v_q(A_1(β))=v_q(α-β). Remaining assertions by (1).

### 3. Proof of main result for function fields

#### Theorem 3.

[p. 10]
- Let λ_i=P(β_i)∈k, 1<=i<=M, M'=M+1-n. Relabel so λ_i!=0 for 1<=i<=M' (deg P<=n-1).
- G=G_1...G_l has distinct roots α_i, 1<=i<=deg G, by separability. WLOG α=α_1 root of G_1, h(α)>=h(α_i) all i. L=K(α), m=[L:K], π:C_L->C.
- Δ_G(α) nonzero in L <= Lemma 2.8(i). Finite set S̃={q∈C_L(k):v_q(α)<0 or v_q(Δ_G(α))>0 or v_q(G)<0}.
- h(G)=sum_(j=1..l) h(G_j)<=deg G * h(α) <= (4),(5), maximal height of α.

(9) |S̃|/m<=h(α)+h(Δ_G(α))+h(G)<=(3 deg G-1)h(α).

- First inequality by pole/zero divisor degrees; second by Lemma 2.7 and preceding bound. [note: outside S̃, Δ_G(α) is also regular by regularity of α and of G's coefficients and (6).]
- Suppose k_1<µ. Fix 1<=i<=M', q∉S̃ with v_q(α-β_i)>0, p=π(q).
- v_p(G_j(β_i))=0 (j!=1), v_q(α-β_i)>=v_p(G_1(β_i))>0 <= Lemma 2.8(ii).
- F(β_i)=λ_i prod_j G_j(β_i)^(k_j), λ_i nonzero constant. Thus v_q(α-β_i)>=v_p(G_1(β_i))=v_p(F(β_i))/k_1>=µ/k_1>1, since µ divides zero multiplicity. Therefore v_q(α-β_i)>=2.
- Nbar_(S̃)(α-β_i)=Nbar_(L,S̃)(α-β_i)/m<=h_L(α-β_i)/(2m)=h(α-β_i)/2 <= all zeros outside S̃ have multiplicity >=2.
- [p. 11] If p>0 then G_1∉K^p[X] => α∉L^p <= Proposition 2.6.
- (M'-2m)h(α)<=sum_(i=1..M') Nbar_(S̃)(α-β_i)+2(g_K-1)+|S̃|/m <= Theorem 2.5.
- RHS<=sum_(i=1..M') h(α-β_i)/2+2(g_K-1)+(3 deg G-1)h(α)=(M'/2+3 deg G-1)h(α)+2(g_K-1) <= (9), Proposition 2.1.
- h(α)>=1/m, n>=m, deg G<=n => (M-n+1)/2-5n+1 <= 2(g_K-1)/h(α) <= 2n max{g_K-1,0}.
- M<=4n max{g_K-1,0}+11n-3, contradiction; k_1=µ.
- If l=1 done. Otherwise F_1=P prod_(j=2..l) G_j^(k_j), F=G_1^µ F_1 => each zero of F_1(β_i) has multiplicity divisible by µ for 1<=i<=M. Repeat argument on remaining factors, obtaining k_2=µ,...,k_l=µ. [note: the repeated maximal-height choice can require relabeling; at P(β_i)=0 both sides vanish identically, covered by convention.]

### 4. Generalized Büchi's problem in positive characteristic

[p. 11] For char p>2, f∈K nonconstant, F=(X-f^(p^r))(X-f), r>=0, is nonsquare when r>0 but F(m)=(m-f^(p^r))(m-f)=(m-f)^(p^r+1) is square for every m=1,2,... . By [15,18] these, together with constant-coefficient F, exhaust the exceptions for squares under a uniform bound.

#### Proposition 4.1.

[p. 12] Let G∈K[X] and W=(w_1,...,w_r) a tuple of positive integers whose coordinates w_i are powers of p. For m=1,2,... (m in prime subfield of k), G^[W](m)=G^|W|(m), where G^|W| is ordinary power.
- m^(w_i)=m => G^[W](m)=prod_i G^[w_i](m)=prod_i G^[w_i](m^(w_i))=prod_i G(m)^(w_i)=G(m)^|W|.

#### Lemma 4.2.

[p. 12] Let H∈K[X] of degree n with p∤n. A polynomial in H,H^[p],H^[p^2],H^[p^3],... is irreducible over K iff all are.
- Suffices H irreducible iff H^[p] irreducible.
- H reducible, H=H_1H_2, deg H_i>=1 => H^[p]=H_1^[p] H_2^[p], since σ_p:K->K is field map x->x^p.
- H irreducible => roots α_1,...,α_n in splitting field L distinct since p∤n. G=Gal(L/K) transitive on roots. Roots of H^[p] are α_i^p, distinct by injectivity of σ_p.
- For i,j choose τ∈G with α_i=τ(α_j) => α_i^p=τ(α_j)^p=τ(α_j^p). G transitive on roots of H^[p] => irreducible.

#### Lemma 4.3.

[p. 12] Given H∈K[X] with some nonconstant coefficient, there exist unique i>=0 integer and G∈K[X] such that G∉K^p[X] and H=G^[p^i]. Moreover H irreducible implies G irreducible.

[p. 13]
- For f∈K nonconstant, K/k(f) finite => only finitely many f^(1/p^i), i>=0, can belong to K because [k(f^(p^i)):k(f)]=p^i (as printed). Thus f=g^(p^i) for some g∈K\K^p. Apply to coefficients of H, extracting common p-powers as long as possible. Alternatively use valuations (suggested, not detailed).
- [note: degree formula in source has subfield order reversed and uses f^(p^i) rather than f^(1/p^i); not repaired.]
- Uniqueness by injectivity of x->x^p. G reducible => H reducible by (H_1H_2)^[p]=H_1^[p]H_2^[p] (Lemma 4.2 proof).

#### Proposition 4.4.

[p. 13] Let F∈K[X] monic with some nonconstant coefficient (F∉k[X]). Then F=P prod_(i=1..c) G_i^[W_i], where P∈k[X] monic (possibly 1), G_i∈K[X] distinct monic irreducible polynomials with some coefficient in K\K^p (hence nonconstant), W_i tuples with coordinates powers of p of nonnegative exponent. Moreover if deg F<p then this expression is unique up to reordering G_i^[W_i] and permuting each W_i's coordinates.
- Factor F=P H_1...H_t, P maximal-degree monic divisor in k[X], H_j monic irreducible in K[X].
- Lemma 4.3: H_j=G_j^[p^(n_j)] with n_j>=0, G_j irreducible, some coefficient not in K^p. Group terms sharing G_j, giving tuples W_i and claimed expression.
- Compare P prod_i G_i^[W_i]=F=Pbar prod_j Gbar_j^[Wbar_j]. P=Pbar by UFD (nonconstant coefficients of G_i,Gbar_j, constant coefficients of P,Pbar).
- If deg F<p, every G_i^[w_(ia)] and Gbar_j^[wbar_(jb)] irreducible <= Lemma 4.2 (p∤degrees). Match factors by UFD, including multiplicities. Lemma 4.3 recovers uniquely G_i and w_(ia) from each factor, hence uniqueness.
- Need degree restriction for uniqueness: X^p-f^p=(X-f)^[W]=(X^p-f)^[(p)], W=(1,...,1) of p coordinates and f∈K\K^p so X^p-f irreducible.

#### Definition 4.5.

[p. 14] Let µ positive integer. Monic F∈K[X] with some nonconstant coefficient is a µ-th pseudo-power if for some Frobenius factorization of F, every tuple W_i has length |W_i| divisible by µ.
- Not required for all factorizations: for f∈K\K^p, F=(X-f)^(p+1)=(X-f)^[W'] is a (p+1)-st pseudo-power, W'=(1,...,1) of p+1 coordinates, but also F=(X-f)^[(1)](X^p-f)^[(p)]. For deg F<p uniqueness removes this ambiguity.

#### Proposition 4.6.

[p. 14] Let F∈K[X] monic with some nonconstant coefficient. (1) If F is a µ-th power then it is a µ-th pseudo-power. (2) If F is a µ-th pseudo-power then F(m) is a µ-th power in K for each m=1,2,3,... (each m in prime subfield of k).
- (1) F=H^µ. H has Frobenius factorization H=P prod_i G_i^[W_i]; W'_i concatenation of µ copies of W_i => F=P^µ prod_i G_i^[W'_i], µ divides each |W_i| (printed; the concatenated tuple is W'_i).
- [note: last divisibility in source omits the prime on W_i.]
- (2) Choose factorization F=P prod_i G_i^[W_i], µ | |W_i| all i. F(m)=P(m) prod_i G_i(m)^|W_i| <= Proposition 4.1. P(m)∈k is µ-th power since k algebraically closed => F(m) µ-th power.

#### Theorem 4.7.

[p. 14] Let n>=2 be an integer and p>M where M=4n(n-1) max{g-1,0}+11n^2-10n-3. For any monic F∈K[X] of degree n with some nonconstant coefficient, if F(1),...,F(M) are n-th powers in K then F is an n-th pseudo-power.
- Proof after auxiliary Lemma 4.8.

#### Lemma 4.8.

[p. 14] Let f∈K\K^p. If g=0 set N=3; if g>=1 set N=4g. At most N values b∈k have all zeros of b+f∈K of multiplicity strictly larger than 1.
- Distinct b_1,...,b_q∈k all satisfying condition => for any finite S⊆C(k), Nbar_S(f+b_j)<=h(f+b_j)/2=h(f)/2 <= Proposition 2.1.
- [p. 15] Take S empty, Theorem 2.2 => (q-2)h(f)<=sum_(j=1..q) Nbar(f+b_j)+2g-2<=(q/2)h(f)+2g-2.
- (q-4)h(f)<=4(g-1). h(f)>=1 => q-4<=4(g-1)/h(f)<=4(g-1) for g>=1, and q-4<=4(g-1)/h(f)<0 for g=0. Thus q<=N.

#### Proof of Theorem 4.7 (continued).

[p. 15]
- F(m) n-th powers for 1<=m<=M. n<M<p => unique Frobenius factorization F=P prod_(i=1..c) G_i^[W_i].
- Let |W_i|*∈{0,1,...,n-1} residue of |W_i| modulo n; F_0=prod_i G_i^(|W_i|*)∈K[X], n_0=deg F_0<=sum_i(n-1) deg G_i<=(n-1)n.
- Define H=prod_i G_i^((|W_i|-|W_i|*)/n); exponents nonnegative integers. H(λ)!=0 for λ∈k since G_i have no constant roots.
- M'=M+1-n. M<p => choose distinct b_1,...,b_(M') from 1,...,M in prime field with P(b_j)∈k^× (deg P<=n-1).
- F_0(b_j)H^n(b_j)=prod_i G_i(b_j)^|W_i|=prod_i G_i^[W_i](b_j)=F(b_j)/P(b_j) <= Proposition 4.1. Since F(b_j) n-th power and P(b_j) nonzero constant, F_0(b_j) n-th power in K.
- Suppose |W_i|*!=0 for some i => 1<=n_0=deg F_0, F_0 separable since n_0<M<p (as printed); each G_i has some coefficient not in K^p by Proposition 4.4. [note: F_0 need not be squarefree; the needed separability is that of its irreducible factors, whose degrees are <p.]
- Case n_0=1: F_0=X+f, f∈K\K^p. Each b_j+f is n-th power => all zeros of multiplicity >=n>=2. M'<=max{3,4g} <= Lemma 4.8.
- Case n_0>=2: zero multiplicities of F_0(b_j) divisible by n for each 1<=j<=M'. Apply Theorem 3 with degree n_0, µ=n>|W_i|*. If M'>4n_0 max{g-1,0}+11n_0-3, theorem gives n=|W_i|* for every nonzero |W_i|*, impossible. Hence M'<=4n_0 max{g-1,0}+11n_0-3.
- [p. 16] Both cases give M'<=4n_0 max{g-1,0}+11n_0-3. But n_0<=(n-1)n and M'=4n(n-1)max{g-1,0}+11n(n-1)-2, contradiction.
- All |W_i|*=0 => n | |W_i| all i => F n-th pseudo-power.

#### Theorem 1.

[p. 16]
- (i)=>(iii) by Theorem 4.7; (iii)=>(ii) by Proposition 4.6(2); (ii)=>(i) immediate.

Quadratic polynomials: for monic degree-two F∈K[X] with nonconstant coefficient, p>2, F 2-nd pseudo-power iff F=(X-f)^[(p^r,p^s)]=(X-f^(p^r))(X-f^(p^s)) with f∈K\K^p and integers r>=s>=0, by Definition 4.5. Equivalently F=(X-h^(p^m))(X-h) for h∈K\k, m>=0 (h=f^(p^s), m=r-s). Theorem 1 specializes to main results of [15,18], M(g)=8 max{g-1,0}+21.

Cubic polynomials: monic degree-three F∈K[X] with some nonconstant coefficient, p!=3. By definition F 3-rd pseudo-power iff one of:
- F=(X-λ)(X-f)^[(p^r,p^s)]=(X-λ)(X-f^(p^r))(X-f^(p^s)), λ∈k,f∈K\K^p, integers r>=s>=0, p^r+p^s ≡ 0 (mod 3).
- F=(X-f)^[(p^r,p^s,p^t)]=(X-f^(p^r))(X-f^(p^s))(X-f^(p^t)), f∈K\K^p, integers r>=s>=t>=0, p^r+p^s+p^t ≡ 0 (mod 3).

Theorem 1 for n=3: M(g)=24 max{g-1,0}+66.

### 5. Consequences in logic

#### Corollary 5.2.

[p. 17] (Statement in Results; assumes Theorem 5.1.)
- [13]: positive existential theory of F_q(t) in L_t={0,1,t,+,·,=} undecidable.
- In L_(t,n), t=t·1 and multiplication positive-existentially definable for p>M <= Theorem 5.1. Translate L_t sentences to L_(t,n) => undecidability.
- For any positive existential L_(t,n)-sentence Θ, express as disjunction of positive existential formulas without ∨; replace each variable U under predicate P_n(U) by X^n for a new variable X.
- Obtain finite systems S_1,...,S_r of displayed type (linear terms and n-th powers with coefficients in F_p[t]); Θ holds iff one system solvable in F_q(t). Decision algorithm for systems would decide theory, contradiction.

#### Lemma 5.3.

[p. 18] For each l, (·)^(l) is automorphism of K[X] as multiplicative K-monoid (fixes K and preserves multiplication), preserves degrees, and l->(·)^(l) defines injective group homomorphism Z->Aut_(K-Mon) K[X].
- Stated without proof; follows directly from (10).

#### Lemma 5.4.

[p. 18] For each l, H∈K[X] irreducible iff H^(l) irreducible.
- Immediate from Lemma 5.3.

#### Lemma 5.5.

[p. 18] Let G_1,...,G_c∈K[X] monic irreducible of degrees d_1,...,d_c. Let d=d_1+...+d_c<=p-2. Then for some 1<=l<=d+1, each G_i^(l) is irreducible and either has some coefficient in K\K^p or equals X.
- Write G_i=X^(d_i)+a_(i,1)X^(d_i-1)+...+a_(i,d_i), d_+=max_i d_i, v_0 vanishing order at t=0.
- R_j={v_0(a_(i,j)):1<=i<=c, a_(i,j)!=0}⊆Z for 1<=j<=d_+ (only existing coefficients).
- R̃=union_(j=1..d_+) j^(-1)R_j mod p⊆Z/pZ well-defined since d_+<p; |R̃|<=d=sum_i d_i.
- d+1<=p-1 => some l∈{1,...,d+1} with l mod p∉-R̃. Then 0∉l+R̃; for each j>=1 with a_(i,j)!=0, v_0(t^(lj)a_(i,j)) not divisible by p => t^(lj)a_(i,j)∉K^p.
- Lemma 5.4 => each G_i^(l) irreducible. If all coefficients but leading zero, monic irreducible must be X. Otherwise prior step applies.

#### Definition 5.6.

[p. 18] Monic F∈K[X] is an n-th almost-power iff F is an n-th pseudo-power or F∈k[X].

#### Proposition 5.7.

[p. 18] Let F∈K[X] monic of degree n<=p-2. Then F^(l) is an n-th almost-power for each 1<=l<=n+1 iff F is an n-th power, i.e. F=(X+f)^n for some f∈K.
- Apply Lemma 5.5 to all monic irreducible factors G_j of F, sum degrees<=n. Some 1<=l_0<=n+1 gives every G_j^(l_0) irreducible and either X or some coefficient outside K^p.
- Frobenius factorization of F^(l_0) has W_i=(1,1,...,1) (if any), P=X^h,h>=0; unique since p>n.
- If F^(l_0)∈k[X], then F^(l_0)=X^n. Else n-th pseudo-power by assumption; each |W_i| multiple n => by degree n only one W_i with n entries, P=1, corresponding G_i linear.
- Either way F^(l_0) n-th power; apply (·)^(-l_0) (Lemma 5.3) => F n-th power.
- Conversely F n-th power => each F^(l) n-th power (multiplicativity); by Proposition 4.6(1) or constant coefficients it is n-th almost-power.

#### Theorem 5.1 (proof, first step).

[p. 19]
- In positive existential L_(t,n)-formulas one may use subtraction (move to other side), multiplication by fixed integers depending only on n (repeated sums, e.g. 3x, 2^n x), and already positive-existentially defined constants/relations/functions depending only on n.
- Step 1: reduce to positive existential π_n[x,y], depending only on n, defining graph of power map f->f^n, i.e. κ(t)|=π_n[f,g] iff g=f^n. Step 2: construct π_n using Büchi result.
- By [11], integers a!=0,a_0,...,a_n depending only on n exist with aT^2=a_0 T^n+a_1(T+1)^n+...+a_n(T+n)^n: polynomials (T+i)^n,0<=i<=n, Z-linearly independent, form Q-basis of Q[T]_(<=n) by Wronskian (essentially Vandermonde).
- Given π_n, this identity defines squaring, then multiplication using (x+y)^2=x^2+2z+y^2 iff z=xy in any domain of char !=2. [note: printed argument needs a nonzero modulo p to use the first identity; the text does not specify the choice of a or verify this condition, though p>n makes the relevant coefficient matrix invertible.]
- Step 2 requires graph, not merely image P_n.

Define formula

(11) p[u_1,...,u_n,w_1,...,w_n]: AND_(i=1..n) (u_i=i^n+i^(n-1)w_1+...+iw_(n-1)+w_n).

#### Claim 5.8.

[p. 19] Given f_1,...,f_n,a_1,...,a_n∈κ(t), κ(t)|=p[f_1,...,f_n,a_1,...,a_n] iff f_i=F(i) for each 1<=i<=n, where F=X^n+a_1 X^(n-1)+...+a_n∈κ(t)[X]. Fixing f_i uniquely determines a_i and conversely.
- (11) gives evaluations; Vandermonde determinant invertible because n<p => uniqueness.

#### Lemma 5.9.

[p. 20] Let k<=d<N positive integers, A commutative ring with unit. If f∈A[X] has degree d and leading coefficient a∈A, there exists g∈A[X] of exact degree d-k with leading coefficient d(d-1)...(d-k+1)a satisfying Δ^(k)(f(1),...,f(N))=(g(1),...,g(N-k)).
- For deg f=d>=1, f(X+1)-f(X) has degree d-1 and leading coefficient da (as printed). Iterate k times (Δ^(k)=(Δ^(1))^k).
- [note: over an arbitrary ring da, or a later falling-factorial coefficient, can vanish, so exact degree assertion needs additional nonvanishing hypothesis; uses here have characteristic >n.]

#### Proposition 5.10.

[p. 20] Let A integral domain; if char A=0 assume A contains Q. Let j>=0,N>=j+1 integers, s_1,...,s_N∈A. Assume Q(X)∈A[X] has exact degree d with Δ^(j)(s_1,...,s_N)=(Q(1),...,Q(N-j)), and (d+j)!!=0 in A. Then P∈A[X] of exact degree d+j exists with s_i=P(i) for each 1<=i<=N. For leading coefficients p,q of P,Q,

q=(d+j)(d+j-1)...(d+1)p (empty product=1 for j=0).

- j=0 immediate. For j=1 write Q=qX^d+q_(d-1)X^(d-1)+...+q_0.
- For 1<=i<=N, s_i-s_1=sum_(m=1..i-1) Q(m)=sum_(m=1..i-1)(qm^d+...+q_0)=(q/(d+1))i^(d+1)+h(i), h∈A[X], deg h<=d, h(1)=-q/(d+1) by i=1. Here d+1 invertible.
- Power sum formula sum_(m=1..i) m^r=i^(r+1)/(r+1)+(lower-degree terms), [2], Thm 3 p.384; applies since (d+j)!!=0 (and Q⊆A in char 0).

(12) P(X)=(q/(d+1)) X^(d+1)+h(X)+s_1.

- [p. 21] Induction j=l+1 from j=l: s'_i=s_(i+1)-s_i, 1<=i<=N'=N-1. N'>=l+1, Δ^(l)(s'_i)_i=Δ^(l+1)(s_i)_i=(Q(1),...,Q(N-(l+1)))=(Q(1),...,Q(N'-l)); (d+l)!!=0 since (d+l+1)!!=0.
- By induction Q' of degree d+l with s'_i=Q'(i). Δ^(1)(s_i)_i=(s'_i)_i=(Q'(1),...,Q'(N'))=(Q'(1),...,Q'(N-1)).
- j=1 case yields P of degree deg Q'+1=d+l+1 with s_i=P(i), leading coefficient relation by induction and (12).

#### Claim 5.11.

[p. 21] Sequence equality abbreviates conjunction of coordinate equalities. With M from Theorem 5.1, same as Theorem 1 at g=0, define

(5.a) b[u_1,...,u_M] : (AND_(i=1..M) P_n(u_i)) AND Δ^(n)(u_1,...,u_M)=(n!,...,n!).

Claim 5.11. κ(t)|=b[f_1,...,f_M] iff all f_i are n-th powers in κ(t) and there exists monic F∈κ(t)[X] of degree n with f_i=F(i), 1<=i<=M. F uniquely determined by these conditions and is n-th almost-power in K[X].
- Forward: apply Proposition 5.10 with A=κ(t),s_i=f_i,j=n,d=0,Q(X)=n!, since (d+j)!=n! != 0 (p>M>n) and Δ^(n)=(n!,...,n!). F degree n with leading coefficient 1, unique since M>n and p>M. Each f_i n-th power from P_n predicates.
- f_i n-th powers also in K => by Theorem 1 F∈k[X] or n-th pseudo-power in K[X], hence n-th almost-power (Definition 5.6).
- Converse: P_n predicates hold; Δ^(n)(f_1,...,f_M)=(n!,...,n!) by Lemma 5.9 with F monic degree n.

(5.b) B[u_1,...,u_M,w_1,...,w_n] : b[u_1,...,u_M] AND p[u_1,...,u_n,w_1,...,w_n].

- M>n and (11), Claim 5.11: if κ(t)|=B[f_1,...,f_M,a_1,...,a_n], F=X^n+a_1 X^(n-1)+...+a_n is n-th almost-power in K[X], f_i=F(i) all 1<=i<=M.

(5.c) A[w_1,...,w_n] : ∃u_1 ... ∃u_M B[u_1,...,u_M,w_1,...,w_n].

[p. 22] κ(t)|=A[a_1,...,a_n] => F n-th almost-power in K[X].

(5.d) A_l[w_1,...,w_n] : A[t^l·w_1,t^(2l)·w_2,...,t^(nl)·w_n], l positive integer, t^r· is r repetitions of unary t·.

- κ(t)|=A_l[a_1,...,a_n] => F^(l) n-th almost-power by (10),(5.c).

(13) P[w_1,...,w_n] : AND_(l=1..n+1) A_l[w_1,...,w_n].

#### Claim 5.12.

[p. 22] Let a_1,...,a_n∈κ(t). κ(t)|=P[a_1,...,a_n] iff F=X^n+a_1 X^(n-1)+...+a_n∈κ(t)[X] is (X+ν)^n for some ν∈κ(t). This ν given by a_1=nν.
- Forward: (13),(5.d) => each F^(l) n-th almost-power in K[X],1<=l<=n+1; Proposition 5.7 => F=(X+ν)^n, ν∈K.
- F=X^n+nνX^(n-1)+...+ν^n => a_1=nν and ν∈κ(t) since p>n.
- Converse: if F=(X+ν)^n with ν∈κ(t), F^(l)=(X+t^lν)^n monic n-th power in κ(t)[X]. All F^(l)(i) n-th powers in κ(t). Claim 5.11, (11), (5.b)-(5.d) => (13).

Define positive existential formula

(5.e) π_n[x,y] : ∃w_1 ... ∃w_n ∃u_1 ... ∃u_n (P[w_1,...,w_n] AND p[u_1,...,u_n,w_1,...,w_n] AND y=u_1 AND w_1+n=nx).

#### Claim 5.13.

[p. 22] Let f,g∈κ(t). κ(t)|=π_n[f,g] iff g=f^n.
- Forward: Claim 5.12 => F=(X+ν)^n=X^n+w_1 X^(n-1)+...+w_n with ν∈κ(t); Claim 5.8 => u_i=F(i),1<=i<=n.
- g=u_1 and w_1+n=nf => g=F(1)=(1+ν)^n and nν+n=nf => g=f^n.
- Converse: g=f^n, set ν=f-1,F=(X+ν)^n=X^n+a_1 X^(n-1)+...+a_n. Take w_i=a_i,u_i=F(i) for 1<=i<=n. All clauses of (5.e) hold by Claims 5.8 and 5.12.
- Theorem 5.1 follows by its first step.

#### Theorem 2.

[p. 23]
- Let S system from Corollary 5.2. For each i introduce X_(i,1),...,X_(i,n); diagonal form of degree n

(5.f) D_i=(1/n!) Δ^(n-1)(X_(i,1)^n,...,X_(i,n)^n) ∈ F_p[X_(i,1),...,X_(i,n)].

- Well-defined as p>M>n; difference output is sequence of length 1, identified with its term.
- Lemma 5.9 applied to X^n, d=n,a=1,k=n-1 gives D_i(X,X+1,...,X+n)=X+b for certain b∈F_p. Hence D_i(f-b,f-b+1,...,f-b+n)=f for any f∈F_q(t); universal form.
- [note: both evaluations are printed with n+1 arguments, whereas (5.f) has n variables; this discrepancy is not corrected. Lemma 5.9 also has strict d<N, while difference in (5.f) is on length n.]
- Substitute each Y_i in S by D_i (new variables per Y_i) to obtain S'. Universality => S' solvable iff S solvable.
- Algorithm for Theorem 2 would decide solvability of S' and hence S, contradicting Corollary 5.2.

## Computations

[p. 1-23] No computational search, runtime or experimental data reported. Explicit genus-dependent M in Theorem 1 for n=2,3 derived on p. 16.

## Remarks

[p. 1] **Büchi's undecidability problem.** Is there an algorithm that, given diagonal quadratic forms Q_j(x_1,...,x_n)=a_(j1)x_1^2+...+a_(jn)x_n^2 with integer coefficients (j=1,...,m) and b=(b_j)_j∈Z^m, decides existence of a∈Z^n with Q_j(a)=b_j for each j? Positive answer to arithmetic squares problem below implies negative answer to this decision problem [6,8,9].

[p. 2] **Büchi's squares problem I.** Is there an absolute M such that any integer squares x_1^2,...,x_M^2 satisfying x_(n+2)^2-2x_(n+1)^2+x_n^2=2 for 1<=n<=M-2 obey x_n^2=(n+c)^2 for all 1<=n<=M and some c∈Z?
**Büchi's squares problem II.** Equivalently, is there positive integer M such that the only monic degree-two F∈Z[X] with F(1),...,F(M) integer squares are F=(X+c)^2,c∈Z? Uniform M independent of F; Büchi proposed M=5, still open at paper date. Conditional solutions: Bombieri-Lang for surfaces [21], version of abc for number fields [11] (also higher exponents). [16] formulates n-th powers problem for Z,C(t) and similar rings; [17] solves cubes in C[t]. Beyond squares over Z/number fields, cited results are conditional [11].

[p. 3] Hensley's n-th powers problem restricts F to (X+a)^n-b taking n-th power values; equivalent to Büchi for n=2, weaker for n>2. Positive characteristic higher exponent result [23] works for n>=(3+sqrt(1+8g))/2 (g genus), excluding exceptional examples; does not cover squares from [15,18]. [4] studies higher power values of quadratics, including positive characteristic. The equivalence (ii)<=> (iii) in Theorem 1 alone (without uniform finite M) is insufficient for Büchi's logic applications but of arithmetic interest.

[p. 4] Exceptional polynomials previously used for uniform definability [12]; authors hope complete higher-exponent characterization is useful there. Proposition 5.7 gives an actual-power criterion for pseudo-powers.

[p. 5] **Remark.**
(1) Theorem 3 implies Theorem A for function fields with M≪_K n: n-th power value has zero multiplicities divisible by µ (take µ=n).
(2) Positive-characteristic condition cannot be dropped. Let p>0, f∈K nonconstant, n>=2,p∤n. For r>=1 define F_r(X)=(X-f)^(n-1)(X-f^(p^(rφ(n)))), φ Euler function. Euler congruence gives F_r(b) n-th power for p^r values b∈k (those with b^(p^r)=b), despite each irreducible factor multiplicity <n. Indeed p^(rφ(n))≡1 (mod n), and b fixed by p^r-Frobenius implies F_r(b)=(b-f)^(n-1+p^(rφ(n))). No uniform M for F_r as r grows; factor X-f^(p^(rφ(n)))∈K^p[X].

[p. 16] No case of Theorem 1 for n>=3 was known before this work.

[p. 17] Theorem 5.1 uniform on p. Similar definability for other function fields of positive characteristic by interpreting t· as multiplication by a uniformizer at a given prime (formula also depends on genus), and integrally closed κ-subalgebras of κ(t) containing t. Similar undecidability for κ[t] using [3] (details left to reader). [omitted: no proof provided in source for these extensions, p. 17.]

## Cites

[p. 23-24]
- [1] An, Huang, Wang 2013: Theorem A, bound M≪_K n^5, p-adic case and higher-exponent exceptional examples.
- [2] Borevich, Shafarevich 1966: power-sum formulas (Thm 3 p.384) in Proposition 5.10.
- [3] Denef 1979: suggested extension of undecidability to polynomial rings in positive characteristic.
- [4] Garcia-Fritz 2013: higher-power values of quadratics in positive characteristic.
- [5] Lang 1983: heights, Chs. III-IV and absolute height independence Ch. II §1.
- [6] Lipshitz 1990; [8] Mazur 1994; [9] Pasten, Pheidas, Vidaux 2010: Büchi arithmetic-to-logic implication.
- [10] Pasten 2011: Theorem A.
- [11] Pasten 2013: Theorem A with quadratic bound and powerful values, abc conditional solution, power-map reduction for logic.
- [12] Pasten, Pheidas, Vidaux 2013: applications of exceptional polynomials to uniform definability.
- [13] Pheidas 1991: undecidability of positive existential ring theory with t for F_q(t), used in Corollary 5.2.
- [15] Pheidas, Vidaux 2010; [18] Shlapentokh, Vidaux 2011: positive-characteristic squares exceptions and corresponding logic results.
- [16] Pheidas, Vidaux 2005: extension of Büchi's problem to n-th powers and logic.
- [17] Pheidas, Vidaux 2008: cubes in C[t].
- [19] Stichtenoth 2009, Prop. 3.11.1: Proposition 2.3.
- [20] Videla 1994: undecidability reference in characteristic 2, cited with [13].
- [21] Vojta 2000: Bombieri-Lang conditional result and characteristic-zero squares.
- [22] Wang 1996, Thm 1 specialized to m=n=1: Theorem 2.2.
- [23] Wang 2012: higher-exponent Hensley problem, bound above.
