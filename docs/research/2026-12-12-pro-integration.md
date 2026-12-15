# What the ten PRO investigations establish

**The Brocard–Ramanujan problem is open.** The three known positive
solutions of $n!+1=m^2$ are $(4,5),(5,11),(7,71)$. The ten reports
and the comparisons here give restrictions on a possible fourth
index. They do not prove unconditional finiteness or classification.

The most direct remaining target concerns **one quadratic relation
at one index**. The prime tests in PRO-01 ask for full rank. Combining
them with PRO-05 shows why it suffices to reject one particular
nonidentity word. This works without the former size hypothesis.
Identifying or rejecting that word cheaply at an arbitrary large
index remains open.

[Source comparison, corrections and replay](2026-12-12-pro-sources.md) ·
[Claim index](../../INDEX.md) · [Proof tree](../brocard-proof-tree.md) ·
[Earlier investigations, PRO-11 to PRO-13](2026-12-12-complementary.md)

## Consequences for one solution

Let $F=n!=Ds^2$, with $D$ positive and squarefree. At a Brown index
$n\ge4$, write $a=(m-1)/2$, $b=(m+1)/2$. The equation is exactly
$a(a+1)=F/4$. The neighbors are coprime. Each prime power of $F/4$
must go intact to one neighbor. Three consequences illustrate what
can be tested before constructing the neighbors.

1. **One distinguished squareclass.** For $n\ge8$, write $\delta_D$
   for the unique nonempty relation among the ramified prime ideals
   in the real quadratic field, with a totally positive generator.
   It must pass the augmented quadratic tests. The proof uses
   $4Y^2\le6^{-n/4}F$ for the product $Y$ of full factorial blocks
   at primes congruent to $\pm1\bmod8$. This rules out the trivial
   lift by size. [B6.31–32](../../branches/B-placement-comparison.md)
   give the exact relation and the treatment of two. At 736 the odd
   tests leave a word, and at 727 even the extra dyadic test does.
   Those survivors explain why the implication cannot be reversed.
2. **Four exponents, with two bounded cases.** Let $\eta>1$ generate
   the totally positive units in the maximal order of $\mathbb Q(\sqrt D)$.
   If $m+\sqrt F=\eta^h$ then $h\in\lbrace1,2,3,6\rbrace$. An even $h$ is
   equivalent to $b$ being square. For $h=6$ one needs $\log n<550$,
   and for $3\mid h$ one needs $\log n<6000$, with natural logarithms.
   These are finite ranges with no practical exhaustive search here.
   The remaining $h=1,2$ require exact coefficient equalities.
   [A6.116–119](../../branches/A-signed-exponents.md)
3. **Thousands of required prime divisors.** Count distinct primes in
   the even and odd members of $\lbrace a,b\rbrace$, in that order. The table
   gives separate simultaneous lower bounds for every further solution.
   The first row uses the previously Lean-verified prefix. The second
   uses the [published search](https://doi.org/10.1023/A:1009873805276)
   through $10^9$ (P2.1). The larger reported search is unnecessary.

| Prefix used | 2 and 3 on the same side | 2 and 3 on opposite sides |
|---|---:|---:|
| P4 through 100,000 | $(66,187)$ | $(104,117)$ |
| P2.1 through one billion | $(3630,11133)$ | $(5948,6772)$ |

The proof of [B8.55–56](../../branches/B-neighbor-support.md) bounds
the largest possible product using a given number of allowed primes.
The [two arithmetic checks](2026-12-12-support-budget.md) agree at
each of 32 threshold crossings. Large support alone leaves the gap
$b-a=1$ undecided.

## How to read the evidence

This is a local integration of **twenty manuscript versions, ten
conversation exports and eight pull requests** on 12 December 2026.
The exports contributed provenance, abandoned claims and corrections.
They stay out of Git. The source record links the PRs and maps the
versions by content. The scripts and reports preserve the exact scope
of each check. For instance, the finite test of the odd-prime kernel
through 32,768 and the certificate for $n=2^{128}$ together give no
coverage of the integers between those endpoints.

The ten primary manuscripts had separate fresh AI reviews. The
integration adds 261 registry entries across 15 branches of the
claim tree. Of these, 214 are reviewed written deductions, 37 are
cross-checked finite computations, one is an open conjecture (V5.59)
and nine are provisional (R3.79 and R3.82–89). The final synthesis
has no separate referee pass. No human review is recorded.
No Lean compilation or axiom audit was run for this intake. The earlier Lean results are unchanged. Where the
original article and a later note differ, use the specific scope in
the [claim record](../../INDEX.md) and the comparisons below. The
stronger estimates here do not rely on the December announcement.
The one conditional upper bound on the broad height exponent below
uses ordinary integer abc explicitly.

## Guide to the ten reports

### [PRO-01](2026-12-12-pro-01-quadratic-rank.md) · Can small primes detect every nontrivial squareclass?

The cutoff is the issue. Put $D=\operatorname{sf}(n!)$, and let $W_1$ be
the space of products of ramified rational primes passing the ramified
quadratic tests. The eligible odd primes in the second test satisfy
$(2/p)=(-D/p)=1$ and do not divide $D$. With no size bound on the test
prime, only $n=2,10$ have an invisible nonidentity word. At a hypothetical
new solution, one specific nonidentity word $\delta_D$ must survive
**all** the tests through $n$, including a new row at two. There is still
no guarantee of a rejecting prime in that range.

| Manuscript | Project assessment |
|---|---|
| L1, L3–5 | [A6.84](../../ai/A6.84.md) and [B5.12–20](../../branches/B-order-ranks.md) explain the unique ramified-ideal relation and the necessary order conditions. L3's eventual size condition is also covered by [A7.9](../../ai/A7.9.md). The [comparison with PRO-05](2026-12-12-placement-comparison.md) removes it entirely. |
| L2, L6 | [B5.50–51](../../branches/B-pro-rank.md) identify the exact unrestricted span. The effective bound $C(8D)^5$ has an unspecified absolute constant. Even [B5.66](../../ai/B5.66.md) under Dirichlet GRH is too large to guarantee a test at $p\le n$. |
| L7–9 | [B5.52–55](../../branches/B-pro-rank.md) give the row at two, the size refinement, and the limits of lifting one odd prime or one isolated local equation. |
| L10 and experiments | [B5.56–59](../../branches/B-pro-rank.md) distinguish 736, the last odd-test survivor, from 727, the last after the dyadic row. For $737\le n\le32768$ every nonidentity word fails at least one ninth of the tests, with equality at 876, 926 and 1543. The bounded Pell search is separate. |

[Following the lifts together](2026-12-12-compressed-conics.md) gives
[B5.60–65](../../branches/B-compressed-conics.md). One rational norm
equation per independent word at a level suffices. Eliminating the
unknown exponent gives an exact relation between the depth at two
and the largest odd-prime order score. Of $4\le n\le736$ only
$4,5,7,11$ meet this equality. Eleven is a useful false positive here
and in PRO-03. None of these computations identifies $\delta_D$ at
736 merely from a failed dyadic test.

### [PRO-02](2026-12-12-pro-02-fundamental-unit.md) · Which fundamental units can have the factorial coefficient?

Write $F=n!=Ds^2$ and let $\eta>1$ generate the totally positive
units of the maximal order. At a solution write $m+\sqrt F=\eta^h$.
The formulas for $h=1,2$ give exact tests once the generator is known.
A property of a typical field or a typical index does not settle them.

| Manuscript | Project assessment |
|---|---|
| L1, L14–16 | [B3.62–66](../../branches/B-wilson-quartics.md) and PRO-04 classify Wilson offsets for the upper-square case. The $3/16$ joint density is for three **different** indices at one prime. |
| L2–8 | [A6.99–101, A6.104, A6.106–107](../../branches/A-pro-coefficients.md) give the coefficient equivalences, dyadic return, odd-block estimates, constructed primitive units and the scope of the finite checks. The eventual small-exponent restriction already follows from [A6.94](../../ai/A6.94.md). |
| L9, L17–19 | [A9.38–41](../../branches/A-eligibility.md) give the filtered capacity, the exact prime-power count, dyadic frequency and replay. Odd-prime frequency $1/4$ measures one prime across many indices. |
| L10–13 | [A6.102–105](../../branches/A-pro-coefficients.md) classify the small periods and show why prescribing the local signs without fixing the field and the height cannot suffice. |

[Period and support](2026-12-12-period-and-support.md) turns the
small-period argument into [A6.108–109](../../branches/A-period-bounds.md).
For a new solution with $h=1,2$ the periods of $\sqrt D$ must be at
least 28, 14 using the Lean-checked initial range or 52, 26 using the
published search. The [eligibility frequency](2026-12-12-eligibility-intervals.md)
converges uniformly to $1/4$ over all intervals of length $H$ and odd
primes through $P(H)$ exactly when $P(H)=o(H)$. The proof determines
both extremes on the scale $p\asymp H$ and compares averages of
capacity with actual parity data. It does not show that the
capacity is too small at every large index.

[The signed exponent proofs](2026-12-12-signed-exponents.md)
in [A6.110–119](../../branches/A-signed-exponents.md) restrict
$h$ to the divisors of six at every Brown index. The two
[signed cubic tests](2026-12-12-mirror-capacity.md) require
opposite signs at the even checkpoints of A8.80. Both signs
were checked on the remaining list. The original C++ screen
through $10^8$ was reused.

### [PRO-03](2026-12-12-pro-03-binomial-pell.md) · What changes along the binomial Pell hierarchy?

Let $k=\lfloor n/2\rfloor$, $C=F/(k!)^2$. The orders with radicands
$F/(j!)^2$ for $1\le j\le k$ live in the same quadratic field.
Returning to scalars at the smallest order gives the decisive
coefficient. Unchanged generators at all steps do not suffice.

| Manuscript | Project assessment |
|---|---|
| L2, L4–6 | [V1.16–17, V1.19, V1.25](../../branches/V-binomial-returns.md) distinguish divisibility from equality. Among $4\le n\le60$ the unchanged chains occur exactly at $4,5,7,11$. At eleven the second coordinate is 39 times the target. [V1.9](../../ai/V1.9.md) already gives the carry formula. |
| L1, L3, L8–9a | V1.18, V1.21–22, V1.26 show that modified inputs can retain all the requested coordinates. The fixed-field construction needs the coprime seed of [A6.64](../../ai/A6.64.md). Both constructions lose the exact support and height. |
| L7, L10 | V1.20, V1.23 and V1.27 separate an exact local depth from the global support test. At $(16,3)$ the depth passes and support rejects. At $(26,5)$ the depth rejects and the original support test is inconclusive. |
| L11 | V1.24 makes explicit an implication of [V1.8](../../ai/V1.8.md), including integral factorial rows past $k$. It supplies no cutoff. |

[Order removals](../../branches/V-order-removals.md) give the exact
divisor threshold for a square root and put the number of required
prime deletions at least at $\sqrt n\exp(-C_0(\log n)^{3/4})$ eventually.
Even arbitrarily long nested chains can share the **same embedded
generator** and all the prescribed internal precision while only the
largest multiplier produces a square. See the [proof](2026-12-12-period-and-support.md).

[Controlled pairs](2026-12-12-controlled-pairs.md) combine PRO-03 with
the restricted capacity of PRO-04. All four undecided cases in the
834-pair test through 500 now have a certificate. This is an implication
at a hypothetical solution. The actual nontrivial indices at 16 and
26 remain. If the exponent at the original order is $a$, a relative
index $r$ gives exponent $ar$ in the larger order. Excluding the prime
factors allowed in $r$ suffices regardless of $a$. The stated depth in
L7 uses $a=1$, or more generally $p\nmid a$. See
[V1.33–43](../../branches/V-controlled-pairs.md) for the exact
index law, the stronger $4q^a-2\le n$ bound when $q^a$ divides
the integer-coordinate exponent, and the exceptional fibers at four.

### [PRO-04](2026-12-12-pro-04-square-neighbor.md) · Can the square upper neighbor be eliminated?

Writing $(m+1)/2=t^2$ gives $F=4t^2(t^2-1)$. The known example
has $(n,t)=(7,6)$. Here a capacity $C$ is the product of every
locally admissible central prime block in one parity case.
A large enough capacity alone does not give a solution.

| Manuscript | Project assessment |
|---|---|
| L1, L3–5, L9 | [B8.40–41, B8.45–47](../../branches/B-upper-omission.md) keep both outer labels, split the finite check from the tail, and require at least 25 distinct central primes beyond seven, 44 if $t$ is odd, 69 if also prime to three. Only seven works in $4\le n\le10\thinspace000$. |
| L6–8, L10–11 | B8.42–44 and [A9.38](../../ai/A9.38.md) reduce each mode to one endpoint. Write $F=4AC^2$. The omitted integer $d=C/t$ must be the greatest integer with $Ad^4<C^2$. It must be odd and unitary in $C$. |
| L2, L12–14 | [B3.62–66](../../branches/B-wilson-quartics.md) compare the first offsets with PRO-02. At offset two no fixed congruence table suffices. The two-index and three-index density tables agree on their shared events. |

[Omission and precision](2026-12-12-omission.md) shows that the
nonnegative defect $t^2-Ad^2-1$ is forced to vanish by testing all
central blocks once, or the largest half of the odd blocks twice
with weak precision at two for even $t$. [B8.48–54](../../branches/B-omission-precision.md)
give exact bounds and false positives on modified inputs.

[Joint Wilson tests](2026-12-12-wilson-joint.md) use the distinct
fields together. For offsets $1,\ldots,H(p)$ with $H(p)\to\infty$
and $H(p)<p-4$, the number of failures goes to infinity in density
over primes in any fixed reduced progression. Each failure concerns
a different candidate index $p-d$. This does not force any particular
index to fail.

[Bounds for both neighbors](2026-12-12-support-budget.md)
improve the support estimate of PRO-08. With P2.1 the respective
lower bounds on distinct prime counts for the even and odd
normalized neighbors are $(3630,11133)$ if two and three occur
on the same side and $(5948,6772)$ otherwise. With P4 alone
they are $(66,187)$ and $(104,117)$. The asymptotic estimates
for $t-1,t+1$ in [B8.55–60](../../branches/B-neighbor-support.md)
have no stated numerical onset.

### [PRO-05](2026-12-12-pro-05-higher-reciprocity.md) · Can higher reciprocity reject a quadratic survivor?

Yes, once the baseline and the choice of lift are specified. The
word “quartic” has several meanings here. A fourth power in a residue
field, a character of an imaginary class group and divisibility in a
real narrow class group answer different questions.

| Manuscript | Project assessment |
|---|---|
| L1–4 | [B6.13–15](../../branches/B-pro-characters.md) prove the exact local interpretation and a rejection at 22. In $4\le n\le50$, 246 placements over 52 pairs become 85 over 46 pairs. |
| L5–8, L13–17 | [B6.16–20](../../branches/B-pro-characters.md) locate the obstruction at forty. The candidate class belongs to $4C\setminus8C$ in the real narrow class group. Characters of order dividing four cannot detect it. |
| L9–12 | B6.21–22 separate existence of a defining system from its prescribed choices. [B6.30](../../ai/B6.30.md) tests the alternating products with ramification restrictions. |

In [B6.23–29](../../branches/B-quartic-placements.md) the imaginary
character formulation explains the extra column at two in PRO-01.
Of twenty nontrivial quadratic classes at $8\le n\le736$, eleven
survive the odd lift and eight survive the correction at two.
[Testing fourth powers and the character together](2026-12-12-placement-comparison.md)
leaves no ordered placement in that range. At 19 the character passes
and fourth powers fail. At 48 the reverse happens. The local fourth
powers form a quadratic map on the placement space, affine on fibers of
the upper squareclass. On modified inputs even the prescribed lift can
leave a genuinely nonlinear obstruction.

### [PRO-06](2026-12-12-pro-06-automorphic.md) · Can a factorial force incompatible local representations?

At eight, yes. The two possible local parameters at each of 23
and 37 force traces $0,6$ respectively. The product
$(T_{23}+8)(T_{37}+10)(T_{37}-2)$ vanishes in the integral image
of the new Hecke algebra at level 210. The required traces give 512.
The example is finite and uses the exact level.

| Manuscript | Project assessment |
|---|---|
| L1–4, L6 | [E3.37–40 and E3.42](../../branches/E-residual-ramification.md) build on E3.2 and E7.2–3. The best odd residual prime retains an asymptotic fraction $(\log3)/2+\pi/(6\sqrt3)$ of the logarithmic conductor. Level lowering at five gives modularity at the stated level. |
| L5, L7–8 | E3.41, E3.43–45 and E3.49 separate the optimal quadratic twists of the companion, abelian base change and coupled inertia. Forcing many residual conductors down together can cost almost the entire prime product in normalized discriminant. There is no contradiction in that cost. |
| L9–10 | E3.46–48, E3.50–51 distinguish the sign of a good trace from its square and document the five forms, the local data, and the control $A=416$ at the wrong level. |

[The marked Mordell point](2026-12-12-marked-division.md) links the two
curves. Write $F+1=dr^2$ with $d$ squarefree. The point $(d,d^2r)$
on $y^2=x^3+d^3F$ belongs to a rational basis. Its four halves
give exactly the four three-torsion lines of the other curve.
Even adjoining **all** marked divisions over the torsion field
leaves the central sign undetermined. [E7.15–26](../../branches/E-marked-division.md)
give the reviewed versions, independent of the older E7 proposals.

At nine a nonzero strict class really comes from a rational generator
$(9,603)$ of the untwisted curve. Its multiples never have a 3-adic
unit as first coordinate. Discarding the marked coordinate loses
essential information even after a rationality test.

The same exceptional cubic controls [the imaginary quotients](2026-12-12-mirror-quotients.md)
and an index-three loss in the division fields. For $9\le n\le50$
there are 18 ordinary imaginary class numbers divisible by three.
After removing the small-prime classes seven remain. The
[strict local unit test](2026-12-12-strict-mirror.md) rejects
all seven at powers of three. At 17, 26 and 43 the order-three
characters instead witness genuine real class group torsion.
See [A6.120–127](../../branches/A-imaginary-quotient.md).

### [PRO-07](2026-12-12-pro-07-factoradic.md) · How long can a factorial root keep its digits at zero?

A trajectory can keep lifting indefinitely while changing its digits.
A false solution has to keep the **same integer** after the first
level $h$ with $h!>\lfloor\sqrt{n!+1}\rfloor$. This is a much stronger
condition. [R3.67–78](../../branches/R-factorial-root-carries.md) give
the reviewed conclusions and the finite ranges.

| Manuscript | Project assessment |
|---|---|
| L1–7 | R3.67–68. From level $k\ge4$ even carry is equivalent to infinite extendibility. Odd carry dies by the next even level. Each zero digit divides the carry by the next index. |
| L8–11 | R3.69–72. Doubling chains admit arbitrarily long false runs. Factorials rule out a common sign at fixed lag eventually. The one-step exceptions are explicit. The last nontrivial root of the form $2^a\pm1$ below the level factorial is 8191 at level eight. |
| L12–15 | R3.73–75 give the exact target interval for one false root, a shared modulus for the dyadic screen and effective growth of the odd parts of both neighbors. |
| Appendices A–D | R3.76–78. Complete root sets through level 59, bounded trajectories through target 100, minima through level 148 for records through target 250. Thirty intervals exclude every survivor of the dyadic screen from 39 through 316. Target 38 survives. The last appendix gives controls. |

[Comparing the two counts](2026-12-12-zero-runs.md) reconciles this
with R3.33. The older count includes the failure and sometimes starts
one level later. Through target 290, twelve targets reach five zero
digits in the square convention. At 1527, R3.38 gives seven successful
zeros, then a failure. This gives a lower bound there. The representative
fails the stronger dyadic screen.

In this supplement [R3.80–81](../../branches/R-zero-runs.md) are the
two cross-checked computations. Its signed bounds, multiplicity,
support and density arguments remain provisional pending independent
review. In particular a bound on distinct representatives only gives
the proposed bound on pairs with the extra valuation equality.

### [PRO-08](2026-12-12-pro-08-integral-points.md) · Can one fix the geometric object?

Yes, at a cost. On a fixed Fermat curve the ratio point has bounded
degree but unbounded root discriminant along any unbounded sequence
of Brown indices. Keeping the coordinates rational instead gives
different twists. Neither transfer puts the points under the hypotheses
of a fixed-field, fixed-curve finiteness theorem.

| Manuscript | Project assessment |
|---|---|
| L1–2 | [E2.1–2](../../branches/E-diagonal-descent.md) track the power-free residual product and field discriminants. With the adjacent-index result C5.86, the product distinguishes Brown indices in **every** degree (E2.15). |
| L3–6 | E2.3–5 restrict both boundary multiplicities, rank, regular maps and rational substitutions. The one-neighbor estimate is strengthened by B8.55–60. |
| L7–9 | E2.6–8 give the tame conductor, the abstract curve test for degree at least four and a control Jacobian with the required conductor. E2.10–11 record the finite cross-checks, including 2,083 quartic point counts. |
| L10 | E2.9 and [E2.12–14](../../branches/E-height-and-radicals.md) separate a broad height question from its factorial restriction. |

Here $h$ denotes an integer height instead of a unit exponent. For
$h\ge2$ write $D=\operatorname{fr} _ 4(h(h-1))$, reducing all
prime exponents modulo four. In $\log h\le C\log(2D)+O(1)$
the necessary strict inequality **$C>3/2$** improves the polynomial
example's $7/6$. The iteration $h\mapsto(2h-1)^4$ defeats even
a correction $\beta\log\log h$ for $\beta<5/4$ at the endpoint.
Ordinary abc suffices for every $C>3/2$. For each fixed $n$, examples
can match **every** valuation residue through $n$ and still have a
prime above $n$. An upper bound restricted to
$D=\operatorname{fr} _ 4(n!/4)$, including all the missing zero residues,
remains open. See [the height argument](2026-12-12-quartic-endpoint.md).

[The same comparison](../../branches/E-height-and-radicals.md) in
E2.15–23 separates the ratio fields and the Jacobians at different
indices. At a single index, the control quartic already has the full
conductor from six on. At seven, even local isogeny at two fails
despite equality of conductors. The positive point and its coordinates
are indispensable data.

[Two-index valuations](2026-12-12-geometry-supplement.md) and
[odd-degree descent](2026-12-12-odd-descent.md) settle several of the
questions in the earlier notes. The least **field degrees** for
Jacobian isogeny in degree four are $8,16,16$ for $(4,5),(4,7),(5,7)$.
Only eight and sixteen remain possible for sufficiently large pairs,
without a numerical onset. For every odd $r\ge5$, six pairs of
valuation vectors determine the least degree exactly. On the three
known pairs the values are $r^2,r^2,r^2/\gcd(r,3)$. See
[E2.24–31](../../branches/E-isogeny-fields.md) for densities, arbitrary
fields and the separate local algebra test. Pairwise distinction
provides no bound on the number of indices.

### [PRO-09](2026-12-12-pro-09-exact-structures.md) · Which structures retain the shift by one?

The full integral Gram argument is decisive for that model. For
integer $t\ge0$, the factorial moment matrix with $t$ added at
the top left has an integral **square** Gram factor exactly when
$1+nt$ is a square. The proof constructs a factor even when the
smaller form $I+tJ$ has none. At $n=12,t=2$ the latter would
require $5\equiv\pm1\bmod12$.

| Manuscript | Project assessment |
|---|---|
| L1–3, L12–14 | [V5.51–54](../../branches/V-regular-and-moment.md) separate actual sets, virtual products and quotients. In the symmetric group even allowing two different nonunit factors misses seven. |
| L4–7, L10–11 | V5.55–58 give the cyclic and Gram tests. V5.59 keeps N1, the sign of a Brown root modulo $n$, as a conjecture. The full Gram construction gives no descent to the core. |
| L8–9, L15–17 | V5.60–63 separate the derivative gcd in a square specialization from the diagnostic gcd at arbitrary inputs. Through 5,000 the latter has three extra hits away from $p-1$, at 1,755, 1,777 and 2,229. Each has valuation one in $n!+1$. |
| L18 | V5.64 explains reducibility modulo every prime. It does not imply a square in the number field. |

[Squares in the factorial field](2026-12-12-field-squares.md) and
[the supplement](2026-12-12-field-supplement.md) complete the comparison
for $G_n(X)=\prod_{j=1}^n(X-j)+(-1)^n$ and $F_n(Y)=G_n(Y^2)$.
The latter is irreducible over the rationals for **every** $n\ne4$,
yet reducible over every odd $\mathbb Q_p$ at a Brown index.
At five it is irreducible over $\mathbb Q_2$ and at seven it splits
into factors there too. The ideal $(m,\alpha)$ for $G_n(\alpha)=0$
is principal at five and has order two in the class group at seven.
The direct-factor criterion at large indices assumes a square **ideal**.
A square norm alone cannot replace that premise.

[V5.65–80](../../branches/V-factorial-field.md) also distinguish
the abelian group of order $n$ from the symmetric group of order $n!$.
The former recovers exactly the missing sign condition. Any finite
precision on a varying multiplier in $m^2-1=U n!$ permits the
mixed signs whenever the modulus has at least two independent sign
choices. Finally, [two prime certificates per index](../../scripts/arithmetic/powers_two.py)
exclude every $n=2^a$ with $3\le a\le128$. This says nothing about
the intervening indices or larger exponents.

### [PRO-10](2026-12-12-pro-10-independent.md) · Independent constructions and exterior primes

There is a structural reason to distrust the first several primes
above $n$. The same index can make many factorial expressions look
like squares at every power of every prime through a common endpoint,
even while **none** of those integers is square.

| Manuscript | Project assessment |
|---|---|
| L1–4 | [B3.55](../../ai/B3.55.md) covers the affine extension. The common translate of nonzero residues in L4 is a special case of the cited Even-Zohar–Farber–Mead result. |
| L5–6 | Compare the stronger coverage failure in [B3.9](../../ai/B3.9.md) and the existing block formulas [R4.6–7](../../branches/R-factor-support.md). |
| L7, L14 | [R2.11](../../branches/R-pro-cofactor-controls.md) proves optimality within the specified polynomial truncations, without bounding arbitrary integer solutions. |
| L8–9 | Compare [H4.2–3](../../ai/H4.2.md) and [H4.9](../../ai/H4.9.md). The simultaneous Pell control preserves valuations at the primes of $9!$ and changes the exact multiplier. |
| L10–12, L15 | [B3.55–56, B3.61](../../branches/B-affine-prime-tests.md). For a fixed finite family $s n!+c$ with $s>0$ the precise allowable constants are positive squares. The packing limit applies to that construction. The fixed-family quantifier matters. |
| L13 | The original exchange of maxima and sums lacks a justification. [B3.57](2026-12-12-affine-prime-tests.md#audit-of-the-original-distribution-step) repairs the progression estimate at common endpoints. The summary uses the repaired argument. |

[C7.4](../../ai/C7.4.md) removes actual squares uniformly.
[B3.58–60](2026-12-12-affine-prime-tests.md) allow a growing box
$s(n+i)!+a^2$ of consecutive indices, multipliers and constant terms.
With $L=\log X$ the wider version gives at least $X\exp(-L^{1/3})$
starts in $[X/2,X)$ and a positive constant times $\log L$ exterior
primes, with every prime power tested through the stated endpoint.
There is even an exact range of exponents for simultaneous local
upper-neighbor power tests. These are lower bounds on false positives.
They leave open the distribution at larger cutoffs and the possibility
of a different obstruction at the same primes.

## Priorities after review

These are research judgments. The order favors a test that can
exclude a single index, has independent checks and makes a specific
prediction that can fail.

1. **Reject the distinguished relation.** The actionable question in
   B6.32 is whether the unit's own word must fail before the bound $n$.
   Compare the dyadic row, the joint order equality and the placement
   equations on the *same* word. Require the rule to keep $4,5,7$
   and explain the different outcomes at $11,19,48,727,736$.
   An unrestricted prime or a density statement alone leaves the
   required cutoff unproved.
2. **Separate the two unbounded exponent cases.** When $h=2$, retain
   the sign of each outer block of $t^2-1$. Use the unique possible
   omission endpoint in each mode and test which missing congruence
   forces its defect to be zero. For $h=1$ the first-return coefficient
   is the main issue. Any shortcut using only divisibility should be
   tested at 11, where the multiple is 39. In the two bounded cubic
   cases A6.119 gives a one-residue test, with no established
   uniform contradiction.
3. **Keep the factorial restriction in the quartic height problem.**
   Start with the upper coefficient equal to one, keeping the
   restriction at primes *above* $n$. E2.13 supplies a control
   defeating a test confined to the internal residues. A linear bound
   in $n$ on the log height for the entire restricted family would
   give finiteness. It would still need an effective onset and coverage
   of smaller integers to classify all solutions.

The [adjacent-index theorem](2026-12-12-adjacent-determinants.md)
feeds E2.15 and E2.29. The [multiplier restrictions](2026-12-12-multiplier-determinants.md)
clarify why examples with variable multipliers are useful controls.
The [Wilson run law](../../branches/B-wilson-run-law.md) concerns
variation over primes, as do the joint tests above. These connections
explain why the earlier work and the ten reports can be used together
without counting the same evidence twice.
