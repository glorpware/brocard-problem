# Research results by topic

[Project summary](../README.md) · [Claim index](../INDEX.md) · [Branch and source guide](research/consolidation.md)

The index gives each claim’s current evidence level. Linked handoffs describe the checks available when their authors wrote them.

**Exact classification in an isolated Lean build.** [E8.21](research/height-verification.md)
uses the [quadratic height argument](research/conditional-height.md) and
[a port of the cyclic estimate](research/height-sources.md) from OpenAI Math.
Lean 4.36.0 checked both the pairs and the original set of indices.
The gaps in individual methods below describe what those methods alone establish.

[Counting and exclusion](#counting-and-exclusion) · [Pell equations and cubic restrictions](#pell-equations-and-cubic-restrictions) · [Approximation and clusters](#approximation-and-clusters) · [Factorizations and prime witnesses](#factorizations-and-prime-witnesses) · [Squares near the root](#squares-near-the-root) · [Nearby powers and products](#nearby-powers-and-products) · [Square cofactors and coupled squares](#square-cofactors-and-coupled-squares) · [Factor assignments and root certificates](#factor-assignments-and-root-certificates) · [Shifts and factorial gaps](#shifts-and-factorial-gaps) · [Searches and spacing](#searches-and-spacing) · [Pell indices and odd powers](#pell-indices-and-odd-powers) · [Classification and conditional bounds](#classification-and-conditional-bounds) · [Other models and evidence limits](#other-models-and-evidence-limits)

## Six-branch integration · 15 December 2026

[Sources, decisions and limits](research/2026-12-15-six-branches.md)
cover the five manuscripts and nine original Lean drafts.

- [C10.59](../branches/C-autocorrelation-bounds.md) bounds the count
  through $X$ by $0.532687(\log X)^3+O((1+\log X)^2)$.
  [C10.52–56](../branches/C-autocorrelation-grid.md) approximate the
  best ratio for the signed kernel to within $1/(3q^2)$ on a grid
  of step $1/q$. C10.57 and C10.61 keep the integer tests explicit.
- [E3.76–79](../branches/E-cross-residue-rank.md) force growth of the
  binary cross-residue rank. [E3.80–82](../branches/E-regular-columns.md)
  strengthen the pairing bound. [E3.83–86](../branches/E-rank-spacing.md)
  bound the low-rank exceptions. [E3.89–92](../branches/E-character-rank.md)
  use Dirichlet GRH for stronger bounds.
- [E3.93–107](../branches/E-signed-radical.md) treat quadratic twists,
  both signs and the dimensions left in the pairing kernels. The
  [single-prime construction](../branches/E-prime-twist.md) maximizes
  rank on a specified family of classes.
- [E3.108–116](../branches/E-quadratic-sieve.md) give a quantitative
  quadratic large sieve. [E3.117–122](../branches/E-factorial-endpoint.md)
  sharpen the prime rectangle bounds. At every sufficiently large Brown
  index there is a sign at which the pairing rank is
  $\gg\sqrt n(\log\log n)^2/(\log n)^3$ while the kernel dimension is
  $\gg n/\log n$. [E3.120,123–125](../branches/E-sign-endpoint.md)
  distinguish the two signs, their sum and the auxiliary prime.
- [E3.126–130](../branches/E-both-orders.md) evaluate the next
  pairing for square upper neighbors. [E3.131–137](../branches/E-many-order-four.md)
  produce large simultaneous summands at both signs. At $B=4096$
  the [negative](../branches/E-4096.md) and
  [positive](../branches/E-4096-fourth.md) curves have rank zero
  with two-primary Tate–Shafarevich groups of sizes 64 and 16,384.
  The positive group uses four pairings. The [finite check](../branches/E-4096-central.md)
  in E3.141 is separate. This example fails the factorial condition.
- [E3.150–152](../branches/E-rank-tail.md) count Brown indices where
  some allowed deletion of primes leaves a low-rank matrix. [E3.153–156](../branches/E-count-by-rank.md)
  give absolute counts of Brown indices where either sign misses
  a prescribed elementary dimension. These results use
  [moving prime bands](../branches/B-moving-band-kernel.md) and
  [exact factorial weights](../branches/B-terminal-projection.md).
- [E7.56–58](../branches/E-factorial-odd-image.md) give full odd
  image at all candidate inputs. [E7.59–62](../branches/E-class-character-twist.md)
  close off the proposed class group exponent test.
- [B8.98–100](../branches/B-support-reconstruction.md) recover a
  sparse exchange by higher modular lifts. [B8.105–108](../branches/B-band-bias.md)
  bound the number of such indices under a majority condition.
- [B8.109–112 and 120](../branches/B-middle-convergent.md) test
  squareness at a single continued fraction column. [B8.113](../branches/B-central-period.md)
  relates this to a period. [B8.114–119](../branches/B-optimal-cutoff.md)
  optimize the guarantee from a count. [B8.121–125](../branches/B-partial-powers.md)
  double its threshold by allowing partial powers.
- [B8.126–127](../branches/B-binary-lift.md) evaluate the lift by
  binary powering. [B8.128–131](../branches/B-signed-neighbor.md)
  recover a signed neighbor despite some wrong assignments.
- [I4.24–26](../branches/I4-product-sums.md) extend the precision
  of joint balance and congruence estimates. [B8.132–133](../branches/B-sharp-balance.md)
  give many false splits even with sharp leading support and
  relative error smaller than every fixed negative power of $n$.
- [B8.134–139](../branches/B-reconstruction-cover.md) give the leading
  cost of covering a family by a fixed list of guesses for the sufficient
  reconstruction test. [B8.140–144](../branches/B-small-lists.md)
  quantify the improvement for short lists on a narrow window.
  The inputs are [I4.27–28](../branches/I4-tilted-splits.md) and
  [I4.32, 34](../branches/I4-tilted-congruences.md) together with
  [I4.33](../branches/I4-fine-prefix.md).
- [I4.36–39](../branches/I4-two-bands.md) yield
  [B8.146–147](../branches/B-quotient-tuning.md). For every majority
  selector the false splits can have any prescribed unit gap residue
  even at moduli with many digits at two. For the nine cells,
  [B8.145](../branches/B-terminal-balance.md) reaches all gap tests
  through $\sqrt n/32$ under Dirichlet GRH via
  [I4.29–30](../branches/I4-terminal-characters.md) and
  [I4.35](../branches/I4-prime-subsets.md).
- [A4.52–53](../branches/A-unit-height.md),
  [A4.60–63](../branches/A-further-height.md),
  [A4.64–66](../branches/A-fifth-exchange.md),
  [A4.67–70](../branches/A-endpoint-height.md) and
  [A4.71–75](../branches/A-unit-constant.md) bound the modulus of a full
  unit target of height $H\ge2$. Two assignments require
  $N<H^{(21+\sqrt{21})/6}$ and three require $N<H^4$.
  Under ordinary abc, [A4.79](../branches/A-height-abc.md) strengthens
  the two-assignment exponent to $839/197+\epsilon$.
  [A4.80–83](../branches/A-boundary-pairs.md) treat nested and
  complementary pairs. [A4.84–86](../branches/A-pair-coefficients.md)
  give targets with exactly two assignments and $N\sim H^{5/2}$.
- [W1.9–11](../branches/W-eight-successors.md) give the sharp eight-term
  bound and the unique exception in nine terms. [W1.12–14](../branches/W-long-successors.md)
  use gap counts on arbitrary intervals. [W1.15–19](../branches/W-global-windows.md)
  bound exceptional starts simultaneously over all prime powers. The finite
  computation is W1.9.
- [U1.22–26](../branches/U-reflected-gap.md) put two reflected pairs
  of factorial successors vanishing modulo the same odd prime square
  at least 18 apart in radius. The finite computation is U1.25.

## Ten web investigations · 14 December 2026

[Review and next tests](research/2026-12-14-web-integration.md) ·
[Eight conversations, ten histories and corrections](research/2026-12-14-web-sources.md)

The first eight Wilson entries carry a prior review. The rest of this
group consists of proposals and open questions. None changes the
classification or the verified search interval.

| What would a solution have to do? | Evidence and limitation |
|---|---|
| Have a very specific unit | [A6.128–146](../branches/A-web-period.md) sharpen a period lower bound. [A6.147–170](../branches/A-web-factorial-order.md) relate the same unit to local signs and Bernoulli residues. Short periods and inconsistent signs could exclude individual indices. Long periods and consistent signs still allow the wrong gap. |
| Divide the prime powers almost equally | [E2.44](../branches/E-web-residual-mass.md) forces many exponents outside each fixed multiple class. [B8.71](../branches/B-web-character-distance.md) forces many primes in any fixed majority of reduced residue classes. Both lose the exact difference of one. |
| Give a small root on a smaller modulus | [R3.90–102](../branches/R-web-mixed-prefix.md) restrict the lifts and identify one terminal continued-fraction digit to exclude. The worst prefix is unresolved. |
| Realize particular ideal classes | [V5.81–97](../branches/V-web-odd-kummer.md) detect an odd-degree ideal class under a square-ideal hypothesis. [V5.98–110](../branches/V-web-even-reflection.md) separate an even-degree obstruction from rank already supplied by units. A square norm need not give a square ideal. |
| Coexist with nearby solutions | [C5.110–130](../branches/C-web-cubic-collision.md) constrain a common root prime at gap three. [C5.131–151](../branches/C-web-higher-intersections.md) give short-window and rank candidates. Neither argument forces a second index. |
| Pass external-prime tests | [B3.73–80](../branches/B-wilson-smooth-density.md) extend the reviewed range of independent Wilson rows. [B3.81–99](../branches/B-wilson-valuation-rank.md) study dependencies modulo all powers. A sign law over varying primes supplies no witness for a prescribed index. |

## Ten PRO reports · 12 December 2026

[Assessment by lemma](research/2026-12-12-pro-integration.md) ·
[Versions, PRs and reproducibility](research/2026-12-12-pro-sources.md)

| Problem | Result and limit |
|---|---|
| A possible fourth index | [B8.55–56](../branches/B-neighbor-support.md) force thousands of distinct primes in each normalized neighbor using P2.1. [A6.116–119](../branches/A-signed-exponents.md) leave only four maximal-order exponents and bound the two multiples of three. |
| Quadratic and fourth-power tests | [B6.31–36](../branches/B-placement-comparison.md) remove the old size condition. Fourth powers and prescribed characters can reject different placements. |
| Carries and external primes | [R3.67–78](../branches/R-factorial-root-carries.md) distinguish infinite continuation, long false runs and finite height. [R3.80–81](../branches/R-zero-runs.md) extend the comparison through 290 and check one witness at 1527. The other arguments in that supplement await review. [B3.55–61](../branches/B-affine-prime-tests.md) force many simultaneous false positives through a growing prime range. |
| Arithmetic geometry | [E3.37–51](../branches/E-residual-ramification.md) give the level-210 obstruction at eight. [E7.15–26](../branches/E-marked-division.md) explain the role of the marked coordinate. [E2.1–11](../branches/E-diagonal-descent.md), [E2.12–23](../branches/E-height-and-radicals.md) and [E2.24–31](../branches/E-isogeny-fields.md) distinguish Fermat twists even when the geometric curve is fixed. |
| Exact structures | [V5.51–64](../branches/V-regular-and-moment.md) distinguish a numerical square from a symmetric-group square. [V5.65–80](../branches/V-factorial-field.md) separate square norm, square ideal and square element, with prime witnesses excluding 126 powers of two. |

## Outside approaches · 12 December 2026

[Complementary report](research/2026-12-12-complementary.md) · [Morning report](research/2026-12-12-overnight.md) · [17 fields ranked](research/2026-12-11-field-survey.md) · [Detailed evidence and reproduction](research/2026-12-12-evidence.md)

- **Actual Brown indices.** [C10.36](research/2026-12-11-diffuse-labels.md) lowers the logarithmic count exponent to $11/4+\epsilon$ for solutions with a square neighbor or the specified small prime weight. [C10.21](research/2026-12-11-sharp-gap.md) forces separation depending on the smaller squarefree part. At exponent three, [C10.59](../branches/C-autocorrelation-bounds.md) improves [C10.3](research/2026-12-11-signed-kernel.md) from $0.532706$ to $0.532687$.
- **One specified factorial.** [R1.45](research/2026-12-11-probe-rank.md) bounds relations between shifted squareclasses. The [representations and bundles](research/2026-12-11-bundles.md) distinguish a local trace condition from a stronger one contradicted by representation theory. [A6.80–94](../branches/A-ray-blocks.md) and [A6.95–98](../branches/A-single-order.md) recover the split from marked unit data. [B5.17](../branches/B-order-ranks.md) originally required full rank and a mass inequality. [B6.32](../ai/B6.32.md) gives a sufficient one-word test and [B5.56–57](../branches/B-pro-rank.md) extend the comparison through 32,768.
- **Why averages have limits.** [A5.39–43](research/2026-12-11-rigidity.md) give simultaneous restrictions even on labels of arbitrary size, with exceptions. [C10.44–51](../branches/C-residue-models.md) construct families passing many necessary conditions. [I4.21–23](research/2026-12-11-powerful-units.md) count false assignments in tiny intervals with simultaneous unit tests. [B6.10](../branches/B-growing-characters.md) shows a change in behavior at character order $(\log n)/2$ for a restricted construction. [B3.27–34](../branches/B-first-primes.md) show how the first exterior primes can cooperate or all fail.
- **Full unit residues.** [A4.28–36](../branches/A-assignment-lists.md) give two proofs of the upper bound three for arbitrary targets. The extreme pair determines possible middle ratios. No triple occurs for loss product through 8,192. The [interval decision model](research/2026-12-11-interval-search.md) explains why enumeration based on size alone is expensive.
- **Related mathematics.** [A12.14–20](research/2026-12-11-sliced-digits.md) give a growth exponent for any sublogarithmic integer difference of binary and ternary digit sums. The connection to Brocard comes from the cost of moving two primes as polynomials. A cheap motion does not force the unit gap.

## Counting and exclusion

- [C5.17](../branches/C-brown-index-count.md) gives a Lean-checked cubic logarithmic count. [C5.18](../branches/C-polynomial-factorial-count.md) extends the order to fixed rational polynomials of degree at least two with a fixed nonzero rational multiplier, by a reviewed written argument. [C5.49](../branches/C-brown-packing-refinements.md) treats the no-simple-root case. The polynomial $x^2-1$ has two simple roots.
- [R3.60–66](../branches/R-binary-contraction.md) quantify the cost of interval certificates. [W1.3–5](../branches/W-shifted-factorial-independence.md) restrict shared primes among nearby factorial successors. Neither supplies a covering of the tail.

## Pell equations and cubic restrictions

- [A6.64–79](research/A6-conductor-final-closeout.md) cover exact dilations, conductor ratios and finite rank checks. [R4.19–28](../branches/R-factorial-pell-surfaces.md) study the extra constraint imposed by a prescribed factorial coefficient.
- [B8.32–33](../branches/B-factorial-unit-second-moment.md) restrict the doubled case. [N4.67–69](../branches/N-factorial-norm-sieve.md) give norm conditions on the squarefree parts of the two neighboring factors.

- **Pell plateau exploration closeout (A6.40–63).** The final handoff
  consolidates the independently counted real and imaginary class-number
  families, exact valuation obstructions and general ramified towers.
  The last round proposes a $p$-adic $L$-value/normalized valuation
  bridge and independently computes residues through $n=55$; the combined
  arithmetic flags 49 of 52 indices, leaving only 4, 5 and 7. Both full
  producer and verifier reports reproduce byte for byte. The bridge,
  higher-precision sufficient conditions and CRT proof remain
  unreviewed written deductions (heuristic), distinct from the computed
  census and published inputs. The three standalone Lean sources have separate checks for their elementary lemmas. No unconditional finiteness, infinite-family membership or
  extended Brocard search range is claimed.
  [Final handoff, evidence and reproduction](../docs/research/A6-plateau-final-handoff.md)
  · [Latest p-adic research](../branches/A-pell-padic-plateaus.md).

- **Expanded Pell plateaus and exact valuations (A6.45–56).** An imaginary
  mirror-field class number now supplies an independent sufficient condition:
  if $n!=Ds^2$, $D\not\equiv6\pmod9$, and
  $3\nmid h(\mathbb Q(\sqrt{-3D}))$, every member with $n\ge24$ is excluded.
  The proof handles the conductor-two unit index and the ramified case at
  three; sharper residue cases have thresholds 15 and 18. Exact coefficient
  valuations also exclude the previous divisibility-only survivors $n=11,15$.
  At every ramified prime $p\ge5$, an initial class-number equality gives a
  depth-one tower, with a uniform sufficient threshold $n\ge4p$ and one-order
  genus-bound tests. Independent enumerations agree on 2,514,254 imaginary
  forms and 1,960,861 real states; all particular exclusions use exact finite
  comparisons or exact valuation contradictions. The written deductions passed
  independent AI review. Infinitude and unrestricted coverage remain open;
  Lean checks the auxiliary algebra. The finite examples lie within previously searched ranges.
  [Mirror theorem](../branches/A-pell-structural-plateaus.md)
  · [Exact valuations and further towers](../branches/A-pell-multiprime-plateaus.md)
  · [Expanded evidence and reproduction](../docs/research/A6-plateau-expansion-handoff.md).

- **Independent Pell class-number plateaus (A6.40–44).** Two unconditional
  sufficient conditions exclude a factorial index using class numbers counted
  without first computing a Pell unit or regulator. For $n\ge12$, the conditions
  $D\equiv3\pmod8$ and $h^+(16D)=h^+(4D)$ force dyadic depth two; for $n\ge15$,
  $D\equiv3\pmod9$ and $h^+(36D)=h^+(4D)$ force triadic depth one, including
  ramification at three. Both reach Pell index one. Independent algorithms
  verify 85 orders and 30,864 reduced-form states, including examples
  $n=13,21,22,29$. At $n=12$ the sequence $8,8,24,24$ refutes a proposed
  shortcut that mistakes an initial class-number equality for depth one.
  The written proofs passed independent AI review. Infinitude of the sufficient
  families and a uniform bound along all factorial kernels remain open; the
  auxiliary ramified congruence passed its standalone Lean check.
  [Theorems and finite inequalities](../branches/A-pell-class-number-plateaus.md)
  · [Evidence, review and reproduction](../docs/research/A6-plateau-handoff.md).

- **A8 cubic gap research handoff (A8.63–86).** [Final audit, exact coverage, reproduction commands and remaining review tasks](../docs/research/A8-final-handoff.md). Two independent AI referees checked the proof excluding normalized cubic factors for log n ≥ 5500. The interval between the finite results and this cutoff remains open.

- **Cubic Kummer rank and Wilson correlations (A8.78–A8.86).** A written local-global criterion gives prime-obstruction densities 11/18, 2/9 or 0 for integral factorial cubic equations, depending on the discriminant and adjacent cubes. A separate trace-equation capacity scan and dual exact residual checks exclude integer solutions to the trace equation for offsets 2 through 100000001. Offset 3 retains its separate rank-one obstruction density of 2/3. Dual modular tests at the 17 certified large primes produce 19 additional cubic exclusions; 15 exceed 10^15+40000. Individual polynomial witness bounds and growing-window density bounds are conditional on Dedekind GRH. The written deductions passed independent review. The unrestricted classification remains open. [Details and reproducibility](../branches/A8-cubic-rank-and-trace.md)

- **A8 cubic gap continuation (A8.71–A8.77).** Two exact methods exclude
  every index from 10^15+10001 through 10^15+40000, with cubic witness
  offsets at most 842 and separate ordinary square offsets at most 929.
  A written quotient-band bound improves the full-decision lift count to
  O(log n/log log n). Independent referees checked the fixed-offset density criterion and the two-band proof for log n ≥ 5500. Exact arithmetic verifies the numerical margins, and Lean checks the auxiliary scalar identities.
  [Proofs, checks and limitations](../branches/A8-cubic-gap-deepening.md)

- **A cubic factor exclusion family (A8.63–A8.70).** If `n=3q²`, `3∤q`, and
  `n+1` is prime, neither adjacent factor of `n!/4` can be a cube. The proof
  combines Wilson with the classical cubic-residue criterion for 2. For
  `n=3*4^h` with `h>=3` and `n+1` prime, the forced-residue size test rejects by depth `2h+1`.
  Two exact methods certify fifteen selected indices in the former cubic gap,
  thirteen above `10^15+10000`; all nine prior capacity survivors are replayed.
  The written deductions passed a fresh AI referee. The integrated Lean build and axiom audit verified the modular core. This is a cubic-subclass result, not an unrestricted classification.
  [Family, proofs and exact scope](../branches/A8-cubic-forced-residue-gap.md) ·
  [Reproduction and checks](../docs/research/A8-forced-residue-gap-verification.md)


- **Binary interval certificates (R3.40–R3.43).** A binary dual-support test
  certifies 50–64 even though the same lattice has a nonbinary vector of squared
  norm 11 below the old budget 22. Exact signed rounding extends the fixed prefix
  to its maximal endpoint 66; an admissible prefix assignment survives at 67.
  Two verifiers, small independent CRT oracles and corruption controls support
  these finite results. Twelve recurring intervals cover 50–167; a uniform
  family remains open. The scalar divisibility lemma passed the integrated Lean audit.
  [Proof and scope](../branches/R-binary-interval-certificates.md) ·
  [Evidence and reproduction](../docs/research/R3-binary-interval-handoff.md)

## Approximation and clusters

- [The reviewed Padé cutoff](../branches/D-pade-triple-cutoff.md) strengthens D3.20. D3.11 covers the box construction. The wider uniform bound in terms of interval length alone remains a candidate. [Earlier experiments](research/D3-final-handoff.md)
- [Separated power classes](../branches/D-power-class-runge.md) give additional restrictions on clusters. The [global Brown count](../branches/C-brown-index-count.md) settles the numerical target D3.1 by a different method.

- **D3.17–25 continuation (unreviewed proofs; finite exact experiments):** near-maximal weighted Padé forms give candidate logarithmic same-parity cluster exclusion and an explicit fixed-even-gap triple cutoff. Scale-dependent and near-power error counts refine the (5/6) candidate without reducing its general global exponent. Full approximant modules have a balanced monomial-determinant basis; 50/50 small saturated weighted-lattice cases yield short generating families, while 0/100 canonical bases meet the same all-row height test. The uniform short-module height estimate remains unproved. See [D3 research](../branches/D-approximation.md#d31725--near-maximal-pointwise-bounds-and-full-approximant-modules).

- **Weighted Padé follow-up (D3.11–D3.16).** A new author-checked written proof candidate targets the unconditional uniform interval bound O(H^(5/6)) for Brocard and fixed polynomial-factorial equations. It uses weighted integer boxes and five functions. It is `heuristic`, not independently refereed or Lean-verified; the global bound C5.17 depends on the endpoint instead. An exact two-method matrix experiment covers 135 triples and rules out universal B-smoothness of primitive leading coefficients. [Proof candidate and budgets](../docs/research/D3-weighted-five-function-count.md) · [Multicolumn theorem and arithmetic](../docs/research/D3-multicolumn-minors.md).

- **Padé determinants and local zero bounds (D3).** For the square-root
  factorial products in the counting argument, a maximal-order Padé triple
  of degree at most $d\ge B-1$ has at most $2B-3$ exceptional nonzero
  regular points, counted with multiplicity, where $B$ is the largest
  product index. This bound is independent of $d$. A separate theorem
  classifies the sharp reciprocal intervals for the degree-one basis
  $(1,z,f_J,zf_J)$. The written proofs passed independent AI review.
  Two exact programs verify 70 selected triples with no exceptional integer
  reciprocal $1/n$ for $n>B$; seven auxiliary integer statements compile
  in standalone Lean. The coefficient-height requirement for improving the
  published counting exponent remains open.
  [Results and scope](../branches/D-approximation.md#d3-padé-approximants)
  · [Proofs](../docs/research/D3-pade-determinant.md)
  · [Reproduction](../docs/research/D3-computation.md)


## Factorizations and prime witnesses

- [T1.24–26](../branches/T-prime-power-single-depth.md) classify a prime-power neighbor with one prescribed depth for primes 2, 3 and 5. [T6](research/T6-final-handoff.md) addresses moving primes. [W4](../branches/W-uniform-sparse-support.md) bounds sparse support. Its [multiplier extensions](../branches/W-low-height-factorial-packing.md) separate reviewed statements from proof candidates.
- [H5](research/H5-final-handoff.md) bounds capacity and gaps of whole-block splits. [I3](../branches/I-wilson-runs.md) studies runs of modular witnesses. [U3](research/U-closeout.md) supplies the finite certificates.

- **Factorials, multinomials and Diophantine equations (V).** The three completed
  research rounds add 55 records (7 formalized, 18 AI-refereed derived, 9 computed,
  21 heuristic, including organizing records). V1 gives binomial-order primitivity
  through $10^7$ and eventually, and candidate explicit and asymptotic small-conductor
  reductions; it does not bound the regulator. V2 classifies powerful signed factorial
  pairs with smaller index at least two, and checks residual square shifts 4 and 144
  through $100000$ (only $7!+144=72^2$). V3 gives a candidate scalar entropy–radical
  threshold bracket $[0.1427045,0.14275]$, with conditional power gaps under ordinary
  abc. V4's recursive Eisenstein sieve excludes the remaining signed cubic cases
  through $10000$, allowing arbitrary common divisors: only $2!=1^3+1^3$, with no
  positive difference. The finite computations share mathematical reductions, the
  newer ones awaiting independent review. These shift and power results alone do
  not settle the Brocard classification.
  [Research overview](../branches/V-connections.md) ·
  [Final handoff](../docs/research/V-final-handoff.md) ·
  [Replayed data](../docs/data/v-followup-results.json)


- **Local squares at every prime power (B1.2, B3.16–B3.20).** The nonsquares
  $12!+1$, $15!+1$ and $23!+1$ are squares modulo every positive modulus whose
  prime divisors are at most $2n$. Thus the proposed universal witness interval
  $(n,2n]$ fails even with arbitrarily high prime powers. The complete odd-prime
  test uses both the valuation and its remaining unit: $23!+1$ passes $47^2$
  but fails $47^3$, and $562!+1$ passes $563^2$ but fails $563^3$. Two independent
  computations agree on all 72,576 interval-prime profiles through $n=1000$.
  These are local-method results, not an extension of the search range.
  [Statements, proofs and certificates](../branches/B-local-power-audit.md)

- **Necessary support and large prime powers in both factors (R4.6–R4.9, H5.7).**
  For a hypothetical solution $n!/4=a(a+1)$, each factor needs at least
  $(2e^{\gamma-1/2}-o(1))\sqrt n/\log n$ distinct primes; excluding a fixed set
  of small primes increases the coefficient. Exact integer capacity bounds
  preserve the assignment of the 2-block. At $n=10000$, for example, the even
  factor needs at least 26 primes and the odd factor at least 45. The numerical
  table checks thirteen specified indices by two methods. Separately, the
  published search through $10^9$ and an explicit prime-product estimate give
  the three known solutions whenever either $m-1$ or $m+1$ is 10-free. These
  deductions are unconditional; compatible support bounds do not prove that
  a factor pair exists.
  [Factor-support proofs and table](../branches/R-factor-support.md)
  · [Exponent bound and 10-free classification](../branches/H-bounded-exponents.md)


- **Reflected prime divisors (U1).** For odd indices $a<b$ with $a+b=p-1$
  and $p$ prime, $p$ divides $a!+1$ exactly when it divides $b!+1$.
  The next digit depends on a harmonic sum and a product of odd numbers.
  For gaps through 52 a two-method certificate excludes simultaneous
  divisibility by $p^2$ for every such prime. For each fixed odd radius
  $r=(b-a)/2\ge3$, a separate character test excludes simultaneous squares
  for half the primes $p\equiv1\pmod4$ in the limit. The deductions concern
  pairs, not single indices. The written arguments received AI review;
  the five registered auxiliary Lean declarations passed the integrated build and axiom audit.
  [Results and limits](../branches/U-external-prime-depth.md) ·
  [Radius certificate](../branches/U-external-prime-depth.md#u117-a-bounded-gap-with-no-prime-cutoff-computed-certificate) ·
  [Prime scans](../docs/research/U-prime-power-jets.md)


## Squares near the root

- [A10.97–104](../branches/A-effective-signed-witnesses.md) restrict the exceptional family. [Norm quotients](../branches/A-exceptional-upper-strip.md) and [split-prime tests](../branches/A-exceptional-split-closeout.md) give further candidates. The finite computations A10.110, A10.115 and A10.116 do not resolve the unrestricted case.

- **Unconditional signed-square witness bounds (A10.87–A10.96, continuation).**
  Pollack's weighted theorem yields a written unconditional deduction that any
  nonspecial signed offset c has a simultaneous raw-prime witness of size
  O_eta(|c|^(1/2+eta)). Eventually all lower offsets s>=2 exceed n^(2-delta)
  for every fixed 0<delta<2; the only local upper-shift survivors in that window
  are u²±1. The onset is not evaluated. A separate elementary argument excludes
  nonsquarefree p+2 in the exceptional lower-square family. A10.92 and A10.95 passed independent AI review. See the [exceptional case](../branches/A-effective-signed-witnesses.md). Two exact methods agree for all 2,880,940 eligible
  primes through 10^8 and 19,999,998 signed shifts through magnitude 10^7; the
  complete reports reproduced byte for byte at closeout. The exact unconditional
  classification is open, and the registered auxiliary bridge passed the integrated Lean audit.
  [Proofs, computations and limitations](../branches/A-pollack-witnesses.md)
  · [Final handoff](../docs/research/A10-structural-closeout.md)

- **Close lower-square configurations under Dirichlet GRH (A10.43–A10.48).**
  Conditional on the explicit Dirichlet GRH hypothesis B3.15, the only natural
  tuple satisfying `n!+1=m²`, `m=w²+s` and `2<=s<n` is `(5,11,3,2)`.
  More generally, every such lower-square offset `s>=2` satisfies
  `n<(64 log(s)+93)²`, with natural logarithms. Two written proofs close the
  window: one joins a Chebotarev tail at 65,536 to 3,292 independently computed
  prime witnesses; the other uses local prime powers and the existing P4
  classification. A fresh AI referee checked both proofs and reproduced the
  complete new certificate. These are conditional written deductions, not a
  classification of all Brocard solutions. Neither proof uses abc. Both auxiliary
  Lean modules compiled with their 12 dependencies and passed scoped axiom
  checks; both registered declarations passed the integrated build and axiom audit.
  [Prime-witness proof and evidence](../branches/A-chebotarev-window.md)
  · [All-offset bound and second proof](../docs/research/A10-grh-offset-bound.md)
  · [Evidence and hostile review](../docs/research/A10-chebotarev-review.md)


- **A10 research closeout (A10.51–A10.86).** [Final handoff, evidence inventory and reproduction commands](../docs/research/A10-closeout.md). All eight computation pairs are retained; the last four were replayed byte for byte at closeout. The later mathematical deductions and four auxiliary Lean files retain their provisional statuses. The December 9 baseline build/test results above are not a build of the final A10 branch.

- **Class-field obstructions and global special-shift mass (A10.73–A10.86).**
  Written unconditional argument for positive shifts $2\le c<n$ (also odd
  $c<2n$ for $n\ge16$); negative exceptional shifts remain open. Coupled Wilson
  identities give simultaneous sharp subsequences of the two frontiers. Four
  exact comparisons include 498,586 nonspecial raw witnesses, cubic frontiers
  through 100,000, 314,559 block-capacity configurations and 57 positive
  mass classes with a negative control. The explicit $n\ge2^{38}$ tail for
  $u\le32$ assumes Dirichlet GRH. Written deductions await independent hostile
  review; the registered Lean norm identity passed the integrated audit.
  [Continuation](../branches/A-class-field-shift-obstructions.md) ·
  [Verification record](../docs/research/A10-class-field-continuation-verification.md).

- **Arbitrary-depth signed shifts and the quadratic frontier (A10.60–A10.72)**
  — an exact proposed local depth calculus, asymptotic densities, the unconditional
  special-shift radius $u\le n/3$, a GRH-conditional quadratic window, and the
  impossibility of unrestricted finite-modulus compression. Independent arithmetic
  algorithms agree on 508,428 local residue rows and 1,103,668 prime-specific
  failures through $n=5000$. The two computations are recorded as `computed`;
  the new written proofs await independent hostile review, and the Lean bridge
  passed the integrated Lean audit. [Continuation](../branches/A-signed-shift-depth.md) ·
  [Verification record](../docs/research/A10-depth-continuation-verification.md).

- **Which squares near a Brown root pass every local test? (A10.51–A10.59)**
  Assuming Dirichlet GRH (B3.15), for every $n\ge8$ and every integer
  $2\le |c|<n$, the congruence $(W^2-c)^2\equiv n!+1\pmod M$ has a root
  for each modulus supported on primes through $n$ exactly when $c=u^2\pm1$
  for a positive integer $u$. With prime tests alone the sharp threshold is
  73 for signed shifts and 61 for positive shifts. At $n=72$ the shift
  $-41$ passes every prime through 72 but fails modulo 9. For all $n\ge8$,
  supplementing the primes through $n$ with just **one fixed modulus**
  suffices: 39200 for both signs or 288 for positive shifts alone. These
  are the smallest choices supported on primes through 8.
  Special shifts lift unconditionally. Passing every test does not supply an
  integer square. The proof combines a conditional analytic bound with
  two exact scans of 524,284 signed shifts and a separate small-index check.
  [Proof and sharp thresholds](../branches/A-signed-square-windows.md) ·
  [Independent AI referee report](../docs/reviews/A10-chebotarev-fresh-referee.md) ·
  [Build and reproduction record](../docs/research/A10-verification.md)

## Nearby powers and products

- **Frontier interval above $10^{15}$ (I5.1, computed).** Two independent computations
  exclude all 10,000 indices $10^{15}<n\le10^{15}+10000$: each has a prime $p>n$ modulo
  which $n!+1$ is a nonsquare. Twelve of the fourteen original witness primes suffice.
  This says nothing about smaller indices: the search reported up to $10^{15}$ (P2) was
  not repeated here and stays `heuristic`.
  [Methods and witness set](../branches/B-witness-scales.md#finite-checks)

- **Two factorials shifted to powers of one base (M4).** For positive integers
  `n,t,p,i,d` and `b>=2`, the equations `n!+p=b^i`, `(n+t)!+p=b^(i+d)` have
  exactly four solutions `(n,t,p,b,i,d)` with gap `t<=100`: `(2,1,2,2,2,1)`,
  `(3,1,3,3,2,1)`, `(4,1,8,2,5,2)` and `(5,3,81,201,1,1)`. Two exact programs
  compute this; they share the index cutoff and the filters, which are written
  proofs. The same four are the only solutions whose base has no prime factor
  above 500 (computed). For bases with prime factors 2 and 3 the list of three
  is checked in Lean. A written proof gives
  $t>(1-\varepsilon)n\log\log n/\log n$ for all solutions with $n$ large.
  Under ordinary abc, each large pair of indices admits at most one positive
  shift; this is a published corollary (Dubickas–Sha) applied to $m!-n!$.
  The written proofs were refereed by a fresh AI agent, not by a person.
  [Unrestricted bases](../branches/M-unrestricted-gap-classification.md)
  · [Bounded prime support](../branches/M-smooth-base-classification.md)

- **Joint factorial squarefree kernels (A11).** Let D_n be the squarefree part of n!.
  The parity profiles of the prime valuations of n!, (2n)!, …, (2^(s−1)n)! have explicit
  logarithmic-support constants: log gcd(D_n, D_2n) = (3 log 2/2 − π/4)n + o(n), and the
  squarefree part of (2n)!/n! has logarithm asymptotic to πn/2. For fixed s, the complete
  prime-power blocks of n! divide equally among the profiles in the limit (A11.3, using
  Sander's exponential-sum theorem as published; convergence is slow).
  Baker–Harman–Pintz gives every profile at a prime in (n/4, n/2] when
  2^s ≤ 2^(−39/20)n^(19/40), for large n, with no numerical onset. D_a = D_b for
  2 ≤ a < b exactly when b = a + 1 is a square. These proofs are `derived` (AI referee,
  no person). Seven arithmetic lemmas are formalized in Lean; the finite tables are
  computed by two methods.
  [Proofs and scope](../branches/A-dyadic-squarefree.md)

- **Certified even products (H3).** For every even length $k\ge6$, a positive
  start $a$ with $a(a+1)\cdots(a+k-1)+1=y^2$ satisfies $a<2^{5k}k^{k+1}$
  (H3.7, a refereed written proof). A residue refinement of the square-bracket
  method (H3.19, also a refereed proof) confines solutions to an explicit finite
  set. Lengths 10, 12 and 16 have no positive start; this is checked completely
  in Lean (H3.9–H3.12). Lengths 14, 18, 20, 24, 28 and 32 have none either, but
  that is computed (H3.8, H3.18, H3.20, H3.21): beyond an explicit cutoff a
  refereed proof applies, and the starts below it are excluded by two
  independent programs and a third check. The [multistep extension](../branches/H-multistep-even-products.md)
  excludes lengths 22, 26, 30, 36, 40, 44 and 48 by two independent computations
  and reviewed polynomial bounds (H3.22–H3.27). This completes the classification
  for every even length through 32 and every multiple of four through 48.
  The [centered-gap continuation](../branches/H-centered-gap-extension.md)
  (H3.28–H3.35) gives reviewed denominator and valuation proofs. The general Laurent bound H3.30 awaits review. H3.31–H3.32 passed independent review and support two complete arithmetic scans excluding lengths
  34, 38, 42, 52, 56, 64. The [higher-order Laurent continuation](../branches/H-higher-order-laurent.md)
  (H3.36–H3.43) adds 41 exclusions, classifying every positive even length through
  128 and excluding 144, 160, 192. Two independent exact replays cover all 49
  inputs (98 matching report digests); the length-46 certificate reduces to
  32,377 starts and an empty tail. The quadratic-prefix argument H3.40 passed fresh review. The [dyadic argument](../branches/H-dyadic-coefficients.md)
  now proves H3.36 and the odd-part formula H3.37 for all lengths divisible by eight.
  [Counting starts](../branches/H-counting-starts.md) gives a polynomial-time algorithm in the
  numerical length and an asymptotic upper bound of $(11/10+o(1))k$ successful
  starts per even length $k$.
  Brocard's equation still requires control as the length grows.
  [Earlier proofs and data](../branches/H-even-products.md)

- **Factorial logarithms near powers of a fixed base (K4).** For a fixed base $b>1$ the
  phases $\log_b(n!)$ mod 1 are equidistributed with discrepancy $O_b(N^{-1/3})$. This
  gives counting laws for relative windows, including windows $c n^{-\alpha}$ with
  $\alpha<1/3$. Consecutive factorials are dependent: adjacent-window frequencies
  oscillate with $\log_b N$ and have no limit, while weights $1/n$ restore one. Several
  bases follow Haar measure on a relation subtorus; for bases 2 and 3 the effective rate
  $O(1/\log N)$ is very weak, and a faster rate (K4.14) needs a stated Diophantine
  hypothesis. Fourteen statements are written proofs, refereed on 2026-12-09 by a fresh
  Claude agent. Two exact identities (K4.8, K4.18) are checked in Lean. Counts through
  $n=10^6$ (K4.4, K4.17) are computed by three methods, one using integers only. Nothing
  here excludes a solution of $n!+1=m^2$.
  [Claims and proofs](../branches/K-gamma.md#k4-relative-distance-to-powers-of-a-fixed-base)
  · [Counts](../docs/data/k4-counts-1000000.json)
  · [Pair counts](../docs/data/k4-pairs-1000000.json)


## Square cofactors and coupled squares

- [E3](../branches/E-frey-two-isogeny-optimality.md) studies the exact discriminant maximum under rational 2-isogenies. [E7](research/E7-final-handoff.md) studies odd isogenies and cubic fields. [R1](../branches/R-conjugate-height-test.md) compares signed elliptic heights. The registered algebraic identities cover only part of these arguments.

- **A9 research closeout (2026-12-10).** The square-cofactor exploration
  is consolidated in the [final research report](../docs/research-A9-closeout-2026-12-10.md),
  with an artifact manifest, numerical read-back checks, reproduction
  commands and the remaining mathematical and formal-verification gaps.
  The report records the limits of the checks on that branch. No proof of the full
  conjecture, full new Lean gate or numerical abc cutoff is claimed.

- **Regulator packing and short class relations (A9.32–A9.37).** A direct
  written argument gives a pointwise regulator lower bound from any
  non-conjugation-invariant principal integral ideal. Under abc, every
  split-prime class relation in an admissible factorial field requires
  logarithmic norm at least (0.1221446585−o(1))n, or (0.2698603854−o(1))n
  at Pell index two. An independent radical-deficit inequality restricts
  fixed-prime valuations of square cofactors. Two exact bounded unit
  algorithms agree through n=1000, with Reg>16 log rad(n!) throughout
  44..1000. No eventual short-relation or regulator-growth theorem is
  asserted; the general written arguments await independent review. The scalar lemma passed the integrated Lean audit.
  [Proofs and evidence](../branches/A-regulator-class-relations.md)

- **Local squareclasses and maximal-order obstruction (A9.25–A9.31).** A
  written unconditional argument gives H/8 ± 12√H counts for every 2-adic
  factorial squareclass on every interval of H indices, with a sharp error
  exponent. D_n ≡ 5 (mod 8) is one such class. Two exact continued-quotient
  methods classify all eleven eligible indices through 85 (Eisenstein only
  at 37 and 41). The abc height bound also forces h(Q(√D_n)) =
  D_n^(1/2+o(1)) along any unbounded admissible sequence. The proofs await
  independent review and full Lean verification.
  [Proofs, algorithms and evidence](../branches/A-local-squareclasses.md)

- **Mixed-power cofactors (A9.20–A9.24, continuation).** A written argument
  under ordinary abc restricts all sufficiently large representations
  n! = a^q(b^k−1), q,k≥2, to eight exponent pairs: q=2..6 for k=2,
  (2,3), (2,4), (3,4). A cube square-cofactor cannot have doubled Pell
  index eventually; a maximal-order half-integral unit gives another
  obstruction. These arguments await independent review. Two exact
  methods agree on 23 nontrivial tuples through n=30.
  [Proofs, scope and evidence](../branches/A-mixed-power-cofactors.md)

- **Square cofactors (A9).** Under ordinary abc, every sufficiently large
  factorial has at most two positive representations n! = s²(x²−1), and
  their integer-coordinate Pell indices are 1 or 2. The proof gives an
  exact sufficient inequality involving the unknown abc constant, with no
  numerical cutoff. Independently of abc, a reviewed LCM/totient argument
  proves limsup M(n)/√log n ≤ 2.3681287722… . Two exact enumeration
  algorithms recover 16 representations through n = 5000, all at n ≤ 27;
  a separate square-divisor enumeration agrees through 50.
  [Proofs, finite table and verification scope](../branches/A-square-cofactor-packing.md)


- **Constructive coupled squares (E6, unconditional).** Every primitive positive
  solution of $a^2-6b^2=c^2$, $a^2+6b^2=d^2$ comes from a multiple of
  $Q=(25/4,-35/8)$ on $y^2=x^3-36x$. The condition $n!\mid b$ has an exact
  index period $R_n$, with $R_n\mid n!$ and, for $n\ge3$,
  $R_n\mid3n!/\prod_{p\le n}p$. Complex multiplication now gives
  $\max(a^2,b^2)\ge\exp((n!)^{5/6-\varepsilon})$ eventually for every
  $\varepsilon>0$, without abc or GRH. Explicit height constants identify
  $R_nQ$ as the unique least-height tuple at every index. The factor 211
  persists in the period deficit for every $n\ge422$; independent local
  computations extend through 100,000. The written proofs passed independent
  AI review; Lean checks 19 auxiliary theorems across the two E6 files.
  [Initial results](../branches/E-factorial-elliptic-denominators.md)
  · [Refinements and proofs](../branches/E-factorial-elliptic-refinements.md)
  · [Verification scope](../docs/research-e6-continuation-audit.md)
  · [Final E6 handoff](../docs/research/E6-finalization.md)

  Two further research drafts extend the local depth scan through one million
  and propose an exact perfect-power obstruction, torsion-resolved primitive
  mass estimates, and large-prime consequences. A separate arithmetic replay
  reproduced their certificates. These drafts are not registered as derived
  or formalized claims; independent proof review and full project validation
  remain outstanding. The handoff links the proofs, code, and certificates.


## Factor assignments and root certificates

- **Random coprime factorial splits (I4, unconditional).** The normalized log-ratio
  of a uniform ordered split of n!/4 converges to a strictly positive analytic,
  non-Gaussian density. Under the common-sign coupling, the mean-square error is
  asymptotic to (log(2π)−γ) log(n)/n. A local law holds at controlled shrinking
  widths, while an exact atom-size obstruction prevents extrapolation to the
  Brocard unit-gap scale. Two integer methods reproduce all split counts for
  4≤n≤64; a separate interval implementation verifies 64 numerical enclosures.
  The analytic results have independent AI review; the new auxiliary Lean source
  remains unbuilt. [Proofs and certificates](../branches/I4-random-coprime-splits.md)
  · [Research and verification record](../docs/research-I4-2026-12-09.md)


- **Dyadic root reconstruction and signed-core syndromes (N4.58–N4.66).**
  After depth k every free block is a 2^k-th power; the dyadic root
  classes compress to two classes modulo 2^(e-k). If the root product W
  is below 2^(2(e-k)), at most four complete assignments survive the
  dyadic congruence, with a sharp abstract example. This holds uniformly
  at depth floor(log2 log2 n) for n≥256; an averaged valuation envelope
  gives sufficient depth (1/2+ε) log2 log2 n in density. Written
  deductions await independent review. The complete dual signed-core
  scan now covers 4–8000 (9022 cores); 43 exceptional indices above 7
  receive full quartic lifting, and every index 8–8000 is excluded
  using character lifting and dyadic roots alone. An independent
  syndrome audit separates character-only rank from the affine
  2-character right-hand side: last rank defect 474, last odd-e
  consistent affine system 186. These are finite observations, not
  eventual rank results. Lean verified the auxiliary root-size inequality.
  [Proof candidates and full finite results](../branches/N4-dyadic-root-and-core-syndromes.md)
  · [Verification and handoff](../docs/research/N4-dyadic-root-verification.md).

- **Free-block mass in density and exact CRT continuation (N4.50–N4.57).**
  Written proof candidates give the limiting logarithmic free mass
  `c_k=(1+2*4^(-k))/(3*2^k)` at fixed depth k in natural density, using
  factorial character sums and a weighted two-prime second moment. At
  depth one this is 1/4, with sharp prefix exponents 1/6 and 1/3 for
  two-way and one-way CRT. On the independently defined family V_1^3≤H
  both entire canonical cores are excluded (negative complement for
  n≥256); the candidate family has density one. Noncanonical cores and
  exceptional indices remain open. The finite dual audit checks
  17,241,768 free-membership tests through 8000, including four depths
  and independent canonical-negative reconstruction. It is not a full
  all-core scan beyond 3000. Analytic deductions await independent
  review. Lean verified the auxiliary factor-size implication.
  [Proof candidates and certificates](../branches/N4-free-block-mass.md)
  · [Verification and handoff](../docs/research/N4-free-mass-continuation-verification.md).

- **Factor-assignment rejection audit and restricted uniform exclusions (N4.45–N4.49).**
  The complete N4 scan through 3000 rejects 3732 canonical residues by size
  and only eight by ordinary divisibility; no residue fails the unitary gcd
  test. Of 378 nontrivial cores at indices at least 8, only the negative core
  at 1440 reaches the divisibility test. Independently reviewed proofs exclude
  the refined positive empty core retaining only the 3-block at every
  `n=9^k+2`, and only free blocks at 3,5,7 at every `n>=256`.
  These are restricted assignment classes, not exclusions of every assignment
  at those indices. A counterexample shows why ordinary divisibility cannot
  replace the unitary condition. N4.38's elementary CRT lemma now has an
  independent AI review. Lean verified the small-cofactor implication.
  [Statements, proofs and exact scope](../branches/N4-factor-assignment-obstruction.md)
  · [Verification and handoff](../docs/research/N4-factor-assignment-verification.md).

- **Uniform terminal signatures (N4.42–N4.44).** Gallagher's aggregate
  prime-character estimate yields simultaneous signatures in a moving
  power-of-two progression, including control of a possible exceptional
  zero. Signed core differences and nonzero later-stage kernel words
  obey conductor separation; fixed-depth free-block CRT completion
  uses a prefix cutoff exponent above 1/(2(2^k-1)).
  These written deductions await independent review.
  [Supplement](../branches/N4-terminal-signature-supplement.md)

- **Final N4 structural/CRT continuation (N4.36–N4.41).** Reciprocity gives
  a deterministic projected rank bound; terminal quadratic characters give a
  small-conductor kernel obstruction. For any signed first-level core, a fixed
  modulus m with m²>V (free product) reconstructs at most two residual
  assignments; eventual dominance follows from B8.23. Dual exact methods
  agree through n=3000 on 3378 signed cores; only the trivial D=1 survives
  at every n=8..3000. No full-rank asymptotic or unrestricted Brocard proof
  is claimed. A referee checked N4.38. Lean checks the inequality in N4.41.
  [Mathematics and computation](../branches/N4-structural-character-crt.md) ·
  [Final research record](../docs/research-N4-final-2026-12-10.md)

- **Hierarchical character lifting (N4.31–N4.35).** Signed characters of orders
  2, 4, 8, ... and dyadic log constraints lift through binary systems, leaving
  free blocks only when their exponents are divisible by the next power of two.
  Two exact paths agree through 2000: 113 nonempty signed assignments pass the
  odd-prime power-of-two characters, only 4, 5, 7 pass the full dyadic test.
  The combined lift never retains more than two simultaneous cores in this
  finite range. Projected rank asymptotics remain unproved; written proofs
  await independent review. [Proofs and checks](../branches/N4-character-lifting.md)

- **Sign-preserving character/dyadic certificates (N4.25–N4.29).**
  Quadratic-character projection separates independently free even blocks,
  then exact modular half-products or discrete logs test each signed target.
  The two methods agree for every index 4–1200; signed size endpoints remove
  the false survivor at 6, leaving only 4, 5, 7. The projected rank observation
  is finite and the written algorithm proofs await independent review.
  [Proofs and reproducible evidence](../branches/N4-character-dyadic-certificates.md)

- **Dyadic gap certificates (N4.19–N4.24).** Two exact algorithms
  agree on signed 2-adic depth through n=180; every n=9..180 has no
  nonempty odd prime-power block product congruent to ±1 modulo the
  full power of two in n!/4. Size-sensitive residue computations
  through n=70 agree on 1,056 queries; at n=70 they certify primitive
  shift parameters above 127,775,076,387,908 and unrestricted positive
  shift parameters above 262,143. The arithmetic proofs remain
  independently unreviewed; the finite computations are reproducible.
  No global depth bound or new Brocard solution is claimed.
  [Proofs and exact tables](../branches/N4-dyadic-gap-certificates.md)

- **Joint logarithmic shift/gcd law (N4.4, N4.14–N4.16; written, unreviewed).**
  Under uniform positive-representation sampling the natural joint limit is a
  dependent pair of prime-weighted uniform series, with negative mixed covariance
  and positive analytic signed density. Conditioning on any admissible gcd mixture
  bounded by T with log T=o(n) instead gives a fair-sign limit. At every fixed
  polynomial gcd window the normalized gcd and shift are asymptotically independent.
  N4.17 compares 316,712 exact gcd/ratio records and finite rational moments.
  These results do not detect the shift t=1.
  [Proof attempts and checks](../branches/N4-factorial-gcd-joint-law.md)

- **Gcd counts for factorial differences of squares (N4, derived).** The exact
  number of positive representations $n!=m^2-t^2$ with each prescribed gcd is
  determined by the prime support of $n!/g^2$ and a parity condition. An elementary
  prime-band formula holds through $g\le n^2/25$; the constant $1/25$ is optimal
  for that formula. A uniform smooth-number comparison gives a Dickman profile
  on every fixed polynomial gcd window. Independent exact computations cover
  all representations through $n=30$ and more than 25 million count comparisons
  in larger ranges. These unconditional results do not determine whether $t=1$
  occurs. [Proofs and evidence](../branches/N4-factorial-gcd-spectrum.md)


- **Classification of fixed polynomial local tests (R1, derived).** Write
  $F(X)=(X-s)^{r_s}G_s(X)$, $G_s(s)\ne0$, at $s=1,-1$.
  For a nonzero integer polynomial, every candidate satisfying
  $n!\mid m^2-1$ eventually makes $F(m)$ a square in every
  $\mathbb Z_p$, $p\le n$, exactly when both orders are even and
  both leading values are positive integer squares. The proof gives
  effective cutoffs and a constructive converse. Primitive affine
  probes have exact cutoffs; the one for $4m+5$ is 9.
  Two independent implementations agree on 16,807 polynomials and
  47 affine probes. The results use no abc and do not classify Brown pairs.
  [Proofs, finite ranges and review](../branches/R-polynomial-local-blindness.md)

- **R1 continuation (written proofs pending independent review; finite scans computed).**
  The later work gives sharp thresholds for varying probes, exact small-prime
  parts of shifted gaps, squareclass rank lower bounds, character-incidence
  tests and cofactor-averaged sparse graphs. For exact cofactor 1, all
  1,789 potential sharing graphs at indices 12 through 1,800 are forests;
  all 541,918 shifted probes in that range have auxiliary nonsquare
  certificates. These are structural conditional results, not a new
  exclusion range. The fixed-cofactor asymptotic and a global rank-defect
  obstruction remain open. No new Lean theorem is claimed verified.
  [Final synthesis, evidence statuses and reproduction](../docs/research-R1-final-2026-12-09.md)


- **Factorial-root lifetimes (R3).** With the exact target-size window, every
  nonsolution candidate dies within four factorial steps through target 137.
  The first failure is **target 138**: its anchor is 80 and an explicit candidate
  survives through 84 before failing at 85. Two independent methods agree on
  8,629,394 candidate-target pairs through 134; two further exact algorithms
  check the boundary through 138. Lean checks the explicit counterexample.
  This refutes a uniform four-step extrapolation; it is not a further Brocard
  solution. The complete lift recurrence includes a separate formula at step
  eight. [Proofs, evidence and verification scope](../branches/R-factorial-root-transport.md)


## Shifts and factorial gaps

- **Common divisors and radicals of factorial gaps (J8.1–2 formalized; J8.3–6 independently AI-reviewed; continuations provisional).**
  For each fixed $k\ge2$, the limiting pairs
  $\gamma=\log\gcd(n!,m^k)/\log(n!)$ and
  $\delta=\log|m^k-n!|/\log(n!)$, with $m^k/n!\to1$, are exactly
  $0\le\gamma\le1$, $1-1/k+\gamma/k\le\delta\le1$ under ordinary abc.
  Every point in this region is attained on both sides unconditionally, with
  exact constructed gcds. For $0<\rho\le1$, the least gap under
  $\operatorname{rad}(D)\le D^\rho$ has exponent $(k-1)/(k-1+\rho)$ under abc;
  its matching upper bound is unconditional. For squares and $\rho=1/2$, this
  is $2/3$. Two independent integer methods agree on 15,100 signed constructed
  gaps. [Statements, proofs and evidence](../branches/J-gcd-gap-frontier.md)
  · [Verification scope](../docs/research/gcd-gap-verification.md)
  · [Continuation: exact counts, gcd moment transition and Dickman law](../branches/J-gcd-gap-counting.md) (written proofs awaiting review; finite checks complete).
  · [Smooth-part mass and radical projections](../branches/J-gcd-gap-smooth-mass.md)
  · [Rough-squarefree gaps and joint spectrum](../branches/J-gcd-gap-rough-squarefree.md)
  · [Final closeout and replay audit](../docs/research/gcd-gap-final-2026-12-10.md). J8.25 explicitly requires
  an additional bounded-degree Vojta counting hypothesis; the other
  hypotheses and review statuses are distinguished in the closeout.

- **Arbitrary integer shifts in $n!+p=m^k$.** Under ordinary abc each fixed positive $p$
  has finitely many solutions across all $k\ge2$. The least positive composite shift
  has size $(n!)^{1/2+o(1)}$, while the least positive powerful shift has size
  $(n!)^{1+o(1)}$. For all sufficiently large $n$, every exponent $k\ge10$ forces
  a prime greater than $1.001n$ in the shift. [Statements and proofs](../branches/J-integer-shifts.md)

- **Coupled squares and higher powers.** For every $n$, infinitely many coprime positive $a,b$
  with $n!\mid b$ make both $a^2-6b^2$ and $a^2+6b^2$ squares. Under ordinary abc
  their heights eventually exceed every fixed power of $n!$. Requiring $a^2+6b^2=d^k$
  for any $k\ge3$ gives finitely many solutions in total across all such exponents.
  The proof also handles the varying coefficient $6n!$ under its stated primitivity condition.
  [The systems, hypotheses and proofs](../branches/E-factorial-binary-forms.md)

- **Explicit abc criterion for the three Brown pairs.** A valid abc constant
  at exponent $3/2$ of at most $10^{163347}$ suffices for the exact classification.
  The proof combines the finite search through $100000$ with a bound on the product of
  primes up to $n$. A comparison over 30 consecutive indices controls the whole tail.
  Ordinary abc supplies a constant whose numerical size is unknown.
  [Argument, hypotheses and certificates](../branches/E-geometry.md#explicit-constants-after-the-verified-search)

## Searches and spacing

- **An independent window above the reported search.** [P2.3](../ai/P2.3.md)
  excludes $10^{15}+1$ through $10^{15}+10^8$ by two methods.
  The [Wilson run law](../branches/B-wilson-run-law.md) gives an asymptotic
  statement about randomly sampled primes. It plays no role in the certificate.
  [B3.40–47](research/2026-12-12-complementary.md) cover overlapping word
  counts, moments of the longest run and independent squareclasses on
  every sufficiently late block of length proportional to the square root
  of its starting index. [B3.49–51](research/2026-12-12-wilson-spacing.md)
  give $c<\sqrt{40/17}$ for all starts sufficiently large.
  [B3.52–54](research/2026-12-12-wilson-jumps.md) treat sparse subsets.
- **Consecutive indices are classified.** [C5.85–86](research/2026-12-12-adjacent-determinants.md)
  use two determinants and the published prefix P2.1. Only $4,5$ are
  adjacent. More generally, [C5.87–90](research/2026-12-12-multiplier-determinants.md)
  require the product of two distinct positive square-producing multipliers
  of $n!$ to exceed $n+1$ for $n\ge10^9$.
  [C5.103–109](research/2026-12-12-auxiliary-heights.md) strengthen the
  denominator estimate for roots modulo units and treat multipliers
  $1+2^j c^k$ for a fixed odd base, as well as shifts of products of
  powers of three small primes.
- **Pairs at distance three.** [C5.51](../branches/C-multiplier-regulator.md)
  covers the cases where any of five consecutive numbers is square.
  In general a large pair would force a [zeta zero close to one](research/2026-12-12-cubic-exception.md).
  The unconditional [polynomial unit classification](../branches/R-polynomial-unit-criterion.md)
  explains why the proof for distances two and four fails for higher even lengths.
- **Conditional spacing.** [C5.65 and C5.70](research/2026-12-12-complementary.md)
  classify pairs through distances 43 and 89 under different GRH hypotheses.
  [C5.91–96](research/2026-12-12-zero-counts.md) give unconditional
  restrictions on the distribution of zeros at a hypothetical short pair
  and conditional exclusions under local growth hypotheses.
  [C5.97–98](research/2026-12-12-zeta-products.md) compare products of zeta
  functions. Under Dirichlet GRH, [C5.99–101](research/2026-12-12-prime-bias.md)
  concentrate the required excess of prime ideals in one quintic field.
  C5.102 gives a separate growth criterion with no GRH input.

- **Exact solution pairs through 100,000 (P4, checked in Lean).** For every
  natural $n\le100000$, the only pairs satisfying $n!+1=m^2$ are $(4,5)$,
  $(5,11)$ and $(7,71)$. Lean verifies modular certificates for this bounded
  classification. [Proof and certificate design](../branches/P-problem.md#p4-proof)

- **How far a modular search must look (B3).** Through $n=100000$, the
  least uniform width that finds a prime witness for every nonsolution is
  **215**, attained only at $n=99888$. The first nonsolution missed by width
  256 is **462915**. Its first witness is the prime **463181**, at offset 266.
  Two independent computations agree on the first witness at every index in
  the stated ranges. For growing $X$, a proportion tending to one of all
  indices $n$ in $[X,2X)$ are nonsolutions whose factorial plus one is
  congruent to 1 modulo every positive modulus through $n+H$, whenever
  $H=o(\log X)$. [Finite witnesses](../branches/B-modular.md#b33) · [Density bound](../branches/B-modular.md#b36) · [First width-256 failure](../branches/B-modular.md#b37)

- **Solution pairs at gaps two and four (C5.6, derived).** The only two indices
  at distance two for which both factorials plus one are squares are **5 and 7**.
  No two solution indices differ by four. For a starting index at least one billion,
  a 2-adic estimate gives a contradiction. Berndt and Galway’s published search
  covers the smaller indices (P2.1). Independent AI review covered both parts of
  the argument. Lean checks the congruences of the two roots and the numerical
  inequality used at the cutoff. [Classification and proof](../branches/C-analytic.md#c56)

- **Counts in short intervals (C5.4, derived).** For any interval of length
  $H\ge N^{31/34}$ inside $[N,2N)$, the proportion of indices where $n!+1$
  is a square is $O((\log N)^{-1/3})$, uniformly in the interval. The proof
  uses Bui, Pratt and Zaharescu’s bound for three solutions at prescribed
  offsets and a finite counting lemma checked in Lean (C5.5).
  [Estimate and proof](../branches/C-analytic.md#c54)

## Pell indices and odd powers

- **Pell indices (A6.23–A6.36).** An unreviewed argument would restrict
  integer-coordinate Pell indices to divisors of six. Two valuation scans exclude
  indices divisible by three for $n\le10^8$ under the A6.26 criterion. A second
  written argument gives $k\le2$ for $\log n\ge7440$. The gap between the finite
  search and the large-index bound remains unresolved. The analytic arguments
  await independent proof review.
  Lean verifies the scalar inequalities A6.29, A6.33 and A6.36.

- **Normalized cubic tail.** A8.61 gives a reviewed written bound of log n ≥ 13500
  (in particular, n ≥ 2^20000) for excluding n!/4 = u³(u³±1), u ≥ 2.
  It averages the third-derivative estimates over all nonzero separations in
  Vaughan's identity. A8.62 checks its final scalar inequality in Lean. The
  earlier two-band argument A8.54 has also received independent AI review.
  A7.7–A8.49 give a separate qualitative result for exponents k≥3.

- **Cubic local obstructions.** Lifting the forced divisor gives a complete
  test for each individual n≥4. Moduli D² or D³ eliminate the nine A8.56
  candidates (A8.57–A8.59). At n=p−2 and p−3 the cubic Wilson congruence
  excludes both indices for a set of primes of density 5/9 (A8.60).
  The interval between the finite searches and the analytic bound remains open.

- **Doubled case.** Write N=n!/4=AW², with A the product of the full prime-power
  blocks of odd exponent. A solution N=t²(t²−1) must have z=W/t with
  W²=Az⁴+z². For all sufficiently large n, the residue of W² modulo an
  initial product of odd-exponent blocks recovers the only possible z². The
  largest prime needed is at most n^ε eventually for every fixed ε>0.
  The analytic argument passed a separate AI review. Two computations and
  a certificate modulo 457 leave only n=7 through 10,000. Eventual
  exclusion by this method remains open.
  [Proof and finite comparison](../branches/B-modular.md#b828-recovering-the-omitted-cofactor-from-small-primes-derived)

- **Connections to other fields (T).** The largest pair of consecutive smooth integers
  gives a precise bound that would imply finiteness, and Lehmer’s table recovers
  the exclusion for $23\le n\le42$. Writing $n!=du^3$ gives a prescribed point on
  a Mordell curve and a rational cube-sum condition. The group-order analogue
  $|\mathrm{GL} _ 2(\mathbb F_q)|+1$ is square exactly at $q=3$.
  [Proofs, worked examples and open questions](../branches/T-cross-field-connections.md)
  · [Takeda’s classification for polynomial factorials](../branches/F-models.md#f41-takedas-polynomial-analogue)

- **Absolute odd-exponent restriction (written proof, heuristic):** explicit Ramaré–Rumely
  and Brun–Titchmarsh estimates give contradictions for all odd primes q≥5 and n≥10^6;
  the replayed dual A8.36 scan covers smaller n. Thus only q=3 can remain for normalized
  odd-prime-power neighbors, if the written argument is accepted (A8.37–A8.45).
  Published theorem statements were inspected. The conditional final contradiction
  (A8.44) is checked in Lean; the analytic assembly that supplies its hypotheses is not,
  and no independent review is recorded.

- **Uniform odd-exponent bound (checked in Lean):** for a normalized
  odd-prime-power neighbor and L=ceil(log₂ n)≥4, (q−1)(L−3)≤L(L+1)+2, in particular
  q≤2L for n>128 (A8.31–A8.35). Elementary cyclotomic and dyadic bounds, no prime-
  distribution assumption. Dual scans through n=10^6 cover all odd prime q, leaving
  nine cubic pairs with empty residual checks (A8.36). No unrestricted conclusion.

- **Large odd prime exponents (computed filter):** through n = 10^7, two integer-only
  methods agree on 101,335 valuation candidates with q > 2ceil(log₂ n); tests at
  7, 11, 13, 17 leave none. The implication uses A8.24–A8.25, which are checked in Lean.

- **Cubic normalized neighbors (computed filter):** through n = 10^8, two exact
  C++ valuation scans agree on all three candidate lists, leaving 225 cube-capacity
  survivors (maximum 882902), 17 linear-capacity survivors, and nine joint indices,
  all below 350. Both exact residual checks are empty (A8.56). The finite exclusion
  uses the q = 3 case of Lean-checked A8.29–A8.30; the unrestricted conjecture remains open.

## Classification and conditional bounds

- **Open:** the exact classification, with or without the project's hypotheses, and
  unconditional finiteness. Conditional on E1.43 (announced, no published proof, assumed
  here), the remaining range lies inside $10^6<n<2^{2^{90}-88}$ using the project's U3.9 prime witnesses. The published Berndt–Galway search raises the lower endpoint to $10^9$. P4 is formalized through 100000, and the R3.55 common-modulus certificate independently covers 100001–110142. [U3.9 prime witnesses](../branches/U-correlated-prime-witnesses.md) · [R3.55 certificate](../docs/research/R3-final-closeout.md).
- **Squares just below the root (A10.23–A10.39).** Suppose n!+1=m² with n≥32 and m=w²+s
  with 2≤s<n, so that a square lies at distance at least 2 and less than n below m. Then
  s=p+1 for a prime p dividing w. A complete test decides
  whether this is possible modulo every number whose prime factors are at most n (A10.26,
  A10.33, derived). Such a p would make 3p−2, 5p−8, 7p−18, 9p−32 and 11p−50 prime (A10.34,
  derived); an unrefereed extension adds 4p−1 and 8p−9 (A10.39, heuristic). If m=w²+t²−1
  with t≥2, then n<2t+3 (A10.35, derived). Five auxiliary statements are checked in Lean.
  Through n=100000 two computations find 4326 candidate pairs (n,p); the older prime test
  A10.1 already excludes every one, so the new tests exclude nothing further there. The
  unconditional close-window exclusion remains open; A10.43–A10.48 above
  close it under the separate Dirichlet GRH hypothesis.
  [Local classification](../branches/A-exceptional-prime-lifting.md)
  · [Companion test, norm primes and distance bound](../branches/A-exceptional-prime-coupling.md)

- **Other Lean results:** for n ≥ 32 a square below
  the root m cannot be closer than n/2 + 1 unless at distance 0 or 1 (A10.16); two
  exclusion criteria from primes near 2n (B7.2; that each applies infinitely often is
  Dirichlet's theorem, not part of the Lean statement); lemmas about the factors, the Pell
  equation and character matrices. Some conclusions are conditional on published prime
  bounds (A8.8).
- **Assuming abc (E1.1–E1.5):** only finitely many indices solve Brocard’s equation.
  More generally, for each η > 0 and all sufficiently large n, every positive integer m
  and every k ≥ 2 satisfy |mᵏ − n!| ≥ (n!)^(1 − 1/k − η). Consequently, the closest
  perfect power on each side of n! is eventually the adjacent square. All five are
  checked in Lean, with abc as an explicit hypothesis. The proofs give no numerical
  cutoff. [Proofs and verification](../branches/E-geometry.md)
- **Sums and differences of equal powers (E1.6–E1.8).** Assuming abc, every
  positive-base representation n! = xᵏ ± yᵏ with k ≥ 5 requires
  n < max(363058741, 125 log K), where K is the abc constant at ε = 1/999.
  Unconditionally, the only even-power sum with k ≥ 4 is 2! = 1ᵏ + 1ᵏ.
  At large n the conditional classification therefore leaves cubic sums, cubic
  differences and quartic differences. [Proofs](../branches/E-geometry.md#e16-conditional-exponent-cap-for-sums-and-differences-of-powers)
- **Common divisor for cubes (E1.9–E1.10).** Let G³ be the largest cube
  dividing n!. If n ≥ 7,000,000 and n! = x³ ± y³ for positive integers x,y,
  then gcd(x,y) < G exp(−n/10), unconditionally. The proof uses the primes
  congruent to 2 modulo 3 that must divide the sum or difference of the
  reduced bases. Under abc, E1.9 also bounds the upper limit of
  $\log(G/\gcd(x,y))/n$ by $1-(\log 3)/3$ along any unbounded sequence of
  such representations. E1.6–E1.10 passed two independent AI proof reviews (ChatGPT and
  Claude) and have no Lean declarations. [Proof and explicit constants](../branches/E-geometry.md#e19-the-common-divisor-in-cubic-representations)
## Other models and evidence limits

- **Probability:** two explicit models give the chance at n of roughly 1/(2√n!) or
  2^π(n)/√n! (branch I). These are model outputs (the analysis behind them is unreviewed),
  not facts about any particular n.
- **Generalized, n! + A = m^k (branch J):** a prime shift p forces n < 2p (formalized).
  For k ≥ 3 and |m| ≥ 2 an argument in the repository gives 2|m^k − n!| > n; it uses
  published estimates that have not been read here, so it is not established.
- **Gamma and logarithms (branch K):** formalized: for n ≥ 1 no shift makes n!, (n+1)!,
  (n+2)! all powers of one base b ≥ 2, and the exact precision a logarithmic test would
  need.
- **Distances to powers (branch M):** formalized: if one positive shift takes two
  factorials to different powers of one base, bounds in the base's largest prime limit the
  indices, with the complete list for base 2; and 7! is exactly 127 from the nearest cube.
  A written argument here, not yet reviewed, says no later factorial does better per unit
  of n.
- **Side problems (branch N):** formalized: |7! − m⁴| ≥ 944; a shift p that makes two
  neighbouring factorials in a k-th power ratio into k-th powers satisfies (n−1)! < p²,
  and the smallest such shifts are −10044 and 11664. The bounds for even powers near n! at
  all n are unreviewed written proofs.
- **Shift 1 (branch R):** formalized: a product of four consecutive integers plus 1 is a
  square (the three known solutions have this form); if every prime exponent of n! is
  matched exactly, the leftover factor is 1 or at least the next prime after n. For n ≥ 9
  local tests at primes up to n cannot distinguish the four-factor family
  (R1.9, derived; generalized by R1.13–R1.16).
- **Elsewhere (branch S):** another repository states in Lean that a 27-state Turing
  machine halts exactly if there is a further solution (read, not built here).
- **Other branches:** a refuted approach (D3.3), other models (F) and a list of
  blocked approaches (G). A search up to n = 10¹⁵ is reported
  elsewhere and was not repeated here (P2).
- **Variants:** for fixed non-square offsets, products of 6 or 8 consecutive integers and
  related equations, several complete answers are proved or found by computation
  (branch H).
- **Earlier computations, now heuristic:** for n ≥ 383 no solution has a square w² with
  m − w² from 2 to 10⁸, or w² − m in that range and not of the form u² ± 1 (A10.17);
  neighbors near perfect powers up to n = 2^256 (A8.18). For these and other claims,
  scripts of the computation were removed on 2026-12-07, so two methods no longer stand in
  the repository; each becomes `computed` again when two methods reproduce it.
- **Claimed but not verified:** large solutions have Pell index 1 or 2 (A6.14);
  perfect-power restrictions on the neighbors (A8.10, A8.17). These rest on unread
  published theorems.
- **Not verified:** apart from the pages listed as read in `docs/reference/literature.md`,
  every literature result is a lead whose source has not been read here.
