L057 | pp 1-41 of 41 | done

# A mean value estimate for real character sums

## Results

[p. 3]

**Theorem 1.** M,N positive integers, a_1,...,a_n arbitrary complex numbers. For any ε>0,
sum*_(m<=M)|sum*_(n<=N)a_n(n|m)|^2 <<_ε (MN)^ε(M+N)sum*_(n<=N)|a_n|^2.

**Corollary 1.** N,Q positive integers, a_1,...,a_n arbitrary complex numbers; S(Q) all real primitive characters of conductor <=Q. For any ε>0,
sum_(χ in S(Q))|sum_(n<=N)μ^2(n)a_nχ(n)|^2 <<_ε (QN)^ε(Q+N)sum_(n<=N)μ^2(n)|a_n|^2.

[p. 4]

**Corollary 2.** N,Q positive integers, a_1,...,a_n arbitrary complex numbers; S(Q) as in Corollary 1. For any ε>0,
sum_(χ in S(Q))|sum_(n<=N)a_nχ(n)|^2 <<_ε (QN)^ε(Q+N)sum_(n_1,n_2<=N;n_1n_2=□)|a_(n_1)a_(n_2)|.

**Corollary 3.** N,Q positive integers, a_1,...,a_n arbitrary complex numbers; S(Q) as in Corollary 1. For any ε>0,
sum_(χ in S(Q))|sum_(n<=N)a_nχ(n)|^2 <<_ε Q^ε N^(1+ε)(Q+N)max_(n<=N)|a_n|^2.

**Corollary 4.** M,N positive integers; a_1,...,a_M and b_1,...,b_N arbitrary complex numbers satisfying |a_m|,|b_n|<=1. For any ε>0,
|sum^odd_(m<=M)sum_(n<=N)a_m b_n(n|m)| <<_ε (MN)^ε(MN^(1/2)+M^(1/2)N).

**Theorem 2.** S(Q) as in Corollary 1. For any fixed σ in [1/2,1] and any ε>0,
sum_(χ in S(Q))|L(σ+it,χ)|^4 <<_ε {Q+(Q(|t|+1))^(2-2σ)}{Q(|t|+1)}^ε.
Indeed, for 1/2<σ<1 and δ>0,
sum_(χ in S(Q))|L(σ+it,χ)|^4=CQ+o(Q),
uniformly for |t|<=Q^((2σ-1)/(2-2σ)-δ), C=C(σ+it) explicitly given by (33).

[p. 6]

**Theorem 3.** S(Q) as in Corollary 1. For any ε>0,
sum_(χ in S(Q))N(σ,T,χ) <<_ε (QT)^ε Q^(3(1-σ)/(2-σ)) T^((3-2σ)/(2-σ)).

## Notation

[p. 2] (n|m): Jacobi symbol; sum^odd restricts its index to odd integers; from p. 3 sum* restricts to positive odd square-free integers (in (3) it marks primitive characters). □ = square. μ = Möbius function; φ = totient; d = divisor-count function; (a,b) = gcd; bar(z) = conjugate; <<, >> = Vinogradov bounds; subscript ε indicates dependence. D(Q) = all primitive characters of conductor <=Q, S(Q) its real primitive subset. L(s,χ) = Dirichlet L-function. N(σ,T,χ) counts zeros in σ<=Re(s)<=1, |Im(s)|<=T (p. 5).

[p. 6] Unless specified, dyadic coefficients a_n are supported on odd square-free integers in (N,2N]; sums over n,n_i use this support; supremums are over such nonzero complex sequences.

(2.a) Σ_1=sum*_(M<m<=2M)|sum_(N<n<=2N)a_n(n|m)|^2; B(M,N)=sup Σ_1/sum_n|a_n|^2.

[p. 7] W(x)=exp(-1/((2x-1)(5-2x))) for 1/2<x<5/2, 0 otherwise; W is C^inf. s(m) is called the largest square-free factor of m. [note: §6 uses m=u^2v with v square-free and v<=K for s(m)<=K, i.e. the square-free kernel rather than in general the largest square-free divisor.]

(2.b) B(M,N,K)=sup [sum^odd_(m;s(m)>K)W(m/M)|sum_n a_n(m|n)|^2]/sum_n|a_n|^2.

[p. 8]

(2.c) Σ_2=sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))sum^odd_(m;s(m)>K)W(m/M)(m|n_1n_2); C(M,N,K,Δ)=sup Σ_2/sum_n|a_n|^2.
q=q(n_1,n_2)=n_1n_2/(n_1,n_2)^2 for positive integers n_1,n_2; κ(Δ,q)=prod_(p|Δ)(1-(p|q)p^(-1/2)).
(2.d) Σ_2=Σ_3-Σ_4, where
(12) Σ_3=sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))sum^odd_m W(m/M)(m|n_1n_2).
(13) Σ_4=sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))sum^odd_(m;s(m)<=K)W(m/M)(m|n_1n_2).

[p. 15] e(x)=exp(2πix), e_q(x)=e(x/q); hat(f)(y)=int_(-inf)^inf f(x)e(-xy)dx; τ(q) usual quadratic Gauss sum. In §10 T=|t|+1, T_τ=|τ|+1; in §11 T is the height bound.

## Proofs

[p. 1] ### 1. Introductory estimates (pp. 1-6)

For arbitrary complex a_n:
(1) int_0^T |sum_(n<=N)a_n n^(-it)|^2 dt <<(T+N)sum_(n<=N)|a_n|^2 <= [6, Theorem 6.1].
(2) sum_(χ mod q)|sum_(n<=N)a_nχ(n)|^2 <<(q+N)sum_(n<=N)|a_n|^2 <= [6, Theorem 6.2].
(3) sum_(q<=Q)sum*_(χ mod q)|sum_(n<=N)a_nχ(n)|^2 <<(Q^2+N)sum_(n<=N)|a_n|^2 <= [2].
(4) int_0^T |sum_(n<=N)a_n n^(-it)|^2 dt ~ T sum_(n<=N)|a_n|^2 as T->inf.
(5) |sum_(n<=N)a_n n^(-it)|^2<=N sum_(n<=N)|a_n|^2 for t in [0,T] <= Cauchy.

[p. 2] Elliott's bound [1] for odd primes p:

(1.a) sum_(p<=M)|sum_(n<=N)a_n(n|p)|^2 << M sum_(n_1n_2=□,2□)|a_(n_1)a_(n_2)|+N log N(sum_(n<=N)|a_n|)^2 (n_i<=N).
- Extend p to all odd m<=M, expand into sum_(n_1,n_2<=N)a_(n_1)bar(a_(n_2))sum^odd_(m<=M)(n_1n_2|m).
- χ(m)=(n_1n_2|m) has conductor <=4n_1n_2<=4N^2, nonprincipal unless n_1n_2=□; otherwise sum^odd_(m<=M)(n_1n_2|m)<<N log N by Pólya–Vinogradov. Thus (1.a) holds for all odd m with only square products in first term.
- a_n=1 on squares, 0 otherwise gives left side of order MN, while M sum|a_n|^2 of order MN^(1/2). Square-free n makes square pairs diagonal.
[p. 3]

(6) sum^odd_(m<=M)|sum_(n<=N)μ^2(n)a_n(n|m)|^2 <<(M+N^2 log N)sum_(n<=N)|a_n|^2 <= Cauchy.
- With a_n=1 for all n, square m contribute order M^(1/2)N sum|a_n|^2. Restrict m as well: sum*_(m<=M)|sum*_(n<=N)a_n(n|m)|^2 <<(M+N^2 log N)sum*_(n<=N)|a_n|^2.
[p. 4]

(7) sum_(χ in S(Q))int_(-T)^T|L(1/2+it,χ)|^2dt <<_ε (QT)^(1+ε), T>=1 <= [3].
[p. 5] Large-sieve comparisons:
- sum_(χ in D(Q))int_(-T)^T|L(1/2+it,χ)|^4dt <<_ε Q^(2+ε)T^(1+ε).
- Sixth moment <<_ε Q^ε T^ε(Q^2T+(QT)^(3/2)).
- Eighth moment <<_ε (QT)^(2+ε).
- [5]: sum_(χ in S(Q))|L(1/2,χ)|^2=cQ log^3 Q+O_ε(Q(log Q)^(5/2+ε)), explicit c>0; Guo (to appear) saves a small power of Q in an asymptotic.
(8) sum_(χ in S(Q))N(σ,T,χ)<<_ε (QT)^((7-6σ)/(6-4σ)+ε) <= [4].
- [4] consequence: sum_(χ in S(Q))sum_(p<=Q^γ)χ(p)<<_ε Q^(h(γ)+ε), h(γ)=1+γ/2 for γ<=1/2; (3/2)(1+γ)-sqrt(2γ) for 1/2<=γ<=2; 1/2+γ for γ>=2.
[p. 6] - Corollary 4 improves h(γ) to max(1+γ/2,1/2+γ).

[p. 6] ### 2. Theorem 1: plan and reduction (pp. 6-10)

- Cauchy => Σ_1<<MN sum|a_n|^2.
(9) B(M,N)<<MN.
- Lemma 1 reverses Jacobi symbols at cost 2; use weight W.
(10) Σ_1<<sum*_(m=-inf..inf)W(m/M)|sum_(N<n<=2N)a_n(m|n)|^2 (phase-modified coefficients from Lemma 1).
[p. 7]

(11) Σ_1<<sum^odd_(m;s(m)>K)W(m/M)|sum_n a_n(m|n)|^2 for K<=M/2.
- Hence B(M,N)<<B(M,N,K); critical size K roughly N^2/M for N<=M. Expand (11), group by (n_1,n_2)=Δ. Lemma 2 reduces large Δ to shorter sequences.
[p. 8] - Use (2.d), Lemmas 3,4 for Σ_3,Σ_4, Lemma 5 for cancellation of their leading terms; Lemma 6 estimates C, Lemmas 7,8 improve (14).
[p. 10] - (6) permits ξ=2 in (14); Lemma 8 replaces any ξ>1 by (2ξ-1)/ξ<ξ. Infimum of admissible ξ=1; arbitrary ε absorbs N^(ξ-1). Dyadic decomposition recovers Theorem 1 from B(M,N)<<_ε(MN)^ε(M+N).

[p. 6] ### Lemma 1 (proof §3, pp. 10-11)

**Lemma 1.** B(M,N)<=2B(N,M). Moreover there exist a'_n with |a_n|=|a'_n| such that
sum*_(M<m<=2M)|sum_(N<n<=2N)a_n(n|m)|^2<=2sum*_(M<m<=2M)|sum_(N<n<=2N)a'_n(m|n)|^2.
- Duality [6, Ch. 9] => B(M,N)=sup [sum*_(N<n<=2N)|sum*_(M<m<=2M)b_m(n|m)|^2]/sum*_(M<m<=2M)|b_m|^2.
- n≡1 (mod 4): (n|m)=(m|n); n≡3 (mod 4): (n|m)=(-1)^((m-1)/2)(m|n).
- Drop each residue restriction after twisting: numerator<=sum*_(N<n<=2N)|sum*_m b_m(m|n)|^2+sum*_(N<n<=2N)|sum*_m(-1)^((m-1)/2)b_m(m|n)|^2<=2B(N,M)sum*|b_m|^2.
- Split original sum according to m mod 4, extend each to all m, choose larger with a'_n=a_n or (-1)^((n-1)/2)a_n. B may use (m|n) in place of (n|m) at cost 2.

[p. 8] ### Lemma 2 (proof §4, pp. 19-20)

**Lemma 2.** ε>0, 0<K<=M/2, 1<=Δ_0<=N:
B(M,N,K)<<N^ε B(M,N_1,K)+sum_(Δ<=Δ_0)C(M,N,K,Δ) for some N_1<=N/Δ_0.
- Expand (2.b); Δ<=Δ_0 contributes <=sum_(Δ<=Δ_0)C(M,N,K,Δ)sum|a_n|^2.
- For Δ>Δ_0 replace n_i by Δn_i. Paper bounds contribution by sum^odd_(m;s(m)>K)W(m/M)sum_((n_1,n_2)=1)a_(n_1Δ)bar(a_(n_2Δ))(m|n_1n_2), then inserts μ to isolate coprimality and bounds by sum_d sum^odd_(m;s(m)>K)W(m/M)|sum_(d|n)a_(nΔ)(m|n)|^2. [note: first inequality drops an indicator from a sum with signed terms, as printed.]
- Last <=sum_d B(M,N/Δ,K)sum_(d|n)|a_(nΔ)|^2<=B(M,N/Δ,K)sum_n d(n)|a_(nΔ)|^2.
- Let B*(M,K)=max_(N_1<=N/Δ_0)B(M,N_1,K). Sum over Δ>Δ_0 <=B*(M,K)sum_Δ sum_n d(n)|a_(nΔ)|^2<=B*(M,K)sum_n d(n)^2|a_n|^2<<N^ε B*(M,K)sum|a_n|^2.

[p. 8] ### Lemma 3 (statement pp. 8-9; proof §5, pp. 20-24)

**Lemma 3.** ε>0; N>Δ and N^2 M^(-1)(MN)^ε<=K<=M(MN)^(-ε). For positive integers n_1,n_2 define q,κ as in Notation; put m_0=min(1,(N/sqrt(MB))/(D_1D_2)). Then Σ_3=M_3+E_3 sum|a_n|^2, where
M_3=sum*_(b<=K)sqrt(M/b)sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))φ(q)/(2q) κ(Δ,q)(b|q)int_0^inf W(x^2)dx,
E_3<<_ε 1+(MN)^ε Δ(M/N)m_0 sqrt(D_1D_2)B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2),
for certain B,D_1,D_2 with D_1,D_2>>(MN)^(-ε) and 1<<B<<K.

[p. 20] - Inner sum of (12)=sum_((m,2Δ)=1)W(m/M)(m|q)=sum_(e|2Δ)μ(e)(e|q)sum_(m')W(m'/(M/e))(m'|q)=sum_(e|2Δ)μ(e)(e|q)Mτ(q)/(eq)sum_(h in Z)hat(W)(h/(eq/M))(h|q) by Lemma 11, q square-free.
- h=0 vanishes since q>=N^2/Δ^2>1. Write h=abc^2, a=±1 or ±2, b positive odd square-free. Replace n_i by Δ times coprime indices:
(5.a) Σ_3=sum_(e|2Δ)(Mμ(e)/e)sum_a sum_(c>=1)sum_((n_1,n_2)=1)a^(1)_(n_1)bar(a^(1)_(n_2))sum*_b hat(W)(abc^2/(en_1n_2/M))(b|n_1n_2),
a^(1)_n=a_(nΔ)(τ(n)/n)(eac^2|n). [note: second modified coefficient is conjugated as printed; Gauss-sum phases require care.]
- b>K part is O_ε(sum|a_n|^2) since hat(W)(x)<<_A|x|^(-A), K>=N^2 M^(-1)(MN)^ε, A sufficiently large in terms of ε.
[p. 21] - For b<=K use B<b<=2B, B=2^(-k)K. Replace c-sum in (5.a) by S(n_1n_2), coefficients by a^(2)_n=a_(nΔ)(τ(n)/n)(ea|n), where
(5.b) S(q)=sum_(c>=1;(c,q)=1)hat(W)(abc^2/(eq/M))=(1/2)sum_(c in Z;(c,q)=1)hat(W)(abc^2/(eq/M)) since q>1.
- Lemma 13 with X=sqrt(eq/(Mb)), ψ(x)=hat(W)(ax^2), X_1=(MN)^(-η/2)(sqrt(e)/Δ)N(MB)^(-1/2), X_2=(MN)^η(sqrt(e)/Δ)N(MB)^(-1/2), η>0, J=(MN)^(η/4), L=(MN)^(3η). Error in (15) negligible for A large relative to η.
- Leading term of (15)=φ(q)/q sqrt(eq/(Mb))int_(-inf)^inf hat(W)(ax^2)dx=φ(q)sqrt(e/(Mbq))(1-sign(a)i)/sqrt(|a|)int_0^inf W(x^2)dx by Lemma 14.
- sum_(e|2Δ)sum_(a=±1,±2)μ(e)/sqrt(e)(ea|q)(1-sign(a)i)/sqrt(|a|)=sqrt(q)/τ(q) κ(Δ,q). Hence leading contribution for B<b<=2B=(1/2)sum* sqrt(M/b)sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))φ(q)/q κ(Δ,q)(b|q)int_0^inf W(x^2)dx. Sum over B gives M_3.
[p. 22] - First divisor sum in (15), for suitable e,a:
(16) <<MΔ^η sum_(d<=X_2)sum*_b |sum_((n_1,n_2)=1;d|n_1n_2)a^(2)_(n_1)bar(a^(2)_(n_2))(b|n_1n_2)|.
- Split D<d<=2D; Lemma 10 gives each contribution <<(MN)^(2η) M N^(-1)Δ sqrt(D_1D_2)B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2)sum|a_n|^2. O(log X_2)=O((MN)^η) D-ranges, O(log K)=O((MN)^η) B-ranges, giving exponent 4η for total.
- D_1D_2<<X_2<<(MN)^η N(MB)^(-1/2) => 1<<(MN)^η m_0, so desired bound with exponent 5η, take η=ε/5.
- Second divisor sum, X=sqrt(eq/(Mb)):
(17) <<M^(1/2)B^(-1/2)Δ^η sum_(d>X_2)d^(-1)sum*_(B<b<=2B)|sum_((n_1,n_2)=1;d|n_1n_2)a^(3)_(n_1)bar(a^(3)_(n_2))(b|n_1n_2)|.
[p. 23] - a^(3)_n=a_(nΔ)τ(n)/sqrt(n)(ea|n), choose e,a maximizing (17). Split X_2<<D<<N^2, Lemma 10 => <<(MNΔ)^η sqrt(M/(BD_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2)sum|a_n|^2.
- O((MN)^η) B- and D-ranges; D_1D_2>>X_2/log^2(2MN)>>NΔ^(-1)(MB)^(-1/2) => sqrt(M/(BD_1D_2))<<(M/N)sqrt(D_1D_2)min(Δ,(N/sqrt(MB))/(D_1D_2))<<Δ(M/N)sqrt(D_1D_2)m_0. Take η=ε/4.
- Third divisor sum in (15) bounded by M^(1/2)B^(-1/2)LΔ^η times sum_(X_1<d<=X_2)d^(-1)sum*_b|sum_((n_1,n_2)=1;d|n_1n_2)a^(3)_(n_1)bar(a^(3)_(n_2))hat(ψ)(l sqrt(en_1n_2)/(d sqrt(Mb)))(b|n_1n_2)| for suitable a,e,l.
- Separate via Lemma 12, ϱ=hat(ψ), l>0 for definiteness: replace hat(ψ) by I(d,b,n_1,n_2)=(1/(2πi))int_(σ-i inf)^(σ+i inf)ϱ_+(s)(l sqrt(en_1n_2)/(d sqrt(Mb)))^(-s)ds.
- Bound by M^(1/2+σ)B^(-1/2+σ)X_2^σ LΔ^η int_(-inf)^inf|ϱ_+(σ+it)|sum_(X_1<d<=X_2)d^(-1)S(σ+it,d)dt, where
[p. 24] S(s,d)=sum*_b|sum_((n_1,n_2)=1;d|n_1n_2)a^(3)_(n_1)bar(a^(3)_(n_2))(b|n_1n_2)(n_1n_2)^(-s/2)|.
- X_2<<(MN)^2, X_2^σ<<(MN)^(2σ), int|ϱ_+(σ+it)|dt<<_σ1. Split D<d<=2D, apply Lemma 10 and sum O((MN)^η) B- and D-ranges => total <<L(MB)^σ N^η(MN)^(3η+2σ) sqrt(M/(BD_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2)sum|a_n|^2.
- D_1D_2>>X_1/log^2(2MN)>>(MN)^(-η)NΔ^(-1)(MB)^(-1/2) => sqrt(M/(BD_1D_2))<<Δ(MN)^η(M/N)sqrt(D_1D_2)m_0.
- Choose σ=η=ε/11, using B<<K<<M: L(MB)^σ N^η(MN)^(4η+2σ)<<(MN)^ε, as required.

[p. 9] ### Lemma 4 (proof §6, pp. 24-26)

**Lemma 4.** N>Δ, 0<K<=M^(1-ε). Then Σ_4=M_4+E_4 sum|a_n|^2, where
M_4=sum*_(v<=K;(v,2Δ)=1)sqrt(M/v)sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))φ(qΔ)/(2qΔ)(v|q)int_0^inf W(x^2)dx,
E_4<<_ε 1+(MN)^ε sqrt(M/(BD_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2),
for certain B,D_1,D_2>>(MN)^(-ε), B<<K and D_1D_2>>(MN)^(-ε)Δ^(-1)M^(1/2)B^(-1/2).
[p. 24] - m=u^2v with v square-free, q=n_1n_2/Δ^2 => Σ_4=sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))sum*_(1<=v<=K;(v,2Δ)=1)(v|q)Σ_5(v,q).
[p. 25] Σ_5(v,q)=sum_(u>=1;(u,2qΔ)=1)ψ(u/sqrt(M/v))=(1/2)sum_(u in Z;(u,2qΔ)=1)ψ(u/sqrt(M/v)), ψ(x)=W(x^2).
- Split B<v<=2B; Lemma 13 with X=sqrt(M/v), X_1=(MN)^(-η)M^(1/2)B^(-1/2), X_2=(MN)^η M^(1/2)B^(-1/2), η>0, J=(MN)^(η/2), L=(MN)^(3η); error negligible for A large relative to η.
- Leading term=(1/2)sum*_(B<v<=2B;(v,2Δ)=1)sqrt(M/v)sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))φ(2qΔ)/(2qΔ)(v|q)int_(-inf)^infψ(x)dx. Since (1/2)int_(-inf)^infψ=int_0^inf W(x^2)dx and qΔ odd, sum B gives M_4.
- First divisor sum vanishes since ψ(0)=W(0)=0.
- Second divisor sum <<sqrt(M/B)sum_(d>X_2)d^(-1)sum*_(B<v<=2B)|sum_((n_1,n_2)=Δ;d|2qΔ)a_(n_1)bar(a_(n_2))(v|q)|.
- Replace n_i by Δn_i, d=(d,2Δ)e; each e arises from O(N^η) d. Bound <<N^η sqrt(M/B)sum_(e>X_2/(2Δ))e^(-1)sum*_(B<v<=2B)|sum_((n_1,n_2)=1;e|n_1n_2)a_(n_1Δ)bar(a_(n_2Δ))(v|n_1n_2)|.
- Split X_2/Δ<<D<<N^2, D<e<=2D; Lemma 10 gives
(18) <<(MN)^(3η)sqrt(M/(BD_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2)sum|a_n|^2.
[p. 26] - D_1D_2>>X_2/(Δ log^2(2MN)).
- Third divisor sum=(1/2)sum*_(B<v<=2B)sum_(1<=|l|<=L)sum_(X_1<d<=X_2)μ(d)(sqrt(M/v)/d)hat(ψ)(l sqrt(M/v)/d)S(d,v), where S(d,v)=sum_((n_1,n_2)=Δ;d|2qΔ)a_(n_1)bar(a_(n_2))(v|q).
- hat(ψ)<<1 => bound <<L sum_(X_1<d<=X_2)(sqrt(M/B)/d)sum*_(B<v<=2B)|S(d,v)|.
- As before <<(MN)^(5η)sqrt(M/(BD_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2)sum|a_n|^2, D_1D_2>>X_1/(Δ log^2(2MN)); both estimates acceptable for η=ε/5.

[p. 9] ### Lemma 5 (proof §7, pp. 26-28)

**Lemma 5.** For 1<<Δ<<N and 0<K<=M,
M_3-M_4<<M^(1/2)K^(-1/2)(MN)^ε B(KΔ^2(MN)^ε,N(MN)^ε).
[note: statement as printed lacks the factor sum|a_n|^2 appearing in proof.]
[p. 26] - κ(Δ,q)=sum_(e|Δ)μ(e)/sqrt(e)(e|q); so sum*_(b<=K)κ(Δ,q)(b|q)/sqrt(b)=sum_w α(w)(w|q)/sqrt(w), α(w)=sum_(w=be;e|Δ;b<=K;b odd square-free)μ(e).
[p. 27] - φ(qΔ)/(2qΔ)=φ(q)/(2q)*φ(Δ)/Δ; φ(Δ)/Δ=sum_(u|Δ)μ(u)/sqrt(u^2)(u^2|q), since (q,Δ)=1.
- sum*_(v<=K;(v,2Δ)=1)(φ(Δ)/Δ)(v|q)/sqrt(v)=sum_w β(w)(w|q)/sqrt(w), β(w)=sum_(w=vu^2;u|Δ;v<=K;(v,2Δ)=1;v square-free)μ(u).
- α(w)!=0 => w odd, w<=KΔ, w=rs^2, r square-free, s|Δ; β same with w<=KΔ^2.
- Odd w<=K: α(w)=sum_(e|(w,Δ))μ(e)μ^2(w/e), β(w)=sum_(w=vu^2;u|Δ;(v,Δ)=1)μ(u)μ^2(v). Both multiplicative in w, identical by prime powers. γ=α-β supported on K<w<=KΔ^2, |γ(w)|<<d(w); w=rs^2, s|Δ; γ independent of q.
- Hence M_3-M_4<<M^(1/2)sum_w |γ(w)|/sqrt(w)|sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))φ(q)/q(w|q)|
<<M^(1/2)K^(-1/2)(MN)^η sum_(s|Δ)sum*_(KΔ^(-2)<r<=KΔ^2)|sum_((n_1,n_2)=Δ)a_(n_1)bar(a_(n_2))φ(q)/q(rs^2|q)|.
[p. 28] - Put n_i=m_iΔ; a^(4)_n=(φ(n)/n)a_(nΔ) if (n,s)=1, else 0. Split R<r<=2R. For suitable s,R, bound <<M^(1/2)K^(-1/2)(MN)^(2η)sum*_(R<r<=2R)|sum_((m_1,m_2)=1)a^(4)_(m_1)bar(a^(4)_(m_2))(r|m_1m_2)|.
- Lemma 10 => <<M^(1/2)K^(-1/2)(MN)^(3η)B(R,N')sum|a_n|^2, some N'<<N(MN)^η.
- Lemma 9: replace R by KΔ^2(MN)^(4η), N' by N(MN)^(4η), costing (MN)^η; η=ε/4.

[p. 9] ### Lemma 6 (statement pp. 9-10; proof §8, pp. 28-30)

**Lemma 6.** Suppose 1<ξ<=2 satisfies
(14) B(M,N)<<_ε (MN)^ε(M+N^ξ)
for any ε>0 and 1<=N<=M. Then
C(M,N,K,Δ)<<Δ^4(MN)^ε(M+N+M^(1/2)K^(ξ-1/2)+M^(1/2)N K^(-1/2)),
provided 1<=Δ<N and N^2 M^(-1)(MN)^ε<K<=M(MN)^(-ε).

[p. 28] - For M<=N Lemma 1 and (14) give B(M,N)<<B(N,M)<<_ε(MN)^ε(N+M^ξ)<<_ε(MN)^ε(M+N^ξ); also B(M,N)<<_ε(MN)^ε(N+M^ξ). Conditions M,N>=1 redundant (trivial when one <1; B=0 if either <1/2).
- Lemmas 3-5 and (14) bound C. For E_3 estimate
(19) Δ(MN)^ε (M/N)sqrt(D_1D_2)min(1,(N/sqrt(MB))/(D_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2),
1<<B<<K, D_i>>(MN)^(-ε).
[p. 29]

(20) B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2)<<(BN)^(2ε)(B^ξ+N/D_1)^(1/2)(B^ξ+N/D_2)^(1/2)
<<(MN)^ε(B^ξ+B^(ξ/2)N^(1/2)+N(D_1D_2)^(-1/2)).
- In (19), use respectively min(1,x)<=x, x^(1/2), 1 for x=(N/sqrt(MB))/(D_1D_2). Contributions before Δ(MN)^ε and (20)'s factor: <<(MN)^ε M^(1/2)B^(ξ-1/2), <=M^(3/4)B^(ξ/2-1/4), <=M.
- M^(3/4)B^(ξ/2-1/4)=(M^(1/2)B^(ξ-1/2))^(1/2)M^(1/2)<<M^(1/2)B^(ξ-1/2)+M. Thus (19)<<Δ(MN)^(3ε)(M^(1/2)B^(ξ-1/2)+M). Replace ε by ε/3 and B<<K.
- E_4 requires
(21) (MN)^ε sqrt(M/(BD_1D_2))B(B,N/(D_1Δ))^(1/2)B(B,N/(D_2Δ))^(1/2),
B,D_i>>(MN)^(-ε), B<<K,
(22) D_1D_2>>(MN)^(-ε)Δ^(-1)M^(1/2)B^(-1/2).
[p. 30] - Apply (20); first term <<(MN)^(3ε)M^(1/2)B^(ξ-1/2) since D_1D_2>>(MN)^(-2ε); other two by (22) <<(MN)^(3ε)(Δ^(1/2)M^(1/4)N^(1/2)B^(ξ/2-1/4)+ΔN).
- M^(1/4)N^(1/2)B^(ξ/2-1/4)=(M^(1/2)B^(ξ-1/2))^(1/2)N^(1/2)<<M^(1/2)B^(ξ-1/2)+N. Thus (21)<<Δ(MN)^(3ε)(M^(1/2)B^(ξ-1/2)+N).
- Lemma 5 after division by sum|a_n|^2 gives M^(1/2)K^(-1/2)(MN)^ε B(KΔ^2(MN)^ε,N(MN)^ε)<<(MN)^(4ε)M^(1/2)K^(-1/2)((KΔ^2)^ξ+N)<<Δ^4(MN)^(4ε)(M^(1/2)K^(ξ-1/2)+M^(1/2)N K^(-1/2)) since ξ<=2. Combine.

[p. 10] ### Lemma 7 (proof §8, pp. 30-31)

**Lemma 7.** If (14) holds for any ε>0, then for any ε>0,
B(M,N)<<_ε(MN)^ε(M+M^(1-ξ)N^(2ξ-1)).
[p. 30] - Lemmas 6 and 2 give B(M,N,K)<<(MN)^ε{B(M,N_1,K)+Δ_0^5(M+N+M^(1/2)K^(ξ-1/2)+M^(1/2)N K^(-1/2))}, N_1<=N/Δ_0, 1<=Δ_0<N, N^2 M^(-1)(MN)^ε<=K<=M(MN)^(-ε). [note: Lemma 6 has strict lower inequality for K, whereas this step uses non-strict.]
- For 1<=Δ_0<N<=N_0 and N_0^2 M^(-1)(MN_0)^ε<=K<=M(MN_0)^(-ε), replace N on RHS by N_0. Choose K=N_0^2 M^(-1)(MN_0)^ε, admissible if
(23) N_0(MN_0)^ε<=M.
(24) B(M,N,K)<<(MN_0)^(3ε){B(M,N_1,K)+Δ_0^5(M+M^(1-ξ)N_0^(2ξ-1))} since ξ<=2.
[p. 31] - Large integer R, Δ_0=N_0^(1/R). Iterate (24) with N_(r-1),N_r<=Δ_0^(-r)N_0; stop at r_0 with
(25) N_(r_0)<=Δ_0<N_(r_0-1).
- r_0<=R. Hence B(M,N_0,K)<<_R(MN_0)^(3Rε){B(M,N_(r_0),K)+Δ_0^5(M+M^(1-ξ)N_0^(2ξ-1))}.
- By trivial B(M,N,K)<<MN, B(M,N_(r_0),K)<<MΔ_0. Thus B(M,N_0,K)<<_R(MN_0)^(3Rε)Δ_0^5(M+M^(1-ξ)N_0^(2ξ-1))<<_R(MN_0)^(3Rε)N_0^(5/R)(M+M^(1-ξ)N_0^(2ξ-1)). Paper uses B(M,N_0)<=B(M,N_0,K). [note: earlier comparison only <<, with W<1.]
- If (23) fails, (14) gives B(M,N_0)<<(MN_0)^ε(M+N_0^ξ)=(MN_0)^ε(M+M^(1-ξ)N_0^(2ξ-1)(M/N_0)^(ξ-1)) up to implied constant, hence <<(MN_0)^(2ε)(M+M^(1-ξ)N_0^(2ξ-1)).
- Choose R arbitrarily large, ε arbitrarily small.

[p. 10] ### Lemma 8 (proof §8, p. 31)

**Lemma 8.** If (14) holds for any ε>0 with ξ>1, then for any ε>0,
B(M,N)<<_ε(MN)^ε(M+N^((2ξ-1)/ξ)).
- If N^((2ξ-1)/ξ)<=M then M^(1-ξ)N^(2ξ-1)<=N^((2ξ-1)/ξ); Lemma 7 suffices.
- Otherwise Lemmas 7,9 yield B(M,N)<<B(N^((2ξ-1)/ξ)(MN)^ε,N)<<(MN)^(2ε){N^((2ξ-1)/ξ)+(N^((2ξ-1)/ξ))^(1-ξ)N^(2ξ-1)}<<(MN)^(2ε)N^((2ξ-1)/ξ).

[p. 11] ### Lemma 9 (§3, pp. 11-13)

**Lemma 9.** Absolute constant C>=1: for M_1,N>=1 and M_2>=CM_1 log(2M_1N), B(M_1,N)<<B(M_2,N). Similarly for M,N_1>=1 and N_2>=CN_1 log(2N_1M), B(M,N_1)<<B(M,N_2).
- Put K=M_2/M_1; odd prime 2K/3<p<4K/3. Split n into p∤n,p|n: |sum a_n(n|m)|^2<=2|sum_(p∤n)a_n(n|m)|^2+2|sum_(p|n)a_n(n|m)|^2. Separate m divisible by p.
- Consider αM_1<m<=βM_1, (α,β)=(1,3/2) or (3/2,2), p in (K,4K/3) or (2K/3,K) respectively.
[p. 12] - For p∤m,p∤n, b_n=(n|p)a_n; pm odd square-free in (M_2,2M_2]. Then sum*_(αM_1<m<=βM_1;p∤m)|sum*_(N<n<=2N;p∤n)a_n(n|m)|^2<=sum*_(M_2<r<=2M_2)|sum_(N<n<=2N;p∤n)b_n(n|r)|^2<=B(M_2,N)sum|a_n|^2.
- Terms p∤m,p|n bounded by B(M_1,N)sum_(p|n)|a_n|^2. Hence sum*_(αM_1<m<=βM_1)|sum a_n(n|m)|^2<<sum*_(M_1<m<=2M_1;p|m)|sum a_n(n|m)|^2+B(M_2,N)sum|a_n|^2+B(M_1,N)sum_(p|n)|a_n|^2.
- Sum over primes: order K/log K available, m,n have O(log(2M_1N)/log K) prime factors there.
[p. 13] - Combining both m ranges => (K/log K)Σ_1<<{log(2M_1N)/log K B(M_1,N)+K/log K B(M_2,N)}sum|a_n|^2 (Σ_1 with M=M_1).
- Choose extremizing a_n; K>=C log(2M_1N) with large absolute C absorbs B(M_1,N) term. Second assertion by Lemma 1.

[p. 13] ### Lemma 10 (§3, pp. 13-15)

**Lemma 10.** a_n,b_n complex, supported on odd square-free integers in (N,2N]. There exist D_1,D_2 satisfying 1/log(2MN)<<D_i<<D and D/log^2(2MN)<<D_1D_2<<D/log^2(2MN), such that for any η>0,
sum_(D<d<=2D)sum*_(M<m<=2M)|sum_((n_1,n_2)=1;d|n_1n_2)a_(n_1)b_(n_2)(m|n_1n_2)|<<(MN)^η(D_1D_2)^(1/2){B(M,N/D_1)sum|a_n|^2}^(1/2){B(M,N/D_2)sum|b_n|^2}^(1/2).
[note: statement's two-sided product range uses D/log^2(2MN); proof says replace D_i by θD_i with θ=C log(2MN).]
[p. 14] - LHS S. Split d via d_1=(n_1,d), d_2=d/d_1; d_1|n_1,d_2|n_2. Triangle gives S<=sum_(D<d_1d_2<=2D)sum*_m|sum_((n_1,n_2)=1;d_1|n_1,d_2|n_2)a_(n_1)b_(n_2)(m|n_1n_2)|.
- Insert sum_(d|n_1,n_2)μ(d), then triangle => sum_(d<=2N)sum_(D<d_1d_2<=2D)sum*_m|sum_(dd_1|n_1,dd_2|n_2)a_(n_1)b_(n_2)(m|n_1n_2)|. [note: paper writes dd_i|n_i rather than lcm(d,d_i)|n_i.]
- Split D_i<d_i<=2D_i, D_i powers of 2, D<<D_1D_2<<D. O(log D) pairs; paper says trivial unless D<<N. Some pair gives S<<(log N)sum_(d<=2N)sum_(D_i<d_i<=2D_i)sum*_m|sum_(dd_1|n_1,dd_2|n_2)a_(n_1)b_(n_2)(m|n_1n_2)|.
- Factor inner sum; Cauchy => S<<(log N)Σ_a^(1/2)Σ_b^(1/2), Σ_a=sum_(d<=2N)sum_(D_i<d_i<=2D_i)sum*_m|sum_(dd_1|n)a_n(m|n)|^2, similarly Σ_b with d_2,b_n.
- Paper sets a_(n,d_1)=a_(n/d_1) when d_1|n, 0 otherwise.
[p. 15] - |sum_(dd_1|n)a_n(m|n)|<=|sum_(d|n)a_(n,d_1)(m|n)|; sum*_m|sum_(d|n)a_(n,d_1)(m|n)|^2<=B(M,N/d_1)sum_(d|n)|a_(n,d_1)|^2=B(M,N/d_1)sum_(dd_1|n)|a_n|^2. [note: coefficient definition a_(n/d_1) is printed, inconsistent with the index division and asserted equality.]
- Lemma 9 => B(M,N/d_1)<<B(M,θN/D_1), θ=C log(2MN). Hence Σ_a<<sum_(d<=2N)sum_(D_i<d_i<=2D_i)B(M,θN/D_1)sum_(dd_1|n)|a_n|^2<<N^(η/2)D_2 B(M,θN/D_1)sum|a_n|^2, similarly Σ_b.
- D<<D_1D_2<<D; paper concludes by replacing D_i with θD_i (see note on statement).

[p. 15] ### Lemma 11 (§3, pp. 15-16)

**Lemma 11.** W C^inf supported on compact subinterval of (0,inf), q odd positive square-free:
sum_(m=1..inf)W(m/M)(m|q)=(Mτ(q)/q)sum_(h=-inf..inf)hat(W)(h/(q/M))(h|q).
- Split residue a mod q => sum_a(a|q)sum_(b in Z)W((a+bq)/M).
- Poisson on b => sum_a(a|q)sum_(h in Z)int_(-inf)^inf W((a+xq)/M)e(-hx)dx=sum_a(a|q)sum_h e_q(ah)(M/q)hat(W)(h/(q/M)).
[p. 16] - sum_(a mod q)(a|q)e_q(ah)=τ(q)(h|q) for odd square-free q.

[p. 16] ### Lemma 12 (§3, p. 16)

**Lemma 12.** ϱ:R->R C^inf with ϱ^(k)(x)<<_(k,A)|x|^(-A) for |x|>=1 and any A>0. Define ϱ_+(s)=int_0^infϱ(x)x^(s-1)dx, ϱ_-(s)=int_0^infϱ(-x)x^(s-1)dx. Both holomorphic in Re(s)=σ>0 and ϱ_±(s)<<_(A,σ)|s|^(-A) there for any A>0. For σ>0 and x>0,
ϱ(x)=(1/(2πi))int_(σ-i inf)^(σ+i inf)ϱ_+(s)x^(-s)ds,
ϱ(-x)=(1/(2πi))int_(σ-i inf)^(σ+i inf)ϱ_-(s)x^(-s)ds.
- Bounds by repeated integration by parts; last expressions by Mellin inversion. [note: later ϱ,ψ may be complex-valued although Lemmas 12,13 specify real-valued functions.]

[p. 16] ### Lemma 13 (§3, pp. 16-18)

**Lemma 13.** ψ:R->R C^inf with ψ^(j)(x)<<_(j,A)|x|^(-A) for |x|>0 and any A>0. Let 0<X_1<=X<=X_2 and 0<J<=min(X/X_1,X_2/X). For any integer k>=2, any A>0 and any L>=(X_2/X)^2:
(15) sum_((n,k)=1)ψ(n/X)=Xφ(k)/k int_(-inf)^infψ(x)dx
- ψ(0)sum_(d|k;d<=X_2)μ(d)
- sum_(d|k;d>X_2)μ(d)X/d int_(-inf)^infψ(x)dx
+ sum_(1<=|l|<=L)sum_(d|k;X_1<d<=X_2)μ(d)X/d hat(ψ)(lX/d)
+ O_A(XJ^(-A)).
First term dominates if k<=X^(1-ε).
[p. 17] - Insert coprimality by Möbius: LHS=sum_(d|k)μ(d)sum_(m in Z)ψ(md/X).
- For d>X_2, m=0 terms sum_(d|k;d>X_2)μ(d)ψ(0)=-ψ(0)sum_(d|k;d<=X_2)μ(d) since k>=2. Nonzero m total <<sum_(d>X_2)sum_(m!=0)(|m|d/X)^(-A)<<X(X_2/X)^(1-A).
- For d<=X_2 Poisson gives sum_(d|k;d<=X_2)sum_(m in Z)μ(d)ψ(md/X)=sum_(l in Z)sum_(d|k;d<=X_2)μ(d)(X/d)hat(ψ)(lX/d).
- l=0 yields first,third terms since sum_(d|k;d<=X_2)μ(d)/d=φ(k)/k-sum_(d|k;d>X_2)μ(d)/d, hat(ψ)(0)=int ψ.
- For d<=X_1,l!=0, sum_(d<=X_1)sum_(l!=0)(X/d)|hat(ψ)(lX/d)|<<sum_(d<=X_1)sum_(l!=0)(X/d)(|l|X/d)^(-A)<<X(X/X_1)^(-A).
[p. 18] - hat(ψ)(x)<<_A|x|^(-A) by repeated integration by parts. X_1<d<=X_2,|l|>L: sum (X/d)|hat(ψ)(lX/d)|<<sum_(d<=X_2)sum_(|l|>L)(X/d)(|l|X/d)^(-A)<<X^(1-A)X_2^A L^(1-A)<<X(X_2/X)^(2-A).
- Combine errors and relabel A.

[p. 18] ### Lemma 14 (§3, pp. 18-19)

**Lemma 14.** W C^inf supported on compact subset of (0,inf). For nonzero real α,
int_(-inf)^inf hat(W)(αx^2)dx=(1-sign(α)i)/sqrt(|α|)int_0^inf W(x^2)dx.
- hat(W)(x)<<_A|x|^(-A); W supported on [a,b], 0<a<b. LHS=lim_(K->inf)int_(-K)^K int_a^b W(t)e(-αx^2t)dt dx=lim int_a^b W(t)int_(-K)^K e(-αx^2t)dx dt by Fubini.
- int_K^inf e(-αx^2t)dx=[e(-αx^2t)/(-4πiαxt)]_K^inf-int_K^inf e(-αx^2t)/(4πiαt x^2)dx <<1/(|α|Kt) by parts; analogous negative tail.
- t>=a>0, α fixed nonzero => replace finite inner integral by full Fresnel integral with O(K^(-1)) total error.
[p. 19] - LHS=int_a^b W(t)/((1+sign(α)i)sqrt(|α|t))dt; substitute t=x^2.

[p. 31] ### Corollary 1 (§9, pp. 31-32)

- sum_(n<=N)μ^2(n)a_nχ(n)=sum*_(n<=N)a_nχ(n)+χ(2)sum*_(n<=N/2)a_(2n)χ(n).
[p. 32] - By Cauchy, |sum_(n<=N)μ^2(n)a_nχ(n)|^2<<|sum*_(n<=N)a_nχ(n)|^2+|sum*_(n<=N/2)a_(2n)χ(n)|. [note: second absolute value lacks a square as printed.]
- Suffices odd square-free n. Split S(Q) into four types χ(n)=(n|m), (n|m)(-1|n), (n|m)(2|n), (n|m)(-2|n); twist a_n by 1,(-1|n),(2|n),(-2|n) respectively and apply Theorem 1.

[p. 32] ### Corollary 2 (§9, p. 32)

- f=f_χ conductor, n=kr^2 with k square-free: a_nχ(n)=a_(kr^2)χ(k)sum_(h|(f,r))μ(h).
- Cauchy => |sum_(n<=N)a_nχ(n)|^2<=d(f)sum_(h|f)|sum_(r;h|r)sum_(k<=N/r^2)μ^2(k)a_(kr^2)χ(k)|^2.
- b_(k,h)=sum_(r;h|r)a_(kr^2), a_n supported [1,N]. Last <<Q^ε sum_(h>=1)|sum_(k<=N)μ^2(k)b_(k,h)χ(k)|^2.
- Sum χ, Corollary 1 => <<_ε(QN)^ε(Q+N)sum_h sum_(k<=N)μ^2(k)|b_(k,h)|^2.
- Paper writes sum_(k<=N)μ^2(k)|b_(k,h)|^2=sum_(n_1n_2=□;h^2|(n_1,n_2))|a_(n_1)a_(n_2)|. [note: equality with absolute values printed; triangle inequality gives only <= for arbitrary complex coefficients.]
- Double sum<=sum_(n_1n_2=□)|a_(n_1)a_(n_2)|sum_(h|n_1)1<<N^ε sum_(n_1n_2=□)|a_(n_1)a_(n_2)|; absorb ε.

[p. 33] ### Corollary 3 (§9, p. 33)

- If n_1n_2=□, n_1=kr^2,n_2=ks^2. Count <=sum_(k<=N)(sqrt(N/k))^2<<N log N<<N^(1+ε). Apply Corollary 2.

[p. 33] ### Corollary 4 (§9, p. 33)

- Square-free m: |sum*_(m<=M)sum_(n<=N)a_mb_n(n|m)|<=sum*_(m<=M)|sum b_n(n|m)|<<M^(1/2)(sum*_(m<=M)|sum b_n(n|m)|^2)^(1/2)<<M^(1/2)(M^ε N^(1+ε)(M+N))^(1/2) by Cauchy, Corollary 3.
- General odd m=kr^2 with k odd square-free, b_(n,r)=b_n if (n,r)=1 else 0. Sum equals sum_(r<=M^(1/2))sum*_(k<=M/r^2)sum_(n<=N)a_(kr^2)b_(n,r)(n|k) [note: paper's sum over r omits the odd restriction from m odd].
- Bound <<sum_(r<=M^(1/2))(MN)^ε{(M/r^2)N^(1/2)+(M/r^2)^(1/2)N}<<(MN)^ε(MN^(1/2)+M^(1/2)N)log M. Absorb log.

[p. 33] ### Theorem 2 (§10, pp. 33-38)

- S(Q,s)=sum_(χ in S(2Q)-S(Q))|L(s,χ)|^4; ν(σ)=inf of exponents ν such that S(Q,σ+it)<<(Q+(QT)^(2-2σ))(QT)^ν uniformly in Q,t, T=|t|+1.
[p. 34]

(26) L(s,χ)^2=sum_(n>=1)d(n)χ(n)n^(-s)e^(-n/U)-(1/(2πi))int_(α-i inf)^(α+i inf)L(w,χ)^2 Γ(w-s)U^(w-s)dw, valid 0<=α<σ=Re(s)<=1.
- Γ(x+iy)<<_x exp(-|y|); Cauchy => S(Q,s)<<sum_(χ in S(2Q)-S(Q))|sum_(n>=1)d(n)χ(n)n^(-s)e^(-n/U)|^2+U^(2(α-σ))int_(-inf)^inf S(Q,α+iτ)e^(-|τ-t|)dτ.
- Functional equation: |L(α+iτ,χ)|^4<<(QT)^(2-4α)|L(1-α+iτ,χ)|^4 (paper's T in this formula; next formula uses T_τ); S(Q,α+iτ)<<(QT_τ)^(2-4α)(Q+(QT_τ)^(2α))(QT_τ)^(ν(1-α)+ε). Integral therefore <<(QT)^(2-4α){Q+(QT)^(2α)}(QT)^(ν(1-α)+ε).
- n>N_0=U log^2(QT) negligible. Split O(log N_0) intervals N<n<=2N, N<<N_0. Corollary 3: sum_χ|sum_(N<n<=2N)d(n)χ(n)n^(-s)e^(-n/U)|^2<<Q^ε N^(1-2σ+ε)(Q+N). Cauchy => sum_χ|sum_(n>=1)d(n)χ(n)n^(-s)e^(-n/U)|^2<<(QTU)^ε(Q+U^(2-2σ)) for 1/2<=σ<=1.
[p. 35]

(27) S(Q,s)<<(QTU)^ε{Q+U^(2-2σ)}+U^(2(α-σ))(QT)^(2-4α){Q+(QT)^(2α)}(QT)^(ν(1-α)+ε), for 1/2<=σ<=1, 0<=α<σ.
- σ>1/2: α=1-σ => S(Q,s)<<(QTU)^ε{Q+U^(2-2σ)+(QT/U)^(4σ-2)(Q+(QT)^(2-2σ))(QT)^ν(σ)}.
- U=(QT)^(1+δ), 0<δ<1 => S(Q,s)<<(QT)^(3ε){Q+(QT)^(2-2σ)}{(QT)^δ+(QT)^(ν(σ)-(4σ-2)δ)}. Hence ν(σ)<=max(δ,ν(σ)-(4σ-2)δ), so ν(σ)<=δ since (4σ-2)δ>0. Arbitrary δ gives ν(σ)<=0.
- σ=1/2: α=1/2-ε, ν(1-α)<=0 => (27) gives S(Q,s)<<(QTU)^ε(Q+U)+U^(-2ε)(Q+(QT)^(1-2ε))(QT)^(5ε). U=QT, ε arbitrary => ν(1/2)<=0. Sum dyadic Q.
- Asymptotic, 1/2<σ<1: from (26) separate Σ(s,χ)=sum_(n<=M)d(n)χ(n)n^(-s)e^(-n/U). Use α=1/2,U=QT and preceding estimates:
(28) sum_(χ in S(2Q)-S(Q))|L(s,χ)^2-Σ(s,χ)|^2<<(QT)^(3ε)(QM^(1-2σ)+(QT)^(2-2σ))=o(Q) for |t|<=Q^((2σ-1)/(2-2σ)-δ), M at least fixed power of Q.
(29) sum_(χ in S(2Q)-S(Q))|Σ(s,χ)|^2 is the remaining sum.
[p. 36]

(30) sum_(χ in S(2Q)-S(Q))χ(n)<<(nQ)^(1/2)log n for positive nonsquare integer n (proof below).
- Expand (29):
(31) sum_(m,n=1..M)d(m)d(n)m^(-s)n^(-bar(s))e^(-(m+n)/U)sum_(χ in S(2Q)-S(Q))χ(mn).
- Nonsquare mn contribution <<Q^(1/2)sum_(m,n<=M)1<<Q^(1/2)M^2 via (30) and σ>1/2.
(32) sum*_(q<=Q;(q,k)=1)1=Q prod_(p|2k)(1-p^(-1))prod_(p∤2k)(1-p^(-2))+O(Q^(1/2)d(k)) (proof below).
- Conductors odd square-free, 4 times such integer, or in two cases 8 times such integer. k even: sum_(χ in S(2Q)-S(Q))χ(k^2)=Q prod_(p|k)(1-p^(-1))prod_(p∤k)(1-p^(-2))+O(Q^(1/2)d(k))=(6/π^2)Q prod_(p|k)(1+p^(-1))^(-1)+O(Q^(1/2)d(k)).
- k odd: same sum=(3/2)Q prod_(p|2k)(1-p^(-1))prod_(p∤2k)(1-p^(-2))+O(Q^(1/2)d(k))=(9/π^2)Q prod_(p|2k)(1+p^(-1))^(-1)+O(Q^(1/2)d(k)).
- Both equal (6/π^2)F(k)Q+O(Q^(1/2)d(k)), F multiplicative, F(p^e)=p/(p+1) for every prime p.
[p. 37] - Square mn contribution=(6/π^2)Q sum_(m,n<=M;mn=□)d(m)d(n)m^(-s)n^(-bar(s))e^(-(m+n)/U)F(mn)+O(Q^(1/2)M^2).
- e^(-(m+n)/U)=1+O(M/Q), U=QT: remove for O(M^2). Extend to all square mn with error <<Q sum_(mn=□;mn>M)(mn)^(ε-σ)<<Q sum_(k>M^(1/2))k^(3ε-2σ)<<QM^(3ε-(2σ-1)/2).
- Thus (29)=CQ+O(Q^(1/2)M^2)+O(QM^(3ε-(2σ-1)/2)), where
(33) C=(6/π^2)sum_(mn=□)d(m)d(n)m^(-s)n^(-bar(s))F(mn).
- Choose M=Q^(1/8), hence (29)=CQ+o(Q). By (28) and Cauchy, sum_χ|L(s,χ)^2-Σ(s,χ)| |Σ(s,χ)|=o(Q). Expand |L(s,χ)|^4=|L(s,χ)^2-Σ(s,χ)|^2+|Σ(s,χ)|^2+2Re{(L(s,χ)^2-Σ(s,χ))bar(Σ(s,χ))}; sum to obtain theorem.
- Proof of (30): enough to estimate sum*_(q<=Q)χ_n(q) for nonprincipal character χ_n with conductor of order n. Insert μ^2: sum^odd_(d<=Q^(1/2))μ(d)χ_n(d^2)sum^odd_(k<=Q/d^2)χ_n(k)<<sum_(d<=Q^(1/2))n^(1/2)log n<<(nQ)^(1/2)log n.
[p. 38] - Proof of (32): sum*_(q<=Q;(q,k)=1)1=sum_(a|2k)μ(a)sum_((b,2k)=1)μ(b)sum_(q<=Q;ab^2|q)1
=sum_(a|2k)μ(a)sum_((b,2k)=1;b<=Q^(1/2))μ(b)(Q/(ab^2)+O(1))
=Q prod_(p|2k)(1-p^(-1))sum_((b,2k)=1;b<=Q^(1/2))μ(b)b^(-2)+O(Q^(1/2)d(k)).
- Extend to Euler product: Q prod_(p|2k)(1-p^(-1))prod_(p∤2k)(1-p^(-2))+O(Q^(-1/2))+O(Q^(1/2)d(k)), yielding (32). [note: O(Q^(-1/2)) printed after multiplication by Q; other error allows O(Q^(1/2)).]

[p. 38] ### Theorem 3 (§11, pp. 38-40)

- Suffices to bound number N of χ in S(Q) with L(s,χ) having a zero in square
(34) σ<=Re(s)<σ+1/log(QT), τ<=Im(s)<τ+1/log(QT),
by
(35) N<<(QT)^ε(Q^3 T)^((1-σ)/(2-σ)), |τ|<=T.
- Assume σ>1/2+1/log(QT), else bound trivial. Following [6, Ch. 12], choose Y>>X>>1 and M_X(s,χ)=sum_(n<=X)μ(n)χ(n)n^(-s).
- Case 1: >>N characters with zeros ρ=β+iγ satisfy |int_(-A log(QT))^(A log(QT))L(1/2+iγ+iu,χ)M_X(1/2+iγ+iu,χ)Y^(1/2-β+iu)Γ(1/2-β+iu)du|>>1.
- Case 2: some integer U in [X,Y^2] and >>N(log Y)^(-1) characters with zeros ρ=β+iγ satisfy
(36) |sum_(U<n<=2U)a_nχ(n)n^(-ρ)e^(-n/Y)|>>(log Y)^(-1).
[p. 39] - a_n=a_n(X) from L(s,χ)M_X(s,χ)=sum_(n>=1)a_nχ(n)n^(-s).
- Case 1, (34) => int_(τ-A log(QT))^(τ+1+A log(QT))|L(1/2+iu,χ)M_X(1/2+iu,χ)|du>>Y^(σ-1/2)(log(QT))^(-1).
- Hölder and sum χ:
N(Y^(σ-1/2)(log(QT))^(-1))^(4/3)(log(QT))^(-1/3)
<<int sum_χ|L(1/2+iu,χ)M_X(1/2+iu,χ)|^(4/3)du
<<(int sum_χ|L(1/2+iu,χ)|^4du)^(1/3)(int sum_χ|M_X(1/2+iu,χ)|^2du)^(2/3),
all integrals over [τ-A log(QT),τ+1+A log(QT)].
- First integral O((QT)^(1+ε)) by Theorem 2. For second split V<n<=2V and Cauchy:
int sum_χ|M_X|^2du<<(log X)sum_V int sum_χ|sum_(V<n<=2V)μ(n)χ(n)n^(-1/2-iu)|^2du<<(log X)sum_V(QV)^ε(Q+V)<<(QX)^(2ε)(Q+X) by Corollary 3.
(37) N<<Y^((2-4σ)/3)(QT)^(1/3)(Q+X)^(2/3)(QTY)^(3ε).
- Case 2: assume Y<=(QT)^A for some constant A.
[p. 40] - Partial summation since ρ in (34), s=σ+iτ:
|sum_(U<n<=2U)a_nχ(n)n^(-ρ)e^(-n/Y)|<<|sum_(U<n<=2U)a_nχ(n)n^(-s)e^(-n/Y)|+int_U^(2U)|sum_(U<n<=V)a_nχ(n)n^(-s)e^(-n/Y)|dV/V.
- Cauchy and (36) => first absolute value squared plus int_U^(2U)|sum_(U<n<=V)...|^2dV/V >>(log(QT))^(-2) for >>N(log(QT))^(-1) characters. Sum over S(Q) gives >>N(log(QT))^(-3).
- Corollary 3, |a_n|<=d(n)<<n^ε for any ε>0:
sum_(χ in S(Q))|sum_(U<n<=V)a_nχ(n)n^(-s)e^(-n/Y)|^2<<(QT)^ε(Q+U)U^(1-2σ)e^(-U/Y).
- Hence N<<(QT)^(2ε)(Q+U)U^(1-2σ)e^(-U/Y), some X<=U<=Y^2.
(38) N<<(QT)^(2ε)(QX^(1-2σ)+Y^(2-2σ)).
- Compare case bounds: N<<(QT)^ε{Y^((2-4σ)/3)(QT)^(1/3)(Q+X)^(2/3)+QX^(1-2σ)+Y^(2-2σ)} for any ε>0. [note: paper cites (36) and (37) here, though second case bound is (38).]
- X=Q, Y=(Q^3 T)^(1/(4-2σ)) => N<<(QT)^ε(Q^3 T)^((1-σ)/(2-σ)), i.e. (35). Theorem 3 follows by the stated reduction to squares. [note: reduction to counts of characters with a zero in each square is stated without detailing multiplicities or covering.]

## Computations

[p. 41] No numerical computations, ranges, running times or computational results reported.

## Remarks

[p. 2] Without square-free n, square pairs force a larger diagonal; without square-free m, square moduli also obstruct a bound of the shape in Theorem 1. Montgomery [6, Ch. 9] seeks improvement for N as large as M.
[p. 5] Theorem 2 lacks the t-average in (7) but estimates the fourth instead of second moment; stronger Q-aspect than large-sieve comparisons. The approach does not yield fourth-moment asymptotic at σ=1/2, unlike second-moment results cited.
[p. 6] Theorem 3 improves (8) in Q-aspect but is weaker in T-aspect; Theorem 1 saves in Q only.

## Cites

[p. 1] [1] Elliott 1970: real-character estimate (1.a).
[2] Gallagher 1967: large sieve form giving (3).
[3] Jutila 1975: second moment with t-average (7).
[4] Jutila 1975: zero-density bound (8) and associated prime sum estimate.
[5] Jutila 1981: second moment at 1/2 with explicit main term and error.
[6] Montgomery 1971: Theorems 6.1 and 6.2 for (1),(2); Ch. 9 duality and prior estimate discussion; Chs. 10,12 mean-value and zero-density applications, Ch. 12 zero detection.
[p. 5] Guo (to appear): second-moment asymptotic with power saving (unlisted reference).
