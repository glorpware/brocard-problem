# Distance-three Brown pairs: exact common divisors and a fixed cubic field

**AI mathematical work pending independent review.** Author/model:
gpt-6-pro-web. Date: 13 December 2026.

The Brocard–Ramanujan conjecture remains open. This manuscript narrows the
**noncoprime-root alternative for two Brown indices at distance three**.
It does not exclude the coprime-root alternative, a new individual index,
or an isolated fourth Brown index. No literature-priority claim is made.

The new project deductions are an exact common-divisor classification, an
elementary separation theorem for large prime-square divisors of
\(T^3-T-1\), and an explicit bounded-coordinate descent in the fixed cubic
field of discriminant \(-23\). A published large-square-divisor estimate
places all collision candidates in a set with a power-saving count.

No abc, GRH, announced result, finite Brocard search, Lean, research code,
experiment, numerical enumeration or counterexample search is used.

## 0. Reservation, method and coordination

- New-direction key: **gap-three-cubic-collision**.
- Branch: research/web-gap-three-cubic-collision.
- Sole edited manuscript: docs/research/web-gap-three-cubic-collision.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation commit:
  [438a650861a9856f7f3f9e4308634846ba70937c](https://github.com/glorpware/brocard-problem/commit/438a650861a9856f7f3f9e4308634846ba70937c).
- Reserved question: what exactly obstructs coprimality of the four-cell
  diagonal factors at distance three, and what does the cubic
  \(T^3-T-1\) add to that obstruction?
- Method: retain exact gcds and valuations; exploit the cubic size;
  prove a rational-approximation obstruction using integer denominators;
  descend the remaining square ideal in a fixed field; retain all
  coefficient equations and identify the missing factorial condition.

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on main, the PRO
integration guide, the proof tree, and the relevant pair, support and
obstacle manuscripts. The paths ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md referred to by the repository were
unavailable at the inspected local paths; their contents were not inferred.
The user's pure-mathematics and single-manuscript instructions govern this
work. Shared registries and indexes are unchanged.

All live research scopes and open PR/issue lists were inspected before
reservation. The eight research/pro-* branches had no commits ahead of
main and were already integrated. The divergent reservations concerned:

| Branch | Inspected scope |
|---|---|
| research/web-A6.109 | Continued-fraction returns and period bounds |
| research/web-E2.12 | Odd power-free heights and Shabat constructions |
| research/web-character-template-distance | Prime residue-class assignment templates |
| research/web-factorial-order-exponent | Quadratic-order exponents and local analytic tests |
| research/web-odd-kummer-rigidity | Factorial-polynomial Kummer relations |
| research/wilson-smooth-density-2026-12-13 | Wilson squareclasses, smooth gaps and power rank |

This manuscript's cubic common-divisor question is distinct. Main retained
the stated tip at the initialization, post-reservation and development
checks. The proposed branch and file were absent before creation. The
reservation was immediately committed remotely, its branch tip verified,
and reservations checked again. No competing scope or open PR was found.

At the terminal reservation check, two later branches had appeared:
research/web-R3.83 at b5d89c12781f51924e7951c2d7b1f5ac97752bff
(mixed factorial-prefix fibers), and
research/web-higher-intersection-determinants at
019f405a6a31581e0581d1933410193829e61c80
(higher intersections of prime-power assignments at several indices).
Their reservation manuscripts were read. Both explicitly acknowledge
this earlier reservation and retain distinct scopes. Open PR and issue
lists remained empty; main was unchanged.

The local labels GTC.1–GTC.8 below are not new entries in claims.sql.

## 1. Statements and the exact scope of the improvement

An integer \(n\) is Brown when \(n!+1\) is a positive integer square.
Suppose throughout the distance-three application that

\[
n\ge4,\qquad x^2=n!+1,\qquad y^2=(n+3)!+1,\qquad x,y>0.
\tag{1.1}
\]

Put

\[
F=n!,\quad R=(n+1)(n+2)(n+3),\quad t=n+2,\quad
f(T)=T^3-T-1,\quad g=\gcd(x,y).
\tag{1.2}
\]

Thus \(R-1=f(t)\). The following are unconditional implications.

### Theorem A: exact collision alternative

Either \(g=1\), or \(g=P\) for a single prime \(P>n+3\). In the second case,

\[
\boxed{
R-1=hP^2,\qquad
v_P(R-1)=2,\qquad
h=\gcd(F,R-1)\le n.
}
\tag{1.3}
\]

In particular, \(P\) is determined by \(n\) alone whenever this alternative
is possible. Moreover,

\[
\gcd(F+1,R-1)=P^2,\qquad
h\equiv5\pmod6,\qquad P\ne23.
\tag{1.4}
\]

For odd \(n\), the stronger congruence \(h\equiv23\pmod{24}\) holds.

Let \(U=(y-x)/2\) and \(V=(y+x)/2\). In the collision alternative,

\[
\boxed{
\gcd(U,V)=P,\quad v_P(U)=v_P(V)=1,\quad
\gcd(\operatorname{sf}(U),\operatorname{sf}(V))=P.
}
\tag{1.5}
\]

Neither \(U\) nor \(V\) is square. For the four-cell factors of C5.52,
\(\gcd(k,\ell)=g\). Thus all square-\(U\) or square-\(V\) alternatives in
C5.54–55 belong to the coprime-root case.

### Theorem B: a large square divisor cannot be too close to its input

For every integer \(t\ge2\) and prime \(P>t\) satisfying
\(P^2\mid f(t)\),

\[
\boxed{
P-t>\left(\frac{P^3}{27}\right)^{1/5}.
}
\tag{1.6}
\]

A supplementary elementary bound is

\[
4P\le3(P-t)^2-2.
\tag{1.7}
\]

Consequently, with \(c=3^{-3/5}\), every Brown collision satisfies

\[
\boxed{
h<
\frac{t}{(1+ct^{-2/5})^2}
<
t-2c\,t^{3/5}+3c^2t^{1/5}.
}
\tag{1.8}
\]

The estimate \(h\le n=t-2\) remains available simultaneously. The new
bound removes an additional upper interval of growing length from the
possible small quotient. This is an exact inequality, not an assertion
about a typical residue.

### Theorem C: bounded descent in one fixed cubic field

Let \(\alpha\) be the real root of \(f\), and let \(K=\mathbb Q(\alpha)\).
Every collision in Theorem A yields algebraic integers

\[
\gamma=a+b\alpha+c_0\alpha^2,\qquad
\beta=u+v\alpha+w\alpha^2
\]

such that

\[
\boxed{
t-\alpha=\beta\gamma^2,\qquad
N_{K/\mathbb Q}(\gamma)=P,\qquad
N_{K/\mathbb Q}(\beta)=h,
}
\tag{1.9}
\]

with

\[
\boxed{
|a|,|b|,|c_0|<4P^{1/3},\qquad
|u|,|v|,|w|<5h^{1/3}.
}
\tag{1.10}
\]

Section 6 gives all three coefficient equations. Keeping only the norm
identity loses two essential equations, whose right sides are \(-1\)
and \(0\).

### Theorem D: the candidate collision set is sparse

Define, without any Brown assumption,

\[
\mathcal E(X)=
\{6\le t\le X:\ \exists\text{ prime }P>t+1,\ P^2\mid f(t)\}.
\tag{1.11}
\]

There are constants \(C>0\) and \(\eta>0\), depending only on this fixed
polynomial, such that

\[
\boxed{\#\mathcal E(X)\le C X^{1-\eta}\qquad(X\ge2).}
\tag{1.12}
\]

This follows from the published cubic tail estimate [2,3];
Section 7 checks its hypotheses. No numerical constants are asserted.
It restricts possible starts without supplying pointwise exclusion
or improving the existing Brown-index count.

| Local label | Result | Inputs and evidence |
|---|---|---|
| GTC.1 | Exact gcd and common-prime bound for every gap | Elementary proof |
| GTC.2 | Distance-three prime-square quotient and intrinsic gcd | Elementary proof |
| GTC.3 | Four-cell gcd and nonsquare half-sum/half-difference | Elementary reproof of the needed C5.52 identities |
| GTC.4 | Prime-square separation (1.6)–(1.8) | Elementary integer/rational approximation |
| GTC.5 | Reversible bounded cubic descent | Classical ideal theory [1] plus explicit proofs |
| GTC.6 | Power-saving collision-candidate count | Published input [2], applied with hypotheses checked |
| GTC.7 | Exact recovery of a Brown collision from the remaining equations | Elementary equivalence |
| GTC.8 | Elliptic-twist interpretation and its variable-parameter limitation | Explicit substitution |

Every new deduction remains **AI-authored, pending independent review**.
The provenance of a classical theorem is distinct from the review status
of its application here.

## 2. A general theorem on shared prime divisors

### Proposition 2.1 (GTC.1)

Let \(n\ge4\) and \(r\ge1\), and suppose

\[
x^2=n!+1,\qquad y^2=(n+r)!+1.
\]

Write \(R_r=(n+r)!/n!\), \(F=n!\), and \(g=\gcd(x,y)\). Then

\[
\boxed{g^2=\gcd(F+1,R_r-1).}
\tag{2.1}
\]

Every prime divisor of \(g\) exceeds \(n+r\), and

\[
\boxed{\Omega(g)\le\left\lfloor\frac{r-1}{2}\right\rfloor.}
\tag{2.2}
\]

Here \(\Omega\) counts prime divisors with multiplicity and
\(\Omega(1)=0\).

**Proof.** The Euclidean algorithm gives

\[
\gcd(x^2,y^2)
=\gcd(F+1,R_rF+1)
=\gcd(F+1,R_r-1).
\]

The left side is \(g^2\), proving the exact identity.
A prime dividing \(y\) cannot divide \((n+r)!\), since
\(y^2=(n+r)!+1\). Hence every prime dividing \(g\) exceeds \(n+r\).

If \(g>1\), therefore,

\[
(n+r)^{2\Omega(g)}
<g^2\le R_r-1<(n+r)^r.
\]

Thus \(2\Omega(g)<r\), giving (2.2). For \(g=1\) the conclusion is
immediate. \(\square\)

This identifies a structural threshold. Gaps one and two force coprime
roots. Gaps three and four permit at most one common prime. At gap
three, the remaining quotient after removing its square is smaller
than the factorial index; that additional fact drives the next theorem.

### Proposition 2.2 (GTC.2)

Under (1.1), if \(g>1\), conclusions (1.3) and the gcd identity in (1.4)
hold.

**Proof.** Proposition 2.1 with \(r=3\) gives \(g=P>n+3\), prime, and

\[
P^2\mid R-1<(n+3)^3<P^3.
\]

Therefore \(v_P(R-1)=2\). Write \(R-1=hP^2\). Then

\[
h<
\frac{(n+1)(n+2)(n+3)}{(n+3)^2}
=n+\frac{2}{n+3}<n+1.
\]

Hence \(h\le n\), so \(h\mid F\). As \(P>n\), \(P\nmid F\). It follows
that \(\gcd(F,hP^2)=h\), proving the intrinsic formula for \(h\).
Equation (2.1) gives \(\gcd(F+1,R-1)=P^2\). \(\square\)

In fact the bound \(h\le n\), its divisibility \(h\mid n!\), and the
intrinsic gcd formula already hold for any prime \(P>n+3\) with
\(P^2\mid R-1\), without assuming (1.1). There can be at most one such
prime, since two distinct such squared primes would have product
greater than \((n+3)^4>R-1\).

Thus a candidate for the noncoprime case can be described intrinsically
by the requirement that

\[
\frac{R-1}{\gcd(n!,R-1)}
\]

be the square of a prime larger than \(n+3\). This criterion alone does
not imply that either factorial successor is square.

## 3. Four-cell factors, exact valuations and congruences

### 3.1 The needed four-cell identities

We rederive the algebra of C5.52 [R1]; it is not claimed as a new
construction. Put \(N=F/4\). Both roots are odd and

\[
\frac{x-1}{2}\frac{x+1}{2}=N,\qquad
\frac{y-1}{2}\frac{y+1}{2}=RN.
\]

Each pair consists of coprime consecutive integers. Allocate each full
prime-power block of \(N\) according to which member of each pair it
divides. This produces pairwise coprime positive \(A,B,C,D\), and
positive \(p,q\), such that

\[
\frac{x-1}{2}=AB,\quad \frac{x+1}{2}=CD,\quad
\frac{y-1}{2}=pAC,\quad \frac{y+1}{2}=qBD,\quad pq=R.
\tag{3.1}
\]

The letters \(p,q\) here are factors, not necessarily primes. In
particular \(ABCD=N\), and every cell divides \(F\). Define

\[
k=qD^2-pA^2,\qquad \ell=pC^2-qB^2.
\tag{3.2}
\]

From \(CD-AB=qBD-pAC=1\), direct multiplication gives

\[
kC=A+qD,\quad kB=pA+D,\quad
\ell D=pC-B,\quad \ell A=qB-C,\quad k\ell=R-1.
\tag{3.3}
\]

The first identity makes \(k>0\); then \(R>1\) gives \(\ell>0\).
For example, the product identity follows by subtracting
\((qBD)^2+(pAC)^2\) from \(R((CD)^2+(AB)^2)\), and using the two
consecutive-product identities above. Finally,

\[
U=\frac{y-x}{2}=\ell AD,\qquad
V=\frac{y+x}{2}=kBC.
\tag{3.4}
\]

### Proposition 3.1 (GTC.3)

With these definitions,

\[
\boxed{\gcd(k,\ell)=\gcd(U,V)=\gcd(x,y).}
\tag{3.5}
\]

In the noncoprime case, write \(k=Pk_0,\ \ell=P\ell_0\).
Then \(\gcd(k_0,\ell_0)=1,\ k_0\ell_0=h\), and (1.5) holds.

**Proof.** Divide \(x,y\) by their odd gcd \(g\). The resulting
coprime odd numbers have coprime half-sum and half-difference:
a common odd divisor would divide both numbers, while the two halves
have opposite parity. Thus \(\gcd(U,V)=g\).

The number \(g\) is coprime to \(F\), hence to all four cells.
Equations (3.4) imply \(g\mid k,\ell\). Conversely a common divisor
of \(k,\ell\) divides \(U,V\). This proves the exact gcd identity,
including its exponents.

If \(g=P\), then \(P^2\Vert k\ell\), so each of \(k,\ell\) has
\(P\)-valuation one. As \(P\) divides no cell, both \(U,V\) have
valuation one at \(P\). Their gcd is \(P\), which proves (1.5)
and excludes both squares. \(\square\)

The coprimality result C5.78 [R2] assumes
\(R\le(n/14)^2\). Here \(R\) has cubic size, so that result cannot
be imported by changing its parameter. Proposition 3.1 and (1.3)
supply an exact replacement for its common-divisor issue. They do
not import C5.78's separate conclusions about units.

### 3.2 The small quotient retains nontrivial residue information

For a collision prime \(P>n+3\), \(P^2\equiv1\pmod{24}\). Hence

\[
h\equiv f(n+2)\pmod{24}.
\tag{3.6}
\]

The product \(t(t-1)(t+1)\) is divisible by six, so

\[
h\equiv5\pmod6.
\tag{3.7}
\]

Thus \(h\ge5\), \(h\) is nonsquare, and some prime congruent to
two modulo three occurs in \(h\) to odd exponent.

For odd \(n\), \(t\) is odd and \(t^3-t\) is divisible by 24,
giving \(h\equiv23\pmod{24}\). For even \(n\), reduction gives

| \(n\bmod8\) | 0 | 2 | 4 | 6 |
|---|---|---|---|---|
| \(h\bmod24\) | 5 | 11 | 17 | 23 |

These are symbolic congruences, with no sampled inputs.

### 3.3 The ramified prime is excluded

Modulo 23,

\[
f(T)\equiv(T-10)^2(T-3).
\tag{3.8}
\]

If \(P=23\), then \(6\le t<P-1=22\). The only allowable root
representative is \(t=10\); the other is 3, outside this interval.
But \(f(10)=23\cdot43\) is not divisible by \(23^2\).
Therefore \(P\ne23\).

More generally the exact expansion

\[
f(10+23z)=23\cdot43+
23^2(13z+30z^2+23z^3)
\tag{3.9}
\]

shows that \(t\equiv10\pmod{23}\) always has
\(v_{23}(f(t))=1\). This is an algebraic treatment of the one
ramified prime, not a finite search.

## 4. An elementary separation theorem for the cubic

This section proves Theorem B without any Brown hypothesis or
analytic number theory. The auxiliary letters are local to this section.

### 4.1 Exact descent from divisibility by a square

Let \(t\ge2\), \(P>t\) be integers, and suppose \(P^2\mid f(t)\).
Set \(d=P-t\). Expansion gives

\[
f(P-d)=P^3-3dP^2+(3d^2-1)P-(d^3-d+1).
\tag{4.1}
\]

Consequently

\[
j=\frac{d^3-d+1}{P},\qquad
b=\frac{3d^2-1-j}{P}
\tag{4.2}
\]

are positive integers. Indeed \(d^3-d+1>0\); \(d=1\) would imply
\(P\mid1\), so \(d\ge2\). Since \(P>d\),

\[
0<j<d^2.
\tag{4.3}
\]

Divisibility by \(P^2\) in (4.1) gives the second integrality in
(4.2), and its numerator exceeds \(2d^2-1>0\).
Equivalently,

\[
bP^2-(3d^2-1)P+d^3-d+1=0,
\qquad
h=\frac{f(t)}{P^2}=P-3d+b.
\tag{4.4}
\]

Introduce

\[
H(z)=z(3d^2-1-z)-b(d^3-d+1).
\tag{4.5}
\]

Then \(H(j)=0\). On \(0\le z\le d^2\),

\[
H'(z)\ge d^2-1>0.
\tag{4.6}
\]

### 4.2 The first three auxiliary values

The following exact classification will be used only to obtain
\(b\ge4\) when \(P\) is prime.

If \(b=1\),

\[
H(d/3)=-\frac{(d-3)^2}{9}\le0,\qquad
H((d+1)/3)=\frac{8d^2+4d-13}{9}>0.
\]

Thus \(d/3\le j<(d+1)/3\). This interval contains an integer only
at its lower endpoint, when \(3\mid d\). Equality at the lower
endpoint requires \(d=3\). Then \(j=1,\ P=25,\ t=22\).
In particular this case is impossible for prime \(P\).

If \(b=2\),

\[
H(2d/3)=-\frac{4d^2-12d+18}{9}<0,\qquad
H((2d+1)/3)=\frac{5d^2+8d-22}{9}>0.
\]

It would follow that \(2d/3<j<(2d+1)/3\), an interval containing
no integer.

If \(b=3\),

\[
H(d)=-d^2+2d-3<0,\qquad H(d+1)=2d^2-5>0,
\]

which would force \(d<j<d+1\).

All comparison points lie in the interval of monotonicity (4.6);
the signs hold for every \(d\ge2\). Thus

\[
\boxed{P\text{ prime}\quad\Longrightarrow\quad b\ge4.}
\tag{4.7}
\]

This symbolic classification is not the result of enumerating
values of the original factorial equation.

From \(bP=3d^2-1-j\) and \(j\ge1\),

\[
4P\le3d^2-2.
\tag{4.8}
\]

In terms of \(t\), it gives

\[
d\ge\frac{2+\sqrt{12t+10}}3>\frac{2}{\sqrt3}\sqrt t.
\tag{4.9}
\]

### 4.3 A rational approximant with a fixed denominator

Suppose now that \(P\) is prime and \(d\le t/2\). Then \(P\ge3d\),
so

\[
j<d^2/3,\qquad 4\le b<d.
\tag{4.10}
\]

Put

\[
z_0=\frac{bd}{3}+\frac{b^2}{27}\in\frac1{27}\mathbb Z.
\tag{4.11}
\]

Direct expansion, using (4.5), gives the exact remainder

\[
729H(z_0)
=
18b(27-b^2)d-b^4-27b^2-729b.
\tag{4.12}
\]

This remainder is never zero for positive integral \(b,d\).
If it vanished, then

\[
18(27-b^2)d=b^3+27b+729>0,
\]

so \(b\le5\). Reduction modulo three gives \(3\mid b\), hence
\(b=3\). Substitution would give \(12d=31\), impossible.

Both \(j\) and \(z_0\) are nonnegative and less than \(10d^2/27\).
Throughout their intervening interval,

\[
H'(z)>\frac{61}{27}d^2-1>2d^2,
\]

where the last inequality uses \(d\ge2\). The mean value theorem
and (4.12) therefore give

\[
\begin{aligned}
0<|j-z_0|
&<
\frac{|H(z_0)|}{2d^2}\\
&\le
\frac{b}{3d}+\frac{b^3}{81d}
+\frac{b^2}{54d^2}
+\frac{b^4}{1458d^2}
+\frac{b}{2d^2}.
\end{aligned}
\tag{4.13}
\]

Assume for contradiction that \(d\ge b^3\). The last expression
is at most

\[
B(b)=\frac1{3b^2}+\frac1{81}
+\frac1{54b^4}+\frac1{1458b^2}+\frac1{2b^5}.
\tag{4.14}
\]

This decreases for \(b>0\). Since \(b\ge4\),

\[
B(b)\le B(4)
=
\frac1{48}+\frac1{81}+\frac1{13824}
+\frac1{23328}+\frac1{2048}
<\frac1{27}.
\tag{4.15}
\]

For a wholly rational verification, the last three summands are
less than \(1/1024\), whereas

\[
\frac1{27}-\frac1{48}-\frac1{81}
=\frac5{1296}>\frac1{1024}.
\]

Equations (4.13)–(4.15) contradict \(j\in\mathbb Z\) and
\(z_0\in(1/27)\mathbb Z\): their nonzero distance is at least
\(1/27\). We have proved

\[
d<b^3.
\tag{4.16}
\]

### 4.4 Proof of the separation theorem

In the range \(d\le t/2\), (4.2) and (4.16) yield

\[
d<b^3<\left(\frac{3d^2}{P}\right)^3,
\]

and therefore \(P^3<27d^5\).

In the complementary range \(d>t/2\), one has \(P=t+d<3d\).
Since \(P\ge3\),

\[
d>\frac P3\ge\left(\frac{P^3}{27}\right)^{1/5}.
\]

The last comparison is equivalent to \(P^2\ge9\). This proves
(1.6) in every case; (4.8) proves (1.7). \(\square\)

The mechanism is the fixed denominator in (4.11).
A putative short displacement makes a rational expression too
close to an integer. The exact remainder (4.12) rules out
equality; this is the step lost by a size estimate alone.

### 4.5 Consequence for the quotient

Let \(c=3^{-3/5}\). Since \(P>t\), (1.6) implies

\[
P>t+ct^{3/5}.
\]

Thus

\[
h=\frac{t^3-t-1}{P^2}
<
\frac{t}{(1+ct^{-2/5})^2}.
\]

For \(u>0\),

\[
(1+u)^{-2}<1-2u+3u^2,
\]

because multiplication by \((1+u)^2\) leaves the positive
remainder \(4u^3+3u^4\). This proves (1.8).

The primality hypothesis in Theorem B has been used explicitly
in excluding \(b=1\); it has not been replaced by the assertion
that all square divisors obey the same constant.

## 5. The fixed cubic field and its prime ideals

Let \(\alpha\) be the real root of \(f\). The rational-root test
proves irreducibility, and

\[
\operatorname{disc}(f)=-4(-1)^3-27(-1)^2=-23.
\]

The squarefree discriminant gives
\(\mathcal O_K=\mathbb Z[\alpha]\) and \(\Delta_K=-23\).
The signature is \((1,1)\). Minkowski's ideal-class bound is

\[
\frac{3!}{3^3}\frac4\pi\sqrt{23}
=\frac{8\sqrt{23}}{9\pi}<2.
\]

Every ideal class therefore contains an integral ideal of norm
one, so the class number is one. These facts for this exact
field are recorded in [1, Examples 2.36 and 4.7; Theorem 4.3].
We use the usual norm and unique factorization of ideals.

For a scalar collision \(f(t)=hP^2\) with \(t\ge6\) and
\(P>t+1\), Section 3.3 gives \(P\ne23\). The ideal

\[
\mathfrak p=(P,\alpha-t)
\tag{5.1}
\]

has norm \(P\). It is the unique prime above \(P\) dividing
\(t-\alpha\): in any residue field where \(t-\alpha\) vanishes,
the image of \(\alpha\) is the rational residue \(t\).
As \(\mathcal O_K=\mathbb Z[\alpha]\), the resulting residue
field is exactly \(\mathbb F_P\), and its kernel is (5.1).
This agrees with the prime-factorization theorem in [1,
Theorem 3.41].

Since \(f(t)<t^3<P^3\) and \(P^2\mid f(t)\), its valuation is
exactly two. Taking ideal norms gives

\[
(t-\alpha)=\mathfrak p^2\mathfrak a,\qquad
N\mathfrak a=h.
\tag{5.2}
\]

The fact that the norm has a square factor was not by itself
enough for (5.2); the preceding uniqueness argument identifies
which prime ideal carries it.

Every prime dividing \(h\), as well as \(P\), admits a root of
\(f\) modulo that prime. The cubic is therefore reducible at all
these primes. The collision prime, being unramified, has splitting
type \(1+2\) or \(1+1+1\), never type 3. This is a useful necessary
splitting condition, not an additional proof that the surviving
primes cannot occur.

## 6. Bounded integral coordinates for the descent

### Proposition 6.1 (GTC.5)

Theorem C holds for every scalar collision
\(t\ge6,\ P>t+1\) prime, \(f(t)=hP^2\), whether or not \(t-2\)
is Brown.

**Proof: existence.** Class number one gives
\(\mathfrak p=(\gamma)\). Change its sign so that its real
embedding is positive. In a field of signature \((1,1)\),
the sign of an element norm is its real sign, so
\(N(\gamma)=P\). By (5.2),

\[
\beta=\frac{t-\alpha}{\gamma^2}\in\mathcal O_K,
\qquad N(\beta)=h.
\tag{6.1}
\]

**Proof: normalization.** The real root satisfies
\(1<\alpha<4/3\), and

\[
\alpha^{-1}=\alpha^2-1.
\]

Thus \(\alpha\) is an explicit positive unit of norm one.
Multiplication of \(\gamma\) by a suitable integral power
of \(\alpha\), accompanied by the inverse square change
in \(\beta\), permits

\[
P^{1/3}\le\gamma_{\mathbb R}<\alpha P^{1/3}.
\tag{6.2}
\]

No assertion that \(\alpha\) is a fundamental unit is required.

Let \(z,\bar z\) be the two nonreal roots of \(f\).
Their absolute value is \(\alpha^{-1/2}<1\). From
\(N(\gamma)=P\) and (6.2),

\[
|\gamma_z|^2=P/\gamma_{\mathbb R}\le P^{2/3}.
\]

Every embedding of \(\gamma\) therefore has absolute value
less than \((4/3)P^{1/3}\). Also

\[
|\beta_{\mathbb R}|<\frac{t}{P^{2/3}},\qquad
|\beta_z|<\frac{\alpha(t+1)}{P^{2/3}}.
\]

The identity \(f(t)=hP^2\) and inequality
\(f(t)>(t-1)^3\), valid for \(t\ge2\), give

\[
\max_\sigma|\sigma(\beta)|
<
\frac43\,\frac{t+1}{t-1}h^{1/3}
\le\frac{28}{15}h^{1/3}<2h^{1/3}.
\tag{6.3}
\]

**Proof: from embeddings to coefficients.** For nonzero
\(\theta=u+v\alpha+w\alpha^2\), write
\(M=\max_\sigma|\sigma(\theta)|\). Lagrange interpolation
at the roots \(\alpha_i\) of \(f\) gives

\[
u=\sum_i\frac{(\alpha_i^2-1)\theta_i}{f'(\alpha_i)},\quad
v=\sum_i\frac{\alpha_i\theta_i}{f'(\alpha_i)},\quad
w=\sum_i\frac{\theta_i}{f'(\alpha_i)}.
\tag{6.4}
\]

Indeed \(f(X)/(X-\alpha_i)=X^2+\alpha_iX+\alpha_i^2-1\).
All three derivative magnitudes exceed two:
\(2<f'(\alpha)<13/3\), while the discriminant identity gives

\[
|f'(z)|^2=\frac{23}{f'(\alpha)}>\frac{69}{13}>4.
\]

Using \(1<\alpha<4/3\) and \(|z|<1\), (6.4) yields

\[
|u|<\frac{43}{18}M<\frac52M,\quad
|v|<\frac53M<\frac52M,\quad
|w|<\frac32M<\frac52M.
\tag{6.5}
\]

Apply this first to \(\gamma\) and then to \(\beta\), using
(6.2)–(6.3), to obtain (1.10). \(\square\)

At a Brown collision the residual element \(\beta\) thus has
coefficients less than \(5n^{1/3}\) in absolute value. Since
\(P^2<f(t)<t^3\), the coefficients of \(\gamma\) are less than
\(4t^{1/2}\). The degree of the field is fixed throughout.

This is an explicit specialization of the classical number-field
factorization framework in [3, Section 3, Lemma 4]. The displayed
constants and coefficient equations are provided for this fixed cubic;
no novelty of the general descent mechanism is claimed.

### 6.1 Explicit equations, with no loss of coefficients

The norm form is

\[
\mathcal N(a,b,c_0)=
a^3+b^3+c_0^3+2a^2c_0+ac_0^2-ab^2-3abc_0-bc_0^2.
\tag{6.6}
\]

For verification, multiplication by \(a+b\alpha+c_0\alpha^2\)
has matrix

\[
\begin{pmatrix}
a&c_0&b\\
b&a+c_0&b+c_0\\
c_0&b&a+c_0
\end{pmatrix},
\]

whose determinant is (6.6). Put

\[
A_0=a^2+2bc_0,\quad
B_0=2ab+2bc_0+c_0^2,\quad
C_0=b^2+2ac_0+c_0^2.
\tag{6.7}
\]

Then \(\gamma^2=A_0+B_0\alpha+C_0\alpha^2\).
The identity \(t-\alpha=\beta\gamma^2\) is exactly

\[
\begin{aligned}
uA_0+vC_0+wB_0&=t,\\
vA_0+(u+w)B_0+(v+w)C_0&=-1,\\
wA_0+vB_0+(u+w)C_0&=0,
\end{aligned}
\tag{6.8}
\]

together with

\[
\mathcal N(a,b,c_0)=P,\qquad
\mathcal N(u,v,w)=h.
\tag{6.9}
\]

Conversely, (6.8)–(6.9), with positive \(P,h\), imply
\(f(t)=hP^2\) by taking norms. Thus this is a reversible
description of the **scalar cubic collision**.

Class number one supplies the factorization; it does not
make \(\beta\) disappear. In particular, \(h\equiv5\pmod6\)
already prevents \(h\) from being a square. Discarding
\(\beta\), or retaining only the product of norms, would
erase the exact information under investigation.

## 7. A published bound for the exceptional set

Booker–Browning [2, equation (1), printed p. 3, and Section 4,
pp. 6–8] prove the following large-square-divisor estimate.
For a fixed squarefree integer polynomial \(H\), with no
fixed prime divisor and all irreducible factors of degree
at most three, there exist \(0<\delta<1\) and \(\eta_0>0\)
such that

\[
\#\{1\le u\le X:\exists p>X^\delta,\ p^2\mid H(u)\}
\ll_H X^{1-\eta_0}.
\tag{7.1}
\]

Only this theoretical estimate is used here. Their numerical
weighted-sieve results are not inputs.

For \(f(T)=T^3-T-1\), irreducibility was proved above,
\(\operatorname{disc}(f)=-23\ne0\), and \(f(0)=-1\).
Thus all hypotheses hold. Among \(t\in\mathcal E(X)\), at
most \(X^\delta\) satisfy \(t\le X^\delta\). Every remaining
one has \(P>t+1>X^\delta\), and is counted by (7.1).
Therefore

\[
\#\mathcal E(X)\ll X^\delta+X^{1-\eta_0}
\ll X^{1-\eta},
\quad
\eta=\min(1-\delta,\eta_0)>0.
\]

This proves Theorem D (GTC.6). It is not inferred merely
from a positive density of squarefree polynomial values;
the absolute tail estimate (7.1) is the required input.

The candidate set is defined without a Brown assumption.
A sparse set can still contain every hypothetical Brown
collision. No step replaces this quantified estimate by
pointwise exclusion.

## 8. Elliptic twists and restoration of the factorial equations

### 8.1 One elliptic shape, varying twists (GTC.8)

Write \(h=Dq_0^2\), with \(D>0\) squarefree. Then

\[
D(q_0P)^2=t^3-t-1.
\tag{8.1}
\]

Set \(X=Dt,\ Y=D^2q_0P\). Direct substitution gives an
integral point on

\[
E_D:\quad Y^2=X^3-D^2X-D^3.
\tag{8.2}
\]

The displayed model has

\[
\Delta=-16\cdot23\,D^6,\qquad j=-6912/23.
\tag{8.3}
\]

The discriminant is that of the displayed equation; no
minimal-model assertion is made. The constant \(j\)
explains the common elliptic shape, while the same cubic
discriminant accounts for the field in Section 5.

The parameter \(D\le h\le n\) varies with the proposed
index. An argument treating one fixed curve does not
control all these twists. The bounded coefficients in
Section 6 also vary with \(n\); a finite set at each
individual index is not a finite set over all indices.

### 8.2 Exact gluing criterion (GTC.7)

Let \(n\ge4\), let \(P>n+3\) be prime, and suppose
\(R-1=hP^2\). Then the existence of a Brown pair with
common divisor \(P\) is equivalent to positive integers
\(u_0,v_0\) satisfying

\[
\boxed{
P^2u_0^2=n!+1,\qquad v_0^2-u_0^2=h\,n!.
}
\tag{8.4}
\]

**Proof.** Given the pair, set \(u_0=x/P,\ v_0=y/P\).
Subtracting the two squares gives the second equation.

Conversely, put \(x=Pu_0,\ y=Pv_0\). Then

\[
y^2=P^2u_0^2+P^2h\,n!
=n!+1+(R-1)n!=Rn!+1.
\]

Both Brown equations hold. Proposition 2.1 forces the
common divisor to be exactly \(P\); no extra coprimality
assumption on \(u_0,v_0\) is necessary. \(\square\)

The cubic descent proves neither equation in (8.4).
Even the necessary congruence \(n!\equiv-1\pmod{P^2}\)
has not been excluded uniformly on the remaining
candidate set.

## 9. First gap, next lemma and what would still remain

The original reservation's first gap has been closed:
the exact four-cell gcd is proved in (3.5), and its
distance-three failure is completely described by (1.3).
The proof keeps valuations, not only sets of primes.

The first remaining gap in this direction is the
interaction between the cubic square divisor and the
factorial residue. The fixed-field descent and the
power-saving count give no uniform reason for

\[
n!\not\equiv-1\pmod{P^2}.
\tag{9.1}
\]

A concrete next target is the following **unproved
sufficient lemma**, not a theorem or an established
conjecture:

> For every \(n\ge8\) and prime \(P>n+3\), if
> \[
> (n+2)^3-(n+2)-1=hP^2
> \]
> with \(h>0\), then \(n!\not\equiv-1\pmod{P^2}\).

The proven quotient bounds, congruences, prime separation,
and normalized equations (6.8)–(6.9) may all be imposed
while attempting this lemma. A proof would exclude every
noncoprime-root Brown pair in that range. The statement
is stronger than necessary: excluding the two square
conditions (8.4) together would suffice. Its truth is
not asserted here.

A more directly algebraic next lemma would exploit the
two coefficient equations with right sides \(-1,0\),
uniformly for all normalized \(\beta\) with
\(N(\beta)=h\le n\), together with the first equation of
(8.4). A theorem for one fixed \(\beta\) does not close
this quantifier.

Even a complete solution of this remaining collision
problem would leave:

1. distance-three pairs with \(\gcd(x,y)=1\);
2. pairs at other gaps not settled by existing work;
3. a possible isolated fourth Brown index.

Thus the present result is a rigorous structural
narrowing of a specific pair branch, not an unconditional
finiteness or classification theorem for Brocard.

## 10. Proof challenges and evidence limits

The manuscript was checked against the following specific
failure modes.

- **A support argument mistaken for an exact gcd.**
  Equation (2.1) proves the full square gcd; (3.5) then
  transfers the exact exponents to the four-cell factors.
- **A divisor of a root allowed below the wrong cutoff.**
  A common prime divides the later root and therefore
  exceeds \(n+3\), giving the small quotient \(h\le n\).
- **Using a squarefree part in place of the entire common
  divisor.** The \(\Omega\)-bound proves the gcd itself is
  a single prime; the cubic size forces valuation exactly
  two in \(R-1\).
- **An unjustified extension of C5.78.** Its smaller
  multiplier hypothesis is not used.
- **A rational approximation that might be exactly
  integral.** Equation (4.12) cannot vanish; its proof
  uses an explicit divisibility contradiction. The
  auxiliary values \(b=1,2,3\) are handled symbolically.
- **Dropping the prime hypothesis in the final
  separation constant.** Section 4 records precisely
  where primality enters.
- **A norm square confused with a square ideal.**
  Section 5 identifies the unique prime ideal carrying
  the \(P\)-valuation before splitting off its square.
- **A hidden fundamental-unit computation.**
  Normalization uses only the explicit unit \(\alpha\)
  and its inverse, with no claim that it generates the
  full unit group.
- **A fixed-field or fixed-twist theorem used uniformly.**
  The residual element and twist parameter remain
  variable; the factorial condition is restored in
  (8.4).
- **A density estimate treated as a universal
  exclusion.** Theorem D is explicitly about candidate
  starts, and does not improve the existing Brown-index
  count or exclude every candidate.

Parallel AI derivations were compared for the gcd
classification, cubic descent and separation argument.
The \(3/5\) argument was sharpened by exact treatment of
the three small auxiliary values and audited through
the displayed rational inequalities. This is internal
AI checking, not human review or formal verification.
All new results retain the status **pending independent
review**.

Three separate AI reviews read the committed manuscript
8c2e397a5691a585582b688047309ee3adae8071. Their scopes covered
the gcd and separation proofs, the norm descent and factorial
gluing, and the primary-source hypotheses, respectively.
No material mathematical error was identified. The coefficient
bound's general wording was corrected to require a nonzero
element, since a strict bound at zero would read \(0<0\).
Both applications were already nonzero. The reference to
Minkowski's theorem was tightened to its precise printed pages.
These reviews do not promote the results to human-reviewed or
formally verified status.

## 11. Verified references and repository provenance

[1] J. S. Milne, *Algebraic Number Theory*, version 3.08
(19 July 2020), author-hosted course notes.
[Official PDF](https://www.jmilne.org/math/CourseNotes/ANT.pdf).
Example 2.36, printed p. 38: this cubic and its integral
basis. Theorem 3.41, printed pp. 62–63: prime factorization.
Theorem 4.3 and Example 4.7, printed pp. 70–71:
Minkowski bound and class number one.
The specified passages were opened and read. The new
coordinate bounds and coefficient equations are proved
here, not attributed to the notes.

[2] Andrew R. Booker and Tim D. Browning,
“Square-free values of reducible polynomials,”
*Discrete Analysis* 2016:8, 18 pp.
[DOI 10.19086/da.732](https://doi.org/10.19086/da.732);
[final author article](https://arxiv.org/pdf/1511.00601).
Equation (1), printed p. 3, and Section 4, pp. 6–8:
the large-prime-square tail used in Section 7.
Only the theoretical argument is an input.

[3] Thomas Reuss, “Power-free values of polynomials,”
*Bulletin of the London Mathematical Society* 47 (2015),
270–284.
[DOI 10.1112/blms/bdu116](https://doi.org/10.1112/blms/bdu116);
[author preprint](https://arxiv.org/pdf/1307.2802).
Underlying determinant-method input to [2], and the general
number-field factorization framework of Section 3, Lemma 4.
These passages and publication metadata were inspected;
no separate numerical estimate is imported from it.

Repository sources were read at the stated main commit:

[R1] [C5.52–55, four cells and diagonal restrictions](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-multiplier-regulator.md)
and [the full cross-factor manuscript](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-cross-factors.md).
The needed elementary construction is reproved in Section 3;
the analytic restrictions are not assumptions of our results.

[R2] [C5.78, two coprime factors in the smaller multiplier range](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-exponent-tests.md).
Used to identify the scope boundary, not as a theorem at
cubic-sized \(R\).

[R3] [The current proof tree](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/brocard-proof-tree.md)
and [PRO integration](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-pro-integration.md).
These establish the existing priorities and explain why
a pair restriction leaves the individual-index conjecture open.

## 12. Handoff

The reservation was created from live main and immediately
committed and pushed. Only this manuscript is modified
on research/web-gap-three-cubic-collision. No merge,
force-push, deletion, extra branch, shared-registry edit,
research program, experiment or proof-assistant work was
performed.

The final review checks the displayed algebra, all
quantifiers and prime hypotheses, the external theorem
hypotheses, the branch's sole changed path, its required
commit trailers and its remote tip. The final commit
link is supplied in the conversation handoff.
