# H3: finite reduction by several square-root gaps

This is a self-contained mathematical design note for
`research/H3-multistep-even-products`, prepared on 2026-12-10. It strengthens
the finite reduction in [H3.19](../../branches/H-even-products.md). The
arguments are unconditional: neither abc nor any announced research
hypothesis is used. Numerical classifications require the separate finite
certificates and their independent verification. The written arguments in
this note are not, by themselves, a Lean verification.

## 1. Setup

For a fixed even length, let

\[
F(a)=\prod_{i=0}^{k-1}(a+i)+1,\qquad
D^2F(a)=Z(a)^2-B(a),
\]

where \(D\ge1\), \(Z=\sum_{i=0}^{m}z_iX^i\) has positive integer
coefficients, and \(B=\sum_{i=0}^{m-1}b_iX^i\) has nonnegative integer
coefficients and is not zero. Thus \(Z(a),B(a)>0\) for every integer
\(a\ge1\). These are hypotheses to be checked for each length, not claims
about all even lengths.

If \(F(a)=y^2\), put

\[
q=D|y|,\qquad j=Z(a)-q.
\]

The identity and \(B(a)>0\) imply \(0\le q<Z(a)\), so \(j\) is a
positive integer. Necessarily

\[
j\equiv Z(a)\pmod D,
\qquad H_j(a):=2jZ(a)-j^2-B(a)=0.                 \tag{1}
\]

Conversely, if an integer \(a\ge1\), integer \(j>0\), and integer \(y\)
satisfy \(Z(a)-j=Dy\) and \(H_j(a)=0\), the original identity gives
\(F(a)=y^2\). The sign of \(y\) is immaterial. For exclusion it is enough
to use the necessary direction of (1).

## 2. Several gaps replace a very long prefix

Define the integer

\[
C=\max_{0\le i<m}\left\lceil\frac{b_i}{2z_{i+1}}\right\rceil.
\]

**Finite reduction.** Let \(J\) be a positive integer with \(J<2z_0\),
and put \(A=\max(1,\lceil C/J\rceil)\). Every positive integer solution
of \(F(a)=y^2\) lies in at least one of the following finite checks:

1. a start \(1\le a<A\);
2. a gap \(1\le j<J\) satisfying (1), for a start \(a\ge A\).

**Proof.** For \(a\ge A\), each \(2Ja z_{i+1}-b_i\) is nonnegative.
Consequently

\[
\begin{aligned}
H_J(a)
 &=J(2z_0-J)+\sum_{i=0}^{m-1}a^i(2Ja z_{i+1}-b_i)\\
 &>0.                                                       \tag{2}
\end{aligned}
\]

If \(Z(a)<J\), then \(j=Z(a)-q\le Z(a)<J\) immediately. If
\(Z(a)\ge J\), the identity and (2) give

\[
q^2=D^2F(a)>(Z(a)-J)^2.
\]

Both \(q\) and \(Z(a)-J\) are nonnegative, so \(q>Z(a)-J\), again
yielding \(j<J\). This includes the endpoint \(aJ=C\); strictness comes
from \(J(2z_0-J)>0\). No additional assumption \(Z(A)\ge J\) is needed.

The more general version replaces the coefficient shortcut by an exact
certificate that \(H_J(a)>0\) for every \(a\ge A\). For example, all
coefficients of \(H_J(A+X)\) can be nonnegative with positive constant
coefficient. This version only requires \(J>0\), not \(J<2z_0\).

The two finite domains are exactly \([1,A)\) for starts and \([1,J)\)
for gaps. Using a closed gap interval \([1,J]\) is safe but unnecessary;
using a prefix that omits \(A-1\) is not safe.

## 3. A modular sieve on the gap

For any integer modulus \(p\ge2\), define the finite set

\[
S_p=\{Z(u)-Dv\bmod p:
          0\le u,v<p,\ v^2\equiv F(u)\pmod p\}.
\]

Every genuine gap \(j\) lies in \(S_p\) modulo \(p\). Indeed, reduce
\(a\) and \(|y|\) modulo \(p\) in the definition. Thus

\[
j\bmod p\notin S_p
\quad\Longrightarrow\quad
\text{no integer solution can have this gap }j.              \tag{3}
\]

Neither primality nor \(\gcd(D,p)=1\) is needed for soundness. Primes are
convenient for fast construction and for independent quadratic-residue
tests. The sieve may keep roots of (1) that do not correspond to squares;
this is harmless because it only removes gaps when (3) gives an exact
obstruction. If every \(1\le j<J\) is removed, the whole large-start tail
is excluded without solving an individual polynomial equation.

If some gaps survive, the next sections give exact ways to finish them.
An estimated survivor density must never substitute for complete coverage.

## 4. A unique real root when a ratio certificate holds

Assume that

\[
B'(a)Z(a)-B(a)Z'(a)\le0\qquad(a>0).                         \tag{4}
\]

This inequality has a simple sufficient certificate: all coefficients of
the displayed polynomial are nonpositive. Since \(Z'(a)>0\), for each
\(j>0\),

\[
\frac{d}{da}\frac{B(a)+j^2}{Z(a)}
=\frac{B'Z-BZ'-j^2Z'}{Z^2}<0.
\]

Therefore \(H_j(a)/Z(a)=2j-(B(a)+j^2)/Z(a)\) is strictly increasing.
There is at most one positive real root of \(H_j\), hence at most one
positive integer root. Exact sign evaluations and binary search can isolate
the root without factoring the polynomial. The sufficient coefficient test
was checked during design for lengths 6, 10, 14, 18, 22, 26, and 30; the
committed computational certificate must recheck any instance it uses.

## 5. A half-unit bracket for the start

For \(k\equiv2\pmod4\), centering at
\(t=a+(k-1)/2\) reveals the symmetry of the product. Let

\[
g(a)=Z(a)-D\sqrt{F(a)},\qquad
\lambda=\frac{b_{m-1}}{2z_m}>0.
\]

The coefficient definition of \(\lambda\) is used only for the listed
instances below, where \(B\) has degree exactly \(m-1\). It should not
be silently used when the leading coefficient vanishes.

Here is a general, exactly checkable bracket criterion. Let \(h>1/2\)
be rational and put \(t=a+h\), \(s=a+h-1/2\). Suppose that for all
\(a\ge L\),

\[
\begin{aligned}
tZ-\lambda&>0,\\
L_0(a):=t^2B-2\lambda tZ+\lambda^2&>0,\\
U_0(a):=2\lambda sZ-\lambda^2-s^2B&>0.       \tag{5}
\end{aligned}
\]

Then

\[
\frac{\lambda}{a+h}<g(a)<\frac{\lambda}{a+h-1/2}
\qquad(a\ge L).                                             \tag{6}
\]

**Proof of the lower bound.** The first inequality in (5) ensures
\(Z-\lambda/t>0\). The second rearranges to

\[
Z^2-B<(Z-\lambda/t)^2.
\]

Both square roots are nonnegative, so
\(D\sqrt F<Z-\lambda/t\), giving the lower bound in (6).

**Proof of the upper bound.** If \(Z-\lambda/s<0\), the bound follows
from \(g\le Z<\lambda/s\). Otherwise the third inequality gives

\[
Z^2-B>(Z-\lambda/s)^2,
\]

and taking nonnegative square roots gives the strict upper bound. The
case \(Z-\lambda/s=0\) is also covered by the strict displayed inequality.

If \(F(a)=y^2\), then \(j=g(a)\) is an integer. Rearranging (6) gives

\[
\boxed{\frac{\lambda}{j}-h<a<
       \frac{\lambda}{j}-h+\frac12.}                         \tag{7}
\]

Thus each gap has at most one integer candidate,

\[
a_j=\left\lfloor\frac{\lambda}{j}-h\right\rfloor+1,
\]

and this candidate must pass the strict upper bound in (7). It must also
satisfy \(a_j\ge L\), the desired start range, and (1). All these checks
are integer comparisons after clearing positive denominators. Floating-point
evaluation is unnecessary and unsuitable near the strict endpoints.

### Exact design calculations

The following values were obtained using the repository's exact rational
square-root polynomial generator. For each row, the three polynomials in
(5), with \(h=(k-1)/2\), have strictly positive constant coefficients and
nonnegative other coefficients after substituting \(a=L+X\). Multiplying
by a common positive denominator gives integer coefficient certificates.
These are design results to be independently reproduced, not a claim that
the complete original equation has been checked.

| Length | \(\lambda\) | Sufficient \(L\) |
| ---: | ---: | ---: |
| 6 | \(189/8\) | 8 |
| 10 | \(81125/4\) | 33 |
| 14 | \(329711837/16\) | 73 |
| 18 | \(612477216639/4\) | 128 |
| 22 | \(3619363882777049/8\) | 199 |
| 26 | \(15590803771604789325/4\) | 286 |
| 30 | \(737943851349161748028125/32\) | 390 |
| 34 | \(5742258252611410374980500475/4\) | 509 |
| 38 | \(113724642265990050829868296476371/8\) | 644 |

For example, at length 22 the inequality is exactly

\[
\frac{3619363882777049}{8a+84}
<g(a)<
\frac{3619363882777049}{8a+80}
\qquad(a\ge199).
\]

The half-unit interval in (7) is substantially stronger than a numerical
approximation to the root, because it gives an exhaustive candidate rule.

## 6. A power-of-two inverse table

Suppose \(D=2^e\), \(e\ge1\), and the integer coefficients of \(Z\)
satisfy

\[
z_0\text{ odd},\quad z_1\equiv2\pmod4,\quad
z_i\equiv0\pmod4\ (i\ge2).
\]

Then \(V(X)=(Z(X)-z_0)/2\) is an integer polynomial whose linear
coefficient is odd and whose higher coefficients are even. It induces a
bijection on \(\mathbb Z/2^r\mathbb Z\) for every \(r\ge0\).

To prove this, it is a bijection modulo two. For \(r\ge1\), the two lifts
of a residue are \(x\) and \(x+2^r\), and

\[
V(x+2^r)\equiv V(x)+2^rV'(x)\equiv V(x)+2^r\pmod{2^{r+1}},
\]

because \(V'(x)\) is odd. Each target lift therefore has exactly one
preimage lift, proving the claim inductively.

Consequently, \(Z(a)\equiv j\pmod D\) is impossible for even \(j\).
For each odd \(j\), it specifies exactly one residue of \(a\) modulo
\(D/2\). An inverse table of size \(D/2\) can reject a candidate from
(7) with one exact lookup. The coefficient conditions are satisfied by the
design polynomials for lengths 18, 22, and 26. The table size at length 22
is 262,144, and at length 26 it is 4,194,304.

The expectation that few candidates survive this lookup is only a performance
heuristic. Every accepted candidate still requires an exact equation check;
every rejected candidate is excluded by a proved congruence condition.

## 7. Verification obligations and scope

A complete classification using this design must preserve these components:

1. The exact identity \(D^2F=Z^2-B\), including the \(+1\) in \(F\).
2. The signs and coefficient assumptions used for the chosen reduction.
3. The exact integers \(A,J\), and complete prefix and gap coverage.
4. Independent construction of each modular obstruction table.
5. Exact checking of every survivor, using either (1) with the divisibility
   condition or a direct integer square-root test of \(F(a)\).
6. Positive controls at length 6, where \((a,y)=(2,71)\), and explicit
   rejection or separate handling of length 4, which is an identically
   square polynomial.
7. Rejection tests for altered polynomial coefficients, incomplete ranges,
   and invalid candidate brackets.

This remains a fixed-length classification. Even a classification of many
new even lengths does not settle the Brocard conjecture, where the length
itself is unbounded and the start is fixed at one.
