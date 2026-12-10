# Exact checks of the fixed-degree gcd-gap construction

Claim **J8.7**, run on 2026-12-09 using Python 3.14.6. The source checkout
started at `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`; the scripts and outputs
are committed together on `research/abc-radical-gap-profile`.

## Reproduction

From the repository root:

```sh
python3 scripts/generalized/gcd_gap_frontier.py --limit 300 \
  --extra 500 1000 2000 --output docs/computations/gcd-gap-frontier
```

The scripts use the Python standard library. The optional figure script below
uses Matplotlib; it does not participate in any numerical acceptance condition.

## Range and exact result

| Parameter | Values |
| --- | --- |
| Factorial indices | Every integer from 2 through 300; also 500, 1000 and 2000 |
| Fixed degrees | 2, 3, 4, 5, 8 |
| Rational parameters | 0, 1/4, 1/2, 3/4, 1 |
| Constructions compared | 7,550 |
| Signed gaps checked | 15,100 |
| Additional exhaustive root checks | Every integer 1 through 4096, degrees 2 through 12: 45,056 cases |

Both implementations produce the same 14 integer fields for every construction:
the parameters, factorial, prescribed divisor, quotient, root, and the two bases,
gaps and actual gcds. The exact stream has SHA-256

```text
ff80abc885662d1e427abffa1e230af44289f09eba68a41629644c50ef9b6f2b
```

Serialization is specified in [summary.json](summary.json): each integer is
lowercase hexadecimal, fields are separated by `|` in the stated order, and
each record ends in a newline. Hexadecimal avoids Python's decimal integer
string-length limit. The per-record hashes in [profiles.csv](profiles.csv)
identify the full integer values without storing thousands of very large
factorials and powers repeatedly.

## Independence and certificates

The primary [driver](../../../scripts/generalized/gcd_gap_frontier.py) uses
`math.factorial`, a prime sieve, Legendre's formula, descending integer Newton
roots, and `math.gcd`. The
[reference implementation](../../../scripts/generalized/gcd_gap_reference.py)
uses an iterated product, trial-factorization of each individual factor,
binary-search roots, and the Euclidean gcd algorithm. It imports no primary
implementation function. A separate subagent wrote it before reviewing the
driver. Both methods use the same mathematical definition of the construction.

After comparing full integers, the driver verifies:

- $h^k\mid n!$ and the strict root bracket $t^k<n!/h^k<(t+1)^k$.
- $m_-=ht$, $m_+=h(t+1)$, positivity of both gaps, and their exact signs.
- Each actual gcd is divisible by $h^k$ and divides both endpoints and the gap.
- The lower rounding bound in entirely integer form,
  $D_-^k\le k^k h^k(n!)^{k-1}$.
- The upper rounding bound in entirely integer form,
  $D_+^k\le(k2^{k-1})^k h^k(n!)^{k-1}$.

The root routine is additionally compared against direct enumeration over the
complete small domain in the table. No factorization of a large gap is required.

## Interpreting the finite diagnostics

The CSV logarithms use Python's `math.log`. They are approximate descriptive
values, not acceptance conditions. In particular, the limiting abc boundary
is not asserted to bound every finite point.

The prescribed parameter can differ visibly from the actual gcd exponent at
moderate indices, because each prime valuation is rounded. For squares at
$n=2000$, the upper construction gives:

| Prescribed parameter | Actual $\log g/\log(n!)$ | Actual $\log D/\log(n!)$ | Limiting target for the gap |
| ---: | ---: | ---: | ---: |
| 0 | 0.001527 | 0.499953 | 0.500000 |
| 1/4 | 0.174403 | 0.586775 | 0.625000 |
| 1/2 | 0.397811 | 0.698529 | 0.750000 |
| 3/4 | 0.620093 | 0.809896 | 0.875000 |
| 1 | 0.897142 | 0.948572 | 1.000000 |

The actual gcd can also exceed the prescribed $h^k$: at $n=12$, $k=2$,
parameter $1/2$, one has $h^k=144$ but the upper gcd is $82944$. The proofs
and implementations retain the actual gcd throughout.

The range establishes finite construction identities. The infinite conclusions
come from the [written proofs](../../../branches/J-gcd-gap-frontier.md), their
independent reviews, and the separately described Lean lower bounds.

## Figure

![Limiting gcd-gap region and radical-budget minima](gcd_gap_profiles.svg)

The left panel shows the limiting region for squares and the five finite upper
constructions at $n=2000$. The right panel shows the conditional minimum-gap
exponents for several fixed degrees. The open endpoint at radical parameter
zero is excluded from the exact-budget theorem.

To reproduce the SVG and PNG using an environment with Matplotlib:

```sh
python3 docs/computations/gcd-gap-frontier/render_figure.py
```
