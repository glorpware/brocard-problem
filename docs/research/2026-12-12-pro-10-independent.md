# PRO-10 — Square offsets and growing exterior-prime tests for factorial nonsquares

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> See the caution at (U14) about the order of summation and maximization. The Lean fragment remains an uncompiled draft.

**Date:** 12 December 2026.

**Report path:** docs/research/2026-12-12-pro-10-independent.md

**Research branch:** research/pro-10-independent

**Status:** AI-generated mathematical deductions with written proofs, pending independent human review. The principal theorem uses published unconditional results. It has not been formalized in Lean. No claim of priority is made.

## 1. Strongest result and its exact scope

Write \(F_n=n!\) and \(A_n=n!+1\). A **Brown index** is a positive integer \(n\) for which \(A_n\) is an integer square. For \(j\ge1\), let \(p_j(n)\) be the \(j\)-th prime strictly greater than \(n\). An integer is **locally square at \(p\)** if it has a square root in the ring \(\mathbb Z_p\) of \(p\)-adic integers. For a positive integer, this implies solvability of the square congruence at every power of \(p\).

### PRO-10-L13. Growing prime depth, simultaneously for fixed affine families

**Strongest unconditional candidate theorem; AI deduction pending independent human review.** Write \(\log_1x=\log x\) and \(\log_{j+1}x=\log(\log_jx)\), on sufficiently large positive arguments. There is an **absolute** constant \(c>0\) with the following property.

For every fixed finite nonempty family \(\mathcal F\subset\mathbb Z_{>0}^2\) of pairs \((s,a)\), and every fixed \(\eta>0\), there is \(X_0(\mathcal F,\eta)\) such that, for every real \(X\ge X_0(\mathcal F,\eta)\), at least
\[
X\exp\!\left[-(\log_2X)^{1+\eta}\right]
\tag{M1}
\]
integers \(n\in[X/4,X]\) satisfy all of the following:
\[
s\,n!+a^2\notin\mathbb Z^2
\quad\text{for every }(s,a)\in\mathcal F;
\tag{M2}
\]
\[
J(n):=\left\lfloor c\,\frac{\log_3n}{\log_4n}\right\rfloor\ge1,
\qquad p_{J(n)}(n)\le n+\log_2n;
\tag{M3}
\]
\[
s\,n!+a^2\in(\mathbb Z_p)^2
\quad\text{for every }(s,a)\in\mathcal F
\text{ and every prime }p\le p_{J(n)}(n).
\tag{M4}
\]
All values in (M2) are positive. The constant \(c\) is independent of the family and \(\eta\); the onset may depend on both. No numerical value of \(c\) or numerical onset is asserted. The count is \(X^{1-o(1)}\), which does not mean positive density.

For Brocard, take \(\mathcal F=\{(1,1)\}\). Infinitely many genuine factorial nonsquares survive every prime-power test based on the first \(J(n)\) exterior prime bases. Since \(J(n)\to\infty\), this extends the checkpoint's fixed-\(K\) obstruction. The proof uses square offsets indexed by divisors of a primorial; it does not use a Weil character bound. Its non-elementary inputs are the published uniform prime-distribution and clustering results [FGKMT18; May16, Theorem 3.1], and the unconditional polynomial-factorial counting bound [BPZ23, Theorem 1.1].

**Scope.** The proof does not establish finiteness or classification of Brown indices. It controls every prime through \(p_{J(n)}(n)\), and does not assert local squareness at every prime through the potentially larger endpoint \(n+\log_2n\). It does not exclude larger prime sets, other global identities, or congruences coupled to a bound on one common integer root. Section 4.8 gives the full proof, including the actual distribution hypotheses and the exceptional-conductor argument.

Two further precise results delimit the construction. PRO-10-L10 proves that for a fixed finite affine family \(s_jn!+c_j\), \(s_j>0,c_j\in\mathbb Z\), an infinite family of simultaneous nonsquare local survivors exists **if and only if every \(c_j\) is a positive nonzero square**. PRO-10-L15 proves that the order \(\log_3n/\log_4n\) for the parameter \(\log k\) cannot be improved within the exact divisor packing while retaining a fixed polylogarithmic bound for its modulus. The latter is a limitation of this construction and its stated clustering guarantee, not an upper bound on the actual prime count.

### PRO-10-L1. Fixed-depth checkpoint theorem

**Unconditional candidate theorem.** For every integer \(K\ge1\), there are infinitely many integers \(n\ge4\) such that

\[
 A_n\notin\mathbb Z^2,
 \qquad
 A_n\in(\mathbb Z_p)^2
 \quad\text{for every prime }p\le p_K(n).
 \tag{1}
\]

Consequently, for each such \(n\) and every positive integer \(M\) whose prime divisors are at most \(p_K(n)\), the congruence

\[
 x^2\equiv n!+1\pmod M
 \tag{2}
\]

is soluble. There is no restriction on the exponents in \(M\).

More precisely, for each fixed \(K\) there exist an integer \(k_K\ge K\), a positive integer \(H_K\), and constants \(c_K>0\) and \(X_K\), such that for every real \(X\ge X_K\),

\[
\begin{split}
\#\{4\le n\le X:\;& A_n\notin\mathbb Z^2,\quad
 p_K(n)\le n+H_K,\\
 &A_n\in(\mathbb Z_p)^2
 \text{ for every prime }p\le n+H_K\}
 \ \ge\ c_K\frac{X}{(\log X)^{k_K}} .
\end{split}
\tag{3}
\]

The constants in this assertion are not numerically evaluated. The cited form of the prime-cluster theorem has ineffective implied constants. No effective onset is claimed.

**What this changes for Brocard.** A proposal to exclude every sufficiently large non-Brown index merely by finding a local square obstruction among the first \(K\) primes after \(n\), for one absolute \(K\), cannot work. Increasing the tested powers of those same primes does not repair it. The theorem concerns genuine factorial values, not just integers sharing a factorial's small-prime valuations.

**What it does not change.** This does not prove that the Brown indices are exactly \(4,5,7\), or even that there are only finitely many. PRO-10-L1 alone does not obstruct a prescribed growing number of prime bases. PRO-10-L13 supplies one explicit growth order, while methods using more prime bases, another witness rule, or a bound on one common integer root remain outside these statements. In particular, a congruence root need not lie near \(\sqrt{n!}\).

The original fixed-depth proof is preserved in Sections 3–4.6. Its three non-elementary inputs are a standard finite-field character-sum bound, Maynard's theorem on prime values of admissible linear forms, and the published power-saving bound of Bui–Pratt–Zaharescu for the number of Brown indices. Both the checkpoint theorem and its continuation assume neither abc nor a Riemann hypothesis nor any announced result.

## 2. Independent predictions preserved before the survey

The following predictions were written to a scratch record before the optional repository and literature survey. Only the repository's instruction file was read first. They deliberately start from consequences of a single putative solution.

| Route | Object forced by one solution | Initial prediction | Outcome |
|---|---|---|---|
| Prime-power allocation | Coprime consecutive factors \(a=(m-1)/2\), \(a+1=(m+1)/2\), with \(a(a+1)=n!/4\) | The exact factorial valuation signature might eventually make every allocation incompatible with difference one. | Exact capacity inequalities survive. The asymptotic support bound recovered here is already R4.7 in the base. Local valuations and orientations alone admit explicit nonfactorial controls. |
| Quadratic unit | For \(n!=Ds^2\), the norm-one unit \(m+s\sqrt D\) | Smoothness and valuations of \(s\) might force a uniform restriction on the unit exponent. | No uniform exponent bound was proved. The known \(n=7\) solution is already an iterated unit: \(71+12\sqrt{35}=(6+\sqrt{35})^2\). The field and prescribed coefficient vary with \(n\). |
| Exterior prime tests | For prime \(p=n+r+1\), a square represented by the Wilson complement \(r!(r!+(-1)^{r+1})\) modulo \(p\) | A fixed finite family of offsets or sufficiently many fixed local tests might exclude every large index. | The fixed-offset prediction fails. After finding this substantially covered by the base, the investigation changed to the first \(K\) actual exterior primes. The checkpoint failure theorem is PRO-10-L1; the continuation strengthens it to PRO-10-L13 using explicit square offsets. |
| Factorial dynamics | \((n+h)!+1=R_h(n)m^2-(R_h(n)-1)\), where \(R_h(n)=\prod_{i=1}^h(n+i)\) | Square gaps could forbid a later solution when \(R_h(n)\) is square or close to square. | An exact square-multiplier restriction survives. For nonsquare multipliers, Pell orbits give controls, including two square identities and the exact small-prime valuation signature of \(9!\). |
| Small-radical geometry | An \(S\)-unit equation and a Frey-type curve from consecutive factors | A global height bound might outrun factorial growth. | A theorem for fixed \(S\) does not give the needed uniform statement as \(S=\{p:p\le n\}\) grows. No unconditional height bound closing that gap was obtained. |

### Why routes one and three were selected

The same four criteria were applied to every route:

1. Does the implication follow from one solution?
2. Does it produce a necessary condition that can be tested independently?
3. Is an applicable theorem available with its actual hypotheses?
4. Is there a useful negative control separating the condition from exact factoriality?

Prime-power allocation and Wilson complements both gave elementary exact identities and feasible tests immediately. The unit route introduced a varying field and an unknown coefficient-height comparison. Dynamics risked silently assuming a second solution. The geometric route risked importing an unproved uniform height bound.

The investigation did not stop after the first plausible idea. It first tested exact factor allocations, then disproved a fixed-offset local proposal, then checked the existing work, and finally changed the local question substantially: can a fixed number of **actual consecutive prime bases**, rather than a fixed interval possibly containing no primes, be universally sufficient? The prime-cluster construction answers that question negatively.

### Initial arithmetic controls

The three known pairs are recovered exactly:

\[
4!+1=25=5^2,\qquad
5!+1=121=11^2,\qquad
7!+1=5041=71^2.
\]

For neighboring nonsolutions,

\[
26^2<6!+1=721<27^2,\qquad
200^2<8!+1=40321<201^2.
\]

For \(n=1,2,3\), the values are \(2,3,7\), none square. Section 9 includes complete exact programs recovering the classification through 100 and an independent prime-block classification through 50. These small replays are controls, not an extension of the published search frontier.

## 3. Checkable lemmas used in the main proof

All square symbols in this section are Legendre symbols at odd primes, with value zero when the numerator is divisible by the prime.

### PRO-10-L2. Every factorial prime is locally harmless

For every \(n\ge4\), \(A_n=n!+1\) is a square in \(\mathbb Z_p\) for every prime \(p\le n\).

**Proof.** If \(p\) is odd, \(A_n\equiv1\pmod p\). The roots \(1,-1\) are simple: their derivatives under \(x^2-A_n\) are units modulo \(p\). Explicitly, from a root \(x_j\bmod p^j\), choose \(t\bmod p\) satisfying

\[
2x_jt\equiv\frac{A_n-x_j^2}{p^j}\pmod p.
\]

Then \(x_{j+1}=x_j+tp^j\) is a compatible root at the next precision.

At \(2\), \(8\mid n!\), so \(A_n\equiv1\pmod8\). If an odd \(x_j\) satisfies \(x_j^2\equiv A_n\pmod{2^j}\), with \(j\ge3\), changing \(x_j\) to \(x_j+t2^{j-1}\), \(t\in\{0,1\}\), changes its square modulo \(2^{j+1}\) by \(t2^j\). Choose the bit \(t\) that gives a root at precision \(j+1\). The successive corrections tend to zero \(2\)-adically; the resulting Cauchy sequence has square \(A_n\).

The Chinese remainder theorem combines roots for any finite list of prime powers. Thus every modulus supported on primes at most \(n\) admits a root. \(\square\)

This recovers the base's B1.2. The elementary proof is included to avoid dependence on its local review status.

### PRO-10-L3. Wilson's exact complementary identity

If \(p=n+r+1\) is prime, with \(n\ge0\) and \(r\ge0\), then

\[
(r!)^2(n!+1)
 \equiv r!\bigl(r!+(-1)^{r+1}\bigr)\pmod p.
\tag{4}
\]

Since \(r<p\), \(r!\) is invertible modulo \(p\); the two sides in (4) have the same quadratic-residue status as \(n!+1\).

**Proof.** The final \(r\) factors in \((p-1)!\) are congruent to \((-1)^r r!\). Wilson's theorem gives

\[
n!(-1)^r r!\equiv-1\pmod p,
\qquad
n!r!\equiv(-1)^{r+1}\pmod p.
\]

Multiply \(n!+1\) by \((r!)^2\). \(\square\)

At \(r=0\) the right-hand side is zero. At an even offset \(h=p-n\), \(r=h-1\) is odd and the right-hand side is \(r!(r!+1)\).

**Cancellation control.** Replacing the right-hand side by its squarefree part is legitimate only if the removed square factor is a unit modulo \(p\). For \(n=5,p=11,r=5\), the integer is \(120\cdot121=30\cdot22^2\). It is zero modulo 11. Cancelling \(22^2\) would be invalid and would wrongly reject the known solution. The main construction explicitly prevents this zero case.

### PRO-10-L4. A common translate of finitely many nonzero quadratic residues

Let \(\ell\) be an odd prime, and let \(c_1,\ldots,c_k\) be pairwise distinct modulo \(\ell\). Let \(T\) count the residues \(t\bmod\ell\) such that every \(t+c_i\) is a nonzero quadratic residue. Then

\[
T\ge
\frac{\ell}{2^k}
-\left(\frac{k}{2}-1+2^{-k}\right)\sqrt\ell
-\frac{k}{2}.
\tag{5}
\]

In particular, \(T>0\) if

\[
\ell>(2^{k+2}k)^2.
\tag{6}
\]

**Proof from the standard Weil bound.** Extend the quadratic character \(\chi\) by \(\chi(0)=0\), and sum

\[
U=\sum_{t\bmod\ell}\prod_{i=1}^k(1+\chi(t+c_i)).
\]

The empty subset in the product expansion contributes \(\ell\). A nonempty subset of size \(s\) contributes a character sum of a polynomial with \(s\) distinct simple roots. Such a polynomial is not a constant times a square. The Weil bound gives absolute value at most \((s-1)\sqrt\ell\). Hence

\[
U\ge\ell-
\bigl(k2^{k-1}-2^k+1\bigr)\sqrt\ell.
\]

At a point counted by \(T\), the product is \(2^k\). Away from the zeros of the factors, every other point contributes zero. There are exactly \(k\) zero locations; each contributes at most \(2^{k-1}\). Therefore \(U\le 2^kT+k2^{k-1}\), which proves (5).

For (6), the right-hand side of (5) is at least

\[
\frac{\ell}{2^k}-\frac{k}{2}\sqrt\ell-\frac{k}{2}.
\]

Writing \(s=\sqrt\ell>2^{k+2}k\), its first term is greater than \(4ks\); this exceeds the remaining two terms. \(\square\)

The precise Weil input is stated in Even-Zohar–Farber–Mead [EFA22], Appendix A, Theorem A.1. Their Lemma 6.6 directly gives the also-sufficient lower bound \(\ell/2^k-(k-1)\sqrt\ell-k/2\). The above short character expansion records the specialized proof used here. No independence heuristic replaces this estimate.

### Published input M: many primes among admissible linear forms

A finite set of distinct integer linear forms is **admissible** when no prime divides the product of their values for every integer argument.

Maynard [May16, Theorem 3.4, p. 1520], with the target number of primes \(K\), \(\epsilon=1/100\), and interval length \(y=x\), has this consequence:

> There is an integer \(k=k_K\) such that every fixed admissible \(k\)-tuple of positive integer linear forms \(L_i(t)=a_it+b_i\) has at least \(K\) prime values for \(\gg x/(\log x)^k\) integers \(t\in[x,2x]\), once \(x\) is sufficiently large.

This is a paraphrased specialization, not a prime-tuples conjecture. The coefficient conditions in the published statement are \(a_i\ll(\log x)^{1/\epsilon}\), \(b_i\ll x\); any fixed coefficients meet them eventually. The paper notes on p. 1521 that these lower-bound constants are not effective as stated.

### Published input B: Brown indices are sparse enough for subtraction

Bui–Pratt–Zaharescu [BPZ23, Theorem 1.1, arXiv p. 2], applied to \(P(u)=u^2-1\) and \(s=1\), gives

\[
B(Y):=\#\{n\le Y:n!+1\text{ is a square}\}
 \ll Y^{33/34}.
\tag{7}
\]

The theorem's original formulation counts indices in a dyadic interval; summing these bounds gives (7). The paper also explicitly states this cumulative consequence. Only this unconditional exponent below one is needed.

## 4. Proof of PRO-10-L1

The order of quantifiers is essential: fix \(K\), and then all parameters constructed below, **before** allowing the counting variable \(x\) to tend to infinity.

### 4.1 Choose a well-spaced tuple

Take \(k=k_K\) from input M and set

\[
z=(2^{k+2}k)^2,\qquad
P=8z!,\qquad
h_i=iP\ (1\le i\le k),\qquad H=kP.
\tag{8}
\]

All \(h_i\) are divisible by 8. Every prime at most \(z\) divides \(P\), and no prime greater than \(z\) divides \(P\). The size of these fixed integers is irrelevant to existence; no efficient numerical construction is claimed.

Put

\[
r_i=h_i-1,\qquad
C_i=r_i!(r_i!+1).
\tag{9}
\]

The notation \(C_i\) here is local to this proof and does not denote a Catalan number. Every \(r_i\) is odd. Let \(S\) be the finite set of odd prime divisors of \(\prod_i C_i\). It includes every odd prime at most \(z\), since \(r_1=P-1>z\).

### 4.2 Make each selected prime a passing prime

For each \(\ell\in S\), choose a residue \(b_\ell\bmod\ell\) for which all

\[
b_\ell+h_1,\ldots,b_\ell+h_k
\]

are nonzero quadratic residues modulo \(\ell\).

If \(\ell\le z\), choose \(b_\ell=1\); all shifts vanish modulo \(\ell\). If \(\ell>z\), the shifts are distinct modulo \(\ell\): \(P\) is a unit and \(0<|i-j|<k<\ell\). PRO-10-L4 therefore supplies a suitable \(b_\ell\).

Combine these choices and \(n\equiv1\pmod8\) by CRT. This gives a class modulo

\[
Q_0=8\prod_{\ell\in S}\ell.
\tag{10}
\]

If \(p=n+h_i\) is prime for an \(n\) in that class, then \(p\equiv1\pmod8\). For every odd \(\ell\mid C_i\), the condition makes \(p\bmod\ell\) a nonzero square. In particular \(p\ne\ell\). Quadratic reciprocity now gives

\[
\left(\frac{\ell}{p}\right)
=\left(\frac{p}{\ell}\right)=1,
\qquad
\left(\frac{2}{p}\right)=1.
\]

Factoring \(C_i\) into primes proves

\[
p\nmid C_i,\qquad
\left(\frac{C_i}{p}\right)=1.
\tag{11}
\]

Wilson's identity, with odd \(r_i\), yields

\[
(r_i!)^2(n!+1)\equiv C_i\pmod p.
\]

Thus \(n!+1\) is a **nonzero** square modulo \(p\). A simple-root lift makes it square in \(\mathbb Z_p\). This verifies both the character condition and the all-power condition.

### 4.3 Prevent unselected primes from intervening

For every integer

\[
j\in\{1,\ldots,H\}\setminus\{h_1,\ldots,h_k\},
\]

choose a distinct auxiliary prime \(q_j>H\) that does not divide \(Q_0\). Infinitely many primes exist, so the required finite list exists. Impose

\[
n\equiv-j\pmod{q_j}.
\tag{12}
\]

The moduli are pairwise coprime. CRT gives a final progression

\[
n=b+Qt,\qquad
Q=Q_0\prod_j q_j,\qquad 0\le b<Q.
\tag{13}
\]

For every sufficiently large positive \(t\), each unselected \(n+j\) is a multiple of \(q_j\) strictly greater than \(q_j\), and is therefore composite. There is no inference of compositeness from divisibility alone at the exceptional value \(n+j=q_j\); that finite initial range is discarded.

Every selected constant term remains nonzero modulo every auxiliary prime, because

\[
b+h_i\equiv h_i-j\pmod{q_j},
\qquad
0<|h_i-j|<q_j.
\tag{14}
\]

### 4.4 Check admissibility before using Maynard

Consider

\[
L_i(t)=Qt+b+h_i,\qquad 1\le i\le k.
\tag{15}
\]

These forms are distinct, with positive coefficients.

For a prime \(\ell\mid Q\), every \(L_i(t)\) is nonzero modulo \(\ell\): this follows from the odd-prime residue conditions, the condition modulo 8, or (14). Thus no such prime is a fixed divisor of the product.

Every prime at most \(k\) divides \(Q_0\), because \(k<z\). If \(\ell\nmid Q\), it follows that \(\ell>k\). Each \(L_i\) has one root modulo \(\ell\); at most \(k<\ell\) residue classes are forbidden. Some class avoids all roots. This proves admissibility for every prime.

It is not necessary that \(b\) be coprime to \(Q\). The required facts are \(\gcd(Q,b+h_i)=1\) for the individual forms and absence of a fixed prime divisor of their product. Both have been checked.

### 4.5 Obtain actual prime clusters and local squares

Input M now supplies at least \(c\,x/(\log x)^k\) integers \(t\in[x,2x]\) for which at least \(K\) values in (15) are prime, for some fixed \(c>0\) and all sufficiently large \(x\).

All primes in \((n,n+H]\) must be selected values, by (12), and all selected prime values pass at every power, by (11). There are at least \(K\) of them. Therefore

\[
p_K(n)\le n+H,
\]

and \(n!+1\) is a square in \(\mathbb Z_p\) for every prime \(n<p\le n+H\). PRO-10-L2 handles all primes \(p\le n\).

This step establishes that the passing primes include the **first** \(K\) exterior primes. Finding \(K\) passing primes somewhere farther away would not have sufficed.

### 4.6 Remove actual squares using a quantitative bound

Some constructed indices could in principle be Brown indices. Their number for \(t\in[x,2x]\) is at most

\[
B(b+2Qx)\ll (b+2Qx)^{33/34}
 =O_{Q,b}(x^{33/34}).
\]

Since \(Q,b,k\) were fixed before this limit,

\[
\frac{x^{33/34}}{x/(\log x)^k}
 =\frac{(\log x)^k}{x^{1/34}}\longrightarrow0.
\tag{16}
\]

After removing every Brown index, at least \(c\,x/(2(\log x)^k)\) constructed indices remain, for all sufficiently large \(x\). They are genuine nonsolutions and have all the asserted local roots.

For a cumulative bound up to \(X\), take \(x=(X-b)/(2Q)\). Then \(b+Qt\le X\) for \(t\le2x\), and \(x\) is a fixed positive multiple of \(X\), asymptotically. Absorbing the fixed constants proves (3). Finally CRT gives (2). \(\square\)

**Why the subtraction is valid.** Merely knowing that Brown indices have density zero would not suffice: the prime-cluster family also has density zero under the lower bound used here. A merely infinite prime-cluster family would not suffice either. The comparison (16), between a power-saving upper bound and a logarithmic-loss lower bound, is the precise quantitative bridge.

### 4.7 Fixed affine families and the sharp constant condition

#### PRO-10-L10. Sharp finite affine-family classification

For an integer \(K\ge1\), let \(p_K(n)\) be the \(K\)-th prime strictly greater than \(n\). Fix a finite nonempty family of integer pairs \(\mathcal F=\{(s_j,c_j):1\le j\le J\}\), with every \(s_j>0\).

There are infinitely many \(n\ge4\) such that **every** \(s_jn!+c_j\) is a positive integer nonsquare and a square in \(\mathbb Z_p\) for **every** prime \(p\le p_K(n)\), if and only if every \(c_j\) is a nonzero positive integer square.

The sufficient direction is quantitative, with a window independent of the family. For every \(K\ge1\) there are positive integers \(k_K,H_K\), chosen before \(\mathcal F\), such that for every finite family with \(c_j=a_j^2\), \(a_j>0\), there exist \(d_{K,\mathcal F}>0\) and \(X_{K,\mathcal F}\) for which at least

\[
d_{K,\mathcal F}\frac{X}{(\log X)^{k_K}}
\]

integers \(n\le X\) satisfy the preceding conclusion, have at least \(K\) primes in \((n,n+H_K]\), and pass all the local tests at every prime through \(n+H_K\). The exact quantifier order is

\[
\forall K\ \exists(k_K,H_K)\ \forall\mathcal F\ \exists(d_{K,\mathcal F},X_{K,\mathcal F})\ \forall X\ge X_{K,\mathcal F}.
\]

The CRT modulus, density constant, and onset may depend on the family. No numerical onset is inferred.

**Necessity.** Consider one member \((s,c)\) with a prohibited constant. Infinitely many integer indices are unbounded.

If \(c\ne0\) and \(|c|\) is not a square, some prime \(p\) has an odd exponent \(e=v_p(c)\). For all sufficiently large \(n\), \(v_p(sn!)>e\), so \(v_p(sn!+c)=e\) is odd. This is incompatible with a square in \(\mathbb Z_p\), and eventually \(p\le n\).

If \(c=-a^2\), with \(a>0\), put \(e=v_3(a)\). Eventually \(v_3(sn!)\ge2e+1\). Dividing \(sn!-a^2\) by \(3^{2e}\) gives a unit congruent to \(-(a/3^e)^2\equiv2\pmod3\), a nonresidue. Thus the original value is not a square in \(\mathbb Z_3\), at a prime at most \(n\).

If \(c=0\), let \(P^+(s)\) be the largest prime divisor of \(s\), with \(P^+(1)=1\). For \(n\ge P^+(s)\), every prime divisor of \(sn!\) is at most \(n\). Squareness in \(\mathbb Z_p\) at these primes forces every prime exponent of this positive integer to be even. Unique factorization makes \(sn!\) an integer square, contradicting the required nonsquareness. These cases exhaust all constants except positive nonzero squares. \(\square\)

**Sufficiency.** Fix \(K\). Choose \(k=k_K\) large enough for Maynard [May16, Theorem 3.4, p. 1520], specialized as in Section 3: every fixed admissible \(k\)-tuple of integer linear forms takes at least \(K\) prime values at \(\gg x/(\log x)^k\) arguments in \([x,2x]\), for sufficiently large \(x\). Put

\[
z=(2^{k+2}k)^2,\quad P=8z!,\quad h_i=iP\ (1\le i\le k),\quad H_K=kP.
\]

These choices are independent of the family. Now fix \(\mathcal F=\{(s_j,a_j^2)\}_{j=1}^J\).

First, small-prime tests are automatic eventually for this finite family. An explicit sufficient onset is

\[
N_0(\mathcal F)=\max\!\left(\{4\}\cup\{p(2v_p(a_j)+3):1\le j\le J,\ p\mid2a_j\}\right).
\]

For \(n\ge N_0(\mathcal F)\) and \(p\mid2a_j\),

\[
v_p(s_jn!)\ge v_p(n!)\ge\lfloor n/p\rfloor\ge2v_p(a_j)+3.
\]

Hence \(s_jn!+a_j^2=a_j^2(1+s_jn!/a_j^2)\) is a square in \(\mathbb Z_p\): the parenthesized factor belongs to \(1+p\mathbb Z_p\) at odd \(p\), and to \(1+8\mathbb Z_2\) at 2. At an odd prime \(p\le n\) with \(p\nmid a_j\), the root \(a_j\bmod p\) is nonzero and lifts by the simple-root argument. This covers all primes at most \(n\). The bound \(N_0\) is not asserted minimal.

Write \(r_i=h_i-1\), which is odd. Wilson's theorem gives, whenever \(p=n+h_i\) is prime,

\[
(r_i!)^2(s_jn!+a_j^2)\equiv C_{ij}:=r_i!\bigl(a_j^2r_i!+s_j\bigr)\pmod p.
\tag{L10.1}
\]

Let \(S\) be the finite set of odd prime divisors of all the positive integers \(C_{ij}\). At each \(\ell\in S\), choose \(b_\ell\) for which every \(b_\ell+h_i\) is a nonzero quadratic residue modulo \(\ell\). If \(\ell\le z\), take \(b_\ell=1\), since \(\ell\mid P\). If \(\ell>z\), the shifts are distinct modulo \(\ell\): here \(P\) is a unit and \(0<|i-i'|<k<\ell\). PRO-10-L4 supplies the desired translate. Its lower bound

\[
\frac{\ell}{2^k}-\left(\frac{k}{2}-1+2^{-k}\right)\sqrt\ell-\frac{k}{2}>0
\]

holds for the chosen \(z\). The number of expressions changes only the finite set \(S\), not the number \(k\) of translate constraints at a single \(\ell\).

Impose \(n\equiv1\pmod8\) and \(n\equiv b_\ell\pmod\ell\) for every \(\ell\in S\). Write \(Q_0=8\prod_{\ell\in S}\ell\). Every selected prime \(p=n+h_i\) is \(1\bmod8\), is a quadratic residue modulo every \(\ell\in S\), and divides none of the \(C_{uv}\). Quadratic reciprocity gives \((C_{ij}/p)=1\) for every \(j\); the factors of 2 also have positive symbol since \(p\equiv1\pmod8\). Since \(r_i<p\), \(r_i!\) is invertible modulo \(p\). Equation (L10.1) makes each expression a nonzero square modulo \(p\), hence a square in \(\mathbb Z_p\). No singular residue or nonunit cancellation occurs in this construction.

For each integer \(u\in[1,H_K]\setminus\{h_1,\ldots,h_k\}\), choose a distinct auxiliary prime \(q_u>H_K\), with \(q_u\nmid Q_0\), and impose \(n\equiv-u\pmod{q_u}\). Once \(n\) is large enough, every \(n+u\) is composite, while \(n+h_i\equiv h_i-u\not\equiv0\pmod{q_u}\). Combine all congruences as \(n\equiv b\pmod Q\), with \(0\le b<Q\).

The forms \(L_i(t)=Qt+b+h_i\) are admissible. Every selected form is nonzero modulo every prime divisor of \(Q\). For a prime \(q\nmid Q\), we have \(q>k\), since every odd prime at most \(k\) divides \(r_1!\), hence \(Q\), and 2 divides \(Q\). The forms exclude at most \(k<q\) arguments modulo \(q\). Thus no prime divides their product at every argument.

Maynard's theorem yields \(\gg x/(\log x)^k\) values \(t\in[x,2x]\) with at least \(K\) selected prime values. All intervening unselected offsets are composite. Every prime in \((n,n+H_K]\) therefore passes all local tests. The small-prime argument covers \(p\le n\) after finitely many indices are discarded.

For each \(j\), the exceptional event that \(s_jn!+a_j^2\) is globally square is exactly \(s_jn!=m^2-a_j^2\). Bui--Pratt--Zaharescu [BPZ23, Theorem 1.1, arXiv p. 2], with fixed \(s=s_j\ne0\) and \(P(m)=m^2-a_j^2\), bounds its indices \(n\le Y\) by \(O_{s_j,a_j}(Y^{33/34})\), after dyadic summation. The theorem explicitly allows fixed nonzero \(s\); no rational-coefficient polynomial is being substituted. A finite union has the same exponent. Since \(n\ll Qx\) and \(Q\) is fixed,

\[
O_{\mathcal F,Q}(x^{33/34})=o\!\left(\frac{x}{(\log x)^k}\right).
\]

Removing that union leaves a positive proportion in the stated counting scale. Passing from \(t\) to \(n=b+Qt\), using a fixed-scale interval below any sufficiently large \(X\), gives the cumulative bound with exponent \(k_K=k\). Only the density constant and onset change. \(\square\)

#### Scope and hostile endpoint checks

The one-expression family \((s,c)=(1,1)\) recovers PRO-10-L1. Families with additional expressions do not automatically supply necessary conditions for a Brown index; a separate implication would be needed before those expressions could reject a putative solution of the original equation. This theorem concerns simultaneous local square behavior, not arbitrary systems involving shared root variables.

The finite family is fixed before the counting variable tends to infinity. The proof gives no uniform control for a family growing with \(n\). It uses neither ordinary abc, GRH, nor an announced result, and does not replace the BPZ subtraction by a designated prime obstruction.

The zero-constant exclusion is eventual. At \(n=4,s=1446,c=0\), the value is \(144\cdot241\), a positive nonsquare, but it is a square in \(\mathbb Z_2,\mathbb Z_3,\mathbb Z_5\): 241 is \(1\bmod8\) and \(1\bmod3,5\). These are all primes through the first exterior prime 5. This finite exception does not contradict necessity, since the argument begins once \(n\ge P^+(s)=241\).

The sufficient direction also needs an onset for small primes. The four values \(4!+4=28\), \(5!+4=124\), \(6!+4=724\), and \(7!+4=5044\) all fail to be squares in \(\mathbb Z_2\). The explicit bound \(N_0\) equals 10 for \((s,c)\in\{(1,1),(1,4),(2,1)\}\); already \(8!+4=40324\) passes at 2.

#### Exact finite example and singular controls

At \(n=241\), the three expressions \(n!+1,n!+4,2n!+1\) are globally nonsquare and square in every \(\mathbb Z_p\) for \(p\le263\). Their first three exterior primes are 251,257,263. In the listed order of expressions, the residue triples are:

| prime | \(n!+1\) | \(n!+4\) | \(2n!+1\) |
|---:|---:|---:|---:|
| 251 | 20 | 23 | 39 |
| 257 | 95 | 98 | 189 |
| 263 | 148 | 151 | 32 |

Every entry is a nonzero square. At 269 the first and third expressions have nonresidues 179 and 88; at 271 the second has the nonresidue 191. These also certify all three nonsquares independently of integer-square-root decisions. The elementary local-saturation argument handles every prime at most 241.

Singular controls distinguish passing a prime modulus from passing every power. For \((n,p)=(23,47)\),

\[
v_{47}(23!+1)=2,\quad (23!+1)/47^2\equiv19\pmod{47},\quad (19/47)=-1.
\]

For \((n,p)=(562,563)\),

\[
v_{563}(562!+1)=2,\quad (562!+1)/563^2\equiv290\pmod{563},\quad (290/563)=-1.
\]

Both values have the root zero modulo \(p^2\), but no root modulo \(p^3\). Even valuation alone is insufficient. By contrast, at \((n,p)=(12,13)\) the valuation is 2 and the unit residue is 4, so the value passes every power of 13 while remaining a global nonsquare. The program below checks these distinctions without cancelling a nonunit square factor.


#### PRO-10-L11. A growing family cannot be substituted for a fixed family

For every \(n\ge2\), the family
\[
\{s n!+1:1\le s\le n+1\}
\]
has a member which is a quadratic nonresidue at the first prime \(p>n\). Indeed, \(n!\) is a unit modulo \(p\). If \(n+1=p\), these \(p\) values run over all residues modulo \(p\), so some are nonresidues. Otherwise the \(n+1<p\) values are distinct. Bertrand's postulate gives \(p<2n\), so the total number \((p+1)/2\) of square residues including zero is at most \(n\). They cannot contain all \(n+1\) values. Thus some member fails already modulo \(p\). \(\square\)

This exact control prevents a quantifier error: uniformity of \(H_K\) over all fixed finite families in PRO-10-L10 does not permit the family itself to grow with \(n\). The coefficients here satisfy the positive-square-constant requirement, but the family is not fixed.

The square-divisor construction in PRO-10-L12 also proves the sufficient direction of PRO-10-L10 without a character-sum input. Choose \(y\) fixed and large enough that its tuple has at least the number of forms required by the fixed-\(K\) Maynard theorem, and apply that theorem to a fixed subset of the forms. Every other selected prime still passes, and every unselected offset is blocked. The earlier proof is retained to make the development of the idea visible.

### 4.8 Growing depth from square offsets — proof of PRO-10-L13

The earlier proof used a large spacing and a character bound to find compatible square residues. The continuation replaces that step by explicit square offsets. The analytic input also changes: the fixed-target Maynard theorem is replaced by its uniform Theorem 3.1, with the distribution estimates checked below. Neither change follows merely by exchanging quantifiers in PRO-10-L1.

#### PRO-10-L12. A square-divisor tuple and a controlled modulus

Fix an integer \(y\ge3\), and put
\[
W=\prod_{p\le y}p,\quad
\mathcal D=\{d:d\mid W/2,\ d>0\},\quad
k=2^{\pi(y)-1},\quad
h_d=(2Wd)^2,\quad H=\max_{d\in\mathcal D}h_d=W^4.
\tag{U1}
\]
The offsets are distinct and divisible by 16. Every prime factor of \(2Wd\) is at most \(y\), and every prime at most \(y\) divides \(h_d\). Moreover,
\[
k\le W/2<H-1.
\]
Let \(\mathcal F\) be a fixed finite nonempty family of pairs \((s,a)\) of positive integers. Write
\[
r_d=h_d-1,\qquad
C_{d;s,a}=r_d!\bigl(a^2r_d!+s\bigr),\qquad
D=\prod_{d\in\mathcal D}\prod_{(s,a)\in\mathcal F}C_{d;s,a}.
\]
All \(r_d\) are odd and all these constants are positive.

At every odd prime \(\ell\mid D\), impose
\[
n\equiv
\begin{cases}
1\pmod\ell,&\ell\le y,\\
0\pmod\ell,&\ell>y,
\end{cases}
\qquad n\equiv1\pmod8.
\tag{U2}
\]
For \(\ell\le y\), every selected \(n+h_d\) is 1 modulo \(\ell\). For \(\ell>y\), every selected \(n+h_d\) is the nonzero square \((2Wd)^2\) modulo \(\ell\). Thus a selected prime \(p=n+h_d\) is 1 modulo 8, divides none of the constants \(C_{u;s,a}\), and is a nonzero quadratic residue modulo every odd prime dividing them. Quadratic reciprocity gives
\[
(C_{d;s,a}/p)=1.
\]
Wilson's identity gives
\[
(r_d!)^2(s n!+a^2)\equiv C_{d;s,a}\pmod p.
\]
Since \(r_d<p\), the multiplier is a unit. Each panel value is therefore a nonzero square modulo \(p\), and is square in \(\mathbb Z_p\) by simple-root lifting. This argument uses no Weil bound and does not require the selected prime to exceed every prime dividing \(D\): its nonzero residue conditions already exclude equality with any of them.

Let
\[
Q_0=8\prod_{\substack{\ell\mid D\\ \ell\ {\rm odd\ prime}}}\ell .
\]
For each unselected integer \(u\in[1,H]\setminus\{h_d:d\in\mathcal D\}\), choose a different prime \(q_u>D\), and impose \(n\equiv-u\pmod{q_u}\). Since \(D\) contains \((H-1)!\), it exceeds \(H\). Thus these primes are outside \(Q_0\) and exceed every offset. Bertrand's postulate lets us choose them from distinct intervals
\[
(2^vD,2^{v+1}D),\qquad 0\le v<H.
\]
Each is at most \(2^HD\). Combining all conditions gives
\[
n=b+Qt,\quad 0\le b<Q,\quad Q=Q_0\prod_u q_u.
\tag{U3}
\]
The odd part of \(Q\) is squarefree and \(v_2(Q)=3\).

For every prime dividing \(Q\), every selected form \(Qt+b+h_d\) is nonzero modulo that prime. At a blocking prime this follows from \(0<|h_d-u|<q_u\). The maximal selected offset is exactly \(H\); hence \((H-1)!\mid D\). In particular all primes at most \(k\) divide \(Q\). Any prime outside \(Q\) exceeds \(k\), and at most \(k\) root classes are forbidden. This proves admissibility of all the selected linear forms.

Also \(Q>H\). Indeed, an odd prime between \(H/2\) and \(H\), supplied by Bertrand, divides \(Q_0\), which contains the additional factor 8. Therefore \(b+h_d<2Q\). For \(t\ge1\), every unselected \(n+u\) is a multiple of \(q_u\) greater than \(q_u\), so is composite. Every prime in \((n,n+H]\) is consequently selected.

For the fixed family there is a constant \(A_{\mathcal F}>0\) such that
\[
\log D\le A_{\mathcal F}kH\log H,
\]
because \(C_{d;s,a}\le(a^2+s)H^{2H}\). For sufficiently large \(H\), depending on the family, \(A_{\mathcal F}\log H\le H\). Hence
\[
\log Q\le\log8+(H+1)\log D+H^2\log2
\le8kH^3.
\]
Writing \(\vartheta(y)=\sum_{p\le y}\log p=\log W\), we obtain
\[
\boxed{\log\log Q\le\log8+\log k+3\log H
\le\log8+13\vartheta(y).}
\tag{U4}
\]
The coefficient 8 and the last bound are independent of the family; the onset may depend on it. This proves the tuple and modulus claims. \(\square\)

#### 4.8.1 Elementary estimates for the tuple

For every integer \(m\ge2\), each prime in \((\lceil m/2\rceil,m]\) divides the central binomial coefficient, so
\[
\vartheta(m)\le\vartheta(\lceil m/2\rceil)+m\log2.
\]
Strong induction gives \(\vartheta(m)\le4m\): the induction step is bounded by \(2m+2+m\log2\le4m\). The case \(m=1\) starts it.

For a lower prime-count bound, take \(m=\lfloor y/2\rfloor\). The central binomial coefficient is at least \(4^m/(2m+1)\). Legendre's formula shows that its valuation at a prime \(p\) is a sum of zero-or-one contributions, one for each power of \(p\) at most \(2m\). Thus each prime contributes at most \(\log(2m)\) to its logarithm, and
\[
\pi(y)\log y\ge2m\log2-\log(2m+1).
\]
Consequently, eventually,
\[
\pi(y)\ge\frac{\log2}{2}\frac{y}{\log y}.
\tag{U5}
\]
For the upper bound, split at \(\sqrt y\):
\[
\pi(y)\le\pi(\sqrt y)+\frac{2\vartheta(y)}{\log y}
\le\sqrt y+\frac{8y}{\log y}
=O(y/\log y).
\tag{U6}
\]
Therefore \(\log k\asymp y/\log y\), with absolute constants. These packing estimates require no prime number theorem.

#### 4.8.2 Choose the dimension before the counting interval

For sufficiently large \(X\), in the order shown, choose
\[
y=\left\lfloor\frac{\log_3X}{1000}\right\rfloor,\quad
W,\mathcal D,k,H,D,Q,b\ \text{as above},\quad
T=\left\lfloor\frac{X}{3Q}\right\rfloor.
\tag{U7}
\]
There is no circular dependence: \(T\) is chosen last. By (U4),
\[
\log\log Q\le53y,\quad
\log Q\le(\log_2X)^{53/1000}=o(\log_2X),\quad
H\le(\log_2X)^{16/1000}.
\tag{U8}
\]
Thus \(\log T\sim\log X\), and eventually
\[
Q\le\sqrt{\log T},\quad b+h_d<2Q<T,\quad
k\le(\log T)^{1/5}.
\tag{U9}
\]
For the last inequality, even the crude bound \(k\le\exp(4y)\) suffices. The sharper (U6) gives
\[
\log k=O(\log_3X/\log_4X),\qquad k=(\log_2X)^{o(1)}.
\tag{U10}
\]

#### 4.8.3 Exclude the exceptional character without changing the base progression

The new primary input is Ford–Green–Konyagin–Maynard–Tao [FGKMT18], Lemmas 7.1–7.2, Corollary 6, and equations (7.2)–(7.3), arXiv pp. 32–33. Their Lemma 7.2 verifies the distribution hypotheses for growing tuples with \(k\le(\log T)^{1/5}\), leading coefficients at most \(\log T\), and offsets at most \(T\log^2T\), when the leading coefficients avoid one exceptional prime. The following modification to its proof ensures that our prescribed leading coefficient \(Q\) avoids that prime.

Let \(r\le R=\exp(c_1\sqrt{\log T})\) be the conductor of the possible exceptional primitive quadratic character in their Landau–Page argument. If it is absent, set \(B=1\). If it is present, its real zero \(\beta\) satisfies \(1-\beta\ll(\log T)^{-1/2}\). The effective bound quoted in the proof of their Lemma 7.1 is
\[
1-\beta\gg r^{-1/2}(\log r)^{-2}\gg r^{-3/4}.
\]
The second inequality follows from \((\log r)^2\ll r^{1/4}\). Hence
\[
r\gg(\log T)^{2/3}>Q
\]
eventually. A primitive quadratic conductor has squarefree odd part and 2-adic valuation at most 3. If all prime divisors of \(r\) divided \(Q\), then \(r\mid Q\), because \(v_2(Q)=3\). That contradicts \(r>Q\). Choose a prime
\[
B\mid r,\quad B\nmid Q.
\tag{U11}
\]
It satisfies \(B\le R\le T\) and \(\varphi(B)/B\ge1/2\).

Every character induced from the exceptional primitive character has modulus divisible by \(r\), and hence by \(B\). Thus every modulus coprime to this chosen \(B\) excludes that character and all its induced characters. The same zero-free region and absolute constants used in FGKMT equations (7.2)–(7.3) survive this choice. Their distribution proof uses this exclusion, not the lower bound for the largest prime divisor in Corollary 6. In particular it applies to every modulus \(Qd\) with \((d,B)=1\).

The adjective "largest" cannot be silently retained: \(r=385\), \(Q=88\) is a control with \(r>Q\) whose largest prime divisor 11 divides \(Q\). The missing factors 5 or 7 are suitable for the divisibility argument. No exceptional zero for conductor 385 is asserted. This is the main analytic specialization a human reviewer should check.

#### 4.8.4 State and verify the actual distribution and density hypotheses

Put \(\mathcal T=[T,2T)\cap\mathbb Z\), \(L_i(t)=Qt+b+h_i\), and define
\[
M(d,a)=\#\{t\in\mathcal T:t\equiv a\pmod d\},\quad
N_i=\#\{t\in\mathcal T:L_i(t)\text{ prime}\},
\]
\[
N_i(d,a)=\#\{t\in\mathcal T:t\equiv a\pmod d,\ L_i(t)\text{ prime}\}.
\]
In this specialization Maynard's Hypothesis 1, with \(\theta=1/3\), requires
\[
\sum_{d\le T^{1/3}}\max_{a\bmod d}|M(d,a)-T/d|
\ll \frac{T}{(\log T)^{100k^2}},
\tag{U12}
\]
\[
\sum_{\substack{d\le T^{1/3}\\(d,B)=1}}
\max_{\substack{a\bmod d\\(Qa+b+h_i,d)=1}}
\left|N_i(d,a)-N_i\frac{\varphi(Q)}{\varphi(Qd)}\right|
\ll\frac{N_i}{(\log T)^{100k^2}},
\tag{U13}
\]
and \(M(d,a)\le2T/d\) for \(d<T^{1/3}\). The normalization is \(\varphi(Qd)/\varphi(Q)\); replacing it by \(\varphi(d)\) when \((Q,d)>1\) would be incorrect.

> **Integration caution about (U14).** Equation (7.2) in the cited preprint
> bounds a sum at each fixed endpoint. A sum of separate suprema needs
> an additional argument. See the [distribution audit](2026-12-12-affine-prime-tests.md#audit-of-the-original-distribution-step)
> for a proof with common endpoints. The original argument follows for comparison.

Each integer-count discrepancy is at most 1, proving (U12) and the concentration bound in the required range. For primes, FGKMT (7.2) bounds the primitive-character average for each small conductor by \(T\exp(-3c_0\sqrt{\log T})\). Summing over at most \(\exp(2c_0\sqrt{\log T})\) conductors in (7.3), and absorbing a factor \(\log T\) by decreasing \(c_0\), gives an error
\[
O\bigl(T\exp(-c_2\sqrt{\log T})\bigr).
\tag{U14}
\]
This holds uniformly for the relevant moduli coprime to \(B\) and for endpoints at most \(T\log^4T\). The chosen coefficient \(Q\) and all moduli \(Qd\), \(d\le T^{1/3}\), lie within their range: choose \(\epsilon=1/12\) in FGKMT (7.3), since \(Qd\le T^{1/3}\sqrt{\log T}<T^{5/12}\) eventually.

Density must be checked separately. Apply the same estimate at modulus \(Q\), using \((Q,B)=1\), and apply the ordinary prime number theorem to the two endpoints of the prime interval. Uniformly in \(i\),
\[
N_i=(1+o(1))\frac{QT}{\varphi(Q)\log(QT)}.
\tag{U15}
\]
The endpoints are at most \(3QT\le T\log^4T\), and (U14) is negligible compared with this main term. In particular \(N_i\ge T/(2\log T)\) eventually.

For completeness, passage from the absolute prime error to (U13) costs at most
\(\sum_{d\le T^{1/3}}\varphi(Q)/\varphi(Qd)\ll\log T\).
Indeed \(\varphi(Qd)\ge\varphi(Q)\varphi(d)\), and
\[
\sum_{d\le Y}\frac1{\varphi(d)}
\le (1+\log Y)\prod_p\left(1+\frac1{p(p-1)}\right)\ll\log(2Y).
\]
The Euler-product inequality follows by expanding \(d/\varphi(d)=\sum_{e\mid d}\mu^2(e)/\varphi(e)\). The product converges. Finally,
\[
100k^2\log\log T
\le100(\log T)^{2/5}\log\log T
=o(\sqrt{\log T}),
\]
so (U14) dominates the denominator required in (U13), uniformly. This supplies all distribution hypotheses with absolute constants.

By (U15), the density expression in Maynard's Theorem 3.1 satisfies
\[
\frac1k\frac{\varphi(B)}B
\sum_{i=1}^k\frac{\varphi(Q)}Q N_i
\ge \frac14\,\frac{T}{\log T}
\tag{U16}
\]
eventually. Set \(\delta=1/4\); then \(\delta>1/\log k\) once \(k\) is large. With \(\alpha=1\), the coefficients and \(B\) are at most \(T\), and all remaining hypotheses hold.

#### 4.8.5 Apply the uniform cluster theorem and subtract actual squares

Maynard [May16, Theorem 3.1, pp. 1518–1519] now gives absolute constants \(d_0,C_M>0\) such that at least
\[
d_0\,\frac{T}{(\log T)^k\exp(C_Mk)}
\tag{U17}
\]
parameters \(t\in[T,2T)\) have at least \((4C_M)^{-1}\log k\) selected prime values. Here the theorem gives a constant multiple of \(\log k\) primes; it does not assert that all \(k\) forms are prime.

The injective map \(n=b+Qt\) lands in \([X/4,X]\) for sufficiently large \(X\), because \(T=\lfloor X/(3Q)\rfloor\) and \(Q=o(X)\). All primes in \((n,n+H]\) are selected and pass all the panel's local tests. The small-prime lifting proof of PRO-10-L10 covers every \(p\le n\), after its fixed onset.

By (U5) and (U7), \(\log k\gg\log_3X/\log_4X\). The function \(\log_3n/\log_4n\) is increasing eventually. Thus one absolute \(c>0\), independent of the panel and \(\eta\), makes the selected-prime count at least
\[
J(n)=\left\lfloor c\,\frac{\log_3n}{\log_4n}\right\rfloor.
\]
Also (U8) implies \(H\le\log_2n\) uniformly for \(n\ge X/4\), eventually. This proves the first-exterior-prime and width assertions. It does not assert passing primes between \(n+H\) and \(n+\log_2n\).

Since \(T\ge X/(4Q)\) eventually, (U17) gives at least
\[
\frac{d_0}{4}\frac{X}{Q(\log X)^k\exp(C_Mk)}
\tag{U18}
\]
constructed indices. Write \(L=\log_2X\). By (U8) and (U10), the logarithm of the denominator relative to \(X\) is
\[
\log(4/d_0)+\log Q+kL+C_Mk=L^{1+o(1)}.
\]
For each fixed \(\eta>0\), it is at most \(\tfrac12L^{1+\eta}\) eventually. Hence (U18) is at least \(X\exp(-\tfrac12L^{1+\eta})\).

For each fixed pair \((s,a)\), a global square is exactly the equation \(s n!=m^2-a^2\). Apply [BPZ23, Theorem 1.1] directly with its allowed fixed nonzero multiplier \(s\) and the integer polynomial \(P(m)=m^2-a^2\). A finite union over \(\mathcal F\) has at most \(O_{\mathcal F}(X^{33/34})\) indices. This is negligible relative to the constructed count, since
\[
\frac{X^{33/34}}{X\exp(-\tfrac12L^{1+\eta})}
=\exp\left(\tfrac12L^{1+\eta}-\tfrac1{34}\log X\right)\longrightarrow0.
\]
After removal, at least
\[
\tfrac12 X\exp(-\tfrac12L^{1+\eta})
\ge X\exp(-L^{1+\eta})
\]
indices remain, eventually. All panel values are positive nonsquares and have the asserted local roots. This proves PRO-10-L13 with onset depending on \(\mathcal F,\eta\), and universal \(c\). \(\square\)

#### 4.8.6 What changed during the continuation

The first uniform attempt kept the original arbitrary-shift tuple. Its modulus estimate \(\log\log Q\le e^{7k}\) allowed only \(k=\lfloor\log_4X/100\rfloor\), giving depth proportional to \(\log_5n\). An attempted faster rate with that tuple left both the coefficient range and the exceptional-conductor control unverified. The square-divisor tuple changes the mathematical assumption on the offsets, reducing the bound to \(\log\log Q=O(y)\) while \(\log k\asymp y/\log y\). It therefore improves the rate and removes the character-sum input from the strongest theorem.

Fixed-\(K\) quantifiers alone could never justify this improvement. For any prescribed integer-valued \(g(n)\to\infty\), the toy predicate \(K\le\lfloor\sqrt{g(n)}\rfloor\) holds eventually for each fixed \(K\), but fails at \(K=g(n)\) eventually. The uniform estimates (U9)–(U16) provide the additional information.

The actual large-\(X\) modulus was not built computationally. The finite tuple checks in Appendix E test the explicit residue mechanism, not the analytic theorem or its onset.

### 4.9 PRO-10-L15. Matching order within this exact divisor packing

**Unconditional candidate restriction on the method.** For every fixed \(A>0\), there are constants \(C_A,T_A>0\) such that the following holds for every \(T\ge T_A\). Let \(y\ge3\), \(W=\prod_{p\le y}p\), \(H=W^4\), and \(k=2^{\pi(y)-1}\). If \(Q\) is divisible by every prime at most \(H-1\) and \(Q\le(\log T)^A\), then
\[
\log k\le C_A\,\frac{\log_3T}{\log_4T}.
\tag{U19}
\]

**Proof.** From (U5) and \(\pi(\sqrt z)\le\sqrt z\),
\[
\vartheta(z)\ge\frac{\log z}{2}\bigl(\pi(z)-\pi(\sqrt z)\bigr)
\ge\frac{\log2}{4}z-\tfrac12\sqrt z\log z
\ge\frac{\log2}{8}z
\]
eventually. Thus \(\vartheta(z)\gg z\). Divisibility gives
\[
A\log_2T\ge\log Q\ge\vartheta(H-1)\gg H,
\]
with bounded \(H\) absorbed by increasing the constant. Hence \(H\ll_A\log_2T\) and
\[
4\vartheta(y)=\log H\le\log_3T+O_A(1).
\]
The lower bound for \(\vartheta(y)\) yields \(y\ll_A\log_3T\). By (U6),
\(\log k\ll y/\log y\ll_A\log_3T/\log_4T\), using monotonicity of \(u/\log u\) for \(u>e\) and handling bounded \(y\) separately. \(\square\)

Our \(Q\) contains the required primes because the largest Wilson complement contains \((H-1)!\). Its construction attains the order in (U19), since \(\log T\sim\log X\). Consequently, merely optimizing \(y\) in this exact packing cannot increase the order of the number of primes supplied by the particular Maynard lower bound, which is proportional to \(\log k\).

This is not a bound on the actual number of primes among the forms. It does not cover a different tuple, omitted support primes, a stronger clustering result, or an exponent \(A=A(T)\). The hypothesis that \(A\) is fixed is essential.


## 5. Earlier local route and explicit examples

### PRO-10-L5. An exact endpoint obstruction after any fixed prime-free buffer

For every fixed integer \(H\ge1\), there are infinitely many \(n\ge4\) such that \(n+1,\ldots,n+H\) are composite, \(p=n+H+1\) is prime, and

\[
\left(\frac{n!+1}{p}\right)=-1.
\tag{17}
\]

Thus \(p\) is the smallest prime at which \(n!+1\) fails to be locally square.

**Proof.** Put \(f=H!\) and \(W=f(f+(-1)^{H+1})\). If \(H\) is odd, \(f^2<W<(f+1)^2\); if \(H\) is even, \(H\ge2\) and \((f-1)^2<W<f^2\). Thus \(W\) is a positive nonsquare. Write \(W=du^2\), \(d>1\) squarefree.

There is a reduced residue class of odd primes on which \((d/p)=-1\). An explicit construction uses quadratic reciprocity: if \(d=2\), use \(p\equiv5\pmod8\); otherwise choose one odd prime divisor of \(d\), prescribe a nonresidue there, prescribe nonzero quadratic residues at the other odd prime divisors, and prescribe \(p\equiv1\pmod8\). CRT gives the class.

Choose distinct auxiliary primes \(q_j>H\), \(1\le j\le H\), avoiding that character modulus, and impose \(p\equiv j\pmod{q_j}\). Each imposed residue is nonzero. The combined class is reduced, so Dirichlet's theorem [Dir37] supplies infinitely many primes \(p\) in it. Discard the finitely many primes not exceeding all the needed constants, including \(W\) and the auxiliary primes plus \(H\). Then \(p-j\) is composite for every \(j\le H\), and \((W/p)=-1\). Set \(n=p-H-1\) and use (4). All smaller primes are at most \(n\), so PRO-10-L2 completes the assertion. \(\square\)

For \(H=0\), the conclusion that no bounded additive window suffices follows from the \(H=1\) construction; the formula \(W=0!(0!-1)=0\) must not be used as a nonsquare.

This result alone does not address the first \(K\) actual primes, because its buffer contains no primes. That is why the technique was changed in Section 4.

### A simple first-prime passing family

For every prime \(p\equiv1\pmod8\), \(p\ge17\), put \(n=p-2\). The first prime above \(n\) is \(p\), and Wilson gives

\[
n!+1\equiv2\pmod p.
\]

The residue is a nonzero square since \(p\equiv1\pmod8\). The prime number theorem in the fixed class modulo 8 supplies \(\asymp X/\log X\) such candidates up to \(X\). Removing \(O(X^{33/34})\) Brown indices proves that infinitely many are genuine nonsolutions. Section 4 generalizes the conclusion to any fixed number of actual exterior primes without assuming a prime-pairs conjecture.

### Five consecutive exterior primes can already pass at \(n=15\)

Here

\[
A_{15}=1307674368001.
\]

| Exterior prime \(p\) | \(A_{15}\bmod p\) | Legendre symbol |
|---:|---:|---:|
| 17 | 2 | \(+1\) |
| 19 | 17 | \(+1\) |
| 23 | 9 | \(+1\) |
| 29 | 7 | \(+1\) |
| 31 | 2 | \(+1\) |
| 37 | 19 | \(-1\) |

All five positive residues lift to every prime power. The last row proves nonsquareness. Together with PRO-10-L2, this is a completely explicit instance of (1) with \(K=5\). Both the factorial residue calculation and the quadratic-residue decisions were checked by two methods in Appendix B.

## 6. The factorization route: a surviving restriction and decisive controls

### PRO-10-L6. Exact block capacity

At a solution with \(n\ge4\), \(m\) is odd and

\[
N=\frac{n!}{4}=a(a+1),\qquad a=\frac{m-1}{2}.
\tag{18}
\]

The factors are coprime. For each prime \(p\le n\), the complete block

\[
b_p=p^{v_p(N)}
\]

belongs wholly to one factor. Sort the blocks by numerical size as \(b_1\ge\cdots\ge b_{\pi(n)}\), and put \(h=\lfloor\sqrt N\rfloor\). If \(b_1\cdots b_j<h\), each factor at a solution needs more than \(j\) distinct prime divisors.

**Proof.** At a solution \(a^2<N<(a+1)^2\), so \(a=h\). A product of at most \(j\) blocks is at most the product of the \(j\) largest blocks. \(\square\)

The even factor must contain the entire 2-block; the odd factor must omit it. Applying the same maximum-product argument with that block forced or forbidden can strengthen the count. At \(n=6\), the three blocks are \(9,5,4\), and both factors would need at least two blocks, impossible. At \(n=8\), the blocks are \(32,9,7,5\); the even factor needs at least two, while the odd factor needs at least three, again impossible with four available blocks.

An independently recovered asymptotic version is

\[
\forall\varepsilon>0\ \exists n_0(\varepsilon)\
\forall\text{ Brown }n\ge n_0(\varepsilon):
\quad
\min\{\omega(a),\omega(a+1)\}
 \ge
\left(2e^{\gamma-1/2}-\varepsilon\right)
\frac{\sqrt n}{\log n}.
\tag{19}
\]

To see it, if \(t=\omega(d)\) and \(d\in\{a,a+1\}\), Legendre's formula and the decrease of \(\log x/(x-1)\) give

\[
\frac{\log d}{n}
 \le\sum_{j=1}^t\frac{\log p_j}{p_j-1}
 =\log p_t-\gamma+o(1).
\]

The prime-sum identity is unconditional; see [DF08, equations (3.1), (3.6)–(3.8) and the discussion preceding (4.2)]. Integral bounds on \(\log(n!)\) give

\[
\log d=\tfrac12 n\log n-\tfrac12n+O(\log n).
\]

The preceding inequality forces \(t\to\infty\) along any unbounded hypothetical sequence of Brown indices, so the prime-sum asymptotic is applicable. It follows that \(p_t\ge(e^{\gamma-1/2}-o(1))\sqrt n\); the prime number theorem gives (19). This is an implication at every sufficiently large hypothetical solution, not an assumption that such a sequence exists. The coefficient is \(2e^{\gamma-1/2}=2.1605500573\ldots\), and no numerical \(n_0\) is inferred.

**Comparison and limit.** These results coincide with R4.6–R4.8 in the supplied base. They were not promoted as a new result. Their lower bounds remain much smaller than the available \(\pi(n)\) primes, so they do not contradict a large balanced allocation.

### PRO-10-L7. Catalan controls preserve arbitrarily deep factorial data

Let \(n\ge4\), \(F=n!\), and \(N=F/4\). Define Catalan numbers by

\[
C_0=1,\qquad C_{j+1}=\sum_{i=0}^j C_iC_{j-i}.
\]

For an even integer \(r\ge0\), set

\[
T_r=\sum_{j=0}^r(-1)^jC_jN^j,\qquad
M_r=1+2NT_r,\qquad
G_r=M_r^2-1.
\]

Then

\[
G_r>F,\qquad
G_r\equiv F\pmod{FN^{r+1}},\qquad
v_p(G_r)=v_p(F)\quad(p\le n).
\tag{20}
\]

Every prime divisor of \(G_r/F\) exceeds \(n\), and \(G_r\) is not a factorial of any index.

**Proof.** The Catalan recurrence cancels every coefficient of degrees \(1,\ldots,r\) in \(T_r+NT_r^2-1\). Hence

\[
T_r+NT_r^2\equiv1\pmod{N^{r+1}}.
\]

For \(r=2s\),

\[
T_r=1+\sum_{j=1}^s
N^{2j-1}(C_{2j}N-C_{2j-1})\ge1,
\]

because Catalan numbers are nondecreasing and \(N\ge6\). Expanding the square,

\[
G_r=FQ_r,\qquad Q_r=T_r+NT_r^2\ge N+1,
\quad Q_r\equiv1\pmod{N^{r+1}}.
\]

The primes dividing \(N\) are exactly those dividing \(F\), so \(\gcd(Q_r,F)=1\). This proves the valuation statements. Since \(N>n\), \(G_r>(n+1)!\). If \(G_r=k!\), then \(k\ge n+2\), and at least one of \(n+1,n+2\) increases the 2-adic valuation beyond that of \(n!\), a contradiction. \(\square\)

For example, at \(n=4\), \(r=0\) gives \(G=168\) and \(G+1=13^2\); \(r=2\) gives \(G=648024\) and \(G+1=805^2\). Both preserve the exact valuations at 2 and 3. The second agrees with \(24\) modulo \(24\cdot6^3\).

As \(r\) increases through even integers, (20) matches arbitrarily many \(p\)-adic digits at every prime at most \(n\). It does not match the factorial's real size.

### Every local orientation remains possible

Fix signs \(\epsilon_p\in\{1,-1\}\) independently for all primes \(p\le n\), and put \(L=FN^{r+1}\). Solve by CRT

\[
M\equiv\epsilon_p M_r\pmod{p^{v_p(L)}}.
\]

Every sufficiently large positive representative satisfies \(M^2-1=FQ\) with \(Q\equiv1\pmod{N^{r+1}}\) and \(\gcd(Q,F)=1\). At odd \(p\), the sign selects the neighbor containing the full factorial block. Since \(M_r\equiv1\pmod4\), the dyadic sign selects which normalized neighbor contains \(2^{v_2(F)-2}\).

Thus local orientations, their prime counts, and arbitrary finite local precision can coexist with an unwanted rough cofactor \(Q>1\). The missing condition is exact support or exact height. The basic cofactor phenomenon is already R2.4 and the arbitrary-orientation phenomenon R1.41 in the base; the Catalan formula is an explicit realization, with no priority claim.

### PRO-10-L14. All Catalan truncation orders and polynomial degree optimality

The even-order restriction in PRO-10-L7 is unnecessary if the signed root is replaced by its absolute value. Let \(n\ge4\), \(F=n!\), \(N=F/4\), and \(C_j\) be the Catalan numbers. For every integer \(r\ge0\), put
\[
T_r(N)=\sum_{j=0}^r(-1)^jC_jN^j,\quad
M_r=|1+2NT_r(N)|,\quad
Q_r=T_r(N)+NT_r(N)^2,\quad G_r=M_r^2-1.
\]
Then
\[
G_r=FQ_r,\quad Q_r\equiv1\pmod{N^{r+1}},\quad
Q_r\ge N+1,\quad \gcd(Q_r,F)=1,
\]
and \(G_r\) is not any factorial. In particular every prime \(p\le n\) has \(v_p(G_r)=v_p(F)\).

**Proof.** The Catalan recurrence gives the congruence and the square expansion gives \(G_r=FQ_r\). For even \(r\), pair each negative odd term with its following positive even term; monotonicity of the Catalan numbers and \(N\ge6\) give \(T_r\ge1\), hence \(Q_r\ge N+1\). For odd \(r\), pair each even term with its following negative term; \(T_r\le1-N\). Writing \(u=-T_r\ge N-1\), one has
\[
Q_r=Nu^2-u\ge N(N-1)^2-(N-1)=N^3-2N^2+1\ge N+1.
\]
The congruence makes \(Q_r\) coprime to \(N\), hence to \(F\), which has the same prime support. Since \(N>n\), \(G_r\ge F(N+1)>(n+1)!\). If \(G_r=k!\), then \(k\ge n+2\), so one of \(n+1,n+2\) increases its 2-adic valuation beyond that of \(n!\), a contradiction. \(\square\)

There is also a precise restriction on polynomial versions of this control. If \(X(T)\in\mathbb Q[T]\), \(X(0)=\pm1\), and
\[
X(T)^2\equiv1+4T\pmod{T^{r+2}},
\]
then \(\deg X\ge r+1\). At equality the only possibilities are
\[
X(T)=\pm\left(1+2T\sum_{j=0}^r(-1)^jC_jT^j\right).
\]
Indeed, after choosing \(X(0)=1\), the coefficient at degree \(d\) determines \(2x_d\) uniquely from preceding coefficients. Through degree \(r+1\) these coefficients are \(2(-1)^jC_j\), all nonzero. Thus the degree bound and equality classification follow. Also \(\deg((X^2-1)/(4T))=2\deg X-1\ge2r+1\).

This is polynomial degree optimality, not a factorial lower bound or an optimality statement for arbitrary CRT choices. The hypotheses matter: \(N=2,r=1\) gives \(Q_r=1\), and \(N=3,r=1\) gives \(G_r=120=5!\). Appendix F provides the exact tests and their limits.


## 7. A substantive alternate route: factorial dynamics

### PRO-10-L8. Square multipliers restrict a pair of solutions

Suppose \(q\ge2\), \(F\ge0\), and \(X,Y>0\) are integers with

\[
F+1=Y^2,\qquad q^2F+1=X^2.
\]

Then \(Y\le q/2\), and hence \(F\le q^2/4-1\).

**Proof.** One has \(X^2=q^2Y^2-(q^2-1)<q^2Y^2\), so \(X\le qY-1\). Comparison of squares gives

\[
q^2Y^2-q^2+1\le q^2Y^2-2qY+1,
\]

hence \(2qY\le q^2\). \(\square\)

If \(n+1=q^2\), this excludes \(n\) and \(n+1\) from both being Brown indices, because \(n!>q^2/4-1\) for \(n\ge3\). It excludes the pair, not either index alone.

For nonsquare \(R>1\), the situation changes. If \(u>1\) is an integral norm-one unit in \(\mathbb Z[\sqrt R]\), then for every modulus \(B\), some positive power satisfies \(u^h\equiv1\pmod B\), since its residue lies in a finite group of units. The orbit

\[
X_j+Y_j\sqrt R=(1+\sqrt R)u^{hj}
\]

has norm \(1-R\), with \(X_j,Y_j\equiv1\pmod B\). Thus

\[
F_j=Y_j^2-1,\qquad
F_j+1=Y_j^2,\qquad
RF_j+1=X_j^2,\qquad B\mid F_j.
\]

These \(F_j\) become arbitrarily large. Taking \(R=n+1\) and \(B=n!\) shows why divisibility and the exact adjacent multiplier do not replace \(F=n!\).

### PRO-10-L9. An exact-valuation Pell control at \(n=9\)

Put

\[
N=9!=362880,\quad M=210N=76204800,\quad u=19+6\sqrt{10}.
\]

For \(j\ge0\), define

\[
k_j=4320+1814400j,\qquad
u^{k_j}=t_j+s_j\sqrt{10},
\]

\[
Y_j=t_j+s_j,\qquad X_j=t_j+10s_j,\qquad F_j=Y_j^2-1.
\]

Then

\[
F_j>N,\qquad F_j+1=Y_j^2,\qquad10F_j+1=X_j^2,
\tag{21}
\]

and

\[
(v_2(F_j),v_3(F_j),v_5(F_j),v_7(F_j))=(7,4,1,1),
\tag{22}
\]

exactly the signature of \(9!\) at every prime at most 9.

**Proof and certificate.** The norm of \(u\) is 1. Multiplication by \(1+\sqrt{10}\) gives norm \(-9\), proving (21). The exact modular computations in Appendix C certify

\[
u^{4320}\equiv1+28486080\sqrt{10}\pmod M,
\]

\[
u^{8640}\equiv1\pmod N,\qquad
u^{1814400}\equiv1\pmod M.
\]

The last identity also follows by raising the preceding one to the 210th power: \(210N\mid N^2\). Consequently

\[
F_j\equiv56972160=157N\pmod{210N}.
\]

Since \(\gcd(157,210)=1\), all valuations in (22) are exact. For exponent 2 one has \(t=721,s=228,Y=949\), hence \(Y^2-1=900600>N\); all coordinates increase at later positive powers. This proves \(F_j>N\). \(\square\)

The controls have extra primes greater than 9. They are an infinite family of values at the fixed index 9, not an infinite family of factorial indices. Therefore this example alone would not refute an eventual theorem explicitly restricted to \(n>9\). The main theorem has the required unbounded-index quantifier.

At the square-multiplier control \(n=8,R=9\), \((3Y-X)(3Y+X)=8\) has only the positive solution \(X=Y=1\), which gives \(F=0\). Appendix C checks this endpoint by complete factor-pair enumeration.

## 8. Comparison with existing work and status of dependencies

### 8.1 Repository comparison at the supplied base

The authenticated read-only GitHub connector retrieved the following at base

**d3214ab3cca2a42008a472f947825ba8df06fa7b**:

- AGENTS.md; README.md; ai/DIGEST.md; ai/P.md; INDEX.md; claims.sql.
- branches/P-problem.md; branches/G-obstacles.md; docs/brocard-proof-tree.md.
- The referenced proofs in branches/B-modular.md, branches/B-local-power-audit.md, branches/B-witness-scales.md, branches/R-unit-shift-models.md, branches/R-factor-support.md, branches/R-conjugate-height-test.md, branches/A-arithmetic.md, and branches/I-wilson-runs.md.

The SQL was loaded into an in-memory SQLite database. Relevant claim statements, statuses, sources, and review records were inspected. No official records were modified.

| Closest base result | Status recorded in claims.sql | Relationship to this manuscript |
|---|---|---|
| B1.2: all powers of primes at most \(n\) admit roots | derived | Exactly the local-saturation lemma recovered as PRO-10-L2. |
| B3: Wilson complement identity | formalized | Reconstructed in PRO-10-L3; its Lean build was not rerun here. |
| B3.6: most nonsolutions survive sublogarithmic additive windows | derived | Already establishes a strong additive-window barrier. Such a window may contain no exterior prime; it does not itself establish survival at the first \(K\) actual exterior primes. |
| B3.9: fixed-offset witness counts | derived | Counts witnessed indices asymptotically; does not provide pointwise coverage. |
| B3.18: \(n=12,15,23\) survive all moduli supported through \(2n\) | derived | Finite all-power counterexamples. PRO-10-L1 gives an unbounded family for each fixed number of consecutive exterior prime bases. It does not establish infinitely many survivors through \(2n\). |
| R2.4 and R1.41: coprime cofactors and arbitrary local orientations | formalized / derived | The explicit Catalan controls recover and elaborate the same obstruction. |
| R4.6–R4.8: exact and asymptotic support capacity | derived | The surviving factor-support restriction is already present, with the same leading coefficient. |
| C5.1: factorial-value counting bound | published | The main proof uses the primary BPZ paper directly, not the stronger local counting claims. |
| B3.11: individual nonresidue witness under Dirichlet GRH | derived, conditional | Begins with nonsquareness. It cannot establish that premise or classify Brown indices. It is not an input here. |

The scope and proofs behind B1.2, B3.6, B3.9, B3.18, R2.4, R4.6–R4.8, and R1.41 were actually read. Recorded “formalized” statuses are repository reports, not a fresh local verification. A targeted search of the base's claim statements did not locate the first-\(K\) prime-cluster construction. That is a description of this comparison, not a priority claim.

The repository already defeated the first additive-window idea. The next unresolved implication attacked here was the distinction between an interval without primes and a fixed number of actual prime bases. The Maynard/character construction addresses that distinction.

### 8.2 Closest published context

Pomerance–Shparlinski [PS09, §1.1] define an \(x\)-pseudosquare as a positive nonsquare that is \(1\bmod8\) and a nonzero quadratic residue modulo every odd prime at most \(x\). In this language, PRO-10-L1 constructs infinitely many factorial-form \(p_K(n)\)-pseudosquares, with the stronger all-power conclusion following from nonzero roots.

Their equidistribution theorem concerns unrestricted integers in intervals. It cannot be applied directly to the thin sequence \(n!+1\). The factorial-specific construction and the quantitative removal of Brown indices are needed.

Maynard's theorem supplies the actual primes after congruences are fixed. The finite-field bound supplies compatible quadratic signs. BPZ ensures that the resulting thin family cannot consist predominantly of genuine squares. These roles are distinct; none is replaced by a heuristic about “random factorials.”

### 8.3 Hypothesis ledger

| Input | Mathematical status used here | Role |
|---|---|---|
| Wilson, CRT, quadratic reciprocity, elementary root lifting | Established unconditional theorems; needed elementary deductions written above | Exact local identities and assembly |
| Weil character bound / [EFA22, Lemma 6.6, Theorem A.1] | Established unconditional | Compatible simultaneous nonzero-square translates |
| [May16, Theorem 3.1; FGKMT18, Lemmas 7.1–7.2] | Published unconditional; specialization and exceptional-factor choice proved in Section 4.8 | Growing tuple and uniform density/distribution |
| [May16, Theorem 3.4] | Published unconditional, with ineffective constants as stated | Quantitatively many prime clusters in the fixed admissible tuple |
| [BPZ23, Theorem 1.1] | Published unconditional | Subtract all actual Brown indices |
| Ordinary integer abc | Unproved; not used | It would give finiteness in the usual conditional discussion, not this proof |
| GRH, ERH, number-field abc, December 2026 announced statements | Not used | No main or control conclusion depends on them |
| Pinned Lean build and axiom audit | Not performed; elementary source in Appendix G is unrun | No formal verification claimed |

The repository instruction file treats abc and several announcements as standing research hypotheses. The explicit PRO-10 assignment asks for an unconditional main result; the proof above uses none of those standing hypotheses.


### 8.4 Comparison for the continuation

The nearest primary framework remains the theory of pseudosquares [PS09], which concerns general integers rather than the factorial subsequence. Maynard's uniform theorem and FGKMT's distribution lemma supply prime clusters and estimates for linear forms; they do not themselves state the factorial conclusions proved here. The square-divisor tuple retains the factorial shift through Wilson's exact identity, forces all intervening offsets composite, and then removes every actual square using BPZ. These are the additional deductions in Sections 4.7–4.9.

The base comparisons in the table above remain the closest repository results found in this investigation. The continuation adds a specified growing number of actual exterior primes, simultaneous fixed affine families, a sharp condition on their constant terms, and an order bound for this exact packing. No matching statement was located in the inspected base or targeted primary-source search. This is a report of the comparison performed, not a claim of priority or an exhaustive literature search.


## 9. Experiments, exact commands, and reproducibility

The complete executed Python content appears in Appendices A–F. Appendix G separately contains unrun Lean source. Each program uses only the Python standard library. Save each code block under the indicated name and run it without Python's optimization flag, since the diagnostic assertions are intended to execute.

The replay commands for the extracted files in a fresh scratch directory are:

- python3 pro10_factorization.py
- python3 pro10_local.py
- python3 pro10_pell.py
- python3 pro10_panel.py
- python3 pro10_square_offsets.py
- python3 pro10_catalan_extension.py

The source of the mathematically relevant large-\(K\) CRT/Maynard construction is the proof, not a numerical experiment. Neither of the asymptotic constructions had its enormous factorial constants or final modulus constructed computationally. The small square-offset residue mechanism was tested separately. No finite experiment is described as verifying Maynard's theorem or the infinite claim.

| Experiment | Exact input range | Independent methods and limits |
|---|---|---|
| Known solutions and nearby controls | \(1\le n\le100\); separate block enumeration \(4\le n\le50\) | Integer square root versus integer binary-search root through 100. Whole prime-power subsets independently recover the classification through 50. The square-root methods share exact factorial inputs; block reconstruction supplies an additional check through 50. |
| Prime generation | Integers through 5000 | Eratosthenes versus trial division |
| Wilson identity | Every pair \(4\le n<p\le101\), \(p\) prime: 1060 pairs | Exact factorial/Euler criterion versus modular factorial multiplication/exhaustive square residues |
| First exterior primes at \(n=15\) | All exterior primes through 37 | Both local methods agree; nonzero roots imply all powers by the proved lifting lemma |
| Simple first-prime family | \(17\le p\le200\), \(p\equiv1\pmod8\) | Independent square decisions and residue decisions; all eight sampled \(p-2\) are nonsolutions |
| Simultaneous residue patterns | \(k=1,2,3,4\); displayed exact primes | Euler symbols versus explicit square sets. Integer upper bounds for square roots verify rational lower enclosures. Small-prime controls deliberately fail. |
| Block capacities | The eleven indices displayed in Appendix A | Exact arithmetic, single capacity implementation. These table entries are **not** claimed independently cross-checked. |
| Catalan controls | \(n=4,5,6,7,8\), \(r=0,2\) | Exact congruence, gcd and valuation checks. Single implementation, **not** a two-method finite certificate. General result has a written proof. |
| Pell control | Exponents 4320, 8640, 1814400; fixed \(n=9\) | Linear modular recurrence versus full-integer binary matrix power for the primary control; exact modular period checks. Complete factor-pair enumeration at \(n=8\). |
| Affine panel | \(4\le n\le1200\); three expressions; first six exterior primes | 21,546 local decisions by full-integer/Euler versus modular-factorial/enumerated-square methods; 3,591 global square decisions by integer square root versus Newton iteration. Singular cases retained. |
| Square-divisor offsets | \(y=2,3,5,7,11,13\); primes through 1000 | 10,521 Euler/enumeration residue checks; independent prime and divisor lists; 63 dyadic checks. No gigantic complementary factorial evaluated. |
| Catalan extension | \(r=0,\ldots,40\) for coefficients; \(n=4,\ldots,40,\ r=0,\ldots,20\) for 777 controls | Two independent coefficient recursions agree. Numerical control generation has one implementation and is not labeled a two-method certificate. |

All six Python programs completed with exit code zero in the final replay. Complete observed outputs accompany their code. No floating-point value decides primality, squarehood, a congruence, or a valuation.

## 10. Hostile self-review and the remaining task

### 10.1 Attempts to break the main theorem

**Is the CRT class secretly inadmissible?** It is essential to check every prime, including the auxiliary compositeness primes. For a prime dividing the final modulus every selected constant is nonzero; for any other prime there are fewer forbidden roots than residue classes. The proof does not assume that a random CRT class is admissible.

**Could simultaneous square requirements be incompatible at small primes?** Yes. For example, modulo 3 no translate of \(\{0,1\}\) consists entirely of nonzero squares. In the checkpoint proof, the spacing \(P=8z!\) makes all selected shifts equal at every small prime, and the large-prime existence theorem is used only beyond its proven threshold. The continuation instead uses the explicit two cases in (U2); Appendix E checks both and their failure controls. Appendix B preserves the earlier arbitrary-shift failures.

**Could the factorial complement have a zero residue?** The construction tests nonzero square residues modulo every prime divisor of every \(C_i\), not just of their squarefree parts. It therefore prevents the selected prime from dividing the complement constant. The known \(n=5,p=11\) cancellation trap is preserved in the diagnostic range.

**Are there untested primes before the selected ones?** Every unselected offset through \(H\) is forced composite. Without that step the argument would only find passing primes somewhere above \(n\), which would not prove the stated theorem.

**Does divisibility really imply compositeness?** Only after the forced multiple exceeds its auxiliary divisor. The finite initial exceptions are discarded explicitly.

**Does the proof use a prime-tuples conjecture?** No. It asks for at least \(K\) primes among a sufficiently large admissible \(k\)-tuple. It does not ask all selected forms to be prime. The quantitative published Maynard theorem supplies precisely what is used.

**Can a density-zero exceptional set contain the whole family?** It could if only density zero were known. Equation (16) uses a strict power saving to rule that out. Mere infinitude or an \(o(X)\) Brown bound would not justify this step.

**Have limits been exchanged?** The checkpoint fixes \(K,k,z,P,H,Q,b\) before its limit. The continuation instead chooses the growing tuple by (U7), proves uniform coefficient and distribution bounds, and checks density separately. Fixed-\(K\) quantifiers alone would not give the growing-depth theorem.

**Has a numerical cutoff been extracted from an ineffective theorem?** No. The fixed-target theorem has ineffective constants as cited. The continuation uses an effective zero-free input, but no complete numerical onset or value of the depth constant has been evaluated. The finite computations are not joined to an asserted verified tail.

**Does the result disprove every local or CRT approach?** No. It concerns separate local solubility, including finite CRT combinations without a height bound. A common root restricted to the narrow factorial-size interval introduces additional global information and lies outside the theorem.

**Does the main result prove finiteness or classification?** Neither. It proves an infinite family of nonsolutions that even the stated growing-prime local test cannot certify. It leaves the original universal classification unresolved.

### 10.2 Internal review status

Three collaborating AI agents reviewed the new prime-cluster construction. They checked the finite-field signs, reciprocity, excluded zero residues, admissibility at auxiliary primes, the ordering of exterior primes, the exact Maynard theorem, and the quantitative subtraction. They reported no remaining mathematical gap within the stated scope. They also identified several qualifications now incorporated above.

These are internal AI reviews, not human peer review, and do not justify promoting the result to a formally verified status. For the checkpoint, the weakest externally dependent transition is its specialization of Maynard Theorem 3.4. The continuation received a further review by three AI agents and the primary agent. They checked the square-divisor construction, exact maximal offset, prime support through the tuple size, exceptional conductor and induced characters, the normalization in (U13), density, both counting scales, fixed-family uniformity, and the order restriction in PRO-10-L15. They found no remaining gap in the stated candidate results. The strongest objection still requiring independent human scrutiny is the adaptation of FGKMT (7.2)–(7.3) to a chosen prime factor outside the prescribed modulus. Section 4.8 makes that argument and its preserved constants explicit.

### 10.3 The first gap in a classification attempt

The original classification would require an obstruction for each remaining individual index. The proof above supplies no such obstruction. It instead proves that the following prospective lemma is false for every fixed \(K\):

> Every sufficiently large nonsolution has a local square obstruction at one of the first \(K\) exterior primes.

A bound for a witness prime **assuming nonsquareness** would only control certification cost. It would not prove nonsquareness at a hypothetical Brown index. This implication must never be reversed.

The factor route has a different first gap: controlling the complete factorial prime blocks by size or local orientation does not show that no unitary split has difference exactly one. The explicit cofactors in Section 6 demonstrate why valuations alone cannot bridge it.

### 10.4 Next lemmas to test

The continuation resolves a slower, specified version of the original growing-depth question: \(J(n)\) has order \(\log_3n/\log_4n\), not the initially suggested order \(\log_2n\). PRO-10-L15 proves a matching order restriction within the exact divisor packing and a fixed polylogarithmic coefficient range.

The next concrete lemma to test is therefore a different packing or distribution statement: can one construct admissible passing offsets with \(\log k\gg\log_3X\) while retaining the necessary uniform prime density, either by reducing the support modulus or by handling a larger base modulus even when an exceptional conductor divides it? Increasing \(y\) in the current construction alone cannot supply that improvement. Such a result would strengthen a limitation on local certification; it would still not prove the Brocard classification.

For progress toward classification, the next useful positive statement must retain real-size information. To specify a target without the trivial root \(m=1\) of \(m^2\equiv1\pmod{n!}\), put \(N=n!/4\) and

\[
\rho_n=\min\{a\ge1:N\mid a(a+1)\}.
\]

For \(n\ge4\), a Brown index is equivalent to \(\rho_n\le\lfloor\sqrt N\rfloor\): within that interval, \(0<a(a+1)\le N+\sqrt N<2N\), so a positive multiple of \(N\) must equal \(N\). Thus a precise target is \(\rho_n>\lfloor\sqrt N\rfloor\) for every \(n\ge8\). This is an exact restatement and an obligation for a new estimate, not an additional proved restriction. A useful estimate must apply to the particular index of a hypothetical solution, not merely to almost all indices or to a randomized allocation. The base's proof tree makes this same distinction; this manuscript supplies a stronger reason not to discard that height information.

## 11. Provenance, access, and delivery record

- **Assignment:** PRO-10.
- **Model actually exposed:** GPT-6 Astra Pro. The owner subsequently supplied **gpt-6-astra-pro** for commit attribution. That identifier is recorded as owner supplied, not inferred from the exposed display name.
- **Independent work:** the five initial predictions were recorded before the optional research survey. Subagents initially worked from the equation without consulting the prior research. The later prime-cluster result was developed after the comparison and then audited.
- **Initial delivery:** the complete manuscript was delivered without a remote write. Its recovered 61,899-byte source has SHA-256 394efea8e9a3f8b0064d7515606de8122a4d7f6738355503cd79894446902165.
- **Continuation authorization:** the owner explicitly requested an initial commit and push, continued research, a final commit and push, and a pull request. The continuation uses only the designated branch and manuscript path.
- **Repository access:** authenticated GitHub integration reads and repository permission checks succeeded. Shell cloning failed because Git could not obtain credentials for the private repository; the authorized GitHub integration is therefore the delivery mechanism. No Git identity setting was changed.
- **Supplied base:** d3214ab3cca2a42008a472f947825ba8df06fa7b.
- **Observed live main at continuation preflight:** d3214ab3cca2a42008a472f947825ba8df06fa7b. The compare endpoint reported identical, ahead 0, behind 0, and merge base equal to that hash. The exact branch ref and report path were absent at preflight.
- **Instruction checks:** repository AGENTS.md was read at the base. Its referenced owner files at ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md were absent at the checked paths. No applicable local ancestor AGENTS.md was found. The launch's supplied AGENTS instructions were followed.
- **Branch and only tracked path:** research/pro-10-independent; docs/research/2026-12-12-pro-10-independent.md.
- **Verified checkpoint:** 2920319fadafd59503cd7160a842c97bd5bc4a33, sole parent d3214ab3cca2a42008a472f947825ba8df06fa7b. Its only changed path is the specified manuscript. The branch ref was read back at that checkpoint before the final research update.
- **Author identity:** the integration uses glorpware <glorpware@proton.me>, whereas the pinned base author is glorpy <glorpware@proton.me>. Publication was paused at that exact-name check. The owner explicitly authorized the authenticated GitHub identity, retaining gpt-6-astra-pro attribution; the checkpoint was then published. No identity settings were changed.
- **Final commit and pull request:** the final handoff records their immutable identifiers and readback results after publication. This manuscript cannot include its own Git commit hash without changing that hash.
- **Project checker:** python3 -I scripts/check.py was not run: no complete authenticated checkout is available. The integration workflow does not imply that this repository-wide check passed.
- **Owner workspace checker:** python3 tools/check.py was unavailable with the full owner workspace absent.
- **Lean:** Appendix G contains candidate source for the elementary height transition. The pinned files were read: Lean v4.24.0 and Mathlib v4.24.0. Neither lean nor lake is installed here. The source, pinned build, and axiom audit are unrun; no formal-verification claim is made.
- **Artifact checks:** the embedded Python code was extracted and replayed; all six Python programs completed successfully. The final document was checked for required sections, closed code fences, the specified filename, and consistency of printed outputs with actual replay. The three original programs were replayed before the checkpoint; all six are replayed from the final manuscript before the final commit. The square-offset and panel tests use the independent methods specified in Section 9.
- **Whitespace and source consistency:** git diff --no-index --check against the checkpoint emitted no whitespace diagnostics (exit 1 records that the files differ). All six final Python blocks match the extracted sources whose output was checked. This is not a staged Git check or a substitute for the unavailable repository checker.
- **Scope of edits:** only this Markdown manuscript is tracked for delivery. Scratch scripts and source snapshots are intermediate work. Official claim IDs, claims.sql, digests, shared indexes, and Lean registration remain for the integrator.

## 12. Primary references

**[May16]** James Maynard (2016), *Dense clusters of primes in subsets*, Compositio Mathematica **152**, 1517–1554. DOI [10.1112/S0010437X16007296](https://doi.org/10.1112/S0010437X16007296). [Published PDF](https://compositio.nl/Content/prize2018_maynard.pdf); [arXiv:1405.2593v2](https://arxiv.org/abs/1405.2593v2). Theorem 3.4, p. 1520; effectivity qualification, p. 1521; Hypothesis 1 and Theorem 3.1, pp. 1518–1519, for the continuation. All cited statements were read.

**[FGKMT18]** Kevin Ford, Ben Green, Sergei Konyagin, James Maynard, Terence Tao (2018), *Long gaps between primes*, Journal of the American Mathematical Society **31**(1), 65–105. DOI [10.1090/jams/876](https://doi.org/10.1090/jams/876). [arXiv:1412.5029v3](https://arxiv.org/abs/1412.5029v3); [PDF](https://arxiv.org/pdf/1412.5029). Printed arXiv pp. 32–33, Lemmas 7.1–7.2, Corollary 6, equations (7.2)–(7.3). The primary text was read by the primary agent and independently by the reviewing agents. The change in choice of exceptional prime factor is a deduction proved in Section 4.8, not quoted as part of the original lemma. The journal metadata was cross-checked against the publisher's bibliographic records.

**[BPZ23]** Hung M. Bui, Kyle Pratt, Alexandru Zaharescu (2023), *Power savings for counting solutions to polynomial-factorial equations*, Advances in Mathematics **422**, article 109021. DOI [10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021). [arXiv:2204.08423v1](https://arxiv.org/abs/2204.08423v1); [PDF](https://arxiv.org/pdf/2204.08423). Theorem 1.1 and its following sentence, preprint p. 2. The theorem was read in the author preprint; the publisher's article metadata confirms the journal volume. No use is made of the paper's separate conditional remarks.

**[EFA22]** Chaim Even-Zohar, Michael Farber, Lewis Mead (2022), *Ample simplicial complexes*, European Journal of Mathematics **8**, 1–32. DOI [10.1007/s40879-021-00521-5](https://doi.org/10.1007/s40879-021-00521-5). [Open publisher text](https://link.springer.com/article/10.1007/s40879-021-00521-5). Lemma 6.6 and Appendix A, Theorem A.1 and proof. The actual statement and its proof were read; they supply the simultaneous coset-intersection estimate and precise Weil formulation.

**[PS09]** Carl Pomerance, Igor E. Shparlinski (2009), *On Pseudosquares and Pseudopowers*, in Combinatorial Number Theory, de Gruyter, pp. 171–184. DOI [10.1515/9783110208504.171](https://doi.org/10.1515/9783110208504.171). [arXiv:0712.1081v2](https://arxiv.org/abs/0712.1081v2); [author PDF](https://math.dartmouth.edu/~carlp/PDF/PseudoPowers-2.pdf). Section 1.1 and Theorem 1. The definition and distinction between unrestricted integers and the factorial subsequence were checked.

**[Dir37]** Peter Gustav Lejeune Dirichlet (1837), *Beweis des Satzes, dass jede unbegrenzte arithmetische Progression, deren erstes Glied und Differenz ganze Zahlen ohne gemeinschaftlichen Factor sind, unendlich viele Primzahlen enthält*, Abhandlungen der Königlich Preußischen Akademie der Wissenschaften zu Berlin, pp. 45–81. English translation by Ralf Stephan, *There are infinitely many prime numbers in all arithmetic progressions with first term and difference coprime*, [arXiv:0808.1408v2](https://arxiv.org/abs/0808.1408v2). The theorem and original publication information were read on p. 1 of the translation.

**[DF08]** Harold G. Diamond, Kevin Ford (2008), *Generalized Euler constants*, Mathematical Proceedings of the Cambridge Philosophical Society **145**, 27–41. DOI [10.1017/S0305004108001187](https://doi.org/10.1017/S0305004108001187). [arXiv:math/0703508v2](https://arxiv.org/abs/math/0703508v2); [PDF](https://arxiv.org/pdf/math/0703508). Equations (3.1), (3.6)–(3.8), and the discussion preceding (4.2) provide the unconditional prime-sum constant used in the recovered support bound. Stronger RH-dependent estimates elsewhere in the paper are not used.

**Historical Weil lead.** André Weil (1948), *On Some Exponential Sums*, Proceedings of the National Academy of Sciences **34**(5), 204–207, DOI [10.1073/pnas.34.5.204](https://doi.org/10.1073/pnas.34.5.204). The bibliographic record was accessible; direct PDF retrieval from PMC was blocked. The exact character-sum statement was therefore checked in [EFA22], not attributed to an unseen page of the original scan.

**Repository references.** All local claim comparisons refer to the immutable base [d3214ab3cca2a42008a472f947825ba8df06fa7b](https://github.com/glorpware/brocard-problem/tree/d3214ab3cca2a42008a472f947825ba8df06fa7b), particularly [the problem record](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/P-problem.md), [local power audit](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/B-local-power-audit.md), [modular methods](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/B-modular.md), [factor support](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-factor-support.md), and [proof tree](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/docs/brocard-proof-tree.md).


## Appendix A. Prime blocks and explicit Catalan controls

Save the following complete program as pro10_factorization.py. It requires Python 3 and only its standard library.

```python
from math import comb, factorial, gcd, isqrt, prod


def primes_upto(n):
    out = []
    for t in range(2, n + 1):
        if all(t % p for p in out if p * p <= t):
            out.append(t)
    return out


def vp(x, p):
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def blocks(n):
    out = []
    for p in primes_upto(n):
        e, q = 0, p
        while q <= n:
            e += n // q
            q *= p
        e -= 2 if p == 2 else 0
        out.append(p**e)
    return out


# Method A: integer square root of the factorial plus one.
hits_a = [n for n in range(1, 51) if isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1]
# Method B: independent whole-prime-power subset enumeration.
hits_b = []
for n in range(4, 51):
    ds = [1]
    bs = blocks(n)
    N = prod(bs)
    assert 4 * N == factorial(n)
    for b in bs:
        ds += [d * b for d in ds]
    if any(d * (d + 1) == N for d in ds):
        hits_b.append(n)
assert hits_a == hits_b
print("square-root method, 1..50:", hits_a)
print("block method, 4..50:", hits_b)
print(
    "negative controls:",
    [
        (n, isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1)
        for n in (1, 2, 3, 6, 8, 9, 10, 11, 12)
    ],
)
print("block capacities (n, min_blocks, pi(n)):")
for n in (4, 5, 6, 7, 8, 10, 20, 50, 100, 1000, 10000):
    bs = sorted(blocks(n), reverse=True)
    B = isqrt(factorial(n) // 4)
    z, k = 1, 0
    while z < B:
        z *= bs[k]
        k += 1
    print(n, k, len(bs))
print("Catalan controls (n, r, M, F_prime, multiplier):")
for n in (4, 5, 6, 7, 8):
    F = factorial(n)
    N = F // 4
    for r in (0, 2):
        T = sum((-1) ** j * (comb(2 * j, j) // (j + 1)) * N**j for j in range(r + 1))
        M = 1 + 2 * N * T
        G = M * M - 1
        Q = G // F
        assert G > F and G % F == 0
        assert (G - F) % (F * N ** (r + 1)) == 0
        assert gcd(Q, F) == 1
        assert all(vp(G, p) == vp(F, p) for p in primes_upto(n))
        print(n, r, M, G, Q)
```

**Command actually replayed:**

```bash
python3 pro10_factorization.py
```

**Observed output (exit code 0):**

```text
square-root method, 1..50: [4, 5, 7]
block method, 4..50: [4, 5, 7]
negative controls: [(1, False), (2, False), (3, False), (6, False), (8, False), (9, False), (10, False), (11, False), (12, False)]
block capacities (n, min_blocks, pi(n)):
4 1 2
5 1 3
6 2 3
7 2 4
8 2 4
10 2 4
20 3 8
50 3 15
100 4 25
1000 10 168
10000 26 1229
Catalan controls (n, r, M, F_prime, multiplier):
4 0 13 168 7
4 2 805 648024 27001
5 0 61 3720 31
5 2 106261 11291400120 94095001
6 0 361 130320 181
6 2 23263561 541193270400720 751657320001
7 0 2521 6355440 1261
7 2 7998331321 63973303920489605040 12693115857240001
8 0 20161 406465920 10081
8 2 4096566855361 16781860000442312294440320 416216765883985920001
```

## Appendix B. Local residues and their negative controls

Save the following complete program as pro10_local.py. It requires Python 3 and only its standard library.

```python
from math import factorial, isqrt


def prime_trial(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def primes_sieve(limit):
    mark = bytearray(b"\x01") * (limit + 1)
    mark[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if mark[p]:
            mark[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if mark[p]]


def legendre_euler(a, p):
    value = pow(a % p, (p - 1) // 2, p)
    return -1 if value == p - 1 else value


def legendre_squares(a, p):
    a %= p
    return 0 if a == 0 else (1 if a in {x * x % p for x in range(p)} else -1)


def sqrt_floor_binary(a):
    lo, hi = 0, 1 << ((a.bit_length() + 1) // 2)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= a:
            lo = mid
        else:
            hi = mid - 1
    return lo


def factorial_mod(n, p):
    value = 1
    for j in range(1, n + 1):
        value = value * j % p
    return value


primes = primes_sieve(5000)
assert primes == [p for p in range(2, 5001) if prime_trial(p)]

known = []
for n in range(1, 101):
    value = factorial(n) + 1
    a, b = isqrt(value), sqrt_floor_binary(value)
    assert a == b
    if a * a == value:
        known.append((n, a))
print("squares, 1 <= n <= 100:", known)

wilson_count = 0
for p in primes:
    if p > 101:
        break
    for n in range(4, p):
        r = p - n - 1
        f = factorial(r)
        a = f * (f + (-1) ** (r + 1))
        direct = legendre_euler(factorial(n) + 1, p)
        independent = legendre_squares(factorial_mod(n, p) + 1, p)
        assert direct == independent == legendre_euler(a, p)
        wilson_count += 1
print("Wilson cross-check pairs:", wilson_count)

n = 15
value = factorial(n) + 1
external = [p for p in primes if n < p <= 37]
rows = []
for p in external:
    symbol = legendre_euler(value, p)
    assert symbol == legendre_squares(factorial_mod(n, p) + 1, p)
    rows.append((p, value % p, symbol))
assert sqrt_floor_binary(value) ** 2 != value
print("n=15; N=", value, "; external primes through 37:", rows)

first_prime_family = []
for p in primes:
    if p > 200:
        break
    if p >= 17 and p % 8 == 1:
        n = p - 2
        value = factorial(n) + 1
        assert min(q for q in primes if q > n) == p
        assert legendre_euler(value, p) == legendre_squares(value, p) == 1
        assert isqrt(value) == sqrt_floor_binary(value)
        first_prime_family.append((n, p, isqrt(value) ** 2 == value))
print("first-prime PASS controls (n, p, square):", first_prime_family)

patterns = []
for k in range(1, 5):
    threshold = (k * 2**k + 2) ** 2
    ell = min(p for p in primes if p > threshold)
    shifts = list(range(1, k + 1))
    direct_count = sum(
        all(legendre_euler(t + h, ell) == 1 for h in shifts) for t in range(ell)
    )
    square_residues = {x * x % ell for x in range(1, ell)}
    independent_count = sum(
        all((t + h) % ell in square_residues for h in shifts) for t in range(ell)
    )
    assert direct_count == independent_count > 0
    # Multiply the rigorous lower bound by 2**k and use ceil(sqrt(ell)).
    root_ceiling = isqrt(ell) + 1
    error_coefficient = k * 2 ** (k - 1) - 2**k + 1
    lower_numerator = ell - error_coefficient * root_ceiling - k * 2**k
    assert lower_numerator > 0
    assert 2**k * direct_count >= lower_numerator
    patterns.append((k, ell, direct_count, lower_numerator, 2**k))
print("QR patterns (k, ell, exact count, lower numerator, denominator):", patterns)

# Negative controls: the same pattern need not exist at a small prime.
bad = [(3, [0, 1]), (5, [0, 1, 2])]
print(
    "small-prime negative controls:",
    [
        (
            p,
            shifts,
            sum(all(legendre_squares(t + h, p) == 1 for h in shifts) for t in range(p)),
        )
        for p, shifts in bad
    ],
)
```

**Command actually replayed:**

```bash
python3 pro10_local.py
```

**Observed output (exit code 0):**

```text
squares, 1 <= n <= 100: [(4, 5), (5, 11), (7, 71)]
Wilson cross-check pairs: 1060
n=15; N= 1307674368001 ; external primes through 37: [(17, 2, 1), (19, 17, 1), (23, 9, 1), (29, 7, 1), (31, 2, 1), (37, 19, -1)]
first-prime PASS controls (n, p, square): [(15, 17, False), (39, 41, False), (71, 73, False), (87, 89, False), (95, 97, False), (111, 113, False), (135, 137, False), (191, 193, False)]
QR patterns (k, ell, exact count, lower numerator, denominator): [(1, 17, 8, 15, 2), (2, 101, 24, 82, 4), (3, 677, 84, 518, 8), (4, 4357, 270, 3154, 16)]
small-prime negative controls: [(3, [0, 1], 0), (5, [0, 1, 2], 0)]
```

## Appendix C. Two independent Pell calculations

Save the following complete program as pro10_pell.py. It requires Python 3 and only its standard library.

```python
#!/usr/bin/env python3
"""Exact control for n=9; Python standard library only."""

from math import factorial

n, R, a, b = 9, 10, 19, 6
N, rad = factorial(n), 210
M, k, H = N * rad, 4320, 1814400

# Method 1: reduce a linear recurrence modulo M at each step.
t, s = 1, 0
for _ in range(k):
    t, s = (a * t + R * b * s) % M, (b * t + a * s) % M
assert (t, s) == (1, 28486080)
Fmod = ((t + s) ** 2 - 1) % M


# Method 2: binary matrix exponentiation over the full integers.
# Acting on (X,Y), this preserves X^2 - R*Y^2.
def matmul(A, B, modulus=None):
    C = tuple(
        tuple(sum(A[i][r] * B[r][j] for r in range(2)) for j in range(2))
        for i in range(2)
    )
    if modulus is not None:
        C = tuple(tuple(v % modulus for v in row) for row in C)
    return C


def matpower(A, exponent, modulus=None):
    ans = ((1, 0), (0, 1))
    while exponent:
        if exponent & 1:
            ans = matmul(ans, A, modulus)
        A = matmul(A, A, modulus)
        exponent //= 2
    return ans


A = ((a, R * b), (b, a))
P = matpower(A, k)
X, Y = P[0][0] + P[0][1], P[1][0] + P[1][1]
F = Y * Y - 1
assert F % M == Fmod == 56972160
assert F % N == 0 and F > N
assert X * X - R * Y * Y == 1 - R
assert X * X == R * F + 1
assert matpower(A, 8640, N) == ((1, 0), (0, 1))
assert matpower(A, H, M) == ((1, 0), (0, 1))


def valuation(x, p):
    ans = 0
    while x % p == 0:
        ans += 1
        x //= p
    return ans


signature = [(p, valuation(N, p), valuation(F, p)) for p in (2, 3, 5, 7)]
assert all(eN == eF for p, eN, eF in signature)
print("N, M, k, H =", N, M, k, H)
print("u^k coordinates modulo M =", (t, s))
print("F mod M, (F/N) mod 210 =", Fmod, (F // N) % 210)
print("(prime, v_p(9!), v_p(F)) =", signature)
print(
    "residues modulo p^(e+1) =", [(p, F % (p ** (eN + 1))) for p, eN, eF in signature]
)
print(
    "full-integer norm, recurrence, strict-height checks =",
    X * X - R * Y * Y == 1 - R,
    X * X == R * F + 1,
    F > N,
)
print("two-method modular cross-check =", F % M == Fmod)
print(
    "unit-period checks modulo N and M =",
    matpower(A, 8640, N) == ((1, 0), (0, 1)),
    matpower(A, H, M) == ((1, 0), (0, 1)),
)

# Square-multiplier negative control: n=8, R=9.
# (3Y-X)(3Y+X)=8. Enumerate every positive ordered factor pair.
sol = []
for d in range(1, 9):
    if 8 % d:
        continue
    e = 8 // d
    if d <= e and (d + e) % 6 == 0 and (e - d) % 2 == 0:
        sol.append(((e - d) // 2, (d + e) // 6))
assert sol == [(1, 1)]
print("n=8 square-multiplier solutions (X,Y) =", sol)
print("n=8 positive-F controls =", sum(Y * Y - 1 > 0 for X, Y in sol))
```

**Command actually replayed:**

```bash
python3 pro10_pell.py
```

**Observed output (exit code 0):**

```text
N, M, k, H = 362880 76204800 4320 1814400
u^k coordinates modulo M = (1, 28486080)
F mod M, (F/N) mod 210 = 56972160 157
(prime, v_p(9!), v_p(F)) = [(2, 7, 7), (3, 4, 4), (5, 1, 1), (7, 1, 1)]
residues modulo p^(e+1) = [(2, 128), (3, 81), (5, 10), (7, 7)]
full-integer norm, recurrence, strict-height checks = True True True
two-method modular cross-check = True
unit-period checks modulo N and M = True True
n=8 square-multiplier solutions (X,Y) = [(1, 1)]
n=8 positive-F controls = 0
```


## Appendix D. Exact simultaneous affine-family checks

The executed standard-library Python program scans exactly \(4\le n\le1200\), the three pairs \((s,a)=(1,1),(1,2),(2,1)\), and exactly the first six exterior primes for each \(n\). Method A computes each full integer, divides out the exact prime valuation, and uses Euler's criterion. Method B uses factorial products modulo successively increasing prime powers, finds the valuation from the first nonzero residue, and decides unit squareness by enumerating actual squares. Its local decisions do not use full factorial values. A prime sieve is compared with independent trial division. Global square decisions use `math.isqrt` and independent Newton iteration, with separately computed factorial values.

All 21,546 local decisions and all 3,591 global square decisions agreed. For \(10\le n\le1200\), the counts with simultaneous initial exterior pass depth 0,1,2,3 were respectively 1088,89,13,1; none had depth at least 4. The unique depth-3 case was 241. This is a finite observation, not an asymptotic distribution claim. All singular cases were retained: among 460 singular expression/prime pairs, 454 had odd valuation and failed; the six even-valuation cases included four passes and two failures. The output lists all six, avoiding any convention that a zero residue automatically passes at every power.

The known solutions are recovered for the original form, and the shifted and multiplied expressions supply independently different controls. The finite zero-constant example is tested separately. The reported counts cover only the stated principal scan; endpoint controls are additional assertions. No floating-point arithmetic is used for any decision.

**Exact command actually run, exit 0:**

```bash
python3 pro10_panel.py > pro10_panel.out
```

Save the following complete program as `pro10_panel.py`. It requires only Python 3 and its standard library. No formal verification accompanies this deduction; Appendix G addresses a separate elementary lemma.

```python
#!/usr/bin/env python3
"""Exact local-square panel scan; Python 3 standard library only."""

from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from math import isqrt, factorial

NMAX = 1200
DEPTH = 6
PANEL = ((1, 1), (1, 2), (2, 1))


def sieve(limit):
    good = bytearray(b"\x01") * (limit + 1)
    good[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if good[p]:
            good[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)
    return [p for p in range(2, limit + 1) if good[p]]


def prime_trial(a):
    if a < 2:
        return False
    return all(a % d for d in range(2, isqrt(a) + 1))


def next_primes_trial(n, count):
    out = []
    a = n + 1
    while len(out) < count:
        if prime_trial(a):
            out.append(a)
        a += 1
    return out


def valuation_and_unit(a, p):
    e = 0
    while a % p == 0:
        e += 1
        a //= p
    return e, a


def local_A(a, p):
    """Method A: full integer, exact division, Euler's criterion."""
    e, u = valuation_and_unit(a, p)
    if e % 2:
        return False
    return u % 8 == 1 if p == 2 else pow(u, (p - 1) // 2, p) == 1


@lru_cache(None)
def square_units(p):
    """Independent residue decisions by enumerating actual squares."""
    return {x * x % p for x in range(1, p)}


def local_B(n, s, a, p):
    """Method B: modular factorial only, valuation detected by precision."""
    # p-adic precision grows until the residue exposes the exact valuation.
    e = 0
    modulus = p
    while True:
        f = 1
        for k in range(2, n + 1):
            f = f * k % modulus
        residue = (s * f + a * a) % modulus
        if residue:
            # Earlier residues were zero, so v_p = e exactly.
            if e % 2:
                return False
            if p != 2:
                return (residue // (p**e)) in square_units(p)
            # For p=2, recover the odd unit modulo 8, not merely modulo 2.
            modulus = 2 ** (e + 3)
            f = 1
            for k in range(2, n + 1):
                f = f * k % modulus
            unit_mod_8 = ((s * f + a * a) % modulus) // (2**e)
            return unit_mod_8 == 1
        e += 1
        modulus *= p


def square_newton(a):
    """Independent global square decision; no math.isqrt call."""
    if a < 2:
        return True
    x = 1 << ((a.bit_length() + 1) // 2)
    while True:
        y = (x + a // x) // 2
        if y >= x:
            return x * x == a
        x = y


def run():
    primes = sieve(2 * NMAX + 100)
    factorial_n = 1
    depth_counts = Counter()
    controls = []
    square_indices = {pair: [] for pair in PANEL}
    singular = []
    local_decisions = 0
    global_decisions = 0
    saturation_onset = 10  # v_2(10!)=8 >= 2v_2(2)+3; others are units.
    for n in range(1, NMAX + 1):
        factorial_n *= n
        if n < 4:
            continue
        start = bisect_right(primes, n)
        exterior_A = primes[start : start + DEPTH]
        exterior_B = next_primes_trial(n, DEPTH)
        assert exterior_A == exterior_B
        values = {pair: pair[0] * factorial_n + pair[1] ** 2 for pair in PANEL}
        square_flags = {}
        for pair, value in values.items():
            test_A = isqrt(value) ** 2 == value
            test_B = square_newton(pair[0] * factorial(n) + pair[1] ** 2)
            assert test_A == test_B
            square_flags[pair] = test_A
            global_decisions += 1
            if test_A:
                square_indices[pair].append(n)
        successes = []
        for p in exterior_A:
            flags = []
            for s, a in PANEL:
                value = values[(s, a)]
                test_A = local_A(value, p)
                test_B = local_B(n, s, a, p)
                assert test_A == test_B
                local_decisions += 1
                flags.append(test_A)
                if value % p == 0:
                    e, unit = valuation_and_unit(value, p)
                    singular.append((n, s, a, p, e, test_A))
            successes.append(all(flags))
        depth = 0
        for passed in successes:
            if not passed:
                break
            depth += 1
        if n >= saturation_onset:
            depth_counts[depth] += 1
            if depth >= 2 and not any(square_flags.values()):
                controls.append((n, depth, tuple(exterior_A)))
    print("range:", (4, NMAX), "panel:", PANEL, "exterior depth:", DEPTH)
    print("cross-checked local decisions:", local_decisions)
    print("cross-checked global square decisions:", global_decisions)
    print("square indices:", square_indices)
    print(
        "simultaneous initial pass depths for n=10..1200:", sorted(depth_counts.items())
    )
    print("controls with depth >=2, all three values nonsquare:", controls)
    print("singular exterior cases count:", len(singular))
    print(
        "singular valuations and local status counts:",
        sorted(Counter((row[4], row[5]) for row in singular).items()),
    )
    print(
        "all even-valuation singular cases:",
        [row for row in singular if row[4] % 2 == 0],
    )
    for n, s, a, p, e, passed in singular:
        if e % 2 == 0:
            value = s * factorial(n) + a * a
            print(
                "singular unit:",
                (n, s, a, p),
                "valuation:",
                e,
                "unit residue:",
                (value // (p**e)) % p,
                "square:",
                passed,
            )
    # Explicit table for the strongest control; full values are intentionally omitted.
    n, depth, ps = max(controls, key=lambda x: (x[1], -x[0]))
    print("strongest earliest control:", n)
    for p in ps:
        row = []
        for s, a in PANEL:
            value = s * factorial(n) + a * a
            e, u = valuation_and_unit(value, p)
            row.append((value % p, e, u % p, local_A(value, p)))
        print("prime:", p, "rows (residue, valuation, unit residue, square):", row)
    # Negative controls for generic p-adic criterion, including singular reductions.
    negatives = (
        (12, 3, False),
        (18, 3, False),
        (36, 3, True),
        (45, 3, False),
        (25, 5, True),
        (75, 5, False),
        (17, 2, True),
        (12, 2, False),
    )
    for value, p, expected in negatives:
        assert local_A(value, p) == expected
    print("generic p-adic controls:", negatives)
    # n=4,A=n!+4 and n=5,A=n!+4 show why eventual saturation is needed.
    for n, s, a, p in (
        (4, 1, 2, 2),
        (5, 1, 2, 2),
        (6, 1, 2, 2),
        (7, 1, 2, 2),
        (8, 1, 2, 2),
        (5, 1, 1, 11),
    ):
        value = s * factorial(n) + a * a
        assert local_A(value, p) == local_B(n, s, a, p)
        print(
            "endpoint control:",
            (n, s, a, p),
            "value:",
            value,
            "local square:",
            local_A(value, p),
        )

    n, s, a = 4, 1446, 0
    value = s * factorial(n) + a * a
    assert isqrt(value) ** 2 != value and not square_newton(value)
    rows = []
    for p in (2, 3, 5, 241):
        A, B = local_A(value, p), local_B(n, s, a, p)
        assert A == B
        rows.append((p, A))
    print(
        "zero-constant finite exception:",
        (n, s, a * a),
        "value:",
        value,
        "local squares:",
        rows,
    )


if __name__ == "__main__":
    run()
```

**Observed output (exit 0):**

```text
range: (4, 1200) panel: ((1, 1), (1, 2), (2, 1)) exterior depth: 6
cross-checked local decisions: 21546
cross-checked global square decisions: 3591
square indices: {(1, 1): [4, 5, 7], (1, 2): [], (2, 1): [4]}
simultaneous initial pass depths for n=10..1200: [(0, 1088), (1, 89), (2, 13), (3, 1)]
controls with depth >=2, all three values nonsquare: [(12, 2, (13, 17, 19, 23, 29, 31)), (43, 2, (47, 53, 59, 61, 67, 71)), (151, 2, (157, 163, 167, 173, 179, 181)), (189, 2, (191, 193, 197, 199, 211, 223)), (241, 3, (251, 257, 263, 269, 271, 277)), (242, 2, (251, 257, 263, 269, 271, 277)), (477, 2, (479, 487, 491, 499, 503, 509)), (752, 2, (757, 761, 769, 773, 787, 797)), (837, 2, (839, 853, 857, 859, 863, 877)), (1005, 2, (1009, 1013, 1019, 1021, 1031, 1033)), (1029, 2, (1031, 1033, 1039, 1049, 1051, 1061)), (1127, 2, (1129, 1151, 1153, 1163, 1171, 1181)), (1136, 2, (1151, 1153, 1163, 1171, 1181, 1187)), (1156, 2, (1163, 1171, 1181, 1187, 1193, 1201))]
singular exterior cases count: 460
singular valuations and local status counts: [((1, False), 454), ((2, False), 2), ((2, True), 4)]
all even-valuation singular cases: [(4, 1, 1, 5, 2, True), (4, 2, 1, 7, 2, True), (5, 1, 1, 11, 2, True), (12, 1, 1, 13, 2, True), (23, 1, 1, 47, 2, False), (562, 1, 1, 563, 2, False)]
singular unit: (4, 1, 1, 5) valuation: 2 unit residue: 1 square: True
singular unit: (4, 2, 1, 7) valuation: 2 unit residue: 1 square: True
singular unit: (5, 1, 1, 11) valuation: 2 unit residue: 1 square: True
singular unit: (12, 1, 1, 13) valuation: 2 unit residue: 4 square: True
singular unit: (23, 1, 1, 47) valuation: 2 unit residue: 19 square: False
singular unit: (562, 1, 1, 563) valuation: 2 unit residue: 290 square: False
strongest earliest control: 241
prime: 251 rows (residue, valuation, unit residue, square): [(20, 0, 20, True), (23, 0, 23, True), (39, 0, 39, True)]
prime: 257 rows (residue, valuation, unit residue, square): [(95, 0, 95, True), (98, 0, 98, True), (189, 0, 189, True)]
prime: 263 rows (residue, valuation, unit residue, square): [(148, 0, 148, True), (151, 0, 151, True), (32, 0, 32, True)]
prime: 269 rows (residue, valuation, unit residue, square): [(179, 0, 179, False), (182, 0, 182, True), (88, 0, 88, False)]
prime: 271 rows (residue, valuation, unit residue, square): [(188, 0, 188, False), (191, 0, 191, False), (104, 0, 104, False)]
prime: 277 rows (residue, valuation, unit residue, square): [(107, 0, 107, False), (110, 0, 110, False), (213, 0, 213, True)]
generic p-adic controls: ((12, 3, False), (18, 3, False), (36, 3, True), (45, 3, False), (25, 5, True), (75, 5, False), (17, 2, True), (12, 2, False))
endpoint control: (4, 1, 2, 2) value: 28 local square: False
endpoint control: (5, 1, 2, 2) value: 124 local square: False
endpoint control: (6, 1, 2, 2) value: 724 local square: False
endpoint control: (7, 1, 2, 2) value: 5044 local square: False
endpoint control: (8, 1, 2, 2) value: 40324 local square: True
endpoint control: (5, 1, 1, 11) value: 121 local square: True
zero-constant finite exception: (4, 1446, 0) value: 34704 local squares: [(2, True), (3, True), (5, True), (241, False)]
```


## Appendix E. Exact checks of the square-divisor offsets

The input is \(y\in\{2,3,5,7,11,13\}\) and primes through 1000. Offset lists are independently generated by subset products and direct divisor enumeration, primes by Eratosthenes and trial division, and nonzero-square decisions by Euler's criterion and enumeration of actual squares. The 10,521 local decisions and 63 dyadic checks passed. This experiment does not construct the huge complementary factorials, factor their product, or verify an analytic onset.

Three controls deliberately violate a hypothesis: an extra prime factor in a divisor gives zero modulo that prime; removing the common primorial gives a nonresidue; omitting the extra factor 2 gives 5 modulo 8. Complete code and observed output follow.

```bash
python3 pro10_square_offsets.py
```

```python
from math import isqrt, prod

BOUND = 1000
YS = [2, 3, 5, 7, 11, 13]


def sieve(limit):
    ok = bytearray(b"\x01") * (limit + 1)
    ok[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if ok[p]:
            ok[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)
    return [p for p in range(2, limit + 1) if ok[p]]


def trial_primes(limit):
    return [
        n for n in range(2, limit + 1) if all(n % d for d in range(2, isqrt(n) + 1))
    ]


pa = sieve(BOUND)
pb = trial_primes(BOUND)
if pa != pb:
    raise RuntimeError("prime enumerations disagree")
checks = 0
dyadic = 0
for y in YS:
    small = [p for p in pa if p <= y]
    W = prod(small)
    odd = [p for p in small if p != 2]
    div_a = [1]
    for p in odd:
        div_a += [p * d for d in div_a]
    ha = sorted((2 * W * d) ** 2 for d in div_a)
    w_b = 2
    for j in range(3, y + 1):
        if all(j % d for d in range(2, isqrt(j) + 1)):
            w_b *= j
    div_b = [d for d in range(1, w_b // 2 + 1) if (w_b // 2) % d == 0]
    hb = sorted(4 * w_b * w_b * d * d for d in div_b)
    if ha != hb or len(ha) != 2 ** (len(small) - 1) or ha[-1] != W**4:
        raise RuntimeError("offset generation discrepancy")
    for h in ha:
        if h % 16 or (h + 1) % 8 != 1:
            raise RuntimeError("dyadic failure")
        dyadic += 1
    for ell in pa:
        if ell == 2:
            continue
        n_res = 1 if ell <= y else 0
        squares = {a * a % ell for a in range(1, ell)}
        for h in ha:
            v = (n_res + h) % ell
            test_a = v != 0 and pow(v, (ell - 1) // 2, ell) == 1
            test_b = v in squares
            if not (test_a and test_b):
                raise RuntimeError(("residue failure", y, ell, h))
            checks += 1
    print("row y,k,H:", y, len(ha), ha[-1])
print("independent prime lists agree:", len(pa), "primes <=", BOUND)
print("Euler and enumerated-square checks:", checks)
print("dyadic checks:", dyadic)
# Controls intentionally violate one construction condition.
control1 = (0 + (2 * 6 * 5) ** 2) % 5
control2 = (1 + (2 * 1) ** 2) % 3
control3 = (1 + (6 * 1) ** 2) % 8
if (control1, control2, control3) != (0, 2, 5):
    raise RuntimeError("negative controls")
print(
    "negative controls: extra support ->",
    control1,
    "; missing common prime ->",
    control2,
    "; missing factor 2 ->",
    control3,
)
```

**Observed output (exit 0):**

```text
row y,k,H: 2 1 16
row y,k,H: 3 2 1296
row y,k,H: 5 4 810000
row y,k,H: 7 8 1944810000
row y,k,H: 11 16 28473963210000
row y,k,H: 13 32 813244863240810000
independent prime lists agree: 168 primes <= 1000
Euler and enumerated-square checks: 10521
dyadic checks: 63
negative controls: extra support -> 0 ; missing common prime -> 2 ; missing factor 2 -> 5
```


## Appendix F. Catalan extension and coefficient checks

The coefficient test uses \(r=0,\ldots,40\), comparing Catalan convolution with an independent rational recursion for the formal square root. The numerical controls use \(n=4,\ldots,40\) and \(r=0,\ldots,20\), giving 777 cases, including 370 odd orders. Their identity, congruence, coprimality, height and factorial exclusion are checked exactly. The coefficient result is cross-checked by two constructions; the numerical family uses one implementation and is not labeled an independent two-method certificate.

The \(N=2\) and \(N=3\) controls demonstrate failures when the factorial hypotheses are weakened. An initial test harness accidentally used an integer right-hand side followed by division by 2, creating floating point, and failed the coefficient comparison. Replacing it by Fraction corrected the harness. Only the exact version below supplies the reported evidence; no floating-point comparison is used for a mathematical decision in it.

```bash
python3 pro10_catalan_extension.py
```

```python
from math import comb, factorial, gcd, isqrt
from fractions import Fraction


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def catalan_rec(r):
    c = [1]
    for k in range(r):
        c.append(sum(c[j] * c[k - j] for j in range(k + 1)))
    return c


def root_rec(d):
    h = [Fraction(1)]
    for k in range(1, d + 1):
        rhs = Fraction(4 if k == 1 else 0)
        h.append((rhs - sum(h[j] * h[k - j] for j in range(1, k))) / 2)
    return h


count = 0
for r in range(41):
    C = catalan_rec(r)
    if C != [comb(2 * j, j) // (j + 1) for j in range(r + 1)]:
        raise RuntimeError("Catalan discrepancy")
    X = [1] + [2 * (-1) ** j * C[j] for j in range(r + 1)]
    if X != root_rec(r + 1):
        raise RuntimeError("root coefficient discrepancy")
    if mul(X, X)[: r + 2] != [1, 4] + [0] * r:
        raise RuntimeError("precision failure")
    if X[-1] == 0:
        raise RuntimeError("degree failure")
    count += 1
print("independent coefficient constructions agree:", count, "r = 0..40")

cases = 0
odd = 0
for n in range(4, 41):
    F = factorial(n)
    N = F // 4
    for r in range(21):
        C = catalan_rec(r)
        T = sum((-1) ** j * C[j] * N**j for j in range(r + 1))
        raw = 1 + 2 * N * T
        M = abs(raw)
        G = M * M - 1
        Q = T + N * T * T
        if G != F * Q or (Q - 1) % N ** (r + 1) or Q < N + 1 or gcd(Q, F) != 1:
            raise RuntimeError("control identity")
        if G <= factorial(n + 1):
            raise RuntimeError("height")
        if (raw > 0) != (r % 2 == 0):
            raise RuntimeError("sign")
        if isqrt(G + 1) != M:
            raise RuntimeError("square root")
        k = n + 2
        fact = factorial(k)
        while fact < G:
            k += 1
            fact *= k
        if fact == G:
            raise RuntimeError("factorial impostor")
        cases += 1
        odd += r % 2
print("controls checked:", cases, "including", odd, "odd r; n = 4..40, r = 0..20")
for n, r in [(4, 0), (4, 1), (4, 2), (5, 1)]:
    F = factorial(n)
    N = F // 4
    C = catalan_rec(r)
    T = sum((-1) ** j * C[j] * N**j for j in range(r + 1))
    M = 1 + 2 * N * T
    Q = T + N * T * T
    print("row:", n, r, "signed root", M, "Q", Q, "G", F * Q)
print("negative endpoint N=2,r=1: Q =", 1 + 2**2 * (2 - 2))
print("negative endpoint N=3,r=1: G =", 4 * 3 * (1 + 3**2 * (3 - 2)), "= 5!")
```

**Observed output (exit 0):**

```text
independent coefficient constructions agree: 41 r = 0..40
controls checked: 777 including 370 odd r; n = 4..40, r = 0..20
row: 4 0 signed root 13 Q 7 G 168
row: 4 1 signed root -59 Q 145 G 3480
row: 4 2 signed root 805 Q 27001 G 648024
row: 5 1 signed root -1739 Q 25201 G 3024120
negative endpoint N=2,r=1: Q = 1
negative endpoint N=3,r=1: G = 120 = 5!
```


## Appendix G. Unchecked Lean source for the height transition

The repository instruction file requests Lean proof source with research evidence. The following source records only the elementary transition used in Section 10.4: a positive multiple of $N$ below $2N$ equals $N$, so a sufficiently small positive congruence root gives an exact square identity. It does not formalize the prime-distribution results or PRO-10-L1, L10, or L13.

**Check status: UNRUN.** The pinned repository files specify `leanprover/lean4:v4.24.0` and Mathlib `v4.24.0`. Neither `lean` nor `lake` is installed in this session, and no software was installed. This is candidate source, not a successful Lean verification. No axiom-audit output is claimed. No `sorry` or new axiom is intentionally introduced in this source; that textual fact is not a substitute for compiling and auditing it.

For a reviewer with the pinned checkout, save the block as a temporary `Pro10HeightCheck.lean` in the Lean package and run the following command. **This command was not run here.** Official registration is left to the integrator.

```bash
lake env lean Pro10HeightCheck.lean
```

```lean
import Mathlib

namespace Pro10Candidate

theorem positive_multiple_below_twice
    {N A : ℕ} (hN : 0 < N) (hA : 0 < A)
    (hdiv : N ∣ A) (hbound : A < 2 * N) : A = N := by
  rcases hdiv with ⟨k, rfl⟩
  have hk_ne : k ≠ 0 := by
    intro hk
    simp [hk] at hA
  have hk_lt : k < 2 := by
    apply (Nat.mul_lt_mul_left hN).mp
    simpa [Nat.mul_comm] using hbound
  have hk : k = 1 := by omega
  simp [hk]

theorem square_from_small_consecutive_product
    {N a : ℕ} (hN : 0 < N) (ha : 0 < a)
    (hdiv : N ∣ a * (a + 1))
    (hbound : a * (a + 1) < 2 * N) :
    (2 * a + 1) ^ 2 = 4 * N + 1 := by
  have hp : 0 < a * (a + 1) := Nat.mul_pos ha (by omega)
  have heq : a * (a + 1) = N :=
    positive_multiple_below_twice hN hp hdiv hbound
  calc
    (2 * a + 1) ^ 2 = 4 * (a * (a + 1)) + 1 := by ring
    _ = 4 * N + 1 := by rw [heq]

#print axioms positive_multiple_below_twice
#print axioms square_from_small_consecutive_product

end Pro10Candidate
```

The two `#print axioms` commands are an audit request embedded in the unrun source. They are not an audit result. The written arithmetic proof in Section 10.4 stands independently of this proposed formalization.
