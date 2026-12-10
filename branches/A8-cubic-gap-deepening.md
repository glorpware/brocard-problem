# A8 continuation: uniform depth, Wilson rank and a sharper cubic tail

Date: 2026-12-10. Continuation of research/a8-cubic-forced-residue-gap from
482f3ae0bbef7adb796b469e0fcb3bd0962088f5. Initial main base:
fbbc55d9492c906d889f8704c818c675826cd9e4. No change to main intended.

Notation: n>=4, N=n!/4, f(t)=t^6-t^3, t signed (|t|>=2), and
D the full forced divisor in A8.57. Write L=log n when needed.
All logarithms are natural. No abc, GRH, or announced hypothesis is used.
A fresh AI referee checked A8.71, .72, .74 and .76. A second independent referee checked the full analytic proof of .76. The finite computations .73, .75, .77 have separate
two-method evidence. No claim is made of priority.

### A8.71 Uniform exact-decision depth from exact quotient bands

**Plain statement:** For a factorial cubic test, the necessary size comparison becomes decisive after a number of lifting steps of order log n divided by log log n. The chapter gives separate explicit depths for log n at least 18 and 32.

**Proof idea:** Partition primes into intervals on which their factorial exponent is constant. Keep the two admissible exponent classes and apply Bennett et al.’s explicit progression bounds at the endpoints. Their contribution makes the forced product large enough for the finite converse in A8.57.

If L>=18,

    log D > (n/3) log(L/2).

If L>=32, the stronger bound is

    log D > (n/3) log(16L).

Consequently, a sufficient exact-decision depth in A8.57 is respectively

    k=ceil(3L/log(L/2)),  k=ceil(3L/log(16L)).

Any proven nonsolution of the cubic equation (for example one with a
Wilson obstruction) must violate the necessary size inequality by the
indicated depth. This improves the old sufficient depth ceil(5L) to
O(L/log L). This is not a bound for the first rejection or a shallow-digit
repulsion theorem. At n=10^8 the displayed depth is 25 instead of 93;
at n=10^15 it is 17 instead of 173 (decimal evaluations illustrative).

Proof. Bennett, Martin, O'Bryant and Rechnitzer, Explicit bounds for primes
in arithmetic progressions, Illinois J. Math. 62 (2018), pp. 431, 433–434,
Theorem 1.2, equation (1.14) and Corollary 1.7 give, for
theta(x;3,2)=sum_{p<=x,p=2 mod 3} log p,

    |theta(x;3,2)-x/2| < c x/log x,

with c=0.024 for x>=10^6 and c=0.0004015 for x>=7,932,309,757.
[Published paper](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf).
The two statements, rendered pp. 433–434, and Appendix A.8 p. 525
were inspected. The q=3 specific bound is also stated as equation (1.14)
on p. 431.

Take a positive integer M with n/(3M+1)>sqrt(n) and above the threshold
of the prime estimate. In bands (n/(j+1),n/j], j=1,...,3M,
the factorial exponent of every prime is exactly j. Restrict to j=1,2
mod 3 and p=2 mod 3. Their full powers belong to D. The two endpoint
errors of each weighted band, after multiplication by j and division
by n, are at most 2c/log(n/(3M+1)). When 3M+1<sqrt(n), this is <4c/L.
The main contribution of that band is 1/(2(j+1)). Hence

    log D/n > (1/2) sum_{r=0}^{M-1} [1/(3r+2)+1/(3r+3)] - 8c M/L
            >= (1/3) H_M - 8c M/L
            >= (1/3) log(M+1) - 8c M/L.

For L>=18 choose M=floor(L). At L=18, exp(18)> (27/10)^18 >
55*10^6 and exp(9)> (27/10)^9>55; both ratios
exp(L)/(3L+1), exp(L/2)/(3L+1) are increasing thereafter.
Thus the prime threshold and exact-valuation condition hold. The
inequality e>27/10 follows from its positive Taylor series. The error
8c M/L <= 0.192 < (log 2)/3 since log 2>2/3. Since M+1>L,
this yields the first bound.

For L>=32 choose M=floor(32L). At L=32 use log 2<7/10 to get
exp(32)>2^45>8*10^9*3073 and exp(16)>2^22>3073.
Both ratios to 96L+1 are increasing for L>=32.
The error 8c M/L <=256*0.0004015=0.102784 < (log 2)/3.
Since M+1>32L, the second bound follows.
The displayed rational endpoint comparisons were checked in Python.

Finally log N < nL. Each indicated k has
k log D > k n log(L/2)/3 >= nL (or replace L/2 by 16L).
Thus D^k>N. Use the already reviewed A8.57 finite converse and keep
its N>=3, D>1 hypotheses. This conclusion requires no distribution
assumption about the digits of the forced root.

### A8.72 Every fixed Wilson offset has an exact Kummer-rank test

**Plain statement:** At a fixed offset from a prime, the cubic obstruction has one of three stated prime densities. An integer trace equation decides the exceptional cases.

**Proof idea:** Wilson’s theorem gives a signed factorial residue. Taking cube roots of the two quadratic roots reduces the density to a rank computation in a number field. The integer trace test detects rank loss, and Chebotarev counts the obstructing primes.

Fix an integer d>=1 and consider n=p-d for primes p>d, with n>=4.
Let c_d=(-1)^d/(d-1)!. Outside the finitely many bad reduction primes,
the natural density among primes of cubic failure is

    d=1: 1/3;
    d=3: 2/3;
    d=2 or d>=4: 11/18, except 2/3 if the integer equation
                  w^3-3w=-4(-1)^d(d-1)!-2 has a solution.

This is a fixed-offset prime-density statement, not an all-index
coverage theorem. It includes a potentially infinite supply of
indices from the offset-one family without asserting infinitely
many prime values of 3q^2+1. In fact infinitely many offset-one
witness primes follow from the positive density.

Proof. Wilson gives n! = c_d mod p. Put y=t^3. The quadratic is

    y^2-y-c_d/4=0,

with roots a=(1+s)/2, b=(1-s)/2, s^2=1+c_d. A cubic solution requires
one root to be a cube in F_p. If d=1, both roots coincide at 1/2.
The splitting field of X^3-2 is Q(cuberoot(2),zeta_3), of degree 6
(Eisenstein at 2; the real degree-3 field does not contain zeta_3).
For p=2 mod 3 the cube map is bijective. For p=1 mod 3, 2 is a
noncube precisely at the two nonidentity elements of the order-three
subgroup. These are conjugacy invariant and Chebotarev gives 2/6.

For d>=2 put A=(d-1)! and sigma=(-1)^d. The discriminant
Delta=1+sigma/A is positive and nonsquare in Q. Indeed A and A+sigma
are coprime positive consecutive integers; if their product were a
square they would both be squares, impossible for positive consecutive
squares. The case A=1 gives 2. Write E=Q(s), K=E(zeta_3), a real
quadratic and a biquadratic field respectively. Then a,b are nonzero,
conjugate over Q, a+b=1, ab=-sigma/(4A).
The Kummer extension F=K(cuberoot(a),cuberoot(b)) is Galois over Q,
since the conjugates of the generators and zeta_3 all lie in F.
Its group over K is the character group of the span of [a],[b] in
K^*/K^{*3}, by Kummer theory.

For d=2 and d>=4 the class [ab] is nonzero. A rational number whose
cube root lies in K must be a rational cube: the norm to Q makes its
fourth power a rational cube. For d=2 use v_2(-1/4)=-2. For d>=4
there is an odd prime ell with (d-1)/2<ell<=d-1 by Bertrand's
postulate (d=4: use 3). The valuation of ab at ell is -1.
Thus neither [a] nor [b] is zero, by conjugation. Rank one occurs
exactly when [a]=[b], because [a]=-[b] would make [ab]=0.

Here is an exact characterization of that remaining possibility.
Set R=a/b. It has norm 1 and trace

    R+R^-1 = (a+b)^2/(ab)-2 = -4 sigma A-2 = T.

It is an algebraic integer because it satisfies X^2-TX+1.
If R is a cube in K, it is a cube in E: if z^3=R, then
Norm_{K/E}(z)^3=R^2, so (R/Norm(z))^3=R.
For a cube root z in E, z is an algebraic integer, its norm is 1,
and w=Tr_{E/Q}(z) is an integer. It follows that

    w^3-3w= z^3+z^-3 = T.

Conversely, an integer w with this trace has |w|>=3 since |T|>=6
and w^3-3w at w=0,+/-1,+/-2 has absolute value <=2.
Take z a root of X^2-wX+1. Its cube has norm 1 and trace T,
hence z^3=R or R^-1. Since R is not rational (a+b=1 and
s irrational), Q(z) contains E and has degree two. Taking z or
its inverse provides a cube root of R in E. This establishes
the exact rank-one criterion. Equivalently,

    (w-1)^2(w+2)=-4 sigma (d-1)!.

This last factorial equation is a useful independent remaining problem;
the proof does not assume it has no solutions.

At d=3, ab=1/8 is a rational cube. Neither class is zero: at p=7,
which splits in K=Q(sqrt(2),zeta_3), the two roots reduce to 3 and 5,
neither a cube in F_7. A cube in K with unit reduction at that prime
would reduce to a cube. Thus rank one with opposite classes.

For all d>=2, nonsquare discriminant gives failure at a set of primes
of density 1/2. If the discriminant splits and p=2 mod 3, both roots
have cube roots, a set of density 1/4. The remaining primes split
completely in K. For these the Frobenius in Gal(F/K) gives the two
cubic characters; a nonzero character means the corresponding root
has no cube root. In rank two, exactly 4 of the 9 pairs of characters
are both nonzero. In rank one with either equal or opposite nonzero
classes, exactly 2 of 3 are both nonzero. The subsets are stable under
conjugation in Gal(F/Q) because conjugation permutes a,b and can invert
the cube roots of unity. By natural-density Chebotarev the additional
densities are 1/9 and 1/6 respectively. Bad primes are finite for each
fixed d and do not affect the densities.

Inputs: Milne, Fields and Galois Theory v5.10 (2022), Theorem 5.30,
[notes](https://www.jmilne.org/math/CourseNotes/FT.pdf), p. 75;
Sutherland, MIT 18.785 (2021), Lecture 28, Theorem 28.9 and Remark 28.12,
[notes](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf),
pp. 6,8. The relevant rendered pages were inspected. These are the
same general Kummer/Chebotarev inputs used in A8.60.
No conjectural density or prime-tuple independence is needed.

## A8.73 Exact finite trace test

For every d=2,...,512, two exact integer algorithms tested
w^3-3w=T with T=-4(-1)^d(d-1)!-2. Both found zero hits.

Method A incrementally forms the factorial, brackets the absolute
target by consecutive cubes, and uses the fact that
(v-1)^3 < v^3-3v < v^3 for v>=2. Thus the only possible absolute
root is ceil(cuberoot(|T|)). Method B recomputes the factorial
and searches the monotone trace polynomial itself by integer binary
search. The two methods agree on 511 targets and on 588 signed
trace/neighbor controls with 3<=|w|<=100.
The exact run was:

    python3 scripts/arithmetic/cubic_wilson_rank.py --limit 512

    offsets 2..512; 511 exact comparisons; integer trace hits []
    row_sha256 c3b99554bf6b29189a33838b9a3f6ba59ce89f73028fee955f82a03f2284bf4d
    588 trace/neighbor controls passed

Elapsed 3.44 s (Python 3.13.5). No coverage beyond d=512 is claimed,
even though the script accepts larger ranges. This verifies the
integer criterion, not the general Kummer argument of .72.

### A8.74 Fixed-window leading term and cubic-only gain

**Plain statement:** For a fixed window length H ≥ 3, the count of distinct indices with a cubic witness has leading coefficient (11H−4+E_H)/18 times X/log X. The coefficient for the additional indices beyond the square witnesses is (2H+5+E_H)/18.

**Proof idea:** Sum the fixed-offset densities from A8.72. For each fixed pair of offsets, the prime-pair upper bound makes the intersections smaller than the main term. Subtract the ordinary square witnesses using their inclusion in the cubic set.

For a fixed integer H>=3 and n in [X,2X), let C_H(X) count distinct
indices with a cubic obstruction at some prime p in (n,n+H], and
S_H(X) count distinct indices with an ordinary quadratic obstruction.
Let E_H be the number of d in [4,H] at which the trace equation
of A8.72 has an integer solution. Then

    C_H(X) ~ ((11H-4+E_H)/18) X/log X,
    C_H(X)-S_H(X) ~ ((2H+5+E_H)/18) X/log X.

In particular for 3<=H<=512, the computed trace checks give E_H=0,
so the coefficients are (11H-4)/18 and (2H+5)/18 respectively,
subject to the written density proof. The first coefficient grows
roughly 11H/18, versus (H-1)/2 for ordinary square witnesses.

Proof. By A8.72 and the prime number theorem the number of
witness incidences for each offset is its density times X/log X
plus o(X/log X). For fixed H, the overlap between any two offsets
is o(X/log X): it would require two primes differing by a fixed
nonzero integer. The elementary fixed-sieve argument of B3.9
bounds its limiting ratio among primes by the product of
1-1/(ell-1) over 2<ell<=z not dividing the difference; send z to
infinity and use divergence of the prime reciprocal sum.
Sum the fixed number of offsets. Ordinary square exclusion is
contained in cubic exclusion, since (2t^3-1)^2=4f(t)+1.
B3.9 gives the ordinary coefficient (H-1)/2. Subtract it.
In particular the additional indices lack an ordinary witness
at every offset of the same window, not merely at the cubic
witness prime. None of these asymptotics is uniform in growing H,
and no claim of positive density among all integers n is made.

## A8.75 Two-method exact frontier beyond 10^15+10000

Plain statement (computed): every integer n in the inclusive interval

    1000000000010001 <= n <= 1000000000040000

has a cubic obstruction at a prime p with 1<=p-n<=842.
Separately, every such n has an ordinary quadratic nonresidue
witness with 1<=p-n<=929. The latter is a separate argument excluding
unrestricted Brown solutions on this interval, not an inference
from the cubic subclass. This joins I5.1 immediately above 10^15;
it does not verify the reported search below 10^15.

Exact Wilson residue for d=p-n: c=(-1)^d/(d-1)! mod p.
The square test is whether 1+c is a square in F_p. The cubic test
asks whether y^2-y-c/4 has a root y which is a cube in F_p.
Method A enumerates the complete prime list by segmented Eratosthenes,
updates Wilson residues backwards by c_(d-1)=-(d-1)c_d, uses
Tonelli-Shanks for the square roots, and the cubic Euler test.
Method B uses strong compositeness witnesses (a failed Miller-Rabin
round proves composite), followed by an exact recursive Lucas
primality proof for every passing candidate. SymPy factorint merely
proposes the factorization of p-1; the program certifies all factors
recursively and verifies the product, the Fermat equality and the
gcd condition for each prime factor. A candidate for which the
certificate search fails raises an error, not a prime assumption.
Thus the prime list is exact without relying on a probable-prime
result. Method B computes complementary factorials independently
and does not construct modular square roots. In the quotient by
g(Y)=Y^2-Y-c/4 it calculates Y^p-Y for ordinary squarehood and,
when p=1 mod 3, Y^((p-1)/3)-1 for cubic solubility.
Each remainder is linear; when nonconstant the common-root test
evaluates g at its sole root with denominators cleared, and when
constant the common-root test is exact. The two polynomials before
reduction have all their roots in F_p (for the second, p=1 mod 3),
so a common root indeed lies in that field. The Wilson residue c
is nonzero since d<p. If p=2 mod 3, the cube map is a bijection.
Both methods return the first offset for each test, or zero if none,
within the specified window, not merely the total count.

Exact commands (Python 3.13.5, SymPy 1.14.0 for Method B only):

    python3 scripts/arithmetic/cubic_frontier.py a --count 30000 --rows /tmp/a.csv > /tmp/a.json
    python3 scripts/arithmetic/cubic_frontier.py b --count 30000 --rows /tmp/b.csv > /tmp/b.json
    cmp /tmp/a.csv /tmp/b.csv
    cmp /tmp/a.json /tmp/b.json
    sha256sum /tmp/a.csv /tmp/a.json

Both completed: elapsed 20.79 and 20.95 s in this runtime.
The complete prime list in [start+1,end+2048] has 905 primes.
Prime-list SHA-256 9db0905eea3f1fe761fdc0769d8c780114d3090a40f2bdd13543fcf0c7dc3c3d.
All 30000 output rows match byte for byte; SHA-256
b7f384a1b549a4887e8f7537897d2bfa3fb5c08d03d9d2b24b86eb140460ae97.
The matching summary is retained in
[JSON](../docs/data/A8-cubic-frontier-30000.json).
Its SHA-256 is 14ac6e578287ce7ced1054db1296ad47be852937f997c0804dc40b3e8098a932.
The full rows regenerate deterministically; they are not duplicated in Git.

| Window | Cubic exclusions | Square exclusions | Additional cubic exclusions |
|---:|---:|---:|---:|
| 32 | 13004 | 10989 | 2015 |
| 64 | 20338 | 18056 | 2282 |
| 128 | 26950 | 25339 | 1611 |
| 256 | 29619 | 29181 | 438 |
| 512 | 29988 | 29962 | 26 |
| 1024 | 30000 | 30000 | 0 |
| 2048 | 30000 | 30000 | 0 |

Maximal first cubic offset 842 occurs only at n=1000000000013675.
Maximal first square offset 929 occurs only at n=1000000000013820.
Earlier 1000- and 10000-index dual runs on the same initial prefix
also agreed. A larger 100000-index attempt did not finish in the
runtime and is not included in the certified coverage. Use the
explicit --count 30000 flag for the retained result.

### A8.76 Analytic cutoff log n >= 5500

**Plain statement:** For every n with natural logarithm at least 5500, neither orientation of n!/4 = u³(u³ ± 1) is possible for u ≥ 2.

**Proof idea:** Bound the logarithmic mass of forced prime powers in two disjoint prime bands. The third-derivative estimates control the error terms in Vaughan’s identity, and Fourier minorants select the admissible factorial valuations. The endpoint margins verified in A8.77 persist for every larger log n. This contradicts the upper bound in A8.30.

A8.77 supplies the exact arithmetic margins used below. Two independent mathematical reviews checked the full argument at integration.

### 1. Bands and phases

Use I_1=(n^(1/2),n^(955/1000)] and
I_2=(n^(428/1000),n^(480/1000)]. In I_r the exact factorial
valuation is e_p=sum_{i=1}^r floor(n/p^i). All these primes exceed 2.
Let W be the sum of e_p log p over these two disjoint bands for
p=2 mod 3 and 3 not dividing e_p. Let F=log N. The selected blocks
divide D, so A8.30 would require 6W<=F+7log 2.
We will prove W>=n(log n/6+1); F<=n log n then contradicts that.

Write L=log n and L0=5500. Set H=2^19, delta=1/1024.
For a band I_r=(n^a,n^b], a nonzero integer frequency vector
(h_1,...,h_r), |h_i|<=H, and k=0,1,2, use the phase

    phi(x)=(n/3) sum_i h_i x^(-i)+kx/3.

Let j be the first nonzero coordinate. On a dyadic block (P,2P]
meeting this band, n^a/2<=P<=n^b and P>=128H, as certified at L0.
Use T=n |h_j| P^(-j), retaining the leading frequency in the scale.

In Type I the outer multiplier a0<=sqrt(P); set M=P/a0, A=T.
In Type II with dyadic scales M,Ls use the longer scale M (swap
the sequences if needed). The product interval (P,2P] requires
MLs=P or P/2: MLs is a power of two, P/4<MLs<2P.
For Vaughan cutoffs U=V=floor(P^(1/4)), both inner variables
exceed U, so Ls>=P^(1/4)/2. For two distinct shorter-variable
integers l1,l2 in (Ls,2Ls], set Delta=|l1-l2| and A=T Delta/Ls.
In both types M>=sqrt(P/2)>=n^(a/2)/2.

Let g be phi(a0*x) or phi(x*l1)-phi(x*l2).
The third derivative of the additive twist vanishes. The leading
reciprocal term's derivative has constant sign. With
v_j=j(j+1)(j+2), its absolute size divided by A M^(-3) is
between v_j/(3*2^(j+3)) and v_j/3 in Type I;
in Type II between j v_j/(3*2^(j+4)) and j v_j/3.
For the latter use the mean-value formula
x^(-j)(l1^(-j)-l2^(-j)) in magnitude equals
j Delta (x*l*)^(-j)/l* with l* between l1,l2. Both product endpoints
are in (P,2P], so x*l* is also there; x lies in (M,2M].
When j=1 and a second frequency occurs, its ratio to the leading
term is at most 4H/P in Type I, and at most 8H/P in Type II:
factor the difference of reciprocal squares as the difference of
reciprocals times (1/l1+1/l2), and use x*l_i>P.
Therefore the derivative keeps its sign and

    lambda_j A M^(-3) <= |g'''| <= Lambda_j A M^(-3),
    (lambda_1,Lambda_1)=(1/32,3), (lambda_2,Lambda_2)=(1/4,16).

For j=1 retain half the leading lower bound and allow 3/2 above;
for j=2 no higher term occurs. These constants depend on leading
index but not on H. This is a key gain over A8.61.

### 2. Third derivative estimate, separate frequency exponents

Arias de Reyna, Explicit van der Corput's d-th derivative estimate,
arXiv:2407.02094v1, Theorem 11 (15)-(16), [text](https://arxiv.org/html/2407.02094v1)
gives the maximum of three terms, all coefficients <11, for a real
interval (X,X+Y] with floor(Y)>3, under the displayed derivative
bounds (conjugate for negative derivative). Multiply by Y, divide
by M and use Y<=M; the remaining powers of Y are nonnegative.
The three normalized bounds are at most

    11 (Lambda_j/lambda_j)^(1/4) M^(-1/4),
    11 ((Lambda_j^2/lambda_j) A M^(-3))^(1/6),
    11 (lambda_j A)^(-1/4).

The product constraints give A M^(-3)<=
2^(j+3) H n^(1-a(j+3/2)), and T>=n^(1-jb).
The following bounds therefore hold for every subinterval of each
inner range, with J1=48,J2=640,J3=27 (all verified by rational
power comparisons in A8.77):

    |sum e(g(x))|/M <= J1 exp(-s1 L)+J2 exp(-s2 L)+J3 exp(-s3 L) B,
    s1=a/8, s2=(a(j+3/2)-1)/6, s3=(1-jb)/4,

where B=1 in Type I and B=(Ls/Delta)^(1/4) in Type II.
Indeed M^(-1/4)<=2^(1/4)n^(-a/8), while A>=T Delta/Ls
in the second type by definition. For floor(Y)<=3 the interval has
at most four integers, bounded after division by M by
8 n^(-a/2), which is already below the first term.
The interval intersections are half-open; empty intervals contribute
zero.

### 3. Vaughan assembly and reciprocal-prime weighting

Use the truncated Vaughan identity as in A8.61:
Lambda_vM=Lambda_{<=V}+mu_{<=U}*log
-mu_{<=U}*1*Lambda_{<=V}+mu_{>U}*1*Lambda_{>V}.
Here convolution is Dirichlet convolution, log the arithmetic log
function, and 1 the constant function. The first term is empty.
Set z=log(2P). For Type I, combine outer factors to a0<=UV<=sqrt P.
The inner log weight costs at most 2z by partial summation; the
coefficient in the other term is bounded by sum_{d|a0} Lambda_vM(d)
=log a0<=z. The outer harmonic sums are <=2z. Thus the combined
Type I bound, divided by P, is at most 6z^2 times the sum of the
three normalized inner bounds with B=1.

For Type II the product of coefficient suprema is at most z, even
after swapping variables. Cauchy in the longer variable, then
expansion in the shorter, costs M for the Cauchy factor. The
dyadic intervals with integer endpoints contain exactly M,Ls
integers, and the diagonal contribution normalized by (MLs*z)^2
is at most 1/Ls. Ordered off-diagonal pairs satisfy

    sum_{l1!=l2} (Ls/|l1-l2|)^(1/4)
      <= 2 Ls^(5/4) sum_{1<=h<=Ls} h^(-1/4)
      <= (8/3)Ls^2.

The last step integrates x^(-1/4) from 0 to Ls.
Hence the squared normalized bound for a block is at most

    1/Ls + J1 exp(-s1 L)+J2 exp(-s2 L)+(8/3)J3 exp(-s3 L).

Take square roots termwise. Since 1/Ls<=3 n^(-a/4), J1<=7^2,
J2<=26^2, and (8/3)J3<=9^2, one obtains the four terms with
coefficients 2,7,26,9. Because MLs<=P the same bound applies
after division by P*z. The number of ordered dyadic product
blocks is at most 2(log_2 P+1)<=3z, since the product can take
only two dyadic values and log 2>2/3. This removes a whole log
factor relative to the crude rectangular count used in A8.61.
Removing proper prime powers costs at most 4 sqrt(P) z^2,
by counting exponents and integer bases; divided by P this
is at most 6z^2 n^(-a/2).

Define E_j(L) as the sum of the following eight terms, each pair
denoting (coefficient, saving exponent) in c exp(-s L):

    (6J1,s1), (6J2,s2), (6J3,s3), (6,a/8),
    (21,s1/2), (78,s2/2), (27,s3/2), (6,a/2).

The prime sum weighted by log p on every subinterval of the dyadic
piece is bounded in absolute value by P z^2 E_j(L). Orthogonality
over the three additive twists k selects p=2 mod 3 without extra
cost. Partial summation with 1/p, using the bound on every
initial subinterval of the piece, costs at most 1/P:
the endpoint weight plus integral weight is 1/(left endpoint).
At most 2+(b-a)L/log 2 <= 2+1.5(b-a)L dyadic pieces meet I_r,
and z<=bL+1. Consequently the modulus of the weighted prime
phase sum over I_r, divided by L, is bounded by

    Q_{a,b,j}(L) = (1.5(b-a)+2/L)(bL+1)^2 E_j(L).

This formula distinguishes leading coordinate j, not just
the dimension r. For each of its terms s L0>=2 as checked
exactly in A8.77. Thus (bL+1)^2 exp(-sL) is decreasing for
L>=L0 (log derivative 2b/(bL+1)-s<2/L-s<=0);
the other factor decreases too. Hence Q(L)<=Q(L0).
No sampled-n interpolation is used.

### 4. Fourier minorant with sharper coefficient and tail bounds

For label k=0,1,2 define the same ramp g_k as A8.50, supported
on its third of the circle, rising over delta, staying at 1,
and descending over delta at the other end. Mean 1/3-delta,
variation 2, derivative variation 4/delta.
Fourier coefficients for h!=0 satisfy
|a_h|<=1/(pi |h|)<=1/(3|h|), and
|a_h|<=1/(pi^2 delta h^2)<=1/(9 delta h^2),
by integration by parts. The Fourier series converges absolutely
and to g_k. Its H-truncation has uniform error at most

    eta=2/(9 delta H).

The sum of coefficient magnitudes including h=0 is at most
1/3+(2/3)(1+log H)<11 (use log 2<7/10).
The product sum over the label tuples with nonzero sum mod 3
has disjoint positive supports and lies below the indicator of
that union, including grid boundaries. In dimension one it
contains two ramps; subtract 2eta after truncation.
In dimension two it contains six products; each differs by at
most 2eta+eta^2, and 6eta<=1, so subtract 13eta.
The resulting real polynomials are pointwise minorants.
Their constant coefficients are at least

    c1=2/3-2delta-2eta, c2=2/3-4delta-13eta.

Both positive, at most 1. The nonconstant coefficient norm
for dimension one is <=22. In dimension two, group by first
nonzero coordinate: j=1 norm <=6*11^2=726; j=2 norm
<=6*(1/3)*11=22. Thus the latter modes have far smaller
weight than the former. No independence of prime residue class
and factorial phase is assumed.

At x_i=n/(3p^i), floor(3{x_i})=floor(n/p^i) mod 3 exactly.
This recovers the desired selection condition at every prime.

### 5. Main term, replacement loss and exact rational margin

Use Bennett et al. Corollary 1.7 (rendered pp.433–434 read)
with q=3 and q=1. At all band endpoints and between them,
x>=10^6 and log x>=aL0. Since 0.024<=aL0/90000, we may use
|theta(x;3,2)-x/2|<epsilon*x with epsilon=1/90000.
Partial summation with endpoint cancellation gives

    sum_{n^a<p<=n^b,p=2 mod 3} log p/p
      >= (1/2-epsilon)(b-a)L - 2epsilon.

The expression is positive for both bands; multiply by the
lower constant coefficients c1,c2. Subtract each group norm
times Q_{a,b,j}(L0). Using e_p>=n/p-1 costs at most
theta(n^bmax)<=2 n^bmax over the disjoint bands, by the q=1
bound, where bmax=955/1000. Hence W/(nL) is bounded below by
the sum of the two constant terms divided by L (with the
endpoint penalty bounded using L0), minus the grouped errors
and 2 exp(-(1-bmax)L0)/L0. The exact certificate verifies
that this lower bound exceeds 1/6+1/L0 by more than 1/10000.
It follows for every L>=5500 that W>n(L/6+1).
Thus 6W>F+6n>F+7log 2, contradicting A8.30 for either sign.

The saving relative to 13500 uses four improvements:
leading-frequency normalization, exact two-value dyadic product
count, separate leading-coordinate errors, and sharper Fourier
coefficient/tail constants. The bands were chosen with an
exploratory floating search; only the final rational certificate
and uniform monotonic bounds enter the claimed cutoff.

The interval between the finite checks and the bound exp(5500) remains open. This bound applies to the two normalized cubic orientations.

## A8.77 Dual exact arithmetic certificate for .76

Run:

    python3 scripts/arithmetic/cubic_tail_5500.py

The certificate checks derivative constants by raising to fourth
or sixth powers, log 2 bounds via the positive atanh series,
band/prime thresholds and s*5500>=2, then evaluates the displayed
normalized error sums using two rigorous exponential upper bounds.
Method A chooses k=floor(x/u) with u=693148/10^6>log 2,
r=x-ku>=0, and uses exp(-x)<=2^(-k)/(sum_{i=0}^8 r^i/i!).
Method B takes m=ceil(x), r=x/m<=1, uses the reciprocal of the
12th-degree Taylor lower sum, rounds upward to a 2^-40 grid,
then raises to m. Both compute with fractions only.

Observed (Python 3.13.5, 1.41 s):

    log2-Taylor floor(1e9*margin)= 116664
    integer-split Taylor floor(1e9*margin)= 116704
    PASS: proposed t>=5500 scalar margin >1/10000 in both methods

The two enclosures need not coincide because both round outwards.
Their strict lower margins agree in sign and exceed the stated
rational margin. These checks cover arithmetic and monotonic
hypotheses, not the external analytic estimates or the complete
written argument. The separate Lean file CubicForcedDepthDraft.lean
contains the separately checked auxiliary scalar and trace identities.

## Verification and limitations

- Read AGENTS.md, project guide and existing A8/B3 notes and registry
  conventions at the immutable parent. The parent workspace rule
  files were unavailable. No claim of reading inaccessible files.
- Direct git transport failed (host could not be resolved); the
  connected GitHub service was used for immutable reads and commit.
  The three script blobs and frontier JSON blob were checked against
  the exact locally executed file hashes. The 30000-row outputs
  were compared in the container; summaries and row digest retained.
- Python byte compilation passed for all three new scripts.
  At the source tip, the full Python suite, Ruff, mypy, project checker and pinned Lean
  build/axiom audit were not run in this continuation. No human or
  fresh independent AI referee was available. All new written
  deductions were classified as heuristic at the source tip. The [integration review](../docs/research/evening-integration-2026-12-10.md) records the later checks and current statuses.
- Registry updates append only records and dependencies; generated
  index is reproduced from the exact base registry and checked
  against its existing bytes before producing the new rendering.
  The local full repository CLI could not be executed; the connector
  reproduces its rendering/append semantics, not a full project gate.
- No enormous factorial or forced root was constructed for the
  frontier interval or analytic tail. The Wilson certificates do not
  require them. The 100000-index attempt timed out; no claim based
  on it. A8.56's 10^8 scan was not rerun.

Next research: independently referee the narrowed derivative
constants, half-open intervals, block count and leading-coordinate
Fourier budgets; formalize the scalar implications; analyze the
trace factorial equation of .72 via odd-valuation mass; extend the
dual frontier with bounded-memory exact sieves. The uniform full
decision depth is not a shallow-size bound and does not resolve
the cubic subclass globally.

Further continuation: [A8.78–A8.86, Kummer rank, trace capacity and correlated Wilson offsets](A8-cubic-rank-and-trace.md).
