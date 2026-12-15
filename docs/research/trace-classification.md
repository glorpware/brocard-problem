# From the trace inequality to the three factorial squares

**Lean 4.36.0 checked E8.22 and E8.23 in an isolated build.** This
second deduction of the [same result as E8.21](height-verification.md)
uses the same cyclic estimate. The final statements need no additional
mathematical hypothesis. The code is AI-written. The default library and
the registry status of the original problem are unchanged.

A large solution would give a specific counterexample to the arithmetic
[trace inequality (T)](height-traces.md). Its trace would be $k=2m$.
The argument below identifies the integer that would have to be both
larger and smaller than $N=n!/4$.

## The integer comparison

Throughout, $n,m,N$ are natural numbers, including zero wherever the
inequalities allow it. Write $v_p(N)$ for the exponent of $p$ in $N>0$.
Let $R(N)$ be the product of its distinct prime factors and $S(N)$ the
product of the primes occurring exactly once. Put

$$
D(N)=2^{b(N)}R(N)^7S(N)^4,\qquad
b(N)=
\begin{cases}
85 & \text{if }v_2(N)\text{ is even},\\
92 & \text{if }v_2(N)\text{ is odd}.
\end{cases}
$$

The two parts of the comparison have different inputs.

| Input | Conclusion |
| --- | --- |
| $N\ge 2^{68}$, $m^2=4N+1$ and the product inequality at $2m$ | $N<D(N)$ |
| $n\ge100\,000$ and $n!=4N$ | $D(N)<N$ |

Only the first row uses a trace inequality. It needs that one inequality
at the candidate, even before we show that the trace meets the conditions of (T).

## E8.22 Why the exponent changes

Take $N\ge2^{68}$ and $m^2=4N+1$. Then $m$ is odd and $k=2m$ is even
but not divisible by four. Since $k^2=16N+4$, we have $k\ge2^{36}$ and

$$
\Delta=(k-2)(k+2)=16N.
$$

The two neighbors are divisible by four and differ by four. Exactly one
has exponent two at 2. If $h$ is the larger exponent, then
$h=v_2(\Delta)-2=v_2(N)+2\ge3$. By [E8.15](height-traces.md), the
integer $A$ used by (T) is $\Delta/4$ when $h$ is even and $\Delta/16$
otherwise.

| Parity of $v_2(N)$ | $A$ | Change in $7\log A$ relative to $7\log N$ |
| --- | --- | --- |
| Even | $4N$ | $14\log 2$ |
| Odd | $N$ | $0$ |

In the even case $v_2(N)$ is **at least two**, since $h\ge3$.
Multiplication by four changes neither the prime support nor the primes
occurring exactly once. This matters because a prime occurring once
costs more. In both rows the cost
$W(N)=7\log R(N)+4\log S(N)$ satisfies $W(A)=W(N)$.

For example, $m=5$ gives $N=6$, $k=10$, $h=3$ and $A=6$.
With $m=71$ we get $N=1260$, $k=142$, $h=4$ and $A=5040$.
These are examples of the parity rule only. Neither trace reaches the cutoff.

### Keeping the constants

The logarithmic form of the product inequality at $k$ is

$$
7\log A-2W(A)-21\log 3\le10\log k+90.
$$

Write $L=\log 2$. Because $N\ge25$, the identity $k^2=16N+4$ gives
$k^2\le (101/100)\,2^4 N$. Using $\log(1+x)\le x$ at $x=1/100$ yields

$$
2\log k\le \log N+4L+1/100.
$$

In the parity table the extra $14L$ on the left saves $7L$ after
division by two. Both rows give the same remainder,

$$
\log N-W(N)-b(N)L
\le 45+\frac{21}{2}\log 3+\frac{1}{40}-82L
<-\frac{1}{200}.
$$

Indeed [E8.10](../../lean/drafts/ConditionalHeight/LogBounds.lean) gives
$\log 3<1.10$ and $L>0.69$. All decimal constants here are exact rationals.
The left side is $\log N-\log D(N)$, so $N<D(N)$.

## E8.23 From one trace to all natural pairs

Suppose $n\ge100\,000$. Since $4\mid n!$, take $N$ with $n!=4N$.
[E8.6](../../lean/drafts/ConditionalHeight/Weights.lean) gives $N>0$,
$v_2(N)\ge72$ and $v_3(N)\ge5$. In particular $N\ge2^{72}$.
By [E8.7](../../lean/drafts/ConditionalHeight/Analytic.lean) and $L<0.694$,

$$
\log D(N)\le W(N)+92L<W(N)+72
<W(N)+72+\frac{109n}{4320}<\log N.
$$

Hence $D(N)<N$ without any assumption about $m$ or (T).

If $n!+1=m^2$, then $m^2=4N+1$ and E8.22 applies as soon as the
product inequality holds at $k=2m$. All the conditions of (T) hold.
In particular, $3^5\mid N$ implies $3^5\mid\Delta$.
Thus the candidate would violate (T) at this very trace. Under (T)
there can be no such large pair.

For $n\le100\,000$, including zero, [P4](../../lean/Brocard/Problem/CertifiedSieve.lean)
classifies both the index and the root. The two ranges overlap at $100\,000$.
The only pairs are $(4,5),(5,11),(7,71)$. Projecting onto the first
coordinate and retaining the three witnesses gives the exact set equality
in [Brocard.Conjecture](../../lean/Brocard/Problem/Statement.lean).

### Which inputs are shared?

The arithmetic deduction assumes (T). The final specialization takes
[E8.1](../../lean/drafts/ConditionalHeight/Upstream.lean) from the same
OpenAI cyclic estimate as E8.21 and uses the forward implication
[H implies (T)](../../lean/drafts/ConditionalHeight/TraceCriterion.lean).
It shares the factorial estimates and P4 too. There is no need for the
reverse implication, a normalized jet, abc or the December announcement.

This route does not invoke the consecutive-factor equivalence A1.1,
the old upper bound E8.5, the large-index exclusion E8.8 or either
previous classification theorem. The file containing E8.5 is still
imported transitively because the proof of H implies (T) uses its gain
identity. File imports and theorems used in a proof are different checks.

## Reading and checking the proof

Each row adds to the preceding one. The names below have the prefix
`Brocard.Draft.TraceClassification`.

| Source | Main declarations | Additional input |
| --- | --- | --- |
| [Quarter](../../lean/drafts/TraceClassification/Quarter.lean) | `canonical_cases`, `log_margin`, `quarter_lt_threshold` | One instance of the product bound |
| [Factorial](../../lean/drafts/TraceClassification/Factorial.lean) | `threshold_lt_quarter`, `candidate_breaks_trace` | Factorial estimates |
| [Classification](../../lean/drafts/TraceClassification/Classification.lean) | `pairs_of_product`, `conjecture_of_product` | (T) for all eligible traces, P1 and P4 |
| [Source](../../lean/drafts/TraceClassification/Source.lean) | `product_from_source`, `pairs_via_trace`, `conjecture_from_trace` | The adapted OpenAI source supplies (T) |

### Checks without Lean

Separate AI reviewers checked the argument on paper and inspected the
source. No human review is recorded. From the repository root the following
checks use Python and the project's existing test environment.

```sh
python3 -I -B scripts/geometry/conditional_height.py
uv run --no-sync pytest -q tests/test_height_traces.py tests/test_height_sources.py \
  tests/test_height_range.py tests/test_conditional_height.py
python3 -I -B scripts/check.py
```

- All 32 focused tests passed. The two finite sieves agreed on $4,5,7$
  for $0\le n\le100\,000$.
- [Exact integer and rational tests](../../tests/test_height_traces.py)
  compared both prime products at the 500 odd roots from 3 through 1001,
  checked both sides of the trace cutoff and tested exponents 4, 5 and 6
  at three. They also checked the rounding margin and compared $D(N)$
  with $N$ at $n=99\,999,100\,000,100\,001$. These are finite tests.
- The [import test](../../tests/test_height_sources.py) separates the
  arithmetic proof from the source witness. Reading the final imports gave
  4 new modules, 14 existing height modules and 5 Brocard modules, plus
  the same 798 OpenAI modules. The 19 existing local sources matched the
  earlier isolated build's input files byte for byte. The
  [source and port fingerprints](height-sources.md#reproducing-the-source-inventory)
  also matched. None of these comparisons checks a Lean term.
- Three negative controls confirmed that the tests rejected swapping the two
  allowances, lowering the exponent required at three from 5 to 4 and
  importing the old classification into the source module.

### Isolated Lean checks

On December 15, 2026, Lake built all four modules. The build reused
the previously checked dependencies and compiled the new modules from
source. Lean accepted both literal statements over the natural numbers.
The audit confirmed that each final proof reaches the new integer bounds,
P4 and the trace inequality supplied by the source. All ten reported
theorems used only `propext`, `Classical.choice` and `Quot.sound`.
Every theorem in the four new modules also passed this axiom check.
There were warnings in reused dependencies and none in the new modules.

The claim records remain `heuristic`. The project distinguishes this
optional build from the default library's `formalized` status.

To reproduce the checks, use a fresh isolated stage from the
[4.36.0 setup](height-verification.md#reproduction), including the pinned
packages and the link to this checkout's `drafts` directory. Stay in
`$stage`. Start with the arithmetic argument, which needs no OpenAI files.

```bash
lake --no-cache build +drafts.TraceClassification.Classification
lake --no-cache env leanexport drafts.TraceClassification.Classification -- \
  Brocard.Draft.TraceClassification.pairs_of_product \
  Brocard.Draft.TraceClassification.conjecture_of_product > trace-conditional.export
lake --no-cache env leanchecker --from-export trace-conditional.export
```

Then prepare and verify the [cyclic interface](height-verification.md#2-the-cyclic-interface)
in the same stage. The next block checks the two target types, audits the
axioms and follows the dependencies inside both draft trees. The
[audit](../../lean/AuditTraceClassification.lean) requires the two sides of
the integer comparison, P4 and the source witness. It rejects use of the
old cost bound, the old large-index exclusion and the old classifications.

```bash
lake --no-cache build +drafts.TraceClassification.Source
lake --no-cache env lean "$repo/lean/AuditTraceClassification.lean"
cmp "$repo/lean/lake-manifest.json" lake-manifest.json
lake --no-cache env leanexport drafts.TraceClassification.Source -- \
  Brocard.Draft.TraceClassification.pairs_via_trace \
  Brocard.Draft.TraceClassification.conjecture_from_trace > trace-source.export
lake --no-cache env leanchecker --from-export trace-source.export
```

**The default Lean kernel accepted both exports.** The first replay
of the full export stopped without a verdict. After checking its SHA-256
digest, a fresh invocation of the pinned `leanchecker --from-export`
accepted that same file. The [earlier six-checker replay](height-verification.md#kernel-replay)
concerns E8.21 only. The counts below include imported theorems.

| Export | Theorem records | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `trace-conditional.export` | 23,384 | 185,997,014 | `c7c9f2ad09784b5acd152950f4f9df7af855a46af0309bd1d89c87d2d6a0b6fb` |
| `trace-source.export` | 94,502 | 1,215,145,457 | `90d853de6546efbda0d2ae066c40241a0c74fddfb4086cc4bef9e2f1aa94a180` |
