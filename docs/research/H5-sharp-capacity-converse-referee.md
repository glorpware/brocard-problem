# Independent hostile review: the sharp capacity converse

Reviewer: OpenAI ChatGPT, independent `explicit_capacity` subagent.
Date: 2026-12-10.

## Verdict and exact scope

**PASSED for Part III of the manuscript identified below.** No mathematical
correction is required for the stated eventual converse. This pass covers
the capacity asymptotic, its fixed-constant threshold, the polynomial and
relative-balance constructions, the exact terminal-product algorithm, and
the explicit choice of a nonconsecutive split. It is an informal AI proof
review, not a Lean verification or human review.

Reviewed file:

    docs/research/H5-sharp-capacity-proof.md

SHA-256 at the beginning and end of this review:

    eed6b5e678d430b53c6778dc0e484bd925d3832441edcd060cee60d353e9b8fd

The reviewer authored the earlier analytic material incorporated into Part I.
Accordingly **this report does not independently review Part I**, Part II's
restricted classification, the finite weighted-prime certificate, or the
scalar verification derived from Part I. The new Part III was authored by
the other agent and the root; its proof was examined independently here.

## Accepted theorem

For each separately fixed epsilon in {0,1}, and every sufficiently large
integer n, there is a unitary factorization u v=n!/4 with u of prescribed
parity epsilon, |u-v|>1, and

    u/sqrt(n!/4) -> 1,
    v/sqrt(n!/4) -> 1,
    K_odd(u)/sqrt(n) -> exp(1/2-gamma)/2^epsilon.

Conversely, if a fixed positive c is strictly smaller than this last
constant, an eligible selected factor with K_odd(u)<=c sqrt(n) has a
negative linear-in-n logarithmic deficit from sqrt(n!/4). Hence even
logarithmic balance with error o(n) is impossible at such a c.

The quantifier is eventual existence at every integer n, not existence on
only a subsequence. The two parities are separate constructions. This is
not a family of solutions to the factorial equation; consecutivity is
explicitly avoided and no numerical onset is supplied.

## Adversarial checks of the proof

### 1. Exact exponent boundary and fixed-c mass

For fixed 0<c<1 and k=floor(c sqrt(n)), y=n/(k+1) is eventually greater
than sqrt(n). Thus e_p<=k is equivalent to p>y for odd primes, including
the strict boundary when y itself is prime. The complete-block prefix
error O(pi(y)log n) is O(sqrt(n))=o(n), using PNT at y~sqrt(n)/c.
The factor of four changes only a constant logarithmic term. The forced
2-block contributes epsilon*n log2+O(log n), producing exactly

    log B_epsilon(n,k)-0.5 log N
       = n[log c+gamma-0.5+epsilon log2]+o(n).

The resulting threshold is exp(0.5-gamma)/2^epsilon. The proof does not
commit the invalid step of summing a growing number of uncontrolled PNT
error terms. The weighted-prime asymptotic can also be recovered directly
from the inspected Dusart identity and the published theta error input.

### 2. The capacity scan and its quantifiers

Let R_n=n^(10 ceil(log_2 n)) and let k_n be the least positive index
with B_epsilon(n,k_n)>=sqrt(N)R_n. Existence follows at any one fixed
c>c_epsilon, c<1, since its surplus is a positive multiple of n and
log R_n=O(log^2 n).

For every fixed c<c_epsilon the crossing fails at floor(c sqrt(n));
for every fixed c>c_epsilon sufficiently close to the threshold, it
succeeds there. Monotonicity in k then sandwiches k_n/sqrt(n) between
these fixed constants. This proves the limit without assuming a uniform
asymptotic for moving c. In particular k_n tends to infinity and
k_n+1<sqrt(n) eventually, in both parity cases.

Minimality implies a genuine nonempty jump at k_n. For large n the
predecessor k_n-1 is positive, so there is no boundary problem from the
definition's restriction to positive k.

### 3. Jump size and the preserved top exponent

At the crossing, newly admitted odd primes lie exactly in

    n/(k_n+1)<p<=n/k_n

and each has exponent exactly k_n. The interval length
n/[k_n(k_n+1)] tends to the finite positive constant c_epsilon^(-2).
This bounds its number of integers, hence primes, by a constant; no
prime-gap theorem in a bounded interval is assumed. The mass of the
jump is O(sqrt(n)log n).

Thus the surplus T lies between log R_n and log R_n plus that jump,
and satisfies 10 log^2 n<=T=O(sqrt(n)log n)=o(n). A nonempty jump
ensures at least one retained odd prime has exponent exactly k_n.
Since k_n>1 eventually, removing terminal primes of exponent one
cannot remove that block. This proves equality K_odd(u)=k_n, not
merely an upper bound.

### 4. Fixed-cardinality terminal products

For T in the stated range, the least cardinality r whose largest
r-prime product reaches exp(T) exists because the terminal logarithmic
mass is n/2+o(n), while T=o(n). The bounds

    T/log n<=r<=T/log(n/2)+1

give r>=10 log n and r=o(n/log n). PNT therefore supplies at least r
primes in each of (n/2,2n/3] and [5n/6,n]. The inequality

    U_(r-1)-L_r >= r log(5/4)-log(5n/6)>0

is valid for all sufficiently large n. It supplies the required overlap
L_r<T<=U_r; total mass alone would not supply this overlap.

Incrementing one subset index at a time, starting from the last index,
preserves strict ordering and never repeats a prime. Every elementary
product ratio is an adjacent-prime ratio. PNT proves the maximum such
ratio Gamma_n tends to one uniformly on the terminal interval: for each
fixed eta>0, all sufficiently large x have a prime in (x,(1+eta)x].
No quantitative bound for short prime gaps is needed.

The optional fixed-small-linear T extension in section 5 also passes:
r~delta*n/log n, and delta<1/12 is strictly less than the limiting
one-sixth capacity of each of the two terminal subintervals.

### 5. Exact algorithm and factor orientation

The algorithm searches cardinality r using the largest terminal products,
then searches the monotone path by phases. During a phase, later indices
are at their permitted maxima and the current index can increase without
collision. The product increases strictly with this index, so binary
search locates the crossing. The preceding and following indices are
adjacent prime indices, and their ratio is bounded by Gamma_n.

The actual target B/sqrt(N) is irrational because N is nonsquare, so
the equality cases in the generic inequalities never obstruct finding
two distinct crossing products here. A generic implementation for other
N would need to handle an exact equality separately, but this is not a
missing case of the factorial theorem.

Removal of Q_- gives the selected factor above sqrt(N); removal of Q_+
gives the one below it. The manuscript correctly observes this reversal
of orientation. Whole blocks are removed, exact division remains valid,
coprimality is retained, and the normalized 2-block is unchanged. Squaring
the relative bounds correctly gives the factor-ratio bounds Gamma_n^2.

### 6. Explicit nonconsecutivity

Bertrand's theorem gives an odd prime in (n/2,n] of exponent one for
n>=4, so N=n!/4 is nonsquare. Therefore the two selected factors
strictly straddle sqrt(N). They have the same prescribed parity and
their complementary factors have the opposite parity. Their unordered
factor pairs cannot coincide by swapping sides.

A positive integer N has at most one consecutive unordered factor pair
because x(x+1) increases strictly. At least one of these two distinct
pairs is nonconsecutive. Selecting it by the exact difference test
preserves every common asymptotic and the equality K_odd(u)=k_n.
The manuscript correctly refrains from simultaneously prescribing the
size orientation after this last selection.

## Independent finite controls

As a check on the most delicate combinatorial step, I independently
enumerated all fixed-cardinality terminal-prime products for

    n=10,15,20,25,30,40,50,60,70,80.

Primality was decided by trial division. There were 40 nontrivial
fixed-cardinality cases, at most ten terminal primes, and 1,482
consecutive gaps in the fully sorted product lists. Every exact rational
gap ratio was at most the largest adjacent-prime ratio. This checks the
claimed density against complete subset enumeration rather than copying
the phase algorithm. It is only a finite diagnostic; the proof above
supplies the unrestricted statement. It is not a standalone two-method
`computed` claim and does not certify the repository's separate programs.

## Limitations and nonblocking notation point

The theorem provides no rate or numerical onset for Gamma_n->1, no
effective onset for the capacity scan, and no bound of order one on the
integer gap. Relative balance can coexist with a large absolute gap on
the factorial scale. Both factors cannot have a sqrt(n)-scale cap
simultaneously, since one contains the full 3-block.

For complete literal precision, the product defining B_epsilon may be
written over odd primes p<=n. As written, primes beyond n contribute
only p^0=1, so this is a notational convention, not a mathematical defect.
No change is required for the proof's validity.

No push, build, merge, source publication priority, or human review is
asserted by this report.
