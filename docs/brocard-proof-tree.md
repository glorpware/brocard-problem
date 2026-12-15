# A proof dependency tree for the Brocard–Ramanujan problem

**A separate route now covers the whole range.** [E8.21](research/height-verification.md) applies an estimate from the OpenAI Math source to a quadratic unit. The resulting Lean proof uses P4 and excludes every index from 100000 onward. The routes below seek different proofs and more detailed information about factorials.

**Which work does this use?** [A1.1](../lean/Brocard/Arithmetic/ConsecutiveFactors.lean)
turns a square into consecutive factors. [P4](../lean/Brocard/Problem/CertifiedSieve.lean)
checks the small cases. Both enter the height proof. With E8.21, the
exclusion of Brown indices above 7 no longer needs a larger finite search.
A general method to exhibit a small rejecting prime, a rank estimate for
factorial partitions or a bound for other polynomials at factorial values
asks for information the classification alone does not give. The
independent methods below remain relevant to those questions.

**How could other methods finish?** P4 proves the classification through $n=100000$ in Lean. R3.55 gives a common-modulus certificate through 110142. The project's U3.9 prime witnesses cover every index from 4 through $10^6$. A tail beginning at 1000001 would finish the classification using those finite results. [U3.9 prime witnesses](../branches/U-correlated-prime-witnesses.md). [Final R3 handoff](research/R3-final-closeout.md). Conditional on [E1.43](../branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) there is also an explicit upper endpoint. E1.43 is the explicit rational abc inequality announced in December 2026; it has no published proof, and this project assumes it. The hard part is to cover the interval between these two results. This tree breaks the coverage problem into smaller, testable statements. It distinguishes a consequence that **must** hold if the conjecture is true from a stronger estimate that would be **enough** to prove it. [Certified lower range P4](../branches/P-problem.md#p4-proof) · [Conditional upper bound E1.22](../branches/E-conditional-abc.md#e122-an-explicit-last-index-bound) · [Prior synthesis](conditional-synthesis.md)

Write $F=n!$, $L=F+1$, $N=F/4$, $H=\lfloor(\sqrt{4N+1}-1)/2\rfloor$. Use these last two quantities for $n\ge4$. A Brown index has $L=m^2$. A *pointwise* obligation applies separately to each index. A *uniform* obligation supplies one argument on a specified range. [Published Berndt–Galway search](https://doi.org/10.1023/A:1009873805276)

## An unconditional counting restriction

[C5.17](../lean/Brocard/Analytic/BrownPolylogCount.lean) bounds the number of Brown indices through $X$ by $10000(\lfloor\log_2 X\rfloor+2)^3$ without hypotheses. [C5.14](../branches/C-brown-index-count.md) gives a sharper local constant by a written argument. [C8.4](../branches/C-brown-index-count-r2.md) constructs an infinite set satisfying the same scalar window bounds. A single isolated index creates no pairwise contradiction. [Other packing arguments](research/consolidation.md)

The [restricted count](research/2026-12-11-diffuse-labels.md) improves the exponent to $11/4+\epsilon$ when one neighbor is square and for the wider family specified there. The [simultaneous countermodels](../branches/C-residue-models.md) satisfy many sign and small-modulus restrictions on $\gg(\log X)^3$ indices through $X$. Neither result prevents a single exceptional solution.

## What spacing and prime witnesses still leave open

[C5.85–86](research/2026-12-12-adjacent-determinants.md) reach the
published cutoff and leave just $4,5$ at distance one. At any Brown
index $n\ge10^9$ there is also [no second multiplier](research/2026-12-12-multiplier-determinants.md)
$b\le n+1$ with $1+b\thinspace n!$ square and $b>1$. The [refinement by taking roots modulo units](research/2026-12-12-auxiliary-heights.md)
excludes further families of multipliers. Both arguments require a
second square to start with.

A pair $n,n+3$ beyond the published range forces a [quartic zeta zero
close to one](research/2026-12-12-cubic-exception.md) with an explicit
bound on its height. The [asymptotic result](research/2026-12-12-zero-counts.md)
forces many distinct nonreal zeros in a small list of fields.
An exclusion of the explicit rectangle would settle that gap.
Every spacing result still allows one isolated solution. The [even-length
bounds](../branches/H-counting-starts.md) concern how many starts yield a
square at each length. They leave the first start undecided.

[P2.3](../ai/P2.3.md) supplies pointwise exclusions for the separate window
$10^{15}+1\le n\le10^{15}+10^8$. The [Wilson run law](../branches/B-wilson-run-law.md)
gives statistics across primes. Neither supplies a covering argument for
all outstanding indices.

## A sufficient condition for the Pell branch

Write $n!=Ds^2$ with $D$ squarefree. At $n\ge8$ a solution forces
the unique nonempty relation $\delta_D$ on the ramified prime ideals,
with a totally positive generator, to pass these tests.

1. Form the [ramified matrix](../branches/B-order-ranks.md), keeping the
   extra column at two for $D\equiv3\bmod4$. Add every row for odd
   $p\le n$, $p\nmid D$ and $8\mid p-(\tfrac Dp)$.
2. Apply the [additional row at two](../branches/B-pro-rank.md).
   A trivial kernel suffices for exclusion. If the kernel is larger,
   it still suffices to show that it misses $\delta_D$.

The [comparison of the two placement tests](../branches/B-placement-comparison.md)
(B6.31–32) removes the extra size condition $W^4>n!$ in B5.17.
The [two-method replay](research/2026-12-12-pro-sources.md) gives
last survivors 736 before and 727 after the extra row, through 32,768.
[A5.42–43](research/2026-12-11-rigidity.md) constrain recurrence.
[Prime availability](research/2026-12-11-short-fibers.md) does not
yet force a rejecting row below the cutoff.

A second route uses the [maximal-order exponent](../branches/A-signed-exponents.md)
$h\mid6$. For $h=1,2$ compare the [two exact coefficients](../branches/A-pro-coefficients.md).
For $3\mid h$ one must still exclude a finite but huge range. A6.118
gives $\log n<6000$, improved to $550$ at $h=6$. The even cases
force an [upper square](../branches/B-upper-omission.md). The obstruction
at eleven in [V1.16–17](../branches/V-binomial-returns.md) explains
why unchanged generators throughout the order chain are insufficient.

## Tests that lose an essential condition

- [E2.8](../branches/E-diagonal-descent.md) and
  [E2.21–22](../branches/E-height-and-radicals.md) concern
  a diagonal quartic. Its control already realizes the required
  conductor for Brown $n\ge6$. This leaves the separate elliptic
  conductor route D below intact.
- [V5.57–59](../branches/V-regular-and-moment.md) show that the full
  factorial moment matrix always admits an integral Gram factor at a
  solution. An integral factor of the smaller form would be stronger.
- [B3.58–60](../branches/B-affine-prime-tests.md) construct nonsquares
  passing all prime powers through growing cutoffs. The result places
  limits on how short an exterior-prime search can be.
- [The combined review](research/2026-12-12-pro-integration.md)
  records the exact cutoffs, hypotheses and surviving questions.

## The root and its alternatives

```mermaid
flowchart TD
  Root["Only 4, 5 and 7"] --> Both{"Both ranges"}
  Both --> Base["Through 1000000: P4 and U3.9"]
  Both --> Tail["Above 1000000: exclude every index"]
  Tail --> Each{"For each index, any one certificate"}
  Each --> A["No small CRT root"]
  Each --> B["No prescribed Pell unit"]
  Each --> C["A prime detects nonsquareness"]
  Each --> D["An unavoidable extra conductor prime"]
  B --> B1["Local unit order exceeds the index bound"]
  B --> B2["Quadratic order has a larger regulator"]
  C --> C1["Negative quadratic character"]
  C --> C2["Odd prime-factor multiplicity"]
```

Reading down asks what would discharge an obligation. Reading up gives implications. The four branches at the middle are **individually equivalent** to nonsquareness when stated exactly as below. Their more tractable children usually give only sufficient conditions. Different branches may cover different indices. An eventual estimate and a finite search must overlap. A positive-density family leaves its complement outstanding.

| Parent obligation | Logical relation | Children and present evidence |
|---|---|---|
| Exact classification | Equivalent to both children | P4 settles $n\le100000$. R3.23 covers 100001–110000 independently; R3.55 covers 100001–110142. The first endpoint beyond this multiplier is 110143. U3.9 independently covers all indices through 1000000. The separate published search reaches $10^9$. |
| Tail, conditional on E1.43 at $j=0$ | Sufficient conjunction | Set $T=2^{90}$ and $B=2^{T+1}/(T-96.213475204445)$. Conditional on E1.43 at $j=0$, E1.29 excludes $n\ge B$. Using U3.9, the remaining tail obligation lies in $1000001\le n<B$. Accepting the published search instead raises its lower end to $10^9+1$. Ordinary abc alone gives finiteness with no usable endpoint. |
| Exclude one $n$ | Equivalent descriptions | (A) some prime-power prefix has least positive root above $H$. (B) no positive norm-one integer-coordinate unit of $\mathbb Z[\sqrt D]$ has coefficient $s$ when $F=Ds^2$, $D$ squarefree. (C) some prime occurs to odd order in $L$, equivalently some odd prime has $(L/p)=-1$. (D) every rational elliptic curve at the prescribed factorial $j$ has a bad prime above $n$. |
| Cover an interval by several methods | Sufficient conjunction | Partition it or use overlapping sets with proved union equal to the interval. For each set supply a pointwise certificate or a theorem covering the whole set. Counts of certificates do not establish the union. |

In (C), a nonsquare odd $L\equiv1\bmod 8$ has a nonprincipal quadratic character: the Chinese remainder theorem supplies a nonresidue class coprime to $L$, and Dirichlet's theorem supplies a prime in it. Reciprocity gives $(L/p)=-1$. Every prime $p\le n$ has residue $L\equiv1\bmod p$. This proves the unrestricted equivalence unconditionally. GRH bounds the least witness *once nonsquareness is known*; it does not supply that premise.

The [upper-bound analysis](reducing-the-upper-bound.md) gives the two-sided limit of the single abc comparison, the same cutoff with every factorial prime above $n/2$ discarded, and the precise constants that would close each verified prefix.

The [local-power audit](../branches/B-local-power-audit.md) records a limit on
route (C): the nonsquares at $n=12,15,23$ pass every modulus supported on primes
at most $2n$, at every exponent. For odd primes, a singular zero fails first at
$p^{v_p(n!+1)+1}$ exactly when its valuation is odd or its remaining unit is
nonsquare. A prime-square test alone does not finish this branch. These finite
counterexamples refute the universal first-interval target from $n=8$; they do
not decide an eventual target with another cutoff.

## A. Retain the height and discard most factorial primes

An exact capacity check can first discard assignments with too few prime-power
blocks to reach the required height. The asymptotic lower support bound and its
refinements by the allocation of 2 and 3 are unconditional. Passing these
necessary checks leaves the least-root obligation below unresolved.
[R4.6–R4.9: capacity bounds and reproducible finite examples](../branches/R-factor-support.md)

1. **Exact gate.** Put $M(n,y)=\prod_{p\le y}p^{v_p(N)}$. Its least positive root $r$ of $r(r+1)\equiv0\pmod M$ must exceed $H$ for at least one cutoff $y$. At the full modulus $N$, a root at or below $H$ forces $r(r+1)=N$. This gives both directions.
2. **Sufficient gate.** Stop at the first prime $p_0$ where $M-1>H$, or at one of its successors. Before $p_0$, $M-1$ itself supplies a root. For $M>1$ a second obstruction comes from $\omega(M)$ nested Chinese remainder idempotents: the least root is at most $\lfloor M/\omega(M)\rfloor$.
3. **Arithmetic leaf.** For each nontrivial coprime split $uv=M$, bound the least positive residue $t$ of $-u^{-1}\bmod v$. The inequality $ut>H$ for *every* such split, and $M-1>H$, certifies exclusion. A single short residue at a proposed cutoff falsifies that cutoff for this index.
   The two anchored orientations can now use separate signed equations. If contraction leaves at most four groups including the anchor, multiplier $1$ decides nonexistence in that orientation. More generally, a partial assignment whose block product exceeds $H$ leaves at most one candidate, given by the same inverse formula. On the archived $M(56,31)$ through $H(84)$, the separate signed equations force all assignment bits to zero. [Signed equations, exact completion, and the written certificate](../branches/R-binary-contraction.md#r360--signed-equations-for-each-orientation)
4. **Measured and asymptotic evidence.** For the 994 nonsolutions from 4 through 1000, $p_0$ succeeds 912 times and its immediate successor succeeds in the other 82. Unconditionally every fixed multiplier below $e^{\gamma-1/2}=1.080275\ldots$ eventually gives a prefix too small to exclude a root at $y=c\sqrt n$. Ordinary abc gives $Y(n)=n^{1/2+o(1)}$ for the first successful cutoff. A written argument (R3.21, `heuristic`: it awaits a completed referee pass) says that under the **additional** Robert–Stewart–Tenenbaum refined abc upper bound all sufficiently large indices need at most one extra prime, and only $O(X/\log X)$ in $[X,2X]$ can need it. The remaining task is a bound valid from a covered index. [Proofs, constants, data and exceptional-set count](../branches/R-prime-prefix-roots.md)

**Turning this route into an interval proof.** A single prefix of $100001!/4$, using the 109 primes through 599, suffices for the entire interval $100001\le n\le110000$. The two choices of neighbour for each prime power are encoded in an integer lattice. A hypothetical root within the largest permitted height would give a nonzero vector of squared length at most 3,133. The supplied integer basis proves that every such vector has squared length at least 945,511,366. This rules out every assignment simultaneously and is independent of abc. An unrelated prime-witness calculation also excludes the 10,000 individual indices. This interval sits inside the published $10^9$ search; the new evidence tests the common-modulus method. [Interval certificate, proof and verifier](../branches/R-prime-prefix-roots.md#r323-one-short-vector-certificate-for-an-entire-interval)

For fixed $1<b<2$, ordinary abc eventually permits a single modulus from the first factorial to cover $[x,\lfloor bx\rfloor]$ using primes only through $x^\alpha$ with $b/2<\alpha<1$. The same least-root test can never cover the endpoint $2x$ even with the full starting factorial. Thus covering the entire residual interval left by E1.22 (conditional on E1.43) by a list of these certificates would require at least $2^{90}-104$ of them. The research target is a uniform lower bound on the shortest relevant vectors over a family of intervals. [Interval scale and ceiling](../branches/R-prime-prefix-roots.md#r324-the-maximum-interval-a-common-modulus-can-cover)

A complementary gate **keeps smoothness and discards the height**. Here the previous two-prime result uses only the factorial powers of 2 and 3. A practical uniform limit on their contribution to repeated prime factors in consecutive $n$-smooth numbers would cover the tail. These two relaxations preserve different information, so failure of one at an index does not invalidate the other. [Two-prime obstruction](../branches/E-two-prime-obstruction.md)

## B. Force a contradiction in the Pell index

```mermaid
flowchart TD
  P["A hypothetical solution gives a Pell index k"] --> K["Upper bound k by integer height"]
  P --> U["Every global unit returns to a scalar modulo s at k"]
  U --> V["Compute its first scalar return modulo divisors of s"]
  V --> J["Combine return orders by lcm"]
  U --> T["Measure 2-adic and 3-adic depths"]
  T --> J
  K --> E["Contradiction if a forced divisor exceeds the bound"]
  J --> E
```

1. **Necessary for a counterexample.** If $F=Ds^2$, a solution gives $m+s\sqrt D=\varepsilon^k$ for the least positive norm-one unit $\varepsilon>1$ of $\mathbb Z[\sqrt D]$. Chebyshev polynomials give a computable upper bound $k\le K$ using $F,D$ alone. In particular $K=O(\log n)$ asymptotically. The maximal-order result [A6.116](../branches/A-signed-exponents.md) also forces $k\mid h\mid6$, since this integral unit is a power of the maximal-order generator. Thus the forced orders must divide six as well as obey the height bound.
2. **Sufficient exclusion.** Exhibit any integral, positive, norm-one unit $\gamma$ and $d\mid s$. Its first power that is scalar modulo $d$ has index dividing $k$. The least common multiple of orders from several moduli or several units also divides $k$. If it exceeds $K$, the index is excluded. At $n=10$ the moduli 16 and 9 force orders 2 and 3 for one nonfundamental unit. Either order fits $K=4$. Together they exclude the index.
3. **Two prime-power leaves.** A solution forces $b_2\ge n/2-O(\log n)$ and $b_3\ge n/4-O(\log n)$ for **every** global unit, where $b_p$ is the $p$-adic valuation of the coefficient of $\sqrt D$ in its first scalar power modulo $p$. Only powers 1, 2 and 3 need inspection. Finding one unit violating the exact finite inequality suffices. Alternatively, for the fundamental unit $b_p$ is the first level at which two consecutive narrow class numbers in the $p$-power conductor tower agree. This gives an independent way to measure it.
4. **Open leaves.** Construct suitable global units for the changing $D$, or bound when one of those class-number towers first stops growing. A solution with fundamental Pell index $k=1$ still has to satisfy these tests. An independent local unit chosen only in a residue ring need not satisfy them. [Proofs, worked certificates and class towers](../branches/A-pell-order-witnesses.md)

### An exact class-number gate

The same index is Brown exactly when $\mathbb Z[\sqrt F]$ is generated by a single unit. Its least totally positive unit then has logarithm $\operatorname{arsinh}\sqrt F$. Write $h^+(4F)$ for its narrow class number. The exact class number formula gives the statistic

$$
Z_n=\frac{h^+(4F)\operatorname{arsinh}\sqrt F}
 {2\sqrt F\thinspace L(1,\chi_{4F})}.
$$

At a solution $Z_n=1$. At any nonsolution $Z_n\le\operatorname{arsinh}(\sqrt F)/\operatorname{arsinh}(2\sqrt F)$. Thus measuring $Z_n$ by independent means with error less than half this separation distinguishes the two cases. The separation is asymptotic to $2\log 2/\log F$.

A written argument (E3.5, `heuristic`: it awaits a completed referee pass) says that Dirichlet GRH and removal of the Euler factors through $n$ confine the imprimitive $L$-value to $[1/2-o(1),2+o(1)]$ on the whole sequence. If so, a hypothetical unbounded sequence of Brown indices requires $h^+(4F)\log F/\sqrt F\ge2-o(1)$. This simpler necessary condition is useful for looking for contradictions. It has weaker resolution than the exact gate. Computing the class number by first evaluating the same Pell regulator merely returns the original test. [Quadratic orders, normalization and source theorems](../branches/E-factorial-orders.md)

## C. Find an outside prime and prove it witnesses the index

1. **Exact gate.** Either find a prime with odd valuation in $L$ or find a negative quadratic character of $L$. A prime dividing $L$ just once is a sufficient special case. The abc mass theorem for such primes is asymptotic. A single unconditional witness can settle an individual index.
2. **Wilson leaf.** For $p=n+1+j$, test the fixed integer $W_j=j!(j!-(-1)^j)$ at $p$. There are two distinct directions of quantification. Varying $p$ for fixed $j$ studies many **different** factorial indices. Fixing $n$ and finding at least one $p$ covers that **one** index.
3. **Positive result.** The 500 consecutive Wilson squareclasses at $8\le j\le507$ are independent unconditionally (I3.8, `computed`). The primes witnessing all 500 indices in $[p-508,p-9]$ therefore have prime density $2^{-500}$. A written argument (I3.7, `heuristic`: it awaits a completed referee pass) says that under ordinary abc independence holds on every block of length $c\sqrt J$ beginning at sufficiently large $J$, for any fixed $c<2$. Neither gives coverage of all $n$. A pointwise signed-sum inequality in the branch note isolates the required change of quantifiers. [Wilson proofs and finite certificates](../branches/I-wilson-blocks.md)
4. **Quadratic-probe leaf.** Moduli $n^2+c<(n+1)^2$ isolate at most one prime above $n$. Six shifts gave negative symbols at 1,855 of 1,960 tested indices. With the eight-offset Wilson test, the union covered 1,901. A uniform proof needs a growing or adaptive family, or a different route for the misses. A written argument (B3.13, `heuristic`: its two identities were confirmed, its density paragraph awaits a completed referee pass) gives every fixed Wilson window combined with finitely many shifts of the form $a^4$ an explicit infinite blind spot. This obstruction has a narrower hypothesis than the six-shift experiment. [Polynomial reduction, simultaneous obstruction and data](../branches/B-quadratic-probes.md)

## D. Force an additional bad prime

Write $L=dr^2$ with $d$ squarefree and $P_n=\prod_{p\le n}p$. For the prescribed rational $j_n=256(N+1)^3/N^2$, the least elliptic-curve conductor in its fibre is $P_n d^2$ for $n\ge8$. Thus $L$ is nonsquare precisely when every rational curve at that $j$ has an extra bad prime. A sufficient leaf would be a family-specific conductor or discriminant estimate incompatible with conductor $P_n$, using the prescribed local reduction at the old primes. If the argument begins by factoring $L$ to compute $d$, it already used the sought certificate. This route has an exact target but, among these four, the least evidence for a useful quantitative bound. [Conductor theorem and isogeny estimates](../branches/E-factorial-conductors.md)

## Consecutive smooth neighbours with two prescribed powers

Under the two-depth relaxation, at most five supporting primes are now classified for both allocations, all heights and all indices (T4.10). The first unresolved support size is six. A separate exact test excludes every squarefree kernel in an explicit growing range. The full factorial product has all primes through $n$, so the remaining support sizes matter for Brocard. [Results, dependencies and next cases](prescribed-smooth-neighbours.md)

## Which leaf to work on first?

For one further index, first try to reject the distinguished relation
$\delta_D$. Then test the two unbounded coefficient cases and the
factorial restriction in the quartic height problem. The
[review and priorities](research/2026-12-12-pro-integration.md#priorities-after-review)
explain the separating examples and the two bounded exponent cases.

### Candidate tests at one index

The [December 14 review](research/2026-12-14-web-integration.md)
adds the following provisional implications. They carry no independent
referee status. In particular they cannot yet be used to shorten a
verified range.

- **Contradict a required congruence.** Write $F=Ds^2$ with $D>1$
  squarefree. [A6.158](../branches/A-web-factorial-order.md)
  requires a specific Bernoulli residue to vanish at every eligible
  prime in $((n+2)/4,n/3]$ above the index bound. A single nonvanishing
  would suffice for exclusion. The character changes with both $n$ and
  the chosen prime. No pointwise nonvanishing input is known here.
- **Reconstruct a unique split.** A6.165–166 take a dyadic congruence,
  then one scaled odd sign at each remaining prime. A missing fraction
  or sign excludes the index. Otherwise check the resulting integer gap.
  Compare [A6.138](../branches/A-web-period.md) in the two unbounded
  exponent cases. Both methods use the same unit. Counting their
  matching valuation predictions as independent tests would be circular.
- **Forbid one last quotient.** Factor $N=UQ$ with $U\ge9(Q+1)^3$
  and at least two distinct prime factors in $U$. [R3.99](../branches/R-web-mixed-prefix.md)
  would reduce exclusion to absence of the specified terminal digit on
  all proper coprime splits of $U$. Taking $Q=1$ always leaves the
  full modulus. A gain requires a smaller $U$ and a uniform bound on
  its digits.

The [reviewed Wilson estimate](../branches/B-wilson-smooth-density.md)
controls independent rows for each fixed block before taking a prime
density limit. A witness for this index requires the prime and the row
to satisfy the Wilson offset relation. The [cluster estimates](../branches/C-web-higher-intersections.md)
instead constrain several roots at once. A single survivor evades them.

### Interval certificates and alternative tests

For a uniform interval certificate the following inequality suffices. For a block starting at $x$, choose a prime cutoff, a height ceiling for the block endpoint, and a rounding scale $T$ as in R3.23. With $d$ non-anchor prime powers, it suffices to find a basis of the exact congruence lattice whose leading Gram determinants satisfy

$$
D_i/D_{i-1}>d+(1+\lfloor d/2\rfloor)^2
$$

at every row, including a proof that the rows span the full lattice. A structural bound of this kind, with explicit constants on a sequence of overlapping intervals, could be combined with the small-index results. It is a stronger goal than needed: one exceptionally short vector can spoil the lattice test even when its coordinates cannot encode a prime-power assignment. A second line of attack is to eliminate just the short vectors with binary assignment coordinates. These alternatives pinpoint what to inspect when the next attempted basis fails.


| Approach | Question to test | What progress would count |
|---|---|---|
| 1. Least roots on intervals | Can the two anchored orientations each be contracted to four groups, or can their remaining assignments be excluded by reconstructed height or a modular inverse? | Prove this for an unbounded family of factorial intervals with specified cutoffs. R3.66 gives an unconditional rank bound: only the inner prefix bits remain free over the reals. Their binary constraints and exact height remain the next test. [Independent signed rows](../branches/R-binary-contraction.md#r366--independent-signed-equations-from-the-outer-primes) |
| 2. Pell conductor towers | Can one certify an early plateau in the 2- or 3-power class-number tower, or exhibit a global unit with insufficient local depth? | One family covered by a construction independent of the original square test. The ramified case at 3 must be included. |
| 3. Pointwise prime coverage | How often do outside-prime certificates from different methods cover the *same* index? Can a theorem cover the remaining indices? | A proved pointwise bound on a specified range, or a deterministic second method covering every miss there. The density of a sign pattern at a single prime answers a different question. |

At $t=s$, any valid signed row uses a reduced modulus retaining at least
$(2e^{\gamma-1/2}-o(1))\sqrt{s}/\log s$ primes. This size bound applies
even when a multiplier removes some factorial prime powers. [Reduction
and prime count](../branches/R-binary-contraction.md#r365--which-factorial-prime-powers-a-signed-row-can-use)

Classification requires an argument for the worst surviving index. Finiteness, mean values, the absence of extra solutions in a bounded experiment, and a measure-zero exceptional set allow a single further solution. The first two interval approaches supply explicit numbers at which an individual certificate succeeds or fails.


## Evidence and reproduction

The [December 12 source record](research/2026-12-12-pro-sources.md)
covers the ten PRO reports and the exact code replays. In the
[zero-run supplement](research/2026-12-12-zero-runs.md) only the
finite comparisons R3.80–81 are cross-checked. The proposed general
bounds await review. No Lean compilation or axiom audit was run for
the PRO intake.

The Gram and adjugate lattice verifiers of R3.23 use standard-library integer arithmetic. The claims database records the two-method computations: the 500-row Wilson rank, by binary character elimination and by gcds with integer square tests (I3.8), and the prefix cutoffs at every index through 1000, by two implementations (R3.22). The branch notes report 3,725 local order comparisons and 66 class-number transitions for the Pell checks, and 11,760 comparisons for the quadratic probe experiment.

On 2026-12-09 the merged project built in full with Lean 4.24.0 and the pinned Mathlib (7,638 jobs), with no project axiom among its 2,283 theorem declarations. The standalone file `DependencyArithmetic.lean` checks the signed common-factor implication for the Wilson rows, the partial-modulus exclusion and the Pell-index divisibility bound; it compiles on its own with `lake env lean` and is outside that build and audit. The earlier written arguments in that review were refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database); the claims left `heuristic` there await a completed pass. [Standalone Lean source](../lean/DependencyArithmetic.lean) · [Interval verifier](../scripts/arithmetic/prefix_lattice_certificate.py) · [Independent adjugate verifier](../scripts/arithmetic/prefix_lattice_dual.py) · [Verification state](conditional-synthesis.md#verification) · [Claim registry](../INDEX.md)
