# Hostile review: the random coprime factorial-split law

## Review record and decision

**Final decision: passed for I4.4, I4.6, the strengthened I4.7, and I4.9.**
No remaining invalid inference was found in the integrated written proofs.
The explicit positive-width hypothesis and integer-cutoff clarification
requested during review have been incorporated.

- Date: **2026-12-09**.
- Reviewer: **OpenAI ChatGPT, research subagent `/root/clone_repository`**.
  This reviewer is separate from the subagent that wrote the probabilistic
  theory and the root agent responsible for its integration.
- Branch: `research/I4-random-coprime-split-law`.
- Base commit: `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`.
- Reviewed core source: `branches/I4-random-coprime-splits.md`, SHA-256
  `64cc280f59c2996b79f7ee59f2520dd8770cd588b62e7821ea265cdf61de4b5b`.
  This snapshot contains I4.4, I4.6 and I4.7, including the width correction.
- **Final integrated source reviewed and hash-checked:** the same branch file,
  SHA-256 `2e138fa2836857fef9908d10630e315c035f751787ff7ec572b769d93b22c610`.
  This is the frozen source containing the stronger exponential-tail local
  bound, I4.9's complete proof, and the finite-computation scope statements.

This is an independent AI hostile-referee review. It is not human review, a
novelty assessment, an audit of the whole repository, or Lean verification.
The review covers mathematical hypotheses, the probability-space convention,
limit passages, signs, constants, exceptional small primes, and the separation
between macroscopic distribution laws and microscopic factor-gap events.
It does not certify the numerical output of I4.5 or I4.8; their computation
records must provide their own ranges and independent methods.

The reviewed results are unconditional. The standing abc hypothesis is not
used in any reviewed derivation.

## 1. The experiment, orientation and common coupling

For `n>=4`, every prime at most `n` still has positive exponent in `n!/4`.
In particular, the exponent at two is at least one. Choosing independently
which factor receives each full prime-power block therefore describes all
ordered coprime factorizations, including factors equal to one, uniformly.

The stated orientation

$$
X_n=(\log v-\log u)/n
$$

agrees with assigning sign `+1` when a block goes to `v`. Reversing the
orientation would preserve the symmetric distribution, but the text correctly
fixes one convention. Sorting the factors produces `|X_n|`, not the signed
law itself.

The common-sign coupling is explicitly specified: one sign at each prime is
reused for all `n`. This is necessary for the almost-sure assertions. The
theorem does not claim almost-sure convergence when the entire assignment is
redrawn independently at every `n`.

## 2. Existence, convergence and almost-sure conclusions

The coefficient square-sum

$$
V=\sum_p(\log p/(p-1))^2
$$

is finite by comparison with the corresponding sum over all integers.
Orthogonality gives convergence in `L^2`; the cited independent centered
summable-variance theorem supplies almost-sure convergence of the prime
series. For each fixed prime, Legendre's formula gives coefficient convergence.
The bounds `0<=b_(n,p)<=a_p` and summability of `a_p^2` justify passage from
fixed-prime convergence to convergence of the complete coefficient square-sum.

The full almost-sure convergence of `X_n` is not inferred from `L^2`
convergence alone. For each error series, the elementary inequality
`cosh(t)<=exp(t^2/2)` gives the variance-proxy exponential-moment bound.
Fatou passes it to the infinite series; the resulting two-sided exponential
tail bound is summable in `n` using the proved elementary
`E_n=O(log^2(n)/n)`. The first Borel--Cantelli lemma then applies without any
independence assumption across the different errors `X_n-X`.

An independent check of this conclusion is also available from the sharper
bound. Along `n=j^2`, the mean-square errors are summable. Between successive
squares, write `S_n=sum_p epsilon_p v_p(n!) log p`; then
`|S_n-S_m|<=(n-m)log n` and `|S_m|<=m log m`. These bounds give a deterministic
`O(log j/j)` interpolation error between `X_n` and `X_(j^2)`. This separately
confirms full almost-sure convergence under the same coupling.

## 3. Exponential decay and the analytic strip

The infinite cosine product converges uniformly on compact real intervals,
because `|1-cos(t a_p)|<=t^2 a_p^2/2` there and the coefficient squares are
summable. It is the characteristic function of the limiting random variable.

The claimed sufficient strip `|Im z|<pi/4` follows from the stated estimate,
without an implicit uniformity assumption about prime distribution. Fix
`c<pi/4`, then choose `C>2/pi` with `c<1/(2C)`. For
`y=C|t|log|t|`, the decreasing coefficient function satisfies
`|t|a(y)->1/C<pi/2`. Consequently every tail argument lies in the region where

$$
|\cos s|\le\exp(-s^2/2).
$$

The prime-square tail asymptotic yields

$$
\frac{t^2}2\sum_{p>y}a_p^2
=\left(\frac1{2C}+o(1)\right)|t|.
$$

All discarded factors have modulus at most one. Thus the full characteristic
function is eventually bounded by `exp(-c|t|)` for each fixed `c<pi/4`.
Fourier inversion gives a bounded continuous density. On every compact
substrip one can choose `c` larger than the absolute imaginary parts;
the integrable exponential majorant justifies holomorphic extension and
all real derivatives. The proof asserts a sufficient strip, not a maximal one.

## 4. Strict positivity and non-Gaussianity

Strict positivity is supported by a complete argument, not by a numerical
plot or by full support alone. Split the ordered primes into alternating
subsequences. Their square tails each have asymptotic half the full tail:
the difference of the two tails is an alternating decreasing series bounded
in absolute value by its first term, which is negligible compared with the
full tail. Applying the same cosine estimate gives analytic probability
densities for both independent half-series.

Each such density is nonnegative, is not identically zero, and has only
isolated real zeros by analyticity. For every fixed `x`, the first density
at `x-y` is therefore positive outside a countable set. The second half-law
has a density and assigns that set measure zero. Their convolution is
strictly positive at every real `x`. Continuity identifies this convolution
with the Fourier-inversion density everywhere, rather than only almost
everywhere.

The fourth-moment identity has a justified infinite-series limit: the fourth
moment of any finite tail is at most three times its squared tail variance,
so the partial sums converge in `L^4`. Hence

$$
\mathbb E X^4-3(\mathbb E X^2)^2=-2\sum_p a_p^4<0.
$$

This rules out a centered Gaussian. Symmetry fixes the mean at zero, so an
uncentered Gaussian is not an alternative. The persistence of small-prime
weights explains the failure of a Gaussian limit; the argument does not
apply a central limit theorem to an array with a vanishing largest weight.

## 5. Exact error identity and the finite upper bound

Legendre's identity gives exactly

$$
a_p-b_{n,p}
=\frac{s_p(n)\log p}{n(p-1)}
 +\frac{2\mathbf1_{p=2}\log2}{n}
\qquad(p\le n).
$$

Orthogonality therefore yields I4.6.1, including the coefficient at two and
the entire omitted-prime tail.

The digit inequality is valid for every integer base at least two, not only
prime bases. If `n` has digits `d_j`, then `product(d_j+1)` counts distinct
subdigit integers in `[0,n]`. Concavity of the logarithm places
`log(d+1)` above the chord connecting `d=0` and `d=p-1`. Combining the two
bounds proves I4.6.3. As a separate exact sanity check, the reviewer verified
the equivalent integer inequality

$$
p^{s_p(n)}\le(n+1)^{p-1}
$$

for all 49,000 pairs `1<=n<=1000`, `2<=p<=50`. This finite check is not the
proof of the unrestricted inequality.

The finite error bound correctly adds the cross term and square of the
extra correction at two. Its tail uses `p/(p-1)<=(n+1)/n` for `p>n`, then
compares the decreasing function `(log x/x)^2` with its integral. The
restriction `n>=4` keeps that comparison in the decreasing region. The
integral and every displayed constant in I4.6.4 are correct.

## 6. Independent check of the sharp constant

The reviewer independently derived the two contributions before reading the
final assembly.

For the tail, replacing `(p-1)^(-2)` by `p^(-2)` incurs only
`O(log^2(y)/y^2)`. Partial summation gives a boundary term asymptotic to
`-log y/y` and a positive integral asymptotic to `2log y/y`. Their sum
therefore has leading coefficient one. The prime-counting relative error is
uniformly small for all `x>=y` as `y` tends to infinity, so the unbounded
integration range introduces no missing limit exchange.

For the inside contribution, fix `0<eta<1` before taking `n` to infinity.
On `eta n<=p<=n`, eventually `p^2>n`, and the exact error decomposition is

$$
\frac{\log p}{n}\lbrace n/p\rbrace+\frac{\log p}{p(p-1)}.
$$

The second term and its cross terms are negligible uniformly at this fixed
`eta`. The scaled prime-counting measures converge to Lebesgue measure;
`{1/x}^2` is bounded and has finitely many discontinuities on `[eta,1]`, so
step-function approximation justifies its use as a test function. This gives
the integral over `[eta,1]`. The small-prime contribution has normalized
limsup at most `eta` by the digit bound and the prime number theorem.
Only after these fixed-`eta` limits is `eta` sent to zero. The correction
at two is `O(log n/n^2)` and does not affect the coefficient.

On each unit interval after the change of variable `t=1/x`, the integral is

$$
2-\frac1{k+1}-2k\log(1+1/k).
$$

The partial sum through `K` is exactly

$$
2K+1-H_{K+1}-2K\log(K+1)+2\log(K!).
$$

Stirling and the defining harmonic-number limit for Euler's constant give
`log(2pi)-gamma-1`. Adding the tail coefficient one proves

$$
E_n\sim(\log(2\pi)-\gamma)\frac{\log n}{n}.
$$

The stated approximate constant `1.2606614015` is consistent with this
expression. No finite cutoff follows from this qualitative asymptotic.
The Wasserstein statements are upper bounds supplied by the exhibited
coupling, with no unsupported claim that this coupling is optimal.

## 7. Strengthened Kolmogorov bound and the local scale

The final version correctly uses the exponential deviation bound already
established for the common-sign error. The two coupling comparisons give

$$
d_K\le Mh+2\exp(-h^2/(2E_n)).
$$

For `0<E_n<1`, taking `h=sqrt(2E_n log(1/E_n))` makes the second term exactly
`2E_n`. The sharp error asymptotic implies
`log(1/E_n)~log n`, so the first term is `O(log n/sqrt n)` and the second
is smaller. This proves the strengthened I4.7.1 without an unsupported
normal approximation or an unproved smoothing theorem. The condition
`0<E_n<1` holds eventually; positivity follows already from the omitted
infinite prime tail.

The retained Chebyshev alternative also remains correct for every `n>=4`:
`d_K<=Mh+E_n/h^2`, optimized at `h=(2E_n/M)^(1/3)`, has constant
`3*2^(-2/3)`. Here `M>0` and finite because it is the supremum of a bounded
probability density. No continuity of the discrete distribution functions
is assumed.

For the half-open interval `(x,x+w]`, subtracting the two endpoint
distribution functions contributes at most `2d_K/w`. The bounded derivative
of the limiting density contributes at most `||f'||_infinity*w/2` to the
normalized integral average. Both bounds are uniform in `x`, which justifies
the uniform supremum over the whole real line in I4.7.2.

**Correction requested and incorporated:** the theorem statement now requires
`w_n>0` eventually. The former conditions `w_n->0` and a positive scale
being `o(w_n)` did not, by themselves, exclude negative widths. The proof
already used `w>0`; the statement has been brought into agreement with it.

The proved width condition is now `log n/sqrt n=o(w_n)`, not the weaker
cube-root condition in the initial draft. The comparison with R4.3 is also
correctly qualified: for each fixed `0<b<1`, widths at least
`exp(-(log n)^b)` exceed the proved scale by a factor tending to infinity.
This covers that portion of the range for the normalized variable. The
argument does not establish all `b<3/2`, widths with `b>=1`, or the separate
RH variant, and it makes no assertion for arbitrary shrinking widths.

## 8. I4.9: atom barrier and the two gap widths

**The final integrated I4.9 proof passes.** Unique factorization makes all
`2^pi(n)` ordered block assignments distinct. The function
`u -> log(N_n/u^2)/n` is injective on positive `u`, so their log-ratios
remain distinct; every atom has mass `2^(-pi(n))`.

For a symmetric interval of half-width `h_n>0`, the normalized probability
is therefore zero or at least `1/(2^(pi(n)+1) h_n)`. If
`2^pi(n) h_n->0`, the latter lower bound tends to infinity. A sequence with
these alternatives cannot converge to a finite positive value. Strict
positivity and boundedness of `f` from I4.4 justify applying this conclusion
to `f(x)` at every fixed real center. This step does not require any claim
about whether further Brown pairs exist.

The exact identity

$$
|v-u|=2\sqrt{N_n}\sinh(n|X_n|/2)
$$

is consistent with the fixed orientation and the absolute value. Hence the
plateau half-width

$$
h_n=(2/n)\operatorname{arsinh}(n/(2\sqrt{N_n}))
\sim1/\sqrt{N_n}
$$

corresponds to the factor-gap bound `|v-u|<=n`. The zero gap is impossible
for coprime factors of `N_n>1`. If a gap `d` satisfied `2<=d<=n`, one of
its prime divisors would be at most `n`, hence would divide `N_n`; dividing
one factor and their difference would make it divide both factors, a
contradiction. Therefore the plateau contains precisely unit-gap splits.

There is at most one positive unordered pair `a,a+1` with
`a(a+1)=N_n`, and it exists exactly when `n!+1=(2a+1)^2`. Both orientations
are counted, so the probability is exactly
`2^(1-pi(n))` times the indicator of that square condition. In particular,
the factor of two in I4.9.1 is correct.

The branch distinguishes the plateau width from the literal unit-gap
half-width

$$
h_n^{(1)}=(2/n)\operatorname{arsinh}(1/(2\sqrt{N_n}))
\sim1/(n\sqrt{N_n}).
$$

Both windows contain the same atoms by the plateau argument, although the
widths differ by a factor asymptotic to `n`. For the larger width already,
`2^pi(n)h_n->0` follows from `pi(n)<=n` and
`2^n/sqrt(n!)->0`; the ratio of successive terms is `2/sqrt(n+1)`.
Thus both widths fall within the proved atomic obstruction. There is no
conflict with I4.7, whose shrinking intervals are much wider.

## 8a. Finite-evidence scope and displayed tail bounds

I4.5 explicitly records only the reproduced range `4<=n<=64`; it does not
silently restore the older, unreproduced range through 150. The integer
translations of the two displayed logarithmic windows have the correct
orientation and factors. I4.8 distinguishes the finite inside contribution
`A_n` from the full error `E_n`; its limiting inside constant is smaller
than the full constant by exactly one.

The displayed second- and fourth-moment tail bounds are mathematically valid
for the **integer** cutoff `P>=3` now specified. This qualification ensures
`p>=P+1` and therefore `p/(p-1)<=(P+1)/P`. Integration of
`(log x/x)^4` gives exactly the displayed coefficients
`1/3, 4/9, 4/9, 8/27, 8/81`. The logarithm-series remainder after 32 terms
also has the correct first omitted power, 65, and the correct geometric
upper bound. These checks assess the formulas and evidence scope, not every
runtime arithmetic operation in the two programs.

The integrator reported the following successful final checks; this reviewer
did not rerun them and does not relabel them as independent reviewer runs:
both complete certificates regenerated byte-for-byte, 64 interval enclosures
checked by the separate verifier, 71 pinned Python tests passed, pinned Ruff
and strict mypy passed for the two new programs, and the project check returned
zero errors and zero warnings. The reviewer read the completed evidence
sections and independently checked the current certificate file hashes:

- `docs/certificates/random-split-exact.json`:
  `d24697bebb221a213d1cf35f615d7be995f811452a2beee87fc57d3c75d90a2a`.
- `docs/certificates/random-split-independent.json`:
  `3027e7f3553e311914c7d473268965f52f67b814a97a3ecd786c4fda730c52fd`.

## 9. Primary sources inspected

The following statements and adjacent text were directly inspected on
2026-12-09:

1. Rick Durrett, [*Probability: Theory and Examples*, version 5, January 11,
   2019](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf): Theorem 2.5.6,
   printed page 84 (PDF page 92), for almost-sure convergence of independent
   centered sums with summable variances; and Theorem 3.3.14, printed page 130
   (PDF page 138), for Fourier inversion with an integrable characteristic
   function and the resulting bounded continuous density.
2. NIST DLMF, [equation 27.2.3](https://dlmf.nist.gov/27.2.E3), the ordinary
   prime number theorem. The tail asymptotic and scaled-measure argument are
   written deductions from it, not statements falsely attributed to NIST.
3. NIST DLMF, [equation 5.11.1](https://dlmf.nist.gov/5.11.E1), the logarithmic
   Stirling expansion used on the positive real axis to evaluate the integral
   constant.

The reviewer also read the first two sections and the characteristic-function
discussion in Byron Schmuland's *Random Harmonic Series*, in the
[Williams-hosted author text](https://web.williams.edu/Mathematics/sjmiller/public_html/105/addcomments/Schmuland_RandomHarmonicSeries.pdf).
It is related context, not a theorem about the present prime coefficients and
not a dependency used to fill a gap in these proofs.

## 10. Lean and verification limits

The existing `lean/Brocard/Probability/SignMoments.lean` contains the finite
second- and fourth-moment identities used in the argument. Its source was
read; this review did not rebuild or reaudit its recorded existing proofs.

The reviewer prepared `lean/RandomSplitDraft.lean`, SHA-256
`d4ccea2cfb9aeac7dab4b565230e4807a1bf507fd8a806b40de545a1529b4984`.
It contains one proposed finite-model corollary,
`Brocard.RandomSplitDraft.negative_fourth_cumulant`, under a nonzero first
weight. There are no `sorry`, `admit`, or new axiom declarations, but the
source is explicitly **UNBUILT** and is outside the generated project imports.

The attempted command

```sh
cd lean
lake env lean RandomSplitDraft.lean
```

failed with exit code 127: `lake: command not found`. Lean/Lake/Elan and the
pinned Mathlib build are unavailable in this environment. Its planned axiom
printout has therefore not run. The file must retain draft/heuristic status.
It does not formalize the infinite probability space, Fourier argument,
sharp asymptotic, local law, or atom barrier.

The reviewed mathematical claims may use `derived` status after this review.
Computational claims require their separately recorded independent methods,
and no claim should acquire `formalized` status from this report. The results
do not determine the truth of Brocard's equation at any unsolved individual
index or establish a new global classification.
