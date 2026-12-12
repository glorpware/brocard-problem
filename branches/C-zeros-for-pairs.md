# What a pair of squares would force near one

**Precise connection.** Fix $A>1$. Suppose $n!+1$ and $Rn!+1$ are squares, $n+1\le R\le n^A$, $R$ an integer and $n$ sufficiently large. A fixed gap $j$ between Brown indices would give this with $R=(n+1)\cdots(n+j)$ for any $A>j$. Write $L=\log n$, $w=(1-\rho)L$ for a nontrivial zero $\rho$ of a listed Dedekind zeta function. Count each position once even if multiple or shared. The fields may depend on the pair, but one list works for every radius in a given estimate.

These are independently reviewed AI deductions, with the growth input labeled as a conjecture. The claims concern one hypothetical pair. They leave open whether the required zeros can actually occur. The lists are alternatives, so the hypotheses of one test need not hold for the others. See also [the first zero rectangle](C-small-field-tests.md).

### C5.91 · Distinct zeros near one on every large enough scale

**Plain statement:** Fix A>1. For sufficiently large n, n+1≤R≤n^A integral, n!+1 and Rn!+1 squares, a list of ≤4 fields of degrees ℓ−1 and ℓ for one ℓ∈{7,11}, ∑log|Δ|≤52 log R+O(1), satisfies the following. For distinct nontrivial Dedekind zero positions ρ of the list and w=(1−ρ)log n, ∑_{|w|<r}log(r/|w|)≥r/π−O_A(log(2r)) for 1≤r≤(log n)/4. For every fixed η>0 some c>0 gives ≥cr such positions with cr≤|w|<r and 0<Re w≤η|Im w| whenever r₀(A,η)≤r≤(log n)/4.

**Proof idea:** Form a combination of logarithmic derivatives whose prime power coefficients vanish through $n$ outside a small set. Use the affine actions on radical roots and choose between exponents seven and eleven to avoid a possible exceptionally close zero. After deleting bad primes and canceling the pole at one, the function takes value one at the center and decays exponentially on the right semicircle. The left semicircle contributes at most logarithmic growth in the mean. Jensen’s formula forces many distinct poles, and positive real parts of the individual zero kernels control those away from the narrow sector.

[Details](../docs/research/2026-12-12-zero-counts.md).

### C5.92 · A short pair would preclude an exceptionally close zero in any small field

**Plain statement:** Under the pair assumptions of C5.91, fix d≥1 and U>0. For some b=b(A,d,U)>0 and all sufficiently large n, every number field P of degree ≤d and absolute discriminant ≤n^U has no zero ρ of ζ_P with |1−ρ|<b/log n. No zero hypothesis is assumed.

**Proof idea:** For a bounded-degree field at this scale, one zero approaching the origin after rescaling would send all other zeros out of every fixed disk. This follows by differentiating the logarithmic derivative, passing to limiting power sums and aligning their largest terms. A field in C5.91 already has another zero at bounded nonzero distance. Both zeros would persist by the Aramata–Brauer theorem in the compositum of the two normal closures, contradicting repulsion.

[Details](../docs/research/2026-12-12-zero-counts.md).

### C5.93 · Unconditional zero counts for small degrees

**Plain statement:** Under the pair assumptions of C5.91 its two zero bounds hold for each of two alternative lists. One contains at most 15 quartics containing √2 with ∑log|Δ|≤32 log R+O(1). The other has at most four fields of degrees ℓ−1 and ℓ for one ℓ∈{3,5,7} with ∑log|Δ|≤(35/2)log R+O(1). No zero hypothesis is assumed.

**Proof idea:** C5.92 applies to all auxiliary fields in the quartic and odd-exponent tests. For quartics the zeros of the quadratic base persist in a member of the list. In the odd-exponent construction, take the three root actions and the cyclic field as in C5.91. If seven is required, the prior cube and fifth-power extractions save enough in the discriminant estimate to keep the stated coefficient.

[Details](../docs/research/2026-12-12-zero-counts.md).

### C5.94 · A shorter list of mixed quartics under Dirichlet GRH

**Plain statement:** Assuming Dirichlet GRH, under the pair assumptions of C5.91 its two zero bounds hold on a list of at most four mixed-signature quartic fields containing √2 with dihedral normal closure of order eight and ∑log|Δ|≤8 log R+O(1).

**Proof idea:** Dirichlet GRH removes the abelian fields from the disk near one. Conjugate quartic fields give the same zeta functions. The forced fourth power restricts the remaining classes, and a parity switch at primes dividing $R-1$ controls their total discriminant.

[Details](../docs/research/2026-12-12-zero-counts.md).

### C5.95 · Local growth hypothesis at one

**Plain statement:** For the specified field family and exponent θ≥0 in an application, some 0<δ<1/2 satisfies |(s−1)ζ_H(s)| ≪_{δ,θ,ε} |Δ_H|^(θ max(0,1−Re s)+ε) for every ε>0, uniformly for |s−1|≤δ and fields in the family. The value at 1 is by continuity. In particular ask whether θ=0 works for all quartics containing √2. Unproved input at the needed exponents.

[Details](../docs/research/2026-12-12-zero-counts.md).

### C5.96 · Sufficient local growth to rule out short pairs

**Plain statement:** Assume C5.95 for quartics containing √2 with θ<1/(32A), or for the cyclic and affine fields of C5.93 with θ<2/(35A), or together with Dirichlet GRH for the mixed quartics of C5.94 with θ<1/(8A). Each option rules out the pair in C5.91 for all sufficiently large n. For gap three the respective sufficient strict thresholds are 1/96, 2/105 and 1/24. Exponent zero excludes every fixed positive gap eventually, without a numerical onset.

**Proof idea:** Apply Jensen again to the pole-canceled zeta functions on a slightly enlarged disk centered to the right of one. The total loss from moving the center is logarithmic, while the required zero contribution grows linearly in the scaled radius. Integrating the hypothesized growth estimate and using the discriminant budgets contradicts the lower bound. Only the last alternative uses C5.94.

[Details](../docs/research/2026-12-12-zero-counts.md).


### C5.97 · An unconditional comparison between two Euler products at a pair

**Plain statement:** In the pair setting of C5.91, assume two bounded-size products P,Q of Dedekind zeta functions of bounded-degree fields with log discriminants O_A(log n) have matching logarithmic derivative coefficients through n after excluding primes dividing M, log M=O_A(log n). If P has more factors, then for fixed 0<κ<1/4 the full-circle-normalized integral over the left semicircle s=1+κ exp(it) of max_{U=P,Q} log |(s−1)^(number of factors of U) U(s)| is at least κ(log n)/π−O_{A,κ}((log n)^κ+log log n), with dependence on the fixed bounds.

**Proof idea:** Cancel the pole of the product with more factors and form the difference of the two incomplete products. Its value at one is controlled from below by C5.92 and a bound on the logarithmic derivatives. Exponentiating the logarithm series shows that the difference has no Dirichlet coefficient through $n$. This forces exponential decay on the right semicircle, and the mean-value inequality forces compensating growth on the left.

[Details](../docs/research/2026-12-12-zeta-products.md).

### C5.98 · Separate discriminant budgets sharpen the growth tests

**Plain statement:** In C5.91 the products in §§2–3 of the proof satisfy C5.97 unconditionally. The summed log discriminant of either side is at most 8 log R+O(1) for the cyclic and affine products of degrees ℓ−1,ℓ with ℓ=3,5,7, or 16 log R+O(1) for the quartic products over Q(√2). Thus C5.95 for the respective varying families with θ<1/(8A) or θ<1/(16A) separately rules out the pair eventually. If neither γ_± is a cube then ℓ=3 and θ<1/(4A) suffice. No GRH assumption.

**Proof idea:** In the affine action the two root fields form one product and the cyclic, product-root and rational factors form the other. Tame ramification bounds how much each prime costs on either side. For the quartic test split the characters by the sign of the missed pattern. At a simple divisor of $R(R-1)$ the valuation parity character differs from that pattern, halving the budget. The maximum in C5.97 now costs only the larger of the two budgets.

[Details](../docs/research/2026-12-12-zeta-products.md).


### C5.99 · An excess of prime ideals in one quintic

**Plain statement:** Assume Dirichlet GRH and fix A>1. For a sufficiently large pair as in C5.91 let γ be the exceptional ratio of C5.71, H⁴ the corresponding k or ℓ of C5.52 and J=ℚ(γ^(1/5)+γ^(−1/5)) with real roots. J is quintic with one real place, affine normal closure of order 20 and log|Δ_J|≤2 log sf(R)+4 log rad(H)+O(1)≤3 log R+O(1). For each fixed 0<a<b≤1 the sum of (b_J(p)−1)log(p)/p over n^a<p≤n^b is at least ((b−a)/16−o(1))log n, where b_J(p) counts prime ideals of norm p.

**Proof idea:** The exceptional fourth power cannot be a fifth power by C5.75. Its fifth root and reciprocal give a quintic whose Frobenius action is affine. On slope one, impose two quadratic conditions that prevent the other ratio from reducing to a sign. Then the exceptional ratio reduces to a sign and the translation is zero. This happens on one sixteenth of each logarithmic band, while the slope is one on one quarter. The excess is at least $5/16-1/4$.

[Details](../docs/research/2026-12-12-prime-bias.md).

### C5.100 · Zeros forced in the same quintic

**Plain statement:** Under C5.99, set z=(1−ρ)log n for nontrivial zeros ρ of ζ_J. For r₀(A)≤r≤(log n)/4 the disk |z|<r contains ≫_A r zeros counted with multiplicity and ≫_A (log r)² distinct nonreal positions. The latter bound holds also in 0<Re z≤η|Im z| for any fixed η>0, with constants and onset allowed to depend on η.

**Proof idea:** The prime excess gives a positive difference of logarithmic derivatives at distance $6/\log n$ from one. Compare with larger real shifts to force local zero mass. An individual multiplicity bound and positivity off the vertical sector control the concentration of that mass. Sum over geometric annuli and use Cauchy–Schwarz to count distinct positions.

[Details](../docs/research/2026-12-12-prime-bias.md).

### C5.101 · A growth criterion for the exceptional quintic

**Plain statement:** Under Dirichlet GRH, C5.95 for the quintics of C5.99 with θ<1/(3A) excludes pairs in C5.91 eventually. For the subcase H=1 the threshold is θ<1/(2A). At distance three these strict thresholds are 1/9 and 1/6 respectively. No effective onset is deduced.

**Proof idea:** Normalize the quintic zeta function by the rational one. The limiting prime excess gives positive mass to arbitrarily small jumps, so their sums reach every interval within $(0,1)$. Local growth would make a smoothed test above the discriminant threshold vanish after a contour shift. Those two predictions conflict when the threshold is strictly below one.

[Details](../docs/research/2026-12-12-prime-bias.md).

### C5.102 · An alternative growth criterion using only affine root fields

**Plain statement:** For the pairs of C5.91, assume C5.95 with θ<3/(40A) on the affine root fields ℚ(γ^(1/m)+γ^(−1/m)) of §6, m in {3,5,7,11}, γ=γ₊ or γ₋. Then the pairs are impossible for sufficiently large n. At distance three θ<1/40 suffices. No GRH or growth hypothesis on varying cyclic fields is needed.

**Proof idea:** For each of two available exponents take the product from both ratios and normalize by two rational factors. Both limiting prime excesses are nonnegative up to scale one. A fixed progression makes their sum positive arbitrarily close to zero. Along a subsequence one of them supplies the small jumps required by the contour argument. The two ramification budgets share the cost at primes dividing $R-1$, with an extra saving when the ratios are a cube and a fifth power.

[Details](../docs/research/2026-12-12-prime-bias.md).
