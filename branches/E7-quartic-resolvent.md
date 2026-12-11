# E7 final continuation — the quartic field of prescribed factorial j

Date: 2026-12-11. Extends E7.5–E7.10 and E3.1. All mathematical
statements below are unconditional; they remain heuristic in the
repository's evidence vocabulary until an independent hostile referee
has passed them. The finite polynomial controls are computed. No
abc, GRH, announced theorem or numerical Szpiro constant is used.

## E7.11 — An explicit S4 quartic and its exact field discriminant

**Plain statement.** For n>=8 let F=n!, C=F+1=d*r^2 with d positive
squarefree and r positive, theta=cuberoot(F), K=Q(theta), and
M=Q(theta,zeta_3). Define

    g(X)=X^4-6*d*X^2-8*d^2*r*X-3*d^2.

Then g is irreducible over Q, its normal closure P has Galois group
S4, and its quartic field H has cubic resolvent K. With signed
field discriminants, D(H)=d^2*D(K). At every rational p<=n,

    H tensor Q_p = Q_p x (K tensor Q_p)

as Q_p-algebras. H has signature (2,1). Equivalently for n>=8,
Brown squareness is D(H)=D(K). One can specify the same H without
factoring C using G(X)=X^4-6*C*X^2-8*C^2*X-3*C^2, since
G(rX)=r^4*g(X). This characterization does not provide an efficient
independent square test or an exclusion beyond the certified prefix.

**Proof.** By Bertrand's postulate, F is not a cube, and the normal
closure M of the pure cubic K is an S3 field of degree six. Put
eta=d*(1+theta). Its rational norm is d^3*C=(d^2*r)^2. We first prove
that eta is not a square even in M. If d=1, E7.5 excludes a square
in K. Since M=K(sqrt(-3)), a possible square root u+v*sqrt(-3)
with u,v in K would have uv=0, implying either a square in K
or a negative value at the real embedding of K, the latter
impossible for eta>0. If d>1, choose p|d. Then p>n>=8 and
p is prime to the discriminant of X^3-F. The prime is unramified
in its splitting field M (a separable polynomial modulo p has
all its roots in the maximal unramified local extension). The
three conjugates theta_i reduce to distinct roots modulo every
prime over p in M. Exactly one reduces to -1. By transitivity of
Gal(M/Q) on these conjugates, there is a prime at which the
specified theta is not -1. At that prime v_p(eta)=1, so eta
is not a square in M.

Take eta_i=d*(1+theta_i), and roots nu_i=sqrt(eta_i) with
product d^2*r, which is rational and nonzero. Put
P=M(nu_1,nu_2,nu_3). Gal(P/M) embeds in the even sign vectors
V=F_2^2 inside F_2^3, since the product is fixed. It is nonzero
by the preceding nonsquare argument. The Galois action on it is
stable under all coordinate permutations from Gal(M/Q)=S3.
These permutations are transitive on the three nonzero even
vectors, so Gal(P/M)=V. The full group embeds into the even
signed permutation group of order 24, and has order 24 by the
tower law. It is S4 via its faithful action on the four sign
vectors of even parity.

The four sums

    nu_1+nu_2+nu_3, nu_1-nu_2-nu_3,
    -nu_1+nu_2-nu_3, -nu_1-nu_2+nu_3

are distinct: equality of two would give nu_i=+/-nu_j
for distinct i,j, whereas eta_i are distinct. Their monic
polynomial is, by expansion,

    X^4-2*(sum eta_i)*X^2-8*nu_1*nu_2*nu_3*X
       +(sum eta_i)^2-4*sum_{i<j}(eta_i*eta_j).

The elementary symmetric sums are 3d and 3d^2, because
the theta_i have first and second elementary sums zero.
This is exactly g. The full group acts transitively on its four
roots and faithfully, proving irreducibility and normal closure
P. Its action on the three partitions into two pairs is the
coordinate permutation on the theta_i (pair-sum squares are
4*eta_i). Thus the cubic resolvent is K. This is the explicit
norm-square construction of Cohen and Thorne, Proposition 2.3(2),
specialized here; see sources below.

For the exact relative discriminant, let L'=K(sqrt(eta)).
At every p<=n, C is a rational local square: at odd p use Hensel
on X^2-C at 1, at 2 use v_2(F)>=7>2. Thus d=C/r^2 is a
rational local square, and 1+theta is a square in every K_P by
E7.6. All primes over these p split in L'. Also eta>0 at the
unique real place. If p>n and p|d, then p is unramified in K,
and exactly one prime P_0 over p contains 1+theta, of residue
degree one. Its valuation on 1+theta is v_p(C), which is odd.
In eta the valuation there is 1+v_p(C), even; at all other
primes over p the valuation is 1, odd. As p is odd, precisely
those other primes ramify in L'/K, with relative discriminant
exponent one. Their residue degrees sum to two, since p is
unramified and the omitted prime has residue degree one.
If p>n and p does not divide d, the valuations are even
everywhere by E7.6. Therefore

    N_K/Q(D(L'/K))=d^2.

Cohen–Thorne Theorem 2.2 gives the exact signed field discriminant
D(H)=D(K)*N(D(L'/K)), since H corresponds to the norm-square
quadratic extension L'/K. This is a theorem about maximal orders,
not polynomial discriminants. The signature is (2,1): complex
conjugation permutes two theta_i, has order two, and fixes a root
of g (choose nu_1 positive real and nu_2,nu_3 conjugate, with
product positive). The only nontrivial order-two permutation
fixing points in S4 is a transposition; it fixes exactly two.
The local-algebra assertion follows from the sign-vector lemma
proved in E7.13 below, because every prime over p<=n splits
in L'. Finally d=1 iff C is a square.

**Exact order-index consequence.** The characteristic polynomial
of eta is (Y-d)^3-d^3*F, of polynomial discriminant
-27*d^6*F^2. The quartic polynomial discriminant is 2^12 times
this number (Cohen–Thorne Proposition 2.3(2); also directly
checked by a resultant). Let gamma be a root of g. Dividing by
the exact field discriminant from the preceding proof yields

    [O_H:Z[gamma]]=64*d^2*[O_K:Z[theta]].

The huge polynomial discriminant therefore must not be used
in place of the field discriminant. The equality of field
discriminants at a Brown index is not by itself a new height bound.

## E7.12 — Full mod-3 image for every factorial j-fibre

**Plain statement.** For every n>=8, every elliptic curve over Q with
j=j_n=256*(N+1)^3/N^2, N=F/4, has full mod-3 Galois image
GL_2(F_3). Its projective 3-division field is precisely P from
E7.11. This includes all nonsolutions, not just the signed Frey
curves at Brown solutions. No factorization of F+1 is required
to define the curve or its division polynomial.

**Proof.** Use the rational integral model

    E*: y^2=x^3+C*x^2+N*C*x,   C=F+1.

The invariants give c4=16*C*(N+1) and Delta=16*N^2*C^3, so
j=j_n. This is nonzero and different from 1728 for n>=8,
and every rational curve with the same j is a quadratic twist.
The standard 3-division polynomial is

    psi(X)=3*X^4+4*C*X^3+6*N*C*X^2-(N*C)^2.

Divide by three and substitute X=z-C/3. The depressed coefficients
of z^4+p*z^2+q*z+s are

    p=-C*(F+4)/6,
    q=C^2*(8-F)/27,
    s=-C^2*(F+4)^2/432.

The pair-sum-squared resolvent from E7.7 is

    R(W)=W^3+2*p*W^2+(p^2-4*s)*W-q^2
        =(W-C*(F+4)/9)^3+C^3*F^2/27.

Its three roots are

    W_i=C*(F+4-3*theta_i^2)/9
        =C*(1+theta_i)*(theta_i-2)^2/9
        =r^2*eta_i*(theta_i-2)^2/9.

The roots W_i are distinct and nonzero for F>=8!, and theta_i
can be recovered from W_i using theta_i^2=(F+4-9*W_i/C)/3
and theta_i=(theta_i^2)^2/F. If z_j,z_k are the corresponding
two quartic roots, the splitting field contains
3*(z_j+z_k)/(r*(theta_i-2)), a square root of eta_i.
Thus the division splitting field contains P. It has degree at
most 24, while P has degree 24, so they are equal.

Projective lines in E*[3] correspond to the four division
roots, so the projective image is S4. The full subgroup of
GL_2(F_3) cannot omit -I: otherwise a projective double
transposition would lift to a non-scalar involution, but such
a matrix in characteristic three fixes its two eigenlines.
Thus the full image has order 48. A quadratic twist changes
the representation by a scalar sign and keeps the projective
image; the identical involution argument gives full image for
every twist. This does not exclude other odd-prime isogenies
on every nonsolution fibre (E7.2 uses full rational 2-torsion).

## E7.13 — Exact counting interpretation of the S-class obstruction

**Plain statement.** For n>=8, let S consist of all primes of K_n above
rational primes at most n, and r_S=dim_F2 Cl(O_{K_n,S})/2Cl(O_{K_n,S}).
The number of isomorphism classes of S4-quartic fields J with
cubic resolvent K_n, signed D(J)=D(K_n), and

    J tensor Q_p = Q_p x (K_n tensor Q_p)  for all p<=n

is exactly 2^r_S-1. Equivalently, in this count the local-algebra
condition can be replaced by existence of a degree-one local factor
Q_p at every such p. The actual factorial field H from E7.11
belongs to the counted family iff n is a Brown index. This is
a reformulation of the class-group condition, not an additional
independent exclusion. At n=9 the unique counted quartic field
is given by X^4-1014*X^2-11096*X-85683; it is not H_9.

**Local sign-vector lemma.** Let K be a noncyclic cubic field and
J its S4-quartic correspondent to K(sqrt(alpha)) of trivial norm
in Cohen–Thorne Theorem 2.2. The construction in E7.11 (or
Proposition 2.3) applies to any such alpha. At a fixed p,
embed the normal closure in an algebraic closure of Q_p.
If every prime above p splits in K(sqrt(alpha)), each conjugate
square root nu_i can be taken in Q_p(theta_i), with consistent
choices under the local Galois action on its orbit. Transport
from one representative in each orbit is well-defined because
the stabilizer fixes the chosen root. The product is one of
the two rational square roots of the norm; if necessary reverse
all signs in a local orbit of odd size (one exists, since the
total size is three). The action then permutes the nu_i
without changing signs. On the four quartic roots, it fixes the
all-positive sum and permutes the other three by their
distinguished positive coordinate, exactly as on the cubic
roots. This proves the claimed decomposition, including
ramified p: separable local algebras are determined by their
finite sets of embeddings with Galois action.

Conversely, if the quartic local algebra has a Q_p factor, a
local Galois-fixed root corresponds to one even sign vector.
Use that vector to choose signs of nu_i. Since the sign-sums
are distinct (the alpha_i are distinct because alpha is not
rational), the action now permutes the nu_i without signs.
Each stabilizer of theta_i fixes nu_i, so its local square
root lies in Q_p(theta_i), proving complete splitting of
every prime of K over p in K(sqrt(alpha)). The all-positive
root plus three-coordinate action then also gives the full
local-algebra isomorphism. This argument makes no tame or
unramified assumption at p.

**Counting proof.** A nontrivial character of the ordinary
S-class group with values in C2 gives a quadratic extension of
K unramified at every finite and infinite place, with all S
split. Conversely every such extension gives one nontrivial
character by Artin reciprocity. There are exactly 2^r_S-1 such
characters (a degree-two quotient has a unique nontrivial
character). If alpha is a Kummer generator, unramifiedness
implies even valuations at every finite prime (odd valuation
would force ramification in any residue characteristic), and
the real place splitting implies alpha positive there. Since
K has one real place, N(alpha) is a positive rational square.
Thus the norm-square hypothesis of Cohen–Thorne Theorem 2.2
holds. This theorem's bijection for noncyclic cubic resolvents
takes the extensions to S4-quartic fields. Its discriminant
formula makes equal signed discriminants equivalent to
finite-place unramifiedness, and square norm guarantees real
splitting for this signature. The local sign-vector lemma
makes the S condition equivalent to the local-algebra condition.
Aut_Q(K) is trivial (K is non-Galois of degree three), so no
extra quotient of the count is needed.

At n=9, E7.8–E7.10 show r_S=1. Use beta=169-24*cuberoot(210)
with norm 1387^2, sum of conjugates 507 and sum of pair
products 3*169^2. Proposition 2.3 gives exactly the quartic
displayed in the statement. Its field discriminant is
D(K_9)=-1190700 by the theorem and the finite maximal-order
control below. Since 9!+1 is nonsquare, H_9 has different
discriminant by E7.11. The existence of an S-split same-discriminant
quartic alone is insufficient. Neither the necessary parity
condition nor this equivalent count settles an unbounded
family of indices. No priority claim is made for the general
quartic correspondence.

## E7.14 — Exact finite polynomial and boundary controls

**Plain statement.** For every n=4..32 the raw monic quartic G from
E7.11 has polynomial discriminant -2^12*27*(F+1)^6*F^2.
Two exact checks agree: symbolic SymPy discriminant, specialized
at n, and independently implemented integer Sylvester
determinant via fraction-free Bareiss elimination. The
depressed division-polynomial and resolvent identities and
quartic scaling are also checked symbolically; the resolvent
coefficients are replayed with rational arithmetic on this range.
This finite computation does not certify Galois groups or field
discriminants by itself.

**Supplemental single-method field controls.** SymPy 1.14.0
round_two gave the following maximal-order discriminants.
They are separate from the dual polynomial check.

| n | cube-free part of F | d | D(K) | D(H) | D(H)/(d^2 D(K)) |
|---:|---:|---:|---:|---:|---:|
| 4 | 3 | 1 | -243 | -15552 | 64 |
| 5 | 15 | 1 | -6075 | -388800 | 64 |
| 7 | 630 | 1 | -1190700 | -4762800 | 4 |
| 8 | 630 | 40321 | -1190700 | -1935819866918700 | 1 |
| 9 | 210 | 362881 | -1190700 | -156794495825702700 | 1 |

The n=9 other quartic has field discriminant -1190700.
The exact order-index identity in E7.11 was checked at n=8,9.
The dyadic boundary controls at n=4,5,7 explicitly warn
against dropping n>=8 from the discriminant/local splitting
theorem. The n=10 maximal-order attempt was stopped without
a result after the bounded command timed out; do not infer
a failure of the mathematical identity. Full output and
reproduction: scripts/geometry/cubic_quartic_finalize.py and
docs/data/E7-quartic-final-controls.json.

## Sources and review state

Henri Cohen and Frank Thorne, *Dirichlet series associated to quartic
fields with given cubic resolvent*, Research in Number Theory (2015),
DOI 10.1007/s40993-015-0001-y:
https://link.springer.com/article/10.1007/s40993-015-0001-y .
Opened and read the primary HTML text, Theorem 2.2 (bijection and
field discriminant), Proposition 2.3(1)-(2) (explicit resolvent,
quartic polynomial and polynomial discriminant). The general
correspondence and count by class groups are classical prior art.
The specialization to this factorial j-fibre and the exact local
conditions are the repository's contribution, without a claim
of mathematical priority. E7.1 supplies the division polynomial
interpretation, E7.5–6 the earlier nonsquare and local Hensel
proofs, E7.8–10 the exact class-relation certificate and false
positive. E3.1 supplies the prescribed-j context.

No new independent hostile referee was available; all new
written claims are heuristic, not formalized. The standalone
Lean file FreyQuarticResolvent.lean is an unbuilt algebraic
draft, not a proof of the number-field or Galois claims.
No proof of the Brocard conjecture, new search frontier or
uniform numerical Szpiro inequality is claimed.
