# R3.51–R3.58 — Anchor-free balanced rounding, contraction and scale transport

Continuation of [R3.44–R3.50](R-binary-interval-depth.md), 2026-12-10.
Parent df7907aae7a61b42e5439e811bc3ff3f320bd892; original branch base
fbbc55d9492c906d889f8704c818c675826cd9e4. Main is not modified.

The primary advance is a new scalar certificate language: instead of requiring
a full-rank system or listing rounding choices, find equal bits from differences
of valid signed forms and contract their CRT blocks. A certificate is a list of
multipliers, with at most one productive step per lost block. The independent
finite validation is exact. Written claims are heuristic pending a separate
hostile referee; the finite results are computed. R3.57 assumes ordinary abc
only. No new announcement hypothesis is invoked.

## Notation

Use M=M(s,y), H=H_t, Q=H+1<M and all k=d+1 pairwise coprime
factorial prime-power blocks q_i, including the 2-block. Define the full CRT
idempotents e_i in [0,M), so sum e_i=1+JM for an integer J. A positive root
a<=H yields x=-a or a+1, chosen to have residue zero on any chosen anchor block.
The residue bits b_i satisfy x=sum b_i e_i-kappa M, b_anchor=0, x!=0,
-H<=x<=Q. The binary vector cannot be identically zero because |x|<M.
Any coarsening of the block partition that is proved to carry constant bits
within each part can be used as the new CRT block partition.

## R3.51 — Anchor-independent signed support and sorted balanced rounding

**Plain statement:** For each positive multiplier c, every anchor has exactly
the same admissible full signed forms after extending their coefficient
vectors to annihilate the all-ones allocation. Existence of such a form can
be decided by sorting k remainders instead of enumerating rounding choices.

**Proof idea:** Extend coefficients h on nonanchor blocks uniquely by
sum h_i=cJ. Set A_i=M h_i-c e_i, P=sum max(0,A_i), N=sum max(0,-A_i).
Then sum A_i=-c and N=P+c. For anchor a, the R3.46 support bounds for
M f=M(sum h_i b_i-c kappa) are

$$
u=P-\max(0,A_a)+cQ,\qquad
-\ell=N-\max(0,-A_a)+cH.
$$

Both equal P+cQ minus nonnegative terms, one of which is zero. Thus
max(u,-ell)=P+cQ for every anchor, and the criterion is precisely

$$ P+cQ<M. $$

This uses full coefficients for which the form vanishes on the trivial
allocation (all bits one, kappa=J), although the actual anchored system
has the anchor bit zero. Conversely any signed form in R3.46 has this unique
extension. If the multiplier is negative, negate the form; c=0 gives only
the zero valid form. Setting every bit zero shows that positive c must satisfy
cQ<M. Since H>=1, the inequality implies both P<M and N<M, hence
|A_i|<M at all blocks, even the omitted anchor.

Write c e_i=M a_i+r_i with 0<=r_i<M. Then h_i is a_i or a_i+1,
with no upward rounding allowed when r_i=0. The number of upward roundings
is fixed by the sum condition:

$$ j=cJ-\sum a_i=(\sum r_i-c)/M. $$

Since 0<c<M and the residue sum is congruent to c modulo M, 0<=j<k;
there are strictly more than j positive remainders. For an upward set A
of size j, P=sum_{i in A}(M-r_i), so the minimum is attained by choosing
the j largest remainders. Ties may be resolved in index order. If this
minimum fails, every possible valid form fails. Otherwise the chosen form
is valid. One sort and one scan suffice (O(k log k) comparisons/arithmetic
operations after residue construction, with separate big-integer costs).

## R3.52 — Exchange graph, affine hull and monotone contraction

**Plain statement:** The full equality information from unit exchanges of
valid forms at one multiplier has at most one nontrivial connected component.
A spanning star can be constructed without enumerating the valid forms.
Iterating the contractions of these components is sound and order independent
for any fixed finite multiplier set.

**Proof idea:** Let A be the optimal upward set from R3.51, B the positive
remainders outside A, and let Delta=M-cQ-P>0 be its slack. Replacing
i in A by j in B raises P by r_i-r_j>=0. The alternate form is valid iff

$$ r_i-r_j<\Delta. $$

Its difference from the original form is the coordinate exchange
h_j+1,h_i-1, with identical c. Both forms vanish on every genuine assignment,
so b_i=b_j. All valid upward sets A' can be compared to A by a matching of
A\\A' with A'\\A. The sum of the nonnegative individual exchange costs equals
P(A')-P(A)<Delta. Hence each exchange itself is valid from A, and the
difference between any valid form and the optimal one is a sum of these
exchange differences. Conversely each such exchange is an actual valid form
difference. This characterizes the affine hull of all valid coefficients.

If A or B is empty, there are no exchanges. Otherwise let i_* be a
smallest remainder in A and j_* a largest remainder in B. For any edge
(i,j), (i,j_*), (i_*,j), and (i_*,j_*) are also edges. Thus all nonisolated
vertices form one component, with a spanning tree given by the two stars
centered at i_* and j_*. The affine hull dimension is the size of that
component minus one, or zero when no exchange is possible. Including c in
the form, its linear span has one further dimension. Sorting followed by
linear scans determines the whole component; no pair or mask enumeration
is necessary for production verification.

If the bits of a group G are equal, replace its coprime blocks by their
product and idempotent E_G=sum_{i in G} e_i mod M. Put
sum_{i in G} e_i=E_G+t_G M, and transport any valid full form by
h'_G=sum_{i in G}h_i-c t_G. Then A'_G=sum_{i in G}A_i, and the new sum
of positive parts is at most P. Its sum condition is correct because
J'=J-sum t_G. Thus every previously valid form remains valid on contraction.
If two forms differed by a unit exchange, their images either coincide
(when both coordinates have been merged) or differ by an exchange of the
new coordinates. The affine-hull result shows that any such exchange is
included in the component of the newly optimal form. It follows that
every contraction operator for a multiplier is monotone under coarsening.
For a fixed finite set of multipliers, start at singletons, apply any
productive contraction until none is possible. Each productive step reduces
the block count. Every applied equality must hold in every common closed
coarsening of the original partition (induction using monotonicity). Thus
the final common closed partition is the least such coarsening and is
independent of the order, provided all multipliers are checked before
declaring closure. This is a closure theorem, not an efficient way to
discover a good multiplier set.

The older R3.44 positive peeling step is included: for an anchor and a
positive signed multiplier, take the base form from flooring its nonanchor
coefficients, or negate for the opposite sign. The no-wrap and large-residue
inequalities give a valid form and a valid form with one corresponding
coefficient changed by one. Their full extensions differ by an exchange
with the anchor. The same argument applies after contraction. Full collapse
implies all bits equal; anchoring then forces x divisible by M, contrary
to 0<|x|<=Q<M. This strictly generalizes the previous positive peeling as
shown by R3.53.

Verification input consists of s,t,y and a sequence of positive integers,
at most k-1 productive steps. At each step reconstruct the sorted optimal
form and the spanning component, merge, recompute group residues by summing
modulo M, and require eventual collapse to one block. The mathematical
component construction is O(k log k) per step plus residue arithmetic;
the simple implementation uses uncompressed union-find and has a conservative
O(k^2) arithmetic bound per step. No enumeration of assignments or other
rounding patterns occurs in this verifier. Discovery by scanning all
c<=floor((M-1)/Q) is in general exponential in the bit length of that cap.

## R3.53 — Exact contraction certificates and complete finite census

Two exact arithmetic paths (sorted star construction versus exhaustive
anchor-specific signed-form enumeration and comparison of actual exchanges)
agree on the following examples and all selected finite cases:

| s | t | y | multiplier list | group counts |
|---:|---:|---:|---|---|
| 50 | 66 | 17 | 15, 15 | 7, 4, 1 |
| 24 | 36 | 23 | 30, 4, 1, 1 | 9, 7, 4, 2, 1 |

The first result reaches the exact maximum endpoint of M(50,17), although
R3.45 exhausted every anchor and multiplier without finding any initial
positive peeling step there. Of all positive c<=1238 only c=15 repeated
to closure succeeds; there are 231 valid full forms over these c. The first
merge joins zero-based block indices 2,4,5,6. The second merges all remaining
groups. The second result reaches the exact maximum endpoint of M(24,23);
all 19 initial valid signed forms have rank 8 in dimension 9 by R3.47.
No single c<=508 repeatedly applied collapses that prefix, but the four
steps do. Exhaustively enumerating each anchor's forms gives exactly the
same extended full coefficient set in both examples, for every eligible c.
The least-root oracle agrees with independent unitary-split enumeration.

Finite census: every 8<=s<=80 and prime 5<=y<=min(s,31), retain prefixes
whose least root r exceeds H_s and whose exact maximal excludable endpoint
t>=s has 1<=floor((M-1)/(H_t+1))<=3000. Find r by additive CRT enumeration
and independently by unitary divisor splits; verify H_t<r<=H_{t+1}
with independent height calculations. There are exactly 401 selected
(s,y) cases. Simultaneously contract all valid exchanges from all eligible
positive multipliers until closure; the two implementations agree on
every final partition and every intermediate group count. **390 collapse
completely; 11 stall**, all at singleton partitions with no first
productive exchange. Maximum simultaneous productive rounds is three.
This selected finite population is not a statistical model for asymptotic
success. In particular M(26,23), through 40, has 9 blocks, cap 223,
least positive root 578852672269683076890624, and no exchange under any
eligible c. All eleven explicit counterexamples to completeness are in
docs/data/r3-contraction-validation.json. Other methods may still certify
them; this is a limitation only of the exchange/merge criterion.

Controls: known solution indices 4,5,7 retain more than one group; both
demonstrations reject the successor endpoint, zero/boolean multiplier,
and truncated multiplier list. Both methods agree on each full
one-multiplier census. The complete scan with controls took 5.035 seconds
on Python 3.13.5. Verification uses only the standard library. The
exhaustive reference is capped at eleven blocks and is used only for
validation, never for a large production certificate.

## R3.54 — Exact scale transport and dual nearest-plane discovery

**Plain statement:** A basis of the rounded CRT lattice at scale T
transports exactly to a basis at any other positive integer scale U,
without rediscovering its integer coefficient matrix. This provides a
practical route to much smaller multiplier certificates.

**Proof idea:** Write the same row in standard coordinates (u,-kappa):
z=sum u_i w_i(T)-kappa T. Compute

$$ z'=\frac{U}{T}\left(z-\sum u_i w_i(T)\right)+\sum u_i w_i(U). $$

The quotient in parentheses divided by T is integral by membership.
The map preserves (u,-kappa) exactly, with inverse obtained by exchanging
the scales. Therefore it is a group isomorphism taking bases to bases.
The real determinant changes by U/T, consistent with the new covolume.
One may reduce each transported matrix before taking the next step.

For a real target tau in the dual lattice's ambient space, let B_i denote
primal basis rows, B_i^* their Gram--Schmidt rows and mu_{ij} the primal
projection coefficients. Let D_i be the dual basis columns of B^-1.
Nearest-plane approximation in the reversed dual basis can be implemented
without computing its complete inverse: process i in increasing order,

$$
v_i=B_i\cdot\tau-\sum_{j<i}\mu_{ij}\epsilon_j,\quad
a_i=\operatorname{round}(v_i),\quad \epsilon_i=v_i-a_i.
$$

Indeed <B_i,D_j>=delta_ij, so <B_i^*,D_j>=0 for j>i and equals 1 for
j=i, by the triangular orthogonalization recurrence. The residual's
projection onto B_i^* therefore equals epsilon_i and is unaffected by
later choices. Its squared Euclidean norm is at most
(1/4) sum_i ||B_i^*||^-2. The needed multiplier is
c=abs(sum_i a_i (T B^-1)_{last,i}). Only this last row is needed, obtained
by exact fraction-free elimination and verified by row-times-basis
multiplication. It is an integer because the rounded lattice has index T.
No bound on the resulting multiplier or its support success is asserted
from this discovery heuristic.

Experiment: start from archived R3.23 basis, 109 dimensions, T=2^1962.
Take 41 exact transports lowering the exponent by 16 each time; apply
floating-point LLL size reductions/swaps with delta=0.95, rejecting unsafe
integer operations; check membership on the next transport. At exponents
1706,1578,1450,1354,1306 test targets with first d coordinates
-j/(20d), j=2..18, and last coordinate shift/(20d), shift=-3..3.
Estimate the contraction margin in floating point to rank candidates.
At exponent 1306, j=10, shift=0 gave the best discovered c (1287 bits).
Approximate score log2(max passing cQ/M)-log2(c) was -1294.71945.
A weaker independent-rounding/LLL-delta=0.75 probe only reached 110094.
The successful experiment executed the arithmetic algorithm in a JavaScript
runtime through the repository connector. The Node CLI wrapper is provided
in scripts/arithmetic/discover_contraction_multiplier.mjs; the Node wrapper
itself was not executed against the full repository checkout in this
continuation. Floating-point reduction is a discovery method, not trusted
proof code. The resulting integer is checked exactly, independently of
whether reduction achieved the Lovasz conditions.

## R3.55 — New one-multiplier interval through 110142

For M(100001,599), one 1287-bit positive multiplier (in
docs/data/r3-contraction-large.json) contracts all 109 blocks in a single
step. It certifies **100001 through 110142 inclusive**, 10142 indices.
This is 142 indices past R3.23 and 78 past R3.45's 110064 endpoint.
The magnitude takes 161 binary bytes (the original basis JSON was 85070
bytes; this comparison excludes multiplier parameters and compares
binary magnitude to JSON). The same c also passes the original R3.44
positive-residue test with the 2-block anchor. The two old exact arithmetic
paths (integer residues and independently reconstructed rational fractions)
agree on its maximal allowed height (842945 bits). All three methods
reject endpoint 110143. This is the exact last endpoint for this particular
one-multiplier method, not the least-root endpoint of this large modulus.
No global published search extension or Lean-certified interval extension
is asserted. Recorded wall times in-process: new contraction 4.327 s,
old integer method 3.606 s, old rational reference 4.274 s (Python 3.13.5);
a replay via the committed helper also passed.

## R3.56 — Unconditional obstruction to a generic LLL-gap argument

**Plain statement:** For the weighted lattice of R3.48, the normalized
shortest squared norm has an explicit upper bound whose logarithm is
sublinear in the dimension for every fixed beta/2<alpha<1. Hence no
lower bound on that particular shortest norm can reach the sufficient
generic fixed-delta LLL gap requirement asymptotically.

**Proof idea:** For any nonanchor block q_i write e_i=M r_i/q_i. The
nonzero vector u=q_i times the i-th coordinate unit vector,
z=q_i w_i-Tr_i is in the rounded lattice. It reconstructs x=0 and is
usually highly nonbinary. Nearest rounding gives |z|<=q_i/2, so

$$ \frac{\lambda_1^2}{WL^2}
\le q_i^2(\ell_i/W+1/(4L^2)). $$

For a prime p comparable to y (e.g. the largest prime <=y), Legendre
valuation is at most s/(p-1), so log q_i=O(s log y/y).
The prime number theorem gives k asymptotic to y/log y as y grows.
Thus log(lambda_1^2/(WL^2))=O(s^(1-alpha) log s) as an upper bound,
and the upper bound divided by k tends to zero for alpha>1/2.
For an exact fixed-delta LLL reduced basis, the adjacent Gram--Schmidt
squared lengths satisfy g_i<=g_{i+1}/(delta-1/4); therefore
min g_i>=(delta-1/4)^(k-1) lambda_1^2 (since g_1>=lambda_1^2).
To guarantee a Gram lower bound >2WL^2 from this generic inequality
would require lambda_1^2/(WL^2)>2(delta-1/4)^(-(k-1)).
Its log grows linearly in k, impossible for the explicit upper bound.
This does not say LLL fails to generate actual certificates, only that
this generic approximation-factor route cannot prove it always succeeds.
It remains compatible with R3.48's conditional divergence. For the standard
Gram--Schmidt decay inequality see Chris Peikert, *Lattices in Cryptography*,
Lecture 2, Lemma 3.2 and Corollary 3.3, p.5:
https://web.eecs.umich.edu/~cpeikert/lic13/lec02.pdf .
The inequality is also proved directly from Lovasz plus size reduction here.

## R3.57 — Centered exact CRT ellipsoid and a direct ordinary-abc gap

**Plain statement (conditional on ordinary abc):** Fix 1<beta<2,
beta/2<alpha<1, cutoff y comparable to s^alpha, s<=t<=beta s, and
any fixed delta>0. Consider the exact (unrounded) anchored CRT lattice
of integer pairs (u,x) with q_0|x and q_i|(x-u_i), i>=1.
For ell_i=bit_length(q_i), W=sum ell_i, define the centered squared
distance

$$
D(u,x)=\frac{1}{W}\sum_{i=1}^{d}\ell_i(2u_i-1)^2
+\delta\left(\frac{2x-1}{2H+1}\right)^2.
$$

Then, uniformly over the stated parameters,

$$
\liminf_{s\to\infty}\ \min_{(u,x)\ne0}D(u,x)
\ge 1+8\left(1-\frac{\beta}{2\alpha}\right).
$$

Every genuine nonzero binary assignment has D<=1-ell_0/W+delta.
For delta<8(1-beta/(2alpha)) the ball through the binary-assignment
budget eventually contains only the zero lattice point (the center is
not the origin). This is a constant relative closest-vector gap, not the
diverging shortest-vector gap of R3.48, and it needs only the ordinary
adjacent-integer abc inequality, not polynomial abc in varying degree.

**Proof idea:** Fix gamma with 0<gamma<8(1-beta/(2alpha)). If a point
has D<=1+gamma, then every integer (2u_i-1)^2>=1, and when u_i is
not 0 or 1 its square is >=9. The total bit mass of bad blocks is
therefore at most B_bad=(gamma W+ell_0)/8. Also each |u_i|=O(sqrt W)
and |2x-1|<= (2H+1)sqrt((1+gamma)/delta). Every q_i eventually exceeds
O(sqrt W) uniformly (q_i>=2^(floor(s/y)-2)); q_0>1. Hence x=0 implies
all u_i=0; x=1 is impossible. Otherwise put B=max(|x|,|x-1|)>=2.
The good-block product M_G, including anchor, divides the nonzero
integer x(x-1). Set S=M_G/rad(M_G). Then
rad(|x(x-1)|)<=B^2/S. Ordinary abc applied to 1+(B-1)=B implies

$$ S^{1+\varepsilon}<K_\varepsilon B^{1+2\varepsilon}. $$

Since ell_0=O(s)=o(W), and W log 2=log M+O(k), the logarithmic lower
bound on S is [alpha(1-gamma/8)+o(1)]s log s (rad(M)<=exp(y log y)).
The upper bound on log B is (beta/2+o(1))s log s, from the height bound
and Stirling. Choose fixed epsilon>0 such that
(1+epsilon)alpha(1-gamma/8)>(1+2epsilon)beta/2. Such epsilon exists
by the strict choice of gamma. This contradicts the adjacent-integer abc
inequality for all sufficiently large s, uniformly. Let gamma increase
to the stated limit to obtain the liminf. The zero point's distance is
1-ell_0/W+delta/(2H+1)^2, within the genuine-assignment budget.

For alpha=3/5 and beta=11/10, the limit lower bound is 5/3. Choose
delta=1/10, gamma=1/2, epsilon=1/50: the leading-coefficient margin is
7/4000>0. Thus D<=3/2 eventually admits only zero, whereas every binary
candidate has D<=11/10. There is also a finite exact test in terms of
the ordinary abc constant at epsilon=1/(j+1): choose integer upper
bounds b>=floor((gamma W+ell_0)/8), B_0>=B and ensure the elementary
x=0,1 exceptions above. Since S>=M/(2^b rad(M)), the inequality

$$
M^{j+2}\ge K_{1/(j+1)}^{j+1} B_0^{j+3}
(2^b\operatorname{rad}M)^{j+2}
$$

is sufficient for exclusion. If a positive real abc constant is known,
one can use an integer upper bound for it in that comparison. No numerical
abc constant is asserted or inferred here. For an even power p>=2,
the same bad-mass proof using |2u_i-1|^p and the same height term replaces
8 by 3^p-1 (a centered score, not a quadratic metric when p>2).
It does not overcome the dimension-dependent generic approximation
obstruction. Efficient certificate discovery and an effective onset remain
open.

### R3.58 Centered square of a nonbinary integer

**Plain statement:** For every integer $u$ outside $\{0,1\}$, $(2u-1)^2\ge9$.

**Proof idea:** Such an integer satisfies $u\le-1$ or $u\ge2$. The centered value $2u-1$ is at most $-3$ in the first case and at least $3$ in the second. Its square is at least nine in either case.

**Lean:** `Brocard.binary_centered_square_ge_nine`. [Proof source](../lean/Brocard/Arithmetic/BinaryCenteredPenalty.lean)

## Reproduction, evidence and limits

From repository root, standard-library Python verification:

~~~sh
python3 -I scripts/arithmetic/prefix_contraction.py --scan
python3 -I scripts/arithmetic/prefix_contraction.py --certificate docs/data/r3-contraction-large.json
python3 -I scripts/arithmetic/check_contraction_large.py
~~~

Optional discovery replay (Node.js >=20, not needed by any verifier):

~~~sh
node scripts/arithmetic/discover_contraction_multiplier.mjs docs/data/r3-prefix-basis-100001-110000.json
~~~

Exact source/data hashes checked against the locally executed Python files:
prefix_contraction.py Git blob 81399551810442444c97213363b3dbfbf6b61031;
check_contraction_large.py a6bb513acc239e60f3079acfec47ecc90b708c95;
small validation ea91a94148ac15a3da206d77e8cfddfc4df87290;
large input 10f37f7801754d026c2b4dba99b9ba055c56ac9d;
large validation df7359d592421c1239480361f33f4c48e6f7408b.
Recorded timings are not deterministic.

R3.51, R3.52, R3.54, R3.56, R3.57 are written proofs or discovery
arguments awaiting a separate hostile-referee review; registry status
heuristic. R3.53 and R3.55 are computed, with two distinct exact arithmetic
paths and exact stated scopes. R3.58 is an unbuilt Lean draft. No human
or separate agent review is claimed in this continuation. Native
authenticated git and the pinned Lean/Lake build/cache, workspace-wide
AGENTS and mathematics rules were unavailable; repository-specific rules
were read. Full metadata checker and pinned lint/type checks were not run
against a reconstructed complete checkout; generated metadata is updated
using the checked-in rendering conventions and old SQL entries preserved.
No proof status is upgraded on that basis.

Open direction: extend closure from pair equalities to general integer
linear consequences on groups, especially the eleven no-first-exchange
examples. Seek a uniform structural existence theorem for a short
multiplier list, not a lower bound sufficient for the generic LLL
approximation factor. Neither the 390/401 finite statistic nor the
conditional centered gap is such a theorem.

## R3.59 — Complete signed-form diagnostic for the eleven contraction stalls

A final finite diagnostic tests the remaining eleven no-first-exchange
cases from R3.53 using the complete signed-form system. Since the cases
stall at singletons, every positive multiplier has at most one valid
full form (R3.52). Two methods independently construct the full form
sets: exhaustive anchored rounding choices and sorted optimal full
rounding. The two sets agree at every multiplier. After anchoring,
each form has coefficients (-c,h_1,...,h_d) on (kappa,b_1,...,b_d).
One method directly checks every nonzero binary mask and recovers
the integral kappa from a form. The other performs exact rational
RREF, placing kappa first, then enumerates only the free bit variables
and reconstructs the pivot coordinates. These produce identical sets
of integer-kappa binary survivors.

| s | t | y | Forms | Rank | Free bits | Nonzero binary survivors |
|---:|---:|---:|---:|---:|---:|---:|
| 26 | 40 | 23 | 4 | 4 | 5 | 8 |
| 31 | 48 | 31 | 4 | 4 | 7 | 5 |
| 32 | 47 | 23 | 8 | 7 | 2 | 1 |
| 32 | 50 | 31 | 4 | 4 | 7 | 10 |
| 38 | 56 | 23 | 6 | 5 | 4 | 1 |
| 40 | 62 | 31 | 7 | 7 | 4 | 3 |
| 41 | 62 | 31 | 7 | 7 | 4 | 3 |
| 45 | 66 | 29 | 12 | 8 | 2 | 0 |
| 48 | 71 | 31 | 8 | 6 | 5 | 3 |
| 56 | 84 | 31 | 1 | 1 | 10 | 31 |
| 65 | 94 | 29 | 5 | 5 | 5 | 6 |

Every surviving point in the other ten cases has reconstructed x outside
[-H,H+1]. Thus the full linear system by itself excludes one additional
case; height reconstruction excludes the others. Both independent CRT
least-root oracles verify the exact endpoint and its successor. This is
a bounded closeout diagnostic, not a polynomial-time method in arbitrary
dimension; in particular the rank-one example still has ten free bits.
A survivor of just the equations is not a Brocard solution.
[Script](../scripts/arithmetic/check_contraction_stalls.py) ·
[Exact output](../docs/data/r3-contraction-stalls.json) ·
[Final handoff](../docs/research/R3-final-closeout.md).

~~~sh
python3 -I scripts/arithmetic/check_contraction_stalls.py
~~~
