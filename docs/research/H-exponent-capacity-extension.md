# Exponent-layer capacity of coprime factorial factors

Date: 2026-12-10. Continuation of H5.7 and R4.6–R4.9; parent
490c4b92c9de39157f600f1062fa47203e4d7818. **Candidate results: written
arguments and rational certificates, pending a separate hostile referee
and registration in claims.sql.** No status promotion. No abc, RH or
announcement hypothesis is used. No claim of priority.

## 1. Exact low-depth capacity (candidate ELC1)

Let n >= 4 and suppose n!/4 = a(a+1). Write d_o and d_e for the odd and
even normalized neighbors. For an odd prime p dividing either neighbor,
coprimality forces its complete factorial exponent e_p = v_p(n!) onto
that neighbor. This is stronger than merely being a divisor of n!.

For an integer k >= 1 let y = n/(k+1). Assume n >= (k+1)^2.
Then the odd prime blocks with 1 <= e_p <= k are precisely those with
y < p <= n. Indeed p <= y implies floor(n/p) >= k+1; p > y >= sqrt(n)
implies p^2 > n and e_p = floor(n/p) <= k. In particular 2 is not in
this interval.

Define the exact logarithmic capacity of all low-depth odd blocks by

$$
C_k(n)=\sum_{y<p\le n}\lfloor n/p\rfloor\log p
       =\sum_{j=1}^k\vartheta(n/j)-k\vartheta(y).
$$

The second identity counts each prime p once for every j <= floor(n/p).
All endpoints, including integral y and prime y, use strict p>y and
non-strict p<=n/j. Multiplicatively the tail is the product of the
primorial quotients at these endpoints.

Write H_k=sum_{j=1}^k 1/j. If theta(x)<=U x for x>=0 and theta(x)>=L x
for x>=y, then C_k(n)/n <= U H_k - L k/(k+1). For fixed k, PNT even
gives C_k(n)/n -> H_k-k/(k+1) as n grows. The subtraction term must not
be dropped if aiming for a strong explicit bound.

Every normalized neighbor d satisfies a <= d, a+1 <= 2a and

$$
\log d/n\ge \tfrac12(\log n-1)-\tfrac{3\log 2}{2n}.
$$

This uses n!/4=a(a+1)<=2a^2 and log(n!)>=n(log n-1). The bound is
strictly increasing in n.

## 2. Explicit high-prime counts and 28,901-free classification (ELC2)

Use the published unconditional inequalities of Broadbent, Kadiri,
Lumley, Ng and Wilk, *Sharper bounds for the Chebyshev function theta(x)*,
Math. Comp. 90 (2021), 2281–2315, DOI 10.1090/MCOM/3643,
https://arxiv.org/abs/2002.11068, arXiv v2:
- Corollary 2.1, PDF page 4: theta(x) <= (1+1.93378e-8)x for x>=0.
- Table 1, page 4, records the Rosser–Schoenfeld (1975) lower bound
  theta(x)>=0.99x for x>=32057. Corollary 11.2, pages 16–17, also
  gives |theta(x)-x|<10x/log^3 x for x>=32321, hence theta(x)>.99x
  when x>=32768 (15 log 2>10).
- Corollary 11.1, equation (3.38), page 16: theta(x)<x(1+0.024334/log^3 x)
  for x>1. Used only in section 3.

We inspected the PDF text and page 4 image. Images of pages 16–17
could not be retrieved, so the latter corollaries were checked in
the parsed text only. The explicit constants are published inputs,
not hypotheses concerning unproved prime distribution conjectures.

Take U=1.00000002 and L=.99. For n>=N0=10^9 and the nine k values below,
N0 >= (k+1)^2 and N0 >= 32768(k+1), so the bounds apply uniformly.
Put B_k=U H_k-.99k/(k+1) and

$$
W_r^{odd}=\sum_{j=1}^{r}\frac{\log q_j}{q_j-1},
$$

where q_j is the j-th odd prime. Set W_0=0. For each neighbor let
delta=1 if even and 0 if odd. If it has at most r odd primes with
v_p(d)>k then

$$
\log d/n \le \delta\log2+B_k+W_r^{odd}.
$$

The 2-block weighs at most n log2; low odd blocks have total weight
C_k(n); the remaining r blocks each weigh at most n log(p)/(p-1)
by Legendre. The weight function decreases on x>1 since
1-1/x-log x<0 there, so the first r odd primes give the maximal sum.
This deliberately overestimates by allowing arbitrary high primes
and does not assert simultaneous attainability.

Thus if this upper bound is less than the height lower bound at N0,
at least r+1 odd primes must have depth >k on the relevant side.

The rational certificate gives the following lower bounds for every
hypothetical solution n>=10^9:

| k | odd normalized neighbor: number of odd primes with exponent >k | even normalized neighbor: same |
|---:|---:|---:|
| 1 | 4297 | 2310 |
| 10 | 1105 | 600 |
| 100 | 165 | 91 |
| 1000 | 23 | 13 |
| 5000 | 6 | 3 |
| 10000 | 3 | 1 |
| 14450 | 2 | 1 |
| 20000 | 1 | 0 |
| 28900 | 1 | 0 |

Zero means no positive bound from this certificate; it does not
assert absence of such primes. All bounds are necessary, not estimates
of actual solution factors. The uniform tail is analytic, not a
search of all indices above N0.

In particular there is an odd prime with exponent >=28901 in d_o
and a different odd prime with exponent >=14451 in d_e. Moreover
v_2(d_e)=v_2(n!)-2 >= floor(n/2)-2 >28901 in the same range.
Each unnormalized neighbor m±1 has the same odd-prime exponents
as its normalized counterpart and one extra power of 2. Therefore
combining with the already registered published finite search P2.1
(Berndt and Galway, Ramanujan J. 4 (2000), 41–42, DOI
10.1023/A:1009873805276) gives the following restricted classification:
if either m-1 or m+1 is 28901-free, the only positive solutions are
(4,5), (5,11), (7,71). All three satisfy the restriction.

The same proof classifies the case where either normalized neighbor
is 28901-free, and separately where the odd part of either neighbor
is 14451-free. The odd part excludes the trivial high 2-block.
The minimum count bounds give further classifications (e.g. at most
12 distinct odd primes of exponent >=1001 in either neighbor).
These restrictions apply to either neighbor, not to a hypothetical
sequence of random integers.

Naciri, Integers 25 (2025), A71, Theorem 1, previously classifies the
7-free case; https://math.colgate.edu/~integers/z71/z71.pdf.
H5.7 already strengthens that to 10-free. The present argument uses
full coprime-block indivisibility, whereas a bound on the exponent of
an arbitrary divisor of n! does not imply this layer exclusion.

## 3. Explicit square-root-scale lower bounds (ELC3)

For d_o take c=.91 and for d_e take c=.455. Suppose all its odd
exponents are at most k=floor(c sqrt(n)). For n>=10^9, k>=1000 and
k+1 <= .911 sqrt(n) < sqrt(n). Hence y >= sqrt(n)/.911 >
32768 (since sqrt(n)>31000). Use the lower theta bound from section 2.
Put t=(log n)/2>10. For j<=k, log(n/j)>=t. The sharper upper theta
bound in (3.38) gives

$$
C_k(n)/n\le H_k + 0.024334 H_k/t^3 - .99 k/(k+1).
$$

For k>=1000,
H_k<=log k+H_1000-log 1000<log k+.578<=t+log c+.578.
The inequality follows by integrating 1/x from 1000 to k.
The error term is <=.024334(t+.578)/t^3 <.000258:
the last function decreases on t>=10. Also .99 k/(k+1)>.989.
Since log c+delta log2=log(.91)<-.0943, the assumed depth cap yields

$$
\log d/n < t-.0943+.578+.000258-.989
           =t-.505042.
$$

But the universal height lower bound exceeds t-.5-1.5/10^9.
Contradiction. The rational certificate checks all numerical
inequalities used here. Thus, writing K_odd(d) for the maximum
odd-prime exponent (zero if there is none),

$$
K_{odd}(d_o)>.91\sqrt n,\qquad K_{odd}(d_e)>.455\sqrt n
 \quad(n\ge10^9).
$$

These explicit bounds are not optimized. The fixed-k result of
section 2 gives a slightly stronger bound at n=10^9.

## 4. Asymptotic order statistics and moving exponent thresholds (ELC4)

Let c_*=exp(gamma-1/2), as in R3.20/R4.7. For any fixed C>0,
the log mass of the complete normalized factorial blocks with
p<=C sqrt(n) is

$$
n(\log(C\sqrt n)-\gamma)+o(n).
$$

This follows from Legendre, the weighted prime sum in R4.7 and
the floor-error estimate in R3.20: O(pi(y)log n)=o(n) here.
Since the total mass is n(log n-1)+o(n), the mass above the cutoff
is n(.5log n+gamma-1-log C)+o(n).

Let T be any fixed finite prime set and T_d the subset allocated
to d. Its block mass is n W(T_d)+o(n), where
W(S)=sum_{p in S} log(p)/(p-1). If d uses no prime <=C sqrt(n)
outside T, its log height is at most the tail mass plus this
fixed mass. Comparing with the required .5n(log n-1)+o(n)
shows that this allocation is impossible for every fixed
C>c_* exp(W(T_d)), eventually. Uniformity over subsets of a fixed
T follows because there are only finitely many.

Consequently at least one prime outside T in d has valuation

$$
\max_{p\mid d,\ p\notin T} v_p(d)
 \ \ge\ (c_\ast^{-1}\exp(-W(T_d))-o(1))\sqrt n,
$$

with the usual quantified interpretation: subtract any fixed epsilon
and take n sufficiently large. A prime outside T selected at the cutoff
is odd when T includes 2, and its valuation is at least floor(n/p).
If T does not include 2 the possible normalization loss of 2 is O(1).

Taking T={2} gives coefficients exp(1/2-gamma) and half of
that for d_o and d_e (approximately .92569 and .46284).
Taking larger fixed T quantifies the cost of allocating more small
primes to one factor. For a fixed r>=1, if fewer than r odd primes
of d lie below C sqrt(n), their total weighted mass is at most
W_{r-1}^{odd}. Add delta log2 for p=2 and repeat the comparison.
Thus the r-th largest odd exponent in d is at least

$$
(c_\ast^{-1}e^{-\delta\log2-W_{r-1}^{odd}}-o(1))\sqrt n.
$$

Missing order statistics are interpreted as zero; the conclusion
forces existence. This uses a uniform bound on the weight of r-1
arbitrarily selected primes rather than treating a moving set as fixed.

There is also a growing-rank result. Fix 0<beta<1/2 and
K=ceil(n^beta). Put y=n/K, so y=(1+o(1))n^{1-beta}.
For every prime p<=y, v_p(n!)>=K. The mass of factorial blocks at
p<=y is n(log y-gamma)+o(n), since pi(y)log n=o(n).
Hence the weight which each neighbor must obtain from p<=y is
at least
n((1/2-beta)log n+1/2-gamma)+o(n).
After removing the possible 2-block, let r be the number of odd
primes in d at p<=y. Their weight divided by n is bounded by
W_r^{odd}. This forces r->infinity. Applying the weighted prime
asymptotic to the first r odd primes gives
W_r^{odd}=log q_r-gamma-log2+o(1). Therefore
q_r >= (sqrt(e) 2^(1-delta)-o(1)) n^(1/2-beta),
and PNT gives

$$
\operatorname{card}\lbrace p\mid d:\ p\text{ odd},\thinspace v_p(d)\ge\lceil n^\beta\rceil\rbrace
 \ge \left(\frac{\sqrt e\thinspace2^{1-\delta}}{1/2-\beta}-o(1)\right)
       \frac{n^{1/2-\beta}}{\log n}.
$$

All statements are necessary conditions on solutions, with fixed
beta, not uniform in beta approaching either endpoint. The lower
count may be far smaller than the available number of primes.
In particular this does not yield a contradiction just by summing
the two counts. The missing ingredient is a constraint that links
mass allocations with the exact unit gap.

## 5. Reproduction, limits, and merge handoff

Run from root:
    python scripts/arithmetic/exponent_capacity.py > /tmp/exponent-capacity.json
    diff -u docs/data/h-exponent-capacity.json /tmp/exponent-capacity.json

The program uses the positive series
log x=2 sum_{j>=0} z^(2j+1)/(2j+1), z=(x-1)/(x+1), for 1<=x<=2.
The tail after 20 terms is bounded by
2 z^41/(41(1-z^2)). Reduce integer x by powers of 2; all
operations are exact fractions and directed integer rounding on
a 10^12 grid. H_k is rounded upwards termwise. Each positive
margin in the JSON is rounded down, and certifies strict exclusion
of one fewer than the listed minimum. No floating-point evaluation
is used. Primes are produced by a sieve through 100000.

Python 3.13.5 execution and optimized execution gave byte-identical
JSON. 3032 toy pairs 4<=n<=300, 1<=k<isqrt(n) compare the tail
identity using direct factorial valuation by division and a product
of primorial quotients. These checks share a prime sieve and are
not two independent full implementations of the numerical table.
The old published search was not rerun. This is not a new exhaustive
Brocard search. The proof and arithmetic checks are from the same
research session; a fresh independent reviewer is required.

The standalone Lean draft at ../../lean/ExponentCapacityDraft.lean
contains elementary divisibility and cutoff steps only; it does not
formalize the analytic theorems. No Lean executable, full checkout or
workspace-level instructions were available in this continuation's
container. Project-wide tests, Ruff/mypy and Lean were not rerun;
the source and note must be reviewed, formatted as necessary, and
registered through the repository's claims tooling before status
promotion. Existing claim IDs and generated indexes remain unchanged.
In particular the previous 300-test result is not a test of this change.

A separate review should verify the source domains in sections 2–3,
the rational certificate and the uniformity of each limit in section 4.
Do not label ELC1–ELC4 as derived/computed/formalized in the claims
database until their corresponding evidence requirements are met.

## 6. Final closeout and second computation

See [the final research handoff](local-square-capacity-closeout-2026-12-10.md).
A second implementation using directed integer logarithm intervals and trial
division confirms all 18 count values and every positive margin; it also
checks 19,615 exact exponent-layer profiles through n=1000. Four targeted
regression tests pass. The candidate labels and formal-verification limits
above remain in force.
