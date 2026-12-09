L080 | pp 1-4 of 4 | done

# Fourier series, Weyl equidistribution
[p. 1]

## Results
[p. 1]

[1.0.1] Theorem (Dirichlet). For every real α and every integer N >= 1, there are integers p, q with 1 <= q <= N such that |qα - p| <= 1/N.

[1.0.2] Remark. See Remarks.

[p. 1] [2.0.1] Theorem. The collection of integer multiples nα of irrational real α is dense in T = R/Z.

[p. 2] [2.0.2] Theorem (Kronecker). An n-tuple α = (α_1, ..., α_n) of real numbers is linearly independent over Q iff the topological closure of the collection {N * α : N = 1, 2, 3, ...} of multiples of α is dense in the n-torus T^n = R^n/Z^n.
[note: the stated independence condition omits 1; compare the condition in the example of Theorem 3.2.1, p. 4.]

[p. 2] [3.1.1] Theorem (Weyl). A sequence {α_ℓ} is equidistributed modulo Z iff

(3.1.1.a) lim_(N->inf) (1/N) sum_(ℓ=1..N) e^(2πinα_ℓ) = 0 (for every n != 0).

Example: for irrational real α, α, 2α, 3α, ... is equidistributed modulo Z.

[p. 4] [3.2.1] Theorem (Weyl). A sequence {α_ℓ} in R^n is equidistributed modulo Z^n iff

(3.2.1.a) lim_(N->inf) (1/N) sum_(1<=ℓ<=N) e^(2πiξ·α_ℓ) = 0 (for all 0 != ξ in Z^n).

Example: for real β_1, ..., β_n, the sequence α_ℓ = ℓ * (β_1, ..., β_n) is equidistributed modulo Z^n iff 1, β_1, ..., β_n are linearly independent over Q.

## Notation
[p. 1]

- R, Z, Q: reals, integers, rationals. T = R/Z; T^n = R^n/Z^n.
- Footnote [2]: fractional part <α> = {α} = α mod 1, represented in [0,1) by α - floor(α), where floor(α) is the greatest integer <= α; more intrinsically the image of α in R/Z.
- Γ: topological closure of Zα + Z in R in Theorem 2.0.1.
- [p. 2] α_ℓ: terms of the sequence; equidistribution modulo Z is a quantitative strengthening of density. A sample requirement: for any subinterval [a,b] of [0,1], the number of <α_n> with 1 <= n <= N in [a,b] is asymptotically N * |b-a| as N -> inf.
- [p. 2] [3.1] One-dimensional equidistribution: with various formulations of integral, equivalent to
  (3.1.a) lim_(N->+inf) (1/N) sum_(ℓ=1..N) f(α_ℓ) = int_0^1 f(x) dx (for every Z-periodic f in C^inf(R)).
- [p. 2] f̂(n): Fourier coefficients of f, n in Z; f̂(0) = int_0^1 f(x) dx.
- [p. 3] [3.2] Higher-dimension analogues: Fourier series of f on R^n/Z^n can be written
  (3.2.a) sum_(ξ in Z^n) f̂(ξ)e^(2πiξ·x),
  where ξ·x = ξ_1*x_1 + ξ_2*x_2 + ... + ξ_n*x_n and
  (3.2.b) f̂(ξ) = int_0^1 ... int_0^1 e^(-2πiξ·x) f(x) dx.
  Equidistribution modulo Z^n of {α_ℓ} in R^n means
  (3.2.c) lim_(N->inf) (1/N) sum_(1<=ℓ<=N) f(α_ℓ) = int_0^1 ... int_0^1 f(x) dx (for all Z^n-periodic smooth f on R^n).

## Proofs
[p. 1]

### [1.0.1] Theorem (Dirichlet)
[p. 1]

- (1.0.1.a) Partition N+1 things into N disjoint subsets => at least one subset contains at least 2 things (pigeon-hole principle).
- For each 1 <= m <= N+1 choose n = n_m with mα - n_m in [0,1) the fractional part of mα.
- N+1 such numbers in [0,1), divided into N subintervals of length 1/N => some subinterval contains mα - n and m'α - n' with 1 <= m' < m <= N+1 (pigeon-hole principle).
- (1.0.1.b) 1/N >= |(mα - n) - (m'α - n')| = |(m-m')α - (n-n')| <= membership in the same subinterval.
- Set q = m-m', p = n-n' => 1 <= q <= N and |qα-p| <= 1/N <= (1.0.1.b).

### [1.0.2] Remark
[p. 1] See Remarks; no proof.

### [2.0.1] Theorem
[p. 1]

- Density of the integer multiples nα in T is equivalent to Zα + Z dense in R; Γ = closure(Zα + Z) remains a subgroup.
- (2.0.1.a) Closed subgroups of R are exactly {0}, Zβ with one generator β != 0, and R (classification proved below).
- If Γ != R then Γ = Zβ (Γ contains Z, so Γ != {0}); Zα + Z is contained in Zβ.
- Z contained in Zβ => 1 = nβ for some integer n, β = 1/n; similarly 1*α = mβ = m/n, so α is rational, contradiction.

Classification in (2.0.1.a):

- Γ != {0} contains positive elements <= closed under additive inverses.
- [p. 2] Case 1: least positive element γ_o. For any other 0 < γ in Γ, some integer n satisfies nγ_o <= γ < (n+1)γ_o <= Archimedean property.
- nγ_o = γ; otherwise 0 < γ - nγ_o < γ_o, contradicting minimality. Thus Γ = Zγ_o.
- Case 2: no least positive γ_o in Γ. Take γ_1 > γ_2 > ... > 0 in Γ. The infimum γ_o is in Γ <= closedness.
- Replace γ_j by γ_j - γ_o => γ_j -> 0.
- Given real β, some integer n satisfies nγ_j <= β < (n+1)γ_j <= Archimedean property. Thus Zγ_j contains elements within |γ_j| of every real number.
- Given ε > 0, take |γ_j| < ε => every real number is within ε > 0 of Zγ_j <= γ_j -> 0.
- Γ = R <= closedness and Zγ_j contained in Γ.

### [2.0.2] Theorem (Kronecker)
[p. 2]

- A similar argument to Theorem 2.0.1 would prove the multidimensional version.
[note: no separate proof is supplied; the independence condition is as printed.]

### [3.1.1] Theorem (Weyl)
[p. 2]

- Necessity: f(x) = e^(2πinx) is smooth and Z-periodic; equidistribution implies (3.1.1.a) <= (3.1.a).
- Sufficiency: smooth Z-periodic f has Fourier expansion sum_(n in Z) f̂(n)e^(2πinx), absolutely convergent to f(x) for all x.
- (3.1.1.b) |(1/N) sum_(ℓ=1..N) e^(2πinα_ℓ)| <= 1 (uniformly in n in Z) <= triangle inequality.
- (3.1.1.c) (1/N) sum_(ℓ=1..N) f(α_ℓ) = (1/N) sum_(ℓ=1..N) sum_(n in Z) f̂(n)e^(2πinα_ℓ) = (1/N) sum_(n in Z) f̂(n) sum_(ℓ=1..N) e^(2πinα_ℓ) = f̂(0) + sum_(n!=0) f̂(n)*(1/N)*sum_(ℓ=1..N) e^(2πinα_ℓ) <= Fourier expansion.
- [p. 3] For any cut-off b, estimate (1/N) sum_(ℓ=1..N) f(α_ℓ) - int_0^1 f(x) dx by the printed inequality:
  (3.1.1.d) sum_(n!=0) |f̂(n)|*(1/N)*|sum_(ℓ=1..N) f(α_ℓ)| <= sum_(0<|n|<=b) |f̂(n)|*(1/N)*|sum_(ℓ=1..N) f(α_ℓ)| + sum_(b<|n|) |f̂(n)|*1.
  [note: the two inner sums in (3.1.1.d) contain f(α_ℓ) as printed, not the exponential terms of (3.1.1.c).]
- Given ε > 0, choose b large enough that sum_(|n|>b) |f̂(n)| < ε <= absolute convergence.
- With b fixed, for large enough N:
  (3.1.1.e) sum_(0<|n|<=b) |f̂(n)|*(1/N)*|sum_(ℓ=1..N) f(α_ℓ)| < ε <= (3.1.1.a), finitely many n with 0 < |n| <= b.
  [note: f(α_ℓ) is again printed in place of the exponential; the stated reason applies to the exponential averages.]
- (3.1.1.f) |(1/N) sum_(ℓ=1..N) f(α_ℓ) - f̂(0)| < 2ε <= (3.1.1.d), (3.1.1.e), tail bound.
- Hence (1/N) sum_(ℓ=1..N) f(α_ℓ) -> int_0^1 f(x) dx; (3.1.a) gives equidistribution.

Example α_ℓ = ℓα, α irrational:

- (3.1.1.g) (1/N) sum_(ℓ=1..N) e^(2πinℓα) = (1 - e^(2πin(N+1)α))/(1 - e^(2πinα)) (n != 0) <= geometric series (as printed).
  [note: the printed RHS lacks the factor 1/N and uses the geometric sum starting at ℓ=0 rather than ℓ=1.]
- The denominator does not vanish <= irrationality of α and n != 0.
- (3.1.1.h) (1/N) sum_(ℓ=1..N) e^(2πinℓα) <= (1/N)*2/|1 - e^(2πinα)| -> 0 (for each fixed n != 0).
  [note: the printed left-hand side lacks absolute value bars, despite being complex-valued.]
- Equidistribution of {ℓα} <= (3.1.1.a).

### [3.1.2] Remark
[p. 3] See Remarks; no proof.

### [3.2.1] Theorem (Weyl)
[p. 3]

- Assume the Fourier series of a nice Z^n-periodic f on R^n converges absolutely to f pointwise.
- The same argument as Theorem 3.1.1, using (3.2.a)-(3.2.c), proves (3.2.1.a).
- [p. 4] Example α_ℓ = ℓ * (β_1, ..., β_n): the paper states the equivalence with independence of 1, β_1, ..., β_n over Q without a separate derivation.

### [3.2.2] Remark
[p. 4] See Remarks; no proof.

### [3.2.3] Remark
[p. 4] See Remarks; no proof.

## Computations
[p. 1-4] None.

## Remarks
[p. 1]

[1.0.2] Remark. The result admits many elaborations and strengthenings, with similar proofs.

[p. 3] [3.1.2] Remark. The proof only used absolute convergence pointwise of the Fourier series of f to f. Infinite-differentiability of f assures this, but much less is needed. More than continuity of f is needed, since the Fourier series of typical continuous functions do not converge to them pointwise.

[p. 4] [3.2.2] Remark. Weyl's criterion applies to compact topological groups K of various sorts in place of R^n/Z^n, especially compact Lie groups, because of the spectral decomposition of L^2(K) analogous to Fourier series on R^n/Z^n.

[p. 4] [3.2.3] Remark. Weyl treated the more serious problem of equidistribution modulo Z of sequences α_ℓ = P(ℓ) with polynomial P.

## Cites
[p. 1-4] No bibliographic reference is explicitly invoked in an argument. Footnote [2] supplies fractional-part notation (retained above); footnote [1] is historical.
