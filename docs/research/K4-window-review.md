# Independent review of K4.8: the exact logarithmic window

**Verdict: passed.** Independent mathematical and source review by ChatGPT,
9 December 2026. No change to the statement or proof is required.

## Reviewed artifact and exact scope

- Source: [RelativePowerWindow.lean](../../lean/Brocard/Gamma/RelativePowerWindow.lean).
- Declaration: `Brocard.FactorialPhase.relative_power_window_iff`.
- Source SHA-256:
  `18a2abe9fa8d1a2dd18437a4aa7736f5b13cb3fa2127a860dac69e1dcd51160c`.
- Git blob SHA-1 of the reviewed, uncommitted file:
  `13364a28c65eb5474b95b30671962fe1fdcd2d05`.
- Targeted audit source: [AuditK4.lean](../../lean/AuditK4.lean), SHA-256
  `4c55d82549ea82837f6b00b77fde511267a156974c276e7aed89687e437c2553`.

The quantified parameters are real numbers $F,b,d$ satisfying

$$
F>0,\qquad b>1,\qquad 0\le d<1,
$$

and a natural-number exponent $j\ge0$. The exact statement is

$$
|b^j-F|\le dF
\quad\Longleftrightarrow\quad
\frac{\log F+\log(1-d)}{\log b}\le j
\le\frac{\log F+\log(1+d)}{\log b}.
$$

The source matches this English statement, including non-strict inequalities
at both endpoints and the coercion of the natural exponent to a real number.
It is a statement for each exponent, not an asymptotic distribution assertion.
Specializing $F$ to a factorial is valid because every factorial is positive.
Neither an abc hypothesis nor an integrality hypothesis on the base is needed.

## Independent proof check

The absolute-value inequality is equivalent to

$$
-dF\le b^j-F\le dF,
$$

and hence to $(1-d)F\le b^j\le(1+d)F$ by elementary rearrangement.
All three quantities are strictly positive: $F>0$, $1-d>0$, $1+d>0$, and
$b^j>0$. Strict monotonicity of the natural logarithm on positive reals makes
the latter pair of inequalities equivalent to

$$
\log F+\log(1-d)\le j\log b
\le\log F+\log(1+d).
$$

Finally, $b>1$ gives $\log b>0$, so division preserves both inequality
directions. Every step is reversible under exactly the recorded hypotheses.

The Lean source carries out those steps. The calls to `Real.log_mul` have
nonzero arguments supplied by the already established positivity facts.
`Real.log_pow` is applied to a natural power, and positivity of $b^j$ is
established before either direction uses logarithm monotonicity. The two
division lemmas receive the positive denominator hypothesis. The final
`nlinarith` steps are polynomial rearrangements; they introduce no analytic
assumption. The source contains no `sorry`, `admit`, project axiom, unsafe
declaration, or numerical decision shortcut.

## Boundary and domain checks

| Case | Review result |
|---|---|
| $d=0$ | Both window endpoints coincide at $\log_bF$. The result says precisely that $F=b^j$. |
| $j=0$ | The power is $1$. The equivalence remains valid, including $F=1$. |
| Equality $b^j=(1-d)F$ or $b^j=(1+d)F$ | Included on both sides because all inequalities are closed. |
| $0<F<1$ | Allowed. The window may lie below zero; the statement still tests the specified natural exponent correctly. It does not assert an exponent exists. |
| Wide windows | There is no assumption that the logarithmic window has length below one. More than one exponent may satisfy the equivalence. |
| $d=1$, $b=1$, or $F=0$ | Excluded. These would remove required logarithm positivity or the positive divisor, so the proof does not silently extend to them. |

The hypothesis $d\ge0$ is explicit and ensures $1+d>0$ as well as a
nonnegative tolerance. Restricting $j$ to natural numbers is accurately
reflected in the source; no claim about negative integral or arbitrary real
exponents is recorded.

## Verification status and its limits

The integration agent reports a successful targeted build with the repository's
pinned Lean 4.24.0 toolchain, followed by the targeted axiom audit. The reported
transitive axioms are exactly `propext`, `Classical.choice`, and `Quot.sound`.
This reviewer inspected the theorem, hypotheses, proof steps and audit command
independently, and did not rerun that compilation.

The repository's promotion gate requires a successful **whole-project** build
and audit. That gate remains pending because the available cache space did not
permit the full build. Accordingly K4.8 may be recorded as **`derived` with
Lean state `draft`**, with the targeted verification evidence attached. This
review does not authorize or support changing its registry status to
`formalized` before the complete gate succeeds.

The theorem proves the exact translation used by the numerical event
predicates. It does not verify Decimal rounding implementations, the Stirling
remainder implementation, the million-index counts, exponential-sum estimates,
equidistribution, shrinking tolerances, or adjacent-index correlation laws.
Those statements require their own recorded evidence.
