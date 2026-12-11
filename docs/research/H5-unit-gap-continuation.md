# H5 continuation — forced-block reconstruction and restricted Brown counting

Date: 2026-12-11. Branch research/side-exponent-capacity-sharpness.
Continuation base 70ec5f776891ada854228489660efbba706191c8; reservation
094edada30577c09a3bc6da05091191aa8219a1a.

**Evidence status.** UGC1–UGC5 are local candidate labels, not registered
claim IDs. The theoretical arguments below are written unconditional
proofs awaiting a separate hostile referee. The finite computations ran
and agreed; they are not proofs of the infinite statements. No abc, GRH
or announcement hypothesis is used. Neither independent review nor
Lean/Lake nor a complete authenticated local checkout was available in
this continuation. The existing claims.sql and generated index are
unchanged. No claim is promoted or newly formalized. No publication
priority, unrestricted solution bound, or merge is claimed.

The closest prior work is H5.8–13 (sharp exponent capacity), B8.28–31
(omitted cofactor in the doubled/Pell-square subclass), and the signed
agreement and weighted packing arguments C6.1–3 on the parallel Brown
counting branch. The new results apply to arbitrary normalized neighbors
with an odd-exponent cap: a signed-gap/gcd reconstruction, explicit
two-prime dominance for exponentially large gaps, logarithmic counting
of the capped family, and stronger pair separation in that family.
The previous near-balanced nonconsecutive constructions do not impose
the exact unit gap.

## UGC1. Recover a signed gap and the omitted cofactor

For n>=4 set N=n!/4 and e_p=v_p(N). All primes through n, including
2, divide N. Let delta=0 prescribe an odd selected factor, delta=1 an
even selected factor, and k>=0 be an integer. Form E by taking all
complete odd prime blocks p^e_p with e_p<=k, and also the entire 2-block
if delta=1. Put A=N/E. Thus gcd(A,E)=1. An eligible split means positive
coprime factors u,v with uv=N, u of parity delta and K_odd(u)<=k.
Exactly these splits are

    u=E/z, v=Az, z an odd positive unitary divisor of E.

Here unitary means z|E and gcd(z,E/z)=1. The oddness of z is essential
when the 2-block is required in u. The equivalence follows from
coprimality, which assigns every prime block in its entirety to a side.
Let g=u-v. Then

    E=A z^2+g z,      gcd(|g|,N)=1.

For the gcd assertion, any prime dividing N divides exactly one of u,v,
so it does not divide their difference. In particular g!=0 since N>1
and the split is coprime.

Let H>=1 be an integer with 2H^2<=N. For any eligible split with
0<|g|<=H, one has v<=2u: otherwise |g|>v/2 and g^2>uv/2.
Consequently z^2<=2E/A, and

    Z=floor(sqrt(2E/A))=isqrt(floor(2E/A)).

The equivalent integer formula Z=isqrt(2N)//A will be used in the
independent arithmetic implementation. If Z=0, size alone excludes
every such gap.

For any divisor G>2HZ of A, take the signed centered remainder

    r_G=E mod G in (-G/2,G/2].

The product gz is congruent to E mod G and |gz|<=HZ<G/2. Uniqueness
in this interval gives r_G=gz. In particular if two adequate moduli
give different signed remainders, every eligible split has |g|>H.
No coprimality between the moduli is needed for this implication.

If one adequate G exists, it recovers the *only possible* cofactor and
gap without enumerating divisors:

    r=r_G, z=gcd(|r|,N), g=r/z.

Indeed z|N and gcd(g,N)=1. Conversely these formulas give a valid eligible
split of the specified gap exactly when all the following checks pass:

    0<|r|<=HZ, 1<=z<=Z, z odd, z|E, gcd(z,E/z)=1,
    gcd(|g|,N)=1, 0<|g|<=H, E=A z^2+r.

The last identity gives u-v=r/z, and the unitary-divisor conditions give
the required coprimality, parity and exponent cap. Checking only the
residue or even its cofactor is not sufficient. For a unit gap r=+z
or -z. Using a single common sign is indispensable: folding absolute
values separately at different moduli loses it.

Although the exact verifier may form E and N, r can be obtained by
multiplying the eligible blocks modulo G. For r!=0 the gcd can likewise
be computed as gcd(|r|, N mod |r|) without forming the full factorial.
The unitary-factor conditions can be tested by dividing z by eligible
whole blocks. The last identity can be tested exactly if a candidate
remains. This is a reconstruction/filter, not a proven faster search
algorithm; no time-complexity improvement over existing sieves is claimed.

For context, uniqueness near balance already follows from the spacing
of possible v=Az when A is huge. The contribution is recovery from
smaller forced moduli, not uniqueness in itself.

### Fixed-prime-set asymptotic reconstruction

Fix c>0 and parity delta, and take k=floor(c sqrt(n)). Write
c_delta=exp(1/2-gamma)/2^delta as in H5.12. The forced odd primes lie
between the cutoffs y=n/(k+1) and y+1: all p<=y are forced, and none
p>y+1 is forced, since e_p<=n/(p-1). The difference affects at most one
prime and has log block mass O(sqrt(n) log n). The normalized 2-block
has log mass n log 2+O(log n). Legendre's digit formula and
S(x)=sum_{p<=x} log(p)/(p-1)=log x-gamma+o(1) yield

    log A=n(.5 log n-log c-gamma-delta log 2)+o(n),
    log sqrt(2E/A)=n log(c/c_delta)+o(n).

For Legendre's replacement the error is at most
pi(y) log n+theta(y)+O(log n)=o(n). If c<c_delta then Z=0 eventually.
In all cases log max(1,Z)/n tends to max(0,log(c/c_delta)).

For any fixed lambda>=0 choose two fixed disjoint sets S_1,S_2 of odd
primes, each with

    sum_{p in S_i} log(p)/(p-1) > lambda+max(0,log(c/c_delta)).

They exist because the weighted sum diverges after removing any finite
set. Every prime in the sets is forced for all sufficiently large n;
the full block products G_i have log mass
n sum_{p in S_i} log(p)/(p-1)+O_{S_i}(log n).
Thus for any integer 1<=H<=exp(lambda n), eventually both G_i>2HZ and
2H^2<=N, uniformly in H. Every small-gap split must satisfy the exact
signed-remainder agreement and gcd reconstruction. The sets are fixed
before n grows; the proof supplies no numerical onset here.

**Limitation:** this is not a proof that the remainders disagree for
every sufficiently large n. No independence or distribution law for
these actual remainders has been assumed.

## UGC2. Explicit two-prime domination, n>=2*10^9

For delta=0 use c=6/5; for delta=1 use c=3/5. Take k=floor(c sqrt(n)),
H=2^floor(n/5), and G_3=3^e_3, G_5=5^e_5. For every integer
n>=n0=2*10^9, both G_3 and G_5 divide A and

    G_3>2HZ and G_5>2HZ.

Moreover log Z<.263 n when Z>=1. These bounds are explicit, not
extrapolated from the finite experiment.

Proof. Put y=n/(k+1). For n>=n0, sqrt(n)>44000,
21<log n0<22, and log n/sqrt(n)<=log n0/sqrt(n0)<1/2000
(the function decreases for n>e^2). Since .6<=c<=1.2,

    44000/(1.2+1/44000)<=y< (5/3)sqrt(n).

The lower bound exceeds 34000, so H5.8 applies, and the 3- and 5-blocks
are forced. By the base-p digit formula,
v_p(n!)>=n/(p-1)-log(n)/log(p)-1. Subtract the normalization at 2
and, for delta=1, allow removal of its whole block (at most n log2).
This gives

    log A >= n(S(y)-delta log2)-pi(y)log n-theta(y)-2log2.

Use H5.8, namely S(y)>log y-.5782, and the elementary bounds
pi(y)<=y, theta(y)<=y log n. Also log N<=n log n-n+1+log n
by integrating the increasing logarithm (dropping -log4 is safe).
If Z>=1, then log Z<=.5 log(2E/A)=.5 log2+.5 log N-log A.
Combining these inequalities, and using
.5 log n-log y=log((k+1)/sqrt(n))<=log c+1/(c sqrt(n)),
gives

    log(2HZ)/n
      < log(6/5)+.0782+(log2)/5 + 1/600
          + 5/(3*44000) + 15/n0.

Here log c+delta log2=log(6/5), the two digit-error terms total
at most (10/3)log(n)/sqrt(n)<1/600, and the remaining additive
error is bounded by ((1+log n)/2+(7/2)log2)/n<=15/n0.
This uses monotonicity of (log n)/n and 1/n, not a false uniform
upper bound on log n itself. Omitting the (log2)/5 term gives an
upper bound for log Z/n. The scalar certificate proves

    log(2HZ)/n < .401,
    log Z/n < .263.

For p=3,5 the same digit bound gives
log G_p/n >= log(p)/(p-1) - (log n+log p)/n
             > .4023,
as log 5>1.609437 and log 3>1.098612, and the error is below 24/n0.
If Z=0, dominance is trivial. Finally n!/4>=2^(n-3) for n>=4 and
2H^2<=2^(1+2n/5)<=2^(n-3) for n>=7. This checks the height hypothesis.

It follows that, throughout this infinite range, any unequal centered
remainders at the 3- and 5-blocks certify an integer gap greater than
2^floor(n/5) for every eligible coprime split, not merely the lack of
a unit gap. The comparison uses moduli of O(n) bits rather than the
Theta(n log n)-bit factorial, although the proof's exact cutoff check
in the finite code uses full integer sizes.

## UGC3. Pair separation by the mass of switched blocks

A direct consequence of the exact gap, valid for arbitrary distinct
Brown indices n<m, is the following. Choose either normalized neighbor
u_j at each index, and write v_j for the other, g_j=u_j-v_j in {+1,-1}.
Let M be the product of those complete prime-power blocks of n!/4 which
are allocated to the same named side (u or v) at both indices. The
blocks of n!/4 divide the corresponding blocks of m!/4. Then

    M=gcd(u_n,u_m) gcd(v_n,v_m)
      divides u_n - (g_n*g_m) u_m.

Indeed the matched u blocks divide both terms and the matched v blocks
divide the same difference by u_j=v_j+g_j. The displayed gcd products
are coprime. The difference is nonzero: a sum is positive, while equality
of the u factors with identical gap sign would imply equality of the v
factors and of the distinct factorials. Hence

    M <= u_n+u_m <= 4 sqrt(m!/4).                    (A)

This is the signed agreement mechanism of concurrent C6.1, here with
orientation chosen by the cap (rather than the 2-block). We now bound
the mass of *switched* primes using the exponent cap. That deduction
is separate from C6's unrestricted packing estimate.

### General square-root-to-three-quarter-power caps

Fix C>0 and 1/2<=eta<3/4. Consider only Brown indices admitting some
selected neighbor with K_odd(u_j)<=C j^eta, with either parity allowed.
For any two sufficiently large such indices n<m,

    m/n >= 3/(2 eta)-1 - O_{C,eta}(1/log n).         (B)

For eta=1/2 this says the limiting minimum ratio is at least two.

Proof. Let k_j=floor(C j^eta), define E_j,A_j with the actual parity
and z_j=E_j/u_j. Since the forced cutoff is
j/(k_j+1) ~ j^(1-eta)/C, the prime-sum estimate and Legendre error
O(j^(1-eta) log j)=o(j), together with the possible 2-block of O(j),
give

    log A_j=(1-eta)j log j+O_{C,eta}(j),
    log E_j=eta j log j+O_{C,eta}(j).

The potential boundary prime at y_j<p<=y_j+1 has mass
O(j^eta log j)=o(j). At a Brown index
log u_j=.5 log N_j+O(1), so

    log z_j=(eta-.5) j log j+O_{C,eta}(j).          (C)

These estimates also show that eta<1/2 has no sufficiently large capped
indices (capacity alone). To prove (B), restrict to n<m<=3n; for larger
ratios the asserted bound is automatic. There exist fixed a,b>0
depending only on C,eta such that all odd p<=a n^(1-eta) are forced at
both indices, and all odd p>b n^(1-eta) are eligible at both, since
y_j<=j^(1-eta)/C and forced primes are <=y_j+1.
The complete n-block mass of the intervening band is at most

    n [S(b n^(1-eta))-S(a n^(1-eta))]=O_{C,eta}(n).

This is uniform in m<=3n, since a,b are fixed. Include the 2-block at
O(n) cost even when the parities differ. No p in the forced region can
switch. Any switched prime in the common eligible region must occur
in at least one omitted cofactor z_n,z_m, and its entire n-block divides
that cofactor (even when it is omitted only at m). Hence

    log M >= log N_n-log z_n-log z_m-O_{C,eta}(n).

Use (C), log N_n=n log n+O(n), and m log m=m log n+O(n)
uniformly for m<=3n. Compare with (A), whose upper logarithm is
.5 m log n+O(n). Rearranging gives

    (1.5-eta)n - eta m <= O_{C,eta}(n/log n).

Division proves (B) without a same-parity or same-gap-sign restriction.

Consequently, if B_{C,eta}(X) counts these capped Brown indices <=X,

    limsup B_{C,eta}(X)/log X <= 1/log(3/(2eta)-1)  (1/2<=eta<3/4).

For any fixed ratio strictly between 1 and 3/(2eta)-1, all sufficiently
large consecutive elements of this subset must exceed that ratio.
The elementary geometric count and then the limit in the fixed ratio
prove the assertion; no uniformity in eta approaching 3/4 is claimed.
In particular at square-root scale the coefficient is at most 1/log2.
This remains true for different fixed positive cap constants by using
their maximum.

### Explicit pair ratio 17/10 for the UGC2 caps

For all n>=2*10^9, if n and m>n both have a selected odd factor with
K_odd<=1.2 sqrt(index) or a selected even factor with
K_odd<=.6 sqrt(index), then

    m > (17/10)n.

Proof by contradiction with m<=1.7n. Put x=(4/5)sqrt(n) and
y=(11/5)sqrt(n). Both lower forced cutoffs exceed x since
sqrt(n)>44000 and 1/(1.2+1/44000)>.8. Both upper forced cutoffs
are below y since sqrt(1.7)<1.31 and (5/3)*1.31+1/44000<2.2.
As in (C), switching can only cost the intervening band, the 2-block,
and log z_n+log z_m. The band estimate follows from Rosser–Schoenfeld
1962, Theorem 9 (theta(t)<1.01624 t for t>0) and Theorem 10
(theta(t)>.98 t for t>=7481). Both were read on rendered p.71.
Partial summation for 1/(t-1) gives

    S(y)-S(x)
      <= theta(y)/(y-1)-theta(x)/(x-1)
           + integral_x^y theta(t)/(t-1)^2 dt
      < 1.02 [1+log((y-1)/(x-1))+1/(x-1)]-.98
      < 1.08.

The first line is actually equality, written as <= for the estimate.
Here x>35200, (y-1)/(x-1)<2.751, log(2.751)<1.013,
and 1/(x-1)<1/35199. The interval is (x,y], so a prime at x is
forced and is not counted twice. UGC2 gives log z_j<=log Z_j<.263 j.
The switch mass is therefore strictly below

    [1.08+.694+.263*2.7]n = 2.4841n < 2.485n.

We have log M>n log n-3.485n-log4 by the factorial integral
lower bound. On the other hand (A) and the upper factorial integral give

    log M <= log4+.5 log N_m
        <= log4+.85 n log n+.85 n(log1.7-1)
                  +(1+log(1.7n))/2.

The function t log t-t increases for t>=1, justifying use of m<=1.7n.
Subtracting the second bound from the first leaves more than

    n[(3/20)*21-3.485-(17/20)(.531-1)-16/n0] > 0.

For the additive error use monotonicity of log(n)/n:
(2log4+(1+log(1.7n))/2)/n<16/n0. The exact rational certificate
gives margin 7956249/125000000. This contradicts (A).

Thus the number of these capped indices in [2*10^9,X] is at most
1+floor(log(X/(2*10^9))/log(17/10)) for X>=2*10^9.
There is no assertion of a numerical exclusion at an isolated index
beyond the finite experiment.

## UGC4. Logarithmic counting for every fixed sublinear power cap

The argument for pairs is particularly strong below eta=3/4.
A weighted packing argument covers *all* fixed 0<eta<1.

For a baseline integer a>=4, width H>=0, and fixed real 3<=Y<=a,
consider those Brown indices j in [a,a+H] at which at least one
normalized neighbor omits every odd prime p<=Y. Orient a signed root
x_j of x(x+1)=N_j so that these forced blocks divide x_j:
take x_j=v_j when v_j is lower, or x_j=-v_j when v_j is upper,
where v_j is the neighbor carrying all the indicated primes.
Thus |x_j|<=2sqrt(N_j). The signed roots are distinct because their
polynomial values are distinct. At baseline N_a define weights
w_p=log(p^e_p(a)), T=log N_a, and

    W=W(a,Y)=sum_{3<=p<=Y} w_p,
    D=log(N_(a+H)/N_a), U=D+4 log2.

Every baseline block divides exactly one of x_j,x_j+1. Encode these
by signs s_j(p) in {+1,-1}. The product of agreeing blocks divides
the nonzero difference x_i-x_j. Since |x_i-x_j|<=4sqrt(N_(a+H)),
their weighted inner product is at most U. Meanwhile all odd
coordinates p<=Y agree (with the same orientation), with total mass W.
If L is the number of such indices, the vectors with coordinates
sqrt(w_p)s_j(p) give

    L^2 W <= ||sum_j vector_j||^2 <= L T + L(L-1)U.

For W>U this yields the exact bound

    L <= (T-U)/(W-U).                              (D)

The empty case is immediate since T>=W>U. This is the weighted
sign-packing argument of C6.2 with a whole forced prefix aligned,
rather than only the dyadic block.

For a fixed C>0 and 0<eta<1, put Y=a^(1-eta)/(2C).
For sufficiently large a, 3<=Y<=a and every index j>=a with a cap
floor(C j^eta) omits all odd primes through Y from its selected
factor: floor(j/p)>=floor(C j^eta)+1. Thus (D) applies.
The weighted sum and Legendre's formula give

    W=(1-eta)a log a+O_{C,eta}(a),
    T=a log a+O(a).

For any fixed 0<t<1-eta take H=floor(t a). Then
U<=t a log a+O_t(a), while W>U eventually. Formula (D) bounds the
number of capped indices in this interval by a constant depending
only on C,eta,t. Cover the positive integers beyond the onset by
successive integer blocks with next start a+floor(t a)+1, so that
the starts increase by a factor at least 1+t. There are O(log X)
blocks through X. Therefore

    B_{C,eta}(X)=O_{C,eta}(log X), 0<eta<1.

This is a restricted consequence of C6, not an unrestricted new
count. For 0<eta<1/2 the capacity calculation gives eventual
exclusion anyway; for eta>=3/4 the packing method is essential to
this proof. The pair method of UGC3 improves the leading counting
constant for smaller eta. A large Brown index need not have either
neighbor satisfying any fixed sublinear cap (e.g. the allocation
may put 3 and 5 on opposite sides). No reduction of the full
Brocard conjecture to this family has been proved.

### Variable roughness cutoffs

A useful equivalent structural form uses a fixed baseline Y on each
dyadic shell [N,2N). For 3<=Y<=sqrt(N), uniformly over all baselines
a in the shell, W(a,Y) is bounded below by an absolute positive
constant times a log Y for all sufficiently large N. To see this,
replace the valuations by a/(p-1); the error is O(Y log(2N))=o(N)
uniformly. For Y beyond a fixed threshold use S(Y)-log2 ~ log Y;
for bounded Y use just the 3-block, whose mass is asymptotic to
a log3/2. These two cases give a single positive absolute constant.
Use blocks of length comparable to N log Y/log N with sufficiently
small absolute proportionality constant so U<=W/2 on every block.
Each has at most O(log N/log Y) eligible indices by (D); the shell
has O(log N/log Y) blocks. Thus the number of indices in the shell
with some neighbor avoiding odd primes through Y is

    O((log N/log Y)^2),

uniformly over that range of Y. For a fixed positive power cutoff
use min(Y,sqrt(N)) if necessary; this gives a constant shell count.
For Y growing like a positive power of log N it gives
O((log X)^3/(log log X)^2) upon summing dyadic shells, since
sum_{j<=J} j^2/(log j)^2=O(J^3/(log J)^2) (split at sqrt J).
This statement applies only to the indicated rough-factor family.

## UGC5. Exact finite certificates and failed shortcuts

Run from the repository root:

    python3 scripts/arithmetic/sharp_capacity_unit_gap.py 5000 > /tmp/gap.json
    cmp /tmp/gap.json docs/data/sharp-exponent-capacity/unit-gap-5000.json

The executed script uses only standard-library Python. Method A uses
sieve primes, Legendre valuations, direct E and A products, the integer
square-root size budget, centered remainders, gcd recovery and the
identity E=Az^2+r. Method B trial-factors every successive integer,
maintains independent valuations, computes E mod each forced block
by modular exponentiation, obtains Z=isqrt(2N)//A, extracts the entire
eligible smooth part of the signed remainder and checks v(v+g)=N.
The two implementations agree on N,A,Z, both remainders and final
stage/candidate at every index and parity, for H=1 and H=2^floor(n/5).
They share standard Python arithmetic and the specified cap formula;
they are not independent reviewers. All 19988 cases (4<=n<=5000,
two parities, two budgets) were compared. No assertions are disabled
by -O; explicit require calls raise on disagreement.

| Selected parity / budget | Size rejection | Remainder disagreement | Other rejection | Uncovered |
| --- | ---: | ---: | ---: | ---: |
| odd / unit | 427 | 4551 | 14 | 5 |
| odd / wide | 427 | 4551 | 14 | 5 |
| even / unit | 1 | 4979 | 11 | 6 |
| even / wide | 1 | 4890 | 91 | 15 |

All non-size-rejected, dual-covered cases have unequal signed
remainders. The largest uncovered index is 53. Every capped split
with gap at most the wide bound is excluded on 54..5000.
Exhaustive enumeration of eligible whole-block products independently
checks all 200 index/parity/budget cases through 53 (using the
independently accumulated block exponents and the product eligibility
test). It finds only the known n=4,5,7 pairs in the allowed orientations:
odd and even at 4 and 5; odd at 7. The even factor at 7 exceeds its cap.
Thus on 8..5000 no eligible split has gap <=2^floor(n/5). This is a
finite result about *all eligible splits*, not a new unrestricted
Brocard search. It says nothing about either factor exceeding its cap.

Twelve exact matched-block tests cover the three pairs of known
Brown indices in all four orientations. Six generic integer controls
(without a factorial premise) check the reconstruction algebra.
Notably:

* A=143=11*13, E=155, H=1, Z=1: adequate moduli 11 and 13 give
  r=+1 and -1. Equal absolute folded residues would miss the
  contradiction. Signed comparison rejects.
* A=143, E=287, H=1: both residues are +1, the cofactor is 1,
  and the budget passes, yet the identity fails. Agreement alone
  does not produce a solution.
* A=143, E=1284 or 1290, H=1: exact accepted pairs, z=3 and
  respective gaps -1 and +1. A=143,E=574 gives z=2 and the
  prescribed even selected side is lost; it must be rejected.
* A=121*169, E=9A+21, H=7: both residues give r=21;
  gcd recovery gives z=3,g=7, an actual coprime split.
  The general method is not limited to the unit gap.

The exact scalar certificate uses the positive atanh logarithm series
after binary reduction: for 1<=t<=2, q=(t-1)/(t+1),
log t=2 sum_{j>=0} q^(2j+1)/(2j+1). After 24 terms the tail is
at most 2 q^49/[49(1-q^2)]. Rational arithmetic verifies the
domains and strict margins in UGC2 and the explicit UGC3 theorem.

Canonical profile digest (ASCII repr of each tuple in n/parity/budget
order, newline-separated):
aa014e46a593b2bceccd8ec28d21ff8280ec7bbf69e6faf73aee23e55d8146ac.
Executed source SHA-256:
8371327c402aabc709ad4f85bf2c8a87480618784882503cb79988e11dfffb12.
Executed report SHA-256:
758ecc824ae1f387e3d72bfd32142dc11fb137ee4cf1b2b84c53b24ef22a92df.
The GitHub blob IDs of these exact locally tested bytes are
70dfb7d6724a6dd171646a68c9c174f0af8360ee and
4667bb30cd426fcab405539dd90f9e870df9e885 respectively.

## Sources, review, and remaining problem

H5.8 (derived on this branch previously) is used as the explicit
weighted-prime bound for UGC2 and explicit UGC3; its underlying
certificate was not rerun here. H5.12 supplies context and the limiting
capacity constants. B8.28–31 concerns the doubled special case
N=t^2(t^2-1); UGC1 handles general signed gaps and gcd recovery.
The concurrent C6.1–3 argument was read at
032e399e208e48affb2fa2dcf7a24856374ce21d, specifically
branches/C-brown-index-count.md and docs/research/brown-packing-r4-handoff.md.
The aligned-prefix deduction and switched-mass estimate are the
present work; no duplication of the unrestricted C6 proof is claimed.

Primary sources reopened:
* Rosser–Schoenfeld, Approximate formulas for some functions of prime
  numbers, Illinois J. Math. 6 (1962), 64–94,
  https://doi.org/10.1215/ijm/1255631807. Theorem 9 (3.32) and
  Theorem 10 p.71 were read on the rendered primary page; Theorem 6
  on p.70 was also inspected. Scan:
  https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8.
  Only Theorems 9,10 supply the new explicit band estimate.
* C. Axler, Effective estimates for some functions defined over primes,
  Integers 24 (2024), A34, p.5 equations (18),(19), rendered page read:
  https://math.colgate.edu/~integers/y34/y34.pdf#page=5.
  The asymptotic for S(x) follows by adding the convergent correction
  sum log p/[p(p-1)] to the displayed weighted-prime asymptotic.
  Its stronger finite Theorem 6 is not used.
* Naciri, Integers 25 (2025), A71, DOI 10.5281/zenodo.16881781,
  abstract/publisher-indexed introduction located for context on
  restricted prime exponents; no theorem of that article is needed.
  No priority conclusion from this targeted search.
The BKLW arXiv v2 PDF was inaccessible on this continuation; the
previous H5.8 source verification is inherited rather than represented
as a fresh full verification. No published theorem proves UGC1–4.

Hostile self-audit checked parity (z must be odd), strict modulus
dominance, the factor of two in the height budget, the nonzero signed
difference, exact factorial integral endpoints, band endpoints,
constant dependencies, and the distinctions between a covered
rejection and an uncovered index. The scalar certificate and the two
finite arithmetic methods were executed. An independent proof reviewer
was not available; this is a same-agent audit. The auxiliary
lean/SharpCapacityUnitGapDraft.lean is unbuilt and not imported.
The full project checker, historical suite, and axiom audit were not run.

Live refs were refreshed before publication; main remained at
1b9187c444631a7887f18b80a284ffe490832830. Other branches include
Brown counting C6 and the signed-witness, Frey, Padé and smooth-support
work. No new claim IDs are asserted, so no collision or generated
index update is required. Registration should occur after a separate
review, using the repository claims tooling and a fresh live-ID check.

**Most important next question:** prove an unconditional pointwise
obstruction for the actual signed remainder E mod 3^e_3, E mod 5^e_5
(or a different forced modulus) at every sufficiently large capped
index. Their agreement is necessary but has no proved distribution
law here. Even success would still leave solutions in which both
neighbors have large odd-prime exponents (e.g. small odd primes on both
sides). The restricted logarithmic count permits an infinite sparse
set; the general Brocard–Ramanujan problem remains open.
