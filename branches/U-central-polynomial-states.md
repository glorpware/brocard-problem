# U2 — Central polynomial jets, harmonic moments and unary prime witnesses

Research continuation of U1, 2026-12-10; base 80dd8a63a0a7cdad8afd57bf97c27a306c7bfce4.
The arguments below are written proofs, not independently refereed in this session;
they are recorded as heuristic pending the project's referee gate. Finite comparisons
are separately recorded. No global Brocard classification or improved global cutoff
is asserted. Ordinary integer abc is used only in U2.6. Dirichlet GRH is explicitly
assumed only in U2.12, independently of the announcement hypotheses. See
[U1](U-external-prime-depth.md) and [B7](B-modular.md#b7-primes-near-2n).

## U2.1 — A central polynomial retaining both factorials at all depths

For an odd prime p put h=(p-1)/2, B=h!, and let 0<=r<=h, a=h-r, b=h+r.
Write

$$
P_r(X)=\prod_{j=1}^r(X+2j-1),\quad L_r=P_r(0)=(2r-1)!!,\quad
S_{r,s}=\sum_{j=1}^r(2j-1)^{-s}\pmod p.
$$

Empty products equal one. All factors P_r(±p), L_r and powers of two are units
at p, since 2r-1<p. The exact identities are

$$
P_r(-p)a!=(-2)^r B,\qquad 2^r b!=B P_r(p).
$$

Indeed the products of h-j+1 and h+j, respectively, equal
(-2)^(-r)P_r(-p) and 2^(-r)P_r(p).
Consequently the squarehood of a!+1 at any p-adic precision is equivalent
to squarehood of P_r(-p)[P_r(-p)+(-2)^r B] at the same precision;
for b!+1 use 2^r[B P_r(p)+2^r]. These are unit-square transports, not
cancellation of a possibly nonsquare unit. Their valuations are exactly
those of the bracketed expressions.

The logarithmic derivative P'_r(0)/L_r is S_{r,1}. In general
P_r(X)/L_r is the generating polynomial of the elementary symmetric sums
of reciprocal odd integers. Its coefficients, or reciprocal-power sums
through Newton identities at orders less than p, describe the central
Taylor expansion. This is a finite polynomial identity, not a convergence
or distribution assumption. In particular
P_r(p)P_r(-p)=L_r^2 product(1-p^2/(2j-1)^2), and
4^r b!/a!=(-1)^r P_r(p)P_r(-p).

## U2.2 — Squared endpoint digits, both parities, and an individual test

Put e=(-1)^(h+1) and M=(1-e B^2)/p; Wilson gives M integral.
Use rational congruences with denominators prime to p. Define the two
central constants

$$
C_{e,r}=L_r^2-e4^r,\qquad z=L_r/2^r.
$$

For any r, a!^2 and b!^2 modulo p are e/z^2 and e z^2.
Thus a!^2=1 mod p iff b!^2=1 mod p iff p divides C_(e,r).
Call such a pair *unsigned singular*. The condition is broader than both
factorial successors vanishing; the factorials may have positive signs.
When p|C_(e,r), define c=(e z^2-1)/p mod p (divide the rational number
before reduction). Using P_r(±p)=L_r(1±p S_(r,1)) mod p^2 gives

$$
\frac{a!^2-1}{p}\equiv 2S_{r,1}-M-c,\qquad
\frac{b!^2-1}{p}\equiv 2S_{r,1}-M+c\pmod p. \tag{1}
$$

For example, eB^2=1-pM, e z^2=1+pc and
a!^2=eB^2/(e z^2)(1+2pS) mod p^2; the other endpoint uses the
product rather than quotient. These establish (1) without knowing either
factorial sign. Also H_a=H_b=H_h+2S mod p and
W_p=M+H_h mod p, by pairing the factorial factors in Wilson's identity.
Thus 2S=M is exactly harmonic resonance, even for unsigned singular rows.

Suppose p=3 or 5 mod 8 and n is one endpoint with n!^2=1 mod p.
If n!+1 is an integer square then n!=-1 mod p: the positive sign gives
the nonresidue 2. At the negative sign, n!+1 being a square requires
n!^2=1 mod p^2. Consequently a nonzero digit in (1) excludes the
individual endpoint regardless of sign. More generally the p-adic
integer -2(n!^2-1) must be square at all depths, since at the negative
sign it differs from n!+1 by the unit -2(n!-1)=4 mod p, which is a
square unit by Hensel lifting. If that transported value fails a local
square test the endpoint is excluded for either sign. Passing it does not
prove the negative sign or global squarehood.

If p|C_(e,r), p^2 does not divide C_(e,r), and (2/p)=-1, at least one of
the two endpoints is excluded, even without initial p|a!+1, because
the two digits differ by 2c !=0. This is an unsigned incompatibility
criterion, not an individual identification of the failing endpoint.

For odd a,b one has e=(-1)^r, C_(e,r)=C_r from U1.11. At a singular
negative pair the signed digits are minus one half of (1). Thus both
vanish iff 2S=M and c=0. At even endpoints the Wilson product a!b!=-1
mod p makes the two signs opposite, so unsigned resonance must not be
identified with two Brocard-successor hits.

## U2.3 — A midpoint window barrier for singularity

Let r>=1, a>=1 (p>2r+1). Every prime divisor of a!+1 or b!+1 divides
C_(e,r), by U2.2. No odd prime <=2r-1 divides either central constant,
since it divides L_r but not 4^r. If p=3 mod 4, e=1, so p divides one of
L_r-2^r and L_r+2^r, and p<=L_r+2^r (the difference is nonzero).
If p=1 mod 4, e=-1, so p<=L_r^2+4^r.
Since log L_r=r log r+O(r) by the factorial formula
L_r=(2r)!/(2^r r!), along an unbounded sequence of singular rows these
give radius lower bounds respectively (1-o(1))log p/log log p and
(1/2-o(1))log p/log log p. These bounds need no second solution.

For p in [X,2X], 1<=r<=H, the number of unsigned singular radius-prime
pairs is at most sum over r of
(log |L_r^2-4^r| + log(L_r^2+4^r))/log X
= O(H^2 log(2H)/log X). Both constants are nonzero, including r=1,2.
Each pair accounts for at most two indices. A nonzero quadratic residue
modulo an odd prime cannot be rejected at a higher power of that prime,
so this bounds all possible incremental prime-power gains away from the
midpoint. The midpoint must be treated separately. The bound is on
incidences, not existence of a witness for an arbitrary n.

## U2.4 — The harmonic-moment hierarchy and resultant multiplicity

For 0<=n<p define H_n^(s)=sum_(j<=n) j^(-s) in F_p, and the enriched
state (n!, H_n^(1),...,H_n^(t)), with 1<=t<p. If states at x and x+d<p
coincide then, for Q_d(X)=product_(j=1)^d(X+j), Q_d(x)=1 and the first t
power sums of the d nonzero reciprocals (x+j)^(-1) vanish. The expansion
Q_d(x+T)/Q_d(x)=product(1+T/(x+j)), together with Newton's identities
(dividing only by 1,...,t<p), implies its first min(t,d) nonconstant
coefficients vanish. For t>=d this is impossible because the highest
coefficient is a unit. Otherwise x is a root of Q_d-1 of multiplicity
at least t+1 modulo p.

Set R_d=Res(Q_d-1,Q_d'), nonzero by U1.12. The multiplication map by
Q_d' on the rank-d integer quotient by Q_d-1 has determinant R_d.
Modulo p its nullity is deg gcd(Q_d-1,Q_d'), at least t. Lift row
operations over F_p to integer row subtractions (or use Smith normal
form) to conclude p^t|R_d. For even d, reflection X -> -d-1-X preserves
Q_d; if 2x+d+1 != p the reflected root is distinct and has the same
multiplicity. Thus p^(2t)|R_d in that case. These yield explicit
spacing via |R_d|<=d^d(d^d+1)^(d-1) from U1.12; at fixed t the lower
asymptotic constants on the scale sqrt(log p/log log p) are sqrt(2t)
and 2sqrt(t) respectively. No claim is made that arbitrary solutions
or ordinary harmonic resonance force the additional moments to agree.

## U2.5 — Exact exceptional gap of the unsigned state

Replace n! by n!^2 in the state. Equal states now imply Q_d(x)=±1
and Q_d'(x)=0. The plus sign for Q_d is U1.12. For the minus sign,
Res(Q_d+1,Q_d') is nonzero for every d except d=4.

Proof of nonvanishing: all d-1 critical points of Q_d are real and
one lies strictly in each gap between successive roots -d,...,-1
by Rolle and degree. Its absolute value is maximal in the gap.
The midpoint product in gap j is B_j B_(d-j) with
B_k=product_(i=1)^k(i-1/2); the adjacent ratio is
(j+1/2)/(d-j-1/2). The minimum is attained centrally and is at least
B_2 B_3=45/32>1 for d>=5, increasing with d. Thus neither +1 nor -1 is
a critical value for d>=5. For d=1 there is no critical point;
for d=2 the critical value is -1/4; for d=3 the centered polynomial
is Z^3-Z and its critical values have absolute value 2/(3sqrt(3)).
For d=4 one has the exact identity

$$
Q_4(X)+1=(X^2+5X+5)^2.
$$

In centered coordinate Z=X+5/2 the remaining critical value is 9/16,
so +1 is not critical and -1 has precisely the two double roots.

For every p>5, the two roots of X^2+5X+5 modulo p exist iff (5/p)=1.
They are in 1<=x<=p-5: x=0 and x=-1,-2,-3,-4 are impossible at
p>5. At each root, Q_4(x)=-1 and Q'_4(x)=0, so
(x+4)!=-x! and H_(x+4)^(1)=H_x^(1) mod p. Hence there are exactly
two opposite-sign gap-four unsigned-state collisions at each such
prime, a set of relative density 1/2 among primes by quadratic
reciprocity and the prime number theorem in progressions. They do
not require x!^2=1 or W_p resonance.

The second harmonic moment separates these collisions:
Q''_4(x)=2(2x+5)^2=10 mod p, while
Q''/Q=(sum reciprocals)^2-sum reciprocal squares. Thus
H_(x+4)^(2)-H_x^(2)=10 mod p. This is nonzero at p>5.
Consequently the unsigned state enriched by the second moment has
only finitely many exceptional primes at every fixed gap, including
four. For other gaps its resultant divisibility is as in U2.4, using
the appropriate sign. Adding moments restores the finite-exception
principle; it is an optional stronger state and not a necessary
condition of a single Brocard solution.

Spot checks (not separate registry computations): exact SymPy
resultants for d=1..20 find only d=4 in the minus-sign case; at primes
7<=p<10000 the quadratic roots give 1218 collisions over 609 primes,
and the reciprocal-square increment is 10 in every case.

## U2.6 — Conditional radical and repeated-prime bounds for central constants

Assume ordinary integer abc in the precise project sense: for every
eta>0, a+b=c, pairwise coprime positive integers imply
c<K_eta rad(abc)^(1+eta). This is not a numerical estimate on K_eta.

For either sign put D=|L_r^2 ±4^r|, r>=3. Then L_r>2^r, and the
three positive pairwise coprime terms L_r^2, 4^r, D are an abc triple
(with the largest term at least L_r^2). Their radical is
2 rad(L_r) rad(D). Thus

$$
\frac{D}{\operatorname{rad}(D)}
<4K_\eta^{1/(1+\eta)}\operatorname{rad}(L_r)
 L_r^{2\eta/(1+\eta)}.
$$

Here D<=2L_r^2. All odd primes <=2r-1 divide L_r, and none larger;
log rad(L_r)=O(r) by Chebyshev's bound (or PNT).
With log L_r=r log r+O(r), taking limsup after fixing eta and then
eta->0 gives log(D/rad D)=o(r log r), uniformly in the two signs.
In particular log rad D ~ log D ~ 2r log r. If R_1 is the product
of primes of exponent exactly one in D then
log(D/R_1)<=2 log(D/rad D), since v<=2(v-1) for v>=2.
Thus almost all logarithmic mass of D is carried by primes occurring
exactly once; the largest square divisor has logarithm o(r log r).

For every p^2|D we have p<=D/rad D, hence log p=o(r log r)
uniformly over such p as r grows. Along any sequence of distinct odd
reflected indices with simultaneous p^2 divisibility and p->infinity,
U1.11 gives this condition with D=|C_r|; r must tend to infinity
because fixed constants have finitely many prime divisors. Consequently

$$
\frac{r}{\log p/\log\log p}\longrightarrow+\infty .
$$

Indeed an upper bound r<=A log p/log log p on a subsequence
would force r log r<= (A+o(1))log p, contradicting log p=o(r log r).
This strengthens U1.11's unconditional fixed logarithmic scale
conditional on ordinary abc. It does not imply no repeated prime
factors, a numerical onset, or a contradiction for a single solution.
The announced explicit abc inequality is not used.

## U2.7 — Higher transfer precision

Given one signed endpoint already vanishes mod p^j, the other does iff
4^r b!/a!=(-1)^(a+1)4^r mod p^j by U1.11. For odd endpoints put
C=L_r^2-(-4)^r. At j=3 or 4 the expansion of P_r(p)P_r(-p) yields
the necessary and sufficient central transfer condition

$$
C\equiv p^2 L_r^2\sum_{j=1}^r(2j-1)^{-2}\pmod{p^j}
$$

(where the sum uses modulus p^(j-2), and the index j in the sum is
dummy). Indeed all remaining terms contain p^4. In particular,
if p^2|C then transfer at depth three requires
C/p^2=L_r^2 S_(r,2) mod p. At arbitrary precision use the exact finite
even polynomial product in U2.1. Failure at depth three does not
exclude a square with exact valuation two. The bounded computation
U2.9 tests this additional central condition on all its candidates.

## U2.8 — All-prime radius certificates beyond the previous contiguous range

At even r=28,30,32,34,38 the integer C_r=L_r^2-4^r is squarefree.
Hence no odd prime can divide both odd reflected successors to
precision two, by U1.11. This supplements the contiguous r<=26
result in U1.17 with five isolated radii, corresponding to gaps
56,60,64,68,76; it is not a contiguous extension. The factor lists
were obtained with GNU factor on L_r±2^r. They are checked by exact
products and 204 recursive full-order primality certificates in
[the certificate](../docs/data/u2-radius-cert.json).
For a claimed prime q, the certificate factors q-1 into already
proved primes, and exhibits g with g^(q-1)=1 mod q but
g^((q-1)/ell)!=1 for each prime ell dividing q-1. Thus the unit
group modulo q has an element of order q-1, which proves q prime.
Distinctness of the listed factors proves squarefreeness.
The verifier needs only Python standard library. The generator is
optional and may time out on difficult factors; odd radii 27,29,31,
33,35,37 and even radius 36 were not completely factored in this run.

## U2.9 — Bounded central square-divisor scan

For 1<=r<=256, 2r+1<p<=10^6 and p congruent to 1 mod 4 when r is odd,
3 mod 4 when r is even, compare two exact methods: direct integer
C_r reduction mod p^2 with sieve primes, versus incremental
(L_r/2^r)^2 mod p^2 using an independently generated prime list.
Both find exactly (r,p)=(3,17),(4,11),(52,107).
The respective lower/upper endpoints are (5,11),(1,9),(1,105);
none is even initially singular: both factorial successors are 2 mod p.
All three fail central transfer modulo p^3. This excludes simultaneous
p^2 divisibility in the bounded rectangle only, not at untested
large primes. [Data](../docs/data/u2-radius.json).

## U2.10 — Extended unsigned and signed triangle

Two methods agree on 1,709,600,811 pairs (n,p) for all 17,983 odd primes
p<=200000, 0<=n<p: forward modular factorial table, versus half
factorial and the two central polynomial products. They compare every
unsigned singular radius row, including actual endpoint factorial
residues modulo p^2 and M,2S,c from (1). The latter route obtains
z=(P_r(p)+P_r(-p))/2^(r+1) mod p^2 and 2S from the divided difference,
with no harmonic inverse table. The prime lists come from sieve and
trial division. This extends U1.14's range and records unsigned states.

There are 62,849 unsigned singular radius rows (116,692 individual
indices counting a midpoint once), 40,539 signed successor hits,
seven p^2 hits exactly as in U1.14, and no new odd negative
resonance: only (p,n)=(11,5),(47,23). Among 12 unsigned resonant
radius rows, eight are non-midpoints; six of those have lower
index 0 or 1. The two nontrivial off-midpoint unsigned resonances
are p=61, (a,b)=(16,44), with factorial residues (487,489) mod p^2,
and p=467, (a,b)=(56,410), residues (86396,86394).
Both have even indices and opposite signs. Thus the stronger
conjecture that every nontrivial unsigned resonance is a midpoint
is false, but the odd negative conjecture remains open.
The 40,329 sign-independent depth-two rejection incidences from
U2.2 for n>=4, p=3 or 5 mod 8 include 20,276 where the actual
factorial successor is zero mod p (17,981 off the midpoint).
These are incidences, not distinct indices nor new global exclusions.

[Summary and SHA-256](../docs/data/u2-triangle.json).
Columns of the raw CSV are p,r,x,y,M,2S,c, with x=a! and y=b! residues
mod p^2 and the last three residues mod p. The CSV is generated, and the closeout now retains its lossless packed
archive in Git. Rows are sorted by p,r; see the
[archive manifest](../docs/data/u-final-archives.json).

## U2.11 — Individual fixed-radius density, without the half-factorial sign

For p>2r+1, p=3 mod 4, h odd, h!^2=1 mod p. Put
L=L_r, A=L-2^r, D=L+2^r. The lower endpoint factorial has the
two possible residues ±2^r/L, the upper ±L/2^r. Therefore the
sign-independent individual lower exclusion is precisely

$$
(LA/p)=(LD/p)=-1. \tag{2}
$$

Both candidates are nonresidues; an actual zero residue does not
qualify. Upper exclusion analogously requires
(2^r(2^r+L)/p)=(2^r(2^r-L)/p)=-1.

For every fixed r>=2, (2) holds at exactly one quarter of primes
in the class p=3 mod 4, asymptotically. For r=2, L=3,A=-1,D=7,
and the squareclasses -3,21,-1 are independent. For r>=3,
A>0, and L,A,D are positive odd pairwise coprime integers since
their differences with L or each other are powers of two.
L is nonsquare by Bertrand's postulate (a prime between r and 2r
has exponent one). A is nonsquare: for even r it is 2 mod 3;
for odd r>=3 it is -2^r mod 5, a nonresidue. D may be square
(e.g. r=4), but LA,LD and their product AD modulo squares are
all nonsquare, by the pairwise coprimality and the nonsquareness
of L,A. All three are positive, so -1 is independent of the two
squareclasses LA and LD. Quadratic reciprocity and CRT therefore
give exactly 1/8 of reduced residue classes modulo 8|LAD| for
(-1/p)=-1 and (2), and the PNT in progressions gives the density.
This supplies an elementary proof for these lower radii, in place
of invoking a degree-eight field without checking its degree
as in the heuristic B7.8. The lower r=1 rule is the older
B7.2-type case and has relative density 1/2.

For r>=3 the upper condition is (D/p)=-(2^r/p),
(A/p)=(2^r/p), since (-1/p)=-1. When r is odd, D=2 mod 3,
hence both A and D nonsquares, and the two conditions hold
at relative density 1/4. When r is even, the density is
1/4 if D is nonsquare, zero if D is square. The characters
of A,D and (when needed) 2 are independent, with -1 fixed,
by coprimality and their positive odd squareclasses. The lower
and upper tests cannot both exclude at the same p,r>=3:
the former requires equal characters of A,D and the latter
opposite ones. At r=1 the upper density is 1/4; at r=2
one upper candidate is 1/4, so the upper test never excludes.
Unlike U1.18, (2) is a unary exclusion and does not assume
that the other index is a solution.

## U2.12 — Growing windows: unconditional and Dirichlet-GRH bounds

For X large and 2<=r<=H, let E_r be the indices X<=n<=2X for
which p=2(n+r)+1 is prime and meets (2) and p=3 mod 4.
Then every member of E_r is individually excluded. Put
M_r=8|L_r(L_r-2^r)(L_r+2^r)|. From L_r<=(2r)^r
we have log M_r<=3r log(2r)+O(1).
The exact character-class proportion is 1/8, not a random model.

Unconditionally set H=floor(log log X / log log log X).
For large X the moduli M_r are <=(log X)^4 uniformly. The
Siegel–Walfisz theorem for fixed log-power moduli (see references)
gives |E_r|=(1/4+o(1))X/log X uniformly: the prime interval
[2(X+r)+1,2(2X+r)+1] has length 2X, and summing the exponential
error over at most M_r classes is negligible. The endpoint
condition p>2r+1 is automatic.

For different radii r,s, the overlap requires primes separated by
2|r-s|. Apply the uniform Selberg upper-bound sieve (Lichtman–
Teräväinen, Lemma 2.3, k=2) with variable p<=Y=4X+2H+1 and
shifts 0,2|r-s|. Uniformly the count is at most
(32+o(1)) X S(2|r-s|)/(log X)^2, where
S(2d)=2C_2 product_(ell|d,ell>2)(ell-1)/(ell-2),
C_2=product_(ell>2)(1-1/(ell-1)^2).
For integer t>=1, expand the product as a sum over odd squarefree
divisors e of d with weight product_(ell|e)1/(ell-2). Then
sum_(d<=t) S(2d)<=2t C_2 product_(ell>2)(1+1/(ell(ell-2)))=2t.
Summing partial sums yields
sum_(d=1)^(H-1)(H-d) S(2d)<=H(H-1).
Bonferroni now gives

$$
\left|\bigcup_{r=2}^H E_r\right|
=(1/4+o(1))\frac{HX}{\log X}
$$

since H=o(log X). In particular there are at least
(1/4+o(1)) X log log X/(log X log log log X)
indices in [X,2X] individually certified by these lower-side
reflection tests alone. This strengthens the fixed-width
heuristic in B7.8 to a specified growing window. It is not a
new best density theorem for Brocard nonsolutions in general.

Separately assume Dirichlet GRH, meaning all nontrivial zeros of
all primitive Dirichlet L-functions, including zeta, have real
part 1/2. Montgomery–Vaughan, Multiplicative Number Theory I,
Theorem 13.7 gives the prime character sum
sum_(p<=y) chi(p)=delta_principal li(y)+O(sqrt(y)log(qy))
uniformly in q and chi. Expand the indicator of (2) and
p=3 mod 4 as (1-chi_-1)(1-chi_LA)(1-chi_LD)/8 on primes
not dividing M_r; all seven nonprincipal products are
nonprincipal by the independence proof. The number of primes
dividing M_r is O(log M_r); they cannot affect the main term.
For H<=log X the total error per radius is
O(sqrt(X) log(M_r X)+log M_r)=o(X/log X), uniformly.
This avoids summing over exponentially many progression classes.

In particular, choose H=floor(log X/256). Bonferroni and the same
explicit upper bound on the pair intersections imply

$$
\liminf_{X\to\infty}
\frac{|\bigcup_{r=2}^H E_r|}{X}
\ \ge\ \frac{1}{4\cdot256}-\frac{32}{256^2}
=\frac1{2048}.
$$

Thus under Dirichlet GRH a positive proportion is certified using
a prime just above 2n with p-2n<=2H+1. The constant is conservative;
it is an asymptotic lower bound with no stated numerical onset.
It uses no independence assumption about distinct prime shifts
and does not assert density one or universal exclusion. It is
conditional on standard Dirichlet GRH rather than a new claim
about the announced ERH formulation.

## U2.13 — Finite sign-independent witness comparison

For 4<=n<=100000, 1<=r<=64, p=3 mod 4 and p>2r+1,
n=(p-1)/2±r, two methods compare every individual endpoint:
direct modular factorials with Euler tests on the two signs,
versus incremental normalized odd product and binary Jacobi
reciprocity. Sieve and trial primality agree. There are 1,151,540
endpoint tests and 285,334 successful certificates, covering
95,221 distinct indices. The lower side alone covers 78,742
indices, upper alone 77,311. With radius 1,2,4,8,16,32,64
the union counts are 6765,9023,14887,29907,52046,77781,95221.
The scan only certifies a subset of the already verified range.
It is not a new global search or a lower bound for all larger ranges.
[Data and hash](../docs/data/u2-signblind.json).

## U2.14 — The graph obstruction and its limitation

Let the vertices be positive odd integers. A reflection edge
can exist only for distinct a,b with a+b+1 prime; mark an
edge if one of the established pair tests excludes simultaneous
solutions. A genuine solution set is independent. However even
the maximal prime-sum graph has the independent progression
n=1 mod 3 among the odd integers, since a+b+1 is divisible
by 3 and exceeds 3 for distinct positive odd a,b. Its relative
density among odd integers is 1/3. Hence graph independence
alone cannot even imply zero density. Further, for any finite
set of anchor solutions A, choose distinct odd primes q_a
and solve n=-a-1 mod q_a for each a in A, together with n odd,
by CRT. For sufficiently large n in this progression none of
the sums n+a+1 is prime. Therefore finitely many fixed anchors
cannot eliminate all vertices through reflected-prime edges,
even if every possible edge were used. This is a positive-density
blind progression for the anchor method; it says nothing about
other modular tests.

The correct enriched graph includes unary exclusions from U2.2
and U2.11, rather than treating all incompatibilities as
pair constraints. This is why the individual growing-window
bounds above are stronger than merely counting dense edges.

## Reproduction and limitations

From repository root, with C++17 and Python (SymPy for the
independent bounded-radius prime list):

    g++ -O3 -std=c++17 scripts/modular/u2_triangle.cpp -o /tmp/u2tri
    /tmp/u2tri 200000 > /tmp/u2tri.csv
    g++ -O3 -std=c++17 scripts/modular/u2_signblind.cpp -o /tmp/u2sign
    /tmp/u2sign 100000 64 > /tmp/u2sign.csv
    python scripts/modular/u2_summarize.py /tmp/u2tri.csv /tmp/u2sign.csv
    uv run --frozen --extra research python scripts/modular/u2_radius_scan.py
    python scripts/modular/u2_radius_verify.py docs/data/u2-radius-cert.json

Both C++ programs use unsigned 128-bit multiplication for large
modular products and 64-bit reciprocal reduction for products
known to fit 64 bits. The latter uses floor((2^64-1)/m):
the quotient estimate is at most one too small for 0<=t<2^64,
so one subtraction suffices. The configured limits ensure
factorial times factor fits. The two methods within each
program share integer arithmetic and output; they are not
independent software stacks. The gap-four identity has a small
standalone Lean draft, not built or imported in this run.
The full project build/test and workspace-specific instructions
could not be replayed in the connector-only checkout. No independent
subagent or hostile referee was available in this session, so no
written theorem is promoted to derived/formalized. The computed
records have exact two-method or exact recursive certificate evidence.
No external novelty/priority claim is made.

Sources inspected for the analytic inputs:
- [Lichtman and Teräväinen, On the Hardy–Littlewood–Chowla conjecture on average,
Forum of Mathematics Sigma 10 (2022), e57](https://doi.org/10.1017/fms.2022.54),
Lemma 2.3, p. 7 (uniform sieve upper bound, leading constant 2! 2^2).
- [Julia Brandes, Analytic Number Theory](https://www.math.chalmers.se/~brjulia/ANT/notes.pdf#page=22),
Theorem II.2.5 (Siegel–Walfisz, ineffective log-power modulus estimate).
- H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I:
Classical Theory, Cambridge, 2007, Theorem 13.7, (13.19)–(13.21);
[scan, p. 444 in file](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf#page=444).
- [B7](B-modular.md#b7-primes-near-2n) already records the half-factorial
identity, small shifts and a heuristic fixed-radius density. U2.11
proves an exact class count for the specified lower radii and U2.12
adds growing-window union bounds; those are not claimed as a
wholly new use of the half factorial.
- Ordinary abc: [E1](E-geometry.md) and AGENTS.md.

Priority: independently referee U2.11–U2.12, then investigate whether
correlations of the unary character tests across a logarithmic window
can establish a density-one result. The ordinary Dirichlet-GRH
prime-character bound alone does not control prime pairs with both
character conditions. The central resultant/moment hierarchy may
be used to classify rare unsigned states, but stronger state
constraints cannot be imposed on single Brocard candidates
without an independent deduction.

**Closeout:** [U1–U3 synthesis and verification record](../docs/research/U-closeout.md). The exact retained CSVs are losslessly archived; see the closeout for reconstruction instructions.
