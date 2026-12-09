# K4.4: certified reconstruction of the relative-distance counts

## The finite question

For each integer index $1\le n\le10^6$, integer base $b\in\{2,3\}$ and rational
tolerance $d$, decide the closed event

$$
E_b(n,d):\quad \exists j\in\mathbb Z_{\ge0},\qquad
|b^j-n!|\le d\,n!.
$$

The tolerances, in the order used in every array and digest, are

$$
\frac1{10000},\quad\frac1{1000},\quad\frac1{100},\quad\frac1{20},\quad
\frac1{10},\quad\frac14,\quad\frac12,\quad\frac34.
$$

Counts are recorded at $N=1000,10000,100000,1000000$ for each marginal event and
for $E_2(n,d)\cap E_3(n,d)$. Both algorithms decide each individual event before
their results are compared. Equal totals alone are not the agreement criterion.
This computation is unconditional and finite. It does not establish a limiting
law or exclude an additional solution of the Brocard equation.

## Reconstructed results

On 9 December 2026, both methods agreed on all **16,000,000** marginal event
indicators. Their intersection indicators and independently accumulated counts
also agree. The archived [complete report](../../data/K4_counts_1000000.json)
contains every tolerance at all four cutoffs.

At ten percent, the three legacy counts at one million are reproduced exactly:

| $N$ | Base 2 | Base 3 | Both bases |
|---:|---:|---:|---:|
| 1,000 | 286 | 176 | 45 |
| 10,000 | 2,894 | 1,775 | 507 |
| 100,000 | 29,019 | 18,074 | 5,253 |
| 1,000,000 | **289,359** | **182,010** | **52,876** |

The full tolerance grid at one million is:

| Tolerance $d$ | Base 2 | Base 3 | Both bases |
|---:|---:|---:|---:|
| $1/10000$ | 271 | 182 | 1 |
| $1/1000$ | 2,865 | 1,847 | 4 |
| $1/100$ | 28,843 | 18,261 | 517 |
| $1/20$ | 144,209 | 90,821 | 13,322 |
| $1/10$ | 289,359 | 182,010 | 52,876 |
| $1/4$ | 737,264 | 464,652 | 342,377 |
| $1/2$ | 1,000,000 | 1,000,000 | 1,000,000 |
| $3/4$ | 1,000,000 | 1,000,000 | 1,000,000 |

Both complete event streams have SHA-256
`f24045dda7cf0e52a2cd292c90f0523e029bfb3d7aed27c86d353d0cf8b701fd`.
The cumulative enclosure has width $1.000001\times10^{-26}$ at the last index;
the largest Stirling enclosure encountered has width
$1.763523473341144\times10^{-22}$. These are natural-log widths.

There were eight exact fallbacks, all at small indices. Method A used the oracle
for the six unsaturated tolerances at $n=2$, base 2, because the factorial is an
exact base power and the floor of its enclosed logarithm is ambiguous. Method B
used it at $n=2,3$, base 3, tolerance $1/2$, where a logarithmic interval endpoint
is an integer. Every fallback was resolved by integer arithmetic; no unresolved
or probabilistically classified index remains. The recorded run used Python
3.14.6 and completed in approximately 149 seconds on this execution environment.

## Method A: cumulative certified logarithms

[k4_cumulative.py](../../scripts/k4_cumulative.py) evaluates each $\log k$ with
40 significant decimal digits. The Python specification guarantees correct
rounding of the natural logarithm to nearest, with ties to even. The two
adjacent representable decimals therefore enclose the exact value. Their exact
rational values are converted outward to integer multiples of $10^{-32}$.
Summing these integer endpoints gives a rigorous interval for $\log(n!)$;
there is no rounding in the accumulation. [Python's Decimal logarithm and
rounding documentation](https://docs.python.org/3.14/library/decimal.html#decimal.Decimal.ln)

Write $F=n!$, $k=\lfloor\log_bF\rfloor$, and $y=\log F-k\log b$. Once the
enclosures determine $k$ uniquely, the two nearest powers give the equivalent
test

$$
y\le-\log(1-d)\quad\text{or}\quad y\ge\log b-\log(1+d).
$$

Every comparison uses the appropriate outer endpoints of the intervals.
If the intervals overlap a decision boundary, the code uses an exact integer
factorial-and-power comparison. When $(1+d)\ge b(1-d)$, the adjacent windows
overlap and every positive $F\ge1$ satisfies the event; Method A recognizes this
with an exact rational comparison.

## Method B: direct Stirling intervals

[k4_stirling.py](../../scripts/k4_stirling.py) does not sum the logarithms of
the factors. It evaluates each index directly, using

$$
S(n)=\left(n+\frac12\right)\log n-n+
\frac1{12n}-\frac1{360n^3}+\frac1{1260n^5}-\frac1{1680n^7}.
$$

For positive $n$, the Stirling expansion and its signed remainder give

$$
\log(n!)=S(n)+C+R(n),\qquad
0<R(n)<\frac1{1188n^9},\qquad C=\tfrac12\log(2\pi).
$$

These are the positive-real error bounds in [NIST DLMF §5.11(i)–(ii)](https://dlmf.nist.gov/5.11),
applied to $\log\Gamma(n)$ and then using $\Gamma(n+1)=n\Gamma(n)$.
The program encloses $C$ from a single exact integer anchor:

$$
\log(128!)-S(128)-\frac1{1188\cdot128^9}
< C <\log(128!)-S(128).
$$

Thus no decimal approximation to $\pi$ is assumed. The anchor factorial is
computed exactly before its logarithm is enclosed. For $n\le128$, the method
uses the correctly rounded logarithm of the exact integer $n!$ directly.
All additions, subtractions, scalings and divisions use separate contexts
rounded toward $-\infty$ and $+\infty$. The logarithm is enclosed using
adjacent representable values, because its specified rounding mode is nearest
rather than directed. This arithmetic is independent of the ambient Decimal
context.

Method B also uses a different decision rule. Its enclosures bound both ends of

$$
\left[\log_b((1-d)n!),\ \log_b((1+d)n!)\right].
$$

The event holds exactly when this interval contains an integer $j\ge0$.
Ceilings of the left endpoints and floors of the right endpoints certify either
existence or absence. An undecided case goes to the exact integer oracle.
In particular, an equality at a rational tolerance is included.

## What independence does and does not mean

The two methods have separate numerical state, logarithm enclosures,
factorial-log constructions and event predicates. Method A's fixed-point sums
and nearest-power residuals are checked against Method B's direct Stirling
intervals and integer-containment rule. Both use Python's specified Decimal
logarithm and Python integer arithmetic. Agreement therefore does not independently
audit the Decimal implementation itself. The small exact integer controls use
no logarithms. The shared exact fallback is restricted to endpoints that the
enclosures cannot settle; every such call is listed in the JSON report.

The exact oracle compares integers only. For $d=a/c$, it tests

$$
c\,|b^j-n!|\le a\,n!
$$

at the powers immediately below and above $n!$, found by an integer binary
search. Monotonicity makes these two tests exhaustive.

## Reproduction and verification

From the repository root:

```sh
uv run python -I scripts/k4_verify.py --through 1000000 --output data/K4_counts_1000000.json
uv run pytest tests/test_k4_certificates.py -q
```

The report stores the 32 count triples, a SHA-256 digest for each method's
complete event stream at each cutoff, source-file hashes, precision and
remainder parameters, all exact fallbacks, and the maximum or final enclosure
width. The stream is one two-byte little-endian integer per index; bit
$8i+j$ is the event for base number $i$ and tolerance number $j$, using the
orders above. The program fails immediately on a disagreement at any index.
It also compares every event through $n=256$ with the exact oracle during each
run.

The focused tests extend that exact comparison through $n=1000$, check
inclusion of exact rational endpoints and exclusion just outside them,
exercise signed interval division, compare factorial-log enclosures with
80-digit direct logarithms of exact factorials, and check that changing the
ambient decimal precision cannot change a certificate. These numerical
certificates have not been checked by the Lean kernel.
