# Combining internal and positive-only external Brown character equations

Date: 2026-12-11. Base: 032e399e208e48affb2fa2dcf7a24856374ce21d,
verified live tip of research/chatgpt-brown-packing-20261210-r4.
Unconditional written proof candidate, author-checked, independent review
pending. The earlier external-only theorem supplies the fixed-index
Galois distribution. The internal part is explicitly a reconstruction
of the necessary squareclass tests already discussed in B5.1/B5.7 and
N4.36-N4.39; the new part is joining these with the external system,
quantifying certificate compression and measuring the resulting sieve.
The earlier literature and proof notes are not replaced.

## 1. A common coordinate convention

Let n>=4, F=n!, T=F/4, D=sf(F)=sf(T).
Here sf is the positive squarefree kernel. A Brown solution with m>0
gives a=(m-1)/2, b=a+1, ab=T. They are positive and coprime. Write

    b=d v^2, a=(D/d) u^2, d|D.

For each prime p|D let e_p be the bit indicating p|d. The unknown e
is in F_2^r, where r=omega(D). There is no arbitrary sign of b-a:
it is +1. The orientation d=sf(b) is important for BOTH the internal
and external constraints.

For odd p<=n set l_p(q)=[(q/p)=-1] for q|D, q!=p; set l_p(p)=0 if
p occurs. Here (./p) is the Legendre symbol. Let L_p be the linear
form with these coefficients and set c_p=L_p(1)+[(-1/p)=-1].

* If p|D, the entire p-block lies in a if e_p=0, in b if e_p=1,
  since the exponent in T is odd. The first case requires b=1 mod p
  and therefore (d/p)=+1, i.e. L_p(e)=0. The second requires a=-1
  mod p, so (-D/d / p)=+1, equivalently L_p(e)=c_p.
  Both cases give the homogeneous row L_p(e)+c_p e_p=0.
* If p does not divide D, p has positive even valuation in T
  (p is odd and p<=n). It belongs to one of the two factors, but
  e does not identify which. The conditions are either (d/p)=+1
  or (-D/d / p)=+1. Both symbols are nonzero and their product is
  (-D/p). If that product is +1, both cases require L_p(e)=0.
  If it is -1 the disjunction is automatic and imposes no row.

The statements are necessary squareclass tests, not sufficient for
positive integers a,b at the exact height. The rows in each case
are exactly equivalent to the corresponding displayed tests with
the side of an even-valuation prime left existential.

### Dyadic rows

For n>=8, 8|T. Exactly one of a,b is even; if b is odd then b=1 mod 8,
and if a is odd then a=-1 mod 8. Write D_o,d_o for their odd parts
(i.e. of D,d). Odd squares are 1 mod 8, and each odd unit is its
own inverse mod 8. Thus b odd implies d_o=1 mod 8; b even implies
D_o/d_o=-1 mod 8, equivalently d_o=-D_o mod 8.

The group of odd units mod 8 is C_2 x C_2. Use the two bits recording
the characters (-1/u) and (2/u) for odd u. Let U(e),V(e) be the
corresponding linear forms on the odd prime coordinates of e; let
c=(U(1)+1,V(1)) be the two bits of -D_o. If D is even, the dyadic
side is identified by e_2 (odd valuation) and the two linear rows
are (U(e),V(e))=c e_2. If D is odd, either side is possible and
(U(e),V(e)) must belong to span(c) over F_2. For c=0 impose both
rows; otherwise the one row c_2 U+c_1 V=0 suffices (subscripts of c
here refer to its two character bits, not prime coordinates).
For n<8 omit these rows entirely. This is safe even if stronger
low-depth dyadic conditions exist there.

Together all internal rows are a homogeneous matrix M_n on F_2^r.
Define U_n=ker M_n, k_n=dim U_n. A genuine Brown allocation belongs
to U_n. In particular if k_n=0 then d=1 and b is a square.
The zero vector always satisfies the internal equations, so these
projected rows alone do not prove nonsquareness by inconsistency.

## 2. External rows on the restricted space

As in the previous note docs/research/brown-positive-external-prime-sieve.md,
take only primes q>n with ( (F+1)/q )=1 and (-F/q)=1.
For either t with t^2=F+1 mod q the label
lambda_q=(2(t+1)/q) is sign independent. Define row a_q by
(a_q)_p=[(p/q)=-1], p|D; define b_q=[lambda_q=-1].
The necessary external constraint is a_q dot e=b_q.

Restrict all external linear forms to U_n. The joint test is
inconsistent exactly when these restrictions are inconsistent
on that k_n-dimensional space. By choosing independent rows until
the first conflict and expressing the last row in that basis,
a contradiction can be certified with <=k_n+1 external rows.
Combining with a basis of M_n of size r-k_n yields a certificate
with <=r+1 total original rows. Certificates can be verified by
XOR: the coefficient rows sum to zero, the right-hand sides sum to
one. The internal rows have RHS zero and need no modular square
root of F+1. This gives a sound certificate even if every external
prime individually sees a nonzero quadratic residue F+1.

### Exact one-row density at fixed nonsquare F+1

The previous positive-only note proves that, at any fixed nonsquare
F+1, the eligible primes have density 1/4; conditional on eligibility,
(a_q,b_q) is uniform on F_2^r x F_2. The hypotheses here are the same:
F and F+1 are coprime, and F+1 has a nontrivial squarefree kernel
with support disjoint from D; the D4 splitting field of
X^4-4X^2-4F has its final square-root sign independent of the full
multiquadratic field. This is a fixed-n Chebotarev statement.

Restriction from (F_2^r)^* onto U_n^* is surjective, with equally
sized fibers. An individual eligible external row contradicts every
e in U_n exactly when its restriction vanishes and b_q=1.
Hence the unconditional prime density of these one-external-row
certificates is exactly

    2^(-k_n-3).

For k_n=0 this is 1/8, not the exponentially small 2^(-r-3)
density for a one-row certificate without internal constraints.
More generally, after any finite consistent collection of external
rows the remaining allocations form a nonempty affine space e0+V
of dimension k'. An additional row contradicts that entire space
iff it vanishes on V and its RHS disagrees with a_q dot e0.
Uniformity gives the same density 2^(-k'-3). This does not claim
independence of consecutive prime values or of varying factorial
indices. No such certificate can occur at a true Brown index.

## 3. Exact example: n=15

Here D=2*5*11*13. In coordinate order (2,5,11,13), the internal row
at p=5 has support {2,13}, and the row at p=13 has support
{2,5,11,13}; both have RHS zero. Their XOR forces e_5+e_11=0.

At q=17, F=15! is 1 mod 17, so F+1=2 is a nonzero square (t=6
works) and -F=-1 is a square. The symbols of 2 and 13 are positive,
of 5 and 11 negative, while (2(t+1)/17)=(14/17)=-1.
The external row forces e_5+e_11=1. XOR of the three rows is a
contradiction. The ordinary first negative witness is q=37
(checked in the scan), but this joint certificate stops at q=17.
This is a new certificate for a known nonsolution, not a new
classification of an index beyond the previous finite search range.

## 4. Finite diagnostic results

Two arithmetic modes in scripts/analysis/internal_external_sieve.py
were run for n=4..1000, external prime cap 10000. Both gave the same
semantic hash and the same certificate lists. Mode a uses Euler's
criterion, precomputed bitset rows, Legendre exponent parity, direct
factorial residues, Tonelli-Shanks and high-bit elimination.
Mode b uses explicit per-row Jacobi coefficients, direct factorial
factorization, Wilson complementary products, exponentiation in the
quadratic residue algebra without finding a square root, and low-bit
elimination. The modes share the general sieve structure and proof
tracking; they are two arithmetic paths, not independently written
programs or independent AI referees. The direct integer square
control is not used to construct any certificate.

For each certificate the code tracks original rows and checks
zero coefficient XOR and RHS one, with <=r+1 total rows and <=k_n+1
external rows. A separate exact diagnostic exhaustively compares
all 47,536 squarefree allocations at 4<=n<=60 to direct tests of
the Legendre-symbol side alternatives and odd residues modulo 8.
This verifies the matrix reduction on that domain, rather than only
comparing the two row implementations. The diagnostic also checks
the separate repeated-root proof's stable prime bands and weighted
collision inequalities on finite synthetic inputs.

Results:
* All 994 nonsolutions in this range have a combined certificate.
  The three known squares remain consistent.
* Internal dimension zero at 975 of the 997 indices, one at the other
  22; no larger dimension found. The last nonzero dimension is at
  n=474. This is consistent with the earlier B5.9 observation;
  it is not an eventual rank theorem.
* 985 nonsolutions have a certificate using one external prime,
  the remaining nine use two. The maximum total certificate size
  is 65 rows. The number of internal rows needed is not zero merely
  because k_n=0.
* The combined conflict occurs strictly earlier than the ordinary
  first negative prime at 201 nonsolutions, later at 793 (never tied,
  since external conflict primes have positive symbol).
* The combined conflict occurs earlier than the external-only conflict
  at 993 nonsolutions and at the same prime at the remaining one.
  Comparison uses the previous round's exact scan on this same range.
* Largest conflict prime 1289, at n=804. Largest offset q-n=500,
  at n=687 (q=1187). Mean offset about 50.598 versus 11.195 for
  ordinary first negative witnesses. This is an improvement in the
  external-prime horizon on some indices, NOT an overall runtime
  advantage (internal matrix construction has a substantial cost).
  No bound on larger indices follows.

See docs/data/brown-internal-external-summary.json for the actual
hashes, counts and replay commands. All computations ran locally
in Python 3.13.5. No finite computation has been promoted to the
project's computed status; independent replay by a separate reviewer
remains pending.

## 5. What would close the next implication?

The finite rank behavior points to an exact missing result:
prove U_n=0 for all sufficiently large n, or bound the number of
indices with nonzero U_n much more strongly. This would restrict
large Brown indices to the upper-square quartic, and allow the
loglog-saving counting result in the companion manuscript. Even that
would NOT prove finiteness, since the restricted counting bound is
unbounded. The stronger pointwise goal remains a uniform contradiction
from the actual factorial support and the external character labels,
without assuming nonsquareness of F+1. The fixed-index Chebotarev
density starts with nonsquareness and cannot be used circularly.
In particular no assumption that the first 1000 indices represent
the tail is made.

The live base ref and the sibling r3 continuation were inspected.
Other refs and main are unchanged. Independent research agents,
authenticated shell checkout, the workspace checker and pinned
Lean/Lake are unavailable in this continuation session.
The two new manuscripts are unregistered drafts; no claims.sql,
generated index, or existing Lean import/audit change is made.
No new independent mathematical review, priority claim, search
coverage beyond known finite bounds, or formalization is asserted.
