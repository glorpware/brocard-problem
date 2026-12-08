L073 | pp 1-26 of 173 | partial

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

## Remarks

[p. 10,13,20,23–26] Better verified zero height leads to substantial gains for medium x up to exp(4000); the old bound in Proposition 1.7(vi) is almost optimal by the calculations. The author identifies direct θ computation up to 10^11 as an alternative to bounding from the Li-π extrema. Hardy–Littlewood conjecture remains open in the introduction, subject to discussion in Chapter 2.
[note: progress stops at the end of §1.3, PDF p.26 (printed p.25); continue §1.4 at PDF p.27. Tables from pp.54–55 and citations from pp.56–57 were consulted solely for the covered sections. The whole remaining thesis is not digested.]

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
