L125 | pp 1-4 of 4 | done

# The distribution of divisors of N!

## Results

[p. 1] Let X_j be uniform on {log d : d|j!}; F_j is its normalized distribution function (expectation 0, variance 1). Let p_i be the ith prime, χ_I the indicator of interval I.

**Theorem 1.** F_j converges completely to the distribution ψ with density ρ given by the infinite convolution

(1.a) ρ = X_1 * X_2 * ...,

where the convolution factors are

(1.b) X_i = (2ξ_i)^(-1) χ_[-ξ_i,ξ_i],  ξ_i = σ log p_i/(p_i-1),  σ = ((1/3) sum_p (log p/(p-1))^2)^(-1/2).

Moreover, for any ε > 0,

(1.c) sup_x |F_j(x)-ψ(x)| ≪_ε j^(-1/3+ε).

Let ρ_N = X_1 * ... * X_N. The sequence of splines {ρ_N}_(N=1..inf) converges to ρ.

[p. 1-2] **Theorem 2.** For N > 1,

(2.a) ρ_N = A_N sum_(j=1..2^(N-1)) s_N(j) (<θ_N(j)+x>^(N-1) + <θ_N(j)-x>^(N-1)),

where

(2.b) A_N = (1/(4(N-1)!)) prod_(j=1..N) ξ_j^(-1),
s_N(j) = 2^(1-N)(-1)^(sum_(0<i<N) ε_i(j)),
θ_N(j) = ξ_1 + sum_(0<i<N) (-1)^ε_i(j) ξ_(i+1),
ε_i(j) = floor(2{j 2^(-i)}),
<x>^M = x^M sgn(x).

The braces in ε_i(j) denote fractional part.

[p. 2] The nodes of ρ_N are the 2^N distinct points {±θ_N(j)}_(j=1..2^(N-1)) <= logs of primes linearly independent over Q. Its support is an interval symmetric about 0 of length ≪ log N.

**Theorem 3.** As x -> inf, both 1-ψ(x) and ρ(x) are o(exp(-exp((σ^(-1)-ε)x))) for any ε > 0.

## Notation

[p. 1-2] X_j is used both for the original random variable and for the convolution density in (1.b), as in the paper. All logs natural; * is convolution, hats denote Fourier transforms (ψ̂ is the characteristic function of ψ), p runs over primes; ψ, ρ, ρ_N, σ, ξ_i, A_N, s_N, θ_N, ε_i and signed powers <x>^M as above.

[p. 2] For positive integer n,

(1.d) μ_n(j) = (12^(-1) sum_(p^α || j!) (((α+1)^n-1)(log p)^n))^(1/n).

(1.e) j! = p_1^α_1 ... p_k^α_k,  α_i = sum_(l>0) floor(j p_i^(-l)).

(1.f) B_n = 4n int_0^inf (exp(2πt)-1)^(-1) t^(2n-1) dt (Bernoulli numbers in the paper's convention).

## Proofs

[p. 2-3] **Theorem 1.**

- Use Theorem 1 of [2], stated in the paper in this special case:

**Theorem (unnumbered, from [2]).** A necessary and sufficient condition for F_j to converge to a distribution ψ is that for each n the limits a_n = lim_(j->inf) μ_(2n)/μ_2 exist. Then ψ̂ is entire and in |z| < 1/4 is given by

(1.g) ψ̂(z) = exp(-sum_(n>0) (6B_n/(n(2n)!))(a_n z)^(2n)),

with B_n from (1.f).

- From the prime factorization and valuation formula (1.e),

(1.1) α_i = j/(p_i-1) + O(log j/log p_i),

and for any ε > 0,

(1.2) (μ_(2n)(j))^(2n) = (j^(2n)/12) sum_p (log p/(p-1))^(2n) (1+O_ε(j^(ε-1)))^(2n).

- Thus the limits a_n exist <= (1.2); near 0 the limit characteristic function is

(1.h) ψ̂(t) = exp(-sum_(n>0) (4^n B_n/((2n)(2n)!)) sum_(k>0) (ξ_k t)^(2n))
= exp(sum_(k>0) int_0^(ξ_k |t|) (cot x - x^(-1)) dx)
= prod_(k>0) sin(ξ_k t)/(ξ_k t).

- ρ = X_1 * X_2 * ... <= (1.h), the characteristic functions of (1.b).
- Rate: Berry-Esseen inequality [1], for all T > 0,

(1.3) sup_x |F_j(x)-ψ(x)| ≪ 1/T + int_(-T)^T |F̂_j(t)-ψ̂(t)|/|t| dt.

- Use the representations from [2]:

(1.i) F̂_j(t) = exp(-sum_(n=1..inf) (6B_n/(n(2n)!))(μ_(2n)/μ_2)^(2n) t^(2n)) = prod_(i=1..k) R_i(t),

(1.j) R_i(t) = sin(t(α_i+1) log p_i/(2μ_2))/((α_i+1) sin(t log p_i/(2μ_2))).

[p. 3]

- (1.1), (1.2) =>

(1.4) R_i(t) = sin(ξ_i t)/(ξ_i t) + O_ε(p_i/(j^(1-ε) log p_i) + t^2 log^2 p_1/j^(2-ε)).

[note: the second numerator in (1.4) is printed with p_1, not p_i; retained as printed.]

- Let 0 < η < 1/2 and 1 ≪ t ≪ j^η. Since ξ_i ≍ i^(-1), Stirling's formula on the product representations gives

(1.k) |F̂_j(t)|+|ψ̂(t)| ≪ sqrt(t) exp(-t).

- Further suppose t^2 = O(j^η). Use (a sin x)^(-1) sin(ax) = 1+O((1+a^2)x^2) to get

(1.l) prod_(i=j^η..k) R_i(t) = 1+O_ε(T^2 j^(-η)).

- Tail of product for ψ̂ similarly small; apply (1.4) to product for F̂_j:

(1.m) |F̂_j(t)-ψ̂(t)| ≪ sqrt(t) exp(-t) for 1 ≪ t ≪ j^η;
|F̂_j(t)-ψ̂(t)| ≪_ε t^(5/2) exp(-t)/j^η + j^(ε+2η-1) for 1 ≪ t^2 = O(j^η).

- Small t: base the estimate on (1.4). Using (1.2),

(1.n) (μ_(2n)/μ_2)^(2n) = (4^n/12) sum_(k>0) (ξ_k(1+O_ε(j^(ε-1))))^(2n),

hence

(1.o) F̂_j(t) = ψ̂(t(1+O(j^(ε-1)))).

- ψ̂'(t) is Lipschitz for small t and ψ̂'(0) = 0 =>

(1.p) |F̂_j(t)-ψ̂(t)| ≪ t^2 j^(ε-1) for |t| < 1/4.

- Insert estimates (1.m), (1.p) in (1.3) with T = j^η, η = 1/3+ε => stated rate (1.c).

[p. 3-4] **Theorem 2.**

- Let t_N(x) = (-d/dx)^N cos x. Then

(2.c) prod_(j=1..N) sin ξ_j = sum_(j=1..2^(N-1)) s_N(j)t_N(θ_N(j)).

- Fourier inversion, (2.c) =>

(2.1) ρ_N(x) = lim_(ε->0) (4(N-1)! A_N/π) sum_(j=1..2^(N-1)) s_N(j) int_ε^inf cos(ux)t_N(θ_N(j)u) du/u^N.

- Assume N > 1 odd, N = 2n+1; put η^+ = |θ_N(j)+x| and η^- = |θ_N(j)-x|. Then the integral in (2.1) is

(2.2) (-1)^n (<θ_N(j)+x>^(N-1) int_(η^+ ε)^inf sin u/(2u^(2n+1)) du + <θ_N(j)-x>^(N-1) int_(η^- ε)^inf sin u/(2u^(2n+1)) du).

- Use the antiderivative

(2.d) int sin u/u^(2n+1) du = (-1)^n (H_n(u) + (1/(2n)!) int sin u/u du),

where

(2.e) H_n(u) = (1/(u(2n)!)) sum_(k=0..n-1) ((-1)^k (2k)!/u^(2k)) (cos u + ((2k+1)/u) sin u).

- (2.2) becomes, as printed,

(2.f) <θ_N(j)+x>^(N-1) (π/(4(2n)!)+o(1)-H_n(η^+ ε))
+ <θ_N(j)-x>^(N-1) (π/(4(2n)!)+o(1)-H_n(η^- ε)).

[note: (2.2) has a factor 1/2 in each integrand; substitution of (2.d) into it appears to require a factor 1/2 on the H_n terms of (2.f), absent in the source.]

- Hence ρ_N is represented by

(2.3) A_N sum_(j=1..2^(N-1)) s_N(j)(<θ_N(j)+x>^(N-1)+<θ_N(j)-x>^(N-1))
- lim_(ε->0) (4(N-1)! A_N/π) sum_(j=1..2^(N-1)) s_n(j)(<θ_N(j)+x>^(N-1) H_n(η^+ ε) + <θ_N(j)-x>^(N-1) H_n(η^- ε)).

[note: the second sum in (2.3) is printed with s_n(j), not s_N(j); retained.]

[p. 4]

- View ξ_i as indeterminates, ρ_N a function of ξ_i and x. If ξ_i and x are algebraic, both ρ_N(x) and the first term of (2.3) are algebraic.
- Since π is transcendental, the limit as ε -> 0 of the sum in the second term is either transcendental or zero.
- H_n is meromorphic with rational coefficients in its Laurent expansion at zero => the limit must be zero. Thus (2.a).
[note: the proof is written for odd N only, although Theorem 2 states N > 1. The source does not spell out the even-N argument or the extension from algebraic ξ_i,x to general real arguments.]

[p. 4] **Lemma (unnumbered).** For any ε > 0, ρ̂(iy) ≪_ε exp((σ+ε)y log y) as y -> inf.

- From the product representation,

(3.a) ρ̂(iy) ≪ prod_(k=1..inf) (ξ_k y)^(-1) sinh(ξ_k y) = exp(sum_(k=1..inf) log((ξ_k y)^(-1) sinh(ξ_k y))).

- Since x^(-1) sinh x < exp(x) for x >= 1/2, and ξ_k ~ σ k^(-1),

(3.b) sum_(k<=3σy/2) log((ξ_k y)^(-1) sinh(ξ_k y)) <= (σ+ε)y log y

for any ε > 0, provided y sufficiently large depending on ε.

- If |x| < 1, log(sinh x/x) ≪ x^2, so the paper writes

(3.c) sum_(k>3σy/2) ((ξ_k y)^(-1) sinh(ξ_k y)) ≪ y.

[note: the logarithm is missing from this displayed tail sum in the source; without it the summands tend to 1. The preceding small-x estimate is for the logarithm.]

- Combine estimates to obtain the lemma.

[p. 4] **Theorem 3.**

- Let f(x) = χ_[y,inf)(x) exp(-α(y)x), g(x) = exp(α(y)x)ρ(x), h_λ(x) = (1/(2λ))χ_[-λ,λ](x), where α(y) to be chosen, λ > 0.

(3.d) 1-ψ(y) = int (f*h_λ)(x)g(x) dx + int g(x)(f(x)-(f*h_λ)(x)) dx.

- Parseval on first integral => (3.d) equals

(3.e) int ((1/sqrt(2π)) exp(-α(y)y+ity)/(α(y)-it)) ((1/sqrt(2π)) sin(tλ)/(tλ)) ρ̂(t+iα(y)) dt + int exp(α(y)x)ρ(x)H(x) dx,

where

(3.f) H(x) = (1/(2λ)) int_(-λ)^λ (f(x)-f(x-t)) dt.

- Directly from (3.f):

(3.g) H(x) = 0 if x < y-λ;
H(x) = exp(-α(y)x)(1-sinh(λα(y))/(λα(y))) if x > y+λ;
H(x) ≪ exp(-α(y)(y-λ)) if y-λ <= x <= y+λ.

- Assume α(y) -> inf as y -> inf and λ = o(α(y)^(-1)); bound ρ̂(iα(y)) by the Lemma =>

(3.h) 1-ψ(y) ≪_ε λ^(-1) exp(-α(y)(y-(σ+ε) log α(y))) + λρ(y-λ).

- Choose α(y) = exp((σ+ε)^(-1)y-1). Note ρ(y+1) < 1-ψ(y). Thus for any ε_0 > 0,

(3.i) ρ(y+1) ≪_(ε_0) λ^(-1) exp(-exp((σ^(-1)-ε_0)y)) + λρ(y-λ).

- Choose λ = exp(-(1/2) exp((σ^(-1)-ε_0)y)); conclusion follows since ε_0 > 0 arbitrary.

## Computations

[p. 2] ρ_N is difficult to calculate because of its complexity. The two representations of ψ̂ (product and exponential series in (1.h), see [2]) were used instead to obtain the numerical approximation in the Conjecture below. The computation has not been independently verified. Domain |x| < 3, error claimed < .001; no truncation parameters, algorithmic details or timings reported.

## Remarks

[p. 2] **Conjecture (unnumbered).** Let f(x) = exp(-.954-.434x^2-.011x^4). Then |f(x)-ρ(x)| < .001 for |x| < 3. Not independently verified.

The paper notes ψ concentrates mass about the origin more strongly than the Gaussian distribution; Theorem 3 gives its tail result.

## Cites

[p. 2-4]

[1] Feller 1966: Berry-Esseen inequality (1.3).

[2] Vose 1985: Theorem 1 (necessary and sufficient limit criterion, entire characteristic function and local expansion (1.g)); characteristic-function representations (1.h), (1.i), (1.j).
