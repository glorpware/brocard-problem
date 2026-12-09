# M4 final round: independent classification by bounded index gap

This note records the independent computation for positive integer solutions of

\[
n!+p=b^i,\qquad (n+t)!+p=b^{i+d},
\qquad n,t,p,i,d\ge1,\quad b\ge2.
\]

The bound in this round is on the index gap \(t\). There is no bound on the
base, its prime divisors, the positive shift, or either exponent in the initial
problem. The computation is written and reviewed by AI agents. Its status is
`computed`; the full enumeration is not a Lean certificate.

The completed independent search classifies every solution with
\(1\le t\le100\). It returns exactly the four tuples displayed in
Section 4, with no additional base descriptions.

## 1. A rigorous finite index domain

The argument in [the final theory notes](m4-final-theory.md) proves that every
solution with \(n\ge563\) satisfies

\[
n<5t\log(n+t).
\]

Consequently, for an integer gap ceiling \(T\ge1\), every solution has

\[
n<N(T),\qquad
N(T)=\max\{563,10Tk\},\qquad
k=\lfloor\log_2(10T)\rfloor+1.
\]

For completeness, put \(B=10Tk\). Since \(10T<2^k\) and
\(k+1/10<2^k\),

\[
B+T<2^k(k+1/10)<2^{2k},
\qquad \log(B+T)<2k=B/(5T).
\]

The function \(x/(5T)-\log(x+T)\) increases for \(x>4T\), and
\(B>4T\). Thus every \(n\ge\max\{563,B\}\) contradicts the
necessary inequality. The implementation uses integer `bit_length` to choose
\(k\); no logarithm is evaluated by the search.

This gives \(N(20)=1600\), \(N(50)=4500\), and \(N(100)=10000\).

## 2. Exact filters before enumeration

Let \(F=n!\), \(R=(n+t)!/n!\), \(D=F(R-1)\), and

\[
L(n)=\prod_{n/2<q\le n,\ q\ \mathrm{prime}}q.
\]

Two distinct cases give necessary conditions:

1. If \(i=1\), then \(b=F+p>F\), while positivity gives
   \(b^d<R\). Hence \(F<R\).
2. If \(i\ge2\), each prime in \(L(n)\) which does not divide \(R-1\)
   has valuation exactly one in \(D\). Such a prime cannot divide \(b\).
   Therefore
   \[
   \frac{L(n)}{\gcd(L(n),R-1)}<R-1
   \]
   follows from the existing prime-to-base divisor bound.

A pair is retained when at least one of these two exact inequalities holds.
The code computes primality by trial division and maintains \(L(n)\)
incrementally, multiplying when a prime enters at \(n\) and dividing when a
prime leaves at \(n/2\). The primary implementation independently forms the
product of the omitted interval primes directly.

The final implementation applies one additional weighted filter after recording
this common candidate transcript. Put \(j=\lfloor\log_R F\rfloor+1\),
so the exponent barrier gives \(i\ge j\). For each prime with
\(e_q=v_q(F)>0\), let

\[
k_q=\min\{e_q,\max\{0,j-e_q\}\},\qquad B=\prod_q q^{k_q}.
\]

Then \(B\mid AH\), where \(A=R-1\) and \(H=b^d-1<A\).
For a prime with \(k_q>0\), if \(q\mid b\) then
\(v_q(A)\ge i-e_q\ge j-e_q\ge k_q\);
otherwise \(v_q(H)\ge e_q\ge k_q\). Therefore \(B<A^2\) is
necessary. The code computes \(j\) by repeated integer division, maintains
factorial valuations by independently stripping each successive integer, and
rejects when the partial product reaches \(A^2\). No rounding of a
logarithm occurs. The primary program applies additional choices of the
weight parameter; the independent program uses only this \(a=1\) case.

A final, stronger divisibility filter uses the actual extra valuations in
\(A\). For each prime \(q\le n\), let
\(E_q=v_q(F)+v_q(A)=v_q(D)\). Whenever \(E_q<j\), the prime cannot
divide \(b\): otherwise the valuation identity would give
\(E_q=i\,v_q(b)\ge i\ge j\). Hence the product of the full blocks
\(q^{E_q}\) for these primes divides \(H\) and must be strictly below
\(A\). The independent code obtains \(v_q(A)\) by exact repeated
division and rejects if that product reaches \(A\). The primary code uses
the weaker subcase \(q\nmid A\), so its factor is only \(q^{v_q(F)}\).
The two programs also apply their weighted and forced-factor filters in
different orders. Their initial candidate transcript is recorded before either
of these additional filters, allowing an exact comparison of that common
stage despite different later rejection counts.

It is **false** that every prime divisor of the base exceeds the gap or
divides \(R-1\). The known solution \((n,t,p,b,i,d)=(5,3,81,201,1,1)\)
has \(3\mid b\) but \(3\nmid R-1=335\). No such invalid condition
is used here.

## 3. Factorization-free enumeration of each surviving pair

For arbitrary positive integers \(F,D\), consider

\[
F+p=b^i,\qquad D=b^{i+d}-b^i.
\]

Put \(k=i+d\ge2\). Since \(i\le k-1\),

\[
(b-1)^k<b^k-b^{k-1}\le D<b^k.
\]

The first strict inequality follows from
\((1-1/b)^k<1-1/b\) for \(b\ge2,k\ge2\). Thus, for each
upper exponent \(k\), there is only one possible base:

\[
b=\lfloor D^{1/k}\rfloor+1.
\]

Also \(D=b^i(b^d-1)\ge b^{k-1}\ge2^{k-1}\), so

\[
2\le k\le\lfloor\log_2D\rfloor+1.
\]

The independent implementation covers this complete exponent interval.
For each retained exponent it obtains the candidate base from the exact
integer root, then checks whether \(b^k-D\) is a positive power \(b^i>F\)
with \(1\le i<k\). If so it records \(p=b^i-F\) and \(d=k-i\).
The two original factorial equations are checked again before each tuple is
recorded. Powers of a common base have equal parity, so odd \(D\) is also
rejected exactly.

This method requires no factorization of \(D\) or \(R-1\), and no
probabilistic primality test. It retains all proper-power base descriptions.
The primary implementation instead inverts \(b^k-b\) monotonically and
recovers the first exponent by stripping the base from \(D\).

Two exact optimizations avoid unnecessary arithmetic:

- For a large root of degree at most 16, integer Newton descent replaces
  binary search. From an upper bound \(x\), it computes
  \[
  x'=\left\lfloor\frac{(k-1)x+D/x^{k-1}}k\right\rfloor.
  \]
  The arithmetic--geometric mean inequality ensures that this is at least
  \(\lfloor D^{1/k}\rfloor\). If \(x\) is above that integer root,
  then \(D<x^k\), so \(x'<x\). Thus the first nondecreasing step
  identifies the exact floor root. The implementation uses integer division
  throughout; nesting the integer division under the outer floor gives the
  same integer. Other roots use monotone binary search.
- For any fixed base, at most one upper exponent can work:
  \(D<b^k=D+b^i\le2D\), while every later power exceeds \(2D\).
  For candidate bases at most 64, after the first exponent is checked the
  code jumps to \(\lfloor\log_{b-1}D\rfloor+1\), the first exponent
  whose candidate base is smaller. This logarithm is computed by integer
  comparisons. Candidate base 2 ends the search. Larger bases are checked
  exponent by exponent. The threshold 64 affects runtime only.

## 4. Completed runs and regression checks

The final independent runs have the following counts. The weighted and forced
columns count rejections at successive stages after the initial transcript.

| Maximum gap | Visited pairs | Initial candidates | Weighted rejections | Forced-factor rejections | Enumerated pairs | Largest enumerated lower index |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 31,980 | 2,278 | 594 | 737 | 947 | 99 |
| 50 | 224,950 | 15,997 | 5,031 | 4,754 | 6,212 | 247 |
| 100 | 999,900 | 70,395 | 23,957 | 21,303 | 25,135 | 546 |

These final runs took about 0.4, 11.3 and 275.9 seconds respectively. The
largest initial candidate indices are 238, 652 and 1,548. The final
upper-exponent domains, after parity rejection and the additional filters,
have sizes 194,325, 4,204,135 and 39,906,005. The initial even-difference
candidate domain for \(T=100\) contains 316,915,088 upper exponents;
the proved filters and grouping rules cover the omitted cases exactly.
The recorded computation timings use Python 3.12.16; the repository test,
lint and type-check gates use the pinned Python 3.14.6 environment.

Every per-gap candidate count, maximum index, filter count and solution list
in the completed \(T=20\) and \(T=50\) outputs agrees with the
corresponding prefix of the \(T=100\) output.

A complete earlier \(T=20\) run enumerated all initial candidates without
the weighted or forced-factor filters. A complete earlier \(T=50\) run
used the weighted filter alone. Replays after the optimizations and the added
forced-factor filter preserve every original initial candidate count,
transcript digest and solution tuple. No unfinished larger run is included in
the evidence.

The sorted ASCII candidate transcripts `n,t\n` have SHA-256 values

```text
20 602a979ef4ffde3dbdff0bee5fd1cb75e7bfea7e07df5d48cf9f6a5ef47876a3
50 54be70216296c425b102b12cb512d5613646de51b7702a4b9e65f74581de7aeb
100 b9da0310ad29f4237b8061758a9801e2f3759757df4e3ee7ca4e69a0c7a903bf
```

The solution list is exactly

\[
(2,1,2,2,2,1),\quad
(3,1,3,3,2,1),\quad
(4,1,8,2,5,2),\quad
(5,3,81,201,1,1).
\]

Eight regression tests check exact-root and integer-log boundaries at large powers; agreement
with an exhaustive direct base-and-power search for every \(1\le F\le12\),
\(1\le D\le160\); all four base descriptions of one constructed shift;
the complete gap-three classification; weighted and forced-factor rejections
against the unfiltered enumerator; and rejection of invalid input domains.
All eight pass. Ruff and strict mypy checks also pass for the independent source
and tests.

Reproduce the independent enumeration with

```sh
uv run python scripts/distances/gap_pairs_independent.py --gap-bound 100
uv run pytest tests/test_gap_pairs_independent.py
```

## 5. Independent hostile review

The independent computation agent reviewed the final theory note with SHA-256

```text
2a2adbd71aa35d5da141535482898f3f84deb8c7dca22c521858e08e1f175441
```

and the primary script `scripts/distances/gap_pairs.py` with SHA-256

```text
fe82adb9fd06c8cf33e1481e8ef9fc2d34da6f77f8b8d149c54be59e0aeb1a2a
```

Both reviews passed. For the written theory, the reviewer independently opened
the Rosser--Schoenfeld scan and checked the inputs in (3.14), (3.21)--(3.22)
and (3.32), including their validity thresholds. The argument checks included:

- The distinction between some base prime and every base prime in the original
  support lemma, and the explicit counterexample to the rejected strengthening.
- The strict exponent barrier and the two cases in the weighted valuation
  obstruction, including products over distinct primes.
- The exact interval-prime filter, its valid small-index cases, the constant
  \(2/5\), and the monotonicity needed for the finite index cutoff.
- The square-root and prime-sum ranges in the weighted product estimate.
- Fixing the amplification parameter before the asymptotic limit, obtaining
  the constant one uniformly over solutions, and inverting the conclusion
  using the separately proved effective bound.

For the primary program, the reviewer checked the conservative larger index
domain, direct omitted-prime product, all three partial valuation budgets,
the additional forced-factor filter,
the upper-bound invariant of polynomial Newton iteration and its final exact
correction, the minimum-difference prefilter, repeated-base jumps, and recovery
of every base description by stripping the difference.

Executable checks compared the primary program with exhaustive direct bases
for all 1,920 pairs \(1\le F\le12,1\le D\le160\). They also checked
25 triples around exact polynomial-inverse thresholds, including 600-bit
bases, and 270 constructed cross-method pairs including proper-power bases.
The primary forced-factor filter was separately checked on factorial pairs
\(1\le n\le40,1\le t\le8\), using incrementally reconstructed
factorial valuations: all 164 rejections were empty under the independent
unfiltered enumerator. All comparisons passed. These checks are independent of agreement on the final
factorial solution list.
