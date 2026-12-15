# Which outside tools can see a single factorial square?

For $n\ge4$ call $n$ a Brown index when $n!+1=m^2$ for a positive integer $m$. Put $T=n!/4$, so the equivalent factorization is $T=u(u+1)$ with $m=2u+1$. The search question was what else must exist **at that very index**. A theorem about almost all indices can leave every hypothetical solution untouched.

This is the initial research ranking, updated after the first counterexamples. Scores from 1 to 5 are judgments of **leverage for classification, feasibility of the next step, value of partial results, and suitability for formal proof**, in that order. The order gives extra weight to methods that work on one solution and to genuinely different sources of information. An independent explorer was given the equation and earlier obstacles before seeing the ranking. That search led to the signed kernel and joint approximation work, including a way to refute an attractive height assumption.

| Rank | Field | Link | Scores | Decisive test |
|---:|---|---|---|---|
| 1 | Simultaneous approximation and squareclasses | Precise | 5, 4, 5, 3 | Can a root have enough shifted squares or short relations? |
| 2 | Representation theory and graph homology | Precise | 5, 3, 5, 5 | Does a local character extend with small mixed traces? |
| 3 | Arithmetic dynamics and class field theory | Precise | 5, 3, 5, 3 | Which sign assignments are detected by the return of a marked vector? |
| 4 | Digital sums in varying bases | Precise | 4, 4, 5, 2 | Can the actual parity patterns of two nearby factorials coexist? |
| 5 | Prime sieves and character sums | Precise | 4, 4, 5, 3 | Can a witness be forced for a specified index, after translation? |
| 6 | Coding and information theory | Precise | 4, 4, 5, 4 | Can sign rows at the cubic-log count actually satisfy all the inequalities? |
| 7 | Arithmetic differential equations | Precise | 4, 4, 5, 4 | Is the first short derivative nonzero on the adjacent pair? |
| 8 | Hyperbolic geometry | Precise | 4, 3, 4, 3 | Can a single factorial axis spend almost all its time in the cusp? |
| 9 | Spectral graph theory | Precise | 3, 5, 5, 4 | Can an eigenvalue force an impossible weighted sign code? |
| 10 | Integer polynomial approximation | Precise | 3, 4, 5, 3 | What does equality of traces within a permutation type cost? |
| 11 | Arithmetic geometry of covers and divisors | Precise | 4, 3, 4, 2 | Do heights stay linear after imposing order of contact? |
| 12 | Additive combinatorics | Precise | 3, 4, 4, 4 | Does one cancellation force polynomial concentration? |
| 13 | Homogeneous dynamics | Analogy | 4, 2, 3, 2 | Does a packet theorem apply to the particular period? |
| 14 | Function fields | Analogy | 3, 4, 3, 5 | Does derivative divisibility survive specializing at zero? |
| 15 | Statistical mechanics | Precise | 2, 4, 4, 4 | Can a spectral gap distinguish an actual hit from two cheap states? |
| 16 | Algebraic complexity and decision trees | Precise for trees, speculation for circuits | 2, 4, 4, 4 | Could a smarter order make the restricted search cheap? |
| 17 | Model theory | Speculation | 2, 2, 2, 3 | Can the varying list of primes be quantified in the chosen structure? |

## Three primary investigations

### 1. Squareclasses from a single root

[R1.35](../../branches/R-grh-shift-rank.md) used Dirichlet GRH for relations among nonsquare probes. [R1.36–38](../../branches/R-elliptic-probe-heights.md) put the offsets on elliptic curves. Instead start at an actual integer root and ask about *all* multiplicative relations among $H_a=a^2+2am+1$. Each relation produces a rational point on a double cover. An integer Padé approximation on that cover gives a sign-bias bound. The combined mass at primes through $\log n$ controls short relations, and the graph of shared prime divisors separates the supports of a basis. These facts turn cancellation into a [rank bound](2026-12-11-probe-rank.md). No assertion that a large rank contradicts Brown has been justified.

**Disqualifying test.** A relation may be a singleton, even at a genuine root. For $n=4,m=5$ one has $H_2=25$. An argument based on the absence of individual squares already fails. Try forcing a *large family* of such identities via the factorial, or finding another object whose forced dimension is smaller than the rank proved here.

### 2. A global representation with local data

V1–V4 pursue combinatorial identities. Here the local information is richer than the order of the group. In $A_n$ use the restrictions of a character to every prime-power order. The prescribed signs and a degree interval are equivalent to Brown. The much stronger identity $\chi\bar\chi=1+2\rho_{A_n}$ is realized on the cycle spaces of disjoint-subset graphs for all three examples. It fails for every other index. The proof uses integrality of character multiplicities on abelian subgroups. [The construction and the distinction between the two statements](2026-12-11-alternating-graphs.md) matter equally.

**Disqualifying test.** A restriction along $A_n\subset A_{n+1}$ alone does not relate two Brown witnesses. The next index need not be Brown, and the signs prescribe no values at mixed orders directly. At $n=12$ one can prescribe modular signs with a necessary jump already at seven moved letters. The promising target is a natural, functorial lift that controls mixed orders without presupposing a graph or neighboring solutions.

### 3. Ray classes as an independent measurement

A6 and R4.23–28 describe a return in a quadratic order. Measure instead the return of a **vector**, retaining the sign erased by projectivization. For each odd prime through $n$, compare the 2-part of the residue group to that of a narrow ray class group. The common narrow class number cancels from comparisons by [Kopp and Lagarias, Corollary 6.7](https://arxiv.org/pdf/2212.09177v3#page=34). The maximal scores identify exactly the odd blocks assigned to $u+1$. This gives a [two-candidate test](2026-12-11-ray-profiles.md), and a ramified ideal relation can greatly reduce the number of moduli needed. The measurement itself may be expensive.

**Disqualifying test.** [Nonfactorial controls](2026-12-11-ray-controls.md) preserve internal unit images while changing a coefficient at an outside prime. Returning to a line, or reading only internal congruences, cannot recover that missing size. A theorem about ramified relations or ray scores *along the particular factorial fields* is required.

## Other ways to force information

**4 · Digital sums.** B8.23–28 treat fixed bands and the doubled branch $T=t^2(t^2-1)$. Legendre's floors split the prime weights into odd and even exponents. Sander's prime sum estimate works with a fixed number of digits. A derivative estimate of Karatsuba and bilinear differencing allow the [number of powers to grow](2026-12-11-growing-digits.md). For pairs of indices the first frequencies can nearly coincide. Test especially $j/i$ close to a rational of small height. A single-index limit law does not give joint cancellation. The [moving parity calculation](2026-12-11-sharp-gap.md) addresses this separate question. No small-part bound is known for a general Brown split.

**5 · Sieve theory.** Compare B3.9–10, B7 and I3.11. Wilson's theorem converts $n!$ near $p$ or $(p-1)/2$ to short products. Burgess bounds, short-interval estimates for multiplicative functions, splitting in finite extensions and elementary sieves have different ranges. See [runs near a prime](2026-12-11-wilson.md) and [reflection](2026-12-11-reflected.md). A long run witnessed by one prime can leave many uncovered indices when all runs are translated. A particularly useful control is $s=3$ in the half-prime window, where the ordinary test always passes but the doubled test can fail. The missing uniformity is in the index, including large prime gaps.

**6 · Coding.** C5.17 gives a formal cubic-log estimate, C6–9 study constants and relaxations. The [signed autocorrelation](2026-12-11-signed-kernel.md) uses positive semidefiniteness in the *rank order* of the rows. [Joint Padé constraints](2026-12-11-joint-signs.md) treat products of more than two signs. [Actual prime weights](2026-12-11-factorial-signs.md) and a [regular construction](2026-12-11-regular-signs.md) test the inference from such inequalities to a smaller global exponent. Synthetic rows can pass without supplying size-controlled integer representatives. A factorial-specific obstruction needs a further condition, for example on simultaneous lifts at the real place.

**7 · Arithmetic differentiation.** A12 starts with $D_w(p)=w_p$ and the product rule. A nonzero common derivative on $u,u+1$ would be useful if much smaller than its arithmetically forced size. [Pasten, Theorem 2.8](https://arxiv.org/pdf/2106.16165#page=5) requires three terms larger than one. The increment here is one. The [integer jet analysis](2026-12-11-jet.md) determines the last successive minimum up to a polynomial additive error. All small solutions to the derivative congruence annihilate the product. A common second coefficient after an unmatched first coefficient supplies a control against weakening the gap-preserving hypothesis. A higher-order argument needs a genuinely nonzero short direction.

**8 · Hyperbolic geometry.** The axis with endpoints $\pm\sqrt{n!}$ has primitive form $[1,0,-n!]$ of discriminant $4n!$. Its primitive oriented period is $2\operatorname{arsinh}(c\sqrt{n!})$ for the least positive coefficient $c$ of a Pell solution in the factorial order. At $c=1$ the original lifted cusp excursion alone leaves only bounded time outside any fixed height cutoff. The [period estimate](2026-12-11-spectral-periods.md) shows that even much longer periods are rare. Replacing $n!$ by $v^2-1$ makes the short period automatic, so order size and nonsquareness by themselves are insufficient.

**9 · Spectral graphs.** The hypercube on prime blocks has a weighted adjacency operator. A lower bound on the leading eigenvalue of a family of subsets yields a code-size bound related to [Navon and Samorodnitsky, Proposition 1.1](https://arxiv.org/pdf/math/0702425#page=2). The weighted proof in the period note combines this with partial agreement in other coordinates and improves the prime-prefix cost in W4.16 and the H5 gap manuscript. This controls a set of many rows. A single survivor can be isolated without contradicting the bound. Local dynamics on the cube also have the bottleneck below.

**10 · Integer approximation.** V5's abelian test leaves open the effect of fusing many elements into one conjugacy class. A product of four-groups on disjoint blocks makes equal-weight elements conjugate after adjoining a disjoint odd cycle. Fourier integrality then gives an exact [lattice and disk problem](2026-12-11-character-disk.md). A periodized Gaussian bounds the cost of the inverse construction up to polynomial factors. Test with primes dividing the chosen polynomial evaluated at $1/4$ after clearing denominators. In particular 5 really must be removed from the explicit certificate. For involutions and a disjoint odd prime cycle of opposite sign the compatible tables [extend globally and attain the subgroup optimum](2026-12-11-extension.md). This gives no simultaneous size control at every other mixed type.

**11 · Arithmetic geometry.** D3.25 and E6 warn about controlling height. For several solutions $i$ above an anchor $N$, the equations $y_i^2=1+4(i!/N!)z$ define a multiquadratic cover. Passing to double-cover quotients avoids using constants from a theorem on a growing family. For three consecutive ratios the [elliptic divisor calculation](2026-12-11-height-obstruction.md) forces coefficient height of order at least $d^2\log N$ at fixed defect along powers of two. This tests the height hypothesis without assuming three consecutive Brown indices. [Universal approximation](2026-12-11-nested-jets.md) also has a degree obstruction. Nonvanishing at the large point and growth of coefficients are distinct issues.

**12 · Additive combinatorics.** For the sign-weighted logarithmic sum in I4.4, one exact hit supplies only two opposite sign choices. The continuous inverse theorem of [Nguyen and Vu, Theorem 2.8](https://arxiv.org/pdf/1004.3967#page=8) needs at least inverse-polynomial concentration. Integer spacing and a weighted distance bound [exclude this hypothesis](2026-12-11-balanced-tests.md) throughout fixed exponential scales. The [local limit calculation](2026-12-11-interval-search.md) explains why plenty of moderately close choices do not answer the original question.

**13 · Homogeneous dynamics.** [Einsiedler, Lindenstrauss, Michel and Venkatesh, Theorem 1.3](https://arxiv.org/pdf/1109.0413#page=4) concerns the packet of geodesics. In [Aka and Einsiedler, Theorem 2](https://arxiv.org/pdf/1403.2016#page=2) the ratio of total packet length to selected length must be $o(\log D)$, with $D$ the discriminant. One short orbit cannot simply be substituted. [Aka and Shapira, Theorems 2.8, 2.12 and Example 2.11](https://arxiv.org/pdf/1201.1280#page=6) also highlight the role of a fixed field and fixed allowed primes. The field and conductor here vary. Compared with A6 a sufficient estimate would force a positive fraction of *this orbit* below some fixed cusp height eventually. No such input was found. The marked dynamics of investigation 3 retain individual information.

**14 · Function fields.** Compare F4.1 on Carlitz factorials. In characteristic zero deform $T$ to $P(t)=\prod_{p\le n}(t+p)^{v_p(T)}$. A square polynomial $1+4P$ would force its root to divide $P'$ while being coprime to $P$, impossible for $n\ge8$ by degree. At $n=5$ ([example](2026-12-11-balanced-tests.md)), $1+4P(0)=121$ but $P'(0)=31$. The failed implication is visible before asymptotics. A replacement needs an integer derivative with divisibility at a single point.

**15 · Statistical mechanics.** Take energy $\log^2(u/v)$ on coprime splits. A [low-temperature partition estimate](2026-12-11-balanced-tests.md) would separate the cases by a constant additive gap. But any two-spin face reverses the ferromagnetic lattice inequality and three coordinates obstruct a simultaneous reversal of all interactions. A two-state bottleneck slows single-spin Metropolis dynamics even on nonsolutions. Thus an argument based simply on slow mixing does not certify the desired energy level.

**16 · Complexity.** In the straight-line model from [Qi Cheng, §1](https://qcheng2023.github.io/paper/factorial.pdf), a program for $m$ gives $n!$ with two further operations. The ultimate complexity studied there allows nonzero multiples, whereas the identity uses the exact factorial. No required lower bound on the joint description of $m-1,m+1$ follows. For the actual interval searches around R3, restricting the allowed certificate makes the question tractable. [Descending weight order is optimal](2026-12-11-interval-search.md) even against adaptive choices. Allowing congruence cuts or direct integer square roots changes that model.

**17 · Model theory.** K4 studies a real factorial phase and E1.42 records height issues in other encodings. Requiring the set of integer pairs $(n,p)$ with $p$ prime and $p\le n$ itself to be definable in an o-minimal expansion of the reals would make the infinite discrete set of primes definable by projection. This is immediate from [A. J. Wilkie, *O-minimal structures*, Astérisque 326 (2009), p. 132](https://numdam.org/item/AST_2009__326__131_0.pdf#page=3). An analytic interpolation evaluated externally at integers avoids this objection, but even a hypothetical bound $O_\epsilon(H^\epsilon)$ at height $H\asymp\sqrt{n!}$ would exceed the trivial count through $n$ for every fixed $\epsilon>0$. A useful encoding needs a different height or an individual nonintersection result.

## Source and evidence policy

Detailed proofs, bibliographies, explicit controls and the division between formal proofs, reviewed arguments and finite checks are linked from the [morning report](2026-12-12-overnight.md). In addition to references given in those notes, the homogeneous-dynamics comparisons use the cited sections of the following preprints.

* M. Einsiedler, E. Lindenstrauss, P. Michel and A. Venkatesh (2011), [*Distribution of closed geodesics on the modular surface, and Duke's theorem*](https://arxiv.org/abs/1109.0413).
* M. Aka and M. Einsiedler (2014), [*Duke's theorem for subcollections*](https://arxiv.org/abs/1403.2016).
* M. Aka and U. Shapira (2012), [*On the evolution of continued fractions in a fixed quadratic field*](https://arxiv.org/abs/1201.1280).
* Q. Cheng (2004), [*On the ultimate complexity of factorials*](https://doi.org/10.1016/j.tcs.2004.06.020), Theoretical Computer Science 326, 419–429, §1.
