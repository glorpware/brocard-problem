# PRO-01 — Quadratic rank, the unit relation, and the bounded-prime gap

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> The control at 736 uses the original odd-prime kernel. Section 9.6 now distinguishes rejecting lists from eligible lists.

**Date:** 2026-12-12.\
**Intended repository path:** docs/research/2026-12-12-pro-01-quadratic-rank.md.\
**Intended branch:** research/pro-01-quadratic-rank.\
**Status:** AI mathematical deductions with written proofs, pending independent human review. Two separate AI investigations reviewed the elementary reduction and the real narrow class-group identification. The finite computations explicitly marked “cross-checked” use independent character evaluation and independent linear-algebra methods. No Lean verification is claimed.

## 1. Strongest conclusions and the remaining gap

This manuscript does **not** prove that the only positive solutions of
\[
n!+1=m^2
\]
are \((4,5),(5,11),(7,71)\). It gives unconditional candidate proofs of a reduction to a single distinguished squareclass and an additional dyadic obstruction, identifies the exact kernel when the prime cutoff is removed, and reproduces and extends the requested finite experiment.

### Continuation result — an additional dyadic row

For every \(n\ge8\), define the binary row \(\rho_D\) in Section 13 and the refined kernel
\[
W_3^{(2)}=W_3\cap\ker\rho_D.
\]
The continuation proves, unconditionally as a candidate with a written proof,
\[
\boxed{F+1\text{ square and }F<f(W)
\quad\Longrightarrow\quad\delta_D\in W_3^{(2)}\setminus\{1\}.}
\]
The row is forced by \(v_2(n!)\ge7\) and the norm-one unit descent. At \(736\), the original kernel has its recorded nonidentity survivor, but the dyadic row rejects it. A stronger, explicitly computable size bound \(B_*\ge W\), defined in Section 13, also permits replacing \(F<f(W)\) by \(F<f(B_*)\).

Two independent implementations now cross-check the original kernel through **32768**, comparing **65,163** nonidentity vector records. Within this tested range, the last nonidentity original kernel is at 736 and the last refined kernel is at 727. Two independent continued-fraction constructions exclude a Brown-height integral norm-one unit at 727. The extended one-ninth test passes, but neither an eventual rank theorem nor a classification is obtained. All continuation source and commands are included in Sections 13–14.

### PRO-01-L1 — A stronger reduction, and a weaker rank target

Let \(n\ge4\), \(F=n!=Ds^2\), with \(D>1\) squarefree, and define \(S,W_1,P_3(n),W_3,W\) exactly as in Section 2. Put
\[
f(X)=16X(X+1)(2X+1)^2.
\]
Let \(K=\mathbb Q(\sqrt D)\), let \(\mathcal O_K\) be its **maximal** order, and let
\(C=\operatorname{Cl}^{+}(\mathcal O_K)\) be its narrow ideal class group.
For a product \(d\) of primes in \(S\), write
\[
\mathfrak a_d=\prod_{q\mid d}\mathfrak q_q,\qquad
\alpha(d)=[\mathfrak a_d]\in C[2],
\]
where \(\mathfrak q_q\) is the unique prime ideal above the ramified prime \(q\).
The map \(\alpha\) has a one-dimensional kernel. Denote its unique nonidentity squareclass by \(\delta_D\).

Then
\[
\boxed{F+1\text{ square and }F<f(W)\quad\Longrightarrow\quad
       \delta_D\in W_3.}
\]
In particular, either of the following excludes a Brown index:

* \(F<f(W)\) and \(W_3=\{1\}\);
* \(F<f(W)\) and there is just **one** \(p\in P_3(n)\) with
  \(\chi_p(\delta_D)=-1\).

The supplied condition \(W^4>F\) suffices. So does the weaker, non-strict condition \(64W^4\ge F\), since \(f(W)>64W^4\).
The proof in Sections 3 and 4 reconstructs the reduction; it is not assumed from the brief.

The class \(\delta_D\) is the ramified-ideal relation associated with a totally positive unit. It need not exhaust the nonidentity elements of \(W_1\). Consequently full rank on \(W_1\) is a stronger requirement than is necessary for this reduction.

### PRO-01-L2 — The exact kernel with no prime cutoff

For fixed squarefree \(D>1\), let \(W_\infty(D)\) impose the same ramified rows as \(W_1\), followed by every eligible odd prime, with no upper bound. Then
\[
W_\infty(D)=W_1(D)\cap\{1,2\}.
\]
The class \(2\) belongs to this intersection exactly when it is an allowed column and
\[
\chi_q(2)=1\quad\text{for every odd }q\mid D.
\]

For factorial cores, this gives the complete statement
\[
\boxed{
W_\infty(\operatorname{sf}(n!))=
\begin{cases}
\{1,2\},&n=2\text{ or }10,\\
\{1\},&\text{every other positive integer }n.
\end{cases}}
\]
The proof includes an effective exclusion of the blind class \(2\) for **every \(n\ge11\)**.

For each fixed factorial index \(n\ge11\), every nonidentity \(d\in W_1\) is rejected by asymptotically one half of the eligible primes as the *prime-height cutoff* tends to infinity. More strongly, the eligible rows become equidistributed on the entire dual of \(W_1\). These assertions do not bound a rejecting prime by \(n\).

There is an infinite counterfamily to an unrestricted-\(D\) version: for every prime \(q\equiv7\pmod8\), both \(D=q\) and \(D=2q\) have a permanent survivor \(d=2\). These are not asserted to occur infinitely often as factorial squarefree cores.

### PRO-01-L3 — The size premise is eventually automatic

Using Sander’s published exponential-sum theorem only in two fixed power bands,
\[
\liminf_{n\to\infty}\frac{\log W}{\log(n!)}\ge\frac9{32}>\frac14.
\]
Thus \(W^4>n!\) for all sufficiently large \(n\), unconditionally. Section 6 supplies the deduction and its analytic input. **No numerical onset is obtained.** The stronger asymptotic already recorded in the pinned repository is discussed separately.

### Initial finite result and subsequent extension

The initial cross-check below was subsequently extended through 32768 in Section 13; its original record hashes are preserved.

Independent square-table/row-elimination and Euler-power/column-reduction implementations agree on all eligible-prime sets and all nonidentity \(W_1\) products, together with every rejecting-prime list, for \(1\le n\le16384\). They compare 32,635 nonidentity vector records, including empty test sets.

In this interval the last nonidentity \(W_3\) occurs at \(n=736\). On \(737\le n\le16384\), every nonidentity \(d\in W_1\) fails at least one ninth of the eligible tests. Equality occurs at exactly \(876,926,1543\). Further exploratory computation and the complete reproduction record appear in Section 9.

**First unresolved step.** No proof here gives a rejecting prime \(p\le n\), either for every nonidentity \(d\in W_1\) or merely for \(\delta_D\), for all sufficiently large factorial indices. Therefore neither unconditional finiteness nor the exact classification follows from this manuscript.

## 2. Definitions and the binary matrix

For a positive integer \(a\), \(\operatorname{sf}(a)\) is its positive squarefree part:
\(a=\operatorname{sf}(a)b^2\) for an integer \(b>0\). Put \(F=n!\), \(D=\operatorname{sf}(F)\).
The column set \(S\) contains all primes dividing \(D\), with an additional \(2\) when
\(D\equiv3\pmod4\). Its binary vector space is represented by squarefree products of subsets of \(S\). Its group operation is
\[
d_1\star d_2=\operatorname{sf}(d_1d_2);
\]
ordinary integer multiplication without removing squares is not the vector-space operation.

For an odd prime \(p\), \(\chi_p\) denotes the Legendre symbol. The ramified rows are
\[
\begin{cases}
\chi_p(d)=1,&p\mid D,\ p\nmid d,\\
\chi_p(-(D/p)(d/p))=1,&p\mid D,\ p\mid d.
\end{cases}
\tag{2.1}
\]
All divisions in this formula are ordinary integer quotients. The products satisfying them form \(W_1\).

Define
\[
P_3(n)=\{p\le n:p\text{ odd prime},\ p\nmid D,\quad
                       8\mid p-\chi_p(D)\}.
\tag{2.2}
\]
The group \(W_3\) consists of the \(d\in W_1\) with \(\chi_p(d)=1\) for every \(p\in P_3(n)\).
Empty test sets impose no conditions; a rejection fraction with zero denominator is left undefined.
Finally,
\[
W=\prod_{\substack{p\mid D\\p>2}}p^{v_p(F)}.
\tag{2.3}
\]
This retains the **whole** odd-valuation prime-power block, not just its squarefree prime.

Here is the exact linearization used by the experiments. For any integer \(x\) with \(p\nmid x\), let \(\lambda_p(x)\in\mathbb F_2\) be \(0\) or \(1\) according as \(x\) is a residue or nonresidue modulo \(p\); this applies in particular to each prime column \(q\ne p\). For the row indexed by \(p\mid D\), the off-diagonal entry in column \(q\) is \(\lambda_p(q)\), and its entry in column \(p\) is
\[
\lambda_p(-D/p).
\tag{2.4}
\]
When the \(p\)-coordinate is zero, this is the first condition in (2.1); when it is one, multiplication of characters gives the second. Thus (2.1) is genuinely homogeneous binary linear algebra, and the identity always passes. For \(p\in P_3(n)\) the row is simply \((\lambda_p(q))_{q\in S}\).

The source convention of assigning zero to a diagonal character-table entry is only a storage convention; the actual ramified diagonal is replaced using (2.4). Evaluating a Legendre symbol at zero as if it were \(+1\) would not be a valid derivation.

## 3. Elementary proof of the supplied reduction

This section needs no class-group theorem. It works in the order
\[
R=\mathbb Z[\sqrt D],\qquad \operatorname{disc}(R)=4D.
\]
For \(D\equiv1\pmod4\), it has conductor \(2\) in \(\mathcal O_K\); otherwise it is maximal.
Write
\[
U_R^+=\{\beta\in R^\times:N_{K/\mathbb Q}(\beta)=1,\quad
                   \beta>0,\ \bar\beta>0\}.
\]
Squaring always means squaring in this totally positive, norm-one group.
A norm-\(-1\) square root does not count. For example,
\(3+2\sqrt2=(1+\sqrt2)^2\) is a square in the full unit group, but its square root has norm \(-1\).

If \(D=1\), \(F=s^2\) and \(s^2+1\) lies strictly between consecutive squares, so there is no solution. We may assume \(D>1\).

### PRO-01-L4 — The squareclass of an integral norm-one unit

Let
\[
\beta=u+v\sqrt D>1,\quad u,v>0,\quad u^2-Dv^2=1,
\qquad 2(u+1)=da^2,\quad d\text{ squarefree}.
\tag{3.1}
\]
Then \(d\) is supported on \(S\), belongs to \(W_1\), and
\[
d=1\quad\Longleftrightarrow\quad\beta\in(U_R^+)^2.
\tag{3.2}
\]

**Support.** The identity
\[
(u-1)(u+1)=Dv^2,\qquad \gcd(u-1,u+1)\mid2
\tag{3.3}
\]
shows that every odd prime outside \(D\) has even valuation in \(u+1\).
If \(D\) is odd and \(u\) is odd, either \(v_2(u+1)=1\), or
\(1+v_2(u+1)=2v_2(v)\); in both cases \(v_2(2(u+1))\) is even.
If \(D\) is odd and \(u\) is even, then \(v\) is odd and the Pell equation modulo \(4\) forces \(D\equiv3\pmod4\). This is precisely when the extra \(2\) column is needed. If \(D\) is even it already supplies that column.

**Ramified tests.** Fix odd \(p\mid D\). If \(u\equiv1\pmod p\), then \(p\nmid da\) and (3.1) gives \(da^2\equiv4\), so \(\chi_p(d)=1\).
If \(u\equiv-1\pmod p\), put \(h=v_p(v)\).
Then \(v_p(u+1)=1+2h\), \(p\mid d\), and \(v_p(a)=h\).
Divide \(da^2(u-1)=2Dv^2\) by \(p^{2h+1}\) and reduce modulo \(p\):
\[
-(d/p)(a/p^h)^2=(D/p)(v/p^h)^2\pmod p.
\]
Both parenthesized quotients are nonzero modulo \(p\); this gives exactly the second condition in (2.1).

**Squares.** If \(\beta=(x+y\sqrt D)^2\) with a root in \(U_R^+\), then
\(u=2x^2-1\) and \(2(u+1)=4x^2\).
Conversely, if \(d=1\), write \(u+1=2x^2\).
Equation (3.3) gives \(Dv^2=4x^2(x^2-1)\).
Squarefreeness of \(D\) forces \(v\) even; with \(v=2t\),
\[
Dt^2=x^2(x^2-1).
\]
For \(q^b\Vert x\), the right side has valuation \(2b\). Since \(v_q(D)\in\{0,1\}\), this forces \(v_q(t)\ge b\). Hence \(x\mid t\).
Set \(y=t/x\); then \(x^2-Dy^2=1\) and
\((x+y\sqrt D)^2=\beta\). The root is totally positive. This proves (3.2).

### PRO-01-L5 — The finite-torus character, including its exceptional case

For odd \(p\nmid D\), the group
\[
T_p=\ker\big((R/pR)^\times\xrightarrow{N}\mathbb F_p^\times\big)
\]
is cyclic of order
\[
N_p=p-\chi_p(D).
\tag{3.4}
\]
Indeed \(R/pR\) is either \(\mathbb F_p\times\mathbb F_p\) or \(\mathbb F_{p^2}\); the corresponding norm-one group has order \(p-1\) or \(p+1\).

In the following torus formulas an overbar denotes reduction modulo \(p\), rather than field conjugation. For (3.1),
\[
\boxed{\chi_p(d)=1\quad\Longleftrightarrow\quad\bar\beta\in T_p^2.}
\tag{3.5}
\]
If \(u\not\equiv-1\pmod p\), then \(a\not\equiv0\), and a norm-one square root exists exactly when
\(x^2=(u+1)/2\) has a solution. Given nonzero \(x\), set \(y=v/(2x)\); direct substitution proves both its norm and its square. Since \(2(u+1)=da^2\) with \(a\not\equiv0\), the characters \(\chi_p(2(u+1))\) and \(\chi_p(d)\) agree, and the square-root criterion is that this common value be \(+1\).

If \(u\equiv-1\pmod p\), then \(v\equiv0\) and \(\bar\beta=-1\).
Put \(h=v_p(v)\). Now \(v_p(u+1)=2h\), \(v_p(a)=h\), and division of the same integer identity by \(p^{2h}\) gives
\[
-d(a/p^h)^2=D(v/p^h)^2\pmod p.
\]
Thus \(\chi_p(d)=\chi_p(-D)\). In a cyclic group of order \(N_p\), \(-1\) is a square exactly when \(4\mid N_p\); for odd \(p\), this is exactly \(\chi_p(-D)=1\). This proves (3.5) also in the exceptional case. Direct substitution into \(\chi_p(2(u+1))\) would instead give zero and lose the argument.

### Fourth powers and the exact size obstruction

Suppose a Brown unit is a fourth power in \(U_R^+\):
\[
\alpha=m+s\sqrt D=(a+b\sqrt D)^4,\qquad a^2-Db^2=1.
\]
Set \(A=Db^2=a^2-1\). Expansion gives
\[
s=4ab(2a^2-1),\qquad F=Ds^2=16A(A+1)(2A+1)^2=f(A).
\tag{3.6}
\]
For every odd \(p\mid D\), \(a^2\equiv1\pmod p\); neither \(a\) nor \(2a^2-1\) is divisible by \(p\). Hence
\(v_p(F)=v_p(A)\), and \(W\mid A\).
As \(f\) is increasing on positive integers,
\[
F=f(A)\ge f(W)>64W^4.
\tag{3.7}
\]

Assume now \(F<f(W)\) and \(F+1=m^2\).
If \(\alpha\) is not a square in \(U_R^+\), put \(\beta=\alpha\), \(r=1\).
Otherwise take its positive norm-one integral square root \(\beta\), and put \(r=2\).
Equation (3.7) excludes a fourth power, so in either case
\[
\alpha=\beta^r,\quad r\in\{1,2\},\quad
d=d(\beta)\in W_1\setminus\{1\}.
\]
For \(p\in P_3(n)\), \(v_p(F)\) is positive and even, so \(p\mid s\).
Thus \(\bar\alpha\in\{1,-1\}\subset T_p\), and \(8\mid N_p\).
If \(\chi_p(d)=-1\), (3.5) writes \(\bar\beta=g^j\) with \(j\) odd and \(g\) a generator.
Then
\[
N_p\mid 2jr,
\]
which is impossible because \(8\mid N_p\) while \(r\in\{1,2\}\).
Therefore \(d\in W_3\setminus\{1\}\).
This proves the full-rank version of PRO-01-L1, including empty test sets.

The construction preserves the three required controls:

| \(n\) | \(D,s,m\) | Chosen \(\beta\) | \(d(\beta)\) |
|---:|---|---|---:|
| 4 | \(6,2,5\) | \(5+2\sqrt6\) | 3 |
| 5 | \(30,2,11\) | \(11+2\sqrt{30}\) | 6 |
| 7 | \(35,12,71\) | \(6+\sqrt{35}\), whose square is \(71+12\sqrt{35}\) | 14 |

At \(7\), \(\operatorname{sf}((m+1)/2)=\operatorname{sf}(36)=1\).
That upper Brown-factor squareclass is different from the descended unit class \(14\).

## 4. Exact real narrow class-group interpretation

This section identifies the order, infinity condition, and group maps explicitly. It does not import the imaginary-group quotient suggested in repository claim B5.11.

The fundamental discriminant of \(K=\mathbb Q(\sqrt D)\) is
\[
\Delta_K=
\begin{cases}D,&D\equiv1\pmod4,\\4D,&D\not\equiv1\pmod4.\end{cases}
\]
Thus \(S\) is exactly the set of its finite ramified primes, including \(2\) in the required case.
Let \(C=\operatorname{Cl}^+(\mathcal O_K)\): fractional ideals modulo principal ideals generated by an element of positive norm. In a real quadratic field, such a generator can be made totally positive by multiplication by \(-1\). Positive norm cannot be dropped from this definition.

### The ramified rows are a rational norm condition

For allowed \(d\), the odd local Hilbert symbols \((d,D)_p\) are
\[
(d,D)_p=
\begin{cases}
\chi_p(d),&p\mid D,\ p\nmid d,\\
\chi_p(-(D/p)(d/p)),&p\mid D,\ p\mid d.
\end{cases}
\tag{4.1}
\]
At every other odd prime they are \(1\), since both valuations are zero.
The real symbol is \(1\), since \(d,D>0\).
The Hilbert product formula then forces the \(2\)-adic symbol to be \(1\) whenever the displayed odd symbols are \(1\).
The local-global theorem for the conic \(x^2-Dy^2-dz^2=0\) gives
\[
W_1=\{d\text{ supported on }S:d=N_{K/\mathbb Q}(\gamma)
                              \text{ for some }\gamma\in K^\times\}.
\tag{4.2}
\]
A nonzero rational point has \(z\ne0\), because \(D\) is nonsquare, so the conic statement really does give a norm of \(d\), rather than merely an isotropic form. These are standard Hilbert-symbol and Hasse–Minkowski results; see [Su13, Lemma 10.2, Theorems 10.7 and 10.11, and Theorem 11.12].

The exact class-group form is
\[
\boxed{W_1=\alpha^{-1}(C[2]\cap2C).}
\tag{4.3}
\]
Here is a direct ideal proof. If \(N(\gamma)=d\), unique ideal factorization gives
\((\gamma)=\mathfrak a_d\mathfrak b/\bar{\mathfrak b}\):
ramified valuations are exactly those of \(\mathfrak a_d\), inert valuations vanish, and split valuations occur in opposite pairs.
Since \(\gamma\) has positive norm and
\([\bar{\mathfrak b}]=-[\mathfrak b]\),
\([\mathfrak a_d]=-2[\mathfrak b]\) in \(C\).
Conversely, if \([\mathfrak a_d]=2[\mathfrak b]\), then
\(\mathfrak a_d=\mathfrak b^2(\gamma)\) for a positive-norm \(\gamma\);
taking norms gives
\(d=N(\mathfrak b)^2N(\gamma)=N(N(\mathfrak b)\gamma)\).
Fractional ideals cause no difficulty: their norms are positive rational numbers.

Gauss’s ambiguous-class theorem gives a surjection
\[
\alpha:\mathbb F_2^S\longrightarrow C[2]
\]
with a one-dimensional kernel; a precise modern reference is [St22, Theorem 2.1, pp. 629–630, and equation (12), p. 631]. Consequently
\[
\dim_{\mathbb F_2}W_1=1+\dim_{\mathbb F_2}(C[2]\cap2C)
                    =1+r_4(C).
\tag{4.4}
\]
The relevant quotient for the Rédei map is \(C/2C\), with map
\(C[2]\to C/2C\); see [St22, equations (12)–(15), p. 631].
This also supplies a computational invariant: \(W_1\) is never zero-dimensional for a nonsquare \(D>1\).

### Why a Brown unit uses only the one-dimensional relation

For the unit \(\beta\) of Section 3, write \(2(u+1)=dt^2\) and put
\[
\gamma=\frac{\beta+1}{t}.
\]
Then
\[
\gamma^2=d\beta,\qquad N(\gamma)=d.
\tag{4.5}
\]
Because \(\gamma^2\in\mathcal O_K\), the element \(\gamma\) is integral over \(\mathcal O_K\), hence belongs to \(\mathcal O_K\).
Its ideal satisfies
\[
(\gamma)^2=(d).
\]
Since \(d\) is supported on the ramified primes, this forces
\((\gamma)=\mathfrak a_d\).
The norm is positive, so \(\alpha(d)=0\).
The constructed \(d\ne1\) must therefore equal \(\delta_D\), proving the single-class version of PRO-01-L1.

The elementary square-root argument was in \(R=\mathbb Z[\sqrt D]\); the ideals here are in the maximal order. These roles are compatible. When \(D\equiv1\pmod4\), a non-integral-coordinate element
\((a+b\sqrt D)/2\in\mathcal O_K\), with \(a,b\) odd, has half-integral \(\sqrt D\)-coefficient \(ab/2\) in its square. It cannot square to an element of \(R\).
Thus a norm-one square root of the integer-coordinate \(\beta\) cannot be introduced merely by passing to the maximal order.

This identifies a concrete weaker target. It does not make \(\delta_D\) cheap to compute: identifying the principal ramified relation can contain the difficulty of a Pell-unit computation. When \(\dim W_1>1\), linear algebra on the ramified rows alone does not identify which line is \(\ker\alpha\).

## 5. What unbounded eligible primes can and cannot detect

For odd \(p\nmid D\),
\[
8\mid p-\chi_p(D)
\quad\Longleftrightarrow\quad
\chi_p(2)=1,\quad\chi_p(-D)=1.
\tag{5.1}
\]
Indeed the left side allows exactly
\((p\bmod8,\chi_p(D))=(1,1)\) or \((7,-1)\).
These are the primes splitting completely in
\[
L_0=\mathbb Q(\sqrt2,\sqrt{-D}).
\]
In particular every eligible prime accepts \(d=2\).

### Exact densities and row span

All characters involved have conductor dividing \(M=8D\).
The characters of \(2\) and \(-D\) are independent.
For an allowed positive squarefree \(d\notin\{1,2\}\), the character of \(d\) is independent of them: a squareclass relation
\(d=2^a(-D)^b\) forces \(b=0\) by sign, and then \(d\in\{1,2\}\), a contradiction.

Thus the sign map on \((\mathbb Z/M\mathbb Z)^\times\) has eight equal fibers.
One quarter of the reduced residue classes satisfy the two eligibility signs; one eighth satisfy those signs and \(\chi_p(d)=-1\).
The prime number theorem in fixed progressions gives, as \(X\to\infty\) with \(D,d\) fixed,
\[
\#\{p\le X:\ p\text{ eligible}\}\sim\tfrac14\operatorname{Li}(X),
\]
\[
\#\{p\le X:\ p\text{ eligible},\ \chi_p(d)=-1\}
       \sim\tfrac18\operatorname{Li}(X).
\tag{5.2}
\]
For an explicit published PNT statement sufficient for this inference, see [BMOR18, Theorem 1.3, p. 431]. Summing its errors over the finitely many relevant residue classes is legitimate for fixed \(D\).

The same argument answers the dual-span formulation exactly with no height bound.
Let \(r=\dim W_1\), and let
\(t=\dim(W_1\cap\langle2\rangle)\in\{0,1\}\).
The eligible rows are equidistributed among the \(2^{r-t}\) linear functionals on \(W_1\) that annihilate its possible class \(2\), with relative frequency \(2^{-(r-t)}\) each.
Choose representatives of a basis of \(W_1/(W_1\cap\langle2\rangle)\) and add them to the two independent eligibility characters; the resulting sign map has rank \(r-t+2\), proving the assertion.
Their span is exactly that annihilator.

It follows that \(W_\infty=W_1\cap\{1,2\}\).
For \(d=2\), condition (2.1) reduces to \(\chi_q(2)=1\) at each odd \(q\mid D\), proving the criterion in PRO-01-L2.
For \(D=q\) or \(2q\), \(q\equiv7\pmod8\), the only ramified row forces the \(q\)-coordinate to zero while accepting \(2\). Hence \(W_1=W_\infty=\{1,2\}\).
There are infinitely many such \(q\) by Dirichlet’s theorem.

### Effective elimination of \(2\) for factorial cores

For every integer \(n\ge11\), there is a prime \(q\in(n/2,n]\) with \(q\equiv3\) or \(5\pmod8\).
For \(11\le n\le1023\), the finite prime chain
\[
11,19,37,67,131,251,499,997
\tag{5.3}
\]
proves this: each successive member is less than twice the preceding one, the listed residues are \(3\) or \(5\), and the last member exceeds \(1023/2\).
Trial division up to \(31\) proves primality. Appendix code checks the certificate both by trial division and by a sieve.

For \(1024\le n\le10^{10}\), Ramaré–Rumely’s Theorem 2 [RR96, p. 398], applied at \(n\) and \(n/2\), gives
\[
\theta(n;8,3)-\theta(n/2;8,3)
\ge\frac n8-2.072(\sqrt n+\sqrt{n/2})
>\frac n8-\frac{1813}{500}\sqrt n>0.
\tag{5.4}
\]
Here \(1+1/\sqrt2<7/4\) and \(\sqrt n\ge32\).
For \(n\ge10^{10}\), their Theorem 1 on the same page allows
\(\varepsilon=0.004560\) for modulus \(8\), and bounds the maximum error for all \(1\le y\le n\) by \(\varepsilon n/4\). Therefore the difference is at least
\[
\frac n8-\frac{\varepsilon n}{2}>0.
\tag{5.5}
\]
These are unconditional published estimates. The finite zero verification used in that paper is not an assumption of GRH for all zeros.

For the resulting \(q\), \(v_q(n!)=1\), since \(q>n/2\) and \(q^2>n\).
Thus \(q\mid D\), while \(\chi_q(2)=-1\). The class \(2\) fails \(W_1\).
For \(D=1\), define the empty-column group \(W_\infty(1)=\{1\}\). For \(1\le n\le10\), the squarefree cores are
\[
1,2,6,6,30,5,35,70,70,7.
\]
Inspection gives the two exceptions \(n=2,10\), completing PRO-01-L2.

This theorem has an effective onset of \(11\) for **removing the permanent blind class**, not for making the bounded kernel \(W_3\) trivial.

### Why the cutoff cannot be discarded in the Brocard reduction

The three actual Brown vectors are eventually rejected when larger primes are permitted:

| \(n\) | \(d\) | First eligible rejecting prime |
|---:|---:|---:|
| 4 | 3 | 7 |
| 5 | 6 | 17 |
| 7 | 14 | 17 |

Every entry exceeds \(n\). At such a prime one no longer knows \(p\mid s\), so the key step \(\bar\alpha\in\{\pm1\}\) in Section 3 is unavailable.
Consequently replacing “\(p\le n\)” by “some prime” would reject true solutions and invalidate the reduction.

## 6. Reconstructing eventual automaticity of the size condition

Only a published fixed-dimensional exponential-sum input is required; ordinary abc, GRH, and announced conjectural results are not used.

Sander [Sa92, Theorem 2, printed p. 13, with conventions on p. 2] proves the following bound. For fixed integer \(J\), \(1\le j=j_1<\cdots<j_r\le J\), coefficients with \(h_1\ge1\), \(H=\max|h_i|\), and \(2\le P\le x^{1/j}\),
\[
\sum_{p\le P}e\left(x\sum_{i=1}^{r}h_i p^{-j_i}\right)
\ll_J
\left(P^{1-c\Lambda(P,xH)}
+P^{(j+2)/2}x^{-1/2}+P^{5/6}H^2\right)(\log(xH))^{4J},
\tag{6.1}
\]
where \(e(z)=e^{2\pi iz}\), \(\Lambda(P,xH)=(\log P/\log(xH))^2\), and \(c>0\).
Only fixed integer frequencies and \(J\le2\) will be used.

Fix \(1/(J+1)<a<b<1/J\), put \(x=n/2\), and restrict to primes \(n^a<p\le n^b\).
For all sufficiently large \(n\), Legendre’s formula has exactly its first \(J\) terms, and
\[
v_p(n!)\equiv\sum_{j=1}^J\left\lfloor2\left\{\frac n{2p^j}\right\}\right\rfloor
                    \pmod2.
\tag{6.2}
\]
The set where this parity is odd has volume \(1/2\) in the \(J\)-torus and boundary measure zero.

For every fixed nonzero Fourier frequency, remove its zero coordinates and conjugate if necessary to make its first coefficient positive. In (6.1), at all cutoffs \(n^a\le P\le n^b\), the first term has a fixed power saving because \(\Lambda\) is bounded away from zero. The second term divided by \(P\) is at most a constant times \(n^{(bJ-1)/2}\), and the third also has a fixed power saving.
Partial summation with weight \((\log p)/p\) therefore makes every nonconstant normalized Fourier coefficient tend to zero.
Approximation of the fixed half-torus indicator by finite trigonometric polynomials gives
\[
\sum_{\substack{n^a<p\le n^b\\v_p(n!)\ \mathrm{odd}}}
 \frac{\log p}{p}
=\left(\frac{b-a}{2}+o(1)\right)\log n.
\tag{6.3}
\]
The approximation is fixed before \(n\to\infty\). No growing-dimensional equidistribution is asserted.

For every subset of primes up to \(n\), the global weight replacement error is \(O(n)\), because
\[
\left|v_p(n!)-\frac np\right|\le1+\frac n{p(p-1)}
\]
and
\[
\sum_{p\le n}\left|v_p(n!)-\frac np\right|\log p
\le\theta(n)+n\sum_{k\ge2}\frac{\log k}{k(k-1)}=O(n).
\tag{6.4}
\]
The elementary estimates
\(\sum_{p\le y}(\log p)/p=\log y+O(1)\) and
\(\log(n!)=n\log n+O(n)\) normalize (6.3).
Thus the odd-valuation blocks on each fixed band have relative mass
\((b-a)/2+o(1)\).

Use just the two disjoint bands
\[
(n^{17/32},n^{31/32}],\qquad(n^{11/32},n^{15/32}].
\tag{6.5}
\]
They lie strictly inside the \(J=1\) and \(J=2\) regimes respectively.
Their contributions give
\[
\liminf\frac{\log W}{\log F}
\ge \frac{(31-17)+(15-11)}{64}=\frac9{32}.
\tag{6.6}
\]
The omitted prime \(2\) costs at most \(n\log2=O(n)\).
This proves PRO-01-L3. There is deliberately no numerical threshold.

The pinned repository’s A11.3 gives the stronger full-mass asymptotic
\(\log W=(1/2+o(1))\log F\); its complete proof in
[the pinned A11 block-mass note](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/docs/research/A11-block-mass.md)
was read. The two-band proof above does not assume that repository claim, does not use a moving valuation modulus, and does not rely on Sander’s Theorem 3.

**Access qualification.** The session obtained Sander’s Theorem 2 directly as indexed text from the primary scanned p. 13 and compared it with the repository’s transcription. Full-PDF openings and a direct view of that printed image were unavailable. One exponent in the indexed text has an apparent OCR \(i\) for \(j\); the bound above is the transcribed theorem used in the repository. The fixed-band consequence is proposed with this precise source-access limitation, rather than presented as a fresh audit of Sander’s proof.

## 7. PRO-01-L6 — Quantitative rejecting-prime bounds and why they stop short

For \(d\notin\{1,2\}\), Section 5 produces a reduced residue class modulo \(8D\) having signs
\[
\chi_p(2)=\chi_p(-D)=1,\qquad\chi_p(d)=-1.
\]
Xylouris [X11, Theorem 1.1, p. 66] supplies an effectively computable absolute \(C\) such that its least prime satisfies
\[
p\le C(8D)^{5.18}.
\tag{7.1}
\]
This is a convenient published bound, with no claim that its exponent is best. No numerical value of \(C\) is extracted here.
For every factorial \(n\ge11\), it gives a uniform, unconditional height by which the extra rows span all of \(W_1^*\).
The height is far larger than \(n\).

For comparison only, assume Dirichlet GRH, including the zeta function.
For
\[
L=\mathbb Q(\sqrt2,\sqrt{-D},\sqrt d)
\]
the degree is \(8\), and its seven nontrivial quadratic characters have conductors dividing \(8D\).
The conductor-discriminant formula gives
\(|\operatorname{disc}(L)|\le(8D)^7\).
Bach–Sorenson [BS96, Theorem 5.1, p. 1729] then gives the explicit sufficient bound
\[
p\le(4\log|\operatorname{disc}(L)|+2.5\cdot8+5)^2
 \le(28\log(8D)+25)^2.
\tag{7.2}
\]
This is conditional. It uses no announced substitute for GRH.

For factorial cores, \(\log D=\Theta(n)\): all primes in \((n/2,n]\) divide \(D\), and \(D\) divides the primorial through \(n\), so the prime number theorem gives matching linear lower and upper bounds.
Hence (7.1) has exponential scale in \(n\), while (7.2) has quadratic scale.
Neither bound reaches the required linear cutoff.
This is a limitation of these applications, not a proof that every possible use of GRH or character sums must fail.

A least-quadratic-nonresidue theorem alone also does not specify the two extra splitting signs in (5.1). Replacing a prime witness by a composite nonresidue would not establish membership in \(P_3(n)\).

## 8. Comparison with existing work and failed approaches

### The pinned project sources

Read access was obtained at the full base
**d3214ab3cca2a42008a472f947825ba8df06fa7b**.
The GitHub main endpoint read during this session returned exactly that same commit, so the observed live main was the specified base. Ancestry in this observation is equality, not an inferred relationship between distinct tips.

The files AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, INDEX.md,
branches/B-modular.md, branches/N-factorial-norm-sieve.md, ai/B5.11.md, and claims.sql were retrieved.
The SQL dump was loaded into an in-memory SQLite database and relevant claims, sources, dependencies, and review records were inspected. The A11.3 proof and literature index were then retrieved.
The parent workspace instruction files requested by repository AGENTS.md were not present in the accessible workspace; their contents are unknown here.

| Closest item at the pinned base | Recorded scope/status | Relationship to this manuscript |
|---|---|---|
| B5.1, B5.7–B5.11 | Heuristic character-matrix and upper-factor/class-group claims | The present reduction is reconstructed for the brief’s exact kernel and for a descended unit class. It does not promote those records. |
| B5.9 | One-method projected-kernel experiment, 475–4000 | This is a different projection. Its stated onset cannot be transferred to \(W_3\); \(736\) is a nonidentity survivor here. |
| B5.11, source 183 | Heuristic; source marked unopened: Stevenhagen 2022, Section 4, Lemma 4.2 | That primary paper was opened in this session. Its precise real narrow maps support Section 4; they do not justify identifying the brief’s \(W_3\) with the proposed imaginary quotient. |
| A11.3 | Derived; recorded independent AI review | Its fixed-profile mass proof was read. Section 6 needs only two fixed bands and gives its own deduction from the published analytic input. |
| N4.67 | Derived, unconditional shortlist for polynomial-size field discriminants | A shortlist of fields in that discriminant range does not prove a rejecting prime for each factorial core. No transfer from an unconstrained-discriminant average is supplied. |
| N4.68 | Derived with Dirichlet GRH explicit in its statement | A lower bound on discriminants of factorial norm fields does not establish the present bounded-prime assertion. |
| P, P2.1, P4 | Conjecture; published search through \(10^9\); registered formal result through \(10^5\) | Those statuses were read, not rerun or re-audited here. The present finite work checks a kernel, not a new record search for Brown indices. |

The repository’s standing abc and announced-result hypotheses are not used in the unconditional deductions or in the computations. The only conditional discussion is expressly labeled GRH in Section 7. Ordinary abc implies a finiteness statement in existing work; it neither supplies a numerical classification threshold by itself nor repairs the missing prime-height estimate here.

### An exact failure of the proposed imaginary-group identification

At \(n=7\), \(D=35\), the ramified equations are
\[
x_5=0,\qquad x_2+x_5+x_7=0,
\]
and \(P_3(7)\) is empty. Hence \(W_1=W_3=\{1,14\}\).

For the maximal imaginary order in \(\mathbb Q(\sqrt{-35})\), the reduced primitive forms of discriminant \(-35\) are
\((1,1,9)\) and \((3,1,3)\), so its class group has order \(2\).
For the order \(\mathbb Z[\sqrt{-35}]\), of conductor \(2\) and discriminant \(-140\), the reduced forms are
\[
(1,0,35),(3,-2,12),(3,2,12),(4,-2,9),(4,2,9),(5,0,7),
\]
so the class group has order \(6\).
For either finite abelian group \(C_{\rm im}\),
\[
C_{\rm im}/(2C_{\rm im}+C_{\rm im}[2]+S_n)=0
\]
for every subgroup \(S_n\), since its 2-primary subgroup has order \(2\).
Neither quotient is literally \(W_3\).
The complete two-enumeration check is included below.

This is not a counterexample to B5.11 with its own upper-factor definition: at this Brown solution that upper squareclass is \(1\).
It is a counterexample to transferring that quotient identification to the brief’s preserved unit vector without constructing the map.

### Published context

Berndt and Galway [BG00] report computations through \(10^9\); their publisher/university abstract was inspected, while the full two-page paper was not accessible here.
Bui, Pratt, and Zaharescu [BPZ23, Theorem 1.1, p. 2 of the arXiv version] give an unconditional \(O(X^{33/34})\) count of Brown indices up to \(X\).
A counting bound permits an infinite sparse sequence, so it is not a finiteness or classification theorem.
The pinned project contains stronger AI-generated counting claims; no independent audit of those is asserted here.

No priority claim is made for the unit squareclass, the norm interpretation, the genus-theory framework, or the analytic deductions. The purpose is to make the exact logical chain and the remaining bounded-prime problem checkable.

### Routes that did not close the problem

1. **Unbounded prime splitting.** It completely identifies the permanent blind classes, but true Brown vectors themselves have rejecting primes above \(n\). It cannot replace the cutoff.
2. **The universally invisible class \(2\).** It disproves a generic-\(D\) full-rank theorem, but is absent from factorial \(W_1\) for \(n\ge11\). It gives no infinite factorial counterfamily.
3. **An imaginary class quotient.** The \(n=7\) control rules out the direct identification, even after changing to the conductor-2 order. The real narrow map gives the appropriate replacement.
4. **Full rank as the necessary target.** The Brown class belongs to the single unit-relation line. Killing all of \(W_1\) is stronger than needed.
5. **Fixed-\(D\) density or random-matrix intuition.** The limit \(X\to\infty\) holds with \(D\) fixed. In the target, \(D=\operatorname{sf}(n!)\) changes and \(X=n\). Exchanging these quantifiers is the unproved transfer.
6. **A one-ninth universal fraction.** The extended computation did not establish it beyond a finite range. A limiting fraction \(1/2\) for fixed \(D\) supplies no uniform one-ninth estimate at \(X=n\).
7. **Only the primes above \(\sqrt n\).** A naive mass calculation approaches the critical fraction \(1/4\); ordinary PNT without suitable uniformity does not justify summing shrinking parity bands. The two fixed-band argument in Section 6 uses a stated exponential-sum theorem to pass this barrier.

## 9. Exact experiments and reproduction record

All mathematical decisions below use integers, finite fields, or rational inequalities. Floating-point logarithms are not used to decide membership, rank, rejection counts, primality, squarehood, or the size condition.

The scripts are embedded in full in Section 12. Save each code block under its indicated filename in an empty scratch directory. The programs use only Python’s standard library and a C++20 compiler; no installation command is required.

### 9.1 Independent kernel algorithms

**Method A:** Python square tables, direct row construction, binary row elimination, and back-substitution to a nullspace basis. Factorial squarefree support is updated by trial division of each successive integer.

**Method B:** C++ Euler powers, prime-column character vectors, and column reduction carrying a lift of every dependence. The active support and character products are updated by a smallest-prime-factor sieve.

Both enumerate the whole small \(W_1\) nullspace, convert each vector to its actual ascending prime support, and record its full rejecting-prime list. The comparison uses those products, not a choice of basis or just dimensions. An ascending prime list is an exact representation of the squarefree product; decimal products for the key certificates are also given below.

The programs share the mathematical specification, as they must, but do not share character evaluation or the nullspace algorithm. Literal enumeration of the quotient formula for \(n\le64\) is an additional negative-control check.

The central commands actually run were:

```bash
g++ -O3 -std=c++20 -Wall -Wextra pro01_independent/column_euler.cpp -o pro01_independent/column_euler
python3 pro01_table.py --through 8192 --records pro01_table_8192.jsonl > pro01_table_8192.log
./pro01_independent/column_euler 8192 1 records > pro01_independent/records8192_new.txt
python3 pro01_compare.py pro01_table_8192.jsonl pro01_independent/records8192_new.txt 1 8192 > pro01_compare_8192.log
python3 pro01_table.py --through 16384 --start 8193 --records pro01_table_16384.jsonl > pro01_table_16384.log
./pro01_independent/column_euler 16384 8193 records > pro01_independent/records16384.txt
python3 pro01_compare.py pro01_table_16384.jsonl pro01_independent/records16384.txt 8193 16384 > pro01_compare_16384.log
```

The comparison outputs were:

```text
CROSS_CHECK 1 8192 P3_SETS 8192 NONIDENTITY_VECTORS 16255 PASS
TABLE_SHA256 227a8bd865eb52a37c0ec74fee5600c572d9771bf916934e9016293492297935
LAST_SURVIVOR 736
MINIMUM (876, 1, 9) ONE_NINTH_EQUALITIES [876, 926, 1543] BELOW []
CROSS_CHECK 8193 16384 P3_SETS 8192 NONIDENTITY_VECTORS 16380 PASS
TABLE_SHA256 16d4cf7e86fe57a5184667c189f28a7eb36006bd3db55517439ebce1482b891a
LAST_SURVIVOR None
MINIMUM (8606, 25, 81) ONE_NINTH_EQUALITIES [] BELOW []
```

The canonical Python JSONL hashes are:

| Range | SHA-256 |
|---|---|
| 1–8192 | 227a8bd865eb52a37c0ec74fee5600c572d9771bf916934e9016293492297935 |
| 8193–16384 | 16d4cf7e86fe57a5184667c189f28a7eb36006bd3db55517439ebce1482b891a |

The maximum observed dimension of \(W_1\) is \(4\) in both ranges. The only indices with \(2\in W_1\) are \(2,10\), matching Section 5.
The last empty \(P_3(n)\) is \(170\).
The exact list of empty sets through \(16384\) is
\[
1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,19,21,22,23,24,25,26,27,
31,32,37,38,40,46,54,57,58,59,61,62,70,85,94,113,156,170.
\]
No rejection fraction was assigned to these sets.

### 9.2 The survivor at 736

Here \(\dim W_1=3\), \(W_3\) has dimension \(1\), and
\[
P_3(736)=\{73,113,151,271,281,311,337,359\}.
\]
The unique nonidentity survivor is
\[
d=
959302939077906635140705142013177552903498218752434155045507983162472123209867564570474275013284161173770840705262811131448123.
\]
Its exact prime support is:

```text
17, 23, 29, 31, 43, 47, 97, 101, 103, 131, 139, 197, 223, 227, 229, 233, 239, 241, 373, 389, 401, 409, 419, 421, 433, 461, 463, 487, 491, 499, 503, 541, 547, 571, 587, 593, 599, 601, 607, 613, 619, 631, 647, 653, 659, 661, 677, 701, 719, 727, 733
```

Both methods accept this product in every ramified row and every displayed eligible row.
A separate exact check finds the first eligible rejecting prime at \(839>736\), with
\(D\bmod839=696\) and \(d\bmod839=302\).
This is a finite failure of bounded detection, not a Brown solution.

### 9.3 The one-ninth fraction and attempts beyond the original sample

On \(737\le n\le8192\), the exact minimum is \(1/9\); equality occurs at \(876,926,1543\).
On \(8193\le n\le16384\), the minimum is \(25/81\), first attained at \(8606\).
Thus the requested inequality holds throughout the cross-checked extension.

| \(n\) | Number of tests | Minimum number rejected | Rejecting primes for a minimizer |
|---:|---:|---:|---|
| 876 | 9 | 1 | \(337\) |
| 926 | 9 | 1 | \(337\) |
| 1543 | 18 | 2 | \(367,383\) |

For \(876\), the complete test set is
\[
\{31,47,73,193,199,337,359,401,431\},
\]
and a minimizing product is
\[
1098814518977854579489795335785047225057762962997232059074109157902057272437730940506335083737461659171833261110653736770882.
\]
Its support, as well as the minimizers at \(926\) and \(1543\), can be recovered exactly by the supplied summary script from the compared records.
The denominator counts all eligible primes, including accepting rows that happen to be zero on \(W_1\).

An exploratory Euler/column run was extended to 32768:

```bash
./pro01_independent/column_euler 32768 8193 all > pro01_independent/run32768.txt
```

Its mathematical summary was:

```text
RANGE 8193 32768 COUNT 24576 MAX_NULLITY 4
SURVIVORS
MIN_FROM_737 8606 25/81
EQUAL_ONE_NINTH
BELOW_ONE_NINTH
DETAIL n=32768 dimW1=1 P3=304 minw=167 W3nonidentity=0
```

No counterexample to the fraction or to triviality was found. At the initial checkpoint the segment **16385–32768 was one-method exploratory evidence**. The independent computation in Section 13 now cross-checks this entire segment, with its own exact output and hashes. The reported minimum 25/81 is for the combined run 8193–32768; that historical run did not separately report the minimum for 16385–32768. Section 13 now establishes that separate minimum as 25/71. This run began before output-only additions to the source, so its retained full-output hash is historical rather than a promised byte-for-byte hash of the current stdout. The mathematical loop is unchanged. Its retained output SHA-256 is 495ba3f1ec62c4d268db2c729f3026798a07c7cd23a443225a6b843b756c1fbf.

### 9.4 Negative controls and local algebra checks

The direct quotient-control script independently enumerates every column subset for \(1\le n\le64\), applies the literal two-case condition (2.1), and compares all survivors and rejects with Method B.
For the arbitrary squarefree control \(D=14\) at prime cutoff \(1000\), it gives \(W_1\setminus\{1\}=\{2\}\), with zero rejecting primes among 38 eligible tests.
For \(D=35,n=7\), removing the extra \(2\) column incorrectly collapses \(W_1\) to the identity; retaining it gives the required product \(14\).

The prime-chain and first-rejecting-prime checks use both Euler powers and square tables for the reported Brown controls.
The two independent reduced-form enumerations give the complete class-number controls in Section 8.

The finite-torus audit compares Euler characters of the squarefree unit class against an exhaustive enumeration and squaring of norm-one pairs over each finite field.
For squarefree \(2\le D\le200\), \(2\le u\le1000\), and odd primes \(p\le100\), it finds 86 positive Pell units and checks 1,942 square-character equivalences, including 36 exceptional \(u\equiv-1\pmod p\) cases.
It also verifies the fourth-power identity and divisibility at all 86 units. All assertions pass.
This finite test supports implementation and edge-case checking; the proof is Section 3, not extrapolation from these examples.

### 9.5 Exact size checks, independently evaluated

The command actually run was:

```bash
python3 pro01_audit/size_checks.py --through 16384
```

Output:

```text
range: [1, 16384]
exact factorial, W, prime lists, and inequality decisions agree: True
failures of W^4 > n!: [1, 2, 6, 10, 11, 26, 48, 49, 50, 54, 78, 79, 112, 370]
failures of 16W(W+1)(2W+1)^2 > n!: [10, 48, 49, 50, 54, 78, 112, 370]
failures of W^4 > n! in [737,limit]: []
failures of sharp condition in [737,limit]: []
```

Method A trial-factors each successive integer, updates the actual complete prime-power product W, and multiplies the factorial incrementally. Method B independently sieves primes, recomputes every Legendre valuation, rebuilds W, and evaluates math.factorial(n). The actual prime lists, W values and factorials are compared at every index. The stronger inequality is evaluated once as the factored polynomial and once as its expanded polynomial.

Both size conditions hold throughout 371–16384. In particular, combining the audited reduction with the two-method rank and size checks certifies no Brown index on 737–16384. This interval was already covered by much larger existing searches; the point here is independent verification of this particular mechanism, not a new exclusion record.

The size script SHA-256 is a6327f50f2fb5af3ad4879791b851b4270cfe674bf04c2ceb91cc841bf450f42. Its retained output SHA-256 is adf90d6a942b2ecda990ee36ce0411d3b52ee024dbb4f0dd78c81bf9a662b262.

### 9.6 Control commands and exact outputs

```bash
python3 pro01_independent/controls.py pro01_independent/records8192_new.txt
python3 pro01_theory/chain_check.py
python3 pro01_first_witness.py pro01_table_8192.jsonl
python3 pro01_theory/forms_check.py
python3 pro01_audit/audit_checks.py
```

The direct quotient-control output is:

```text
DIRECT_QUOTIENT_CONTROL: all W1 supports and rejecting lists match at n=1..64
D=14, cutoff=1000: W1nonidentity= [([2], [])] P3count= 38
DROP_EXTRA_2, D=35, cutoff=7: W1nonidentity= []
KEEP_EXTRA_2, D=35, cutoff=7: W1nonidentity= [([2, 7], [])] P3= []
```

The chain and first-witness outputs are:

```text
prime chain: [11, 19, 37, 67, 131, 251, 499, 997]
trial division and sieve agree: True
coverage 11..1023: 1013 of 1013
negative control n=10: no prime 3 or 5 mod 8 in (5,10]
Brown control: 4 D= 6 d= 3 first eligible rejecting prime= 7
Brown control: 5 D= 30 d= 6 first eligible rejecting prime= 17
Brown control: 7 D= 35 d= 14 first eligible rejecting prime= 17
n=736 first eligible rejecting prime: 839
D mod p: 696 d mod p: 302
Euler and square-table lists agree through 2000: True
```

The final chain script compares the rejecting lists through each first Brown witness. It does not compare the complete eligible lists for those controls. The 736 script compares both lists through 2000. Thus the reported leastness is checked as well.

The reduced-form output is:

```text
discriminant -35 class number 2 forms [(1, 1, 9), (3, 1, 3)]
discriminant -140 class number 6 forms [(1, 0, 35), (3, -2, 12), (3, 2, 12), (4, -2, 9), (4, 2, 9), (5, 0, 7)]
```

The finite-torus audit output is:

```text
{'squarefree_D_range': [2, 200], 'u_range': [2, 1000], 'p_range': [3, 100], 'Pell_units': 86, 'independent_torus_square_checks': 1942, 'u_minus_one_exception_checks': 36, 'fourth_power_identity_checks': 86, 'known_vectors': [3, 6, 14], 'status': 'all assertions passed'}
```

## 10. Hostile self-review and strongest remaining objection

**Could a column have been dropped at 2?** No. The support proof separates odd and even unit trace, the known \(n=7\) vector is retained, and the deliberate deletion control fails as expected.

**Could a zero Legendre argument have been counted as acceptance?** The ramified row uses two ordinary quotients, and the \(u\equiv-1\) finite-torus case is proved after dividing its even valuation. The direct formula control and 36 exceptional finite-torus cases exercise these issues.

**Is \(d=1\) equivalent to being a square in the wrong unit group?** The elementary statement is for totally positive norm-one units of the specified order. A norm-\(-1\) root is excluded, and the conductor-2 maximal-order issue is checked explicitly.

**Does a principal ideal mean a positive-norm principal ideal?** The map uses the real narrow class group. Omitting its infinity condition changes the relation. Equation (4.5) supplies a positive norm, so its principal ideal really vanishes in that group.

**Is the finite result merely agreement of ranks?** No. Full prime sets, every squarefree product support, and every rejecting-prime list agree. This still does not make the finite range infinite.

**Has a generic-discriminant average been transferred to the factorial sequence?** No such transfer is made. The fixed-\(D\) density theorem has its quantifiers stated explicitly.

**Has an ineffective or unevaluated estimate supplied a numerical onset?** No. The onset \(11\) is derived from explicit published constants and a finite prime certificate. No onset is assigned to the size asymptotic or to bounded full rank.

**What is the strongest objection left?** The argument has not reached the required prime scale. Even complete knowledge of the class group and the asymptotic rejecting density leaves open whether the one relevant character is rejected by a prime at most \(n\). A proof that begins with “for each fixed \(D\), eventually in \(X\)” and then substitutes \(D=\operatorname{sf}(n!)\), \(X=n\), contains exactly this gap.

The elementary reduction and the real narrow interpretation received independent AI hostile reviews with no substantive gap found. The primary analytic inputs were not re-proved, and no human referee or proof-assistant verification is represented by this review status.

## 11. Next lemma, delivery scope, and check status

### Next lemma to test

The smallest sufficient prime-detection target now has only one character:

> **PRO-01-NEXT (unproved).** There is an effectively specified \(N\) such that, for every \(n\ge N\), with \(D=\operatorname{sf}(n!)\) and \(\delta_D\) the unique nonzero ramified-ideal relation in \(\operatorname{Cl}^+(\mathcal O_{\mathbb Q(\sqrt D)})\), there exists an odd prime \(p\le n\), \(p\nmid D\), satisfying
> \[
> \chi_p(2)=\chi_p(-D)=1,\qquad\chi_p(\delta_D)=-1.
> \]

A weaker theorem could impose \(F<f(W)\) as an additional hypothesis and separately handle the exceptional size cases.
An eventual theorem with an unspecified onset, combined with Section 6, would imply **finiteness**.
An exact **classification** still needs effective coverage of all smaller and exceptional indices. The finite experiment does not identify the onset of an infinite theorem.

A useful immediate computational refinement is to identify \(\delta_D\) at bounded-kernel survivors such as \(736\), then ask whether the survivor is the unit relation or only a different element of \(W_1\).
Computing an entire large fundamental unit should not be assumed inexpensive.
No such global identification at \(736\) was completed. The continuation in Section 13 instead finds a dyadic obstruction to its Brown-derived class and a bounded-height unit certificate; these do not identify \(\delta_D\).

### Provenance and delivery

* Assignment: PRO-01.
* Model as exposed by the session: **ChatGPT, GPT-6 Astra Pro**. The owner subsequently specified **gpt-6-astra-pro** for commit attribution. An exact API/runtime model identifier was not independently exposed. Subagents inherit the session’s model.
* Repository access: connected GitHub integration with read/write permission; no full local checkout. The authorized shell clone failed because shell Git authentication was unavailable, so delivery uses the integration's Git-object and branch operations.
* Pinned base and observed live main: **d3214ab3cca2a42008a472f947825ba8df06fa7b**.
* Intended branch: research/pro-01-quadratic-rank.
* Only intended tracked path: docs/research/2026-12-12-pro-01-quadratic-rank.md.
* Remote authorization: after the original file delivery, the owner explicitly authorized committing and pushing this branch, continuing the research, then committing and pushing the revision and creating a pull request. The original no-PR instruction is superseded by that request. The initial checkpoint was published and read back at c920ac2a4adaa2e0854399c5f870fb011031a2d3, with sole parent equal to the pinned base. The continuation and delivery verification are recorded in Section 13.
* The manuscript is the sole delivered artifact. The computational source is embedded here; scratch scripts and source copies are not proposed as additional tracked files.
* Official claim IDs, the database, digests, shared indexes, and Lean registration were left untouched.

### Checks actually available

Python 3.12.16 and GCC/G++ 14.2.0 were observed.
The mathematical and computational checks are recorded in Section 9 and the executable appendix.
The initial manuscript's nine embedded source blocks were compared byte-for-byte, after removing trailing newlines, with the source files used in the experiments; all matched. All eight Python blocks also passed syntax parsing. No placeholder text remained and the code fences were paired.
On continuation, the original 82,904-byte manuscript was recovered from its saved text and matched SHA-256 de079c85315d249f3df1b482fb8bf1509a98f6c9f116e2ed2c5d93d62351f770 before the provenance edits in this checkpoint. The nine programs were extracted again and all eight Python blocks passed syntax parsing.
The repository consistency command, python3 -I scripts/check.py, was **not run**: the accessible source copies were not a complete checkout.
The owner-workspace command, python3 tools/check.py, was **not run**: the owner workspace was unavailable.
No Lean source was produced, no pinned Lean build was run, and no axiom audit was performed.
The manuscript makes no claim of formal verification.

## References

[BG00] Bruce C. Berndt and William F. Galway (2000), “On the Brocard–Ramanujan Diophantine equation \(n!+1=m^2\),” *The Ramanujan Journal* **4**, 41–42. [DOI: 10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276). Publisher/university abstract inspected; full paper unavailable in this session. Its computational report is comparison evidence, not a premise of the new deductions.

[BPZ23] Hung M. Bui, Kyle Pratt, and Alexandru Zaharescu (2023), “Power savings for counting solutions to polynomial-factorial equations,” *Advances in Mathematics* **422**, 109021. [DOI: 10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021); [arXiv:2204.08423](https://arxiv.org/abs/2204.08423). Theorem 1.1, p. 2 of the inspected arXiv version. Used only for context.

[St22] Peter Stevenhagen (2022; first online 2021), “Rédei reciprocity, governing fields and negative Pell,” *Mathematical Proceedings of the Cambridge Philosophical Society* **172**, 627–654. [DOI: 10.1017/S0305004121000335](https://doi.org/10.1017/S0305004121000335). Primary paper inspected, especially Section 2, Theorem 2.1, pp. 629–630; equations (12)–(15), p. 631; and Lemma 4.2, p. 634. The ramified relation and narrow group are explicit in this source. Lemma 4.2 alone is not a bounded small-prime generation theorem.

[RR96] Olivier Ramaré and Robert Rumely (1996), “Primes in arithmetic progressions,” *Mathematics of Computation* **65**(213), 397–425. [DOI: 10.1090/S0025-5718-96-00669-2](https://doi.org/10.1090/S0025-5718-96-00669-2); [author-hosted primary PDF](https://ramare-olivier.github.io/Maths/rumely.pdf). Theorems 1–2, p. 398, inspected in text and by a separate agent’s page-image check.

[BMOR18] Michael A. Bennett, Greg Martin, Kevin O’Bryant, and Andrew Rechnitzer (2018), “Explicit bounds for primes in arithmetic progressions,” *Illinois Journal of Mathematics* **62**, 427–532. [DOI: 10.1215/ijm/1552442669](https://doi.org/10.1215/ijm/1552442669); [arXiv:1802.00085](https://arxiv.org/abs/1802.00085). Primary Theorem 1.3, p. 431, inspected. Used for fixed-modulus prime densities.

[Sa92] J. W. Sander (1992), “Prime power divisors of binomial coefficients,” *Journal für die reine und angewandte Mathematik* **430**, 1–20. [DOI: 10.1515/crll.1992.430.1](https://doi.org/10.1515/crll.1992.430.1); [primary scanned theorem page](https://www.digizeitschriften.de/download/pdf/243919689_0430/log4.pdf#page=14). Theorem 2, printed p. 13; conventions on p. 2. Indexed primary theorem text inspected; full scan/image access limitation stated in Section 6. The proof of the external theorem is not independently audited here.

[X11] Triantafyllos Xylouris (2011), “On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions,” *Acta Arithmetica* **150**, 65–91. [DOI: 10.4064/aa150-1-4](https://doi.org/10.4064/aa150-1-4). Publisher primary PDF inspected, Theorem 1.1, p. 66. Supplies the effective \(5.18\) exponent used here, without a best-known claim.

[BS96] Eric Bach and Jonathan Sorenson (1996), “Explicit bounds for primes in residue classes,” *Mathematics of Computation* **65**(216), 1717–1735. [DOI: 10.1090/S0025-5718-96-00763-6](https://doi.org/10.1090/S0025-5718-96-00763-6). Theorem 5.1, p. 1729, and the conductor-discriminant formula in Section 2. Indexed text of the primary paper was inspected through author-uploaded and CiteSeerX copies; full publisher access was unavailable. The theorem is explicitly conditional on ERH/GRH.


[Su13] Andrew V. Sutherland (2013), *Introduction to Arithmetic Geometry*, MIT 18.782, lectures 10 and 11, October 8 and 10. [Lecture 10](https://math.mit.edu/classes/18.782/2013fa/LectureNotes10.pdf), Lemma 10.2 (p. 1), Theorem 10.7 (p. 2), and Theorem 10.11 (p. 4); [Lecture 11](https://math.mit.edu/classes/18.782/2013fa/LectureNotes11.pdf), Theorem 11.12 (p. 4, proof pp. 4–5). Author-written university notes inspected; they state and prove the norm criterion, odd Hilbert-symbol formula, product formula, and rational Hasse–Minkowski theorem used in Section 4.


[MS12] R. A. Mollin and A. Srinivasan (2012; electronically 2011), “Pell Equations: Non-Principal Lagrange Criteria and Central Norms,” *Canadian Mathematical Bulletin* **55**(4), 774–782. [DOI: 10.4153/CMB-2011-118-9](https://doi.org/10.4153/CMB-2011-118-9). Primary publisher PDF inspected: continued-fraction recurrences on p. 775 and Theorem 2.1, p. 776.

[Bu26] Paul Buckingham (copyright 2022–2026), *Elementary Number Theory (MATH 324)*, version 1.02, University of Alberta. [Author-written notes](https://www.math.ualberta.ca/~pbuckingham/elementary-number-theory-v1-02.pdf). Theorem 14.2 (Legendre's approximation criterion), pp. 98–99, and Theorem 14.8, p. 102; statements and proof inspected.

The continuation also uses [Su13, Lecture 10, Theorem 10.9 and Corollary 10.10, pp. 3–4] for the explicit dyadic Hilbert-symbol formula and bilinearity. That formula was inspected directly. No new conjectural input is introduced.

## 12. Complete runnable source

The large JSONL/T/V result files are deterministic outputs of the following programs.
They are compared in full by the comparison script; the manuscript records their hashes and selected exact certificates rather than embedding tens of megabytes of redundant records.

### 12.A — pro01_table.py

```python
#!/usr/bin/env python3
"""Exact independent PRO-01 check: square tables and row elimination."""

import argparse
import bisect
import hashlib
import json
import math
import sys


def primes_to(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if flags[p]:
            flags[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def positions(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def nullspace(rows, support):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length() - 1
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    free = support
    for k in pivots:
        free ^= 1 << k
    order = sorted(pivots)
    basis = []
    for f in positions(free):
        x = 1 << f
        for k in order:
            if (pivots[k] & x).bit_count() & 1:
                x |= 1 << k
        basis.append(x)
    return basis


def span(basis):
    vectors = [0]
    for b in basis:
        vectors += [v ^ b for v in vectors]
    return sorted(vectors)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--through", type=int, default=8192)
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--records", default="table_records.jsonl")
    args = ap.parse_args()
    ps = primes_to(args.through)
    index = {p: i for i, p in enumerate(ps)}
    char = {}
    for p in ps[1:]:
        squares = bytearray(p)
        for a in range(1, (p + 1) // 2):
            squares[a * a % p] = 1
        char[p] = sum(1 << j for j, q in enumerate(ps) if q != p and not squares[q % p])
    active = 0
    dmod4 = 1
    survivors, empty, two, equal, below = [], [], [], [], []
    best = None
    maxnull = 0
    digest = hashlib.sha256()
    selected = {4, 5, 7, 736, 737, 876, 926, 1543, 8192, args.through}
    with open(args.records, "w") as fout:
        for n in range(1, args.through + 1):
            # Trial division of n updates the squarefree core of n!.
            t = n
            for p in ps:
                if p * p > t:
                    break
                odd = 0
                while t % p == 0:
                    odd ^= 1
                    t //= p
                if odd:
                    active ^= 1 << index[p]
            if t > 1:
                active ^= 1 << index[t]
            if n < args.start:
                continue
            support = active
            # A product of odd primes is 3 mod4 iff an odd count is 3 mod4.
            if not active & 1:
                mod4 = sum(ps[j] % 4 == 3 for j in positions(active)) % 2
                if mod4:
                    support |= 1
            rows, tests, testrows = [], [], []
            for p in ps[1 : bisect.bisect_right(ps, n)]:
                j = index[p]
                row = char[p] & support
                symbolbit = (char[p] & active).bit_count() & 1
                if active >> j & 1:
                    diagonal = symbolbit ^ (p % 4 == 3)
                    if diagonal:
                        row |= 1 << j
                    rows.append(row)
                elif (p % 8 == 1 and not symbolbit) or (p % 8 == 7 and symbolbit):
                    tests.append(p)
                    testrows.append(row)
            basis = nullspace(rows, support)
            maxnull = max(maxnull, len(basis))
            assert len(basis) <= 24, ("enumeration cap", n, len(basis))
            vectors = span(basis)
            if 1 in vectors:
                two.append(n)
            records = []
            minw = len(tests) + 1
            zero = []
            for v in vectors[1:]:
                factors = [ps[j] for j in positions(v)]
                rejects = [
                    p for p, row in zip(tests, testrows) if (row & v).bit_count() & 1
                ]
                records.append([factors, rejects])
                minw = min(minw, len(rejects))
                if not rejects:
                    zero.append(math.prod(factors))
            records.sort(key=lambda z: z[0])
            record = [n, tests, records]
            line = json.dumps(record, separators=(",", ":")) + "\n"
            fout.write(line)
            digest.update(line.encode())
            if not tests:
                empty.append(n)
            if zero:
                survivors.append(n)
            if n >= 737 and records and tests:
                if best is None or minw * best[2] < best[1] * len(tests):
                    best = (n, minw, len(tests))
                if 9 * minw == len(tests):
                    equal.append(n)
                if 9 * minw < len(tests):
                    below.append(n)
            if n in selected:
                print(
                    "DETAIL",
                    n,
                    "dimW1",
                    len(basis),
                    "P3",
                    len(tests),
                    "minw",
                    minw,
                    "survivors",
                    zero,
                    flush=True,
                )
                print("RECORD", line.rstrip(), flush=True)
            if n % 1024 == 0:
                print("PROGRESS", n, file=sys.stderr, flush=True)
    print("RANGE", args.start, args.through)
    print("MAX_NULLITY", maxnull)
    print("SURVIVORS", survivors)
    print("EMPTY_P3", empty)
    print("CLASS_TWO", two)
    print("MIN_FROM_737", best)
    print("EQUAL_ONE_NINTH", equal)
    print("BELOW_ONE_NINTH", below)
    print("RECORD_SHA256", digest.hexdigest())


if __name__ == "__main__":
    main()
```

### 12.B — pro01_independent/column_euler.cpp

```cpp
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using Bits=vector<uint64_t>;

uint64_t modpow(uint64_t a,uint64_t e,uint64_t p){uint64_t z=1;for(;e;e>>=1,a=a*a%p)if(e&1)z=z*a%p;return z;}
int euler(int a,int p){a%=p;if(a<0)a+=p;if(!a)return 0;auto z=modpow(a,(p-1)/2,p);assert(z==1||z==uint64_t(p-1));return z==1?1:-1;}
void flip(Bits& x,int i){x[i>>6]^=uint64_t(1)<<(i&63);}
bool bit(const Bits&x,int i){return (x[i>>6]>>(i&63))&1;}
void bxor(Bits&x,const Bits&y){for(size_t i=0;i<x.size();++i)x[i]^=y[i];}
int high(const Bits&x){for(int k=int(x.size())-1;k>=0;--k)if(x[k])return k*64+63-__builtin_clzll(x[k]);return -1;}
int weight(const Bits&x){int w=0;for(auto u:x)w+=__builtin_popcountll(u);return w;}
int parityand(const Bits&x,const Bits&y){int z=0;for(size_t i=0;i<x.size();++i)z^=__builtin_parityll(x[i]&y[i]);return z;}
string product(const Bits&x,const vector<int>&pr){vector<int> d(1,1);for(int i=0;i<int(pr.size());++i)if(bit(x,i)){int carry=0;for(int &v:d){int t=v*pr[i]+carry;v=t%10;carry=t/10;}while(carry){d.push_back(carry%10);carry/=10;}}string s;for(auto it=d.rbegin();it!=d.rend();++it)s+=char('0'+*it);return s;}
string support(const Bits&x,const vector<int>&pr){string s="[";for(int i=0;i<int(pr.size());++i)if(bit(x,i)){if(s.size()>1)s+=",";s+=to_string(pr[i]);}return s+"]";}
struct Result {int n=0,k1=0,ntest=0,minw=0;Bits minx;vector<Bits> kernel, zero;vector<int> tests;};

int main(int argc,char**argv){
 int N=argc>1?stoi(argv[1]):8192; int lo=argc>2?stoi(argv[2]):1; bool all=argc>3&&string(argv[3])=="all"; bool records=argc>3&&string(argv[3])=="records";
 vector<int>spf(N+1),pr; for(int p=2;p<=N;p++)if(!spf[p]){pr.push_back(p);for(int j=p;j<=N;j+=p)if(!spf[j])spf[j]=p;}
 int T=pr.size(),L=(T+63)/64; vector<int>pi(N+1,-1);for(int i=0;i<T;i++)pi[pr[i]]=i;
 // ls[q][p] is the bit for (q/p)=-1. The self entry is conventionally zero.
 vector<Bits>ls(T,Bits(L)),rows(T,Bits(L));
 for(int q=0;q<T;q++)for(int p=1;p<T;p++)if(euler(pr[q],pr[p])==-1){flip(ls[q],p);flip(rows[p],q);}
 Bits active(L),chars(L),oddactive(L); bool mod4negative=false;
 map<int,Result> selected;
 int minN=0,minW=1,minP=0,maxk=0,firstbeyond=0;long long counted=0;vector<int>survivors,eqs,below,twos,emptytests;
 vector<Bits>base(T,Bits(L)),lift(T,Bits(L));vector<unsigned char>used(T);
 for(int n=1;n<=N;n++){
  int t=n;while(t>1){int p=spf[t],v=0;while(t%p==0)t/=p,++v;if(v&1){int j=pi[p];flip(active,j);if(j)flip(oddactive,j);bxor(chars,ls[j]);if(p%4==3)mod4negative=!mod4negative;}}
  if(n<lo)continue;
  int end=upper_bound(pr.begin(),pr.end(),n)-pr.begin(); int words=(end+63)/64;
  bool include2=bit(active,0)||mod4negative;
  fill(used.begin(),used.begin()+end,0);
  Result r;r.n=n;
  for(int q=0;q<end;q++)if((q==0&&include2)||(q&&bit(active,q))){
   Bits v(L),z(L);for(int a=0;a<words;a++)v[a]=ls[q][a]&oddactive[a];flip(z,q);
   if(q&& (bit(chars,q)^((pr[q]%4)==3)))flip(v,q);
   while(true){int p=high(v);if(p<0){r.kernel.push_back(move(z));break;}if(!used[p]){used[p]=1;base[p]=move(v);lift[p]=move(z);break;}
    for(int a=0;a<=p/64;a++)v[a]^=base[p][a];
    for(int a=0;a<words;a++)z[a]^=lift[p][a];
   }
  }
  r.k1=r.kernel.size();maxk=max(maxk,r.k1);
  for(int p=1;p<end;p++)if(!bit(active,p)&&((pr[p]%8==1&&!bit(chars,p))||(pr[p]%8==7&&bit(chars,p))))r.tests.push_back(p);
  r.ntest=r.tests.size();if(!r.ntest)emptytests.push_back(n);
  bool two=include2;for(int p=1;p<end;p++)if(bit(active,p)&&bit(ls[0],p))two=false;if(two)twos.push_back(n);
  int TL=(r.ntest+63)/64;
  vector<Bits>images;for(auto&z:r.kernel){Bits y(TL);for(int h=0;h<r.ntest;h++)if(parityand(z,rows[r.tests[h]]))flip(y,h);images.push_back(move(y));}
  if(r.k1>24){cerr<<"ABORT nullity exceeds 24 at "<<n<<"\n";return 2;}
  r.minw=r.ntest+1;r.minx=Bits(L);Bits y(TL),z(L);
  vector<pair<Bits,Bits>> rec;
  uint64_t count=uint64_t(1)<<r.k1;
  for(uint64_t mask=1;mask<count;mask++){
   int change=__builtin_ctzll(mask);bxor(y,images[change]);bxor(z,r.kernel[change]);int w=weight(y);
   if(w<r.minw){r.minw=w;r.minx=z;}
   if(w==0)r.zero.push_back(z);
   if(records)rec.push_back({z,y});
  }
  if(records){cout<<"T "<<n<<" [";for(int h=0;h<r.ntest;h++){if(h)cout<<",";cout<<pr[r.tests[h]];}cout<<"]\n";
   sort(rec.begin(),rec.end(),[](auto&a,auto&b){return lexicographical_compare(a.first.rbegin(),a.first.rend(),b.first.rbegin(),b.first.rend());});
   for(auto &[x,j]:rec){cout<<"V "<<n<<" "<<support(x,pr)<<" [";bool first=true;for(int h=0;h<r.ntest;h++)if(bit(j,h)){if(!first)cout<<",";cout<<pr[r.tests[h]];first=false;}cout<<"]\n";}}
  ++counted;
  if(!r.zero.empty())survivors.push_back(n);
  if(n>=737&&r.k1&&r.ntest){
   if(minP==0||int64_t(r.minw)*minP<int64_t(minW)*r.ntest){minN=n;minW=r.minw;minP=r.ntest;}
   if(9*r.minw==r.ntest)eqs.push_back(n);
   if(9*r.minw<r.ntest)below.push_back(n);
   if(n>8192&&!firstbeyond&&9*r.minw<r.ntest){firstbeyond=n;selected[n]=r;}
  }
  if(n==4||n==5||n==7||n==736||n==737||n==876||n==926||n==1543||n==8192||n==N)selected[n]=r;
  if(all)cout<<"ROW "<<n<<" "<<r.k1<<" "<<r.ntest<<" "<<r.minw<<" "<<r.zero.size()<<"\n";
  if(n%1024==0)cerr<<"PROGRESS "<<n<<" maxnull "<<maxk<<"\n";
 }
 cout<<"RANGE "<<lo<<" "<<N<<" COUNT "<<counted<<" MAX_NULLITY "<<maxk<<"\n";
 cout<<"SURVIVORS";for(int n:survivors)cout<<" "<<n;cout<<"\n";
 cout<<"MIN_FROM_737 "<<minN<<" "<<minW<<"/"<<minP<<"\nEQUAL_ONE_NINTH";for(int n:eqs)cout<<" "<<n;cout<<"\nBELOW_ONE_NINTH";for(int n:below)cout<<" "<<n;cout<<"\n";
 cout<<"TWO_IN_W1";for(int n:twos)cout<<" "<<n;cout<<"\nEMPTY_TESTS";for(int n:emptytests)cout<<" "<<n;cout<<"\n";
 for(auto&[n,r]:selected){cout<<"DETAIL n="<<n<<" dimW1="<<r.k1<<" P3="<<r.ntest<<" minw="<<r.minw<<" W3nonidentity="<<r.zero.size()<<"\n";
  cout<<"MIN_PRODUCT "<<product(r.minx,pr)<<" FACTORS "<<support(r.minx,pr)<<"\nTEST_PRIMES";for(int p:r.tests)cout<<" "<<pr[p];cout<<"\nREJECTING";for(int p:r.tests)if(parityand(r.minx,rows[p]))cout<<" "<<pr[p];cout<<"\n";
  for(auto&z:r.kernel)cout<<"W1_BASIS "<<product(z,pr)<<" FACTORS "<<support(z,pr)<<"\n";
  for(auto&z:r.zero)cout<<"SURVIVOR_PRODUCT "<<product(z,pr)<<" FACTORS "<<support(z,pr)<<"\n";
 }
}
```

### 12.C — pro01_compare.py

```python
#!/usr/bin/env python3
"""Compare complete prime sets and actual squarefree-vector supports."""

import collections
import hashlib
import json
import math
import sys


def compare(table_file, column_file, lo, hi):
    with open(table_file, "rb") as f:
        raw = f.read()
    rows = [json.loads(line) for line in raw.splitlines()]
    table = {r[0]: r for r in rows}
    assert len(rows) == len(table) == hi - lo + 1
    assert sorted(table) == list(range(lo, hi + 1))
    vectors = collections.defaultdict(list)
    tests = {}
    with open(column_file) as f:
        for line in f:
            if line.startswith("V "):
                _, n, support, rejected = line.split()
                vectors[int(n)].append([json.loads(support), json.loads(rejected)])
            elif line.startswith("T "):
                _, n, primes = line.split()
                assert int(n) not in tests
                tests[int(n)] = json.loads(primes)
    assert sorted(tests) == list(range(lo, hi + 1))
    count = 0
    for n, (_, ps, records) in table.items():
        assert tests[n] == ps, ("eligible primes", n)
        assert sorted(vectors[n], key=lambda z: z[0]) == records, ("vectors", n)
        assert len({tuple(s) for s, r in records}) == len(records)
        assert len(records) + 1 == 1 << ((len(records) + 1).bit_length() - 1)
        count += len(records)
    print(
        "CROSS_CHECK",
        lo,
        hi,
        "P3_SETS",
        len(table),
        "NONIDENTITY_VECTORS",
        count,
        "PASS",
    )
    print("TABLE_SHA256", hashlib.sha256(raw).hexdigest())
    survivors = [n for n, (_, ps, rs) in table.items() if any(not r for s, r in rs)]
    best = None
    equal = []
    below = []
    for n, (_, ps, rs) in table.items():
        if n < 737 or not ps or not rs:
            continue
        w = min(len(r) for s, r in rs)
        if best is None or w * best[2] < best[1] * len(ps):
            best = (n, w, len(ps))
        if 9 * w == len(ps):
            equal.append(n)
        if 9 * w < len(ps):
            below.append(n)
    print("LAST_SURVIVOR", max(survivors, default=None))
    print("MINIMUM", best, "ONE_NINTH_EQUALITIES", equal, "BELOW", below)
    for n in [736, 876, 926, 1543]:
        if n not in table:
            continue
        _, ps, rs = table[n]
        w = min(len(r) for s, r in rs)
        print("CERTIFICATE", n, "P3", ps)
        for s, r in rs:
            if len(r) == w:
                print("PRODUCT", math.prod(s), "SUPPORT", s, "REJECTS", r)


if __name__ == "__main__":
    assert len(sys.argv) == 5, "table.jsonl columns.txt start end"
    compare(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
```

### 12.D — pro01_independent/controls.py

```python
#!/usr/bin/env python3
import ast, math, sys


def primes(N):
    s = bytearray(b"\x01") * (N + 1)
    s[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(N) + 1):
        if s[p]:
            s[p * p : N + 1 : p] = b"\x00" * (((N - p * p) // p) + 1)
    return [p for p in range(2, N + 1) if s[p]]


def chi(a, p):
    x = pow(a, (p - 1) // 2, p)
    return 0 if x == 0 else (1 if x == 1 else -1)


def direct(D, N, extra=True):
    ps = primes(max(D.bit_length(), N))
    # This control is only called with factorial kernels, whose factors are <=N,
    # or D=14,N=1000. Do not treat this factorization bound as general purpose.
    supp = [p for p in ps if D % p == 0]
    t = D
    for p in supp:
        t //= p
    assert t == 1
    S = sorted(set(supp + ([2] if extra and D % 4 == 3 else [])))
    tests = [p for p in ps if 2 < p <= N and D % p and (p - chi(D, p)) % 8 == 0]
    out = []
    for mask in range(1, 1 << len(S)):
        f = [p for j, p in enumerate(S) if mask >> j & 1]
        d = math.prod(f)
        if all(
            chi(d, p) == 1 if d % p else chi(-(D // p) * (d // p), p) == 1
            for p in supp
            if p > 2
        ):
            reject = [p for p in tests if chi(d, p) == -1]
            out.append((f, reject))
    return out, tests


ref = {}
for line in open(sys.argv[1] if len(sys.argv) > 1 else "records8192.txt"):
    if line.startswith("V "):
        _, n, f, r = line.split()
        if int(n) <= 64:
            ref.setdefault(int(n), []).append(
                (ast.literal_eval(f), ast.literal_eval(r))
            )
for n in range(1, 65):
    F = math.factorial(n)
    D = 1
    for p in primes(n):
        v = 0
        while F % p == 0:
            F //= p
            v += 1
        if v % 2:
            D *= p
    out, tests = direct(D, n)
    assert out == ref.get(n, []), (n, out, ref.get(n, []))
print("DIRECT_QUOTIENT_CONTROL: all W1 supports and rejecting lists match at n=1..64")
out, tests = direct(14, 1000)
print("D=14, cutoff=1000: W1nonidentity=", out, "P3count=", len(tests))
assert out == [([2], [])]
out, tests = direct(35, 7, extra=False)
print("DROP_EXTRA_2, D=35, cutoff=7: W1nonidentity=", out)
assert out == []
out, tests = direct(35, 7, extra=True)
assert out == [([2, 7], [])] and tests == []
print("KEEP_EXTRA_2, D=35, cutoff=7: W1nonidentity=", out, "P3=", tests)
```

### 12.E — pro01_theory/chain_check.py

```python
#!/usr/bin/env python3
from math import isqrt, prod

CHAIN = [11, 19, 37, 67, 131, 251, 499, 997]


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def sieve(N):
    prime = [True] * (N + 1)
    prime[:2] = [False, False]
    for p in range(2, isqrt(N) + 1):
        if prime[p]:
            for k in range(p * p, N + 1, p):
                prime[k] = False
    return [p for p in range(2, N + 1) if prime[p]]


ps = sieve(2048)
assert all(trial_prime(q) and q in ps for q in CHAIN)
assert all(q % 8 in (3, 5) for q in CHAIN)
assert all(b < 2 * a for a, b in zip(CHAIN, CHAIN[1:]))
# Independent coverage: just the certificate chain versus all sieve primes.
covered1 = {n for n in range(11, 1024) if any(n < 2 * q and q <= n for q in CHAIN)}
covered2 = {
    n
    for n in range(11, 1024)
    if any(n < 2 * q and q <= n and q % 8 in (3, 5) for q in ps)
}
assert covered1 == covered2 == set(range(11, 1024))
assert not any(10 < 2 * q and q <= 10 and q % 8 in (3, 5) for q in ps)
print("prime chain:", CHAIN)
print("trial division and sieve agree:", True)
print("coverage 11..1023:", len(covered1), "of", 1023 - 11 + 1)
print("negative control n=10: no prime 3 or 5 mod 8 in (5,10]")


def chi(a, p):
    a %= p
    if not a:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


for n, D, d in [(4, 6, 3), (5, 30, 6), (7, 35, 14)]:
    rejecting = [
        p
        for p in ps
        if p > 2 and D % p and (p - chi(D, p)) % 8 == 0 and chi(d, p) == -1
    ]
    # Independently check all eligible/rejecting lists through the first witness.
    p = rejecting[0]
    table_rejects = []
    for q in ps:
        if q > p:
            break
        if q == 2 or D % q == 0:
            continue
        squares = {x * x % q for x in range(1, q)}
        sign = 1 if D % q in squares else -1
        if (q - sign) % 8 == 0 and d % q not in squares:
            table_rejects.append(q)
    assert table_rejects == [q for q in rejecting if q <= p] == [p]
    print("Brown control:", n, "D=", D, "d=", d, "first eligible rejecting prime=", p)
```

### 12.F — pro01_first_witness.py

```python
#!/usr/bin/env python3
"""Independent exact least-rejecting-prime control for n=736."""

import json
import math
import sys


def isprime(q):
    return q >= 2 and all(q % t for t in range(2, math.isqrt(q) + 1))


path = sys.argv[1] if len(sys.argv) > 1 else "pro01_table_8192.jsonl"
rows = [json.loads(line) for line in open(path)]
n, tests, vectors = next(r for r in rows if r[0] == 736)
survivors = [math.prod(s) for s, r in vectors if not r]
assert len(survivors) == 1
d = survivors[0]
F = math.factorial(n)
D = 1
for q in range(2, n + 1):
    if not isprime(q):
        continue
    e = 0
    while F % q == 0:
        F //= q
        e += 1
    if e % 2:
        D *= q
assert F == 1
euler_tests = []
euler_rejects = []
table_tests = []
table_rejects = []
for p in range(3, 2001, 2):
    if not isprime(p) or D % p == 0:
        continue
    sign = 1 if pow(D, (p - 1) // 2, p) == 1 else -1
    if (p - sign) % 8 == 0:
        euler_tests.append(p)
        if pow(d, (p - 1) // 2, p) == p - 1:
            euler_rejects.append(p)
    sq = {x * x % p for x in range(1, p)}
    sign2 = 1 if D % p in sq else -1
    if (p - sign2) % 8 == 0:
        table_tests.append(p)
        if d % p not in sq:
            table_rejects.append(p)
assert euler_tests == table_tests
assert euler_rejects == table_rejects
assert [p for p in euler_tests if p <= n] == tests
p = euler_rejects[0]
assert p == 839
print("n=736 first eligible rejecting prime:", p)
print("D mod p:", D % p, "d mod p:", d % p)
print("Euler and square-table lists agree through 2000: True")
```

### 12.G — pro01_theory/forms_check.py

```python
#!/usr/bin/env python3
from math import gcd, isqrt


def reduced_by_discriminant(D):
    out = []
    for a in range(1, isqrt((-D) // 3) + 1):
        for b in range(-a, a + 1):
            v = b * b - D
            if v % (4 * a):
                continue
            c = v // (4 * a)
            if a > c or gcd(gcd(a, abs(b)), c) != 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            out.append((a, b, c))
    return out


def reduced_by_triples(D):
    out = []
    # Deliberately independent triple enumeration, using integer inequality3a²<=|D|.
    a = 1
    while 3 * a * a <= -D:
        for c in range(a, (-D + a * a) // (4 * a) + 1):
            for b in range(-a, a + 1):
                if b * b - 4 * a * c != D:
                    continue
                if any(a % p == b % p == c % p == 0 for p in range(2, a + 1)):
                    continue
                if b < 0 and (b == -a or a == c):
                    continue
                out.append((a, b, c))
        a += 1
    return sorted(out)


for D in [-35, -140]:
    v = reduced_by_discriminant(D)
    w = reduced_by_triples(D)
    assert sorted(v) == w
    print("discriminant", D, "class number", len(v), "forms", v)
```

### 12.H — pro01_audit/audit_checks.py

```python
#!/usr/bin/env python3
"""Exact local negative controls for the PRO-01 unit reduction; stdlib only."""

from functools import lru_cache
from math import isqrt, prod


def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def sf(n):
    return prod(p for p, e in factors(n).items() if e % 2)


def chi(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 0 if r == 0 else (1 if r == 1 else -1)


@lru_cache(None)
def squares_in_torus(Dmodp, p):
    """Independent method: exhaustively square every norm-one pair."""
    return {
        ((x * x + Dmodp * y * y) % p, 2 * x * y % p)
        for x in range(p)
        for y in range(p)
        if (x * x - Dmodp * y * y) % p == 1
    }


def main():
    ps = [
        p for p in range(3, 101, 2) if len(factors(p)) == 1 and factors(p).get(p) == 1
    ]
    units = checks = exception_checks = fourth_powers = 0
    for D in range(2, 201):
        if sf(D) != D:
            continue
        S = set(factors(D)) | ({2} if D % 4 == 3 else set())
        for u in range(2, 1001):
            if (u * u - 1) % D:
                continue
            vv = (u * u - 1) // D
            v = isqrt(vv)
            if v * v != vv:
                continue
            units += 1
            d = sf(2 * (u + 1))
            assert set(factors(d)) <= S
            for p in factors(D):
                if p == 2:
                    continue
                z = d if d % p else -(D // p) * (d // p)
                assert chi(z, p) == 1
            for p in ps:
                if D % p == 0:
                    continue
                lhs = chi(d, p) == 1
                rhs = (u % p, v % p) in squares_in_torus(D % p, p)
                assert lhs == rhs, (D, u, v, p, d)
                checks += 1
                exception_checks += u % p == p - 1
            # Directly expand this unit's fourth power and check the exact bound.
            m = u**4 + 6 * u * u * v * v * D + v**4 * D * D
            s = 4 * u * v * (u * u + D * v * v)
            F = m * m - 1
            A = D * v * v
            W = prod(p ** (1 + 2 * factors(v).get(p, 0)) for p in factors(D) if p != 2)
            assert F == D * s * s == 16 * A * (A + 1) * (2 * A + 1) ** 2
            assert A % W == 0
            assert F >= 16 * W * (W + 1) * (2 * W + 1) ** 2 > 64 * W**4
            fourth_powers += 1
    known = [(4, 6, 5, 2, 3), (5, 30, 11, 2, 6), (7, 35, 6, 1, 14)]
    for n, D, u, v, d in known:
        assert u * u - D * v * v == 1 and sf(2 * (u + 1)) == d
    # Omitting the extra 2 loses the required n=7 vector.
    assert 14 % 2 == 0 and 35 % 2 != 0
    # The naive exceptional-case character is zero, while the actual class is not.
    assert 7 not in factors(3) and 97 % 7 == 6
    assert chi(2 * (97 + 1), 7) == 0 and chi(sf(2 * (97 + 1)), 7) == 1
    print(
        {
            "squarefree_D_range": [2, 200],
            "u_range": [2, 1000],
            "p_range": [3, 100],
            "Pell_units": units,
            "independent_torus_square_checks": checks,
            "u_minus_one_exception_checks": exception_checks,
            "fourth_power_identity_checks": fourth_powers,
            "known_vectors": [3, 6, 14],
            "status": "all assertions passed",
        }
    )


if __name__ == "__main__":
    main()
```

### 12.I — pro01_audit/size_checks.py

```python
#!/usr/bin/env python3
"""Two independent exact checks of PRO-01 size conditions, stdlib only."""

import argparse
from bisect import bisect_right
from math import factorial, isqrt, prod


def primes_by_eratosthenes(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def legendre(n, p):
    e = 0
    while n:
        n //= p
        e += n
    return e


def main(limit):
    # Method A: trial-factor each newly multiplied integer; update full blocks.
    trial_primes = []
    exponents = {}
    factorial_a = W_a = 1
    # Method B: Eratosthenes, Legendre floors, product and math.factorial.
    primes_b = primes_by_eratosthenes(limit)
    weak_fail_a = []
    strong_fail_a = []
    weak_fail_b = []
    strong_fail_b = []
    for n in range(1, limit + 1):
        factorial_a *= n
        rem = n
        changes = []
        for p in trial_primes:
            if p * p > rem:
                break
            a = 0
            while rem % p == 0:
                a += 1
                rem //= p
            if a:
                changes.append((p, a))
        if rem > 1:
            changes.append((rem, 1))
        if n > 1 and changes == [(n, 1)]:
            trial_primes.append(n)
        for p, a in changes:
            old = exponents.get(p, 0)
            new = old + a
            exponents[p] = new
            if p != 2:
                if old % 2:
                    W_a //= p**old
                if new % 2:
                    W_a *= p**new
        selected = [(p, legendre(n, p)) for p in primes_b[: bisect_right(primes_b, n)]]
        W_b = prod(p**e for p, e in selected if p != 2 and e % 2)
        factorial_b = factorial(n)
        assert factorial_a == factorial_b, ("factorial", n)
        assert W_a == W_b, ("W", n)
        assert trial_primes == primes_b[: bisect_right(primes_b, n)], ("primes", n)
        if W_a**4 <= factorial_a:
            weak_fail_a.append(n)
        if 16 * W_a * (W_a + 1) * (2 * W_a + 1) ** 2 <= factorial_a:
            strong_fail_a.append(n)
        # Independently expanded sharp polynomial as well as independent W/F.
        square_b = W_b * W_b
        fourth_b = square_b * square_b
        if fourth_b <= factorial_b:
            weak_fail_b.append(n)
        if (
            64 * fourth_b + 128 * square_b * W_b + 80 * square_b + 16 * W_b
            <= factorial_b
        ):
            strong_fail_b.append(n)
    assert weak_fail_a == weak_fail_b
    assert strong_fail_a == strong_fail_b
    print("range:", [1, limit])
    print("exact factorial, W, prime lists, and inequality decisions agree: True")
    print("failures of W^4 > n!:", weak_fail_a)
    print("failures of 16W(W+1)(2W+1)^2 > n!:", strong_fail_a)
    if limit >= 737:
        print(
            "failures of W^4 > n! in [737,limit]:", [n for n in weak_fail_a if n >= 737]
        )
        print(
            "failures of sharp condition in [737,limit]:",
            [n for n in strong_fail_a if n >= 737],
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=16384)
    args = parser.parse_args()
    main(args.through)
```


## 13. Authorized continuation: the missing dyadic row

The initial manuscript was committed and its branch read back at **c920ac2a4adaa2e0854399c5f870fb011031a2d3**, with sole parent **d3214ab3cca2a42008a472f947825ba8df06fa7b** and only the prescribed report changed. The new results below remain AI deductions pending independent human review. Independent agents audited the dyadic necessity, exact row table, fixed-coefficient local sharpness, odd-prime-power limitation, and fourth-power size refinement. No Lean verification is claimed.

### 13.1. PRO-01-L7 — The additional dyadic row and its limits


Let \(F=Ds^2\), with \(D>1\) squarefree and \(e=v_2(F)\ge7\). Suppose \(F+1=m^2\) and the size condition from Section 3 excludes fourth powers of the Brown unit. Thus

\[
\alpha=m+s\sqrt D=\beta^r,\qquad
\beta=u+v\sqrt D\in\mathbb Z[\sqrt D],\quad
N(\beta)=1,\quad r\in\{1,2\},
\]

where \(\beta\) is nonsquare in the totally positive norm-one unit group and
\(d=\operatorname{sf}(2(u+1))\) is the nonidentity descended squareclass.
For \(x\in\mathbb Q_2^\times\), let \([x]_2\) denote its squareclass. Then

\[
[d]_2\in H_D:=
\begin{cases}
\langle[2]_2\rangle,&D\equiv7\pmod8,\\
\langle[-D]_2\rangle,&D\not\equiv7\pmod8.
\end{cases}
\tag{13.1}
\]

Both groups have exactly two elements. The identity belongs to each. For factorials the threshold \(e\ge7\) holds exactly from \(n=8\) onward. The new row is not imposed below 8, preserving \(3,6,14\) at the three genuine Brown indices.

#### Elementary proof

First suppose \(r=1\). Here \(v=s\), and \(u^2-1=Dv^2\) has 2-adic valuation \(e\ge7\). For \(r=2\), \(s=2uv\) and \(\gcd(u,v)=1\). If \(u\) is odd, \(v_2(Dv^2)=e-2\ge5\).

In both cases with \(u\) odd, \(v_2(u^2-1)\ge5\). Since \(\gcd(u-1,u+1)=2\), one neighbor has valuation 1 and the other at least 4. Thus \(u\equiv\pm1\pmod{16}\).

If \(u\equiv1\pmod{16}\), then \((u+1)/2\equiv1\pmod8\), hence is a square in \(\mathbb Q_2\). Consequently
\([2(u+1)]_2=[4(u+1)/2]_2=1\).

If \(u\equiv-1\pmod{16}\), then \((u-1)/2\equiv-1\pmod8\), hence has squareclass \(-1\). The identity

\[
2(u+1)=\frac{Dv^2}{(u-1)/2}
\]

gives \([2(u+1)]_2=[-D]_2\).

The remaining case is \(r=2\) and \(u\) even. The norm equation forces \(v,D\) odd. Now \(e=2+2v_2(u)\) is even; \(e\ge7\) therefore forces \(e\ge8\) and \(8\mid u\). Hence \(d\) has squareclass 2. The norm equation also gives \(D\equiv7\pmod8\). In this case \(-D\) is already a dyadic square, so the complete allowed set is \(\{1,2\}=H_D\). This proves (13.1).

The threshold cannot be reduced uniformly to 6: \(\beta=9+4\sqrt5\), \(r=2\), gives \(F=25920\), \(e=6\), and \(d=5\notin H_5=\{1,3\}\). Another example is \(\beta=4+\sqrt{15}\), \(r=2\), \(F=960\), and \(d=10\notin H_{15}=\{1,2\}\). These disprove a lower-threshold local assertion; they are not factorial solutions.

#### Exact linear form on W1

Write \(d=2^a u\) with u odd and a in{0,1}, and set

\[
b=\frac{u-1}{2}\bmod2,\qquad c=\frac{u^2-1}{8}\bmod2.
\]

These are additive squareclass coordinates; in particular b and c of a product are the XOR of their prime-column values. Let rho_D(d) be the following linear expression:

| Type of \(D\) | \(\rho_D(d)\) | Allowed dyadic classes |
|---|---|---|
| \(D\equiv1\pmod8\) | \(c\) | \(\{1,7\}\) |
| \(D\equiv3\pmod8\) | \(a\) | \(\{1,5\}\) |
| \(D\equiv5\pmod8\) | \(b+c\) | \(\{1,3\}\) |
| \(D\equiv7\pmod8\) | \(c\) | \(\{1,2\}\) |
| \(D\equiv2\pmod{16}\) | \(a+b\) | \(\{1,14\}\) |
| \(D\equiv6\pmod{16}\) | \(b\) | \(\{1,10\}\) |
| \(D\equiv10\pmod{16}\) | \(a+b\) | \(\{1,6\}\) |
| \(D\equiv14\pmod{16}\) | \(b\) | \(\{1,2\}\) |

For every d in W1,

\[
\rho_D(d)=0\quad\Longleftrightarrow\quad[d]_2\in H_D.
\tag{13.2}
\]

Proof: W1 already implies the local norm condition (d,D)_2=1 by the product formula, as established in Section 4. Write D=2^A V, V odd, B=(V-1)/2 mod2, C=(V^2-1)/8 mod2. The dyadic Hilbert-symbol formula gives the equation

\[
bB+aC+Ac=0.
\]

For D=1 or5 modulo8, the prescribed column set contains no2, so a=0 automatically. Substitution of each of the eight local types yields the displayed table. For even D the row b+(B+1)a=0, together with the norm equation, gives coordinates (a,b,c)=a(1,B+1,C), precisely the line generated by -D. The odd cases follow by immediate substitution. No extra independent norm row is added: the new constraint is exactly one binary row on the existing W1.

Primary source: Andrew V. Sutherland, MIT 18.782, Lecture 10, October 8, 2013, Theorem 10.9, p.3, gives the dyadic Hilbert-symbol formula; Corollary 10.10, pp.3-4, states bilinearity. The author-written notes were opened and the formula inspected during this continuation:
https://math.mit.edu/classes/18.782/2013fa/LectureNotes10.pdf
The primary formula received an independent source check.

Define \(W_3^{(2)}=W_3\cap\ker\rho_D\) for \(n\ge8\), and \(W_3^{(2)}=W_3\) for \(n<8\). Under any valid size bound excluding fourth powers, a Brown solution forces the nonidentity \(\delta_D\) into \(W_3^{(2)}\). Thus triviality of this refined kernel excludes a Brown index.

#### The n=736 certificate

For n=736, e=732 and D=1 modulo8. The old kernel's unique nonidentity survivor has d=3 modulo8, so (a,b,c)=(0,1,1) and rho_D(d)=1. The old eligible tests are exactly

\[
73,113,151,271,281,311,337,359.
\]

Independent Euler and square-table implementations accept the recorded d at every old row. The dyadic row rejects it. The exact size condition W^4>F also holds. This excludes736 by the refined mechanism without identifying delta_D or computing any fundamental unit. It does not show that the rejected d is not delta_D for the field: the new restriction follows from the Brown coefficient and size hypothesis, not from arbitrary Pell units.

#### PRO-01-L9(a) — Local sharpness of the isolated dyadic problem

Fix F=Ds^2 with e>=7. Work entirely over Z_2, without an integral/global-unit claim. Consider norm-one alpha=m+s sqrt(D), beta=u+v sqrt(D), with alpha=beta^r for r=1 or2. The set of possible classes [2(u+1)]_2, allowing either dyadic root m of 1+F while holding F,D,s fixed, is exactly H_D. This does not fix a preselected root m.

Necessity is (13.1), whose proof works over Z_2. For sufficiency, let xi be the square root of1+F near1. Hensel lifting gives v_2(xi-1)=e-1. Taking r=1, v=s, and u=xi or -xi realizes the classes1 and -D respectively.

If D=7 modulo8, these are the same class. To realize2, put

\[
z=(1-\xi)/2,\qquad z(z-1)=F/4.
\]

Here v_2(z)=e-2, and [z]_2=[-F/4]_2=[-D]_2=1: indeed z=(-F/4)/((xi+1)/2), and (xi+1)/2=1 modulo8. Therefore choose u in Z_2 with u^2=z. Since D is odd, e is even, and v_2(u)=(e-2)/2>=3. Set v=s/(2u), a 2-adic unit. Then u^2-Dv^2=z-F/(4z)=1 and beta^2=-xi+s sqrt(D), so its sqrt(D)-coefficient is exactly the fixed s. Finally [2(u+1)]_2=2.

Thus all the allowed classes survive arbitrarily high local precision, even with the actual coefficient s fixed. This is a precise limitation on adding further binary squareclass tests from this isolated 2-adic problem. It does not preclude additional global conditions, integral-height restrictions, or correlations between primes.

#### PRO-01-L9(b) — Odd prime-power quotient invariance

Let p be odd with p not dividing D, and let T_k be the norm-one group in (Z/p^k Z)[sqrt(D)]. Reduction T_k -> T_1 is surjective and its kernel has order p^(k-1).

Elementary proof: lifting a norm-one pair (u,v) from modulus p^j to p^(j+1) gives corrections (u+p^j a,v+p^j b). The norm equation is one nonzero linear equation in a,b modulo p, since its gradient is (2u,-2Dv) and u^2-Dv^2=1 modulo p. It has exactly p solutions. Induction proves surjectivity and the kernel count.

For every j>=1, the odd-order kernel is uniquely \(2^j\)-divisible. Consequently

\[
T_k/T_k^{2^j}\ \simeq\ T_1/T_1^{2^j}.
\tag{13.3}
\]

Proof of injectivity: if reduction of x is y^(2^j), lift y to T_k; then x/y^(2^j) lies in the kernel and has a \(2^j\)-th root there. Surjectivity is immediate. Therefore ordinary prime powers p^k at a fixed odd unramified prime do not add new binary or higher 2-power residue characters to the torus quotient. This does not claim that explicit congruences involving the unknown beta or its coefficient add no information; it states exactly which proposed quotient-based refinement is unchanged.


### 13.2. PRO-01-L8 — A stronger explicit size certificate

Put \(e=v_2(F)\ge7\) and \(B_{\rm ev}=2^{e-4}W\). If \(D\not\equiv7\pmod8\), or if \(e\) is odd, define \(B_*=B_{\rm ev}\). Otherwise define
\[
q=2^{e-1},\quad r\equiv(2^{e-4}-1)W^{-1}\pmod q,\quad1\le r<q,
\qquad B_*=\min(B_{\rm ev},Wr).
\tag{13.4}
\]
The inverse exists because \(W\) is odd, and \(r\) is odd and nonzero. Then \(B_*\ge W\), and a fourth-power Brown unit necessarily satisfies
\[
F\ge f(B_*).
\tag{13.5}
\]
Thus \(F<f(B_*)\) can replace \(F<f(W)\) in the descent and in both the single-class and dyadic criteria.

**Proof.** Section 3 gives \(F=f(A)\), \(A=Db^2=a^2-1\), and \(W\mid A\). As \(2A+1\) is odd,
\[
e=4+v_2(A)+v_2(A+1).
\]
If \(A\) is even, \(2^{e-4}W\mid A\). If \(A\) is odd, \(A+1=a^2\), so \(e-4=2v_2(a)\). The assumption \(e\ge7\) forces \(4\mid a\), while \(D,b\) are odd; reducing \(Db^2=a^2-1\) modulo 8 forces \(D\equiv7\). Write \(a=2^{(e-4)/2}t\), with \(t\) odd. Since \(t^2\equiv1\pmod8\),
\[
A\equiv2^{e-4}-1\pmod{2^{e-1}}.
\]
Together with \(W\mid A\), this implies \(A\ge Wr\). In either possible branch \(A\ge B_*\); monotonicity of \(f\) proves (13.5). The CRT construction is only a necessary lower bound, with no existence assertion at that bound.

Two exact implementations compare all 1,017 indices from 8 through 1024. One incrementally trial-factors integers and uses a modular inverse; the other uses a prime sieve, Legendre valuations, and bit-by-bit congruence lifting. They compare the actual \(D,W,e,B_*,F\), and evaluate \(f\) in factored versus expanded form. All former small failures are removed:

```text
RANGE 8 1024 TWO_METHOD_RECORDS 1017 PASS
OLD_SHARP_FAILURES [10, 48, 49, 50, 54, 78, 112, 370]
DYADIC_SIZE_FAILURES []
RESCUED_SIZE_CASES [10, 48, 49, 50, 54, 78, 112, 370]
CANONICAL_RECORD_SHA256 c7905b705ef9ec6a734872126af42a5ee15cb790691fd2fcf2d418e4eb23ad9d
```

Together with the original and extended checks of \(W^4>F\) on \(371\le n\le32768\), this verifies \(F<f(B_*)\) throughout \(8\le n\le32768\). It supplies no infinite numerical onset. The analytic result in Section 6 remains eventual and unevaluated.

### 13.3. PRO-01-L10 — Bounded-unit certificates at 727 and 736

Let \(M=\lfloor\sqrt F\rfloor+1\). If no integral norm-one unit \(u+v\sqrt D\) with \(u>1\), \(v>0\), and \(u\le M\) exists, then \(F+1\) is nonsquare, with no kernel or size premise. A hypothetical solution supplies such a pair \((m,s)\). The identity unit is excluded from this statement.

Every norm-one pair is primitive and satisfies
\[
\left|\frac uv-\sqrt D\right|
=\frac1{v^2(u/v+\sqrt D)}<\frac1{2v^2}.
\]
Legendre's criterion makes \(u/v\) a simple continued-fraction convergent. Enumerating through the first numerator exceeding \(M\) is therefore sufficient; these numerators increase strictly for \(\sqrt D>1\). The external criterion and Pell recurrences are [Bu26, Theorem 14.2, pp. 98–99] and [MS12, Theorem 2.1, p. 776], both inspected.

| \(n\) | Decimal digits of \(D\) | Convergents with numerator at most \(M\) | Norm \(+1\) hits | Norm \(-1\) hits |
|---:|---:|---:|---:|---:|
| 727 | 213 | 1512 | 0 | 0 |
| 736 | 212 | 1512 | 0 | 0 |

Method A uses integer quadratic complete-quotient recurrences. Method B encloses \(\sqrt D\) in a strict rational interval \((L/H,(L+1)/H)\), where \(H=2^{4\operatorname{bitlength}(M)+2\operatorname{bitlength}(D)+64}\) and \(L=\lfloor\sqrt{DH^2}\rfloor\), and applies rational Euclidean steps to both endpoints. Their common coefficients determine convergents by generic integer matrix multiplication. Every coefficient, numerator, denominator, and norm agrees, including the first numerator above the bound. The methods independently reconstruct \(F,D\) and use separate integer-square-root routines.

This closes 727, which survives the quadratic and dyadic kernel. It does not compute the fundamental unit or global \(\delta_D\), and is not a new exclusion record.

A shorter check tied to the 736 class is included. Write \(D=dh\) for that recorded survivor. An integral unit of its class would satisfy
\[
(u+1)/2=dx^2,\quad(u-1)/2=hy^2,\quad(hy)^2-Dx^2=-h.
\]
Here \(h=31013520012580539529481408428506463597237633253188459036703071213158811831024479333379\) and \(4h<d\), so \(2h<\sqrt D\). The approximation bound makes \(hy/x\) a convergent. For \(u\le M\), its denominator is at most \(\lfloor\sqrt{(M+1)/(2d)}\rfloor\). The 741 convergents in that range have no norm-\(h\) hit. The dyadic row is cheaper; this is a bounded-height fallback.

The executed command was:

```bash
python3 pro01_cont_unit/bounded_cf.py --indices 2 4 5 7 727 736 --certificate pro01_cont_unit/certificate.json > pro01_cont_unit/output.txt
```

Complete output:

```text
n= 2 D_digits= 1 within= 1 norm+1= [] norm-1= [[1, 1]]
coefficients_sha256= 49a64717d5d4cb19952e6eac2946415cf6879adacf9908e7d872332d32c6e684
records_sha256= 355189867821253ee02a9f3dd6c1de8c87423354e5cb92e15d97589d0c039067
n= 4 D_digits= 1 within= 2 norm+1= [[5, 2]] norm-1= []
coefficients_sha256= e18268f0ed1fda1b70a548b4106a9e7f3651a12969ddb35d1bd62ed121961a1f
records_sha256= 4a90d5d57c227f376c624d52bb8aaf773ef79adf29856def13094c235ea3e9dc
n= 5 D_digits= 2 within= 2 norm+1= [[11, 2]] norm-1= []
coefficients_sha256= 742fa62f55a62b85ed7c886104d4711df57378aa5eb10e54c6739a4c24fe1303
records_sha256= c39f4fcc4ffbfaa2a71791c3519b359a428d82d7c2c145f765be8b0061567a5e
n= 7 D_digits= 2 within= 4 norm+1= [[6, 1], [71, 12]] norm-1= []
coefficients_sha256= f9025c67da773846849b43520d8879f095b7f0ac06d44d7f23534996ac2ecf1d
records_sha256= bea80ec1e2cc783e0e975aaeb3648eae4bfc72910bec335f12eb1319d5ba25c4
n= 727 D_digits= 213 within= 1512 norm+1= [] norm-1= []
coefficients_sha256= c0a6a40a0748b65ae2bcd1106ea13c0f9722722e2d972cd0b6c1e0578f18a86a
records_sha256= 00d840a4939c500dac0c108a074e1c531a5f49751bdb827254913a327c6d3358
n= 736 D_digits= 212 within= 1512 norm+1= [] norm-1= []
coefficients_sha256= f37edba10e7ada0c8c76844e2019d06e332c937aa0ccc6168b6e75e50f44dadc
records_sha256= 1f200eb9bb3fb095e4215685296dee86f4ad64a49146a88129847bbcdf41efd1
survivor_lift_e= 31013520012580539529481408428506463597237633253188459036703071213158811831024479333379
survivor_lift_within= 741 norm_minus_e_hits= []
survivor_prefix_sha256= 950813e4225e29c8d8445fcd849aa82fde826b1c4bd7bc072c13602349afac1d
Independent CF constructions and all control assertions: PASS
```

The known Brown controls and a separate negative-norm control are shown explicitly. The generated JSON also contains the exact full decimal bounds and last/first-over endpoints. Its complete generation code is embedded below; it is not an additional tracked file.

### 13.4. Extended exact computation through 32768


The original Euler-power/column-reduction source and a new independently written
square-table/row-elimination C++ source agree on every eligible-prime set and every
nonidentity W1 product support and rejecting-prime list for **16385 through 32768**.
There are 16384 prime-set records and 32528 nonidentity vector records.
No W3 survivor occurs; the minimum rejection fraction is 50/142=25/71, first at
n=17887. Maximum W1 dimension is 4. No one-ninth equality or violation occurs.

The new row source `pro01_cont_rank/table_rows.cpp` is embedded in Section 14. Its arithmetic uses only
enumerated residue squares and highest-column row elimination with ascending
back-substitution. Factorial core parity is updated by trial division; it does not
use the Euler source's SPF update. Character construction and nullspace construction
are independently implemented. The row source's canonical JSONL exactly matches
the original Python source at n=1..1024 and n=16385..16448, including empty sets,
the extra-2 control, and the 736 survivor.

Python 3.12.16 and G++ 14.2.0 were observed. No installation was performed.
The original Python benchmark (16385..16448, setup through16448) took 4.08 seconds.
The C++ row extension took 3m42.52s, Euler column extension 7m7.58s, on the shared
host with concurrent work. Timings are observational, not algorithmic guarantees.

#### Kernel reproduction commands

Run from the common scratch directory, after saving embedded sources under the
indicated relative paths and creating `pro01_cont_rank`.

```bash
g++ -O3 -std=c++20 -Wall -Wextra pro01_independent/column_euler.cpp -o pro01_cont_rank/column_euler
python3 pro01_table.py --through 16448 --start 16385 --records pro01_cont_rank/benchmark_table.jsonl > pro01_cont_rank/benchmark_table.log
g++ -O3 -std=c++20 -Wall -Wextra pro01_cont_rank/table_rows.cpp -o pro01_cont_rank/table_rows
./pro01_cont_rank/table_rows 16448 16385 > pro01_cont_rank/table_benchmark_cpp.jsonl 2> pro01_cont_rank/table_benchmark_cpp.log
cmp pro01_cont_rank/benchmark_table.jsonl pro01_cont_rank/table_benchmark_cpp.jsonl
python3 pro01_table.py --through 1024 --records pro01_cont_rank/table_1_1024_python.jsonl > pro01_cont_rank/table_1_1024_python.log
./pro01_cont_rank/table_rows 1024 1 > pro01_cont_rank/table_1_1024_cpp.jsonl 2> pro01_cont_rank/table_1_1024_cpp.log
cmp pro01_cont_rank/table_1_1024_python.jsonl pro01_cont_rank/table_1_1024_cpp.jsonl
./pro01_cont_rank/column_euler 32768 16385 records > pro01_cont_rank/euler_16385_32768.txt 2> pro01_cont_rank/euler_16385_32768.log
./pro01_cont_rank/table_rows 32768 16385 > pro01_cont_rank/table_16385_32768.jsonl 2> pro01_cont_rank/table_16385_32768.log
python3 pro01_compare.py pro01_cont_rank/table_16385_32768.jsonl pro01_cont_rank/euler_16385_32768.txt 16385 32768 > pro01_cont_rank/compare_16385_32768.log
```

Output of the full comparison:

```text
CROSS_CHECK 16385 32768 P3_SETS 16384 NONIDENTITY_VECTORS 32528 PASS
TABLE_SHA256 ae41720e9d8e9fb48a29797f0da7d27a6763ad42b7f1f0ac55b0a15ee28fe7b4
LAST_SURVIVOR None
MINIMUM (17887, 50, 142) ONE_NINTH_EQUALITIES [] BELOW []
```

The complete record files contain respectively 205153532 and 205341239 bytes. They
need not be embedded; their complete generation and comparison code is embedded.
At n=17887 a minimizer has 716 prime factors and a 2762-digit product; its full record
is in the generated canonical file. An extracted copy is
`pro01_cont_rank/minimum_certificate.json` (not an additional tracked deliverable).

#### Independent size checks on the extension

The new source `pro01_cont_rank/size_certificate.py` proves W^4>n! for every index
in the extension with exact integer arithmetic. It uses

L=sum over p>2 with v_p(n!) odd of v_p(n!)*floor(log2 p).

Then W>=2^L and n!<=n^n<=2^(n*ceil(log2 n)). Consequently
4L>n*ceil(log2 n) is a sufficient certificate. `bit_length` evaluates both integer
logarithms exactly. L is evaluated independently by incremental trial-factor
updates and direct Legendre valuations over a sieve. Their exact values agree at
every index. The bound fails only at 16441 and 16442; at these two indices both W
and n! are independently reconstructed as full integers and compared, and W^4>n!
holds. This avoids repeating huge-factorial calculations for every index while
retaining exact decisions and two independent valuation calculations.

```bash
python3 pro01_cont_rank/size_certificate.py > pro01_cont_rank/size_certificate.log
```

```text
RANGE 16385 32768 INDICES 16384
INDEPENDENT_L_SUMS_AGREE True
MINIMUM_BINARY_MARGIN (16442, -5086)
EXACT_INTEGER_FALLBACKS [16441, 16442]
FAILURES_W4_GT_FACTORIAL []
```

Thus the earlier exact-size verification on 371–16384 extends to 371–32768. The complete source is embedded in Section 14.

#### Independent dyadic postprocessing

Fresh Euler records on 1–8192 reproduce exactly the old retained file hash. The
full-product evaluator `pro01_cont_rank/q2_postprocess.py` reconstructs each D
from direct Legendre valuations, reconstructs each d as the full integer product,
and evaluates its Q2 squareclass as `(v2(d) mod2, oddpart(d) mod8)`.

For e=v2(n!)>=7, it keeps classes{1,-D}, except D≡7 mod8 where it keeps{1,2};
for n<8 it applies no new condition. This is the threshold proved in Section 13.1. Its arithmetic implementation is independent of
the independent column-bit incremental-factor/binary-row evaluator.

```bash
./pro01_cont_rank/column_euler 8192 1 records > pro01_cont_rank/euler_1_8192.txt 2> pro01_cont_rank/euler_1_8192.log
python3 pro01_cont_rank/q2_postprocess.py pro01_cont_rank/euler_1_8192.txt > pro01_cont_rank/q2_postprocess.log
```

The original 157 survivor indices reduce to 92; 65 indices are killed. The final refined
survivor is 727. At 736, D has class(0,1), d has class(0,3), and allowed classes are
(0,1)/(0,7), so the new condition rejects it. At 704 the classes are D(1,1),d(0,7)
and allowed(0,1)/(1,7), so it too is rejected. At 727 d(0,7) is retained. The complete
lists and detailed records are `q2_postprocess.log` and `q2_results.json`.

At the proved threshold e>=7, indices 8 and 9 are additionally rejected. All source, output, and hashes here use that threshold.

#### SHA-256 records

```text
d7d7d2773e6895b4dda4f87739e3c41a3d72cd0676246bc3b5df618f5679ca1f  table_rows.cpp
ae41720e9d8e9fb48a29797f0da7d27a6763ad42b7f1f0ac55b0a15ee28fe7b4  table_16385_32768.jsonl
1b12b3b7e1eb3de23dd63628f3aea50f9469d9847b1b3175d27cd875503c55a9  euler_16385_32768.txt
8b21753f208b9084b88205d3acc00e4ff7a53dd6ab14050211899e47d3f0131e  euler_1_8192.txt
f3c83a4b9c4ba8937f0693a38c3fe3bddc522a2e8a752012729d918816044fe6  q2_postprocess.py
1eb5222cc052896905f47a7a6fc2a9c688753e7bb7773caf85212831df4936c5  q2_results.json
3904d4b57a74c24ed85ca85faa501b26b2aa985304b68861db5b719c0289ccd8  size_certificate.py
892cae386d14236d34ce6ab2d4baaf220282f2a2ad8db0ce2177a2824afd1652  size_certificate.log
b73847e7cf4e1f16232bcf45e0c1a2a62762221358ee01bad67a836bb6496c6c  minimum_certificate.json
```

No computation beyond 32768 was begun: the concrete cross-check and size gates
are complete. No classification or infinite-rank claim follows. Combined with the initial computations, the full comparison covers 65,163 nonidentity vector records.

### 13.5. Independent dyadic controls and complete reproduction

The full-product dyadic evaluator above is compared against an independent implementation using incremental trial-factor updates modulo 16 and XORs of prime-column coordinates. It checks the norm identity on all 16,255 old \(W_1\) records and every survivor's kept/rejected status. The two added-row evaluations share old Euler records; their independent underlying kernel verification is the separate square-table/row computation. This distinction is explicit.

```bash
python3 pro01_cont_local/local_row_checks.py > pro01_cont_local/local_row_checks.log
python3 pro01_cont_local/row_postprocess.py pro01_cont_rank/euler_1_8192.txt pro01_cont_rank/q2_results.json > pro01_cont_local/row_postprocess.log
python3 pro01_cont_root/size_refinement.py --through 1024 > pro01_cont_root/size_refinement.log
```

Complete outputs for the local controls and the independent postprocessing comparison:

```text
LOCAL_CLASS_TABLE: 8 D types, 56 supported classes, exact equality PASS
PELL_UNIT_CHECK: {'D_max': 200, 'u_max': 10000, 'units': 134, 'r_in_1_2_high_valuation_cases': 76, 'below_threshold_rejections': 138, 'status': 'PASS'}
KNOWN_BROWN_CONTROL: 4 d= 3 v2(F)= 3 new_row_not_applied=True
KNOWN_BROWN_CONTROL: 5 d= 6 v2(F)= 3 new_row_not_applied=True
KNOWN_BROWN_CONTROL: 7 d= 14 v2(F)= 4 new_row_not_applied=True
THRESHOLD_NEGATIVE_CONTROL: D=5, beta=9+4sqrt(5), r=2, v2(F)=6, d=5 rejected
N736: {'v2(F)': 732, 'D_mod8': 1, 'd_mod8': 3, 'P3': [73, 113, 151, 271, 281, 311, 337, 359], 'old_kernel_accepts_both_methods': True, 'dyadic_row_bit': 1, 'direct_local_subgroup_rejects': True, 'W4_gt_F': True}
```

```text
ROW_CROSS_CHECK: {'range': [1, 8192], 'W1_vectors': 16255, 'original_survivor_indices': 157, 'refined_survivor_indices': 92, 'killed_indices': 65, 'last_refined_survivor': 727, 'status': 'PASS'}
REFINED_SURVIVORS_ABOVE_500: [511, 512, 727]
KILLED_ABOVE_500: [704, 736]
```

Complete full-product dyadic output (including every survivor and removed index):

```text
DETAIL 511 D_class (0, 3) D_mod8 3 v2_factorial 502 allowed [(0, 1), (0, 5)] original_classes [(0, 5)] kept 1
DETAIL 512 D_class (1, 3) D_mod8 6 v2_factorial 511 allowed [(0, 1), (1, 5)] original_classes [(0, 1)] kept 1
DETAIL 704 D_class (1, 1) D_mod8 2 v2_factorial 701 allowed [(0, 1), (1, 7)] original_classes [(0, 7)] kept 0
DETAIL 727 D_class (0, 1) D_mod8 1 v2_factorial 720 allowed [(0, 1), (0, 7)] original_classes [(0, 7)] kept 1
DETAIL 736 D_class (0, 1) D_mod8 1 v2_factorial 732 allowed [(0, 1), (0, 7)] original_classes [(0, 3)] kept 0
ORIGINAL_SURVIVOR_INDICES 157
REFINED_SURVIVOR_INDICES 92
REFINED_LAST 727
REFINED_SURVIVORS [2, 3, 4, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 26, 29, 31, 37, 40, 44, 45, 47, 50, 54, 56, 57, 58, 59, 61, 62, 65, 68, 70, 72, 73, 84, 85, 88, 90, 91, 93, 94, 96, 99, 100, 103, 104, 105, 107, 108, 116, 119, 123, 124, 128, 130, 132, 133, 134, 148, 152, 156, 158, 171, 183, 188, 206, 219, 226, 232, 235, 267, 274, 279, 307, 314, 354, 355, 359, 368, 371, 373, 385, 406, 419, 423, 474, 511, 512, 727]
KILLED_INDICES [8, 9, 12, 13, 23, 24, 25, 27, 28, 30, 32, 33, 35, 36, 38, 39, 41, 46, 48, 49, 55, 71, 75, 82, 83, 89, 111, 113, 122, 126, 127, 135, 137, 161, 165, 166, 167, 170, 172, 186, 220, 224, 225, 233, 240, 243, 245, 247, 250, 255, 256, 259, 263, 268, 271, 311, 319, 351, 357, 383, 393, 412, 420, 704, 736]
RESULT_SHA256 1eb5222cc052896905f47a7a6fc2a9c688753e7bb7773caf85212831df4936c5
```

For larger indices the already trivial \(W_3\) makes \(W_3^{(2)}\) trivial automatically. The refined last survivor is 727, so the refined kernel and size mechanism excludes \(728\le n\le32768\). Combining the full refined survivor list above 500 with the bounded-unit certificate at 727 gives a finite exclusion on \(513\le n\le32768\). These results validate mechanisms rather than establish new records for the original equation.

### 13.6. Hostile review and the revised next lemma

The new row is not the redundant dyadic norm condition: it is a stronger constraint forced by high \(v_2(F)\) and the \(r\le2\) descent. The \(D\equiv7\) exception is necessary for the correct allowed subgroup. The valuation-6 negative controls prohibit dropping the threshold. In the sharpness statement the actual \(s\) is fixed but either local root \(m=\pm\xi\) is permitted; the class-2 construction specifically has \(\beta^2=-\xi+s\sqrt D\). It does not assert realization for an already prescribed root, global positivity, integral height, or correlations between primes. Independent hostile review checked this quantifier explicitly.

The odd-prime-power theorem concerns the stated 2-power residue quotient and must not be generalized to all coefficient congruences. The continued-fraction certificates close individual finite cases but give no uniform lower bound on fundamental units along factorial cores. Neither \(\delta_{\operatorname{sf}(727!)}\) nor \(\delta_{\operatorname{sf}(736!)}\) was identified.

The sufficient infinite target is now weaker than PRO-01-NEXT in Section 11:

> **PRO-01-NEXT-2 (unproved).** For every sufficiently large factorial index, either \(\rho_D(\delta_D)=1\), or some \(p\in P_3(n)\) has \(\chi_p(\delta_D)=-1\).

Together with eventual automaticity of the size premise, an eventual theorem would imply finiteness. Classification additionally requires an effective threshold and coverage of the remaining indices. No exchange of the fixed-discriminant and growing-factorial quantifiers is made.

### 13.7. Delivery and validation for the continuation

The user explicitly authorized both commits, branch publication, continued research, and a final pull request, and specified **gpt-6-astra-pro** for attribution. The integration used the authenticated owner's default commit name `glorpware` and the same owner email as the pinned base; the base's display name is `glorpy`. No Git identity settings were changed. The shell identity-equality check was unavailable without an authenticated checkout; the integration route's parent, content, and single-path checks were performed instead.

The initial branch was read back at c920ac2a4adaa2e0854399c5f870fb011031a2d3. Its sole changed path and sole parent were independently read back, and the committed report content matched the local checkpoint exactly. This continuation is prepared as a fast-forward child of that checkpoint on the same branch with the same single-file scope. Final commit and pull-request identifiers are supplied in the delivery handoff and repository metadata.

All sixteen embedded source blocks are checked against the executed sources; all fourteen Python blocks are syntax-parsed. The full repository checker and owner-workspace checker remain unavailable, and no Lean build or axiom audit is claimed. Official claims, databases, digests, shared indexes, Lean registration, and other branches are outside this change.

## 14. Complete continuation source

These seven programs supplement the original nine in Section 12. All decisions are exact. No dependency installation is required.

### 14.A — pro01_cont_rank/table_rows.cpp

```cpp
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using Mask = std::vector<std::uint64_t>;

static int top_bit(const Mask& a, int last) {
    for (int k = last; k >= 0; --k)
        if (a[k]) return 64*k + 63 - std::countl_zero(a[k]);
    return -1;
}
static bool has(const Mask& a, int j) {
    return (a[j/64] >> (j%64)) & 1;
}
static void toggle(Mask& a, int j) {
    a[j/64] ^= std::uint64_t(1) << (j%64);
}
static int dot(const Mask& a, const Mask& b, int words) {
    int parity = 0;
    for (int k = 0; k < words; ++k)
        parity ^= std::popcount(a[k] & b[k]) & 1;
    return parity;
}
static void json_list(const std::vector<int>& a) {
    std::cout << '[';
    for (std::size_t k = 0; k < a.size(); ++k) {
        if (k) std::cout << ',';
        std::cout << a[k];
    }
    std::cout << ']';
}

int main(int argc, char** argv) {
    const int limit = argc > 1 ? std::stoi(argv[1]) : 32768;
    const int start = argc > 2 ? std::stoi(argv[2]) : 16385;
    assert(1 <= start && start <= limit);
    std::vector<bool> composite(limit+1, false);
    std::vector<int> primes;
    for (int p = 2; p <= limit; ++p) {
        if (composite[p]) continue;
        primes.push_back(p);
        if (std::int64_t(p)*p <= limit)
            for (int q = p*p; q <= limit; q += p) composite[q] = true;
    }
    const int count = primes.size(), words = (count+63)/64;
    std::vector<int> index(limit+1, -1);
    for (int j = 0; j < count; ++j) index[primes[j]] = j;

    // Characters are obtained solely by enumerating the nonzero squares.
    std::vector<Mask> character(count, Mask(words));
    for (int j = 1; j < count; ++j) {
        const int p = primes[j];
        std::vector<bool> square(p, false);
        for (int a = 1; a <= (p-1)/2; ++a)
            square[std::int64_t(a)*a % p] = true;
        for (int q = 0; q < count; ++q)
            if (q != j && !square[primes[q] % p]) toggle(character[j], q);
    }

    Mask active(words), mod4mask(words);
    for (int j = 1; j < count; ++j)
        if (primes[j] % 4 == 3) toggle(mod4mask, j);
    int max_dimension = 0, min_index = 0, min_weight = 0, min_tests = 0;
    std::uint64_t vector_records = 0;
    std::vector<int> survivors, equal, below, empty;

    for (int n = 1; n <= limit; ++n) {
        // Trial division, independently of the Euler program's SPF updates.
        int remaining = n;
        for (int p : primes) {
            if (std::int64_t(p)*p > remaining) break;
            bool odd = false;
            while (remaining % p == 0) { remaining /= p; odd = !odd; }
            if (odd) toggle(active, index[p]);
        }
        if (remaining > 1) toggle(active, index[remaining]);
        if (n < start) continue;
        const int end = std::upper_bound(primes.begin(), primes.end(), n)-primes.begin();
        const int used_words = (end+63)/64;
        Mask support = active;
        if (!has(active,0) && dot(active,mod4mask,used_words)) toggle(support,0);

        // Highest-column pivots, followed by ascending-pivot back substitution.
        std::vector<Mask> pivot(end);
        std::vector<int> tests;
        for (int j = 1; j < end; ++j) {
            const int p = primes[j];
            const int D_symbol = dot(character[j],active,used_words);
            if (!has(active,j)) {
                if ((p%8 == 1 && !D_symbol) || (p%8 == 7 && D_symbol))
                    tests.push_back(j);
                continue;
            }
            Mask row(words);
            for (int k = 0; k < used_words; ++k) row[k] = character[j][k] & support[k];
            if (D_symbol ^ (p%4 == 3)) toggle(row,j);
            int last = used_words-1;
            while (true) {
                int lead = top_bit(row,last);
                if (lead < 0) break;
                if (pivot[lead].empty()) { pivot[lead] = std::move(row); break; }
                last = lead/64;
                for (int k = 0; k <= last; ++k) row[k] ^= pivot[lead][k];
            }
        }
        std::vector<Mask> basis;
        for (int f = 0; f < end; ++f) {
            if (!has(support,f) || !pivot[f].empty()) continue;
            Mask x(words); toggle(x,f);
            for (int j = 0; j < end; ++j)
                if (!pivot[j].empty() && dot(pivot[j],x,j/64+1)) toggle(x,j);
            basis.push_back(std::move(x));
        }
        const int dimension = basis.size();
        assert(dimension <= 24);
        max_dimension = std::max(max_dimension,dimension);
        std::vector<std::pair<std::vector<int>,std::vector<int>>> records;
        int smallest_weight = tests.size()+1;
        for (std::uint64_t choice = 1; choice < (std::uint64_t(1)<<dimension); ++choice) {
            Mask x(words);
            for (int b = 0; b < dimension; ++b)
                if ((choice>>b)&1)
                    for (int k = 0; k < used_words; ++k) x[k] ^= basis[b][k];
            std::vector<int> factors, rejects;
            for (int j = 0; j < end; ++j) if (has(x,j)) factors.push_back(primes[j]);
            for (int j : tests) if (dot(character[j],x,used_words)) rejects.push_back(primes[j]);
            smallest_weight = std::min(smallest_weight,int(rejects.size()));
            records.emplace_back(std::move(factors),std::move(rejects));
        }
        std::sort(records.begin(),records.end());
        vector_records += records.size();
        std::vector<int> actual_tests;
        for (int j : tests) actual_tests.push_back(primes[j]);
        std::cout << '[' << n << ','; json_list(actual_tests); std::cout << ",[";
        for (std::size_t k = 0; k < records.size(); ++k) {
            if (k) std::cout << ',';
            std::cout << '['; json_list(records[k].first); std::cout << ',';
            json_list(records[k].second); std::cout << ']';
        }
        std::cout << "]]\n";
        if (!smallest_weight) survivors.push_back(n);
        if (tests.empty()) empty.push_back(n);
        if (n >= 737 && !records.empty() && !tests.empty()) {
            if (!min_tests || std::int64_t(smallest_weight)*min_tests <
                              std::int64_t(min_weight)*int(tests.size())) {
                min_index=n; min_weight=smallest_weight; min_tests=tests.size();
            }
            if (9*smallest_weight == int(tests.size())) equal.push_back(n);
            if (9*smallest_weight < int(tests.size())) below.push_back(n);
        }
        if (n%1024 == 0) std::cerr << "PROGRESS " << n << " maxnull " << max_dimension << '\n';
    }
    std::cerr << "RANGE " << start << ' ' << limit << " MAX_NULLITY " << max_dimension
              << " VECTOR_RECORDS " << vector_records << '\n';
    std::cerr << "MINIMUM " << min_index << ' ' << min_weight << '/' << min_tests << '\n';
    std::cerr << "SURVIVORS"; for (int n : survivors) std::cerr << ' ' << n;
    std::cerr << "\nEQUAL_ONE_NINTH"; for (int n : equal) std::cerr << ' ' << n;
    std::cerr << "\nBELOW_ONE_NINTH"; for (int n : below) std::cerr << ' ' << n;
    std::cerr << "\nEMPTY_TESTS"; for (int n : empty) std::cerr << ' ' << n;
    std::cerr << '\n';
}
```

### 14.B — pro01_cont_rank/size_certificate.py

```python
#!/usr/bin/env python3
"""Two independent exact checks of W^4>n! on the rank extension.

L=sum_{p>2, v_p(n!) odd} v_p(n!)*floor(log_2 p) gives W>=2^L.
Thus 4L>n*ceil(log_2 n) certifies W^4>n!. Remaining indices are
checked by exact integer products, independently reconstructed twice.
"""

import argparse
import math


def primes_to(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if flags[p]:
            flags[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def factorial_valuation(n, p):
    answer = 0
    while n:
        n //= p
        answer += n
    return answer


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=16385)
    ap.add_argument("--through", type=int, default=32768)
    a = ap.parse_args()
    assert 2 <= a.start <= a.through
    ps = primes_to(a.through)
    exponents = {}
    L = 0
    F = 1
    fallback = []
    failed = []
    minimum = None
    count = 0
    for n in range(1, a.through + 1):
        F *= n
        remaining = n
        p = 2
        while p * p <= remaining:
            increment = 0
            while remaining % p == 0:
                increment += 1
                remaining //= p
            if increment:
                old = exponents.get(p, 0)
                if p > 2 and old % 2:
                    L -= old * (p.bit_length() - 1)
                new = old + increment
                exponents[p] = new
                if p > 2 and new % 2:
                    L += new * (p.bit_length() - 1)
            p = 3 if p == 2 else p + 2
        if remaining > 1:
            p = remaining
            old = exponents.get(p, 0)
            if p > 2 and old % 2:
                L -= old * (p.bit_length() - 1)
            new = old + 1
            exponents[p] = new
            if p > 2 and new % 2:
                L += new * (p.bit_length() - 1)
        if n < a.start:
            continue

        direct = []
        for p in ps[1:]:
            if p > n:
                break
            v = factorial_valuation(n, p)
            if v % 2:
                direct.append((p, v))
        L2 = sum(v * (p.bit_length() - 1) for p, v in direct)
        assert L == L2, ("independent valuation sums disagree", n)
        margin = 4 * L - n * (n - 1).bit_length()
        if minimum is None or margin < minimum[1]:
            minimum = (n, margin)
        if margin <= 0:
            fallback.append(n)
            WA = math.prod(p**v for p, v in exponents.items() if p > 2 and v % 2)
            WB = math.prod(pow(p, v) for p, v in direct)
            FB = math.factorial(n)
            assert WA == WB and F == FB
            goodA = WA**4 > F
            goodB = WB * WB * WB * WB > FB
            assert goodA == goodB
            if not goodA:
                failed.append(n)
        count += 1
    print("RANGE", a.start, a.through, "INDICES", count)
    print("INDEPENDENT_L_SUMS_AGREE", True)
    print("MINIMUM_BINARY_MARGIN", minimum)
    print("EXACT_INTEGER_FALLBACKS", fallback)
    print("FAILURES_W4_GT_FACTORIAL", failed)
    assert not failed


if __name__ == "__main__":
    main()
```

### 14.C — pro01_cont_rank/q2_postprocess.py

```python
#!/usr/bin/env python3
"""Exact independent 2-adic postprocessing of complete Euler V records.

This program reports the proposed predicate; its mathematical validity is
supplied by the separate local proof, not by this finite computation.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path


def primes_to(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if flags[p]:
            flags[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def valuation_factorial(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def q2class(a):
    assert a
    parity = 0
    while a % 2 == 0:
        parity ^= 1
        a //= 2
    return parity, a % 8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("records")
    ap.add_argument("--through", type=int, default=8192)
    ap.add_argument("--output", default="pro01_cont_rank/q2_results.json")
    args = ap.parse_args()
    tests = {}
    original = {}
    for line in Path(args.records).read_text().splitlines():
        if line.startswith("T "):
            _, n, p = line.split()
            tests[int(n)] = json.loads(p)
            original[int(n)] = []
        elif line.startswith("V "):
            _, n, factors, rejects = line.split()
            if not json.loads(rejects):
                original[int(n)].append(json.loads(factors))
    assert sorted(tests) == list(range(1, args.through + 1))
    ps = primes_to(args.through)
    results = []
    survivors = []
    killed = []
    for n in range(1, args.through + 1):
        D = math.prod(p for p in ps if p <= n and valuation_factorial(n, p) % 2)
        e = valuation_factorial(n, 2)
        allowed = {(0, 1), (1, 1)} if D % 8 == 7 else {(0, 1), q2class(-D)}
        keep = []
        reject = []
        for factors in original[n]:
            d = math.prod(factors)
            accepted = e < 7 or q2class(d) in allowed
            (keep if accepted else reject).append(factors)
        if keep:
            survivors.append(n)
        if original[n] and not keep:
            killed.append(n)
        if original[n]:
            results.append(
                {
                    "n": n,
                    "D_class": q2class(D),
                    "D_mod8": D % 8,
                    "v2_factorial": e,
                    "allowed": sorted(allowed),
                    "kept": keep,
                    "rejected": reject,
                }
            )
        if n in [511, 512, 704, 727, 736]:
            print(
                "DETAIL",
                n,
                "D_class",
                q2class(D),
                "D_mod8",
                D % 8,
                "v2_factorial",
                e,
                "allowed",
                sorted(allowed),
                "original_classes",
                [q2class(math.prod(f)) for f in original[n]],
                "kept",
                len(keep),
            )
    out = {
        "range": [1, args.through],
        "survivors": survivors,
        "killed_indices": killed,
        "results": results,
    }
    Path(args.output).write_text(
        json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n"
    )
    print("ORIGINAL_SURVIVOR_INDICES", sum(bool(x) for x in original.values()))
    print("REFINED_SURVIVOR_INDICES", len(survivors))
    print("REFINED_LAST", max(survivors, default=None))
    print("REFINED_SURVIVORS", survivors)
    print("KILLED_INDICES", killed)
    print("RESULT_SHA256", hashlib.sha256(Path(args.output).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
```

### 14.D — pro01_cont_local/local_row_checks.py

```python
#!/usr/bin/env python3
"""Exact checks for the extra dyadic Brown-unit row; standard library only."""

import math


def v2(x):
    x = abs(x)
    assert x
    return (x & -x).bit_length() - 1


def squareclass2(x):
    e = v2(x)
    return e % 2, (x // (1 << e)) % 8


def coordinates(x):
    a, u = squareclass2(x)
    return a, ((u - 1) // 2) % 2, ((u * u - 1) // 8) % 2


def norm_bit(d, D):
    a, b, c = coordinates(d)
    A, B, C = coordinates(D)
    return (b * B + a * C + A * c) % 2


def dyadic_row(d, D):
    a, b, c = coordinates(d)
    if D % 2:
        return {1: c, 3: a, 5: b ^ c, 7: c}[D % 8]
    return a ^ b if D % 16 in (2, 10) else b


def allowed_classes(D):
    g = 2 if D % 8 == 7 else -D
    return {squareclass2(1), squareclass2(g)}


def sf(x):
    answer, p = 1, 2
    while p * p <= x:
        parity = 0
        while x % p == 0:
            x //= p
            parity ^= 1
        if parity:
            answer *= p
        p += 1
    return answer * x


def trial_primes(n):
    return [
        p for p in range(2, n + 1) if all(p % q for q in range(2, math.isqrt(p) + 1))
    ]


def euler(x, p):
    z = pow(x % p, (p - 1) // 2, p)
    return -1 if z == p - 1 else z


def square_table(x, p):
    z = x % p
    return 0 if z == 0 else (1 if z in {a * a % p for a in range(1, p)} else -1)


def kernel_tests(n, D, d, primes, character):
    ramified = []
    eligible = []
    rejects = []
    for p in primes:
        if p == 2:
            continue
        if D % p == 0:
            arg = d if d % p else -(D // p) * (d // p)
            ramified.append((p, character(arg, p)))
        elif (p - character(D, p)) % 8 == 0:
            eligible.append(p)
            if character(d, p) != 1:
                rejects.append(p)
    return ramified, eligible, rejects


def main():
    reps = [1, 3, 5, 7, 2, 6, 10, 14]
    table_cases = 0
    for D in [1, 3, 5, 7, 2, 6, 10, 14]:
        supported = [d for d in reps if D % 4 != 1 or d % 2]
        accepted = {
            squareclass2(d)
            for d in supported
            if norm_bit(d, D) == 0 and dyadic_row(d, D) == 0
        }
        assert accepted == allowed_classes(D), (D, accepted)
        table_cases += len(supported)
    print(
        "LOCAL_CLASS_TABLE: 8 D types,",
        table_cases,
        "supported classes, exact equality PASS",
    )
    units = high_cases = low_rejections = 0
    for D in range(2, 201):
        if sf(D) != D:
            continue
        for u in range(2, 10001):
            q, rem = divmod(u * u - 1, D)
            if rem:
                continue
            v = math.isqrt(q)
            if not v or v * v != q:
                continue
            units += 1
            d = sf(2 * (u + 1))
            for r, s in [(1, v), (2, 2 * u * v)]:
                F = D * s * s
                if v2(F) >= 7:
                    assert squareclass2(d) in allowed_classes(D), (D, u, v, r, d)
                    assert norm_bit(d, D) == dyadic_row(d, D) == 0
                    high_cases += 1
                elif dyadic_row(d, D):
                    low_rejections += 1
    print(
        "PELL_UNIT_CHECK:",
        {
            "D_max": 200,
            "u_max": 10000,
            "units": units,
            "r_in_1_2_high_valuation_cases": high_cases,
            "below_threshold_rejections": low_rejections,
            "status": "PASS",
        },
    )
    for n, D, u, v, r, expected in [
        (4, 6, 5, 2, 1, 3),
        (5, 30, 11, 2, 1, 6),
        (7, 35, 6, 1, 2, 14),
    ]:
        s = v if r == 1 else 2 * u * v
        assert D * s * s == math.factorial(n)
        d = sf(2 * (u + 1))
        assert d == expected and n < 8
        print(
            "KNOWN_BROWN_CONTROL:",
            n,
            "d=",
            d,
            "v2(F)=",
            v2(D * s * s),
            "new_row_not_applied=True",
        )
    assert 9 * 9 - 5 * 4 * 4 == 1 and sf(20) == 5
    assert v2(5 * (2 * 9 * 4) ** 2) == 6 and dyadic_row(5, 5) == 1
    print(
        "THRESHOLD_NEGATIVE_CONTROL: D=5, beta=9+4sqrt(5), r=2, v2(F)=6, d=5 rejected"
    )
    n = 736
    primes = trial_primes(n)
    valuations = {}
    for p in primes:
        q, e = n, 0
        while q:
            q //= p
            e += q
        valuations[p] = e
    D = math.prod(p for p, e in valuations.items() if e % 2)
    support = [
        17,
        23,
        29,
        31,
        43,
        47,
        97,
        101,
        103,
        131,
        139,
        197,
        223,
        227,
        229,
        233,
        239,
        241,
        373,
        389,
        401,
        409,
        419,
        421,
        433,
        461,
        463,
        487,
        491,
        499,
        503,
        541,
        547,
        571,
        587,
        593,
        599,
        601,
        607,
        613,
        619,
        631,
        647,
        653,
        659,
        661,
        677,
        701,
        719,
        727,
        733,
    ]
    d = math.prod(support)
    assert d == int(
        "959302939077906635140705142013177552903498218752434155045507983162472123209867564570474275013284161173770840705262811131448123"
    )
    a = kernel_tests(n, D, d, primes, euler)
    b = kernel_tests(n, D, d, primes, square_table)
    assert a == b
    ramified, eligible, rejects = a
    assert all(value == 1 for p, value in ramified) and not rejects
    assert eligible == [73, 113, 151, 271, 281, 311, 337, 359]
    assert valuations[2] == 732 and D % 8 == 1 and d % 8 == 3
    assert dyadic_row(d, D) == 1 and squareclass2(d) not in allowed_classes(D)
    W = math.prod(p**e for p, e in valuations.items() if p != 2 and e % 2)
    assert W**4 > math.factorial(n)
    print(
        "N736:",
        {
            "v2(F)": valuations[2],
            "D_mod8": D % 8,
            "d_mod8": d % 8,
            "P3": eligible,
            "old_kernel_accepts_both_methods": True,
            "dyadic_row_bit": dyadic_row(d, D),
            "direct_local_subgroup_rejects": True,
            "W4_gt_F": True,
        },
    )


if __name__ == "__main__":
    main()
```

### 14.E — pro01_cont_local/row_postprocess.py

```python
#!/usr/bin/env python3
"""Independent column-bit evaluation of the new row on saved Euler records."""

import json
import sys
from pathlib import Path


def factors(x):
    p = 2
    while p * p <= x:
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        if e:
            yield p, e
        p += 1
    if x > 1:
        yield x, 1


def main():
    source = Path(sys.argv[1])
    comparison = Path(sys.argv[2])
    expected = json.loads(comparison.read_text())
    cases = {x["n"]: x for x in expected["results"]}
    old = {}
    kept = {}
    rejected = {}
    signatures = {}
    oddmod16 = 1
    two = 0
    odd_active = set()
    e2 = 0
    last = 0
    vectors = 0
    for line in source.read_text().splitlines():
        if line.startswith("T "):
            _, n, _ = line.split(" ", 2)
            n = int(n)
            for k in range(last + 1, n + 1):
                for p, e in factors(k):
                    if p == 2:
                        e2 += e
                        two ^= e % 2
                    elif e % 2:
                        if p in odd_active:
                            odd_active.remove(p)
                            oddmod16 = oddmod16 * pow(p, -1, 16) % 16
                        else:
                            odd_active.add(p)
                            oddmod16 = oddmod16 * p % 16
            last = n
            Dmod16 = oddmod16 if not two else 2 * (oddmod16 % 8)
            signatures[n] = (two, oddmod16 % 8, Dmod16, e2)
        elif line.startswith("V "):
            _, sn, columns, old_rejects = line.split(" ", 3)
            n = int(sn)
            cols = json.loads(columns)
            old_rejects = json.loads(old_rejects)
            assert n == last
            a = int(2 in cols)
            b = sum(((p - 1) // 2) % 2 for p in cols if p != 2) % 2
            c = sum(((p * p - 1) // 8) % 2 for p in cols if p != 2) % 2
            A, U, Dmod16, e2 = signatures[n]
            B = ((U - 1) // 2) % 2
            C = ((U * U - 1) // 8) % 2
            assert (b * B + a * C + A * c) % 2 == 0
            if not A:
                row = {1: c, 3: a, 5: b ^ c, 7: c}[Dmod16 % 8]
            else:
                row = a ^ b if Dmod16 in (2, 10) else b
            vectors += 1
            if old_rejects:
                continue
            old.setdefault(n, []).append(cols)
            target = rejected if e2 >= 7 and row else kept
            target.setdefault(n, []).append(cols)
    assert set(old) == set(cases)
    for n, item in cases.items():
        assert sorted(kept.get(n, [])) == sorted(item["kept"]), (n, "kept")
        assert sorted(rejected.get(n, [])) == sorted(item["rejected"]), (n, "rejected")
        assert signatures[n][3] == item["v2_factorial"]
        assert signatures[n][:2] == tuple(item["D_class"])
    killed = sorted(set(old) - set(kept))
    assert (
        sorted(kept) == expected["survivors"] and killed == expected["killed_indices"]
    )
    print(
        "ROW_CROSS_CHECK:",
        {
            "range": [1, last],
            "W1_vectors": vectors,
            "original_survivor_indices": len(old),
            "refined_survivor_indices": len(kept),
            "killed_indices": len(killed),
            "last_refined_survivor": max(kept),
            "status": "PASS",
        },
    )
    print("REFINED_SURVIVORS_ABOVE_500:", [n for n in kept if n > 500])
    print("KILLED_ABOVE_500:", [n for n in killed if n > 500])


if __name__ == "__main__":
    main()
```

### 14.F — pro01_cont_unit/bounded_cf.py

```python
#!/usr/bin/env python3
"""Exact bounded Pell certificates, with two independent CF constructions.

Method A uses quadratic complete-quotient recurrences.
Method B uses Euclid's algorithm on exact rational endpoints enclosing sqrt(D).
Only the standard library is needed. The output JSON includes exact endpoints.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path


def integer_root_newton(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            assert x * x <= n < (x + 1) * (x + 1)
            return x
        x = y


def factorial_core_trial(n):
    exponents = {}
    F = 1
    for k in range(2, n + 1):
        F *= k
        t, p = k, 2
        while p * p <= t:
            while t % p == 0:
                exponents[p] = exponents.get(p, 0) + 1
                t //= p
            p += 1
        if t > 1:
            exponents[t] = exponents.get(t, 0) + 1
    D = math.prod(p for p, e in exponents.items() if e % 2)
    return F, D


def factorial_core_legendre(n):
    prime = [True] * (n + 1)
    prime[:2] = [False, False]
    for p in range(2, integer_root_newton(n) + 1):
        if prime[p]:
            for k in range(p * p, n + 1, p):
                prime[k] = False
    D = 1
    for p in range(2, n + 1):
        if prime[p]:
            e, q = 0, n
            while q:
                q //= p
                e += q
            if e % 2:
                D *= p
    return math.factorial(n), D


def quadratic_prefix(D, M):
    a0 = math.isqrt(D)
    assert a0 * a0 < D
    m, den, a = 0, 1, a0
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    records = []
    while True:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        records.append([a, p, q, p * p - D * q * q])
        if p > M:
            return records
        m = den * a - m
        assert (D - m * m) % den == 0
        den = (D - m * m) // den
        assert den > 0
        a = (a0 + m) // den
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q


def rational_interval_prefix(D, M, length):
    bits = 4 * M.bit_length() + 2 * D.bit_length() + 64
    H = 1 << bits
    L = integer_root_newton(D * H * H)
    assert L * L < D * H * H < (L + 1) * (L + 1)
    ln, ld, un, ud = L, H, L + 1, H
    matrix = [[1, 0], [0, 1]]
    records = []
    for _ in range(length):
        al, au = ln // ld, un // ud
        assert al == au, "Increase rational interval precision"
        a = al
        factor = [[a, 1], [1, 0]]
        matrix = [
            [sum(matrix[i][k] * factor[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)
        ]
        p, q = matrix[0][0], matrix[1][0]
        records.append([a, p, q, p * p - D * q * q])
        lr, ur = ln - a * ld, un - a * ud
        assert lr > 0 and ur > 0
        ln, ld, un, ud = ud, ur, ld, lr
    return records, bits


def digest(records):
    data = json.dumps(records, separators=(",", ":")).encode()
    return hashlib.sha256(data).hexdigest()


def check(n):
    F, D = factorial_core_trial(n)
    assert (F, D) == factorial_core_legendre(n)
    assert D > 1
    M = math.isqrt(F) + 1
    assert M == integer_root_newton(F) + 1
    assert D * math.isqrt(F // D) ** 2 == F
    a = quadratic_prefix(D, M)
    b, bits = rational_interval_prefix(D, M, len(a))
    assert a == b
    assert all(r[1] <= M for r in a[:-1]) and a[-1][1] > M
    positive = [[r[1], r[2]] for r in a[:-1] if r[3] == 1]
    negative = [[r[1], r[2]] for r in a[:-1] if r[3] == -1]
    result = dict(
        n=n,
        D=D,
        bound_M=M,
        interval_precision_bits=bits,
        convergents_within_bound=len(a) - 1,
        positive_norm_units=positive,
        negative_norm_units=negative,
        coefficients_sha256=digest([r[0] for r in a]),
        records_sha256=digest(a),
        last_numerator=a[-2][1],
        first_over_numerator=a[-1][1],
    )
    if n == 736:
        d = 959302939077906635140705142013177552903498218752434155045507983162472123209867564570474275013284161173770840705262811131448123
        assert D % d == 0 and D % 8 == 1
        e = D // d
        assert 4 * e < d
        Q = math.isqrt((M + 1) // (2 * d))
        prefix = [r for r in a if r[2] <= Q]
        assert len(prefix) < len(a)
        assert prefix == a[: len(prefix)]
        hits = [[r[1], r[2]] for r in prefix if r[3] == -e]
        assert not positive and not negative and not hits
        result["survivor_lift"] = dict(
            d=d,
            e=e,
            bound_Q=Q,
            convergents_within_bound=len(prefix),
            norm_minus_e_hits=hits,
            last_denominator=prefix[-1][2],
            first_over_denominator=a[len(prefix)][2],
            coefficients_sha256=digest([r[0] for r in a[: len(prefix) + 1]]),
        )
    expected = {4: (5, 2), 5: (11, 2), 7: (71, 12)}
    if n in expected:
        assert list(expected[n]) in positive
    if n == 2:
        assert negative == [[1, 1]] and not positive
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--indices", type=int, nargs="+", default=[2, 4, 5, 7, 736])
    parser.add_argument("--certificate", default="pro01_cont_unit/certificate.json")
    args = parser.parse_args()
    results = [check(n) for n in args.indices]
    Path(args.certificate).write_text(json.dumps(results, indent=2) + "\n")
    for r in results:
        print(
            "n=",
            r["n"],
            "D_digits=",
            len(str(r["D"])),
            "within=",
            r["convergents_within_bound"],
            "norm+1=",
            r["positive_norm_units"],
            "norm-1=",
            r["negative_norm_units"],
        )
        print("coefficients_sha256=", r["coefficients_sha256"])
        print("records_sha256=", r["records_sha256"])
        if "survivor_lift" in r:
            s = r["survivor_lift"]
            print("survivor_lift_e=", s["e"])
            print(
                "survivor_lift_within=",
                s["convergents_within_bound"],
                "norm_minus_e_hits=",
                s["norm_minus_e_hits"],
            )
            print("survivor_prefix_sha256=", s["coefficients_sha256"])
    print("Independent CF constructions and all control assertions: PASS")


if __name__ == "__main__":
    main()
```

### 14.G — pro01_cont_root/size_refinement.py

```python
#!/usr/bin/env python3
"""Exact two-method checks of the dyadic fourth-power size refinement."""

import argparse
import hashlib
import json
import math


def primes(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def trial(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def bound_inverse(D, W, e):
    even = (1 << (e - 4)) * W
    if D % 8 != 7 or e % 2:
        return even
    modulus = 1 << (e - 1)
    target = (1 << (e - 4)) - 1
    odd = W * (target * pow(W, -1, modulus) % modulus)
    assert odd > 0
    return min(even, odd)


def bound_lifting(D, W, e):
    even = W * 2 ** (e - 4)
    if D % 8 != 7 or e % 2:
        return even
    target = 2 ** (e - 4) - 1
    r = 1
    for bit in range(1, e - 1):
        if ((W * r - target) >> bit) & 1:
            r += 2**bit
    assert 0 < r < 2 ** (e - 1)
    assert (W * r - target) % 2 ** (e - 1) == 0
    return min(even, W * r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--through", type=int, default=1024)
    args = ap.parse_args()
    ps = primes(args.through)
    valuation = {}
    F = 1
    old_failures, new_failures, rescued = [], [], []
    digest = hashlib.sha256()
    count = 0
    for n in range(1, args.through + 1):
        F *= n
        for p, k in trial(n).items():
            valuation[p] = valuation.get(p, 0) + k
        if n < 8:
            continue
        e = (F & -F).bit_length() - 1
        D = math.prod(p for p, k in valuation.items() if k % 2)
        W = math.prod(p**k for p, k in valuation.items() if p > 2 and k % 2)
        B = bound_inverse(D, W, e)
        fB = 16 * B * (B + 1) * (2 * B + 1) ** 2
        old = 16 * W * (W + 1) * (2 * W + 1) ** 2 > F
        new = fB > F
        vv = {}
        for p in ps:
            if p > n:
                break
            k, t = 0, n
            while t:
                t //= p
                k += t
            vv[p] = k
        D2 = math.prod(p for p in vv if vv[p] & 1)
        W2 = math.prod(p ** vv[p] for p in vv if p != 2 and vv[p] & 1)
        B2 = bound_lifting(D2, W2, vv[2])
        F2 = math.factorial(n)
        expanded = 64 * B2**4 + 128 * B2**3 + 80 * B2**2 + 16 * B2
        assert valuation == vv and (D, W, e, B, F) == (D2, W2, vv[2], B2, F2)
        assert fB == expanded and new == (expanded > F2)
        assert B >= W and (not old or new)
        if not old:
            old_failures.append(n)
        if not new:
            new_failures.append(n)
        if new and not old:
            rescued.append(n)
        record = [n, D, W, e, B, old, new]
        digest.update((json.dumps(record, separators=(",", ":")) + "\n").encode())
        count += 1
    print("RANGE", 8, args.through, "TWO_METHOD_RECORDS", count, "PASS")
    print("OLD_SHARP_FAILURES", old_failures)
    print("DYADIC_SIZE_FAILURES", new_failures)
    print("RESCUED_SIZE_CASES", rescued)
    print("CANONICAL_RECORD_SHA256", digest.hexdigest())


if __name__ == "__main__":
    main()
```
