# How the December web arguments changed

[Research assessment and priorities](2026-12-14-web-integration.md) ·
[Claim index](../../INDEX.md) · [Proof tree](../brocard-proof-tree.md)

The review compared **25 research replies in eight exports** with the
corresponding commits. The final revision named in each conversation
matched the tip of its branch. Two further papers were available in Git
alone. The entries below summarize what changed at each reply, including
which intermediate claims the last version supersedes. The links on the
numbered entries point to the end of that stage. Some stages include
several commits.

## Histories reviewed on 14 December 2026

The starting main was [5cd33a3809](https://github.com/glorpware/brocard-problem/commit/5cd33a380926705e083a3addbebe7515b05ac389).
Nine papers branched from there. The Wilson work started at
[0acb26efcf](https://github.com/glorpware/brocard-problem/commit/0acb26efcfa7d6e9c902a3749310f7c8682d4a7e).
Together they add 54 commits before the integration merges. At inspection,
eight earlier PRO heads were already ancestors of main and there were no
open pull requests. Raw conversations and their provenance records stay
outside the repository.

| Branch | Reviewed tip | Commits | Replies |
|---|---|---:|---:|
| `research/wilson-smooth-density-2026-12-13` | [676d8b7ddd](https://github.com/glorpware/brocard-problem/commit/676d8b7ddd47574fadcc39843405777c69a8714c) | 4 | 4 |
| `research/web-A6.109` | [a31dceefe3](https://github.com/glorpware/brocard-problem/commit/a31dceefe3d1c5fc3bea7d8d1cae3db2dbab146e) | 10 | 3 |
| `research/web-factorial-order-exponent` | [0b779604b9](https://github.com/glorpware/brocard-problem/commit/0b779604b91d496b91f31d256df5a022c6b6ea11) | 4 | 3 |
| `research/web-E2.12` | [b09ec500d7](https://github.com/glorpware/brocard-problem/commit/b09ec500d770ed0b7f44f1f6fed21c8ddcc1a46b) | 5 | 3 |
| `research/web-character-template-distance` | [f9acde88d7](https://github.com/glorpware/brocard-problem/commit/f9acde88d7f4f5de7668bb1c078df53f72b1413c) | 5 | 3 |
| `research/web-odd-kummer-rigidity` | [85c0a8f375](https://github.com/glorpware/brocard-problem/commit/85c0a8f375b8dc2983d483407f83a3327fd5b9d7) | 4 | 3 |
| `research/web-gap-three-cubic-collision` | [fd1f039a26](https://github.com/glorpware/brocard-problem/commit/fd1f039a26e4cafc00b6ed991882ab83c15e3367) | 7 | 3 |
| `research/web-higher-intersection-determinants` | [9c43dfa6bb](https://github.com/glorpware/brocard-problem/commit/9c43dfa6bb0bdfc238daf7d87d34d97fb49fb5fb) | 5 | 3 |
| `research/web-R3.83` | [2bb8077173](https://github.com/glorpware/brocard-problem/commit/2bb8077173bdd3632d940066120ec9694bc27c92) | 5 | — |
| `research/web-even-reflection-norm-descent` | [ad6db59002](https://github.com/glorpware/brocard-problem/commit/ad6db590027a7a8a8ba4a474698d946e0ffd2ef6) | 5 | — |

**Attribution.** These are AI manuscripts. For the nine web papers the
commits record `gpt-6-pro-web` for the initial work and
`gpt-6.2-sol-web` for continuations, except that all ten A6.109
commits record the first ID. The first Wilson commit has no model
trailer and the next three say `gpt-6.2-web`. Interface labels vary
and do not resolve model identity. The integration uses the owner's
supplied ID `gpt-6.3-astra`. No human verification is recorded.

**Evidence rule.** The manuscript and its proof delimit each claim.
Replies, self-audits and partial review reports on earlier drafts cannot
independently verify the final papers. Only the first Wilson series
arrived with a separate referee record tied to registry entries.
All further proposed deductions remain provisional. Read a claim's
linked record for its hypotheses, dependencies and location in the
paper. A label such as A6.109 in a filename identifies a starting problem.
The earlier claim keeps its original ID and evidence.

## Wilson rows and smooth integers

[B3.73–80](../../branches/B-wilson-smooth-density.md) · [Manuscript](2026-12-13-wilson-smooth-density.md) · 4 commits

1. [b9a17b9a97](https://github.com/glorpware/brocard-problem/commit/b9a17b9a970f73e7d35966ce5de63c6e4b4f7437) A logarithmic cost for prime factors above $\sqrt H$ sharpens
   the lower variance bound on selected smooth integers. Comparing
   with the upper bound gives densities at most $0.4247+o(1)$ for nonconsecutive
   selections and $0.4422+o(1)$ without spacing in the specified intervals.
   See the [separate review](2026-12-13-wilson-smooth-density-review.md)
   and the [replay below](#certificate-replay).
2. [62a6f54c0a](https://github.com/glorpware/brocard-problem/commit/62a6f54c0ae2219ef67d8a9b1fb8b9c260708253) [Gap rank](2026-12-13-wilson-gap-rank.md) orders the chosen indices.
   After subtracting the initial constant, a prime in $(H,N]$ at
   a multiple in the gap contributes a row of ones on a suffix. Subtraction isolates coordinates. If $b$ gaps lack
   such a witness, relations modulo any power can use at most $2b$
   coordinates under B3.81's hypotheses. The stronger claims B3.83–84
   and B3.86 use ordinary abc.
3. [b343e9abaa](https://github.com/glorpware/brocard-problem/commit/b343e9abaa7a11ac0b895a21a161ffdc16cebe3b) The [second continuation](2026-12-13-wilson-final.md) takes this to
   an integer quotient. Halving the even entries in a run produces
   composite witnesses and a sparse unconditional range. Some remaining
   rows are edges or loops. The resulting graph presents a partial
   quotient. Other prime rows can still kill its free or order-two classes.
4. [676d8b7ddd](https://github.com/glorpware/brocard-problem/commit/676d8b7ddd47574fadcc39843405777c69a8714c) [Power rank](2026-12-13-wilson-power-rank.md) is the last revision,
   despite the earlier filename. An expansion uniform in the residual
   prime gives an integer left inverse in a broad range **after adding**
   factorial-only rows. For the actual signs $\sigma_j=-(-1)^j$, a
   contaminating prime $p>j$ divides $(p-j-1)!+1$. Counting those divisors
   removes the auxiliary rows at shorter widths or outside a quantified
   exceptional set. The subtraction argument fails for arbitrary signs
   when the comparison integer can be zero.

[B3.81–99](../../branches/B-wilson-valuation-rank.md) map WG, WF and WA to
the registry. An integer left inverse controls exponents modulo all
integers. Independence modulo squares alone controls parity.

## Continued fractions of the squarefree part

[A6.128–146](../../branches/A-web-period.md) · [Manuscript](web-A6.109.md) · 10 commits

1. [4933da3eac](https://github.com/glorpware/brocard-problem/commit/4933da3eac8b32943c901651fa8efdaa570feff2) For $n!=Ds^2$, $D$ squarefree, the first bound counts short
   returns in the least cycle of $\sqrt D$. The exponent of
   $2\sqrt D$ per step in the bound for the squared cycle product
   becomes $277/250$. The transfer to periods keeps the unit exponent
   $h$ fixed. The audit in this stage concerns W1–W6.
2. [f5e4985b87](https://github.com/glorpware/brocard-problem/commit/f5e4985b87513963004f194850f04b9b79c009cf) The next pass tightens the coefficient to $443/400$ and then
   $5537/5000$. It reinstates the size conditions on the flexible
   three-step estimate, treats the half-integral unit issue at $h=1,2$,
   and counts realized multipliers by divisors of a quotient. A sharp
   optimization of isolated gap counts identifies what that reduced
   model can achieve.
3. [a31dceefe3](https://github.com/glorpware/brocard-problem/commit/a31dceefe3d1c5fc3bea7d8d1cae3db2dbab146e) The final pass keeps the two neighbors of a short return. In the
   central range, a three-step gap between two designated returns
   must pay an extra factor. The incidence bound, with separate exterior
   estimates, gives $4429/4000$. Reflection pairs the realized
   multipliers. The scalar model omitted this adjacency information,
   so its optimum cannot obstruct this refinement.

An odd prime $3\bmod4$ with odd factorial valuation suffices to rule
out negative norm. The [period note](../../branches/A-web-period.md)
also gives a direct small-range cover for the possible ambiguity in
the scanned 1935 interval statement. The period estimate supplies a
necessary lower bound. No uniform upper bound in conflict with it
is known here.

## The factorial order, class numbers and local signs

[A6.147–170](../../branches/A-web-factorial-order.md) · [Manuscript](web-factorial-order-exponent.md) · 4 commits

1. [4b6892d3ce](https://github.com/glorpware/brocard-problem/commit/4b6892d3ce6e1eaaef3756f0fa1315e20c99004e) A cyclic part of the local scalar quotient has order
   $Q=sD/(\delta\prod_{p\le n}p)$ with a correction $\delta=3$ at the
   specified ramified 3-adic exception and $1$ otherwise. Dividing by the
   global positive units can remove a divisor of $\gcd(Q,h)$. The resulting gcd test needs an actual
   annihilator of the narrow class kernel. A numerical upper bound
   on its exponent need not annihilate the group.
2. [1a9c8f13d3](https://github.com/glorpware/brocard-problem/commit/1a9c8f13d3fce612628d99e8656502a496e67646) The class number formula turns the unit index into prescribed
   $p$-adic depths, a Bernoulli residue at primes of valuation three
   and a squared rational reconstruction across large primes. Real
   logarithms give a separate decision, but the separation estimate
   can require high precision. Examples in other real quadratic fields
   allow deep local coefficients.
3. [0b779604b9](https://github.com/glorpware/brocard-problem/commit/0b779604b91d496b91f31d256df5a022c6b6ea11) The sign ambiguity can instead be confined to a single dyadic
   reconstruction, followed by a scaled residue at each odd prime.
   The recovered factors still have to differ by one. The final
   ramification argument constructs a cyclic quotient faithful on inertia
   and a dihedral extension, allowing an extra class-number factor.
   It does not require splitting the class group sequence.

A6.155 asks for an exponent deficit on a specified infinite family.
A6.158 would instead need one nonzero residue. The two tests involve
different groups and different information.

## Power-free heights and factorial inputs

[E2.32–47](../../branches/E-web-residual-mass.md) · [Manuscript](web-E2.12.md) · 5 commits

1. [b23942bb40](https://github.com/glorpware/brocard-problem/commit/b23942bb40a92c326fd9a1f9439f093de331ad7c) For odd degrees a polynomial with two finite critical values
   and a simple residual root allows a lift that saves one degree.
   For $r=3$ this forces $C\ge21/11$ in the broad height question.
   The construction concentrates too much mass at one prime to supply
   a factorial family. Ordinary abc gives sufficiency for $C>2$ in
   that example. Neither endpoint is settled by the comparison.
2. [27688a07c2](https://github.com/glorpware/brocard-problem/commit/27688a07c28ea4a5363f52921a68ebe4be43e254) For a fixed polynomial with no real simple root, complex
   conjugation moves all the simple roots. Chebotarev then supplies
   a prime of factorial valuation one at which no simple root can
   reduce. Rational denominators are bounded. Dedekind GRH enters
   the effective comparison, including the $2^{28}$ cutoff for the
   particular cubic image. P2.1 supplies the prefix separately.
3. [b09ec500d7](https://github.com/glorpware/brocard-problem/commit/b09ec500d770ed0b7f44f1f6fed21c8ddcc1a46b) The last stage studies the actual blocks of $n!/4$. Each
   logarithmically balanced side needs many prime exponents outside
   the multiples of any fixed $r\ge3$. The exponent is sharp in a
   relaxation discarding adjacency. For varying polynomial families,
   the height paid is that of the displayed factorization, including
   its rational constant. The cubic degree-21 model needs growth
   exponent at least $4/7$ on that scale.

The degree of the polynomial and the exponent $r$ have different
roles. A bound for fixed $r$ cannot be made uniform by substituting
a growing $r$ after the limit.

## Distance from a fixed character pattern

[B8.61–75](../../branches/B-web-character-distance.md) · [Manuscript](web-character-template-distance.md) · 5 commits

1. [2b3b029f22](https://github.com/glorpware/brocard-problem/commit/2b3b029f22fd4ed48cb5f91e7e12f2621bf8d4a3) The factorial puts the same sign on every copy of a prime.
   A logarithmic derivative instead weights $p^j$ by $\chi(p)^j$.
   Subtracting the excess at even powers of negative primes yields
   the first-order signed imbalance. At either neighbor the lower
   bounds for primes $2\bmod3$ and $3,5\bmod8$ count full powers.
2. [f4e01006c4](https://github.com/glorpware/brocard-problem/commit/f4e01006c4ad79e34a852cd0140648b81f3c06f4) Only one finite set of changes could cancel the leading
   imbalance exactly, by rational independence of logarithms of
   distinct primes. The mod-three example requires at least two changes.
   The mod-eight condition records a parity in the binary digits of
   $n$. Cancellation on average can leave an individual index.
3. [f9acde88d7](https://github.com/glorpware/brocard-problem/commit/f9acde88d7f4f5de7668bb1c078df53f72b1413c) The fixed majority theorem counts **distinct** primes, using
   the same constant in two partial sums. The denominator vanishes
   at density $1/2$. A construction matches the constant even with
   a fixed gap congruence imposed, while missing the integer gap.
   The counting argument for few mismatches uses one common pattern
   per dyadic interval. The logarithmic-form estimate in §21 is
   conditional on an exact finite correction existing.

One pattern chosen after seeing each solution would give distance
zero for every solution. The shared-pattern quantifier is essential
in the $O(\log X)$ count.

## Odd root fields and Kummer characters

[V5.81–97](../../branches/V-web-odd-kummer.md) · [Manuscript](web-odd-kummer-rigidity.md) · 4 commits

1. [705a69848b](https://github.com/glorpware/brocard-problem/commit/705a69848bbd59df1748716fea0ef6eb9732826a) The first test uses the norm of a root $\alpha$ of
   $\prod_{j=1}^n(X-j)-1$. The class group quotient imposes splitting
   above two in the $7\bmod8$ case. Harmonic coprimality rules out odd
   ramification there. The signed Galois description additionally
   assumes the permutation group contains $A_n$.
2. [7832fd987f](https://github.com/glorpware/brocard-problem/commit/7832fd987f120357904211e4460dca67cec078d5) Localizing at more primes leads to a stronger statement in the
   root field itself. Under $(\alpha)=J^2$, unit evaluations detect
   $[J]$ even in the quotient, making it a direct factor of order two.
   A second character gives rank at least two. The range of allowed
   split primes depends on their product. This argument needs no
   alternating-group hypothesis.
3. [85c0a8f375](https://github.com/glorpware/brocard-problem/commit/85c0a8f375b8dc2983d483407f83a3327fd5b9d7) A larger product range yields a weaker alternative between a
   quadratic quotient and odd ideal valuations at harmonic exceptions.
   The corresponding ray character records the latter primes. In the
   normal closure the multiplicity formula uses classes that satisfy
   the local conditions **after** extension. The map to local defects
   is injective on the indicated quotient. Surjectivity is open.

The numerator of the harmonic sum can share a prime with $m$ without
settling the local parity. The final Newton slope test states which
ramification indices can change that parity.

## A common root prime three steps apart

[C5.110–130](../../branches/C-web-cubic-collision.md) · [Manuscript](web-gap-three-cubic-collision.md) · 7 commits

1. [39b804953b](https://github.com/glorpware/brocard-problem/commit/39b804953b70efaee0a49aa666e9acd962616546) At distance three a nontrivial gcd of the two square roots has
   to be a prime $P>n+3$. With $t=n+2$ the product of the three
   new factors is $R=t^3-t$ and $R-1=hP^2$, $h\le n$. Counting such
   square divisors or descending in the cubic field of discriminant
   $-23$ keeps only necessary information about the pair.
2. [58a91ac031](https://github.com/glorpware/brocard-problem/commit/58a91ac031621ba680b46fd742361ba5f106486f) The continuation separates $t/P$ from fixed rational ratios.
   Extracting the full square factor gives a bounded residual list
   for each squarefree part $D$. The resulting elliptic count depends
   on $D$, which must itself grow. Both Wilson endpoint congruences
   at $P$ share their data and cannot be multiplied as independent
   probabilities.
3. [fd1f039a26](https://github.com/glorpware/brocard-problem/commit/fd1f039a26e4cafc00b6ed991882ab83c15e3367) The primitive norm equation has local solutions. A narrow ideal
   class test, or a complete denominator in at most two periods,
   controls global integral solubility. A specific unit orbit still
   has to hit a relative interval of width $1/(2n!)$. Separately a
   missing pattern among three characters gives a near-one zero in
   one of seven Dirichlet functions. A zero from a mixed character
   must be nonreal to serve in this alternative.

The coprime case survives every result specific to $P$. Compare
[C5.71](../../ai/C5.71.md) before interpreting a conditional GRH
exclusion as new.

## Intersections at several roots

[C5.131–151](../../branches/C-web-higher-intersections.md) · [Manuscript](web-higher-intersection-determinants.md) · 5 commits

1. [fa871c2e6e](https://github.com/glorpware/brocard-problem/commit/fa871c2e6eab6880e4db5facc3454e9db6effc25) Inverting $x(x+1)$ on each local branch gives integral Catalan
   coefficients. A constant column accommodates both branches. A
   common set of prime divisors then forces high divisibility of an
   interpolation determinant. Adding the estimates one sign pattern
   at a time does not rule out larger clusters.
2. [ebf1bb0669](https://github.com/glorpware/brocard-problem/commit/ebf1bb0669277ba059c82edd238d4582256cf71a) Additional root columns exploit the smaller side of each local
   split. A Vandermonde factor and a shifted Catalan determinant give
   the leading coefficient. Real dominance treats separated factorial
   ratios. Exact valuation at two handles arbitrary distinct small
   multipliers. The same short-range coefficient appears in both.
3. [9c43dfa6bb](https://github.com/glorpware/brocard-problem/commit/9c43dfa6bb0bdfc238daf7d87d34d97fb49fb5fb) For repeated rows the Vandermonde division must precede
   specialization. This gives an integer-weight estimate subject to
   size and valuation conditions. For distinct multipliers, the first
   nonzero integral moment limits how much logarithmic weight can lie
   in a proper subspace. The resulting rank statement does not bound
   the smallest singular value at the scale needed for real weights.

The cosine-weight inequality in §21 remains the question C5.151.
The reviewed [global estimate](../../ai/C10.3.md) remains in place.

## Mixed factorial prefixes

[R3.90–102](../../branches/R-web-mixed-prefix.md) · [Manuscript](web-R3.83.md) · [Tip 2bb8077173](https://github.com/glorpware/brocard-problem/commit/2bb8077173bdd3632d940066120ec9694bc27c92) · 5 commits

**Git only.** Sections 1–7 give exact reconstruction from prefix data.
The next stage compares carries at the largest active offset and keeps
the exceptional sums at $j=14,20$. The last one identifies a specific
last digit of a finite rational continued fraction and extends the
prefix bounds to almost all anchors with any fixed number of extra
levels. It does not give uniformity over the exceptional anchors or
over growing extra depth. Nested carries share one source of data.
The new IDs leave the earlier R3.83 unchanged.

## Reflection at even degree

[V5.98–110](../../branches/V-web-even-reflection.md) · [Manuscript](web-even-reflection-norm-descent.md) · [Tip ad6db59002](https://github.com/glorpware/brocard-problem/commit/ad6db590027a7a8a8ba4a474698d946e0ffd2ef6) · 5 commits

**Git only.** Pairing $j$ with $n+1-j$ halves the degree. The first
dyadic argument for nonsquareness of the reflected element $\beta$
left one residue class. Section 14 addresses it by an odd-prime
residue test. Section 15 shows that the zero-rank premise suggested
in (1.6) is impossible for $n\equiv6\bmod8$, $n\ge14$. The units
already force positive localized rank.

The last stage constructs a representative split above two and keeps
track of a possible kernel when passing from a smaller order to the
maximal order. Interpolation estimates for the smaller orders do not
justify deleting this loss. At prime $n+1\ge7$ an ideal valuation one
blocks a square ideal, while the rational norm could still be square.
Compare with the conditional use of ideal parity in V5.89.

## Corrections made in integration

The linked tips preserve each submitted version. The following changes
explain substantive differences in the copies on main.

| Location | Correction |
|---|---|
| Wilson WA7 and WF2 | Restore $c>1$ when $\beta=1/2$ in the summary and fix the survey link. Keep the actual and augmented rank claims separate. |
| E2.12 §10.2 | A8.46 concerns fixed degree and A8.49 a uniform exclusion, both provisional. E2.17–19 concern isogenies. The present argument fixes the exponent. |
| Factorial order §§14.1, 23.2 | For $p\ge5$ and $j\ge4$, use $5^{j-3}>j$ to infer $v_p(j)\le j-4$. The alternative with $j-2$ gives only $j-3$. |
| Gap three §25.2 | The large-square-divisor reference is Booker and Browning [2], equation (1). |
| Higher intersections §22 | The exact dyadic calculation starts in §8.1. Separate it from the factorial divisor refinement and its limits in §§9–11. |

The Wilson branch predated changes to the registry. The integration
retained the starting main's 2,261 claims and all their evidence,
then added the Wilson records. It regenerated the claim index, per-claim
notes and [compact guide](../computations/README.md#research-context-pack) from the combined data.
Formatting two fenced Python examples left their syntax trees unchanged.
The four Wilson Lean drafts match their original versions and remain
outside the library. No Lean compilation or axiom audit ran in this review.

## Certificate replay

[B3.79](../../ai/B3.79.md) checks two fixed rational parameter choices.
For each, the lower estimate minus the upper estimate must be positive.
The [primary checker](../../scripts/variants/wilson_density_certificate.py)
uses a reduced expression and a series for the inverse hyperbolic tangent.
The [other checker](../../scripts/variants/wilson_density_certificate_independent.py)
uses the unreduced residual, a split integral and a series for $-\log(1-z)$.
The [reviewer's calculation](2026-12-13-wilson-smooth-density-review.md)
also uses convex quadrature. Intersections of the rational enclosures
are nonempty. The narrow bounds below use the series, and the wider
quadrature bounds independently confirm the signs.

| Selection | $\rho$ | $\lambda$ | $b$ | Strict interval for $10^{12}$ times the gap |
|---|---:|---:|---:|---:|
| Nonconsecutive | $4247/10000$ | $103/250$ | $171/200$ | $(14801550,14801551)$ |
| Unrestricted | $2211/5000$ | $0$ | $413/500$ | $(20493229,20493230)$ |

From the repository root, with the project's Python environment available,
run these commands in Bash. The last pipeline runs the single Python block
in the written review.

```sh
set -euo pipefail
python3 -I scripts/variants/wilson_density_certificate.py | cmp - docs/data/wilson-smooth-density-primary.json
python3 -I scripts/variants/wilson_density_certificate_independent.py | cmp - docs/data/wilson-smooth-density-independent.json
uv run --offline --no-sync pytest -q tests/test_wilson_density_certificate.py
sed -n '/^```python$/,/^```$/p' docs/research/2026-12-13-wilson-smooth-density-review.md | sed '1d;$d' | python3 -I -
```

Both JSON reports reproduced byte for byte under Python 3.14.6.
The separate reviewer block passed its assertions. All 15 tests in
the [expanded suite](../../tests/test_wilson_density_certificate.py)
passed. Previously the primary checker could accept a single profile,
a duplicate or a misleading name. The second checker could accept
nonpositive required margins. The integrated code rejects these
inputs. It also rejects a nonzero filter for unrestricted sets,
incorrect claim identity and excessive margin demands. Holding
the other profile parameters fixed, the stronger densities $53/125$
and $11/25$ give **negative** gaps in both implementations.

These checks validate the scalar part only. The transfers to smooth
density and Wilson rows use additional written arguments. The
[original validation log](../data/wilson-smooth-density-validation.json)
describes the incoming run. The full project test suite also required
refreshing the compact guide after combining the two registry histories.
