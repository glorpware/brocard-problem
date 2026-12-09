L031 | pp 1-26 of 26 | done

# A unified and improved Chebotarev density theorem

## Results

[p. 2] **Theorem 1.1.** Let L/F be a Galois extension of number fields with Galois group G and C⊆G a conjugacy class. Let β_1 be the Landau–Siegel zero of ζ_L(s), if it exists. There exist absolute effective constants c_2>0 and c_3>0 such that, if L!=Q and x>=(D_L n_L^(n_L))^c_2, then

π_C(x)=(|C|/|G|)(Li(x)-θ_1 Li(x^β_1))(1+O(exp(-c_3 log x/log(D_L n_L^(n_L)))+exp(-sqrt(c_3 log x)/sqrt(n_L)))),

where θ_1=θ_1(C)∈{-1,0,1}; θ_1=0 precisely when β_1 does not exist.

[p. 3] **Corollary 1.2.** If log x/log(D_L n_L^(n_L))->inf, then π_C(x)~(|C|/|G|)(Li(x)-θ_1 Li(x^β_1)).

**Corollary 1.3.** Let A>1. If log x >>_A (log D_L)(loglog D_L)+n_L(log n_L)^2, then

(1.10) π_C(x)=(|C|/|G|)(Li(x)-θ_1 Li(x^β_1))(1+O_A((log x)^(-A))).

**Theorem 1.4.** Let L/F be a Galois extension of number fields with Galois group G and C⊆G a conjugacy class. Let H⊆G be an abelian subgroup with C∩H nonempty, K its fixed field, and choose g_C∈C∩H. If x>=(D_K 𝒬 n_K^(n_K))^c_2, then

π_C(x)=(|C|/|G|)(Li(x)-θ_1 Li(x^β_1))(1+O(exp(-c_3 log x/log(D_K 𝒬 n_K^(n_K)))+exp(-sqrt(c_3 log x)/sqrt(n_K)))),

where θ_1=χ_1(g_C) if β_1 exists and θ_1=0 otherwise, 𝒬 is as in (1.11), and c_2,c_3 are the constants of Theorem 1.1.

**Remark 1.5.** As a group-theoretic quantity θ_1 depends on the choice g_C∈C∩H; if θ_1!=0, existence of β_1 implies θ_1 is well-defined.

[p. 4] **Theorem 1.6.** Let D<=-3 be an integer and f(u,v)=au^2+buv+cv^2 a positive definite primitive integral binary quadratic form of discriminant D=b^2-4ac. Let P be any integer dividing the product of primes p<=z. For all A>=1 there exists η=η(A)>0 such that if 3<=z<=x^(η/loglog x) and 3<=|D|<=x^(η/loglog z), then

(1.13) (1/|stab(f)|) sum_(u,v∈Z, f(u,v)<=x, gcd(uv,P)=1) 1_Podd(f(u,v)) = δ_f(P) (Li(x)-Li(x^β_1))/h(D) {1+O_A((log z)^(-A))},

where β_1 is a real simple zero of ζ_(Q(sqrt(D)))(s), if it exists,

(1.14) δ_f(P)=prod_(p|P) (1-(2-1_(p|a)(p)-1_(p|c)(p))/(p-(D|p))).

(D|p) is the Legendre symbol for p!=2, (D|2) as in (7.6); omit Li(x^β_1) if β_1 does not exist.

[p. 5] **Remark 1.7.** δ(P) is always nonnegative; δ_f(P)=0 is possible due to the local factor at p=2, precisely when f(u,v) does not represent any odd primes. Since 1_Podd indicates odd primes, (1.13) holds trivially then; see §7.1.1. [note: the parity argument in §7.1.1 concerns representations with gcd(uv,P)=1, not unrestricted representations.]

**Corollary 1.8.** Keep the assumptions of Theorem 1.6. If the integer P>=1 is fixed, then

(1/|stab(f)|) sum_(u,v∈Z, f(u,v)<=x, gcd(uv,P)=1) 1_Podd(f(u,v)) ~ δ_f(P) (Li(x)-Li(x^β_1))/h(D) as log x/log|D|->inf.

In particular, there exists a prime p<=|D|^α and u,v∈Z such that p=f(u,v), p does not divide D and gcd(uv,P)=1, where α=α(P)>0 is sufficiently large, depending only on P. [note: no δ_f(P)>0 hypothesis is printed, although Remark 1.7 explicitly permits zero.]

## Notation

[p. 1, 7] For a number field F: O_F ring of integers, N=N_(F/Q) absolute ideal norm, D_F=|disc(F/Q)|, n_F=[F:Q]; integral ideals 𝔫, prime ideals 𝔭. L/F Galois, G=Gal(L/F); [L/F / 𝔭] Artin symbol, the conjugacy class of Frobenius automorphisms for primes 𝔓 of L over unramified 𝔭. C conjugacy class.

(1.1) π_C(x)=π_C(x,L/F)=#{𝔭: N𝔭<=x, 𝔭 unramified in L, [L/F / 𝔭]=C}.

- Li logarithmic integral; π_C(x)~(|C|/|G|)Li(x) as x->inf. c_1,c_2,... absolute effective positive constants; implied constants in << and O are absolute effective unless indicated.

[p. 3] H abelian subgroup of G meeting C, K=L^H, χ∈Ĥ identified with primitive Hecke characters of K (conductor 𝔣_χ).

(1.11) 𝒬=𝒬(L/K)=max_(χ∈Ĥ) N_(K/Q)𝔣_χ.

- At most one real χ_1∈Ĥ has a Landau–Siegel zero β_1=1-λ_1/log(D_K 𝒬 n_K^(n_K)), 0<λ_1<1/8, by [13]. θ_1 as in Theorem 1.4. For abelian L/K, χ(C) is the value on its singleton class C.

[p. 4] f(u,v)=au^2+buv+cv^2 positive definite integral primitive, gcd(a,b,c)=1, discriminant D=b^2-4ac<0 not necessarily fundamental. SL_2(Z) acts by (T·f)(x)=f(Tx); h(D) counts classes under this action. stab(f)={T∈SL_2(Z): T·f=f}; |stab(f)|=2 except D=-3,-4 where it equals 6,4 respectively. 1_Podd=indicator of odd primes (paper writes 1_ℙ); 1_(p|a),1_(p|c) are divisibility indicators. P divides prod_(p<=z)p.

[p. 7–10] ψ_C(x) weighted prime-power count in (2.1)–(2.4); θ_C(x)=sum_(N𝔭<=x) 1_C(𝔭)log N𝔭. f(t)=f(t;x,ℓ,ε) smoothing weight, F(z) its Laplace transform (distinct from field F and binary form f). A=ε/(2ℓ log x). ψ̃_C(x;f) smoothed count (2.13). δ(χ)=1 for trivial χ and 0 otherwise; ρ=β+iγ nontrivial zero counted with multiplicity, ω trivial zero. a(χ),b(χ), γ(s,χ), ξ(s,χ) defined in §2.3 below.

[p. 11–14] For abelian L/K, all sums/products over χ range over the primitive Hecke characters in (2.14).

(3.1) Q=Q(L/K)=D_K 𝒬 n_K^(n_K).

(3.3) N(σ,T,χ)=#{ρ=β+iγ: L(ρ,χ)=0, σ<β<1, |γ|<=T}, 0<=σ<=1, T>=1, multiplicities counted.

- Δ(t) as in Theorem 3.1; B_1(T) in (3.5); ν_1 in (4.6); η(x) in (4.7). A starred zero sum excludes β_1 in Lemma 4.3.

[p. 18–20] Λ'=(λ'_d), Λ''=(λ''_d) beta sieve weights, s=log R/log z, g',g'' multiplicative local densities. θ'=1*λ', θ''=1*λ'' (Dirichlet convolution); h̃',h̃'',g̃',g̃'' in §6. K>1 in sieve hypotheses is a constant, not the number field. S(x), A_(d_1,d_2)(x), 𝒢, ℛ defined in §7, τ divisor function, φ Euler totient, ρ(N) Dickman–de Bruijn function. η=η(A) in Theorem 1.6 is not the optimization function η(x); ϑ>0 is an absolute constant as in Lemma 7.1.

## Proofs

[p. 1–3] **§1.1–1.2. Comparison estimates, Theorem 1.1 and Corollaries 1.2–1.3.** Proof of Theorem 1.1 via Theorem 1.4 in §5.2.

(1.2) π_C(x)=(|C|/|G|)(Li(x)-θ_1 Li(x^β_1)+O(x exp(-c_1 sqrt(log x/n_L)))), log x >> (log D_L)^2/n_L+n_L(log n_L)^2 <= [12, §4], refining [9, Thm 1.2].

(1.3) Under GRH for ζ_L: π_C(x)=(|C|/|G|)(Li(x)+O(sqrt(x)log(D_L x^n_L))), x >> (log D_L)^2(loglog D_L)^4 <= [9, Thm 1.1].

(1.4) 1-β_1 >> (n_L^(n_L)log D_L+D_L^(1/n_L))^(-1) <= [13, Thm 1', p.148].

(1.5) log x >> (log D_L)^2/n_L+n_L(log n_L)^2+(1-β_1)^(-1) ensures Li(x) dominates all other terms in (1.2); omit last summand if no β_1.

[p. 2]
(1.6) For absolute effective A>2,B>2 and sufficiently large D_L, (D_L n_L^(n_L))^(-A)(|C|/|G|)Li(x) << π_C(x)<(2+o(1))(|C|/|G|)Li(x), x>=(D_L n_L^(n_L))^B; o(1)->0 as log x/log(D_L n_L^(n_L))->inf <= [14,15]. If n_L^(n_L) not negligible relative to a power of D_L, [17, Thm 1.3.1] gives π_C(x)>>D_L^(-A)(|C|/|G|)Li(x) for x>=D_L^B.

- exp(-sqrt(c_3 log x/n_L)) >> exp(-c_3 log x/log(D_L n_L^(n_L))) in range of (1.2) <= compare exponents; hence Theorem 1.1 recovers (1.2).
(1.7) Li(x)-θ_1 Li(x^β_1) >> ((1-β_1)log(D_L n_L^(n_L)))Li(x) >> [log(D_L n_L^(n_L))/(D_L^(1/n_L)+n_L^(n_L)log D_L)]Li(x) <= mean value theorem, (1.4) (when β_1 exists); gives (1.6) with Theorem 1.1.
[p. 2–3]
(1.8) (|C|/|G|)(Li(x)-θ_1 Li(x^β_1)) dominates the errors for x in Theorem 1.1 if c_2 sufficiently large compared with c_3.
[p. 3]
(1.9) Li(x) <<_L Li(x)-θ_1 Li(x^β_1)<2 Li(x) <= (1.7); for x in (1.5), the exceptional term may be absorbed into the O-term.
- Corollary 1.2 <= both exponential errors tend to 0 under log x/log(D_L n_L^(n_L))->inf.
- Corollary 1.3 <= in its range both exponential errors save (log x)^(-A).

[p. 3] **Theorem 1.4; Remark 1.5.** Statement above, proof §5.2. χ_1 real, so θ_1∈{-1,1} when β_1 exists; independence of g_C asserted in Remark 1.5.

[p. 4–5] **§1.3. Theorem 1.6 and Corollary 1.8.** For primitive f, class field theory and Chebotarev give

(1.12) (1/|stab(f)|) sum_(u,v∈Z, f(u,v)<=x) 1_Podd(f(u,v)) ~ Li(x)/h(D), x->inf.

- [4] for f=u^2+v^2, circle method gives infinitely many primes f(u,v) with u prime and an asymptotic count. The authors do not know whether this extends to all f uniformly in D.
- Theorem 1.6 proved in §7; Remark 1.7 casework §7.1.1.
- Corollary 1.8 <= fix P, let z->inf arbitrarily slowly in Theorem 1.6. The least-prime assertion is as printed above.
- Earlier [12] stronger version of (1.2) and (1-β_1)^(-1)<<|D|^(1/2)log|D| give (1.13) with ranges 3<=|D|<<_ε (log x)^2/(loglog x)^2 and 3<=z<=exp(c sqrt(log x)), absolute c>0 and ε>0; cf. Remark 7.3.

[p. 5–6] **§1.4. Method.** Factor ζ_L into Hecke L-functions over K; (3.4) has linear improvement in 1-β_1 near 1, ensuring the main term dominates even when x is only polynomial in Q. Lemma 2.2 smooths the count; dyadic decomposition distinguishes low- and high-lying zeros; (4.7) reduces the error to single-variable optimization. The zero-free region dictates the quality of the error, not the range in which the main term dominates. For L cyclotomic over Q, Stark's bound is adequate and Theorem A.1 with t<=4 suffices for low zeros; for small root discriminant (e.g. class field towers), it need not suffice. The factor 1-β_1 in the density estimate (Bombieri [1], Weiss [16]) resolves this difficulty; see Remark A.3.

[p. 7] **§2.1. Prime counting definitions.**

(2.1) ψ_C(x)=ψ_C(x,L/F)=(|C|/|G|) sum_ψ overline(ψ)(C) (1/(2πi)) int_(2-i inf)^(2+i inf) -(L'/L)(s,ψ,L/F) x^s/s ds, ψ ranges over irreducible Artin characters of G.

(2.2) ψ_C(x)=sum_(N𝔫<=x) Λ_F(𝔫)1_C(𝔫) <= Mellin inversion [8,p.283].

(2.3) Λ_F(𝔫)=log N𝔭 if 𝔫=𝔭^j, 𝔭 prime, integer j>=1; 0 otherwise.

(2.4) For 𝔭 unramified in L, j>=1, 1_C(𝔭^j)=1 if [L/F / 𝔭]^j⊆C, 0 otherwise; 0<=1_C(𝔫)<=1 for all ideals.

**Lemma 2.1.** For x>=2,

π_C(x)=ψ_C(x)/log x+int_(sqrt(x))^x ψ_C(t)/(t(log t)^2) dt+O(log D_L+n_F sqrt(x)/log x).

Proof.
- Norm of product of ramified primes divides D_L; at most n_F primes of norm a given rational prime.
- π_C(x)=sum_(sqrt(x)<N𝔭<=x)1_C(𝔭)+O(n_F sqrt(x)/log x+log D_L).
- [p. 8] sum_(sqrt(x)<N𝔭<=x)1_C(𝔭)=int_(sqrt(x))^x θ_C(t)/(t(log t)^2) dt+θ_C(x)/log x <= partial summation (as printed, lower-end term omitted).
- |θ_C(x)-ψ_C(x)|<<n_F sqrt(x) <= count prime-ideal powers; substitute to conclude.

[p. 8] **Lemma 2.2.** Choose x>=3, ε∈(0,1/4), positive integer ℓ>=1; A=ε/(2ℓ log x). There exists continuous real-variable f(t)=f(t;x,ℓ,ε) with:
(i) 0<=f(t)<=1 for all real t and f(t)=1 for 1/2<=t<=1.
(ii) supp f⊆[1/2-ε/log x,1+ε/log x].
(iii) F(z)=int_R f(t)e^(-zt) dt entire, with

(2.5) F(z)=e^(-(1+2ℓ A)z) ((1-e^((1/2+2ℓ A)z))/(-z)) ((1-e^(2Az))/(-2Az))^ℓ.

(iv) For s=σ+it, σ>0, t real and real 0<=α<=ℓ,

|F(-s log x)|<=e^(σε)x^σ/(|s|log x) (1+x^(-σ/2)) (2ℓ/(ε|s|))^α;

also |F(-s log x)|<=e^(σε)x^σ and 1/2<F(0)<3/4.
(v) If 3/4<σ<=1 and x>=10,

(2.6) F(-log x)±F(-σ log x)=(x/log x±x^σ/(σ log x)){1+O(ε)}+O(sqrt(x)/log x).

(vi) For s=-1/2+it, t real, |F(-s log x)|<=5 x^(-1/4)/log x (2ℓ/ε)^ℓ (1/4+t^2)^(-ℓ/2).

Proof.
- (i)–(iv),(vi) <= [15, Lemma 2.2]. Prove (v) for 3/4<σ<=1.
(2.7) F(-σ log x)=x^σ/(σ log x)((e^(εσ/ℓ)-1)/(εσ/ℓ))^ℓ+O(x^(σ/2)/(σ log x)) <= (2.5).
- Plus sign: F(-log x)+F(-σ log x)=x/log x ((e^(ε/ℓ)-1)/(ε/ℓ))^ℓ+x^σ/(σ log x)((e^(εσ/ℓ)-1)/(εσ/ℓ))^ℓ+O(x^(σ/2)/(σ log x)).
- ((e^(εσ/ℓ)-1)/(εσ/ℓ))^ℓ=1+O(σε) for 0<σ<=1 <= Taylor; gives plus sign of (2.6).
- [p. 9] Minus sign:
(2.8) (log x)(F(-log x)-F(-σ log x))=x((e^(ε/ℓ)-1)/(ε/ℓ))^ℓ-(x^σ/σ)((e^(εσ/ℓ)-1)/(εσ/ℓ))^ℓ+O(sqrt(x)).
- Put a=(e^(ε/ℓ)-1)/(ε/ℓ), b=(e^(σε/ℓ)-1)/(σε/ℓ); a>b>=1 (as printed; at σ=1 equality).
(2.9) (log x)(F(-log x)-F(-σ log x))=xa^ℓ-(x^σ/σ)b^ℓ+O(sqrt(x)).
- a^ℓ-b^ℓ << (a-b)ℓ a^ℓ.
(2.10) xa^ℓ-(x^σ/σ)b^ℓ=(x-x^σ/σ)a^ℓ+(x^σ/σ)(a^ℓ-b^ℓ)=(x-x^σ/σ)a^ℓ+O((x^σ/σ)(a-b)ℓ a^ℓ).
- a^ℓ=1+O(ε); a-b=sum_(n>=1)(1-σ^n)(ε/ℓ)^n/(n+1)! <=sum_(n>=1)n(1-σ)(ε/ℓ)^n/(n+1)! << (1-σ)ε/ℓ.
(2.11) (log x)(F(-log x)-F(-σ log x))=(x-x^σ/σ)(1+O(ε))+O((x^σ/σ)(1-σ)ε)+O(sqrt(x)) <= (2.9),(2.10).
- σ^(-2)x^σ<=x for σ>3/4, x>=10; (x^σ/σ)(1-σ)=σ(x^σ/σ^2-x^σ/σ)<=σ(x-x^σ/σ).
(2.12) (log x)(F(-log x)-F(-σ log x))=(x-x^σ/σ)(1+O(ε))+O(sqrt(x)) <= (2.11); divide by log x.

(2.13) ψ̃_C(x;f)=ψ̃_C(x,L/F;f)=sum_𝔫 Λ_F(𝔫)1_C(𝔫)f(log N𝔫/log x), for integer ℓ>=2, x>=3, ε∈(0,1/4).

[p. 9–10] **Lemma 2.3.** Let ℓ>=2 integer, x>=3, ε∈(0,1/4). Then ψ_C(x)<=ψ̃_C(x;f)+O(n_F sqrt(x))<=ψ_C(xe^ε). Moreover ψ̃_C(x;f)=ψ_C(x)+O(n_F sqrt(x)+εx).

Proof.
- sum_(sqrt(x)<=N𝔫<=x) Λ_F(𝔫)1_C(𝔫)<=ψ̃_C(x;f)<=ψ_C(xe^ε) <= Lemma 2.2(i,ii),(2.2),(2.13).
- sum_(z<=N𝔫<=y)Λ_F(𝔫)1_C(𝔫)<=n_F sum_(z<=n<=y)Λ_Q(n)<<n_F(y-z) for 2<=z<=y, as printed.
- Apply (2.2) to differences. [note: the last displayed short-interval bound is printed without restrictions on interval length; it is not valid for arbitrary y=z. The O-term and chained inequality in the statement are retained as printed.]

[p. 10] **§2.3. Dedekind zeta functions and Hecke L-functions.** Assume L/K abelian.

(2.14) ζ_L(s)=prod_χ L(s,χ,L/K).

- χ irreducible one-dimensional Artin characters of Gal(L/K); Artin L(s,χ,L/K)=Hecke L(s,χ,K) for primitive Hecke χ <= class field theory. Abbreviate L(s,χ); 𝔣_χ integral conductor in O_K.
- Nonnegative integers a(χ)+b(χ)=n_K; γ(s,χ)=[π^(-s/2)Γ(s/2)]^a(χ)[π^(-(s+1)/2)Γ((s+1)/2)]^b(χ); δ(χ)=1 if χ trivial, else 0.
- ξ(s,χ)=[s(1-s)]^δ(χ)(D_K N𝔣_χ)^(s/2)γ(s,χ)L(s,χ).

(2.15) ξ(s,χ)=ε(χ) ξ(1-s,overline(χ)), |ε(χ)|=1.

- ξ entire of order 1, nonzero at s=0; L has simple pole at s=1 iff χ trivial. Nontrivial zeros of L= zeros of ξ, 0<Re ρ<1; trivial zeros offset poles of γ at non-negative integers (as printed), order at most n_K.
- ζ_L is the case K=L and χ trivial.

(2.16) ξ_L(s)=[s(1-s)]D_L^(s/2)[π^(-s/2)Γ(s/2)]^a_L[(2π)^(-s)Γ((s+1)/2)]^b_L ζ_L(s), integers a_L,b_L>=0, a_L+b_L=[L:Q].

(2.17) ord_(s=ω) ζ_L(s)=a_L for ω=-2,-4,...; b_L for ω=-1,-3,...; a_L-1 for ω=0.
[note: the text calls the trivial zeros non-negative integers, despite the negative values in (2.17); the factor (2π)^(-s) in (2.16) differs from γ(s,χ) above.]

[p. 11]
(2.18) log D_L=sum_χ log(D_K N𝔣_χ) <= conductor-discriminant formula.

(2.19) log D_L<=[L:K]log(D_K 𝒬) <= (1.11),(2.18).

**Lemma 2.4.** If L/K abelian, log D_L << (D_K 𝒬 n_K^(n_K))^2.

Proof.
- L contained in a ray class field L' of K whose Artin conductor has norm <=𝒬 <= class field theory.
- [L:K]<=[L':K]<=D_K 𝒬 e^O(n_K) <= [16,Lemma 1.16].
- Conclude via (2.19).

**Lemma 2.5 ([9,Lemma 5.4]).** If t real and χ a Hecke character of K,

#{ρ=β+iγ: L(ρ,χ)=0, 0<β<1, |γ-t|<=1} << log(D_K N𝔣_χ)+n_K log(|t|+3),

counting zeros with multiplicity.

**Lemma 2.6 ([9,Lemma 5.6]).** Let χ be a Hecke character of K. -(L'/L)(s,χ)<<log(D_K N𝔣_χ)+n_K log(|Im(s)|+3) uniformly for Re(s)=-1/2.

[p. 11] **§3. Theorem 3.1 (Zero-free region).** Assume L/K abelian, Q as (3.1). There exists c_4>0 such that ζ_L(s)=prod_χ L(s,χ,L/K) has at most one zero in Re(s)>1-Δ(|Im(s)|+3), where

(3.2) Δ(t)>=c_4/log(Qt^n_K), t>=3.

If such an exceptional zero β_1 exists, it is real, simple, and attached to L(s,χ_1) for a real Hecke character χ_1.

Proof.
- [16, Thm 1.9].

[p. 12] **Theorem 3.2 (Log-free zero density estimate).** There exists an integer c_5>=1 such that uniformly for any 0<σ<1 and T>=1,

(3.4) sum_χ N(σ,T,χ) << B_1 (QT^n_K)^(c_5(1-σ)),

(3.5) B_1=B_1(T)=min{1,(1-β_1)log(QT^n_K)}.

Proof.
- Take ε_0>0 sufficiently small absolute effective. For 1-ε_0<σ<1 and T>=1, sum_χ N(σ,T,χ)<<(QT^n_K)^(c_5(1-σ)), regardless of β_1 <= [14,Thm 3.2] or [15,Thm 4.5].
- If β_1 exists in same range, sum_χ N(σ,T,χ)<<(1-β_1)log(QT^n_K)(QT^n_K)^(c_5(1-σ)) <= [16,Thm 4.3].
- Combine to obtain (3.4),(3.5) for 1-ε_0<σ<1,T>=1.
- Enlarge c_5, use Lemma 2.5 trivial bound and Theorem 3.3 to extend to 0<σ<1-ε_0.
[note: (3.3) includes β_1 when σ<β_1; (3.4) as printed does not explicitly exclude it despite the factor B_1. The proof of Lemma 4.5 needs the nonexceptional zeros. If no β_1, B_1=1 as specified on p.15.]

**Theorem 3.3 (Stark's bound).** Let β_1=1-λ_1/log Q be a real zero of a real Hecke character χ of the abelian extension L/K. Then λ_1>>Q^(-2).

Proof.
- χ trivial: apply (1.4) to ζ_K(s).
- χ quadratic: apply (1.4) to ζ_K(s)L(s,χ,L/K), the Dedekind zeta of the quadratic extension of K defined by χ.
- This is the refined effective lower bound needed below.

[p. 13] **§4.1. Proposition 4.1.** Assume L/K abelian with Galois group G and C⊆G a conjugacy class. Let f=f(·;x,ℓ,ε) as in Lemma 2.2 with

(4.1) ε=8ℓ x^(-1/(8ℓ)), ℓ=4c_5 n_K.

If 2<=Q<=x^(1/(36c_5)) and ε<1/4, then

(4.2) (|G|/|C|)ψ̃_C(x;f)=(x-χ_1(C)x^β_1/β_1)(1+O(exp(-(c_4/2)log x/log Q)+exp(-sqrt(c_4(log x)/(4n_K))))).

**Remark 4.2.** c_4,c_5 as in Theorems 3.1,3.2. For §4 assume ε∈(0,1/4) and ℓ>=2 arbitrary unless specified; proof of proposition in §4.5 after lemmas.

[p. 13] **Lemma 4.3.** If x>=3, then

(|G|/|C|)ψ̃_C(x;f)/log x=F(-log x)-χ_1(C)F(-β_1 log x)-sum_χ overline(χ)(C) sum^*_(ρ_χ) F(-ρ_χ log x)+O((2ℓ/ε)^ℓ log D_L/(x^(1/4)log x)+n_L/log x),

where sum^* is over all nontrivial zeros ρ_χ!=β_1 of L(s,χ), counted with multiplicity; omit F(-β_1 log x) if exceptional β_1 absent.

Proof.
(4.3) (|G|/|C|)ψ̃_C(x;f)=sum_χ overline(χ)(C)I_χ, I_χ=(log x)/(2πi) int_(2-i inf)^(2+i inf) -(L'/L)(s,χ)F(-s log x) ds <= (2.1),(2.13), Lemma 2.2, Mellin inversion.
- Shift each contour to Re(s)=-1/2; F entire; residues from simple pole at 1 for trivial χ, zero at 0 of order <=n_K, all nontrivial ρ_χ.
- -(log x)/(2πi) int_(-1/2-i inf)^(-1/2+i inf) (L'/L)(s,χ,L/K) F(-s log x) ds << (2ℓ/ε)^ℓ log(D_K N𝔣_χ)/x^(1/4) <= Lemma 2.6, Minkowski n_K<<log D_K, Lemma 2.2(vi).
(4.4) I_χ/log x=δ(χ)F(-log x)-sum^*_(ρ_χ)F(-ρ_χ log x)+O(F(0)n_K+(2ℓ/ε)^ℓ log(D_K N𝔣_χ)/(x^(1/4)log x)).
- [p. 14] Here ρ_χ runs over all nontrivial zeros including β_1 if it exists (as specified immediately after (4.4), despite star).
- Insert (4.4) in (4.3), separate β_1, divide by log x: error O(|F(0)|n_K/log x sum_χ |overline(χ)(C)|+(2ℓ/ε)^ℓ/(x^(1/4)log x) sum_χ |overline(χ)(C)|log(D_K N𝔣_χ)) reduces to stated error <= |χ(C)|=1, (2.18), n_K sum_χ 1=[L:K]n_K=n_L, Lemma 2.2(iv).

[p. 14] **Lemma 4.4.** If x>=3, sum_χ sum_(ρ_χ, |ρ_χ|<=1/4)|F(-ρ_χ log x)|<<x^(1/4)log D_L.

Proof.
- sum_χ sum^*_(|ρ_χ|<=1/4)|F(-ρ_χ log x)| << sum_χ sum^*_(|ρ_χ|<=1/4)x^(1/4) << x^(1/4)sum_χ(log(D_K N𝔣_χ)+n_K) <= Lemmas 2.2(iv),2.5.
- Minkowski n_K<<log D_K and (2.18) give result.

**Lemma 4.5.** Keep assumptions and notation of Lemma 4.3; select ε,ℓ as in (4.1), assume ε<1/4. For 2<=Q<=x^(1/(8c_5)),

(4.5) log x sum_χ sum^*_(ρ_χ, |ρ_χ|>=1/4)|F(-ρ_χ log x)| << ν_1 x exp(-η(x)/2),

where

(4.6) ν_1=(1-β_1)log Q if β_1 exists; 1 otherwise,

(4.7) η(x)=inf_(t>=3)[Δ(t)log x+log t].

Proof.
- Set T_0=0, T_j=2^(j-1), j>=1.
(4.8) Z_j=(log x)/x sum_χ sum_(ρ_χ=β_χ+iγ_χ, T_(j-1)<=|γ_χ|<=T_j, |ρ_χ|>=1/4) |F(-ρ_χ log x)|, j>=1. [note: (4.8) is printed without a star; the bound using Theorem 3.1 excludes β_1.]
- For ρ=β+iγ in Z_j, |ρ|>=max{T_(j-1),1/4}>=T_j/4, |ρ|>>|γ|+3.
- (log x)/x |F(-ρ log x)| << x^(β-1)/|ρ| (2ℓ/(ε|ρ|))^(ℓ(1-β)) << T_j^(-1/2)(|γ|+3)^(-1/2)x^(-(1-β)/2)(x^(3/8)T_j^ℓ)^(-(1-β)) <= Lemma 2.2(iv), α=ℓ(1-β), (4.1).
- [p. 15] Since Q<=x^(1/(8c_5)), ℓ=4c_5 n_K,
(4.9) (log x)/x |F(-ρ log x)| << T_j^(-1/2)(|γ|+3)^(-1/2)x^(-(1-β)/2)(QT_j^n_K)^(-2c_5(1-β)).
- (|γ|+3)^(-1/2)x^(-(1-β)/2)<=(|γ|+3)^(-1/2)x^(-Δ(|γ|+3)/2)<=exp(-η(x)/2) <= Theorem 3.1,(4.7).
- Z_j << exp(-η(x)/2)T_j^(-1/2) sum_χ sum_(ρ_χ, T_(j-1)<=|γ_χ|<=T_j)(QT_j^n_K)^(-2c_5(1-β)) <= (4.8),(4.9).
- Set N(σ,T)=sum_χ N(σ,T,χ). Partial summation and Theorem 3.2 give
  exp(η(x)/2) T_j^(1/2)Z_j << int_0^1 (QT_j^n_K)^(-2c_5 α) dN(1-α,T_j)
  << (QT_j^n_K)^(-2c_5)N(0,T_j)+log(QT_j^n_K) int_0^1 (QT_j^n_K)^(-2c_5 α)N(1-α,T_j) dα
  << B_1(T_j)[(QT_j^n_K)^(-c_5)+log(QT_j^n_K) int_0^1 (QT_j^n_K)^(-c_5 α)dα] << B_1(T_j).
- If no β_1, B_1(T_j)=1=ν_1; otherwise B_1(T_j)T_j^(-1/4)<=(1-β_1)sup_(t>=1)[log(Qt^n_K)t^(-1/4)]<<(1-β_1)log Q=ν_1 <= (3.5); supremum at t<<1 since n_K<=log Q.
- sum_(j>=1)Z_j<<exp(-η(x)/2)sum_(j>=1)(B_1(T_j)/T_j^(1/4))T_j^(-1/4)<<ν_1 exp(-η(x)/2)sum_(j>=1)2^(-j/4)<<ν_1 exp(-η(x)/2); (4.8) implies (4.5).

[p. 15] **Lemma 4.6.** Let η as in (4.7). If x>=2 then exp(-η(x))<=exp(-c_4 log x/log Q)+exp(-sqrt(c_4(log x)/n_K)).

Proof.
- η(x)>=inf_(u>=0)φ_x(u), φ_x(u)=c_4 log x/(log Q+n_K u)+u <= Theorem 3.1,(4.7), t=e^u.
- φ_x(u)->inf as u->inf; by calculus,
(4.10) η(x)>=c_4 log x/log Q if 2<=x<=exp((log Q)^2/(c_4 n_K)); η(x)>=sqrt(c_4 log x/n_K) if x>=exp((log Q)^2/(c_4 n_K)).
- Exponentiate.

[p. 16] **§4.5. Proof of Proposition 4.1.**
- Select (4.1), ε<1/4, 2<=Q<=x^(1/(36c_5)).
- (|G|/|C|)ψ̃_C(x;f)=(log x)[F(-log x)-χ_1(C)F(-β_1 log x)]+O(ν_1 x exp(-η(x)/2)+𝓔(x)) <= Lemmas 4.3–4.5.
- 𝓔(x)=x^(-1/4)(2ℓ/ε)^ℓ log D_L+n_L+x^(1/4)(log x)(log D_L)<<x^(1/4)(log D_L)(log x) <= (4.1), Minkowski n_L<<log D_L.
- log D_L<<Q^2<<x^(1/10) <= Lemma 2.4, x>=Q^(36c_5), c_5>=1; hence 𝓔(x)<<sqrt(x).
(4.11) (|G|/|C|)ψ̃_C(x;f)=(x-χ_1(C)x^β_1/β_1)(1+O(n_K x^(-1/(32c_5 n_K))))+O(ν_1 x exp(-η(x)/2)+sqrt(x)) <= Lemma 2.2(v),(4.1), noting β_1>1/2 (as printed; Lemma 2.2(v) requires β_1>3/4).
- Claim:
(4.12) x-χ_1(C)x^β_1/β_1 >> ν_1 x >> x^(3/4).
- If no β_1, ν_1=1 and immediate.
- If β_1 exists, (1-β_1)log x<1: x-χ_1(C)x^β_1/β_1>=x(1-x^(-(1-β_1))/β_1)>=(1-β_1)x log(x/e)>>(1-β_1)x log Q=ν_1 x, citing x>=Q^(36c_5) and e^(-t)>=1-t for 0<t<1. [note: the second >= is printed in this direction; e^(-t)>=1-t does not imply it.]
- If β_1 exists and (1-β_1)log x>=1: x-χ_1(C)x^β_1/β_1>=x(1-x^(-(1-β_1))/β_1)>=x(1-2e^(-1))>>x>>ν_1 x <= β_1>1/2.
- ν_1>>Q^(-2)>>x^(-1/4) <= Theorem 3.3, x>=Q^(36c_5); proves (4.12) as argued.
(4.13) (|G|/|C|)ψ̃_C(x;f)=(x-χ_1(C)x^β_1/β_1)(1+O(exp(-η(x)/2)+n_K x^(-1/(32c_5 n_K)))) <= (4.11),(4.12).
- n_K x^(-1/(32c_5 n_K))<<x^(-1/(300c_5 n_K))<<exp(-sqrt(c_4(log x)/(4n_K))) for x>=Q^(36c_5); apply Lemma 4.6 to (4.13) to obtain (4.2).

[p. 16] **§5.1. Theorem 5.1.** Assume L/K abelian with Galois group G; C⊆G conjugacy class; Q as in (3.1). For 2<=Q<=x^(1/c_2),

(5.1) π_C(x,L/K)=(|C|/|G|)(Li(x)-χ_1(C)Li(x^β_1))(1+O(exp(-(c_4/4)log x/log Q)+exp(-sqrt(c_4(log x)/(8n_K))))),

where β_1 is a putative exceptional zero with associated real Hecke character χ_1 of L/K.

Proof.
- Put g(x)=x-χ_1(C)x^β_1/β_1, ε as (4.1). 2<=Q<=x^(1/c_2) ensures ε<1/4 for sufficiently large c_2.
(5.2) ψ_C(x)<=(|C|/|G|)g(x)(1+O(exp(-(c_4/2)log x/log Q)+exp(-sqrt(c_4(log x)/(4n_K))))) for x>=Q^(36c_5) <= Proposition 4.1,Lemma 2.3.
- [p. 17] Write y=xe^ε; ψ_C(y)>=(|C|/|G|)g(ye^(-ε))(1+O(exp(-(c_4/2)log y/log Q)+exp(-sqrt(c_4(log y)/(4n_K))))) for y>=2Q^(36c_5) <= same results.
- |g(ye^(-ε))-g(y)e^(-ε)| <= y^β_1/β_1 (e^(-εβ_1)-e^(-ε))<<yε(1-β_1)<<εg(y) <= (4.12), elementary estimates.
- g(ye^(-ε))=g(y)(1+O(ε)); ε<<n_K y^(-1/(32c_5 n_K))<<y^(-1/(300c_5 n_K))<<exp(-sqrt(c_4(log y)/(4n_K))) for y>=2Q^(36c_5) <= (4.1).
- ψ_C(y)>=(|C|/|G|)g(y)(1+O(exp(-(c_4/2)log y/log Q)+exp(-sqrt(c_4(log y)/(4n_K))))) for y>=2Q^(36c_5).
- Compare (5.2): ψ_C(x)=(|C|/|G|)g(x)(1+O(exp(-(c_4/2)log x/log Q)+exp(-sqrt(c_4(log x)/(4n_K))))) for x>=Q^(40c_5).
(5.3) x^σ/(σ log x)+int_(sqrt(x))^x t^(σ-1)/(σ(log t)^2)dt=int_(x^(σ/2))^(x^σ) dt/log t=Li(x^σ)+O(sqrt(x)/log x), for 1/2<σ<=1. [note: first equality as printed omits the lower-end term x^(σ/2)/(σ log sqrt(x)).]
- (|G|/|C|)π_C(x)=(Li(x)-χ_1(C)Li(x^β_1))(1+O(exp(-(c_4/4)log x/log Q)+exp(-sqrt(c_4(log x)/(8n_K)))))+𝓔_0(x), x>=Q^(40c_5), 𝓔_0(x)=log D_L+n_K sqrt(x)/log x <= Lemma 2.1,(5.3).
- 𝓔_0(x)<<sqrt(x) for x>=Q^(40c_5) <= Lemma 2.4,n_K<<log x; absorb using (4.12). Take c_2 sufficiently large.

[p. 17] **§5.2. Lemma 5.2 (Murty–Murty–Saradha).** Let L/F be a Galois extension of number fields with Galois group G, C⊆G conjugacy class. Let H be a subgroup of G with C∩H nonempty, K the fixed field of L by H, g∈C∩H, C_H(g) the conjugacy class in H containing g. If x>=2,

|π_C(x,L/F)-(|C|/|G|)(|H|/|C_H|)π_(C_H)(x,L/K)| <= (|C|/|G|)(n_L sqrt(x)+(2/log 2)log D_L).

Proof.
- [11, proof of Prop. 3.9].

**Proof of Theorem 1.4.**
- Apply Lemma 5.2 to abelian L/K (H as in theorem), then Theorem 5.1. For 2<=Q<=x^(1/c_2),
(5.4) (|G|/|C|)π_C(x,L/F)=(Li(x)-χ_1(C)Li(x^β_1))(1+O(exp(-(c_4/4)log x/log Q)+exp(-sqrt(c_4(log x)/(8n_K)))))+O(n_L sqrt(x)+log D_L).
- [p. 18] Q=Q(L/K) as in (3.1); c_2>=20 may be assumed; n_L sqrt(x)+log D_L<<x^(5/8) for x>=Q^c_2 <= Lemma 2.4, Minkowski n_L<<log D_L.
- Absorb into first error of (5.4) via (4.12) and x^(5/8-3/4)=x^(-1/8)<<exp(-sqrt(c_4(log x)/(8n_K))). Thus Theorem 1.4.

**Theorem 1.4 implies Theorem 1.1.**
- Fix g∈C; H=<g> cyclic, K its fixed field, n_K<=n_L.
- D_L^(1/|H|)<=D_K 𝒬<=D_L^(1/φ(|H|)) <= equation immediately below [14, Eq. 1-7].
- Substitute in Theorem 1.4. Corollaries 1.2 and 1.3 as in §1.2.

[p. 18] **§6. Reduced composition of beta-sieves.** Λ',Λ'' have same sifting level z and level of distribution R; λ'_1=λ''_1=1, |λ'_d|<=1, |λ''_d|<=1; support on squarefree d<R with prime factors <=z. Put s=log R/log z. Multiplicative g',g'' satisfy

(6.1) 0<=g'(p)<1, 0<=g''(p)<1, g'(p)+g''(p)<1 for all primes p.

Assume K>1, κ>0 such that for all 2<=w<=z,

(6.2) prod_(w<=p<z)(1-g'(p)/(1-g'(p)-g''(p)))^(-1)<=K(log z/log w)^κ,
and prod_(w<=p<z)(1-g''(p)/(1-g'(p)-g''(p)))^(-1)<=K(log z/log w)^κ.

(6.3) G=sum_(gcd(d_1,d_2)=1) λ'_(d_1)λ''_(d_2)g'(d_1)g''(d_2).

**Theorem 6.1.** Assume s>9κ+1+10log K, (6.1) and (6.2). If both Λ',Λ'' upper bound beta sieves, then

G<=prod_p(1-g'(p)-g''(p)){1+e^(9κ-s)K^10}^2.

If Λ' lower bound beta sieve and Λ'' upper bound beta sieve, then

G>=prod_p(1-g'(p)-g''(p)){1-e^(9κ-s)K^10}.

Proof (with Lemma 6.2).
- [p. 19] Assume lower/upper case; upper/upper analogous.
(6.4) θ'_1=θ''_1=1, θ'_n<=0<=θ''_n for n>=2, θ'=1*λ', θ''=1*λ''.
(6.5) G=sum_(gcd(b_1,b_2)=1)θ'_(b_1)θ''_(b_2)g'(b_1)g''(b_2) prod_(p not dividing b_1 b_2)(1-g'(p)-g''(p)) <= [5,Lemma 5.6],(6.3).
- Define multiplicative functions supported on squarefree numbers: h̃'(p)=g'(p)/(1-g'(p)-g''(p)), h̃''(p)=g''(p)/(1-g'(p)-g''(p)), g̃'(p)=g'(p)/(1-g''(p)), g̃''(p)=g''(p)/(1-g'(p)).
(6.6) h̃'(p)=g̃'(p)/(1-g̃'(p)), h̃''(p)=g̃''(p)/(1-g̃''(p)).
- h̃',h̃''>=0, 0<=g̃',g̃''<1 <= (6.1).
- G=prod_p(1-g'(p)-g''(p)) sum_(gcd(b_1,b_2)=1)θ'_(b_1)θ''_(b_2)h̃'(b_1)h̃'(b_2) <= insert definitions in (6.5). [note: the second h̃' is printed with a single prime, but subsequent formulas use h̃''.]
- If gcd(b_1,b_2)!=1 then θ'_(b_1)θ''_(b_2)h̃'(b_1)h̃''(b_2)<=0 <= (6.4); introduce those terms for lower bound.
(6.7) G>=prod_p(1-g'(p)-g''(p))(sum_(b_1)θ'_(b_1)h̃'(b_1))(sum_(b_2)θ''_(b_2)h̃''(b_2)).
- Apply Lemma 6.2 below.

[p. 19] **Lemma 6.2.** If Λ' is a lower bound beta sieve with β=9κ+1 and s>=β, then sum_b θ'_b h̃'(b)>=1-e^(9κ-s)K^10. If Λ'' is an upper bound beta sieve with β=9κ+1 and s>=β, then sum_b θ''_b h̃''(b)<=1+e^(9κ-s)K^10.

Proof.
- Use Fundamental Lemma [5,Lemma 6.8]: begin [5,Eq. 6.40] replacing D,h,g by R,h̃',g̃' (or R,h̃'',g̃'').
- V(z)=prod_(p<z)(1-g̃'(p)) by [5,p.56]; [5,Eq. 5.38] corresponds to (6.2) as asserted.
- Define V_n as at top of [5,p.63], obtain [5,Eqs. 6.43,6.44]; same truncation parameters, [5,§6.5] yields lemma.
[note: (6.2) is printed with h̃'=g'/(1-g'-g'') in the factor 1-h̃', not g̃' as in V(z); this distinction is retained.]

[p. 20] **Theorem 6.1 (conclusion).**
- By Lemma 6.2, sum_(b_1)θ'_(b_1)h̃'(b_1)>=1-e^(9κ-s)K^10>0 since s>9κ+1+10log K.
- sum_(b_2)h̃''(b_2)θ''_(b_2)>=h̃''(1)θ''_1=1 <= positivity,(6.4).
- Insert into (6.7) for lower bound. For upper/upper, analogous steps reverse bound when adding the nonnegative noncoprime terms; apply Lemma 6.2 twice.

[p. 20] **§7.1. Proof of Theorem 1.6 (setup).** Recall positive definite primitive f(u,v), D<0, class number h(D), stab(f) from §1.3.
- Choose 1<=R<=x^(1/10). Weights Λ',Λ'' supported on squarefree d|P.

(7.1) λ'_1=λ''_1=1, |λ'_d|<=1, |λ''_d|<=1 for d>=1; λ'_d=λ''_d=0 for d>=R.

(7.2) S(x)=S(x;Λ',Λ'')=(1/|stab(f)|) sum_(u,v∈Z, f(u,v)<=x)1_Podd(f(u,v))(sum_(d_1|u)λ'_(d_1))(sum_(d_2|v)λ''_(d_2)).

(7.3) S(x)=sum_(d_1,d_2, gcd(d_1,d_2)=1)λ'_(d_1)λ''_(d_2) A_(d_1,d_2)(x) <= interchange sums; common prime divisor would give its square dividing f(u,v).

(7.4) A_(d_1,d_2)(x)=(1/|stab(f)|)sum_(f(u,v)<=x,d_1|u,d_2|v)1_Podd(f(u,v)).

(7.5) g'(p)=1/(p-(D|p)) if p|P and p does not divide c, 0 otherwise; g''(p)=1/(p-(D|p)) if p|P and p does not divide a, 0 otherwise; extend multiplicatively.

[p. 21]
(7.6) (D|2)=0 if 2|D; 1 if D≡1 (mod 8); -1 if D≡5 (mod 8). For p!=2 use Legendre symbol.

**Lemma 7.1.** Let γ>0, ϑ>0 sufficiently small absolute constants; d_1,d_2 relatively prime integers dividing P. If |d_1 d_2 D|<=x^γ then

(7.7) A_(d_1,d_2)(x)=g'(d_1)g''(d_2)(Li(x)-Li(x^β_1))/h(D){1+O(ε_(d_1d_2)(x))}+O(sqrt(x)log x),

where β_1 is a simple real zero of ζ_(Q(sqrt(D)))(s) if it exists, and

(7.8) ε_d(x)=ε_d(x;D)=exp(-ϑ log x/log|dD|)+exp(-sqrt(ϑ log x)), d>=1.

Proof postponed to §7.2.

**Remark 7.2.** In the remainder of proof of Theorem 1.6, ϑ may vary from line to line; this occurs finitely many times.

**Remark 7.3.** Sieve requires asymptotic (7.7) with small remainders. Stronger version of (1.2) in [12] yields

(7.9) A_(d_1,d_2)(x)=(g'(d_1)g''(d_2)/h(D))(Li(x)+O(x exp(-c_1 sqrt(log x)))), log x >> (log|d_1d_2D|)^2+1/(1-β_1).

Best unconditional effective bound quoted is (1-β_1)^(-1)<<|D|^(1/2)log|D|; this worsens permissible |D|,z. Variants of (1.6) in [14,15,16] only give upper/lower bounds and cannot supply the needed local asymptotics. Theorem 1.4 supplies (7.7) with x polynomial in |D|,d_1,d_2 even if β_1 exists.

**Theorem 1.6 (continued).**
(7.10) R=z^((1/sqrt(η))loglog z).
- Assumed z<=x^(η/loglog x), |D|<=x^(η/loglog z) => R<=x^(1/10), |d_1d_2D|<=x^(4sqrt(η)) for all d_1,d_2<R.
(7.11) S(x)=(𝒢+O(ℛ))(Li(x)-Li(x^β_1))/h(D)+O(x^(3/4)) <= Lemma 7.1, (7.1),(7.3),
  𝒢=sum_(d_1,d_2,gcd(d_1,d_2)=1)λ'_(d_1)λ''_(d_2)g'(d_1)g''(d_2),
  ℛ=sum_(d<R^2,d|P)(τ(d)/φ(d)) ε_d(x).
- τ counts divisors, φ Euler totient.

[p. 22] **§7.1.1. Main term 𝒢; Remark 1.7 casework.**
- Choose Λ' lower and Λ'' upper beta sieves with level R. g',g'' satisfy (6.2) with κ=1, K absolutely bounded (as asserted); s=log R/log z >> η^(-1) for sufficiently small η (as printed).
- Claim g'(p)+g''(p)<1 for all primes, hence (6.1); authors say only p=2, 2|P is a concern. Cases for p=2 dividing P:
  - D≡5 (mod 8): g'(2)+g''(2)<=1/3+1/3<1 <= (7.5),(7.6).
  - D≡1 (mod 8): b odd, ac even. If a+b+c even, a,c opposite parity, g'(2)+g''(2)=1, δ_f(P)=0 by (1.14); sum (1.13) empty (u,v odd, f even). Theorem 1.6 trivial. Otherwise a+b+c odd, a,c same parity and ac even => both even => g'(2)+g''(2)=0<1.
  - 2|D: b even. If a or c even, g'(2)+g''(2)<=1/2<1. Otherwise a,c odd, g'(2)+g''(2)=1, a+b+c even; δ_f(P)=0 and (1.13) empty. Theorem 1.6 trivial.
- [note: only p=2 is considered, though (7.5) also permits a zero local factor when p=3 and (D|3)=1 with 3 not dividing ac. The claim is retained, not repaired.]
(7.12) 𝒢>=δ_f(P){1+O_A((log z)^(-A))} <= Theorem 6.1,(7.10), η=η(A) sufficiently small.
- For both Λ',Λ'' upper bound beta sieves with level of distribution x^(1/10) similarly obtain reverse inequality (as printed; (7.10) specifies R).

[p. 22] **§7.1.2. Remainder ℛ.**
- Dyadic blocks indexed 0<=N<=ceil(2log R/log z). By Cauchy–Schwarz and standard τ,φ estimates,
  sum_(z^N<=d<z^(N+1),d|P) (τ(d)/φ(d))ε_d(x)
  << ε_(z^(N+1))(x) (sum_(z^N<=d<z^(N+1),p|d=>p<=z)1/d)^(1/2) (sum_(z^N<=d<z^(N+1))τ(d)^2 d/φ(d)^2)^(1/2)
  << ε_(z^(N+1))(x)((N+1)log z)^(3/2)(sum_(z^N<=d<z^(N+1),p|d=>p<=z)1/d)^(1/2).
- R^(η'/loglog R)<=z<=R with η'>0 sufficiently small depending only on η, equivalently log R/log z<<loglog z <= (7.10).
- By Hildebrand smooth-number estimate [7,Thm 1] via partial summation and (7.8), preceding block bound
  << [exp(-ϑ log x/((N+1)log z))+exp(-ϑ log x/log|D|)+exp(-ϑ sqrt(log x))]ρ(N)(N+1)^2 log^2 z, ρ Dickman–de Bruijn.
- [p. 23] Sum over 0<=N<=ceil(2log R/log z), use ρ(N)<<N^(-N) for N>=1:
  ℛ << (max_(N>=1)exp(-c log x/(N log z))N^(-N+2))log^2 z+[exp(-ϑ log x/log z)+exp(-ϑ log x/log|D|)+exp(-ϑ sqrt(log x))]log^2 z
  << [exp(-ϑ sqrt(log x loglog x/log z))+exp(-ϑ log x/log z)+exp(-ϑ log x/log|D|)+exp(-ϑ sqrt(log x))]log^2 z.
(7.13) ℛ<<_A(log z)^(-A) <= |D|<=x^(η/loglog z), z<=x^(η/loglog x), η(A) sufficiently small.

[p. 23] **§7.1.3. Conclusion of Theorem 1.6.**
- δ_f(P)>> (log z)^(-2) <= Mertens (nonzero case).
- Insert (7.12),(7.13) in (7.11), increasing the arbitrary A to absorb the local-density factor:
  (1/|stab(f)|)sum_(u,v∈Z,f(u,v)<=x,(uv,P)=1)1_Podd(f(u,v))>=δ_f(P)(Li(x)-Li(x^β_1))/h(D){1+O_A((log z)^(-A))}+O(x^(3/4)), as stated for lower sieve; upper sieve gives reverse inequality.
- If δ_f(P)=0, §7.1.1 says theorem trivial; otherwise δ_f(P)>0.
- 1-β_1 >>_ε |D|^(-1/2-ε) effectively, h(D)<<_ε |D|^(1/2+ε); |D|<=x^(η/loglog z) => (Li(x)-Li(x^β_1))/h(D)>>x^(4/5).
- δ_f(P)>> (log z)^(-2) absorbs O(x^(3/4)) into primary error. Gives (1.13).
[note: a mixed lower/upper product of sieve weights is used as a lower bound in the printed argument; its pointwise comparison to the product of two coprimality indicators is not established by (6.4) alone.]

[p. 23] **§7.2. Proof of Lemma 7.1 (setup).**
- Let f_(d_1,d_2)(s,t)=f(d_1s,d_2t); discriminant D(d_1d_2)^2.
(7.14) A_(d_1,d_2)(x)=(1/|stab(f)|)sum_(p<=x)#{(s,t)∈Z^2:p=f_(d_1,d_2)(s,t)} (p odd prime by (7.4)).
- If (d_1,c)!=1 or (d_2,a)!=1: f_(d_1,d_2) not primitive, represents absolutely bounded number of primes; A_(d_1,d_2)(x)<<1; g'(d_1)g''(d_2)=0, so Lemma 7.1 holds. Otherwise use class field theory.

**Lemma 7.4.** Let O_K ring of integers of K=Q(sqrt(D)). For d>=1 let O_d be the order of discriminant -Dd^2 in K and L_d the ring class field of O_d. If F is a primitive binary quadratic form of discriminant -Dd^2 then |O_d^×|=|stab(F)|. [note: the two signs -Dd^2 are as printed, although D<0 and the forms and orders used in the proof have negative discriminant Dd^2.]

[p. 24] Moreover if C_F is the conjugacy class corresponding to F in Gal(L_d/K), then

#{(s,t)∈Z^2:p=F(s,t)}=|O_d^×| #{𝔭⊆O_K:N𝔭=p,[L_d/K / 𝔭]=C_F}, for p not dividing Dd,

where [L_d/K / 𝔭] is Artin symbol, N=N_(K/Q).

Proof.
- Positive definite form theory [2,3]. O_d^×={±1} unless O_d ring of integers of Q(i) or Q(sqrt(-3)); SL_2 automorphisms of F={±I_2} unless F properly equivalent to x^2+y^2 or x^2+xy+y^2, the unique reduced forms of discriminants -4,-3 respectively. Remaining two cases direct calculation.
- Inequivalent representations of p by F correspond bijectively to degree-one primes 𝔭⊆O_K in class C_F <= [3,Thm 7.7]. Multiply by |stab(F)|=|O_d^×|.

**Lemma 7.1 (conclusion).**
- Assume (d_1,c)=(d_2,a)=1, so f_(d_1,d_2) primitive; use Lemma 7.4 with F=f_(d_1,d_2), d=d_1d_2:
(7.15) A_(d_1,d_2)(x)=(1/|stab(f)|)sum^†_(N𝔭<=x,deg(𝔭)=1)|O_(d_1d_2)^×|+O(sum_(p|Dd_1d_2)1),
  † runs over unramified prime ideals of O_K in L_(d_1d_2) with [L_(d_1d_2)/K / 𝔭]=C_(f_(d_1,d_2)).
- Each prime p|Dd_1d_2 represented by f with absolutely bounded multiplicity; sum_(p|Dd_1d_2)1<<log|Dd_1d_2|<<log x since |d_1d_2D|<=x^γ.
- Add degree-two primes to † sum at error O(|O_(d_1d_2)^×|sqrt(x)log x)=O(sqrt(x)log x).
(7.16) A_(d_1,d_2)(x)=(|O_(d_1d_2)^×|/|stab(f)|)sum^†_(N𝔭<=x)1+O(sqrt(x)log x).
(7.17) sum^†_(N𝔭<=x)1=(Li(x)-θ_1 Li(x^β_1))/h(D(d_1d_2)^2){1+O(ε_(d_1d_2)(x))}, for |d_1d_2D|<=x^γ, γ>0 fixed sufficiently small <= Theorem 1.4, (7.8).
- Claim θ_1=1 if β_1 exists: β_1 real simple zero of ζ_(L_(d_1d_2)), L_(d_1d_2) Galois over Q with K its only quadratic subfield (as asserted) => ζ_K(β_1)=0 <= Heilbronn [6], generalized by Stark [13,Thm 3]; hence χ_1 trivial, θ_1=1. [note: the assertion that K is the only quadratic subfield is printed without further hypotheses; no justification is given for general ring class fields.]
(7.18) h(Dd^2)=(h(D)/[O^×:O_d^×]) d prod_(p|d)(1-(D|p)/p), d>=1 <= [3,Thm 7.4,Cor. 7.28].
- [p. 25] [O_1^×:O_d^×]|O_d^×|=|O_1^×|=|stab(f)| <= Lemma 7.4.
- Insert (7.17),(7.18) into (7.16), d=d_1d_2 squarefree and (d_1,d_2)=1: unit indices cancel, local factors give g'(d_1)g''(d_2) by (7.5), proving (7.7).

[p. 25] **Appendix A. Error term with an exceptional zero.**

(A.1) sum_χ N(σ,T,χ)<<B_1(QT^n_K)^(c_5(1-σ)), B_1=min{1,(1-β_1)log(QT^n_K)}, T>=1 <= Theorem 3.2.

(A.2) sum_χ N(σ,T,χ)<<(QT^n_K)^(c_5(1-σ)) regardless of whether β_1 exists <= (A.1).

**Theorem A.1 (Zero repulsion).** Suppose exceptional zero β_1 of Theorem 3.1 exists. There exists c_6>0 such that for Δ as in Theorem 3.1,

Δ(t)>=min{1/2,c_6 log([(1-β_1)log(Qt^n_K)]^(-1))/log(Qt^n_K)}.

- This follows from Theorem 3.2 as stated; no separate proof printed.
- For integer q>=1, arithmetic progressions correspond to L=Q(e^(2πi/q)), F=K=Q; (A.2) and Theorem A.1 usually yield numerically better results than (A.1), since Stark's bound is adequate. In fields K with small root discriminant, the bound is too weak and linear improvement of (A.1) is required.

**Lemma A.2.** Let η as in (4.7). Suppose β_1=1-λ_1/log Q of Theorem 3.1 exists. There exist absolute constants c_7,c_8,c_9>0 such that if λ_1<=c_7 and Q<=x^(1/c_9),

(A.3) exp(-η(x))<<x^(-1/2)+λ_1^10(exp(-c_6 log x/(2log Q))+exp(-c_8 sqrt((log x)/n_K))) if λ_1>=Q^(-20/n_K),

(A.4) exp(-η(x))<<x^(-1/2)+exp(-10sqrt(log(1/λ_1)))(exp(-c_6 log x/(2log Q))+exp(-c_8 sqrt((log x)/n_K))) if λ_1<Q^(-20/n_K).

Proof.
- [omitted: proof omitted by the authors as tedious, p. 25.]

**Remark A.3.** ν_1 as in (4.6). From (4.11),(4.12), critical estimate at least as strong as

(A.5) ν_1 x exp(-η(x))=o(λ_1 x).

- (A.1) decays linearly in 1-β_1, i.e. ν_1=λ_1, so easily gives (A.5). Using (A.2) is tantamount to ν_1<=1; (A.3) then gives (A.5) when λ_1>=Q^(-20/n_K).
- [p. 26] Otherwise λ_1<Q^(-20/n_K), (A.4) at best gives x exp(-η(x))=o(exp(-10sqrt(log(1/λ_1)))x).
- This range not uniformly excluded by Stark (1.4): e.g. bounded D_K^(1/n_K), unramified L/K (𝒬=1) => Q^(100/n_K)=(D_K 𝒬)^(100/n_K)n_K^100<<n_K^100.
- Stark (1.4) gives λ_1^(-1)<<n_K^(n_K)log D_K, so λ_1^(-1)>>n_K^100>>Q^(100/n_K) may hold. Bounded root discriminant possible since Minkowski n_K<<log D_K tight over all K; infinite class field towers supply such scenarios.
- Authors do not see how to get unconditional linear decay (A.5) using only (A.2) and Theorem A.1.

## Computations

[p. 24] Only direct checks in Lemma 7.4 for unit groups and form stabilizers in discriminants -4 and -3; the paper does not give a computational search, runtime, or numerical tables.

## Remarks

[p. 4–5] The authors leave open extension of Fouvry–Iwaniec [4] to all positive definite primitive forms uniformly in D. Remark 1.5 concerns θ_1's independence of g_C when an exceptional zero exists; Remark 1.7 concerns possible local vanishing; see exact statements above.

[p. 6, 25–26] The separation between the validity range and error quality is the purpose of the log-free density estimate with the exceptional-zero factor. Remark A.3 explains the unresolved difficulty with replacing it by separate density and repulsion bounds for small-root-discriminant fields. Remarks 4.2, 7.2 and 7.3 are retained at their original positions in Proofs. Notes flag apparent inconsistencies in the supplied text; none is silently corrected.

## Cites

[p. 26] Argument references, using the paper's numbers:
- [1] Bombieri 1987: density estimate incorporating zero repulsion (Dirichlet characters).
- [2] Cassels 2008: positive definite quadratic forms, automorphisms (Lemma 7.4).
- [3] Cox 1989: Thm 7.7 prime representations and ideal classes; Thm 7.4, Cor. 7.28 class number formula (7.18).
- [4] Fouvry–Iwaniec 1997: circle-method result on primes u^2+v^2 with u prime; comparison/open extension.
- [5] Friedlander–Iwaniec 2010: §§5.9,6.3–6.5 beta sieves, Lemma 5.6 reduced composition, Eq. 5.38 and Eqs. 6.40,6.43,6.44, Lemma 6.8 Fundamental Lemma.
- [6] Heilbronn 1972: real simple zeros of Dedekind zeta functions, used with [13] for (7.17).
- [7] Hildebrand 1986: Thm 1 smooth-number estimate in §7.1.2.
- [8] Lagarias–Montgomery–Odlyzko 1979: p.283 Mellin inversion (2.2).
- [9] Lagarias–Odlyzko 1977: Thms 1.1,1.2 classical effective Chebotarev, GRH result; Lemmas 5.4,5.6 zero counting and logarithmic derivative.
- [11] Murty–Murty–Saradha 1988: proof of Prop. 3.9, reduction Lemma 5.2.
- [12] V. K. Murty 1997: §4 refinement (1.2), stronger comparison for (7.9).
- [13] Stark 1974: Thm 1' p.148 exceptional-zero lower bound, Thm 3 real simple zero descent; uniqueness of exceptional zero.
- [14] Thorner–Zaman 2017: Thm 3.2 log-free density; (1.6); conductor/discriminant comparison below Eq. 1-7 for Theorem 1.1.
- [15] Thorner–Zaman 2018: Lemma 2.2 smoothing; Thm 4.5 log-free density; (1.6).
- [16] Weiss 1983: Lemma 1.16 ray class degree, Thm 1.9 zero-free region, Thm 4.3 density with exceptional-zero factor.
- [17] Zaman 2017: Thm 1.3.1 alternate lower bound when n_L^(n_L) not negligible relative to powers of D_L.
