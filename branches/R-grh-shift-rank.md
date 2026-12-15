# R1.35 · Dirichlet GRH and relations among shifted factorials

For a hypothetical Brocard solution, testing the quadratic character of
the square $n!+1$ itself cannot produce a negative sign. Auxiliary integers
can still have nonprincipal characters. In the family studied in R1.23,
Dirichlet GRH bounds how many independent multiplicative relations their
squarefree parts can satisfy. This applies even when the factorial has
cofactor one, the case that matters for Brocard.

The follow-up traces the upstream covolume and zero-density arguments and computes the Néron–Tate heights of the shifted probes. [Source guide and R1.36–41](../docs/research/GRH-covolumes-and-factorial-heights.md)

## Which theorem transfers

At revision `72fead102f663d5c7a407964a13dc0cf9d977207`, the readable
edition of lsernau/grh-lean defines `DirichletLZerosOnLine` for every
positive modulus and every complex Dirichlet character. Its theorem
`LFunction_eq_zero_re` asserts exactly B3.15. The proof compares upper
and lower bounds for the same index-corrected covolume of theta lifts.
Cancellation gives a one-sided estimate for a weighted sum over prime
powers. The zero criterion and the functional equation yield the
statement about zeros in the open critical strip. This argument supplies
the analytic hypothesis required by Bach below. Its covolume bounds are
for the lattices of theta lifts in that proof. Applying them to a Brocard
lattice would require identifying the forms, the index and both estimates.
[Statements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean) ·
[Main theorems](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean) ·
[Covolume comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) ·
[One-sided bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean)

The upstream README records a Lean 4.35.0 build with Mathlib
`56a00585`, an axiom audit and independent kernel checks. This study
inspected the source. Brocard uses Lean 4.24.0 and did not rebuild the
external proof. B3.15 stays explicit. No abc hypothesis or December
announcement is needed here. [Upstream verification record](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/README.md#checks)

### R1.35 A bound that also applies to an actual square

Take integers $n\ge12,\ Q\ge1,\ m\ge2$ with $m^2=Qn!+1$.
Let $q$ be the least prime above $n/3$, and take $2\le a\le L=q-2$.
Write $H_a=a^2+2am+1=D_a z_a^2$ with $D_a$ positive and squarefree.
Let $t$ count the nonsquare probes and $r$ be their rank in the
rational squareclasses. Thus $t-r$ counts independent ways to multiply
nontrivial probes and obtain a square. All logs below are natural.

**Plain statement:** Assume B3.15. Put

$$
h=\left\lfloor\frac{\sqrt{(n+1)/2}}{2\log n}\right\rfloor+1.
$$

Every nonempty relation among the nonsquare probes (each used once) involves at least $h+1$ probes. Moreover,

$$
0\le t-r\le\left\lfloor\frac{t}{h+1}\right\rfloor
       =O(\sqrt n\log n).
$$

The bound is uniform in $Q$ and $m$.

**Proof idea:** A squarefree part with only small shared prime factors has conflicting upper and lower size bounds unless it is shared with many probes.

1. The local calculation R1.23 gives $D_a\equiv1\pmod8$, no prime
   divisor of $D_a$ through $n$, and $(D_a/p)=1$ for every odd
   prime $p\le n$. For $D_a>1$, CRT at the prime divisors of
   $D_a$ shows that the Jacobi character $u\mapsto(u/D_a)$ is
   nonprincipal. Reciprocity and the supplement at 2 put every prime
   through $n$, hence every integer from 1 to $n$, in its kernel.
   This includes all the integers in that range because $D_a$ is
   coprime to $n!$. Apply Bach's Theorem 2 with modulus $D_a$
   and $x=n+1$. Under Dirichlet GRH it gives
   $n+1<2(\log D_a)^2$. In particular
   $D_a>\exp(\sqrt{(n+1)/2})$. This use of Theorem 2, which
   includes nonunits among the integers to be tested, explains the
   constant 2. [R1.23, local valuation proof](R-global-shift-squareclasses.md#r123-exact-smooth-parts-and-factor-pair-gcd) ·
   [Eric Bach, 1990, *Explicit bounds for primality testing and related problems*, Mathematics of Computation 55, Theorem 2, p. 372](https://doi.org/10.1090/S0025-5718-1990-1023756-8).
2. In a relation, each prime dividing a selected $D_a$ must occur at
   another selected vertex $b$. The identity
   $bH_a-aH_b=(a-b)(ab-1)$ forces that prime to divide $ab-1<n^2$.
   Three occurrences would give $ab\equiv ac\equiv1\pmod p$, hence
   $b=c$ since both offsets are less than $p$. Two different
   shared primes for one pair would have product greater than $n^2$.
   Thus every prime factor of $D_a$ gives a different neighbor.
   If there are $d$ such factors, then
   $\sqrt{(n+1)/2}<\log D_a<2d\log n$.
   Every selected vertex therefore has at least $h$ neighbors.
3. Build the graph on the $t$ nonsquare probes with one edge for each
   prime occurring in two squarefree parts. Mark a vertex when some
   prime occurs only there. An edge forces its two selection bits to
   agree, and a mark forces its bit to zero. These are all the parity
   equations. Each unmarked connected component gives exactly one
   independent relation with support the whole component. These
   unmarked components are disjoint and each has at least $h+1$ vertices.
   This proves the claimed integer bound. Since $t\le L<n$, the
   stated order of growth follows. [Previous fixed-degree bound, R1.29](R-shift-core-and-quartic-sieve.md#r129-pseudosquare-size-and-core-restrictions)

R1.24 gives $t\ge((1-6/\pi^2)/3-o(1))n$ by counting the
squarefree parts of the offsets. Thus the same leading coefficient,
approximately 0.13069, is now a lower bound for $r/n$ up to
$o(1)$. R1.29 gave four fifths of this coefficient. At small indices
the fixed-degree estimates can still be stronger.
[R1.24, height and counting arguments](R-global-shift-squareclasses.md#r124-global-prime-production-and-squareclass-rank)

For example, at an index of one million, any relation among the nonsquare
probes would need at least 27 of them. Here $2\log n<28$ and
$\sqrt{(n+1)/2}>700$, so $h\ge26$.

**Evidence.** A fresh AI referee read Bach’s Theorem 2 and its Dirichlet
hypothesis, checked the local and counting inputs used from R1.23–R1.25,
and verified the rank and pruning arguments. No human review is recorded.
The two arithmetic steps on rounding and disjoint component sizes were
checked with Lean 4.24.0. Both declarations depend only on
`propext`, `Classical.choice` and `Quot.sound`. The rank bound has a written proof here. Its analytic
inputs come from Bach and the external GRH project.
[Lean helpers](../lean/GrhShiftRank.lean)

## Where an exclusion would have to enter

For $Q=1$ the project already defines a graph from $n$ alone.
A potential edge with label $p>n$ requires both $p\mid ab-1$
and $4n!\equiv(a-b)^2\pmod p$. Repeatedly deleting vertices with
fewer than $h$ remaining neighbors preserves every possible relation.
A finer test deletes a vertex when the product $P$ of all its
remaining incident prime labels satisfies
$\log P\le\sqrt{(n+1)/2}$, with the empty product equal to one.
Indeed a surviving relation would require $D_a\mid P$.
An empty graph after these deletions would establish full independence
of the nonsquare probes at that index, conditional on a root existing.
[R1.25, construction of the graph](R-global-shift-squareclasses.md#r125-exact-cofactor-potential-sharing-graph)

A possible route to exclusion is to deduce a nonempty square-product
relation on at most $h$ nonsquare probes from the equality $Q=1$.
That implication remains open. The lower bound above also holds for
congruence solutions at every index, for example $m=n!+1$ with
$Q=n!+2$. Thus a classification needs a step that actually uses the
exact cofactor. For comparison, B3.11 finds a small witness for
$n!+1$ itself only after its nonsquareness is known.
[Prime-witness quantifiers](B-witness-scales.md#b311-an-individual-certificate-under-dirichlet-grh)
