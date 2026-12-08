L073 | pp 1-173 of 173 | done

# Autour de la fonction qui compte le nombre de nombres premiers

## Results

[p. 13–15] Chapter 1, §§1.1–1.3: estimates of ψ, θ, π, p_k. The introductory list includes the following numbered bounds (proofs for p_k and θ(p_k) are in later sections, not yet covered):

(1.1) θ(p_k) >= k(log k+loglog k-1+(loglog k-2.0553)/log k), k >= exp(22).
(1.2) θ(p_k) <= k(log k+loglog k-1+(loglog k-2)/log k), k >= 198.
(1.3) p_k >= k(log k+loglog k-1), k >= 2.
(1.4) p_k <= k(log k+loglog k-0.9484), k >= 39017.
(1.5) p_k <= k(log k+loglog k-1+(loglog k-1.8)/log k), k >= 27076.
(1.6) p_k >= k(log k+loglog k-1+(loglog k-2.25)/log k), k >= 2.

[p. 16] **Proposition 1.1 (Ellison [4], p.172).** For x > 1,
(ψ(x+)+ψ(x-))/2 = x-log(2π)-(1/2)log(1-1/x^2)-lim_(T->inf) sum_(|γ|<=T) x^ρ/ρ.

**Proposition 1.2 (Theorem 12 of Rosser [12]).** If 0 < δ < (x-1)/(xm),
ε_1=I_m(x,-δx)/((-x)^(m+1)δ^m)+mδ/2, ε_2=I_m(x,δx)/(x^(m+1)δ^m)+mδ/2, then
x(1-ε_1)-log(2π)-(1/2)log(1-1/x^2) <= ψ(x) <= x(1-ε_2)-log(2π)-(1/2)log(1-1/x^2).

**Proposition 1.3 (Theorem 1 of [14]).** ζ(s) has no zero in σ >= 1-1/(R log|t/17|), |t| >= 21, where R=9.645908801.

[p. 17] **Proposition 1.4 (Theorem 13 of Rosser [12]).**
(1.7) int_0^h g(x+z) dz = sum_ρ (-1/ρ) int_0^h (x+z)^ρ dz.

[p. 18] **Proposition 1.5 (Theorem 14 of Rosser [12]).**
I_m(x,±δx)=sum_ρ [x^(ρ+m)/(ρ(ρ+1)...(ρ+m))] sum_(j=0..m) (-1)^(j+m+1) binom(m,j)(1±jδ)^(ρ+m).

[p. 19] **Lemma 1.1 (Lemma 8 of [14]).** Let T_1,T_2 be nonnegative reals, m an integer >1, x>1, 0<δ<(x-1)/(xm). Let S_1,S_2,S_3,S_4 be given by (1.10),(1.13),(1.11),(1.14), respectively. Then
|ψ(x)-{x-log(2π)-(1/2)log(1-x^(-2))}|/x <= (S_1(m,δ)+S_2(m,δ))/sqrt(x)+S_3(m,δ)+S_4(m,δ)+mδ/2.

**Lemma 1.2 (Corollary of Lemma 7 of [14], p.255).** Let 2π<U<=V and Φ(y)>=0, differentiable for U<y<V. Let (W-y)Φ'(y)>=0 for U<y<V, with W not necessarily in [U,V]. Let Y be the median of {U,V,W}; choose j=0 or 1 so that (-1)^j(V-W)>=0. Then
sum_(U<γ<=V) Φ(γ) <= {1/(2π)+(-1)^j q(Y)} int_U^V Φ(y)log(y/(2π))dy+E_j(U,V),
where q(y)=(0.137 log y+0.443)/(y log y log(y/(2π))) and
E_j(U,V)=(1+(-1)^j)R(Y)Φ(Y)+(N(V)-F(V)-(-1)^j R(V))Φ(V)-(N(U)-F(U)+R(U))Φ(U).

[p. 20] **Lemma 1.3 (Lemma 9 of [14]).** δ>0, m a strictly positive integer. Put
(1.22) T_1=(1/δ)(2R_m(δ)/(2+mδ))^(1/m).
(1.23) Ω_1=(2+mδ)/(4π)*[(log(T_1/(2π))+1/m)^2+0.038207+1/m^2-2.82m/((m+1)T_1)].
If T_1>=158.84998, then S_1(m,δ)+S_2(m,δ)<Ω_1.

[p. 21] **Proposition 1.6 (Theorem 4 of [14]).** m positive integer, b>1/2, 0<δ<(1-exp(-b))/m, T_1 as (1.22) with T_1>=158.84998. Let A be as defined below with N(A)=F(A), Ω_1 as (1.23), and
(1.24) Ω_2=(0.159155)R_m(δ)z/(2m^2*17^m)*[zK_2(z,A')+2m log(17/(2π))K_1(z,A')]+R_m(δ)[2R(Y)φ_m(Y)-R(A)φ_m(A)],
where z=2X sqrt(m)=2sqrt(mb/R), A'=(2m/z)log(A/17), Y=max(A,17 exp(sqrt(b/((m+1)R)))), R_m by (1.12), R(T) by (1.18), φ_m by (1.16). Then x>=exp(b) implies
|ψ(x)-x|<εx, ε=Ω_1 exp(-b/2)+Ω_2 δ^(-m)+mδ/2+exp(-b)log(2π).

[p. 22] **Theorem 1.1 (Theorem 11, p.342 of [16]).** R=9.645908801 as in Proposition 1.3, X=sqrt(log x/R). With ε_0(x)=sqrt(8/(17π))*X^(1/2)exp(-X),
|θ(x)-x|<xε_0(x) for x>=101;
|ψ(x)-x|<xε_0(x) for x>=17.

[p. 23] **Proposition 1.7.**
(i) θ(x)<=ψ(x) for all x.
(ii) ψ(x)-θ(x)<sqrt(x)+(6/5)x^(1/3) for 10^8<=x<=10^16.
(iii) ψ(x)-θ(x)<1.43sqrt(x) for all x>0.
(iv) θ(x)<x for 0<x<=10^11.
(v) θ(x)<1.000081x for x>0.
(vi) |θ(x)-x|<0.0077629x/log x for x>1.04*10^7.

**Theorem 1.2.** Let b be a positive real. For x>=exp(b), |ψ(x)-x|<=εx, where ε is given in Table 1.1 at the end of the chapter.

**Corollary 1.1.** x>=exp(50) implies |ψ(x)-x|<=0.905*10^(-7)x.

[p. 24] **Theorem 1.3.**
1. |ψ(x)-x|<=0.006409x/log x for x>=exp(22).
2. |θ(x)-x|<=0.006788x/log x for x>=10544111.

[p. 25] **Theorem 1.4.** Put η_2=3.965, η_3=515, η_4=1717433. For x>1,
|θ(x)-x|<η_k x/log^k x.
One may also choose η_2=0.2 for x>=3594641.

[p. 27] §1.4.
**Lemma 1.4.** p_k>=k log k for k>=2; p_k<=k(log k+loglog k) for k>=6; p_k<=k log p_k for k>=4; p_k>=k(log p_k-2) for k>=5.

**Theorem 1.5.** For k>=2, p_k>=k(log k+loglog k-1), where p_k is the kth prime.

[p. 29] **Proposition 1.8.** Set f_β(k)=k(log k+loglog k-1+(loglog k-β)/log k). Suppose |θ(p_k)-p_k|<=ck for k>=k_0. Let β be a real satisfying
β(log k_0-1)>=log k_0(loglog k_0+1)-log^2 k_0 log(1+(loglog k_0-1)/log k_0+(loglog k_0-β-c log k_0)/log^2 k_0)+1-loglog k_0.
If θ(p_(k_0))>=f_β(k_0), then θ(p_k)>=f_β(k) for k>=k_0.

[p. 30] **Corollary 1.2.** For p_k>=10^11, θ(p_k)>=k(log k+loglog k-1+(loglog k-2.0548)/log k).

[p. 31] **Proposition 1.9.** Let k_0>=exp(exp(3)). Suppose |θ(x)-x|<=cx/log x for x>=p_(k_0). Then θ(p_k)>=k(log k+loglog k-1+(loglog k-β)/log k) for k>=k_0, with β a solution of
β=(log k_0(1+α)-loglog k_0+1)/(log k_0-1),
α=(1/2)(loglog k_0-a)^2/log k_0+a,
a=1-(loglog k_0-β)/log k_0+c.

[p. 32] **Corollary 1.3.** For k>=exp(30), θ(p_k)>=k(log k+loglog k-1+(loglog k-2.05)/log k).

**Theorem 1.6.** p_k>=k(log k+loglog k-1+(loglog k-2.25)/log k) for k>=2.

**Theorem 1.7.** p_k<=k(log k+loglog k-1+(loglog k-1.8)/log k) for k>=27076.

[p. 33] **Theorem 1.8.** For k>=39017, p_k<=k(log k+loglog k-0.9484).

[p. 35] §1.5.
**Proposition 1.10.** For k>=463, p_(k+1)<=p_k(1+1/(2 log^2 p_k)).

[p. 36] **Theorem 1.9.** For every x>=3275, there exists a prime p such that x<p<=x(1+1/(2 log^2 x)).
Better than Rosser & Schoenfeld's result for x>=3*10^39.

[p. 37] §1.6.
**Theorem 1.10.**
1. (x/log x)(1+1/log x)<=π(x) for x>=599.
2. π(x)<=(x/log x)(1+1.2762/log x) for x>1 (1.2762 chosen at x=p_258=1627).
3. π(x)<=(x/log x)(1+1.0992/log x) for x>=1.332*10^10.
4. π(x)<=x/(log x-1.1) for x>=60184.
5. π(x)>=x/(log x-1) for x>=5393.
6. (x/log x)(1+1/log x+1.8/log^2 x)<=π(x) for x>=32299.
7. π(x)<=(x/log x)(1+1/log x+2.51/log^2 x) for x>=355991.

[p. 42] §1.7.
**Theorem 1.11 (Schoenfeld [16], p.339).** Under RH, |π(x)-Li(x)|<(1/(8π))sqrt(x) log x for 2657<=x.

**Theorem 1.12.** Let R=9.645908801 and K=sqrt(8/(17π))/R^(1/4)≈0.2196. Then |π(x)-Li(x)|<2K(x/log^(3/4) x)exp(-sqrt(log x/R)) for 59<=x.

[p. 43] **Theorem 1.13 ([16], Theorem 11).** Let X=sqrt(log x/R) and ε_0(x)=sqrt(8/(17π))*X^(1/2)exp(-X). Then |θ(x)-x|<xε_0(x) for 101<=x.

[p. 44] §1.8: inequalities involving p_(ab), a p_b and b p_a.

**Proposition 1.11.** For a>=2 and b>=2, or b=1 and a>=5, p_(ab)>a p_b.

[p. 46] **Proposition 1.12.** For all a,b>=1, p_(ab+2)>a p_(b+1).

[p. 47] **Proposition 1.13.** For all a,b>=1, (a p_(b+1)+b p_(a+1))/2<p_(ab+2).

[p. 48–49] Unnumbered conclusions: p_(ab)<=a p_b+b p_a for a>91 and b>91; p_(ab+2)<=a p_(b+1)+b p_(a+1) for all positive integers a,b.

[p. 50] §1.9: Mandl's conjecture.
**Theorem 1.14.** For n>=9, (p_1+p_2+...+p_n)/n<p_n/2.

**Lemma 1.5.** For x>=11, Li(x)>=(x/log x)(1+1/log x).

**Lemma 1.6.** The following equalities hold:
int_a^x u/log u du=Li(x^2)-Li(a^2);
int_a^x u/log^2 u du=[2Li(u^2)-u^2/log u]_a^x.

[p. 52] **Proposition 1.14.** For n>=2, p_(floor(n/2))<=(1/n)sum_(i=1..n)p_i.

**Lemma 1.7.** Let S_k=sum_(i=1..k)p_i. For k>=305494, S_k>=(k^2/2)(log k+loglog k-3/2).

[p. 59] Chapter 2: Hardy–Littlewood's second conjecture.
(2.1) π(x+y)<=π(x)+π(y) for integers x,y>=2.

[p. 60] **Theorem 2.1 (Udrescu [16]).** If 0<ε<=1 and εx<=y<=x, then π(x+y)<π(x)+π(y) for x,y sufficiently large.

[p. 61] **Proposition 2.1.** Let k,l be integers. Equivalent:
(i) p_k+p_l<=p_(k+l-1);
(ii) for every x∈[p_(k-1),p_k) and y∈[p_(l-1),p_l), π(x+y)<=π(x)+π(y).

**Theorem 2.2.** π(2x)<=2π(x) for real x>=3 or x∈[0,1)∪[2,5/2).

[p. 62] **Proposition 2.2.** Let k,l be integers. Equivalent:
(i) p_k+p_l-1<=p_(k+l-1);
(ii) for every integer x∈[p_(k-1),p_k) and integer y∈[p_(l-1),p_l), π(x+y)<=π(x)+π(y).

[p. 63] **Corollary 2.1.** For every integer n>=2, π(2n)<=2π(n).

**Theorem 2.3 (Segal [15], Theorem 1).** (2.1) holds for all integers x,y>=2 iff for every integer n>=3 and every integer q with 1<=q<=(n-1)/2, p_n>=p_(n-q)+p_(q+1)-1.

**Conjecture 2.1.** For all k,l>=2, p_k+p_l-1<=p_(k+l-1).

**Theorem 2.4.** Inequality
(2.7) p_k+p_l<=p_(k+l-1)
holds if 1/109<=l/k<=109 and k,l>=3.

[p. 67] **Theorem 2.5.** Inequality (2.1) holds if 1/109<=y/x<=1 with x,y real >=3.

[p. 68] **Corollary 2.2.**
1. For real x>=3 and x=2, (π(x)+π(2x))/2<=π(3x)<=π(x)+π(2x).
2. For x>=3 and integer k, π(kx)<=kπ(x).

[p. 69] **Proposition 2.3.** For every γ∈(0,1/109) and k>=exp(3.1/log(1+γ)), p_(k+γk-1)>=p_k+p_(γk).

[p. 70] **Proposition 2.4.** In Definition 2.4, it is enough to calculate ρ*(x) for x=p-1 to verify (2.1). For k>=1, trivially p_(k+1)>=p_k+1, then p_(k+2)>=p_k+4, p_(k+3)>=p_k+6, p_(k+4)>=p_k+10, p_(k+5)>=p_k+12, ..., p_(k+31)>=p_k+130. [note: Definition 2.4 is a forward reference, not yet covered; intermediate inequalities are ellipsized in source.]

[p. 73] §2.1.5.
**Theorem 2.6.** For every x and every y with x<=y<=(7/5)x log x loglog x, π(x+y)<=π(x)+π(y).

[p. 74] **Proposition 2.5.** For almost every pair (x,y), π(x+y)<=π(x)+π(y).

**Definition 2.1.** A k-tuple is a vector (a_1,a_2,...,a_k) of k distinct ordered integers. Its size is k and its length l=a_k-a_1+1.

**Definition 2.2.** A k-tuple is admissible if for every prime there is at least one congruence class containing none of its elements.

[p. 75] **Definition 2.3.** A super-dense admissible k-tuple of length l is admissible, of size k>=2, and denser than the beginning of the sequence of primes: k>π(l).

**Definition 2.4.** ρ*(x)=max_k{k-tuple admissible of length x}, i.e. maximum size of an admissible tuple of length x.

**Lemma 2.1.** If f(t)~t/log t as t->inf, then T=o(t) iff f(T)=o(f(t)).

[p. 76] **Lemma 2.2.** Let t be an integer. Let T be such that removing from [1,t] one congruence class j_i modulo p_i for each p_i<=T finally leaves the empty set. One can choose T=o(t).

[p. 78] **Lemma 2.3.** Define T as in Lemma 2.2. Given an integer a>0, there exists an integer b such that each term of b+a,b+2a,...,b+ta is divisible by a prime p<=T.

**Lemma 2.4.** Let N be a positive integer. There exists x_0=x_0(N) such that for every integer x>=x_0, every real y and every integer a>0, there is an arithmetic progression of common difference a:
(a) of length t=floor(2N log x);
(b) whose first term b+a lies in (y,y+x];
(c) all of whose terms are divisible by primes <=(log x)/N.

[p. 79] **Lemma 2.5.** The residual set is admissible for sufficiently large x.

**Lemma 2.6.** The cardinality of the residual set exceeds π(x) by an asymptotic quantity greater than (log 2-2/N)x/log^2 x.

[p. 80] **Theorem 2.7.** The residual set constructed from an interval of length x is a super-dense admissible k-tuple for sufficiently large x.

**Corollary 2.3.** limsup_(n->inf) (p_(n+1)-p_n)/log p_n=+inf.

[p. 82] **Conjecture 2.2 (k-tuples conjecture).** Every admissible k-tuple is realized infinitely often, with number of occurrences up to x an Ω(x/log^k x).

**Conjecture 2.3.** π(x+y)<=π(x)+π(y) for x,y>=2. (Hardy–Littlewood's second conjecture; incompatible with Conjecture 2.2.)

[p. 89] Chapter 3: Estimation of ψ(x;k,l).
**Definition 3.1.** (a,b) is gcd(a,b). Euler's function φ(k)=sum_(1<=n<=k,(n,k)=1)1.
- Aim: for x>=x_0, |θ(x;k,l)-x/φ(k)|<xε(x), where ε(x)=o(1/log^a x) for every a>0. Announced for x>1,l=1,2: |θ(x;3,l)-x/2|<0.262x/log x. Under GRH(k,inf), announced for k<=432,x>=224: |ψ(x;k,l)-x/φ(k)|<=(11/(32π))sqrt(x)log^2 x (later proofs).

[p. 90] **Theorem 3.1 (Ramaré & Rumely [3]).** Let χ be a character of conductor k, H>=1000, and ρ=β+iγ a zero of L(s,χ) with |γ|>=H. There exists a computable constant C_1(χ,H) such that 1-β>=1/(R log(k|γ|/C_1(χ,H))), R=9.645908801.

**Lemma 3.1 (McCurley [1]).** C_2=0.9185,C_3=5.512; F(y,χ)=(y/π)log(ky/(2πe)), R(y,χ)=C_2 log(ky)+C_3. For χ a Dirichlet character of conductor k, real T>=1, N(T,χ) the number of zeros β+iγ of L(s,χ) in 0<β<1, |γ|<=T, |N(T,χ)-F(T,χ)|<=R(T,χ).

**Lemma 3.2 (from Rumely [3]).**
- GRH(k,10000) holds for k<=13.
- GRH(k,2500) holds for E_1={k<=72}, E_2={k<=112,k composite}, E_3={116,117,120,121,124,125,128,132,140,143,144,156,163,169,180,216,243,256,360,420,432}.

[p. 91] **Theorem 3.2 (McCurley [1]).** Let x>=1 real, m,k integers >1, 0<δ<(x-2)/(mx) real, T>0 real.
(3.1) A(m,δ)=δ^(-m)sum_(j=0..m)binom(m,j)(1+jδ)^(m+1).
Assume GRH(k,1). Then
(φ(k)/x)max_(1<=y<=x)|ψ(y;k,l)-y/φ(k)|<A(m,δ)sum_χ sum_(ρ∈℘(χ),|γ|>T)x^(β-1)/|ρ(ρ+1)...(ρ+m)|+(1+mδ/2)sum_χ sum_(ρ∈℘(χ),|γ|<=T)x^(β-1)/|ρ|+mδ/2+R̃/x,
where sum_χ is over all characters mod k, R̃=φ(k)[(f(k)+0.5)log x+4log k+13.4], f(k)=sum_(p|k)1/(p-1).

**Lemma 3.3.** Let χ be a character mod k and assume GRH(k,1). For T>=1,
sum_(ρ∈℘(χ),|γ|<=T)1/|ρ|<=Ẽ(T),
where Ẽ(T)=log^2 T/(2π)+(log(k/(2π))/π)log T+C_2+2[(1/π)log(k/(2πe))+C_2 log k+C_3].

[p. 93] **Lemma 3.4.** Let
(3.2) φ_m(t)=|t|^(-m-1)exp(-log x/(R log(k|t|/C_1(k)))),
R=9.645908801. Then
sum_(ρ∈℘(χ),|γ|>=T)x^β/|γ|^(m+1)+sum_(ρ∈℘(χ̄),|γ|>=T)x^β/|γ|^(m+1)<=x sum_(ρ∈℘(χ),|γ|>=T)φ_m(γ)+sqrt(x)sum_(ρ∈℘(χ),|γ|>=T)1/|γ|^(m+1).
[note: statement does not explicitly repeat the zero-free-region threshold T>=H.]

**Lemma 3.5.** N(y)=N(y,χ), F(y)=F(y,χ), R(y)=R(y,χ). Let 1<U<=V, φ positive and differentiable on U<y<V. Let W satisfy (W-y)φ'(y)>=0 there (W need not be in [U,V]). Let Y be the median of U,V,W. Choose j=0 or 1 such that (-1)^j(V-W)>=0. Then
sum_(U<|γ|<=V)φ(γ)<=(1/π)int_U^V φ(y)log(ky/(2π))dy+(-1)^j C_2 int_U^V φ(y)/y dy+B_j(Y,U,V),
where B_j(Y,U,V)=[1+(-1)^j]R(Y)φ(Y)+[N(V)-F(V)-(-1)^j R(V)]φ(V)-[N(U)-F(U)+R(U)]φ(U).

[p. 94] **Theorem 3.3.** Integer k>=1, real H>=1000, assume GRH(k,H). Let x_0 be real, integer m>=1, real 0<δ<(x_0-2)/(mx_0), Y as in Lemma 3.5. Put
(3.3) Ã=(1/π)int_H^inf φ_m(y)log(ky/(2π))dy+C_2 int_H^inf φ_m(y)/y dy.
(3.4) B̃_H=B_0(Y,H,inf).
(3.5) C̃_H=(log(kH/(2π))+1/m)/(mπH^m).
(3.6) D̃_H=(2C_2 log(kH)+2C_3+C_2/(m+1))/H^(m+1).
Then for all x>=x_0,
(φ(k)/x)max_(1<=y<=x)|ψ(x;k,l)-y/φ(k)|<=A(m,δ)(φ(k)/2)[Ã+B̃_H+(C̃_H+D̃_H)/sqrt(x)]+(1+mδ/2)φ(k)Ẽ(H)/sqrt(x)+mδ/2+R̃/x.
[note: printed ψ(x;k,l) inside maximum, not ψ(y;k,l) as in Theorem 3.2 and the proof. Theorem 3.2 was stated for m,k>1; here m,k>=1.]

[p. 95] **Lemma 3.6 (functions related to Bessel functions).** K_ν(z,u)=(1/2)int_u^inf t^(ν-1)H^z(t)dt, z>0,u>=0, H^z(t)={H(t)}^z=exp(-z(t+1/t)/2). K_ν(z,0)=K_ν(z), standard Bessel-function notation. Recall
(3.8) K_1(z)<=sqrt(π/(2z))exp(-z)(1+3/(8z)).
(3.9) K_2(z)<=sqrt(π/(2z))exp(-z)(1+15/(8z)+105/(128z^2)).

[p. 96] **Lemma 3.7.** K_ν(z,x)+K_(-ν)(z,x)=K_ν(z); thus K_ν(z,x)<=K_ν(z) for ν>=0.
[note: both terms have x as lower limit in the printed identity, which is not the complementary-limits identity obtained by t->1/t.]

**Lemma 3.8 (Rosser & Schoenfeld, 1975).** Q_ν(z,x)=x^(ν+1)exp(-z(t+1/t)/2). If z>0 and x>1, then K_1(z,x)<Q_1(z,x) and K_2(z,x)<(x+2/z)Q_1(z,x). [note: t in Q_ν is free as printed.]

**Lemma 3.9.** With X=sqrt(log x/R), z_m=2X sqrt(m)=2sqrt(m log x/R), U_m=(2m/z_m)log(kH/C_1(k))=sqrt(Rm/log x)log(kH/C_1(k)),
Ã=(2 log x/(πRm))(k/C_1(k))^m K_2(z_m,U_m)+(2/π)log(C_1(k)/(2π))sqrt(log x/(Rm))(k/C_1(k))^m K_1(z_m,U_m)+2C_2 sqrt(log x/(R(m+1)))(k/C_1(k))^(m+1)K_1(z_(m+1),U_(m+1)).

[p. 97] **Proposition 3.1.** For integer k>=1:
1. f(k)<=log k/log 2.
2. Let N_i=prod_(n<=i)p_n. If k<N_(i+1), then f(k)<=f(N_i)<=(sum_(n=1..i)log p_n)/log 2.
3. Let ω(n)=sum_(p|n)1. Then f(k)<=f(N_(ω(k))).

[p. 99] **Theorem 3.4.** Let X=sqrt(log x/R), H>=1000, k integer <=H, and
ε=2sqrt(kφ(k)/(C_1(k)sqrt(π)))(1+(15/16+log(C_1(k)/(2π)))/(2X))X^(3/4)exp(-X).
Assume GRH(k,H). If ε<=0.588 and X>=sqrt(2)log(kH/C_1(k)), then |ψ(x;k,l)-x/φ(k)|<=εx/φ(k).

[p. 100] **Lemma 3.10.**
Ã+B̃_H+(C̃_H+D̃_H+3Ẽ(H))/sqrt(x)+2R̃/(xφ(k))<F_1,
where F_1 is defined in the preceding proof (p.99).

[p. 102–103] §3.3: method with m=2.
**Corollary 3.1 (of Lemma 3.5).** Under the additional hypothesis 2π/k<U,
sum_(U<|γ|<=V)φ(γ)<=[1/π+(-1)^j q(Y)]int_U^V φ(y)log(y/(2π))dy+B_j(Y,U,V),
where q(y)=(-1)^j C_2/[y log(ky/(2π))].
[note: printed integral has log(y/(2π)), unlike log(ky/(2π)) in Lemma 3.5 and in the subsequent applications; q includes (-1)^j in its definition as well as in the coefficient.]

**Lemma 3.11.** For A(m,δ) defined by (3.1), put R_m(δ)=[1+(1+δ)^(m+1)]^m. Then A(m,δ)<=R_m(δ)/δ^m.

**Theorem 3.5.** Let k be an integer >1, R=9.645908801, H>=1000, and assume GRH(k,H). Let C_1(k) be as defined in Theorem 3.1. Choose X_0,X_1,X_2,X_3 satisfying
exp(X_0)/sqrt(X_0)=H sqrt(kφ(k)/(2πC_1(k))),
exp(X_1)/X_1=10φ(k),
X_2=kC_1(k)/(2πφ(k)),
X_3=2kπe/(C_1(k)φ(k)).
Let C=min(C_1(k),32π), X_4=max(10,X_0,X_1,X_2,X_3), ε(X)=3 sqrt(k/(φ(k)C)) X^(1/2)exp(-X). For all x with X=sqrt(log x/R)>=X_4,
|ψ(x;k,l)-x/φ(k)|, |θ(x;k,l)-x/φ(k)| < ε(sqrt(log x/R))x.

**Corollary 3.2.** Same notation as Theorem 3.5. Let X_5>=X_4 and c=ε(X_5). For x>=exp(RX_5^2),
|ψ(x;k,l)-x/φ(k)|, |θ(x;k,l)-x/φ(k)|<cx.

[p. 115] §3.4: application to k=3.
**Theorem 3.6.** For x>1, |θ(x;3,l)-x/2|<0.262x/log x.

§3.5: full GRH.
**Proposition 3.2 ([7], p.294).** Under GRH(k,inf), ψ(x;k,l)=x/φ(k)+O(sqrt(x)log^2 x).

[p. 115–116] **Theorem 3.7.** Let x>=10^10, k integer, assume GRH(k,inf).
1. If k<=45 log x, |ψ(x;k,l)-x/φ(k)|<=(1/(4π))sqrt(x)log^2 x.
2. If k<=432, |ψ(x;k,l)-x/φ(k)|<=(11/(32π))sqrt(x)log^2 x.

[p. 118] **Corollary 3.3.** For all k cited in Lemma 3.2 and x>=224,
|ψ(x;k,l)-x/φ(k)|<=(11/(32π))sqrt(x)log^2 x.
[note: full GRH(k,inf) is the context and is needed for x>=10^10 by Theorem 3.7; not restated explicitly in this corollary.]

[p. 121] Chapter 4: π(x) in arithmetic progressions.
**Definition 4.1.** π(x;k,l)=sum_(p<=x,p≡l mod k)1.

**Theorem 4.1.** For l=1 or 2:
(i) x/(2 log x)<π(x;3,l) for x>=151;
(ii) π(x;3,l)<0.55x/log x for x>=229869.

**Lemma 4.1.** Let I_n=int_a^x dt/log^n t. Then I_n=x/log^n x-a/log^n a+nI_(n+1). Moreover (x-a)/log^n x<=I_n<=(x-a)/log^n a.

**Theorem 4.2 (Theorem 2 of [6]).** For 1<=x<=10^10, every k<=72 and every l coprime to k,
max_(1<=y<=x)|θ(y;k,l)-y/φ(k)|<=2.072sqrt(x).
For x>=10^10 and k=3 or 4, |θ(x;k,l)-x/φ(k)|<=0.002238x/φ(k).

[p. 123] **Lemma 4.2 (McCurley [5]).** For x>=91807 and d=0.49585, θ(x;3,l)>=dx.

[p. 128–129] **Definition 4.2.** φ(x,a)=#{n<=x : p|n => p>p_a}; equivalently
φ(x,a)=floor(x)-sum_(1<=i<=a)floor(x/p_i)+sum_(1<=i<j<=a)floor(x/(p_i p_j))-sum_(1<=i<j<k<=a)floor(x/(p_i p_j p_k))+... .
It counts integers <=x not divisible by p_1,...,p_a.

[p. 129] **Theorem 4.3.** With the preceding notation, for a>=1 and x>=p_a,
π(x;k,l)=π(p_a;k,l)+φ(x,a;k,l)-δ(l)-P_2(x,a;k,l)-P_3(x,a;k,l)-...,
where δ(l)=1 if l=1 and 0 otherwise.

[p. 148] Unnumbered open question: with p(n;k,l) the nth prime congruent to l mod k, is
p(n;k,l)>=nφ(k)(log n+loglog n-1+log φ(k))?
(No quantifier range beyond the definition is provided.)

## Notation

[p. 8–13] p prime, p_k kth prime (p_1=2), log natural; source ln_2 x denotes loglog x, not log^2 x. θ(x)=sum_(p<=x) log p; ψ(x)=sum_(p,ν:p^ν<=x) log p (ν positive integer); π(x)=sum_(p<=x)1; Li(x)=lim_(ε->0)(int_0^(1-ε)dt/log t+int_(1+ε)^x dt/log t). f~g means lim_(x->inf)f(x)/g(x)=1.
For coprime integers k,l, 1<=l<k, ψ(x;k,l)=sum_(p,ν:p^ν<=x,p≡l (mod k)) log p; θ(x;k,l)=sum_(p<=x,p≡l (mod k))log p; π(x;k,l)=sum_(p<=x,p≡l (mod k))1; φ(k)=sum_(1<=n<=k,gcd(n,k)=1)1. [note: ψ is defined using p≡l, not p^ν≡l, in this introduction.]

[p. 16–20] s=σ+it; ρ=β+iγ nontrivial zero of ζ; ψ(x±) one-sided limits. For smoothing:
g(x)=ψ(x)-x+log(2π)+(1/2)log(1-1/x^2).
I_m(x,h)=int_0^h ... int_0^h g(x+y_1+...+y_m)dy_1...dy_m (m integrals).
T_1,T_2 positive reals, regions R_1: β<=1/2, 0<|γ|<=T_1; R_2: β<=1/2,T_1<|γ|; R_3: β>1/2,0<|γ|<=T_2; R_4: β>1/2,T_2<|γ|.
N(T)=number of zeros with 0<γ<=T.
(1.17) F(T)=(T/(2π))log(T/(2π))-T/(2π)+7/8.
(1.18) R(T)=0.137 log T+0.443 loglog T+1.588 (bound for |N(T)-F(T)|; [12], p.223).
(1.19) K_ν(z,x)=(1/2)int_x^inf t^(ν-1)exp(-z(t+1/t)/2)dt, z>0,x>=0,ν real.
A: all nontrivial zeros with 0<γ<=A have β=1/2; choose A such that N(A)=F(A). [14] used A=1894438.51...; [5] permits A=545439823.215... (adopted).

[p. 29–31] f_β(k)=k(log k+loglog k-1+(loglog k-β)/log k); h_a(k)=k(log k+loglog k-1+(loglog k-a)/log k). In §1.4 ε(x) bounds relative error in θ or ψ as specified in each step; Table 1.1 supplies ψ errors.

[p. 34] M_(p_(k_0),p_(k_1))=max_(k∈[k_0,k_1])(Li(p_k)-π(p_k)).
[p. 37–41] Partial summation identity used throughout §1.6:
(1.10.a) π(x)=π(u)-θ(u)/log u+θ(x)/log x+int_u^x θ(y)/(y log^2 y)dy (2<=u<=x).
[p. 42–44] In §1.7, R and K as Theorem 1.12, X and ε_0 as Theorem 1.13.

[p. 44–49] In §1.8, a,b positive integer prime indices. p_(ab+2) has index ab+2, not prime value p_(ab)+2. α,β are constants in nth-prime bounds, chosen locally. Br(a), S(a) are cutoff functions defined in the proof of the unnumbered bound following Proposition 1.13.

[p. 50–54] S_k=sum_(i=1..k)p_i; [n/2] integer part of n/2. s(k)=(k^2/2)(log k+loglog k-3/2), f(k)=s(k)-k log k in Lemma 1.7.

[p. 59–70] Chapter 2 citation numbers start again at [1]. γ=l/k in Theorem 2.4, and y/x in ray formulation. Throughout §2.1.3 take y<=x by symmetry. p(k,coeff)=k(log k+loglog k-coeff). h_1,h_2 defined in proof of Theorem 2.4. Prime-index expression p_(γk) implicitly requires integral index, as in l=γk in source. ρ*(x) in Proposition 2.4 refers to Definition 2.4 later in chapter.

[p. 70–74] m(x,c),M(x,d): lower and upper bounds on π(x). π(x,c)=(x/log x)(1+1/log x+c/log^2 x). In the second-order argument d=1.8,c=2.51 (note reversal of roles of c,d from first-order argument), y=xg(x), g(x)=O(log x loglog x). Δ first denotes π(x)+π(y)-π(x+y), later π(x,d)+π(y,d)-π(x+y,c), a lower bound. A,B,C auxiliary expressions in proof of Theorem 2.6. A_1,A_2 planar areas in proof of Proposition 2.5.

[p. 74–79] k-tuple K=(a_1,...,a_k), length l=a_k-a_1+1, ρ*(x) as Definition 2.4. T is a prime cutoff for covering [1,t] by one residue class per prime. In Lemma 2.2, M>=3, C_M=prod_(M<p<exp(M))(1-1/p); ψ(x,y)=#{n<=x:P^+(n)<=y} (de Bruijn smooth-number counting function, distinct from Chebyshev ψ), P^+(n) largest prime factor of n, u=log t/log M. Residual set (§2.2.2): integers in (-x/2,x/2), for integers x,N with N>=3, after removing all multiples of primes <x/(N log x). Here N is a fixed parameter, not the cardinality variable N of Lemma 2.2.

[p. 81–84] Integer t realizes K iff all t+a_i are prime. Shift first offset to zero: p=t+a_1 realizes (0,b_2,...,b_k), b_i=a_i-a_1. P_x(K)=number of integers <x realizing K; ~_c denotes conjectural asymptotic equivalence. M in §2.2.4 is the prime cutoff for admissible shifts.

[p. 89–102] Chapter 3 notation (citation numbering restarts).
- ρ=β+iγ a nontrivial zero of Dirichlet L(s,χ), 0<β<1; ℘(χ) multiset of such zeros. GRH(k,H): for every χ mod k all these zeros with |γ|<=H have β=1/2. φ(k) Euler's totient; R=9.645908801, distinct from R(y,χ) in Lemma 3.1. H_χ is the verified height for χ; C_1(k)=min_(χ mod k)C_1(χ,H_χ).
- N(T,χ),F(y,χ),R(y,χ),C_2,C_3: Lemma 3.1. A(m,δ),R̃,f(k): Theorem 3.2. Ẽ(T): Lemma 3.3; φ_m(t): (3.2), distinct from φ(k); B_j: Lemma 3.5. Ã,B̃_H,C̃_H,D̃_H: (3.3)–(3.6). X=sqrt(log x/R), W_m: (3.7) below; K_ν,H^z,Q_ν,z_m,U_m: Lemmas 3.6–3.9. N_i is a primorial in Proposition 3.1, distinct from zero count N(T,χ); ω(k) counts distinct prime factors. F_1 and f=φ(k)F_1 in §3.2 are local, distinct from zero-count approximation F and arithmetic function f(k).

[p. 102–113] §3.3 notation: R_m(δ) as Lemma 3.11; T=(C_1(k)/k)exp(νX); 1/sqrt(m+1)<=ν<=1; d=log(C_1(k)/(2π)); Y=X(1-ν)^2/ν (different from median Y in Lemma 3.5); U''=X^2/log(kH/C_1(k)), V''=X^2/log(kT/C_1(k))=X/ν. Γ(ν,x)=int_x^inf e^(-u)u^(ν-1)du. G_0=ν^2(ν+d/X), G_1=(m-1)ν^2/(mν^2-1)*(ν+(1+dm)/(mX)), G_2=R_m(δ)(1+πq(T))/2^m; r remainder, ε_1 principal bound plus remainder, K as (3.11). Ã_1,Ã_2 are respectively sums over |γ|<=T and |γ|>T in the proof of Theorem 3.5. C̃_T,D̃_T defined as (3.5),(3.6) with H replaced by T. f(ν),H(ν) local functions in the T-compatibility argument, not f(k) or verified height H.

[p. 116–117] §3.5: x_0=10^10, δ=log x/(πsqrt(x)), T=2R_1(δ)/(δ(2+δ)); δ_1=log x_0/(πsqrt(x_0)), d_1=1+δ_1(1+δ_1)/(2+δ_1); A=C_2 log((2kπsqrt(x)/log x)R_1(δ)/(2+δ))+C_3+C_2/4 (local A, not A(m,δ)); ε' the majorant of ε sqrt(x)/φ(k) in Theorem 3.7.

[p. 121–125] Chapter 4 reference numbers are local. I_n=int_a^x dt/log^n t. K=max_(l=1,2)(π(10^5;3,l)-θ(10^5;3,l)/log(10^5)), KK corresponding minimum. c_0=1.002238/2, c=0.498881, d=0.49585. J(x,α) lower majorant defined in proof of Theorem 4.1(i).

[p. 126–139] [x]=floor(x). P_m(x,a;k,l)=number of positive integers <=x congruent to l mod k that are products of m primes >p_a, allowing repetitions. P_m(x,a)=P_m(x,a;1,1). φ(x,a) (two-argument sieve count) as Definition 4.2; φ(x,a;k,l) restricts that count to residue l mod k. These are distinct from Euler's totient φ(k). δ(l) as Theorem 4.3. m_k=prod_(i=1..k)p_i, m_a=lcm(k,prod_(p<=p_a)p) in residue-class period formula; c_0,c_i,c_ij,... are negative representatives of CRT solutions in (4.7), unrelated to c_0 above. π_(k,l)(x)=π(x;k,l), φ_(k,l)(x,a)=φ(x,a;k,l).

[p. 142–148] N(R)=number of irreducibles of Z[i] in closed disk D(0,R); Δ(x)=π(x;4,3)-π(x;4,1). p(n;k,l) in Conclusion is nth prime in progression l mod k.

## Proofs

[p. 8–11] Introduction.
- ψ(x)~θ(x)~x iff π(x)~x/log x; ψ=x+o(x) iff for every ε>0 some x_0(ε) gives |ψ(x)-x|<εx for x>=x_0.
- Chebyshev: 0.92x/log x<π(x)<1.11x/log x for x>=30. Then π(2x)>0.92*2x/log(2x)>1.11x/log x>π(x) for x>=30; check smaller x directly => Bertrand for x>1.
- π(x)~Li(x); integration by parts Li(x)=(x/log x)(1+1/log x+2/log^2 x+O(1/log^3 x)).
- Hardy–Littlewood conjecture π(x+y)<=π(x)+π(y) for x,y>=2; equivalent to (y,y+x] containing no more primes than (0,x]. Author announces almost-everywhere validity and incompatibility with the prime k-tuples conjecture (no numerical counterexample found at the time).
- θ(x;k,l)~x/φ(k), π(x;k,l)~x/(φ(k)log x). Announced |θ(x;k,l)-x/φ(k)|<xε(x), ε decays faster than all inverse log powers; for l=1,2 and x>1, |θ(x;3,l)-x/2|<0.262x/log x; x>=151 implies π(x;3,l)>x/(2log x). Exact counting by Eratosthenes or combinatorial sieve using primes <=sqrt(x); reported largest computed π argument 10^20. Later chapters supply arguments.

[p. 13–15] §1.1: input estimates and announced results.
- Cesaro [2], Cipolla [3]:
p_k=k[log k+loglog k-1+(loglog k-2)/log k-((loglog k)^2-6loglog k+11)/(2log^2 k)+O((loglog k/log k)^3)].
- [16] Thm 7 (5.6b*) p.357 and note p.360: |ψ(x)-x| and |θ(x)-x|<0.0077629x/log x for x>1.04*10^7. Thm 8 p.360: for x>1, |θ(x)-x|<η_k x/log^k x with η_2=8.0720,η_3=10644,η_4=1.6570*10^7.
- [6] Massias–Robin: θ(p_k)>=k(log k+loglog k-1+(loglog k-2.1)/log k) for k>=495634; (1.2) for k>=198; p_k>=k(log k+loglog k-1.002872) for k>=2; (1.3) for k>=2 assuming RH; p_k<=k(log k+loglog k-0.9427) for k>=15985; (1.5) for k>=27076 assuming RH; p_k>=k(log k+loglog k-1+1.8loglog k/log k) for k>=13 [note: 1.8 coefficient is as printed].
- [13] Thm 1: (x/log x)(1+1/(2log x))<π(x) for x>=59, π(x)<(x/log x)(1+3/(2log x)) for x>1; Thm 2: x/(log x-1/2)<π(x) for x>=67, π(x)<x/(log x-3/2) for x>exp(3/2).
- (1.2) is due to [9]. Other announced consequences: [x,x+x/(2log^2 x)] contains a prime for x>=3275; (x/log x)(1+1/log x)<=π(x) for x>=599; π(x)<=(x/log x)(1+1.2762/log x) for x>1; π(x)>=x/(log x-1) for x>=5393; π(x)<=x/(log x-1.1) for x>=60184; π(x)>=(x/log x)(1+1/log x+1.8/log^2 x) for x>=32299; π(x)<=(x/log x)(1+1/log x+2.51/log^2 x) for x>=355991. Proofs deferred to subsequent sections.

[p. 16] §1.2: Rosser–Schoenfeld method.
**Proposition 1.1.** <= complex integration, inversion and residue theorems; cited [4], p.172.
**Proposition 1.2.** <= [12], Thm 12 (cited, no proof here).
**Proposition 1.3.** <= [14], Thm 1 (cited, no proof here).

[p. 17] **Proposition 1.4.** <= [12], Thm 13.
- m integer >1. For R_1,R_3, integrate (1.7) m-1 further times for h=δx => summand -(x^(ρ+m)/ρ) int_0^δ ... int_0^δ (1+y_1+...+y_m)^ρ dy_1...dy_m.
- Absolute bound via x^(β+m)/|ρ| times integral of (1+y_1+...+y_m)^ρ [note: exponent ρ printed in the majorant; it is a complex exponent].
(1.8) x^(β+m)/|ρ| * (2+mδ)/2 * δ^m bounds this absolute value.
- h=-δx for lower bound => |1+y_1+...+y_m|<=1, so same (1.8).
- For R_1, x^(β+m)<=x^(m+1)/sqrt(x).
(1.9) X=sqrt(log x/R).
- For R_3, x^(β+m)<=x^(m+1)exp(-X^2/log(γ/17)) <= Proposition 1.3.
- Conjugate zeros give sum_(0<|γ|<=T)=2sum_(0<γ<=T) and sum_(|γ|>T)=2sum_(γ>T).
[p. 18]
(1.10) S_1(m,δ)=2sum_(β<=1/2,0<γ<=T_1)(2+mδ)/(2|ρ|).
(1.11) S_3(m,δ)=2sum_(β>1/2,0<γ<=T_2)[(2+mδ)/(2|ρ|)]exp(-X^2/log(γ/17)).
- Thus S_1/sqrt(x), S_3 bound the respective contributions to |I_m|/(x^(m+1)δ^m).

**Proposition 1.5.** <= [12], Thm 14. For R_2,R_4, use the finite difference representation in the statement.
(1.12) R_m(δ)=((1+δ)^(m+1)+1)^m.
- |sum_(j=0..m)(-1)^(j+m+1)binom(m,j)(1±jδ)^(ρ+m)|<=R_m(δ).
- Bound x^(β+m) as for R_1,R_3 respectively.
(1.13) S_2(m,δ)=2sum_(β<=1/2,T_1<γ) R_m(δ)/(δ^m |ρ(ρ+1)...(ρ+m)|).
(1.14) S_4(m,δ)=2sum_(β>1/2,T_2<γ) R_m(δ)exp(-X^2/log(γ/17))/(δ^m |ρ(ρ+1)...(ρ+m)|).

[p. 19] **Lemma 1.1.**
- |I_m(x,±δx)|/(δ^m x^(m+1))<=(S_1+S_2)/sqrt(x)+S_3+S_4 <= sum over four regions.
- Apply Proposition 1.2 to obtain statement.
- For γ>0, 1/|ρ(ρ+1)...(ρ+m)|<=γ^(-m-1). Need sums
(1.15) sum_ρ φ_m(γ).
(1.16) φ_m(y)=y^(-m-1)exp(-X^2/log(y/17)).

**Lemma 1.2.** <= [14], Lemma 7 (cited, no proof here); use (1.17),(1.18) to bound sums over zeros by integrals.

[p. 20] **Lemma 1.3.**
- For m!=0, by integration:
(1.20) int_U^V y^(-m-1)log(y/(2π))dy=(1+m log(U/(2π)))/(m^2 U^m)-(1+m log(V/(2π)))/(m^2 V^m).
(1.21) int_U^V y^(-m-1)exp(-X^2/log(y/17))log(y/(2π))dy=z^2/(2m^2*17^m)[K_2(z,U')-K_2(z,V')]+z log(17/(2π))/(m17^m)[K_1(z,U')-K_1(z,V')].
- In (1.21), z=2X sqrt(m), U'=(2m/z)log(U/17), V'=(2m/z)log(V/17); change variable y=17 exp(zt/(2m)).
- Apply Lemma 1.2 and these integrals to S_1,S_2; bound of [14] gives (1.22),(1.23); sum_(0<γ<=D)1/|ρ| computed directly at D=158.84998. [omitted: underlying derivation in cited Lemma 9, not reproduced by author, p.20]

[p. 21–22] **Proposition 1.6.** The author supplies the details not given in [14].
- T_2=0 => S_3=0.
- Source writes S_4=2sum_(β>1/2,γ>0) R_m(δ)exp(-X^2 log(γ/17))/(δ^m |ρ(ρ+1)...(ρ+m)|)<(R_m(δ)/δ^m)sum_(γ>A)φ(γ), φ=φ_m as in (1.16), using β=1/2 through A. [note: printed exponential is a product rather than the quotient in (1.14), and the factor 2 disappears in the displayed bound. Source also refers to (1.13) for S_3.]
- sum_(γ>A)φ(γ)<={1/(2π)+q(y)}int_A^inf φ(y)log(y/(2π))dy+E_0 <= Lemma 1.2 (called Proposition 1.2 here); E_0=2R(Y)φ(Y)-R(A)φ(A), Y=max(A,W), since N(A)=F(A), (W-y)φ'(y)>=0 for y>A.
- φ'_m(y)=y^(-m-2)exp(-X^2/log(y/17))[-(m+1)+X^2/log^2(y/17)].
- Source concludes φ'_m(y)>=0 for y>=17 exp(sqrt(X^2/(m+1))). [note: inequality direction conflicts with displayed derivative.]
- int_A^inf φ_m(y)log(y/(2π))dy=z^2/(2m^2+17^m)K_2(z,A')+z log(17/(2π))/(m17^m)K_1(z,A') <= (1.21). [note: plus sign in first denominator printed here and p.22, unlike product in (1.21),(1.24).]
- q(Y)<=q(A)<=7*10^(-9); x>=exp(b); z=2sqrt(mb/R), A'=(2m/z)log(A/17).
- Printed bound S_4<(R_m(δ)/δ^m)(1/(2π)+7*10^(-9)) [z^2/(2m^2+17^m)K_2(z,A')+z log(17/(2π))/(m17^m)K_1(z,A')]+E_0.
- S_3+S_4<=Ω_2 δ^(-m) <= (1.24).
- |ψ(x)-(x-log(2π)-(1/2)log(1-1/x^2))|/x<=Ω_1/sqrt(x)+Ω_2δ^(-m)+mδ/2 <= Lemmas 1.1,1.3.
- |ψ(x)-x|<=(Ω_1 exp(-b/2)+Ω_2δ^(-m)+mδ/2+exp(-b)log(2π))x. [note: proof ends with non-strict <=, statement uses <.]

**Theorem 1.1.** <= [16], Thm 11 p.342. Three computational regimes of Rosser–Schoenfeld: x<=10^8 direct tables/calculation; 10^8<=x<=exp(4000) pointwise computation of Proposition 1.6 integrals; x>=exp(4000) analytic majorization of integrals.

[p. 23] §1.3.
**Proposition 1.7.**
- (i) ψ(x)=sum_(k>=1)θ(x^(1/k)) => θ(x)<=ψ(x).
- (ii) <= [7].
- (iii) <= [13], Thm 13.
- (iv)–(vi) <= [16], p.360.

**Theorem 1.2 and Corollary 1.1.**
- [5]: first 1500000001 zeros in critical strip simple, β=1/2. RH verified for 0<σ<1,0<t<A=545439823.215... .
- Replace A=1894438.51... of [14] by this A; N(A)=F(A) verified. Proposition 1.6 and Maple give Table 1.1 (also reproduce Rosser–Schoenfeld with old A).
- b=50, δ=0.947265625*10^(-8), m=18 => ε<=0.905*10^(-7); checked independently with Pari.

[p. 23–24] Bounding θ through 10^11: either directly sum log p, or use extrema of Li(x)-π(x) from [1].
- ρ_1(a,b)=min_(p_k∈[a,b])(Li(p_k)-k); R_1(a,b)=max_(p_k∈[a,b])(Li(p_k)-k).
- r(a,b)=min_(x∈[a,b])(Li(x)-π(x)); R(a,b)=max_(x∈[a,b])(Li(x)-π(x)).
- r(a,b)>=min(ρ_1(a,b)-1/2,Li(a)-π(a)); R(a,b)<=max(R_1(a+1,b)+1+1/2,Li(b)-π(b)).
- Split [0,10^11] into [a_i,b_i]. θ(x)=π(x)log x-int_2^x π(y)/y dy = π(x)log x-int_2^100 π(y)/y dy-int_100^x [(π(y)-Li(y))/y+Li(y)/y]dy.
(1.25) θ(x)>=x-(Li(x)-π(x))log x+C+sum_([a_i,b_i]:100<=a_i,b_i<=b) r(a_i,b_i)log(b_i/a_i)+r(b,x)log(x/b),
C=Li(100)log 100-100-int_2^100 π(y)/y dy, b upper end of last interval not containing x. If π(x) unknown, upper bound Li(x)-π(x) by R(a,x). Exchange r and R in (1.25) for upper θ bound. Gives Table 1.2.

**Theorem 1.3.**
- Table 1.1: for intervals exp(b)<=x<=exp(c), bound |ψ(x)-x|<=εx<=C x/log x. Printed (b,c,ε,C):
  (22,23,2.78652*10^(-4),6.409*10^(-3)); intermediate factor 23*2.78652*10^(-4);
  (23,30,1.8436*10^(-4),5.5308*10^(-3));
  (30,600,0.978*10^(-5),5.868*10^(-3));
  (600,2000,0.75*10^(-7),1.5*10^(-4)).
- Proposition 1.7(ii): |ψ(x)-θ(x)|<sqrt(x)+(6/5)x^(1/3) for 10^8<=x<=10^16 => <0.00037871 x/log x for exp(22)<=x<=exp(30).
- Proposition 1.7(iii): |ψ(x)-θ(x)|<1.43sqrt(x) for x>0 => <1.32*10^(-5)x/log x for x>=exp(30).
- For x>=exp(2000), Theorem 1.1 bounds both |ψ(x)-x| and |θ(x)-x| by 0.00164 x/log x.
- Hence θ and ψ bounds above exp(22); Table 1.2 plus computer extends θ down to 10544111. Proposition 1.7(vi) almost optimal.

[p. 25–26] **Theorem 1.4.**
- k=2, x>=exp(3220): Theorem 1.1 gives |θ(x)-x|<xε(x)<η_2 x/log^2 x with η_2=0.19923.
- For 1.04*10^7<=x<=exp(25): |θ(x)-x|<=0.0077629x/log x<=0.1941x/log^2 x.
- Table 1.1: for exp(b)<=x<=exp(c), |ψ(x)-x|<=εx<=C x/log^2 x; printed (b,c,ε,C):
  (25,30,10^(-4),0.09);
  (30,100,10^(-5),0.1);
  (100,1300,0.9*10^(-7),0.1521);
  (1300,1800,0.6*10^(-7),0.1944);
  (1800,2000,0.42*10^(-7),0.168);
  (2000,2300,0.37*10^(-7),0.196);
  (2300,2500,0.292*10^(-7),0.1825);
  (2500,2750,0.244*10^(-7),0.18453);
  (2750,3220,0.19*10^(-7),0.197).
- exp(25)<=x<=exp(30): |ψ(x)-θ(x)|<sqrt(x)+(6/5)x^(1/3)<0.0023725x/log^2 x.
- x>=exp(30): |ψ(x)-θ(x)|<1.43sqrt(x)<0.0004x/log^2 x.
- k=3: |θ(x)-x|<=0.0077629x/log x => <=310.516x/log^3 x for x<=exp(200) (within the valid range of the starting bound).
- x>=exp(200): |ψ(x)-θ(x)|<1.43sqrt(x)<=0.5*10^(-36)x/log^3 x.
- For exp(b)<=x<=exp(c), source prints |θ(x)-x|<=εx<=C x/log^3 x with:
  (200,1800,0.8561317*10^(-7),500);
  (1800,2300,0.419134*10^(-7),510);
  (2300,2500,0.2917036*10^(-7),456);
  (2500,2750,0.243946*10^(-7),508);
  (2750,3000,0.1877*10^(-7),507);
  (3000,3341,0.137602*10^(-7),514).
- x>=exp(3341): Theorem 1.1 => |θ(x)-x|<=514.826x/log^3 x.
- k=4: starting from |θ(x)-x|<=0.0077629x/log x, source prints |θ(x)-x|<=1676786.4x/log^3 x for x<=exp(600). [note: exponent 3 printed in the k=4 paragraph.]
- x>=exp(600): |ψ(x)-θ(x)|<1.43sqrt(x)<=10^(-119)x/log^4 x.
- For exp(b)<=x<=exp(c), |θ(x)-x|<=εx<=C x/log^4 x, with printed (b,c,ε,C):
  (600,2000,0.744205*10^(-7),1190728);
  (2000,2500,0.3675*10^(-7),1435547);
  (2500,2750,0.243946*10^(-7),1395162);
  (2750,3000,0.1877*10^(-7),1520370);
  (3000,3342,0.137602*10^(-7),1716527).
- x>=exp(3342): Theorem 1.1 => |θ(x)-x|<=1717433x/log^4 x.
- Computer check x<=1.04*10^7: |θ(x)-x|<=0.2x/log^2 x for x>=3594641, and <=3.9648085...x/log^2 x for x>1; extremal value 3.9648085... chosen for p_17. [note: final printed bound is non-strict; theorem uses strict <. The proof does not spell out separate small-x checks for k=3,4.]

[p. 27] §1.4.
**Lemma 1.4.**
- First inequality <= [11]; second <= [12].
- Last two <= [12]: x/log x<π(x)<x/(log x-2) (ranges of the input inequalities not stated here).

**Theorem 1.5.**
- Earlier bounds: p_k>=k(log k+loglog k-3/2) [14]; p_k>=k(log k+loglog k-1.0072629) [9]; [6] establishes the desired bound for k<=exp(598) and k>=exp(1800).
- For 3<=p_k<=10^11, claim <= [9], Lemma 3 p.375.
- For 10^11<=p_k<=exp(530), θ(p_k)-p_k<=c p_k/log p_k, c=0.0077629 <= [16]; p_k<=k log p_k (k>=4) => p_k>=θ(p_k)-ck.
[p. 28]
- (1.5.a) θ(p_k)>=k(log k+loglog k-1+(loglog k-2.1454)/log k) for k>=3 <= [9], p.376.
- Thus p_k>=k(log k+loglog k-1+(loglog k-2.1454)/log k-c); (loglog k-2.1454)/log k decreasing on the relevant interval, minimum >c.
- For p_k>=exp(1800), |θ(p_k)-p_k|<=η_4 p_k/log^4 p_k<=η_4 k/log^3 p_k with η_4=1.657*10^7; (1.5.a) => p_k>=θ(p_k)-η_4 k/(1800^2 log k)>=k(log k+loglog k-1+(loglog k-7.26)/log k). Here loglog k>7.49.
- Remaining interval: θ(p_k)-p_k<ψ(p_k)-p_k<p_k ε(p_k). By (1.5.a), p_k>=k(log k+loglog k-1+(loglog k-2.1454)/log k)-p_k ε(p_k)=k(log k+loglog k-1+(loglog k-2.1454)/log k-(p_k/k)ε(p_k)) (source writes >= for the second relation).
- Need (loglog k-2.1454)/log k-(p_k/k)ε(p_k)>=0.
[p. 29]
- Source uses p_k>=k(log k+loglog k-0.9427) [6] to require ε(p_k)<=(loglog k-2.1454)/(log k(log k+loglog k-0.9427)). [note: inequality sign >= is printed here, contrary to the upper bound cited later in Theorem 1.8 and to the direction needed.]
- For 530<=log p_k<=1800, ε(p_k)<=1.6*10^(-6) suffices and holds.
- Remark: Rosser–Schoenfeld values of ε(x) appear insufficient in (exp(598),exp(1800)).

**Proposition 1.8.** First method of bounding θ(p_k) below.
- Assume p_k>=h_a(k)=k(log k+loglog k-1+(loglog k-a)/log k) for k>=k_0.
- θ(p_k)-θ(p_(k_0))=sum_(n=k_0+1..k)log p_n>=sum_(n=k_0+1..k)log h_a(n).
- f'_β(k)=log k+loglog k+(loglog k-β+1)/log k-(loglog k-(β+1))/log^2 k.
[p. 30]
- log p_k>=log h_a(k)=log k+loglog k+log(1+(loglog k-1)/log k+(loglog k-a)/log^2 k).
- If f'_β<=log h_a, then f_β(k)-f_β(k_0)=int_(k_0)^k f'_β(x)dx<=sum_(n=k_0+1..k)log h_a(n)<=θ(p_k)-θ(p_(k_0)).
- Equivalent sufficient inequality: (loglog k+1-β)/log k-(loglog k-(β+1))/log^2 k<=log(1+(loglog k-1)/log k+(loglog k-a)/log^2 k).
- Rearrange: β(log k-1)>=log k(loglog k+1)-log^2 k log(1+(loglog k-1)/log k+(loglog k-a)/log^2 k)+1-loglog k.
- p_k>=θ(p_k)-ck => choose a=β+c log k, giving β(log k-1)>=(log k)(loglog k+1)-(log^2 k)log(1+(loglog k-1)/log k+(loglog k-β-c log k)/log^2 k)+1-loglog k. [note: source states condition at k_0 only; does not separately justify propagation to k>=k_0 or detail induction of the lower bound assumed in the proof.]
- For c=0.007, computed (log k_0,β): (22,2.0553), (23,2.0532), (25,2.04975), (30,2.04397), (100,2.02961), (1000,2.0156), (2000,2.0128).

**Corollary 1.2.**
- k_0=4118054814, c=0.006788 => β=2.0548 by Proposition 1.8. Verify from a table θ(10^11)>=f_2.0548(k_0).
- Drawback: must verify θ(p_(k_0))>=f_β(k_0), requiring evaluation of θ for large x.

[p. 31] **Proposition 1.9.** Second method, no initial θ(p_(k_0)) check.
- Apply [9], Lemma 1, with a=1 and log k_0>=exp(a+2), as in [9], Theorem 7 => initial β_0.
- |θ(p_k)-p_k|<=ck permits repeat with a=1-(loglog k_0-β_0)/log k_0+c.
- Sequence {β_k}_k converges; limit solves (at k=k_0)
β={log k[1+(1/2)(loglog k-1+(loglog k-β)/log k-c)^2/log k+1-(loglog k-β)/log k+c]-loglog k+1}/(log k-1).
- k_0->inf => β->2+c.
- For c=0.007, computed (log k_0,β): (exp(3),2.0675), (25,2.056), (30,2.04938), (1000,2.01356), (2000,2.0128).

[p. 32] **Corollary 1.3.** <= Proposition 1.9, previous table at log k_0=30.

**Theorem 1.6.**
- θ(x)<x for 0<x<10^11 => p_k>=θ(p_k)>=k(log k+loglog k-1+(loglog k-2.1454)/log k) by (1.5.a) [note: (1.5.a) was stated for k>=3; k=2 not treated explicitly here].
- x>=exp(4000): |θ(x)-x|<xε(x)<η_2 x/log^2 x by Theorem 1.1, η_2=0.040033. For p_k>=exp(4000), p_k>=θ(p_k)-η_2 p_k/log^2 p_k>=k(log k+loglog k-1+(loglog k-2.1-0.040033)/log k).
- For 10^11<=p_k<=exp(4000), p_k>=θ(p_k)/(1+ε)>=(1-ε)θ(p_k)>=k(log k+loglog k-1+(loglog k-β)/log k-ε(log k+loglog k-1+(loglog k-β)/log k)), β=2.0548 by Corollary 1.2.
- f(ε,k)=-β-ε(log k+loglog k-1+(loglog k-β)/log k)log k.
- Choose ε=ε(10^11)=0.00008 => f(ε,exp(30))>-2.1319; repeat on small intervals up to exp(4000) => f(ε,k)>-2.25 for p_k between exp(22) and exp(4000) (as printed). [omitted: individual intermediate interval endpoints and errors, not supplied in source, p.32.]

[p. 32–33] **Theorem 1.7.**
- p_k/log^2 p_k<=k/log k <= Lemma 1.4.
- For p_k>=3594641, Theorem 1.4: |θ(x)-x|<xε(x)<η_2 x/log^2 x, η_2=0.2.
- By (1.2), p_k<=θ(p_k)+η_2 p_k/log^2 p_k<=k(log k+loglog k-1+(loglog k-2+0.2)/log k).
- Finish by machine check.

[p. 33] **Theorem 1.8.**
- Theorem 1.7 => p_k<=k(log k+loglog k-0.9484) for x>=exp(33) [note: source writes x instead of specifying k or p_k].
- |θ(p_k)-p_k|<=ε(p_k)p_k => p_k<=θ(p_k)+ε(p_k)p_k. By (1.2), enough g(k)=-1+(loglog k-2)/log k+ε(p_k)p_k/k<-0.9484 for 4118054813<=k<=exp(30).
- Use p_k<=k(log k+loglog k-0.9427) [6].
[p. 34]
- ε(p_k)=0.000079989+1/sqrt(10^11) for 10^11<=p_k<=exp(30); ε(p_k)=10^(-5)+1.43/sqrt(exp(30)) for p_k>=exp(30).
- For p_k<=10^11: let α=0.9484 and f(k)=k(log k+loglog k-α). If Li(f(k))-π(p_k)>=M_(p_(k_0),p_(k_1))=max_(k∈[k_0,k_1])(Li(p_k)-π(p_k)), then p_k<=f(k) by monotonicity of Li.
- g(k)=Li(f(k))-k, g'(k)=(1+1/log k-α-log(1+(loglog k-α)/log k))/(log k+loglog k+log(1+(loglog k-α)/log k)). g' admits minimum at log k≈exp(2+α+2/exp(2+α)); minimum >0 for α=0.9484.
- Table below establishes Li(f(k))-π(p_k)>=M_(p_(k_0),p_(k_1)) for 170368<=k<=4118054813 (2312573<=p_k<=10^11). π-values from [8], Table 3, e.g. π(10^7)=664579. Maxima from [1].
| k | p_k upper bound | Li(f(k))-k | R_1=M |
|---:|---:|---:|---|
|170368|2.315*10^6|261.0004|M_(2*10^6,5*10^6)=261|
|348512|5*10^6|414.1091|M_(5*10^6,10^7)=346|
|664578|10^7|634.5851|M_(10^7,2*10^7)=435|
|1270606|2*10^7|983.965|M_(2*10^7,5*10^7)=692|
|3001133|5*10^7|1788.864|M_(5*10^7,5*10^8)=1724|
|26355866|5*10^8|8890.45|M_(5*10^7,10^10)=7048|
|455052510|10^10|93238.1|M_(10^10,10^11)=17065|
- Direct check k=39017..170367 with Pari (gp).

[p. 34–35] §1.5. [16] gives a prime in (x,x+x/16597) for x>=2010759.9.

**Proposition 1.10.**
- Assume p_k>=h_(α_0)(k), p_k<=h_(α_1)(k) for k>=k_0 (h as in Proposition 1.8).
- p_k(1+γ/log^2 p_k)-p_(k+1)=p_k-p_(k+1)+γ p_k/log^2 p_k>=h_(α_0)(k)-h_(α_1)(k+1)+γ p_k/log^2 p_k.
- Expand last difference as k(log k-log(k+1)+loglog k-loglog(k+1)+(loglog k-α_0)/log k-(loglog(k+1)-α_1)/log(k+1))-(log(k+1)+loglog(k+1)-1+(loglog(k+1)-α_1)/log(k+1))+γ p_k/log^2 p_k.
- log k-log(k+1)=-log(1+1/k); loglog k-loglog(k+1)=-log(1+log(1+1/k)/log k).
- (loglog k-α_0)/log k-(loglog(k+1)-α_1)/log(k+1)>=(α_1-α_0)/log(k+1), since log x/x decreasing for x>=1/e, hence f(k)>=f(k+1), f(x)=loglog x/log x. [note: printed threshold 1/e, not e; monotonicity of f also depends on x.]
- Sufficient to choose γ such that
(1.26) γ p_k/log^2 p_k>=k(log(1+1/k)+log(1+log(1+1/k)/log k)+(α_0-α_1)/log(k+1))+(log(k+1)+loglog(k+1)-1+(loglog(k+1)-α_1)/log(k+1)).
[p. 36]
- Need γ>α_0-α_1 for (1.26) eventually. p_k/log^2 p_k>=k log k/(log k+loglog k)^2.
- Source asserts (1.26) with γ=1/2 if log(k+1)/2>=(α_0-α_1)(log k+loglog k). α_0=2.25, α_1=1.8 => choose k>=exp(82).
- [16], Theorem 12 gives prime in (x,x+x/16597) for x>=2010759.9; take x=p_k => proposition for 2010759.9<=p_k<=exp(91).
- [16], p.355: p_(n+1)-p_n<=652 for p_n<=2.686*10^12.
- p_k/(2 log^2 p_k)>=k/(2(log k+loglog k))>=652 when k>=2*10^4 => proposition in that range of p_k.
- k=463..20000 direct computer verification.

[p. 36–37] **Theorem 1.9.**
- For x>=2, choose k with p_k<=x<p_(k+1).
- x(1+1/(2 log^2 x)) increasing => p_k(1+1/(2 log^2 p_k))<=x(1+1/(2 log^2 x)).
- Proposition 1.10 => x<p_(k+1)<=x(1+1/(2 log^2 x)) for x>=p_463=3299.
- For x>=3274.0111, 3299<x(1+1/(2 log^2 x)); take p=3299 if x<3299. Thus x>=3275 suffices.

[p. 37] §1.6.
**Theorem 1.10.** π(x)=(x/log x)(1+1/log x+2/log^2 x+O(1/log^3 x)).

Lower bound, initial coefficient 0.992:
- For x>=10^8, (1.10.a) with u=p. θ(x)>=x-0.024x/log x for x>=758711 <= [16], Thm 7 p.357.
- p>=758711 => π(x)>=θ(x)/log x+x/log^2 x+π(p)-θ(p)/log p-p/log^2 p+(2-0.024)int_p^x dy/log^3 y.
[p. 38]
- θ(x)>=x-0.0077629x/log x for x>=1.04*10^7; choose p=p_61000=760267 with θ(p)<p. Then π(p)-θ(p)/log p-p/log^2 p+(2-0.024)int_p^x dy/log^3 y>=0 for x>=10^8.
- Thus π(x)>=(x/log x)(1+(1-0.008)/log x) for x>=10^8.
- [13], Thm 16 p.72: Li(x)-Li(sqrt(x))<π(x) for 11<x<=10^8. For 1859<=x<=10^8, Li(x)-Li(sqrt(x))>=(x/log x)(1+0.992/log x).
- For k=1..284, p_284=1861, machine check π(p_k-1/2)=k-1>=(p_k/log p_k)(1+0.992/log p_k) true for k>=110. So π(x)>=(x/log x)(1+0.992/log x) for x>=p_109=599. Sharpen below using order-2 θ estimate.

Upper bounds, parts 2 and 3:
- [16], p.360: θ(x)<x for 0<x<=10^11; θ(x)<1.000081x for x>0; |θ(x)-x|<=0.0077926x/log x for x>=1.04*10^7. [note: printed 0.0077926 differs from 0.0077629 in Proposition 1.7(vi).]
- Let b=0.0077926,c=1.000081,K=10^11. By (1.10.a) with u=2, for x>=K,
π(x)=θ(x)/log x+int_2^K θ(y)/(y log^2 y)dy+int_K^x θ(y)/(y log^2 y)dy
< (x/log x)(1+b/log x)+int_2^K dy/log^2 y+int_K^x dy/log^2 y+b int_K^x dy/log^3 y
= (x/log x)(1+b/log x)+[y/log^2 y]_2^x+2int_2^x dy/log^3 y+b int_K^x dy/log^3 y
< (x/log x)(1+(b+1)/log x)+2x/log^3 x+6int_2^x dy/log^4 y+b[y/log^3 y]_K^x+3b int_K^x dy/log^4 y.
[p. 39]
- int_K^x dy/log^4 y=int_K^sqrt(x) dy/log^4 y+int_sqrt(x)^x dy/log^4 y<(sqrt(x)-K)/log^4 K+(x-sqrt(x))/log^4 sqrt(x) when sqrt(x)>=K.
- For π(x)<=(x/log x)(1+β/log x), sufficient:
β>b+1+(2+b)/log x+(log^2 x/x)[6int_2^K dy/log^4 x-bK/log^3 K+(6+3b)((sqrt(x)-K)/log^4 K+(x-sqrt(x))/log^4 sqrt(x))].
[note: printed log^4 x, not log^4 y, inside first integral.]
- β>=1.03 works for x>=exp(100).
- By (1.10.a) at u=K, π(x)<π(K)-θ(K)/log K+cx/log x+c int_K^x dy/log^2 y=π(K)-θ(K)/log K+cK/log K+c(Li(x)-Li(K))=M+c Li(x), M constant.
- Δ(x)=(x/log x)(1+β/log x)-(M+c Li(x)); Δ'(x)=((1-c)log^2 x+(β-1)log x-2β)/log^3 x.
- Δ'=0 at log x=(-(β-1)±sqrt((β-1)^2+8β(1-c)))/(2(1-c)).
- π(K)=4118054813, θ(K)/log K>(K/log K)(1-0.007/log K); β=1.0992 yields negative local minimum at x_0≈exp(22.5775)<K but Δ(K)>0. Thus π(x)<(x/log x)(1+1.0992/log x) for K<=x<=exp(100), and for x>=1.332*10^10 by [1] and large-x bound. For x<=K, π(x)<Li(x) by [13], Thm 16 p.72, and [1] (in relevant range).
[p. 40]
- Δ(x,β)=(x/log x)(1+β/log x)-Li(x), minimum at x=exp(2β/(β-1)). For β_0=1.276103273, minimum -9.972985.
- [1] gives minimum Li(x)-π(x) on [10^n,10^(n+1)], n=0..10. Hence (x/log x)(1+β_0/log x)-π(x)=Δ(x,β_0)+(Li(x)-π(x))>0 for x>=10^4 (using these tables within range and preceding large-x bound).
- Check k=1..1230: π(p_k)=k<=(p_k/log p_k)(1+β_0/log p_k). β_0 chosen to include k=258. Part 2 follows using 1.2762.

Parts 4–7 and final part 1:
- x_0=1.04*10^7, K=π(x_0)-θ(x_0)/log x_0; π(x_0)=689382, θ(x_0)=10395445.63690637...
- J(x;a)=K+x/log x+a x/log^3 x+int_(x_0)^x (1/log^2 y+a/log^4 y)dy.
- By (1.10.a) and |θ(x)-x|<=0.2x/log^2 x for x>x_0, J(x;-0.2)<=π(x)<=J(x;0.2) for x>=x_0.
- M(x;c)=(x/log x)(1+1/log x+c/log^2 x); J'(x;a)=1/log x+a/log^3 x-2a/log^4 x; M'(x;c)=1/log x+(c-2)/log^3 x-3c/log^4 x.
[p. 41]
- Choose c>2+a; J'<M' when log x>(3c-2a)/(c-2-a). For c=2.51, machine check J(10^11;0.2)<M(10^11;2.51); Li(x)<M(x;2.51) for x>=10^7. Verify small values => π(x)<M(x;2.51) for x>=355991 (part 7).
- m(x;d)=(x/log x)(1+1/log x+d/log^2 x); J'>m' by choosing d<=2-a (as printed). Take d=1.8; m(x_0;1.8)<J(x_0;-0.2); machine check small values => π(x)>m(x;1.8) for x>=32299 (part 6). [note: printed sufficient derivative condition d<=2-a is inconsistent with derivative comparison for a=-0.2; chosen value is 1.8.]
- For lower bound x/(log x-b), compare derivatives with J: choose b<=1. For b=1,a=-0.2, J'(x;-0.2) exceeds derivative of x/(log x-1) for x>1 (as stated; x=e singular). x_0/(log x_0-1)<J(x_0;-0.2). Machine check 5393<=x<=1.04*10^7 gives x/(log x-1)<=π(x) (part 5).
- (x/log x)(1+a/log x)<x/(log x-a) for x>exp(a); part 3 => π(x)<=x/(log x-1.1) for x>=1.332*10^10.
- k(x)=x/(log x-1.1), compare to Li. Source prints k'(x)-1/log x=-(200 log^2 x-3630 log x+1331)/((10 log x-11)^3 x log^2 x). [note: this expression does not equal the derivative difference as stated.]
[p. 42]
- Source concludes k'(x)-1/log x>0 on [10^6,10^11]; Li(10^6)<k(10^6) => Li(x)<k(x) there. Machine check up to 10^6 gives part 4 for x>=60184.
- Part 1: use inequality 6 and machine check down to x=599.

[p. 42] §1.7. Seek explicit x_0,C such that for every x>x_0, |π(x)-Li(x)|<Cx exp(-sqrt(log x)); definition Li as in Notation.
**Theorem 1.11.**
- <= [16], p.339, under RH from |θ(x)-x|<(1/(8π))sqrt(x)log^2 x. [note: only this one proof line is supplied, without a range or derivation for the θ bound.]

**Theorem 1.12.**
[p. 43]
- π(x)-Li(x)=θ(x)/log x+int_2^x θ(t)/(t log^2 t)dt-int_2^x dt/log t-Li(2)
=(θ(x)-x)/log x+2/log 2+int_2^x (θ(t)-t)/(t log^2 t)dt-Li(2).
- Theorem 1.13 => |(θ(x)-x)/log x|<(x/log x)ε_0(x)=K x log^(-3/4) x exp(-sqrt(log x/R)) for x>=101.
- |int_2^x (θ(t)-t)/(t log^2 t)dt|<=int_2^x |θ(t)-t|/(t log^2 t)dt<=int_2^101 |θ(t)-t|/(t log^2 t)dt+int_101^x ε_0(t)/log^2 t dt.
- f(t)=ε_0(t)/log^2 t=K log^(-7/4) t exp(-sqrt(log t/R)). Set a=7/5, g(t)=K t/log^a t exp(-sqrt(log t/R)).
- g'(t)=K exp(-sqrt(log t/R))(1/log^a t-a/log^(a+1) t-1/(2sqrt(R)log^(a+1/2) t)).
- x_0=101; f<g' for x>=x_0 => int_(x_0)^x ε_0(t)/log^2 t dt<int_(x_0)^x g'(t)dt=K[t/log^a t exp(-sqrt(log t/R))]_(x_0)^x.
- θ(t)<t for 0<=t<=x_0 => int_2^(x_0) |θ(t)-t|/(t log^2 t)dt=int_2^(x_0) dt/log^2 t-int_2^(x_0) θ(t)/(t log^2 t)dt.
[p. 44]
- Let p_l<=x_0<p_(l+1). int dt/(t log^2 t)=[-1/log t].
- Source gives int_2^(x_0) θ(t)/(t log^2 t)dt=sum_(k=1..l)[(sum_(n=1..k)log p_n)(1/log p_k-1/log p_(k+1))]+(sum_(n=1..l)log p_n)(1/log p_l-1/log x_0). [note: printed first sum runs to l, not l-1; overlaps the final term.]
- int_2^101 |θ(t)-t|/(t log^2 t)dt≈3.44088426.
- Combining and dropping -Li(2) as in source:
|π(x)-Li(x)|<K x/log^(3/4) x exp(-sqrt(log x/R))+K x/log^(7/5) x exp(-sqrt(log x/R))+2/log 2+int_2^(x_0) |θ(t)-t|/(t log^2 t)dt-K x_0/log^(7/5) x_0 exp(-sqrt(log x_0/R))
<2K x/log^(3/4) x exp(-sqrt(log x/R)) for x>=452.
- [1]: max_(prime p∈[100,1000])([Li(p)+1/2]-π(p))=10. Since 2K x/log^(3/4) x exp(-sqrt(log x/R))>10 for x>160, result holds for x>160 (remaining small range).
- max_(x∈[p_k,p_(k+1)])(Li(x)-π(x))<=Li(p_(k+1))-π(p_k)=Li(p_(k+1))-k. Graph both functions in Maple => |π(x)-Li(x)|<2K x/log^(3/4) x exp(-sqrt(log x/R)) for 59<=x; also |π(x)-Li(x)|<0.44 x/log^(3/4) x exp(-sqrt(log x/R)) for 41<=x.

[p. 43] **Theorem 1.13.** <= [16], Thm 11; same θ estimate as Theorem 1.1. Invoked in proof of Theorem 1.12.

[p. 44–45] §1.8.
**Proposition 1.11.**
- Input (i) p_k>=k(log k+loglog k-α), α=1 for k>=2 (Theorem 1.5); (ii) p_k<=k(log k+loglog k-β), β=1/2 for k>=20 ([13]).
- p_(ab)>=ab(log(ab)+loglog(ab)-α) for ab>=2; a p_b<=ab(log b+loglog b-β) for b>=20.
- Δ=p_(ab)-a p_b>=ab(log a+β-α+log(1+log a/log b))>0 for a>=2,b>=20.
- For b<=19, exact p_b gives Δ>=a[b(log(ab)+loglog(ab)-α)-p_b]. Sufficient b(log(ab)+loglog(ab)-α)>p_b.
- Maple: for b=1..19, set P_b=ithprime(b), a=2; while b(log(ab)+loglog(ab)-1)<P_b, increment a; output b,a. Largest a obtained: 10. [note: stopping comparison in program is < rather than <= despite strict target.]
- Check 2<=a<=10,1<=b<=19: inequality p_(ab)>a p_b fails for b=1,a=2,3,4; holds for b>=2,a>=2 or b=1,a>=5.
- Source also states non-strict inequality holds except (b=1,a=2..4), in tested domain.

[p. 46] **Proposition 1.12.**
- Same bounds with α=1,β=1/2. For b+1>=20,a>=2,
p_(ab+2)-a p_(b+1)>=(ab+2)(log(ab+2)+loglog(ab+2)-1)-a(b+1)(log(b+1)+loglog(b+1)-1/2).
- Expand and divide by ab; lower bound log(ab+2)-log(b+1)+loglog(ab+2)-loglog(b+1)-1+1/2+(2/(ab))(log(ab+2)+loglog(ab+2)-1)-(1/b)(log(b+1)+loglog(b+1)-1/2).
- >=log 2+log(1+log 2/log(b+1))-1+1/2+0-(1/b)(log(b+1)+loglog(b+1)-1/2)>0 (as printed). [note: the displayed final lower bound is not positive at b=19; retain source's sign conclusion without repair.]
- For b<=18, exact p_(b+1) gives p_(ab+2)-a p_(b+1)>=(ab+2)(log(ab+2)+loglog(ab+2)-1)-a p_(b+1)>=a[b(log(ab+2)+loglog(ab+2)-1)-p_(b+1)]+2(log(ab+2)+loglog(ab+2)-1)>=a[b(log(ab+2)+loglog(ab+2)-1)-p_(b+1)].
- Find smallest a for each b=1..18 such that b(log(ab+2)+loglog(ab+2)-1)>=p_(b+1); maximum a=17. Machine verifies strict inequality for b=1..18 and a<=16.

[p. 47] **Proposition 1.13.**
- p_(ab+2)>a p_(b+1) and p_(ab+2)>b p_(a+1) <= Proposition 1.12 and symmetry.
- Add: 2p_(ab+2)>a p_(b+1)+b p_(a+1).

[p. 47–48] Unnumbered bound p_(ab)<=a p_b+b p_a.
- [9] bounds (i) p_k>=k(log k+loglog k-α), α=1.0072629, k>=2; (ii) p_k<=k(log k+loglog k-β), β=0.9385, k>=7022.
- A=ab(log(ab)+loglog(ab)-β)>=p_(ab); B=a[b(log b+loglog b-α)]+b[a(log a+loglog a-α)]<=a p_b+b p_a.
- A<=B iff
(1.27) loglog(ab)-β<=loglog a+loglog b-2α.
- Step 1: f=A-B. For a=b, (1.27) becomes loglog(a^2)-β<=2loglog a-2α iff a>=exp(exp(log 2-β+2α))=352... . f(353,353)<0. Source asserts ∇f negative for a>=3,b>=3, hence f(a,b)<=f(353,353)<=0 for a,b>=353. Hypothesis ab>=353^2>=7022 holds. [note: monotonicity of f=A-B, rather than f/(ab), asserted without justification in this range.]
- Step 2: for a<353 and b arbitrary, use exact p_a; sufficient ab(log(ab)+loglog(ab)-β)-ab(log b+loglog b-α)-b p_a<=0 iff a[log a+log(1+log a/log b)-(β-α)]<=p_a iff log a/log b<=exp(p_a/a+(β-α)-log a)-1 iff b>=Br(a)=exp(log a/(exp(p_a/a+(β-α)-log a)-1)).
- Require also ab>=7022; choose S(a)=ceil(max(Br(a),7022/a)), compute for a=2..353.
- Step 3: aS(a)<=10^6 for a=2..353, so check remaining pairs with first million primes. Inequality does not always hold; in particular holds for a=4..62,b>=2715; a=2,3 and 63..90,b>=a; a>91,b>91.
- Step 4: a=1 trivial; b<a handled by symmetry. Conclusion: p_(ab)<=a p_b+b p_a for a>91,b>91.

[p. 48–49] Adjusting upper bound.
- Candidate improvements:
(1.28) p_(ab)<=(a-1)p_b+b p_a.
(1.29) p_(ab)<=a p_(b-1)+b p_a.
- For (1.28), A_1=(a-1)p_b+b p_a=ab[log(ab)+loglog a+loglog b+O(1)]-b[log b+loglog b+O(1)], B=p_(ab)=ab[log(ab)+loglog(ab)+O(1)].
- g(a,b)=(A_1-B)/(ab)=loglog a+loglog b-loglog(ab)-(1/a)(log b+loglog b+O(1))+O(1).
- For fixed a>0, lim_(b->inf)g(a,b)=lim_(b->inf)(-log b/a)=-inf => (1.28) false at infinity.
- For (1.29), A_2=a p_(b-1)+b p_a=ab[log(b-1)+log a+loglog a+loglog(b-1)+O(1)]-a[log(b-1)+loglog(b-1)].
- A_2-B=a[b log((b-1)/b)+b loglog(b-1)-log(b-1)+b loglog a-b loglog(ab)+O(b)]=a h(a,b).
- Source asserts lim_(b->inf)h(a,b)=lim_(b->inf)b loglog a=+inf for fixed a>=16, hence (1.29) true at infinity but false for small a,b. [note: displayed O(b) error alone does not establish asserted limit for fixed a.]
- Adjust first index: seek k such that p_(ab-k)<=a p_b+b p_a for all a,b; small-value study suggests k=33 (not established; p_(ab-k) undefined when ab<=k).
- Alternative: p_(ab+2)<=a p_(b+1)+b p_(a+1).
- Step 1 of preceding method gives inequality for a,b>=230.
- Step 2: a p_(b+1)+b p_(a+1)-p_(ab+2)>=a(b+1)(log(b+1)+loglog(b+1)-α)+b p_(a+1)-(ab+2)(log(ab+2)+loglog(ab+2)-β)=f(a,b).
- Fix a=2..230 and find smallest b with f(a,b)>0 by bisection; resulting bounds smaller than Br(a).
- Repeat step 3 finite test => p_(ab+2)<=a p_(b+1)+b p_(a+1) for a>0,b>0. [omitted: individual bisection cutoffs and test data not supplied, p.49.]

[p. 50] §1.9. Theorem 1.14 is Mandl's conjecture stated in Rosser–Schoenfeld 1975 p.243.
- As n->inf, sum_(i=1..n)p_i=(n^2/2)(log n+loglog n-3/2+o(1)), while (n/2)p_n=(n^2/2)(log n+loglog n-1+o(1)).

**Lemma 1.5.**
- f(x)=(x/log x)(1+1/log x). Li'(x)=1/log x>f'(x)=1/log x-2/log^3 x; Li(11)>f(11) => result for x>=11.

**Lemma 1.6.**
- Li(x^2)-Li(a^2)=int_(a^2)^(x^2) dt/log t=int_a^x u/log u du by u=sqrt(t).
[p. 51]
- Integrate by parts with derivative 1/(t log^2 t) and v=t^2: int_a^x u/log^2 u du=[-t^2/log t]_a^x+2int_a^x t/log t dt; first identity gives second.

**Theorem 1.14.**
- Stieltjes: sum_(i=1..n)p_i=int_(2-)^(p_n)t dπ(t)=p_n π(p_n)-int_2^(p_n)π(t)dt. Need int_2^(p_n)π(t)dt>n p_n/2.
- For t>=599, π(t)>=(t/log t)(1+1/log t) <= Theorem 1.10.
- int_2^(p_n)π(t)dt>=int_2^599 π(t)dt+int_599^(p_n)(t/log t)(1+1/log t)dt=int_2^599 π(t)dt+3Li(p_n^2)-p_n^2/log p_n-3Li(599^2)+599^2/log 599 <= Lemma 1.6.
- C=int_2^599 π(t)dt-3Li(599^2)+599^2/log 599. Lemma 1.5 => int_2^(p_n)π(t)dt>=C+(p_n^2/(2log p_n))(1+3/(2log p_n)).
- int_2^599 π(t)dt=sum_(i=1..108)π(p_i)(p_(i+1)-p_i)=35995 => C≈-47.1.
- π(x)<=(x/log x)(1+1.3/log x) for x>1.
[p. 52]
- For n>=109 (p_109=599), (p_n/log p_n)(1+3/(2log p_n))>π(p_n)+0.2*599/log^2 599.
- int_2^(p_n)π(t)dt>=C+(p_n/2)(p_n/log p_n)(1+3/(2log p_n))>(p_n/2)π(p_n) => claim for n>=109.
- Machine check for 9<=n<=109 completes proof.

[p. 52–53] **Lemma 1.7.** (Used for Proposition 1.14; proof presented first.)
- Method from [6]. Set s(k)=(k^2/2)(log k+loglog k-3/2), f(k)=s(k)-k log k.
- f'(k)=k(log k+loglog k-1+1/(2log k))-log k-1.
- f''(k)=log k+loglog k+3/(2log k)-1/log^2 k-1/k.
[note: printed f'' has -1/log^2 k, not the -1/(2log^2 k) obtained by differentiating printed f'.]
- Taylor: f(k+1)-f(k)=f'(k)+f''(k_1)/2 for k<k_1<k+1; f'' increasing => f(k+1)-f(k)<=f'(k)+f''(k+1)/2<=f'(k)+log k.
- Theorem 1.6 gives p_k>=k(log k+loglog k-1+(loglog k-2.25)/log k), k>=2; hence p_k>=f(k+1)-f(k) for k>=exp(exp(2.75)).
- k_0=10^6: S_(k_0-1)>=f(k_0). Induction S_(k-1)>=f(k) => S_k=S_(k-1)+p_k>=f(k)+p_k>=f(k+1).
- All k>=k_0: S_(k-1)>=f(k) => S_k>=s(k) since p_k>=k log k.
- Direct check extends S_k>=s(k) to k>=305494.

[p. 52–54] **Proposition 1.14.**
- Preceding §1.8 gives 2p_n<p_(2n), hence p_(n/2)<p_n/2 (for integral n/2 and applicable n). Asymptotic p_(n/2)=(n/2)(log n+loglog n-1-log 2+o(1)).
- Theorem 1.7: for k>=27076, p_k<=k(log k+loglog k-1+(loglog k-1.8)/log k).
- For n>=54152, n p_(n/2)<=(n^2/2)(log n+loglog n-1-log 2+(loglog n-1.8)/(log n-log 2))<=S_n (using Lemma 1.7 where applicable).
- Direct check n p_(n/2)<=S_n for k<=305494 (source uses k in this last range, though n elsewhere).
- Conclusion: mean of the first n primes lies between the median term and half the last term. [note: Theorem 1.14 gives upper bound only for n>=9; Proposition 1.14 gives lower bound for n>=2. Printed intermediate formulas write n/2, but statement uses floor(n/2).]
- Tables 1.1 and 1.2 on pp.54–55 already transcribed under Computations; pp.56–57 bibliography.

[p. 58–60] Chapter 2, §§2.1.1–2.1.2. π(x)=sum_(p<=x)1; π(2)=1, π(10)=4.
(2.1) π(x+y)<=π(x)+π(y), integers x,y>=2.
- y=1 fails: choose x=p-1, prime p!=3; π(x+y)=π(p), π(x)+π(y)=π(p-1)+π(1)=π(p)-1.
- Equivalent interpretation: interval [x+1,x+y] cannot contain more primes than [1,y]. Density π(x)/x≈1/log x.
- Landau [4]: π(2x)<2π(x) for x sufficiently large; Rosser–Schoenfeld: π(2x)<=2π(x) for real x>=3; π(4)<=2π(2).
- [13] verifies (2.1) if x or y<=132, [14] extends to 146; [15] verifies if x+y<=101081.
- [3]: π((1+ε)x)<(1+ε)π(x) for ε>=sqrt(e)-1 and x>=347.
- [16]: for every ε>0 and x,y>=17 with x+y>=1+exp(4(1+1/ε)), π(x+y)<(1+ε)(π(x)+π(y)).

**Theorem 2.1.** Cited from [16]; no proof here. Author seeks explicit threshold for π((1+ε)x)<=π(x)+π(εx).
- Infinitely many strict pairs: x=(p-1)!, prime p>3; integer 2<=y<p. π(y+(p-1)!)=π((p-1)!)<π(y)+π((p-1)!) since interval [1+(p-1)!,p-1+(p-1)!] contains no prime (first term divisible by p via Wilson, rest by offsets 2..p-1).
- Strict inequality eventually for all x,y incompatible with twin-prime conjecture: x=p,y=2 with p+2 prime (as in source).
- Hensley–Richards [2,6]: incompatibility of (2.1) with prime k-tuples conjecture, because admissible k-tuples can be denser than beginning of prime sequence. Footnote: each admissible k-tuple occurs infinitely often all prime, number of occurrences <=x asymptotically Ω(x/log^k x).
- Aim: show (2.1) holds for 99% of integer pairs >=2 and then almost all pairs.

[p. 61] **Proposition 2.1.**
- (i) => (ii): p_(k-1)<=x<p_k, p_(l-1)<=y<p_l.
(2.2) x+y<p_k+p_l.
(2.3) π(x+y)<=π(p_k+p_l-1) <= (2.2), prime arguments integral.
- π(p_(k-1))<=π(x), π(p_(l-1))<=π(y); π(p_(k-1))+π(p_(l-1))=k+l-2=π(p_(k+l-2)).
(2.4) π(p_(k+l-2))<=π(x)+π(y).
- (i) => p_k+p_l-1<=p_(k+l-1)-1 => π(p_k+p_l-1)<=π(p_(k+l-1)-1)=π(p_(k+l-2)); combine (2.3),(2.4).
- (ii) => (i): x=p_k-1/2,y=p_l-1/2; π(x)+π(y)=k+l-2, π(x+y)=π(p_k+p_l-1); (ii) => π(p_k+p_l-1)<=k+l-2 => p_k+p_l-1<=p_(k+l-1)-1.

[p. 61–62] **Theorem 2.2.**
- Want 2p_k<=p_(2k-1). Previous chapter, [9]: p_k>=k(log k+loglog k-1), k>=2; p_k<=k(log k+loglog k-1/2), k>=20.
- D=p_(2k-1)-2p_k>=(2k-1)(log(2k-1)+loglog(2k-1)-1)-2k(log k+loglog k-1/2)>0 for k>=20.
- Verify 2p_k<=p_(2k-1) for k=3..20; Proposition 2.1 gives π(2x)<=2π(x) for x>=p_2=3.
- For 2<=x<3, π(x)=1 => need π(2x)<=2 iff 2x<5.
- For 0<=x<2, π(x)=0 => need π(2x)=0 iff 2x<2.

[p. 62] **Proposition 2.2.**
- (i) => (ii): x+y<=p_k+p_l-2 by integer domain.
(2.5) π(x+y)<=π(p_k+p_l-2).
(2.6) π(p_(k+l-2))=π(x)+π(y).
- (i) => p_k+p_l-2<=p_(k+l-1)-1 => π(p_k+p_l-2)<=π(p_(k+l-1)-1)=π(p_(k+l-2)); combine (2.5),(2.6).
- (ii) => (i): x=p_k-1,y=p_l-1 => π(x)+π(y)=k+l-2; π(x+y)=π(p_k+p_l-2)<=k+l-2 => p_k+p_l-2<=p_(k+l-1)-1.

[p. 63] **Corollary 2.1.** <= Theorem 2.2.
**Theorem 2.3.** <= Proposition 2.2, equivalent to Segal [15], Thm 1.
**Conjecture 2.1.** Equivalent reformulation of (2.1) <= Proposition 2.2.

[p. 63–67] §2.1.3, **Theorem 2.4.** Sufficient to show (2.7), which implies Proposition 2.2(i).
- Set γ=l/k. Use formally
(2.8) k(log k+loglog k-α)<=p_k<=k(log k+loglog k-β).
- p_(k+γk-1)-p_k-p_(γk)>=((1+γ)k-1)(log((1+γ)k-1)+loglog((1+γ)k-1)-α)-k(log k+loglog k-β)-γk(log(γk)+loglog(γk)-β)=: f(k,γ).
- Source expands this as k[(γ+1)log(γ+1)-α(γ+1)+β(1+γ)-γ log γ]+(γ+1)k log(1-1/((1+γ)k))+γk log(log(k+γk-1)/log k)+k log(log(k+γk-1)/log(γk))-(log((1+γ)k-1)+loglog(k+γk-1)-α). [note: coefficients k and γk of log-ratio terms exchanged relative to expansion of preceding expression.]
[p. 64]
- f(k,γ)=k[(γ+1)(log(γ+1)-α+β)-γ log γ]+o(k). For eventual nonnegative difference sufficient (γ+1)(log(γ+1)-α+β)-γ log γ>0. Choose α=1,β=0.9484: holds for 1/109<=γ<=1. Require k>=39017,γk=l>=39017 for (2.8).
- For monotonicity in γ, differentiate unexpanded f:
∂f/∂γ=k[log(k+γk-1)+loglog(k+γk-1)-α+1/log(k+γk-1)-log(γk)-loglog(γk)+β-1/log(γk)].
- Rewrite as k[log(1/γ+1-1/(γk))-α+β+log(1+(log(γ+1-1/k)-log γ)/log(γk))+1/log(k+γk-1)-1/log(γk)].
- >=k[log(1/γ+1-1/(γk))-α+β-1/log(γk)] for γ<=1,k>=2 (within domain of loglog).
- >=k[log(2-109/k)-α+β-1/log(k/109)] for 1/109<=γ<=1; >=0 when k>=660.
[p. 65]
- For monotonicity in k, ∂f/∂k=(1+γ)[log(k+γk-1)+loglog(k+γk-1)-α+1/log(k+γk-1)]-[log k+loglog k-β+1/log k]-γ[log(γk)+loglog(γk)-β+1/log(γk)].
- Source rewrites lower bound as log(1+γ-1/k)+(β-α)(1+γ)+γ log(1+1/γ+1/(γk))+log(1+log(1+γ-1/k)/log k)-log(1+γ-1/k)/(log k log(k+γk-1))+γ[log(1+log(1+1/γ+1/(γk))/log(γk))-log(1+1/γ+1/(γk))/(log(γk)log(k+γk-1))].
- Source concludes this >=log(1+γ)+(β-α)(1+γ)+γ log(1+1/γ)>=0. [note: source uses +1/(γk) despite k+γk-1; final bound has no k dependence, while following text calls minorant increasing in k. Retain intermediate comparison as printed.]
- For γ=1/109, minorant positive for k>=180 => f(k,1/109) increasing there.
- Thus for 1/109<=γ<=1,k>=39017, f(k,γ)>=f(k,1/109)>=f(39017,1/109)>0 (use of prime bounds still needs l>=39017).
- For 2<=l<=39017,l<=k<=109l: direct verification possible using primes through 8*10^7; alternative concavity method follows.
[p. 66]
- p(k,coeff)=k(log k+loglog k-coeff). Upper bounds p_k<=p(k,0.9484) for k>=39017; p_k<=p(k,0.935) for k>=7014.
- For fixed l=415..39017, k∈[39017,109l], h_1(k,l)=p(k+l-1,1)-p(k,0.9484)-p_l; for k∈[max(7014,l),39017], h_2(k,l)=p(k+l-1,1)-p(k,0.935)-p_l.
- Claims: h_1 concave for k∈[7014,109l] (as printed), h_2 concave on its range; endpoints h_1(39017,l),h_1(109l,l),h_2(415,l),h_2(39017,l)>0.
- Both have second derivative
h''_l(k)=1/(k+l-1)-1/k+1/((k+l-1)log(k+l-1))-1/(k log k)-1/((k+l-1)log^2(k+l-1))+1/(k log^2 k).
- With L=log(1+(l-1)/k), expand h''_l(k)=(1/(k(k+l-1)))[-l+1+(-(l-1)log(k+l-1)-kL)/(log k log(k+l-1))+2kL/(log k log^2(k+l-1))+(l-1)/log^2 k+k L^2/(log k log(k+l-1))^2].
- For l=l_1..l_2, source bounds this by (1/(2k^2))[-l_1+1+(-(l_1-1)log(k+l_1-1)-k log(1+(l_1-1)/k))/(log k log(k+l_2-1))+2k log(1+(l_2-1)/k)/(log k log^2(k+l_1-1))+(l_2-1)/log^2 k+k log^2(1+(l_2-1)/k)/(log k log(k+l_1-1))^2]<=0.
[p. 67]
- Choose l_1=414,l_2=39017 for h_1 concavity when k>=39017; l_1=414,l_2=k for h_2 concavity when k>=7014.
- Maple verifies four endpoints for every l∈[415,39017]. Concavity yields h_1>=0 on [39017,109l] and h_2>=0 on [max(l,7014),39017] (source checks h_2 at 415, outside stated interval, and does not separately justify extension of concavity there).
- Thus p_(k+l-1)-p_k-p_l>=h_l(k)>=0 on both ranges. Direct check remaining intervals. Symmetry covers ratios 1..109.

[p. 67–68] **Theorem 2.5.**
- Fix l>=3. Theorem 2.4 gives p_k+p_l<=p_(k+l-1) for 1/109<=l/k<=1, i.e. l<=k<=109l.
- Proposition 2.1 gives (2.1) for y∈[p_(l-1),p_l), x∈[p_(k-1),p_k) for k=l..109l, equivalently y∈[p_(l-1),p_l),x∈[p_(l-1),p_(109l)).
- Source expresses this as
(2.9) p_(l-1)/p_(109l)<y/x<p_l/p_(l-1).
[note: ratio alone does not specify preceding rectangle for fixed l.]
- Show p_(l-1)/p_(109l)<1/109:
(1/109)p_(109l)-p_(l-1)>=D=l(log(109l)+loglog(109l)-α)-(l-1)(log(l-1)+loglog(l-1)-β).
- α=1,β=0 by [8,13] gives D>0 for l>=6. Source states p_(k-1)/p_k>1 and p_(l-1)/p_(109l)<1/109, concludes by (2.9). [note: p_(k-1)/p_k>1 reversed as printed; (2.9) uses p_l/p_(l-1).]
- Check small values as in Theorem 2.4.
- Remark: p_(ab)>a p_b for a,b>=2 (Proposition 1.11) directly gives p_(109l)>109p_l>109p_(l-1).
- By symmetry (2.1) holds between y=x/109 and y=109x, representing 99% of plane as stated; Theorem 2.6 will improve this.

[p. 68] §2.1.4, **Corollary 2.2.**
- Monotonicity gives π(x)<=π(x+y), π(y)<=π(x+y) => π(x)+π(y)<=2π(x+y). Theorem 2.5 for y=2x (using symmetry) gives upper bound in part 1; x=2 included in statement.
- Part 2: k=0,1 trivial, k=2 by Theorem 2.2. Induct.
- If k+1 even, π((k+1)x)<=2π(((k+1)/2)x)<=(k+1)π(x) <= Theorem 2.2, induction.
- If k+1 odd, π((k+1)x)<=π((k/2)x)+π((k/2+1)x)<=(k/2)π(x)+(k/2+1)π(x)=(k+1)π(x) <= Theorem 2.5, induction.
- More direct proof in [1].

[p. 69] **Proposition 2.3.**
- p_k>=k(log k+loglog k-1), k>=2; [5] p_k<=k(log k+loglog k-1+1.8741 loglog k/log k), k>=11.
- Source states lim_(k->inf,l=γk)(p_(k+l-1)-p_k-p_l)=lim_(k->inf)k log(1+γ).
- Therefore for every γ>0 there exists k_0 such that for every k>=k_0 with γk=l, p_k+p_l<=p_(k+l-1); (2.1) holds on every ray y=γx for sufficiently large x.
- Using bounds just stated:
p_(k+γk-1)-p_k-p_(γk)>=k[log(1+γ-1/k)+log(1+log(1+γ-1/k)/log k)-1.8741 loglog k/log k]+γk[log(1+1/γ-1/(γk))+log(1+log(1+1/γ-1/(γk))/log(γk))-1.8741 loglog(γk)/log(γk)]-[log(k+γk-1)+loglog(k+γk-1)-1].
- >=k[log(1+γ-1/k)-1.8741 loglog k/log k+γ log(1+1/γ-1/(γk))-1.8741γ loglog(γk)/log(γk)-2log(k+γk-1)/k]>=k g(k).
- g increasing (asserted); plot g composed with f:γ->exp(3.1/log(1+γ)) in Maple for γ∈(0,1] to obtain g(exp(3.1/log(1+γ)))>=0. Hence result for γ∈(0,1/109). [note: g depends on γ; source gives graphical check rather than analytic proof over full continuum.]

[p. 70] **Proposition 2.4.**
- Suppose (2.1) holds for y=p_l-1 and all x, hence for x=p_k-1.
- Same argument as Proposition 2.2, varying k => (2.1) for y∈[p_(l-1),p_l-1] and all x (integer context).
- Example p_(k+3)>=p_k+6: use for all x>=2, π(x+6)<=π(x)+π(6); y=6=p_4-1, Proposition 2.2 gives p_k+p_4-1<=p_(k+4-1).
- Other listed differences follow by this method with corresponding values of y; source gives no detailed computations for other offsets on this page. [note: Definition 2.4 not yet covered.]

[p. 70] §2.1.5, direct π bounds.
- Set y=γx, Δ=π(x)+π(y)-π(x+y)>=m(x,c)+m(y,c)-M(x+y,d).
- For m(x,c)=(x/log x)(1+c/log x), M(x,d)=(x/log x)(1+d/log x), or m=x/(log x-c), M=x/(log x-d), lim_(x->inf)[m(x,c)+m(γx,c)-M((1+γ)x,d)]=sign(-(d-c)(1+γ)+(1+γ)log(1+γ)-γ log γ)inf.
[p. 71]
- First-order c=1,d=1.1 less effective than preceding results.
- Second-order π(x,d)<=π(x)<=π(x,c) for sufficiently large x, d=1.8,c=2.51 <= Theorem 1.10 (parts 6–7).
- Set y=xg(x), g(x)=O(log x loglog x). Δ=π(x,d)+π(xg,d)-π(x+xg,c)
=x/log x+x/log^2 x+dx/log^3 x+xg/log(xg)+xg/log^2(xg)+dxg/log^3(xg)-[(x+g)/log(x+g)+(x+g)/log^2(x+g)+c(x+g)/log^3(x+g)]. [note: x+g instead of x+xg in final bracket as printed.]
- 1/(1+u)<=1-u+u^2 gives (x+xg)/log(x+xg)<=x/log x[1-log(1+g)/log x+log^2(1+g)/log^2 x]+xg/log(xg)[1-log(1+1/g)/log(xg)+log^2(1+1/g)/log^2(xg)].
- 1/(1+u)^2<=1-2u+3u^2 gives (x+xg)/log^2(x+xg)<=x/log^2 x[1-2log(1+g)/log x+3log^2(1+g)/log^2 x]+xg/log^2(xg)[1-2log(1+1/g)/log(xg)+3log^2(1+1/g)/log^2(xg)].
- Combine:
Δ>=dx/log^3 x+dxg/log^3(xg)-c(x+xg)/log^3(x+xg)+x log(1+g)/log^2 x-x log^2(1+g)/log^3 x+xg log(1+1/g)/log^2(xg)-xg log^2(1+1/g)/log^3(xg)
[p. 72]
+2x log(1+g)/log^3 x-3x log^2(1+g)/log^4 x+2xg log(1+1/g)/log^3(xg)-3xg log^2(1+1/g)/log^4(xg).
- Dominant terms printed as x[dx/log^3(xg)-c(1+g)/log^3(x+xg)+log(1+g)/log^2 x+1/log^2(xg)]. [note: dx in first numerator conflicts with preceding dxg term after dividing by x.]
- As x->inf, require (d-c)g(x)/log x+log(1+g(x))>=0 for Δ>=0, i.e. choose 1<=g(x)<=log x loglog x/(c-d).
- For real g∈[109,log x loglog x/(c-d)] put (as printed):
A=d/log^3(xg)+cg/log^3(x+xg)+log(1+g)/log^2 x,
B=-c/log^3(x+xg)+g log(1+1/g)/log^2(xg)+d/log^3 x-g log^2(1+1/g)/log^3(xg)+2g log(1+1/g)/log^3(xg)-3g log^2(1+1/g)/log^4(xg),
C=-log^2(1+g)/log^3 x-3log^2(1+g)/log^4 x+2log(1+g)/log^3 x.
[note: printed A lacks g in first numerator and has +cg, inconsistent with partition of preceding Δ/x.]
- d-c<0 => A>=(1/log^2(xg))[(d-c)/log x+log(1+g)] (as printed; missing g relative to next line).
- F(g)=(d-c)g/log x+log(1+g). F'=0 at g=log x/(c-d)-1; increasing on [109,log x/(c-d)-1], decreasing thereafter. Minimum on specified interval printed as min(log 110+(d-c)/log x, log(loglog x/(c-d)+1/log x)). [note: first endpoint lacks factor 109.]
[p. 73]
- 1/g-1/(2g^2)<=log(1+1/g)<=1/g => g log(1+1/g)>=1-1/(2g) and g^2 log(1+1/g)<=1/g (as printed; the latter is not valid for g in this range).
- B log^3(xg)>=-c+(1-1/(2g))log(xg)-1/g+2(1-1/(2g))-3/(g log(xg)).
- B log^2(xg)>=1-1/(2g)-c/log x-3/log^2 x.
- x_0 satisfies 109=(7/5)log x_0 loglog x_0, x_0≈0.4*10^11. For x>=x_0, 2-(3/log x)log(1+g)>0 => C>=-log^2(1+g)/log^3 x.
- Δ/x>=A+B+C>=[log(loglog x_0/(c-d)+1/log x_0)]/log^2(xg)-log^2(1+g)/log^3 x+(1/log^2(xg))[1-1/(2g)-c/log x-3/log^2 x]>=0 for x>=x_0.
- Evaluate at g=log x loglog x/(c-d) since final minorant decreasing in g (asserted).
**Theorem 2.6.**
- Preceding calculation, 1/(c-d)=1/0.71>7/5, and preceding Theorem 2.5 covers the smaller ratio range. [note: printed theorem gives no explicit x>=3 or x>1 hypothesis. The preceding calculation is restricted to x>=x_0 and g>=109, with x_0 chosen for the stated ratio; for smaller x the author relies on preceding region results. Proof not independently validated.]

[p. 73–74] **Proposition 2.5.**
- For fixed x_0, compare region above diagonal y>=x, below y<=(7/5)x log x loglog x, within square x,y<=x_0, with upper half of square. Set g(t)=(7/5)t log t loglog t.
- A_1=int_0^(g^(-1)(x_0))(g(t)-t)dt+int_(g^(-1)(x_0))^x_0(x_0-t)dt ~ x_0^2/2-(x_0^2/2)g^(-1)(x_0)/x_0.
- A_2=x_0^2/2.
- Symmetry gives fraction 1-5/(7 log x_0 loglog x_0) of pairs x,y<=x_0 satisfying subadditivity, in the stated asymptotic calculation. Limit as x_0->inf gives almost all pairs. [note: integral from 0 uses loglog t outside its real domain; only large-t asymptotic matters. Source writes ~ for the area estimate and then states the fraction without an error term.]

[p. 74] §2.2.1.
**Definition 2.1.** k ordered distinct integers; length includes endpoints.
**Definition 2.2.**
- (0,2,4) not admissible: modulo 2 residue 1 absent, but all 3 residues present modulo 3.
- (0,2,6,8,12), length 13, admissible.
- Check every prime p<=k for a missing residue; p>k automatic by pigeonhole.
[p. 75]
**Definition 2.3.** Example (0,2,6,8,12) not super-dense.
**Definition 2.4.** ρ*(x) computed exactly for x<=146; ρ*(x)<=π(x) there. Seek ρ*(x)>π(x) for sufficiently large x.

**Lemma 2.1.**
- For every 0<A<1<B, exists M such that t>M => A t/log t<f(t)<B t/log t.
- If T=o(t), for any ε>0 choose t_0 such that T<=εt for t>t_0. ε'=εB/A. Source asserts f increasing for t>exp(1); f(T)<=f(εt)<=B εt/log(εt)<=B εt/log t<=(εB/A)A t/log t<=ε'f(t). [note: f(t)~t/log t does not imply monotonicity, and the inequality replacing log(εt) by log t is reversed for ε<1.]
[p. 76]
- Converse: choose ε'=εB/A<1. f(T)<=εf(t) eventually => A T/log T<f(T)<=f(t)<εB t/log t (middle factor ε missing as printed).
(2.10) T/log T<=εB t/(A log t)<=(εB/A)t/log(t εB/A).
- g(x)=x/log x strictly increasing for x>=exp(1), so g(T)<=g(ε't) => T<=ε't. Thus for every 0<ε'<=1, exists t_1 such that t>=t_1 => T<=ε't, i.e. T=o(t).

**Lemma 2.2.**
- M>=3 fixed, C_M=prod_(M<p<exp(M))(1-1/p).
- Let t_0 smallest t such that all t>=t_0 satisfy π(t/M)>=ψ(t,exp(M))-ψ(t,M).
- u=log t/log M, t=M^u. PNT: π(t/M)=π(M^(u-1))~M^(u-1)/((u-1)log M)~M^(u-1)/log t.
- Author identifies difference ψ(t,exp(M))-ψ(t,M) with count of integers <=t all of whose prime factors are in (M,exp(M)). Each exponent α satisfies M^α<=t => 0<=α<=u; thus difference <<(u+1)^(π(exp(M))-π(M)). [note: smooth-number difference actually counts integers with largest prime factor between the bounds, not necessarily every factor in that interval; equality and exponent estimate as printed.]
[p. 77]
- Fixed M, t->inf: (u+1)^(π(exp(M))-π(M))<<M^(u-1)/log t, hence desired t_0 (for the estimate just used).
- Step 1: remove residue 0 for primes 1<=p<=M and exp(M)<=p<=t/M. Source identifies remainder as (a) primes >t/M and (b) integers all prime factors in (M,exp(M)); N=card(a)+card(b); card(b)=#{n<=t:n=prod_(M<p_i<exp(M))p_i^α_i}=ψ(t,exp(M))-ψ(t,M). For t>=t_0, N=π(t)-π(t/M)+card(b)<=π(t). [note: same smooth-number identification as above; inclusion of n=1 also not explicit in difference.]
- Step 2: for each M<p<exp(M), choose most populated residue class among remaining elements. At least N/p removed at first step; at most N(1-1/p) remain. Repeat with current remaining size => at most NC_M remain.
- Step 3: remove remaining NC_M points individually, assigning one fresh prime p_i>t/M and class j_i≡n (mod p_i) to each point.
- Number of primes used <=π(t/M)+C_Mπ(t)~(1/M+C_M)π(t). Mertens: C_M~log M/M as M->inf. Choose M arbitrarily large, then t sufficiently large => π(T)=o(π(t)) by taking successive fresh primes.
[p. 78]
- Lemma 2.1 for π => T=o(t).

**Lemma 2.3.**
- Classes j_i mod p_i cover [1,t] by Lemma 2.2.
- CRT solves c≡-j_i (mod p_i), i=1..π(T).
- For each n∈[1,t], some n≡j_i mod p_i => n+c divisible by p_i<=T; therefore a(n+c) divisible by same p_i. Set b=ca.

**Lemma 2.4.**
- Lemma 2.2: T=o(t) => for c=1/(2N^2), exists A>0 such that t>=A => T<=ct.
- x>=exp(A/(2N))=x_0(N), t=floor(2N log x), Lemma 2.3 gives progression b+a,...,b+ta with prime divisors <=T<=t/(2N^2)=floor(2N log x)/(2N^2)<=(log x)/N. (a),(c).
[p. 79]
- Translate by any multiple of prod_(p<=log x/N)p; preserves (a),(c). Product=exp(sum_(p<=log x/N)log p)=exp(θ(log x/N))=exp((log x/N)(1+o(1)))=x^((1+o(1))/N) by PNT. Thus first term can be translated into any interval of length x, giving (b). [note: N=1 is included in statement, but displayed asymptotic alone does not ensure product<=x in that case; application uses N>=3.]

**Lemma 2.5.**
- Residual set from (-x/2,x/2) after removing multiples of primes <x/(N log x), N>=3. For such primes residue 0 absent.
- For q>x/(N log x), take a=q,t=floor(2N log x) in Lemma 2.4. Source chooses b+q∈(-3x/2,-x/2) by taking y=-x. [note: Lemma 2.4(b) with y=-x gives (-x,0], not stated interval.]
- b+tq>-3x/2+floor(2N log x)x/(N log x)>x/2 (as printed; strict bound with floor needs care).
- All terms divisible by p<=(log x)/N, already removed (for x sufficiently large). Thus residue b mod q absent from residual set, proving admissibility. [note: p at the threshold x/(N log x) not explicitly handled by source; displayed proof has floor and endpoint issues.]

**Lemma 2.6.**
- Cardinality given as 2π(x/2)-2π(x/(N log x))+2 (only primes and ±1 remain for large x, since cutoff eventually >sqrt(x/2)).
- Set Δ=2π(x/2)-2π(x/(N log x))-π(x).
- PNT with second-order expansion π(x)=x/log x+x/log^2 x+o(x/log^2 x) gives
Δ=2(x/2)/log(x/2)+2(x/2)/log^2(x/2)-2[(x/(N log x))/log(x/(N log x))+(x/(N log x))/log^2(x/(N log x))]-(x/log x+x/log^2 x)+o(x/log^2 x)
=(log 2-2/N)x/log^2 x+o(x/log^2 x).
- N>=3 gives positive coefficient. [note: statement says asymptotic quantity greater than leading term; equality up to little-o does not by itself give eventual strict lower bound by leading term; enough for super-density.]

[p. 80] **Theorem 2.7.**
- Admissibility <= Lemma 2.5; super-density <= Lemma 2.6.

**Corollary 2.3.**
- For arbitrary C, take N=3C. By Lemma 2.4, for m>=m_0, x=p_m,y=x,a=1, construct progression of length t=floor(N log p_m), difference 1, first term B∈(p_m,2p_m], every term composite since divisible by prime <=log p_m/N. [note: lemma gives length floor(2N log p_m); shortening allowed, but N required integer.]
- Let p_n be prime before B.
(2.11) p_(n+1)-p_n>=t=floor(N log p_m).
- p_m<=p_n<=2p_m => log p_m>=(1-log 2/log p_n)log p_n; for n>=2 (m>=2 suffices), log p_m>=log p_n/3.
- (2.11) => p_(n+1)-p_n>=(N/3)log p_n=C log p_n as printed. [note: floor dropped in last inequality; proof's intended arbitrarily large gaps unaffected by a bounded error.]
- Repeat with m greater than preceding n to obtain infinitely many n for each C.

[p. 80–81] §2.2.3. Explicit super-dense tuples.
- Selfridge: super-dense admissible tuple length >500. Stenberg: example length <20000 ([7]).
- First trial, greedy sequence: integers 0..n, for each p<=k remove last residue class to become occupied when scanning surviving elements in order until all classes occupied; first k remaining elements admissible (assuming enough survivors).
- Example n=14,k=5: mod 2 remove 1 -> {0,2,4,6,8,10,12,14}; mod 3 remove 1 -> {0,2,6,8,12,14}; mod 5 remove 4 -> {0,2,6,8,12}. No super-dense tuple found by this method: length 11763, size 1364, π(11763)=1409.
- Second trial: Vehka [17] obtained length 11763,size 1412. Take x=11764,N=3, I=(-5882,5882]. Remove multiples of p<=(x/2)/(N log(x/2))≈225. Survivors primes in (225,5882] and their negatives plus ±1, since sqrt(5882)≈76.7<=225. Count 2(π(5882)-π(225))+2=1456.
- For each prime 225<p<=1456, choose least populated residue class in current survivors (last if tied), remove all elements in it. Result: admissible tuple length l=11763,size k=1415>π(11763)=1409, improving Vehka.
- [omitted: individual surviving offsets not listed in source, p.81.]

[p. 81–82] §2.2.4.
**Conjecture 2.2.** Statement above, unproved. Shift t to p=t+a_1 for tuple starting at 0.
**Conjecture 2.3.** Any realization of a super-dense admissible tuple contradicts this conjecture (cf. [6]); Theorem 2.7 gives existence of such tuples, so Conjecture 2.2 implies failure of Conjecture 2.3.
- For K admissible, P_x(K) conjectural Hardy–Littlewood formula examples:
(2.12.a) P_x(0,2) ~_c 2 prod_(p>=3) p(p-2)/(p-1)^2 * int_2^x dt/log^2 t =1.320323632 int_2^x dt/log^2 t.
(2.12.b) P_x(0,2,6) ~_c P_x(0,4,6) ~_c (9/2)prod_(p>=5) p^2(p-3)/(p-1)^3 * int_2^x dt/log^3 t =2.858248596 int_2^x dt/log^3 t.
(2.12) P_x(0,2,6,8) ~_c (27/2)prod_(p>=5) p^3(p-4)/(p-1)^4 * int_2^x dt/log^4 t =4.151180864 int_2^x dt/log^4 t.
- Heuristic for (2.12): t≡1 (mod 2), t≡2 (mod 3); cannot choose 0 mod 3 (t=3 not valid) or 1 mod 3 (t+2 divisible by 3). One class mod 6, conditional gain ((2/1)*(3/2))^4=81 vs independent choice of four integers; multiply by 1/6 =>27/2.
[p. 83]
- For p>=5, p-4 choices avoiding divisibility vs p-1 choices per independent integer; gain (1-4/p)(1-1/p)^(-4)=p^3(p-4)/(p-1)^4.
- At x=10^8: (0,2) counted 440312, calculated 440368; (0,2,6,8) counted 4768, calculated 4734.
- Search for t: fix M. For every p_i<=M avoid -t≡a_v (mod p_i), v=1..k (check separately t=p_i-a_1 as source notes); admissibility guarantees absent classes j_i. Solve t≡-j_i mod p_i for each i by CRT, all choices of missing classes, yielding t≡c_1,c_2,...,c_n (mod prod_(p<=M)p). Test t in these classes for primality of all offsets.
- Example K=(0,4,6,10,12,16): residues mod 2 (0,0,0,0,0,0), absent j_1=1 -> t≡-1 mod 2; mod 3 (0,1,0,1,0,1), absent j_2=2 -> t≡-2 mod 3.
[p. 84]
- Mod 5 (0,4,1,0,2,1), absent j_3=3 -> t≡-3 mod 5. CRT t≡7 mod 30.
- t=7 valid (7,11,13,17,19,23); t=37 fails (37+12=49); t=67 fails (67+10=77); t=97 valid (97,101,103,107,109,113).
- Mod 7 unique class t≡6 mod 7 avoids all divisible terms; CRT t≡97 mod 210 (the earlier t=7 exception is a prime itself). Mod 11 choose t≡-2,-3,-7,-8,-9.
- Applied CRT search to size-1415 tuple with M=380. Remove offsets at which t+a_i not prime: even 1410 surviving primes suffice for super-density (π(11763)=1409). No successful realization reported.

[p. 84–85] §2.2.5. Dense prime clusters ([7]).
- Seek repetition of 15 primes in [11,67] (admissible tuple). Riesel 1969–70 found 429983158710+{11,13,17,19,23,37,41,43,47,53,59}, all prime; missing offsets 29,31,61,67.
- Sten Säfholm and Demetre Betsis 1982 found 21817283854511250+{11,13,17,19,23,29,31,37,41,43,47,53,59,61}, all prime. Density approximately one prime per 38 integers in that vicinity, but 14 primes per 51 integers in cluster.
- Conjecture predicts count of full 15-prime repetitions below x approximately 187823.7 x/log^15 x; equals 1 near x=3.3*10^19, estimate of first repetition; exceeds reach of 1970 search.

[p. 86–87] Chapter 2 bibliography; references used in argument listed under Cites.

[p. 89] **Definition 3.1.** Totient as stated; (a,b)=gcd(a,b). Under GRH(k,inf) the announced 11/(32π) bound is treated later in §3.5. Aim is to replace the constant ε of [3] by a decaying function, extending Chapter 1 to progressions.

[p. 90] §3.1.1, **Theorem 3.1.** <= [3], definition and (3.6.6). Examples (k,H_k,C_1(χ,H_k)): (1,545000000,38.31), (3,10000,20.92), (420,2500,56.59).
- Remark: k>=1,H_k>=1000 imply C_1(χ,H_k)>=C_1(χ_0,1000)>=9.14.
- Choose C_1(k)=min_(χ mod k)C_1(χ,H_χ).

§3.1.2, **Lemma 3.1.** <= McCurley [1]; no proof here.

**Lemma 3.2.** <= [3], numerical verification; no derivation here.

[p. 91] §3.1.3, **Theorem 3.2.** <= McCurley [1]; no proof here.

§3.1.4, **Lemma 3.3.**
- For |γ|<=1, GRH(k,1) => sum 1/|ρ|<=sum 1/|1/2+iγ|<=2N(1,χ).
[p. 92]
- sum_(1<|γ|<=T)1/|ρ|<=int_1^T dN(t,χ)/t=int_1^T N(t,χ)/t^2 dt+N(T,χ)/T-N(1,χ).
- Add: sum_(|γ|<=T)1/|ρ|<=int_1^T N(t,χ)/t^2 dt+N(T,χ)/T+N(1,χ).
- By Lemma 3.1, integral <=int_1^T(F(t,χ)+R(t,χ))/t^2 dt=(1/π)int_1^T log(kt/(2πe))/t dt+C_2 int_1^T log(kt)/t^2 dt+C_3 int_1^T dt/t^2.
- Integration by parts => log^2 T/(2π)+(log(k/(2πe))/π)log T+C_2[-log(kT)/T+log k-1/T+1]+C_3(1-1/T).
- Bound N(T,χ)/T<=(F(T,χ)+R(T,χ))/T, N(1,χ)<=F(1,χ)+R(1,χ).
- Final bound printed: sum_(|γ|<=T)1/|ρ|<=log^2 T/(2π)+(log(k/(2πe))/π)log T+C_2+2[(1/π)log(k/(2π))+C_2 log k+C_3]-C_2/T.
[note: log(k/(2πe)) coefficient and log(k/(2π)) constant in final display differ from lemma statement, which uses log(k/(2π)) coefficient and log(k/(2πe)) constant.]

[p. 92–93] **Lemma 3.4.** <= symmetry of Dirichlet L-function zeros about Re(s)=1/2 (between χ and χ̄), cited [3]; the source has no further proof here.

[p. 93–94] **Lemma 3.5.** Adapt Lemma 7 of [5].
- Stieltjes integration by parts:
sum_(U<|γ|<=V)φ(γ)=-int_U^V N(y)φ'(y)dy+N(V)φ(V)-N(U)φ(U).
- j=1, W>V => Y=V, φ'>=0; N>=F-R by Lemma 3.1. Then sum <=[(N-F+R)φ]_U^V+(1/π)int_U^V log(ky/(2π))φ(y)dy-int_U^V R'(y)φ(y)dy. Last integral with minus sign =-C_2 int_U^V φ(y)/y dy. [note: source writes F'(y)=log(ky/(2πe))+1=log(ky/(2π)), omitting factor 1/π from derivative, but includes 1/π in displayed integral.]
- j=0, V>W, Y=max(U,W): -φ'<=0 on [U,Y], >=0 on [Y,V]. Use N>=F-R on first part, N<=F+R on second part.
- sum <=(1/π)int_U^V log(ky/(2π))φ(y)dy+int_Y^V R'(y)φ(y)dy-int_U^Y R'(y)φ(y)dy+B_0(Y,U,V).
- int_Y^V R'(y)φ(y)dy<=(-1)^j C_2 int_U^V φ(y)/y dy (j=0); -int_U^Y R'(y)φ(y)dy<=0. Thus lemma.

[p. 94–95] **Theorem 3.3.**
- Use Theorem 3.2 with T=H. Source writes by Lemma 3.4:
sum_(ρ∈℘(χ),|γ|>H)x^(β-1)/|ρ(ρ+1)...(ρ+m)|<=(x/2)sum_(ρ∈℘(χ),|γ|>=H)φ_m(γ)+(sqrt(x)/2)sum_(ρ∈℘(χ),|γ|>=H)1/|γ|^(m+1).
[note: left has x^(β-1), but right has x and sqrt(x), and is written for one χ instead of paired characters. These factors differ from the normalized factors used in Theorem 3.3.]
- For m>=0 put
(3.7) W_m=(C_1(k)/k)exp(X/sqrt(m+1)).
- Lemma 3.5 with U=H,V=inf,W=W_m => sum_(ρ∈℘(χ),|γ|>=H)φ_m(γ)<=Ã+B̃_H. [note: Lemma 3.5 has strict U<|γ|; boundary >=H as printed.]
- Integration by parts => sum_(ρ∈℘(χ),|γ|>=H)1/|γ|^(m+1)<=C̃_H+D̃_H.
- By Lemma 3.2, sum_(ρ∈℘(χ),|γ|<=H)x^(β-1)/|ρ|<Ẽ(H)/sqrt(x) (uses GRH(k,H) and Lemma 3.3).
- Insert bounds into Theorem 3.2 (the resulting statement is recorded under Results).

[p. 95–96] §3.1.5, **Lemma 3.6.** Definitions and bounds (3.8),(3.9) <= [5]; no proof here.

**Lemma 3.7.** Identity and consequence cited from [5]; no proof here.

**Lemma 3.8.** Tail bounds cited from [5]; no proof here.

[p. 96–97] **Lemma 3.9.**
- Example of substitution in (3.3): I=int_H^inf C_2 y^(-m-1)exp(-log x/(R log(ky/C_1(k))))dy/y.
- Put t=sqrt(R(m+1)/log x)log(ky/C_1(k)); dt=sqrt(R(m+1)/log x)dy/y. At y=H, t=U_(m+1).
- exp(-log x/(R log(ky/C_1(k))))=exp(-sqrt((m+1)log x/R)/t)=exp(-z_(m+1)/(2t)).
- y^(-m-1)=(k/C_1(k))^(m+1)exp(-(m+1)t/sqrt(R(m+1)/log x))=(k/C_1(k))^(m+1)exp(-t z_(m+1)/2).
- Hence I=int_(U_(m+1))^inf C_2 sqrt(log x/(R(m+1)))(k/C_1(k))^(m+1)exp(-z_(m+1)(t+1/t)/2)dt, equals last term of Lemma 3.9 by definition of K_1. Other terms obtained by same substitution with m instead of m+1.

[p. 97–98] §3.1.6, **Proposition 3.1.**
- (1) Induction, k=1,2 obvious; assume for k<=n. If n+1 prime, f(n+1)=1/n<=log n/log 2. Otherwise choose p^α||(n+1).
- p=2: f(n+1)=f((n+1)/2^α)+f(2)=1+f((n+1)/2^α)<=log(n+1)/log 2+1-log 2/log 2=log(n+1)/log 2.
- p>2: f(n+1)=f((n+1)/p^α)+f(p)=1/(p-1)+f((n+1)/p^α)<=log(n+1)+1/(p-1)-log p<=log(n+1)/log 2 since 1/(p-1)-log p<0. [note: intermediate bound in source lacks division by log 2, despite induction hypothesis.]
- (2) k=q_1^α_1 ... q_r^α_r, q_i increasing primes, α_i>0. If k<=N_(i+1)-1 and r>i, then k>=q_1...q_r>=2*3*...*p_i*p_(i+1)*...*p_r>=N_(i+1), contradiction. Therefore r<=i.
- p_j<=q_j => 1/(p_j-1)>=1/(q_j-1), sum => f(N_i)>=f(k). Upper bound f(N_i)<=log N_i/log 2 by (1).
- (3) Same comparison with r=i=ω(k). Alternative method: f(mn)=f(m)+f(n) if (m,n)=1.

[p. 99] §3.2, **Theorem 3.4.** Choose m=1.
- If W_1<=H, Y=H and B̃_H=(F(H)+R(H)-N(H))φ_1(H). If W_1>H, Y=W_1. R(y)/log y decreasing for y>exp(e), so B̃_H<2R(Y)φ_1(Y)<2(R(H)/log H)φ_1(W_1)log W_1=2(R(H)/log H)(X/sqrt(2)+log(C_1(k)/k))(k/C_1(k))^2 exp(-2sqrt(2)X).
- Retain second case by assumption X>=sqrt(2)log(kH/C_1(k)). [note: equality is boundary W_1=H.]
- Lemma 3.9 with (3.8),(3.9) gives
Ã<2(k/C_1(k))[sqrt(π/(4X))exp(-2X)(1+15/(16X)+105/(512X^2))X^2/π+(1/π)log(C_1(k)/(2π))X sqrt(π/(4X))exp(-2X)(1+3/(16X))+C_2(kX/(C_1(k)sqrt(2)))sqrt(π/(4sqrt(2)X))exp(-2sqrt(2)X)(1+3/(16sqrt(2)X))]
< F_1=(k/(C_1(k)sqrt(π)))X^(3/2)exp(-2X)[1+(15/16+log(C_1(k)/(2π)))/(2X)]^2.
- More precisely Ã+B̃_H+(C̃_H+D̃_H+3Ẽ(H))/sqrt(x)+2R̃/(xφ(k))<F_1 <= Lemma 3.10.
- Choose δ to optimize A(1,δ)φ(k)F_1/2+δ/2.
[p. 100]
- f=φ(k)F_1; source solves a quadratic and chooses positive root δ=(f+sqrt(2f))/(1-f), giving ε(x)<δ. For 0<=f<0.588, source claims (f+sqrt(2f))/(1-f)<2sqrt(f). Also claims 0<δ<0.54<x/(x-2). [note: the displayed inequality fails for some f in stated range; Theorem 3.4 assumes ε<=0.588, not f<=0.588, and admissibility in Theorem 3.2 requires δ<(x-2)/x when m=1. The source's reciprocal bound and optimization are not silently repaired.]

[p. 100–102] **Lemma 3.10.**
- Let L=log(C_1(k)/(2π)), P=k X^(3/2)e^(-2X)/(C_1(k)sqrt(π)). (L,P abbreviate repeated expressions only.) F_1=P[1+(15/16+L)/X+(225/1024+(15/32)L+L^2/4)/X^2].
- Ã<P[1+15/(16X)+105/(512X^2)+L(1/X+3/(16X^2))+(C_2 kπ/(C_1(k)sqrt(2sqrt(2))))exp(-2(sqrt(2)-1)X)(1/X+3/(16sqrt(2)X^2))].
- B̃_H<P exp(-2(sqrt(2)+1)X)[(2k sqrt(π)/(C_1(k)log H))(C_2 log(kH)+C_3)(1/sqrt(2X)+log(C_1(k)/k)/(X sqrt(X)))] as printed. [note: exponential factor in this display differs from factoring the preceding B̃_H bound on p.99 by P.]
- Sufficient for F_1-Ã-B̃_H>0:
(15/1024+(9/32)L+L^2/4)/X^2
[p. 101]
> (C_2 sqrt(π)k/C_1(k))exp(-2(sqrt(2)-1)X)/sqrt(2X)
*[sqrt(π/(2sqrt(2)))(sqrt(2/X)+3/(16X^(3/2)))+2(1+(log k+C_2/C_3)/log H)(1+(sqrt(2)/X)log(C_1(k)/k))]
> (C_2 k sqrt(π)/C_1(k))exp(-2(sqrt(2)-1)X)*18.2/sqrt(2X),
for C_1(k)<=32π,X>=sqrt(2)log(1000/(32π)),k<=H. [note: the intermediate comparison is printed with > in this direction; to majorize the bracket by 18.2 would need the opposite comparison.]
- Thus compare C_1(k)(15/1024+...)/(k C_2 sqrt(π)*18.2) with X^(3/2)exp(-2(sqrt(2)-1)X).
- For X>=sqrt(2)log(kH/C_1(k)), source prints
X^(3/2)exp(-2(sqrt(2)-1)X)<X^(3/2)(kH/C_1(k))^(-3/2)
=(1/k)(1/sqrt(k))(sqrt(2)C_1(k)log(kH/C_1(k))/H)^(3/2).
[note: first step uses exponent -3/2 and equality uses lower bound on X, rather than X itself; these comparisons are as printed.]
- (1/sqrt(k))(sqrt(2)C_1(k)log(kH/C_1(k))/H)^(3/2) maximal at k=e^3 C_1(k)/H (treating C_1(k) as fixed in the calculation).
- Hence X^(3/2)exp(-2(sqrt(2)-1)X)<C_1(k)(3sqrt(2))^(3/2)/(kH e^(3/2)).
- Compare (15/1024+...)/(C_2 sqrt(π)*18.2) and (3sqrt(2))^(3/2)/(H e^(3/2)). C_1(k)>=9.14,C_2=0.9185 => 0.1843>(3sqrt(2))^(3/2)/(H e^(3/2))≈0.002 since H>=1000 (as printed).
- Source says remainder negligible; next bounds terms for m=1.
[p. 102]
- X>=sqrt(2)log(kH/C_1(k)), C_1(k)<=32π => X>=sqrt(2)log(1000/(32π))≈3.24885.
- Reste=C̃_H+D̃_H+3Ẽ(H)+R̃/sqrt(x)<=(log H log k)^2 for k!=1, <=(log H)^2 for k=1.
- Treat k!=1. exp(X/sqrt(2))>=kH/C_1(k) =>
Reste<=(log H log k)^2<=((log H log k)^2/(kH/C_1(k))^2)exp(Xsqrt(2))<=C_1^2(χ)e^(-2)(log(1000)/1000)^2 exp(Xsqrt(2))<=0.0653 exp(Xsqrt(2)).
- K=0.0653; compare φ(k)K exp(Xsqrt(2)-RX^2/2) to sqrt(kφ(k)/(C_1(k)sqrt(π))) X^(3/4)exp(-X); k/(φ(k)C_1(k)sqrt(π))>=1/(32πsqrt(π)).
- 0.0653 exp(Xsqrt(2)-RX^2/2)<=c sqrt(1/(32πsqrt(π)))X^(3/4)exp(-X) iff c>=K sqrt(32πsqrt(π))exp(Xsqrt(2)-RX^2/2+X)X^(-3/4); source concludes c>=7.1521*10^(-20).
- Remainder claimed negligible, absorbed in rounding. [note: source does not separately treat k=1 after giving its remainder bound; nor give a proof that rounding absorbs this term into the strict inequality in the lemma. The lemma uses C_1(k)<=32π in its proof but this bound is not an explicit hypothesis of Theorem 3.4.]

[p. 102–103] §3.3.
**Corollary 3.1.**
- For ky/(2π)>1, (-1)^j R'(y)/log(ky/(2π))<=(-1)^j C_2/[y log(ky/(2π))].
- Apply Lemma 3.5; statement recorded above with its printed logarithm and signs. [note: comparison using q(Y) in place of variable q(y) is not explained by this one-line proof.]

**Lemma 3.11.** <= Rosser [4], p.222; no proof reproduced.

[p. 104] **Theorem 3.5.** Proof also follows Corollary 3.2 in source.
- Choose T=(C_1(k)/k)exp(νX)>=H, 1/sqrt(m+1)<=ν<=1 => W_m<=T<=W_0 by (3.7).
- Split Theorem 3.2 zero sums at T, then at H: bound their contribution by φ(k)[(1+mδ/2)Ã_1+A(m,δ)Ã_2], where Ã_1=sum_(ρ∈℘(χ),|γ|<=T)x^(β-1)/|ρ|, Ã_2=sum_(ρ∈℘(χ),|γ|>T)x^(β-1)/|ρ(ρ+1)...(ρ+m)|.
- First part: by GRH(k,H), Lemmas 3.3–3.4,
Ã_1<=sum_(|γ|<=H)1/(sqrt(x)|ρ|)+(1/(2x))[x sum_(H<=|γ|<=T)φ_0(γ)+sqrt(x)sum_(H<=|γ|<=T)1/|γ|]
<=Ẽ(H)/sqrt(x)+(1/(2sqrt(x)))sum_(H<=|γ|<=T)1/|γ|+(1/2)sum_(H<=|γ|<=T)φ_0(γ)
<=Ẽ(T)/sqrt(x)+(1/2)sum_(H<=|γ|<=T)φ_0(γ).
- Corollary 3.1, j=1,m=0: sum_(H<=|γ|<=T)φ_0(γ)={1/π-q(Y)}int_H^T φ_0(y)log(y/(2π))dy+B_1(T,H,T) as printed; B_1(T,H,T)<2R(T)φ_0(T). [note: equality rather than <= and lower endpoint inclusive as printed.]

[p. 105]
- Bound I_1=(1/π-q(Y))int_H^T φ_0(y)log(ky/(2π))dy. Source writes V''=X/ν=Y-2X-νX for Y=X(1-ν)^2/ν. [note: identity would use +2X, as in p.106; retain printed sign.]
- Substitution y=(C_1(k)/k)exp(X^2/y) (source reuses y):
int_U^V log(ky/(2π))φ_0(y)dy=X^4[Γ(-2,V'')-Γ(-2,U'')]+X^2 log(C_1(k)/(2π))[Γ(-1,V'')-Γ(-1,U'')].
- For ν<=1 and x>0, Γ(ν,x)<=x^(ν-1)int_x^inf e^(-t)dt=x^(ν-1)e^(-x). Thus integral <=X^4 V''^(-3)e^(-V'')+X^2 d V''^(-2)e^(-V'').
- I_1<=(1/π+q(Y))X^2(X^2 V''^(-3)+dV''^(-2))e^(-V'')
<=(1/π-q(T))e^(-Y-2X)(kT/C_1(k))[X^4/(X/ν)^3+dX^2/(X/ν)^2]
<=(1/π+q(T))e^(-Y-2X)(kT/C_1(k))XG_0, G_0=ν^2(ν+d/X).
- Ã_1<=Ẽ(T)/sqrt(x)+(1/2)[(1/π+q(T))e^(-Y-2X)(kT/C_1(k))XG_0+2R(T)φ_0(T)].

[p. 106]
- Second part: Lemma 3.4 gives Ã_2<=(x/2)sum_(|γ|>T)φ_m(γ)+(sqrt(x)/2)sum_(|γ|>T)1/|γ|^(m+1) as printed. [note: factors x and sqrt(x) inconsistent with x^(β-1) in definition, as in proof of Theorem 3.3.]
- Corollary 3.1 (j=0): sum_(|γ|>T)φ_m(γ)<=(1/π+q(Y))int_T^inf φ_m(y)log(ky/(2π))dy+B_0(Y,T,inf). For m=2, B_0(T,T,inf)<2R(T)φ_2(T); sum_(|γ|>T)1/|γ|^(m+1)<=C̃_T+D̃_T.
- By Lemma 3.9 substitution:
int_T^inf φ_m(y)log(ky/(2π))dy=(z_m^2/(2m^2))(k/C_1(k))^m[K_2(z_m,U_m)+(2md/z_m)K_1(z_m,U_m)], U_m=νsqrt(m)=U', z=z_m.
- Lemma 3.8: K_2(z,U')+(2dm/z)K_1(z,U')<(U'+2/z+2dm/z)Q_1(z,U')<=sqrt(m)(ν+(1+dm)/(mX))U'^2/[z(U'^2-1)] exp(-z(U'+1/U')/2).
- Source writes -z(U'+1/U')/2=Xsqrt(m)(νsqrt(m)+1/(νsqrt(m)))=mνX+X/ν=mνX+(Y+2X-νX). [note: leading minus sign makes equality inconsistent.]
- Define G_1=(m-1)ν^2/(mν^2-1)*(ν+(1+dm)/(mX)); exp(νX(m-1))=(kT/C_1(k))^(m-1), sqrt(m)/z=1/(2X).
- K_2+(2dm/z)K_1<G_1 e^(-Y)m/[2(m-1)] X^(-1)e^(-2X)(kT/C_1(k))^(-(m-1)).
- Hence int_T^inf φ_m(y)log(ky/(2π))dy<[G_1 e^(-Y)/(m-1)](k/C_1(k))X e^(-2X)T^(-(m-1)).

[p. 107]
- G_2=R_m(δ)(1+πq(T))/2^m. Lemma 3.11 =>
A(m,δ)φ(k)/2*(1/π+q(T))int_T^inf φ_m(y)log(ky/(2π))dy<(2/δ)^m φ(k)/2 *G_2 kG_1 e^(-Y)/[π(m-1)C_1(k)] X e^(-2X)T^(-(m-1)).
- Combine the two parts:
φ(k)[(2+mδ)Ã_1/2+A(m,δ)Ã_2]<[XG_2 e^(-2X-Y)φ(k)/(2π)](k/C_1(k))[G_1/(m-1) T^(-(m-1))(2/δ)^m+G_0 T]+r,
since 1+mδ/2<R_m(δ)/2^m<G_2/π as printed. [note: last comparison does not follow from definition of G_2.]
- r=φ(k)(1+mδ/2)R(T)φ_0(T)+A(m,δ)φ(k)R(T)φ_2(T)+(φ(k)/sqrt(x))[(1+mδ/2)Ẽ(T)+A(m,δ)(C̃_T+D̃_T)/2].
- Assuming G_0/G_1 independent of ν for minimization, choose T=(G_1/G_0)^(1/m)2/δ. Bracket then =m/(m-1) G_1^(1/m)G_0^(1-1/m)2/δ.
- ε_1=φ(k)[(2+mδ)Ã_1/2+A(m,δ)Ã_2]+mδ/2 < (1/2)[mG_2 X e^(-2X-Y)2kφ(k)G_1^(1/m)G_0^(1-1/m)/(δ(m-1)πC_1(k))+δ]+r (as printed).
- Source chooses δ=[G_0^(1-1/m)G_1^(1/m)e^(-Y)2kφ(k)/((m-1)πC_1(k))]^(1/2)X^(1/2)e^(-X).
- Then T=(G_1/G_0)^(1/(2m))[2C_1(k)(m-1)πe^Y/(kφ(k)G_0)]^(1/2)X^(-1/2)e^X.
[note: source's bracket for ε_1 has δ rather than mδ, and the chosen δ does not contain G_2, despite the displayed expression; the following choice of m and T is retained.]

[p. 108]
(3.10) ε_1<G_2[G_0^(1-1/m)G_1^(1/m)e^(-Y)2kφ(k)/(πC_1(k))]^(1/2) m/sqrt(m-1) X^(1/2)e^(-X)+r.
- Choose m=2 minimizing m/sqrt(m-1). Need T=(G_1/G_0^3)^(1/4)e^(Y/2)sqrt(2πC_1(k)/(kφ(k)))X^(-1/2)e^X=(C_1(k)/k)e^(νX).
- Compatibility iff f(ν)=1, where f(ν)=(C_1(k)φ(k)/(2πk))(G_0^3/G_1)^(1/2) X exp(-X(1-ν)^2/ν-2X(1-ν)).
- On 1/sqrt(2)<ν<=1, G_1 decreasing (asserted), f strictly increasing, lim_(ν->1/sqrt(2)+)f(ν)=0 and f(1)>1 for X>=1 (asserted). Unique root.
- H(ν)=G_0^3/G_1=[ν^2(ν+d/X)]^3/{ν^2/(2ν^2-1)*(ν+(1+2d)/(2X))}<(ν+d/X)^2.
- ν_0=1-log(C_1(k)φ(k)X/(2kπ))/(2X). H(ν_0)<1 if ν_0+d/X<1, i.e. X>kC_1(k)/(2πφ(k))=X_2 (source prints incomplete condition “ν+d/X” before the expanded inequality).
[p. 109]
- f(ν_0)=(G_0^3/G_1)^(1/2) exp(-log^2(C_1(k)φ(k)X/(2kπ))/(4ν_0 X)). Therefore f(ν_0)<1=f(ν) when X>X_2 => ν>ν_0, T>(C_1(k)/k)exp(ν_0 X)=sqrt(2πC_1(k)/(kφ(k)))exp(X-(log X)/2).
- Choose X_0 by exp(X_0-(log X_0)/2)=H_k sqrt(kφ(k)/(2πC_1(k))). Then X>=max(X_0,10) ensures T>H_k (source's H_k is the relevant verified height).
- Assume X>=X_3=2kπe/(C_1(k)φ(k)) to make ν_0 increasing in X, C_1(k)<=32π => ν_0>0.746 and ν_0<ν<1.
(3.11) K=G_2(sqrt(G_0G_1)e^(-Y))^(1/2).
- G_0G_1<(1+d/X)ν_0/(2ν_0^2-1)*(ν_0+(1+2d)/(2X))<8.995.
- Four bounds:
  1. sqrt(kφ(k)/(2πC_1(k))) X^(1/2)e^(-X)<=1/H by choice of X_0.
  2. δ=2(G_0G_1)^(1/4)e^(-Y/2)sqrt(kφ(k)/(2πC_1(k))) X^(1/2)e^(-X)<=2sqrt(3)/H.
  3. G_2=R_2(δ)(1+πq(T))/2^2 <(1+3.006δ/2)^2(1+πq(T)).
[p. 110]
- R_2(δ)/2^2=[((1+δ)^3+1)/2]^2=[1+δ(3+3δ+δ^2)/2]^2<(1+3.006δ/2)^2 since 1+δ+δ^2/2<1.002 (as printed). [note: for δ close to 2sqrt(3)/1000 the latter comparison is not ensured.]
  4. |q(T)|<=|q((C_1(k)/k)e^(ν_0 X))|=C_2/[((C_1(k)/k)e^(ν_0 X)) log((C_1(k)/(2π))e^(ν_0 X))]
<C_2/[T log(kH/(2π))]=C_2(G_0^3/G_1)^(1/4)e^(-Y/2)sqrt(kφ(k)/(2πC_1(k)))X^(1/2)e^(-X)/log(H/(2π)) (as printed).
[note: comparison from q at smaller T to q at larger T is reversed for its decreasing absolute value, and equality replaces kH by H in the logarithm.]
- G_0^3/G_1<(ν+d/X)^2<=(1+log(16)/10)^2, e^(-Y/2)<=1, H>=1000.
- 1+πq(T)<1+[πC_2 sqrt(1+log(16)/10)/log(1000/(2π))]sqrt(kφ(k)/(2πC_1(k)))X^(1/2)e^(-X)<1+πC_2 sqrt(1+log(16)/10)/log(1000/(2π)).
- K<sqrt(3)G_2<sqrt(3)[1+πC_2 sqrt(1+log(16)/10)/log(1000/(2π))](1+(3.006/2)*2sqrt(3)/1000)^2<1.75126. [note: printed last numerical comparison does not hold as displayed; a factor 1/H from bound 1 is absent in the bracket.]
- Substitute into (3.10): ε_1<2sqrt(2/π)K sqrt(kφ(k)/C_1(k))X^(1/2)e^(-X)+r<2.79461 sqrt(kφ(k)/C_1(k))X^(1/2)e^(-X)+r.

[p. 111–112] Remainder terms involving R(T).
- R(T)=C_2 log(kT)+C_3, φ_0(T)=exp(-X/ν)/T<=e^(-X)/T, φ_m(T)=φ_0(T)T^(-m).
- 1/T=X^(1/2)e^(-X)sqrt(kφ(k)/C_1(k)) sqrt(G_0/(2πe^Y))(G_0/G_1)^(1/4).
- R(T)φ_0(T)<=X^(1/2)e^(-X)sqrt(kφ(k)/C_1(k))*[(C_2 log(kT)+C_3)sqrt(G_0/(2πe^Y))(G_0/G_1)^(1/4)e^(-X)].
- G_0<=1+d/X, G_0/G_1<=2ν^2-1<1 (m=2), e^Y>1, log(kT)=νX+log C_1(k)<=X+log(32π).
- For X>=10,C_1(k)<=32π, bracket multiplied by (1+δ)φ(k) is <=φ(k)(1+2sqrt(3)/1000)[C_2(X+log(32π))+C_3]sqrt((1+log(16)/10)/(2π))e^(-X)<=0.933φ(k)Xe^(-X)<=0.0933 if X>=X_1.
- Thus (1+δ)φ(k)R(T)φ_0(T)<=0.0933 sqrt(kφ(k)/C_1(k))X^(1/2)e^(-X).
- Source writes A(2,δ)/T^2=2sqrt(G_1/G_0)<2. [note: inconsistent with the T–δ relation and G_0/G_1<1 above.]
- A(2,δ)R(T)φ_2(T)<R_2(δ)R(T)φ_0(T)/2^2, so contribution multiplied by φ(k)<=0.0943 sqrt(kφ(k)/C_1(k))X^(1/2)e^(-X).
- Both terms together <=0.2 sqrt(kφ(k)/C_1(k))X^(1/2)e^(-X).

[p. 112–113] Remaining C̃_T,D̃_T,Ẽ(T),R̃/x.
- f(k)<=log k/log 2 by Proposition 3.1. For m=2,H>=1000,C_1(k)<=32π:
3Ẽ(T)=3[log^2 T/(2π)+log(k/(2π))log T/π+C_2+2(log(k/(2πe))/π+C_2 log k+C_3)];
C̃_T=[log(kT/(2π))+1/2]/(2πT^2);
D̃_T=[2C_2 log(kT)+2C_3+C_2/3]/T^3.
- R̃/sqrt(x)<=φ(k)[(f(k)+0.5)log x/x+4log k/x+13.4]/sqrt(x) as printed. Sum of these quantities <=(log T log k)^2 for k!=1, <=log^2 T for k=1. [note: R̃ estimate does not agree with its definition in Theorem 3.2.]
- Seek c with A(2,δ)φ(k)(log T log k)^2/sqrt(x)<=c sqrt(kφ(k)/C_1(k))X^(1/2)e^(-X).
- A(2,δ)<=R_2(δ)/δ^2, T=sqrt(G_1/G_0)2/δ => A(2,δ)<=R_2(δ)T^2 G_0/(4G_1).
- Since 1/sqrt(x)=exp(-RX^2/2), sufficient
c>=R_2(δ)G_0/(4G_1) T^2 φ(k)(log T log k)^2 sqrt(C_1(k)/(kφ(k)))X^(-1/2)exp(X-RX^2/2).
- G_0/G_1<1, T^2=(C_1(k)/k)^2 exp(2νX)<=(C_1(k)/k)^2 exp(2X) => sufficient
c>=R_2(δ)C_1(k)^2/4*(log^2 k/k^2)*(log(C_1(k)/k)+X)^2 sqrt(C_1(k)φ(k)/k)X^(-1/2)exp(3X-RX^2/2).
- φ(k)/k<=1, log^2 k/k^2<=1, R_2(δ)<=(1+3.006δ/2)^2 as printed (cf. earlier bound on R_2/4), δ<=2sqrt(3)/H<=2sqrt(3)/1000.
- Source concludes sufficient
c>=(1/4)(1+(3.006/2)*2sqrt(3)/1000)^2 C_1(k)^2(log C_1(k)+X)^2 sqrt(C_1(k)) X^(-1/2) exp(3X-RX^2/2).
- C_1(k)<=32π,X>=10 => c>=0.64286*10^(-190) suffices. For k=1 replace log^2 k/k^2 bound by 1, same calculation.
- Combining bounds gives coefficient below 3 in normalized ψ estimate. [note: theorem uses C=min(C_1(k),32π), while proof imposes C_1(k)<=32π. Source does not explicitly explain substitution of C for C_1(k) when C_1(k)>32π, nor separately derive the θ estimate or account for ψ-θ in this proof. The printed remainder estimates and rounding are not independently validated.]

**Corollary 3.2.**
- Use Theorem 3.5 with X>=X_5>=X_4 and ε decreasing for X>=10 (from its expression). The source presents the proof of Theorem 3.5 after the corollary, without a separate proof block.

[p. 113–115] §3.4, **Theorem 3.6.**
- k=3,l=1,2. Want |θ(x;3,l)-x/2|<cx/log x. Theorem 3.5: ε(X)=(3/2)sqrt(6/20.92) X^(1/2)e^(-X).
- H_3=10000: exp(X_0-log X_0/2)>=10000 sqrt(6/(2π*20.92))≈2136.51; X_0≈8.76. exp(X_1-log X_1)>=20, X_1≈4.5; X_2≈4.99,X_3≈1.22. Thus X>=10 suffices.
- ε(X)log x=RX^2ε(X). For X>=10 the source prints c<=R*10^2 exp(10)<=0.12. [note: displayed expression cannot be <=0.12; it omits prefactors and has a positive exponential.]
- Ramaré's additional numerical bounds |θ(x;3,l)-x/2|<c x/2:
  log x>=400: c=0.0008464421,m=3,δ=0.00042325;
  log x>=500: c=0.0006048271,m=3,δ=0.00030250;
  log x>=600: c=0.0004190635,m=2,δ=0.00027950.
- For exp(600)<=x<=exp(964.59...), c<=0.0004190635*964.6/φ(3)<=0.203 in the x/log x bound.
- exp(400)<=x<=exp(600): c<=0.0008464421*600/φ(3)<=0.254.
- Using [3], 10^100<=x<=exp(400): c<=0.001310*400/φ(3)<=0.262.
- 10^30<=x<=10^100: c<=0.001813*100log(10)/φ(3)<=0.42/2<=0.21.
- 10^13<=x<=10^30: c<=0.001951*30log(10)/φ(3)<=0.14/2<=0.07.
- 10^10<=x<=10^13: c<=0.002238*13log(10)/φ(3)<=0.067/2<=0.00335 as printed. [note: 0.067/2=0.0335, not 0.00335; unaltered in digest.]
- 0<=x<=10^10: |θ(x;3,l)-x/2|<2.072sqrt(x) <= Theorem 5.2.1 of [3].
- Source concludes Theorem 3.6 for x>1. [note: final small-x check or conversion of the square-root bound to 0.262x/log x for the full small range is not supplied in source.]

[p. 115] §3.5, **Proposition 3.2.** <= [7], p.294 (cited asymptotic).

[p. 116–117] **Theorem 3.7.**
- Set x_0=10^10; T>=1. Full GRH => x^(β-1)=x^(-1/2) for every nontrivial zero. Theorem 3.2 gives normalized error <ε, where
ε=A(m,δ)sum_χ sum_(|γ|>T)x^(-1/2)/|ρ(ρ+1)...(ρ+m)|+(1+mδ/2)sum_χ sum_(|γ|<T)x^(-1/2)/|ρ|+mδ/2+R̃/x.
- Bound by A(m,δ)φ(k)/sqrt(x) sum_(|γ|>T)1/|γ|^(m+1)+(1+mδ/2)φ(k)/sqrt(x) sum_(|γ|<T)1/|ρ|+mδ/2+R̃/x.
- Source then writes ε<A(m,δ)φ(k)/(2sqrt(x))(C̃_T+D̃_T)+(1+mδ/2)φ(k)/sqrt(x) Ẽ(T)+mδ/2+R̃/x. [note: factor 1/2 in tail term is not explained by preceding full-GRH bound; <T vs <=T retained.]
- m=1: C̃_T=[log(kT/(2π))+1]/(πT); D̃_T=[2C_2 log(kT)+2C_3+C_2/2]/T^2; Ẽ(T)=log^2 T/(2π)+log(k/(2π))log T/π+C_2+2[log(k/(2πe))/π+C_2 log k+C_3].
- Choose T=2R_1(δ)/(δ(2+δ)), δ=log x/(πsqrt(x)). With Lemma 3.11,
R_1(δ)/(2δ)(C̃_T+D̃_T)=(2+δ)/(4π)[log(kR_1(δ)/(πδ(2+δ)))+1+πδ(2+δ)/(2R_1(δ))*(2C_2 log(2kR_1(δ)/(δ(2+δ)))+2C_3+C_2/2)],
(1+δ/2)Ẽ(T)=(2+δ)/(4π)[log^2(2R_1(δ)/(δ(2+δ)))+2log(k/(2π))log(2R_1(δ)/(δ(2+δ)))+2πC_2+4π(log(k/(2πe))/π+C_2 log k+C_3)].
- Put A=C_2 log((2kπsqrt(x)/log x) R_1(δ)/(2+δ))+C_3+C_2/4. Source expands:
ε sqrt(x)/φ(k)=(2+δ)/(4π)[log^2((2πsqrt(x)/log x)R_1(δ)/(2+δ))+2log(k/(2π))log((2πsqrt(x)/log x)R_1(δ)/(2+δ))+log((k sqrt(x)/log x)R_1(δ)/(2+δ))+(log x/sqrt(x))(2+δ)A/R_1(δ)]
+(2+δ)/(4π)[1+2πC_2+4π(log(k/(2πe))/π+C_2 log k+C_3)]+log x/(2πφ(k))+R̃/(φ(k)sqrt(x)).
- For x>=x_0, δ_1=log x_0/(πsqrt(x_0)), R_1(δ)/(2+δ)=(2+2δ+δ^2)/(2+δ)=1+δ(1+δ)/(2+δ)<=d_1=1+δ_1(1+δ_1)/(2+δ_1), and (2+δ)/R_1(δ)<=1. For 3<=k<=45log x, φ(k)>=2 in term log x/(2πφ(k)).
- Let ε' denote resulting upper bound. Source gives bracket expansion for this range:
[...]=(1/4)log^2 x+log x[log(2πd_1/log x)+1/2+log(4log x/(10π))]
+log^2(2πd_1/log x)+2log(4log x/(10π))log(2πd_1/log x)+log(4d_1/5)+(log x/sqrt(x))A.
[note: factors 4/5 here do not correspond to substitution k=45log x stated in text; retain expansion without correction.]
- lim_(x->inf)ε'/log^2 x=1/(8π). Expression ε'/log^2 x increasing in k (source first writes ε' log^2 x), choose k=45log x; then decreasing in x and <=0.0777763 for x>=x_0. Thus part 1 with 1/(4π).
- Direct calculation of max ε sqrt(x)/(φ(k)log^2 x) over 1<=k<=432 using exact φ(k) yields <=0.1094. Thus part 2 with 11/(32π).

[p. 117–118] Remark: at k=1 bound is twice as weak as Rosser–Schoenfeld's |ψ(x)-x|<=(1/(8π))sqrt(x)log^2 x for x>73.2 under RH. Difference attributed to exact contribution of low zeros with γ<=D≈158 to sum 1/|ρ|, and better R(T) for fixed k=1.

[p. 118] **Corollary 3.3.**
- [3], Theorem 5.2.1: for every k from Lemma 3.2 and 224<=x<=10^10, |ψ(x;k,l)-x/φ(k)|<=sqrt(x).
- sqrt(x)<(11/(32π))sqrt(x)log^2 x for x>=21.
- Combine with Theorem 3.7(2) for x>=10^10 (under full GRH).

[p. 121] **Definition 4.1.** Counting function as stated (the prose says smaller than x, but displayed sum includes p=x).
**Lemma 4.1.** Integration by parts and bounding the integrand by endpoint values; source gives identities without a separate derivation.
**Theorem 4.2.** Cited from [6], no proof reproduced.

[p. 122–123] **Theorem 4.1(ii).** §4.1.1.
- Partial summation: π(x;k,l)-π(x_0;k,l)=θ(x;k,l)/log x-θ(x_0;k,l)/log x_0+int_(x_0)^x θ(t;k,l)/(t log^2 t)dt.
- Choose x_0=10^5. θ(10^5;3,1)=49753.417198..., π(10^5;3,1)=4784; θ(10^5;3,2)=49930.873458..., π(10^5;3,2)=4807. K≈470 attained for l=2.
- x>=10^20: split integral at 10^10 and sqrt(x).
- int_(10^5)^(10^10) θ(t;k,l)/(t log^2 t)dt < (1/φ(k))int_(10^5)^(10^10)dt/log^2 t+2.072 int_(10^5)^(10^10)dt/(sqrt(t)log^2 t)=10381055.54...=M (k=3).
- int_(10^10)^sqrt(x) θ(t;3,l)/(t log^2 t)dt<c_0(sqrt(x)-10^10)/log^2(10^10); int_sqrt(x)^x θ(t;3,l)/(t log^2 t)dt<c_0(x-sqrt(x))/log^2(sqrt(x)). [note: visually rechecked on p.122; denominator is log^2 sqrt(x).]
- Source concludes π(x;3,l)<c_0 x/log x+K+M+c[(sqrt(x)-10^10)/log^2(10^10)+(x-sqrt(x))/log^2(sqrt(x))] < (x/log x)[c_0+(K+M+c(10^20-10^10)/log^2(10^10))log(10^20)/10^20]<0.545x/log x. [note: c replaces c_0 as printed; monotonicity needed for comparison with endpoint not supplied.]
- 10^10<=x<=10^20: 10^5<=sqrt(x)<=10^10. Source prints π(x;3,l)<K+int_(10^5)^(10^10) θ(t;3,l)/(t log^2 t)dt+int_(10^10)^x θ(t;3,l)/(t log^2 t)dt <(x/log x)[c_0+(log x/x)(K+M-10^10 c_0/log^2(10^10))+(c_0/log^2(10^10))log x]<0.5468x/log x. [note: rechecked visually on p.122; first displayed inequality omits θ(x;3,l)/log x, restored in next display.]
- 10^5<=x<=10^10: int_(10^5)^x θ(t;k,l)/(t log^2 t)dt <(1/2)int_(10^5)^x dt/log^2 t+2.072 int_(10^5)^x dt/(sqrt(t)log^2 t).
- int_a^b dt/(sqrt(t)log^2 t)=[2sqrt(t)/log^2 t]_a^b+4int_a^b dt/(sqrt(t)log^3 t).
- Hence π(x;3,l)< x/(2 log x)+2.072sqrt(x)/log x+K+(1/2)[x/log^2 x-10^5/log^2(10^5)+2int_(10^5)^x dt/log^3 t]+2.072[2sqrt(x)/log^2 x-2sqrt(10^5)/log^2(10^5)+4int_(10^5)^x dt/(sqrt(t)log^3 t)]<0.55x/log x for x>=6*10^5.

[p. 123–124] §4.1.2, preliminary lower bound.
- KK≈462; c=(1-0.002238)/2=0.498881.
- x>=10^10: π(x;3,l)>KK+θ(x;3,l)/log x+int_(10^5)^x θ(t;k,l)/(t log^2 t)dt>cx/log x, since KK>0 and integral positive.

**Lemma 4.2.** Cited from McCurley [5]; better than Theorem 4.2 for x<=2.5*10^5.
- For 10^5<=x<=10^10 and x_0<=x<=x_1, π(x;3,l)>(x/log x)[d+(KK+int_(10^5)^x_0 θ(t;3,l)/(t log^2 t)dt)log x_1/x_1].
- Bound integral below by d int_(10^5)^x dt/log^2 t if 10^5<=x<=2.5*10^5; otherwise d int_(10^5)^(2.5*10^5)dt/log^2 t+int_(2.5*10^5)^x(t/2-2sqrt(t))/(t log^2 t)dt. [note: source uses 2 rather than 2.072 here.]
- Maple checks intervals [10^5,2*10^6], [2*10^6,3*10^7], [3*10^7,3*10^8], [3*10^8,3*10^9], [3*10^9,10^10] => π(x;3,l)>0.499x/log x throughout.

[p. 124] §4.1.3, small values (completes Theorem 4.1(ii)).
- For x<6*10^5 test π(p;3,l)<0.55p/log p and 0.49888p/log p<π(p-1;3,l) at primes p≡l mod 3.
- Largest failures p=229849 and p=151 respectively. π(229869;3,l)<=10241<0.55*229869/log(229869)≈10241.0075; π(151;3,l)>=16>0.49888*151/log 151≈15.01.
- Therefore 0.49888x/log x<π(x;3,l) for x>=151 and π(x;3,l)<0.55x/log x for x>=229869.

[p. 125] **Theorem 4.1(i).** §4.1.4.
- Theorem 3.6: θ(t;3,l)>t/φ(3)(1-α/log t), α=φ(3)*0.262=0.524 (source writes x in the displayed bound for θ(t)).
- Partial summation => π(x;3,l)>J(x,α)=KK+x/(φ(k)log x)(1-α/log x)+(1/φ(k))int_(10^5)^x (1-α/log t)dt/log^2 t.
- J'(x,α)=(1/φ(k))[(1-α/log x)/log x+α/log^3 x]; derivative of x/(φ(k)log x)=(1/φ(k))(1/log x-1/log^2 x).
- First exceeds second iff α-1<α/log x, true for x>1.
- J(10^5,0.524)≈4607.75>10^5/(2 log(10^5))≈4342.94; computer checks x<=10^5 for l=1,2. Thus x/(2 log x)<π(x;3,l) for x>=151.

[p. 126–127] §4.2.1 Legendre's sieve and progression mod 4.
- Sieve [1,x] by primes p<=sqrt(x), removing primes p themselves. For p=2, remove floor(x/2); for p=3, new removals floor(x/3)-floor(x/6); for p=5, new removals floor(x/5)-floor(x/10)-floor(x/15)+floor(x/30).
- Surviving integers are 1 and primes in (sqrt(x),x]. Inclusion-exclusion:
π(x)-π(sqrt(x))+1=x-sum_(p_i<=sqrt(x))floor(x/p_i)+sum_(p_i<p_j<=sqrt(x))floor(x/(p_i p_j))-... (x integer).
- Products of distinct primes count intersections of divisibility classes; every composite <=x has a prime factor <=sqrt(x). Add back π(sqrt(x)) when recovering π(x) because sieve removed those primes.
- Second sieve removes survivors n≡3 mod 4. Intersection with 2|n empty; intersection with 3|n is n≡3 mod 12, size floor((x+9)/12).
- New removals floor((x+1)/4)-sum_(2<p_i<=sqrt(x))floor((x+c_i)/(4p_i))+sum_(2<p_i<p_j<=sqrt(x))floor((x+c_ij)/(4p_i p_j))-..., where c_i (resp. c_ij) is negative CRT solution of n≡3 mod 4 and n≡0 mod p_i (resp. p_i p_j), modulo 4p_i (resp. 4p_i p_j).
- Source specifies nonnegative representative a mod b in [0,b], using a mod b if a>=0 and b-(a mod b) if a<0. [note: endpoint convention as printed; representative normally belongs to [0,b).]
- Remove 1, restore primes <=sqrt(x) congruent 1 mod 4:
π(x;4,1)=π(x)-π(sqrt(x))+1+π(sqrt(x);4,1)-1
-[floor((x+1)/4)-sum floor((x+c_i)/(4p_i))+sum floor((x+c_ij)/(4p_i p_j))-...].
[note: final displayed formula in source writes p_i<=sqrt(x) without the exclusion of p_i=2 in these sums; preceding CRT construction excludes 2.]
- For 49=7^2<=x<=11^2-1=120, bracket is floor((x+1)/4)-floor((x+9)/12)-floor((x+5)/20)+floor((x+45)/60)-floor((x+21)/28)+floor((x+21)/84)+floor((x+105)/140)-floor((x+105)/420).
[p. 128]
- x=100: π(100;4,1)=25-4+1+1-1-(25-9-5+2-4+1+1+0)=11. Difference π(x;4,3)-π(x;4,1) removes need to calculate π(x)-π(sqrt(x)).

[p. 128–129] §4.2.2 General Meissel–Lehmer formula.
**Definition 4.2.**
- Sieve only by p_1,...,p_a, not necessarily through sqrt(x). Removed count sum_(1<=i<=a)floor(x/p_i)-sum_(1<=i<j<=a)floor(x/(p_i p_j))+... .
- Survivors count 1+P_1(x,a)+P_2(x,a)+... . P_1(x,a)=π(x)-π(p_a)=π(x)-a (x>=p_a).
- Subtract removed count from floor(x) to obtain the inclusion-exclusion definition of φ(x,a).
(4.1) φ(x,a)=1+π(x)-π(p_a)+P_2(x,a)+P_3(x,a)+... .
- Restrict to residue classes. For a>=1 all survivors odd, so φ(x,a)=φ(x,a;4,1)+φ(x,a;4,3). Split (4.1), identifying residue of each factorization:
(4.2) π(x;4,1)=φ(x,a;4,1)+π(p_a;4,1)-1-P_2(x,a;4,1)-... .
(4.3) π(x;4,3)=φ(x,a;4,3)+π(p_a;4,3)-P_2(x,a;4,3)-... .

**Theorem 4.3.**
- Partition φ(x,a;k,l) by number of prime factors with multiplicity: unit, prime >p_a, products of >=2 primes >p_a.
- Unit contributes δ(l), primes contribute π(x;k,l)-π(p_a;k,l), others sum of P_m for m>=2; rearrange.
[note: δ(l) uses literal l=1 rather than congruence l≡1 mod k, so a representative of l is implicitly intended; for k=1 the convention is l=1.]

[p. 130] §4.2.3 Meissel's formula.
- If p_a<=sqrt(x)<p_(a+1), then P_2=P_3=...=0 and (4.1) reduces to Legendre. If x^(1/3)<p_(a+1)<=sqrt(x), P_3=P_4=...=0. Generally x^(1/r)<p_(a+1)<=x^(1/(r-1)) implies P_r=0, P_(r-1)!=0. Choose a=π(x^(1/r)); Meissel uses a=π(x^(1/3)).
- To count P_2(x,a), use smaller factor p_i>p_a and larger factor p_j>=p_i with p_i p_j<=x. Source's opening line writes i<j, but following sums include equality.
- P_2(x,a)=sum_(p_a<p_i<=sqrt(x))(π(x/p_i)-(i-1)).
- With b=π(sqrt(x)), c=π(x^(1/3)), P_2(x,c)=sum_(i=c+1..b)π(x/p_i)-(b-c)(b+c-1)/2.
- By (4.1),
π(x)=φ(x,c)+(b+c-2)(b-c+1)/2-sum_(i=c+1..b)π(x/p_i).

[p. 131–132] Semiprime counts mod 4.
- Product of two odd primes is 1 mod 4 iff both factors same class. Order p'<=p. For fixed smaller p' in class 1, number of p in same class is π(x/p';4,1)-π(p'-1;4,1).
(4.4) P_2(x,a;4,1)=sum_(p_a<p<=sqrt(x),p≡1 mod 4)[π(x/p;4,1)-π(p-1;4,1)]+sum_(p_a<p<=sqrt(x),p≡3 mod 4)[π(x/p;4,3)-π(p-1;4,3)].
- For either residue r=1,3 separately, b_r=π(sqrt(x);4,r), a_r=π(p_a;4,r) (abbreviations): sum_(p_a<p<=sqrt(x),p≡r mod 4)π(p-1;4,r)=sum_(i=1..b_r-a_r)(i-1)+a_r(b_r-a_r). Reason: order the primes in that class past p_a; each successive prime contributes one more.
- Product is 3 mod 4 iff opposite classes:
(4.5) P_2(x,a;4,3)=sum_(p_a<p<=sqrt(x),p≡1 mod 4)[π(x/p;4,3)-π(p-1;4,3)]+sum_(p_a<p<=sqrt(x),p≡3 mod 4)[π(x/p;4,1)-π(p-1;4,1)].
- These recover [2].
- General k: enumerate ordered residue pairs (r,s)∈[0,k)^2 with rs≡l mod k. Count p_a<p<=sqrt(x), p≡r mod k and p<=q<=x/p, q≡s mod k:
P_2(x,a;k,l)=sum_(r,s:rs≡l mod k)sum_(p_a<p<=sqrt(x),p≡r mod k)[π(x/p;k,s)-π(p-1;k,s)].

[p. 132–133] §4.2.4 Lehmer's formula.
- Choose a=π(x^(1/4)); P_m=0 for m>=4. Count P_3 by fixing smallest prime p_i, i>a; remaining ordered prime pair counted by P_2(x/p_i,i-1). Thus
P_3(x,a)=sum_(i>a)P_2(x/p_i,i-1)=sum_(i=a+1..π(x^(1/3)))sum_(j=i..π(sqrt(x/p_i)))[π(x/(p_i p_j))-(j-1)].
- Let a=π(x^(1/4)), b=π(sqrt(x)), c=π(x^(1/3)).
(4.6) π(x)=floor(x)-sum_(i=1..a)floor(x/p_i)+sum_(1<=i<j<=a)floor(x/(p_i p_j))-...+(b+a-2)(b-a+1)/2-sum_(a<i<=b)π(x/p_i)-sum_(i=a+1..c)sum_(j=i..π(sqrt(x/p_i)))[π(x/(p_i p_j))-(j-1)].
- P_3(x,a;4,1): p_a<p<=p'<=q, pp'q<=x, residue triples (1,1,1),(1,3,3),(3,1,3),(3,3,1).
[p. 134]
- General k, fix first residue r and product residue s of remaining pair:
P_3(x,a;k,l)=sum_(r,s∈[0,k),rs≡l mod k)sum_(p_i>p_a,p_i≡r mod k)P_2(x/p_i,i-1;k,s).

[p. 134–135] §4.2.5 Sieve count φ.
- Most expensive part of prime count; recurrence φ(x,a)=φ(x,a-1)-φ(x/p_a,a-1). Subtract integers divisible by p_a but by none of p_1,...,p_(a-1); bijection n=p_a m. Also follows term by term from Definition 4.2.
- m_k=p_1...p_k. φ(m_k,k)=m_k-sum m_k/p_i+sum m_k/(p_i p_j)-...=m_k prod_(i=1..k)(1-1/p_i)=prod_(i=1..k)(p_i-1)=φ(m_k).
- Periodicity: φ(s m_k+t,k)=sφ(m_k)+φ(t,k), s integer, 0<=t<=m_k. For t>m_k/2, reflection gives φ(t,k)=φ(m_k)-φ(m_k-t-1,k).
- Inverse formula for a positive integer and p_a<=x<p_(a+1)^4: φ(x,a)=1+π(x)-a+P_2(x,a)+P_3(x,a) <= (4.1), P_m=0 for m>=4.
- For class 1 mod 4:
φ(x,a;4,1)=floor((x+3)/k)-sum_(2<p_i<=p_a)floor((x+c_i)/(4p_i))+sum_(2<p_i<p_j<=p_a)floor((x+c_ij)/(4p_i p_j))-...,
where c_i,c_ij are negative CRT solutions of n≡1 mod 4,n≡0 mod p_i or p_i p_j. [note: k in first denominator printed; here k=4.]
- Example φ(30,2;4,1)=#{1,5,13,17,25,29}=6; φ(x,2;4,1)=floor((x+3)/4)-floor((x+3)/12), x=30 gives 8-2=6.
- Alternatively subtract φ(x,a;4,3) from ordinary φ(x,a) for a>=1, by odd survivors:
φ(x,a;4,1)=[floor(x)-sum floor(x/p_i)+...]-[floor((x+1)/4)-floor((x+c_i)/(4p_i))+...]=floor((x+3)/4)-floor((x+c_i)/(4p_i))+... (schematic sums as printed).

[p. 136] General formula for φ.
- a=0: floor(x)=floor(x/4)+floor((x+3)/4)+floor((x+2)/4)+floor((x+1)/4)=sum_(l=0..3)φ(x,0;4,l).
- φ(x,a)=φ(x,a;1,1)=sum_(l=0..k-1)φ(x,a;k,l).
- For gcd(k,l)=1:
(4.7) φ(x,a;k,l)=floor((x+c_0)/k)-sum_(p_i<=p_a,gcd(p_i,k)=1)floor((x+c_i)/(kp_i))+sum_(p_i<p_j<=p_a,gcd(p_i p_j,k)=1)floor((x+c_ij)/(kp_i p_j))-...,
c_0=(-l mod k)=0 if l=0, k-l otherwise; c_i=-solution of n≡l mod k,n≡0 mod p_i (mod kp_i); c_ij analogous with p_i p_j. Unique solutions by CRT.
- Proof: base residue count floor((x+c_0)/k); each intersection with divisibility condition n≡0 mod p is one residue n≡c' mod kp, count floor((x+c)/kp) for c=-c' mod kp; inclusion-exclusion.
- Source states if gcd(k,l)!=1 then φ(x,a)=0 whenever some i<=a has p_i|l; otherwise (4.7) still valid; example φ(x,1;3,6)=floor((x+3)/6). [note: printed φ(x,a) lacks k,l; vanishing requires a shared divisor of k and l among sieving primes, not just p_i|l. Example uses noncanonical l=6 and is retained as printed.]
- Solve CRT: u p_i+v k=1, multiply by l => d=u l p_i mod kp_i solves n≡l mod k,n≡0 mod p_i.
[p. 137]
- Hence c_i=-d=-l p_i(p_i^(-1) mod k) mod kp_i; c_ij=-l p_i p_j((p_i p_j)^(-1) mod k) mod kp_i p_j.
- φ(x,a;k,l)=φ(floor(x),a;k,l); generally φ(x-x/p,a;k,l)!=φ(floor(x)-floor(x/p),a;k,l).
- Example φ(x,4;10,3)=floor((x+7)/10)-floor((x+c_2)/30)-floor((x+c_4)/70)+floor((x+c_24)/210), c_2≡-3=27,c_4≡-63=7,c_24≡-63=147. For x=100, 10-4-1+1=6. Candidates in progression {3,13,23,33,43,53,63,73,83,93,103,113,123,133,143,153,163,173,183,193,203,213,...}; sieve out multiples of 3 or 7.
- Source prints φ(100,1;10,9)=#{9,19,...}=floor((x+1)/10) and φ(x,3;0,6)=#{6,12,18,24,30,...}=floor(x/6)-floor(x/30). [note: x free in first formula despite x=100; second has modulus 0 and conflicts with defined φ, retained as printed.]

[p. 137–139] Properties of residue-class sieve.
- [2]: φ(4 p_2...p_a q+r,a;4,l)=qφ(p_2...p_a)+φ(r,a;4,l); φ(6 p_3...p_a q+r,a;6,l)=qφ(p_3...p_a)+φ(r,a;6,l).
- In general floor(x)=lcm(k,prod_(p<=p_a)p)q+r => φ(x,a;k,l)=qφ(lcm(k,prod_(p<=p_a)p)/k)+φ(r,a;k,l) (Euler totient on right).
[p. 138]
- Write m_a=lcm(k,prod_(p<=p_a)p), z=m_a/k. Euler product φ(z)=z prod_(p_i|z)(1-1/p_i)=z prod_(p_i<=p_a,gcd(p_i,k)=1)(1-1/p_i). Use (4.7) at q m_a+r; each floor gains integral qz/d for squarefree product d of primes <=p_a coprime to k. Sum gains qz-sum qz/p_i+sum qz/(p_i p_j)-...=qφ(z).
[note: periodic formula proved using (4.7) under gcd(k,l)=1, though source does not repeat this condition in statement.]
- If p_a∤k: φ(x,a;k,l)=φ(x,a-1;k,l)-φ(x/p_a,a-1;k,l p_a^(-1)).
- If p_a|k and p_a|l: source prints φ(x,a;k,l)=φ(x,a-1;k,l)-φ(x/p_a,a-1;k/p_a,l p_a^(-1)).
- If p_a|k and p_a∤l: φ(x,a;k,l)=φ(x,a-1;k,l).
[p. 139]
- Proof: difference of consecutive sieve counts counts n=p_a m<=x with m having no factor p_i, i<a, and p_a m≡l mod k. When gcd(p_a,k)=1, invert p_a. When p_a|k, no solutions if p_a∤l; otherwise m≡l/p_a mod k/p_a. [note: this quotient agrees with intended second case but not notation l p_a^(-1) in printed formula.]

[p. 139–146] §4.2.6 Applications, numerical examples.
- Meissel cutoff for all x=2000 examples: a=c=π(2000^(1/3))=5, b=π(sqrt(2000))=14, p_a=11. Use Theorem 4.3 with P_m=0 for m>=3.
- Mod 3, l=1,2: π(x;3,l)=π(p_a;3,l)+φ(x,a;3,l)-δ(l)-P_2(x,a;3,l).
- φ(2000,5;3,1)=φ(2000,4;3,1)-φ(2000/11,5;3,2)
=9φ(210/3)+φ(110,4;3,1)-φ(181,4;3,2)
=216+φ_(3,1)(110,3)-φ_(3,1)(110/7,3)-(φ_(3,2)(181,3)-φ_(3,2)(181/7,3))
=216+16-3-(24-3)=208.
[note: first subtraction prints a=5 instead of 4, subsequent line uses 4.]
- φ(2000,5;3,2)=208; π(11;3,1)=1, π(11;3,2)=3.
[p. 140–141]
- Product residue 1: pairs (1,1),(2,2). Smaller prime p≡1 gives S_1=16-1+12-2+7-3+6-4+6-5=32 for p=13,19,31,37,43; p≡2 gives S_2=16-3+12-4+10-5+8-6=28 for p=17,23,29,41. P_2=60 => π(2000;3,1)=1+208-1-60=148.
- Product residue 2: pairs (1,2),(2,1); nine pairs of counts are in Computations. Source reports sums 93 and 39 but P_2=57; π(2000;3,2)=3+208-0-57=154. [note: first column's individual entries sum to 96, not printed 93; 96-39=57.] π(2000)=π(2000;3,1)+π(2000;3,2)+#{3}.
- Mod 4: π(11;4,1)=1,π(11;4,3)=3; φ(2000,5;4,1)=φ(2000,4;4,1)-φ(2000/11,5;4,3) (11^(-1)≡3 mod 4)
=4φ(210)+φ(320,4;3,1)-φ(181,4;4,3)
=192+φ_(4,1)(320,3)-φ_(4,3)(320/7,3)-(φ_(4,3)(181,3)-φ_(4,1)(181/7,3))=208.
[note: source prints a=5 in first subtraction, k=3 in φ(320,4;3,1), and labels final result φ(2000,5;3,1); other lines give modulus 4.]
- φ(2000,5;4,3)=208. Product residues 1 and 3 use (4.4),(4.5). Nine pairs each in Computations. P_2(2000,5;4,1)=94-33=61; P_2(2000,5;4,3)=95-39=56. Thus π(2000;4,1)=1+208-1-61=147 and π(2000;4,3)=3+208-0-56=155.
[p. 142]
- Gaussian primes in disk: classes associates of 1+i; associates ±p,±ip for p≡3 mod 4; ±a±ib and swapped coordinates for a^2+b^2=p≡1 mod 4. For R>=sqrt(2), N(R)=4+4π(R;4,3)+8π(R^2;4,1).
- Example N(sqrt(2000))=4+4*7+8*147=1208.
[p. 143]
- Primary irreducibles in Z[i] congruent 1 mod (2+2i)^3 as printed, i.e. 1 or 3+2i mod 4; equivalently r+is primary iff s even and r+s≡1 mod 4. Exactly one of four associates in second/third classes primary. Count [8π(R^2;4,1)+4π(R;4,3)]/4, gives 301 for R=sqrt(2000).
[note: modulus (2+2i)^3 is printed, whereas equivalence to two residues mod 4 is consistent with (1+i)^3; source not repaired.]
- Δ(x)=π(x;4,3)-π(x;4,1), x=26861: π(sqrt(x))=38, π(x^(1/3))=10. φ(x,10;4,1)=2131,φ(x,10;4,3)=2119, P_2(x,10;4,1)=661,P_2(x,10;4,3)=652. π(29;4,1)=4,π(29;4,3)=5. Hence π(x;4,1)=4+2131-1-661=1473,π(x;4,3)=5+2119-0-652=1472; Δ(26861)=-1. Source states first x with Δ(x)<0.
- Mod 6, l=1,5: same Theorem 4.3 formula with P_2 only. π(11;6,1)=1,π(11;6,5)=2; by (4.7) φ(2000,5;6,1)=φ(2000,5;6,5)=208.
[p. 144]
- For product residue 1, pairs (1,1),(5,5) give P_2=89-29=60; for residue 5, pairs (1,5),(5,1) give P_2=91-34=57 (individual counts below). π(2000;6,1)=1+208-1-60=148,π(2000;6,5)=2+208-0-57=153. Ordinary count adds #{2,3}.
[p. 145–146]
- Mod 10, l=1,9: π(11;10,1)=1,π(11;10,9)=0, φ(2000,5;10,1)=φ(2000,5;10,9)=104 by (4.7).
- Product residue 1: pairs (1,1),(3,7),(7,3),(9,9), P_2=46-15=31. Product residue 9: pairs (1,9),(3,3),(7,7),(9,1), P_2=46-15=31. Thus π(2000;10,1)=π(2000;10,9)=73.

[p. 146] §4.2.7 Complexity of prime counting. The source's time/storage table is retained in Computations. Latest actual calculations cited [1] use Meissel–Lehmer; last Lagarias–Odlyzko method described as theoretical, not implemented at thesis date.
[p. 147] Chapter 4 bibliography; used references in Cites.
[p. 148] Conclusion, unnumbered question on p(n;k,l) retained in Results. No proof proposed there.

## Computations

[p. 13,20,23–26] [5] verifies the first 1500000001 zeros (p.13 says 1500000000) are on the critical line; improvement over 3502500 zeros used in [14]. Maple program using Proposition 1.6 and verified A, run with Médicis group machines, reproduces old bounds and computes new ones; Pari checks b=50 row. Direct sum of reciprocal zero moduli at D=158.84998 in [14]. Table 1.2 derived from Brent's Li-π extrema through 10^11 via (1.25); computer extends Theorem 1.3 to 10544111. Direct computer check through 1.04*10^7 for Theorem 1.4. No runtime reported on these pages.

[p. 54] Table 1.1, supporting data for Theorem 1.2 (transcribed ahead of contiguous coverage; Appendix A and the surrounding sections are not yet digested). Each row gives b,m,δ,ε for |ψ(x)-x|<=εx when x>=exp(b).

| b | m | δ | ε |
|---:|---:|---:|---:|
|18.42|2|0.000240625|0.001186414|
|19|2|0.000184375|0.000941647206|
|20|2|0.000128125|0.0006302|
|21|2|0.0000775|0.000419768506|
|22|2|0.000049375|0.000278652|
|23|2|13/400000|0.0001843645|
|24|2|17/800000|0.000121611962|
|25|2|0.0000128125|0.00007998895869|
|30|3|0.94375*10^(-6)|0.9778040657*10^(-5)|
|50|18|0.947265625*10^(-8)|0.9049928595*10^(-7)|
|100|18|0.9305664063*10^(-8)|0.8842626429*10^(-7)|
|200|17|0.95078125*10^(-8)|0.8561316979*10^(-7)|
|400|16|0.9411132813*10^(-8)|0.8000089705*10^(-7)|
|600|15|0.9296875*10^(-8)|0.7442047763*10^(-7)|
|1000|13|0.905078125*10^(-8)|0.6337118668*10^(-7)|
|1300|11|0.919140625*10^(-8)|0.5518819789*10^(-7)|
|1500|10|0.905078125*10^(-8)|0.4980115883*10^(-7)|
|1800|9|0.83828125*10^(-8)|0.41913371*10^(-7)|
|2000|8|0.8171875*10^(-8)|0.3674711889*10^(-7)|
|2300|6|0.83125*10^(-8)|0.2917036*10^(-7)|
|2500|5|0.8171875*10^(-8)|0.243946*10^(-7)|
|2750|4|0.746875*10^(-8)|0.18769435073*10^(-7)|
|3000|3|0.690625*10^(-8)|0.137602*10^(-7)|
|3500|2|0.409375*10^(-8)|0.61653*10^(-8)|
|4000|2|0.1562500000*10^(-8)|0.2405714403*10^(-8)|

[p. 55] Table 1.2, bounds on θ(x) at given x (supporting data for Theorem 1.3, transcribed ahead of contiguous coverage).

| x | lower | upper |
|---:|---:|---:|
|1000|947.8|966.3|
|10000|9872.4|9930.1|
|10^5|99624.9|99779.3|
|200000|199445.0|199629.8|
|500000|499216.3|499468.0|
|10^6|998357.3|998668.6|
|2000000|1998421.0|1998812.1|
|5000000|4998331.1|4998889.9|
|10^7|9994872.2|9995589.7|
|20000000|19995425.3|19996352.2|
|50000000|49993085.2|49994491.2|
|10^8|99986933.8|99988722.5|
|200000000|199981158.2|199983578.4|
|500000000|499982199.5|499985664.2|
|10^9|999966797.9|999971596.9|
|2000000000|1999938007.6|1999944598.4|
|5000000000|4999901997.2|4999911609.0|
|10^10|9999933799.8|9999946821.9|
|20000000000|19999813136.0|19999831825.3|
|50000000000|49999714959.0|49999744514.5|
|80000000000|79999702170.2|79999737244.0|
|10^11|99999720459.8|99999757299.3|

[p. 30–34] Computed β tables (Propositions 1.8–1.9) for c=0.007; see proof blocks for exact rows. Table check θ(10^11)>=f_2.0548(4118054814) for Corollary 1.2; Theorem 1.6 checks successive ε intervals (individual intervals not given), Theorem 1.7 direct machine finish (range not specified), Theorem 1.8 uses Brent maxima and Riesel Table 3 (seven rows retained in proof), direct Pari/gp k=39017..170367. No runtimes reported.

[p. 36–42] Proposition 1.10 directly checks k=463..20000; Theorem 1.10 checks k=1..284 for initial lower bound (valid for k>=110), evaluates p_61000=760267, checks k=1..1230 for upper coefficient β_0=1.276103273 (p_258=1627 determines coefficient); uses Brent table of Li-π extrema. Computes π(1.04*10^7)=689382 and θ(1.04*10^7)=10395445.63690637..., checks J(10^11;0.2)<M(10^11;2.51); small-value checks establish cutoffs 355991, 32299, 5393 (through 1.04*10^7), 60184 (through 10^6), 599. No timings stated.

[p. 44] Evaluation of int_2^101 |θ(t)-t|/(t log^2 t)dt≈3.44088426; [1] small-range max 10; Maple graph comparisons give cutoffs 59 (2K) and 41 (0.44).

[p. 45–49] §1.8: Maple loops for Proposition 1.11 (b=1..19, a increments from 2, max cutoff 10; check 2<=a<=10), Proposition 1.12 (b=1..18, max cutoff 17; machine check a<=16). For unnumbered upper bound, compute S(a) for a=2..353 and aS(a)<=10^6; finite check using first million primes yields ranges stated in proof. Small-value study suggests k=33 for shifted index. Improved two-sided shifted bound uses bisection for each a=2..230 and finite check; no individual cutoffs or runtimes reported.

[p. 51–54] §1.9: exact sum of step-function areas int_2^599 π(t)dt=35995, C≈-47.1. Mandl's conjecture checked for 9<=n<=109; Lemma 1.7 induction base k_0=10^6, direct verification extends to k>=305494; Proposition 1.14 direct check through 305494. Tables 1.1 (p.54) and 1.2 (p.55) transcribed above.

[p. 62–70] Chapter 2: direct check 2p_k<=p_(2k-1) for k=3..20. For Theorem 2.4, small-index range 2<=l<=39017,l<=k<=109l can be checked with primes through 8*10^7; source instead uses Maple endpoint checks h_1(39017,l),h_1(109l,l),h_2(415,l),h_2(39017,l)>0 for l=415..39017 and direct checks in remaining ranges. Small-value verification for Theorem 2.5. Maple graph of g(exp(3.1/log(1+γ))) for γ∈(0,1] supports Proposition 2.3. Proposition 2.4 lists selected prime-gap inequalities using previously verified (2.1) for special offsets. No measured runtimes or full input/output files reported.

[p. 73–74] In Theorem 2.6 x_0≈0.4*10^11 solves 109=(7/5)log x_0 loglog x_0. Numerical lower-bound check uses g=log x loglog x/(c-d); source does not supply code or detailed verification. Definition 2.4: ρ*(x) exactly calculated for x<=146, never >π(x) in that range.

[p. 80–81] Greedy residue elimination gave size 1364 at length 11763, not super-dense (π=1409). Improved symmetric interval sieve x=11764,N=3, cutoff ≈225, 1456 initial survivors; remove least populated class per prime 225<p<=1456 (last if tied) => 1415 offsets, length 11763. Vehka earlier 1412 at same length. No runtimes or full tuples supplied.

[p. 83–85] Hardy–Littlewood count comparison at x=10^8:
| K | counted | calculated |
|---|---:|---:|
| (0,2) | 440312 | 440368 |
| (0,2,6,8) | 4768 | 4734 |
CRT shift search for size-1415 tuple used all primes up to M=380; target at least 1410 survivors. No positive result, search range or runtime reported. Dense prime cluster search by Riesel (1969–70) and Säfholm–Betsis (1982) gives exact offsets in proof section. Conjectural count 187823.7 x/log^15 x, reaches 1 near 3.3*10^19.

[p. 90] Ramaré–Rumely [3] zero-free-region examples: k=1,H=545000000,C_1=38.31; k=3,H=10000,C_1=20.92; k=420,H=2500,C_1=56.59. Verified GRH heights H=10000 for k<=13; H=2500 for the three sets in Lemma 3.2. These are cited computations, not a new verification in this thesis section.
[p. 99–102] §3.2 bounds constants analytically and gives numerical comparisons 18.2, 0.1843, approx. 0.002, 3.24885, 0.0653, 7.1521*10^(-20); no new zero enumeration, runtime, or computational code supplied here.

[p. 109–113] The m=2 method uses explicit constants ν_0>0.746, G_0G_1<8.995, δ<=2sqrt(3)/H, G_2 bound with 3.006, K<1.75126, coefficient 2.79461, two boundary contributions 0.0933 and 0.0943 (sum bounded by 0.2), remaining coefficient 0.64286*10^(-190). Numerical inequalities transcribed and apparent problems noted in proof; no code or runtime reported.

[p. 114–115] k=3: H=10000, C_1(3)=20.92, X_0≈8.76,X_1≈4.5,X_2≈4.99,X_3≈1.22. Additional numerical calculations credited to Ramaré:
| log x lower limit | c for relative θ error | m | δ |
|---:|---:|---:|---:|
|400|0.0008464421|3|0.00042325|
|500|0.0006048271|3|0.00030250|
|600|0.0004190635|2|0.00027950|
Earlier [3] values 0.001310,0.001813,0.001951,0.002238 used in intervals as in proof; 2.072sqrt(x) bound to 10^10. No runtime reported.

[p. 117] For full-GRH estimate, source reports upper constant 0.0777763 at k=45log x for x>=10^10 and maximum 0.1094 for 1<=k<=432 using exact φ(k). Method: evaluate the explicit majorant in proof. Detailed computation files and runtimes not supplied.

[p. 122–125] Numerical initial values θ and π at 10^5, M≈10381055.54, K≈470, KK≈462; five Maple interval checks for preliminary lower bound, finite prime-endpoint tests for upper and lower bounds below 6*10^5, final check through 10^5 for improved lower bound. Exact reported cutoffs and values retained in proof; no runtime or program supplied.

[p. 127–128,135–137] Legendre example x=100 gives π(100;4,1)=11; sieve count examples with x=30,a=2,k=4,l=1 (6), and x=100,a=4,k=10,l=3 (6); computations preserved in proof.

[p. 140–146] Semiprime count tables for x=2000, a=5. Each column gives (π(2000/p;k,s),π(p-1;k,s)) with s determined by product residue l. For mod 3,l=1 the entries are split by class in source; they are interleaved by p here, with identical values. All entries as printed.

| p | k=3,l=1 | k=3,l=2 | k=4,l=1 | k=4,l=3 | k=6,l=1 | k=6,l=5 | k=10,l=1 | k=10,l=9 |
|---:|---|---|---|---|---|---|---|---|
|13|(16,1)|(19,3)|(16,1)|(19,3)|(16,1)|(18,2)|(9,1)|(9,1)|
|17|(16,3)|(13,2)|(14,2)|(15,3)|(15,2)|(13,2)|(9,2)|(7,1)|
|19|(12,2)|(14,4)|(14,3)|(12,3)|(12,2)|(13,3)|(5,0)|(6,1)|
|23|(12,4)|(10,3)|(13,4)|(9,3)|(11,3)|(10,3)|(5,2)|(7,2)|
|29|(10,5)|(8,3)|(8,3)|(10,5)|(9,4)|(8,3)|(3,1)|(4,1)|
|31|(7,3)|(10,6)|(9,5)|(8,4)|(7,3)|(9,5)|(4,1)|(3,2)|
|37|(6,4)|(9,6)|(7,4)|(8,6)|(6,4)|(8,5)|(5,3)|(4,2)|
|41|(8,6)|(6,5)|(6,5)|(8,6)|(7,5)|(6,5)|(3,2)|(2,2)|
|43|(6,5)|(7,7)|(7,6)|(6,6)|(6,5)|(6,6)|(3,3)|(4,3)|
|printed totals| S_1=32,S_2=28|(93,39)|(94,33)|(95,39)|(89,29)|(91,34)|(46,15)|(46,15)|
|P_2|60|57|61|56|60|57|31|31|
|π(2000;k,l)|148|154|147|155|148|153|73|73|

[note: mod 3,l=2 printed first total 93 is inconsistent with individual entries and P_2=57; entries sum to 96. Table not recomputed to replace the printed total.]

[p. 142–143] Gaussian prime count N(sqrt(2000))=1208; primary count=301. At x=26861, first negative Δ reported: counts 1473 in class 1 and 1472 in class 3, see proof for sieve and P_2 counts.

[p. 146] Theoretical complexities as printed, ε positive in asymptotic notation:
| Method | Time | Storage |
|---|---|---|
| Legendre | O(x) | O(sqrt(x)) |
| Meissel | O(x/log^3 x) | O(x^(1/2)/log x) |
| Lehmer | O(x/log^4 x) | O(x^(1/3)/log x) |
| Mapes | O(x^0.7) | O(x^(1-ε)) |
| Lagarias–Miller–Odlyzko | O(x^(2/3+ε)) | O(x^(1/3+ε)) |
| Lagarias–Odlyzko | O(x^(3/5+ε)) | O(x^ε) |

[p. 149–152] Appendix A — calculation of ε in Table 1.1. Maple V.2, Rosser2.map, v1.0, 06/09/1996. Algorithm digest; program not executed here.
- zeroDiff(dW1,δ): set precision=10^(-1), F1(δ)=dW1. Starting k=1, increment k while F1(10^(-k))>0. Bracket m1=10^(-k),M1=10^(-k+1), requiring F1(m1)<=0<F1(M1). Bisection s=(m1+M1)/2 until |F1(s)|<=precision; if F1(s)>=0 set M1=s, else m1=s. Report function-type error if initial sign test fails.
- mini_m(eps,dWr,b1,δ): initialize min1=10,δ1=1,min_m=0; for m=2..20 solve derivative dWr(b1,m,δ)=0 by zeroDiff, evaluate eps(b1,m,s), keep best [b1,m,s,eps]. Source comment asks why not m=0 and 1.
- Digits=40, C1=38.31, R=9.645908801. F(T)=(T/(2π))log(T/(2π))-T/(2π)+7/8; Rt(T)=0.137log T+0.443loglog T+1.588. K(n,z,x)=(1/2)int_x^inf t^(n-1)exp(-z(t+1/t)/2)dt.
- Rm(m,δ)=((1+δ)^(m+1)+1)^m; T1=(1/δ)(2Rm/(2+mδ))^(1/m); x=exp(b), X=sqrt(log x/R), z=2X sqrt(m); phi(m,y)=y^(-m-1)exp(-X^2/log(y/C1)).
- A=545439823.215; alternate commented A=1894438.51224. Ap=(2m/z)log(A/C1), Y=max(A,C1 exp(sqrt(b/((m+1)R)))).
- Omega2=0.159155 Rm z/(2m^2 C1^m)[z K(2,z,Ap)+2m log(C1/(2π)) K(1,z,Ap)]+Rm[2Rt(Y)phi(m,Y)-Rt(A)phi(m,A)].
- Omega1=(2+mδ)/(4π)[(log(T1/(2π))+1/m)^2+0.038207+1/m^2-2.82m/((m+1)T1)].
- eps=Omega1 exp(-b/2)+Omega2 δ^(-m)+mδ/2+exp(-b)log(2π); dWr=∂eps/∂δ; for b in B=[50] (commented alternative [23,50,100,1000]), output minimizing row.
- Example for A=545439823.215: b=18.42,m=2,δ=0.0002406250000,eps=0.001186413731.
[note: program uses C1=38.31 rather than 17 in Chapter 1 Proposition 1.6; this is a source difference, not normalized.]
[omitted: verbatim Maple listing, local declarations, display/quiet and exit commands, pp.150–152; algorithm, formulas, precision, bounds and example retained.]

[p. 153–154] Appendix B — super-dense admissible tuple. Maple V.2, v1.0, 07/02/1995, title rho(11763)>=1415.
- Initialize set L={±p: prime 225<p<=5882}∪{-1,1}, via nextprime(225). cherche_classe_min(L,p): histogram Classes[0..p-1] initially zero; increment for each L[i] mod p. Scan 0..p-1, use <= to replace current minimum (initial p-1), giving last minimizing class c and its count.
- eliminer(L,j,p): remove every element ≡j mod p. Start p=nextprime(225); while p<=|L|, find minimum class, remove it if nonempty, advance to next prime. Stop when p>|L|, sort remaining offsets, print size and max-min+1. Chapter 2 result 1415,11763; no runtime in appendix.
[omitted: verbatim Maple listing, pp.153–154; all substantive loops, tie rule, initial set and stopping criterion retained.]

[p. 155–158] Appendix C — find a shift realizing an admissible tuple. Maple V.2, k_uple3.map, v1.0, 31/05/1995.
- test_p(K,p): success iff isprime(p+K[i]) for all i; short circuit at failure.
- appartient(elem,ens,p): success iff some ens[i]+elem≡0 mod p. verifier(z,K,B1,B2): starting p=nextprime(B1), continue while p<=B2, previous tests succeed and z<p; test not appartient(z,K,p). [note: condition z<p is as printed; not used in trouve_p below.]
- congruences_mod_p(K,p): list c=0..p-1 for which not appartient(c,K,p).
- trouve_p(K,Borne,nbre_essais): p=2, produit=2, Z=congruences_mod_p(K,2). While p<=Borne, advance to nextprime(p); check test_p(K,p-K[1]) (return shift immediately if true); form C=congruences_mod_p(K,p); new list R=CRT(C[j],Z[i];p,produit) for all i,j; produit*=p; Z=R. [note: loop tests old p before advancing, so incorporates one prime beyond Borne.]
- Sort Z. For essai=0..nbre_essais, test n=Z[i]+essai*produit for i=1..|Z| until test_p succeeds. Return n or “Premier non trouve”.
- Examples: test_p([0,2,12,14,20],17)=true. trouve_p([0,4,6,10,12,16],3,1)=7; ([0,2,12,14,20],3,1)=17; ([0,2,6,8],3,1)=5; ([0,2,6,8],2,1)=5.
- ([0,2,12,14,20,24,30,32,38],10,1000)=130619.
- ([0,2,12,14,20,24,30,32,38,42],20,10000)=3511374299; bytes used=877459204, alloc=7011068,time=1898.42.
- ([0,2,12,14,20,24,30,32,38,42,54],20,10000)=400622731109; bytes used=61731105076, alloc=5438492,time=179229.86. (Time and alloc units not specified in listing.)
- cherche_k_uple_max(L,p): retain offsets i with isprime(p+i); sort; return [size,last-first+1] or [0,0]. test_k_uple_super_dense(K,p): size>=2 and ithprime(size)>length.
- Recherche_k_uple_super_dense(K,liste_entiers,modulo,Nbre_essais): for essai=0..Nbre_essais and every residue in list, n=residue+essai*modulo; print n iff test_k_uple_super_dense succeeds.
- Recherche_n_fois_k_uple(K,liste_entiers,modulo,Nbre_fois): start essai=fois=0; while fois<Nbre_fois, test every residue at this block, print each success, increment fois; increment essai. [note: may print more than requested if final block contains additional successes.]
[omitted: verbatim Maple listing, pp.155–158; substantive functions, search bounds, conditions, reported resource use and examples retained.]

[p. 159–164] Appendix D — calculation of C1(χ) and error estimates. Maple V.2, RAMARE.MAP (01/08/1996), v1.0 (07/01/1997). R=9.645908801,C2=0.9185,C3=5.512.
- De(k,σ) computes a prime-factor sum. Dp(p,σ): a0=11.1859355312082048, χ(σ)=(1+(4/5)sqrt(σ-1))/sqrt(5); c(p,σ,σ1)=1/(p^σ-1)-χ(σ)/(p^σ1-1).
- σ1 found by fsolve(sqrt(x(x-1))+sqrt(σ(σ-1))=1) for x in [(1+sqrt(2))/2,(1+sqrt(5))/2]. Dp=5.99c for p=2,5.467c for p=3,a0c otherwise. If k prime, De=Dp(k,σ)log k; else loop over primes p<=sqrt(k) dividing k and sum Dp(p,σ)log p. [note: composite k may have prime factors >sqrt(k), omitted by this loop as printed.]
- C1(k,H): C=4.171838431,α=0.647213592,w=1.705118356,x=sqrt(w)-1,Δ=1/(x R log(kH/C)),Db=De(k,1+Δ),
E=1.08699+1.40018sqrt(Δ)+1.86576Δ+2.32244Δ^(3/2),
S=-1/(1+Δ)+(1+(4/5)sqrt(Δ))*sqrt(1-(8/5)sqrt(Δ^2+Δ)+(4/5)(Δ^2+Δ))/(1-sqrt(Δ^2+Δ))^2,
Gb=E-wS+Db/a0.
- Return C exp((1/R)(α/(x sqrt(Δ))+Gb/x^2)/(1+(α/sqrt(w))sqrt(Δ)+Δ Gb/(x sqrt(w)))).
- K(n,z,x) as Appendix A. At(k,m,H,x0,CK): Zm=2sqrt(m log(x0)/R), Zm1=2sqrt((m+1)log(x0)/R), Um=sqrt(Rm/log(x0))log(kH/CK), Um1=sqrt(R(m+1)/log(x0))log(kH/CK); evaluate formula of Lemma 3.9 with C_1(k)=CK (Rm here means R*m, not R_m(δ)).
- Bt(k,m,H,x0,CK)=2H^(-m-1) exp(-log(x0)/(R log(kH/CK)))(C2 log(kH)+C3).
- Ct(k,m,H)=(log(kH/(2π))+1/m)/(πmH^m); Dt(k,m,H)=(2C2 log(kH)+2C3+C2/(m+1))/H^(m+1); Et(k,H)=log^2 H/(2π)+(log(k/(2π))/π)log H+C2+2[log(k/(2πe))/π+C2 log k+C3].
- Rt(k,x)=φ(k)/x*((f(k)+0.5)log x+4log k+13.4); code f(k) loops primes p<=sqrt(k) dividing k, adding 1/(p-1). [note: differs from f(k) over all prime divisors in Theorem 3.2, also fails for prime k.]
- A(m,δ)=δ^(-m)sum_(j=0..m)binom(m,j)(1+jδ)^(m+1); nb_div(n)=tau(n).
- eps(x0,k,m,δ,H): CK=C1(k,H); return (1/2)[1+(1+δ)^(m+1)]^m δ^(-m) [At+Bt+(Ct+Dt)/sqrt(x0)]φ(k)+(1+mδ/2)Et φ(k)/sqrt(x0)+mδ/2+Rt(k,x0).
- fct(k,m,x0,δ): H=545439823.215 for k=1; 10000 for k<=13 otherwise; 2500 for k<=72, or composite k<=112, or k in {116,117,120,121,124,125,128,132,140,143,144,156,163,169,180,216,243,256,360,420,432}; otherwise print H not found. CK=C1(k,H); return (1/2)A(m,δ)[At+Bt+(Ct+Dt)/sqrt(x0)]+(1+mδ/2)Et/sqrt(x0).
- zeroDiffV: bracket δ by consecutive powers 10^(-k) as Appendix A, bisection precision 10^(-2) on absolute derivative value.
- eps3(k,x0): initialize minimum=1,m1=0,δ1=0. For m=2..20 set V=mδ/2+Rt(k,x0)+fct(1,m,x0,δ)+fct(3,m,x0,δ); derivative dV; δ2=zeroDiffV(dV,δ); evaluate mini=V(δ2); keep best [mini,m,δ2], reset symbolic δ each iteration.
- Examples: C1(1,545000000)=38.32392130; C1(420,2500)=56.60860707; eps(10^10,16,6,0.003)=0.01291514142 (printed four-argument example omits H required by definition). eps3(3,10^100)=[0.001322532012,5,7/16000].
[omitted: verbatim Maple listing, pp.159–164; formulas, constants, procedure logic, search sets and examples retained.]

[p. 165–167] Appendix E — calculation of φ(x,a;k,l). Maple V.2, file PHI, v1.2 (07/03/1997).
- chinois(u1,m1,u2,m2): c=chrem([u1,u2],[m1,m2]), prod=m1*m2; return prod-c if c>0 else (-c) mod prod.
- PHI14(x,a): enumerate integer bitmasks 0..2^(a-1)-1 for subsets β of prime indices 2..a. Decode by successive mod 2 and integer quotient by 2, starting counter at 2. prod=prod_(i∈β)p_i, ck=chinois(1,4,0,prod) if prod!=1 else 3. Sum (-1)^|β| trunc((x+ck)/(4prod)), return T. Example PHI14(30,2)=6.
- PHI34(x,a): same subset loop and product, ck=chinois(3,4,0,prod) or 1 for empty subset.
- PHI(x,a): bitmask 0..2^a-1, counter starts 1; product of p_i over subset; sum (-1)^|β| trunc(x/prod).
- PHIK(x,a,k,l): list P of p_n for n=1..a with gcd(k,p_n)=1; enumerate masks n=0..2^|P|-1, start sign=1,prod=1,counter=1; for each set bit reverse sign and multiply corresponding P[counter], advance by integer quotient. ck=chinois(l,k,0,prod) if prod!=1 else (-l) mod k; sum sign*trunc((x+ck)/(kprod)), return T.
[note: as in (4.7), PHIK omits all primes dividing k; for noncoprime k,l a separate vanishing test is needed but not in printed program.]
[omitted: verbatim Maple listing, pp.165–167; inclusion-exclusion enumeration, signs, CRT method, empty cases and example retained. No measured time or storage reported.]

## Remarks

[p. 10,13,20,23–26] Better verified zero height leads to substantial gains for medium x up to exp(4000); the old bound in Proposition 1.7(vi) is almost optimal by the calculations. The author identifies direct θ computation up to 10^11 as an alternative to bounding from the Li-π extrema. Hardy–Littlewood conjecture remains open in the introduction, subject to discussion in Chapter 2.
[p. 29–31] Rosser–Schoenfeld ε(x) bounds appear insufficient on (exp(598),exp(1800)) for Theorem 1.5. First θ(p_k) lower-bound method requires a large initial θ value; second avoids it. In Proposition 1.9 β tends to 2+c as k_0 tends to infinity.
[p. 36] Theorem 1.9 improves Rosser–Schoenfeld for x>=3*10^39.
[p. 42–44] Explicit π-Li bound motivated by De Koninck's question; source retains a weaker 0.44 coefficient for x>=41.

[p. 48–49] Upper bound p_(ab)<=a p_b+b p_a does not hold for all positive a,b. Source explores optimal shifts: coefficient a cannot be decreased by 1 uniformly; replacing p_b by p_(b-1) works eventually for fixed a>=16 according to source but fails at small indices. Small-range experiment suggests k=33 for p_(ab-k), not established globally. Shifted inequality p_(ab+2)<=a p_(b+1)+b p_(a+1) is reported valid for all positive a,b.
[p. 50–54] Mandl's conjecture proved as Theorem 1.14; Robin's proposed lower bound for mean is Proposition 1.14.
[p. 59–70] Chapter 2 treats Hardy–Littlewood subadditivity as conjectural globally despite finite checks and ray/region theorems; prime k-tuples conjecture is incompatible with it (cited [2,6]). A stronger almost-all-pairs result deferred to Theorem 2.6. Proposition 2.4 reduces checks to one less than prime indices and yields selected lower bounds on prime gaps.

[p. 70–74] First-order π bounds do not improve earlier subadditivity result; second-order bounds extend allowed ratio to (7/5)log x loglog x and motivate almost-all-pairs result. Theorem 2.6 and Proposition 2.5 do not settle the global conjecture.
[p. 75–85] ρ*(x)>π(x) eventually (Theorem 2.7) and explicit size-1415 tuple of length 11763. Admissibility is not actual realization; finding a shift with >=1410 primes for this tuple would refute Hardy–Littlewood subadditivity. Both conjectures cannot be true together; no counterexample obtained in this thesis section. Riesel full 15-prime repetition not found in cited searches.

[p. 89–102] Aim is an explicit rapidly decreasing relative error ε(x) for arithmetic progressions, rather than a fixed constant; truncated GRH and a zero-free region suffice for the proposed method. Lemma 3.3 weakens the truncated GRH hypothesis used by [3] to GRH(k,1), to permit T>H. Theorem 3.4 treats m=1; §3.3 will use m=2, with applications to k=3 and full GRH in §§3.4–3.5.

[p. 103–113] Theorem 3.5 supplies an error decaying faster than every power of 1/log x, with m=2 chosen to minimize m/sqrt(m-1). Truncated GRH is a hypothesis; use only for verified k,H or explicitly condition on GRH(k,H).
[p. 115] Using only prior results [2,3], author reports |θ(x;3,l)-x/2|<0.393x/log x for x>=1 (as printed; expression singular at x=1), compared with 0.262 in Theorem 3.6.
[p. 117–118] Under full GRH the k=1 estimate is twice as weak as the cited RH estimate; low zero contributions and stronger k=1 zero counting identified as opportunities for improvement.

[p. 121–125] Summing the two lower bounds in Theorem 4.1 recovers x/log x<π(x) for x>=151. The author notes that a constant relative θ bound does not suffice for the sharper lower π bound, motivating use of Theorem 3.6.

[p. 134–146] φ is the expensive part of the combinatorial count. Recursion, periodicity and reflection permit smaller arguments; generalized residue-class method uses inclusion-exclusion and CRT. Last listed theoretical prime-counting method had not been implemented as of thesis. Author anticipates joint article with M. Deléglise.
[p. 148] Conclusion: explicit nth-prime and prime-count estimates extend more terms of asymptotic expansions via improved computation, building on Rosser–Schoenfeld; no counterexample found to Hardy–Littlewood subadditivity despite proposed super-dense tuple (estimated first occurrence near limits of contemporary machine representation). Closed-form ε for progressions avoids numerical evaluation of complicated integrals for large x. Open question on p(n;k,l) in Results.
[p. 149–167] Appendix programs A–E digested under Computations, preserving mathematical algorithms and reported outputs, with verbatim listings explicitly omitted. Appendix index p.149 introduces the five programs. [p. 168–172] Global bibliography excluded as required by protocol; argument-specific references retained under Cites. [p. 173] French/English abstracts restate chapter results, excluded per protocol.

[note: continuation covers PDF pp.126–173: Chapter 4 §4.2, conclusion, all five computational appendices and final bibliography/abstract. The concurrent contribution covering pp.120–125 is retained; three intermediate displays on p.122 have been re-transcribed from the rendered page, retaining the printed c/c_0 mismatch and missing term. The whole paper has now been covered at digest level, with explicit omission marks for verbatim code and the previously recorded omissions. Apparent source inconsistencies retained and annotated. Coverage is complete, not independent mathematical validation: no automated comparison against literal Markdown, independent proof audit, or execution of the original Maple listings has been performed; status is draft, not checked.]

## Cites

[p. 56–57] Chapter 1 bibliography (numbers local to chapter).
[1] Brent 1975, 1976: table of Li(p_k)-k extrema through 10^11, used for (1.25).
[2] Cesaro 1895: asymptotic expansion of p_k.
[3] Cipolla 1902: asymptotic expansion of p_k.
[4] Ellison & Mendès France 1975: PNT equivalent to ψ=x+o(x), explicit formula Proposition 1.1.
[5] van de Lune, te Riele & Winter 1986: verified zeros of ζ on critical line; larger A.
[6] Massias & Robin 1996: explicit θ(p_k),p_k bounds listed in §1.1.
[7] Costa Pereira 1985: Proposition 1.7(ii).
[9] Robin 1983: (1.2).
[12] Rosser 1941: smoothing propositions 1.2,1.4,1.5; zero-count estimates.
[13] Rosser & Schoenfeld 1962: π estimates and Proposition 1.7(iii).
[14] Rosser & Schoenfeld 1975: zero-free region, four-region method, Lemmas 1.1–1.3 and Proposition 1.6.
[16] Schoenfeld 1976: prior ψ,θ bounds, Theorem 1.1, Proposition 1.7(iv)–(vi).

[p. 56–57] Additional uses in §§1.4–1.7 (same Chapter 1 bibliography).
[1] Brent 1975, 1976: Li-π extrema for Theorems 1.8, 1.10, 1.12.
[6] Massias & Robin 1996: previous bounds in Theorem 1.5, upper p_k bound with 0.9427 used in Theorems 1.5 and 1.8 (sign inconsistency noted above).
[8] Riesel 1985: Table 3 of π values in Theorem 1.8.
[9] Robin 1983: Lemma 3 p.375 and θ(p_k) bound p.376 in Theorem 1.5, Lemma 1 and Theorem 7 in Proposition 1.9.
[11] Rosser 1939: p_k>=k log k (Lemma 1.4).
[12] Rosser 1941: p_k and π bounds in Lemma 1.4.
[13] Rosser & Schoenfeld 1962: Theorem 16 p.72, comparisons of π with Li and Li-Li(sqrt(x)) in Theorem 1.10.
[14] Rosser & Schoenfeld 1975: earlier p_k lower bound cited in Theorem 1.5.
[16] Schoenfeld 1976: θ error constants and prime interval, max-gap bound p.355, RH error p.339, Thm 11; Theorems 1.5, 1.10–1.13 and Proposition 1.10.

[p. 56–57] Chapter 1: further uses in §§1.8–1.9.
[6] Massias & Robin 1996: proof method for lower bound on sum of primes in Lemma 1.7.
[9] Robin 1983: explicit p_k bounds α=1.0072629,β=0.9385 used in §1.8.
[13] Rosser & Schoenfeld 1962: p_k upper bound for k>=20 in Propositions 1.11–1.12.
[14] Rosser & Schoenfeld 1975: statement of Mandl's conjecture, p.243.

[p. 86–87] Chapter 2 bibliography (numbers local to Chapter 2; only references used through §2.1.4).
[1] Ehrhart 1988: direct proof related to Corollary 2.2.
[2] Hensley & Richards 1974: prime-rich admissible tuples; incompatibility of conjectures.
[3] Karanikolov 1971: π((1+ε)x)<(1+ε)π(x) in stated range.
[4] Landau 1901 (1953 reprint of handbook): eventual π(2x)<2π(x).
[5] Massias & Robin 1996: explicit p_k estimates, including coefficient 1.8741 for k>=11 in Proposition 2.3.
[6] Richards 1974: incompatibility of Hardy–Littlewood subadditivity and prime k-tuples conjecture.
[8] Robin 1983: nth-prime estimates used in Theorems 2.4–2.5.
[9] Rosser & Schoenfeld 1962: p_k upper bound for k>=20 in Theorem 2.2, nth-prime estimates in Theorem 2.4.
[10] Rosser & Schoenfeld 1975: announcement of π(2x)<=2π(x) used in Theorem 2.2.
[13] Schinzel & Sierpiński 1958: range x or y<=132; cited for estimates in Theorem 2.5 and definitions/results used for Proposition 2.4.
[14] Schinzel 1961: extends range to 146.
[15] Segal 1962: x+y<=101081 and equivalence in Theorem 2.3.
[16] Udrescu 1975: ε-exactness and Theorem 2.1.

[p. 86–87] Further Chapter 2 uses, §§2.1.5–2.2.5.
[6] Richards 1974: incompatibility of the two Hardy–Littlewood conjectures (Conjectures 2.2–2.3).
[7] Riesel 1985: Selfridge and Stenberg length bounds, conjectural prime-tuple counts and dense prime cluster searches.
[17] Vehka & Richards 1979: explicit super-dense admissible set, length 11763 and size 1412 as reported by Dusart.

[p. 119] Chapter 3 bibliography (numbers local to chapter; uses through §3.2).
[1] McCurley 1984: zero-count estimate (Lemma 3.1), explicit ψ bound from Dirichlet L-function zeros (Theorem 3.2).
[3] Ramaré & Rumely 1996: verified GRH heights, zero-free region (Theorem 3.1), sum of reciprocal zero moduli and symmetry estimate (Lemmas 3.3–3.4).
[5] Rosser & Schoenfeld 1975: weighted zero-sum inequality adapted in Lemma 3.5, Bessel-function estimates in Lemmas 3.6–3.8.
[6] Schoenfeld 1976: prior Chebyshev function error bounds, model for extension to arithmetic progressions.

[p. 119] Further Chapter 3 uses, §§3.3–3.5.
[2] McCurley 1984, Explicit Estimates for θ(x;3,l) and ψ(x;3,l): prior modulus-3 error bound.
[3] Ramaré & Rumely 1996: verified heights, numerical modulus-3 estimates, Theorem 5.2.1 for finite ranges.
[4] Rosser 1941, Explicit Bounds for some functions of prime numbers, p.222: Lemma 3.11.
[5] Rosser & Schoenfeld 1975: tail estimates invoked through Lemma 3.8.
[6] Schoenfeld 1976: comparison with RH bound at k=1.
[7] Tenenbaum 1990, Introduction à la théorie analytique et probabiliste des nombres, p.294: full-GRH asymptotic in Proposition 3.2.

[p. 147] Chapter 4 bibliography (numbers local to chapter; references used in arguments).
[1] Deléglise & Rivat 1996: practical computation of π(x) based on Meissel–Lehmer, cited in complexity discussion.
[2] Hudson & Brauer 1977: exact counts in progressions 4n±1 and 6n±1; semiprime decomposition and sieve periodicity.
[5] McCurley 1984: θ(x;3,l)>=0.49585x for x>=91807 in Lemma 4.2.
[6] Ramaré & Rumely 1996: Theorem 4.2, uniform finite-range estimates and large-x relative error.
[p. 150–164] Appendix A implements Rosser–Schoenfeld estimates from Chapter 1; Appendix D implements the Ramaré–Rumely zero-free region and Chapter 3 bounds (see those chapters' cites).
