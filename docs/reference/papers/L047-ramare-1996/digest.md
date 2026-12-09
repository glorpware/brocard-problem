L047 | pp 1-29 of 29 | done

# Primes in arithmetic progressions

## Results

[p. 2] **Theorem 1.** For every triple (k, ε, x0) in Table 1 and every l coprime to k, for x >= x0,
- max_(1<=y<=x) |θ(y;k,l) - y/φ(k)| <= εx/φ(k);
- max_(1<=y<=x) |ψ(y;k,l) - y/φ(k)| <= εx/φ(k).

Examples, in the order x0 = 10^10, 10^13, 10^30, 10^100:
- k = 1: 0.000213, 0.000015, 0.000001 (first three).
- k <= 13: 0.004560, 0.002657, 0.002478, 0.002020.
- k <= 72: 0.023269, 0.011310, 0.010484, 0.008672.

[p. 2] **Theorem 2.** For all k in Table 1, all l coprime to k and uniformly for 1 <= x <= 10^10,
- max_(1<=y<=x) |θ(y;k,l) - y/φ(k)| <= 2.072 sqrt(x);
- max_(1<=y<=x) |ψ(y;k,l) - y/φ(k)| <= 1.745 sqrt(x).

For x0 <= x <= 10^10 use ε = 2.072 φ(k)/sqrt(x0) in the form of Theorem 1. For k = 5 or k >= 7 (within Table 1), 1.745 may be replaced by 1.000, and for k = 1 by sqrt(2). Table 2 gives individual constants.

[p. 12] **Theorem 3.6.2.** For χ of conductor k, R = 9.645908801, every zero β+iγ of L(s,χ) with |γ| >= 1000 satisfies

1-β >= 1/(R log(k|γ|/4.1718) - 3.2356 sqrt(log(k|γ|/4.1718))).

[p. 13] **Theorem 3.6.3.** For χ of conductor k and H >= 1000, every zero β+iγ of L(s,χ) with |γ| >= H satisfies

1-β >= 1/(R log(k|γ|/C1(χ))),

where C1(χ) = C1(χ,H) = C1 exp((1/R) * ((α/x)/sqrt(Δ) + Gbar(1+Δ)/x^2)/(1+(α/sqrt(w))*sqrt(Δ)+Δ Gbar(1+Δ)/(x sqrt(w)))),

Δ = 1/(xR log(kH/C1)), Gbar as in (3.6.7), Dbar = D*(k,1+Δ) by (3.4.3); R, C1, α, w, x as in §3.6.

[p. 20] **Theorem 4.3.2.** Let k >= 1 be an integer and H >= 1000 real such that every L-function of modulus k satisfies GRH(H). Put C = C1(χ0,H) for the trivial character χ0; let x0 be real with R log^2(H/C) >= log(x0), m >= 2 integer, and δ real with 0 < δ < (x0-2)/(mx0). For every x >= x0,

φ(k)/x * max_(1<=y<=x) |ψ(y;k,l)-y/φ(k)| <= Z̃,

Z̃ = ((1+(1+δ)^(m+1))^m/δ^m)*(φ(k)/2)*(Ã+B̃+(C̃+D̃)/sqrt(x0)) + (1+mδ/2)*φ(k) Ẽ(H)/sqrt(x0) + mδ/2 + R̃,

where Ã,B̃,C̃,D̃ are from Lemma 4.1.3 with C1(χ) replaced by C, Ã estimated by Lemma 4.2.1, Ẽ(H) from Lemma 4.1.2 and R̃ from (4.3.2) with x=x0. With Δ̃ = φ(k)(1.0012 x0^(-1/2)+3 x0^(-2/3)), Z̃+Δ̃ bounds φ(k)/x * max_(1<=y<=x)|θ(y;k,l)-y/φ(k)|.

[p. 22] **Theorem 5.1.1.** Let k >= 1 be an integer. For each χ modulo k let H_χ >= 1000 with GRH(H_χ) for L(s,χ), H_χ = H_(χ̄) for all χ, C1(χ) = C1(χ,H_χ). Let x0 >= 10 be real with 2R log^2(dH_χ/C1(χ)) >= log(x0) for each d | k and χ of conductor d. Let m be a positive integer and δ real with 0 < δ < (x0-2)/(mx0). For each χ of conductor d, Ã_χ,B̃_χ,C̃_χ,D̃_χ are from Lemma 4.1.3 computed with d and H_χ. Let Ẽ_χ be a tabulated upper bound for sum_(ρ in Z(χ), |β|<=H_χ) 1/|ρ| [note: the printed subscript is |β|, not |γ|]; R̃ as in Theorem 4.3.1. Then for x >= x0,

ε(ψ,x,k) <= Z̃ = (1/2)A(m,δ) sum_χ [Ã_χ+B̃_χ+(C̃_χ+D̃_χ)/sqrt(x0)] + (1+mδ/2)/sqrt(x0) * sum_χ Ẽ_χ + mδ/2 + R̃.

[p. 24] With Δ̃ = φ(k)(1.0012 x0^(-1/2)+3 x0^(-2/3)), ε(θ,x,k) <= Z̃+Δ̃.

[p. 25] **Theorem 5.2.1.** For all k in Table 1, uniformly for 0 <= x <= 10^10 (l coprime to k),
- |θ(x;k,l)-x/φ(k)| <= 2.072 sqrt(x);
- |θ(x;k,l)-(x-N(k,l)sqrt(x))/φ(k)| <= 1.174 sqrt(x);
- |ψ(x;k,l)-x/φ(k)| <= 1.745 sqrt(x).
If k=5, k>=7 or x>=224 then |ψ(x;k,l)-x/φ(k)| <= sqrt(x); for k=1,3,4 this holds if x>=14.

## Notation

[p. 1] p prime, x>=0 real; φ Euler's totient; (k,l) gcd; l coprime to modulus k in progression estimates; Λ von Mangoldt function. θ(x;k,l)=sum_(p<=x,p≡l mod k) log(p), ψ(x;k,l)=sum_(n<=x,n≡l mod k) Λ(n). θ(x),ψ(x) denote modulus 1. Bounds of type (1-ε)x/φ(k) <= θ(x;k,l) <= ψ(x;k,l) <= (1+ε)x/φ(k) for all k<=72, all composite k<=112, and 48 other moduli.

[p. 3] ρ=β+iγ always a nontrivial zero (0<β<1), Z(χ) the zeros of L(s,χ) in that strip, unchanged by induction of characters. GRH(H), H>=0 real: every ρ with |γ|<=H has β=1/2. In §3 and Lemmas 4.1.1–4.2.4 k denotes conductor, not necessarily modulus. χ0 is trivial (conductor 1); χ_m denotes primitive character inducing χ^m (conductor k_m) in §3.4. χ̄ conjugate. Re, Im real and imaginary parts; log natural logarithm. A tilde denotes the paper's error quantities, and Gbar,Dbar,mbar,fbar its barred quantities.

[p. 22] (5.1) ε(θ,x,k)=max_((l,k)=1) φ(k)/x * max_(1<=y<=x)|θ(y;k,l)-y/φ(k)|; ε(ψ,x,k) analogously.

[p. 25] N(k,l) = # {a: 0<=a<k, a^2≡l (mod k)}. Distinct from N(T,χ), the zero count of Lemma 4.1.1.

## Proofs

[p. 2] §1. Theorems 1 and 2: proofs in §5 below. Main analytic chain: finite GRH verification + high-zero free region + smoothed explicit formula; finite sieve covers the remaining range.

[p. 3] §2. **Theorem 2.1.1.** Every L-function of a Dirichlet character of conductor k<=13 satisfies GRH(10000); every L-function of a Dirichlet character with conductor in {k<=72}, {k<=112,k not prime}, or {116,117,120,121,124,125,128,132,140,143,144,156,163,169,180,216,243,256,360,420,432} satisfies GRH(2500).
- These are the finite computations of [10]; its Tables 1,5 give sharper per-modulus heights and bounds for sum_(ρ in Z(χ),|γ|<=H) 1/|ρ|.
- ζ(s) satisfies GRH(545439823.215) <= [2].
- For H=12030, sum_(ρ,|γ|<=H) 1/|ρ| <= 9.056 <= Lehman, [9].

[p. 3] §3. Zero-free regions. s=σ+it, s1=σ1+it, |t|>=1000, subject to
(3.1) 1<σ<=(1+sqrt(2))/2<=σ1<=(1+sqrt(5))/2; sqrt(σ(σ-1))+sqrt(σ1(σ1-1))=1.
[p. 4] κ(σ)=(1+(4/5)sqrt(σ-1))/sqrt(5); 1/sqrt(5)<=κ(σ)<=0.61004, σ>=κ(σ)σ1. These σ,σ1 restrictions hold throughout.
(3.2) f(t,χ)=Re sum_(n>=1) Λ(n)(n^(-σ)-κ(σ)n^(-σ1))χ(n)n^(-it).
(3.3) ε1=0.0067, ε2=10^(-6); a0=11.1859355312082048, a1=19.073344004352, a2=11.67618784, a3=4.7568, a4=1; A=a1+a2+a3+a4=36.506331844352.

[p. 4] §3.1. **Lemma 3.1.1 (Stechkin).** For complex z with 0<=Re z<=1, F(s,z)=Re(1/(s-z)+1/(s-(1-z̄))), one has F(s,z)>=κ(σ)F(s1,z). If also Im z=Im s, 1/2<=Re z<=1 and S(σ)=-1/σ+κ(σ)(1/σ1+1/(σ1-1)), then -Re(1/(s-(1-z̄)))+κ(σ)F(s1,z)<=S(σ).
- First inequality <= [12], English translation p.132 top line.
- For z=β+it the second LHS is -1/(σ-1+β)+κ(σ)(1/(σ1-β)+1/(σ1-1+β)); both terms increase for 1/2<=β<=1 => evaluate β=1.
- On 1<=σ<=1.062, Δ=σ-1: S(σ)=2sqrt(Δ)+(86/25)Δ+O(Δ^(3/2)), implied constant 18; 2sqrt(Δ)+3Δ<=S(σ)<=2sqrt(Δ)+5Δ (unused).

[p. 5] §3.2. **Lemma 3.2.1.** For 0<=a<=2, ε1=0.0067, ε2=10^(-6), |t|>=1000,
(1/2)Re((Γ'/Γ)((s+a)/2)-κ(σ)(Γ'/Γ)((s1+a)/2)) <= ((1-κ(σ))/2)(log(|t|/2)+ε1-10ε2).
- For z=x+iy, x>0, real part of Γ'/Γ invariant under conjugation <= [4, Lemma 2].
(3.2.1) Re((Γ'/Γ)((z+a)/2))=log(|y|/2)+(1/2)log(1+((x+a)/y)^2)-(x+a)/((x+a)^2+y^2)+Θ(y),
where |Θ(y)|<=(1/|y|)(π/2-arctan((x+a)/|y|))<=|π/(2y)|.
- Substitute s,s1, σ>=κ(σ)σ1 => -(σ+a)/((σ+a)^2+t^2)+κ(σ)(σ1+a)/((σ1+a)^2+t^2)<=0.
- (1/4)log(1+((σ+a)/t)^2)<=2.58/t^2; (1/2)(1+κ(σ))Θ(t)<=1.26453/|t|.
- (1-κ(σ))/2>=0.19498, |t|>=1000 => claim.

[p. 5] §3.3. Here f(t,χ) takes primitive χ.
**Lemma 3.3.1.** If χ0 is trivial and E(σ)=1.08699+1.40018 sqrt(σ-1)+1.86576(σ-1)+2.32244(σ-1)^(3/2), then for 1<σ<=1.062, f(0,χ0)<=1/(σ-1)-E(σ).
- [4, Lemma 3]: for complex z,
(3.3.1) -(ζ'/ζ)(z)=1/(z-1)-(log π)/2+(Γ'/2Γ)((z+2)/2)-sum_(ρ in Z(χ0))1/(z-ρ),
sum over ρ interpreted as lim_(T->inf) sum_(|γ|<=T).
- |γ|>=10>=σ-β for zeros of ζ =>
(3.3.2) (σ-β)/((σ-β)^2+γ^2)>=(1-β)/((1-β)^2+γ^2).
[p. 6]
- f(0,χ0)=-(ζ'/ζ)(σ)+κ(σ)(ζ'/ζ)(σ1)<=1/(σ-1)-(log π)/2+(Γ'/2Γ)((σ+2)/2)-Re sum_(ρ in Z(χ0))1/(1-ρ)+κ(σ)(ζ'/ζ)(σ1) <= (3.3.1),(3.3.2).
- (Γ'/2Γ)((σ+2)/2)<=1-C0/2-log 2+(π^2/8-1)(σ-1), C0≈0.5772156649 Euler's constant <= [4, Lemma 3 proof].
(3.3.3) sum_ρ 1/(1-ρ)=sum_ρ 1/ρ=-(1/2)log π-log 2+1+C0/2 <= [1, §76 pp.316–317].
(3.3.4) E(σ)=C0-(π^2/8-1)(σ-1)+κ(σ)(-(ζ'/ζ)(σ1)).
- -(ζ'/ζ)(σ1) nonnegative decreasing; as σ->1+, σ1->(1+sqrt(5))/2 from below. Δ=σ-1:
σ1=(1+sqrt(5)*sqrt(1-(8/5)Δ^(1/2)+(4/5)Δ-(4/5)Δ^(3/2)+((4/5)Δ^2+(1/5)Δ^(5/2))-...))/2.
- For 0<=Δ<=0.062, series inside radical alternating with decreasing terms => σ1<=(1+sqrt(5)*sqrt(1-(8/5)Δ^(1/2)+(4/5)Δ))/2.
- Expand sqrt => σ1<=(1+sqrt(5)*(1-(1/2)((8/5)Δ^(1/2)-(4/5)Δ)-(1/8)((8/5)Δ^(1/2)-(4/5)Δ)^2))/2 <= (1+sqrt(5)*(1-(4/5)Δ^(1/2)+(4/25)Δ))/2.
- (1+sqrt(5))/2-σ1 >= (2/sqrt(5))Δ^(1/2)-(2/(5sqrt(5)))Δ.
- Taylor coefficients of -(ζ'/ζ) at (1+sqrt(5))/2 alternate; B0>=1.13991, -B1>=2.48089, B2>=4.20397, -B3>=6.84664 <= Euler–Maclaurin calculation of ζ derivatives.
[p. 7]
- -(ζ'/ζ)(σ1)>=1.13991+2.48089(2sqrt(Δ)/sqrt(5)-2Δ/(5sqrt(5)))+4.20397(2sqrt(Δ)/sqrt(5)-2Δ/(5sqrt(5)))^2+6.84664(0.84988sqrt(Δ))^3 >=1.13991+2.21897sqrt(Δ)+2.91938Δ+2.85764Δ^(3/2) for 0<=Δ<=0.062.
- (3.3.4) >=1.08699+1.40018Δ^(1/2)+1.86576Δ+2.32244Δ^(3/2); use this polynomial as E in the lemma.

[p. 7] **Lemma 3.3.2.** If χ has conductor k, |t|>=1000 and ε1=0.0067, then
f(t,χ)<=((1-κ(σ))/2)(log(k|t|/(2π))+ε1)-Σ' Re(1/(s-ρ)+1/(s-(1-ρ̄))-κ(σ)/(s1-ρ)-κ(σ)/(s1-(1-ρ̄))),
where Σ' sums zeros of L(s,χ) with β>=1/2, β=1/2 weighted 1/2.
- k=1:
(3.3.5) f(t,χ0)=Re(1/(s-1)-κ(σ)/(s1-1))+(1/2)Re((Γ'/Γ)((s+2)/2)-κ(σ)(Γ'/Γ)((s1+2)/2))-((1-κ(σ))/2)log π-(1/2)sum_(ρ in Z(χ0))(F(s,ρ)-κ(σ)F(s1,ρ)).
- Last sum with 1/2 becomes Σ'(F(s,ρ)-κ(σ)F(s1,ρ)) <= functional equation; Re(1/(s-1)-κ(σ)/(s1-1))<=(σ-1)/t^2<=ε2; (1-κ(σ))/2>=0.19498 => Lemma 3.2.1.
- k>1: f(t,χ)=((1-κ(σ))/2)log(k/π)+(1/2)Re((Γ'/Γ)((s+a)/2)-κ(σ)(Γ'/Γ)((s1+a)/2))-Σ'(F(s,ρ)-κ(σ)F(s1,ρ)), a=(1-χ(-1))/2 <= [4, Lemma 5]; no pole at s=1. Apply Lemma 3.2.1.

[p. 8] **Lemma 3.3.3.** If χ has conductor k, |t|>=1000, ε1=0.0067, then f(t,χ)<=((1-κ(σ))/2)(log(k|t|/(2π))+ε1). If t=γ for a zero ρ=β+iγ with β>1/2, then f(t,χ)<=((1-κ(σ))/2)(log(k|t|/(2π))+ε1)-1/(σ-β)+S(σ).
- Drop nonnegative paired terms, retaining the specified zero in the second case <= Lemmas 3.1.1, 3.3.2.

[p. 8] §3.4. χ primitive of conductor k, χ_m primitive associated to χ^m of conductor k_m; for p | k and v_p(p)=1:
(3.4.1) c_p(σ)=1/(p^σ-1)-κ(σ)/(p^σ1-1); D_p(k,σ,χ)=a0 c_p(σ)+sum_(1<=m<=4,p ∤ k_m) a_m [((1-κ(σ))/2)v_p(k/k_m)-c_p(σ)].
D(k,σ,χ)=sum_(p|k) log(p)D_p(k,σ,χ).
(3.4.2) D*_2(σ)=5.99 c_2(σ), D*_3(σ)=5.467 c_3(σ), D*_p(σ)=a0 c_p(σ) for p>=5.
(3.4.3) D*(k,σ)=sum_(p|k) log(p)D*_p(σ).

**Lemma 3.4.1.** c_p(σ)>0 and decreases with p or σ.
- Direct (paper: easy).

**Lemma 3.4.2.** (1-κ(σ))/c_2(σ)-1>=-0.298; (1-κ(σ))/(2c_3(σ))-1>=-0.328; (1-κ(σ))/2-c_5(σ)>=0.
- For σ^-<=σ<=σ^+, (1-κ(σ^+))/2-c_5(σ^-) <= (1-κ(σ))/2-c_5(σ) <= (1-κ(σ^-))/2-c_5(σ^+).
- Split [1,(1+sqrt(2))/2] into 10000 parts; endpoint bounds give third inequality; same method for first two.

[p. 9] **Lemma 3.4.3.** For each p | k, D_p(k,σ,χ)>=D*_p(σ).
- k_1=k; for p>=5, c_5>=c_p and Lemma 3.4.2 gives D_p(k,σ,χ)=a0 c_p+sum_(m=2..4,p ∤ k_m) a_m[((1-κ)/2)v_p(k/k_m)-c_p]>=a0 c_p=D*_p.
- p=2,3 analogous; if p=2 and p ∤ k_m then v_p(k/k_m)>=2. Constants in D*_2,D*_3 from a0-0.298(a2+a3+a4), a0-0.328(a2+a3+a4), respectively.

**Corollary 3.4.4.** For 1<=σ<=(1+sqrt(2))/2, D(k,σ,χ)>=D*(k,σ); D* decreases with σ there and a0 sum_(p|k) log(p)/(p-1)>=D*(k,σ)>=0.
- Sum Lemma 3.4.3, use Lemmas 3.4.1–2 and (3.4.1)–(3.4.3).

**Lemma 3.4.5.** With preceding notation, f(0,χ0)=f(0,χ^0)+sum_(p|k) log(p)c_p(σ), and f(t,χ_m)>=f(t,χ^m)-sum_(p|k,p ∤ k_m) log(p)c_p(σ).
- For real t, f(t,χ_m)=f(t,χ^m)+sum_(p|k,p ∤ k_m) log(p) sum_(n>=1) Re(χ_m(p^n)/p^(int))(p^(-nσ)-κ(σ)p^(-nσ1)).
- If χ_m=χ0 and t=0 then χ_m(p^n)/p^(int)=1; otherwise real part >=-1.

[p. 9] §3.5. P(θ)=sum_(m=0..4) a_m cos(mθ)=8(0.9126+cos θ)^2(0.2766+cos θ)^2>=0.
(3.5.1) sum_(m=0..4) a_m f(mt,χ^m)=sum_(n>=1) Λ(n)(n^(-σ)-κ(σ)n^(-σ1))P(arg(χ(n)n^(-it)))>=0.
(3.5.2) sum_(m=0..4) a_m f(mt,χ_m)>=a0 sum_(p|k) log(p)c_p(σ)-sum_(m=1..4) a_m sum_(p|k,p ∤ k_m) log(p)c_p(σ) <= Lemma 3.4.5, (3.5.1).
[note: the argument on the right of (3.5.1) is undefined when χ(n)=0; the displayed equality is retained as printed.]

[p. 10] **Lemma 3.5.1.** a0 f(0,χ0)+sum_(m=1..4) a_m[f(mt,χ_m)+((1-κ(σ))/2)log(k/k_m)]>=D*(k,σ).
- By (3.5.2) it suffices to show
(3.5.3) a0 sum_(p|k) log(p)c_p(σ)-sum_(m=1..4) a_m sum_(p|k,p ∤ k_m) log(p)c_p(σ) >= sum_(p|k) log(p)D*_p(σ)-sum_(m=1..4) a_m ((1-κ(σ))/2)log(k/k_m).
- Prime by prime, a0 c_p(σ)+sum_(1<=m<=4,p|k,p ∤ k_m) a_m[((1-κ(σ))/2)v_p(k/k_m)-c_p(σ)]>=D*_p(σ) <= Lemma 3.4.3; sum => (3.5.3).

[p. 10] §3.6. For t=γ of a zero with β>1/2 and |γ|>=1000, Lemmas 3.3.1, 3.3.3, 3.5.1 yield
(3.6.1) a0[1/(σ-1)-E(σ)]+a1[((1-κ)/2)(log(k|γ|/(2π))+ε1)-1/(σ-β)+S(σ)]+sum_(m=2..4) a_m[((1-κ)/2)(log(k_m|mγ|/(2π))+ε1)+((1-κ)/2)log(k/k_m)]>=D*(k,σ).
(3.6.2) u-αu sqrt(σ-1)-w/(σ-β)+1/(σ-1)-G>=0 <= (3.6.1), κ formula.
(3.6.3) u=(1/a0)((5-sqrt(5))/10)sum_(m=1..4) a_m(log(km|γ|/(2π))+ε1), where km is k times m; α=(sqrt(5)+1)/5≈0.647213595; w=a1/a0≈1.705118356; G=E(σ)-wS(σ)+D*(k,σ)/a0.
[p. 11]
- x=sqrt(w)-1≈0.305801806; choose σ=1+x/u. |γ|>=1000 => 1<=σ<=1.062.
- Replace G by lower bound Gbar=Gbar(σ) => u-αu sqrt(x/u)-w/(1-β+x/u)+u/x-Gbar>=0.
- 1+1/x=sqrt(w)/x => 1-β>=w/(u sqrt(w)/x-αsqrt(xu)-Gbar)-x/u.
- w-sqrt(w)=x sqrt(w) => (u/x^2)(1-β)>=(1+αsqrt(x)/sqrt(wu)+Gbar/(u sqrt(w)))/(1-αx sqrt(x)/sqrt(wu)-x Gbar/(u sqrt(w))).
(3.6.4) 1-β>=1/(u/x^2-((α/x)sqrt(u/x)+Gbar/x^2)/(1+(α/sqrt(w))*sqrt(x/u)+(1/(x sqrt(w)))*(x/u)*Gbar)).
(3.6.5) u/x^2=R log(k|γ|/C1).
(3.6.6) R=(1/x^2)(A/a0)(5-sqrt(5))/10≈9.645908801; C1=2π exp(-ε1-(1/A)sum_(m=2..4) a_m log(m))≈4.171838431.
(3.6.7) Gbar(σ)=E(σ)-wS(σ)+Dbar/a0, where Dbar constant lower bound for D*(k,σ).
- Dbar=0 always; for |γ|>=H>=1000 choose Dbar=D*(k,σ corresponding to H) <= Corollary 3.4.4.
- Δ=x/u; G1(Δ)=(α/x)/sqrt(Δ)+Gbar(1+Δ)/x^2; G2(Δ)=1+(α/sqrt(w))*sqrt(Δ)+Δ Gbar(1+Δ)/(x sqrt(w)); quotient equals fraction in (3.6.4).

[p. 12] **Lemma 3.6.1.** For every Dbar>=0, G1(Δ)/G2(Δ) and Gbar(1+Δ) of (3.6.7) are nonnegative and decreasing on [0,0.062].
- Dbar=0: E(σ)=1.08699+1.40018sqrt(Δ)+1.86576Δ+2.32244Δ^(3/2); S(σ)=-1/(1+Δ)+(1+(4/5)sqrt(Δ))*sqrt(1-(8/5)sqrt(Δ^2+Δ)+(4/5)(Δ^2+Δ))/(1-sqrt(Δ^2+Δ))^2.
- Derivatives sums/quotients of monotone terms; on intervals of length 0.001 obtain rigorous endpoint bounds: Gbar'(1+Δ)<0, G1'(Δ)<0 on [0,0.062], G2'(Δ)>0 on [0,0.057].
- G2 maximum graphically ≈0.0590; for [0.057,0.062] multiply by sqrt(Δ). Same 0.001 subdivision: (sqrt(Δ)G1)'<0 on [0.047,0.062], (sqrt(Δ)G2)'>0 on [0,0.062].
- Combine for quotient monotonicity; evaluate Δ=0.062 for nonnegativity.
- Dbar>=0: g1,g2 = G1,G2 at Dbar=0. g2 g1'-g1 g2'<0 and g1'<0 on [0,0.062]; quotient rule reduces to g2'+(x/sqrt(w))g1>0, checked by same interval method.
[note: G1 has a singularity at Δ=0; the paper states the closed interval.]

[p. 12] **Theorem 3.6.2.** Statement in Results.
- β>1/2: take Gbar=0 in (3.6.4) <= Lemma 3.6.1. Use 3.2356<=αsqrt(R/x)/(1+(α/sqrt(w))*sqrt(0.062)).
- RHS decreases with k and |γ|, <0.02194 at k=1, |γ|=1000 => also holds for β<=1/2.

[p. 13] **Theorem 3.6.3.** Statement in Results.
- β>1/2: (3.6.4), (3.6.5), Lemma 3.6.1; freeze Dbar at D*(k,1+Δ) for Δ=1/(xR log(kH/C1)).
- β<=1/2: 11.624 >= (E(σ)-wS(σ))/x^2, Corollary 3.4.4 bounds D*, |γ|>=1000 => R log(k|γ|/C1(χ))>=15.
- Examples (k,H,C1(χ) used in denominator): (1,545000000,38.31), (3,10000,20.92), (12,10000,29.68), (17,2500,20.90), (420,2500,56.59).

[p. 13] §4. Assume L(s,χ) has no zero satisfying
(4.1) |γ|>=H>=1000 and β>1-1/(R log(k|γ|/C1(χ))),
for positive R,C1(χ) with
(4.2) R log(kH/C1(χ))>=2.
R=9.645908801 permits C1(χ)=9.14 always <= Theorem 3.6.2 at k=1, γ=1000; Theorem 3.6.3 sharper.

[p. 14] §4.1. **Lemma 4.1.1 (McCurley).** For χ of conductor k, real T>=1, N(T,χ) counting zeros 0<β<1, |γ|<=T,
|N(T,χ)-(T/π)log(kT/(2πe))|<=C2 log(kT)+C3, C2=0.9185, C3=5.512.
- k>1: [5, Theorem 2.1], η=1/2, paper's C2,C3 = McCurley's C1,C2; k=1: Rosser theorem cited in [5, (2.17)].

**Lemma 4.1.2.** If χ has conductor k, GRH(H) for H>=1, then sum_(ρ in Z(χ),|γ|<=H) 1/|ρ|<=Ẽ(H), with
(4.1.1) Ẽ(H)=log^2(H)/(2π)+(log(k/(2π))/π)log(H)+C2+2(log(k/(2πe))/π+C2 log(k)+C3).
- GRH(1) => 
(4.1.2) sum_(ρ in Z(χ),|γ|<=1) 1/|ρ|<=2N(1,χ).
- 1<|γ|<=H: sum 1/|ρ|<=sum (int_|γ|^H dt/t^2+1/H)=int_1^H (N(t,χ)-N(1,χ))/t^2 dt+(N(H,χ)-N(1,χ))/H.
(4.1.3) sum_(ρ in Z(χ),1<|γ|<=H) 1/|ρ|<=int_1^H N(t,χ)/t^2 dt+N(H,χ)/H-N(1,χ)/1.
- Combine (4.1.2),(4.1.3) with Lemma 4.1.1 => (4.1.1).

[p. 15] **Lemma 4.1.3.** χ of conductor k; m>=1 integer, x>=x0>=1 real, 2R log^2(kH/C1(χ))>=log(x0). Then sum_(ρ in Z(χ),|γ|>=H) x^β/|γ|^(m+1)+sum_(ρ in Z(χ̄),|γ|>=H) x^β/|γ|^(m+1)<=x(Ã+B̃)+sqrt(x)(C̃+D̃), where C2=0.9185,C3=5.512:
(4.1.4) Ã=int_H^inf [log(kt/(2π))/π+C2/t] exp(-log(x0)/(R log(kt/C1(χ)))) dt/t^(m+1);
B̃=H^(-m-1) exp(-log(x0)/(R log(kH/C1(χ)))) * 2(C2 log(kH)+C3);
C̃=(log(kH/(2π))+1/m)/(πmH^m);
D̃=(2C2 log(kH)+2C3+C2/(m+1))/H^(m+1).
- Functional equation =>
(4.1.5) sum_(ρ in Z(χ),|γ|>=H) x^β/|γ|^(m+1)+sum_(ρ in Z(χ̄),|γ|>=H) x^β/|γ|^(m+1)=sum_(ρ in Z(χ),|γ|>=H)(x^(1-(1-β))+x^(1-β))/|γ|^(m+1).
- One of β,1-β<=1/2; other bounded by 1-1/(R log(k|γ|/C1(χ))) <= (4.1),(4.2).
- (i) sum_(ρ in Z(χ),|γ|>=H)1/|γ|^(m+1)<=C̃+D̃ <= integration by parts.
- (ii) S̃(x)=sum_(ρ in Z(χ),|γ|>=H) x exp(-log(x)/(R log(k|γ|/C1(χ))))/|γ|^(m+1); S̃(x)/x<=S̃(x0)/x0.
- φ_m(t)=t^(-m-1) exp(-log(x0)/(R log(kt/C1(χ)))).
(4.1.6) S̃(x0)/x0=sum_(ρ in Z(χ),|γ|>=H) int_|γ|^inf -φ'_m(t) dt=int_H^inf (N(t,χ)-N(H,χ))(-φ'_m(t))dt.
[note: with the printed <=T zero count, the last equality excludes zeros at |γ|=H whereas the sum includes them.]
[p. 16]
- φ'_m/φ_m=(m+1)/(t log^2(kt/C1(χ)))*[-log^2(kt/C1(χ))+log(x0)/((m+1)R)] => -φ'_m>=0 for t>=H by hypothesis.
- Insert Lemma 4.1.1 and integrate back by parts => S̃(x0)/x0<=Ã+B̃, then claim from (i),(ii).

[p. 16] **Lemma 4.1.4.** For χ of conductor k satisfying GRH(1), sum_(ρ in Z(χ)) 2/|ρ(2-ρ)|<=3.94 log(k)+12.7.
- |γ|<=1 contribution <=(8/3)N(1,χ).
- |γ|>1 contribution <=4 int_1^inf (N(t,χ)-N(1,χ))/t^3 dt=-2N(1,χ)+4 int_1^inf N(t,χ)/t^3 dt.
- Apply Lemma 4.1.1.

[p. 16] §4.2. For m>=2:
(4.2.1) h_m(t)=(log(kt/(2π))+1/(m-1))/(π(m-1)t^(m-1))+C2/(mt^m).
**Lemma 4.2.1.** Under Lemma 4.1.3 hypotheses with additionally R log^2(kH/C1(χ))>=log(x0), m>=2,
Ã<=h_m(H)/H * exp(-log(x0)/(R log(kH/C1(χ))));
Ã>=h_(m+1)(H) exp(-log(x0)/(R log(kH/C1(χ)))).
(4.2.2) g_m(t)=log(kt/(2π))/(πt^m)+C2/t^(m+1).
[p. 17]
- h'_m=-g_m; integration by parts in Ã=int_H^inf g_m(t) exp(-log(x0)/(R log(kt/C1(χ)))) dt/t gives h_m(H)/H * exp(-log(x0)/(R log(kH/C1(χ)))) - int_H^inf (log^2(kt/C1(χ))-log(x0)/R) exp(-log(x0)/(R log(kt/C1(χ)))) h_m(t)/(t^2 log^2(kt/C1(χ))) dt.
- log^2(kH/C1(χ))-log(x0)/R>=0 => upper bound.
(4.2.3) Ã=int_H^inf g_(m+1)(t) exp(-log(x0)/(R log(kt/C1(χ))))dt.
- Integration by parts => lower bound.

[p. 17]
(4.2.4) K_n(z,w)=(1/2)int_w^inf u^(n-1) exp(-(z/2)(u+1/u))du; U_m=sqrt(Rm/log(x0)) log(kH/C1(χ)); z_m=2sqrt(m log(x0)/R).
**Lemma 4.2.2.** 
Ã=(2/π)*(log(x0)/(Rm))*(k/C1(χ))^m K_2(z_m,U_m)
+(2/π)log(C1(χ)/(2π))*sqrt(log(x0)/(Rm))*(k/C1(χ))^m K_1(z_m,U_m)
+2C2 sqrt(log(x0)/(R(m+1)))*(k/C1(χ))^(m+1) K_1(z_(m+1),U_(m+1)).
- Algebraic substitution in (4.1.4) using (4.2.4).

(4.2.5) erfc(x)=(2/sqrt(π))int_x^inf exp(-t^2)dt.

[p. 18] **Lemma 4.2.3 (Rosser and Schoenfeld).** Put y=(sqrt(w)-1/sqrt(w))/sqrt(2) for w>=1. Then
K_1(z,w)<exp(-z)/(2z)*[(1+(3sqrt(2)/8)y)exp(-zy^2)+(3/(8sqrt(z))+sqrt(z))*sqrt(π/2) erfc(y sqrt(z))];
K_2(z,w)<exp(-z)/(2z)*[((35sqrt(2)/64)y^3+2y^2+(105/(128z)+15/8)sqrt(2)y+2+2/z)exp(-zy^2)+(105/(128z)+15/8+z)*sqrt(π/(2z)) erfc(y sqrt(z))].
- Imported tail estimates of Rosser and Schoenfeld [8,9].

**Lemma 4.2.4.** Assume z>0. The integrand in K_1(z,w) decreases for u>=1; integrand in K_2(z,w) increases for 1<=u<=(1+sqrt(1+z^2))/z, decreases afterwards.
- No proof supplied.
- For large w, Lemma 4.2.3 sharp; integrate to finite cutoff and use it for the tail (see Computations).

[p. 18] §4.3. Primitive-character variant of [5, §3 and Theorem 3.6]: [5] counts zeros with 0<=β<1, including β=0 for imprimitive characters; avoid that by working only with primitive L-functions.
- For χ modulo k let χ1 be its associated primitive character. For (l,k)=1 set w_k(l,n)=(1/φ(k))sum_(χ mod k) χ1(n)χ̄(l).
- K largest divisor of k coprime to n: φ(k)w_k(l,n)=sum_(d|k)sum_(χ primitive mod d) χ(n)χ̄(l)=sum_(d|K)sum_(χ primitive mod d) χ(n)χ̄(l)=sum_(χ mod K) χ(n)χ̄(l).
- w_k(l,n)=φ(K)/φ(k) if n≡l mod K, 0 otherwise <= orthogonality.
[p. 19]
- ψ*(x;k,l)=sum_(n<=x)w_k(l,n)Λ(n), increasing; ψ(x;k,l)<=ψ*(x;k,l)<=ψ(x;k,l)+f(k)log(x) for x>=1, where
(4.3.1) f(k)=sum_(p|k)1/(p-1).
- f(k)<=3.5 if k has fewer than 12000 prime factors (true for k<=exp(127000)); f(k)=O(logloglog k).
- In [5] m(χ)=order of zero of L(s,χ1) at s=0: 0 if χ(-1)=-1 or χ principal, 1 otherwise => |d2|<=1/2.
- Nonprincipal χ with GRH(1): |b(χ)|<=1.57+sum_(ρ in Z(χ))2/|ρ(2-ρ)| <= proof of [5, Lemma 3.5]; |b(χ0)|=log(2π).
- Every L-function modulo k satisfies GRH(1) => |d1+d2|<=3.94 log(k)+12.7 <= Lemma 4.1.4 and previous bounds.
- RHS of [5,(3.21)] becomes (δx)^m[(log 2)/2+(log(2x))/2+3.94 log(k)+12.7].
- Replace ψ* by ψ, add f(k)log(x); unnormalized bound increasing in x permits maximum over 1<=y<=x.

**Theorem 4.3.1 (McCurley).** Real x>=1, integer k>=1, positive integer m, real δ with 0<δ<(x-2)/(mx), real H>0. Put A(m,δ)=δ^(-m)sum_(j=0..m) binom(m,j)(1+jδ)^(m+1). If each L(s,χ) for χ modulo k satisfies GRH(1), then
φ(k)/x * max_(1<=y<=x)|ψ(y;k,l)-y/φ(k)| < A(m,δ) sum_χ sum_(ρ in Z(χ),|γ|>H) x^(β-1)/|ρ(ρ+1)...(ρ+m)| + (1+mδ/2)sum_χ sum_(ρ in Z(χ),|γ|<=H)x^(β-1)/|ρ| + mδ/2+R̃,
sums over all χ modulo k, where
(4.3.2) R̃=(φ(k)/x)[(f(k)+0.5)log(x)+4log(k)+13.4],
f(k) in (4.3.1).
- Previous modification of [5, Theorem 3.6]; [omitted: underlying smoothing derivation in cited [5], not reproduced by the paper, p. 19].

[p. 20] Rosser and Schoenfeld [9, Theorem 6]:
(4.3.3) 0<=ψ(x;k,l)-θ(x;k,l)<=ψ(x)-θ(x)<=1.0012sqrt(x)+3x^(1/3) for x>0.

**Theorem 4.3.2.** Statement in Results.
- High-zero sum <= Lemma 4.1.3 using conjugate pairs, |ρ(ρ+1)...(ρ+m)|>=|γ|^(m+1). Low-zero sum <= Lemma 4.1.2 and GRH(H). Use Lemma 4.2.1 for Ã.
(4.3.4) A(m,δ)<=(1+(1+δ)^(m+1))^m/δ^m <= [8].
- Substitute in Theorem 4.3.1, x>=x0; θ bound <= (4.3.3).

[p. 20] §4.4. Heuristic minimization: ε_k(m,δ)=Z̃+Δ̃ from Theorem 4.3.2, ε_k its minimum; minimize δ at fixed m, then m.
- If mδ->0, (1+(1+δ)^(m+1))^m/δ^m ~ 2^m/δ^m.
[p. 21]
- Large H,x0: Ã+B̃+(C̃+D̃)/sqrt(x0) ≈ log(kH/(2π))/(πmH^m).
- As H->inf, δ->0, (1+mδ/2) Ẽ(H)x0^(-1/2) ~ x0^(-1/2)log^2(kH)/(2π); negligible for large x0.
- R̃=O(k log(kx0)/x0) and Δ̃ negligible for large x0.
(4.4.1) ε_k ≈ f(m,δ)=mδ/2+(φ(k)/2)(2/(δH))^m log(kH/(2π))/(πm).
- m numerically near 7; replace 1/m by 1/mbar, mbar an estimate of m.
(4.4.2) fbar(m,δ)=a/(δB)^m+mδ/2.
(4.4.3) a=(φ(k)/2)log(kH/(2π))/(πmbar), B=H/2.
- Treat m continuously, partial derivatives zero => a/(δB)^m=δ/2 and (a/(δB)^m)log(δB)=δ/2.
- δ=2e/H, m=log(aH/e).
(4.4.4) fbar(m,δ)=(m+1)δ/2=log((Hφ(k)/(2πmbar))log(kH/(2π)))*e/H.
- δ independent of m,k to this approximation, nearly constant numerically; ε_k depends mainly on log φ(k), increases slowly with k despite φ(k) sums.

[p. 22] §5.1. **Theorem 1.** With (5.1), for each (k,ε,x0) in Table 1, ε(θ,x,k)<=ε and ε(ψ,x,k)<=ε for x>=x0.
- Direct numerical evaluation via stronger Theorem 5.1.1 (below and Computations).
**Theorem 5.1.1.** Statement in Results (including printed |β|<=H_χ).
- Use Theorem 4.3.1, Lemma 4.1.3 for each conductor and H_χ (pair conjugates; H_χ=H_(χ̄)), actual A(m,δ), and tabulated low-zero sums instead of Lemma 4.1.2.
[p. 24] 
- θ estimate follows (4.3.3). Table 1 uses minima of Z̃+Δ̃, with special treatment of k=1,2 and k=2k' with k' odd (Computations).
[p. 25] 
- If k=2k', k' odd, N=order of 2 in (Z/k'Z)^×, (k,l)=1, then |ψ(x;k,l)-ψ(x;k',l)|<=(1/N)log(x)+log 2; |θ(x;k,l)-θ(x;k',l)|<=log 2. These bounds improve Theorem 5.1.1 for these moduli at Table 1 thresholds. Rounded entries for k and k' coincide.
- k=1,2, x0=10^10: [9] main table gives ε(ψ,e^23,1)=0.00020211; yields Table 1 entry, improves 0.000272 from Theorem 5.1.1.

[p. 25] §5.2. **Theorem 5.2.1.** Statement in Results.
- Table 2 supplies maxima for the three square-root-normalized errors (Computations). Improved ψ thresholds for small k in Table 2 footnote.
**Corollary 5.2.2.** For these moduli, 0<x<=10^10,
ε(θ,x,k)<=2.072 φ(k)/sqrt(x), ε(ψ,x,k)<=1.745 φ(k)/sqrt(x);
for k=5 or k>=7, ε(ψ,x,k)<=φ(k)/sqrt(x).
- Take max over (l,k)=1, 1<=y<=x in Theorem 5.2.1; sqrt(y)<=sqrt(x) => (5.1), Theorem 2.

## Computations

[p. 3] Finite GRH data from [10] and zeta data [2,9] as in Theorem 2.1.1. No run times given. [p. 7] Taylor coefficients in Lemma 3.3.1 via Euler–Maclaurin evaluation of ζ derivatives. [p. 8] 10000 subintervals for Lemma 3.4.2; [p. 12] interval length 0.001 for derivative checks in Lemma 3.6.1.

[p. 16] Numerical evaluation of dominant Ã: PARI and independent MAPLE agreed when log(x0)>=40; for small x0 differed (e.g. 0.032 instead of 0.034), motivating Lemmas 4.2.1–4.2.4. [p. 18] Integrate K_1,K_2 from w to finite cutoff using Simpson's rule, then bound tails by Lemma 4.2.3: rigorous upper bound for Ã within 1%. Independent check via Terras [13] continued fractions (not rigorous error bound).

[p. 22] Tables 1,2 on Intel 80486-DX PCs, extended precision 80 bits (1 sign,15 exponent,64 mantissa), ≈19.2 decimal digits, range 10^(-4392) to 10^4392 as printed. Six decimals rounded upwards. GP/PARI independent random spot checks agreed.

[p. 24] For k!=1 and k not twice an odd integer, minimize Z̃+Δ̃ over integers 2<=m<=14 and admissible δ by Brent golden-section/parabolic interpolation [7,p.283]. Heuristic optimal verification height H≈4eπ sqrt(x0)/(φ(k)log(x0)). Minimize over datasets:
- (A) Rumely L-series and ζ data, T=2500 for k<=13;
- (B) same with T=5000 for k<=13;
- (C) Rumely L-series and ζ data;
- (D) Rumely L-series + Lehman ζ, T=12030;
[p. 25]
- (E),(F),(G),(H) Rumely L-series plus van de Lune, te Riele, Winter ζ data to T=10^5,10^6,10^7,545439823 respectively.
Twice-odd k and k=1,2 special cases in proof of Theorem 1.

[p. 23] **Table 1.** Analytic ε for x>=x0 (Theorem 1); rows k, ε at x0=10^10,10^13,10^30,10^100, respectively. All entries upward-rounded. Paper's caption: ε=max(ε(θ,x0,k),ε(ψ,x0,k)).

~~~text
k    10^10     10^13     10^30     10^100
1    0.000213  0.000015  0.000001  0.000001
2    0.000213  0.000015  0.000001  0.000001
3    0.002238  0.001951  0.001813  0.001310
4    0.002238  0.001943  0.001809  0.001324
5    0.002785  0.002250  0.002105  0.001606
6    0.002238  0.001951  0.001813  0.001310
7    0.003248  0.002406  0.002258  0.001770
8    0.002811  0.002257  0.002116  0.001634
9    0.003228  0.002380  0.002235  0.001759
10   0.002785  0.002250  0.002105  0.001606
11   0.004125  0.002590  0.002421  0.001954
12   0.002781  0.002241  0.002099  0.001610
13   0.004560  0.002657  0.002478  0.002020
14   0.003248  0.002406  0.002258  0.001770
15   0.008634  0.007628  0.007088  0.005045
16   0.008994  0.007938  0.007392  0.005393
17   0.010746  0.008587  0.008047  0.006203
18   0.003228  0.002380  0.002235  0.001759
19   0.011892  0.009442  0.008852  0.006838
20   0.008501  0.007465  0.006950  0.005024
21   0.009708  0.008143  0.007582  0.005625
22   0.004125  0.002590  0.002421  0.001954
23   0.012682  0.009592  0.009012  0.007046
24   0.008173  0.007107  0.006615  0.004775
25   0.012214  0.009447  0.008851  0.006861
26   0.004560  0.002657  0.002478  0.002020
27   0.011579  0.009061  0.008492  0.006572
28   0.009908  0.008298  0.007741  0.005800
29   0.014102  0.010007  0.009398  0.007440
30   0.008634  0.007628  0.007088  0.005045
31   0.014535  0.010088  0.009468  0.007527
32   0.011103  0.008857  0.008300  0.006399
33   0.011685  0.008844  0.008276  0.006357
34   0.010746  0.008587  0.008047  0.006203
35   0.012809  0.009431  0.008821  0.006862
36   0.009544  0.007900  0.007372  0.005563
37   0.015830  0.010323  0.009668  0.007768
38   0.011892  0.009442  0.008852  0.006838
39   0.012621  0.009108  0.008514  0.006625
40   0.010833  0.008627  0.008084  0.006183
41   0.016744  0.010524  0.009843  0.007953
42   0.009708  0.008143  0.007582  0.005625
43   0.017180  0.010598  0.009904  0.008025
44   0.011798  0.008871  0.008310  0.006440
45   0.012817  0.009413  0.008809  0.006884
46   0.012682  0.009592  0.009012  0.007046
47   0.018044  0.010720  0.010012  0.008148
48   0.011080  0.008876  0.008319  0.006373
49   0.017015  0.010461  0.009773  0.007891
50   0.012214  0.009447  0.008851  0.006861
51   0.014479  0.009803  0.009191  0.007312
52   0.012671  0.009058  0.008475  0.006656
53   0.019206  0.010734  0.010011  0.008188
54   0.011579  0.009061  0.008492  0.006572
55   0.016306  0.010159  0.009493  0.007591
56   0.012961  0.009462  0.008865  0.006969
57   0.015636  0.010300  0.009640  0.007691
58   0.014102  0.010007  0.009398  0.007440
59   0.020659  0.011057  0.010299  0.008451
60   0.010879  0.008740  0.008182  0.006204
61   0.021073  0.011080  0.010315  0.008475
62   0.014535  0.010088  0.009468  0.007527
63   0.015473  0.010048  0.009409  0.007510
64   0.014938  0.010019  0.009400  0.007530
65   0.018025  0.010412  0.009697  0.007837
66   0.011685  0.008844  0.008276  0.006357
67   0.022414  0.011252  0.010451  0.008620
68   0.014691  0.009884  0.009272  0.007412
69   0.017285  0.010536  0.009835  0.007944
70   0.012809  0.009431  0.008821  0.006862
71   0.023269  0.011310  0.010484  0.008672
72   0.012665  0.009118  0.008546  0.006759
74   0.015830  0.010323  0.009668  0.007768
75   0.016346  0.010341  0.009659  0.007724
76   0.015819  0.010331  0.009671  0.007751
77   0.020600  0.010854  0.010076  0.008235
78   0.012621  0.009108  0.008514  0.006625
80   0.014527  0.009700  0.009085  0.007218
81   0.019611  0.010834  0.010094  0.008264
82   0.016744  0.010524  0.009843  0.007953
84   0.012721  0.009304  0.008703  0.006792
85   0.021395  0.010990  0.010205  0.008353
86   0.017180  0.010598  0.009904  0.008025
87   0.019865  0.010903  0.010152  0.008278
88   0.016484  0.010131  0.009474  0.007646
90   0.012817  0.009413  0.008809  0.006884
91   0.023159  0.011148  0.010314  0.008484
92   0.017508  0.010574  0.009872  0.008009
93   0.020727  0.011013  0.010245  0.008375
94   0.018044  0.010720  0.010012  0.008148
~~~

[p. 24] Table 1 continued.
~~~text
95   0.023180  0.011282  0.010444  0.008570
96   0.014710  0.009886  0.009271  0.007395
98   0.017015  0.010461  0.009773  0.007891
99   0.020644  0.010823  0.010051  0.008238
100  0.016476  0.010310  0.009631  0.007737
102  0.014479  0.009803  0.009191  0.007312
104  0.018292  0.010424  0.009715  0.007922
105  0.017707  0.010434  0.009708  0.007787
106  0.019206  0.010734  0.010011  0.008188
108  0.015635  0.010079  0.009441  0.007589
110  0.016306  0.010159  0.009493  0.007591
111  0.023287  0.011261  0.010425  0.008589
112  0.018184  0.010498  0.009777  0.007942
114  0.015636  0.010300  0.009640  0.007691
116  0.020143  0.010962  0.010209  0.008353
117  0.023222  0.011135  0.010306  0.008499
118  0.020659  0.011057  0.010299  0.008451
120  0.014495  0.009785  0.009169  0.007257
121  0.031939  0.012053  0.010963  0.009223
122  0.021073  0.011080  0.010315  0.008475
124  0.021008  0.011055  0.010285  0.008436
125  0.029581  0.011885  0.010860  0.009072
126  0.015473  0.010048  0.009409  0.007510
128  0.022035  0.011123  0.010336  0.008526
130  0.018025  0.010412  0.009697  0.007837
132  0.016320  0.010123  0.009461  0.007593
134  0.022414  0.011252  0.010451  0.008620
138  0.017285  0.010536  0.009835  0.007944
140  0.017989  0.010523  0.009796  0.007898
142  0.023269  0.011310  0.010484  0.008672
143  0.033703  0.012101  0.010952  0.009218
144  0.018241  0.010486  0.009772  0.007976
150  0.016346  0.010341  0.009659  0.007724
154  0.020600  0.010854  0.010076  0.008235
156  0.018025  0.010363  0.009653  0.007827
162  0.019611  0.010834  0.010094  0.008264
163  0.044431  0.012935  0.011505  0.009799
168  0.017995  0.010459  0.009740  0.007882
169  0.042497  0.012769  0.011383  0.009670
170  0.021395  0.010990  0.010205  0.008353
174  0.019865  0.010903  0.010152  0.008278
180  0.018004  0.010482  0.009763  0.007903
182  0.023159  0.011148  0.010314  0.008484
186  0.020727  0.011013  0.010245  0.008375
190  0.023180  0.011282  0.010444  0.008570
198  0.020644  0.010823  0.010051  0.008238
210  0.017707  0.010434  0.009708  0.007787
216  0.023480  0.011154  0.010324  0.008542
222  0.023287  0.011261  0.010425  0.008589
234  0.023222  0.011135  0.010306  0.008499
242  0.031939  0.012053  0.010963  0.009223
243  0.043836  0.012879  0.011458  0.009740
250  0.029581  0.011885  0.010860  0.009072
256  0.036558  0.012394  0.011179  0.009461
286  0.033703  0.012101  0.010952  0.009218
326  0.044431  0.012935  0.011505  0.009799
338  0.042497  0.012769  0.011383  0.009670
360  0.028267  0.011631  0.010644  0.008854
420  0.027757  0.011602  0.010617  0.008766
432  0.039660  0.012542  0.011234  0.009519
486  0.043836  0.012879  0.011458  0.009740
~~~

[p. 25] §5.2. Tabulations on [10^n,10^(n+1)] show stable uniform bounds on 0<x<=10^10 except for initial primes at k<=6. Corrected main term (x-N(k,l)sqrt(x))/φ(k) usually closer to θ than x/φ(k).

[p. 26] **Table 2.** Columns k, θ, θ#, ψ. Each numeric column is max over (l,k)=1 and x in (0,10^10] of the absolute error divided by sqrt(x): θ and ψ compared with x/φ(k), θ# with (x-N(k,l)sqrt(x))/φ(k). All values upward-rounded in last place; stars explained below.
~~~text
k    θ         θ#        ψ
1    2.052818  1.052818  1.414214*
2    2.071193  1.071193  1.744754*
3    1.798158  1.053542  1.070833*
4    1.780719  1.034832  1.118034*
5    1.412480  0.912480  0.886346*
6    1.798158  1.173049  1.322876*
7    1.105822  0.829249  0.779283
8    1.817557  1.000000  0.926535
9    1.108042  0.899812  0.788900
10   1.412480  0.912480  0.961267*
11   0.976421  0.885771  0.878823
12   1.735502  1.000000  0.906786*
13   0.892444  0.741007  0.737610
14   1.105822  0.829249  0.897528
15   1.097307  0.769689  0.760264
16   1.253606  0.771116  0.773805
17   1.001057  0.876057  0.873548
18   1.108042  0.899812  0.824180
19   1.001556  0.911763  0.911536
20   1.276501  0.776501  0.800391
21   1.130693  0.863011  0.805421
22   0.976421  0.885771  0.879312
23   0.973114  0.882205  0.880877
24   1.703144  1.000000  0.744935
25   0.821890  0.832182  0.764098
26   0.892444  0.744403  0.744403
27   0.881762  0.789677  0.795451
28   1.039662  0.764535  0.775919
29   0.793283  0.744371  0.745590
30   1.097307  0.769689  0.760264
31   0.771883  0.838550  0.845276
32   1.015064  0.866076  0.860459
33   0.797466  0.779343  0.788725
34   1.001057  0.876057  0.874371
35   0.865028  0.782493  0.779932
36   1.163674  0.830341  0.829482
37   0.867916  0.816491  0.815422
38   1.001556  0.911763  0.911624
39   0.769446  0.666830  0.668572
40   1.076203  0.813546  0.816561
41   0.818620  0.818620  0.817634
42   1.130693  0.863011  0.813182
43   0.832936  0.785317  0.784932
44   0.873277  0.873277  0.871473
45   0.844820  0.844820  0.844864
46   0.973114  0.882205  0.881655
47   0.744386  0.787865  0.790079
48   1.096688  0.870037  0.876180
49   0.744132  0.696513  0.697158
50   0.821890  0.832182  0.762408
51   0.817323  0.770458  0.771552
52   0.884117  0.837232  0.837318
53   0.829958  0.791497  0.725979
54   0.881762  0.789677  0.794864
55   0.795133  0.795133  0.798504
56   0.981635  0.828677  0.833854
57   0.834201  0.834201  0.833807
58   0.793283  0.744371  0.745533
59   0.710444  0.724352  0.710444
60   1.056320  0.749787  0.748270
61   0.719386  0.715829  0.717979
62   0.771883  0.838550  0.845276
63   0.847851  0.736979  0.750188
64   0.842522  0.781042  0.779800
65   0.753091  0.753091  0.753171
66   0.797466  0.779343  0.788725
67   0.708427  0.738730  0.731833
68   0.803940  0.803940  0.805077
69   0.740573  0.732708  0.733806
70   0.865028  0.782493  0.779932
71   0.750488  0.750488  0.750488
72   1.062100  0.754145  0.765297
74   0.867916  0.816491  0.815422
75   0.729046  0.684061  0.685155
76   0.771532  0.768761  0.702507
77   0.690677  0.690677  0.690677
~~~

[p. 27] Table 2 continued.
~~~text
78   0.769446  0.666830  0.668572
80   0.806030  0.774123  0.773105
81   0.757028  0.757028  0.757028
82   0.818620  0.818620  0.817634
84   0.811175  0.805972  0.805906
85   0.694146  0.694146  0.694146
86   0.832936  0.785317  0.784932
87   0.688240  0.759668  0.688240
88   0.780273  0.742456  0.741766
90   0.844820  0.844820  0.844864
91   0.688707  0.688707  0.688707
92   0.728679  0.720354  0.719766
93   0.691390  0.758056  0.691390
94   0.744386  0.787865  0.790048
95   0.698739  0.732484  0.698739
96   0.825985  0.744111  0.742971
98   0.744132  0.696513  0.697303
99   0.740587  0.691390  0.691390
100  0.813770  0.813770  0.812489
102  0.817323  0.770458  0.771552
104  0.723333  0.767924  0.765581
105  0.653897  0.653897  0.653897
106  0.829958  0.791497  0.725979
108  0.764890  0.722346  0.661992
110  0.795133  0.795133  0.795133
111  0.698739  0.754294  0.698739
112  0.740472  0.740472  0.742195
114  0.834201  0.834201  0.834201
116  0.764606  0.751262  0.700136
117  0.698739  0.698739  0.698739
118  0.710444  0.724352  0.710444
120  1.032367  0.672746  0.672746
121  0.711433  0.717617  0.711433
122  0.719386  0.715829  0.716087
124  0.691390  0.749162  0.691390
125  0.709028  0.709827  0.709028
126  0.847851  0.736979  0.750188
128  0.754709  0.817209  0.817799
130  0.753091  0.753091  0.753171
132  0.834519  0.762402  0.763278
134  0.708427  0.738730  0.731833
138  0.740573  0.732708  0.733806
140  0.737551  0.764606  0.769112
142  0.750488  0.750488  0.750488
143  0.713437  0.713437  0.713437
144  0.753220  0.680366  0.680366
150  0.729046  0.684061  0.685155
154  0.690677  0.690677  0.690677
156  0.789471  0.789471  0.790208
162  0.757028  0.757028  0.757028
163  0.719154  0.719154  0.719154
168  0.699889  0.674579  0.674416
169  0.718525  0.718525  0.718525
170  0.694146  0.694146  0.694146
174  0.688240  0.759668  0.688240
180  0.723937  0.723937  0.723937
182  0.688707  0.688707  0.688707
186  0.691390  0.758056  0.691390
190  0.698739  0.732484  0.698739
198  0.740587  0.691390  0.691390
210  0.653897  0.653897  0.653897
216  0.698739  0.698739  0.698739
222  0.698739  0.754294  0.698739
234  0.698739  0.698739  0.698739
242  0.711433  0.717617  0.711433
243  0.719154  0.731499  0.719154
250  0.709028  0.709827  0.709028
256  0.714815  0.714815  0.714815
286  0.713437  0.713437  0.713437
326  0.719154  0.719154  0.719154
338  0.718525  0.718525  0.718525
360  0.707926  0.707926  0.707926
420  0.688445  0.688445  0.688445
432  0.717112  0.717112  0.717112
486  0.719154  0.731499  0.719154
~~~
(*) Powers of 2,3 distort small-k ψ bounds. On 1500<=x<=10^10 the ψ constant is as below; constant 1.0 holds on X0<=x<=10^10.
~~~text
k     ψ:1500–10^10   X0
1     0.790594        8
2     0.805589      224
3     0.764104       14
4     0.879669       14
5     0.806086        0
6     0.785064       62
10    0.792735        0
12    0.862547        0
~~~

[p. 28] Table 2 sieve:
- Compute θ and ψ for every reduced progression through 10^10.
- All three signed functions (θ-x/φ(k))/sqrt(x), (ψ-x/φ(k))/sqrt(x), (θ-(x-N(k,l)sqrt(x))/φ(k))/sqrt(x) decrease between jumps at primes or prime powers => test endpoints and left/right limits of jumps for maximum absolute values.
- Summing 10^9 or more floats may accumulate substantial roundoff. Round logs down and up to nearest 2^(-30); sum respective bounds essentially by integer arithmetic, choose bounds to maximize absolute errors; valid truncation through 1.7*10^10. Round final constants upwards. No run time given.

## Remarks

[p. 14] C2,C3 in Lemma 4.1.1 not optimal; [p. 20] Theorem 4.3.2 minimizes numerical input, Theorem 5.1.1 improves constants using per-character data. [p. 21] Heuristic smoothing suggests δ almost independent of k and weak dependence of ε on k. [p. 25] Small-x anomalies largely due to prime powers; corrected θ approximation often better. No explicit open conjecture proposed.

## Cites

[p. 28]
- [1] Landau 1974: §76 pp.316–317 zero reciprocal sum for ζ.
- [2] van de Lune, te Riele, Winter 1986: finite ζ GRH height 545439823.215.
- [4] McCurley 1984: zero-free region machinery, Γ estimate, ζ log-derivative and primitive L-function formulas.
- [5] McCurley 1984: zero counting (Theorem 2.1, (2.17)), smoothed progression explicit formula (§3, Lemma 3.5, Theorem 3.6).
- [7] Press, Flannery, Teukolsky, Vetterling 1986: Brent minimization p.283.
- [8] Rosser 1941: smoothing estimate for A(m,δ).
- [9] Rosser, Schoenfeld 1975: Lehman zeta sum; prime-power correction Theorem 6; main table ε(ψ,e^23,1); incomplete Bessel tail estimates (Lemma 4.2.3 attribution).
- [10] Rumely 1993: finite GRH and reciprocal-zero tables (Tables 1,5).
[p. 29]
- [12] Stechkin 1990 (English translation): paired-zero positivity inequality (p.132).
- [13] Terras 1981: incomplete Bessel integral continued fraction, independent numerical check.
