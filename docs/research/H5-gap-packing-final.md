# Final H5 continuation: variable-gap determinant packing

Date: 2026-12-11. Branch research/side-exponent-capacity-sharpness.
Base for this final continuation: e38100f72a20f336b561b87b6127c6e54a06dfd8.

**Status:** unconditional written proof candidates, author-audited and
supported by exact finite controls, pending independent hostile mathematical
review. Local labels GP1–GP6 are not claim IDs. No new derived/formalized
registration, external priority, or unrestricted finiteness is asserted.
This is the final research handoff, not a claim that the conjecture is solved.
All logarithms are natural. No abc, GRH, or December announcement assumption
is used.

## Scope and relationship to other work

H5.8–13 and UGC1–5 on this branch concern the sharp exponent-capacity
boundary, signed-gap reconstruction, and capped counting. The exact
signed-remainder disagreement for every sufficiently large capped index
has not been established. Section 6 gives arbitrary-depth false survivors
for general, nonfactorial block data, explaining why the final exact identity
cannot be discarded.

The determinant method overlaps with the concurrent general binary-form
projective argument in research/chatgpt-brown-packing-20261210-r2,
fb4cb04c43ca25823d79d5507b01c120f4fb5070,
docs/research/C6-projective-count-extension.md. That note was read in this
final phase; it already gives a candidate exponential-tolerance count of
indices and a primitive subcritical C<1/2 bound for exp(C n log log n)
for m^2-t^2=n!. Here we use elementary exact primitive-factor determinants,
count **all unordered primitive splits**, reach the endpoint and beyond
with a growing prime prefix and the prime counting asymptotic, give an
explicit wide-gap window bound, and retain the H5 exponent-cap geometry.
These are distinct refinements, not a claim of independent priority for
projective packing or of a stronger unrestricted unit-gap bound than C6.
The concurrent variable-modulus packing and C5.48 refinements were also
inspected. Their improved leading constants for Brown indices are not
inputs and are not superseded.

Write N_n=n!/4 for integer n>=4. A split is an unordered pair of positive
coprime integers with product N_n. Since N_n>1 it has distinct members.
For H(n)>=1 let T_H(X) count all pairs of such a split and an integer n<=X
with absolute gap at most H(n). Every split is counted once. Real cutoffs
H are interpreted by taking their integer floors. Values of asymptotic
cutoffs at the finitely many small n where iterated logarithms are
inappropriate may be chosen arbitrarily and finitely.

The case H=1 is exactly the Brown-index count B(X): at a unit gap,
m=u+v and m^2=4uv+1=n!+1. Conversely odd m yields the coprime normalized
neighbors. For H>1 several splits at a single index are in principle
possible and must be counted individually.

## GP1. Exact determinant and finite-window packing

Choose an orientation (u_i,v_i) for each distinct unordered split, not
necessarily the same orientation convention for all indices. Write
g_i=v_i-u_i, which may be negative but is never zero. For two distinct
rows (including different splits at the same n),

    D_ij = u_i v_j-u_j v_i = g_j u_i-g_i u_j != 0.      (1)

Indeed D_ij=0 gives equal positive reduced fractions u_i/v_i=u_j/v_j,
so coprimality forces both members equal. Their products then force
equal indices, since N_n increases strictly for n>=4. This contradicts
distinct rows. No theorem about perfect powers in products of consecutive
integers is needed. Primitivity cannot be dropped from this reasoning:
(2,3) and (4,6) have determinant zero.

Fix an integer baseline a>=4, end b>=a and integer H>=1 with H^2<=N_a.
Consider any collection of distinct splits with indices in [a,b] and
absolute gaps <=H. For every p<=a let q_p=p^v_p(N_a), w_p=log q_p,
and M=log N_a. The complete prime block q_p divides exactly one named
side at each row, because N_a divides every N_n in the window and the
two factors are coprime. Encode the allocation by a sign s_i(p).
Let A_ij be the product of q_p on which two signs agree. Every such q_p
divides D_ij, whether both u or both v receive the block. The prime
blocks are pairwise coprime, so

    A_ij | D_ij,     A_ij<=|D_ij|.

Both factors of a split lie within H of sqrt(N_n), since the geometric
mean lies between them. Thus each is at most 2 sqrt(N_b) by H^2<=N_a.
From (1),

    |D_ij| <= H(u_i+u_j) <= 4H sqrt(N_b).

In the common real Euclidean space with coordinates sqrt(w_p)s_i(p),
the row norm squared is M and the off-diagonal inner product is at most

    2 log A_ij - M <= U,
    U=log(N_b/N_a)+2 log H+4 log 2.                     (2)

The use of a common baseline, rather than a different weight per row,
is essential. In particular unscaled u_i-u_j does not in general have
the agreement divisibility when g_i != g_j; the finite test gives
a counterexample already at a single index n=4.

Choose any set S of baseline primes, write P=product_{p in S}q_p,
W=log P, and restrict to a class on which all these signs agree.
If L is the number of rows in this class, the squared norm of the
sum is bounded below by L^2 W and above by L M+L(L-1) U. Thus, for W>U,

    L <= (M-U)/(W-U).                                   (3)

For L=0 this holds because M>=W>U. For L>=1 it follows by division
and rearrangement; the argument does not divide by zero. No independence
of sign coordinates is asserted. For an integer-only check when L>=2,
the underlying norm inequality is equivalently

    P^L N_a^(L-2) <= (16 H^2 N_b)^(L-1).                (4)

The inequality (4) holds even when W<=U; only the useful cardinality
bound (3) requires strict positive margin.

The bounds apply to all rows, not just one per index. Distinct splits
at the same index have a nonzero determinant for exactly the same reason.
This is the needed extension of the ordinary C6 agreement argument.

## GP2. Explicit wide-gap count without any exponent cap

Take H_*(n)=2^floor(n/5). For every integer a>=64 and integer
0<=h<=a/(10 log(2a)), the total number of distinct unordered splits in
[a,a+h] with gap <=H_*(n) is at most 16 log a.

Proof: orient the even factor as u at every row. Then the entire
baseline 2-block is on the same side, so (3) applies with S={2}
without paying for multiple classes. Put b=a+h and H=H_*(b).
Since log(2a)>4 for a>=64, b<=(41/40)a, and

    H^2 <= 2^(.41a) <= 2^(a-3) <= N_a.

The last bound follows by bounding each factor from 2 to a below by 2.
Legendre's digit identity gives w_2=(a-s_2(a)-2) log 2.
For 2^j<=a<2^(j+1), j>=6, s_2(a)+2<=j+3<=2^(j-2)<=a/4.
Thus w_2> a/2, using log 2>2/3. Also

    U <= h log(2a)+(2b/5)log 2+4 log 2
      < .1a+.287a+2.8
      <= .43075a.

The rational bounds log 2>2/3 and log 2<7/10 follow respectively
from the positive atanh and exponential series (as in C6).
Consequently w_2-U > .06925a > a/16, while M<=a log a and U>=0.
Formula (3) gives the claimed window bound.

For an integer dyadic shell [2^j,2^(j+1)-1], j>=6, use consecutive
blocks of h_j+1 points, where h_j=floor(2^j/[7(j+1)]), truncating the
last block. For any baseline a in that shell,
h_j<=a/(10 log(2a)), since 10 log 2<7 and x/log(2x) is increasing.
There are at most 7(j+1) blocks; each contributes at most
16(j+1)log 2. Section 7's two exact algorithms find only the three
known unit-gap pairs at 4<=n<=63, even with the wide gap budget.
Therefore for real X>=64,

    T_{H_*}(X) <= 3+112 log 2 * sum_{j=6}^{floor(log_2 X)} (j+1)^2.

If the finite calculation is not taken as an input, replace 3 by the
trivial 60*2^17 bound on all unordered splits at 4..63; the infinite
argument is unchanged. This count concerns all unitary factorial
splits, not just capped ones, and is not an exhaustive Brown search
above the published frontier.

## GP3. Every fixed exponential tolerance

For each fixed lambda>=0, take H_lambda(n)=exp(lambda n). Then

    T_{H_lambda}(X)=O_lambda((1+log X)^3).

This includes every fixed polynomial gap tolerance by eventual domination.
Choose a fixed Y>=2 with S(Y)>2lambda+2, where

    S(y)=sum_{p<=y} log p/(p-1).

The divergence follows even from S(k)>=log(k!)/k>=log k-1 at integer k
(Legendre's upper bound and integration), so no prime distribution input
is necessary for this fixed-tolerance result.

In the same short integer windows as GP2 take a sufficiently large,
b=a+h with h<=a/(10 log(2a)), and H=floor(exp(lambda b)).
Then b=a+O(a/log a), H^2<=N_a eventually, and
U<=2lambda a+.1a+o_lambda(a).
For fixed Y, Legendre gives
W(a,Y)=sum_{p<=Y}v_p(N_a)log p=aS(Y)+O_Y(log a), so W-U>=a
eventually. Partition rows by their entire prefix allocation on p<=Y;
there are at most 2^pi(Y) classes, a constant. Each class contributes
O(log a) by (3). The dyadic blocks of GP2 give O_lambda((log a)^2)
per shell and O_lambda((1+log X)^3) cumulatively. Finitely many small
indices contribute a finite constant even when all splits are counted.

The same order as the earlier unit-gap C6 count therefore persists
for a whole family of exponentially large gaps. This is not a new
claim of a smaller unrestricted B(X) order.

## GP4. Moving prefix: the endpoint and logarithmic-logarithmic refinement

For a fixed real nu<1, put

    H_nu(n)=exp((n/2)[log log n+nu log log log n]).

Then

    T_{H_nu}(X) <= exp(O_nu(log X/(log log X)^(1-nu))) = X^{o(1)}.

At the next scale, for fixed real c put

    H_c(n)=exp((n/2)[log log n+log log log n+2c]).

Then

    limsup_{X->infinity} log(max(1,T_{H_c}(X)))/log X
        <= beta(c)=(log 2) exp(gamma+2c).               (5)

In particular beta(c)<1 if
c<-(gamma+log log 2)/2 (approximately -0.10535137).
For each such c, the set of indices admitting even one coprime split
with gap at most H_c(n) has density zero. At all other indices every
coprime factorial split has a larger gap. Likewise the nu<1 result
is a density-one lower gap statement. Neither is an all-indices
lower bound or an unconditional finiteness theorem.

Proof: use the classical asymptotics

    S(y)=log y-gamma+o(1),       pi(y)~y/log y.

For the first, add the absolutely convergent correction
sum_{p<=y}log p/[p(p-1)] to the weighted-prime asymptotic and use its
constant in Axler (2024), p.5, (18),(19) and the intervening Landau
estimate. For the second, see Axler p.3, (8) (or PNT and partial
summation). Both rendered pages were inspected in this final phase.
These are unconditional published inputs. The earlier finite H5.8
prime-sum certificate is not needed for GP4.

Fix any epsilon>0. Partition each large dyadic shell [A,2A-1]
into consecutive integer blocks of span at most
h=floor(epsilon A/log(2A)), including a truncated final block.
For any block [a,b] within it,

    b-a=O_epsilon(a/log a),
    R=log(N_b/N_a)<=h log(2A)<=epsilon a.

Let f(x) denote log log x+nu log log log x in the first case, or
log log x+log log log x+2c in the second. For fixed parameters
f(x)=O(log log x) and f'(x)=O(1/(x log x)) eventually. For the
maximum integer gap budget H in the block,

    2 log H <= max_{a<=n<=b} n f(n) = a f(a)+o(a).

For example, n-a times f(n) is O(a log log a/log a)=o(a)
and a times f(n)-f(a) is also o(a), uniformly in the block.
H^2<=N_a eventually because log N_a~a log a whereas
2 log H=O(a log log a).

Choose the cutoff Y_a=exp(f(a)+gamma+2epsilon). This is
polylogarithmic in a, tends to infinity, and is <=a eventually.
The mass of its full baseline prime blocks satisfies, by Legendre,

    W(a,Y_a)=a S(Y_a)+O(pi(Y_a)log a+theta(Y_a)+1)
            =a(f(a)+2epsilon)+o(a).

The error is o(a) even using the elementary bounds pi(Y_a)<=Y_a
and theta(Y_a)<=Y_a log a; the correction -2 log 2 at p=2 is O(1).
Thus W-U>=(epsilon+o(1))a. Each prefix sign class has
O_epsilon(log a) rows by (3). There are at most 2^pi(Y_a) classes.

In the first regime Y_a=e^(gamma+2epsilon) log a (log log a)^nu.
By PNT,

    pi(Y_a) ~ e^(gamma+2epsilon) log a (log log a)^(nu-1).

In particular for nu<1 this is o(log a). Multiplying by the class
bound and O_epsilon(log A) blocks per shell and summing the shells
gives the stated exp(O_nu(log X/(log log X)^(1-nu))) bound
(take e.g. epsilon=1; log X/(log log X)^(1-nu) eventually increases
and dominates any constant multiple of log log X). No implicit
uniformity as nu approaches 1 is claimed.

In the second regime Y_a=e^(gamma+2c+2epsilon) log a log log a,
so pi(Y_a)=(e^(gamma+2c+2epsilon)+o(1))log a.
For any fixed epsilon, the number of classes in a shell is at most
A^((log 2)e^(gamma+2c+2epsilon)+o(1)), uniformly for A<=a<2A.
The polynomial factors in log A from the class and block counts do
not affect this exponent. The same is true after summing O(log X)
shells, since the exponent is positive. Take the limsup in X first
and then let epsilon decrease to zero; this proves (5). The strict
density threshold uses beta(c)<1, not equality. The number of
indices is at most the number of splits, so density zero follows
without assuming a unique split at any exceptional index.

The moving prime-count estimate is the distinction from merely using
2^Y classes. In particular nu=0 proves the full coefficient 1/2
at n log log n, not just each smaller fixed coefficient. GP4 retains
no claim at factorial-power tolerance without an exponent cap.

## GP5. Variable-gap extension of exponent-cap separation

Fix C>0, 0<eta<1, 0<=alpha<1/2, and a fixed real L_0. Count splits
with at least one selected factor satisfying

    K_odd(u_n)<=C n^eta,       log |u_n-v_n| <= alpha n log n+L_0 n.

The maximum odd exponent of 1 is 0. Orient each counted split with
a capped factor as u, choosing exactly one orientation if both qualify.
All factors have logarithm .5 log N_n+O(1) eventually, since the
gap bound divided by sqrt(N_n) tends to zero. This also holds if the
upper bound on gaps is <1 at some index (then there is no split).
Let T_cap(X) count these distinct unordered splits through X.

For eta<1/2, eventually no such splits exist. For 1/2<=eta<1,
any two distinct such splits at n<=m satisfy

    m/n >= (1.5-eta-alpha)/eta - O_{C,eta,alpha,L_0}(1/log n).
                                                               (6)

When the limiting right-hand side r=(1.5-eta-alpha)/eta is >1,
there is at most one qualifying split at each sufficiently large
index, and

    limsup T_cap(X)/log X <= 1/log r.

In particular for eta=1/2 the separation is 2-2alpha and holds
for every alpha<1/2. For gaps bounded by exp(lambda n) use
alpha=0 and L_0=lambda; this gives the limiting ratio two
of UGC3 for a family much wider than unit-gap solutions.

To prove (6), form E_j from all eligible blocks at index j and parity
of u_j, with A_j=N_j/E_j as in UGC1, and z_j=E_j/u_j. For
k_j=floor(C j^eta), all odd p<=j/(k_j+1) are forced into A_j, and
none p>j/(k_j+1)+1 are forced, since v_p(j!)<=j/(p-1).
Legendre's digit error through this cutoff is
O(j^(1-eta)log j)=o(j); the possible single boundary prime costs
O(j^eta log j)=o(j). The 2-block is O(j) in logarithmic mass.
Using S(y)=log y-gamma+o(1) gives

    log A_j=(1-eta)j log j+O(j),
    log E_j=eta j log j+O(j),
    log z_j=(eta-.5)j log j+O(j).                         (7)

These errors are uniform in the parity choice. Since z_j>=1, (7)
excludes eta<1/2 eventually.

For n<=m<=3n there are fixed constants a_1,a_2>0 (depending on
C,eta only) such that all odd p<=a_1 n^(1-eta) are forced at both
indices, and all odd p>a_2 n^(1-eta) are eligible at both. The
intervening band's full n-block mass is at most
n[S(a_2 n^(1-eta))-S(a_1 n^(1-eta))]=O(n); include the 2-block at
O(n) cost in case of opposite parities. Any switched prime in the
common eligible region must occur in z_n or z_m, and the entire
n-block divides that omitted cofactor. Thus the product A_nm of
matching n-blocks satisfies

    log A_nm >= log N_n-log z_n-log z_m-O(n)
              >= [(1.5-eta)n-(eta-.5)m]log n-O(n).

This is exactly the switched-mass argument of UGC3; it applies also
at m=n to different splits. By (1), A_nm divides the nonzero
determinant. The variable-gap height bound is

    log |D_nm| <= (alpha n+.5m)log n+O(n).

Indeed the two summands in (1) have logarithms at most
alpha m log m+.5 n log n+O(n) and
alpha n log n+.5 m log m+O(n), respectively. For m<=3n, replace
log m by log n at O(n) cost. The larger coefficient is
alpha n+.5 m because alpha<.5. Comparing the lower and upper
bounds yields (6). If m>3n it is automatic (r<=2 for eta>=.5).
If r>1, equal-index distinct splits violate (6) eventually, and
for any fixed 1<r'<r successive qualifying indices eventually
have ratio at least r'. Counting this geometric sequence and letting
r' increase to r proves the limsup. This argument counts splits
and imposes no same-parity or same-gap-sign restriction.

A separate packing range covers all eta<1 when 2alpha<1-eta:

    T_cap(X)=O_{C,eta,alpha,L_0}(log X).                (8)

To see this, for baseline a choose Y=a^(1-eta)/(2C).
For sufficiently large a all odd primes <=Y are forbidden from
every capped selected factor at j>=a, because j/p>=2C j^eta
and floor(j/p)>floor(C j^eta) eventually. Hence the signs on
that whole odd prime prefix align, without partitioning into
classes. Its mass is W=(1-eta)a log a+O(a) by Legendre and S.
Choose a fixed small t>0 with t+2alpha(1+t)<1-eta.
In [a,a+floor(ta)], (2) has
U<=[t+2alpha(1+t)]a log a+O(a). The maximum H in the block
also satisfies H^2<=N_a eventually, by the strict inequality.
Use (3) to bound each such block by a constant and cover the
integer tail by consecutive blocks with next start at least
(1+t)a. This proves (8).

For alpha=0, every fixed sublinear exponent power cap thus has
an O(log X) count with any fixed exponential gap tolerance.
The pair estimate supplies the better range at square-root scale.
Neither this nor GP4 establishes that a large Brown solution must
belong to any capped family.

## GP6. Why adequate signed remainders alone cannot finish the proof

UGC1 gives E=A z^2+g z for u=E/z, v=Az and signed gap g=u-v.
If H>=1, 2H^2<=AE, Z=floor(sqrt(2E/A)), and G|A with G>2HZ,
any eligible split with |g|<=H has signed centered remainder
r_G=gz. Equality of r_G across adequate moduli and gcd recovery
give a candidate, but the exact identity is still required.

Here is an arbitrary-depth family of false survivors, *not*
factorial data. Fix a prime q>=7, take integers ell>=1,
t=(q-1)ell, and define

    A=product_{p<q} p^t,
    z=q^ell,
    E=z[A(z+1)+1],
    u=A(z+1)+1, v=Az,
    H=2^floor(t/5), Z=floor(sqrt(2E/A)).

Then gcd(A,E)=1, and E is free of all primes below q. In fact
A is even, u is odd, and A=1 mod q by Fermat's little theorem;
u=2 mod q. Thus gcd(z,u)=1, z is an odd unitary divisor of E,
and gcd(u,v)=1. Their product is AE.

For ell large, z<=Z<2z and 2H^2<=AE. The bounds on Z follow
directly from E/A=z^2+z+z/A. Also q<2^((q-1)/2) for integer
q>=7 (start at 7 and induct using (q+1)/q<sqrt(2)), so
z<2^(t/2). Each p^t>=2^t eventually exceeds
2HZ<4*2^(.7t). Hence *every* individual forced prime-power
block is an adequate modulus for the wide gap budget, and so is
any product of these blocks.

Since E=A z^2+(A+1)z, every adequate divisor G of A has the
same signed centered remainder z. The recovered candidate
gcd(z,AE)=z and signed gap +1 satisfy all parity, unitary,
roughness, gcd and size checks, but

    E != A z^2+z.

The actual coprime split has gap A+1>H, while its relative
imbalance (u-v)/v=(1+1/A)/z tends to zero. UGC1's exact
reconstruction shows that no other eligible split can pass
the small-gap test: any such split would have to use this
same candidate z and signed gap +1, contradicting the identity.

This family genuinely has no factorial premise: v_3(AE)=v_5(AE)=t>=6.
For n<=12, v_3(n!)<=5; for n>12,
v_3(n!)>=floor(n/3)>n/4>=v_5(n!). Normalization by 4 changes
neither valuation. Thus AE is never n!/4 for n>=4.

The controls do not disprove eventual signed-remainder disagreement
for *actual factorial eligible products*. They prove that a
pointwise obstruction must exploit more than forced-block sizes,
primitivity, roughness, relative balance and signed residue agreement.
There is no established distribution theorem here for those actual
residues modulo the growing full 3- and 5-powers. This is the
remaining barrier; a heuristic random-residue assertion is not a proof.

## 7. Exact finite audit

Run from the root with Python 3 (executed here with Python 3.13.5):

    python3 scripts/arithmetic/sharp_capacity_gap_packing.py > /tmp/gap-packing.json
    cmp /tmp/gap-packing.json docs/data/sharp-exponent-capacity/gap-packing.json

The executed source/report SHA-256 values are respectively
9050eb2d58a5dd86217cf60de24198504f0be70510efa0c88dda98e45ef6b03b
and 2d41a167fbaf5db33a1c28da518a2633276922bdecc7aeda7c0b7e1692322cf0.
A second execution reproduced the report byte for byte. Their
Git blob IDs are f02cdbfb16528ab090ca39984892401a3179e5ce and
0cd30ae6a1efee61d55957865c64bc7c2f355078.

- Wide-gap scan 4..63: method A trial-enumerates primes, uses Legendre
  valuations, assigns the even block to one side and enumerates
  877898 unordered unitary splits. Method B accumulates valuations
  by trial factoring consecutive integers, uses the opposite (odd)
  orientation and a meet-in-the-middle exact product bracket about
  isqrt(N). Its bracket includes every qualifying split because
  the two factors straddle sqrt(N) and differ by <=H. Five bracket
  candidates are tested; the same three actual hits are obtained:
  (n,u,v)=(4,2,3),(5,5,6),(7,35,36), all gap one. The two
  block profiles agree at every index. Method B does not enumerate
  all 877898 splits. This is a finite wide-gap result, not a new
  search beyond existing Brocard bounds.
- Determinant check 4..22: 842 unordered splits, all pair comparisons
  in four orientations, 1416244 total. This includes 155572
  same-index comparisons, 1260672 distinct-index comparisons,
  1416236 unequal-signed-gap cases and 708122 opposite-sign cases.
  The matched-block product and independent gcd(u_i,u_j)gcd(v_i,v_j)
  agree and divide the same nonzero determinant throughout. The
  unscaled-difference failure is (2,3) versus (1,6) at n=4:
  the common assigned block is 3, determinant 9, difference 1.
- Window checks: 206 integer baseline/end/budget cases; 462
  determinant/height comparisons; 886 nonempty prefix classes
  of which 246 contain multiple rows. Eleven classes have the
  strict positive bound margin (all single-row in this finite
  factorial test). 247 synthetic weighted sign systems separately
  check (4) with the actual largest squared agreement product;
  26 have strict positive margin, four attain equality. This
  exercises the norm inequality even where the factorial-window
  height bound is conservative.
- Arbitrary-depth nonfactorial controls: 25 cases for q in
  {7,11,13,17,19}, ell in {1,2,4,8,16}, with t up to 288.
  Each passes the forced-remainder checks and fails the exact
  identity, as in GP6. No probabilistic inference from the
  finite controls enters the infinite arguments.

All calculations use exact integers, with explicit require calls
rather than optimizable assertions. The two finite wide-gap methods
share standard Python arithmetic and subset products, but differ in
valuation accumulation, orientation and search. This is arithmetic
cross-checking, not independent mathematical peer review.

## 8. Sources and review boundaries

Axler, C., *Effective estimates for some functions defined over primes*,
Integers 24 (2024), A34, pp.3,5, DOI 10.5281/zenodo.10943995,
https://math.colgate.edu/~integers/y34/y34.pdf (rendered pp.3,5 inspected).
The weighted-prime constant and prime-count asymptotics are the only
analytic inputs for GP4 and GP5. The GP1–3 proof uses only elementary
arithmetic and divergence as stated. Bui–Pratt–Zaharescu,
*Power savings for counting solutions to polynomial-factorial equations*,
Adv. Math. 422 (2023), 109021, DOI 10.1016/j.aim.2023.109021:
publisher/institutional abstract inspected for context, full article
not reverified in this phase and no theorem from it is used.
The projective overlap and current C6 refinements are credited above;
no priority claim follows from this targeted source audit.

Self-audit checked primitive fraction uniqueness, same-index rows,
opposite orientations, the normalization at 2, strict positive
denominators, floor and dyadic endpoints, uniform moving cutoffs,
the order of epsilon/limsup limits, the determinant exponent for
unequal gap scales, and the absence of an implication from density one
to eventual exclusion. The prior UGC2 explicit margins and original
H5 certificates were not rerun here; their earlier evidence is retained.

No independent subagent/referee or Lean/Lake executable was available.
The referenced workspace-wide rules/checkouts were also absent here.
The standalone auxiliary Lean proof attempt
lean/SharpCapacityGapPackingDraft.lean is unbuilt, not imported,
and does not formalize the analytic theorems. No full-project tests,
axiom audit, human review, or new claim registration is asserted.
The prior registered H5.8–13 records and all other registered
claims remain unchanged. The final handoff records the precise
review and integration work still required.
