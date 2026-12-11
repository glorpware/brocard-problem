# Brown packing closeout: terminal barrier and external accepting-only certificates

Date 2026-12-11. Continuation of research/chatgpt-brown-packing-20261210-r3.
Verified starting commit 4e4b8d920ebc69671c33008bf418aad49f874723, tree
cb9c8e2c36d5c01b90acb3b4804070bcd8ec50de. Main was independently observed at
1b9187c444631a7887f18b80a284ffe490832830. No other branch is merged or edited.

**Disposition.** This closes the requested research run, not the conjecture.
The new deductions and the 2026-12-11 continuation are author-checked written
proof candidates awaiting independent hostile review. They are not promoted to
derived/formalized in claims.sql. The existing independently AI-reviewed
C5.40–49 are unchanged. Finite diagnostics were executed in this session and
their exact script/data blob hashes verified. No new finite Brocard search
range, human referee report, publication priority, full project checker,
pinned Lean build, or axiom audit is claimed. This runtime had CPython 3.13.5
and the authenticated GitHub integration but no owner workspace, Lean/Lake,
or independent subagent facility. The new Lean source is explicitly unbuilt.

The principal new result is a purely modular characterization: every nonsquare
factorial successor admits a finite inconsistent collection of quadratic
signature rows from primes that individually accept that successor as a
square. This is a fixed-index existence theorem; it does not bound the
least such witness uniformly at the conjectural Brown cutoff.

## 1. Audit of the existing counting branch and sources

The earlier proof in
[brown-packing-continuation-2026-12-11.md](brown-packing-continuation-2026-12-11.md)
was checked again, without a new independent referee.

- C5.40–49 give the unconditional cubic-logarithmic count and fixed-polynomial
  extension. The continuation's layered vectors use the actual common
  prime-power levels for i<j; the signs agreeing at those levels have product
  dividing a nonzero signed difference. The bound log(j!/i!)+4 log 2 is valid,
  including repeated sign patterns. Freezing the shared 2/3 contribution at
  the shell start does not freeze the off-diagonal error.
- The weighted sliding-group expansion retains the diagonal M Q, and each
  adjacent gap occurs at most once per prefix weight A_r(1-A_r). For the
  positive cosine-difference weights, S=k/8 and
  Q=(k/2)sin^2(pi/(2k))<=pi^2/(8k). Choosing k=ceil(pi^2 M/(4 W')) makes
  the denominator at least W'/2. Summing the two sign classes and adaptive
  integer shells gives
  B(X) <= [pi^2/(12 c^2)] log^3 X + O((1+log X)^(5/2)),
  c=log 2+(log 3)/2. The exact numerical coefficient is
  0.5327927838355025, about 69.16 percent below C5.48's 1.727462255817899.
  The initial rounded 0.53277 in the prior conversation should be replaced
  by this value. The error summation and the last truncated shell were
  checked; neither singleton exclusion nor a smaller exponent follows.
- The Chebotarev-weighted non-split-polynomial argument retains multiplicities,
  uses the positive-density gap between average 1/d_g and 1/d, and discards
  only O_P,s(N) bad-prime valuation mass against an order N log N gain.
  The no-simple-fixed-root case is genuinely finite by terminal exponent one.
  For X^2-1 the splitting group is trivial and the gain vanishes. No
  additional finiteness statement about all non-split polynomials is claimed.
- The growing small-conductor exclusion follows from Thorner–Zaman,
  Math. Z. 306 (2024), article 54, DOI 10.1007/s00209-023-03414-3,
  arXiv:2108.10878v2, Theorem 1.1. The preprint first page was opened and
  visually checked again. With h=x/2 and q<=x^delta, select a reduced class
  on which the target real nonprincipal character and the exceptional
  character (if any) both equal -1. Distinct nonprincipal binary characters
  are independent, and equal ones give the same condition. Thus lambda>=1,
  so sufficiently small effective delta makes the hypothesis and the
  relative error bound valid. No numerical delta/onset is extracted.
  The repository already has overlapping N4.37 and N4.42–43 results,
  using Gallagher-type input. The prior continuation's statement must not
  be treated as a new independent resolution of that direction.
- The exact Pell coefficient gap is valid after excluding divisors up
  through Y; the broader engineered radicands do not have factorial size
  or full support. The sibling exact-dilation branch now has external
  conductor and class-number squareclass fingerprints A6.70–74 (observed
  head 9bb66d2abdf7efccccdabe74ffc4e4f6a35cdc68). We distinguish our
  external residue method below from its computation of the fundamental
  unit's class-number fingerprint. A6.72's separation argument is used
  with attribution, not registered again as an independent theorem.
  The sibling r2 projective-packing continuation at
  fb4cb04c43ca25823d79d5507b01c120f4fb5070 is also distinct; no branch merge
  or duplicate claim IDs are introduced.

Replayed the previous script scripts/analytic/check_gap_weighted_packing.py
from exact Git blob c74b68bc78fe5260026da023a7113f911a076499:
SHA256 fef802519690189c9a6d966f18ac1ef993be1cf55629673482e1e768a9100b2d.
Output reproduced blob 57bcb8a0097bc7e57deacd7004e690f678436710, SHA256
da072bcf37a629ca519cd1d2adc1ce9b761458bb8e37d17b8eaad40519ebf8de,
byte for byte. CPython 3.13.5 exit 0. This replays finite diagnostics,
not an independent mathematical or Lean review.

## 2. Terminal-character barrier, with exact local depth

Put F=n!, T=F/4, e_p=v_p(T), D=sf(T)=sf(F), P_n=product_{p<=n} p.
For n>=8, e_2>=3. A Brown pair is positive a,b with ab=T, b-a=1.
Write a=d_-u^2, b=d_+v^2, d_-d_+=D, d_-,d_+ positive squarefree.
Each complete prime-power block goes wholly to one side.

We restrict to the orientation b odd (2-block in a). Define
O={odd p<=n:e_p odd}, o=|O|, and x_p=1 if p|d_+. Thus d_+=prod_{p in O}p^x_p
and d_-=D/d_+. For odd p and p-coprime integer t, write lambda_p(t)
for the binary Legendre character (0 for +1 and 1 for -1).

Let S be any set of odd tested primes <=n. We impose at each p in S
only the necessary quadratic conditions for a consecutive squareclass
pair with the specified exact depth e_p, allowing independent choice of
the side of each even-exponent block. At p in O, set

  s_p(x)=sum_{q in O,q!=p} lambda_p(q)x_q.

If x_p=0, p divides a and the required unit on the upper side has
d_+ a square modulo p. If x_p=1, p divides b and -d_- must be a square
modulo p. Equivalently

  s_p(x)+lambda_p(-D/p)x_p=0 in F_2.

At p not in O, both signed squarefree parts are p-units. If p is
assigned to a, lambda_p(d_+)=0 is required; if assigned to b,
lambda_p(-d_-)=0 is required. Their sum is lambda_p(-D).
If that is one, precisely one side is admissible and there is no
projected row. If it is zero, both signs coincide and we impose
lambda_p(d_+)=0. Thus at most one homogeneous row per tested prime.
The two dyadic character rows are d_+==1 mod 8, since b is odd and
8|a. Equivalently the sum of the bits at primes 3 mod4 and the sum at
primes 3 or 5 mod8 are zero. This condition is exactly the square-unit
condition at 2; it is not the full congruence on the fixed factorial
prime-power product b. All rows are homogeneous; x=0 always passes.
The earlier signed matrix construction N4.25 is related. The present
assertion is a lower bound for the surviving space under a truncated
system, not a rank upper bound for the full system.

Consequently the nullity t satisfies t>=o-|S|-2. Take S to include all
terminal primes n/2<p<=n and all odd primes p<=alpha n, for any fixed
0<=alpha<gamma=log 2-1/2. Then

  o=(log 2+o(1)) pi(n),   |S|=(1/2+alpha+o(1)) pi(n),
  t >= (gamma-alpha+o(1)) pi(n).

For o, at fixed k the prime band n/(k+1)<p<=n/k eventually has valuation
k; its count divided by pi(n) tends to 1/[k(k+1)]. Sum fixed odd k,
then bound the omitted tail by pi(n/(K+1)) and send K to infinity.
The alternating harmonic sum is log 2. The one prime 2 is irrelevant.

**Large squareclass survivors.** A binary t-dimensional linear space has
an information set of t coordinates: projection onto those coordinates
is a bijection. A uniformly chosen word has independent fair bits on
that set. For every fixed epsilon>0, a 1-o(1) fraction of its words has
at least (1/2-epsilon)t zeros and at least that many ones on the information
set (e.g. by the binomial variance bound). Each of d_-,d_+ then contains
at least k=floor((1/2-epsilon)t) distinct odd prime factors and is at
least (k+1)! by comparison with the first k integers >=2. Since
pi(n)~n/log n and log(k!)~k log k, for any fixed
0<c<(gamma-alpha)/2, at least
2^((gamma-alpha-o(1)) pi(n)) surviving assignments satisfy

  d_->exp(c n),   d_+>exp(c n)

for all sufficiently large n. For alpha=0, gamma=0.193147... and any
c<0.0965735... is admissible. For alpha=1/10 the same conclusion holds
with c<(log 2-0.6)/2. Neither small-conductor exclusion nor the elementary
dyadic condition can remove this entire family.

**Exact local lifting.** These are not merely formal binary words.
At a tested odd p assigned to a, choose u=p^((e_p-v_p(d_-))/2),
and solve v^2=(1+d_-u^2)/d_+ in Z_p. The RHS is a unit with square
residue; Hensel's lemma applies at odd p. The valuation of the lower
factor is exactly e_p, and the upper is a unit. At a p assigned to b,
choose v=p^((e_p-v_p(d_+))/2) and solve u^2=(d_+v^2-1)/d_- by the
analogous argument. The divisibility and nonnegative exponent in each
choice follow from the parity of the assigned block. At 2, the
lower assignment gives 2^e_2|d_-u^2 and the target unit is 1 mod8,
so it has a square root in Z_2. For every finite precision one can
combine these local u and v choices by separate CRT, retaining exact
valuation at all tested primes (use moduli beyond e_p).
This does not solve the integer equation or fix the square multipliers'
factorizations, and says nothing about untested primes.

**Coarse mass balance does not settle even the terminal-only model.**
For alpha=0 all odd even-exponent blocks are free. Let L=log T,
U=sum_{p in O}e_p log p, w=e_2 log2, and Vlog=L-U-w. For any core
the logarithm A0 of the assigned upper odd blocks lies in [0,U].
Add any of the free even-exponent blocks to reach L/2 as nearly as possible:
if the target lies in [A0,A0+Vlog], an ordered prefix of free blocks
crosses it with error at most the largest block weight <=n log2.
If the target lies outside that interval, the nearer endpoint has
error at most |U-L/2|+w. Thus there is a full-block completion obeying
all terminal Legendre and mod-8 conditions and

  |log b-L/2| <= |U-L/2| + w + n log 2.

This finite inequality needs no parity distribution theorem. Using
the repository's reviewed B8.23 (h=2, fixed progression modulus 1,
full power band) gives U=(1/2+o(1))L; w=O(n)=o(L).
So all the terminal cores admit completions with both log a and log b
equal to L/2+o(L), including exponentially many with two large squarefree
parts. This last assertion depends on B8.23; its full analytic proof
was not re-reviewed here. Ma Yicen's arXiv:2609.37460 abstract confirms
the same fixed-band statement, but the full preprint was not retrievable
in this session. No new external peer-review status is claimed.
The completions need not satisfy exact congruences at the terminal primes,
let alone the unit integer gap. Coarse log-balance is not the sharp
capacity test of R4.11, and no claim is made that the full internal
matrix has exponential nullity.

## 3. Direct external signature recovery without Pell or class numbers

Now allow either parity orientation. Let I={p<=n:e_p odd}, r=|I|=omega(D).
For every odd prime q>n, compute f=F mod q and the roots m of
m^2=f+1 mod q. An empty root set is the usual external nonresidue
exclusion. Otherwise set b_m=(1+m)/2 in F_q. Neither b_m nor b_{-m}
is zero because f is a unit. The identity

  b_m b_{-m} = -F/4 = -T (mod q)

gives leg(b_m,q) leg(b_{-m},q)=leg(-D,q).

Call q informative if leg(-D,q)=+1. At such a q the two root choices
have the same quadratic character, including a double root m=0.
Let beta_q=lambda_q(b_m), independent of root choice, and
v_q=(lambda_q(p))_{p in I}. Every actual Brown solution with upper
squarefree class C=d_+ must satisfy the exact affine equation

  v_q . x = beta_q,    C=product_{p in I}p^x_p.                (E)

This obtains the fingerprint directly from n! mod q, without computing
a global square root, fundamental unit, regulator, or class number.
At a noninformative q (leg(-D,q)=-1) the two roots are distinct and their
upper-neighbour characters are opposite. After C is known, exactly one
root has leg(b_m,q)=leg(C,q); hence the *full residue of b* is then fixed.

### 3.1 Existence of a separating basis

The informative coefficient rows span F_2^r, unconditionally.
For any nontrivial positive squarefree W|D, the signed classes -D,W
are independent over Q*/Q*^2 (one negative, the other positive
nontrivial). Thus their quadratic characters on units modulo 4P_n
are independent. Dirichlet's theorem supplies primes q in a reduced
class with leg(-D,q)=+1 and leg(W,q)=-1. They are necessarily >n.
No nonzero vector is annihilated by all informative rows. Choose
r independent rows; if any rejects the square there is a certificate
already, otherwise (E) fixes one candidate C. Given any compatible
internal affine row system, only the complementary rank deficiency
many independent external rows are needed (or an inconsistency rejects).
This is A6.72's separation mechanism applied to actual factorial
residues rather than class-number data.

Linnik's theorem gives an effective absolute exponential bound
q<=C_0(4P_n)^L_0=exp(O(n)) for such a separating basis, without needing
a numerical value of L_0. We use only the classical existence of
absolute effective constants, not any claimed best exponent; e.g.
Xylouris, Acta Arithmetica 150 (2011), 65–91, introduction,
DOI 10.4064/aa150-1-4.

**Conditional sharper bound, Dirichlet GRH only.** By the argument of
the sibling A6.72, the separating basis can be chosen with

  n<q<=(28 log(4P_n)+25)^2=O(n^2).

Indeed take the multiquadratic field E'=Q(sqrt(-D),sqrt W,sqrt(P_n)).
It has degree <=8, every p<=n ramifies (already in Q(sqrt(P_n))),
and each nontrivial quadratic character has conductor <=4P_n.
Hence its absolute discriminant is <=(4P_n)^7 by the
conductor-discriminant formula. A Frobenius element with signs (+,-)
on the first two radicals exists by restriction surjectivity.
Bach–Sorenson, Math. Comput. 65 (1996), 1717–1735,
DOI 10.1090/S0025-5718-96-00763-6, Theorem 5.1, bounds an unramified
degree-one prime with that Artin symbol by
(4 log |Delta_E'|+2.5[E':Q]+5)^2. The primary paper pp. 1720
(equations 2.2–2.3 and zero-free hypothesis) and 1729 (Theorem 5.1)
were opened and visually checked. Its ERH input here is Dirichlet
GRH, by abelian zeta factorization. This bounds the ordinary
separating basis, NOT the first accepting-only contradiction, and
does not assert that GRH is proved.

## 4. A complete accepting-only modular characterization

**Candidate theorem (unconditional).** For fixed n>=4, let A_n be
the primes q>n such that leg(-D,q)=+1 and F+1 is a nonzero square
modulo q. For each q in A_n form row (v_q,beta_q) as in (E).
The following are equivalent:

1. F+1 is a square in Z.
2. All the equations (E) for q in A_n have a common binary solution.

If F+1 is nonsquare, for each v in F_2^r and each beta in F_2
the primes in A_n having that augmented row have natural prime density
2^(-r-3), with n fixed. In particular every nonsolution has an
inconsistent subsystem of at most r+1 accepting-only primes, and
even one accepting prime with v_q=0,beta_q=1 exists. No numerical
or uniform bound for the least such prime follows. The single-row
density can be exponentially small in r.

Proof of necessity: the actual upper squareclass provides x in (E).

For sufficiency and the density claim, assume F+1 is nonsquare and
write F+1=E s^2 with E>1 positive squarefree. Since gcd(F,F+1)=1,
E has no prime divisor <=n. Work in the real quadratic field
K=Q(sqrt E), with b=(1+s sqrt E)/2 and conjugate b'=(1-s sqrt E)/2.
Both are nonzero algebraic integers and b b'=-T<0.
Neither b nor b' is a square in K, because the norm of a square is
a nonnegative rational square, whereas both norms are negative.
Their product is not a square in the real field K either.
Thus their two squareclasses in K*/K*^2 are independent, and

  L=K(sqrt b,sqrt b')

has degree four over K, eight over Q. It is Galois over Q, since
it contains both square roots of both conjugate elements and K
is quadratic. Its subgroup over K consists of the independent
flips of sqrt b and sqrt b'. Let sigma be the simultaneous flip.
Every automorphism of L/Q permutes these two roots up to signs,
so sigma is central. A lift of the nontrivial automorphism of K
conjugates the individual flips into each other. Their commutator
is sigma. Conversely the quotient by <sigma> is abelian (the two
flips become equal and commute with the conjugating lift).
Therefore the commutator subgroup is exactly <sigma>, and the
maximal abelian subfield is K(sqrt(-D)): it has degree four and
is fixed by sigma, since sqrt b sqrt b' has square -T.

For any fixed positive squarefree C|D, the same argument applies
to b/C and b'/C. The simultaneous-flip Frobenius in that degree-eight
field has density 1/8 by Chebotarev. At those primes q, outside the
finitely many ramified or excluded primes, K splits and -D is
a quadratic residue; yet both possible b_m/C are nonsquares.
So every fixed proposed C has infinitely many accepting primes
contradicting (E). This already proves sufficiency and, together
with a separating basis chosen among accepting primes, gives a
certificate of size <=r+1.

Here are the stronger joint densities. In the case C=1 take

  M=Q(sqrt p for p in I, sqrt(-1), sqrt E).

The indicated r+2 rational squareclasses are independent: the p
are distinct, -1 is negative, and E has a prime outside I.
Thus M/Q is multiquadratic of degree 2^(r+2).
Its intersection with L contains K(sqrt(-D)); being abelian over Q,
it lies inside L's maximal abelian subfield, and so is exactly
K(sqrt(-D)). Hence [LM:Q]=2^(r+3).

For a specified vector v, choose the automorphism of M whose p
signs encode v, whose sqrt E sign is +1, and whose sqrt(-1) sign
makes sqrt(-D) fixed. This is a unique automorphism and is trivial
on the intersection. It has exactly two compatible restrictions
to L fixing the intersection, namely identity and sigma. Both
correspond to unique elements of Gal(LM/Q) by the compositum
restriction map (its image is the fiber product, by the degree
formula). They are central because M is abelian and the chosen
elements in L are central. Their Chebotarev singleton conjugacy
classes each have density 1/[LM:Q]. Outside a finite set of primes,
the first lift has beta_q=0 and the second beta_q=1, as follows
from the action on the square roots of b,b'. They both give v_q=v,
leg(-D,q)=+1, and a nonzero square F+1 mod q. Conversely these
specified prime signatures force precisely those restrictions.
This proves the claimed densities. In particular the informative
accepting primes have total density 1/4 at a fixed nonsolution;
conditional on that set all r+1 bits are equidistributed.
This is a fixed-field Chebotarev statement, not an independence
assertion uniformly in n or in short windows of primes.

The r+1 certificate follows also from elimination: choose r
independent accepting coefficient rows (guaranteed by the
density statement), solve for x, and select any further inconsistent
row. XOR a subset of the basis rows with the new row. The
verifier needs only the list Q of at most r+1 distinct primes with

  product_{q in Q} leg(p,q)=+1  for every p|D,
  product_{q in Q} leg((1+m_q)/2,q)=-1,

and with each q>n informative and m_q^2==F+1 mod q. The second
product is independent of root choices. This is a finite
certificate of impossibility even though each tested successor
is a quadratic residue. It can be verified without expanding
n! or finding its integer square root.

**Worked certificate:** at n=10, D=7 and q=37,
10! mod37=25, so F+1==26 has roots 10 and 27.
Their upper residues are 24 and 14, both quadratic nonresidues.
But (7/37)=(-7/37)=+1, so either C=1 or C=7 would require an upper
residue. This is a single zero-row, nonzero-right-hand-side certificate.

**Limits.** Ordinary GRH separating bounds in section 3 do not
control the added contradiction: its field can involve F+1 and
a nonabelian splitting field. We have no uniform polynomial or
explicit unconditional cutoff for accepting-only contradictions.
The fact that such a witness exists at every nonsolution is not a
proof that every sufficiently large n is a nonsolution.
Scanning accepting primes may fail to halt on a true Brown index,
unless one uses the complete reconstruction below.

## 5. Exact one-cofactor reconstruction and a terminating decision procedure

Given C recovered from a full-rank informative system, put

  A=product_{p|D, p not dividing C} p^e_p,
  B=product_{p|C} p^e_p,
  V=product_{e_p even} p^e_p.

The products are pairwise coprime and ABV=T; V is a square.
A Brown pair with that squareclass must have a=A u, b=B v, uv=V,
and gcd(u,v)=1, where u,v are unitary free-block products.
Let M0=AB. The gap b-a=1 implies the canonical cofactor residues

  u == B V (mod A),       u == -A^(-1) (mod B),
  v == B^(-1) (mod A),    v == -A V (mod B).

All inverses are of units; modulus one contributes no constraint.
These are the signed CRT identities of N4.38 in lower/upper
orientation. Its general two-orientation statement concerns only
a congruence. For the actual positive gap a further fact determines
the orientation before CRT:

  A>=B implies u<=v; A<B implies v<=u.

Indeed A>=B gives a/A<b/B. If A<B then B>=A+1 and a>=A, so
A(a+1)<=Ba and b/B<=a/A. Equality can occur, and causes no
problem. Therefore the chosen cofactor is always <=sqrt V.
When M0^2>V its sole possible positive representative is its
canonical residue mod M0, not two possible completions.
Check positivity, r^2<=V, divisibility, gcd(r,V/r)=1, and finally
the actual signed gap. A passing pair has product T and is
exactly a Brown solution; every Brown pair passes. If M0^2<=V,
do not reject merely because modulus dominance has failed.

For an arbitrary n, once C is recovered, extend the modulus by
distinct external primes q>n with leg(-D,q)=-1. If F+1 is a
nonsquare mod q, reject. Otherwise the known C chooses one root
and fixes b mod q, as in section 3. The lower cofactor then has
residue (b-1)A^(-1) mod q, or the upper cofactor b B^(-1).
All new moduli are coprime to M0. Dirichlet's theorem gives
infinitely many such q, so after finitely many extensions
M^2>V. This is an exact terminating decision procedure, even on
a Brown index. It uses no global fundamental unit or global
square-root test. It is not claimed to be faster than integer
square-root computation.

The procedure can even be required to use only accepting primes:
if F+1 is nonsquare, E=sf(F+1)>1 has a prime outside P_n.
Its quadratic character is independent of both -D and any
positive nontrivial W|D. Hence Dirichlet/Chebotarev supplies
informative separating rows with leg(F+1,q)=+1, and also infinitely
many noninformative q with leg(F+1,q)=+1. At a true square the
only excluded primes are the finitely many dividing the root.
Thus both the accepting-only CRT path and the purely linear
contradiction path in section 4 are legitimate.

Using the prior B8.23 parity mass (see section 2), log M0 =
(1/2+o(1))log T and log V=(1/2+o(1))log T, so M0^2>V eventually
independently of C. Combining with the conditional basis
bound of section 3, under Dirichlet GRH for all sufficiently
large n an ordinary separating basis of at most omega(D)
primes <=(28 log(4P_n)+25)^2 followed by a single exact cofactor
check suffices for a decision. No GRH assumption is needed to
verify any actually furnished finite certificate. This does
not provide a uniform exclusion or an upper bound on the
size of a Brown index; it changes the form of a certificate.

## 6. Reproduction and evidence

Run with CPython 3.13.5:

    python3 -I scripts/analytic/check_gap_weighted_packing.py
    python3 -I scripts/analytic/check_terminal_external.py
    python3 scripts/analytic/check_accepting_only_contradictions.py

The third script imports the companion in the same directory,
hence the invocation without isolated mode. All three commands
were executed successfully; the second was re-run after a label
cleanup. The last two script and output blobs match the locally
computed Git object hashes exactly. The Python compiler also
accepted the companion scripts. The finite scope is:

- terminal matrix: 1,986 rank cases n=8..1000 (two prefix choices);
  exhaustive 90,076 assignments at n=8..65, with direct Legendre
  comparison, 302 surviving assignments, 2,120 explicit exact
  prime-power lifts; the prefix is either zero or floor(n/10).
  The table label counts tested primes, not independent matrix rows.
  At n=1000 the terminal-only nullity is 38, and adding primes
  <=100 leaves 19.
- one-cofactor: 5,000 actual adjacent integer pairs, of which
  4,972 satisfy the modulus threshold and are recovered, 28
  need supplementation; 2,028 exhaustive small fixed-core cases
  compare CRT with all unitary free-block subsets.
- external recovery: 297 factorial indices n=4..300, both
  ordinary and accepting-only mode, agree with integer-square
  truth checks. Ordinary mode rejects 291 at the basis and 3
  during supplementation; accepting-only mode rejects all 294
  by the final cofactor reconstruction. Both recover 4,5,7.
  6,768 basis rows in each mode, 226 accepting supplements;
  maxima of the inspected/selected basis or supplemental primes
  1009 and 1697 respectively. The ordinary code selects the basis
  independently of local squareness; the accepting-only code
  deliberately skips rejecting primes.
- purely external contradiction: all 294 nonsolutions in
  4..300 yield a directly verified XOR certificate with
  individually accepting primes; 4,5,7 remain consistent at
  every informative accepting prime through 20000 and have
  full rank. Total accepted rows at rejection 7137. Largest
  rejecting prime 1733; largest certificate length 29, and
  two one-prime certificates. The modular decision path uses
  n! mod q only and the independent final comparison uses isqrt.
  No sample statistic extrapolates to a uniform prime cutoff.

Finite results and script hashes:

| File | Git blob | SHA256 |
| --- | --- | --- |
| scripts/analytic/check_terminal_external.py | aacb5960049386b12511a2e0be64f27c895d2574 | 003c0ff501c1be237ee72937d8f7c0af164b01edce27c60f847413ae293082c4 |
| docs/data/terminal_external_results.json | 90659f5c0a85fba3d3bc02d95b52e52992efa3f1 | bbdd069face97adb3e0e6022158c36ba0536f02fca25778443618bdbd6215d1e |
| scripts/analytic/check_accepting_only_contradictions.py | adb7725ed95e5b91ce3510504a5495b841893b36 | fd01282d802699067e6934b9b174dcb823c9547c1b202ce3a105559b15814d0d |
| docs/data/accepting_only_results.json | 7c1062dd7217000cdfe08df71c8d0de0036ece73 | f11e9e1e2c6c86030ef61b81d438d3c09837e401e076439d3d7943c41dc5fbd9 |

These are author-run finite diagnostics with independent arithmetic
comparison methods, not separate researchers' reviews. They are all
inside previously classified ranges. The auxiliary
lean/TerminalExternalDraft.lean states elementary orientation
and reflection lemmas only; it is not built or imported.
The project-wide claim register and generated INDEX and Lean imports
are left unchanged, so previously reviewed claims retain their
evidence levels and no unchecked candidate is presented as registered
derived/formalized. The compact C5 and PACK notes point here.

## 7. Final handoff

The strongest unconditional counting proof candidate in this branch
is the sine-weighted cubic-logarithmic estimate of section 1. The
non-split polynomial argument remains logarithmic (with a
no-simple-fixed-root finiteness subcase). Neither gives Brown
finiteness. Terminal small-conductor exclusions are real but cannot
settle the truncated system, as the new large-core theorem proves.
The external accepting-only theorem supplies a new exact modular
characterization, a different kind of exclusion certificate, and a
complete reconstruction rather than a probabilistic independence
assumption. The critical missing result is a uniform theorem ensuring
that every n in the residual range yields a certificate, with its
actual factorial support and size exploited. Fixed-index Chebotarev
cannot establish that, since a true Brown index has a consistent
system. A next research phase should investigate uniform inconsistency
of the factorial-dependent external right-hand sides or effective
constraints on the exact cofactor residue, not repeat terminal-only
rank or internal Pell plateau tests. This branch is finalized for
handoff without a claim to have resolved Brocard–Ramanujan.
