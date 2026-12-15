# R3 continuation — exact lifetime frontiers and the least-root problem

Date: 2026-12-09. Parent: 3aedf22967f1b534b4fd029eb564b69a6442f8d7.
This continues research/R3-factorial-root-transport, rather than creating a
competing branch. The branch list still separates the prime-prefix work
(R3.19–24) from this factorial-index lifetime problem. No novelty is claimed.

For $n\ge4$ put $M_n=n!/4$ and define

$$
r_s=\min\lbrace x\ge1:M_s\mid x(x+1)\rbrace,\qquad
h=h(N)=\min\lbrace j\ge4:M_j^2\ge M_N\rbrace.
$$

The minimum exists because $M_s-1$ is a positive root. As in R3.17, a candidate
has $x>0$, $x<M_h$, $M_h\mid x(x+1)$ and $x(x+1)\le M_N$. A nonsolution
candidate has the strict bound $x(x+1)<M_N$. Let $D(N)$ be its maximum death
delay, with zero for an empty set of nonsolution candidates. This convention
also applies at genuine Brown indices, where a solution can coexist with
candidates that die earlier.

## R3.33: finite results (computed)

Two complete exact minimum algorithms agree at all indices $4\le s\le170$,
sufficient to determine $D(N)$ at every $4\le N\le290$. There are 287 targets,
including the three known Brown indices. The first target requiring six
transitions is **213**, with anchor 122, survival through 127, and death at
128. The six-step targets are 213, 256, 259, 267, 274, 276, 285, 286. No target
in this finite range requires seven. This extends R3.17/R3.31 without changing
their original claims or evidence status.

| Maximum delay | All targets | Nonsolution targets |
|---:|---:|---:|
| 0 | 3 | 1 |
| 1 | 10 | 9 |
| 2 | 40 | 40 |
| 3 | 71 | 71 |
| 4 | 74 | 74 |
| 5 | 81 | 81 |
| 6 | 8 | 8 |

Record targets are (delay, N, h, death): (1,5,4,5), (2,8,6,8),
(3,21,14,17), (4,25,16,20), (5,138,80,85), (6,213,122,128).
Target 5 has a genuine solution, but x=2 and x=3 are nonsolution candidates
which die on the transition to 5. At 4 and 7 the strict set is empty.

The explicit six-step witness is

~~~text
14989957963551678566095981439148240042647485365238071029629928798097982723741298953136180291136101492191859649216589790456274076875465165345474705214025344699516666064013875893380022607743740081787109375
~~~

Exact integer arithmetic verifies

$$
M_{121}^2<M_{213}\le M_{122}^2,\quad 0<x<M_{122},\quad
M_{212}<x(x+1)<M_{213},\quad
M_{127}\mid x(x+1),\quad M_{128}\nmid x(x+1).
$$

The quotient at 127 has remainder 34 modulo 128. More precisely
$v_2(x(x+1))=119$, whereas $v_2(M_{127})=118$ and $v_2(M_{128})=125$.
This is a concrete failure of the universal five-step cap, not a new Brown
solution. The draft Lean witness is not yet kernel-checked in this run.

### Exact computational methods

Method A is the earlier complete negative-idempotent modular two-sum search:
factor using Legendre valuations, divide the blocks into two consecutive
halves, and enumerate their subset sums modulo the full modulus. For each
left residue $a$, the smallest positive non-wrapping sum is $a$ if $a>0$,
or the first positive right residue if $a=0$. For the wrapping sums take
the first right residue strictly greater than $M_s-a$. The zero root,
including exact equality at a wrap, is omitted.

Method B uses direct trial division of the integer factorial and a different
partition (alternating prime-power blocks). Let $M_s=UV$ with coprime $U,V$.
Recursively enumerate the roots $a$ modulo $U$ and $b$ modulo $V$ by mixed-radix
CRT lifting. Every root modulo $UV$ is uniquely

$$
x=a+Uk,\qquad
k\equiv(b-a)U^{-1}\pmod V,\quad 0\le k<V.
$$

Sort the list of $bU^{-1}\pmod V$. For each $a$, find the cyclic successor
of $aU^{-1}\pmod V$; equality is permitted for $a>0$ and excluded for $a=0$.
This gives the least permissible $k$ for that $a$, hence its least positive
$x$. Taking the minimum across all $a$ exhausts every root without searching
the whole Cartesian product. Each partial list contains one entry per
prime-power sign assignment, and modular inversion is bijective. The methods
share CRT and exact integer arithmetic, but differ in factor extraction,
block partition, half-table construction and minimum search coordinates.

At index 170 there are 39 prime blocks, with a largest half-table of
$2^{20}$ entries. Neither method uses floating point, stochastic sampling,
or a cutoff on the residues. The table cap raises an error rather than
returning an incomplete minimum. Complete minimum agreement, monotonicity,
and direct divisibility of every maximal-delay witness are checked.
The first target for which the computed minima cannot certify the strict
frontier is 291; no assertion is made beyond 290.

The data were obtained in successive exact scans (through 140, 160, 167,
170), and the strict-window target records were then generated from the
agreed minima. The final packaged minimum functions were replayed through
100; their operations above 100 are unchanged from the scan, with only
typing, docstrings and formatting edits. A third full mixed-radix CRT
enumeration agrees through 64. Direct integer residue searches check
indices 4–9, and direct candidate-path enumeration checks small targets.
Three targeted Python tests passed. The comparison of root counts at the
two genuine solutions with no nonsolution candidate prevents accidentally
interpreting an equality as an exclusion.

Reproduce (Python standard library; no optimization flag):
~~~sh
python scripts/models/root_lifetime_frontier.py --last-index 170 --cap 1048576 --output /tmp/r3-lifetime-frontier.json
python -m pytest -q tests/test_root_lifetime_frontier.py
~~~
The [compact evidence](../docs/evidence/r3-lifetime-frontier-170-summary.json)
contains the complete 287-digit lifetime profile, explicit witness, both
hashes, and the final summary. The script regenerates all minima and per-target
witnesses, not merely the digest.

## R3.34: strict-survivor frontier (written proof, awaiting independent review)

Plain statement: for every $N\ge4$,

$$
D(N)=\min\lbrace s:h(N)\le s\le N,\ r_s(r_s+1)\ge M_N\rbrace-h(N).
\tag{1}
$$

At the first such index, equality is equivalent to the existence of a Brown
solution at $N$; strict inequality excludes it. In particular no genuine
solution is counted as a nonsolution death.

Proof idea: a positive nonsolution candidate survives through $s$ precisely
when it is a root modulo $M_s$ and its product is strictly less than $M_N$.
Such an integer automatically satisfies $x<M_h$ by $M_N\le M_h^2$.
By minimality of $r_s$ this set is nonempty iff $r_s(r_s+1)<M_N$.
The sets are nested because $M_s\mid M_{s+1}$, and at $s=N$ the strict
set is empty since its positive products would be positive multiples of
$M_N$ smaller than $M_N$. If the first empty index is $h$, the maximum
delay is zero. Otherwise $r_{s-1}$ witnesses the exact largest delay:
its product is strictly below the target, is divisible by $M_{s-1}$,
and cannot be divisible by $M_s$. The first empty index is therefore the
maximum death index.

A genuine solution is a root modulo every intermediate modulus with product
exactly $M_N$. At the first empty strict index its product forces the least
root to attain equality. Conversely equality at any modulus is already an
exact product solution. This proves the equality test separately.

For each anchor $h$, let $U(h)=\max\lbrace N\ge4:M_N\le M_h^2\rbrace$. Whenever
the anchor occurs, its targets constitute a consecutive interval ending at
$U(h)$. The strict sets grow as the target increases with $h$ fixed, so
$D(N)$ is nondecreasing within that anchor interval. For any nonnegative
integer $d$ with $h+d\le U(h)$, a uniform cap $D(N)\le d$ throughout that
interval is equivalent to

$$
r_{h+d}(r_{h+d}+1)\ge M_{U(h)}.
$$

If $h+d>U(h)$ the cap is automatic. This gives an endpoint-only certificate
for a proposed cap, rather than separate target searches.

Lean: the elementary least-root/strict-survivor equivalence is attempted
in [RootLifetimeFrontierDraft.lean](../lean/RootLifetimeFrontierDraft.lean).
It is unbuilt and not an imported or registered built declaration.

## R3.35: bounded lifetimes iff a polynomial-scale least-root bound
(written proof, awaiting independent review)

Plain statement: the sequence $D(N)$ is bounded if and only if there
exist constants $c>0,C\ge0$ with $r_s\ge cM_s/s^C$ for all sufficiently
large $s$. More precisely define

$$
a_s=\frac{\log(M_s/r_s)}{\log s},\qquad
A=\limsup_{s\to\infty}a_s,\qquad
L=\limsup_{N\to\infty}D(N).
$$

Then $A$ and $L$ are finite simultaneously; if finite,

$$
L-1\le A\le L+\tfrac12. \tag{2}
$$

This is an unconditional equivalence, not a proof that either quantity
is finite. It shows what arithmetic estimate a fixed lifetime cap would
actually require.

Proof idea, one direction: $M_{2h}>M_h^2$ by the central binomial
coefficient, so $N<2h$ for its anchor. If $D(N)>0$, set
$s=h+D(N)-1$, the last nonempty strict index. Then $s\ge h$, $s<N$,
and $r_s<M_h$. Thus

$$
(D(N)-1)\log(h+1)\le\log(M_s/M_h)
 <\log(M_s/r_s)=a_s\log s.
$$

Since $h\le s<2h$ and $h\to\infty$, the ratio
$\log s/\log(h+1)$ tends to one. If $A<\infty$, this yields
$L\le A+1$. If $L=\infty$, necessarily $A=\infty$.

For the converse fix $s$ and choose the **first strictly larger**
factorial target $N_s$ with $M_{N_s}>r_s(r_s+1)$. We have
$s+1\le N_s\le2s$, since the product is at least $M_s$ and
$r_s\le M_s-1$. Let $h=h(N_s)$. For large $s$, $h>4$.
Minimality of the target and the anchor gives

$$
M_{h-1}^2<M_{N_s}\le N_s r_s(r_s+1)\le2s(r_s+1)^2.
$$

If $h\le s$, then $r_s$ is a nonsolution candidate at this target
and survives through $s$. Hence $D(N_s)\ge s-h+1$.
If $h>s$, trivially $h-1\ge s-D(N_s)$. In both cases this last
inequality holds. If $L$ is finite, it is a nonnegative integer and
$D(N_s)\le L$ for all sufficiently large $s$ (because $N_s\ge s+1$).
It follows that

$$
M_{s-L}\le M_{h-1}<\sqrt{2s}(r_s+1).
$$

Consequently

$$
\log(M_s/r_s)<
 L\log s+\tfrac12\log(2s)+\log(1+1/r_s).
$$

Taking a limsup proves $A\le L+1/2$. This also covers the case
$A=\infty$ by contradiction if $L$ were finite. Finiteness of $A$
is equivalent to a polynomial lower bound by taking any fixed
$C>A$ and absorbing finitely many indices in a positive constant.
Since each finite target has finite lifetime, eventual boundedness
is equivalent to boundedness.

A polynomial lower bound would in particular imply **unconditional
finiteness** of Brown indices: at a solution $r_s(r_s+1)=M_s$,
incompatible with $r_s\ge c M_s/s^C$ for large $s$. Thus establishing a
uniform lifetime cap would be a significant arithmetic theorem, not just
an implementation optimization.

## R3.36: ordinary abc implies a sublinear lifetime (unreviewed)

Plain statement: under the repository's ordinary integer abc hypothesis,

$$
D(N)=o(h(N))=o(N).
$$

This does not give a numerical threshold or a constant bound.

Proof idea: the formalized R3.27 inequality (explicitly conditional on
Brocard.AbcBound) gives, for every fixed positive integer $k$, a fixed
positive constant $K$ working for all $s$ and $r_s$. Taking logarithms,

$$
\log(M_s/r_s)\le
\log\operatorname{rad}(M_s)+\frac{k}{k+1}\log K+
\frac{1}{k+1}\log(r_s+1).
$$

The radical logarithm is $\vartheta(s)=O(s)$ (Chebyshev's elementary
bound); $\log(r_s+1)\le\log M_s=O(s\log s)$. Dividing by $s\log s$
and then making the *fixed* $k$ arbitrarily large proves
$a_s=o(s)$. There is no choice of $k$ depending on $s$ or numerical
estimate of $K$ here. The inequality in the first direction of R3.35
then gives $D(N)-1\le a_s\log s/\log(h+1)=o(h)$ along targets with
$D(N)>0$, since $h\le s<2h$. The empty cases are automatic.
This is a lifetime formulation of the known abc root-height mechanism
(R3.27), not a new abc hypothesis or an effective classification.

## R3.37: a precise conditional growth scale (unreviewed)

Plain statement: if for some constant $c>0$ the least positive roots satisfy
the additional asymptotic hypothesis

$$
\log(M_s/r_s)\sim c\thinspace s/\log s, \tag{3}
$$

then

$$
D(N)\sim c\thinspace h(N)/(\log h(N))^2.
\tag{4}
$$

In particular this hypothesis implies unbounded actual factorial lifetimes.
It is not supplied by ordinary abc and is not established here.

Proof idea: (3) gives $a_s\sim c s/(\log s)^2=o(s)$. The last-nonempty
bound again gives $D(N)=o(h)$. At the first empty strict index
$t=h+D(N)$, (1) gives $r_t(r_t+1)\ge M_N>M_{h-1}^2$, so
$r_t\ge M_{h-1}$ by integrality, for $h>4$. Hence

$$
a_t\le\frac{\log(M_t/M_{h-1})}{\log t}\le D(N)+1.
$$

Since $t/h\to1$ and $a_t\sim c h/(\log h)^2\to\infty$, this gives the
lower asymptotic and eventually $D(N)>0$. At $s=t-1$ the upper bound
from R3.35 gives

$$
D(N)-1\le a_s\frac{\log s}{\log(h+1)}
 \sim c h/(\log h)^2.
$$

The two inequalities prove (4). No random independence assumption occurs
in this implication.

One heuristic motivation for (3) with $c=\log 2$ is a least-root size
roughly $M_s/2^{\pi(s)}$. The actual computed normalized deficits
$\log(M_s/r_s)/(\pi(s)\log 2)$ have descriptive min/median/max
0.884/1.026/1.314 for $50\le s\le99$, 0.933/1.020/1.253 for
$100\le s\le139$, and 0.961/1.001/1.145 for $140\le s\le170$.
These decimal summaries are not certified asymptotic bounds. There is a
substantial distinction between fixed-interval equidistribution and
control of the *least* root in an exponentially small interval.

Literature leads checked at abstract/overview level:
[Kowalski–Soundararajan, Equidistribution from the Chinese Remainder
Theorem (Adv. Math. 385, 107776, 2021)](https://doi.org/10.1016/j.aim.2021.107776)
and the [author's talk summary](https://webusers.imj-prg.fr/~jean-paul.allouche/DAB/soundararajan.html)
discuss typical integer moduli. They are not used as a theorem about the
deterministic sequence $s!/4$. No theorem of the required extremal
strength was identified by this limited search. Next target: prove
nontrivial upper or lower bounds for $a_s$ on the factorial sequence,
or identify an obstruction to (3). The finite data cannot decide (3),
nor a constant lifetime cap larger than five.

## Verification scope and blockers

This continuation used the GitHub connection to read and update the same
private branch. The previous local checkout, parent workspace instructions,
and pinned Lean/Mathlib installation were absent from this execution
environment; a direct git ls-remote failed because GitHub DNS/network
access was unavailable in the container. Independent subagents were also
unavailable in this session. The exact algorithms were independently
constructed in the mathematical sense described above and executed in
Python 3.13.5, but there was no independent model referee or human review.

The written implications R3.34–37 are therefore registered as heuristic
(unreviewed written arguments), not derived or formalized. The explicit
Lean witness and elementary equivalence are standalone drafts, not
imported into the registered Lean project. No prior formalized claim is
downgraded or promoted. Only R3.33 is computed. The full repository test
suite, pinned Lean build and audit, Ruff, Mypy and the workspace checker
were not rerun. The compact evidence and standalone targeted tests record
the checks actually performed. The existing registry and generated index
are updated via the connected repository API, with a structural
regeneration check against the existing index (the full local claims
CLI was unavailable).

## Closing continuation (2026-12-10)

[R3.38–R3.39: eight-step witness at target 1527 and a deterministic
restriction on narrow top-prime allocations](R-lifetime-closure.md).
The new certificate refutes the universal seven-step cap, but is not
an exhaustive minimum. The previous computed profile through 290 and
all evidence statuses are preserved. The requested research run is closed;
the unrestricted least-root growth problem remains open.
