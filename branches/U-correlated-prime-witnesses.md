# U3 — Correlated unary witnesses, Gaussian squareclasses and lifted states

Continuation of [U2](U-central-polynomial-states.md), base
e9003164f21e593549bf5d4af86efc0328b772ee, 2026-12-10.
The theoretical statements are written arguments pending independent
referee review. No global publication priority is claimed.
The finite classification U3.9 has an independent per-index certificate
verifier. The full project build, workspace instructions, and independent
subagent execution were unavailable in this session. No new claim is
promoted to formalized or independently reviewed.

## U3.1 — Unary witnesses at both prime classes

Let p>2r+1 be an odd prime, r>=1, h=(p-1)/2, L=(2r-1)!!, t=2^r,
z=L/t in F_p. By U2.1 and Wilson, with e=(-1)^(h+1) and B=h!,
B^2=e mod p. Take i=1 when p=3 mod 4, and either root of i^2=-1
when p=1 mod 4. In both cases the half factorial B is one of ±i.

The two possible lower factorial residues are ±i/z (the factor
(-1)^r from U2.1 is absorbed into the sign); the upper residues
are ±iz. Consequently the following tests exclude the specified
individual index independently of the actual sign:

$$
\begin{array}{ll}
n=h-r:& \chi_p(L(L+it))=\chi_p(L(L-it))=-1,\\
n=h+r:& \chi_p(t(t+iL))=\chi_p(t(t-iL))=-1.
\end{array}
$$

Here chi_p is the Legendre symbol, zero included. The scale factors
are L^2 and t^2, which are nonzero squares; there is no cancellation
of an unknown squareclass. Changing the choice of i interchanges
the two tested values. A zero is not a rejection. This is exact
for every qualifying prime, irrespective of prime density.

For p=1 mod 4 the following algebraic structure gives exact
fixed-radius density. Work over K=Q(i) and put

$$
\alpha_\pm=1\pm iz,\qquad c=i/z.
$$

In K*/K*^2, the lower two successor classes are c alpha_- and
c alpha_+, because z+i=i(1-iz), z-i=-i(1+iz), and -1=i^2.
The class c is the rational class 2^(r+1)L, since
i=(1+i)^2/2. The norm of alpha_+ is N=1+z^2.

For r>=4, N is not a rational square. At r=4, L^2+4^r=11281
lies strictly between 106^2 and 107^2. At r=5, 4^r<2L+1;
this persists by the recurrence L_(r+1)=(2r+1)L_r. So
L^2<L^2+4^r<(L+1)^2 for all r>=5.
A positive rational is square in Q(i) iff square in Q.
Thus alpha_+,alpha_- are nonsquare in K (by norm) and independent
(their product is N). The class c is nontrivial because L contains
a prime q in (r,2r) to exponent one by Bertrand's postulate.
The norm of c is square, so c cannot equal either alpha class.
Nor can c equal their product N: the odd prime q just identified
divides L and not L^2+4^r. These are three independent K-squareclasses.

The field

$$
F_r=K(\sqrt{\alpha_+},\sqrt{\alpha_-},\sqrt c)
$$

has degree eight over K, sixteen over Q; it is Galois over Q
since conjugation swaps alpha_+,alpha_- and sends c to -c,
which is the same squareclass. For unramified p split in K,
the eight sign triples of (alpha_+,alpha_-,c) are equidistributed
in the fixed-radius limiting Chebotarev sense. Conjugation
interchanges the first two signs and does not change the third;
all events stated here are conjugation invariant.
The upper test requires the first two signs to be (-1,-1),
and the lower test requires them both to equal minus the third.
Thus each endpoint has rejection density 1/4 relative to p=1 mod 4;
both are rejected at the same prime and radius with density 1/8,
and at least one with density 3/8.

Exceptional radii:
* r=1: c=2i is square, N=5/4 is nonsquare, alpha classes
  independent; lower and upper events coincide, density 1/4.
* r=2: alpha_+=(3+i)^2/8, alpha_- its conjugate, so upper
  classes both 2 and lower both 3. These classes independent over K.
  Each side has density 1/2, intersection 1/4, union 3/4.
* r=3: alpha_+=(5+3i)^2/16, hence upper never excludes
  (no prime p>7 makes either value a nonresidue).
  Lower class is 15, with density 1/2 relative to split primes.

Together with U2.11 this proves fixed-radius lower rejection
density exactly 1/4 among *all* primes for every r>=4.
Upper density in the p=3 mod 4 class retains U2.11's exceptions.
The Gaussian norm and small shifts already occur in B7.4-B7.5;
B7.8 heuristically anticipates fixed-radius density. Here the
new contribution is the full three-squareclass rank calculation,
including the joint lower/upper density, and its use in a
finite certificate family. There is no assumption about the
distribution of the actual sign of h!.

## U3.2 — Exact local correlation formula (p=3 mod 4 lower witnesses)

For r>=2 write A_r=L_r(L_r-2^r), B_r=L_r(L_r+2^r).
Let P_r(n)=2(n+r)+1. The witness E_r(n) requires P_r prime,
P_r=3 mod 4, and chi_P(A_r)=chi_P(B_r)=-1.
Two radii r,s can give simultaneous witnesses only if r=s mod 2.

This section counts residue classes, NOT actual prime pairs.
Let d=2(s-r), and M be the product of the odd primes in the
squarefree parts of A_r,B_r,A_s,B_s. For a common residue x=P_r(n)
mod M, impose x,x+d nonzero modulo every q|M. Under the uniform
distribution on these admissible residues define alpha_(r,s)
as the probability that all four signs are negative, using
quadratic reciprocity with p=3 mod 4. In detail the character of
a nonzero odd integer U is represented by
sigma(U) product_(q in sf(|U|)) chi_q(x),
where sigma(U)=(-1)^([U<0]+# {q in sf(|U|):q=3 mod 4}).
For the s forms use x+d. Here sf is the set of odd-exponent primes.
Values at primes dividing the original integers, even if not in
M, are excluded when transferring to primes.

For u,v in {0,1}, define the local average

$$
K_q(u,v;d)=
\frac{\sum_{x\in F_q,\ x(x+d)\ne0}\chi_q(x)^u\chi_q(x+d)^v}
{q-\operatorname{card}\lbrace0,-d\rbrace}.
$$

The exact table is
* q|d: K=1 if u=v, 0 otherwise.
* q not dividing d: K(0,0)=1,
  K(1,0)=-chi_q(-d)/(q-2),
  K(0,1)=-chi_q(d)/(q-2),
  K(1,1)=-1/(q-2).

For the last entry the complete quadratic character sum is -1:
count solutions y^2=x(x+d), equivalently
(2x+d-2y)(2x+d+2y)=d^2, a nonzero product with q-1 pairs.
The other entries follow by deleting the one nonzero forbidden
value from a complete character sum.

Expand the four negative-sign indicators as (1-chi)/2.
For bits eps=(eps1,...,eps4), let u_q be the exponent parity
of q in A_r^eps1 B_r^eps2, v_q that in A_s^eps3 B_s^eps4.
CRT gives the exact rational number

$$
\alpha_{r,s}=\frac1{16}\sum_{\epsilon\in\lbrace0,1\rbrace^4}
(-1)^{|\epsilon|}\prod_{j=1}^4\sigma(U_j)^{\epsilon_j}
\prod_{q|M} K_q(u_q,v_q;d).
$$

This does not require the factors for different radii to be
coprime or to have private primes.

## U3.3 — Uniform local decorrelation, including an abc strengthening

For every r>=3, each nontrivial combination of A_r,B_r in
rational squareclasses has an odd-exponent prime q>r.
For A_r or B_r, take the Bertrand prime dividing L_r exactly
once; it divides neither L_r±2^r. For the product A_r B_r,
the squareclass is (L_r-2^r)(L_r+2^r), whose two positive odd
factors are coprime. The difference factor is nonsquare:
for even r it is 2 mod 3, for odd r it is -2^r mod 5,
a nonresidue (L_r divisible by 5). Every odd prime of these
two factors exceeds 2r-1. Thus their product has an odd-exponent
prime exceeding 2r-1. This also supplies a check of U2.11's
squareclass independence argument.

Take distinct same-parity r,s in [H,2H), H>=3. For any nonzero
Fourier term in U3.2 choose an active radius and its q>radius>=H.
The shift 2(s-r) is not divisible by q. At least one of u_q,v_q
is one, and the absolute value of its local factor is 1/(q-2).
All other local factors have absolute value <=1. Therefore

$$
|\alpha_{r,s}-1/16|\le \frac{15}{16(H-1)} .
$$

This also holds for r>=3 and r<s<=2r with H replaced by r.
It is an unconditional theorem about locally admissible residue
classes. In particular it allows strong correlation at small radii
and does not assume joint prime distributions.

For any Fourier term in which exactly one of the two characters
is selected at some radius r, use *all* primes in (r,2r).
Their log product is r+o(r) by the prime number theorem. The
absolute value of the term is <=exp(-r+o(r)), since
log(q-2)=log q+O(1/q). Thus only terms selecting both characters
at every active radius can evade this exponential bound.

If ordinary integer abc holds in the sense of Brocard.AbcBound,
U2.6 proves that almost all logarithmic mass of
(L_r-2^r)(L_r+2^r) lies in primes of exponent one. Hence its
odd-exponent prime product has logarithm (2+o(1))r log r.
All such primes exceed 2r-1. In the remaining nonzero Fourier
terms use them instead, bounding the local product by
exp(-(2+o(1))r log r). Uniformly for r,s in [H,2H) this yields

$$
\alpha_{r,s}=1/16+O(\exp(-(1-o(1))H)).
$$

Only this strengthening uses abc; no numerical abc constant is
used. Neither estimate implies actual prime-pair independence.

The argument extends to any fixed k distinct same-parity radii
in [H,2H), for which the k prime forms are admissible (do not
cover every residue at any prime). At each q in the union of
squarefree supports, condition on all k shifted values being units.
Use the Fourier expansion of 2k signs. For a nonzero term
choose an active radius's q>H. All k shifts are distinct modulo q,
so the local character product is a nonconstant squarefree
polynomial character; the complete sum has magnitude at most
(k-1)sqrt(q) by Weil's bound. Removing up to k forbidden residues
costs at most k; divide by q-k. The resulting joint local
probability is 4^(-k)+O_k(H^(-1/2)). Under abc, using the same
products of primes, the error is exp(-(1/2-o(1))H) for fixed k.
Inadmissible tuples are not assigned a conditional probability.

## U3.4 — Exact finite local correlation computation

For r,s between 2 and 16 of the same parity, r<s, there are
49 pairs. The script [u3_correlations.py](../scripts/modular/u3_correlations.py)
computes the exact rational CRT probabilities using U3.2,
with SymPy and GNU factor agreeing on complete factor lists.
All factors are in SymPy's deterministic <2^64 primality range.
The local table is additionally checked by direct enumeration
for q<=1000, and the entire CRT formula by direct enumeration
where M<=100000. The decorrelation bound is checked for comparable
radii. These are arithmetic comparisons, not prime-pair counts.

Three probabilities vanish: (2,4),(2,10),(2,16).
The maximum is 39767543/265116321 = 0.15000035776748727 at (2,6),
versus the independent value 1/16=0.0625.
For (8,14) the value is about 0.06249999986810912;
for (9,11) about 0.06249999999947447. These tiny deviations
are computed with exact rationals, not floating-point estimates.
See [complete local table](../docs/data/u3-correlations.json).

## U3.5 — At least one quarter of indices under Dirichlet GRH

Use only the U2.11 p=3 mod 4 lower-side witnesses. Assume ordinary
Dirichlet GRH explicitly; no prime-pair hypothesis or abc is needed.
Set H=floor(X^(1/3)) and take 2<=r<=H, X<=n<2X.
By the fixed-radius character expansion of U2.11 and the uniform
GRH prime-character estimate used in U2.12,

$$
\sum_{X\le n<2X}1_{E_r(n)}=(1/4+o(1))X/\log X
$$

uniformly over this window. Indeed log conductor=O(r log r),
the error O(sqrt(X) log(qX)) is O(X^(5/6)log X)=o(X/log X).
Primes dividing the original coefficients contribute at most
O(r log r/log X) exceptions. Hence if N(n)=sum_r 1_Er(n),

$$
\sum_n N(n)=(1/4+o(1))XH/\log X.
$$

Let T(n) count all primes 2n+1<p<=2n+2H+1 with p=3 mod 4.
It bounds N(n). Koukoulopoulos, Primes in short arithmetic
progressions, Theorem 1.1 with the unconditional zero-density
exponent 12/5+epsilon, implies for fixed modulus 4, interval
length 2H~2X^(1/3) and starting points in [2X,4X], the L1
prime-weight error is O_A(HX/log^A X) for arbitrary fixed A.
The integral transfers to integer start points since h=2H is
integer and the count is constant between consecutive integers;
the O(1) boundary endpoints contribute O(H). Removing weights
log p=(1+O(1/log X))log X then yields

$$
\sum_{X\le n<2X}|T(n)-H/\log X|=o(XH/\log X).
$$

Write E={n:N(n)>0}. Since N=0 off E and N<=T,
sum N <= |E|H/log X+sum |T-H/log X|. It follows that

$$
\liminf_{X\to\infty}|E|/X\ge1/4.
$$

The prior U2.12 bound was 1/2048 in a *logarithmic* radius window.
This much larger density bound uses a wider polynomial window;
it is not a strengthening at the same window size.
It avoids all conjectural prime-pair correlations, by controlling
total available opportunities in L1.

There is also a two-prime-class version under Dedekind GRH for
the fields F_r in U3.1, in addition to Dirichlet GRH. The
discriminant satisfies log |D_F|=O(r log r) uniformly: use the
tower of three quadratic extensions of Q(i) with integral radicands
t(t±iL), 2^(r+1)L, and bound each relative discriminant by (4a)
for its radicand a. The degrees are at most sixteen and logarithms
of absolute norms of these radicands are O(r log r).
Effective Chebotarev (Lagarias–Odlyzko/Serre, see Fiorilli–Jouve
equation (2)) therefore gives uniform O(sqrt(X)(r log r+log X))
errors in the fixed-radius prime-class counts. Ramified primes
near X contribute at most O(r log r/log X). For r>=4 each side's
lower witness density is 1/4 in both prime classes. The sum of
lower witnesses is now (1/2+o(1))XH/log X, and the total prime
opportunity count is concentrated at 2H/log X in L1 by the same
short-interval theorem for modulus 1. Thus the same 1/4 lower
bound holds for the all-prime lower-side test. This variant
explicitly assumes GRH for the stated Dedekind zeta functions,
not merely Dirichlet GRH. Neither result gives density one.

## U3.6 — Explicit additional twisted prime-tuple hypothesis

This is a new optional hypothesis, NOT a known theorem and NOT
a consequence of Dirichlet GRH, abc, the announcement hypotheses,
or the ordinary fixed-shift Hardy–Littlewood conjecture.

Let H=floor(log^2 X), or H=floor(lambda log X) for a fixed lambda>0.
Let r=(r1,...,rk) run over distinct ordered same-parity radii in
[H,2H), with k fixed and the forms P_ri(n)=2(n+ri)+1 admissible.
For eps in {0,1}^(2k), put
w_(r,eps)(n)=product_i chi_(P_ri)(A_ri)^eps_(2i-1)
chi_(P_ri)(B_ri)^eps_(2i) on prime tuples with every P_ri=3 mod 4.
Exclude primes dividing any A_ri B_ri of the tuple so all weights
are units, and let T_r(n) indicate these permitted prime tuples.
Let beta_(r,eps) be the CRT average of w over locally admissible
residues at the odd primes in the squarefree supports, using
quadratic reciprocity, as in U3.2-U3.3. Let S(r) be the ordinary
prime-tuple singular series of the shifts 2ri. Hypothesize for
each fixed k and eps in the indicated ranges that

$$
\sum_{\mathbf r}
\left|\sum_{X\le n<2X}T_{\mathbf r}(n)w_{\mathbf r,\epsilon}(n)
-\frac{X\mathfrak S(\mathbf r)}{(\log X)^k}\beta_{\mathbf r,\epsilon}
\right|=o\left(\frac{XH^k}{(\log X)^k}\right).
$$

For density one below only k=1,2 at H=log^2 X are required.
For Poisson convergence at lambda log X all fixed k are required.
The factor X instead of 2X reflects the restriction of the first
prime to 3 mod 4 (all shifts are multiples of four).
For fixed radii, standard HL in fixed congruence classes predicts
these main terms. The moduli here grow with X and can exceed X:
ordinary fixed-modulus HL does not supply the stated uniform
averaged error. Even eps=0 includes prime-tuple correlations.
This is a focused analytic target, not a result of the present run.

## U3.7 — Conditional density-one and Poisson law

Assume U3.6. Let N_H(n) be the number of lower p=3 mod 4 witnesses
with H<=r<2H. The restriction excluding primes dividing any
coefficient of a tuple loses at most O_k(H log H/log X) possible
n per tuple (take the log product of all coefficients and count
its prime divisors near X). The aggregate is negligible compared
with XH^k/log^k X at either polylogarithmic window. Mixed-parity
tuples cannot occur; inadmissible tuples have no occurrences
once X is large since a covering prime is <=k.

Expand each of the k witness indicators in 2k characters and
apply U3.6. U3.3 replaces the joint local probability uniformly
by 4^(-k)+o(1). The required singular-series average is

$$
\sum_{\mathbf r\ {\rm distinct,\ same\ parity}}\mathfrak S(2\mathbf r)
\sim H^k.
$$

To see the normalization, put ri=2ui+e in either parity class.
At odd primes the singular series for shifts 4ui+2e is that
for ui, by invertibility of 4. At 2 the factor is 2^(k-1).
The average odd-prime part over distinct ui in an interval of
length H/2 tends to 1 by the Gallagher singular-series averaging
argument with the prime 2 removed (its truncated CRT average is
one for every fixed prime, so removing that factor leaves the
same proof). The two parity classes supply
2*2^(k-1)*(H/2)^k=H^k. For k=2 this needs only an elementary
sum: S(2d)=2C_2 sum_(odd squarefree e|d) product_(q|e)(q-2)^(-1).
Since sum_e g(e)/e=1/C_2, summing over even d<=t gives ~t;
weighted summation gives H^2/2 for unordered pairs and H^2 ordered.

We obtain for the falling factorial (N)_k

$$
\frac1X\sum_{X\le n<2X}(N_H(n)) _ k
=(1+o(1))(H/(4\log X))^k.
$$

For H=log^2 X, the first two moments give
Var(N_H)=o((H/log X)^2) and the probability of N_H=0 tends to zero.
Thus, under the explicitly stated twisted pair hypothesis,
a density-one set of individual indices is certified by these
lower-side witnesses alone. For H=lambda log X, convergence of
all fixed factorial moments gives a Poisson(lambda/4) law.
In particular the predicted unexcluded proportion converges
to exp(-lambda/4). These are conditional deductions with no
assumption of independent random factorials; the arithmetic
local decorrelation is unconditional, the prime-tuple input
is not. No universal finite cutoff follows.

## U3.8 — A universal logarithmic-window method is impossible

Even allowing every local obstruction, an algorithm restricted
to primes within |p-(2n+1)|<=2C log n cannot reject every large
index for any fixed C. Westzynthius's theorem gives arbitrarily
large prime gaps relative to the logarithm of their endpoints.
Place 2n+1 at an odd integer within distance two of the gap
midpoint. By the prime number theorem the gap is o(p), so
log n~log p; a sequence of gaps of length >>C log p leaves
no prime in the prescribed window. There are infinitely many
such n. This says only that the method has no available prime;
not that these indices are solutions. The proof uses the
standard prime gap theorem (e.g. Ford–Green–Konyagin–Tao,
Annals of Mathematics 183 (2016), introduction).
A fixed-radius elementary version: let M be the primorial through
4H+3, set 2n+1=M+2H+3; all odd values in [M+3,M+4H+3] are
composite because their positive offsets have a prime divisor
of M. The PNT gives log n~4H as H tends to infinity.
Thus a density-one result, even if proved, must still be
supplemented by a method for sparse exceptions.

## U3.9 — Finite classification through one million by unary witnesses

The complete range 4<=n<=1000000 is covered by the two-sided
U3.1 test, both prime classes, 1<=r<=256 and p>2r+1.
Two C++ engines compare every endpoint decision: Euler's criterion
with normalized odd products z, versus Jacobi reciprocity with
unscaled L and 2^r. Sieve primes and trial primes are compared;
for p<=20000 the actual factorial table is checked against both
sign candidates and their characters. All three known solutions
are checked. C++ compares 76226749 endpoint opportunities,
19080374 exclusion incidences, and leaves exactly 4,5,7.
At 128 radii it excludes 999940 indices, leaving 57.

A separate Python verifier reads one chosen witness for every
nonexceptional index, checks exact coverage and primality by trial
division, constructs L using (2r)!/(2^r r!), independently chooses
a square root of -1 when appropriate, and evaluates both necessary
Legendre characters by built-in modular exponentiation.
It verified all 999994 exclusions. The maximum first radius from
the exhaustive C++ scan is 180, uniquely at n=158315, with p=316991
and lower position. The independent certificate verifier confirms
that witness (not minimality by itself). There L mod p=62649,
2^180 mod p=130236, and both Euler powers are 316990=-1 mod p.
Together with the exact three known squares this proves finite
classification through 10^6 using just these witnesses, no huge
factorial arithmetic. This is not a new world-record search bound.

Reproduce from repository root:

    g++ -O3 -std=c++17 scripts/modular/u3_scan.cpp -o /tmp/u3scan
    /tmp/u3scan 100000 64
    /tmp/u3scan 1000000 256 /tmp/u3-certificates.csv
    python scripts/modular/u3_verify.py /tmp/u3-certificates.csv
    uv run --frozen --extra research python scripts/modular/u3_correlations.py 16

The generated CSV has SHA-256
ca5e9b1e229c3e735961cde1f39db4e39436fb04e7f60fbebad84cc017b4a5c1.
It contains one row for every n from 4 through 1000000 in increasing
order; absent witnesses are represented by 0,0,-. Ties use lower
p=1 mod4, upper p=1 mod4, lower p=3 mod4, upper p=3 mod4.
The raw CSV is generated; the closeout retains the complete lossless packed
certificate in Git (see [archive manifest](../docs/data/u-final-archives.json)).
All counts and the
verification digest are in [u3-million.json](../docs/data/u3-million.json).
The algorithms share the mathematical sign-independent test, not
an assumption about its empirical coverage. The C++ modular
reciprocal multiplication is exact for products below 2^64;
the configured bounds ensure this. The Python verifier does not
use that implementation.

The overlap between prime classes matters: for n<=100000, radius
64, p=3 mod4 alone covers 95221 as in U2.13; p=1 mod4 alone covers
95468, their intersection is 90922 and union 99767.
This independently reproduces U2's p=3 mod4 summary in the
specified range.

## U3.10 — Lifted harmonic states and discriminant divisibility

Return to U2.4. Suppose p is odd prime, 0<=x<x+d<p, j>=1,
1<=t<p, and factorial residues and t reciprocal-power sums
agree modulo p^j at x,x+d. Put f=Q_d-1 with Q_d=product(X+i).
The factorial agreement gives Q_d(x)=1 mod p^j because x! is
a unit. The moment agreement and Newton identities (1,...,t
units) give f(x+T)=0 mod (p^j,T^(t+1)). If t>=d this is
impossible since f is monic of degree d; assume t<d.

The translated multiplication-by-f' map on the free rank-d
integer quotient by f has determinant R_d=Res(f,f').
Modulo p^j its image lies in the ideal (T^t) because the
derivative is divisible by T^t and f by T^(t+1).
Monic reduction does not introduce lower powers. Hence t rows
are divisible by p^j and p^(jt)|R_d.

For even d and distinct reflected roots modulo p, evaluate
the first t Taylor coefficients at x and at -d-1-x over
Z/p^j. The two ideals (X-x)^t and (X+d+1+x)^t are comaximal
because the root difference is a unit. CRT gives a surjective
map from the rank-d quotient onto a free rank-2t module,
annihilating the image of multiplication by f'. Independent
rows modulo p lift to a row-basis change with determinant
prime to p (Gaussian elimination over F_p). At least 2t rows
of the transformed multiplication matrix are divisible by p^j;
hence p^(2jt)|R_d. This gives the U2.4 spacing constants with
t replaced by jt for fixed j,t. For unsigned state, select
the sign f=Q_d±1 at precision p^j using that solutions of
z^2=1 mod p^j are ±1; U2.5's gap-four exception must be kept
when only the first moment is recorded.

A separate mixed-precision improvement needs only f(x)=0 mod
p^2 and f'(x)=0 mod p. After translating, remove the constant
term, divisible by p^2. The discriminant, an integer polynomial
in coefficients, is unchanged mod p^2. The remaining monic
polynomial is T g(T); its discriminant is g(0)^2 Disc(g).
Since g(0)=f'(x) is divisible by p, p^2 divides Disc(f).
This applies to a lifted factorial residue collision modulo p^2
with harmonic equality modulo p even if the harmonic residues
do not agree at precision p^2. It strengthens the necessary
resultant divisibility, not a new condition on a single solution.

## Sources and proof status

- U1.12/U2.4/U2.5: nonzero resultants and spacing; U2.1/U2.11
  central polynomial and lower characters; B7.1-B7.8 related prior work.
- D. Koukoulopoulos, Primes in short arithmetic progressions,
  Int. J. Number Theory 11 (2015), 1499–1521,
  https://dms.umontreal.ca/~koukoulo/documents/publications/shortaps.pdf,
  Theorem 1.1 and the zero-density exponent discussion on p. 2.
- D. Fiorilli and F. Jouve, Distribution of Frobenius elements in
  families of Galois extensions, https://arxiv.org/abs/2001.05428,
  equation (2), effective Chebotarev under Dedekind GRH.
- Lidl–Niederreiter, Finite Fields, Theorem 5.41; see also
  https://doi.org/10.1007/s11139-024-00888-5, Lemma 2.1 (Weil).
- P. X. Gallagher, On the distribution of primes in short intervals
  (1976); see Kuperberg, https://doi.org/10.1093/qmath/haad030
  and https://doi.org/10.1112/plms.70068 for the singular-series
  mean and moment method. U3.7 uses a stronger twisted hypothesis,
  not Gallagher's original hypothesis alone.
- Ford, Green, Konyagin, Tao, Large gaps between consecutive prime
  numbers, https://doi.org/10.4007/annals.2016.183.3.4, introduction,
  Westzynthius's theorem.
- Ordinary abc: only the stronger exponential local decorrelation
  in U3.3 uses it, via U2.6. No numerical onset is stated.

The auxiliary Gaussian transport identities have a standalone
Lean draft, not built or imported. No full repository test, claim
CLI or axiom audit was performed. A separate local C++/Python
calculation and independent per-index verification were executed.
The new theoretical claims remain heuristic until a separate
referee reviews them. U3.6 is explicitly conjectural. The finite
computed claims remain computed. Main is not modified.

Future target: the genuine missing input is the averaged twisted
prime-pair estimate in U3.6. Study its conductor growth and
potential bilinear character-sum methods; do not identify
arithmetic CRT decorrelation with prime-pair independence.
The prime-gap barrier shows even a successful logarithmic
density-one theorem requires another framework for exceptional
indices. The lifted-state resultant framework provides further
local rigidity but is not itself a universal unary witness.

**Closeout:** [U1–U3 synthesis and verification record](../docs/research/U-closeout.md). The full per-index certificate is archived losslessly and reverified with an independent direct-residue Python verifier.
