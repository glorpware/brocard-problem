# Quadratic isogeny towers beyond the rational Frey envelope

Continuation of E3.20–E3.24, 2026-12-11. Written deductions below are
unconditional except for the explicitly conditional numerical corollary.
They have not had an independent hostile referee this turn, so their
registry status is heuristic (written proof, not a probabilistic
heuristic). E3.29 is a bounded exact computation. Lean draft not built.
No new Brown index is excluded unconditionally.

## Coordination and the rational endpoint

The complementary E7.1–E7.3 results at commit
[464b25442c56b6e78362c63ea80946c6b0db29aa](https://github.com/glorpware/brocard-problem/commit/464b25442c56b6e78362c63ea80946c6b0db29aa)
exclude all odd cyclic rational isogenies of the integral Frey model and
show that its rational isogeny class is its rational 2-component.
Together with E3.20, they establish the exact maximum over the full
rational class. E7 is on a separate research branch; do not duplicate
its claims or treat an unmerged ID as an intra-branch dependency.
The new E3 work allows nonrational fields and does not address odd
isogenies over those fields.

Write a,b=a+1 for positive consecutive integers with 32|ab,
F=4ab, E the even factor, O the odd factor, X=O, Y=E/16.
Choose the signed even A with A(A+1)=ab. In E3.2 and E3.20 the curve
C0: y²=x(x-A)(x+1) is semistable. Its conductor is
P=rad(ab), which contains 2. At a hypothetical Brown solution n>=8,
F=n! and P=P_n=prod_{p<=n} p.
The initial discriminant is (XY)^2 in absolute value, and the three
rational degree-two quotients have magnitudes X^4Y, XY, and XY^4.
The first quotient C1, with kernel (0,0), has the largest of the three
and increases all local discriminant valuations at the primes of X,
while decreasing all those at the primes of Y. At 2, the initial
valuation is 2 v2(E)-8 and the C1 valuation is v2(E)-4, so it too
decreases. The quotient with magnitude XY^4 has the opposite
increase/decrease pattern. The middle quotient XY decreases everywhere.
These statements follow from the models and invariants in E3.20.

For a semistable curve C/K define

$$
H_K(C)=\frac{\log N_{K/\mathbb Q}\mathfrak D_C}{[K:\mathbb Q]},
$$

where the ideal is the minimal discriminant. At a finite prime of good
reduction the contribution is zero. At a multiplicative prime the
minimal c4 is a unit, so v_\mathfrak p(\mathfrak D_C)=-v_\mathfrak p(j(C)).
Use the normalization v_p(p)=1 on the algebraic closure of Q_p;
the latter integer valuation is e_\mathfrak p times the normalized
valuation. Semistability is preserved by base extension and isogeny.
Consequently H is unchanged by further base extension and can be
computed as a sum over rational primes of the average of
max(0,-v_p(j(C))) over embeddings K -> algebraic closure of Q_p,
times log p. There are e_\mathfrak p f_\mathfrak p embeddings belonging
to each prime \mathfrak p. This fact is important: replacing this
average by the largest local valuation would be incorrect.

## E3.25: universal nonbacktracking-path averaging theorem

Start with any semistable elliptic curve over Q and a specified rational
2-isogeny C0 -> C1. Let U and V be the sums of
-v_p(j(C1)) log p over the increasing and decreasing primes,
respectively. The first isogeny is increasing or decreasing at every
bad prime, and the bad support is unchanged.

At every multiplicative prime, work over an algebraic closure of the
local field, where the curve is a Tate curve with parameter q. The
quotient by its kernel mu_2 has parameter q². The other two kernels
have quotients with parameters sqrt(q) and -sqrt(q).
Thus exactly one outgoing kernel doubles, and exactly two halve,
the positive normalized discriminant valuation. This holds also at
2 and in the nonsplit case: local splitting and normalization do not
alter the valuation of j. See T. and V. Dokchitser, Local invariants
of isogenous elliptic curves, arXiv:1208.5519v4, Appendix A,
Theorem A.1, and Theorems 5.1(2), 5.4. Primary source inspected.

Consider r more isogenies after the given first edge, excluding the
dual of the immediately previous edge at each step. Each vertex with
an incoming edge has exactly two such geometric kernels, so there
are 2^r paths counted with kernel multiplicities, even if some target
isomorphism classes coincide. The next two nondual points are defined
over an extension of degree at most two: the dual point is rational
over the current field, and the other points have x-coordinates given
by a quadratic factor in the cubic 2-torsion polynomial. Its roots
give rational subgroups, and quotienting is defined over their field.
This constructs each path over a tower of at most r quadratic
extensions of Q.

Locally, after an increasing edge the two nondual choices have
ratios 2 and 1/2. After a decreasing edge they both have ratio 1/2,
since the only increasing choice is the dual. For r>=1 after an
initial increasing edge the all-increasing path has relative ratio
2^r and multiplicity one. If the first decrease occurs at step
i in 1,...,r, there are 2^(r-i) continuations and the ratio is
2^(2i-r-2). Its mean over all paths is

$$
\frac{2^r+\sum_{i=1}^{r}2^{r-i}2^{2i-r-2}}{2^r}
=1+\frac{\sum_{i=1}^{r}2^{i-2}}{2^r}
=\frac32-2^{-r-1}.
$$

This holds for r=0 too. After an initial decrease all continuations
have ratio 2^-r.

To globalize, choose a finite normal field L supporting all paths;
there is no claim of a bound 2^r on [L:Q]. Fix any embedding of L
into the algebraic closure of Q_p. This transports the entire path
tree, so the preceding local path sum is valid for this embedding.
Average over the embeddings and sum over p. H_L equals H over
each individual path field by base invariance. Hence the mean of H
over all geometric paths is exactly

$$
(3/2-2^{-r-1})U+2^{-r}V.
$$

At least one path attains or exceeds this average. Its own path
field K has degree at most 2^r, as required. No claim is made that
a single path simultaneously maximizes every local valuation.

Specialize to the first Frey quotient X^4Y. Then U=4 log X and
V=log Y. Put d0=2^r (the degree cap, not necessarily the actual
degree). There exists a target C/K with

$$
\exp H_K(C)\ \ge X^{6-2/d0}Y^{1/d0}
 \gt 2^{-10}F^{3-1/(2d0)}.
$$

For the last inequality, take logs of the quotient of the middle
expression by F^(3-1/(2d0)), using F=4EO:

$$
(3-3/(2d0))\log(O/E)-(6+3/d0)\log2.
$$

Here O/E>=31/32 and (31/32)^3>1/2. The quotient is strictly
larger than 2^-10, uniformly for d0>=1. This bound requires no square
or fourth-power assumption on a or b.

## E3.26: exact tame conductor–field-discriminant cancellation

For any of the constructed towers, write d=[K:Q], D_K for the
absolute field discriminant, and f_C for the conductor ideal.
Semistability implies that f_C has exponent one at every prime
above a rational bad prime p|P, and no other support. At every odd
good prime, adjoining a point of order two is unramified: over the
local ring of good reduction the 2-torsion is finite etale, so its
geometric points are defined over unramified extensions. This is
also the prime-to-residue-characteristic direction of the
Neron–Ogg–Shafarevich criterion. Since 2 is already bad, the tower
is unramified outside P.

Every ramification index in the tower is a power of two, at most
2^r. Hence every ramified odd prime is tame. If e_v,f_v are local
indices, and w_v is the exponent of the different at v, then at
odd p|P, w_v=e_v-1 (including e_v=1). Thus

$$
v_p(N\mathfrak f_C\thinspace|D_K|)=\sum_{v|p}f_v(1+w_v)
=\sum_{v|p}e_v f_v=d .
$$

At 2, use w_v<=e_v-1+e_v v_2(e_v). For completeness, pass to the
maximal unramified subfield of the local completion; the remaining
totally ramified extension is generated integrally by a uniformizer
with an Eisenstein polynomial of degree e_v. Its different is
generated by the derivative. The valuations of the nonzero derivative
terms are pairwise distinct modulo e_v (the uniformizer powers have
distinct exponents from 0 to e_v-1), so the derivative valuation is
at most that of its leading term, e_v-1+e_v v_2(e_v).
The unramified subextension has trivial different. This proves the
upper bound, without assuming the tower normal. It gives

$$
v_2(N\mathfrak f_C\thinspace|D_K|)\le d(1+r).
$$

Outside P both terms are unramified/good. Therefore

$$
\boxed{(N\mathfrak f_C\thinspace|D_K|)^{1/d}\le 2^r P.}
$$

The product's normalized odd-prime exponents are exactly those of P.
This does NOT say N f_C=P^d; the conductor norm loses mass at
ramified primes, precisely compensating the tame field discriminant.

## E3.27: forced degree and exact bounded-degree envelope

General forced-degree lemma. Suppose some prime is decreasing in
the first edge and its C1 normalized discriminant valuation delta
is a positive odd integer. For every path of r further nondual
steps the normalized valuation at that prime is delta/2^r,
for every embedding. For the field Q(j(C)) the denominator forces
the local ramification index to be divisible by 2^r. But
Q(j(C)) is contained in the path field K, with degree <=2^r.
Consequently both fields have degree exactly 2^r and are equal.
At the indicated prime K is totally ramified. More generally the
denominator gives the lower bound 2^max(0,r-v2(delta)).

All 2^r conjugates of j(C) occur as endpoints of the 2^r paths:
conjugation preserves C0, the rational first edge and the nondual
condition. Since the degree is 2^r, these exhaust the paths and are
distinct. Thus H_K(C) is the same for every path in this case
(Galois conjugates have identical normalized finite height); it
equals the precise mean in E3.25. For the first Frey quotient
it suffices that E be nonsquare: some prime exponent of E is odd,
and dividing by 16 does not change parity. The corresponding
discriminant norm is exactly Y X^(6*2^r-2).

Now assume **both** E and O are nonsquares. The first quotient X^4Y
has an odd decreasing valuation at a prime of Y, and XY^4 has one
at a prime of X. The quotient XY has one since XY is not square.
Apply the lemma separately to all three initial edges. At depth r
their normalized discriminants are respectively

$$
X^{6-2/d0}Y^{1/d0},\quad
 Y^{6-2/d0}X^{1/d0},\quad (XY)^{1/d0},\qquad d0=2^r .
$$

Because X>Y>=2 and Y<X², the first is the largest and strictly
increases with d0. The starting value (XY)^2 is smaller than X^4Y.
Over any number field of degree at most D, a path of rational
degree-two isogenies can be reduced by deleting adjacent dual pairs
(the composition is multiplication by two, whose target is the
original isomorphism class). Its first remaining edge is defined
over Q because the original Frey curve has full rational 2-torsion.
Any nonempty reduced path therefore has length r+1 with
2^r <= D by the forced-degree lemma, and the maximum is attained
using a tower of degree d0=2^floor(log2 D). Thus the exact envelope is

$$
\boxed{\mathcal M_D=X^{6-2/d0}Y^{1/d0}.}
$$

This result concerns targets of 2-isogeny chains, not arbitrary
odd-degree isogenies over K. The supremum over finite D is X^6,
not attained: Y/X²<1, and
M_D=X^6 (Y/X²)^(1/d0).

The nonsquare hypotheses cannot be dropped from the degree lemma.
For example A=-64, E=64 and O=63. The first quotient C1 has full
rational 2-torsion already, with sqrt(-A)=8. The next two nondual
quotients are rational, so their fields need not have degree two
and their separate heights need not coincide. E3.25's mean and
existence statement still apply. The unrestricted exact
degree-bounded envelope in the square-factor cases is left open.

## E3.28: numerical number-field Szpiro benchmarks (conditional)

Assume, separately, that for all semistable curves at the ends of the
constructed towers of length at most r, with a uniform constant
K_r independent of n, the following inequality holds:

$$
(N\mathfrak D_C)^{1/[K:\mathbb Q]}
 \le K_r (N\mathfrak f_C\thinspace|D_K|)^{7/[K:\mathbb Q]}.
$$

This is a numerical hypothesis, not a constant extracted from
ordinary integer abc, E1.43, or an announced Szpiro statement.
We have not opened and audited the exact announced number-field
Szpiro source in this turn, and do not invoke it.

Every hypothetical solution n>=8 must then satisfy

$$
(n!)^{3-2^{-r-1}} < 2^{10+7r} K_r P_n^7.
$$

Using n!>(n/3)^n and P_n<=4^n (E3.2), the following table gives
sufficient uniform constants K_r <=10^B to exclude ALL Brown
indices n>=n0. Unlike E3.22, no power subclass restriction is
needed. The column of degree caps uses d0=2^r.

|r|Degree cap|B at n0=100000|B at n0=10^9|
|---:|---:|---:|---:|
|0|1|708000|17080000000|
|1|2|821000|19210000000|
|2|4|877000|20270000000|
|3|8|906000|20810000000|
|4|16|920000|21070000000|
|5|32|927000|21210000000|

For each row put q=2^(r+1), a=3q-1; the script checks
n0^(100a)>3^(100a) 4^(700q) 10^(hq) with integer h and
B=(h-1)n0/100. It also checks 2^(10+7r)<10^(n0/100).
Thus ((n/3)^(a/q)/4^7)^n >10^(hn/100)
>=10^(h n0/100)> 2^(10+7r)10^B, which contradicts the preceding
inequality for K_r<=10^B. All comparisons are strict; no real-log
rounding enters. Combining with P4 or P2.1 gives the classification
conditionally on the appropriate numerical bound.

The larger tolerable numerical constant alone is not proof of
an improvement from the announced theorem: its actual constant may
grow much faster with field degree. An effective comparison
requires its precise hypotheses and degree dependence. We have
not established any of these uniform constants.

## E3.29: reproducible arithmetic checks, 2026-12-11

Script: scripts/geometry/frey_tower_check.py (standard-library Python;
run without -O). Checked Python 3.13.5. Output:
docs/research/frey-tower-results.json.

* Two independent combinatorial counts of local up-edge histograms:
  recurrence with up/down state, and primitive cyclic kernels in
  (Z/mZ)^2 with m=2^(r+1). The latter uses generator (1,b) with b
  even modulo m, normalizing the multiplicative coordinate.
  Intersection with mu_m has order g=gcd(b,m). Quotienting first
  by mu_g and then the remaining projection to the q-direction
  gives local Tate valuation multiplier g²/m relative to C0,
  or g²/(2m) relative to C1. For an initially downward edge,
  g=1 gives constant multiplier 2^-r relative to C1.
  The two histograms match for all r=0..14 (32767 paths counted
  across levels), including the exact mean.
* Independent arithmetic verification of primitive polynomials for j:
  for A=±32k, k=1..4, and each eligible first edge where a decreasing
  valuation is odd, follow one quadratic-root path to depth r=0..2
  (66 rows across 8 parameters). Use the explicit cubic translation
  and 2-quotient rule in nested quadratic algebras. One method computes
  det(T M_delta - M_c4^3) by fraction-free Bareiss determinants and
  exact interpolation. The other divides matrices over Q and computes
  the characteristic polynomial with Newton trace recurrence.
  Both yield identical primitive polynomial coefficients. The leading
  positive coefficient agrees with the exact predicted discriminant
  norm in all 66 rows. Why the leading coefficient gives this norm:
  the forced-degree lemma makes the characteristic polynomial the
  minimal polynomial up to a scalar; for its primitive integer
  normalization, multiplicativity of the nonarchimedean polynomial
  Gauss norm gives 1=|leading coefficient|_p prod_i max(1,|j_i|_p).
  Multiplying this formula across primes gives the norm of the
  denominator ideal, hence the minimal discriminant norm in this
  semistable case. These two arithmetic procedures share model
  generation; they are not independent hostile reviews or independent
  verification of semistability.
* All 12 scalar benchmark rows were checked with integer powers.
  These certify the numerical comparisons, not the Szpiro hypothesis.

Canonical row SHA-256:
35496b7155e5425760c5957298dacb00205ebe9e067ecd62b5bf2c4327b699ca
Output SHA-256:
bd281dd95dd0046e9b312fc6f98607beec6679f2e67b41300a70a5af757f7228
Script SHA-256:
62310edfaf578bfa1562f86d6ba48171f20aa6bde80239dcd933843a22ffcfca

Reproduce:
~~~sh
python3 -I scripts/geometry/frey_tower_check.py > /tmp/frey-tower.json
cmp /tmp/frey-tower.json docs/research/frey-tower-results.json
~~~

The larger trial with all three initial branches, 32 model parameters
and depth 3 timed out; no result from that run is asserted.
The reduced reproducible calculation completed in about 31 seconds.
The A=-64 exception is an exact algebraic negative control,
not a forced-degree test case for the odd-factor-heavy branch.

## Sources and limitations

Primary source for local 2-isogeny invariants: T. Dokchitser and
V. Dokchitser, Local invariants of isogenous elliptic curves,
Transactions of the AMS, DOI 10.1090/S0002-9947-2014-06271-5;
[arXiv:1208.5519v4](https://arxiv.org/abs/1208.5519).
Appendix A, Theorem A.1; Theorem 5.1(2); proof of Theorem 5.4.
Use only local statements, not any quantitative Szpiro constant.
Standard facts about different, norm and ramification are given
with their valuation argument above. E3.20 supplies the initial
semistable models and exact discriminants.

Independent hostile referee unavailable in this continuation.
Lean/Lake and external workspace rules unavailable. Standalone
lean/FreyTowerAverageDraft.lean contains only scalar arithmetic
lemmas, not the local geometry or the global theorem; it is
unbuilt and not included in the audited project. No full-project
test or Lean verification claimed. Registry is updated without
promoting written deductions to derived or formalized.

Final continuation: [E3.30–E3.36](E-frey-odd-neutrality.md) proves odd-degree
neutrality, the square-but-not-fourth-power upper-factor envelope, and an
all-degree numerical obstruction using the secondary description of the
announced Szpiro constants. The original archive could not be opened.
The remaining exceptional square cases are not claimed solved.
No merge requested or performed.
