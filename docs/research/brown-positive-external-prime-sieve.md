# Positive-only external-prime obstruction to an isolated Brown index

Date: 2026-12-11. Continuation of research/chatgpt-brown-packing-20261210-r4 at
171605174f104ee1765bc6abac8d7850756c720a (verified live ref).
Written proof candidate, sequentially checked by the author, awaiting a fresh
independent mathematical review. No abc, GRH, conjectural announcement,
fundamental Pell computation, or previous finite Brown search is assumed in
the main theorem. The note is deliberately not registered as derived or formalized.

Other Brown branches inspected at their live heads: r2 2da931ada44a7ba17aa754da9b186cd16b025e64,
r3 18e3903f689a990b9e491a6859dbae2c06d938bf, review2 6519db78269952e8c950922b4236dbd10d629089,
unsuffixed 1fced8440d0086a4ac2ab8e83257d02f9815b3c3. The r3 refinements already
improve the cubic-log leading constant and prove finiteness for polynomials
with no simple roots. The Pell dilation branch at efdefa4ed31b2f65324732505956802675615c9e
closes the internal conductor profile but leaves the size of the first
coefficient unresolved. This continuation uses external primes, not that
internal profile. Main and all other refs are left alone.

## 1. An exact linear test without a negative square symbol

Let F=n!, n>=4, T=F/4, D the squarefree kernel of F (also of T),
and p_1,...,p_r the prime divisors of D, where r=omega(D).
For every prime q>n with both

    ((F+1)/q) = 1,   (-F/q) = 1,

choose either root t of t^2=F+1 modulo q and put

    lambda_q = (2(t+1)/q) in {+1,-1}.

Here parentheses with denominator q denote the Legendre symbol. These
conditions exclude q dividing F(F+1) and q=2. The label is independent
of which root is used: 2(t+1) and 2(1-t) have nonzero product -4F,
whose symbol is +1.

If F+1=m^2, take m>0, a=(m-1)/2. Then a(a+1)=T and the factors
are coprime. Thus d=sf(a+1) is a positive squarefree divisor of D.
Since 2(m+1)=4(a+1)=d times a square, and q>n cannot divide a+1
(a+1 divides T), every eligible q must satisfy

    lambda_q = (d/q).                                             (1)

Writing d=product p_i^{e_i}, e_i in F_2, gives the binary system

    sum_i e_i [(p_i/q)=-1] = [lambda_q=-1]   in F_2.                (2)

The coefficients are computable using just factorial prime-exponent
parities, factorial residues, and quadratic characters. There is no
need to calculate m or its Pell representation. A contradictory row
combination (XOR of coefficient rows zero, XOR of RHS bits one)
is a finite proof of nonsquareness, even though EVERY prime in the
certificate is one where F+1 is a nonzero quadratic residue.
Any inconsistent system in r variables has such a certificate with
at most r+1 rows: select a basis of independent original rows before
the first inconsistent row, and express that row in this basis.
The square case is necessary, not sufficient, for a finite set of rows.

## 2. Completeness and exact density at a fixed nonsolution

The following proof works for any positive multiple F of 4 for which
F+1 is not an integer square. For general F use odd q not dividing F(F+1);
for a factorial all such q exceed n, since every prime <=n divides F.
Fix ANY positive squarefree d (in particular any divisor of D); omit
also primes dividing d. At exactly 1/8 of all rational primes in
natural density, the two eligibility conditions hold and (1) fails.

Put m0=sqrt(F+1), b=sqrt(-F), L0=Q(m0,b). Both radicands are nonsquares,
and their squareclasses are independent: F+1 is positive nonsquare,
-F is negative, and their product is negative. Hence L0 has degree 4.
Let

    gamma = sqrt(2(m0+1)),    gamma' = 2b/gamma.

Then gamma'^2=2(1-m0). The four roots +/-gamma,+/-gamma' of

    X^4 - 4 X^2 - 4F

are in L0(gamma). In particular K=L0(gamma) is the splitting field
of this polynomial (m0=(gamma^2-2)/2, b=gamma*gamma'/2).

**Nonabelian obstruction.** No multiquadratic field containing L0 can
contain gamma. Otherwise choose automorphisms sigma,tau of that field
restricting respectively to m0->-m0,b->b and m0->m0,b->-b.
They exist by surjectivity of restriction onto Gal(L0/Q). For some
signs u,v in {+1,-1},

    sigma(gamma)=u*2b/gamma,     tau(gamma)=v*gamma.

It follows that sigma*tau(gamma)=uv*2b/gamma whereas
tau*sigma(gamma)=-uv*2b/gamma. This contradicts commutativity.
Thus [K:L0]=2, [K:Q]=8, and adjoining rational square roots to L0
never makes gamma rational over the resulting multiquadratic field.

Let L1=L0(sqrt(d)), and E=L1(gamma). The field E/Q is Galois:
the conjugates of all generators lie in E, including both gamma and
gamma'. The degree of L1 is 4 or 8, and [E:L1]=2 by the preceding
argument. For an eligible unramified prime q, outside the finite set
of prime divisors of 2Fd(F+1), its Frobenius fixes L0 pointwise.
Its action on gamma is multiplication by a sign; reduction at a prime
above q identifies that sign with lambda_q, because
gamma^(q-1)=(gamma^2)^((q-1)/2). The sign on sqrt(d) similarly
equals (d/q). These signs do not depend on conjugating the Frobenius:
an automorphism can send gamma only to +/-gamma or +/-2b/gamma,
and an element fixing L0 fixes b; the sign on sqrt(d) is a quadratic
character of the entire Galois group. Hence the disagreement property
is a union of conjugacy classes.

For each of the [L1:L0] automorphisms of L1 over L0 there are two
lifts to E, one for each sign on gamma. The sign on sqrt(d) is fixed
on these two lifts. Exactly one is a disagreement. The proportion
of disagreement elements in Gal(E/Q) is therefore

    [L1:L0] / (2[L1:Q]) = 1/8.

Chebotarev's density theorem gives the asserted natural density.
The eligible set itself has density 1/4 (splitting completely in L0),
so exactly half of it disagrees for each fixed d. Removing finitely
many primes has no effect on these densities.

Consequently, if F+1 is nonsquare, for every one of the finitely many
d|D a positive-only witness exists. Taking all these witnesses gives
an inconsistent system (2), and a basis reduction gives at most r+1
rows. Conversely a square gives a consistent system on all eligible
primes by Section 1. This is an exact equivalence with a finite
positive-only certificate of nonsquareness; it is not a theorem that
there is such a certificate for every n>=8 without assuming nonsquareness.

### Stronger joint distribution, and a one-prime certificate

For nonsquare factorial successor, put
L_all=Q(i,sqrt(p_1),...,sqrt(p_r),sqrt(F+1)). The rational squareclasses
-1,p_1,...,p_r,F+1 are independent because F+1 is coprime to F and
has a nontrivial squarefree kernel. Thus [L_all:Q]=2^{r+2}.
It contains L0. The sign on gamma is independent of every restriction
to L_all, by the same nonabelian proof and two-lift argument.
On the eligible primes, the r-vector of symbols of the p_i and the
label lambda_q are jointly uniform in their 2^{r+1} possibilities:
for each choice of r signs, the sign on i is forced by (-F/q)=1,
and the sign on sqrt(F+1) must be +1. Each joint possibility has
unconditional prime density 2^{-r-3}. In particular the row of all
zeros with RHS one occurs at this density. A single prime can therefore
certify any fixed nonsolution, without ever having a negative symbol
for F+1. This is a fixed-n density, not a practical uniform bound
on that one prime as n varies.

## 3. Uniform (very coarse) effective search horizon

For the bounded-size certificate from Section 2, one need not use the
exponentially large field L_all. For each d|D, extend E by sqrt(R),
where R=rad(2F(F+1)) is the product of all distinct prime factors
of 2F(F+1). The even squarefree R makes every prime dividing
2F(F+1) ramified in Q(sqrt(R)), hence in the compositum E'.
This extra step is essential: a prime dividing the polynomial
discriminant need not be ramified in E itself.

E'/Q is Galois of degree at most 32. A disagreement automorphism
of E lifts to E'; its entire conjugacy class still disagrees. Every
unramified prime representing that class avoids 2F(F+1).
For clarity the following discriminant bound uses only monic
polynomials and the relative-discriminant tower formula.
The minimal polynomial of gamma has degree 4, since Q(gamma)
contains m0 and gamma cannot belong to Q(m0) by the nonabelian
argument (otherwise it would belong to L0). Its discriminant has
absolute value 2^14 F(F+1)^2, from the even-quartic discriminant
formula 16 c (b^2-4c)^2 for X^4+bX^2+c.
The field discriminant divides this order discriminant. Adjoining
sqrt(-F) has relative discriminant dividing the discriminant of
X^2+F, whose absolute norm is (4F)^4. Thus

    |disc K| <= 2^36 F^6(F+1)^4.

Each further quadratic extension by sqrt(d), sqrt(R) contributes
at most the norm of 4d, 4R respectively, by the same relative
discriminant bound. The inequalities remain valid if an extension
is trivial. Since d<=F, R<=2F(F+1), one obtains

    |disc E|  <= 2^88 F^20(F+1)^8,
    |disc E'| <= 2^224 F^56(F+1)^32 <= 2^256 F^88.

Zaman's unconditional least-prime theorem, Theorem 1.1 (2017),
bounds a representative of any conjugacy class by an effective
absolute constant times |disc E'|^40. In particular every proposed
d has a disagreement prime q <= C F^3520, where C is an effective
absolute constant not evaluated here. The same C works for all d
and n; it follows that every nonsolution has a certificate of at
most omega(D)+1 primes below that bound. The estimate is far too
large for practical use. It proves completeness with an effective
uniform cutoff, not a new exclusion of all large indices.

## 4. Pell-order interpretation (not needed by the linear test)

Let F=Ds^2 and beta=A+B sqrt(F) be the fundamental totally positive
norm-one unit of Z[sqrt(F)], with B>=1; F is nonsquare by Bertrand
for n>=4. Its trace A is odd. The product ((A-1)/2)((A+1)/2)
equals (F/4) B^2 and has squarefree kernel D; hence
d_beta=sf((A+1)/2) divides D. This uses actual integer-order
normalization, not a maximal-order unit with half-integral coefficients.
If F+1 is square, then B=1 and A=m: a smaller positive unit
would require a positive integer coefficient smaller than one.

For odd q not dividing F, the norm-one group in
F_q[X]/(X^2-F) is cyclic of order L=q-(F/q). For eligible q,
(-F/q)=1 is equivalent to 4|L. The local candidate
alpha=t+sqrt(F) has norm one. In either split or nonsplit torus,
for any norm-one z with trace 2u and u+1 nonzero modulo q,

    z is a square in the norm-one group iff (2(u+1)/q)=1.

If z=w^2, w+w^{-1} is in F_q and its square is 2(u+1).
Conversely if c^2=2(u+1), then w=(z+1)/c has norm one
and w^2=z. The excluded case z=-1 is a square when 4|L.
The quotient by scalars +/-1 has order L/2. If r_q is the
order of z in this quotient, z is a square in the torus
exactly when r_q divides L/4. This follows by writing z
as a power of a generator; -1 is already a square.

Using the narrow order formula in A6.39/A6.49, with
H(f)=h^+(4Df^2) and q>n, the actual scalar return order
r_q of beta satisfies H(sq)/H(s)=(q-(D/q))/r_q=L/r_q.
Thus for a Brown index the label lambda_q is +1 exactly
when 4 divides H(sq)/H(s). A mismatch is an external
class-number certificate. For a fixed nonsolution, Section 2
applied to d_beta implies such mismatches have density 1/8,
after discarding the finitely many primes dividing A+1
(where the trace-to-character formula was not used).
The direct linear test is stronger computationally in that it
does not require either class numbers or a Pell generator.

## 5. Exact computation and limits

A standard-library script scripts/analysis/positive_prime_sieve.py
has two paths. Mode a uses Legendre factorial valuations, the exact
factorial residue, Euler's criterion, Tonelli-Shanks, high-bit row
elimination. Mode b uses factorization of the full factorial,
Wilson's complementary product, Jacobi reciprocity, exponentiation
in F_q[Y]/(Y^2-(F+1)), low-bit elimination. The modes share the
prime sieve and general row insertion routine; these are two
arithmetic methods, not independently written programs or independent
AI referees. In mode b, the scalar label is obtained as
(2+2Y)^((q-1)/2), which has zero Y coefficient at eligible primes.
The direct integer square test is used only as a control, never
as input to a positive-only certificate. Each certificate has its
actual prime subset retained and is checked for zero row XOR and
nonzero RHS XOR. The scan halts at the first positive-only conflict
and first ordinary negative prime separately, or at the prime cap.

Executed both modes with N=1000,Q=10000 in the analysis container.
Both semantic outputs (excluding certificate choices) agree exactly:
e9d39d74917081255dc2a97dfddc00381de4f82f05d7a7383b2448e2adac9b47.
The certificate lists also agree in this run. They recover 4,5,7 and
give positive-only conflicts for the other 994 indices. The largest
needed prime is 5479 at n=987; the largest gap q-n is 4492 there.
There are three single-prime certificates; max certificate size is 69.
In all 994 nonsolution cases the ordinary first negative prime occurs
strictly earlier. This is not a faster practical sieve on these inputs
and does not extend the known finite search range.

At n=10, F mod 37=25, t=10 is a square root of 26 modulo 37;
D=7, (7/37)=1, and (22/37)=-1. The single positive row is impossible.
At n=15, D has primes 2,5,11,13. The two eligible primes 29,61
have the same row (1,0,1,0) but opposite RHS bits 1,0.
These are examples of the method, not previously unknown nonsolutions.
See the companion JSON summary for replay receipts.

### Hostile self-check and unresolved implication

Checked the two root signs; nonsquare F+1 and negative -F give
independent squareclasses; conjugacy invariance survives changing
gamma to its reciprocal times 2b; bad-prime removal is finite;
the effective cutoff includes the ramification-enforcing extra field;
the linear certificate uses only eligible primes and exact parity of
factorial valuations, not all primes of F indiscriminately.
No fixed prime cutoff independent of n, no subexponential practical
horizon, no density-one-to-all quantifier exchange, and no new
Brown counting exponent is claimed.

The key remaining goal is to force an inconsistent system for all
sufficiently large factorials without assuming F+1 nonsquare, perhaps
using Wilson offset structure to produce a row dependence with RHS one.
The fixed-n density theorem alone cannot do this: it distinguishes
nonsquares from squares, rather than proving every large n nonsquare.
The evidence does not establish historical novelty.

### Sources and verification scope

Chebotarev natural density: H. Lenstra, The Chebotarev Density Theorem,
Theorem 3.1, p.3, https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf
(statement and page image inspected).
Effective bound: A. Zaman, Bounding the least prime ideal in the
Chebotarev Density Theorem, Fonctions et Approximation 57 (2017),
115-142, DOI 10.7169/facm/1651, Theorem 1.1,
https://arxiv.org/abs/1508.00287 and https://arxiv.org/pdf/1508.00287
(primary theorem text read; PDF screenshot request failed).
The narrow-order formula is the already-recorded A6.39/A6.49
in branches/A-pell-multiprime-plateaus.md; the main proof does not need it.

No separately callable research agents, authenticated shell checkout,
full owner workspace, or pinned Lean/Lake binaries are available in
this continuation session. Independent review, project check, generated
claim registration and pinned build/axiom audit are pending.
The standalone Lean source is an uncompiled auxiliary draft, not the
full theorem. The new material is intentionally an unregistered
research note; generated indexes, claims.sql and import roots are not
hand-edited. Delivery uses the writable GitHub integration and a
non-forced expected-head update on the existing dedicated branch.
