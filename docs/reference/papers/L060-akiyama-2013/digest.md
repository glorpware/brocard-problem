L060 | pp 1-24 of 24 | done

# On the least common multiple of Lucas subsequences

## Results

[p. 2] Throughout: u_(n+2) = A u_(n+1) + B u_n (n >= 0), u_0 = 0, u_1 != 0, A,B fixed nonzero integers. The roots α,β of X^2 - AX - B are nonzero, α/β is not a root of unity, |α| >= |β|, and κ = log(gcd(A^2,B))/(2 log |α|). The lcm ignores zero terms. Products in the polynomial cases omit a_k = 0.

**Theorem 1.** If a_n = |f(n)| for all n >= 1, where f(X) ∈ Z[X] has at least two distinct roots, then

(2) log |prod_(1<=k<=n, a_k!=0) u_(a_k)| / log lcm[u_(a_1),...,u_(a_n)] = 1/(1-κ) + O(1/log n).

**Theorem 2.** When f(X) = C(aX+b)^m ∈ Z[X] with a > 0 and b coprime (a_n = |f(n)|), then

log |prod_(1<=k<=n, a_k!=0) u_(a_k)| / log lcm[u_(a_1),...,u_(a_n)] = ζ(m+1)/(1-κ) * prod_(p|a)(1-1/p^(m+1)) + O(1/log n).

[p. 6] **Theorem 3.** If a_n = φ(n) for all n >= 1, then log lcm[u_(a_1),...,u_(a_n)] = o(log |u_(a_1)...u_(a_n)|) as n -> inf. The same conclusion holds when a_n = σ(n) for all n >= 1.

[p. 8] **Theorem 4.** If a_n = |b_n|, where (b_n)_(n>=1) is a non-degenerate binary recurrence, then log lcm[u_(a_1),...,u_(a_n)] = (1+o(1)) log |u_(a_1)...u_(a_n)| as n -> inf. In §3.2 the recurrence has nonzero integer coefficients C,D, two roots γ,δ of λ^2-Cλ-D with γ/δ not a root of unity, nonzero algebraic Binet coefficients η,ζ in Q(γ), and |γ| >= |δ|. Omit a possible zero b_k. [note: the conclusion is reproduced as printed; see §3.2 below concerning (8).]

[p. 11] **Theorem 5.** For the second-kind Lucas sequence L_0 = 2, L_1 = A, L_n = α^n+β^n with the above roots,

log |L_1...L_n| / log lcm[L_1,...,L_n] = 3ζ(2)/(4(1-κ)) + O((log n)^5/n).

## Notation

[p. 1] (S) gcd(b_n,b_m) = |b_(gcd(m,n))| (strong divisibility); primitive prime divisors occur first at a given term. μ is the Möbius function; φ the totient; σ the sum of divisors; τ the number of divisors; ω the number of distinct prime factors; ζ(s) the Riemann zeta function (ζ also a Binet coefficient or root of unity in local arguments). p denotes a prime. log natural. O, <<, >> in the usual Landau/Vinogradov sense; o means ratio -> 0; c_i positive computable constants depending on the sequences.

[p. 2] (1) u_n = u_1 (α^n-β^n)/(α-β), n >= 0.

[p. 3] A_1(n), E_1(n): index sum and logarithmic error (4); T = gcd(A^2,B); v_n = T^(-n/2)u_n; A_1 = A/sqrt(T), B_1 = B/T (A_1 without argument is distinct from A_1(n)); α_1 = α/sqrt(T), β_1 = β/sqrt(T); w_n Lehmer numbers (5). S = primes dividing ATu_1, μ_p(m) exponent of p in nonzero integer m. M_1, M_2 lcm factors supported on S and its complement.

[p. 4] Φ_m cyclotomic factor (10); Ψ_m primitive-prime part, δ_m nonprimitive multiplier (11); D_n union of divisors of the indices (14); A_2(n), E_2(n) totient sum and error (16).

[p. 9] D'_n = {d : d | 2a_k, d does not divide a_k for some 1 <= k <= n}; A_3(n) = sum_(d∈D'_n) φ(d).

[p. 10] ρ_f(k) = number of roots of f(x) ≡ 0 (mod k), x mod k (paper writes ρ_f(n) in this definition).

[p. 11-13] Polynomial setup: m >= 1, f(X) = C_0 X^m+...+C_m, C_0 > 0, C = gcd(C_0,...,C_m), g = f/C, C'_i = C_i/C, b_k = |g(k)|. α_0 = α^C, β_0 = β^C, A_0 = α_0+β_0, B_0 = -(αβ)^C, T_0 = gcd(A_0^2,B_0). In §3.4 α_1 = α_0/sqrt(T_0), β_1 = β_0/sqrt(T_0); D_n, A_2, E_2 refer to b_k. c(i) from (26), c_1 = max{c(1),m}, c_2 = c(2); c_3 with |g(k)| <= c_3 k^m for k >= 1; K_n = [n/(log n)^(c_1+1),n], E_n = [1,c_3(log n)^(c_1+1)] (integer arguments in sums). D_(1,n), D_(2,n), D_(3,n) defined afresh in each case.

## Proofs

### §1–2. Generalities (product and lcm reduction)

[p. 1]
- (1.a) lim_(n->inf) log(F_1...F_n)/log lcm(F_1,...,F_n) = π^2/6 for F_0=0, F_1=1, F_(n+2)=F_(n+1)+F_n (n>=0) <= [15].
- Primitive part essentially prod_(d|n) b_(n/d)^μ(d) <= (S), inclusion-exclusion. The subsequences considered need not satisfy (S).

[p. 2]
- |α| > 1; |u_m| = |α|^m |u_1|/|α-β| * |1-(β/α)^m| = exp(m log |α|+O(log(m+1))) <= (1), Baker's method.

[p. 3]
- Evaluate at m=a_k, take logs and sum:
(3) log |u_(a_1)...u_(a_n)| = log |α| sum_(k=1..n) a_k + O(sum_(k=1..n) log(a_k+1)).
(4) A_1(n) = sum_(k=1..n) a_k; E_1(n) = sum_(k=1..n) log(a_k+1).
- v_n = (u_1/sqrt(T)) (α_1^n-β_1^n)/(α_1-β_1); A_1^2,B_1 coprime integers; α_1,β_1 roots of X^2-A_1^2 X-B_1=0 as printed. [note: the coefficient of X is printed A_1^2, inconsistent with the definition of α_1,β_1.]
(5) w_n = (α_1^n-β_1^n)/(α_1-β_1) for n odd; (α_1^n-β_1^n)/(α_1^2-β_1^2) for n even.
(6) u_n = u_1 T^((n-1)/2) w_n for n odd; A u_1 T^(n/2-1) w_n for n even.
- μ_p(w_n) < c_p log n for fixed p <= coprimality of A_1^2,B_1 and p-adic linear forms.
(7) lcm[u_(a_1),...,u_(a_n)] = M_1 M_2.
(8) log M_1 = (log T)/2 * max_(1<=k<=n) a_k + O(E_1(n)); log M_2 = log lcm[w_(a_1),...,w_(a_n)] + O(E_1(n)) <= (6), valuation estimate.
(9) w_n = prod_(d|n) Φ_d(α_1,β_1) <= cyclotomy.

[p. 4]
(10) Φ_m(α_1,β_1) = prod_(1<=k<=m, gcd(k,m)=1)(α_1-exp(2πik/m)β_1), m >= 3; Φ_1=Φ_2=1.
- Ψ_m = largest divisor of Φ_m whose primes divide no Φ_l for 1 <= l <= m (as printed).
(11) Φ_m = δ_m Ψ_m, δ_m | m <= [19, Lemmas 6–8]. [note: l <= m in the definition includes Φ_m itself; the primitive part elsewhere means first occurrence.]
(12) |Φ_m| = prod_(d|m)|α_1^d-β_1^d|^μ(m/d) = prod_(d|m)|α_1|^(d μ(m/d)) |1-(β_1/α_1)^d|^μ(m/d) = exp(log |α_1| φ(m)+O(τ(m) log(m+1))) <= Möbius inversion, Baker's method (cyclotomic product for m >= 3).
(13) log prod_(k=1..n) δ_(a_k) = O(sum_(k=1..n) log(a_k+1)) = O(E_1(n)).
(14) D_n = {d : d | a_k for some 1 <= k <= n}.
(15) log lcm[w_(a_1),...,w_(a_n)] = log prod_(d∈D_n)|Ψ_d(α_1,β_1)| + O(log prod_(k=1..n) δ_(a_k)) = log |α_1| sum_(d∈D_n) φ(d)+O(E_1(n))+O(sum_(d∈D_n) τ(d)log(d+1)) = log |α_1| A_2(n)+O(E_2(n)) <= (9)–(13).
(16) A_2(n) = sum_(d∈D_n) φ(d); E_2(n) = sum_(k=1..n) τ(a_k)^2 log(a_k+1).
- Each a_k contributes at most τ(a_k) distinct d and τ(d)log(d+1) <= τ(a_k)log(a_k+1) <= d | a_k; gives last error in (15). [note: (15) uses δ_(a_k) where (9) includes δ_d for all d | a_k; the displayed bound is retained.] No arithmetic condition on the index sequence used.

### §3.1. Theorem 3

[p. 5]
- a_n <= n^(1+o(1)) => E_1(n),E_2(n) <= n^(1+o(1)).
- A_1(n) = c_a n^2+O(n log n), c_a=3/π^2 for φ, π^2/12 for σ.
- D_(1,n)={d∈D_n: 1<=d<=n/(log n)^(1/4)}; sum_(d∈D_(1,n)) φ(d) <= sum_(d<=n/(log n)^(1/4)) d = O(n^2/(log n)^(1/2)).
- D_(2,n)=D_n minus D_(1,n). If d∈D_(1,n) (as printed), d=φ(u)/v, u<=n, v<=(log n)^(1/4); or d=σ(u)/v, u<=n, v<=c_1(log n)^(1/4) log log n, using σ(u)<=c_1 u log log u for u>=3. [note: the stated membership is D_(1,n), although this is the large-divisor argument for D_(2,n).]
- # distinct values {φ(u)<=n}, {σ(u)<=c_1 n log log n} = O(n/(log n)^(1-ε)) for arbitrarily small fixed ε>0 <= [5] or [9, Theorems 1 and 14].
- #D_(2,n)=O(n log log n/(log n)^(3/4-ε))=O(n/(log n)^(1/2)) by choosing ε=1/10.
- sum_(d∈D_(2,n)) φ(d)<=n #D_(2,n)=O(n^2/(log n)^(1/2)). [note: σ(u) may exceed n, so the displayed bound φ(d)<=n used here is not justified for that case as written.]
- log |u_(a_1)...u_(a_n)| / log lcm[u_(a_1),...,u_(a_n)] >> sqrt(log n) => Theorem 3 <= (3), (8), (15), the two divisor sums.

### §3.2. Theorem 4

[p. 6]
- b_(n+2)=Cb_(n+1)+Db_n, C,D nonzero integers; b_n=ηγ^n+ζδ^n, η,ζ nonzero in K=Q(γ), |γ|>=|δ|, γ/δ not a root of unity.
- A_1(n)=sum_(k=1..n)|b_k|. If b_(k_1)=b_(k_2)=0, k_1<k_2, the homogeneous system for η,ζ with rows (γ^k_i,δ^k_i) has zero determinant => (γ/δ)^(k_2-k_1)=1, impossible. Omit the at most one zero.
(17) A_1(n) >= |b_n| = exp(n log |γ|+O(log n)) <= Baker.
- E_1(n)=exp(o(n)), E_2(n)=exp(o(n)).
- T_1=gcd(C^2,D), γ_1=γ^2/T_1, δ_1=δ^2/T_1; b_n=T_1^floor(n/2) z_n, z_n=η_1 γ_1^floor(n/2)+ζ_1 δ_1^floor(n/2), (η_1,ζ_1)=(η,ζ) for n even and (ηγ,ζδ) for n odd.

[p. 7]
- T (here a finite prime set) comprises primes sitting above prime ideals π of O_K occurring to nonzero exponent in the principal fractional ideals of γ,δ,η,ζ,γ-δ (wording as printed).
- D_(1,n)={d∈D_n:d<=|γ|^(n/2)}; each a_k has a_k^o(1)=exp(o(n)) divisors.
(18) sum_(d∈D_(1,n)) φ(d)=O(n |γ|^(n/2) exp(o(n))) <= |γ|^((1/2+o(1))n).
- D_(2,n)={d∈D_n minus D_(1,n): d|a_i and d|a_j for some 1<=i<j<=n}; a_k=O(|γ|^k) and d>|γ|^(n/2) imply i>=n/2+O(1), j-i<=n/2+O(1).
- d=d_1 d_2 with d_1 supported on T. γ_1,δ_1 coprime => μ_p(c_m)<c(p)log(m+1) for all primes p (as printed, c_m undefined) <= p-adic linear forms; log d_1=(log T_1)n/2+O(log(n+1)). [note: this equality for arbitrary divisor d_1 is not justified as written.]
- d_2|z_i,z_j; η,δ invertible mod d_2; (γ/δ)^i ≡ -ζ/η (mod z_2), (γ/δ)^j ≡ -ζ/η (mod z_2) => (γ/ζ)^(j-i) ≡ 1 (mod z_2) (printed symbols). Thus z_2 divides (γ^s-δ^s)/(γ-δ), s=j-i<=n/2+O(1). [note: z_2 is used instead of d_2 in these congruences, and γ/ζ instead of γ/δ.]
- Each such Lucas term has exp(o(n)) divisors; O(n) possible s.
(19) sum_(d∈D_(2,n)) φ(d) <= n |γ|^(n/2) exp(o(n)) = |γ|^((1/2+o(1))n). [note: the count/bound does not account explicitly for d_1; the preceding argument bounds divisors of a short Lucas term, not their product with d_1.]
- D_(3,n)=D_n minus (D_(1,n) union D_(2,n)); d∈D_(3,n) divides unique a_k=k_d (printed), d>|γ|^(n/2). Each larger divisor of any a_k belongs to D_(2,n) or D_(3,n).

[p. 8]
(20) sum_(d∈D_(3,n)) φ(d)=sum_(k=1..n)a_k+O(n |γ|^(n/2+o(n)) exp(o(n)))=A_1(n)+O(|γ|^(n/2+o(n))) <= sum_(d|m)φ(d)=m, add back small divisors (at most n indices, exp(o(n)) per index, each <= |γ|^(n/2)) and bound repeated large divisors using (19).
- A_2(n)=sum_(k=1..3)sum_(d∈D_(k,n))φ(d)=A_1(n)+O(|γ|^(n/2+o(n)))=(1+o(1))A_1(n) <= (17)–(20).
- Theorem 4 is inferred from this relation in the paper. [note: for general T, (8) includes the max-index term and (15) uses log |α_1| rather than log |α|. The paper does not justify their combination giving the printed conclusion for a general noncoprime outer recurrence.]
- When |γ|>|δ| (the real-root case), |a_n|=|η||γ|^n+O(|δ|^n) for all n>=1 => A_1(n)=|ηγ|/(|γ|-1) * |γ|^n+O(|γ|^(c_2 n)) for any log |δ|/log |γ|<c_2<1.

### §3.3. Theorem 5 (Lucas second kind)

[p. 8]
- u_(2n)/u_n=L_n=α^n+β^n, L_0=2, L_1=A; |L_m|=exp(m log |α|+O(log(m+1))) <= Baker. [12] treats u_(mn)/u_n for m>0; here m=2.
(21) log |L_(a_1)...L_(a_n)|=log |α| A_1(n)+O(E_1(n)).

[p. 9]
(22) L_n=T^((n-1)/2) A w_(2n)/w_n for n odd; A u_1 T^(n/2) w_(2n)/w_n for n even. [note: the even prefactor Au_1 is printed, inconsistent with the ratio of (6) at 2n and n.]
(23) lcm[L_(a_1),...,L_(a_n)]=M_1 M_2 (S-supported and complementary).
(24) log M_1=(log T)/2 * max_(1<=k<=n)a_k+O(E_1(n)); log M_2=log lcm[w_(2a_1)/w_(a_1),...,w_(2a_n)/w_(a_n)]+O(E_1(n)).
- w_(2m)/w_m=δ_(2m)δ_m^(-1) prod_(d|2m, d does not divide m) Ψ_d(α_1,β_1) <= cyclotomy as printed. [note: δ factors for other divisors are not shown.]
- D'_n as above; log lcm[w_(2a_1)/w_(a_1),...,w_(2a_n)/w_(a_n)]=log |α_1| A_3(n)+O(E_2(n)), A_3(n)=sum_(d∈D'_n)φ(d) <= argument of (15).
- a_k=k => A_1(n)=sum_(k<=n)k=n^2/2+O(n), E_1(n)<=sum_(k<=n)log(k+1)=O(n log n); log M_1=(T/2)n+O(E_1(n))=O(n log n) (as printed; (24) has log T); log M_2=log |α_1| A_3(n)+O(E_2(n)); D'_n={2,4,...,2n}.

[p. 10]
- A_3(n)=sum_(d<=2n,d even)φ(d)=sum_(d<=2n)φ(d)-sum_(1<=k<=n)φ(2k-1)=:S_1+S_2 (printed sign convention; S_2 below is positive).
- S_1=(2n)^2/(2ζ(2))+O(n log n)=2n^2/ζ(2)+O(n log n).
- (3.3.a) For f(x)∈Z[x] of degree h with leading coefficient a_h, sum_(k<=n)φ(f(k))=c_f a_h/(h+1) n^(h+1)+O(n^h log n), c_f=sum_(k>=1) μ(k)ρ_f(k)/k^2 <= [18].
- f(x)=2x-1 => ρ_f(k)=1 for odd k, 0 for even k => c_f=sum_(k odd)μ(k)/k^2=prod_(p>=3)(1-1/p^2)=4/(3ζ(2)).
- h=1,a_h=2 => S_2=4n^2/(3ζ(2))+O(n log n) => A_3(n)=(2-4/3)n^2/ζ(2)+O(n log n)=2n^2/(3ζ(2))+O(n log n).
- E_2(n)<=sum_(d<=2n)τ(d)^2 log(d+1)=O(n(log n)^5).
- log lcm[L_1,...,L_n]=log M_1+log M_2=(2 log |α_1|)/(3ζ(2)) n^2+O(n(log n)^5) <= (24).

[p. 11]
- Divide (21) by last estimate: ratio=((log |α|)/2)/((2 log |α_1|)/(3ζ(2)))+O((log n)^5/n)=3ζ(2)/(4(1-κ))+O((log n)^5/n) => Theorem 5.

### §3.4. Polynomial indices (common reductions)

[p. 11]
- f(X)=C_0 X^m+C_1 X^(m-1)+...+C_m∈Z[X], m>=1, C_0>0; omit f(k)=0 (at most m solutions).
- A_1(n)=sum_(1<=k<=n)|f(k)|=C_0/(m+1)n^(m+1)+O(n^m); E_1(n)=sum_(1<=k<=n)log(|f(k)|+1)=O(n log n).
(25) log prod_(1<=k<=n,a_k!=0) u_(a_k) = C_0 log |α|/(m+1)n^(m+1)+O(n^m log n) <= (3). [note: absolute-value signs absent here in the paper.]
- C=gcd(C_0,...,C_m); f=Cg; α_0=α^C, β_0=β^C, v_k=(α_0^k-β_0^k)/(α_0-β_0), k>=0.
- u_(a_k)=(α^f(k)-β^f(k))/(α-β)=(α_0^g(k)-β_0^g(k))/(α_0-β_0) * u_C=v_(g(k))u_C (as printed); replace u_n,a_k by u_C v_n,b_k=|g(k)|. [note: the first displayed fraction omits u_1 and uses signed f(k), unlike (1) and a_k.]

[p. 12]
- Characteristic equation X^2-A_0X-B_0=0, A_0=α^C+β^C=u_(2C)/u_C, B_0=-(αβ)^C=(-1)^(C-1)B^C. Associated Lehmer w_n by (5) with α_1=α_0/sqrt(T_0), β_1=β_0/sqrt(T_0), T_0=gcd(A_0^2,B_0).
- lcm[u_(a_1),...,u_(a_n)]=M_1 M_2, M_1=(log T_0)/2 * max_(1<=k<=n)|g(k)|+O(E_1(n)), M_2=log lcm[w_(b_1),...,w_(b_k)]+O(E_1(n)); M_1=O(n^m log n), M_2=log |α_1| A_2(n)+O(E_2(n)) <= §2, (15). [note: M_1,M_2 on right are logarithms according to (8), and b_k is printed for last index.]
- A_2(n)=sum_(d∈D_n)φ(d); E_2(n)=sum_(k<=n)τ(b_k)^2 log(b_k+1); D_n={d:d|g(k) for k∈[1,n], g(k)!=0}.
(26) sum_(1<=k<=n,g(k)!=0) τ(|g(k)|)^i=O(n(log n)^c(i)) for all positive integers i, c(i) depending on i,g <= van der Corput [20].
- c_1=max{c(1),m}, c_2=c(2); E_2(n)=O(log n sum_(1<=k<=n,g(k)!=0)τ(|g(k)|)^2)=O(n(log n)^(c_2+1)) <= (26).
- D_(1,n)={d∈D_n:d<=n^m/(log n)^(c_1+1)}.

[p. 13]
(27) sum_(d∈D_(1,n))φ(d)<= n^m #D_n/(log n)^(c_1+1) <= n^m/(log n)^(c_1+1) * sum_(1<=k<=n,g(k)!=0) τ(|g(k)|)=O(n^(m+1)/log n) <= (26).
- D_(2,n)={d:d|g(k) for some k<=n/(log n)^(c_1+1), g(k)!=0}.
(28) sum_(d∈D_(2,n))φ(d)<=max_(k<=n/(log n)^(c_1+1))|g(k)| #D_n=O(n^(m+1)/log n).
- |g(k)|<=c_3 k^m for all k>=1; d∈D_n minus (D_(1,n) union D_(2,n)) => d=|g(k)|/e with n/(log n)^(c_1+1)<=k<=n, 1<=e<=c_3(log n)^(c_1+1). For large n, g(k)>0 there; hence d=g(k)/e, k∈K_n, e∈E_n.
- Split into g having at least two distinct roots and g having just one distinct root.

### §3.4.1. Lemma 1

[p. 13] **Lemma 1.** Let f(X)∈C[X] of degree m and let r!=0,s,η be complex numbers with r not a root of unity such that

(29) f(rX+s)=η f(X).

Then f(X)=(aX+b)^m for some complex a,b with as=b(r-1).

- Leading coefficients => η=r^m.
- Induct on m: m=1, f(X)=aX+b, so a(rX+s)+b=r(aX+b) => as=b(r-1). [note: source prints f(rX+s)=f(X) immediately before the correctly r-scaled linear identity.]
- m>=2, differentiate (29) => f'(rX+s)=r^(m-1)f'(X); induction => f'(X)=(aX+b)^(m-1), as=b(r-1).
- f(X)=(aX+b)^m/m+d as printed. [note: the integrated expression is missing a factor 1/a for the derivative just stated.]
- (a(rX+s)+b)^m/m+d=r^m(aX+b)^m/m+r^m d <= (29); a(rX+s)+b=r(aX+b) => d(r^m-1)=0 => d=0 since r not root of unity.
- f(X)=(a_1X+b_1)^m, a_1=a/m^(1/m), b_1=b/m^(1/m).

### Lemma 2

[p. 14] **Lemma 2.** There exists a constant c_4 such that for n>n_0 the number of solutions (k_1,k_2,e_1,e_2)∈K_n^2 × E_n^2 with k_1!=k_2 of

(30) g(k_1)/e_1=g(k_2)/e_2

is at most (log n)^c_4 (in the at-least-two-distinct-roots case of §3.4.1).

- e_1=e_2 => g(k_1)=g(k_2) => k_1=k_2 since g'(k)>0 for k>n/(log n)^(c_1+1) when n large. Hence e_1!=e_2.
- g(X)=C'_0 X^m+...+C'_m, C'_i=C_i/C (i=0,...,m); (C'_0)^(m-1)m^m g(X)=(C'_0 m X+C'_1)^m+h(X), h∈Z[X], deg h<=m-2 <= compare two leading coefficients.
- l(X)=C'_0 m X+C'_1, l_i=l(k_i), i=1,2. From (30), e_2 l_1^m-e_1 l_2^m+e_2 h(k_1)-e_1 h(k_2)=0.
(31) |e_2 l_1^m-e_1 l_2^m|=O(e_1 k_2^(m-2)+e_2 k_1^(m-2))=O(n^(m-2)(log n)^(c_1+1)).
(32) Left side of (31)=prod_(ζ^m=1)|e_1^(1/m) l_1-ζ e_2^(1/m) l_2| (positive real mth roots). [note: e_1,e_2 are interchanged relative to (31).]
(33) |e_1^(1/m)l_1-ζ e_2^(1/m)l_2|>=|Im ζ|e_2^(1/m)l_2 >> n/(log n)^(c_1+1) for nonreal ζ, similarly ζ=-1 for even m.
- Bound all factors except ζ=1 by (33), use (31): |e_1^(1/m)l_1-e_2^(1/m)l_2| << (log n)^c_5/n, c_5=mc_1+m; |α(e_1,e_2)-l_2/l_1| << (log n)^c_5/l_1^2, α(e_1,e_2)=(e_1/e_2)^(1/m).

[p. 15]
- δ=gcd(l_1,l_2), l_1=δm_1,l_2=δm_2.
(34) |α(e_1,e_2)-m_2/m_1| < c_6(log n)^c_5/(δ^2 m_1^2), c_6>0.
- Case δ^2<2c_6(log n)^c_5: O((log n)^(c_5/2)) possible positive δ.
- By Worley [21], (34) implies m_1/m_2=(a p_k+b p_(k-1))/(a q_k+b q_(k-1)) or (a p_(k+1)+b p_(k-1))/(a q_(k+1)+b q_(k-1)), integers k>=1,a>=1,b, a|b|<2c_6(log n)^c_5; p_k/q_k kth convergent of α(e_1,e_2). [note: source prints m_1/m_2 here, whereas (34) approximates by m_2/m_1; second expression also reproduced as printed.]
- max{m_1,m_2}<=n (printed) => k=O(log n) uniformly in e_1,e_2. Counts: O((log n)^(2c_1+2)) pairs (e_1,e_2), O((log n)^(c_5/2)) δ, O((log n)^(2c_5+1)) triples (a,b,k) => O((log n)^(2c_1+2.5c_5+3)) possibilities for (l_1,l_2), hence (k_1,k_2).
- Case δ^2>2c_6(log n)^c_5: |α(e_1,e_2)-m_2/m_1|<1/(2m_1^2). Either α(e_1,e_2)=m_2/m_1 is rational or α(e_1,e_2) irrational and m_2/m_1=p_k/q_k a convergent by Legendre; k=O(log n). [note: equality at the splitting threshold is not discussed; the rational case description is as printed.]
- Fix e_1,e_2,m_1,m_2: m_1/m_2=l_1/l_2=(C'_0 m k_1+C'_1)/(C'_0 m k_2+C'_1) => k_2=r k_1+s, r=m_2/m_1, s=C'_1(m_2-m_1)/(C'_0 m m_1).
- r>0 and r!=1 since otherwise m_1=m_2=1, k_2=k_1; hence r not root of unity.
- (30) => g(r k_1+s)/g(k_1)=η=e_2/e_1. At most m possible k_1 unless g(rX+s)/g(X) identically η; impossible by Lemma 1 since g has >=2 distinct zeros. k_2 then unique.

[p. 16]
- Second case gives O((log n)^(2c_1+3)) solutions. Combine cases => c_4=2c_1+2.5c_5+4=(2.5m+2)c_1+2.5m+4.

### Completion of Theorem 1

[p. 16]
- For d∈D_n minus (D_(1,n) union D_(2,n)), r(d)=# representations d=g(k)/e, k∈K_n,e∈E_n. D_(3,n)={such d:r(d)>1}.
(35) #D_(3,n)=O((log n)^c_4) <= Lemma 2.
(36) g(k)=sum_(e|g(k), e∈E_n)φ(g(k)/e)+O(g(k) sum_(e|g(k), e>c_3(log n)^(c_1+1))1/e) <= sum_(d|m)φ(d)=m, φ(d)<=d.
(37) g(k)=sum_(e|g(k), e∈E_n)φ(g(k)/e)+O(n^m sum_(e|g(k), e>c_3(log n)^(c_1+1))1/e) <= g(k)=O(n^m).
(38) sum_(k∈K_n)g(k)=sum_(d∈D_n minus (D_(1,n) union D_(2,n)))φ(d)+O(n^m (#D_(3,n))^2)+O(n^m sum_(e>c_3(log n)^(c_1+1)) (1/e) sum_(k∈K_n, g(k)≡0 (mod e))1) <= sum (37), count repeated representations. [note: (38) as printed also removes the small-divisor and small-index sets without a separate error for those representations, and bounds repetition using #D_(3,n) rather than the collision count.]
- LHS=sum_(k∈K_n)(C'_0 k^m+O(k^(m-1)))=C'_0 n^(m+1)/(m+1)+O(n^(m+1)/log n).
- First RHS term=A_2(n)-sum_(d∈D_(1,n) union D_(2,n))φ(d)=A_2(n)+O(n^(m+1)/log n) <= (27),(28). Second RHS term=O(n^m(log n)^(2c_4)) <= (35).

[p. 17]
- sum_(k∈K_n,g(k)≡0 (mod e))1=ρ_g(e) floor(#K_n/e)+O(ρ_g(e)) << nρ_g(e)/e if e<=n, ρ_g(e) if e>n <= residue classes.
- Last error in (38) of order S_1+S_2 where S_1=n^(m+1) sum_(c_3(log n)^(c_1+1)<e<=n)ρ_g(e)/e^2; S_2=n^m sum_(e>n,e|g(k) for some k∈K_n)ρ_g(e)/e.
- ρ_g(e)<<m^ω(e) <= Ore–Nagell [16]. [note: bound stated for general g; the section assumes >=2 distinct roots, not that every root is simple.]
- S_1 << n^(m+1)/(log n)^(c_1+1) sum_(e<=n)ρ_g(e)/e << n^(m+1)/(log n)^(c_1+1) sum_(e<=n)m^ω(e)/e; paper equates last expression to n^(m+1)/(log n)^(c_1+1) prod_(p<=n)(1+m/p+m/p^2+...). [note: truncated sum is bounded by the Euler product rather than equal to it.]
- S_1 << n^(m+1)/(log n)^(m+1) exp(sum_(p<=n)m/p+O(1)) << n^(m+1)/(log n)^(c_1+1) exp(m log log n+O(1)) << n^(m+1)/(log n)^(c_1+1-m)=O(n^(m+1)/log n), using c_1>=m. [note: first denominator (log n)^(m+1) in this chain differs from the later (log n)^(c_1+1), as printed.]
- ω(e)=o(log e) => ρ_g(e)<=m^o(log e)=e^o(1) => ρ_g(e)<sqrt(e) for all e>n and n sufficiently large.
- S_2 << n^m sum_(e>n,e|g(k) for some k∈K_n)1/sqrt(e) << n^(m-1/2) sum_(1<=k<=n,g(k)!=0)τ(|g(k)|) << n^(m+1/2)(log n)^(c_1+1)=O(n^(m+1)/log n) <= (26).
- (38) => A_2(n)=C'_0 n^(m+1)/(m+1)+O(n^(m+1)/log n).

[p. 18]
- log lcm[u_(a_1),...,u_(a_n)] = C'_0 log |α_1|/(m+1)n^(m+1)+O(n^(m+1)/log n) <= (15), (26) and common reductions.
- α_1=α_0/sqrt(T_0)=α^C/sqrt(T_0); log prod_(1<=k<=n,a_k!=0)u_(a_k)=C_0 log |α|/(m+1)n^(m+1)+O(n^(m+1)/log n) <= (25).
- Ratio=1/(1-κ_0)+O(1/log n), where κ_0=gcd(A_0^2,B_0)/(2 log |α_0|)=gcd((u_(2C)/u_C)^2,B^C)/(2 log |α|^C) as printed.
- κ_0 independent of C by (5), hence κ_0=κ => Theorem 1. [note: the printed κ_0 formula omits log on the gcd, unlike κ in §1; independence is asserted without details.]

### §3.4.2. Lemma 3

[p. 18] **Lemma 3.** We have g(X)=(aX+b)^m for some coprime integers a>0 and b (in the single-distinct-root case).

- Write g=(aX+b)^m with complex a,b. C'_0=a^m, C'_1=ma^(m-1)b => b/a=C'_1/(mC'_0)∈Q.
- a^m=C'_0>0 => after multiplying (a,b) by a suitable mth root of unity, a=a_1 ρ^(1/m), a_1>0 integer, ρ>0 mth-power-free integer.
- b/a∈Q and b^m=C'_m => b=b_1 ρ^(1/m) with b_1 integer. Thus g=ρ(a_1X+b_1)^m => ρ divides every coefficient, so ρ=1 by primitivity of g. (Coprimality in statement; proof ends with ρ=1.)

### Lemma 4

[p. 18] **Lemma 4.** Every d=g(k)/e∈D_n minus (D_(1,n) union D_(2,n)) can be uniquely represented as d=g(k)/e for some e which is mth-power-free.

- If g(k_1)/e_1=g(k_2)/e_2 with e_i mth-power-free, then e_1/e_2=((ak_1+b)/(ak_2+b))^m <= Lemma 3.
- LHS mth-power-free (in the sense of a reduced ratio of such integers), RHS an mth power => both equal 1 => e_1=e_2, k_1=k_2. [note: argument establishes uniqueness conditional on existence; no existence argument for all d in the arithmetic progression case is provided.]

### Lemma 5

[p. 19] **Lemma 5.** n^m prod_(p|n)(1-1/p^m)=sum_(e|n^m, e mth-power-free)φ(n^m/e).

- Both sides multiplicative (paper describes RHS as convolution of n -> φ(n^m) and the characteristic function of mth-power-free numbers); evaluate n=p^α, α>=1.
- p^((α-1)m)(p^m-1)=sum_(f=0..m-1)φ(p^(αm-f))=sum_(f=0..m-1)(p-1)p^(mα-f-1)=(p-1)p^((α-1)m)(1+p+...+p^(m-1))=p^((α-1)m)(p^m-1).

### Completion of Theorem 2

[p. 19]
- By Lemma 5, replace (36)–(37) with sum_(e|ak+b, μ(e)^2=1) μ(e)((ak+b)/e)^m = sum_(e|g(k),e<c_3(log n)^(c_1+1),e mth-power-free)φ((ak+b)^m/e)+O(n^m sum_(e|g(k),e>c_3(log n)^(c_1+1))1/e).
(39) sum_(k∈K_n)sum_(e|ak+b,μ(e)^2=1)μ(e)((ak+b)/e)^m = sum_(k∈K_n)sum_(e|g(k),e<c_3(log n)^(c_1+1),e mth-power-free)φ((ak+b)^m/e)+O(n^m sum_(k∈K_n)sum_(e|g(k),e>c_3(log n)^(c_1+1))1/e). [note: strict inequalities at the cutoff reproduced as printed.]

[p. 20]
- RHS of (39)=A_2(n)+O(n^(m+1)/log n) by Lemma 4 (no overcounting) and previous error estimates. [note: this uses the unproved existence part of Lemma 4 and the preceding tail argument; the single-root case is not covered by the printed Ore–Nagell bound.]
- If e|ak+b for k∈K_n, gcd(e,a)=1 and e<=an+b <= gcd(a,b)=1 and bounds on k.
- Swap sums on LHS of (39):
(40) sum_(1<=e<=an+b,gcd(e,a)=1,μ(e)^2=1) μ(e)/e^m * sum_(k∈K_n,ak+b≡0 (mod e))(a^m k^m+O(n^(m-1))) = a^m sum_(1<=e<=an+b,μ(e)^2=1) μ(e)/e^m * sum_(k∈K_n,ak+b≡0 (mod e))k^m + O(n^(m-1) #K_n sum_(e<=an+b)1/e)
- Continue (40): replace inner K_n sum by sum_(1<=k<=n,ak+b≡0 (mod e)) k^m minus sum_(1<=k<=n/(log n)^(c_1+1),ak+b≡0 (mod e)) k^m with outer gcd(e,a)=1 restored; expansion error O(n^m log n). The removed small-k part is O(n^(m+1)/(log n)^((m+1)(c_1+1)) * sum_(e<=an+|b|)1/e).
- Hence (40)=a^m sum_(1<=e<=an+b,gcd(e,a)=1,μ(e)^2=1) μ(e)/e^m * sum_(1<=k<=n,ak+b≡0 (mod e))k^m + O(n^(m+1)/log n).
- Unique residue class => count up to t equals t/e+O(1). Abel summation: inner sum=(n/e+O(1))n^m-m int_1^n(t/e+O(1))t^(m-1)dt=n^(m+1)/e+O(n^m)-m int_1^n t^m/e dt+O(int_1^n t^(m-1)dt)=n^(m+1)/((m+1)e)+O(n^m).

[p. 21]
- A_2(n)=a^m sum_(1<=e<=an+b,gcd(e,a)=1,μ(e)^2=1) μ(e)/e^m * (n^(m+1)/((m+1)e)+O(n^m))+O(n^(m+1)/log n) <= (39),(40).
- =a^m n^(m+1)/(m+1) sum_(1<=e<=an+b,gcd(e,a)=1,μ(e)^2=1) μ(e)/e^(m+1)+O(n^m sum_(e<=an+b)1/e+n^(m+1)/log n).
- Extend to all e>=1 coprime to a and squarefree, subtract tail e>an+b; Euler product: A_2(n)=a^m n^(m+1)/(m+1) prod_(p not dividing a)(1-1/p^(m+1))+O(n^(m+1) sum_(e>an+b)1/e^2+n^(m+1)/log n).
- A_2(n)=a^m ζ(m+1)^(-1)/(m+1) * prod_(p|a)(1-1/p^(m+1))^(-1) n^(m+1)+O(n^(m+1)/log n), with a^m=C'_0.
- log prod_(1<=k<=n,a_k!=0) u_(a_k)=C_0 log |α|/(m+1)n^(m+1)+O(n^(m+1)/log n) <= (25).
- log lcm[u_(a_1),...,u_(a_n)]=(log |α_1| C'_0)/((m+1)ζ(m+1)) * prod_(p|a)(1-1/p^(m+1))^(-1) n^(m+1)+O(n^(m+1)/log n) <= (15), common reductions.
- Divide these, use κ_0=κ as in Theorem 1 => Theorem 2.

## Computations

[p. 1-21] No numerical experiments, computed ranges, run times or algorithms reported; the examples are asymptotic analytic calculations.

## Remarks

[p. 2] For b=0 in Theorem 2, the sequence u_(a_n) satisfies (S) and recovers the main term of [2], with a worse error term. The factor 1/(1-κ) reflects the common divisors of the u_(a_n). Distinct roots versus a single root lead to different asymptotic ratios.

[p. 5] The φ and σ examples have log lcm = o(log product), unlike the sequences in [2]; the binary recurrent example gives the contrasting conclusion as stated.

[p. 10-11] The general cyclotomic method sacrifices error-term quality relative to [1], [2], and for second-kind Lucas sequences [12]. No explicit open question formulated.

[p. 21-24] Acknowledgments and reference list excluded per protocol. PDF p. 24 is blank. Notes in the proofs record apparent typographical or mathematical issues without changing the source's claims; this is a draft digest, not a verification of their validity.

## Cites

[p. 1] [15] Matiyasevich & Guy 1986: Fibonacci product/lcm limit π^2/6.
[p. 2] [2] Akiyama 1993: main term recovered for b=0, comparison with strong-divisibility sequences.
[p. 4] [19] Stewart 1977, Lemmas 6–8: primitive cyclotomic part and nonprimitive factor dividing index.
[p. 5] [5] Erdős 1935; [9] Ford 1998, Theorems 1 and 14: number of distinct totient/sum-of-divisors values bound as invoked.
[p. 8] [12] Jones & Kiss 1993: lcm of u_(mn)/u_n; comparison for m=2.
[p. 10] [18] Shapiro 1983: totient summation over polynomial values.
[p. 12] [20] van der Corput 1939: divisor-function moments on polynomial values.
[p. 15] [21] Worley 1981: rational approximation via combinations of continued-fraction convergents.
[p. 17] [16] Nagell 1951: Ore–Nagell bound for polynomial congruences as invoked.
