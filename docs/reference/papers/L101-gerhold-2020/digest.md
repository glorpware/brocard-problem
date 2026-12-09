L101 | pp 1-21 of 21 | done

# Asymptotics of some generalized Mathieu series

## Results

[p. 1] For μ >= 0, r > 0 and sequences a = (a_n)_(n>=0), b = (b_n)_(n>=0), define

(1.1) S_(a,b,μ)(r) := sum_(n>=0) a_n/(b_n+r^2)^(μ+1).

[p. 2] For α,β,r > 0, μ >= 0, α-β(μ+1) < -1, γ,δ ∈ R,

(1.2) S_(α,β,γ,δ,μ)(r) := sum_(n>=2) n^α (log n)^γ/(n^β (log n)^δ+r^2)^(μ+1).

For α,μ >= 0, β,r > 0, α-β(μ+1) < 0,

(1.3) S^!_(α,β,μ)(r) := sum_(n>=0) (n!)^α/((n!)^β+r^2)^(μ+1).

Known classical and alternating expansions as r -> inf [6,18]:

- sum_(n>=1) n/(n^2+r^2)^2 ~ sum_(k>=0) (-1)^k B_(2k)/(2r^(2k+2)).
- sum_(n>=1) (-1)^(n-1)n/(n^2+r^2)^2 ~ sum_(k>=1) G_(2k)/(4r^(2k+2)).
  B_n and G_n are Bernoulli and Genocchi numbers respectively.

(1.4) δ(α+1)/β-γ ∉ N = {1,2,...}.

For (1.4),
C_(α,β,γ,δ,μ) := (β/2)^(δ(α+1)/β-γ-1) Γ(δ(α+1)/β-γ+1) Γ(-(α+1)/β+μ+1) Γ((α+1)/β)/(2Γ(μ+1)Γ(-δ(α+1)/β+γ+1)).

If instead m := δ(α+1)/β-γ ∈ N,

(1.5) C_(α,β,γ,δ,μ) := β^(m-1) Γ(-(α+1)/β+μ+1) Γ((α+1)/β)/(2^m Γ(μ+1)).

**Theorem 1.1.** Let α,β > 0, μ >= 0, α-β(μ+1) < -1 and γ,δ ∈ R. Then

(1.6) S_(α,β,γ,δ,μ)(r) ~ C_(α,β,γ,δ,μ) r^(2(α+1)/β-2(μ+1)) (log r)^(-δ(α+1)/β+γ), r -> inf.

The exponent of r is 2(α+1-β(μ+1))/β < 0. For γ=δ=0, (1.4) holds and (1.6) agrees with a special case of [17, Theorem 3].

[p. 3] **Theorem 1.2.** Let α,β,γ,δ,μ be as in Theorem 1.1, and a,b positive sequences with a_n ~ n^α(log n)^γ, b_n ~ n^β(log n)^δ as n -> inf. Then S_(a,b,μ)(r) ~ C_(α,β,γ,δ,μ) r^(2(α+1)/β-2(μ+1)) (log r)^(-δ(α+1)/β+γ) as r -> inf. Shifts (e.g. a_n=(n+a)^α(log(n+b))^β) do not affect first-order asymptotics.

**Theorem 1.3.** Assume the inverse gamma expansion [2, eq. (70)] is correct. Let α,β > 0, μ >= 0, α-β(μ+1) < 0 and 0 < d_1 < d_2 < 1. Then

(1.7) S^!_(α,β,μ)(r) = r^(-2(μ+1-α/β)) exp(-m(r) loglog r + O(logloglog r)), r -> inf in R,

(1.8) R := {r > 0 : d_1 <= {Γ^(-1)(r^(2/β))} <= d_2},

m(r) := min{α{Γ^(-1)(r^(2/β))}, (β(μ+1)-α)(1-{Γ^(-1)(r^(2/β))})} > 0.

The logarithmic power fluctuates in a finite interval of negative numbers.

(1.9) Γ^(-1)(r^(2/β)) ~ 2 log r/(β loglog r), r -> inf.

The paper states that lim_(r->inf) meas(R ∩ [0,r])/r can be made arbitrarily close to 1 by taking d_1 and 1-d_2 sufficiently small. [note: the existence and size of this limit are asserted, not proved, on p. 3.]

Without restriction (1.8), combine (4.2), (4.11), (4.13): for every ε > 0,

(1.10) r^(2α/β-2(μ+1)-ε) ≪ S^!_(α,β,μ)(r) ≪ r^(2α/β-2(μ+1)+ε), r -> inf.

(1.11) log S^!_(α,β,μ)(r) = -2(μ+1-α/β) log r + O(loglog r), r -> inf.

[p. 4] **Theorem 1.4.** Assume the inverse gamma expansion [2, eq. (70)] is correct. Let α,β > 0, μ >= 0, α-β(μ+1) < 0. Then, without (1.8),

(1.12) S^!_(α,β,μ)(r) <= r^(-2(μ+1-α/β)) exp(o(loglog r)), r -> inf.

**Theorem 1.5.** Let α,μ >= 0, β > 0, α-β(μ+1) < 0. Then S^!_(α,β,μ)(r) = O(r^(-2(μ+1-α/β)) log r/loglog r), r -> inf (unconditional as stated).

[p. 17] For S_μ(r) = sum_(n>=1) 2n/(n^2+r^2)^(μ+1), μ > 3/2, r > 0, full expansion (5.2) below.

[p. 18] **Corollary 6.1.** Let α,β > 0, μ >= 0, α-β(μ+1) < -1. Then sum_(n>=2) (log n!)^α/((log n!)^β+r^2)^(μ+1) ~ C r^(2(α+1)/β-2(μ+1))/log r, r -> inf, with C = Γ(-(α+1)/β+μ+1) Γ((α+1)/β)/(2Γ(μ+1)).

[p. 19] **Proposition 6.2.** Let x ∈ C, |x| < 1, a_n ∈ C, b_n >= 0 and μ >= 0. If sum_(n>=0) a_n x^n is absolutely convergent and b_n increases to inf, then sum_(n>=0) a_n x^n/(b_n+r^2)^(μ+1) = r^(-2(μ+1)) sum_(n>=0) a_n x^n + o(r^(-2(μ+1))), r -> inf.

## Notation

[p. 1] S_(a,b,μ), S_(α,β,γ,δ,μ), S^!_(α,β,μ): (1.1)-(1.3); log natural; N = {1,2,...}, N_0 = {0,1,...}; {x} fractional part, floor(x) integer part; Γ gamma function, Γ^(-1) its functional inverse; ψ digamma; Γ^(-1) in (1.8),(1.9),(4.5),(4.9) means inverse function, not reciprocal gamma; 1/Γ explicitly reciprocal. B_j Bernoulli numbers and B_j(x) Bernoulli polynomials; ζ Riemann zeta.

[p. 5] ζ_(η,θ) as in (2.5), η,θ real; not the η(s) of (3.1).

[p. 7] Mellin transform f*(s) := int_0^inf f(r) r^(s-1) dr; D(s) from (2.10); ŝ from (2.11); H Hankel contour from -inf counterclockwise around 0 and back to -inf.

[p. 9] η(s) factorial Dirichlet series (3.1); s̃ from (3.7).

[p. 12] A_n = (n!)^α/((n!)^β+r^2)^(μ+1); n_0 as in (4.1),(4.5); Lambert W satisfies W(z)exp(W(z))=z; g,w,u_0 in (4.5),(4.6). log^3 r in §4 means logloglog r, not (log r)^3.

[p. 17] J_ν Bessel function (first kind); c_μ,g_μ as in §5 below.

## Proofs

### §2 Power-logarithmic sequences

[p. 4] The summand of (1.2) peaks near n ≈ r^(2/β), but a local Laplace expansion gives an incorrect constant; central terms do not capture all the asymptotics. Instead use Mellin transforms.

**Lemma 2.1.** Let a,b be as in Theorem 1.2. Then S_(a,b,μ)(r) = S_(α,β,γ,δ,μ)(r)(1+o(1)) + O(r^(-2(μ+1))(log r)^(2α+1)), r -> inf.

- For 0 <= n <= floor(log r), b_n+r^2 = O(n^β(log n)^γ)+r^2 = r^2(1+O((log r)^(2β)/r^2)) = r^2(1+o(1)); hence (b_n+r^2)^(-(μ+1)) = r^(-2(μ+1))(1+o(1)) uniformly. [note: first O uses γ in source, whereas b_n has logarithmic exponent δ.]
- [p. 5] (2.1) sum_(n=0..floor(log r)) a_n/(b_n+r^2)^(μ+1) ≲ sum_(n=0..floor(log r)) n^(2α)/(b_n+r^2)^(μ+1) ~ r^(-2(μ+1)) sum_(n=0..floor(log r)) n^(2α) = O(r^(-2(μ+1))(log r)^(2α+1)).
- (2.2) For n > floor(log r), b_n+r^2 = (n^β(log n)^δ+r^2)(1+o(n^β(log n)^δ)/(n^β(log n)^δ+r^2)) = (n^β(log n)^δ+r^2)(1+o(1)). The o(1) is uniform as r -> inf since n -> inf throughout this range.
- (2.3) a_n = n^α(log n)^γ(1+o(1)), r -> inf, uniformly in the same range.
- (2.4) sum_(n>floor(log r)) a_n/(b_n+r^2)^(μ+1) ~ sum_(n>floor(log r)) n^α(log n)^γ/(n^β(log n)^δ+r^2)^(μ+1) = S_(α,β,γ,δ,μ)(r)+O(r^(-2(μ+1))(log r)^(2α+1)) <= (2.2),(2.3),(2.1).
- Lemma follows <= (2.1),(2.4).

(2.5) ζ_(η,θ)(s) := sum_(n>=2) (log n)^η/(n(log n)^θ)^s, Re(s)>1, η,θ ∈ R.

**Lemma 2.2.** ζ_(η,θ) extends analytically to C except (-inf,1]. As s -> 1 in that domain,

- ζ_(η,θ)(s) ~ (-1)^(m-1)(s-1)^(m-1) log(1/(s-1))/(m-1)!, if m=θ-η ∈ N;
- ζ_(η,θ)(s) ~ Γ(η-θ+1)(s-1)^(θ-η-1), otherwise.

The analytic continuation grows at most polynomially as |Im(s)| -> inf while Re(s) is bounded and positive.

[p. 6] Proof (analytic continuation and asymptotics from [13], growth estimate developed here):

- Put f(x)=(log x)^η/(x(log x)^θ)^s. Euler–Maclaurin:
- (2.6) ζ_(η,θ)(s) = int_2^inf f(x) dx + f(2)/2 - sum_(k=1..2) B_(2k) f^(2k-1)(2)/(2k)! - int_2^inf B_2(x-floor(x)) f^(2)(x)/2 dx.
- Last integral holomorphic for Re(s)>-1; Euler–Maclaurin of arbitrary order gives the full continuation once first integral analysed. Dominant derivative factor |(d^2/dx^2)x^(-s)| = |s(s+1)|x^(-Re(s)-2) => last integral grows at most polynomially under stated conditions.
- (2.7) x=exp(z/(s-1)) <= [13].
- (2.8) int_2^inf f(x) dx = (s-1)^(θs-η-1) int_((s-1)log 2)^inf z^(η-θs)e^(-z) dz = (s-1)^(θs-η-1)(Γ(η-θs+1)+int_0^((s-1)log 2) z^(η-θs)e^(-z) dz).
- Γ(t)=O(exp(-π|Im(t)|/2)|t|^(Re(t)-1/2)) as |t| -> inf uniformly for bounded Re(t) <= Stirling.
- |(s-1)^(-θs)| = exp(-θ Re(s) log|s-1| + θ Im(s) arg(s-1)); hence |(s-1)^(θs-η-1)Γ(η-θs+1)| bounded by a polynomial in s.
- int_0^((s-1)log 2) z^(η-θs)e^(-z) dz = ((s-1)log 2)^(η-θs+1) int_0^1 ((s-1)u log 2)^(η-θs)e^((1-s)u log 2) du.
- Therefore (s-1)^(θs-η-1) int_0^((s-1)log 2) z^(η-θs)e^(-z) dz admits a polynomial bound; remaining terms of (2.6) are polynomially bounded.
- [note: (2.6) prints a sum through k=2 with a B_2 remainder; (2.8) prints a plus sign where the split integral would require a minus. Last substitution prints ((s-1)log 2)^(η-θs+1) outside an integrand already containing ((s-1)log 2)^(η-θs). Also, the stated equivalences in Lemma 2.2 do not account for regular terms when the displayed singular term tends to zero. Retained as printed.]

[p. 7] **Theorem 1.1, proof.**

- Write a_n=n^α(log n)^γ, b_n=n^β(log n)^δ; Mellin transform f*(s)=int_0^inf f(r)r^(s-1) dr. Interchange sum and integral and substitute u=r^2/b_n:
- (2.9) S*_(α,β,γ,δ,μ)(s) = (1/2)sum_(n>=2) a_n b_n^(s/2-(μ+1)) int_0^inf u^(s/2-1)/(1+u)^(μ+1) du = D(s)Γ(μ+1-s/2)Γ(s/2)/(2Γ(μ+1)).
- (2.a) D(s) := sum_(n>=2) a_n b_n^(s/2-(μ+1)) = sum_(n>=2) (log n)^(δs/2+γ-δ(μ+1)) n^(βs/2+α-β(μ+1)).
- (2.10) D(s)=ζ_(η,θ)(1+(β/2)(ŝ-s)) with η=γ-αδ/β, θ=δ/β <= (2.5).
- (2.11) ŝ := -2(α+1)/β+2(μ+1) < 2μ+2. Validity strip of (2.9): 0<Re(s)<ŝ; poles of Γ(μ+1-s/2) at 2μ+2,2μ+4,... and Γ(s/2) at 0,-2,-4,... outside strip.
- (2.12) S_(α,β,γ,δ,μ)(r) = (1/(2πi)) int_(κ-i inf)^(κ+i inf) r^(-s) S*(s) ds = (1/(2Γ(μ+1)))(1/(2πi)) int_(κ-i inf)^(κ+i inf) r^(-s)D(s)Γ(μ+1-s/2)Γ(s/2) ds, κ ∈ (0,ŝ) <= Mellin inversion [8].
- (2.13) Γ(t)=O(exp(-(π/2-ε)|Im(t)|)) for bounded Re(t) <= Stirling. (2.13) and Lemma 2.2 ensure integrability in (2.12).
- [p. 8] Case θ-η=δ(α+1)/β-γ ∉ N:
- (2.14) D(s) ~ Γ(δ(α+1)/β-γ+1)((β/2)(ŝ-s))^(δ(α+1)/β-γ-1) = c_1(ŝ-s)^(-c_2), s -> ŝ <= Lemma 2.2,(2.10).
- (2.15) c_1 := Γ(δ(α+1)/β-γ+1)(β/2)^(δ(α+1)/β-γ-1); c_2 := -δ(α+1)/β+γ+1.
- (2.16) S*_(α,β,γ,δ,μ)(s) ~ c_3(ŝ-s)^(-c_2), s -> ŝ <= (2.9),(2.14).
- (2.17) c_3 := c_1 Γ(μ+1-ŝ/2)Γ(ŝ/2)/(2Γ(μ+1)).
- Push integration contour to Re(s)=κ_r:=ŝ+loglog r/log r, with a small C-shaped notch avoiding ŝ (Lemma 2.2); change s=ŝ-w/log r to Hankel contour H.
- (2.18) S_(α,β,γ,δ,μ)(r) = (1/(2πi)) int_(κ_r-i inf)^(κ_r+i inf) r^(-s) S*_(α,β,γ,δ)(s) ds ~ (c_3/(2πi)) int r^(-s)(ŝ-s)^(-c_2) ds (notch) ~ c_3 r^(-ŝ)(log r)^(c_2-1)(1/(2πi)) int_H e^w w^(-c_2) dw = (c_3/Γ(c_2)) r^(-ŝ)(log r)^(c_2-1) <= Hankel reciprocal gamma integral, (2.16), asymptotic transfer [8,9,12,13].
- Gives (1.6) in noninteger case <= (2.11),(2.15),(2.17).
- [note: Γ in (2.14),(2.15) has argument θ-η+1 instead of η-θ+1 in Lemma 2.2; the noninteger C on p. 2 retains this mismatch. The subscript μ is absent from the first S* in (2.18).]
- (2.19) Case m:=θ-η=δ(α+1)/β-γ ∈ N.
- [p. 9] (2.20) D(s) ~ (-1)^(m-1)(β/2)^(m-1)(ŝ-s)^(m-1) log(1/(ŝ-s))/(m-1)! = c_4(ŝ-s)^(m-1)log(1/(ŝ-s)), s -> ŝ <= Lemma 2.2,(2.10); c_4 := (-1)^(m-1)(β/2)^(m-1)/(m-1)!.
- (2.21) c_5 := c_4 Γ(μ+1-ŝ/2)Γ(ŝ/2)/(2Γ(μ+1)).
- S*_(α,β,γ,δ,μ)(s) ~ c_5(ŝ-s)^(m-1)log(1/(ŝ-s)), s -> ŝ <= (2.9),(2.20).
- (2.22) S_(α,β,γ,δ,μ)(r) ~ c_5 r^(-ŝ)(log r)^(-m)(1/(2πi)) int_H e^w w^(m-1)log(e^r/w) dw ~ c_5 r^(-ŝ)(log r)^(-m)(1/(2πi)) int_H e^w w^(m-1)(-log w) dw = c_5(1/Γ)'(1-m) r^(-ŝ)(log r)^(-m).
- Second equivalence <= (1/(2πi)) int_H e^w w^(m-1) dw = 1/Γ(1-m)=0. Residues of Γ,ψ at nonpositive integers [24, p.241] give (1/Γ)'(1-m)=-(ψ/Γ)(1-m)=(-1)^(m-1)(m-1)!, m ∈ N.
- (1.5),(1.6) follow <= (2.11),(2.19),(2.21),(2.22).
- [note: first integrand of (2.22) prints log(e^r/w), retained. The change s=ŝ-w/log r would give log(log r/w); constant part drops out of Hankel integral.]

**Theorem 1.2, proof.**

- Lemma 2.1 and Theorem 1.1 => (1.6) for the general positive sequences (the error O(r^(-2(μ+1))(log r)^(2α+1)) is of smaller order).

### §3 Factorial sequences: the associated Dirichlet series

[p. 9]

(3.1) η(s):=sum_(n>=0)(n!)^(-s), Re(s)>0.

[p. 10] Natural boundary obstructs asymptotic transfer [7]; (3.6) locates the singularity of the Mellin transform and gives (1.11) with weaker error o(log r) as stated.

**Lemma 3.1.** η is analytic in the right half-plane, and iR is a natural boundary. At the origin,

(3.2) η(s) ~ 1/(s log(1/s)), s ↓ 0, s ∈ R.

Proof:

- Analyticity <= standard Dirichlet series result [14, p.5]. n/log n! = o(1) => lacunary sum_(n>=0) z^(log n!) has unit circle as natural boundary [4, introduction]; z=e^(-s) gives η(s), hence iR natural boundary.
- (3.3) sum_(n>=2)(log n!)^(-s), Re(s)>1, extends to Re(s)>0 with branch cut (0,1]; establish by splitting at n=3:
- (3.4) sum_(n>=3)(log n!)^(-s) = sum_(n>=3)((log n!)^(-s)-(n log n-n)^(-s)) + sum_(n>=3)(n log n-n)^(-s).
- (log n!)^(-s)=(n log n-n)^(-s)(1+O(1/n))^(-s)=(n log n-n)^(-s)(1+O(1/n)), locally uniformly in right half-plane <= Stirling. Thus difference series analytic in Re(s)>0.
- Last series extends to slit plane <= Euler–Maclaurin and (2.7) as in Lemma 2.2. [p. 11] Polynomial growth estimate of Lemma 2.2 extends to (3.3), Re(s)>0,s ∉ (0,1].
- (3.5) (s sum_(n>=2)(n!)^(-s))*(t) = sum_(n>=2) int_0^inf (n!)^(-s)s^t ds = Γ(t+1)sum_(n>=2)(log n!)^(-t-1) ~ Γ(t+1)sum_(n>=2)(n log n)^(-t-1) = Γ(t+1)ζ_(0,1)(t+1) ~ log(1/t), t -> 0 <= Lemma 2.2.
- Continuation of (3.5) for Re(t)>-1, t ∉ (-1,0] allows asymptotic transfer [13, Lemma 2, a=0,b=1]: s sum_(n>=2)(n!)^(-s) ~ (log(1/s))^(-1), s ↓ 0 real, hence (3.2).

**Theorem 1.5, proof.**

- (3.6) (S^!_(α,β,μ))*(s) = int_0^inf S^!_(α,β,μ)(r)r^(s-1) dr = Γ(μ+1-s/2)Γ(s/2)/(2Γ(μ+1)) sum_(n>=0)(n!)^α (n!)^(β(s/2-(μ+1))) = Γ(μ+1-s/2)Γ(s/2)/(2Γ(μ+1)) η((β/2)(s̃-s)) <= same as (2.9).
- (3.7) s̃ := 2(μ+1-α/β)>0.
- (3.8) S^!_(α,β,μ)(r) = (1/(2πi)) int_(σ-i inf)^(σ+i inf) r^(-s)(S^!_(α,β,μ))*(s) ds, 0<σ<s̃ <= Mellin inversion, integrability from (2.13),(3.9).
- (3.9) |η(s)| <= η(Re(s)), Re(s)>0.
- [p. 12] (3.10) log(r^(-s)(S^!_(α,β,μ))*(s)) = -s log r + log(1/(s̃-s)) - loglog(1/(s̃-s)) + O(1) <= (3.6),Lemma 3.1.
- Polynomial growth not amenable to precise saddle-point asymptotics, but for a bound retain first two terms of (3.10) and differentiate: log r=1/(s̃-s).
- (3.11) σ_r:=s̃-1/log r.
- (3.12) |S^!_(α,β,μ)(r)| <= r^(-σ_r)η((β/2)(s̃-σ_r))(1/(2π)) int_(-inf)^inf [|Γ(μ+1-s/2)Γ(s/2)|/(2Γ(μ+1))]_(s=σ_r+iy) dy = O(r^(-σ_r)η((β/2)(s̃-σ_r))) <= (3.8),(3.9); integral O(1) from (2.13).
- (3.13) r^(-σ_r)=e r^(-s̃) <= (3.11).
- (3.14) η((β/2)(s̃-σ_r))=η(β/(2 log r)) ~ 2 log r/(β loglog r) <= Lemma 3.1.
- (3.15) S^!_(α,β,μ)(r)=O(r^(-2(μ+1-α/β)) log r/loglog r), r -> inf <= (3.12)-(3.14). Weaker than (1.12), independent of (4.9), stated to include α=0.
- [note: when α=0, s̃=2(μ+1) and the Γ(μ+1-s/2) pole coincides with the boundary. The argument for the integral being uniformly O(1) in (3.12) does not follow from (2.13) near y=0 in this case, and (3.10) does not include that pole. The statement of Theorem 1.5 is retained.]

### §4 Factorial sequences: proofs

[p. 12] Write S^!_(α,β,μ)(r)=sum_(n>=0) A_n, A_n := (n!)^α/((n!)^β+r^2)^(μ+1).

[p. 13] n_0(r):=floor(Γ^(-1)(r^(2/β)))-1, so

(4.1) (n_0!)^β <= r^2 < ((n_0+1)!)^β.

**Lemma 4.1.** Let α,β > 0, μ >= 0, α-β(μ+1)<0. Then

(4.2) S^!_(α,β,μ)(r) ~ A_(n_0)+A_(n_0+1), r -> inf.

Proof:

- For k>=2, A_(n_0+k)/A_(n_0+1) = ((n_0+2)...(n_0+k))^α [(((n_0+1)!)^β+r^2)/(((n_0+k)!)^β+r^2)]^(μ+1) <= ((n_0+2)...(n_0+k))^α [2((n_0+1)!)^β/((n_0+k)!)^β]^(μ+1) = 2^(μ+1)((n_0+2)...(n_0+k))^(α-β(μ+1)) <= (4.1).
- A_(n_0+1)^(-1) sum_(k>=2) A_(n_0+k) <= 2^(μ+1) sum_(k>=2)((n_0+2)...(n_0+k))^(α-β(μ+1)) <= 2^(μ+1) sum_(k>=2)n_0^((k-1)(α-β(μ+1))) ~ 2^(μ+1)n_0^(α-β(μ+1))=o(1); hence sum_(k>=2) A_(n_0+k) ≪ A_(n_0+1).
- For k>=1 (k<=n_0), A_(n_0-k)/A_(n_0) = (n_0(n_0-1)...(n_0-k+1))^(-α) [((n_0!)^β+r^2)/(((n_0-k)!)^β+r^2)]^(μ+1) <= (n_0(n_0-1)...(n_0-k+1))^(-α)(2r^2/r^2)^(μ+1) =: 2^(μ+1)B_k <= (4.1).
- Pick integer q>1/α.
- (4.3) sum_(k=1..n_0) B_k = sum_(k=1..q) B_k + sum_(k=q+1..n_0) B_k.
- First sum o(1) (fixed number of o(1) terms).
- [p. 14] sum_(k=q+1..n_0) B_k <= n_0^(-α)sum_(k=q+1..n_0)(n_0-k+1)^(-αq) <= n_0^(-α)sum_(k=1..n_0)k^(-αq) = O(n_0^(-α)) <= q>1/α.
- Hence (4.3)=o(1).
- (4.4) sum_(k=1..n_0-1) A_(n_0-k) ≪ A_(n_0). The preceding ratio estimate treats k=n_0 as well. Together the two tails are o(A_(n_0)+A_(n_0+1)); (4.2) follows.

For evaluating the two summands, following [2, pp.417f], define

(4.5) x:=r^(2/β), v:=x/sqrt(2π), g:=Γ^(-1)(x), n_0=floor(g)-1=g-{g}-1,

(4.6) w:=W((log v)/e), u_0:=(log v)/w.

(4.7) u_0 log u_0-u_0=log v <= W(z)exp(W(z))=z; [2, eq. (63)].

**Theorem 1.3, proof.**

- (4.8) log n_0! = n_0 log n_0-n_0+(1/2)log n_0+O(1) = (g-{g}-1)(log g+O(1/g))-g+(1/2)log g+O(1) = g log g-g-(1/2+{g})log g+O(1) <= Stirling,(4.5).
- (4.9) Γ^(-1)(x) = u_0+1/2+O(1/(u_0 w)) <= assumed expansion [2, eq. (70)], stated there with one additional term but without proof. First-order Γ^(-1)(x)~u_0, i.e. (1.9), readily follows by retaining O(1/u) neglected after [2, eq. (62)] a few more lines.
- log n_0! = u_0 log u_0-u_0+(1/2)log u_0-(1/2+{g})log u_0+O(1) = u_0 log u_0-u_0-{g}log u_0+O(1) <= (4.8),(4.9).
- [p. 15] (4.10) n_0! = v exp(-{g}log u_0+O(1)) = r^(2/β) exp(-{g}log u_0+O(1)) <= (4.7).
- exp(-β{g}log u_0+O(1))+1=e^(O(1)).
- (4.11) A_(n_0) = (n_0!)^α/((n_0!)^β+r^2)^(μ+1) = r^(2α/β-2(μ+1)) exp(-α{g}log u_0+O(1)) = r^(2α/β-2(μ+1)) exp(-α{g}loglog r+O(logloglog r)) <= (4.10),(4.12).
- (4.12) W(z)~log z, z -> inf [3]; n_0 ~ 2 log r/(β loglog r), r -> inf <= (4.1),(4.9),(4.12).
- (4.13) A_(n_0+1) = ((n_0+1)!)^α/(((n_0+1)!)^β+r^2)^(μ+1) = (log r)^α exp(O(log^3 r))(n_0!)^α/((log r/loglog r)^β exp(O(1))(n_0!)^β+r^2)^(μ+1) = (log r)^α r^(2α/β) exp(-α{g}log u_0+O(log^3 r)) [ (log r/loglog r)^β r^2 exp(-β{g}log u_0+O(1))+r^2 ]^(-(μ+1)) = r^(2α/β-2(μ+1)) exp(α(1-{g})loglog r+O(log^3 r)) [ (log r/loglog r)^β exp(-β{g}log u_0+O(1))+1 ]^(-(μ+1)).
- (4.13) holds without any restriction on r as r -> inf. If {g}<=d_2<1, the term in large parentheses tends to inf (log u_0~loglog r by (4.6),(4.12)).
- (4.14) A_(n_0+1) = r^(2α/β-2(μ+1)) exp((α-β(μ+1))(1-{g})loglog r+O(log^3 r)) <= (4.13).
- R_0 := {r ∈ R : -α{g}>=(α-β(μ+1))(1-{g})}; R_1:=R\R_0.
- [p. 16] (4.15) S^!_(α,β,μ)(r) ~ A_(n_0), r ∈ R_0.
- (4.16) S^!_(α,β,μ)(r) ~ A_(n_0+1), r ∈ R_1.
- (4.15),(4.16) as stated follow by Lemma 4.1,(4.11),(4.14); then (1.7) follows using 0<d_1<={g}<=d_2<1 to make the loglog r term dominate the error; 1+o(1) absorbed in O(log^3 r) in the exponent.
- [note: the two leading exponents can coincide at α{g}=(β(μ+1)-α)(1-{g}); the displayed logarithmic estimates do not establish the individual asymptotic equivalences (4.15),(4.16) on the full sets stated, particularly near the transition. The two-term equivalence (4.2) is distinct. The assertion is retained.]

**Theorem 1.4, proof.**

- A_(n_0)<=r^(2α/β-2(μ+1)) exp(O(logloglog r)) <= (4.11); by Lemma 4.1 enough to bound A_(n_0+1).
- Fix arbitrary ε>0. If α(1-{g})<=ε, bound large parentheses of (4.13) below by 1 => A_(n_0+1)<=r^(2α/β-2(μ+1)) exp(ε loglog r+O(logloglog r)).
- Otherwise {g}<1-ε/α => (4.14) applies; coefficient of loglog r negative => A_(n_0+1)<=r^(2α/β-2(μ+1)) exp(O(logloglog r)).
- (4.17) For every ε>0, S^!_(α,β,μ)(r)<=r^(-2(μ+1-α/β)) exp(ε loglog r+O(logloglog r)).
- If (1.12) fails, there exist ε'>0, r_n -> inf with log(r_n^(2(μ+1-α/β)) S^!_(α,β,μ)(r_n)) >= 2ε' loglog r_n, contradicting (4.17) at ε=ε'. QED.

### §5 Power sequences: full expansion in a special case

[p. 16] S_μ(r):=sum_(n>=1) 2n/(n^2+r^2)^(μ+1), μ>3/2, r>0. S_μ(r)=2S_(1,2,0,0,μ)(r)+2/(1+r^2)^(μ+1).

- [p. 17] (5.1) S_μ(r)=c_μ int_0^inf e^(-rt)t^(μ+1/2)g_μ(t) dt <= [20, Theorem 4], with c_μ := sqrt(π)/(2^(μ-1/2)Γ(μ+1)), g_μ(t):=sum_(n>=1)n^(1/2-μ)J_(μ+1/2)(nt) (Schlömilch series).
- For Re(s)>3/2-μ, g_μ*(s)=sum_(n>=1)n^(1/2-μ-s)2^(s-1)Γ(μ/2+1/4+s/2)/Γ(μ/2+5/4-s/2) = 2^(s-1)ζ(s+μ-1/2)Γ(μ/2+1/4+s/2)/Γ(μ/2+5/4-s/2).
- ζ(s+μ-1/2) pole at š:=3/2-μ; Γ(μ/2+1/4+s/2) poles s_k:=-2k-μ-1/2, k ∈ N_0.
- Collect residues under Mellin inversion: as t ↓ 0, g_μ(t) ~ [2^(š-1)Γ(μ/2+1/4+š/2)/Γ(μ/2+5/4-š/2)]t^(-š) + sum_(k>=0) (-1)^k 2^(s_k) ζ(s_k+μ-1/2)t^(-s_k)/(k!Γ(μ/2+5/4-š/2)) = 2^(1/2-μ)t^(μ-3/2)/Γ(μ+1/2) + sum_(k>=0) (-1)^k 2^(-2k-μ-1/2)ζ(-2k-1)t^(2k+μ+1/2)/(k!Γ(k+μ+3/2)).
- [note: first expansion uses š in the sum's denominator, second uses the k-dependent argument; both retained.]
- Multiply by t^(μ+1/2), apply Watson's lemma in (5.1) [15,p.71] (parameters there μ=1/2, λ=our μ); simplify by Legendre duplication Γ(2k+2μ+2)=π^(-1/2)2^(2k+2μ+1)Γ(k+μ+1)Γ(k+μ+3/2).
- (5.2) S_μ(r) ~ (1/μ)r^(-2μ)+sum_(k>=0) 2(-1)^k ζ(-2k-1)Γ(k+μ+1)r^(-2k-2μ-2)/(Γ(μ+1)k!), r -> inf.
- ζ(-2k-1)=-B_(2k+2)/(2k+2), k ∈ N_0. [p. 18] Agrees with [17, Theorem 1], first term with Theorem 1.1 (α=1,β=2,γ=δ=0). Divergent series resembles [19, eq. (3.2)] except that [19]'s zeta argument eventually positive.
- Nonrigorous derivation: S_μ(r)=2r^(-2(μ+1))sum_(n>=1)n(1+n^2/r^2)^(-(μ+1)) = 2r^(-2(μ+1))sum_(n>=1)n sum_(k>=0)(-1)^k binom(k+μ,k)(n/r)^(2k); formally interchange sums and use “ζ(-2k-1)=sum_(n>=1)n^(2k+1)” to get 2r^(-2(μ+1))sum_(k>=0)(-1)^k binom(k+μ,k)r^(-2k)ζ(-2k-1) = sum_(k>=0) 2(-1)^k ζ(-2k-1)Γ(k+μ+1)r^(-2k-2μ-2)/(Γ(μ+1)k!). Heuristic misses dominant term r^(-2μ).

### §6 Application and further comments

[p. 18] **Corollary 6.1, proof.**

- (log n!)^α ~ (n log n)^α <= Stirling; similarly β. Theorem 1.2 with γ=α, δ=β and m=δ(α+1)/β-γ=1 ∈ N => result by (1.5).

[p. 19] **Proposition 6.2, proof.**

- Tail |sum_(n:b_n>r) a_n x^n/(b_n+r^2)^(μ+1)| <= sum_(n:b_n>r) |a_n||x|^n/(b_n+r^2)^(μ+1) <= r^(-2(μ+1)) sum_(n:b_n>r)|a_n||x|^n = o(r^(-2(μ+1))) <= absolute convergence.
- Main part sum_(n:b_n<=r) a_n x^n/(b_n+r^2)^(μ+1) = r^(-2(μ+1))sum_(n:b_n<=r) a_n x^n/(b_n/r^2+1)^(μ+1) = r^(-2(μ+1))(sum_(n:b_n<=r)a_n x^n+O(1/r)) = r^(-2(μ+1))(sum_(n>=0)a_n x^n+o(1)) <= b_n/r^2<=1/r, absolute convergence and b_n -> inf.
- Add tail; proposition follows.

## Computations

[p. 1-19] None reported; analytical arguments only.

## Remarks

[p. 3-4] The factorial case requires a two-term analysis; natural boundary prevents use of the same Mellin contour transfer as in the power-logarithmic case. Theorems 1.3 and 1.4 expressly conditional on inverse gamma expansion (4.9) from [2]. The error in (1.7) can be refined; d_1 and 1-d_2 can depend on r if tending to zero sufficiently slowly.

[p. 12] α=0 excluded from Theorems 1.3,1.4 because (4.4) needs α>0.

[p. 18-19] Generalize Theorems 1.1,1.2 to slowly varying functions a_n=n^α ℓ_1(n), b_n=n^β ℓ_2(n). Then D(s)=sum_(n>=2)a_n b_n^(s/2-(μ+1))=sum_(n>=2)n^(βs/2+α-β(μ+1)) ℓ_1(n) ℓ_2(n)^(s/2-(μ+1)). Dominating singularity still ŝ in (2.11) <= [1, Proposition 1.3.6], but its singular behavior for generic ℓ_1,ℓ_2 not easy to determine. Particular examples (loglog n)^γ or exp(sqrt(log n)) should be tractable; asymptotic transfer from Mellin transform already works for slowly varying functions under mild conditions [9].

[p. 19] Proposition 6.2 concerns |x|<1, Theorems 1.1-1.3 x=1 for special sequences. Alternating factor (-1)^n brings difficult cancellations, usually requiring explicit Mellin transform as in [17].

## Cites

[p. 19-21] Original reference numbers; only mathematical uses retained.

- [1] Bingham, Goldie, Teugels 1987: Proposition 1.3.6, slowly varying functions and abscissa in §6.
- [2] Borwein, Corless 2018: Gamma and factorial in the Monthly, pp.417f; (63) Lambert W inversion; (70) inverse gamma expansion assumed, unproved there; (62) first-order inversion.
- [3] Corless, Gonnet, Hare, Jeffrey, Knuth 1996: Lambert W asymptotics (4.12).
- [4] Costin, Huang 2009: lacunary series natural boundary.
- [6] Elbert 1982: classical Mathieu series expansion.
- [7] Flajolet, Fusy, Gourdon, Panario, Pouyanne 2006: obstruction to asymptotic transfer from a natural boundary.
- [8] Flajolet, Gourdon, Dumas 1995: Mellin inversion and asymptotic transfer for harmonic sums.
- [9] Flajolet, Odlyzko 1990: singularity transfer; slowly varying functions.
- [10] Flajolet, Sedgewick 2009: Chapter VIII, saddle-point bounds.
- [12] Friz, Gerhold 2015: asymptotic transfer, failure of naive Laplace approximation.
- [13] Grabner, Thuswaldner 1996: continuation and singular asymptotics of (2.5), Euler–Maclaurin/substitution (2.7), Mellin transfer Lemma 2.
- [14] Hardy, Riesz 1915: p.5, analyticity of Dirichlet series.
- [15] Olver 1974: p.71, Watson's lemma.
- [16] Paris 2011: discrete Laplace method.
- [17] Paris 2013: Theorems 1 and 3, power-sequence expansions, explicit Mellin transform.
- [18] Pogány, Srivastava, Tomovski 2006: alternating Mathieu expansion.
- [19] Srivastava 1988: related series (3.2).
- [20] Srivastava, Mehrez, Tomovski 2018: Theorem 4, integral representation (5.1).
- [22] Tomovski 2010: series used in Corollary 6.1.
- [24] Whittaker, Watson 1996: p.241, Γ and ψ residues at nonpositive integers.
