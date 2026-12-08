L058 | pp 1-28 of 28 | done

# On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions

## Results

[p. 2] Theorem 1.1. For coprime positive integers a,q, P(a,q) <= Cq^5.18 with an effectively computable constant C.

Theorem 1.2. There is an effectively computable q_0 such that for q >= q_0 the function prod_(χ mod q) L(s,χ) has at most one zero in σ >= 1 - 0.440/log q, |t| <= 1. If this exceptional zero (Siegel zero) exists, it is real, simple and belongs to a non-principal real character.

## Notation

[p. 2] P(a,q): least prime in a mod q. L: exponent in Linnik's theorem. 𝓛 = log q. χ mod q is a Dirichlet character; χ_0 principal, ord χ its order, bar(χ) conjugate. L(s,χ) its L-function; Λ(n) von Mangoldt function, ϕ(q) Euler totient. Re, Im denote real and imaginary parts; [x] = floor(x). Generally q >= q_0 absolute effectively computable, or with indicated parameter dependence. Zeros counted with multiplicity (#~). [8] is Heath-Brown; [20] is the longer version of this work.

[p. 3] l <= 𝓛/10 is the positive integer of [8, Lemma 6.1], depending on q.

(2.1) R := R(l).

(2.2) R(x) := {σ+it : 1 - loglog 𝓛/(3𝓛) <= σ <= 1, |t| <= x}.

φ = φ(χ) = 1/4 if q is cube-free (no p^3 | q) or ord χ <= 𝓛; 1/3 otherwise [8, Lemma 2.5]. φ is distinct from ϕ(q).

[p. 5] Zero labels (§2.2; also p. 6). Specific zeros mentioned under the implicit assumption they exist.

(2.6) P(s) := prod_(χ mod q, χ != χ_0) L(s,χ).

Choose ρ_1 in R, zero of P with maximal Re, and associated χ_1. At step k >= 2 choose maximal-Re zero ρ_k in R of P(s)/prod_(i=1..k-1)(L(s,χ_i)L(s,bar(χ_i))), with corresponding χ_k; stop when none remain. χ_i != χ_j,bar(χ_j) for i != j. For q large, L(ρ,χ)=0 and χ != χ_i,bar(χ_i) (1 <= i < k) imply Re ρ <= Re ρ_k or |Im ρ| >= 10l by [8, Lemma 6.1]. Write ρ_k = β_k+iγ_k, β_k = 1-λ_k/𝓛, γ_k = μ_k/𝓛.

If L(s,χ_1) has a zero in R other than ρ_1 or ρ_1 has multiplicity >= 2, choose ρ' as follows:
- Case 1: ρ_1 multiple => ρ'=ρ_1.
- Case 2: not Case 1, χ_1 real, ρ_1 complex => maximal-Re zero in R other than ρ_1 and bar(ρ_1).
- Case 3: otherwise, maximal-Re zero in R other than ρ_1.
Write ρ'=β'+iγ', β'=1-λ'/𝓛, γ'=μ'/𝓛. A real χ_1 here has ord χ_1=2.

[p. 19] Density notation (§3.2, continued p. 20): q in N, λ>0. N(λ) = #{χ mod q : χ != χ_0, L(s,χ) has a zero with σ >= 1-λ/𝓛, |t| <= 1}. This counts characters, not all zeros. List them as χ^(1),...,χ^(N(λ)). For each choose ρ(χ)=ρ^(k) with maximal Re among its zeros in that region, ρ^(k)=β^(k)+iγ^(k), β^(k)=1-λ^(k)/𝓛.

## Proofs

[p. 3] §2.1. Lemma 2.1 (variation of [8, Lemma 5.2]). Let χ != χ_0 mod q, with R,l,R(x),φ as above. Let s in R(9l), A_1 = {ρ in R : L(ρ,χ)=0, Re ρ>Re s}, #~A_1 <= 10; let A_2 be any subset of {ρ in R : L(ρ,χ)=0, Re ρ<=Re s} with #~A_2<=10. If f satisfies Conditions 1 and 2 of [8, pp. 280,286], then for every ε>0 and q>=q_0(f,ε),

(2.a) K(s,χ) := sum_(n>=1) Λ(n) Re(χ(n)/n^s) f(log n/𝓛) <= -𝓛 sum_(ρ in A_1 union A_2) Re F((s-ρ)𝓛) + f(0)φ𝓛/2 + ε𝓛.

[p. 4] Proof.
- -sum_(|1+it-ρ|<=δ) Re F((s-ρ)𝓛) <= -sum_(ρ in R, |1+it-ρ|<=δ, Re ρ<=Re s => ρ in A_2) Re F((s-ρ)𝓛) <= [8, Lemma 6.1], Condition 2 (dropping nonnegative real parts).
- This last negative sum <= -sum_(ρ in R, Re ρ<=Re s => ρ in A_2) Re F((s-ρ)𝓛)+ε/2 = -sum_(ρ in A_1 union A_2) Re F((s-ρ)𝓛)+ε/2 <= integration by parts of F bounds the extra zeros by ε/2, cf. [8, p. 287]; [omitted: detailed estimates referred to [20, proof of Lemma 2.4], p. 4].
- (2.a) <= [8, Lemma 5.2] and the two inequalities.

Test functions used with Lemma 2.1 and [8, Lemma 5.3]: γ>0, g(x)=γ^2-x^2.

(2.3) f(t) = int_(t-γ)^γ g(x)g(t-x) dx = -t^5/30 + 2γ^2 t^3/3 - 4γ^3 t^2/3 + 16γ^5/15 for 0<=t<2γ; f(t)=0 for t>=2γ.

F(z) := int_0^inf exp(-zt) f(t) dt. f satisfies Condition 1 [8, p. 280; Lemma 7.2]; F satisfies Condition 2 [8, pp. 286,289]:

(2.4) Re z>=0 => Re F(z)>=0.

[p. 5] By integration by parts,

(2.5) F(z) = (16γ^5/15)z^(-1) - (8γ^3/3)z^(-3) + 4γ^2(1+exp(-2γz))z^(-4) + 4(-1+exp(-2γz)+2γz exp(-2γz))z^(-6) if z!=0; F(0)=8γ^6/9.

[p. 6] §2.3. Supremum bounds (preliminaries to Lemma 2.2).

(2.7) A_sup := sup_(s_1 in [s_11,s_12], s_2 in [s_21,s_22], s_2<=s_1, t real) A(s_1,s_2,t) <= C,

where A(s_1,s_2,t)=Re(k_1 F(-s_1+it)-k_2 F(-(s_1-s_2)+it)-k_3 F(it)), F as (2.5), s_ij,k_i nonnegative, 0<=s_11<=s_12<=4, 0<=s_21<=s_22<=s_12.

(2.8) s_3=s_1-s_2 in [max{0,s_11-s_22},s_12-s_21]=:[s_31,s_32].

[8, pp. 312–313] treats k_1=1,k_2=0,k_3=2,s_11=0,s_12=(7/6+2ε)^(-1) for a specific F.

(2.9) Re F(z)=Re F(bar(z)).

- Reduce to t>=0 by (2.9).
- §2.3.1: t>=x_1>=4 => A<=Re(k_1 F(-s_1+it)-k_2 F(-s_3+it))=:A~(s_1,s_3,t) <= (2.4), k_3>=0.
- A~=A~_1+A~_2+A~_3+A~_4 by (2.5); e.g. A~_3=Re(4k_1γ^2(1+exp(-2γ(-s_1+it)))(-s_1+it)^(-4)-4k_2γ^2(1+exp(-2γ(-s_3+it)))(-s_3+it)^(-4)).
- [p. 7] Elementary estimates ([20, §3.1]):

(2.10) A~_1(s_1,s_3,t) <= (16γ^5/15)(t^2 max{0,s_32 k_2-s_11 k_1}+s_11 s_32 max{0,s_11 k_2-s_32 k_1})/((s_32^2+t^2)(s_11^2+t^2))=:A_1(t).

(2.11) A~_2(s_1,s_3,t) <= 8γ^3 k_2 s_32 t^2/(s_31^2+t^2)^3=:A_2(t).

(2.12) |A~_3(s_1,s_3,t)| <= 4γ^2 k_1(1+exp(2γs_12))/(s_12^2+t^2)^2 + 4γ^2 k_2(1+exp(2γs_32))/(s_32^2+t^2)^2=:A_3(t).

(2.13) |A~_4(s_1,s_3,t)| <= 4k_1(1+exp(2γs_12)+2γ sqrt(s_12^2+t^2) exp(2γs_12))/t^6 + 4k_2(1+exp(2γs_32)+2γ sqrt(s_32^2+t^2) exp(2γs_32))/t^6=:A_4(t).

- Each A_i(t) (i=1,2,3,4) decreases in t (sums/products of nonnegative decreasing functions). [omitted: elementary derivation of (2.10)–(2.13), referred to [20, §3.1], p. 7]
- §2.3.2: t in [0,x_1], Δ_1,Δ_2,Δ_t,x_1>0, grid G in M=[s_11,s_12]×[s_21,s_22]×[0,x_1]:

(2.14) G={(s_1,s_2,t) : s_1=min{s_11+j_1Δ_1,s_12}, j_1=0,...,floor((s_12-s_11)/Δ_1)+1; s_2=min{s_21+j_2Δ_2,s_22}, j_2=0,...,floor((s_22-s_21)/Δ_2)+1; t=min{j_3Δ_t,x_1}, j_3=0,...,floor(x_1/Δ_t)+1}.

(2.15) M_0=max_((s_1,s_2,t) in G) A(s_1,s_2,t).

- If s_i1=s_i2 for i in {1,2}, Δ_i=0 allowed with the corresponding upper index in (2.14) replaced by 0.
- For (s_1,s_2,t) in M, derivative bounds:

(2.16) |dA/ds_1| <= d int_0^(2γ) x f(x) exp(s_12 x) dx=:D_1.

(2.17) |dA/ds_2| <= k_2 int_0^(2γ) x f(x) exp(s_32 x) dx=:D_2.

[p. 8]

(2.18) |dA/dt| <= d int_0^(2γ) x f(x) exp(s_12 x) dx + k_3 int_0^(2γ) x f(x) dx=:D_3,

(2.19) d=sup_(x in [0,2γ]) |k_1-k_2 exp(-s_2 x)|=max{k_2-k_1,k_1-k_2 exp(-2s_22 γ)}.

[note: (2.19) is printed as an equality involving s_2 on the left and s_22 on the right; retained as printed.]

Lemma 2.2. Let s_11,s_12,s_21,s_22,k_i (i=1,2,3) be nonnegative and γ,Δ_1,Δ_2,Δ_t,x_1 positive, 0<=s_11<=s_12<=4, 0<=s_21<=s_22<=s_12, x_1>=4. If s_i1=s_i2 for i in {1,2}, Δ_i=0 also allowed. With (2.7)–(2.8),(2.10)–(2.19),

(2.b) A_sup <= max{A_1(x_1)+A_2(x_1)+A_3(x_1)+A_4(x_1), M_0+(Δ_1/2)D_1+(Δ_2/2)D_2+(Δ_t/2)D_3}.

Proof.
- For t>=x_1 sum (2.10)–(2.13), use decreasing A_i.
- For 0<=t<=x_1 compare to nearest grid point using mean value theorem and (2.15)–(2.19).
- Take max of the two bounds.
- Greater x_1/smaller Δ_i,Δ_t improve the bound at increased grid cost; with fixed number of grid points choose Δ_1D_1≈Δ_2D_2≈Δ_tD_3.

[p. 8] §3.1. For λ in {λ_1,λ_2,λ_3,λ'} obtain

(3.1) λ_1<=C_1 => λ>=C_2,

giving zero-free or almost zero-free regions of (2.6); use [8, suggestion (2), p. 332].

§3.1.1. Lemma 3.1. f as (2.3), ε,k>0.
- If ord χ_1>=5 and λ*>0 with λ*<=min{λ',λ_2} (if ρ_2 absent just λ*<=λ'), then for q>=q_0(f,k,ε):

[p. 9]

(3.2) 0 <= (k^2+1/2)(F(-λ*)-F(λ'-λ*))-2kF(λ_1-λ*)+(f(0)/6)(k^2+3k+3/2)+ε+sup_(t real) Re(kF(-λ*+it)-(k^2+3/4)F(λ_1-λ*+it)).

- If ord χ_1 in {2,3,4} (if χ_1 real, assume ρ_1 complex), for q>=q_0(f,k,ε):

(3.3) 0 <= (k^2+1/2)(F(-λ_1)-F(λ'-λ_1))-2kF(0)+(f(0)/8)(k^2+3k+3/2)+ε+sup_(t real) Re((1/2)F(-λ_1+it)-2kF(it))+2 sup_(t real) Re(kF(-λ_1+it)-(k^2+3/4)F(it)).

Proof.
- First item: set β*=1-λ*/𝓛, multiply trigonometric inequality [8, p. 302, line 2] by n^(-β*)Λ(n)f(log n/𝓛), sum n => [20,(3.18)].
- Apply Lemma 2.1 to nonprincipal terms (2,4,5,6,7,8), [8, Lemma 5.3] to principal terms; choose A_2 so A_1 union A_2={ρ_1,ρ'} for term 2, {ρ_1} for 4,6, empty otherwise. Verify A_1 inclusion and possibility of choices. Combine by (2.9) => (3.2).
- Second item: start from [20,(3.18)] with β_1 instead of β*, work separately for ord χ_1=2,3,4; include conjugate ρ_1 in certain terms for orders 2,3. Each inequality implies (3.3) since A_sup>=0 (t->inf).
- [omitted: detailed trigonometric expansions, zero selections and three order-specific inequalities referred to [20, §§3.2.1–3.2.3], p. 9]

[p. 10] λ'-bounds from Lemma 3.1. Assume χ_1 or ρ_1 complex.
- λ_1>=0.34 by [8, Lemma 9.5]. For λ_1 in [0.34,0.36]=[λ_11,λ_12], ord χ_1>=5, [8, Table 8; Table 10, Lemma 9.4] give λ'>=1.309, λ_2>=0.903. Set λ*=0.903.

(3.4) S=sup_(t real) Re(kF(-λ*+it)-(k^2+3/4)F(λ_1-λ*+it)).

- Use Lemma 2.2 with γ=1.13-λ_12/5, k=0.75+λ_12/7; Δ_1=0,Δ_2=0.004,Δ_t=0.004,x_1=15; s_11=s_12=λ*,s_21=λ_11,s_22=λ_12; k_1=k,k_2=k^2+3/4,k_3=0 => S<=0.0172=:C.
- In (3.2), put λ_1=0.36,λ'=2.06, S<=C: RHS<0 for small ε; RHS excluding S increases in λ_1 and λ' => λ'>2.06.
- Repeat on [0.36,0.38],...,[0.80,0.82],[0.82,0.827]; for λ_1>=0.68 set λ*=λ_1, Δ_1=0.004,Δ_2=0,Δ_t=0.004,x_1=15. [note: Table 2 row ending 0.68 gives λ*=0.712.]
- For ord χ_1<=4 use twice-length intervals, γ=1.21-5λ_12/12,k=0.77+λ_12/10, Δ_1=0.004,Δ_2=0,Δ_t=0.004,x_1=15; C_1,C_2 upper bounds of the two suprema in (3.3) in order. These give stronger bounds; Table 2 covers all complex cases, Table 3 only low orders.

[p. 11] Table 2. χ_1 or ρ_1 complex, all cases.
| λ_1<= | λ'> | λ*= | C<= |
|---|---|---|---|
|0.36|2.06|0.903|0.0172|
|0.38|1.96|0.887|0.0134|
|0.40|1.86|0.871|0.0102|
|0.42|1.77|0.856|0.0074|
|0.44|1.69|0.842|0.0049|
|0.46|1.61|0.829|0.0032|
|0.48|1.53|0.816|0.0028|
|0.50|1.47|0.803|0.0025|
|0.52|1.40|0.791|0.0021|
|0.54|1.34|0.780|0.0018|
|0.56|1.28|0.769|0.0015|
|0.58|1.23|0.759|0.0012|
|0.60|1.18|0.749|0.0009|
|0.62|1.13|0.739|0.0008|
|0.64|1.09|0.730|0.0008|
|0.66|1.04|0.714|0.0007|
|0.68|1.00|0.712|0.0007|
|0.70|0.96|λ_1|0.0012|
|0.72|0.93|λ_1|0.0011|
|0.74|0.91|λ_1|0.0010|
|0.76|0.89|λ_1|0.0009|
|0.78|0.86|λ_1|0.0008|
|0.80|0.84|λ_1|0.0007|
|0.82|0.83|λ_1|0.0006|
|0.827|0.827|λ_1|0.0005|

Table 3. χ_1 or ρ_1 complex, ord χ_1 in {2,3,4}.
|λ_1<=|λ'>|C_1<=|C_2<=|
|---|---|---|---|
|0.38|2.53|0.0060|0.0027|
|0.42|2.35|0.0051|0.0024|
|0.46|2.20|0.0043|0.0020|
|0.50|2.06|0.0035|0.0017|
|0.54|1.94|0.0028|0.0015|
|0.58|1.84|0.0021|0.0012|
|0.62|1.75|0.0015|0.0010|
|0.66|1.67|0.0010|0.0008|
|0.70|1.59|0.0006|0.0006|
|0.74|1.52|0.0006|0.0004|
|0.78|1.46|0.0006|0.0003|
|0.82|1.40|0.0006|0.0002|
|0.86|1.35|0.0006|0.0002|
|0.90|1.30|0.0006|0.0002|
|0.94|1.25|0.0006|0.0002|
|0.98|1.21|0.0006|0.0002|
|1.02|1.17|0.0006|0.0002|
|1.06|1.13|0.0006|0.0002|
|1.099|1.099|0.0006|0.0002|

- Tables 2–3 with [8] improve constant c of [8, Theorem 2a] from 0.696 to 0.702 [omitted: combination argument referred to [20, pp. 38–39], p. 11].

§3.1.2. Lemma 3.2 (refines [8, Lemma 9.2]). Let χ_1 or ρ_1 be complex, j in {2,3}, λ*>0, λ*<=min{λ',λ_2} (if ρ' absent assume only λ*<=λ_2), ε,k>0. For q>=q_0(ε,f,k):

(3.5) 0 <= (k^2+1/2)(F(-λ*)-F(λ_j-λ*))-2kF(λ_1-λ*)+D+ε,

[p. 12] where D is specified by the following exhaustive disjoint cases (in order):
1. (f(0)/6)(k^2+4k+3/2) if χ_1^2,χ_1^3 != χ_0,χ_j,bar(χ_j).
2. S_1+(f(0)/6)(k^2+4k+5/4) if χ_1^2 in {χ_j,bar(χ_j)}, ord χ_1>=6.
3. 2S_1+(f(0)/8)(k^2+4k+1) if χ_1^2 in {χ_j,bar(χ_j)}, ord χ_1=4.
4. S_1+S_2+(f(0)/8)(k^2+4k+5/4) if χ_1^2 in {χ_j,bar(χ_j)}, ord χ_1=5.
5. S_2+(f(0)/6)(k^2+4k+3/2) if χ_1^3 in {χ_j,bar(χ_j)}, ord χ_1>=7.
6. 2S_2+(f(0)/8)(k^2+4k+3/2) if χ_1^3 in {χ_j,bar(χ_j)}, ord χ_1=6.
7. 2S_1+(f(0)/6)(k^2+(7/2)k+1) if ord χ_1=2.
8. 2S_2+(f(0)/6)(k^2+(7/2)k+11/8) if ord χ_1=3.

S_1=sup_(t real) Re((1/4)F(-λ*+it)-kF(λ_1-λ*+it)); S_2=sup_(t real) Re(-(1/4)F(λ_1-λ*+it)).

Proof.
- Cases exhaustive and disjoint; by symmetry or renaming χ_1^m in {χ_j,bar(χ_j)} for m in {2,3} may be taken as χ_1^m=χ_j.
- Use [8, p. 306, line 2] with β*=1-λ*/𝓛 replacing β_1 (suggestion (5), p. 334); apply Lemma 2.1 for χ!=χ_0, [8, Lemma 5.3] for χ=χ_0.
- Choose A_2 separately in each of 8 cases => (3.5). [omitted: eight zero selections and expansions referred to [20, pp. 40–43], p. 12]

λ_2-bounds:
- j=2, λ*=λ_2, assume λ_2<=λ'; otherwise Tables 2–3 stronger.
- Cases 1–4,6,8 grouped (Table 4), 5 and 7 separately (Tables 5–6).
- [p. 13] Case 1: RHS (3.5) strictly monotone in λ_1, not necessarily λ_2. Suppose λ_1<=λ_12, λ_2 in [λ_2,old,λ_2,old+δ], δ>0, 2k>=k^2+1/2. Method of [8, p. 307]:

(3.6) -ε <= (k^2+1/2)(F(-λ_2,old-δ)-F(λ_12-λ_2,old-δ)-F(0))-(2k-(k^2+1/2))F(λ_12-λ_2,old)+(f(0)/6)(k^2+4k+3/2).

- Find γ with RHS<0, contradiction for small ε. Repeat for λ_2 in [λ_2,old+jδ,λ_2,old+(j+1)δ], j=1,2,...,floor((λ_2,new-λ_2,old)/δ). If λ_2>=λ_2,old by [8, Table 10,Lemma 9.4], then λ_1<=λ_12 => λ_2>λ_2,new.
- Use

(3.7) γ=0.42+λ_12, k=0.59+2λ_12/5, δ=0.0001.

- Cases 2,3,4,6,8: same parameters, use Lemma 2.2 for S_i<=C_i with s_1=λ_2,s_11=λ_2,old,s_12=λ_2,new,s_2=λ_1,s_21=λ_11,s_22=λ_12; Δ_1=0.015,Δ_2=0.007,Δ_t=0.015,x_1=7.
- Using C_1, check Case 1 bounds also hold for Case 2. Case 3: check D(Case 3)=2C_1+(f(0)/8)(k^2+4k+1) <= C_1+(f(0)/6)(k^2+4k+5/4)=D(Case 2), hence same bounds.
- [p. 14] Cases 4,6,8 analogous to Case 3; Table 4.

Table 4. χ_1 or ρ_1 complex, Cases 1–4,6,8.
|λ_1<=|λ_2>|λ_2,old=|C_1<=|C_2<=|
|---|---|---|---|---|
|0.36|1.69|0.903|0.0223|0.0152|
|0.38|1.69|0.887|0.0263|0.0181|
|0.40|1.69|0.871|0.0310|0.0214|
|0.42|1.69|0.856|0.0362|0.0252|
|0.44|1.67|0.842|0.0408|0.0287|
|0.46|1.59|0.829|0.0414|0.0297|
|0.48|1.52|0.816|0.0420|0.0307|
|0.50|1.45|0.803|0.0420|0.0315|
|0.52|1.39|0.791|0.0423|0.0324|
|0.54|1.31|0.780|0.0401|0.0317|
|0.56|1.23|0.769|0.0373|0.0305|
|0.58|1.13|0.759|0.0320|0.0274|
|0.60|1.04|0.749|0.0271|0.0245|
|0.62|0.96|0.739|0.0226|0.0216|
|0.64|0.88|0.730|0.0176|0.0182|
|0.66|0.82|0.721|0.0144|0.0156|
|0.68|0.76|0.712|0.0139|0.0126|

- Cases 5,7 analogous to 2; Case 5: γ=0.76+λ_12/2,k=0.84,δ=0.0001, Δ_1=0.01,Δ_2=0.007,Δ_t=0.01,x_1=7.

Table 5. χ_1 or ρ_1 complex, Case 5.
|λ_1<=|λ_2>|λ_2,old=|C_2<=|
|---|---|---|---|
|0.36|1.69|0.903|0.0664|
|0.38|1.69|0.887|0.0702|
|0.40|1.69|0.871|0.0742|
|0.42|1.69|0.856|0.0783|
|0.44|1.67|0.842|0.0799|
|0.46|1.56|0.829|0.0700|
|0.48|1.45|0.816|0.0606|
|0.50|1.36|0.803|0.0535|
|0.52|1.27|0.791|0.0465|
|0.54|1.19|0.780|0.0406|
|0.56|1.11|0.769|0.0348|
|0.58|1.04|0.759|0.0299|
|0.60|0.97|0.749|0.0249|
|0.62|0.91|0.739|0.0208|
|0.64|0.85|0.730|0.0167|
|0.66|0.79|0.721|0.0126|
|0.68|0.74|0.712|0.0092|

- Case 7: γ=0.61+λ_12/2,k=0.81,δ=0.0001,Δ_1=Δ_2=Δ_t=0.015,x_1=7; if λ_11>=0.70 use λ_2,old=λ_11 (no [8, Table 10] values). λ_1>=0.50 in Case 7 by [8,Lemma 9.5].

[p. 15] Table 6. χ_1 real, ρ_1 complex, Case 7.
|λ_1<=|λ_2>|λ_2,old=|C_1<=|
|---|---|---|---|
|0.54|1.43|0.780|0.0301|
|0.58|1.36|0.759|0.0276|
|0.62|1.28|0.739|0.0242|
|0.66|1.20|0.721|0.0206|
|0.70|1.11|0.704|0.0167|
|0.74|1.02|0.70|0.0128|
|0.78|0.93|0.74|0.0090|
|0.82|0.82|0.78|0.0070|

- Take minimum over applicable Tables 4–6 => Table 7.

Table 7. χ_1 or ρ_1 complex, all cases.
|λ_1<=|λ_2> (new)|λ_2> (old)|
|---|---|---|
|0.36|1.69|0.903|
|0.38|1.69|0.887|
|0.40|1.69|0.871|
|0.42|1.69|0.856|
|0.44|1.67|0.842|
|0.46|1.56|0.829|
|0.48|1.45|0.816|
|0.50|1.36|0.803|
|0.52|1.27|0.791|
|0.54|1.19|0.780|
|0.56|1.11|0.769|
|0.58|1.04|0.759|
|0.60|0.97|0.749|
|0.62|0.91|0.739|
|0.64|0.85|0.730|
|0.66|0.79|0.721|
|0.68|0.74|0.712|
|0.70|–|0.704|
|0.702|–|0.702|

§3.1.3. λ_3 for λ_1 in [0.52,0.62] and χ_1 or ρ_1 complex (improves part of [8, Table 9]).
- Lemma 3.2 with j=3. Example λ_1 in [0.54,0.56].
- Case 1: χ_1^2,χ_1^3 != χ_0,χ_3,bar(χ_3); λ*=min{1.28,1.11}=1.11 from Tables 2,7; γ,k of (3.7); RHS (3.5) without D monotone in λ_3,λ_1 so no δ needed => λ_3>1.160.
- Case 2: same γ,k and S_1,S_2 estimates calculated for Table 4 => λ_3>=1.167; also Cases 3,4 by Table 4 argument.
- [p. 16] Cases 5,6: χ_1^3 in {χ_3,bar(χ_3)} implies χ_1^3 not in {χ_2,bar(χ_2)} => Table 4 or 6 => λ_3>=λ_2>=min{1.36,1.23}=1.23. Same for 7,8.
- λ_3>=min{1.160,1.167,1.23}=1.160. Repeat => Table 8 (strict signs as printed).

Table 8. χ_1 or ρ_1 complex.
|λ_1<=|λ_3> all cases|λ_3> Case 1|λ_3> Cases 2,3,4|λ_3> Cases 5,6,7,8|λ*=|
|---|---|---|---|---|---|
|0.52|1.320|1.352|1.320|1.39|1.27|
|0.54|1.243|1.253|1.243|1.31|1.19|
|0.56|1.160|1.160|1.167|1.23|1.11|
|0.58|1.079|1.079|1.103|1.13|1.04|
|0.60|1.001|1.001|1.038|1.04|0.97|
|0.62|0.933|0.933|0.979|0.96|0.91|

§3.1.4. Lemma 3.3 (refines [8, Lemma 10.3]). There exists effectively computable q_0 such that for q>=q_0, if χ_1 complex, respectively χ_1 and ρ_1 both real, the following Table 9 respectively Table 10 holds. Each row is an implication from its interval and any additional condition to the strict lower bound.

Table 9. χ_1 complex.
|λ_1 in|additional condition|λ_3>|
|---|---|---|
|[0.62,0.64]|–|0.902|
|[0.64,0.66]|–|0.898|
|[0.64,0.66]|λ_2<=0.86|0.938|
|[0.66,0.68]|–|0.893|
|[0.66,0.68]|λ_2<=0.83|0.960|
|[0.68,0.72]|–|0.883|
|[0.68,0.72]|λ_2<=0.81|0.962|

Table 10. χ_1 and ρ_1 real.
|λ_1 in|λ_3>|
|---|---|
|[0.44,0.60]|1.175|
|[0.60,0.68]|1.078|
|[0.68,0.78]|0.971|

[p. 17] Proof.
- Start [8,(10.2)], use Lemma 2.1 and [8, Lemma 5.3], as in [8, Lemma 10.3].
- χ_1 complex, no χ_0 among characters of Σ_3 ([8,(10.3)]) => [8,(10.6)]:

(3.8) 0 <= F(-λ_1)-F(λ_3-λ_1)-F(λ_2-λ_1)-F(0)+(7/6)f(0)+ε.

- To extend (3.8) to χ_0 terms for χ_1 complex and λ_1 in [0.62,0.72], sufficient by analysis of altered terms:

(3.9) sup_(t real) Re(F(-λ_1+it)-2F(it)) <= f(0)/6.

- (3.9) <= Lemma 2.2 with s_1=λ_1 in [0.62,0.72],γ=1.25,Δ_1=0.03,Δ_2=0,Δ_t=0.03,x_1=6.
- γ=1.25; RHS (3.8) strictly increasing in λ_2,λ_3, and F(-λ_1)-F(λ_3-λ_1) strictly increasing in λ_1. If λ_1 in [λ_11,λ_12],λ_2<=λ_22,λ_3<=λ_32:

(3.10) -ε <= F(-λ_12)-F(λ_32-λ_12)-F(λ_22-λ_11)-F(0)+(7/6)f(0).

- For first row take λ_22=λ_32=0.902, (λ_11,λ_12)=(0.62+jδ,0.62+(j+1)δ), δ=0.0001, j=0,...,floor((0.64-0.62)/δ). RHS<0 for each => λ_1 in [0.62,0.64] implies λ_3>0.902. Analogous other rows, set λ_22=c when λ_2<=c.
- χ_1,ρ_1 both real: use [8,(10.2)] with β_2 replacing β_1. [p. 18] Treat K(β_2+it,χ) in Σ_2,Σ_3 for χ in {χ_0,χ_1} separately. Assume λ_2<=1.294 => λ'>=λ_2 by [8,Lemma 8.4], used for A_1,A_2 in Lemma 2.1.
- Case A: no χ_0 in Σ_3:

(3.11) -ε <= F(-λ_2)-F(λ_3-λ_2)-F(0)-F(λ_1-λ_2)+(9/8)f(0).

- Case B: at least one χ_0 in Σ_3 => (3.11) with additional RHS term

(3.12) +sup_(t real) Re(F(-λ_2+it)-F(λ_1-λ_2+it)-F(it))-(5/48)f(0).

- (3.12)<0 by Lemma 2.2, γ=1.04,s_1=λ_2,s_11=0.44,s_12=1.175,s_2=λ_1,s_21=0.44,s_22=0.80,Δ_1=Δ_2=Δ_t=0.03,x_1=6 => (3.11) valid in both cases.
- [omitted: treatment of exceptional character terms in (3.8)–(3.12), referred to [20, pp. 49–52], pp. 17–18]
- As in Table 9, for λ_2 in [λ_21,λ_22]:

(3.13) -ε <= F(-λ_22)-F(λ_32-λ_22)-F(0)-F(λ_12-λ_21)+(9/8)f(0).

- For first row λ_11=0.44,λ_12=0.60,λ_32=1.175, (λ_21,λ_22)=(0.44+jδ,0.44+(j+1)δ), δ=0.001,j=0,...,floor(δ^(-1)(λ_32-λ_11)). RHS<0 for all => λ_3>λ_32=1.175. Similarly other rows.

[p. 18] §3.1.5. Proof of Theorem 1.2 (refines [8, Lemma 9.5]).
- Assume χ_1 or ρ_1 complex. Use improved λ',λ_2 and [8,suggestion (2)] for ord χ_1<=5.
- Start [8,(9.16)] with β=β*=1-λ*/𝓛, λ*<=min{λ_2,λ'}. Standard method =>

(3.a) 0 <= 14379F(-λ*)-24480F(λ_1-λ*)+D+ε,

[p. 19] D given by cases:
- ord χ_1>=6: (46630/6)f(0).
- ord χ_1=5: (46630/8)f(0)+sup_(t real) Re(-1250F(λ_1-λ*+it)).
- ord χ_1=4: (45380/8)f(0)+sup_(t real) Re(1250F(-λ*+it)-6000F(λ_1-λ*+it)).
- ord χ_1=3: (40630/8)f(0)+sup_(t real) Re(6000F(-λ*+it)-16150F(λ_1-λ*+it)).
- ord χ_1=2: (30480/8)f(0)+sup_(t real) Re(1250F(-λ*+it)-6000F(λ_1-λ*+it))+sup_(t real) Re(14900F(-λ*+it)-30480F(λ_1-λ*+it)).
- Estimate suprema using s_11=s_12=λ*,s_21=λ_1,old,s_22=λ_1,assu,Δ_1=0,Δ_2=0.005,Δ_t=0.005,x_1=12. λ_1,old from [8,Lemma 9.5], assume λ_1<=λ_1,assu; λ* from Tables 2,7 (3,6 for order 2). C upper bound of supremum (sum of two for order 2). Contradiction in (3.a) gives Table 11.
- [omitted: explicit expansions producing (3.a) and D, not supplied in the paper, pp. 18–19]

Table 11. χ_1 or ρ_1 complex.
|ord χ_1|λ_1>λ_1,new=|λ_1,old=|λ_1,assu=|λ*=|γ=|C<=|
|---|---|---|---|---|---|---|
|>=6|0.440|0.364|0.44|1.67|1.00|–|
|5|0.493|0.397|0.50|1.36|0.90|120|
|4|0.478|0.348|0.48|1.45|0.82|235|
|3|0.498|0.389|0.50|1.36|0.82|290|
|2|0.628|0.518|0.66|1.20|0.70|58|

- Theorem 1.2 for χ_1 or ρ_1 complex <= Table 11; for χ_1 and ρ_1 real <= [8,Lemmas 8.4,8.8].

[p. 20] §3.2.1. Lemma 3.4 (weighted generalization of [8,Lemma 11.1], suggestion (7)). δ,c_1,c_2>0, λ_0=(1/3)loglog 𝓛, u=1/3+2c_1,v=1/3+2c_1+c_2,x=2/3+3c_1+c_2. Let w_1:R_(>=0)->R continuous, continuously differentiable on [0,v) and (v,inf); suppose 1 << w_1(t) << 1 and w_1'(t) << 1 with absolute implicit constants. For q>=q_0(δ,c_1,c_2,w_1):

(3.14) sum_(1<=k<=N(λ_0)) (int_u^x w_1(t)^2 exp(2λ^(k)t) dt)^(-1) <= (1+δ)/(c_1 c_2^2) int_u^x w_1(t)^(-2) min{t-u,v-u} dt.

Proof.
- w_1≡1 recovers [8,Lemma 11.1]. Introduce w_1 in a_(nχ), b_n of [8,(11.11),(11.12)] as suggested in [8,p. 335].
- For all ε>0, q>=q_0(ε), establish the modified estimates

(3.15) sum_(n>=1) a_(nχ) bar(a_(nχ')) << w_χ^(1/2) w_(χ')^(1/2) 𝓛^(-1) (χ!=χ').

(3.16) sum_(n>=1) |a_(nχ)|^2 <= w_χ(1+ε)/c_1 int_u^x w_1(t)^2 exp(2(1-Re ρ(χ))𝓛t) dt.

[p. 21]

(3.17) sum_(n>=1) |b_n|^2 <= (1+ε)/(v-u)^2 int_u^x w_1(t)^(-2) min{t-u,v-u} dt.

- Choose w_χ=(c_1^(-1) int_u^x w_1(t)^2 exp(2(1-Re ρ(χ))𝓛t) dt)^(-1).
- (3.14) follows from these three estimates and w_χ as in [8,Lemma 11.1].
- [omitted: explicit modified definitions and lengthy proofs of (3.15)–(3.17), referred to [20, §3.6], pp. 20–21]

§3.2.2. Lemma 3.5 (generalizes [8,Lemma 12.1]; suggestion (9)). ε,γ,λ,λ_11>0, λ_11<=λ<=2, assume λ_1>=λ_11 and F(λ-λ_11)>f(0)/6 for chosen γ. Also constants λ_0>=0, N_0 in N_0, λ_0<=λ,N_0<=10000, and N(λ_0)>=N_0. Then for q>=q_0(ε,f),

(3.18) ((N(λ)-N_0)F(λ-λ_11)+N_0F(λ_0-λ_11)-N(λ)f(0)/6)^2 <= N(λ)F(-λ_11)(F(-λ_11)+(N(λ)-1)f(0)/6)+ε.

Proof.
- Incorporate N(λ_0)>=N_0 in [8,Lemma 12.1]; [8,p. 336] mentions case N(1)>=5 without proof and with misprint; N_0=0 recovers [8,Lemma 12.1]. [omitted: derivation referred to [20, pp. 64–65], p. 21]
- For upper bounds on N(λ) fix λ,λ_11,λ_0,N_0, ε=10^(-7), γ=0.975+0.525λ-0.550λ_11-0.014 N_0(λ-λ_0) (nearly optimal).

(3.19) h(N)>=0,

where h quadratic in N by (3.18), leading coefficient negative if (F(λ-λ_11)-f(0)/6)^2>F(-λ_11)f(0)/6.
- [p. 22] If h has two real roots h_1<=h_2, N(λ)<=floor(h_2). Used in §4.2.

[p. 22] §4.1. Notation for Lemma 4.1 ([8, §§13,15]). L,K,θ,R,Λ positive. Here f,F differ from (2.3),(2.5).
- f(x)=0 for x<=L-2K; x-(L-2K) for L-2K<=x<=L-K; L-x for L-K<=x<=L; 0 for x>=L [8,p. 324].
- F(z)=int_0^inf exp(-zx)f(x) dx=exp(-(L-2K)z)((1-exp(-Kz))/z)^2 [8,p. 324].

(4.1) F_2(z)=((1-exp(-Kz))/z)^2.

Σ=sum_(p≡a mod q) (log p)/p f(log p/𝓛); R~={σ+it: 1-R/𝓛<=σ<=1, |t|<=R/𝓛}.

(4.2) w_1(t)=exp(-θt/2) min{t-u+10^(-7),v-u+10^(-7)}^(1/4) (t in [u,inf)).

(4.3) w(s)=(int_u^x w_1(t)^2 exp(2st) dt)^(-1).

(4.4) B(λ)=(1-exp(-2Kλ))/(6K^2 λ)+(2Kλ-1+exp(-2Kλ))/(2K^2 λ^2).

A(χ_1)=(exp(-(L-2K)λ_1)-exp(-(L-2K)λ'))(B(λ')-α(χ_1)K^(-2)F_2(λ')) if ρ_1 in R~; 0 otherwise.

(4.5) α(χ_1)=2 if χ_1 real and ρ_1 complex; 1 otherwise.

(4.6) n(χ_1)=2 if χ_1 complex; 1 if real.

[p. 23]

(4.7) C(λ)=w(λ)(exp(-(L-2K)λ)B(λ)/w(λ)-exp(-(L-2K)Λ)B(Λ)/w(Λ)).

λ*_3=min(Λ,λ_3).

(4.8) Λ_r=Λ-0.001r.

s=floor(1000(Λ-λ*_3)); λ*_1=λ_1 if ρ_1 in R~, λ' otherwise.
T'=max{0,n(χ_1)(C(λ*_1)-A(χ_1))}+(2-n(χ_1))C(λ*_3).
If ρ' absent, λ'=inf,C(inf)=0; also w(inf)=0.

(4.9) N(Λ_j)<=N_0(Λ_j) for j=0,...,s, with explicit N_0(Λ_j) from §3.2.2.

For constant R=R(ε) and L>3+2K, [8,Lemma 13.2]:

(4.10) K^(-2) ϕ(q)Σ/𝓛 >= 1-K^(-2) sum_(χ!=χ_0) sum_(ρ in R~) |F((1-ρ)𝓛)|-ε.

- Aim: show RHS positive => Σ>0 => prime <=q^L. Missing zeros give better bounds; if ρ_1 absent (4.10) gives L=3+δ for every δ>0.
- Variations on [8,Lemma 15.1]: explicitly include ρ_1 not in R~ and ρ' absent; use Lemma 3.4 with (4.2) and (4.3) in place of [8,Lemma 11.1] and [8,p. 329] w(s); step 0.001 rather than 0.025.

Lemma 4.1 (variation of [8,Lemma 15.1]). With notation of §4.1 and Lemma 3.4, let λ_1>=0.348 and L,K,θ,c_1,c_2,Λ,ε>0, L-2K>max{3,2x}. Then there exists an effectively computable constant q_0 depending on all chosen constants such that

[p. 24]

(4.11) K^(-2) sum_(χ!=χ_0) sum_(ρ in R~) |F((1-ρ)𝓛)| <= exp(-(L-2K)Λ)B(Λ)/(c_1 c_2^2 w(Λ)) int_u^x w_1(t)^(-2) min{t-u,v-u} dt + max{2C(λ_2),0} + max{(N_0(Λ_s)-4)C(λ*_3),0} + sum_(r=0..s-1)(N_0(Λ_r)-N_0(Λ_(r+1))) C(Λ_(r+1)) + T' + ε.

Proof.
- Adapt deduction of [8,Lemma 15.1] with three variations above. [omitted: detailed deduction of (4.11), referred to [20, §4.1], p. 23]

[p. 24] Proof of Theorem 1.1, continued §4.1. Show RHS (4.11) strictly <1 to use (4.10) (take sufficiently small ε).

(4.12) λ_1 in [λ_11,λ_12], 0<λ_11<=λ_12<=inf.

(4.13) λ'>=λ'_11, λ_2>=λ_21, λ_3>=λ_31 from §3 and/or [8].

(4.14) L=5.18, K=0.32, θ=1.15, c_1=0.11, c_2=0.27.

(4.15) Λ=max{λ_31,floor(1000(1.08+0.35λ_11))/1000}, ε=10^(-7).

(4.16) λ*_31=min{λ_31,Λ}, s=floor(1000(Λ-λ*_31)).

- Monotonicity ([20,p. 74]) gives upper bound W for RHS (4.11):

(4.17) W=exp(-(L-2K)Λ)B(Λ)/(c_1 c_2^2 w(Λ)) int_u^x w_1(t)^(-2) min{t-u,v-u} dt + max{2C(λ_21),0} + max{(N_0(Λ_s)-4)C(λ*_31),0} + sum_(r=0..s-1)(N_0(Λ_r)-N_0(Λ_(r+1))) C(Λ_(r+1)) + (2-n(χ_1))C(λ*_31)+n(χ_1)D+10^(-7),

[p. 25]

(4.18) D=max{0,C(λ'_11), exp(-(L-2K)λ'_11) max{0,B(λ_11)-α(χ_1)K^(-2)F_2(λ_11)} - exp(-(L-2K)Λ)B(Λ)w(λ_12)/w(Λ) + α(χ_1)K^(-2)F_2(λ_11)exp(-(L-2K)λ_11)}.

- [omitted: detailed monotonicity reduction referred to [20,p. 74], p. 24]
- In each case (4.12) plus any extra assumptions, use (4.14),(4.15),(4.1)–(4.8),(4.16)–(4.18), Lemma 3.5 for (4.9), Tables 2–11 and [8] for (4.13); W<1 proves the case.

§4.2. Discussion of three cases.
- §4.2.1 Case 1: χ_1,ρ_1 both real. λ_1<0.348 => L=4.9 by [8,Lemma 14.2].
- λ_1 in [0.348,0.40]=[λ_11,λ_12] => λ'>=2.108,λ_2>=1.29 by [8,Tables 4,7]; λ_3>=max{λ_21, Table 10 bound,0.857 ([8,Lemma 10.3])}=1.29 (use available estimates; default λ_11 if none for λ',λ_2,λ_3). s=0,C(Λ)=0 => no N(λ) bounds needed. Compute W<0.85<1.
- λ_1 in [0.40,0.42] => λ'>=2.030,λ_2>=1.18,λ_3>=1.18.
- Introduce further split (used for all subsequent cases except when χ_3 complex and λ_1 in [0.44,0.54], as printed). Choose λ_0=1.19. Lemma 3.5 with N_0=0,λ_1>=λ_11 => N(λ_0)<=55 by §3.2.2. Compute 52 cases N(λ_0) in [0,4], N(λ_0)=5,6,...,54,55.
- In each N(λ_0) in [N_min,N_max] with natural endpoints (usually equal), for Λ_r<=λ_0 take min{N_max,bound from Lemma 3.5 with N_0=0}; for Λ_r>λ_0 use Lemma 3.5 with N_0=N_min. [p. 26] All 52 W<1.
- Repeat for λ_1 in [0.42,0.44],[0.44,0.60],[0.60,0.68],[0.68,0.78],[0.78,inf): all W<1 => Case 1.
- §4.2.2 Case 2: χ_1 real,ρ_1 complex. Same method, λ_0=1.05 always, λ_1>=0.628 by Table 11. Intervals [0.628,0.74],[0.74,0.78],[0.78,inf); Tables 3,7 for λ',λ_2, λ_31=max{λ_21,0.857}. W<1 in each => Case 2.
- §4.2.3 Case 3: χ_1 complex, λ_1>=0.44 by Table 11. Intervals [0.44,0.54],[0.54,0.58],[0.58,0.60],[0.60,0.62],[0.62,0.64],[0.64,0.66],[0.66,0.68],[0.68,0.72],[0.72,0.84],[0.84,inf).
- λ_0=1.12 for λ_11 in {0.44,0.54,0.58}; 1.04 for λ_11 in {0.60,0.62,0.64}; 1.07 for λ_11 in {0.66,0.68}; 1.02 for λ_11 in {0.72,0.84}.
- By Table 9, additionally split λ_1 in [0.64,0.66] at λ_2<=0.86 vs λ_2>0.86; [0.66,0.68] at 0.83; [0.68,0.72] at 0.81. Include Case 1-type split mentioned above. All W<1 => Case 3.
- [note: p. 25 names χ_3 complex as the exception to the additional split, whereas §4.2.3 treats χ_1 complex; the wording is retained, not resolved.]
- [omitted: individual numerical W values, density bounds and case inputs beyond the examples above, not printed in pp. 25–26.]
- All cases => Theorem 1.1 (4.10),(4.11); effective constants inherited from bounds and finite case analysis.

## Computations

[p. 3] Computer calculations in Maple on a standard home computer. No running times, hardware specifications, source code, or precision/rounding certification given in this paper. [omitted: numerical evaluation implementation and timing, not reported, p. 3]

[p. 6]–[p. 8] Lemma 2.2: for t>=x_1 analytic decreasing tail; grid (2.14) for finite interval with spacing Δ_1,Δ_2,Δ_t; exact form (2.5) and derivative-bound errors (2.16)–(2.19). All explicit ranges, spacings, γ,k and output C in §3.1.1–3.1.5 above. For λ_2 test each successive interval of width 0.0001 in (3.6); for Table 9 use width 0.0001 in (3.10), Table 10 width 0.001 in (3.13). Tables 2–11 record the paper's outputs, not independent recalculations.

[p. 21]–[p. 26] For N(λ), solve quadratic inequality (3.19) for integer N with ε=10^(-7) and the given γ; then evaluate (4.17) with density mesh 0.001, parameters (4.14)–(4.16), stated intervals and conditional splits in §4.2. The paper reports W<0.85 in the first real case, all other relevant W<1; no full list of computed W. No independent rerun is claimed here.

## Remarks

[p. 2] Remark following Theorem 1.2. [8,Theorem 1,p. 268] gives c=0.348 instead of c=0.440; Liu–Wang [14,pp. 345–346] give c=0.364 by a small variation of [8].

[p. 2] Of the nine suggestions of [8, pp. 332–337], uses (2),(5),(7),(9), chiefly (2); other five give too small an improvement to L to be discussed. [omitted: application of other five suggestions, not discussed in paper, p. 2]

[p. 3] Remark. Test calculations indicate increasing the computer calculations towards infinity would give about L=5.13.

[p. 11] Most of the gain from L=5.5 to 5.18 comes from the better λ_2 and λ_3 estimates (Lemma 3.2).

[p. 28] Blank final PDF page; article occupies physical pages 1–27 (printed pp. 65–91).

## Cites

[p. 27] [8] Heath-Brown 1992, Zero-free regions for Dirichlet L-functions, and the least prime in an arithmetic progression, Proc. London Math. Soc. (3) 64, 265–338: base proof, Lemmas 2.5, 5.2, 5.3, 6.1, 7.2, 8.4, 8.8, 9.2, 9.4, 9.5, 10.3, 11.1, 12.1, 13.2, 14.2, 15.1; Conditions 1–2; trigonometric inequalities, tables, zero labeling, density and final weighted prime sum; suggestions (2),(5),(7),(9).

[14] Liu and Wang 1998, A numerical bound for small prime solutions of some ternary linear equations, Acta Arith. 86, 343–383: earlier c=0.364 (comparison in Remark).

[20] Xylouris 2009, On Linnik's constant, arXiv:0906.2749v1: longer proof, Lemma 2.4, §3.1, §§3.2.1–3.2.3, pp. 38–43,49–52, §3.6, pp. 64–65, §4.1,p. 74; full derivations deferred by this article.
