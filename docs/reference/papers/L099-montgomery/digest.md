L099 | pp 1-494 of 494 | done

# Multiplicative Number Theory II: Primes and Sieves

## Results

### [p. 11] 16.1 Exponential integrals

Theorem 16.1. Let r(t), θ(t) be real on [a,b], r continuous, θ differentiable (one-sided derivatives at endpoints if necessary), θ' continuous and nonzero on [a,b]. Suppose Var_[a,b](r/θ') <= 2λ and |r(t)/θ'(t)| <= λ for a <= t <= b. Then |int_a^b r(t) exp(iθ(t)) dt| <= 4λ.

[p. 13] Corollary 16.2. Let r(t), θ(t) be real on [a,b], r continuous, θ differentiable (one-sided at endpoints if necessary), θ' continuous and nonzero on [a,b]. Put ρ(t)=r(t)/θ(t). If ρ is monotonic and -λ <= ρ(t) <= λ on [a,b], then |int_a^b r(t) exp(iθ(t)) dt| <= 4λ. [note: the printed denominator is θ(t), not θ'(t), unlike Theorem 16.1 and its proof.]

Theorem 16.3. Suppose r(t), θ(t) real and continuous on [a,b], 0 < r(t) <= M, θ twice differentiable on [a,b] (one-sided at endpoints if necessary), θ'(t)/r(t) monotonic and 0 < µ <= θ''(t) on [a,b]. Then |int_a^b r(t) exp(iθ(t)) dt| <= 8M/sqrt(µ).

### [p. 15] 16.2 Elementary estimates

Lemma 16.4. For real α let ||α||=min_(n in Z)|α-n|. Then
(16.4) |sum_(n=1..N) e(nα)| <= min(N,1/(2||α||)).

[p. 16] Theorem 16.5 (Kusmin–Landau). Let α_1,...,α_N be real and δ_n=α_(n+1)-α_n for 1 <= n < N. Suppose Δ>0 and Δ <= δ_1 <= ... <= δ_(N-1) <= 1-Δ < 1. Then |sum_(n=1..N) e(α_n)| <= cot(πΔ/2).

[p. 17] Corollary 16.6. Let f real and continuous on [a,b], with continuous derivative on (a,b), f' increasing. Suppose M_1>0 and ||f'(x)|| >= M_1 for all x in (a,b). Then |sum_(a<=n<=b) e(f(n))| <= 2/(πM_1).

[p. 18] Theorem 16.7. Let N be a positive integer, a <= b <= a+N; f twice differentiable on [a,b] with 0 < M_2 <= f''(x) <= AM_2 for a <= x <= b. Then sum_(a<=n<=b) e(f(n)) <<_A M_2^(1/2) N + M_2^(-1/2). The same bound holds for -AM_2 <= f''(x) <= -M_2 by conjugation; likewise for derivatives in Theorems 16.11, 16.12, 16.20 and Corollary 16.21.

[p. 21] Lemma 16.8 (van der Corput). For arbitrary complex z_1,...,z_N and every integer H with 1 <= H <= N,
H^2 |sum_(n=1..N) z_n|^2 <= H(N+H-1) sum_(n=1..N)|z_n|^2 + 2(N+H-1) sum_(h=1..H-1)(H-h)|sum_(n=1..N-h) z_(n+h) conj(z_n)|.

[p. 22] Theorem 16.9 (van der Corput). If {u_n} is a real sequence such that {u_(n+h)-u_n} is uniformly distributed for each positive integer h, then {u_n} is uniformly distributed.

Corollary 16.10 (Weyl). Let P(x)=sum_j c_j x^j be a polynomial with real coefficients. If c_j is irrational for some j>0, then {P(n)} is uniformly distributed mod 1.

[p. 23] Theorem 16.11. Let N be a positive integer, a <= b <= a+N and 0 < M_3 <= f'''(x) <= AM_3 on [a,b]. Then
sum_(a<=n<=b) e(f(n)) <<_A N(M_3^(1/6)+N^(-1/4)+N^(-3/4) M_3^(-1/4)).

[p. 24] Theorem 16.12. Let N be a positive integer, r an integer >=2, a <= b <= a+N and 0 < M_r <= f^(r)(x) <= AM_r on [a,b]. Put R=2^r. Then
sum_(a<=n<=b) e(f(n)) <<_(A,r) N(M_r^(1/(R-2))+N^(-2/R)+(N^r M_r)^(-2/R)).

[p. 25] Theorem 16.13. Suppose 0 < δ <= 1/2, f continuous and monotonic on [a,b] and -1+δ <= f'(x) <= 1-δ on [a,b]. Then
sum_(a<=n<=b) e(f(n)) = int_a^b e(f(x)) dx + O_δ(1).
[note: printed hypothesis is monotonicity of f, whereas the proof requires f' increasing or decreasing.]

[p. 27] Lemma 16.14. If σ>=0, s!=1 and τ<=x<=y, then
(16.20) sum_(x<n<=y) n^(-s) = (y^(1-s)-x^(1-s))/(1-s)+O(x^(-σ)).

[p. 28] Theorem 16.15. Suppose σ>0, s!=1 and x>=τ. Then
(16.21) ζ(s)=sum_(n<=x) n^(-s)+x^(1-s)/(1-s)+O(x^(-σ)).
[note: the printed plus sign with denominator 1-s disagrees with (16.23) and the subtraction of (16.20) in the proof.]
In particular if σ>0, s!=1 and τ<=x<=Cτ,
(16.22) ζ(s)=sum_(n<=x) n^(-s)+O(τ^(-σ)).

[p. 29] Theorem 16.16. Let τ=|t|+4. For every real t, ζ(1/2+it) << τ^(1/6) log τ.

[p. 30] Theorem 16.17. Let χ be a Dirichlet character mod q. Then
(16.29) sum_(n<=x) χ(n)n^(-it)=E_0(χ)(φ(q)/q)x^(1-it)/(1-it)+O((qτ)^(1/2) log(qτ)).

### [p. 35] 16.3 van der Corput's method

Theorem 16.18. Let f real valued, f' continuous and increasing on [a,b], α=f'(a), β=f'(b).
(16.32) sum_(a<=n<=b)e(f(n))=sum_(α-1<=ν<=β+1) int_a^b e(f(x)-νx)dx+O(log(2+β-α)).

[p. 37] Theorem 16.19. Let g real valued and thrice continuously differentiable on [a,b], with x_0 in [a,b] such that g'(x_0)=0, and
(16.34) 0<M_2<=g''(x) (x in [a,b]).
If |g'''(x)|<=M_3 for x in [a,b], then
(16.37) int_a^b e(g(x))dx=e(g(x_0)+1/8)g''(x_0)^(-1/2)+O(R_1)+O(R_2),
where
(16.36) R_1=min(M_2^(-1)(x_0-a)^(-1),M_2^(-1/2))+min(M_2^(-1)(b-x_0)^(-1),M_2^(-1/2)),
[p. 38]
(16.38) R_2=M_2^(-1)M_3^(1/3).
If additionally g^(4)(x) exists, is continuous and |g^(4)(x)|<=M_4 for x in [a,b], may take
(16.39) R_2=(b-a)M_2^(-2)M_4+(b-a)M_2^(-3)M_3^2.
If instead of (16.34)
(16.40) g''(x)<=-M_2<0,
apply theorem to -g and conjugate (16.37), replacing main term by
(16.41) e(g(x_0)-1/8)|g''(x_0)|^(-1/2).

[p. 41] Theorem 16.20. N positive integer, a<=b<=a+N; f thrice continuously differentiable on [a,b], 0<M_2<=f''(x)<=AM_2, |f'''(x)|<=M_3. Let α=f'(a), β=f'(b), x_ν defined by f'(x_ν)=ν for every integer ν in [α,β]. Then
(16.48) sum_(a<=n<=b)e(f(n))=sum_(α<=ν<=β)e(f(x_ν)-νx_ν+1/8)/sqrt(f''(x_ν))+O_A(E_1+E_2),
E_1=log(2+M_2 N)+M_2^(-1/2),
(16.49) E_2=M_3^(1/3)N.
If moreover f^(4) exists, continuous and |f^(4)(x)|<=M_4 on [a,b], (16.49) may be replaced by
(16.50) E_2=(M_4/M_2)N^2+(M_3^2/M_2^2)N^2.
If instead 0<M_2<=-f''(x)<=AM_2, use α=f'(b), β=f'(a), replace 1/8 by -1/8 and f''(x_ν) by -f''(x_ν) in the RHS sum.

[p. 43] Corollary 16.21. I subinterval of [N,2N], f has four continuous derivatives on I, and positive reals A,λ,θ satisfy 0<λN^(-θ-1)<=f^(2)(x)<=AλN^(-θ-1), |f^(3)(x)|<=AλN^(-θ-2), |f^(4)(x)|<=AλN^(-θ-3) for x in I. Then error in (16.48) <<_A log(2+λN^(-θ))+λ^(-1/2)N^((θ+1)/2).

Definition 16.1. N,λ,θ,ε positive real, r positive integer, I subinterval of [N,2N]. Let
(16.55) φ(x)=λx^(1-θ)/(1-θ) when θ!=1, λ log x otherwise.
F(N,I,λ,θ,r,ε) is the class of f r-times continuously differentiable on I with, for 1<=s<=r and x in I,
(16.56) |f^(s)(x)-φ^(s)(x)|<ε|φ^(s)(x)|.

[p. 44] Definition 16.2. An exponent pair is a pair (k,l) of reals with
(16.57) 0<=k<=1/2<=l<=1
such that for every θ>0 there exist integer r=r(k,l,θ)>=2 and ε=ε(k,l,θ), 0<ε<1/2, for which for every N>0, λ>0, I subset [N,2N] and f in F(N,I,λ,θ,r,ε),
(16.58) sum_(n in I)e(f(n))<<(λN^(-θ))^k N^l+λ^(-1)N^θ.

[p. 47] Lemma 16.22. Suppose f in F(N,[a,b],λ,θ,r,ε), and 1<=h<=min(b-a,2εN/(r+θ)). Let J=[a,b-h], f_1(x)=f(x;h)=f(x)-f(x+h). Then f_1 in F(N,J,λθh,θ+1,r-1,3ε).

[p. 48] Theorem 16.23. (Process A) If (k,l) exponent pair, so is (k',l')=A(k,l)=(k/(2k+2),(k+l+1)/(2k+2)).

[p. 51] Lemma 16.24. Suppose f in F(N,[a,b],λ,θ,r,ε); α=f'(b), β=f'(a), g and ψ defined by (16.70), (16.71), (16.74). There is positive C=C(θ,r) such that |g^(s)(y)-ψ^(s)(y)|<Cε|ψ^(s)(y)| whenever 1<=s<=r and y in [α,β].

[p. 52] Theorem 16.25. (Process B) If (k,l) exponent pair, so is (k',l')=B(k,l)=(l-1/2,k+1/2).

[p. 54] Theorem 16.26. Let τ=|t|+4 and (k,l) exponent pair. Then for any real t, ζ(1/2+it)<<τ^((k+l)/2-1/4)log τ.

[p. 55] Corollary 16.27. Let τ=|t|+4. For any real t, ζ(1/2+it)<<τ^(27/164)log τ.

[p. 56] Theorem 16.28. Suppose (k,l) exponent pair, θ>0. Let r=r(k,l,θ), ε=ε(k,l,θ), N>0, λ>0, I subset [N,2N], f in F(N,I,λ,θ,r,ε). Then sum_(n in I)s(f(n))<<(λN^(-θ))^(k/(k+1))N^((k+l)/(k+1))+λ^(-1)N^θ.

[p. 57] Theorem 16.29. Let Δ(x)=sum_(n<=x)d(n)-x log x-(2C_0-1)x, (k,l) exponent pair. If (k,l)!=(1/2,1/2), then Δ(x)<<x^((k+l)/(2k+2)).

[p. 58] Corollary 16.30. With Δ(x) as in Theorem 16.29, Δ(x)<<x^(27/82).

### [p. 67] Chapter 17: Estimates for sums over primes

[p. 68] Vaughan's identity (17.5) and decomposition (17.6), Type I estimates (17.8),(17.9), Type II estimates (17.11),(17.15) in Proofs.

[p. 79] Theorem 17.1. Let S(α)=sum_(n=1..N) Λ(n)e(nα). If (a,q)=1 and |α-a/q|<=1/q^2, then
(17.29) S(α)<<(N q^(-1/2)+N^(4/5)+N^(1/2)q^(1/2))(log N)^(5/2).

[p. 88] Theorem 17.2 (Piatetski-Shapiro 1953). For a real a>1 let π_a(x) count integers n<=x such that floor(n^a) is prime and put α=1/a. If 1<a<12/11, then π_a(x)=α sum_(p<=x^a) p^(α-1)+O(x^((11a+14)/26) log x). In particular π_a(x)~x/(a log x) as x->inf for 1<a<12/11.

[p. 89] Lemma 17.3. Fix α with 0<α<1, suppose 1<=M<=M'<=2M. Then sum_(M<m<=M') e(cm^α)<<|c|^(1/2)M^(α/2)+|c|^(-1/2)M^(1-α/2) uniformly for nonzero real c.

### [p. 100] 17.4 Digit sums of primes

Lemma 17.4. Let M,N be integers with N>=2. Then for each integer n there exists a weight w(n) with w(n)>=1 for M+1<=n<=M+N, w(n)>=0 otherwise, such that W(α)=sum_(n=-inf..inf)w(n)e(nα) satisfies max_α|W(α)|=W(0)<<N and W(α)=0 if ||α||>=1/N.

[p. 101] Lemma 17.5. Let T_J(θ)=sum_(0<=n<2^J)(-1)^s(n)e(nθ), s(n) sum of binary digits of n. Then max_θ|T_J(θ)|≍(sqrt(3))^J.

[p. 103] Lemma 17.6. Let g(θ)=sin(πθ)sin(2πθ), h(θ)=|g(θ)|+|g(θ+1/4)|+|g(θ+1/2)|+|g(θ+3/4)|. Then max_θ h(θ)=h(1/8)=sqrt(2+sqrt(2)).

[p. 104] Lemma 17.7. Let β=0.057111674... be determined by 4^β=2/sqrt(2+sqrt(2)). Then sum_(a=1..2^J)|T_J(θ+a/2^J)|<<2^((3/2-β)J) uniformly in θ.

[p. 105] Lemma 17.8. Let θ be real. Suppose δ_1<=δ_2/12, N>=3/δ_2, and nθ in I=[ϕ-δ_1,ϕ+δ_1] (mod 1) for at least δ_2 N integers n in [1,N]. Then there exists integer q with 1<=q<=9/δ_2 such that
(17.69) ||qθ||<=3δ_1/(δ_2 N).

[p. 106-107] Theorem 17.9. (Mauduit–Rivat 2010) Let s(n) denote sum of binary digits of n. Then
(17.70) sum_(n<=N)(-1)^s(n) Λ(n)<<N^(1-1/263).

### [p. 123] Chapter 18: Additive Prime Number Theory

[p. 124-125] Theorem 18.1. (Vinogradov 1937) Let S_3(n)=prod_(p|n)(1-1/(p-1)^2) prod_(p not dividing n)(1+1/(p-1)^3), ls_3(n)=sum_(m_1+m_2+m_3=n,m_i>1) prod_(i=1..3)1/log m_i. Then for any fixed positive A, r_3(n)=S_3(n) ls_3(n)+O(n^2(log n)^(-A)), and ls_3(n)=(1/2)n^2(log n)^(-3)(1+O(1/log n)).

[p. 125] Lemma 18.2. Suppose |α-a/q|<=1/q^2, (a,q)=1, and S(α) defined by (18.2). Then S(α)<<(Xq^(-1/2)+X^(4/5)+X^(1/2)q^(1/2))(log X)^(3/2).

Lemma 18.3. Let U(β)=sum_(1<m<=X)e(mβ)/log m. Then U(β)<<Y/log Y, where Y=min(X,||β||^(-1)).

[p. 131-132] Theorem 18.4. Let ψ_2(n)=sum_(m<n)Λ(m)Λ(n-m). Then for any fixed A>0, sum_(n<=X)(ψ_2(n)-S_2(n)n)^2<<X^3(log X)^(-A).

[p. 132] Corollary 18.5. Let E(X) count even natural numbers n<=X not the sum of two primes. Then E(X)<<X/(log X)^A for any fixed A>0.

Lemma 18.6. Let S_2(n,P)=sum_(q<=P)(µ(q)^2/φ(q)^2)c_q(n). Then sum_(n<=X)(S_2(n)-S_2(n,P))^2<<P^(-2)X(log X)^3 for X>=2.

[p. 138] Theorem 18.7. Assume GRH. Then sum_(1<=n<=X)(ψ_2(n)-S_2(n)n)^2<<X^(5/2)(log X)^5.

Corollary 18.8. Assume GRH. Let E(X) count even integers n<=X not the sum of two primes. Then E(X)<<X^(1/2)(log X)^5.

Corollary 18.9. Assume GRH. Let ψ_3(n)=sum_(m_1+m_2+m_3=n)Λ(m_1)Λ(m_2)Λ(m_3). Then ψ_3(n)=(1/2)S_3(n)n^2+O(n^(7/4)(log n)^3), with S_3(n) as in Theorem 18.1.

[p. 140] Lemma 18.10. Assume GRH. Let ψ(X,χ,β)=sum_(n<=X)Λ(n)χ(n)e(nβ), ψ'(X,χ,β)=ψ(X,χ,β)-E_0(χ)V(β), V(β) as in (18.17). Then for |β|<=1, ψ'(X,χ,β)=-sum_(|γ|<=X^2)I(β,γ)+O((log qX)^2), where 1/2+iγ are the nontrivial zeros of L(s,χ), and I(β,γ)=int_2^X e(βx)x^(-1/2+iγ)dx.

[p. 141] Lemma 18.11. For real β,γ let I(β,γ) be as in Lemma 18.10. If |γ|<=1, then I(β,γ)<<X^(1/2). If 1<=|γ|<=10|β|X, then I(β,γ)<<|β|^(-1/2). If |γ|>=1 and |γ|>=10|β|X, then I(β,γ)<<X^(1/2)/|γ|.

[p. 142] Lemma 18.12. Assume GRH, ψ'(X,χ,β) as in Lemma 18.10. Then
(18.27) ψ'(X,χ,β)<<(X^(1/2)+|β|^(1/2)X)(log qX)^2.

[p. 146] Theorem 18.13. Assume GRH. Let δ>0, χ any character modulo q. Then int_(-δ)^δ |ψ'(X,χ,β)|^2 dβ<<δX(log qX)^4.

Corollary 18.14. Assume GRH. Then sum_(a=1..q,(a,q)=1)int_(-δ)^δ |S(a/q+β)-(µ(q)/φ(q))V(β)|^2 dβ<<δqX(log qX)^4.

[p. 148] Theorem 18.15. Suppose 1/2<r<1, R=1/(1-r). Then sum_(n=1..inf)(ψ_2(n)-S_2(n)n)^2 r^(2n)>>R^2(log R)^2.

Corollary 18.16. As X->inf, sum_(n<=X)(ψ_2(n)-S_2(n)n)^2=Ω(X^2(log X)^2), and ψ_2(n)-S_2(n)n=Ω(n^(1/2)log n).

### [p. 150] 18.5 Prime k-tuples

[p. 151] Quantitative twin prime conjecture (unnumbered): for fixed positive even h, as X->inf,
(18.38) sum_(n<=X-h) Λ(n)Λ(n+h)~S_2(h)X.

Definition 18.1. Let h=(h_1,...,h_k) be a k-tuple of distinct nonnegative integers; ν_p(h) is the number of different residue classes mod p among them. If ν_p(h)<p for every prime p, h is admissible.

Conjecture 18.1. (The prime k-tuple conjecture) If h is admissible, infinitely many positive integers n have n+h_1,...,n+h_k simultaneously prime.

[p. 152] Theorem 18.17. Suppose k>=2 and primes p_1,...,p_k satisfy k<p_1<p_2<...<p_k. Then h=(p_1,...,p_k) is admissible. If these p_j are the least distinct primes >k, then p_k-p_1<k log k+k log log k+O(k).

[p. 156] Conjecture 18.2. Suppose h=(h_1,...,h_k) is an admissible k-tuple of distinct integers. Then R(X;h)~XS(h) as X->inf, with S(h) given by (18.41).

Theorem 18.18. (Gallagher, 1976) Let k>=2 be fixed, H run through positive integers. Hcal=set of k-tuples h of distinct integers h_1,...,h_k with 1<=h_j<=H; A=subset of those h also admissible. Then sum_(h in A) S(h)=H^k+O(H^(k-1+ε)).

### [p. 161] 18.6 The distribution of primes in short intervals

[p. 162] Conjecture 18.3. Let m_n(λ) be defined as above (18.48). Let C be an arbitrary positive number. Then for any given n, lim_(M->inf) (1/M)sum_(m=1..M)(π(m+λ log m)-π(m))^n=m_n(λ), uniformly for 0<λ<=C.

[p. 163] Conjecture 18.4. Let P_r(M,λ) be the number of m<=M for which (m,m+λ log m] contains exactly r primes. Then P_r(M,λ)~exp(-λ)(λ^r/r!)M as M->inf, provided |r-λ|<<sqrt(1+λ).

### [p. 169] Chapter 19: The Large Sieve

[p. 170] Lemma 19.1. (Sobolev) Suppose a<b and f continuous complex-valued, with piecewise continuous and bounded first derivative on [a,b]. Then
(19.5) |f((a+b)/2)|<=1/(b-a) int_a^b |f(x)|dx+(1/2)int_a^b |f'(x)|dx,
and
(19.6) |f(x)|<=1/(b-a)int_a^b |f(u)|du+int_a^b |f'(u)|du
for any x in [a,b].

[p. 171] Lemma 19.2. (Gallagher 1967) Let g continuous, period 1, with piecewise continuous and bounded first derivative. Suppose δ>0 and x_1,...,x_R well-spaced mod 1 as in (19.2). Then sum_(r=1..R)|g(x_r)|^2 <= (1/δ)int_0^1 |g(x)|^2dx+(int_0^1|g(x)|^2dx)^(1/2)(int_0^1|g'(x)|^2 x)^(1/2). [note: last differential printed x without d.]

[p. 172] Theorem 19.3. Suppose M,N integers, N>=1, T trigonometric polynomial (19.1), δ>0, x_r well-spaced as in (19.2). Then sum_(r=1..R)|T(x_r)|^2<=(1/δ+πN)sum_(n=M+1..M+N)|c_n|^2.

[p. 173] Theorem 19.4. Suppose M,N integers, N>=1, T as in (19.1), 0<δ<=1, x_r well-spaced as in (19.2). Then sum_(r=1..R)|T(x_r)|^2<=(N+1/δ-1)sum_(n=M+1..M+N)|c_n|^2.

[p. 174] Corollary 19.5. Let M,N integers, N>=1, T as in (19.1). Then for any positive integer Q, sum_(q=1..Q)sum_(a=1..q,(a,q)=1)|T(a/q)|^2<=(N+Q^2)sum_(n=M+1..M+N)|c_n|^2.

### [p. 179] 19.2 Mean square distribution in arithmetic progressions

[p. 180] Lemma 19.6. Let T,Z(q,h),Z be as in (19.1),(19.9),(19.11). Then q sum_(h=1..q)|Z(q,h)-Z/q|^2=sum_(a=1..q-1)|T(a/q)|^2 for arbitrary complex c_n.

[p. 181] Theorem 19.7. Let Ncal subset [M+1,M+N] be a set of Z integers; Z(q,h)=#n in Ncal with n≡h (mod q). For any positive integer Q,
sum_(p<=Q) p sum_(h=1..p)(Z(p,h)-Z/p)^2<=(N+Q^2)Z.

Corollary 19.8. Let Ncal subset [M+1,M+N] be a set of Z integers. Choose 0<τ<=1, let Pcal be the set of primes p<=Q such that Z(p,h)=0 for at least τp residue classes h (mod p), P=card Pcal. Then Z<=(N+Q^2)/(τP).

[p. 182] Theorem 19.9. Fix a>2. The number of primes p, 2<p<=x, for which n_2(p)>(log p)^a is <x^(2/a+o(1)).

[p. 183] Theorem 19.10. (Linnik 1942) If δ>0, the number of primes p<=x with n_2(p)>p^δ is <<_δ loglog x.

Theorem 19.11. (Erdős 1961) Suppose δ>=0 is chosen so that n_2(p)<p^(δ+ε) for all p>p_0(ε). Let γ be a fixed real number with γ<1/δ. Then as x->inf
(19.15) sum_(2<p<=x)n_2(p)^γ~c(γ)π(x),
where c(γ)=sum_(k=1..inf)p_k^γ/2^k and 2=p_1<p_2<... are the primes.

[p. 184] Lemma 19.12. (Montgomery 1968) For M+1<=n<=M+N let c_n be given. For each prime p let D(p) collect residue classes d (mod p) for which c_n=0 whenever n≡d (mod p); δ(p)=card D(p), R(p) its complement of p-δ(p) classes. T(x), Z(q,h), Z as (19.1),(19.9),(19.11). If q squarefree, then
(19.16) sum_(a=1..q,(a,q)=1)|T(a/q)|^2>=|Z|^2 prod_(p|q)δ(p)/(p-δ(p)).
[note: p-δ(p)=0 if all c_n=0; source does not specify a convention in this degenerate case.]

[p. 186] Theorem 19.13. Let Ncal be a set of Z integers in M+1<=n<=M+N. For every prime p, δ(p) is number of residue classes (mod p) represented by no member n in Ncal. For any integer Q>=1,
Z<=(N+Q^2)/L, L=sum_(q<=Q)µ(q)^2 prod_(p|q)δ(p)/(p-δ(p)).

[p. 187] Theorem 19.14. (Huxley 1972) For M+1<=n<=M+N let c_n be given. For each prime p let D(p) collect residue classes d (mod p) for which c_n=0 whenever n≡d (mod p); δ(p)=card D(p), R(p) its complementary set of p-δ(p) classes (mod p). For general q let R(q) be classes r (mod q) with r in R(p) for every p|q, r(q)=card R(q). Let T(x), Z(q,h), Z be as (19.1),(19.9),(19.11). If q squarefree, then
(19.21) sum_(a=1..q,(a,q)=1)|T(a/q)|^2=|Z|^2 prod_(p|q)δ(p)/(p-δ(p))+sum_(a=1..q,(a,q)=1)|sum_(r in R(q))e(ar/q)(Z(q,r)-Z/r(q))|^2.

### [p. 195] 19.3 Character sums

Lemma 19.15. Let S(χ) as (19.28), T(x) as (19.1). Then
(19.29) (q/φ(q))sum_χ^* |S(χ)|^2<=sum_(a=1..q,(a,q)=1)|T(a/q)|^2,
where sum_χ^* is over primitive characters mod q.

[p. 196] Theorem 19.16. M,N integers, N>=1; S(χ) as (19.28). For any integer Q>=1 and arbitrary complex c_n,
sum_(q<=Q)(q/φ(q))sum_χ^*|S(χ)|^2<=(N+Q^2)sum_(n=M+1..M+N)|c_n|^2.

### [p. 199] 19.4 Maximal variants

Theorem 19.17. (Uchiyama 1972) For given real or complex c_n let T*(x)=max_(1<=n<=N)|sum_(m=M+1..M+n)c_m e(mx)|. Suppose x_1,...,x_K are well-spaced, ||x_j-x_k||>=δ for j!=k. Then [p. 200] sum_(k=1..K)T*(x_k)^2<<(N log 2N+δ^(-1)(log 2N)^2)sum_(n=M+1..M+N)|c_n|^2.

[p. 201] Theorem 19.18. Let x_1,...,x_R be points of T satisfying (19.2), C_H as (19.32), a_n arbitrary complex for M+1<=n<=M+N. Then sum_(r=1..R)max_(1<=K<=N)|sum_(n=M+1..M+K)a_n e(nx_r)|^2<=C_H(δ^(-1)+πN)sum_(n=M+1..M+N)|a_n|^2.

[p. 202] Theorem 19.19. If M,N,Q are positive integers, for arbitrary complex a_m,b_n,
(19.33) sum_(q<=Q)(q/φ(q))sum_χ^* sup_y |sum_(1<=m<=M,1<=n<=N,mn<=y)a_m b_n χ(mn)|<<(M+Q^2)^(1/2)(N+Q^2)^(1/2)(sum_(m=1..M)|a_m|^2)^(1/2)(sum_(n=1..N)|b_n|^2)^(1/2) log 2MN.

### [p. 213] Chapter 20: Primes in arithmetic progressions: III; 20.1 Averages of |ψ(x,χ)|

Theorem 20.1. For arbitrary Q>=1 and x>=2,
(20.1) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|ψ(y,χ)|<<(x+x^(5/6)Q+x^(1/2)Q^2)(log x)^3.

### [p. 217] 20.2 The Bombieri–Vinogradov Theorem

[p. 218] Theorem 20.2. (The Bombieri–Vinogradov Theorem) Let A be a fixed positive number. Then
(20.15) sum_(q<=Q)E*(x,q)<<x^(1/2)Q(log x)^3
for x^(1/2)(log x)^(-A)<=Q<=x^(1/2), E* as in (20.14).

[p. 219] Conjecture 20.1. If (a,q)=1 and q<=x, then ψ(x;q,a)=x/φ(q)+O(x^(1/2+ε)/q^(1/2)).

Conjecture 20.2. (The Elliott–Halberstam Hypothesis) Let A and ε be fixed positive numbers. Then sum_(q<=Q)E*(x,q)<<x(log x)^(-A) provided Q<=x^(1-ε).

[p. 221] Corollary 20.3. For (a,q)=1 let E_ϑ(x;q,a)=ϑ(x;q,a)-x/φ(q), E_π(x;q,a)=π(x;q,a)-li(x)/φ(q); E_ϑ(x,q)=sup_(a,(a,q)=1)|E_ϑ(x;q,a)|, E_π(x,q)=sup_(a,(a,q)=1)|E_π(x;q,a)|; E_ϑ*(x,q)=sup_(y<=x)E_ϑ(y,q), E_π*(x,q)=sup_(y<=x)E_π(y,q). Let A>0 be fixed. Then
(20.23) sum_(q<=Q)E_ϑ*(x,q)<<x^(1/2)Q(log x)^3,
(20.24) sum_(q<=Q)E_π*(x,q)<<x^(1/2)Q(log x)^2
provided x^(1/2)(log x)^(-A)<=Q<=x^(1/2).

[p. 222] Corollary 20.4. Let A>0 be fixed. Then
(20.25) sum_(q<=Q)q E*(x,q)^2<<x^(3/2)Q(log x)^4,
(20.26) sum_(q<=Q)q E_ϑ*(x,q)^2<<x^(3/2)Q(log x)^4,
(20.27) sum_(q<=Q)q E_π*(x,q)^2<<x^(3/2)Q(log x)^2
provided x^(1/2)(log x)^(-A)<=Q<=x^(1/2).

### [p. 222] 20.3 Applications of the Bombieri–Vinogradov Theorem

[p. 223] Theorem 20.5. The number of representations of a positive integer n as a sum of a prime and the product of two positive integers is
sum_(p<n)d(n-p)=(ζ(2)ζ(3)/ζ(6))prod_(p|n)(1-p/(p^2-p+1)) n+O(n loglog(3n)/log n).
[note: statement's range is all positive n, but log n in denominator requires n>1.]

[p. 225] Lemma 20.6. Let S(α), T(α), R(N;h) be as defined above. Then int_0^1|S(α)T(α)|^2 dα=HN log N+2 sum_(h=1..H)(H-h)R(N;h)+O(HN).

[p. 226] Lemma 20.7. Let T(α) as above. If 2<=H<=Q, then sum_(q<=Q)(µ(q)^2/φ(q)^2)sum_(a=1..q,(a,q)=1)|T(a/q)|^2=H log Q+H^2+O(H log H).

[p. 227] Lemma 20.8. Let E_ϑ(N;q,a) be as in Corollary 20.3, U(a/q) as (20.34). If (a,q)=1 and q<=N, then |S(a/q)|^2>=µ(q)^2 N^2/φ(q)^2+U(a/q)+O(N log N).

[p. 228] Lemma 20.9. For positive integers q,H, sum_(m=1..q)|sum_(a=1..q,(a,q)=1)|T(a/q)|^2 e(am/q)|<=q d(q) H. [note: proof on p. 229 obtains q d(q) H^2, which is the bound used in Lemma 20.10. Statement retained.]

[p. 229] Lemma 20.10. If N^(1/2)(log N)^(-A)<=Q<=N^(1/2), then sum_(q<=Q)sum_(a=1..q,(a,q)=1)|T(a/q)|^2 U(a/q)<<H^2 N^(7/4) Q^(1/2)(log N)^4.

Theorem 20.11. (Bombieri–Davenport 1966) Let E as in (20.33). Then E<=1/2.

### [p. 238] 20.4 Mean square distribution

Theorem 20.12. Let A be fixed. If x/(log x)^A<=Q<=x, then
(20.38) sum_(q<=Q)sum_(a=1..q,(a,q)=1)(ψ(x;q,a)-x/φ(q))^2<<Qx log x.

[p. 239] Lemma 20.13. There exist absolute constants a,b such that for y>=1,
(20.40) sum_(n<=y)(1-n/y)^2/φ(n)=(ζ(2)ζ(3)/ζ(6))log y+a+(log y)/y+b/y+O_ε(y^(-3/2+ε)).

[p. 240] Theorem 20.14. Let A>0 be fixed. If x/(log x)^A<=Q<=x, then
(20.41) sum_(q<=Q)sum_(a=1..q,(a,q)=1)(ψ(x;q,a)-x/φ(q))^2=Qx log Q+O(Qx).

### [p. 251] Chapter 21: Sieves II; 21.1 Refresher on sieves

[p. 257] Theorem 21.1. (Selberg 1947) Suppose (21.3),(21.2),(21.7) hold, and ρ is multiplicative with 0<=ρ(p)<1. Let D be a divisor closed subset of divisors of P(z). Then S(A,P,z)<=X/(sum_(n in D)g(n))+sum_(l,m in D)λ(l)λ(m)r([l,m]), where g(n)=prod_(p|n)ρ(p)/(1-ρ(p)). Moreover |λ|<=1.

[p. 258] Lemma 21.2. (Buchstab's identity 1938) Suppose 2<=w<=z. Then S(A,P,w)=S(A,P,z)+sum_(w<=p<z)S(A^p,P,p).

[p. 260] Theorem 21.3. Suppose z>1. Then S(A,P,z)=sum_(m|P(z))µ(m)σ(m)A(m)+sum_(m|P(z))µ(m)τ(m)S(A^m,P,l(m)), where σ(m)=0 or 1, σ(1)=1 and τ(m)=σ(m/l(m))-σ(m) with l as (21.11).

[p. 262] Theorem 21.4. Suppose for every prime p in P with p<z, 0<=ρ(p)<p, and for every m|P(z) (21.12) holds. Then XS^-+r^-<=S(A,P,z)<=XS^++r^+, where S^±=V(z)-sum_(m|P(z))µ(m)τ^±(m)ρ(m)V(l(m)), R^±=sum_(m|P(z))µ(m)σ^±(m)R(m), σ^±(m)=0 or 1, σ^±(1)=1, ∓µ(m)(σ^±(m/l(m))-σ^±(m))>=0, and (21.3) holds.
[note: printed hypothesis is ρ(p)<p whereas proof requires ρ(p)<1; statement prints R^± in its definition and r^± in bound, and uses signed R(m) terms rather than the absolute values needed to bound errors. Preserve (21.15) separately.]

### [p. 266] 21.2 The Rosser–Iwaniec sieve

[p. 267-268] Theorem 21.5. Let S_k(y,z) be as in (21.18). Then XS^-(y,z)+R^-<=S(A,P,z)<=XS^+(y,z)+R^+, where S^+(y,z)=V(z)+sum_(r=1..inf)S_(2r-1)(y,z), S^-(y,z)=V(z)-sum_(r=1..inf)S_(2r)(y,z), and R^± satisfies (21.15), so
(21.19) |R^±|<=R*=sum_(m<y,m|P(z))|R(m)|.

[p. 270] Lemma 21.6. Suppose 0<=ρ(p)<1 and (21.26) holds.
(a) If 2<=w<z, then
(21.29) sum_(w<=p<z)ρ(p)<κ log(log z/log w)+C/log w.
(b) Suppose s<u, 2<=y^(1/u)<y^(1/s), η nonnegative, continuous and decreasing on [s,u], differentiable on (s,u) with continuous uniformly bounded derivative. Then
(21.30) sum_(y^(1/u)<=p<y^(1/s))ρ(p)(V(p)/V(y^(1/s)))η(log y/log p)<=s^(-κ) int_s^u κt^(κ-1)η(t)dt+C u^(κ+1)s^(-κ)η(s)/log y.

[p. 273] Lemma 21.7. (In §21.2.1, κ=1, 1.75<=β<=3.) When s>=β let ϖ(s,β)=exp(s)s^(-1)int_s^inf (t-1)^(-1)exp(-max(β,t-2))dt, Υ(β)=sup_(s>=β)ϖ(s,β). Then 0<Υ(β)<1.

[p. 276] Lemma 21.8. There is a positive constant δ such that if 7/4<=β<=3 and s=(log y)/log z, then XV(z)(f_-(s)+O(exp(-s)(log y)^(-δ)))-R*<=S(A,P,z)<=XV(z)(f_+(s)+O(exp(-s)(log y)^(-δ)))+R*, where f_± satisfy (21.39),(21.40), R* satisfies (21.19). Moreover f_+ differentiable for s>0,s!=β+1 and continuous at β+1; f_- differentiable for s>β and continuous from right at β, and
(21.51) f_+(s)=(β+1)f_+(β+1)s^(-1) (0<s<=β+1),
(21.52) f_-(s)=0 (0<s<β),
(21.53) (sf_+(s))'=f_-(s-1) (s>β+1),
(21.54) (sf_-(s))'=f_+(s-1) (s>β).
(21.55) f_±(s)=1+O(exp(-s)) as s->inf.

### [p. 284] 21.3 The linear sieve

Theorem 21.9. Suppose (21.3),(21.26) hold with κ=1. There is a positive constant δ such that when s=(log y)/log z, XV(z)(f_-(s)+O(exp(-s)(log y)^(-δ)))-R*<=S(A,P,z)<=XV(z)(f_+(s)+O(exp(-s)(log y)^(-δ)))+R*, with R* as (21.19).
[p. 285] Moreover f_+ differentiable for s>0, f_- differentiable for s>0,s!=2, and
(21.64) f_+(s)=2 exp(C_0)s^(-1) (0<s<=3),
(21.65) f_-(s)=0 (0<s<=2),
(21.66) f_-(s)=2 exp(C_0)s^(-1)log(s-1) (2<=s<=4),
(21.67) (sf_+(s))'=f_-(s-1) (s>2),
(21.68) (sf_-(s))'=f_+(s-1) (s>1).
(21.69) f_±(s)=1+O(exp(-s)) as s->inf.
[note: printed s>1 in (21.68) is inconsistent with (21.65) on 1<s<2; preserved.]

[p. 285] Corollary 21.10. Suppose (21.3),(21.26) hold with κ=1 and sum_(m<=y)|R(m)|<<XV(z)exp(-s). Let s=log y/log z and suppose for some positive δ that s>=2+δ. Then S(A,P,z)=XV(z)(1+O(exp(-s))).

### [p. 286] 21.4 The Selberg examples

Theorem 21.11. Let X>=2, a_±(n)=1 ∓ λ(n) for n<=X, 0 otherwise, P the set of all primes, T_±(X,z)=S(A^±,P,z), λ the Liouville function of §1.3. Suppose exp((log X)^(2/3))<=z<=X/log X. Then T_±(X,z)=XV(z)f_±(log X/log z)+O(X(log z)^(-4/3)), where [p. 287] V(z)=prod_(p<z)(1-1/p), f_± as in Theorem 21.9. [note: positivity of n implicit in definition of λ(n); stated condition n<=X retained.]

[p. 290] Lemma 21.12. Suppose 2<=z<=w<=X^(1/2), V(u)=prod_(p<u)(1-1/p). Then V(w)f_±(log X/log w)+sum_(z<=p<w)V(p)p^(-1)f_∓(log X/log p-1)=V(z)f_±(log X/log z)(1+O(1/log z)).

### [p. 294] 21.5 Some applications of sieve theory

[p. 295] Theorem 21.13. Suppose ε small positive, x>x_0(ε), a(n)=1 when n+2 is a prime p<=x, 0 otherwise, P the set of odd primes, A>=0 a constant. Let y=x^(1/2)(log x)^(-A-4), 2<=z<=y^(1/(2+ε)). Then there is a positive δ such that S(A,P,z)>=X c exp(-C_0) f_-(s)/log z+O(X/(log z)^(1+δ)), X=li(x), s=log y/log z, c the twin prime constant
(21.79) c=2 prod_(p>2) p(p-1)/(p-1)^2.
[note: numerator p(p-1) is printed, inconsistent with the convergent twin-prime product (20.28) and with p(p-2) in the proof.]

[p. 296] Corollary 21.14. Number N_3(x) of primes p<=x such that p-2 has at most three prime factors satisfies N_3(x)>>x/(log x)^2.

[p. 298] Theorem 21.15. (Chen 1973) Let N_2(x) count primes p<=x such that p-2 has at most two prime factors. For every large x, N_2(x)>cx/(3 log^2 x), where c is the twin-prime constant (21.79).

[p. 304] Conjecture J of Hardy & Littlewood (1922), unnumbered. Let
(21.89) R(n)=card{p,x,y:p+x^2+y^2=n,x in Z,y in Z,p prime}.
Then
(21.90) R(n)~(πn/log n)S(n),
where for z in Z minus {0},
(21.91) S(z)=(prod_(p>2)(1+(-1)^((p-1)/2)/((p-1)p)))(prod_(p|z,p>2)(1-p(-1)^((p-1)/2)/(p^2-p+(-1)^((p-1)/2))).

[p. 305] Theorem 21.16. (Hooley–Linnik) Let R(n) as (21.89) and S(n) as (21.91). For any ν with 1<ν<3/2-e log 2/4=1.028957..., R(n)=(πn/log n)S(n)+O(n/(log n)^ν) as n->inf.

[p. 306] Lemma 21.17. Let χ the quadratic character modulo 4 as (21.93), and S(n) singular series (21.91). Then sum_(m<=M,(m,n)=1)χ(m)/φ(m)=(π/4)S(n)+O(d(n)M^(-1)log M).

[p. 310] Lemma 21.18. For real θ>0 define γ(θ)=θ-θ log θ.
(i) For real X>=1 and 1/2<=ϖ<=7/4, sum_(m<=X)ϖ^Ω(m)<<X(log 2X)^(ϖ-1).
(ii) Suppose 1/2<=β<1,n>=exp(e). Then sum_(n^(1/2)(log n)^(-B-2)<m<=n^(1/2)(log n)^B,Ω(m)<=β loglog n)1/m<<(log n)^(γ(β)-1)loglog n.
(iii) Suppose 1<β<=3/2,n>=exp(e). Then sum_(m<=n,Ω(m)>=β loglog n-1)1/m<<(log n)^γ(β).

### [p. 321] 21.6 Almost primes in polynomial sequnces [heading as printed]

Theorem 21.19. Suppose d in N, d>=2, and g in Z[x] irreducible over Q with positive leading coefficient. Let N_g(X)={m<=X: Ω(g(m))<=d+1 and (g(m),P(x^(1/4)))=1}. If for every prime p there exist integers m such that (g(m),p)=1, then N_g(X)>>_g X/log X.
[note: N_g(X) defined as a set but compared to a number; d not explicitly identified as deg g in statement, although used as degree in proof; lowercase x in P(x^(1/4)) as printed.]

[p. 322] Theorem 21.20. Suppose g in Z[x] irreducible over Q and r(m) as defined above (number of solutions of g(x)≡0 mod m).
(i) There is a positive constant c_g such that whenever Y>=2,
(21.111) sum_(p<=Y)r(p)=li(Y)+O_g(Y exp(-c_g sqrt(log Y))).
(ii) Suppose p does not divide discriminant D_g of g. Then for every k,
(21.112) r(p^k)<=d.
(iii) Suppose m squarefree. Then
(21.113) r(m)<=d^ω(m).
[note: d denotes degree in proof. Irreducibility over Q alone does not prohibit a fixed prime divisor; proof invokes absence of one, as hypothesized in Theorem 21.19.]

Lemma 21.21. (Dedekind–Kummer) Let K be a number field of the form K=Q(θ), θ in O_K, and suppose f is minimal polynomial of θ over Z[x]. For any prime p not dividing [O_K:Z[θ]], consider factorization in F_p[x] h(x)=h_1(x)^d_1 ... h_k(x)^d_k, where h_j(x) monic irreducible polynomials and each d_j in N. Then ideal (p) factors into prime ideals p_j as (p)=p_1^d_1 ... p_k^d_k and N(p_j)=p^deg h_j, where N is norm of K.
[note: polynomial denoted f in hypothesis and h in factorization, as printed.]

### [p. 333] Chapter 22: Bounded Gaps Between Primes

[p. 337-338] Theorem 22.1. (Maynard) Let k>=2. Suppose primes have level of distribution θ, 0<θ<=1, δ a sufficiently small positive number, N a large positive integer. Put R=N^(θ/2-δ), define Q,q as in (22.2), f,Rcal as in (22.5), assume f in F. Let h be an admissible set and choose a mod q so that (a+h_j,q)=1 for each j. Let I_j=int_[0,1]^(k-1) (int_0^1 f(t)dt_j)^2 dt_1...dt_(j-1)dt_(j+1)...dt_k, J=int_[0,1]^k f(t)^2 dt, and S(f),T(f) as in (22.6),(22.7). Then as N->inf,
S(f)=((1+o(1))φ(q)^k N(log R)^(k+1)/(q^(k+1) log N))sum_(j=1..k)I_j,
T(f)=((1+o(1))φ(q)^k N(log R)^k/q^(k+1))J.
In particular S(f)/T(f)=(1+o(1))(θ/2-δ)(sum_j I_j/J).

### [p. 340] 22.2 The Proof of Maynard's Theorem

[p. 341] Lemma 22.2. For j=1,...,k, let κ_j(r)=µ(r)φ_2(r)sum_d^j_(r|d)λ(d)/φ(d), where sum^j denotes tuple summation with d_j=1; let κ(r)=µ(r)φ(r)sum_(d,r|d)λ(d)/d. Then
(22.9) λ(d)=µ(d)φ(d)sum_r^j_(d|r)κ_j(r)/φ_2(r),
(22.10) λ(d)=µ(d)d sum_(r,d|r)κ(r)/φ(r).
[note: first inversion concerns d_j=1, as proof indicates; printed displayed formula does not state restriction separately.]

[p. 342] Lemma 22.3. Let K_j=max_r |κ_j(r)|, K=max_r |κ(r)|. Then for any fixed A>0,
S_j=N/(φ(q)log N) sum_r^j κ_j(r)^2/φ_2(r)+O(K_j^2 φ(q)^(k-2) N(log R)^(k-2)/(q^(k-1)Q)),
T=(N/q)sum_r κ(r)^2/φ(r)+O(K^2 N(log R)^k/(qQ)).

[p. 348-349] Lemma 22.4. Suppose η:N->R multiplicative, supported on squarefree numbers, 0<=η(p)<=2, and there is a constant C such that whenever p>C, |η(p)-1/p|<=C/p^2. Suppose also g in G(l,G), m in N. Then
sum_(n<=x,(n,m)=1)η(n)g(log n/log x)=S(m)log x int_0^1 g(v)dv+O(lG(1+sum_(p|m)(log p)/p)prod_(p|m)(1+1/p)),
where S(m)=(φ(m)/m)prod_(p not dividing m)(1+η(p))(1-1/p).
Also S(m)<<φ(m)/m.

### [p. 352] 22.3 Consequences of Maynard's Theorem

Theorem 22.5. (Maynard) Suppose when k>=2 we take f in F and I_j(f),J(f) as in Theorem 22.1. Let ς=sup_(f in F)(sum_(j=1..k)I_j(f))/J(f). Then for k sufficiently large, ς>log k-loglog k-1.

Corollary 22.6. (Zhang) There are bounded gaps in the sequence of primes.

Corollary 22.7. (Maynard, Tao) For each m in N, liminf_(n->inf)(p_(n+m)-p_n)<<m^2 exp(4m).

Corollary 22.8. (Maynard) Let m in N, G={g_1,...,g_l} a set of l distinct nonnegative integers. Let M(m,l,G) count admissible m-tuples in G and N(m,l,G) count those admissible m-tuples h in G for which infinitely many n have every member of n+h prime. Then for l>l_0(m), l^m>=M(m,l,G)>>_m l^m and N(m,l,G)/M(m,l,G)>>_m 1.

[p. 353] Corollary 22.9. There is an infinite subset D of N with positive lower asymptotic density such that for each d in D there are infinitely many prime pairs p_1,p_2 with p_2-p_1=d.

### [p. 365] Appendix E: Topics In Harmonic Analysis II

[p. 366] Theorem E.1. If f continuous of period 1 and σ_N(f,x) as (E.1), then σ_N(f,x)->f(x) uniformly in x as N->inf.

[p. 368] Theorem E.2. B(z) as (E.5) is entire and:
(a) B(n)=1 for every integer n>=0, B(n)=-1 for every integer n<0;
(b) B'(n)=0 for all integers n!=0, B'(0)=2;
(c) B(x)>=sgn(x) for all real x;
(d) B(x)-sgn(x)<<min(1,x^(-2)) for all real x;
(e) B'(x)<<min(1,x^(-2)) for all real x;
(f) B(z)-sgn(x)<<|z|^(-2)exp(2π|y|), z=x+iy;
(g) int_(-inf)^inf (B(x)-sgn(x))dx=1.

[p. 371] Theorem E.3. Let I=[α,β] be a finite interval, δ>0. There exist entire functions S_+(z),S_-(z) such that:
(a) S_±(x)<<_(α,β,δ)min(1,x^(-2)) for real x;
(b) S_-(x)<=χ_I(x)<=S_+(x) for real x;
(c) int_(-inf)^inf S_±(x)dx=β-α±1/δ;
(d) Shat_±(t)=0 when |t|>=δ;
(e) S_±(x) of bounded variation on R;
(f) |Shat_±(t)|<=β-α+1/δ for all real t.

[p. 373] Theorem E.4. For any arc I=[α,β] in T of length β-α<1 and any positive integer N there exist trigonometric polynomials
(E.11) T_±(x)=sum_(k=-N..N)That_±(k)e(kx)
of degree at most N such that:
(a) T_-(x)<=χ_I(x)<=T_+(x) for all real x;
(b) int_0^1 T_±(x)dx=β-α±1/(N+1);
(c) |That_±(k)|<=β-α+1/(N+1) for all integers k.

[p. 374] Theorem E.5. Let M,N integers, N>=1, 0<δ<=1/2. There exist period-1 functions W_±(x) with absolutely convergent Fourier expansions W_±(x)=sum_n w_±(n)e(nx), such that:
(a) w_-(n)<=χ_[M+1,M+N](n)<=w_+(n) for all integers n;
(b) W_±(x)=0 if ||x||>=δ;
(c) sum_n w_±(n)=W_±(0)=N-1±1/δ.

[p. 380] Theorem E.6. Let integer K>=2, f_K as (E.16), g_K(x)=sum_(k=-K..K)fhat_K(k)(1-|k|/K)e(kx). Then fhat_K(k)<<(1/K)log(3K/(|k|+1)) uniformly for |k|<=K and f_K(x)<<g_K(x) uniformly in x,K.

### [p. 382] E.4 Maximal inequalities

[p. 388] Theorem E.7. (Montgomery & Vaughan 1979) For Dirichlet characters χ modulo q, let M(χ)=max_(1<=N<=q)|sum_(n=1..N)χ(n)|. Then sum_(χ!=χ_0)M(χ)^(2k)<<_k φ(q)q^k for any positive real k.

[p. 392] Carleson–Hunt theorem (unnumbered). If p>1, f in L^p(T), s*(x)=sup_(K>=1)|sum_(k=-K..K)fhat(k)e(kx)|, then int_T s*(x)^p dx<<_p int_T|f(x)|^p dx. In particular the Fourier series converges to f a.e.; the p=2 consequence is (E.37).

### [p. 401] Appendix F: Uniform Distribution; F.1 Uniform distribution (mod 1)

Theorem F.1. (Weyl's Criterion) The following are equivalent:
(a) The sequence {u_n} is uniformly distributed (mod 1);
(b) for every integer k!=0, lim_(N->inf)(1/N)sum_(n=1..N)e(ku_n)=0;
(c) for each period-1 function f properly Riemann-integrable on [0,1],
(F.2) lim_(N->inf)(1/N)sum_(n=1..N)f(u_n)=int_0^1 f(x)dx.

[p. 404] Theorem F.2. If θ irrational, the numbers nθ are uniformly distributed (mod 1).

### [p. 405-406] F.2 Quantitative estimates

[p. 406] Theorem F.3. (The Erdős–Turán inequality) Let u_1,...,u_N be N numbers in T, I=[α,β] any arc of T of length β-α<=1, K any positive integer. Then |card{n in [1,N]:u_n in I}-(β-α)N|<=N/(K+1)+3sum_(k=1..K)(1/k)|sum_(n=1..N)e(ku_n)|.

[p. 408] Theorem F.4. Let u_1,...,u_N be given, and suppose K is an integer such that sum_(k=1..K)|sum_(n=1..N)e(ku_n)|<N/8. Then any arc I=[α,β] of T of length β-α>=3/(K+1) contains at least (1/3)(β-α)N of the points u_n.

### [p. 415] F.3 Kronecker's Theorem

Theorem F.5. Let u_1,u_2,... be a sequence of points in T^m. Equivalent:
(a) {u_n} is uniformly distributed in T^m;
(b) for every nonzero lattice point k in Z^m, sum_(n=1..N)e(k·u_n)=o(N) as N->inf;
(c) for f properly Riemann-integrable on T^m, lim_(N->inf)(1/N)sum_(n=1..N)f(u_n)=int_(T^m) f(x)dx;
(d) D(N)=o(N) as N->inf.

[p. 416] Theorem F.6. Let r_1,...,r_m be real. If the points p_q=(qr_1,...,qr_m) are dense in T^m, then 1,r_1,...,r_m are linearly independent over Q. Conversely, if 1,r_1,...,r_m are linearly independent over Q, then p_q are dense and uniformly distributed in T^m.

[p. 418] Theorem F.7. Suppose r_1,...,r_m real, p(t)=(tr_1,...,tr_m) in T^m, t real. If Pcal={p(t):t in R} dense in T^m, then r_1,...,r_m linearly independent over Q. Conversely, if r_1,...,r_m linearly independent over Q, then Pcal dense and uniformly distributed:
lim_(T->inf) sup_B |(1/T)meas{t in [0,T]:p(t) in B}-vol B|=0,
supremum over all boxes B=X_(i=1..m) I_i subset T^m.

[p. 419] Corollary F.8. Suppose f(t)=sum_(r=1..R)a_r e(λ_r t), λ_r real, |a_1|>=|a_2|>=...>=|a_R|. If |a_1|<=sum_(r=2..R)|a_r|, the values for real t lie in the disk |z|<=sum_(r=1..R)|a_r|. If |a_1|>sum_(r=2..R)|a_r|, the values lie in the annulus |a_1|-sum_(r=2..R)|a_r|<=|z|<=|a_1|+sum_(r=2..R)|a_r|. If λ_r linearly independent over Q, the values are dense in this disk or annulus.

Corollary F.9. Suppose r_1,...,r_m real and linearly independent over Q, ε>0. There is H>0 depending only on ε,r_1,...,r_m such that for any real T and any α in T^m there is real t with T<=t<=T+H and ||tr_i-α_i||<=ε for 1<=i<=m.

[p. 420] Theorem F.10. For 1<=i<=m, I_i intervals of R or arcs of T, B their Cartesian product. Suppose S_i^-(x)<=χ_(I_i)(x)<=S_i^+(x) are respectively minorants and majorants of χ_(I_i). Set x=(x_1,...,x_m). Then
S^-(x)=prod_(i=1..m) S_i^+(x_i)-sum_(i=1..m)(S_i^+(x_i)-S_i^-(x_i))prod_(1<=j<=m,j!=i)S_j^+(x_j)
minorizes χ_B.

### [p. 423] F.4 Almost periodicity

Definition F.1. Suppose f continuous on R. For ε>0 a real t is an ε almost-period if |f(x+t)-f(x)|<ε for all real x. f is almost periodic if for every ε>0 exists H depending on f,ε such that every interval [T,T+H] contains an ε almost-period of f.

[p. 424] Theorem F.11. Let P(x) be as (F.9). Then P(x) is almost periodic.

### [p. 426] F.5 Notes: full forms of Kronecker's theorem

Theorem A. Let R=[r_ij] be an m*n real matrix, α in R^m. Equivalent:
1. For every ε>0 exists t in R^n with ||sum_(j=1..n)r_ij t_j-α_i||<ε for 1<=i<=m.
2. If u in Z^m and sum_(i=1..m)u_i r_ij=0 for 1<=j<=n, then sum_(i=1..m)u_i α_i in Z.

Theorem B. Let R=[r_ij] be an m*n real matrix, α in R^m. Equivalent:
1. For every ε>0 exists q in Z^n with ||sum_(j=1..n)r_ij q_j-α_i||<ε for 1<=i<=m.
2. If u in Z^m and sum_(i=1..m)u_i r_ij in Z for 1<=j<=n, then sum_(i=1..m)u_i α_i in Z.

### [p. 431] Appendix G: Bounds for Bilinear Forms; G.1 The operator norm of a matrix

[p. 432] Theorem G.1. (Duality) Let A=[a_mn] be a fixed M*N matrix. Equivalent assertions concerning a positive constant Δ:
(a) For any x in C^N, sum_(m=1..M)|sum_(n=1..N)a_mn x_n|^2<=Δ^2 sum_(n=1..N)|x_n|^2.
(b) For any x in C^N, y in C^M, |sum_(m=1..M)sum_(n=1..N)a_mn x_n y_m|<=Δ(sum_(n=1..N)|x_n|^2)^(1/2)(sum_(m=1..M)|y_m|^2)^(1/2).
(c) For any y in C^M, sum_(n=1..N)|sum_(m=1..M)a_mn y_m|^2<=Δ^2 sum_(m=1..M)|y_m|^2.

[p. 433] Corollary G.2. For any M*N matrix A, ||A||=||A*||<=||A*A||^(1/2).

Theorem G.3. Let A be an M*N matrix. Then ||A||<=(max_m sum_(n=1..N)|a_mn|)^(1/2)(max_n sum_(m=1..M)|a_mn|)^(1/2).

[p. 434] Corollary G.4. Let A=[a_mn] be an M*N matrix. Then ||A||<=(max_(n_1) sum_(n_2=1..N)|sum_(m=1..M)conj(a_(mn_1)) a_(mn_2)|)^(1/2).

Theorem G.5. Let A=[a_mn] be an M*N matrix, but a_mn defined for all integer m. Let w_m>=0 and w_m>=1 for 1<=m<=M. Then ||A||<=(max_(n_1)sum_(n_2=1..N)|sum_(m=-inf..inf)conj(a_(mn_1))a_(mn_2)w_m|)^(1/2) provided inner sum converges for all n_1,n_2.

[p. 435] Theorem G.6. Let A be an M*N matrix. Then ||A||^2>=sum_(m,n)|a_mn|^2/min(M,N).

### [p. 437] G.2 Square matrices

[p. 438] Theorem G.7. For an arbitrary N*N matrix A, ρ(A)<=ν(A)<=||A||.

Theorem G.8. For an N*N matrix A, (1/2)||A||<=ν(A)<=||A||. If A is Hermitian (A*=A), then ν(A)=||A||.

[p. 439] Theorem G.9. (Schur's triangularization theorem) For any N*N matrix A, there is an upper triangular T unitarily similar to A, T=U^(-1)AU. The diagonal entries of T are the eigenvalues of A.

[p. 440] Corollary G.10. A square matrix A is unitarily similar to a diagonal matrix, U*AU=D, iff A is normal.

Corollary G.11. If A is normal, then ρ(A)=ν(A)=||A||.

### [p. 451] G.3 Bessel's Inequality

Bessel's inequality (unnumbered). If ϕ_1,...,ϕ_R are orthonormal vectors in an inner product space V, then
(G.5) sum_(r=1..R)|(ξ,ϕ_r)|^2<=||ξ||^2
for all ξ in V.

[p. 452] Theorem G.12. Let ϕ_1,...,ϕ_R be arbitrary vectors in an inner product space V over C. For nonnegative real Δ, equivalent:
(i) For every ξ in V,
(G.7) sum_(r=1..R)|(ξ,ϕ_r)|^2<=Δ^2||ξ||^2.
(ii) For every ξ in V and y in C^R,
(G.8) |sum_(r=1..R)(ξ,ϕ_r)y_r|<=Δ||ξ||(sum_(r=1..R)|y_r|^2)^(1/2).
(iii) For every y in C^R,
(G.9) sum_(r=1..R)sum_(s=1..R)(ϕ_r,ϕ_s)y_r conj(y_s)<=Δ^2 sum_(r=1..R)|y_r|^2.

[p. 454] Theorem G.13. The inequalities of Theorem G.12 hold with
(G.11) Δ^2=max_(1<=r<=R) sum_(s=1..R)|(ϕ_r,ϕ_s)|.

### [p. 457] G.4 Hilbert's inequality

Classical Hilbert inequalities (unnumbered statements, numbered formulas):
(G.12) sum_(m,n>=1)x_n y_m/(m+n-1)<=π(sum_(n>=1)|x_n|^2)^(1/2)(sum_(m>=1)|y_m|^2)^(1/2).
(G.13) sum_(m,n>=1,m!=n)x_n y_m/(m-n)<=π(sum_(n>=1)|x_n|^2)^(1/2)(sum_(m>=1)|y_m|^2)^(1/2).
[note: printed LHS in both lacks absolute-value bars; see Exercise G.2.1(18) for the corresponding modulus bounds.] Constant π best possible in both, equality attained only when x_n=0 for all n or y_m=0 for all m.

Theorem G.14. Let λ_1,...,λ_N distinct real numbers, δ>0 with |λ_m-λ_n|>=δ whenever m!=n. Then for arbitrary real or complex x_n,y_m,
(G.14) |sum_(1<=m,n<=N,m!=n)x_n y_m/(λ_m-λ_n)|<=(π/δ)(sum_(n=1..N)|x_n|^2)^(1/2)(sum_(m=1..N)|y_m|^2)^(1/2).
[p. 458] In particular, for arbitrary real or complex x_n (take y_m=conj(x_m)),
(G.15) |sum_(1<=m,n<=N,m!=n)x_n conj(x_m)/(λ_m-λ_n)|<=(π/δ)sum_(n=1..N)|x_n|^2.

[p. 461] Theorem G.15. Let α_1,...,α_R distinct modulo 1, δ>0 such that ||α_r-α_s||>=δ whenever r!=s. Then for arbitrary real or complex u_r,v_s,
(G.22) |sum_(1<=r,s<=R,r!=s)u_r v_s/sin(π(α_r-α_s))|<=(1/δ)(sum_(r=1..R)|u_r|^2)^(1/2)(sum_(s=1..R)|v_s|^2)^(1/2).
In particular, for arbitrary real or complex u_r,
(G.23) |sum_(1<=r,s<=R,r!=s)u_r conj(u_s)/sin(π(α_r-α_s))|<=(1/δ)sum_(r=1..R)|u_r|^2.

[p. 462-463] Theorem G.16. Let λ_1,...,λ_N distinct real numbers, δ_n as in (G.26). Then for arbitrary real or complex x_n,y_m,
(G.27) |sum_(1<=m,n<=N,m!=n)x_m y_n/(λ_m-λ_n)|<=(3π/2)(sum_(n=1..N)|x_n|^2/δ_n)^(1/2)(sum_(m=1..N)|y_m|^2/δ_m)^(1/2).
In particular for arbitrary real or complex x_n,
(G.28) |sum_(1<=m,n<=N,m!=n)x_n conj(x_m)/(λ_m-λ_n)|<=(3π/2)sum_(n=1..N)|x_n|^2/δ_n.
[note: (G.27) numerator x_m y_n as printed; proof uses x_n y_m, equivalent in modulus by interchanging indices.]

[p. 463] Lemma G.17. Let λ_n,δ_n as (G.25),(G.26). Suppose f defined on (0,inf), positive, decreasing, convex upwards, and int_δ^inf f(x)dx<inf for δ>0. Then
(G.29) sum_(n>r)δ_n f(λ_n-λ_r)<=(λ_(r+1)-λ_r)f(λ_(r+1)-λ_r)+int_(λ_(r+1)-λ_r)^inf f(x)dx for r<N,
(G.30) sum_(n<r)δ_n f(λ_r-λ_n)<=(λ_r-λ_(r-1))f(λ_r-λ_(r-1))+int_(λ_r-λ_(r-1))^inf f(x)dx for r>1.

[p. 464] Corollary G.18. Let λ_n,δ_n as (G.25),(G.26). For 1<=r<=N,
(G.31) sum_(1<=n<=N,n!=r)δ_n/(λ_n-λ_r)^2<=4/δ_r,
(G.32) sum_(1<=n<=N,n!=r)δ_n/(λ_n-λ_r)^4<=8/(3δ_r^3).

Lemma G.19. Let λ_n,δ_n as (G.25),(G.26). If 1<=r,s<=N,r!=s, then
(G.33) sum_(1<=n<=N,n!=r,n!=s)δ_n/((λ_n-λ_r)^2(λ_n-λ_s)^2)<=(4/(λ_r-λ_s)^2)(1/δ_r+1/δ_s).

[p. 470] Theorem G.20. Let α_1,...,α_R distinct modulo 1, δ_r=min_(1<=s<=R,s!=r)||α_r-α_s||. Then for arbitrary real or complex u_r,v_s,
(G.45) |sum_(1<=r,s<=R,r!=s)u_r v_s/sin(π(α_r-α_s))|<=(3/2)(sum_(r=1..R)|u_r|^2/δ_r)^(1/2)(sum_(s=1..R)|v_s|^2/δ_s)^(1/2).

### [p. 477] Appendix H: Linear Programming; H.1 Fundamental theory

Theorem H.1. Let C be a closed convex set in R^m, b not in C. There is a hyperplane H={u in R^m:n·u=c} separating b from C in the sense b·n<0 and n·u>=0 for all u in C.
[note: statement prints comparisons with 0, not c. For general convex sets this assertion need not hold; proof derives b·n<c<=u·n, with C nonempty implicit in choice of u_0.]

Corollary H.2. A closed convex set in R^m is the intersection of its supporting translated half-spaces.

[p. 478] Theorem H.3. (Farkas' Lemma 1902) Suppose b in R^m and A an m*n real matrix. Exactly one holds:
(i) exists x in R^n with Ax=b and x>=0;
(ii) exists y in R^m with b·y<0 and A^T y>=0.

Theorem H.4. Suppose b in R^m and A an m*n matrix. Exactly one holds:
(i) exists x in R^n with Ax<=b and x>=0;
(ii) exists y in R^m with b·y<0,A^T y>=0,y>=0.

[p. 479] Theorem H.5. Let A an m*n real matrix, b in R^m,c in R^n given. Put X={x in R^n:x>=0,Ax<=b}, Y={y in R^m:y>=0,A^T y>=c}. If both nonempty,
(H.1) max_(x in X)c·x=min_(y in Y)b·y.
If X nonempty, sup_(x in X)b·x=+inf iff Y empty. Similarly if Y nonempty, inf_(y in Y)c·y=-inf iff X empty. Both X,Y may be empty.
[note: in unboundedness assertions b·x,c·y printed, dimensionally inconsistent for m!=n; preceding objectives and proof use c·x,b·y, respectively.]

## Notation

[p. 7] Volume I notation retained. Symbols used here: e(x)=exp(2πix), E_0(χ)=1 for χ=χ_0 and 0 otherwise; s(x) sawtooth; C(T) continuous period-1 functions; ||α||=min_(n in Z)|α-n| (p. 8), floor(x), ceil(x) as usual. [omitted: front-matter notation for later chapters and appendices not used in this part, pp. 7-8.] Contents, dedication and preface excluded.

[p. 11] Var_[a,b] denotes total variation; ρ=r/θ' in 16.1 proof; M_j is derivative lower bound, A bounds upper/lower ratio; <<_A allows a constant depending on A. Sums over intervals run over integers; dyadic blocks have a<=b<=2a. In §16.2 s=σ+it, τ=|t|+4; τ(χ)=sum_(a=1..q) χ(a)e(a/q) (Gauss sum, distinct from τ); φ is totient, µ Möbius, d(q) divisor count, χ_0 principal character, conj complex conjugate; {x} fractional part, T=R/Z. R=2^r in the r-th derivative estimate.

[p. 35] §16.3: Fhat(k)=int_R F(x)e(-kx)dx; x_0 stationary point of g, q quadratic Taylor polynomial of g at x_0, r(x) remainder (distinct from derivative order r); R_1 endpoint and R_2 Taylor error, E_1,E_2 transformed-sum errors. x_ν solves f'(x_ν)=ν. [p. 43] F also class in Definition 16.1; φ reference function (16.55), k,l exponent pair, A,B operations Theorems 16.23,16.25 (A also derivative ratio bound), λN^(-θ) derivative scale. [p. 50] x(y) inverse of f', g Legendre transform (16.71), ψ reference function (16.74). [p. 57] C_0 Euler's constant, Δ(x) divisor-problem error; [p. 59] R(x) lattice-point error, r(n)=4 sum_(d|n)χ(d).

[p. 67] Chapter 17: Λ von Mangoldt function, µ Möbius, P=prod_(p<=sqrt(N)) p; S=sum_(n<=N)f(n)Λ(n); T,U,V positive cutoffs. F,G finite Dirichlet series (17.3); c_i(n), S_i in Vaughan decomposition, a(t),b(m) arithmetic coefficients; Δ(M)=Δ(M,N,f) bilinear norm bound (17.10), Δ'(M)=Δ'(M,N,V,f) restricted to k>V (17.17); Δ distinct from divisor error of Ch.16. [p. 76] b(n),a_k(n),s(n) in Heath-Brown identity; b_m,c_k in Möbius decomposition (17.23),(17.24). [p. 78] S(α) weighted prime exponential sum (17.28). [p. 80] M(x;χ,δ)=sum_(n<=x)χ(n)µ(n)e(nδ); χ_0(d) principal character modulo d, τ(χ) Gauss sum; φ Euler totient. [p. 81] λ(n)=(-1)^Ω(n), Ω(n)=sum_(p^a||n)a; f,g Fourier series (17.35), s(x) sawtooth, E_K truncation error (Lemma D.1), S_D(α) (17.39), M(D)=sum_(d<=D)µ(d). R in Exercise 17.2.1(8) denotes integers supported on primes dividing q; d_α multiplicative with d_α(p^k)=binom(-α,k)(-1)^k. [p. 87] K_r partition of (K,4K], R number of blocks; Δ refined bound (17.41). [p. 88] π_a(x),α=1/a as in Theorem 17.2. g_H trigonometric majorant (Theorem E.6), H Fourier cutoff. [p. 95] Q(x) squarefree count, S(x,y) (17.54), B_1(z)=z-1/2, {z}=z-floor(z); RH Riemann hypothesis, LH Lindelöf hypothesis, τ=|t|+4 as before. [p. 96] T Möbius sum on (N,2N], W positive phase parameter; T_i as in Exercise 17.3.1(4). Notation reused locally in exercises.

[p. 100] §17.4: n=sum_i d_i 2^i, d_i in {0,1}, s(n)=sum_i d_i (digit sum, not the sawtooth of earlier sections); f(n)=(-1)^s(n); w(n), W(α) nonnegative weights and their Fourier sum. [p. 101] P(z) infinite digit-sum generating function, T_J(θ) truncated sum of length 2^J (17.57), α=1-log 3/log 4 (17.58), β as in Lemma 17.7; ||T||_p=(int_0^1|T(θ)|^p dθ)^(1/p), ||T||_inf=max_θ|T(θ)|; g,h in Lemma 17.6. [p. 104] S_J(θ)=sum_(a=1..2^J)|T_J(θ+a/2^J)|. [p. 107] T(θ)=sum_(n<=N)f(n)e(nθ), S_I,S_II two parts of Vaughan S_2, M,K dyadic block endpoints, H differencing length. [p. 109] s_J(n)=s(n mod 2^J), f_J(n)=(-1)^s_J(n), fhat_J(a)=(1/2^J)sum_(n=1..2^J)f_J(n)e(-an/2^J), periodic in a modulo 2^J. [p. 110] a+b=c2^j with c odd; j indexes power of 2, c considered modulo 2^(J-j); [p. 111] w_1,w_2 and W_1,W_2 weights/transforms from Lemma 17.4; g is trigonometric majorant in Theorem E.6 (distinct from Lemma 17.6). [p. 113] B free parameter for count of exceptional a_0, a=a_0+a_1 2^j. [p. 115] f_r(θ)=log|1-re(θ)| in exercises, X_n independent symmetric signs, f_ω random polynomial, u_J fourth moment of T_J. [p. 119] s_q(n) base-q digit sum; π(x;d,a) primes <=x congruent to a mod d.

[p. 123] r_k(n) number of ordered representations (18.1) with primes p_i, r_k(n,X) restricts p_i<=X; S(α) generating function (18.2) for unweighted primes in §18.1, then sum_(n<=X)Λ(n)e(nα) in §§18.2-18.3. S_k(n) singular series (printed fraktur S; distinct from S(α)), ls_k(n) logarithmic convolution (18.14), ls(x)=sum_(1<m<=x)1/log m, ls_k(n,X) restricts each m_i<=X, c_q(n) Ramanujan sum. [p. 125-126] T(u)=sum_(p<=u)(log p)e(pα), U(β) logarithmically weighted sum in Lemma 18.3, P=(log X)^B, Q=X/P, M(q,a) major arc, M union, m minor arcs (sets on T=R/Z), β=α-a/q. [p. 128] I(n) singular integral and J(q) singular-series summand. [p. 131-134] ψ_2(n), ψ_2(n,X) coefficients of weighted S(α)^2, S_2(n,P) truncation, E(X) Goldbach exceptions, E_1(X) dyadic exceptions, V(β) (18.17), w(n,X) coefficients of V^2, T(α) approximate generating function (18.20). f(n) local multiplicative divisor-square function in Lemma 18.6, different f(n) and C in Exercise 18.2.1(5). [p. 138-140] GRH Generalized Riemann Hypothesis, ψ_3(n) weighted ternary sum, Δ(k)=ψ_2(k)-S_2(k)k, ψ(x;d,n) von Mangoldt sum in residue class n mod d, ψ'(X,χ,β) means principal-character main term subtracted, not derivative. E_0(χ) as before, ρ=1/2+iγ nontrivial zeros under GRH; I(β,γ) in Lemma 18.10 (different from I(n)). [p. 142-145] F_Q Farey fractions of order Q, P=Q=floor(sqrt(X)) in §18.3, M(q,a) redefined there by mediants, W(α)=µ(q)V(α-a/q)/φ(q) on M(q,a), M*(q,a) enlarged arc. [p. 148-149] r radial weight in (1/2,1), R=1/(1-r), Q=R^κ with 1/2<κ<1, S(α) radial generating series; T_k moments of difference of generating functions.

[p. 150] S(α)=sum_(n<=X)Λ(n)e(nα), V(β)=sum_(n<=X)e(nβ) (§18.5; earlier (18.17) includes n=0), S_2(h) binary singular series; I(h),J(q) singular integral and series terms. [p. 151-155] h ordered tuple of offsets, ν_p(h)=number of residue classes represented mod p (ν'_p counts nonzero classes); ρ(y)=limsup_(x->inf)(π(x+y)-π(x)), rho_bar(N)=max over M of count of n in (M,M+N] all of whose prime factors exceed N; P_n nth prime; R(X,h) weighted k-tuple count. Bold α,a vectors of dimension k-1; P=N^δ in heuristic, β_j=α_j-a_j/q, b in (18.39) not explicitly defined (subsequent expansion uses sum_j a_j). Starred sum over a with (a_1,...,a_(k-1),q)=1. f(q;h), S(h;P), S(h) singular-series summands, partial sums and full series; D=prod_(i<j)(h_j-h_i), ω(q) distinct prime-factor count. [p. 156-158] Hcal, A as Theorem 18.18; Q cutoff; g(q;h)=φ(q)^k f(q;h), g*(q) absolute majorant. [p. 159-161] S(x;h) simultaneous squarefree count (different from S(h)), f(n) squarefree indicator, f(n;y) truncated, T_j partially truncated products; d=(d_1,...,d_k), scalar d=prod d_j, vector d^2 componentwise squares, d|r componentwise; ρ(d),ρ*(d) local solution counts; ν_p(h) in squarefree exercises counts classes mod p^2 rather than p. [p. 161-165] π(M;h) counts m<=M with all m+h_j prime, {n;k} Stirling number of second kind, [n;k] of first kind; x^underline(n)=x(x-1)...(x-n+1), x^underline(0)=1 (underlined exponent in source). m_n(λ) Poisson moments, P_r(M,λ) prime-count frequencies. [p. 169-179] T(x) polynomial with N consecutive frequencies M+1,...,M+N; x_r points in T=R/Z, δ minimum modular spacing; Δ large-sieve constant, M_r open arc centred x_r of length δ; U(x) symmetrically supported polynomial; y_r dual coefficients; w(n) majorant weights and W(x) Fourier series. Q Farey order, Qcal set of X denominators in Exercise 12; N_δ(x) local multiplicity, µ nonnegative measure in Exercise 8; λ_m,µ_n separated real sequences in Exercise 14, η,δ gaps, L,M lengths of supporting intervals.

[p. 180] Z(q,h)=sum of c_n over n≡h (mod q) in [M+1,M+N]; Z=Z(1,0)=T(0), average Z/q; Ncal set of Z integers when c_n its indicator; Pcal primes satisfying deletion condition, P its cardinality. [p. 181-183] n_2(p) least positive quadratic nonresidue mod odd prime p; p_k kth prime, c(γ) distribution moment in Theorem 19.11; τ proportion of deleted classes, δ exponent in Vinogradov's hypothesis application (distinct from spacing δ). [p. 184-188] D(p),δ(p),R(p) deleted-class set, its cardinality, remaining classes; R(q),r(q) as Theorem 19.14; L sieve denominator Theorem 19.13; T_1,T_2,T_3 expansion terms in Huxley's identity. [p. 189-191] f(a), fhat(h) finite Fourier transform in Exercise 3; w_±,W_± from Theorem E.5; λ_d sieve weights, P squarefree product of sieving primes, δ(q)=prod_(p|q)δ(p), g(q),y_q,L in Exercise 5. [p. 191-194] N_a(x) counts primes <=x with a primitive root; A(a) Artin's constant; Qcal finite set of moduli, A_q allowed residue classes, r(q)=card A_q in larger sieve. [p. 195-199] S(χ) weighted character sum (19.28), sum_χ^* over primitive χ mod q (else over all χ), τ(χ) Gauss sum; s(n) squarefree part (=rad(n), largest squarefree divisor, not digit sum); χ* primitive character inducing χ. [p. 199-203] T*(x),S*(x) maximal absolute partial sums, K(x) maximizing length, C_H Hunt's constant; fhat(n) Fourier coefficient, s_N(f;x) symmetric Fourier partial sum, s*(f,x) its maximal modulus. In Theorem 19.19 T also truncation height in (E.26); distinct from trigonometric polynomial. [p. 204-207] P_k number that is a product of at most k primes, a exponent in distribution bound (19.37), Mf Hardy–Littlewood maximal function (E.27), Δ(f,δ) discrete squared-norm majorant.

[p. 213] ψ(y,χ)=sum_(n<=y)Λ(n)χ(n); sum_χ^* primitive χ mod q; unstarred sum all χ mod q. S_i(y,χ) Vaughan decomposition, U,V cutoffs, S_2',S_2'' split at U. In §20.1, π(x,χ),ϑ(x,χ),π(x;q,a),ϑ(x;q,a) as (11.20),(11.21). [p. 217-222] E(x;q,a),E(x,q),E*(x,q) (20.12)-(20.14); ψ'(x,χ)=ψ(x,χ)-E_0(χ)x (not derivative), E_0(χ)=1 for principal χ, 0 otherwise; E_ϑ,E_π and their starred maxima as Corollary 20.3. Q_1=(log x)^(A+1). [p. 223-224] c twin-prime constant (20.28) (different from unspecified positive c in error terms); Σ_i hyperbola pieces (20.29), P prime set; d(n) divisor count; E in (20.33) liminf normalized prime gaps (different from progression error). [p. 225-230] S(α)=sum_(p<=N)(log p)e(pα), T(α)=sum_(h=1..H)e(hα), R(N;h)=sum_(p,p'<=N,p-p'=h)(log p)(log p'); U(a/q) cross term (20.34), S_2(h) singular series (18.15), c_q(h) Ramanujan sum. [p. 230-234] Q(x) squarefree count (different from modulus cutoff Q), R(x)=Q(x)-6x/π^2, C_0 Euler constant; f,g local multiplicative functions in Exercises 1,3,6; F(s),G(s) Dirichlet series, D,E,C_1,C_2 constants; λ(n) Liouville function, E_a(N) Egyptian-fraction exceptional count; τ(n) number of squarefree divisors. [p. 235-238] φ_2(n)=n prod_(p|n)(1-2/p); P=prod_(2<p<=z)p; Λ_d real Selberg sieve weights (distinct from von Mangoldt function), y_δ transformed weights, L=sum_(δ<=z,2 not dividing δ)µ(δ)^2/φ_2(δ).

[p. 238] §20.4: ψ'(x,χ)=ψ(x,χ)-E_0(χ)x as previously; A fixed exponent, Q_1 auxiliary modulus cutoff (different choices in proof of Theorems 20.12 and 20.14), a,b constants of weighted reciprocal-totient sum (20.40); F(s) Euler product in Lemma 20.13 (later denoted G in source). [p. 244] N(α,T) counts ζ zeros with α<=σ<=1, 0<t<=T; N(α,T;χ) counts L(s,χ) zeros with α<=σ<=1, |t|<=T. [p. 245] Level of distribution α in (20.45). [p. 246] A(Q,R) set of R-factorable q<=Q, C(q) solutions of special polynomial congruence, π(x,k) counts primes p<=x with p+k prime (distinct from progression count π(x;q,a)).
[p. 251-252] Ch.21: A={a_n}, nonnegative real weights; a(n)=a_n; scalar A=sum_n a(n), A^m={a_m(n):n in Z} with a_m(n)=a(mn), A(m)=sum_n a_m(n); P set of sifting primes, P(z) product (21.2), z sifting level; S(A,P,z) sifted weight. X approximates A, ρ nonnegative multiplicative density in (21.3), r(m) remainder and R(m)>=|r(m)|. [p. 253-257] λ^± one-sided divisor-sum approximations to µ; D^± Brun supports, D divisor closed, λ Selberg real weights supported in D; [d,e]=lcm(d,e); F quadratic form, ν(n) transformed weights, g(n) (21.7), θ=(sum_(n in D)g(n))^(-1). [p. 257-259] V(z)=prod_(p<z,p in P)(1-ρ(p)); κ sieve dimension, C_0 Euler constant, S (singular product without arguments) as defined on p. 258; y distribution level, s=log y/log z, f_±(s) sieve functions, β threshold. [p. 260-262] l(m) least prime factor (21.11); σ(m) binary support indicator, τ(m)=σ(m/l(m))-σ(m); S^± main terms, r^± signed remainders (21.14),(21.15); σ^±,τ^± choices for upper/lower bounds. [p. 262-266] R(x;h) unweighted prime-pair count (distinct from weighted R(N;h) in Ch.20); g(n) local function of Exercise 1 (not (21.7)), D positive cutoff, f(q) counts squarefree l,m<=D with lcm q, L=sum g(n) under stated restrictions; S(h)=c(h) singular series; R(n) counts odd-prime Goldbach representations weighted by log p_1 in Exercise 4; f_n(q),L(n),φ_1(q) as there; N(x) count even representable numbers (or N(Y) tuple count in Exercise 5); E(k) Brun approximation error in Exercise 6.

[p. 266-270] β>=1 sieve parameter, y>=2 support level, κ dimension; υ^±(m),σ^±(m),τ^±(m) support indicators, D_k(y,z) stopped products in descending prime order, S_k(y,z) (21.18), g_k(y,s) (21.20) (distinct from multiplicative g in (21.7)); s=log y/log z; G_k(s) continuous approximants (21.28),(21.32),(21.33), h_q,H_q partial odd/even sums (21.34)-(21.37) (q here an index, not modulus). S^±(y,z) total main terms, R^± remainders and R* (21.19); V(z),ρ(p),l(m),P(z) as §21.1; C density constant; η test function and T(t) cumulative prime weights in Lemma 21.6.
[p. 273-279] ϖ(s,β),Υ(β) as Lemma 21.7; I(β)=int_0^inf exp(-u)/(β+1+u)du; θ=Υ^(1/3), δ positive with (7/3)^δ=Υ^(-1/6), E_±,E_k majorants (21.45),(21.48); C_1 induction constant, C_2 bounded-y constant, θ_0 stronger induction contraction; w=(loglog y)^3 here an auxiliary s cutoff (not prime cutoff). [p. 279-283] S_+(s)=f_+(s)+f_-(s)-2, S_-(s)=f_+(s)-f_-(s) (different from S^± above); φ_± conjugate solutions (21.62), I_± associated integrals, ν(s) normalization; C_0 Euler constant. [p. 286] T(h,n),S(h,X) coprime counts in linear-sieve exercise, g(n) Jacobsthal function there; G(p) least positive primitive root. [p. 286-294] a_±(n)=1∓λ(n) on positive n<=X, λ Liouville; T_± Selberg sifted examples, Φ,Ξ counts and Liouville-weighted sum (p. 287); R(m)=sum_(m|n,n<=X)a_±(n)-Xρ(m), ρ(m)=1/m; k induction index; a_±^(κ) κ-fold convolution, X_κ=X^κ, ρ_κ modified multiplicative density, V_κ(z),R_κ(m) in exercise, f_±^(κ) dimension-κ sieve functions.

[p. 294-297] P_k almost prime, at most k prime factors (counting multiplicity). N_k(x) count of p<=x with p-2 a P_k; in (21.80) N_4(x) restricted to factors >=z. N_4*(x) count of those with four factors. a(n),A(m),ρ(m),R(m),V(z),S(A,P,z),f_± as Ch.21; B={b(n)} auxiliary sieve sequence for four factors; c twin-prime constant (21.79), distinct from error constants. [p. 298-304] z,w cutoffs in Chen proof, M_0 square-divisibility count, N*(x) weighted count, M_1,M_2,M_3 contributions (21.81); a(u),b(v) auxiliary Type II coefficients; R*(m) primitive nonprincipal character contribution, E(m) discarded coprimality contribution (not earlier R* remainder sum), X triple count (21.86).
[p. 304-307] R(n) representation count p+x^2+y^2=n (not sieve remainder); S(z) its singular series (21.91); S(q,a) quadratic Gauss sum; r(n) two-square representation count (21.92), χ mod 4 (21.93); M,N middle divisor cutoffs (21.95); X(U,V) weighted divisor sum (21.97), X(N,n,±1) counts with complementary divisor and mod 4 sign. [p. 308-312] Δ(k),Ξ(k) unweighted and χ-weighted divisor counts on (M,N]; Y(M,N),Z(M,N) Cauchy factors (21.99); Y_1,...,Y_5 auxiliary counts; α cutoff for Ω, γ(θ) as Lemma 21.18, ϖ moment parameter; N(n;r) number of prime pairs p+rp'=n. [p. 312-319] z=exp(log n/(loglog n)^2), P={p<z}, Ncal rough integers r<n; n_1=prod_(p|n,p<z)p, d gcd of m_1,m_2, k_j=m_j/d, D=n^(1/8), Z_i pieces; l,m,u,v,h,j,r,w local divisor variables, q progressions modulus, X,Y endpoints on p. 317 (different from X(U,V),Y(M,N)). λ=3/2-e log 2/4 final exponent, distinct from Liouville function. [p. 319-321] S(X),S_j(X) counts n<=X with n^2+1 prime or P_j, S singular product in Exercise 3, W(A,P,z,w) weighted sieve in Exercise 4; N(x)=sum_(0<p+a<=x)r(p+a) in Exercise 5.

[p. 321-328] §21.6: c(n) increasing polynomial-size integer sequence, d its degree scale; g polynomial, D_g discriminant, N_g(X) set/count in Theorem 21.19, Ω with multiplicity; a(n)=#m<=X with g(m)=n, r(m)=#roots of g mod m, ρ(m)=r(m)/m, R(m)=A(m)-Xρ(m); O_K ring of integers, bold p prime ideal, N(p) norm; z,w,v,λ Richert parameters (21.114), W(X;g) weighted sum (21.115), b(n) its inner weight; η determined by y=X/(log X)^(d+3)=X^(1/(1+η)), Ξ coefficient of XV(z). [p. 329] Hooley Δ(n) (21.121), distinct from Δ in previous proof.
[p. 333-339] §22.1: P prime set, 1_P prime indicator; h admissible k-tuple of fixed distinct offsets; bold d,e,r etc. k-tuples, unbold d=prod_i d_i etc.; d|r componentwise, [d,e] componentwise lcm, Z(n;h)=prod_j(n+h_j); R sieve cutoff, q small-prime product,Q cutoff as (22.2), n≡a mod q with all (a+h_j,q)=1. ϱ target number of primes, λ Selberg/GPY weights (not Liouville), λ(d) multidimensional weights (22.4). Rcal simplex (22.5), R_j its projection, F function class, F(f) norm (22.8); S_j,S,T weighted sums, I_j,J continuous integrals; θ level of distribution, δ margin. [p. 339-340] φ_2(n)=sum_(m|n)µ(m)φ(n/m) (same on odd squarefree n as Ch.20).
[p. 341-347] sum^j restricted tuple sum with jth coordinate 1, sum^* and sum^dagger extra coprimality restrictions defined locally; κ_j,κ diagonal transforms, K_j,K their suprema; X=int_(N+h_j)^(2N+h_j)dt/log t, H=max h_j, E weighted progression error; m CRT modulus (22.12); s_uv cross-divisors, a,b auxiliary tuples with common scalar product ns; r' replaces r_j=1 by t_j.
[p. 348-352] G(l,G) class of l-piecewise absolutely continuous real functions with sup norm plus integral of absolute derivative <=G; a_j breakpoints, one-sided values g_±; η squarefree-supported multiplicative function in Lemma 22.4 (different from Richert η), ρ convolution factor in its proof, S(m) local product, E(x) arithmetic error (different from preceding E); f_j(r) marginal integral of f, F=F(f).

[p. 352-358] §22.3: ς extremal ratio sup_f sum_j I_j(f)/J(f); F,I_j,J,Rcal as §22.1. ν(α)=α/log α, x in (22.16) (not prime-count cutoff), ξ positive root (22.17), g one-variable factor; α,β,γ,τ its moments (22.18)-(22.21); S region sum y_i<=k-x, S* complement in [0,inf)^(k-1), E tail integral, σ=γ/β, ζ in (22.26) (not Riemann zeta), ϱ prime-count threshold (22.28). G,G' finite integer sets, M(m,l,G),N(m,l,G) counts in Corollary 22.8. [p. 358-361] R_k simplex, A_j slice interval, α_k(t)=sum_j t_j, β_k(t)=sum_j t_j^2; M,N matrices in numerical variational calculation, not cutoffs.
[p. 365-367] Appendix E: T=R/Z, C(T) continuous period-1 functions, e(x)=exp(2πix), fhat(n)=int_0^1 f(x)e(-nx)dx on T; on R, fhat(t)=int_R f(x)e(-tx)dx for real t; σ_N Cesàro partial sum, Δ_N Fejér kernel, ||x|| distance to nearest integer. [p. 368-374] B Beurling function (E.5), V Vaaler function (E.10), sgn sign with sgn(0)=0; E^σ entire functions of exponential type σ (for every ε>0, |f(z)|<exp((σ+ε)|z|) for sufficiently large |z|); χ_I interval/arc indicator, S_± Selberg entire majorant/minorant of χ_I, T_± periodization, W_± Fourier transforms periodized and w_± integer coefficients. [p. 375-379] V_N truncated Vaaler function, φ(t) (E.12) (not totient), P,Q,R trigonometric approximation functions in Exercise 4 (distinct from sieve symbols); Var_T(f) total variation on T, |df| variation measure. [p. 379-382] s(x) sawtooth (E.13), f_K(x) (E.16), g_K its Cesàro sum in Theorem E.6, T_1,T_2 Fourier coefficient integrals in exercise; * convolution on T.

[p. 382-386] §E.4: s_K(x)=sum_(n=-K..K)fhat(n)e(nx), D_K Dirichlet kernel (distinct from Dirichlet polynomial D(s)), E_K envelope (E.18), distinct from E_K in Appendix D; s*_K maximal modulus (E.19). For periodic arithmetic f of period q, fhat(k)=(1/q)sum_(n=1..q)f(n)e(-nk/q), fhat(0) mean. D(s) finite Dirichlet polynomial (E.24), U integration cutoff, si(x) sine integral as below. Mf Hardy–Littlewood maximal function (E.27), r,p integrability exponents (locally r also Poisson parameter), F_N envelope of Δ_N as printed on p. 387.
[p. 387-392] R dyadic subdivision depth; Xcal, Acal dyadic rationals, ε_r binary digits, d_r prefixes, ν_r scaled prefixes, I_s subintervals; M(χ) maximal initial character sum, sum_χ^* primitive χ mod q, χ* primitive character inducing χ, r conductor, s=q/r in induction, H additive Fourier cutoff, a(h,r),b_k(h;r,ν) in (E.33),(E.35),(E.36), d_k divisor convolution. C_H Carleson–Hunt constant (E.37). [p. 393-395] P_r Poisson kernel (E.42) (not sieve P).
[p. 401-406] T=R/Z, Z(N,α)=card{1<=n<=N:0<=u_n<=α mod 1}; µ_N empirical probability measure (F.3), δ Dirac mass at 0, λ Lebesgue probability measure; µhat(k) Fourier coefficient (F.4); D(N,α)=Z(N,α)-Nα, D*(N)=sup_(0<=α<=1)|D(N,α)| unnormalized discrepancy. [p. 409-414] D(N) supremum over arcs written 0<=α<=β<=1, D*(N;u),D(N;u) for a specified sequence, F_h Fibonacci number, θ golden ratio in Exercise F.2.1(4); s(x) sawtooth (F.6), Var_T(f) total variation, δ_n=u_n-n/N for ordered points in Exercise 12; N(Q) Farey cardinality, M(x) summatory Möbius, distinct from M(χ); normality to integer base b in Exercise 14, u_x={xb^n}.

[p. 414-418] T^m=(R/Z)^m, box B=X_(i=1..m) I_i, I_i=[α_i,β_i] arcs of T of length 0<=β_i-α_i<=1; X denotes Cartesian product, vol B=prod_i(β_i-α_i); Z(N,B) count, D(N,B)=Z(N,B)-N vol B, D(N)=sup_B|D(N,B)|. Dot product k·r=sum_i k_i r_i; ||scalar|| distance to nearest integer. µ_N empirical probability measure (F.7); µ_T from continuous parameter t by time spent in subsets S. [p. 419-423] p_q=q r for integer q, p(t)=tr for real t, Pcal={p(t)}, H return-length bound, B_0=[-ε,ε]^m; S_i^± one-dimensional approximants, S^- multivariate minorant; A_i,P_i in Selberg exercise. [p. 423-428] P(x) exponential polynomial (F.9), λ_m real frequencies; τ maximal Q-linearly independent set of frequencies, A rational coordinate matrix, B=qA, θ=τ/q; c(k) trigonometric polynomial coefficients (also c(λ) generalized Fourier coefficients in Notes), L(f) spectrum set; σ_a absolute-convergence abscissa, E,D domains in Ingham's result; generalized Dirichlet series frequencies λ_n,µ_n. [p. 431-437] A=[a_mn] complex M*N matrix, x in C^N,y in C^M, ||x|| Euclidean norm=(sum_n|x_n|^2)^(1/2); ||A|| operator norm=max_(||x||=1)||Ax||; A* conjugate transpose, A^T transpose, (x,y) Hermitian inner product linear in first entry. Δ constant in (G.1), w_m weight for all integer m, B weighted Gram matrix in G.5; C in Exercise 1 is column space of A*, p',q' Hölder conjugates, C,D positive bounds and u_n,v_m positive weights in Exercise 5. All reused symbols local to these statements.

[p. 437-441] A square N*N complex matrix; λ_n its eigenvalues (roots of det(zI-A)); ρ(A)=max_n|λ_n| spectral radius; ν(A)=max_(||x||=1)|(Ax,x)| numerical radius; A* conjugate transpose; ||A|| Euclidean operator norm (§G.1). Similarity B=S^(-1)AS; unitary U satisfies U*=U^(-1); real orthogonal X has X^T=X^(-1); normal A has AA*=A*A; Hermitian A has A*=A. T upper triangular Schur form, D diagonal form. [p. 442-451] Field of values {(Ax,x):||x||=1}; C positive constant in (G.2); u positive vector, not the u of previous exercises. S(x),T(x) trigonometric polynomials in Exercise 17, fhat(k)=int_0^1 f(x)e(-kx)dx; s(x) sawtooth (F.6), U(x) even period-1 function in Exercise 19; circulant C=[f(m-n)], unitary Fourier matrix U=[e(mn/q)/sqrt(q)]; fhat(k) discrete transform in Exercise 20. E=[e(mn/q)] Schur matrix, P shift permutation, E_0 shifted matrix (Exercise 22); G(q)=sum_(n=1..q)e(n^2/q) quadratic Gauss sum, m_a multiplicities of i^a sqrt(q) (Exercise 23). τ(χ) Gauss sum, A_N,B_N,C_N optimal constants in prime-indexed forms, as locally defined. K(u,v)=min(1-u,1-v), F(x)=int_0^x f(u)du (Exercise 33).
[p. 451-457] ϕ_r arbitrary vectors in complex inner product space V, ξ test vector, y_r coefficients, (ξ,ϕ_r) linear in first argument, C=[(ϕ_r,ϕ_s)] Gram matrix; Δ^2 Bessel bound in (G.7),(G.9), Δ its square root; W=span(ϕ_1,...,ϕ_R), e_k orthonormal basis, a_rk coordinates, v_k=(ξ,e_k), ζ orthogonal remainder; c_r scalar coefficients in Halász and Selberg exercises. All local uses of A,B,C,D,E,U,V and other symbols distinguished by exercise or theorem.

[p. 457-471] §G.4: λ_n distinct real frequencies, δ uniform minimum gap; A skew-Hermitian matrix entries 1/(λ_m-λ_n) for m!=n, 0 on diagonal, or weighted sqrt(δ_m δ_n)/(λ_m-λ_n); λ real with iλ eigenvalue of A. T_1,T_2,T_3 off-diagonal terms in (G.20) and separately (G.44); α_r distinct mod 1, ||·|| distance to nearest integer; δ_r local minimum spacing (G.26) or modular analogue in G.20. M_n=[λ_n-δ_n/2,λ_n+δ_n/2], Rcal=R minus M_r union M_s (i.e. R ∖ (M_r union M_s)); f=(x-λ_r)^(-2)(x-λ_s)^(-2), f_i,f_21,f_22 partial fractions in Lemma G.19; I(X)=[-X,X]; u_n=x_n/sqrt(δ_n),v_m=y_m/sqrt(δ_m), U nonnegative upper bound for |T_1| in weighted proof. [p. 473] C_0 best constant in (G.27), C_1 constant in (G.46) (distinct from Euler's constant elsewhere); β_n>=0, γ_n printed in denominator of (G.47) without explicit identification with λ_n.
[p. 477-480] Appendix H: R^m Euclidean, C closed convex set, b outside C, n normal vector to separating hyperplane, c its offset (scalar here); vector comparison a>=b means a_i>=b_i for every coordinate. A real m*n matrix, b in R^m,c in R^n in duality (now c vector); A^T transpose, I identity matrix; X primal feasible set, Y dual feasible set, L,R respective optimal bounds, I_L,I_R intervals of objective values, µ scalar separating potential optima, z,q auxiliary certificate variables. [p. 481-484] Acal nonnegative sequence a(k), Pcal finite set of primes, P=prod_(p in Pcal)p, n=2^ω(P), m=2n, S_δ=sum_(k,(k,P)=δ)a(k), X_d=sum_k a(kd)=sum_(d|δ|P)S_δ. Here δ divisor of P, not a spacing. X scalar nominal total, ρ multiplicative on divisors of P, R_d remainder bound; S vector of S_δ, A=[A^+;A^-] constraint matrix, b=[b^+;b^-], c indicator or negative indicator at δ=1, Xcal set of feasible S, Ycal set of dual vectors λ=[λ_d^+;λ_d^-]; signed λ_d assembled from nonnegative components. [p. 484-485] Acal set of 225 integers in Olympiad exercise, A_i subsets, D union, R complement, m(a)=#sets containing a, w(a)=f(m(a)) quadratic weight, λ_1,λ_2 free coefficients.

## Proofs

### [p. 11] 16.1 Exponential integrals

(16.1) |int_a^b exp(iαt) dt| <= min(b-a,2/|α|).

#### [p. 11] Theorem 16.1
- Put ρ(t)=r(t)/θ'(t).
- (16.2) int_a^b r(t)exp(iθ(t))dt = -i int_a^b ρ(t)d exp(iθ(t)) = [-iρ(t)exp(iθ(t))]_a^b + i int_a^b exp(iθ(t))dρ(t) <= Riemann–Stieltjes integration by parts (Appendix A), where "<=" here indicates the reason, not an inequality.
- Modulus <= |ρ(a)|+|ρ(b)|+int_a^b |dρ(t)| <= 4λ.
- If ρ monotonic, the pointwise bound implies the variation bound.
- Geometric interpretation: Z(t)=int_a^t r(u)exp(iθ(u))du; velocity r(t)exp(iθ(t)), curvature |θ'/r|, radius |ρ|, centre C(t)=Z(t)+iρ(t)exp(iθ(t)); (16.2) splits displacement into two radii and centre displacement.
- C'(t)=iρ'(t)exp(iθ(t)) if ρ differentiable: perpendicular to Z', speed |ρ'|. For positive decreasing ρ and a<=t_1<=t_2<=b, |C(t_1)-C(t_2)|=|i int_(t_1)^(t_2) exp(iθ(t))dρ(t)| <= int_(t_1)^(t_2)|dρ|=ρ(t_1)-ρ(t_2); circles nested; |Z(b)|<=2ρ(a).

#### [p. 13] Corollary 16.2
- Apply Theorem 16.1 using monotonicity and the bound on ρ. [note: see printed denominator discrepancy in Results; no correction made.]

#### [p. 13] Theorem 16.3
- θ' increasing as θ''>=µ. For free δ>0, I_0={t in [a,b]: |θ'(t)|<=δµ} is an interval if nonempty, length <=2δ; complement has at most two intervals I_±1.
- |int_(I_0) r exp(iθ)| <= 2Mδ <= length bound.
- On I_±1, |θ'|>=δµ; r/θ' monotonic there by hypothesis on reciprocal; |int_(I_±1) r exp(iθ)|<=4M/(δµ) <= Theorem 16.1, λ=M/(δµ).
- Total modulus <=2Mδ+8M/(δµ); take δ=2µ^(-1/2) to get 8M/sqrt(µ).
- Sharp order example r=1, θ=ct^2, c>0, θ''=2c:
(16.3) int_(-inf)^inf exp(ict^2) dt=e(1/8)sqrt(π/c) <= Exercise 9.3.5.
- Figure 16.1 plots z(t)=int_0^t exp(iu^2)du for -7<=t<=7 (p. 14); curve coils except near t=0.

#### [p. 15] 16.1.1 Exercises (statements, proofs not supplied)
1. k>=2, f:[a,b]->R k times differentiable on [a,b], f^(k)(x)>=λ_k>0 for x in (a,b): show |int_a^b e(f(x))dx|<=k 2^k λ_k^(-1/k).
2. α_1,...,α_k real, I(t;α)=int_0^t e(α_1u+...+α_k u^k)du. For t>0 show I(t;α)<<t/(1+|α_1|t+...+|α_k|t^k)^(1/k).
3. (Talmage 2022) k>=2, θ_1,...,θ_k,β,γ real, θ_k γ!=0, (k+1)/(k+2)<=β<=1, ρ=β+iγ, X>=1 real; I(X;θ,ρ)=int_0^X e(θ_1t+...+θ_k t^k)t^(ρ-1)dt. Show I(X;θ,ρ)<<X^β/(1+X|θ_1|+...+X^k|θ_k|+|γ|)^(1/(k+1)).

### [p. 15] 16.2 Elementary estimates

#### [p. 15] Lemma 16.4
- N bound by triangle inequality. If α not integer, sum=(e((N+1)α)-e(α))/(e(α)-1).
- Modulus <=2/|e(α)-1|=1/|sin πα|<=1/(2||α||); hence (16.4).

#### [p. 16] Theorem 16.5
- z_n=e(α_n), w_n=z_(n+1)/z_n=e(δ_n), ρ_n=1/(1-w_n). Then sum_(n=1..N) z_n=sum_(n=1..N-1)ρ_n(z_n-z_(n+1))+z_N.
(16.5) sum_(n=1..N) z_n=ρ_1 z_1+sum_(n=2..N-1)(ρ_n-ρ_(n-1))z_n+(1-ρ_(N-1))z_N (partial summation).
- Modulus <= |ρ_1|+sum_(n=2..N-1)|ρ_n-ρ_(n-1)|+|1-ρ_(N-1)|.
- For w=e(δ), 0<δ<1, ρ=(1+i cot πδ)/2, |ρ|=|1-ρ|=1/(2 sin πδ).
- Bound <=1/(2 sin πδ_1)+(1/2)sum_(n=2..N-1)(cot πδ_(n-1)-cot πδ_n)+1/(2 sin πδ_(N-1)) = (1/2)(1/sin πδ_1+1/tan πδ_1-1/tan πδ_(N-1)+1/sin πδ_(N-1)) <=1/sin πΔ+1/tan πΔ=cot(πΔ/2).
- Geometric proof (p. 17): s_n partial sums, c_n=s_n+z_(n+1)ρ_n=s_(n-1)+z_nρ_n=s_(n+1)-z_(n+1)(1-ρ_n) for 1<n<N. Centre of circle through s_(n-1),s_n,s_(n+1), radius |ρ_n|. Write s_N=c_1+sum_(n=2..N-1)(c_n-c_(n-1))+(s_N-c_(N-1)); c_n-c_(n-1)=z_n(ρ_n-ρ_(n-1)), so (16.5).

#### [p. 17] Corollary 16.6
- Intermediate value theorem and ||f'||>=M_1 imply some integer k with k+M_1<=f'(x)<=k+1-M_1 throughout (a,b).
- Replace f by f-kx, leaving sum unchanged; M_1<=f'<=1-M_1.
- For [n,n+1] subset [a,b], δ_n=f(n+1)-f(n)=f'(ξ_n), ξ_n in (n,n+1); increasing f' makes δ_n increasing.
- Apply Theorem 16.5 with Δ=M_1; cot u<1/u for 0<u<=π/2.

#### [p. 18] Theorem 16.7
- Conjugation handles negative second derivative. Trivial if M_2>=1 (e.g. f=x(x+1)/2) or M_2<=N^(-2) (e.g. f=(x/(2N))^2 on [0,N]); assume M_2<=1/4. Bound likely of correct order for N^(-2)<=M_2<=N^(-1) unless Theorem 16.5 applies; for N^(-1)<=M_2<=1, Theorem 16.11 may improve it.
- f'(b)-f'(a)=(b-a)f''(ξ)<=AM_2(b-a); f' increasing, so image contains << AM_2(b-a)+1 integers.
- Free λ>0: partition {x:||f'(x)||>=λ} and {x:||f'(x)||<λ} each into << AM_2(b-a)+1 intervals; latter intervals have length << λ/M_2.
- Sum per first-kind interval << λ^(-1) by Corollary 16.6; per second-kind interval << λ/M_2+1 trivially.
- Total <<_A (M_2 N+1)(λ^(-1)+λ/M_2+1); choose λ=M_2^(1/2).

[p. 19] Applications.
(16.6) sum_(n=1..N)e((n/3)^(3/2)).
- For f(x)=(x/3)^(3/2), a<=x<=b<=2a, take M_2 ≍ a^(1/2), A<<1. The text invokes Theorem 16.5 for sum_(a<=n<=b)e((n/3)^(3/2))<<a^(3/4); sum dyadically to get (16.6)<<N^(3/4), sharp (Exercise 16.3.3). [note: printed M_2 has positive exponent and cited theorem is 16.5, inconsistent with f'' and second-derivative application.]
- Contributions near f'(x_ν)=ν in Z are scaled by ≍f''(x_ν)^(-1/2) and rotated by 2π(f(x_ν)-ν x_ν). Here x_ν=12ν^2 and f(x_ν)-ν x_ν=-4ν^3 in Z, hence aligned; general transformation leads to sum_ν e(f(x_ν)-ν x_ν), treated in §16.3.

[p. 20] (16.7) P(α)=sum_(n=1..N)e(n log n+nα).
- f(x)=x log x+αx, f''(x)=1/x; Theorem 16.7 gives sum_(a<=n<=b)e(n log n+nα)<<a^(1/2) for a<=b<=2a. Dyadic summation:
(16.8) P(α)<<N^(1/2).
- Sharp for some α since int_0^1 |P(α)|^2 dα=N by Parseval; unimodular coefficients and ||P||_2 ≍ ||P||_inf.

#### [p. 21] Lemma 16.8
- Extend z_n by 0 outside 1<=n<=N. H sum_(n=1..N)z_n=sum_(0<=r<H)sum_(0<n<N+H)z_(n-r)=sum_(0<n<N+H)sum_(0<=r<H)z_(n-r).
(16.9) H^2|sum_(n=1..N)z_n|^2 <= (N+H-1)sum_(0<n<N+H)|sum_(0<=r<H)z_(n-r)|^2 (Cauchy).
- Expand RHS=(N+H-1)sum_(0<=r,s<H)sum_n z_(n-r)conj(z_(n-s)); depends only on h=r-s, multiplicity H-|h|. Thus RHS equals
(16.10) H(N+H-1)sum_(n=1..N)|z_n|^2+2(N+H-1)Re sum_(h=1..H-1)(H-h)sum_n z_(n+h)conj(z_n).
- Triangle inequality yields lemma; both (16.9) and dropping cancellation from (16.10) can lose precision.

#### [p. 22] Theorem 16.9
- In Lemma 16.8 set z_n=e(ku_n), with nonzero integer k.
(16.11) sum_(n=1..N)e(ku_n)<<NH^(-1/2)+N^(1/2)((1/H)sum_(h=1..H)|sum_(n=1..N-h)e(k(u_(n+h)-u_n))|)^(1/2).
- For each fixed H, inner sums are o(N) by Weyl criterion (Theorem F.1); second term o(N).
- H arbitrarily large implies sum_(n=1..N)e(ku_n)=o(N) for each fixed nonzero integer k; apply criterion again. Converse false: u_n=nθ with θ irrational.

#### [p. 22] Corollary 16.10
- First assume irrational leading coefficient. Degree 1: Theorem F.2. Degree d>1: P(x+h)-P(x) has degree d-1 and irrational leading coefficient h d c_d for every positive integer h, hence differences uniformly distributed by induction; use Theorem 16.9.
- General case (p. 23): write P=P_i+P_r/q with all nonzero coefficients of P_i irrational, P_r integer coefficients; deg P_i>0. For every integer a, P_i(qx+a) has irrational leading coefficient, so P_i(qn+a) uniformly distributed. P_r(qn+a)/q constant mod 1; each P(qn+a) uniformly distributed, hence full P(n) by definition.
- Converse: if all c_j for j>0 rational, P(n) periodic mod 1, not dense in T; c_0 irrelevant (translation).

#### [p. 23] Theorem 16.11
- Trivial for M_3<N^(-3) or M_3>1; assume N^(-3)<=M_3<=1. For 0<h<=b-a define f_h(x)=f(x+h)-f(x) on [a,b-h].
(16.12) sum_(a<=n<=b)e(f(n)) << NH^(-1/2)+N^(1/2)((1/H)sum_(h=1..H)|sum_n e(f_h(n))|)^(1/2) (Lemma 16.8).
- f_h''(x)=f''(x+h)-f''(x)=h f'''(ξ) ≍ hM_3; inner sum <<_A h^(1/2)M_3^(1/2)N+h^(-1/2)M_3^(-1/2) by Theorem 16.7.
- Insert in (16.12): bound <<_A NH^(-1/2)+M_3^(1/4)H^(1/4)N+M_3^(-1/4)H^(-1/4)N^(1/2).
- If N^(-3/2)<=M_3<=1, take H=floor(M_3^(-1/3)): first two terms same order, third smaller.
- If N^(-2)<=M_3<=N^(-3/2), take H=floor(M_3^(-1)N^(-1)): second and third same order, first smaller.
- Both choices 1<=H<=N. If N^(-3)<=M_3<=N^(-2), take H=N: third largest. These are precisely the three dominance ranges in the statement.
- Trivial inner bound in (16.12) gives only trivial outer bound, no worse; a nontrivial inner estimate yields nontrivial outer estimate (p. 24).

#### [p. 24] Theorem 16.12
- Induct from r=2,3 (Theorems 16.7, 16.11); assume r>=4 and N^(-r)<=M_r<=1 (else trivial).
- Apply (16.12). Since f_h^(r-1)(x)=f^(r-1)(x+h)-f^(r-1)(x)=h f^(r)(ξ) ≍ h M_r, induction gives sum_(a<=n<=b-h)e(f_h(n))<<_(A,r) N((hM_r)^(2/(R-4))+N^(-4/R)+(N^(r-1)hM_r)^(-4/R)).
- Insert: original sum <<_(A,r) N(H^(-1/2)+(HM_r)^(1/(R-4))+N^(-2/R)+(N^(r-1)HM_r)^(-2/R)).
- If N^(-2+4/R)<=M_r<=1, take H=floor(M_r^(-2/(R-1))); text says first two terms same size and others smaller. [note: exponent -2/(R-1) printed on p. 25; does not balance the displayed terms.]
- If N^(-r)<=M_r<=N^(-r+1), take H=N; last term largest.
- If N^(-r+1)<=M_r<=N^(-2+4/R), make first, second, fourth terms <= constant times third: H>>N^(4/R), H<<M_r^(-1)N^(-2+8/R), H>>M_r^(-1)N^(2-r), 1<=H<=N. Verify lower bounds smaller than upper bounds in this range, completing the induction as in text.

[p. 25] Applications to n^(-it).
- f(x)=-t log x/(2π). Corollary 16.6 for τ<=a<=b<=2a gives
(16.13) sum_(a<=n<=b)n^(-it)<<a/τ.
- Theorem 16.7 for τ^(2/3)<=a<=τ, a<=b<=2a gives
(16.14) sum_(a<=n<=b)n^(-it)<<τ^(1/2).
- (16.14) also for τ^(1/2)<=a<=τ^(2/3), but Theorem 16.11 for τ^(1/3)<=a<=τ^(2/3), a<=b<=2a gives
(16.15) sum_(a<=n<=2a)n^(-it)<<a^(1/2)τ^(1/6).
[note: upper summation bound printed 2a despite premise with b and later use for b.]
- Higher derivatives extend to smaller a with successively weaker bounds.

#### [p. 25] Theorem 16.13
- Assume f' increasing. Riemann–Stieltjes: sum_(a<=n<=b)e(f(n))=int_(a-)^b e(f(x))d floor(x)=int_a^b e(f(x))dx-int_(a-)^b e(f(x))d{x}.
- Last integral =int_(a-)^b e(f(x))d({x}-1/2)=[e(f(x))({x}-1/2)]_(a-)^b-int_a^b (1/2-{x})de(f(x)), as printed.
(16.16) =2πi int_a^b ({x}-1/2)e(f(x))f'(x)dx+O(1).
[note: signs in displayed integration by parts differ from the usual formula for the integral being bounded; magnitude argument follows source.]
- Set s(x)={x}-1/2 off Z, 0 on Z ((E.13), Lemma D.1). Replacing {x}-1/2 by s(x) leaves integral unchanged.
(16.17) s(x)=-sum_(0<|k|<=K)e(kx)/(2πik)+O(min(1,1/(K||x||))) (Appendix D).
- For each nonzero integer k take r(x)=f'(x), θ(x)=2π(kx+f(x)):
(16.18) r(x)/θ'(x)=f'(x)/(2π(k+f'(x))).
- Fractional linear map (au+b)/(cu+d) linear for c=0; otherwise pole at -d/c, monotonic on both sides with derivative sign of ad-bc. Here pole -k outside [-1+δ,1-δ], ad-bc=2πk. For k>=1, (16.18) increasing with values in [(-1+δ)/(2π(k-1+δ)),(1-δ)/(2π(k+1-δ))].
- Modulus <= (1-δ)/(2π(k-1+δ)) <=1/(k-1+δ)<=1/(kδ). Similar k<=-1; Theorem 16.1 gives |int_a^b e(kx+f(x))f'(x)dx|<<1/(|k|δ).
- Main term of (16.17) in (16.16) contributes <<δ^(-1)sum_(k=1..inf)k^(-2)<<1/δ.
- int_0^1 min(1,1/(K||x||))dx<<log K/K, hence error <<(b+1-a)log K/K ->0 with K large.
- For f' decreasing apply to -f and conjugate. [note: no argument for a general nonmonotone f' in the printed proof.]
- Apply with f=-t log x/(2π) for τ<=x<=y:
(16.19) sum_(x<n<=y)n^(-it)=(y^(1-it)-x^(1-it))/(1-it)+O(1).

#### [p. 27] Lemma 16.14
- σ=0: (16.19). For σ>0 fix t and put A(u)=sum_(x<n<=u)n^(-it), B(u)=(u^(1-it)-x^(1-it))/(1-it), R(u)=A(u)-B(u).
- int_x^y u^(-σ)dA(u)=sum_(x<n<=y)n^(-s); int_x^y u^(-σ)dB(u)=(y^(1-s)-x^(1-s))/(1-s).
- Difference=int_x^y u^(-σ)dR(u)=R(y)y^(-σ)-R(x)x^(-σ)+σ int_x^y R(u)/u^(σ+1)du<<x^(-σ) as R(u)<<1 by (16.19).
- Removing main term before integration simplifies partial summation.

#### [p. 28] Theorem 16.15
- Theorem 1.12:
(16.23) ζ(s)=sum_(n<=y)n^(-s)+y^(1-s)/(s-1)+{y}/y^s-s int_y^inf {u}u^(-s-1)du.
- Outline for σ>1: ζ(s)=sum_(n<=y)n^(-s)+int_y^inf u^(-s)d floor(u). Add/subtract int_y^inf u^(-s)du=y^(1-s)/(s-1); integrate remainder by parts; resulting integral analytic for σ>0.
- Integral term << |s|/y^σ; choose y so large |s|y^(-σ)<=x^(-σ); subtract (16.20) from (16.23). [note: see sign mismatch in (16.21); (16.22) also discards pole term without a lower bound on |s-1|.]
- [p. 29] Corollary 1.17: ζ(1+it)<<log τ for |t|>=1. Corollary 10.5: |ζ(it)|≍|ζ(1+it)|τ^(1/2) for t>=1; by convexity (Exercise 10.1.19(c)), ζ(s)<<τ^(1-σ/2) log τ for 0<=σ<=1 as printed, and in particular ζ(1/2+it)<<τ^(1/4)log τ. [note: exponent printed with unclosed parenthesis, inconsistent with specialization.]

#### [p. 29] Theorem 16.16
- For 1<=a<=b<=2a<=2τ establish
(16.24) sum_(a<=n<=b)n^(-it)<<a^(1/2)τ^(1/6).
- a<=τ^(1/3): trivial <<a=a^(1/2)a^(1/2)<=a^(1/2)τ^(1/6).
- τ^(1/3)<=a<=τ^(2/3): (16.15). τ^(2/3)<=a<=τ: (16.14) gives <<τ^(1/2)=τ^(1/3)τ^(1/6)<=a^(1/2)τ^(1/6).
- Dyadic blocks on [1,x], x<=τ, geometric growth, bound by largest term:
(16.25) sum_(n<=x)n^(-it)<<x^(1/2)τ^(1/6).
- Partial summation gives sum_(n<=τ)n^(-1/2-it)<<τ^(1/6)log τ; combine (16.22).
- More precise initial sums from dyadic blocks using (16.13)–(16.15):
(16.26) sum_(n<=x)n^(-it)<< {x if x<=τ^(1/3); x^(1/2)τ^(1/6) if τ^(1/3)<=x<=τ^(2/3); τ^(1/2)log τ if τ^(2/3)<=x<=τ}.
[p. 30] (16.27) sum_(n<=x)n^(-it)<<τ^(1/2)log τ for x<=τ.
- Pólya–Vinogradov (Theorem 9.18): for χ nonprincipal mod q, sum_(n=M+1..M+N)χ(n)<<q^(1/2)log q.

#### [p. 30] Theorem 16.17
(16.28) E_0(χ)=1 if χ=χ_0; 0 otherwise.
- q=1: x<=τ use (16.27); x>τ split at τ, use (16.27) then (16.19).
- Principal q>1: sum_(n<=x,(n,q)=1)n^(-it)=sum_(d|q)µ(d)d^(-it)sum_(m<=x/d)m^(-it) by Möbius inversion.
- q=1 bound makes this = (sum_(d|q)µ(d)/d)x^(1-it)/(1-it)+O(d(q)τ^(1/2)log τ). First sum φ(q)/q and d(q)<=2q^(1/2).
- [p. 31] Primitive χ mod q>1: χ(n)=sum_(a=1..q)conj(χ(a))e(an/q)/τ(conj χ) for all n (Corollary 9.8); |τ(χ)|=q^(1/2) (Theorem 9.7). Thus
(16.30) sum_(n<=x)χ(n)n^(-it)=(1/τ(conj χ))sum_(a=1..q-1)conj(χ(a))sum_(n<=x)e(an/q)n^(-it).
- It suffices to show for q not dividing a:
(16.31) sum_(n<=x)e(an/q)n^(-it)<<τ^(1/2)(1/||a/q||+log(qτ)).
- Indeed RHS of (16.30) << q^(-1/2)τ^(1/2)sum_(a=1..q-1)(1/||a/q||+log(qτ)) << (qτ)^(1/2)(log(qτ)+sum_(1<=a<=q/2)1/a) << (qτ)^(1/2)log(qτ).
- To show (16.31), put f(u)=au/q-t log u/(2π); f'=a/q-t/(2πu). Define u_0 by |t|/(2πu_0)=||a/q||/2.
- If u_0<=x, sum_(u_0<=n<=x)e(an/q)n^(-it)<<1/||a/q|| by Corollary 16.6.
- Divide 1<=n<=min(x,u_0) into dyadic blocks; ||a/q||>=1/q implies u_0<<qτ, so <<log(qτ) blocks. f''(u)=t/(2πu^2); Theorem 16.7 gives sum_(U<=n<=2U)e(an/q)n^(-it)<<|t|^(1/2)+U|t|^(-1/2).
- Sum blocks: <<|t|^(1/2)log(qτ)+u_0|t|^(-1/2)<<|t|^(1/2)log(qτ)+|t|^(1/2)/||a/q||. Combine with large-u bound to obtain (16.31). [note: text does not separate t=0 when defining u_0 or using |t|^(-1/2).]
- [p. 32] Nonprincipal imprimitive χ induced by primitive χ* mod d with d|q; r=q/d. χ(n)=χ*(n) if (n,r)=1, else 0.
- Sum=sum_(n<=x,(n,r)=1)χ*(n)n^(-it)=sum_(n<=x)χ*(n)n^(-it)sum_(k|(n,r))µ(k)=sum_(k|r)µ(k)sum_(n<=x,k|n)χ*(n)/n^(it)=sum_(k|r)(µ(k)χ*(k)/k^(it))sum_(m<=x/k)χ*(km)/m^(it) as printed. [note: printed coprimality subscript is incomplete "(n,r)="; last displayed sum has both χ*(k) and χ*(km), unlike direct substitution.]
- Outer sum has d(r)<=2r^(1/2) terms; inner <<(dτ)^(1/2)log(dτ) by primitive case; hence <<(qτ)^(1/2)log(qτ).

#### [p. 32] 16.2.1 Exercises (statements, proofs not supplied)
1. M,K positive integers, K<=(M-1)/2; N=2M, Δ=(K+1/2)/M; α_n=Δn (1<=n<=M), α_n=(1-Δ)(n-M)+ΔM (M<n<=N); δ_n=α_(n+1)-α_n (1<=n<N), S=sum_(n=1..N)e(α_n). Show Δ<=δ_1<=...<=δ_(N-1)<=1-Δ, |S|=2 cot πΔ and |S|~cot(πΔ/2) if M/K large.
2. u_n weakly increasing, u_(n+1)-u_n weakly decreases to 0, n(u_(n+1)-u_n)->inf (Exercise F.1.4 example satisfies first two, not third). (a) Show u_n/log n->inf. (b) Use Kusmin–Landau to show u_n uniformly distributed mod 1. (c) (Fejér) f real on positive reals, weakly increasing, f' weakly decreases to 0 and xf'(x)->inf; show f(n) uniformly distributed mod 1.
[p. 33]
3. P(α)=sum_(n=1..N)e(n^2/N+nα). (a) P(α)<<N^(1/2) uniformly. (b) int_0^1 |P(α)|^2dα=N. (c) Deduce some α with |P(α)|>=N^(1/2).
4. For arbitrary real c>0, prove sum_(n=N..2N)e(c/n^2)<<c^(1/2)N^(-1)+c^(-1/2)N^2.
5. Show sum_(n=N..2N)e(n^2/(6N))<<1, but sum_(n=N..2N)e(n^2/(3N))≍N^(1/2).
6. If M_3<=f'''(x)<=AM_3 and f''(0)=0, prove sum_(n=1..N)e(f(n))<<_A M_3^(-1/3)+N^(3/2)M_3^(1/2).
7. If 1/N<=c<=2/N prove sum_(n=1..N)e(c n^3)<<N^(5/6); improve to N^(3/4+ε).
8. (a) Write n=mp^2+h to show sum_(n=1..p^3)e(n^3/p^3)=sum_(h=1..p^2)e(h^3/p^3)sum_(m=1..p)e(3mh^2/p). (b) Deduce for p!=3 the sum equals p^2. (c) Write n=3m+h to show sum_(n=1..27)e(n^3/27)=sum_(h=1..3)e(h^3/27)sum_(m=1..9)e(h^2m/3). (d) Deduce it equals 9.
[p. 34]
9. When M_(r+1)≍M_r/N (e.g. sum_(n=N..2N)n^(it)), show best Theorem 16.12 estimate obtained by choosing r so N^(-2+4/R)<<_r M_r<<_r N^(-1+2/R), and estimate then <<_r N M_r^(1/(R-2)).
10. f real with k+1 continuous derivatives, P(x)=sum_(r=0..k)f^(r)(0)x^r/r!. For k>=1 show sum_(n=1..N)e(f(n))<<S*(1+MN^(k+1)), with M=max_(0<=x<=N)|f^(k+1)(x)|/(k+1)!, S*=max_(X<=N)|sum_(n<=X)e(P(n))|.
11. z_1,...,z_N arbitrary complex, integer 1<=H<=N, S(α)=sum_(n=1..N)z_n e(αn), T(α)=sum_(m=1..N+H)e(αm), K(α)=sum_(h=1..H)e(αh). (a) H sum_(n=1..N)z_n=int_0^1 S(α)K(α)T(-α)dα. (b) int_0^1|S(α)|^2|K(α)|^2dα=H sum_n |z_n|^2+2 Re sum_(h=1..H)(H-h)sum_n z_(n+h)conj(z_n). (c) Derive Lemma 16.8.

### [p. 35] 16.3 van der Corput's method

#### [p. 35] Theorem 16.18
- Choose integer N with |N-(α+β)/2|<=1/2; replace f(x) by f(x)-Nx. Both sums unchanged (ν translated); new α'=α-N, β'=β-N, |α'+β'|<=1. Thus assume |α+β|<=1.
- F(x)=e(f(x)) for a<=x<=b, 0 otherwise; F in L^1(R), bounded variation. Poisson (Theorem D.3): sum_n (F(n+)+F(n-))/2=lim_(K->inf)sum_(k=-K..K)Fhat(k). LHS differs from (16.32) LHS by O(1); desired integrals are Fhat(ν). Suffices for all sufficiently large K:
(16.33) sum_(|k|<=K, k not in [α-1,β+1])Fhat(k)<<log(2+β-α).
- Integration by parts: Fhat(k)=e(f(a)-ka)/(2πik)-e(f(b)-kb)/(2πik)+(1/k)int_a^b f'(x)e(f(x)-kx)dx.
- If k>β, f'/(f'-k) monotonic, integral <<β/(k-β) by Theorem 16.1; [p. 36] sum_(k>β+1)β/(k(k-β))≍log(2+β). [note: bound written with β rather than max(|α|,|β|); equivalence not uniform for β near zero.] Likewise k<α.
- Tail=e(f(a))/(2πi) sum_(0<|k|<=K,k not in [α-1,β+1])e(-ka)/k-e(f(b))/(2πi)sum_(0<|k|<=K,k not in [α-1,β+1])e(-kb)/k+O(log(2+β-α)).
- Pair k,-k except at most one (bounded contribution), since |α+β|<=1. Tail=e(f(b))sum_(β+1<k<=K)sin(2πkb)/(πk)-e(f(a))sum_(β+1<k<=K)sin(2πka)/(πk)+O(log(2+β-α)).
- Sine sums bounded by Theorem D.1, or directly: odd, period 1 in b, reduce to 0<b<=1/2. For k<=1/b, sin u<=u gives summand <=2b (bound in modulus); <<1/b terms => O(1). For u<=k<=v, sum sin(2πkb)<<1/b by (16.4). Partial summation gives sum_(u<=k<=v)sin(2πkb)/(πk)<<1/(ub) if u>0; u>=1/b in application. Hence (16.33).
- If f''>=M_2>0 then each integral in (16.32)<<M_2^(-1/2) by Theorem 16.3; number f'(b)-f'(a)+O(1). With f''<=AM_2, count <<_A(b-a)M_2+1; RHS <<_A(b-a)M_2^(1/2)+M_2^(-1/2), second proof of Theorem 16.7.

#### [p. 37] Theorem 16.19
- g'(x_0)=0 and (16.34); q(x)=g(x_0)+g''(x_0)(x-x_0)^2/2. For g=q, (16.3) gives int_(-inf)^inf e(q(x))dx=e(g(x_0)+1/8)g''(x_0)^(-1/2).
- q' increasing, q'(x)>=M_2(b-x_0) for x>=b => int_b^inf e(q)dx<<M_2^(-1)(b-x_0)^(-1) (Theorem 16.1), also <<M_2^(-1/2) (Theorem 16.3); analogous left tail.
(16.35) int_a^b e(q(x))dx=e(g(x_0)+1/8)g''(x_0)^(-1/2)+O(R_1).
- [p. 38] By Theorem 16.3 integral in (16.37)<<M_2^(-1/2); done if a<=x_0<a+M_2^(-1/2) or b-M_2^(-1/2)<x_0<=b, since R_1 suffices. Assume
(16.42) a+M_2^(-1/2)<=x_0<=b-M_2^(-1/2).
- Normalize g(x_0)=0, x_0=0 by translation and constant phase. g=q+r, Taylor remainders:
(16.43) r(x)=(x^3/2)int_0^1(1-u)^2 g^(3)(xu)du.
(16.44) r'(x)=x^2 int_0^1(1-u)g^(3)(xu)du.
- Suffices by (16.35) (text refers to (16.34)) to show
(16.45) int_a^b e(q(x))(e(r(x))-1)dx<<R_1+R_2.
- I=[c,d]=[a,b] intersect [-δ,δ], δ free; J=[a,b] minus I (0,1 or 2 intervals). [p. 39] |g'|>=δM_2 on J by (16.34); int_J e(g)dx<<δ^(-1)M_2^(-1) by Theorem 16.1. Same for q, since q''=g''(0)>=M_2.
(16.46) int_J e(q(x))(e(r(x))-1)dx<<δ^(-1)M_2^(-1).
- e(q(x))/(2πig''(0)) antiderivative of x e(q(x)); integrate by parts on I:
(16.47) int_I e(q(x))(e(r(x))-1)dx=[e(q(x))(e(r(x))-1)/(2πig''(0)x)]_c^d-(1/g''(0))int_I e(q(x))(e(r(x))r'(x)/x-(e(r(x))-1)/(2πix^2))dx.
- d=min(b,δ), 1/d<=1/b+1/δ. Upper endpoint <<b^(-1)M_2^(-1)+δ^(-1)M_2^(-1)<<R_1+δ^(-1)M_2^(-1) by (16.42); similarly lower.
- r<<|x|^3 M_3, r'<<x^2 M_3 by (16.43),(16.44). |e(u)-1|<=2π|u| => integrand <<|x|M_3; integral term <<δ^2 M_2^(-1)M_3. Balance with (16.46) by δ=M_3^(-1/3) => (16.38).
- Refined R_2: take I=[a,b] in (16.47), boundary <<R_1 (d=b; lower similarly). Split integral in (16.47) into T_1,T_2 from first and second terms in brackets. h(x)=r'(x)x^(-2), j(x)=g'(x)x^(-1).
- T_1=int_a^b(h/j)e(g)g'dx=[he(g)/(2πij)]_a^b-int_a^b(d/dx)(h/j)e(g)/(2πi)dx.
- [p. 40] h<<M_3, h'<<M_4 by (16.44); j=int_0^1 g''(xu)du>=M_2, j'=int_0^1 u g'''(xu)du<<M_3. (d/dx)(h/j)=h'/j-hj'/j^2<<M_4/M_2+M_3^2/M_2^2. Hence T_1<<M_2^(-1)M_3+M_2^(-1)M_4(b-a)+M_2^(-2)M_3^2(b-a).
- For T_2 split into I,J as before. k(x)=r(x)x^(-3)<<M_3, k'<<M_4 by (16.43); m(x)=(e(x)-1)/x<<1, m'<<1.
- I contribution as written: int_c^d e(q(x))x m(r(x))k(x)dx=[e(q(x))m(r(x))k(x)/(2πig''(0))]_c^d-int_c^d(e(q(x))/(2πig''(0)))(m'(r(x))r'(x)k(x)+m(r(x))k'(x))dx<<M_2^(-1)M_3+M_2^(-1)M_3^2(d-c)^3+M_2^(-1)M_4(d-c).
- Use d-c<=δ in second factor as printed, d-c<=b-a in third. [note: I length can be 2δ; implied constant unaffected. I-contribution display drops factor 1/(2πi) of T_2.] Thus int_I e(q(x))(e(r(x))-1)/(2πix^2)dx<<M_2^(-1)M_3+M_2^(-1)M_3^2δ^3+M_2^(-1)M_4(b-a).
- On J bound int_J e(g(x))x^(-2)dx and int_J e(q(x))x^(-2)dx separately. |g'(x)x^2|>=M_2δ^3; derivative g''(x)x^2+2g'(x)x>0, so first <<M_2^(-1)δ^(-3) by Theorem 16.1. q'(x)x^2=g''(0)x^3 monotonic, second <<M_2 δ^(-3) as printed. [note: second bound has M_2 rather than inverse, while next display uses M_2^(-1).]
- T_2<<M_2^(-1)M_3+M_2^(-1)M_3^2δ^3+M_2^(-1)M_4(b-a)+M_2^(-1)δ^(-3); choose δ=M_3^(-1/3).
- [p. 41] (16.47)<<R_1+M_2^(-1)(T_1+T_2)<<R_1+M_2^(-2)M_3+M_2^(-2)M_4(b-a)+M_2^(-3)M_3^2(b-a). Put U=M_2^(-1)/(b-a); second term geometric mean of U and fourth; U<<R_1 by (16.42). Absorb second into first and fourth, giving (16.39).
- For (16.40) apply to -g and conjugate.

#### [p. 41] Theorem 16.20
- Assume M_2>=N^(-2); else trivial as <=N+1 terms on left and E_1>>M_2^(-1/2). Apply Theorem 16.18.
- [p. 42] Theorem 16.3 uniformly in ν:
(16.51) int_a^b e(f(x)-νx)dx<<M_2^(-1/2).
(16.52) β-α=(b-a)f''(ξ)<<_A M_2 N.
- Hence sum_(a<=n<=b)e(f(n))=sum_(α<=ν<=β)int_a^b e(f(x)-νx)dx+O_A(E_1). If β-α<=1 done by (16.51). Otherwise β-α>1 and
(16.53) sum_(α<=ν<=β)1≍_A M_2 N.
[note: printed ≍_A requires b-a comparable to N; only upper bound used subsequently.]
- Apply Theorem 16.19 to g(x)=f(x)-νx, x_0=x_ν, replacing each integral by e(f(x_ν)-νx_ν+1/8)/sqrt(f''(x_ν)) with error
(16.54) <<M_2^(-1)M_3^(1/3)+min(M_2^(-1)(x_ν-a)^(-1),M_2^(-1/2))+min(M_2^(-1)(b-x_ν)^(-1),M_2^(-1/2)).
- First term total <<M_3^(1/3)N=E_2 by (16.53). ν-α=f'(x_ν)-f'(a)=(x_ν-a)f''(ξ)<=AM_2(x_ν-a); second term <=min(A/(ν-α),M_2^(-1/2)). Total <<_A M_2^(-1/2)+sum_(α+1<=ν<=β)1/(ν-α)<<E_1; third likewise.
- For fourth derivative case replace first term by (b-a)M_2^(-2)M_4+(b-a)M_2^(-3)M_3^2 (Theorem 16.19); [p. 43] total <<(M_4/M_2)N^2+(M_3^2/M_2^2)N^2 by (16.53). Negative f'' case by conjugation.

#### [p. 43] Corollary 16.21
- Substitute M_2=λN^(-θ-1), M_3=AλN^(-θ-2), M_4=AλN^(-θ-3) in (16.50), E_2<<1 absorbed in log term.

#### [p. 43] Definition 16.1
- (16.55),(16.56) specify derivatives close to those of φ. A-process uses Lemma 16.8; B-process Theorem 16.20/Corollary 16.21.

#### [p. 44] Definition 16.2 and seven observations
1. May assume
(16.59) λN^(-θ)>=1.
- For λN^(-θ)<1/2, Corollary 16.6: sum_(n in I)e(f(n))<<N^θ/λ<<1 as printed. [note: last inequality contradicts this range; first is enough for (16.58).] For 1/2<=λN^(-θ)<1, Theorem 16.7: sum<<N^(1/2)<<(λN^(-θ))^k N^l as l>=1/2.
2. M=floor N, λ=lcm(1,2,...,2M), f(x)=-λ/x=φ(x) with θ=2. f(n) integer for 1<=n<=2N as printed; sum_(M+1<=n<=2M)e(f(n))=M>>N. λ=exp(ψ(2M))=exp((2+o(1))N) (PNT). [note: integer claim up to 2N may include 2M+1; displayed sum unaffected.]
- [p. 45] N<<(λN^(-2))^k N^l forces k>=0 and if k=0, l>=1. Text says only exponent pair of form (k,1) is (0,1). [note: printed conclusion reverses coordinates of preceding implication; later text includes (1/2,1) in exponent pairs.]
3. If l>1, estimate worse than (k,1), itself worse than (0,1) by (16.59); hence impose l<=1.
4. For M=floor N, 1/n (M+1<=n<=2M) spaced at least δ=1/(2M(2M+1)). Selberg S_-(x) (Theorem E.3) for [Λ,2Λ], δ as above.
- int_Λ^(2Λ)|sum_(n=M+1..2M)e(-λ/n)|^2 dλ>=int_R S_-(λ)|sum e(-λ/n)|^2 dλ=sum_(m,n=M+1..2M)Shat_-(1/m-1/n)=Shat_-(0)M=(Λ-2M(2M+1))M.
- Λ=4M(2M+1) => exists λ in [Λ,2Λ] with sum_(n=M+1..2M)e(f(n))>>N^(1/2), f=-λ/x, f'=λ/x^2. Exponent pair gives N^(1/2)<<(λN^(-2))^k N^l+N^2/λ<<N^l, so l>=1/2.
5. Theorem 16.7 => (1/2,1/2) exponent pair. Since l>=1/2 and (16.59), any k>1/2 inferior. [p. 46] Thus restrict k<=1/2.
6. If (k,1/2) exponent pair, must k=1/2. H arbitrary positive integer, λ>0 with λ^2=lcm(1,...,H); ν|λ^2 for positive ν<=H. N=λ^2 H^(-2), f(x)=2λx^(1/2). Definitions 16.1,16.2: sum_(N<n<=2N)e(f(n))<<(λN^(-1/2))^k N^(1/2)+λ^(-1)N^(1/2). Since λN^(-1/2)=H, bound <<H^k N^(1/2)+H^(-1)<<H^k N^(1/2).
- Corollary 16.21:
(16.60) sum_(a<=n<=b)e(f(n))=sum_(α<=ν<=β)e(f(x_ν)-νx_ν-1/8)/sqrt(-f''(x_ν))
(16.61) +O_A(log(2+H)+N^(1/2)H^(-1/2)),
where α=H/sqrt(2), β=H, x_ν=λ^2ν^(-2).
(16.62) -f''(x_ν)=ν^3 λ^(-2)/2>>H/N.
(16.63) f(x_ν)-νx_ν=λ^2/ν in Z.
- RHS main sum >>H(N/H)^(1/2)=H^(1/2)N^(1/2); same bound for sum_(N<n<=2N)e(f(n)). Thus
(16.64) l=1/2 => k=1/2.
7. Convexity: for exponent pairs (k',l'),(k'',l''), (16.59) gives sum_(n in I)e(f(n))<<min((λN^(-θ))^k' N^l',(λN^(-θ))^k'' N^l''). [p. 47] For 0<=η<=1 replace min by (λN^(-θ))^k N^l with k=ηk'+(1-η)k'', l=ηl'+(1-η)l''. In particular (1/2,1/2),(0,1), η=2k yield (k,1-k), 0<=k<=1/2; any pair above line inferior to one on it.

#### [p. 47] Lemma 16.22
- Let φ_1(x)=φ(x;h)=φ(x)-φ(x+h), ψ(x)=-λθh x^(-θ) (printed). For 1<=s<=r-1,
f_1^(s)(x)-φ_1^(s)(x)=-int_x^(x+h)(f^(s+1)(y)-φ^(s+1)(y))dy, modulus <=ε int_x^(x+h)|φ^(s+1)(y)|dy=ε|φ_1^(s)(x)|.
- [p. 48] Text uses hφ'(x)=-ψ(x), hence φ_1^(s)(x)-ψ^(s)(x)=-int_x^(x+h)(φ^(s+1)(y)-φ^(s+1)(x))dy=-int_x^(x+h)int_x^y φ^(s+2)(z)dz dy. [note: (16.55) gives φ'=λx^(-θ); reference function of stated target class is -λh x^(-θ), inconsistent with printed ψ.]
- Modulus <=(h^2/2)|φ^(s+2)(x)|=(h/2)|ψ^(s+1)(x)|<=ε|ψ^(s)(x)| by h bound. Thus |φ_1^(s)|<(1+ε)|ψ^(s)|, |f_1^(s)-ψ^(s)|<ε(|φ_1^(s)|+|ψ^(s)|)<(2ε+ε^2)|ψ^(s)|. [note: concluding 3ε needs ε<=1; not stated in lemma.]

#### [p. 48] Theorem 16.23
- 0<=k/(2k+2)<(k+1)/(2k+2)=1/2; 1/2<=l'=1/2+l/(2k+2)<=1/2+1/(2k+2)<=1. Need r'>=2, 0<ε'<1/2 so (16.58) with new exponents. Since l'>=1/2+(1/2)/(2*(1/2)+2)=2/3 and (16.59), assume
(16.65) |I|>N^(2/3)
else trivial. [p. 49] For 1<=λN^(-θ)<=N^(1/6), Theorem 16.7 gives sum<<(λN^(-θ-1))^(1/2)N+(λ^(-1)N^(θ+1))^(1/2)<<N^(2/3); assume
(16.66) λN^(-θ)>=N^(1/6).
- Take r>=1+r(k,l) and 0<ε<=(1/3)ε(k,l) as printed; f in F(N,[a,b],λ,θ,r,ε), S=sum_(n in I)e(f(n)).
- Lemma 16.8: |S|^2<<N^2/H+(N/H)sum_(1<=h<=H)|S_1(h)|, S_1(h)=sum_(a<n<=b-h)e(f_1(n;h)), with
(16.67) 1<=H<=min(b-a,2εN/(r+θ)).
- Lemma 16.22: f_1 in F(N,[a,b-h],λθh,θ+1,r-1,3ε); exponent pair (k,l) applies.
- |S|^2<<N^2/H+(N/H)sum_(1<=h<=H)((hλN^(-θ-1))^k N^l+h^(-1)λ^(-1)N^(θ+1)).
(16.68) |S|^2<<N^2/H+N^(l+1-k(θ+1))λ^k H^k+N^(θ+2)λ^(-1)H^(-1)log N.
- Last term bounded by first by (16.66). Balance first two:
(16.69) H^(k+1)=N^(-l+1+k(θ+1))λ^(-k).
- [p. 50] If permissible by (16.67), S<<(λN^(-θ))^(k/(2k+2)) N^((k+l+1)/(2k+2)). Otherwise take H=min(b-a,2εN/(r+θ)); text says first term dominates second, so S<<NH^(-1/2)<<N^(2/3) by (16.65). [note: lower-bound failure H<1 not explicitly treated.]

#### [p. 50] Preparation for Process B and Lemma 16.24
(16.70) f'(x(y))=y.
(16.71) g(y)=yx(y)-f(x(y)).
(16.72) x'(y)=1/f''(x(y)).
(16.73) g'(y)=x(y)+yx'(y)-f'(x(y))x'(y)=x(y).
- For f=φ, f'=λx^(-θ), x(y)=λ^(1/θ)y^(-1/θ). Put
(16.74) ψ(y)=λ^(1/θ)y^(1-1/θ)/(1-1/θ) when θ!=1, λ log y otherwise.
[p. 51]
(16.75) g''(y)=1/f''(x(y)).
(16.76) g^(s)(y)=(1/f''(g'(y))^(2s-3)) sum_(2<=t_1,...,t_(s-2)<=s, t_1+...+t_(s-2)=3s-6)c_s(t) prod_(j=1..s-2) f^(t_j)(g'(y)),
for 3<=s<=r (also s=2 with empty-product convention), by induction; c_s(t) depend only on s,t.
- α>=(1-ε)λ(2N)^(-θ), β<=(1+ε)λN^(-θ). φ'(x)<=λN^(-θ) for x in [N,2N]; ψ'(y)<=λ^(1/θ)α^(-1/θ)<=(1-ε)^(-1/θ)2N, ψ'(y)>=λ^(1/θ)β^(-1/θ)>=(1+ε)^(-1/θ)N.
- By (16.73), inverse properties: φ'(g'(y))-f'(g'(y))=φ'(g'(y))-y=φ'(g'(y))-φ'(ψ'(y))=(g'(y)-ψ'(y))φ''(ξ) for intermediate ξ.
- |φ''(ξ)|>=θλ(1-ε)^(1+1/θ)(2N)^(-θ-1). Thus |φ'(x(y))-f'(x(y))|>=|g'(y)-ψ'(y)|θλ(1-ε)^(1+1/θ)(2N)^(-θ-1).
- [p. 52] |g'-ψ'|<=θ^(-1)λ^(-1)(1-ε)^(-1-1/θ)(2N)^(θ+1)εφ'(x(y))<=θ^(-1)(1-ε)^(-1-1/θ)2^(θ+1)εN<=θ^(-1)(1-ε)^(-1-1/θ)2^(θ+1)(1+ε)^(1/θ)εψ'(y).
- Higher derivatives: use (16.76) for f,g and φ,ψ. Each monomial F(z_1,...,z_k)=c z_1^(-m) z_2...z_k. Difference F(z)-F(w)=sum_(j=1..k)(F(z_1,...,z_j,w_(j+1),...,w_k)-F(z_1,...,z_(j-1),w_j,...,w_k)). If z_1,w_1 same sign, j-th term=(z_j-w_j)F_j(z_1,...,z_(j-1),ξ_j,w_(j+1),...,w_k), intermediate ξ_j.
- Here difference z_j-w_j=f^(t)(g'(y))-φ^(t)(ψ'(y))=[f^(t)(g')-φ^(t)(g')]+[φ^(t)(g')-φ^(t)(ψ')]; first <=ε|φ^(t)(g')| in modulus, second =(g'-ψ')φ^(t+1)(ξ) by MVT. Thus |f^(t)(g')-φ^(t)(ψ')|<=ε|φ^(t)(g')|+C'ε|ψ'||φ^(t+1)(ξ)|. Straightforward calculation completes as in text. [note: uniformity in ε of C for arbitrary positive ε not explicit; Definition 16.2 restricts ε<1/2.]

#### [p. 52] Theorem 16.25
- 0<=l-1/2<=1/2<=k+1/2<=1. B interchanges (0,1),(1/2,1/2); no other pair with l=1/2 by (16.64); assume l>1/2.
- [p. 53] Choose r>=max(3,r(k,l,1/θ)) (printed missing closing parenthesis), C=C(θ,r) from Lemma 16.24, then ε' with 0<ε'<=min(1,C^(-1))ε(k,l,1/θ). f in F(N,I,λ,θ,r,ε), I=[a,b], α=f'(b), β=f'(a). For J=[M,M'] subset [α,β], M'<=2M, Lemma 16.24 gives g in F(M,J,λ^(1/θ),1/θ,r,ε') as printed. [note: choice of ε vs ε' not explicit.]
- Sum_(n in J)e(-g(n))<<(λ^(1/θ)M^(-1/θ))^k M^l+λ^(-1/θ)M^(1/θ).
- λN^(-θ)<<α<=β<<λN^(-θ), assume (16.59); dyadic M=α,2α,... gives for K=[α,γ], α<=γ<=β, sum_(n in K)e(-g(n))<<N^k(λN^(-θ))^l+N^(-1).
- -f''(x(n))≍λN^(-1-θ), x(y) from (16.70) (text cites (16.57)); r>=3 implies f'' monotonic. Partial summation:
sum_(n in [α,β])e(-g(n))/sqrt(-f''(x(n)))<<N^k(λN^(-θ))^l λ^(-1/2)N^((1+θ)/2)+N^(-1)λ^(-1/2)N^((1+θ)/2)<<(λN^(-θ))^(l-1/2)N^(k+1/2)+λ^(-1/2)N^((1+θ)/2).
- Corollary 16.21: sum_(n in I)e(f(n))<<(λN^(-θ))^(l-1/2)N^(k+1/2)+log(1+λN^(-θ))+λ^(-1/2)N^((1+θ)/2). Since l>1/2,k>=0 and (16.59), log dominated by first; third <=N^(1/2), also dominated by first.

#### [p. 54] Theorem 16.26
- Follow Theorem 16.16 (it corresponds to (1/6,2/3)). Suffices for a<=b<=2a, a<=τ^2 to show sum_(a<=n<=b)n^(it)<<a^(1/2)τ^η.
- [p. 55] η=k/2+l/2-1/4; immediate when τ<a<=τ^2 by Corollary 16.6. For remaining range use (k,l) and B(k,l)=(l-1/2,k+1/2) to get sum<<min((τ/a)^k a^l,(τ/a)^(l-1/2)a^(k+1/2))+τ^(-1)a<<a^(1/2)(min(a^(l-k-1/2)τ^k,a^(k-l+1/2)τ^(l-1/2))+1).
- Replace minimum by geometric mean =τ^(k/2+l/2-1/4); deduce bound as in Theorem 16.16.

#### [p. 55] Corollary 16.27
- Apply Theorem 16.26 with (11/82,57/82).

#### [p. 56] Theorem 16.28
- Exercise E.2.4: for any positive integer J, period-1 trigonometric polynomials T_±(x)=sum_(j=-J..J)That_±(j)e(jx) of degree <=J, T_-<=s<=T_+, That_±(0)=±1/(2J+2), That_±(j)<<1/|j| for j!=0.
- sum_(n in I)s(f(n))<=N/(2J+2)+sum_(0<|j|<=J)That_+(j)sum_(n in I)e(jf(n))<=N/(2J+2)+C sum_(j=1..J)(1/j)|sum_(n in I)e(jf(n))|.
- Similarly sum_(n in I)s(f(n))>=-N/(2J+2)-C sum_(j=1..J)(1/j)|sum_(n in I)e(jf(n))|.
- |j|f in F(N,I,|j|λ,θ,r,ε); exponent pair applies by conjugation to both signs. Then sum s(f(n))<<N/(J+1)+sum_(j=1..J)(1/j)((jλN^(-θ))^k N^l+j^(-1)λ^(-1)N^θ)<<N/(J+1)+(JλN^(-θ))^k N^l+λ^(-1)N^θ.
- [p. 57] Take J=floor(λ^(-k/(k+1))N^((1+kθ-l)(k+1))) as printed. [note: product exponent (1+kθ-l)(k+1) instead of quotient in balancing; J=0 case not discussed.] Gives conclusion for k!=0 as claimed; for k=0, l=1, trivial.

#### [p. 57] Theorem 16.29
- Initial steps Theorem 2.3:
(16.77) sum_(n<=x)d(n)=2 sum_(n<=sqrt(x))x/n-2 sum_(n<=sqrt(x))s(x/n)-floor(sqrt(x))^2-floor(sqrt(x)).
- Initial steps (1.26): sum_(n<=y)1/n=log y+C_0-s(y)/y-int_y^inf s(u)/u^2 du. Since int_y^u s(v)dv<<1, integration by parts gives last term <<y^(-2); hence sum_(n<=y)1/n=log y+C_0-s(y)/y+O(1/y^2).
- Text uses x-floor(sqrt(x))^2-floor(sqrt(x))=2sqrt(x)s(sqrt(x))+O(1). Substitution in (16.77) gives Δ(x)=-2 sum_(n sqrt(x))s(x/n)+O(1) (subscript printed without relation; following dyadic partition uses n<=sqrt(x)).
- Partition [1,sqrt(x)] into [N,N'] with N'<=2N, N<=sqrt(x). Theorem 16.28 with θ=2 bounds each by (xN^(-2))^(k/(k+1)) N^((k+l)(k+1))+x^(-1)N^2<<x^(k(k+1))N^((l-k)(k+1))+x^(-1)N^2 as printed. [note: three exponents written as products with (k+1), not quotients; phase x/n also has opposite sign to φ with θ=2.]
- [p. 58] Since (k,l)!=(1/2,1/2), l>k; sum over dyadic subintervals yields x^((k+l)(2k+2))+1<<x^((k+l)(2k+2)) as printed. [note: printed product instead of quotient disagrees with theorem.] If (1/2,1/2), proof gives extra log x.
- A(k,l)=(k',l') => desired exponent k'+l'-1/2. B reflects across l=k+1/2; minimize k'+l' as for zeta estimate (text cites Theorem 20). (11/30,8/15) maps to (11/82,57/82).

#### [p. 58] Corollary 16.30
- Apply Theorem 16.29 with (11/30,8/15).

#### [p. 58] 16.3.1 Exercises (statements, proofs not supplied)
1. I(α)=int_0^1 e(αx+log log(e/x))dx. Show I(α)=(e(α)-e(log log α))/(2πiα)+o(1/α) as α->inf; explain why larger than f''(x_0)^(-1/2).
2. I(α)=int_0^1 e(αx+log log(1/(x(1-x))))dx; show |I(α)|≍1/(sqrt(α)log α) as α->+inf.
3. For positive integer N, show sum_(n=1..N)e((n/3)^(3/2))=2^(1/4)3^(-3/2)N^(3/4)+O(N^(1/4)).
[p. 59]
4. E(n) number of length-n words in A,B ending B, without consecutive B's; A(n),B(n) count those beginning A,B respectively, E=A+B. A(1)=0,B(1)=1,A(2)=1,B(2)=0. Fibonacci F_0=0,F_1=1,F_(n+1)=F_n+F_(n-1). (a) If A(n)=F_(n-1), B(n)=F_(n-2) show A(n+1)=F_n,B(n+1)=F_(n-1). (b) Deduce E(n)=F_n for positive n. (c) Starting from (0,1), using words of length 1 through n generates F_(n+2) pairs in total (ignoring duplicates; AB and BAB coincide in Table 16.1).
5. (a) χ(d)=(-4|d) nonprincipal mod 4, S(y)=sum_(n<=y)χ(n). Show S(y)=1/2-s((y-1)/4)+s((y-3)/4), and sum_(n<=y)χ(n)/n=π/4+(S(y)-1/2)/y+O(1).
- (b) r(n)=4 sum_(d|n)χ(d), R(x)=sum_(n<=x)r(n)-πx, T(y;a,b)=sum_(n<=y)s((x-a)/(4n+b)). Show R(x)/4=T(sqrt(x);0,1)-T(sqrt(x);0,3)+T(sqrt(x);3,0)-T(sqrt(x);1,0)+O(1).
- [p. 60] (c) For exponent pair (k,l)!=(1/2,1/2), show R(x)<<x^((k+l)/(2k+2)); in particular R(x)<<x^(27/82).
6. (a) Q(x,h) counts squarefree q with x-h<q<=x. Suppose 1<=h<=x/2, sqrt(h)<=z<=sqrt(x). Show Q(x,h)=6h/π^2+O((R+S)log x+sqrt(h)), R=sup_(a<=z) sup_(b<=2a) sup_(x-h<=y<=x)|sum_(a<=n<=b)s(y/n^2)|, S=sup_(a<=xz^(-2)) S(a), S(a)=sup_(b<=2a) sup_(x-h<=y<=x)|sum_(a<=n<=b)s(y^(1/2)/n^(1/2))|.
- (b) Show R<<x^(1/3)z^(-1/3)+xz^(-3), and if (k,l) exponent pair then S<<x^(k/(k+1))a^((l-2k)/(k+1))+x^(-1)z^3. [note: S is a supremum over a, but RHS retains a.]
- (c) Show exists positive C such that whenever Cx^(2/9)log x<=h<=x, a squarefree q satisfies x-h<q<=x.

### [p. 60] 16.4 Notes
- [p. 61] Fresnel integrals S(t)=int_0^t sin(πu^2/2)du, C(t)=int_0^t cos(πu^2/2)du; text says C+iS=z(t) of Fig.16.1. [note: scale differs from z(t)=int_0^t exp(iu^2)du.] erf z=(2/sqrt(π))int_0^z exp(-u^2)du. Text gives z(t)=(sqrt(π)/2)(1/sqrt(2)+i/sqrt(2))erf((1/sqrt(2)-i/sqrt(2))t).
- z'(t)=exp(it^2) => |z'|=1, arc length for 0<=t<=T equals T; z''(t)=2it exp(it^2), modulus 2t for t>0. Scaled spiral used to connect straight track and circular arc with continuous acceleration (also highways and roller coasters).
- Exercises 16.1.1(2),(3) applied to Hardy-Littlewood method: Hua (1965) Lemma 10.1, Vaughan (1997) Theorem 7.3, Talmage (2022) Theorem 3.1.
- [p. 62-63] Exponent Pair Conjecture and subsequent bounds recorded in Remarks; remainder historical.
[p. 63-65] 16.5 References: bibliography excluded per protocol. [p. 66] Blank except running header.

### [p. 67] 17.1 Principles of the method

- Let S=sum_(n<=N) f(n)Λ(n). Vinogradov's original decomposition f(1)+sum_(sqrt(N)<p<=N)f(p)=sum_(n<=N,(n,P)=1)f(n)=sum_(t|P,t<=N)µ(t)sum_(r<=N/t)f(rt). For N/2<t<=N inner sum has one term, so rearrange into two types.
(17.1) Type I: sum_(t<=T)a(t)sum_(r<=N/t)f(tr).
[p. 68]
(17.2) Type II: sum_(mk<=N,m>U,k>V)b(m)c(k)f(mk).
- Coefficients fixed independent of f; T small compared with N for Type I, both m,k bounded away from small values for Type II.
(17.3) F(s)=sum_(d<=U)Λ(d)d^(-s), G(s)=sum_(k<=V)µ(k)k^(-s).
(17.4) -ζ'/ζ(s)=F(s)-ζ(s)F(s)G(s)-ζ'(s)G(s)+(-ζ'(s)-F(s)ζ(s))(1/ζ(s)-G(s)), σ>1.
- Expand ζ(s)=sum_(r>=1)r^(-s), -ζ'(s)=sum_(m>=1)(log m)m^(-s), compare coefficients:
(17.5) Λ(n)=c_1(n)+c_2(n)+c_3(n)+c_4(n).
- c_1(n)=Λ(n) if n<=U, 0 otherwise; c_2(n)=-sum_(rdk=n,d<=U,k<=V)Λ(d)µ(k); [p. 69] c_3(n)=sum_(mk=n,k<=V)µ(k)log m. Coefficient of m^(-s) in first factor of last product of (17.4) is log m-sum_(d|m,d<=U)Λ(d)=sum_(d|m,d>U)Λ(d). Thus c_4(n)=sum_(mk=n,m>U,k>V)(sum_(d|m,d>U)Λ(d))µ(k).
(17.6) S=S_1+S_2+S_3+S_4, S_i=sum_(n<=N)f(n)c_i(n).
- S_1=sum_(n<=U)f(n)Λ(n), usually trivial. Let a(t)=-sum_(dk=t,d<=U,k<=V)Λ(d)µ(k), c_2(n)=sum_(t|n)a(t).
(17.7) S_2=sum_(t<=UV)a(t)sum_(r<=N/t)f(tr).
- |a(t)|<=sum_(d|t)Λ(d)=log t<=log UV.
(17.8) S_2<<(log UV)sum_(t<=UV)|sum_(r<=N/t)f(rt)|.
- [p. 70] S_3=sum_(k<=V)µ(k)sum_(m<=N/k)f(km)log m=int_1^N sum_(k<=V)µ(k)sum_(w<=m<=N/k)f(km) dw/w.
(17.9) S_3<<(log N)sum_(k<=V)max_(w>=1)|sum_(w<=m<=N/k)f(km)|.
- b(m)=sum_(d|m,d>U)Λ(d); c_4(n)=sum_(mk=n,m>U,k>V)b(m)µ(k). Hence S_4=sum_(U<m<=N/V)b(m)sum_(V<k<=N/m)µ(k)f(mk).
(17.10) |sum_(M<m<=2M)b_m sum_(k<=N/m)c_k f(mk)|<=Δ(M)(sum_(M<m<=2M)|b_m|^2)^(1/2)(sum_(k<=N/M)|c_k|^2)^(1/2), arbitrary complex b_m,c_k.
- Cut U<=m<=N/V into <<log N dyadic blocks, setting unused coefficients zero. S_4<<(log N)max_(U<=M<=N/V) Δ(M)(sum_(M<m<=2M)b(m)^2)^(1/2)(sum_(k<=N/M)|µ(k)|^2)^(1/2). Since |b(m)|<=log m, first sum <<M(log 2M)^2, second <<N/M.
[p. 71]
(17.11) S_4<<N^(1/2)(log N)^2 max_(U<=M<=N/V)Δ(M).
- In discussion assume |f(n)|<=1: S<<N trivially, seek o(N); S_1<<U, require U=o(N). S_2<<(log UV)sum_(t<=UV)N/t<<N(log UV)^2 trivially; modest average cancellation enough, need UV considerably smaller than N. S_3 similar, shorter outer range. By two Cauchy applications LHS (17.10)<=sum_(M<m<=2M)|b_m|sum_(k<=N/M)|c_k|<<(M*N/M)^(1/2)||b||_2||c||_2. Thus Δ(M)<<N^(1/2), S_4<<N(log N)^2 trivially; logarithmic power saving enough. If f unimodular totally multiplicative, no nontrivial Δ bound (text chooses b_m=f(m), c_k=f(k); note: conjugates needed for cancellation of f(mk)). Averaging over multiplicative f_i works in Ch.20.
- [p. 72] Cauchy: LHS (17.10)<=(sum_m |b_m|^2)^(1/2)(sum_(M<m<=2M)|sum_(k<=N/m)c_k f(mk)|^2)^(1/2). Second sum equals
(17.12) sum_(j<=N/M)sum_(k<=N/M)c_j conj(c_k)sum_(M<m<=2M,m<=N/j,m<=N/k)f(mj)conj(f(mk)).
- |c_j c_k|<=(|c_j|^2+|c_k|^2)/2, symmetry =>
(17.13) (17.12)<=sum_(k<=N/M)|c_k|^2 sum_(j<=N/M)|sum_(M<m<=2M,m<=N/j,m<=N/k) f(mj)conj(f(mk))|.
- Bound by (sum_k|c_k|^2) times maximum row sum:
(17.14) Δ(M)<=(max_(k<=N/M)sum_(j<=N/M)|sum_(M<m<=2M,m<=N/j,m<=N/k) f(mj)conj(f(mk))|)^(1/2).
(17.15) S_4<<N^(1/2)(log N)^2 max_(U<=M<=N/V)max_(k<=N/M)(sum_(j<=N/M)|sum_(M<m<=2M,m<=N/j,m<=N/k) f(mj)conj(f(mk))|)^(1/2).
- (17.8) improves when UV smaller; (17.15) improves when U,V larger; balance. [p. 73] Only b_m=b(m), c_k=µ(k) required, so general bilinear bound may be inferior. Corollary G.4 gives (17.14) directly. By Theorem G.1 no loss in (17.10)->(17.12) for arbitrary coefficients; matrix in (17.12) Hermitian, normal, norm spectral radius by Corollary G.11. Row-sum bound (17.13) can overestimate it.
(17.16) S_2=sum_(t<=U)+sum_(U<t<=UV)=S_2^(1)+S_2^(2).
- Treat first as Type I, second as Type II when long t causes short inner interval.

#### [p. 73] 17.1.1 Exercises (statements, proofs not supplied)
1. (Linnik 1961) (a) Show |ζ(s)-1|<1 for σ>=2. (b) Show for σ>=2 log ζ(s)=sum_(k=2..inf)((-1)^(k-1)/k)(ζ(s)-1)^k as printed. [note: k starts at 2 rather than 1, inconsistent with (d).] (c) For positive integer k, d'_k(n)=card{(n_1,...,n_k): n_1...n_k=n,n_i>1}; show (ζ(s)-1)^k=sum_(n>=2)d'_k(n)n^(-s) for σ>1.
[p. 74] (d) Deduce log ζ(s)=sum_(n>=2)(sum_(k>=1)((-1)^(k-1)/k)d'_k(n))n^(-s) for σ>2. (e) Λ(n)/log n=sum_(k>=1)((-1)^(k-1)/k)d'_k(n) for n>1. (f) d'_k(n)=0 if n<2^k. (g) If K>=log n/log 2 then Λ(n)/log n=sum_(k=1..K)((-1)^(k-1)/k)d'_k(n).
2. (a) Show Λ(n)=sum_(d,k,dk|n)Λ(d)µ(k). (b) Split into sum_(dk|n,d<=U)+sum_(dk|n,k<=V)-sum_(dk|n,d<=U,k<=V)+sum_(dk|n,d>U,k>V), each summand Λ(d)µ(k), called C_1+C_2+C_3+C_4. (c) Show C_i=c_i of (17.5), i=1,2,3,4. [note: printed ordering of C_2,C_3 reversed relative to c_2,c_3.]
3. Suppose Δ'(M)=Δ'(M,N,V,f) defined for arbitrary complex coefficients by
(17.17) |sum_(M<m<=2M)b_m sum_(V<k<=N/m)c_k f(mk)|<=Δ'(M)(sum_(M<m<=2M)|b_m|^2)^(1/2)(sum_(V<k<=N/M)|c_k|^2)^(1/2).
[p. 75] (a) Show
(17.18) S_4<<N^(1/2)(log N)^2 max_(U<=M<=N/V)Δ'(M).
(b) Deduce
(17.19) Δ'(M)<<(max_(V<k<=N/M)sum_(V<j<=N/M)|sum_(M<m<=2M,m<=N/j,m<=N/k) f(mj)conj(f(mk))|)^(1/2).
(c) Conclude
(17.20) S_4<<N^(1/2)(log N)^2 max_(U<=M<=N/V)max_(V<k<=N/M)(sum_(V<j<=N/M)|sum_(M<=m<=2M,m<=N/j,m<=N/k) f(mj)conj(f(mk))|)^(1/2).
4. With S_2=(17.7), split as (17.16); show
(17.21) S_2^(2)<<N^(1/2)(log N)^2 max_(V<=M<=UV)Δ(M).
5. If Δ(M) best constant in (17.10) and |f(n)|>=1 for all n, show Δ(M)>>max(M^(1/2),(N/M)^(1/2)) by Appendix G or otherwise. Thus method as constituted cannot bound unimodular sums better than N^(3/4); (17.11) trivial when M as small as (log N)^4 or as large as N/(log N)^4; U,V must be moderately large.
6. (Heath-Brown 1982) (a) For s!=1, ζ(s)!=0 show -ζ'/ζ(s)=sum_(k=1..K)(-1)^k binom(K,k)ζ(s)^(k-1)ζ'(s)M^k-(ζ'/ζ)(s)(1-ζ(s)M)^K. [p. 76] Holds for any complex M, take M(s)=sum_(n<=Y)µ(n)n^(-s), b(n)=sum_(d|n,d<=Y)µ(d) for n>Y, 0 for n<=Y. Then sum_(n>=1)b(n)n^(-s)=ζ(s)M(s)-1, σ>1. Show Λ(n)=sum_(k=1..K)(-1)^(k-1)binom(K,k)a_k(n)+s(n) for all n, a_k(n)=sum_(r_1...r_(2k)=n, i>k => r_i<=Y)µ(r_(k+1))...µ(r_(2k))log r_1, s(n)=(-1)^K sum_(d_0...d_K=n)Λ(d_0)b(d_1)...b(d_K). Note s(n)=0 if n<=Y^K; only Type I sums in this range.
7. (Montgomery & Vaughan 1981) With G=(17.3), from
(17.22) 1/ζ(s)=2G(s)-G(s)^2 ζ(s)+(1/ζ(s)-G(s))(1-ζ(s)G(s))
or otherwise show µ(n)=a_0(n)+a_1(n)+a_2(n). [p. 77] a_0(n)=2µ(n) for n<=V, 0 otherwise; a_1(n)=-sum_(dem=n,d<=V,e<=V)µ(d)µ(e); a_2(n)=-sum_(dk=n,d>V,k>V)µ(d)sum_(e|k,e<=V)µ(e).
8. For 1<=V<=N show sum_(n=1..N)µ(n)f(n)=T_0+T_1+T_2, T_0=2sum_(n<=V)µ(n)f(n), T_1=-sum_(m<=V^2)b_m sum_(n<=N/m)f(mn),
(17.23) b_m=sum_(de=m,d,e<=V)µ(d)µ(e),
T_2=-sum_(V<m<=N/V)sum_(V<k<=N/m)µ(m)c_k f(mk),
(17.24) c_k=sum_(d|k,d<=V)µ(d).
9. Show
(17.25) T_0<<sum_(n<=V)|f(n)|,
(17.26) T_1<<sum_(m<=V^2)d(m)|sum_(k<=N/m)f(mk)|,
[p. 78]
(17.27) T_2<<N^(1/2)(log N)^(5/2)max_(V<=M<=N/V)max_(j<=N/M)(sum_(k<=N/M)|sum_(M<m<=2M,m<=N/k,m<=N/j)f(mj)conj(f(mk))|)^(1/2).
10. Λ_2(n)=Λ(n)log n+sum_(bc=n)Λ(b)Λ(c) (Theorem 8.3). (a) Show ζ''/ζ(s)=(ζ'/ζ)'(s)+(ζ'/ζ(s))^2. (b) ζ''/ζ(s)=sum_(n>=1)Λ_2(n)n^(-s) for σ>1. (c) With G=(17.3), put H(s)=sum_(n<=U)Λ_2(n) as printed. Observe ζ''/ζ(s)=H(s)-ζ(s)G(s)H(s)+ζ''(s)G(s)+(ζ''/ζ(s)-H(s))(1-ζ(s)G(s)). [note: H(s) lacks n^(-s) in printed definition.] (d) Define a_i(n) so Λ_2(n)=a_1(n)+a_2(n)+a_3(n)+a_4(n).

### [p. 78] 17.2 An exponential sum formed with primes

(17.28) S(α)=sum_(n=1..N)Λ(n)e(nα).

#### [p. 79] Theorem 17.1
- (16.4) implies
(17.30) sum_(0<t<=T)max_(w>=1)|sum_(w<=r<=N/t)e(rtα)|<<sum_(0<t<=T)min(N/t,1/||tα||).
- Write t=hq+r, 0<=h<=T/q, 1<=r<=q, δ=α-a/q. For h=0, 1<=r<=q/2, |δ|<=1/q^2 gives | ||rα||-||ra/q|| |<=1/(2q); ||ra/q||>=1/q. Thus ||rα||≍||ra/q||; sum_(1<=r<=q/2)1/||rα||<<sum_(1<=r<=q/2)1/||ra/q||<<sum_(1<=r<=q/2)q/r<<q log 2q.
- Other terms hq+r>>(h+1)q, so estimate
(17.31) sum_(0<=h<=T/q)sum_(r=1..q)min(N/((h+1)q),1/||hqα+ra/q+rδ||).
- For fixed h, q points within 1/q of equally spaced hqα+ra/q; if ||hqα+ra/q+rδ||<1/q then ||hqα+ra/q||<2/q, at most 4 r. Other norms comparable (after rearrangement) to ||r/q||, 0<r<q. Thus (17.31)<<sum_(0<=h<=T/q)(N/((h+1)q)+q log 2q)<<(N/q)log(2T/q)+T log 2q+q log 2q.
(17.32) sum_(0<t<=T)min(N/t,1/||tα||)<<(N/q+T+q)log 2Tq.
- S_2<<(N/q+UV+q)(log 2qUV)^2 by (17.8); S_3<<(N/q+V+q)(log 2qVN)^2 by (17.9).
- [p. 80] (17.15),(16.4) give S_4<<N^(1/2)(log N)^2 max_(U<=M<=N/V)max_(k<=N/M)(sum_(j<=N/M)min(M,1/||(j-k)α||))^(1/2). Sum over j<<M+sum_(0<j<=N/M)min(M,1/||jα||)<=M+sum_(0<j<=N/M)min(N/j,1/||jα||).
- (17.32) => S_4<<(N q^(-1/2)+N U^(-1/2)+N V^(-1/2)+N^(1/2)q^(1/2))(log 2qN)^(5/2).
- U=V=N^(2/5), combine S_i, S_1<<U, so S(α)<<(Nq^(-1/2)+N^(4/5)+N^(1/2)q^(1/2))(log 2qN)^(5/2). Assume q<=N else weaker than trivial S(α)<<N, giving (17.29).

#### [p. 80] 17.2.1 Exercises (statements, proofs not supplied)
1. If |α-a/q|<=1/q^2, (a,q)=1, show
(17.33) sum_(n<=N)µ(n)e(nα)<<(N q^(-1/2)+N^(4/5+ε)+N^(1/2)q^(1/2))(log N)^3.
2. q positive integer, c any integer; show e(c/q)=sum_(d|q,d|c)(1/φ(q/d))sum_(χ mod q/d)τ(conj χ)χ(c/d).
3. M(x;χ,δ)=sum_(n<=x)χ(n)µ(n)e(nδ), χ Dirichlet character, x real, δ in T, A,B positive real. If α=a/q+δ, (a,q)=1, show sum_(n<=x)µ(n)e(nα)=sum_(d|q)(µ(d)/φ(q/d))sum_(χ mod q/d)τ(conj χ)χ(a)M(x/d;χχ_0(d),δ). [note: printed last argument δ, not dδ.] χ_0(d) principal mod d.
[p. 81] 4. If χ mod q, q<=(log x)^A, show M(x;χ,δ)<<(1+x||δ||)x(log x)^(-B).
5. (Davenport 1937a,b) If |α-a/q|<=1/q^2, (a,q)=1, q<=(log x)^A, show
(17.34) sum_(n<=x)µ(n)e(nα)<<x(log x)^(-B).
Combine Exercise 1 to obtain uniformity in α.
6. (Bateman & Chowla 1963) (a) λ(n)=(-1)^Ω(n), Ω(n)=sum_(p^a||n)a. Show sum_(d^2|n)µ(n/d^2)=λ(n) for positive n. (b) For all x>=1, α real, deduce sum_(n<=x)λ(n)e(nα)=sum_(d<=sqrt(x))sum_(m<=x/d^2)µ(m)e(d^2mα). (c) Conclude sum_(n<=x)λ(n)e(nα)<<x(log x)^(-B) uniformly in α.
(d) Let
(17.35) f(α)=sum_(n>=1)(µ(n)/n)e(nα), g(α)=sum_(n>=1)λ(n)e(nα).
Show uniform convergence and continuous functions on T. [note: g printed without denominator n, incompatible with convergence and (f),(i).]
(e) For all positive integers q show
(17.36) sum_(a=1..q)f(a/q)=0, sum_(a=1..q)g(a/q)=0.
[p. 82] (f) Exercise 9.2.1.1(a) or otherwise: if (a,q)= [note: RHS of condition missing in source], show sum_(n>=1,(n,q)=1)(λ(n)/n)e(an/q)=(1/φ(q))sum_(χ!=χ_0)conj(χ(a))τ(χ)L(2,(conj χ)^2)/L(1,conj χ).
(g) For even primitive χ mod q, q>1, show L(2,χ)=(-π^2/(q^2 τ(conj χ)))sum_(a=1..q-1)conj(χ(a))a(q-a).
(h) Re g(1/5)=π^2/(10 log((1+sqrt(5))/2))=2.05098958....
(i) For distinct primes p_1,p_2, (a,p_1p_2)=1, show g(a/(p_1p_2))=-g(a/p_2)/p_1-g(a/p_1)/p_2+sum_(n>=1,(n,p_1p_2)=1)(λ(n)/n)e(an/(p_1p_2)).
(j) Show Re g(1/10)=0.
- If F(n)=sum_(d|n)f(d) for all n, sawtooth s defined by (E.13) and Lemma D.1 formally give
(17.37) sum_(d>=1)(f(d)/d)s(dα)=-sum_(d>=1)(f(d)/d)sum_(m>=1)sin(2πmdα)/(πm)
(17.38) =-sum_(n>=1)(F(n)/(πn))sin(2πnα).
- Rearrangement by md=n not justified; exercises treat f(d)=µ(d).
[p. 83] 7. Let
(17.39) S_D(α)=sum_(d<=D)(µ(d)/d)s(dα).
(a) N>D, E_K as in Lemma D.1. Show S_D(α)=-(1/π)sin 2πα+T_1(α)+T_2(α), T_1=(1/π)sum_(D<d<=N)(µ(d)/d)sum_(n<=N/d)sin(2πndα)/(πn), T_2=sum_(d<=D)(µ(d)/d)E_(N/d)(α). (b) Show T_1=sum_(n<=N/D)(1/n)sum_(D<d<=N/n)(µ(d)/d)sin 2πndα. [note: π factors in (a),(b) disagree; E_(N/d) argument printed α rather than dα.]
[p. 84] (c) Use (17.34) to show T_1<<(log D)^(-B)(log(N/D))^2. (d) Explain E_K(0)=0. (e) If (a,q)=1, q<=D, show T_2(a/q)<<DN^(-1)log 2q. (f) Take N=D(log D)^A, deduce for α=a/q, (a,q)=1,q<=D,
(17.40) S_D(α)=-(1/π)sin 2πα+O((log D)^(-B)).
8. (a) Show S_D piecewise linear of slope M(D)=sum_(d<=D)µ(d) and jumps at Farey fractions of order D. (b) Write x sum_(n<=x,(n,q)=1)µ(n)/n=sum_(n<=x,(n,q)=1)µ(n)floor(x/n)+sum_(n<=x,(n,q)=1)µ(n){x/n}=Σ_1+Σ_2. Show Σ_1 counts integers <=x composed entirely of primes dividing q, so |Σ_1|<=x. (c) Explain |Σ_2|<=x. (d) Deduce |sum_(n<=x,(n,q)=1)µ(n)/n|<=2 uniformly in x,q. (e) Jump at Farey fraction a/q is -sum_(d<=D,q|d)µ(d)/d. (f) Modulus <=2/q.
[p. 85] (g) Let R be integers composed entirely of primes dividing q. Show sum_(d|n,d in R)µ(n/d)=µ(n) if (n,q)=1, 0 otherwise. (h) Deduce sum_(n<=x,(n,q)=1)µ(n)/n=sum_(d<=x,d in R)(1/d)sum_(m<=x/d)µ(m)/m. (i) Adapt §7.1: if q<=x^2, number of members of R <=x is <<x^ε. (j) Deduce for q<=x, sum_(n<=x,(n,q)=1)µ(n)/n<<exp(-c sqrt(log x)). (k) (Davenport 1937a,b) Conclude (17.40) uniformly in α.
9. d_α multiplicative, d_α(p^k)=binom(-α,k)(-1)^k, f:N->C with sum_n|f(n)|<inf. (a) Prove 0<=d_(1/2)(n)<=1 and 0<=|d_(-1/2)(n)|<=1. (b) Prove sum_(m|n)d_(1/2)(m)d_(-1/2)(n/m)=1 for n=1, 0 for n>1. (c) u,v real >=1, w=min(u,v); formal identity ζ^(1/2)=F-(1/2)F^2G+(1/2)Gζ-(ζ^(1/2)-F)((1/2)ζ^(1/2)G+(1/2)FG-1). Prove sum_n d_(1/2)(n)f(n)=S_1-(1/2)S_2+(1/2)S_3-S_4, S_1=sum_(n<=u)d_(1/2)(n)f(n);
[p. 86] S_2=sum_(l<=u,m<=u,n<=v)d_(1/2)(l)d_(1/2)(m)d_(-1/2)(n)f(lmn), S_3=sum_(m<=v)sum_n d_(-1/2)(m)f(mn), S_4=sum_(m>u,n>w)d_(1/2)(m)b(n)f(mn); b(1)=1 and for n>1, b(n)=sum_(m|n,m<=v)(1/2)d_(-1/2)(m)d_(1/2)(n/m)+sum_(m|n,m<=v,n/m<=u)(1/2)d_(-1/2)(m)d_(1/2)(n/m).
(d) For α real, a in Z,q in N,(a,q)=1, |α-a/q|<=q^(-2), prove sum_(n<=x)d_(1/2)(n)e(αn)<<(xq^(-1/2)+x^(6/7)+x^(1/2)q^(1/2))(log x)^3.

### [p. 86] 17.3 Further applications

- Work on N<n<=2N before summing dyadic estimates: parameters may not suit small n (e.g. Exercise 3). For Type II S=sum_(M<m<=4M,K<k<=4K,N<mk<=2N)b_m c_k f(mk), correlation over m may be smaller when 0<|j-k|=o(K). Partition (K,4K] into R equal subintervals K_r.
- [p. 87] |S|^2<=R sum_(r=1..R)|S_r|^2 (Cauchy), S_r=sum_(M<m<=4M,k in K_r,N<mk<=2N)b_m c_k f(mk).
- |S_r|^2<=(sum_(M<m<=4M)|b_m|^2)(sum_(M<m<=4M)|sum_(k in K_r,N<mk<=2N)c_k f(mk)|^2). Expand second =sum_(j,k in K_r)c_j conj(c_k)sum_(M<m<=4M,N<mj<=2N,N<mk<=2N)f(mj)conj(f(mk)).
- AM-GM |c_j c_k|<=(|c_j|^2+|c_k|^2)/2 gives <=sum_(k in K_r)|c_k|^2 sum_(j in K_r)|sum_(M<m<=4M,N<mj<=2N,N<=mk<=2N)f(mj)conj(f(mk))| (lower bound N<=mk printed here).
- Hence |S|^2<=Δ^2(sum_(M<m<=4M)|b_m|^2)(sum_(K<k<=4K)|c_k|^2) for arbitrary coefficients, where
(17.41) Δ^2=R max_(1<=r<=R)max_(k in K_r)sum_(j in K_r)|sum_(M<m<=4M,N<mj<=2N,N<=mk<=2N)f(mj)conj(f(mk))|.
- For R=1 old treatment. If usual correlation order X for j,k independently in (K,4K], K/R possible j gives order KX after factor R. Better if same K_r reduces correlation. [p. 88] Diagonal j=k contributes ≍RM if |f|≍1, so R>1 worse if diagonal already dominates. Improvement if sum_(j!=k)|sum_m ...| large compared with M, and inner bound better for 0<|j-k|=o(K).

#### [p. 88] Unnumbered conjecture
- Count of n<=x with n^2+1 prime conjectured ~C li(x), x->inf, where
(17.42) C=(1/2)prod_(p>2)(1-((-1|p)/(p-1))).

#### [p. 89] Lemma 17.3
- Assume c<0 by conjugation; f(x)=cx^α, f''(x)=cα(α-1)x^(α-2)≍-cM^(α-2) on [M,M']; apply Theorem 16.7.

#### [p. 88] Theorem 17.2
- Quantitative PNT and partial summation: α sum_(p<=x^a)p^(α-1)=α int_2^(x^a) u^(α-1)/log u du+O(x exp(-c sqrt(log x))). v=u^α gives text's claim main term =α li(x)+O(1). [note: O(1) from change of variable for integral only; PNT error remains for prime sum.] Hence π_a(x)~x/(a log x). Cramér model predicts sum_(1<n<=x)1/log floor(n^a)=sum_(1<n<=x)1/(a log n)+O(sum_(1<n<=x)1/(n^a(log n)^2))=α li(x)+O(1).
- [p. 89] If n<=x and floor(n^a)=p then p<=n^a<=x^a. Conversely p<=x^a and floor(n^a)=p => n^a<p+1<=x^a+1<x^a+x^(a-1)=x^a(1+1/x)<x^a(1+1/x)^a=(x+1)^a; n<x+1. Counting p<=x^a thus overcounts by at most 1.
- floor(n^a)=p iff p^α<=n<(p+1)^α iff floor(-p^α)-floor(-(p+1)^α)=1 (else 0). Thus π_a(x)=sum_(p<=x^a)(floor(-p^α)-floor(-(p+1)^α))+O(1).
- Without floors, sum_(p<=x^a)((p+1)^α-p^α)=sum_(p<=x^a)αp^(α-1)+O(sum_(p<=x^a)p^(α-2)); error O(log log x) uniformly in a since α<1.
- [p. 90] Suffices for 1<a<12/11:
(17.43) sum_(p<=x^a)({-p^α}-{-(p+1)^α})<<x^((11a+14)/26)log x.
- Text says s(x)={x} if x noninteger, 0 otherwise, and Lemma D.1 yields s(x)=-sum_(h=1..H)sin(2πhx)/(πk)+O(min(1,1/(H||x||))) (printed denominator πk). Claims same formula for {x} since differ only at integers. [note: sawtooth off integers is {x}-1/2, not {x}; constant cancels in difference in (17.44).]
- Theorem E.6: g_H(x)=sum_(h=-H..H) ghat_H(h)e(hx), min(1,1/(H||x||))<<g_H(x), ghat_H(h)<<(1/H)log(3H/(|h|+1)).
- N<N'<=2N:
(17.44) sum_(N<n<=N')Λ(n)({-(n+1)^α}-{-n^α})=sum_(N<n<=N')Λ(n)sum_(0<|h|<=H)(e(-h(n+1)^α)-e(-hn^α))/(2πih)+O(sum_(N<n<=N')Λ(n)(min(1,1/(H||(n+1)^α||))+min(1,1/(H||n^α||)))).
- Error <<(log N)sum_(N<n<=N'+1)g_H(n^α)
(17.45) =(log N)sum_(h=-H..H)ghat_H(h)sum_(N<n<=N'+1)e(hn^α).
- h!=0: sum_(N<n<=N')e(hn^α)<<N^(α/2)|h|^(1/2)+N^(1-α/2)|h|^(-1/2) (Lemma 17.3).
- [p. 91] h=0 no cancellation. (17.45)<<N(log N)log(3H)/H+((log N)/H)sum_(h=1..H)(N^(α/2)h^(1/2)+N^(1-α/2)h^(-1/2))log(3H/h).
(17.46) <<(log N)(N H^(-1)log 3H+N^(α/2)H^(1/2)+N^(1-α/2)H^(-1/2)).
- For N near x^a need H somewhat larger than x^(a-1). Main term: text gives (e(-h(n+1)^α)-e(n^α))/(2πih)=-e(-hn^α)int_0^((n+1)^α-n^α)e(-hβ)dβ. [note: e(n^α) printed instead of e(-hn^α) in numerator.] Thus (17.44) main term=-sum_(0<|h|<=H)sum_(N<n<=N')Λ(n)e(-hn^α)int_0^((n+1)^α-n^α)e(-hβ)dβ.
- δ(ν)=(ν+1)^α-ν^α called increasing; text equates β<=δ(n) with n>δ^(-1)(β). [note: δ decreasing for α<1, direction and integration upper bound in next display inconsistent.] Interchange to obtain -sum_(0<|h|<=H)int_0^((2N+1)^α-(2N)^α)e(-hβ)sum_(N<n<=N',n>δ^(-1)(β))Λ(n)e(-hn^α)dβ as printed. Triangle inequality, length <<N^(α-1), h,-h same contribution:
(17.47) <<N^(α-1)sum_(0<|h|<=H)max_(N<=N_1<=N_2<=2N)|sum_(N_1<n<=N_2)Λ(n)e(-hn^α)|.
- [p. 92] Vaughan decomposition with U=V=floor(N^(1/3)); S_1=0.
(17.48) S_2=sum_(t<=U^2)a(t)sum_(N/t<r<=N'/t)e(h(rt)^α)=S_2^(1)+S_2^(2) (split t<=U and U<t<=U^2; source uses << at intermediate split).
- Lemma 17.3 => S_2^(1)<<sum_(t<=U)(log 2t)((ht^α)^(1/2)(N/t)^(α/2)+(ht^α)^(-1/2)(N/t)^(1-α/2))=sum_(t<=U)(h^(1/2)N^(α/2)+h^(-1/2)N^(1-α/2)t^(-1))log 2t<<h^(1/2)N^(α/2)U log N+h^(-1/2)N^(1-α/2)(log N)^2.
- Sum over h with N^(α-1) gives <<(H^(3/2)N^(3α/2-2/3)+H^(1/2)N^(α/2))(log N)^2. If α>=2/3 second <= first:
(17.49) N^(α-1)sum_(0<h<=H)|S_2^(1)(h)|<<H^(3/2)N^(3α/2-2/3)(log N)^2.
- S_3=sum_(k<=U)µ(k)sum_(N/k<m<=N'/k)e(h(km)^α)log m. By (17.9) <<(log N)sum_(k<=U)max_(w>=1)|sum_(N/k<m<=N'/k,m>w)e(h(km)^α)|. By Lemma 17.3 <<(log N)sum_(k<=U)(h^(1/2)N^(α/2)+h^(-1/2)N^(1-α/2)k^(-1))<<(h^(1/2)N^(α/2+1/3)+h^(-1/2)N^(1-α/2))(log N)^2.
[p. 93]
(17.50) N^(α-1)sum_(0<h<=H)|S_3(h)|<<(H^(3/2)N^(3α/2-2/3)+H^(1/2)N^(α/2))(log N)^2.
- For α>=2/3 the second is majorized by first; source writes
(17.51) <<H^(3/2)N^(3α/2)(log N)^2.
[note: drops -2/3 in exponent, looser than (17.50).]
- Type II: (17.41) gives
(17.52) |sum_(M<m<=4M,K<k<=4K,N_1<mk<=N_2)b_m c_k e(h(mk)^α)|^2<=Δ^2(sum_(M<m<=4M)|b_m|^2)(sum_(K<k<=4K)|c_k|^2),
(17.53) Δ^2=R max_(1<=r<=R)max_(k in K_r)sum_(j in K_r)|sum_(M<m<=4M,N_1<mj<=N_2,N_1<mk<=N_2)e(h(j^α-k^α)m^α)|.
- Empty if MK>2N or 16MK<N, so assume MK≍N. Diagonal j=k correlation <<M. Otherwise Lemma 17.3: <<h^(1/2)|j^α-k^α|^(1/2)M^(α/2)+h^(-1/2)|j^α-k^α|^(-1/2)M^(1-α/2). Since |j^α-k^α|≍K^(α-1)|j-k|, bound <<h^(1/2)K^((α-1)/2)|j-k|^(1/2)M^(α/2)+h^(-1/2)K^((1-α)/2)|j-k|^(-1/2)M^(1-α/2).
- Sum over j in K_r <<M+h^(1/2)K^((α-1)/2)(K/R)^(3/2)M^(α/2)+K^((1-α)/2)(K/(hR))^(1/2)M^(1-α/2)<<M+h^(1/2)N^(α/2)KR^(-3/2)+h^(-1/2)N R^(-1/2) as printed.
- [p. 94] Text then uses Δ^2<<RM+h^(1/2)N^(α/2)KR^(-1/2)+h^(-1/2)N^(1-α/2)R^(1/2). [note: last exponent of N differs from preceding line; latter displayed bound has correct scale from uncombined factors.]
- Choose R=floor(h^(1/3)N^(α/3)M^(-2/3)K^(2/3)) to balance RM and second term. Δ<<h^(1/6)N^((1+α)/6)K^(1/6)+h^(-1/6)N^(1/2-α/4)h^(1/12)N^(α/12)M^(-1/6)K^(1/6) as printed. [note: printed h exponents in second term inconsistent with substituting R or following simplification.] Since M^(-1/6)≍K^(1/6)N^(-1/6), text simplifies to <<h^(1/6)N^((1+α)/6)K^(1/6)+h^(-1/6)N^(1/3-α/6)K^(1/3).
- If α>=3/4, K<<N^(1/2), second dominated by first; if K>N^(1/2), interchange M,K as MK≍N. For N^(1/3)<<K<<N^(1/2), Δ<<h^(1/6)N^(1/4+α/6).
- (17.11) => S_4(h)<<H^(1/6)N^(3/4+α/6)(log N)^2. Thus N^(α-1)sum_(0<h<=H)|S_4(h)|<<H^(7/6)N^(7α/6-1/4)(log N)^2. Same for S_2^(2) since |a(t)|<=log t in (17.48).
- Combine (17.49),(17.50): (17.47)<<(H^(7/6)N^(7α/6-1/4)+H^(3/2)N^(3α/2-2/3))(log N)^2.
- Balance first with N/H by H=floor(N^(15/26-7α/13)); N/H~N^(11/26+7α/13). Other terms smaller for 11/12<α<1. Hence sum_(N<n<=N')Λ(n)({-(n+1)^α}-{-n^α})<<N^((11+14α)/26)(log N)^2. Partial summation yields (17.43), completing proof.

#### [p. 95] 17.3.1 Exercises (statements, proofs not supplied)
1. (a) §13.2: RH implies M(x)<<_ε x^(1/2+ε); use those methods to show under RH sum_(n<=x)µ(n)n^(-it)<<_ε x^(1/2+ε)τ^ε. (b) Integration by parts: if RH and σ>1/2, ε>0 fixed, sum_(d>y)µ(d)/y^s<<y^(1/2-σ+ε)τ^ε. [note: printed denominator y^s instead of d^s.]
2. (a) Show sum_(d^2|n)µ(d)=1 for positive squarefree n, 0 otherwise. (b) Q(x) squarefree count <=x; Q(x)=sum_(d,m,d^2m<=x)µ(d). Choose 1<y<sqrt(x), split d<=y and y<d into Σ_1+Σ_2. (c) Show Σ_1=x sum_(d<=y)µ(d)/d^2-(1/2)M(y)-S(x,y), where
(17.54) S(x,y)=sum_(d<=y)µ(d)B_1({x/d^2}).
B_1(z)=z-1/2, coincides with sawtooth except at integers. (d) For c>1 explain Σ_2=(1/(2πi))int_(c-i inf)^(c+i inf) ζ(s)(sum_(d>y)µ(d)/d^(2s)) x^s/s ds.
[p. 96] (e) C rectilinear contour vertices 1+1/log x-i inf, 1+1/log x-ix, 1/2+ε-ix, 1/2+ε+ix, 1+1/log x+ix, 1+1/log x+i inf. Explain Σ_2=x sum_(d>y)µ(d)/d^2+(1/(2πi))int_C ζ(s)(sum_(d>y)µ(d)/d^(2s))x^s/s ds, both formulas unconditional. (f) Under RH, Exercise 1(b), RH=>LH: contour term <<_ε x^(1/2+ε)y^(-1/2). (g) Under RH Q(x)=6x/π^2+O(y^(1/2+ε))+O(x^(1/2+ε)y^(-1/2))+O(S(x,y)); y^(1/2+ε)<=x^(1/4+ε)<=x^(1/2+ε)y^(-1/2), so first error dominated. Trivial S(x,y)<<y; y=x^(1/3) gives error <<x^(1/3+ε) (already Exercise 13.3.1.16). Seek nontrivial bound for y slightly larger via Exercises 17.1.1(7),(8), (17.41) and van der Corput.
3. For M<=M_1<M_2<=4M show via §16.2 sum_(M_1<m<=M_2)e(V/m^2)<<V^(1/2)M+V^(-1/2)M^2. [note: printed first term has M rather than M^(-1) as used in Exercise 4(c).]
4. (a) By Exercise 17.1.1(8), N,V positive, N>V^2, show T=sum_(N<n<=2N)µ(n)e(W/n^2)=T_1+T_2, T_1=-sum_(m<=V^2)b_m sum_(N/m<k<=2N/m)e(Wm^(-2)k^(-2)), T_2=-sum_(m>V,k>V,N<mk<=2N)µ(m)c_k e(Wm^(-2)k^(-2)), b_m,c_k from (17.23),(17.24).
[p. 97] (b) For K<j<k<=4K show W(1/j^2-1/k^2)≍W|j-k|/K^3. (c) For M<M_1<M_2<=4M deduce sum_(M_1<m<=M_2)e(W(1/(jm)^2-1/(km)^2))<<W^(1/2)K^(-3/2)M^(-1)|j-k|^(1/2)+W^(-1/2)K^(3/2)M^2|j-k|^(-1/2). (d) For k in K_r deduce sum_(j in K_r)|sum_(M_1<m<=M_2)e(W(1/(jm)^2-1/(km)^2))|<<M+W^(1/2)R^(-3/2)M^(-1)+W^(-1/2)K^2 M^2 R^(-1/2).
(e) Δ from (17.41); W>=M^4. Take R=floor(W^(1/3)/M^(4/3)), show for Δ=Δ(W,M,K)=W^(1/6)M^(-1/6)+W^(-1/6)M^(2/3)K, |sum_(M<m<=4M,K<k<=4K,N<mk<=2N)b_m c_k e(W/(mk)^2)|<<Δ(sum_(M<m<=4M)|b_m|^2)^(1/2)(sum_(K<k<=4K)|c_k|^2) (displayed exponent M^(2/3) retained). (f) If K>M, show Δ(W,M,K)>Δ(W,K,M); then reverse M,K in application. (g) By setting variables zero, W>=M^4, M<M'<=4M, K<K'<=4K, show same bound with blocks (M,M'],(K,K'] and coefficient sums restricted to them. (h) m<=2N/V in T_2; M from N^(1/2) to N/V gives blocks (M,4M] covering N^(1/2)<=m<=2N/V. If V>=N/W^(1/4), then W>=M^4 for these M.
[p. 98] (i) Dyadic blocks: if V>=NW^(-1/4), show |sum_(m>V,k>V,N<mk<=2N)b_m c_k e(Wm^(-2)k^(-2))|<<(N^(-1/12)W^(1/6)+N^(5/6)W^(-1/6))(sum_(m,k,N/2<mk<=4N)|b_m c_k|^2). [note: final sum printed without square root.] (j) Take V=NW^(-1/4); T_2<<(W^(1/6)N^(5/12)+W^(-1/6)N^(4/3))(log 2N)^2. (k) Split T_1=sum_(m<=V)+sum_(V<m<=V^2)=T_1^(1)+T_1^(2). If N<=W^(3/8), V^2<=N/V; Type II gives T_1^(2)<<(W^(1/6)N^(5/12)+W^(-1/6)N^(4/3))(log 2N)^2. (l) Use Exercise 3: T_1^(1)<<sum_(m<=V)d(m)(W^(1/2)N^(-1)+N^2W^(-1/2)M^(-1)) (capital M printed); show <<W^(1/2)N^(-1)V log 2V+N^2W^(-1/2)(log 2V)^2; for W^(1/5)<=N<=W^(3/8), <<N^(5/12)W^(1/6)log 2N. (m) Conclude for W^(1/5)<=N<=W^(3/8), T<<(N^(5/12)W^(1/6)+N^(4/3)W^(-1/6))(log 2N)^2.
5. (a) Lemma D.1 or otherwise: B_1({α})=-sum_(0<|h|<=H)e(hα)/(2πih)+O(min(1,1/(H||α||))).
[p. 99] (b) Deduce S=sum_(N<n<=2N)µ(n)B_1({Xn^(-2)})=M+O(R), M=-sum_(0<|h|<=H)(1/(2πih))sum_(N<n<=2N)µ(n)e(hXn^(-2)), R=sum_(N<n<=2N)min(1,1/(H||Xn^(-2)||)). (c) With g_H of Theorem E.6 explain R<<(N/H)log 2H+(1/H)sum_(h=1..H)log(3H/h)|sum_(N<n<=2N)e(hX/n^2)|. (d) Deduce R<<N H^(-1)log 2H+H^(1/2)X^(1/2)N^(-1)+H^(-1/2)X^(-1/2)N^2; M<<sum_(h=1..H)(1/h)|sum_(N<n<=2N)µ(n)e(hXn^(-2))|. (e) Assume (hX)^(1/5)<=N<=(hX)^(3/8) for 1<=h<=H; deduce M<<(N^(1/5)X^(1/6)H^(1/6)+N^(4/3)X^(-1/6))(log 2N)^2. [note: first power of N printed 1/5, unlike 5/12 in Exercise 4(m).] (f) Inescapable terms N^(1/5)X^(1/6)H^(1/6)(log 2N)^2 and N H^(-1)log 2H; text says apart from logarithms minimized by H=floor(N^(1/2)X^(-1/7)), possible bound S<<N^(1/2)X^(1/7)(log N)^2 and nothing better. [note: H balances with N^(5/12), not printed N^(1/5).] (g) Trivial S<<N; useful only N>=X^(2/7). (h) Y^(1/2)X^(1/7)>X^(1/2)Y^(-1/2) for Y>X^(5/14). (i) Show (hX)^(1/5)<=N<=(hX)^(3/8) for 1<=h<=N^(1/2)X^(-1/7), X^(2/7)<=N<=X^(5/14). (j) Show other term of M and other two terms of R smaller than N^(1/7)X^(1/7)(log N)^2 for X^(2/7)<=N<=X^(5/14). [note: printed N^(1/7) rather than N^(1/2) in (f).]
[p. 100] (k) Conclude RH => Q(x)=6x/π^2+O(x^(9/28+ε)).

[p. 100] Section boundary: Exercise 17.3.1(5k) above completes §17.3. Resume at §17.4 on the same PDF page; progress line counts only fully digested pages.

### [p. 100] 17.4 Digit sums of primes

- Binary expansion n=sum_i d_i2^i, d_i=0 or 1. s(n)=sum_i d_i. Since s(2n+1)=s(2n)+1, text states sum_(0<=n<=N)(-1)^s(n)<=1 for all N. Goal:
(17.55) sum_(p<=x)(-1)^s(p)=o(π(x)) as x->inf.

#### [p. 100] Lemma 17.4
- If M+1<=n<=M+N, 1<=w(n)=int_0^1 W(α)e(-nα)dα=int_(-1/N)^(1/N)W(α)e(-nα)dα<= (2/N)max_α|W(α)| as printed (bound in modulus); max bound optimal in order, sharper constants via Theorem E.5.
- f(x)=max(0,1-|x|), fhat(t)=(sin(πt)/(πt))^2. Choose integer K=M+N/2 if N even, K=M+(N+1)/2 if N odd. For g(x)=N max(0,1-N|x+α|)e(K(x+α)), ghat(t)=(sin(π(t-K)/N)/(π(t-K)/N))^2 e(tα).
- [p. 101] Poisson (Theorem D.3): sum_n g(n)=sum_k ghat(k), hence W(α)=(π^2/4)sum_(n=-inf..inf)(sin(π(n-K)/N)/(π(n-K)/N))^2 e(nα)=(π^2/4)N max(0,1-N||α||)e(Kα). These coefficients are the required weights.

#### [p. 101] Lemma 17.5
(17.56) P(z)=sum_(n=0..inf)(-1)^s(n)z^n=prod_(j=0..inf)(1-z^(2^j)) for |z|<1.
(17.57) T_J(θ)=sum_(0<=n<2^J)(-1)^s(n)e(nθ)=prod_(j=0..J-1)(1-e(2^j θ)).
- Trivial |T_J(θ)|<=2^J; put
(17.58) α=1-log 3/log 4=0.20752.
(17.59) max_θ|T_J(θ)|≍2^((1-α)J).
- 1-e(β)=-e(β/2)(e(β/2)-e(-β/2)) => |T_J(θ)|=prod_(j=0..J-1)|2 sin(π2^j θ)|. At θ=1/3 all factors sqrt(3), giving lower bound.
- [p. 102] Let f(θ)=sin^2(πθ)sin^3(2πθ)sin(4πθ). Show
(17.60) |f(θ)|<=27/64.
- Double angles give f(θ)=32 sin^6(πθ)(1-sin^2(πθ))(1-2sin^2(πθ)) as printed. Put p(u)=32u^3(1-u)^2(1-2u), p>=0 for 0<=u<=1/2, <=0 for 1/2<=u<=1. [note: f formula in text has one factor (1-u), whereas p has (1-u)^2.]
- p'(u)=-32u^2(u-1)(3u-1)(4u-3) as printed. p increasing on [0,1/3], decreasing on [1/3,3/4], increasing on [3/4,1]; max p(1/3)=128/729=0.1756, min p(3/4)=-27/64=-0.4219. Thus (17.60).
- Choose 2K=J-1 or J-2. |T_J(θ)|^3=prod_(j=0..J-1)|2sin(2^j πθ)|^3<<|2sin(πθ)|^2(prod_(k=1..2K-1)|2sin(2^k πθ)|^3)|2sin(2^(2K)πθ)|=prod_(k=0..K-1)|64f(4^k θ)|<=27^K<<3^(3J/2). Upper bound follows.
- Heuristic distribution of log|T_J|: factors with different periods expected nearly independent. Mean and second moment (Exercise 17.4.1(1)):
(17.61) int_0^1 log|1-e(θ)|dθ=0.
(17.62) int_0^1 (log|1-e(θ)|)^2 dθ=π^2/12.
(17.63) exp(-C sqrt(J))<=|T_J(θ)|<=exp(C sqrt(J)) expected for most θ if C large positive (heuristic, not asserted theorem).
[p. 103]
(17.64) int_0^1 |T_J(θ)|^2 dθ=2^J (Parseval).
- Thus ||T_J||_2=2^(J/2), larger than heuristic typical magnitude; expect ||T_J||_1 smaller than ||T_J||_2.

#### [p. 103] Lemma 17.6
- h has period 1/4 and is even by evenness of g; restrict to 0<=θ<=1/8. Signs of g at θ, θ+1/4, θ+1/2, θ+3/4 are >=0,>=0,<=0,<=0. Text gives
(17.65) h(θ)=(1/2)(2-sqrt(2))sin^2(πθ)cos(πθ)+(1/2)sin(πθ)cos^2(πθ)-(sqrt(2)/4)cos^3(πθ)=(1/2)(1+sqrt(2))cos(πθ)+(1/2)sin(πθ)+(1/2)(sqrt(2)-1)cos(3πθ)+(1/2)sin(3πθ).
[note: first expression evaluates negatively at θ=0, inconsistent with h>=0 and second expression.]
- h'(θ)=-(π/2)(1+sqrt(2))sin(πθ)+(π/2)cos(πθ)-(3π/2)(sqrt(2)-1)sin(3πθ)+(3π/2)cos(3πθ).
- h''(θ)=-(π^2/2)(1+sqrt(2))cos(πθ)-(π^2/2)sin(πθ)-(9π^2/2)(sqrt(2)-1)cos(3πθ)-(9π^2/2)sin(3πθ)<=0 on [0,1/8] (each term <=0).
- [p. 104] Substitution using half-angle values gives h'(1/8)=(π/4)(2-sqrt(2))sqrt(2-sqrt(2))+(π/4)(4-3sqrt(2))sqrt(2+sqrt(2))=0, since sqrt(2-sqrt(2))=(sqrt(2)-1)sqrt(2+sqrt(2)) and 4-3sqrt(2)=(1-sqrt(2))(2-sqrt(2)). Thus maximum at 1/8.
- By (17.65), h(1/8)=((3-sqrt(2))/2)sqrt((1+1/sqrt(2))/2)+(sqrt(2)/2)sqrt((1-1/sqrt(2))/2)=sqrt(2+sqrt(2)) as printed. [note: coefficients in displayed evaluation do not give asserted value; second expression in (17.65) gives the maximum.]

#### [p. 104] Lemma 17.7
(17.66) T_J(θ)=T_(J-j)(θ)T_j(2^(J-j)θ).
- Integrating statement over 0<=θ<=1/2^J gives
(17.67) int_0^1 |T_J(θ)|dθ<<2^((1/2-β)J).
- Put S_J(θ)=sum_(a=1..2^J)|T_J(θ+a/2^J)|. Take j=J-2 in (17.66): S_J=sum_(a=1..2^J)|T_2(θ+a/2^J)||T_(J-2)(4θ+a/2^(J-2))|.
- [p. 105] Second factor periodic in a with period 2^(J-2); sum over a modulo 2^(J-2) gives S_J=4sum_(a=1..2^(J-2))|T_(J-2)(4θ+a/2^(J-2))|h(θ+a/2^J) <=4sqrt(2+sqrt(2)) S_(J-2)(4θ) by Lemma 17.6.
- Iterate K=floor(J/2) times: S_J<=(4sqrt(2+sqrt(2)))^K S_(J-2K)(2^(2K)θ); S_0,S_1<<1 and 2(2+sqrt(2))^(1/4)=2^(3/2-β).
- From (17.66), Lemma 17.7 with J-j in place of J:
(17.68) sum_(c=1..2^(J-j))|T_J(θ+c/2^(J-j))|<<|T_j(2^(J-j)θ)|2^((3/2-β)(J-j)).

#### [p. 105] Lemma 17.8
- [p. 106] Choose q among integers 1<=q<=N minimizing ||qθ||. For 0<=n<=N order {nθ}; every consecutive gap >=||qθ||. At least δ_2 N points in I => (δ_2 N-1)||qθ||<=2δ_1, implying (17.69) since δ_2 N>=3.
- Split [1,N] into <=N/q+1 intervals of length <=q; θ=a/q+δ, |δ|<=3δ_1/(δ_2 qN). For n_0<=n<n_0+q, nθ=n_0θ+(n-n_0)a/q+(n-n_0)δ, |(n-n_0)δ|<=3δ_1/(δ_2 N)<=1/(4N) since δ_1<=δ_2/12.
- nθ in I implies (n-n_0)a/q in J=[ϕ-n_0θ-δ_1-1/(4N),ϕ-n_0θ+δ+1/(4N)] as printed. [note: δ instead of δ_1 in upper endpoint.] Points spaced 1/q, so count <=1+q(2δ_1+1/(2N))<=2δ_1 q+3/2 since q<=N. [note: spacing claim assumes reduced a/q; choose least minimizing q in case of ties, not specified by text.]
- Total <=(N/q+1)(2δ_1 q+3/2)=2δ_1 N+3N/(2q)+2δ_1 q+3/2. First and third sum <=4δ_1 N<=δ_2 N/3; last <=δ_2 N/2. Hence δ_2 N<=5δ_2 N/6+3N/(2q), yielding q<=9/δ_2.

#### [p. 107] Theorem 17.9
- N>=2, T(θ)=sum_(n<=N)f(n)e(nθ), f(n)=(-1)^s(n). Choose J with 2^(J-1)<N<=2^J. T truncates T_J; maximal partial sum inequalities (E.21),(E.23) give
(17.71) ||T||_inf<<N^(1-α)log N,
(17.72) ||T||_1<<N^(1/2-β)log N.
- Take f in Vaughan identity (17.6). Type I: sum_(n<=N,t|n)f(n)=(1/t)sum_(a=1..t)T(a/t).
(17.73) sum_(t<=U)sum_(r<=N/t)f(rt)<<U N^(1-α)log N by (17.71).
- Differencing (17.71) for N and w gives max_w |sum_(w<=n<=N)f(n)e(nθ)|<<N^(1-α)log N uniformly θ; hence sum_(d<=V)max_(w>=1)|sum_(w<=h<=N/d)f(dh)|<<V N^(1-α)log N.
(17.74) S_3<<V N^(1-α)(log N)^2 by (17.9).
- Split S_2=sum_(t<=U)+sum_(U<t<=UV)=S_I+S_II.
(17.75) S_I<<U N^(1-α)(log NUV)^2 by (17.73).
- [p. 108] For Type II, prove for all |b_m|<=1, |c_k|<=1, M<=K:
(17.76) sum_(M<m<=2M,K<k<=2K,mk<=N)b_m c_k f(mk)<<K^(1+ε)M^(1-β/(3-4β)+ε)+K^(1-1/(10-8β)+ε)M^(1+(1-2β)/(10-8β)+ε).
- In blocks with K≍N/M, second term largest at M≍K≍sqrt(N), of order N^(1-β/(10-8β)), β/(10-8β)=0.00598...>1/200. First largest for M small. U=V=N^(α(3-4β)/(3-3β)) gives NU^(-β/(3-4β))=UN^(1-α)=N^(1-αβ/(3-3β)); αβ/(3-3β)=0.0038104>1/263. Reverse m,k when M>K. For S_4, b_m=µ(m), c_k=(1/log N)sum_(d|k,d>V)Λ(d), or vice versa; set b_m=0 for m<=U, c_k=0 for k<=V. For S_II, b_m=b(m)/log N if m>=U, else 0; c_k=1 if k<=UV, else 0 (or reverse). [note: text uses b(m) for S_II although (17.7) uses a(t); range of a(t) relevant to long variable.] Absorb dyadic block count, logs and ε in saving margin.
- By Cauchy, LHS (17.76) <=M^(1/2)(sum_(M<m<=2M)|sum_(K<k<=2K,mk<=N)c_k f(mk)|^2)^(1/2). Suffices to show
(17.77) sum_(M<m<=2M)|sum_(K<k<=2K,mk<=N)c_k f(mk)|^2<<K^(2+ε)M^(1-2β/(3-4β)+ε)+K^(2-1/(5-4β)+ε)M^(1+(1-2β)/(5-4β)+ε).
- [p. 109] Lemma 16.8 (1<=H<=K): |sum_(K<k<=2K,mk<=N)c_k f(mk)|^2 <=((K+H-1)/H)sum_(K<k<=2K,mk<=N)|c_k f(mk)|^2+2 Re ((K+H-1)/H)sum_(h=1..H)(1-h/H)sum_(K<k<=2K-h,m(k+h)<=N)c_(k+h)conj(c_k)f(m(k+h))f(mk). First term <<K^2/H. Sum over m, exchange sums, triangle inequality:
(17.78) LHS (17.77)<<K^2 M/H+(K/H)sum_(h=1..H)sum_(K<k<=2K)|sum_(M<m<=2M,m(k+h)<=N)f(m(k+h))f(mk)|.
- Divide n=q2^J+r, 0<=r<2^J. s(n)=s(q)+s(r), s_J(n)=sum_(j<J)d_j=s(r)=s(n)-s(q). If q2^J<=m,n<(q+1)2^J then s(m)-s_J(m)=s(n)-s_J(n). Thus with f_J(n)=(-1)^s_J(n), products f(m(k+h))f(mk)=f_J(m(k+h))f_J(mk) unless multiple q2^J lies between mk and m(k+h). Choose 2^J large compared to MH, small compared to MK. If mk<q2^J<=m(k+h), then {mk/2^J}>=1-mh/2^J>=1-2MH/2^J. Hence
(17.79) sum_(M<m<=2M,m(k+h)<=N) f(mk)f(m(k+h))=sum_(M<m<=2M,m(k+h)<=N)f_J(mk)f_J(m(k+h))+O(sum_(M<m<=2M,{mk/2^J}>=1-2MH/2^J)1).
- Group pairs (m,k) by n=mk, d(n)<<(MK)^ε: (K/H)sum_(h=1..H)sum_(K<k<=2K)sum_(M<m<=2M,{mk/2^J}>=1-2MH/2^J)1<<K^(1+ε)M^ε sum_(n<=4MK,{n/2^J}>=1-2MH/2^J)1.
- [p. 110] Divide (0,4MK] into <<MK/2^J intervals of length 2^J; condition {n/2^J}>=1-4MH/2^J holds for <<MH integers in each (source uses 4 here rather than 2). Thus total
(17.80) <<(KM)^(2+ε)H/2^J.
- f_J periodic of period 2^J; fhat_J(a)=2^(-J)sum_(n=1..2^J)f_J(n)e(-an/2^J)=2^(-J)T_J(-a/2^J), f_J(n)=sum_(a=1..2^J)fhat_J(a)e(an/2^J).
- First term RHS (17.79)=sum_(a,b=1..2^J)fhat_J(a)fhat_J(b)sum_(M<m<=2M,m(k+h)<=N)e((am(k+h)+bmk)/2^J) <<sum_(a,b=1..2^J)|fhat_J(a)fhat_J(b)|min(M,1/||(a(k+h)+bk)/2^J||) by (16.4). Contribution to (17.78) <<(K/H)sum_h sum_k sum_(a,b=1..2^J)|fhat_J(a)fhat_J(b)|min(M,1/||(a(k+h)+bk)/2^J||).
- Write a+b=c2^j, c odd. Assume a,b odd since fhat_J(a)=0 for even a; 1<=j<=J (using residue class of a+b). Thus contribution
(17.81) <<(K/H)sum_(a=1..2^J)sum_(j=1..J)sum_(c=1..2^(J-j),2 not dividing c)|fhat_J(a)fhat_J(c2^j-a)| sum_(h=1..H)sum_(K<k<=2K)min(M,1/||ck/2^(J-j)+ah/2^J||).
- [p. 111] Choose w_1,w_2 via Lemma 17.4 on [1,H], [K,2K] respectively as stated (upper interval used in sum is K<k<=2K). Inner h,k sum <=sum_(h,k in Z) w_1(h)w_2(k)min(M,1/||ck/2^(J-j)+ah/2^J||)<<sum_(h,k in Z)w_1(h)w_2(k)g(ck/2^(J-j)+ah/2^J), g of Theorem E.6.
- Expand g: equals sum_(m=-M..M)ghat(m)W_1(ma/2^J)W_2(mc/2^(J-j)). Lemma 17.4 and Theorem E.6 bound this by
(17.82) <<HK(log M)(1+sum_(m=1..M,||ma/2^J||<1/H,||mc/2^(J-j)||<1/K)1).
- (17.68) gives
(17.83) sum_(c=1..2^(J-j))|fhat_J(c2^j-a)|<<|fhat_j(a)|2^((1/2-β)(J-j)).
(17.84) sum_(a=1..2^J)|fhat_J(a)|sum_(c=1..2^(J-j))|fhat_J(c2^j-a)|<<2^((1/2-β)(J-j))sum_(a=1..2^J)|fhat_J(a)fhat_j(a)|.
- (17.66) gives
(17.85) fhat_J(a)=2^(-J)T_J(a/2^J)=2^(-J)T_(J-j)(a/2^J)T_j(a/2^j)=2^(-(J-j))T_(J-j)(a/2^J)fhat_j(a).
[note: signs in T arguments disagree with earlier negative Fourier convention; magnitude bounds unaffected.]
- [p. 112] Write a=a_0+a_1 2^j. RHS (17.84) equals 2^((-1/2-β)(J-j))sum_(a_0=1..2^j)|fhat_j(a_0)|^2 sum_(a_1=1..2^(J-j))|T_(J-j)(a_0+a_1/2^(J-j))| as printed. [note: first argument term a_0 lacks /2^J; p. 113 uses a_0/2^J.] By Lemma 17.7 <<2^((1-2β)(J-j))sum_(a_0=1..j)|fhat_j(a_0)|^2; text says last sum =1 by Parseval. [note: upper limit j instead of 2^j here and J instead of 2^J in (17.86).]
(17.86) sum_(a=1..J)|fhat_J(a)|sum_(c=1..2^(J-j))|fhat_J(c2^j-a)|<<2^((1-2β)(J-j)).
- HK log M term of (17.82) (mean-value contribution) gives in (17.81)
(17.87) <<K^2 2^((1-2β)J) log M.
- Remaining quantity:
(17.88) K^2(log M)sum_(a=1..2^J)sum_(j=1..J)sum_(c=1..2^(J-j),2 not dividing c)|fhat_J(a)fhat_J(c2^j-a)|sum_(m=1..M,||ma/2^J||<1/H,||mc/2^(J-j)||<1/K)1.
- If 2^(J-j)>=K>=M, m=1,...,M at most complete residue system mod 2^(J-j); c odd => <<2^(J-j)/K satisfy ||mc/2^(J-j)||<=1/K. Thus (17.86) gives contribution for this j <<K2^((2-2β)(J-j))log M, total
(17.89) <<K2^((2-2β)J)log M.
- If M<2^(J-j)<K, for 1<=m<=M, m not ≡0 mod 2^(J-j) so ||mc/2^(J-j)||>=1/2^(J-j)>1/K; no contribution.
- [p. 113] If 2^(J-j)<=M<=K, ||mc/2^(J-j)||<1/K forces m multiple of 2^(J-j). Write m=r2^(J-j); remaining estimate:
(17.90) K^2(log M)sum_(a=1..2^J)sum_(j,1<=2^(J-j)<=M)sum_(c=1..2^(J-j))|fhat_J(a)fhat_J(c2^j-a)|sum_(r=1..M/2^(J-j),||ra/2^j||<1/H)1.
- (17.83) bounds this by K^2(log M)sum_(a=1..2^J)sum_(j,1<=2^(J-j)<=M)2^((1/2-β)(J-j))|fhat_J(a)fhat_j(a)|sum_(r=1..M/2^(J-j),||ra/2^j||<1/H)1.
- (17.85), a=a_0+a_1 2^j: expression equals K^2(log M)sum_(j,1<=2^(J-j)<=M)2^((-1/2-β)(J-j))sum_(a_0=1..2^j)|fhat_j(a_0)|^2 sum_(r=1..M/2^(J-j),||ra/2^j||<1/H) sum_(a_1=1..2^(J-j))|T_(J-j)(a_0/2^J+a_1/2^(J-j))|. By Lemma 17.7 on a_1 sum:
(17.91) <<K^2(log M)sum_(j,1<=2^(J-j)<=M)2^((1-2β)(J-j))sum_(a_0=1..2^j)|fhat_j(a_0)|^2 sum_(r=1..M/2^(J-j),||ra_0/2^j||<1/H)1.
- Expected r-count about M/(H2^(J-j)). Choose B<=H. Those a_0 with r-count <=M/(B2^(J-j)) contribute <=M/(B2^(J-j)) by Parseval. For counts between 2^i M/(B2^(J-j)) and 2^(i+1) M/(B2^(J-j)), Lemma 17.8 gives q<<B/2^i with ||qa_0/2^j||<<B2^(J-j)/(2^i HM). Let h integer nearest qa_0/2^j; 1<=h<=q as printed, |a_0-2^j h/q|<<B2^J/(2^i HMq). For each h, <<B2^J/(2^i HMq) choices a_0 (text: length >>1 so no need +1). [note: Lemma 17.8 needs δ_1<=δ_2/12 and N>=3/δ_2; text uses B<=H without tracking factor 12 or low counts. h can in principle be 0; length assertion not justified here.]
- [p. 114] Sum h and q<<B/2^i gives <<B^2 2^J/(2^(2i)HM) choices. fhat_j(a_0)<<2^(-αj) by (17.58),(17.59), contribution <<B2^((1-2α)j)/(2^i H). Sum i and include low-count case => sum_(a_0=1..2^j)|fhat_j(a_0)|^2 sum_(r=1..M/2^(J-j),||ra_0/2^j||<1/H)1<<M/(B2^(J-j))+B2^((1-2α)j)/H.
- Optimize B=M^(1/2)H^(1/2)2^(-J/2+αj), obtain
(17.92) sum_(a_0=1..2^j)|fhat_j(a)|^2 sum_(r=1..M/2^(J-j),||ra_0/2^j||<1/H)1<<M^(1/2)H^(-1/2)2^(-J/2+(1-α)j).
[note: fhat_j(a) instead of a_0 printed. Text does not separately justify B<=H for optimum.]
- (17.91)<<K^2 M^(1/2) H^(-1/2)2^((1/2-α)J)(log M)sum_(j,1<=2^(J-j)<=M)2^((α-2β)(J-j)). Since α-2β>0, largest at 2^(J-j)≍M and geometric sum gives
(17.93) <<K^2 M^(1/2+α-2β) H^(-1/2)2^((1/2-α)J)log M.
- Combine (17.78),(17.80),(17.87),(17.89),(17.93): LHS (17.77)<<K^2 M H^(-1)+(KM)^(2+ε)H2^(-J)+K^2 2^((1-2β)J)log M+K2^((2-2β)J)log M+K^2 M^(1/2+α-2β) H^(-1/2)2^((1/2-α)J)log M.
- Suppose 2^J≍MHA. Apart from ε first two terms <<K^2 M(1/H+1/A); holding AH fixed fixes third and fourth, first two minimized by A=H. Choose 2^J≍MH^2. Bound now <<K^(2+ε)M^(1+ε)H^(-1)+K^2 M^(1-2β) H^(2-4β)log M+KM^(2-2β)H^(4-4β)log M+K^2 H^(1/2-2α)M^(1-2β)log M; last term smaller than second.
- If K^(1-4β/3)<=M<=K take H=K^(1/(5-4β))/M^((1-2β)/(5-4β)); first and third comparable, second smaller.
- [p. 115] All terms <<K^(1-1/(5-4β)+ε)M^(1+(1-2β)/(5-4β)+ε) as printed. [note: exponent of K here is 1-1/(5-4β), inconsistent with first term K^(2+ε)M^(1+ε)/H and with (17.77), which has 2-1/(5-4β).]
- If 2<=M<=K^(1-4β/3), H=M^(2β/(3-4β)), first and second comparable, third smaller; all <<K^(2+ε)M^(1-2β/(3-4β)+ε). Thus (17.77), completing proof as stated.
- (17.92) worse than trivial sum_(a_0=1..2^j)|fhat_j(a)|^2 sum_(r=1..M/2^(J-j),||ra_0/2^j||<1/H)1<<M2^(-(J-j))sum_(a_0=1..2^j)|fhat_j(a)|^2<<M2^(-(J-j)) if 2^(α(J-j))>M^α H^(-1/2+2α). Could improve (17.93), but it contributes less than (17.87), so final bound unchanged.

#### [p. 115] 17.4.1 Exercises (statements, proofs not supplied)
1. For 0<=r<=1, f_r(θ)=log|1-re(θ)|. (a) For 0<=r<1 show f_r(θ)=-sum_(n=1..inf)(r^n/n)cos(2πnθ). (b) If θ not in Z, sum_(n=1..inf)cos(2πnθ)/n converges. (c) By Abel (§5.2) f_1(θ)=-sum_(n=1..inf)cos(2πnθ)/n for θ not in Z. (d) f_1(θ)-f_r(θ)<<min((1-r)/||θ||,log((1-r)/||θ||)) as printed. [note: second logarithm may be negative; bound needs care in this range.] (e) ||f_1-f_r||_1<<(1-r)log(2/(1-r)).
[p. 116] (f) For 0<=r<1 show fhat_r(n)=-r^|n|/(2|n|) for n!=0, 0 for n=0. (g) By |fhat_r(n)-fhat_1(n)|<=||f_r-f_1||_1, deduce fhat_1(n)=-1/(2n) for n!=0, 0 for n=0 as printed. [note: n rather than |n| in (g).] (h) Deduce (17.61). (i) Deduce (17.62).
2. (a) |1-e(θ)|+|1+e(θ)|<=2sqrt(2) for all θ. (b) For S_J as in Lemma 17.7, show S_J(θ)<=2sqrt(2)S_(J-1)(2θ).
3. X_n (1<=n<=N) independent random variables with P(X_n=±1)=1/2; f_ω(θ)=sum_(n=1..N)X_n e(nθ).
- (a) int_0^1|f_ω(θ)|^2 dθ=N for all ω.
- (b) int_0^1|f_ω(θ)|^4 dθ=sum_(n=2..2N)(sum_(1<=m,k<=N,m+k=n)X_m X_k)^2.
- (c) Number of pairs 1<=m,k<=N with m+k=n is max(0,N-|N+1-n|).
- (d) If n odd, 2<=n<=2N, E[sum_(1<=m_1,k_1,m_2,k_2<=N,m_1+k_1=m_2+k_2=n)X_(m_1)X_(k_1)X_(m_2)X_(k_2)]=2(N-|N+1-n|).
- (e) If n even, 2<=n<=2N, same expectation =2(N-|N+1-n|)-1.
[p. 117] (f) E[int_0^1|f_ω(θ)|^4 dθ]=2N^2-N. (g) P(int_0^1|f_ω(θ)|^4 dθ>4N^2)<=1/2. (h) For all f, int_0^1|f|^2<=(int_0^1|f|)^(2/3)(int_0^1|f|^4)^(1/3). (i) P(int_0^1|f_ω(θ)|dθ>=sqrt(N)/2)>=1/2.
- With further work fourth moment usually near expectation, so probability in (i) tends rapidly to 1 with N; ||f_ω||_inf unlikely much larger than sqrt(N log N). Coefficients (-1)^s(n) yield atypical random-polynomial behavior in (17.59) and Lemma 17.7.
4. Suppose 0<δ_1<=δ_2/2, N>=1/δ_2, 1<=q<=1/(2δ_2); choose a with (a,q)=1, θ=a/q+δ_1/(δ_2 qN), I=[0,2δ_1]. (a) Show ||qθ||=δ_1/(δ_2 N). (b) nθ in I (mod 1) for at least δ_2 N integers 1<=n<=N.
5. (Mauduit, Montgomery & Rivat 2010 as printed; Notes cite 2018.) (a) Explain |T_J(θ)|^4=|T_(J-2)(θ)|^4 |T_2(2^(J-2)θ)|^4. (b) Explain |T_(J-1)(θ)|^4=|T_(J-2)(θ)|^4 |T_1(2^(J-2)θ)|^4. (c) Write |T_2(α)|^4-2|T_1(α)|^4-16=sum_(n=0..6)c_n cos(2πnα); show c_0=c_1=0. (d) Explain int_0^1|T_(J-2)(θ)|^4 e(kθ)dθ=0 if |k|>=2^(J-1)-1. (e) Let u_J=int_0^1|T_J(θ)|^4 dθ. Show u_0=1,u_1=6,u_J=2u_(J-1)+16u_(J-2) for J>=2.
[p. 118] (f) Show u_J=((17+5sqrt(17))/34)(1+sqrt(17))^J+((17-5sqrt(17))/34)(1-sqrt(17))^J.

### [p. 118] 17.5 Notes
- Gallagher identity with G=(17.3): -ζ'/ζ=-2ζ'G+ζ'ζG^2-ζ'ζ(1/ζ-G)^2, special case of Heath-Brown identity (Exercise 17.1.1(6)). (17.4),(17.6) equivalent manifestations.
- On hypotheses of Theorem 17.1, Vinogradov (1937b) obtained S(α)<<(Nq^(-1/2)+N exp(-(1/12)sqrt(log N))+N^(1/2)q^(1/2))(log N)^(9/2) via sieve of Eratosthenes; also Vinogradov (1954) Ch.9 Thm.1, improvements up to Ch.9 Thm.3.
- [p. 119] Besicovitch (1961): nonconstant continuous 1-periodic real-valued even f with sum_(a=1..q)f(a/q)=0 for every positive integer q. Bateman–Chowla (1963) construction in Exercise 17.2.1(6).
- Hardy–Littlewood (1922), Conjecture E in §5.42: asymptotic with (17.42) for n^2+1 primes.
- Instead of (17.41) partition, restrict near-diagonal terms by van der Corput differencing (Lemma 16.8) as in Theorem 17.9.
- Theorem 17.2 range 12/11 improved to 243/205 (Rivat & Wu 2001), described as best result in source.
- For q>1 integer, n positive integer, s_q(n) base-q digit sum, distribution of s_q(p) mod m for arbitrary q,m greater than 2 posed by Gel'fond (1967/1968). Mauduit & Rivat (2010): exists θ_(q,m)<1 such that for every integer a, card{p<=x:s_q(p)≡a (mod m)}=(d/m)π(x;d,a)+O(x^θ_(q,m)), d=(m,q-1). Special case q=m=2 follows Green's unpublished exposition; see also Drmota, Mauduit, Rivat (2020).
- Mauduit, Montgomery & Rivat (2018): for fixed positive integer k, I_J=int_0^1|T_J(α)|^(2k)dα satisfies linear recurrence of order k; Exercise 17.4.1(5e) special case.
[p. 119-121] 17.6 References: bibliography excluded per protocol. [p. 122] Blank except running header.

### [p. 123] Introduction: additive representations and the circle method
(18.1) n=p_1+p_2+...+p_k.
- r_k(n)=r_k(n,X) if n<=X. sum_n r_k(n,X)e(nα)=(sum_(p<=X)e(pα))^k by expansion.
(18.2) S(α)=sum_(p<=X)e(pα).
- int_0^1 e(mα)dα=1 if m=0, 0 otherwise.
[p. 124]
(18.3) r_k(n,X)=int_0^1 S(α)^k e(-nα)dα.
- S(a/q)=sum_(h=1..q)e(ha/q)π(X;q,h)≈(li(X)/φ(q))sum_(h=1..q,(h,q)=1)e(ha/q) for q<=(log X)^A. Theorem 4.1: last sum is c_q(a)=µ(q) if (a,q)=1, so approximation µ(q)li(X)/φ(q). Partial summation gives peaks of width ≍1/X at squarefree q; isolate small q for major-arc contributions.

### [p. 124] 18.1 Sums of three primes

#### [p. 125] Lemma 18.2
- T(u)=sum_(p<=u)(log p)e(pα). Theorem 17.1 (discard prime-power terms):
(18.4) T(u)<<(u q^(-1/2)+u^(4/5)+u^(1/2)q^(1/2))(log u)^(5/2).
- S(α)=int_(2-)^X (log u)^(-1)dT(u)=T(X)/log X+int_2^X T(u)/(u(log u)^2)du. Insert (18.4).

#### [p. 125-126] Lemma 18.3
- If ||β||<=1/X, |U(β)|<=U(0)<<X/log X. Else Y=||β||^(-1); terms m<=Y trivially <<Y/log Y, remaining terms via (16.4) and partial summation <<Y/log Y.

#### [p. 126] Theorem 18.1
- P=(log X)^B, Q=X/P, B chosen in terms of A. For q<=P, (a,q)=1, M(q,a)={α:|α-a/q|<=1/Q} on T. Distinct a/q,a'/q' have distance >=1/(qq')>=1/P^2>2/Q for X sufficiently large, so major arcs disjoint. M their union, m=T minus M.
- (18.3) with k=3: r_3(n,X)=int_m S(α)^3e(-nα)dα+sum_(q<=P)sum_(a=1..q,(a,q)=1)int_(M(q,a)) S(α)^3e(-nα)dα.
- Dirichlet approximation: for any α,Q>=1 choose (a,q)=1, q<=Q, |α-a/q|<=1/(qQ). On m necessarily P<q<=Q. Lemma 18.2 => S(α)<<X(log X)^(3/2-B/2).
- Parseval and Chebyshev: int_0^1|S|^2=π(X)<<X/log X; hence int_m |S|^3<=max_m|S| int_0^1|S|^2<<X^2(log X)^(1/2-B/2).
(18.5) int_m S(α)^3e(-nα)dα<<X^2(log X)^(-A)
provided
(18.6) B>=2A+1.
- [p. 127] S(a/q,x)=sum_(p<=x)e(pa/q)=sum_(h=1..q,(h,q)=1)π(x;q,h)e(ha/q)+O(log q) since <<log q primes divide q. ls(x)=sum_(1<m<=x)(log m)^(-1)=li(x)+O(1). Siegel–Walfisz (Corollary 11.21) gives π(x;q,h)=ls(x)/φ(q)+O(X exp(-c sqrt(log X))) uniformly q<=P,x<=X and reduced h.
(18.7) S(a/q,x)=(µ(q)/φ(q))ls(x)+O(X exp(-c sqrt(log X))).
- R(x)=S(a/q,x)-ls(x)µ(q)/φ(q). For α=a/q+β in M(q,a), S(α)=int_1^X e(βx)dS(a/q,x)=(µ(q)/φ(q))U(β)+int_1^X e(βx)dR(x). Partial summation with (18.7) bounds last term by O((1+|β|X)X exp(-c sqrt(log X))).
- |u^3-v^3|<=3|u-v|max(|u|^2,|v|^2); |β|<=1/Q => S(α)^3=µ(q)U(β)^3/φ(q)^3+O(X^3 exp(-c sqrt(log X))) (µ(q)^3=µ(q)).
(18.8) int_M S(α)^3 e(-nα)dα=I(n)sum_(q<=P)J(q)+O(|M|X^3 exp(-c sqrt(log X))).
- [p. 128] I(n)=int_(-1/Q)^(1/Q) U(β)^3e(-nβ)dβ; J(q)=(µ(q)/φ(q)^3)sum_(a=1..q,(a,q)=1)e(-na/q). |M|<=2P^2/Q<<X^(-1)(log X)^(3B).
- sum_(q>P)J(q)<<sum_(q>P)φ(q)^(-2)<<P^(-1)=(log X)^(-B); sum_(q>=1)J(q)<<1 (bounds also hold with absolute values using |c_q(-n)|<=φ(q)).
- Lemma 18.3 => int_(1/Q)^(1-1/Q)|U(β)|^3 dβ<<Q^2(log Q)^(-3)<<X^2(log X)^(-2B-3); int_0^1|U|^3<<X^2(log X)^(-3).
- By (18.6),(18.8), extend singular integral to all T and singular series to all q: int_M S^3e(-nα)=int_0^1 U^3e(-nβ) dβ * sum_(q>=1)J(q)+O(X^2(log X)^(-A)).
- int_0^1 U^3e(-nβ)dβ=ls_3(n,X)=sum_(m_1+m_2+m_3=n,1<m_i<=X)prod_(i=1..3)(1/log m_i). Theorem 4.1: c_q(-n) multiplicative in q, c_p(-n)=p-1 if p|n and -1 otherwise => sum_(q>=1)J(q)=S_3(n).
- [p. 129] Take B=2A+4 so (18.6) holds:
(18.9) int_M S(α)^3e(-nα)dα=S_3(n)ls_3(n,X)+O(X^2(log X)^(-A)).
- (18.5),(18.9) with X=n => first part.
- ls_3(n)=sum_(2<=m_1<=n-4)(1/log m_1)sum_(2<=m_2<=n-m_1-2)1/((log m_2)log(n-m_1-m_2)). Replace inner sum by int_2^(n-m_1-2) dx/((log x)log(n-m_1-x))+O(1/log n), then outer sum by integral:
(18.10) ls_3(n)=int_2^(n-4)int_2^(n-y-2) dx dy/((log x)(log y)log(n-x-y))+O(2n/(log n)^2).
- For fixed integers j,k and 2<=x<=X/2, (log(X-x))^k=(log X)^k(1+O(1/log X)), then integration by parts:
(18.11) int_2^(X/2) dx/((log x)^j(log(X-x))^k)=X/(2(log X)^(j+k))+O(X/(log X)^(j+k+1)).
(18.12) int_2^(X/2) x dx/((log x)^j(log(X-x))^k)=X^2/(8(log X)^(j+k))+O(X^2/(log X)^(j+k+1)).
- By symmetry and (18.11), int_2^(X-2)dx/((log x)log(X-x))=2int_2^(X/2)dx/((log x)log(X-x))=X/(log X)^2+O(X/(log X)^3).
- [p. 130] Insert X=n-y into (18.10): ls_3(n)=int_2^(n-4)(n-y)dy/((log y)(log(n-y))^2)+O(n^2/(log n)^4). On 2<=y<=n/2 use (18.11),(18.12) with j=1,k=2. On n/2<=y<=n-4 replace y by n-y, use (18.12) with j=2,k=1; assemble claimed asymptotic.
- [p. 125] S_3(n)=0 for even n, S_3(n)≍1 for odd n; hence every sufficiently large odd n sum of three primes.

#### [p. 130] 18.1.1 Exercises (statements, proofs not supplied)
1. (a) Show r_k(n)=sum_(p<n)r_(k-1)(n-p). (b) Define
(18.13) S_k(n)=prod_(p|n)(1+(-1)^k/(p-1)^(k-1)) prod_(p not dividing n)(1-(-1)^k/(p-1)^k).
(18.14) ls_k(n)=sum_(m_1+...+m_k=n,m_i>1)prod_(i=1..k)1/log m_i.
- For each fixed k>=3 and fixed A>0 show r_k(n)=S_k(n)ls_k(n)+O(n^(k-1)(log n)^(-A)), by induction from k=3 without circle method.
2. Show int_2^(X-2)dx/((log x)log(X-x))=X/(log X)^2+2X/(log X)^3+O(X/(log X)^4).
3. (a) By (16.4) show sum_(n<=X)c_q(n)<<q log q for q>1. (b) Show sum_(n<=X)S_3(n)=X+O(1).
4. (Hooley 1998) (a) A fixed positive, x sufficiently large; nonzero integers a_1,a_2,a_3 not all same sign with |a_j|<=(log x)^A. [p. 131] Show count Υ(x;a) of solutions a_1 p_1+a_2 p_2+a_3 p_3=0, p_j<=x, satisfies Υ(x;a)~S(a)Ξ(x;a), where S(a)=sum_(q>=1)sum_(a=1..q,(a,q)=1)c_q(a_1 a)c_q(a_2 a)c_q(a_3 a)/φ(q)^3 and Ξ(x;a)=sum_(m_1,m_2,m_3<=x,a_1 m_1+a_2 m_2+a_2 m_3=0)1/((log m_1)(log m_2)(log m_3)). [note: last coefficient printed a_2 rather than a_3; lower bound m_i>1 not explicit in display.]
- (b) For T(x) count triples p_1<p_2<p_3<=x primes in arithmetic progression, prove T(x)~Cx^2/(log x)^3, C=prod_(p>2)p(p-2)/(p-1)^2.

### [p. 131] 18.2 Sums of two primes on average
- Major arc computation suggests r_2(n)~S_2(n)ls_2(n) for even n->inf (unproved). Use von Mangoldt weights for mean-square analogue.

#### [p. 132] Corollary 18.5
- If n even not sum of two primes, ψ_2(n)<<n^(1/2)log n. Define E_1(X) count even X/2<n<=X with ψ_2(n)<S_2(n)n/2. Uniformly S_2(n)>>1 for even n, so counted n have |ψ_2(n)-S_2(n)n|>>n>>X. Theorem 18.4 => E_1(X)<<X/(log X)^A. Since E(X)<<1+sum_r E_1(X/2^r), conclusion.

#### [p. 132] Lemma 18.6
- By (18.13), S_2(n)=prod_p(1+c_p(n)/(p-1)^2); c_p(n)=-1 except finitely many p|n, so absolute convergence; expand:
(18.15) S_2(n)=sum_(q=1..inf)(µ(q)^2/φ(q)^2)c_q(n).
- By (4.7), S_2(n)-S_2(n,P)=sum_(q>Q)(µ(q)^2/φ(q)^2)c_q(n)<<sum_(q>P)φ(q)^(-2)sum_(d|(q,n))d as printed. [note: equality uses q>Q rather than q>P.]
- [p. 133] Set q=dr, φ(q)>=φ(d)φ(r); RHS <<sum_(d|n)(d/φ(d)^2)sum_(r>P/d)1/φ(r)^2<<P^(-1)sum_(d|n)d^2/φ(d)^2.
- f(n)=(sum_(d|n)d^2/φ(d)^2)^2. Thus sum_(n<=X)(S_2(n)-S_2(n,P))^2<<P^(-2)sum_(n<=X)f(n); suffices
(18.16) sum_(n<=X)f(n)<<X(log X)^3.
- f nonnegative multiplicative, f(p)=(1+(p/(p-1))^2)^2=4+O(1/p), f(p^k)<<k^2, so sum_(p<=x)f(p)log p<<x, prod_(p<=X)(1+f(p)/p+f(p^2)/p^2+...)<<(log X)^4, sum_(p^k,k>=2)f(p^k)k log p/p^k<inf. Apply Corollary 2.15. Alternative in Exercise 18.2.1(4).

#### [p. 133] Theorem 18.4
- S(α)=sum_(n<=X)Λ(n)e(nα), S(α)^2=sum_n ψ_2(n,X)e(nα), ψ_2(n,X)=ψ_2(n) for n<=X.
[p. 134]
(18.17) V(β)=sum_(0<=n<=X)e(nβ).
- V(β)^2=sum_n w(n,X)e(nβ), w(n,X)=n+1 for n<=X. P,Q, major/minor arcs as in proof of Theorem 18.1; B may differ.
- By Lemma 18.6, sum_(n<=X)(n+1)^2(S_2(n)-S_2(n,P))^2<<X^3(log X)^(3-2B), and sum_(n<=X)S_2(n)^2<<X. Thus suffices
(18.18) sum_(0<=n<=X)(ψ_2(n)-S_2(n,P)(n+1))^2<<X^3(log X)^(-A)
if
(18.19) B>=(A+3)/2.
- Parseval:
(18.20) sum_(n=0..inf)(ψ_2(n,X)-S_2(n,P)w(n,X))^2=int_0^1 |S(α)^2-T(α)|^2 dα,
where T(α)=sum_(n=0..inf)S_2(n,P)w(n,X)e(nα)=sum_(q<=P)(µ(q)^2/φ(q)^2)sum_(a=1..q,(a,q)=1)V(α-a/q)^2.
- Cauchy: |T(α)|^2<<(sum_(q<=P)1/φ(q))(sum_(q<=P)φ(q)^(-2)sum_(a=1..q,(a,q)=1)|V(a/q)|^4)<<(log P)sum_(q<=P)φ(q)^(-2)sum_(a=1..q,(a,q)=1)||α-a/q||^(-4). [note: V(a/q) printed in middle expression instead of V(α-a/q).]
- [p. 135] For q<=P,(a,q)=1, int_m ||α-a/q||^(-4)dα<<int_(1/Q)^inf β^(-4)dβ<<Q^3. Hence int_m|T|^2<<Q^3(log P)^2<<X^3(log X)^(2-3B).
- Theorem 17.1 as for 18.1: max_m|S|<<X(log X)^(5/2-B/2). Then int_m|S|^4<=max_m|S|^2 int_0^1|S|^2<<X^3(log X)^(6-B).
(18.21) int_m |S(α)^2-T(α)|^2 dα<<X^3(log X)^(6-B).
- For α=a/q+β in M(q,a), T(α)=(µ(q)^2/φ(q)^2)V(β)^2+O(sum_(r<=P)(µ(r)^2/φ(r)^2)sum_(b=1..r,(b,r)=1,b/r!=a/q mod 1)||α-b/r||^(-2)) by (16.4).
- For such b, ||a/q-b/r||>=1/(qr). Since |β|<=1/Q, sum_(b=1..r,(b,r)=1,b/r!=a/q mod 1)||α-b/r||^(-2)<<(qr)^2+sum_(m=1..r)(r/m)^2<<(qr)^2. Thus T(α)=(µ(q)^2/φ(q)^2)V(q)^2+O((log X)^(3B)) as printed. [note: V(q) inconsistent with previous line V(β).]
- As in proof of Theorem 18.1, on M(q,a):
(18.22) S(α)=(µ(q)/φ(q))V(β)+O(X exp(-c sqrt(log X))).
- S(α)^2=(µ(q)^2/φ(q)^2)V(β)^2+O(X^2 exp(-c sqrt(log X))).
- [p. 136] int_M |S^2-T|^2<<|M|X^4 exp(-c sqrt(log X))<<X^3(log X)^(-A). Combine (18.21),(18.20) => full sum in (18.20)<<X^3(log X)^(-A) if B>=A+6. Take B=A+6 (A>=0), satisfies (18.19), hence (18.18).

#### [p. 136] 18.2.1 Exercises (statements, proofs not supplied)
1. (Lavrik 1960) For positive integers k, T(X,k)=sum_(k<n<=X)Λ(n)Λ(n-k). Show sum_(k<=X)(T(X,k)-S_2(k)(X-k))^2<<X^3(log X)^(-A) for any fixed A.
2. Show infinitely many pairs a,b with a,a+b,a+2b prime: (a) by already proved theorems; (b) circle method asymptotic count of 2p=p_1+p_2.
3. S(α)=sum_(n<=X)Λ(n)e(nα). (a) Show sum_(a=1..q,(a,q)=1)S(a/q+β)=µ(q)S(β)+O(q(log qX)^2). (b) M(q,a)=[a/q-1/X,a/q+1/X]; show sum_(a=1..q,(a,q)=1)int_(M(q,a))|S(α)|dα>>1 if q squarefree and q<=X/(log X)^3. [p. 137] (c) Show int_0^1|S(α)|dα>>X^(1/2).
4. f(n) of Lemma 18.6. (a) Explain sum_(n<=X)f(n)<<sum_(c,d<=X)(c^2 d^2/(φ(c)^2φ(d)^2))(X/[c,d]). (b) RHS=X sum_(c,d<=X)(cd/(φ(c)^2φ(d)^2))sum_(r|c,r|d)φ(r)=X sum_(r<=X)φ(r)(sum_(d<=X,r|d)d/φ(d)^2)^2. (c) Write d=rm, φ(d)>=φ(r)φ(m); bound by X sum_(r<=X)(r^2/φ(r)^3)(sum_(m<=X/r)m/φ(m)^2)^2. (d) Deduce (18.16).
5. f multiplicative with f(2)=0, f(p)=1/(p-2) for p>2, f(p^r)=0 for r>1; C=2prod_(p>2)(1-1/(p-1)^2).
(18.23) C sum_(d|n)f(d)=2prod_(p|n,p>2)(1+1/(p-1))prod_(p not dividing n,p>2)(1-1/(p-1)^2).
- Equals S_2(n) if n even. (a) Show sum_(n<=X)S_2(n)=C sum_(m<=X/2)sum_(d|2m)f(d). (b) Deduce sum_(n<=X)S_2(n)=(1/2)CX sum_(d<=X/2)f(d)/d+O(sum_(d<=X/2)f(d)). [p. 138] (c) Show sum_(d>=1)f(d)/d=2/C. (d) Conclude sum_(n<=X)S_2(n)=X+O(log X).
6. Corollary 3.14: for x>=4, count n<=x with n,n+r prime is <<S_2(r)x/(log x)^2 uniformly for even nonzero integers r. Deduce sum_(n<=x)(sum_(m=n+1..n+h)Λ(n+m))^2<<hx log x+h^2 x.

### [p. 138] 18.3 Conditional estimates

#### [p. 138] Corollary 18.8
- Repeat derivation of Corollary 18.5 using Theorem 18.7 in place of 18.4.

#### [p. 139] Corollary 18.9
- Even n trivial, assume odd n. Put Δ(k)=ψ_2(k)-S_2(k)k.
(18.24) ψ_3(n)=sum_(m<n)Λ(m)S_2(n-m)(n-m)+sum_(m<n)Λ(m)Δ(n-m).
- Second sum <<(sum_(m<=n)Λ(m)^2)^(1/2)(n^(5/2)(log n)^5)^(1/2)<<n^(7/4)(log n)^3 by Cauchy and Theorem 18.7.
- C,f from Exercise 18.2.1(5); by (18.23) first sum=C sum_(d<n)f(d)sum_(m<n,d|(n-m))Λ(m)(n-m)+O(n(log n)^2). Error accounts for m powers of 2, for which S_2(n-m)=0 but (18.23)<<log n.
- If p|n,p|d and d|(n-m), Λ(m)!=0 forces m power of p. Discard these via error term => C sum_(d<n,(d,n)=1)f(d)int_1^n ψ(x;d,n)dx+O(n(log n)^2 sum_(d<n)f(d)).
- For χ mod q on GRH, int_1^X ψ(x,χ)dx=-(1/(2πi))int_(2-i inf)^(2+i inf)(L'/L)(s,χ)X^(s+1)/(s(s+1))ds=E_0(χ)X^2/2-sum_ρ X^(ρ+1)/(ρ(ρ+1))-(1/(2πi))int_(1/4-i inf)^(1/4+i inf)(L'/L)(s,χ)X^(s+1)/(s(s+1))ds.
- Sum over ρ <<X^(3/2)log 2q by Theorem 10.17. [p. 140] Integral <<X^(5/4)log 2q by Lemma 11.1 on Re s=1/4 under GRH.
- If (d,n)=1, int_1^n ψ(x;d,n)dx=n^2/(2φ(d))+O(n^(3/2)log 2d). Hence first sum in (18.24)=(1/2)Cn^2 sum_(d<n,(d,n)=1)f(d)/φ(d)+O(n^(3/2)(log n)sum_(d<n)f(d)).
- sum_(d<n)f(d)<<log n; sum_(d>n)f(d)/φ(d)<<n^(-1); C sum_(d>=1,(d,n)=1)f(d)/φ(d)=S_3(n). [note: tail bound as printed.] Thus first sum has required main term, error dominated by second sum bound.
- As in this derivation, a version of Theorem 18.4 with prime weight 1 would give Theorem 18.1; alternatively adapt Theorem 18.1 to prove Corollary 18.9 directly.

#### [p. 141] Lemma 18.10
- Explicit formula (12.14) with T=X^2: ψ'(X,χ,β)=int_(2-)^X e(βx)dψ'(x,χ)=-sum_(|γ|<=X^2)I(β,γ)+int_(2-)^X e(βx)dE_1(x,χ)+int_(2-)^X e(βx)dE_2(x,X^2,χ).
- (12.15) => E_1 integral <<(log qX)^2. E_2 integral=[e(βx)E(x,X^2,χ)]_(2-)^X-2πiβ int_2^X e(βx)E_2(x,X^2,χ)dx<<(log qX)^2 by (12.16),(12.17). [note: boundary term printed E not E_2.]

#### [p. 141] Lemma 18.11
- |γ|<=1: |I(β,γ)|<=int_2^X x^(-1/2)dx<<sqrt(X).
- If |γ|>=10|β|U, use Theorem 16.1 with r(x)=x^(-1/2), θ(x)=2πβx+γ log x:
(18.25) int_(U/2)^U e(βx)x^(-1/2+iγ)dx<<U^(1/2)/|γ|.
- For |γ|>=10|β|X apply with U=X2^(-r) and sum over dyadic blocks to get third estimate.
- Suppose 1<=|γ|<=10|β|X. Same sign β,γ, assume both positive by conjugation; θ'=2πβ+γ/x>=γ/x, so (18.25) again holds. [note: source leaves details of summing this case unstated.]
- Opposite signs: x_0=-γ/(2πβ), J_1=[2,X] intersect [2,x_0/2], J_2=[2,X] intersect [x_0/2,2x_0], J_3=[2,X] intersect [2x_0,inf), I=I_1+I_2+I_3 respective integrals.
- Cut J_1 dyadically, (18.25) gives I_1<<X/|γ| as printed. [note: X rather than X^(1/2); summing (18.25) only up to x_0/2 gives smaller bound needed for stated result.]
- J_2: Theorem 16.3 with M≍|β|^(1/2)/|γ|^(1/2), µ≍β^2/|γ| (conjugation if needed) => I_2<<|β|^(-1/2).
- U>=2x_0: Theorem 16.1 => int_U^(2U)e(βx)x^(-1/2+iγ)dx<<U^(-1/2)|β|^(-1). Sum dyadically => I_3<<|β|^(-1/2)|γ|^(-1/2). [p. 142] Text concludes I(β,γ)<<|β|^(-1/2).
- Theorem 13.7 gives under GRH ψ'(x,χ)<<x^(1/2)(log qx)^2. Partial summation:
(18.26) ψ'(X,χ,β)<<X^(1/2)(1+|β|X)(log qX)^2.

#### [p. 142] Lemma 18.12
- When |β|X<=1, (18.26),(18.27) comparable; when |β|X>1, (18.27) smaller by factor (|β|X)^(1/2).
- Conjecture:
(18.28) ψ'(X,χ,β)<<X^(1/2+ε)(log q)^2.
- Assume |β|<=1 (else trivial). By Lemma 18.11, sum_(|γ|<=X^2)I(β,γ)<<sum_(|γ|<=1)X^(1/2)+sum_(1<|γ|<=10|β|X)|β|^(-1/2)+sum_(1<|γ|<=X^2)X^(1/2)|γ|^(-1).
- Theorem 10.17: # zeros with t<γ<=t+1 <<log qτ. Thus RHS <<(X^(1/2)+|β|^(1/2)X)(log qX)^2; use Lemma 18.10.

#### [p. 142] Theorem 18.7
- V,w,S_2(n,P),ψ_2(n,X),S(α),T(α) as for Theorem 18.4; now P=Q=floor(X^(1/2)). F_Q={a/q:1<=a<=q,(a,q)=1,q<=Q}. Neighbors a'/q'<a/q<a''/q'' in F_Q, define M(q,a)=[(a+a')/(q+q'),(a+a'')/(q+q'')) on T. Arcs partition T; no minor arcs.
- [p. 143] By method of Theorem 18.4 (including truncation Lemma 18.6) suffices
(18.29) int_0^1 |S(α)^2-T(α)|^2 dα<<X^(5/2)(log X)^5.
- On M(q,a), W(α)=(µ(q)/φ(q))V(α-a/q). T(α)-W(α)^2<<sum_(r<=Q)φ(r)^(-2)sum_(b=1..r,(b,r)=1,b/r!=a/q mod 1)||α-b/r||^(-2).
- For R/2<r<=R<=Q, α outside M(r,b), so ||α-b/r||>=1/(r(r+r'))>=1/(2rQ)>=1/(2RQ), with relevant neighbor b'/r'. Distinct b_1/r_1,b_2/r_2 spaced >=1/(r_1r_2)>=1/R^2. Hence sum_(R/2<r<=R)sum_(b=1..r,(b,r)=1,b/r!=a/q mod 1)||α-b/r||^(-2)<<R^2 Q^2+sum_(k>=1)(k/R^2)^(-2)<<R^2 Q^2.
- Weighted by φ(r)^(-2) gives <<Q^2(log log Q)^2 per dyadic block, T(α)-W(α)^2<<X(log X)^2. Thus suffices
(18.30) int_0^1|S(α)^2-W(α)^2|^2 dα<<X^(5/2)(log X)^5.
- For α=a/q+β in M(q,a), definition (9.3) Gauss sums and character orthogonality (4.15):
(18.31) (1/φ(q))sum_(χ mod q)τ(conj χ)χ(b)=e(b/q) if (b,q)=1, 0 otherwise.
- [p. 144] Set b=an, multiply by Λ(n)e(nβ) and sum n<=X: S(α)=(1/φ(q))sum_χ τ(conj χ)χ(a)ψ(X,χ,β)+O(sum_(n<=X,(n,q)>1)Λ(n)).
(18.32) S(α)-(µ(q)/φ(q))V(β)=(1/φ(q))sum_χ τ(conj χ)χ(a)ψ'(X,χ,β)+O((log qX)^2).
- Lemma 18.12 and |τ(χ)|<=sqrt(q) => <<q^(1/2)(X^(1/2)+|β|^(1/2)X)(log X)^2<<(q^(1/2)X^(1/2)+Q^(-1/2)X) as printed, since |β|<=1/(qQ). [note: printed second bound omits logarithm and has unmatched parenthesis.]
(18.33) S(α)-W(α)<<X^(3/4)(log X)^2 uniformly in α.
- Parseval: int_0^1|S|^2=sum_(n<=X)Λ(n)^2<<X log X. Also int_0^1|W|^2<<sum_(q<=Q)φ(q)^(-2)sum_(a=1..q,(a,q)=1)int_0^1 min(X^2,||β||^(-2))dβ<<X sum_(q<=Q)φ(q)^(-1)<<X log X.
- By (18.33), int_0^1|S^2-W^2|^2<<X^(3/2)(log X)^4 int_0^1|S+W|^2<<X^(5/2)(log X)^5 => (18.30).

#### [p. 144-145] Possible improvements to Theorem 18.7
- Expect cancellation in χ-sum (18.32), and stronger bound than Lemma 18.12. Expected S(α)-W(α)<<X^(1/2+ε) uniformly would imply
(18.34) sum_(n<=X)(ψ_2(n)-S_2(n)n)^2<<X^(2+ε).
- Orthogonality in (18.32) yields
(18.35) sum_(a=1..q,(a,q)=1)|S(a/q+β)-(µ(q)/φ(q))V(β)|^2<<q(log xQ)^4+(1/φ(q))sum_χ|τ(χ)|^2|ψ'(X,χ,β)|^2.
- Lemma 18.12 bounds this by
(18.36) <<(qX+q|β|X^2)(log qX)^4.
- For |β|<=q^(-1)X^(-1/2), q<=X^(1/2), uniformly <<X^(3/2)(log X)^4, rather than X^2(log X)^4 from individual (18.33).
- For (a,q)=1, a/q+β in M(q,a) iff -1/(q(q+q'))<=β<=1/(q(q+q'')) (source includes right endpoint here). Endpoints depend on a; enlarge to M*(q,a)=(a/q-1/(qQ),a/q+1/(qQ)).
- Thus int_0^1|W(S-W)|^2<=sum_(q<=Q)φ(q)^(-2)sum_(a=1..q,(a,q)=1)int_(-1/(qQ))^(1/(qQ)) |V(β)|^2|S(a/q+β)-(µ(q)/φ(q))V(β)|^2 dβ.
- [p. 146] (18.36) => <<sum_(q<=Q)φ(q)^(-2)int_0^1 min(X^2,β^(-2))(qX+qβX^2)(log X)^4 dβ<<X^2(log X)^5 sum_(q<=Q)qφ(q)^(-2).
(18.37) int_0^1|W(α)(S(α)-W(α))|^2 dα<<X^2(log X)^6.
- To improve Theorem 18.7 it suffices to improve bound for int_0^1|S(S-W)|^2, or equivalently int_0^1|S-W|^4. These estimates remain to be established.

#### [p. 146] Corollary 18.14
- Integrate (18.35) and use Theorem 18.13.

#### [p. 146] Theorem 18.13
- δX<=1: Lemma 18.12 suffices. Assume δX>=1; can assume δ<=1 since int_0^1|ψ'(X,χ,β)|^2dβ<<X log X (Parseval).
- Lemma 18.10 gives int_(-δ)^δ|ψ'|^2<<int_(-δ)^δ |sum_(|γ|<=X^2) I(β,γ)|^2 dβ+δ(log qX)^4.
- For |γ|>=10δX, Lemma 18.11 => I(β,γ)<<X^(1/2)/|γ|. [p. 147] Thus int_(-δ)^δ|sum_(10δX<|γ|<=X^2)I(β,γ)|^2 dβ<<δX(log qX)^4 by zero count.
- For |γ|<=10δX, int_(-δ)^δ|sum I|^2<=int_(-inf)^inf|sum_(|γ|<=10δX)int_2^X e(βx)x^(-1/2+iγ)dx|^2 dβ=int_2^X|sum_(|γ|<=10δX)x^(iγ)|^2 dx/x by Plancherel.
- x=e^y. For T>=1, int_Y^(Y+1)|sum_(|γ|<=T)exp(iγy)|^2dy<<sum_(|γ|,|γ'|<=T)min(1,1/|γ-γ'|). For given γ, inner sum <<(log qT)^2 by Theorem 10.17; number of γ <<T log qT => <<T(log qT)^3.
- Take T=10δX, sum over <<log X intervals in y => int_(-δ)^δ |sum_(|γ|<=10δX)I(β,γ)|^2 dβ<<δX(log qX)^4; combine.

#### [p. 147] 18.3.1 Exercises (statements, proofs not supplied)
1. M(q,a),M*(q,a) as in proof of (18.37). (a) Show if a/q,a'/q' neighbors in F_Q then M*(q,a),M*(q',a') overlap. (b) If neighbors, a/q not in M*(q',a'). (c) Every α in at least one, at most two arcs M*(q,a).
2. [p. 148] (a) Introduce appropriate weights before expansion/integration to show int_Y^(Y+1)|sum_(|γ|<=T)exp(iγy)|^2dy<<T(log qT)^2, γ imaginary parts of zeros of L(s,χ), χ mod q. (b) In proof of Theorem 18.13, show int_(-δ)^δ|sum_(|γ|<=10δX)I(β,γ)|^2 dβ<<δX(log qX)^3.

### [p. 148] 18.4 A lower bound for the error term

#### [p. 148] Theorem 18.15
- Lemma 18.6 => sum_(N<n<=2N)(n+1)^2(S_2(n)-S_2(n,Q))^2 r^(2n)<<Q^(-2)r^(2N)N^3(log N)^3. Put N=2^k R, sum over k: sum_(n>=1)(n+1)^2(S_2(n)-S_2(n,Q))^2 r^(2n)<<Q^(-2)R^3(log R)^3.
- [p. 149] sum_(n>=1)S_2(n)^2 r^(2n)<<R, hence sum_(n>=1)(S_2(n)n-S_2(n,Q)(n+1))^2 r^(2n)<<Q^(-2)R^3(log R)^3.
- Take Q=R^κ, 1/2<κ<1. Text says suffices to prove sum_(n>=1)(ψ_2(n)-S_2(n,Q)(n+1))^2>>R^2(log R)^2. [note: missing factor r^(2n) in this display; the preceding and theorem's sums are weighted, and following Parseval identity uses radial weights.]
- By Parseval LHS=T_2, where T_k=int_0^1|S(α)^2-sum_(q<=Q)(µ(q)^2/φ(q)^2)sum_(a=1..q,(a,q)=1)(1-r e(α-a/q))^(-2)|^k dα, S(α)=sum_(n>=1)Λ(n)r^n e(nα).
- Cauchy T_2>=T_1^2. Triangle inequality as printed: T_1>=int_0^1|sum_(n>=1)Λ(n)r^n e(nα)|dα-sum_(q<=Q)(µ(q)^2/φ(q)^2)sum_(a=1..q,(a,q)=1)int_0^1|1-r e(α-a/q)|^(-2)dα=sum_(n>=1)Λ(n)^2 r^(2n)-sum_(q<=Q)(µ(q)^2/φ(q)^2)(1-r^2)^(-1).
- [note: first integral printed with modulus to power 1 rather than 2; resulting equality also omits φ(q) from a-sum, so denominator φ(q)^2 conflicts with stated evaluation below.]
- First sum=(1/2)R log R+O(R); sum over q=(1/2)R log Q+O(R) by Exercise 1.2.1.17. Hence T_1>=(1/2)R log(R/Q)+O(R)>>R log R as stated. Thus T_2>>R^2(log R)^2.
- [note: Parseval for T_2 includes coefficient at n=0 in approximate series, while theorem sum begins n=1; source does not explicitly discuss its contribution.]

#### [p. 148] Corollary 18.16
- Stated following Theorem 18.15; proof not separately supplied in source. [note: derivation from weighted to unweighted Ω bound not given separately in source.]

[p. 149] End of §18.4; resume §18.5 on p. 150.

### [p. 150] 18.5 Prime k-tuples

#### [p. 150] Heuristic for (18.38)
- S(α)=sum_(n<=X)Λ(n)e(nα), V(β)=sum_(n<=X)e(nβ). Positive integer h: sum_(n<=X-h)Λ(n)Λ(n+h)=int_0^1|S(α)|^2 e(hα)dα (orthogonality).
- Major/minor arcs as in Theorems 18.1,18.4. On M(q,a), by (18.22), |S(α)|^2=µ(q)^2|V(β)|^2/φ(q)^2+O(X^2 exp(-c sqrt(log X))).
- int_M|S|^2e(hα)dα=I(h)sum_(q<=P)J(q)+O(|M|X^2 exp(-c sqrt(log X))), I(h)=int_(-1/Q)^(1/Q)|V(β)|^2e(hβ)dβ=int_0^1|V(β)|^2e(hβ)dβ+O(Q)=X-h+O(Q), J(q)=µ(q)^2 c_q(h)/φ(q)^2.
- Theorem 4.1: c_(q1 q2)(h)=c_q1(h)c_q2(h) for coprime q1,q2; c_p(h)=p-1 if p|h, -1 otherwise. For squarefree q and h!=0, |c_q(h)|<=|h|, hence series absolutely convergent.
- [p. 151] S_2(h)=sum_q J(q)=prod_p(1+c_p(h)/(p-1)^2)=prod_(p|h)(1+1/(p-1)) prod_(p not dividing h)(1-1/(p-1)^2), zero for odd h.
- Missing step for (18.38): minor-arc bound int_m|S|^2dα=o(X) would suffice, compared with trivial int_m|S|^2<=int_0^1|S|^2=sum_(n<=X)Λ(n)^2~X log X.

#### [p. 151] Definition 18.1 and Conjecture 18.1
- If inadmissible, ν_p(h)=p for some p; for each n at least one n+h_j divisible by p, so for large n cannot all be prime. Conjectured converse.
- Translation preserves ν_p. [p. 152] ν_p<=k<p for p>k, so check only p<=k. If offsets in interval of length N, ν_p=k for p>N.

#### [p. 152] Theorem 18.17
- For p>k, ν_p<=k<p. For p<=k, p_j not ≡0 mod p for all j, so ν_p<=p-1<p.
- Quantitative PNT gives P_n=n log n+n loglog n+O(n), sufficient for diameter bound (more precise estimate Exercise 6.2.1.5).
- Recall §7.3: ρ(y)=limsup_(x->inf)(π(x+y)-π(x)); rho_bar(N)=max_M sum_(M<n<=M+N,p|n => p>N)1.
- ρ(N)<=rho_bar(N); the counted numbers form an admissible k-tuple, so Conjecture 18.1 implies equality for all positive N. Theorem 7.16: exists C>0 with rho_bar(N)>=π(N)+CN/(log N)^2 for all sufficiently large N. Theorem 3.3: rho_bar(N)<=2π(N)+O(N/(log N)^2) for N>=2.

#### [p. 152] Conjecture 18.2: singular-series derivation
- Normalize h=(0,h_1,...,h_(k-1)), text says 0<h_1<...<h_k [note: final index k instead of k-1], R(X,h)=sum_(n_0<=X-h_(k-1))Λ(n_0)Λ(n_0+h_1)...Λ(n_0+h_(k-1)).
- [p. 153] With α=(α_1,...,α_(k-1)), int_(T^(k-1)) S(α_1+...+α_(k-1))prod_(j=1..k-1)(S(-α_j)e(h_j α_j))dα=sum_(n_0,...,n_(k-1)<=X)prod_(i=0..k-1)Λ(n_i)prod_(j=1..k-1)int_T e((n_0-n_j+h_j)α_j)dα_j=R(X,h).
- Dirichlet simultaneous approximation (Lemma 15.10): for any α in T^(k-1), integer Q>=1, exists q with 1<=q<=Q^(k-1), ||qα_j||<=1/Q (1<=j<=k-1). Choose nearest integers a_j, so |α_j-a_j/q|<=1/(qQ); divide a_j,q by d=(a_1,...,a_(k-1),q), assume gcd=1.
- Heuristic major blocks q<=P=N^δ, |β_j|<=1/P, β_j=α_j-a_j/q. [note: N not defined locally; count parameter X.] Approximation S(α)~(µ(q)/φ(q))V(α-a/q) for small displacement and (a,q)=1; because c_q(a)/φ(q)=µ(q/(a,q))/φ(q/(a,q)), expect S(α_j)~(c_q(a_j)/φ(q))V(β_j) even when (a_j,q)>1.
(18.39) f(q;h)=sum_a^* (c_q(b)/φ(q)^k)prod_(j=1..k-1)(c_q(-a_j)e(a_j h_j/q)).
- Starred sum 1<=a_j<=q, (a_1,...,a_(k-1),q)=1. [note: b is printed without definition; the following expansion uses b=sum_j a_j.]
- [p. 154] S(h;P)=sum_(q<=P)f(q;h), J(P)=int_(|β_j|<=1/P) V(β_1+...+β_(k-1))prod_(j=1..k-1)(V(-β_j)e(h_jβ_j))dβ; expect R(X,h)~J(P)S(h;P).
- J(P) claimed within O(P^(-1+ε)) of integral over T^(k-1); latter=sum_(0<n_i<=X)prod_(j=1..k-1)int_T e((n_0+h_j-n_j)β_j)dβ_j=X-h_(k-1)+O(1). [note: error O(P^(-1+ε)) printed without X factor, not derived.]
- f(q;h) multiplicative in q. For r>1, c_(p^r)(a)=0 if (a,p)=1; at least one a_j coprime to p, hence f(p^r,h)=0. Thus supported on squarefree q.
- q=p: excluded term a=(p,...,p) would contribute 1. Sum without restriction then subtract 1. Numerator=sum_(1<=a_1,...,a_(k-1)<=p)c_p(b)prod_j(c_p(-a_j)e(a_j h_j/p))=sum_(n_0=1..p-1)prod_(j=1..k-1)(sum_(a_j=1..p)c_p(-a_j)e(a_j(n_0+h_j)/p)).
- [p. 155] Each inner sum=p-1-sum_(a_j=1..p-1)e(a_j(n_0+h_j)/p)=p-sum_(a_j=1..p)e(a_j(n_0+h_j)/p), equals p if h_j not ≡-n_0 mod p, else 0. Product p^(k-1) occurs p-1-ν'_p(h)=p-ν_p(h) times, else 0. Hence
(18.40) f(p;h)=(p-ν_p(h))p^(k-1)/(p-1)^k-1.
- Let D=prod_(i<j)(h_j-h_i). If p not dividing D then ν_p(h)=k, f(p;h)<<p^(-2), so absolute convergence:
(18.41) S(h)=sum_(q=1..inf)f(q;h)=prod_p(1+f(p;h))=prod_p(1-ν_p(h)/p)(1-1/p)^(-k).
(18.42) S(h)<<_k (loglog(3D))^k<<_k (loglog(3 max_j |h_j|))^k.
- Distinct offsets: if inadmissible, S(h)=0; if admissible, ν_p<=min(k,p-1), so 1-ν_p/p>=1/p for p<=k, >=1-k/p for p>k. Exists C(k)>0 such that admissible iff
(18.43) S(h)>C(k).
- [p. 156] Conjecture 18.2 follows as heuristic from singular integral and singular series; lack of suitable bounds off major blocks. Conjectured error <<X^(1/2+ε) with no secondary main terms. X real density, each 1+f(p;h) p-adic density; main term product over valuations of Q.

#### [p. 156] Theorem 18.18
- k=2: sum_(0<h_1,h_2<=H,h_1!=h_2)S(h_1,h_2)=2sum_(h_2=2..H)sum_(h_1=1..h_2-1)S_2(h_2-h_1)=2sum_(h_2=2..H)(h_2+O(log h_2))=H^2+O(H log H) by Exercise 18.3.1.5(d) as cited. [note: cited exercise appears to be 18.2.1(5d), as covered earlier.]
- For k>=3 use all h in Hcal since inadmissible contribute zero.
- [p. 157] f(1,h)=1, total H(H-1)...(H-k+1)=H^k+O(H^(k-1)). For p with ν_p(h)=k, |f(p;h)|<=C_k/p^2, otherwise <=C_k/p by (18.40). Set D=prod_(1<=i<j<=k)|h_j-h_i|<=H^(k(k-1)/2); |f(q;h)|<=q^(-2) C_k^ω(q)(D,q)<<_ε q^(ε-2)(D,q).
- Free Q>=1: sum_(q>Q)|f(q;h)|<<sum_(r|D)r sum_(q>Q,(D,q)=r)q^(ε-2)<<sum_(r|D)r^(ε-1)sum_(t>Q/r)t^(ε-2)<<Q^(ε-1)d(D). Hence
(18.44) sum_(q>Q)|f(q;h)|<<Q^(ε-1) H^ε.
(18.45) g(q;h)=φ(q)^k f(q;h).
- From (18.39), |g(q;h)|<=g*(q)=sum_(a,(a,q)=1)|c_q(a_1+...+a_(k-1))c_q(-a_1)...c_q(-a_(k-1))|, multiplicative and squarefree support.
- For p, at least two of -a_1-...-a_(k-1),a_1,...,a_(k-1) are nonmultiples of p. Exactly j divisible by p: each product (p-1)^j, at most binom(k,j)(p-1)^(k-1-j) such terms since linear dependence. [note: first enumeration in source says a_2,...,a_k and a_2+...+a_k rather than the a_1,...,a_(k-1) used elsewhere.]
- [p. 158] g*(p)<=2^k(p-1)^(k-1); g*(q)φ(q)^(-k)<<q^(ε-1). Repeated coordinates account for O(H^(k-1)) tuples, giving
(18.46) sum_(h in [1,H]^k minus Hcal)sum_(1<q<=Q)f(q;h)<<H^(k-1)sum_(1<q<=Q)q^(ε-1)<<H^(k-1)Q^ε.
- In (18.39) for q>1, at least two of a_1,...,a_(k-1),-sum a_i nonzero mod q. If two a_i nonzero, label b_1,b_2; remaining b_3,...,b_(k-1) and negative sum. If only one a_i nonzero, let b_1 that one, b_2=-sum a_i, and write another a_i=-b_1-b_2-s (mod q), s=sum remaining a_t. Summing over h and bounding two geometric sums gives
- sum_(h in [1,H]^k)g(q;h)<<H^(k-2)sum_(b_1=1..q-1)(|c_q(b_1)|/||b_1/q||) sum_(b_2=1..q-1)(|c_q(b_2)|/||b_2/q||) sum_(b in [1,q]^(k-3))|c_q(b_3)...c_q(b_(k-1))c_q(b_1+...+b_(k-1))|.
- Inner sum over b (for k=3 interpreted as |c_q(b_1+b_2)|) <=φ(q)(sum_(b=1..q)|c_q(b)|)^(k-3). Since |c_q(b)|<=(q,b), sum_(b=1..q)|c_q(b)|<=sum_(r|q)rφ(q/r)<=d(q)q.
- Similarly sum_(b=1..q-1)|c_q(b)|/||b/q||<=sum_(r|q)r sum_(a=1..q/r-1)||a/(q/r)||^(-1)<<d(q)q log q.
- Thus sum_(h in [1,H]^k)sum_(1<q<=Q) f(q,h)<<H^(k-2)Q^(1+ε). Combine with (18.44),(18.46), Q=H; main term as above.

#### [p. 159] 18.5.1 Exercises (statements, proofs not supplied)
1. (a) For inadmissible h, show number of nonnegative n with all n+h_j prime <=k. (b) If ν_p(h)=p and all h_i>=0, not all n+h_j prime when n>p.
2. k>=2, 1<q_1<...<q_k, none of q_j divisible by any prime p<=k. Show q_1,...,q_k admissible.
3. h_j=(2j-1)^2, j=1,...,k. Show h admissible.
4. h distinct nonnegative h_1,...,h_k is sf-admissible if no p has all residue classes mod p^2 represented. S(x;h)=#n<=x with n+h_j all squarefree. (a) For f squarefree indicator, show S(x;h)=sum_(n<=x)prod_j f(n+h_j), f(n)=sum_(d^2|n)µ(d). (b) 0<δ<1/(3k), y=x^δ, f(n;y)=sum_(d<=y,d^2|n)µ(d). Show for j=1,...,k, S(x;h)=T_j(x;y)+O(x^(1+ε)y^(-1)), T_j=sum_(n<=x)prod_(i=1..j)f(n+h_i;y)prod_(i=j+1..k)f(n+h_i).
- [p. 160] (c) d=(d_1,...,d_k) positive integers, d=prod d_j, d|r iff d_j|r_j for each j; d^2 tuple of squares, n+h tuple. ρ(d)=#solutions of d^2|n+h in n mod d^2 (scalar modulus). Show ρ(d)<=d^2 and T_k(x;y)=x sum_(d_1,...,d_k<=y)µ(d_1)...µ(d_k)ρ(d)/d^2+O(y^(3k)).
- (d) ν_p(h) counts classes mod p^2 among h_j. Suppose k=2. Show S(x;h)=x prod_p(1-ν_p(h)/p^2)+O(x^(1-δ)).
5. d,ρ(d),ν_p as preceding; ρ*(d)=#solutions of d^2|n+h mod lcm[d_1,...,d_k]^2. (a) Show ρ(d)=d^2 lcm[d_1,...,d_k]^(-2)ρ*(d), ρ*(d)<=1.
- (b) Show sum_(max d_j>y)(µ(d_1)...µ(d_k)/d^2)ρ(d)<<sum_(max d_j>y)µ(d_1)^2...µ(d_k)^2/[d_1,...,d_k]^2<<sum_(m>y)2^(kω(m))/m^2<<y^(ε-1); deduce T_k(x,y)=x sum_(m=1..inf)g(m)/m^2+O(xy^(ε-1)), g(m)=sum_(d,[d_1,...,d_k]=m)µ(d_1)...µ(d_k)ρ*(d).
- (c) For de=(d_1e_1,...,d_ke_k), [p. 161] if (d,e)=1 then ρ(de)=ρ(d)ρ(e).
- (d) Show g multiplicative supported on squarefree integers. (e) sum_(m>=1)g(m)/m^2=prod_p(1+g(p)p^(-2)). (f) 1+g(p)p^(-2)=1-ν_p(h)p^(-2).
- (g) (Pillai [1936]) Show S(x;h)=x prod_p(1-ν_p(h)/p^2)+O(x^(1-δ)); hence sf-admissible implies infinitely many n with n+h_j simultaneously squarefree.
6. Find minimal diameter max_(i,j)(h_j-h_i) of sf-admissible 20-tuples.

### [p. 161] 18.6 The distribution of primes in short intervals

#### [p. 161] Conjecture 18.3
- π(M;h)=#m in [1,M] with all m+h_j prime. For positive integers H,n, text writes sum_(m<=M)(π(m+h)-π(m))^n=sum_(m<=M)sum_(m<p_1,...,p_n<=m+H)1. [note: h rather than H in first expression.]
- Let k=#distinct p_i; partition {1,...,n} into k nonempty subsets S_j grouping equal primes, call common prime p(j). Order p(1)<...<p(k); set h_j=p(j)-m, 0<h_1<...<h_k<=H. {n;k} unordered partitions, k! orders.
- [p. 162] Thus RHS =
(18.47) sum_(k=1..n){n;k}k! sum_(0<h_1<...<h_k<=H)π(M;h)=sum_(k=1..n){n;k}sum_(0<h_1,...,h_k<=H, h_j distinct)π(M;h).
- Assume π(M;h)~S(h)M/(log M)^k uniformly for admissible h with 0<h_1<...<h_k<=H, k<=n, H<=C log M, C arbitrarily large constant. Let 0<λ<=C and H=floor(λ log M); then (18.47)~sum_(k=1..n){n;k} M/(log M)^k sum_(0<h_j<=H,h_j distinct)S(h)~m_n(λ)M by Theorem 18.18, where text prints
(18.48) m_k(λ)=sum_(k=1..n){n;k}λ^k.
[note: left index k instead of n, with k also bound summation variable; Conjecture 18.3 refers to m_n.]
- This suggests Conjecture 18.3 with interval length λ log m.

#### [p. 162] Conjecture 18.4
- m_n(λ) are moments of Poisson variable X with P(X=r)=exp(-λ)λ^r/r!, r=0,1,... (Exercise 4). Different distributions may share moments, but entire moment generating function ensures uniqueness. [p. 163] Poisson generating function entire (Exercise 5), hence suggested asymptotics in Conjecture 18.4.
- Constraint on r may relax gradually as M grows; dependence arithmetic. r=0 probability exp(-λ), extreme for large λ; long prime gaps more complicated.

#### [p. 163] Stirling numbers
- {0;0}=1, {n;0}=0 for n>0. Partition {1,...,n-1} into k-1 parts then add singleton {n}, or partition into k parts and add n to any part:
(18.49) {n;k}={n-1;k-1}+k{n-1;k}.
- First kind [n;k] counts permutations of n with k cycles, [n;k]=[n-1;k-1]+(n-1)[n-1;k].
- Factorial power x^underline(n)=x(x-1)...(x-n+1), x^underline(0)=1. Ordinary powers and falling factorial powers both polynomial bases (text lists 0,1,3 instead of 0,1,2,... for factorial powers); second kind converts ordinary powers into factorial powers, first kind vice versa.

#### [p. 163-164] 18.6.1 Exercises (statements, proofs not supplied)
1. (a) By inclusion-exclusion or otherwise, #surjections from n-element set to k-element set=sum_(j=0..k)(-1)^j binom(k,j)(k-j)^n. (b) Same count={n;k} k!. (c) Hence {n;k}=(1/k!)sum_(j=0..k)(-1)^j binom(k,j)(k-j)^n. (d) Why sum_(j=0..k)(-1)^j binom(k,j)(k-j)=0 for k>1? (e) Show {p;k}≡0 (mod p) for 1<k<p.
2. Induct using (18.49) to show
(18.50) sum_(k=0..n){n;k}x^underline(k)=x^n.
Hint: x*x^underline(k)=x^underline(k+1)+k x^underline(k).
3. (a) Integers q>n>=0, count n-tuples (a_1,...,a_n), 1<=a_i<=q. (b) With exactly k distinct values, count={n;k}q^underline(k). (c) Deduce sum_(k=0..n){n;k}q^underline(k)=q^n. (d) Both polynomials in q equal at infinitely many arguments, hence identical.
4. For X Poisson with parameter λ, [p. 165]
(18.51) E[X^n]=exp(-λ)sum_(r=0..inf)r^n λ^r/r!.
Use x=r in (18.50) or otherwise show E[X^n]=m_n(λ) from (18.48).
5. Moment generating function of X defined as sum_(n=0..inf)E[X^n]z^n/n!; use (18.51) to show sum_(n=0..inf)m_n(λ)z^n/n!=exp(-λ)exp(λ exp(z)).
6. Show sum_(k=1..n)k{n;k}x^underline(k)=x^(n+1)-x(x-1)^n.
7. X_1,...,X_k iid with P(X_j=a)=1/p for a=1,...,p; ν(X)=card{X_1,...,X_k}, values 1,...,k.
- (a) Show P(ν(X)=r)={k;r}p^underline(r)p^(-k), r=1,...,k. (b) Deduce E[1-ν(X)/p]=(1-1/p)^k. (c) Conclude E[(1-ν(X)/p)(1-1/p)^(-k)]=1.

### [p. 165] 18.7 Notes
- [p. 166] Earlier Goldbach exceptional-set bounds as reported: Vaughan (1975) E(X)<<X exp(-c sqrt(log X)); Montgomery–Vaughan (1975) E(X)<<X^(1-δ) for effectively computable δ>0; Chen–Liu (1989) δ=0.05, improved in Li (1999,2000), Lu (2010); Pintz (2023) announced intent to publish proof E(X)<<X^(3/4). These are source-era reports, not a claim of current best estimates.
- Gallagher (1976) proof of Theorem 18.18 uses product formula (18.41); identities for Stirling numbers in Graham–Knuth–Patashnik (1989). Historical attribution otherwise in Cites.
[p. 166-167] 18.8 References: bibliography excluded per protocol. [p. 168] Blank except running header.

### [p. 169] Chapter 19: The Large Sieve; 19.1 Trigonometric polynomials

(19.1) T(x)=sum_(n=M+1..M+N)c_n e(nx).
(19.2) ||x_r-x_s||>=δ whenever r!=s, δ>0.
- Seek bound for arbitrary coefficients:
(19.3) sum_(r=1..R)|T(x_r)|^2<=Δ sum_(n=M+1..M+N)|c_n|^2.
- For R=1, Cauchy:
(19.4) |T(x_1)|^2<=N sum_(n=M+1..M+N)|c_n|^2.
- [p. 170] Sharp by c_n=e(-nx_1), T(x_1)=N, hence Δ>=N. Also int_0^1 sum_(r=1..R)|T(x+r/R)|^2dx=R int_0^1|T(x)|^2dx=R sum_n|c_n|^2; some x has sum>=R sum_n|c_n|^2. R=floor(1/δ) gives spacing (19.2); Δ>=R>=1/δ-1. Let M_r=(x_r-δ/2,x_r+δ/2), disjoint mod 1 under (19.2) in nontrivial case.

#### [p. 170] Lemma 19.1
- For a<=x<=b, int_x^b f(u)du=[f(u)(u-b)]_x^b-int_x^b f'(u)(u-b)du=(b-x)f(x)-int_x^b f'(u)(u-b)du.
- [p. 171] Similarly int_a^x f(u)du=(x-a)f(x)-int_a^x f'(u)(u-a)du.
- Add: (b-a)f(x)=int_a^b f(u)du+int_a^x f'(u)(u-a)du+int_x^b f'(u)(u-b)dx (last differential dx as printed).
- Triangle: (b-a)|f(x)|<=int_a^b |f(u)|du+(x-a)int_a^x|f'(u)|du+(b-x)int_x^b |f'(u)|du. Both x-a,b-x<=b-a => (19.6).
- x=(a+b)/2, text says x-a=b-x=(a+b)/2, gives (19.5). [note: last expression should be half interval length, not midpoint; (19.5) itself uses correct coefficient.]

#### [p. 171] Lemma 19.2
- Apply Lemma 19.1 with f(x)=g(x)^2 on M_r: |g(x_r)|^2<=(1/δ)int_(M_r)|g(x)|^2dx+int_(M_r)|g(x)g'(x)|dx.
- Sum over disjoint arcs: sum_r |g(x_r)|^2<=(1/δ)int_0^1|g(x)|^2dx+int_0^1|g(x)g'(x)|dx. Cauchy yields statement. [note: with R=1 and δ>1 the arc is not injective modulo 1; Lemma 19.2/Thm 19.3 as printed allow arbitrary δ>0 and do not separately treat this case.]

#### [p. 172] Theorem 19.3
- U(x)=sum_(k=-K..K)b_k e(kx). Lemma 19.2 and Parseval give sum_r|U(x_r)|^2<=(1/δ)sum_k|b_k|^2+(sum_k|b_k|^2)^(1/2)(sum_k|2πikb_k|^2)^(1/2)<=(1/δ+2πK)sum_k|b_k|^2 since |2πik|<=2πK.
- Set K=floor(N/2), L=K+M+1, U(x)=T(x)e(-Lx), frequencies in [-K,K], |U|=|T|, 2K<=N => bound.
- Direct expansion of (19.3) LHS=sum_(m,n=M+1..M+N)c_m conj(c_n)sum_(r=1..R)e((m-n)x_r), difficult inner sum. By bilinear duality Theorem G.1, (19.3) equivalent to for arbitrary y_r:
(19.7) sum_(n=M+1..M+N)|sum_(r=1..R)y_r e(nx_r)|^2<=Δ sum_(r=1..R)|y_r|^2.
- [p. 173] Expand dual LHS=sum_(r,s=1..R)y_r conj(y_s)sum_(n=M+1..M+N)e(n(x_r-x_s)). Bound innermost via (16.4) => Δ<=N+O(δ^(-1)log δ^(-1)), good N coefficient but extra log from discontinuity of interval indicator. Smooth weight to improve.

#### [p. 173] Theorem 19.4
- R=1: (19.4) since δ<=1. R>=2 => δ<=1/2. I=[M+1,M+N], introduce w(n)>=χ_I(n) all integers. Dual LHS <=sum_(n in Z)w(n)|sum_r y_r e(nx_r)|^2. Suppose sum_n w(n)<inf; W(x)=sum_n w(n)e(nx), continuous period 1. Expand to sum_(r,s)y_r conj(y_s) W(x_r-x_s).
- [p. 174] Illustrative piecewise weight as printed, A>0: w(n)=0 for n<=M+1-A; (n-M-1+A)/A for M+1-A<=n<=M+1; 1 for M+1<=n<=M+N; (N+A-n)/A for N<=n<=N+A; 0 for n>=N+A. [note: right-hand endpoints lack M; definition overlaps inconsistently for general M.] W decays like inverse square, carefully choosing A≍1/δ gives Δ<=N+2/δ.
- Instead Theorem E.5 supplies w(n) with W(x)=0 if ||x||>=δ and W(0)=N-1+1/δ. By (19.2) all off-diagonal terms vanish, weighted dual form=W(0)sum_r|y_r|^2. Use duality.

#### [p. 174] Corollary 19.5
- Q=1: |T(1)|^2<=N sum_n|c_n|^2 by Cauchy. Q>=2: Farey fractions include 1/2,1/1; adjacent differ by <=1/2, so ||a/q-a'/q'||=|a/q-a'/q'|=|aq'-a'q|/(qq')>=1/(qq'). Take δ=1/Q^2 in Theorem 19.4, weaken by dropping -1.

#### [p. 174-175] 19.1.1 Exercises (statements, proofs not supplied)
1. T as (19.1). (a) int_0^1 sum_(q=1..Q)sum_(a=1..q,(a,q)=1)|T(x+a/q)|^2dx=(sum_(q<=Q)φ(q))sum_(n=M+1..M+N)|c_n|^2. (b) Deduce some x with sum_(q=1..Q)sum_(a=1..q,(a,q)=1)|T(x+a/q)|^2 dx ≳(3/π^2)Q^2 sum_n|c_n|^2. [note: dx printed on LHS although no integral.]
2. f complex-valued continuously differentiable, f(x)->0 as x->±inf. Show |f(x)|<=(1/2)int_(-inf)^inf|f'(u)|du for all real x, hence ||f||_inf<=(1/2)||f'||_1.
3. a>0, f continuously differentiable on [-a,a]. Show for -a<=x<=a, |f(x)-(1/(2a))int_(-a)^a f(u)du|<=int_(-a)^a|f'(u)|du.
4. f' continuous on [0,1]. (a) f(x)=int_0^1 f(u)du+int_0^x f'(u)u du+int_x^1 f'(u)(u-1)du for x in [0,1]. (b) max_(0<=x<=1)|f(x)|<=int_0^1|f(u)|du+int_0^1|f'(u)|du.
5. f(x,y) continuous derivatives through order 2 on [0,1]^2. (a) Show |f(x,y)|<=int_0^1 int_0^1 (|f(u,v)|+|f_1(u,v)|+|f_2(u,v)|+|f_12(u,v)|)du dv throughout square. (b) |f(1/2,1/2)|<=int_0^1 int_0^1 (|f(u,v)|+(1/2)|f_1(u,v)|+(1/2)|f_2(u,v)|+(1/4)|f_12(u,v)|)du dv.
[p. 176]
6. (a) If int_0^inf f(x)dx convergent improper Riemann integral, f'(x)->0 then f(x)->0 as x->inf. (b) If g(x)->0 and g''(x)->0 as x->inf then g'(x)->0.
7. x_1,...,x_R in T, δ>0, N_δ(x)=#r with ||x_r-x||<δ. (a) sum_(1<=r<=R,||x_r-x||<=δ/2)1/N_δ(x_r)<=1 for all x in T. [note: strict inequality in N_δ definition but weak in displayed sum can permit two points at distance exactly δ.] (b) M,N integers N>=1, T as (19.1); show sum_(r=1..R)|T(x_r)|^2/N_δ(x_r)<=(1/δ+πN)sum_n|c_n|^2 for all δ>0. (c) Includes Theorem 19.3.
8. µ nonnegative measure on T. (a) For T as (19.1), δ>0, show int_T |T(x)|^2dµ(x)<=(max_(x in T)µ((x-δ/2,x+δ/2)))(1/δ+πN)sum_n|c_n|^2. (b) Derive Theorem 19.3.
9. (P. J. Cohen, oral communication 1977) M,N integers N>=1, T (19.1), x_r spaced (19.2), δ>0; constants A,B and real f(N,δ) with N^(-1)sup_δ f(N,δ)->0 as N->inf, and for all choices sum_r|T(x_r)|^2<=(AN+Bδ^(-1)+f(N,δ))sum_n|c_n|^2.
- [p. 177] H positive integer, x_rh=(x_r+h)/H (1<=r<=R,0<=h<H); b_n=c_(n/H) when H|n, 0 otherwise; T*(x)=sum_(n=HN+H..HM+HN)b_n e(nx) (lower limit as printed). [note: expected lower limit HM+H, not HN+H for polynomial with original start M+1.]
- (a) Show min ||x_rh-x_sj||>=δ/H over distinct pairs (r,h),(s,j). (b) Show sum_(r=1..R)sum_(h=0..H-1)|T*(x)|^2<=Δ sum_n|c_n|^2, Δ=A(HN-H+1)+BH/δ+f(HN-H+1,δ/H). [note: T*(x) printed rather than T*(x_rh) in (b),(c).]
- (c) Show sum_(r=1..R)sum_(h=0..H-1)|T*(x)|^2=H sum_(r=1..R)|T(x_r)|^2. (d) Deduce sum_r|T(x_r)|^2<=(A(N-1)+Bδ^(-1))sum_n|c_n|^2.
10. δ>0, (19.2). For any y_r show exists θ in [-1,1] with sum_(n=M+1..M+N)|sum_(r=1..R)y_r e(nx_r)|^2=(N-1+θ/δ)sum_r|y_r|^2. [note: as printed, equality would bound form below by N-1-1/δ; compare intended two-sided inequality.]
11. T(x)=sum_(k=1..K)e(kRx), x_r=r/R for r=1,...,R. [p. 178] (a) Show N=KR-R+1 in (19.1). (b) Compute quantities in (19.2) as cited, show equality achieved. (c) (N-1)δ integer.
12. (Montgomery (1978)) M,N>=1 integers as printed, T (19.1); Q,X positive integers; Qcal set of X positive integers <=Q, Δ=Δ(N,Q,X) optimal constant in sum_(q in Qcal)sum_(a=1..q,(a,q)=1)|T(a/q)|^2<=Δ sum_n|c_n|^2 for arbitrary c_n and Qcal. Show Δ≍min(N+Q^2,X(N+Q)).
13. (Burgess (1971)) N_δ as in Exercise 7, points a/q, (a,q)=1, q in Qcal. (a) For δ=(QX)^(-1), show sum_(q in Qcal)sum_(a=1..q,(a,q)=1)N_δ(a/q)<<QX. (b) By Cauchy, (a), Exercise 7, sum_(q in Qcal)sum_(a=1..q,(a,q)=1)|T(a/q)|<<(QX(N+QX)sum_n|c_n|^2)^(1/2).
14. General bilinear matrix [e(λ_m µ_n)], separated real sequences -L/2<=λ_m<=L/2, |λ_m-λ_(m')|>=η>0 for m!=m'; 0<=µ_n<=M, |µ_n-µ_(n')|>=δ>0 for n!=n'. Seek Δ=Δ(L,η,M,δ) such that
(19.8) sum_n|sum_m x_m e(λ_m µ_n)|^2<=Δ^2 sum_m|x_m|^2
for all x_m.
- [p. 179] (a) S(µ)=sum_m x_m e(λ_m µ). Show sum_n|S(µ_n)|^2<=(1/δ)int_(-δ/2)^(M+δ/2)|S(µ)|^2dµ+int_(-δ/2)^(M+δ/2)|S(µ)S'(µ)|dµ.
- (b) Selberg majorant S_+(µ) (Theorem E.3) of indicator [a,b], Fourier transform supported in (-η,η), text says sum S_+(0)=b-a+1/η [note: intended Fourier value at zero]. For T(µ)=sum_m c_m e(λ_m µ), show int_a^b|T(µ)|^2dµ<=int_(-inf)^inf S_+(µ)|T(µ)|^2dµ=(b-a+1/η)sum_m|c_m|^2.
- (c) Deduce int_(-δ/2)^(M+δ/2)|S(µ)|^2dµ<=(M+δ+1/η)sum_m|x_m|^2, int_(-δ/2)^(M+δ/2)|S'(µ)|^2dµ<=π^2 L^2(M+δ+1/η)sum_m|x_m|^2.
- (d) Deduce (19.8) with Δ^2=(πL+1/δ)(M+δ+1/η). (e) Same bound replacing support intervals by [A,A+L],[B,B+M] any A,B. (f) #m<=1+L/η, hence |S(µ_1)|^2<=(1+L/η)sum_m|x_m|^2. If >=2 values n then δ<=M, so Δ^2<=(πL+1/δ)(2M+1/η).
- Selberg (1991, pp.221–224) alternative Δ^2=(L+1/δ)(M+1/η)+1+min(δL,ηM), speculates valid without last min term. Preissmann (1985) showed general failure of Δ^2=(L+1/δ)(M+1/η).

[p. 179] Section boundary: Exercise 19.1.1(14) and its following comment above complete §19.1; resume at §19.2 on this page. Progress line counts fully covered pages.

### [p. 179] 19.2 Mean square distribution in arithmetic progressions

[p. 180]
(19.9) Z(q,h)=sum_(M+1<=n<=M+N,n≡h (mod q))c_n.
- T(a/q)=sum_(h=1..q)Z(q,h)e(ah/q) by (19.1).
(19.10) sum_(a=1..q)|T(a/q)|^2=q sum_(h=1..q)|Z(q,h)|^2 (DFT Parseval, §4.1).
(19.11) Z=Z(1,0)=T(0)=sum_(n=M+1..M+N)c_n.

#### [p. 180] Lemma 19.6
- Expand LHS=q sum_h|Z(q,h)|^2-2 Re(conj(Z)sum_h Z(q,h))+|Z|^2=q sum_h|Z(q,h)|^2-|Z|^2. Apply (19.10),(19.11).

#### [p. 181] Theorem 19.7
- c_n=1 if n in Ncal, 0 otherwise. In Lemma 19.6 take q=p, sum p<=Q and use Corollary 19.5; nonzero classes mod prime are reduced classes. If Z>N^(1/2+ε), most Z(p,h) near Z/p for p<=N^(1/2).

#### [p. 181] Corollary 19.8
- Each p in Pcal contributes >=p*τp*(Z/p)^2=τZ^2 to LHS of Theorem 19.7, so τPZ^2<=(N+Q^2)Z. Trivial if Z=0, else cancel Z.

#### [p. 181-182] Distribution of n_2(p)
- n_2(p) prime: if n_2(p)=ab then (ab|p)=-1 implies (a|p)=-1 or (b|p)=-1. By quadratic reciprocity n_2(p)=2 iff p≡±3 (mod 8), asymptotically 1/2 of primes. n_2(p)=3 iff (2|p)=1,(3|p)=-1, i.e. p≡1 (mod 8) and (p|3)=-1 or p≡7 (mod 8) and (p|3)=1; proportion 1/4. Continuing, n_2(p)=p_k for asymptotically 2^(-k) of primes.
- Siegel–Walfisz (Corollary 11.19), modulus q=4 prod_(j=1..k)p_j<exp((1+ε)k log k), gives
(19.12) card{p<=x:n_2(p)=p_k}=li(x)/2^k+O(x exp(-c sqrt(log x))) for p_k<<loglog x.
- Brun–Titchmarsh (Theorem 3.9) gives
(19.13) card{p<=x:n_2(p)>=p_k}<<x/(2^k log x) uniformly for p_k<=(1/2)log x.
- If (19.13) extends further, suggests conjecture
(19.14) n_2(p)<=(1+o(1))(log p)loglog p
for large primes, stronger than GRH bound in Theorem 13.11.

#### [p. 182] Theorem 19.9
- Corollary 19.8 with N=Q^2, Ncal={n in [1,N]:p|n => p<(log Q/2)^a}, Pcal={p in (Q/2,Q]:n_2(p)>(log p)^a}. [note: source prints (log Q/2)^a, ambiguous between (log Q)/2 and log(Q/2).]
- Every prime factor of n in Ncal quadratic residue for p in Pcal, hence (n|p)=1. Thus Z(p,h)=0 for >=(p+1)/2 residue classes, take τ=1/2.
- Corollary 7.9: Z=N^(1-1/a+o(1)). Hence P<<N^(1/a+o(1))=Q^(2/a+o(1)); sum over Q=2^(-j)x, j=0,1,2,...

#### [p. 183] Theorem 19.10
- Vinogradov's hypothesis: n_2(p)<<_ε p^ε for all ε>0. To bound exceptions, Pcal={p:Q^(1/2)<p<=Q,n_2(p)>p^δ}, N=Q^2, Ncal={1<=n<=N: all prime factors <=N^(δ/4)}.
- As in 19.9, τ=1/2. Dickman (Theorem 7.2): Z>>_δ N, so P<<_δ 1 by Corollary 19.8. Sum over Q=x^(1/2^j), gives result.

#### [p. 183] Theorem 19.11
- (19.15) would imply n_2(p)<<p^(1/γ); restriction γ<1/δ expected. Remarks after Theorem 9.27: may take δ=1/(4 sqrt(e)), hence γ<4 sqrt(e)=6.59....
- By (19.12), p<=x with n_2(p)<=loglog x contribute asymptotic c(γ)π(x).
- If loglog x<p_k<=(1/2)log x, (19.13) bounds count with n_2(p)=p_k by <<2^(-k)π(x); sum over k yields o(π(x)).
- If (1/2)log x<p_k<=(log x)^C, (19.13) bounds count <<x exp(-c(log x)/loglog x).
- [p. 184] Max contribution of each such prime given as (log x)^C, hence o(π(x)) after multiplying. [note: printed bound lacks γ in exponent for γ>1.]
- If n_2(p)>(log x)^C, Theorem 19.9 gives count <x^(2/C+ε); individual contribution <x^(γ(δ+ε)); total <x^(γ(δ+ε)+2/C+ε). Since γδ<1 choose ε>0 small with γ(δ+ε)<=1-3ε. Take C=2/ε, contribution <x^(1-ε)=o(π(x)).

#### [p. 184] Lemma 19.12
- If Ncal={p:N^(1/2)<p<=N}, Q=N^(1/2), then Z(p,0)=0 for p<=Q, and Theorem 19.7 only gives Z<<N/(sum_(p<=Q)1/p)<<N/loglog N, worse than Selberg Theorem 3.3; aim to sum all squarefree q.
- Replace c_n by c_n e(nβ); deleted classes unchanged and T shifted, so (19.16) implies
(19.17) sum_(a=1..q,(a,q)=1)|T(a/q+β)|^2>=|T(β)|^2 prod_(p|q)δ(p)/(p-δ(p))
for all real β.
- [p. 185] Induct on number of distinct primes dividing q; q=1 trivial. q=p: Lemma 19.6 gives
(19.18) sum_(a=1..p-1)|T(a/p)|^2=p sum_(h=1..p)|Z(p,h)-Z/p|^2.
(19.19) p sum_(h in D(p))|Z(p,h)-Z/p|^2=p sum_(h in D(p))|Z/p|^2=|Z|^2 δ(p)/p.
- sum_(h in R(p))(Z(p,h)-Z/p)=Z-(p-δ(p))Z/p=δ(p)Z/p.
- Cauchy: δ(p)^2 |Z|^2/p^2<= (p-δ(p))sum_(h in R(p))|Z(p,h)-Z/p|^2; hence p times this sum >= δ(p)^2 |Z|^2/(p(p-δ(p))). Add (19.19), get p sum_(h=1..p)|Z(p,h)-Z/p|^2>=|T(0)|^2δ(p)/(p-δ(p)). By (19.18) this proves (19.16).
- For squarefree q=q_1 q_2, coprime q_i>1, CRT:
sum_(a=1..q,(a,q)=1)|T(a/q)|^2=sum_(a_1=1..q_1,(a_1,q_1)=1)sum_(a_2=1..q_2,(a_2,q_2)=1)|T(a_1/q_1+a_2/q_2)|^2.
- [p. 186] Apply (19.17) for q_2, β=a_1/q_1: >=sum_(a_1 reduced mod q_1)|T(a_1/q_1)|^2 prod_(p|q_2)δ(p)/(p-δ(p)). Apply (19.16) for q_1; multiply products to conclude.

#### [p. 186] Theorem 19.13
- Indicator coefficients, Lemma 19.12:
(19.20) Z^2 µ(q)^2 prod_(p|q)δ(p)/(p-δ(p))<=sum_(a=1..q,(a,q)=1)|T(a/q)|^2.
- Sum q<=Q, apply Corollary 19.5: Z^2 L<=(N+Q^2)Z; cancel Z if positive. Same estimate by Selberg Λ^2 method with Theorem E.5 to eliminate nondiagonal terms (Exercise 5).

#### [p. 187] Theorem 19.14
- For squarefree q and k in R(q), show
(19.22) sum_(h in R(q))c_q(h-k)=prod_(p|q)δ(p).
- Ramanujan sum c_q(n)=sum_(d|(q,n))dµ(q/d) (Theorem 4.1; text prints q_q(n)). LHS=sum_(d|q)dµ(q/d) sum_(h in R(q),h≡k (mod d))1. Fixed h (mod p) for p|d, otherwise p-δ(p) choices. Hence equals sum_(d|q)dµ(q/d)prod_(p|q/d)(p-δ(p))=prod_(p|q)(p-(p-δ(p)))=prod_(p|q)δ(p).
- [p. 188] Expand second RHS term of (19.21)=T_1-2 Re T_2+T_3:
  - T_1=sum_(a reduced mod q)|sum_(h in R(q))Z(q,h)e(ah/q)|^2=LHS (19.21).
  - T_2=conj(Z)/r(q) sum_(a reduced mod q)sum_(h,k in R(q)) Z(q,h)e(a(h-k)/q)=conj(Z)/r(q)sum_(h in R(q))Z(q,h)prod_(p|q)δ(p)=|Z|^2 prod_(p|q)δ(p)/(p-δ(p)) by (19.22), CRT, sum_h Z(q,h)=Z.
  - T_3=|Z|^2/r(q)^2 sum_(a reduced mod q)|sum_(h in R(q))e(ah/q)|^2=|Z|^2/r(q)^2 sum_(k in R(q))sum_(h in R(q))c_q(h-k)=|Z|^2/r(q)prod_(p|q)δ(p)=|Z|^2 prod_(p|q)δ(p)/(p-δ(p)) by (19.22).
- Combine T_i, giving identity and alternative proof of Lemma 19.12.

#### [p. 189] 19.2.1 Exercises (statements, proofs not supplied)
1. Qcal pairwise coprime positive integers <=Q, T as (19.1), Z(q,h) as (19.9). (a) Show sum_(q in Qcal)sum_(a=1..q-1)|T(a/q)|^2<=(N+Q^2)sum_(n=M+1..M+N)|c_n|^2. (b) sum_(q in Qcal)q sum_(h=1..q)|Z(q,h)-Z/q|^2<=(N+Q^2)sum_(n=M+1..M+N)|c_n|^2 (lower index M+! printed). (c) Includes Theorem 19.7.
2. R(p),δ(p) of Theorem 19.14. For squarefree q show sum_(h=1..q)(prod_(p|q,h in R(p))δ(p)/(p-δ(p)))^2=q prod_(p|q)δ(p)/(p-δ(p)). [note: displayed product restricted to h in R(p) with no factors for other p; identity as printed appears incomplete.]
3. (Montgomery 1968) T as (19.1), Z(q,h) as (19.9); f(a)=T(a/q) if (a,q)=1, else 0; fhat(h)=(1/q)sum_(a=1..q)f(a)e(-ah/q). (a) Show fhat(h)=(1/q)sum_(d|q)µ(q/d)d Z(d,h). (b) Deduce sum_(a=1..q,(a,q)=1)|T(a/q)|^2=(1/q)sum_(h=1..q)|sum_(d|q)µ(q/d)d Z(d,h)|^2.
4. w_± as Theorem E.5. If q<=1/δ, show sum_(n≡a (mod q)) w_±(n)=W_±(0)/q for all a (mod q).
[p. 190]
5. w_+,W_+ as Theorem E.5; f(x) polynomial with integral coefficients, δ(p) number of solutions of f(x)≡0 (mod p); λ_d real, λ_1=1, λ_d=0 for d>z. P positive squarefree integer.
- (a) Explain
(19.23) sum_(M+1<=n<=M+N,(f(n),P)=1)1<=sum_(n,(f(n),P)=1)w_+(n)<=sum_n w_+(n)(sum_(d|f(n),d|P)λ_d)^2.
- (b) If q squarefree, q<=1/δ, show sum_(n,q|f(n))w_+(n)=W_+(0)δ(q)/q, δ(q)=prod_(p|q)δ(p).
- (c) Explain may assume δ(p)>0 for p|P. (d) Put δ=z^(-2), show RHS (19.23)=
(19.24) (N-1+z^2)sum_(d_1,d_2|P,d_i<=z,i=1,2)(λ_(d_1)δ(d_1)/d_1)(λ_(d_2)δ(d_2)/d_2)(d_1,d_2)/δ((d_1,d_2)).
- (e) g(q)=prod_(p|q)(p-δ(p))/δ(p); for squarefree q show sum_(d|q)g(d)=q/δ(q).
- (f) RHS (19.24)=
(19.25) (N-1+z^2)sum_(q|P,q<=z)g(q)y_q^2,
where
(19.26) y_q=sum_(d,q|d|P,d<=z)λ_dδ(d)/d.
[p. 191]
- (g) Show
(19.27) λ_d=(d/δ(d))sum_(q,d|q|P,q<=z)µ(q/d)y_q.
- (h) Show y_q real, y_q=0 if q>z, sum_(q|P,q<=z)µ(q)y_q=1. (i) Show these configurations of y_q correspond bijectively to admissible λ_d.
- (j) Show sum in (19.25)=sum_(q|P,q<=z)g(q)(y_q-µ(q)/(g(q)L))^2+1/L, L=sum_(q|P,q<=z)µ(q)^2/g(q).
- (k) y_q=µ(q)/(g(q)L) admissible; deduce card{n in [M+1,M+n]:(f(n),P)=1}<=(N-1+z^2)/L. [note: endpoint printed M+n not M+N.]
- (l) For each prime p|P choose D(p) of δ(p) classes. Show exists polynomial f(x) with f(x)≡0 (mod p) iff x in D(p), for p|P.
- Artin's conjecture: for given integer a!=-1,0,1 not a perfect square, infinitely many primes with a primitive root, quantitatively N_a(x)~A(a)x/log x. [p. 192] Artin 1927 constant corrected by Heilbronn; Hooley (1967) proved adjusted conjecture conditional on RH for Dedekind zeta functions of a certain family of Galois number fields.
6. (Gallagher 1967) (a) Odd prime p has φ(p-1) primitive roots. (b) Use Siegel–Walfisz and Brun–Titchmarsh to show sum_(p<=X)φ(p-1)/(p-1)=c li x+O(X(log X)^(-A)) for X>=2, c=prod_p(1-1/(p(p-1))). [note: lowercase x in main term, X in limit/error as printed.] (c) In Theorem 19.7 choose Ncal={1<=n<=sqrt(N):n not primitive root mod p for any p<=N}, Q=floor(sqrt(N)). Show sum_(h=1..p)(Z(p,h)-Z/p)^2>=Z^2 φ(p-1)/p for all p<=Q as printed. [note: printed LHS sum without factor p; text inequality uses RHS /p rather than /p^2.] (d) Conclude card Ncal<<sqrt(N)log N. Includes squares, so >>sqrt(N). Vaughan (1973) improves via Theorem 19.13.
7. For prime p with (p,10)=1, (a) decimal expansion of 1/p periodic with least period h=order of 10 mod p. (b) Least period p-1 iff 10 primitive root mod p; first primes 7,17,19,23,29,47,...
8. If p,q primes, p=4q+1, show 2 primitive root mod p. Infinitely many such pairs conjectured, examples (13,3),(29,7),(53,13),(149,37).
[p. 193]
9. (Vaughan 1973) Erdős (1947) conjectured 7,15,21,45,75,105 only n such that n-2^k prime for every positive integer k for which expression positive. E(N)=count such n<=N. Prove for some c>0, E(N)<<N exp(-c(log N)loglog N/loglog N). [note: numerator and denominator both loglog N in printed display.]
10. k>=2, distinct nonnegative admissible h_1,...,h_k (Definition 18.1), ν_p(h) #different classes mod p among h; N in N, R(N;h)=#n<=N with all n+h_j prime.
- (a) Q>=1: R(N;h)<=(N+Q^2)/L(Q)+O_k(Q), L(Q)=sum_(q<=Q)µ(q)^2 prod_(p|q)ν_p(h)/(p-ν_p(h)).
- (b) Q>=3: L(Q)=(log Q)^k/(k! S(h))+O_h((log Q)^(k-1)), S(h) as (18.41).
- (c) N>=3: R(N;h)<=2^k k! S(h) N/(log N)^k+O_h(N loglog N/(log N)^(k-1)).
11. (Gallagher 1971, larger sieve) Integers Q>=1,N>=1,M, c_n nonnegative real with c_n>0 only for M+1<=n<=M+N. Z(q,h)=sum_(n≡h (mod q))c_n, Z=Z(1,0); A_q residue-class set with Z(q,h)=0 for h not in A_q, r(q)=card A_q.
- (a) If r(q)!=0, prove sum_(h in A_q)(Z(h,q)-Z/r(q))^2=sum_(h in A_q)Z(q,h)^2-Z^2/r(q). [note: Z(h,q) instead of Z(q,h) printed in LHS.]
[p. 194]
- (b) Qcal finite set of prime powers q with r(q)!=0. Group n_1,n_2 in [M+1,M+N] by difference and show sum_(q in Qcal)Λ(q)sum_(h in A_q)Z(h,q)^2=sum_(n_1,n_2)c_(n_1)c_(n_2)sum_(q in Qcal,q|n_2-n_1)Λ(q).
- (c) sum_(n_1!=n_2)c_(n_1)c_(n_2)sum_(q in Qcal,q|n_2-n_1)Λ(q)<=(Z^2-sum_n c_n^2)log N.
- (d) Deduce sum_(q in Qcal)Λ(q)sum_(h in A_q)Z(q,h)^2<=(Z^2-sum_n c_n^2)log N+sum_n c_n^2 sum_(q in Qcal)Λ(q), hence 0<=(Z^2-sum_n c_n^2)log N+sum_n c_n^2 sum_(q in Qcal)Λ(q)-Z^2 sum_(q in Qcal)Λ(q)/r(q).
- (e) Conclude Z^2<=(sum_(q in Qcal)Λ(q)-log N)/(sum_(q in Qcal)Λ(q)/r(q)-log N)*sum_(n=M+1..M+N)c_n^2 if denominator positive; when every c_n=0 or 1, Z<=same ratio.
12. Ncal={1<=n<=N:n quadratic or zero residue mod every prime p<=sqrt(N)}. Show card Ncal<<sqrt(N); best possible since contains squares <=N.
13. (Vaughan 2014) For n in N, prove number R(n) of positive-integer solutions x^3+y^2=n is <<n^(1/6).

### [p. 195] 19.3 Character sums

(19.28) S(χ)=sum_(n=M+1..M+N)c_n χ(n).

#### [p. 195] Lemma 19.15
- For primitive χ mod q (Theorem 9.7), all n:
(19.30) τ(conj χ)χ(n)=sum_(a=1..q)conj(χ(a))e(an/q).
- Multiply c_n and sum: τ(conj χ)S(χ)=sum_(a=1..q)conj(χ(a))T(a/q). Since |τ(conj χ)|=sqrt(q) for primitive χ, q sum_χ^* |S(χ)|^2=sum_χ^*|sum_a conj(χ(a))T(a/q)|^2<=sum_χ |sum_a conj(χ(a))T(a/q)|^2=φ(q)sum_(a=1..q,(a,q)=1)|T(a/q)|^2 by orthogonality (4.14).

#### [p. 196] Theorem 19.16
- Sum Lemma 19.15 over q<=Q, use Corollary 19.5.

#### [p. 196] 19.3.1 Exercises (statements, proofs not supplied)
1. s(n) largest squarefree divisor. (a) For squarefree n show 1/φ(n)=(1/n)prod_(p|n)(1+1/p+1/p^2+...)=sum_(m>0,s(m)=n)1/m. (b) sum_(n<=x)µ(n)^2/φ(n)=sum_(m>0,s(m)<=x)1/m. (c) Above >=sum_(m<=x)1/m. (d) Riemann sum => sum_(n<=x)µ(n)^2/φ(n)>=log x. (e) (van Lint & Richert 1965) For positive integer q, sum_(n<=x)µ(n)^2/φ(n)<=(sum_(d|q)µ(d)^2/φ(d))(sum_(m<=x,(m,q)=1)µ(m)^2/φ(m)).
[p. 197] (f) Deduce sum_(m<=x,(m,q)=1)µ(m)^2/φ(m)>=(φ(q)/q)log x.
2. (Bombieri & Davenport 1968) Theorem 9.5: (19.30) for all χ mod q if (n,q)=1.
- (a) c_n=0 when (n,q)>1: show sum_χ |τ(χ)|^2|S(χ)|^2=φ(q)sum_(a=1..q)^*|T(a/q)|^2 (star over reduced residues here).
- (b) c_n=0 when n has prime factor <=Q: show sum_(q<=Q)(1/φ(q))sum_χ |τ(χ)|^2|S(χ)|^2<=(N+Q^2)sum_(n=M+1..M+N)|c_n|^2.
- (c) c_n=0 for (n,q)>1, χ mod q induced by primitive χ* mod d: show S(χ)=S(χ*).
- (d) Theorem 9.10: τ(χ)=τ(χ*)µ(q/d)χ*(q/d) if (q/d,d)=1, else 0; Theorem 9.7: |τ(χ)|=sqrt(q) for primitive χ. For coefficients of (b), show sum_(q<=Q)(q/φ(q))(sum_χ^*|S(χ)|^2)(sum_(k<=Q/q,(k,q)=1)µ(k)^2/φ(k))<=(N+Q^2)sum_n|c_n|^2.
- (e) Same coefficients: sum_(q<=Q)log(Q/q)sum_χ^*|S(χ)|^2<=(N+Q^2)sum_n|c_n|^2.
- (f) Ncal={n in [M+1,M+N]:(n,q)=1 for all q<=Q}, Z=card Ncal. Show Z^2 log Q+sum_(1<q<=Q)log(Q/q)sum_χ^*|sum_(n in Ncal)χ(n)|^2<=(N+Q^2)Z.
- (g) M=0, Q=N^(1/2)/log N, c_p=log p for sqrt(N)<p<=N, c_n=0 otherwise. [p. 198] sum_(n=1..N)|c_n|^2=N log N+O(N); first term LHS ~(1/2)N^2 log N. If exceptional real χ_1 with conductor q_1<N^ε exists, it also contributes ~(1/2)N^2 log N, hence all other primitive χ contribute o(N^2 log N).
3. (Erdős & Shapiro 1957) Primitive χ mod q.
- (a) Show sum_(m=1..q)χ(m+n_1)conj(χ(m+n_2))=c_q(n_1-n_2) (4.5; use Corollary 9.8).
- (b) For arbitrary b_n, sum_(m=1..q)|sum_(n=1..q)b_n χ(m+n)|^2=sum_(a=1..q,(a,q)=1)|sum_(n=1..q)b_n e(an/q)|^2.
- (c) Show RHS
(19.31) <=q sum_(n=1..q)|b_n|^2.
- (d) |sum_(m=1..q)sum_(n=1..q)a_m b_n χ(m+n)|<=sqrt(q)(sum_(m=1..q)|a_m|^2)^(1/2)(sum_(n=1..q)|b_n|^2) for arbitrary a_m,b_n.
- (e) Equality (19.31) if b_n=e(cn/q), (c,q)=1. (f) Equality also if b_n=χ(n). (g) Compare Exercise G.2.17.
4. (Norton 1972) Primitive χ mod q.
- (a) 1<=h<=q: show sum_(n=1..q)|sum_(m=1..h)χ(m+n)|^2=sum_(a=1..q,(a,q)=1)|sum_(n=1..h)e(an/q)|^2.
[p. 199]
- (b) Deduce LHS=qh-h^2-sum_(1<a<q,(a,q)>1)(sin(πah/q)/sin(πa/q))^2. Norton conjectured LHS<qh for all nonprincipal χ, proved Burgess (1975).
- (c) If χ nonprincipal mod p, 1<=h<=p, show sum_(n=1..p)|sum_(m=1..h)χ(m+n)|^2=ph-h^2.
5. q>1 integer, (b,q)=1, b of order h mod q. Show prod_χ (1-χ(b)z)=(1-z^h)^(φ(q)/h) for all z; hint Exercise 4.2.1.4(c).
6. χ mod q of order h. (a) For any integer a exactly φ(q)/h residue classes n have χ(n)=e(a/h). (b) Show prod_(n=1..q,(n,q)=1)(1-χ(n)z)=(1-z^h)^(φ(q)/h).

### [p. 199] 19.4 Maximal variants

#### [p. 200] Theorem 19.17
- By (E.28), R=ceil(log N/log 2):
T*(x_k)^2<=R sum_(r=1..R)sum_(s=0..2^(r-1)-1)|sum_(Ns/2^(r-1)<n<=Ns/2^(r-1)+N/2^r)c_n e(x_k)|^2 (as printed).
- Sum k: source LHS sum_(k=1..K)T(x_k)^2, RHS R sum_(r=1..R)sum_(s=0..2^(r-1)-1)sum_(k=1..K)|sum_(M+Ns/2^(r-1)<n<=M+Ns/2^(r-1)+N/2^r)c_n e(x_k)|^2.
- By Theorem 19.4, source gives <=R sum_(r=1..R)(N/2^r+δ^(-1))sum_(M+Ns/2^(r-1)<n<=M+Ns/2^(r-1)+N/2^r)|c_n|^2 <=sum_(r=1..R)(N/2^r+δ^(-1))sum_(n=M+1..M+N)|c_n|^2 <<(N log 2N+δ^(-1)(log 2N)^2)sum_n|c_n|^2.
- [note: first displays omit frequency n from e(nx_k); first omits shift M, second drops star on T; after Theorem 19.4 s-sum omitted and next inequality drops R. Also R=0 for N=1, whose case would be trivial separately. Final bound stated as printed.]

#### [p. 200-201] Carleson–Hunt inequality
- For f in L^1(T), fhat(n)=int_0^1 f(x)e(-nx)dx, s_N(f;x)=sum_(n=-N..N)fhat(n)e(nx), s*(f,x)=sup_(N>=1)|s_N(f;x)|.
- Kolmogorov (1926) exhibited L^1 f with s_N diverging at all x; Carleson (1966) s_N->f a.e. for f in L^2; Hunt (1968) for f in L^p, p>1, and ||s*(f)||_p<<_p||f||_p. For p=2 absolute C_H with
(19.32) int_0^1 max_(1<=K<=N)|sum_(n=1..K)a_n e(nx)|^2 dx<=C_H sum_(n=1..N)|a_n|^2
for arbitrary complex a_n.

#### [p. 201] Theorem 19.18
- S(x)=sum_(n=M+1..M+N)a_n e(nx). Multiplication by e(-Lx) leaves each partial sum's magnitude and maximizing length unchanged. Choose L so frequency interval subset [-N/2,N/2].
- Let K(x) maximize partial-sum modulus, common value S*(x)=|sum_(n=M+1..M+K(x))a_n e(nx)|. K(x) piecewise constant with at most finitely many jumps; S* continuous, differentiable except possibly at jumps.
- Lemma 19.2: sum_(r=1..R)|S*(x_r)|^2<=(1/δ)int_0^1|S*(x)|^2dx+(int_0^1|S*|^2dx)^(1/2)(int_0^1|(d/dx)S*|^2dx)^(1/2).
- (19.32), frequency shift: int_0^1|S*|^2dx<=C_H sum_(n=M+1..M+N)|a_n|^2.
- [p. 202] |(d/dx)|f(x)||<=|f'(x)| (text writes derivative with modulus placement as printed). For S*, derivative modulus <=|sum_(n=M+1..M+K(x))2πin a_n e(nx)|<=2π max_(1<=K<=N)|sum_(n=M+1..M+K)n a_n e(nx)|.
- (19.32): int_0^1|(d/dx)S*|^2dx<=4π^2 C_H sum_(n=M+1..M+N)|n a_n|^2<=π^2 N^2 C_H sum_(n=M+1..M+N)|a_n|^2 since |n|<=N/2. [note: first sum lower limit n=1 printed on p. 202.] Combine for result.

#### [p. 202] Theorem 19.19
- Multiplicativity and Cauchy in q,χ, followed by Theorem 19.16:
(19.34) sum_(q<=Q)(q/φ(q))sum_χ^*|sum_(m=1..M)sum_(n=1..N)a_m b_n χ(mn)|<=(sum_(q<=Q)(q/φ(q))sum_χ^*|sum_(m=1..M)a_mχ(m)|^2)^(1/2)(sum_(q<=Q)(q/φ(q))sum_χ^*|sum_(n=1..N)b_nχ(n)|^2)^(1/2)<<(M+Q^2)^(1/2)(N+Q^2)^(1/2)(sum_m|a_m|^2)^(1/2)(sum_n|b_n|^2)^(1/2).
- [p. 203] (E.26), Appendix E.4.1, for truncation:
sup_y|sum_(1<=m<=M,1<=n<=N,mn<=y)a_m b_n χ(mn)|<<int_(-T)^T |sum_(1<=m<=M,1<=n<=N)a_m b_n χ(mn)(mn)^(-it)|min(log MN,1/|t|)dt+(MN/T)sum_(1<=m<=M,1<=n<=N)|a_m b_n|.
- Last term <<M^(3/2)N^(3/2)/T*(sum_m|a_m|^2)^(1/2)(sum_n|b_n|^2)^(1/2) (Cauchy). Take T=(MN)^(3/2); int_(-T)^T min(log MN,1/|t|)dt<<log(T log 2MN). Apply (19.34) under integral with a_m m^(-it), b_n n^(-it) and sum over characters; yields (19.33) as stated.

#### [p. 203] 19.4.1 Exercises (statements, proofs not supplied)
1. (Uchiyama 1972) Arbitrary integers M,N>1,Q>1, complex a_n:
sum_(q<=Q)(q/φ(q))sum_χ^* max_(1<=ν<=N)|sum_(n=M+1..M+ν)a_nχ(n)|^2<<(Q^2(log N)^2+N log N)sum_(n=M+1..M+N)|a_n|^2.
2. C_H as (19.32): show sum_(q<=Q)(q/φ(q))max_(1<=K<=N)sum_χ^*|sum_(n=M+1..M+K)a_nχ(n)|^2<=C_H(πN+Q^2)sum_(n=M+1..M+N)|a_n|^2 for arbitrary complex a_n on interval.
[p. 204]
3. Show sum_(q<=Q)(q/φ(q))sum_χ^* max_(1<=K<=N)|sum_(n=M+1..M+K)a_nχ(n)|^2<<(N+Q^2)(log N)^2 sum_(n=M+1..M+N)|a_n|^2 for arbitrary complex a_n.

### [p. 204] 19.5 Notes
- Rényi (1948): every large even 2n can be written
(19.35) 2n=p+P_k,
P_k product of at most k primes.
- Rényi (1959) bound equivalent to (G.9) implies (G.7) in Theorem G.12. Choose vectors ϕ_r with coordinates χ_r(n), M<n<=M+N, χ_r primitive with conductor q<=Q. Pólya–Vinogradov (Theorem 9.18): Δ^2<<N+Q^3 log Q, hence
(19.36) sum_(q<=Q)sum_χ^* |sum_(n=M+1..M+N)c_nχ_r(n)|^2<<(N+Q^3 log Q)sum_(n=M+1..M+N)|c_n|^2.
- Barban (1963): zero-density estimate from (19.36), leading to
(19.37) sum_(q<=x^(a-ε))µ(q)^2 max_(h (mod q),(h,q)=1)|π(x;q,h)-li(x)/φ(q)|<<x(log x)^(-A)
with a=1/3; using Linnik (1960) sixth moment improved to a=3/8.
- [p. 205] Sift 2n-p, p<=2n; for (d,2n)=1 want π(2n;d,2n)≈li(2n)/φ(d) for most d. Levin (1963a,b) shows (19.35) holds for k=4 if (19.37) holds with a>=0.3058; k=3 if a>=0.401. Thus Barban gives k=4; Pan (1963) independently a=3/8,k=4; Wang (1960) GRH implies k=3.
- Roth (1965) replaces vectors by e(nx_r) on M<n<=M+N; near orthogonality when ||x_r-x_s|| large relative 1/N. Farey points order Q spaced >=1/Q^2, replaces Q^3 log Q by Q^2 log Q. Bombieri (1965) Q^2, leading to (19.37) with a=1/2 (previously GRH). Elliott–Halberstam (Conjecture 20.2) asserts a=1, not known in source for any a>1/2 even with GRH.
- Theorem 19.4 weaker bound N+δ^(-1) due to Montgomery–Vaughan (1973,1974); Cohen observation (Exercise 19.1.1(9)) deduces N-1+δ^(-1); Selberg proof in Montgomery (1978). Equality when (N-1)δ integer (Exercise 19.1.1(11)). Bombieri–Davenport (1969): when Nδ<=1/4, (19.3) holds with Δ=δ^(-1)(1+270(Nδ)^3).
- [p. 206] Larger sieve (Gallagher 1971) applied to density of squarefree values of polynomials (Hooley 1976,2009); notes refer to Exercise 19.2.9 [note: actual exercise in this source is 19.2.1(11)].
- For bounded measurable period-1 f, let Mf be maximal function (E.27). Montgomery (1982): if sum_(r=1..R)|f(x_r)|^2<=Δ(f,δ) whenever x_r well-spaced (19.2), [p. 207] then sum_(r=1..R)|Mf(x_r)|^2<=200Δ(f,δ). Thus (19.1), Theorem 19.4 imply
(19.38) sum_(r=1..R)|MT(x_r)|^2<=200(N+δ^(-1)-1)sum_(n=M+1..M+N)|c_n|^2.
- (19.34) and Theorem 19.19 are Lemmas 1 and 2 of Vaughan (1980).
[p. 207-211] 19.6 References: bibliography excluded per protocol. [p. 212] Blank except running header.

### [p. 213] 20.1 Averages of |ψ(x,χ)|

#### [p. 213] Theorem 20.1
- If Q^2>x, apply (19.33) with M=1,a_1=1,N=floor(x),b_n=Λ(n), and sum Λ(n)^2<<x log x. Suppose Q<=sqrt(x). Vaughan (17.6) with f(n)=χ(n): ψ(y,χ)=S_1+S_2+S_3+S_4.
[p. 214]
(20.2) S_1(y,χ)=sum_(n<=U)Λ(n)χ(n).
[note: the source omits the restriction n<=y in this display.]
(20.3) S_2(y,χ)<<(log UV)sum_(t<=UV)|sum_(r<=y/t)χ(rt)|.
(20.4) S_3(y,χ)<<(log y)sum_(k<=V)sup_w|sum_(w<=m<=y/k)χ(m)|.
(20.5) S_4(y,χ)=sum_(U<m<=y/V)b(m)sum_(V<k<=y/m)µ(k)χ(mk), b(m)<<log m.
- By (19.33), sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|sum_(M<m<=2M,U<m<=y/V)b(m)sum_(V<k<=y/m)µ(k)χ(mk)|<<(x+Qx M^(-1/2)+Qx^(1/2)M^(1/2)+Q^2 x^(1/2))(log x)^2.
- Sum over M=2^ℓ, U/2<=M<=x/V:
(20.6) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|S_4(y,χ)|<<(x+Qx U^(-1/2)+Qx V^(-1/2)+Q^2 x^(1/2))(log x)^3.
(20.7) S_2(y,χ)=sum_(t<=UV)=sum_(t<=U)+sum_(U<t<=UV)=S_2'(y,χ)+S_2''(y,χ).
- Treat S_2'' as S_4:
(20.8) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|S_2''(y,χ)|<<(x+Qx U^(-1/2)+Qx^(1/2)U^(1/2)V^(1/2)+Q^2 x^(1/2))(log x)^3.
- q=1: S_2'<<y(log U)^2. q>1: Pólya–Vinogradov (Theorem 9.18) gives S_2'<<q^(1/2)U(log qU)^2.
(20.9) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|S_2'(y,χ)|<<(x+Q^(5/2)U)(log Ux)^2.
[p. 215]
(20.10) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|S_3(y,χ)|<<(x+Q^(5/2)V)(log Vx)^2 by same argument.
(20.11) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|S_1(y,χ)|<<Q^2 U (trivial).
- Combine (20.6)-(20.11) => LHS (20.1)<<(x+Qx U^(-1/2)+Qx V^(-1/2)+Q^2 x^(1/2)+U^(1/2)V^(1/2)Qx^(1/2)+Q^(5/2)U+Q^(5/2)V)(log xUV)^3.
- Fixed UV: U=V optimal. For x^(1/3)<=Q<=x^(1/2) take U=V=x^(2/3)/Q; for 1<=Q<=x^(1/3) take U=V=x^(1/3). This yields (20.1).

#### [p. 215] 20.1.1 Exercises (statements, proofs not supplied)
1. π(x,χ),π(x;q,a),ϑ(x,χ),ϑ(x;q,a) as (11.20),(11.21).
- (a) Show |ψ(x,χ)-ϑ(x,χ)|<=ψ(x)-ϑ(x)<<x^(1/2).
- (b) sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|ϑ(y,χ)|<<(x+x^(5/6)Q+x^(1/2)Q^2)(log x)^3.
- (c) Show π(x,χ)=ψ(x,χ)/log x+int_2^x ψ(u,χ)/(u(log u)^2)du. [note: ψ rather than ϑ printed in identity for unweighted prime count.]
- (d) π(x,χ)<<(1/log x)sup_(x^(1/2)<=y<=x)|ψ(y,χ)|+x^(1/2).
- (e) sup_(y<=x)|π(y,χ)|<<(1/log x)sup_(y<=x)|ψ(y,χ)|+x^(1/2).
[p. 216] (f) If x>=2, sum_(q<=Q)(q/φ(q))sum_χ^* sup_(y<=x)|π(y,χ)|<<(x+x^(5/6)Q+x^(1/2)Q^2)(log x)^3.
2. Show sum_χ|sum_(n=M+1..M+N)c_nχ(n)|^2=φ(q)sum_(h=1..q,(h,q)=1)|sum_(n=M+1..M+N,n≡h (mod q))c_n|^2, sum over all χ mod q.
3. Show sum_χ|sum_(n=M+1..M+N)c_nχ(n)|^2<=(N+q)sum_(n=M+1..M+N)|c_n|^2.
4. Show sum_χ|sum_(m=1..M)sum_(n=1..N)a_m b_n χ(mn)|<=(M+q)^(1/2)(N+q)^(1/2)(sum_m|a_m|^2)^(1/2)(sum_n|b_n|^2)^(1/2).
5. Show sum_χ sup_y|sum_(1<=m<=M,1<=n<=N,mn<=y)a_m b_n χ(mn)|<<(M+q)^(1/2)(N+q)^(1/2)(sum_m|a_m|^2)^(1/2)(sum_n|b_n|^2)^(1/2)log 2MN.
6. If q>=x show sum_χ sup_(y<=x)|ψ(y,χ)|<<q x^(1/2)(log 2x)^(3/2).
7. (a) Show sum_χ sup_(y<=x)|sum_(M<m<=2M,U<m<=y/V)µ(m)sum_(V<k<=y/m)c(k)χ(mk)|<<(x+q^(1/2)x M^(-1/2)+q^(1/2)x^(1/2)M^(1/2)+q x^(1/2))(log x)^2. [note: c(k) not defined in exercise; printed µ(m)c(k) differs from b(m)µ(k) in (20.5).]
[p. 217] (b) Deduce sum_χ sup_(y<=x)|S_4(y,χ)|<<(x+q^(1/2)x U^(-1/2)+q^(1/2)x V^(-1/2)+q x^(1/2))(log x)^3.
- (c) S_2',S_2'' as (20.7): sum_χ sup_(y<=x)|S_2''(y,χ)|<<(x+q^(1/2)x U^(-1/2)+q^(1/2)x^(1/2)U^(1/2)V^(1/2)+q x^(1/2))(log x)^3.
- (d) If 1<q<=x, sum_χ sup_(y<=x)|S_2'(y,χ)|<<q^(3/2)U(log xU)^2.
- (e) If 1<q<=x, sum_χ sup_(y<=x)|S_3(y,χ)|<<q^(3/2)V(log x)^2.
- (f) If x>=2,q>1 conclude sum_χ sup_(y<=x)|ψ(y,χ)|<<(x+q^(1/6)x^(2/3)+q x^(1/2))(log 2x)^3.

### [p. 217] 20.2 The Bombieri–Vinogradov Theorem

For (a,q)=1,
(20.12) E(x;q,a)=ψ(x;q,a)-x/φ(q).
(20.13) E(x,q)=sup_(a,(a,q)=1)|E(x;q,a)|.
(20.14) E*(x,q)=sup_(y<=x)E(y,q).

#### [p. 218] Context for Theorem 20.2 and Conjectures 20.1–20.2
- Constant in (20.15) ineffective (Siegel–Walfisz). For Qcal={q<=Q:E*(x,q)>x/(φ(q)(log x)^B)}, φ(q)<=q => card Qcal<<Q^2 x^(-1/2)(log x)^(B+4) as stated, o(Q) if x^(1/2)(log x)^(-A)<=Q=o(x^(1/2)(log x)^(-B-4)).
- (11.22): ψ(x;q,a)=(1/φ(q))sum_χ conj(χ(a))ψ(x,χ). Under GRH Theorem 13.7 gives ψ(x,χ)=E_0(χ)x+O(x^(1/2)(log x)(log qx)). Set ψ'(x,χ)=ψ(x,χ)-E_0(χ)x.
(20.16) ψ(x;q,a)-x/φ(q)=(1/φ(q))sum_χ conj(χ(a))ψ'(x,χ).
(20.17) E(x,q)<=(1/φ(q))sum_χ|ψ'(x,χ)|.
(20.18) E(x,q)<<x^(1/2)(log x)^2 on GRH, Corollary 13.8.
- Brun–Titchmarsh (Theorem 3.9): E(x,q)<<x/φ(q) if q<=x^(1-δ).
- [p. 219] (20.18) worse than trivial for q>x^(1/2)/log x because no cancellation over χ in (20.16) retained. On GRH RMS E(x;q,a)<<x^(1/2)φ(q)^(-1/2)(log x)^2 when q<=x by Corollary 13.10; motivates Conjecture 20.1 and averaged Conjecture 20.2.

#### [p. 219] Theorem 20.2
- By (20.17), E*(x,q)<=(1/φ(q))sum_χ sup_(y<=x)|ψ'(y,χ)|.
- χ mod q induced by primitive χ* mod d, d|q:
(20.19) ψ'(y,χ*)-ψ'(y,χ)=sum_(p|q)sum_(k,p^k<=y)χ*(p)^k log p<<sum_(p|q)log y=ω(q)log y<<(log qy)^2.
- Hence sum_(q<=Q)E*(x,q)<<sum_(d<=Q)sum_(χ* mod d)(sup_(y<=x)|ψ'(y,χ*)|+O((log Qx)^2))sum_(q<=Q,d|q)1/φ(q).
- Write q=dm, φ(dm)>=φ(d)φ(m). [p. 220] sum_(m<=y)1/φ(m)<=sum_(m,p|m=>p<=y)1/φ(m)=prod_(p<=y)(1+1/(p-1)+1/(p(p-1))+...)=prod_(p<=y)(1+p/(p-1)^2)=prod_(p<=y)(1-1/p)^(-1)(1+1/(p(p-1)))<<log 2y by Mertens (Theorem 2.7(e)); alternatives (2.32) κ=1 plus integration by parts, Exercise 2.1.1.13(d).
(20.20) sum_(q<=Q,d|q)1/φ(q)<=(1/φ(q))sum_(m<=Q/d)1/φ(m)<<(1/φ(d))log(2Q/d).
[note: middle denominator φ(q) printed instead of φ(d), as derived just above.]
- Error from replacing χ with χ* totals <<Q(log Qx)^2, counting all characters per modulus. Thus
(20.21) sum_(q<=Q)E*(x,q)<<Q(log Qx)^2+sum_(q<=Q)(log(2Q/q)/φ(q))sum_χ^* sup_(y<=x)|ψ'(y,χ)|.
- Q_1=(log x)^(A+1). For Q_1<=U<=Q, primitive χ with U<q<=2U nonprincipal, Theorem 20.1 bounds block of sum in (20.21) by <<(log(4Q/U)/U)sum_(U<q<=2U)(q/φ(q))sum_χ^* sup_(y<=x)|ψ(y,χ)|<<(x/U+x^(5/6)+x^(1/2)U)(log x)^3 log(4Q/U).
- Sum U=2^k Q_1:
(20.22) sum_(Q_1<q<=Q)(log(2Q/q)/φ(q))sum_χ^* sup_(y<=x)|ψ'(y,χ)|<<xQ_1^(-1)(log x)^4+x^(5/6)(log x)^5+x^(1/2)Q(log x)^3<<x^(1/2)Q(log x)^3 since Q>=x^(1/2)(log x)^(-A).
- q<=Q_1: Siegel–Walfisz Corollary 11.18 gives sup_(y<=x)|ψ'(y,χ)|<<x exp(-c_1 sqrt(log x)). Sum over q<=Q_1, primitive χ and log(2Q/q)/φ(q) weights => <<x exp(-c_2 sqrt(log x))<<x^(1/2)Q(log x)^3.
- [p. 221] Combine with (20.22) in (20.21) for (20.15).

#### [p. 221] Corollary 20.3
- ψ(y;q,a)-ϑ(y;q,a)<=ψ(y)-ϑ(y)<<y^(1/2); hence |ϑ(y;q,a)-y/φ(q)|<<E(y;q,a)+y^(1/2) as printed. [note: absolute value of E required in this pointwise inequality.]
- E_ϑ*(x,q)<<E*(x,q)+x^(1/2); (20.23) follows from Theorem 20.2.
- π(y;q,a)=int_(2-)^y (1/log u)dϑ(u;q,a)=li(y)/φ(q)+int_(2-)^y (1/log u)d(ϑ(u;q,a)-u/φ(u)). [note: φ(u) in last integrand as printed; φ(q) used in next line.]
- Integration by parts gives last integral =[(ϑ(u;q,a)-u/φ(q))/log u]_(2-)^y-int_2^y (ϑ(u;q,a)-u/φ(q))/(u(log u)^2)du as printed. [note: derivative of reciprocal log gives plus sign in standard integration by parts; sign immaterial to bounding modulus.]
- [p. 222] For 2<=u<=sqrt(x) use trivial ϑ(u;q,a)<<u(log u)/q; for sqrt(x)<=u<=y use |E_ϑ(u;q,a)|<=E_ϑ*(y,q). Therefore E_π*(x;q,a)<<x^(1/2)/q+E_ϑ*(x,q)/log x as printed. [note: E_π* defined for x,q, not x;q,a; trivial count of an AP has an additional 1 for u<q.] Sum over q using (20.23), proves (20.24).

#### [p. 222] Corollary 20.4
- If q<=x, <<x/q integers n<=x in class a mod q. Thus ψ(x;q,a)<<x(log x)/q (Brun–Titchmarsh better); qE*(x,q)^2<<E*(x,q)x log x as stated, so Theorem 20.2 gives (20.25). Analogous argument using (20.23) yields (20.26).
- Trivial π(x;q,a)<<x/q, qE_π*(x,q)^2<<E_π*(x,q)x, (20.24) gives (20.27).
- [note: these trivial error estimates as used in the proof also involve x/φ(q) or li(x)/φ(q); a uniform replacement of φ(q) by q without further justification is not supplied in text.]

### [p. 222] 20.3 Applications of the Bombieri–Vinogradov Theorem
- Sieve shifted primes p+2; for most odd d up to x^(1/2)(log x)^(-A) need π(x;d,-2)≈li(x)/φ(d). B–V gives this information.
- [p. 223] Selberg Λ^2 method (Exercises 20.3.1(6)-(8)) gives count p<=x with p+2 prime <=(4+o(1))cx/(log x)^2, where
(20.28) c=2 prod_(p>2)(1-1/(p-1)^2).
- Factor 2 better than Theorem 3.10, factor 4 above conjectural truth. Lower bound sieve application Ch.21.

#### [p. 223] Theorem 20.5
- Main term >>n/loglog 3n. Set P=primes, Q=n^(1/2)/(log n)^A. By hyperbola:
(20.29) sum_(p<n)d(n-p)=sum_(d,e,de<=n,n-de in P)1=sum_(d<=Q)π(n;d,n)+sum_(Q<d<=n/Q)π(n;d,n)+sum_(e<=Q)π(n;e,n)-sum_(d<=n/Q,e<=Q,n-de in P)1=Σ_1+Σ_2+Σ_3-Σ_4.
- (d,n)>1 implies π(n;d,n)<=1. Thus Σ_1=sum_(d<=Q,(d,n)=1)π(n;d,n)+O(Q)=li(n)sum_(d<=Q,(d,n)=1)1/φ(d)+sum_(d<=Q,(d,n)=1)E_π(n;d,n)+O(Q).
- [p. 224] Exercise 2.1.1.16(c):
sum_(m<=Q,(m,q)=1)1/φ(m)=(ζ(2)ζ(3)/ζ(6))prod_(p|q)(1-p/(p^2-p+1))(log Q+C_0+sum_(p|q)(log p)/(p-1)-sum_(p not dividing q)(log p)/(p^2-p+1))+O(2^ω(q)(log Q)/Q).
- Record-breaking q as in Theorem 2.9: sum_(p|q)(log p)/(p-1)<<loglog 3q uniformly q>=1. Corollary 20.3 => 
(20.30) Σ_1=(ζ(2)ζ(3)/ζ(6))prod_(p|n)(1-p/(p^2-p+1)) n (log Q)/(log n)+O(n loglog n/log n)+O(n(log n)^(-A+2)).
- Brun–Titchmarsh (Theorem 3.9):
(20.31) Σ_2<<(n/log n)sum_(Q<d<=n/Q)1/φ(d)<<n loglog n/log n.
- Σ_3=Σ_1. Σ_4=sum_(e<=Q)sum_(n-ne/Q<=p<=n,p≡n (mod e))1.
(20.32) Σ_4<<(n/(Q log n))sum_(e<=Q)e/φ(e)<<n/log n by Brun–Titchmarsh.
- A=3, log Q=(1/2)log n+O(loglog n). Combine (20.30)-(20.32) in (20.29).

#### [p. 224] Prime gaps
(20.33) E=liminf_(n->inf)(p_(n+1)-p_n)/log p_n.
- PNT => E<=1. [p. 225] Hardy–Littlewood (unpublished Partitio Numerorum VII, ca.1926) under GRH E<=2/3. Here unconditional E<=1/2; Chapter 22 E=0 and bounded liminf gaps.

#### [p. 225] Lemma 20.6
- S(α)=sum_(p<=N)(log p)e(pα), T(α)=sum_(h=1..H)e(hα).
- |T(α)|^2=sum_(h=-H..H)(H-|h|)e(hα).
- int_0^1 |ST|^2 dα=sum_(h=-H..H)(H-|h|)int_0^1|S(α)|^2 e(hα)dα=H sum_(p<=N)(log p)^2+2sum_(h=1..H)(H-h)R(N;h), R(N;h)=sum_(p,p'<=N,p-p'=h)(log p)(log p').
- PNT: sum_(p<=N)(log p)^2=N log N+O(N); gives stated identity.
- Large sieve Corollary 19.5: sum_(q<=Q)sum_(a=1..q,(a,q)=1)|S(a/q)T(a/q)|^2<=(N+H+Q^2)int_0^1|S(α)T(α)|^2dα. Need lower bound for discrete sum; approximate S(a/q)≈µ(q)N/φ(q).

#### [p. 226] Lemma 20.7
- LHS=sum_(q<=Q)(µ(q)^2/φ(q)^2)sum_(h=-H..H)(H-|h|)c_q(h)=H sum_(q<=Q)µ(q)^2/φ(q)+2 sum_(h=1..H)(H-h)sum_(q<=Q)(µ(q)^2/φ(q)^2)c_q(h).
- h!=0: (18.15) sum_(q>=1)(µ(q)^2/φ(q)^2)c_q(h)=prod_p(1+c_p(h)/(p-1)^2)=prod_(p|h)(1+1/(p-1))prod_(p not dividing h)(1-1/(p-1)^2)=S_2(h).
- Tail sum_(q>Q)(µ(q)^2/φ(q)^2)c_q(h)=sum_(q>Q)(µ(q)^2/φ(q)^2)sum_(d|q,d|h)dµ(q/d)<<sum_(d|h)d sum_(q>Q,d|q)µ(q)^2/φ(q)^2<<sum_(d|h)(d/φ(d)^2)sum_(m>Q/d)1/φ(m)^2<<Q^(-1)sum_(d|h)d^2/φ(d)^2<<Q^(-1)d(h)(h/φ(h))^2.
- Multiply H-h, sum h<=H: sum_(h=1..H)(H-h)sum_(q>Q)(µ(q)^2/φ(q)^2)c_q(h)<<Q^(-1)H^2 log 2H.
- [p. 227] Thus sum_(q<=Q)sum_(a reduced mod q)|T(a/q)|^2=H sum_(q<=Q)µ(q)^2/φ(q)+2sum_(h=1..H)(H-h)S_2(h)+O(Q^(-1)H^2 log 2H) as printed. [note: missing µ(q)^2/φ(q)^2 weight on LHS, unlike preceding expansion and lemma.]
- Exercise 2.1.1.17: sum_(q<=Q)µ(q)^2/φ(q)=log Q+O(1). Exercises 3.4.1.3(a),18.2.1.5: sum_(h=1..H)S_2(h)=H+O(log H). Hence 2sum_(h=1..H)(H-h)S_2(h)=2sum_(h=1..H-1)sum_(m=1..h)S_2(m)=2sum_(h=1..H-1)(h+O(log 2h))=H^2+O(H log H); use H<=Q.

#### [p. 227] Lemma 20.8
(20.34) U(a/q)=2(µ(q)/φ(q))N Re sum_(m=1..q,(m,q)=1) E_ϑ(N;q,m)e(am/q).
- S(a/q)=sum_(m=1..q)e(am/q)ϑ(N;q,m)=sum_(m=1..q,(m,q)=1)e(am/q)ϑ(N;q,m)+O(log q) since noncoprime primes divide q, sum_(p|q)log p<=log q.
- [p. 228] Substitute ϑ(N;q,m)=N/φ(q)+E_ϑ(N;q,m); c_q(a)=µ(q) for (a,q)=1. Thus S(a/q)=µ(q)N/φ(q)+sum_(m reduced mod q) E_ϑ(N;q,m)e(am/q)+O(log q).
- |A|^2=|A+B|^2+O(|AB|+|B|^2); take A=S(a/q)<<N, B error, q<=N. Then |S(a/q)|^2=|µ(q)N/φ(q)+sum_(m reduced)E_ϑ(N;q,m)e(am/q)|^2+O(N log N).
- Expand square to µ(q)^2 N^2/φ(q)^2+U(a/q)+|sum_(m reduced)E_ϑ(N;q,m)e(am/q)|^2; discard nonnegative last term.

#### [p. 228] Lemma 20.9
- sum_(a reduced mod q)|T(a/q)|^2 e(am/q)=sum_(h=-H..H)(H-|h|)c_q(m+h)=sum_(h=-H..H)(H-|h|)sum_(d|q,d|(m+h))dµ(q/d).
- Modulus <=sum_(h=-H..H)(H-|h|)sum_(d|q,d|(m+h))d.
- [p. 229] Sum m=1..q: RHS=sum_(h=-H..H)(H-|h|)sum_(d|q)sum_(m=1..q,m≡-h (mod d))d=q d(q) H^2. [note: H^2 here, H in statement.]

#### [p. 229] Lemma 20.10
- LHS=2N sum_(q<=Q)(µ(q)/φ(q))sum_(m reduced mod q)E_ϑ(N;q,m) Re sum_(a reduced mod q)|T(a/q)|^2 e(am/q).
- Triangle: <<N sum_(q<=Q)(µ(q)^2/φ(q))E_ϑ(N;q)sum_(m=1..q)|sum_(a reduced mod q)|T(a/q)|^2e(am/q)|.
- Lemma 20.9 (proof's H^2 bound): <<H^2 N sum_(q<=Q)(µ(q)^2 d(q)q/φ(q))E_ϑ(N;q).
- Cauchy: <=H^2 N (sum_(q<=Q)µ(q)^2 d(q)^2 q/φ(q)^2)^(1/2)(sum_(q<=Q)q E_ϑ(N;q)^2)^(1/2).
- First sum <=prod_(p<=Q)(1+4p/(p-1)^2)≍prod_(p<=Q)(1-1/p)^(-4)<<(log Q)^4. Second <<N^(3/2)Q(log N)^4 by Corollary 20.4. Multiply.

#### [p. 230] Theorem 20.11
- Q~N^(1/2)(log N)^(-10). Lemma 20.8 gives sum_(q<=Q)sum_(a reduced mod q)|S(a/q)T(a/q)|^2>=N^2 sum_(q<=Q)(µ(q)^2/φ(q)^2)sum_(a reduced)|T(a/q)|^2+sum_(q<=Q)sum_(a reduced)|T(a/q)|^2 U(a/q)+O(N(log N)sum_(q<=Q)sum_(a reduced)|T(a/q)|^2).
- H≍log N. Lemma 20.7: first term=N^2((1/2)H log N+H^2)+O(N^2(log N)(loglog N)). Lemma 20.10: second <<N^2 log N. Last error <<N^2(log N)^(-17) since |T|<=H and <=Q^2 terms.
- Large sieve (Corollary 19.5) and Lemma 20.6 => as printed
(20.35) (1/2)HN+2sum_(h=1..H)(H-h)R(N;h)>=H^2 N+O(N(log N)(loglog N)).
[note: first term printed (1/2)HN rather than (1/2)HN log N, whereas preceding terms and following choice of H use logarithmic scale.]
- H~c log N with c>1/2 => sum_(h=1..H)(H-h)R(N;h)>>_c N(log N)^2. Thus p_(n+1)-p_n<=c log N for many primes p_n<=N.

#### [p. 230] 20.3.1 Exercises (statements, proofs not supplied)
- Ward (1927) estimate for sum_(n<=x)µ(n)^2/φ(n). Q(x)=squarefree count; Theorem 2.2 elementary estimate, §6.2 analytic M(x)<<x exp(-c sqrt(log x)); [p. 231] Exercises 6.2.1.8,6.2.1.19 give Q(x)=6x/π^2+O(x^(1/2)exp(-c sqrt(log x))). RH estimate Exercise 17.3.1.5(k) yields smaller error.
1. (a) Explain sum_(n<=y)µ(n)^2 n/φ(n)<=sum_(n<=y)sum_(m|n)µ(m)^2/φ(m)<=sum_(m<=y)µ(m)^2 y/(φ(m)m)<<y; show sum_(n>y)µ(n)^2/(nφ(n))<<y^(-1) by integration by parts or otherwise.
- (b) Multiplicative f: f(p)=-f(p^2)=1/(p(p-1)), f(p^k)=0 for k>0 as printed; g(n)=1/n. Show µ(n)^2/φ(n)=sum_(m|n)f(m)g(n/m). [note: k>0 contradicts stated f(p),f(p^2); likely k>2 intended, not corrected.]
- (c) Show sum_(n<=x)µ(n)^2/φ(n)=sum_(m<=x)f(m)(log(x/m)+C_0)+O(sum_(m<=x)|f(m)|m/x).
- (d) Cube-free m uniquely m=d_1 d_2^2 with d_i squarefree,(d_1,d_2)=1. Show f(m)=µ(d_2)/(d_1 d_2 φ(d_1 d_2)).
- (e) sum_(m<=x)|f(m)|m<<sum_(d_1<=x)µ(d_1)^2/φ(d_1) sum_(d_2<=(x/d_1)^(1/2))µ(d_2)^2 d_2/φ(d_2)<<x^(1/2).
[p. 232] (f) sum_(m>x)|f(m)|<<sum_(d_1 d_2^2>x)µ(d_1)^2 µ(d_2)^2/(d_1φ(d_1)d_2φ(d_2))<<sum_(d_1<=x)µ(d_1)^2 (x/d_1)^(-1/2)/(d_1φ(d_1))+sum_(d_1>x)µ(d_1)^2/(d_1φ(d_1))<<x^(-1/2).
- (g) Deduce sum_(m>x)|f(m)|log(m/x)=int_x^inf sum_(m>y)|f(m)|dy/y<<x^(-1/2).
- (h) Show sum_(m>=1,(m,q)=1)f(m)=1 for all positive integers q.
- (i) Deduce sum_(n<=x)µ(n)^2/φ(n)=log x+C_0-sum_(m>=1)f(m)log m+O(x^(-1/2)).
- (j) Show sum_(m>=1)f(m)log m=sum_(d>=1)Λ(d)sum_(m>=1)f(md).
- (k) sum_(m>=1)f(pm)=0, sum_(m>=1)f(p^2m)=-1/(p(p-1)).
- (l) Conclude sum_(n<=x)µ(n)^2/φ(n)=log x+C_0+sum_p 1/(p(p-1))+O(x^(-1/2)).
2. R(x) defined by Q(x)=6x/π^2+R(x), R(x)<<x^(1/2)exp(-c sqrt(log x)) (Exercises 6.2.1.8,6.2.1.19). Deduce exists D with sum_(n<=x)µ(n)^2/n=(6/π^2)log x+D+O(x^(-1/2)exp(-c sqrt(log x))).
[p. 233]
3. (a) If σ>1 show sum_(n>=1)µ(n)^2/(φ(n)n^(s-1))=(ζ(s)/ζ(2s))prod_p(1+1/((p-1)(p^s+1)))=(ζ(s)/ζ(2s))F(s).
- (b) Show F(s)=sum_n f(n)n^(-s), f(n)=λ(n)prod_(p|n)1/(1-p).
- (c) Deduce µ(n)^2/φ(n)=sum_(dm=n)(f(d)/d)(µ(m)^2/m).
- (d) G(s)=prod_p(1+1/((p-1)(p^s-1))) absolutely convergent σ>0. Show G(s)=sum_n g(n)n^(-s), g(n)=prod_(p|n)1/(p-1)=|f(n)|.
- (e) sum_(n<=x)µ(n)^2/φ(n)=sum_(d<=x)(f(d)/d)sum_(m<=x/d)µ(m)^2/m.
- (f) Deduce above is
(20.36) sum_(d<=x)(f(d)/d)((6/π^2)log(x/d)+D)+O(x^(-1/2)exp(-2c sqrt(log x))sum_(d<=x^(3/4))g(d)/d^(1/2))+O(x^(-1/2)sum_(x^(3/4)<d<x)g(d)/d^(1/2)).
- [note: source prints exp(-2c sqrt(log x)) despite log(x/d)>=(1/4)log x in first range; naming c can absorb a constant, but factor as printed.]
- (g) Show sum_(n<=x)g(n)<=G(ε)x^ε, so <<_ε x^ε (also Theorem 1.3).
[p. 234] (h) Fixed α>0: sum_(d>y)g(d)/d^α<<_ε y^(-α+ε).
- (i) Second error term in (20.36) <<_ε x^(-7/8+ε).
- (j) (Ward 1927) F(1)=ζ(2); conclude sum_(n<=x)µ(n)^2/φ(n)=log x+E+O(x^(-1/2)exp(-2c sqrt(log x))) for constant E determined in Exercise 1.
4. (a) Positive integer a; f(p)=sum_(t|(p+1)/a)|µ(t)|d((p+1)/(at)) when p≡-1 (mod a), 0 otherwise. Prove exists C(a)>0 such that X>=X_0(a) implies sum_(p<=X,p≡-1 (mod a))f(p)>C(a)X(log X)^2 as printed. [note: order and exponent of log as stated; not independently verified.]
- (b) (Vaughan 1970) E_a(N)=#natural n<=N for which a/n=1/x+1/y+1/z insoluble in integers. Prove exists C(a)>0 with E_a(N)<<N exp(-C(a)(log N)^(2/3)).
5. τ(n)=sum_(m|n)µ(m)^2 (#squarefree divisors). Prove sum_(p<=x)τ(p+1)=x+O(x loglog x/log x).
[p. 235]
6. f(n)=prod_(p^α||n)1/(p-1)^α, g(n)=prod_(p^α||n)p^(α-1)/(p-1)^α, multiplicative.
- (a) Show nf(n)=sum_(d|n)g(d).
- (b) sum_(n<=z,2 not dividing n)f(n)=sum_(d<=z,2 not dividing d)(g(d)/d)sum_(m<=z/d,2 not dividing m)1/m.
- (c) sum_(m<=w,2 not dividing m)1/m=(1/2)log w+C_1+O(1/w), C_1=(C_0+log 2)/2.
- (d) sum_(d>=1,2 not dividing d)g(d)/d=2/c, c as (20.28).
- (e) sum_(n<=z,2 not dividing n)f(n)=(log z)/c+C_2+O((log z)/z), C_2=(C_0+log 2)/c-(1/2)sum_(d>=1,2 not dividing d)g(d)log d/d.
7. φ_2(n)=n prod_(p|n)(1-2/p).
- (a) Show sum_(n<=z,2 not dividing n)µ(n)^2/φ_2(n)=sum_(n<=z,2 not dividing n)(µ(n)^2/φ(n))prod_(p|n)(1+1/(p-1)+1/(p-1)^2+...).
- [p. 236] For f as Exercise 6 explain RHS>=sum_(n<=z,2 not dividing n)f(n).
- (b) Conclude sum_(n<=z,2 not dividing n)µ(n)^2/φ_2(n)>=(log z)/c+O(1).
8. P=prod_(2<p<=z)p, real Λ_d, Λ_1=1, Λ_d=0 for d>z.
- (a) Show #primes p<=x with p+2 prime <=π(z)+sum_(p<=x)(sum_(d|(p+2))Λ_d)^2. [note: later expansion restricts d|P; no explicit d|P in this first display.]
- (b) Sum above=sum_(d|P,e|P)Λ_dΛ_e π(x;[d,e],-2).
- (c) Write as
(20.37) li(x)sum_(d|P,e|P)Λ_dΛ_e/φ([d,e])+sum_(d|P,e|P)Λ_dΛ_e E_π(x;[d,e],-2).
- (d) Multiplicative f satisfies f((d,e))f([d,e])=f(d)f(e).
- (e) For squarefree n, φ(n)=sum_(d|n)φ_2(d).
- (f) First sum in (20.37)=sum_(δ|P)φ_2(δ)y_δ^2, y_δ=sum_(d|P,δ|d)Λ_d/φ(d).
- (g) Λ_d=0 for d>z => y_δ=0 for δ>z.
[p. 237] (h) Show Λ_d=φ(d)sum_(δ|P,d|δ)µ(δ/d)y_δ.
- (i) y_δ=0 for δ>z => Λ_d=0 for d>z.
- (j) Explain sum_(δ|P)µ(δ)y_δ=1.
- (k) L=sum_(δ<=z,2 not dividing δ)µ(δ)^2/φ_2(δ).
- (l) sum_(δ|P,δ<=z)φ_2(δ)y_δ^2=1/L+sum_(δ|P,δ<=z)φ_2(δ)(y_δ-µ(δ)/(Lφ_2(δ)))^2.
- (m) Take y_δ=µ(δ)/(Lφ_2(δ)) for δ|P,δ<=z. First term (20.37)<=c li(x)/log z+O(x/((log x)(log z)^2)).
- (n) Show Λ_d=(µ(d)φ(d)/(Lφ_2(d)))sum_(r<=z/d,(r,2d)=1)µ(r)^2/φ_2(r).
- (o) Explain (φ(d)/φ_2(d))sum_(r<=z/d,(r,2d)=1)µ(r)^2/φ_2(r)<=L, deduce |Λ_d|<=1 all d.
- (p) q|P => sum_(d,e,[d,e]=q)|Λ_dΛ_e|<=3^ω(q).
- (q) Second term of (20.37) has modulus <=sum_(q<=z^2,2 not dividing q)µ(q)^2 3^ω(q) E_π(x,q).
[p. 238] (r) Show sum_(q<=z^2,2 not dividing q)µ(q)^2 9^ω(q)/q<=prod_(2<p<=z^2)(1+9/p)<<(log z)^9.
- (s) By (20.27) deduce second term of (20.37)<<x^(3/4)z(log xz)^6.
- (t) Take z=x^(1/4)(log x)^(-9). Conclude #p<=x with p+2 prime <=(4cx/(log x)^2)(1+O(loglog x/log x)), c as (20.28); factor 2 better than §3.4.

[p. 238] Section boundary: Exercise 20.3.1(8t) above completes §20.3; resume at §20.4 on this PDF page. Progress line counts only fully covered pages.

### [p. 238] 20.4 Mean square distribution

#### [p. 238] Theorem 20.12
- From (20.16) and character orthogonality (4.12), Exercise 4.2.2:
sum_(a=1..q,(a,q)=1)(ψ(x;q,a)-x/φ(q))^2=(1/φ(q))sum_(χ mod q)|ψ'(x,χ)|^2.
- Replace χ by primitive inducing χ* using (20.19); [p. 239] total LHS (20.38)<<sum_(q<=Q)(1/φ(q))sum_χ(|ψ'(x,χ*)|^2+(log qx)^4)<<sum_(d<=Q)(sum_(χ mod d)^*|ψ'(x,χ)|^2)(sum_(q<=Q,d|q)1/φ(q))+Q(log Qx)^4.
- By (20.20), suffices
(20.39) sum_(q<=Q)(log(2Q/q)/φ(q))sum_χ^*|ψ'(x,χ)|^2<<Qx log x.
- Siegel–Walfisz (Corollary 11.18): ψ'(x,χ)<<x exp(-c sqrt(log x)) for q<=(log x)^(A+2). These q contribute <<x^2(log x)^(A+3)exp(-c sqrt(log x))<<x^2(log x)^(-A)<<Qx.
- For Q_1<q<=2Q_1, 1<Q_1<=Q, primitive χ nonprincipal, ψ'=ψ. Contribution <<(log(2Q/Q_1)/Q_1)sum_(Q_1<q<=2Q_1)(q/φ(q))sum_χ^*|ψ(x,χ)|^2.
- Large sieve (Theorem 19.16) => <<(log(2Q/Q_1)/Q_1)(x+Q_1^2)sum_(n<=x)Λ(n)^2<<(x^2/Q_1+xQ_1)(log x)log(2Q/Q_1).
- Cover (log x)^(A+2)<=q<=Q by dyadic ranges and sum for (20.39), hence (20.38).

#### [p. 239] Lemma 20.13
- [p. 240] Euler products: sum_(n>=1)1/(φ(n)n^s)=ζ(s+1)prod_p(1+1/((p-1)p^(s+1)))=ζ(s+1)ζ(s+2)prod_p(1+1/((p-1)p^(s+2))-1/((p-1)p^(2s+3)))=ζ(s+1)ζ(s+2)F(s).
- By (5.19) with k=2, LHS (20.40)=(2/(2πi))int_(σ_0-i inf)^(σ_0+i inf) ζ(s+1)ζ(s+2)F(s)y^s/(s(s+1)) ds, σ_0>0, as printed. [note: denominator lacks s+2 for quadratic Cesàro weight; next residue uses -3/2, inconsistent with this denominator.]
- F(s) absolutely convergent for σ>-3/2, uniformly bounded σ>=-3/2+δ. Shift contour along rectangle σ_0±iT,σ_1±iT, σ_1 slightly >-3/2. Corollaries 1.17,10.5: ζ(s+1)ζ(s+2)<<τ^(3/2) on contour; vertical integral at σ_1 <<y^σ_1 as asserted. [note: printed denominator and bound do not themselves give absolute convergence at infinity.]
- Double poles s=0,-1. Residue at s=0 printed ζ(2)G(0)(C_0+(ζ'/ζ)(2)+(G'/G)(0)-3/2). Text says first two main terms since G(0)=ζ(3)/ζ(6). [note: G is not defined separately from F in proof, and log y missing from residue.]
- Residue s=-1 printed -2ζ(0)G(0)y^(-1)((ζ'/ζ)(0)+C_0+(G'/G)(-1)+log y). By (10.11), ζ(0)=-1/2, and G(-1)=1, giving remaining terms as claimed. [note: prefactor uses G(0) instead of G(-1).]

#### [p. 240] Theorem 20.14
- Set Q_1=x^2(log x)^(-A-1) as printed; Theorem 20.12 bounds q<=Q_1 contribution <<x^2(log x)^(-A)<<Qx; restrict Q_1<q<=Q. [note: printed x^2 inconsistent with Q_1<=x and later y-range x(log x)^(-A-1)<=y<=x.]
[p. 241]
(20.42) sum_(a reduced mod q)(ψ(x;q,a)-x/φ(q))^2=sum_(a reduced)ψ(x;q,a)^2-(2x/φ(q))sum_(a reduced)ψ(x;q,a)+x^2/φ(q).
- Second sum=sum_(n<=x,(n,q)=1)Λ(n)=ψ(x)-sum_(p|q)floor(log x/log p)log p=x+O((log qx)^2)+O(x exp(-c sqrt(log x))).
- First sum=sum_(m,n<=x,m≡n (mod q),(mn,q)=1)Λ(m)Λ(n). Dropping coprimality changes by <=sum_(p|q)floor(log x/log p)^2(log p)^2<<(log qx)^3.
- Exercise 2.1.1.16(c): sum_(q<=x)1/φ(q)=(ζ(2)ζ(3)/ζ(6))(log x+C_0-sum_p log p/(p^2-p+1))+O((log x)/x).
- Thus sum_(Q_1<q<=Q)1/φ(q)=(ζ(2)ζ(3)/ζ(6))log(Q/Q_1)+O((log Q)/Q_1).
- Total of (20.42) for Q_1<q<=Q equals sum_(Q_1<q<=Q)sum_(m,n<=x,m≡n mod q)Λ(m)Λ(n)-(ζ(2)ζ(3)/ζ(6))x^2 log(Q/Q_1)+O(Qx). Diagonal contributes (Q-Q_1+O(1))sum_(n<=x)Λ(n)^2=Qx log x+O(Qx).
[p. 242]
(20.43) sum_(Q_1<q<=Q)sum_(m<n<=x,m≡n mod q)Λ(m)Λ(n)=(ζ(2)ζ(3)/(2ζ(6)))x^2 log(Q/Q_1)-(1/2)Qx log(x/Q)+O(Qx).
- Suffices (20.43). Establish for x(log x)^(-A-1)<=y<=x:
(20.44) sum_(y<q<=x)sum_(m<n<=x,m≡n mod q)Λ(m)Λ(n)=(ζ(2)ζ(3)/(2ζ(6)))x^2 log(x/y)+(a/2)x^2+(1/2)xy log(x/y)+O(xy),
where a in Lemma 20.13. Difference y=Q_1,Q gives (20.43) as stated.
- LHS (20.44)=sum_(y<q<=x)sum_(0<k<=x/q)sum_(0<m<=x-kq)Λ(m)Λ(m+kq)=sum_(0<k<=x/y)sum_(y<q<=x/k)sum_(0<m<=x-kq)Λ(m)Λ(m+kq)=sum_(0<k<=x/y)sum_(0<m<=x-ky)Λ(m)sum_(y<q<=(x-m)/k)Λ(m+kq)=sum_(0<k<=x/y)sum_(0<m<=x-ky)Λ(m)(ψ(x;k,m)-ψ(m+ky;k,m)).
- If (m,k)>1 and m prime power, m=p^r with p|k, only powers of same p contribute inner difference. Contribution <<sum_(k<=x/y)sum_(p|k)floor(log x/log p)(log p)^2<<sum_(k<=x/y)(log kx)^3<<(log x)^(A+4) as printed. [note: first bound has floor to first power here; a count of pairs can require its square, while subsequent cubic logarithm is looser.]
- [p. 243] For (m,k)=1 apply Siegel–Walfisz (Corollary 11.19): main sum_(0<k<=x/y)(1/φ(k))sum_(0<m<=x-ky,(m,k)=1)Λ(m)(x-m-ky); error O(sum_(0<k<=x/y)sum_(m<=x-ky)Λ(m)x exp(-c sqrt(log x)))<<(log x)^(A+1)x^2 exp(-c sqrt(log x))<<x^2(log x)^(-A).
- Dropping (m,k)=1 changes main term by <<x sum_(0<k<=x/y)sum_(p|k)floor(log x/log p)log p<<x(log x)^3<<x^2(log x)^(-A) as printed. [note: 1/φ(k) omitted in displayed bound although needed for the asserted logarithmic estimate.]
- PNT: sum_(m<=z)Λ(m)(z-m)=(1/2)z^2+O(z^2 exp(-c sqrt(log z))). Set z=x-ky. Remaining main term=(1/2)sum_(0<k<=x/y)(x-ky)^2/φ(k)+O(x^2 exp(-c sqrt(log x))sum_(0<k<=x/y)1/φ(k)).
- Lemma 20.13 yields RHS (20.44). Difference yields (20.43), completing proof as stated.

#### [p. 243] 20.4.1 Exercises (statements, proofs not supplied)
1. For q>=x explain sum_(a=1..q,(a,q)=1)(ψ(x;q,a)-x/φ(q))^2<<x^2/φ(q)+sum_(n<=x)Λ(n)^2<<(x^2/q)log q+x log x<<x log x.
2. [p. 244] (a) Exercise 4.2.1.2 aimed to show sum_χ|sum_(n=1..q)c_nχ(n)|^2=φ(q)sum_χ|c_χ|^2 as printed, c_n arbitrary and all χ mod q on LHS. [note: RHS indexed by χ although coefficients c_n indexed by n.] Apply it suitably or otherwise to show sum_(a reduced mod q)(ψ(x;q,a)-x/φ(q))^2=(1/φ(q))sum_(χ!=χ_0)|ψ(x,χ)|^2+(ψ(x,χ_0)-x)^2/φ(q).

### [p. 244] 20.5 Notes
- Bombieri (1965) derived large-sieve zero-density estimates for sums of N(α,T;χ), hence averages of |ψ(x,χ)| and B–V. Gallagher (1968) avoided zero densities but used Mellin transforms; Vaughan (1975,1977,1980), especially (17.5), allows elementary estimates from large sieve.
- [p. 245] Distribution of primes with level α means (Wang, Yuan 1962):
(20.45) sum_(q<=x^(α-ε))max_(a,q)=1 |E(x;q,a)|=O(x(log x)^(-A))
for arbitrarily large fixed A>0. Barban (1963), Pan (1963,1964) claimed α=3/8; Bombieri (1965) achieved α=1/2, level given by GRH; α=1 is Conjecture 20.2.
- Relaxing max over a or absolute values: work of Fouvry–Iwaniec (1980,1983), Bombieri–Friedlander–Iwaniec (1986,1987,1989,2019) and Assing–Blomer–Li (2021) uses incomplete Kloosterman sums. Last paper gives
(20.46) sum_(q<=Q,(q,a_1a_2)=1,q≡c_0 mod c)(sum_(n<=x,a_2 n≡a_1 mod q,n≡d_0 mod d)Λ(n)-(1/φ(qd))sum_(n<=x,(n,qd)=1)Λ(n))<<_(C,A)x(log x)^(-A)
when Q<=x^(1/2+δ) for some small δ>0, with conditions including 0<|a_1|<=x^(1+δ), 0<|a_2|<=x^δ, c,d<=(log x)^C, (d_0,d)=(c_0,c)=1. [note: additional conditions referred to but not specified in source.]
- [p. 246] Zhang (2014): for Q<=x^(1/2+δ), sum_(q in A(Q,R))sum_(c in C(q))(sum_(x<=n<2x,n≡c mod q)Λ(n)-(1/φ(q))sum_(x<=n<2x,(n,q)=1)Λ(n))<<_A(log x)^(-A) as printed; A(Q,R) q<=Q with no prime factor exceeding R, C(q) solutions of special polynomial congruence. [note: RHS printed without factor x, and no absolute values; retain as stated.]
- §20.3: Erdős (1940) first unconditional E<1. If π(x,k)<(c+ε)S_2(k)x/(log x)^2 all k and large x, E<=1-1/(2c), Exercise 3.4.1.3. Ricci (1954) c=8 gives E<=15/16; Bombieri (1965) c=4 gives E<=7/8. Rankin (1940) GRH E<=3/5; Rankin (1950) combines Erdős method to E<=(42/43)(3/5)=0.5860... on GRH. Bombieri–Davenport (1966) unconditional improvement discards nonnegative term in Lemma 20.8, combines with Erdős to E<=(2+sqrt(3))/8=0.466506... (Exercises 21.1.1(1)-(3)). Kernels of Pil'tai (1972), Huxley (1973,1977) yield E<=0.4571...,0.4463...,0.4425...; Maier (1988) matrix method, factor exp(-C_0) improvement to E<=0.2484...; superseded by Ch.22.
- §20.4: Barban (1963) sum_(q<=Q)sum_(a reduced mod q)(ψ(x;q,a)-x/φ(q))^2<<x^2(log x)^(-A) provided Q<=x(/log x)^(-B), B=B(A) as printed on p. 247 [note: malformed argument "(/log x)"]. Davenport–Halberstam (1966) B=A+5; Gallagher (1967) B=A+1; Montgomery (1970,1971) for x(log x)^(-A)<=Q<=x gives Qx log x+O(Qx log(2x/Q)).
- [p. 247] Hooley (1975), also (1974), inversion method gives Qx log Q-cQx+O(Q^(5/4)x^(3/4)), c=C_0+log(2π)+sum_p log p/(p(p-1)). Lower bounds for x^(1/2)<Q<=x: Harper–Soundararajan (2017), Bretèche–Fiorilli (2023).
- Hooley (1974,2002) conjecture sum_(a reduced mod q)(ψ(x;q,a)-ψ(x,χ_0)/φ(q))^2~x log q for q in some x-dependent range. Not known in any range in source; Fiorilli (2015) conjectures (loglog x)^(1+δ)<=q<=x, any fixed δ>0. Fiorilli–Martin (2023): variance can be much larger than x log q when q≍loglog x. GRH estimates of Goldston–Vaughan (1996) and Montgomery (1970) use Hardy–Littlewood method rather than Hooley inversion. See Vaughan (2001,2003a,b,2005,1998a,b,2024) for related distribution questions and survey.
[p. 247-250] 20.6 References: bibliography excluded per protocol.

### [p. 251] Chapter 21: Sieves II; 21.1 Refresher on sieves

- A={a_n} nonnegative reals:
(21.1) A=sum_(n in Z)a_n<inf.
- Usually compact support, often a_n=0 or 1. P set of primes:
(21.2) P(z)=prod_(p<z,p in P)p.
- S(A,P,z)=sum_(n in Z,(n,P(z))=1)a(n); z sifting level. General weights allow integral form F(x) of degree k in s variables and counting integer x in box with N-F(x) prime.
- [p. 252] A^m={a_m(n):n in Z}, a_m(n)=a(mn), A(m)=sum_n a_m(n). For squarefree m supported on P assume
(21.3) A(m)=Xρ(m)+r(m),
ρ nonnegative multiplicative, |r(m)|<=R(m) nonnegative. A=A(1)=X+r(1); X good approximation to A.
- Examples: interval indicator, X interval length, ρ(m)=1/m, R(m)=1. Twin-prime problem: a(n)=#r in [1,X] with r(r+2)=n; mρ(m)=#x mod m satisfying x(x+2)≡0 (mod m), |R(m)|<=mρ(m). Or a(n) indicator of p+2 for primes p<=x: A(m)=π(x;m,-2), P={p>2}, X=li(x), ρ(m)=1/φ(m).
- [p. 253] sum_(m|q)µ(m)=1 for q=1, 0 for q>1. Number of divisors P(z) grows too rapidly, so seek λ^± with controlled support and sum_(m|q)λ^-(m)<=sum_(m|q)µ(m)<=sum_(m|q)λ^+(m) all q. Then
(21.4) X sum_(m|P(z))λ^-(m)ρ(m)+sum_(m|P(z))λ^-(m)r(m)<=S(A,P,z)<=X sum_(m|P(z))λ^+(m)ρ(m)+sum_(m|P(z))λ^+(m)r(m).
(21.5) X sum_(m|P(z))λ^-(m)ρ(m)-sum_(m|P(z))|λ^-(m)|R(m)<=S(A,P,z)<=X sum_(m|P(z))λ^+(m)ρ(m)+sum_(m|P(z))|λ^+(m)|R(m).
- LP duality (§H.2): minimizer of RHS yields achievable upper bound by some sequence a(n)>=0 satisfying |A(m)-Xρ(m)|<=R(m) for all m; maximizer of LHS similarly achievable. Optimal λ and worst-case sequence certify each other; few isolated known cases (§21.4).
- Brun (§3.1), positive integer r:
(21.6) D^-={n:ω(n)<=2r-1}, D^+={n:ω(n)<=2r}.
- µ(m)λ^±(m)=indicator of D^± on squarefree m.

#### [p. 254] Theorem 21.1
- D divisor closed means n in D implies all divisors in D. Initially D={d|P(z):d<=z}; λ(n) real, supported on D, λ(1)=1. For any q, (sum_(l|q)λ(l))^2=sum_(m|q)sum_(l_1,l_2,[l_1,l_2]=m)λ(l_1)λ(l_2).
- λ^+(m)=sum_(l_1,l_2,[l_1,l_2]=m)λ(l_1)λ(l_2), supported [1,z^2] for this D, since m<=l_1l_2<=z^2. Upper bound S(A,P,z)<=sum_(l,m)λ(l)λ(m)sum_n a(n[l,m])=XF+r, F=sum_(d,e)λ(d)λ(e)ρ([d,e]), r=sum_(l,m)λ(l)λ(m)r([l,m]).
- Minimize F subject λ(1)=1. Assume ρ(d)>0 on D. Write (d,e)=m,d=qm,e=rm,(q,r)=1. Since qrm squarefree, ρ([d,e])=ρ(qrm)=ρ(qm)ρ(rm)/ρ(m). Thus F=sum_m ρ(m)^(-1)sum_(q,r,(q,r)=1)λ(qm)λ(rm)ρ(qm)ρ(rm).
- [p. 255] Remove coprimality by Möbius: F=sum_m ρ(m)^(-1)sum_l µ(l)(sum_d λ(dlm)ρ(dlm))^2. Collect lm=n; sum_(l,m,lm=n)ρ(m)^(-1)µ(l)=prod_(p|n)(1-ρ(p))/ρ(p)=g(n)^(-1), where
(21.7) g(n)=prod_(p|n)ρ(p)/(1-ρ(p)).
- Hence F=sum_n g(n)^(-1)ν(n)^2, ν(n)=sum_d λ(dn)ρ(dn) (n in D).
- λ↔ν bijective (upper triangular transform). Inversion: sum_n µ(n)ν(nm)=sum_n sum_d λ(dn)ρ(dnm)µ(n) as printed [note: λ(dn) instead of λ(dnm) in display]. Collect nd=q to obtain sum_q λ(qm)ρ(qm)sum_(n|q)µ(n)=λ(m)ρ(m).
- Thus λ(m)ρ(m)=sum_n ν(nm)µ(n), m in D.
- [p. 256] Minimize F=sum_n g(n)^(-1)ν(n)^2 subject sum_n ν(n)µ(n)=λ(1)=1. θ=(sum_(n in D)g(n))^(-1).
- Complete square: F=sum_(n in D)(ν(n)-θµ(n)g(n))^2/g(n)+2θ sum_n ν(n)µ(n)-θ^2 sum_n g(n)=sum_(n in D)(ν(n)-θµ(n)g(n))^2/g(n)+θ.
- F>=θ, equality with ν(n)=θµ(n)g(n), which satisfies constraint. Invert: λ(m)=(θ/ρ(m))sum_n g(mn)µ(mn)µ(n)=θµ(m)(g(m)/ρ(m))sum_(n,nm in D)g(n).
- g(m)/ρ(m)=prod_(p|m)(1-ρ(p))^(-1)=prod_(p|m)(1+g(p))=sum_(d|m)g(d).
- [p. 257] |λ(m)|<=θ sum_(d|m)g(d)sum_(n,nd in D,(n,m/d)=1)g(n)=θ sum_(d|m)sum_(k,(k,m)=d)g(k)=1 (inner k in D implicit). Thus |λ(m)|<=1.
- Theorem 21.1 general divisor-closed D as stated. [note: derivation assumes positive ρ(d); theorem allows zero values and does not separately spell out removing such d.]

#### [p. 257] Sieve dimension
- V(z)=prod_(p<z,p in P)(1-ρ(p)), expected main size XV(z).
- Usual hypothesis sum_(p<=z)ρ(p)log p=κ log z+O(1), κ>=0 sieve dimension. Partial summation gives sum_(p<=z)ρ(p)=κ loglog z+c+O((log z)^(-1)).
- [p. 258] By Mertens (Theorem 2.7(e)): V(z)=exp(-C_0 κ)S(log z)^(-κ)(1+O((log z)^(-1))), S=prod_p(1-ρ(p))/(1-1/p)^κ (p outside P implicit zero density). Often weaker hypothesis sum_(w<=p<=z)ρ(p)log p<=κ log(z/w)+C/log w suffices.

#### [p. 258] Lemma 21.2
- S(A,P,w)-S(A,P,z) sums integers with at least one sifting prime w<=p<z and no sifting prime p'<w. Sort by least such prime; term for p is S(A^p,P,p).
- Special case w=1: A-sum_(p<z)S(A^p,P,p)=S(A,P,z). Insert upper sieve in sum to get lower bound, then lower to obtain upper; iteration motivates Rosser–Iwaniec approach.

#### [p. 259] Heuristic sieve functions
- Control r(m) for m<=y (distribution level). For s=log y/log z seek
(21.8) XV(z)f_-(s)(1+o(1))<=S(A,P,z)<=XV(z)f_+(s)(1+o(1)).
- For y=X, XV(z)~X exp(-C_0κ)S(log z)^(-κ)=[S X exp(-C_0κ)/(log X)^κ](log X/log z)^(-κ) as printed. [note: negative exponent inconsistent with preceding (log z)^(-κ) and following bounds using s^κ.]
- Envisaged limits of iteration: [S X exp(-C_0κ)/(log X)^κ]s^κ f_-(s)(1+o(1))<=S(A,P,z)<=same prefactor*s^κ f_+(s)(1+o(1)).
- Replace prime sum by integral, s=log X/log z,t=log X/log w; divide by common prefactor, X,w,z->inf together, β<s<t perhaps required:
(21.9) t^κ f_±(t)-s^κ f_±(s)=int_s^t κ u^(κ1) f_∓(u-1)du.
[note: exponent printed κ1 rather than κ-1 as in (21.10).]
(21.10) (t^κ f_±(t))'=κ t^(κ-1) f_∓(t-1).
- Brun suggests f_±(s)~1 for large s. Instead of iterating, use Rosser–Iwaniec.

#### [p. 260] Theorem 21.3
- Set λ(m)=µ(m)σ(m), σ(m)=0 or 1, σ(1)=1;
(21.11) l(1)=1, l(m)=min{p:p|m} for m>1.
- τ(m)=σ(m/l(m))-σ(m). Substitute definitions A(m), S(A^m,P,l(m)) into RHS of theorem and interchange sums: sum_n a(n)(sum_(m|(n,P(z)))µ(m)σ(m)+sum_(m|(n,P(z)),(n,P(l(m)))=1)µ(m)τ(m)).
- If (n,P(z))=1, sums reduce to σ(1)=1. Otherwise write n=n' p_1^k_1...p_r^k_r with (n',P(z))=1,z>p_1>...>p_r.
- Second inner sum over 1<m|p_1...p_r with (p_1...p_r,P(l(m)))=1 of µ(m)(σ(m/l(m))-σ(m)). Only nonzero terms have l(m)=p_r,m=j p_r,j|p_1...p_(r-1).
- Sum_(j|p_1...p_(r-1))µ(jp_r)(σ(j)-σ(jp_r))=-sum_(j|p_1...p_(r-1))(µ(j)σ(j)+µ(jp_r)σ(jp_r))=-sum_(m|p_1...p_r)µ(m)σ(m); cancels first inner sum. Thus equality.

#### [p. 261] Theorem 21.4
- Choose σ^± so
(21.12) ∓µ(m)τ^±(m)>=0 for m|P(z).
- Theorem 21.3 => sum_(m|P(z))µ(m)σ^-(m)A(m)<=S(A,P,z)<=sum_(m|P(z))µ(m)σ^+(m)A(m).
(21.13) XS^-+r^-<=S(A,P,z)<=XS^++r^+,
(21.14) S^±=sum_(m|P(z))µ(m)σ^±(m)ρ(m),
(21.15) r^±=sum_(m|P(z))µ(m)σ^±(m)r(m).
- To evaluate main term suppose 0<=ρ(p)<1 for p|P(z). Define multiplicative a(p^k)=ρ(p)^k if p in P,p<z,k in N, else 0 for p not in P or p>=z. Then A=prod_(p<z)(1-ρ(p))^(-1)=V(z)^(-1).
- For m|P(z), A(m)=a(m)sum_n α(n)=ρ(m)A as printed. [note: α(n) undefined; a(n) used elsewhere.]
- [p. 262] S(A^m,P,l(m))=sum_(n,m|n,(n,P(l(m)))=1)a(n)=sum_(k,(k,P(l(m)))=1)a(mk)=ρ(m)V(l(m))/V(z).
- S(a,P,z)=a(1)=1. Apply Theorem 21.3 and multiply by V(z): V(z)=sum_(m|P(z))µ(m)σ^±(m)ρ(m)+sum_(m|P(z))µ(m)τ^±(m)ρ(m)V(l(m)). Combine (21.13),(21.14). [note: printed Theorem 21.4's ρ(p)<p and R^± expression differ from this derivation; see Results.]

#### [p. 262] 21.1.1 Exercises (statements, proofs not supplied)
1. h even positive integer, R(x;h)=card{p_1<=x,p_2<=x:p_1-p_2=h}. Multiplicative g with g(2)=0,g(p)=1/(p-2) for p>2,g(p^k)=0 for k>=2; L=sum_(n<=D,(n,2h)=1)g(n).
- [p. 263] f(q)=#pairs positive squarefree l,m<=D, [l,m]=q.
- (a) Prove R(x;h)<=li(x)L^(-1)+D+sum_(q<=D,(q,h)=1) f(q)|π(x;q,h)-li(x)/φ(q)|. [note: q<=D as printed despite lcm of l,m<=D possibly as large as D^2.]
- (b) For squarefree n prove g(n)=φ(n)^(-1)sum_(m|n)g(m), and L=sum_(m<=D,(m,2h)=1)(g(m)/φ(m))sum_(l<=D/m,(l,2hm)=1)µ(l)^2/φ(l). [note: first identity cannot hold at n=2; subsequent sum excludes 2.]
- (c) For Y>=1 show (k/φ(k))sum_(l<=Y,(l,k)=1)µ(l)^2/φ(l)>=sum_(m<=Y)µ(m)^2/φ(m)>=log Y (cf. after (3.18)).
- (d) Prove L>=sum_(m<=D,(m,2h)=1)(g(m)φ(2hm)/(2hmφ(m)))log(D/m)=(log D)(φ(2h)/(2h))prod_(p not dividing 2h)(1+1/(p(p-2)))+O(1).
2. Uniformly x,h prove R(x;h)<=(4S(h)x/(log x)^2)(1+O(loglog x/log x)), where S(h)=c(h)=(2h/φ(2h))prod_(p not dividing 2h)p(p-2)/(p-1)^2=c prod_(p|h,p>2)(p-1)/(p-2), c(h) Corollary 3.14, c Theorem 3.10 and (20.28) (cf. Exercise 19.2.8 with k=2 as cited).
[p. 264]
3. J<=H<=log N: from (20.35) and Exercise 2 show (1/2)HN log N+2sum_(h=1..J)(H-h)R(N,h)+8sum_(h=J+1..H)(H-h)S(h)N>=H^2 N+O(HN(loglog N)^2). [note: here log N included in first term, unlike (20.35).]
- (a) Deduce (1/2)HN log N+2sum_(h=1..J)(H-h)R(N,h)+4(H-J)^2 N>=H^2 N+O(HN(loglog N)^2).
- (b) J=((2+sqrt(3))/8+ε)log N,H=((3+2sqrt(3))/12)log N. Prove for large N sum_(h=1..J)(H-h)R(N,h)>0.
- (c) Prove liminf_(n->inf)(p_(n+1)-p_n)/log p_n<=(2+sqrt(3))/8=0.466506....
4. x large real; R(n)=sum_(3<=p_1<=x,p_2>=3,p_1+p_2=n)log p_1. f_n multiplicative with f_n(p^k)=1/(p-2) when k=1,p not dividing n,p odd, f_n(p)=0 otherwise as printed. [note: otherwise rule uses p not p^k.] y=x(log x)^(-B) for suitable B; L(n)=sum_(q<=sqrt(y))f_n(q).
- (a) Prove sum_(x<n<=2x)R(n)L(n)<=sum_(x<n<=2x,R(n)>0)ϑ(x)+O(x^2(log x)^(-A)).
- [p. 265] (b) Prove L(n)>=(prod_(p|n,p>2)(p-2)/(p-1))sum_(q<=sqrt(y),2 not dividing q)µ(q)^2/φ_1(q), φ_1(q)=prod_(p|q)(p-2).
- (c) Prove card{n in (x,2x]:R(n)>0}>=(log y/(4ϑ(x)))int_3^(2x)min(u,2x-u)/log u du+O(x(log x)^(-1)).
- (d) N(x) count even n<=x sum of two odd primes. Deduce liminf_(x->inf)N(x)/x>=1/4.
5. s>=3,k>=2, N(Y)=#ordered integer s-tuples y in [1,Y]^s with y_1^k+...+y_s^k prime. Prove N(Y)<<Y^s/log Y.
6. C>=1,0<=ρ(p)<=C/p, |R(m)|<=mρ(m) for m|P(z), k in N.
- (a) Prove sum_(m|P(z),ω(m)<=k)µ(m)R(m)<=C^k z^k, and sum_(m|P(z),ω(m)=k+1)ρ(m)V(l(m))/V(z)<=((sum_(p<z)ρ(p))^(k+1)/(k+1)!)exp(sum_(p<z)1/(1-ρ(p))). [note: exponent printed 1/(1-ρ(p)), not ρ(p)/(1-ρ(p)); (b) requires stronger estimate.]
- [p. 266] (b) If constants κ>=0,C_1>=0 satisfy sum_(p<z)ρ(p)<κ loglog z+C_1 for z>=3, prove sum_(m|P(z),ω(m)=k+1)ρ(m)V(l(m))/V(z)<<((κ loglog z+C_1)^(k+1)/(k+1)!)(log z)^κ.
- (c) Take σ^± indicators of D^± in (21.6) or otherwise; prove XV(z)-E(2r-1)<=S(A,P,z)<=XV(z)+E(2r), E(k)<<[XV(z)/(k+1)!](κ loglog z+C_1)^(k+1)(log z)^κ+(Cz)^k.
- (d) Show exists C_2>0 such that for 3<=z<=exp(C_2 log X/loglog X), S(A,P,z)=XV(z)(1+O((log z)^(-10)))+O(X^(1-C_2)).

[p. 266] Section boundary: Exercise 21.1.1(6d) above completes §21.1; resume at §21.2 on this page. Progress line counts fully covered pages.

### [p. 266] 21.2 The Rosser–Iwaniec sieve
- Initially κ fixed; convergence proved here for κ=1, method adaptable to all κ, best known for 0<κ<=1 and optimal for κ=1/2 and 1. Introduce y>=2 and
(21.16) β>=1.
- [p. 267] υ^±(m)=0 when µ(m)=∓1 and l(m)>=(y/m)^(1/β), 1 otherwise. σ^±(1)=1, σ^±(m)=prod_(u=1..k)υ^±(p_1...p_u) for m=p_1...p_k, p_1>...>p_k. τ^±(m)=σ^±(m/l(m))-σ^±(m)=σ^±(m/l(m))(1-υ^±(m)).
- σ^±,τ^± in {0,1}; σ^±(m)=0 for m>y; τ^±=1 => υ^±=0 => µ(m)=∓1, hence source prints
(21.17) ±µ(m)τ^±(m)>=0 for all m|P(z).
[note: printed ± disagrees with µ(m)=∓1 and (21.12), whose sign is ∓.]
- D_k(y,z)={m=p_1...p_k|P(z):p_1>...>p_k, p_1...p_(k-1)p_k^(β+1)>=y and p_1...p_(k-2j-1)p_(k-2j)^(β+1)<y for 1<=j<k/2}. When k>=3 odd text says j=1 interpreted as p_1^(β+1)<y. [note: index j=1 refers to last preceding test, which reaches p_1 only for k=3; text preserved.]
(21.18) S_k(y,z)=sum_(m in D_k(y,z))ρ(m)V(l(m)).
- S_k=0 if k>=3 and 2^(β+k-2)>=y, so sums finite.

#### [p. 267-268] Theorem 21.5
- The main terms follow by identifying τ^±=1 with stopped products D_k of odd/even lengths, respectively, and Theorem 21.4.
- For m=p_1...p_k with σ^±(m)!=0, text says υ^±(q)=1 for q|m; for u=k or k-1 have p_u^(β+1)p_(u-1)...p_1<y. Since β>=1, m<y. Thus (21.19).
- [note: σ as defined ensures υ=1 for prefix products, not all divisors q|m; the prefix condition suffices for displayed bound.]

#### [p. 268] Recursions and continuous approximants
(21.20) g_k(y,s)=V(y^(1/s))^(-1)S_k(y,y^(1/s)) (s>0,k>=1).
- For k>=2, m in D_k iff m=pm' with m' in D_(k-1)(y/p,p), p<z and, if k odd>=3, p<y^(1/(β+1)). Indeed divide each stop and prior-prefix inequality by p_1; odd k has additional initial condition.
- [p. 269] S_(2r+1)(y,z)=sum_(p<min(y^(1/(β+1)),z))ρ(p)S_(2r)(y/p,p); S_(2r)(y,z)=sum_(p<z)ρ(p)S_(2r-1)(y/p,p).
(21.21) g_(2r+1)(y,s)=sum_(max(β+1,s)<log y/log p)ρ(p)(V(p)/V(y^(1/s)))g_(2r)(y/p,log y/log p-1).
(21.22) g_(2r)(y,s)=sum_(s<log y/log p)ρ(p)(V(p)/V(y^(1/s)))g_(2r-1)(y/p,log y/log p-1).
- When s<=β+1, g_(2r+1)(y,s)V(y^(1/s)) independent of s, so
(21.23) g_(2r+1)(y,s)=V(y^(1/(β+1)))/V(y^(1/s))*g_(2r+1)(y,β+1).
- S_1=sum_(y^(1/(β+1))<=p<z)ρ(p)V(p), zero for z<=y^(1/(β+1)). If z>y^(1/(β+1)), use
(21.24) sum_(m=1..n)x_m prod_(l=1..m-1)(1-x_l)=1-prod_(l=1..n)(1-x_l)
(induction) to obtain S_1=V(y^(1/(β+1)))-V(z).
(21.25) g_1(y,s)=V(y^(1/(β+1)))/V(y^(1/s))-1 (0<s<=β+1); 0 (s>β+1).
- [p. 270] Assume for positive C
(21.26) V(w)/V(z)<(log z/log w)^κ(1+C/log w) (2<=w<z).
- Thus
(21.27) g_1(y,s)<G_1(s)+C(β+1)^(κ+1)/(s^κ log y),
where
(21.28) G_1(s)=(β+1)^κ s^(-κ)-1 (0<=s<β+1); 0 (s>=β+1).
[note: s=0 included in printed branch, formula singular there for κ>0.]

#### [p. 270] Lemma 21.6
- sum_(w<=p<z)ρ(p)<=log(V(w)/V(z)); (21.26), log(1+t)<=t give (21.29).
- T(t)=sum_(y^(1/t)<=p<y^(1/s))ρ(p)V(p)/V(y^(1/s)).
[p. 271]
(21.31) weighted sum in (21.30)=T(u)η(u)-int_s^u T(t)η'(t)dt.
- By (21.24),(21.26), T(t)=V(y^(1/t))/V(y^(1/s))-1<(t/s)^κ-1+Ct^(κ+1)/(s^κ log y).
- Since η'<=0, substitute upper bound in both terms (21.31): <=((u/s)^κ(1+Cu/log y)-1)η(u)-int_s^u((t/s)^κ(1+Ct/log y)-1)η'(t)dt.
- Integrate by parts: <=Csη(s)/log y+int_s^u(κt^(κ-1)/s^κ+C(κ+1)t^κ/(s^κ log y))η(t)dt.
- In second term involving C use η(t)<=η(s), integrate to get (21.30).

#### [p. 271] Defining G_k and f_±
- (21.21),(21.22) suggest g_(k+1)(y,s) approximately sum_(s<log y/log p)ρ(p)(log y/(s log p))^κ G_k(log y/log p-1), approximated by s^(-κ)int_s^inf κt^(κ-1)G_k(t-1)dt.
(21.32) G_(2r)(s)=s^(-κ)int_s^inf κt^(κ-1)G_(2r-1)(t-1)dt (s>=β).
(21.33) G_(2r+1)(s)=s^(-κ)int_(max(β+1,s))^inf κt^(κ-1)G_(2r)(t-1)dt (s>0).
- [p. 272] G_1(t-1)≍(t-1)^(-κ) near 1, require β>=1 for κ<1, β>1 for κ>=1. Induction G_k(s)=0 for s>=β+k.
(21.34) h_(2q-1)(y,s)=sum_(r=1..q)g_(2r-1)(y,s).
(21.35) h_(2q)(y,s)=sum_(r=1..q)g_(2r)(y,s).
(21.36) H_(2q-1)(s)=sum_(r=1..q)G_(2r-1)(s).
(21.37) H_(2q)(s)=sum_(r=1..q)G_(2r)(s).
- Target approximation, for some δ>0:
(21.38) XV(z)(f_-(s)+O(s^(1-κ)exp(-s)/(log y)^δ))-R*<=S(A,P,z)<=XV(z)(f_+(s)+O(s^(-κ)exp(-s)/(log y)^δ))+R*,
where
(21.39) f_+(s)=1+sum_(r=1..inf)G_(2r-1)(s) (s>0),
(21.40) f_-(s)=1-sum_(r=1..inf)G_(2r)(s) (s>=β).
- If convergence justified, (21.28),(21.32),(21.33) give f_+ differentiable except at β+1 and continuous there, f_- differentiable for s>β and right continuous at β.
[p. 273]
(21.41) f_+(s)=(β+1)^κ f_+(β+1)s^(-κ) (0<s<β+1).
(21.42) (s^κ f_+(s))'=κs^(κ-1)f_-(s-1) (s>β+1).
(21.43) (s^κ f_-(s))'=κs^(κ-1)f_+(s-1) (s>β).
- Matches heuristic (21.9),(21.10).

### [p. 273] 21.2.1 Convergence
- Henceforth κ=1, 1.75<=β<=3.

#### [p. 273] Lemma 21.7
- Write ϖ(s)=ϖ(s,β). If s>β+2 then ϖ(s)=exp(s)s^(-1)int_s^inf (t-1)^(-1)exp(2-t)dt.
- ϖ'(s)=exp(s)(s-1)s^(-2)int_s^inf (t-1)^(-1)exp(2-t)dt-exp(2)s^(-1)(s-1)^(-1)<exp(2)(1/s^2-1/(s(s-1)))<0.
- Hence ϖ(s)<=ϖ(β+2)<exp(2)/((β+2)(β+1))<=16 exp(2)/165<1.
- [p. 274] For β<=s<=β+2, ϖ(s)=exp(s-β)s^(-1)(log((β+1)/(s-1))+I(β)), I(β)=int_0^inf exp(-u)/(β+1+u)du.
- Endpoint β: ϖ(β)=β^(-1)log(1+2/(β-1))+I(β)/β, decreasing in β, <=(4/7)(log(11/3)+I(7/4))<(4/7)(log(11/3)+4/11)<1. Other endpoint bounded above.
- Interior maximum s_0: ϖ'(s)=exp(s-β)(s-1)s^(-2)(log((β+1)/(s-1))+I(β))-exp(s-β)/(s(s-1)), derivative zero gives
(21.44) log((β+1)/(s_0-1))+I(β)=s_0/(s_0-1)^2.
- ϖ''(s)=exp(s-β)(1/s-2/s^2+2/s^3)(log((β+1)/(s-1))+I(β))+exp(s-β)((2s-1)/(s^2(s-1)^2)-1/s^2-1/(s(s-1))).
- [p. 275] By (21.44), ϖ''(s_0)=exp(s_0-β)(s_0^2+1-(s_0-1)^2-s_0(s_0-1))/(s_0^2(s_0-1)^2)=exp(s_0-β)s_0(3-s_0)/(s_0(s_0-1)^2) as printed. [note: second denominator lacks one s_0 relative to first expression; sign conclusion unaffected.]
- At maximum ϖ''<=0, so s_0>=3. Again (21.44): ϖ(s_0)=exp(s_0-β)/(s_0-1)^2. exp(y)/(y-1)^2 increasing for y>=3, s_0<=β+2, hence <=exp(2)/(β+1)^2<=16 exp(2)/121<1. Positivity immediate.

#### [p. 275] Convergence majorants
- Choose δ>0 by (7/3)^δ=Υ^(-1/6).
(21.45) E_+(s)=s^(-1)exp(-max(s-1,β)), E_-(s)=Υ^(1/2)exp(-s) (s>0).
- With θ=Υ^(1/3), 0<θ<1, Lemma 21.7 gives
(21.46) s^(-1)int_s^inf (t/(t-1))^δ E_+(t-1)dt<=θ E_-(s) (s>=β).
(21.47) s^(-1)int_(max(s,β+1))^inf (t/(t-1))^δ E_-(t-1)dt<=θ E_+(s) (s>0).
(21.48) E_(2r)(s)=E_-(s), E_(2r-1)(s)=E_+(s).
- Induction in (21.32),(21.33), starting (21.28), yields
(21.49) G_k(s)<<θ^k E_k(s)
for odd k,s>0 and even k,s>=β.
- [p. 276] Thus H_(2q-1),H_(2q) converge locally uniformly on s>0,s>=β, respectively. It suffices to show some C_1>0 with
(21.50) h_q(y,s)<H_q(s)+C_1 E_q(s)(log y)^(-δ)
for odd q,s>0 and even q,s>=β.

#### [p. 276] Lemma 21.8
- (21.50), Theorem 21.5, (21.39),(21.40) give sieve inequalities as stated; (21.51),(21.53),(21.54) from (21.41)-(21.43); (21.55) from (21.39),(21.40),(21.49),(21.45). Extend f_-=0 to 0<s<β since bound trivial there.
- (21.55), continuity => f_±(s)>0 for s>s_0 some s_0>=β. If f_-(β)>=0, induction from (21.51),(21.53),(21.54) shows sf_±(s) strictly increasing on [β+k-1,β+k] and positive for s>β.
(21.56) choose β minimizing inf{t>=0:f_-(s)>0 for all s>t} (sieving limit).
- [p. 277] Prove (21.50) by induction on q. q=1 from (21.27),(21.34),(21.36). Suppose q>=2 and result for q-1.
- (21.21),(21.22), induction: g_k(y,s)=0 for s>=β+k; g_k(y,s)<=V(y^(1/s))^(-1)sum_(p_k<...<p_1<y^(1/s))g(p_1...p_k) with g of (21.7).
(21.57) g_k(y,s)=0 for s>=min(β+k,log y/log 2).
(21.58) g_k(y,s)<=V(y^(1/s))^(-1)(1/k!)(sum_(p<y^(1/s))g(p))^k.
- Restrict s<log y/log 2. For bounded y>=2,s>=1, (21.58) gives g_k<<C_2^k/k!, hence h_q<<sum_(k>s-β)C_2^k/k!<=C_1 E_q(s)(log y)^(-δ) if 2<=y<=y_0 with C_1=C_1(y_0), by (21.45),(21.48). May assume
(21.59) y>y_0, s<log y/log 2.
- For now assume
(21.60) s>=β when q odd, s>=β+1 when q even.
[note: opposite parity thresholds to those used in ensuing recursion on p. 278; retained.]
- By (21.34),(21.35),(21.57),(21.58), h_(2r-1)+h_(2r)<=V(y^(1/s))^(-1)sum_(s-β<k<=2r)(sum_(p<y^(1/s))g(p))^k/k!.
- [p. 278] For Y>=1, (21.26), Lemma 21.6 give h_q<=V(y^(1/s))^(-1)sum_(s-β<k<=2r)(Y sum_(p<y^(1/s))g(p))^k Y^(-k)/k! <<s^(-1)(log y)Y^(β-s) exp(Y(loglog y-log s+C)).
- Y=s^(1/2), (21.59): h_q<E_q(s)(log y)^(-1) if s>=(loglog y)^3, hence (21.50). Remains s<w=(loglog y)^3. Prove stronger, some 0<θ_0<1:
(21.61) h_q(y,s)<H_q(s)+θ_0 C_1 E_q(s)(log y)^(-δ).
- Now suppose s>=β for even q, s>=β+1 for odd q. (21.21),(21.22),(21.34),(21.35): h_q(y,s)=V(y^(1/w))/V(y^(1/s))*h_q(y,w)+sum_(y^(1/w)<=p<y^(1/s)) g(p)V(p)/V(y^(1/s))*h_(q-1)(y/p,log y/log p-1) as printed. [note: recursion uses g(p), not ρ(p) of (21.21),(21.22); applying Lemma 21.6 subsequently requires ρ(p).]
- By induction and high-s estimate <=(1+Cw/log y)w E_q(w)/(s log y)+sum_(y^(1/w)<=p<y^(1/s))g(p)V(p)/V(y^(1/s))*[H_(q-1)(log y/log p-1)+C_1 E_(q-1)(log y/log p-1)/(log(y/p))^δ].
- H_(q-1),E_(q-1),s E_q(s) decreasing for s>=β. Lemma 21.6 as invoked gives <=s^(-1)int_s^w [H_(q-1)(t-1)+C_1 E_(q-1)(t-1)/((1-1/t)^δ(log y)^δ)]dt+(Cw^2/(s log y))[H_(q-1)(s-1)+C_1 E_(q-1)(s-1)/((1-1/s)^δ(log y)^δ)]+O(E_q(s)(log y)^(-1)).
- By (21.32),(21.33),(21.36),(21.37) first integral without E term <=H_q(s).
- [p. 279] (21.46)-(21.48): s^(-1)int_s^w C_1 E_(q-1)(t-1)(1-1/t)^(-δ)dt<=C_1 θ E_q(s); remaining boundary error <<E_q(s)(log y)^(-1/2) by (21.45),(21.48),(21.49). Thus (21.61) when (21.60) holds as asserted. [note: display omits (log y)^(-δ) from this integral because factored out above; parity condition noted at (21.60).]
- For odd q=2k-1,0<s<=β+1, use (21.61) at β+1. (21.23),(21.25),(21.34): h_(2k-1)(y,s)=V(y^(1/(β+1)))/V(y^(1/s))*(1+h_(2k-1)(y,β+1))-1.
- By (21.26),(21.61) <=-1+((β+1)/s)(1+C(β+1)/log y)(1+H_(2k-1)(β+1)+θ_0 C_1 E_(2k-1)(β+1)/(log y)^δ)<(β+1)/s+((β+1)/s)H_(2k-1)(β+1)-1+C_1 E_+(s)/(log y)^δ.
- By (21.28),(21.32),(21.33),(21.36), first three terms equal H_(2k-1)(s). Thus (21.50).

### [p. 279] 21.2.2 The differential delay equations
- κ=1, f_± satisfy (21.51),(21.53)-(21.55). S_+(s)=f_+(s)+f_-(s)-2, S_-(s)=f_+(s)-f_-(s) => (s S_±(s))'=±S_±(s-1).
- [p. 280] Differentiable for s>β,s!=β+1, continuous at β+1 and from right at β. Compare Buchstab w (7.38) and Dickman (7.4).
(21.62) s φ'_±(s)=∓φ_±(s+1).
- Associated I_±(s)=s S_±(s)φ_±(s)±int_(s-1)^s S_±(t)φ_±(t+1)dt.
- φ_-(s)=s-1 solves minus case; define φ_+(s)=int_0^inf exp(-(sx+int_0^x (exp(-y)-1)/y dy))dx as printed. [note: inner exp(-y)-1 with outer minus gives opposite sign to formula on p. 282 involving 1-exp(-y); claimed bounds below fit latter.]
- Text says φ_+ differentiable for s>0 and solves (21.62), 1/(s+1)<φ_+(s)<1/s. S_±(s)<<exp(-s) by (21.55). I'_±(s)=0 for s>β+1, I_±(s)->0 as s->inf.
(21.63) s S_±(s)φ_±(s)∓int_(s-1)^s S_±(t)φ_±(t+1)dt=I_±(s)=0 (s>=β+1).
[note: sign ∓ in printed (21.63) is opposite to ± in definition of I_±; following calculations use original definition.]
- Hence (β+1)S_-(β+1)β=int_β^(β+1)t S_-(t)dt=[t S_-(t)φ_-(t)]_β^(β+1)-int_β^(β+1)(t S_-(t))'φ_-(t)dt.
- [p. 281] β<t<β+1: (t S_-(t))'=-f_+(t-1)=-(β+1)f_+(β+1)/(t-1). Thus β S_-(β)(β-1)=int_β^(β+1)(β+1)f_+(β+1)dt=(β+1)f_+(β+1).
- β S_-(β)=β(f_+(β)-f_-(β))=(β+1)f_+(β+1)-β f_-(β). Hence β f_-(β)=(β-2)(β+1)f_+(β+1) as printed. [note: elimination of displayed identities produces an extra β-1 factor multiplying β f_-(β); zero/sign threshold unchanged.]
- (21.51),(21.53),(21.54) => f_-(s)>f_-(β) for s>β as asserted; (21.56) gives optimal β=2, assumed thereafter.
- Evaluate 3 f_+(3). ν(s)=sφ_+(s)+int_s^(s+1)φ_+(t)dt, ν'(s)=0, limit at inf=1, so 2φ_+(2)+int_2^3 φ(t)dt=1 (φ written without +).
- (21.63) as used: 3 S_+(3)φ_+(3)=-int_2^3 S_+(t)φ_+(t+1)dt=int_2^3 t S_+(t)φ'_+(t)dt=[t S_+(t)φ_+(t)]_2^3-int_2^3(t S_+(t))'φ_+(t)dt.
- [p. 282] Since (tf_+(t))'=0 for t<3, 2 S_+(2)φ_+(2)=-int_2^3(tf_+(t)+tf_-(t))'φ_+(t)dt+2int_2^3φ_+(t)dt=-int_2^3 f_+(t-1)φ_+(t)dt+2(1-2φ_+(2)).
- Thus (2f_+(2)-4)φ_+(2)=-int_2^3 (3f_+(3)/(t-1))φ_+(t)dt+2-4φ_+(2)=3f_+(3)int_2^3 φ'_+(t-1)dt+2-4φ_+(2). Therefore 3f_+(3)φ_+(2)=3f_+(3)(φ_+(2)-φ_+(1))+2 => 3f_+(3)φ_+(1)=2.
- For s>0, (sφ_+(s))'=φ_+(s)-φ_+(s+1), hence φ_+(1)=lim_(s->0+)(φ_+(s)-(sφ_+(s))')=lim_(s->0+)int_0^inf s exp(log x-sx-int_0^x (1-exp(-y))/y dy)dx.
- By (C.11), C_0=-Γ'(1)=-int_0^inf log(y)exp(-y)dy. Split at x, integrate -int_0^x log(y)d(1-exp(-y))+int_x^inf log(y)d(exp(-y)) by parts: C_0=-log x+int_0^x (1-exp(-y))/y dy-int_x^inf exp(-y)/y dy.
- [p. 283] Substitute: φ_+(1)=lim_(s->0+)int_0^inf s exp(-sx-C_0-int_x^inf exp(-y)/y dy)dx=lim_(s->0+)int_0^inf exp(-t-C_0-int_(t/s)^inf exp(-y)/y dy)dt=exp(-C_0). Thus 3f_+(3)=2exp(C_0).

#### [p. 283] 21.2.1 Exercises (number as printed; statements, proofs not supplied)
1. 0<κ<=1, 1<=β<=1+κ for 0<κ<=1/2 and 1+(2κ-1)^2<=β<=1+κ for 1/2<=κ<=1. Let ρ(s)=κ exp(s)s^(-κ)(s+1)^(κ-1)int_s^inf κt^(κ-1)(t-1)^(-κ)exp(-max(β,t-2))dt. Prove sup_(s>=β)ρ(s)<1.
2. κ=1/2, (21.41)-(21.43), f_±(s)=1+O(exp(-s)) as s->inf, f_-(s)=0 for s<β. Let S_+(s)=f_+(s)+f_-(s)-2, S_+(s)=f_+(s)-f_-(s) as printed [note: second S_+ should correspond to S_-].
- (a) For s>β prove (s^(1/2)S_±(s))'=±(1/2)s^(-1/2)S_±(s-1), s S'_±(s)=-(1/2)S_±(s)±(1/2)S_±(s-1). [note: as in κ=1 case, plus equation generally needs s>β+1.]
- (b) For s>0 prove (sφ_±(s))'=(1/2)φ_±(s)∓(1/2)φ_±(s+1) satisfied by [p. 284] φ_+(s)=int_0^inf exp(-sx-(1/2)int_0^x (1-exp(-u))/u du)dx, φ_-(s)=1 respectively, φ_+(s)~1/s as s->inf.
- (c) For s>=β, I_±(s)=s S_±(s)φ_±(s)±(1/2)int_(s-1)^s S_±(t)φ_±(t+1)dt, prove I_±(s)=0.
- (d) Prove βf_-(β)=(β+1)^(1/2)f_+(β+1)(β-1)^(1/2), optimal β=1.
- (e) β=1, ν(s)=sφ_+(s)+(1/2)int_s^(s+1)φ_+(t)dt. Show ν(s)=1 and s(f_+(s)+f_-(s))φ_+(s)+int_(s-1)^s (1/2)(f_+(t)+f_-(t))φ_+(t+1)dt=2, f_+(1)=2/φ_+(1).
- (f) Prove φ_+(1)=exp(-C_0/2)Γ(1/2), f_+(s)=s^(-1/2)(2exp(C_0)/π)^(1/2) (s<=2).

### [p. 284] 21.3 The linear sieve

#### [p. 284-285] Theorem 21.9
- Lemma 21.8 and §21.2.2 with optimal β=2, normalization 3 f_+(3)=2exp(C_0) give (21.64),(21.65),(21.67)-(21.69) as stated. Integrate delay equations to obtain (21.66); f_+ then differentiable also at 3.
- Further explicit formulas:
(21.70) f_+(s)=2exp(C_0)s^(-1)(1+int_3^s log(u-2)/(u-1) du) (3<=s<=5).
(21.71) f_-(s)=(2exp(C_0)/s)(log(s-1)+int_4^s (log(u-3)/(u-2))log((s-1)/(u-1))du) (4<=s<=6).
[note: proof of (21.71) not separately supplied; printed integrand/limits retained.]
- Asymptotic formula when s large follows from (21.69); for small s next section shows best possible.

#### [p. 285] Corollary 21.10
- (21.19), hypothesis bound R*, (21.69), and Theorem 21.9.

#### [p. 286] 21.3.1 Exercises (statements, proofs not supplied)
1. (Vaughan 1976; Iwaniec 1978b) a in Z,n in N,n>1,X>=2,P=prod_(p<X)p, T(h,n)=sum_(m=a+1..a+h,(m,n)=1)1, S(h,X)=sum_(m=a+1..a+h,(m,P)=1)1.
- (a) Prove S(h,X)<=T(h,n)+ω(n)(h/X+1).
- (b) As §7.3 let g(n) least length such that any g(n) consecutive integers contain at least one coprime to n. Prove g(n)<<ω(n)^2(log(2ω(n)))^4.
2. Odd prime p, G(p) least positive primitive root mod p. Prove GRH implies G(p)<<(log p)^(6+ε).

### [p. 286] 21.4 The Selberg examples

#### [p. 287] Optimality of the sieve
- T_-(X,z)+T_+(X,z)=2Φ(X,z), T_-(X,z)-T_+(X,z)=2Ξ(X,z), Ξ(X,z)=sum_(n<=X,(n,P(z))=1)λ(n). Φ counts integers composed of primes >=z, asymptotics by Buchstab w(log X/log z); Ξ also satisfies Buchstab-type recurrence, related to Dickman ρ. Theorem 7.11 suffices for Φ when log X/log z<<1.
- (21.55) f_±(log X/log z)=1+O(exp(-log X/log z)); upper/lower bounds asymptotic when z<=exp((log X)^(2/3)). For s>=2+δ, f_-(s)≍1; for s>=1, f_+(s)≍1. Parity problem: sieve unable in general to distinguish odd/even total number of prime factors.
- Put y=X exp(-(loglog X)^3), R(m)=sum_(n<=X,m|n)a_±(n)-Xρ(m), [p. 288] ρ(m)=1/m. sum_(m<=y)|R(m)|<=y+sum_(m<=y)sum_(l<=X/m)λ(l) as printed. [note: absolute value of inner Liouville sum missing in display; subsequent estimate used in modulus.]
- Exercise 6.2.11: sum_(l<=X/m)λ(l)<<Xm^(-1)exp(-c(log(X/m))^(1/2))<<Xm^(-1)exp(-c(loglog X)^(3/2)).
(21.72) sum_(m<=y)|R(m)|<<X(log X)^(-3).
- f_±(s)=f_±(log X/log z)+O((log X)^(-1/2)). Theorem 21.9 would give XV(z)f_-(log X/log z)(1+O((log X)^(-δ)))+O(X(log X)^(-3/2))<=T_±(X,z)<=XV(z)f_+(log X/log z)(1+O((log X)^(-δ)))+O(X(log X)^(-3/2)) as printed. Theorem 21.11 shows f_- cannot increase, f_+ cannot decrease.

#### [p. 288] Theorem 21.11
- Start range
(21.73) X^(1/2)<z<=X/log X.
(21.74) T_±(X,z)=1∓λ(1)+sum_(z<p<=X)(1∓λ(p)).
- Hence T_±=(1±1)X/log X+O(X/(log X)^2)=(1±1)XV(z)exp(C_0)log z/log X+O(X/(log X)^2) by PNT, Mertens.
[p. 289]
(21.75) T_±(X,z)=XV(z)f_±(log X/log z)+O(X/(log X)^2).
- Adapt Lemma 21.2, λ(p)=-1: if 2<=z<=w,
(21.76) T_±(X,z)=T_±(X,w)+sum_(z<=p<w)T_∓(X/p,p).
- Aim for all X>X_0, integers 3<=k<=(log X)^(1/3)+1, X^(1/k)<z<=X^(1/(k-1)):
(21.77) T_±(X,z)-XV(z)f_±(log X/log z) Big)<=CXk^3 loglog X/(log X)^2.
[note: printed unmatched "Big)" and no absolute value on LHS; intended error bound used below.]
- If X^(1/(k+1))<z<=p<X^(1/k), then (X/p)^(1/k)<=p<(X/p)^(1/(k-1)). For k=2, gap where (X/p)/log(X/p)<p<=X/p, because (21.73) excludes it.
- Treat (X/log X)^(1/2)<=z<=X^(1/2) separately: difference from (21.74) comprises additional pairs z<=p_1<=p_2<=X/p_1, contribution sum_(p_1,p_2)(1∓1)<<sum_(z<p<=X^(1/2)) X/(p log X)<<X loglog X/(log X)^2. Thus analogous base estimate.
- [p. 290] Remains X^(1/3)<=z<w=(X/log X)^(1/2). For z<=p<=w, X^(1/3)<=p<(X/log(X/p))^(1/2), so (X/p)^(1/2)<=p<(X/p)/log(X/p); apply (21.75) with X/p,p and above base estimate at w.
(21.78) T_±(X,z)=XV(w)f_±(log X/log w)+sum_(z<=p<w)Xp^(-1)V(p)f_∓(log X/log p-1)+O(X loglog X/(log X)^2).

#### [p. 290] Lemma 21.12
- Partial summation: prime sum in lemma =sum_(z<=p<w)V(p)p^(-1)[f_∓(log X/log w-1)+int_p^w f'_∓(log X/log u-1)log X/(u(log u)^2)du].
- Swap sum,integral and (21.24): =(V(z)-V(w))f_∓(log X/log w-1)+int_z^w (V(z)-V(u))f'_∓(log X/log u-1)log X/(u(log u)^2)du.
- Mertens Theorem 2.7(e): V(w)=V(z)(log z/log w)(1+O(1/log z)).
- [p. 291] Thus source writes above as V(z)(1+O(1/log z))*[(1-log w/log z)f_∓(log X/log w-1)+int_z^w (1-log z/log u)f'_∓(log X/log u-1)log X/(u(log u)^2)du]. [note: first log ratio inverted relative to preceding Mertens formula.]
- t=log X/log u changes integral to int_(log X/log w)^(log X/log z)(1-t log z/log X)f'_∓(t-1)dt. Integrate by parts, (21.67),(21.68), yielding prime sum V(z)(1+O(1/log z))*(log z/log X)int_(log X/log w)^(log X/log z) f_∓(t-1)dt=V(z)(1+O(1/log z))*(f_±(log X/log z)-(log z/log w)f_±(log X/log w)).
- Hence add V(w)f_±(log X/log w): result V(z)f_±(log X/log z)(1+O(1/log z))+O((V(z)/log w)f_±(log X/log w)). Use monotonicity of sf_±(s) to absorb last error, concludes lemma.

#### [p. 291] Theorem 21.11 (continued)
- Lemma 21.12 on (21.78) proves (21.77) for k=3. Assume (21.77) for some 3<=k<=(log X)^(1/3); X^(1/(k+1))<z<=X^(1/k); w=X^(1/k). For z<=p<w, (X/p)^(1/k)<=p<(X/p)^(1/(k-1)).
- Apply inductive (21.77) to X,w and X/p,p in (21.76). Then T_±(X,z)-XV(w)f_±(log X/log w)-sum_(z<=p<w)(X/p)V(p)f_∓(log X/log p-1)<=CXk^3 loglog X/(log X)^2+sum_(z<=p<w)CXk^3 loglog X/(p(log(X/p))^2) as printed.
- [p. 292] Lemma 21.12: T_±(X,z)-XV(z)f_±(log X/log z)<=CXk^3 loglog X/(log X)^2+C_1 X(k+1)^2/(log X)^2+(C_1 k^5 loglog X/((k-1)^2(log X)^2))(1/k+k/log X). [note: last displayed summand in source lacks factor X; bounds written one-sided as at (21.77).] For k<=(log X)^(1/3), suitable C yields (21.77) for k+1.
- For exp((log X)^(2/3))<=z<=X/log X, (log z)^(5/3)>=(log X)^(10/9). Choose k with k-1<log X/log z<=k, then k<(log X)^(1/3)+1. (21.77) gives error <<X(log X)loglog X/(log z)^3<<X/(log z)^(4/3), proving theorem as stated.

#### [p. 292] 21.4.1 Exercises (statements, proofs not supplied)
1. Let a_±,S(A^±,P,z),T_±(X,z),V(z) as Theorem 21.11, κ in N. Define a_±^(κ)(n)=sum_(n_1...n_κ=n)prod_(i=1..κ)a_±(n_i), A_±^(κ)=sum_(n in Z)a_±^(κ)(n), X_κ=X^κ, T_±^(κ)(X_κ,z)=S(A_±^(κ),P,z).
- (a) Multiplicative ρ_κ(p^r)=1-(1-1/p)^κ for r=1, 0 for r>1. Prove sum_(p<=z)ρ_κ(p)log p=κ log z+O(1). [p. 293] Some C_κ>0, 2<=w<z => prod_(w<=p<z)(1-ρ_κ(p))^(-1)<(log z/log w)^κ(1+C_κ/log w), i.e. (21.26).
- (b) Prove T_±^(κ)(X_κ,z)=S(A^±,P,z)^κ=T_±(Z,z)^κ as printed. [note: Z not defined here, X used in theorem.]
- (c) exp((log X)^(2/3))<=z<=X/log X, f_±^(1)(s) functions satisfying (21.64)-(21.68). Prove T_±^(κ)(X_κ,z)=X_κ V_κ(z)[f_±^(1)(log X_κ/(κ log z))]^κ+O(X_κ(log z)^(-κ-1/3)), V_κ(z)=prod_(p<z)(1-ρ_κ(p)).
- (d) A_±^(κ)(m)=sum_(n,m|n)a_±^(κ)(n). κ>1,m squarefree: prove A_±^(κ)(m)=sum_(u|m)sum_(v|m/u)µ(v)A_±^(1)(uv)A_±^(κ-1)(m/u), ρ_κ(m)=sum_(u|m)sum_(v|m/u)µ(v)ρ_1(uv)ρ_(κ-1)(m/u).
- (e) R_κ(m)=sum_(n<=X,m|n)a_±^(κ)(n)-X_κρ_κ(m) as printed. [note: convolution support extends to X_κ; n<=X printed here and in following correspondence.] [p. 294] If κ>1,m squarefree prove |R_κ(m)|<=sum_(uv|m)(|R_1(uv)||R_(κ-1)(m/u)|+|R_1(uv)|X_(κ-1)ρ_(κ-1)(m/u)+X_1ρ_1(uv)|R_(κ-1)(m/u)|).
- (f) y=X exp(-(loglog X)^3). Prove some c_κ>0 gives sum_(m<=y)µ(m)^2|R_κ(m)|<<_κ X_κ exp(-c_κ(loglog X)^(3/2)), so X_κρ_κ(m) corresponds to sum_(n<=X,m|n)a_±^(κ)(n) as printed. Hint (21.72).
- (g) Deduce f_±=f_±^(κ) satisfying inequalities (21.8) in dimension κ in N necessarily f_-^(κ)(s)<=f_-^(1)(s/κ)^κ, f_+^(1)(s/κ)^κ<=f_+^(κ)(s) for s>κ. In particular f_-^(κ)(s)=0 (s<=2κ), s^κ f_+^(κ)(s)>=2^κ exp(C_0 κ)κ^κ (κ<s<=3κ), using monotonicity S(A_-^(κ),P,w)<=S(A_-^(κ),P,z) for w>=z. Thus general upper bound from Selberg/Thm 19.12 (Exercise 19.2.8 as cited) and nontrivial range of lower bound cannot be much improved even in large dimension.

[p. 294] Section boundary: Exercise 21.4.1(1g) above and its comment complete §21.4; resume at §21.5 on this PDF page. Progress line counts fully covered pages.

### [p. 294] 21.5 Some applications of sieve theory

#### [p. 295] Theorem 21.13
- For odd squarefree m, A(m)=π(x;m,2), R(m)=A(m)-li(x)/φ(m).
- [p. 296] By (20.24), R*=sum_(m<=y,m|P(z))|R(m)|<<x(log x)^(-A-2).
- Mertens (Theorem 2.7(e)): V(z)=2 prod_(2<p<=z)p(p-2)/(p-1)^2 prod_(p<z)(1-1/p)=c exp(-C_0)/log z+O((log z)^(-2)). [note: product here differs from (21.79); endpoint p<=z as printed.]
- Apply Theorem 21.9 with ρ(m)=1/φ(m) on squarefree odd m, κ=1.
- If x^(1/5)<z, surviving p-2 have at most four factors. For z=y^(1/(2+ε)), (21.66) gives number N_4(x) with all factors >=z:
(21.80) N_4(x)>=2cx log(1+ε)/(log x)^2+O(x(log x)^(-2-δ)).

#### [p. 296] Corollary 21.14
- Bound N_4*(x) for p counted in N_4 with p-2=p_1p_2p_3p_4, z<=p_1<=p_2<=p_3<=p_4<=x/(p_1p_2p_3).
- Fix p_2,p_3,p_4 with z<=p_2<=p_3<=p_4<=x/(z p_2 p_3). Count primes l in [z,p_2] with lp_2p_3p_4+2<=x prime. Upper bound S(B,P,w), w=x^(1/9), P all primes, [p. 297] b(n)=#l with z<=l<=min(p_2,(x-2)/(p_2p_3p_4)), l(lp_2p_3p_4+2)=n.
- pρ(p)=#solutions l(lp_2p_3p_4+2)≡0 mod p. Since w<p_2<=p_3<=p_4, ρ(2)=1/2, ρ(p)=2/p for 2<p<w. X=sum_n b(n)<=x/(p_2p_3p_4), R(m)=B(m)-Xρ(m), |R(m)|<=d(m).
- g(n)=prod_(p|n)ρ(p)/(1-ρ(p)). By Theorem 21.1, S(B,P,w)<= [x/(p_2p_3p_4)]/(sum_(n<=w,n|P(w))g(n))+O(x p_2^(-1)p_3^(-1)p_4^(-1)(log x)^(-10)). As Theorem 3.10, denominator >> (log x)^2. Thus S(B,P,w)<<x/(p_2p_3p_4(log x)^2).
- Sum over primes p_j (j=2,3,4), crudely z<=p_j<=xz^(-3); each reciprocal sum <=log(log(xz^(-3))/log z)+O((log z)^(-1))<<log(1+4ε). Therefore N_4*(x)<<ε^3 x/(log x)^2. Choose ε small and compare (21.80).

#### [p. 298] Theorem 21.15
- Take z=x^(1/10), w=z^(1/3) as printed. [note: w<z contradicts summation ranges below; later bounds/integrals use w=x^(1/3), and p. 303 uses p_1 p_2<=x^(2/3). Retain printed definition.]
- N*(x)=sum_(p<=x,(p-2,P(z))=1)(1-(1/2)sum_(z<=p_1<=w,p_1|p-2)1-(1/2)sum_(p_1p_2p_3=p-2,z<=p_1<=w<=p_2<=p_3)1).
- M_0(x)=#p<=x with p_1^2|p-2 for z<=p_1<=w; M_0<<sum_(z<=p_1<=w)x/p_1^2<<x/z.
- If p-2 has >=2 distinct factors in [z,w], general term <=0. If exactly one factor in [z,w], at most three factors total, and if exactly three the term <=0. Thus
(21.81) N_2(x)>=N*(x)=M_1(x)-M_2(x)-M_3(x)+O(x/z),
M_1=sum_(p<=x,(p-2,P(z))=1)1, M_2=(1/2)sum_(p<=x,(p-2,P(z))=1)sum_(z<=p_1<=w,p_1|p-2)1, M_3=(1/2)sum_(p<=x,(p-2,P(z))=1)sum_(p_1p_2p_3=p-2,z<=p_1<=w<=p_2<=p_3)1. [note: source equality includes O(x/z) although N* is exactly the weighted sum; square-factor exception affects comparison.]
- [p. 299] Theorem 21.13 => M_1>=10c exp(-C_0) f_-(5)x/(log x)^2+O(x/(log x)^(2+δ)). By (21.71):
(21.82) M_1(x)>=(cx/(log x)^2)(8 log 2+int_3^4 (4/u)int_0^(u-3) log(1+t)/(2+t)dt du)+O(x/(log x)^(2+δ)).
- M_2=(1/2)sum_(z<=p_1<=w)sum_(p<=x,p≡2 mod p_1,(p-2,P(z))=1)1. Text gives sum_(p<=x,p≡2 mod p_1m)1=π(x;p_1m,-2); R(l)=π(x;l,-2)-li(x)/φ(l). [note: residue sign differs on two sides of equality, also from p-2 problem.]
- By Bombieri–Vinogradov, sum_(z<=p_1<=w)sum_(m<=x^(1/2)p_1^(-1)(log x)^(-A))|R(p_1m)|<<x/(log x)^(2+δ) for suitable A,δ>0. Upper sieve gives M_2<=(5c exp(-C_0)x/(log x)^2)sum_(z<=p_1<=w)(1/(p_1-1))f_+((5 log x-10 log p_1)/log x)+O(x/(log x)^(2+δ)).
- [p. 300] Mertens Theorem 2.7(d), partial summation => M_2<=(5c exp(-C_0)x/(log x)^2)int_z^w f_+((5 log x-10 log u)/log x)du/(u log u)+O(x/(log x)^(2+δ))<=(5c exp(-C_0)x/(log x)^2)int_3^10 f_+(5-10/t)dt/t+O(x/(log x)^(2+δ)).
- (21.64),(21.70): M_2<=(cx/(log x)^2)(6 log 2+int_3^4 10/(u(5-u))int_0^(u-3) log(1+t)/(2+t)dt du)+O(x/(log x)^(2+δ)).
- Subtract from (21.82): M_1-M_2>=(2cx/(log x)^2)(log 2-int_3^4 (2u-5)/(u(5-u))int_0^(u-3) log(1+t)/(2+t)dt du)+O(x/(log x)^(2+δ)).
- Double integral=int_0^1 log(1+t)/(2+t) int_(t+3)^4 (1/(5-u)-1/u)du dt=int_0^1 (log(1+t)/(2+t))log((2-t)(t+3)/4)dt<=0.029772694.
(21.83) M_1(x)-M_2(x)>=1.3267489 cx/(log x)^2+O(x/(log x)^(2+δ)).
- For M_3 use switching to sieve triple products plus 2:
(21.84) M_3(x)<=(1/2)S(A,P,y)+O(x/z),
a(n)=1 when n=p_1p_2p_3+2<=x+2, z<p_1<=w<=p_2<=p_3, 0 otherwise; P odd primes, y=x^(1/2)(log x)^(-B). [note: with sieve level y the argument requires the triple-product distribution for m<=y.]
- [p. 301] Boundary estimates sum_(w<=p_2<=p_3<=x/(z p_2))1<<x/z (p_1=z case); sum_(p_j>=z,x-2<p_1p_2p_3<=x)1<<1 (use x rather than x-2).
- For m|P(y),m<=y, sum_n a(mn)=sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2),p_1p_2p_3≡-2 mod m)1; automatically (m,p_1p_2p_3)=1 in this count.
- By character orthogonality this equals sum_(χ mod m)(χ(-2)/φ(m))sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2))χ(p_1p_2p_3) as printed; then sum_(q|m)sum_(χ mod q)^*(χ(-2)/φ(m))sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2),(p_1p_2p_3,m)=1)χ(p_1p_2p_3). [note: coefficient χ(-2) rather than conjugate as printed; usual orthogonality uses conjugation on one factor.]
(21.85) R(m)=sum_n a(mn)-X/φ(m),
(21.86) X=sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2))1=sum_n a(n).
[p. 302]
(21.87) R(m)=R*(m)-E(m)/φ(m),
R*(m)=sum_(1<q|m)sum_(χ mod q)^*(χ(-2)/φ(m))sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2),(p_1p_2p_3,m)=1)χ(p_1p_2p_3), E(m)=sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2),(p_1p_2p_3,m)>1)1.
- For m<=y contribution to E(m) from p_1|m <<sum_(w<p_2<=(x/z)^(1/2))x/(p_2 z log x)<<x/(z log x); p_2 or p_3|m contributes <<sum_(z<p_1<=w)x/(p_1 w log x)<<x/(w log x).
(21.88) sum_(m<=y)|E(m)|/φ(m)<<x/z.
- Triangle, m=ql: sum_(m<=y)|R*(m)|<=sum_(1<q<=y)sum_(l<=y/q)1/φ(ql) sum_(χ mod q)^*|sum_(z<p_1<=w<=p_2<=p_3<=x/(p_1p_2),(p_1p_2p_3,l)=1)χ(p_1p_2p_3)|<=sum_(l<=y)1/φ(l) sum_(1<q<=y/l)1/φ(q) sum_χ^*|same sum|.
- [p. 303] Hence <<max_(l<=y)sum_(1<q<=y)(log y)/φ(q) sum_χ^*|same sum|. Since p_2<=(x/p_1)^(1/2), p_1p_2<=p_1^(1/2)x^(1/2)<=x^(2/3), Siegel–Walfisz (Corollary 11.18) applied to p_3 sum gives part q<=(log x)^A <<x(log x)^(-10).
- a(u)=1 if prime u=p_1,z<p_1<=w,p_1 not dividing l, 0 otherwise; b(v)=1 if v=p_2p_3,w<=p_2<=p_3,(p_2p_3,l)=1, 0 otherwise. Inner triple sum=sum_(z<u<=w)sum_(w<v<=x/u)a(u)b(v)χ(uv).
- By (19.33) and dyadic u, sum_(1<q<=Q)(q/φ(q))sum_χ^*|sum_(z<u<=w)sum_(w<v<=x/u)a(u)b(v)χ(uv)|<<(log x)^2(x+Q x^(19/20)+Q^2 x^(1/2)).
- Partial summation with suitable A (and y cutoff above): max_(l<=y)sum_((log x)^A<q<=y)((log y)/φ(q))sum_χ^*|same bilinear sum|<<x(log x)^(-10). Thus sum_(m<=y)|R*(m)|<<x(log x)^(-10); (21.87),(21.88) give same bound for sum |R(m)|.
- [p. 304] Apply Theorem 21.9 in (21.84),(21.85): M_3(x)<=2Xc/log x+O(X(log x)^(-1-δ)+x(log x)^(-10)).
- By (21.86), repeated Theorem 6.9: 2X=int_(x^(1/10))^(x^(1/3)) int_(x^(1/3))^((x/u)^(1/2)) [2x/(v log v log(x/(uv)))]dv du/(u log u)+O(x(log x)^(-3/2))=(2x/log x)int_(1/10)^(1/3) log(2-3w)/(w(1-w))dw+O(x(log x)^(-3/2))<=0.98199041 x/log x+O(x(log x)^(-3/2)).
- Combine (21.81),(21.83) to conclude N(x)>=cx/(3(log x)^2) for large x as printed. [note: N(x) here refers to N_2(x); theorem uses strict >.]

#### [p. 304] Conjecture J and Hooley–Linnik
- For S(z) in (21.91), also S(z)=sum_(q>=1)sum_(a=1..q,(a,q)=1)(S(q,a)^2 µ(q)/(q^2φ(q)))e(-az/q), S(q,a)=sum_(x=1..q)e(ax^2/q). πn area of disk α^2+β^2<=n in R^2. Major-arc heuristic leads to (21.90).
- [p. 305] For n in N:
(21.92) r(n)=card{x,y:x^2+y^2=n,x in Z,y in Z}.
(21.93) χ(m)=(-1)^((m-1)/2) if 2 not dividing m, 0 if 2|m.
(21.94) r(n)=4 sum_(m|n)χ(m) (n in N).
- Unlike divisor sum in Theorem 20.5, main term smaller by log n; divisors near sqrt(n) need cancellation. Hooley idea: replace primes by larger sieve set with asymptotics of Corollary 21.10, use cancellation and account for p with many prime factors in n-p.

#### [p. 305-306] Theorem 21.16 (initial divisor ranges)
- B constant to choose:
(21.95) M=n^(1/2)(log n)^(-B), N=n^(1/2)(log n)^B.
(21.96) R(n)=4X(0,M)+4X(M,N)+4X(N,n)+O(1) by (21.94),
(21.97) X(U,V)=sum_(p<n)sum_(U<m<=V,m|n-p)χ(m).
- If n prime, r(0)=1 contributes O(1). If (m,n)>1 then p|n and m/p|n/p-1, so X(0,M)=sum_(m<=M,(m,n)=1)χ(m)sum_(p<n,p≡n mod m)1+O(n^ε). By (21.95), Corollary 20.3, X(0,M)=li(n)sum_(m<=M,(m,n)=1)χ(m)/φ(m)+O(n(log n)^(3-B)).
- Evaluate sum by Lemma 21.17 below.
- [p. 307] For X(N,n) put m=(n-p)/l. X(N,n)=X(N,n,1)-X(N,n,-1), with X(N,n,±1)=sum_(p<n)sum_(l|n-p,l<(n-p)/N,(n-p)/l≡±1 mod 4)1=sum_(l<n/N)sum_(p<n-lN,p≡n∓l mod 4l)1.
- If d=(n∓l,4l)>1, then p=2 or p|l|n; discard O(n^ε). Corollary 20.3 gives X(N,n,±1)=sum_(l<n/N,(n∓l,4l)=1)li(n-lN)/φ(4l)+O(n(log n)^(3-B)).
- [p. 308] (n∓l,4l)=1 iff (n∓l,2l)=1 iff (n±l,2l)=1, main terms cancel. Thus X(N,n)<<n(log n)^(3-B).

#### [p. 306-307] Lemma 21.17
- 1/φ(m)=(1/m)sum_(l|m)µ(l)^2/φ(l). Thus sum of interest=sum_(l<=M,(l,n)=1)(χ(l)µ(l)^2/(lφ(l)))sum_(k<=M/l)(χ(k)/k)sum_(j|(k,n))µ(j)=sum_(l<=M,(l,n)=1)(χ(l)µ(l)^2/(lφ(l)))sum_(j|n,j<=M/l)(µ(j)χ(j)/j)sum_(m<=M/(lj))χ(m)/m.
- Alternating series test: inner sum=L(1,χ)+O(lj/M)=π/4+O(lj/M). Sum error O(d(n)M^(-1)log M); hence main term (π/4)sum_(j|n,j<=M)µ(j)χ(j)/j sum_(l<=M/j,(l,n)=1)χ(l)µ(l)^2/(lφ(l)).
- Complete l and j sums, error O(d(n)M^(-1)log M); Euler product=(π/4)prod_(p|n)(1-χ(p)/p)prod_(p not dividing n)(1+χ(p)/(p(p-1))), matches (21.91).

#### [p. 308] Theorem 21.16 (middle range, first Cauchy factor)
- Δ(k)=sum_(m|k,M<m<=N)1, Ξ(k)=sum_(m|k,M<m<=N)χ(m).
(21.98) X(M,N)=sum_(p<n,Δ(p-n)>0)Ξ(n-p)<=Y(M,N)^(1/2)Z(M,N)^(1/2) (Cauchy–Schwarz).
[note: displayed one-sided inequality suffices for upper bound only; absolute value follows from Cauchy. Δ(p-n) uses negative argument, while next definition uses n-p.]
(21.99) Y(M,N)=sum_(p<n,Δ(n-p)>0)1, Z(M,N)=sum_(p<n)Ξ(n-p)^2.
[p. 309]
(21.100) 1<α<=3/2.
- Text writes Y=Y_1+Y_2, Y_1=sum_(p<n,Ω(p-n)<=α loglog n)Δ(n-p), Y_2=sum_(p<n,Ω(n-p)>α loglog n)1. [note: upper bound rather than equality in general; Ω(p-n) uses negative argument.]
- Y_1 counts pairs p,m or triples p,l,m with lm=n-p, M<m<=N, Ω(n-p)<=α loglog n. l<n/M=N; cases l<=M(log n)^(-2) contribute <<n(log n)^(-2). Otherwise M(log n)^(-2)<l,m<=N; min(Ω(m),Ω(l))<=(α/2)loglog n.
(21.101) Y_1(M,N)<<Y_3(M,N)+n/(log n)^2,
Y_3=card{m,p:M/log^2 n<m<=N,p<n,m|n-p,Ω(m)<=(α/2)loglog n}.
- By Brun–Titchmarsh (Theorem 3.9), Y_3<<sum_(M(log n)^(-2)<m<=N,Ω(m)<=(α/2)loglog n)n/(φ(m)log n).

#### [p. 310] Lemma 21.18
- (i) As Theorem 7.17, Dirichlet series of ϖ^Ω(m) is ζ(s)^ϖ η(s) where η absolutely convergent for Re s>1-δ for some δ>0. [note: proof refers to earlier theorem, not repeated.]
- (ii) Partial summation using (i), 1/2<=ϖ<=1: sum_(n^(1/2)(log n)^(-B-2)<m<=n^(1/2)(log n)^B)ϖ^Ω(m)/m<<(log n)^(ϖ-1)loglog n. If Ω(m)<=β loglog n, then 1<=(log n)^(-β log β)β^Ω(m), since 0<β<1. Take ϖ=β.
- (iii) Similarly sum_(m<=n)ϖ^Ω(m)/m<<(log n)^ϖ; use corresponding bound for large Ω.

#### [p. 310] Theorem 21.16 (first factor, continued)
- By (21.100), 1<α<2; Lemma 21.18(ii), β=α/2, and m/φ(m)<<loglog n give Y_3<<n(loglog n)^2/(log n)^(2-γ(α/2)). Since γ(α/2)>0, (21.101):
(21.102) Y_1(M,N)<<n(loglog n)^2/(log n)^(2-γ(α/2)).
- [p. 311] Y_2<=Y_4+Y_5, Y_4=card{m<n:Ω(m)>10 loglog n}, Y_5=card{p<n:α loglog n<Ω(n-p)<=10 loglog n}. Lemma 21.18(i): Y_4<sum_(m<n)exp(Ω(m)/2)(log n)^(-5)<<n(log n)^(sqrt(e)-6)<<n/(log n)^2.
- If Ω(n-p)<=10 loglog n and no factor >exp(log n/(20 loglog n)), then n-p<=sqrt(n). Otherwise n-p=rp', p'>exp(log n/(20 loglog n)), Ω(s)>α loglog n-1 as printed [note: s undefined, intended r in following sum], r<n exp(-log n/(20 loglog n)).
- Thus Y_5<=sum_(r<n exp(log n/(20 loglog n)),Ω(r)>α loglog n-1)sum_(p,p',p+rp'=n)1+n^(1/2). [note: sign of exponent printed positive here, contradicting preceding restriction on r and subsequent log(n/r) bound.]
- Let N(n;r)=inner sum. N(n;r)<<n^2/(φ(nr)(log(n/r))^2)<<n(loglog n)^3/(r(log n)^2); trivial if (n,r)>1, otherwise §3.4, Theorem 19.13 or Corollary 21.10 by sieving y<n/r with p|y(n-yy), p<=(n/r)^θ, θ<=1/2. [note: printed polynomial y(n-yy), not y(n-ry).]
- Hence Y_5<<n^(1/2)+[n(loglog n)^3/(log n)^2]sum_(r<=n,Ω(r)>α loglog n-1)1/s as printed. [note: s rather than r in denominator.] Lemma 21.18(iii) => <<n(loglog n)^3/(log n)^(2-γ(α)). Since γ(α)>0, same bound for Y_2.
- [p. 312] Compare (21.102), optimize γ(α/2)=γ(α), α=e/2, giving
(21.103) Y(M,N)<<n(loglog n)^3/(log n)^(2-e(log 2)/2),
2-e(log 2)/2=1.057915....

#### [p. 312] Theorem 21.16 (second Cauchy factor)
- z=exp(log n/(loglog n)^2), P={p<z}, P(z)=prod_(p in P)p, Ncal={r<n:(r,P(z))=1}. Primes p<=z contribute <<n^(ε/2) to Z as stated, Ξ(n-p)<<n^(ε/4).
(21.104) Z(M,N)<=Z_1(M,N)+O(n^ε),
Z_1=sum_(r in Ncal)Ξ(n-r)^2=sum_(M<m_j<=N,j=1,2)χ(m_1m_2)sum_(r in Ncal,m_1|n-r,m_2|n-r)1.
(21.105) n_1=prod_(p|n,p<z)p.
- Inner sum empty if (m_1m_2,n_1)>1, so impose coprimality. Let d=(m_1,m_2), k_j=m_j/d; (k_1,k_2)=1, M<dk_j<=N, [m_1,m_2]=dk_1k_2|n-r.
- [p. 313] D=n^(1/8).
(21.106) Z_1(M,N)=Z_2(M,N)+Z_3(M,N),
Z_2=sum_((k_1,k_2)=1,(dk_1k_2,n_1)=1,M<dk_j<=N,d>D)χ(d^2k_1k_2)sum_(r in Ncal,dk_1k_2|n-r)1.
(21.107) Z_3(M,N)=sum_((k_1,k_2)=1,(dk_1k_2,n_1)=1,M<dk_j<=N,d<=D)χ(d^2k_1k_2)sum_(r in Ncal,dk_1k_2|n-r)1.
- Z_2: q=dk_1k_2<=N^2/d<=n^(7/8)(log n)^(2B), (q,n_1)=1; A={a<n:a≡n mod q}. Inner sum=S(A,P,z). For m|P(z), A(m)=sum_(a<n,a≡n mod q,a≡0 mod m)1=sum_(x=1..[q,m],x≡n mod q,x≡0 mod m)(n/[q,m]+O(1)).
- Text states sum_(y=1..q/(q,m),ym≡n mod q)1=1 if (m,q)=1, 0 otherwise since (q,n_1)=1. Thus A(m)=Xρ(m)+O(1), [p. 314] X=n/q, ρ(m)=1/m if (m,q)=1, 0 otherwise.
- y=n^(1/16), s=log y/log z, V(z)=prod_(p<z,p not dividing q)(1-1/p); sum_(m<=y)|R(m)|<<XV(z)exp(-s). Also prod_(p>=z,p|q)(1-1/p)^(-1)=exp((log n)/z)=1+O((log n)^(-10)) as printed, exp(-s)<<(log n)^(-10). [note: equality to exponential not exact, intended bound.]
- Corollary 21.10 yields Z_2=n prod_(p<z)(1-1/p) sum_((k_1,k_2)=1,(dk_1k_2,n_1)=1,M<dk_j<=N,d>D)χ(d^2k_1k_2)/φ(dk_1k_2)+O(n/(log n)^5).
- For d>M, k_j<=N/M. Source prints φ(dk_1k_2)<<(dk_1k_2)^(-1)loglog n [note: inverse φ needed], prod_(p<z)(1-1/p)<<(log n)^(-1)(loglog n)^2. Total <<[n(loglog n)^3/log n]sum_(M<d<=N)(1/d)(sum_(k<=N/M)1/k)^2<<n(loglog n)^6/log n.
- [p. 315] D<d<=M: replace φ(dk_1k_2)^(-1) by (1/(φ(dk_1)k_2))sum_(m|k_2,(m,dk_1)=1)µ(m)^2/φ(m). Substitute k_2=lm. Result sum_((k_1,lm)=1,(dk_1lm,n_1)=1,M<dlm<=N,D<d<=M,M<dk_1<=N)χ(d^2k_1lm)µ(m)^2/(φ(dk_1)lmφ(m)).
- Replace condition (l,k_1 n_1)= as printed by sum_(u|(k_1 n_1,l))µ(u), l=uv. Reorder to sum_(m<=N,(m,n_1)=1)(µ(m)^2χ(m)/(mφ(m)))sum_(D<d<=M,(d,n_1)=1)sum_(M/d<k_1<=N/d,(k_1,n_1)=1)(χ(d^2k_1)/φ(dk_1))sum_(u|k_1 n_1)(µ(u)χ(u)/u)sum_(M/(dmu)<v<=N/(dmu))χ(v)/v. [note: missing "=1" after coprimality in text; reordered display no longer includes (m,dk_1)=1 from previous line.]
- Since (k_1,n_1)=1, u=hj,h|k_1,j|n_1; put k_1=hr. Multiple sum becomes sum_(m<=N,(m,n_1)=1)(µ(m)^2χ(m)/(mφ(m)))sum_(j|n_1)µ(j)χ(j)/j sum_(D<d<=M,(d,n_1)=1)sum_(h,(h,n_1)=1)(µ(h)χ(h)/h)sum_(M/(dh)<r<=N/(dh),(r,n_1)=1)(χ(d^2hr)/φ(dhr))sum_(M/(dmhj)<v<=N/(dmhj))χ(v)/v.
- Terms dmhj>M <<sum_(m<=N)1/(mφ(m)) sum_(j|n_1)1/j sum_h 1/(hφ(h)) sum_(M/(mhj)<d<=N/(mhj))1/d sum_(M/(dh)<r<=N/(dh))(loglog n)/r sum_(M/(dmhj)<v<=N/(dmhj))1/v<<(loglog n)^5.
- [p. 316] Terms dmhj<=M <<sum_(m<=N)1/(mφ(m))sum_(j|n_1)1/j sum_h1/(hφ(h))sum_(d<=M/(mhj))1/d sum_(M/(dh)<r<=N/(dh))(loglog n)/r |sum_(M/(dmhj)<v<=N/(dmhj))χ(v)/v|. Inner χ sum <<dmhj/M (alternating series). Thus <<sum_(m<=N)1/(mφ(m))sum_(j|n_1)1/j sum_h1/(hφ(h))sum_(d<=M/(mhj))(mhj/M)(loglog n)^2<<(loglog n)^3.
- Combine estimates:
(21.108) Z_2(M,N)<<n(loglog n)^6/log n.
- Z_3: remove (k_1,k_2)=1 by sum_(l|(k_1,k_2))µ(l), k_j=lh_j. Then Z_3=sum_((dlh_1h_2,n_1)=1,M<dlh_j<=N,d<=D)χ(d^2l^2h_1h_2)µ(l)sum_(r in Ncal,dl^2h_1h_2|n-r)1.
- l>D contribution <<sum_(l>D)sum_(M/l<dh_j<=N/l)sum_(r in Ncal,dl^2h_1h_2|n-r)1<<sum_(l>D)(n/l^2)(log n)^3<<n/(log n)^2.
- Remaining sum_(d<=D)sum_(l<=D)χ(d^2l^2)µ(l)sum_(M/(dl)<h_j<=N/(dl),(h_1h_2dl^2,n_1)=1)χ(h_1h_2)sum_(r in Ncal,(r,P(z))=1,dl^2h_1h_2|n-r)1.
- [p. 317] Remove (h_2,n_1)=1 by sum_(v|(h_2,n_1))µ(v), h_2=vw. Sum becomes sum_(d,l<=D)χ(d^2l^2)µ(l)sum_(M/(dl)<h_1<=N/(dl),(h_1dl^2,n_1)=1)sum_(v|n_1)µ(v)χ(h_1v)sum_(M/(dlv)<w<=N/(dlv))χ(w)sum_(r in Ncal,(r,P(z))=1,dl^2h_1vw|n-r)1.
- Introduce u=(n-r)/(dl^2h_1vw), sum over u with dl^2h_1vwu=n-r. Collect q=dl^2h_1vu, w=(n-r)/q. Multiple sum=sum_(q<=nD^2 n_1/M)sum_(d,l,h_1,v,dl^2h_1v|q)χ(d^2l^2)µ(l)µ(v)χ(h_1v)sum_(r in Ncal,(r,P(z))=1,n-Nq/(dlv)<=r<n-Mq/(dlv),1<=r<n,q|n-r)χ((n-r)/q).
- d,l<=D, M/(dl)<h_1<N/(dl),v|n_1,Ndlv>q as printed. Set X=max(0,ceil(n-Nq/(dlv))-1),Y=max(0,ceil(n-Mq/(dlv))-1). Text states Y<r<=X [note: reversed endpoints; next page uses X<r<=Y]. Also q<=n^(3/4)n_1(log n)^B.
- [p. 318] If Y-X<<n/(log n)^7, then
(21.109) sum_(r in Ncal,(r,P(z))=1,X<r<=Y,1<=r<n,q|n-r)χ((n-r)/q)<<n/(q(log n)^7).
- Total of such terms <<n/(log n)^2. Otherwise Y-X>>n/(log n)^7. Inner χ sum equals difference of counts of X<r<=Y,(r,P(z))=1 in classes r≡n-q and n+q mod 4q.
- Given m|P(z), m<=y=n^(1/8), mq<=n^(7/8)n_1(log n)^B, count sum_(X<a<=Y,m|a,a≡n±q mod 4q)1=sum_(x=1..[4q,m],x≡n±q mod 4q,x≡0 mod m)((Y-X)/[4q,m]+O(1)).
- Inner residue count=1 if (4q,m)|n±q, 0 otherwise. Squarefree m implies (4q,m)=(2q,m), so divisibility condition same for both signs.
- [p. 319] Corollary 21.10 yields same main term, cancels in difference, gives (21.109) again; conclude Z_3<<n/(log n)^2. [note: explicit control of n_1 in range q and the remainder needed for this application not separately detailed in source.]
- (21.104),(21.106),(21.108) imply Z(M,N)<<n(loglog n)^6/log n.
- (21.98),(21.103) then yield Y(M,N)<<n(loglog n)^5/(log n)^λ as printed, λ=3/2-e log 2/4=1.028957.... [note: resulting bound should concern X(M,N), not Y already bounded in (21.103); printed Y retained.] Combine initial divisor ranges, Lemma 21.17, and large B to conclude Theorem 21.16 as stated.

#### [p. 319] 21.5.1 Exercises (statements, proofs not supplied)
1. R(N) number of solutions p+P_2=N, p prime, P_2 with at most two prime factors. If N even and large, prove R(N)>N S(N)/(3(log N)^2), S(N)=c prod_(p|N,p>2)(p-1)/(p-2), c twin-prime constant.
2. (Vaughan 1973) Prove at least one: (a) for infinitely many primes p, 3p+2 prime; (b) for infinitely many n, d(n)=d(n+2).
3. (a) S(X)=#n<=X with n^2+1 prime. Prove some δ>0 gives S(X)<=2XS/log X+O(X(log X)^(-1-δ)), [p. 320] S=(4/π)prod_(p>2)(1-(-1)^((p-1)/2)/(p-(-1)^((p-1)/2)(p-1))). (b) S_4(X)=#n<=X with n^2+1 having at most four prime factors. Prove S_4(n)>>X/log X (argument n as printed).
4. (Halberstam & Richert 1974, §9.5) a(n)=#solutions n=l^2+1 with 1<=l<=X; z=X^(1/4), w=X^(7/10); W(A,P,z,w)=sum_(n,(n,P(z))=1)a(n)(1-(1/2)sum_(z<=p<w,p|n)1).
- (a) Show W>=XV(z)(f_-(4)-int_z^w f_+(log(X/u)/log z)du/(2u log u))+O(X(log X)^(-1-δ)), V(z)=prod_(p<z)(1-ρ(p)), ρ(2)=1/2, pρ(p)=1+(-1)^((p-1)/2) for p>2.
- (b) Show V(z)=S exp(-C_0)/log z+O((log z)^(-2)), S in Exercise 3.
- (c) S_3(X)=#n<=X with n^2+1 having at most three prime factors; prove S_3(X)>=(2SX/log X)(log(3)/4-int_(1/4)^(7/10)dv/(8v(1-v)))+O(X(log X)^(-1-δ))=SX/(8 log X) log(9/7)+O(X(log X)^(-1-δ)) as printed. [note: numerical factors in first expression should be checked against asserted simplification; retained.]
5. Nonzero integer a, N(x)=sum_(0<p+a<=x)r(p+a), [p. 321] r as (21.92); prove N(x)~(πx/log x)S(a), S(a) as (21.91).

[p. 321] Section boundary: Exercise 21.5.1(5) above completes §21.5; resume at §21.6 on this PDF page. Progress line counts fully covered pages.

### [p. 321] 21.6 Almost primes in polynomial sequnces

- For c(n) of size n^d with d>1, seek a cutoff w=X^θ with
(21.110) d/(d+1)<θ<1.
- Then c(n) has at most d factors >=w. Exercise 21.5.1(4) with θ=7/10 and weights bounds smaller factors for n^2+1; higher degrees require Richert weights.
- In Theorem 21.19 put a(n)=#m<=X with g(m)=n, r(m)=#roots mod m, ρ(m)=r(m)/m. Then (21.3) with |R(m)|<=r(m).

#### [p. 322] Theorem 21.20
- r multiplicative by CRT. Text claims irreducibility implies no fixed prime divisor; with that assumption r(p)<=d by Lagrange, hence (21.113). [note: see hypothesis issue in Results.]
- p not dividing D_g: every root mod p simple, since g'(x) not ≡0 mod p. Hensel lifts uniquely to every p^k => (21.112).
- For (21.111) use Lemma 21.21 and prime ideal theorem (Theorem 8.9), as follows.

#### [p. 322] Lemma 21.21
- Invoked without proof. References: Neukirch (1999), Ch.1 Prop.8.3; Lang (1970), Ch.1 Prop.25. [p. 323] d_1 deg h_1+...+d_k deg h_k=d, so k<=d.

#### [p. 323] Theorem 21.20 (continued)
- Let a_k leading coefficient of g, h(x)=a_k^(k-1)g(x/a_k), monic irreducible; for p not dividing a_k, r(p;g)=r(p;h). Let θ root, K=Q(θ), θ in O_K (text says f monic).
- Lemma 21.21: r(p;h)=#linear factors h_j over F_p=sum_(bold p|(p),N(bold p)=p)1. Choose Y_0 so p>Y_0 implies p not dividing a_k[O_K:Z[θ]].
- sum_(Y_0<p<=Y)r(p;g)=sum_(Y_0<N(bold p)<=Y)1-sum_(bold p|(p),Y_0<N(bold p)=p^r<=Y,2<=r<=d)1. [note: finite exceptional rational primes with higher ideal norm may require adjustment, immaterial to asymptotic.]
- Second sum <=sum_(p^r<=Y,r>=2)d<<Y^(1/2). Prime ideal theorem gives (21.111).

#### [p. 323] Theorem 21.19
- X large; set
(21.114) z=X^(1/4), w=X^(1/v), v in (1,4), λ in (1/2,log 3/log 4).
- [p. 324] Ultimately v close to 1, λ close to 1/2 for maximizing lower bound. Define
(21.115) W(X;g)=sum_(n,(n,P(z))=1)^* a(n)(1-sum_(z<=p<w,p|n)λ log(w/p)/log w).
- Star excludes n divisible by p^2 for z<=p<w; no n counted has more than 4d prime factors as stated. Dropping star gives error <<sum_n sum_(z<=p<w,p^2|n)a(n)d=sum_(z<=p<w)sum_(m<=X,g(m)≡0 mod p^2)d<<sum_(z<=p<=sqrt(X))Xr(p^2)d/p^2+sum_(sqrt(X)<p<w)r(p^2)d<<d^2 Xz^(-1)+d^2 w since z>D_g and (21.112).
(21.116) W(X;g)=S(A,P,z)-sum_(z<=p<w)(λ log(w/p)/log w) S(A^p,P,z)+O(X(log X)^(-2)).
- P all primes, A(m)=Xρ(m)+R(m), ρ(m)=r(m)/m, |R(m)|<=r(m).
- [p. 325] y=X/(log X)^(d+3)=X^(1/(1+η)), so
(21.117) 0<η<<loglog X/log X;
assume v>1+η so w<y.
- Theorem 21.20(iii): sum_(m<=y)µ(m)^2|R(m)|<<y prod_(p<=y)(1+r(p)/p)<<y(log y)^d; parts (ii),(iii): sum_(z<=p<w)sum_(pm<=y)µ(m)^2|R(pm)|<<y(log y)^(d+1).
- Theorem 21.9:
(21.118) S(A,P,z)>=XV(z)f_-(log y/log z)+O(X(log X)^(-1-δ)).
(21.119) V(z)=prod_(p<z)(1-ρ(p)).
(21.120) V(z)>>1/log X
by (21.111) and partial summation. No fixed prime divisor implies r(p)<p.
- Similarly sum_(z<=p<w)(λ log(w/p)/log w)S(A^p,P,z)<=XV(z)sum_(z<=p<w)(ρ(p)λ log(w/p)/log w)f_+(log(y/p)/log z)+O(X(log X)^(-1-δ)).
- [p. 326] (21.111), §21.3, partial summation: prime sum=int_z^w λ log(w/t)/(t(log t)log w) f_+(log(y/t)/log z)dt+O((log X)^(-2)).
- t=X^(1/α): integral=int_v^4 λ(α-v)/α^2 f_+(4/(1+η)-4/α)dα. For α in [v,4], 0<4/(1+η)-4/α<=4/(1+η)-1<3.
- By (21.64) equals (2exp(C_0)λ/4)int_v^4 (α-v)(1+η)/(α(α-1-η))dα. Text identifies integrand as v/α-(v-1-η)/(α-1-η). [note: factor 1+η missing from partial fraction expression; latter decomposes (α-v)/(α(α-1-η)).]
- Integral as written v log(4/v)-(v-1-η)log((3-η)/(v-1-η)). For lower bound (21.118), log y/log z=4/(1+η), so (21.66) yields f_-(log y/log z)=2exp(C_0)(1+η)log((3-η)/(1+η))/4.
- By (21.116),(21.118),(21.117), W(X;g)>=(exp(C_0)/2)XV(z)Ξ+O(X(log X)^(-1-δ)).
- [p. 327] Ξ=log 3-λ(v log(4/v)-(v-1-η)log((3-η)/(v-1-η))). Choose v-1-η small and v close to 1, so Ξ close to log 3-λ log 4>0 when λ<log 3/log 4=0.7924... .
- For n in (21.115) with b(n)=1-sum_(z<=p<w,p|n)λ log(w/p)/log w>=0, let p_1,...,p_j those distinct small factors and k number of factors >=w (with multiplicity). Then b(n)=1-λj+λ log(p_1...p_j)/log w>=0, p_1...p_j<=nw^(-k)<=CX^d w^(-k), C>=2.
- Thus Ω(n)=j+k<=1/λ+vd+v log C/log X. (21.114): log 4/log 3<1/λ<2.
- [p. 328] X large and v arbitrarily close to 1 => for any ε>0, Ω(n)<1/λ+d+ε<d+2, hence <=d+1.
- b(n)<=1; sum_(n,(n,P(z))=1,Ω(n)<=d+1)^* a(n)>=sum_(n,(n,P(z))=1,b(n)>=0)^* a(n)b(n)=W(X;g)>>XV(z)>>X/log X as printed. [note: equality to W when restricted to nonnegative b terms should be inequality >=; conclusion uses that inequality.]

### [p. 328] 21.7 Notes
- §21.2 convergence extends all κ with additional technical complications, sometimes contour representations of φ_±. Friedlander–Iwaniec (2010); authors question whether κ>1 applications better served by other methods. Shoup (1992) for primitive root bound. Selberg convolutions may be extremal for integer dimensions, but not necessarily among non-product sieves.
- §21.5 Chen proof based on Ross (1974), weights essentially Kuhn (1941,1954). Hooley (1957) under GRH; Linnik (1963) removes GRH by dispersion, Elliott–Halberstam (1966) simplify with B–V.
- [p. 329] Hooley's combinatorial asymptotic sieve has not been superseded in this argument. Modern Hooley delta function:
(21.121) Δ(n)=max_u card{m|n:u<m<=eu}.
- §21.6 details linking prime ideal theorem to (21.111), cf. Erdős (1952). Weights: Ankeny–Onishi (1964), Richert (1969), Buchstab (1967), Halberstam–Richert (1974), Greaves (2001). Iwaniec (1978a) proves infinitely many n with n^2+1 a P_2, via finer bilinear treatment of (21.15).
- [p. 330] Almost-prime short intervals: source prints Wu (2010) y_2(x)=101/232. [note: printed constant without x dependence; text describes interval (x-y_2(x),x].] Matomäki (2022): exists c>0, x>=2, 2<=h<=X^(1/100), sum_(x-h log x<n<=x,(n,P(X^(1/8)))=1,Ω(n)<=2)1>=ch for all x in (X/2,X] except set of measure <<X/h. In AP (l,k)=1, seek P_r≡l mod k,P_r<=k^e_r; Cai–Li–Zhang (2023) e_2=1.8345 improves Iwaniec (1982) e_2=1.845. These are source-era reports.
[p. 330-332] 21.8 References: bibliography excluded per protocol.

### [p. 333] Chapter 22: Bounded Gaps Between Primes; 22.1 The GPY sieve

- Selberg quadratic sum sum_(a in A)(sum_(q<=R,q|a)λ(q))^2 with λ(1)=1, A(d)=sum_(a in A,d|a)1≈Xρ(d). Theorem 21.1 optimal λ(q)=µ(q)(S(R,q)/S(R,1))prod_(p|q)(1-ρ(p))^(-1), where
- [p. 334] S(R,q)=sum_(r<=R/q,(r,q)=1)µ(q)^2 prod_(p|q)ρ(p)/(1-ρ(p)) as printed. [note: factors indexed by q instead of r; compare proof of Theorem 21.1.] Dimension k condition printed sum_(p<=y)ρ(p)(log p)/p=k log y+O(1). [note: extra 1/p compared with §21.1.]
- Expect S(R,q)~C(log(R/q))^k prod_(p|q)(1-ρ(p)); hence simpler λ(q)=µ(q)(log(R/q)/log R)^k=µ(q)(1-log q/log R)^k.
(22.1) sum_(N<=n<=2N)(sum_(j=1..k)1_P(n+h_j)-ϱ)(sum_(q<=R,q|Z(n;h))λ(q))^2,
Z(n;h)=prod_(j=1..k)(n+h_j), h admissible. GPY (2006): λ(q)=µ(q)f(log q/log R), f freely chosen. Positivity of (22.1) implies at least floor(ϱ)+1 primes in some n+h.
- Maynard (2015): multidimensional weights. [p. 335] Define tuple operations as in Notation. Initially sieve small primes:
(22.2) q=prod_(p<=Q)p, Q=logloglog N.
- By admissibility choose a mod q with (a+h_j,q)=1 for all j. For n≡a mod q and N large, remaining local product printed S(h)=prod_(p>Q)(1-k/p)(1-1/p)^k~1. [note: exponent +k as printed, whereas (18.41) uses -k; product with +k not convergent to 1.]
(22.3) sum_(N<n<=2N,n≡a mod q)(sum_(j=1..k)1_P(n+h_j)-ϱ)(sum_(d<=R,d|n+h,(d,q)=1)λ(d))^2.
(22.4) λ(d)=µ(d)d sum_(r,d|r,(r,q)=1)(µ(r)^2/φ(r)) f(log r_1/log R,...,log r_k/log R),
for squarefree d coprime q.
(22.5) supp f=Rcal={x in [0,1]^k:x_1+...+x_k<=1}.
- [p. 336] S(f)=sum_(j=1..k)S_j(f).
(22.6) S_j(f)=S_j=sum_(N<n<=2N,n≡a mod q)1_P(n+h_j)(sum_(d<=R,d|n+h,(d,q)=1)λ(d))^2.
(22.7) T(f)=T=sum_(N<=n<=2N,n≡a mod q)(sum_(d<=R,d|n+h,(d,q)=1)λ(d))^2.
[note: lower endpoint N<=n in (22.7), N<n in (22.3),(22.6); asymptotic unaffected.]
- Need asymptotics S*,T* then maximize S*/T* over f. Sieve dimension k for T, k-1 for S_j; initial q removes small factors so normalization close, e.g. prod_(p|d)(p^k-kp^(k-1))/(p-1)^k close to 1 on average.
- [p. 337] Level of distribution θ means for every sufficiently small δ>0 and every A>0:
sum_(r<=x^(θ-δ))max_(a,r)=1 sup_(y<=x)|π(y;r,a)-li(y)/φ(r)|<<_(δ,A)x(log x)^(-A).
B–V gives θ=1/2; Elliott–Halberstam θ=1.
- F functions f not identically 0 on Rcal with each coordinate slice f_j^*(t_j)=f(t) absolutely continuous on [0,1-sum_(i!=j)t_i] for fixed other coords with nonnegative sum <=1; extend f=0 outside Rcal in [0,1]^k. R_j projection omitting j.
(22.8) F(f)=sup_(t in Rcal)|f(t)|+sum_(j=1..k)sup_(t* in R_j)int_0^1 |∂f(t)/∂t_j|dt_j
assumed bounded.
- Theorem 22.1 stated here; proof in §22.2. Its asymptotic ratio and positivity of (22.3) reduce prime-gap problem to finding f with large sum I_j/J.

#### [p. 338] 22.1.1 Exercises (statements, proofs not supplied)
1. (Graham 1978; Barban–Vehov 1968, Motohashi 1974) P all primes, X>=2, A={n:Y<n<=Y+X}, z>=2, P(z)=prod_(p<=z,p in P)p, λ(k)=µ(k)log(z/k)/log z for k<=z, 0 otherwise.
- (a) |λ(k)|<=1 all k>=1, sum_(k<=z)|λ(k)|<<z/log z.
- (b) S(A,P,z)<=X sum_(k,l)λ(k)λ(l)/[k,l]+O(z^2/(log z)^2).
- (c) Q>=1,A>0: sum_(n<=Q,(n,r)=1)(µ(n)/n)log(Q/n)=r/φ(r)+O(σ_(-1/2)(r)(log 2Q)^(-A)).
- (d) (log z)^2 sum_(k,l)λ(k)λ(l)/[k,l]=sum_(r<=z)µ(r)^2/φ(r)+O(1).
- (e) S(A,P,x)<=X/log z+O((X+z^2)/(log z)^2) as printed. [note: x in LHS, z in preceding definition.]
- [p. 339] (f) Conclude in §3.1 notation S(X,Y,P(z))<=(2X/log X)(1+O(1/log X)), π(X+Y)-π(Y)<=2X/log X+O(X/(log X)^2); compare Theorem 3.3 and Corollary 3.4.
2. P odd primes, x>=2, A={p-2:p<=x}, X=li(x), 3<=z<=x^(1/4)(log x)^(-B), suitable B>0; λ,P(z) as Exercise 1 (exclude 2).
- (a) S(A,P,z)<=X sum_(k,l)λ(k)λ(l)/φ([k,l])+O(X(log X)^(-2)).
- (b) Q>=1,r|P(z),A>0: sum_(n<=Q,(n,2r)=1)(µ(n)/φ(n))log(Q/n)=c prod_(p|r,p>2)(p-1)/(p-2)+O(σ_(-1/2)(r)(log 2Q)^(-A)), c=2prod_(p>2)p(p-2)/(p-1)^2.
- (c) (log z)^2 sum_(k,l)λ(k)λ(l)/φ([k,l])=c^2 sum_(r<=z,2 not dividing r)µ(r)^2/φ_2(r)+O(1), φ_2(n)=sum_(m|n)µ(m)φ(n/m).
- [p. 340] Hence for squarefree r, φ_2(r)=r prod_(p|r)(1-2/p).
- (d) sum_(r<=z,2 not dividing r)µ(r)^2/φ_2(r)=(log z)/c+O(1).
- (e) S(A,P,x)<=4cx/(log x)^2+O(x loglog x/(log x)^2) as printed.
- (f) Deduce number N_2(x) of primes p<=x with p-2 prime satisfies N_2(x)<=4cx/(log x)^2+O(x loglog x/(log x)^3); compare Exercise 21.1.1(2). These simpler λ attain similar estimates in dimension 1.

### [p. 340] 22.2 The Proof of Maynard's Theorem
- Initially λ(d) general real weights, supported on d=prod_i d_i<=R, squarefree, (d,q)=1. Then (d_i,d_j)=1 for distinct i,j. Define φ_2(n)=sum_(m|n)µ(m)φ(n/m), φ(n)=sum_(m|n)φ_2(m), φ_2(p)=p-2, φ_2(p^t)=(p-1)^2 p^(t-2) for t>=2; only odd squarefree arguments below.

#### [p. 341] Lemma 22.2
- Substitute κ_j in sum_r^j_(d|r)κ_j(r)/φ_2(r) = sum_s^j_(d|s)(λ(s)/φ(s))sum_(d|r|s)^j µ(r).
- For coordinate i!=j, sum_(d_i|r_i|s_i)µ(r_i)=µ(d_i)sum_(t_i|s_i/d_i)µ(t_i) vanishes unless s_i=d_i (squarefree). Thus only s=d, d_j=1, giving µ(d)λ(d)/φ(d) and (22.9).
- (22.10) same inversion with κ and all k coordinates. [p. 342] If (22.4) holds, then
(22.11) κ(r)=f(log r_1/log R,...,log r_k/log R)
on squarefree admissible r; zero otherwise. Hence bounds for f apply to κ.

#### [p. 342] Lemma 22.3
- Expand S_j=sum_(d,e,d_j=e_j=1)λ(d)λ(e)sum_(N<n<=2N,[d,e]|n+h,n≡a mod q)1_P(n+h_j); d_j=e_j=1 since n+h_j prime >R.
- If p divides n+h_u,n+h_v for u!=v, p|h_v-h_u, impossible for p>Q=logloglog N>max|h_v-h_u|, since (de,q)=1. Thus ([d_u,e_u],[d_v,e_v])=1 and (d_u,e_v)=1 when u!=v. Remaining congruences n≡-h_i mod [d_i,e_i], i!=j, and n≡a mod q.
- Inner sum equals sum_(N+h_j<p<=2N+h_j,p≡h_j-h_i mod [d_i,e_i] all i!=j,p≡a+h_j mod q)1. All classes reduced by admissibility and p>Q. [p. 343]
(22.12) m=q prod_(i=1..k)[d_i,e_i].
- X=int_(N+h_j)^(2N+h_j)dt/log t. Put E=sum_(d,e)^* |λ(d)λ(e)| max_(b,m)=1 sup_(x<=2N+H)|π(x;m,b)-li(x)/φ(m)|, H=max_j h_j, star d_j=e_j=1 and (d_u,e_v)=1 (u!=v). CRT => S_j=X sum_(d,e)^* λ(d)λ(e)/φ(m)+O(E).
- (22.9) => max_(d,d_j=1)|λ(d)|<=max_d φ(d)sum_(r,d|r,(d,q)=1)^* K_j µ(r)^2/φ_2(r)=K_j max_d (φ(d)/φ_2(d))sum_(s,(s,dq)=1)^* µ(s)^2/φ_2(s)
<=K_j max_d (φ(d)/φ_2(d)) prod_(Q<p<=R,p not dividing d)(1+1/(p-2))^(k-1)<<K_j(log R)^(k-1).
(22.13) max_d |λ(d)|<<K(log R)^k
by analogous argument.
- m/q squarefree, each p|m/q assigned one coordinate i!=j, with 3 possibilities (divides both d_i,e_i; only d_i; only e_i). [note: source prints p not dividing e_i in last possibility as well, inconsistent with p|e_i.] At most (3(k-1))^ω(m/q)<=(3k)^ω(m) pairs. Hence E<<K_j^2(log R)^(2k) sum_(m<=qR^2)µ(m)^2(3k)^ω(m) max_(b,m)=1 sup_(x<=2N)|π(x;m,b)-li(x)/φ(m)|.
- [p. 344] Crude weighted sum with (3k)^(2ω(m)) instead <<sum_(m<=qR^2)µ(m)^2(3k)^(2ω(m)) N/m<<N(log N)^((3k)^2) as printed. Cauchy and distribution hypothesis (B–V if θ=1/2) since qR^2<=N^(θ-δ) for large N give E<<K_j^2 N(log N)^(-A) for arbitrary fixed A.
- Main term: 1/φ([d_i,e_i])=φ((d_i,e_i))/(φ(d_i)φ(e_i)), φ((d_i,e_i))=sum_(n_i|d_i,n_i|e_i)φ_2(n_i). Thus 1/φ(m)=1/(φ(q)φ(d)φ(e))*sum_(n|d,n|e)φ_2(n).
- Main term =X/φ(q) sum_n^j φ_2(n)sum_(d,e,n|d,n|e)^* λ(d)λ(e)/(φ(d)φ(e)).
- Remove (d_u,e_v)=1 by sum_(s_uv|d_u,s_uv|e_v)µ(s_uv) for all u!=v. Squarefree d,e and n_i|d_i,e_i imply
(22.14) (s_uv,n_u)=(s_uv,n_v)=(s_uv,s_uw)=(s_uv,s_wv)=1
for w!=v in third, w!=u in fourth.
- [p. 345] Main term inner double sum after interchange =sum_n^j φ_2(n)sum_(s_uv)^dagger (prod_(u!=v)µ(s_uv)) (sum_d^j_(n|d,s_uv|d_u all u!=v)λ(d)/φ(d))(sum_e^j_(n|e,s_uv|e_v all u!=v)λ(e)/φ(e)), dagger (22.14).
- Set a_u=n_u prod_(v!=u)s_uv, b_v=n_v prod_(u!=v)s_uv, s=prod_(u!=v)s_uv, then scalar a=b=ns. Substitute κ_j: main term X/φ(q) sum_n^j (1/φ_2(n))sum_(s_uv)^dagger (µ(s)/φ_2(s)^2) κ_j(a)κ_j(b). [note: terms with a or b outside squarefree support vanish; signed product equals µ(s) on contributing squarefree s.]
- Terms s>1 <<(K_j^2 N/(φ(q)log N))sum_(n<=R,(n,q)=1)d_(k-1)(n)µ(n)^2/φ_2(n) * sum_(s>1,(s,q)=1)d_(k(k-1))(s)µ(s)^2/φ_2(s)^2.
- Second sum <<-1+prod_(p>Q)(1+k(k-1)/(p-2)^2)<<1/(Q log Q). First <<prod_(Q<p<=R)(1+(k-1)/(p-2))<<(φ(q)log R/q)^(k-1). Hence error <<K_j^2 φ(q)^(k-2)N(log R)^(k-2)/(q^(k-1)Q).
- [p. 346] s=1 => a=b=n; main term X/φ(q) sum_n^j κ_j(n)^2/φ_2(n). X=N/log N+O(N/(log N)^2). (1/φ(q))sum_n^j κ_j(n)^2/φ_2(n)<< (K_j^2/φ(q))prod_(Q<p<=R)(1+1/(p-2))^(k-1)<<K_j^2 φ(q)^(k-2)(log R)^(k-1)/q^(k-1). Thus approximation for S_j.
- T similar: no d_j=1 restriction, CRT count N/m+O(1). By (22.13), total O(1)-error <<K^2 R^2(log R)^(4k-2), acceptable. φ replaces φ_2, κ replaces κ_j; elimination of cross-gcd conditions identical. [note: source states analogous steps rather than displaying them separately.]

#### [p. 346-347] Relating κ_j and κ
- For r_j=1, insert (22.10) into κ_j (text refers to (22.9)): κ_j(r)=µ(r)φ_2(r)sum_(s,r|s)κ(s)/φ(s) sum_d^j_(r|d|s)µ(d)d/φ(d).
- Put e_i=d_i/r_i,t_i=s_i/r_i. Inner sum =µ(r)r/φ(r) sum_(e|t,e_j=1)µ(e)e/φ(e)=µ(r)rµ(t/t_j)/(φ(r)φ(t/t_j))=rµ(s/s_j)/φ(s/s_j).
- rt componentwise product:
κ_j(r)=(rφ_2(r)/φ(r)^2)sum_t κ(rt)µ(t)φ(t_j)µ(t_j)/φ(t)^2.
- Terms with t>t_j contribute <<K sum_(t_j<=R,(t_j,q)=1)µ(t_j)^2/φ(t_j) * sum_(n>1,(n,q)=1)(k-1)^ω(n)µ(n)^2/φ(n)^2. First <<prod_(Q<p<=R)p/(p-1)<<φ(q)log R/q. Second <<-1+prod_(Q>p)(1+(k-1)/(p-1)^2)<<Q^(-1) as printed. [note: product range Q>p conflicts with n coprime q and claimed O(1/Q); should concern p>Q, not corrected.]
- rφ_2(r)/φ(r)^2=1+O(1/Q). Thus
(22.15) κ_j(r)=sum_(t_j)κ(r')/φ(t_j)+O(Kφ(q)log R/(qQ)),
r'=(r_1,...,r_(j-1),t_j,r_(j+1),...,r_k), when r_j=1.
- Aim maximize (sum_j sum_r^j κ_j(r)^2/φ_2(r))/(sum_r κ(r)^2/φ(r)). Assume (22.11) for f in F, equivalent to (22.4) by (22.10).

#### [p. 348] Lemma 22.4
- Define l-piecewise absolutely continuous g:[0,1]->R by partition 0=a_0<a_1<...<a_l=1 with g_+(a_(j-1))=lim_(x->a_(j-1)+)g(x),g_-(a_j)=lim_(x->a_j-)g(x) exist; replacing endpoint values by these limits yields absolutely continuous function on each closed interval. G(l,G) those satisfying sup_(v in [0,1])|g(v)|+int_0^1|g'(v)|dv<=G. In practice g' continuous except for at most one jump of g and g'.
- [p. 349] S(m)<<φ(m)/m from Euler factors. Source says main term has size ≍(φ(m)/m)log x int_0^1 g(v)dv and error <<_G (φ(m)/m)(loglog 3m)^3. [note: l omitted from latter implied constant; l fixed in application.]
- Start g=1; absorb restriction by setting η(p)=0 for p|m. Define multiplicative ρ(p)=η(p)-1/p, ρ(p^2)=-η(p)/p, ρ(p^t)=0 for t>=3. Then η(n)=sum_(u|n)ρ(n/u)/u.
- For ν=0 or 1, sum_(l<=y)(log 2l)^ν|ρ(l)|<<sum_(rst^2<=y,r|m,(st,m)=1)µ(rst)^2 (log 2rst)^ν C^ω(s)/(rs^2t^2) sum_(u|t)C^ω(u)/u <<(1+sum_(p|m)(log p)/p)prod_(p|m)(1+1/p). [note: printed sum bound as stated; detailed Euler factors are implicit.] Tail sum_(x<l<=y)|ρ(l)|<<(log x)^(-1)sum_l(log l)|ρ(l)|.
- Therefore sum_(n<=x)η(n)=sum_(uv<=x)ρ(v)/u=sum_(v<=x)ρ(v)(log(x/v)+O(1))=S(m)log x+O((1+sum_(p|m)(log p)/p)prod_(p|m)(1+1/p)).
- Define E(x)=sum_(n<=x)η(n)-S(m)log x. [p. 350] On x^(a_(j-1))<n<=x^a_j, g(log n/log x)=g_-(a_j)-int_(log n/log x)^a_j g'(v)dv except possible endpoint n=x^a_j with O(G) discrepancy.
- Multiply η(n), sum n in interval, interchange sums/integral: (S(m)(log x)(a_j-a_(j-1))+E(x^a_j)-E(x^a_(j-1)))g_-(a_j)-int_(a_(j-1))^a_j (S(m)(log x)(v-a_(j-1))+E(x^v)-E(x^a_(j-1)))g'(v)dv+O(G).
- Integrate main term by parts -> S(m)(log x)int_(a_(j-1))^a_j g(v)dv. Bound errors using E and G, sum l intervals. Conclusion.

#### [p. 350] Theorem 22.1 (completion)
- Choose (22.11), f in F, extend zero outside Rcal. κ_j=0 unless r_j=1,(r,q)=1,r squarefree. From (22.15),(22.11),
κ_j(r)=sum_(t_j)(µ(t_j)^2/φ(t_j)) f(log r_1/log R,...,log r_(j-1)/log R,log t_j/log R,log r_(j+1)/log R,...,log r_k/log R)+O(Fφ(q)log R/(qQ)).
- K_j<<F(φ(q)/q)log R. Source applies Lemma 22.4 with η(p)=1/p and m=qr to get κ_j(r)=(log R)(φ(qr)/(qr))f_j(r)+O(Fφ(q)log R/(qQ)). [note: summand is µ^2/φ, whose local η(p)=1/(p-1); η(p)=1/p in printed application. These are close after excluding small primes.]
- [p. 351] f_j(r)=int_0^1 f(log r_1/log R,...,log r_(j-1)/log R,u_j,log r_(j+1)/log R,...,log r_k/log R)du_j.
- Lemma 22.3: S_j=(φ(q)N(log R)^2/(q^2 log N))sum_r^j_(r,q)=1 µ(r)^2φ(r)^2/(φ_2(r)r^2) f_j(r)^2+O(F^2 φ(q)^k N(log R)^k/(q^(k+1)Q)).
- For pairwise coprime r_i, arithmetic factor splits prod_(i=1..k)µ(r_i)^2φ(r_i)^2/(φ_2(r_i)r_i^2). Removing restriction costs contribution with a common p>Q dividing r_u,r_v:
<<(F^2φ(q)N(log R)^2/(q^2 log N))sum_(p>Q)φ(p)^4/(φ_2(p)^2p^4)*(sum_(n<R,(n,q)=1)µ(n)^2φ(n)^2/(φ_2(n)n^2))^(k-1)<<F^2 φ(q)^k N(log R)^k/(q^(k+1)Q) as printed. [note: exponent k-1 in intermediate expression, whereas two coordinates fixed by p leave k-3 free ones in j-restricted sum; claimed bound as stated.]
- Thus replace arithmetic factor by product over coordinates, unrestricted mutual gcd, still (r,q)=1 and r_j=1.
- Apply Lemma 22.4 successively k-1 times with η(p)=(p-1)^2/((p-2)p^2)=1/p+1/(p^2(p-2)), m=q. Text says S(q)=1+O(1/Q). [note: by Lemma 22.4 definition includes prefactor φ(q)/q; printed normalization omits it.] Concludes
S_j=(φ(q)^k N(log R)^(k+1)/(q^(k+1)log N))I_j+O(F^2φ(q)^k N(log R)^k/(q^(k+1)Q)).
- [p. 352] Sum j, gives first assertion of Theorem 22.1. Second follows same way (source does not give separate calculations).

#### [p. 352] 22.2.1 Exercises (statements, proofs not supplied)
1. Prove (22.10).
2. Prove (22.13).
3. Prove last part of Lemma 22.3.

[p. 352] Section boundary: these three exercises complete §22.2; resume at §22.3 on this PDF page. Progress line counts fully covered pages.

### [p. 352] 22.3 Consequences of Maynard's Theorem

#### [p. 353] Theorem 22.5
- ν(α)=α/log α on (1,inf) minimized at e and increasing for α>e. For k>=2, k/log k>=e. Set
(22.16) x=(k/log k)/log(k/log k).
- x>=e>1; define ξ>0 by
(22.17) 1+ξx=exp(ξ).
- ν(exp ξ)>x=ν(k/log k) => log k-loglog k<ξ. Also ξ=log ξ+log x+log(1+1/(xξ))~log ξ+log k-2loglog k, so ξ<log k for large k.
- [p. 354] Let g(y)=1/(1+ξy) for 0<=y<=x, 0 for x<y.
(22.18) α=int_0^inf g(y)dy=1.
(22.19) β=int_0^inf g(y)^2dy=1/ξ-1/(ξ exp ξ).
(22.20) γ=int_0^inf yg(y)^2dy=1/ξ-1/ξ^2+1/(ξ^2 exp ξ).
(22.21) τ=int_0^inf y^2 g(y)^2dy=x/ξ^2-2/ξ^2+1/ξ^3-1/(ξ^3 exp ξ).
- Define f(t)=prod_(i=1..k)g(kt_i) on Rcal, 0 otherwise. Symmetric => I_j=I_k,
(22.22) ς>=kI_k(f)/J(f).
(22.23) J(f)<=int_[0,inf)^k prod_(i=1..k)g(kt_i)^2dt=k^(-k)β^k.
- S={(y_1,...,y_(k-1)): y_i>=0, sum_i y_i<=k-x}. Then kI_k=k int_(R_(k-1)) prod_(i=1..k-1)g(kt_i)^2 (int_0^(1-t_1-...-t_(k-1))g(kt_k)dt_k)^2dt_1...dt_(k-1)>=k^(-k)α^2 int_S prod_i g(y_i)^2dy.
(22.24) kI_k(f)>=k^(-k)α^2 β^(k-1)-E,
where [p. 355] E=k^(-k)α^2 int_(S*)prod_i g(y_i)^2dy, S*=[0,inf)^(k-1) minus S.
(22.25) σ=γ/β=(1-ξ^(-1)+ξ^(-1)exp(-ξ))/(1-exp(-ξ))=1-1/ξ+1/(exp ξ-1).
- y in S* iff sum y_i>k-x iff (sum y_i)/(k-1)-σ>((1-σ)(k-1)-x+1)/(k-1).
- For k sufficiently large, (1-σ)(k-1)-x+1>0, 1-σ-(x-1)/(k-1)=ξ^(-1)+O(ξ^(-2)).
(22.26) ζ=(1-σ-(x-1)/(k-1))^(-1)=ξ+O(1).
- For y in S*, ζ^2((sum y_i)/(k-1)-σ)^2>=1. Therefore E<=k^(-k)α^2 ζ^2 int_[0,inf)^(k-1) ((sum y_i)/(k-1)-σ)^2 prod_i g(y_i)^2dy.
- Expand square=(1/(k-1)^2)sum_i y_i^2+(2/(k-1)^2)sum_(i<j)y_i y_j-(2σ/(k-1))sum_i y_i+σ^2.
- [p. 356] Insert (22.18)-(22.21): E<=k^(-k)α^2 ζ^2(τ β^(k-2)/(k-1)+(k-2)γ^2 β^(k-3)/(k-1)-2σγβ^(k-2)+σ^2 β^(k-1)).
- By (22.25), E<=k^(-k)α^2 ζ^2 β^(k-3)(τβ-γ^2)/(k-1)<k^(-k)α^2 ζ^2 β^(k-2)τ/(k-1).
- Hence (22.22)-(22.24) => ς>β^(-1)(1-ζ^2 τ/(β(k-1))).
- (22.16),(22.17): log k-loglog k<ξ=log k-loglog k+O(1); (22.19): β^(-1)=ξ+O(ξ k^(-1)log k); (22.26): ζ^2=ξ^2+O(ξ); (22.21): τ=xξ^(-2)+O(ξ^(-2)); 1/(k-1)=1/k+O(k^(-2)).
- Thus ζ^2 τ/(β(k-1))=(ξ+O(1))x/k=(ξ+O(1))/((log k)log(k/log k))=1/log k+O((log k)^(-2)).
(22.27) ς>ξ(1+O((log k)/k))(g1-1/log k+O((log k)^(-2)))>log k-loglog k-1 for k sufficiently large.
[note: printed "g1" in last factor, a stray g; preceding calculation has 1. Retained.]

#### [p. 357] Corollary 22.6
- Admissible k-tuples exist for every large k by Theorem 18.17. By (22.6),(22.7), Theorems 22.1,22.5, sum_(N<=n<=2N)(sum_(j=1..k)1_P(n+h_j)-ϱ)(sum_(q<=R,q|Z(n;h))λ(q))^2>0 (display as printed).
(22.28) ϱ=(θ/2-δ)ς,
with δ arbitrarily small, θ level of distribution. [note: scalar λ(q) in printed positivity sum is the GPY notation, whereas (22.6),(22.7) use tuple weights. Also, ς is a supremum; no attainment or slack in (22.28) established by text.]
- θ>=1/2; ς large for large k => choose admissible h and arbitrarily large N such that some n in [N,2N] has >=2 primes in n+h. Their difference bounded by diameter h.

#### [p. 357] Corollary 22.7
- Choose C so for every m in N, C m exp(4m)/(4m+log m+log C)>exp(2+4m).
- For k>=max(3,Cm exp(4m)), k/log k>=exp(2+4m), hence log k-loglog k-1>4m+1. If k large, (1/4-1/k)(log k-loglog k-1)>m.
- θ=1/2, δ=1/k in (22.27),(22.28) gives ϱ>m. Thus each admissible k-tuple has infinitely many translates containing at least m primes, as stated. [note: positivity with ϱ>m in fact requires at least m+1, the number needed for p_(n+m)-p_n bound; text says m.]
- Theorem 18.17 yields admissible k-tuple diameter <<k log k<<m^2 exp(4m).

#### [p. 358] Corollary 22.8
- k=ceil(max(3,Cm exp(4m))) with suitable C from previous proof. For each admissible k-tuple h, finitely many m-subsets; some h' has infinitely many translates consisting entirely of primes by Corollary 22.7 argument.
- For finite set L and prime p put L(p;h)={n in L:n≡h mod p}; select residue with minimal count, remove it. Remaining cardinality >=(1-1/p)card L. Successively do so for p<=k starting G, obtaining G' with card G'>=card G prod_(p<=k)(1-1/p)>>_m l.
- s=card G'>k for l sufficiently large. Each k-subset of G' admissible (omits class at each p<=k, larger p automatic). There are binom(s,k) such subsets; each contains at least one successful h' of size m; each h' contained in exactly binom(s-m,k-m) k-subsets.
- Hence #successful m-subsets >=binom(s,k)/binom(s-m,k-m)=((s-m+1)...s)/((k-m+1)...k)>>_m s^m>>_m l^m. Total m-subsets <=binom(l,m)<=l^m; yields both estimates.

#### [p. 352-353] Corollary 22.9
- de Polignac conjecture (1849): every even integer difference of infinitely many prime pairs. Take m=2 and g_j=2j-2 (j=1,...,l) in Corollary 22.8. For each 2d, <=l pairs solve g_(j2)-g_(j1)=2d.
- Thus from N(2,l,G)>>l^2 there are >>l^2/l=1 different differences as printed. [note: last expression printed "=1"; preceding quotient equals l, giving positive lower density in [1,2l].] Defines infinite D of such differences, as asserted.

#### [p. 358-360] 22.3.1 Exercises (statements, proofs not supplied)
1. k>=2, R_k={t in [0,1]^k:t_i>=0,sum t_i<=1}, m in N, f(t)=(1-sum_i t_i)^m. For fixed coordinates other than j let A_j=[0,1-sum_(i!=j)t_i] if sum<=1, empty otherwise. I_j(f)=int_[0,1]^(k-1)(int_(A_j) f(t)dt_j)^2 prod_(i!=j)dt_i, J(f)=int_(R_k) f^2 dt.
- [p. 359] (a) Show sum_(j=1..k)I_j(f)=k(2m+2)!/((2m+1+k)!(m+1)^2).
- (b) J(f)=(2m)!/(2m+k)!.
- (c) Show (sum_j I_j(f))/J(f)=4(1-1/(2m+2))(1-(2m+1)/(2m+1+k)).
- (d) (Goldston, Pintz, Yıldırım) If level θ>1/2 show infinitely many bounded prime gaps.
2. On R_k, α_k(t)=sum_i t_i, β_k(t)=sum_i t_i^2.
- (a) For nonnegative integers a,a_j, show int_(R_k)(1-α_k(t))^a prod_(j=1..k)t_j^a_j dt=a! prod_j a_j!/(k+a+sum_j a_j)!.
- (b) For nonnegative integers a,b, show int_(R_k)(1-α_k(t))^a β_k(t)^b dt=(a!b!/(k+a+2b)!)sum_(b_1+...+b_k=b) prod_(j=1..k)(2b_j)!/b_j!. Hint: multinomial theorem.
3. (Maynard) (a) k=5, for t in R_5 let f(t)=(1-α_5(t))β_5(t)+(7/10)(1-α_5(t))^2+(1/14)β_5(t)^2-(3/14)(1-α_5(t)).
- [p. 360] Show (sum_(j=1..5)I_j(f))/J(f)=1417255/708216.
- (b) If level θ=1 show liminf_(n->inf)(p_(n+1)-p_n)<=12.

### [p. 360] 22.4 Notes
- GPY (2009) liminf_(n->inf)(p_(n+1)-p_n)/log p_n=0. GPY (2010):
(22.29) p_(n+)-p_n<<(log p_n)^(1/2)(loglog p_n)^2 for infinitely many n.
[note: p_(n+) missing index increment in printed equation.]
- GPY: θ>1/2 implies infinitely many bounded gaps; θ=1 implies infinitely often p_(n+1)-p_n<=16. Zhang (2014) level slightly above 1/2 for smooth moduli sufficient for GPY:
(22.30) liminf_(n->inf)(p_(n+1)-p_n)<=70,000,000.
- [p. 361] Maynard (2015) method works for any positive θ; B–V gives
(22.31) liminf_(n->inf)(p_(n+1)-p_n)<=600.
- Numerical optimization: f(t)=sum_(i=1..d)a_i (1-α_k(t))^b_i β_k(t)^c_i, ratio (sum_j I_j)/J=(a^T M a)/(a^T N a) with d*d positive-definite matrices M,N depending on b_i,c_i. Text says maximized for a eigenvector of M N^(-1) for largest eigenvalue. [note: quotient's generalized eigenproblem normally M a=λ N a, equivalent to N^(-1)M a=λa; printed product order retained.] k=105, all choices b_i+2c_i<=11, d=42; largest eigenvalue 4.0020697.... Theorem 22.1 => all admissible 105-tuples have infinitely many translates with >=2 primes. Known Engelsma 105-tuple diameter 600. θ=1 gives
(22.32) liminf_(n->inf)(p_(n+1)-p_n)<=12
(Exercise 22.3.1(3)).
- Polymath (2014), combining Maynard and Zhang:
(22.33) liminf_(n->inf)(p_(n+1)-p_n)<=246.
- Dickson conjecture (1904): integer g_i,h_i with prod_i(g_i n+h_i) no fixed prime divisor implies infinitely many n for which all g_i n+h_i prime, as stated. [note: source does not explicitly require positive leading coefficients.] Applications to consecutive primes in AP (Pintz 2016), simultaneous d(n)=d(n+1), ω(n)=ω(n+1), Ω(n)=Ω(n+1) (GGPY 2011), number fields.
- [p. 362] Large gaps: Rankin (Theorem 7.15) limsup_(n->inf) (p_(n+1)-p_n)/((log p_n)(loglog p_n)(loglogloglog p_n)/(logloglog p_n)^2)>=c for some c>0. Maynard (2016) and independently Ford, Green, Konyagin, Tao (2016) make c arbitrarily large. Ford, Green, Konyagin, Maynard, Tao (2018) improve denominator to (log p_n)(loglog p_n)(loglogloglog p_n)/(logloglog p_n), limsup>=c for some c>0. Whether arbitrary c here is open as reported in source.
[p. 362-363] 22.5 References: bibliography excluded per protocol. [p. 364] Blank except running header.

### [p. 365] Appendix E: Topics In Harmonic Analysis II; E.1 Uniform approximation of continuous functions
(E.1) σ_N(x)=σ_N(f,x)=sum_(n=-N..N)(1-|n|/N) fhat(n)e(nx).
- fhat(n)=int_0^1 f(x)e(-nx)dx; e(nx) orthonormal in L^2(T).
- sum_(n=0..N-1)e(nx)=(1-e(Nx))/(1-e(x))=e((N-1)x/2)sin(πNx)/sin(πx); squared modulus=(sin(πNx)/sin(πx))^2.
- [p. 366] Also squared modulus=sum_(m,n=0..N-1)e((m-n)x)=sum_(n=-N..N)(N-|n|)e(nx). Divide by N:
(E.2) Δ_N(x)=sum_(n=-N..N)(1-|n|/N)e(nx)=(1/N)(sin(πNx)/sin(πx))^2.
- For f in L^1(T), int_0^1 f(u)Δ_N(x-u)du=sum_(n=-N..N)(1-|n|/N)int_0^1 f(u)e(n(x-u))du=σ_N(x).
- int_0^1 Δ_N dx=1, Δ_N>=0, max Δ_N=Δ_N(0)=N. |sin πx|>=2||x|| implies
(E.3) 0<=Δ_N(x)<=min(N,1/(4N||x||^2)).
- For 0<δ<=1/2:
(E.4) int_δ^(1-δ) Δ_N(u)du=2int_δ^(1/2)Δ_N(u)du<(1/(2N))int_δ^(1/2)du/u^2<(1/(2N))int_δ^inf du/u^2=1/(2Nδ).

#### [p. 367] Theorem E.1
- f(x)-σ_N(x)=int_0^1 Δ_N(x-u)(f(x)-f(u))du=int_0^1 Δ_N(u)(f(x)-f(x-u))du.
- Split integral into [-δ,δ] and [δ,1-δ]: I_1+I_2. Uniform continuity by compactness => for ε>0 choose δ>0 with |f(x)-f(y)|<ε whenever ||x-y||<δ; hence |I_1|<=int_(-δ)^δ Δ_N(u)|f(x)-f(x-u)|du<ε int_(-δ)^δ Δ_N(u)du<ε.
- Boundedness |f|<=M => |I_2|<=2M int_δ^(1-δ) Δ_N(u)du<M/(Nδ) by (E.4). N>M/(δε) gives |f-σ_N|<2ε uniformly.

### [p. 367] E.2 Quantitative Trigonometric Approximation
- fhat(t)=int_R f(x)e(-tx)dx for f in L^1(R). Seek entire S_± for I=[α,β], δ>0 with Fourier support in (-δ,δ), S_-<=χ_I<=S_+, small integrals int_R(S_+-χ_I),int_R(χ_I-S_-). Periodize via Poisson for arcs of T.

#### [p. 368] Theorem E.2
(E.5) B(z)=(sin(πz)/π)^2(2/z+sum_(n=0..inf)1/(z-n)^2-sum_(n=1..inf)1/(z+n)^2).
- Exponential-type class E^σ as in Notation. (f) implies B in E^(2π). Fourier transform of f in L^1([-c,c]) defines entire function in E^(2πc). B not in L^1(R) nor transform of L^1(R) (B does not tend to 0 at infinity), but (f) suggests supp Bhat subset [-1,1].
- Partial fraction (π/sin πz)^2=sum_(n=-inf..inf)1/(z-n)^2. [p. 369] Difference bounded entire, ->0 as z->i inf; hence zero. Combine (E.5):
(E.6) B(z)=1+2(sin(πz)/π)^2(1/z-sum_(n=1..inf)1/(z+n)^2).
- For z outside (-inf,0], int_0^inf (u+z)^(-2)du=1/z. Integration by parts for f with continuous first derivative: int_α^β f(u)du=f(β)(β-α)-int_α^β f'(u)(u-α)du.
- α=n-1,β=n,f(u)=(u+z)^(-2) gives int_(n-1)^n(u+z)^(-2)du=(z+n)^(-2)+2int_(n-1)^n(z+u)^(-3){u}du if z outside [-n,-n+1]. Sum n>=1, combine (E.6):
(E.7) B(z)=1+4(sin(πz)/π)^2 int_0^inf {u}/(u+z)^3 du for z outside (-inf,0].
- [p. 370] Similarly
(E.8) B(z)=-1+2(sin(πz)/π)^2(1/z+sum_(n=0..inf)1/(z-n)^2).
(E.9) B(z)=-1+4(sin(πz)/π)^2 int_0^inf (1-{u})/(u-z)^3 du for z outside [0,inf).
- (a),(b) immediate from (E.5), removable poles; (c),(d) for x>0 by (E.7), integral in [0,(1/2)x^(-2)], x<0 by (E.9), extend to x=0 by continuity and B(0)=1.
- Differentiate (E.7),(E.9), estimate terms for (e). For z=x+iy, (sin πz)^2<<exp(2π|y|). Re z>=0 implies |u+z|>=max(u,|z|)>=(u+|z|)/2, so int_0^inf {u}/(u+z)^3du<<int_0^inf du/(u+|z|)^3<<|z|^(-2); analogous Re z<0, (E.9). This proves (f).
(E.10) V(z)=(sin(πz)/π)^2(2/z+sum_(n=-inf..inf)sgn(n)/(z-n)^2).
- B(z)=V(z)+(sin πz)^2/(πz)^2. V(x),sgn(x) odd => int_(-X)^X(V(x)-sgn(x))dx=0.
- int_R (B-sgn)dx=lim_(X->inf)int_(-X)^X(V-sgn+(sin(πx)/(πx))^2)dx=int_R(sin(πx)/(πx))^2dx=1 (residues), giving (g).
- [p. 371] Alternative (c) from (E.6),(E.8) integral test, e.g. x>0: sum_(n>=1)1/(x+n)^2<int_0^inf du/(x+u)^2=1/x.

#### [p. 371] Theorem E.3
- Set S_+(z)=(1/2)B(δ(z-α))+(1/2)B(δ(β-z)), S_-(z)=-(1/2)B(δ(α-z))-(1/2)B(δ(z-β)).
- [p. 372] Theorem E.2(d) gives (a). E.2(c) gives S_+(x)>=(1/2)sgn(δ(x-α))+(1/2)sgn(δ(β-x))=χ_I(x) except endpoints. α<β: continuity extends inequalities to endpoints. α=β: S_+(α)=B(0)=1. Similarly S_-<=χ_I.
- int_R S_+ dx=β-α+(1/2)int_R(B(δ(x-α))-sgn(δ(x-α)))dx+(1/2)int_R(B(δ(β-x))-sgn(δ(β-x)))dx=β-α+1/δ by Theorem E.2(d),(g); similarly S_-.
- S_± in L^1(R); Shat_±(t)=int_R S_±(x)e(-tx)dx. Entire integrand S_±(z)exp(-2πitz) <<_(α,β,δ)|z|^(-2) in lower half-plane for t>=δ by E.2(f) (sign terms cancel outside bounded interval). Replace real contour with lower semicircle => Shat_±(t)=0. Upper semicircle for t<=-δ => same.
- E.2(e) => B of bounded variation on R, hence S_± too. |Shat_±(t)|<=|χhat_I(t)|+|Shat_±(t)-χhat_I(t)|<=||χ_I||_1+||S_±-χ_I||_1=β-α+δ^(-1).

#### [p. 373] Theorem E.4
- δ=N+1, S_± from E.3; put T_±(x)=sum_(n in Z)S_±(x+n). E.3(a) => locally uniform convergence, continuity; E.3(b) => majorant/minorant on T.
- Theorem D.3 (Poisson) applies by E.3(a),(e): T_±(x)=lim_(K->inf)sum_(k=-K..K)Shat_±(k)e(kx). By E.3(d), Shat_±(k)=0 for |k|>=N+1, hence (E.11), That_±(k)=Shat_±(k).
- int_0^1 T_±=That_±(0)=Shat_±(0)=int_R S_±, equals β-α±1/(N+1) by E.3(c); coefficient bound by E.3(f).
- Optimal iff (K+1)|I| integer (K is degree as used in later exercises). Text says estimates in (a) optimal while those in (b) not. [note: (a),(b) here are inequality and integral of the same polynomials, not the two examples in Figure E.3; compare Exercise 6.]

#### [p. 374] Theorem E.5
- S_± as E.3 for I=[M+1,M+N], put w_±(u)=S_±(u), giving (a). Apply Poisson D.3 to S_±(u)e(ux):
W_±(x)=sum_(n=-inf..inf)w_±(n)e(nx)=sum_(k=-inf..inf)Shat_±(k-x).
- δ<=1/2 and E.3(d) imply W_±(x)=0 if ||x||>=δ. At x=0 only k=0 contributes, so W_±(0)=Shat_±(0)=N-1±1/δ by E.3(c). Absolute convergence by E.3(a).

#### [p. 374-379] E.1.1 Exercises (number as printed; belongs to E.2; statements, proofs not supplied)
1. I=[α,β] in R, K=(β-α)δ positive integer. f in L^1(R), continuous, bounded variation, f>=χ_I everywhere, fhat(t)=0 for |t|>=δ.
- [p. 375] (a) Show sum_(n=-inf..inf) f(n/δ+x)=δ fhat(0) for all x. (b) Choose x with n/δ+x in I for K+1 n. (c) Deduce int_R f>=β-α+1/δ; S_+ of E.3 optimal for integer (β-α)δ.
2. Prove identities:
- (a) (sin(πx)/(πx))^2=int_(-1)^1(1-|t|)e(tx)dt.
- (b) (sin πx)^2/x=π int_0^1 sin(2πtx)dt.
- (c) sum_(n=-N..N)sgn(n)e(-nt)=-i cot πt+i cos(π(2N+1)t)/sin πt.
- (d) sgn(x)=(2/π)int_0^inf sin(2πtx)dt/t.
3. V as (E.10), V_N(z)=(sin(πz)/π)^2(2/z+sum_(n=-N..N)sgn(n)/(z-n)^2).
- (a) Use Exercise 2 or otherwise to show V_N(x)=2int_0^1((1-t)cot πt+1/π)sin(2πtx)dt-2int_0^1(cos(π(2N+1)t)/sin πt)(1-t)sin(2πtx)dt.
- (b) Riemann–Lebesgue lemma gives V(x)=2int_0^1((1-t)cot πt+1/π)sin(2πtx)dt.
- [p. 376] (c) Let
(E.12) φ(t)=1 if t=0; π(1-|t|)t cot πt+|t| if 0<|t|<=1; 0 if |t|>1.
- Show V'(x)=2int_(-1)^1 φ(t)e(xt)dt.
- (d) φ nonnegative, continuously differentiable on R, strictly decreasing on [0,1].
- (e) V odd entire, V(z)=1-6(sin(πz)/π)^2 int_0^inf {u}(1-{u})/(z+u)^4 du for z outside (-inf,0].
- (f) V(n)=sgn(n) for all integer n, V'(n)=0 for n!=0, V'(0)=2, 0<=V(x)<=1 for x>0.
- (g) x>0 => V(x)-1<<min(1,x^(-3)), V'(x)<<min(1,x^(-3)).
- (h) Show all zeros of V'(z) lie on real axis.
- (i) V(x)-sgn(x)=int_(-inf)^inf ((φ(t)-1)/(πit))e(tx)dt.
4. [p. 377] Let P(x)=((K+1)/2)sum_(n=-inf..inf)V'((K+1)(n+x)), Q(x)=(1/2)sum_(n=-inf..inf)(V((K+1)(n+x))-sgn(n+x)), R(x)=Q(x)-{x}+1/2.
- (a) P trigonometric polynomial of degree K, Phat(k)=φ(k/(K+1)) with φ from (E.12).
- (b) Qhat(k)=(φ(k/(K+1))-1)/(2πik) for k!=0, Qhat(0)=0.
- (c) R trigonometric polynomial of degree K with Rhat(k)=φ(k/(K+1))/(2πik) for k!=0, Rhat(0)=0, R'(x)=P(x)-1. [note: using ordinary {x}, R at integers differs from continuous representative by 1/2; printed definition retained.]
- (d) For all x, R(x)-Δ_(K+1)(x)/(2(K+1))<=1/2-{x}<=R(x)+Δ_(K+1)(x)/(2(K+1)).
5. P,Q as above, f of bounded variation on T.
- [p. 378] (a) If f continuous at x, show f(x)=int_0^1 f(x+u)P(u)du+int_0^1 Q(u)df(x+u).
- (b) f real-valued of bounded variation: for all x, -int_0^1 Δ_(K+1)(x-u)/(2(K+1)) |df(u)|<=f(x)-int_0^1 f(x+u)P(u)du<=int_0^1 Δ_(K+1)(x-u)/(2(K+1)) |df(u)|.
- (c) int_0^1 f(x+u)P(u)du polynomial of degree <=K with coefficients φ(k/(K+1))fhat(k).
- (d) int_0^1 Δ_(K+1)(x-u)|df(u)| polynomial degree <=K with coefficients ((1-|k|/(K+1))/(2(K+1)))int_0^1 e(-ku)|df(u)| as printed. [note: factor 1/(2(K+1)) on coefficients but not on integral in (d).]
- (e) T_±(x)=int_0^1 f(x+u)P(u)du±int_0^1 Δ_(K+1)(x-u)/(2(K+1)) |df(u)|. Show polynomial degree <=K, T_-<=f<=T_+ everywhere, int_0^1 T_±(u)du=int_0^1 f(u)du±Var_T(f)/(2(K+1)).
- (f) For f=χ_[α,β], show these T_± equal those of E.4; hence That_±(k)=(φ(k/(K+1))sin(πk(β-α))/(πk)±((1-|k|/(K+1))/(K+1))cos(πk(β-α)))e(-k(β+α)/2) for 0<|k|<=K, That_±(0)=β-α±1/(K+1).
6. (a) T polynomial degree <=K, N>K: any real α, (1/N)sum_(n=1..N)T(α+n/N)=int_0^1 T(x)dx.
- [p. 379] (b) I=[α,β] arc of T, (β-α)N integer <N, T in L^1(T), T>=χ_I everywhere. Show sum_(n=1..N)T(α+n/N)>=(β-α)N+1.
- (c) T polynomial degree <=K, (β-α)(K+1) integer <K+1 and T>=χ_[α,β]: int_0^1 T>=β-α+1/(K+1).
- (d) Same assumptions but T<=χ_[α,β]: int_0^1 T<=β-α-1/(K+1).
7. (Barton et al. 2000) B as (E.5); positive integer M=β-α, α,β real. Show B(x-α)+B(β-x)>=0 all real x.

### [p. 379] E.3 An additional trigonometric majorant
(E.13) s(x)={x}-1/2 if x not in Z; 0 if x in Z.
- Lemma D.1:
(E.14) s(x)=-sum_(0<|k|<=K)e(kx)/(2πik)+O(min(1,1/(K||x||))).
- Exercise E.2.1.4 sharp majorants/minorants; applies to s(x),{x}-1/2,-{-x}+1/2 since only integer values differ, approximants continuous. For sums sum_k a_k s(x_k) with complex or mixed signs, use error estimates instead.
- [p. 380] Lemma 16.4:
(E.15) sum_(k=1..K)e(kx)<<min(K,1/||x||).
(E.16) f_K(x)=min(1,1/(K||x||)).

#### [p. 380] Theorem E.6
- fhat_K(0)≍(log K)/K. f_K real and even => fhat_K(-k)=fhat_K(k); suffice k>0. For 0<k<=K, fhat_K(k)<<(1/K)(1+int_(1/K)^(1/k)dx/x+int_(1/k)^(1/2)e(kx)dx/x).
- [p. 381] Integrate last integral by parts: [e(kx)/(2πikx)]_(1/k)^(1/2)+(1/(2πik))int_(1/k)^(1/2)e(kx)dx/x^2<<1+(1/k)int_(1/k)^(1/2)dx/x^2<<1. Thus stated Fourier bound. [note: splitting at 1/k requires k>=2 for subintervals ordered; k=1 bounded by fhat_K(0).]
- f_K,g_K even periodic; reduce 0<=x<=1/2. Δ_K Fejér kernel (E.2).
(E.17) g_K(x)=(f*Δ_K)(x)=int_0^1 Δ_K(u)f_K(x-u)du.
- Δ_K decreasing on [0,1/K]. int_0^(1/(2K))Δ_K(u)du>=Δ_K(1/(2K))/(2K)=1/(2K^2 sin^2(π/(2K)))>=2/π^2 by sin δ<=δ.
- f_K,Δ_K nonnegative, f_K weakly decreasing on [-1/K,1/2]. Then g_K>=int_0^(1/(2K))Δ_K(u)f_K(x-u)du>=f_K(x)int_0^(1/(2K))Δ_K(u)du>>f_K(x).
- Consequently can replace error in (E.14) with O(g_K(x)) and RHS of (E.15) by Kg_K(x); avoids Fourier coefficients of index >K.

#### [p. 382] E.2.1 Exercise (number as printed; belongs to E.3; statements, proofs not supplied)
1. K>=2, f_K as (E.16).
- (a) Show fhat_K(0)=(2/K)(1+log(K/2)). Write fhat_K(k)=2int_0^(1/K)cos(2πkx)dx+(2/K)int_(1/K)^(1/2)cos(2πkx)dx/x=T_1+T_2.
- (b) For k!=0 show T_1=sin(2πk/K)/(πk), T_2=-sin(2πk/K)/(πk)+(1/(πkK))int_(1/K)^(1/2)sin(2πkx)dx/x^2.
- (c) Deduce fhat_K(k)=(1/(πkK))int_(1/K)^(1/2)sin(2πkx)dx/x^2 for k!=0.
- (d) Deduce fhat_K(k)<<K/k^2 for k>=K.
- (e) If (β-α)δ not integer, show S_+(x)>χ_I(x), hence S_+ not optimal because some c<1 has c S_+(x)>=χ_I(x) for all x.
[p. 382] Section boundary: Exercise E.2.1(1e) above completes E.3; resume at E.4 on this PDF page. Progress line counts fully covered pages.

### [p. 382] E.4 Maximal inequalities
- Aim to bound max_(ν<=N)|sum_(n=1..ν)c_n| from estimates for full sums, with little loss.

### [p. 383] E.4.1 Elementary estimates
- For f in L^1(T), fhat(n)=int_T f(x)e(-nx)dx, s_N=sum_(n=-N..N)fhat(n)e(nx); D_K(x)=sum_(n=-K..K)e(kx)=sin((2K+1)πx)/sin(πx). [note: summation variable n, exponent k as printed.] Hence s_K=f*D_K, int_T|D_K|≍log 2N as printed (N instead of K).
(E.18) E_K(x)=min(2K+1,1/||x||).
- |D_K|<=E_K; E_K decreasing on [0,1/2], so |s_K(x)|<=int_T |f(u)|E_K(x-u)du.
(E.19) s*_K(x)=max_(1<=k<=K)|s_k(x)|.
(E.20) s*_K(x)<=int_T |f(u)|E_K(x-u)du.
- (E.20) follows since E_k<=E_K for 1<=k<=K.
(E.21) max_x s*_K(x)<<||f||_inf log 2K.
- Sharp order by f=sgn D_K, s_K(0)=int_T|D_K|≍log 2K.
- Cauchy: (int_T|f(u)|E_K(x-u)du)^2<=(int_T|f(u)|^2 E_K(x-u)du)(int_T E_K(x-u)du)<<(log 2K)int_T|f(u)|^2 E_K(x-u)du. Integrate in x:
(E.22) int_T s*_K(x)^2 dx<<(log 2K)^2 int_T|f(u)|^2du.
[p. 384] Directly by (E.20):
(E.23) int_T s*_K(x)dx<<(log 2K)int_T|f(u)|du.
- Period-q arithmetic f: fhat(k)=(1/q)sum_(n=1..q)f(n)e(-nk/q), f(n)=sum_(k=1..q)fhat(k)e(kn/q) by (4.3).
- For 0<N<=q, sum_(0<n<=N)f(n)-N fhat(0)=sum_(0<k<q)fhat(k)sum_(0<n<=N)e(kn/q) <<sum_(0<k<q)|fhat(k)|min(N,1/||k/q||) by (16.4). [note: source writes equality for real N as well as integers, but mean term then requires floor N; bound stated.]
- max_(0<N<=q)|sum_(0<n<=N)f(n)-N fhat(0)|<<(q log 2q)max_(0<k<q)|fhat(k)|.
- For f=χ nonprincipal mod q, fhat(k)<<q^(-1/2) by Gauss sums Theorems 9.7,9.10, yielding Pólya–Vinogradov (Theorem 9.18).
- [p. 385] Exercise E.4.5(2) for primitive χ: sum_(N=1..q)|sum_(0<n<=N)χ(n)|>>q^(3/2); Pólya–Vinogradov at most factor log q above truth.
(E.24) D(s)=sum_(n=1..N)a_n n^(-s).
- For real α,β, U>0, symmetry and sine addition:
(E.25) int_(-U)^U exp(iβu)sin(αu)du/u=int_(-U)^U cos(βu)sin(αu)du/u=(1/2)int_(-U)^U (sin((α+β)u)+sin((α-β)u))du/u=sgn(α+β)int_0^(|α+β|U)sin u du/u+sgn(α-β)int_0^(|α-β|U)sin u du/u.
- int_0^inf sin u du/u=π/2; si(x)=-int_x^inf sin u du/u, si(x)<<min(1,1/x) for x>=0 ((5.6)).
- Hence (E.25)=sgn(α+β)(π/2+si(|α+β|U))+sgn(α-β)(π/2+si(|α-β|U))=πχ_I(β)+O(min(1,1/(U|α-β|))+min(1,1/(U|α+β|))), I=[-α,α].
- For 0<=K<N integer take α=log(K+1/2), β=-log n, multiply a_n, sum:
- [p. 386] sum_(n=1..K)a_n=int_(-U)^U D(iu)sin(αu)du/u+O(sum_(n=1..N)|a_n|min(1,1/(U|log(n/(K+1/2))|))) as printed. [note: integral lacks factor 1/π required by preceding πχ_I; final bound only uses implied constants.]
- sin(αu)/u<<min(|α|,1/|u|), |log(n/(K+1/2))|>>1/N. Thus
(E.26) max_(y<=N)|sum_(n<=y)a_n|<<int_(-U)^U|D(iu)|min(log N,1/|u|)du+(N/U)sum_(n=1..N)|a_n|.
- Can replace a_n by a_n n^(-it) and integrate t with or without squaring; used in §19.4.

### [p. 386] E.4.2 The Hardy–Littlewood maximal inequality
(E.27) Mf(x)=sup_(0<|y|<=1/2)(1/y)int_x^(x+y)|f(u)|du.
- Equivalently maximum of sup_(0<y<=1/2)(1/y)int_(x-y)^x |f(u)|du and sup_(0<y<=1/2)(1/y)int_x^(x+y)|f(u)|du.
- Hardy–Littlewood Maximal Theorem (unnumbered): f in L^1(T), r>1, int_T|f|^r<inf => int_T Mf(x)^r dx<=(r/(r-1))^r int_T |f(x)|^r dx.
- [p. 387] σ_N=f*Δ_N by §E.1. Let F_N(x)=min(1,1/(4N||x||^2)) as printed; text invokes (E.3) to assert 0<=Δ_N<=F_N. [note: Δ_N(0)=N, (E.3) has min(N,...), not min(1,...).]
- F_N even and decreasing on [0,1/2]; σ_N(x)<<int_(-1/2)^(1/2)|f(x-u)|F_N(u)du<=Mf(x)int_(-1/2)^(1/2)F_N(u)du<<Mf(x).
- Hence sup_N|σ_N(x)|<<Mf(x), ||sup_N|σ_N|||_L^r(T)<<_r||f||_L^r(T) for r>1. Works for even decreasing envelopes of bounded integral; Abel/Poisson kernel already monotone (Exercise 5).

### [p. 387] E.4.3 The Rademacher–Menchov device
- R=ceil(log N/log 2), dyadics dN/2^R spaced <=1. Xcal consists of x=sum_(r=1..R)ε_r(x)2^(-r) with ε_r=0 or 1. Text gives max_(1<=ν<=N)|sum_(n=1..ν)c_n|=max_(x in Xcal)|sum_(1<=n<=xN)c_n|. [note: Xcal excludes x=1 so full sum at ν=N is not represented; can separately include it. R=0 for N=1.]
- d_r(x)=sum_(s<r)ε_s(x)2^(-s), 1<=r<=R+1. sum_(1<=n<=xN)c_n=sum_(r=1..R)sum_(Nd_r<n<=Nd_(r+1))c_n. Cauchy bounds its squared modulus by R sum_r |sum_(Nd_r<n<=Nd_(r+1))c_n|^2.
- [p. 388] d_r=s/2^(r-1), d_(r+1) either d_r or d_r+1/2^r; majorize by all s=0,...,2^(r-1)-1:
(E.28) max_(1<=ν<=N)|sum_(n=1..ν)c_n|^2<=R sum_(r=1..R)sum_(s=0..2^(r-1)-1)|sum_(Ns/2^(r-1)<n<=Ns/2^(r-1)+N/2^r)c_n|^2.
- For fixed r, I_s=(N2^(1-r)s,N2^(1-r)(s+1/2)] disjoint in (0,N], total length N/2. Substitute c_n e(nx), integrate x: orthogonality => int_0^1 max_(1<=ν<=N)|sum_(n=1..ν)c_n e(nx)|^2 dx<<(log N)^2 sum_(n=1..N)|c_n|^2. Other Bessel/bilinear families usable; typically R^2 loss relative to optimal (E.37).

#### [p. 388] Theorem E.7
- Consequence: for large V, M(χ)<=V sqrt(q) except <<_k φ(q)/V^(2k) characters.
- Hölder: sufficient prove for integral k>=2 arbitrarily large, constants may depend on k. For q>1 aim
(E.29) sum_χ^* M(χ)^(2k)<<φ(q)q^k.
- [p. 389] If χ induced by primitive χ* mod r, r|q, s=q/r, reduce by inclusion-exclusion. Source writes sum_(χ!=χ_0)M(χ)^(2k)<<sum_(r|d,r>1)d(q/r)^(2k)sum_(χ mod r)^* M(χ)^(2k)<<sum_(r|q)d(q/r)^(2k)r^k φ(r)<<q^kφ(q)sum_(s|q)d(s)^(2k)/s^k<<q^kφ(q). [note: first modulus condition r|d instead of r|q as printed.]
- Acal={a2^(-R):a in Z,0<=a<2^R}. For α in Acal, α=sum_(r=1..R)ε_r2^(-r). ν_1=0, ν_r=2^r sum_(m=1..r-1)ε_m2^(-m), ν_r<2^r; (0,α] disjoint union of (ν_r2^(-r),(ν_r+ε_r)2^(-r)].
- Choose N=N(χ)<q attaining M(χ). Some α=α(χ) in Acal with N<=αq<N+q2^(-R) as stated. [note: Acal excludes 1, so choice can fail for N close to q; including endpoint or rounding downward changes only the stated short tail.]
(E.30) M(χ)<=|sum_(1<=n<=αq)χ(n)|+q2^(-R).
- Take R=floor(log q/(2 log 2)), then suffices
(E.31) sum_χ^*|sum_(1<=n<=αq)χ(n)|^(2k)<<φ(q)q^k.
- Hölder with weights r:
(E.32) |sum_(1<=n<=αq)χ(n)|^(2k)=|sum_(r=1..R)sum_(ν_r2^(-r)q<n<=(ν_r+ε_r)2^(-r)q)χ(n)|^(2k)<=(sum_(r=1..R)r^(-2k/(2k-1)))^(2k-1) sum_(r=1..R)r^(2k)|sum_(ν_r2^(-r)q<n<=(ν_r+ε_r)2^(-r)q)χ(n)|^(2k).
- [note: printed (E.32) lacks exponent 2k-1 on the first bracket; this bracket is O_k(1) either way.]
- [p. 390] §9.4 (Vol. I pp. 309–311): primitive χ mod q>1, real u<v, sum_(uq<n<=vq)χ(n)=τ(χ)sum_(0<|h|<=H)conj(χ(h))(e(-hu)-e(-hv))/(2πih)+O(1+qH^(-1)log q).
(E.33) a(h)=a(h,r)=(e(h/2^r)-1)/h<<min(2^(-r),h^(-1)).
- For dyadic interval of (E.32), absolute character sum <<q^(1/2)|sum_(0<h<=H)χ(h)e(hν_r/2^r)a(h)|+q^(1/2)|sum_(0<h<=H)conj(χ(h))e(hν_r/2^r)a(h)|+1+qH^(-1)log q.
- By (E.32), sum_χ^*|sum_(n<=αq)χ(n)|^(2k)<<sum_χ^*sum_(r=1..R)r^(2k)q^k|sum_(0<h<=H)χ(h)e(hν_r/2^r)a(h)|^(2k)+sum_χ^*sum_(r=1..R)r^(2k)(1+(qH^(-1)log q)^(2k)).
- Last <<φ(q)R^(2k+1)(1+(qH^(-1)log q)^(2k)), acceptable for H≍q^(1/2)(log q)^3. Remove dependence ν_r on χ by summing all ν, and allow all characters. For (E.31) suffices
(E.34) sum_χ sum_(r=1..R)sum_(ν=0..2^r-1)r^(2k)|sum_(0<h<=H)χ(h)e(hν2^(-r))a(h)|^(2k)<<φ(q).
(E.35) (sum_(0<h<=H)χ(h)e(hν2^(-r))a(h))^k=sum_(0<h<=H^k)χ(h)b(h).
(E.36) b(h)=b_k(h;r,ν)<<d_k(h)min(2^(-kr),h^(-1)).
- (E.36) follows from (E.33).
- [p. 391] Orthogonality (4.15), Exercise 4.2.1.2: sum_χ|sum_(n=1..q)c_nχ(n)|^2=φ(q)sum_(n=1..q,(n,q)=1)|c_n|^2, hence for range M+1<=n<=M+N, sum_χ|sum_n c_nχ(n)|^2=φ(q)sum_(h=1..q,(h,q)=1)|sum_(n≡h mod q)c_n|^2 (inner n in range).
- Thus sum_χ|sum_(0<h<=H^k)χ(b)b(h)|^2<<φ(q)sum_(h=1..q)(sum_(m=0..q^k)d_k(h+mq)min(2^(-kr),(h+mq)^(-1)))^2. [note: χ(b) in first display instead of χ(h); subsequent display uses χ(h).]
- m<=q^k => d_k(h+mq)<<q^ε. Separate m=0 and m>0: bound <<φ(q)sum_(h=1..q)d_k(h)^2 min(2^(-2kr),h^(-2))+φ(q)sum_(h=1..q)(q^(-1+ε)sum_(m=1..q^k)1/m)^2<<φ(q)2^(-kr)r^(k^2-1)+q^(3ε), using sum_(s<=x)d_k(s)^2<<_k x(log 2x)^(k^2-1).
- Since k>=2 and 2^R<=sqrt(q), LHS (E.34)<<sum_(r=1..R)r^(2k)2^r(φ(q)2^(-kr)r^(k^2-1)+q^(3ε))<<φ(q)+q^(4ε)2^R<<φ(q). Thus (E.34),(E.31),(E.29) and theorem.

### [p. 392] E.4.4 The Carleson–Hunt Theorem
- For p>1 and f in L^p(T) the theorem in Results bounds the maximal partial sum in L^p; convergence a.e. a corollary. No proof supplied. For p=2, positive frequencies:
(E.37) int_T max_(1<=ν<=N)|sum_(n=1..ν)a_n e(nx)|^2dx<=C_H sum_(n=1..N)|a_n|^2
with absolute C_H for arbitrary complex a_n. Used in Ch.19 maximal large sieve.

#### [p. 392] E.4.5 Exercises (statements, proofs not supplied)
1. E_K,s*_K as (E.18),(E.19). Real 1<p<inf, 1/p+1/q=1. Use Hölder to show ||s*_K||_L^p(T)<<(log 2K)||f||_L^p(T).
2. Primitive χ mod q>1. Text says χhat(-1)=τ(χ), so χhat(-1)=q^(1/2). [note: with DFT convention p. 384, χhat(-1)=τ(χ)/q and its modulus q^(-1/2); following (a) uses normalization q^(-2).]
- (a) s(u)=sum_(0<n<=u)χ(n). Show χhat(-1)=(2πi/q^2)int_1^q s(u)e(u/q)du using Riemann–Stieltjes integration by parts or otherwise. [note: sign printed +; boundary term zero and derivative of e(u/q) positive, so integration by parts normally gives -.]
- (b) Deduce (1/q)int_0^q|s(u)|du>=sqrt(q)/(2π).
[p. 393] (c) Deduce M(χ)>=sqrt(q)/(2π) for all primitive characters mod q.
3. f arithmetic period q.
- (a) M,N integers, 0<N<=q: sum_(n=M+1..M+N)f(n)e(an/q)=sum_(k=1..q)fhat(k)sum_(n=M+1..M+N)e(n(a+k)/q).
- (b) Above <<sum_(k=1..q)|fhat(k)|min(N,1/||(a+k)/q||).
- (c) Deduce
(E.38) max_(1<=M<=q,1<=N<=q)|sum_(n=M+1..M+N)f(n)e(an/q)|<<sum_(k=1..q)|fhat(k)|min(q,1/||(a+k)/q||).
- (d) Show
(E.39) max_(1<=M,N,a<=q)|sum_(n=M+1..M+N)f(n)e(an/q)|<<q(log 2q)max_k|fhat(k)|.
- For M=0,N=q and suitable a, LHS as large as q max |fhat(k)|, within factor log 2q of sharp.
- (e) Show
(E.40) sum_(a=1..q)max_(1<=M,N<=q)|sum_(n=M+1..M+N)f(n)e(an/q)|<<q(log 2q)sum_(k=1..q)|fhat(k)|.
- (f) sum_(k=1..q)|fhat(k)|min(q,1/||(a+k)/q||)<<(q log 2q)^(1/2)(sum_(k=1..q)|fhat(k)|^2 min(q,1/||(a+k)/q||))^(1/2).
[p. 394] (g) Deduce
(E.41) sum_(a=1..q)max_(1<=M,N<=q)|sum_(n=M+1..M+N)f(n)e(an/q)|^2<<(q log 2q)^2 sum_(k=1..q)|fhat(k)|^2.
- For M=0,N=q LHS=q^2 sum_k|fhat(k)|^2, log^2 loss at most.
4. β real, f(x)=||x||^(-1)(-log||x||)^β. (a) f in L^1(T) for β<-1. (b) With Mf from (E.27), show for β!=-1, Mf(x)≍_β ||x||^(-1)(-log||x||)^(1+β). [note: for β>-1 f not integrable at 0; sup can be infinite; (c) concerns integrable range.] (c) -2<β<-1 implies f in L^1(T) but Mf not in L^1(T).
5. For 0<=r<1, Poisson kernel:
(E.42) P_r(x)=sum_(k=-inf..inf)r^|k| e(kx)=1+2sum_(k=1..inf)r^k cos(2πkx).
- r->11 corresponds to K->inf as printed. [note: source prints 11; later r->1^- clarifies.]
- (a) For fixed r, series absolutely uniformly convergent, P_r continuous, Phat_r(k)=r^|k| for all integer k.
- (b) P_r=(1-r^2)/(1-2r cos(2πx)+r^2).
- (c) P_r=(1-r^2)/((1-r)^2+4r sin^2 πx).
- (d) int_0^1 P_r dx=1. (e) P_r>=0.
- (f) 1/2<=r<1 => P_r(x)<=min((1+r)/(1-r),(1-r)/sin^2 πx).
[p. 395] (g) For f in L^1(T), (f*P_r)(x)=sum_(k=-inf..inf)r^|k| fhat(k)e(kx). (h) f continuous period 1 => f*P_r->f uniformly as r->1^-. (i) P_r decreasing for 0<=x<=1/2. (j) f in L^1(T), |P_r*f|<=Mf all x. (k) f in L^r(T) with r>1 => ||sup_(r<1)|P_r*f|||_L^r(T)<<||f||_L^r(T). [note: r used for both integration exponent and Poisson parameter as printed.]
6. (a) For arbitrary complex c_n show sum_(χ mod q)|sum_(n=M+1..M+N)c_nχ(n)|^2<=φ(q)(1+floor((N-1)/q))sum_(n=M+1..M+N,(n,q)=1)|c_n|^2.
- (b) Integers M,N>1,q>1, arbitrary complex c_n: sum_χ max_(1<=ν<=N)|sum_(n=M+1..M+ν)c_nχ(n)|^2<<(φ(q)(log N)^2+N log N)sum_(n=M+1..M+N,(n,q)=1)|c_n|^2.

### [p. 395] E.5 Notes
- [p. 396] Fejér sums: for f in L^1(T), ||f-σ_N(f)||_1->0; σ_N(f,x)->f(x) a.e. (Lebesgue 1905). Historical motivation omitted.
- Beurling: if F in E^(2π) and F(x)>=sgn x all real x, int_R(F-sgn)>=1 with equality iff F=B (E.5). For G in E^(2π), int_R|G-sgn|>=1/2 with equality iff G(z)=(sin(2πz)/π)(log 4+sum_(n=-inf..inf)(-1)^n sgn(n)(1/n+1/(2z-n))). [note: n=0 in printed sum has undefined 1/n, convention not supplied.] Better two-sided approximation not one-sided.
- Graham–Vaaler (1981): unique bandlimited L^1 majorants/minorants for E(λ,x)=exp(-λx) for x>=0, 0 for x<0, λ>0, and sgn(x)exp(-λ|x|),exp(-λ|x|); Fourier support [-1,1]. Precise Wiener–Ikehara theorem.
- Holt–Vaaler (1996): extremal S^-<=sgn<=S^+ minimizing int_R(S^+-S^-)|x|^(2ν+1)dx, ν>-1; bandlimited. [p. 397] Also characteristic functions of Euclidean balls. Carneiro–Vaaler (2010a,b): unique period-1 trigonometric polynomial u_N degree N majorizing log|e(x)-1|, least int_T u_N=(log 2)/(N+1); sharp upper bound for max_(|z|=1)log|F_N(z)| for monic degree-N polynomial roots on circle in terms of power sums of zeros, harmonic conjugate of discrepancy. Best L^1 entire approximations for even functions; periodized results including log|1-e(x)|. Further RH applications as cited, including |S(t)|<=(1/4+o(1))log t/loglog t and sharp S_n(t) bounds.
- F_± in L^1(R), F_-<=χ_[-L/2,L/2]<=F_+, supp Fhat_± subset [-δ,δ]. Text displays max int_R(χ_[-L/2,L/2]-F_-(x))dx=L-δ^(-1)f_-(Lδ), min int_R(F_+(x)-χ_[-L/2,L/2])dx=L+δ^(-1)f_+(Lδ). [note: extrema of integrals printed with χ subtracted and constants L retained; inconsistent with extremal integrals of F_± discussed next.]
- [p. 398] 0<=f_-(x)<=1, 0<f_+(x)<=1, both 1 at positive integers, <1 at nonintegers as stated. Logan (1977) announced identification of f_+; Donoho–Logan (1992) for 0<Lδ<1: max int_R χ_[-L/2,L/2](x)dx=0, min int_R F_+(x)dx=(2/δ)(1+sin(πLδ)/(πLδ))^(-1). [note: first integrand printed χ, not F_-; int χ=L.]
- Littmann (2013) for Lδ>=1: int_R(F_+-F_-)dx=(2/δ)(1+πLδ/(πLδ))^(-1) as printed. [note: ratio is identically 1; text says useful formulas for f_± difficult to derive.]
- Hardy–Littlewood family of seven inequalities: three on [a,b], three on T, one on R, proof via equidistributed rearrangement (Zygmund 1968 pp.29–33).
- Montgomery–Vaughan (1979) also prove sum_(2<p<=P)max_N|sum_(n=1..N)(n|p)|^(2k)<<_k π(P)P^k for all real k>0. Rademacher (1922), Menchov (1923) device; Lacey (2004) accessible L^2 Carleson–Hunt account.
[p. 398-400] E.6 References: bibliography excluded per protocol.

### [p. 401] Appendix F: Uniform Distribution; F.1 Uniform distribution (mod 1)
- For 0<=α<=1, Z(N,α)=card{1<=n<=N:0<=u_n<=α mod 1}. Uniform distribution defined by
(F.1) lim_(N->inf)Z(N,α)/N=α
for all α in [0,1].

#### [p. 402] Theorem F.1
- (F.2) linear in f; (a) equivalent to (F.2) for indicators of [0,α], hence period-1 step functions; (b) equivalent to (F.2) for e(kx) including k=0, hence trigonometric polynomials. (c)=> (b) immediate.
- (b)=>(a): 0<α<1, 2ε<=α<=1-2ε. Continuous periodic piecewise linear L_+ with vertices (0,1+ε),(α,1+ε),(α+ε,ε),(1-ε,ε),(1,1+ε); L_- vertices (0,-ε),(ε,1-ε),(α-ε,1-ε),(α,-ε),(1,-ε).
- L_-+ε<=χ_[0,α]<=L_+-ε, int_0^1 L_±=α±2ε. Theorem E.1 gives trigonometric polynomials T_± with |L_±-T_±|<ε. Then T_-<=χ_I<=T_+, int T_->=α-3ε, int T_+<=α+3ε.
- Z(N,α)<=sum_(n=1..N)T_+(u_n); (b) gives limit of normalized sum int T_+<=α+3ε. Thus limsup Z/N<=α+3ε, similarly liminf>=α-3ε by T_-. [p. 403] ε arbitrary => (a).
- (a)=>(c): proper Riemann integrability gives step S_-<=f<=S_+ with int(f-S_-)<ε,int(S_+-f)<ε. As above, limsup (1/N)sum f(u_n)<=lim (1/N)sum S_+(u_n)=int S_+<int f+ε, analogous liminf. Conclude.
- Probability measure µ>=0 with µ(T)=1; Dirac δ(S)=1 if 0 in S, 0 otherwise, λ Lebesgue.
(F.3) µ_N(x)=(1/N)sum_(n=1..N)δ(x-u_n).
- int_T f dµ_N=(1/N)sum_(n=1..N)f(u_n).
(F.4) µhat(k)=int_T e(-kx)dµ.
- [p. 404] µhat_N(k)=(1/N)sum_(n=1..N)e(-ku_n). Weyl equivalent assertions: µ_N([0,α])->α all α (weak convergence to λ); µhat_N(k)->0 each integer k!=0; int f dµ_N->int f dλ for properly Riemann-integrable f. Same proof for any sequence of probability measures, not just empirical (F.3).

#### [p. 404] Theorem F.2
- Lemma 16.4: |sum_(n=1..N)e(nα)|<=min(N,1/(2||α||)).
- α=kθ for nonzero integer k, ||kθ||>0 => |(1/N)sum_(n=1..N)e(knθ)|<<1/(N||kθ||)<<_(k,θ)1/N; Theorem F.1(b).
- Converse obvious. Density mod 1 implies for any real β, ε>0 infinitely many n with ||nθ+β||<ε. [note: preceding sentence says nθ are dense without specifying modulo 1; last inequality specifies meaning.]

#### [p. 404] F.1.1 Exercises (statements, proofs not supplied)
1. {u_n} uniformly distributed mod 1, c real, v_n=u_n+c: show {v_n} uniformly distributed.
2. (a) f in L^1(T): for every ε>0 there exists trigonometric polynomial T with int_T|f-T|<ε.
[p. 405] (b) f real period 1, for every ε>0 polynomials T_-<=f<=T_+ all x and int_T(T_+-T_-)<ε: show Riemann-integrable on [0,1].
3. f period 1, lim_(N->inf)(1/N)sum_(n=1..N)f(u_n) exists whenever {u_n} uniformly distributed: show f properly Riemann-integrable.
4. (a) Show limsup_(N->inf)(1/N)card{1<=n<=N:{log n} in [0,1/2]}=(e-exp(1/2))/(e-1).
- (b) Corresponding liminf=(exp(1/2)-1)/(e-1).
- (c) Show (1/N)sum_(n=1..N)e(k log n)=N^(2πik)/(2πik+1)+O((|k|+1)log N/N).
- (d) {log n} not uniformly distributed mod 1.
5. lim_(n->inf)(u_(n+1)-u_n)=α, α irrational => {u_n} uniformly distributed mod 1.
6. I,J arcs of T, α irrational,u_n=nα. For each nonnegative integer m, d_m=lim_(N->inf)(1/N)card{n in [1,N]:u_n in I,u_(n-m) in J} exists; prove lim_(M->inf)(1/M)sum_(m=1..M)d_m=|I||J|.

### [p. 405] F.2 Quantitative estimates
- D(N,α)=Z(N,α)-Nα, 0<=α<=1; [p. 406] D*(N)=sup_(0<=α<=1)|D(N,α)|.
- Companion to F.1: (d) D*(N)=o(N) as N->inf, equivalent to uniform convergence in (F.1). (d)=>(a) immediate. If 0<=α<=β<=1, D(N,β)-D(N,α)>=-N(β-α) by Z increasing. If |D*(N,m/M)|<εN for m=0,...,M (source uses D* with two args), then |D(N,α)|<(ε+1/M)N all α. Hence (a)=>(d).

#### [p. 406] Theorem F.3
- [p. 407] Theorem E.4 minorant T_- of degree K: count=sum_(n=1..N)χ_I(u_n)>=sum_n T_-(u_n)=sum_(k=-K..K)That_-(k)sum_n e(ku_n).
- That_-(0)=β-α-1/(K+1) by E.4(b). |fhat(k)|<=||f||_1 for f in L^1(T); χhat_I(k)=e(-k(α+β)/2) sin(πk(β-α))/(πk) for k!=0.
- Apply with f=χ_I-T_-: |χhat_I(k)-That_-(k)|<=1/(K+1) by E.4(b). Thus |That_-(k)|<=1/(K+1)+|sin(πk(β-α))/(πk)| for k!=0.
(F.5) card{n in [1,N]:u_n in I}>=(β-α)N-N/(K+1)-2sum_(k=1..K)(1/(K+1)+|sin(πk(β-α))/(πk)|)|sum_(n=1..N)e(ku_n)|.
- |sin u|<=1, 2(1/(K+1)+1/(πk))<=2(1/k+1/(3k))<3/k; yields lower bound. Upper analogous with T_+. α=0 and β varying bounds D*(N).

#### [p. 408] Theorem F.4
- (F.5), |sin u|<=|u|, β-α>=3/(K+1): lower bound >=(β-α)N-(1/3)(β-α)N-(8/3)(β-α)sum_(k=1..K)|sum_(n=1..N)e(ku_n)| >=(1/3)(β-α)N by hypothesis.

#### [p. 408] F.2.1 Exercises (statements, proofs not supplied)
1. A dense subset of [0,1]; if (F.1) holds all α in A, show holds all α, hence uniform distribution.
2. p odd prime, u_n=n^2/p for 1<=n<=p. (a) Show |sum_(n=1..p)e(ku_n)|=p if k≡0 mod p, sqrt(p) otherwise. (b) D*(p)<<sqrt(p)log p. (c) Special case of what familiar inequality?
3. (a) D*(N)>=1/2 for all sequences and N>=1. (b) For N equally spaced points mod 1, D*(N)<=1.
4. (a) Concatenate u_1,...,u_M and v_1,...,v_N into w with w_m=u_m (m<=M), w_(M+n)=v_n (n<=N). Show D*(M+N;w)<=D*(M;u)+D*(N;v).
- (b) If ||u_n-v_n||<=δ all n, show |D*(N;u)-D*(N;v)|<=δN all N>=1. [note: modular distance allows wrapping past 0; this bound need not hold for anchored discrepancy as defined.]
[p. 409] (c) u_n=nθ+β, |θ-a/q|<=A/q^2,(a,q)=1: show D*(q)<=A+1.
- (d) θ=(1+sqrt(5))/2, F_h hth Fibonacci: F_hθ=F_(h+1)+(-1)^(h+1)θ^(-h); deduce |θ-F_(h+1)/F_h|<=F_h^(-2).
- (e) (F_h,F_(h+1))=1. (f) N=F_h and any N consecutive members of {nθ}: D*(N)<=2.
- (g) Every positive integer N=F_(h_1)+...+F_(h_R), h_1>...>h_R.
- (h) u_n=nθ golden ratio => D*(N)<<log N.
- (i) sum_(k=1..F_h)1/||kθ||≍F_h log F_h. (j) sum_(k=1..K)1/(k||kθ||)≍(log K)^2. (k) Erdős–Turán yields weaker D*(N)<<(log N)^2.
5. D(N)=sup_(0<=α<=β<=1)|card{n in [1,N]:α<=u_n<=β mod 1}-(β-α)N|. (a) Show D(N)=sup_(0<=α<=1)D(N,α)-inf_(0<=α<=1)D(N,α). (b) D*(N)<=D(N)<=2D*(N). (c) For v_n=u_n+c, D(N;u)=D(N;v).
6. µ probability on T, I=[α,β] arc, 0<=β-α<=1. Show for positive integer K, |µ([α,β])-(β-α)|<=1/K+3sum_(k=1..K)(1/k)|µhat(k)|, (F.4).
[p. 410] 7. f bounded variation on T, given {u_n}: show |sum_(n=1..N)f(u_n)-int_0^1 f(x)dx|<=D*(N)Var_T(f). [note: integral lacks multiplier N in source; constant f gives counterexample to printed formula.] Riemann–Stieltjes int f(α)dD(N,α) not defined when f has jump discontinuity at any u_n.
8. (a) For k!=0, sum_(n=1..N)e(ku_n)=-2πik int_0^1 D(N,α)e(kα)dα. (b) |sum_n e(ku_n)|<=2π|k|D*(N).
- (c) Write sum_n e(ku_n)=ρe(θ), ρ=|sum_n e(ku_n)|=sum_n cos(2π(ku_n-θ)). Show sum_n e(ku_n)=2πk int_0^1 D(N,α)sin(2π(kα-θ))dα<=4|k|D*(N). [note: LHS lacks absolute value; RHS real, previous sentence defines ρ.]
- (d) Show constant 4 cannot be lowered. Suggested N even,N>=4,1<=k<N/2, ε sufficiently small: sequence k repetitions of ε, then 1/N,2/N,...,1/2-k/N,1/2+k/N,1/2+(k+1)/N,...,(N-2)/N,(N-1)/N, then k entries 1-ε. [note: count/endpoints as printed.]
9. (a) If u_n distinct from 0 and α mod 1, show D(N,α)=sum_n(s(u_n-α)-s(u_n)), where
(F.6) s(x)={x}-1/2 (x not in Z), 0 (x in Z).
[p. 411] (b) Show int_0^1 D(N,α)dα=sum_(n=1..N)(1/2-{u_n}).
- (c) α distinct mod 1 from u_n: Lemma D.1 or otherwise, D(N,α)=sum_n(1/2-{u_n})+(1/(2πi))lim_(K->inf)sum_(0<|k|<=K)(1/k)(sum_n e(-ku_n))e(kα).
- (d) Deduce int_0^1 D(N,α)^2dα=(sum_n(1/2-{u_n}))^2+(1/(2π^2))sum_(k=1..inf)k^(-2)|sum_n e(ku_n)|^2.
10. (a) Given δ, if α,α+δ distinct from u_n mod 1, show D(N,α+δ)-D(N,α)=(1/(2πi))lim_(K->inf)sum_(0<|k|<=K)(1/k)(sum_n e(-ku_n))(e(kδ)-1)e(kα).
- (b) Deduce int_0^1(D(N,α+δ)-D(N,α))^2 dα=sum_(k!=0)(sin(πδk)/(πk))^2 |sum_n e(ku_n)|^2.
- (c) Show sum_(k=1..K)|sum_n e(ku_n)|^2<=2π^2 K^2 D*(N)^2.
11. (a) sum_(|k|<K)(1-|k|/K)|sum_n e(ku_n)|^2=sum_(m,n=1..N)Δ_K(u_m-u_n)>=NK, where Δ_K(α)=sum_(|k|<K)(1-|k|/K)e(kα)=(1/K)(sin(πKα)/sin(πα))^2.
[p. 412] (b) max_(1<=k<=2N)|sum_n e(ku_n)|>=sqrt(N/2).
12. 0<u_1<=u_2<=...<=u_N=1, δ_n=u_n-n/N.
- (a) max_(0<=α<=1)D(N,α)=-N min_(1<=n<=N)δ_n.
- (b) inf_(0<=α<=1)D(N,α)=-1-max_(1<=n<=N)δ_n. [note: missing N multiplier on max δ_n in printed (b).]
- (c) int_0^1 D(N,α)^2dα=sum_(n=1..N)int_(u_(n-1))^(u_n)(n-1-Nα)^2dα, u_0=0.
- (d) Deduce sum_(n=1..N)δ_n^2=(1/N)int_0^1 D(N,α)^2dα+(1/N)int_0^1 D(N,α)dα+1/(6N).
- (e) N>1 => sum_n e(u_n)=sum_n(e(δ_n)-1)e(n/N).
- (f) |sum_n e(u_n)|<=2π sum_n|δ_n|.
13. u_n Farey fractions a/q in [0,1), (a,q)=1,q<=Q, N=N(Q)=sum_(q=1..Q)φ(q)~(3/π^2)Q^2.
- (a) By contribution [1-1/Q,1), show int_0^1 D(N,α)^2dα>=N^2/(3Q^3)≍Q.
[p. 413] (b) Ramanujan sums (§4.1): sum_(q=1..Q)sum_(a=1..q,(a,q)=1)e(ak/q)=sum_(d|k)d M(Q/d), M(x)=sum_(n<=x)µ(n).
- (c) D*(N)=o(N). (d) For all Q>=1, int_0^1 D(N,α)^2dα>=M(Q)^2/(2π^2).
- (e) If Q>=1, int_0^1 D(N,α)^2dα=1/4+(1/12)sum_(r<=Q)(prod_(p|r)(1-p^(-2)))(sum_(s<=Q/r)(1/s)M(Q/(rs)))^2.
- (f) (Franel 1924) RH equivalent to int_0^1 D(N,α)^2dα<<_ε Q^(1+ε) for every ε>0.
- (g) (Franel 1924) δ_n as in Exercise 12: RH equivalent to sum_(n=1..N)δ_n^2<<_ε Q^(-1+ε). (h) (Landau 1924) RH equivalent to sum_(n=1..N)|δ_n|<<_ε Q^(1/2+ε).
14. b integer>1, base-b representation x=0.a_1a_2..., 0<=a_n<b. Normal base b means lim_(N->inf)(1/N)card{n in [1,N]:a_(n+k)=c_k (1<=k<=K)}=1/b^K for all K>=1 and all b^K choices 0<=c_k<b.
[p. 414] (a) x normal base b iff {xb^n} uniformly distributed mod 1.
- (b) Normal base-b numbers form a set of first Baire category (countable union of nowhere dense sets).
- (c) int_0^1|sum_(n=1..N)e(xb^n)|^2 dx=N.
- (d) D*(N;u_x) discrepancy of {xb^n}_(n=1..N): int_0^1 D*(N;u_x)dx<<sqrt(N)log N.
- (e) Almost all real x normal base b (Lebesgue); contrast (b).
15. Grössencharaktere for Q(sqrt(-1)), continued from Exercise 11.3.14: #integer pairs (a,b) with a^2+b^2<=x prime and 0<=arg(a+ib)<=θ equals (2θ/π)li(x)+O(x exp(-c sqrt(log x))) uniformly 0<=θ<=2π.
[p. 414] Section boundary: Exercises F.2.1(14)-(15) above complete F.2; resume at F.3 on this PDF page. Progress line counts fully covered pages.

### [p. 414-415] F.3 Kronecker's Theorem

- For points p_q=(qr_1,...,qr_m), work modulo Z^m rather than taking fractional parts. For sequence u_n in T^m, arcs I_i=[α_i,β_i], 0<=β_i-α_i<=1, box B=X_(i=1..m)I_i: Z(N,B)=card{n in [1,N]:u_n in B}, D(N,B)=Z(N,B)-N prod_(i=1..m)(β_i-α_i).
- Uniformly distributed means D(N,B)=o(N) for every such B; D(N)=sup_(B subset T^m)|D(N,B)|.

#### [p. 415] Theorem F.5
- §F.1 argument extends except construction of multivariable trigonometric approximants.
- For each I_i choose trigonometric polynomial T_i>=χ_(I_i) with int_0^1 T_i<=β_i-α_i+ε (Theorem E.1 construction as in F.1). T_+(x)=prod_(i=1..m) T_i(x_i).
- [p. 416] χ_B<=T_+, int_(T^m)T_+<=prod_i(β_i-α_i+ε)<=vol B+((1+ε)^m-1).
- For minorant, I_i and I_i^c partition T, so their Cartesian products partition T^m into 2^m boxes B_1=B,...,B_(2^m), sum_(k=1..2^m)χ_(B_k)(x)=1. Choose T_k>=χ_(B_k), int T_k<=vol B_k+ε. Then χ_B=1-sum_(k=2..2^m)χ_(B_k)>=1-sum_(k=2..2^m)T_k=T_-, with int_(T^m) T_->=vol B-(2^m-1)ε.
- Majorants/minorants yield (b)=>(a), step approximations and (a)=>(c), (c)=>(b) as in Theorem F.1. Uniform discrepancy (d) by finite grid, as in §F.2. [note: source says prior arguments carry over without change, without separately writing the multidimensional grid proof.]

#### [p. 416] Theorem F.6
- If dependent, u_0+u_1 r_1+...+u_m r_m=0 for integers u_i not all zero. Some u_i with i>=1 nonzero; assume u_m!=0. If ||qr_i||<=ε for i<m, then ||u_m q r_m||=||sum_(i=1..m-1)u_i q r_i||<=sum_(i<m)||u_i q r_i||<=sum_(i<m)|u_i| ||q r_i||<=ε sum_(i<m)|u_i|.
- Choose ε so last <=1/|5u_m|.
- [p. 417] Box ||x_i||<=ε for i<m, ||x_m-1/(2u_m)||<=1/(5|u_m|), contains no p_q; thus not dense.
- If independent, k in Z^m nonzero implies k·r not integer. Lemma 16.4: |sum_(q=1..Q)e(k·p_q)|=|sum_(q=1..Q)e(q k·r)|<=1/(2||k·r||)=O_(k,r)(1)=o(Q); Theorem F.5.

#### [p. 417] Probability-measure formulation
- Place mass 1/N at each x_n for 1<=n<=N to define µ_N.
(F.7) µhat(k)=int_(T^m)e(-k·x)dµ(x)=(1/N)sum_(n=1..N)e(-k·x_n).
[note: printed µhat,µ rather than µhat_N,µ_N in empirical-measure identity.]
- For arbitrary sequence µ_N of probability measures, Theorem F.5 and proof give equivalence: (a) µ_N(B)->vol B for every box; (b) µhat_N(k)->0 for k in Z^m nonzero; (c) int f dµ_N->int_(T^m) f(x)dx for properly Riemann-integrable f; (d) lim_(N->inf)sup_B|µ_N(B)-vol B|=0.
- For continuous curve p(t) in T^m put µ_T(S)=(1/T)meas{t in [0,T]:p(t) in S}. Then int_(T^m)f dµ_T=(1/T)int_0^T f(p(t))dt.
- [p. 418] Curve uniformly distributed iff int_0^T e(k·p(t))dt=o(T) for every nonzero lattice point k.

#### [p. 418] Theorem F.7
- Theorems F.6,F.7 equivalent by elementary reasoning (Exercise 1); source also gives direct proof.
- If dependent, choose u in Z^m with u·r=0,u_m>0. If p≡tr (mod Z^m) then u·p=0 as printed (in T). Box B of points |x_i|<=ε for 1<=i< [note: upper bound missing in text; subsequent sum i<=m-1], |x_m-1/(2u_m)|<=1/(5u_m).
- For x in B, |u·x-1/2|<=|u_m x_m-1/2|+sum_(i=1..m-1)|u_i x_i|<=1/5+ε sum_(i<m)|u_i|. Choose ε with last term <=1/5. Then u·x>=1/10, so u·x!=0 as printed; also upper bound <=9/10 from displayed inequality. Thus box misses curve.
- If independent, k·r!=0 for nonzero k in Z^m. µhat_T(k)=(1/T)int_0^T e(-k·tr)dt=(1/T)(1-e(-k·Tr))/(2πi(k·r))->0. Probability criterion gives uniform distribution. [note: last sentence calls curve tθ rather than tr.]

#### [p. 419] Corollary F.8
- Described disk or annulus precisely set of z expressible as sum_(r=1..R)a_r e(α_r) for real α_r (geometric vector addition).
- If λ_r independent over Q, Theorem F.7 gives for any ε>0 a t with ||λ_r t-α_r||<=ε all r. Then |f(t)-z|<=Cε with C=2π sum_r|a_r|, proving density.

#### [p. 419] Corollary F.9
- First proof: Theorem F.7 supplies sufficiently large H with |(1/H)meas{t in [0,H]:tr in B}-vol B|<=ε^m for all B. Thus if vol B>ε^m there is t in [0,H] with tr in B.
- B_0=[-ε,ε]^m, vol=(2ε)^m>ε^m (small ε suffices); c+B_0 box of same size. Choose c_i=α_i-Tr_i; some t in [0,H] has ||tr_i-c_i||<=ε. Then T+t in [T,T+H] has ||(t+T)r_i-α_i||<=ε.
- [p. 420] Second proof: choose trigonometric minorant T_-<=χ_(B_0) with int_(T^m)T_->0 (construction in F.5). For any T,H,α,
int_T^(T+H)χ_(B_0)(tr-α)dt>=int_T^(T+H)T_-(tr-α)dt=sum_k That_-(k)e(-k·α)int_T^(T+H)e(t k·r)dt.
- For θ!=0, int_T^(T+H)e(tθ)dt=(e((T+H)θ)-e(Tθ))/(2πiθ)=sin(πHθ)/(πθ)<=1/(π|θ|) as printed. [note: middle equality drops unit-modulus phase; inequality concerns modulus.]
- Independence => k·r!=0 for k!=0, so integral of χ_(B_0)>=That_-(0)H-sum_(k!=0)|That_-(k)|/(π|k·r|). Finite sum independent of T,α, That_-(0)>0. Choose H large for RHS>0.

#### [p. 420-421] Theorem F.10
- Suppose some k with S_k^-(x_k)<=0. Since all differences S_i^+-S_i^->=0 and S_i^+>=0, S^-(x)<=prod_i S_i^+(x_i)-(S_k^+(x_k)-S_k^-(x_k))prod_(j!=k)S_j^+(x_j)=S_k^-(x_k)prod_(j!=k)S_j^+(x_j)<=0. In particular if x outside B some x_k outside I_k and S_k^-(x_k)<=0.
- Otherwise all S_i^-(x_i)>0, hence x in B. Induct on m to prove
(F.8) S^-(x)<=prod_(i=1..m)S_i^-(x_i).
- m=1 clear. Rewrite S^-=S_1^-(x_1)prod_(i=2..m)S_i^+(x_i)-sum_(i=2..m)(S_i^+(x_i)-S_i^-(x_i))prod_(1<=j<=m,j!=i)S_j^+(x_j).
- Replace S_1^+ by S_1^- in second term, making subtracted quantity smaller. Thus S^-<=S_1^-(x_1)(prod_(i=2..m)S_i^+(x_i)-sum_(i=2..m)(S_i^+(x_i)-S_i^-(x_i))prod_(2<=j<=m,j!=i)S_j^+(x_j))<=S_1^-(x_1)prod_(i=2..m)S_i^-(x_i) by induction. Since 0<S_i^-<=1, S^-<=1=χ_B.

#### [p. 422] F.3.1 Exercises (statements, proofs not supplied)
1. (a) Apply Theorem F.7 to m+1 numbers 1,r_1,...,r_m to obtain t with ||t-c_0||<ε, ||tr_i-c_i||<ε for 1<=i<=m. Take c_0=0, choose nearby integer q and show ||qr_i-c_i|| small; deduce Theorem F.6. (b) Given linearly independent r_1,...,r_m choose α independent of them, so 1,r_1/α,...,r_m/α independent over Q; use Theorem F.6 with t=q/α for F.7.
2. For real r_1,...,r_m and α_1,...,α_m show equivalence: (1) for every ε>0 exists integer q with ||qr_i-α_i||<ε all i; (2) for integers u_i, sum_i u_i r_i in Z implies sum_i u_i α_i in Z. Generalizes F.6 allowing dependence.
3. Same real numbers; show equivalence: (1) for every ε>0 exists real t with ||tr_i-α_i||<ε all i; (2) for integers u_i, sum_i u_i r_i=0 implies sum_i u_i α_i in Z. Generalizes F.7 allowing dependence.
4. Explain Q-linear independence of log p for primes p.
5. For f(t)=sum_(r=1..R)a_r cos(λ_r t+θ_r) with a_r,λ_r,θ_r real, A=sum_r|a_r|, show if λ_r independent over Q then (-A,A) subset range f subset [-A,A].
6. (Selberg) Alternative to F.10. [p. 423] Assume 0<=A_i(x)<=1, P_i(x)>=0 for all x, A_i(x)-P_i(x)<=0 outside I_i. Define S^-(x)=prod_(i=1..m)A_i(x_i)-sum_(i=1..m)P_i(x_i)prod_(1<=j<=m,j!=i)A_j(x_j).
- (a) S^-(x)<=1 all x.
- (b) If x_k outside I_k, show S^-(x)<=prod_i A_i(x_i)-P_k(x_k)prod_(j!=k)A_j(x_j)=(A_k(x_k)-P_k(x_k))prod_(j!=k)A_j(x_j)<=0.
- (c) Deduce minorizes χ_B for B=X_(k=1..m)I_k.

### [p. 423] F.4 Almost periodicity
(Earlier F.1 in this appendix denotes a theorem, not this definition.)
(F.9) P(x)=sum_(m=1..M)a_m e(λ_m x).
- Seek characterization of continuous functions uniformly approximable by (F.9). Mere existence of large ε almost-periods insufficient; Definition F.1 requires bounded gaps between ε almost-periods as suggested by Corollary F.9.

#### [p. 424] Theorem F.11
- Take maximal linearly independent subset τ_1,τ_1,...,τ_R of λ_m as printed. [note: τ_1 repeated in source.] Then λ=Aτ for M*R rational matrix A. Let q least common denominator of entries of A, B=qA, θ=τ/q. θ_r independent over Q; λ=Bθ integer combinations.
- Hence P(x)=T(xθ) with T(x)=sum_k c(k)e(k·x) trigonometric polynomial in R variables.
- Corollary F.9: for ε>0 some H so for every T exists t in [T,T+H] with ||tθ_r||<=ε all r.
- |P(x+t)-P(x)|=|T((x+t)θ)-T(xθ)|=|sum_k c(k)e(k·xθ)(e(k·tθ)-1)|<=2π sum_k|c(k)| ||k·tθ||<=2πε sum_k|c(k)| sum_(r=1..R)|k_r|=Cε, uniformly in x. Thus t is a Cε almost-period (using smaller ε for strict inequality), P almost periodic.

#### [p. 424] F.4.1 Exercises (statements, proofs not supplied)
1. Almost periodic f implies f uniformly bounded.
2. (Bohl 1906) If f_1,...,f_R periodic continuous, sum_r f_r almost periodic.
3. f(x)=sum_(m=1..inf)a_m e(λ_m x), sum_m|a_m|<inf, distinct real λ_m.
- [p. 425] (a) f almost-periodic.
- (b) lim_(T->inf)(1/T)int_0^T f(x)e(-λx)dx=a_m when λ=λ_m for some m, 0 otherwise.
- (c) lim_(T->inf)(1/T)int_0^T|f(x)|^2 dx=sum_(m=1..inf)|a_m|^2.
4. α(s)=sum_(n=1..inf)a_n n^(-s) Dirichlet series with absolute convergence abscissa σ_a; fix σ>σ_a, f(t)=α(σ+it). (a) Exercise 3 applies. (b) L(f)={-log n/(2π):a_n!=0}.
5. (a) If f almost periodic and |f(x)|>=δ>0 all real x, show 1/f almost periodic. (b) p_r primes in increasing order, f(t)=sum_(r=1..inf)p_r^(-it)/(r(r+1)). Show f never zero on R but 1/f not almost-periodic.

### [p. 425] F.5 Notes
- F.1 Weyl (1916); extended discussion Kuipers–Niederreiter (1974). F.3 proof in Erdős–Turán (1948) with larger constants, F.4 in Vaaler (1985, Corollary 21), Montgomery (1994,p.8).
- [p. 426] Kronecker (1884) general m*n linear forms versions are Theorems A and B in Results; equivalent just as F.6,F.7. No proofs supplied here. Classical proof Cassels (1957,pp.53-59); Siegel (1989,pp.43-63) vector groups; Gonek–Montgomery (2016b) sharp quantitative n=1.
- [p. 427] F.10 from Barton–Montgomery–Vaaler (2001,Thm.7). Selberg's construction (Exercise 6) also useful in composition of sieves.
- Bohl (1906) result Exercise 2; Bohr (1925,pp.119-121) equivalence with localized Kronecker (Corollary F.9). Bohr (1925,1932) theory and later generalizations (Besicovitch 1932).
- Almost-periodic function facts stated without proof: for every real λ, c(λ)=lim_(T->inf)(1/T)int_0^T f(x)e(-λx)dx exists. L(f)={λ:c(λ)!=0} at most countable; Parseval-type identity lim_(T->inf)(1/T)int_0^T|f(x)|^2dx=sum_(λ in L(f))|c(λ)|^2.
- For every ε>0 exists polynomial T of form (F.9) with |f(x)-T(x)|<ε all x; can choose λ_m in L(f) for all m. Sum/product of almost-periodic functions again almost-periodic.
- Ingham (1962) result: f(s)=sum_(n=0..inf)a_n exp(-λ_n s) for σ>0, sum_(n>=0)|a_n|<inf, λ_0=0, λ_n>0 for n>0, λ_n distinct; E={f(s):σ>0}, D a neighborhood in E as printed. If ϕ analytic and bounded in D, [p. 428] g(s)=ϕ(f(s))=sum_(n=0..inf)b_n exp(-µ_n s), sum_(n>=0)|b_n|<inf, µ_n linear combinations with positive integer coefficients of a finite collection of λ_n's. Hewitt–Williamson (1957), Edwards (1957) same for ϕ(z)=1/z by functional analysis.
- Uniform almost periodicity is based on uniform norm. f(y)=(ψ(exp y)-exp y)/exp(y/2) not uniformly almost-periodic, but mean-square almost-periodic if RH true.
[p. 428-429] F.6 References: bibliography excluded per protocol. [p. 430] Blank except running header.

### [p. 431] Appendix G: Bounds for Bilinear Forms; G.1 The operator norm of a matrix
(G.1) |sum_(m=1..M)sum_(n=1..N)a_mn x_n y_m|<=Δ(sum_(n=1..N)|x_n|^2)^(1/2)(sum_(m=1..M)|y_m|^2)^(1/2).
- Δ depends on coefficient matrix A, independent of x,y. A complex M*N matrix gives map C^N->C^M, x->Ax. Operator norm ||A||=max_(x!=0)||Ax||/||x||=max_(||x||=1)||Ax|| by homogeneity, ||x|| Euclidean. This is optimal Δ in (G.1).

#### [p. 432] Theorem G.1
- (a),(b),(c) equivalent respectively to ||Ax||<=Δ||x||, |(Ax,y)|<=Δ||x||||y||, ||A*y||<=Δ||y|| (conjugating arbitrary y in bilinear form harmless). A*=(conj A)^T, (Ax,y)=(x,A*y).
- (a)=>(b): |sum_m(sum_n a_mn x_n)y_m|<=(sum_m|sum_n a_mn x_n|^2)^(1/2)(sum_m|y_m|^2)^(1/2) by Cauchy; apply (a).
- [p. 433] (b)=>(a): set y_m=sum_n a_mn x_n; S=LHS(a), source prints S=sum_n a_mn x_n conj(y_m). [note: missing sum over m here, as S is sum_m|y_m|^2.] (b) with conjugate y gives S<=Δ(sum_n|x_n|^2)^(1/2)(sum_m|y_m|^2)^(1/2)=Δ(sum_n|x_n|^2)^(1/2) S^(1/2). If S=0 trivial; else square and divide by S.
- Swap m,n for (b)<=>(c); hence ||A||=||A*||.

#### [p. 433] Corollary G.2
- Identity by G.1. Choose unit vector x with ||Ax||=||A||. Then ||A||^2=||Ax||^2=(Ax,Ax)=(A*Ax,x)<=||A*A|| by G.1(b). Equality follows later from Corollary G.11.

#### [p. 433] Theorem G.3
- |sum_(m,n)a_mn x_n y_m|<=(sum_(m,n)|a_mn||x_n|^2)^(1/2)(sum_(m,n)|a_mn||y_m|^2)^(1/2) by Cauchy.
- First sum=sum_n|x_n|^2 sum_m|a_mn|<=(max_n sum_m|a_mn|)sum_n|x_n|^2. Second likewise with max_m sum_n|a_mn|. Thus Δ=(max_n sum_m|a_mn|)^(1/2)(max_m sum_n|a_mn|)^(1/2) in G.1(b). [p. 434] Conclusion by duality.

#### [p. 434] Corollary G.4
- Apply G.3 to Hermitian A*A (entry n_1,n_2 is sum_m conj(a_(mn_1))a_(mn_2)), then G.2. Row and column absolute sums coincide for corresponding indices.
- Bound useful when columns nearly orthonormal, since A*A nearly identity. Apply to transpose for analogous row bound. G.3 itself takes no account of cancellation, useful especially nonnegative entries of similar size or nearly diagonal matrices.

#### [p. 434] Theorem G.5
- Choose unit vector x with ||Ax||=||A||. By w_m properties, ||Ax||^2=sum_(m=1..M)|sum_(n=1..N)a_mn x_n|^2<=sum_(m in Z)w_m|sum_(n=1..N)a_mn x_n|^2.
- Expand and take sum over m inside: =sum_(n_1)conj(x_(n_1))sum_(n_2)x_(n_2)sum_m w_m conj(a_(mn_1))a_(mn_2)=(Bx,x), B entries b_(n_1 n_2)=sum_(m=-inf..inf)w_m conj(a_(mn_1))a_(mn_2). Convergence assumed in theorem.
- G.1(b) gives |(Bx,x)|<=||B||, so ||A||<=||B||^(1/2); G.3 on Hermitian B yields stated maximum.
- [p. 435] w_m=1 on [1,M], 0 elsewhere recovers G.4. Oscillatory, random-looking entries may make these upper bounds far above true order.

#### [p. 435] Theorem G.6
- x_n=e(nθ), orthogonality: int_0^1 sum_(m=1..M)|sum_(n=1..N)a_mn e(nθ)|^2 dθ=sum_(m,n)|a_mn|^2.
- Choose θ with integrand at least average; ||x||=N^(1/2) => ||A||>=(sum_(m,n)|a_mn|^2/N)^(1/2).
- Apply to A^T for same bound with M instead of N (||A^T||=||A|| by duality and conjugation), giving result.

#### [p. 435] G.1.1 Exercises (statements, proofs not supplied)
1. A m*n matrix, C subset C^n column space of A*, i.e. {A*y:y in C^m}. Δ optimal in G.1(a), choose y in C^m with ||y||=1,||A*y||=Δ; put x=A*y.
- (a) ||Ax||=Δ||x||. (b) Deduce max_(x in C^n,x!=0)||Ax||/||x||=max_(x in C,x!=0)||Ax||/||x||. Thus suffice vectors of form A*y when seeking norm bound. [note: for A=0 the second maximum is over empty set; nonzero case implicit.]
2. [p. 436] ||x||_p=(sum_n|x_n|^p)^(1/p) for real p>1; ||x||_inf=max_n|x_n|. Suppose 1<=p,q<=inf, conjugates 1/p+1/p'=1,1/q+1/q'=1. For M*N A show equivalence of (a) ||Ax||_p<=Δ||x||_q all x in C^N; (b) |sum_(m,n)a_mn x_n y_m|<=Δ||x||_q ||y||_(p') all x in C^N,y in C^M; (c) ||A*y||_(q')<=Δ||y||_(p') all y in C^M.
3. B,C rectangular, block-diagonal A=[[B,0],[0,C]]. Show ||A||=max(||B|,||C||) as printed. [note: first norm closing bar printed single.]
4. If |a_mn|<=b_mn all m,n, show ||A||<=||B||.
5. A M*N, positive C,D,u_1,...,u_N,v_1,...,v_M with sum_(m=1..M)|a_mn|v_m<=C u_n for 1<=n<=N and sum_(n=1..N)|a_mn|u_n<=D v_m for 1<=m<=M.
- (a) Show if ||x||=||y||=1 then |(Ax,y)|^2<=(sum_(m,n)|a_mn|v_m/u_n)(sum_(m,n)|a_mn|u_n/v_m).
- (b) Deduce ||A||<=(CD)^(1/2). [note: (a) as printed omits factors |x_n|^2 and |y_m|^2 in weighted Cauchy sums; its displayed RHS alone only gives a weaker bound with NM.]
[p. 437] 6. A M*N all a_mn=1: ||A||=(MN)^(1/2).
7. A M*N with real entries: max_(x in R^N,||x||=1)||Ax||=max_(x in C^N,||x||=1)||Ax||.
8. p,q>1, 1/p+1/p'=1,1/q+1/q'=1. A M*N matrix. Equivalent concerning positive Δ:
- (a) For any x in C^N, (sum_(m=1..M)|sum_(n=1..N)a_mn x_n|^(q'))^(1/q')<=Δ(sum_(n=1..N)|x_n|^p)^(1/p).
- (b) For any x in C^N,y in C^M, |sum_(m=1..M)sum_(n=1..N)a_mn x_n y_m|<=Δ(sum_(n=1..N)|x_n|^p)^(1/p)(sum_(m=1..M)|y_m|^q)^(1/q).
- (c) For any y in C^M, (sum_(n=1..N)|sum_(m=1..M)a_mn y_m|^(p'))^(1/p')<=Δ(sum_(m=1..M)|y_m|^q)^(1/q).

[p. 437] Section boundary: Exercises G.1.1(6)-(8) above complete G.1. Resume at G.2 on this PDF page. Progress line counts fully covered pages.

### [p. 437] G.2 Square matrices

- ρ(A)=max_n|λ_n|, ν(A)=max_(||x||=1)|sum_(m,n)a_mn x_n conj(x_m)|=max_(||x||=1)|(Ax,x)|, with eigenvalues roots of det(zI-A).

#### [p. 438] Theorem G.7
- If Ax=λx, ||x||=1, then (Ax,x)=λ, so ν(A)>=|λ| for every eigenvalue and ν(A)>=ρ(A).
- ||A||=max_(||x||=||y||=1)|(Ax,y)| by G.1(b); hence ν(A)<=||A||.
- First inequality not generally reversible: strictly upper triangular A (a_mn=0 for m>=n) can have large ν(A) though all eigenvalues zero.

#### [p. 438] Theorem G.8
- Hermitian A satisfies (Ax,y)=(x,Ay). Put u=x+y,v=x-y; then 4 Re(Ax,y)=(Au,u)-(Av,v).
- Choose unit x,y with (Ax,y)=||A|| by G.1(b) (choose phase). Thus 4||A||=(Au,u)-(Av,v)<=ν(A)(||u||^2+||v||^2). As ||u||^2=2+2 Re(x,y), ||v||^2=2-2 Re(x,y), sum=4 => ||A||<=ν(A). Reverse by G.7.
- [p. 439] General A=B+iC with B=(A+A*)/2,C=(A-A*)/(2i) Hermitian. ||A||<=||B||+||C||=ν(B)+ν(C). For any x, (Bx,x)=Re(Ax,x), (Cx,x)=Im(Ax,x), so ν(B),ν(C)<=ν(A). Hence ||A||<=2ν(A).

#### [p. 439] Similarity and unitarity
- Nonsingular S, change of coordinates x=Su gives B=S^(-1)AS. Similar matrices have same trace, determinant, characteristic polynomial and eigenvalues, hence same spectral radius; norm need not agree.
- Equivalent for square U: (i) U unitary, U*=U^(-1); (ii) columns orthonormal; (iii) rows orthonormal; (iv) ||Ux||=||x|| all x; (v) (Ux,Uy)=(x,y) all x,y. Such U maps one orthonormal basis to another, and conversely. Real analogue: orthogonal X, X^T=X^(-1).
- For A=U^(-1)BU with unitary U, ||A||=||B|| and ν(A)=ν(B); Hermitian, normal and unitary properties each invariant under unitary similarity.

#### [p. 439-440] Theorem G.9
- Induct on N, trivial N=1. Choose unit eigenvector v_1 of A for λ_1, complete to orthonormal basis v_1,...,v_N; V=[v_1 ... v_N] unitary.
- V*AV=[[λ_1,*],[0,B]], B of size N-1. By induction choose unitary W so W^(-1)BW upper triangular. X=diag(1,W), then X*V*AVX=[[λ_1,*],[0,W*BW]] upper triangular; set U=VX.
- char poly A=char poly T=prod_(n=1..N)(x-t_nn); hence diagonal entries are eigenvalues.

#### [p. 440] Corollary G.10
- Diagonal D normal; property invariant under unitary similarity.
- Conversely apply G.9 to normal A, obtain normal upper triangular T. Comparing diagonal entries of T*T and TT*: sum_(m=1..n)|t_mn|^2=sum_(m=n..N)|t_nm|^2 for 1<=n<=N. For n=1, t_1m=0 for m>1. Then n=2 gives t_2m=0 for m>2; inductively all off-diagonal entries vanish. Thus T diagonal.

#### [p. 440] Corollary G.11
- Diagonal D has ρ(D)=||D||. G.10 and invariance under unitary similarity yield ρ(A)=||A|| for normal A; G.7 implies ν(A) same.
- [p. 441] In particular Hermitian and unitary matrices normal. As in G.2, ||A||^2=ν(A*A)<=||A*A||; since A*A Hermitian, G.8 gives equality. G.11 adds ||A||^2=ρ(A*A).

#### [p. 441] G.2.1 Exercises (statements, proofs not supplied)

1. (Schur 1909) A=[a_mn] square N*N.
- (a) Show tr AA*=sum_(m,n=1..N)|a_mn|^2.
- (b) U unitary, UAU*=T=[t_mn] upper triangular: tr TT*=sum_(1<=m<=n<=N)|t_mn|^2=sum_(m,n=1..N)|a_mn|^2.
- (c) λ_1,...,λ_N eigenvalues of A: sum_n|λ_n|^2<=sum_(m,n)|a_mn|^2, equality iff A normal.
2. A M*N, λ_1,...,λ_N eigenvalues of A*A. Show λ_n>=0 and sum_n λ_n=sum_(m,n)|a_mn|^2. Use this for second proof of Theorem G.6.
3. A M*N.
- (a) Show A(A*A-zI)^(-1)A*=I+z(AA*-zI)^(-1) for any complex z for which either inverse exists. [note: at z=0 with full rank rectangular A one inverse may exist while the other does not; condition as printed.]
- (b) Nonzero eigenvalues of A*A coincide with those of AA*.

[p. 442]
4. A N*N, positive C,u_1,...,u_N such that
(G.2) sum_(n=1..N)|a_mn|u_n<=C u_m
for 1<=m<=N.
- (a) Show ρ(A)<=C. Hint: eigenvector x, choose m maximizing |x_m|/u_m.
- (b) If a_mn>0 all m,n and C chosen minimally, equality in (G.2) all m; hence ρ(A) eigenvalue and u corresponding eigenvector with positive coordinates. [note: printed condition does not explicitly say C minimized over both C and u; minimization for a fixed arbitrary u would not ensure equality in every row.]
5. A N*N normal iff its eigenvectors form an orthogonal basis for C^N.
6. U unitary iff U normal and all eigenvalues unimodular.
7. X Hermitian iff X normal and all eigenvalues real.
8. Field of values of A N*N is {(Ax,x):||x||=1}.
- (a) Unitarily similar A,B have same field of values.
- (b) For normal A, field of values is convex hull of eigenvalues.
- (c) Field of values is an interval on real line iff A Hermitian.
- (d) Field of values convex and contains eigenvalues.
- (e) For B M*N, fields of values of B*B and BB* are the same. [note: as printed; rectangular full-rank B may give additional zero eigenvalues in the larger matrix, so this assertion does not hold without a further restriction.]
9. Hermitian A with (Ax,x)>=0 for all x. Show |(Ax,y)|<=(Ax,x)(Ay,y). Hint consider (A(λx+µy),λx+µy). [note: printed inequality lacks square on modulus (or square roots on RHS); standard positive semidefinite Cauchy inequality has those.]
10. A_1,...,A_K commuting normal matrices; show some unitary U makes all U*A_k U diagonal.

[p. 443]
11. (Watkins 1980) Real square A,B similar over C, A=S^(-1)BS; write S=P+iQ, P,Q real.
- (a) PA=BP, QA=BQ.
- (b) (P+rQ)A=B(P+rQ) for all real r.
- (c) For p(z)=det(P+zQ), explain p(i)!=0.
- (d) Some real r has p(r)!=0.
- (e) Conclude nonsingular real R with A=R^(-1)BR.
12. For real symmetric A every (Ax,x) with unit x in C^N is also of that form with unit x in R^N.
13. A=[[0,2],[0,0]]: show ρ(A)=0,ν(A)=1,||A||=2. Thus constant 1/2 in lower bound of G.8 optimal.
14. (a) A=[[2,0,0],[0,0,1],[0,0,1]]: show eigenvalues of A are 0,1,2, eigenvalues of A*A are 0,2,4, A not normal, yet ρ(A)=ν(A)=||A||=2.
- (b) Converse of G.11 true for N<=2, false for N>2.
15. A normal, λ complex, x vector, e=Ax-λx. Show A has an eigenvalue in |z-λ|<=||e||/||x||. Hint singular A-λI trivial, else ρ((A-λI)^(-1))=||(A-λI)^(-1)||>=||x||/||e||.
16. (a) C N*N Hermitian with (Cx,x)>=0 all x in C^N; show B N*N exists with B*B=C.
- (b) A M*N, Δ=||A*A||^(1/2); show some B N*N satisfies A*A+B*B=Δ^2 I.
- [p. 444] (c) If condition (a) of G.1 holds for A M*N, show there exists B N*N such that sum_(m=1..M)|sum_(n=1..N)a_mn x_n|^2+sum_(m=1..N)|sum_(n=1..N)b_mn x_n|^2=Δ^2 sum_n|x_n|^2 all x in C^N.
17. (Toeplitz 1910) f in L^inf(T), fhat(k)=int_0^1 f(x)e(-kx)dx, S(x)=sum_(n=1..N)x_n e(nx), T(x)=sum_(m=1..N)y_m e(mx).
- (a) Show int_0^1 f(x)S(-x)T(-x)dx=sum_(m,n=1..N)fhat(m+n)x_n y_m.
- (b) Show int_0^1 f(x)S(-x)T(x)dx=sum_(m,n=1..N)fhat(m-n)x_n y_m. [note: with printed transform e(-kx) and S,T above, the coefficient from product is fhat(n-m); order as printed.]
- (c) Explain int_0^1|S(-x)T(-x)|dx<=(int_0^1|S(x)|^2dx)^(1/2)(int_0^1|T(x)|^2dx)^(1/2).
- (d) int_0^1|S(x)|^2dx=sum_n|x_n|^2, int_0^1|T(x)|^2dx=sum_m|y_m|^2.
- (e) Show |sum_(m,n=1..N)fhat(m+n)x_n y_m|<=||f||_L^inf (sum_n|x_n|^2)^(1/2)(sum_m|y_m|^2)^(1/2).
- (f) Same bound with fhat(m-n) in place of fhat(m+n).

[p. 445]
18. Sawtooth s defined by (F.6), period 1, s(0)=0,s(x)=x-1/2 for 0<x<1.
- (a) shat(k)=i/(2πk) for k!=0, 0 for k=0.
- (b) Show |sum_(m,n=1..N)x_n y_m/(m+n-1)|<=π(sum_(n=1..N)|x_n|^2)^(1/2)(sum_(m=1..N)|y_m|^2)^(1/2).
- (c) Infinite-sum version: |sum_(m,n>=1)x_n y_m/(m+n-1)|<=π(sum_(n>=1)|x_n|^2)^(1/2)(sum_(m>=1)|y_m|^2)^(1/2).
- (d) |sum_(1<=m,n<=N,m!=n)x_n y_m/(m-n)|<=π(sum_n|x_n|^2)^(1/2)(sum_m|y_m|^2)^(1/2).
19. Sawtooth s, 0<δ<=1/2.
- (a) Show s(1-δ+x)+s(1-δ-x)={1-2δ-2δ (δ<x<1-δ)} as printed. [note: malformed cases in source, both candidate values printed on one line; 1-2δ applies for |x|<δ mod 1 away from endpoints, -2δ for δ<x<1-δ; retain the display as printed.]
- (b) U even, period 1, properly Riemann-integrable on bounded intervals. Show int_0^1 U(x+δ)s(x)dx=(1/2-δ)int_(1-2δ)^1 U(x+δ)dx-δ int_0^(1-2δ) U(x+δ)dx.
- (c) Above equals (1/2-δ)int_(-δ)^δ U(x)dx-δ int_δ^(1-δ) U(x)dx.
- (d) Above equals (1/2-δ)int_0^1 U(x)dx-(1/2)int_δ^(1-δ) U(x)dx.
- [p. 446] (e) U(x)=|sum_(n=1..N)e(nx)|^2: int_0^1 U=N; use (16.4) to show int_δ^(1-δ)U<=(2δ)^(-1).
- (f) δ=1/(2sqrt(N)): int_0^1 U(x+δ)s(x)dx>=(1/2)N-sqrt(N).
- (g) In Exercise 17 set x_n=e(nδ), y_m=e(mδ); note S(-x)T(x)=U(x+δ) as printed. [note: the product with these coefficients does not equal modulus square of sum e(n(x+δ)); a conjugation/sign change is required, not made here.]
- (h) Show best constant of Exercise 18(d) >π-2π/sqrt(N).
20. (a) U=[e(mn/q)/sqrt(q)] q*q; show unitary.
- (b) f period q arithmetic, C=[f(m-n)] q*q circulant. Show U*CU diagonal.
- (c) fhat(k)=(1/q)sum_(h=1..q)f(h)e(-hk/q) (§4.1). Show sum_(m,n=1..q)f(m-n)x_m conj(x_n)=sum_(k=1..q)fhat(k)|sum_(n=1..q)x_n e(kn/q)|^2.
- (d) Δ=max_k|fhat(k)|. Show |sum_(m,n=1..q)f(m-n)x_m conj(x_n)|<=Δ sum_(n=1..q)|x_n|^2 for arbitrary x_n, and constant best possible. [note: missing factor q on RHS, given the normalized fhat and DFT Parseval applied to (c).]
21. A square. (a) G.9 or otherwise: eigenvalues of A^2 are squares of those of A.
- [p. 447] (b) A=[[2,1],[1,3]], B=[[1,2],[-1,4]], C=AB. Show no ordering of eigenvalues of A,B yields eigenvalues of C as pairwise products.
22. (Schur 1921) q positive integer, Schur matrix E=[e(mn/q)] q*q. P=[p_mn] with p_mn=1 if m≡n+1 (mod q), else 0. Put E_0=PEP^T.
- (a) E_0=[e((m-1)(n-1)/q)].
- (b) E_0 Vandermonde => det E=prod_(0<=j<k<q)(e(k/q)-e(j/q)).
- (c) Equals prod_(0<=j<k<q)2i e((j+k)/(2q)) sin(π(k-j)/q).
- (d) sum_(0<=j<k<q)(j+k)=sum_(0<k<q)(k(k-1)/2+k^2)=sum_(0<k<q)(3 binom(k,2)+binom(k,1)). Recall or prove sum_(0<k<K)binom(k,r)=binom(K,r+1). Deduce sum=3 binom(q,3)+binom(q,2)=q(q-1)^2/2.
- (e) Conclude
(G.3) det E=i^(q(q-1)/2)e(((q-1)/2)^2)prod_(0<=j<k<q)(2 sin(π(k-j)/q)).
- (f) e(((q-1)/2)^2)=1 for q odd,i for q even.
23. (Carlitz 1959) E as above, λ_1,...,λ_q eigenvalues.
- (a) sum_(n=1..q)λ_n=tr E=sum_(n=1..q)e(n^2/q)=G(q).
- [p. 448] Recall Corollary 9.16: G(q)=(1+i)sqrt(q),sqrt(q),0,i sqrt(q) as q≡0,1,2,3 (mod 4).
- (b) E^2=B=[b_mn], b_mn=q if m+n≡0 (mod q), else 0.
- (c) sum_n λ_n^2=tr B=q if q odd,2q if q even.
- (d) E^4=B^2=q^2 I.
- (e) |det E|=q^(q/2).
- (f) Every eigenvalue i^a sqrt(q); let m_a multiplicity, a=0,1,2,3.
- (g) m_0+m_1+m_2+m_3=q.
- (h) m_0+i m_1-m_2-i m_3=tr E/sqrt(q)=G(q)/sqrt(q), and m_0-i m_1-m_2+i m_3=conj(G(q)). [note: second equality as printed lacks division by sqrt(q).]
- (i) m_0-m_1+m_2-m_3=tr E^2/q, equals 1 if q odd,2 if q even.
- (j) Solve equations to obtain Table G.1 (Computations).
24. E as above, q odd prime; x_n=(n|q); show x eigenvector of E.

[p. 449]
25. A=[τ(χ conj(ψ))/φ(q)] φ(q)*φ(q), rows and columns indexed by characters χ,ψ mod q.
- (a) A unitary.
- (b) x with x_ψ=ψ(a) is an eigenvector with eigenvalue e(a/q) (for a reduced residue); text repeats "e(a/q) is an eigenvalue of A".
- (c) Show sum_(χ,ψ)τ(χ conj(ψ))x_χ conj(x_ψ)=sum_(a=1..q,(a,q)=1)|sum_χ χ(a)x_χ|^2 e(a/q).
- (d) |sum_(χ,ψ)τ(χ conj(ψ))x_χ conj(x_ψ)|<=φ(q)sum_χ|x_χ|^2 arbitrary complex x_χ, constant optimal.
26. Period-q arithmetic f, A=[f(mn)] φ(q)*φ(q), m,n reduced residue classes.
- (a) ||A||=Δ=max_χ |sum_(n=1..q)f(n)χ(n)|.
- (b) For arbitrary complex x_n,y_m, |sum_(m,n=1..q,(mn,q)=1)f(mn)x_n conj(y_m)|<=Δ(sum_(n=1..q,(n,q)=1)|x_n|^2)^(1/2)(sum_(m=1..q,(m,q)=1)|y_m|^2)^(1/2), constant optimal.
27. S set of N distinct characters mod q.
- (a) sum_(n=1..q)|sum_(χ in S)χ(n)|^2=Nφ(q).
- (b) sum_(n=1..q)|sum_(χ in S)χ(n)|^4<=N^3 φ(q).
- [p. 450] (c) Deduce sum_(n=1..q)|sum_(χ in S)χ(n)|>=φ(q).
- (d) If q prime,q≡1 (mod N), S consists of N characters with χ^N=χ_0, equality holds in lower bound.
28. (a) Arithmetic f, F(n)=sum_(d|n)f(d). R=[r_mn] N*N, r_mn=1 if n|m, else 0; Φ diagonal with f(1),...,f(N). A=[F((m,n))]. Show A=RΦR^T.
- (b) (Smith 1876) A=[(m,n)] N*N, det A=prod_(n=1..N)φ(n) (Smith determinant).
29. A_N least number such that |sum_(pq<=N)x_p conj(x_q)|<=A_N sum_(p<=N)|x_p|^2/p for all complex x_p, p,q prime. Show A_N≍N(log N)^(-1/2).
30. B_N least number such that |sum_(p,q<=N,pq>=N)x_p conj(x_q)/(pq)|<=B_N sum_(p<=N)|x_p|^2/p for all complex x_p, p,q prime. Show B_N=1+O(1/log N).
31. C_N least positive number such that (sum_(p<=N)x_p/sqrt(p))(sum_(p<=N)x_p sqrt(p))<=C_N sum_(p<=N)|x_p|^2 for all complex x_p (text says p and q prime). Show C_N≍N/log N. [note: product as printed lacks modulus/conjugation; comparison of a general complex number to real RHS undefined.]
[p. 451]
32. A N*N with a_mn=Λ(n/m)(m/n)^(1/2) if m|n, Λ(m/n)(n/m)^(1/2) if n|m, 0 otherwise. Show ||A||=log N+O(1). Hint x_n=n^(-1/2).
33. For f in L^2[0,1], F(x)=int_0^x f(u)du for 0<=x<=1, aim to show
(G.4) int_0^1|F(x)|^2dx<=(4/π^2)int_0^1|f(x)|^2dx.
- (a) Enough prove f>=0.
- (b) K(u,v)=min(1-u,1-v): int_0^1 F(x)^2dx=int_0^1 int_0^1 K(u,v)f(u)f(v)du dv.
- (c) AM-GM: f(u)f(v)<=(1/2)f(u)^2 cos(πv/2)/cos(πu/2)+(1/2)f(v)^2 cos(πu/2)/cos(πv/2) for 0<=u,v<1.
- (d) For 0<=v<=1, int_0^1 K(u,v)cos(πu/2)du=(4/π^2)cos(πv/2).
- (e) Deduce (G.4).
- (f) Equality for f(u)=cos(πu/2).

### [p. 451] G.3 Bessel's Inequality

#### [p. 451-452] Proof of (G.5)
- For arbitrary y_r, use orthonormality:
(G.6) 0<=||ξ-sum_(r=1..R)y_r ϕ_r||^2=||ξ||^2-2 Re sum_r conj(y_r)(ξ,ϕ_r)+||sum_r y_r ϕ_r||^2=||ξ||^2-2 Re sum_r conj(y_r)(ξ,ϕ_r)+sum_r|y_r|^2.
- Choose y_r=(ξ,ϕ_r); RHS=||ξ||^2-sum_r|(ξ,ϕ_r)|^2, proving (G.5).

#### [p. 452] Theorem G.12
- If ϕ_r orthonormal, (G.9) equality for Δ=1; (G.7) recovers (G.5).
- Text: C=[(ϕ_r,ϕ_s)] Hermitian, by G.11 best constant Δ in (G.9) is modulus of largest eigenvalue of C, i.e. Δ=ρ(C). [note: (G.9) has Δ^2, so printed assertion is inconsistent with (G.9); best squared constant is spectral radius.]
- [p. 453] (i)=>(ii): Cauchy gives |sum_r(ξ,ϕ_r)y_r|<=(sum_r|(ξ,ϕ_r)|^2)^(1/2)(sum_r|y_r|^2)^(1/2); (G.7) then (G.8).
- (ii)=>(iii): take ξ=sum_(r=1..R)y_r ϕ_r. Then
(G.10) sum_(r=1..R)sum_(s=1..R)(ϕ_r,ϕ_s)y_r conj(y_s)=||ξ||^2.
- ||ξ||^2=sum_s(ξ,ϕ_s)conj(y_s)<=Δ||ξ||(sum_s|y_s|^2)^(1/2) by (G.8). If ξ=0 trivial; else cancel ||ξ|| and square => (G.9) by (G.10).
- (iii)=>(i): for arbitrary y_r, 0<=||ξ-sum_r y_r ϕ_r||^2=||ξ||^2-2 Re sum_r conj(y_r)(ξ,ϕ_r)+||sum_r y_r ϕ_r||^2. Last term=sum_(r,s)(ϕ_r,ϕ_s)y_r conj(y_s)<=Δ^2 sum_r|y_r|^2 by (G.9).
- Hence 0<=||ξ||^2-2 Re sum_r conj(y_r)(ξ,ϕ_r)+Δ^2 sum_r|y_r|^2. Choose y_r=(ξ,ϕ_r)/Δ^2: 0<=||ξ||^2-(1/Δ^2)sum_r|(ξ,ϕ_r)|^2 => (G.7). [note: proof divides by Δ^2; statement allows Δ=0, whose degenerate case is not explicitly treated.]

#### [p. 454] Theorem G.13
- AM-GM |y_r y_s|<=(1/2)|y_r|^2+(1/2)|y_s|^2; symmetry of |(ϕ_r,ϕ_s)|.
- sum_(r,s)(ϕ_r,ϕ_s)y_r conj(y_s)<=sum_(r,s)|(ϕ_r,ϕ_s)y_r conj(y_s)|<=sum_r|y_r|^2 sum_s|(ϕ_r,ϕ_s)|<=(max_(1<=r<=R)sum_s|(ϕ_r,ϕ_s)|)sum_r|y_r|^2. Thus (G.9) holds with (G.11), then G.12.

#### [p. 454] G.3.1 Exercises (statements, proofs not supplied)
1. Derive Theorem G.12 from G.1. e_1,...,e_K orthonormal basis of W=span(ϕ_1,...,ϕ_R), ϕ_r=sum_(k=1..K)a_rk e_k.
- (a) Show sum_(r,s=1..R)(ϕ_r,ϕ_s)y_r conj(y_s)=||sum_r y_r ϕ_r||^2=sum_(k=1..K)|sum_r a_rk y_r|^2.
- (b) v_k=(ξ,e_k), ξ=ζ+sum_k v_k e_k, so ζ in W^perp. [p. 455] Show (ξ,ϕ_r)=sum_k conj(a_rk)v_k.
- (c) Deduce sum_r(ξ,ϕ_r)y_r=sum_(r=1..R,k=1..K)conj(a_rk)y_r v_k, and sum_r|(ξ,ϕ_r)|^2=sum_r|sum_k conj(a_rk)v_k|^2.
- (d) sum_k|v_k|^2<=||ξ||^2.
- (e) Use G.1 to prove G.12.
2. Derive Theorem G.1 from G.12. ξ=(x_1,...,x_N) in C^N, ϕ_r=(a_r1,...,a_rN), r=1,...,R.
- (a) Explain sum_r|(ξ,ϕ_r)|^2=sum_r|sum_(n=1..N)a_rn x_n|^2.
- (b) sum_r(ξ,ϕ_r)y_r=sum_(r=1..R,n=1..N)a_rn x_n y_r.
- (c) ||sum_r y_r ϕ_r||^2=sum_n|sum_r a_rn y_r|^2.
- (d) Use G.12 to prove G.1. [note: (a),(b) printed with a_rn not conjugated despite ϕ_r coordinates a_rn and inner product conjugate-linear in second argument; one can choose conjugate coordinates, but no change made to printed exercise.]
3. (Halász) ξ,ϕ_1,...,ϕ_R arbitrary vectors in complex inner product space V.
- [p. 456] (a) Choose |c_r|=1 so c_r(ξ,ϕ_r)=|(ξ,ϕ_r)|; show sum_r|(ξ,ϕ_r)|=(ξ,sum_r conj(c_r)ϕ_r).
- (b) RHS<=||ξ||||sum_r conj(c_r)ϕ_r||.
- (c) ||sum_r conj(c_r)ϕ_r||^2=sum_(r,s=1..R)conj(c_r)c_s(ϕ_r,ϕ_s).
- (d) Conclude sum_r|(ξ,ϕ_r)|<=(sum_(r,s=1..R)|(ϕ_r,ϕ_s)|)^(1/2)||ξ||. [note: printed LHS "|ξ,ϕ_r)|", missing opening parenthesis.]
4. (Selberg, unpublished; cf. Bombieri 1971) ξ,ϕ_1,...,ϕ_R in inner product space V.
- (a) Explain 0<=||ξ-sum_r c_r ϕ_r||^2=||ξ||^2-2 Re sum_r conj(c_r)(ξ,ϕ_r)+sum_(r,s=1..R)c_r conj(c_s)(ϕ_r,ϕ_s).
- (b) Deduce 2 Re sum_r conj(c_r)(ξ,ϕ_r)<=||ξ||^2+sum_r|c_r|^2 sum_s|(ϕ_r,ϕ_s)|.
- (c) Take c_r=(ξ,ϕ_r)(sum_(s=1..R)|(ϕ_r,ϕ_s)|)^(-1), conclude sum_r|(ξ,ϕ_r)|^2(sum_s|(ϕ_r,ϕ_s)|)^(-1)<=||ξ||^2.
- [p. 457] (d) Derive G.13.
5. For ϕ_1,...,ϕ_R and ψ_1,...,ψ_S arbitrary members of inner product space V, show sum_(r=1..R,s=1..S)|(ϕ_r,ψ_s)|^2<=(sum_(r_1,r_2=1..R)|(ϕ_(r_1),ϕ_(r_2))|^2)^(1/2)(sum_(s_1,s_2=1..S)|(ψ_(s_1),ψ_(s_2))|^2)^(1/2).

[p. 457] Section boundary: Exercises G.3.1(4d),(5) above complete G.3; resume at G.4 on this PDF page. Progress line counts fully covered pages.

### [p. 457] G.4 Hilbert's inequality

- Classical inequalities (G.12),(G.13): finite-sum proof in Exercise G.2.1.18, constant π sharp, equality only in stated zero cases. Proof of sharpness/nonattainment for infinite sums not supplied here; see classical treatment in G.5.

#### [p. 458] Theorem G.14
- Cauchy bounds LHS (G.14) by (sum_m|y_m|^2)^(1/2)(sum_m|sum_(n!=m)x_n/(λ_m-λ_n)|^2)^(1/2), so suffice (equivalent by G.1)
(G.16) sum_(m=1..N)|sum_(1<=n<=N,n!=m)x_n/(λ_m-λ_n)|^2<=(π^2/δ^2)sum_(n=1..N)|x_n|^2.
- A=[a_mn], a_mn=1/(λ_m-λ_n) for m!=n, 0 for m=n. A*=-A (skew-Hermitian), hence normal. Corollary G.11: ρ(A)=||A||, so suffice x eigenvector of A; (G.15) also equivalent to (G.14) since ν(A)=||A||.
- -iA Hermitian => its eigenvalues λ real, -iAx=λx iff Ax=iλx; assume x satisfies
(G.17) sum_(1<=n<=N,n!=m)x_n/(λ_m-λ_n)=iλ x_m
for all m.
- [p. 459] Expand LHS (G.16), interchange sums: sum_(r,s=1..N)x_r conj(x_s)sum_(1<=m<=N,m!=r,m!=s)1/((λ_m-λ_r)(λ_m-λ_s)). Diagonal r=s:
(G.18) sum_(n=1..N)|x_n|^2 sum_(1<=m<=N,m!=n)1/(λ_m-λ_n)^2.
- Off-diagonal r!=s:
(G.19) sum_(1<=r,s<=N,r!=s)x_r conj(x_s)sum_(1<=m<=N,m!=r,m!=s)1/((λ_m-λ_r)(λ_m-λ_s)).
- Partial fractions: 1/((λ_m-λ_r)(λ_m-λ_s))=(1/(λ_r-λ_s))(1/(λ_m-λ_r)-1/(λ_m-λ_s)). Hence (G.19)=sum_(r!=s)(x_r conj(x_s)/(λ_r-λ_s))(sum_(m!=r,m!=s)1/(λ_m-λ_r)-sum_(m!=r,m!=s)1/(λ_m-λ_s)).
- Insert m=s in first inner sum, m=r in second, compensating for added terms:
(G.20) (G.19)=2 sum_(1<=r,s<=N,r!=s)x_r conj(x_s)/(λ_r-λ_s)^2+sum_(1<=r,s<=N,r!=s)(x_r conj(x_s)/(λ_r-λ_s))sum_(1<=m<=M,m!=r)1/(λ_m-λ_r)-sum_(1<=r,s<=N,r!=s)(x_r conj(x_s)/(λ_r-λ_s))sum_(1<=m<=M,m!=s)1/(λ_m-λ_s)=2T_1+T_2-T_3.
[note: inner sums in displayed (G.20) have upper limit M, undefined locally; preceding and subsequent lines use N.]
- [p. 460] |x_r conj(x_s)|<=|x_r|^2/2+|x_s|^2/2, hence
(G.21) |T_1|<=sum_(r=1..N)|x_r|^2 sum_(1<=s<=N,s!=r)1/(λ_r-λ_s)^2.
- T_2=sum_r x_r(sum_(s!=r)conj(x_s)/(λ_r-λ_s))(sum_(m!=r)1/(λ_m-λ_r))=-iλ sum_r|x_r|^2 sum_(m!=r)1/(λ_m-λ_r)  by conjugate (G.17) with m=r.
- T_3=sum_s conj(x_s)(sum_(r!=s)1/(λ_r-λ_s))(sum_(m!=s)1/(λ_m-λ_s)) as printed. [note: first inner numerator printed 1 rather than x_r; application of (G.17) on next line requires x_r.] Using -(G.17) with m=s, text gives T_3=-i sum_s|x_s|^2 sum_(m!=s)1/(λ_m-λ_s). [note: λ missing in prefactor, despite preceding sentence -iλ x_s and asserted cancellation.]
- T_2=T_3 by eigenvector equation as argued. Text says (G.19) precisely T_1 [note: (G.20) gives 2T_1 when cancellation holds]. From (G.18),(G.21),(G.20), LHS (G.16)<=3 sum_(n=1..N)|x_n|^2 sum_(m!=n)1/(λ_m-λ_n)^2.
- Reorder λ_n increasingly: |λ_m-λ_n|>=δ|m-n|. Inner sum<=δ^(-2)sum_(m!=n)1/(m-n)^2<=2ζ(2)/δ^2=π^2/(3δ^2). Thus (G.16), proving (G.14).

#### [p. 461] Theorem G.15
- Weierstrass product sin(πz)=πz prod_(k=1..inf)(1-z/k)(1+z/k); logarithmic derivative π cot(πz)=1/z+sum_(k=1..inf)(1/(z-k)+1/(z+k)).
- 1/sin(πz)=(1/2)cot(πz/2)-(1/2)cot(π(z+1)/2). Hence
(G.24) π/sin(πz)=1/z+sum_(k=1..inf)(-1)^k(1/(z-k)+1/(z+k))=lim_(K->inf)sum_(k=-K..K)(-1)^k/(z-k).
- [p. 462] Apply G.14 with doubly indexed x_nr,y_ms,λ_nr, obtaining |sum_((n,r)!=(m,s))x_nr y_ms/(λ_nr-λ_ms)|<=(π/δ)(sum_(n,r)|x_nr|^2)^(1/2)(sum_(m,s)|y_ms|^2) (reverse order of λ's immaterial to modulus).
- Take x_nr=(-1)^n u_r,y_ms=(-1)^m v_s,λ_nr=n+α_r,1<=m,n<=K. Then |sum_((n,r)!=(m,s))(-1)^(n-m)u_r v_s/(n-m+α_r-α_s)|<=(Kπ/δ)(sum_r|u_r|^2)^(1/2)(sum_s|v_s|^2).
- sum_(1<=m,n<=K,m!=n)(-1)^(n-m)/(n-m)=0 by antisymmetry, so only r!=s. Set k=m-n, divide K: |sum_(r!=s)u_r v_s sum_(k=-K..K)(-1)^k(1-|k|/K)/(α_r-α_s-k)|<=(π/δ)(sum_r|u_r|^2)^(1/2)(sum_s|v_s|^2).
- As K->inf, (G.24) and Cesàro averaging show LHS tends to |π sum_(r!=s)u_r v_s/sin(π(λ_r-λ_s))| as printed. [note: λ_r-λ_s here instead of α_r-α_s.] Divide π, giving (G.22). (G.23) take v_s=conj(u_s).

#### [p. 462-463] Local spacing
(G.25) λ_1<λ_2<...<λ_N.
(G.26) δ_n=min_(m!=n)|λ_m-λ_n|.
- G.14 takes δ=min_n δ_n; G.16 uses local gaps instead, at cost factor 3/2. Whether constant π suffices instead of 3π/2 unknown in source.
- Proof of G.16 deferred until after G.17–G.19.

#### [p. 463] Lemma G.17
- For (G.29), n=r+1 contributes δ_(r+1)f(λ_(r+1)-λ_r)<=(λ_(r+1)-λ_r)f(λ_(r+1)-λ_r) since δ_(r+1)<=λ_(r+1)-λ_r and f positive.
- For n>r+1 put M_n=[λ_n-δ_n/2,λ_n+δ_n/2]. By convexity δ_n f(λ_n-λ_r)<=int_(M_n)f(x-λ_r)dx. M_n pairwise disjoint (interiors) and in [λ_(r+1),inf).
- sum_(n>r+1)δ_n f(λ_n-λ_r)<=int_(λ_(r+1))^inf f(x-λ_r)dx by positivity. Add n=r+1, shift variable to prove (G.29). [p. 464] (G.30) analogous on left.

#### [p. 464] Corollary G.18
- f(x)=x^(-2) in (G.29): sum_(r<n<=N)δ_n/(λ_n-λ_r)^2<=2/(λ_(r+1)-λ_r)<=2/δ_r. (G.30) similarly for n<r. Add for (G.31).
- f(x)=x^(-4) similarly in (G.29),(G.30) yields (G.32).

#### [p. 464] Lemma G.19
- f(x)=(x-λ_r)^(-2)(x-λ_s)^(-2)>0 away from poles. f'/f=-2/(x-λ_r)-2/(x-λ_s); derivative (f'/f)'=2/(x-λ_r)^2+2/(x-λ_s)^2.
- Since (f'/f)'=(f''f-(f')^2)/f^2, f''(x)f(x)=f'(x)^2+f(x)^2(2/(x-λ_r)^2+2/(x-λ_s)^2)>0. [p. 465] Thus f''>0 on each pole-free interval.
- M_n=[λ_n-δ_n/2,λ_n+δ_n/2]. For n!=r,s, δ_n f(λ_n)<=int_(M_n)f(x)dx by convexity. Sum:
(G.34) sum_(1<=n<=N,n!=r,n!=s)δ_n f(λ_n)<=sum_(1<=n<=N,n!=r,n!=s)int_(M_n)f(x)dx.
- λ_n+δ_n/2=λ_(n+1)-(λ_(n+1)-λ_n)+δ_n/2<=λ_(n+1)-(λ_(n+1)-λ_n)/2<=λ_(n+1)-δ_(n+1)/2. Hence intervals pairwise disjoint except possible common endpoints.
- Put Rcal=R minus (M_r union M_s). Positivity => RHS (G.34)
(G.35) <=int_(Rcal) f(x)dx.
- Partial fraction 1/((x-λ_r)(x-λ_s))=(1/(λ_r-λ_s))(1/(x-λ_r)-1/(x-λ_s)). Square, define f=f_1+f_2+f_3 with f_1=1/((λ_r-λ_s)^2(x-λ_r)^2), f_2=-2/((λ_r-λ_s)^2(x-λ_r)(x-λ_s)), f_3=1/((λ_r-λ_s)^2(x-λ_s)^2).
(G.36) int_(Rcal)f_1<=int_(M_r^c)f_1=(2/(λ_r-λ_s)^2)int_(δ_r/2)^inf x^(-2)dx=4/(δ_r(λ_r-λ_s)^2).
[p. 466]
(G.37) int_(Rcal)f_3<=4/(δ_s(λ_r-λ_s)^2).
- f_2=(-2/(λ_r-λ_s)^3)(1/(x-λ_r)-1/(x-λ_s))=f_21+f_22, with f_21=-2/((λ_r-λ_s)^3(x-λ_r)), f_22=2/((λ_r-λ_s)^3(x-λ_s)).
- Let I(X)=[-X,X].
(G.38) int_(Rcal)f_2=lim_(X->inf)int_(Rcal intersect I(X)) f_2=lim_(X->inf)int_(Rcal intersect I(X))f_21+lim_(X->inf)int_(Rcal intersect I(X))f_22.
- X large: int_(Rcal intersect I(X))f_21=int_(M_r^c intersect I(X))f_21-int_(M_s)f_21<int_(M_r intersect I(X))f_21 as printed, since f_21>0 on M_s. [note: last M_r printed without complement, inconsistent with prior integral and poles; subsequent computation is on M_r^c.]
- Integral over M_r^c intersect I(X) equals -2/(λ_r-λ_s)^3 times int_(λ_r+δ_r/2)^X dx/(x-λ_r)+int_(-X)^(λ_r-δ_r/2)dx/(x-λ_r) (both integrals within multiplier); their sum=log((X-λ_r)/(X+λ_r))->0. Thus first limit in (G.38) negative as stated.
- Similarly int_(Rcal intersect I(X))f_22=int_(M_s^c intersect I(X))f_22-int_(M_r)f_22<int_(M_s^c intersect I(X))f_22 since f_22>0 on M_r. Remaining integral equals 2/(λ_r-λ_s)^3 times sum of integrals int_(λ_s+δ_s/2)^X dx/(x-λ_s)+int_(-X)^(λ_s-δ_s/2)dx/(x-λ_s)=log((X-λ_s)/(X+λ_s))->0.
- Hence second limit negative, int_(Rcal)f_2<0. [p. 467] Combine (G.34)–(G.38) for (G.33).

#### [p. 467] Theorem G.16 (proof)
- Put u_n=x_n/sqrt(δ_n),v_m=y_m/sqrt(δ_m). Need |sum_(m!=n)sqrt(δ_m δ_n)u_n v_m/(λ_m-λ_n)|<=(3π/2)(sum_n|u_n|^2)^(1/2)(sum_m|v_m|^2) for arbitrary u,v.
- Cauchy as G.14: enough
(G.39) sum_(m=1..N)|sum_(1<=n<=N,n!=m)sqrt(δ_m δ_n)u_n/(λ_m-λ_n)|^2<=(9π^2/4)sum_(n=1..N)|u_n|^2.
- A=[a_mn], a_mn=sqrt(δ_m δ_n)/(λ_m-λ_n) for m!=n, else 0. A*=-A, normal, ρ(A)=||A|| by G.11; -iA Hermitian. May take u eigenvector, eigenvalue iλ with λ real:
(G.40) sum_(1<=n<=N,n!=m)sqrt(δ_m δ_n)u_n/(λ_m-λ_n)=iλu_m for all m.
- Normalize:
(G.41) sum_(n=1..N)|u_n|^2=1.
- [p. 468] Expand LHS (G.39)=sum_(r,s=1..N)sqrt(δ_r δ_s)u_r conj(u_s)sum_(1<=m<=N,m!=r,m!=s)δ_m/((λ_m-λ_r)(λ_m-λ_s)). Diagonal:
(G.42) sum_(r=1..N)δ_r|u_r|^2 sum_(1<=m<=N,m!=r)δ_m/(λ_m-λ_r)^2.
- Off-diagonal:
(G.43) sum_(1<=r,s<=N,r!=s)sqrt(δ_r δ_s)u_r conj(u_s)sum_(1<=m<=N,m!=r,m!=s)δ_m/((λ_m-λ_r)(λ_m-λ_s)).
- For r!=s use δ_m/((λ_m-λ_r)(λ_m-λ_s))=(1/(λ_r-λ_s))(δ_m/(λ_m-λ_r)-δ_m/(λ_m-λ_s)). Thus (G.43)=sum_(r!=s)(sqrt(δ_r δ_s)u_r conj(u_s)/(λ_r-λ_s))(sum_(m!=r,m!=s)δ_m/(λ_m-λ_r)-sum_(m!=r,m!=s)δ_m/(λ_m-λ_s)).
- Insert m=s in first inner sum, m=r in second, compensate:
(G.44) (G.43)=sum_(1<=r,s<=N,r!=s)(sqrt(δ_r δ_s)(δ_r+δ_s)/(λ_r-λ_s)^2)u_r conj(u_s)+sum_(1<=r,s<=N,r!=s)(sqrt(δ_r δ_s)/(λ_r-λ_s))u_r conj(u_s)sum_(1<=m<=N,m!=r)δ_m/(λ_m-λ_r)-sum_(1<=r,s<=N,r!=s)(sqrt(δ_r δ_s)/(λ_r-λ_s))u_r conj(u_s)sum_(1<=m<=N,m!=s)δ_m/(λ_m-λ_s)=T_1+T_2-T_3.
- [p. 469] Conjugate (G.40) with m=r: sum_(s!=r)sqrt(δ_r δ_s)conj(u_s)/(λ_r-λ_s)=-iλ conj(u_r). Thus T_2=-iλ sum_(r=1..N)|u_r|^2 sum_(m!=r)δ_m/(λ_m-λ_r).
- Negate (G.40) with m=s: sum_(r!=s)sqrt(δ_r δ_s)u_r/(λ_r-λ_s)=-iλu_s. Thus T_3=-iλ sum_(s=1..N)|u_s|^2 sum_(m!=s)δ_m/(λ_m-λ_s). Consequently T_2=T_3 and cancel in (G.44) (source refers to (G.40)).
- |T_1|<=U=sum_(r!=s)sqrt(δ_r δ_s)(δ_r+δ_s)|u_r u_s|/(λ_r-λ_s)^2=2 sum_r |u_r|sum_(s!=r)sqrt(δ_r δ_s)δ_s |u_s|/(λ_r-λ_s)^2 by symmetry.
- Cauchy: (U/2)^2<=(sum_r|u_r|^2)(sum_r δ_r |sum_(s!=r)δ_s^(3/2)|u_s|/(λ_r-λ_s)^2|^2).
- [p. 470] First factor 1 by (G.41); expand second: sum_(s,t=1..N)δ_s^(3/2)δ_t^(3/2)|u_s u_t| sum_(1<=r<=N,r!=s,r!=t)δ_r/((λ_r-λ_s)^2(λ_r-λ_t)^2).
- Separate diagonal s=t: sum_s δ_s^3|u_s|^2 sum_(1<=r<=N,r!=s)δ_r/(δ_r-δ_s)^4 as printed. [note: denominator δ_r-δ_s in source, whereas preceding expression and use of (G.32) require λ_r-λ_s.]
- Off-diagonal: sum_(s!=t)δ_s^(3/2)δ_t^(3/2)|u_s u_t| sum_(r!=s,r!=t)δ_r/((λ_r-λ_s)^2(λ_r-λ_t)^2).
- Diagonal <=8/3 by (G.32),(G.41) as argued. Off-diagonal <=4U by (G.33) and definition of U. Therefore (U/2)^2<=8/3+4U, so |T_1|<=U<=8+4sqrt(14/3)<16.641.
- (G.42)<=4 by (G.31),(G.41). Combined with (G.43),(G.44), LHS (G.39)<=20.641. RHS (G.39)=9π^2/4>=22.206. Thus (G.39) and Theorem G.16.

#### [p. 471] Theorem G.20
- As for G.15, use doubly indexed λ_nr=n+r for 1<=n<=K,1<=r<=R as printed. [note: source omits α in n+α_r, so printed sequence may contain repetitions; spacing assertion below concerns n+α_r as in G.15.]
- |λ_nr-λ_ms|>=δ_r if (m,s)!=(n,r) as stated; repeat proof of G.15 using G.16 instead of G.14. Local gaps bounded below by δ_r, and sums over n,m contribute factors K before division by K; (G.24) supplies limiting cosecant. This gives (G.45).

#### [p. 471] G.4.1 Exercise (statement, proof not supplied)
1. Write cos(πα)=(exp(iπα)+exp(-iπα))/2, apply G.15 twice to show |sum_(1<=r,s<=R,r!=s)u_r v_s cot(π(α_r-α_s))|<=(1/δ)(sum_(r=1..R)|u_r|^2)^(1/2)(sum_(s=1..R)|v_s|^2) for arbitrary real or complex u_r,v_s (spacing as G.15).

### [p. 471] G.5 Notes
- G.1: Hellinger–Toeplitz (1910) duality and convergence for infinite matrices; F. Riesz (1913) case q=p' of Exercise G.1.1.8, M. Riesz (1927) general case.
- G.2: G.9 is Satz I of Schur (1909); bound Exercise 17(f) is best possible with essential supremum of |f|, i.e. supremum of V such that {x:|f(x)|>=V} positive measure; adapt Exercise 19 replacing s(x) by arbitrary measurable f. Schur (1921) established |G(q)|=sqrt(q) for odd q, computed det E,E^2,E^4, deduced multiplicities and G(q) values. [p. 472] Morton (1980) constructed q linearly independent eigenvectors of Schur matrix; Balatoni (1969) bounds extreme eigenvalues of Smith-determinant matrix.
- G.3: Boas, Bellman, Rényi, Heilbronn generalizations of Bessel for nearly orthonormal vectors; Heilbronn bound weaker than Halász Exercise G.3.1(3); G.1/G.12 equivalence in exercises. Historical developments omitted.
- G.4: Hilbert originally constant 2π in (G.13); Schur (1911) optimal π. Selberg communicated original G.14,G.16 proofs; trigonometric variants via (G.24). Preissmann (1984) improves 3π/2 in (G.27) to 4π/3. Selberg reported 3.2, proof no longer available.
- [p. 473] Selberg (1991, pp.220–225) different G.14 proof; G.15 follows original unpublished argument. Let C_0 best possible constant replacing 3π/2 in (G.27). Selberg approach requires
(G.46) sum_(r=1..N)|u_r|sum_(1<=s<=N,s!=r)(sqrt(δ_r δ_s)(δ_r+δ_s)/(λ_r-λ_s)^2)|u_s|<=C_1 sum_(r=1..N)|u_r|^2.
- Source calls this form Hermitian and positive. [note: the displayed sum has nonnegative coefficients and absolute values; the associated unrestricted quadratic form need not be positive semidefinite.] This approach gives C_0<=sqrt(π^2/3+C_1); C_1=2π^2/3 would yield C_0=π. Yangjit (2023): best C_1>=0.70094π^2. If Selberg's 3.2 followed from estimating C_1, nearly optimal for that approach, which would never give C_0<=3.19 as stated.
- Montgomery–Vaaler (1998) more general weighted form: λ_n as before, β_n>=0 all n, then
(G.47) |sum_(1<=m,n<=N,m!=n)z_m conj(z_n)/(β_m+β_n+i(γ_m-γ_n))|<=84 sum_(n=1..N)|z_n|^2/δ_n.
[note: preceding text refers to λ_n, but denominator contains γ_n without local definition; formula retained.]
[p. 473-475] G.6 References: bibliography excluded per protocol. [p. 476] Blank except running header.

### [p. 477] Appendix H: Linear Programming; H.1 Fundamental theory

#### [p. 477] Theorem H.1
- Choose u_0 in C minimizing distance to b. Minimum attained by closedness and restricting to sufficiently large compact subset. Set n=u_0-b!=0,c=u_0·n.
- b·n=(u_0-n)·n=c-|n|^2<c.
- For arbitrary u in C, (1-t)u_0+tu in C for 0<=t<=1. Source writes |(1-t)u_0+tu-b|^2=|u+t(u-u_0)|^2=|n|^2+2t(u-u_0)·n+|u-u_0|^2 t^2. [note: middle expression uses u rather than n; final expansion corresponds to n+t(u-u_0).]
- If (u-u_0)·n<0, for small positive t the squared distance <|n|^2, contradicting choice of u_0. Thus (u-u_0)·n>=0, i.e. u·n>=c. Together b·n<c, yields translated separating hyperplane as proved (statement compares with 0; see Results).

#### [p. 477] Corollary H.2
- For each b outside C, H.1 as proved gives supporting translated half-space containing C and excluding b. Intersection gives C (immediate corollary; no separate proof supplied).

#### [p. 478] Theorem H.3
- Write coordinate order a>=b iff a_i>=b_i for all i.
- Mutual exclusion: if both (i),(ii), 0>y^T b=y^T Ax=(A^T y)^T x>=0.
- C={Ax:x>=0}, closed convex cone generated by finite set of columns of A (closedness asserted without proof).
- H.1 as proved: if b in C, (i); otherwise n,c with n·b<c<=n·u for all u in C. 0 in C => c<=0. If some u in C had n·u<0, αu in C for every α>=0, contradiction to lower bound c. Text concludes c=0. [note: proves n·u>=0; can choose separating level 0 since n·b<0, but arbitrary original c need not equal 0.]
- y=n gives b·y<0. y^T Ax>=0 for every x>=0 iff y^T A>=0 coordinatewise; hence (ii).

#### [p. 478] Theorem H.4
- If both alternatives, 0>y^T b>=y^T Ax=(y^T A)x>=0, contradiction.
- Apply H.3 with n replaced by n+m, A by [A|I], x by column [x;w] where w in R^m.
- Case (i): [A|I][x;w]=b, x,w>=0 => Ax+w=b => Ax<=b, x>=0.
- [p. 479] Case (ii): b·y<0, y^T[A|I]>=0 => A^T y>=0,y>=0. Thus alternatives.

#### [p. 479] Theorem H.5
- Let L left and R right optimal bounds in (H.1) if respective feasible sets nonempty. Values c·x on connected X form interval I_L, b·y on connected Y form I_R.
- For x in X,y in Y, c<=A^T y,x>=0 => c·x=c^T x<=y^T Ax; Ax<=b,y>=0 => y^T Ax<=y^T b=b·y. Thus I_L entirely to left of I_R, L<=R if both nonempty; I_L bounded above, I_R bounded below in that case.
- Suppose X nonempty and µ>L. No x>=0 satisfies [A;-c^T]x<=[b;-µ] (else feasible x with c·x>=µ).
- [p. 480] H.4 excludes (i), supplies [z;q] in R^(m+1) with [b^T|-µ][z;q]<0, [A^T|-c][z;q]>=0, z>=0,q>=0. Thus b·z<µq,A^T z>=qc.
- If q=0, b·z<0,A^T z>=0,z>=0; H.4 then excludes feasibility of X, contrary to hypothesis. Thus q>0. Take y=z/q, y in Y,b·y<µ.
- Source says if µ can be chosen larger than all members of I_R then Y nonempty and µ>R. [note: argument assumed µ>L, hence larger than all members of I_L, not I_R; conclusion follows from that assumption.] Thus X nonempty => L=+inf iff Y empty. If both feasible, no µ with L<µ<R, so L=R.
- Swap m,n, b->-c,c->-b,A->-A^T, exchanging X,Y, L->-R,R->-L. Deduce remaining unboundedness assertion. [note: proof shows equality of finite supremum and infimum; attainment (max/min) as stated requires closedness of the projected polyhedral intervals, not separately proved in text. Also objective labels b·x,c·y in statement differ from proof, see Results.]

#### [p. 480] H.1.1 Exercises (statements, proofs not supplied)
1. C closed convex in R^m,b not in C,u_0 in C closest to b as in H.1. Show u_0 unique.
2. C convex in R^m,b not in C. Show hyperplane H={u in R^m:n·u=c} separates b from C in sense n·b<=0,n·u>=0 for all u in C. [note: compares with 0 as in H.1, and no explicit nonzero normal condition; translated separation generally involves c, and weak separation for nonclosed C.]
3. Derive H.3 from H.4 with m->2m, A,b,y respectively replaced by columns [A;-A],[b;-b],[y_1;-y_2]. [note: H.4 requires nonnegative certificate components, so printed negative sign on second block of y requires care.]

### [p. 481] H.2 The application to sieves
- Acal sequence a(k)>=0,Pcal finite prime set,P=prod_(p in Pcal)p; for δ|P set S_δ=sum_(k,(k,P)=δ)a(k). For d|P, X_d=sum_k a(kd)=sum_(δ,d|δ|P) S_δ.
- n=2^ω(P) possible divisors δ; S_δ play primal coordinate role. Suppose
(H.2) |X_d-ρ(d)X|<=R_d for d|P,
where ρ multiplicative on divisors P and 0<=ρ(p)<=1 for all p|P. This gives m=2n inequalities X_d<=ρ(d)X+R_d, -X_d<=-ρ(d)X+R_d.
- A m*n partitioned [A^+;A^-] with A^+_(dδ)=1 if d|δ,0 else; A^-_(dδ)=-1 if d|δ,0 else.
- S column of S_δ; b column [b^+;b^-], b_d^+=ρ(d)X+R_d,b_d^-=-ρ(d)X+R_d. Feasible Xcal={S:S>=0,AS<=b}.
- [p. 482] Upper bound: c_δ=1 if δ=1,0 if δ>1. c·S=S_1. Dual λ partition [λ_d^+;λ_d^-]>=0; these parts building blocks, not upper/lower sifting functions themselves.
- Ycal defined by λA>=c (row-vector convention), equivalently sum_(d|δ)λ_d^+-sum_(d|δ)λ_d^->=c_δ=1 if δ=1,0 if δ>1. For λ in Ycal and S in Xcal, H.5 gives S_1<=b·λ=X sum_(d|P)(λ_d^+-λ_d^-)ρ(d)+sum_(d|P)(λ_d^++λ_d^-)R_d.
- Signed λ_d=λ_d^+-λ_d^- fixed: minimize λ_d^++λ_d^- over nonnegative parts by λ_d^+=λ_d,λ_d^-=0 for λ_d>=0; λ_d^+=0,λ_d^-=-λ_d for λ_d<=0. Thus
(H.3) S_1<=X sum_(d|P)λ_d ρ(d)+sum_(d|P)|λ_d|R_d,
where sum_(d|δ)λ_d>=1 if δ=1, >=0 if δ>1.
- By H.5, minimum RHS (H.3) over admissible weights equals maximum S_1 over Xcal if both feasible sets nonempty.
- Ycal nonempty via λ_1=1,λ_d=0 for d>1. For Xcal take S_δ=ρ(δ)prod_(p|P/δ)(1-ρ(p))X. [p. 483] This gives X_d=ρ(d)X for all d|P by multiplicativity (nonnegative nominal X implicit). Thus any upper bound from (H.2) >=X prod_(p|P)(1-ρ(p)), any lower <=that value.
- Lower bound: same A,b,Xcal, but c_1=-1,c_δ=0 if δ>1. Ycal consists of λ=[λ_d^+;λ_d^-]>=0 with A^T λ>=c. Thus sum_(d|δ)λ_d^+-sum_(d|δ)λ_d^->=-1 if δ=1,>=0 if δ>1 (δ|P).
- Define signed λ_d=λ_d^--λ_d^+ => sum_(d|δ)λ_d<=1 if δ=1,<=0 if δ>1,δ|P. Then -S_1<=b·λ=X sum_(d|P)(λ_d^+-λ_d^-)ρ(d)+sum_(d|P)(λ_d^++λ_d^-)R_d=-X sum_(d|P)λ_dρ(d)+sum_(d|P)(λ_d^++λ_d^-)R_d.
- For λ_d>=0 choose λ_d^-=λ_d,λ_d^+=0, for λ_d<0 choose λ_d^+=-λ_d,λ_d^-=0. Minimizes sum of parts. Hence X sum_(d|P)λ_dρ(d)-sum_(d|P)|λ_d|R_d<=S_1.
- H.5: maximum lower bound over admissible λ equals minimum S_1 over feasible S. Xcal nonempty as above; Ycal nonempty since zero weights feasible. [p. 484] Zero may be optimal lower bound, e.g. Acal={2,3,4},Pcal={2,3}.
- Variables grow exponentially in number of primes. Practical bounds on X_d only for d<=z; set R_d=inf for d>z, forcing weight support [1,z] (finite objective implicit).

#### [p. 484] H.2.1 Exercise (USA Mathematical Olympiad 2011 Problem 6; statements, proofs not supplied)
1. Acal set of 225 integers, subsets A_1,...,A_11 each cardinality 45, pairwise intersections card(A_i intersect A_j)=9 for 1<=i<j<=11. Let D=union_(i=1..11)A_i, R=Acal minus D. Show card D>=165, best possible.
- (a) Equivalent card R<=60. For a in Acal define w(a)=1+λ_1 sum_(1<=i<=11,a in A_i)1+λ_2 sum_(1<=i<j<=11,a in A_i intersect A_j)1.
- (b) If w(a)>=0 all a in Acal and w(a)>=1 all a in R, then card R<=sum_(a in Acal)w(a).
- (c) Show sum_(a in Acal)w(a)=225+495(λ_1+λ_2).
- (d) m=m(a)=#i with a in A_i. Show w(a)=1+binom(m,1)λ_1+binom(m,2)λ_2=f(m).
- [p. 485] (e) Choose λ_1,λ_2 with f(3)=f'(3)=0. Show λ_1+λ_2=-1/3 and f(m)=(m-3)^2/9, so f(0)=1,f(m)>=0 all m, equality only m=3.
- (f) Conclude card R<=60, card D>=165.
- (g) Equality requires m(a)=3 all a in D. Since binom(11,3)=165, choose 165 distinct integers, assign one to A_i intersect A_j intersect A_k for every triple 1<=i<j<k<=11, no other members of A_i. Show card D=165, card A_i=45 all i and card A_i intersect A_j=9 all i<j.

### [p. 485] H.3 Notes
- H.1 separation theorem extends to many other spaces, local convexity important. Fourier (1826) elimination by projecting polyhedron to space of one fewer dimension (Fourier–Motzkin elimination); Farkas (1902), de la Vallée Poussin (1911) minimax iteration, Dantzig simplex method (1947), duality conjectured by von Neumann and independently found by Gale–Kuhn–Tucker. [p. 486] Simplex method often little more than linear running time in applications, artificial cases much slower (Zadeh 1970). Shor (1970) ellipsoidal algorithm, Khachiyan (1979) polynomial-time linear programming, not as fast in practice; Karmarkar (1984) combines projection and scaling, fast in practice as reported. No specific benchmark or runtime supplied.
- H.2: Merlin (1911,1915) first modification of Möbius function for sifting functions as now understood, inspiration for Brun; Buchstab iterative improvement. Selberg (1971): sifting functions yield optimal bounds as supporting planes of convex body. Authors use linear programming for numerical exploration.
- Olympiad exercise: 45=225/5,9=225/5^2 not essential to argument. Replacing 225 by N>165, equality construction yields card D=165,card R=N-165 as stated. Source reports exactly two contestants solved problem.
[p. 487] H.4 References: bibliography excluded per protocol. [p. 488] Blank page. [pp. 489-492] Name index: excluded (navigation, no new mathematical arguments). [pp. 493-494] Subject index: excluded (navigation, no new mathematical arguments).

[p. 494] End of source PDF; all remaining mathematical sections and exercises digested, bibliography and indexes excluded as indicated. Progress complete; provenance status draft, independent check pending.

## Computations

[p. 14] Figure 16.1: parametric Fresnel curve, -7<=t<=7, z(t)=int_0^t exp(iu^2)du; [omitted: graphical rendering, p. 14].
[p. 18] Figure 16.2(a): partial sums of sum_(n=1..800)e(n^2/1600). f'(0)=0, f'(800)=1, f' increasing; ||f'(x)||>=1/50 for 16<=x<=784, hence |sum_(n=16..784)e(n^2/1600)|<=100/π<31.831 (Corollary 16.6). Add trivial bounds 15+16 for endpoints: full modulus <62.831. Exact sum=20+20i (Corollary 9.16). Figure 16.2(b): sum_(n=1..300)e((n/3)^(3/2))=25.56+25.81i. [omitted: graphical rendering of partial sums, p. 18.] No runtime or computation algorithm reported for the figures.

[p. 54] Table 16.1: exponent pairs from (0,1), operation words applied right-to-left. Left/right columns as printed:
| Pair | Operation | Pair | Operation |
|---|---|---|---|
| (0,1) | — | (1/2,1/2) | B |
| (1/6,2/3) | AB | (1/6,2/3) | BAB |
| (1/14,11/14) | A^2B | (2/7,4/7) | BA^2B |
| (1/9,13/18) | ABA^2B | (2/9,11/18) | BABA^2B |
| (1/20,33/40) | A^2BA^2B | (13/40,11/20) | BA^2BA^2B |
| (1/30,13/15) | A^3B | (11/30,8/15) | BA^3B |
| (11/82,57/82) | ABA^3B | (8/41,26/41) | BABA^3B |
| (11/186,25/31) | A^2BA^3B | (19/62,52/93) | BA^2BA^3B |
| (4/49,75/98) | ABABA^3B | (13/49,57/98) | BABABA^3B |
| (1/62,57/62) | A^4B | (13/31,16/31) | BA^4B |

- Convex hull of listed pairs plus (1/2,1) consists of exponent pairs. Rows 2,3 interior; ABA^4B, BABA^4B also interior. Best listed for minimum k+l: (11/82,57/82) and (8/41,26/41).
- [p. 55] Figure 16.3: polygonal path determined by 386 exponent pairs. [omitted: plotted polygonal path, p. 55.] No runtime reported.

[p. 82] Exercise 17.2.1(6h): Re g(1/5)=π^2/(10 log((1+sqrt(5))/2))=2.05098958.... (6j): Re g(1/10)=0. [p. 83] Figure 17.1 graph of Re g(x) from (17.35) for 0<=x<=1; no truncation order, numerical algorithm or runtime reported. [omitted: plotted graph, p. 83.] [note: g's printed series lacks 1/n, see Exercise 17.2.1(6d).]

[p. 101-102] Lemma 17.5: α=1-log 3/log 4=0.20752; exact extrema of polynomial p(u), p(1/3)=128/729=0.1756 and p(3/4)=-27/64=-0.4219 (see proof). [p. 104] Lemma 17.7: β=0.057111674.... [p. 108] Numerical exponent savings β/(10-8β)=0.00598...>1/200, αβ/(3-3β)=0.0038104>1/263. [p. 119] Figure 17.1 (p. 83): rigorous computation of Re g(x) at 10,023 points followed by linear interpolation. Source gives no runtime or further algorithmic detail.

[p. 164] Table 18.1: Stirling numbers of second kind {n;k}, rows n=0,...,10; entries ordered k=0,...,n (remaining columns blank):
| n | {n;0},...,{n;n} |
|---|---|
| 0 | 1 |
| 1 | 0, 1 |
| 2 | 0, 1, 1 |
| 3 | 0, 1, 3, 1 |
| 4 | 0, 1, 7, 6, 1 |
| 5 | 0, 1, 15, 20, 10, 1 |
| 6 | 0, 1, 31, 90, 65, 15, 1 |
| 7 | 0, 1, 63, 301, 350, 140, 21, 1 |
| 8 | 0, 1, 127, 966, 1701, 1050, 266, 28, 1 |
| 9 | 0, 1, 255, 3025, 7770, 6951, 2646, 642, 36, 1 |
| 10 | 0, 1, 511, 9330, 34105, 42525, 22827, 7140, 930, 45, 1 |
- Computable by recurrence (18.49) and boundary conditions; no implementation or runtime reported. No numerical experiment for prime k-tuples or the large sieve in these sections.

[p. 183] Numerical threshold 4 sqrt(e)=6.59... in Theorem 19.11 remarks. [p. 192] Examples: primes with full decimal period of reciprocal 7,17,19,23,29,47,...; prime pairs (13,3),(29,7),(53,13),(149,37) with p=4q+1. [p. 193] Erdős conjectural exhaustive list 7,15,21,45,75,105, not reported as exhaustive computation. No algorithm, computation range beyond examples, or runtime reported in §§19.2–19.5.

[p. 223] Upper bound for twin-prime count improves previous coefficient by factor 2; no numerical sieve experiment or runtime reported. [p. 224-230] Analytic choices A=3 in Theorem 20.5, Q~N^(1/2)(log N)^(-10) and H~c log N, c>1/2 in Theorem 20.11; these are proof parameters, not numerical experiments. [p. 238] Selberg weight choice z=x^(1/4)(log x)^(-9) in Exercise 20.3.1(8t). No computation, search range or runtime reported in §§20.1–20.3.

[p. 246] Numerical prime-gap bounds recorded in Notes: Rankin (1950) 0.5860...; Bombieri–Davenport (1966) (2+sqrt(3))/8=0.466506...; Pil'tai (1972) 0.4571...; Huxley (1973,1977) 0.4463...,0.4425...; Maier (1988) 0.2484.... Source describes analytic methods, not numerical experiments. [p. 264] Exercise 21.1.1(3) uses explicit J,H giving 0.466506.... No computational algorithm, range or runtime reported in §§20.4–21.1.

[p. 273-275] Explicit inequalities for Υ(β)<1 for 7/4<=β<=3, including 16exp(2)/165 and 16exp(2)/121; these are analytic estimates, not numerical experiments. [p. 281-285] Optimal β=2 and normalization 3f_+(3)=2exp(C_0), analytic explicit formulas (21.64)-(21.71); no computational algorithm, runtime, or search range reported in §§21.2–21.4.

[p. 300] Chen proof: double integral in M_1-M_2 reduces to int_0^1 (log(1+t)/(2+t))log((2-t)(t+3)/4)dt<=0.029772694. Source's numerical lower coefficient in (21.83) is 1.3267489. [p. 304] Triple-product integral 2 int_(1/10)^(1/3) log(2-3w)/(w(1-w))dw<=0.98199041. Combined coefficients give the stated 1/3 lower bound. No numerical quadrature method, precision certificate, or runtime reported.
[p. 312,319] Analytical optimization α=e/2, 2-e log 2/2=1.057915..., final exponent λ=3/2-e log 2/4=1.028957.... No computational experiment reported.

[p. 327] log 3/log 4=0.7924... in selection of Richert weights; analytic inequality, no numerical search reported. [p. 330] Source reports Wu's printed 101/232 and least almost-prime exponents 1.8345, 1.845; no implementation, range or runtime supplied. [p. 333-352] No computations reported for GPY/Maynard proof; optimization over functions remains open in §22.1.

[p. 359-360] Explicit polynomial test in Exercise 22.3.1(3): k=5, rational ratio 1417255/708216; θ=1 implies gap<=12. [p. 361] Maynard numerical variational computation: symmetric basis (1-α_k)^b_i β_k^c_i with all nonnegative exponent choices b_i+2c_i<=11, k=105,d=42. Compute generalized eigenvalue of positive definite matrices M,N for quotient a^T M a/(a^T N a); source identifies M N^(-1) largest eigenvalue 4.0020697.... Combined with known admissible 105-tuple diameter 600 (T. Engelsma) and Theorem 22.1, gives (22.31). No algorithm details for assembling matrices, precision guarantee, or runtime reported beyond Exercise 22.3.1(2) integral formula and eigenvalue value. Polymath combination gives gap bound 246 (22.33); further computations not detailed in source.
[p. 369] Figure E.1: B(x), -3<=x<=3. [p. 371] Figure E.2: S_± and χ_I, I=[-1,1], δ=5. [p. 374] Figure E.3(a): χ_I and T_± for I=[1/3,2/3], K=11; (b) I=[3/8,5/8], K=5. [p. 376] Figure E.4: V(x), -2<=x<=2. [p. 377] Figure E.5: φ(t), -1<=t<=1. [p. 381] Figure E.6: f_10,g_10, -1/2<=x<=1/2. No plotting algorithm, resolution or runtime reported. [omitted: graphical renderings of Figures E.1–E.6, pp. 369,371,374,376,377,381.]

[p. 382-414] No computational experiment, numerical search range, algorithm implementation or runtime reported in E.4–E.5 or F.1–F.2. Formulae for Poisson kernels, Fibonacci denominators, Farey discrepancy and moments are analytic.

[p. 414-437] No computations, numerical experiments, implementation, or runtimes reported in §§F.3–F.5 or G.1. The finite dyadic, box, polynomial and matrix constructions are analytic.

[p. 448] Table G.1: multiplicity m_a of eigenvalue i^a sqrt(q) of q*q Schur matrix E=[e(mn/q)], columns a=0,1,2,3, rows q (mod 4). Values derived from Exercise G.2.1(23), not numerical enumeration:

| q (mod 4) | m_0 | m_1 | m_2 | m_3 |
|---|---:|---:|---:|---:|
| 0 | q/4+1 | q/4 | q/4 | q/4-1 |
| 1 | (q+3)/4 | (q-1)/4 | (q-1)/4 | (q-1)/4 |
| 2 | (q+2)/4 | (q-2)/4 | (q+2)/4 | (q-2)/4 |
| 3 | (q+1)/4 | (q+1)/4 | (q+1)/4 | (q-3)/4 |

[p. 443] Examples in Exercises 13,14 explicitly specify 2*2 and 3*3 matrices illustrating optimality of the numerical-radius comparison and failure of the converse to G.11 in dimension >=3. [p. 447] Exercise 21(b) gives explicit 2*2 matrices illustrating failure of pairwise eigenvalue multiplication. No computational algorithm, search range or runtime reported in §§G.2–G.3.

[p. 470] Weighted Hilbert proof: analytic bound U<=8+4sqrt(14/3)<16.641, diagonal contribution <=4, total <=20.641<22.206<=9π^2/4. These are explicit proof constants rather than numerical experiments. [p. 472-473] Weighted inequality constants in Notes: 4π/3 (Preissmann), reported 3.2 (Selberg, unavailable proof), best C_1>=0.70094π^2 (Yangjit) precludes the described approach giving C_0<=3.19 as stated. [p. 484-485] Olympiad example analytic extremizer: 225+495(-1/3)=60 survivors, 165 covered; equality by binom(11,3) distinct triples. [p. 486] LP algorithm complexity comments, no measured runtimes, implementation or numerical search results reported in the remaining sections.

## Remarks

[p. 19] For derivative estimates with implicit A dependence, cut into intervals where A bounded. The second derivative bound can be trivial at either extreme; higher derivatives may improve it. In §16.3 the analytic transformation to the sum over stationary points is developed.
[p. 21] Cauchy and triangle inequality in Lemma 16.8 may discard cancellation. [p. 24] Authors suggest estimating two-dimensional sums sum_(h,n)e(f(h,n)) directly in (16.10) to avoid the final triangle-inequality loss.
[p. 28] In partial summation it is simpler to subtract the main term before integration. No separate open conjecture in these sections.

[p. 54] Longer operation words do not necessarily enlarge convex polygon of exponent pairs; in practice minimize k+l for zeta/divisor estimates; many listed pairs expected to become interior.
[p. 62] Exponent Pair Conjecture: (k,1/2+k) is an exponent pair for every k with 0<k<=1/2.
[p. 63] More recent reductions beyond these methods and their two-dimensional variants use Bombieri–Iwaniec (1986a,b), refined by Iwaniec–Mozzochi (1988), Huxley–Watt (1988), culminating in Huxley (2000,2003): ζ(1/2+it)<<τ^(ϕ+ε), R(x)<<x^(θ+ε), Δ(x)<<x^(θ+ε), with ϕ=32/205=0.1560975609..., θ=131/416=0.3149038461.... Exponent Pair Conjecture implies ϕ=0, θ=1/4, essentially best possible. Lower bound limitations for divisor and Gauss lattice-point problems: Hardy (1916), Soundararajan (2003). These are bounds stated in the source, not a survey of later improvements.

[p. 71] Type I sums need UV substantially below N, Type II savings over trivial Δ(M)<<N^(1/2) need only a logarithmic power for o(N); balance parameters. [p. 73] General bilinear norm may overestimate specific coefficients; spectral-radius bound may be far from sharp. Consider splitting S_2 for large t. [p. 75] Exercise 17.1.1(5): lower bound on general Δ(M) prevents a power better than N^(3/4) for unimodular f by this method. [p. 87-88] Refined Type II blocks improve if nondiagonal estimates are large compared with M and get smaller for 0<|j-k|=o(K); diagonal grows with R. [p. 88] Infinitely many primes n^2+1 open; conjectural asymptotic C li(x), (17.42). [p. 89] Range a<12/11 of Piatetski-Shapiro theorem can be relaxed somewhat; extent uncertain in source, and floor(n^2) contains no primes. [p. 96] Aim to improve conditional squarefree error O(x^(1/3+ε)) by nontrivial bound for S(x,y) with y>x^(1/3); Exercise 17.3.1(5k) gives RH-conditional exponent 9/28+ε.

[p. 100] Smoothing estimate Lemma 17.4 optimal in order; Theorem E.5 available for sharp constants. [p. 102-103] (17.63) heuristic typical size of |T_J|, compared to exact second moment (17.64). [p. 115] Improving (17.92) to trivial bound in indicated range cannot improve final estimate because (17.93) smaller than (17.87). [p. 117] Digit-sum signs atypical relative to independent random signs. [p. 119] Notes record Rivat–Wu improvement to 243/205 and general base-q digit-sum theorem of Mauduit–Rivat, as well as linear recurrence of order k for even moments (2018); these are source-era results, not updated claims. Near-diagonal restriction via differencing alternative to partition into K_r.

[p. 125] S_3(n)=0 for even n and ≍1 for odd n, so every sufficiently large odd n is a sum of three primes. [p. 131] Conjecture r_2(n)~S_2(n)ls_2(n) as even n->inf; mean-square estimates established, not pointwise. [p. 142] Conjectural (18.28) improves Lemma 18.12. [p. 144-146] Pointwise cancellation in character sum (18.32) and improved individual estimates would give S-W<<X^(1/2+ε) and (18.34); mean-square cancellation in a and β is available (18.35)-(18.37), Theorem 18.13, but improved fourth moment int_0^1|S-W|^4 remains to be established. Exercise 18.3.1(2) suggests logarithmic improvement using weights. [p. 148] Theorem 18.15 and Corollary 18.16 give a lower bound against proposed upper estimates.

[p. 151] Twin-prime conjecture (18.38); minor-arc L^2 bound o(X) would suffice. [p. 152] Prime k-tuple conjecture implies ρ(N)=rho_bar(N). [p. 156] Expect R(X;h)=XS(h)+O(X^(1/2+ε)), no secondary main terms; main barrier non-major-arc integral bounds. [p. 162-163] Conjectures 18.3 and 18.4: Poisson distribution of primes on logarithmic scale, based on uniform quantitative k-tuple conjecture. Range of r in 18.4 may relax; very long prime gaps remain more complicated than Poisson heuristic.
[p. 166] Notes: successive historical Goldbach exceptional-set estimates, including Pintz's announced X^(3/4) bound, recorded as stated in source.
[p. 170-174] Lower bounds Δ>=max(N,1/δ-1) motivate optimal N coefficient in large sieve for arithmetic progression applications. Duality and smooth weights avoid log loss; Theorem 19.4 gives N+1/δ-1. [p. 178-179] Exercise 14 extends to separated real frequency/sample sequences; Selberg's proposed removal of min(δL,ηM) from his bound, with Preissmann's obstruction to further removal of +1.

[p. 182] Conjecture (19.14) on least quadratic nonresidue stronger than GRH bound; Vinogradov's hypothesis n_2(p)<<_ε p^ε, exceptional primes bounded by Theorem 19.10. [p. 183] Moment restriction γ<1/δ expected; source obtains γ<4 sqrt(e)=6.59.... [p. 184] Prime-modulus-only sieve N/loglog N inferior to N/log N scale; sum all q via Lemma 19.12. [p. 186] Same sieve bound via Selberg Λ^2 and bandlimited weights; Theorem 19.14 gives explicit nonnegative remainder. [p. 191-193] Artin's conjecture (corrected constant), conditional proof by Hooley, examples of primitive-root primes and conjecture on p=4q+1 prime pairs; Erdős conjecture on n-2^k in Exercise 9. [p. 199] Norton's conjecture on mean square short character sums proved by Burgess (1975). [p. 205] Elliott–Halberstam (Conjecture 20.2) and distribution exponent a; source-era claims retained. [p. 206] Notes on sparse moduli, generalizations to other fields and arithmetic geometry, asymptotic large sieve; Hunt's theorem challenging even p=2 (Lacey 2004 exposition). Hardy–Littlewood maximal-function alternative (19.38).

[p. 213] q=1 contributes ~x to (20.1); expected typical |ψ(y,χ)| of size y^(1/2)(log q)^(1/2), expected total <<x+Q^2 x^(1/2)(log Q)^(1/2); GRH gives <<x+Q^2 x^(1/2)(log Qx)^2.
[p. 218-219] Ineffective constant in B–V due to Siegel–Walfisz. GRH pointwise bound becomes weaker than trivial for large q, owing to loss of cancellation over χ; Conjectures 20.1,20.2 express stronger individual and average estimates. [p. 222-223] B–V enables upper/lower-bound sieving of p+2; improved upper bound remains four times conjectural asymptotic. [p. 225] Source contextualizes E<=1/2 as 1960s result, points to Chapter 22 for E=0 and bounded gaps. [p. 230-231] RH gives improved Q(x) estimate and thus improved error for Ward's sum.

[p. 239] Seek asymptotic rather than upper bound for mean-square progression error. [p. 245-246] Distribution beyond level 1/2 when max or absolute values relaxed; Elliott–Halberstam level 1. Incomplete Kloosterman sums and Zhang's special moduli yield extensions under restrictions, as stated in source. [p. 246] Unconditional prime-gap bound improves earlier GRH arguments by dropping nonnegative term; Ch.22 supersedes historical bounds.
[p. 247] Hooley variance conjecture, Fiorilli's proposed range, Fiorilli–Martin obstruction near loglog x; conditional results and generalizations as in Notes. [p. 253] LP duality pairs best sieve bounds with extremal sequences; only a few optimal pairs known (§21.4). [p. 257-259] Sieve dimension κ, weaker density assumption, heuristic differential-delay equations (21.9),(21.10) and asymptotic f_±~1 motivate Rosser–Iwaniec. [p. 261] ρ(p)=1 means almost no elements survive; main-term model uses ρ(p)<1. [p. 265-266] Exercise 6 constructs a small-level Brun approximation with error O((log z)^(-10)) plus power error.

[p. 266-267] Rosser–Iwaniec method adaptable to all κ, optimal for κ=1/2 and 1 as stated; for κ>1 authors know no interesting applications where other methods do not work more effectively. Choice of β optimizes lower bound range; y controls R*. [p. 272-273] General convergence approximation (21.38), proved in detail only for κ=1. [p. 276,281] Sieving limit defined by (21.56); optimal β=2 in dimension 1. [p. 283-284] Exercise extends to dimension 1/2 with β=1. [p. 285] For large s get asymptotic from (21.69), for small s sharp upper/lower bounds instead. [p. 287-288] Selberg examples demonstrate parity obstruction and sharpness: f_- cannot be increased, f_+ cannot decreased. [p. 294] Convolutions show limits of bounds in higher integer dimension as well.

[p. 294-295] Lower-bound sieves alone do not generally prove primality; almost-prime bounds for twin-prime and Goldbach problems, with four reduced to three by a Selberg upper bound and to two by Chen's switching. [p. 301-303] Triple-prime distribution already Type II, unlike prime-sum decomposition needed in Bombieri–Vinogradov. [p. 304-305] Major arcs suggest Hardy–Littlewood Conjecture J; Hooley–Linnik proves asymptotic using cancellation of χ near middle divisors and replacing primes by a sifted superset. [p. 308] Heuristic: typical divisor count (log n)^log 2; probability of a divisor in (M,N] roughly (log n)^(log 2-1)loglog n, suggesting Y scale n(log n)^(log 2-2)loglog n. [p. 319-321] Exercises give Goldbach P_2 analogue, dichotomy for 3p+2 and equal divisor counts, and almost-prime bounds for n^2+1; §21.6 develops polynomial sequences.

[p. 321] To get at most d factors >=w in degree-d sequences requires θ>d/(d+1); elementary weights suffice for quadratic case, Richert weights for general d. [p. 323-327] Flexible v,λ; v close to 1, λ close to 1/2 maximizes the lower bound as discussed.
[p. 328-330] Convergence of linear sieve extends to all κ, more complicated; extremality of Selberg products possible but not established for all sieves; Hooley delta function continues to be studied. Bilinear improvement gives n^2+1 a P_2; source-era short-interval and AP almost-prime bounds as in Notes.
[p. 333-337] GPY positivity turns sieve weights into prime-count lower bounds, Maynard's multidimensional weights make asymptotic integrals available; optimal f maximizing ratio not known. Level θ may exceed 1/2 under stronger distribution conjectures.
[p. 342-352] Initial small-prime sieve is crucial to eliminating cross-coordinate coprimality restrictions; proof of T and some details of final product approximation left analogous in source.

[p. 352-353] Corollary 22.8 implies positive lower density of de Polignac numbers; full conjecture remains unproved as stated. Product construction in Theorem 22.5 concentrates mass near axes, making simplex boundary less important; symmetry natural for extremizer.
[p. 360-362] Source-era bounds: GPY, Zhang, Maynard, Polymath; Dickson conjecture and related extensions; arbitrary c in Ford–Green–Konyagin–Maynard–Tao large-gap normalization remains open in source, with Tao prize $10,000. [p. 368] Beurling function's exponential type and nonintegrability; Fourier-support heuristic. [p. 373-379,382] Optimality of majorants/minorants when scaled interval length integer, nonoptimal S_+ otherwise; exercises establish these results. [p. 380] Majorant g_K simplifies estimates for complex or mixed-sign coefficients by finite Fourier truncation, not necessarily improving magnitude.

[p. 383-385] Elementary maximal bounds sharp up to stated logarithmic losses; weighted envelope emphasizes Fourier coefficients near multiples of q. [p. 387-388] Rademacher–Menchov normally loses log^2 relative to optimal, but dyadic weighting gives sharp-order high moments of M(χ). [p. 392] Carleson–Hunt yields log-free L^p maximal bound. [p. 396-398] Optimal bandlimited majorants/minorants and approximations for nonintegral scaled interval lengths, and applications to zeta/L-functions under RH, discussed in Notes; formulas as printed with discrepancies flagged. [p. 404] Weyl criterion also applies to arbitrary sequences of probability measures. [p. 406-408] Quantitative equivalence of uniform distribution and discrepancy; short arcs improved by using sharper sine factor in (F.5). [p. 409] Golden-ratio example demonstrates Erdős–Turán loses a logarithm relative to direct continued-fraction argument. [p. 413] Farey discrepancy equivalent to RH in Franel–Landau formulations. [p. 414] Normal numbers have full measure but first Baire category.

[p. 419-420] Localized Kronecker guarantees uniformly bounded gaps between returns to every target box, strengthening density. Minorant construction in proof of F.5 via all complementary boxes inefficient quantitatively; F.10 and Selberg exercise provide alternatives useful also for composition of sieves. [p. 423-428] Merely arbitrarily large almost-periods not enough for uniform exponential-polynomial approximation; relatively dense almost-periods characterize uniform almost periodicity. Generalized Fourier spectrum at most countable; mean-square almost-periodicity of normalized ψ error conditional on RH. [p. 434-435] Absolute row/column sums ignore cancellation; Gram and weighted Gram bounds exploit near orthogonality, and G.6 gives a lower bound potentially closer to order for oscillatory matrices.

[p. 438-439] Spectral radius can vanish even when numerical radius large; numerical radius and norm comparable, equality for Hermitian matrices. Similarity preserves eigenvalues, not necessarily norm; restrict to unitary similarity to preserve metric quantities. [p. 440-443] Normality ensures unitary diagonalization and equality of all three radii; converse fails in dimension >2 (Exercise 14). [p. 445-446] Hilbert bilinear bound π and explicit lower-bound approach to sharp constant (Exercise 19), used in §G.4. [p. 452-454] Extend Bessel to nearly orthogonal families via Gram matrix; if unit vectors have Gram matrix near identity, Δ^2 close to 1 is expected. G.13 bounds squared constant by absolute row sums; Selberg's exercise allows individual row weights instead of their maximum.

[p. 457] Classical Hilbert constants π optimal, nonzero equality impossible. [p. 463] Weighted Hilbert with individual gaps: source open question whether constant π suffices. [p. 472-473] Preissmann's refinement, Selberg's reported 3.2 without surviving proof, Yangjit's lower bound on auxiliary form (G.46) limits Selberg approach; generalized form (G.47). All dated estimates retained as source-era results, not independently updated.
[p. 477-480] Separation, Farkas alternatives and duality underlie sieve bounds; several apparent statement/proof inconsistencies flagged rather than corrected. [p. 483-484] Sieve weights give optimal bounds among sequences satisfying supplied remainder bounds; best lower bound can be zero. Support truncation handles exponential growth of variables. [p. 486] Convex supporting-plane interpretation (Selberg) motivates LP formulation for numerical exploration; simplex worst-case versus practical complexity and ellipsoidal/interior-point approaches discussed in source.

## Cites

[p. 11] Internal dependencies (Volume I unless specified; no new bibliographic reference numbers in §§16.1–16.2):
- Appendix A: Riemann–Stieltjes integration by parts (16.2), (16.16).
- Exercise 9.3.5: evaluation of Fresnel integral (16.3).
- Corollary 9.16: quadratic sum value (Figure 16.2(a)).
- Parseval: integral of |P|^2 in (16.8).
- Theorem F.1, Theorem F.2 (Appendix F): Weyl criterion and linear irrational sequence uniform distribution.
- Appendix D, Lemma D.1; (E.13): sawtooth Fourier series and definition used in (16.17).
- Theorem 1.12: continuation formula (16.23).
- Corollaries 1.17, 10.5 and Exercise 10.1.19(c): zeta bounds and convexity.
- Theorem 9.18: Pólya–Vinogradov bound.
- Corollary 9.8, Theorem 9.7: primitive-character Fourier expansion and Gauss sum modulus.
- Exercise 16.3.3 (later section): sharpness of (16.6); Exercise F.1.4: example in Exercise 16.2.1(2).
- Talmage (2022): attributed exercise 16.1.1(3); Fejér: attributed exercise 16.2.1(2c). No separate external argument used in the covered proofs.

[p. 35] Theorem D.3: Poisson summation; [p. 36] Theorem D.1 and (16.4): uniform sine sum bound.
[p. 44-45] PNT: lcm growth; Theorem E.3: Selberg minorant with Fourier support and integral, for lower bound on l.
[p. 56] Exercise E.2.4: trigonometric majorants/minorants of sawtooth and coefficient bounds.
[p. 57] Theorem 2.3: divisor sum identity; (1.26): harmonic sum identity.
[p. 61] LH65 Hua 1965 Lemma 10.1; RV97 Vaughan 1997 Theorem 7.3; AT22 Talmage 2022 Theorem 3.1: applications of exercises 16.1.1(2),(3).
[p. 62] HL16a Hardy–Littlewood 1916a: (16.7),(16.8); JC31 van der Corput 1931: fundamental inequality Lemma 16.8, Satz 1 implies Theorem 16.9; FGM76 Fujii–Gallagher–Montgomery 1976: Theorem 16.17.
[p. 62-63] BI86a, BI86b Bombieri–Iwaniec 1986a,b: method beyond A/B estimates; IM88 Iwaniec–Mozzochi 1988, HW88 Huxley–Watt 1988: refinements; MH00, MH03 Huxley 2000,2003: stated numerical exponents. GH16 Hardy 1916, KS03 Soundararajan 2003: lower-bound limitations.

[p. 67-68] Vinogradov 1937a,b: initial prime-sum decomposition and method; Vaughan 1977: V3M identity (17.5).
[p. 73] Appendix G, Theorem G.1, Corollaries G.4,G.11: bilinear duality, norm and spectral radius; Linnik 1961: Exercise 17.1.1(1).
[p. 75] Heath-Brown 1982: identity in Exercise 17.1.1(6).
[p. 76] Montgomery & Vaughan 1981: Möbius decomposition (17.22).
[p. 78] Theorem 8.3: Λ_2; Theorem 18.1 (later chapter): application of minor-arc bound to ternary Goldbach.
[p. 79-80] (16.4): geometric sum bound.
[p. 81] Davenport 1937a,b: uniform Möbius exponential-sum estimate (17.34) and sawtooth estimate (17.40); Bateman & Chowla 1963: Exercise 17.2.1(6).
[p. 82] Exercise 9.2.1.1(a): character expansion; Lemma D.1, §E.3, (E.13): Fourier sawtooth expansion; [p. 85] §7.1: smooth-number technique for Exercise 17.2.1(8i).
[p. 88-89] Piatetski-Shapiro 1953: Theorem 17.2; quantitative PNT and partial summation: main term; Cramér model: heuristic prediction. Theorem 16.7: Lemma 17.3.
[p. 90] Lemma D.1 and Theorem E.6: sawtooth truncation and trigonometric majorant.
[p. 95-96] §13.2: RH-conditional M(x); Exercise 13.3.1.16: RH-conditional squarefree error O(x^(1/3+ε)); §16.2: derivative bound in Exercise 17.3.1(3); Lemma D.1 and Theorem E.6 in Exercise 17.3.1(5).

[p. 100-101] Theorem E.5: sharp smoothing constants; Theorem D.3: Poisson summation in Lemma 17.4.
[p. 102-103] Exercise 17.4.1(1): logarithmic mean and second moment; Parseval: (17.64).
[p. 105] Theorem F.2: uniform distribution of irrational rotation, via Lemma 16.4 and Weyl criterion; Dirichlet: rational approximation baseline in Lemma 17.8.
[p. 106-115] MauRiv10 Mauduit–Rivat 2010: Theorem 17.9 and general distribution in Notes. (E.21),(E.23): partial sum norm bounds (17.71),(17.72); Vaughan identity (17.6),(17.9); Lemma 16.8: (17.78); Lemma 16.4: geometric sums after Fourier expansion; Theorem E.6: trigonometric majorant (17.82); Parseval: Fourier weights squared sum.
[p. 115] §5.2: Abel's theorem for Exercise 17.4.1(1). [p. 117] MMR18 Mauduit–Montgomery–Rivat 2018 (exercise heading has 2010): fourth moment recurrence and general recurrence in Notes.
[p. 118] RCV77a,RCV77b Vaughan 1977a,b: (17.6), Type I/II terminology; RCV75 Vaughan 1975: (17.4); PG68 Gallagher 1968: related identity; DRHB82 Heath-Brown 1982: generalized identity; IMV37b Vinogradov 1937b, IMV54 Vinogradov 1954: earlier exponential sum bounds.
[p. 119] ASB61 Besicovitch 1961 and BC63 Bateman–Chowla 1963: vanishing rational-point sums; H&L22 Hardy–Littlewood 1922: Conjecture E; P-S53 Piatetski-Shapiro 1953: Theorem 17.2; RW01 Rivat–Wu 2001: improved range; Gel67 Gel'fond 1967/1968: digit-sum question; MauRiv10: general theorem; unpublished exposition of Green: proof of binary special case; DMR20 Drmota–Mauduit–Rivat 2020: further base-digit work.

[p. 124] Theorem 4.1: Ramanujan sums, multiplicativity and prime values; Vinogradov 1937: Theorem 18.1.
[p. 125-128] Theorem 17.1: minor-arc bound for weighted prime sums (18.4); (16.4): geometric sum bound for Lemma 18.3; Dirichlet rational approximation, Chebyshev estimate and Parseval: (18.5); Corollary 11.21 (Siegel–Walfisz): (18.7); Theorem 4.1: Euler product of singular series.
[p. 130-131] CH98 Hooley 1998: Exercise 18.1.1(4).
[p. 132-133] (4.7): divisor expression for Ramanujan sum; Corollary 2.15: mean value of nonnegative multiplicative f in (18.16).
[p. 134-136] Parseval, (16.4), Theorem 17.1, and major-arc estimate from Theorem 18.1: (18.20)-(18.22); AFL60 Lavrik 1960: Exercise 18.2.1(1).
[p. 138] Corollary 3.14: upper bound for prime pairs in Exercise 18.2.1(6).
[p. 139-140] Exercise 18.2.1(5): f,C and (18.23); Theorem 10.17: zero counts; Lemma 11.1: bound on logarithmic derivative on Re s=1/4 under GRH.
[p. 141] Explicit formula (12.14)-(12.17): Lemma 18.10; Theorems 16.1,16.3: Lemma 18.11. [p. 142] Theorem 13.7: ψ'(x,χ) bound under GRH; Theorem 10.17: zero counts in Lemma 18.12.
[p. 143-146] (9.3), (4.15): Gauss sums and character orthogonality, (18.31),(18.32),(18.35); Parseval: norms of S,W; (16.4): V bound. [p. 147] Plancherel and Theorem 10.17: Theorem 18.13. [p. 149] Exercise 1.2.1.17: sum over q in lower-bound proof; Lemma 18.6, Parseval and Cauchy: Theorem 18.15.

[p. 150-151] (18.22), Theorem 4.1: major arcs and Ramanujan sums.
[p. 152] quantitative PNT and Exercise 6.2.1.5: nth-prime estimate; §7.3, Theorems 7.16,3.3: bounds on rho_bar(N).
[p. 153] Lemma 15.10: simultaneous Dirichlet approximation.
[p. 156-158] PXG76 Gallagher 1976: Theorem 18.18, singular-series mean; Exercise 18.3.1.5(d) as cited: k=2 mean (corresponds to Exercise 18.2.1(5d)); (18.39),(18.40), geometric-sum bound, divisor estimates: general case.
[p. 159-161] SSP36 Pillai 1936: simultaneous squarefree asymptotic in Exercise 18.5.1(5g).
[p. 161-165] Conjecture 18.2 and Theorem 18.18: heuristic moments; Exercises 18.6.1(4),(5): Poisson moments and entire generating function.
[p. 165-166] HL22 Hardy–Littlewood 1922: conditional ternary Goldbach and §§18.3,18.5 arguments; IMV37 Vinogradov 1937: unconditional ternary result; vdC37 van der Corput 1937, Chu38 Chudakov 1938, TE38 Estermann 1938: Theorem 18.4 and Corollary 18.5; RCV75 Vaughan 1975, M&V75 Montgomery–Vaughan 1975, Chen&Liu89 Chen–Liu 1989, Li 1999,2000, Lu 2010, JP23 Pintz 2023: reported exceptional-set bounds; MV73 Montgomery–Vaughan 1973: lower bound in §18.4; AFL61 Lavrik 1961: mean-square prime k-tuple formulae; PXG76 Gallagher 1976: alternative proof via (18.41) and short-interval heuristic; GKP89 Graham–Knuth–Patashnik 1989: Stirling notation/identities.
[p. 169-172] Sobolev lemma 19.1 (integration by parts); Gallagher 1967: Lemma 19.2; Parseval and Cauchy: Theorem 19.3.
[p. 172-174] Theorem G.1: duality (19.7); (16.4): geometric sum decay; Theorem E.5: majorant weights yielding Theorem 19.4.
[p. 176-179] P. J. Cohen (oral communication 1977): Exercise 19.1.1(9); HLM78 Montgomery 1978: Exercise 12; Bur71 Burgess 1971: Exercise 13; Theorem E.3: Selberg majorant in Exercise 14(b); AS91 Selberg 1991, pp.221–224: alternative bilinear bound; EP85 Preissmann 1985: counterexample without additive correction.

[p. 180] §4.1: DFT orthogonality/Parseval in (19.10); [p. 181] Corollary 19.5: Theorem 19.7 and subsequent estimates.
[p. 182] Corollary 11.19 (Siegel–Walfisz), Theorem 3.9 (Brun–Titchmarsh): (19.12),(19.13); Theorem 13.11: GRH comparison; Corollary 7.9: count of smooth integers for Theorem 19.9.
[p. 183] YVL42 Linnik 1942: Theorem 19.10; Theorem 7.2 (Dickman): smooth count; EP61 Erdős 1961: case γ=1 of Theorem 19.11; Theorem 9.27 and following remarks: δ.
[p. 184-188] HLM68 Montgomery 1968: Lemma 19.12, Theorem 19.13; MNH72 Huxley 1972: Theorem 19.14; Theorem 4.1: Ramanujan sum in (19.22); CRT and Cauchy: (19.16),(19.21); Theorem E.5: equivalent Selberg method.
[p. 189-194] HLM68 Montgomery 1968: Exercise 19.2.1(3); Theorem E.5: Exercises 4,5; CH67 Hooley 1967: conditional Artin conjecture; PXG67 Gallagher 1967: Exercise 6; RV73 Vaughan 1973: improved primitive-root exception bound, Exercise 9; PE47 Erdős 1947: conjecture in Exercise 9; PXG71 Gallagher 1971: larger sieve Exercise 11; RV14 Vaughan 2014: Exercise 13.
[p. 195] Theorem 9.7: (19.30) and Gauss sum modulus; (4.14): character orthogonality; PXG67 Gallagher 1967: Lemma 19.15.
[p. 196-199] van Lint & Richert 1965: Exercise 19.3.1(1e); BD68 Bombieri–Davenport 1968: Exercise 2; Theorems 9.5,9.7,9.10: Gauss sums; ES57 Erdős–Shapiro 1957: Exercise 3; Corollary 9.8, (4.5), Exercise G.2.17: additive expansions, Ramanujan sums and matrix comparison; KKN72 Norton 1972: Exercise 4; Burgess 1975: conjecture for nonprincipal χ; Exercise 4.2.1.4(c): Exercise 5.
[p. 199-203] SU72 Uchiyama 1972: Theorem 19.17, Exercise 19.4.1(1); (E.28), Theorem 19.4: dyadic maximal bound; ANK26 Kolmogorov 1926, LC66 Carleson 1966, RAH68 Hunt 1968: Fourier convergence and (19.32); Lemma 19.2: discrete mean; Theorem 19.16, (E.26): Theorem 19.19.
[p. 204-205] YVL41 Linnik 1941: large sieve; AR48 Rényi 1948: (19.35); AR59 Rényi 1959: (19.36), Theorem G.12 and (G.9),(G.7); Theorem 9.18: Pólya–Vinogradov; MBB63 Barban 1963, YVL60 Linnik 1960: (19.37) with a=1/3 and 3/8; BVL63a,b Levin 1963a,b: thresholds for (19.35); PC-D63 Pan 1963, WY60 Wang 1960: almost-Goldbach bounds; KR65 Roth 1965, EB65 Bombieri 1965: improved large sieves and distribution; MV73,MV74 Montgomery–Vaughan 1973,1974: large sieve bound; HLM78 Montgomery 1978: Selberg proof; BD69 Bombieri–Davenport 1969: small Nδ bound.
[p. 206-207] YVL41 Linnik 1941, AR48,AR49b Rényi 1948,1949b: predecessors of Theorem 19.7; BD68 Bombieri–Davenport 1968: δ(p)=1 special case of Theorem 19.13; Gallagher: simple proof of (19.20); CH76,CH09 Hooley 1976,2009: larger sieve applications; ML04 Lacey 2004: Hunt exposition; HLM82 Montgomery 1982: (19.38); RV80z Vaughan 1980: (19.34), Theorem 19.19.

[p. 213-215] Theorem 19.19/(19.33): maximal bilinear large sieve; Vaughan (17.6): decomposition; Theorem 9.18: Pólya–Vinogradov.
[p. 215-217] (11.20),(11.21): character-weighted and AP prime counts; orthogonality and bilinear estimates as in Ch.19 for exercises.
[p. 218-221] (11.22): AP expansion in characters; Theorem 13.7, Corollaries 13.8,13.10: GRH estimates; Theorem 3.9: Brun–Titchmarsh; Theorem 2.7(e): Mertens, alternative (2.32) and Exercise 2.1.1.13(d); Corollary 11.18: Siegel–Walfisz; Theorem 20.1: large-modulus range; Corollary 11.20: approach for ϑ,π variants.
[p. 223-224] Theorem 3.10: previous twin-prime upper bound; Exercise 2.1.1.16(c): reciprocal totient sum; Theorem 2.9: record-breaking q; Corollary 20.3 and Theorem 3.9: hyperbola estimates.
[p. 225] Hardy–Littlewood ca.1926 (unpublished Partitio Numerorum VII): GRH E<=2/3; PNT and orthogonality: Lemma 20.6; Corollary 19.5: large sieve of S T. [p. 226-227] (18.15), Ramanujan sums: Lemma 20.7; Exercise 2.1.1.17: sum µ(q)^2/φ(q); Exercises 3.4.1.3(a),18.2.1.5: mean S_2(h).
[p. 229-230] Corollary 20.4: squared progression-error bound; Bombieri–Davenport 1966: Theorem 20.11.
[p. 230-234] DRW27 Ward 1927: reciprocal-totient asymptotic, Exercises 1,3; Theorem 2.2, §6.2, Exercises 6.2.1.8,6.2.1.19: squarefree error; Exercise 17.3.1.5(k): RH-conditional squarefree estimate; Theorem 1.3: bound for g; Vaughan 1970: Exercise 4(b).
[p. 235-238] (20.28): twin-prime constant; (20.27): sieve error in Exercise 8; §3.4: comparison with earlier upper bound.

[p. 238-239] (20.16),(20.19),(20.20): reduction to primitive characters; (4.12), Exercise 4.2.2: orthogonality; Corollary 11.18: Siegel–Walfisz; Theorem 19.16: large sieve for (20.39).
[p. 240] (5.19): weighted Mellin inversion; Corollaries 1.17,10.5: zeta bounds for contour; (10.11): ζ(0)=-1/2. [p. 241] Exercise 2.1.1.16(c): reciprocal totient mean. [p. 242-243] Corollary 11.19: Siegel–Walfisz; PNT and Lemma 20.13: (20.44). [p. 244] Exercise 4.2.1.2: character orthogonality.
[p. 244-245] EB65a Bombieri 1965: zero-density method and level 1/2; PXG68 Gallagher 1968, RCV75x Vaughan 1975, RCV77y Vaughan 1977, RCV80a Vaughan 1980: simplified character sums and (17.5); KR65 Roth 1965, AIV65 A. I. Vinogradov 1965: B–V approaches; WY62 Wang, Yuan 1962: level definition; MBB63a Barban 1963, Pan63,Pan64 Pan 1963,1964: level 3/8.
[p. 245-246] FI80,FI83 Fouvry–Iwaniec 1980,1983; BFI86,BFI87,BFI89,BFI19 Bombieri–Friedlander–Iwaniec 1986,1987,1989,2019; ABL21 Assing–Blomer–Li 2021: incomplete Kloosterman sums and (20.46); YZ14 Zhang 2014: restricted modulus/solution bound.
[p. 246] EP40 Erdős 1940, Exercise 3.4.1.3: prime-gap bound from π(x,k); GR54 Ricci 1954, EB65 Bombieri 1965: c=8,4; RAR40,RAR50 Rankin 1940,1950: conditional bounds; EBHD66 Bombieri–Davenport 1966: unconditional improvement and Exercises 21.1.1(1)-(3); GZP72 Pil'tai 1972, MNH73,MNH77 Huxley 1973,1977: kernels; HM88 Maier 1988: matrix method.
[p. 246-247] MBB63a Barban 1963, DH66 Davenport–Halberstam 1966, PXG67a Gallagher 1967, HLM70,HLM71a Montgomery 1970,1971, CH74,CH75 Hooley 1974,1975: variance bounds and inversion; H&S17 Harper–Soundararajan 2017, B&F23 Bretèche–Fiorilli 2023: lower bounds. CH74,CH02 Hooley 1974,2002: conjecture; DF15 Fiorilli 2015: range conjecture; F&M23 Fiorilli–Martin 2023: larger variance; GV96 Goldston–Vaughan 1996: GRH results.
[p. 251-257] FI10 Friedlander–Iwaniec 2010: sieve reference; §3.1 Brun, §3.2 Selberg: weights; §H.2 LP duality; Selberg 1947: Theorem 21.1; Theorem 19.13: comparison with large sieve. [p. 258] Theorem 2.7(e) Mertens: V(z); Buchstab 1938 and Theorem 7.11: Lemma 21.2.
[p. 263-266] (3.18): coprime reciprocal totient lower bound; Corollary 3.14, Theorem 3.10, (20.28): twin-prime constant; (20.35): Exercise 21.1.1(3); (21.6): Brun indicators in Exercise 6.

[p. 266-268] Theorems 21.3,21.4, (21.11)-(21.15): stopped products and one-sided sieve; [p. 269-273] (21.24),(21.26), Lemma 21.6: recursive discrete weights and continuous integrals; (21.9),(21.10): heuristic delay equations.
[p. 273-279] Lemma 21.7: contraction; (21.21)-(21.28),(21.32)-(21.37),(21.45)-(21.49): proof of (21.50); Lemma 21.6: prime-sum estimate.
[p. 280-283] (7.38): Buchstab differential-delay equation; (7.4): Dickman comparison; (C.11): Euler constant/gamma integral for normalization.
[p. 284-285] Lemma 21.8 and §21.2.2: linear sieve; [p. 286] RV76 Vaughan 1976, HI78b Iwaniec 1978b: Exercise 21.3.1(1), Jacobsthal function (§7.3).
[p. 286-288] Selberg: extremal examples, parity problem; §1.3: Liouville function; §7.2, Theorem 7.11: Buchstab asymptotic; Lemma 21.2: recursion; Exercise 6.2.11: Liouville sum for (21.72); Theorem 21.9: sharpness comparison.
[p. 288-292] PNT and Mertens (Theorem 2.7(e)): base case and Lemma 21.12; (21.24),(21.67),(21.68): integration and prime summation; Lemma 21.2: (21.76). [p. 292-294] (21.72): convolution remainder bound; (21.8),(21.26),(21.64)-(21.68): higher-dimensional extremal examples; Theorem 19.12 and Exercise 19.2.8 as cited: upper-sieve comparison.

[p. 295-297] Corollary 20.3/(20.24): progression error for Theorem 21.13; Mertens (Theorem 2.7(e)), Theorem 21.9, (21.66): lower sieve; Theorem 21.1 and Theorem 3.10: upper sieve for four-factor exceptions.
[p. 298-304] Chen 1973: Theorem 21.15; Theorem 21.13, (21.71), (21.64), (21.70): weighted lower/upper bounds; Mertens (Theorem 2.7(d)), Bombieri–Vinogradov: M_2; character orthogonality, Corollary 11.18 (Siegel–Walfisz), (19.33) maximal bilinear large sieve: triple-product remainder; Theorem 21.9: switching sieve; Theorem 6.9: triple-product integral.
[p. 304-305] HL22 Hardy–Littlewood 1922: Conjecture J; Hooley and Linnik: asymptotic and sieve idea; (16.9.1) as cited, HW08 Hardy–Wright 2008 Theorem 278: two-square divisor formula (21.94); Theorem 20.5: divisor-sum comparison.
[p. 306-310] Corollary 20.3: initial divisor ranges; alternating series and Euler products: Lemma 21.17; Theorem 3.9 Brun–Titchmarsh: first Cauchy factor; Theorem 7.17: moment estimate Lemma 21.18(i).
[p. 311-319] §3.4, Theorem 19.13 and Corollary 21.10: N(n;r) upper bound; Corollary 21.10: rough-number asymptotics in Z_2 and Z_3; (21.98),(21.103),(21.108),(21.109): final exponent.
[p. 319-321] RV73a Vaughan 1973: Exercise 2; HR74 Halberstam & Richert 1974 §9.5: weighted sieve Exercise 4.

[p. 321] HR69 Richert 1969: polynomial weights (21.115); Exercise 21.5.1(4): quadratic special case.
[p. 322-323] Lagrange root bound, Hensel lifting, CRT: (21.112),(21.113); JN99 Neukirch 1999 Ch.1 Prop.8.3, SL70 Lang 1970 Ch.1 Prop.25: Lemma 21.21; Theorem 8.9: prime ideal theorem in (21.111).
[p. 324-328] Theorem 21.20: repeated factors and remainder bounds; Theorem 21.9, (21.64),(21.66): weighted linear sieve; (21.111): density and partial summation.
[p. 328-330] FI10 Friedlander–Iwaniec 2010: higher-dimensional convergence; VS92 Shoup 1992: primitive roots; PR74 Ross 1974, PK41,PK54 Kuhn 1941,1954: Chen's proof; CH57s Hooley 1957, YL63 Linnik 1963, EH66x Elliott–Halberstam 1966, CH76a Hooley 1976 Thm.5: Conjecture J; PE74 Erdős 1974, CH79 Hooley 1979, RV86a,b Vaughan 1986, HT08 Hall–Tenenbaum 2008: delta function; PE52 Erdős 1952: prime ideal argument; AO64 Ankeny–Onishi 1964, AB67 Buchstab 1967, HR69 Richert 1969, HR74 Halberstam–Richert 1974, GG01 Greaves 2001: weights; HI78a Iwaniec 1978a: n^2+1=P_2; JW10 Wu 2010, KM22 Matomäki 2022: short intervals; CLZ23 Cai–Li–Zhang 2023, HI82 Iwaniec 1982: AP exponents.
[p. 333-337] §3.2, Theorem 21.1: Selberg starting weights; §18.5: admissible tuples; GPY06 Goldston–Pintz–Yıldırım 2006: generalized weights; JM15 Maynard 2015: multidimensional sieve and Theorem 22.1; Corollary 20.3: B–V level.
[p. 338-340] SG78 Graham 1978, BV68 Barban–Vehov 1968, YM74 Motohashi 1974: Exercise 22.1.1(1); Theorem 3.3, Corollary 3.4: upper bound comparison; Exercise 21.1.1(2): twin-prime sieve.
[p. 341-347] Möbius inversion: Lemma 22.2; CRT, Cauchy, Corollary 20.3/distribution hypothesis, Euler product estimates: Lemma 22.3; (22.9),(22.10): transforms yielding (22.15).
[p. 348-352] Elementary multiplicative convolution, partial summation: Lemma 22.4; Lemmas 22.2–22.4, (22.11),(22.15): asymptotic evaluation of S,T and Theorem 22.1.

[p. 353-357] JM15 Maynard 2015: Theorem 22.5 and product construction; Theorem 18.17: existence and diameter of admissible tuples; Theorem 22.1, (22.6),(22.7): positivity in Corollaries 22.6,22.7.
[p. 358-360] Corollary 22.7: counting argument Corollary 22.8; de Polignac 1849: conjecture; Goldston–Pintz–Yıldırım: Exercise 22.3.1(1d); JM15 Maynard 2015: Exercise 3.
[p. 360-362] GPY09a,GPY10a Goldston–Pintz–Yıldırım 2009,2010: normalized gaps, (22.29), conditional gaps; YZ14a Zhang 2014: smooth-modulus distribution and (22.30); JM15 Maynard 2015: (22.31),(22.32), eigenvalue computation; Engelsma: admissible 105-tuple diameter 600; Po14 Polymath 2014: (22.33); LED04 Dickson 1904: linear forms conjecture; JP16 Pintz 2016 (reference entry prints 2116): AP application; GGPY11 Goldston–Graham–Pintz–Yıldırım 2011: almost primes and consecutive integers; Theorem 7.15 Rankin: gap lower bound; JM16 Maynard 2016 and FT16 Ford–Green–Konyagin–Tao 2016: arbitrary c; FT18 Ford–Green–Konyagin–Maynard–Tao 2018: improved normalization.
[p. 365-367] Geometric progression and Fejér kernel, compactness: Theorem E.1.
[p. 368-372] Partial fraction for cosecant squared, integration by parts and residues: Beurling function; Theorem E.2: Selberg functions and Fourier support by contour shift. [p. 373-374] Theorem D.3 Poisson summation: periodization and sampled Fourier weights in Theorems E.4,E.5.
[p. 375-379] Poisson and Riemann–Lebesgue lemma: Exercises 1,3; Theorem E.4 and Vaaler function (E.10),(E.12): Exercise 4,5; Barton et al. 2000: Exercise 7.
[p. 379-382] Lemma D.1: sawtooth approximation (E.14); Lemma 16.4: geometric sum (E.15); Exercise E.2.1.4 as cited (printed E.1.1.4): sharp trigonometric majorants/minorants; Fejér kernel (E.2): Theorem E.6.

[p. 383-386] Appendix D: Fourier coefficients, Dirichlet kernel; (4.3): DFT expansion; (16.4): geometric sum; Theorems 9.7,9.10,9.18: Gauss sums and Pólya–Vinogradov; (5.6): sine integral estimate; §19.4: application of (E.26).
[p. 386-388] Hardy–Littlewood maximal theorem; (E.1)-(E.3): Fejér sums; Cauchy and dyadic subdivision: (E.28).
[p. 388-391] M-V79 Montgomery–Vaughan 1979: Theorem E.7; §9.4 (Vol. I pp.309–311): incomplete character expansion; (4.15), Exercise 4.2.1.2: orthogonality; divisor-square mean bound in proof of (E.34).
[p. 392-395] LC66a Carleson 1966, RH68 Hunt 1968: maximal theorem and (E.37); §19.4: maximal large sieve; Riemann–Stieltjes integration by parts, Cauchy, Hölder, (E.18),(E.19),(E.27),(E.28): exercises.
[p. 396-398] HL05 Lebesgue 1905: a.e. Fejér convergence; J-PK81 Kahane 1981: historical survey. Beurling unpublished: sharp sign approximations; AS91a Selberg 1991 p.226, JDV85 Vaaler 1985: construction/proofs; G-V81 Graham–Vaaler 1981: exponential majorants and Wiener–Ikehara improvement over H-L33a,b Heilbronn–Landau 1933; H-V96 Holt–Vaaler 1996: weighted sign and ball extrema; CaV10a,b Carneiro–Vaaler 2010: Hermitian forms, logarithmic majorants and even functions; CaCha11 Carneiro–Chandee 2011, ChaS11 Chandee–Soundararajan 2011, CaLV13 Carneiro–Littmann–Vaaler 2013, CCM13,CCM15 Carneiro–Chandee–Milinovich 2013 (text says 2015),2015, CaF15 Carneiro–Finder 2015, CaChi18 Carneiro–Chirre 2018: extremal-function applications. BL77 Logan 1977, D-L92 Donoho–Logan 1992, FL13 Littmann 2013: interval extrema. Z68 Zygmund 1968 pp.29–33: Hardy–Littlewood proof; HR22 Rademacher 1922, DM23 Menchov 1923: device; M-V79 Montgomery–Vaughan 1979: quadratic-character variant; ML04a Lacey 2004: Carleson–Hunt L^2 exposition.
[p. 401-404] Weyl criterion: Theorem F.1; Theorem E.1: uniform trigonometric approximation for (b)=>(a); Riemann integrability: step approximation; Lemma 16.4: irrational rotation Theorem F.2.
[p. 406-408] Theorem E.4: quantitative trigonometric approximation for Erdős–Turán and (F.5); Theorem F.3: Theorem F.4.
[p. 408-414] Lemma D.1: sawtooth Fourier series in Exercises 9,10; Fejér kernel (E.2): Exercise 11; §4.1: Ramanujan sums in Farey Exercise 13; Franel 1924 and Landau 1924: RH equivalences; Exercise 11.3.14: Gaussian-prime angular distribution Exercise 15.

[p. 415-416] §F.1, Theorem F.1: multidimensional Weyl criterion; §E.1 trigonometric approximation; §F.2 finite-grid discrepancy.
[p. 416-418] Lemma 16.4: geometric sums in F.6; Theorem F.5 and (F.7): measure formulation and F.7; Exercise F.3.1(1): equivalence F.6,F.7.
[p. 419-423] Theorem F.7: density and bounded returns; Theorem F.5 minorants: second proof F.9; BMV01 Barton–Montgomery–Vaaler 2001 Thm.7: F.10; Selberg (communication 1982): Exercise F.3.1(6).
[p. 424-425] Corollary F.9: exponential-polynomial almost periodicity; Bohl 1906: Exercise F.4.1(2).
[p. 425-427] HW16a Weyl 1916: criterion; KuipNied Kuipers–Niederreiter 1974: uniform distribution; ET48 Erdős–Turán 1948: F.3; JV85 Vaaler 1985 Cor.21, HLM94 Montgomery 1994 p.8: F.4; LK84 Kronecker 1884: Theorems A,B; GM16b Gonek–Montgomery 2016b: quantitative n=1 and proof survey; JFK36 Koksma 1936 pp.83-86: historical review; JWSC57 Cassels 1957 pp.53-59: classical general proof; CLS89 Siegel 1989 pp.43-63: vector-group proof.
[p. 427-428] Bohl 1906 p.279, BohrAPF Bohr 1925 pp.119-121, HB32 Bohr 1932: almost periodicity and localized Kronecker equivalence; ASB32 Besicovitch 1932: generalizations; AEI62 Ingham 1962: analytic composition of absolutely convergent generalized Dirichlet series; HW57 Hewitt–Williamson 1957, DAE57 Edwards 1957: reciprocal special case.
[p. 431-437] Cauchy and Euclidean duality: Theorem G.1; G.1: G.2 and G.3; Corollary G.11 (later): equality in G.2; G.2,G.3: G.4; G.1,G.3: weighted G.5; orthogonality and duality: G.6; Hölder and weighted Cauchy: exercises.

[p. 438-441] Theorem G.1(b): duality in G.7,G.8; Schur triangularization G.9: Corollaries G.10,G.11; G.2,G.8,G.11: equality ||A||^2=ρ(A*A).
[p. 441-443] Schur 1909: Exercise G.2.1(1); G.6: alternate norm bound in Exercise 2; G.8,G.11: Examples 13,14; Watkins 1980: real similarity Exercise 11; G.1(a): Exercise 16.
[p. 444-446] Toeplitz 1910: Fourier-coefficient matrix bounds, Exercise 17; (F.6): sawtooth in Exercises 18,19; (16.4): geometric-sum bound for sharp Hilbert constant; §4.1 DFT: circulants Exercise 20; G.9: eigenvalues of A^2.
[p. 447-451] Schur 1921: Schur matrix determinant Exercise 22; Carlitz 1959: multiplicities Exercise 23, Table G.1; Corollary 9.16: Gauss sum G(q); Smith 1876: determinant Exercise 28; AM-GM: kernel inequality (G.4), Exercise 33.
[p. 451-454] Orthonormal expansion: Bessel (G.5),(G.6); Corollary G.11: relation to Gram spectral radius (printed normalization noted); Cauchy, square expansion: Theorem G.12; AM-GM: G.13.
[p. 454-457] Theorem G.1: coordinate proof G.12 in Exercise 1, converse Exercise 2; Halász: Exercise 3; Selberg (unpublished), cf. Bombieri 1971: weighted Bessel bound Exercise 4.

[p. 457-460] Exercise G.2.1.18: classical Hilbert inequalities (G.12),(G.13); G.1 duality, G.11 normal spectral radius: G.14; Cauchy, partial fractions, eigenvector cancellation, ζ(2)=π^2/6: (G.16).
[p. 461-462] Weierstrass sine product and logarithmic derivative: (G.24); G.14: G.15 via shifted arrays and Cesàro averaging.
[p. 463-467] Convexity, disjoint spacing intervals, partial fractions and integral bounds: G.17–G.19; [p. 467-470] G.11, (G.31),(G.32),(G.33), Cauchy and eigenvector cancellation: G.16; [p. 471] G.15,G.16: weighted trigonometric G.20; G.15: cotangent exercise.
[p. 471-472] H-T10 Hellinger–Toeplitz 1910: G.1 and infinite matrices; FR13 F. Riesz 1913, MR27 M. Riesz 1927: Exercise G.1.1.8; IS09 Schur 1909: G.9; Exercise G.2.1(19): sharp Toeplitz bound; IS21 Schur 1921, EL58 Landau 1958 pp.207–212: Schur matrix and Gauss sums; PM80 Morton 1980: eigenvectors; FB69 Balatoni 1969: Smith matrix eigenvalue bounds; RPB41 Boas 1941, RB44 Bellman 1944, Rényi 1949a–1959, HH58 Heilbronn 1958: generalized Bessel; Exercise G.3.1(3) Halász estimate; G.1,G.12: equivalence.
[p. 472-473] Hardy–Littlewood–Pólya 1952 pp.213,235–236, §8.12 Ch.IX Appendix III: Hilbert/Schur proofs of (G.12),(G.13); IS11 Schur 1911: optimal constants; Selberg (unpublished communication): G.14,G.16 and G.15 argument; AS91b Selberg 1991 pp.220–225: alternate G.14 proof; EP84 Preissmann 1984: 4π/3 in (G.27); WY23 Yangjit 2023: lower bound in (G.46); XJL05 Li 2005, P-L13 Preissmann–Lévêque 2013: weighted Hilbert constants; M-Vaa98 Montgomery–Vaaler 1998: (G.47).
[p. 477-480] Euclidean nearest-point separation: H.1,H.2; JF02 Farkas 1902: H.3; H.3 with slack variables: H.4; H.4 with objective constraint: H.5. H.5: dual optimal bounds in H.2.
[p. 484-485] USA Mathematical Olympiad 2011 Problem 6: H.2.1, quadratic weight and equality construction.
[p. 485-486] JBJF26 Fourier 1826, D&E73 Dantzig–Eaves 1973, HPW86 Williams 1986: elimination; JF02 Farkas 1902: alternatives; dlVP11 de la Vallée Poussin 1911, RWF06 Farebrother 2006: minimax iteration; vN&M44 von Neumann–Morgenstern 1944: game formulation; GKT51 Gale–Kuhn–Tucker 1951: duality; NZS70 Zadeh 1970: slow simplex examples; Shor 1970, LK79 Khachiyan 1979: ellipsoid and polynomial time; NKK84 Karmarkar 1984: projection/scaling; CC&R20 Chakraborty–Chandru–Rao 2020: algorithm discussion. JM11,JM15a Merlin 1911,1915: early sifting weights; AS71 Selberg 1971: optimal bounds via supporting planes, motivation for H.2.

