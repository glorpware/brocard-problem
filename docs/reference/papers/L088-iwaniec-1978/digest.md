L088 | pp 1-19 of 19 | done

# Almost-primes represented by quadratic polynomials

## Results

[p. 3] Theorem. Let G(n)=an^2+bn+c be irreducible, with a>0 and c ≡ 1 (mod 2). Infinitely many integers n have G(n) with at most two prime factors (counted with multiplicity). For sufficiently large x,

(1) |{n<=x; G(n)=P_2}| > (1/77) Γ_G x/log x.

The proof is given for G(n)=n^2+1; the general case is described as similar, not proved separately.

## Notation

[p. 2] PDF p. 1 is the library cover; pp. 2-19 are printed pp. 171-188.
- P_r: integer with at most r prime factors counted with multiplicity. p always denotes a prime in prime sums/products. g=deg G; ρ(d) counts roots G(n) ≡ 0 (mod d); ρ is multiplicative.
- Γ_G=(1/g) prod_p (1-ρ(p)/p)(1-1/p)^(-1). Bateman-Horn's conjectural count is |{n<=x; G(n)=p}| ~ Γ_G x/log x for irreducible integer G of positive leading coefficient without a fixed prime divisor. The quadratic case is Hardy-Littlewood's conjecture F.
- log^+ t=max(0,log t); Richert's earlier weights w(a)=1-λ sum_(p|a) log^+(y/p)/log y.

[p. 3-6]
- p_n: least prime factor of n; ω(n): number of distinct prime divisors. For x>2, p<x, p|n, define ω_p(n) by cases: 1-log p/log x if p=p_n; log p_n/log x if p>p_n and p<x^(1/2); 1-log p/log x if p>p_n and p>=x^(1/2).
- 2<=λ<3; w(n)=1-(1/(3-λ)) sum_(p|n,p<x) ω_p(n).
- A={n^2+1; n<=x} (calligraphic A in paper), λ=2; P(z)=prod_(p<z) p; A_q={a∈A; a ≡ 0 (mod q)}. S(A_q,u)=|{a∈A_q; (a,P(u))=1}|. Similarly B_d and S(B,z) for a finite sequence B, with multiplicities.
- W*(A,z)=sum*_(a∈A,(a,P(z))=1) w(a), star restricting to square-free a; W(A,z) is the same sum without star.
- X>0: main-term parameter independent of d; r(B;d)=|B_d|-ρ(d)X/d; for A, X=x. V(z)=prod_(p<z)(1-ρ(p)/p). C=0.577... Euler constant. F,f: upper and lower linear-sieve functions, defined in Lemma 2.
- B(x;m,N)=sum_(n<N,(n,m)=1) b_n r(A;mn) for real |b_n|<=1, b_n=0 unless n is square-free. B(x;m,N) is unrelated to the sequence B. The bilinear remainder is R(B;M,N).

[p. 8-10]
- (u,v)=gcd(u,v), [u,v]=lcm(u,v); φ Euler totient, μ Möbius or a specified residue class, d(q) divisor count. χ_4: character mod 4; e(t)=exp(2πit); r-bar in r-bar/s or a congruence mod s means r*r-bar ≡ 1 (mod s). For G(n)=n^2+1, ρ(m)=sum_(a|m) χ_4(a) on the square-free support; the divisor-sum identity used in the main-term calculation is as printed (see proof of Lemma 4).
- A(q)=(φ(q)/q)^2/(2,q) (ordinary A, not sequence A). P(M_1,M;q,d,μ,ω,α,β): count in Lemma 4. ℳ(x;M,N), Y(m), W(x;M,N), V(x;M,N), U(M,N) defined below; W,V with these arguments are not the weighted sum and sieve product.

## Proofs

### 1. Introduction and statement of results; theorem reduction

[p. 3] The theorem is (1). The proof combines a new Richert weight [5], two methods of Hooley [8,10] and a factorized linear-sieve remainder [11], then estimates the resulting weighted sum (§§2-6).

### 2. A new weighted sum of Richert

[p. 4] Lemma 1. If n<=x^λ and w(n)>0 then n has at most two distinct prime factors (x>2, 2<=λ<3 as above).

- If n has at least two distinct prime factors <x^(1/2), then w(n)<=1-(1-log p_n/log x+log p_n/log x)/(3-λ)=(2-λ)/(3-λ)<=0 <= weight definition.
- Otherwise there is at most one such prime and w(n)=1-(1/(3-λ)) sum_(p|n) log^+(x/p)/log x <= 1-(ω(n)-log n/log x)/(3-λ) <= (3-ω(n))/(3-λ) <= n<=x^λ.
- Thus w(n)>0 => ω(n)<=2.

[p. 4-5] Application to the theorem.
- For any finite sequence A of positive integers a<=x^λ and z<=x^(1/2), |{a∈A; a=P_2}|>=W*(A,z) <= Lemma 1, square-free support and w(a)<=1.
- Specialize to A={n^2+1;n<=x}, λ=2. [note: the preceding hypothesis is a<=x^λ, but the stated specialization can have n^2+1>x^2 at the endpoint.]
- sum_(a∈A,(a,P(z))=1,a non-square-free) 1 <= sum_(z<=p<=xz^(-1/2)) sum_(n<=x,n^2+1 ≡ 0 (mod p^2)) 1 <= sum_(z<=p<=xz^(-1/2)) 2(xp^(-2)+1)<=4xz^(-1/2) <= the paper's square-factor count.
- Aim, for sufficiently large x and suitable z:

(2) W(A,z) > (1/77) Γ_G x/log x.

- W(A,z)=S(A,z)-sum_(z<=p<x) sum_(a∈A_p,(a,P(z))=1) ω_p(a) <= definitions (λ=2).
- The double sum equals sum_(z<=p<x^(1/2)) (1-log p/log x) S(A_p,p) + sum_(z<=p_1<p<x^(1/2)) (log p_1/log x) S(A_(pp_1),p_1) + sum_(x^(1/2)<=p<x) (1-log p/log x) S(A_p,z).
- (3.a) sum_(z<=p_1<p) S(A_(pp_1),p_1)=S(A_p,z)-S(A_p,p) <= Buchstab identity.
- Add and subtract (log p/log x) in the middle sum and use (3.a):

(3) W(A,z)=S(A,z)+sum_(z<=p<x^(1/2)) sum_(z<=p_1<p) (log(p_1/p)/log x) S(A_(pp_1),p_1) -sum_(z<=p<x^(1/2)) [(1-2 log p/log x)S(A_p,p)+(log p/log x)S(A_p,z)] -sum_(x^(1/2)<=p<x) (1-log p/log x) S(A_p,z).

- Ordinary linear-sieve bounds are insufficient; improve S(A_q,z) individually and S(A_q,u) on average. Direct use of Hooley's dispersion method [10] would give an improvement for almost all q only in x^(14/15)<q<x; use it in combination with the factorized remainder.

### 3. A new form of the error term in the linear sieve

[p. 5-6] Suppose |B_d| has main term (ρ(d)/d)X, 0<=ρ(p)<p, ρ multiplicative and for 2<=w<z and a constant K>=1,

(4.a) prod_(w<=p<z)(1-ρ(p)/p)^(-1) <= (log z/log w)(1+K/log w).

Lemma 2. Let z>=2, M>=2, N>=2. For any η>0,
- S(B,z)<=V(z)X{F(s)+E}+2^(η^(-7)) R(B;M,N);
- S(B,z)>=V(z)X{f(s)-E}-2^(η^(-7)) R(B;M,N);
where s=log(MN)/log z, E ≪ ηs^2 e^K+η^(-8)e^(K-s)(log(MN))^(-1/3), and V(z)=prod_(p<z)(1-ρ(p)/p). The continuous functions F(s), f(s) solve:
- sf(s)=0 for 0<s<=2;
- sF(s)=2e^C for 0<s<=3;
- (sf(s))'=F(s-1) for s>2;
- (sF(s))'=f(s-1) for s>3;
C=0.577... is Euler's constant. The remainder is

(4) R(B;M,N)=sum_(m<M,n<N,mn|P(z)) a_m b_n r(B;mn),

where r(B;d)=|B_d|-(ρ(d)/d)X, and |a_m|,|b_n|<=1, depending at most on M,N,z,η.
- Proof: [11], quoted without proof.
- Need R(B;M,N)=o(V(z)X); bilinear treatment may allow greater MN than the conventional R(B;MN)=sum_(d<MN,(d,P(z))=1) |r(B;d)|.

### 4. Estimation of the error term R(A;M,N)

[p. 6-7] B(x;m,N) as in Notation, |b_n|<=1, real, supported on square-free n.

Proposition 1. Let M<x and ε>0. Then
sum_(M<m<2M) B(x;m,N)^2 ≪ (1+N^(7/2) M^(-5/4)x)x^(1+ε),
with implied constant depending on ε.

Corollary. For any ε>0,
sum_(m<x^(1-4ε)) |sum_(n<x^(1/15-ε),(n,m)=1) b_n r(A;mn)| ≪ x^(1-ε),
with implied constant depending on ε.
- Set N=x^(1/15-ε); sufficient for every M<x^(1-4ε) to show sum_(M<m<2M)|B(x;m,N)| ≪ x^(1-3ε/2) <= dyadic subdivision.
- If M<x^(14/15-ε), use |B(x;m,N)|<=ρ(m) sum_(n<N)ρ(n) ≪ ρ(m)N.
- If x^(14/15-ε)<=M<x^(1-4ε), Proposition 1 and Cauchy-Schwarz give sum_(M<m<2M)|B(x;m,N)| ≪ {(Mx)^(1/2)+N^(7/4)M^(-1/8)x} x^(ε/8) ≪ x^(1-3ε/2).

Remark. Previous treatment with Friedlander [4] uses Hooley's [8] exponential-sum method (Lemmas 5,6); more detailed analysis gives

(5) R(A;M,N) ≪ {N^(-1/2)+(N^5 M^(-1))^(1/8)+(x^4 N M^(-5))^(1/12)} MN x^ε.

The method of Motohashi [16] can also yield useful results. [note: the reference list assigns Motohashi to [15], Rademacher to [16]. No proof of (5) supplied.]

[p. 7-8] Proposition 1, setup:
- By the multiplicativity of ρ,

(6) B(x;m,N)=sum_(n<N,(n,m)=1)b_n |A_(mn)| - (ρ(m)/m)x sum_(n<N,(n,m)=1)b_n ρ(n)/n.

- First sum in (6)=sum_(0<v<m,v^2+1 ≡ 0 (mod m)) sum_(n<N,(n,m)=1)b_n sum_(k<x,k ≡ v (mod m),k^2+1 ≡ 0 (mod n))1.
- Approximate the inner two sums for each v by

(7) (x/m) sum_(n<N,(n,m)=1)b_n ρ(n)/n=(x/m)Y(m).

- Define ℳ(x;M,N) as the sum over M<m<2M and 0<v<m, v^2+1 ≡ 0 (mod m), of {sum_(n<N,(n,m)=1)b_n sum_(k<x,k ≡ v (mod m),k^2+1 ≡ 0 (mod n))1 - (x/m)Y(m)}^2.
- Expand the square: sum over the same m,v of [sum_(n_1,n_2<N,(n_1 n_2,m)=1)b_(n_1)b_(n_2) sum_(k_1,k_2<x,k_1 ≡ k_2 ≡ v (mod m),k_1^2+1 ≡ 0 (mod n_1),k_2^2+1 ≡ 0 (mod n_2))1 - 2(x/m)Y(m) sum_(n<N,(n,m)=1)b_n sum_(k<x,k ≡ v (mod m),k^2+1 ≡ 0 (mod n))1 + ((x/m)Y(m))^2].

(8) ℳ(x;M,N)=W(x;M,N)-2x V(x;M,N)+x^2 U(M,N).
[note: the label (8) is referenced later; not visibly printed alongside this display.]

[p. 8] Lemma 4. Let q be square-free, d|q, 2∤d, (μ,d)=1, ω^2+1 ≡ 0 (mod d). Let M<M_1<2M and 0<=α<β<1. Let P(M_1,M;q,d,μ,ω,α,β) count all integer pairs m,Ω satisfying
- M<m<M_1, (m,q)=1, m ≡ μ (mod d);
- αmq<=Ω<βmq, Ω^2+1 ≡ 0 (mod mq), Ω ≡ ω (mod d).
For any ε>0,

P(M_1,M;q,d,μ,ω,α,β)=(π/4)(β-α)(M_1-M)ρ(q/d)A(q)/φ(d)+O((qM)^(3/4+ε)),
where A(q)=(1/(2,q))(φ(q)/q)^2.

Corollary 1. Let qq_1 be square-free, ρ(qq_1)!=0, M<M_1<2M, 0<=α<β<1. For any ε>0,
sum_(M<m<M_1,(m,qq_1)=1,αmq<=Ω<βmq,Ω^2+1 ≡ 0 (mod mq))1
=(π/4)(β-α)(M_1-M)ρ(q)A(qq_1)+O((qq_1 M)^(3/4+ε)).
- Proof: the paper writes the sum as P(M_1,M;1,1,1,α,β)/ρ(q_1) <= Lemma 4. [note: as printed this has one fewer parameter than Lemma 4, and no explicit qq_1; preserved rather than repaired.]

[p. 9] Corollary 2. Let q be square-free with ρ(q)!=0, M<M_1<2M. For any ε>0,
sum_(M<m<M_1,(m,q)=1)ρ(m)=(π/4)(M_1-M)A(q)+O((qM)^(3/4+ε)).
- The sum is P(M_1,M;q,1,1,1,0,1)/ρ(q) <= Lemma 4. [note: the stated bound β<1 of Lemma 4 is used at β=1.]

Lemma 5. There is a one-to-one correspondence between roots Ω mod D of Ω^2+1 ≡ 0 (mod D) and pairs (r,s) with D=r^2+s^2, (r,s)=1, |r|<s. It is
Ω=(r-bar/s)(r^2+s^2)-r/s.
- Lagrange's result, [20], Article 86; no proof given.

Lemma 6. If h,s are integers and 0<r_2-r_1<2s, then
sum_(r_1<r<r_2,(r,s)=1,r ≡ λ (mod Λ)) e(h*r-bar/s) ≪ s^(1/2+ε)(h,s)^(1/2),
with implied constant depending on ε.
- Hooley [8], Lemma 3, consequence of Weil's Kloosterman-sum bound.

Lemma 7. Let 2Δ<β-α<1-2Δ and ψ(t) be the characteristic function of [α,β) mod 1. There exist A(t),B(t) satisfying |ψ(t)-A(t)|=B(t), with absolutely convergent Fourier series
A(t)=β-α+sum_(h!=0) A_h e(ht),
B(t)=Δ+sum_(h!=0) B_h e(ht),
where |A_h|,|B_h|<=min(1/|h|,Δ^(-2)/|h|^3)=C_h.
[p. 10] Proof: the source supplies a diagram only: A(t) rises from 0 at α-Δ to 1 at α+Δ through 1/2 at α, stays 1 through β-Δ, then falls through 1/2 at β to 0 at β+Δ. B(t) is zero outside the two transition intervals and is drawn as two smooth bumps of height 1/2 at α,β. [note: no analytic formula for the curves or derivation of the Fourier bounds is supplied.]

[p. 10-11] Proof of Lemma 4.
- Apply Lemma 7. P(M_1,M;q,d,μ,ω,α,β)=(β-α) sum 1 + O{ρ(q)ΔM+sum_(h!=0) C_h |sum e(hΩ/(mq))|}, both inner sums over M<m<M_1,(m,q)=1,m ≡ μ (mod d),0<=Ω<mq,Ω^2+1 ≡ 0 (mod mq),Ω ≡ ω (mod d).
- Main term count: ρ(q/d) sum_(M<m<M_1,(m,q)=1,m ≡ μ (mod d))ρ(m) <= d|q,(d,mq/d)=1,(μ,d)=1.
- Split into divisor pairs ab=m at a<=M^(1/2). Count =
ρ(q/d) sum_(a<=M^(1/2),(a,q)=1) χ_4(a) sum_(M/a<b<M_1/a,(b,q/d)=1,b ≡ μ*a-bar (mod d))1
+ρ(q/d) sum_(b<2M^(1/2),(b,q)=1) sum_(max(M/b,M^(1/2))<a<M_1/b,a ≡ μ*b-bar (mod d),(a,q/d)=1)χ_4(a).
- The count equals ρ(q/d) sum_(a<=M^(1/2),(a,q)=1) χ_4(a){φ(q/d)(M_1-M)/(aq)+O(d(q))}+O(ρ(q)M^(1/2)).
- Hence it equals ρ(q/d)φ(q/d)(M_1-M)/q * L(1,χ_4) prod_(p|q)(1-χ_4(p)/p)+O(ρ(q)M^(1/2)), yielding required main term after multiplication by β-α.
- [note: this main-term argument uses the divisor sum for ρ(m); the formula sum_(a|m)χ_4(a) on general m is not explicitly justified in the paper. Lemma 4 is retained as stated.]
- Exponential term: remove (m,q)=1 by Möbius inversion; put D=mq. sum_(m,Ω)e(hΩ/(mq))=sum_(l|q/d) μ(l) sum_(qM<D<qM_1,D ≡ 0 (mod lq),D ≡ μq (mod dq),0<=Ω<D,Ω^2+1 ≡ 0 (mod D),Ω ≡ ω (mod d))e(hΩ/D).
- By Lemma 5, D=r^2+s^2,(r,s)=1,|r|<s and the congruence conditions become r^2+s^2 ≡ 0 (mod lq), r^2+s^2 ≡ μq (mod dq), r+ωs ≡ 0 (mod d).
- Thus the paper bounds sum_(D,Ω)e(hΩ/D) by d(q) sum_((qM/2)^(1/2)<s<(2qM)^(1/2)) sup_(r_1,r_2,λ,Λ) |sum_((r,s)=1,r_1<r<r_2,r ≡ λ (mod Λ)) e(h*r-bar/s-hr/(s(r^2+s^2)))|. Supremum over integer r_1,r_2,λ,Λ with 0<r_2-r_1<2s.
- Lemma 6 and partial summation: sum_(D,Ω)e(hΩ/D) ≪ (1+h/(qM))(qM)^(1/4+ε) sum_(s<(2qM)^(1/2))(h,s)^(1/2) ≪ (1+h/(qM))(qM)^(3/4+ε)d(h). Implied constant depends on ε; same for sum_(m,Ω)e(hΩ/(qm)).
- sum_(h!=0) C_h(1+h/(qM))d(h) ≪ (1+1/(ΔqM))(log Δ)^2 <= C_h<=min(1/|h|,Δ^(-2)|h|^(-3)).
- Set Δ=1/(qM), giving Lemma 4. [note: h is written without absolute value in the bound and weighted sum; Lemma 7's transition-width condition is not revisited.]

[p. 11] Proposition 1, estimation of U(M,N).
- U(M,N)=sum_(M<m<2M) sum_(0<=v<m,v^2+1 ≡ 0 (mod m)) m^(-2) sum_(n_1,n_2<N,(n_1 n_2,m)=1) b_(n_1)b_(n_2)ρ(n_1)ρ(n_2)/(n_1 n_2) <= (7),(8).
- Rearrange: U=sum_(n_1,n_2<N)b_(n_1)b_(n_2)ρ(n_1)ρ(n_2)/(n_1 n_2) sum_(M<m<2M,(m,n_1 n_2)=1)ρ(m)/m^2.
- Inner sum=(π/8)A(n_1 n_2)M^(-1)+O((n_1 n_2 M)^(3/4+ε)M^(-2)) <= Corollary 2 of Lemma 4 and partial summation.

(9) U(M,N)=(π/8)M^(-1) sum_(n_1,n_2<N)b_(n_1)b_(n_2)ρ(n_1)ρ(n_2)/(n_1 n_2) A(n_1 n_2)+O(M^(-2)(N^2 M)^(3/4+ε)).

[p. 11-13] Estimation of V(x;M,N).
- From (7),(8), V=sum_(M<m<2M,0<=v<m,v^2+1 ≡ 0 (mod m)) (1/m)(sum_(n_1<N,(m,n_1)=1)b_(n_1) sum_(k<x,k ≡ v (mod m),k^2+1 ≡ 0 (mod n_1))1)(sum_(n_2<N,(n_2,m)=1)b_(n_2)ρ(n_2)/n_2).
- Rearrange V=sum_(n_1,n_2<N)b_(n_1)b_(n_2)(ρ(n_2)/n_2) S(n_1,n_2;x,M), S=sum_(Θ_(n_1,n_2))1/m; Θ: M<m<2M,(m,n_1 n_2)=1,0<=v<m,v^2+1 ≡ 0 (mod m),k<x,k ≡ v (mod m),k^2+1 ≡ 0 (mod n_1).
- Set k=v+ml, integer 0<=l<x/M. Conditions become

(10) M<m<min(2M,(x-v)/l), (m,n_1 n_2)=1, 0<=v<m, v^2+1 ≡ 0 (mod m), (ml+v)^2+1 ≡ 0 (mod n_1).

- Replace (x-v)/l by x/l because 0<=v<m. Total error less than

(11) sum_(n_2<N) (ρ(n_2)/n_2) sum_(1<=l<x/M) sum_((x-2M)/l<m<x/l) m^(-1) sum_(0<=v<m,v^2+1 ≡ 0 (mod m)) sum_(n_1|(ml+v)^2+1)1 ≪ x^ε.

- Call modified sum S*. Let c ≡ l (mod n_1), 0<=c<n_1, Ω=cm+v. Then cm<=Ω<(c+1)m, Ω^2+1 ≡ 0 (mod mn_1).
- S*=sum_(l<x/M) sum_(M<m<min(2M,x/l),(m,n_1 n_2)=1,cm<=Ω<(c+1)m,Ω^2+1 ≡ 0 (mod mn_1))m^(-1).
- By Corollary 1 of Lemma 4 and partial summation the displayed first expression for S* is sum_(l<x/M) (π/4)(ρ(n_1)/n_1)A(n_1 n_2){log(min(2,x/(lM)))+O(M^(-1)(n_1 n_2 M)^(3/4+ε))}; the next expression is

(12) S*(n_1,n_2;x,M)=(π/8)(x/M)(ρ(n_1)/n_1)A(n_1 n_2)+O((ρ(n_1)/n_1){log x+(x/M^2)(n_1 n_2 M)^(3/4+ε)}).

- (11),(12) give

(13) V(x;M,N)=(π/8)(x/M) sum_(n_1,n_2<N)b_(n_1)b_(n_2)ρ(n_1)ρ(n_2)/(n_1 n_2) A(n_1 n_2)+O(x^ε)+O(xM^(-2)(N^2 M)^(3/4+ε)).

[note: Corollaries 1 and 2 have square-free hypotheses, whereas n_1 n_2 in (9),(12),(13) need not be square-free; the paper uses these expressions as written. The first line of (12) groups the error with its leading factor; no change made. The expressions with l=0 are not separately explained.]

[p. 13-15] Estimation of W(x;M,N).
- From (8), rearrange:

(14) W(x;M,N)=sum_(n_1,n_2<N)b_(n_1)b_(n_2) sum_(Φ_(n_1,n_2))1=sum_(n_1,n_2<N)b_(n_1)b_(n_2)T(n_1,n_2;x,M).

- Φ conditions: M<m<2M,(m,n_1 n_2)=1,0<=v<m,v^2+1 ≡ 0 (mod m),k_1,k_2<x,k_1 ≡ k_2 ≡ v (mod m),k_1^2+1 ≡ 0 (mod n_1),k_2^2+1 ≡ 0 (mod n_2).
- Put k_i=ml_i+v,l_1,l_2<x/M. Conditions become

(15) M<m<min(2M,(x-v)/l_1,(x-v)/l_2),(m,n_1 n_2)=1,0<=v<m,v^2+1 ≡ 0 (mod m),(ml_1+v)^2+1 ≡ 0 (mod n_1),(ml_2+v)^2+1 ≡ 0 (mod n_2).

[note: (15) is referenced on p. 14; the number is not visibly printed on p. 13.]
- Replace x-v by x; total error less than 2 sum_(l_1<=l_2<x/M) sum_((x-2M)/l_2<m<x/l_2) sum_(0<=v<m,v^2+1 ≡ 0 (mod m)) sum_(n_1|(ml_1+v)^2+1,n_2|(ml_2+v)^2+1)1 ≪ x^(1+ε).
- Denote modified sum by T*. Let c solve c ≡ l_1 (mod n_1/(n_1,n_2)), c ≡ l_2 (mod n_2/(n_1,n_2)), c ≡ l_1 (mod (n_1,n_2)), 0<=c<[n_1,n_2].
- Ω=cm+v implies cm<=Ω<(c+1)m and Ω^2+1 ≡ 0 (mod m[n_1,n_2]).
- Solubility of (15) implies l_1 ≡ l_2 (mod (2,n_1,n_2)), so d=(n_1,n_2)/(n_1,n_2,l_1-l_2) is odd. The congruences mod n_1,n_2 imply v ≡ -m(l_1+l_2)/2 (mod d), (m(l_1-l_2)/2)^2+1 ≡ 0 (mod d).
- If μ=m mod d then (μ(l_1-l_2)/2)^2+1 ≡ 0 (mod d), Ω ≡ ω (mod d), ω=(c-(l_1+l_2)/2)μ=((l_1-l_2)/2)μ.
- Thus T*=sum_(l_1,l_2<x/M,l_1 ≡ l_2 (mod (2,n_1,n_2))) sum_μ sum_(M<m<min(2M,x/l_1,x/l_2),(m,n_1 n_2)=1,m ≡ μ (mod d),Ω ≡ ω (mod d),cm<=Ω<(c+1)m,Ω^2+1 ≡ 0 (mod m[n_1,n_2]))1, with μ as just specified.
- Inner sum is P(M_1,M;q,d,μ,ω,α,β) for M_1=min(2M,x/l_1,x/l_2),q=[n_1,n_2],α=c/q,β=(c+1)/q.
- Lemma 4 => T*=sum_(l_1,l_2<x/M,l_1 ≡ l_2 (mod (2,n_1,n_2))) ρ(d){(π/(4q))ρ(q/d)A(q)/φ(d) [min(2M,x/l_1,x/l_2)-M]+O((qM)^(3/4+ε))}.
- Separate diagonal and use symmetry:

(16) T*(n_1,n_2;x,M)=(π/2) [ρ([n_1,n_2])/(n_1 n_2)] [A(n_1 n_2)/φ(n_1,n_2)] sum_(l_1<l_2<x/M,l_1 ≡ l_2 (mod (2,n_1,n_2))) φ((n_1,n_2,l_1-l_2))[min(2M,x/l_2)-M]+O(((n_1,n_2)/(n_1 n_2))ρ(n_1 n_2)x)+O((x/M)^2(n_1 n_2 M)^(3/4+ε)).

- Write φ=ψ*1; ψ(p)=p-2. Then sum_(0<l_1<l_2,l_1 ≡ l_2 (mod (2,n_1,n_2))) φ((n_1,n_2,l_1-l_2))=sum_(t|(n_1,n_2)) ψ(t) sum_(0<l_1<l_2,l_1 ≡ l_2 (mod (2,n_1,n_2)t))1=sum_(t|(n_1,n_2)) ψ(t){l_2/((2,n_1,n_2)t)+O(1)}.

(17) The last sum = [d((n_1,n_2))/(2,n_1,n_2)] [φ((n_1,n_2))/(n_1,n_2)] l_2 + O(φ((n_1,n_2))).

(18) sum_(l_2<x/M) l_2[min(2M,x/l_2)-M]=x^2/(4M)+O(x).

- Use (16)-(18) and the displayed identity ρ(n_1,n_2)d((n_1,n_2))/(2,n_1,n_2)=ρ(n_1)ρ(n_2). [note: ρ(n_1,n_2) is printed without lcm brackets, in contrast to ρ([n_1,n_2]) in (16); kept.]
- Obtain T*=(πx^2/(8M))ρ(n_1)ρ(n_2)/(n_1 n_2) A(n_1 n_2)+O((ρ(n_1 n_2)/(n_1 n_2))(n_1,n_2)x)+O((x/M)^2(n_1 n_2 M)^(3/4+ε)).
- Reinsert in (14) with the replacement error:

(19) W(x;M,N)=(π/8)(x^2/M) sum_(n_1,n_2<N)b_(n_1)b_(n_2)ρ(n_1)ρ(n_2)/(n_1 n_2) A(n_1 n_2)+O(x^(1+ε))+O((x/M)^2 N^2(N^2 M)^(3/4+ε)).

[p. 16] Conclusion of Proposition 1:
- Insert (9),(13),(19) in (8): all leading terms cancel, so

(20) ℳ(x;M,N) ≪ (x+N^(7/2)M^(-5/4)x^2)x^ε,

with implied constant depending on ε.
- Proposition 1 <= (6),(8),(20), Cauchy-Schwarz and ρ(m)≪m^ε.
- If Hooley's Hypothesis R about incomplete Kloosterman-Ramanujan sums [9] holds, the exponent 1/15 in the corollary can be increased to 1/9.

### 5. Estimation of the sifting functions

[p. 16] Proposition 2. Let y=x^(16/15), 0<γ<1/2, z=x^γ, z<=z_q<x^(1/2), 0<=c_q<=1. For any ε>0 and x>x_0(ε,γ),
sum_(q<x^(1-ε),(q,P(z_q))=1)c_q S(A_q;z_q)
< V(z)x{sum_(q<x^(1-ε),(q,P(z_q))=1) c_q (ρ(q)/q) F(log(y/q)/log z_q) (log z/log z_q) + O_γ(ε)}.
A similar lower bound holds with F(s) replaced by f(s).

- For 1<=Q<x^(1-ε), z<=Z<x^(1/2), define H(Q,Z)={q: Q<=q<2Q,Z<=z_q<2Z,(q,P(z_q))=1}.
- For q∈H(Q,Z), apply Lemma 2 to B=A_q, X=(ρ(q)/q)x; r(B;d)=r(A_q;d)=r(A;qd) for d|P(Z).
- For arbitrary η>0,M>1,N>1,MN>c(γ,η), with implied constant of O(η) depending at most on γ,

(21) S(A_q,z_q)<=S(A_q,Z)<V(Z)(ρ(q)/q)x{F(log(MN)/log Z)+O(η)}+2^(η^(-10)) sum_(m<M,m|P(Z)) |sum_(n<N,(m,n)=1)b_n r(A;qmn)|.

- Choose M=x^(1-ε)/Q,N=x^(1/15-ε).

[p. 17]
- Multiply (21) by c_q and sum over H(Q,Z). Obtain sum_(q∈H)c_q S(A_q,z_q)< (sum_(q∈H)c_qρ(q)/q)V(Z)x{F(log(y/Q x^(2ε))/log Z)+O(η)}+O_ε(2^(η^(-10))x^(1-ε)) <= Corollary of Proposition 1 for the last error. [note: y/Q x^(2ε) is printed with a slash and no parentheses; the chosen MN fixes its intended grouping.]
- V(Z)=V(z)(log z/log z_q)(1+O(1/log z)); F(log(y/Q x^(2ε))/log Z)=F(log(y/q)/log z_q)+O_γ(ε).
- All q are covered by fewer than 4(log x)^2 disjoint classes H(Q,Z). Sum the preceding bounds to get Proposition 2; lower analogue stated with f.

### 6. Estimation of W(A,z)

[p. 17] Final proof of the theorem.
- Use Proposition 2 in (3) except for

(22) sum_(x^(1-ε)<=p<x)(1-log p/log x)S(A_p,z).

- S(A_p,z)≪x/(p log(x/p)), so (22)=O(εx/log x).
- Partial summation replacing prime sums by integrals gives, with α=16/15, z=x^γ, ε>0 arbitrary and x>x_0(ε,γ),

W(A,z)>V(z)x{ f(α/γ)
+ int_(u=γ)^(1/2) int_(t=γ)^u (u-t)(γ/t) f((α-u-t)/t) (du/u)(dt/t)
- int_γ^(1/2) [(1-2u)(γ/u)F((α-u)/u)+u F((α-u)/γ)] du/u
- int_(1/2)^1 (1-u) F((α-u)/γ) du/u - ε }
=V(z)x{W-ε}.

[note: the first double sum in (3) has log(p_1/p)<=0, whereas the displayed integral uses +(u-t) f(...); both transcribed as printed.]

[p. 18]
- Mertens' prime number theorem: V(z)~Γ_G e^(-C)(log z)^(-1)=Γ_G e^(-C)/(γ log x).
- F(s),f(s) elementary for 0<s<=3,0<s<=4 respectively; choice γ=1/5 needs larger arguments.
- Differential-difference system of Lemma 2 yields
sF(s)=2e^C{1+int_2^(s-1) log(u-1) du/u} for 3<=s<=5;
sf(s)=2e^C{log(s-1)+int_(t=3)^(s-1) int_(u=2)^(t-1) log(u-1)(du/u)(dt/t)} for 4<=s<=6.
- Substitution into the preceding integrals gives
W=2e^C γ {log(α-γ)-((α-1)/α)log(α-1)
- int_2^(α/γ-2) [t log(α(t+1)/((α-γ)(t+2)))+(t+1)log(1-γt/(α-γ))] log(t-1)/(t(t+1)) dt}.
- log(1+a)<=a yields
W>=2e^C γ{log(α-γ)-((α-1)/α)log(α-1) -(α/(α-γ)) int_4^(α/γ) (1/t-γ/α)log(t-3) dt}
>=2e^C γ{log(α-γ)-((α-1)/α)log(α-1) -(α/(α-γ)) int_4^(α/γ)(1/t-γ/α)(t-4) dt}
=2e^C γ{log(α-γ)-((α-1)/α)log(α-1) -(α/(α-γ))(α/(2γ)-8γ/α-4log(α/(4γ)))}.
- Substitute α=16/15,γ=1/5: W>2e^C γ/154 and W(A,z)>Γ_G x/(77 log x). This is (2).
- Hence (1) by §2 and the square-free exception estimate, with ε sufficiently small using the strict numerical margin. The paper does not supply the analogous argument for general G.

## Computations

[p. 18] The computation is the explicit integral reduction and manual logarithm bound above at α=16/15,γ=1/5, giving W>2e^Cγ/154 and constant 1/77 in (1). No machine calculation, enumeration range, timing or numerical table is reported.

## Remarks

[p. 3] General quadratic proof not written out; the author restricts to n^2+1 to avoid technical complications.
[p. 7] Alternative exponential-sum estimate (5) and Motohashi's method are mentioned; see the Remark in §4.
[p. 16] Hooley's Hypothesis R would raise 1/15 to 1/9 in the dispersion corollary.
[p. 18] The final integrals are bounded by elementary logarithms rather than evaluated exactly.

## Cites

[p. 18-19] References invoked by the mathematical argument (numbering as in source):
- [1] Bateman and Horn 1962: conjectural prime-value asymptotic and Γ_G.
- [4] Friedlander and Iwaniec, to appear: prior quadratic-polynomial/quadratic-form treatment; context for (5).
- [5] Halberstam and Richert, unpublished: new weighted almost-prime sum.
- [6] Hardy and Littlewood 1923: conjecture F.
- [8] Hooley 1967: exponential sums for quadratic polynomials; Lemma 3 there gives Lemma 6 here, using Weil's Kloosterman bound.
- [9] Hooley 1975: Hypothesis R on incomplete Kloosterman-Ramanujan sums.
- [10] Hooley 1972: dispersion method in arithmetic progressions.
- [11] Iwaniec, to appear: new error term in the linear sieve, Lemma 2.
- [16] Motohashi as cited in the text (bibliography [15], 1975): alternative Brun-Titchmarsh method.
- [18] Richert 1969: logarithmic weights.
- [20] Smith 1965 reprint, Article 86: Lagrange's root/sum-of-two-squares correspondence, Lemma 5.
