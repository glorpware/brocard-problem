# PRO-10 — Arbitrarily many exterior primes can miss a factorial nonsquare

**Date:** 12 December 2026.
**Intended path:** docs/research/2026-12-12-pro-10-independent.md
**Intended branch:** research/pro-10-independent
**Status:** AI-generated mathematical deductions with written proofs, pending independent human review. The principal theorem uses published unconditional results. It has not been formalized in Lean. No claim of priority is made.

## 1. Strongest result and its exact scope

Write \(F_n=n!\) and \(A_n=n!+1\). A **Brown index** is a positive integer \(n\) for which \(A_n\) is an integer square. For \(j\ge1\), let \(p_j(n)\) be the \(j\)-th prime strictly greater than \(n\). An integer is **locally square at \(p\)** if it has a square root in the ring \(\mathbb Z_p\) of \(p\)-adic integers. For a positive integer, this implies solvability of the square congruence at every power of \(p\).

### PRO-10-L1. No bounded number of exterior prime bases suffices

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

**What it does not change.** This does not prove that the Brown indices are exactly \(4,5,7\), or even that there are only finitely many. It does not obstruct a method that uses a number of prime bases growing with \(n\), chooses a more distant prime by another rule, or combines congruence roots with a bound on one common integer root. In particular, a congruence root need not lie near \(\sqrt{n!}\).

The proof occupies Sections 3–4. Its three non-elementary inputs are a standard finite-field character-sum bound, Maynard's theorem on prime values of admissible linear forms, and the published power-saving bound of Bui–Pratt–Zaharescu for the number of Brown indices. The theorem assumes neither abc nor a Riemann hypothesis nor any announced result.

## 2. Independent predictions preserved before the survey

The following predictions were written to a scratch record before the optional repository and literature survey. Only the repository's instruction file was read first. They deliberately start from consequences of a single putative solution.

| Route | Object forced by one solution | Initial prediction | Outcome |
|---|---|---|---|
| Prime-power allocation | Coprime consecutive factors \(a=(m-1)/2\), \(a+1=(m+1)/2\), with \(a(a+1)=n!/4\) | The exact factorial valuation signature might eventually make every allocation incompatible with difference one. | Exact capacity inequalities survive. The asymptotic support bound recovered here is already R4.7 in the base. Local valuations and orientations alone admit explicit nonfactorial controls. |
| Quadratic unit | For \(n!=Ds^2\), the norm-one unit \(m+s\sqrt D\) | Smoothness and valuations of \(s\) might force a uniform restriction on the unit exponent. | No uniform exponent bound was proved. The known \(n=7\) solution is already an iterated unit: \(71+12\sqrt{35}=(6+\sqrt{35})^2\). The field and prescribed coefficient vary with \(n\). |
| Exterior prime tests | For prime \(p=n+r+1\), a square represented by the Wilson complement \(r!(r!+(-1)^{r+1})\) modulo \(p\) | A fixed finite family of offsets or sufficiently many fixed local tests might exclude every large index. | The fixed-offset prediction fails. After finding this substantially covered by the base, the investigation changed to the first \(K\) actual exterior primes. The stronger failure theorem is PRO-10-L1. |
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
| [May16, Theorem 3.4] | Published unconditional, with ineffective constants as stated | Quantitatively many prime clusters in the fixed admissible tuple |
| [BPZ23, Theorem 1.1] | Published unconditional | Subtract all actual Brown indices |
| Ordinary integer abc | Unproved; not used | It would give finiteness in the usual conditional discussion, not this proof |
| GRH, ERH, number-field abc, December 2026 announced statements | Not used | No main or control conclusion depends on them |
| Pinned Lean build and axiom audit | Not performed | No formal verification claimed |

The repository instruction file treats abc and several announcements as standing research hypotheses. The explicit PRO-10 assignment asks for an unconditional main result; the proof above uses none of those standing hypotheses.

## 9. Experiments, exact commands, and reproducibility

The entire executable content appears in Appendices A–C. Each program uses only the Python standard library. Save each code block under the indicated name and run it without Python's optimization flag, since the diagnostic assertions are intended to execute.

The replay commands, run in a fresh scratch replay directory, are:

- python3 pro10_factorization.py
- python3 pro10_local.py
- python3 pro10_pell.py

The source of the mathematically relevant large-\(K\) CRT/Maynard construction is the proof, not a numerical experiment. Its enormous tuple and modulus were **not constructed computationally**. No finite experiment is described as verifying Maynard's theorem or the infinite claim.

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

All programs completed with exit code zero in the final replay. Complete observed outputs accompany their code. No floating-point value decides primality, squarehood, a congruence, or a valuation.

## 10. Hostile self-review and the remaining task

### 10.1 Attempts to break the main theorem

**Is the CRT class secretly inadmissible?** It is essential to check every prime, including the auxiliary compositeness primes. For a prime dividing the final modulus every selected constant is nonzero; for any other prime there are fewer forbidden roots than residue classes. The proof does not assume that a random CRT class is admissible.

**Could simultaneous square requirements be incompatible at small primes?** Yes. For example, modulo 3 no translate of \(\{0,1\}\) consists entirely of nonzero squares. The spacing \(P=8z!\) makes all selected shifts equal at every small prime; the large-prime existence theorem is only applied beyond its proven threshold. Appendix B contains deliberate failures when that safeguard is removed.

**Could the factorial complement have a zero residue?** The construction tests nonzero square residues modulo every prime divisor of every \(C_i\), not just of their squarefree parts. It therefore prevents the selected prime from dividing the complement constant. The known \(n=5,p=11\) cancellation trap is preserved in the diagnostic range.

**Are there untested primes before the selected ones?** Every unselected offset through \(H\) is forced composite. Without that step the argument would only find passing primes somewhere above \(n\), which would not prove the stated theorem.

**Does divisibility really imply compositeness?** Only after the forced multiple exceeds its auxiliary divisor. The finite initial exceptions are discarded explicitly.

**Does the proof use a prime-tuples conjecture?** No. It asks for at least \(K\) primes among a sufficiently large admissible \(k\)-tuple. It does not ask all selected forms to be prime. The quantitative published Maynard theorem supplies precisely what is used.

**Can a density-zero exceptional set contain the whole family?** It could if only density zero were known. Equation (16) uses a strict power saving to rule that out. Mere infinitude or an \(o(X)\) Brown bound would not justify this step.

**Have limits been exchanged?** No. \(K,k,z,P,H,Q,b\) are fixed in that order. Only then does \(x\) grow. No conclusion for a prescribed growing \(K(n)\) follows.

**Has a numerical cutoff been extracted from an ineffective theorem?** No. The ineffective constants in the cited Maynard result are acknowledged. The small computational range is not connected to an asserted effective tail.

**Does the result disprove every local or CRT approach?** No. It concerns separate local solubility, including finite CRT combinations without a height bound. A common root restricted to the narrow factorial-size interval introduces additional global information and lies outside the theorem.

**Does the main result prove finiteness or classification?** Neither. It proves an infinite family of nonsolutions that a bounded-prime local test cannot certify. It leaves the original universal classification unresolved.

### 10.2 Internal review status

Three collaborating AI agents reviewed the new prime-cluster construction. They checked the finite-field signs, reciprocity, excluded zero residues, admissibility at auxiliary primes, the ordering of exterior primes, the exact Maynard theorem, and the quantitative subtraction. They reported no remaining mathematical gap within the stated scope. They also identified several qualifications now incorporated above.

These are internal AI reviews, not human peer review, and do not justify promoting the result to a formally verified status. The weakest externally dependent transition is the application of Maynard's Theorem 3.4 after the very large but fixed congruence modulus is constructed. Its coefficients satisfy the published hypotheses eventually; an independent reviewer should check this specialization first, followed by (16).

### 10.3 The first gap in a classification attempt

The original classification would require an obstruction for each remaining individual index. The proof above supplies no such obstruction. It instead proves that the following prospective lemma is false for every fixed \(K\):

> Every sufficiently large nonsolution has a local square obstruction at one of the first \(K\) exterior primes.

A bound for a witness prime **assuming nonsquareness** would only control certification cost. It would not prove nonsquareness at a hypothetical Brown index. This implication must never be reversed.

The factor route has a different first gap: controlling the complete factorial prime blocks by size or local orientation does not show that no unitary split has difference exactly one. The explicit cofactors in Section 6 demonstrate why valuations alone cannot bridge it.

### 10.4 Next lemmas to test

The immediate continuation of the negative theorem is a uniformity problem:

> Can one prove infinitely many factorial nonsquares satisfying (1) for a specified unbounded function \(K(n)\), for example \(K(n)=\lfloor c\log\log n\rfloor\) with an absolute \(c>0\)?

The present proof does not establish that. Its tuple, residue modulus, and ineffective onset depend on fixed \(K\). An actual uniform extension would need to control those dependencies in the prime-cluster theorem and in the character construction.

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
- **Branch and only tracked path:** research/pro-10-independent; docs/research/2026-12-12-pro-10-independent.md. Commit hashes and remote-ref verification are recorded in the final handoff; this checkpoint is prepared before publication.
- **Project checker:** python3 -I scripts/check.py was not run: no complete authenticated checkout is available. The integration workflow does not imply that this repository-wide check passed.
- **Owner workspace checker:** python3 tools/check.py was unavailable with the full owner workspace absent.
- **Lean:** no Lean source is offered. No pinned build or axiom audit was performed. No formal-verification claim is made.
- **Artifact checks:** the embedded Python code was extracted and replayed; all three scripts completed successfully. The final document was checked for required sections, closed code fences, the specified filename, and consistency of printed outputs with actual replay. The continuation replays these checks before its checkpoint.
- **Scope of edits:** only this Markdown manuscript is tracked for delivery. Scratch scripts and source snapshots are intermediate work. Official claim IDs, claims.sql, digests, shared indexes, and Lean registration remain for the integrator.

## 12. Primary references

**[May16]** James Maynard (2016), *Dense clusters of primes in subsets*, Compositio Mathematica **152**, 1517–1554. DOI [10.1112/S0010437X16007296](https://doi.org/10.1112/S0010437X16007296). [Published PDF](https://compositio.nl/Content/prize2018_maynard.pdf); [arXiv:1405.2593v2](https://arxiv.org/abs/1405.2593v2). Theorem 3.4, p. 1520; effectivity qualification, p. 1521. Both the theorem and qualification were read.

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
        out.append(p ** e)
    return out


# Method A: integer square root of the factorial plus one.
hits_a = [n for n in range(1, 51)
          if isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1]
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
print('square-root method, 1..50:', hits_a)
print('block method, 4..50:', hits_b)
print('negative controls:', [(n, isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1)
                             for n in (1, 2, 3, 6, 8, 9, 10, 11, 12)])
print('block capacities (n, min_blocks, pi(n)):')
for n in (4, 5, 6, 7, 8, 10, 20, 50, 100, 1000, 10000):
    bs = sorted(blocks(n), reverse=True)
    B = isqrt(factorial(n) // 4)
    z, k = 1, 0
    while z < B:
        z *= bs[k]
        k += 1
    print(n, k, len(bs))
print('Catalan controls (n, r, M, F_prime, multiplier):')
for n in (4, 5, 6, 7, 8):
    F = factorial(n)
    N = F // 4
    for r in (0, 2):
        T = sum((-1) ** j * (comb(2 * j, j) // (j + 1)) * N ** j
                for j in range(r + 1))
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
            mark[p * p:limit + 1:p] = b"\x00" * ((limit - p * p) // p + 1)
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
    threshold = (k * 2 ** k + 2) ** 2
    ell = min(p for p in primes if p > threshold)
    shifts = list(range(1, k + 1))
    direct_count = sum(all(legendre_euler(t + h, ell) == 1 for h in shifts)
                       for t in range(ell))
    square_residues = {x * x % ell for x in range(1, ell)}
    independent_count = sum(all((t + h) % ell in square_residues for h in shifts)
                            for t in range(ell))
    assert direct_count == independent_count > 0
    # Multiply the rigorous lower bound by 2**k and use ceil(sqrt(ell)).
    root_ceiling = isqrt(ell) + 1
    error_coefficient = k * 2 ** (k - 1) - 2 ** k + 1
    lower_numerator = ell - error_coefficient * root_ceiling - k * 2 ** k
    assert lower_numerator > 0
    assert 2 ** k * direct_count >= lower_numerator
    patterns.append((k, ell, direct_count, lower_numerator, 2 ** k))
print("QR patterns (k, ell, exact count, lower numerator, denominator):", patterns)

# Negative controls: the same pattern need not exist at a small prime.
bad = [(3, [0, 1]), (5, [0, 1, 2])]
print("small-prime negative controls:",
      [(p, shifts, sum(all(legendre_squares(t + h, p) == 1 for h in shifts)
                       for t in range(p))) for p, shifts in bad])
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
    t, s = (a*t + R*b*s) % M, (b*t + a*s) % M
assert (t, s) == (1, 28486080)
Fmod = ((t+s)**2 - 1) % M

# Method 2: binary matrix exponentiation over the full integers.
# Acting on (X,Y), this preserves X^2 - R*Y^2.
def matmul(A, B, modulus=None):
    C = tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2))
                    for j in range(2)) for i in range(2))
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

A = ((a, R*b), (b, a))
P = matpower(A, k)
X, Y = P[0][0]+P[0][1], P[1][0]+P[1][1]
F = Y*Y - 1
assert F % M == Fmod == 56972160
assert F % N == 0 and F > N
assert X*X - R*Y*Y == 1-R
assert X*X == R*F + 1
assert matpower(A, 8640, N) == ((1, 0), (0, 1))
assert matpower(A, H, M) == ((1, 0), (0, 1))

def valuation(x, p):
    ans = 0
    while x % p == 0:
        ans += 1
        x //= p
    return ans

signature = [(p, valuation(N, p), valuation(F, p)) for p in (2,3,5,7)]
assert all(eN == eF for p,eN,eF in signature)
print('N, M, k, H =', N, M, k, H)
print('u^k coordinates modulo M =', (t, s))
print('F mod M, (F/N) mod 210 =', Fmod, (F//N) % 210)
print('(prime, v_p(9!), v_p(F)) =', signature)
print('residues modulo p^(e+1) =',
      [(p, F % (p**(eN+1))) for p,eN,eF in signature])
print('full-integer norm, recurrence, strict-height checks =',
      X*X-R*Y*Y == 1-R, X*X == R*F+1, F>N)
print('two-method modular cross-check =', F%M == Fmod)
print('unit-period checks modulo N and M =',
      matpower(A,8640,N) == ((1,0),(0,1)),
      matpower(A,H,M) == ((1,0),(0,1)))

# Square-multiplier negative control: n=8, R=9.
# (3Y-X)(3Y+X)=8. Enumerate every positive ordered factor pair.
sol = []
for d in range(1, 9):
    if 8 % d:
        continue
    e = 8//d
    if d <= e and (d+e) % 6 == 0 and (e-d) % 2 == 0:
        sol.append(((e-d)//2, (d+e)//6))
assert sol == [(1,1)]
print('n=8 square-multiplier solutions (X,Y) =', sol)
print('n=8 positive-F controls =', sum(Y*Y-1>0 for X,Y in sol))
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
