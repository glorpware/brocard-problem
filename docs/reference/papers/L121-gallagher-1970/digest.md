L121 | pp 1-11 of 11 | done

# A Large Sieve Density Estimate near σ = 1

## Results
[p. 1] For the zero count N_χ(α,T) below, previous estimates are:

(1) sum_(χ mod q) N_χ(α,T) << T^(c(1-α)) for T >= q (Fogels [5]).

(2) sum_(q<=Q) sum*_χ N_χ(α,T) << (Q^2 T)^(c(1-α)) log^b(QT) (Jutila [7], Montgomery [12,13]).

(3) sum_(χ mod q) N_χ(α,T) << (qT)^(c(1-α)) log^b(qT).

Montgomery obtains c = 5/2 in (2),(3). The log-free hybrid estimate of this paper is

(4) sum_(q<=T) sum*_χ N_χ(α,T) << T^(c(1-α)), T >= 1.

[p. 2] Its application, in the absence of a Siegel zero, is

(5) sum_(1<q<=Q) sum*_χ |sum_(x<p<=x+h) χ(p) log p| << h exp(-a log x/log Q),

(6) x/Q <= h <= x, exp((log x)^(1/2)) <= Q <= x^b,

for certain positive constants a,b. With a Siegel zero, one term is modified and the bound can be reduced (Theorem 7).

### 1. Mean values of exponential sums
[p. 2] Let S(t) be the absolutely convergent exponential sum (7). Frequencies ν are an arbitrary sequence of real numbers, c(ν) complex.

Lemma 1. Let δ = θ/T, 0 < θ < 1. Then

(8) int_(-T)^T |S(t)|^2 dt <<_θ int_(-inf)^inf |δ^(-1) sum_(x<ν<=x+δ) c(ν)|^2 dx.

[p. 3] Theorem 1. For the absolutely convergent Dirichlet series (9),

(10) int_(-T)^T |S(t)|^2 dt << T^2 int_0^inf |sum_(y<n<=yτ) a_n|^2 dy/y, with τ = e^(1/T).

Lemma 2. We have

(12) sum_(χ mod q) |sum_(y<n<=y+z) a_n χ(n)|^2 <= (q+z) sum_(y<n<=y+z) |a_n|^2.

Theorem 2. For T >= 1,

(13) sum_(χ mod q) int_(-T)^T |S(χ,t)|^2 dt << sum_n (qT+n)|a_n|^2.

[p. 4] Lemma 3. We have

(14) sum_(q<=Q) sum*_χ |sum_(y<n<=y+z) a_n χ(n)|^2 << (Q^2+z) sum_(y<n<=y+z) |a_n|^2.

Theorem 3. For T >= 1,

(15) sum_(q<=Q) sum*_χ int_(-T)^T |S(χ,t)|^2 dt << sum_n (Q^2 T+n)|a_n|^2.

Theorem 4. Assume a_n = 0 if n has any prime factor <= Q. Then for T >= 1,

(16) sum_(q<=Q) log(Q/q) sum*_χ int_(-T)^T |S(χ,t)|^2 dt << sum_n (Q^2 T+n)|a_n|^2.

Lemma 4. With the same assumption as in Theorem 4,

(17) sum_(q<=Q) log(Q/q) sum*_χ |sum_(y<n<=y+z) a_n χ(n)|^2 << (Q^2+z) sum_(y<n<=y+z) |a_n|^2.

### 2. Turán's zero-detecting method
[p. 5] Let L(s,χ) have modulus <= T, w = 1+iv, |v| <= T; if χ = χ_0, assume also |v| >= 2. Put ℒ = log T.

Theorem 5. If L(s,χ) has a zero in |s-w| <= r, with ℒ^(-1) <= r <= r_0, then for each x >= T^A,

(20) int_x^(x^B) |S_(x,y)(χ,v)| dy/y >> x^(-Cr) log^2 x.

Here r_0,A,B,C,D,... are certain positive constants.

### 3. Proof of the density estimate
[p. 7] Theorem 6. We have

(24) sum_(q<=T) sum*_χ N_χ(α,T) << T^(c(1-α)).

The range T >= 1 is given in (4).

### 4. Application of the density estimate
[p. 9] Theorem 7. We have

(29) sum_(q<=Q) sum*_χ |sum_(x<p<=x+h) χ(p) log p| << h exp(-a log x/log Q),

provided x/Q <= h <= x and exp((log x)^(1/2)) <= Q <= x^b. The q = 1 expression inside the absolute value must be read as sum_(x<p<=x+h) log p - h. If there is an exceptional zero 1-δ of L(s,χ'), with δ log Q <= d, the corresponding expression must be read as sum_(x<p<=x+h) χ'(p) log p + h ξ^(-δ), for some ξ ∈ [x,x+h]. In the latter case the right side may be reduced, e.g. by a factor (δ log Q)^2.

## Notation
[p. 1] s = σ+it; N_χ(α,T) counts zeros of L(s,χ) in α <= σ <= 1, |t| <= T; c > 0. sum*_χ denotes primitive Dirichlet characters modulo the outer q (including q = 1, L = ζ). χ_0 principal; φ Euler's totient, μ Möbius, Λ von Mangoldt, p prime, ρ a zero with real part β and imaginary part γ. An interval sum with endpoints u,v denotes u < argument <= v (the paper writes sum_u^v). << and >> are the paper's implied-constant bounds; the subscript θ allows dependence on θ. The paper occasionally suppresses absolute value bars in bounds on complex quantities; those displays are retained and noted below.

[p. 2]

(7) S(t) = sum_ν c(ν)e(νt), e(x) = exp(2πix), absolutely convergent.

[p. 3]

(9) S(t) = sum_n a_n n^(it), absolutely convergent.

(11) S(χ,t) = sum_n a_n χ(n)n^(it).

[p. 5] ℒ = log T, w = 1+iv as in Theorem 5.

(20.a) S_(x,y)(χ,v) = sum_(x<p<=y) χ(p) log p/p^w.

[p. 6] 𝒟 denotes differentiation with respect to s. The prime on a zero sum in (21) restricts it to |ρ-w| <= λ. The kernel p_k(u) is defined in (22).

[p. 8] δ in §4 is the distance from 1 of the exceptional zero (not the smoothing width in Lemma 1); the exceptional character in Theorem 7 is χ'.

## Proofs
[p. 2] ### Lemma 1
- (8)'s right integral = int_(-inf)^inf |C_δ(x)|^2 dx, C_δ(x) = δ^(-1) sum_(|ν-x|<=δ/2) c(ν) <= translate x by δ/2.
- F_δ(x) = δ^(-1) if |x| <= δ/2, 0 otherwise; C_δ(x) = sum_ν c(ν)F_δ(x-ν); Ĉ_δ = S F̂_δ <= Fourier transform.
- C_δ bounded and integrable, hence square-integrable <= absolute convergence of (7).
- (8.a) int_(-inf)^inf |C_δ(x)|^2 dx = int_(-inf)^inf |S(t)F̂_δ(t)|^2 dt <= Plancherel.
- [p. 3] F̂_δ(t) = sin(πδt)/(πδt) >>_θ 1 for |t| <= T <= δT = θ < 1.
- (8) <= (8.a) and the preceding lower bound.

[p. 3] ### Theorem 1
- (9) is (7) with ν = log n/(2π), c(ν) = a_n.
- (10) <= (8) with θ = 1/(2π), log y = 2πx, δ = 1/(2πT) (the frequency interval becomes y < n <= ye^(1/T)).

[p. 3] ### Lemma 2
- (12)'s left side = φ(q) sum_(1<=h<=q,(h,q)=1) |sum_(y<n<=y+z,n≡h mod q) a_n|^2 <= character orthogonality (equality).
- This is <= φ(q) sum_(1<=h<=q,(h,q)=1) (z/q+1) sum_(y<n<=y+z,n≡h mod q) |a_n|^2 <= Schwarz and the number of integers in each class.
- (12) <= φ(q) <= q.

[p. 3] ### Theorem 2
- (13)'s left side << T^2 int_0^inf sum_(χ mod q) |sum_(y<n<=yτ) a_n χ(n)|^2 dy/y <= (10),(11).
- This is << T^2 int_0^inf (q+y(τ-1)) sum_(y<n<=yτ) |a_n|^2 dy/y <= (12) with z = y(τ-1).
- (13.a) Coefficient of |a_n|^2 = T^2 q int_(n/τ)^n dy/y + T^2(τ-1) int_(n/τ)^n dy = Tq + T^2(τ-1)(1-τ^(-1))n << qT+n for T >= 1.
- (13) <= sum over n.

[p. 4] ### Lemma 3
- (14) <= [6], (3) and (5).

[p. 4] ### Theorem 3
- (15) <= proof of (13) with (14) instead of (12), q replaced by Q^2 in (13.a).

[p. 4] ### Theorem 4
- (16) <= proof of (15) with (17) instead of (14); the weighted character sum is inside the integral. The assumption permits use of Lemma 4, due to Bombieri-Davenport [2, Theorem 4].

[p. 4] ### Lemma 4
- (17.a) τ(χ̄)χ(n) = sum_(a=1..q) χ̄(a)e(an/q) for (n,q) = 1; τ(χ̄) defined by n = 1.
- S(χ) = sum_(y<n<=y+z) a_n χ(n), S(α) = sum_(y<n<=y+z) a_n e(nα).
- [p. 5] For q <= Q, τ(χ̄)S(χ) = sum_(a=1..q) χ̄(a)S(a/q) <= (17.a), since the coefficient support has (n,q) = 1. [note: p. 5 prints χ(a) without an evident conjugation bar, whereas p. 4 has χ̄(a); the p. 5 display as printed is τ(χ̄)S(χ) = sum_(a=1..q) χ(a)S(a/q).]
- sum_(χ mod q) |τ(χ̄)S(χ)|^2 = φ(q) sum_(1<=a<=q,(a,q)=1) |S(a/q)|^2 <= orthogonality.
- Bombieri's large sieve for exponential sums [6,(3)] gives

(18) sum_(q<=Q) (1/φ(q)) sum_(χ mod q) |τ(χ̄)S(χ)|^2 << (Q^2+z) sum_(y<n<=y+z) |a_n|^2.

- Let f be conductor of χ, q = fr. Then |τ(χ̄)|^2 = f if r square-free and (r,f) = 1, 0 otherwise <= [4,p.148]. S(χ) = S(ψ), where ψ is the primitive character modulo f inducing χ <= support assumption.
- Left side of (18) equals, on grouping by conductor,

(19) sum_(f<=Q) (f/φ(f)) (sum_(r<=Q/f,(r,f)=1) μ^2(r)/φ(r)) (sum*_(ψ mod f) |S(ψ)|^2).

- (19.a) sum_(r<=x,(r,f)=1) μ^2(r)/φ(r) >= (φ(f)/f) log x <= [11].
- (19) >= left side of (17) <= (19.a) with x = Q/f. Thus (17) <= (18).

[p. 5] ### Theorem 5
- (20.b) Linnik's density lemma [14,p.331]: L has << rℒ zeros in |s-w| <= r if ℒ^(-1) <= r <= 1, in the setting of Theorem 5.
- [p. 6] (20.c) (L'/L)(s,χ) = sum_(|ρ-w|<=1) 1/(s-ρ) + O(ℒ), |s-w| <= 1/2.
- (20.d) (𝒟^k/k!)(L'/L)(s,χ) = (-1)^k sum_(|ρ-w|<=1) 1/(s-ρ)^(k+1) + O(4^k ℒ), |s-w| <= 1/4 <= Cauchy's inequality.
- Choose s = w+r. For r <= λ <= 1, there are << 2^j λℒ terms with 2^j λ < |ρ-w| <= 2^(j+1)λ, each << (2^j λ)^(-(k+1)). [note: the displayed per-term bound is as stated by the author.]
- Contribution of |ρ-w| > λ for k >= 1 is << sum_(j>=0) (2^j λ)^(-k)ℒ << λ^(-k)ℒ <= (20.b) and preceding estimate.
- For ℒ^(-1) <= r <= λ <= 1/4, using 4^k <= λ^(-k),

(21) (𝒟^k/k!)(L'/L)(s,χ) = (-1)^k sum' 1/(s-ρ)^(k+1) + O(λ^(-k)ℒ).

- The primed sum has <= A_1 λℒ zeros by (20.b); min |s-ρ| <= 2r by the assumed zero.
- |sum' 1/(s-ρ)^(k+1)| >= (Dr)^(-(k+1)) for some integer k ∈ [K,2K] provided K >= A_1 λℒ <= Turán's second power-sum theorem [15].
- Choose λ = A_2 Dr, A_2 sufficiently large. For any constant C_0, (Dr)^(-(k+1)) >= C_0(A_2 Dr)^(-k)ℒ if A_2^k >= C_0 Drℒ; this holds for k >= A_1 A_2 Drℒ for large A_2 since rℒ >= 1.
- Hence (𝒟^k/k!)(L'/L)(s,χ) >> (Dr)^(-(k+1)) for some integer k ∈ [K,2K] if K >= Erℒ <= (21) and dominance over the remainder. Require r <= r_0 because λ <= 1/4.
- Expand the logarithmic derivative as a Dirichlet series at s = w+r and rewrite:

(22) sum_n (Λ(n)χ(n)/n^w) p_k(r log n) >> D^(-k)/r, with p_k(u) = e^(-u)u^k/k!.

- [p. 7] (22.a) There are constants B_1,B_2 such that p_k(u) <= (2D)^(-k) for u <= B_1 k, and p_k(u) <= (2D)^(-k)e^(-u/2) for u >= B_2 k <= p_k(vk) <= (v e^(1-v))^k by k! >= (k/e)^k.
- Given x >= T^A with A = B_1 E, put K = B_1^(-1)r log x >= Erℒ. Choose k ∈ [K,2K] satisfying (22) and put B = 2B_2/B_1.
- sum_(n<=x) (Λ(n)χ(n)/n^w)p_k(r log n) << (2D)^(-k) sum_(n<=x) Λ(n)/n << (2D)^(-k)k/r <= (22.a).
- sum_(n>x^B) (Λ(n)χ(n)/n^w)p_k(r log n) << (2D)^(-k) sum_n Λ(n)/n^(1+r/2) << (2D)^(-k)/r <= (22.a).
- For k large enough (ensured by A large enough), remove these tails from (22):

(23) sum_(x<n<=x^B) (Λ(n)χ(n)/n^w)p_k(r log n) >> D^(-k)/r.

- [note: the derivative bound on p. 6, (22), (23) and the two complex tail estimates are printed without modulus bars; they are used as magnitude estimates.]
- Prime powers n = p^ν, ν >= 2, contribute << x^(-1/2) since p_k <= 1; this may be ignored.
- Set S(y) = S_(x,y)(χ,v). Remaining sum = int_x^(x^B) p_k(r log y)dS(y) = p_k(r log x^B) S(x^B) - int_x^(x^B) S(y)p'_k(r log y)r dy/y <= partial summation.
- First term << (2D)^(-k) sum_(n<=x^B) Λ(n)/n << (2D)^(-k)k/r and may be ignored <= (22.a).
- p'_k = p_(k-1)-p_k << 1. Therefore int_x^(x^B) |S(y)| dy/y >> D^(-k)/r^2 >> x^(-Cr) log^2 x <= (23) and k ∈ [K,2K]. This is (20).

[p. 7] ### Theorem 6
- N_χ(α,T) << T log T for q <= T; enough to prove (24) for 1-α sufficiently small.
- [p. 8] Enough to prove for 1-α >> ℒ^(-1) <= left side decreases with α, right side essentially constant for 1-α << ℒ^(-1).
- Ignore boundedly many zeros of ζ(s) (q = 1) in 0 < σ < 1, |t| <= 2 <= right side >= 1.
- Set w = 1+iv, |v| <= T (|v| >= 2 if χ = χ_0), r = 2(1-α), assume ℒ^(-1) <= r <= r_0. Choose x = T^max(A,5).
- If L(s,χ) has a zero in |s-w| <= r, then (20) holds. With c = 4C max(A,5), Schwarz gives

(24.a) T^(c(1-α))ℒ^(-3) int_x^(x^B) |S_(x,y)(χ,v)|^2 dy/y >> 1.

- The disc contains << rℒ zeros by (20.b); each zero ρ = β+iγ with β >= α, |γ| <= T is detected over a v-interval of length >> r in |v| <= T. [note: p. 8 appears to print β = β+iγ rather than ρ = β+iγ.]
- N_χ(α,T) << T^(c(1-α))ℒ^(-2) int_x^(x^B) int_(-T)^T |S_(x,y)(χ,v)|^2 dv dy/y <= integrate (24.a), using multiplicity and length of detection.
- Sum over q <= T and primitive χ, and choose some y ∈ [x,x^B] by averaging over dy/y (total mass (B-1)log x):

(25) sum_(q<=T) sum*_χ N_χ(α,T) << T^(c(1-α))ℒ^(-1) sum_(q<=T) sum*_χ int_(-T)^T |S_(x,y)(χ,v)|^2 dv.

- (25.a) sum_(q<=T^2) log(T^2/q) sum*_χ int_(-T)^T |S_(x,y)(χ,v)|^2 dv << sum_(x<p<=y) (T^5+p) log^2 p/p^2 << ℒ^2 <= Theorem 4 with Q = T^2, since x >= T^5; the sign of the Dirichlet series frequency is immaterial over the symmetric interval.
- The double sum on the right of (25) is << ℒ <= (25.a) and log(T^2/q) >= ℒ for q <= T. Substitute in (25) to obtain (24).

[p. 8] ### Theorem 7: prerequisites
- There is c_1 > 0 such that at most one primitive L-function to modulus <= T has a zero in

(26) σ > 1-c_1/log T, |t| <= T.

- If such an exception exists it is real, simple and unique [4,§§13,14]; denote it 1-δ. As δ log T -> 0, widen (26) to

(27) σ > 1-(c_2/log T) log(ec_1/(δ log T)), |t| <= T,

with 1-δ still the only exception.
- [p. 9] [9] proves (27) for a single modulus. For distinct primitive χ_1,χ_2 mod q_1,q_2 use L(s,χ_0χ_1), L(s,χ_0χ_2), with χ_0 principal mod q_1q_2; (27) follows with c_1,c_2 halved.
- Siegel's estimate [4,§21]:

(28) δ >> T^(-ε), for each ε > 0.

[p. 9] ### Theorem 7: proof
- For q <= T <= x^(1/2), [4,§§17,19] gives

(29.a) sum_(n<=x) χ(n)Λ(n) = δ_χ x - sum_ρ x^ρ/ρ + O(x log^2 x/T),

where δ_χ = 1 if χ = χ_0, 0 otherwise; sum over zeros of L(s,χ) in 0 <= σ <= 1, |t| <= T.
- Terms n = p^ν, ν >= 2, contribute << x^(1/2), absorb into remainder.
- (29.b) ((x+h)^ρ-x^ρ)/ρ = int_x^(x+h) y^(ρ-1) dy << h x^(β-1).
- For Q <= T, sum_(x<p<=x+h) χ(p)log p << h(sum_ρ x^(β-1) + Q^2/T) <= difference of (29.a), (29.b), x/h <= Q, log x <= log^2 Q.
- [p. 10] For q = 1 or χ = χ', the last left expression is modified as in Theorem 7; on the right sum only non-exceptional zeros. Summing over primitive characters gives

(30) sum_(q<=Q) sum*_χ |sum_(x<p<=x+h) χ(p)log p| << h(sum_(q<=Q) sum*_χ sum_ρ x^(β-1) + Q^4/T),

with the same modifications.
- Triple sum = -int_0^1 x^(α-1) d_α(sum_(q<=Q) sum*_χ N_χ(α,T)) = int_0^1 x^(α-1) log x sum sum dα + x^(-1) sum sum N_χ(0,T) <= Stieltjes integration by parts. [note: the second integrand on p. 10 prints only the two summation signs, without N_χ(α,T); the preceding Stieltjes integral supplies the intended zero count. In this calculation the exceptional zero is excluded as specified after (29.b).]
- If T^c <= x^(1/2), this is bounded by int_0^(1-η(T)) x^((α-1)/2) log x dα + x^(-1/2) << x^(-η(T)/2) <= Theorem 6. Here 1-η(T) is the boundary (27) or (26) according as there is an exceptional zero or not.
- Choose T = Q^5 (with Q <= x^b for a sufficiently small positive b to satisfy the restrictions).
- No exceptional zero: parentheses in (30) << exp(-c_3 log x/log Q)+Q^(-1) << exp(-a log x/log Q) <= (26) and (6).
- Exceptional zero: parentheses in (30) << exp(-c_4 (log x/log Q) log(c_5/(δ log Q)))+Q^(-1) <= (27).
- This is << (δ log Q)^(c_6 log x/log Q) + (δ log Q)^2 Q^(-1/2) <= (28).
- This is << (δ log Q)^2 exp(-a log x/log Q) <= the exceptional-zero range δ log Q <= d and the range (6), with the constants chosen as in Theorem 7. Thus (29), including the improved exceptional bound.

## Computations
[p. 1-11] None; all estimates are analytic. No numerical values of the new constants are calculated.

## Remarks
[p. 1] The gain in (4) over (2) is absence of logarithmic factors; the cost is a large value of c [p. 2]. The paper notes that Turán predicted (4) [17,p.150]. Footnote: Jutila, using Turán's power-sum inequality and (14), proved (unpublished) that the number of zeros of all primitive L-functions of moduli <= Q in |s-1| <= r is << Q^(cr), r <= 1.

[p. 4] (13) applies to mean value and density estimates at one modulus; (15) is a continuous analogue of the hybrid sieve [12,Theorem 2]; Jutila [7,§3] uses estimates of the same strength. For irregular a_n, (10) is sharper than (13),(15) because it smooths coefficients before squaring. Fogels' proof of (1) may be simplified by substituting (10) in [5,§§5-7,9] together with Brun-Titchmarsh and Turán's method. (16) is the more precise variant for prime-supported sums. No explicit open question is stated.

## Cites
[p. 10-11] References used for the estimates and arguments above (numbers from the paper).

- [2] Bombieri, Davenport 1968: Theorem 4, weighted prime-support large sieve (17); its proof is reproduced.
- [4] Davenport 1967: Gauss sums for induced characters (p.148); unique possible exceptional zero (§§13,14); explicit formula (§§17,19); Siegel estimate (§21).
- [5] Fogels 1965: (1), and §§5-7,9 for proposed simplification.
- [6] Gallagher 1967: (3),(5) give (14); (3) gives exponential-sum large sieve in (18).
- [7] Jutila 1969: hybrid density estimate (2); hybrid means (§3).
- [9] Knapowski 1962: exceptional-zero repulsion (27) for one modulus.
- [11] van Lint, Richert 1965: lower bound (19.a).
- [12] Montgomery 1969: hybrid estimates; hybrid sieve (Theorem 2).
- [13] Montgomery 1969: hybrid density estimate and exponent c = 5/2.
- [14] Prachar 1957: p.331, Linnik's local zero-density lemma (20.b).
- [15] Sós, Turán 1955: second power-sum theorem used in (21)-(22).
