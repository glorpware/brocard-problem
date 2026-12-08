L059 | pp 1-15 of 15 | done

# Linniks Konstante ist kleiner als 5

## Results

[p. 2] For coprime positive integers a,q, let P(a,q) = min{p prime : p ≡ a (mod q)}. Linnik [15,16] proved P(a,q) < Cq^L with effectively computable positive constants C,L.

**Theorem 1.** If a,q are coprime positive integers, then P(a,q) < Cq^5 with an effectively computable constant C.

[p. 3] The author actually obtains an exponent slightly below 5 (no numerical value given here); for q sufficiently large there are q^3.21 primes below q^5 in the progression [24, Lemma 6.2].

## Notation

[p. 3] N = {1,2,...}; χ a Dirichlet character modulo q in N, χ_0 principal, L(s,χ) its L-function, ord χ its order in the character group; [x] = floor(x), ℒ = log q, Re and Im real/imaginary parts. Results usually hold for q >= q_0 with effectively computable q_0. A bar denotes complex conjugation.

(2.a) R = R(l) = {σ+it in C : 1-(log log ℒ)/(3ℒ) <= σ <= 1, |t| <= l}.

Here l <= ℒ/10 is the positive number of [11, Lemma 6.1]; it prevents zeros immediately above/below R.

(1) P(s) = prod_(χ mod q, χ!=χ_0) L(s,χ).

Choose ρ_1 in R a zero of P(s) of maximal real part, χ_1 with L(ρ_1,χ_1)=0. At step k >= 2 choose a zero ρ_k in R of P(s)/(prod_(j=1..k-1) L(s,χ_j)L(s,bar(χ_j))) of maximal real part and χ_k with L(ρ_k,χ_k)=0; continue until no further L-functions occur in the product. Thus χ_i != χ_j,bar(χ_j) if i!=j.

(2.b) ρ_k = β_k+iγ_k, β_k = 1-λ_k/ℒ, γ_k = μ_k/ℒ.

[p. 4] Choose a potential further zero ρ' of L(s,χ_1):
- ρ_1 multiple: ρ'=ρ_1.
- χ_1 real, ρ_1 complex: choose maximal real part among zeros in R minus {ρ_1,bar(ρ_1)}.
- Otherwise choose maximal real part among zeros in R minus {ρ_1}.

(2.c) ρ'=β'+iγ', β'=1-λ'/ℒ, γ'=μ'/ℒ.

(2.d) N(λ) = #{χ mod q : χ!=χ_0, L(s,χ) has a zero in σ >= 1-λ/ℒ, |t| <= 1}.

Denote these characters χ^(1),...,χ^(N(λ)); choose a zero ρ(χ)=ρ^(k) of maximal real part for each, ρ^(k)=β^(k)+iγ^(k), β^(k)=1-λ^(k)/ℒ. (Indices in parentheses distinguish these zeros from ρ_k.)

Weight function, with Laplace transform F:

(2) f(t) = int_(t-γ)^γ g(x)g(t-x) dx = -t^5/30 + (2γ^2/3)t^3 - (4γ^3/3)t^2 + 16γ^5/15 for 0 <= t < 2γ; f(t)=0 for t >= 2γ.

(2.e) F(z) = (16γ^5/15)z^(-1) - (8γ^3/3)z^(-3) + 4γ^2(1+exp(-2γz))z^(-4) + 4(-1+exp(-2γz)+2γz exp(-2γz))z^(-6) if z!=0; F(0)=8γ^6/9.

f nonnegative, satisfies two regularity conditions described in [24, §3.1.2]; F monotonically decreasing on the real axis as Laplace transform of a nonnegative function. [note: g in (2) is not separately defined in this paper.]

## Proofs

[p. 4-6] §3. Refinements of zero-free and almost zero-free regions (ingredients for Theorem 1).

- λ_1 < 0.348 => L=4.9 admissible <= [11, Lemma 14.2]; hence restrict to λ_1 >= 0.348.
- It suffices to show positivity of the RHS of

(3) sum_(p prime, p≡a mod q, p<=q^5) w(p) > g_1(λ_1,λ_2,λ_3,λ'),

where g_1 increases in each argument (cf. [23, (4.10),(4.17),(4.18)]).
- Use bounds of form λ_1 in [λ_11,λ_12] => λ_1 >= tilde(λ_11), λ_2 >= λ_21, λ_3 >= λ_31, λ' >= λ'_11; these are equivalent to zero-free (λ_1) or almost zero-free (other parameters) regions of (1). Cf. [23, Tables 1-10].

[p. 5]

(4) λ' >= g_2(min(λ',λ_2)) ([23, Lemma 3.1]), with g_2 increasing.

- Iterate improved lower bounds on λ' in (4); use larger λ* via [23, Table 7] in calculations for [23, Table 2], and λ_1 >= 0.44 via [23, Theorem 1.2] => [24, Table 2'] below.
- For λ_1 in [0.68,0.78], subdivide cases of [23, Table 9] to permit L=5 => [24, Table 9].
- Modify cases of [23, Table 10] and reduce δ=0.001 to δ=0.0001 => [24, Table 10].

**Table 2'.** Improved λ' bounds (χ_1 or ρ_1 complex).

| λ_1 <= | λ' > | λ* | C <= |
|---|---|---|---|
|0.46|1.85|1.56|0.0797|
|0.48|1.76|1.45|0.0598|
|0.50|1.67|1.36|0.0455|
|0.52|1.59|1.27|0.0332|
|0.54|1.51|1.19|0.0235|
|0.56|1.44|1.11|0.0150|
|0.58|1.36|1.04|0.0084|
|0.60|1.29|0.97|0.0026|
|0.62|1.22|0.91|0.0016|
|0.64|1.15|0.85|0.0010|
|0.66|1.08|0.79|0.0008|
|0.68|1.02|0.74|0.0007|
|0.70|0.96||-|
|0.72|0.93||-|
|0.74|0.91||-|
|0.76|0.89||-|
|0.78|0.86||-|
|0.80|0.84||-|
|0.82|0.83||-|
|0.827|0.827||-|

[p. 6] **Table 9.** λ_3 bounds (χ_1 complex).

| λ_1 in | condition | λ_3 > |
|---|---|---|
|[0.62,0.64]|-|0.902|
|[0.64,0.66]|-|0.898|
|[0.66,0.68]|-|0.893|
|[0.68,0.70]|-|0.888|
|[0.68,0.70]|λ_2 <= 0.745|1.054|
|[0.70,0.71]|-|0.886|
|[0.70,0.71]|λ_2 <= 0.745|1.048|
|[0.71,0.72]|-|0.883|
|[0.71,0.72]|λ_2 <= 0.75|1.036|
|[0.72,0.74]|-|0.878|
|[0.72,0.74]|λ_2 <= 0.76|1.012|
|[0.74,0.78]|-|0.868|
|[0.74,0.78]|λ_2 <= 0.78|0.996|

**Table 10.** λ_3 bounds (χ_1 and ρ_1 real).

| λ_1 in | λ_3 > |
|---|---|
|[0.44,0.60]|1.176|
|[0.60,0.70]|1.055|
|[0.70,0.80]|0.952|

[omitted: underlying derivations and numerical certification of these tables not supplied in the source, pp. 5-6; see [23,24].]

[p. 6-7] §4. Zero-density estimates for large λ.

- g_1 in (3) also depends on all remaining L-functions ([24,(6.31),(6.32)]). Use one zero (maximal real part) per L-function as in [11, Lemma 11.1], instead of counting every zero.
- Generalize sieve weights ψ_d in zero detector [24,(3.28)]:

(4.a) 1 <= |sum_(U<n<Xℒ) (sum_(d|n) ψ_d)(sum_(d|n) θ_d) χ(n)n^(-ρ(χ)) exp(-n/X)| + O(ℒ^(-1)).

- Let 0<u<v<x, U=q^u, V=q^v, X=q^x; ψ_d=μ(d) for 1<=d<=U, ψ_d=0 for d>=V, ψ_d ≪ 1 for d in N. Minimize

(5) sum_(U<n<=X) (sum_(d|n) ψ_d)^2 n^(-1).

- Heath-Brown's choice ψ_d=ψ_d^(U,V): μ(d) if 1<=d<=U, μ(d)log(V/d)/log(V/U) if U<=d<=V, 0 if V<=d. Nearly optimal if U=V (cf. [1]); improve for U<V.

[p. 7]

(4.b) ψ_d = sum_(i=1..M) α_i ψ_d^(U_(i-1),U_i), with M in N, α_i>=0, sum_i α_i=1, U_i=q^(u_i), u_i=u+i(v-u)/M.

- For fixed M, (5) minimized by

(4.c) α_i = (sum_(j=1..M) (C(M)-i)/(C(M)-j))^(-1), i=1,...,M; C(M)=1/2+M(x-u_0)/(u_M-u_0).

- Larger M improves bound; computations suggest marginal gain drops rapidly. Choose M=10.

**Lemma 1.** Let M in N, ε,c_1,c_2>0, λ_0=(1/3)log log ℒ. Let

(4.d) u_i=1/3+2c_1+ic_2/M (i in {0,...,M}); x=2/3+3c_1+c_2.

Let w_0:[u_0,x]->R be continuous and continuously differentiable except at finitely many points, with 1 ≪ w_0(t) ≪ 1 and w'_0(t) ≪ 1 for some absolute implied constants. There exists q_0 depending on all chosen constants such that for q>=q_0,

(4.e) sum_(1<=k<=N(λ_0)) (int_(u_0)^x w_0(t)^2 exp(2λ^(k)t) dt)^(-1)
<= ((M^2+ε)/(c_1 c_2^2)) sum_(i=1..M) α_i^2 int_(u_(i-1))^x w_0(t)^(-2) min{t-u_(i-1),u_i-u_(i-1)} dt.

In particular, w_0≡1, c_1=1/10, c_2=1/4, M=10 give, for q>=q_0 and λ<=λ_0,

(4.f) N(λ) <= (10.98/λ)(exp(73λ/30)-exp(16λ/15)).

- Improvement of [23, Lemma 3.4] (generalizing [11, Lemma 11.1]) via weights (4.b)-(4.c).
[omitted: detailed derivation of the detector, minimization, Lemma 1 and numerical constant not supplied in this paper, pp. 6-7; [24, §§3.2,5.1].]

[p. 7-8] §5. Zero-density estimates for small λ.

- Need upper bound on sum_(c_1<λ^(k)<=c_2) g_3(λ^(k)), with g_3 decreasing. Lemma 1 gives sum_(c_1<λ^(k)<=c_2) g_4(λ^(k)) <= C for decreasing g_4; thus

(5.a) sum_(c_1<λ^(k)<=c_2) g_3(λ^(k)) <= C sup_t g_3(t)/g_4(t).

- Alternative: given N(λ)<=N_0(λ), put δ=(c_2-c_1)/10. By monotonicity and partial summation,

(5.b) sum_(c_1<λ^(k)<=c_2) g_3(λ^(k))
<= sum_(j=0..9) (N(c_1+(j+1)δ)-N(c_1+jδ))g_3(c_1+jδ)
<= N_0(c_1)g_3(c_1) + sum_(j=0..9) (N_0(c_1+(j+1)δ)-N_0(c_1+jδ))g_3(c_1+jδ).

- For small λ (approximately λ<=1.3), [11, Lemma 12.1] gives better estimates than Lemma 1; generalize [23, Lemma 3.5] further using improvement potential 2 of [11,p.332] and case subdivisions => [24, Lemma 5.3], reproduced below.

[p. 8-9] **Lemma 2.** Let B_1,D_1 be nonnegative integers; b,d,λ,λ* positive, C>=0, λ_12 in (0,inf], and f satisfy Conditions 1 and 2 of [11,pp.280,286]. Let F be its Laplace transform and define

(6.a) m(χ_1)=0 if λ_12>=b; 1 if λ_12<=b and χ_1 real; 2 if λ_12<=b and χ_1 complex.
E(χ_1)=1 if χ_1 real and ρ_1 complex, 0 otherwise.

[note: the branches for m overlap at λ_12=b as printed; the two associated F terms in a_0 then have the same argument.]

(6.b) a_0 = -D_1 F(λ-λ*) + (D_1-B_1)F(d-λ*) + (B_1-m(χ_1))F(b-λ*) + m(χ_1)F(λ_12-λ*) - E(χ_1)C;
a_1 = F(-λ*)f(0)/6 - (F(λ-λ*)-f(0)/6)^2;
a_2 = F(-λ*)(F(-λ*)-f(0)/6+2C) - 2a_0(F(λ-λ*)-f(0)/6);
a_3 = -a_0^2-2C F(-λ*).

Assume λ*<=b<=d<=λ<=2, λ_1<=λ_12, λ*<=min{λ',λ_2}, a_1<0,
F(λ-λ*)>f(0)/6+E(χ_1)C, C>=sup_(t in R){-Re F(λ_1-λ*+it)}, B_1<=N(b), D_1<=N(d). Then for q>=q_0,

(6) N(λ) <= max{0, floor((a_2+sqrt(|a_2^2-4a_1a_3|))/(-2a_1))}.

Proof (as [11, Lemma 12.1]):

- Let l=l(q) in [1,ℒ] from [11, Lemma 6.1], and N=tilde(N)(λ)=#{χ : χ mod q, L(s,χ) has a zero in σ>=1-λ/ℒ, |t|<=l}. [note: χ!=χ_0 not explicitly included in this displayed definition, unlike N(λ) in (2.d).]
- Denote these characters χ^(1),...,χ^(N); choose corresponding zeros ρ^(j) in that region, taking ρ_1 for χ_1 and bar(ρ_1) for bar(χ_1) if χ_1 complex.
- F(λ-λ*)<=F(d-λ*)<=F(b-λ*) <= monotonicity and b<=d<=λ.
- With λ_1<=λ_12, B_1<=N(b), D_1<=N(d), form

(7) (N-D_1)F(λ-λ*)+(D_1-B_1)F(d-λ*)+(B_1-m(χ_1))F(b-λ*)+m(χ_1)F(λ_12-λ*)-N(f(0)/6+ε)-E(χ_1)C

<= (N-max{D_1,B_1,m(χ_1)})F(λ-λ*)+(max{D_1,B_1,m(χ_1)}-max{B_1,m(χ_1)})F(d-λ*)+(max{B_1,m(χ_1)}-m(χ_1))F(b-λ*)+m(χ_1)F(λ_12-λ*)-N(f(0)/6+ε)-E(χ_1)C.

- By monotonicity, this last expression is

(8) <= sum_(j<=N) F(λ^(j)-λ*)-N(f(0)/6+ε)-E(χ_1)C.

- Define

(6.c) K(s,χ)=sum_(n=1..inf) Λ(n) Re{χ(n)/n^s} f(log n/ℒ), β*=1-λ*/ℒ.

Here Λ(n) is the von Mangoldt function.

- [23, Lemma 2.1] gives K(β*+iγ^(j),χ^(j)) <= -ℒ F(λ^(j)-λ*)+ℒ E(χ_1)C+ℒ(f(0)/6+ε) if χ^(j)=χ_1; otherwise <= -ℒ F(λ^(j)-λ*)+ℒ(f(0)/6+ε).

[p. 10]

- Therefore (8) is

(9) <= ℒ^(-1) sum_(n=1..inf) Λ(n)n^(-β*) f(log n/ℒ)|sum_(j<=N) χ^(j)(n)/n^(iγ^(j))|.

- Combine (7)-(9) and Cauchy-Schwarz:

(10) ℒ^2 ((N-D_1)F(λ-λ*)+(D_1-B_1)F(d-λ*)+(B_1-m(χ_1))F(b-λ*)+m(χ_1)F(λ_12-λ*)-N(f(0)/6+ε)-E(χ_1)C)^2 <= Σ_1 Σ_2,

where

(6.d) Σ_1=sum_(n=1..inf) Λ(n)χ_0(n)n^(-β*) f(log n/ℒ)=K(β*,χ_0);
Σ_2=sum_(n=1..inf) Λ(n)n^(-β*) f(log n/ℒ)|sum_(j<=N) χ^(j)(n)/n^(iγ^(j))|^2
=sum_(n=1..inf) Λ(n)n^(-β*) f(log n/ℒ) sum_(j,k<=N) χ^(j)(n)bar(χ^(k)(n))/(n^(iγ^(j))n^(-iγ^(k)))
=sum_(j,k<=N) K(β*+i(γ^(j)-γ^(k)),χ^(j)bar(χ^(k))).

- For Σ_1 and the N diagonal terms of Σ_2, [11, Lemma 5.3] gives

(11) K(β*,χ_0) <= ℒ(F(-λ*)+ε).

- For off-diagonal terms use [23, Lemma 2.1]; first count

(12) {(j,k) in N^2 : 1<=j!=k<=N, χ^(j)bar(χ^(k)) in {χ_1,bar(χ_1)}}.

- χ_1 and bar(χ_1) both occur among χ^(j); χ^(j)bar(χ^(k_1))=χ^(j)bar(χ^(k_2)) => k_1=k_2.
- Fix j; Case 1 χ_1 real: (1.1) χ^(j)=χ_1 => no k!=j qualifies; (1.2) χ^(j)!=χ_1 => at most one k qualifies. Thus at most N-1<=2N-2 elements (assume N>=1).
- Case 2 χ_1 complex: (2.1) χ^(j)=χ_1 or bar(χ_1) => at most one k!=j; (2.2) otherwise at most two. Thus at most 2*1+(N-2)*2=2N-2 elements.

[p. 11]

- The set A_1=A_1(χ) of [23, Lemma 2.1] satisfies:
A_1 subset of empty set if χ!=χ_1,bar(χ_1);
{ρ_1} if χ=χ_1 and χ_1,ρ_1 real;
{ρ_1,bar(ρ_1)} if χ=χ_1 real, ρ_1 complex;
{ρ_1} if χ=χ_1 complex;
{bar(ρ_1)} if χ=bar(χ_1) and χ_1 complex.
- With sup_(t in R) Re F(σ+it)>=0 ([24,(3.38)]), conclude

(13) sum_(j,k<=N,j!=k) K(β*+i(γ^(j)-γ^(k)),χ^(j)bar(χ^(k)))
<= ℒ(2N-2) sup_(t in R){-Re F(λ_1-λ*+it)} + ℒ(N^2-N)(f(0)/6+ε).

- f,F bounded, N bounded by known zero-density estimates; choose sufficiently small ε>0. Combine (10),(11),(13), solve quadratic inequality with coefficients (6.b) => (6).
- B_1=D_1=0, λ_12=inf, λ*=λ_1, C=0 recovers [11, Lemma 12.1].

[p. 11-14] **Theorem 1.** (§6, using the preceding refinements.)

- Heath-Brown [11,p.323] considers

(6.e) Σ=sum_(p≡a mod q) (log p)/p h(log p/ℒ),

with positive L,K and h(t)=h_(L,K)(t)=0 if t<=L-2K, t-(L-2K) if L-2K<=t<=L-K, L-t if L-K<=t<=L, 0 if t>=L.

- Optimize h as a linear combination sum_i α_i h_(L_i,K_i); choice derived in [24, §§3.4,6.1,6.2]. For L=5, β_1>=0, β_2>=0, K<1/3 choose

(6.f) h(t)=h_(L,K)(t)+β_1^2 h_(L-2K,K)(t)+β_2^2 h_(L-4K,K)(t)+2β_1 h_(L-K,K)(t)+2β_2 h_(L-2K,K)(t)+2β_1β_2 h_(L-3K,K)(t).

Its Laplace transform is

(6.g) H(z)=exp(-(L-2K)z)(z^(-1)(1+β_1 exp(Kz)+β_2 exp(2Kz))(1-exp(-Kz)))^2 if z!=0; H(0)=K^2(1+β_1+β_2)^2.

[p. 12]

- For fixed ε>0, C_0=C_0(ε), q>=q_0=q_0(ε), the explicit formula gives

(6.h) Σ >= (ℒ/φ(q))(H(0)-sum_(χ!=χ_0) sum_(ρ in R_0) |H((1-ρ)ℒ)|-ε),
R_0={σ+it in C : 1-C_0/ℒ<=σ<=1, |t|<=C_0/ℒ}.

[omitted: nontrivial derivation of (6.h) deliberately skipped in source, p. 12.]

- Bound all zeros via one zero per L-function (described here as nearest to s=1):

(14) H(0)^(-1) sum_(χ!=χ_0) sum_(ρ in R_0) |H((1-ρ)ℒ)| <= sum_k exp(-(L-6K)λ^(k))B(λ^(k))-n(χ_1)A(χ_1)+ε,

where

(6.i) B(λ)=H(0)^(-1)(F_1^λ(-λ)+f_1^λ(0)/6);

f_1^C(t)=(-1/λ)sinh((|C|-t)λ) if 0<=t<=|C|, 0 if t>=|C|;

F_1^C(z)=((z-λ)exp(|C|λ)-(z+λ)exp(-|C|λ)+2λ exp(-|C|z))/(2λ(λ^2-z^2));

A(χ_1)=max{0,(exp(-(L-6K)λ_1)-exp(-(L-6K)λ'))(B(λ_1)-α(χ_1)H_2(λ_1)/H(0))} if ρ_1 in R_0, 0 otherwise;

H_2(z)=exp((L-2K-2K_2)z)H(z);

α(χ_1)=2 if χ_1 real and ρ_1 complex, 1 otherwise;

n(χ_1)=2 if χ_1 complex, 1 if χ_1 real.

[note: (6.i) retains the printed minus sign in f_1^C, superscripts λ in B(λ), and K_2 in H_2; K_2 is not defined in this paper. The stated F_1^C does not appear to be the Laplace transform of the printed negative f_1^C. Also the earlier notation selects maximal real part, not explicitly least distance to s=1. No corrections made.]

[omitted: derivation of (14) and its auxiliary functions not supplied here, p. 12; [24, §6].]

- Need RHS(14)<1 for L=5 => positive Σ by (6.h). λ_1<0.348 already gives L=4.9 via [11, Lemma 14.2]; assume λ_1>=0.348.
- Distinguish χ_1 real/complex and ρ_1 real/complex; subdivide λ_1 as [0.348,0.44], [0.44,0.58], ..., [0.78,0.82], [0.82,inf), cf. [24,§6].

[p. 13]

- Choose L=5, K=0.13, β_1=0.65, β_2=0.33.
- Bound contribution of ρ_1,ρ',ρ_2 and any complex conjugates by tables of [23] and [11] of form λ_1 in [λ_11,λ_12] => λ'>=λ'_11, λ_2>=λ_21.
- For large λ=λ^(k), say λ>=Λ=1.11+0.35λ*≈1.3 with λ*=min{λ'_11,λ_21}, use Lemma 1 with c_1=0.11,c_2=0.27,M=10,θ=1.15 and

(6.j) w_0(t)=exp(-θt/2) min{t-u+10^(-7),v-u+10^(-7)}^(1/4).

- Let λ_31<=λ_3 from Tables 9,10. Remaining zeros:

(15) λ_31<=λ<=Λ.

- Use Lemma 2 for (15), with f from (2) and γ=1.62-0.55λ*, b=λ_31+(Λ-λ_31)/3-0.01, d=λ_31+2(Λ-λ_31)/3-0.01.
- For nonnegative integers B_1,D_1 and λ>0 write N_0(λ;B_1,D_1) for the upper bound from (6); N_b=N_0(b;0,0). Further split into cases (∧ AND, ∨ OR):

(6.k) (N(b) in [0,4] ∧ (N(d) in [0,4] ∨ N(d)=5 ∨ ... ∨ N(d)=N_0(d;0,0)))
∨ (N(b)=5 ∧ (N(d)=5 ∨ N(d)=6 ∨ ... ∨ N(d)=N_0(d;5,0)))
∨ ...
∨ (N(b)=N_b ∧ (N(d)=N_b ∨ N(d)=N_b+1 ∨ ... ∨ N(d)=N_0(d;N_b,0))).

[p. 14]

- Number of cases: (N_0(d;0,0)-3)+(N_0(d;5,0)-4)+...+(N_0(d;N_b,0)-N_b+1).
- Each case characterized by (B_1,B_2,D_1,D_2) in N_0^4 with B_1<=N(b)<=B_2 and D_1<=N(d)<=D_2 (usually B_1=B_2,D_1=D_2). For each tuple use

(6.l) N(λ)<=N_0(λ) = min{B_2,N_0(λ;0,0)} if λ<=b;
min{D_2,N_0(λ;B_1,0)} if b<λ<=d;
N_0(λ;B_1,D_1) if d<λ.

- Bound (15) using this N_0(λ), with (5.b).
- All above bounds in all considered cases give by computation RHS(14)<1 => Theorem 1.
[omitted: source explicitly leaves many details, including the complete case list and actual final computed bounds, to [24, §6], pp. 12-14. The paper does not give a self-contained verification of the final numerical inequality.]

## Computations

[p. 3] Computations performed in Maple on an ordinary laptop in 2011, analogously to [11]. No runtimes, code, laptop specifications or complete output reported.

[p. 5-6] Tables 2',9,10 above: revised lower bounds on λ' and λ_3 by reusing improved λ*, subdividing cases and decreasing δ from 0.001 to 0.0001. Exact ranges and reported bounds retained.

[p. 7] For sieve weights, numerical experiments suggest the marginal gain with M decreases rapidly; M=10 chosen. Particular parameters and bound in (4.f).

[p. 12-14] Final inequality (14) evaluated by splitting χ_1/ρ_1 real/complex, λ_1 intervals and N(b),N(d) ranges in (6.k), using (6.l), with parameters in (6.f),(6.j),(15). Reported result RHS(14)<1 in every case; actual maximum, full case table, computation time and details not given; [24, §6].

## Remarks

[p. 3] The author conjectures that significantly extending the computations could prove L=4.96. Four technical improvements over [23] are covered: (almost) zero-free regions (§3), more general sieve weights for large λ (§4), generalized/optimized density bounds for small λ (§5), and more general explicit-formula weights (§6).

[p. 7] Increasing M improves the sieve-weight bound, but the additional gain seems to diminish rapidly.

## Cites

[p. 2-15] (Only references used for mathematical arguments/results.)

[1] Barban and Vehov 1968: near-optimality of the sieve weight when U=V (p. 7).

[11] Heath-Brown 1992: Lemma 6.1 (choice of l, zero-free margins); Lemma 14.2 (λ_1<0.348 gives L=4.9); Lemma 11.1 (one-zero-per-character density bound, detector approach); Conditions 1,2 pp.280,286; Lemma 12.1 (small-λ bound and model for Lemma 2); Lemma 5.3 (11); p.323 weighted prime sum; p.332 improvement potential 2; zero-location tables.

[15,16] Linnik 1944: effective bound P(a,q)<Cq^L.

[23] Xylouris 2011: L=5.18; Theorem 1.2 (λ_1>=0.44 in relevant case), Lemma 3.1 and Tables 1-10 (zero-location bounds and iterative improvements), (4.10),(4.17),(4.18) (3); Lemmas 3.4,3.5 (prior density estimates); Lemma 2.1 (weighted L-function inequalities in proof of Lemma 2).

[24] Xylouris 2011: monograph underlying this paper; Lemma 6.2 (q^3.21 primes below q^5); §3.1.2 (regularity of f); Tables 2',9,10; §§3.2,5.1 and (3.28) (detector and sieve bounds); Lemma 5.3 (Lemma 2); (3.38) (supremum property of F); (6.31),(6.32) (other zero contributions); §§3.4,6.1,6.2 and §6 (weight choice, explicit formula and complete final proof/computations).

[p. 1,15] Front matter and bibliography excluded as required by protocol.
