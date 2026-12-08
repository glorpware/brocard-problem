L027 | pp 1-7 of 7 | done

# Weighted equidistribution of factorial prime valuations in fixed power bands

## Results

[p. 1] Theorem 1.1. (Weighted residue-class distribution.) Fix h >= 2, c ∈ Z/hZ and 0 <= a < b <= 1. As n -> inf through all positive integers,

(1.2) Ψ(n!, c+hZ; (n^a,n^b]) = ((b-a)/h+o(1))F_n.

The o(1) is not asserted uniform for h or endpoints varying with n.

[p. 1] Corollary 1.2. For every fixed finite union A of arithmetic progressions and fixed 0 <= a < b <= 1,

(1.3) Ψ(n!, A; (n^a,n^b]) = ((b-a)δ(A)+o(1))F_n.

This is the qualitative formula of [2, Conjecture 5.1], with a=1-β, b=1-β_1. Progressions restricted to positive integers may differ from their eventual residue classes at finitely many valuation values; their exceptional mass is O(n) (p. 6).

[p. 2] Lemma 2.1. (Subinterval form.) Fix u,c_0,C_0 > 0. Suppose P^u ≪ M ≪ P, P^(c_0) ≪ T ≪ P^(C_0); g real and smooth on a container of length O(M) in [M,CM], C fixed. For some fixed integer d >= 3 with du > C_0, suppose g^(d) has one sign throughout the container and |g^(d)(t)| ≍ TM^(-d) there with fixed comparison constants. There exists δ > 0 such that for every subinterval I of the container,

(2.2) |sum_(m∈I∩Z) e(g(m))| ≪ MP^(-δ).

Constants may depend on the fixed data, including d.

[p. 2–3] Theorem 3.1. (Prime-phase bound.) Fix r >= 1 and real a,b with

(3.1) 1/(r+1) < a < b < 1/r.

Fix h >= 2 and nonzero t=(t_1,...,t_r) ∈ Z^r. For a dyadic container (P,2P] meeting (n^a,n^b], set

(3.2) f(x)=(n/h)sum_(j=1..r) t_j x^(-j), j_0=min{j:t_j != 0}, T=nP^(-j_0).

For some η > 0 depending on the fixed parameters, every subinterval I of (P,2P]∩(n^a,n^b] satisfies

(3.4) |sum_(p∈I) (log p)e(f(p))| ≪ P^(1-η).

The estimate also holds for sum_(m∈I) Λ(m)e(f(m)) in place of the prime sum.

[p. 5] Lemma 4.1. Under (3.1), for fixed h and 1 <= z < h,

(4.5) sum_(n^a<p<=n^b) ((log p)/p)e(zv_p(n!)/h)=o(log n).

[p. 6] Theorem 6.1. (Necessary capacity inequalities.) Suppose

(6.1) P(X)=c prod_(i=1..s) f_i(X)^(m_i) ∈ Z[X],

c ∈ Q^×, f_i ∈ Z[X] nonconstant and pairwise coprime over Q[X], m_i >= 1. Set d_i=deg f_i, d=sum_i m_i d_i, L=lcm_i m_i. For I ⊆ {1,...,s}, let R(I)={v mod L: m_i | v for at least one i ∈ I}. If P(x)=n! has infinitely many integral solutions (x,n), n >= 1, then for every subset I ⊆ {1,...,s},

(6.2) (sum_(i∈I) m_i d_i)/d <= |R(I)|/L.

Strict violation of any inequality implies finiteness of integral solutions.

[p. 6] Corollary 6.2. For every fixed integer r >= 2, x^r(x+1)=n! has only finitely many integral solutions (x,n).

## Notation

[p. 1] p denotes a prime; v_p(n!)=sum_(j>=1) floor(n/p^j) (Legendre); F_n=log(n!). A is a set of positive integers, J an interval of primes.

(1.1) Ψ(n!,A;J)=sum_(p∈J, v_p(n!)∈A) v_p(n!) log p.

δ(A) is the natural density of A; h modulus, c residue, a,b power-band endpoints.
[p. 2–5] e(t)=exp(2πit); P dyadic scale in §§2–4, M,L inner/block scales, T phase scale, d fixed derivative order, K=2^d in (2.1); μ Möbius, Λ von Mangoldt, * Dirichlet convolution, function subscripts <=U, >V etc. restrict support to arguments satisfying the indicated inequality. Bold t in (3.2) is a frequency vector, with scalar coordinates t_j; g_z,G_z defined in (4.a). ϑ(n)=sum_(p<=n) log p. The letter P in §6 instead denotes the polynomial (6.1); d its degree, L the lcm of multiplicities, c its rational constant factor.

## Proofs

[p. 5–6] **Theorem 1.1.**
- (5.1) v_p(n!)=n/p+O(1+n/[p(p-1)]) uniformly for p <= n <= Legendre's formula.
- (5.a) ϑ(n)=O(n), sum_p (log p)/[p(p-1)] < inf => replacing v_p(n!) log p by (n/p)log p over any prime set below n incurs total error O(n).
- (5.2) sum_(n^a<p<=n^b) v_p(n!) log p e(zv_p(n!)/h)=o(n log n)=o(F_n), for z not congruent to 0 mod h and (3.1) <= Lemma 4.1 and (5.a); weights e(.) have modulus 1.
- (5.b) sum_(p<=x) (log p)/p=log x+O(1) (prime Mertens estimate).
- (5.3) sum_(n^a<p<=n^b) v_p(n!) log p=(b-a)n log n+O(n)=(b-a)F_n+o(F_n), for any fixed 0 <= a < b <= 1 <= (5.a), (5.b).
- (1.2) for (3.1) <= Fourier inversion in Z/hZ, (5.2) for nonzero frequencies and (5.3) for zero frequency.
- Fix ε > 0. In logarithmic coordinates delete [0,ε], [1-ε,1] and fixed neighborhoods of the finitely many points 1/j ∈ [ε,1-ε], the latter of total logarithmic width <= ε.
- Remaining part of [a,b] is a finite union of closed subbands strictly inside (1/(r+1),1/r), with endpoints and r fixed independently of n => (1.2) applies to each.
- (5.c) Deleted total v_p(n!) log p mass=O(εF_n)+O_ε(n) <= (5.3); same upper bound for any residue class by positivity.
- Sum preserved subbands; let n -> inf first, ε -> 0 second => (1.2), including a=0, b=1.

[p. 1, 5–6] **Corollary 1.2.**
- Sum (1.2) over disjoint residue classes of a common modulus for the eventual progressions; their proportion is δ(A).
- (5.d) If A,A' differ in a fixed finite set of positive valuation values {1,...,K}, mass difference <= sum_(p:v_p(n!)<=K) v_p(n!) log p <= Kϑ(n)=O_K(n).
- Thus finite exceptional valuation values have mass o(F_n); (1.3) follows.
- [note: p. 1–2 attributes the endpoint qualification to Section 6, but the calculation is at the end of Section 5, p. 6.]

[p. 2] **Lemma 2.1.**
- (2.1) (1/Y)|sum_(X<m<=X+Y) e(g(m))| <= 11 max{(Λ/(λY))^(2/K), (Λ^2/λ)^(1/(K-2)), (λY^d)^(-2/K)} <= Arias de Reyna [1], d >= 3, K=2^d, floor(Y)>d, 0 < λ <= g^(d)(t) <= Λ on interval of length Y. Replace g by -g for negative derivative; d fixed, implicit constants may depend on d.
- For subinterval length Y > d+1, apply (2.1) with λ,Λ ≍ TM^(-d).
- (2.a) Multiplying by Y gives the three bounds up to fixed constants: M^(2/K)Y^(1-2/K), Y(TM^(-d))^(1/(K-2)), (TM^(-d))^(-2/K)Y^(1-2d/K).
- (2.b) All three exponents of Y > 0 for d >= 3, hence by Y ≪ M the paper bounds the sum by ≪ M max{M^(-2/K), (TM^(-d))^(1/(K-2)), T^(-2/K)}.
- [note: the first bound of (2.a), as printed, gives O(M) at Y=M, not O(M^(1-2/K)) as in (2.b). The displayed derivation is inconsistent; formulas retained as printed.]
- Each term of the maximum in (2.b) has a fixed negative power of P <= M ≫ P^u, T ≫ P^(c_0), TM^(-d) ≪ P^(C_0-du), du > C_0.
- If Y <= d+1, use O_d(1) and decrease δ if necessary; endpoint conventions change sum by at most O(1) => (2.2) on every subinterval.

[p. 3] **Theorem 3.1.**
- (3.a) For (P,2P] meeting (n^a,n^b], P^κ ≪ n ≪ P^(1/κ) for suitable fixed κ > 0.
- (3.3) P^(c_0) ≪ T ≪ P^(C_0) for fixed c_0,C_0 > 0 <= (3.1)–(3.2), (3.a); e.g. choose 0 < c_0 < 1/b-r, C_0 > 1/a, adjusting constants. Here a > 0.
- (3.5) Λ=Λ_(<=V)+μ_(<=U)*log-μ_(<=U)*1*Λ_(<=V)+μ_(>U)*1*Λ_(>V) <= Vaughan's identity, U=V=P^(1/4) (ignore integer parts).
- Λ_(<=V) vanishes on (P,2P] for large P. Middle two terms are Type I sums, outer q <= UV=P^(1/2), inner m ≍ M=P/q ≫ P^(1/2).
- (3.b) Third-term q-coefficient has absolute value |sum_(ab=q, a<=U, b<=V) μ(a)Λ(b)| <= sum_(b|q) Λ(b)=log q; second-term inner weight log m.
- For fixed derivative order d, the j_0 term of the dth derivative in m of f(qm) has magnitude ≍ TM^(-d) throughout inner container; j>j_0 term relative to it is O(P^(-(j-j_0))) uniformly in q <= qm ≍ P. Thus derivative has constant sign and magnitude ≍ TM^(-d) for large P.
- Choose d >= 3, d/2 > C_0; inner sum ≪ MP^(-δ) on every subinterval <= Lemma 2.1 with u=1/2.
- Type I total ≪ P^(1-δ)(log P)^3 <= partial summation for log m costs O(log P), q-coefficients cost O(log P), sum_(q<=P^(1/2)) M ≍ P sum_(q<=P^(1/2)) 1/q with sum 1/q ≪ log P.
- (3.c) For last term set b_ℓ=sum_(v|ℓ,v>V) Λ(v), 0 <= b_ℓ <= log ℓ. Partition m>U, ℓ>V into O((log P)^2) dyadic blocks m ≍ M, ℓ ≍ L, M,L ≫ P^(1/4), ML ≍ P.
- Constraint mℓ∈I is an interval of ℓ for each m; for each pair (ℓ_1,ℓ_2) admissible m lie in the intersection of two intervals and the dyadic m-block, hence an interval I(ℓ_1,ℓ_2).
- [p. 4] (3.6) |block|^2 ≪ M(log P)^2 sum_(ℓ_1,ℓ_2≍L) |sum_(m∈I(ℓ_1,ℓ_2)) e(f(mℓ_1)-f(mℓ_2))| <= Cauchy–Schwarz, |μ(m)| <= 1, (3.c).
- Off diagonal ℓ_1 != ℓ_2, let Δ=|ℓ_1-ℓ_2|. The dth derivative in m of the difference phase has one sign and magnitude
- (3.7) ≍ T(Δ/L)M^(-d), uniformly even for Δ=1, by the following estimate.
- (3.8) |ℓ_1^(-j)-ℓ_2^(-j)|/|ℓ_1^(-j_0)-ℓ_2^(-j_0)| <= (j/j_0)min(ℓ_1,ℓ_2)^(-s) for j=j_0+s <= integrate both derivatives between ℓ_1 and ℓ_2.
- Multiply (3.8) by m^(-s) and fixed ratio of rising factorials => higher-j contribution relative to j_0 is O(P^(-s)), uniform in Δ since mℓ_i ≍ P; hence (3.7) by dominance of j_0.
- Diagonal and Δ <= LP^(-c_0/2): O(L^2 P^(-c_0/2)+L) pairs, each inner sum O(M).
- Other pairs: P^(c_0/2) ≪ TΔ/L ≪ P^(C_0) <= (3.3) and separation. Apply Lemma 2.1 with u=1/4, c_0 replaced by c_0/2, fixed d > 4C_0 => inner sum O(MP^(-δ)).
- (3.9) |block|^2 ≪ M^2 L^2 (log P)^2(P^(-c_0/2)+L^(-1)+P^(-δ)) <= both cases in (3.6).
- ML ≍ P, L ≫ P^(1/4) => Type II has fixed power saving after summing O((log P)^2) blocks; same fixed d > 4C_0 could have been used for Type I.
- Both types give (3.4) for Λ-sum. Prime powers contribute O(P^(1/2)(log P)^2) in (P,2P] by crude estimate; remove them => (3.4) for primes.
- [note: p. 2 calls this Proposition 3.1; the numbered statement on p. 3 is Theorem 3.1.]

[p. 4–5] **Lemma 4.1.**
- Under (3.1), p^(r+1)>n, p^r<n for large n.
- (4.1) v_p(n!)=sum_(j=1..r) floor(n/p^j) <= Legendre and preceding bounds.
- (4.a) Fix 1 <= z < h; define one-periodic g_z(t)=e((z/h)floor(ht)), G_z(t_1,...,t_r)=prod_(j=1..r) g_z(t_j).
- |G_z|=1 away from the immaterial jump convention; int_(r-torus) G_z=0 since int_0^1 g_z(t) dt=(1/h)sum_(k=0..h-1) e(zk/h)=0.
- (4.2) e(zv_p(n!)/h)=G_z(n/(hp),n/(hp^2),...,n/(hp^r)) <= (4.1), (4.a).
- (4.b) For fixed ε>0 choose finite trigonometric polynomials Q_ε,H_ε on r-torus with H_ε>=0, |G_z-Q_ε|<=H_ε pointwise including jumps, int H_ε<=ε, int Q_ε=O(ε).
- Construct (4.b): neighborhoods of all coordinate jump hyperplanes of arbitrarily small total measure; uniformly approximate G_z off them by Q_ε; [p. 5] majorize absolute error by continuous nonnegative function small outside neighborhoods and bounded inside; uniformly approximate majorant by polynomial and add small constant => H_ε. int Q_ε=O(ε) <= int G_z=0 and error bound. Every degree depends only on fixed ε,h,r.
- Nonconstant Fourier monomials of Q_ε,H_ε at (4.2) have phase (3.2) => Theorem 3.1 applies to each frequency vector; constant terms use sum_(p<=2P) log p ≪ P.
- (4.3) |sum_(p∈I) (log p)e(zv_p(n!)/h)| ≪ εP+O_ε(P^(1-η_ε)), uniformly over subintervals I of relevant dyadic container <= (4.b), finitely many frequencies and hence η_ε>0.
- (4.4) sum_(p∈(P,2P]∩(n^a,n^b]) ((log p)/p)e(zv_p(n!)/h)=O(ε)+O_ε(P^(-η_ε)) <= partial summation using (4.3) for every initial subinterval.
- O(log n) dyadic pieces, each P ≫ n^a; after summing and dividing by log n, second terms -> 0 for fixed ε; then ε -> 0 => (4.5).

[p. 6] **Theorem 6.1.**
- Along an unbounded family of solutions, n -> inf and |x| -> inf <= finitely many roots of P(X)-n! for fixed n; bounded x implies bounded n.
- (6.a) log|f_i(x)|=d_i log|x|+O_P(1), F_n=d log|x|+O_P(1) as |x| -> inf <= leading terms and (6.1).
- (6.3) sum_(i∈I) m_i log|f_i(x)|=((sum_(i∈I) m_i d_i)/d)F_n+O_P(1) <= (6.a).
- Exclude finitely many primes dividing a fixed numerator or denominator of c or a fixed nonzero integer common multiple of pairwise resultants Res(f_i,f_j).
- Outside these primes the values f_i(x) cannot share a prime divisor. A prime contributing to LHS of (6.3) belongs to unique f_i(x), i∈I, so v_p(n!)=m_i v_p(f_i(x)), hence v_p(n!) mod L ∈ R(I).
- Each excluded prime has v_p(n!) log p=O_P(n) <= Legendre.
- (6.b) LHS of (6.3) <= sum_(p<=n, v_p(n!) mod L ∈ R(I)) v_p(n!) log p+O_P(n)=(|R(I)|/L+o(1))F_n <= Theorem 1.1 with (a,b)=(0,1).
- [note: L=1 is allowed by the hypotheses of Theorem 6.1, but the cited Theorem 1.1 assumes h>=2. The paper does not separately discuss L=1 here.]
- Divide by F_n, let n -> inf => (6.2); strict violation excludes infinitely many solutions.

[p. 6] **Corollary 6.2.**
- For singleton factor X^r, (6.2) requires r/(r+1) <= 1/r.
- r^2>r+1 for r>=2 => strict violation => finiteness.

## Computations

[p. 1–7] None reported.

## Remarks

[p. 1–2, 7] Research draft dated September 27, 2026, formalizing the author's research note of that date. Fixed-parameter prime-phase estimate (especially Type II subinterval argument) and passage across discontinuities of G_z merit independent specialist verification; the proof and its relation to prior work require review. No assertion of priority or novelty beyond cited sources. No explicit numerical onset or effective threshold for the asymptotic; it does not resolve the Brocard–Ramanujan equation.

## Cites

[p. 7]
- [1] J. Arias de Reyna 2024: Explicit van der Corput's d-th derivative estimate, arXiv:2407.02094; (2.1).
- [2] D. Berend and J. E. Harmse 2006: On polynomial-factorial Diophantine equations, Trans. Amer. Math. Soc. 358(4), 1741–1779; Conjecture 5.1, qualitative formula of Corollary 1.2.
