# Polynomial–factorial counting from a congruence determinant

Date: 2026-12-10. Baseline: 1b9187c444631a7887f18b80a284ffe490832830.

Status: independently AI-reviewed written proof (`derived` for C6.5–C6.8).
The corrected statements passed the fresh review recorded in
`docs/reviews/brown-count-hostile-review.md`. No Lean verification is asserted.
All statements and arguments below are unconditional. No abc hypothesis or
December 2026 announcement is used.

## Scope and statement

Fix a polynomial
\[
P(X)=aX^r+\sum_{j=0}^{r-1}a_jX^j\in\mathbb Z[X],\qquad a\ne0,\quad r\ge2,
\]
and an integer \(s\ne0\). Define
\[
A_{P,s}(X)=\#\{2\le n\le X:\ P(x)=s\,n!
                    \text{ for at least one }x\in\mathbb Z\}.
\]
The omission of \(n=0,1\) changes any count by at most two.

### C6.8

Plain statement: There are constants \(c>0,C>0,N_0\), depending only
on \(P,s\), such that, for every integer \(N\ge N_0\) and every nonnegative
integer \(H\) satisfying
\[
0\le H\le \frac{cN}{\log(2N)},
\]
the number of solution indices in \([N,N+H]\) is at most \(C\log(2N)\).
Consequently,
\[
\#\{N\le n<2N:\ P(x)=s\,n!\text{ for some }x\in\mathbb Z\}
   \ll_{P,s}(\log(2N))^2
\]
and
\[
A_{P,s}(X)\ll_{P,s}(1+\log X)^3\qquad(X\ge2).
\]
If \(P\) has only one distinct complex root, there are only finitely many
solution indices, by the separate elementary argument below.

Proof idea: Apply the evaluation determinant C6.5 and the root-class quotient
estimate C6.6 with \(M=N!\). The fixed prime supplies a positive term of order
\(N\), while a window of length \(O(N/\log N)\) adds only that order to the
logarithmic size bound. The resulting \(O(\log N)\) points per window give
the dyadic and cumulative estimates by covering and summation. C6.7 handles
the one-root case. The complete proof, including explicit constants, is in
the sections “Explicit height and window constants” and “Dyadic and
cumulative bounds” below.

The count is over indices \(n\), not choices of signs or integer roots \(x\).
Choosing one representative \(x\) for each \(n\ge2\) produces distinct
integers, since factorials are strictly increasing on this range.

The argument combines an established congruence-determinant construction with
a root partition at one fixed prime. The construction appears in the proof of
Theorem 3 of Konyagin–Steger, §4, printed pp. 78–79 of the Russian original
[KS94], and is displayed and attributed to them in Coppersmith's lecture
[C03]. A proof with arbitrary leading coefficient and an exact floor sum is
included here. No priority claim is made.

## The exact evaluation determinant

### C6.5

Plain statement: Let \(M\ge1\) be an integer and let
\(x_1,\ldots,x_k\) be distinct integers satisfying
\[
M\mid P(x_i)\qquad(1\le i\le k).
\]
Put
\[
D=\prod_{1\le i<j\le k}(x_j-x_i),\qquad
T=\binom{k}{2},\qquad
J=J_r(k)=\sum_{j=0}^{k-1}\left\lfloor\frac jr\right\rfloor.
\]
Then
\[
M^J\mid a^J D.
\tag{D1}
\]
The exact value of \(J\) and its normalized bounds are (D2)–(D3) below.

Proof idea: Evaluate the basis \(X^iP(X)^\ell\), ordered by degree, at the
distinct integers. Its triangular change-of-basis determinant is \(a^J\),
while its columns supply \(M^J\). Grouping the floor sum into complete
blocks of length \(r\) gives its exact formula and bounds.

**Proof.** For \(0\le j<k\), write \(j=r\ell+i\) with \(0\le i<r\), and set
\[
q_j(X)=X^iP(X)^\ell.
\]
The degree of \(q_j\) is exactly \(j\), and its leading coefficient is
\(a^\ell\). The coefficient matrix taking the ordered monomial basis
\(1,X,\ldots,X^{k-1}\) to \(q_0,\ldots,q_{k-1}\) is triangular, with determinant
\[
\prod_{j=0}^{k-1}a^{\lfloor j/r\rfloor}=a^J.
\]
Therefore
\[
\det(q_j(x_i))_{\substack{1\le i\le k\\0\le j<k}}=a^JD.
\]
Every entry of column \(j\) is divisible by
\(M^{\lfloor j/r\rfloor}\). Factoring these powers from the columns proves
(D1). The determinant is nonzero because \(a\ne0\) and the \(x_i\) are distinct.
\(\square\)

This is a divisibility statement over the integers. It includes primes
dividing the leading coefficient, the content, any discriminant, and any
resultant. No prime is removed from \(M\).

**Floor-sum lemma.** If \(k=rq+u\), with \(0\le u<r\), then
\[
J=\frac{rq(q-1)}2+qu
 =\frac{k(k-r)+u(r-u)}{2r}.
\tag{D2}
\]
For \(k\ge2\),
\[
0\le \frac1r-\frac JT
 \le \frac{r-1}{r(k-1)}.
\tag{D3}
\]

**Proof.** There are \(r\) occurrences of each of
\(0,1,\ldots,q-1\), followed by \(u\) occurrences of \(q\), in the floor sum.
This proves the first expression and expansion proves the second. Term by
term, \(\lfloor j/r\rfloor\le j/r\), so \(J\le T/r\). Also (D2) gives
\[
J\ge \frac{k(k-r)}{2r},
\]
which, after division by \(T=k(k-1)/2\), proves the upper bound in (D3).
The right-hand lower bound for \(J\) may be negative when \(k<r\); this does
not affect the valid inequality (D3). \(\square\)

## One prime and its root multiplicities

### C6.6

Plain statement: For a fixed prime avoiding the leading coefficient and
the discriminant of the squarefree part of \(P\), a root class of
multiplicity \(e<r\) has precision \(\lceil E/e\rceil\) when \(p^E\mid P(x)\).
For \(k\) distinct representatives satisfying \(M\mid P(x_i)\), this gives
the strengthened determinant-quotient estimates (P1)–(P2) below, with
\(E=v_p(M)\), \(T=\binom{k}{2}\), and \(J=J_r(k)\).

Proof idea: Lift the simple root of its squarefree factor, retaining the
factor's original multiplicity \(e\). All pairwise differences then have
the required precision. Subtract the baseline \(JE\) in the nonzero
integer quotient \(a^JD/M^J\), and compare its remaining prime power with
the archimedean bound for the Vandermonde product.

Factor \(P\) over \(\mathbb Q\), choosing distinct primitive irreducible
polynomials \(F_j\in\mathbb Z[X]\):
\[
P=c\prod_{j=1}^{t}F_j^{e_j},\qquad
c\in\mathbb Z\setminus\{0\},\qquad e_j\ge1.
\tag{R1}
\]
Gauss's lemma ensures that \(c\) is an integer. Write
\[
R=\prod_{j=1}^{t}F_j,\qquad d=\deg R.
\]
In this section suppose \(d\ge2\). Then
\[
e_*=\max_j e_j<r,\qquad
\delta=\frac1{e_*}-\frac1r>0.
\tag{R2}
\]
Indeed, \(r=\sum_j e_j\deg F_j\), while \(R\) has at least two distinct
complex roots. A root of multiplicity \(r\) would account for the whole
degree and leave only one distinct root.

Choose any fixed prime \(p\) such that
\[
p\nmid a\,\operatorname{disc}(R).
\tag{R3}
\]
There is such a prime: the displayed nonzero integer has only finitely many
prime divisors, since \(R\) is squarefree over characteristic zero.
The leading coefficient of \(R\) divides a product of prime factors already
present in \(a\), so (R3) preserves its degree modulo \(p\). Reduction of \(R\)
modulo \(p\) is squarefree. In particular, different \(F_j\) have no common
root modulo \(p\), and any root of an \(F_j\) modulo \(p\) is simple.

No condition \(p\nmid s\) is needed. The proof uses \(N!\mid P(x)\), and
any additional \(p\)-divisibility supplied by \(s\) can be ignored.

If \(R\) has no root modulo \(p\), there are no solutions with \(n\ge p\):
\(p\mid n!\) would force \(p\mid P(x)\), hence \(p\mid R(x)\), because
\(p\nmid c\). This case already proves finiteness.

Otherwise partition the chosen representatives \(x\) by their root
\(\rho=x\bmod p\) of \(R\). There are at most \(d\) classes. A given root
\(\rho\) belongs to exactly one factor \(F_j\); write \(e=e_j\le e_*\).

**Root-class lemma.** Let \(E\ge1\). If
\[
x\equiv y\equiv \rho\pmod p,\qquad
p^E\mid P(x),\quad p^E\mid P(y),
\]
then
\[
p^{\lceil E/e\rceil}\mid x-y.
\tag{R4}
\]

**Proof.** The content \(c\) and every \(F_\ell(x)\) with \(\ell\ne j\)
are \(p\)-adic units. If \(P(x)\ne0\), then
\[
v_p(P(x))=e\,v_p(F_j(x)).
\]
If \(P(x)=0\), those other factors are nonzero, so \(F_j(x)=0\), and
the same divisibility conclusion holds directly. Applying this reasoning
also to \(y\), \(p^{\lceil E/e\rceil}\) divides both
\(F_j(x)\) and \(F_j(y)\).

A simple root modulo \(p\) has a unique lift to a root modulo every \(p^h\).
For completeness, if \(z_h\) is a lift modulo \(p^h\), its possible lifts
modulo \(p^{h+1}\) are \(z_h+tp^h\), \(t\bmod p\). Taylor expansion gives
\[
F_j(z_h+tp^h)\equiv F_j(z_h)+tp^hF_j'(z_h)\pmod {p^{h+1}}.
\]
Since \(F_j'(z_h)\not\equiv0\bmod p\), exactly one \(t\bmod p\) makes this
zero. Induction proves uniqueness. Thus \(x\) and \(y\) are congruent modulo
\(p^{\lceil E/e\rceil}\). \(\square\)

Repeated roots of \(P\) are therefore allowed. The lifting is applied to a
simple root of the appropriate squarefree factor \(F_j\), and its original
multiplicity \(e\) is retained in the precision \(\lceil E/e\rceil\).
Applying simple-root lifting directly to \(P\) would be invalid when \(e>1\).

#### The strengthened packing inequality

**Packing lemma.** Let \(M\ge1\), let \(p\) satisfy (R3), and let
\(x_1,\ldots,x_k\) be distinct integers in the same root class \(\rho\bmod p\).
Assume \(M\mid P(x_i)\), and put
\[
E=v_p(M),\qquad |x_i-x_j|\le B\quad(i\ne j),\qquad k\ge2.
\]
For \(e\) the multiplicity attached to \(\rho\), one has
\[
\log B\ \ge\
\frac JT(\log M-\log|a|)
+\left(\frac1e-\frac JT\right)E\log p.
\tag{P1}
\]
Consequently,
\[
\left(\frac1e-\frac1r\right)E\log p
\le
\log B-\frac{\log M}{r}+\frac{\log|a|}{r}
+\frac{(r-1)\log M}{r(k-1)}.
\tag{P2}
\]

**Proof.** By (D1),
\[
U=\frac{a^J D}{M^J}
\tag{P3}
\]
is a nonzero integer. If \(E=0\), its elementary lower bound \(|U|\ge1\)
immediately proves (P1). If \(E\ge1\), (R4) gives
\[
v_p(D)\ge T\lceil E/e\rceil.
\]
Since \(p\nmid a\),
\[
v_p(U)\ge T\lceil E/e\rceil-JE
\ge E(T/e-J).
\tag{P4}
\]
The first quantity on the right is an integer, and it is nonnegative because
\(J\le T/r\) and \(e<r\). Therefore the nonzero integer \(U\) has absolute
value at least
\[
p^{\,T\lceil E/e\rceil-JE}
 \ge \exp\bigl(E(T/e-J)\log p\bigr).
\]
Combining this with (P3) and \(|D|\le B^T\) proves (P1).

To derive (P2), put \(\varepsilon_k=1/r-J/T\). By (D3),
\[
0\le\varepsilon_k\le\frac{r-1}{r(k-1)}.
\]
The right side of (P1) is
\[
\frac{\log M}{r}-\frac{\log|a|}{r}
+\left(\frac1e-\frac1r\right)E\log p
-\varepsilon_k\bigl(\log M-\log|a|-E\log p\bigr).
\]
Because \(|a|\ge1\) and \(E\log p\ge0\), this is at least the same expression
with its final term replaced by \(-\varepsilon_k\log M\).
Using \(\log M\ge0\) now proves (P2). \(\square\)

The extra \(p\)-power in (P4) is measured in the integer quotient \(U\).
Only the amount exceeding the \(p\)-power already present in \(M^J\) is added.
Adding the full local lower bound \(T\lceil E/e\rceil\) to the baseline
\(J\log M\) would count the same divisibility twice.

## Explicit height and window constants

Set
\[
A=\sum_{j=0}^{r-1}|a_j|,\qquad
C_x=\max\left\{1,\frac{2A}{|a|},
                   \left(\frac{2|s|}{|a|}\right)^{1/r}\right\}.
\tag{H1}
\]
Every solution \(P(x)=s\,n!\), \(n\ge1\), satisfies
\[
|x|\le C_x(n!)^{1/r}.
\tag{H2}
\]
To see this, when
\(|x|\ge\max(1,2A/|a|)\), the lower-degree terms have total absolute value
at most \(A|x|^{r-1}\le |a||x|^r/2\), so
\[
|a||x|^r/2\le |P(x)|=|s|n!.
\]
For the remaining \(x\), (H2) follows directly from \(n!\ge1\) and (H1).
This argument treats both signs of \(x,s,a\).

In the case \(d\ge2\) with at least one root modulo the chosen \(p\), define
\[
\Gamma=\frac{\delta\log p}{2p},\qquad
\eta=\min\left\{\frac14,\frac{r\Gamma}{4}\right\},\qquad
C_*=\log(2C_x)+\frac{\log|a|}{r},
\tag{H3}
\]
and
\[
N_0=
\left\lceil\max\left\{2,\ 2p,\ \frac{4C_*}{\Gamma}\right\}\right\rceil,
\qquad
K=\frac{2(r-1)}{r\Gamma}.
\tag{H4}
\]
All these constants depend only on \(P,s\), with the fixed prime \(p\)
included in the choice determined by \(P\). In particular,
\(\Gamma,\eta,K>0\). No asymptotic theorem for the distribution of primes
is required.

**Explicit window bound.** For every integer \(N\ge N_0\) and every nonnegative
integer \(H\) satisfying
\[
0\le H\le \frac{\eta N}{\log(2N)},
\tag{H5}
\]
there are at most
\[
d(1+K\log N)
\tag{H6}
\]
solution indices in \([N,N+H]\).

**Proof.** Choose one integer representative \(x\) for each solution index.
They are distinct because \(N\ge2\). Since \(n\ge N\),
\[
M=N!\mid s\,n!=P(x).
\]
There are at most \(d\) root classes modulo \(p\). Consider one containing
\(k\ge2\) representatives. Since \(H\le N\), (H2) gives the pairwise bound
\[
|x_i-x_j|\le 2C_x((N+H)!)^{1/r}=B.
\]
Consequently,
\[
\log B-\frac{\log M}{r}
\le \log(2C_x)+\frac{H\log(2N)}r.
\tag{H7}
\]
Only the \(H\) factors \(N+1,\ldots,N+H\) are used in this inequality.
Also
\[
E=v_p(N!)\ge\left\lfloor\frac Np\right\rfloor\ge\frac{N}{2p}
\quad(N\ge2p),\qquad
\log(N!)\le N\log N.
\tag{H8}
\]
As \(e\le e_*\), (P2), (H7), and (H8) imply
\[
\Gamma N
\le C_*+\frac{H\log(2N)}r
+\frac{(r-1)N\log N}{r(k-1)}.
\tag{H9}
\]
The first two terms on the right are each at most \(\Gamma N/4\), by
(H4), (H5), and \(\eta\le r\Gamma/4\). Hence
\[
\frac{\Gamma N}{2}
\le \frac{(r-1)N\log N}{r(k-1)},
\qquad
k\le 1+K\log N.
\]
The same bound holds when \(k\le1\). Summing over at most \(d\) classes
proves (H6). \(\square\)

## Dyadic and cumulative bounds

Take
\[
N_1=\left\lceil
\max\left\{N_0,\ 16,\ (2/\eta)^2\right\}
\right\rceil.
\tag{G1}
\]
For \(N\ge N_1\), let
\[
h=\left\lfloor\frac{\eta N}{\log(2N)}\right\rfloor.
\]
For \(N\ge16\), \(\log(2N)\le\sqrt N\): the inequality holds at \(16\),
and \(\sqrt t-\log(2t)\) is increasing for \(t\ge16\).
Thus \(\eta N/\log(2N)\ge2\), and
\[
1\le h,\qquad
h\ge\frac{\eta N}{2\log(2N)}.
\tag{G2}
\]

Partition the integer indices in \([N,2N)\) into consecutive blocks of
at most \(h\) indices. For a block starting at \(A_0\ge N\), its endpoint
difference is at most \(h-1\), which is at most
\(\eta A_0/\log(2A_0)\). Here \(t/\log(2t)\) is increasing for \(t\ge2\).
The explicit window bound therefore applies to each block. There are at most
\[
\left\lceil\frac Nh\right\rceil
\le\frac{2\log(2N)}{\eta}+1
\]
blocks, and \(A_0<2N\). We obtain the explicit dyadic bound
\[
\#\{N\le n<2N:\ P(x)=s\,n!\text{ for some }x\in\mathbb Z\}
\le
d\left(\frac{2\log(2N)}{\eta}+1\right)
  \left(1+K\log(2N)\right).
\tag{G3}
\]
This is \(O_{P,s}((\log(2N))^2)\). The finitely many smaller \(N\) can be
absorbed into the implied constant.

To count all indices up to \(X\), sum (G3) over intervals
\([2^j,2^{j+1})\), treating indices below \(2N_1\) trivially. If
\(L=\lfloor\log_2 X\rfloor\), one valid enlarged bound is
\[
A_{P,s}(X)\le
2N_1+
d\sum_{j=0}^{L}
\left(\frac{2(j+1)\log2}{\eta}+1\right)
\left(1+K(j+1)\log2\right).
\tag{G4}
\]
The added terms from small \(j\) are nonnegative; no application of (G3)
below \(N_1\) is needed. Using
\[
\sum_{j=0}^{L}(j+1)=\frac{(L+1)(L+2)}2,\qquad
\sum_{j=0}^{L}(j+1)^2=\frac{(L+1)(L+2)(2L+3)}6
\]
proves the claimed \(O_{P,s}((1+\log X)^3)\) bound.

The three logarithms have distinct sources: the number of points allowed in
one window, the number of windows in one dyadic interval, and the number
of dyadic scales. A dyadic \(O((\log N)^2)\) bound alone does not justify a
cumulative \(O((\log X)^2)\) conclusion.

## The one-root case and other pure powers

### C6.7

Plain statement: If \(P(X)=cQ(X)^e\), with
\(c\in\mathbb Z\setminus\{0\}\), \(Q\in\mathbb Z[X]\), and \(e\ge2\),
then \(P(x)=s\,n!\) has no integer solution with
\(n>\max\{4,2|cs|\}\).

Proof idea: A Bertrand prime \(q\in(n/2,n]\) avoids \(cs\) and occurs
exactly once in \(n!\). Its valuation in \(cQ(x)^e\) is a multiple of
\(e\), giving a contradiction. The argument below first spells this out
for the one-root case, then records the general pure-power case.

If \(d=1\), the factorization (R1) is
\[
P(X)=c(uX+v)^r,
\qquad c,u,v\in\mathbb Z,\quad cu\ne0.
\tag{F1}
\]
For
\[
n>\max\{4,2|cs|\},
\]
Bertrand's theorem supplies a prime \(q\) with \(n/2<q\le n\).
For odd \(n\), apply it to \(\lfloor n/2\rfloor\); integrality still gives
\(q>n/2\). Since \(q>|cs|\), neither \(c\) nor \(s\) is divisible by \(q\).
Moreover \(v_q(n!)=1\). The equation would imply
\[
1=v_q(s\,n!)=v_q(P(x))=r\,v_q(ux+v),
\]
which is impossible for \(r\ge2\).
An integer root \(ux+v=0\) cannot occur in a solution because \(s\,n!\ne0\).
Thus (F1) has only finitely many solution indices.

The same argument applies whenever
\[
P(X)=cQ(X)^e,\qquad c\in\mathbb Z\setminus\{0\},\
Q\in\mathbb Z[X],\ e\ge2.
\]
This observation is optional: the determinant proof already covers such a
polynomial when its squarefree part has degree at least two. The separate
one-root case is essential because its multiplicity equals \(r\), and
the positive quantity \(\delta\) in (R2) would otherwise vanish.

Bertrand's theorem is the only nontrivial external existence theorem needed
for this finite case. All counting estimates in the case \(d\ge2\) use only
the existence of a prime outside a fixed finite set and the elementary
inequality \(v_p(N!)\ge\lfloor N/p\rfloor\).

## Coefficients, denominators, and limits of the scope

**Nonmonic polynomials.** Formula (D1) retains the factor \(a^J\).
The height comparison retains \(\log|a|/r\) in \(C_*\). Dropping that factor
without assuming monicity would be an error. Alternatively, the substitution
\[
y=ax,\qquad Q(y)=a^{r-1}P(y/a)
\]
produces a monic polynomial \(Q\in\mathbb Z[y]\) and the equation
\[
Q(y)=a^{r-1}s\,n!.
\]
Every original integer solution maps to an integer \(y\); allowing all
integer \(y\), rather than only multiples of \(a\), can only enlarge the
index set.

**Fixed rational coefficients and multipliers.** If \(P\in\mathbb Q[X]\)
and \(s\in\mathbb Q\setminus\{0\}\) are fixed, choose a positive integer \(D_0\)
clearing all their denominators. Then \(D_0P\in\mathbb Z[X]\),
\(D_0s\in\mathbb Z\setminus\{0\}\), and the theorem applies. A fixed
denominator constraint \(x\in D_1^{-1}\mathbb Z\) can likewise be handled
by writing \(x=y/D_1\) and clearing the fixed denominators of
\(P(y/D_1)\) and \(s\).
No claim is made for rational \(x\) with unbounded denominator.

**Primes dividing resultants or discriminants.** Such primes are permitted
in the factorial modulus \(M=N!\). They enter (D1) with their complete
valuations. Only the single extra prime \(p\) is required to avoid the
leading coefficient and the discriminant of the squarefree polynomial
\(R\). In particular, using \(\operatorname{disc}(P)\) instead of
\(\operatorname{disc}(R)\) would make the condition meaningless for a
polynomial with repeated roots.

**Fixed data.** The polynomial, its degree, coefficients, multiplier, root
partition, and chosen prime are fixed while \(N\) grows. The displayed
constants are not uniform in a varying family of polynomials.

**Counting versus finiteness.** A polylogarithmic counting bound still allows
infinitely many solutions. The proof supplies no general cutoff for \(n\),
and it does not establish the Brocard–Ramanujan classification.

## Comparison with published inputs

Bui, Pratt, and Zaharescu [BPZ23], Theorem 1.1, printed pp. 2–3, count
indices for every fixed \(P\in\mathbb Z[X]\), \(\deg P\ge2\), and fixed
nonzero integer \(s\), obtaining \(O_{P,s}(N^{33/34})\) on \([N,2N)\).
Their Remark 1.4, p. 3, allows
\(12\sqrt2-16+\varepsilon\) for each fixed sufficiently small
\(\varepsilon>0\), with the corresponding dependence on \(\varepsilon\).
Those statements impose no squarefreeness, irreducibility, or monicity
restriction. This manuscript is a separate proof candidate, and is not
claimed to follow from that published bound.

The prime-power larger sieve [G71, Theorem 1] compares congruence collisions
with the logarithmic sizes of pairwise differences. The determinant argument
above has the same product-of-differences structure. Its integral evaluation
basis supplies the full modulus divisibility even at bad primes and in the
presence of repeated polynomial roots. The extra root-class condition is
then imposed at only one good prime. The precise literature check and its
limitations are recorded in
[the literature and scope report](../docs/reviews/brown-count-literature.md).

## References

- **[BPZ23]** Hung M. Bui, Kyle Pratt, and Alexandru Zaharescu,
  *Power savings for counting solutions to polynomial-factorial equations*,
  Advances in Mathematics **422** (2023), article 109021.
  [DOI](https://doi.org/10.1016/j.aim.2023.109021).
  [Version of record, Oxford repository](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x).
  [arXiv:2204.08423v1](https://arxiv.org/abs/2204.08423v1).
- **[KS94]** S. V. Konyagin and T. Steger, *On polynomial congruences*,
  Matematicheskie Zametki **55** (1994), no. 6, 73–79;
  English translation, Mathematical Notes **55** (1994), 596–600.
  [DOI](https://doi.org/10.1007/BF02110354).
  [Primary journal archive and full-text link](https://www.mathnet.ru/eng/mzm2210).
  The relevant determinant argument is §4, printed pp. 78–79.
- **[C03]** Don Coppersmith, *Solving low degree polynomials*,
  IACR Distinguished Lecture, Asiacrypt 2003.
  [Author lecture slides hosted by IACR](https://iacr.org/publications/dl/coppersmith03/dcasia.pdf).
  See the slides headed “Existential proof” and “A second existential proof.”
- **[G71]** P. X. Gallagher, *A larger sieve*, Acta Arithmetica **18**
  (1971), 77–81, Theorem 1.
  [DOI](https://doi.org/10.4064/aa-18-1-77-81).
  [Publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/18/0/97714/a-larger-sieve).
  [Primary scanned paper](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf).
