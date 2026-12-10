# V — Diophantine equations around the factorial

**Exploration finalized (2026-12-10).** See the [final handoff](../docs/research/V-final-handoff.md)
for the complete claim inventory, verification boundaries, replay results and next
research targets. [Normalized replay data](../docs/data/v-followup-results.json).

**Third investigation (2026-12-10):** [V-recursive-descent](V-recursive-descent.md)
adds an Eisenstein norm-power tower (finite cubic classification through 10000),
an explicit elementary small-conductor support test, coprime factor-pair and
published divisor-gap deductions, square shifts through 100000, and a tighter
entropy–radical threshold bracket. Three exact scans are registered as computed;
eight written deductions await independent review. The standalone Lean draft
is not built.

**Follow-up (2026-12-10):** [V-deepening](V-deepening.md) develops eight new
candidate deductions on small Pell conductors, square-shift scale, the entropy–radical
functional and cubic exceptional mass, plus a two-method cubic sieve through
5000 (continuous exclusion through 4343). The written deductions await
independent review; the standalone Lean draft is not built.

A Brown index satisfies $n!=m^2-1$. There are three quantities one can
vary independently. Change the way the factorial is factored, replace its
unit shift by signed factorials, or replace the two squares by other powers.
A fourth variation gives repeated letters to the permutation count $n!$.
Only the first approach below gives a new necessary condition for a Brown
index itself. The other three measure how much the answer depends on the
unit shift, the exponent, and the factorial's prime powers.

| Question | Conclusion in this branch | Scope of evidence |
| --- | --- | --- |
| [V1. What does a central binomial coefficient remember?](V-carry-orders.md) | A Brown unit would have to be fundamental in the binomial order. Almost all intermediate orders also force this. | The binomial result holds through $10^7$ and separately for all sufficiently large $n$. The intervening range is unspecified. The intermediate-order claim is asymptotic. |
| [V2. Which signed factorial pairs can be powers?](V-factorial-shifts.md) | For $k>j\ge2$, exactly four values of $k!\pm j!$ are powerful, three are perfect powers. Signed triple squares reduce to two square shifts and two isolated solutions. | Explicit prime estimates above a cutoff in the smallest index, plus two independent finite computations below it. |
| [V3. Do repeated letters change the obstruction?](V-combinatorics.md) | Large multinomials of exponential size cannot be one above a perfect power. One below a power leaves only exponents 2 and 4. Ordinary abc gives a uniform power gap in specified ranges. | Unconditional residue-class argument, a separate conditional theorem, and both signs checked for 13,889 balanced coefficients indexed by $(q,r)$. |
| [V4. Can the two bases vary in a cubic analogue?](V-power-differences.md) | With positive bases and unrestricted gcd, only $2!=1^3+1^3$ through 10000 and no differences, using [recursive descent](V-recursive-descent.md). | The initial two systems and later recursive sieve use two computational paths; the newer written descent awaits independent review. The conclusion is finite. |

## What changes for the original equation?

Let $h=\lfloor n/2\rfloor$ and $B=n!/(h!)^2$. The genuine arithmetic
gain in V1 is that the primes dividing $B$ account for a limiting fraction
$\log 2$ of $\log(n!)$ when each is credited with its entire factorial
power. The fraction needed to exclude doubling is $1/2$ up to a vanishing
error. For the squarefree kernel $D$ of $n!$ the same fraction tends to
exactly $1/2$. This explains both the strict margin in the binomial order
and the difficulty transferring it to the larger order $\mathbb Z[\sqrt D]$.

For $n=7$ the obstruction is visible without any asymptotics. The second
coordinate in the binomial order is $3!=6$. In the squarefree order the
same element is a square of another unit. Thus one cannot conclude from
V1 that the original [Pell index in A6](A-arithmetic.md) is always one.
One practical direction is to seek certified solutions of $x^2-By^2=1$
with $0<y<h!$ without evaluating the entire regulator. Such a witness
proves exclusion when the support test V1.5 passes. A modular solution
alone does not provide it.

## Limits of the other three arguments

- In V2 setting $j=1$ removes every prime in the initial upper-half band.
  That is precisely where the original Brocard problem reappears. For
  three factorials, the residual equations $n!+4=m^2$ and $n!+144=m^2$
  still need an unbounded argument for positive square shifts.
  V2.15 checks both through 100000: only the shift 144 at n=7 survives.
- In V3 the logarithmic mass argument reaches equality for a fourth power.
  The abc result for seven or more equal parts uses a strictly smaller
  radical than the square threshold. It gives no effective last index.
  For the six-letter case the limiting radical exponent is above $1/2$.
- In V4 the first system has more equations than variables asymptotically.
  Dependencies between rows can defeat counting. Even full rank leaves a
  trivial square class. Applying the same question to a second factorization
  removes that class in the finite computation. A uniform proof would still
  need control of the ranks or of the smallest possible linear factor.

## Evidence and reproduction

At the first research commit, the [generated index](../INDEX.md) and
[claims database](../claims.sql) recorded seven Lean theorems, eighteen reviewed
written arguments and five finite computations. The completed V branch contains
55 records: seven formalized, eighteen derived, nine computed and twenty-one
heuristic (including organizing records). No later written proof was promoted. Reviews were by other AI agents. No human review or
literature priority is claimed. V3.4, the sharp boundary argument in V3.5
and V3.10 use ordinary integer abc. V3.10 factors the general inequality
out of the existing Lean proof of E1.2, whose statement is unchanged.
None of V1–V4 uses the announced explicit inequalities.

The following were the first-round reproduction commands, to run from the root
with the project's pinned dependencies and Lean toolchain. For the later rounds
and final replay, use the commands in the [final handoff](../docs/research/V-final-handoff.md).
The carry check uses integer enclosures with arrays linear in the specified
limit. The initial cubic search needs both commands.

```sh
uv run python scripts/v_carry_mass.py --limit 10000000
uv run python scripts/v_factorial_shifts.py
uv run python scripts/v_combinatorics.py
uv run python scripts/v_power_differences.py
uv run python scripts/v_cubic_lift.py
uv run pytest -q
uv run ruff check
uv run ruff format --check
uv run mypy
python3 -I scripts/check.py
uv run claims lean-verify
(cd lean && lake env lean AuditAll.lean)
```

At the first research commit `6d6b50e` on 2026-12-10 the full project built
with Lean 4.24.0 and the pinned Mathlib. The claim audit covered 293 declarations. The all-module audit
covered 2,292 declarations in 294 modules, including 710 private declarations.
There were no direct project axioms. The only transitive axioms were
`propext`, `Quot.sound` and `Classical.choice`. All 289 tests passed.
