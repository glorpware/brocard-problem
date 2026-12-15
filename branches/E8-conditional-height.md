# E8 · A conditional height proof for Brocard

[Full argument](../docs/research/conditional-height.md) ·
[Source comparison and bibliography](../docs/research/conditional-height-sources.md) ·
[Lean drafts](../lean/drafts/ConditionalHeight) ·
[Exact checks](../scripts/geometry/conditional_height.py)

**Status.** The classification is a reviewed conditional deduction. The external assumption H is [E8.1](#e81-the-height-input). The project keeps [P](../ai/P.md) open. This branch uses neither ordinary abc nor the December announcement. All E8 Lean files are uncompiled drafts in `Brocard.Draft.ConditionalHeight`. Earlier checks of A1.1 and P4 used Lean 4.24.0. No human review is recorded.

The dependency table separates the optional sources from the proof using H. The registry links A1.1 and P4 to P for its definitions. Neither assumes the classification. The local notation $N$ means a positive integer, $e_p=v_p(N)$ its prime exponents, and $W(N)=7\sum_{p\mid N}\log p+4\sum_{e_p=1}\log p$ the weighted prime cost.

| Starting point | Consequence | Where to check |
| --- | --- | --- |
| G, the cyclic source proposition | H via E8.2 | [Source comparison §2](../docs/research/conditional-height-sources.md#2-the-cyclic-source-statement-implies-h) |
| C, the printed inequality and coefficient rules | H via E8.3 | [Source comparison §3](../docs/research/conditional-height-sources.md#3-the-printed-inequality-implies-h) |
| H, E8.4, E8.10 | $\log N\le W(N)+72$ for the consecutive products in E8.5 | [Proof §2](../docs/research/conditional-height.md#2-from-a-trace-to-consecutive-factors) |
| E8.6, E8.10 | Unconditional strict gap E8.7 for $N=n!/4$ | [Proof §§3–4](../docs/research/conditional-height.md#3-a-finite-factorial-inequality) |
| E8.5, E8.7, A1.1 | No solution for $n\ge100\,000$ | E8.8 |
| E8.8 and P4 | Classification under H | E8 |

The precise link to the Beal research is the general height inequality used in its proof. The theorem about three powers requires exponents at least three. A square and primes occurring just once prevent direct use of that theorem or of the 3-fullness criterion. E8.9 supplies a separate replay of the finite range.

## Claim translations

### E8 The classification

**[Plain statement: E8](../ai/E8.md)** · Derived under H

Assuming H, the natural solutions of $n!+1=m^2$ are exactly $(4,5),(5,11)$ and $(7,71)$.

**[Proof idea: §5](../docs/research/conditional-height.md#5-the-finite-range)**

By E8.8 any solution has $n<100\,000$. [P4](../lean/Brocard/Problem/CertifiedSieve.lean#L189) classifies all pairs through that endpoint, including zero. It gives the reverse implication too. Taking the set of first coordinates recovers [the project conjecture](../lean/Brocard/Problem/Statement.lean).

[Lean: Classification.lean](../lean/drafts/ConditionalHeight/Classification.lean) gives `pairs_of_height` and `conjecture_of_height`. The variants `pairs_of_consecutive_bound` and `conjecture_of_consecutive_bound` take just the intermediate inequality (2).

### E8.1 The height input

**[Plain statement: E8.1](../ai/E8.1.md)** · Conjecture in this project

A quadratic unit of trace at least $2^{36}$ that passes all the local tests has total weighted gain at most one third of the logarithm of its trace plus three.

**[Hypothesis: §1](../docs/research/conditional-height.md#1-the-height-input)**

[The exact statement](../docs/research/conditional-height.md#1-the-height-input) quantifies over all prime exponents with finite support and $e_3\ge5$. At each root of $z^2+1=kz$ it tests a value and every allowed approximate derivative, called a jet. For $e_p>0$ one sign must work for all jets. No factorial occurs in the hypothesis. E8.2 and E8.3 give two conditional ways to supply it.

[Lean: Height.lean](../lean/drafts/ConditionalHeight/Height.lean) defines `Height`, `LocalTest`, `Jet`, `J`, `gain` and `cost`. The exponents are encoded by the prime factorization of $N$.

### E8.2 The cyclic statement

**[Plain statement: E8.2](../ai/E8.2.md)** · Derived under G

The cyclic global inequality with its local rules implies H.

**[Proof idea: §2](../docs/research/conditional-height-sources.md#2-the-cyclic-source-statement-implies-h)**

Take a root $t$ and use the two ratios $t,-t$. Their conjugates and inverses lie in a set of size at most four. Unit numerators and denominators make every finite minimum zero. The two ratios let E8.11 average the short and long gains at each embedding, including embeddings at 2. The cyclic budget at parameter 3 contributes less than two beyond the archimedean bound. See [the exact external proposition and substitutions](../docs/research/conditional-height-sources.md#2-the-cyclic-source-statement-implies-h).

[Lean: Cyclic.lean](../lean/drafts/ConditionalHeight/Cyclic.lean) gives `height_of_cyclic` assuming `Global Shape.Local`. It refers to external OAI imports at the pinned revision. They are outside the Brocard dependency graph.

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

Two separate necessary tests through $n=100\,000$, starting at zero, leave exactly $4,5,7$.

**[Finite check: §5](../docs/research/conditional-height.md#finite-check-without-a-proof-assistant)**

One forms its own square tables modulo the 17 moduli from P4. P4 itself uses negative-square witnesses. The other updates a single factorial residue modulo a product of 18 different primes and tests powers. Direct evaluation checks the three roots. Omitting each method’s last modulus leaves an extra index, respectively $53194$ and $83656$. No E8 implication relies on this computation.

Run `python3 -I scripts/geometry/conditional_height.py`. [Script](../scripts/geometry/conditional_height.py) · [Tests](../tests/test_conditional_height.py) · [Details](../docs/research/conditional-height.md#finite-check-without-a-proof-assistant). The [existing Lean result P4](../ai/P4.md) supplies the finite theorem.

### E8.10 Numerical bounds

**[Plain statement: E8.10](../ai/E8.10.md)** · Derived

The logarithms of 2, 3, 5 and 100000 satisfy the rational bounds used in the conditional classification.

**[Proof idea: §4](../docs/research/conditional-height.md#4-the-analytic-comparison)**

Integrate the first two terms of the geometric series for $2/(1-u^2)$ and bound the remainder. Take $u=1/3,1/5,1/9$ to enclose the logarithms of $2,3/2,5/4$. Adding multiples of $\log2$ gives the remaining bounds. The draft uses a second route via the log tangent at powers of $3$ and $5$ divided by nearby powers of $2$ and their reciprocals.

[Lean: LogBounds.lean](../lean/drafts/ConditionalHeight/LogBounds.lean) gives `log_two_bounds`, `log_three_bounds`, `log_five_bounds` and `log_cutoff`.

### E8.11 Opposite signs

**[Plain statement: E8.11](../ai/E8.11.md)** · Derived

Negation exchanges the two tests. The short and long flags give at least the required gain on average, including the separate losses at 3 and at primes of exponent one.

**[Proof idea: §1](../docs/research/conditional-height-sources.md#two-signs)**

Multiplication by $-1$ preserves the jet bound whenever the derivative threshold is at most the value threshold. Raising the two score factors to the eighth power gives $243/4$ and $27/4$. This proves slope bounds of $2/3$ and $4/15$. The source scores average to at least the requested gain. Using the two rational lower slopes gives exactly $7/15$ per unit of usable depth. The shift at 3 and the separate light case then give exactly $g(p,e)$ in the [gain table](../docs/research/conditional-height-sources.md#two-signs).

[Lean: Signs.lean](../lean/drafts/ConditionalHeight/Signs.lean) gives `J.neg`, `rate_lt` and `credit_pair`.

## Review scope

Fresh AI referees reviewed the written local argument, factorial estimate, two source comparisons and complete conditional deduction. Separate static reviews examined the draft interfaces. The reviews did not certify the external inequality or its upstream proof. The claim records contain the scope of each review. No new claim is marked formalized.
