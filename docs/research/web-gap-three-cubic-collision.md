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

---

## 13. Continuation: the two ends of the collision-prime range

**AI mathematical deductions, pending independent review.** Continuation
dated 13 December 2026; repository model tag: gpt-6.2-sol-web.
The earlier manuscript and its review status are preserved. New labels
GTC.9–GTC.15 are local to this manuscript. No claim of literature priority,
human review, formal verification, finite search or new individual
excluded Brown index is made.

The live branch/PR/issue audit at the start of the continuation confirmed
main at 5cd33a380926705e083a3addbebe7515b05ac389 and this branch at
39b804953b70efaee0a49aa666e9acd962616546. The later revisions of
web-higher-intersection-determinants (fa871c2e6eab6880e4db5facc3454e9db6effc25)
and web-R3.83 (7f7da5540f064b128ca3bccbe30a36c39a59c541) were inspected;
their scopes remain higher cell intersections and mixed-prefix fibers,
respectively. The other reservations were unchanged; there were no open
PRs or issues. No new branch is created. The continuation retains the
specific two-index cubic collision scope: rational separation for
large squared prime factors of the cubic, squarefree-norm descent and
twist bounds for that cubic, and exact local factorial compatibility at
its collision prime. The Wilson-complement identities below are used
only at this prime, not as a general factorial-row or Wilson-squareclass
distribution problem.

### 13.1 Main additions

Maintain \(t=n+2\), \(f(T)=T^3-T-1\), \(F=n!\),
\(R=t^3-t=1+hP^2\), and a scalar collision \(t\ge6,\ P>t+1\)
prime, \(f(t)=hP^2\). Write
\[
h=Dq_0^2,\quad D>0\text{ squarefree},\quad L=q_0P.
\]
Thus \(f(t)=DL^2\); \(D\) is the squarefree kernel of \(f(t)\),
not its radical.

The following are the principal additional conclusions.

* **GTC.9 (rational separation).** For any positive integers \(a,b\)
  with \(1\le a\le b\), and any integer modulus \(P>11b^3\) with
  \(P^2\mid f(t)\),
  \[
  |bt-aP|^5\ \ge\ \frac{P^3}{6400a^7b^3}.
  \tag{13.1}
  \]
  In particular a collision cannot approach any fixed rational
  ratio \(t/P=a/b\) within \(O(P^{-2/5})\) with an arbitrarily
  small implied constant. The constant in (13.1) is not optimized;
  the previous sharper near-\(1\) bound (1.6) remains valid.
* **GTC.10 (full squarefree descent).** The factorization
  \(t-\alpha=\delta\lambda^2\) can be made with
  \(N\delta=D\), \(N\lambda=L\), and coefficient bounds
  \(5D^{1/3}\), \(4L^{1/3}\), respectively. The residual
  squareclass is determined by the roots \(t\bmod\ell\) for
  \(\ell\mid D\), together with at most one positive-unit bit.
* **GTC.11 (uniform twist counting).** There is an absolute constant
  \(C\) such that for every odd squarefree \(D>0\),
  \[
  \#\{t\ge6:\ \exists L>0,\ f(t)=DL^2\}
   \le C\,52^{\omega(D)}.
  \tag{13.2}
  \]
  This is obtained by a rank bound in the same fixed cubic field
  and the pointwise integral-point theorem of Alpöge–Ho [5].
  In particular, the number of such \(t\), over *all* \(t\ge6\)
  with squarefree kernel at most \(H\), is
  \[
  \ll H(1+\log H)^{51}.
  \tag{13.3}
  \]
* **GTC.12 (effective opposite-end restriction).** The integral
  point height bound of Hajdu–Herendi [6] gives
  \[
  \log t\ll D^6(1+\log D)^9,\qquad
  D\gg \frac{(\log t)^{1/6}}{(1+\log\log t)^{3/2}},
  \tag{13.4}
  \]
  with effective absolute constants. Hence
  \[
  P\ll
  \frac{t^{3/2}(1+\log\log t)^{3/4}}{(\log t)^{1/12}}.
  \tag{13.5}
  \]
  Bugeaud's bound [7] also gives \(P^+(D)\gg\log\log t\)
  for sufficiently large \(t\), where \(P^+(D)\) is the largest
  prime factor. These are asymptotic restrictions with very weak
  numerical onset, not practical finite exclusion bounds.
* **GTC.13–15 (factorial gluing).** The full square condition
  at the collision prime, the first two complementary-factorial
  congruences, and the exact embedding of the small diagonal
  factors into the four cells are given in Sections 17–18.

All results in this continuation are unconditional. External inputs in
the counting and effective-height deductions are stated separately.
No abc, GRH, computations on Brown candidates, research code or Lean
are used. The goal is a narrowing of the noncoprime pair branch, not a
claim to resolve the whole conjecture.

## 14. Rational separation, not only separation from \(t=P\)

### Proposition 14.1 (GTC.9)

Let \(t\) be any integer and let \(1\le a\le b\) be integers.
If the integer modulus \(P>11b^3\) satisfies \(P^2\mid f(t)\), then
(13.1) holds. Primality is not needed in this proposition.

**Proof.** Put \(e=bt-aP\) (possibly negative), and set
\[
G(e)=e^3-b^2e-b^3.
\]
The rational-root test for \(f\) implies \(G(e)\ne0\).
Expanding \(b^3 f(t)\) at \(bt=aP+e\) gives, modulo \(P^2\),
\[
G(e)+aP(3e^2-b^2)\equiv0\pmod{P^2}.
\]
Thus
\[
J=\frac{G(e)}{P},\qquad B=\frac{J+a(3e^2-b^2)}{P}
\]
are integers. If \(|e|\le2b\), then \(0<|G(e)|\le11b^3<P\),
contradicting \(P\mid G(e)\). Hence \(|e|>2b\).

If \(|e|>P/4\), (13.1) follows directly from
\(P^5/4^5\ge P^3/(6400a^7b^3)\). Assume now \(|e|\le P/4\).
Then
\[
|J|\le \frac{11|e|^3}{8P}<\frac{e^2}{2},\qquad
1\le B\le\frac{4ae^2}{P}\le a|e|.
\tag{14.1}
\]
Indeed \(3e^2-b^2>11e^2/4\), so the numerator defining \(B\)
is positive, and its upper bound is at most \(4ae^2\).

The elimination of \(P\) gives the exact equation \(H(J)=0\),
where
\[
H(z)=z^2+a(3e^2-b^2)z-BG(e).
\]
Consider
\[
z_0=\frac{Be}{3a}-\frac{B^2}{27a^3}
\in\frac1{27a^3}\mathbb Z.
\]
The sign of the second term is dictated by the plus sign of
\(z^2\) in \(H\). Direct expansion gives
\[
H(z_0)=
\left(\frac{2Bb^2}{3}-\frac{2B^3}{81a^4}\right)e+
\frac{B^4}{729a^6}+\frac{B^2b^2}{27a^2}+Bb^3.
\tag{14.2}
\]
By (14.1), \(|z_0|\le10e^2/27\) and \(|J|<e^2/2\).
Throughout the intervening interval,
\[
H'(z)=2z+a(3e^2-b^2)>ae^2.
\]

Set \(M=100a^4b^3\). We prove \(|e|\le MB^3\).
First, if \(H(z_0)=0\), multiplying (14.2) by \(729a^6/B\)
gives
\[
18a^2(27a^4b^2-B^2)e+
B^3+27a^4b^2B+729a^6b^3=0.
\]
Here \(27a^4b^2\) is not an integer square: its square root is
\(3\sqrt3\,a^2 b\). The nonzero integral difference from \(B^2\)
has absolute value at least one. Therefore
\[
|e|\le
\frac{B^3+27a^4b^2B+729a^6b^3}{18a^2}<MB^3.
\tag{14.3}
\]
For the last inequality use \(B\ge1,\ a,b\ge1\);
the coefficient of \(B^3\) is at most
\(1/(18a^2)+(3/2)a^2b^2+(81/2)a^4b^3<100a^4b^3\).

Otherwise \(H(z_0)\ne0\), and the mean value theorem gives
\[
0<|J-z_0|<
\frac{2Bb^2/(3a)+2B^3/(81a^5)}{|e|}
+\frac{B^4/(729a^7)+B^2b^2/(27a^3)+Bb^3/a}{e^2}.
\tag{14.4}
\]
If \(|e|>MB^3\), the right side is less than
\[
\frac{b^2}{aM}+\frac{2b^3}{aM^2}
\le \frac1{100a^3}+\frac1{5000a^3}
<\frac1{27a^3}.
\]
This contradicts the nonzero distance of an integer from a point
in \((27a^3)^{-1}\mathbb Z\). Both cases prove \(|e|\le MB^3\).

Using (14.1) once more,
\[
|e|\le M\left(\frac{4ae^2}{P}\right)^3,
\qquad
P^3\le6400a^7b^3|e|^5.
\]
This proves the proposition. \(\square\)

**Interpretation.** For a fixed rational \(a/b\in(0,1]\), the
allowed ratios \(t/P\) avoid an explicitly shrinking neighborhood
of that rational of radius
\[
\frac{P^{-2/5}}{b(6400a^7b^3)^{1/5}}.
\]
For example, \(a=1,b=2\) forbids
\(|2t-P|<(P^3/51200)^{1/5}\) for \(P>88\).
This constrains a collision with \(n\) near half its prime modulus,
where factorial reflection would otherwise have a short displacement
from the midpoint. No claim about all rational ratios simultaneously
with growing denominators is made beyond the exact stated inequality.
The bound concerns scalar collisions and is not by itself an
obstruction to the factorial congruence.

## 15. Remove all square factors in the fixed cubic field

### Proposition 15.1 (GTC.10)

Suppose \(t\ge6,\ D>0\) is squarefree and \(f(t)=DL^2\)
with \(L\) a positive integer (no primality condition on \(L\)).
Let \(K=\mathbb Q(\alpha)\) as in Section 5. There are
\(\delta,\lambda\in\mathcal O_K\) with
\[
t-\alpha=\delta\lambda^2,\qquad N\delta=D,\quad N\lambda=L.
\tag{15.1}
\]
In the integral basis \(1,\alpha,\alpha^2\), their coefficients
can be chosen to have absolute values strictly less than
\(5D^{1/3}\) and \(4L^{1/3}\), respectively.

For a rational prime \(\ell\), let \(\rho_f(\ell)\) be the number
of distinct roots of \(f\) modulo \(\ell\). For fixed \(D\), the
possible squareclasses \([\delta]\in K^\times/K^{\times2}\)
in (15.1) number at most
\[
2\prod_{\ell\mid D}\rho_f(\ell)\le 2\,3^{\omega(D)}.
\tag{15.2}
\]
If \(\rho_f(\ell)=0\) for any \(\ell\mid D\), there is no such
scalar collision. For each fixed admissible \(t\bmod D\), there
are at most two residual squareclasses.

**Proof.** For every prime \(\ell\mid f(t)\), any prime ideal
above \(\ell\) dividing \(t-\alpha\) has residue field generated
by the reduction of \(\alpha=t\bmod\ell\), because
\(\mathcal O_K=\mathbb Z[\alpha]\). Therefore it is the unique
degree-one ideal \((\ell,\alpha-t)\), and its valuation in the
principal ideal is exactly \(v_\ell(f(t))\) by norms. This argument
does not need unramifiedness, even at 23.

Split off the odd exponents in this ideal factorization:
\[
(t-\alpha)=\mathfrak d\,\mathfrak c^2,\qquad
N\mathfrak d=D,\quad N\mathfrak c=L.
\]
Class number one (Section 5) makes both factors principal.
Choose a generator \(\lambda\) of \(\mathfrak c\) with positive
real embedding, so its norm is \(L\); then
\(\delta=(t-\alpha)/\lambda^2\) is integral of norm \(D\).
Exactly the normalization and interpolation proof of Section 6,
now with \(P\) replaced by \(L\) and \(h\) by \(D\), gives the
stated coefficient bounds: \(\lambda_{\mathbb R}\in[L^{1/3},
\alpha L^{1/3})\); all its embeddings have magnitude less than
\(4L^{1/3}/3\); all embeddings of \(\delta\) have magnitude
less than \(2D^{1/3}\). The coefficient inequalities (6.5)
therefore apply unchanged.

The ideal \(\mathfrak d\) is a product of exactly one norm-\(\ell\)
prime above each \(\ell\mid D\). Its possibilities are in
bijection with choosing a root of \(f\bmod\ell\) for each \(\ell\);
the choices for a given \(t\) are fixed by \(t\bmod D\).
Positive generators of the same ideal differ by a positive unit.
By Dirichlet's unit theorem, \(K\) of signature \((1,1)\) has
unit rank one, and its only roots of unity are \(\pm1\) (it has
a real embedding). Positive units modulo squares have order two.
This proves (15.2). \(\square\)

The congruences \(D\equiv5\pmod6\), and \(D\equiv23\pmod{24}\)
when \(t\) is odd, follow because \(L\) is coprime to 6
and \(L^2\equiv1\pmod{24}\). Also
\(\gcd(D,t(t-1)(t+1))=1\) since \(f(t)=t(t-1)(t+1)-1\).
The full squarefree descent may have much smaller residual
coefficients than the earlier \(h^{1/3}\) descent. It does
not make the variable squarefree kernel a fixed constant.

## 16. Uniform counting and effective height in the twist family

### 16.1 A rank bound using only the fixed cubic field

For any positive squarefree \(D\), define the elliptic curve
\[
E_D:\quad Y^2=X^3-D^2X-D^3.
\]
The polynomial on the right is irreducible (rescale the
irreducible \(f\)) and has discriminant \(-23D^6\).
Its splitting field is independent of \(D\). Let \(g_\ell\)
be the number of distinct prime ideals of \(K\) above the
rational prime \(\ell\). We prove
\[
\operatorname{rank}E_D(\mathbb Q)
\le 1+\sum_{\ell\mid D}(g_\ell-1)
\le 1+2\omega(D).
\tag{16.1}
\]
In particular the ramified prime 23 contributes nothing unless
it actually divides \(D\).

The classical 2-descent map (see [4, Sections 1 and 3]) is
\[
E_D(\mathbb Q)/2E_D(\mathbb Q)\hookrightarrow
K^\times/K^{\times2},\quad (X,Y)\longmapsto[X-D\alpha].
\tag{16.2}
\]
For completeness the elementary justification of its kernel
is included here. Send the point at infinity to the identity.
For a nonvertical chord or tangent \(Y=mX+c\), the three
intersection abscissae \(X_i\), counted with multiplicity,
satisfy
\[
\prod_i(X_i-D\alpha)=(mD\alpha+c)^2
\]
by evaluation of the cubic intersection equation at \(D\alpha\).
Thus the product of their squareclasses is trivial. A vertical
line gives the same class for a point and its inverse, proving
the homomorphism law including identity and tangencies.

Suppose \(X-D\alpha=\eta^2\) in \(K^\times\). Let \(r_i\)
be the three conjugates of \(\eta\) corresponding to the roots
\(e_i=D\alpha_i\). Changing the sign of \(\eta\) if necessary,
\(r_i^2=X-e_i\) and \(r_1r_2r_3=-Y\). Set
\(s_1=\sum_i r_i\), \(s_2=\sum_{i<j}r_ir_j\), \(s_3=-Y\).
These are rational, and
\[
Q=(X+s_2,-Y-s_1s_2)
\]
is rational on the curve: since
\(r_i^2+s_2=(r_i+r_j)(r_i+r_k)\) for distinct \(i,j,k\),
\[
\prod_i(X+s_2-e_i)=
[(r_1+r_2)(r_2+r_3)(r_3+r_1)]^2=(s_1s_2-s_3)^2.
\]
The line through \((X,-Y)\) of slope \(-s_1\) has
intersection polynomial, in the shifted coordinate \(z\),
\[
f_D(X+z)-(-Y-s_1z)^2=z(z-s_2)^2,
\]
where \(f_D(X)=X^3-D^2X-D^3\). This uses
\(s_1^2=3X+2s_2\) and \(f_D'(X)=s_2^2+2Ys_1\),
obtained from the symmetric sums. The line is tangent at
\(Q\), including a possible triple intersection \(s_2=0\).
Consequently \(2Q=(X,Y)\). The kernel is exactly the doubled
subgroup, proving (16.2). The curve has no rational 2-torsion
by irreducibility, so the Mordell–Weil theorem makes the size
of the domain equal to \(2^{\operatorname{rank}E_D(\mathbb Q)}\).

Now take an affine rational point and a rational prime \(\ell\nmid D\).
If \(v_\ell(X)<0\), the cubic term in the curve equation has
strictly least valuation, so \(2v_\ell(Y)=3v_\ell(X)\) and
\(v_\ell(X)\) is even. At each prime ideal \(\mathfrak p\)
above \(\ell\), \(X\) dominates \(D\alpha\); the valuation
of \(X-D\alpha\) is the ramification index times this even
integer. If \(v_\ell(X)\ge0\) (including \(X=0\) with infinite
valuation), a prime above \(\ell\) dividing \(X-D\alpha\)
must have \(\alpha=X/D\bmod\ell\). The monogenic integral
basis shows that at most one such ideal exists and it has
residue degree one. The norm \(N(X-D\alpha)=Y^2\) then
forces its valuation to be even. This argument works even
at a ramified \(\ell\nmid D\).

Hence all odd prime-ideal valuations of the squareclass
(16.2) are supported over primes dividing \(D\). For each
\(\ell\mid D\), the square norm imposes a parity equation
\[
\sum_{\mathfrak p\mid\ell} f_{\mathfrak p}\,
 v_{\mathfrak p}(X-D\alpha)\equiv0\pmod2,
\tag{16.3}
\]
where \(f_{\mathfrak p}\) is the residue degree. This is
nontrivial: \(\sum_{\mathfrak p\mid\ell}e_{\mathfrak p}
f_{\mathfrak p}=3\), so at least one residue degree is odd.
There are at most \(2^{g_\ell-1}\) parity patterns over
that prime.

Since \(K\) has class number one, choose a positive real
generator of every prime ideal. After removing squares,
a class with a fixed pattern is represented by their product
times a unit. Its norm is positive, so the unit must be
positive at the real embedding. There are at most two
such unit classes modulo squares by Dirichlet's theorem.
This bounds the cardinality of (16.2) by
\(2\prod_{\ell\mid D}2^{g_\ell-1}\), proving (16.1).

The argument is an upper bound, not a calculation of the
Selmer group or the rank. It also avoids enlarging the
support to every bad prime: the precise monogenic norm
argument is stronger here.

### 16.2 Pointwise count (GTC.11)

For odd squarefree \(D\), the integral model of \(E_D\) has
discriminant \(\Delta=-16\cdot23D^6\). Its square-prime
divisors consist of 2 and the primes dividing \(D\).
The valuation at 2 is 4; at each odd \(\ell\mid D\)
it is 6, except at 23 when it is 7.

Theorem 1.1 of Alpöge–Ho [5] gives the pointwise bound
for the affine integral model \(Y^2=X^3+AX+B\) with
integer \(A,B\) and nonzero discriminant:
\[
\#E(\mathbb Z)\ll 2^{\operatorname{rank}E(\mathbb Q)}
\prod_{\ell^2\mid\Delta}\left(4\left\lfloor
v_\ell(\Delta)/2\right\rfloor+1\right).
\tag{16.4}
\]
We have dropped their additional upper cap on each factor,
which only weakens the bound. The implicit constant in their
pointwise theorem is absolute. The statement applies to
the displayed affine model without a minimality assumption;
no averaging theorem for families of curves is being used.

Combining (16.1) and (16.4) gives
\[
\#E_D(\mathbb Z)\ll
2\cdot9\prod_{\ell\mid D}(13\cdot2^{g_\ell-1})
\le18\cdot52^{\omega(D)}.
\tag{16.5}
\]
Every \(t\ge6\) with \(f(t)=DL^2,\ L>0\), maps injectively
to the integral point \((Dt,D^2L)\) of \(E_D\). Consequently
(13.2) follows. All relevant \(D\) are odd since \(f(t)\) is
odd; no even-\(D\) estimate is needed.

For \(H\ge1\), sum over squarefree \(D\le H\). The
52-fold divisor function \(\tau_{52}\) satisfies
\(\tau_{52}(D)=52^{\omega(D)}\) for squarefree \(D\).
Counting ordered factorizations and bounding the last
factor by \(H\) divided by the product of the preceding
51 factors gives
\[
\sum_{D\le H}\tau_{52}(D)
\le H\left(\sum_{k\le H}\frac1k\right)^{51}
\le H(1+\log H)^{51}.
\]
Thus (13.3) holds over all \(t\ge6\) with no upper bound on
\(t\) imposed in that count.

**Applications.** For \(0<\theta<1/2\), a scalar collision
with \(t\le X\) and \(P\ge t^{1+\theta}\) has
\[
D\le h=f(t)/P^2<t^{1-2\theta}\le X^{1-2\theta}.
\]
Its candidate starts therefore number
\[
\ll X^{1-2\theta}(1+\log X)^{51}.
\tag{16.6}
\]
For fixed \(A>0\), the stronger large-prime regime
\(P\ge t^{3/2}/(\log t)^A\) forces \(D<(\log t)^{2A}\);
the candidate starts up to \(X\) then number
\[
\ll_A (\log X)^{2A}(1+\log\log X)^{51}\quad(X\ge6).
\tag{16.7}
\]
These bounds may be intersected with the general power-saving
bound (1.12); they are designed for the high-prime end, and
are not a new global bound for Brown indices. In particular,
(16.7) is a polylogarithmic bound for a scalar collision
subfamily, independent of the factorial square assumption.

For a finite set of rational primes \(S\), the number of
scalar starts with all prime factors of \(D\) in \(S\) is
\(\ll 53^{|S|}\), since the sum of \(52^{\omega(D)}\)
over its squarefree products is \(53^{|S|}\).
This is a uniform finite count for bounded squarefree support.

### 16.3 Effective lower size of the squarefree kernel (GTC.12)

For a monic cubic \(G(X)=X^3+AX+B\) with integral
coefficients and nonzero polynomial discriminant \(\Delta_G\),
Hajdu–Herendi [6, Theorem 1] give
\[
\log\max(|X|,|Y|)
\le5\cdot10^{64}c_1\log(c_1)(c_1+\log c_2)
\]
at integral solutions \(Y^2=G(X)\), with
\[
c_1=\frac{32|\Delta_G|^{1/2}}{3}
\left(8+\tfrac12\log|\Delta_G|\right)^4,\qquad
c_2=10^4\max(16A^2,256|\Delta_G|^{2/3}).
\tag{16.8}
\]
Apply this theorem to \(G(X)=X^3-D^2X-D^3\);
here the *polynomial* discriminant is \(-23D^6\),
not the elliptic discriminant \(-16\cdot23D^6\).
The point \((Dt,D^2L)\) is integral as above.
Then
\[
c_1\ll D^3(1+\log D)^4,\qquad
c_2\ll D^4.
\]
Substitution yields
\[
\log t\le C_0 D^6(1+\log D)^9
\tag{16.9}
\]
with an effective absolute \(C_0\); (16.8) also supplies
a completely explicit inequality without implicit constants.

To invert it, if \(D\ge(\log t)^{1/6}\), the lower
bound in (13.4) follows trivially after reducing its constant.
Otherwise \(1+\log D\le1+\frac16\log\log t\).
Rearrange (16.9) to get (13.4) in both ranges.
Since \(P^2\le f(t)/D<t^3/D\), (13.5) follows.
This narrows the prime range at the end opposite to the
separation theorem of Section 4. In particular, fixed \(D\)
and even bounded \(D\) cannot persist as \(t\) tends to infinity.
The numerical constants in the known height theorem are
too large to infer practical new lower cutoffs on Brown
indices from this estimate alone.

A second effective statement concerns prime support.
Let \(M=\max(23,P^+(D))\) and \(s=\omega(23D)\).
Here \(D\ne1\) by Proposition 15.1. Bugeaud [7,
Corollary 1] bounds integral solutions of a monic
short Weierstrass cubic, in terms of its height \(H_G\),
largest prime divisor \(M\) of the polynomial discriminant,
and number \(s\) of distinct such divisors, by
\[
\max(|X|,|Y|)\le H_G^{35}
             \exp((100M)^{124(s+1)}).
\]
For our twist \(H_G=D^3\), so
\[
\log t\le105\log D+(100M)^{124(s+1)}.
\tag{16.10}
\]
Since \(\log D\le\sum_{\ell\le M}\log\ell\ll M\)
and \(s\le\pi(M)\ll M/\log M\), taking another logarithm
gives \(\log\log t\ll M\).
These Chebyshev estimates can be obtained elementarily:
the product of the primes \(k<\ell\le2k\) divides
\(\binom{2k}{k}\le4^k\); summation over dyadic intervals
bounds the logarithm sum by \(O(M)\), and splitting at
\(\sqrt M\) bounds \(\pi(M)\).
For sufficiently large \(t\) the bounded alternative
\(M=23\) is therefore impossible. We have
\[
P^+(D)\gg\log\log t.
\tag{16.11}
\]
No assertion that the number of distinct prime divisors
itself must grow is made.

## 17. Exact factorial compatibility at the collision prime

The scalar condition \(R=1+hP^2\) does not ensure
\(P^2\mid n!+1\). Nor does that divisibility ensure
that either factorial successor is a global square.
The following exact local conditions clarify these
separate obstructions.

### 17.1 Simultaneous square residues (GTC.13)

Assume \(P^2\mid F+1\) and put \(Q=(F+1)/P^2>0\).
Then
\[
F+1=P^2Q,\qquad RF+1=P^2(RQ-h).
\tag{17.1}
\]
Here \(P\nmid h\) by Section 2, so the two arguments
\(Q,RQ-h\) cannot both vanish modulo \(P\). Therefore
if both factorial successors are squares, at least one
root has valuation exactly one at \(P\), and the other
has valuation at least one.

For an odd prime \(P\) and unit \(h\bmod P\), write
\(\chi\) for the Legendre symbol with \(\chi(0)=0\).
Outside the two boundary residues \(Q=0,h\bmod P\),
the exact local condition for both terms (17.1) to be
squares in the ring \(\mathbb Z_P\) of \(P\)-adic integers is
\[
\chi(Q)=\chi(Q-h)=1.
\tag{17.2}
\]
This is necessary and sufficient locally, by the unit
square criterion (Hensel's lemma); \(R\equiv1\bmod P^2\).
At \(Q\equiv0\), the other term is a unit and requires
\(\chi(-h)=1\), while \(Q\) must have even valuation
and square leading unit. At \(Q\equiv h\), the unit
\(Q\) requires \(\chi(h)=1\), and \(RQ-h\) must have
even valuation and square leading unit. The usual
convention includes zero as a \(P\)-adic square; the
actual factorial successors in this application are positive.

The number of nonboundary allowed classes modulo \(P\) is
exactly
\[
N_P=\frac{P-3-\chi(h)-\chi(-h)}4.
\tag{17.3}
\]
Indeed the hyperbola \(u^2-v^2=h\) over \(\mathbb F_P\)
has \(P-1\) ordered solutions via \((u-v)(u+v)=h\).
For each nonboundary class \(Q=u^2\) meeting (17.2)
there are four solutions. At \(Q=0\) there are
\(1+\chi(-h)\) solutions, and at \(Q=h\) there are
\(1+\chi(h)\). Subtraction proves (17.3).

For clarity about higher lifts, let \(\mu\) be normalized
additive Haar measure on \(\mathbb Z_P\); a single
class modulo \(P^k\) has measure \(P^{-k}\). Since \(R\)
is a square unit, \(RQ-h\) is a square exactly when
\(Q-h/R\) is. The set of \(Q\in\mathbb Z_P\) for which
both expressions in (17.1), divided by \(P^2\), are
squares has measure
\[
\frac{N_P}{P}+
\frac{\mathbf1_{\chi(h)=1}+\mathbf1_{\chi(-h)=1}}{2P(P+1)}.
\tag{17.4}
\]
The first term comes from the full nonboundary classes.
Inside \(P\mathbb Z_P\), the square subset has measure
\(\sum_{k\ge1}(1-1/P)/(2P^{2k})=1/(2P(P+1))\);
translation by \(h/R\) handles the other boundary.
These are disjoint classes. This proves (17.4) without
any hypothesis on the distribution of factorial values.
In particular it is **not** a probability statement
about the deterministic value \(Q=(n!+1)/P^2\).

Equivalently the full local condition is parameterized
by \(z\in\mathbb Z_P^\times\):
\[
Q=\frac14\left(z+\frac{h/R}{z}\right)^2.
\tag{17.5}
\]
To see this, choose local square roots \(u,v\) of
\(Q,Q-h/R\). Their difference and sum multiply
to \(h/R\), a unit; hence \(z=u-v\) is a unit
and \(u+v=(h/R)/z\). Conversely these two formulae
produce both local square roots. This description
has no omitted boundary cases.

### 17.2 The two complementary-factorial congruences (GTC.14)

Let
\[
s=P-1-n=P-t+1,\qquad
S_s=(-1)^s s!,\qquad
H_s=\sum_{j=1}^s j^{-1},\quad
H_s^{(2)}=\sum_{j=1}^s j^{-2},
\]
where the harmonic sums are rational numbers with
denominators prime to \(P\) (so reduction modulo powers
of \(P\) is defined). Here \(3\le s<P\).
Define the integer Wilson quotient
\(W=((P-1)!+1)/P\), by Wilson's theorem. The exact
complementary product
\[
C_s=\prod_{j=1}^{s}(P-j),\qquad FC_s=(P-1)!
\]
satisfies the expansion
\[
C_s\equiv S_s(1-PH_s+P^2 E_s)\pmod{P^3},
\qquad E_s=\frac{H_s^2-H_s^{(2)}}2.
\tag{17.6}
\]
This follows by multiplying \(P-j=-j(1-P/j)\)
and retaining the elementary symmetric sums through
degree two.

The congruence \(F\equiv-1\bmod P^2\) is equivalent to
\[
S_s\equiv1\pmod P,\qquad
W\equiv H_s-A_s\pmod P,\quad
A_s=(S_s-1)/P.
\tag{17.7}
\]
For if \(F\equiv-1\bmod P^2\), invert the unit \(C_s\)
in \(FC_s=-1+PW\) to obtain \(C_s\equiv1-PW\).
Conversely that last congruence forces \(F\equiv-1\).
Expand (17.6) to first order after \(S_s=1+PA_s\).

When (17.7) holds, the next factorial residue is exactly
\[
\boxed{\displaystyle
Q\equiv
\frac{A_s-H_s+W}{P}+E_s-A_sH_s\pmod P.}
\tag{17.8}
\]
Indeed \(P^2Q C_s=C_s-1+PW\); expand (17.6),
divide by \(P^2\) and use \(C_s\equiv1\bmod P\).
The apparent division by \(P\) in (17.8) is legitimate
by (17.7), in the ring of rationals with denominator
prime to \(P\). Formula (17.8) needs the Wilson quotient
modulo \(P^2\), not merely its residue modulo \(P\).

Combining (17.8) with (17.2)–(17.5) supplies a concrete
local rejection condition strictly beyond the proposed
first-gap congruence in Section 9. The two boundary cases
require further precision, for which (17.5) gives an
exact condition.

**Why comparing the two complement lengths does not by
itself prove a contradiction.** Put \(d=P-t=s-1\),
and \(J_0=(d^3-d+1)/P\). The cubic collision implies
\[
d^3-d\equiv-1\pmod P,\qquad
J_0\equiv3d^2-1\pmod P.
\]
The signed factorials at lengths \(s\) and \(s-3\) have
ratio \(-s(s-1)(s-2)=-(d^3-d)\equiv1\bmod P\).
Under (17.7) both signed factorials are 1 modulo \(P\);
the same holds if one starts at \(s-3\) (including
the possibility \(s-3=0\), with empty harmonic sums).
Their first-order quotients satisfy
\[
A_s-A_{s-3}\equiv-J_0\pmod P,
\]
by subtracting the two signed products exactly and
dividing by \(P\). Also
\[
H_s-H_{s-3}\equiv
\frac{3d^2-1}{d^3-d}\equiv-(3d^2-1)\pmod P.
\]
Thus the difference between the two first-order
Wilson tests is precisely the already known cubic
condition \(J_0\equiv3d^2-1\bmod P\).
The two tests are not independent restrictions.
This explicitly explains why applying the first
Wilson congruence at both endpoints does not close
the gap. A genuinely new argument has to control
an absolute complementary factorial value or the
higher residue (17.8), not only their ratio.

## 18. Square-factor embedding into the four cells (GTC.15)

Return to the notation \(A,B,C,D_{\rm cell},p,q,k,\ell\)
of Section 3 (rename the fourth cell \(D_{\rm cell}\)
to distinguish it from the squarefree kernel).
Write \(k=Pk_0,\ \ell=P\ell_0\).
In the noncoprime Brown case
\[
k_0\mid BC,\qquad \ell_0\mid A D_{\rm cell},\qquad
\gcd(k_0,\ell_0)=1,\quad k_0\ell_0=h.
\tag{18.1}
\]
For if a prime divides \(k\) and \(A\), the equation
\(kB=pA+D_{\rm cell}\) forces it to divide
\(D_{\rm cell}\), impossible by cell coprimality.
The equation \(kC=A+qD_{\rm cell}\) proves the reverse
exclusion. Hence \(k\) is coprime to \(AD_{\rm cell}\).
Likewise \(\ell A=qB-C\) and
\(\ell D_{\rm cell}=pC-B\) show \(\ell\) coprime to \(BC\).
Since \(h\mid F\) and is odd, the full exponents of
\(k_0,\ell_0\) divide \(F/4=ABCD_{\rm cell}\), and
must belong to the indicated complementary cells.

Consequently, if \(u=x/P,\ v=y/P\), then
\[
\frac{v-u}{2}=\ell_0^2\,\frac{AD_{\rm cell}}{\ell_0},
\qquad
\frac{v+u}{2}=k_0^2\,\frac{BC}{k_0}.
\tag{18.2}
\]
The two halves are coprime and their product is \(hF/4\).
Thus every prime-power block of the small quotient
is embedded completely, with at least doubled exponent,
in one of the reduced halves. This refines the exact
gluing description but introduces no uniform
contradiction: \(h\mid F\) already allows such
factor assignments in the absence of the square
and size conditions.

## 19. Proof audit, exact gap and next lemma

The new results were checked symbolically against the following
failure modes (self-review; no new independent AI or human review
is claimed for Sections 13–19).

* In rational separation, \(e\) and \(J\) can be negative.
  The derivative bound is on the whole interval
  \([-e^2/2,e^2/2]\); exact equality of the rational
  approximant is handled separately by (14.3). The
  rational-root argument and \(P>11b^3\) are essential.
* The squarefree kernel \(D\), the residual quotient \(h\)
  and the total square factor \(L=q_0P\) are different.
  Removing all square factors works at the ramified prime
  too, since the unique prime above a rational prime
  dividing \(t-\alpha\) has degree one. The norm
  factorization is not merely a support argument.
* The twist counting uses a rank bound for *rational* points,
  including those with denominators; their even valuations
  outside \(D\) are proved. In (16.3) at least one
  residue degree is odd even with ramification.
  The no-rational-2-torsion hypothesis follows from
  irreducibility. The pointwise theorem is used on the
  stated affine model, not on an unspecified minimal model.
* The polynomial discriminant and elliptic discriminant
  differ by 16. The former enters (16.8) and (16.10),
  the latter enters (16.4). No uniform point-count
  bound is obtained by assuming a bounded rank.
* No estimate of the height of \(D\) alone bounds every
  factorial index by a constant, since \(D\) varies.
  Neither (16.6) nor (16.7) excludes every candidate.
* Formula (17.8) requires \(P^2\mid F+1\) first.
  The boundary classes in (17.3) are not discarded as
  impossible. Their full local condition involves all
  higher valuations. Haar measure of allowed formal
  lifts is not used as a probabilistic heuristic or a
  distribution claim for \(n!\).
* The two first-order Wilson tests at length difference
  three are dependent via the cubic congruence.
  Treating them as independent would overstate the
  strength of the obstruction.

**First gap remains:** prove that the scalar collision and
the actual factorial residue are incompatible. The original
sufficient lemma in Section 9 remains unproved. The sharper
local target below is logically weaker and may succeed
even if that sufficient lemma fails.

**Next lemma (unproved).** For every \(n\ge8\) and prime
\(P>n+3\) satisfying \(f(n+2)=hP^2\), either (17.7)
fails, or the actual \(Q=(n!+1)/P^2\) fails the
local square condition (17.5).
In the nonboundary classes it suffices to prove that
at least one of the Legendre symbols of \(Q,Q-h\)
computed by (17.8) equals \(-1\); the boundary classes
require the exact valuation tests of Section 17.1.

This target is still sufficient rather than necessary
for excluding a noncoprime Brown pair: a pair may pass
all tests at its collision prime but fail to be a global
square. It is not asserted that every candidate fails
this local test. The conditional mathematical opportunity
is to relate the normalized squarefree-kernel equations
(15.1), including both small nonconstant coefficients,
to the absolute complementary factorial values in
(17.7)–(17.8). No identity making that relation
uniform has been established. In particular one cannot
use the ratio of adjacent tests again, as Section 17.2
shows that doing so recovers only the cubic condition.

Even proving this local target would leave the coprime
distance-three case, other gaps, and an isolated fourth
Brown index open. None of the present deductions excludes
a new individual index, proves the conjecture, or improves
the existing global Brown-index count.

### Additional verified references

[4] J. E. Cremona, T. A. Fisher, C. O'Neil, D. Simon,
M. Stoll, “Explicit n-descent on elliptic curves III.
Algorithms,” *Mathematics of Computation* 84 (2015),
895–922. [DOI](https://doi.org/10.1090/S0025-5718-2014-02858-5).
[Author preprint](https://mathe2.uni-bayreuth.de/stoll/papers/Explicit-Descent-III.pdf),
Sections 1 and 3, especially preprint printed p.18.
The classical descent background was opened; the proof
of the map used here was also supplied above.

[5] Levent Alpöge and Wei Ho, “The second moment of the
number of integral points on elliptic curves is bounded,”
[arXiv:1807.03761v3](https://arxiv.org/pdf/1807.03761),
Theorem 1.1, printed p.1. The full theorem statement
was opened and visually checked. Only the pointwise
integral-point bound is imported, not a family moment
or Selmer distribution result.

[6] L. Hajdu and T. Herendi, “Explicit bounds for the
solutions of elliptic equations with rational coefficients,”
*Journal of Symbolic Computation* 25 (1998), 361–366.
[Author-hosted article](https://math.unideb.hu/sites/default/files/inline-files/ellracuj.pdf),
Theorem 1, preprint printed p.2. Its constants and the
discriminant convention were opened and visually checked.
The application (16.8)–(16.9) uses the general integral
height bound, not any numerical solution procedure.

[7] Yann Bugeaud, “On the size of integer solutions of
elliptic equations,” *Bulletin of the Australian
Mathematical Society* 57 (1998), 199–206.
[DOI](https://doi.org/10.1017/S0004972700031592),
Section 2, Corollary 1, printed p.201.
The corollary and the height convention on the same
page were opened and visually checked.

The earlier references [1]–[3] remain unchanged.
All new claims are pending external review. The remote
tip, single changed path and live reservations are checked
again at handoff in the conversation.


### Continuation handoff audit

The pre-handoff remote comparison confirmed the mathematical
continuation at 414cb950b49fc63682ab9b36e44beef1b3ab296e,
with exactly this manuscript changed relative to the original
main base. The final reservation check detected one new branch,
research/web-even-reflection-norm-descent, reserved at
c867aaaf14a3b532758b6e8e632fcaffb00a6784.
Its reservation was read: it concerns the degree-halving
reflection quotient of the even factorial polynomial in
a variable-degree field, not the fixed cubic for a gap-three
pair. The two scopes remain disjoint. Main was unchanged,
and the open issue and PR lists were empty.

A final symbolic rereading clarified the product identity
in the halving proof (16.2) and that (18.2) supplies *at least*
the doubled valuation of each quotient block. These are
wording clarifications, not a new independent review.
No new computational or formal check has been performed.

---

## 20. Final continuation: quadratic class obstruction and abelian zero certificate

**AI mathematical deductions, pending independent review.** Final
continuation dated 13 December 2026, repository model tag
gpt-6.2-sol-web. GTC.16–GTC.21 are internal manuscript labels.
This section completes the reserved research investigation, not
the proof of the Brocard–Ramanujan conjecture.

The live start-of-turn audit found main unchanged at
5cd33a380926705e083a3addbebe7515b05ac389 and this branch at
58a91ac031621ba680b46fd742361ba5f106486f. No open PRs or issues
were found. The revised higher-intersection-determinants note
at ebf1bb0669277ba059c82edd238d4582256cf71a retains its
multi-index determinant scope. The character-template-distance
reservation treats fixed-modulus sign templates at one Brown
index; A6.109 concerns periods for the factorial discriminant;
factorial-order-exponent concerns its conductor class-group
kernel. None covers the present fixed-gap reduced norm equation
or the three-character certificate tied to its common exterior
prime. The other branch reservations were unchanged. Only the
existing manuscript is edited.

### 20.1 Final contributions

Continue with \(n\ge4\), \(F=n!\), \(t=n+2\),
\(R=t^3-t\), and the scalar collision
\[
R-1=hP^2,\qquad P>t+1\ \text{prime},\quad
5\le h\le n,\quad h\equiv5\pmod6.
\tag{20.1}
\]
In particular \(P\nmid h\), \(\gcd(hP,R)=1\), and \(h\) is
nonsquare. Write \(\mathcal O=\mathbb Z[\sqrt R]\).
This is a different quadratic order from the order
\(\mathbb Z[\sqrt{n!}]\) studied elsewhere in the project.

The final investigation proves the following.

* **GTC.16.** The reduced norm equation
  \(v^2-Ru^2=-h\) is locally soluble with both coordinates units
  at every finite prime. A purely local obstruction to that
  equation alone is therefore impossible.
* **GTC.17.** A primitive integral solution to this norm equation
  exists if and only if one of \(2^{\omega(h)}\) explicit
  products of split-prime classes is 2-torsion in the narrow
  class group of \(\mathcal O\). For prime-power \(h\) the
  condition simplifies exactly to
  \([\mathfrak p]^2=1\), where
  \(\mathfrak p=(P,\sqrt R-1)\).
* **GTC.18.** The same integral norm obstruction is equivalent
  to occurrence of \(h\) as an appropriately signed complete
  denominator of the ordinary continued fraction of
  \(\sqrt R\), within two periods. This is an exact criterion
  for the scalar candidate, with no factorial enumeration.
* **GTC.19.** If the class criterion passes, the original
  factorial pair exists exactly when one of its primitive
  norm-unit orbits meets an explicitly defined archimedean
  interval of relative width \(1/(2F)\). There is at most
  one orbit exponent per oriented ideal in that interval.
  This is an exact reformulation, not a bound excluding the
  interval.
* **GTC.20.** A noncoprime pair forces an absent Frobenius
  pattern in a degree-eight multiquadratic extension of
  \(\mathbb Q\). Its seven nontrivial characters are
  rational quadratic Dirichlet characters, with conductor
  less than \(4t^5\). This is a direct elementary character
  certificate independent of the variable nonabelian-field
  arguments in the main branch.
* **GTC.21.** There is an absolute \(C>0\) such that
  a hypothetical sufficiently large noncoprime gap-three pair
  forces one of those seven quadratic \(L\)-functions to have
  a zero \(\rho=\beta+i\gamma\) with
  \[
  1-\frac C{\log n}<\beta<1,\qquad
  |\gamma|<\frac C{\log n}.
  \tag{20.2}
  \]
  More precisely, either one of three base quadratic
  characters has such a zero, or one of the four other
  characters has such a **nonreal** zero. This is an
  unconditional necessary condition. Dirichlet GRH
  consequently excludes sufficiently large noncoprime
  gap-three pairs. That conditional consequence is also
  implicit in existing C5.71; we do not claim it as new.
  The direct seven-character certificate and the
  signed, shrinking zero rectangle are the additions here.

No numerical onset for GTC.21 is computed. No unconditional
nonexistence of noncoprime pairs, no individual exclusion,
and no improvement of the global Brown-index counting bound
are asserted.

## 21. The exact primitive norm obstruction

### 21.1 The reduced equation is locally soluble everywhere (GTC.16)

First \(R\) is nonsquare for every integer \(t\ge2\).
If \(t\) is even, its two odd neighbors are coprime to each
other and to \(t\). Were their product with \(t\) square,
both odd neighbors would be squares differing by two,
which is impossible. If \(t\) is odd and \(t\ge3\), then
\[
R=4t\frac{t-1}{2}\frac{t+1}{2}.
\]
The three positive factors after 4 are pairwise coprime.
The last two are consecutive positive integers and cannot
both be squares. This proves the assertion in all cases.

If the two factorial successors are squares with common
prime \(P\), then \(x=Pu,\ y=Pv\) for positive coprime
integers \(u,v\). The necessary equation is
\[
v^2-Ru^2=-h.
\tag{21.1}
\]
Conversely a solution of (21.1) with \(P^2u^2=F+1\)
gives \(P^2v^2=RF+1\).

For every rational prime \(r\ne P\), the rational solution
\((u,v)=(1/P,1/P)\) belongs to
\((\mathbb Z_r^\times)^2\) and satisfies (21.1)
exactly. At \(P\), \(R\equiv1\bmod P^2\) supplies
a unit square root \(w=\sqrt R\) in \(\mathbb Z_P\)
by Hensel's lemma. Take
\[
v=\frac{1-h}{2},\qquad
u=\frac{1+h}{2w}.
\]
Their norm is \(-h\), since
\((v+wu)(v-wu)=1\cdot(-h)\).
Both are units because \(5\le h<P-1\).
The rational solution is also positive over \(\mathbb R\).

Thus the primitive local norm tests at every finite prime
and the real place all pass, regardless of whether a Brown
pair exists. This does not say that the extra factorial
condition is locally automatic at \(P\); Section 17 shows
otherwise.

### 21.2 Narrow class group criterion (GTC.17)

Let \(G=\operatorname{Pic}^{+}(\mathcal O)\) be the group
of invertible fractional ideal classes of the order
\(\mathcal O=\mathbb Z[\sqrt R]\), modulo principal
fractional ideals with totally positive generator.
The two embeddings send \(\sqrt R\) to the positive and
negative roots, respectively. Let
\[
\kappa=[(\sqrt R-1)]\in G.
\]
This is the common narrow class of any principal ideal
with a generator having opposite signs at the two real
embeddings: multiply a generator by \(-1\) if necessary,
then its ratio with \(\sqrt R-1\) is totally positive.
Consequently \(\kappa^2=1\); \(\kappa=1\) is allowed.

For each prime \(r\mid hP\), let
\[
\mathfrak r_+=(r,\sqrt R-1),\qquad
\mathfrak r_-=(r,\sqrt R+1).
\]
Both are invertible ideals of norm \(r\) with
\(\mathfrak r_+\mathfrak r_-=r\mathcal O\).
Indeed \(r\) is odd, coprime to \(R\), and
\(R\equiv1\bmod r\); the roots \(1,-1\) are distinct,
so the displayed ideals are comaximal and their
intersection is \(r\mathcal O\). In particular
\(r\) is prime to the order discriminant \(4R\)
and hence to its conductor. Their inverse relation
in \(G\) follows because the rational generator \(r\)
is totally positive.

For clarity, the ideal factorization needed here does
not assume unique factorization of arbitrary ideals
at conductor primes. For \(r\nmid2R\) the ring
\(\mathcal O/r^j\mathcal O\) is isomorphic to
\((\mathbb Z/r^j\mathbb Z)^2\) by the two unique
simple-root lifts of \(\sqrt R\) at \(r\).
This gives the local valuations at the two ideals
and their product decomposition; ideals of norm
coprime to \(2R\) factor accordingly. For an integral
element its ideal norm is the absolute value of the
element norm, by the determinant of multiplication
on the basis \(1,\sqrt R\).

Put \(\mathfrak p=\mathfrak P_+\), and for \(r\mid h\)
write \(e_r=v_r(h)\). The element \(\sqrt R-1\)
has norm \(-hP^2\) and is divisible by the plus
ideal, not by the minus ideal, above each prime in
its norm. Consequently
\[
(\sqrt R-1)=\mathfrak p^2 J,\qquad
J=\prod_{r\mid h}\mathfrak r_+^{e_r}.
\tag{21.2}
\]

**Theorem.** There exist coprime positive integers \(u,v\)
satisfying (21.1) if and only if there exists a subset
\(S\) of the prime divisors of \(h\) such that
\[
\boxed{\quad
\left([\mathfrak p]\prod_{r\in S}
[\mathfrak r_+]^{e_r}\right)^2=1
\quad\text{in }G.\quad}
\tag{21.3}
\]

**Proof.** If \(\alpha=v+u\sqrt R\) is a primitive
solution, it has mixed signs, norm \(-h\), and its ideal
has norm \(h\). At each \(r\mid h\), both split ideals
cannot divide \(\alpha\): that would give
\(\alpha\in r\mathcal O\), contradicting primitivity.
Thus its ideal is
\[
J_S=\prod_{r\notin S,\ r\mid h}\mathfrak r_+^{e_r}
       \prod_{r\in S}\mathfrak r_-^{e_r}.
\]
In the narrow class group \([J_S]=\kappa\), while
(21.2) gives \([J]=\kappa[\mathfrak p]^{-2}\).
Using the inverse relation at each split prime,
\[
[J_S]=\kappa
\left([\mathfrak p]\prod_{r\in S}
[\mathfrak r_+]^{e_r}\right)^{-2}.
\tag{21.4}
\]
This is precisely (21.3).

Conversely, (21.3) implies \([J_S]=\kappa\), so
\(J_S=(\alpha)\) with \(\alpha\) of mixed signs,
positive in the first embedding. Because \(J_S\)
is integral, its generator belongs to \(\mathcal O\).
Its norm is \(-h\), and its two integer coefficients
are coprime: any common prime would divide \(h\)
and force both split ideals at that prime to occur.
If its rational coefficient is nonpositive, multiply
by a sufficiently large totally positive unit of the
order. Such a unit exists by Pell's theorem.
The positive real embedding grows, while the negative
conjugate tends to zero, making both coefficients
positive. The ideal and primitivity remain unchanged.
This proves the converse. \(\square\)

**Prime-power quotient corollary.** If \(h=r^e\),
the two subsets in (21.3) are empty and \(\{r\}\).
By (21.2),
\([\mathfrak p][\mathfrak r_+]^e=\kappa[\mathfrak p]^{-1}\).
Since \(\kappa^2=1\), either subset satisfies (21.3)
if and only if
\[
[\mathfrak p]^2=1.
\tag{21.5}
\]
This means order dividing two in the narrow class group
of the actual quadratic order, not its maximal order
or the ordinary class group. It is an exact integral
criterion for the reduced norm equation in this subfamily.

For general \(h\), membership of \([\mathfrak p]\)
in the subgroup generated by the displayed prime classes
and the 2-torsion subgroup is necessary. It is not
sufficient unless the specific subset condition
(21.3) is met. Genus characters alone cannot establish
(21.5): the question is whether a specified square of
a class is the identity, not whether it is a square.

## 22. Continued-fraction form and exact factorial height

### 22.1 The finite period criterion (GTC.18)

Here \(h\le t-2<\sqrt R/2\), because \(t\ge6\)
gives \(t^3-t>4(t-2)^2\). If a primitive positive
solution of (21.1) exists,
\[
0<\sqrt R-\frac vu
=\frac h{u^2(\sqrt R+v/u)}
<\frac1{2u^2}.
\tag{22.1}
\]
Legendre's continued-fraction theorem [8] implies
that \(v/u\) is a convergent of \(\sqrt R\).

Write the ordinary simple continued fraction
of \(\sqrt R\) with convergents \(p_j/q_j\) indexed
from \(j=0\), and complete quotients
\(\xi_i=(\sqrt R+m_i)/Q_i\), \(m_0=0,Q_0=1\).
The usual recursions give
\[
m_{i+1}=a_iQ_i-m_i,\qquad
Q_{i+1}=(R-m_{i+1}^2)/Q_i,\quad a_i=\lfloor\xi_i\rfloor.
\]
For every \(j\ge0\),
\[
p_j^2-Rq_j^2=(-1)^{j+1}Q_{j+1}.
\tag{22.2}
\]
For completeness, insert
\(\sqrt R=(p_j\xi_{j+1}+p_{j-1})/
(q_j\xi_{j+1}+q_{j-1})\) and compare the two rational
coefficients. This gives
\[
Rq_j-p_jm_{j+1}=Q_{j+1}p_{j-1},\qquad
p_j-q_jm_{j+1}=Q_{j+1}q_{j-1}.
\]
Multiplying respectively by \(q_j,p_j\) and subtracting
yields (22.2), using
\(p_jq_{j-1}-p_{j-1}q_j=(-1)^{j-1}\).

Convergents are primitive, so the converse holds too:
a primitive positive solution exists exactly when some
even \(j\) has \(Q_{j+1}=h\).
For the ordinary quadratic-surd period \(\ell\),
the complete quotients repeat from \(i=1\).
Thus one needs only the condition
\[
\exists\ \text{odd }i,\quad
1\le i\le 2\ell,\quad Q_i=h.
\tag{22.3}
\]
For even \(\ell\), one period suffices, while for odd
\(\ell\) the second period handles the opposite parity.
No period lengths or denominator lists are computed here.

This is equivalent to (21.3), by their separate
equivalences with primitive norm solvability.
It is a restriction on the small multiplier \(R\), not
on the period of the factorial's squarefree part studied
in A6.109.

### 22.2 Unit-orbit height gluing (GTC.19)

For every subset satisfying (21.3), choose one
generator \(\alpha_S\) of \(J_S\) with positive first
embedding and negative second embedding. Let
\(\epsilon>1\) be the least totally positive unit
of \(\mathcal O\) in its first embedding. The totally
positive unit group is infinite cyclic; this follows
from the real quadratic unit theorem and the finite
index of the order's unit subgroup in that of the
maximal order. Alternatively its positive logarithms
form a discrete nonzero subgroup, by bounding both
embeddings in a bounded interval and using Pell's theorem.
All generators of this fixed sign and ideal are
\[
\alpha=\alpha_S\epsilon^j,\qquad j\in\mathbb Z.
\tag{22.4}
\]
They all have norm \(-h\) and primitive integer
coefficients. Normalize \(\alpha_S\), if desired, by
\(\sqrt h\le\alpha_S<\epsilon\sqrt h\).

Define the real scale
\[
A_F=\frac{2\sqrt{RF}}P,\qquad
I_F=\left(A_F,\ A_F\left(1+\frac1{2F}\right)\right).
\tag{22.5}
\]

**Theorem.** Under (20.1), there is a Brown pair with
start \(n\), gap three, and common prime \(P\), if and
only if at least one of the orbits (22.4) meets \(I_F\).

**Proof.** A Brown pair gives the generator
\[
\alpha=\frac{\sqrt{RF+1}+\sqrt{R(F+1)}}P,
\]
so
\[
\frac{\alpha}{A_F}
=\frac{\sqrt{1+1/(RF)}+\sqrt{1+1/F}}2.
\]
By \(1<\sqrt{1+z}<1+z/2\) for \(z>0\),
this ratio lies strictly between 1 and \(1+1/(2F)\).
The generator is in one of the specified primitive orbits.

Conversely suppose \(\alpha=v+u\sqrt R\in I_F\).
Its conjugate is \(-h/\alpha\), and
\[
u=\frac{\alpha+h/\alpha}{2\sqrt R},
\qquad
v=\frac{\alpha-h/\alpha}{2}.
\]
Both are positive because \(A_F>\sqrt h\).
Put \(z=\alpha/A_F\) and
\[
a_F=\frac{h}{A_F^2}
=\frac{R-1}{4RF}\in(0,1/(4F)).
\]
Then the integer \(P^2u^2\) satisfies
\[
P^2u^2=F(z+a_F/z)^2.
\]
Since \(1<z<1+1/(2F)\),
\[
F<P^2u^2<
F\left(1+\frac3{4F}\right)^2
=F+\frac32+\frac9{16F}<F+2.
\]
Here \(F\ge24\) suffices. The only possible integer
is \(F+1\). Equation (21.1) now gives
\(P^2v^2=R(F+1)-hP^2=RF+1\).
Primitivity gives \(\gcd(Pu,Pv)=P\), as required.
\(\square\)

Equivalently, set
\[
\Theta_S=\frac{\log A_F-\log\alpha_S}{\log\epsilon}.
\]
The exact condition is that an integer \(j\) satisfy
\[
0<j-\Theta_S<
\frac{\log(1+1/(2F))}{\log\epsilon}
<\frac1{2F\log\epsilon}.
\tag{22.6}
\]
There are at most \(2^{\omega(h)}\) possible oriented
ideals, and at most one exponent in (22.6) per ideal.
Indeed a totally positive unit \(>1\) in this order
has integral trace \(2a\ge4\), and hence exceeds 2,
whereas the multiplicative length of \(I_F\) is less
than 2.

This is an exact archimedean formulation of the factorial
gluing problem, with precision on the scale \(1/n!\).
The reduced norm condition by itself has no such precision.
In particular the existence of a suitable class in (21.3)
does not establish (22.6), and the bound on the number of
orbits is not a proof of nonintersection with \(I_F\).

## 23. A missing pattern of rational quadratic characters (GTC.20)

Return now to an actual hypothetical noncoprime Brown pair
and its four cells from Section 3:
\[
(x-1)/2=AB,\ (x+1)/2=CD_{\rm cell},\
(y-1)/2=pAC,\ (y+1)/2=qBD_{\rm cell},
\quad pq=R.
\]
Here \(k=qD_{\rm cell}^2-pA^2\),
\(\ell=pC^2-qB^2\) and \(k\ell=R-1\).
Both \(k=Pk_0,\ell=P\ell_0\) have \(P\)-valuation
exactly one, with \(k_0\ell_0=h\).

Use the three rational squareclasses
\[
a=-R,\qquad b=-h,\qquad c=qk.
\tag{23.1}
\]
They are independent in \(\mathbb Q^\times/\mathbb Q^{\times2}\).
The two negative classes are nonsquares, and their product
\(Rh\) is nonsquare because \(\gcd(R,h)=1\) and \(h\)
is nonsquare. The third has odd valuation at \(P\),
whereas the first two have valuation zero there.
The seven nonidentity products of these classes therefore
give seven distinct primitive nonprincipal quadratic
Dirichlet characters. For any such class \(d\), write
\(\chi_d\) for the primitive character of the fundamental
discriminant of \(\mathbb Q(\sqrt d)\).
For odd primes not dividing its radicand it agrees
with the Legendre symbol.

**Theorem.** For every odd prime \(r\le n\) not dividing
\(R(R-1)\), the pattern
\[
(\chi_a(r),\chi_b(r),\chi_c(r))=(1,1,-1)
\tag{23.2}
\]
is impossible.

**Proof.** The prime \(r\) divides exactly one of the
four cells since \(ABCD_{\rm cell}=F/4\).
The corresponding diagonal equation gives one of four
nonzero square residues:
\[
\begin{array}{c|c|c}
r\text{ divides}&\text{radicand}&\text{square residue mod }r\\ \hline
A&qk&q^2D_{\rm cell}^2\\
B&p\ell&p^2C^2\\
C&-q\ell&q^2B^2\\
D_{\rm cell}&-pk&p^2A^2
\end{array}
\tag{23.3}
\]
For example \(r\mid C\) gives
\(\ell\equiv-qB^2\bmod r\), so \(-q\ell\)
is a nonzero square. The other rows follow directly
from the two diagonal identities. Nonzero follows
from the excluded primes and pairwise coprimality.

Modulo rational squares these four radicands are
exactly \(c,abc,bc,ac\), respectively. Indeed their
ratios to \(qk\) have classes \(1,Rh,-h,-R\),
since \(pq=R\) and \(k\ell=hP^2\).
Under (23.2) all four would be nonsquares modulo \(r\),
contradicting (23.3). \(\square\)

The resulting multiquadratic extension
\(\mathbb Q(\sqrt a,\sqrt b,\sqrt c)\) has degree
eight; the missing pattern is a single specified
element of its elementary abelian Galois group.
Every conductor of the seven characters is at most
\(4RhP\), since all prime factors of the relevant
squarefree radicands divide \(RhP\). Moreover
\[
RhP=\frac{R(R-1)}P<t^5.
\tag{23.4}
\]
We use the coarse uniform bound \(4t^5\), not
a lower bound or a claimed exact conductor.

This also explains directly why neither of the two
norm-one ratios \(\gamma_\pm\) in the main branch's
C5.60/C5.71 can be a square in \(\mathbb Q(\sqrt R)\):
at the two primes over \(P\), their numerator
\(P(v+u\sqrt R)\) has valuations \((1,1)\),
since its divided norm is \(-h\) coprime to \(P\).
The denominator \(\sqrt R\pm1\) has valuations
\((2,0)\) in one order or the other. Thus each ratio
has valuations \(1,-1\), up to exchanging the primes.
A square cannot have odd valuations. The same argument
works in the maximal order since \(P\nmid2R\).

## 24. Unconditional near-one zero certificate (GTC.21)

The exact absence (23.2) leads to a stronger necessary
analytic condition than just the failure of a GRH estimate.
We give the proof with absolute, unoptimized constants.

Let \(L=\log n\), and choose a fixed nonnegative
\(C^\infty\) function \(w\) supported in \((1/2,1)\)
with \(\int w(u)\,du=1\). For a Dirichlet character
or the constant function 1, set
\[
T(\chi)=\frac1L\sum_{m\ge1}
\frac{\Lambda(m)}m\,w\!\left(\frac{\log m}L\right)\chi(m).
\tag{24.1}
\]
The principal expression \(T(1)=1+o(1)\) follows
from the elementary Mertens estimate
\(\sum_{m\le x}\Lambda(m)/m=\log x+O(1)\)
and partial summation. That estimate follows in turn
from
\(\log(\lfloor x\rfloor!)=\sum_{m\le x}\Lambda(m)
\lfloor x/m\rfloor\), the Chebyshev bound
\(\sum_{m\le x}\Lambda(m)=O(x)\), and the elementary
integral estimate for \(\log(\lfloor x\rfloor!)\).

At any prime outside \(2R(R-1)\), (23.2) says
\[
(1+\chi_a(r))(1+\chi_b(r))(1-\chi_c(r))=0
\quad(r\le n).
\]
The same holds for every prime power \(r^j\le n\):
odd powers preserve the signs, and even powers give
all signs \(+1\). On these primes the primitive
characters of product squareclasses agree with the
corresponding products of the characters.
Prime powers of excluded primes contribute only
\(o(1)\) to any normalized sum (24.1): on the support
\(r^j>\sqrt n\), so the sum of their weights for each
prime is at most \(2\|w\|_\infty\log r/\sqrt n\).
Sum over prime divisors of \(2R(R-1)\), whose logarithms
sum to \(O(\log n)\), and divide by \(L\).
Expanding the pattern identity therefore gives
\[
T(1)+T(\chi_a)+T(\chi_b)+T(\chi_{ab})
-T(\chi_c)-T(\chi_{ac})-T(\chi_{bc})-T(\chi_{abc})
=o(1).
\tag{24.2}
\]

### 24.1 Uniform zero mass at the logarithmic scale

Let \(\chi\) be any of the seven primitive nonprincipal
real characters, with conductor \(Q\le4t^5\).
For \(\sigma>1\) the Hadamard product and functional
equation for its completed Dirichlet \(L\)-function
give the standard real partial-fraction identity
\[
\sum_\rho\frac{\sigma-\beta}
 {(\sigma-\beta)^2+\gamma^2}
=\frac12\log(Q/\pi)
 +\frac12\frac{\Gamma'}{\Gamma}
       \left(\frac{\sigma+\nu}2\right)
 +\operatorname{Re}\frac{L'}L(\sigma,\chi),
\tag{24.3}
\]
where \(\nu=0,1\) is its parity and the sum runs over
nontrivial zeros \(\rho=\beta+i\gamma\) with multiplicity.
This is the real, absolutely convergent version of
the classical logarithmic derivative formula [9].
For specificity, in the Hadamard product
\(e^{A+Bs}\prod_\rho(1-s/\rho)e^{s/\rho}\),
the functional equation and symmetry of the zeros
imply \(\operatorname{Re}B=-\sum_\rho
\operatorname{Re}(1/\rho)\); substituting into the
logarithmic derivative gives (24.3). The equality
can also be obtained by comparing the real logarithmic
derivatives at 0 and 1 of the completed function,
whose values there are nonzero. The real sums converge
by the usual zero count \(N(T,\chi)=O(T\log(Q(T+2)))\)
[10].

Take \(\sigma=1+1/L\).
The gamma factor is bounded on the relevant fixed
real intervals, \(\log Q=O(L)\), and the Euler product
gives
\[
\left|\frac{L'}L(\sigma,\chi)\right|
\le-\frac{\zeta'}\zeta(\sigma)=O(L).
\]
All terms on the left of (24.3) are nonnegative.
Write
\[
A_\rho=L(1-\beta),\qquad B_\rho=L\gamma,\qquad
K(A,B)=\frac{1+A}{(1+A)^2+B^2}.
\]
Then (24.3), divided by \(L\), proves the uniform bound
\[
\sum_\rho K(A_\rho,B_\rho)\le C_0
\tag{24.4}
\]
for some absolute \(C_0\), for all sufficiently large \(n\)
and all seven possible characters. This estimate does
not assume GRH, zero density, or a zero-free region
inside the critical strip.

### 24.2 Smoothed explicit formula and the shrinking rectangle

Define
\[
W(A,B)=\int w(u)e^{-Au+iBu}\,du.
\]
For the primitive nonprincipal characters the explicit
formula gives
\[
T(\chi)=-\sum_\rho W(A_\rho,B_\rho)+o(1),
\tag{24.5}
\]
uniformly for the conductors in (23.4).
Here are details of the normalization and uniform error.
Use the Mellin transform of the test
\(x^{-1}w(\log x/L)\):
\[
M(s)=L\int w(u)e^{(s-1)Lu}\,du.
\]
On a line \(\operatorname{Re}s>1\), Mellin inversion
and the absolutely convergent Euler product identify
(24.1) with the integral of
\(- (L'/L)(s,\chi)M(s)/L\), divided by \(2\pi i\).
Shift to \(\operatorname{Re}s=-1/2\).
The poles of \(-L'/L\) at nontrivial zeros have
residues minus their multiplicities; at most the
trivial zero at \(s=0\) is crossed as well.
Its normalized contribution is \(O(e^{-L/2})\).
The shift is the standard smoothed explicit-formula
argument [9]; horizontal boundaries can be taken
along heights avoiding zeros, with
\(L'/L=O(\log^2(Q(|\operatorname{Im}s|+2)))\)
on those boundaries. This follows from the usual
partial-fraction expansion and unit-interval zero
count. The smooth test has arbitrarily rapid
vertical decay by integration by parts, so these
horizontal integrals vanish.

On \(\operatorname{Re}s=-1/2\), the functional equation,
the absolutely convergent Euler product at
\(\operatorname{Re}(1-s)=3/2\), and the gamma logarithmic
derivative give
\[
L'/L(s,\chi)=O(\log(Q(|\operatorname{Im}s|+2))).
\]
There is no trivial zero on this line.
For \(s=-1/2+i\tau\), repeated integration by parts
gives, with an absolute constant depending only on
the fixed \(w\),
\[
|M(s)/L|\ll_w
\frac{e^{-3L/4}}{(1+L^2(1+\tau^2))^2}.
\]
The remaining integral is therefore
\(O_w(e^{-3L/4}\log(2Q))=o(1)\).
All residue sums converge absolutely, either by this
vertical decay and the standard zero count or by
(24.4) and the bound below. This proves (24.5).

For \(A\ge0\) and real \(B\), direct integration and
four integrations by parts give
\[
|W(A,B)|\le
C_1\frac{e^{-A/2}}{(1+A^2+B^2)^2}.
\tag{24.6}
\]
The constants depend only on \(w\) and its fourth
derivative; its compact support removes every boundary
term. Since \((1+A)^2+B^2\le2(1+A^2+B^2)\),
\[
\frac{|W(A,B)|}{K(A,B)}
\le \frac{2C_1e^{-A/2}}
{(1+A)(1+A^2+B^2)}.
\tag{24.7}
\]
In particular if \(A\ge C\) or \(|B|\ge C\),
the ratio is at most \(2C_1/(1+C^2)\).
Using (24.4), the sum of the absolute contributions
of all zeros outside the rectangle \(A<C, |B|<C\)
is at most \(2C_0C_1/(1+C^2)\), **uniformly in
the conductor and \(n\)**.

Choose a fixed absolute \(C\) so large that seven
times this bound is less than \(1/4\).
Substitution of (24.5) into (24.2), using \(T(1)=1+o(1)\),
yields
\[
1=
\sum_{d\in\{a,b,ab\}}\sum_{\rho\text{ of }L(s,\chi_d)}
 W(A_\rho,B_\rho)
-\sum_{d\in\{c,ac,bc,abc\}}
 \sum_{\rho\text{ of }L(s,\chi_d)}
 W(A_\rho,B_\rho)+o(1).
\tag{24.8}
\]
All expressions are real because the characters
are real and zeros occur in conjugate pairs.
The total contribution of the outside zeros
is less than \(1/4\) in absolute value. If no
zero lies in the rectangle, (24.8) is impossible
for sufficiently large \(n\). Thus (20.2) follows.

There is a slightly stronger signed conclusion:
if none of the three base functions has a zero
inside the rectangle and all zeros of the four
other functions inside it are real, then their
contributions in (24.8) are nonpositive, because
\(W(A,0)\ge0\). Even allowing the outside tail
and the \(o(1)\) error, they cannot sum to 1.
Hence either a base function has a zero in
the rectangle or a nonbase function has a nonreal
zero there. This proves the full GTC.21 assertion.

### 24.3 Conditional exclusion and comparison

Under GRH for the seven actual quadratic Dirichlet
\(L\)-functions, all their nontrivial zeros satisfy
\(\beta=1/2\). For sufficiently large \(n\), the
rectangle (20.2) excludes the line \(\beta=1/2\);
therefore no such noncoprime gap-three pair exists.
Full Dirichlet GRH is more than is required for this
conditional implication.

The prior main-branch C5.71 already gives a conditional
exclusion in its stated range: under Dirichlet GRH it
forces a ratio of the form \(z^4=4v^4\) with
\(v\in\mathbb Q(\sqrt R)\), which is a square in
that field. The odd valuations at \(P\) established
in Section 23 forbid this. We therefore attribute
that existing conditional conclusion to C5.71,
not to a new claim of priority. Our direct
character proof requires no passage through the
fourth-power classification and gives the
unconditional signed, near-one zero certificate
for seven explicit abelian characters.

The constant in (20.2) is absolute but not evaluated.
The argument does not exclude real zeros of the
three base functions or low nonreal zeros permitted
by known zero-free regions. Nor does it give a
counterexample to GRH without first establishing a
sufficiently large noncoprime Brown pair. No
unconditional exclusion is inferred from an
unproved zero-free hypothesis.

## 25. Final synthesis, limitations and integration handoff

### 25.1 Logical structure of the reserved case

For a start \(n\ge4\), an actual noncoprime gap-three
Brown pair forces all the following independent kinds
of restrictions:

1. **Scalar cubic:** \(f(t)=hP^2\) with the unique
   possible exterior prime \(P>t+1\), \(5\le h\le n\);
   rational-separation bounds of Sections 4 and 14.
2. **Fixed cubic field:** the exact small squarefree
   descent (15.1), the squareclass bound (15.2),
   the twist count (16.5), and effective lower bounds
   on \(D\) and its largest prime factor.
3. **Real quadratic order:** the primitive norm
   equation (21.1), exact narrow-class condition
   (21.3), and equivalent signed period test (22.3).
   Local norm solvability alone is automatic.
4. **Factorial gluing:** the complementary-factorial
   congruences (17.7)–(17.8), full local-square
   criterion (17.5), and exact global unit-orbit
   interval (22.5)–(22.6).
5. **Analytic necessity:** the absent three-character
   pattern (23.2), and consequently the shrinking
   zero rectangle (20.2) with the signed refinement.

Items 1 and 2 concern the scalar problem even when
there is no factorial solution; item 3 is an
additional norm-equation obstruction. The interval
criterion in item 4 is necessary and sufficient
after the scalar and class conditions. Item 5
requires a hypothetical actual Brown pair, rather
than merely a scalar solution or norm solution.
These are different filters and reformulations;
we have not proved their statistical independence.
Neither the analytic condition nor any other
individual necessary condition is asserted to be
sufficient.

### 25.2 Audit and first remaining gap

The final symbolic audit checked the signs and
quantifiers of the new arguments:

* For (21.1) local primitive solvability the place
  \(P\) is handled separately; using the rational
  solution at that place would be invalid.
* The quadratic order may be nonmaximal. Its narrow
  group, negative-norm principal class, and split
  ideals at primes coprime to its discriminant are
  retained. No unrestricted ideal factorization
  at conductor primes is assumed.
* The norm criterion is for primitive solutions;
  allowing common factors of the two coefficients
  would introduce additional ideal distributions.
* Continued-fraction index parity in (22.2) is
  fixed by the initial convergent and the determinant
  identity. Two periods account for odd period length.
* The small interval in (22.5) is proved sufficient
  by the integer gap \(F<P^2u^2<F+2\), not by
  treating a small real relative error as an exact
  equality.
* In (23.1) squareclass independence uses the odd
  \(P\)-valuation and nonsquare \(h\); both properties
  are essential. Prime divisors of \(2R(R-1)\) are
  removed rather than evaluated as units.
* The pattern identity includes prime powers. The
  induced primitive product characters agree only
  at unramified primes; the excluded powers have
  negligible weight on the chosen support.
* In the explicit formula the logarithmic zero
  mass, rather than a count of zeros in a fixed
  unit interval, is uniformly bounded at scale
  \(1/\log n\). This is why the rectangle has
  constant numerator \(C\), not an extra
  \(\log\log n\) factor.
* The three base functions enter the zero sum with
  the positive sign. Real zeros of the other four
  contribute with the negative sign; this justifies
  the signed alternative but not an assertion
  that a Siegel zero must occur.

The earlier cited pointwise bound of Alpöge–Ho
[5, Theorem 1.1], effective height bound of
Hajdu–Herendi [6, Theorem 1], Bugeaud's discriminant
bound [7, Section 2 and Corollary 1], and the
large-square-divisor estimate of Booker–Browning
[1, equation (1)] were reopened and checked against
the displayed source pages. The previous uses of
polynomial versus elliptic discriminants remain
consistent. No new independent proof audit or
formal verification was conducted in this final
continuation; all GTC labels remain AI deductions
pending external review.

**First remaining mathematical gap.** We cannot
prove that for every \(t\ge6\) satisfying the
scalar collision equation either (21.3) fails or
all admissible unit orbits miss the factorial
interval (22.5). In particular, no uniform
link between the fixed cubic prime ideal and the
narrow class of the split prime in the varying
real quadratic order has been established.
The exact congruence approach of Section 17 is
an alternative sufficient obstruction, not a
proved way of filling this gap.

**Recommended next lemma (unproved).** In the
subfamily \(h=r^e\), prove that for
\(R=t^3-t=1+r^eP^2\), \(P>t+1\), and \(5\le r^e\le t-2\),
the class of \((P,\sqrt R-1)\) in
\(\operatorname{Pic}^+(\mathbb Z[\sqrt R])\) has
order greater than two, or prove a uniform
factorial-interval avoidance theorem for the
remaining principal cases. The first alternative
would eliminate that whole quotient subfamily
even before the factorial condition, by (21.5).
It is explicitly an unproved sufficient target,
and may fail for scalar collisions. A uniform
zero-free result for the actual characters of
Section 23 is another sufficient analytic target.
No unproved assertion in these targets is used
elsewhere in the manuscript.

The whole Brocard–Ramanujan conjecture remains open:
even a complete exclusion of this reserved case
would leave the coprime-root distance-three case,
other distances, and a fourth isolated Brown
index. No new individual index or finite
range has been excluded in the three research
stages. This final handoff is a completion of
the reserved investigation, not a solved conjecture.

### 25.3 Additional references and attribution

[8] Classical Legendre approximation theorem for
continued fractions, as stated and proved in
[Stanford, Continued Fractions: Convergence](https://crypto.stanford.edu/pbc/notes/contfrac/converge.html).
The hypotheses of coprimality and strict
\(1/(2q^2)\) approximation are verified in (22.1).
The norm-denominator identity is proved in the text.

[9] H. Davenport, *Multiplicative Number Theory*,
3rd ed., revised by H. L. Montgomery, Springer,
2000: classical completed Dirichlet \(L\)-function,
Hadamard product, logarithmic derivative and
explicit-formula chapters. The real partial-fraction
identity and smooth normalization used in Section 24
are also derived there in the manuscript, rather
than relying on an unspecified GRH estimate.
For the standard partial-fraction/contour inputs,
see [Notes on Davenport](https://w3.impa.br/~goncalves/NotesDavenport.pdf),
Lemma 1.6 and Corollary 1.7 in the analytic
Dirichlet \(L\)-function discussion (printed p.35
of the PDF), and the completed-function Hadamard
identity discussed in
[The Distribution of Prime Numbers](https://dms.umontreal.ca/~andrew/PDF/PretendBook050111.pdf),
p.37. Only classical unconditional analytic theory
is imported.

[10] M. A. Bennett, G. Martin, K. O'Bryant and
A. Rechnitzer, “Counting zeros of Dirichlet
\(L\)-functions,” *Mathematics of Computation*
90 (2021), 1455–1482,
[arXiv:2005.02989](https://arxiv.org/abs/2005.02989),
Theorem 1.1 and Corollary 1.2. The actual theorem
statement was reopened; its uniform zero-count
bound implies the elementary unit-interval bound
used in the contour argument. No computation
from that paper is performed or reproduced here.

[R4] Main-branch
[C5.71](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-exponent-tests.md#c571--the-fourth-power-exception)
and
[C5.79](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-small-field-tests.md#c579--an-unconditional-zero-rectangle-for-the-cubic-gap).
The former already gives the stated GRH implication
in its range; the latter treats a quartic-field
zero rectangle by a different splitting argument.
Section 24 specializes to the common-exterior-prime
case and needs only rational quadratic characters.
No claim of novelty over all published literature
is made.

### 25.4 Integration recommendation and scope closure

The integrator should retain the unconditional
statements, including their hypotheses, as pair
restrictions rather than individual-index exclusions.
The most compact new claims for independent review
are the rational separation theorem (GTC.9),
fixed-field rank/point bounds (GTC.10–12), exact
class criterion (GTC.17), interval equivalence
(GTC.19), and the abelian zero certificate
(GTC.20–21). The GRH consequence should be
cross-referenced to C5.71, not promoted as a
new unconditional theorem. The local gap and
proposed next lemma must remain marked unproved.

No Lean, numerical enumeration, research code,
experiments or counterexample searches were used.
No shared index, claims database, or other agent's
manuscript was edited. No merge, force-push,
deletion or additional branch was performed.
The external local workspace instruction paths
remain unavailable as disclosed in Section 0.
The sole authorized manuscript on
research/web-gap-three-cubic-collision is the
complete research handoff. Its remote tip, commit
trailers, changed paths, and competing reservations
are verified in the final conversation handoff.

