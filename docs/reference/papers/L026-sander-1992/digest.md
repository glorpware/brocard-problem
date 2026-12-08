L026 | pp 1-20 of 20 | done

# Prime power divisors of binomial coefficients

## Results

[p. 1] **Theorem 1.** Let 0 < ε < 1 and a ∈ N. There exists m_0 = m_0(ε,a) such that for every m >= m_0 and every 0 <= k <= m satisfying

(1) |m-2k| < m^(1-ε),

there exists a prime p > (1/2)*m^(1/(a+1)) with p^a | binom(m,k).

[note: the final inequality in the proof on p. 19 has exponent 1/(J+1), not 1/(a+1), with J > 12a/ε'. The stronger stated bound is not established by that inequality.]

[p. 13] **Theorem 2.** Let 2 <= N <= x^(1/j). Then, under (2)-(3),

sum_(p<=N) e(x*(h_1/p^j_1+...+h_r/p^j_r)) << (N^(1-cΛ(N,xH)) + N^((j+2)/2)*x^(-1/2) + N^(5/6)*H^2)*(log(xH))^(4J).

[p. 14] **Theorem 3.** Let 2 <= P <= x^(1/J), σ = (σ_1,...,σ_J), with 0 < σ_j <= 1 for 1 <= j <= J, and

(3.a) D(σ) = D(σ;P,x) = card{p <= P : {x/p^j} < σ_j (1 <= j <= J)}.

For arbitrary ε > 0,

D(σ) = σ_1*...*σ_J*π(P) + O(P^(1-cΛ(P,x)) + P^((J+2)/2+ε)*x^(-1/2))*(log x)^(4J).

[note: p. 15-17 contain discrepancies in the proof of this estimate, recorded below.]

## Notation

[p. 1-2] p denotes a prime in prime sums, π(x) counts primes <= x, e(x) = exp(2πix) for real x, {x} denotes fractional part. Integer sums use the displayed ranges (positive integers for sums over n,m,p in arithmetic functions).

For positive integer r, real h_i and positive integer j_i (1 <= i <= r):

(2) h = h_1 >= 1, H = max{|h_i| : 1 <= i <= r}.

(3) 1 <= j = j_1 < j_2 < ... < j_r <= J,

where J is positive real (an integer in section 4).

(2.a) Λ(X,Y) = (log X/log Y)^2.

All explicit and implicit constants may depend only on J; positive c may change even within equations or inequalities, e.g. x^(1-c)*log x << x^(1-c).

[p. 8, 10] Λ(n) (one argument) is von Mangoldt's function; μ is the Möbius function; (d_1,d_2) is gcd.

[p. 17] For positive integers m,n and prime p, U_p(m,n) is the number of carries when adding m and n in base p; e(n;p) = max{a >= 0 : p^a | n}.

## Proofs

### 1. Introduction

[p. 1-2] Theorem 1 is stated in Results and proved in section 5 using Theorems 2-3. The exponential sum over primes with phase x*(h_1/p^j_1+...+h_r/p^j_r) and the associated joint fractional-part count (3.a) are its main tools.

### 2. Preliminaries

[p. 2-3] **Lemma 1 [8].** Let N,P and n >= 2 be positive integers, f real with continuous (n+1)th derivative on N <= x <= N+P. Positive constants c_0,c_1,c_2,c_3,c_4 satisfy c_0 < 1, c_1 < 1, c_2+c_4 < c_1. Let t be integer with c_0*n <= t <= n, and integers s_i (1 <= i <= t) satisfy 2 <= s_i <= n. Suppose throughout that interval:

(4) |f^(n+1)(x)/(n+1)!| <= P^(-c_1*(n+1)).

(5) P^(-c_2*s_i) <= |f^(s_i)(x)/s_i!| <= P^(-c_3*s_i) (1 <= i <= t).

Then for each positive integer P_1 <= P, S = sum_(x=N..N+P_1-1) e(f(x)) satisfies |S| <= A*P^(1-γ/n^2) for some positive constants A,γ.

- Imported derivative estimate of Karacuba [8]; no proof supplied.

[p. 3] **Lemma 2.** Let T' > 2, T = T'*h, such that

(6) 0 <= P' < P < T^(1/(j+1)+1/(100*j^3)),

(7) P*(log P)^J > J*H*(3*log T)^J.

Then |sum_(x=P..P+P') e(T'*(h_1/x^j_1+...+h_r/x^j_r))| << P^(1-cΛ(P,T)).

- Without loss of generality assume:

(8) J > 8.

(9) P > (2J)^(150*J^2).

- Apply Lemma 1 with N = P, f(x) = T'*(h_1/x^j_1+...+h_r/x^j_r),

(10) n = floor(100*j^2*log T/log P),

- c_0 = 1/(500*j^5), c_1 = 1-1/(50*j^2), c_2 = 1-1/(25*j^2), c_3 = 1/(20*j^2), c_4 = 1/(60*j^2).

(11) {s_i : 1 <= i <= t} = {s ∈ N : (1+1/(5*j^2))*log T/log P <= s <= (1+1/j)*log T/log P}.

[p. 4]

(12) log T/log P > (1/(j+1)+1/(100*j^3))^(-1).

- (12) <= (6).

- ((1+1/j)-(1+1/(5*j^2)))*log T/log P > 1+1/(3j) > 1 => {s_i} nonempty.
- t >= ((1+1/j)-(1+1/(5*j^2)))*log T/log P-1 > c_0*100*j^2*log T/log P >= c_0*n <= (12),(10).
- 2 <= s_i <= n. Check (4)-(5) using, for x > 0 and m ∈ N,

(13) f^(m)(x)/m! = (-1)^m*T'/m! * sum_(i=1..r) (j_i*(j_i+1)*...*(j_i+m-1)*h_i/x^(j_i+m)).

- P > H <= (7),(6). Hence by (2),(7):

(14) h/P^j >= |h_i|/P^j_i (1 <= i <= r).

- For P = N <= x <= N+P = 2P, |f^(n+1)(x)/(n+1)!| <= J^(n+1)*T'*(|h_1|/P^(j_1+n+1)+...+|h_r|/P^(j_r+n+1)) <= J^(n+1)*T'*r*h/(P^(n+1)*P^j) <= J^(n+2)*T/P^(j+n+1) = P^((n+2)*log J/log P + log T/log P - (j+n+1)) = P^(-c'_1*(n+1)) <= (13),(14),(9).
- c'_1 = 1+j/(n+1)-(n+2)*log J/((n+1)*log P)-log T/((n+1)*log P) > c_1 <= (9),(10); thus (4).
- Similarly for P <= x <= 2P and s ∈ {s_i}, |f^(s)(x)/s!| <= J^(s+1)*T/P^(j+s) = P^(-c'_3*s), where c'_3 = 1+j/s-(s+1)*log J/(s*log P)-log T/(s*log P) > c_3 <= (11); upper bound in (5).

[p. 5] For P <= x <= 2P and s ∈ {s_i}, by (13),(2):

(15) |f^(s)(x)/s!| >= T'*(h/x^(j+s) - (r-1)*binom(J-1+s,s)*H/x^(j_2+s)).

- Weak Stirling bound: (n+1/2)*log n-n+(3/2)*(1-log(3/2)) <= log(n!) <= (n+1/2)*log n-n+1.
- For J-1 < s, Stirling and (8) give

(16) binom(J-1+s,s) < s^(J-1).

- For J-1 >= s, trivially

(17) binom(J-1+s,s) < 4^(J-1).

- Put s_0 = max(s,4). By (15)-(17),(2),(3):

(18) |f^(s)(x)/s!| >= T'/x^(j+s)*(h-J*s_0^(J-1)*H/x^(j_2-j))
     >= T'/(2P)^(j+s)*(h-J*s_0^(J-1)*H/P^(j_2-j))
     >= T'/(2P)^(j+s)*(h-J*s_0^(J-1)*H/P).

- P > 2*J*s_0^J*H <= (7),(11),(12).
- |f^(s)(x)/s!| >= T'*h/(2*(2P)^(j+s)) = P^(-c'_2*s) <= (18).
- c'_2 = (1+j/s)*(1+log 2/log P)+log 2/(s*log P)-log T/(s*log P) <= c_2 <= (11),(9),(12). Hence lower bound in (5).
- Lemma 1 with (10) gives Lemma 2.

[note: (15),(18) use j_2 even though r=1 is allowed; then the original remainder sum has no terms. J is initially real while binomial and factorial estimates are stated in integer notation.]

[p. 6] **Lemma 3.** Let T' > 2, T = T'*h and 0 <= P' < P with

(19) P >= T^(1/(j+1)+1/(100*j^3)),

(20) P > 2*J^3*H.

Then |sum_(x=P..P+P') e(T'*(h_1/x^j_1+...+h_r/x^j_r))| << P^(j+1)/T.

- Use van der Corput's method; f(x) = T'*(h_1/x^j_1+...+h_r/x^j_r). Assume w.l.o.g.

(21) P > (2J)^(200*J^2).

- For x > 0, f'(x) = -T'*(j_1*h_1/x^(j_1+1)+...+j_r*h_r/x^(j_r+1)).
- For P <= x <= 2P, f''(x) = T'*(j_1*(j_1+1)*h_1/x^(j_1+2)+...+j_r*(j_r+1)*h_r/x^(j_r+2)) >= T'/x^(j_2+2)*(j*(j+1)*h*x^(j_2-j)-(r-1)*J*(J+1)*H) >= T'/(2P)^(j_2+2)*(2*h*P-J^3*H) > 0 <= (2),(3),(20).
- f' is increasing. For P <= x <= P+P', |f'(x)| <= T'*J/P*(h_1/P^j_1+...+h_r/P^j_r) <= T'*J*r*h/(P*P^j) <= J^2*T/P^(j+1) < J^2*P^(-1/(100j)) < J^2*(2J)^(-2J/j) <= 1/4 < 1 <= (14),(19),(21). [note: the first right-hand side is printed with signed h_i, although (14) bounds |h_i|.]

[p. 7] By Lemma 4.8 in [15]:

(22) sum_(x=P..P+P') e(T'*(h_1/x^j_1+...+h_r/x^j_r)) = int_P^(P+P') e(T'*(h_1/x^j_1+...+h_r/x^j_r)) dx + O(1).

- f' increasing; on [P,P+P'], -f'(x) >= T'*(j*h/x^(j+1)-(r-1)*J*H/x^(j_2+1)) >= T'/(2P)^(j+1)*(j*h-J^2*H/P^(j_2-j)) >= (1/2)*T'*h/(2P)^(j+1) >= (1/2)*T/(2P)^(j+1) <= (3),(20).
- |int_P^(P+P') e(T'*(h_1/x^j_1+...+h_r/x^j_r)) dx| << P^(j+1)/T <= Lemma 4.2 in [15].
- Combine with (22) to conclude.

[p. 7] **Lemma 4.** Let T' > 2, 0 <= P' < P and

(23) P > J*H*(3*log(T'H))^J.

Then |sum_(x=P..P+P') e(T'*(h_1/x^j_1+...+h_r/x^j_r))| << P^(1-cΛ(P,T'H)) + P^(j+1)/T'.

- If P >= T', trivial.
- If P < T', (23) implies (7),(20). Use Lemma 2 for (6) or Lemma 3 for (19), with T = T'h, h >= 1 and h <= H.

[p. 7-8] **Lemma 5.** Let x > 2. Then

|sum_(m<=M) e(x*(h_1/m^j_1+...+h_r/m^j_r))| << M^(1-cΛ(M,xH)) + M^(j+1)*x^(-1) + H^2*(log(xH))^(2J).

- For M <= J^2*H^2*(3*log(xH))^(2J) trivial. Thus assume

(24) M > J^2*H^2*(3*log(xH))^(2J).

- Let 1/2 <= κ < 1. Split off m <= M^κ and then dyadic blocks M^κ*2^ν <= m < min(M^κ*2^(ν+1),M), ν >= 0, M^κ*2^ν <= M.
- Absolute sum <= M^κ + sum_ν R_ν, where R_ν = |sum_(M^κ*2^ν<=m<min(M^κ*2^(ν+1),M)) e(x*(h_1/m^j_1+...+h_r/m^j_r))|.
- R_ν << (M^κ*2^ν)^(1-cΛ(M^κ*2^ν,xH)) + (M^κ*2^ν)^(j+1)*x^(-1) << 2^ν*M^(κ-cκ^3Λ(M,xH)) + 2^((j+1)*ν)*M^((j+1)*κ)*x^(-1) <= Lemma 4,(24),κ >= 1/2.
- 0 <= ν <= (1-κ)*log M/log 2 => sum_ν 2^ν <= 2*M^(1-κ), sum_ν 2^((j+1)*ν) <= 2^(j+1)*M^((j+1)*(1-κ)).
- For large κ < 1 this yields the lemma. The paper notes that it is nontrivial only for x >= M^j.

[p. 8-10] **Lemma 6.** Let 2 <= M <= M' <= min(2M,N) <= N <= x and B >= 2. Then

T := sum_(M<m<=M') |sum_(B<n<=N/m) Λ(n)*e(x*(h_1/(mn)^j_1+...+h_r/(mn)^j_r))|^2
<< (N^2*M^(-1-cΛ(M,xH)) + N^(j+2)*(Mx)^(-1) + N + N^2*M^(-2)*H)*(log(xH))^(J+2).

- If M <= JH*(3*log(xH))^J, then T <= JH*(3*log(xH))^J*((N/M)*log N)^2 << N^2*M^(-2)*H*(log(xH))^(J+2); done. Assume

(25) M > JH*(3*log(xH))^J.

[p. 9]

- Expand the square, then interchange sums: T = sum_(M<m<=M') sum_(B<n_1<=N/m) sum_(B<n_2<=N/m) Λ(n_1)*Λ(n_2)*e(x*sum_(i=1..r)(h_i/(mn_1)^j_i-h_i/(mn_2)^j_i))
  = sum_(B<n_1<=N/M) sum_(B<n_2<=N/M) Λ(n_1)*Λ(n_2)*sum_(M<m<=M';m<=N/n_1;m<=N/n_2) e(x*(h_1*Δ_1/m^j_1+...+h_r*Δ_r/m^j_r)),
  where Δ_i = 1/n_1^j_i-1/n_2^j_i (1 <= i <= r).

(26) T << (log N)^2*sum_(n_1<=N/M) sum_(n_2<=N/M) |sum_(M<m<=M';m<=N/n_1;m<=N/n_2) e(x*(h_1*Δ_1/m^j_1+...+h_r*Δ_r/m^j_r))|
     << (log N)^2*(N+sum_(0<n_1<n_2<=N/M) |sum_(M<n<=M') e(x*(h_1*Δ_1/m^j_1+...+h_r*Δ_r/m^j_r))|)
     = (log N)^2*(N+T_1), say.

[note: in (26), second line prints n as summation variable but m in the phase, and drops the restrictions m <= N/n_1,N/n_2. The subsequent estimate requires the inner sum to retain its pair-dependent upper endpoint. The original range B < n_1,n_2 ensures n_1 > 1, as used below.]

- For fixed 1 < n_1 < n_2 <= N/M, 0 < Δ_r < ... < Δ_1 <= 1 <= mean value theorem.
- Apply Lemma 4 with T' = xΔ_1, coefficients h_i*Δ_i/Δ_1, first coefficient h_1 unchanged; (25) supplies its size condition.

(27) T_1 = sum_(1<n_1<n_2<=N/M) |sum_(M<m<=M') e(xΔ_1*(h_1/m^j_1 + (h_2*Δ_2/Δ_1)/m^j_2 + ... + (h_r*Δ_r/Δ_1)/m^j_r))|
     << sum_(1<n_1<n_2<=N/M) (M^(1-cΛ(M,xH)) + M^(j+1)*(xΔ_1)^(-1))
     << N^2*M^(-1-cΛ(M,xH)) + M^(j+1)*x^(-1)*sum_(1<n_1<n_2<=N/M) 1/Δ_1.

[note: Lemma 4 requires T' > 2; the case xΔ_1 <= 2 is not explicitly treated in the text.]

- Set Δ_0 = n_2-n_1. For 1 < n_1 < n_2 and 1 <= i <= r, Δ_i = (n_2^j_i-n_1^j_i)/(n_1*n_2)^j_i = Δ_0*(n_2^(j_i-1)+n_2^(j_i-2)*n_1+...+n_2*n_1^(j_i-2)+n_1^(j_i-1))/(n_1*n_2)^j_i >= Δ_0*j_i/n_2^(j_i+1).

[p. 10]

- sum_(1<n_1<n_2<=N/M) 1/Δ_1 = sum_(0<Δ_0<N/M) sum_(1<n_1<n_2<=N/M;n_2-n_1=Δ_0) 1/Δ_1 <= (1/j_1)*sum_(0<Δ_0<N/M) (1/Δ_0)*sum_(0<n_2<=N/M) n_2^(j+1) << (N/M)^(j+2)*log N.
- T_1 << N^2*M^(-1-cΛ(M,xH)) + N^(j+2)*(Mx)^(-1)*log N <= (27).
- Combine with (26).

### 3. Vaughan's identity

[p. 10] **Lemma 7.** Let U >= 2, V >= 2, UV <= N, and f complex-valued with |f(x)| = 1 for real x. Then

sum_(n<=N) Λ(n)*f(n) << V + (log N)*S_1 + S_2,

S_1 = sum_(t<=UV) max_(w>0) |sum_(w<=s<=N/t) f(st)|,

S_2 = sum_(U<m<N/V) sum_(V<n<=N/m) sum_(d<=U;d|m) μ(d)*Λ(n)*f(mn).

- Corollary of Vaughan's identity [16],[17],[2] pp. 138-140; no derivation supplied. [note: the paper prints S_2 without modulus, although S_2 may be complex; its use in an upper bound is in magnitude.]

[p. 10-13] **Lemma 8.** Let x > 0 and 2 <= N <= x^(1/j). Then

sum_(n<=N) Λ(n)*e(x*(h_1/n^j_1+...+h_r/n^j_r)) << (N^(1-cΛ(N,xH)) + N^((j+2)/2)*x^(-1/2) + N^(5/6)*H^2)*(log(xH))^(4J).

[p. 11]

- Apply Lemma 7 with f(n) = e(x*(h_1/n^j_1+...+h_r/n^j_r)).
- Split the m sum of S_2 into M <= m < 2M, giving S_2 << (log N)*max_(U<M<M'<=min(2M,N/V)) |sum_(M<=m<M') (sum_(V<n<=N/m) Λ(n)*f(mn))*(sum_(d<=U;d|m) μ(d))|.
- Cauchy: absolute block sum <= (sum_m |sum_(V<n<=N/m) Λ(n)*f(mn)|^2)^(1/2)*(sum_m (sum_(d<=U;d|m) μ(d))^2)^(1/2) = T_1^(1/2)*T_2^(1/2), with m in the block.
- T_1 << (N^2*M^(-1-cΛ(M,xH))+N^(j+2)*(Mx)^(-1)+N+N^2*M^(-2)*H)*(log(xH))^(J+2) <= Lemma 6.
- T_2 <= sum_(M<=m<M') (sum_(d<=U;d|m) 1)^2 = sum_(d_1<=U) sum_(d_2<=U) sum_(M<=m<M';m≡0 mod d_1;m≡0 mod d_2) 1
  <= 2M*sum_(d_1,d_2<=U) (d_1,d_2)/(d_1*d_2) <= 2M*sum_(b<=U) b*sum_(d_1<=U;b|d_1) sum_(d_2<=U;b|d_2) 1/(d_1*d_2) << M*(log N)^3.

(28) S_2 << (log N)*max_(U<M<=N/V) (T_1*T_2)^(1/2)
     << (log(xH))^((J+7)/2)*max_(U<M<=N/V) (N*M^(-cΛ(M,xH)) + N^((j+2)/2)*x^(-1/2) + (NM)^(1/2) + N*M^(-1/2)*H^(1/2))
     << (N*U^(-cΛ(U,xH)) + N^((j+2)/2)*x^(-1/2) + N*V^(-1/2) + N*U^(-1/2)*H^(1/2))*(log(xH))^(4J).

[p. 12] For S_1 and 1 <= w <= N/t, Lemma 5 gives:

- sum_(w<=s<=N/t) e(x*(h_1/(st)^j_1+...+h_r/(st)^j_r)) = sum_(w<=s<=N/t) e((x/t^j_1)*(h_1/s^j_1 + h_2*t^(j_1-j_2)/s^j_2 + ... + h_r*t^(j_1-j_r)/s^j_r)).

(29) The preceding sum << (N/t)^(1-cΛ(N/t,xH))+(N/t)^(j+1)*(x/t^j)^(-1)+w^(1-cΛ(w,xH))+H^2*(log(xH))^(2J).

- g(y) = y^(1-c'*(log y)^2) increasing for 1 <= y < exp((3c')^(-1/2)).
- W.l.o.g. c <= j^2/3 in (29). Then for N <= x^(1/j), N/t <= (xH)^(1/j) = exp(log(xH)/j) <= exp((3c/(log(xH))^2)^(-1/2)).
- By (29), sum_(w<=s<=N/t) e(x*(h_1/(st)^j_1+...+h_r/(st)^j_r)) << (N/t)^(1-cΛ(N/t,xH))+(N/t)^(j+1)*x^(-1)*t^j+H^2*(log(xH))^(2J) = (N/t)^(1-cΛ(N/t,xH))+N^(j+1)*(xt)^(-1)+H^2*(log(xH))^(2J).
- The same bound holds for max_(w>0) |sum_(w<=s<=N/t) e(x*(h_1/(st)^j_1+...+h_r/(st)^j_r))|.
- S_1 << sum_(t<=UV) ((N/t)^(1-cΛ(N/t,xH))+N^(j+1)*(xt)^(-1)+H^2*(log(xH))^(2J))
  << N^(1-cΛ(N/(UV),xH))*sum_(t<=UV) t^(-1+cΛ(N/(UV),xH)) + N^(j+1)*x^(-1)*sum_(t<=UV) 1/t + UV*H^2*(log(xH))^(2J)
  << N^(1-cΛ(N/(UV),xH))*Λ(N/(UV),xH)^(-1)*(UV)^(cΛ(N/(UV),xH)) + N^(j+1)*x^(-1)*log(UV) + UV*H^2*(log(xH))^(2J).

[p. 13]

- Choose U = V = N^(1/3), N <= x^(1/j). By (28) and Lemma 7 the Λ-weighted sum in Lemma 8 is
  << (N^(1-cΛ(N,xH))*Λ(N,xH)^(-1)+N^(j+1)*x^(-1)+N^(2/3)*H^2)*(log(xH))^(2J+1)
     + N^(1/3) + (N^(1-cΛ(N,xH))+N^((j+2)/2)*x^(-1/2)+N^(5/6)*H^(1/2))*(log(xH))^(4J)
  << (N^(1-cΛ(N,xH))+N^((j+2)/2)*x^(-1/2)+N^(5/6)*H^2)*(log(xH))^(4J).
- This proves Lemma 8.

[p. 13-14] **Theorem 2.** Statement in Results.

- Expand von Mangoldt sum over prime powers: sum_(n<=N) Λ(n)*e(x*(h_1/n^j_1+...+h_r/n^j_r)) = sum_(p,a;p^a<=N) (log p)*e(x*(h_1/p^(a*j_1)+...+h_r/p^(a*j_r))).

(30) The preceding sum = sum_(p<=N) (log p)*e(x*(h_1/p^j_1+...+h_r/p^j_r)) + O(log N*π(sqrt(N)))
     = sum_(p<=N) (log p)*e(x*(h_1/p^j_1+...+h_r/p^j_r)) + O(sqrt(N)) <= Chebyshev [2], p. 55.

- Put h(N) = (N^(1-cΛ(N,xH))+N^((j+2)/2)*x^(-1/2)+N^(5/6)*H^2)*(log(xH))^(4J).
- Partial summation bounds the absolute prime sum of Theorem 2 by |sum_(p<=N) (log p)*e(x*(h_1/p^j_1+...+h_r/p^j_r))|/log N + |int_2^N sum_(p<=t) (log p)*e(x*(h_1/p^j_1+...+h_r/p^j_r)) dt/(t*(log t)^2)|
  << h(N)/log N + int_2^N h(t) dt/(t*(log t)^2) + sqrt(N)/log N <= Lemma 8,(30).
- This is << h(N)+(log(xH))^(4J)*int_2^N t^(-cΛ(t,xH)) dt + (log(xH))^(4J)*x^(-1/2)*int_2^N t^(j/2) dt + H^2*(log(xH))^(4J)*int_2^N t^(-1/6) dt.
- Split first integral at sqrt(N): preceding bound << h(N)+(log(xH))^(4J)*(sqrt(N)+int_(sqrt(N))^N t^(-cΛ(t,xH)) dt)+(N^((j+2)/2)*x^(-1/2)+N^(5/6)*H^2)*(log(xH))^(4J)
  << h(N)+(log(xH))^(4J)*(sqrt(N)+N^(-cΛ(sqrt(N),xH)/2)*N) << h(N), proving Theorem 2.

### 4. Vinogradov's Fourier series method

[p. 14] Fourier approximation ([18], p. 32; [1], Lemma 2.1). Let 0 < Δ < 1/4, J ∈ N, A_j,B_j real (1 <= j <= J), with 0 <= B_j-A_j <= 1-2Δ. There exist 1-periodic ψ_j(z) satisfying

- ψ_j(z) = 1 for A_j <= z <= B_j;
- ψ_j(z) = 0 for B_j+Δ <= z <= 1+A_j-Δ;
- 0 <= ψ_j(z) <= 1 for every z;

and

(31) ψ_j(z) = B_j-A_j+Δ+sum_(m∈Z;m!=0) a_(m,j)*e(mz),

where a_(m,j) ∈ C and for |m| > 0, 1 <= j <= J,

(32) |a_(m,j)| << 1/(m^2*Δ).

- Imported from [18] or [1], no proof supplied.

[p. 15-17] **Theorem 3.** Statement in Results.

[p. 15]

- For vectors A = {A_1,...,A_J}, B = {B_1,...,B_J}, let T(A,B) = card{p <= P : A_j <= {x/p^j} <= B_j (1 <= j <= J)}. In vector arguments Δ denotes (Δ,...,Δ).

(33) T(A,B) <= sum_(p<=P) (sum_(j=1..J) ψ_j(x/p^j)) <= T(A-Δ,B+Δ).

[note: the inner operation in (33) is printed as a sum, whereas a box indicator uses the product and (34),(36) use products. The second inequality as printed does not follow. Periodic wraparound at fractional-part endpoints also needs care.]

- By (31):

(34) prod_(j=1..J) ψ_j(x/p^j) = prod_(j=1..J)(B_j-A_j+Δ) + O(sum_(∅!=Γ⊆{1,...,J}) prod_(j∈Γ)(sum_(m∈Z;m!=0) a_(m,j)*e(mx/p^j))).

- By (32), truncate the Fourier series:

(35) sum_(m∈Z;m!=0) a_(m,j)*e(mx/p^j) = sum_(0<|m|<Δ^(-2)) a_(m,j)*e(mx/p^j) + O(sum_(|m|>=Δ^(-2)) a_(m,j)*e(mx/p^j))
     = sum_(0<|m|<Δ^(-2)) a_(m,j)*e(mn/p^j) + O(sum_(|m|>=Δ^(-2)) 1/(m^2*Δ))
     = sum_(0<|m|<Δ^(-2)) a_(m,j)*e(mx/p^j) + O(Δ).

[note: the middle line of (35) prints mn in place of mx.]

- L denotes the O(...) term in (34). By (35), as printed:
  L = sum_(r=1..J) sum_(1<=j_1<...<j_r<=J) prod_(i=1..r)(sum_(0<|m_i|<Δ^(-2)) a_(m_i,j_i)*e(m_i*x/p^j_i)+O(Δ))
  << sum_(r=1..J) sum_(1<=j_1<...<j_r<=J) sum_(i=1..r)(sum_(0<|m_i|<Δ^(-2)) a_(m_i,j_i)*e(m_i*x/p^j_i))+O(Δ).
- [note: the second line changes the product over i into a sum; the printed relation does not justify the subsequent treatment of joint Fourier frequencies.]
- Since P <= x^(1/J), apply (32),(34), Theorem 2 to obtain

(36) sum_(p<=P) prod_(j=1..J) ψ_j(x/p^j) = sum_(p<=P) prod_(j=1..J)(B_j-A_j+Δ)
     + O(max_(1<=j_1<...<j_r<=J) |sum_(0<|m_1|<Δ^(-2)) ... sum_(0<|m_r|<Δ^(-2)) a_(m_1,j_1)*...*a_(m_r,j_r)*sum_(p<=P) e(x*(m_1/p^j_1+...+m_r/p^j_r))|) + O(PΔ)
     = sum_(p<=P) prod_(j=1..J)(B_j-A_j+Δ)
     + O((P^(1-cΛ(P,xΔ^(-2))) + P^((J+2)/2)*x^(-1/2) + P^(5/6)*Δ^(-4))*(log(xΔ^(-2)))^(4J)*Δ^(-J)),

provided the choice on p. 16 is made.

[p. 16]

- Choose Δ = P^(-γΛ(P,x)), γ = γ(J) > 0 suitable.
- If (log P)^3 << (log x)^2, then P^(1-cΛ(P,x))*(log x)^(4J) >> P; theorem trivial.
- Otherwise assume (log P)^3 >> (log x)^2; for suitable γ, Δ < 1/4 as required.
- For arbitrarily small ε > 0, (36) gives
  sum_(p<=P) prod_(j=1..J) ψ_j(x/p^j) = π(P)*prod_(j=1..J)(B_j-A_j+Δ) + O((P^(1-cΛ(P,x))+P^((J+2)/2+ε)*x^(-1/2)+P^(5/6+ε))*(log x)^(4J))
  = π(P)*prod_(j=1..J)(B_j-A_j+Δ) + O((P^(1-cΛ(P,x))+P^((J+2)/2+ε)*x^(-1/2))*(log x)^(4J)).
- R is the error term of the last equality. The paper invokes (33) to give

(37) T(A,B) <= π(P)*prod_(j=1..J)(B_j-A_j+Δ)+|R|,

(38) T(A-Δ,B+Δ) >= π(P)*prod_(j=1..J)(B_j-A_j+Δ)-|R|.

- Substitute (A-Δ,A) and (B,B+Δ) for (A,B) in (37): T(A-Δ,A) <= (2Δ)^J*π(P)+|R| and T(B,B+Δ) <= (2Δ)^J*π(P)+|R|.
- By (38), the paper writes T(A,B) = T(A-Δ,B+Δ)-T(A-Δ,A)-T(B,B+Δ)
  >= π(P)*prod_(j=1..J)(B_j-A_j+Δ)-3|R|-2*(2Δ)^J*π(P)
  = π(P)*prod_(j=1..J)(B_j-A_j)+O(P^(1-cΛ(P,x)))+O(R)
  = π(P)*prod_(j=1..J)(B_j-A_j)+O(R).
- [note: for J>1 the expanded box minus the two indicated corner boxes does not equal the original box; boundary strips in mixed coordinates are not counted by those corner boxes. Even for J=1, closed intervals overlap at their endpoints. Thus the printed equality and lower bound are not justified. No correction is supplied.]

[p. 17]

- Similarly, (37) gives T(A,B) <= π(P)*prod_(j=1..J)(B_j-A_j)+O(R).
- Combining gives T(A,B) = π(P)*prod_(j=1..J)(B_j-A_j)+O(R).
- Take A_j = 0, B_j = σ_j (1 <= j <= J); the paper concludes D(σ;P,x) = T(A,B), hence Theorem 3.
- [note: D uses strict upper inequalities but T uses non-strict ones. The asserted equality ignores equality at σ_j; moreover, the initial Fourier construction restricts B_j-A_j <= 1-2Δ, while σ_j is allowed to be 1. These endpoint cases are not explicitly treated.]

### 5. Proof of Theorem 1

[p. 17] **Lemma 9 [9], p. 116.** For positive integers m,n and prime p,

e(binom(m+n,m);p) = U_p(m,n).

- Kummer's carry formula; cited without proof.

[p. 17-19] **Theorem 1.** Statement in Results.

- For sufficiently large m, -m/2 < -m^(1-ε) < m-2k < m^(1-ε) < m/2 <= (1). Hence

(39) m < min(4k,4(m-k)).

- For suitable ε' > 0, (1),(39) yield

(40) |m-2k| < (min(k,m-k))^(1-ε').

- Set n = min(k,m-k), d = |m-2k|. Then

(41) binom(2n+d,n) = binom(m,k).

[p. 18]

- Let δ = ε'/3, J ∈ N with J > 12a/ε', K = floor(J/(1+δ)).
- For sufficiently large n, Theorem 3 and the prime number theorem imply that the prime set
  {n^(1/(J+1)) < p < (2n)^(1/(J+1)) : 2/3 < {n/p^j} (K < j <= J), {n/p^K} < 1/2}
  is nonempty. Thus some prime p satisfies:

(42) (1/2)*p^(J+1) < n < p^(J+1).

(43) {n/p^j} > 2/3 (K < j <= J).

(44) {n/p^K} < 1/2.

- Write n = n_J*p^J+n_(J-1)*p^(J-1)+...+n_1*p+n_0, 0 <= n_j < p.
- For K < j <= J, 2/3 < {n/p^j} = (n_(j-1)*p^(j-1)+...+n_0)/p^j <= (43). Hence n_(j-1)/p > 2/3-(p-1)*(1/p^2+...+1/p^j) > 2/3-1/p.
- For p >= 7, n_(j-1) > p/2, i.e.

(45) n_j > p/2 (K <= j < J).

- Likewise (44) implies

(46) n_(K-1) < p/2.

- 0 <= d = |m-2k| < n^(1-ε') < p^((J+1)*(1-ε')) < p^(K-1) <= (40),(42), choice of d,n,J.

[p. 19]

- Expand d = d_(K-2)*p^(K-2)+...+d_0 with integers 0 <= d_j < p.
- By (42),(45),(46), write n = n_J*p^J+...+n_(K-1)*p^(K-1)+...+n_0 and n+d = n'_J*p^J+...+n'_(K-1)*p^(K-1)+...+n'_0, where n_j = n'_j > p/2 (K <= j <= J).
- [note: (45) is only for j < J; (42) gives n/p^J > p/2 but does not by itself ensure floor(n/p^J)>p/2 for odd p. The claimed upper-digit inequality is retained; the J-K digits K,...,J-1 suffice for the stated carry count.]
- e(binom(2n+d,n);p) >= J-K >= a <= Lemma 9 and the preceding digit bounds.
- Therefore p^a | binom(2n+d,n).
- n > m/4 <= definition of n,(39).
- p > (m/4)^(1/(J+1)) >= (1/2)*m^(1/(J+1)) <= (42).
- The paper concludes Theorem 1 by (41).
- [note: the conclusion actually displayed is p > (1/2)*m^(1/(J+1)), whereas the theorem states p > (1/2)*m^(1/(a+1)); J was chosen > 12a/ε', and no step establishes the stronger exponent. This is a discrepancy in the source, not a changed theorem.]

## Computations

[p. 1-20] No numerical computation, search range or runtime reported; all estimates are analytical.

## Remarks

[p. 1-2] Erdős [5] conjectured in 1975 that binom(2n,n) is not square-free for n > 4; Sárközy [14] proved it for sufficiently large n. Erdős-Graham [3] (see also [4],[6]) asked, for every positive integer a, whether some p^a divides binom(2n,n) for sufficiently large n, whether p tends to infinity with n, and whether analogous results hold for binom(2n±d,n) with d not too large. Theorem 1 is presented as an answer to all three questions. The exponential-sum estimate generalizes results in [7],[12].

- The author proposes applying the exponential-sum estimates to Sárközy's [14] method to obtain upper and lower bounds for the highest a-th power dividing binomial coefficients (future paper).
- [p. 8] Lemma 5 is nontrivial only for x >= M^j.

[p. 20] Reference-list continuation only; no further argument.

## Cites

[p. 2-17]

- [1] Baker 1986: Fourier majorant, Lemma 2.1 (p. 14).
- [2] Davenport 1980: Vaughan's identity, pp. 138-140 (Lemma 7); Chebyshev bound, p. 55 (Theorem 2).
- [8] Karacuba 1971: higher-derivative exponential-sum estimate (Lemma 1).
- [9] Kummer 1852: p-adic carry formula, p. 116 (Lemma 9).
- [15] Titchmarsh 1986: Lemmas 4.8 and 4.2, sum-to-integral reduction and first-derivative bound (Lemma 3).
- [16] Vaughan 1977: Vaughan's identity (Lemma 7).
- [17] Vaughan 1977: Vaughan's identity (Lemma 7).
- [18] Vinogradov, The Method of Trigonometrical Sums in the Theory of Numbers (year not given): Fourier approximation, p. 32.
