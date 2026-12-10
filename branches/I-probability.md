# I Probability models and sampling

What "the probability that n solves n! + 1 = m²" can mean. For a fixed n the equation is
either true or false; every probability here belongs to a stated random experiment.
Claim statuses are in [INDEX.md](../INDEX.md).

## I1 Sampling actual integers

These probabilities are exact: they describe a random draw of n or m, not any uncertainty
about whether a given n works.

### I1.1 Roots and indices correspond

Plain statement: if N! + 1 ≤ Y² < (N+1)! + 1, then summing any weight over the successful roots up to Y
equals summing it at the roots of the successful indices up to N.

Proof idea: each successful index has one root, and distinct indices have distinct roots.

Lean: `Brocard.Sampling.weight_transport`.

### I1.2 One per dyadic bin

Plain statement: two solutions whose roots both lie in [Y, 2Y) have the same root.

Proof idea: the next factorial at least multiplies the root by 2.

Lean: `Brocard.Sampling.dyadic_root_unique`.

### I1.3 Telescoping law

Plain statement: giving n the mass 1/(n(n+1)), the indices 4, 5, 7 carry total 17/168 and the roots
5, 11, 71 carry 11557/281160.

Proof idea: add three fractions.

Lean: `Brocard.Sampling.known_tel_masses`. `telWeight_partial` in the
same file gives the total mass 1 − 1/(K+1) up to K.

### I1.4–I1.6 (heuristic)

- I1.4 (unreviewed): a uniform n up to X is a solution with probability B(X)/X, which tends to 0 by the
  published counting bound. Through 10 it is 3/10; a uniform root up to 2000 gives 3/2000.
- I1.5 (unreviewed): under the telescoping law the success probability lies in
  [17/168, 17/168 + 1/(K+1)] for any complete search to K.
- I1.6 (unreviewed): under logarithmic sampling it decays like a constant over log X.

## I2 Random-dilation models

Around n!, move the position of √n! at random while keeping the cell that decides "square
or not". Two cell widths give two models; neither is a statement about the true n.

### I2.1 The cell holds only the target

Plain statement: if Q > 0 divides F and m² − 1, and 2·|m² − F − 1| ≤ Q, then m² = F + 1.

Proof idea: a multiple of Q smaller than Q in size is zero.

Lean: `Brocard.Dilation.cell_recovers_hit`.

### I2.2 Width in root coordinates

Plain statement: (√(F+1+Q/2) − √(F+1−Q/2))·(√(F+1+Q/2) + √(F+1−Q/2)) = Q, for Q ≥ 0 and F+1 ≥ Q/2.

Proof idea: difference of squares.

Lean: `Brocard.Dilation.sqrt_cell_width`.

### I2.3 Scaled cells

Plain statement: if d ≥ 1/2 and q ≥ 2 then q²·d > 3/2.

Proof idea: q² ≥ 4.

Lean: `Brocard.Dilation.scaled_cell_separation`.

### I2.4–I2.6 (heuristic)

- I2.4 (unreviewed): the model chance at n is about 1/(2√n!) (square spacing) or 2^π(n)/√n! (also
  keeping the congruences at primes up to n). Indices behave independently except the
  pairs q² − 1, q², whose factorials differ by a square.
- I2.5 (unreviewed): looking forward from n = 7, the models give any later hit 0.37% or 11.57%. Almost
  all of it sits on indices already excluded.
- I2.6 (unreviewed): beyond 10¹⁵ both tails are below 10^(−7.27·10¹⁵). This is the models'
  extrapolation, not a measure of confidence in the conjecture.

| n | spacing | factorial primes |
| --- | --- | --- |
| 10 | 2.62e-4 | 8.40e-3 |
| 20 | 3.21e-10 | 1.64e-7 |
| 50 | 2.87e-33 | 1.88e-28 |

## I3 Sampling that keeps small primes

- I3.1 (heuristic): sampling integers ≡ 1 mod the small primes near n! + 1 gives squares
  with probability close to 2^π(n)/√n!, matching the second model.

### I3.2 Wilson reduces to a constant

Plain statement: for a prime p with j + k + 1 = p: k! + 1 is a square mod p exactly when
j!·(j! − (−1)^j) is.

Proof idea: Wilson's theorem expresses k! through j!; multiply by the square j!².

Lean: `Brocard.LocalProbability.wilson_square_iff`.

### I3.3 Offsets 2 and 3

Plain statement: for a prime p ≥ 3, (p−2)! + 1 is a square mod p exactly when (p−3)! + 1 is.

Proof idea: the two constants differ by a square factor.

Lean: `Brocard.LocalProbability.same_neighbor_sign`.

### I3.4 Three neighbors

Plain statement: for a prime p ≥ 8, at least one of (p−4)! + 1, (p−6)! + 1, (p−8)! + 1 is a
square mod p.

Proof idea: the constants are 42, 30, 35 up to squares, and their product is 210².

Lean: `Brocard.LocalProbability.one_of_three_neighbors`.

### I3.5 (heuristic)

For a random large prime p, the tests at n = p − 1, …, p − D behave like fair coins on a
basis of squareclasses, not like independent tests: all eight offsets survive with density
1/32, not 1/128. Counts for primes to 10⁶ agree; the theorem rests on the prime number
theorem in progressions.

## I4 Random coprime splits of n!/4

### I4.1 Plateau

Plain statement: let n ≥ 4, n! = 4uv with u < v coprime. If v − u ≤ n then v − u = 1.

Proof idea: any prime of v − u up to n divides uv, and the difference is coprime to uv.

Lean: `Brocard.PrimePartition.rough_plateau`.

### I4.2 No persistence

Plain statement: if r ≥ 1, r ≠ s and rs + 1 < a, then a·r and (a+1)·s differ by more than 1.

Proof idea: unequal multipliers shift one side by at least a.

Lean: `Brocard.PrimePartition.persistent_exclusion`.

### I4.3 Moments

Plain statement: for a sum of independent fair signed weights shifted by z, the fourth moment is
z⁴ + 6z²V + 3V² − 2Σaᵢ⁴, where V = Σaᵢ².

Proof idea: induction on the list of weights.

Lean: `Brocard.PrimePartition.sign_fourth`. `sign_second` gives
the second moment z² + V.

### I4.4–I4.9 Random split law and its limits

For uniformly chosen ordered coprime splits, log(v/u)/n converges in mean square
to the independent-sign series Σₚ εₚ log(p)/(p−1). With the same prime signs
across n, convergence also holds almost surely. Its density is strictly positive,
analytic and non-Gaussian (I4.4). The exact common-sign mean-square error is
asymptotic to (log(2π)−γ) log(n)/n (I4.6).

I4.7 proves a uniform local law for positive widths tending to zero more slowly
than log(n)/√n. I4.9 proves why such a law cannot reach the unit-gap
scale: each factor assignment already has mass 2^−π(n), whereas the relevant
window is much narrower. The plateau window |v−u|≤n has probability exactly
2^(1−π(n)) times the indicator that n!+1 is a square.

I4.5 reproduces exact counts for every 4≤n≤64 by two integer methods. I4.8
certifies moment enclosures with two independent arithmetic implementations.
The older floating-point estimate f(0)≈0.32086 is not certified by this run
and is not part of the promoted claim. The previously reported counts through
100 and selected indices through 150 are also outside the reproduced range.

[Statements, proofs and certificates](I4-random-coprime-splits.md)

[Completed research handoff, continuation drafts and archived certificates](../docs/research-I4-final.md).

## I5 Exact exclusions

I5.1 (computed): fourteen witness primes cover every index $10^{15}<n\le10^{15}+10000$.
The original generator and an independent Jacobi/trial-division verifier agree on the interval.
An exhaustive subset check finds a cover of twelve among the fourteen supplied primes.
The earlier interval ending at $10^{15}$ has the separate P2 evidence status.
[Certificate, second method and reproduction](B-witness-scales.md#finite-checks)

[Independent Wilson character patterns](I-wilson-blocks.md)
