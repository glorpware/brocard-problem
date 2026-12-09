# Hostile referee review: K4.4 finite numerical certificates

**Result: passed.** The two enclosure algorithms and their decision rules
correctly certify the stated finite events under the documented Python Decimal
arithmetic specification. No required correction was found.

Reviewed on 2026-12-09 by OpenAI ChatGPT, independent agent
`/root/k4_feasibility_referee`. The reviewer did not author the certificate
programs. The review covers the code, its mathematical enclosure arguments,
the recorded report, and the interpretation of independent methods. It does
not independently audit the Decimal implementation or provide a Lean proof.

## 1. Exact reviewed artifacts

| Artifact | SHA256 |
| --- | --- |
| `scripts/k4_common.py` | `fb2df2cfd5faa89e094fed3c4c494051c1969a976eb2fd00c8ee2d0a0af3367d` |
| `scripts/k4_cumulative.py` | `4d4fa6d6834a10f1371a7e009154812a6fffecd647b3f3fb0c74fde36e39a2f7` |
| `scripts/k4_stirling.py` | `7fd592d425919735e394541edaa49b9746b4443e6ed2dc79a54f75e03ef29b22` |
| `scripts/k4_verify.py` | `c20e7988dab8c75eedd000088582aa407638099b5b159ee42c61df54ac618aee` |
| `data/K4_counts_1000000.json` | `357e8098b46af62a6c654aad0c5abc07a6ae85021bf3d1f812fa4b00603ab30d` |
| `docs/research/K4-computation.md` | `3f23f333f8bf5e0889292ff2991bd2af83f8fa06e1bd2e0ff1b28353c344cf47` |
| `tests/test_k4_certificates.py` | `6592d53cbe0f6d8e11e784395946519e8905bd0a00174cdc76bca0fdf641db10` |

All four script hashes in the JSON report agree with the reviewed files.
The report covers precisely \(1\le n\le10^6\), the integer bases two and
three, and the eight listed rational tolerances. It records 16,000,000
marginal-event comparisons and zero mismatches.

## 2. Trusted numerical specification

I inspected the official [Python Decimal documentation][Decimal], specifically
`ln`, `next_minus`, `next_plus`, exact construction from an integer, and the
rounding operations. The logarithm is specified to round correctly to nearest
with ties to even. Therefore its immediate predecessor and successor at the
same precision enclose the mathematical logarithm. This is a conservative
enclosure, including when the logarithm is exactly representable.

Neither method assumes that setting a directed context makes `ln` itself
directed. Both correctly construct the logarithm enclosure using neighboring
representable numbers. Arithmetic used for decisions is integer or Decimal
arithmetic with explicit contexts; binary floats are used only for progress
timing. The implementation and hardware satisfying their specified arithmetic
behavior remain trusted components.

## 3. Method A: fixed-point cumulative intervals

The rational conversion of each neighboring Decimal is exact. Flooring the
lower endpoint and taking the integer ceiling of the upper endpoint after
scaling by \(10^{32}\) preserve the enclosure. The subsequent accumulation
uses integer addition, so it introduces no additional rounding.

Writing the accumulated enclosure as \([F_-,F_+]\) and the enclosure of
\(\log b\) as \([L_-,L_+]\), positivity gives

\[
 \left\lfloor\frac{F_-}{L_+}\right\rfloor
 \le\lfloor\log_b(n!)\rfloor
 \le\left\lfloor\frac{F_+}{L_-}\right\rfloor.
\]

The code uses a phase only when these integer bounds agree. For that
nonnegative integer \(k\),

\[
 F_--kL_+\le \log(n!)-k\log b\le F_+-kL_-.
\]

The success tests use the upper phase endpoint against the lower bound on
\(-\log(1-d)\), or the lower phase endpoint against the upper bound on
\(\log b-\log(1+d)\). The failure test uses the opposite endpoints with
strict inequalities. Thus no equality is incorrectly classified as failure.
If the floor or comparison is unresolved, an exact integer check is used.

The saturation shortcut is an exact rational comparison equivalent to
\((1+d)/(1-d)\ge b\). It is valid at equality and for all positive
factorials. The \(n=1\) case is covered by the exact logarithm of one.

## 4. Method B: Stirling remainder and anchor

The signed remainder follows from [NIST DLMF 5.11.1 and §5.11(ii)][DLMF].
The first neglected coefficient after the four terms in the program is

\[
 \frac{B_{10}}{10\cdot9}=\frac{5/66}{90}=\frac1{1188}.
\]

On the positive real axis, the remainder has the sign of that positive term
and is bounded by it. The implementation needs only the closed bounds
\(0\le R(n)\le1/(1188n^9)\), which the stated result supplies. Passing
from \(\log\Gamma(n)\) to \(\log(n!)\) adds \(\log n\), giving the
correct factor \(n+1/2\) in the program.

If \(S(n)\) is the displayed four-term expression and
\(C=\tfrac12\log(2\pi)\), the exact relation is

\[
 \log(128!)-S(128)=C+R(128).
\]

Subtracting the upper remainder bound from the lower enclosure endpoint,
and using the upper enclosure endpoint without subtraction, therefore
encloses \(C\). The implementation's anchor formula has the correct signs.
For subsequent indices, adding this constant interval to the direct
\(S(n)\) enclosure and adding the remainder bound only to the upper
endpoint encloses \(\log(n!)\). No numerical value of \(\pi\) is
assumed. The direct exact-factorial logarithms at indices at most 128 are
consistent with this construction.

All four correction terms have the correct signs and denominators. Rational
terms, addition, subtraction, and multiplication by the exact positive
Decimal \(n+1/2\) are rounded outward. In interval division, the denominator
choice for a negative numerator endpoint is correctly reversed; the routine
also handles intervals crossing zero. Dependency between interval quantities
can widen the enclosure but cannot invalidate these outer bounds.

## 5. Closed endpoints and the exact fallback

Method B obtains outer intervals for the two real endpoints of

\[
 [\log_b((1-d)n!),\ \log_b((1+d)n!)].
\]

An integer in its inner interval is certainly a solution. If its outer
interval contains no nonnegative integer, there is certainly no solution.
The ceiling and floor tests implement these implications in the correct
directions, with clipping at zero only on the first possible exponent.
Every other case invokes exact arithmetic. Correlation between the left and
right endpoint errors does not weaken either implication.

The exact fallback finds the adjacent powers with an integer binary search.
Its upper initial exponent is `value.bit_length()`, which ensures
\(b^{\mathrm{hi}}>\mathrm{value}\) for \(b\ge2\); the lower exponent
zero satisfies \(b^0\le\mathrm{value}\). The search preserves these
invariants. Distances increase away from the adjacent power on each side,
so testing both powers is exhaustive. The final inequality
\(c|b^j-n!|\le a n!\) contains only integers and includes exact equality.

The eight recorded fallback calls have independently checkable small values.
Method A's six calls concern \(2!=2^1\), which lies in every listed closed
tolerance. Method B's calls concern \(2!\) and \(3!\) at base three and
tolerance one half: their admissible intervals are respectively \([1,3]\)
and \([3,9]\), including the relevant powers of three. All are correctly
resolved as true.

## 6. Per-event completeness and report consistency

The main loop visits every integer index from one through the stated endpoint.
Each mask contains all eight tolerance events for each of two bases. Masks
are compared before aggregation, so agreement is stronger than agreement of
the final totals. Intersections are obtained by bitwise conjunction of the
corresponding base bits. The two-byte little-endian encoding has exactly
enough bits for these sixteen events, with no omission or overlap.

The report retains the four expected cutoffs. Its ten-percent counts agree
with the documentation at every cutoff, including

\[
 (289359,182010,52876)
\]

for the base-two, base-three, and intersection counts at one million.
Both recorded event streams have digest
`f24045dda7cf0e52a2cd292c90f0523e029bfb3d7aed27c86d353d0cf8b701fd`.
The documented final cumulative width is exactly the recorded integer width
1000001 divided by \(10^{32}\). The maximum direct-enclosure width and the
fallback lists also agree with the JSON.

The full one-million run was not repeated for this review. I independently
reran the focused command

```sh
uv run pytest tests/test_k4_certificates.py -q
```

and observed **10 passed**. These checks cover comparison with the exact
integer oracle through 1000, exact tolerance endpoints and a value just
outside one, signed interval operations, the Stirling transition at 128/129,
selected high-precision reference logarithms, and isolation from ambient
Decimal precision. The 80-digit logarithm comparisons are numerical checks;
the enclosure justification is the mathematical argument above.

## 7. Independence and verdict limits

The two numerical methods have separate numerical state and separately
implemented logarithm enclosures and event predicates. One constructs
\(\log(n!)\) by a cumulative sum and tests a nearest-power residual. The
other uses a direct Stirling expression and tests integer containment in a
logarithmic interval. These are meaningfully different algorithms.

They share Python's Decimal logarithm implementation, exact integer arithmetic,
the rational problem specification, the small exact fallback, and reporting
logic. The review of those shared routines found no error, and the common
fallback cases were checked directly above. Nevertheless, agreement between
the methods does not independently validate Decimal's implementation or its
correct-rounding guarantee. The documentation states that limitation clearly.

The passed result supports K4.4 as a finite computational claim over the
recorded range and tolerance grid. It supplies no analytic limit law, no
claim about additional Brocard solutions, and no Lean-kernel certification.
Changes to the decision code, arithmetic parameters, scope, or recorded data
require a corresponding update to the evidence and review hashes.

[Decimal]: https://docs.python.org/3.14/library/decimal.html
[DLMF]: https://dlmf.nist.gov/5.11
