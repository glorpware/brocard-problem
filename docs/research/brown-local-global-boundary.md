# Exact local realizability of the Brown squareclass constraints

Date: 2026-12-11. Final continuation of the dedicated r4 research branch.
Verified parent: 059e22bc2425b3e0a7e0e3942df4ca973af9d8e1.
Written proof, author-checked; independent mathematical review pending.
All mathematical implications below are unconditional. No abc, GRH,
announced conjectural theorem, or large finite Brocard search is used.

## 1. Statement

Let n>=8, F=n!, T=F/4=D*s^2 with D positive squarefree and s a
positive integer. Let d be a squarefree divisor of D, and c=D/d.
Use exactly the internal character kernel U_n in
brown-internal-external-character-sieve.md, including the dyadic rows.
Identify its vectors with divisors d. Let S be any finite set of
external primes q>n. The following are equivalent.

(A) d belongs to U_n. At every q in S, F+1 is a square in Q_q and
at least one root t in Q_q of t^2=F+1 has (t+1)/2 in d*Q_q^2.

(B) For every epsilon>0 and every choice of positive integer depths h_p
at the finite set P={p prime:p<=n} union S, there exist rational
u,v>0 satisfying

    d v^2 - c u^2 = 1,
    z=uv/s,      1<z<1+epsilon,
    v_p(z-1)>=h_p for every p in P.

In (B) put a=c u^2, b=d v^2, m=2b-1. These give rational
consecutive positive factors with the prescribed global rational
squareclasses, and

    b-a=1,   ab=T z^2,   m^2-F z^2=1.

Every p<=n has the exact valuation v_p(ab)=v_p(T), with the
entire block on one factor. The rational denominators of u,v,m,z
are coprime to every prime in P. Infinitely many such rational
points exist for every set of prescribed neighborhoods.

For q in S with F+1 a nonzero quadratic residue mod q, condition (A)
is exactly the previous external character row if (-F/q)=+1,
and imposes no extra row if (-F/q)=-1. In particular with only
such q in S, consistency of the combined binary system is equivalent
to existence of a single d and rational approximations as in (B).
This is a full local-realizability result for the specified rational
relaxation; it is NOT an integral local-global principle for Brocard.

## 2. Internal local root classes

At an odd prime p<=n, F+1 is 1 mod p. Hensel's lemma gives roots
t and -t in Z_p with residues +1 and -1. Put a_p=(t-1)/2,
b_p=(t+1)/2. They satisfy a_p*b_p=T and b_p-a_p=1.
One is a p-adic unit, the other has valuation e=v_p(T)>0.
For the t=+1 mod p branch, b_p=1 mod p is the unit; for the
t=-1 branch, a_p=-1 mod p is the unit.

The desired local point with z=1 exists iff

    a_p in c*Q_p^2 and b_p in d*Q_p^2

for some branch, since (a_p/c)(b_p/d)=s^2. The unit test on either
one factor suffices for both by this identity, once its valuation
parity is correct. If p|D, e is odd and the chosen nonunit factor
must be the one whose squarefree class contains p. If p does not
divide D, e is even and either factor can be the nonunit factor.
For odd p these possibilities are exactly the earlier rows:
if p|d require (-c/p)=1; if p|c require (d/p)=1; otherwise require
(d/p)=1 or (-c/p)=1. In the last case the disjunction is automatic
if (-D/p)=-1 and is one homogeneous condition if (-D/p)=1.
No full prime power is replaced by its radical in the actual
valuation statement; the parity only determines the squareclass.

At p=2, e=v_2(T)>=5 for n>=8, so F+1 is a square in Z_2.
Choose a root t=1 mod 4 and its negative. Exactly one of a_p,b_p
is even of valuation e, and the other is odd of residue +1
(if b_p odd) or -1 (if a_p odd) modulo 8, since e>=3.
An odd 2-adic unit is a square iff it is 1 mod 8.
If D is even its 2-bit determines the even factor, while if D
is odd either factor may be even. Thus with d_o,c_o their odd parts
the tests are d_o=1 mod 8 when b_p is odd, c_o=-1 mod 8 when
a_p is odd, including the correct choice of side when D is even.
These are exactly the two-character equations and the span condition
in the preceding manuscript. At all internal primes the rows are
therefore necessary AND sufficient for the existence of the two
local square roots of a_p/c,b_p/d on an allowed branch, including
the full valuations. Their signs can be chosen so u_p*v_p=s.

The restriction n>=8 is intentional: no assertion of this exact
equivalence is made using the weaker small-index dyadic rows in the
previous census.

## 3. External local root classes, including singular reductions

For q>n, F,T,c,d,s are q-adic units. Any root t of F+1 in Q_q
is integral; neither t+1 nor t-1 vanishes modulo q since q does
not divide F. Thus both a_q,b_q are units. By the product identity,
checking b_q in d*Q_q^2 automatically checks a_q in c*Q_q^2.
For an odd q this is precisely the test (2(t+1)/q)=(d/q).

If F+1 has a nonzero square residue, its two simple roots lift.
The product of the two character numerators is -4F. Their
Legendre symbols agree iff (-F/q)=+1; otherwise one of the two
roots works for every d. This gives exactly the previous
positive-only rows and explains why higher p-adic lifting at a
fixed eligible nonsingular prime adds no new information for
this rational conic model.

If F+1 is zero mod q, its possible p-adic roots reduce to zero.
The necessary squareclass row is then

    (d/q)=(2/q).

This row remains necessary for an integer Brown solution regardless
of whether the singular root actually lifts. For exact local
realizability also require F+1 to be a square in Q_q, i.e. its
valuation even and its remaining unit square mod q. If that
fails, no d works. In particular if n+1 is a prime q=3 or 5 mod 8,
Wilson gives F=-1 mod q; every Brown solution must have (d/q)=-1.
If U_n=0 this excludes that index. This is a supplementary
necessary row at a zero residue, NOT part of the preceding
nonzero-residue density calculation or of the finite positive-only
scan. No new finite performance claim is made for singular rows.

## 4. Global rational approximation

Consider the smooth projective conic

    d v^2 - c u^2 - w^2 = 0.

Its coefficients are nonzero and the quadratic form nondegenerate.
For every p<=n it has an affine point with z=1 by Section 2; for
every q in S such a point exists by (A) and Section 3.
At every other prime q>n, both d,c are units. In F_q the sets
{d v^2} and {1+c u^2} each have (q+1)/2 elements, so they intersect.
A corresponding affine point is nonsingular (u,v cannot both
vanish), hence lifts by Hensel's lemma. Over R the conic contains
the positive real point determined by

    a0=(sqrt(F+1)-1)/2, b0=a0+1,
    u0=sqrt(a0/c), v0=sqrt(b0/d).

Their product is s. Hasse--Minkowski supplies a rational projective
point, and a smooth conic with a rational point is isomorphic to
P^1 over Q by projection. See Poonen, Introduction to arithmetic
geometry, Theorems 26.3--4 and Corollary 26.5, p.40
(https://math.mit.edu/~poonen/782/782notes.pdf#page=40; page image
checked). Since D is nonsquare by Bertrand's postulate for n>=8,
there is no rational point with w=0. In particular the conic
represents the rational norm d in Q(sqrt(D)):
Norm(d v+u sqrt(D))=d. Norm solvability by itself is weaker
than the prescribed z=1 local conditions.

A rational conic satisfies weak approximation because P^1 does.
For completeness, after a rational change of projective coordinate
avoid infinity at the finitely many target parameters. For finite
p-adic targets t_p, take a fixed positive denominator B0 such that
B0*t_p is p-integral at all targeted p. For integers L tending to
infinity and coprime to those p, impose on an integer A the finite
congruences A=B0*L*t_p modulo p to a high enough power.
The Chinese remainder theorem supplies one arithmetic progression
of A with fixed step independent of L. The spacing of A/(B0*L)
on the real line tends to zero, so it can also enter any prescribed
real open interval. This proves the simultaneous approximation
statement, including nonintegral parameter targets.

Apply it to the local points u_p,v_p chosen to have uv=s, and
to a sufficiently small positive real arc with 1<uv/s<1+epsilon.
Such an arc exists: for a>0, u=sqrt(a/c), v=sqrt((a+1)/d),
and uv/s is strictly increasing continuously in a, equals 1 at a0,
and is greater than 1 just above a0. All the valuation inequalities
in (B) hold on open p-adic neighborhoods of the target points by
continuity. There are infinitely many rational points in the chosen
neighborhoods (one can keep choosing distinct parameter values,
or shrink the real arc to intervals with disjoint closures).
This proves (A) implies (B).

Conversely, take points in (B) with all h_p tending to infinity.
At each target p, z is a unit and m^2=1+F z^2 is p-integral, so m
is p-integral; at 2 it is odd. Hence a,b are integral at that p.
Since c,d are squarefree, a=c u^2 and b=d v^2 imply u,v in Z_p:
2v_p(u)+v_p(c)>=0 and v_p(c) in {0,1}, and similarly for v.
By compactness of Z_p^2 a subsequence converges to a local point
with uv=s and the same conic equation. That point yields a local
root t^2=F+1 and the required squareclasses. The preceding local
analysis now proves (A). Separate subsequences per prime suffice
for this necessity, although the original points satisfy every
prime condition simultaneously.

## 5. Quantitative denominator barrier

For a point in (B), write z=A/B in lowest positive terms and put

    Q0=product_{p in P} p^{h_p}.

The congruences imply gcd(B,Q0)=1 and Q0 divides A-B.
Because 0<z-1<epsilon, one has

    B > Q0/epsilon.

This is exact, with no unspecified constant. The integer-denominator
case B=1 is impossible for these deliberately nontrivial approximate
points whenever epsilon<=1. If instead an integral multiplier lies
within distance <1 of 1, it must be 1, and m^2=F+1 with rational m
then makes m an integer (rational square root of an integer).

Also the reduced denominators of m and z coincide: they are both
integral at p<=n; at p>n the norm equation and v_p(F)=0 imply
v_p(m)=v_p(z) whenever either is negative. Every prime q dividing
that common denominator lies outside P and satisfies (F/q)=1:
clear the common denominator and reduce the norm identity mod q,
where both numerators are units. Thus all the necessary denominator
mass is moved to untested split primes outside the factorial support.

### Exact illustration at n=8

F=40320, T=10080=70*12^2, d=1. The ordinary internal squareclass
conditions hold for d=1, but F+1 lies between 200^2 and 201^2.
Set

    t = 10816134130131289446 / 100000000000000000001
    u = 2t/(1-70t^2)
    v = (1+70t^2)/(1-70t^2)
    z = uv/12,  m=2v^2-1.

Direct exact Fraction arithmetic verifies m^2-40320*z^2=1 and
0<z-1<10^-6 (approximately 2.70920897765*10^-11).
For p=2,3,5,7, z=1 mod p^3. The common reduced denominator is

    3278949463508232350673738652031431824816348181252522360181439621099391298006161

and Q0=(2*3*5*7)^3=9261000. These values satisfy the strict
denominator bound. The parameter was found by CRT on the numerator
of z(t)-1 and an archimedean approximation; the verification uses
only exact rational arithmetic, not the floating approximation.

## 6. Consequences and limits

This establishes the precise boundary of the relaxed conic method:
every internal kernel vector can be realized arbitrarily closely
by rational consecutive factors preserving every internal valuation;
a finite set of external nonsingular positive rows adds exactly
the local squareclass information in the binary system. The result
does NOT say that an integral CRT reconstruction, additional global
factor-support constraints, an external nonresidue or singular
lifting failure, or additional external primes cannot reject an index.
It does NOT show that U_n is ever nonzero beyond its observed
exceptions, and does NOT prove or disprove eventual vanishing.

At an actual nonsolution, the previous fixed-n Chebotarev argument
implies that no fixed d survives all eligible external primes.
There is no contradiction with weak approximation, which prescribes
only finitely many places at a time. Neither that argument nor this
one proves every large factorial successor is nonsquare.

A useful target after this closeout is an independent integral
rigidity or denominator upper bound for the prescribed factorial
coefficient, combined with the explicit lower bound above. A
bound that only invokes local consistency and real proximity cannot
work on this rational relaxation. A separate target is eventual
vanishing of U_n, which would transfer the repeated-root count to
the unrestricted Brown problem but still not prove finiteness.

## 7. Verification evidence

New standalone exact diagnostics, actually run in this final session:
scripts/analysis/check_brown_local_realizability.py compares direct
digit-by-digit modular square-root lifts with the local formulas,
using Euler's criterion for the lifted unit classes and Jacobi
reciprocity for the predicted constraints. All allocations at
8<=n<=50 were checked at every internal prime and every external
prime q<=100 with nonzero square residue. There were 8862 allocations,
113812 internal and 52908 external comparisons, no discrepancies.
For the dyadic lift use precision e+6, more than enough to determine
the unit modulo 8 after dividing by 2 and removing its full valuation.
The four modular roots have the same two relevant squareclass pairs
as the two actual Q_2 roots at this precision. Singular external
rows were not included in this finite diagnostic.

The C++ census scripts/analysis/brown_internal_rank_census.cpp
uses two arithmetic modes (Euler criterion versus residue table,
Legendre factorial exponents versus cumulative smallest-factor
updates, high versus low pivots and opposite row order).
The complete 9997 CSV rows agree byte for byte for 4<=n<=10000.
Exactly 9975 indices have nullity zero, 22 have nullity one, and
none has larger nullity. The last nonzero case is 474; max omega(D)
is 834. This is a finite extension of this branch's earlier census,
not an asymptotic rank theorem, and not a new Brown search interval.
The two modes share matrix construction and sieve, and are not
independent researchers. See docs/data/brown-r4-final-validation.json
for exact hashes and reproduction commands. Both uploaded program
blobs match the local executed bytes.

No independent subagents, authenticated full checkout, owner workspace
or pinned Lean/Lake binaries are available in this final session.
No project checker, pinned build, or axiom audit is claimed.
The auxiliary Lean algebra source is uncompiled. All new material
remains unregistered pending those gates. Earlier reviewed claims
C6.1-C6.5 and earlier test receipts retain their original scope.
