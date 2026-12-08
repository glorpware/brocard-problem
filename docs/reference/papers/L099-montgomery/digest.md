L099 | pp 1-66 of 494 | partial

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

## Notation

[p. 7] Volume I notation retained. Symbols used here: e(x)=exp(2πix), E_0(χ)=1 for χ=χ_0 and 0 otherwise; s(x) sawtooth; C(T) continuous period-1 functions; ||α||=min_(n in Z)|α-n| (p. 8), floor(x), ceil(x) as usual. [omitted: front-matter notation for later chapters and appendices not used in this part, pp. 7-8.] Contents, dedication and preface excluded.

[p. 11] Var_[a,b] denotes total variation; ρ=r/θ' in 16.1 proof; M_j is derivative lower bound, A bounds upper/lower ratio; <<_A allows a constant depending on A. Sums over intervals run over integers; dyadic blocks have a<=b<=2a. In §16.2 s=σ+it, τ=|t|+4; τ(χ)=sum_(a=1..q) χ(a)e(a/q) (Gauss sum, distinct from τ); φ is totient, µ Möbius, d(q) divisor count, χ_0 principal character, conj complex conjugate; {x} fractional part, T=R/Z. R=2^r in the r-th derivative estimate.

[p. 35] §16.3: Fhat(k)=int_R F(x)e(-kx)dx; x_0 stationary point of g, q quadratic Taylor polynomial of g at x_0, r(x) remainder (distinct from derivative order r); R_1 endpoint and R_2 Taylor error, E_1,E_2 transformed-sum errors. x_ν solves f'(x_ν)=ν. [p. 43] F also class in Definition 16.1; φ reference function (16.55), k,l exponent pair, A,B operations Theorems 16.23,16.25 (A also derivative ratio bound), λN^(-θ) derivative scale. [p. 50] x(y) inverse of f', g Legendre transform (16.71), ψ reference function (16.74). [p. 57] C_0 Euler's constant, Δ(x) divisor-problem error; [p. 59] R(x) lattice-point error, r(n)=4 sum_(d|n)χ(d).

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

## Remarks

[p. 19] For derivative estimates with implicit A dependence, cut into intervals where A bounded. The second derivative bound can be trivial at either extreme; higher derivatives may improve it. In §16.3 the analytic transformation to the sum over stationary points is developed.
[p. 21] Cauchy and triangle inequality in Lemma 16.8 may discard cancellation. [p. 24] Authors suggest estimating two-dimensional sums sum_(h,n)e(f(h,n)) directly in (16.10) to avoid the final triangle-inequality loss.
[p. 28] In partial summation it is simpler to subtract the main term before integration. No separate open conjecture in these sections.

[p. 54] Longer operation words do not necessarily enlarge convex polygon of exponent pairs; in practice minimize k+l for zeta/divisor estimates; many listed pairs expected to become interior.
[p. 62] Exponent Pair Conjecture: (k,1/2+k) is an exponent pair for every k with 0<k<=1/2.
[p. 63] More recent reductions beyond these methods and their two-dimensional variants use Bombieri–Iwaniec (1986a,b), refined by Iwaniec–Mozzochi (1988), Huxley–Watt (1988), culminating in Huxley (2000,2003): ζ(1/2+it)<<τ^(ϕ+ε), R(x)<<x^(θ+ε), Δ(x)<<x^(θ+ε), with ϕ=32/205=0.1560975609..., θ=131/416=0.3149038461.... Exponent Pair Conjecture implies ϕ=0, θ=1/4, essentially best possible. Lower bound limitations for divisor and Gauss lattice-point problems: Hardy (1916), Soundararajan (2003). These are bounds stated in the source, not a survey of later improvements.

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
