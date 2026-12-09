# Hostile referee review: K4.17 adjacent-factorial certificates

**Result: passed.** The new driver correctly combines the previously reviewed
marginal-event certificates into adjacent-event certificates, with the stated
closed endpoints and inclusive starting-index convention. No required
mathematical or implementation correction was found.

Reviewed on 2026-12-09 by OpenAI ChatGPT, independent agent
`/root/k4_feasibility_referee`. The reviewer did not author the new driver,
tests, report, or accompanying computation note. This is a source and
mathematical audit, with an independent execution of the focused tests. The
reviewer did not repeat the complete million-starting-index run and does not
independently audit the Decimal implementation.

## 1. Exact reviewed artifacts

| Artifact | SHA256 |
| --- | --- |
| `scripts/k4_common.py` | `fb2df2cfd5faa89e094fed3c4c494051c1969a976eb2fd00c8ee2d0a0af3367d` |
| `scripts/k4_cumulative.py` | `4d4fa6d6834a10f1371a7e009154812a6fffecd647b3f3fb0c74fde36e39a2f7` |
| `scripts/k4_stirling.py` | `7fd592d425919735e394541edaa49b9746b4443e6ed2dc79a54f75e03ef29b22` |
| `scripts/k4_pairs_verify.py` | `ad09b82f9842e10e0960bc6e2794e1d00305e8996a1d1f608d0fcb2136c2b398` |
| `tests/test_k4_pairs.py` | `d00694b710375778ee69e20989f49b6a46ee8eac79dae3702a5b6d0d00752211` |
| `data/K4_pairs_1000000.json` | `0dcb9c2ec09fe4c504120db9b1c9556eea9a978d2981d2ee506bf8a60f1d0b85` |
| `docs/research/K4-pair-computation.md` | `ea4f7ce7e135ed1b13e5bd52a073a3af388edd9f71de7be47e53f60760c28548` |
| `docs/research/plot_k4_pairs.py` | `7a6380671f278ad09ab3c81fa4e72ff92420fd7911d854a780909c6b8d13a508` |
| `docs/research/figures/K4-certified-adjacent-pairs.png` | `17db3fbd7865c4bf6a5f9db44dc415a03d398cec5f92c7ec4d2e6a0271544b7e` |

All four script hashes recorded inside the JSON agree with the files above.
The three numerical modules have exactly the hashes covered by the earlier
[K4.4 numerical review](K4-computation-review.md). The figure hash identifies
the accompanying rendering; the analytic curve formula and its stated
truncation bound were checked in its source, without treating plotted
floating-point coordinates as interval certificates.

## 2. Definition and index coverage

The event is

\[
 P_b(n,d)=E_b(n,d)\wedge E_b(n+1,d),\qquad
 E_b(m,d)\iff\exists j\ge0:\ |b^j-m!|\le d\,m!.
\]

The two factorials use their own relative windows and independently chosen
nonnegative integer exponents. The driver neither compares two bases at a
single index nor uses one common exponent for the two factorials.

For a requested starting horizon \(N\), the loop visits factorial indices
\(1,2,\ldots,N+1\). At factorial index \(m>1\), the previous mask belongs
to \((m-1)!\), and the current mask belongs to \(m!\). The pair is assigned
starting index \(n=m-1\). Thus every start \(1\le n\le N\) occurs exactly
once; there is no spurious start at zero and no loss of the pair at \(N\).

There are sixteen marginal bits per factorial and sixteen adjacent bits per
starting index. For \(N=10^6\), the resulting comparison totals are therefore
\(16(N+1)=16{,}000{,}016\) and \(16N=16{,}000{,}000\), respectively, as
recorded. The explicit test at \(N=1\) checks \((1!,2!)\): every base-two
bit is true, whereas the base-three bits are true only at tolerances
\(1/2\) and \(3/4\). This also tests inclusion of the equality endpoint
at tolerance \(1/2\).

## 3. Enclosures at the additional factorial index

The cumulative method appends one outward enclosure of \(\log(1000001)\)
to its exact integer accumulator. The direct method evaluates the same
Stirling formula and signed remainder bound already reviewed for K4.4.
Neither mathematical enclosure proof has a cutoff at one million; both
apply at the additional index \(1000001\).

The common rational event definition, neighboring-power integer oracle,
cumulative lower/upper phase predicates, direct integer-in-interval
predicates, and closed-endpoint fallbacks are unchanged. The earlier review
established their validity under Python's specified correctly rounded
Decimal logarithm and directed arithmetic. This review re-read those
modules and verified the unchanged hashes. It does not strengthen the
underlying runtime trust claim.

The report lists six exact fallbacks in the cumulative method and two in the
Stirling method, all at the same small indices as in K4.4. These are resolved
by exact integer comparisons. They are not undecided cases or disagreement
between the methods. The final cumulative natural-log interval width is
\(1000002/10^{32}=1.000002\times10^{-26}\); the recorded largest direct
interval width is \(1.763523473341144\times10^{-22}\).

## 4. Per-event comparison and what is independent

Every factorial index is evaluated separately by both numerical methods, and
their full sixteen-bit masks are compared before any pair is formed.
Method A takes the bitwise intersection of its preceding and current masks.
Method B evaluates the Boolean conjunction separately for each bit of its
own preceding and current masks. Their pair masks are then compared, and
their count accumulators are compared again at completion.

These are equivalent implementations of the exact conjunction defining
\(P_b\). They do not constitute a third numerical method, and independence
of adjacent mathematical events is neither assumed nor required. The
substantial numerical independence remains the two different marginal
enclosure constructions and decision predicates. Their shared components
and dependence on the Decimal specification remain those disclosed in the
K4.4 review.

Each pair stream encodes one unsigned sixteen-bit word in little-endian
order for each starting index. Bit \(8i+j\) identifies the declared base
and tolerance. Comparing complete masks before hashing ensures agreement of
every event, rather than only equality of total counts. The two recorded
complete pair streams have the common hash

```text
300a7392ba49d3aed8dded27c6adb32d2e1c5d25fd72eddbf94af326decaf8ea
```

and the two marginal streams through index \(1000001\) have hash

```text
ed2b05d6ffe3d67e7310ae64350b2040a32f1ccac8c28fbaf0c48a73fc136415
```

These hashes identify the streams reported by the complete run; they are
not a substitute for the enclosure proof or the source audit.

## 5. Executed checks and report integrity

The reviewer executed:

```sh
uv run pytest -q tests/test_k4_pairs.py
```

Result: **6 passed in 0.47 seconds**. The principal test independently
constructs every adjacent event through starting index 500 from exact
factorials, integer powers, and rational comparisons. It compares all final
tolerance counts and the complete ordered pair stream against both
interval-method streams. The other tests cover the explicit horizon-one
case, the exact integer snapshot grid, and the declared input range.

A separate read-only integrity check of the full JSON verified all source
hashes; all 134 distinct snapshot indices and their increasing order;
\(\text{last factorial index}=\text{last starting index}+1\) at every
snapshot; equality of both snapshot stream hashes; and count monotonicity
both with tolerance and with horizon. The retained snapshot set agrees
exactly with the driver's integer grid construction. The four legacy
horizon tables and the complete one-million tolerance table agree with the
computation note.

In particular, at tolerance \(1/10\), the recorded counts through one
million starting indices are **77,276** for base two and **28,819** for base
three. At tolerances \(1/2\) and \(3/4\), every pair is counted in both
bases. This is also consistent with the previously proved saturation
threshold \((b-1)/(b+1)\), including equality for base three.

## 6. Profile illustration and scope

The plotting script uses the correct equal-window K4.7 Fourier expression,
including the positive horizon phase and the denominator
\(1+2\pi i k/\log b\). Its truncation after \(K\) positive Fourier modes
has analytic tail at most

\[
 \frac{\log b}{2\pi^3K^2}.
\]

For \(K=1024\) and \(b\in\{2,3\}\), this is below
\(1.7\times10^{-8}\). As the note states, that analytic bound excludes
floating-point rounding and rendering. The exact starting horizons are
chosen by integer arithmetic; only the plotted phases, proportions, and
curves use ordinary floating-point values.

The complete-run report, audited driver, and executed exact-arithmetic
controls support the stated finite computational claim within its
documented runtime trust boundary. They do not certify a numerical
constant in an asymptotic error term, prove an infinite distributional
statement, or exclude any new Brocard solution. No claim of Lean-kernel
verification of this computation is made.
