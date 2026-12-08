L063 | pp 1-31 of 31 | done

# The difference between consecutive primes, II

## Results

[p. 1] Theorem 1. For all x > x_0, the interval [x-x^0.525,x] contains prime numbers. x_0 could be determined effectively with enough effort.

[p. 5] Lemma 1. Let

(2.4) N(s) = sum_(p_i ~ P_i) (p_1*...*p_u)^(-s),

where u <= B, P_i >= w, P_1*...*P_u <= x. Then for Re s = 1/2,

(2.5) |N(s)| <= g_1(s)+...+g_r(s), r <= ℒ^B,

each g_i of the form

(2.6) ℒ^B*prod_(i=1..h) |N_i(s)|, h <= B, N_1*...*N_h <= x,

where among the Dirichlet polynomials N_1,...,N_h only zeta factors have length > T^(1/2).

[p. 5] Lemma 2. If K(s) is a zeta factor, 1 <= U <= T, K <= 4U, M < T, then

(2.7) int_(1/2+iU/2)^(1/2+iU) |M(s)|^2*|K(s)|^4 |ds| << U^(1+ε)*(1+M^2*U^(-1/2)).

[p. 6] Lemma 3. Let MN_1*N_2*K = x, M,N_1,N_2 of type (2.4), K(s) a zeta factor, K << x^(3/4). Let M=x^α, N_j=x^β_j and suppose

(2.8) α <= θ,

(2.9) β_1+β_2/2 <= (1+θ)/2-α',

where α' = max(α,1-θ), and further

(2.10) β_2 <= (1+3θ)/4-α',

(2.11) β_1+3β_2/2 <= (3+θ)/4-α'.

Then for 1 <= U <= T,

(2.12) int_(U/2)^U |(MN_1*N_2*K)(1/2+it)| dt << x^(1/2)*ℒ^(-A).

[p. 6] Lemma 4. Lemma 3's conclusion holds if (2.9)-(2.11) are replaced by

(2.13) either β_1 <= (1-θ)/2 or N_1 is a zeta factor;

(2.14) β_2 <= (1+3θ)/8-α'/2.

[p. 7] Lemma 5. Let K(s) be a zeta factor, K << x^(3/4), M=x^α, N=x^β, α <= θ,

(2.15) β <= min((3θ+1-4α')/2,(3+θ-4α')/5).

If M(s),N(s) are of type (2.4), then

(2.16) int_(T_0)^T |(MNK)(1/2+it)| dt << x^(1/2)*ℒ^(-A).

[p. 8] Lemma 6. Let F(s)=sum_(k ≍ x) c_k*k^(-s). If

(3.1) int_(T_0)^T |F(1/2+it)| dt << x^(1/2)*ℒ^(-A),

then

(3.2) sum_(k∈𝒜) c_k = (y/y_1)*sum_(k∈ℬ) c_k + O(y*ℒ^(-A)).

[p. 8] Lemma 7. Let a,u > 0, w=x^(1/u), D=x^a. Suppose

(3.3) 1/a < u < (log x)^(1-ε).

Then

(3.4) sum_(d|P(w), d>D) 1/d << exp(loglog w+2ua-ua*log(ua)),

with absolute implied constant.

[p. 9] Lemma 8. Let M(s)=sum_(m~M) a_m*m^(-s), N(s)=sum_(n~N) b_n*n^(-s), M=x^α, N=x^β, α <= θ-ε,

(3.7) β <= min((3θ+1-4α')/2,(3+θ-4α')/5)-2ε.

If M(s),N(s) are of type (2.4), then (2.2) holds.

[p. 10] Lemma 9. Let LMN=x, g natural, g <= B, M=x^σ_1, N=x^σ_2,

(3.9) |σ_1-σ_2| < 2θ-1+ε/8,

(3.10) 1-(σ_1+σ_2) < min(4θ-2,((8g-4)*θ-(4g-3))/(4g-1),(24g*θ-(12g+1))/(4g-1)).

Suppose

(3.11) sup_(t∈[T_0,T]) |L(1/2+it)| << L^(1/2)*ℒ^(-A).

Then F(s)=L(s)M(s)N(s) satisfies (3.1).

[p. 11] Lemma 10. Let 0 <= α <= 1/2+ε and h be the least positive integer with α >= 1/2-2h*(θ-1/2). Let k >= 0,

(3.14) 2*(θ-α)/(2h-1) >= α_1 >= ... >= α_k > 0,

and suppose

(3.15) α+α_1+...+α_(k-1)+α_k/2 <= 1-θ if k>0.

Writing

(3.16) α* = max((2h*(1-θ)-α)/(2h-1),(2*(h-1)*θ+α)/(2h-1)),

we have

(3.17) α+α_1+...+α_k <= α*.

[p. 12] Lemma 11. Under Lemma 10's hypotheses suppose further

(3.21) α+α_1+...+α_k+α_(k+1)/2 > 1-θ.

Then γ_1=α+α_1+...+α_k and γ_2=1-(α+α_1+...+α_(k+1)) satisfy

(3.22) |γ_1-γ_2| <= 2θ-1.

[p. 12] Lemma 12. Let α∈[0,1/2],

0 <= β <= min((3θ+1-4α*)/2,(3+θ-4α*)/5)-2ε.

Let M(s)=sum_(m~M) a_m*m^(-s), N(s)=sum_(n~N) b_n*n^(-s), 2M=x^α, N=x^β, M(s),N(s) of type (2.4). Let

(3.24.a) I_h=[1/2-2h*(θ-1/2),1/2-(2h-2)*(θ-1/2)),

(3.24.b) ν(α)=min(2*(θ-α)/(2h-1),(36θ-17)/19), for α∈I_h, h>=1.

Then (1.3) holds for every ν <= ν(α). In particular ν(α)>=2θ-1 and the upper bound on β never falls below (3θ-1)/2-2ε.

[p. 14] Lemma 13. Let M=x^α, N_1=x^β, N_2=x^γ, M(s),N_1(s),N_2(s) of type (2.4), α <= 1/2, and either
- (i) 2β+γ <= 1+θ-2α*-2ε; γ <= (1+3θ)/4-α*-ε; 2β+3γ <= (3+θ)/2-2α*-2ε;
- (ii) β <= (1-θ)/2; γ <= (1+3θ-4α*)/8-ε.

Let b_n=sum_(n_1*n_2=n, n_1~N_1, n_2~N_2) A_(n_1)*B_(n_2). Then (1.3) holds whenever ν <= ν(α).

[p. 15] Lemma 14. Let x^(1/4)<M<=x^(1/2), MN^2*R<x^(1-2ε), M(s) of type (2.4). Then

(4.1) sum_(m~M,n~N) a_m*b_n*S(ℰ^(mn^2),w)=(y/y_1)*sum_(m~M,n~N) a_m*b_n*S(ℱ^(mn^2),w)+O(y*ℒ^(-A)).

[p. 16] Lemma 15. Let M≍x^α, 1/4<α<=1/2; R<<x^(1/2-2ε). Suppose M(s) of type (2.4). Then for all ν<=ν(α),

(4.8.a) sum_(m~M) a_m*S(ℰ^m,x^ν)=(y/y_1)*sum_(m~M) a_m*S(ℱ^m,x^ν)+O(y*ℒ^(-A)).

[p. 18] Lemma 16. Suppose M=x^α, R<=M and M^2*R<x. Then (4.9) holds for ν=2θ-1:

(4.9) sum_(p_1~M,p_2~R) S(𝒜_(p_1*p_2),x^ν)=(y/y_1)*sum_(p_1~M,p_2~R) S(ℬ_(p_1*p_2),x^ν)+O(y*ℒ^(-A)).

[p. 19] Lemma 17. Let M_1<=M_2<=M_3, M_1*M_2*M_3^2<=x, M_1>=x^(2θ-1), M_1(s),M_3(s) of type (2.4). Then, for 0<ν<2θ-1,

(4.10.a) sum_(m_1~M_1,p_2~M_2,m_3~M_3) a_(m_1)*b_(m_3)*S(𝒜_(m_1*p_2*m_3),x^ν)=(y/y_1)*sum_(m_1~M_1,p_2~M_2,m_3~M_3) a_(m_1)*b_(m_3)*S(ℬ_(m_1*p_2*m_3),x^ν)+O(y*ℒ^(-A)).

[p. 21-22] Lemma 18. With §5 notation below, suppose

(5.5) h/(2g_1)+h/(2g_2)<=1, v:=1-(k_1/g_1+k_2/g_2)>0, sum_(i!=3) h/(2g_i)+hv/(2g_3)>1.

Let u=1-sum_(i>3) h/(2g_i); suppose hv/6<=g_3*(u-h/(2g_1)-h/(2g_2))<=hv/2.

Let b_1,c_1,a_2,c_2,b_3,c_3,a_4,c_4,a_5,b_5,c_5,a_6,b_6,c_6 be nonnegative, a_j∈[h/(6g_1),h/(2g_1)], b_j∈[h/(6g_2),h/(2g_2)], and
- u=h/(2g_1)+b_1+c_1=a_2+h/(2g_2)+c_2=h/(2g_1)+b_3+c_3=a_4+h/(2g_2)+c_4=a_r+b_r+c_r (r>=5);
- (-2g_3*c_1+h-hk_1/g_1)/6<=k_2*b_1<=(-2g_3*c_1+h-hk_1/g_1)/2;
- (-2g_3*c_2+h-hk_2/g_2)/6<=k_1*a_2<=(-2g_3*c_2+h-hk_2/g_2)/2;
- (h-hk_1/g_1)/6<=k_2*b_3+g_3*c_3<=(h-hk_1/g_1)/2;
- (h-hk_2/g_2)/6<=k_1*a_4+g_3*c_4<=(h-hk_2/g_2)/2;
- (-2g_3*c_5+h)/6<=k_1*a_5+k_2*b_5<=(-2g_3*c_5+h)/2;
- h/6<=k_1*a_6+k_2*b_6+g_3*c_6<=h/2.

Then (5.1) holds whenever α_j>=(1-θ)/g_j (j>3) and

(5.6) α_2*(h/4+g_2*b_1/2)+α_3*(-g_3*c_1/2+h/4-hk_1/(4g_1)+k_2*b_1/2)>=(b_1+ε)*(1-θ),

(5.7) α_1*(h/4+g_1*a_2/2)+α_3*(-g_3*c_2/2+h/4-hk_2/(4g_2)+k_1*a_2/2)>=(a_2+ε)*(1-θ),

(5.8) α_2*(h/4+g_2*b_3/2)+α_3*(g_3*c_3/2+h/4-hk_1/(4g_1)+k_2*b_3/2)>=(u-h/(2g_1)+ε)*(1-θ),

(5.9) α_1*(h/4+g_1*a_4/2)+α_3*(g_3*c_4/2+h/4-hk_2/(4g_2)+k_1*a_4/2)>=(u-h/(2g_2)+ε)*(1-θ),

(5.10) α_1*(h/4+g_1*a_5/2)+α_2*(h/4+g_2*b_5/2)+α_3*(-g_3*c_5/2+h/4+k_1*a_5/2+k_2*b_5/2)>=(a_5+b_5+ε)*(1-θ),

(5.11) α_1*(h/4+g_1*a_6/2)+α_2*(h/4+g_2*b_6/2)+α_3*(g_3*c_6/2+h/4+k_1*a_6/2+k_2*b_6/2)>=(u+ε)*(1-θ),

(5.12) α_3*((g_3/2)*(u-h/(2g_1)-h/(2g_2))+hv/4)>=(u-h/(2g_1)-h/(2g_2)+ε)*(1-θ).

## Notation

[p. 1-4] p always prime; ℰ a finite sequence of positive integers with multiplicity; |ℰ| counts terms; ℰ_d={m:dm∈ℰ}; P(z)=prod_(p<z) p; S(ℰ,z)=|{m∈ℰ:gcd(m,P(z))=1}|.

(1.1) 0.524 < θ <= 0.535.

ℒ=log x; y_1=x*exp(-3ℒ^(1/3)); y=x^(θ+ε), ε sufficiently small positive; 𝒜=[x-y,x)∩Z, ℬ=[x-y_1,x)∩Z. Limits are x->inf. p_j=x^α_j. ω is the Buchstab function. m~M means M<=m<2M; m≍M means B^(-1)*M<m<B*M, B a positive absolute constant that can vary. The paper's script ℒ is distinguished from the polynomial length L, and 𝒜,ℬ from the constants A,B.

(1.a) Buchstab's identity: S(ℰ,z)=S(ℰ,w)-sum_(w<=p<z) S(ℰ_p,p), 2<=w<z.

(1.3) sum_(m~M,n~N) a_m*b_n*S(𝒜_(mn),x^ν) = (y/y_1)*(1+o(1))*sum_(m~M,n~N) a_m*b_n*S(ℬ_(mn),x^ν).

(1.4) sum_((α_1,...,α_r)∈K) S(𝒜_(p_1*...*p_r),p_r) = (y/y_1)*(1+o(1))*sum_((α_1,...,α_r)∈K) S(ℬ_(p_1*...*p_r),p_r).

[p. 4] §2. T=x^(1-θ-ε/2); T_0=exp(ℒ^(1/3)). M(s)=sum_(m~M) a_m*m^(-s), N(s)=sum_(n~N) b_n*n^(-s). K(s) a zeta factor means sum_(k~K) k^(-s) or sum_(k~K) (log k)*k^(-s). Use the same symbol for a polynomial and its length (constant 1 length 1); length <= x, coefficients bounded by τ(m)^B (τ divisor function). Bounds with A hold for every A>0; implied constants may depend on A,B,ε. ||M||_inf refers to the supremum on the indicated segment of Re s=1/2.

(2.1) int_(1/2+iT_0)^(1/2+iT) |M(s)N(s)K(s)| |ds| << x^(1/2)*ℒ^(-A).

(2.2) sum_(m~M,n~N) a_m*b_n*S(𝒜_(mn),w) = (y/y_1)*(1+o(1))*sum_(m~M,n~N) a_m*b_n*S(ℬ_(mn),w),

(2.3) w=exp(ℒ/log ℒ).

Type (2.4) means the hypotheses of Lemma 1 hold. α'=max(α,1-θ); α* as in (3.16); ν(α) as in Lemma 12.

[p. 10-11] σ_j are length exponents in Lemma 9, f(σ) as in (3.12).

[p. 13] ψ(l,z)=1 if gcd(l,P(z))=1 and 0 otherwise.

(3.24) ψ(l,z)=ψ(l,w)-sum_(ph=l,w<=p<z) ψ(h,p).

[p. 14] §4. For fixed R and positive integer m, ℰ^m={rl:mrl∈𝒜,r~R} (with multiplicity); ℱ^m likewise with ℬ.

[p. 20-21] §5. L_1*...*L_l=x, l>=3, L_j=x^α_j, α_j>=ε. Seek a region of (α_1,...,α_l) such that, for every A>0 and h=1 or 2,

(5.1) int_(T_0)^T |L_1(1/2+it)...L_l(1/2+it)|^h dt << x^(h/2)*ℒ^(-A).

For a set 𝒮={t_1,t_2,...}⊂[T_0,T] with |t_i-t_j|>=1 (i!=j), suffice to show

(5.2) sum_j |L_1(1/2+it_j)...L_l(1/2+it_j)|^h << x^(h/2)*ℒ^(-A).

Dyadic decomposition permits L_j^(σ_j-1/2)<|L_j(1/2+it)|<=2L_j^(σ_j-1/2), 1/2<=σ_j<=1+ε, omitting the lower inequality when σ_j=1/2. L_j^(σ_j-1)<=ℒ^B; for j=3 require the stronger

(5.3) L_3^(σ_3-1)<<ℒ^(-A) for all A>0.

Suffices for (5.2) to show

(5.4) S:=|𝒮|*ℒ^(-B)*prod_j L_j^(h*(σ_j-1)) << ℒ^(-A).

Here products over j=1,...,l unless stated otherwise. f from (3.12); k_1,k_2∈{0,1}, k_j=0 for j>2. Apply [2,Lemma 1] to L_j^(g_j)*L_3^(k_j) to get |𝒮|*ℒ^(-B)<<max(L_j^(g_j*(2-2σ_j))*L_3^(k_j*(2-2σ_3)), T*L_j^(g_j*f(σ_j))*L_3^(k_j*f(σ_3))). Denote the bounds with first, second arguments of max by (I)_j, (II)_j respectively.

[p. 26-28] §6. θ=0.525; ε suppressed for brevity. U_n={(α_1,...,α_n):0<α_n<α_(n-1)<...<α_1, 2α_n<1-α_1-...-α_(n-1)}. G=union_(n>=2) G_n, G_n={(α_1,...,α_n)∈R^n: an asymptotic formula can be obtained for p_1...p_n*r∈𝒜, p_j~x^α_j, gcd(r,P(p_n))=1}, by Lemma 9 or 18.

D_0={(α,β):0<=α<=1/2,0<=β<=min((3θ+1-4α*)/2,(3+θ-4α*)/2)}. [note: second denominator 2 as printed, whereas Lemma 12 has 5.]

D_1={(α,β,γ):0<=α<=1/2, γ<=(1+3θ)/4-α*, β+γ/2<=(1+θ)/2-α*, β+3γ/2<=(3+θ)/4-α*}.

D_2={(α,β,γ):0<=α<=1/2, β<=(1-θ)/2, γ<=(1+3θ)/8-α*/2}.

D*={(α,β,γ,δ):(α,β,γ,δ,δ) can be partitioned into (η,ζ)∈D_0 or (η,ζ,λ)∈D_1∪D_2}. R={(α,β,γ):(α,β,γ)∉D_1∪D_2 and cannot be partitioned into (η,ζ)∈D_0}. Partitioning means summing disjoint subgroups, e.g. (α+2δ,β+γ) or (α+δ+γ,β+δ) in D_0. D_0,D_1,D_2 allow a further decomposition via Lemmas 12,13; D* allows two; R requires rôle-reversal for further decompositions.

Bold α in the paper denotes tuples, written α_vec or α_vec_n below to distinguish from individual α_j. For α_vec∈U_n set u=floor((1-α_1-...-α_n)/α_n)>=1; α_(n+1)=1-α_1-...-α_n. S(𝒜_(p_1...p_n),p_n) counts cofactors with up to u prime factors.

(6.a) w(α_vec,1)=1/α_(n+1); w(α_vec,k+1)=w(α_vec,k)+int^* dβ_1...dβ_k/(β_1...β_k*(α_(k+1)-β_1-...-β_k)),

where * means α_n<=β_1<=...<=β_k<=(α_(n+1)-β_1-...-β_(k-1))/2 and (α_1,...,α_n,β_1,...,β_k)∉G. [note: α_(k+1) in denominator as printed; the surrounding definition refers to α_(n+1).]

w(α_vec)=w(α_vec,u)<=ω(α_(n+1)/α_n)/α_n; for 1<=k<=u,

(6.1) w(α_vec)<=w(α_vec,k)+int^* ω((α_(n+1)-β_1-...-β_k)/β_k)*dβ_1...dβ_k/(β_1...β_(k-1)*β_k^2).

(6.b) ω(u)=1/u for 1<=u<=2; ω(u)=(1+log(u-1))/u for 2<=u<=3; ω(u)<=(1+log 2)/3 if u>3.

For rôle-reversals, let α_vec_3∈U_3; α_vec_4=(α_1,α_2,α_3,α_4), ν<=α_4<=α_1/2, u'=floor((α_1-α_4)/α_4). Define

(6.c) w*(α_vec_4,1)=w(α_vec_3)/(α_1-α_4), w*(α_vec_4,j)=w(α_vec_3)*Y(α_vec_4,j),

w*(α_vec_4,j+1)=w(α_vec_3)*(Y(α_vec_4,j)+int^† dγ_1...dγ_j/(γ_1...γ_j*(α_1-α_4-γ_1-...-γ_j))).

Interpret the product as sums of multiple integrals, including those in w(α_vec_3), with † depending on the multiplying integral. For a term int dβ_1...dβ_k/(β_1...β_k*(1-α_1-α_2-α_3-β_1-...-β_k)) in w(α_vec_3), impose α_4<=γ_1<=...<=γ_j<=(α_1-α_4-γ_1-...-γ_(j-1))/2 and (α_2,α_3,α_4,γ_1,...,γ_j,β_1,...,β_k,1-α_1-α_2-α_3-β_1-...-β_k)∉G.

w*(α_vec_4)=w*(α_vec_4,u')<=w(α_vec_3)*ω((α_1-α_4)/α_4)/α_4. Other upper bounds follow with few integration variables.

[p. 28-29] Non-overlapping polygons A,B,C,D,E,F partition {(α_1,α_2)∈U_2:ν(0)<=α_1<=1/2,ν(α_1)<=α_2} (boundary overlaps are immaterial to integrals).
- A: 1/4<=α_1<=2/5; (1-α_1)/3<=α_2<=min(α_1,(3θ-1)/2,1-2α_1).
- B: (3-3θ)/4<=α_1<=1/2; max(α_1/2,1-2α_1)<=α_2<=min((3θ-1)/2,(1-α_1)/2).
- C: ν(0)<=α_1<=1/3; ν(α_1)<=α_2<=min(α_1,(1-α_1)/3).
- D: 1/3<=α_1<=1/2; ν(α_1)<=α_2<=max((1-α_1)/3,α_1/2).
- E: (3θ-1)/2<=α_1<=(3-3θ)/4; (3θ-1)/2<=α_2<=min(α_1,1-2α_1).
- F: 1/3<=α_1<=2-3θ; max(1-2α_1,(3θ-1)/2)<=α_2<=(1-α_1)/2.

## Proofs

[p. 1-4] Theorem 1 (outline, §1; conclusion deferred to §6).
- Use Harman's sieve [4,5] as in [1], but replace zero-density bounds by mean values of Dirichlet polynomials; especially Watt [11]. Two-dimensional sieve gives one-dimensional asymptotics (Lemmas 16,17); improved six-dimensional integrals and rôle-reversals reduce losses.
- S(𝒜,x^(1/2)) counts primes. Obtain parallel decompositions via (1.a): S(𝒜,x^(1/2))=sum_(j=1..k) S_j-sum_(j=k+1..l) S_j and S(ℬ,x^(1/2))=sum_(j=1..k) S_j*-sum_(j=k+1..l) S_j*, S_j,S_j*>=0.
- If S_j=(y/y_1)*S_j*(1+o(1)) for j<=t<k or j>k, then

(1.b) S(𝒜,x^(1/2)) >= (y/y_1)*(S(ℬ,x^(1/2))-sum_(j=t+1..k) S_j*)*(1+o(1)).

- Two applications of (1.a) give

(1.2) S(𝒜,x^(1/2)) = S(𝒜,x^ν(0)) - sum_(ν(0)<=α_1<1/2) S(𝒜_(p_1),x^ν(α_1)) + sum_(ν(0)<=α_1<1/2, ν(α_1)<=α_2<min(α_1,(1-α_1)/2)) S(𝒜_(p_1*p_2),p_2) = Σ_1-Σ_2+Σ_3.

  Here x^ν(a) denotes x^(ν(a)). Establish asymptotics for Σ_1,Σ_2 using (1.3) (Lemmas 12,13); decompose Σ_3 further, using (1.4) and rôle-reversals. ν is larger than in [1] for fixed θ. [note: p. 4 says final decomposition of Σ_2 in §6, while §6 explicitly decomposes Σ_3.]
- Rôle-reversal: S(𝒜_(p_1*p_2),p_2) counts p_1*p_2*h∈𝒜 with p|h => p>=p_2. If K lies where α_1>1-α_1-α_2, exchange p_1 with h. The count equals the count of h*p_2*h_1∈𝒜 with (log(h_1)/ℒ,log(p_2)/ℒ)∈K, p|h_1 => p>sqrt(h_1), p|h=>p>=p_2.
- With h=x^β_3,

(1.c) sum_((α_1,α_2)∈K) S(𝒜_(p_1*p_2),p_2) = (1+o(1))*sum_((1-α_2-β_3,α_2)∈K, p|h=>p>=p_2) S(𝒜_(h*p_2),(x/(h*p_2))^(1/2)).

  Reversal permits different upper bounds on variable lengths in (1.3).
- For * meaning x^ν<=p_n<...<p_1<x^λ,

(1.d) sum^* S(ℬ_(p_1*...*p_n),p_n) = (y_1/ℒ)*(1+o(1))*int_(ν<=α_n<=...<=α_1<=λ) ω((1-α_1-...-α_n)/α_n)*dα_1...dα_n/(α_1*...*α_(n-1)*α_n^2).

  <= [1]. ω((1-sum α_i)/α_n)<=1 and the integral with ω omitted is <= (log(λ/ν))^n/(n!*ν). For θ=0.525, ν>=0.05; if p_1<=x^(1/10) take n=8: loss <= (y/ℒ)*(log 2)^8/(8!*0.05)*(1+o(1)) < 0.000002*y/ℒ. Not discarding asymptotic regions improves this.
- Ordinary decompositions count p_1...p_n*m, with p|m=>p>=p_n, giving integrand ω((1-sum α_i)/α_n)/(α_1...α_(n-1)*α_n^2). Reversals can count p_1...p_n*k*l*m with p|k=>p>=p_r, p|l=>p>=p_s, p|m=>p>=p_n, giving ω(f_1/α_r)*ω(f_2/α_s)*ω(f_3/α_n)/((α_1...α_n)*α_r*α_s*α_n) for certain f_i. The latter integral may be larger; further decompositions are not always beneficial.

[p. 5] Lemma 1.
- Suffices to prove (2.5) for N(s)=sum_(n~N) Λ(n)*n^(-s), Λ von Mangoldt.
- Apply Heath-Brown's identity [6] to obtain (2.5),(2.6). No expansion of that identity supplied in this paper.

[p. 5] Lemma 2.
- If K<=U^(1/2), M<=U^(1/2): Watt [11], proof of main theorem.
- If K<=U^(1/2), M>U^(1/2), the left side of (2.7) << ||M||_inf^2*int |K(s)|^4 |ds| << M^(1+ε)*U << M^2*U^(1/2+ε).
- If U^(1/2)<K<=4U, reflection from [10, Theorem 4.13] replaces K by zeta factor K'<=U^(1/2) with error E=O(1). |K|^4 << |K'|^4+|E|^4.
- int |M|^2|E|^4 |ds| << int |M|^2 |ds| << (M+U)*U^ε. Combine with previous cases => (2.7).

[p. 6] Lemma 3.
- If 4U<K, write N=MN_1*N_2. ||M||_inf << M^(1/2)*ℒ^(-A) if M>x^ε, similarly N_1,N_2 <= [2, Lemma 5]. [11, Lemmas 4.2,4.8] gives ||K||_inf << K^(1/2)/U and ||KN||_inf << (K^(1/2)/U)*M^(1/2)*(N_1*N_2)^(1/2)*ℒ^(-A)=x^(1/2)*ℒ^(-A)/U. Thus (2.12) <= U||KN||_inf.
- If K<=4U, integral <= (int |M|^2)^(1/2)*(int |N_1^2*N_2|^2)^(1/4)*(int |K^2*N_2|^2)^(1/4) << x^(ε/50)*(M+T)^(1/2)*(N_1^2*N_2+T)^(1/4)*T^(1/4)*(1+N_2^2*T^(-1/2))^(1/4) << x^γ <= Lemma 2 and mean value theorem [2,(3.3)].
- γ=α'/2+max(2β_1+β_2,1-θ)/4+(1-θ)/4+max(0,β_2/2-(1-θ)/8)-ε/25 <= 1/2-ε/25 by (2.8)-(2.11). Hence (2.12).

[p. 6-7] Lemma 4.
- If K>4U or N_1>4U with N_1 a zeta factor, argue as in first case of Lemma 3.
- Otherwise bound (2.12) by (int |M|^2)^(1/2)*(int |N_1|^4)^(1/4)*(int |KN_2|^4)^(1/4) << x^δ,
  δ=α'/2+(1-θ)/2-ε/10+max(0,4β_2-(1-θ)/2)/4.
- int |N_1|^4 << T*x^(ε/4) by mean value theorem if β_1<=(1-θ)/2, or by (2.7) if N_1 zeta factor <=4U. Condition (2.14) gives desired bound.

[p. 7-8] Lemma 5.
- Suffices over [U/2,U]⊂[T_0,T]. Put a=min(2θ-2α',(1-3θ+2α')/5). Assume β>(1-θ)/2, else Lemma 4 with β_2=0.
- Lemma 1 permits N=N_1...N_t, N_j=x^δ_j, δ_1<=...<=δ_t, every N_j with δ_j>(1-θ)/2 a zeta factor.
- Case 1: a subproduct x^δ is a zeta factor or δ<=(1-θ)/2, with β-δ<=a. If α'>=(13θ-1)/12 then a<=2θ-2α'<=(1+3θ)/8-α'/2; if α'<(13θ-1)/12 then a<=(1-3θ+2α')/5<=(1+3θ)/8-α'/2. Apply Lemma 4.
- Case 2: a subproduct x^δ with a<=δ<=β-a. Put β_2=min(δ,β-δ)∈[a,β/2], β_1=β-β_2. Then β_1+β_2/2=β-β_2/2<=β-a/2<=(θ+1)/2-α'; β_2<=((3θ+1-4α')/2)/2=(3θ+1)/4-α'; β_1+3β_2/2<=5β/4<=(3+θ-4α')/4 <= (2.15). Apply Lemma 3.
- Exhaust cases: if δ_t<=a, choose a subsum in [a,2a]; 2a<=β-a because for α'>=(13θ-1)/12, 3a<=6θ-6α'<=(1-θ)/2<β, and otherwise 3a<=(3-9θ+6α')/5<=(1-θ)/2<β. Thus Case 2. If a<δ_t<=β-a, also Case 2. If δ_t>β-a, Case 1 with δ=δ_t.

[p. 8] Lemma 6. Variant of [2, Lemma 11]; stated without a separate proof.

[p. 8-9] Lemma 7.
- Let ρ=u*log(ua)/ℒ. For c>0, 0<y<1,

(3.5) exp(cy)-1 <= (exp(c)-1)*y.
- Rankin's bound and Euler product:

(3.6) sum_(d|P(w),d>D) 1/d <= D^(-ρ)*sum_(d|P(w)) d^(ρ-1) = D^(-ρ)*prod_(p<w) (1+p^(ρ-1)) <= D^(-ρ)*exp(sum_(p<w) (p^ρ-1)/p+sum_(p<w) 1/p).
- Apply (3.5) with y=log p/log w, c=log(ua). Last expression <= D^(-ρ)*exp(((exp(log(ua))-1)/log w)*sum_(p<w) (log p)/p+sum_(p<w) 1/p).
- Mertens' estimates => exp(-ua*log(ua)+ua*(1+O(1/log w))+loglog w+O(1)). Thus (3.4) under (3.3).

[p. 9-10] Lemma 8.
- Need (3.2) for c_k=sum_(mnl=k) a_m*b_n*sum_(d|l,d|P(w)) μ(d).
- By [7,Lemma 15] with γ=x^(ε/2), inner sum = sum_(d|l,d|P(w),d<γ) μ(d)+O(sum_(d|l,d|P(w),γ<=d<γw) 1).
- Define c'_k=sum_(mnl=k,d|P(w),d<γ,d|l) a_m*b_n*μ(d); c''_k=sum_(mnl=k,d|P(w),γ<=d<γw,d|l) |a_m*b_n|. Then sum_𝒜 c_k=sum_𝒜 c'_k+O(sum_𝒜 c''_k), likewise ℬ.
- If MND>x^(1/4), apply Lemma 5 to M_1(s)N(s)K(s) where M_1(s)=sum_(m,d~D) a_m*μ(d)/(md)^s (d|P(w)), N(s)=sum_n b_n/n^s, K(s)=sum_(kMND≍x) k^(-s); sum over D=γ*2^(-j)∈(1/2,γ/2]. M_1 length <= M*x^ε and Lemma 5 applies by (3.7).
- By Lemma 6,

(3.8) sum_(k∈𝒜) c'_k=(y/y_1)*sum_(k∈ℬ) c'_k+O(y*ℒ^(-A)).

- Same with c''_k, modifying M_1. Sum_𝒜 c''_k << (y/y_1)*sum_ℬ c''_k << y*sum_(m,n) |a_m*b_n|/(mn)*sum_(d|P(w),γ<=d<γw) 1/d << y*sum_(m,n) (|a_m|/m)*(|b_n|/n)*exp(-uε*log(uε)/2) << y*ℒ^(-A) <= Lemma 7, w=x^(1/u), u=log ℒ.
- If MND<=x^(1/4), (3.8) and its analogue reduce to sum_(nl∈𝒜,n<<x^(1/4)) a_n - (y/y_1)*sum_(nl∈ℬ,n<<x^(1/4)) a_n << y*ℒ^(-A).
- Counting multiples, the difference = sum_n a_n*(y/n+O(1))-(y/y_1)*sum_(n~N) a_n*(y_1/n+O(1)) << sum_n |a_n| << x^(1/4+ε). Proceed as above.

[p. 10-11] Lemma 9.
- Variant of [2,Theorem 4]; only Case 2(ii) changes. Replace I_1,I_2 of [2] by

(3.11.a) I'_1=(TM^f(σ_1))^(1/2-1/(4g))*(TN^f(σ_2))^(1/2-1/(4g))*(L^(2g-2gσ_3))^(1/(2g))*M^(σ_1-1/2)*N^(σ_2-1/2)*L^(σ_3-1/2),

(3.11.b) I'_2=(TM^f(σ_1))^(1/2-1/(12g))*(TN^f(σ_2))^(1/2-1/(12g))*(TL^(4g-6gσ_3))^(1/(6g))*M^(σ_1-1/2)*N^(σ_2-1/2)*L^(σ_3-1/2),

where

(3.12) f(σ)=min(1-2σ,4-6σ).

(3.13) α*f(σ)+σ-1/2 <= α*f(3/4)+1/4=(1-2α)/4, for α∈[1/6,1/2].

- I'_1 <= T^(1-1/(2g))*(MN)^(1/(8g))*L^(1/2)=T^(1-1/(2g))*x^(1/(8g))*L^(1/2-1/(8g)) << x^(1/2)*ℒ^(-A) by (3.10).
- Similarly I'_2 <= T*(MN)^(1/(24g))*L^(1/6)=T*x^(1/(24g))*L^(1/6-1/(24g)) << x^(1/2)*ℒ^(-A). Remainder as in [2].

[p. 11-12] Lemma 10.
- If k>=h, (3.15) gives

(3.18) α+(h-1/2)*α_k <= 1-θ,

(3.19) α_k <= (1-θ-α)/(h-1/2).
- Thus α+α_1+...+α_k <=1-θ+α_k/2 <=1-θ+(1-θ-α)/(2h-1)=(2h*(1-θ)-α)/(2h-1).
- If k<h, (3.14) gives α+α_1+...+α_k <= α+(h-1)*2*(θ-α)/(2h-1)=(2*(h-1)*θ+α)/(2h-1). Combine => (3.17).
- Note

(3.20) 1-θ <= (h-θ)/(2h-1) <= α* <= 1/2+ε.

[p. 12] Lemma 11.
- From (3.21),

(3.23) γ_1-γ_2=2*(α+α_1+...+α_k)+α_(k+1)-1 >=2*(1-θ)-1=-(2θ-1).
- If k>=h, (3.19) and α>=1/2-2h*(θ-1/2) give α_k <= (1-θ-α)/(h-1/2) <= (1/2-θ+2h*(θ-1/2))/(h-1/2)=2θ-1. Thus γ_1-γ_2=2*(α+...+α_(k-1)+α_k/2)+α_k+α_(k+1)-1 <= 2*(1-θ)+2*(2θ-1)-1=2θ-1 <= (3.15) and decreasing α_j.
- If k<h, (3.14) gives γ_1-γ_2 <=2α-1+(2h-1)*2*(θ-α)/(2h-1)=2θ-1.

[p. 13-14] Lemma 12.
- Omit m~M,n~N from summation conditions. Take z=x^ν, w as (2.3). Need (3.2) for c_k(0)=sum_(mnl=k) a_m*b_n*ψ(l,z).
- By (3.24), c_k(0)=c'_k(0)-c''_k(0)-c_k(1), with c'_k(0)=sum_(mnl=k) a_m*b_n*ψ(l,w); c''_k(0)=sum_(mnp_1h_1=k,w<=p_1<z,m*p_1^(1/2)>x^(1-θ)) a_m*b_n*ψ(h_1,p_1); c_k(1) same sum with m*p_1^(1/2)<=x^(1-θ).
- Continue by (3.24): c_k(j)=c'_k(j)-c''_k(j)-c_k(j+1). Here c_k(j)=sum_(mp_1...p_j*h_j=k,w<=p_j<...<p_1<z,m*p_1...p_(j-1)*p_j^(1/2)<=x^(1-θ)) a_m*b_n*ψ(h_j,p_j) [note: source product constraint at this display omits n, despite b_n and preceding formula]; c'_k(j) replaces ψ(h_j,p_j) by ψ(h_j,w).
- c''_k(j)=sum_(mp_1...p_(j+1)*h_(j+1)=k,w<=p_(j+1)<...<p_1<z,m*p_1...p_(j-1)*p_j^(1/2)<=x^(1-θ)<m*p_1...p_j*p_(j+1)^(1/2)) a_m*b_n*ψ(h_(j+1),p_(j+1)) [note: same missing n in the product constraint as printed].
- For j>=ℒ/log w=log ℒ, c_k(j) empty; stop.
- Each c'_k(j) satisfies (3.2): write p_i=x^α_i, m<=x^α, α∈I_h. Lemma 10 yields

(3.25) m*p_1*...*p_j <= x^(α*).

  Apply Lemmas 6,8 with M(s)=sum_(m*p_1...p_(j-1)*p_j^(1/2)<=x^(1-θ),w<=p_j<...<p_1<z) a_m*(m*p_1...p_j)^(-s), using α* in the length bounds.
- Each c''_k(j) satisfies (3.2): write h_(j+1)=p'_1...p'_u, u<=log ℒ, fix u. Remove summation conditions x^(1-θ)<m*p_1...p_j*p_(j+1)^(1/2), p_(j+1)<p_j, p_(j+1)<=p'_1 via Perron's formula as [3,Lemma 1]; changes coefficients acceptably. This technique is implicit elsewhere.
- Apply Lemmas 6,9 with g=5, group m,p_1,...,p_j into M(s), p_(j+1) into L(s), remaining variables into N(s), dyadic ranges. (3.9) <= Lemma 11 with (3.21) coming from crossing condition; (3.10) <= 1-(σ_1+σ_2)<=ν(α) and definition of ν(α); (3.11) <= [2,Lemma 5].
- Combine O(log ℒ) expressions to get the required (3.2) for c_k(0). [note: p. 14 prints (3.4) at this step, though the proof has been proving (3.2).]

[p. 14] Lemma 13.
- Repeat Lemma 12; change only c'_k(j) argument. N(s)=N_1(s)N_2(s) instead of a polynomial satisfying Lemma 8. In proof of Lemma 8 replace Lemma 5 by Lemma 3 in case (i), Lemma 4 in case (ii). The modified Lemma 8 suffices.

[p. 15-16] Lemma 14.
- By Lemma 8's truncation, γ=x^(ε/2), L=x/(MN^2*R), left of (4.1) equals

(4.2) sum_(m,n) a_m*b_n*sum_(d|P(w),d<=γ) μ(d)*|ℰ_d^(mn^2)|+O(sum_(m,n)|a_m*b_n|*sum_(γ<=d<γw)|ℰ_d^(mn^2)|).

- For d|P(w), split d=eh by e|r, h|l, gcd(r,h)=1; apply Möbius inversion for gcd(r',h)=1 after r=e*r', l=h*l':

(4.3) |ℰ_d^(mn^2)|=sum_(eh=d) sum_(r~R,e|r,gcd(r,h)=1) sum_(l≍L,h|l,mn^2*rl∈𝒜)1 = sum_(eh=d) sum_(r'~R/e) (sum_(f|h,f|r') μ(f))*sum_(l'≍L/h,mn^2*e*r'*h*l'∈𝒜)1 = sum_(efg=d) μ(f)*sum_(r''~R/(ef)) sum_(l'≍L/(fg),mn^2*e*f^2*g*r''*l'∈𝒜)1.

- For any |λ_d|<=1,

(4.4) sum_(m,n) a_m*b_n*sum_(d<γw,d|P(w)) λ_d*|ℰ_d^(mn^2)|=sum_(k∈𝒜)c_k,

with c_k=sum_(efg<γw,efg|P(w)) λ_(efg)*μ(f)*sum_(m,n,r~R/(ef),l≍L/(fg),mn^2*e*f^2*g*r*l=k) a_m*b_n.
- Let E,F,G>=1, EFG<<γw; R_1=R/(EF), L_1=L/(FG); group M(s)=sum_(m~M) a_m*m^(-s)*sum_(e~E,f~F,g~G) λ_(efg)*μ(f)*(e*f^2*g)^(-s), L_1(s)=sum_(l≍L_1) l^(-s), R_1(s)=sum_(r≍R_1) r^(-s).
- For T_0<U<=T and max(R_1,L_1)<=4U, Lemma 2 and mean value theorem give int_(U/2)^U |MR_1L_1(1/2+it)|dt <= (int |M|^2)^(1/2)*(int |R_1|^4)^(1/4)*(int |L_1|^4)^(1/4) << x^(1/4+(1-θ)/2+ε) << x^(1/2-ε)*ℒ^(-A).
- If R_1 or L_1>4U, the same integral << x^(1/2)*ℒ^(-A) as at start of Lemma 3.
- F(s)=sum_(k≍x)c_k*k^(-s)=M(s)R_1(s)L_1(s)*sum_n b_n/n^(2s), on the dyadic subdivisions. Thus int_(T_0)^T |F(1/2+it)|dt << x^(1/2)*ℒ^(-2A)*sum_n |b_n|/n << x^(1/2)*ℒ^(-A), so (3.2).
- In (4.2) first summand equals

(4.5) (y/y_1)*sum_(m,n)a_m*b_n*sum_(d|P(w),d<=γ) μ(d)*|ℱ_d^(mn^2)|+O(y*ℒ^(-A)),

and second equals

(4.6) O((y/y_1)*sum_(m,n)|a_m*b_n|*sum_(γ<=d<γw)|ℱ_d^(mn^2)|)+O(y*ℒ^(-A)).
- sum_(m,n)|a_m*b_n|*sum_(γ<=d<γw)|ℱ_d^(mn^2)| << sum_(m,n)|a_m*b_n|*sum_(γ<=efg<γw,r~R/(ef),l≍L/(fg),mn^2*e*f^2*g*r*l∈ℬ)1 << sum_(m,n)|a_m*b_n|*sum_(γ<=efg<γw,r~R/(ef)) y_1/(mn^2*e*f^2*g*r).
- For e>=γ^(1/3) this << y_1*ℒ^B*sum_(γ^(1/3)<=e<γw,e|P(w))1/e << y_1*ℒ^(-A) by Lemma 7; similarly remaining large factors. Combine (4.5),(4.6) to obtain (4.1).

[p. 16-18] Lemma 15.
- Need (3.2) for c_k(0)=sum_(m~M,r~R,mrl=k) a_m*ψ(rl,z), z=x^ν.
- As in Lemma 12 reduce to c'_k(j)=sum_(mrl=k) a_m*sum_(w<=p_j<...<p_1<z,p_1...p_j|rl,m*p_1...p_(j-1)*p_j^(1/2)<=x^(1-θ)) ψ(rl/(p_1...p_j),w), and c''_k(j) with p_1...p_(j+1)|rl, crossing condition m*p_1...p_(j-1)*p_j^(1/2)<=x^(1-θ)<m*p_1...p_j*p_(j+1)^(1/2), and ψ(rl/(p_1...p_(j+1)),p_(j+1)). Make obvious modifications j=0. [note: source inner ordering condition for c''_k(j) displays p_j rather than p_(j+1).]
- Sum over H⊂{1,...,j}. Put u(H)=prod_(i∈H)p_i, v(H)=prod_(i∉H,i<=j)p_i; choose H so u(H)|r, gcd(r,v(H))=1. Write r'=r/u(H), l'=l/v(H). Thus c'_k(j)=sum_(H,m,p_1,...,p_j,r'~R/u(H),gcd(r',v(H))=1,l',m*r'*p_1...p_j*l'=k) a_m*ψ(r'l',w).
- Replace gcd condition by sum_(K∩H=∅)(-1)^|K|*sum_(u(K)|r')1. With r''=r'/u(K), obtain c'_k(j)=sum_(H,K∩H=∅)(-1)^|K|*sum_(m',n,r'',l',m'*n^2*r''*l'=k) A_(m')*b_n*ψ(r''l',w), r''~R/(u(H)u(K)), where

(4.7) A_(m')=sum_(m,p_i (i∉K),m*prod_(i∉K)p_i=m')a_m; b_n=sum_(p_i (i∈K),u(K)=n)1.
- From (3.25),

(4.8) m'n<=x^(1/2), nr''<<R<<x^(1/2-2ε).

  Hence m'<=x^(1/2), m'n^2*r''<<x^(1-2ε). There are fewer than 2^(2j)<=ℒ^2 possibilities for H,K. Apply Lemma 14 => (3.2) for c'_k(j).
- Analogously c''_k(j-1)=sum_(H,K∩H=∅)(-1)^|K|*sum_(m,w<=p_j<...<p_1<z,r''~R/(u(H)u(K)),l',m*r''*u(K)*p_1...p_j*l'=k) ψ(r''l',p_j), with crossing m*p_1...p_(j-1)^(1/2)<=x^(1-θ)<m*p_1...p_j^(1/2) (the source writes m*p_1...p_(j-1)^(1/2)). [note: a_m is absent in this displayed sum in the paper.]
- Approximate by K=∅ contribution c_k=sum_(H,m,p_1,...,p_j,r'',l',m*r''*p_1...p_j*l'=k) ψ(r''l',p_j), same conditions. |c''_k(j-1)-c_k|<=C_k=sum_(H,K∩H=∅,K!=∅,m',n,r''~R/(u(H)u(K)),l',m'n^2*r''l'=k)|A_(m')|*b_n*ψ(r''l',w).
- Lemma 14 as above: sum_𝒜 C_k=(y/y_1)*sum_ℬ C_k+O(y*ℒ^(-A)); for some H,K, sum_ℬ C_k<<y_1*ℒ^2*sum_(m')|A_(m')|/m'*sum_(r''<x)1/r''*sum_(l'<x)1/l'*sum_(n>w)1/n^2<<y_1*ℒ^(-A).
- Thus suffice (3.2) for c_k; argument is essentially that for c''_k(j) at end of Lemma 12, omitted by authors.

[p. 18-19] Lemma 16.
- By Lemma 12 assume R>=x^((3θ-1)/2-2ε). Lemma 15 with ℰ^(p_1)={rl:r~R,p_1rl∈𝒜} and corresponding ℱ gives (4.8.a) summed over p_1~M.
- Factor r into primes p'_1<=...<=p'_u, all >=x^ν. Then sum_(p_1~M)S(ℰ^(p_1),x^ν)=sum_(p_1~M,p'_1...p'_u~R,x^ν<=p'_1<=...<=p'_u) S(𝒜_(p_1*p'_1...p'_u),x^ν). Split u=1 and u>=2:

(4.10) sum_(p_1~M)S(ℰ^(p_1),x^ν)=sum_(p_1~M,p'_1~R)S(𝒜_(p_1*p'_1),x^ν)+sum_(p_1~M,x^ν<=p'_1<=(2R)^(1/2),p'_1<=p'_2<=...<=p'_u,p'_2...p'_u~R/p'_1) S(𝒜_(p_1*p'_1...p'_u),x^ν).

- Second sum S equals y/y_1 times same ℬ sum + O(y*ℒ^(-A)) by Lemma 12: MR^(1/2)<<x^(1/2) and R/p_1<<x^(1/3)/p_1<<x^(1/3-(2θ-1))<<x^((3θ-1)/2-2ε) since θ>0.524. [note: displayed p_1 in this bound is not primed, despite the factorization variable p'_1.] Remove condition p'_1<=p'_2 as in [3].
- Subtract S from Lemma 15's asymptotic and use (4.10) for ℬ, proving (4.9). [note: p. 19 writes (y/y_1){sum S(ℱ^(p_1),x^ν)-S} although S already denotes the scaled second sum.]

[p. 19-20] Lemma 17.
- M_1*M_3 <= (M_1*M_2*M_3^2)^(1/2)<=x^(1/2); M_2^3<<x/M_1<<x^(2-2θ). If M_2<=x^((3θ-1)/2-2ε), Lemma 12 suffices.
- Otherwise M_1*M_3>M_2>x^(1/4). Apply Lemma 15 to sum_(m_1~M_1,m_3~M_3) a_(m_1)*b_(m_3)*S(ℰ^(m_1*m_3),x^ν) with R=M_2.
- As (4.10), split r's prime factorization into u=1 and u>=2. Sum = sum_(m_1,m_3) a_(m_1)*b_(m_3)*sum_(p'_1~M_2)S(𝒜_(m_1*m_3*p'_1),x^ν)+sum_(m_1,m_3,x^ν<=p'_1<=(2M_2)^(1/2),p'_1<=...<=p'_u,p'_2...p'_u~M_2/p'_1)S(𝒜_(m_1*m_3*p'_1...p'_u),x^ν). [note: source's first display for the unsplit sum has m_1*m_2 rather than m_1*m_3 in subscript; weights absent in second term of split sum and its ℬ analogue.]
- Show asymptotic for second sum by two cases: (i) m_1*m_3*p'_1<=x^(1/2); (ii) m_1*m_3*p'_1>x^(1/2).
- (i) p'_2...p'_u<<M_2*x^(-(2θ-1))<<x^((2-2θ)/3-(2θ-1))<<x^((3θ-1)/2-2ε), since θ>0.524. Apply Lemma 12, m=m_1*m_3*p'_1, n=p'_2...p'_u.
- (ii) Regroup m=m_3*p'_2...p'_u<<m_3*M_2/p'_1<<m_3^2*m_1*M_2*x^(-1/2)<<x^(1/2); n=m_1*p'_1<<m_1*M_2^(1/2)<<x*M_2^(-5/2)<<x^(1-5*(3θ-1)/4+6ε)<<x^((3θ-1)/2-2ε). Apply Lemma 12.
- Subtract the second sum from Lemma 15's asymptotic as in Lemma 16 => (4.10.a).

[p. 20-21] §5. Further asymptotic formulae.
- For h=1, (5.1) evaluates sum_(p_1~L_1,...,p_(l-1)~L_(l-1)) S(𝒜_(p_1...p_(l-1)),p_(l-1)) using Lemma 6, after separating gcd(b_l,P(p_(l-1)))=1 by the earlier argument. For h=2, application to primes in almost all short intervals deferred to another paper.
- Reduce (5.1) to (5.2), then dyadic size classes to (5.4), under (5.3), with bounds (I)_j and (II)_j given in Notation.

[p. 23-25] Lemma 18.
- Since α_j>=(1-θ)/g_j for j>3, have (I)_j for j>3. Eight cases for j=1,2,3. In each, multiply available bounds for |𝒮|*ℒ^(-B) to powers summing to 1, then multiply by prod_j L_j^(h*(σ_j-1)) from (5.4). Terms with exponent 0 omitted below. Use (3.13) to maximize remaining monomials at σ_j=3/4.
- Case (I)_1,(I)_2,(I)_3: define λ by h/(2g_1)+h/(2g_2)+λ*(v/(2g_3)+sum_(j>3)1/(2g_j))=1, so 0<=λ<h by (5.5). Use (I)_1,(I)_2 with exponents h/(2g_1),h/(2g_2); (I)_3 with λv/(2g_3); (I)_j for j>3 with λ/(2g_j). In product of L_j^(σ_j-1) powers, exponent 0 for j<=2, h*(1-k_1/g_1-k_2/g_2)-λv=(h-λ)v at j=3, h-λ at j>3. All nonnegative and (h-λ)v>0, so (5.4) by (5.3).
- Case (I)_1,(II)_2,(I)_3: exponents h/(2g_1),b_1,c_1, and h/(2g_j) for j>3; sum 1 since b_1+c_1=u-h/(2g_1). Then S<<S_1(σ_2,σ_3), where S_1=T^b_1*L_2^(h*(σ_2-1)+g_2*b_1*f(σ_2))*L_3^((-2g_3*c_1+h-hk_1/g_1)*(σ_3-1)+k_2*b_1*f(σ_3)) <= S_1(3/4,3/4), by (3.13) using

(5.13) h/6<=g_2*b_1<=h/2,

(5.14) (-2g_3*c_1+h-hk_1/g_1)/6<=k_2*b_1<=(-2g_3*c_1+h-hk_1/g_1)/2.

  S_1(3/4,3/4)=T^b_1*L_2^(-h/4-g_2*b_1/2)*L_3^(g_3*c_1/2-h/4+hk_1/(4g_1)-k_2*b_1/2)<<ℒ^(-A) by (5.6).
- Case (II)_1,(I)_2,(I)_3: interchange L_1,L_2 (a_2,c_2 for b_1,c_1), use (5.7); authors omit repeated details.
- Case (I)_1,(II)_2,(II)_3: exponents h/(2g_1),b_3,c_3,h/(2g_j) (j>3), b_3+c_3=u-h/(2g_1). S<<S_2(σ_2,σ_3)=T^(u-h/(2g_1))*L_2^(h*(σ_2-1)+g_2*b_3*f(σ_2))*L_3^((h-hk_1/g_1)*(σ_3-1)+(k_2*b_3+g_3*c_3)*f(σ_3))<=S_2(3/4,3/4) since h/6<=g_2*b_3<=h/2 and (h-hk_1/g_1)/6<=k_2*b_3+g_3*c_3<=(h-hk_1/g_1)/2. S_2(3/4,3/4)=T^(u-h/(2g_1))*L_2^(-h/4-g_2*b_3/2)*L_3^(-h/4+hk_1/(4g_1)-k_2*b_3/2-g_3*c_3/2)<<ℒ^(-A) by (5.8).
- Case (II)_1,(I)_2,(II)_3: interchange L_1,L_2 (a_4,c_4 for b_3,c_3), (5.9); authors omit repetition.
- Case (II)_1,(II)_2,(I)_3: exponents a_5,b_5,c_5,h/(2g_j) (j>3), a_5+b_5+c_5=u. S<<S_3(σ_1,σ_2,σ_3)=T^(a_5+b_5)*L_1^(h*(σ_1-1)+g_1*a_5*f(σ_1))*L_2^(h*(σ_2-1)+g_2*b_5*f(σ_2))*L_3^((h-2g_3*c_5)*(σ_3-1)+(k_1*a_5+k_2*b_5)*f(σ_3))<=S_3(3/4,3/4,3/4) by h/6<=g_1*a_5<=h/2, h/6<=g_2*b_5<=h/2, (h-2g_3*c_5)/6<=k_1*a_5+k_2*b_5<=(h-2g_3*c_5)/2.
- S_3(3/4,3/4,3/4)=T^(a_5+b_5)*L_1^(-h/4-g_1*a_5/2)*L_2^(-h/4-g_2*b_5/2)*L_3^(-h/4+g_3*c_5/2-k_1*a_5/2-k_2*b_5/2)<<ℒ^(-A) by (5.10).
- Case (II)_1,(II)_2,(II)_3: exponents a_6,b_6,c_6,h/(2g_j) (j>3), sum 1 since a_6+b_6+c_6=u. S<<S_4(σ_1,σ_2,σ_3)=T^u*L_1^(h*(σ_1-1)+g_1*a_6*f(σ_1))*L_2^(h*(σ_2-1)+g_2*b_6*f(σ_2))*L_3^(h*(σ_3-1)+(k_1*a_6+k_2*b_6+g_3*c_6)*f(σ_3))<=S_4(3/4,3/4,3/4) since h/6<=g_1*a_6<=h/2, h/6<=g_2*b_6<=h/2, h/6<=k_1*a_6+k_2*b_6+g_3*c_6<=h/2. S_4(3/4,3/4,3/4)=T^u*L_1^(-h/4-g_1*a_6/2)*L_2^(-h/4-g_2*b_6/2)*L_3^(-h/4-(k_1*a_6+k_2*b_6+g_3*c_6)/2)<<ℒ^(-A) by (5.11).
- Case (I)_1,(I)_2,(II)_3: c=u-h/(2g_1)-h/(2g_2); use weights h/(2g_1),h/(2g_2),c and h/(2g_j) for j>3. S<<S_5(σ_3)=T^c*L_3^(hv*(σ_3-1)+c*g_3*f(σ_3))<=S_5(3/4) since hv/6<=g_3*c<=hv/2. S_5(3/4)=T^c*L^(-hv/4-c*g_3/2)<<ℒ^(-A) by (5.12). [note: last displayed L lacks subscript 3 in source.] All eight cases yield (5.4).
- [p. 25-26] Application: h=1, (g_1,g_2,g_3,g_4)=(1,2,3,d), d=4 or 5, k_1=k_2=0, u=1-1/(2d).
- b_1+c_1=1/2-1/(2d), c_1=1/6, 1/12<=b_1<=1/4: choose (b_1,c_1)=(1/3-1/(2d),1/6). Similarly (a_2,c_2)=(7/12-1/(2d),1/6).
- b_3+c_3=1/2-1/(2d), 1/12<=b_3<=1/4, 1/18<=c_3<=1/6: choose (b_3,c_3)=(1/3-1/(2d),1/6) or (1/4,1/4-1/(2d)); endpoint of allowed b_3 or c_3.
- a_4+c_4=3/4-1/(2d), 1/6<=a_4<=1/2, 1/18<=c_4<=1/6: choose (a_4,c_4)=(1/2,1/4-1/(2d)) or (7/12-1/(2d),1/6).
- c_5=1/6, a_5+b_5=5/6-1/(2d), 1/6<=a_5<=1/2, 1/12<=b_5<=1/4: choose (a_5,b_5)=(1/2,1/3-1/(2d)) or (7/12-1/(2d),1/4).
- a_6+b_6+c_6=1-1/(2d), 1/6<=a_6<=1/2, 1/12<=b_6<=1/4, 1/18<=c_6<=1/6: choose (a_6,b_6,c_6)=(1/2,1/4,1/4-1/(2d)), (7/12-1/(2d),1/4,1/6), or (1/2,1/3-1/(2d),1/6).
- The (α_1,α_2,α_3,α_4) region for (5.1) is the union of polytopes from these choices.

[p. 26-31] Theorem 1 (completion, §6).
- Use (1.2) with θ=0.525, ν from Lemma 12, ε suppressed. The task is to bound the discarded positive terms in Σ_3.
- Reverse (1.a), e.g. sum_(p,q) S(𝒜_(pq),q)=sum_(p,q) S(𝒜_(pq),(x/(pq))^(1/2))+sum_(p,q,q<r<(x/(pq))^(1/2)) S(𝒜_(pqr),r). This exposes almost-primes for which asymptotics apply. Applying the reverse identity u times loses no more than applying it k times then discarding p_1...p_n*q_1...q_k*h_(k+1) with gcd(h_(k+1),P(q_k))=1 for which no asymptotic is available; translated into integrals, this is (6.a),(6.1). Use k=2,3 in some computations, with (6.b). Rôle-reversals give (6.c).
- (α_1,α_2)∈A iff (1-α_1-α_2,α_2)∈B; similarly E and F. A∪B∪E∪F only count products of 3 primes, so sums over B equal A, over F equal E. Thus

(6.d) Σ_3=2*sum_A S(𝒜_(p_1*p_2),p_2)+2*sum_E S(𝒜_(p_1*p_2),p_2)+sum_C S(𝒜_(p_1*p_2),p_2)+sum_D S(𝒜_(p_1*p_2),p_2).

- Region A: discarding all gives loss ≈0.1971. Apply (1.a): sum_A S(𝒜_(p_1*p_2),p_2)=sum_A S(𝒜_(p_1*p_2),x^(ν(α_1)))-sum_A' S(𝒜_(p_1*p_2*p_3),p_3), A' is resulting region of triples. First sum has asymptotic. For (α_1,α_2,α_3)∈D_1∪D_2 or (α_1+α_3,α_2)∈D_0 or (α_2+α_3,α_1)∈D_0, further straight decomposition possible.
- Remaining A': α_1+α_2>=1/2. Write h~x^α_4 for cofactor counted by S(𝒜_(p_1*p_2*p_3),p_3), then α_4+α_3<=1/2, α_2<=(3θ-1)/2. Rôle-reverse to decompose p_1:
  sum_(p_1,p_2,p_3) S(𝒜_(p_1*p_2*p_3),p_3)=sum_(h,p_2,p_3) S(𝒜_(h*p_2*p_3),(x/(h*p_2*p_3))^(1/2))=sum_(h,p_2,p_3) S(𝒜_(h*p_2*p_3),x^(ν(α_4+α_3)))-sum_(h,p_2,p_3,q) S(𝒜_(h*p_2*p_3*q),q). Authors suppress summation conditions. Further decompositions possible in either straight or reversed terms.
- Loss from A:

(6.e) int_A min(1/(α_1*α_2*(1-α_1-α_2)), (I_1+I_2)/(α_1*α_2)+I_3/α_2) dα_1 dα_2,

I_1=int_(α_vec_3∈U_3\R, α_vec_4∉D*∪G) w(α_vec_4)/(α_3*α_4) dα_3 dα_4;

I_2=int_(α_vec_3∈U_3\R, α_vec_4∈D*\G) min(w(α_vec_4),int_(α_vec_6∈U_6,α_vec_6∉G) w(α_vec_6)/(α_5*α_6) dα_5 dα_6)/(α_3*α_4) dα_3 dα_4;

I_3=int_(α_vec_3∈R) (1/α_3)*ω((1-α_1-α_2-α_3)/α_3)*int_(ν<=α_4<=α_1/2,α_vec_4∉G) w*(α_vec_4)/α_4 dα_4 dα_3.

  Authors omit further decompositions after rôle-reversal and do not consider the six-dimensional region where two further decompositions are possible in this displayed calculation. Numerical result loss A<0.15, A∪B<0.3.
- E: perform two more decompositions. Lemma 16 covers sum_(p_1,p_2) S(𝒜_(p_1*p_2),x^ν). Possibly rôle-reverse before next decomposition; Lemma 17 covers sum_(h,p_2,p_3) S(𝒜_(h*p_2*p_3),x^ν), h over primes or integers coprime to P(p_3). Loss E<0.03; E∪F<0.06; without two-dimensional sieve discard all E∪F, loss <0.0864.
- C: reverse only small part of sum_(α_1,α_2∈C,α_vec_3∈U_3) S(𝒜_(p_1*p_2*p_3),p_3). Straight decomposition if α_1<=0.2875 since α_2+α_3<=(α_1+α_2+2α_3)/2<=1/2. If α_1+α_3<=1/2 then (α_1+α_3,α_2)∈D_0. Otherwise (1-α_1-α_2-α_3)+α_2<=1/2 and reverse to decompose α_1. Loss C<0.21, whereas discarding C gives int_C ω((1-α_1-α_2)/α_2)*dα_1*dα_2/(α_1*α_2^2)>1.
- D: analyse where straight decompositions possible, where reversal essential; p_1 often largest variable. Loss D<0.34, a large saving over trivial estimate. [note: the authors provide no explicit further subregion inequalities or quadrature details for this region.]
- [p. 31] Combine estimates with (1.b),(1.2),(6.d) and long interval prime asymptotic to conclude for all large x,

(6.f) π(x+x^0.525)-π(x) >= (x^0.525/log x)*(1-0.3-0.06-0.21-0.34)=9*x^0.525/(100 log x).

  The positive lower bound establishes the existence of primes in the stated short intervals. [note: source writes this concluding estimate for the forward interval, while Theorem 1 is stated for the backward interval; ε was suppressed in §6, and the conversion is not separately developed.]

## Computations

[p. 3] For θ=0.525, ν>=0.05, p_1<=x^(1/10) and n=8: loss <0.000002*y/ℒ by the factorial bound in (1.d).

[p. 25-30] Numerical loss evaluation: θ=0.525, ignoring ε in region descriptions; compute Buchstab integrals over polygons A-F and their iterated subregions. Use polytopes from Lemma 18 (h=1, d=4,5), Lemmas 9,12,13,16,17 to exclude asymptotic regions, (6.1) at k=2 or 3 for some estimates, (6.b), role reversals and minimum of direct/reversed loss in (6.e). Integrals up to six dimensions. Estimates supplied by the source:

| Region | Trivial loss if supplied | Upper bound after decomposition |
|---|---:|---:|
| A | ≈0.1971 | <0.15 |
| A∪B | twice A | <0.3 |
| E | — | <0.03 |
| E∪F | <0.0864 without two-dimensional sieve | <0.06 |
| C | >1 | <0.21 |
| D | — | <0.34 |

[p. 31] Sum of loss upper bounds 0.3+0.06+0.21+0.34=0.91; the source concludes (6.f), coefficient 9/100. No explicit x_0, quadrature software, precision, mesh, error certification, intermediate numerical data, or runtime is specified. The source does not give enough numerical implementation detail to independently reproduce all four reported losses from the paper alone; (6.e) is the most explicit region calculation. [omitted by authors: further decompositions following rôle-reversal and consideration of the six-dimensional region where two further decompositions are possible in (6.e), p. 30; detailed C and D loss integrals and evaluation steps not supplied, p. 30.]

## Remarks

[p. 1-4] x_0 could in principle be computed effectively. Watt's theorem and more accurate six-dimensional integrals account for much of the improvement from θ=0.535 in [1]; the two-dimensional sieve and rôle-reversals would matter more at θ=0.53 than at θ=0.525. Further decomposition generally helps by creating more regrouping options and making residual integrals small; not necessarily so after rôle-reversal (see (1.c)-(1.d)).

[p. 20-21] h=2 in (5.1) is intended for future work on primes in almost all short intervals.
[p. 29-31] At θ=0.525 the gains from reversing variables and the two-dimensional sieve are relatively small; at θ=0.53 they would be much more significant. As θ decreases further, the savings from A,B,E,F become negligible and C,D contributions rise rapidly, resulting in a trivial lower bound.

## Cites

[p. 1-31]
- [1] Baker and Harman 1996: previous exponent 0.535, parallel Buchstab decompositions, Buchstab integrals, prior sieve asymptotics.
- [2] Baker, Harman and Pintz 1997: Dirichlet polynomial sup and mean-value estimates (Lemma 5, (3.3)); Lemmas 11,12 for (3.2) and Lemma 8; Theorem 4 for Lemma 9.
- [3] Baker, Harman and Rivat 1995: Lemma 1, use of Perron's formula to separate variables.
- [4] Harman 1983; [5] Harman 1996: sieve method.
- [6] Heath-Brown 1982: decomposition identity, Lemma 1.
- [7] Heath-Brown 1988: Lemma 15, truncated inclusion-exclusion.
- [10] Titchmarsh 1986: Theorem 4.13, zeta-factor reflection.
- [11] Watt 1995: mixed fourth moment, Lemmas 4.2,4.8 and main theorem proof.
