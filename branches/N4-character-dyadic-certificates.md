# N4 continuation — sign-preserving quadratic-character/dyadic certificates

This continuation combines B5.1's quadratic-character equations with
N4.19–N4.20's signed dyadic depth. The point is a reduction of the
assignment space, not a faster test of whether a factorial plus one is
a square. B5 and B8 already study projected square classes, rank and
weighted capacity. Here the two signs of the odd/even factor gap remain
separate throughout a reduced meet-in-the-middle computation. All
arguments below are unconditional; ordinary abc is not needed.
No novelty claim is made. N4.26 has a direct Lean proof. The other
written arguments still await an independent hostile referee.

## Character methods and certificates

### N4.25 Sign-preserving affine decomposition

Plain statement. Put $H=n!/4$, $n\ge4$, $a_p=v_p(H)$, $e=a_2$,
and $B_p=p^{a_p}$. Let $D$ be an odd unitary divisor of $H$ and
$E=H/D$ its even complement. A Brown pair requires
$D>1$, $D-E=s$ for some $s\in\lbrace1,-1\rbrace$. For each sign, the
odd-prime quadratic-character constraints split into at most $2^{q_n}$
affine families

$$
D=D_0\prod_{p\in J}B_p,\qquad J\subseteq F_n.
 \tag{1}
$$

Here $F_n$ is a common set of independently free even-exponent odd
prime blocks, and $q_n$ is the nullity of a projected binary matrix
on the odd-exponent odd primes. Neither depends on $s$. The
homogeneous sign has exactly $2^{q_n}$ cores; the other has either
zero or $2^{q_n}$. The core products $D_0$ use no blocks from $F_n$.

Proof. The primitive factorization is H2.1 / A1.1. For a Brown
pair the consecutive factors are positive, coprime, and of opposite
parity, so every prime block is assigned wholly to a side. If $D=1$
then $E=H\ge6$ and the gap is not one.
For odd primes $p_i\le n$, write $\lambda_i(x)=0$ if the nonzero
residue $x$ is a square modulo $p_i$ and $1$ otherwise, as an
additive character in $\mathbb F_2$. Set $y_i=1$ if $B_{p_i}$ is in
$D$ and $0$ otherwise. Define

$$
S_i(y)=\sum_{j\ne i,\ p_j\ {\rm odd}}a_{p_j}\lambda_i(p_j)y_j,\quad
 T_i=\sum_{p\ne p_i}a_p\lambda_i(p),\quad
 c_i=\lambda_i(-1),\quad h_s=(1-s)/2.
$$

The $T_i$ sum includes the block at 2. All coefficients are reduced
modulo 2. If $y_i=0$ then $D\equiv s\pmod{p_i}$, and thus
$S_i(y)=h_sc_i$. If $y_i=1$ then $E\equiv-s\pmod{p_i}$,
and thus $T_i-S_i(y)=(1-h_s)c_i$.
These two equations are exactly equivalent to the corresponding
two sign-specific *character* conditions, expressed as the single
linear row

$$
S_i(y)+(T_i+c_i)y_i=h_s c_i. \tag{2}
$$

They are necessary, not sufficient, for the original congruences.
No character row at 2 is needed; the actual dyadic congruence will
be imposed separately. In particular do not simply allow either
sign at the dyadic step after solving for one sign in (2).

For a column $j$ with even $a_{p_j}$ all off-diagonal coefficients
vanish. If its diagonal $T_j+c_j$ is zero, the entire column is zero,
and $y_j$ is independent of every other coordinate. This defines
$F_n$. Retain the row at such a prime: it is a constraint on the
odd-exponent coordinates, even though its own coordinate is free.
If the diagonal is one, its row determines $y_j$ uniquely from the
odd-exponent coordinates and the sign. Discard only these latter
rows from the projected system and later reconstruct their coordinates.
The remaining rows act on
$O_n=\lbrace p\le n:p\text{ odd},\thinspace a_p\text{ odd}\rbrace$.
Denote the resulting matrix by $A_n$, its nullity by $q_n$.
The projected homogeneous system is consistent, and the affine
one is either inconsistent or a translate of the same kernel.
Back substitution fixes all the nonfree coordinates and yields (1).
This also proves that (1) enumerates the exact character-compatible
assignments, including the empty product before the $D>1$ test.

There is an additional sign relation. Let $\ell$ denote the column
$(\lambda_i(2))$ restricted to the retained rows, and $c$ the
correspondingly restricted column $(c_i)$. Row summation gives

$$
A_n\mathbf1_{O_n}=c+(e\bmod2)\ell.
 \tag{3}
$$

In an odd-exponent row the off-diagonal sum omits the 2-block
and the diagonal is $T_i+c_i$; in a free even row the diagonal
is zero and $T_i=c_i$. These are exactly the two retained row
types. Consequently for even $e$ the negative-sign system is
always consistent; for odd $e$ it is consistent exactly when
$\ell$ belongs to the column space of $A_n$.
Equivalently, the latter condition is a rank test on $[A_n\mid\ell]$.

If $q_n=0$, the positive-sign system has all odd-exponent
coordinates zero and all forced even coordinates zero; its only
core is 1. Thus a Brown pair with $s=1$ would have larger factor
$D$ a square. If additionally $e$ is even, (3) makes the negative
sign's unique projected solution $\mathbf1_{O_n}$, so $E$ is a
square in that orientation. If $e$ is odd, $q_n=0$ alone does
not exclude the negative sign (e.g. $n=8$). This is the same
square-class mechanism studied in B5.7–B5.10; it is not a new
Pell-index classification.

### N4.26 Local digit test for the free columns

**Plain statement:** For an odd prime $p\le n$, let $d_j$ be the
base $p$ digits of $n$. Then

$$
p\in F_n\quad\Longleftrightarrow\quad
 a_p\ {\rm even}\quad\hbox{and}\quad
 \left(\frac{-\prod_j d_j!}{p}\right)=1.
 \tag{4}
$$

In particular, for $p>\sqrt n$, put $n=kp+r$,
$0\le r<p$. If $k$ is even then the free-column condition is
$\left(\frac{-k!r!}{p}\right)=1$. This is an exact local
formula, not an independence assumption on symbols at moving primes.

**Proof idea:** By (2), the diagonal is the character of
$-H/p^{a_p}$. The factor $4^{-1}$ in the odd-prime residue
of this quotient is a square and can be dropped. For a prime $p$
write $U(m)=m!/p^{v_p(m!)}\pmod p$. Separate multiples of $p$:
their stripped product is $U(\lfloor m/p\rfloor)$.
Each full length $p$ block of the remaining terms contributes
$(p-1)!\equiv-1$ by Wilson's theorem; the final block contributes
$(m\bmod p)!$. Therefore

$$
U(m)=(-1)^{\lfloor m/p\rfloor}(m\bmod p)!\thinspace
 U(\lfloor m/p\rfloor)\pmod p.
$$

Iteration and Legendre's valuation sum give
$U(n)=(-1)^{v_p(n!)}\prod_j d_j!\pmod p$.
All factors are units. For odd $p$ the exponent in $H$ is the
same as that in $n!$, and the sign disappears when it is even.
This proves (4). The two-digit case follows when $p^2>n$.

**Lean:** [`Brocard.Upper.free_column_digits`](../lean/Brocard/Modular/FactorialUnitDigits.lean) proves both formulas with the free condition expressed as the negation of B5.24 at $n!/4$. The valuation and unit recursions are proved together, independently of the affine counting assertions in N4.25.

### N4.27 Exact reduced dyadic depth algorithms

For each sign define

$$
d^\chi_{n,s}=\max\lbrace v_2(D-s):D>1,\ D
              \text{ satisfies (2) for sign }s\rbrace,
$$

with sentinel 0 for an empty set. The definition uses actual odd
full-block products, not residues regarded as positive integers.
Since $E$ contains $2^e$, $D-E=s$ requires
$D\equiv s\pmod{2^e}$. Thus if both signed depths are less
than $e$, a Brown pair is impossible. In computations let
$1\le c\le e$ and compute the capped depths
$\min(c,d^\chi_{n,s})$. If both are less than $c$, the exact
depths are known and the index is excluded. Reaching $c$ is
inconclusive, even when $c=e$; it is not proof of a solution.

For a core $D_0$ and free set of size $f_n=|F_n|$, the condition
at precision $k$ is

$$
\prod_{p\in J}B_p\equiv sD_0^{-1}\pmod{2^k}.
 \tag{5}
$$

All inverses exist. Every free block is an odd square and hence
$1\bmod8$: if $x=2u+1$, then $x^2-1=4u(u+1)$ is divisible by 8.
At precisions at most 3 the core itself decides the congruence.
If the core is 1 and the free set is empty there is no candidate.
Otherwise the empty core may use a nonempty free subset; nonempty
subsets giving residue 1 must not be lost when the empty subset
is removed.

**Algorithm A (projected equations / modular products).**
Obtain factorial exponents with Legendre sums, construct symbols
by Euler's criterion, and eliminate the forced even coordinates
as in N4.25. Gaussian elimination uses highest-bit pivots.
For a balanced partition of the free blocks list left products
$L$ and inverse right products $R$ modulo $2^c$. At any
precision $k\le c$, (5) is equivalent to membership of
$(sD_0^{-1})R\bmod2^k$ among the left products modulo $2^k$.
The lists preserve their empty entries at index zero. When
$D_0=1$, search nonempty left / arbitrary right, and then empty
left / nonempty right separately. Existence is monotone with
decreasing precision. Binary search gives the maximal capped depth
for each core, and maximization gives each sign's depth.

**Algorithm B (full affine equations / additive logs).**
Obtain exponents by incremental trial-factorization of factorial
multipliers. Obtain character symbols by explicit sets of
nonzero quadratic residues. Construct the full matrix (2),
remove only zero columns with even exponent, and solve all other
coordinates by lowest-bit, column-ordered Gaussian elimination.
Compare the exact free set and every core assignment against A.

When $c\ge3$, 5 has order $2^{c-2}$ modulo $2^c$:
$v_2(5^{2^j}-1)=j+2$ by induction since the other factor
$5^{2^j}+1$ has valuation 1. Its powers exhaust the units
that are 1 modulo 4. If $sD_0\not\equiv1\bmod4$ every
nonempty candidate has depth 1. Otherwise let
$z=\log_5(sD_0)$ and $w_p=\log_5 B_p$ in the cyclic group
$\mathbb Z/2^{c-2}\mathbb Z$ (discrete, not real, logs).
Lift the exponent bits one by one using the order identity;
check every computed exponent by modular exponentiation.
At $2\le k\le c$, (5) is equivalent to

$$
z+\sum_{p\in J}w_p\equiv0\pmod{2^{k-2}}.
$$

Split the free blocks differently (interleaved halves). List
left sums and negatives of $z+$ right sums at precision $c-2$.
The longest matching low-bit prefix determines the maximum
valuation, capped at $c-2$. Reverse the 64-bit words and sort
the union with a list-label bit. A common prefix defines a
contiguous interval in the sorted order; if the interval contains
both labels it contains consecutive different labels. Hence it
suffices to find the maximum common prefix of adjacent,
differently labelled words. Duplicated residues retain their
labels. For the empty core omit the empty left word, and handle
empty left/nonempty right separately. Add 2 to the capped
valuation. At $c=1,2$ use the core residue directly because
free blocks are 1 modulo 4.

This proves the two algorithms compute the same quantity
independently of randomness, including the cap and the empty
set conventions. The implementation uses a cap of at most 64
because the prefix algorithm reverses 64 bits. The mathematical
method generalizes to arbitrary word lengths.

**Complexity and asymptotic bound.** In terms of $q_n,f_n$,
each sign has at most $2^{q_n}$ core assignments and each
half list has at most $2^{\lceil f_n/2\rceil}$ entries. Up to
factors polynomial in the integer input sizes and $n$, the
time for B is

$$
O^\ast(2^{q_n+\lceil f_n/2\rceil}),
$$

and the space is $O^\ast(2^{q_n}+2^{\lceil f_n/2\rceil})$.
A has the same expected time with hash membership (not a
worst-case guarantee for the hash table). The sets cached at
different precisions cost only a polynomial factor. In this
notation $O^\ast$ suppresses polynomial factors. No claim of
a polynomial-time algorithm or universally better exponent
than the unrestricted algorithm is made; one can use the
unrestricted search if the projected rank is poor.

The number of even factorial exponents, excluding 2, satisfies

$$
\operatorname{card}\lbrace p\le n:p\text{ odd},\ a_p\text{ even}\rbrace
 \sim (1-\log 2)\pi(n).
 \tag{6}
$$

For fixed positive integer $k$, the primes in
$(n/(k+1),n/k]$ eventually satisfy $p^2>n$ and have
exponent $k$. By the prime number theorem their number
divided by $\pi(n)$ tends to $1/[k(k+1)]$.
The tail $p\le n/(K+1)$ has limiting ratio at most $1/(K+1)$.
Sum over even $k$ up to $K$, then let $K\to\infty$;
$\sum_{j\ge1}(1/(2j)-1/(2j+1))=1-\log2$.
This proves (6), also independently of any distribution of
the free-column symbols. Thus
$f_n\le(1-\log2+o(1))\pi(n)$.
**If** $q_n=o(\pi(n))$, the complexity is at most
$2^{((1-\log2)/2+o(1))\pi(n)}$ times polynomial factors,
rather than the unrestricted $2^{(1/2+o(1))\pi(n)}$.
The hypothesis on $q_n$ is not proved. The unconditional
result is the parameterized algorithm and the bound on $f_n$.

### N4.28 Retaining orientation by a size interval

Plain statement. In each family (1) let $P_F=\prod_{p\in F_n}B_p$.
For nonempty $D$ the largest product is $U=D_0P_F$.
The smallest product is $L=D_0$ if $D_0>1$, and
$L=\min_{p\in F_n}B_p$ if $D_0=1$ and $F_n\ne\varnothing$.
The empty-only family is deleted.
A positive-sign Brown pair requires $U^2>H$;
a negative-sign pair requires $L^2<H$.
The remaining families can be passed to N4.27, retaining the
same sign. If both resulting depths are below $c\le e$, a
Brown pair is impossible.

Proof. All block products are integers greater than one, so
these endpoints are attained and bound every nonempty product.
If $D-E=1$ then $D^2>DE=H$, forcing $U^2>H$.
If $D-E=-1$ then $D^2<DE=H$, forcing $L^2<H$.
No logarithms or floating-point comparisons are needed.
The endpoint test is exact for the existence of a subset on
the correct side of $\sqrt H$ within a family; the subsequent
dyadic search uses the whole retained family. It does **not**
impose the size inequality on every individual subset in the
dyadic search. A survivor of both tests can therefore still
fail to be a solution.

At $n=6$, $H=180$, $e=2$. The positive-sign family has
$D_0=1$, one free block 9, and depth 2. But $U=9$ and
$81<180$, so it is removed. The remaining negative-sign
family has depth 1. This illustrates why preserving the sign
through both tests is important.

### N4.29 Reproducible exact computations

Executed over every $4\le n\le1200$, with cap $\min(e,64)$.
The two algorithms compare the free sets, all core assignments,
and both signed depths, before and after the endpoint test.
A third membership check via (4) independently tests the
free columns. The prime sieve and Legendre exponents are
compared with trial primality and accumulated trial factorizations.
The two endpoint calculations compare squares or compare
the endpoint with its exact integer complement $H/D$.
All decisions use integer arithmetic.

| Scope | Result |
| --- | --- |
| 1,197 indices, both signs, before size filter | Only 4, 5, 6, 7 reach their cap |
| Same range after signed size-family filter | Only 4, 5, 7 reach their cap |
| 127,463 odd-prime rows | Two symbol/factorization and affine elimination constructions agree |
| 42,757 even-exponent odd-prime occurrences | Free-column digit criterion agrees |
| 1,855 sign-specific cores in total | Exactly 69 cores at 64 indices remain after the endpoint filter |
| All odd unitary products for 4..50 | 124,187 nonempty assignments checked directly against actual complementary factors and character conditions, for both signs |
| Projected nullity distribution | 1,173 indices have q=0; 22 have q=1; 2 have q=2 (40,59) |

The last positive projected nullity in this range is at 474.
At every $475\le n\le1200$ the nullity is zero; in that
range the negative-sign system is inconsistent whenever $e$
is odd (and consistent whenever $e$ is even). This last
observation is not a theorem for all larger indices.
The largest number of free even blocks is 42, at
$n=1118,1155,1156,1162$. The largest restricted depth is
48 at $n=1118$; it occurs before the size filter. The largest
size-filtered depth is 43 at $n=1162$.

Selected rows (zero depth means no nonempty candidate for
that sign):

| n | e | odd blocks | free even | q | plus depth | minus depth | plus after size | minus after size |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 5 | 1 | 2 | 0 | 0 | 0 | 1 | 0 | 1 |
| 6 | 2 | 2 | 1 | 0 | 2 | 1 | 0 | 1 |
| 7 | 2 | 3 | 1 | 0 | 2 | 2 | 0 | 2 |
| 8 | 5 | 3 | 0 | 0 | 0 | 1 | 0 | 1 |
| 50 | 45 | 14 | 2 | 1 | 5 | 0 | 3 | 0 |
| 100 | 95 | 24 | 4 | 0 | 13 | 0 | 0 | 0 |
| 180 | 174 | 40 | 10 | 0 | 13 | 12 | 0 | 0 |
| 500 | 492 | 94 | 17 | 0 | 23 | 1 | 0 | 0 |
| 1000 | 992 | 167 | 36 | 0 | 41 | 1 | 0 | 0 |
| 1118 | 1110 | 186 | 42 | 0 | 48 | 1 | 0 | 0 |
| 1200 | 1194 | 195 | 34 | 0 | 36 | 2 | 0 | 0 |

The unfiltered depth at 180 in N4.21 was 44. The restricted
depth at 180 is 13, illustrating the sharper obstruction.
At 1000 the original balanced half enumeration over 167 odd
blocks has largest half size $2^{84}$; the reduced free
block half list has size $2^{18}$ and there is one core for
each feasible sign. This compares enumeration dimensions,
not measured runtimes against an infeasible run.

Data: [character-dyadic-depth.csv](../docs/computations/character-dyadic-depth.csv).
SHA-256: dbf17d4298407b6da51e8ec9f458e06fad5429a8bb8bebc827bd72f65e3738fb.
The CSV's plus/minus depths are capped; every non-survivor
is strictly below cap, giving exact (not merely bounded)
maxima. The size-plus and size-minus columns count retained
cores, not all subsets. The two exclusion columns describe
the corresponding test's decision only.

Reproduce from the repository root:
~~~sh
python3 scripts/side/character_dyadic_depth.py \
  --through 1200 --output /tmp/character-dyadic-depth.csv
cmp /tmp/character-dyadic-depth.csv docs/computations/character-dyadic-depth.csv
python3 -m pytest -q tests/test_character_dyadic_depth.py
~~~
The scan completed under Python 3.13.5 in about 169 seconds.
Four focused regression tests passed: the first checks the
known indices and the n=6 false survivor; the second checks
all base-5 log residues at precisions 3..10; the third uses
640 deterministic synthetic cases, both signs, to compare
both MITM routines with direct products (including repeated
residues and empty core/free-set cases); the fourth compares
all 8,522 assignments, including empty, through n=35
for each sign with direct complementary-factor character tests.
No assertion about all larger indices follows.

### N4.30 Factor size interval in Lean

Plain statement: [Brocard/Side/CharacterDyadicSize.lean](../lean/Brocard/Side/CharacterDyadicSize.lean)
contains the elementary natural-number endpoint implication:
if $0<D$, $DE=H$, $L\le D\le U$, then $E<D$ implies
$H<U^2$, and $D<E$ implies $L^2<H$.
The multiplication-order lemmas were checked in the online
Lean documentation. The declaration passed the pinned project build and axiom audit.
The character matrix and algorithms are separate.

Proof idea: Multiply the strict ordering between the two factors by the positive factor D. Bound D² using the endpoints of its interval.

Lean: `Brocard.CharacterDyadic.size_interval_necessary`.

## Scope, audit, references, and remaining research

The branch was resumed at 0df932a887f7086ceffc7287f8fdd9976833f9cb,
which already contained N4.19–N4.24. The live branch list
and relevant B5, B8, I4, A9, R and E digests were inspected.
The contribution is the combined sign-preserving family/depth
obstruction, not the original Legendre matrix, square-class
projection, meet-in-the-middle method, or an extension of the
repository's already larger square search. The choice of this
direction over further all-gcd dyadic window computation is
deliberate: it addresses the unit shift directly and reduces
the exponential assignment search.

Self-audit: checked the 2-block contribution to the odd-prime
rows, the sign-dependent right-hand side, the necessity of
retaining zero-column rows, nonempty-subset handling even when
residues collide, caps below the actual modulus exponent, and
the size filter's one-sided implication. The third digit test
and direct small-range assignments check common mathematical
inputs to both algorithms; they are finite evidence, not
independent proof review. The 64-bit reversal is confined to
caps at most 64. The asymptotic speed bound is conditional on
small projected nullity. No random-prime assumption is used.

References: NIST DLMF L132 [equation 27.2.3](https://dlmf.nist.gov/27.2.E3)
for the prime number theorem. The proof of (6) is supplied
above. Wilson, Legendre, and elementary quadratic characters
are used directly. Horowitz and Sahni, *Computing partitions
with applications to the knapsack problem*, JACM 21 (1974),
277–292, [DOI](https://doi.org/10.1145/321812.321823),
is the classical meet-in-the-middle literature lead; the
publication record/abstract was located, not its full text.
N4.20 supplies the earlier group and prefix method; the
algorithm correctness proof here is self-contained.
Lean multiplication lemma declarations:
[Init.Data.Nat.Basic](https://leanprover-community.github.io/mathlib4_docs/Init/Data/Nat/Basic.html).

No independent subagent or hostile-referee interface, local
full repository checkout, pinned Lean toolchain, or workspace
AGENTS/rules files was available in this continuation.
The repository AGENTS and claim schema were followed; the
full test suite, pinned lint/type check and Lean audit were
not rerun. The tested source, test and CSV were matched by
Git blob hash. The written results remain heuristic in the
registry pending independent review. The finite evidence
is registered separately as computed. Main is not modified.

The substantive remaining targets are: (i) a proof of small
projected nullity, or enough weighted control of free blocks
to force the size inequality to fail (compare B5/B8);
(ii) an unconditional signed-depth bound below $v_2(H)$ for
all admissible cores, instead of a finite scan; and (iii)
use of further characters to constrain the remaining square
blocks while retaining the sign and exact modular targets.
A low nullity is not itself an exclusion theorem: free
even blocks can have large products and deep modular
cancellations. The data do not prove an eventual rank
or depth bound.

The subsequent [hierarchical character-lifting continuation](N4-character-lifting.md)
addresses target (iii) through exact successive binary projections with
full terminal character/dyadic checks. Its own evidence and review statuses
are recorded separately.
