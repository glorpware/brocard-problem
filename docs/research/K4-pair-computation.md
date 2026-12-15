# K4.17: certified adjacent-factorial proximity counts

Computed on 9 December 2026. This is a finite computation, with no inference
to a Brocard exclusion. The analytic input is the K4.7 profile;
the quantitative K4.10 theorem is not needed to certify the counts.

## Exact question and index convention

For integer bases $b\in\lbrace2,3\rbrace$, use the same eight exact rational
tolerances as K4.4:

$$
1/10000,\quad1/1000,\quad1/100,\quad1/20,\quad
1/10,\quad1/4,\quad1/2,\quad3/4.
$$

Write

$$
E_b(n,d)\iff\exists j\in\mathbb Z_{\ge0}:
|b^j-n!|\le d\thinspace n!.
$$

The new event at starting index $n$ is

$$
E_b(n,d)\ \text{and}\ E_b(n+1,d).
$$

Each factorial has its own relative window and its own exponent. The count
through horizon $N$ includes all starting indices $1\le n\le N$;
therefore the computation evaluates factorial indices through $N+1$.
These are adjacent factorials in one base, distinct from K4.4's intersection
of two different bases at the same factorial index.

## Certified result

Both interval methods agree on all **16,000,000 adjacent indicators** for
$1\le n\le1,000,000$. Their **16,000,016 marginal comparisons** include
the extra factorial at index 1,000,001. No disagreement or unresolved case
occurred. The complete run used Python 3.14.6 and took about two minutes.

At tolerance $d=1/10$:

| Last starting index $N$ | Last factorial index | Base 2 adjacent pairs | Base 3 adjacent pairs |
| ---: | ---: | ---: | ---: |
| 1,000 | 1,001 | 75 | 28 |
| 10,000 | 10,001 | 943 | 340 |
| 100,000 | 100,001 | 7,699 | 3,114 |
| 1,000,000 | 1,000,001 | **77,276** | **28,819** |

The complete tolerance grid at one million is:

| Tolerance | Base 2 adjacent pairs | Base 3 adjacent pairs |
| ---: | ---: | ---: |
| 1/10000 | 1 | 0 |
| 1/1000 | 3 | 1 |
| 1/100 | 590 | 246 |
| 1/20 | 17,007 | 7,070 |
| 1/10 | 77,276 | 28,819 |
| 1/4 | 537,466 | 194,052 |
| 1/2 | 1,000,000 | 1,000,000 |
| 3/4 | 1,000,000 | 1,000,000 |

The [JSON certificate](../data/k4-pairs-1000000.json) records 134 distinct
horizons: the four previous cutoffs and the exact integer grids

$$
\left\lfloor 2^{18}(1+k/64)\right\rfloor,
\qquad
\left\lfloor 3^{11}(1+2k/64)\right\rfloor,
\qquad 0\le k\le64.
$$

The grids span one full horizon-phase cycle for each base. The driver
constructs these integers using integer arithmetic, with no floating-point
choice of an endpoint.

Both complete adjacent-event streams have SHA-256:

```text
300a7392ba49d3aed8dded27c6adb32d2e1c5d25fd72eddbf94af326decaf8ea
```

The marginal streams through index 1,000,001 both have SHA-256:

```text
ed2b05d6ffe3d67e7310ae64350b2040a32f1ccac8c28fbaf0c48a73fc136415
```

Each stream uses one unsigned 16-bit little-endian word per index. Its bit
$8i+j$ records base index $i$ and tolerance index $j$, in the declared
order. In the pair stream a bit is set precisely when both events hold.

## Methods and trust boundary

The K4.4 implementations [k4_cumulative.py](../../scripts/gamma/k4_cumulative.py)
and [k4_stirling.py](../../scripts/gamma/k4_stirling.py) decide every marginal
event independently. Their interval proofs, exact endpoint predicates, and
shared reliance on Python's correctly rounded Decimal logarithm are detailed
in the [K4.4 computation note](K4-computation.md). The enclosure arguments
apply at the additional index 1,000,001 without a change of precision or formula.

The [driver](../../scripts/gamma/k4_pairs_verify.py) keeps the preceding mask
from each method separately. Method A forms its pair mask by bitwise
intersection. Method B uses Boolean conjunction for each bit and accumulates
its own counts. Every marginal mask and every pair mask is compared before
hashing. Equal final totals alone are not the agreement criterion.

There are eight exact integer fallbacks, exactly the same small-index cases
as in K4.4. The cumulative interval at the final factorial has natural-log
width $1.000002\times10^{-26}$; the largest direct Stirling interval has
width $1.763523473341144\times10^{-22}$. There are no probabilistic
decisions and no unresolved boundary intervals.

The full run checks the exact integer oracle through starting index 256.
The [focused tests](../../tests/test_k4_pairs.py) extend direct pair-count
and complete-stream comparison through starting index 500, using exact
factorials and integer powers. A separate horizon-one test has explicit
expected results for $(1!,2!)$, guarding against omission of the last
factorial or a shift in the starting-index convention. The tests also check
the exact snapshot grid and rejection of out-of-range input.

A third method, [k4_integer.py](../../scripts/gamma/k4_integer.py), uses
integers only: no logarithm, no Decimal and no floating point. It is described
in the [K4.4 computation note](K4-computation.md), "Method C". It forms the
adjacent events from its own marginal masks and reproduces the pair counts and
the pair-stream digest at all 134 horizons, and the digest of the marginal
stream through index 1,000,001. The counts therefore do not rest on the Decimal
logarithm that the two interval methods share.

The JSON records the hashes of all four scripts used by the driver, keyed by
path. This is a finite certificate within the documented arithmetic trust
boundary, not a Lean-kernel proof of the computation or of an asymptotic law.

## Finite counts and the limiting profile

![Certified adjacent counts compared with the limiting profiles](figures/K4-certified-adjacent-pairs.png)

The points are the certified counts at retained horizons in
$[2^{18},2^{19}]$ and $[3^{11},3^{12}]$, divided by their respective
horizons. The solid curves are the K4.7 limiting profiles at tolerance 1/10.
The [rendering script](plot_k4_pairs.py) uses 1,024 Fourier modes and
ordinary floating-point plotting. Its analytic Fourier truncation bound is
below $1.7\times10^{-8}$ in absolute proportion for either base; this
bound excludes rounding and rendering error.

The points certify finite counts. Their visual comparison with the profile
does not supply a numerical value for an unspecified constant in K4.10.
Matplotlib is optional and is used only for the figure.

## Reproduction

```sh
python3 scripts/restore_db.py
uv sync --frozen
uv run python -I scripts/gamma/k4_pairs_verify.py --through 1000000 --output docs/data/k4-pairs-1000000.json
uv run python -I scripts/gamma/k4_integer.py
uv run pytest -q tests/test_k4_pairs.py tests/test_k4_integer.py
python3 docs/research/plot_k4_pairs.py
```

The first two commands are needed once in a fresh checkout. The driver takes
about two minutes. The last command requires a Python environment
with Matplotlib, which is not a project dependency; see
[figures/README.md](figures/README.md).
