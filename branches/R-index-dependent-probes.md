# R1 continuation — varying probes and finite local precision

These are unconditional written deductions following R1.13–R1.17, not
claims of novelty or new Brown pairs. The new proofs have not received a
separate hostile-referee review and remain **heuristic** in the registry
despite the complete written arguments below. The finite computation
R1.22 has two different arithmetic methods and is **computed**. The
working hypothesis of ordinary abc is not used.

Write \(e_p=v_p(n!)\). The universal predicate is that every integer
\(m\ge2\) with \(n!\mid m^2-1\) passes a specified local condition.
For \(n\ge4\), the local admissible inputs at \(p\le n\) form
the union of the two balls
\[
m\in s+p^{d_p}\mathbb Z_p,\quad s=\pm1,\qquad
d_p=e_p\ (p\text{ odd}),\quad d_2=e_2-1.
\]
Indeed the odd-prime factors \(m-1,m+1\) cannot share \(p\);
at 2 their valuations have minimum 1 for odd \(m\) (allow infinity
at the exact endpoint). Here \(e_2\ge3\). Conversely either ball
implies the local factorial congruence. Any finite-precision input
in such a ball can be extended to arbitrarily large positive global
factorial-congruence candidates: impose the local residue modulo
a power at least \(e_p\), and impose \(m=1\) modulo every other
prime-power block of \(n!\); use CRT. A failure of a local square
condition at a nonzero value persists in an open ball, so such a
failure is realized by these integers.

The local square criteria are those already cited in R1.13–R1.16
(Conrad, *Hensel's Lemma*, Example 2.9 and Theorem 4.5).
A nonzero integer or p-adic integer is a square iff its valuation
is even and its unit is a nonzero square mod p for odd p, or is
1 mod 8 for p=2. Zero is a square.

### R1.18 Exact affine criterion without primitivity

**Plain statement.** Let \(n\ge4\), \(H(X)=AX+B\) with \(A,B\in\mathbb Z\)
and nonzero square endpoints \(H(1)=u^2,\ H(-1)=v^2\), \(u,v>0\).
If \(A=0\), every test passes. Otherwise put
\[
 t_p=\max(v_p(u),v_p(v)),\qquad a_p=v_p(A).
\]
The universal predicate at an individual prime \(p\le n\) is equivalent to
\[
 \begin{cases}
 e_p+a_p\ge2t_p+1,&p\text{ odd},\\
 e_2+a_2\ge2t_2+4,&p=2.
 \end{cases}
\]
Thus the full predicate is the conjunction over the primes at most n.
This covers arbitrary common factors of A,B, both even endpoint roots,
negative slopes, and constant squares. The equivalence is not a
classification of affine probes whose endpoints are not nonzero squares.

**Proof.** At a sign s with endpoint root w, the image of the admissible
local ball is exactly
\[
 w^2+p^{d_p+a_p}\mathbb Z_p
\]
since multiplication by the unit part of A is bijective on \(\mathbb Z_p\).
Write \(h=d_p+a_p\) and \(t=v_p(w)\).
For odd p the entire image is square iff \(h\ge2t+1\); for p=2 it
is square iff \(h\ge2t+3\). Sufficiency follows by division by
\(p^{2t}\) and the unit criteria. If \(h\le2t\), the image contains
\(p^{2t+1}\), of odd valuation. At 2 in the remaining cases
\(h=2t+1,2t+2\), the image contains \(w^2+2^h\); its normalized
unit is 3 or 5 mod 8. Thus failure is necessary as well. Take the
larger t over the two endpoints, use the ball depths above, and lift
any nonsquare witness to a positive global congruence candidate by CRT.
This proves the equivalence. For a negative slope the same image
argument works, with its valuation defined on |A|.

### R1.19 Sharp endpoint-height threshold and the R1.10 interval

**Plain statement.** For \(n\ge12\) let \(q_n\) be the least prime
strictly greater than \(n/3\). Every integer polynomial \(H\) with
\(H(1)=u^2,\ H(-1)=v^2,\ u,v>0\) and
\(\max(u,v)<q_n\) is a square in every \(\mathbb Z_p\), \(p\le n\),
at every factorial-congruence candidate. There is no restriction on
degree, individual coefficients, or dependence of H on n.
The threshold is sharp: with \(u=q_n,v=1\), the affine probe
\[
H(X)=\frac{q_n^2-1}{2}X+\frac{q_n^2+1}{2}
\]
fails the universal test at \(q_n\). Consequently among such H the
least coefficient l1 norm \(\sum_i |[X^i]H|\) of a polynomial
failing the universal predicate is exactly \(q_n^2\).

**Proof.** Bertrand's postulate applied to \(\lfloor n/3\rfloor\)
gives \(q_n\le2\lfloor n/3\rfloor\le n\). It is odd, and since
\(q_n>n/3,\ n\ge12\), we have \(q_n^2>n\) and \(e_{q_n}\in\{1,2\}\).

For any odd prime \(p\le n\), a failure of the sufficient endpoint
margin \(e_p\ge2t+1\), where \(t=v_p(w)\) for either endpoint root w,
implies \(t\ge1,\ e_p\le2t\), hence \(n<(2t+1)p\).
If \(t=1\) this gives \(p>n/3\), so \(w\ge p\ge q_n\).
If \(t\ge2\), we have \(p^{t-1}\ge2t+1\) except for \((p,t)=(3,2)\).
For \(t=2,p\ge5\) this is immediate; for \(t=3,p\ge3\) use \(9\ge7\),
and multiplication by at least 3 proves the subsequent inequalities
inductively. The exception is impossible since \(v_3(12!)=5>4\).
Thus \(w\ge p^t\ge(2t+1)p>n\ge q_n\).
These prove every odd-prime margin when both endpoint roots are below q_n.

At 2 the sufficient margin is \(e_2\ge2t+4\) for \(t=v_2(w)\).
If it fails, then \(w\ge2^{\lceil(e_2-3)/2\rceil}\).
This lower bound exceeds n for every \(n\ge12\): for 12,13,14,15
the exponents \(e_2\) are 10,10,11,11, giving 16 in each case.
On increasing n by 4, the factorial valuation increases by at least 3
(two even numbers including a multiple of four), the displayed
ceiling increases by at least 1, and doubling a bound greater than n
gives a bound greater than \(n+4\). Induction in the four residue
classes proves the assertion. Thus the dyadic margin holds too.

Polynomial congruence preservation and the unit-square criteria
now prove the sufficient assertion, exactly as in R1.14 but
without fixing H while n varies. For the displayed sharp affine
probe its slope is a unit at \(q_n\), while \(t_{q_n}=1\) and
\(e_{q_n}\le2\); R1.18 supplies actual congruence witnesses.
Since \(|H(\pm1)|\le\|H\|_1\), any norm below \(q_n^2\)
forces both roots below q_n. The sharp affine probe has positive
coefficients of sum \(q_n^2\), proving the minimum.

**R1.10 consequence.** For integers \(a\ge2\) consider
\(H_a(X)=a^2+2aX+1\). Its endpoint roots are \(a+1,a-1\).
Every probe with \(2\le a\le q_n-2\) passes universally.
At \(a=q_n-1\), the slope \(2(q_n-1)\) is a unit at q_n,
and the endpoint root \(a+1=q_n\) has valuation 1. The
criterion in R1.18 fails at q_n. Therefore this is the exact
largest contiguous initial interval of universally passing probes,
not a claim that all later a fail. It proves and strengthens the
written R1.10 interval \(2\le a\le\lfloor n/3\rfloor-1\)
for \(n\ge24\), since \(q_n\ge\lfloor n/3\rfloor+1\).
The R1.10 registry status is not promoted without independent review.

More generally for H_a, at an odd prime dividing \(a^2-1\) the slope
is a unit, so exactly the odd-prime endpoint margins are required.
For even a, both endpoint roots are odd, and the dyadic condition
is automatic because the slope is divisible by 4 and \(e_2\ge3\).
For odd a the slope has valuation 1; the exact dyadic condition
is \(e_2\ge2\max(v_2(a-1),v_2(a+1))+3\).
These are individual-index tests; there may be isolated passes
beyond the first failure.

Multiplying H by any integer polynomial square preserves the
sufficient conclusion, regardless of how that square factor
depends on n. For probes with endpoint zeros one may first strip
the two even endpoint factors when such a factorization is
available, then apply the bound to the residual H; this norm bound
is for H, not for the unstripped polynomial.

### R1.20 A finite-precision criterion for arbitrary polynomial probes

**Plain statement.** For a fixed individual n and prime \(p\le n\),
a polynomial square test on every factorial-congruence candidate
can be decided using a finite modulus, even for probes varying with n.
The precision bound uses only the valuation of an integer Bézout
constant of the square-free part and the factorial valuation.

If \(F=0\) the answer is yes. Otherwise factor in \(\mathbb Z[X]\)
as \(F=S^2 D\), where D is nonzero and has no repeated irreducible
factor in \(\mathbb Q[X]\); absorb the signed content into D.
For constant D the answer is simply whether D is a square in
\(\mathbb Z_p\). For nonconstant D, choose integer polynomials
U,V and a nonzero integer C satisfying
\[
 U D+V D'=C.
\]
They exist by the Euclidean algorithm over \(\mathbb Q[X]\), since
D is square-free; clear denominators. A nonzero resultant of
D and D' is one possible constant. Put \(e=v_p(n!)\),
\(r=v_p(C)\), and
\[
 k=\max(e,r+1),\quad M=k+r+2,\quad K=k+r+4.
\]
Then the universal local predicate for F at p is equivalent to
\[
 \forall x\bmod p^K,\quad x^2\equiv1\pmod{p^e}
 \ \Longrightarrow\
 D(x)\text{ is a square modulo }p^K.
\]
This is an exact finite decision, not necessarily an efficient
enumeration. It applies also at n=2,3; the proof uses the full
congruence modulo \(p^e\) rather than the two-ball formula.

**Proof.** The factorization exists by factoring the primitive part
over the integers (Gauss's lemma) and removing the even
multiplicities. D may have nontrivial content. Away from the
finite zero set of S, F is square in \(\mathbb Q_p\) iff D is;
integral values square in \(\mathbb Q_p\) have roots in
\(\mathbb Z_p\). Every residue satisfying the displayed constraint
extends by CRT to arbitrarily large integer candidates avoiding
these zeros. If F always passes, their D values are local squares,
so every tested residue is square modulo \(p^K\).

For sufficiency, suppose the finite test passes. For any integer x
satisfying \(x^2\equiv1\bmod p^e\), if \(v_p(D(x))<M\),
a nonsquare is detected modulo \(p^K\). Indeed at worst the
dyadic unit obstruction needs valuation plus 3 digits, which is
at most \(M+2=K\); odd valuation needs only valuation plus 1.
Now suppose \(v_p(D(x))\ge M\), allowing D(x)=0. Evaluate
the Bézout identity: since \(M>r\), \(v_p(D'(x))=h\le r\).
Choose \(j\in\{k,k+1\}\) so that \(j+h\) is odd. Then
\(j\ge e,\ j>h,\ j+h\le M-1\).
Taylor expansion of the integer polynomial gives an integer T with
\[
 D(x+p^j)=D(x)+p^j D'(x)+p^{2j}T.
\]
The middle summand has valuation \(j+h\), strictly smaller than
the other two. Thus the new value has odd valuation \(j+h\)
and is not square even modulo \(p^K\). Yet the new input is
congruent to x modulo \(p^e\), so it was tested. Contradiction.
The passing finite test therefore implies all D values are local
squares, and multiplying by S(x)^2 proves the assertion for F.

The same argument provides witnesses: if a residue has valuation at
least M, one of the two explicitly prescribed shifts produces a
finite nonsquare certificate. The use of D rather than F is
essential: repeated factors can conceal obstructions at a fixed
precision. The constant-case reduction does not require a Bézout
identity. One may enumerate only admissible residue classes, and
prune by a valuation/unit obstruction that is already determined
at a lower precision. No complexity or optimality claim is made.

### R1.21 Local solvability of coupled polynomial systems

**Plain statement.** Let \(P=(P_1,\ldots,P_d)\) be a fixed system of
d integer polynomials in \(X,Y_1,\ldots,Y_d\), with \(d\ge1\).
Suppose at each endpoint \(s=\pm1\) there is an integer vector
\(b_s\in\mathbb Z^d\) with \(P(s,b_s)=0\) and with nonzero integer
\(\Delta_s=\det(\partial P_i/\partial Y_j)(s,b_s)\).
For every sufficiently large n and every factorial-congruence
candidate m, the coupled equations \(P(m,Y)=0\) have a solution
in \(\mathbb Z_p^d\) at every prime \(p\le n\).
An effective sufficient cutoff, for n≥4, is obtained with
\(t_p=\max_s v_p(\Delta_s)\) by
\[
 e_p\ge2t_p+1\ (p\text{ odd dividing }\Delta_1\Delta_{-1}),
 \qquad e_2\ge2t_2+2 .
\]
At other odd primes \(e_p\ge1\) suffices. This handles genuine
couplings, not only independent square tests.

**Proof.** Fix a relevant prime and choose the endpoint s whose
ball contains m. Put \(t=v_p(\Delta_s)\). The inequalities give
\(v_p(m-s)\ge2t+1\), where the condition at 2 accounts for the
one lost digit. Polynomial congruence preservation gives
\(P(m,b_s)\in p^{2t+1}\mathbb Z_p^d\), and the determinant at
\((m,b_s)\) still has valuation t. Write \(J(Y)\) for the
Jacobian in the Y variables at m. Starting at \(Y=b_s\), if
the residual belongs to \(p^\ell\mathbb Z_p^d\), \(\ell\ge2t+1\),
and the determinant has valuation t, take the Newton correction
\(\delta=-J(Y)^{-1}P(m,Y)\). The adjugate formula gives
\(\delta\in p^{\ell-t}\mathbb Z_p^d\). Taylor expansion has
remainder in \(p^{2(\ell-t)}\mathbb Z_p^d\), hence the new
residual valuation is at least \(2(\ell-t)\ge\ell+1\).
The determinant changes by a multiple of \(p^{\ell-t}\),
whose valuation is greater than t, so its valuation stays t.
Induct, increasing the residual valuation without bound.
The corrections tend to zero p-adically, their sum converges in
\(\mathbb Z_p^d\), and polynomial continuity gives a solution.
All cutoffs exist by growth of each fixed factorial valuation.

A necessary condition for eventual universal solvability of a
fixed system in integral p-adic coordinates is that each endpoint
fiber have a solution in \(\mathbb Z_p^d\) for every prime p.
Indeed fix p and s, let \(n\to\infty\) and take \(m=s+n!\);
these are positive congruence candidates for all large n and
converge to s in \(\mathbb Z_p\). Choose solutions for each n.
Compactness of the finite product \(\mathbb Z_p^d\) gives a
convergent subsequence; continuity supplies the endpoint solution.
This necessary condition alone is not sufficient: \(Y^2=X-1\)
has an endpoint obstruction at -1, but even a system with both
endpoint fibers soluble, \(Y^2=X^2-1\), fails by R1.15 because
both zeros are simple. Nonsingularity is sufficient, not necessary:
\(Y^2=(X-1)^2\) has singular endpoint at 1 and is always soluble.

For example \(Y^2+(X^2-1)Z=1,\ Z^2+(X^2-1)Y=1\)
has the endpoint vector (1,1) and determinant 4 at either sign.
It passes the joint local system at all \(n\ge8\) by the
criterion (indeed \(v_2(8!)=7\ge6\)). This is not a claim of
integer solvability, nor a claim that arbitrary extra overdetermined
equations follow from separate local square roots. The theorem only
covers the specified square system (or a square subsystem when
solutions of it are separately shown to satisfy the other equations).
The Newton proof is included to avoid an unverified appeal to a
multivariate Hensel theorem.

### R1.22 Finite affine replay

The exact affine criterion was compared with direct finite-residue
enumeration for every \(4\le n\le24\), every \(1\le v\le u\le25\)
with equal parity (including constant probes), and every prime \(p\le n\).
Negative slopes follow by reflection; they were not separately scanned.
Method A uses Legendre valuations and the inequalities in R1.18.
Method B computes n! as a BigInt, divides by p to obtain the
valuation, enumerates admissible projected root residues, and builds
the complete square-residue set at the selected precision.
The arithmetic implementations share the parameter grid and primality
list, but method B does not use the affine-image inequality.
With \(t=\max(v_p(u),v_p(v))\), it tests modulo \(p^{2t+2}\)
at odd p, and \(2^{2t+3}\) at 2. These precisions expose all
the image-ball counterexamples from R1.18: an odd valuation
\(2t+1\) is seen one digit further, and a dyadic bad unit at
valuation \(2t\) is seen three digits further.
Projection of the full factorial-root residue set is exact:
if the factorial valuation exceeds the chosen precision, enumerate
through one extra digit and project; the two local root-ball
descriptions above justify this truncation. Number arithmetic
is checked for safe integer range; the factorial itself is BigInt.

The methods agree on all 20,618 prime-level decisions, 3,549
index/affine pairs (including 1,638 with both roots even),
5,269,324 evaluated projected residues, 1,662 passing and
1,887 failing pairs. At each n=12,...,24 the smallest u in
the scanned failing pairs equals q_n, agreeing with R1.19.

Run from the repository root:

~~~sh
node scripts/unit_shift/affine_general_scan.mjs
~~~

Compare the printed JSON with
[the certificate](../docs/certificates/r1-affine-general.json).
The two methods run in one source file. This is finite evidence
only; the other proofs, in particular R1.20 and R1.21, do not
depend on the scan.

## Sources, review limits, and next work

The ordinary local square criteria were read during the preceding
run, recorded at L135. Bertrand's postulate was checked in
[Formal Book, Theorem 2.1](https://firsching.ch/FormalBook/blueprint/sect0002.html)
(the Lean-backed blueprint and theorem statement).
No quantitative prime distribution estimates or abc constants are used.
The mathematical statements do not claim novelty.

The exact affine criterion, sharp threshold, Bézout precision
bound, and coupled-system result were checked by the drafting model
for edge cases (constant and zero probes, common factors, dyadic
precision, CRT lifting, repeated polynomial factors, singular
endpoints). This is self-review, not an independent referee.
No independent subagent or pinned Lean build is available in this
execution environment. An algebraic Lean helper is saved as draft;
none of R1.18–R1.21 is formalized or assigned derived status.
See the [run record](../docs/research-R1-continuation-2026-12-09.md).

The sharp height result identifies the exact scale at which a
varying square-compatible probe can begin to discriminate
congruence candidates. The finite-precision result gives a decision
method for unrestricted individual probes. Neither theorem makes
the additional square condition necessary for actual Brown pairs.
To obtain a genuine exclusion one must derive that necessity, or
incorporate the exact cofactor 1, size, or primes beyond n. Coupled
systems with singular endpoints, non-square systems, and the
complexity of the finite-precision algorithm remain open directions.

## Further continuation

[Global squareclasses and exact-cofactor sharing graphs](R-global-shift-squareclasses.md) (R1.23–R1.28) derive exact smooth gcds, a global height/rank bound, matching bounds for the exact quotient, density-one full rank in a fixed residue class, and two-method finite checks. The new written proofs await independent review.
