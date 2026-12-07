# K Gamma, exponential and logarithm

The factorial is Γ(n+1) and m^k is exp(k log m). These claims say what that viewpoint adds
to n! + p = m^k. Claim statuses are in [INDEX.md](../INDEX.md).

## K1 Logarithmic certificates

### K1.1 Size of the residual

Plain statement: if m > 0 and n! + p = m^k, then k·log m − log Γ(n+1) lies between p/m^k and p/n!.

Proof idea: log t ≤ t − 1, applied to both ratios.

Lean: `Brocard.GammaLog.residual_bounds`.

### K1.2 Integers are isolated

Plain statement: for positive integers A, B: |log B − log A| < log((A+1)/A) exactly when B = A.

Proof idea: the nearest other logarithm is log(A+1).

Lean: `Brocard.GammaLog.integer_log_isolation`. The same file shows
`next_integer_attains_radius`, so the radius cannot be enlarged.

### K1.3 Certificate for the equation

Plain statement: for m > 0 and n! + p > 0, m^k = n! + p exactly when |k·log m − log(Γ(n+1)+p)| is less
than log((Γ(n+1)+p+1)/(Γ(n+1)+p)).

Proof idea: K1.2 with A = n! + p.

Lean: `Brocard.GammaLog.factorial_power_certificate`.

The radius is about 1/n!, which is why numerical work cannot decide the square case for all n (G16).

## K2 Inverting the factorial

### K2.1 One root per cell

Plain statement: for n ≥ 1 and n! ≤ Y ≤ (n+1)!, there is exactly one x in [n+1, n+2] with Γ(x) = Y.

Proof idea: Γ is continuous and strictly increasing there.

Lean: `Brocard.GammaLog.gamma_cell_existsUnique`.

### K2.2 Where the root lies

Plain statement: for n ≥ 2, 0 ≤ u ≤ 1 and Γ(n+1+u) = Y:
(log Y − log n!)/log(n+1) ≤ u ≤ (log Y − log n!)/log n.

Proof idea: log Γ is convex, so its secant slopes are ordered.

Lean: `Brocard.GammaLog.gamma_inverse_cell_bounds`.

### K2.3–K2.6 (heuristic)

- K2.3 (unreviewed): a Lambert W expression gives an interval of width below 0.0301 for the real index,
  so at most one integer can be it.
- K2.4 (unreviewed): adding a fixed h to n! moves the real index by about h/(n!·log n); at n = 50 and
  h = 1 that is about 8.4·10⁻⁶⁶.
- K2.5 (unreviewed): limit laws when the base is random. They depend on the weights chosen.
- K2.6 (unreviewed): an exactly countable example of that dependence.

Numerical tables for K2.3–K2.5 would need the mpmath library; none were computed here.

## K3 Small and smooth shifts

These use the published estimates of J3.5, which were not read.

- K3.1 (unreviewed): for H = |p| ≥ 2, solutions with k ≥ 3 have n below the larger of 6·log H and a
  threshold from the primes of H.
- K3.2 (heuristic, scripts removed 2026-12-07): no n ≤ 4158 makes n! ± 2^1000 a cube or
  higher power.
- K3.3 (unreviewed): with K3.1, no n at all does. This inherits K3.1's status.
- K3.4 (unreviewed): if 2 ≤ |p| ≤ n², some prime of p exceeds n/3.
- K3.5 (unreviewed): shifts with only small primes must grow exponentially in n.
- K3.6 (unreviewed): for n ≥ 8, |p| ≤ n forces |p| to be a prime in (n/2, n].
- K3.7 (heuristic, scripts removed 2026-12-07): the 16 candidates left by that through n =
  100000, none a power.
- K3.8 (unreviewed): so for n ≤ 100000 only 3! + 2 = 2³, 4! + 3 = 3³, 5! + 5 = 5³ (needs K3.6).
- K3.9 (unreviewed): |b^j − n!| is at least the part of n! on the primes of b, from some index on.

## K4 Relative distance to powers of a fixed base

Draw n uniformly and ask whether some b^j lies within d·n! of n!. This is a statement about
relative size; a fixed shift like +1 corresponds to d = 1/n!, far below its reach.

- K4.1 (unreviewed): the limit is min(1, log((1+d)/(1−d))/log b). For b = 2, d = 0.1: 28.95%.
- K4.2 (unreviewed): error O(N^(−1/3)).
- K4.3 (unreviewed): bases 2 and 3 are independent in the limit.
- K4.4 (heuristic, scripts removed 2026-12-07): 289359 of the first million factorials are
  within 10% of a power of 2.

## K5 Consecutive indices

### K5.1 Two ratio pairs

Plain statement: for naturals n ≥ 2 and D > 1: if n·D·(E−1) = (n+1)²·(D−1), then (D, E) is
(n+1, n+2) or ((n+1)², n+3).

Proof idea: D divides (n+1)² and n divides D − 1.

Lean: `Brocard.LogRun.ratio_classification`.

### K5.2 No three in a row

Plain statement: for n ≥ 1, b ≥ 2 and any integer p, the numbers n! + p, (n+1)! + p, (n+2)! + p are not
all powers of b.

Proof idea: for n ≥ 2 their ratios would satisfy K5.1, and neither pair consists of
comparable powers; n = 1 (values 1+p, 2+p, 6+p) is handled directly.

Lean: `Brocard.LogRun.no_three_from_one`. Two in a row happens: 2! + 2 = 2² and
3! + 2 = 2³.

### K5.3 Real analogue

Plain statement: for real x > 0 and D > 1: some shift p gives Γ(x+2)+p = D·(Γ(x+1)+p) and
Γ(x+3)+p = E·(Γ(x+2)+p) exactly when (D−1)(x+1)² = x·D·(E−1), and then
Γ(x+1)+p = x·Γ(x+1)/(D−1).

Proof idea: the Gamma recurrence gives both differences.

Lean: `Brocard.GammaLog.gamma_three_ratios`.

### K5.4 (heuristic)

The divisibility chains T_n | T_(n+1) | T_(n+2) are only p = 0 and one family with n + 2
composite. Checked for every shift with n ≤ 30 by one program.
