L056 | pp 1-45 of 45 | done

# An explicit Chebotarev density theorem under GRH

## Results

[p. 3] **Theorem 1.** Assume GRH. For every x >= 1,

(5) |(|G|/|C|) ψ(C;x) - x| <= sqrt(x)[(log x/(2π)+2) log Δ_L + (log^2 x/(8π)+2)n_L],

and the same bound holds for |(|G|/|C|) ψ_C(x) - x|.

[p. 4] **Corollary 1.** Assume GRH. For every x >= 2,

|(|G|/|C|) π(C;x) - int_2^x du/log u| <= sqrt(x)[(1/(2π)+3/log x) log Δ_L + (log x/(8π)+1/(4π)+6/log x)n_L],

and the same bound holds with π_C(x) instead of π(C;x). [note: JOB cites Corollary 1.2; in this PDF the label is Corollary 1. The definition of π(C;x) on p. 2 contains a log Np weight, but its use in this corollary and §6 is unweighted. Both are retained as printed.]

[p. 4] **Corollary ([7, Corollary 1.4]).** Assume GRH. For every x >= 2,

|π_K(x) - int_2^x du/log u| <= sqrt(x)[(1/(2π)-loglog x/(π log x)+5.8/log x)log Δ_K + (1/(8π)-loglog x/(2π log x)+3.6/log x)n_K log x + 0.3+14/log x].

This is the authors' corrected statement of [7, Corollary 1.4], not a new proof here.

[p. 22] **Theorem 2.** (GRH) For every x >= 4 and T >= 2π,

(30) (|G|/|C|) ψ(C;x)-x <= L_a(x,T,n_L,log Δ_K),

(31) -((|G|/|C|) ψ_C(x)-x) <= L_a(x,T,n_L,log Δ_K)+D(x,T,n_L,log Δ_K)+(|G|/|C|) ℜ_C(x),

where
- L_a(x,T,n,ℒ) = F(x,T)ℒ + G(x,T)n + H(x,T,n).
- F(x,T) = sqrt(x)[log(T/(2π))/π+1.704+1.858/T]+1.075.
- G(x,T) = sqrt(x)[log^2(T/(2π))/(2π)+(2/π+1.858/T)log(T/(2π))-1.633+7.729/T]-1.501.
- H(x,T,n)=H_1(x,T)+H_2(x,T,n).
- H_1(x,T)=(x+2)/T+sqrt(x)(7.834+3.779/T)+8.276.
- H_2(x,T,n)=-sqrt(x)[(0.406+1/(4T))r_1+e_n]+(1-S)log x+S-0.744nδ_C-0.527r_1.
- [p. 23] D(x,T,n,ℒ)=2(S-1)(log x-1)+3-0.445n+2nδ_C-(sqrt(x)/T)[1.167+0.743ℒ/n+0.743log(T/(2π))]n.

[note: (30), (31), (41) print Δ_K; the proof and §5 use Δ_L, including (42). The statement is not silently changed.]

[p. 36] **Theorem 3.** Unconditionally, for T >= T_0 with T_0,D_1,D'_2,D'_3 as in Table 2,

|N(T,χ)-(T/π)log[Q(χ)(T/(2πe))^n_E]-2δ_χ+(a_χ-b_χ)/4| <= D_1(log Q(χ)+n_E log T)+D'_2 n_E+δ_χ D'_3.

Here χ is a primitive finite-order Hecke Größencharakter of E, Q(χ)=Δ_E N_(E/Q)(f(χ)), and N(T,χ) counts nontrivial zeros with |Im ρ|<=T, multiplicities included. For χ trivial, E=L, N(T,χ)=N_L(T), Q(χ)=Δ_L, a_χ-b_χ=r_1. [note: the displayed sign of -2δ_χ inside the absolute value is as printed; the proof p. 43 says -2δ_χ is in the main term, and (26) repeats the printed sign.]

[p. 37] Table 2. Columns: D_1; D'_2,D'_3 for T_0=1; D'_2,D'_3 for T_0=2π; D'_2,D'_3 for T_0=10.

| D_1 | D'_2 (1) | D'_3 (1) | D'_2 (2π) | D'_3 (2π) | D'_2 (10) | D'_3 (10) |
|---|---|---|---|---|---|---|
|0.230|16.577|1.330|16.032|0.033|16.004|0.014|
|0.247|8.180|1.435|7.614|0.083|7.585|0.062|
|0.265|6.416|1.515|5.834|0.150|5.805|0.129|
|0.282|5.409|1.598|4.812|0.213|4.783|0.192|
|0.299|4.696|1.699|4.083|0.275|4.053|0.254|
|0.316|4.158|1.814|3.526|0.335|3.495|0.313|
|0.333|3.735|1.961|3.082|0.400|3.050|0.371|
|0.350|3.425|2.185|2.731|0.429|2.698|0.402|
|0.367|3.206|2.426|2.467|0.453|2.432|0.423|
|0.384|3.043|2.687|2.257|0.478|2.221|0.444|
|0.401|2.918|2.966|2.083|0.503|2.044|0.465|
|0.460|2.666|4.082|1.645|0.593|1.598|0.540|

## Notation

[p. 1–2] K,L,E number fields; n_K=[K:Q], r_1(K),r_2(K) real/complex places, Δ_K absolute discriminant; O_K ring of integers; p nonzero prime ideal of O_K unless identified as rational prime; N absolute ideal norm; Λ_K(I)=log Np for I=p^m, m>=1, 0 otherwise. K⊆L Galois, relative discriminant Δ_(L/K), G=Gal(L/K), C conjugacy class, ε_C its indicator. For P over unramified p, [L/K / p] denotes the Frobenius conjugacy class (extended to prime powers coprime to Δ_(L/K)).
- π_C(x)=# {p unramified in L/K: Np<=x, [L/K / p]=C}.
- ψ_C(x)=sum_(I⊆O_K, I unramified, NI<=x) ε_C([L/K / I])Λ_K(I).
- π_C(x) ~ (|C|/|G|)x/log x, equivalently ψ_C(x) ~ (|C|/|G|)x as x->inf (Chebotarev).
- For possibly ramified p choose P|pO_L, I its inertia group, τ any lift of Frobenius P/p.

(1) θ(C;p^m)=(1/|I|)sum_(a in I) ε_C(τ^m a).

- 0<=θ<=1; at unramified p, θ=1 iff τ^m∈C, else 0.
- π(C;x)=sum_(Np<=x) θ(C;p)log Np [note: printed weighted definition; §6 uses π(C;x) unweighted and defines ϑ(C;x) with this weight].
- [p. 3] ψ(C;x)=sum_(NI<=x)θ(C;I)Λ_K(I).

(2) ψ(C;x)=ψ_C(x)+ℜ_C(x).

(3) ℜ_C(x)=sum_(p|Δ_(L/K))sum_(m>=1,Np^m<=x) θ(C;p^m)log Np.

- 0<=ψ_C<=ψ(C;x); upper bounds for ψ and lower bounds for ψ_C suffice.
- π_K,ϑ_K,ψ_K ordinary prime ideal count, logarithmic prime ideal sum and von Mangoldt sum for K; π(x),ϑ(x),ψ_Q(x) corresponding rational functions.
- GRH here is RH for Dedekind zeta functions. The cyclic reduction uses only Hecke L-functions, whose zeros occur in ζ_L.

[p. 6–7] g∈C fixed, H=<g>, E=L^H=L^g; χ runs over characters of H=Gal(L/E); L(s,χ)=L(s,χ,L/E), δ_χ=1 for trivial χ and 0 otherwise. a_χ,b_χ nonnegative integers, a_χ+b_χ=n_E, Q(χ) positive integer.

(10) Γ_χ(s)=[π^(-s/2)Γ(s/2)]^a_χ [π^(-(s+1)/2)Γ((s+1)/2)]^b_χ.

(11) ξ(s,χ)=[s(s-1)]^δ_χ Q(χ)^(s/2) Γ_χ(s)L(s,χ).

(12) ξ(1-s,χ̄)=W(χ)ξ(s,χ), |W(χ)|=1.

- Trivial χ: L(s,χ)=ζ_E(s), a_χ=r_1(E)+r_2(E), b_χ=r_2(E). ξ entire of order 1, nonzero at 0 (class field theory).

(13) ξ(s,χ)=exp(A_χ+B_χ s)prod_(ρ∈Z_χ)(1-s/ρ)exp(s/ρ).

- Z_χ multiset of nontrivial zeros ρ=β+iγ with 0<β<1. Z multiset for ζ_L. Under GRH β=1/2.
- M_C f = sum_χ χ̄(g) f(χ).
- r_1=r_1(L), r_2=r_2(L); δ_C=1 if C trivial, else 0; S as in Lemma 1.
- R_χ, R_C=M_C R_χ as in Lemma 5 (distinct from the ramification term ℜ_C).
- γ also denotes Euler–Mascheroni constant when used in Lemma 4.
- ζ without subscript is the Riemann zeta function; Γ'/Γ digamma. W_L(T)=log Δ_L+n_L log(T/(2π)). N_L(T)=# {ρ∈Z: |γ|<=T}. e_n as in Lemma 9.
- In §5 g (argument of B_b) is integer group order, p its least prime divisor; N(ℒ) bounds the number of ramified prime ideals. The paper also writes n for this number in Lemmas 6–7, and n for degree in Theorem 2.

## Proofs

[p. 3–4] §1. Theorem 1 and Corollary 1: proofs in §§5–6. The estimate improves the coefficients of the announced Oesterlé bound [15]:

(4) |(|G|/|C|)ψ(C;x)-x| <= sqrt(x)[(log x/π+2)log Δ_L+(log^2 x/(2π)+2)n_L], x>=1 under GRH.

- Schoenfeld [22] RH bound |ψ_Q(x)-x|<=sqrt(x)log^2 x/(8π), x>=59 (stated for x>=73.2, checked for [59,73.2]); this is used for L=Q.
- [7, Corollary 1.4] corrected above; proof not reproduced by authors.

[p. 5] §2. Facts: smoothing and reduction to cyclic extensions.

(6.a) ψ^(1)(C;x)=int_0^x ψ(C;t)dt.

(6) ψ(C;x)<= [ψ^(1)(C;x+h)-ψ^(1)(C;x)]/h for h>0; reverse inequality for -x<h<0 <= monotonicity [10].

(7) K(C;s)=sum_(I⊆O_K)θ(C;I)Λ_K(I)(NI)^(-s), Re s>1.

(7.a) ψ^(1)(C;x)=(1/(2πi))int_(2-i inf)^(2+i inf) K(C;s)x^(s+1)/(s(s+1)) ds <= Perron integral [10, Ch. IV §4], [12, §5].

- Irreducible characters φ of G: θ(C;p^m)=(|C|/|G|)sum_φ φ̄(g)φ_K(p^m), where φ_K(p^m)=(1/|I|)sum_(a∈I)φ(τ^m a) <= orthogonality.
- K(C;s)=-(|C|/|G|)sum_φ φ̄(g)(L'/L)(s,φ,L/K) <= Artin L-function Euler factors; Re s>1.

[p. 6] - Deuring–MacCluer reduction [5,13], [12, Lemma 4.1]: f_g indicator of {g} on H. (Ind_H^G f_g)(y)=(1/|H|)sum_(s∈G) f_g(s^(-1)ys) equals |G|/(|C||H|) for y∈C, 0 otherwise.
- f_g=(1/|H|)sum_χ χ̄(g)χ; ε_C=(|C|/|G|)sum_χ χ̄(g)Ind_H^G χ <= orthogonality and induction.
- θ(C;p^m)=(|C|/|G|)sum_χ χ̄(g)χ_K(p^m), χ_K(p^m)=(1/|I|)sum_(a∈I)(Ind_H^G χ)(τ^m a).

(8) K(C;s)=-(|C|/|G|)sum_χ χ̄(g)(L'/L)(s,Ind_H^G χ,L/K)=-(|C|/|G|)sum_χ χ̄(g)(L'/L)(s,χ,L/E).

[p. 7]
(9) ψ^(1)(C;x)=-(|C|/|G|)sum_χ χ̄(g)(1/(2πi))int_(2-i inf)^(2+i inf) (L'/L)(s,χ,L/E)x^(s+1)/(s(s+1))ds <= (7.a),(8).
- H abelian => Hecke L-functions by class field theory, no Artin holomorphy assumption. (10)–(13) via functional equation and Hadamard product.

[p. 8] §3.1. Reduction to Dedekind zeta functions.

(14) (L'/L)(s,χ)=B_χ+sum_(ρ∈Z_χ)[1/(s-ρ)+1/ρ]-(1/2)log Q(χ)-δ_χ[1/s+1/(s-1)]-(Γ'_χ/Γ_χ)(s) <= logarithmic derivative of (11),(13).

(15) (L'/L)(s,χ)=(a_χ-δ_χ)/s+r_χ+O(s) as s->0; (L'/L)(s,χ)=b_χ/(s+1)+r'_χ+O(s+1) as s->-1.

(16) r_χ=B_χ+δ_χ-(1/2)log(Q(χ)/π^n_E)-(a_χ/2)(Γ'/Γ)(1)-(b_χ/2)(Γ'/Γ)(1/2);
r'_χ=-(L'/L)(2,χ̄)-log(Q(χ)/π^n_E)-(n_E/2)(Γ'/Γ)(3/2)-(n_E/2)(Γ'/Γ)(1).
- Compare (14),(16): r_χ=(L'/L)(s,χ)-sum_(ρ∈Z_χ)s/(ρ(s-ρ))+δ_χ(1/s+1/(s-1))+(a_χ/2)[(Γ'/Γ)(s/2)-(Γ'/Γ)(1)]+(b_χ/2)[(Γ'/Γ)((s+1)/2)-(Γ'/Γ)(1/2)].
(17) r_χ=(L'/L)(2,χ)-sum_(ρ∈Z_χ)2/(ρ(2-ρ))+(5/2)δ_χ+b_χ <= s=2. [note: p. 8 image gives coefficient 1/2 of log in r_χ, but r'_χ as printed has no such factor.]

[p. 8–9] **Lemma 1.** Put S=r_1+r_2 if g has order 1, S=r_2-2r_2(E) if order 2, S=0 otherwise, and δ_C=1 for trivial C, 0 otherwise. Then M_C a_χ=sum_χ χ̄(g)a_χ=S, M_C b_χ=sum_χ χ̄(g)b_χ=δ_C n_E-S=δ_C n_L-S.

Proof.
- g=1: prod_χ L(s,χ)=ζ_L(s); M_C a_χ=r_1+r_2=S, M_C b_χ=r_2=n_L-S.
- g order>=2: dual H cyclic generated by φ; real embedding ℓ of E has p_ℓ(χ)=1 for sign local Hecke component, 0 otherwise; s_χ=sum_ℓ p_ℓ(χ); a_χ=r_1(E)+r_2(E)-s_χ <= [9]; sum χ̄(g)a_χ=-sum χ̄(g)s_χ.
- p_ℓ(χχ')≡p_ℓ(χ)+p_ℓ(χ') mod 2 => s_χ=0 for even powers of φ, s_φ for odd; if |H| odd all zero.
- |H| even: sum χ̄(g)a_χ=-s_φ φ̄(g)sum_(k=0..|H|/2-1)(φ̄^2)^k(g); sum vanishes unless φ^2(g)=1 iff |H|=2, then φ(g)=-1.
- p_ℓ(φ)=1 iff ℓ ramifies in L/E => s_φ=r_2(L)-2r_2(E) when |H|=2. Sum a+b=n_E sum χ̄(g)=0 for g!=1; conclusion.
(17.a) 0<=S<=(n_L-r_1)/2+δ_C r_1; for g=1 S=(n_L+r_1)/2, otherwise S<=r_2.

[p. 10] **Lemma 2.** Let L/E cyclic, Z the multiset of nontrivial zeros of ζ_L, f complex with sum_(ρ∈Z)|f(ρ)|<inf. Then M_C sum_(ρ∈Z_χ)f(ρ)=sum_(ρ∈Z)ε(ρ)f(ρ), |ε(ρ)|=1, ε(ρ̄)=overline(ε(ρ)) for every ρ∈Z.

Proof.
- ζ_L=prod_χ L(s,χ) => Z disjoint union of multisets Z_χ (zeros tagged by χ).
- Set ε(ρ)=χ̄(g) for ρ∈Z_χ; ρ̄∈Z_(χ̄) iff ρ∈Z_χ => conjugacy and modulus claims; reorder absolutely convergent sum.

[p. 10] **Lemma 3.** Let Z be the multiset of nontrivial zeros of ζ_L, L/E cyclic, S,ε as in Lemmas 1,2. Then
M_C r_χ=2 sum_(ρ∈Z)ε(ρ)/(ρ(2-ρ)) - n_L/(n_K|C|) sum_(I⊆O_K)θ(C;I)Λ_K(I)(NI)^(-2)+n_Lδ_C-S+5/2.

Proof.
(18) M_C r_χ=2 sum_(ρ∈Z)ε(ρ)/(ρ(2-ρ))+M_C(L'/L)(2,χ)+n_Lδ_C-S+5/2 <= (17), Lemmas 1,2.
(19) M_C(L'/L)(2,χ)=-(|G|/|C|)K(C;2)=-n_L/(n_K|C|)sum_(I⊆O_K)θ(C;I)Λ_K(I)(NI)^(-2) <= (7),(8).
- Substitute (19) in (18). [note: sign of zero sum in Lemma 3 and (18) is positive, while (17) is negative.]

[p. 11] **Lemma 4.** |M_C r'_χ| <= log Δ_L+n_L (ζ'/ζ)(2)+(log(2π)+γ-1)n_Lδ_C, γ=0.5772... Euler–Mascheroni.

Proof.
- (16) gives M_C r'_χ=-M_C(L'/L)(2,χ̄)-M_C log Q(χ)+[n_E log π-(n_E/2)(Γ'/Γ)(3/2)-(n_E/2)(Γ'/Γ)(1)]M_C 1 (the gamma factors as in (16)).
- Replacing C with C^(-1)=[g^(-1)] in (8) and conjugating gives M_C(L'/L)(2,χ̄)=-(|G|/|C|)K(C^(-1);2); by 0<=θ<=1 estimated using (7) by (n_L/|C|)(ζ'/ζ)(2) as printed.
- |sum χ̄(g)log Q(χ)|<=sum log Q(χ)=log Δ_L <= conductor product; (Γ'/Γ)(3/2)+(Γ'/Γ)(1)=2-log 4-2γ, n_E M_C 1=n_Lδ_C.
[note: ζ'/ζ(2)<0; sign in the printed bound/proof is retained.]

[p. 11–12] **Lemma 5.** For any x>1 and character χ, define f_1(x)=sum_(r>=1)x^(1-2r)/(2r(2r-1)), f_2(x)=sum_(r>=2)x^(2-2r)/((2r-1)(2r-2)), R_χ(x)=-(a_χ-δ_χ)(x log x-x)+b_χ(log x+1)-a_χ f_1(x)-b_χ f_2(x), R_C(x)=M_C R_χ(x). Then for any x>1,

R_C(x)=int_0^x log u du-S int_1^(x+1) log u du+(δ_C n_L/2)[log(x^2-1)+x log((x+1)/(x-1))],
R'_C(x)=log x-S log(x+1)+(δ_C n_L/2)log((x+1)/(x-1)).

Proof.
- f_1=(1/2)[x log(1-x^(-2))+log((1+x^(-1))/(1-x^(-1)))]; f_2=1-(1/2)[log(1-x^(-2))+x log((1+x^(-1))/(1-x^(-1)))] <= sum series.
- δ_C=0: Lemma 1 => R_C=-(S-1)(x log x-x)-S(log x+1)-Sf_1+Sf_2=x log x-x+S[x-(x+1)log(x+1)].
- δ_C=1: add n_L(1+log x-f_2)=(n_L/2)[log(x^2-1)+x log((x+1)/(x-1))]. Differentiate for R'_C.

[p. 12–13] §3.2. Bounds for ramification.

**Lemma 6.** Let x>=1. Then ℜ_C(x)<=min(|C|/p,1)𝔫 log x, p smallest prime dividing |G|, 𝔫=sum_(p|Δ_(L/K))1.

Proof.
- (3) bounds ℜ_C by max_(p|Δ_(L/K),m>=1)θ(C;p^m) sum_(p|Δ_(L/K)) log Np floor(log x/log Np) <= max θ 𝔫 log x.
- (1) => θ<=min(|C|/|I|,1); inertia order >=p for ramified p.

[p. 13–16] **Lemma 7.** For 𝔫 as in Lemma 6:
i. If L!=Q[sqrt(±3)] and L!=Q[sqrt(±15)] then 𝔫<=log Δ_L/log 4.
ii. If n_L=3 then 𝔫<=log Δ_L/log 49.
iii. If n_L/n_K is not prime, 𝔫<=log Δ_L/log 22 except the quartic fields with discriminant in {144,225,400,441,3600,7056,176400} (25 fields).
iv. If log Δ_L>exp(1.1714)n_K, then 𝔫<=log Δ_L/(loglog Δ_L-log n_K-1.1714).
- iv valid even for non-Galois L/K. The condition holds except for a few fields when L!=K: n_K=1, Δ_L<=25 (cubic discriminant -23 and 17 quadratic fields); n_K=2, 24 quartics with Δ_L<=634; n_K=3, 4 sextics with Δ_L<=15986; no exceptions n_K>=4.

Proof.
- Assume |G|>=2 else 𝔫=0.
- i, K!=Q: a,b,c numbers of ramified primes of norms 2,3,>=4; a,b<=n_K. Δ_L=Δ_K^[L:K] N(Δ_(L/K))>=Δ_K^2 2^a3^b4^c; Minkowski gives Δ_K^(1/n_K)>=sqrt(3), so Δ_L>=3^n_K 2^a3^b4^c>=4^(a+b+c)=4^𝔫.
- i, K=Q: 𝔫=ω(Δ_L), p_j j-th rational prime, ϑ(p_j)=sum_(k<=j)log p_k. If prod_(k<=j)p_k<=Δ_L<prod_(k<=j+1)p_k, then 𝔫/log Δ_L<=j/ϑ(p_j). ϑ(p_j)/j strictly increasing, j=4 gives <=1/log 4 for reciprocal, prod_(k<=4)p_k=210. For Δ_L∈[30,210), ω<=3 => bound if Δ_L>=64. Δ_L<64: 21+19 quadratic, 4+1 cubic fields; check all except Q[sqrt(±3)], Q[sqrt(±15)] satisfy.
- ii: nontrivial cubic Galois extension forces K=Q, G cyclic order 3. Δ_L square, prime divisors 3 or 1 mod 3; 3|Δ_L =>81|Δ_L [8,3, Th. 6.4.11] => Δ_L>=49^𝔫.
- iii: composite |G| gives intermediate Q⊆K⊂F⊂L. Δ_(L/K)=Δ_(F/K)^[L:F] N_(F/K)(Δ_(L/F)). If p ramifies in F, p^[L:F]|Δ_(L/K); otherwise every q|p in F ramifies in L/F by Galois, so pO_F=prod_q q divides Δ_(L/F) and p^[F:K]|Δ_(L/K). In both cases p^2 divides relative discriminant.
- K=Q: Δ_L=A^2B, B squarefree and B|A. 𝔫/log Δ_K=ω(A^2B)/log(A^2B)<=ω(A)/(2log A)<=j/(2ϑ(p_j)) if A between consecutive primorials. [note: denominator log Δ_K as printed, although K=Q.] j=5 gives <=1/log 22, primorial 2310. If A<2310, ω(A)<=4; bound holds when Δ_L>=22^4=234256. [14, Table 3] restricts degrees n_L<=7 for Δ_L<=234256; n_L=4,6 to test. [17] gives 25 exceptions, all quartic, at discriminants listed; no sextic exceptions.
- K!=Q: S_2,S_3,S_4 classify norms 2,3,4, S_5 norms>=5, a_n=|S_n|. Δ_L>=Δ_K^[L:K](2^a_2 3^a_3 4^a_4 5^a_5)^2, so log Δ_L>=n_L/n_K log Δ_K+2sum_(n=2..5)a_n log n.
(20) (n_L/n_K)log Δ_K>=sum_(n=2..5)a_n log(24/n^2) => log Δ_L>=(log 24)sum a_n.
- a_3<=n_K, a_2+2a_4<=n_K, n_L/n_K>=4 => (20) if log(Δ_K^(1/n_K))>=(1/4)log(24^2/(2^2*3^2))=log 2. [14, Table 3, b=1] for n_K>=3; n_K=2 if Δ_K>=4. For K=Q[sqrt(-3)] S_2 empty, a_3,a_4<=1, still holds.
- iv: p_0=1, define A(x)=(x-ϑ(p_j))/log p_(j+1)+j when x∈[ϑ(p_j),ϑ(p_(j+1))); increasing concave piecewise affine.
- R(x)=x/(log x-1.1714) on x>exp(1.1714); increasing for x>=x_R=exp(2.1714), convex for x<=e x_R, concave for x>=e x_R. Robin [19]: ω(m)<=R(log m) for m>=26. Therefore A(x)<=R(x) on domain: A(ϑ(p_j))=j<=R(ϑ(p_j)) for j>=4 and A(e x_R)<=R(e x_R) by computation; concavity on right; tangent to R at e x_R dominates A on left.
- j_0=floor(𝔫/n_K), x_0=ϑ(p_j_0)+(𝔫/n_K-j_0)log p_(j_0+1); 𝔫=n_K A(x_0).
- Order ramified ideals p_j by rational primes p_(k_j) below them, Np_j=p_(k_j)^f_j. N(Δ_(L/K))=prod_(j=1..𝔫)Np_j=prod p_(k_j)^f_j>=prod p_(k_j) [note: equality with the product of distinct primes ignores multiplicities, as printed]. At most n_K ideals over one rational prime => Δ_L>=N(Δ_(L/K))>=(prod_(k=1..j_0)p_k)^n_K p_(j_0+1)^(𝔫-j_0 n_K).
- log Δ_L>=n_K x_0 => 𝔫/n_K=A(x_0)<=A(log Δ_L/n_K)<=R(log Δ_L/n_K). Last expression is printed as (1/n_K)log Δ_L/(log(Δ_L/n_K)-1.1714) on p.16 [note: differs from Lemma 7(iv)'s loglog Δ_L-log n_K].

[p. 16–17] **Lemma 8.** For every integer n let Λ̃_L(n)=sum_(NI=n)Λ_L(I). For any ℓ>=1 and any rational prime p, sum_(r=1..n_L)Λ̃_L(p^(ℓ n_L+r))>=n_L log p.

Proof.
- LHS=log p sum_(𝔭|p) f_𝔭 sum_(r=1..n_L)sum_(m:mf_𝔭=ℓ n_L+r)1, f_𝔭 inertia degree.
- For each of first e_𝔭 blocks of f_𝔭 consecutive r, pick unique r with ℓ n_L+r≡0 mod f_𝔭, m=(ℓ n_L+r)/f_𝔭. Gives >=e_𝔭 terms since e_𝔭 f_𝔭<=n_L; sum_(𝔭|p)e_𝔭 f_𝔭=n_L.

[p. 17–20] §3.3. Sums over Dedekind zeta zeros.

**Lemma 9.** Assume GRH. Then

(21) sum_(|γ|<=2π)1/|ρ|+sum_(|γ|>2π)|1/2+2πi|/|ρ|^2<=1.348 log Δ_L-1.557 n_L+7.786-0.406r_1-e_(n_L),

sums over nontrivial zeros ρ=1/2+iγ of ζ_L. e_(n_L)>0, e_1>=5.529, e_2>=0.751, e_3>=0.313.

Proof.
- [7, Lemma 3.1] method: g(γ)=2/sqrt(1+4γ^2) for |γ|<=2π, 2|1+4πi|/(1+4γ^2) otherwise. Continuous; LHS (21)=sum_γ g(γ).
- f(s,γ)=4(2s-1)/((2s-1)^2+4γ^2); f_L(s)=sum_γ f(s,γ).
(22) g(γ)<=F(γ)=sum_j a_j f(s_j,γ) for all γ∈R.
(23) LHS (21)<=sum_j a_j f_L(s_j) <= (22).
[p. 18]
(24) f_L(s)=2Re(ζ'_L/ζ_L)(s)+log(Δ_L/π^n_L)+Re(2/s+2/(s-1))+(r_1+r_2)Re(Γ'/Γ)(s/2)+r_2 Re(Γ'/Γ)((s+1)/2).
- s_j=1+j/2, j=1,...,23 as printed [note: 49 coefficients below; the subsequent expression for S(n) uses j=1,...,49].
- Υ={0.62,1,1.6,2.1,2.8,3.8,4.6,5.8,7.5,9.3,12.9,14,16,17,18,19,20,30,40,50,10^2,10^3,10^4}; impose F=g on Υ∪{0,2π}, F'=g' on Υ, lim_(γ->inf)γ^2 F=lim γ^2g=|1/2+2πi|. 49 linear equations for 49 coefficients; round solutions upward to multiples of 10^(-7), Table 1. Sturm's algorithm verifies (22).
(25) sum_(j=1..49)a_j=1.3479..., sum a_j(2/s_j+2/(s_j-1))<=7.786, sum a_j(Γ'/Γ)(s_j/2)<=-0.421, sum a_j(Γ'/Γ)((s_j+1)/2)<=0.392.
- a_1,a_2>0; signs alternate for j>=2. sum a_j (ζ'_L/ζ_L)(s_j)=-sum_n Λ̃_L(n)S(n), S(n)=sum_(j=1..49)a_j/n^s_j.
- Group first three terms a_1/n^(3/2)+a_2/n^2+a_3/n^(5/2), then pairs a_4/n^3+a_5/n^(7/2), ..., a_48/n^25+a_49/n^(51/2). Each group decreasing for n>=85597; direct checks S(n+1)<S(n) for n<=85597. S eventually positive since a_1>0, hence positive always.
[p. 19] - Set -e_(n_L)=2sum a_j (ζ'_L/ζ_L)(s_j)=-2sum_n Λ̃_L(n)S(n)<=0; (23)–(25) give generic bound.
- Lemma 8 with monotonic S: sum a_j ζ'_L/ζ_L(s_j)=-sum_p sum_(m>=1)Λ̃_L(p^m)S(p^m)=-sum_p sum_(ℓ>=0)sum_(r=1..n_L)Λ̃_L(p^(ℓ n_L+r))S(p^(ℓ n_L+r))<=-sum_p sum_(ℓ>=0)sum_(r=1..n_L)Λ̃_L(p^(ℓ n_L+r))S(p^((ℓ+1)n_L))<=-n_L sum_p sum_(ℓ>=1)(log p)S(p^(ℓ n_L))=n_L sum a_j(ζ'/ζ)(s_j n_L).
[note: Lemma 8 states ℓ>=1, here used also for ℓ=0.]
[p. 20] - Hence -e_(n_L)<=2n_L sum a_j(ζ'/ζ)(s_j n_L); numerical values lower than -5.529,-0.751,-0.313 for n_L=1,2,3; gains -0.149 at 4 and -0.074 at 5.

[p. 19] Table 1 (j in order 1–49; each integer is a_j*10^7):
1 67441107
2 129064216397
3 -33671827706277
4 4159437592468632
5 -315432926321374242
6 16370077474919646336
7 -620228745134606597597
8 17934517713943067903261
9 -408973952667945326004549
10 7542955862267902755091933
11 -114797714164799489558618807
12 1465278757842284478556905563
13 -15896327170655789866055422304
14 148210358380111290581087608810
15 -1198675077750183343628567667972
16 8475563352018452380288345356252
17 -52742543205461653283881602845090
18 290485125582627204720553754700530
19 -1422762853575378758435389963062636
20 6222222002869884071289885659404750
21 -24380706266315957556815280817594915
22 85837343646704274150965262557412097
23 -272183051338763525712916125735803989
24 778809192744980652056346184699871878
25 -2013896299428527154913597515037117583
26 4711532246020032770961059850536842961
27 -9979971210677326363399566081587309621
28 19147233119732562826091118305794764779
29 -33274047709559371113992775342599269485
30 52358220195286687433763798635287630555
31 -74548381119823637972378393085833994786
32 95937426238030011573589993986867291432
33 -111421834266414109909340554112526772452
34 116550516507798376160362309501875288819
35 -109525478172827789046963052436691334874
36 92171825266689255311105390157515626975
37 -69194087310394938615774929447065136471
38 46115594804031958286535245249055216023
39 -27125577798003271571724298417346235682
40 13979915122173412958783020578998059040
41 -6255803435136676900876694551147848415
42 2402825607446165955037188420531530836
43 -780487429206171024872362699598861667
44 210196127819906522271561747433766713
45 -45668115875651680795706979313599659
46 7690167072902618888205802917980935
47 -941636162712117945732981144066824
48 74577580991057238830195411510057
49 -2867250294949111291564065810976

[p. 20] **Lemma 10.** Assume GRH. Then sum_ρ 1/|ρ(ρ+1)|<=0.5375 log Δ_L-1.0355n_L+5.3879-0.2635r_1 (nontrivial zeros of ζ_L).
Proof.
- Repeat [6, Lemma 4.1], retaining r_1 term: sum a_j=0.53747..., sum a_j(2/s_j+2/(s_j-1))<=5.3879, sum a_j(Γ'/Γ)(s_j/2)<=-0.6838, sum a_j(Γ'/Γ)((s_j+1)/2)<=-0.1567.

[p. 20] Specialization of Theorem 3:
(26) |N_L(T)-(T/π)log[(T/(2πe))^n_L Δ_L]-2+r_1/4|<=c_1 W_L(T)+c_2 n_L+c_3, T>=T_0>=1, c_1=D_1,c_2=D'_2+D_1 log(2π),c_3=D'_3.
- For T_0=2π, last row Table 2 gives c_1=0.460,c_2=2.491,c_3=0.593. [note: (26) contains -2+r_1/4 on the left as printed, whereas (27) uses +2.593-r_1/4 on the right, and the Lemma 12 proof mentions -1+r_1/4.]

**Lemma 11.** For all T>=2π,

(27) sum_(|γ|<=T)1=N_L(T)<=T(1/π+0.460/T)W_L(T)-T(1/π-2.491/T)n_L+2.593-r_1/4.

Proof: (26) with the selected constants.

[p. 21] **Lemma 12.** For all T>=2π,

(28) sum_(|γ|>=T)1/|ρ|^2<=(1/π+0.920/T)W_L(T)/T+(1/π+5.220/T)n_L/T+1.186/T^2.

Proof.
- Partial summation as in [7, Second sum]; term -1+r_1/4 disappears. Upper bound (1/π+2c_1/T)W_L(T)/T+(1/π+log(2π)/(12T^2))n_L/T+(2c_2+c_1/2)n_L/T^2+2c_3/T^2.
- Substitute constants (26); improves [7].

[p. 21–22] **Lemma 13.** For all T>=2π,

(29) sum_(|γ|<=T)1/|ρ|+sum_(|γ|>T)|1+2πi|/|ρ|^2<=(log(T/(2π))/π+1.067+2/T)log Δ_L+[log^2(T/(2π))/(2π)+(2/T)log(eT/(2π))-1.633-0.460/T+1.446/T^2]n_L+7.834-0.406r_1-e_(n_L).

Proof.
- Write (26) as |N_L(T)-A(T)|<=R(T) with A main term, R error bound; ℓ=|1/2+2πi|. [note: (29) has |1+2πi|, proof uses ℓ.]
- Sum_(|γ|<=T)1/|ρ|+sum_(|γ|>T)ℓ/|ρ|^2 = LHS (21)+sum_(2π<|γ|<=T)(1/|ρ|-ℓ/|ρ|^2)<= LHS (21)+sum_(2π<|γ|<=T)(1/|γ|-2π/γ^2) <= elementary pointwise inequality.
- Partial summation, since 1/γ-2π/γ^2 has maximum at 4π, bounds last sum by int_(2π)^T (1/γ-2π/γ^2)dA(γ)+R(4π)/(4π)-int_(2π)^(4π)(1/γ-2π/γ^2)R'(γ)dγ+int_(4π)^T(1/γ-2π/γ^2)R'(γ)dγ.
- R'(γ)=c_1 n_L/γ => bound int_(2π)^T(1/γ-2π/γ^2)dA(γ)+R(4π)/(4π)+c_1(1/(8π)-1/T+π/T^2)n_L.
- Integral equals [log(T/(2π))/π-1/π+2/T]log Δ_L+[log^2(T/(2π))/(2π)+(2/T)log(eT/(2π))-1/π]n_L. Combine (21),(26).

[p. 22–23] §4. Theorem 2. Proof of the parametric bounds (30),(31) (definitions of L_a,F,G,H,D in Results).
- For χ of Gal(L/E), I_χ(x)=-(1/(2πi))int_(2-i inf)^(2+i inf)(L'/L)(s,χ)x^(s+1)/(s(s+1))ds.
- Shift contour left as [12, §6] (absolute convergence on vertical lines). Residues at 1, nontrivial zeros, 0,-1 and negative integers give, for x>1, I_χ(x)=δ_χ x^2/2-sum_(ρ∈Z_χ)x^(ρ+1)/(ρ(ρ+1))-xr_χ+r'_χ+R_χ(x), with (15) and Lemma 5.
(32) (|G|/|C|)ψ^(1)(C;x)=M_C I_χ(x)=x^2/2-sum_(ρ∈Z)ε(ρ)x^(ρ+1)/(ρ(ρ+1))-x M_C r_χ+M_C r'_χ+R_C(x) <= (9), Lemma 2.
- Finite difference of (32), divided by h!=0: x+h/2-sum_(ρ∈Z)ε(ρ)[(x+h)^(ρ+1)-x^(ρ+1)]/(hρ(ρ+1))-M_C r_χ+R'_C(η), η between x,x+h, by mean value theorem.
(33) (|G|/|C|)ψ(C;x)-x <= h/2+sum_(ρ∈Z)|[(x+h)^(ρ+1)-x^(ρ+1)]/(hρ(ρ+1))|-M_C r_χ+R'_C(η) for h>0 <= (6), |ε|=1.
(34) -[(|G|/|C|)ψ(C;x)-x] <= -h/2+sum_(ρ∈Z)|[(x+h)^(ρ+1)-x^(ρ+1)]/(hρ(ρ+1))|+M_C r_χ-R'_C(η) for h<0 (with x+h>1 for explicit formula).
[p. 24] - Split zero sum at height T and isolate main derivative x^ρ/ρ below T.
(35) sum_(ρ∈Z)|[(x+h)^(ρ+1)-x^(ρ+1)]/(hρ(ρ+1))| <= sum_(|γ|<=T)sqrt(x)/|ρ|+(|h|/sqrt(x))sum_(|γ|<=T)|w_ρ|+(x^(3/2)/|h|)[(1+h/x)^(3/2)+1]sum_(|γ|>T)1/|ρ|^2,
where w_ρ=[(1+h/x)^(ρ+1)-1-(ρ+1)h/x]/[ρ(ρ+1)(h/x)^2] <= Taylor decomposition and GRH.

Upper side (30):
- h>0: |w_ρ|<=1/2 [7, Lemma 2.1], so (35) <=sqrt(x)sum_(|γ|<=T)1/|ρ|+(h/(2sqrt(x)))N_L(T)+(x^(3/2)/h)[(1+h/x)^(3/2)+1]sum_(|γ|>T)1/|ρ|^2.
- (27),(28),(29) give orders T W_L(T), W_L(T)/T, (log T)W_L(T) respectively. Balance low-zero derivative remainder and tail by h=2x/T.
- (1+2/T)^(3/2)+1<=2+3/T+3/(2T^2). Divide preceding bound by sqrt(x): <=sum_(|γ|<=T)1/|ρ|+sum_(|γ|>T)2π/|ρ|^2+N_L(T)/T+(1+3/(2T)+3/(4T^2)-2π/T)sum_(|γ|>T)T/|ρ|^2.
[p. 25]
(36) (1/sqrt(x))sum_(ρ∈Z)|[(x+h)^(ρ+1)-x^(ρ+1)]/(hρ(ρ+1))| <= [log(T/(2π))/π+1.704+1.858/T]log Δ_L+[log^2(T/(2π))/(2π)+(2/π+1.858/T)log(T/(2π))-1.633+7.729/T]n_L+7.834+3.779/T-(0.406+1/(4T))r_1-e_(n_L) <= (27)–(29).
- x>=4: R'_C(η)<=log η-S log(η+1)+0.256n_Lδ_C <= Lemma 5.
(37) -M_C r_χ+R'_C(η)<=sum_(ρ∈Z)2/|ρ(2-ρ)|-(ζ'/ζ)(2)n_L-n_Lδ_C+S-5/2+(1-S)log x+0.256n_Lδ_C+2/T <= Lemma 3 and preceding bound.
(38) (|G|/|C|)ψ(C;x)-x <= x/T+sqrt(x){[log(T/(2π))/π+1.704+1.858/T]log Δ_L+[log^2(T/(2π))/(2π)+(2/π+1.858/T)log(T/(2π))-1.633+7.729/T]n_L+7.834+3.779/T-(0.406+1/(4T))r_1-e_(n_L)}+sum_(ρ∈Z)2/|ρ(2-ρ)|-(ζ'/ζ)(2)n_L-n_Lδ_C+S-5/2+(1-S)log x+0.256n_Lδ_C+2/T <= (33),(36),(37).
- |2-ρ|=|ρ+1| under GRH; Lemma 10 => sum 2/|ρ(2-ρ)|<=1.075 log Δ_L-2.071n_L+10.776-0.527r_1.
[p. 26] - In (38) substitute this and -(ζ'/ζ)(2)<=0.570; collect terms to obtain L_a(x,T,n_L,log Δ_L), i.e. (30) with Δ_L as in proof.

Lower side (31):
- h<0: |w_ρ|<=1/2+|h|/(6x) [7, Lemma 2.1]; (35) <=sqrt(x)sum_(|γ|<=T)1/|ρ|+(|h|/sqrt(x))(1/2+|h|/(6x))N_L(T)+(x^(3/2)/|h|)[(1+h/x)^(3/2)+1]sum_(|γ|>T)1/|ρ|^2.
- h=-2x/T; (1-2/T)^(3/2)+1<=2-3/T+20/T^2, T>=2. Divide preceding bound by sqrt(x): <=sum_(|γ|<=T)1/|ρ|+sum_(|γ|>T)2π/|ρ|^2+(1+2/(3T))N_L(T)/T+(1-3/(2T)+10/T^2-2π/T)sum_(|γ|>T)T/|ρ|^2.
- (27),(28),(29), since 1-3/(2T)+10/T^2-2π/T>0 for T>=2π.
(39) (1/sqrt(x))sum_(ρ∈Z)|[(x+h)^(ρ+1)-x^(ρ+1)]/(hρ(ρ+1))| <= [log(T/(2π))/π+1.704+1.115/T]log Δ_L+[log^2(T/(2π))/(2π)+(2/π-1.115/T+2.206/T^2)log(T/(2π))-1.633+6.562/T]n_L+7.834+3.779/T-5.614/T^2-(0.406+1/(4T))r_1-e_(n_L).
- Lemma 5 => -R'_C(η)<=-log η+S log(η+1).
(40) M_C r_χ-R'_C(η)<=sum_(ρ∈Z)2/|ρ(2-ρ)|+n_Lδ_C-S+5/2+S log(x+1)-log(x-2x/T) <= Lemma 3.
[p. 27] - (34),(39),(40) yield -[(|G|/|C|)ψ(C;x)-x]<=x/T+sqrt(x){[log(T/(2π))/π+1.704+1.115/T]log Δ_L+[log^2(T/(2π))/(2π)+(2/π+1.115/T)log(T/(2π))-1.633+6.562/T]n_L+7.834+3.779/T-5.614/T^2-(0.406+1/(4T))r_1-e_(n_L)}+sum_(ρ∈Z)2/|ρ(2-ρ)|+n_Lδ_C-S+5/2+(S-1)log x+S/x-log(1-2/T). [note: coefficient of log(T/(2π)) changes from (39); this line prints +1.115/T.]
(41) -[(|G|/|C|)ψ(C;x)-x]<=L_a(x,T,n_L,log Δ_K)+A,
where A=2(S-1)log x+S/x-2S+1.744n_Lδ_C+5-0.570n_L-log(1-2/T)-2/T-(sqrt(x)/T)[0.743W_L(T)+1.167n_L+5.614/T].
- T>=2π gives -log(1-2/T)-2/T<=2.561/T^2<=5.614sqrt(x)/T^2. x>=4 and Lemma 1 give S/x<=0.256n_Lδ_C+0.125n_L.
(42) A<=2(S-1)(log x-1)-0.445n_L+3+2n_Lδ_C-(sqrt(x)/T)(0.743W_L(T)+1.167n_L)=D(x,T,n_L,log Δ_L).
- (2),(41),(42) give (31) (proof with Δ_L).

[p. 27–34] §5. Theorem 1.
- L=Q: (5) weaker than Schoenfeld [22] for x>=59; direct computation [1,59]. Henceforth n_L>=2.
- By (2), suffice the following two bounds for all x>=1:
(43) (|G|/|C|)ψ(C;x)-x<=sqrt(x)[(log x/(2π)+2)log Δ_L+(log^2 x/(8π)+2)n_L].
(44) -[(|G|/|C|)ψ_C(x)-x]<=sqrt(x)[(log x/(2π)+2)log Δ_L+(log^2 x/(8π)+2)n_L].
[p. 28] - Define B_a(x,T,n,ℒ)=L_a(x,T,n,ℒ)/(n sqrt(x))-(log x/(2π)+2)ℒ/n-(log^2 x/(8π)+2).
- B_b(x,T,n,ℒ,g)=B_a(x,T,n,ℒ)+D(x,T,n,ℒ)/(n sqrt(x))+g N(ℒ)log x/(p n sqrt(x)), g integer, p least prime divisor; N(log Δ_L)>=𝔫. By (30),(31), Lemma 6, suffice trivial (43),(44) up to suitable x̄_+,x̄_->=4, and B_a<=0, B_b<=0 thereafter for some T>=2π.
- Fix T=T(x)=c sqrt(x)/log x, c=5.2; T>=2π for x>1.

§5.1. Upper bound (43).
- Step 1: ψ(C;x)<=ψ_K(x)<=n_K ψ_Q(x), n_L=|G|n_K. Trivial bound suffices:
(43.a) sqrt(x)[(log x/(2π)+2)log Δ_L/n_L+log^2 x/(8π)+2]>=ψ_Q(x)-x/n_L.
- ψ_Q constant on intervals [p^m,q^n) of consecutive prime powers; check left endpoint. [17],[14, Table 3] give lower discriminant bounds: for n_L=4 check x<61, for other 2<=n_L<=13 check x<71. For n_L>=14, [14, Table 3, b=2.1] gives log Δ_L/n_L>=2.12; stronger inequality omitting -x/n_L verified for x<71. Thus (43.a) handles n_L=4,x<61 or n_L!=4,x<71.
- Step 2: write B_a(x,T(x),n_L,ℒ) as
[log((c/(2π))/log x)/π-0.296+1.858/T+1.075/sqrt(x)]ℒ/n_L+log^2(T/(2π))/(2π)-log^2 x/(8π)+(2/π+1.858/T)log(T/(2π))-3.633+7.729/T-1.501/sqrt(x)+[(x+2)/T+(1-S)log x+S+8.276-0.744n_Lδ_C-0.527r_1]/(n_L sqrt(x))+[7.834+3.779/T-(0.406+1/(4T))r_1-e_(n_L)]/n_L.
[p. 29] - T increasing for x>=e^2, so ∂B_a/∂ℒ decreasing with x; at x=61 <=0, hence for x>=61.
- Step 3: using ℒ/n_L>=log 3/2, δ_C<=1,S<=n_L,r_1<=n_L and dropping decreasing terms gives
dB_a/dx<=-(log 3/2)[1/(π x log x)+1.858T'/T^2+1.075/(2x sqrt(x))]-log x/(4πx)+(T'/T)(1/π-1.858/T)log(T/(2π))+2T'/(πT)-5.621T'/T^2+(log x+0.772)/(2x sqrt(x))+1/(c n_L x)-4.138/(n_L x^(3/2)).
- Last two terms <=max(0,1/(cx)-4.138x^(-3/2))/2. Resulting function negative for x>=61 (one-variable test).
- Step 4, n_L>=4: log Δ_L>=n_L (all fields except Q and four quadratic fields Δ_L<=7), so B_a(x,T,n_L,log Δ_L)<=B_a(x,T,n_L,n_L). Use δ_C,r_1,S,e_(n_L)>=0 and x>=61:
B_a(x,T,n_L,n_L)<=log((c/(2π))/log x)/π-0.296+1.858/T+1.075/sqrt(x)+log^2(T/(2π))/(2π)-log^2 x/(8π)+(2/π+1.858/T)log(T/(2π))-3.633+7.729/T-1.501/sqrt(x)+[(x+2)/T+log x+8.276]/(n_L sqrt(x))+(7.834+3.779/T)/n_L.
- This upper bound decreases in n_L, positive numerator over n_L. Check B_a(61,T(61),4,4)<0 at worst parameters; monotonicity and Step 1 complete n_L>=4.
- Step 5, n_L=3,r_1=3: Δ_L>=49; B_a(71,T(71),3,log 49)<0 using δ_C,S>=0. Step 1 handles lower x.
[p. 30] - Step 6, n_L=3,r_1=1: Δ_L>=23; L=K so δ_C=1,S=2; B_a(71,T(71),3,log 23)<0.
- Step 7, n_L=2: if Δ_L>=300 trivial bound extends x<607; worst case δ_C=0,r_1=0,S=1; B_a(607,T(607),2,log 300)<0. Also B_a(10^5,T(10^5),2,log 3)<0. Covers Δ_L>=300 or x>=10^5.
- Step 8: remaining quadratics Δ_L<300 and x<10^5 handled in §5.2 Step 7.

§5.2. Lower bound (44).
- Lemma 7(iv) and [14, Table 3, b=4.1]:
loglog Δ_L-log n_K-1.1714>=log(n_L log 25.585-28.36)-log n_K-1.1714=log(|G|log 25.585-28.36/n_K)-1.1714>=log(|G|-8.79).
- Lemma 7(iii) gives 𝔫<=0.4+log Δ_L/log 22 for composite |G| (0.4 absorbs exceptions). Define
(44.a) N(ℒ)=0 if |G|=1; ℒ/log(|G|-8.79) if |G|>=32; ℒ/log 4 if |G| prime<=31, !=3; ℒ/log 49 if |G|=3; 0.4+ℒ/log 22 otherwise.
- 𝔫<=N(log Δ_L) by Lemma 7 as claimed in paper; when K=L, N=0, so bounds for K!=L with fixed r_1,S imply bounds for K=L. [note: Lemma 7(i) has quadratic exceptions, and (ii) assumes n_L=3, not just |G|=3 as in (44.a); the printed claim is preserved.]

[p. 31] - Step 1: (44) follows from ψ_C>=0 when (log x/(2π)+2)log Δ_L+(log^2 x/(8π)+2)n_L>=sqrt(x). Holds for x<=16n_L^2 using log Δ_L>=n_L for n_L>=3; direct check n_L=2. Henceforth x>=16n_L^2>=16|G|^2, x>=64.
- Step 2: expanded B_b(x,T(x),n_L,ℒ,|G|) =
[log((c/(2π))/log x)/π-0.296+1.115/T+1.075/sqrt(x)]ℒ/n_L+|G|N(ℒ)log x/(p n_L sqrt(x))+log^2(T/(2π))/(2π)-log^2 x/(8π)+(2/π+1.115/T)log(T/(2π))-3.633+6.562/T-1.946/sqrt(x)+[7.834-(0.406+1/(4T))r_1-e_(n_L)+3.779/T]/n_L+[(x+2)/T+(S-1)log x-S+13.276+1.256n_Lδ_C-0.527r_1]/(n_L sqrt(x)).
- N' depends only on |G|; ∂[|G|N(ℒ)log x/(p sqrt(x))]/∂ℒ=|G|N'log x/(p sqrt(x))<=N'log(4|G|)/(2p).
- Check 2<=|G|<=32: 1.075/sqrt(x)+N'log(4|G|)/(2p)<=0.51. For |G|>32 use N'log(4|G|)/(2p)<=log(4|G|)/(4log(|G|-8.79)) decreasing in |G|.
- n_L ∂B_b/∂ℒ<=log((c/(2π))/log x)/π-0.296+1.115/T+0.51<0 since x>=64,T>=10.
[p. 32] - Step 3: derivative upper bound
dB_b/dx<=-(log 3/2)[1/(πx log x)+1.115T'/T+1.075/(2x sqrt(x))]+(T'/T)(1/π-1.115/T)log(T/(2π))-log x/(4πx)+2T'/(πT)-5.197T'/T^2+2.473/(2x sqrt(x))+1/(c n_L x)+(log x-2)/(2n_L x sqrt(x)).
[note: printed derivative has 1.115T'/T, not 1.115T'/T^2.]
- Negative for x>=64.
- Step 4, n_L>=4: log Δ_L>=n_L => B_b(x,T,n_L,log Δ_L,|G|)<=B_b(x,T,n_L,n_L,|G|). S<=(n_L+r_1)/2; r_1 coefficient after substitution is r_1/(n_L sqrt(x))[(log x-1)/2-0.527-(0.406+1/(4T))sqrt(x)]<=0 for every x, max at r_1=0; δ_C<=1.
- Result:
(44.b) B_b(x,T,n_L,n_L,|G|)<=log((c/(2π))/log x)/π-0.296+1.115/T+1.075/sqrt(x)+|G|N(n_L)log x/(p n_L sqrt(x))+log^2(T/(2π))/(2π)-log^2 x/(8π)+(2/π+1.115/T)log(T/(2π))-3.633+6.562/T+(log x-2.380)/(2sqrt(x))+[(x+2)/T-log x+13.276]/(n_L sqrt(x))+(7.834+3.779/T)/n_L.
- Decreasing in n_L for fixed |G|/p and form of N since 7.834sqrt(x)-log x>0. Restrict |G|>=2 (ramification term zero otherwise). For fixed |G| test x=16n_L^2 with T=T(x), n_L=|G| if |G|>=4, n_L=2|G| if |G|=2,3.
- |G|>=32: ramification term at n_L=|G| equals log(4|G|)/(2p log(|G|-8.79))<=log(4|G|)/(4log(|G|-8.79)), decreasing; only n_L=|G|=32 needed.
[p. 33] - Composite |G|<=31: |G|/p∈{2,...,15}, decreasing in p for fixed ratio => p=2, |G| even 4..30.
- Prime |G|<=31, !=3: ramification term at x=16n_L^2 equals log(4n_L)/(2n_L log 4), decreasing; test n_L=4,|G|=2.
- |G|=3,n_L=6: term log(4n_L)/(2n_L log 49), smaller than previous |G|=6 case.
- Total 16 tests: 32, even 4..30, and n_L=4,|G|=2; all negative. Thus (44) for n_L>=4 with Step 1.
- Step 5, n_L=3: Δ_L>=23,δ_C<=1,S<=(n_L+r_1)/2, maximum admissible contribution of r_1 at r_1=1 (r_1∈{1,3}); get
B_b(x,T,3,log 23,|G|)<=[log((c/(2π))/log x)/π-0.296+1.115/T+1.075/sqrt(x)]log 23/3+log 23 log x/(3 log 49 sqrt(x))+log^2(T/(2π))/(2π)-log^2 x/(8π)+(2/π+1.115/T)log(T/(2π))-3.633+6.562/T-1.946/sqrt(x)+[(x+2)/T+log x+14.517]/(3sqrt(x))+(7.115+3.529/T)/3.
- Negative for x=16*9=144,T=T(144).
- Step 6, n_L=2: worst δ_C=1,|G|=2,S=1+r_1/2,r_1=0. Δ_L>=300: trivial bound through x<=598 and B_b(598,T(598),2,log 300,2)<0. Also B_b(10^5,T(10^5),2,log 3,2)<0; covers x>=10^5.
- Step 7, quadratic Δ_L<300: choose x_1(L)>=61 with B_a(x_1,T(x_1),2,log Δ_L)<0 (δ_C=0) and B_b(x_1,T(x_1),2,log Δ_L,2)<0 (δ_C=1), using actual 𝔫; x_1(L)<=10^5.
[p. 34] - Program checks every integer x∈[1,x_1(L)]:
-B+1<=ψ_L(x)-x<=B,
-B+1<=2ψ_C(x)-x<=2ψ(C;x)-x<=B,
where B=sqrt(x)[(log x/(2π)+2)log Δ_L+2(log^2 x/(8π)+2)].
- Together with monotonic estimates and trivial bounds, completes Theorem 1. [note: field-by-field x_1 and code listing are not printed; p. 34.]

[p. 34–35] §6. Corollary 1.
- 0<=π_C(x)<=π(C;x)<=n_K π(x) suffices when
(44.c) sqrt(x)[(1/(2π)+3/log x)log Δ_L/n_L+log x/(8π)+1/(4π)+6/log x]>=max(int_2^x du/log u, π(x)-(1/n_L)int_2^x du/log u).
- First inequality for 2<=x<193: log Δ_L/n_L>=log 3/2 and direct bound sqrt(x)[(1/(2π)+3/log x)(log 3/2)+log x/(8π)+1/(4π)+6/log x]>=int_2^x du/log u. [note: the lower discriminant bound presumes L!=Q.]
- Second inequality for 2<=x<193: test each n_L<=20 with Odlyzko lower discriminant bounds; for n_L=20 omit -(1/n_L)int_2^x du/log u, giving all n_L>=20.
- ϑ(C;x)=sum_(Np<=x)θ(C;p)log Np.
[p. 35] - For x>=193, partial summation:
(44.d) (|G|/|C|)π(C;x)-int_2^x du/log u=(|G|/|C|)[π(C;73)-ϑ(C;73)/log 73]+73/log 73-int_2^73 du/log u+[(|G|/|C|)ϑ(C;x)-x]/log x+int_73^x [(|G|/|C|)ϑ(C;u)-u]/(u log^2 u)du.
- 0<=π(C;73)-ϑ(C;73)/log 73<=sum_(Np<=73)(1-log Np/log 73)<=n_K sum_(p<=73 rational prime)(1-log p/log 73)<=5.65n_K<=2.15sqrt(x)n_K/log x.
- 0<=int_2^73 du/log u-73/log 73<=6.1<=1.16sqrt(x)n_L/log x.
- For every x>=1, 0<=ψ(C;x)-ϑ(C;x)<=ψ_K(x)-ϑ_K(x)<=1.43sqrt(x)n_K [20, Th. 13].
- Thus by triangle bounds in (44.d), with upper initial term 2.15sqrt(x)n_L/log x and lower term (1.16+1.43)sqrt(x)n_L/log x:
|(|G|/|C|)π(C;x)-int_2^x du/log u|<= [|(|G|/|C|)ψ(C;x)-x|+2.59sqrt(x)n_L]/log x+int_73^x [|(|G|/|C|)ψ(C;u)-u|+1.43sqrt(u)n_L]/(u log^2 u)du.
- By Theorem 1 <=sqrt(x)[(1/(2π)+2/log x)log Δ_L+(log x/(8π)+4.59/log x)n_L]+int_73^x [(log u/(2π)+2)log Δ_L+(log^2 u/(8π)+3.43)n_L]/(sqrt(u)log^2 u)du.
- int_73^x (log u/(2π)+2)/(sqrt(u)log^2 u)du<=sqrt(x)/log x, and int_73^x du/(sqrt(u)log^2 u)<=0.33sqrt(x)/log x for x>=193; also int_73^x du/sqrt(u)<=2sqrt(x). Collect to get <=sqrt(x)[(1/(2π)+3/log x)log Δ_L+(log x/(8π)+1/(4π)+6/log x)n_L].
- Same argument for π_C(x) using unramified sums. This completes Corollary 1.

[p. 36–44] Appendix A. Theorem 3 (unconditional).
- Goal: sharpen [23] for primitive finite-order Hecke characters, isolating the constant term so it disappears in partial summation; no RH assumed.
- Nontrivial χ: σ_1∈(1,2), rectangle ℛ with vertices σ_1±iT,1-σ_1±iT, positively oriented; T not ordinate of a zero (other T by right-continuity). Argument principle gives 2πN(T,χ)=Δ_ℛ arg ξ(s,χ); functional equation makes changes on left and right equal. Thus πN(T,χ)=Δ_𝒞 arg ξ(s,χ), where 𝒞 is path 1/2-iT -> σ_1-iT -> σ_1+iT -> 1/2+iT.
[p. 37] - q(χ)=Q(χ)^(1/n_E). By (10)–(12), πN(T,χ)=n_E T log(q(χ)/π)+2a_χ Im log Γ(1/4+iT/2)+2b_χ Im log Γ(3/4+iT/2)+Δ_𝒞 arg L(s,χ).
[p. 38]
(45) Im log Γ((1+2α)/4+iT/2)=(T/2)log(T/(2e))+(2α-1)π/8+g(α,T), T>0, g(α,T)=O(1/T) by Stirling.
- Hence πN(T,χ)=n_E T log(q(χ)T/(2πe))+(π/4)(b_χ-a_χ)+2a_χ g(0,T)+2b_χ g(1,T)+Δ_𝒞 arg L(s,χ).
- With z=1/4+iT/2, reflection Γ(z)/Γ(1-z̄)=|Γ(z)|^2[cosh(πT/2)-i sinh(πT/2)]/(π sqrt(2)); hence g(0,T)-g(1,T)=π/4+arg(Γ(1/4+iT/2)/Γ(3/4+iT/2))=π/4-atan(tanh(πT/2))>0.
(46) g(α,T)=-(2α-1)/4 atan((2α+1)/(2T))+(T/4)log(1+(2α+1)^2/(4T^2))-T/(6|1/2+α+iT|^2)+3θ/(40|1/2+α+iT|^3), θ∈[-1,1], by [1, Th. 1.4.2] m=2.
- Also g(α,T)=-(2α-1)/4 atan((2α+1)/(2T))+(T/4)log(1+(2α+1)^2/(4T^2))+int_0^inf (1/2-1/t+1/(e^t-1))e^(-(2α+1)t/4)/t sin(tT/2)dt, for 2α+1>0, by [1, Th. 1.6.3(i)].
- (46) gives g(1,T)>0 for T>=1.5, direct check [1,1.5]. Integral formula gives g(0,T) decreasing for T>=1.
(47) |N(T,χ)-(n_E T/π)log(q(χ)T/(2πe))+(a_χ-b_χ)/4| <= (2n_E/π)g(0,T_0)+(1/π)|Δ_𝒞 arg L(s,χ)|, T>=T_0>=1.
[p. 39] - Split 𝒞 into horizontal 𝒞_1, vertical 𝒞_2, horizontal 𝒞_3.
(48) |Δ_𝒞_2 arg L(s,χ)|<=2|log ζ_E(σ_1)|<=2n_E log ζ(σ_1) <= Dirichlet series/Euler product.
- Backlund [2], Trudgian [23]: choose integer N>0 and
(49) f(s)=(1/2)[L(s+iT,χ)^N+L(s-iT,χ̄)^N].
- n distinct zeros of f(σ)=Re(L(σ+iT,χ)^N) for σ∈[1/2,σ_1] partition path into n+1 pieces, each arg variation at most π. Thus |Δ_𝒞_3 arg L|=(1/N)|Δ_𝒞_3 arg L^N|<=(n+1)π/N, same bound on 𝒞_1 by symmetry.
(50) |N(T,χ)-(n_E T/π)log(q(χ)T/(2πe))+(a_χ-b_χ)/4| <= (2n_E/π)(g(0,T)+log ζ(σ_1))+2(n+1)/N.
- Jensen [11,(8)],[21, Th. 15.18 p.307]: log(R^m/|a_1...a_m|)=(1/(2π))int_0^(2π)log|f(a+Re^(iφ))|dφ-log|f(a)| for holomorphic f on disk center a radius R, f(a)!=0 and no boundary zeros, a_j list of zeros (displacements from a).
- Set a=1+η, η∈(0,1], R=r(1/2+η), r>0, apply to (49). With f(1+η)!=0, σ_1=1/2+sqrt(2)(1/2+η), 1-σ_1>a-R (r>1+sqrt(2)), Backlund [23, Lemma 2] produces n'>=n-2-NE/π real zeros left of 1/2 in disk. Pair them with n zeros on right:
log(R^m/|a_1...a_m|)>=log(R^(n+n')/|a_1...a_(n+n')|)>=(n+n')log r>=2(n-1-NE/(2π))log r.
(51) E bounds |Δ_+ arg L(s,χ)+Δ_- arg L(s,χ)|, Δ_± variation from 1/2±δ+iT to 1/2+iT, δ=σ_1-1/2.
[p. 40]
(52) Provided |Δ_𝒞_3 arg L(s,χ)^N|>=3π+NE.
- Heath-Brown's argument [23, §3.1] gives same conclusion for σ_1<a+R without 1-σ_1>a-R.
(53) n<=1+NE/(2π)+(1/(4π log r))int_0^(2π)log|f(a+Re^(iφ))|dφ-(1/(2log r))log|f(a)|, if (52).
- On right semicircle, by Dirichlet series:
(54) (1/N)int_(-π/2)^(π/2)log|f(a+Re^(iφ))|dφ <= (1/N)int_(-π/2)^(π/2)log|L(a+iT+Re^(iφ),χ)^N|dφ <= int_(-π/2)^(π/2)log ζ_E(a+R cos φ)dφ <= n_E int_(-π/2)^(π/2)log ζ(a+R cos φ)dφ.
[note: the proof writes |f(s)|<=|L(s,χ)|^N, although (49) involves shifted L-functions.]
- On left semicircle use Lindelöf convexity [18] on strip p<=σ<=a, -1/2<=p<0, p<=a-R.
- Functional equation/gamma ratios [18, Lemmas 1,2], σ∈[-1/2,1/2]:
|L(s,χ)|=(Q(χ)/π^n_E)^(1/2-σ)|Γ((1-s)/2)/Γ(s/2)|^a_χ |Γ((2-s)/2)/Γ((1+s)/2)|^b_χ |L(1-s,χ)| <=(Q(χ)/(2π)^n_E)^(1/2-σ)|1+s|^((1/2-σ)n_E)|L(1-s,χ)|.
- In particular |L(p+it,χ)|<=(q(χ)|1+p+it|/(2π))^((1/2-p)n_E)ζ(1-p)^n_E. [18, Th. 2] yields for p<=σ<=1+η, -1/2<=p<0<η<=1/2,
|L(s,χ)|<=[(q(χ)|1+s|/(2π))^((1/2-p)(1+η-σ)) ζ(1-p)^(1+η-σ) ζ(1+η)^(σ-p)]^(n_E/(1+η-p)).
[p. 41] - Substituting s=a+iT+Re^(iφ) and integrating:
(55) (1/N)int_(π/2)^(3π/2)log|f(a+Re^(iφ))|dφ <= ((1-2p)/(1+η-p))Rn_E log(q(χ)T/(2π))+πn_E log ζ(1+η)+(2Rn_E/(1+η-p))log(ζ(1-p)/ζ(1+η))+((1/2-p)/(1+η-p))Rn_E int_(π/2)^(3π/2)(-cos φ)log w(T,φ,η,R)dφ,
where w^2=1+2R sin φ/T+[R^2+(2+η)^2+2R(2+η)cos φ]/T^2 [23,(4.8)].
- log x<=(x^2-1)/2; integrate the resulting elementary bound, decreasing in T, replace T by T_0.
(56) (1/N)int_(π/2)^(3π/2)log|f(a+Re^(iφ))|dφ <= ((1-2p)/(1+η-p))Rn_E log(q(χ)T/(2π))+πn_E log ζ(1+η)+(2Rn_E/(1+η-p))log(ζ(1-p)/ζ(1+η))+((1/2-p)/(1+η-p))Rn_E[2R^2+2(2+η)^2-πR(2+η)]/(2T_0^2).
- Valid T>=T_0>=1, -1/2<=p<0<η<=1/2, p<=a-R, σ_1<a+R.
- Let N->inf through sequence N arg L(a+iT,χ)->0 mod 2π, so (1/N)log|f(a)|->log|L(a+iT,χ)|.
(57) log|L(a+iT,χ)|=prod_𝔭|1-χ(𝔭)N𝔭^(-a-iT)|^(-1)>=prod_𝔭(1+N𝔭^(-a))^(-1)=prod_p prod_(j=1..g_p)(1+p^(-af_j))^(-1)>=prod_p(1+p^(-a))^(-n_E)=(ζ(2a)/ζ(a))^n_E.
[note: printed log on left of (57) differs from product on right.]
[p. 42] - Bound E in (51): functional equation gives Δ_- arg ξ(s,χ)=-Δ_+ arg ξ(s,χ), conductor factor has zero variation along horizontal lines; (51) reduces to |Δ_+ arg Γ_χ(s)+Δ_- arg Γ_χ(s)|<=a_χ G(0,δ,T)+b_χ G(1,δ,T)<=n_E G(0,δ,T), by (45),(46), with
G(α,δ,T)=(1/2)(α-1/2+δ)atan((α+1/2+δ)/T)+(1/2)(α-1/2-δ)atan((α+1/2-δ)/T)-(α-1/2)atan((α+1/2)/T)-(T/4)log(1+[2δ^2(T^2-(1/2+α)^2)+δ^4]/[T^2+(1/2+α)^2]^2)+(1/4)[1/|1/2+δ+α+iT|+1/|1/2-δ+α+iT|+2/|1/2+α+iT|].
- 0<G(1,δ,T)<=G(0,δ,T), G(0,δ,T) decreasing for T>=1.
(58) |Δ_+ arg L(s,χ)+Δ_- arg L(s,χ)|<=n_E G(0,δ,T_0), T>=T_0>=1; set E to RHS.
- Coefficient of log(q(χ)T) in final inequality is (1/2-p)R/[2π(1+η-p)log r] as printed. Minimal at r=(1+η-p)/(1/2+η); R=1+η-p, a-R=p and a+R=2+2η-p>σ_1=1/2+sqrt(2)(1/2+η).
(59) |N(T,χ)/n_E-(T/π)log(q(χ)T/(2πe))+(a_χ-b_χ)/(4n_E)|<=C_1 log(q(χ)T)+C'_2 <= (50),(53),(54),(56),(57),(58).
(60) C_1=(1/2-p)/(π log r).
[p. 42–43]
(61) C'_2=(2/π)[g(0,T_0)+log ζ(1/2+sqrt(2)(1/2+η))+(1/2)G(0,sqrt(2)(1/2+η),T_0)]+(1/(2π log r))int_(-π/2)^(π/2)log ζ(a+(1+η-p)cos φ)dφ
+[(1/2-p)/(4πT_0^2 log r)][2(1+η-p)^2+2(2+η)^2-π(1+η-p)(2+η)]
-[(1/2-p)/(π log r)]log(2π)+log ζ(1+η)/(2log r)+log(ζ(1-p)/ζ(1+η))/(π log r)+(1/log r)log(ζ(1+η)/ζ(2(1+η))).
- Valid -1/2<=p<0<η<=1/2,T>=T_0>=1, when (52) holds. Otherwise (47),(48), negation of (52) give (59) with
(62) C_1=0,
(63) C'_2=(2/π)[g(0,T_0)+log ζ(1/2+sqrt(2)(1/2+η))+G(0,sqrt(2)(1/2+η),T_0)].
- By (60) η=(1/2-p)/(exp((1/2-p)/(πC_1))-1)-1/2, for given C_1 and p∈[-1/2,0).
- Trivial χ: [23, Th. 2] modified similarly; variation of arg(s(s-1)) on 𝒞 is 2π, accounting for -2δ_χ in main term as stated in proof. g(T)=Im log Γ(1/2+iT)-T log(T/e) and g(0,T) both decrease to 0; g(T)<=g(0,T), so D_1=C_1,D'_2=C'_2.
- Using log x<=(x^2-1)/2 in [23,(5.12)]:
D'_3=log((1-p)/(1+p))/(π log r)+F(sqrt(2)(1/2+η),T_0)/π+[πr^2(1/2+η)^2-4r(1/2+η)+πη^2+2πη+2π]/(2πT_0^2 log r),
where F(δ,T)=2atan(1/(2T))-atan((1/2+δ)/T)-atan((1/2-δ)/T).
- Compute D'_2 from (61) with chosen p and η determined by C_1=D_1,p; check it dominates (63), compute D'_3 for trivial χ. Table 2 gives rounded upper bounds. The sequence of D_1 is [23, Table 2] plus endpoints 0.230,0.460.

[p. 44] Parameters for Table 2 (D'_2,D'_3 repeated in Results). Columns D_1, η,p for T_0=1; η,p for T_0=2π; η,p for T_0=10.

| D_1 | η (1) | p (1) | η (2π) | p (2π) | η (10) | p (10) |
|---|---|---|---|---|---|---|
|0.230|0.00090|-0.00070|0.00090|-0.00070|0.00091|-0.00067|
|0.247|0.03058|-0.05681|0.03111|-0.05542|0.03164|-0.05404|
|0.265|0.05175|-0.14367|0.05390|-0.13792|0.05390|-0.13792|
|0.282|0.06920|-0.23355|0.07236|-0.22490|0.07236|-0.22490|
|0.299|0.08646|-0.32500|0.09004|-0.31500|0.09004|-0.31500|
|0.316|0.10280|-0.42000|0.10982|-0.40000|0.10982|-0.40000|
|0.333|0.12462|-0.50000|0.12808|-0.49000|0.13156|-0.48000|
|0.350|0.17432|-0.50000|0.17432|-0.50000|0.17432|-0.50000|
|0.367|0.22435|-0.50000|0.22435|-0.50000|0.22435|-0.50000|
|0.384|0.27467|-0.50000|0.27467|-0.50000|0.27467|-0.50000|
|0.401|0.32520|-0.50000|0.32520|-0.50000|0.32520|-0.50000|
|0.460|0.50000|-0.50000|0.50000|-0.50000|0.50000|-0.50000|

## Computations

[p. 4] PARI/GP [16] code for constants: http://users.mat.unimi.it/users/molteni/research/chebotarev/chebotarev.gp. The digest records computations reported by the paper; it does not claim independent execution.
- [p. 13–16] Lemma 7: finite discriminant and ramification tests, primorial thresholds 210,2310, and discriminant thresholds 64,234256; megrez [17] fields, Odlyzko [14] bounds; 25 quartic exceptions as listed. Explicit A(e x_R)<=R(e x_R) and tangent comparison.
- [p. 17–20] Lemma 9: solve 49 linear equations, round each coefficient upwards to 10^(-7), check majorization (22) by Sturm algorithm; Table 1 gives coefficients, (25) aggregate sums. Verify grouped S(n) decreasing for n>=85597 analytically and S(n+1)<S(n) for n<=85597 directly; evaluate rational zeta logarithmic derivatives to obtain e_n bounds. Lemma 10 repeats [6] retaining signature contribution.
- [p. 27–30] Theorem 1 upper: rational case x∈[1,59]; trivial bound via prime-power endpoints for x<61 or 71; degree, signature and discriminant tests and x>=10^5 cutoff for quadratic fields. Monotonicity tests in §§5.1–5.2 as above.
- [p. 31–34] Lower: x<=16n_L^2 trivial; numerical derivative and 16 reduced tests for n_L>=4; n_L=3 check at x=144; large discriminant quadratics at 598 and large x at 10^5. Remaining quadratics Δ_L<300: for each field check integers up to its x_1(L)<=10^5 with the true ramification count and explicit inequalities of §5.2 Step 7.
- [p. 34–35] Corollary 1: x∈[2,193) using degree bounds through n_L=20; n_L>=20 follows from stronger n_L=20 check. Numerical initial values at 73 and integral estimates for x>=193.
- [p. 38–44] Theorem 3: check positivity of g(1,T) on [1,1.5]; explicit optimization of p for each D_1 and T_0, η via (60), (61) dominating (63), Tables 2 and p. 44.
- [note: underlying PARI/GP program and raw calculation logs are not printed; pp. 4,18–20,28–35,43–44. No run times reported.]

## Remarks

[p. 4] The +2 terms in (5) are adjustable. For all x>=1 under GRH one can also prove
|(|G|/|C|)ψ(C;x)-x|<=sqrt(x)[(log x/(2π)+2)log Δ_L+(log^2 x/(8π))n_L]+40.
+40 removable for n_L>=7; +2 and +40 both removable for sufficiently large x. As in [7, Corollary 1.3], replace log x by log(cx/log^2 x) for some c. Same remarks for ψ_C. Corollary 1 secondary terms can likewise improve as in corrected [7, Corollary 1.4].
[p. 20–21] Other smaller choices of c_1 available in Table 2; chosen row keeps c_2,c_3 small. Lemma 12 improves [7] using smaller c_j.
[p. 36] Isolating the constant term in zero counts improves partial-summation bounds; appendix generalizes the method to all finite-order primitive Hecke Größencharakter. Authors attribute main zero-counting strategy to [23].
[p. 45] End of mathematical content; references only. The notes above identify internal discrepancies in the printed text, not corrections to the statements or an independent validation of the proof.

## Cites

[p. 44–45]
- [1] Andrews, Askey, Roy 1999: Stirling remainder, integral formula for log Γ (Theorems 1.4.2,1.6.3).
- [2] Backlund 1916: argument variation and paired real zeros.
- [3] Cohen 1993: cyclic cubic discriminants (Th. 6.4.11).
- [4] Davenport 2000: isolated constant in Riemann zero-count formula, Ch. 15.
- [5] Deuring 1935: cyclic reduction of Chebotarev.
- [6] Grenié, Molteni 2016: smoothed prime ideal theorem, zero-sum bound Lemma 4.1.
- [7] Grenié, Molteni 2016: explicit prime ideal theorem; Lemmas 2.1,3.1, tail zero sum, Corollaries 1.3–1.4.
- [8] Hasse 1948/1950: discriminants of cyclic cubic fields.
- [9] Heilbronn 1967: Hecke character archimedean factors.
- [10] Ingham 1990: monotone smoothing, contour integral.
- [11] Jensen 1899: Jensen formula.
- [12] Lagarias, Odlyzko 1977: cyclic reduction Lemma 4.1, §§5–6 integral and contour shift, explicit Chebotarev strategy.
- [13] MacCluer 1968: cyclic reduction.
- [14] Odlyzko 1976: discriminant bounds, Table 3.
- [15] Oesterlé 1979: prior explicit GRH Chebotarev bound (4).
- [16] PARI Group 2013: PARI/GP 2.6.0 computational implementation.
- [17] PARI Group 2008: megrez number field tables, nftables.tgz.
- [18] Rademacher 1959/1960: Phragmén–Lindelöf gamma/convexity estimates, Lemmas 1,2 and Th. 2.
- [19] Robin 1983: ω(m) estimate for m>=26.
- [20] Rosser, Schoenfeld 1962: prime power contribution, Th. 13.
- [21] Rudin 1987: Jensen formula Th. 15.18.
- [22] Schoenfeld 1976: RH ψ_Q estimate, corrigendum.
- [23] Trudgian 2015: Backlund/Heath-Brown zero counting, Lemma 2, §3.1, §4.1, Th. 2, (4.8),(5.12), Table 2.
