L099 | pp 1-34 of 494 | partial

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

## Notation

[p. 7] Volume I notation retained. Symbols used here: e(x)=exp(2πix), E_0(χ)=1 for χ=χ_0 and 0 otherwise; s(x) sawtooth; C(T) continuous period-1 functions; ||α||=min_(n in Z)|α-n| (p. 8), floor(x), ceil(x) as usual. [omitted: front-matter notation for later chapters and appendices not used in this part, pp. 7-8.] Contents, dedication and preface excluded.

[p. 11] Var_[a,b] denotes total variation; ρ=r/θ' in 16.1 proof; M_j is derivative lower bound, A bounds upper/lower ratio; <<_A allows a constant depending on A. Sums over intervals run over integers; dyadic blocks have a<=b<=2a. In §16.2 s=σ+it, τ=|t|+4; τ(χ)=sum_(a=1..q) χ(a)e(a/q) (Gauss sum, distinct from τ); φ is totient, µ Möbius, d(q) divisor count, χ_0 principal character, conj complex conjugate; {x} fractional part, T=R/Z. R=2^r in the r-th derivative estimate.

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

## Computations

[p. 14] Figure 16.1: parametric Fresnel curve, -7<=t<=7, z(t)=int_0^t exp(iu^2)du; [omitted: graphical rendering, p. 14].
[p. 18] Figure 16.2(a): partial sums of sum_(n=1..800)e(n^2/1600). f'(0)=0, f'(800)=1, f' increasing; ||f'(x)||>=1/50 for 16<=x<=784, hence |sum_(n=16..784)e(n^2/1600)|<=100/π<31.831 (Corollary 16.6). Add trivial bounds 15+16 for endpoints: full modulus <62.831. Exact sum=20+20i (Corollary 9.16). Figure 16.2(b): sum_(n=1..300)e((n/3)^(3/2))=25.56+25.81i. [omitted: graphical rendering of partial sums, p. 18.] No runtime or computation algorithm reported for the figures.

## Remarks

[p. 19] For derivative estimates with implicit A dependence, cut into intervals where A bounded. The second derivative bound can be trivial at either extreme; higher derivatives may improve it. In §16.3 the analytic transformation to the sum over stationary points is developed.
[p. 21] Cauchy and triangle inequality in Lemma 16.8 may discard cancellation. [p. 24] Authors suggest estimating two-dimensional sums sum_(h,n)e(f(h,n)) directly in (16.10) to avoid the final triangle-inequality loss.
[p. 28] In partial summation it is simpler to subtract the main term before integration. No separate open conjecture in these sections.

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
