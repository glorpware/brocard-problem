# E7 continuation — Pure cubic S-class obstruction and the 3-division field

Date: 2026-12-11. Continuation of E7.1–E7.4; no ordinary abc, GRH,
announced theorem or numerical Szpiro hypothesis is used. New written
deductions are heuristic in the repository evidence vocabulary: this
session has no independent hostile-referee tool. The finite relation
certificate and its arithmetic replay are kept separate from that status.
The accompanying standalone Lean algebra is unbuilt draft.

## E7.5 — A universal nontrivial sextic extension

**Plain statement.** For any positive integer F that is not a cube, set
theta = cuberoot(F), K = Q(theta), alpha = 1+theta, and L = K(sqrt(alpha)).
Then [L:K]=2 and the monic sextic (X^2-1)^3-F is irreducible over Q.

**Proof.** The cubic X^3-F is irreducible by the rational-root theorem.
If beta=sqrt(alpha) lies in K then theta=beta^2-1, so beta generates K.
Since beta is integral its minimal polynomial is a monic cubic
g(X)=X^3+a X^2+b X+c with integers a,b,c. Both g(X) and -g(-X) divide
(X^2-1)^3-F. They are distinct (otherwise c=0, impossible because beta
is nonzero), hence their product equals the sextic. Expanding yields

    2b-a^2=-3,   b^2-2ac=3,   c^2=F+1.

The first identity forces a odd and in particular nonzero. From the
first two we have a^4-6a^2-3=8ac, hence a divides 3. At a=±1,
b=-1 and c=-1/a; at a=±3, b=3 and c=3/a. Both give c^2=1,
contradicting F>0. Thus beta does not belong to K, and since
K is contained in Q(beta), its degree is six. This proof includes all
positive noncubes, not merely F+1 square. The cube exclusion is essential
to the degree-six statement (e.g. F=8 yields beta=sqrt(3)).

## E7.6 — Exact relative discriminant and the S-class obstruction

**Plain statement.** For every n>=8 let F=n!, theta=cuberoot(F), K_n=Q(theta),
L_n=K_n(sqrt(1+theta)), and S_n the set of all finite prime ideals of K_n
above rational primes p<=n. The extension is nontrivial quadratic, split
at the real place and every prime in S_n. Its relative discriminant is

    D(L_n/K_n) = product_{p | F+1, v_p(F+1) odd} (p, theta+1) O_K.

Each displayed prime ideal has residue degree one and occurs to exponent
one. In particular L_n/K_n is everywhere unramified if and only if F+1
is an integer square. A Brown index n>=8 necessarily has
2 | #Cl(O_{K_n,S_n}); odd order of this S-class group excludes the index.

**Proof.** Bertrand's postulate supplies a prime n/2<p<=n of valuation one
in F, so F is not a cube and E7.5 applies. The norm is exactly

    N_K/Q(1+theta) = 1+F.

At any prime over p<=n, use the additive local valuation normalized by
v(p)=1. Then v(theta)=v_p(F)/3>0. If p is odd, Hensel at 1 for
T^2-(1+theta) gives a square in K_P. At p=2, v_2(F)>=7 because 8! has
valuation 7; v(theta)>2=2v(2), so the strengthened Hensel inequality
v(f(1))>2v(f'(1)) again gives a square. Thus these primes all split,
not merely remain unramified. The only real embedding of the pure cubic
field takes theta positive, so alpha>0 there and the real place splits.

If p>n then p>=11 and p does not divide the polynomial discriminant
-27 F^2 of X^3-F. The index-discriminant formula makes the index of
Z[theta] in O_K prime to p. Dedekind's factorization theorem then applies
at p, and the linear factor X+1 occurs once if and only if p|F+1.
Exactly one prime above such p contains alpha, with residue degree one.
The absolute norm identity gives its valuation v_p(F+1). All other
primes over p have valuation zero. Over a local field of odd residue
characteristic adjoining the square root of an element of even valuation
is split or unramified (remove a square uniformizer power, then apply
Hensel or the separable quadratic residue extension); odd valuation
gives a ramified quadratic extension with tame different exponent one.
This establishes the displayed relative discriminant formula with
no omission at 2 or 3. Its norm is the product of primes with odd
exponents in F+1. The tower discriminant identity also gives
|D(L_n)|=|D(K_n)|^2 times that product.

For Brown F+1=m^2, the relative discriminant is the unit ideal. The
extension is unramified at all finite places and split at the real place,
so the ordinary Hilbert class field theorem identifies its degree-two
Artin quotient of Cl(O_K). Frobenius at every prime in S_n is trivial,
and the quotient factors through
Cl(O_K)/< [P]: P in S_n > = Cl(O_{K,S_n}). Conversely an even
S-class number guarantees some extension of this type, not necessarily
the specified alpha; E7.10 gives an exact false positive. This condition
does not assert a global bound on S-class numbers or new excluded
indices beyond the previous search.

## E7.7 — Exact Frey projective 3-division field and full residual image

**Plain statement.** At any Brown index n>=4 (no dyadic semistability
needed here), the normal closure of the sextic in E7.5 equals the
splitting field of the 3-division polynomial Psi_A of the signed Frey
curve, with A(A+1)=F/4. The projective mod-3 Galois image is S4 and the
full mod-3 Galois image is GL_2(F_3). These statements also hold for
quadratic twists. At n>=8 the explicit quadratic subfield over K_n is
the S-split unramified extension of E7.6.

**Proof.** Write theta_i for the three conjugate cube roots of F and
alpha_i=1+theta_i. Their product is F+1=m^2. The normal closure
M=Q(theta,zeta_3)=K(sqrt(-3)) has Galois group S3 and degree 6:
X^3-F is irreducible and M adds a nonreal quadratic element to the
real cubic. Let T=M(sqrt(alpha_1),sqrt(alpha_2),sqrt(alpha_3)).
It is the normal closure of the sextic (theta_i can be recovered
from the squares). At the real embedding alpha_1 is positive.
It cannot be a square in M: writing a possible root as u+v sqrt(-3)
with u,v in K forces uv=0, so alpha_1 would either be a square in K
(excluded by E7.5) or negative at the real embedding. Choose signs of
lambda_i=sqrt(alpha_i) with product m. Gal(T/M) is a nonzero subgroup
of the even sign vectors in F_2^3, since product m is fixed. It is
stable under all coordinate permutations induced by Gal(M/Q)=S3.
The three nonzero even sign vectors form a single orbit, so this
subgroup is exactly the two-dimensional even sign space. Thus
[T:Q]=24. The whole group embeds in the signed permutation group with
even signs, of order 24; that group is S4 by its faithful action on the
four sign vectors of even parity.

To identify the field, put H=A^2+A+1 and divide the quartic Psi_A
from E7.1 by 3. Depress it using z=x+(1-A)/3. The coefficients of
z^4+p z^2+q z+r are

    p=-2H/3,
    q=-4(A-1)(A+2)(2A+1)/27,
    r=-H^2/27.

If z_1,...,z_4 are its roots, for each partition into two pairs
put W=(z_i+z_j)^2; the other pair has sum -(z_i+z_j).
Expanding the product of the two monic quadratics shows that the
three W values are roots of

    R(W)=W^3+2p W^2+(p^2-4r)W-q^2.

Indeed, writing the factors as (z^2-s z+u)(z^2+s z+v) gives
p=u+v-s^2, q=s(u-v), r=uv. Substituting the displayed p,q,r gives

    R(W)=(W-4H/9)^3+F^2/27.

For F>0 this cubic is separable. The three pair-sum expressions
are its three roots (the standard resolvent formula follows also
by expanding their elementary symmetric polynomials; if two pair
squares were equal, two distinct quartic roots would coincide).
As 4H=F+4, each W has the form

    W_i=(F+4-3 theta_i^2)/9
       =(theta_i+1)(theta_i-2)^2/9.

Here F>=24, so theta_i-2 is nonzero. Each theta_i can be recovered from
theta_i^2=(F+4-9W_i)/3 via theta_i=(theta_i^2)^2/F.
The quartic splitting field therefore contains theta_i and
lambda_i=±3(z_j+z_k)/(theta_i-2) for the corresponding pair.
It contains T. Its Galois group embeds in S4, so its degree is at
most 24, and equality of the two fields follows.

The four roots of Psi_A are the x-coordinates of the four pairs
of nonzero geometric 3-torsion points modulo negation, i.e. the
four projective lines in E_A[3]. This is the division-polynomial
interpretation from E7.1. Thus the image modulo scalar matrices
acts as full S4. If the full subgroup of GL_2(F_3) omitted -I, its
projective projection would be an isomorphism. A double
transposition would then lift to a non-scalar element of order 2.
Such a matrix over F_3 has distinct eigenvalues 1 and -1 and fixes
two projective lines, contradicting a double transposition. Hence
-I is present and the full image has order 48. A quadratic twist
only multiplies the action by scalar signs, preserves the projective
field, and the same lift argument gives the full image.

This sharper image result is distinct from merely excluding odd-prime
cyclic isogenies. It does not impose a new numerical cutoff.

## E7.8 — One-sided exact parity certificates without class-number software

**Plain statement.** Write F=d c^3 with cube-free d=a b^2 and coprime
squarefree a,b>0. Put t=cuberoot(d) and B=2ab. In the quotient
V=Cl(O_{K,S_n})/2Cl(O_{K,S_n}), a generating set consists of symbols
(p,r) for rational primes n<p<=B and residues r with r^3=d mod p.
For a completely split prime (three roots) the sum of its three
symbols is zero. For any primitive pair x,y of integers, y>0,
whose nonzero norm |x^3+d y^3| is B-smooth, a relation is

    sum_{p>n, p|norm} v_p(norm) (p, -x/y mod p) = 0 in V.

Coefficients are reduced mod 2. Hence a relation matrix of rank R
on C symbols proves dim_F2 V <= C-R, not equality unless a lower
bound is proved separately. In particular full rank certifies odd
S-class number. A deficient matrix alone proves no evenness.

**Proof.** The integral elements 1,t,u=t^2/b span an order: t^2=b u,
tu=ab, and u^2=a t. Its discriminant is the polynomial discriminant
-27 d^2 divided by b^2, namely -27 a^2 b^2. The actual field
discriminant has absolute value at most this (no need to assume
the order maximal, including at 3). The cubic has signature (1,1).
Minkowski's bound is at most
(4/pi)(3!/3^3) sqrt(27 a^2 b^2) = 8 sqrt(3) ab/(3 pi) < 2ab.
Every ideal class has an integral representative of norm at most
this bound; its prime factors are over rational primes <=B.
Those above p<=n vanish in the S-quotient. Every prime p>n avoids
the discriminant of X^3-d, so Dedekind factorization applies:
an inert cubic prime is the principal ideal (p), a degree-two
prime in a 1+2 splitting is the inverse class of the degree-one
prime, and three linear primes have sum zero because their
product is (p). This gives the asserted generators, even if a
degree-two prime norm exceeds B.

For gcd(x,y)=1 and p>n dividing x^3+d y^3, p does not divide y;
the element x+y t vanishes modulo exactly one prime above p,
the linear one with t=-x/y. Its valuation equals the rational norm
valuation because its residue degree is one. All other primes
above p contribute zero. The principal ideal relation in the
class group is therefore exactly the displayed relation after
discarding the S primes. All p outside S in a B-smooth norm are
among the generators. Taking any collected relations in F_2
gives a surjection from their presented vector space onto V,
so the rank bound and its one-sided nature follow. This proof
does not use a GRH-dependent class group algorithm.

## E7.9 — Exact finite relation data, n=8 through 12

**Plain statement.** The producer and separately implemented replay
agree on the generator counts and ranks below, from primitive
linear elements |x|<=1500, 1<=y<=32 and rational-prime relations.
The computation is finite and only tests the displayed presentation.

| n | d | B | generator count | relation rank |
|---:|---:|---:|---:|---:|
| 8 | 630 | 420 | 82 | 82 |
| 9 | 210 | 420 | 88 | 87 |
| 10 | 2100 | 420 | 70 | 70 |
| 11 | 23100 | 4620 | 624 | 624 |
| 12 | 34650 | 4620 | 597 | 597 |

The producer uses sieve primes, Legendre valuations, cubic norm
formula, modular inversion and high-pivot bitsets. The verifier
uses exact factorial cube removal, trial primes, multiplication
matrix determinants, direct root residues and low-pivot sets.
It independently reconstructs all submitted relations and rejects
any invalid relation or dependent submitted row. It does not
independently search for the relations. Reproduction commands and
hashes are in the handoff. The proof E7.8, not the finite scan,
supplies the universal coverage. Full rank yields actual dimension
zero at 8,10,11,12 if E7.8 is accepted; at 9 the upper bound is one.

## E7.10 — A genuine S-class false positive at n=9

**Plain statement.** For K_9=Q(cuberoot(210)) the S-class group
modulo twice itself has dimension exactly one, even though 9!+1
is nonsquare. In particular the necessary parity condition cannot
be promoted to an equivalence or be used as a universally excluding
criterion.

**Proof.** By E7.8–E7.9 the dimension is at most one. For t=cuberoot(210)
consider beta=169-24t. Direct norm evaluation gives
N(beta)=169^3-210*24^3=1387^2=(19*73)^2.
Since 169=13^2 and gcd(169,24)=1, at every prime over 2,3,5,7
the expression beta/169 is 1-24t/169. It is a local square:
at odd primes Hensel applies because t has positive valuation,
and at 2 its deviation from 1 has valuation 3+1/3>2.
At p>9 the polynomial X^3-210 is unramified and the same
unique-linear-prime argument as E7.6 gives even valuations
(the only possible rational primes dividing beta are 19 and 73).
Thus K_9(sqrt(beta)) is everywhere unramified and split at the
specified primes. The real place splits since t<6 and 169-24*6>0.
It is nontrivial: at the prime (11,t-1), the residue of beta
is 2, not a square modulo 11. Hence a nonzero Artin character
exists and the dimension is at least one. Finally 602^2 <
9!+1 < 603^2, so the index is a nonsolution. This positive
control is not a failed search for further relations.

## Prior work, verification, limitations

Lemmermeyer, Binomial squares in pure cubic number fields, JTNB
24 (2012), 691–704, DOI 10.5802/jtnb.817, Lemma 7, section 5 and
Table 5.1 (printed pp.700–701, visually inspected in original PDF)
develops the general link with Mordell curves and Hilbert 2-class
fields. That work is prior art; the present proof uses a direct
sextic coefficient comparison and local argument applicable even
when 3 divides the cube-free part or the field has index at 3.
Repository T2.1–T2.3 supplies the Mordell rank and cube-sum
reformulations but not the S-split condition. E3.1 gives a different
conductor characterization of Brown indices. E7.1 already supplies
the quartic and its torsion interpretation. No priority claim is made.

Standard inputs: Hilbert class field theorem and Artin reciprocity
for the ordinary class group (including splitting at real places);
Minkowski ideal class bound; Dedekind factorization away from the
polynomial discriminant; strengthened Hensel lemma. For the
Minkowski bound and class representatives see MIT 18.785 (2016),
Lecture 14, Theorem 14.15:
https://math.mit.edu/classes/18.785/2016fa/LectureNotes14.pdf .
For the general Hilbert class field and splitting interpretation,
the displayed Theorem 2.1/Corollary 2.2 in David Hast's class
field theory notes was located via a search excerpt; the full PDF
was not accessible in this session. The theorem is classical, not a
new numerical assumption.

The exact finite results are within P4's previously certified range.
They do not give an unconditional finiteness proof or show that
the S-class dimension vanishes on an unbounded family of factorials.
A promising next target is to bound the rank of the S-class group
using only norm relations with controlled prime support, or to
distinguish the particular alpha squareclass in the nonzero quotient
without factoring F+1. Minkowski's bound grows exponentially in
the prime-support mass, so the present finite generator construction
is not an efficient all-index algorithm.

The written deductions have undergone author self-check only; no
independent hostile review is available in this session. All theorem
records introduced here remain heuristic; finite arithmetic data
are computed only over the explicitly stated range. The standalone
Lean file checks auxiliary polynomial algebra if it builds; neither
Lean nor Lake was available, so no successful build or axiom audit is
claimed.

## Final continuation (2026-12-11)

[E7.11–E7.14](E7-quartic-resolvent.md) identifies the explicit quartic field for every factorial index n>=8, its exact field discriminant, the full mod-3 image of the prescribed j-fibre, and the exact S-class field count. See the [final handoff](../docs/research/E7-final-handoff.md). These written deductions await independent review. The previous evidence scope and false-positive control remain unchanged.
