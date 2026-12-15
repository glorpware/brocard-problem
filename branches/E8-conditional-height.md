# E8 · A conditional height proof for Brocard

[Full argument](../docs/research/conditional-height.md) ·
[Source comparison and bibliography](../docs/research/conditional-height-sources.md) ·
[Source audit](../docs/research/height-sources.md) ·
[Arithmetic criterion](../docs/research/height-traces.md) ·
[Second classification](../docs/research/trace-classification.md) ·
[Lean files](../lean/drafts/ConditionalHeight) ·
[Build and replay](../docs/research/height-verification.md) ·
[Exact checks](../scripts/geometry/conditional_height.py)

**Status.** E8 proves the implication from [H](#e81-the-height-input).
[E8.21](#e821-the-final-classification) applies it to a proof of H. Lean
checked both results in an [isolated 4.36.0 build](../docs/research/height-verification.md)
including A1.1 and P4. Neither proof requires ordinary abc or the December
announcement. The separate finite-exception statement E8.18 assumes abc.
The optional files use `Brocard.Draft.ConditionalHeight` and, for E8.22–23,
`Brocard.Draft.TraceClassification`. They leave the default registration
of [P](../ai/P.md) unchanged. No human review is recorded.

The dependency table separates the optional sources from the proof using H. The registry links A1.1 and P4 to P for its definitions. Neither assumes the classification. The local notation $N$ means a positive integer, $e_p=v_p(N)$ its prime exponents, and $W(N)=7\sum_{p\mid N}\log p+4\sum_{e_p=1}\log p$ the weighted prime cost.

| Starting point | Consequence | Where to check |
| --- | --- | --- |
| OpenAI spectral inequality and local bridge | G | [Proof term](../docs/research/height-sources.md#the-witness-for-g) |
| G, the cyclic source proposition | H via E8.2 | [Source comparison §2](../docs/research/conditional-height-sources.md#2-the-cyclic-source-statement-implies-h) |
| C, the printed inequality and coefficient rules | H via E8.3 | [Source comparison §3](../docs/research/conditional-height-sources.md#3-the-printed-inequality-implies-h) |
| H, E8.4, E8.10 | $\log N\le W(N)+72$ for the consecutive products in E8.5 | [Proof §2](../docs/research/conditional-height.md#2-from-a-trace-to-consecutive-factors) |
| E8.6, E8.10 | Unconditional strict gap E8.7 for $N=n!/4$ | [Proof §§3–4](../docs/research/conditional-height.md#3-a-finite-factorial-inequality) |
| E8.5, E8.7, A1.1 | No solution for $n\ge100\thinspace000$ | E8.8 |
| E8.8 and P4 | Classification under H | E8 |
| E8.1 and E8 | Both exact classifications | E8.21 |
| (T) at $2m$ | A strict integer upper bound for $N$ | E8.22 |
| E8.22, E8.6–7 and P4 | A second classification under (T), supplied by E8.1 and E8.15 | E8.23 |
| Local bounds and a normalized jet | H is equivalent to (T) | E8.13, E8.15, E8.19–20 |
| Ordinary value tests | Proof through trace $2^{53}$, finite evidence through $2^{100}$ | E8.12, E8.16–17 |
| Ordinary abc | At most finitely many failing traces | E8.18 |

The precise link to the Beal research is the general height inequality used in its proof. The theorem about three powers requires exponents at least three. A square and primes occurring just once prevent direct use of that theorem or of the 3-fullness criterion. E8.9 supplies a separate replay of the finite range.

## Claim translations

### E8 The classification

**[Plain statement: E8](../ai/E8.md)** · Derived under H

Assuming H, the natural solutions of $n!+1=m^2$ are exactly $(4,5),(5,11)$ and $(7,71)$.

**[Proof idea: §5](../docs/research/conditional-height.md#5-the-finite-range)**

By E8.8 any solution has $n<100\thinspace000$. [P4](../lean/Brocard/Problem/CertifiedSieve.lean#L189) classifies all pairs through that endpoint, including zero. It gives the reverse implication too. Taking the set of first coordinates recovers [the project conjecture](../lean/Brocard/Problem/Statement.lean).

[Lean: Classification.lean](../lean/drafts/ConditionalHeight/Classification.lean) gives `pairs_of_height` and `conjecture_of_height`. The variants `pairs_of_consecutive_bound` and `conjecture_of_consecutive_bound` take just the intermediate inequality (2). See E8.21 for the application.

### E8.1 The height input

**[Plain statement: E8.1](../ai/E8.1.md)** · Derived, checked in the isolated build

A quadratic unit of trace at least $2^{36}$ that passes all the local tests has total weighted gain at most one third of the logarithm of its trace plus three.

**[Proof idea: the witness for G](../docs/research/height-sources.md#the-witness-for-g)**

[The exact statement](../docs/research/conditional-height.md#1-the-height-input) quantifies over all prime exponents with finite support and $e_3\ge5$. At each root of $z^2+1=kz$ it tests a value and every allowed approximate derivative, called a jet. For $e_p>0$ one sign must work for all jets. No factorial occurs in the hypothesis.

The [spectral proof](../docs/research/height-sources.md#the-witness-for-g)
combines a global estimate and a local bridge. It gives exactly G for
the interface compiled unchanged from OpenAI Math. E8.2 then gives H,
including the contribution at 3. E8.3 is a separate implication.

[Lean: Height.lean](../lean/drafts/ConditionalHeight/Height.lean) defines `Height`, `LocalTest`, `Jet`, `J`, `gain` and `cost`. The exponents are encoded by the prime factorization of $N$. [Upstream.lean](../lean/drafts/ConditionalHeight/Upstream.lean) gives `source_global` and `height_from_source` separately. The [source inventory](../scripts/geometry/height_sources.py) traces the 798 upstream modules and [its tests](../tests/test_height_sources.py) cover changed inputs.

### E8.2 The cyclic statement

**[Plain statement: E8.2](../ai/E8.2.md)** · Derived under G

The cyclic global inequality with its local rules implies H.

**[Proof idea: §2](../docs/research/conditional-height-sources.md#2-the-cyclic-source-statement-implies-h)**

Take a root $t$ and use the two ratios $t,-t$. Their conjugates and inverses lie in a set of size at most four. Unit numerators and denominators make every finite minimum zero. The two ratios let E8.11 average the short and long gains at each embedding, including embeddings at 2. The cyclic budget at parameter 3 contributes less than two beyond the archimedean bound. See [the exact external proposition and substitutions](../docs/research/conditional-height-sources.md#2-the-cyclic-source-statement-implies-h).

[Lean: Cyclic.lean](../lean/drafts/ConditionalHeight/Cyclic.lean) gives `height_of_cyclic` assuming `Global Shape.Local`. It uses four OAI files at the pinned revision. The isolated build supplies them without adding them to the default Brocard targets.

### E8.3 The printed statement

**[Plain statement: E8.3](../ai/E8.3.md)** · Derived under C

The printed two-layer inequality and the first-coefficient rules imply H.

**[Proof idea: §3](../docs/research/conditional-height-sources.md#3-the-printed-inequality-implies-h)**

Take cube roots of the same two ratios and use the hexagonal metric. The two resulting projective points are nonrational. For each active place the selected sign determines a nearby flag. The coordinate change costs extra depth at 3, accounted for by the term $e_3-5$. Integrate at a specific weight, average opposite signs and sum the local weights over each rational prime. The [full calculation](../docs/research/conditional-height-sources.md#3-the-printed-inequality-implies-h) uses Corollary 3.5 of the spectral paper and Lemma 4.1 of the Beal paper.

[Lean: Printed.lean](../lean/drafts/ConditionalHeight/Printed.lean) is **partial**. `Printed.trial_zero`, `Printed.trial_equal_depth`, `Printed.printed_pair` and `Printed.weighted_total` cover the integral and aggregation. The geometric and local constructions and the two global bounds are justified in prose.

### E8.4 Local tests

**[Plain statement: E8.4](../ai/E8.4.md)** · Derived

For any positive integer $a$, every local root of the quadratic of trace $4a+2$ passes the tests of H with the exponents of $a(a+1)$.

**[Proof idea: §2](../docs/research/conditional-height.md#local-lemma)**

Each root $z$ is a unit. Away from $a(a+1)$ the derivative of the polynomial is a unit, so the jet of $z$ is integral. At a dividing prime choose the sign $\varepsilon$ according to which factor it divides. Write $L=z-\varepsilon$ and $c=4a+2-2\varepsilon$, so $L^2=cz$. The product rule with its allowed error gives $V(DL)\ge e_p/2-1$, including at 2. The extra valuation of $2$ in $L$ pays for differentiating the square.

[Lean: Local.lean](../lean/drafts/ConditionalHeight/Local.lean) gives `local_test`.

### E8.5 The consecutive product bound

**[Plain statement: E8.5](../ai/E8.5.md)** · Derived under H

Assume H. If $N=a(a+1)$ is at least $2^{72}$ and divisible by $3^5$, then $\log N$ is at most the weighted prime cost of $N$ plus 72.

**[Proof idea: §2](../docs/research/conditional-height.md#summing-the-gains)**

By E8.4 the trace $k=4a+2$ has the required local data. The identity $k^2=16N+4$ gives $k\ge2^{36}$ and $k^2\le32N$. Sum the gains using $\sum_p e_p\log p=\log N$. The correction at 3 occurs once. The remaining constant is bounded by $60+(21/2)\log 3<72$.

[Lean: Trace.lean](../lean/drafts/ConditionalHeight/Trace.lean) gives `cost_bound` with conclusion `ConsecutiveBound`.

### E8.6 Prime powers in factorials

**[Plain statement: E8.6](../ai/E8.6.md)** · Derived

For $n$ at least 100000, the weighted cost of the primes of $n!/4$ is bounded by five factorial differences, a subtraction at $n/2$ and a remainder.

**[Proof idea: §3](../docs/research/conditional-height.md#3-a-finite-factorial-inequality)**

Write $F(x)=\log(\lfloor x\rfloor!)$ and $Q(x)=F(x)-F(x/2)-F(x/3)-F(x/5)+F(x/30)$. Counting multiples gives a coefficient periodic modulo 30 at each prime power. Each coefficient is zero or one. The leading base-six digit supplies a one at some scale $n/6^i$ for $0\le i\le4$, unless the remainder already suffices. Subtracting $4Q(n/2)$ leaves at least seven units per prime and eleven at simple primes. Higher powers contribute nonnegatively.

[Lean: Weights.lean](../lean/drafts/ConditionalHeight/Weights.lean) gives `cost_le_majorant` and the size checks `large_exponents`.

### E8.7 Unconditional separation

**[Plain statement: E8.7](../ai/E8.7.md)** · Derived

For $n$ at least 100000, the logarithm of $n!/4$ exceeds the factorial majorant by more than $72+109n/4320$.

**[Proof idea: §4](../docs/research/conditional-height.md#4-the-analytic-comparison)**

Approximate $F(x)$ by $x\log x-x$. The largest terms cancel in $Q$, leaving slope below $0.925$. Apply the lower estimate to the subtracted term and the upper estimates to the others. Including all errors, the majorant plus 72 is below $10.40n+(11/7776)\log N$. Since $\log N>10.44n$, subtraction gives the stated gap. E8.6 transfers it to $W(N)$.

[Lean: Analytic.lean](../lean/drafts/ConditionalHeight/Analytic.lean) gives `majorant_gap` and `factorial_gap`.

### E8.8 Large indices

**[Plain statement: E8.8](../ai/E8.8.md)** · Derived under H

Assuming H, no natural pair with $n$ at least 100000 solves $n!+1=m^2$.

**[Proof idea: §5](../docs/research/conditional-height.md#5-the-finite-range)**

The [consecutive-factor equivalence A1.1](../lean/Brocard/Arithmetic/ConsecutiveFactors.lean) writes $n!=4a(a+1)$. Counting multiples of 2 and 3 shows $e_2\ge72$ and $e_3\ge5$ for $N=a(a+1)$. Thus E8.5 applies. Its conclusion contradicts E8.7.

[Lean: Large.lean](../lean/drafts/ConditionalHeight/Large.lean) gives `no_large_of_consecutive_bound` and `no_large_solution`.

### E8.9 Finite replays

**[Plain statement: E8.9](../ai/E8.9.md)** · Computed

Two separate necessary tests through $n=100\thinspace000$, starting at zero, leave exactly $4,5,7$.

**[Finite check: §5](../docs/research/conditional-height.md#finite-check-without-a-proof-assistant)**

One forms its own square tables modulo the 17 moduli from P4. P4 itself uses negative-square witnesses. The other updates a single factorial residue modulo a product of 18 different primes and tests powers. Direct evaluation checks the three roots. Omitting each method’s last modulus leaves an extra index, respectively $53194$ and $83656$. No E8 implication relies on this computation.

Run `python3 -I scripts/geometry/conditional_height.py`. [Script](../scripts/geometry/conditional_height.py) · [Tests](../tests/test_conditional_height.py) · [Details](../docs/research/conditional-height.md#finite-check-without-a-proof-assistant). The [existing Lean result P4](../ai/P4.md) supplies the finite theorem.

### E8.10 Numerical bounds

**[Plain statement: E8.10](../ai/E8.10.md)** · Derived

The logarithms of 2, 3, 5 and 100000 satisfy the rational bounds used in the conditional classification.

**[Proof idea: §4](../docs/research/conditional-height.md#4-the-analytic-comparison)**

Integrate the first two terms of the geometric series for $2/(1-u^2)$ and bound the remainder. Take $u=1/3,1/5,1/9$ to enclose the logarithms of $2,3/2,5/4$. Adding multiples of $\log2$ gives the remaining bounds. The Lean proof uses a second route via the log tangent at powers of $3$ and $5$ divided by nearby powers of $2$ and their reciprocals.

[Lean: LogBounds.lean](../lean/drafts/ConditionalHeight/LogBounds.lean) gives `log_two_bounds`, `log_three_bounds`, `log_five_bounds` and `log_cutoff`.

### E8.11 Opposite signs

**[Plain statement: E8.11](../ai/E8.11.md)** · Derived

Negation exchanges the two tests. The short and long flags give at least the required gain on average, including the separate losses at 3 and at primes of exponent one.

**[Proof idea: §1](../docs/research/conditional-height-sources.md#two-signs)**

Multiplication by $-1$ preserves the jet bound whenever the derivative threshold is at most the value threshold. Raising the two score factors to the eighth power gives $243/4$ and $27/4$. This proves slope bounds of $2/3$ and $4/15$. The source scores average to at least the requested gain. Using the two rational lower slopes gives exactly $7/15$ per unit of usable depth. The shift at 3 and the separate light case then give exactly $g(p,e)$ in the [gain table](../docs/research/conditional-height-sources.md#two-signs).

[Lean: Signs.lean](../lean/drafts/ConditionalHeight/Signs.lean) gives `J.neg`, `rate_lt` and `credit_pair`.

## Exploring H directly

Here $k>2$ is the trace, $\Delta=(k-2)(k+2)$ and $m_p$ is the larger of the two exponents of $p$ in $k-2,k+2$. Write J₁ for the existence at each prime of a jet with $V(Dp)=0$. The declarations below use the namespace `Brocard.Draft.ConditionalHeight.Traces`. These are precise deductions about H. They are independent of the global bound from E8.1.

### E8.12 Ordinary value tests

**[Plain statement: E8.12](../ai/E8.12.md)** · Derived

H holds through trace $2^{53}$. It also holds at every trace when the only prime in the support is three.

**Proof idea:**

At a root $z$ tested with the sign $\varepsilon$, the identity $(z-\varepsilon)^2=(k-2\varepsilon)z$ puts the selected prime power in one neighbor. Thus $N\mid\Delta$. A power of three divides a single neighbor, giving $N\le2k$. Otherwise a second odd prime pays at least $14\log5$ in twice the total cost. A second prime equal to two also leaves unused factors of two in the other neighbor. [Keeping that saving](../docs/research/height-traces.md#an-unconditional-bound-near-the-cutoff) gives the stated range.

[TraceBounds.lean](../lean/drafts/ConditionalHeight/TraceBounds.lean) gives `divides`, `single_prime` and `height_through_53`.

### E8.13 The derivative of a shifted root

**[Plain statement: E8.13](../ai/E8.13.md)** · Derived

For a trace root, the derivative of its difference from a sign has valuation at least $m$ minus half the discriminant exponent, minus one if $p$ does not divide $m$. In the latter case a normalized jet attains equality.

**Proof idea:**

Here $m=v_p(c)$ for $c=k-2\varepsilon$. Write $c=p^m u$ and differentiate the product, retaining its leading term. In the equation $(z-\varepsilon)^2=cz$, the errors on both sides have valuation at least $m$. Subtract them and use that $Dz-D(z-\varepsilon)$ is integral. Division by $2z-k$ gives [the bound and equality case](../docs/research/height-traces.md#a-derivative-calculation).

[JetOrders.lean](../lean/drafts/ConditionalHeight/JetOrders.lean) gives `integer_order` for positive naturals and `root_order`.

### E8.14 An external source of jets

**[Plain statement: E8.14](../ai/E8.14.md)** · Derived, checked with the local Fontaine results

The local Fontaine construction supplies a jet taking the value one at $p$ for each prime $p$.

**Proof idea:**

Use the [OpenAI Witt construction and dual coefficient](../docs/research/height-traces.md#a-local-source-for-normalized-jets). The parameter $p-[p]$ has second component $-1$. The integer $p$ has second component zero, so the bracket $[p]$ has second component one. The coefficient rules restricted to integral algebraic elements imply the jet rules of H. There is no spectral input to this argument.

[Normalized.lean](../lean/drafts/ConditionalHeight/Normalized.lean) gives `coefficient_at_prime`, `exists_jet_from_source` and `normalized_from_source` using the external files.

### E8.15 The largest gain

**[Plain statement: E8.15](../ai/E8.15.md)** · Derived

H implies the integer trace inequality (T). Conversely, (T) implies H if every prime admits a jet with unit value at that prime.

**Proof idea:**

For $4\nmid k$ take $A=\Delta$ at odd traces. At even traces take $A=\Delta/4$ if $m_2$ is even, $\Delta/16$ otherwise. E8.13 shows that these exponents pass the tests for both roots and every jet. Under J₁ the sharp case excludes multiples of four, bounds every exponent and forces each simple prime of $A$ to occur. This last step prevents dropping negative gains. Summing gives [the arithmetic criterion](../docs/research/height-traces.md#the-arithmetic-criterion), with $R$ the product of primes dividing $A$ and $S$ the product of its simple primes.

$$
A^7\le\exp(90)\thinspace k^{10}3^{21}R^{14}S^8
 \qquad (k\ge2^{36},\ 4\nmid k,\ 3^5\mid\Delta).
$$

[TraceDomain.lean](../lean/drafts/ConditionalHeight/TraceDomain.lean) gives `canonical_tests`, [Envelope.lean](../lean/drafts/ConditionalHeight/Envelope.lean) gives `gain_limit`, and [TraceCriterion.lean](../lean/drafts/ConditionalHeight/TraceCriterion.lean) gives `height_iff_arithmetic` in logarithmic form and `height_iff_product` with the exact products. [Tests](../tests/test_height_traces.py) check the algebra at both roots and the cases of the table.

### E8.16 A necessary condition for failure

**[Plain statement: E8.16](../ai/E8.16.md)** · Derived

A failure of H forces a small product of the two neighbors after retaining at most two copies of each prime on each side.

**Proof idea:**

Let $F(d)=\prod_{p\mid d}p^{\min(2,v_p(d))}$. Keep only positive contributions from exponents above two, retaining the extra subtraction at three. By E8.12 each prime power lies on one side, even when two divides both neighbors. Summing and using $129\log2<90$ gives [the necessary condition](../docs/research/height-range.md#a-sufficient-inequality)
$2^{129}3^{21}(F(k-2)F(k+2))^7<k^4$.

[Capped.lean](../lean/drafts/ConditionalHeight/Capped.lean) gives `failure_charge` and `bound_of_charge`.

### E8.17 A finite interval search

**[Plain statement: E8.17](../ai/E8.17.md)** · Computed

No pair survives the relaxed bound from E8.16 in the 47 bands covering $2^{53}<k\le2^{100}$.

**Finite check:**

In each interval at least one charge must be at most the integer search limit. Check both orientations. One method generates the repeated prime powers and the remaining squarefree factor, then uses trial division on the opposite side. The other starts from the capped product, extends the squared factors and uses a greatest common divisor with a squared primorial. Both methods examined 2,362,158 oriented cases, with the same counts per band. [The exact replay](../docs/research/height-range.md#finite-computation) keeps even the cases excluded by the condition at three. This is finite evidence only.

[Script](../scripts/geometry/height_range.py) · [Controls](../tests/test_height_range.py). There is no Lean certificate for the enumeration.

### E8.18 What ordinary abc gives

**[Plain statement: E8.18](../ai/E8.18.md)** · Derived under ordinary abc

Under ordinary integer abc, at most finitely many traces can violate H, uniformly over every exponent assignment.

**Proof idea:**

Choose one positive witness $K$ at exponent $3/2$ and reduce $(k-2)+4=k+2$ by the common divisor. The radical of that triple is at most twice $F(k-2)F(k+2)$. Combining the abc inequality with E8.16 gives [the bound](../docs/research/height-range.md#how-much-an-abc-bound-would-supply) $2^{338}3^{63}k^2<K^{14}$ at every failing trace. A numerical bound $K\le2^{38}$ would suffice using E8.12 alone. This extra size assumption is separate from ordinary abc.

[AbcTrace.lean](../lean/drafts/ConditionalHeight/AbcTrace.lean) gives `finite_failing_traces` with explicit `Brocard.AbcBound`, `abc_failure` and `height_of_small_constant`.

### E8.19 A normalized jet from finite extensions

**[Plain statement: E8.19](../ai/E8.19.md)** · Derived

A compatible sequence of finite-extension estimates supplies a jet with value one at the prime.

**Proof idea:**

In each finite extension write an integral element as a uniformizer power times a unit polynomial. Differentiate this polynomial expression and divide by the corresponding derivative for $p$. Division by the Eisenstein polynomial gives integral additive errors and product errors divisible by the product. At the next level a unit multiplier matches the earlier operator on the uniformizer. The two operators then agree modulo each argument. [Krasner’s lemma and a tower of finite extensions](../docs/research/height-jets.md) let us take the first value of each argument. These choices preserve both error estimates and $Dp=1$.

[JetTower.lean](../lean/drafts/ConditionalHeight/JetTower.lean) is **partial**. `JetTower.exists_jet` and `normalized_of_towers` cover the scaling and gluing step. The finite-level input remains a written construction.

### E8.20 All admissible assignments

**[Plain statement: E8.20](../ai/E8.20.md)** · Derived

With normalized jets, all the local tests hold exactly when four does not divide the trace, $N$ divides $A(k)$ and every simple prime of $A(k)$ occurs in $N$. E8.19 supplies those jets, so H is equivalent to (T).

**Proof idea:**

The necessary conditions come from E8.15. Lowering a positive exponent to another positive exponent preserves both estimates with the same sign. A starting exponent at least two gives an integral derivative, so zero also works. This proves [the characterization](../docs/research/height-jets.md#consequence-for-h) without a cutoff or any extra condition at 3. E8.1 independently establishes the global inequality.

[Assignments.lean](../lean/drafts/ConditionalHeight/Assignments.lean) gives `tests_iff` with J₁ explicit. [Normalized.lean](../lean/drafts/ConditionalHeight/Normalized.lean) gives `tests_iff_from_source`, `height_iff_arithmetic_from_source` and `height_iff_product_from_source` using the separate external witness.

### E8.21 The final classification

**[Plain statement: E8.21](../ai/E8.21.md)** · Derived, checked in the isolated build

The natural solutions of $n!+1=m^2$ are exactly $(4,5),(5,11)$ and $(7,71)$.

**[Proof idea: applying E8.1](../docs/research/height-verification.md#what-was-checked)**

E8.1 supplies H for all eligible traces and assignments. In particular a solution
with $n\ge100\thinspace000$ gives a trace for which E8.5 bounds the logarithm of $n!/4$
by its prime cost plus 72. E8.7 gives a strict inequality in the opposite
direction. Applying E8, which incorporates this exclusion and P4, proves
the pair classification and then the equality of the two sets of indices.
The proof uses the checked spectral estimate. It needs no abc hypothesis.

[SourceClassification.lean](../lean/drafts/ConditionalHeight/SourceClassification.lean)
gives `pairs_from_source` and `conjecture_from_source`. The latter has type
`Brocard.Conjecture`.

## A second deduction from the trace inequality

### E8.22 The integer bound at one trace

**[Plain statement](../ai/E8.22.md)** · Lean 4.36.0 isolated check, registry status `heuristic`

If $N\ge2^{68}$ and $m^2=4N+1$, the product inequality at $2m$ forces
$N<D(N)=2^b R(N)^7 S(N)^4$. Here $R$ multiplies the distinct primes
dividing $N$ and $S$ multiplies those occurring exactly once. Take $b=85$
when the exponent of two in $N$ is even and $b=92$ otherwise.

**[Proof idea](../docs/research/trace-classification.md#e822-why-the-exponent-changes)**

At $k=2m$ the discriminant is $16N$. The numbers $k-2$ and $k+2$ have
exponents $2$ and $v_2(N)+2$ at two. The rule in E8.15 keeps $4N$ in the
even case and $N$ in the odd case. In the first case two was already
repeated, so neither prime product changes. The extra factor four saves
seven powers of two after taking logarithms and dividing by two.
E8.10 leaves a strict margin of $1/200$ in the logarithms.

[Quarter.lean](../lean/drafts/TraceClassification/Quarter.lean) gives
`canonical_cases`, `log_margin` and `quarter_lt_threshold` in
`Brocard.Draft.TraceClassification`.

### E8.23 The three pairs from the trace inequality

**[Plain statement](../ai/E8.23.md)** · Lean 4.36.0 isolated check, registry status `heuristic`

Any solution $n!+1=m^2$ with $n\ge100\,000$ would violate (T) at the
eligible trace $2m$. Under (T) the natural pairs are exactly $(4,5)$,
$(5,11)$ and $(7,71)$.

**[Proof idea](../docs/research/trace-classification.md#e823-from-one-trace-to-all-natural-pairs)**

Take $N=n!/4$. E8.6 gives the size and prime exponents required for (T).
E8.7 gives $D(N)<N$ since $92\log 2<72$. This contradicts E8.22 at
the doubled root. P4 covers the other indices, including zero, and P1
supplies the witnesses when projecting to the index set. The separate
specialization uses the same proof of H as E8.21 via the forward direction
of E8.15. No normalized jet, abc or announcement hypothesis is needed.

[Factorial.lean](../lean/drafts/TraceClassification/Factorial.lean) gives
`candidate_breaks_trace`.
[Classification.lean](../lean/drafts/TraceClassification/Classification.lean)
gives `pairs_of_product` and `conjecture_of_product`.
[Source.lean](../lean/drafts/TraceClassification/Source.lean) gives
`pairs_via_trace` and `conjecture_from_trace`.

## Review scope

Independent AI referees checked the local argument, factorial estimate,
two source comparisons and conditional deduction. A further reviewer
compared the [port](../lean/patches/README.md) with the pinned source,
checked the imports, inspected the use of the cyclic result and read the
build and audit output. Other reviews covered the source fingerprints,
the arithmetic criterion and the statement comparison. These reviews did not independently rederive the
upstream spectral theory. The [verification record](../docs/research/height-verification.md)
covers the machine checks. The project reserves `formalized` for its
default registered Lean workflow. The
[separate record for E8.22–23](../docs/research/trace-classification.md)
covers their paper review, build, literal targets and dependencies.
