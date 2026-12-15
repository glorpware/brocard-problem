# K Gamma, exponential and logarithm

The factorial is Γ(n+1) and m^k is exp(k log m). These claims say what that viewpoint adds
to n! + p = m^k. Claim statuses are in [INDEX.md](../INDEX.md).

## K1 Logarithmic certificates

### K1.1 Size of the residual

Plain statement: if m > 0 and n! + p = m^k, then k·log m − log Γ(n+1) lies between p/m^k and p/n!.

Proof idea: log t ≤ t − 1, applied to both ratios.

Lean: `Brocard.GammaLog.residual_bounds`.

### K1.2 Integers are isolated

Plain statement: for positive integers A, B: |log B − log A| < log((A+1)/A) exactly when B = A.

Proof idea: the nearest other logarithm is log(A+1).

Lean: `Brocard.GammaLog.integer_log_isolation`. The same file shows
`next_integer_attains_radius`, so the radius cannot be enlarged.

### K1.3 Certificate for the equation

Plain statement: for m > 0 and n! + p > 0, m^k = n! + p exactly when |k·log m − log(Γ(n+1)+p)| is less
than log((Γ(n+1)+p+1)/(Γ(n+1)+p)).

Proof idea: K1.2 with A = n! + p.

Lean: `Brocard.GammaLog.factorial_power_certificate`.

The radius is about 1/n!, which is why numerical work cannot decide the square case for all n (G16).

## K2 Inverting the factorial

### K2.1 One root per cell

Plain statement: for n ≥ 1 and n! ≤ Y ≤ (n+1)!, there is exactly one x in [n+1, n+2] with Γ(x) = Y.

Proof idea: Γ is continuous and strictly increasing there.

Lean: `Brocard.GammaLog.gamma_cell_existsUnique`.

### K2.2 Where the root lies

Plain statement: for n ≥ 2, 0 ≤ u ≤ 1 and Γ(n+1+u) = Y:
(log Y − log n!)/log(n+1) ≤ u ≤ (log Y − log n!)/log n.

Proof idea: log Γ is convex, so its secant slopes are ordered.

Lean: `Brocard.GammaLog.gamma_inverse_cell_bounds`.

### K2.3–K2.6 (heuristic)

- K2.3 (unreviewed): a Lambert W expression gives an interval of width below 0.0301 for the real index,
  so at most one integer can be it.
- K2.4 (unreviewed): adding a fixed h to n! moves the real index by about h/(n!·log n); at n = 50 and
  h = 1 that is about 8.4·10⁻⁶⁶.
- K2.5 (unreviewed): limit laws when the base is random. They depend on the weights chosen.
- K2.6 (unreviewed): an exactly countable example of that dependence.

Numerical tables for K2.3–K2.5 would need the mpmath library; none were computed here.

## K3 Small and smooth shifts

These use the published estimates of J3.5, which were not read.

- K3.1 (unreviewed): for H = |p| ≥ 2, solutions with k ≥ 3 have n below the larger of 6·log H and a
  threshold from the primes of H.
- K3.2 (heuristic, scripts removed 2026-12-07): no n ≤ 4158 makes n! ± 2^1000 a cube or
  higher power.
- K3.3 (unreviewed): with K3.1, no n at all does. This inherits K3.1's status.
- K3.4 (unreviewed): if 2 ≤ |p| ≤ n², some prime of p exceeds n/3.
- K3.5 (unreviewed): shifts with only small primes must grow exponentially in n.
- K3.6 (unreviewed): for n ≥ 8, |p| ≤ n forces |p| to be a prime in (n/2, n].
- K3.7 (heuristic, scripts removed 2026-12-07): the 16 candidates left by that through n =
  100000, none a power.
- K3.8 (unreviewed): so for n ≤ 100000 only 3! + 2 = 2³, 4! + 3 = 3³, 5! + 5 = 5³ (needs K3.6).
- K3.9 (unreviewed): |b^j − n!| is at least the part of n! on the primes of b, from some index on.

## K4 Relative distance to powers of a fixed base

Draw n uniformly and ask whether some b^j lies within d·n! of n!. This is a statement about
relative size; a fixed shift like +1 corresponds to d = 1/n!, far below its reach.

K4.1–K4.18 give written proofs and finite computations. They separate independence
between bases from dependence between consecutive indices. The results are unconditional,
except that K4.14's faster rate requires its stated Diophantine lower bound. The proofs
and computations were refereed on 2026-12-09 by a fresh Claude agent (recorded in the
claims database). K4.8 and K4.18 are checked in Lean; every other proof is a written
proof.
[Analytic proofs](../docs/research/K4-factorial-phase-laws.md) ·
[Block laws and correlations](../docs/research/K4-adjacent-correlations.md) ·
[Quantitative pairs](../docs/research/K4-quantitative-pairs.md) ·
[Several bases](../docs/research/K4-multiple-bases.md) ·
[Weighted sampling](../docs/research/K4-weighted-sampling.md) ·
[Counts](../docs/research/K4-computation.md) ·
[Pair counts](../docs/research/K4-pair-computation.md)

Open after K4.1–K4.18: a discrepancy exponent beyond $1/3$ in K4.2; adjacent windows
whose tolerance changes with every index, and growing block lengths; joint independence
of the bases 2, 3, 5 and a polynomial Diophantine lower bound for the pair 2, 3; any
control at relative scale $1/n!$ or for a varying square base. No exclusion of solutions
of $n!+1=m^2$ follows from this section.

### K4.1 Fixed relative tolerance (derived)

Plain statement: fix a real base $b>1$. Uniformly for $0\le d<1$, the number of
$1\le n\le N$ with some integer $j\ge0$ satisfying $|b^j-n!|\le d n!$ is

$$
N\min\negthinspace\left(1,\frac{\log((1+d)/(1-d))}{\log b}\right)+O_b(N^{2/3}).
$$

At $d=0$ the limiting frequency is zero. At $d\ge(b-1)/(b+1)$ every index
satisfies the event, including equality at the threshold. Indices start at one;
the exponent zero and both tolerance endpoints are included.

Proof idea: the event is membership of $\log_b(n!)\bmod1$ in a closed circular
arc. K4.2 controls its count uniformly, including singleton endpoints and arcs
crossing zero. [Complete argument, §3](../docs/research/K4-factorial-phase-laws.md)

### K4.2 Quantitative discrepancy (derived)

Plain statement: for every fixed real $b>1$, the normalized interval
discrepancy of $\lbrace\log_b(n!)\rbrace_{n=1}^N$ is $O_b(N^{-1/3})$. The corresponding
unnormalized count error is $O_b(N^{2/3})$.

Proof idea: the exact trigamma series bounds the second derivative of
$\log_b\Gamma(x+1)$ between $1/((x+1)\log b)$ and $1/(x\log b)$.
A dyadic second-derivative estimate and Erdős–Turán with
$H=\lfloor N^{1/3}\rfloor$ give the rate. The constant depends on the fixed
base; no optimality claim is made. [Proof and inspected inputs, §§1–2](../docs/research/K4-factorial-phase-laws.md)

### K4.3 Two fixed bases (derived)

Plain statement: if fixed real bases $b_1,b_2>1$ have no common positive integer
power, their factorial logarithmic phases are jointly equidistributed on the
two-dimensional torus. Thus fixed relative-proximity events at the same index
have joint limiting frequency equal to the product of their marginal limits.
This applies to bases 2 and 3.

Proof idea: every nontrivial integer Fourier projection is a nonzero constant
times $\log(n!)$, so its normalized exponential sum tends to zero. This proves
qualitative joint equidistribution. It supplies neither the single-base error
rate for two bases nor independence across successive indices. Three or more
bases need an additional reciprocal-logarithm independence hypothesis.
[Precise quantifiers and proof, §5](../docs/research/K4-factorial-phase-laws.md)

### K4.4 Counts through one million (computed)

For $1\le n\le10^6$ at exactly 10% relative tolerance, the counts are **289359**
for base 2, **182010** for base 3, and **52876** for both. The historical values
are reproduced exactly.

Two methods agree on every one of **16 million** marginal indicators: bases
2 and 3 at eight exact rational tolerances, with counts saved at four cutoffs.
The tolerances are $1/10000,1/1000,1/100,1/20,1/10,1/4,1/2,3/4$; the cutoffs
are $1000,10000,100000,1000000$. Cumulative fixed-point logarithm enclosures
are compared with independently evaluated Stirling intervals using a signed
remainder and a different event predicate. Exact integer arithmetic resolves
every undecided endpoint. Both methods share the specified correctly rounded
Decimal logarithm, whose implementation is not independently audited here.

A third scan uses no logarithm, no Decimal and no floating point. It keeps
$n!/b^k\in[1,b)$ as an integer enclosure at scale $2^{256}$ and decides each event by
comparing integers. It reproduces every count and every stream digest of the report,
with no step left to an exact recomputation. The counts therefore do not rest on the
Decimal logarithm.
[Proof of the enclosures and tables](../docs/research/K4-computation.md) ·
[Compact report](../docs/data/k4-counts-1000000.json) ·
[Integer-only scan](../scripts/gamma/k4_integer.py)

### K4.5 Genuinely shrinking tolerances (derived)

Plain statement: for fixed $b>1$, $c>0$ and $0<\alpha<1/3$,

$$
\operatorname{card}\lbrace n\le N:\exists j\ge0,\ |b^j-n!|\le c n^{-\alpha}n!\rbrace
=\frac{2c}{(1-\alpha)\log b}N^{1-\alpha}
+O_{b,c,\alpha}(N^{2/3}+N^{1-3\alpha}).
$$

The one-sided windows above and below $n!$ each have half this leading
constant. This conclusion handles a tolerance that changes at each index.

Proof idea: both endpoint phases
$\log_b(n!)+\log_b(1\pm c n^{-\alpha})$ retain curvature comparable to
$1/x$. Their fractional-part sums cancel in an exact floor-count identity;
closed lower-endpoint hits are also controlled by discrepancy. A finite initial
segment is separated before any logarithm is taken. The threshold $1/3$ is the
reach of this error estimate, not a proved transition.
[Full proof and cutoff conditions, §4](../docs/research/K4-factorial-phase-laws.md)

### K4.6 Subsequential laws of factorial blocks (derived)

Plain statement: fix $b>1$ and a positive integer block length $r$. Along any
sequence $N_k\to\infty$ with $\log_b N_k\bmod1\to\tau$ on the circle, the
empirical law of $(\log_b(n!),\ldots,\log_b((n+r-1)!))\bmod1$, for uniformly
sampled starting indices $1\le n\le N_k$, converges to

$$
\bigl(U+j(\tau+\log_b T)\bmod1\bigr) _ {j=0}^{r-1},
$$

where $U,T$ are independent uniforms on $[0,1)$. These are all cluster laws.
For $r\ge2$ they are distinct as $\tau$ varies, so there is no global weak
limit. For $r\ge3$ each law is supported on the two-dimensional arithmetic-
progression torus, despite every individual coordinate being uniform.

Proof idea: for an integer Fourier vector $h$, set $A=\sum_jh_j$ and
$B=\sum_jj h_j$. Modes with $A\ne0$ have normalized size $O_{b,r,h}(N^{-1/2})$.
Modes with $A=0$ equal
$e(B\log_b N)/(1+2\pi i B/\log b)+O_{b,r,h}(\log N/N)$, where
$e(t)=\exp(2\pi i t)$. Fourier approximation identifies the complete family.
[Proof, §§3–4](../docs/research/K4-adjacent-correlations.md)

### K4.7 Oscillating adjacent proximity frequencies (derived)

Plain statement: fix $b>1$ and $0<d_0,d_1<(b-1)/(b+1)$. The proportion of
starting indices for which both $n!$ and $(n+1)!$ are within their respective
relative tolerances of powers of $b$ has **no limit**. It equals
$P_{b,d_0,d_1}(\log_b N\bmod1)+o(1)$ for an explicit continuous nonconstant
periodic function. Its subsequential limits form a nondegenerate interval.

Proof idea: integrate the overlap of the two logarithmic arcs against the
increment density $w_b(s)=(\log b)b^s/(b-1)$, $0\le s<1$, rotated by the
horizon phase. The first Fourier coefficient is nonzero for both nontrivial
arcs. The resulting absolutely convergent series has truncation error at most
$\log b/(2\pi^3K^2)$ after $K$ terms; this bound alone does not enclose
floating-point evaluation. [Integral, series and proof, §5](../docs/research/K4-adjacent-correlations.md) ·
[Illustration](../docs/research/figures/README.md)

### K4.8 Exact logarithmic window (formalized)

Plain statement: for real $F>0$, $b>1$, $0\le d<1$ and a natural exponent $j$,

$$
|b^j-F|\le dF\quad\Longleftrightarrow\quad
\frac{\log F+\log(1-d)}{\log b}\le j\le
\frac{\log F+\log(1+d)}{\log b}.
$$

Proof idea: rewrite the absolute-value bound as two positive inequalities,
apply monotonicity of the logarithm, and divide by $\log b>0$; every step is
reversible. The Lean statement has exactly these hypotheses and the closed
two-sided window.

Lean: `Brocard.FactorialPhase.relative_power_window_iff`, in
`Brocard/Gamma/RelativePowerWindow.lean`. It is part of the full project build
of 2026-12-09 (Lean 4.24.0, pinned Mathlib) and depends only on the axioms
`propext`, `Classical.choice` and `Quot.sound`.
This helper does not formalize the analytic distribution proofs.
[Lean source](../lean/Brocard/Gamma/RelativePowerWindow.lean)

### K4.9 Logarithmic index weights (derived)

Plain statement: weighting starting index $n$ by $1/(nH_N)$, where
$H_N=\sum_{n\le N}1/n$, gives a global limiting block law
$(U+jV\bmod1) _ {j=0}^{r-1}$ with independent uniform circle variables $U,V$.
Any two distinct positions are independent in this limiting law. Blocks of
three or more positions remain constrained by their arithmetic progression
and are not mutually independent. In particular, adjacent proximity events
have logarithmic density equal to the product of their marginal frequencies.

Proof idea: partial summation makes all Fourier modes except those with
$\sum h_j=\sum jh_j=0$ tend to zero; precisely those remaining modes identify
uniform measure on the progression torus. This uses a different sampling rule
from K4.6–K4.7. [Proof, §6](../docs/research/K4-adjacent-correlations.md)

### K4.10 Quantitative approximation of adjacent phases (derived)

Plain statement: fix a real base $b>1$, put $x_n=\log_b(n!)$ and
$\tau_N=\log_bN\bmod1$, and let $\mu_\tau$ be the law of
$(U,U+\tau+\log_bT\bmod1)$ with independent uniform $U,T$. Uniformly over
all circular arcs $I,J$, including locations, lengths and endpoints depending
on the horizon,

$$
\left|\frac1N\operatorname{card}\lbrace n\le N:(x_n,x_{n+1})\in I\times J\bmod1\rbrace
             -\mu_{\tau_N}(I\times J)\right|
\ll_b N^{-1/3}(\log(2N))^{2/3}.
$$

Proof idea: keep the full frequency dependence of mixed factorial phases,
including the discarded initial indices and the resonant line $h+k=0$.
Use arc majorants and a product minorant against the bounded target density,
then optimize the Fourier cutoff. The constant is not numerically evaluated.
[Complete proof](../docs/research/K4-quantitative-pairs.md)

### K4.11 Shrinking adjacent windows and their cluster coefficients (derived)

Plain statement: let $A_N(d_0,d_1)$ count the starting indices $1\le n\le N$
where $n!$ and $(n+1)!$ satisfy the two relative proximity conditions, and
let $P_{b,d_0,d_1}$ be the K4.7 profile. Uniformly in the tolerances,

$$
A_N(d_0,d_1)=NP_{b,d_0,d_1}(\tau_N)
               +O_b(N^{2/3}(\log(2N))^{2/3}).
$$

If the product of the two arc lengths dominates
$N^{-1/3}(\log(2N))^{2/3}$, this is a relative asymptotic. In particular,
for $d_N=cN^{-\alpha}$, $c>0$, $0<\alpha<1/6$,

$$
\operatorname{Clust} _ {N\to\infty}
\frac{A_N(d_N,d_N)}{N^{1-2\alpha}}
=\left[\frac{4c^2}{(\log b)(b-1)},
       \frac{4bc^2}{(\log b)(b-1)}\right].
$$

The tolerance $d_N$ is held fixed across all indices in each horizon.
This does not assert an adjacent theorem for tolerances changing with $n$.
The proof gives the triangular transition at the density jump; at
$N_j=\lceil b^j\rceil$, the count normalized by $N_j\ell_{N_j}^2$ tends to
$(b+1)\log b/(2(b-1))$. The exponent $1/6$ is not proved optimal.

Proof idea: apply K4.10 to the two shrinking arcs, retain the exact profile,
and integrate the density against the difference of two uniform arc points.
[Proof and transition formulas](../docs/research/K4-quantitative-pairs.md)

### K4.12 Several bases and their exact relation subtorus (derived)

Plain statement: for any finite fixed real bases $b_i>1$, set
$a_i=1/\log b_i$ and
$\Lambda=\lbrace h\in\mathbb Z^r:\sum_i h_i a_i=0\rbrace$. The factorial phase vector
converges to Haar measure on

$$
H=\lbrace z\in\mathbb T^r:h\cdot z=0\bmod1\text{ for every }h\in\Lambda\rbrace.
$$

This is a connected torus of dimension
$\dim_{\mathbb Q}\operatorname{span} _ {\mathbb Q}\lbrace a_i\rbrace$.
Full joint independence holds exactly when the reciprocal logarithms are
rationally independent. Pairwise irrational log ratios do not suffice:
reciprocal logs $(1,\sqrt2,1+\sqrt2)$ give the law $(U,V,U+V\bmod1)$.
No independence assertion is made for the integer triple $2,3,5$.

Proof idea: exact reciprocal-log relations give characters equal to one;
all other characters have vanishing factorial exponential averages.
A rational basis identifies the Haar image and its dimension.
[Complete proof](../docs/research/K4-multiple-bases.md)

### K4.13 Effective discrepancy for two integer bases (derived)

Plain statement: for fixed multiplicatively independent integers $b_1,b_2\ge2$,
the normalized rectangle discrepancy of the two factorial phases is
$O_{b_1,b_2}(1/\log N)$. The proof gives an explicit finite inequality with
numerical constants for every positive integer horizon and Fourier cutoff.
It yields a uniform simultaneous relative-proximity count error
$O_{b_1,b_2}(N/\log N)$.

Proof idea: distinct integer powers give
$|h_1/\log b_1+h_2/\log b_2|\ge (b_1b_2)^{-H}/(\log b_1\log b_2)$ for nonzero frequencies of size at most
$H$. Combine an explicit second derivative bound with a two-dimensional
arc approximation. The effective constants are conservative.

For bases 2 and 3 the finite inequality (5.1) of the note, minimized over the
Fourier cutoff, equals the trivial value 1 for every $N\le10^{13}$. It gives about
0.95 at $N=10^{14}$, 0.46 at $10^{20}$, 0.11 at $10^{50}$ and 0.05 at $10^{100}$
(floating-point evaluation of the formula). It carries no information about the
computed range $N\le10^6$ of K4.4 and K4.17.
[Finite bounds and proof](../docs/research/K4-multiple-bases.md)

### K4.14 Polynomial joint discrepancy under a Diophantine hypothesis (derived)

Plain statement: suppose fixed real bases $b_1,b_2>1$ and specified constants
$c>0,\kappa\ge1$ satisfy

$$
\left|\frac{h_1}{\log b_1}+\frac{h_2}{\log b_2}\right|
\ge c\Vert h\Vert_\infty^{-\kappa}
\quad\text{for every }h\in\mathbb Z^2\setminus\lbrace0\rbrace.
$$

Then their factorial-phase rectangle discrepancy is

$$
O_{b_1,b_2,c,\kappa}
\left(N^{-1/(\kappa+2)}(\log(2N))^{4/(\kappa+2)}\right).
$$

Proof idea: insert the stated lower bound into the finite Fourier inequality
and optimize the cutoff. The pair $e,\exp(1/\sqrt2)$ satisfies the hypothesis
with $\kappa=1$ by the integer norm $h_1^2-2h_2^2$. No such polynomial
lower bound is established here for bases $2,3$.
[Hypotheses, explicit constants and proof](../docs/research/K4-multiple-bases.md)

### K4.15 Complete classification for fixed power weights (derived)

Plain statement: weight starting index $n\le N$ by
$n^{-s}/\sum_{m\le N}m^{-s}$, with fixed real $s$, base $b>1$ and block length.
For $s<1$, including negative $s$, the cluster laws are
$(U+j(\tau+\log_bT_s)\bmod1) _ j$, where $T_s$ has density
$(1-s)t^{-s}$ on $(0,1)$, independently of uniform $U$.
For at least two positions these laws oscillate with the horizon and have
dependent pairs. At $s=1$, the limit is progression Haar as in K4.9.
For $s>1$, the limit is the exact atomic measure
$\zeta(s)^{-1}\sum_{n\ge1}n^{-s}\delta_{(x_n,\ldots,x_{n+r-1})}$.

Proof idea: summation by parts controls nonresonant characters; explicit
complex-power integrals control resonant characters. In the summable regime,
total variation is bounded by the omitted index-weight tail.
[Complete proof and weighted proximity profiles](../docs/research/K4-weighted-sampling.md)

### K4.16 Any approach to logarithmic sampling has the same limit (derived)

Plain statement: for every real sequence $s_N\to1$, the above weights with
exponent $s_N$ converge to the progression-Haar law $(U+jV\bmod1) _ j$,
regardless of the side or speed of approach. For each fixed integer character
$h$, writing $A=\sum_jh_j$ and $B=\sum_jjh_j$, the moment error from
$\mathbf1_{A=B=0}$ is

$$
O_{b,r,h}\left(|s-1|+\frac1{\log N}\right)
\quad\text{uniformly for }N\ge2,\quad3/4\le s\le5/4.
$$

Nonzero resonant characters with $A=B=0$ have target moment one. This is a
fixed-character bound, not a rate for discontinuous event probabilities.

Proof idea: uniform normalization inequalities and bounded weighted numerator
errors permit the exponent to vary with the horizon.
[Complete proof](../docs/research/K4-weighted-sampling.md)

### K4.17 Certified adjacent-pair counts (computed)

Plain statement: through one million starting indices, the two interval
algorithms of K4.4 agree on all 16 million adjacent proximity indicators
for bases 2 and 3 and the eight declared rational tolerances. The extra
factorial at index 1,000,001 is evaluated. At tolerance $1/10$, the counts
are 77,276 in base 2 and 28,819 in base 3.

Proof idea: decide each marginal event by cumulative fixed-point logarithms
and independently by anchored Stirling intervals, form the adjacent events,
and compare every indicator and the complete stream digests. Exact integer
controls, endpoint tests, and all 134 recorded horizons are documented.
The integer-only scan of K4.4 forms the same adjacent events from its own masks
and reproduces the counts and the pair-stream digest at all 134 horizons.
[Computation record](../docs/research/K4-pair-computation.md) ·
[Certificate](../docs/data/k4-pairs-1000000.json) ·
[Integer-only scan](../scripts/gamma/k4_integer.py)

### K4.18 Exact reciprocal-log resonance (formalized)

Plain statement: for any finite set of indices, real coefficients $c_i$,
real inputs $b_i,F$, using total real logarithm and division,

$$
\sum_i c_i\frac{\log F}{\log b_i}
=\log F\sum_i\frac{c_i}{\log b_i}.
$$

A zero reciprocal-log sum therefore gives an exact zero phase sum.
The analytic application restricts to $F>0$, $b_i>1$ and integer coefficients.

Proof idea: distribute $\log F$ over the finite sum and commute real
multiplication. The Lean declarations verify these exact identities only; the
Haar and discrepancy arguments remain written proofs. The identity is a helper
for K4.12, which uses it in the easy direction only.

Lean: `Brocard.FactorialPhase.reciprocal_log_resonance`, supported by
`Brocard.FactorialPhase.sum_log_phases_eq_log_mul_sum`, in
`Brocard/Gamma/LogResonance.lean`. Both are part of the full project build of
2026-12-09 (Lean 4.24.0, pinned Mathlib) and depend only on the axioms
`propext`, `Classical.choice` and `Quot.sound`.
[Lean source](../lean/Brocard/Gamma/LogResonance.lean)

## K5 Consecutive indices

### K5.1 Two ratio pairs

Plain statement: for naturals n ≥ 2 and D > 1: if n·D·(E−1) = (n+1)²·(D−1), then (D, E) is
(n+1, n+2) or ((n+1)², n+3).

Proof idea: D divides (n+1)² and n divides D − 1.

Lean: `Brocard.LogRun.ratio_classification`.

### K5.2 No three in a row

Plain statement: for n ≥ 1, b ≥ 2 and any integer p, the numbers n! + p, (n+1)! + p, (n+2)! + p are not
all powers of b.

Proof idea: for n ≥ 2 their ratios would satisfy K5.1, and neither pair consists of
comparable powers; n = 1 (values 1+p, 2+p, 6+p) is handled directly.

Lean: `Brocard.LogRun.no_three_from_one`. Two in a row happens: 2! + 2 = 2² and
3! + 2 = 2³.

### K5.3 Real analogue

Plain statement: for real x > 0 and D > 1: some shift p gives Γ(x+2)+p = D·(Γ(x+1)+p) and
Γ(x+3)+p = E·(Γ(x+2)+p) exactly when (D−1)(x+1)² = x·D·(E−1), and then
Γ(x+1)+p = x·Γ(x+1)/(D−1).

Proof idea: the Gamma recurrence gives both differences.

Lean: `Brocard.GammaLog.gamma_three_ratios`.

### K5.4 (heuristic)

The divisibility chains T_n | T_(n+1) | T_(n+2) are only p = 0 and one family with n + 2
composite. Checked for every shift with n ≤ 30 by one program.
