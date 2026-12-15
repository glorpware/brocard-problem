# Independent AI mathematical review of the N4 factorial gcd spectrum

Date: 2026-12-09. Branch: `research/N4-factorial-gcd-spectrum`.

## Verdict and scope

**PASS for the written mathematics of N4.2, N4.3, and N4.8–N4.12 in the
reviewed version of [the investigation](../../branches/N4-factorial-gcd-spectrum.md).**
No counterexample, invalid inference, or omitted mathematical hypothesis remains
in those statements after the corrections recorded below. The finite evidence
supports recording N4.1 as `computed`. These conclusions support the project's
`derived` status for the written results; they do not support `formalized` status.

This is a review by a separate AI agent assigned to find errors. It is **not a
human peer review, a Lean verification, or a guarantee that no error remains**.
The reviewer did not author the mathematical derivations, did not import the
project's computation module for the independent calculations below, and did not
edit the source document, claim registry, or computation implementation.

N4.13 remains a **Lean draft, unbuilt and unaudited**. Its scalar inequality is
mathematically valid, but no assertion is made about whether its Lean source
compiles or about its axiom dependencies. The namespace in the reviewed document
matches `Brocard.GcdSpectrum.band_growth` in
`lean/Brocard/Side/GcdBandGrowth.lean`. The draft does not formalize the spectrum
or either asymptotic theorem.

| Claim | Result | Principal issue independently checked |
| --- | --- | --- |
| N4.1 | PASS as finite computational evidence | Initial exceptions, complete spectra, and separation of large count scans from enumeration |
| N4.2 | PASS | Minimal uniform starting index 12; repeated odd primes; remaining 2-adic capacity |
| N4.3 | PASS | Exact normalization, real cutoffs, and logarithmic asymptotic |
| N4.8 | PASS | Complete primitive factorization count, both parity cases, and exclusion of diagonal pairs |
| N4.9 | PASS | Central 2-adic exception, independent divisor allocations, moments for negative powers, and support cardinality |
| N4.10 | PASS | Strict saturation thresholds, exceptional-prime disjointness, and the optimal uniform coefficient |
| N4.11 | PASS | All real cutoffs, local product loss, the necessary middle-band prime-square term, and absolute-error quantifiers |
| N4.12 | PASS | Fixed positive exponent, bounded Dickman parameter, error size, and conditional weak convergence |
| N4.13 | DRAFT only | Scalar mathematical inequality accepted; Lean compilation and axiom audit unavailable |

The repository's `AGENTS.md` was read. Its referenced
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent in
this environment. No instructions were inferred from those missing files.

## Corrections and potentially misleading extensions

The preliminary exact-proof notes stated a cumulative formula with a cutoff
`B` without requiring it to be an integer, while using `B` instead of
`floor(B)` on the right. This was a literal error: at `n=12, B=1.5`, the left
side is the contribution of `g=1`, whereas that proposed right side is
1.5 times the primitive contribution. The integrated statement now consistently
uses `floor(X)` for real cutoffs. Its exact conditional uniformity statement
explicitly requires an integer `K`.

Two final clarifications were requested and observed in the integrated file:
the local quadratic classification explicitly says `1 <= g <= n^2/25`, and
the residual 2-adic disjunction in N4.8 is parenthesized under `g^2 | n!`.
The valuation is evaluated only for an integral quotient.

The reviewed version also contains the following necessary qualifications:

- The first prime sum in the quadratic formula includes primes greater than
  `n` when the cutoff exceeds `n`.
- The linear theorem has a separate proof. For `12 <= n <= 24`, its window is
  larger than the quadratic window, so it cannot be deduced from N4.10 alone.
- The all-cutoff smooth comparison includes both `1/p` and `1/p^2` in the
  middle band. A local loss of only one half is false when `p^2 | g`.
- The coefficient `1/25` is optimal for this particular uniform two-band
  classification. It is not an obstruction to more detailed counting formulas.
- The Dickman relative asymptotic and the conditional weak limit concern a
  fixed `alpha > 0`. The all-cutoff comparison alone does not give a relative
  estimate when the smooth-number count is a vanishing fraction of the cutoff.

## Audit of the exact spectrum and local formulas

Bertrand's postulate supplies a prime with valuation one in `n!`, so division
by an integer square cannot produce a square. This validates both the absence
of a diagonal divisor pair of `H=n!/4` and the absence of an exceptional
quotient `L=1`. The change of variables between positive representations and
`uv=H, u<v` is a bijection, and uniformly sampling all divisors counts each
representation exactly twice without changing its gcd.

After dividing a representation by its gcd, an odd quotient has coprime odd
sum and difference factors. An even quotient requires the reduced coordinates
to be odd and is therefore divisible by eight. Conversely, coprime factors of
`L/4` are of opposite parity when `8 | L`, and reconstruct a primitive
representation. Whole prime-power blocks must be assigned to one factor or the
other. Exchanging the two factors has no fixed point. These facts give the
stated `2^(omega(L)-1)` count and rule out residual valuations one and two at
the prime 2. The proof classifies every possible positive gcd, not only those
below the tested cutoffs.

For a divisor pair, remove its ordinary gcd. The remaining sum and difference
have gcd one for opposite parities, and exactly two for two odd factors.
Consequently, at 2 the central valuation is moved from `r` to `r+1`, rather
than merely being retained or given a different multiplicity. This is precisely
the exception used in the moment formula and support count. The underlying
divisor exponents really are independent and uniform, so the finite product
identity holds for every real moment exponent, including negative ones.

For the linear window, the lower bound
`v_2(n!) >= 2 floor(log_2 n)+3` is valid for every `n>=12`. For a repeated odd
prime in `g`, the claimed valuation surplus holds, with `p=3, a=2` correctly
handled separately. A valuation-one prime forbids the gcd; a valuation-two
prime removes one radical factor. Two middle-band primes cannot both divide
an integer at most `n`. The eight initial exceptions were recomputed and show
that 12 is the least uniform starting index within the stated domain `n>=4`.
Summing the exact strata and dividing by `tau(n!/4)/2` gives N4.3, including
its factor of `2^pi(n)`.

## Audit of the quadratic range and its sharpness

For odd `p<=n/3`, put `k=floor(n/p)`. The inequality
`3^(ceil(k/2)-2) >= (k+1)^2/25` has valid bases `k=3,4`. Advancing `k` by
two multiplies the left side by three and increases the right side by a
factor at most `9/4`. Combining it with `n<(k+1)p` proves the required
**strict** threshold `p^ceil(v_p(n!)/2)>n^2/25`, even in the base case where
the preceding inequality is equality.

The threshold at 2 also has correct bases and induction: four consecutive
integers add at least three to the factorial valuation, so the threshold
multiplies by at least two, faster than the quadratic expression. Staying
below this threshold leaves residual 2-adic valuation at least three.

Thus every low prime retains a positive residual exponent throughout the
window. Any two prime factors greater than `n/3`, with repetition allowed,
would already make the gcd exceed the window. The forbidden and half-weight
sets are therefore disjoint, and each exceptional prime occurs to exponent
one. This justifies the absence of inclusion-exclusion terms in the exact
cumulative identity.

The sharpness family is valid for every prime `p>=5`: for `n=5p-1` one has
`p^2>n`, factorial valuation four at `p`, and `p<n/3`. The gcd `p^2`
therefore loses exactly one prime from the quotient and has half multiplicity.
Its ratio to `n^2` approaches `1/25` from above. Every proposed larger fixed
coefficient contains such counterexamples at arbitrarily large indices.

## Audit of the smooth comparison and asymptotic quantifiers

The normalized count is zero outside the `n/2`-smooth integers and is a
product of local factors in `[0,1]` inside them. For a middle-band prime its
local defect is exactly

$$
\frac12 1_{p\mid g}+\frac12 1_{p^2\mid g}.
$$

This equals one, as required, for every exponent at least two. At lower odd
primes and at 2, divisibility by the stated saturation threshold bounds the
local defect by one. Applying
`1-product(w_i) <= sum(1-w_i)`, then summing divisibility indicators, proves
the stated upper bound for every real `X>=1`. Dropping the smoothness
restriction only enlarges that upper bound. Nonnegativity follows separately
from the pointwise normalized count being at most one. No independence
assumption on integers chosen below `X` is used.

The number of low-prime threshold terms, including the prime 2, is exactly
`pi(n/3)` for `n>=12`; thus the displayed explicit estimate for the error
term has no omitted extra term at 2. These contributions and the middle-band
prime-square contributions are `O(1/n)`. The prime number theorem and partial
summation supply the stated reciprocal-prime main term. This establishes the
asymptotic for the error bound itself.

For a fixed `alpha>=1`, the parameter
`log(n^alpha)/log(n/2)` stays in a bounded interval and converges to `alpha`
at rate `O_alpha(1/log n)`. The cited Hildebrand–Tenenbaum estimate applies
in this range. Local Lipschitz continuity of the Dickman function preserves
the error order. For `0<alpha<1`, the count is eventually simply
`floor(n^alpha)` before the local losses are applied; its rounding error is
also smaller than `O_alpha(1/log n)` after division by the cutoff.

At `X=s n^alpha`, fixed `s>0` only changes the Dickman parameter by
`O_s(1/log n)`. If `X<y`, the trivial smooth count is used instead. Positivity
of `rho(alpha)` then permits division by the denominator to obtain the
conditional limit `s`. Together with the endpoint and outside-support cases,
this proves the claimed weak convergence. Neither a varying unbounded
`alpha` nor the degenerate exponent `alpha=0` is included.

The factorial-divisor normalization is exact:
`tau(n!/4)/tau(n!)=(v_2(n!)-1)/(v_2(n!)+1)`. It therefore preserves the
leading logarithmic asymptotic. The more general logarithmic claim uses the
valid sandwich `B_n <= S_n(T) <= floor(T) B_n` and the explicit condition
`log T_n=o(n/log n)`. It does not require extending the Dickman relative
asymptotic beyond its stated quantifiers.

The two cited primary PDFs were reopened during review. The factorial-divisor
theorem and its constant were checked in the extracted text of
[Erdős–Graham–Ivić–Pomerance, Theorem 1 and equation (3)](https://math.dartmouth.edu/~carlp/factorial.pdf).
The cited smooth-number theorem was located in
[Hildebrand–Tenenbaum, printed pages 414–415](https://www.numdam.org/item/JTNB_1993__5_2_411_0.pdf),
and its bounded-parameter application was audited as above. The investigation
authors separately record their visual checks of the source equations. No
novelty claim or unverified effective constant is needed here.

## Independent finite checks performed by this reviewer

The following computations used fresh inline Python under the pinned Python
3.14 environment, with exact integers and rational numbers. They did not
import or call `scripts/side/factorial_gcd_spectrum.py`.

| Independent check | Complete scope | Result |
| --- | --- | --- |
| Actual factor pairs versus the primitive-quotient count | Every gcd stratum for `n=4,...,20`; 49,032 represented pairs in total | PASS |
| Support cardinality | Every `n=4,...,20` | PASS |
| Finite product moments | Every `n=4,...,20`, each `s=-2,-1,0,1,2`; 85 exact rational identities | PASS |
| Initial failure table | Every `g<=n` at every `n=4,...,11` | All listed exceptions, and no others |
| Quadratic local classification and both threshold inequalities | Every `n=12,...,300`, every `1<=g<=floor(n^2/25)`; 361,666 count comparisons | PASS |
| Nonnegative defect and exact rational smooth-error upper bound | Every `n=12,...,100`, every integer `X=1,...,10000`; 890,000 cumulative prefixes | PASS |

In the first check, the reviewer trial-factored the actual integer `n!/4`,
generated its divisors, and computed ordinary gcds of the resulting factor
pairs. Possible gcds for the comparison were independently obtained from
square divisors of `n!`. The moment checks used rational arithmetic, not
floating-point approximations.

The later checks accumulated the actual factorial and its trial-factorized
exponents. Divisibility of that factorial by `g^2` was checked directly.
Quadratic predictions used only the prime factors of `g` and their positions
relative to `n/3,n/2`. Smoothness was counted directly from those factors;
the cumulative inequality was compared by integer cross-multiplication of
the exact rational error bound. Passing these finite checks does not by
itself establish the universal theorems; the preceding proof audit does the
mathematical work.

The separate project report was inspected for consistency with the document.
Its totals agree: 3,376,424 enumerated representations through `n=30`,
12,502,494 linear-window comparisons, 13,352,924 quadratic-window
comparisons, and 166 sharpness witnesses. Its reported `n=30` support size
and `n=1000` quadratic category counts also match the written table. The
reviewer did not independently rerun those larger project scans and does
not identify them with the smaller independent checks above.

## Limit of the verdict

All accepted results count gcd multiplicities under the explicitly defined
finite sampling experiment. None determines whether the primitive stratum
contains the particular shift `t=1`. No conclusion about the truth, finiteness,
or probability of the Brocard–Ramanujan conjecture follows from this review.
The standing abc hypothesis is not used. No Lean claim is promoted by this
review, and N4.4–N4.7 are outside its scope.
