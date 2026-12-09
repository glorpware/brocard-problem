# M4 final round: unrestricted bases and bounded index gaps

We study

\[
n!+p=b^i,\qquad (n+t)!+p=b^{i+d},
\]

with positive integers \(n,t,p,i,d\) and \(b\ge2\). In this round the
base and its prime support are unrestricted. Write
\(F=n!\), \(R=(n+t)!/n!\), \(A=R-1\), and \(H=b^d-1\).
Then \(FA=b^iH\), \(b^i>F\), and \(0<H<A\).

The main written result is an unconditional necessary growth rate for the gap:

\[
\liminf\frac{t\log n}{n\log\log n}\ge1
\]

along any sequence of solutions with \(n\to\infty\). An explicit bound
also makes every prescribed bounded-gap classification finite, without a
ceiling on the base, shift, exponents, or base primes.

[Complete mathematical proofs](../docs/research/M4-final-theory.md) and
[computational implementation notes](../docs/research/M4-final-computation.md)
give the details. Three kinds of evidence occur. The algebra M4.18--M4.20 and
M4.24 is formalized: its Lean declarations are part of the full build of
2026-12-09, which passed with the standard axioms only. The analytic deductions
M4.21, M4.22 and M4.25 are written proofs, refereed on 2026-12-09 by a fresh
Claude agent (recorded in the claims database). M4.23 is a computation.
All new claims in this file are unconditional. No novelty claim is made.

### M4.18 Exponent-gap barrier

Plain statement: for natural numbers \(F,R,p,b,i,d\) with
\(F,p>0\), \(b\ge2\), \(d\ge1\), satisfying
\(F+p=b^i\) and \(FR+p=b^{i+d}\), one has \(b^d<R\).
If also \(i\le d\), then

\[
F<R-1.
\]

In particular, for factorial pairs with \(i=1\),
\((n!)^2<(n+t)!\). More generally this square barrier holds whenever
\(d\ge i\).

Proof idea: the difference identity and \(b^i>F\) give \(H<A\).
If \(d\ge i\), then \(H=b^d-1\ge b^i-1\ge F\).
The logarithmic consequence
\(i/d>\log F/\log R\) is used in the written analytic proof.

Lean: `Brocard.CommonBase.positive_shift_exponent_multiplier_bound` and
`factorial_exponent_gap_barrier` in `Brocard/Distances/M4GapBounds.lean`.
The integer assertions are formalized; the logarithmic conversion is a
written consequence.

### M4.19 Squarefree valuation obstruction

Plain statement: in the same positive-shift setting, let \(B\mid F\)
be squarefree. Suppose that \(i\nmid v_q(F)\) for every prime
\(q\mid B\). Then

\[
B\mid AH,\qquad B<A^2.
\]

Proof idea: if \(q\mid b\), then
\(v_q(F)+v_q(A)=i\,v_q(b)\), so \(q\mid A\).
If \(q\nmid b\), the prime divides \(H\). Distinct prime factors
of \(B\) therefore divide \(AH\), and \(H<A\) gives the bound.

For every \(n\ge1\), define
\(L(n)=\prod_{n/2<q\le n}q\) over primes. Each such prime has
factorial valuation one. Thus \(i\ge2\) implies \(L(n)<A^2\).
The stronger exact filter

\[
L(n)/\gcd(L(n),A)<A
\]

follows because every prime in that quotient is absent from the base and
therefore divides \(H\).

Lean: `Brocard.CommonBase.squarefree_valuation_obstruction` and its
`_dvd` companion in `Brocard/Distances/M4SquarefreeObstruction.lean`.

### M4.20 Weighted valuation obstruction

Plain statement: let \(a\ge1\) and \(B\mid F\). If every prime
\(q\mid B\) satisfies

\[
v_q(F)+a\,v_q(B)\le i,
\]

then

\[
B^a\mid AH^a,\qquad B^a<A^{a+1}.
\]

Proof idea: the divisor \(B\) need not be squarefree. At a selected prime, put
\(e=v_q(F)\) and \(k=v_q(B)\). If the prime belongs to the base,
\(v_q(A)\ge i-e\ge ak\). Otherwise \(v_q(H)\ge e\ge k\).
Thus \(q^{ak}\mid AH^a\) in either case. Multiply over the distinct
selected primes and use \(H<A\).

Lean: `Brocard.CommonBase.weighted_valuation_obstruction` and
`weighted_valuation_obstruction_dvd` in
`Brocard/Distances/M4WeightedObstruction.lean`.

### M4.21 An effective finite domain for every bounded gap

Plain statement: every solution with \(n\ge563\) satisfies

\[
n<5t\log(n+t).
\]

For every integer \(T\ge1\), all solutions with \(1\le t\le T\)
therefore have

\[
n<N(T),\qquad
N(T)=\max\{563,10T(\lfloor\log_2(10T)\rfloor+1)\}.
\]

Proof idea: Rosser--Schoenfeld, Theorem 4 (3.14) and Theorem 9 (3.32), give
\(\log L(n)>2n/5\) for \(n\ge563\). For \(i\ge2\), M4.19
implies \(\log L(n)<2\log A<2t\log(n+t)\).
For \(i=1\), M4.18 and the factorial lower bound give the same necessary
condition. The explicit cutoff follows by checking
\(N_0/(5T)>\log(N_0+T)\) at
\(N_0=10T(\lfloor\log_2(10T)\rfloor+1)\), and using monotonicity
thereafter. The full proof handles the maximum with 563 explicitly.

Examples: \(N(20)=1600\), \(N(50)=4500\), and \(N(100)=10000\).
This is a written deduction, refereed on 2026-12-09. The analytic input and the
complete real-logarithm argument have not been formalized in Lean.

### M4.22 Unconditional asymptotic gap growth

Plain statement: for every \(\varepsilon>0\), there exists
\(n_0(\varepsilon)\) such that every solution with
\(n\ge n_0(\varepsilon)\) satisfies

\[
t>(1-\varepsilon)\frac{n\log\log n}{\log n}.
\]

Equivalently, for every \(\varepsilon>0\), there is
\(T_0(\varepsilon)\) such that every solution with \(t\ge T_0\)
satisfies

\[
n<(1+\varepsilon)\frac{t\log t}{\log\log t}.
\]

Both thresholds are uniform over all other solution parameters. No numerical
threshold or existence conclusion is claimed.

Proof idea: for \(n>(K+1)^2\), take
\(B_K=\prod_{n/(K+1)<q\le n}q^{\lfloor n/q\rfloor}\).
If \((a+1)K\le i\), M4.20 gives
\(\log A>\frac a{a+1}\log B_K\). The explicit prime-sum bounds of
Rosser--Schoenfeld give \(\log B_K\ge(1-o(1))n\log\log n\) when
\(K=\lfloor\log n/((a+1)\log\log n)\rfloor\), for fixed \(a\).
If the proposed gap bound failed, M4.18 would force the first exponent high
enough to permit this choice. Choosing a fixed \(a\) after the error
tolerance yields a contradiction. M4.21 supplies the uniform comparison
\(n=O(t\log t)\) needed for inversion.

This is a written, unconditional deduction, refereed on 2026-12-09. The leading constant one
is a necessary lower bound and is not asserted to be optimal. In conjunction
with \(t<P\), where \(P\) is the largest prime divisor of the base, it also
recovers the earlier largest-base-prime growth
condition. Every fixed gap admits only finitely many solutions.

### M4.23 Complete classification through gap 100

Plain statement: for \(1\le t\le100\), with no restriction on the base
or its prime support, the complete list of \((n,t,p,b,i,d)\) is

\[
(2,1,2,2,2,1),\quad(3,1,3,3,2,1),\quad
(4,1,8,2,5,2),\quad(5,3,81,201,1,1).
\]

Both exact implementations use M4.21 to remove the infinite index tail, then
M4.18--M4.20 to prune the finite domain. The base, shift and exponent search
is complete by M4.24--M4.25. They use independent prime tables, valuation
calculations, inversions and final power tests. Both allow first exponent one
and retain nonprimitive base descriptions.

The common initial candidate transcript contains sorted ASCII rows `n,t\n`,
recorded before the different weighted prefilters. Counts, SHA-256 digests and
the complete tuples agree. The compact final computation record is
[`docs/data/m4-bounded-gaps.json`](../docs/data/m4-bounded-gaps.json). A rerun
of both programs at gaps 20, 50 and 100 on 2026-12-09 reproduced every value in
it. The full enumeration has `computed` status; it is not a Lean certificate for
the classification.

| Maximum gap | Primary strict index bound | Independent strict index bound | Common initial candidates | Primary power-test pairs | Independent power-test pairs |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 2,880 | 1,600 | 2,278 | 968 | 947 |
| 50 | 8,000 | 4,500 | 15,997 | 6,247 | 6,212 |
| 100 | 17,600 | 10,000 | 70,395 | 25,248 | 25,135 |

At gap 100 both full initial transcripts have SHA-256
`b9da0310ad29f4237b8061758a9801e2f3759757df4e3ee7ca4e69a0c7a903bf`.
The largest initial candidate index is 1548. Different subsequent filters
explain the unequal power-test counts. The completed final runs agree on every
per-gap count and all solution tuples, including the 20/50 prefixes.

```sh
uv run python scripts/distances/gap_pairs.py --gap-bound 100
uv run python scripts/distances/gap_pairs_independent.py --gap-bound 100
uv run pytest tests/test_gap_pairs.py tests/test_gap_pairs_independent.py tests/test_m4_oracles.py
```

Each of the two runs takes about five minutes.

What the two programs share: they are two implementations of one chain of
reasoning, not two methods. Neither imports code from the other, and the last
stage differs (least \(b\) with \(b^k-b\ge D\), then stripping \(b\) from
\(D\); against \(\lfloor D^{1/k}\rfloor+1\), then testing \(b^k-D\)). Every
step that discards a case is the same in both:

- the index cutoff M4.21, which rests on Rosser--Schoenfeld for all
  \(n\ge N(T)\);
- the candidate rule: keep \((n,t)\) when \(n!<R\) or
  \(L(n)/\gcd(L(n),A)<A\) (M4.18 and M4.19);
- the bound \(j=\lfloor\log_RF\rfloor+1\le i\) and the weighted filter M4.20;
- the forced-prime filter of M4.25;
- the upper-exponent parametrization M4.24.

Equal candidate digests therefore show that two codings of one rule agree. An
error in a shared step would not show up as a disagreement. M4.18--M4.20 and
M4.24 are checked in Lean. The forced-prime filter and the \(\gcd\) form of
the candidate rule are written proofs only. At gap 100 the forced-prime filter
rejects 45,145 of the 70,395 candidates in the primary program, and 21,303 in
the independent program after its weighted filter has rejected 23,957.

Checks that use neither program as the oracle:

- Committed, in `tests/test_m4_oracles.py`: a search with no prefilter and no
  jump over \(n\le40\), \(t\le5\) returns the four tuples and nothing else;
  the candidate rule recomputed from its definition reproduces both programs'
  counts and digest for \(t\le5\); 1,567 solutions constructed from a chosen
  base with an arbitrary first number \(F\) (471 of them with \(F\ge R\), where
  the filters act) pass all four filters and are returned by both searches; every factorial pair with \(n\le30\),
  \(t\le8\) that a filter rejects has no solution in the direct search.
- Run once in the review of 2026-12-09, not committed: the same unfiltered
  search over \(n\le120\), \(t\le40\) (four tuples); a search by full
  factorization and unitary divisors over \(n\le40\), \(t\le12\) (four
  tuples); 46,928 constructed solutions, none rejected by a filter and each
  returned by both searches; the gap-100 candidate transcript recomputed from
  the definition for \(n<3000\) (70,395 rows, largest index 1548, the digest
  above).

Not covered by an independent check: the 70,395 gap-100 candidates were not all
searched without filters. Beyond \(n\le120\), \(t\le40\) the filters rest on
their proofs and on the constructed solutions.

### M4.24 Exact power-difference bracket

Plain statement: for \(b\ge2\), \(i,d\ge1\), set
\(k=i+d\) and \(D=b^k-b^i\). Then

\[
(b-1)^k<D<b^k,\qquad 2^{k-1}\le D.
\]

Proof idea: \(i\le k-1\), so
\(D\ge b^{k-1}(b-1)>(b-1)^k\), and
\(b^{k-1}(b-1)\ge2^{k-1}\).

Lean: `Brocard.CommonBase.power_difference_bracket` in
`Brocard/Distances/M4PowerBracket.lean`.

### M4.25 Factorization-free complete enumeration

Plain statement: for arbitrary positive \(F,D\), every representation
\(F+p=b^i\), \(D=b^{i+d}-b^i\), with \(p>0\),
\(b\ge2\), \(i,d\ge1\), is found by considering only

\[
2\le k\le\lfloor\log_2D\rfloor+1.
\]

Proof idea: for each \(k\), M4.24 fixes the only possible base as
\(b=\lfloor D^{1/k}\rfloor+1\). Testing whether \(b^k-D\)
is a positive power \(b^i>F\), with \(i<k\), completes the search.
An independent equivalent inverse chooses the least \(b\ge2\) with
\(b^k-b\ge D\); the actual base must satisfy this criterion since
\((b-1)^k-(b-1)<D\le b^k-b\). Stripping powers of \(b\) from
\(D\) then recovers \(i\) for every actual representation, because
\(\gcd(b,b^d-1)=1\).

There is at most one upper exponent for each fixed base: every solution has
\(D<b^k\le2D\), and two distinct powers of the same base cannot both
lie in this interval. Both implementations therefore skip provably repeated
candidate bases. For factorial pairs, a further exact filter uses
\(j=\lfloor\log_R F\rfloor+1\le i\):
any prime with \(v_q(D)<j\) is absent from the base, so its full block
divides \(H<A\). The product of such forced blocks must remain below
\(A\). The primary implementation uses the subcase \(q\nmid A\);
the independent implementation includes the full multiplicity in \(D\).
Their integer Newton and binary-search routines have exact
termination criteria; no floating-point approximation or factorization oracle
is used. M4.24 formalizes the bracket, not the entire program.

## Remaining scope

The final-round results control bounded gaps and constrain growing gaps. They
do not classify all solutions with unbounded \(t\), prove that any sequence
of additional solutions exists, or resolve the Brocard--Ramanujan conjecture.
All classifications here require a positive shift. The previous abc-dependent
eventual uniqueness result M4.16 remains separate; no abc hypothesis enters
M4.18--M4.25.
