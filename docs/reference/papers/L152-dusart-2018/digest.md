L152 | pp 1-25 of 25 | done

# Explicit estimates of some functions over primes

## Results

[p. 4] **Lemma 2.1.** Let T_0 = 1132490.982. Then sum_(0<γ<=T_0) 1/γ <= 11.6377324.

[p. 4-5] **Theorem 2.2 (Rosser).** Let T >= 2, F(T) = (T/(2π)) log(T/(2π)) - T/(2π) + 7/8, R(T) = a_1 log T + a_2 loglog T + a_3, a_1 = 0.137, a_2 = 0.443, a_3 = 1.588. Then |N(T)-F(T)| <= R(T).

[p. 5] **Theorem 2.3 (Ramaré).** Let σ_0 >= 0.52. For T >= 2000,

N(σ_0,T) <= F̃(σ_0,T) = T log(1 + (9.8/(2T))(3T)^(8(1-σ_0)/3)(log T)^(5-2σ_0)) + (103/2)(log T)^2.

[p. 5] **Theorem 2.4 (Mossinghoff and Trudgian).** Let R = 5.573412. There are no zeros of ζ(s) in Re(s) >= 1 - 1/(R log |Im(s)|), |Im(s)| >= 2.

[p. 6-7] **Theorem 3.1.** Let m ∈ N, m >= 2, δ > 0, (a,b) = (1,1+δ) or (1-δ,1); let H,T_0,T_1,R,σ_0,c_1 satisfy (3.1). Let b_0 > 0. For every x >= e^b_0,

(3.3) |ψ(x)-x|/x <= max_(a,b) { (2M(a,b,m)/δ^m)(B_5 + B_3(e^(-(1-σ_0)) + e^(-σ_0 b_0)) + B_4 e^(-(1-b_0/(R log H)))) + 2(M(a,b,0)B_1 + (M(a,b,m)/δ^m)B_2)e^(-b_0/2) + δ/2 + log(2π)e^(-b_0) + (M(a,b,0)/2)e^(-3b_0) },

where M(a,b,m) is (3.2) and B_i are (3.4)-(3.8) below. [note: The exponent of the first B_3 summand lacks b_0 in print; the B_4 exponent places b_0 only in the fraction. Transcribed literally from PDF p. 6.]

[p. 7] **Proposition 3.2.** Let b_0 >= 0 be a fixed positive constant; x >= e^b_0. There exists ε_0 > 0 such that |ψ(x)-x| <= ε_0 x, where ε_0 is given explicitly by (3.3) and computed in Table 1 for H_2 = 2445999556030.

[p. 7] **Theorem 3.3.** |ψ(x)-x| < η_k x/(log x)^k for x >= 2, with (k,η_k) = (0,0.77), (1,0.85), (2,1.66), (3,8.16), (4,59.18).

[p. 9] **Lemma 4.1.** ϑ(10^15) = 999999965752660.939839805291048...

[p. 11] **Theorem 4.2.** |ϑ(x)-x| < η_k x/(log x)^k for x >= x_k, with the following table (all entries checked against the PDF page image):

| k | η_k | x_k |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 1.2323 | 2 |
| 1 | 0.001 | 908994923 |
| 2 | 3.965 | 2 |
| 2 | 0.2 | 3594641 |
| 2 | 0.05 | 122568683 |
| 2 | 0.01 | 7713133853 |
| 3 | 20.83 | 2 |
| 3 | 10 | 32321 |
| 3 | 1 | 89967803 |
| 3 | 0.78 | 158822621 |
| 3 | 0.5 | 767135587 |
| 4 | 151.3 | 2 |

[note: The strict k=0 bound at x=1 is printed as above; ϑ(1)=0 gives equality there.]

[p. 12] **Proposition 4.3.** For x >= 121,

(4.2) 0.9999 sqrt(x) < ψ(x)-ϑ(x).

(4.3) (1-4/(log x)^3)sqrt(x) < ψ(x)-ϑ(x).

[p. 13] **Proposition 4.4.** For x > 0,

(4.4) ψ(x)-ϑ(x)-ϑ(sqrt(x)) < 1.777745 x^(1/3).

[p. 13] **Corollary 4.5.** For x > 0, ψ(x)-ϑ(x) < (1+1.47*10^(-7))sqrt(x) + 1.78 x^(1/3).

[p. 14] **Theorem 5.1.** For x >= 4*10^9, π(x) = (x/log x)(1+1/log x+2/(log x)^2+O*(7.32/(log x)^3)).
For x > 1, π(x) <= (x/log x)(1+1/log x+2/(log x)^2+7.59/(log x)^3).

[p. 15] **Corollary 5.2.** Lower and upper bounds hold on their respective indicated domains:

(5.2) x/log x <= π(x) (x >= 17); π(x) <= 1.2551 x/log x (x > 1).

(5.3) (x/log x)(1+1/log x) <= π(x) (x >= 599); π(x) <= (x/log x)(1+1.2762/log x) (x > 1).

(5.4) (x/log x)(1+1/log x+2/(log x)^2) <= π(x) (x >= 88789); π(x) <= (x/log x)(1+1/log x+2.53816/(log x)^2) (x > 1).

[p. 16] **Corollary 5.3.**

(5.5) x/(log x-1) <= π(x) (x >= 5393); π(x) <= x/(log x-1.112) (x > e^1.112).

(5.6) x/(log x-1-1/log x) <= π(x) (x >= 468049); π(x) <= x/(log x-1-1.2311/log x) (x > 5.6).

[p. 16] **Proposition 5.4.** For all x >= 89693 there exists a prime p such that x < p <= x(1+1/(log x)^3).

[p. 16] **Corollary 5.5.** For all x >= 468991632 there exists a prime p such that x < p <= x(1+(1/5000)/(log x)^2).

[p. 17] **Theorem 5.6.** Let M be the Meissel–Mertens constant (OEIS A077761), M = γ + sum_p (log(1-1/p)+1/p) ≈ 0.261497212847643. For x >= 2278383,

sum_(p<=x) 1/p = loglog x + M + O*(0.2/(log x)^3).

[p. 18] **Theorem 5.7.** Let B_3 (OEIS A083343) = γ + sum_(n=2..inf) sum_p (log p)/p^n ≈ 1.332582275733221. For x >= 912560,

sum_(p<=x) (log p)/p = log x - B_3 + O*(0.3/(log x)^2).

[p. 19] **Remark 5.8.** See Remarks below.

[p. 19] **Theorem 5.9.** For x >= 2278382,

prod_(p<=x)(1-1/p) = (e^(-γ)/log x)(1+O*(0.2/(log x)^3)),
prod_(p<=x) p/(p-1) = e^γ log x (1+O*(0.2/(log x)^3)).

[p. 20] **Lemma 5.10.**

(5.8) p_k <= k log p_k for k >= 4.

(5.9) log p_k <= log k + loglog k + 1 for k >= 2.

[p. 21] **Proposition 5.11.**

ϑ(p_k) >= k(log k+loglog k-1+(loglog k-2.050735)/log k) for p_k >= 10^11;
ϑ(p_k) >= k(log k+loglog k-1+(loglog k-2.04)/log k) for p_k >= 10^15.

[p. 22] **Proposition 5.12.** For k >= 781,

ϑ(p_k) <= k(log k+loglog k-1+(loglog k-2)/log k-0.782/(log k)^2).

[p. 22] **Lemma 5.13.** Let k_0,k be integers and γ > 0 real. Suppose that for k_0 <= n <= k,

p_n <= n(log n+loglog n-1+(loglog n-1.95)/log n).

Let s(k) = k(log k+loglog k-1+(loglog k-2)/log k-γ/(log k)^2); f(k) = s(k)-(log k+loglog k+1). If ϑ(p_(k_0)-1) <= f(k_0), then ϑ(p_k) <= s(k) for all k >= k_0. [note: γ is arbitrary in the statement, but the proof chooses a particular γ; the premise is only for n up to k. The statement is retained as printed.]

[p. 23] **Lemma 5.14.** For k >= 178974, p_k <= k(log k+loglog k-1+(loglog k-1.95)/log k).

[p. 24] **Proposition 5.15.** For k >= 688383, p_k <= k(log k+loglog k-1+(loglog k-2)/log k).

[p. 24] **Proposition 5.16.** For k >= 3, p_k >= k(log k+loglog k-1+(loglog k-2.1)/log k).

## Notation

[p. 2-4]
- p ranges over primes; p_k is the kth prime; ϑ(x) = sum_(p<=x) log p; ψ(x) = sum_(p,α>=1: p^α<=x) log p (logarithm of lcm of positive integers <= x); π(x) = #{p<=x}.
- O*(g(x)) means |error| <= g(x). The paper uses ln for log, ln_2 x for loglog x. PNT: ψ(x) = x+o(x) as x -> +inf, equivalently for every ε>0 there exists x_0(ε) such that |ψ(x)-x| < εx for x>=x_0, or the same for ϑ.
- (2.a) For Re(s)>1, ζ(s) = (1/Γ(s)) int_0^inf x^(s-1)/(e^x-1) dx. Trivial zeros s=-2,-4,-6,...; nontrivial zeros in 0<Re(s)<1, denoted ρ=β+iγ. RH: Re(ρ)=1/2 for all nontrivial zeros.
- (2.1) ψ(x) = x - sum_ρ x^ρ/ρ - log(2π) - (1/2)log(1-x^(-2)) for x>1 not a prime power [11, §3.8, p.66]; at a jump x=p^n, ψ(x) in the formula is the midpoint (ψ(x-ε)+ψ(x+ε))/2 for sufficiently small ε.
- H is a verified RH height, covering 0<γ<H. N(T) counts nontrivial zeros with 0<=γ<=T and 0<=β<=1 for T>=2. N(σ_0,T) counts those with σ_0<=β<=1 and 0<=γ<=T.
- (2.2) q(y) = R'(y)/log(y/(2π)) = (a_1 log y+a_2)/(y log y log(y/(2π))), with R(T) from Theorem 2.2, distinct from the constant R of Theorem 2.4.

[p. 6]
- (3.1) H>0 with ζ(β+iγ)=0 and 0<γ<H implying β=1/2; T_0>2π with sum_(0<γ<T_0) 1/γ directly computable; T_0<T_1<H; R such that ζ(σ+it)!=0 for σ>=1-1/(R log |t|), |t|>=2; 5/8<=σ_0<1; c_1>0 depending on σ_0 with N(σ_0,T)<=c_1 T for all T>=H.
- (3.a) K_ν(z,w) = (1/2) int_w^inf t^(ν-1) exp(-(z/2)(t+1/t)) dt; J_m(Y) = (z/(2m))K_1(z,(2m/z)log Y), z=2sqrt(m log x/R).
- (3.2) M(a,b,m) = ((2m+1)!/m!) int_0^1 |P_m(1-2u)| ((b-a)u+a)^(m+1) du.
- (3.b) P_m(x) = sum_(k=0..m) binom(m,k)^2 ((x+1)/2)^k ((x-1)/2)^(m-k), mth Legendre polynomial.
- ε_b is the relative error bound for ψ for x>=e^b; η_k bounds relative error times (log x)^k, with thresholds specific to the stated function.

[p. 13] li(x)=lim_(ε->0+) (int_0^(1-ε) dt/log t + int_(1+ε)^x dt/log t) for x>0, x!=1.

[p. 17-18] γ (in prime-sum constants, not zero ordinates) is Euler's constant ≈0.5772157 (OEIS A001620). M and B_3 from Theorems 5.6, 5.7; B_3 here differs from (3.6).

## Proofs

### Section 2 — zeta estimates

[p. 4] **Lemma 2.1.**
- H_2=2445999556030 <= height reached by Gourdon [13] (first 10^13 zeros, announced, not really published); [12] reports Platt's H_1=30610046000. Paper uses H_2 for comparability with [12].
- Odlyzko [23] gives first 2001052 zeros on critical line to within 4*10^(-9); sum their reciprocal ordinates up to T_0=1132490.982 => Lemma 2.1.

[p. 4-5] **Theorem 2.2.**
- Imported from [34, Theorem 19]; (2.2) by differentiation. [39] updates constants with little effect here.

[p. 5] **Theorem 2.3.**
- Use [28, Theorem 1.1] improving [17]; factor 1/2 required to reconcile definitions.
- (2.b) c_2=c_3=0, c_1=F̃(σ_0,H)/H => N(σ_0,T)<=c_1 T for σ_0>5/8, all T>=H.

[p. 5] **Theorem 2.4.**
- Imported from [20, Theorem 1], improving [16].

### Section 3 — ψ bounds

[p. 7] **Theorem 3.1.** Definitions of B_i:

(3.4) B_1(T_0,T_1) = sum_(0<γ<=T_0) 1/γ + (1/(2π)+q(T_0)) log(T_1/T_0) log(sqrt(T_1 T_0)/(2π)) + 2R(T_0)/T_0.

(3.5) B_2(m,T_1,H) = (1/(2π)+q(T_1)) ((1+m log(T_1/(2π)))/(m^2 T_1^m) - (1+m log(H/(2π)))/(m^2 H^m)) + 2R(T_1)/T_1^(m+1).

(3.6) B_3(m,H) = (1/(2π)+q(H))(1+m log(H/(2π)))/(m^2 H^m) + 2R(H)/H^(m+1).

(3.7) B_4(m,H,σ_0) = c_1(1+1/m)/H^m.

(3.8) B_5(x,m,σ_0,H) =
- c_1(1 + (R/(2 log x)) (log H)^2/((mR/log x)(log H)^2-1)) x^(-1/(R log H))/H^m if b_0 < mR(log H)^2;
- c_1 x^(-1/(R log H))/H^m + c_1 J_m(H) otherwise.

[note: (3.8) uses b_0 for the case test, while the proof uses log x; retained.]

- Start from [12, Lemma 2.4, (2.19)] for smoothed ψ.
- Delete s_0 since included in s_1; replace s_1,s_2,s_3,s_4 by B_1,B_2,B_3,B_4 <= [12, (2.22)-(2.25)].
- Bound s_5 by [12, (2.27)]; if w>1, i.e. log x<mR(log H)^2, use (2.30); if 0<=w<=1, compute K_1(z,w) by [36, (2.30),(2.35)].
- For either (a,b), |a-1+(b-a) int_0^1 g(u)du|=δ/2 <= (3.3), as stated. [note: g is from the cited smoothing method, not defined in this paper.]
- Substitute into smoothed estimate => (3.3).

[p. 7-9] **Proposition 3.2.**
- Use Lemma 2.1 and Theorems 2.2-2.4, (2.b), (3.1)-(3.8); compute ε_0 with H_2 and parameter choices in Table 1 (Computations).
- [note: Table 1 prints T_1=H_2 in several rows despite the strict inequality in (3.1).]

[p. 9] **Theorem 3.3.**
- For each interval e^b_i<=x<=e^b_(i+1), η_k>=ε_(b_i) b_(i+1)^k suffices <= Proposition 3.2 and log x<=b_(i+1).
- Compute intermediate ε between e^1500 and e^2000; for large x outside Table 1 use [10, Theorem 1.1]; inspect small values directly.
- For x>=2 the paper writes the maxima of |ψ(x)-x|(log x)^k/x as:
  - η_0 < (3-ψ(3^-))/3 ≈0.7689509398;
  - η_1 < ((3-ψ(3^-))/3) log 3 ≈0.8447789518618;
  - η_2 < ((17-ψ(17^-))/17)(log 17)^2 ≈1.6583011509743;
  - η_3 < ((223-ψ(223^-))/223)(log 223)^3 ≈8.15435775451;
  - η_4 < ((1423-ψ(1423^-))/1423)(log 1423)^4 ≈59.1713704.
- Round up to constants of Theorem 3.3. [note: η_k< in the printed list has the opposite sense to that required of an upper bound; the list describes the maxima, not the chosen constants.]

### Section 4 — ϑ bounds

[p. 9-11] **Lemma 4.1.**
- (4.1) ψ(x)=sum_(k=1..inf) ϑ(x^(1/k)).
- ϑ(x)=ψ(x)-sum_(k=2..inf) ϑ(x^(1/k)) <= (4.1) by rearrangement (equality).
- Compute using exact ψ values of [7] => Table 2 and Lemma 4.1.

[p. 11] **Theorem 4.2.**
- |ψ(x)-ϑ(x)| < 1.4262 sqrt(x) <= [35, Theorem 13].
- Combine with Proposition 3.2, by triangle inequality. For e^b_i<=x<=e^b_(i+1), choose η_k >= (ε_(b_i)+1.43/sqrt(e^b_i)) b_(i+1)^k.
- For x>=x_0 outside Table 1 use [10, Theorem 1.1], R of Theorem 2.4: η_k >= sqrt(8/π)(sqrt(log(x_0)/R))^(1/2) exp(-sqrt(log(x_0)/R))(log x_0)^k.
- The printed maxima of |ϑ(x)-x|(log x)^k/x are:
  - x>=1: η_0 < (1-ϑ(1^-))/1=(2-ϑ(2^-))/2=1;
  - x>=2: η_1 < ((11-ϑ(11^-))/11)log 11 ≈1.23227674;
  - x>=2: η_2 < ((59-ϑ(59^-))/59)(log 59)^2 ≈3.964809;
  - x>=2: η_3 < ((1423-ϑ(1423^-))/1423)(log 1423)^3 ≈20.8281933;
  - x>=2: η_4 < ((1423-ϑ(1423^-))/1423)(log 1423)^4 ≈151.2235681.
- [note: As in Theorem 3.3 the printed η_k< comparison is not the direction for a valid upper bound. The proof gives the method but not a row-by-row certificate for all the thresholds in Theorem 4.2.]

[p. 12] **Proposition 4.3.**
- Since ϑ(2^-)=0, (4.1) terminates: ψ(x)=sum_(k=1..floor(log x/log 2)) ϑ(x^(1/k)) = ϑ(x)+ϑ(sqrt(x))+sum_(k=3..floor(log x/log 2)) ϑ(x^(1/k)).
- ψ(x)-ϑ(x)>=ϑ(sqrt(x))>=sqrt(x)(1-2^k η_k/(log x)^k) <= Theorem 4.2. Take k=3, η_k=0.5 for sqrt(x)>767135587.
- (4.a) ψ(x)-ϑ(x)=ψ(sqrt(x))+sum_(k>=1) ϑ(x^(1/(2k+1))) >= ψ(sqrt(x))+ϑ(x^(1/3)) <= [6, p.211].
- ϑ(x^(1/3)) > x^(1/3)-2x^(1/6) for 1423^3<=x<=(10^8)^3 <= [35, Theorem 19, p.72].
- ψ(sqrt(x)) > sqrt(x)-ε_b sqrt(x) for x>=e^(2b) <= [38, Theorem 11, (7.2)], ε_b from p.358 of [38] or Table 1.
- Verify (4/(log x)^3-ε_b)sqrt(x)+x^(1/3)-2x^(1/6)>0 on intervals for 10^16<=x<=e^46, using b=18.42,20,22.
- (4.2) verified for 121<=x<=10^16 <= [35, Theorem 24, p.73]. [note: Text names (4.2) at the conclusion while the immediately preceding calculation uses the coefficient of (4.3); remaining transitions between the two bounds are not detailed.]

[p. 13] **Proposition 4.4.**
- ϑ(x)<1.000081x for x>0 <= [38, p.360].
- sum_(k=3..floor(log x/log 2)) ϑ(x^(1/k)) < 1.000081 sum_(k=3..floor(log x/log 2)) x^(1/k) < 1.000081(x^(1/3)+(floor(log x/log 2)-3)x^(1/4)) < 1.2 x^(1/3) for x>(10^11)^3.
- For smaller x, ϑ(x)<x for x<=10^11 <= [38,p.360]; use intervals 2^n<=x<2^(n+1), with sum_(k=3..n) ϑ(x^(1/k)) < sum_(k=3..n) x^(1/k) < sum_(k=3..n) 2^((n+1)/k).
- Direct computation: maximum in (4.4) reached at x=2401. Updates [35, Theorem 14, (3.38)]. [note: Strict intermediate inequalities with empty sums or fewer than four terms should be read as printed, not additional certified bounds.]

[p. 13] **Corollary 4.5.**
- ϑ(sqrt(x))<sqrt(x) for sqrt(x)<1.39*10^17 <= [26].
- For b=log(1.39*10^17) compute ε=1.467E-7 using Theorem 3.1, with σ_0=0.87, m=2, δ=3.048E-8, T_1=157682321.
- Combine Proposition 4.4, ψ bound and round up 1.47*10^(-7), 1.78.

### Section 5 — applications

[p. 13-15] **Theorem 5.1.**
- (5.1) π(x)=li(x)+O(x exp(-C sqrt(log x))) as x->inf for some C>0 <= [15, Theorem 23]; stronger than π(x)-li(x)=O(x/(log x)^m).
- (5.a) π(x)=(x/log x)sum_(k=0..n) k!/(log x)^k + O(x/(log x)^(n+1)), as printed.
- (5.b) π(x)=π(x_0)-ϑ(x_0)/log x_0+ϑ(x)/log x+int_(x_0)^x ϑ(y)/(y(log y)^2)dy <= [1, Theorem 4.3].
- Let K=π(x_0)-ϑ(x_0)/log x_0, J(x;η_k)=K+x/log x+η_k x/(log x)^(k+1)+int_(x_0)^x (1/(log y)^2+η_k/(log y)^(k+2))dy.
- J(x;-η_k)<=π(x)<=J(x;η_k) for x>=x_0 <= (5.b), |ϑ(x)-x|<=η_k x/(log x)^k.
- Define M_k(x;c)=(x/log x)(sum_(n=0..k-1) n!/(log x)^n + c/(log x)^k).
- J'(x;η_k)=1/log x+η_k/(log x)^(k+1)-kη_k/(log x)^(k+2).
- M_k'(x;c)=1/log x+(c-k!)/(log x)^(k+1)-c(k+1)/(log x)^(k+2).
- For upper bound choose c>=(k!+η_k-kη_k/log x_0)/(1-(k+1)/log x_0) => J'<M' for x>=x_0; also require J(x_0;η_k)<=M_k(x_0;c).
- Take η_3=0.5, x_0=10^15 => c>=7.303; J(10^15;0.5)<M_3(10^15;7.32) verified with [30, Table 3], Table 2.
- π(x)<li(x) for x<1.39*10^17 as attributed to [26, Corollary 1]; li(x) below upper bound for x>1.62*10^10, reducing computational verification. [note: [26] is cited here for π whereas Corollary 4.5 uses it for ϑ; the paper's attribution is retained.]
- Constant 7.5893 of 1/(log x)^3 term reached at p=110102617.
- For lower bound choose c<(k!-η_k+kη_k/log x)/(1-(k+1)/log x) => J'(x;-η_k)>M_k'(x;c).
- Take k=3,c=0,x_0=10^11, η_3(1-3/log x)<6. M(x_0;0)<J(x_0;-1); direct computation for smaller x => π(x)>(x/log x)(1+1/log x+2/(log x)^2) for x>=88789. [note: This lower bound is weaker than the stated two-sided error 7.32; no separate lower-bound derivation at that precision is written.]

[p. 15] **Corollary 5.2.**
- Upper constants attained respectively at p_30=113, p_258=1627, p_30392=355111.
- Verify π(x)>=(x/log x)(1+1/log x+(2-0.53816)/(log x)^2) for x>=11813; together with (5.4) => introductory estimate π(x)=(x/log x)(1+1/log x+2/(log x)^2+O*(0.53816/(log x)^2)) for x>=11813.
- [note: The paper states the extremal primes and verification without supplying intermediate bounds or code.]

[p. 15-16] **Corollary 5.3.**
- (5.c) [25]: π(x)=x/(log x-1-f(x)), where f(x)=k_1/log x+k_2/(log x)^2+...+O(1/(log x)^m) and k_n+1! k_(n-1)+2! k_(n-2)+...+(n-1)! k_1=n*n!.
- Thus printed expansion π(x)=x/(log x-1-1/log x-3(log x)^2-13/(log x)^3-...), useful for reciprocal bounds [2,3]. [note: The term 3(log x)^2 lacks a division bar in print, inconsistent with the preceding expansion.]
- Upper constants reached respectively at p_2688=24137 and p_246651=3445943. No further details of verification in the proof.

[p. 16-17] **Proposition 5.4 and Corollary 5.5 (shared proof).**
- Let 0<f(x)<1 for x>=x_0. By Theorem 4.2:
  ϑ(x(1+f(x)))-ϑ(x) >= x(1+f(x))-η_k x(1+f(x))/(log(x(1+f(x))))^k-(x+η_k x/(log x)^k) > x(f(x)-2η_k/(log x)^k-η_k f(x)/(log x)^k).
- Choose f(x)=β/(log x)^k with β>=2η_k/(1+η_k/(log x_0)^k) to have ϑ((1+β/(log x)^k)x)-ϑ(x)>0 => a prime in the asserted interval. [note: Plus sign in denominator is as printed; it does not follow from the preceding lower bound with its minus sign.]
- k=3,x_0=4*10^18, η_3=0.499 (printed n_3; Theorem 4.2 with extra precision) => β>=0.998.
- If maximal gap between primes in [x_1,x_2] is Δ, p_(n+1)<=p_n+Δ, enough whenever x_1/(log x_1)^k>=Δ/β. Use [21,22] or [24, Table 8] => result correct between 360653 and 4*10^18.
- Computer verifies lower end of validity range. [note: The shared proof gives parameters for Proposition 5.4, not the separate numerical parameters or gap checks for Corollary 5.5.]

[p. 17-18] **Theorem 5.6.**
- (5.d) sum_(p<=x) 1/p=loglog x+M+(ϑ(x)-x)/(x log x)-int_x^inf (ϑ(y)-y)(1+log y)/(y^2(log y)^2)dy <= [35, (4.20)].
- Absolute error <= |ϑ(x)-x|/(x log x)+int_x^inf |ϑ(y)-y|(1+log y)/(y^2(log y)^2)dy <= triangle inequality.
- int_x^inf (1+log y)/(y(log y)^(k+2))dy=1/(k(log x)^k)+1/((k+1)(log x)^(k+1)).
- (5.7) |sum_(p<=x) 1/p-loglog x-M| <= (η_k/k)/(log x)^k + η_k(1+1/(k+1))/(log x)^(k+1) <= Theorem 4.2, preceding integral.
- k=3,η_3=0.5 => theorem for x>=767135587; computer checks 2278383<=x<=767135587.

[p. 18-19] **Theorem 5.7.**
- (5.e) sum_(p<=x) (log p)/p=log x-B_3+(ϑ(x)-x)/x-int_x^inf (ϑ(y)-y)/y^2 dy <= [35, (4.21)].
- Absolute error <= |ϑ(x)-x|/x+int_x^inf |ϑ(y)-y|/y^2 dy.
- int_x^inf dy/(y(log y)^k)=1/((k-1)(log x)^(k-1)).
- |sum_(p<=x) (log p)/p-log x+B_3| <= (η_k/(k-1)+η_k/log x)/(log x)^(k-1).
- k=3,η_3=0.5 => theorem for x>=767135587 <= Theorem 4.2; extend by computer down to 912560.

[p. 19-20] **Theorem 5.9.**
- |-γ-loglog x-sum_(p>x) 1/p-sum_p log(1-1/p)| <= (η_k/k)/(log x)^k+η_k(1+1/(k+1))/(log x)^(k+1) <= definition of M and (5.7). [note: the two separate prime sums diverge; only a paired interpretation of their difference of opposite signs is meaningful.]
- S=sum_(p>x)(log(1-1/p)+1/p)=-sum_(n=2..inf)(1/n)sum_(p>x)1/p^n.
- -γ-loglog x-sum_(p<=x)log(1-1/p)-S >= -η_k/(k(log x)^k)-(k+2)η_k/((k+1)(log x)^(k+1)).
- Exponentiate => prod_(p<=x)(1-1/p) <= (e^(-γ)/log x)exp(-S+η_k/(k(log x)^k)+(k+2)η_k/((k+1)(log x)^(k+1))).
- -S<1.02/((x-1)log x) <= [35,p.87].
- For k=3,η_3=0.5,x>=767135587, prod_(p<=x)(1-1/p) <= (e^(-γ)/log x)exp(0.1973/(log x)^3) <= (e^(-γ)/log x)(1+0.2/(log x)^3).
- Paper also writes prod_(p<=x)(p-1)/p >= e^γ log x exp(-0.1973/(log x)^3). [note: product is printed (p-1)/p, not p/(p-1), inconsistent with the preceding bound.]
- In opposite direction, -γ-loglog x-sum_(p<=x)log(1-1/p)-S <= η_k/(k(log x)^k)+(k+2)η_k/((k+1)(log x)^(k+1)); obtain other inequalities using S<0.
- [note: No explicit verification of the lower range 2278382<=x<767135587 appears in this proof.]

[p. 20] **Lemma 5.10.**
- (5.8) <= π(x)>x/log x [35, Corollary 1].
- p_k<k(log k+loglog k-1/2) <= [35, Theorem 3]; hence p_k<e k log k for k>=2, giving (5.9). [note: The intermediate upper bound is attributed as printed; the range k>=2 is stated for the subsequent bound.]

[p. 20-21] Asymptotic expansions and imported bound:
- (5.f) p_k=k(log k+loglog k-1+(loglog k-2)/log k-((loglog k)^2-6loglog k+11)/(2(log k)^2))+O((loglog k/log k)^3), as written in introduction [4,5]. [note: O-term outside factor k in PDF p.2.]
- (5.g) ϑ(p_k)=k(log k+loglog k-1+(loglog k-2)/log k-((loglog k)^2-6loglog k+11)/(2(log k)^2)+O((loglog k)^3/(log k)^3)) [5].
- (5.10) ϑ(p_k)<=k(log k+loglog k-1+(loglog k-2)/log k) for k>=198 <= [19, Theorem B(v)].

[p. 21-22] **Proposition 5.11.**
- As in [19], set f_β(n)=n(log n+loglog n-1+(loglog n-β)/log n), h_a(n)=n(log n+loglog n-a); target ϑ(p_n)>=f_β(n).
- Suppose p_k>=h_a(k) for k>=k_0 => ϑ(p_k)-ϑ(p_(k_0))=sum_(n=k_0+1..k)log p_n>=sum_(n=k_0+1..k)log h_a(n).
- f'_β(n)<=log h_a(n) if
(5.11) (loglog n-β+1)/log n-(loglog n-β-1)/(log n)^2 <= log(1+(loglog n-a)/log n).
- Equivalently
(5.12) β(1-1/log n)>=1+loglog n-log(1+(loglog n-a)/log n)log n-(loglog n-1)/log n.
- For a∈[0.95,1], t>=22, function t -> (log t+1-t log(1+(log t-a)/t)-(log t-1)/t)/(1-1/t) decreasing.
- Choose a=a_0=1 <= [9]; β=2.048 satisfies (5.12) for k>=e^100; β_0=2.094 for π(10^11)<=k<=e^100.
- Thus ϑ(p_k)>=k(log k+loglog k-1+(loglog k-β_0)/log k).
- p_k>=ϑ(p_k)-η_2 k/log k <= (4.2) and (5.8) (paper cites (4.2); the relevant error bound is Theorem 4.2).
- Thus p_k>=h_(a_1)(k), a_1=1-(loglog k-(β_0+η_2))/log k.
- Split k intervals, use different a with adapted η_2; iterate => β=2.050735 for k>=k_0=π(10^11); verify ϑ(p_(k_0))>=f_β(k_0).
- Similarly β=2.038 for k>=π(10^15) <= Lemma 4.1, giving stated 2.04. [note: Intermediate iteration values and endpoint calculations are not supplied.]

[p. 22] **Proposition 5.12.**
- Use Lemmas 5.14 and 5.13. [note: Proof does not detail the extension to k>=781 from k_0=178974 used in those lemmas.]

[p. 22-23] **Lemma 5.13.**
- Let S_a(n)=n(log n+loglog n-1+(loglog n-a)/log n) be an upper bound for p_n, k_0<=n<=k.
- For 2<=k_0<=k, ϑ(p_(k-1))-ϑ(p_(k_0)-1)=sum_(n=k_0..k-1)log p_n<=sum_(n=k_0..k-1)log S_a(n)<=int_(k_0)^k log S_a(n)dn.
- log S_a(n)=log n+loglog n+log(1+u(n)), u(n)=(loglog n-1)/log n+(loglog n-a)/(log n)^2.
- f'(n)=log n+loglog n+(loglog n-1)/log n-(loglog n+γ-3)/(log n)^2+2γ/(log n)^3-(1/n)(1+1/log n).
- Choose β<1/2 such that log(1+u(n))<=u(n)-βu(n)^2 for n>=k_0.
- log S_a(n)<=f'(n) if
  β((loglog n-1)/log n+(loglog n-a)/(log n)^2)^2-(2loglog n+γ-3-a)/(log n)^2+2γ/(log n)^3-1/n-1/(n log n)>=0.
- Equivalently A/(log n)^2+2B/(log n)^3+β(loglog n-a)^2/(log n)^4-1/n-1/(n log n)>=0, where A=β(loglog n)^2-2(β+1)loglog n+3+a+β-γ, B=β(loglog n)^2-β(a+1)loglog n+aβ+γ.
- 1/n+1/(n log n)<=0.02/(log n)^3 for n>=10^5.
- Put X=loglog n; βX^2-2(β+1)X+3+a+β-γ>=0 for all X if γ-a-1+1/β<=0.
- X^2-(a+1)X+(a+γ/β+0.01/β)>=0 for all X if a^2-2a+1-4(γ/β+0.01/β)<=0. [note: plus 0.01/β as printed, despite preceding negative error term.]
- X^2-2aX+a^2=(X-a)^2>=0.
- Choose γ-a-1+1/β=0 and β=(u(k_0)-log(1+u(k_0)))/u(k_0)^2. For a=1.95,k_0=178974, β=0.461291475..., γ=0.78217325....
- Integrate log S_a<=f' => ϑ(p_(k-1))-f(k)<=ϑ(p_(k_0)-1)-f(k_0)<=0 by premise.
- ϑ(p_k)=ϑ(p_(k-1))+log p_k<=f(k)+log p_k<s(k) <= (5.9).

[p. 23] **Lemma 5.14.**
- |p_k-ϑ(p_k)|<=η_2 p_k/(log p_k)^2 <= Theorem 4.2.
- p_k/(log p_k)^2<=k/log k <= (5.8).
- (5.13) |p_k-ϑ(p_k)|<=η_2 k/log k.
- p_k<=k(log k+loglog k-1+(loglog k-2+η_2)/log k) <= (5.10),(5.13).
- Use η_2=0.05 for p_k>=122568683 <= Theorem 4.2. [note: Proof does not give the intermediate verification down to k=178974; the stated p_k threshold and k threshold are retained.]

[p. 24] **Proposition 5.15.**
- Use Proposition 5.12 and η_3=0.78 of Theorem 4.2 for log p_k>27; computer verification concludes.

[p. 24] **Proposition 5.16.**
- p_k>=ϑ(p_k)-η_2 k/log k <= (5.13).
- Use Proposition 5.11, η_2=0.04913 => conclusion. [note: No threshold for this refined η_2 or explicit check of small k is given in the proof.]

## Computations

[p. 4] RH inputs: Gourdon's reported 10^13 zeros and H_2=2445999556030, Platt's H_1=30610046000; Odlyzko's 2001052 ordinates accurate to within 4*10^(-9). These are source inputs, not new computations of RH in this paper.

[p. 8-9] **Table 1. Values of ε(x) for ψ.** Computed from (3.3) for x>=e^b; columns b, σ_0, m, δ, T_1, ε. Scientific notation E is base 10.

| b | σ_0 | m | δ | T_1 | ε |
|---|---|---|---|---|---|
| 20 | 0.86 | 5 | 1.595E-5 | 1132492 | 1.067E-3 |
| 21 | 0.86 | 5 | 1.468E-5 | 1132492 | 6.498E-4 |
| 22 | 0.86 | 4 | 1.282E-5 | 1132492 | 3.968E-4 |
| 23 | 0.86 | 4 | 1.160E-5 | 1132492 | 2.431E-4 |
| 24 | 0.85 | 3 | 9.778E-6 | 1132492 | 1.496E-4 |
| 25 | 0.86 | 3 | 8.629E-6 | 1132492 | 9.250E-5 |
| 30 | 0.86 | 2 | 2.554E-6 | 1882244 | 9.647E-6 |
| 35 | 0.86 | 2 | 2.458E-7 | 19612863 | 1.078E-6 |
| 40 | 0.87 | 2 | 2.756E-8 | 161338534 | 1.161E-7 |
| 45 | 0.87 | 3 | 2.721E-9 | 2228096512 | 1.225E-8 |
| 50 | 0.88 | 5 | 2.572E-10 | 37754757543 | 1.275E-9 |
| 55 | 0.89 | 15 | 4.374E-11 | 568871547031 | 1.388E-10 |
| 60 | 0.90 | 23 | 3.812E-11 | 973812914637 | 2.978E-11 |
| 65 | 0.90 | 23 | 3.751E-11 | 989645080596 | 2.039E-11 |
| 70 | 0.90 | 22 | 3.697E-11 | 963148272814 | 1.940E-11 |
| 75 | 0.90 | 22 | 3.658E-11 | 973564683528 | 1.913E-11 |
| 80 | 0.91 | 22 | 3.621E-11 | 987265077216 | 1.893E-11 |
| 85 | 0.91 | 22 | 3.573E-11 | 996465239887 | 1.868E-11 |
| 90 | 0.91 | 22 | 3.533E-11 | 1007775601523 | 1.847E-11 |
| 95 | 0.91 | 21 | 3.492E-11 | 976821063390 | 1.830E-11 |
| 100 | 0.91 | 21 | 3.464E-11 | 987265077216 | 1.815E-11 |
| 200 | 0.94 | 18 | 2.951E-11 | 1003417649160 | 1.557E-11 |
| 300 | 0.95 | 16 | 2.642E-11 | 1006421703556 | 1.404E-11 |
| 400 | 0.96 | 14 | 2.403E-11 | 980285487059 | 1.288E-11 |
| 500 | 0.96 | 13 | 2.255E-11 | 977429125922 | 1.215E-11 |
| 600 | 0.97 | 12 | 2.058E-11 | 997132955137 | 1.115E-11 |
| 700 | 0.97 | 11 | 1.904E-11 | 998061945822 | 1.039E-11 |
| 800 | 0.97 | 11 | 1.801E-11 | 1019509030546 | 9.826E-12 |
| 900 | 0.97 | 10 | 1.688E-11 | 1019509030546 | 9.281E-12 |
| 1000 | 0.97 | 9 | 1.574E-11 | 1012519261279 | 8.743E-12 |
| 1500 | 0.98 | 5 | 8.852E-12 | 1019509030546 | 5.311E-12 |
| 2000 | 0.98 | 2 | 3.381E-12 | 1364832983117 | 2.536E-12 |
| 2500 | 0.98 | 2 | 1.193E-12 | 2445999556029 | 8.941E-13 |
| 3000 | 0.98 | 2 | 4.209E-13 | 2445999556030 | 3.156E-13 |
| 3500 | 0.98 | 2 | 1.487E-13 | 2445999556030 | 1.116E-13 |
| 4000 | 0.98 | 2 | 5.262E-14 | 2445999556030 | 3.946E-14 |
| 4500 | 0.99 | 2 | 1.699E-14 | 2445999556030 | 1.274E-14 |
| 5000 | 0.99 | 2 | 5.274E-15 | 2445999556030 | 3.956E-15 |
| 6000 | 0.99 | 2 | 6.524E-16 | 2445999556030 | 4.893E-16 |
| 7000 | 0.99 | 2 | 8.524E-17 | 2445999556030 | 6.393E-17 |
| 8000 | 0.99 | 2 | 1.196E-17 | 2445999556030 | 8.969E-18 |
| 9000 | 0.99 | 2 | 3.236E-18 | 2445999556030 | 2.427E-18 |
| 10000 | 0.99 | 3 | 1.222E-17 | 2445999556030 | 8.144E-18 |
| 13900 | 0.99 | 2 | 3.144E-20 | 2445999556030 | 2.358E-20 |

[p. 10-11] **Table 2. Values of ϑ(x) for 10^10<=x<=10^15.** Obtained from [7] and (4.1). Columns x, ϑ(x), ψ(x)-ϑ(x).

| x | ϑ(x) | ψ(x)-ϑ(x) |
|---|---|---|
| 1E10 | 9999939830.657757 | 102289.175716 |
| 2E10 | 19999821762.768212 | 144339.622582 |
| 3E10 | 29999772119.815419 | 176300.955450 |
| 4E10 | 39999808348.775748 | 203538.541084 |
| 5E10 | 49999728380.731899 | 227474.729168 |
| 6E10 | 59999772577.550769 | 249003.320704 |
| 7E10 | 69999769944.203933 | 268660.720820 |
| 8E10 | 79999718357.195652 | 287365.266118 |
| 9E10 | 89999644656.090911 | 304250.688854 |
| 1E11 | 99999737653.107445 | 320803.322857 |
| 2E11 | 199999695484.246439 | 453289.609568 |
| 3E11 | 299999423179.995211 | 554528.646163 |
| 4E11 | 399999101196.308601 | 640000.361434 |
| 5E11 | 499999105742.583455 | 715211.001138 |
| 6E11 | 599999250571.436655 | 783167.715577 |
| 7E11 | 699998999499.845475 | 845911.916175 |
| 8E11 | 799999133776.084743 | 904203.190001 |
| 9E11 | 899998818628.952024 | 958602.924046 |
| 1E12 | 999999030333.096225 | 1009803.669232 |
| 2E12 | 1999998755521.470649 | 1427105.865316 |
| 3E12 | 2999997819758.987859 | 1746299.820370 |
| 4E12 | 3999998370195.717561 | 2016279.693623 |
| 5E12 | 4999998073643.711478 | 2253672.042145 |
| 6E12 | 5999997276726.877147 | 2467566.593710 |
| 7E12 | 6999996936360.165729 | 2665065.541181 |
| 8E12 | 7999997864671.383505 | 2848858.049155 |
| 9E12 | 8999996425300.244577 | 3021079.319393 |
| 1E13 | 9999996988293.034200 | 3183704.089025 |
| 2E13 | 19999995126082.228688 | 4499685.436490 |
| 3E13 | 29999995531389.845427 | 5509328.368277 |
| 4E13 | 39999993533724.316829 | 6359550.652121 |
| 5E13 | 49999992543194.263655 | 7109130.001413 |
| 6E13 | 59999990297033.626198 | 7785491.725387 |
| 7E13 | 69999994316409.871731 | 8407960.376833 |
| 8E13 | 79999990160858.304239 | 8988688.375101 |
| 9E13 | 89999989501395.073897 | 9531798.550749 |
| 1E14 | 99999990573246.978538 | 10045400.569463 |
| 2E14 | 199999983475767.543204 | 14201359.711421 |
| 3E14 | 299999986702246.281944 | 17388356.540338 |
| 4E14 | 399999982296901.085038 | 20074942.600622 |
| 5E14 | 499999974019856.236519 | 22439658.012185 |
| 6E14 | 599999983610646.997632 | 24580138.242324 |
| 7E14 | 699999971887332.157455 | 26545816.027402 |
| 8E14 | 799999964680836.091645 | 28378339.693784 |
| 9E14 | 899999961386694.231242 | 30098146.961102 |
| 1E15 | 999999965752660.939840 | 31724269.567843 |

[p. 9-24] Other calculations: direct inspection for ψ and ϑ maxima, intermediate ε between e^1500 and e^2000, interval tests and maximum at 2401 for Proposition 4.4, Corollary 4.5 parameter evaluation, π initial-value and extremum checks, gap-table comparisons and lower-end verification, reciprocal and log-weighted prime-sum checks, iterative p_k bounds and small-k verification; their thresholds, methods and reported values are in the individual proof blocks. The paper does not report elapsed computation times, code or full certificates for these checks.

## Remarks

[p. 2-3] The combination of verified RH height, zero-free region and explicit density estimates targets moderate x. Introductory consequences include ψ(x)=x+O*(59.2x/(log x)^4), ϑ(x)=x+O*(151.3x/(log x)^4) for x>=2 (Theorems 3.3,4.2), and p_k=k(log k+loglog k-1+(loglog k-2)/log k+O*(0.1/log k)) for k>=178974 (Lemma 5.14, Proposition 5.16).

[p. 16] [38] guarantees a prime in (x,x+x/16597) for x>=2010759.9. Corollary 5.5 improves [40]; the special method of [29] gives better k=0 results and is updated in [18].

[p. 19] **Remark 5.8.** In the notation of ψ̃(x) in [27], Theorem 5.7 bounds ϑ̃(x)=sum_(p<=x)(log p)/p. Improved constants for ψ̃(x) may be found by using Theorem 3.3 in Ramaré's proof.

## Cites

[p. 24-25] Source references used in the arguments (original numbers retained):
- [1] Apostol 1976: Theorem 4.3 partial summation for π.
- [2] Axler 2014; [3] Berkane and Dusart 2016: reciprocal π bounds.
- [4] Cesaro 1894; [5] Cipolla 1902: asymptotic nth-prime expansion (also cited for ϑ(p_k)).
- [6] Costa 1985 (corrigendum 1987): decomposition of ψ-ϑ, p.211.
- [7] Deléglise and Rivat 1998: computed ψ values underlying Table 2.
- [9] Dusart 1999: lower bound p_k>k(log k+loglog k-1) for k>=2.
- [10] Dusart 2016: Theorem 1.1, large-x explicit ψ,ϑ estimates.
- [11] Edwards 1974: §3.8, p.66, explicit formula (2.1).
- [12] Faber and Kadiri 2015: smoothed ψ estimate, Lemma 2.4 (2.19),(2.22)-(2.25),(2.27),(2.30); Platt height.
- [13] Gourdon 2004: announced RH verification for first 10^13 nontrivial zeros.
- [15] Ingham 1932: Theorem 23, π-li error.
- [16] Kadiri 2005: earlier zero-free region.
- [17] Kadiri 2013: explicit zero-density estimates.
- [18] Kadiri and Lumley 2014: effective short intervals.
- [19] Massias and Robin 1996: Theorem B(v), ϑ(p_k) upper bound, method for lower bound.
- [20] Mossinghoff and Trudgian 2015: Theorem 1, zero-free region R=5.573412.
- [21] Nicely 1999; [22] Nyman and Nicely 2003: maximal gaps.
- [23] Odlyzko 2001: accurately computed zero ordinates.
- [24] Oliveira e Silva, Herzog and Pardi 2014: Table 8, prime gaps to 4*10^18.
- [25] Panaitopol 2000: expansion for reciprocal π.
- [26] Platt and Trudgian 2016: first sign change, computational bound ϑ(x)<x below 1.39*10^17; cited also in proof of Theorem 5.1.
- [27] Ramaré 2013: estimates for ψ̃.
- [28] Ramaré 2016: Theorem 1.1, zero-density bound.
- [29] Ramaré and Saouter 2003: short effective intervals.
- [30] Riesel 1985: Table 3, π(10^15).
- [34] Rosser 1941: Theorem 19, zero-counting error.
- [35] Rosser and Schoenfeld 1962: Theorems 3,13,14,(3.38),19,24; Corollary 1; formulas (4.20),(4.21), p.87 tail estimate.
- [36] Rosser and Schoenfeld 1975: (2.30),(2.35) for modified Bessel function.
- [38] Schoenfeld 1976: Theorem 11 (7.2), pp.358,360; prior short interval.
- [39] Trudgian 2015: updated zero-counting error constants.
- [40] Trudgian 2016: prior short-interval comparison.
