L083 | pp 1-26 of 26 | done

# Proof of the local REM conjecture for number partitioning I: Constant energy scales

## Results

[p. 3] Assumptions: X_1,...,X_n independent with common probability density ρ and finite second moment τ^2; for some ε>0,

(2.1) int_-inf^inf ρ(x)^(1+ε) dx < inf.

In particular, bounded densities with finite second moment qualify.

[p. 3] **Conjecture 2.1.** X_1,...,X_n i.i.d. uniform on [0,1], α>=0 fixed real, l fixed positive integer; E_r<α<=E_(r+1). Then

(2.3) sqrt(6/π) 2^(n-1) e^(-3α^2/2) (E_(r+1)-α,...,E_(r+l)-α) => (w_1,w_1+w_2,...,w_1+...+w_l)

weakly as n->inf, with w_i i.i.d. exponential of mean 1. Also for all j>i>0, Q_ij converges to standard normal. At α=0 the energy part was proved in [BCP01].

[p. 4] **Theorem 2.2.** Let ρ be a probability density on [-inf,inf] with finite second moment τ^2, satisfying (2.1) for some ε>0; l a fixed positive integer, α a fixed real number. Let X_1,...,X_n be independent with density ρ and E_(r_n)<α<=E_(r_n+1). Then

(2.4) sqrt(2/(πτ^2)) 2^(n-1) e^(-α^2/(2τ^2)) (E_(r_n+1)-α,...,E_(r_n+l)-α) => (w_1,w_1+w_2,...,w_1+...+w_l)

weakly as n->inf, where w_i are i.i.d. exponential with mean 1. For any fixed j>i>0 the rescaled overlap Q_ij converges in distribution to standard normal:

(2.5) lim_(n->inf) P_n(Q_ij>=β) = int_β^inf e^(-x^2/2)/sqrt(2π) dx.

[note: the statement says fixed real α; the proof and Theorem 3.1 take α>=0, as appropriate to the nonnegative energies. Spin representatives must be understood consistently with the sign symmetry; the proof sums over signed configurations.]

[p. 5] **Theorem 3.1.** Under the standing normalized symmetric density assumptions below, let α>=0, m a positive integer, [c_1,d_1],...,[c_m,d_m] non-overlapping intervals (as in the preceding paragraph, d_i>c_i>=0). For ℓ=1,...,m put a_n^ℓ=α+c_ℓ ξ_n, b_n^ℓ=α+d_ℓ ξ_n, ξ_n=sqrt(π/2) 2^(-(n-1)) e^(α^2/2). For any m-tuple (k_1,...,k_m) of positive integers,

(3.2) lim_(n->inf) E[prod_(ℓ=1..m) (Z_n(a_n^ℓ,b_n^ℓ))_(k_ℓ)] = prod_(ℓ=1..m) (d_ℓ-c_ℓ)^(k_ℓ).

Thus N_n(t) converges to a rate-one Poisson process.

## Notation

[p. 1-3] Npp: choose a partition of n numbers into two subsets minimizing the difference in sums. σ∈{-1,+1}^n encodes membership; σ and -σ are one partition. N=2^(n-1), E_1,...,E_N increasing energies, σ^(i) corresponding configurations.

(1.1) E(σ)=|sum_(s=1..n) σ_s X_s|/sqrt(n).

(1.2) q(σ^(i),σ^(j))=(1/n) sum_(s=1..n) σ_s^(i) σ_s^(j).

(1.3) H(σ)=E(σ)^2=(1/n) sum_(ij) X_i X_j σ_i σ_j = -(1/n) sum_(ij) J_ij σ_i σ_j, J_ij=-X_i X_j (mean-field antiferromagnetic Mattis spin glass).

(2.2) Q_ij=(1/sqrt(n)) sum_(s=1..n) σ_s^(r_n+i) σ_s^(r_n+j), j>i>0, E_(r_n)<α<=E_(r_n+1).

P_n and E denote probability and expectation for X_1,...,X_n (subscript n subsequently dropped). τ^2=E[X^2], not necessarily variance before symmetrization.

[p. 5-7] Z_n(a,b)=number of spectrum points in [a,b]; N_n(t)=Z_n(α,α+t ξ_n); (Z)_k=Z(Z-1)...(Z-k+1).

(3.1) ξ_n=sqrt(π/2) 2^(-(n-1)) e^(α^2/2) (τ=1).

t_n^ℓ=(a_n^ℓ+b_n^ℓ)/2, γ_ℓ=d_ℓ-c_ℓ, q_(n,ℓ)=γ_ℓ ξ_n sqrt(n). For one interval omit ℓ. The symbols q_n (Fourier window width) and q(σ,σ') (overlap) differ.

(3.3) rect(x)=1 for -1/2<=x<=1/2, 0 otherwise.

(3.3a) sinc(f)=sin(πf)/(πf) (Fourier transform of rect).

(3.13) ρ̂(f)=E[e^(2πifX)]; ρ̂_n(f)=ρ̂(f)^n, ρ_n the n-fold convolution density.

[p. 11-15] M_u: matrix of u spin rows; δ∈{-1,+1}^u is a column pattern; v_s and n_δ as in (3.28), (3.34). Δ={δ:n_δ>=1}. n_0 solves 1/n_0+1/(1+ε)=1.

## Proofs

### [p. 5] Theorem 2.2 (normalization and proof plan; §3.1)

- Reduce to τ=1 by replacing X_i by τ^(-1)X_i; independently randomize each sign, Y_i=X_i or -X_i each with probability 1/2.
- Y has density ρ_Y(y)=(ρ(y)+ρ(-y))/2 satisfying (2.1) <= Jensen/convexity of |x|^(1+ε). Spectrum unchanged by multiplying the spin coordinates by those same signs; overlap preserved by simultaneous coordinate sign changes.
- Thus assume symmetric ρ and E[X]=0, E[X^2]=1.
- Prove (3.2) for the disjoint rescaled intervals <= convergence of joint factorial moments to those of independent Poisson increments, hence (2.4) by order statistics of the rate-one Poisson process. Prove overlap separately in §3.5.

### [p. 5-7] Integral representation (§3.2, used in Theorem 3.1)

- Count each partition once by half-weighting its two signed representatives:
(3.4) Z_n(a_n^ℓ,b_n^ℓ)=sum_σ I^ℓ(σ).
(3.5) I^ℓ(σ)= (1/2)[rect((sum_s σ_s X_s-t_n^ℓ sqrt(n))/q_(n,ℓ))+rect((sum_s σ_s X_s+t_n^ℓ sqrt(n))/q_(n,ℓ))].
- I^ℓ∈{0,1/2} (a.s.; a boundary has probability zero), I^ℓ(σ)=I^ℓ(-σ).
(3.6) I^ℓ(σ)=I^ℓ(σ)(I^ℓ(σ)+I^ℓ(-σ)).
- Expand falling factorials over distinct partitions, both signs counted in the sum:
(3.7) E[(Z_n(a_n^ℓ,b_n^ℓ))_k]=sum_(±σ^(1) != ... != ±σ^(k)) E[I_k^ℓ(σ^(1),...,σ^(k))].
(3.8) I_k^ℓ=prod_(j=1..k) I^ℓ(σ^(j)).
- For disjoint intervals ℓ!=ℓ', the product of indicators for the same partition vanishes a.s.; k=sum_ℓ k_ℓ, ℓ(j)=1 for j=1,...,k_1, 2 for the next k_2, etc.
(3.9) E[prod_(ℓ=1..m)(Z_n(a_n^ℓ,b_n^ℓ))_(k_ℓ)]=sum_(±σ^(1) != ... != ±σ^(k)) E[I_k(σ^(1),...,σ^(k))].
(3.10) I_k=prod_(j=1..k) I^(ℓ(j))(σ^(j)).
- Fourier inversion of (3.5) gives:
(3.11) I^ℓ(σ)=q_(n,ℓ) int_-inf^inf sinc(f q_(n,ℓ)) cos(2πf t_n^ℓ sqrt(n)) e^(2πif sum_s σ_s X_s) df.
(3.12) E[Z_n(a_n^ℓ,b_n^ℓ)]=q_(n,ℓ) sum_σ E[int_-inf^inf sinc(f q_(n,ℓ)) cos(2πf t_n^ℓ sqrt(n)) e^(2πif sum_s σ_s X_s) df].
- Properties of (3.13) from symmetry, finite second moment and (2.1): (i) for any μ_1>0 some c_1>0 (possibly depends on μ_1) has |ρ̂(f)|<e^(-c_1) for |f|>=μ_1; (ii) for n>=n_0,
(3.14) int_-inf^inf |ρ̂(f)|^n df <= int_-inf^inf |ρ̂(f)|^n_0 df = C_0 < inf.
- (iii) ρ̂(f)->0 as |f|->inf; (iv) some c_2>0 has |ρ̂(f)|<=e^(-c_2 f^2) for |f|<=μ_1, μ_1 sufficiently small.

### [p. 7] Lemma 3.2.

For all n>=1,

(3.15) E[Z_n(a_n,b_n)]=2^n q_n int_-inf^inf sinc(f q_n) cos(2π f t_n sqrt(n)) ρ̂_n(f) df.

Proof:
- For B>0 truncate:
(3.16) Z_n^(<=B)(a_n,b_n)=q_n sum_σ int_-B^B sinc(f q_n) cos(2π f t_n sqrt(n)) e^(2πif sum_s σ_s X_s) df.
(3.17) Z_n^(<=B)(a_n,b_n)=(1/2) sum_σ [f_B((sum_s σ_s X_s-t_n sqrt(n))/q_n)+f_B((sum_s σ_s X_s+t_n sqrt(n))/q_n)].
- f_B inverse transform of truncated sinc tends to rect away from ±1/2, to 1/2 at ±1/2. Finite sum, continuous density => a.s. convergence; bounded convergence:
(3.18) E[Z_n(a_n,b_n)]=lim_(B->inf) E[Z_n^(<=B)(a_n,b_n)].
- Fubini, independence, symmetry σ_s X_s distributed as X_s:
(3.19) E[Z_n^(<=B)]=2^n q_n int_-B^B sinc(f q_n) cos(2π f t_n sqrt(n)) E[e^(2πifX)]^n df=2^n q_n int_-B^B sinc(f q_n) cos(2π f t_n sqrt(n)) ρ̂_n(f) df.
- Hölder, |ρ̂|<=1, (3.14), sinc∈L^(1+ε):
(3.20) int_-B^B |sinc(f q_n) cos(2π f t_n sqrt(n)) ρ̂_n(f)| df <= int_-inf^inf |sinc(f q_n)| |ρ̂(f)| df <= (int |sinc(f q_n)|^(1+ε) df)^(1/(1+ε)) (int |ρ̂(f)|^n_0 df)^(1/n_0)<inf.
- Dominated convergence:
(3.21) E[Z_n]=lim_(B->inf) E[Z_n^(<=B)]=2^n q_n int_-inf^inf sinc(f q_n) cos(2π f t_n sqrt(n)) ρ̂_n(f) df.

### [p. 8] Lemma 3.3.

(3.22) lim_(n->inf) E[Z_n(a_n,b_n)]=γ.

Proof:
- For any ω_n->inf, ω_n/sqrt(n)->0, show
(3.23) E[Z_n]=2^n q_n int_(-ω_n/sqrt(n))^(ω_n/sqrt(n)) cos(2π f α sqrt(n)) ρ̂_n(f) df+o(1).
- For |f|>μ_1, n>n_0, |ρ̂_n(f)|<=|ρ̂(f)|^n_0 e^(-c_1(n-n_0)); integral tail exponentially small <= (i),(3.14).
- On |f|<=μ_1: sinc(f q_n)=1+O((f q_n)^2); t_n sqrt(n)=α sqrt(n)+O(sqrt(n) ξ_n)=α sqrt(n)+O(q_n); cosine becomes cos(2π f α sqrt(n))+O(f q_n). Total error 2^n O(q_n^2)=o(1).
(3.24) E[Z_n]=2^n q_n int_-μ_1^μ_1 cos(2π f α sqrt(n)) ρ̂_n(f) df+o(1).
- Middle tail |int_(μ_1>|f|>ω_n/sqrt(n)) cos(2πfαsqrt(n)) ρ̂_n(f) df| <= int_(|f|>ω_n/sqrt(n)) e^(-c_2 n f^2) df = O(n^(-1/2)e^(-c_2 ω_n^2)); 2^n q_n n^(-1/2)e^(-c_2 ω_n^2)->0, yielding (3.23).
- Finite second moment => ρ̂(f)=1-2π^2(1+o(1))f^2=e^(-2π^2 f^2(1+o(1))) (twice continuously differentiable). For μ_1 small write ρ̂(f)=e^(-2π^2 f^2+g(f)f^2), g(f)->0.
(3.24a) ε_n=sup_(|f|<=log(n)/sqrt(n)) |g(f)|; ω_n=min(log n,ε_n^(-1/3)).
- On |f|<=ω_n/sqrt(n), |n f^2 g(f)|<=ω_n^2 ε_n<=ε_n^(1/3), so ρ̂_n(f)=e^(-2π^2 n f^2)(1+o(1)).
(3.25) 2^n q_n int_(|f|<ω_n/sqrt(n)) cos(2π f α sqrt(n)) ρ̂_n(f) df = 2^n q_n int_(|f|<ω_n/sqrt(n)) cos(2π f α sqrt(n)) e^(-2π^2 n f^2) df + o(2^n q_n) int_(|f|<ω_n/sqrt(n)) e^(-2π^2 n f^2) df = same leading integral+o(2^n q_n n^(-1/2))=same+o(1).
- Extend Gaussian integral to R: omitted tail times 2^n q_n ->0 by same estimate as (3.23).
(3.26) lim E[Z_n]=lim 2^n q_n int_-inf^inf cos(2π f α sqrt(n)) e^(-2π^2 n f^2) df=lim 2^n q_n (2πn)^(-1/2)e^(-α^2/2)=γ.

### [p. 10-11] Lemma 3.4. (§3.4)

Let k be a positive integer and σ^(1),...,σ^(k) linearly independent configurations in {-1,+1}^n. Then

(3.27) E[I_k(σ^(1),...,σ^(k))]=q_n^k int_R^k prod_(s=1..n) ρ̂(v_s) prod_(j=1..k) [sinc(f_j q_n) cos(2π f_j t_n sqrt(n))] df_1...df_k,
(3.28) v_s=sum_(j=1..k) σ_s^(j) f_j, 1<=s<=n.

Proof:
- Products of Fourier inverses (3.11):
(3.29) I_k=q_n^k int_R^k prod_s e^(2πiX_s sum_j σ_s^(j) f_j) prod_j [sinc(f_j q_n) cos(2π f_j t_n sqrt(n))] df_j = same with sum_j σ_s^(j) f_j=v_s.
- As in Lemma 3.2,
(3.30) E[I_k]=lim_(B->inf) E[I_k^(<=B)],
(3.31) I_k^(<=B)=q_n^k int_[-B,B]^k prod_s e^(2πiX_s v_s) prod_j [sinc(f_j q_n) cos(2π f_j t_n sqrt(n))] df_j.
- Fubini on finite box, independence:
(3.32) E[I_k^(<=B)]=q_n^k int_[-B,B]^k prod_s ρ̂(v_s) prod_j [sinc(f_j q_n) cos(2π f_j t_n sqrt(n))] df_j.
- M_k=[σ_s^(j)]_(j<=k,s<=n) has rank k. Relabel columns so first k independent, change from f to (v_1,...,v_k), Jacobian J_k. Hölder, |ρ̂|<=1:
(3.33) int_[-B,B]^k |prod_s ρ̂(v_s) prod_j sinc(f_j q_n) cos(2π f_j t_n sqrt(n))| df_j <= (int_R^k prod_j |sinc(f_j q_n)|^(1+ε) df_j)^(1/(1+ε)) (int_R^k prod_(s=1..k) |ρ̂(v_s)|^n_0 df_j)^(1/n_0) = (int_R^k prod_j |sinc(f_j q_n)|^(1+ε) df_j)^(1/(1+ε)) (J_k int_R^k prod_(s=1..k) |ρ̂(v_s)|^n_0 dv_s)^(1/n_0)<inf.
- Dominated convergence as B->inf => (3.27).

### [p. 12] Typical configurations and Lemma 3.5.

(3.34) n_δ(σ^(1),...,σ^(u))=|{j<=n:(σ_j^(1),...,σ_j^(u))=δ}|, δ∈{-1,+1}^u, u<=k.
(3.35) max_δ |n_δ-n/2^u| <= sqrt(n) λ_n.

Independent uniform rows give E[n_δ]=n2^(-u); deviations controlled by Lemma 3.8. Choose λ_n=log n.

**Lemma 3.5.** Let λ_n=log n, k a positive integer, σ^(1),...,σ^(k) a sequence of configurations of rank k satisfying (3.35). Then

(3.36) 2^(nk) E[I_k(σ^(1),...,σ^(k))]=γ^k+o(1),

with constant implicit in o depending on k.

Proof:
- Estimate (3.27) multiplied by 2^(nk):
(3.37) 2^(nk) q_n^k int_R^k prod_s ρ̂(v_s) prod_j [sinc(f_j q_n) cos(2π f_j t_n sqrt(n))] df_j.
- μ_1,c_1,c_2,ω_n as in Lemma 3.3. If |v_(t_1)|>μ_1 choose pattern δ^1=(σ_(t_1)^(1),...,σ_(t_1)^(k)), extend to k independent patterns δ^j, change f to v_(t_j) (linear forms), Jacobian J_k<=J_max (largest determinant of k by k ±1 matrix).
(3.38) |I_3| = |int_(|v_(t_1)|>μ_1) J_k prod_s ρ̂(v_s) prod_j sinc(f_j q_n) cos(2π f_j t_n sqrt(n)) dv_(t_j)| <= J_max (prod_(j=2..k) int_R |ρ̂(v_(t_j))|^(n_(δ^j)) dv_(t_j)) int_(|v_(t_1)|>μ_1) |ρ̂(v_(t_1))|^(n_(δ^1)) dv_(t_1) <= J_max C_0^(k-1) int_(|v_(t_1)|>μ_1) |ρ̂(v_(t_1))|^(n_(δ^1)) dv_(t_1) <= J_max C_0^k e^(-c_1(n_(δ^1)-n_0)).
- n_(δ^1)=n2^(-k)+o(n), at most 2^k choices; 2^(nk) q_n^k grows polynomially, hence tail exponentially small.
- All patterns occur for large n by (3.35). Triangle inequality and pattern of signs of f_j give
(3.39) sum_(j=1..k)|f_j|=max_(s<=n)|v_s|.
- On max_s |v_s|<=μ_1 all |f_j|<=μ_1; sinc(q_n f_j)=1+O(q_n^2), cos(2πf_j t_n sqrt(n))=cos(2π f_j α sqrt(n))+O(q_n). Error 2^(nk) q_n^k O(q_n) exponentially small.
(3.40) 2^(nk) q_n^k int_[-μ_1,μ_1]^k prod_s ρ̂(v_s) prod_j cos(2π f_j α sqrt(n)) df_j.
[note: (3.40) displays a cube in f, whereas preceding restriction is max_s|v_s|<=μ_1; exterior contributions are exponentially small as in (3.38).]
- Restrict further to all |v_s|<=ω_n/sqrt(n). For the region ω_n/sqrt(n)<=|v_(t_1)|<=μ_1, with other |v_s|<=μ_1, let tilde I_3 be the transformed integral in (3.40) on that region (including J_k, excluding prefactor).
(3.41) |tilde I_3| <= prod_(j=2..k) int_R e^(-n_(δ^j)c_2 v_(t_j)^2) dv_(t_j) * int_(|v_(t_1)|>ω_n/sqrt(n)) e^(-n_(δ^1)c_2 v_(t_1)^2) dv_(t_1) = O(n^(-k/2)e^(-c_2 ω_n^2(n_(δ^1)/n))).
- ω_n->inf, n_(δ^1)/n=2^(-k)+o(1), 2^(nk) q_n^k=O(n^(k/2)), at most 2^k patterns => negligible tail.
- On small region ρ̂(v_s)=exp(-2π^2 v_s^2+o(1/n)), v_δ=sum_j δ_j f_j. Thus prod_s ρ̂(v_s)=prod_δ ρ̂(v_δ)^n_δ=exp(-2π^2 sum_δ n_δ v_δ^2+o(1)).
- With f^2=sum_j f_j^2, sign cancellation gives sum_δ sum_(j_1,j_2) δ_(j_1) f_(j_1) δ_(j_2) f_(j_2)=sum_δ sum_j f_j^2=2^k f^2.
(3.42) |sum_δ n_δ v_δ^2-n f^2|=|sum_δ (n_δ-2^(-k)n)v_δ^2| <= (max_δ |n_δ-2^(-k)n|) sum_δ v_δ^2 <= λ_n 2^k ω_n^2/sqrt(n)=o(1).
- Consequently prod_s ρ̂(v_s)=(1+o(1)) exp(-2π^2 n f^2); (3.37) equals up to o(1)
(3.43) 2^(nk) q_n^k int_(all |v_s|<=ω_n/sqrt(n)) prod_j [exp(-2π^2 n f_j^2) cos(2π f_j α sqrt(n))] df_j.
- Gaussian tail outside same region negligible by estimates like (3.38),(3.41); extend to R^k, use product of integrals as in (3.26):
(3.44) 2^(nk) E[I_k]=2^(nk) q_n^k int_R^k prod_j [exp(-2π^2 n f_j^2) cos(2π f_j t_n sqrt(n))] df_j+o(1)=γ^k+o(1).
[note: (3.44) uses t_n, while (3.43) uses α.]

### [p. 15] Definition 3.6.

Let n_0 satisfy 1/n_0+1/(1+ε)=1, ε from (2.1). Configurations σ^(1),...,σ^(u) have n_0-rank u_0 if the maximum number of linearly independent columns δ∈{-1,+1}^u satisfying

(3.45) n_δ(σ^(1),...,σ^(u))>=n_0

is u_0.

### [p. 15] Lemma 3.7.

Given positive integer u, there is C_u such that for all sets of linearly independent row vectors σ^(1),...,σ^(u)∈{-1,+1}^n of n_0-rank u_0,

(3.46) |E[I_u(σ^(1),...,σ^(u))]|<=C_u q_n^(u_0+(u-u_0)/n_0).

Proof:
- A_δ={i:column i=δ}, Δ={δ:n_δ>=1}. Independent variables
(3.47) tilde Y_δ=sum_(i∈A_δ) Y_i.
- (3.8),(3.5) give
(3.48) I_u=2^(-u) sum_(τ∈{-1,+1}^u) prod_(j=1..u) rect((sum_(δ∈Δ) δ_j tilde Y_δ-τ_j t_n sqrt(n))/q_n).
- Choose independent δ^(1),...,δ^(u)∈Δ with first u_0 satisfying (3.45). Δ_0={δ^(1),...,δ^(u_0)}, Δ_u={δ^(1),...,δ^(u)}; ρ_r=r-fold convolution.
(3.49) E[prod_j rect((sum_(δ∈Δ) δ_j tilde Y_δ-τ_j t_n sqrt(n))/q_n)] = int K_u(y_(Δ minus Δ_0)) prod_(δ∈Δ minus Δ_u) ρ_(n_δ)(y_δ) dy_δ,
where
(3.49a) K_u(y_(Δ minus Δ_0))=int prod_j rect((sum_(δ∈Δ) δ_j y_δ-η_j t_n sqrt(n))/q_n) prod_(δ∈Δ_u) ρ_(n_δ)(y_δ) dy_δ.
[note: the source writes Δ minus Δ_0 in the argument of K_u although the variables outside its integration are Δ minus Δ_u; η_j is written instead of τ_j here.]
- Outer density product integrates to 1 since n_δ>=1.
(3.50) |E[I_u]|<=sup_(y_(Δ minus Δ_0)∈R^(|Δ minus Δ_0|)) K_u(y_(Δ minus Δ_0)).
- α_j=τ_j t_n sqrt(n)-sum_(δ∈Δ minus Δ_u) δ_j y_δ independent of inner integration variables. tilde M_(ji)=δ_j^(i); the rect product restricts to
(3.51) max_(j=1..u)|sum_(i=1..u) M_ji y_(δ^(i))-α_j|<=q_n/2.
- Invertible tilde M; β_i=sum_j (tilde M^(-1))_ij α_j, tilde q_n=||tilde M^(-1)|| q_n (ell_inf->ell_inf operator norm).
(3.52) max_(i=1..u)|y_(δ^(i))-β_i|<=tilde q_n/2.
- Bound by independent box probabilities, n_i=n_(δ^(i)); Fourier inversion:
(3.53) K_u<=int prod_i rect((y_(δ^(i))-β_i)/tilde q_n) prod_(δ∈Δ_u) ρ_(n_δ)(y_δ) dy_δ = prod_i int rect((y-β_i)/tilde q_n) ρ_(n_i)(y) dy = tilde q_n^u prod_i int ρ̂(f)^n_i sinc(q_n f)e^(2πiβ_i f) df.
[note: the final sinc in (3.53) is written q_n rather than tilde q_n, as is the left side in (3.54),(3.55).]
- For i=1,...,u_0, n_i>=n_0:
(3.54) int ρ̂(f)^n_i sinc(q_n f)e^(2πiβ_i f) df <= int |ρ̂(f)^n_0| df=C_0.
- For i=u_0+1,...,u, n_i>=1; Hölder:
(3.55) int ρ̂(f)^n_i sinc(q_n f)e^(2πiβ_i f) df <= int |ρ̂(f)sinc(tilde q_n f)| df <= (int |ρ̂(f)|^n_0 df)^(1/n_0) (int |sinc(tilde q_n f)|^(1+ε) df)^(1/(1+ε))=tilde C_0 tilde q_n^(-1/(1+ε)).
(3.56) tilde C_0=(int |ρ̂(f)|^n_0 df)^(1/n_0) (int |sinc(f)|^(1+ε) df)^(1/(1+ε))<inf, independent of u,u_0,n.
- 1-1/(1+ε)=1/n_0:
(3.57) K_u<=max(C_0,tilde C_0)^u tilde q_n^(u_0+(u-u_0)/n_0).
- Finitely many u-element independent sets of ±1 columns, so tilde q_n/q_n bounded by constant depending only on u:
(3.58) K_u<=C_u q_n^(u_0+(u-u_0)/n_0).
- Apply (3.48)-(3.50).

### [p. 17] Lemma 3.8.

1. Given u<=k linearly independent row vectors σ^(1),...,σ^(u), at most 2^(u(k-u)) choices of σ^(u+1),...,σ^(k) for which M of all k rows has rank u.
2. Given u,n_0, constants c_3=c_3(u,n_0), C_3=C_3(u,n_0) exist such that at most C_3 n^c_3 2^(nu_0) choices of u linearly independent configurations σ^(1),...,σ^(u) with n_0-rank u_0.
3. Let u<inf, c_4=c_4(u)=2^(u+1), λ_n positive with λ_n/sqrt(n)->0 as n->inf. Number of sequences σ^(1),...,σ^(u) violating (3.35) is <=c_4 2^(nu)e^(-λ_n^2/2).
4. Let σ^(1),...,σ^(k) be distinct spin configurations, rank M<k, and σ^(1),...,σ^(u) linearly independent. Then n_δ(σ^(1),...,σ^(u))=0 for at least one δ∈{-1,+1}^u; in particular these u configurations violate (3.35) for sufficiently large n.
5. Given u, arbitrary rows σ^(1),...,σ^(u)∈{-1,+1}^n satisfying (3.35) have
(3.59) q(σ^(a),σ^(b))<=2^u λ_n/sqrt(n) whenever a!=b.
For sufficiently large n, (3.35) therefore implies the u rows are linearly independent.

Proof:
- Statements (1),(3) for λ=log n,(4),(5) from [BCP01] §6: paragraph after (6.10), paragraphs near (6.12), paragraphs near second and third unnumbered equations after (6.12), and bound (6.14), respectively.
- For (3) and general λ_n, n independent trials each with 2^u equally likely outcomes; Chebychev bound as stated in source P(|n_δ-n/2^(-u)|>=sqrt(n)λ_n)<=2e^(-λ_n^2/2); union bound over 2^u patterns => (3).
[note: the proof writes n/2^(-u), whereas (3.35) centers at n/2^u; it calls the exponential bound Chebychev's inequality.]
- (4) first part independent of λ_n; second part follows when λ_n/sqrt(n)->0. Distinct in the factorial-moment sum means distinct up to sign.
- For (5),
(3.60) q(σ^(a),σ^(b))=(1/n)[sum_(δ:δ_a=δ_b) n_δ-sum_(δ:δ_a!=δ_b) n_δ].
- Each sum has 2^(u-1) terms; (3.35) gives (3.59), and λ_n/sqrt(n)->0 yields independence for large n.
- For (2) delete columns with n_δ<n_0; resulting matrix tilde M_u has n-2^u n_0<=n'<=n columns and rank u_0. Choose independent rows and use (1) at fixed n':
(3.61) binom(u,u_0)2^(n'u_0)2^(u_0(u-u_0))<=2^(u+u^2/2)2^(nu_0).
- Insert n-n' columns including their positions:
(3.62) binom(n,n-n')2^((n-n')u)<=(1/(n-n')!) n^(n-n')2^(n-n')<=(1/(n-n')!)n^(n_0 2^u)2^(n_0 2^u).
[note: the middle bound in (3.62) drops u from the power of 2; retained as written.]
- Multiply (3.61),(3.62), sum over n'∈{n-n_0 2^u,...,n} => C_3 n^c_3 2^(nu_0), constants depend only on u,n_0.

### [p. 18] Theorem 3.1 (completion; §3.4.1)

- m=1, λ_n=log n. By Lemma 3.8(3),(5), there are 2^(nk)(1+o(1)) sequences satisfying (3.35), of rank k for large n; Lemma 3.5 => total contribution γ^k+o(1) to (3.7).
- Remaining terms divided into four classes of distinct sequences: (1) rank k, n_0-rank u_0<k violating (3.35); (2) rank k, n_0-rank k violating (3.35); (3) rank u<k containing a linearly independent subsequence tilde σ^(1),...,tilde σ^(u) of n_0-rank u_0<u; (4) rank u<k all independent subsequences have n_0-rank u_0=u.
- By Lemma 3.8(4), class (4) bases violate (3.35). Drop typicality restriction for (1). Bound R_(n,k)^< for rank u<=k containing an independent subsequence of n_0-rank u_0<u, and R_(n,k)^= for rank u<=k all independent subsequences obey (3.35) and have n_0-rank u_0=u.
[note: the source says "obey condition (3.35)" in the definition of R^= although the classes (2),(4) and ensuing bound require violation.]
- For every subsequence of u rows,
(3.63) I_k=prod_(i=1..k) I(σ^(i))<=prod_(i=1..u) I(tilde σ^(i))=I_u,
(3.64) E[I_k]<=E[I_u].
- R^<: Lemma 3.7 gives C_u q_n^(u_0+(u-u_0)/n_0)<=c_5 q_n^u_0 q_n^(1/n_0), c_5=max_(u<=k) C_u. Lemma 3.8(2) counts bases by C_6 n^c_6 2^(nu_0), C_6=max_(u<=k) C_3(u,n_0), c_6=max_(u<=k) c_3(u,n_0); part (1) extends them:
(3.65) R_(n,k)^< <= C_6 c_5 n^c_6 sum_(u_0<u<=k) binom(k,u)2^(u(k-u))(2^n q_n)^u_0 q_n^(1/n_0).
- 2^n q_n=O(sqrt(n)):
(3.66) R_(n,k)^<=O(n^c_7 q_n^(1/n_0)), c_7=c_6+k/2 (implicit constant depends on k,α,γ).
- q_n decays exponentially => R_(n,k)^<=o(1).
- R^=: (3.64), Lemma 3.7 with u_0=u; use Lemma 3.8(3) to count bases, (1) to extend:
(3.67) R_(n,k)^= <= c_5 c_8 sum_(u_0<u<=k) binom(k,u)2^(u(k-u)) e^(-λ_n^2/2)(2^n q_n)^u, c_8=max_(u<=k) c_4(u)=2^(k+1).
[note: summation in (3.67) is printed u_0<u<=k despite u_0=u for R^=.]
(3.68) R_(n,k)^==O(n^(k/2)e^(-λ_n^2/2))=o(1), since e^(-log(n)^2/2) decays faster than any power.
- Hence E[(Z_n)_k]->γ^k.
- General m: same proof of Lemma 3.4, replacing RHS of (3.27) by
(3.69) prod_(ℓ=1..k) q_(n,ℓ)^k_ℓ int_R^k prod_s ρ̂(v_s) prod_j [sinc(f_j q_(n,ℓ(j))) cos(2π f_j t_n^(ℓ(j)) sqrt(n))] df_j.
[note: prefactor product has upper limit k in the source, though intervals indexed by ℓ<=m.]
- Lemma 3.5 with prefactor 2^(nk) prod_j q_(n,ℓ(j)) rather than 2^(nk)q_n^k, same integral after sinc and midpoint approximation:
(3.70) 2^(nk) E[I_k]=prod_j γ_(ℓ(j))+o(1) under Lemma 3.5's conditions.
- Lemma 3.7 with tilde q_n=||tilde M^(-1)|| max_(ℓ=1..m) q_(n,ℓ):
(3.71) |E[I_u]|<=C_u (max_(ℓ=1..m) q_(n,ℓ))^(u_0+(u-u_0)/n_0).
- Bounds (3.66),(3.68) unchanged except constants depend on max_ℓ γ_ℓ rather than γ; combine with (3.9),(3.70) => (3.2), hence energy part of Theorem 2.2.

### [p. 20] Remark 3.9.

Throughout §3.4, α bounded; for [BCMN05] the error bounds extend to growing α with suitable λ_n. Explicit α dependence:

(3.72) R_(n,k)^<=O(n^c_7 e^(kα^2/2) q_n^(1/n_0)),
(3.73) R_(n,k)^==O(n^(k/2)e^(kα^2/2)e^(-λ_n^2/2)),

as long as λ_n=o(sqrt(n)). For α=o(sqrt(n)), q_n decays exponentially, R^<=o(1). Choose α=o(λ_n), λ_n=o(sqrt(n)), e^(-λ_n^2/2) decaying faster than every power of n => R^==o(1). Only Lemmas 3.3,3.5 remain to extend for Theorem 3.1 at growing α; [BCMN05] treats α=o(n^(1/4)).

### [p. 21] Theorem 2.2 (overlap part; §3.5)

- R(β)=int_β^inf e^(-x^2/2)/sqrt(2π) dx; for β∈R, j>i>0 fixed show
(3.74) P(Q_ij>=β)->R(β).
- By (2.4), choose λ_0>0 large, n large so E_(r_n+i), E_(r_n+j) both belong to [α,α+λ_0 ξ_n] with probability near 1. Discretize with η>0, λ_0/η integer; cells [α+(m-1)η ξ_n,α+mη ξ_n], m=1,...,λ_0/η. Poisson convergence makes probability of isolated levels in distinct cells arbitrarily close to one when η small, n large.
[note: the source literally says probability of a collision in the same interval can be made arbitrarily close to one; subsequent argument uses isolated levels.]
- A_ij(β) intersection of overlap>=β and the two energies occupying distinct cells with no other energy in either. Let A_m(σ) be energy of σ in cell m; sum^(β) over distinct pairs σ,tilde σ with rescaled overlap larger than β. Z_n^(ℓ) count points in four consecutive intervals with endpoints α, α+(m_1-1)η ξ_n, α+m_1η ξ_n, α+(m_2-1)η ξ_n, α+m_2η ξ_n; m_1=m_i, m_2=m_j, 0<m_i<m_j<=λ_0/η.
(3.75) P(A_ij(β))=sum_(m_i<m_j) sum^(β)_(σ,tilde σ) P[A_(m_i)(σ) intersect A_(m_j)(tilde σ) intersect {Z_n^(1)=i-1} intersect {Z_n^(2)=1} intersect {Z_n^(3)=j-i-1} intersect {Z_n^(4)=1}].
- With I^ℓ as in (3.5), set
(3.76) (Z_n)_2^(β)=sum^(β)_(σ,tilde σ) I^(2)(σ) I^(4)(tilde σ)
(number of distinct pairs with rescaled overlap at least β in cells 2,4). Writing 1(A) for event indicator,
(3.77) P(A_ij(β))=sum_(m_i<m_j) E[(Z_n)_2^(β) 1(Z_n^(1)=i-1)1(Z_n^(2)=1)1(Z_n^(3)=j-i-1)1(Z_n^(4)=1)].
- N_n(β)=number of distinct pairs with rescaled overlap>=β. Previous section's typical/exceptional bounds and CLT for independent uniform spins:
(3.78) E[(Z_n)_2^(β)]=η^2 2^(-2n) N_n(β)(1+o(1))=η^2 R(β)(1+o(1)).
- Need mixed factorial moments to analyze (3.77):
(3.79) E[(Z_n)_2^(β) (Z_n^(1))_k_1 (Z_n^(2))_k_2 (Z_n^(3))_k_3 (Z_n^(4))_k_4].
- (3.76) and
(3.80) Z_n^(2)=sum_(σ') I^(2)(σ')
may count same configuration, so replace Z_n^(2),Z_n^(4) by Z_n^(2)-1,Z_n^(4)-1:
(3.81) E[(Z_n)_2^(β)(Z_n^(1))_k_1 (Z_n^(2)-1)_k_2 (Z_n^(3))_k_3 (Z_n^(4)-1)_k_4] = sum^(β)_(σ,tilde σ) E[I^(2)(σ) I^(4)(tilde σ)(Z_n^(1))_k_1 (Z_n^(2)-1)_k_2 (Z_n^(3))_k_3 (Z_n^(4)-1)_k_4].
(3.82) I^(2)(σ)(Z_n^(2)-1)_k_2=I^(2)(σ)(Z_n^(2)-1)(Z_n^(2)-2)...(Z_n^(2)-k_2).
- Expand as in (3.7) over k_2 mutually distinct configurations excluding σ (and its negative); analogous for cell 4 excluding tilde σ. Disjoint intervals exclude repeats across cells. Use previous typical/exceptional bounds, now summing only pairs constrained by β:
(3.83) E[(Z_n)_2^(β)(Z_n^(1))_k_1 (Z_n^(2)-1)_k_2 (Z_n^(3))_k_3 (Z_n^(4)-1)_k_4]=η^2 γ_1^k_1 η^k_2 γ_3^k_3 η^k_4 2^(-2n)N_n(β)(1+o(1)),
where γ_1=η(m_1-1), γ_3=η(m_2-m_1-1).
- Define probability distribution μ on the four shifted counts by weighting with (Z_n)_2^(β):
(3.84) μ(Z_n^(1)=i_1,Z_n^(2)-1=i_2,Z_n^(3)=i_3,Z_n^(4)-1=i_4) = E[(Z_n)_2^(β) 1(Z_n^(1)=i_1)1(Z_n^(2)-1=i_2)1(Z_n^(3)=i_3)1(Z_n^(4)-1=i_4)]/E[(Z_n)_2^(β)].
- By (3.78),(3.83) mixed factorial moments converge, giving four independent Poisson variables of rates η,γ_2,η,γ_4 respectively as written in source.
[note: the rates in the prose disagree with (3.83),(3.85), where they are γ_1,η,γ_3,η.]
- Using (3.78) again,
(3.85) E[(Z_n)_2^(β)1(Z_n^(1)=i-1)1(Z_n^(2)-1=0)1(Z_n^(3)=j-i-1)1(Z_n^(4)-1=0)]=η^2 (γ_1^(i-1)/(i-1)!)(γ_3^(j-i-1)/(j-i-1)!) e^(-(2η+γ_1+γ_3)) R(β)(1+o(1)).
- Substitute into (3.77):
(3.86) P(A_ij(β))=K_η(λ_0)R(β)(1+o(1)),
(3.87) K_η(λ_0)=η^2 sum_(m_1<m_2) (((m_1-1)η)^(i-1)/(i-1)!) (((m_2-m_1-1)η)^(j-i-1)/(j-i-1)!) e^(-η m_2).
- Claimed Riemann integral:
(3.88) K(λ_0)=int_0^λ_0 (γ_1^(i-1)/(i-1)!)e^(-γ_1) dγ_1 * int_0^λ_0 (γ_3^(j-i-1)/(j-i-1)!)e^(-γ_3) dγ_3.
[note: with m_2<=λ_0/η, the Riemann domain in (3.87) is triangular, rather than the rectangular domain displayed in (3.88). Both expanding domains give the limit 1 as λ_0->inf.]
- As η->0, K_η(λ_0) approaches the stated integral; K(λ_0)->1 as λ_0->inf. First choose λ_0 sufficiently large, then η sufficiently small, then n sufficiently large. P(A_ij(β)) approximates P(Q_ij>=β) and R(β) arbitrarily well => (3.74).

## Computations

[p. 2,24-25] No new numerical experiment or run parameters in this paper. Prior simulations [GW96] indicated a sharp transition for i.i.d. uniform integer X_i∈{1,...,2^m}, κ=m/n fixed as n,m->inf, at κ=1: exponentially many optimum partitions of energy 0 or 1 versus unique optimum up to symmetry with energy scaling with 2^n (as worded in the source); [Mer98] statistical mechanics, [BCP01] rigorous analysis. [BFM04] numerical evidence for fixed typical energies; growing-energy simulations computationally limited. [BM04] simulations in EA, SK, Potts glasses and TSP, minimum spanning tree and shortest path support local REM; also indicate sharp entropy transition (§4.3). No specific ranges, timings or datasets supplied here.

## Remarks

[p. 4] **Remark 2.3.**
1. τ^2=1/3 for U[0,1], so Theorem 2.2 reduces to Conjecture 2.1.
2. Whether results hold for α growing with n: [BFM04] conjecture extension if α grows slowly enough, lacked simulations due to computational limitations. [BCMN05] will prove it under suitable additional assumptions on ρ provided α=o(n^(1/4)).

[p. 4] Consequences:
- Mattis spin glass via (1.3).
- 1-d Edwards-Anderson: E(σ)=sum_i J_i σ_i σ_(i+1). Set τ_i=σ_i σ_(i+1), boundary σ_(n+1)=1 => E(σ)=sum_i J_i τ_i. Up to sqrt(n), Npp energy is absolute value of EA energy with couplings J_i in place of X_i. Npp range [0,E_max], E_max=θ(sqrt(n)); EA range [-sqrt(n) E_max,sqrt(n) E_max]. Poisson convergence for bounded α>=0 on [sqrt(n)α,sqrt(n)(α+θ(e^(-n)))] or reflection through 0, except intervals containing origin as internal point: positive and negative spectra separately Poisson, related by symmetry.

[p. 24] §4.1 Generalizations: divide {X_1,...,X_n} into q subsets with sums as equal as possible (multi-way partitioning, multiprocessor scheduling [BME03]). For restricted equal cardinality n/q, [BK04] proves energy part at α=0 (near optimum rescaled Poisson process). Full energy and overlap local REM for every α>=0 in unrestricted case, without fixed cardinalities n/q, conjectured in [BFM04], open in paper.

[p. 24] §4.2 Universality (heuristic [BM04]):
(4.1) E(σ)=sum_(i=1..n) σ_i X_i,
σ_i∈{-1,+1} or {0,1}, X_i real in [0,1]. All configurations feasible for Npp and 1-d EA; TSP uses σ_i=1 for a distance in the tour, constrained to valid itinerary; higher-dimensional spin glasses encode satisfied/unsatisfied edges correlated by loops. Exponentially many valid configurations/energies, energy range linear in n => adjacent gaps exponentially small. Least significant bits set precise gaps; σ can control only n most significant bits of energy. Residual entropy of least significant bits hypothesized to give Poisson gaps and full local REM. [BK05] subsequently proves local REM for many spin glasses including EA and SK by abstract Poisson convergence conditions resembling Lemmas 3.5,3.8.

[p. 25] §4.3 Phase transition (heuristic [BM04]): if disorder bit-entropy exceeds configuration entropy, local REM expected. If smaller, gaps multiples of a smallest distance and exponentially many configurations per level. Maximum overlap of configurations of adjacent energy levels expected 0 in high disorder entropy regime, 1-Θ(n^(-1)) if disorder entropy much smaller. Simulations show sharp transition at equality; universality of transition conjectured, proof open. Integer Npp transition rigorously studied in [BCP01].

## Cites

[p. 25-26] Argument-use references only:
- [BCP01] Borgs, Chayes, Pittel 2001: α=0 energy theorem; §6 Fourier/factorial-moment approach and rank, typicality, overlap estimates in Lemma 3.8; rigorous integer partitioning transition.
- [BFM04] Bauke, Franz, Mertens 2004: local REM conjecture (2.3) and overlap, growing-energy conjecture, unrestricted multi-way version.
- [BCMN05] Borgs, Chayes, Mertens, Nair 2005 (in preparation in this source): extension to α=o(n^(1/4)), with additional assumptions.
- [BK04] Bovier, Kurkova 2004: restricted equal-cardinality multi-way partitioning, Poisson convergence near optimum.
- [BK05] Bovier, Kurkova 2005: abstract Poisson convergence/local REM for other spin glasses.
- [BM04] Bauke, Mertens 2004: universality, residual bit-entropy heuristic, simulations, entropy transition conjecture.
- [BME03] Bauke, Mertens, Engel 2003: multiprocessor scheduling.
- [GW96] Gent, Walsh 1996: simulated κ=1 integer partitioning transition.
- [Mer98] Mertens 1998: statistical-mechanical integer partitioning transition.
