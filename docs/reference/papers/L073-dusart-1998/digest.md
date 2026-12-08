L073 | pp 1-44 of 173 | partial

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

## Remarks

[p. 10,13,20,23–26] Better verified zero height leads to substantial gains for medium x up to exp(4000); the old bound in Proposition 1.7(vi) is almost optimal by the calculations. The author identifies direct θ computation up to 10^11 as an alternative to bounding from the Li-π extrema. Hardy–Littlewood conjecture remains open in the introduction, subject to discussion in Chapter 2.
[p. 29–31] Rosser–Schoenfeld ε(x) bounds appear insufficient on (exp(598),exp(1800)) for Theorem 1.5. First θ(p_k) lower-bound method requires a large initial θ value; second avoids it. In Proposition 1.9 β tends to 2+c as k_0 tends to infinity.
[p. 36] Theorem 1.9 improves Rosser–Schoenfeld for x>=3*10^39.
[p. 42–44] Explicit π-Li bound motivated by De Koninck's question; source retains a weaker 0.44 coefficient for x>=41.

[note: continuation covers §§1.4–1.7, PDF pp.27–44 (printed pp.26–43), stopping after the proof of Theorem 1.12 on PDF p.44. Section 1.8 starts on that same page with Proposition 1.11 and is not yet digested; resume there. Only pp.1–43 are fully covered, plus the first part of p.44. Tables pp.54–55 and bibliography pp.56–57 consulted for the covered sections. No independent proof verification or automated comparison against literal Markdown has been performed.]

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
