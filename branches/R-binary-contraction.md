# R3.51–R3.66 — Signed rounding, contraction and exact height

Continuation of [R3.44–R3.50](R-binary-interval-depth.md), 2026-12-10.
Parent df7907aae7a61b42e5439e811bc3ff3f320bd892; original branch base
fbbc55d9492c906d889f8704c818c675826cd9e4. Main is not modified.

R3.51–R3.59 develop a scalar certificate language: instead of requiring
a full-rank system or listing rounding choices, find equal bits from differences
of valid signed forms and contract their CRT blocks. A certificate is a list of
multipliers, with at most one productive step per lost block. The independent
finite validation is exact. Written claims are heuristic pending a separate
hostile referee; the finite results are computed. R3.57 assumes ordinary abc
only. No new announcement hypothesis is invoked.

R3.60–R3.66 develop separate equations for the two anchored orientations,
give a written proof for the archived rank-one stall, and construct
independent signed equations at factorial height.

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

### R3.60 — Signed equations for each orientation

**Plain statement:** The two orientations of the anchored factorial congruence
can use different signed equations. For a fixed positive multiplier, sorting
remainders gives the best roundings at each of at most two adjacent counts of
upward roundings. Exchanges within a count give equalities between bits.
When both counts are feasible, the two optimal rows also force one bit to
zero.

**Proof idea:** Write \(Q=H+1<M\), and let \(e_i\) be the nonanchor CRT
idempotents. A positive root \(a\le H\) gives exactly one anchored
\(x\in\{-a,a+1\}\). Write \(x=\sum_i e_i b_i-\kappa M\), with binary \(b_i\)
and integer \(\kappa\). Use the rectangle \(-L\le x\le U\), where
\((L,U)=(0,Q)\) for \(x>0\) and \((L,U)=(H,0)\) for \(x<0\).
The larger rectangle with \((L,U)=(H,Q)\) tests both signs together.

For integers \(c>0\) and \(h_i\), set \(A_i=Mh_i-ce_i\),
\(P=\sum_i\max(0,A_i)\), and \(N=\sum_i\max(0,-A_i)\). The identity
\[
 M\bigl(\sum_i h_i b_i-c\kappa\bigr)=\sum_i A_i b_i+cx
\]
shows that
\[
 P+cU<M,\qquad N+cL<M
\]
force the integer in parentheses to vanish throughout the selected
orientation. Call these the support inequalities.

Write \(ce_i=Mf_i+r_i\) with \(0\le r_i<M\), and put \(S=\sum_i r_i\).
The support inequalities force \(|A_i|<M\) at each coordinate.
Consequently \(h_i=f_i\) or \(f_i+1\), with the latter allowed only when
\(r_i>0\). For an upward set \(I\) of size \(j\),
\[
 P=jM-\sum_{i\in I}r_i,\qquad N=S-\sum_{i\in I}r_i.
\]
At fixed \(j\) taking the \(j\) largest positive remainders minimizes
both. Moreover \(N-P=S-jM\in(-M,M)\), so only
\(\lfloor S/M\rfloor\) and \(\lceil S/M\rceil\) need testing, once each.
Discard any count exceeding the number of positive remainders.

For a feasible count \(j\), let \(I_j\) be the sorted choice, using one fixed
tie order. Its slack is \(\Delta=\min(M-cU-P,M-cL-N)>0\).
An exchange of \(i\in I_j\) for \(l\notin I_j\) with \(r_l>0\)
is valid exactly when \(r_i-r_l<\Delta\). The two equations then give
\(b_i=b_l\). Any other feasible set of size \(j\) differs by matched
exchanges whose costs are nonnegative and sum to less than \(\Delta\).
Each exchange is therefore feasible on its own from \(I_j\), and the
corresponding row difference is a sum of the exchange differences.
If an edge exists, lowering its selected remainder or raising its
unselected remainder can only lower its cost. Thus the vertex with the
smallest selected remainder connects to every nonisolated unselected
vertex. The vertex with the largest unselected positive remainder
connects to every nonisolated selected vertex. The two stars share an
edge. If both counts are feasible, the two sorted choices
are nested and their equations differ by one coordinate, forcing that bit
to zero. Together these equations and any one valid row span all rows of
this multiplier that pass the support inequalities. Sorting and constructing
the generators use
\(O(d\log(2d))\) comparisons and arithmetic operations for \(d\ge1\) bits,
apart from integer bit costs.

**Contraction.** Bits proved equal can be grouped, and a group proved zero
can join the anchor. For a nonanchor group \(G\), let
\(\sum_{i\in G}e_i=E_G+t_GM\), with \(0\le E_G<M\), and replace \(h_i\)
by \(h'_G=\sum_{i\in G}h_i-ct_G\). Then
the new quotient is \(\kappa'=\kappa-\sum_G t_Gb_G\), summing over
nonanchor groups with common bits. Thus
\(Mh'_G-cE_G=\sum_{i\in G}A_i\). The positive and negative sums in the
support inequalities can only decrease, including when terms for the
anchor group are dropped. An exchange or a zero-coordinate difference
transports to another such difference or to zero. Thus separate
contraction in the two orientations can reuse the forms it has already
found. Rows from different multipliers can yield further linear equations
by eliminating \(\kappa\).

### R3.61 — Exact height tests after grouping

**Plain statement:** With at most two nonanchor groups, the grouped congruence
has no short root in the selected orientation if and only if the multiplier
\(1\) support equations force every bit to zero on binary assignments.
With any number of groups, a partial assignment
fixing a block product greater than \(H\) has at most one possible
completion at height \(H\). One modular inverse gives that candidate.

**Proof idea:** For positive \(x\) use the remaining idempotents \(E_i\).
For negative \(x\), use \(y=-x=\sum_i(M-E_i)b_i-\kappa'M\), with
\(\kappa'=\sum_i b_i-\kappa\). In either case write \(y\) for the positive
representative, \(B\) for its ceiling (\(Q\) or \(H\)), and \(r_i\) for
the corresponding generator in \((0,M)\). For negative \(x\), a row
\(\sum_i h'_i b_i-\kappa'=0\) in the \(y\) coordinates is the same as
\(\sum_i(1-h'_i)b_i-\kappa=0\) in the \(x\) coordinates. The residual
coefficients change sign, so the support inequalities exchange sides.

If \(\sum_i r_i<M\), the least positive \(y\) is \(\min_i r_i\).
When every \(r_i>B\), the row rounding everything down and the rows
rounding just one coordinate up all pass the support inequalities.
Subtracting the first row from the others forces every bit to zero.
If \(\sum_i(M-r_i)<M\), the least positive \(y\) is
\(M-\sum_i(M-r_i)\). When this exceeds \(B\), rounding everything up
passes the support inequalities, as does rounding any one coordinate
back down. Differences again force every bit to zero. With one or two
bits at least one of these sum conditions holds. Equality with \(M\)
would make the sum of a nonempty set of the generators zero modulo
\(M\). Its residue at a block in that set is \(1\) or \(-1\), never
zero. With zero bits the anchor itself excludes the orientation.
Conversely, an actual short root satisfies every valid equation and
has a nonzero bit vector. In the positive orientation its representative
is a positive multiple of the anchor block, hence at least \(2\), as
required for \(a=y-1>0\).

For a partial assignment, translate the oriented bits into the original
conditions \(U_0\mid a\) and \(V_0\mid a+1\). When \(x>0\), a one bit
goes to \(U_0\) and a zero bit to \(V_0\), including the anchor. When
\(x<0\), a zero bit goes to \(U_0\) and a one bit to \(V_0\). The products
are coprime. If \(V_0>1\), take \(r\) to be the representative of
\(-U_0^{-1}\pmod{V_0}\) in \(\{1,\ldots,V_0\}\). If \(V_0=1\), put
\(r=1\). The positive candidates are exactly \(a=U_0r+jU_0V_0\) with
integers \(j\ge0\). This also covers \(U_0=1\). If \(U_0>H\) or
\(V_0>H+1\), the assigned product on that side excludes the candidate.
If \(U_0V_0>H\), only \(U_0r\) can survive. Check its height and then
all remaining congruences directly.

### R3.62 — A written certificate for the rank-one stall

**Plain statement:** For \(M=M(56,31)\), there is no positive root of
\(M\mid a(a+1)\) through \(H(84)\). Both orientations are excluded by
substitution in the signed equations of R3.60. This is the R3.59 example
whose common signed system has rank one and leaves 31 nonzero binary
assignments.

**Proof idea:** Use the 2-block as anchor. Apply the rows below to the
appropriate sign. A few equations between the free bits force all of
them to vanish. The argument certifies the modulus and height directly.
It uses the R3.59 stall for comparison.

In increasing prime order \(2,\ldots,31\), the blocks are
\[
 (2^{51},3^{26},5^{13},7^9,11^5,13^4,17^3,19^2,23^2,29,31).
\]
The inverse numerators \((M/q_i)^{-1}\bmod q_i\) on the nonanchor blocks
are \(1023394344764,974660888,19525743,106863,7516,4102,3,232,4,23\).
These verify the idempotents by multiplication modulo the displayed
blocks. To check the support bounds using small integers, put \(D=10^8\).
The lower numerator bounds for \(e_i/M\) at denominator \(D\) are
\[
 l=(40261540,79844219,48386611,66353515,26315605,
 83492774,831024,43856332,13793103,74193548).
\]
The upper numerators are \(l_i+1\). Also \(Q/M<83212/D\).
For this comparison, multiplying the blocks gives
\(84!<4b(b-1)\) with \(b=\lfloor83212M/D\rfloor\), so \(Q<b\).

The table gives upper bounds for \((N+cL)/M\) and \((P+cU)/M\) in
units of \(1/1000\). To reproduce a row, start with the intervals
\([Dh_i-c(l_i+1),Dh_i-cl_i]\) for \(DA_i/M\). Sum the positive
upper ends and the magnitudes of the negative lower ends. Add
\(83212c\) on the upper side for \(x>0\) or the lower side for
\(x<0\), divide by \(10^5\), and round upward.

| Sign of \(x\) | \(c\) | \(h\) on the nonanchor primes | Lower magnitude | Upper bound |
| --- | ---: | --- | ---: | ---: |
| \(+\) | 30 | \(12,24,15,20,8,25,0,13,4,22\) | 929 | 755 |
| \(+\) | 110 | \(44,88,53,73,29,92,1,48,15,82\) | 928 | 958 |
| \(+\) | 114 | \(46,91,55,76,30,95,1,50,16,84\) | 946 | 887 |
| \(+\) | 194 | \(78,155,94,129,51,162,1,85,27,144\) | 854 | 998 |
| \(+\) | 333 | \(134,266,161,221,87,278,3,146,46,247\) | 967 | 741 |
| \(+\) | 422 | \(170,337,204,280,111,352,4,185,58,313\) | 973 | 998 |
| \(+\) | 616 | \(248,492,298,409,162,514,5,270,85,457\) | 799 | 970 |
| \(+\) | 624 | \(251,498,302,414,164,521,5,274,86,463\) | 970 | 961 |
| \(-\) | 30 | \(12,24,15,20,8,25,0,13,4,22\) | 954 | 731 |
| \(-\) | 80 | \(32,64,39,53,21,67,1,35,11,59\) | 886 | 957 |
| \(-\) | 124 | \(50,99,60,82,33,104,1,54,17,92\) | 905 | 914 |
| \(-\) | 159 | \(64,127,77,105,42,133,1,70,22,118\) | 972 | 888 |
| \(-\) | 217 | \(88,173,105,144,57,181,2,95,30,161\) | 895 | 913 |
| \(-\) | 244 | \(98,195,118,162,64,204,2,107,34,181\) | 785 | 900 |
| \(-\) | 248 | \(100,198,120,165,65,207,2,109,34,184\) | 813 | 833 |
| \(-\) | 333 | \(134,266,161,221,88,278,3,146,46,247\) | 613 | 833 |
| \(-\) | 372 | \(150,297,180,247,98,311,3,163,51,276\) | 878 | 907 |

For \(x>0\), eliminate using columns
\((\kappa,b_3,b_5,b_7,b_{11},b_{13},b_{17},b_{19},b_{23},b_{29},b_{31})\).
Writing \(u=b_{19},v=b_{23},w=b_{29},z=b_{31}\), the seven pivot
expressions in order are
\[
 8u-3w-5z,\quad
 4u-v-2w-3z,\quad u+v-2z,\quad u,\quad u-w+z,\quad
 u-z,\quad 5u-v-2w-4z.
\]
The bit \(b_{13}=u-z\) gives \(z\le u\). If \(u=0\), \(b_{11}=-w\)
and \(b_3=-v-2w\) give \(v=w=0\). If \(u=1,z=0\), then \(b_5=1+v\)
forces \(v=0\) but \(b_3=4-2w\ge2\). If \(u=z=1\), then \(b_{11}=2-w\)
and \(b_5=v-1\) force \(w=v=1\), giving \(b_3=-2\).

For \(x<0\) the pivot columns in the same order are
\((\kappa,b_3,b_7,b_{11},b_{13},b_{17},b_{19},b_{23})\).
With \(w=b_{29}\) and \(z=b_{31}\), their expressions are
\[
 b_5+3w+z,\quad (3b_5+5w-z)/6,\quad
 2(w+z)/3,\quad w,\quad w,\quad w,\quad (w+z)/3,\quad w.
\]
Since \(w+z\le2\), \(b_{19}=(w+z)/3\) forces \(w=z=0\).
Then \(b_3=b_5/2\) forces both bits to zero. Thus both orientations
have only the zero assignment, which cannot represent a positive root.

**Remaining obligation.** R3.60 decides which rows a supplied multiplier
can contribute. A uniform result still needs to bound the residual
assignments after both sets of equations or construct multipliers with
enough information on an unbounded family of factorial prefixes. The
[exponent-capacity work](https://github.com/glorpware/brocard-problem/blob/70ec5f776891ada854228489660efbba706191c8/branches/H-sharp-exponent-capacity.md#h512-a-matching-constructive-threshold-for-nearly-equal-coprime-factors)
constructs whole-block factorizations whose relative size tends to one.
The [exact Pell dilation work](https://github.com/glorpware/brocard-problem/blob/efdefa4ed31b2f65324732505956802675615c9e/branches/A-pell-exact-dilation-spectrum.md)
supplies families preserving the internal valuations. Both leave room for
the exact size or residue condition in R3.61 to be decisive. The worked
certificate only concerns the archived interval.

### R3.63 — The sharp four-block case for repeated multiplier \(1\)

**Plain statement:** For at most four groups including the anchor, repeated
use of the multiplier \(1\) equations and group contraction certifies
nonexistence of a short root in either chosen orientation whenever the
grouped congruence has no such root. This threshold is sharp for
general grouped coprime moduli.

**Proof idea:** R3.61 handles at most two nonanchor groups. With three,
use its positive representative \(y\), generators \(r_i\), and ceiling
\(B\). Assume no short root. Each singleton has \(r_i>B\), and no pair
sum equals \(M\) because its residue at a selected block is \(1\) or
\(-1\). A pair with sum greater than \(M\) has sum greater than \(M+B\).
A row rounding one coordinate up is valid exactly when the other two
generators have sum less than \(M\). A row rounding two coordinates up
is valid exactly when their sum exceeds \(M+B\). These equivalences
follow directly from the support inequalities.

- If all pair sums are less than \(M\), all three single-upward rows
  are valid. Taking differences makes all three bits equal.
- If all pair sums are greater than \(M\), all three double-upward rows
  are valid. Their differences again make all bits equal.
- If both kinds of pair occur, both counts are feasible. The nested
  optimal rows of R3.60 force one bit to zero.

In the first two cases only one nonanchor group remains after
contraction. In the third there are at most two. R3.61 finishes
the exclusion. Every equation and contraction is necessary for a
short root, so a genuine root cannot be excluded by this procedure.

**Failure at five blocks.** Take anchor \(q_0=29296\) and other
blocks \(11,13,17,19\). Set \(M=q_0\cdot11\cdot13\cdot17\cdot19\),
\(H=\lfloor M/100\rfloor\), and choose the positive orientation
\(B=H+1\). The generators divided by \(M\) are \(6/11,7/13,9/17,10/19\).
Indeed \(q_0\) has the residues \(3,7,5,17\) at the four primes, and
multiplying each numerator by \(M/q_i\) gives \(1\bmod q_i\).
All four normalized generators lie in \((0.52,0.55)\). A sum of \(j\)
of them, for \(j=1,2,3,4\), lies in
\((0.52j,0.55j)\). Its fractional part is always greater than \(0.02\),
so no positive representative is at most \(B\), since \(B/M<0.02\).
For \(c=1\), a row
with at most two upward roundings has negative mass greater than
\(1.04M\). A row with at least three has positive mass greater than
\(1.35M\). Neither can pass the support inequalities. No contraction
can start from multiplier \(1\) in this orientation. This example
concerns the general grouped congruence.

### R3.64 — All signed rows can leave assignments outside the height interval

**Plain statement:** There is an infinite family of grouped coprime moduli
with five blocks where the positive orientation has no short root, but
the complete set of multiplier support equations from R3.60 leaves
nonzero binary assignments. These equations imply no equality of two
different bits and force no individual bit to zero. Reconstructing the
height excludes every surviving assignment.

**Proof idea:** Take nonanchor blocks \(25,47,59,73\) with product
\(D=5060725\). For each integer \(t\ge0\), take anchor
\(q_0=4100141+tD\) and \(M=q_0D\). The anchor residues \(16,2,54,23\)
show that it is coprime to the other blocks. The inverse numerators on
those blocks are \(9,35,44,65\), as checked by multiplication with
\(M/q_i\) modulo \(q_i\). Consequently their idempotents divided by \(M\)
are \(\rho=(9/25,35/47,44/59,65/73)\), independent of \(t\).
Set \(H=\lfloor103M/1000\rfloor\) and \(B=H+1\). Then
\(103/1000<B/M<104/1000\).

For the positive orientation, \(P+cB<M\) implies \(c\le9\).
The table lists the two possible upward counts and their best pairs
\((DP/M,DN/M)\). Compute the remainders by taking \(cD\rho_i\bmod D\).
The sums and counts in R3.60 give the entries. A check against
\(103/1000<B/M<104/1000\) accepts the marked counts throughout the family.

| \(c\) | Lower upward count and pair | Higher upward count and pair |
| ---: | --- | --- |
| 1 | \(2:(1841225,5590486)\) | \(3:(3133325,1821861)\), passes |
| 2 | \(2:(2526203,4964000)\), passes | \(3:(5099453,2476525)\) |
| 3 | \(1:(1663800,2790133)\), passes | \(2:(5523675,1589283)\) |
| 4 | \(2:(193450,5069044)\) | \(3:(2411850,2226719)\), passes |
| 5 | \(2:(2384545,5948675)\) | \(3:(3784320,2287725)\) |
| 6 | \(1:(2659025,4911691)\) | \(2:(5350900,2542841)\) |
| 7 | \(1:(2429148,3370350)\) | \(2:(6311348,2191825)\) |
| 8 | \(2:(386900,5077363)\) | \(3:(994187,623925)\) |
| 9 | \(1:(1458175,4837174)\) | \(2:(2965625,1283899)\) |

For \(c=1,2,3,4\) the smallest exchange costs divided by \(M\) exceed
\(384/1000,228/1000,433/1000,121/1000\), respectively. The slacks
divided by \(M\) are below \(278/1000,20/1000,363/1000,112/1000\).
Thus no exchange provides another row. The complete list of coefficient
vectors \(h\), ordered by multiplier, is
\[
 (0,1,1,1),\quad (1,1,1,2),\quad (1,2,2,3),\quad (1,3,3,4).
\]
They reduce to \(b_1=b_2+b_3\) and \(\kappa=b_1+b_4\).
The vectors \((0,0,0,1),(1,1,0,0),(1,0,1,0)\) satisfy the
equations with \(\kappa=1\). Each coordinate is one in at least one
vector, and each pair of coordinates is unequal in at least one.
Therefore equality-based contraction cannot start from this system.

The reconstructed height satisfies
\[
 \frac{x}{M}
 =(\rho_1+\rho_2-1)b_2+(\rho_1+\rho_3-1)b_3-(1-\rho_4)b_4 .
\]
The first two coefficients lie in \((104/1000,107/1000)\),
and \(1-\rho_4>109/1000\). Since \(b_2+b_3=b_1\le1\),
any assignment with \(b_4=1\) has \(x<0\) and fails the positive
orientation. If \(b_4=0\), a nonzero assignment has \(x>B\).
The family concerns grouped coprime moduli, with no factorial
specialization assumed.

### R3.65 — Which factorial prime powers a signed row can use

**Plain statement:** Replacing a prefix modulus by a multiple preserves
its signed support equations after rescaling their multipliers and
retaining the prime-power coordinates. Conversely a row at \(M\) with
multiplier \(c\) comes from the divisor \(M/\gcd(M,c)\) with a coprime
multiplier. At a factorial interval \([s,t]\), the divisor must retain
many primes.
For \(t=s\) it must retain at least
\((2e^{\gamma-1/2}-o(1))\sqrt{s}/\log s\), where \(\gamma\) is Euler's
constant.

**Proof idea:** Let \(M=dm\), keeping the same prime-power coordinates
when a prime exponent drops and a zero generator when it disappears.
Write the nonanchor idempotents as \(e_i=\bar e_i+t_i m\) with
\(0\le\bar e_i<m\). The reduced idempotents \(\bar e_i\) are one on
their surviving blocks and zero on the others. For an anchored
binary assignment, the quotient for reconstruction at \(m\) is
\(\bar\kappa=d\kappa-\sum_i t_i b_i\), since
\(x=\sum_i\bar e_i b_i-m\bar\kappa\).

For \(c=dc_0\), put \(\bar h_i=h_i-c_0t_i\). Then
\[
 Mh_i-ce_i=d(m\bar h_i-c_0\bar e_i),\qquad
 \sum_i h_i b_i-c\kappa=\sum_i\bar h_i b_i-c_0\bar\kappa.
\]
The two support inequalities at \(M\) divide by \(d\) to give
exactly the inequalities at \(m\). If \(\bar e_i=0\), the bound on
the individual reduced coefficient forces \(\bar h_i=0\).
Conversely these formulas lift every row at \(m\) using the inherited
coordinates to one at \(M\) with multiplier divisible by \(d\).
If the old anchor disappears
under reduction, the identity still gives a row acting on the
original anchored assignment. The reduced congruence by itself
then supplies no anchor. Taking \(d=\gcd(M,c)\) yields
\(\gcd(m,c_0)=1\). In the usual factorial chain this allows rows from
different submoduli with a common anchor and height to be combined
at their common multiple.

For a factorial prefix at \(s\), write \(B=\max(L,U)\), and let \(p_k\)
be the \(k\)-th prime, where \(k=\omega(m)\). A valid reduced row
requires \(m>c_0B\) by its support inequalities. In particular \(m>1\).
Using \(m\mid s!/4\), Legendre's formula, and the decreasing
function \(z\mapsto \log z/(z-1)\) on \(z>1\) gives
\[
 \frac{\log(c_0B)}{s}
 <\frac{\log m}{s}
 \le \sum_{p\mid m}\frac{\log p}{p-1}
 \le \sum_{p\le p_k}\frac{\log p}{p-1}.
\]
Both signs have \(B\ge H(t)\) when using the whole orientation box.
Fix \(1<\beta<2\), and let \(\lambda=t/s\) range in \([1,\beta]\).
Stirling's formula gives
\(\log H(t)=\tfrac12t(\log t-1)+O(\log t)\), uniformly here.
Hence \(p_k\) tends to infinity uniformly wherever valid rows exist.
The weighted prime asymptotic used in R3.20 and R4.7 now gives
\[
 p_k\ge (1-o(1))e^{\gamma-\lambda/2}t^{\lambda/2},\qquad
 k\ge (1-o(1))\frac{2e^{\gamma-\lambda/2}t^{\lambda/2}}
                         {\lambda\log t},
\]
the last inequality by the prime number theorem, with uniform
errors in that interval of \(\lambda\).
[Axler, *Effective estimates for some functions defined over primes*,
Integers 24 (2024), A34, equations (8), (18), and (19)](https://math.colgate.edu/~integers/y34/y34.pdf).

At the level of the size condition \(m>B\) alone, the bound is
sharp. For a fixed \(\varepsilon>0\) choose the factorial prime prefix
through \(y=(1+\varepsilon)e^{\gamma-\lambda/2}t^{\lambda/2}\).
Here \(y\le s\) eventually. The estimate in R3.20, with Legendre
error \(O(\pi(y)\log s)=o(s)\), gives
\(\log(M(s,y)/B)=s\log(1+\varepsilon)+o(s)>0\) uniformly.
This modulus has the stated number of primes up to a factor of
\(1+\varepsilon+o(1)\). Proving that useful signed equations exist
at that size requires control of the idempotent residues in
addition to the size estimate.

An affine congruence with a fixed right-hand side gives no extra
modulus across a whole interval of three or more indices. Write
\(N_s=s!/4\). For \(s,s+1,s+2\) the two nonzero differences from
\(N_s\) are \(sN_s\) and \((s^2+3s+1)N_s\). Their gcd is \(N_s\),
because the second factor is \(1\) modulo \(s\). Thus every modulus
with a common right-hand side across the interval divides \(N_s\).
A two-index interval permits \(sN_s\), for an extra \(\log s\)
of logarithmic mass. Stronger local lifts over a long interval
would require a right-hand side that depends on the index or
restriction to subfamilies.

### R3.66 — Independent signed equations from the outer primes

**Plain statement:** Put \(c_*=e^{\gamma-1/2}\), where \(\gamma\) is Euler's
constant. Fix \(\eta\ge0\) and constants
\(C_1>C_0>c_*e^{\eta/2}\). For every sufficiently large integer \(s\),
and every integer \(s\le t\le s+\eta s/\log s\), the common signed rows
at \(M(s,C_1\sqrt{s})\) through height \(H(t)\) have rank at least
\[
 1+\pi(C_1\sqrt{s})-\pi(C_0\sqrt{s}).
\]
In particular their common kernel in the \((b,\kappa)\) coordinates
has dimension at most \(\pi(C_0\sqrt{s})-1\). The construction is
unconditional.

**Proof idea:** Use the 2-block of the inner prefix
\(M_0=M(s,C_0\sqrt{s})\) as anchor. Produce one row on \(M_0\) and one on
\(m_p=M_0q_p\) for each outer prime \(C_0\sqrt{s}<p\le C_1\sqrt{s}\),
where \(q_p=p^{v_p(s!)}\). A simultaneous approximation keeps the local
rounding errors small while its multiplier is smaller than \(q_p\).
Hence the row on \(m_p\) has a nonzero residual at \(p\). On lifting
to the full prefix, the outer residuals are diagonal by construction.

Let \(B=H(t)+1\), \(d=\pi(C_0\sqrt{s})\), and \(K=4d\).
By the unconditional prime-mass estimate of R3.20,
\(\log M_0=\tfrac12s\log s+s(\log C_0-\gamma)+o(s)\).
The bound on \(t-s\) gives
\(\log(t!/s!)\le(t-s)\log t\le\eta s+o(s)\).
Consequently
\[
 \log(M_0/B)\ \ge\
 s\bigl(\log(C_0/c_*)-\eta/2\bigr)+o(s).
\]
The coefficient is strictly positive. The prime number theorem gives
\(\log(K^d)=d\log(4d)=O_{C_0}(\sqrt{s})\). Also, uniformly on the outer
band, \(v_p(s!)\ge\lfloor s/p\rfloor\) and
\(\log q_p\gg_{C_0,C_1}\sqrt{s}\log s\). Thus for all sufficiently
large \(s\), \(K^dB<M_0/4\) and \(K^d<q_p\) for every outer prime.

At either modulus \(m=M_0\) or \(m=m_p\) there are at most \(d\)
nonanchor coordinates. To approximate their idempotents divided by
\(m\), place the fractional parts of \(j(e_i/m)_i\),
\(j=0,1,\ldots,K^d\), in the coordinate boxes of side \(1/K\).
There are at most \(K^d\) boxes. Subtracting two vectors in one box gives
\(1\le c\le K^d\) and integers \(h_i\) with
\(|h_i-ce_i/m|<1/K\) for all coordinates. Then \(P,N<m/4\) and
\(cB<m/4\). The row is valid even for the whole two-sided rectangle
\([-H(t),H(t)+1]\). For \(m=m_p\), its residual at \(p\) is nonzero:
\(e_p/m\) has reduced denominator \(q_p\), and \(0<c<q_p\).

Apply R3.65 to lift each row to \(M=M(s,C_1\sqrt{s})\). The lifted
residual at its chosen \(p\) is a nonzero multiple of the old one.
Every other outer coordinate has residual zero. In the coordinates
\((c,(Mh_i-ce_i)_i)\), the outer projections of these rows are
linearly independent. The row on \(M_0\) has zero projection and is
itself nonzero because its multiplier is positive. The change from
\((c,(h_i)_i)\) is invertible over the rationals. This gives the stated
rank and dimension bound uniformly over the interval endpoints.

On the real kernel, the row on \(M_0\) determines \(x\) from the
inner-prefix bits. Each outer row then determines its own outer bit.
The rank bound still permits an unbounded number of free coordinates
as \(s\) grows. A proof of exclusion needs to control their binary
values together with the exact height. R3.64 gives a small example
where rank information alone leaves that last step.

**Logarithmically larger cutoffs.** The same rank conclusion with
\(y_i=C_i\sqrt{s}(\log s)^u\) in place of \(C_i\sqrt{s}\) holds for
fixed \(0\le u<1/2\) and
\[
 t-s\le (2u\log\log s+\eta)\,\frac{s}{\log s}.
\]
The additional \(u s\log\log s\) in \(\log M_0\) matches the extra
height cost from \(\tfrac12(t-s)\log t\), leaving the same positive
margin times \(s\). The floor errors in the prime-mass formula are
still \(o(s)\). Now \(d=\pi(y_0)\) and
\(d\log(4d)=O(\sqrt{s}(\log s)^u)\), while on the outer band
\(\log q_p\gg\sqrt{s}(\log s)^{1-u}\). Their orders are strictly
separated for \(u<1/2\). The interval is wider when \(u>0\), with
more inner-prefix coordinates left to control.
