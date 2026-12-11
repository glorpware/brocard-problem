# Separated factorial ratios: a stronger Runge cutoff and a sharp rank barrier

Date: 2026-12-11. Continuation and final mathematical milestone of
research/side-pade-triple-cutoff. Parent: 4566f7136ead90cc7a222916bc6df6287914c8ed.

Evidence status: D3.34–D3.37 are unconditional written proof candidates
with author self-audit; D3.38 is executed finite arithmetic. No independent
hostile-referee tool or pinned Lean executable is available in this
continuation. Do not transfer the earlier independent reviews of D3.26–27
to these statements. No abc, GRH or announced hypothesis is used.

## 1. Separated divisors and the strengthened cutoff (D3.34)

Let r>=2, F,L positive integers with F>2, and let

    1=A_1 < A_2 < ... < A_t,  A_i | L,
    A_(i+1) >= (8r+1) A_i.

Take integer exponents 1<=e_i<r, let k=sum e_i be divisible by r, and put
s=k/r>=1. Then

\[
 \boxed{6F\ge (r^2 L)^s}
 \quad\Longrightarrow\quad
 \prod_i (FA_i)^{e_i}\text{ and }\prod_i (1+FA_i)^{e_i}
 \text{ are not both perfect }r\text{-th powers}.                 \tag{1}
\]

The old D3.29 bound required F>4(4r^2 L)^k for arbitrary distinct
divisors. Here the separated ratios allow the exponent s=k/r instead of
k, and the prefactor is reduced as well. This does not claim the same
improvement for arbitrary distinct divisors.

### 1.1 Control of every omitted coefficient

Set alpha=e_1/r, c_j=binom(alpha,j), and write

\[
 B(z)=\prod_i(1+z/A_i)^{e_i/r}=\sum_{j\ge0}b_j z^j
      =(1+z)^\alpha \sum_{\ell\ge0}h_\ell z^\ell .
\]

All series converge absolutely at |z|<1. Set S=sum_{i>=2}1/A_i.
The geometric separation gives S<1/(8r), because the list is finite.
For each factor exponent gamma in (0,1), every binomial coefficient
has absolute value at most 1 (use the product defining binom(gamma,j)).
Consequently |h_l|<=S^l: the multinomial expansion has each weak
composition term occurring with coefficient at least one.

All c_j are nonzero. For j>=2,

\[
 |c_{j-1}/c_j|=j/(j-1-\alpha)\le 2r,
\]

since the ratio decreases with j and 1-alpha>=1/r. For j=1,
|c_0/c_1|=1/alpha<=r. Thus for 1<=l<=j,
|c_(j-l)|<= (2r)^l |c_j|, including l=j. Convolution gives the
uniform-in-j strict inequality

\[
 |b_j-c_j|\le |c_j|\sum_{\ell=1}^{j}(2rS)^\ell
             < |c_j|/3,\qquad j\ge1.                            \tag{2}
\]

It follows that sign(b_j)=(-1)^(j-1) for every j>=1, and
(2/3)|c_j|<|b_j|<(4/3)|c_j|. Since
|c_(j+1)|/|c_j|=(j-alpha)/(j+1)<1 for j>=1, we have
|b_(j+1)|<2|b_j|. Moreover |c_j|<=|c_2|=alpha(1-alpha)/2<=1/8
for all j>=2, hence |b_j|<1/6 there.

For F>2 the series tail after j=s is alternating with strictly
decreasing magnitudes (ratio <2/F<1). Its sign is that of its
first term, (-1)^s, and its magnitude is positive and at most
|b_(s+1)| F^(-s-1). This supplies nonvanishing without the old
L^k lower bound for a possibly late nonzero coefficient.

### 1.2 Exact denominator cancellation

If the unshifted product is an rth power, then prod A_i^e_i=a^r
for an integer a>=1, because F^k=(F^s)^r. Since A_i|L, the product
divides L^k=(L^s)^r; valuation comparison gives a|L^s.

For completeness, r^(2j) binom(e/r,j) is integral for 1<=e<r:
it equals r^j prod_{u=0}^{j-1}(e-ru)/j!. At primes dividing r,
r^j clears the factorial denominator. At a prime not dividing r
the unique congruence e-ru=0 mod p^b occurs at least floor(j/p^b)
times among j consecutive u, clearing every prime-power contribution.
This includes composite r. By convolution, (r^2 L)^j b_j is an
integer for every j>=0.

Put D0=(r^2 L)^s, d=D0/a in Z_{>0}, and

\[
 Q(X)=a\sum_{j=0}^s b_j X^{s-j},\qquad
 Y=\left(\prod_i(1+FA_i)^{e_i}\right)^{1/r}
    =aF^s B(1/F)>0 .
\]

Then dQ(F)=D0 sum_{j=0}^s b_j F^{s-j} is integral, because
j<=s and (r^2 L)^j divides D0. The sign and upper bound in section
1.1 give

\[
 0<d|Y-Q(F)|< D0/(6F)\le1 .                                  \tag{3}
\]

If the shifted product is an rth power, Y is integral, so
d(Y-Q(F)) is a nonzero integer of absolute value <1. Contradiction.

Notice that multiplying by D0 instead of D0/a loses the crucial
cancellation. Condition (1) permits equality 6F=D0: the strict
coefficient bound in (2) ensures strict inequality in (3).
All active exponents must be positive and below r. A zero exponent
is simply discarded before applying this lemma; if the least remaining
ratio is not 1, rebase at that factor whenever the ratios form a
divisibility chain.

## 2. Improved factorial-window independence (D3.35)

For prime r let G_r be the F_r-vector space of positive rational
numbers modulo rational rth powers. Let N>=8r and H>=1 be integers,
and n_1,...,n_t distinct indices in [N,N+H], t>=1. Write
L=(N+H)!/N!. Assume

\[
        6N!\ge (r^2 L)^{\lfloor (r-1)t/r\rfloor}.              \tag{4}
\]

Then the vectors (1,[n_i!],[n_i!+1]) are independent over F_r.
A nonzero relation would have representatives 0<=e_i<r, with
k=sum e_i>0 divisible by r and both products perfect rth powers.
For the active indices in increasing order, rebase at their smallest
n_*: F=n_*!, A_i=n_i!/F, and L'=n_max!/F. The ratios are integers
forming a divisibility chain, A_1=1, and successive ratios are at
least N+1>=8r+1. Also A_i|L', L'|L, F>=N!>2,
and s=k/r<=floor((r-1)t/r). Hence (4) implies (1). For t=1 no
nonzero augmented relation exists, so the case s=0 is not used.

If there is a prime p with (N+H)/2<p<=N, the augmentation can be
removed: every n_i! has p-valuation exactly one. A relation of
the unaugmented paired classes already has sum e_i=0 mod r.
The additional prime condition holds eventually for H=O(sqrt N)
by the prime number theorem. It is not claimed for arbitrary H.

For t=H+1, the rank argument from D3.30 gives

\[
 \sigma_r(N,H)\ge H-\rho_r(N,H),
\]

where rho_r is the rank of the H successive integer increment
classes and sigma_r is the rank of the H+1 shifted factorial classes.
Indeed the projection to (1,[n_i!]) has rank 1+rho_r, by subtracting
the first column and taking successive differences. The full rank
H+1 cannot exceed the sum of the two projection ranks.

For fixed r and fixed 0<c<sqrt(r/(r-1)), (4) holds uniformly for
1<=H<=c sqrt(N) for all sufficiently large N. Its right-hand
logarithm is at most ((r-1)c^2/r+o(1))N log N, whereas log(6N!)
=N log N+O(N). Thus D3.31's mean rank lower bound and positive
fraction of high-rank blocks apply for this larger range of c.
The limiting mean constant 1-log 2 is unchanged. For fixed t>=2
the size condition also holds eventually for H<=cN with fixed
0<c<1/floor((r-1)t/r) when that floor is positive; if the floor
vanishes, (4) is immediate. The asymptotic statements assert
effective elementary size estimates, not a practical computed onset.

At N=100000,H=420, exact factorial comparison verifies (4) for r=2;
increment rank is 375, so shifted squareclass rank is at least 45.
The old sufficient D3.30 condition fails there. This is a lower bound,
not the exact rank of the shifted values.

## 3. Uniform four-index family from a=7 (D3.36)

For every integer D>=1 and a>=7, put u=D a^2, v=D(a+1)^2.
The product of j!+1 over j in {u-1,u,v-1,v} is not a square.
In particular those four distinct indices cannot all be Brocard
indices. This strengthens D3.32, which required a>=32.

As before the unshifted product is
((u-1)! (v-1)! D a(a+1))^2. Use N=u-1>=48, H=v-u+1,
L=v!/(u-1)!, t=4, r=2. We verify 6 (u-1)!>16 L^2.
Here u>=49, v/u<=(8/7)^2=64/49, H<=15u/49+1,
log(v/u)<=15/49. The elementary integral bound for u! gives

\[
 \log((u-1)!)\ge (u-1)\log u-u+1,\quad \log L\le H\log v.
\]

Thus log((u-1)!)-2log L-log(8/3) is at least

\[
 ((19/49)u-3)\log u-u-2(15u/49+1)(15/49)+1-\log(8/3).
\]

We use log u>=log49>15/4: log2>=56/81 by the first two
positive terms of the atanh series, and
log(49/32)>=17/49 by integrating 1/x. The exact rational inequality
5(56/81)+17/49>15/4 proves the desired bound.
Also log(8/3)<1 because e>65/24>8/3. The lower bound therefore
exceeds the affine expression
((19/49)u-3)(15/4)-u-2(15u/49+1)(15/49).
Its slope is (19/49)(15/4)-1-450/2401>0, and its value at
u=49 is 59/49>0. All three scalar comparisons were checked exactly.
Apply (4), or directly (1) with four unit exponents.

This bound is uniform even when D grows with a. It is not claimed
optimal. The strengthened sufficient inequality fails at a=6,D=1,2
and succeeds at a=6,D=3. Failure of the size test is not a
counterexample to nonsquareness of the product.

## 4. Sharpness of the rank-only inference, including local congruences (D3.37)

Fix a prime r, any finite list of vectors v_i in a vector space V
over F_r, and a positive integer modulus T. Let S be a subset of the
indices. There exist pairwise coprime integers C_i>1, all congruent
to 1 modulo T, such that

  (i) C_i is an rth power exactly for i in S;
  (ii) the vectors (v_i,[C_i]) in V direct-sum G_r are independent

if and only if the columns v_i indexed by S are independent.

Necessity follows because [C_i]=0 for i in S, so every dependency
of those v_i would be a dependency of the augmented pairs.

For sufficiency, construct the positive C_i sequentially. If P is the
product of previously constructed C_j (P=1 initially), choose
C_i=(TP+1)^r for i in S, and C_i=(TP)^r+1 otherwise. Every new C_i
is 1 mod T and 1 mod each previous C_j, so the list is pairwise
coprime. For i outside S, (TP)^r<C_i<(TP+1)^r since TP>=1 and r>=2;
hence a prime divisor of C_i has valuation not divisible by r.
Those primes are disjoint between indices. Taking their valuations
modulo r proves the nonzero classes outside S are independent.
A relation of the paired vectors must vanish on all indices outside
S, and independence within S then kills the remaining coefficients.

In particular, for v_i=(1,[n_i!]), every singleton S is possible in
this synthetic model, and every independent subset S is possible.
Taking S to be a basis of the column span shows the lower bound
rank([C_i])>=t-rank(v_i) implied by joint independence is sharp:
the construction attains equality. Even the local congruences
C_i=1 mod T and pairwise coprimality do not improve that bound.

These C_i are NOT asserted equal to n_i!+1, nor are they required
to have the height or the pairwise exact gcd identity of actual
factorial successors. This is a sharp information barrier for
using only the rank property and those congruences, not an
arithmetic counterexample to the Brocard conjecture. To exclude
a single hypothetical square requires additional information
linking the actual values, not just their abstract class ranks.
It also explains why the rank bound does not imply finiteness.

## 5. Executed tests, corrections and self-audit (D3.38)

The standard-library verification script
scripts/analysis/verify_separated_power_classes.py was executed
under Python 3.13.5 twice; its outputs agree byte for byte.
It compares direct binomial convolution with the independently
derived coefficient recursion from B'/B=sum_i(e_i/r)/(A_i+z).
The finite grid has 2,145 distinct parameter-list/exponent
configurations (r=2,3,4,5,6; t=2,3,4; geometric ladders with
ratios 8r+1,8r+2,(8r+1)^r; genuine consecutive and step-two
factorial ratios for N=8r,8r+3,64; all active exponent tuples
with sum divisible by r; duplicate ladders removed within each
r,t). It compares 16,860 coefficient identities through order
s+5 and verifies sign, strict dominance, integrality, and the
coefficient ratio bounds. In all 358 cases with perfect-power
leading product, the integer a divides L^s and the strict
bracket of (3) is checked at F=max(3,ceil(D0/6)) by comparing
rational rth powers with the integer shifted product. Exact
integer-root bisection (isqrt for r=2) also rejects each shifted
product. These tests are finite, not proof by enumeration.

Retained counterexample to omitting coefficient separation:
A=(3,4,8,24), L=24, e=(1,1,1,1), r=2, has a^2=2304=48^2,
b_3=0 and b_4=-25/663552. So a square leading product and
distinct integer divisors alone do not ensure the first omitted
coefficient is nonzero. This is not a counterexample to (1)
under its separation hypothesis or to the general D3.29 theorem.

The four new windows use two exact GF2 rank implementations;
N=100,H=12; 1000,40; 10000,130; 100000,420. Both the new
and old size comparisons are evaluated as integers; the old
condition fails in all four, the new passes in all four.
84 (D,a) cases D=1,2,3,5,10,37 and a=7..20 pass the new
family inequality, and all 54 old a=32..40 cases replay.
A synthetic six-column matrix exhausts 64 proposed square
sets; 44 satisfy the necessary independence condition, and
20 fail. Direct rank agrees with the constructive criterion;
the minimum synthetic shifted rank is 2. A separate exact
construction checks local congruences, coprimality and strict
power gaps for r=2,3,5.

The separately authored replay script
scripts/analysis/replay_power_class_checks.py reproduces the
D3.33 totals of 7758 coefficient configurations, 704 endpoint
cases, maximum product bit length 1664, and all four stored
rank/smooth-count/factorial/cutoff bit-length records using direct
convolution, integer root bisection, trial factorization and set
elimination. The old 54 family cases replay in the new verifier.
This is a fresh finite replay, not an independent mathematical
review. The prior D3.29–32 claims were author-audited for the
same proof boundaries (degree, nonzero remainder, prime versus
composite r, rank projections, and uniform smooth-count argument).
No invalid step was identified; none is promoted on self-review.

The antecedent method is classical polynomial-part Runge:
Hajdu, Herendi, Tengely, Varga, Square values of Littlewood
polynomials, Ramanujan J. 65 (2024), 1205–1226,
doi:10.1007/s11139-024-00935-1 (publisher HTML rechecked).
No external publication priority claim is made. The separation
and denominator refinement above is proved directly, not taken
from that article.

No new independent referee was available. No full repository
gate, Lean build or axiom audit was performed. The Lean draft
records only the elementary rational remainder-budget step,
not the analytic proof. Previous reviewed D3.26–27 remain
reviewed, and D3.25 uniform short-module height remains unproved.
The new branch results do not improve the stronger parallel
cubic-log counting claims, extend the finite Brown search,
or resolve the existence of an isolated additional solution.
