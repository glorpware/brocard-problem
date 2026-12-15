# R3.79–89 · Comparing false roots across levels and targets

[Detailed arguments, data and tests](../docs/research/2026-12-12-zero-runs.md) ·
[PRO-07 and the reviewed results](R-factorial-root-carries.md).

**Status.** R3.80–81 are finite computations. The other entries in
this note are provisional arguments awaiting independent review.
None supplies a classification.

Let $n\ge4$, $H=\lfloor\sqrt{n!+1}\rfloor$, $h=\min\lbrace j:j!>H\rbrace$
and $b=\min\lbrace j\ge4:(j!)^2\ge4n!\rbrace$. Unless stated otherwise,
a root at level $j$ means $j!\mid r^2-1$. The dyadic screen requires
$1<r\le H$ and divisibility of $r^2-1$ by both $h!$ and $2^{v_2(n!)}$.
At an odd prime through the current level the complete factorial
block divides exactly one of $(r-1)/2,(r+1)/2$. Its sign agrees with
two when this neighbor is even and is opposite when it is odd. Counts
of blocks refer to odd primes only.

### R3.79 Two starting levels for false roots

**Plain statement:** Count the first failure in a delay, with zero for an empty set. For $n\ge5$ the maximum delay of roots $1<r\le H$ with $r^2-1<n!$ from $h$ equals the R3 pronic delay from $b$ plus $b-h\in\lbrace0,1\rbrace$. Both delays vanish at four.

**Proof idea:** Substitute $r=2x+1$ to identify the strict tests at every common level. The least nontrivial root decides if the level is occupied. Whenever $b=h+1$ and $n\ge5$, $h!/2-1$ occupies the extra level. At four the only possible nontrivial representative meets equality.

### R3.80 Exact zero-run profile through 290

**Plain statement:** Over $4\le n\le290$, the maximum number of successful zero digits among false candidates is five. The twelve targets attaining it are $213,256,259,260,267,269,274,276,278,285,286,287$.

**Computation:** Translate the two earlier searches in $x$ and independently minimize in $r$ using reflected distances between lists of sign sums. Compare every inferred delay against direct strict comparisons with the square minima. The 167 minima match the R3.33 digest after conversion. The 46 shifted starting levels include the exceptional target four.

### R3.81 Seven zero digits at 1527

**Plain statement:** The R3.38 witness gives seven zeros from level 843 at target 1527. Its false targets run from 1527 to 1541, and its only valid next digit at level 850 is 332. No maximum is claimed at 1527.

**Computation:** Recover the pronic representative from one inverse with the 75 chosen blocks. Independently attach the square signs one by one and reflect. Compare carry division and a linear lift with literal factorial divisibility and digit enumeration. Two smaller examples test the same boundaries and an even carry.

### R3.82 Sharp global-sign exceptions

**Plain statement:** Put $k\ge5$, $t\ge1$, $j=k+t+1$ with $k\ge(5/3)t!$. A root $1<r<(j-1)!$ with $r\equiv\pm1\bmod k!$ requires $(k,t,r)=(10,3,420\cdot10!+1)$ or $(16,3,4860\cdot16!-1)$. Only the first can meet $j=h+1$ and $r\le H$.

**Proof idea:** Wilson's congruence expresses a signed fraction using offsets $j-p$ for primes $p>k$. After clearing the common denominator, a parity or divisibility constraint rules out offsets at least four. At offset three the two exceptions survive. They give sharp strict constants $8/3$ for all short roots and $5/3$ for the target-height test including false roots.

### R3.83 Multiplicity above a mixed prefix

**Plain statement:** If $k\ge5$, $t\ge1$, $k>(8/3)t!$ and $j=k+t+1\ge9$, at most two roots $1\le r<(j-1)!$ reduce to a given residue up to sign modulo $k!$. Two occur at $j=31$. The fraction of liftable oriented prefixes represented is $O(j^{-1/2+o(1)})$.

**Proof idea:** Apply the signed Wilson calculation in §3 to half the difference or sum of two roots. The remaining offsets constrain those differences and sums too tightly for a triple. Equation (5) tests one mixed prefix before enumerating its lifts. For the proportion, average a nonnegative trigonometric polynomial over all block choices and bound each large-prime factor separately. This still permits exceptional prefixes.

### R3.84 Sign separation per zero digit

**Plain statement:** Take $n\ge5$, $j=h+L\le n$, $L\ge1$, $\max(4,\lceil j/2\rceil)\le k\le h$. Two distinct roots in $[1,H]$ agreeing up to sign modulo $k!$ differ after alignment at at least $L$ primes in $(k,j]$. If $L\ge8$, the prefix up to sign determines the root for $k=j-\min(\lfloor j/2\rfloor,\lfloor(L/2)\log L\rfloor)$.

**Proof idea:** The half-difference is at most $H$ and contains the blocks on which the signs agree. Fewer than $L$ disagreements leave too large a divisor. The short-interval prime bound gives the explicit uniqueness range. The supplement also uses a disjoint interval selection to treat all lengths simultaneously for most targets.

### R3.85 Both signs on a sublinear prime segment

**Plain statement:** Along $n\to\infty$ with $h\le j=h+L\le n$, a root $1<r\le H$ needs unboundedly many blocks of each sign through some $y=o(h)$ if $L\log h/h\to\infty$. The same conclusion holds at $j=h$ if $v_p(r^2-1)\ge v_p(n!)$ through any growing initial prime cutoff.

**Proof idea:** Estimate the logarithm of the prescribed product through $y$. Each neighbor has a size limit and a given number of odd blocks contributes most at the smallest odd primes. Invert this bound separately for the two signs. At the Brown endpoint (12) gives explicit asymptotic lower estimates whenever $\sqrt n=o(y)$ and $y=o(n)$.

### R3.86 Two opposite blocks for the dyadic screen

**Plain statement:** For each fixed $1-\log(2/\sqrt3)<c\le1$ every dyadic screen survivor has at least two opposite blocks below $ch$ for all sufficiently large $n$. Prescribed product sizes alone allow a pair.

**Proof idea:** The extra power of two forces the opposite blocks through $h$ to have product at least $2^{v_2(n!)-v_2(h!)-1}$. Subtract the log contribution above $ch$ using the prime number theorem. The remaining mass exceeds the maximum contribution from three alone. The assignment with just three and five opposite fits both budgets without enforcing adjacency.

### R3.87 Counting distinct sparse representatives

**Plain statement:** Uniformly in integers $m\ge0$, at most $O((\log N)z^{2m})$ distinct dyadic screen survivors for $N\le n\le2N$ have at most $m$ blocks of either sign through $h/2$, where $z>1$ solves $z^3=z^2+1$. This counts a repeated representative once.

**Proof idea:** Divide the target range into short intervals with common divisibility constraints. Distinct signed representatives must disagree on prime blocks of sufficient total logarithmic weight. Compare this with their mean disagreement after specifying an initial sign string. A prefix-free stopping rule bounds the number of such strings. Equation (19) allows other cutoffs with different bases.

### R3.88 Sparse signs with the exact two-adic valuation

**Plain statement:** Restrict the dyadic screen to $v_2(r^2-1)=v_2(n!)$. Outside $O(X/\log^2 X)$ targets through $X$, every such survivor needs at least $(\log n-3\log\log n-O(1))/(2\log z)$ blocks of each sign through $h/2$, where $z^3=z^2+1$ and $z>1$.

**Proof idea:** The proposed counting argument in §7 bounds distinct representatives first. A given valuation occurs at most twice since it increases at every even index. Choose the integer sparsity cutoff on each dyadic interval to make the count $O(N/\log^2 N)$ and sum. Dropping equality would invalidate the two-target bound.

### R3.89 Duration of a sparse assignment

**Plain statement:** For $c=1,199/200,99/100$ the sets of targets where every dyadic screen survivor has at least three opposite blocks through $ch$ have lower densities at least $1/6,1/8,1/16$, respectively. Empty screens count. No exact two-adic equality is required.

**Proof idea:** The size inequality leaves only eight possible pairs eventually. For each fixed pair, a repeated representative has bounded duration, and distinct representatives need a gap. Apply the two bounds on short consecutive windows and sum the resulting upper densities. Rational checks verify the constants. The argument leaves open a pointwise third block.
