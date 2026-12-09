# Reducing the upper bound in the Brocard–Ramanujan problem

If $n!+1=m^2$ and $n\ge4$, the two neighbours $a=(m-1)/2$ and $b=(m+1)/2$ satisfy $4ab=n!$. In particular $a+1=b$ has radical exactly $P_n=\prod_{p\le n}p$. The height $\log b$ grows like $n\log n/2$ while $\log P_n$ grows like $n$. An abc inequality eventually rules out this separation. The numerical upper endpoint depends on its constant and on how much of the factorial structure the argument retains.

## Which bound follows from which assumption?

| Assumption | Consequence for a solution | Where the remaining work lies |
|---|---|---|
| Ordinary integer abc | Finitely many indices | Its usual quantifiers leave the constant at each exponent unspecified. |
| [E1.43](../branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) at $j=0$: the explicit rational abc inequality announced in December 2026. It has no published proof; this project assumes it. | Conditional on it, with $T=2^{90}$ and $M=2^T$, every index satisfies $n<2M/(T-96.213475204445)$. | The full comparison still passes every index up to a relative distance below $1.1\cdot10^{-77}$ of its sharper symbolic ceiling. |
| E1.43 at $j=0$, plus a small outside-prime radical in any of $(m-3)/2,m,(m+3)/2$ | Conditional on E1.43, $n<(3M+6)/(2(T-98))$ on that subclass. | A fourth solution above this point must have three distinct primes above $n$, each occurring once or twice in its corresponding integer. |
| Further assumption of the 2022 numerical Szpiro product inequality | $n\le26\,380\,143\,507\,842\,888\,441\,252\,793\,716$ | A finite interval remains far beyond the published search. |
| Further assumption of Zhou's coefficient-eight product inequality | $n\le2721$ | The local square check covers this interval. |
| Further assumption of Baker's explicit abc conjecture | $n\le47$ (E1.35, `heuristic`: the written argument awaits a completed referee pass) | Exact square tests on the 35 surviving candidates give $4,5,7$. |

The three additional numerical hypotheses are comparison cases. The two IUT-dependent sources use a disputed proof framework. The classification is open under the project's two hypotheses, ordinary abc and E1.43. The relative improvement over the best earlier **rational** bound is $2.25\cdot10^{-27}$. A comparison to its dyadic rounding would misleadingly suggest almost a factor of two. [Conditional bound, two-sided analysis and constants](../branches/E-abc-cutoffs.md) · [Subclasses and radicals](../branches/E-abc-polynomial-lifts.md) · [Separate hypotheses, exact endpoints and primary sources](../branches/E-abc-numerical-hypotheses.md)

## Where to seek a substantial reduction

**First, bound the heights of consecutive smooth numbers carrying a few prescribed factorial powers.** The product need only be divisible by the prescribed powers. Discarding every prime above $n/2$ preserves the exact numerical test at every index, because each discarded prime occurs only once and vanishes on division by the radical. Even with arbitrary height, arbitrary extra small prime powers and no conditions on the other valuations, retaining just the primes through $\lfloor n/\log_2 n\rfloor$ yields $n<2M/(T-185)$, conditional on E1.43 at $j=0$. This is within about $7.17\cdot10^{-26}$ relatively of the full factorial bound. At the opposite end of the tradeoff, the eleven primes through 31 already yield $n<10M$ under the same hypothesis. The multinomial proof explains the similarity: the small prime powers alone carry nearly all the logarithmic size required by the factorial. This gives a larger family in which to prove an estimate and to look for counterexamples to suggested strengthenings. The pair $224,225$ at $n=8$ is a small example of the extra cases. [Partial-valuation bounds (E1.39–41)](../branches/E-abc-cutoffs.md#e139-nearly-the-same-bound-from-a-vanishing-fraction-of-the-factorial-primes) · [Finite catalogue tests](../branches/T-smooth-profiles.md)

A numerical target is now available. For instance, work with **all** $n$-smooth neighbours satisfying the factorial lower bounds at 2 and 3. Prove, for $n>10^9$, that their upper member is at most $10^{3414290746}P_n^2$. The full factorial pairs form a subset. This would finish the problem with the published Berndt–Galway computation. An analogous target after the locally verified $110000$ frontier uses $10^{158162}$. The billion-index threshold has its unique tightest point at $1{,}000{,}000{,}009$, after the two new primes $1{,}000{,}000{,}007$ and $1{,}000{,}000{,}009$ enter the radical. A proof on the larger family would say something independently testable about smooth neighbours. A conditional inequality only on exact Brown pairs above this frontier already encodes the desired exclusion. [All slopes from one to two, with exact comparisons](../branches/E-abc-cutoffs.md#e130-sharp-sufficient-constants-after-a-verified-search) · [Published search](https://doi.org/10.1023/A:1009873805276)

**Second, use the three nearby integers to split the remaining cases.** Among fixed quadratic polynomial abc identities with just one new linear factor, the only choices produce $m-3,m,m+3$ up to powers of two. A sufficiently small outside radical in any one removes the uppermost quarter of the remaining interval. On its complement, try to relate the three forced primes or their valuations to the factorial identity. Disjoint supports alone give no contradiction. The Wronskian calculation explains why applying abc to a polynomial of higher degree while bounding each new factor only by its size loses the height advantage. [Classification, valuation conditions and proof](../branches/E-abc-polynomial-lifts.md)

**Third, investigate a product bound restricted to smooth-neighbour triples.** Write $L=\log(ab)$. A proof of $L\le3\log P_n+D\sqrt L\log L$ on a family containing the candidate triples would suffice with $D=55$ beyond the local frontier or $D=5023$ beyond the published frontier. These are sufficient targets even if the global coefficient eight in the preprint is set aside. The decreasing relative allowance $D\log L/\sqrt L$ is explicit, so a proposed estimate can be tested at the first uncovered index. The archive released with the announcement also states an effective Mordell estimate and an effective subspace theorem, again with proof placeholders. No claim assumes them, and the two written comparisons that follow are `heuristic` (E1.37, E1.42): they await a completed referee pass. Directly invoking the archive's effective Mordell estimate on $m^2=d u^q+1$ leaves the full range open: primes in $(n/2,n]$ force the coefficient height to grow with $n$ under every rational diagonal rescaling. Two other natural encodings also have identifiable obstructions: the direct subspace theorem reaches its approximation exponent but misses its height threshold, and the Pell unit saves exactly as much odd-prime radical as it adds to the quadratic discriminant. [Product targets and the diagonal obstruction](../branches/E-abc-numerical-hypotheses.md)

The [subsequent study of the prescribed powers](prescribed-smooth-neighbours.md) classifies several infinite subfamilies unconditionally, with separate bounds for the same-side and split allocations.

## Dependencies and verification

| To prove | Sufficient intermediate result | Smaller task or present obstruction |
|---|---|---|
| Exact classification | Finite checked prefix and exclusion of every larger index | Local certified prefix to $110000$, or the published computation to $10^9$. The separate report to $10^{15}$ has a different evidence status. |
| Exclusion by a smooth-neighbour bound | A height estimate on a family containing all Brown pairs | Fix a slope, compare its constant with the minimum in a 210-index window, and cover every possible allocation of the prescribed powers. |
| A lower global endpoint using quadratic lifts | Partition candidate triples into small-radical and remaining cases and bound both | The small-radical child is proved conditional on E1.43 (E1.33, E1.34). The remaining cases must satisfy three large-prime constraints simultaneously. |
| Improvement from the original single comparison | A height/radical estimate with a smaller additive constant or information beyond the two numerical sizes | Its two-sided transition interval bounds the gain from sharpening factorial and prime estimates alone. |

The three Python verifiers can run from a checkout with the standard library. The height calculation also has an optional GMP and MPFR path; it needs the gmpy2 package, which is not an approved tool in this workspace, so the constants at $10^9$ rest on the standard-library computation alone. The standalone Lean files `HeightCutoffBoundary.lean` and `QuadraticLiftBudgets.lean` check six auxiliary lemmas; each compiles on its own with `lake env lean` under Lean 4.24.0 and the pinned Mathlib, and both are outside the project build and axiom audit. The analytic results have written proofs, refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database), and computational checks where relevant.

```sh
python3 scripts/geometry/height_threshold.py --frontier 110000
python3 scripts/geometry/height_threshold.py
python3 scripts/geometry/literature_cutoffs.py
python3 scripts/geometry/factorial_product_error.py
```

[Complete proof dependency tree](brocard-proof-tree.md) · [Earlier conditional research synthesis](conditional-synthesis.md)
