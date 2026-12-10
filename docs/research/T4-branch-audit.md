# T4 research selection and branch-scope audit

Research snapshot: 10 December 2026. The base is
`560e24a4f789da5a76ce2b73696b039e8d1effcf` on `main`. The new branch
`research/smooth-neighbour-height-bound` was created remotely at that exact
commit before research changes were made.

## Selected question

The selected finite question is the remaining five-prime, same-side allocation
with three supporting primes on the deep side and two on its neighbour:

\[
 X=2^i3^j q^k,\qquad Y=r^u t^v=X\pm1,
\]

where the five primes are distinct, all are at most the index bound, and
`i >= v_2(n!)-2`, `j >= v_3(n!)`. The investigation keeps both the 2-adic and
3-adic congruences on the same exponent pair `(u,v)`. Its objective is an exact
certificate over a specified prime ceiling, using an analytic upper bound on
the exponents to cover all heights. The selected final prime ceiling is
`100000`; the pilot ceiling was `10000`. The certificate is a reusable finite
method; it is not a uniform theorem over unbounded prime support.

This is explicitly identified as the next case in
[the prescribed-neighbour overview](../prescribed-smooth-neighbours.md).
The earlier results on `main` already exclude:

- all pairs with at most four supporting primes (T1.15);
- the split allocation with at most five supporting primes (T1.20);
- the same-side member `2^i 3^j` against three other primes through `10^8`
  (T1.21);
- every allocation with at most five primes through index 401 (T1.21).

The remaining arrangement is therefore different from the one-variable
moving-prime lattice used in T1.14 and T1.20. In that calculation one base was
fixed at 2 or 3. Here both bases `r,t` vary, and the same two exponents must
satisfy two congruences.

## Remote branches inspected

The connected GitHub branch listing contained the following research heads.
Their local Git snapshots were read without changing those branches. Some
snapshots have shallow history, so this audit does not infer ancestry from a
failed merge-base computation. Scope was checked from the actual files and
head commit messages.

| Branch suffix under `research/` | Head prefix | Recorded topic |
| --- | --- | --- |
| `A6-pell-index-restriction` | `6096bee` | Effective Pell-index boundary and cubic scan |
| `A8-cubic-factor-capacity` | `a69d115` | Cubic tail and factorial-neighbour obstructions |
| `A9-square-cofactor-packing` | `9d85f27` | Square cofactors, local squareclasses, regulator/class relations |
| `B8-weighted-kernel-support` | `25026c7` | Reconstruction of an omitted cofactor from small primes |
| `C5-short-interval-counts` | `1a332cd` | Solution counts and factorial-index gaps |
| `E1-explicit-abc-classification` | `073d6d4` | Explicit abc comparisons and coupled factorial powers |
| `E6-factorial-elliptic-denominators` | `c290297` | Elliptic denominator periods and height bounds |
| `I3-correlated-wilson-windows` | `0beec2f` | Correlated Wilson windows and merged abc/shift work |
| `I4-random-coprime-split-law` | `9237eee` | Random coprime splits, local laws, exact support reconstruction |
| `J7-generalized-integer-shifts` | `23209bf` | Arbitrary integer shifts of factorial powers |
| `N4-factorial-gcd-spectrum` | `e82a157` | Factorial gcd spectra, terminal signatures and CRT bounds |
| `P4-certified-factorial-sieve` | `cbd5af9` | Certified finite Brocard sieve |
| `R1-polynomial-local-blindness` | `b443939` | Polynomial probes and local squareclasses |
| `R3-factorial-root-transport` | `f51d374` | Factorial-root transport and short lifetimes |
| `T-cross-field-connections` | `7161d82` | Initial smooth-neighbour height criterion, Mordell reformulation, group orders |
| `abc-radical-gap-profile` | `ce33805` | J8 varying gaps, gcd/radical budgets, counting and distributions |
| `branch-review-2026-12-10` | `560e24a` | Review branch initially equal to `main` |

The separate `paper-digests` head was `ec78b7b`; it records literature digests.
No open pull request was returned by the GitHub listing at selection time.

The closest named branch is `T-cross-field-connections`, whose inspected
head contains T1.1, T2.1--T2.3 and T3.1. It does not contain the later
T1.13--T1.23 notes already present on `main`. The E1 branch ends its own
extensions at E1.21; its explicit-abc work is not this two-place finite
exponent-lattice certificate. The I4 branch does contain lattice calculations,
but for full-depth prime assignments and random split laws, not this
two-moving-prime smooth-neighbour family.

Thus the selected question was not claimed by the inspected branch contents.
This is a statement about the observable repository snapshot, not about
unpublished work or subsequent changes by another researcher.

## Why this question was selected

The project identifies this precise arrangement as an open obstruction in its
leading smooth-neighbour route. It has a bounded, falsifiable deliverable:
either every relevant exponent lattice exceeds the height box, or an explicit
prime pair and short vector show where that test stops. The finite domain can
be covered completely, and both the discrete logarithms and the lattice
certificate can be checked by exact integer arithmetic.

At index 100 the required depths are 95 at 2 and 48 at 3. Squaring the odd
neighbour gives congruences modulo `2^96` and `3^48`. Their cyclic subgroup
orders are `2^93` and `3^47`; combining the conditions gives a modulus of about
168 bits. This makes a test against a two-dimensional exponent box below
`2^66` at the pilot ceiling, or `2^67` at the final ceiling, computationally
plausible. These size comparisons motivated the
experiment; only the exhaustive output and the separate analytic height
proof establish its result.

The primary implementation is
[`same_side_support_lattice.cpp`](../../scripts/arithmetic/same_side_support_lattice.cpp).
It verifies each logarithm by modular exponentiation, constructs the complete
kernel even when one or both coefficients are nonunits, and checks every
reduced basis against both local congruences and its exact lattice index.
Its startup checks compare low-depth logarithmic conditions with direct
modular exponentiation and test 384 small kernel cases, including zero and
nonunit coefficients, against exhaustive membership and shortest-vector
enumeration. The second implementation is maintained separately and does
not use these logarithm-lifting routines.

Two alternatives were considered. Extending only the previous pure
`2^i3^j` reverse-prime sweep would not address the first unresolved
arrangement. Attempting an unrestricted practical smooth-neighbour height
bound would immediately retain the unresolved growing-prime-support
obligation. The selected finite question addresses a stated missing case
while keeping its remaining limitation explicit.

## Recorded primary run

The final primary run covered all 45,979,255 unordered pairs of the 9,590
primes from 5 through 100000. Every pair passed. The least squared lattice
norm was

```
3219696046921479608431278176991964199487376
```

at the pair `(55457, 80513)`, attained by the signed vector
`(1530719719308339118800, -936265554125579859124)`. The squared box bound was

```
43556142965880123323311949751266331066368
```

The output field `nonunit_pair_count` counts pairs for which the two
logarithmic coefficients and the combined modulus have a common factor
greater than one; it was 15,254,583. These cases were included in the full
kernel construction. The 36 low-depth logarithm pairs were checked at 2,916
signed exponent vectors. The 384 additional linear-kernel cases were
checked at 110,976 integer vectors.

[Canonical primary output](../data/T4-same-side-primary-100000.json)
contains the parameters, minimizing basis, lattice indices and exact
integers. The measured elapsed time was 824.245 seconds, with 764.855 user
CPU seconds and 4.980 system CPU seconds. Timing is not part of the
deterministic certificate. This run used g++ 14.2.0 (Debian 14.2.0-19) and
GMP 6.3.0:

```sh
g++ -std=c++17 -O3 scripts/arithmetic/same_side_support_lattice.cpp -lgmpxx -lgmp -o /tmp/brocard-same-side-lattice
/tmp/brocard-same-side-lattice 100000 100 67
```

This computation establishes the finite lattice assertion. Its use for
consecutive smooth integers additionally requires the analytic exponent
bound, the reduction to the three-versus-two arrangement, and the existing
small-index evidence. Those mathematical dependencies must remain explicit
in the claim record.
