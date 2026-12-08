L126 | pp 1-19 of 19 | done
# On the number of divisors of n!

## Results
[p. 3] Theorem 1. For any fixed integer K >= 0 and c_k given by (3),
d(n!) = exp{(n/log n) sum_(k=0..K) c_k/(log n)^k + O(n/(log n)^(K+2))}.

[p. 4] Lemma 1. For every integer n >= 1, with S(n) the sum of prime factors of n with multiplicity,
1 + S(n)/(2n) <= d(n!)/d((n-1)!) <= 1 + 2S(n)/n.

[p. 5] Theorem 2. With P(n) the largest prime factor of n,
d(n!)/d((n-1)!) = 1 + P(n)/n + O(1/n^(1/2)).

[p. 5] Corollary 1. The limit points of d(n!)/d((n-1)!) are precisely 1 and 1 + 1/m for natural numbers m.

[p. 6-7] Theorem 3. Let f(n) be the least number such that sum_(i=1..f(n)) S(n+i) > n. For each ε > 0, infinitely many integers n satisfy
f(n) >= (1/4 - ε) log n loglog n loglogloglog n/(logloglog n)^3.

[p. 7] Corollary 2. Infinitely many natural numbers n satisfy
K(n) > log n loglog n loglogloglog n/(9(logloglog n)^3).
In particular K(n)/log n is unbounded.

[p. 8] Lemma 2. With u, L, M, A and N(l) as in the proof of Theorem 3, uniformly for l <= u^3,
N(l) << LM log u/(φ(l)u loglog u) + (l,M)M log u/(φ(l)u loglog u).

[p. 10] Theorem 4. With f(n) as in Theorem 3, for sufficiently large n, f(n) < n^(4/9).

[p. 10] Corollary 3. For all sufficiently large n, K(n) < n^(4/9).

[p. 10] Lemma 3. Let x be a sufficiently large positive real, c = 4/9, δ = 1/1000. The number of primes p dividing some m in (x,x+x^c] with p > x^(1-c+δ) is >> x^c.

[p. 15] Theorem 5. For each prime p, both p and 2p are champs.

[p. 17] Theorem 6. If the Riemann Hypothesis holds, the set of champs has asymptotic density zero.

## Notation
[p. 1-2, 4-6, 8, 11-15] d(m): number of positive divisors of m; p,q,r primes; p_n: nth prime; π(x): prime counting function; [x] = floor(x); w_p(n) = sum_(j>=1) [n/p^j]; p^a || n means exact divisibility; S(n) = sum_(p^a||n) ap; P(n): largest prime factor; Ω(n) = sum_(p^a||n) a; F_k(n) = d((n+k)!)/d(n!) for positive integer k; K(n): least positive integer K with F_K(n) >= 2; f(n) as in Theorem 3; (a,b): gcd, [a,b]: lcm; φ: Euler totient; Λ: von Mangoldt function; μ: Möbius function; τ_3(d): number of ordered triples of positive integers with product d; D(n) = d(n!) - d((n-1)!), the number of divisors of n! not dividing (n-1)!; champ: natural number n with D(n) > D(m) for every natural m < n. The symbol K also denotes the expansion order in Theorem 1. All logs natural except log_2 n (base 2); << and >> are Vinogradov bounds; ≍ denotes two-sided bounds by constant multiples.

## Proofs

### Introduction and Theorem 1 (§§1-2)
[p. 1] Background:
- [13]: for any fixed α > 1, if 1 = d_1 < d_2 < ... < d_m = n!, m = d(n!), then sum_(1<=j<=d(n!)) (d_(j+1)/d_j - 1)^α <<_α 1. [note: the printed upper index includes the undefined d_(m+1).]
(1) log d(m) <= (log 2) log m/loglog m + O(log m/(loglog m)^2), with equality as stated for m = p_1...p_r, r -> inf (Wigert).

[p. 2]
- n! = prod_(p<=n) p^w_p(n) <= Legendre's formula.
(2) log d(n!) = sum_(p<=n) log(w_p(n)+1) = sum_(p<=n^(3/4)) log(w_p(n)+1) + sum_(n^(3/4)<p<=n) log(w_p(n)+1) = Σ_1 + Σ_2.
- w_p(n) < n sum_(j>=1) p^(-j) = n/(p-1).
- Σ_1 < sum_(p<=n^(3/4)) log(1+n/(p-1)) << log n sum_(p<=n^(3/4)) 1 << n^(3/4) <= prime number theorem.
- In Σ_2, w_p(n) = [n/p] since [n/p^j] = 0 for j >= 2.

[p. 3]
- Σ_2 = int_(n^(3/4))^n log([n/x]+1) dπ(x) = I_1 + I_2, where I_1 = int_(n^(3/4))^n log([n/x]+1) dx/log x and I_2 = int_(n^(3/4))^n log([n/x]+1) dR(x); R(x) = O(x exp(-sqrt(log x))) <= PNT [2] or [7].
- I_2 << n exp(-(1/2)sqrt(log n)) <= partial integration, monotonicity of log([n/x]+1) on [1,n].
- I_1 = n int_1^(n^(1/4)) log([t]+1)/(t^2 log(n/t)) dt <= t = n/x.
- For fixed integer K >= 0, I_1 = (n/log n) sum_(k=0..K) (log n)^(-k) int_1^(n^(1/4)) log([t]+1)(log t)^k/t^2 dt + O(n/(log n)^(K+2)) <= geometric expansion of 1/log(n/t).
(3) c_k = int_1^inf log([t]+1)(log t)^k/t^2 dt.
- Extending the integrals to inf gives I_1 = (n/log n) sum_(k=0..K) c_k/(log n)^k + O(n/(log n)^(K+2)).
- c_0 = int_1^inf log([t]+1)/t^2 dt = sum_(k=2..inf) int_(k-1)^k (log k)/t^2 dt = sum_(k=2..inf) log k/(k(k-1)) ≈ 1.25775.
- Theorem 1 <= (2), bounds on Σ_1 and I_2, expansion of I_1.
- For m = n!, log m = n log n - n + O(log n) <= Stirling; log n = loglog m + O(logloglog m); n = (log m/loglog m)(1+O(logloglog m/loglog m)).
[p. 4]
- log d(m) = c_0 log m/(loglog m)^2 * (1+O(logloglog m/loglog m)) for m = n! <= Theorem 1 and Stirling; compare (1).
- d(n!)/d((n-1)!) -> 1 on a set of asymptotic density 1 <= Theorem 1 (as stated).

### Lemma 1 (§3)
[p. 4]
(4) d(n!)/d((n-1)!) = prod_(p^a||n) (w_p(n-1)+1+a)/(w_p(n-1)+1) = prod_(p^a||n) (1+a/(w_p(n-1)+1)) <= exp(sum_(p^a||n) a/(w_p(n-1)+1)).
- For p | n, [(n-1)/p] = n/p-1, so w_p(n-1)+1 >= [(n-1)/p]+1 = n/p.
(5) d(n!)/d((n-1)!) <= exp(sum_(p^a||n) a/(n/p)) = exp(S(n)/n).
- S(n) <= n, so exp(S(n)/n) <= 1+2S(n)/n => upper bound.
- By (4), d(n!)/d((n-1)!) >= 1+sum_(p^a||n) a/(w_p(n-1)+1).
- w_p(n-1)+1 < 1+(n-1) sum_(j>=1) p^(-j) = 1+(n-1)/(p-1) <= 2n/p for 2 <= p <= n => lower bound.

### Theorem 2
[p. 5]
- S(n) <= P(n)Ω(n) <= P(n) log_2 n.
- Case p = P(n) <= n^(1/2), q = P(n/p) <= n^(1/3): S(n) = p+S(n/p) <= p+q log_2 n << n^(1/2).
- Case p <= n^(1/2), n^(1/3) < q <= p: S(n) = p+q+S(n/(pq)) <= p+q+n/(pq) <= 3p << n^(1/2).
- Thus for p <= n^(1/2), S(n) << n^(1/2) => theorem by Lemma 1.
- Case p = P(n) > n^(1/2): write n = mp, w_p(n) = [n/p] = m, w_p(n-1) = m-1.
- (3.a) d(n!)/d((n-1)!) = ((m+1)/m) prod_(q^b||m) (1+b/(w_q(n-1)+1)) <= (4)
- 1 <= prod_(q^b||m) (1+b/(w_q(n-1)+1)) <= prod_(q^b||m) (1+b/(n/q)) <= exp(sum_(q^b||m) bq/n) = exp(S(m)/n) <= exp(m/n) <= 1+2m/n <= 1+2/n^(1/2) <= Lemma 1 proof.
- Combine with (3.a), 1/m = P(n)/n => theorem.

### Corollary 1 and consequences
[p. 5-6]
- Corollary 1 follows from Theorem 2: P(n)/n is the reciprocal of a positive integer; the paper states precisely the indicated limit points.
- Theorem 2 also permits asymptotic estimates/expansions for the mean of d(n!)/d((n-1)!) and any fixed positive or negative power, via work including [3].
(6) 1 <= F_k(n) <= exp((1/n) sum_(i=1..k) P(n+i) + O(k/n^(1/2))) <= Theorem 2 (telescoping product).
- For fixed k, sum_(n<=x) sum_(i=1..k) P(n+i) <= k sum_(m<=x+k) P(m) << kx^2/log x = o(x^2).
- Therefore sum_(i=1..k) P(n+i) = o(n) on average, and << kn for all n => mean of F_k(n) is 1 by (6).
- The argument also gives normal order 1 when k = k(n) = o(log n), i.e. F_k(n) ~ 1 on a set of asymptotic density 1.
- For fixed c > 0 and k = k(n) ~ c log n, the authors state that (6) also permits showing normal order g(c) > 1 depending on c.
- For k,n varying, each x >= 1 has a limit point of the set of F_k(n) in [x,2x] <= d(n!)/d((n-1)!) <= 2 for all n (cf. Theorem 5 proof).
- d(p_(n+1)!)/d(p_n!) has at least one finite limit point <= Theorem 1 (as stated).

### Theorem 3, Lemma 2 and Corollary 2 (§4)
[p. 6] K(n) = 1 if n+1 is prime; average order of K(n) ≳ log n <= Theorem 1 (as stated).

[p. 7] Proof of Corollary 2 (given before Theorem 3 proof):
- sum_(n<m<n+f(n)) S(m) <= n <= definition of f(n).
- One of the two halves has sum <= n/2. With 2/9 < 1/4 - ε, Theorem 3 gives infinitely many pairs n,K with K > log n loglog n loglogloglog n/(9(logloglog n)^3) and sum_(i=1..K) S(n+i) <= n/2.
- F_K(n) < exp(sum_(i=1..K) S(n+i)/(n+i)) < exp((1/n) sum_(i=1..K) S(n+i)) <= exp(1/2) < 2 <= (5).
- K(n) > K => Corollary 2.

[p. 7] Proof of Theorem 3, covering:
- u large, M = M(u) = prod_(log^2 u<=p<=u) p, ε > 0 fixed. Erdős-Rankin construction gives for all sufficiently large u (depending on ε) a class A mod M with (A+i,M) > 1 for 1 <= i <= L, where L = (1/2-ε/4)u log u logloglog u/(loglog u)^3.
- It suffices to cover all integers i in [1,L] by one residue class a_p mod p per p | M; choose A ≡ -a_p (mod p) by CRT.
- Set y = u^((1-ε/4)logloglog u/loglog u). For y < p <= u/loglog u, take a_p = 0. Uncovered count ~ L loglog u/log u <= de Bruijn [1].
- For log^2 u <= p <= y, greedily choose a_p covering as many remaining i as possible.
[p. 8]
- Remaining uncovered count <= or asymptotic to (2 loglog u/log y)*(L loglog u/log u) = (2/(1-ε/4))*L(loglog u)^3/((log u)^2 logloglog u) = ((1-ε/2)/(1-ε/4))*u/log u <= Mertens.
- For u sufficiently large the remaining primes u/loglog u < p <= u outnumber the uncovered integers by PNT, so cover each residual integer separately.
- For integer l <= u^3, N(l) counts pairs of integers i,j with 1 <= i <= L, M/2 <= j <= M, (jM+A+i)/l prime.

[p. 8] Proof of Lemma 2:
- Set k = l/(l,M). If (l,M) <= L, divisibility l | jM+A+i forces i ≡ -A (mod (l,M)), allowing << L/(l,M) choices of i; for fixed i, j lies in one residue class mod k.
- The sieve bounds the count of such j by << ((M/k)/log(M/k))*(Mk/φ(Mk)) << (M/(φ(k)log M))*(M/φ(M)) << (M/(φ(k)u))*(M/φ(M)) <= log(M/k) ~ log M ~ u, φ(Mk) >= φ(M)φ(k). [note: the printed sentence says jM+A+i is prime; the definition of N(l) requires its quotient by l to be prime.]
- M/φ(M) ≍ log u/loglog u, hence N(l) << (L/(l,M))*M log u/(φ(k)u loglog u) <= LM log u/(φ(l)u loglog u) (last <= concerns the displayed bounds up to constants).
- If (l,M) > L, at most one i is allowed; again by sieve N(l) << ((M/k)/log(M/k))*(Mk/φ(Mk)) << M log u/(φ(k)u loglog u) <= (l,M)M log u/(φ(l)u loglog u).
- Combine cases => Lemma 2.

[p. 8-9] Proof of Theorem 3, completion:
(7) sum_(M/2<=j<=M) sum_(1<=i<=L) S(jM+A+i) = o(M^3) as u -> inf (target).
- For j,i in those ranges jM+A+i ≍ M^2. By (7) some j has sum_(1<=i<=L) S(jM+A+i) < jM+A, so f(jM+A) > L. This gives Theorem 3 since log M ~ u and n = jM+A ≍ M^2.
- Split S(n) = S_1(n)+S_2(n), sums of prime factors > n/u^3 and <= n/u^3, respectively.
- S_2(n) << (n/u^3) log n, so sum_(j,i) S_2(jM+A+i) << sum_(j,i) (M^2/u^3)log(M^2) << LM^3/u^2 = o(M^3).
(8) sum_(M/2<=j<=M) sum_(1<=i<=L) S_1(jM+A+i) = o(M^3) as u -> inf (remaining target).
- If S_1(jM+A+i) > 0, write jM+A+i = Pl with P prime, l < u^3; covering gives (l,M) > 1, hence l >= log^2 u.
- sum_(j,i) S_1(jM+A+i) = sum_(log^2 u<=l<u^3) sum_(M/2<=j<=M) sum_(1<=i<=L, (jM+A+i)/l prime) (jM+A+i)/l << sum_(log^2 u<=l<u^3) N(l)M^2/l.
- This is << sum_(l>=log^2 u) (LM^3 log u/(lφ(l)u loglog u) + (l,M)M^3 log u/(lφ(l)u loglog u)) <= Lemma 2.
- The last bound is << LM^3 log u/(u log^2 u loglog u) + sum_(d|M) sum_(v>=1) d M^3 log u/(dv φ(dv)u loglog u) << LM^3/(u log u loglog u) + sum_(d|M) M^3 log u/(φ(d)u loglog u) << LM^3/(u log u loglog u) + M^3(log u)^2/(u(loglog u)^2) = o(M^3) <= group l=dv, d | M, and M/φ(M) ≍ log u/loglog u.
- Hence (8), (7), Theorem 3.

### Theorem 4 and Corollary 3
[p. 10]
- Let g(n) = [n^(4/9)], R count primes p > n^(5/9+δ) dividing an integer in (n,n+g(n)]. By Lemma 3, R >> n^(4/9) and sum_(i=1..g(n)) S(n+i) >= n^(5/9+δ) R >> n^(1+δ).
- Therefore f(n) <= g(n) for sufficiently large n => Theorem 4 (paper states strict < n^(4/9); the displayed bound is <= floor(n^(4/9))).
- By Lemma 1, F_g(n) >= prod_(i=1..g(n)) (1+S(n+i)/(2(n+i))) >= 1+(1/2)sum_(i=1..g(n)) S(n+i)/(n+i) >= 1+(1/(3n))sum_(i=1..g(n)) S(n+i) >> n^δ.
- Thus K(n) <= g(n) for sufficiently large n => Corollary 3 (same strict-bound issue).

### Lemma 3
[p. 10-11] Chebyshev decomposition (Ramachandra [10], Hooley [6]):
- Initially c < 1/2, specialize at end to 4/9.
(9) x^c log x + O(x^c) = sum_(x<m<=x+x^c) log m = sum_(x<m<=x+x^c) sum_(d|m) Λ(d) = sum_d Λ(d)N(d).
(10) N(d) = sum_(x<m<=x+x^c, d|m) 1.
- Λ(d) = log p if d = p^a for prime p and a >= 1; otherwise 0.
(11) sum_d Λ(d)N(d) = sum_(d<=x^c) Λ(d)N(d) + sum_(p<=x^c<p^a) N(p^a)log p + sum_(p>x^c) sum_(a>=1) N(p^a)log p = Σ_1+Σ_2+Σ_3.
- N(d) = x^c/d + O(1) => Σ_1 = x^c sum_(d<=x^c) Λ(d)/d + O(x^c) = cx^c log x+O(x^c).
- p^a > x^c => N(p^a) <= 1; N(p^a)=0 for p^a > 2x > x+x^c. Thus Σ_2 <= sum_(p<=x^c) sum_(a<=log(2x)/log p) 1 << sum_(p<=x^c) log x/log p << x^c. [note: the displayed middle bound in the paper drops the weight log p in Σ_2.]
(12) Σ_3 = (1-c)x^c log x+O(x^c) <= (9), (11).
(13) Σ_3 = sum_(x^c<p<=x^(1-c+δ)) sum_(a>=1) N(p^a)log p + sum_(x^(1-c+δ)<p) N(p)log p = Σ_4+Σ_5.
[p. 12]
- δ small positive. For c < 1/2, 1-c > 1/2; p > x^(1-c), N(p^a) != 0 implies a=1 (for large x).
- Seek Σ_5 >> x^c log x by bounding Σ_4 with Selberg upper-bound sieve.

[p. 12] Sieve:
- Split p^a into v < p^a <= ev; T(v) = sum_(v<p^a<=ev, p>x^c) N(p^a). Choose z = z(v,x) <= x^c and real λ_d with λ_1=1, λ_d=0 if d>z or d not squarefree.
- T(v) <= sum_(v<m<=ev) N(m)(sum_(d|m) λ_d)^2 <= each p^a with p>x^c has sum λ_d=1.
(14) T(v) <= sum_(k,l) λ_k λ_l sum_(v<m[k,l]<=ev) N(m[k,l]).
- Expected inner sum x^c/[k,l]; choose λ to minimize sum_(k,l) λ_k λ_l/[k,l] subject to λ_1=1, λ_k=0 for k>z. Minimum <= 1/log z <= Selberg sieve [6], pp. 7-9.
- Define ρ_d = sum_([k,l]=d) λ_k λ_l.
(15) T(v) <= sum_(d<z^2) ρ_d sum_(v/d<m<=ev/d) N(md).
- Minimizing choice satisfies |λ_k| <= μ^2(k) <= [6], eq. 18.
(16) ρ_d <= μ^2(d)τ_3(d).

[p. 13] Exponent pairs:
- ψ(w)=w-[w]-1/2.
- sum_(v/d<m<=ev/d) N(md) = sum_(v/d<m<=ev/d) (x^c/(md)-ψ((x+x^c)/(md))+ψ(x/(md))) = x^c/d + O(x^c/v) + sum_(v/d<m<=ev/d) (ψ(x/(md))-ψ((x+x^c)/(md))).
- sum_d ρ_d/d = sum_(k,l) λ_k λ_l/[k,l] <= (log z)^(-1).
(17) T(v) <= x^c/log z + O(x^c v^(-1) z^2 log^2 z) + R_1-R_2 <= (15), (16).
- R_1 = sum_(d<z^2) ρ_d sum_(v/d<m<=ev/d) ψ(x/(md)); R_2 same with x replaced by x+x^c.
- For exponent pair (k,l) with k != 0 and l != 1, i=1,2:
R_i << sum_(d<z^2) τ_3(d)(x^(k/(k+1)) d^(-l/(k+1)) v^((l-k)/(k+1)) + v^2 x^(-1)d^(-1)) << x^(k/(k+1)) v^((l-k)/(k+1)) z^(2(1+k-l)/(k+1)) log^2 z + v^2 x^(-1) log^3 z <= [5], Lemma 4.3.
- Use only B(0,1)=(1/2,1/2), AB(0,1)=(1/6,2/3), A^2B(0,1)=(1/14,11/14).
- Choose z so first term of preceding estimate < x^c/(log x)^2, i.e. z^(2+2k-2l) = v^(k-l) x^(c(k+1)-k)(log x)^(-4(k+1)).
(18) T(v) <= θ(u,k,l)x^c/log x + O(x^c loglog x/(log x)^2) + O(v^2(log x)^3/x) + O(x^((2c+2ck-cl-k)/(1+k-l))/(v^(1/(1+k-l))(log x)^((2+2k+2l)/(1+k-l)))).
- Here u=log v/log x, θ(u,k,l)=2(1+k-l)/(c+ck-k+ku-lu).
[p. 14]
- If v <= x^((1+c)/2)(log x)^(-5/2), the second error in (18) is << x^c/log^2 x.
- If v >= x^c, third error is << x^c x^((c-1)k/(1+k-l))(log x)^(-(2+2k+2l)/(1+k-l)) << x^c(log x)^(-2).
(19) T(v) <= (θ(u,k,l)x^c/log x)(1+O(ε(x))) for x^c <= v <= x^((1+c)/2)(log x)^(-5/2), with ε(x)=loglog x/log x.
- Set V={e^j x^c : j integer >= 0 and e^j x^c <= x^(1-c+δ)}. Then Σ_4 <= sum_(v in V) log(ev)T(v).
- α=(1+17c)/18, β=(1+5c)/6. Choose exponent pairs (1/14,11/14) for x^c<=v<=x^α, (1/6,2/3) for x^α<v<=x^β, (1/2,1/2) for x^β<v<=x^(1-c+δ).
- Assume 1-c+δ < (1+c)/2, so x^(1-c+δ) <= x^((1+c)/2)(log x)^(-5/2) for sufficiently large x; (19) applies.
- Σ_4 <= I(c)x^c log x(1+O(ε(x))) <= (19), summation in log v.
- I(c)=int_c^α uθ(u,1/14,11/14) du + int_α^β uθ(u,1/6,2/3) du + int_β^(1-c+δ) uθ(u,1/2,1/2) du.
- Specialize c=4/9, δ=.001. Direct computation gives 4/9+I(4/9) < 0.9998... (see Computations).
[p. 15]
- For x sufficiently large, sum_(x^(5/9+δ)<p) N(p)log p > 0.0002 x^(4/9) log x <= (12),(13).
- Hence >> x^(4/9) primes as claimed (each N(p)<=1, log p<=log(2x)).

### Differences and Theorem 5 (§5)
[p. 15]
- D(n) = d(n!)-d((n-1)!) counts the new divisors.
- sum_(n<=x) D(n) = d([x]!) as printed. [note: telescoping from n=1 instead gives d([x]!)-d(0!), with d(0!)=1.]
- D(n)=d((n-1)!)(d(n!)/d((n-1)!)-1)=d((n-1)!)(P(n)/n+O(n^(-1/2))) <= Theorem 2.
- log D(n) = log d((n-1)!)+O(log n) (n>=2) => essentially same average order as log d(n!).
- For fixed positive integer K there exist d_0,d_1,... such that sum_(2<=n<=x) log D(n) = (x^2/log x) sum_(k=0..K) d_k/(log x)^k + O(x^2/(log x)^(K+2)), with d_0=c_0/2 ≈ 0.6289 <= Theorem 1.
- Champ means D(n)>D(m) for all natural m<n, analogous to highly composite n (d(n)>d(m) for all natural m<n) [11].
- For prime p, D(p)=d(p!)-d((p-1)!)=d((p-1)!)>=d(m!)>D(m) for all m<p => p champ.
[p. 16]
- For every positive integer m, D(m)<=d(m!)/2: paper argues there are at least as many divisors of (m-1)! as divisors of m! not dividing (m-1)!, because for any new divisor d, d/m is a divisor of (m-1)!. [note: d/m need not be an integer; the stated injection is not valid as written. The paper's bound and argument are retained, not repaired.]
- For odd prime p, p^2||(2p)!, p||(2p-1)! => d((2p)!)>(3/2)d((2p-1)!).
- D(2p)>(1/2)d((2p-1)!)>=D(m) for every positive m<2p => 2p champ.
- 4 is a champ (direct check) => Theorem 5.
- Authors assert if q,r prime, 2q+1=3r then 3r champ; prime k-tuples conjecture => infinitely many such pairs. More generally if q,r prime with 2q<3r and no primes in [2q,3r], then 3r champ. [omitted: proof of these unnumbered assertions not supplied by the paper, p. 16.]

### Theorem 6
[p. 17]
- Unconditional assertion: for sufficiently large n with P(n)<=n/(log n)^3 and a prime in (n-(1/3)(log n)^3,n], n is not a champ.
- Suppose n champ, P(n)<=n/(log n)^3; m=[n-(1/3)(log n)^3].
- d((n-1)!)=d(m!)+D(m+1)+...+D(n-1)<d(m!)+(n-1-m)D(n)<=d(m!)+(1/3)D(n)(log n)^3 <= champ property.
- d(n!)<=(1+(log n)^(-3)+O(n^(-1/2)))d((n-1)!) => D(n)<=((log n)^(-3)+O(n^(-1/2)))d((n-1)!) <= Theorem 2.
- For sufficiently large n, D(n)<=(3/2)(log n)^(-3)d((n-1)!).
- Therefore d((n-1)!)<d(m!)+(1/3)(3/2)d((n-1)!) => d((n-1)!)<2d(m!).
- Since d(p!)=2d((p-1)!) for prime p, no prime in (m,n] (n itself is excluded by P(n)<=n/log^3 n).
- Thus non-champs include the intersection of sufficiently large n with P(n)<=n/(log n)^3 and n having a prime in (n-(1/3)(log n)^3,n].
- Number of n<=x outside first set is O(x loglog x/log x) unconditionally; first set has density 1.
- On RH, second set also has density 1 <= Selberg [12] => non-champs density 1, champs density 0.
- Cramér's conjecture implies that for all sufficiently large n, (n-(1/3)(log n)^3,n] contains a prime; same argument => number of champs <=x is << x loglog x/log x.
- Unconditionally number of champs <=x is >> x/log x <= Theorem 5.
[p. 17-18]
- Authors assert the conjecture that D(n+1)>D(n) has density 1/2 is equivalent to that for P(n+1)>P(n). [omitted: equivalence proof not supplied by the paper, p. 17.]
- Integers n with D(n)>D(n+1) have positive lower density and upper density <1 <= method of [4]; hence champs have upper density <1.

## Computations
[p. 3] c_0 ≈ 1.25775 via series in (3); method of numerical evaluation, precision and runtime not given.
[p. 14] Evaluate three integrals I(c) for c=4/9, δ=.001; paper reports 4/9+I(4/9)<0.9998... by direct computation, no intermediate numerical values or runtime given.
[p. 15] d_0=c_0/2≈0.6289.
[p. 16] Marc Deléglise enumerated all champs <=500; first not p or 2p is 8; 30 such exceptional champs, all mp with p prime >= P(m), m in {3,4,5,6,7}. Jean-Pierre Massias extended to 200,000: all champs mp with m<=7; counts for m=3,4,5,6,7 respectively 3273,911,196,49,17; largest 7p champ below 200,000 is 194,411. D(n) near 200,000 for champs has about 10,000 decimal digits. Algorithms, implementation and runtime not supplied.

## Remarks
[p. 5-6] Normal-order statements for F_k(n) with k=o(log n) or k~c log n may also hold as average-order statements; proof likely harder. For variable k,n, density of F_k(n) in [1,inf) likely follows from prime k-tuples; unconditional specific finite limit points unknown beyond Corollary 1. Conjecture d(p_(n+1)!)/d(p_n!) dense in [1,inf); neither liminf=1 nor limsup=inf nor specific limit points established by authors.
[p. 10-11] Ramachandra [10] proved greatest prime factor of product of integers in (x,x+x^(1/2)] exceeds x^(15/26) for large x. Historical best exponent .723 independently by [8],[9]; likely their techniques improve 4/9 in Lemma 3; not pursued.
[p. 16-17] Are infinitely many champs not p or 2p? Prime k-tuples implies yes via q,r condition above; the authors suggest unconditional proof for the weaker prime-gap condition might be possible. They suggest infinitely many mp champs for each fixed positive m, possibly positive density among primes p. Arbitrarily large m,p with mp a champ would imply for every ε>0 there exists a champ n with d(n!)<(1+ε)d((n-1)!); they assert the converse. [omitted: proofs of the implication and converse not supplied, pp. 16-17.]
[p. 17] Conjecture champs have asymptotic density zero (RH suffices); whether most champs are p or 2p remains open in the paper. Counting function bounded as above; authors unsure of true order. Conjecture density of n with D(n+1)>D(n) is 1/2, equivalently density of n with P(n+1)>P(n) is 1/2.
[p. 18] Added later: some problems already considered by Erdős and R. L. Graham, Old and new problems and results in combinatorial number theory (1980), p. 83. R. C. Baker and G. Harman, Numbers with a large prime factor (Acta Arithmetica, then forthcoming): for all sufficiently large x an integer in [x,x+x^(1/2)] has prime factor > x^.732, improving .723.
[p. 19] No mathematical content (author addresses only).

## Cites
[p. 18] [1] de Bruijn 1951: smooth-number estimate for initial uncovered count in Erdős-Rankin construction.
[2] Davenport 1980: PNT error in Theorem 1.
[3] Erdős, Ivić, Pomerance 1986: mean-value/asymptotic expansions involving largest prime factors.
[4] Erdős, Pomerance 1978: largest prime factors of n and n+1, method for density bounds of descents of D.
[5] Graham, Kolesnik 1991: Lemma 4.3, exponent-pair estimate for R_i.
[6] Hooley 1976: Chebyshev argument Ch. 2; Selberg sieve minimum pp. 7-9, minimizing coefficients eq. 18.
[7] Ivić 1985: PNT error in Theorem 1.
[8] Jia 1993: earlier short-interval large prime factor exponent .723; possible improvements.
[9] Liu 1993: independent .723 exponent, references and possible improvements.
[10] Ramachandra 1969: large prime factors in short intervals, argument adapted for Lemma 3.
[11] Ramanujan 1962: highly composite number analogy.
[12] Selberg 1943: under RH, primes in (n-(1/3)(log n)^3,n] for density-one n.
[13] Tenenbaum 1987: divisor spacing result quoted in introduction.
