# M4: complete classifications with bounded prime support

We study

\[
n!+p=b^i,\qquad (n+t)!+p=b^{i+d},
\]

with positive integers \(n,t,p,i,d\), \(b\ge2\). A \(P\)-smooth base
has every prime divisor at most \(P\); its magnitude is unrestricted.
Write \(F=n!\), \(R=(n+t)!/n!\), and \(D=F(R-1)\).
The existing M4.4 and M4.7 give \(t<P\) and \(n<8P^2\).

The [final research round](M-unrestricted-gap-classification.md) removes the
prime-support ceiling for bounded gaps, proves an effective index cutoff, and
shows that the gap itself must grow at least on the scale
\(n\log\log n/\log n\) along any sequence with \(n\to\infty\).

The investigation restores the 100-smooth computation M4.9 and extends it to
500-smooth bases. The general unitary-divisor algorithm is already in
Dubickas--Sha (2018), Section 4.5, Algorithm 1. Here it is specialized to
factorial differences, bounded prime support, and exact factorial tail bounds.
No novelty claim is made for that general algorithm.

[Complete written proofs and primary sources](../docs/research/M4-theory-notes.md)
give the arguments behind the statements below. Statuses and reviews are recorded
in [the claims database](../claims.sql). The written proofs of M4.13 and
M4.15--M4.17 were refereed on 2026-12-09 by a fresh Claude agent. The Lean
declarations named below are part of the full build of 2026-12-09, which
passed with the standard axioms only.
The Python classifications and the full Lean classification are distinguished
explicitly; none of these statements classifies all solutions of Brocard's
equation.

### M4.10 Exact unitary-divisor reduction

Plain statement: let \(F<G\), \(p>0\), \(b\ge2\), \(d\ge1\), and
\(i\ge0\) be natural numbers. The equalities
\(F+p=b^i\), \(G+p=b^{i+d}\) hold if and only if there are natural
numbers \(X,H\) with

\[
X=b^i,\quad H+1=b^d,\quad G-F=XH,\quad F<X,\quad
p=X-F,\quad \gcd(X,H)=1.
\]

Proof idea: subtract the two shifted powers. A prime of \(b\) cannot divide
\(b^d-1\), so the two factors are coprime. Conversely, add \(X\) to
\(G-F=XH\) and use \(F+p=X\). The statement uses explicit factors and
therefore has no ambiguity about division at zero. It applies to arbitrary
natural numbers \(F<G\), not only factorials.

Lean: `Brocard.CommonBase.shared_shift_iff_unitary` in
`Brocard/Distances/M4UnitaryReduction.lean`.

### M4.11 Recovering the first power from the base support

Plain statement: for natural numbers satisfying
\(F+p=b^i\), \(FR+p=b^{i+d}\), with \(b\ge2,d\ge1\),

\[
b^i=\prod_{q\mid b,\ q\ \mathrm{prime}}
q^{v_q(F(R-1))}.
\]

Thus the exact prime support of the base fixes the first shifted power and
fixes the shift \(p\).

Proof idea: M4.2 gives \(v_q(F(R-1))=i\,v_q(b)\) at every prime of the
base. Reconstruct \(b^i\) from its prime factorization. Each selected prime
contributes its entire prime-power block in the difference.

Lean: `Brocard.CommonBase.recover_power_from_support` in
`Brocard/Distances/M4SupportRecovery.lean`.

### M4.12 Complete classification for bases supported on 2 and 3

Plain statement: if every prime divisor of \(b\) is at most 3, the complete
list of tuples \((n,t,p,b,i,d)\) is

\[
(2,1,2,2,2,1),\qquad (3,1,3,3,2,1),\qquad (4,1,8,2,5,2).
\]

In particular, there is no solution with a base divisible by both 2 and 3.

Proof idea: M4.4 gives \(t\le2\). When \(t=2\), M4.3 would require
2 or 3 to divide \((n+1)(n+2)-1\); neither does. Thus \(t=1\).
M4.6 with auxiliary prime 5 gives \(n<60\). If \(n\ge15\), the divisor \(125\mid n!\)
is coprime to \(b\), and M4.5 would give \(125<n\), a contradiction.
Then \(n\ge7\) would similarly give \(35<n\) from \(35\mid n!\),
contradicting \(n<15\). Hence \(n\le6\).
The equations imply \(b^d<n+1\), so \(b\le6,d\le2\), and
\(b^i\le n\,n!\le4320\), so \(i\le12\). The remaining small
integer cases determine all six parameters. Substitution verifies the three
displayed solutions.

Lean: `Brocard.CommonBase.three_smooth_positive_pairs` in
`Brocard/Distances/M4ThreeSmoothPairs.lean`. This theorem classifies every
solution with these hypotheses, with no numerical ceiling on the initial
base, shift, or exponents. The formal statement also permits
\(i=0\); the equations with \(n\ge1,p>0\) rule that out.

### M4.13 Exact tail certificates for bounded prime support

Plain statement: define

\[
C_P(n!)=n!\bigg/\prod_{q\le P,\ q\ \mathrm{prime}}q^{v_q(n!)}.
\]

For every candidate with base primes at most \(P\),
\(C_P(n!)<R-1\). Suppose all candidates have \(n<N\), \(t\le T\).
If

\[
C_P(n_0!)\ge(N+T-1)^T,
\]

then no candidate has \(n\ge n_0\). In particular one can take
\(N=8P^2,T=P-1\).

Proof idea: the part of \(n!\) coprime to the base divides \(b^d-1<R-1\).
Removing additional allowed primes only makes that part smaller.
The integer sequence \(C_P(n!)\) is nondecreasing. Meanwhile every bounded
candidate satisfies \(R\le(N+T-1)^T\), so the displayed certificate
contradicts the strict inequality \(C_P(n!)<R-1\) throughout the tail.
See [the full proof](../docs/research/M4-theory-notes.md#3-exact-factorial-filters-and-a-terminating-search).

This is a written argument, refereed on 2026-12-09. The Python scripts evaluate
its certificate integers exactly; there is no extrapolation from numerical trends.

### M4.14 Complete computation for 500-smooth bases

Plain statement: two independent exact implementations give the following
complete list of tuples for bases whose prime divisors are at most 500:

| \(n\) | \(t\) | \(p\) | \(b\) | \(i\) | \(d\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 2 | 2 | 2 | 1 |
| 3 | 1 | 3 | 3 | 2 | 1 |
| 4 | 1 | 8 | 2 | 5 | 2 |
| 5 | 3 | 81 | 201 | 1 | 1 |

The last row is \(5!+81=201\), \(8!+81=201^2\).
The exponent \(i=1\) is allowed in this problem and is essential for this
row. The same list occurs for prime bounds 100 and 200.

Proof idea: M4.4 and M4.7 first reduce all candidates to
\(n<8P^2,t<P\), including initially unbounded bases and shifts.
M4.13 certifies the unvisited tail. For each remaining pair, the first method
uses Legendre valuations, recursively includes full prime-power blocks, and
tests every divisor of the selected exponent gcd. The second method builds
valuations incrementally, iteratively omits full blocks, and uses the canonical
primitive-base test M4.17. Neither implementation imports enumeration code
from the other, and every decision uses integers.

| Prime bound | Original bound \(n<\) | Primary tail begins | Independent tail begins | Pairs admitting a support | Admissible supports | Largest candidate \(n\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 80,000 | 716 | 718 | 1,195 | 8,619 | 103 |
| 200 | 320,000 | 1,563 | 1,567 | 4,551 | 59,529 | 225 |
| 500 | 2,000,000 | 4,198 | 4,204 | 22,206 | 984,894 | 518 |

The different tail starts arise from different, valid upper bounds on \(R\).
Both algorithms return matching counts and SHA-256 digests of the entire sorted support transcript
`n,t,Q\n`, where \(Q=b^i>n!\), including supports rejected by the final
power test. SHA-256 values:

```text
100 74775e4ca6e1cf00136ab14ffc1ef81e87093aa7398745ab6375d70c0075fd1b
200 d18b4e8f8f63d17ed4e7776e8896d7692ea5eae45314071907f2e1a24da20735
500 dc6775d62423ff15ffc5e49cb0c6d5a596ee495fc7d4eae16c0b9fba495eb282
```

Reproduce the full extension:

```sh
uv run python scripts/distances/smooth_pairs.py --prime-bound 500
uv run python scripts/distances/smooth_pairs_independent.py --prime-bound 500
```

The [compact computation record](../docs/data/m4-smooth-bases.json)
contains the exact tail integers and both outputs at all three bounds. A rerun
of both programs at all three bounds on 2026-12-09 reproduced every value in it.
This classification has `computed` status. Its full 500-smooth enumeration has not
been checked in Lean; the complete Lean result is M4.12 for prime bound 3.

What the two programs share: they are two implementations of one method. Both
use the unitary-divisor reduction M4.10--M4.11, the bounds \(n<8P^2\) and
\(t<P\) from M4.7 and M4.4, the tail certificate M4.13, the test
\(C_P(n!)<R-1\), and the requirement that the \(P\)-smooth part of \(D\)
exceed \(n!\). Agreement of their transcripts therefore checks the coding, not
these shared steps. Three checks do not depend on either program's shortcuts:

- The tail integers \(C_P(n_0!)\) were recomputed from \(n_0!\) itself for
  \(P=100,200,500\) and both caps, in the review of 2026-12-09. Each reaches
  its cap, and \(C_P((n_0-1)!)\) does not. `tests/test_smooth_pairs.py`
  repeats this for the primary program at \(P\le20\), and
  `tests/test_m4_oracles.py` recomputes the cap \((N+T-1)^T\) from its
  definition and checks both programs' tail starts against it.
- `tests/test_m4_oracles.py` forms every nonempty set of prime-power blocks for
  every pair below the tail start, with no rough-part or smooth-part shortcut,
  for \(P=2,3,5,7,10,20\). It reproduces both programs' support counts, transcript
  digests and solutions.
- The gap classification M4.23 has no prime ceiling and returns the same four
  tuples for \(t\le100\).

### M4.15 Growth required of the base's prime support

Plain statement: let \(S\) be the exact prime support of a solution base and
\(A(S)=\sum_{q\in S}\log q/(q-1)\). Then

\[
n(\log n-1-A(S))+1<t\log(n+t).
\]

If every base prime is at most \(P\ge319\), an explicit consequence is

\[
n\left(\log\frac nP+\gamma-1-\frac1{2\log P}\right)+1
<t\log(n+t),
\]

where \(\gamma\) is Euler's constant. Uniformly over all such solutions,
for every \(\varepsilon>0\) and every sufficiently large \(P\),

\[
n<(1+\varepsilon)\frac{P\log P}{\log\log P}.
\]

If \(P\) is the actual largest prime divisor of the base, then along any
sequence of solutions with \(n\to\infty\),

\[
\liminf\frac{P\log n}{n\log\log n}\ge1.
\]

Superseded: an earlier version added that \(\liminf P/n\ge e^{\gamma-1}\) along
any such sequence with \(t=o(n/\log n)\). The deduction is valid but empty:
M4.22 gives \(t>(1-\varepsilon)n\log\log n/\log n\) for all large \(n\), so
no such sequence exists, and M4.21 leaves finitely many solutions for each fixed
gap. M4.22 with \(t<P\) (M4.4) also implies the two asymptotic statements
above. The first two displayed inequalities hold for every single solution and
are not implied by M4.22.

Proof idea: bound \(\log n!\) below by \(n\log n-n+1\), and bound the
logarithm of its part supported on \(S\) above using Legendre's formula.
Compare the remaining logarithmic mass to \(\log(R-1)<t\log(n+t)\).
Rosser--Schoenfeld, equation (2.8) and Theorem 6 (3.22), give
\(A(P)<\log P-\gamma+1/(2\log P)\) for \(P\ge319\).
The asymptotic inversion is proved explicitly in
[the theory notes](../docs/research/M4-theory-notes.md#4-a-stronger-bound-on-the-largest-base-prime).

These are written, unconditional bounds, refereed on 2026-12-09. They are
necessary conditions and do not assert that a solution reaches the limiting scale.
No numerical threshold for the asymptotic \(\varepsilon\)-statement is claimed.

### M4.16 Eventual uniqueness of the positive shift under abc

Plain statement: assuming ordinary integer abc, there is an integer \(M\)
such that, for every \(1\le n<m\) with \(m\ge M\), at most one positive
shift \(p\) makes \(n!+p\) and \(m!+p\) powers of a common integer
base at least two. The base can depend on \(p\), and its prime support is
unrestricted. Different base representations of the same shift count once.

This is a specialization of a published result to the differences
\(D=m!-n!\). Dubickas--Sha, Corollary 4.7, states under abc that every
sufficiently large integer \(D\) has at most one representation
\(D=g^y-g^x\) with \(y>x\ge1\) and \(g\ge2\) not a perfect power; it
follows from Bugeaud--Luca, Theorem 6.1. Nothing about factorials is used
except that \(m!-n!\) tends to infinity.

Proof idea: Bugeaud--Luca, Theorem 6.1, gives under ordinary abc only finitely
many nontrivial equalities between two differences of positive powers with
variable bases. Two distinct shifts for the same factorial pair yield such an
equality with distinct upper powers. Thus only finitely many exceptional
differences \(D=m!-n!\) are possible. But
\(D\ge(m-1)(m-1)!\to\infty\) uniformly in \(n<m\).
Dubickas--Sha, Corollary 4.7, gives an equivalent route using primitive bases.
See [the full deduction](../docs/research/M4-theory-notes.md#5-under-abc-two-distinct-shifts-are-eventually-impossible).

This written deduction, refereed on 2026-12-09, uses the repository's standing
abc hypothesis. It supplies no numerical value of \(M\) and does not assert
existence of a shift at any large pair.

### M4.17 Canonical primitive-base descriptions

Plain statement: for a selected nonempty prime support \(S\) in the
difference \(D\), let

\[
e_q=v_q(D)>0,\quad Q=\prod_{q\in S}q^{e_q},\quad
g=\gcd_{q\in S}e_q,\quad c=\prod_{q\in S}q^{e_q/g}.
\]

There is a positive common shift with this exact support if and only if
\(Q>F\) and \(1+D/Q=c^v\) for an integer \(v\ge1\). All the
representations are exactly

\[
p=Q-F,\quad b=c^h,\quad i=g/h,\quad d=v/h,
\qquad h\mid\gcd(g,v),\quad h\ge1.
\]

Proof idea: the prime exponents of \(c\) have gcd one. If \(b^i=Q\),
taking the gcd of the valuation identities forces \(b=c^h\) and
\(ih=g\); the second power forces \(dh=v\). Conversely, every displayed
divisor gives a valid pair. This is the primitive-base reduction in
Dubickas--Sha, Algorithm 1, with all nonprimitive base descriptions retained.
See [the complete argument](../docs/research/M4-theory-notes.md#canonical-reconstruction-of-all-base-descriptions).

## Limitations and next question

The positivity of \(p\) is used in the coprime-divisor bound and both
factorial cutoffs. Negative shifts are outside these classifications.
The 500-smooth computation allows arbitrarily large bases but bounds their
prime divisors; it gives no exclusion for a base with a larger prime factor.
The unconditional support-growth theorem identifies the scale any further
large-index pair would require. The remaining question is whether one can
exclude those growing prime supports; neither the computation nor the
abc uniqueness result does so.
