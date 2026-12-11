# C9 — A separate polynomial-factorial determinant argument

This note extends the counting mechanism to a fixed polynomial. It is a
separate written deduction, with its own review scope. The elementary
Brown proof is in [C9.1–3](C-brown-index-count-r4.md). All logarithms are natural.

### C9.4 Multiplicity-weighted root clustering at every prime

**Plain statement:** Fix \(P\in\mathbb Z[X]\) of degree \(d\ge2\) with
at least two distinct roots, and \(s\in\mathbb Z\setminus\{0\}\). At every
prime \(p\), the integer solutions of \(P(x)=s n!\), \(n\ge N\), can be
assigned to the distinct roots of \(P\) in \(\overline{\mathbb Q}_p\).
If two solutions receive the same root of multiplicity \(m\), then

\[
v_p(x-y)\ge\frac{v_p(N!)-C_p}{m},
\tag{1}
\]

where \(C_p\ge0\) depends only on \(P,s,p\), and \(C_p=0\) for all
but finitely many primes. Consequently
\(C_*:=\sum_p C_p\log p<\infty\).

**Proof idea:** Assign each integer to a closest root in the p-adic metric.
Distances to all other roots are bounded by fixed root separations. The
ultrametric inequality then bounds differences of integers assigned to the
same root. Multiplicities are retained explicitly.

Write, in a splitting field over \(\mathbb Q_p\),

\[
P(X)=c_d\prod_{\alpha\in R_p}(X-\alpha)^{m_\alpha},
\qquad \sum_\alpha m_\alpha=d.
\]

Use the normalized valuation \(v_p(p)=1\), extended to that field, and put

\[
A_p=\max\bigl(0,\max_{\alpha\ne\beta}v_p(\alpha-\beta)\bigr),
\qquad
C_p=\max\bigl(0,v_p(c_d)+dA_p-v_p(s)\bigr).
\]

For an integer \(x\) with \(P(x)\ne0\), choose a root \(\alpha\)
maximizing \(v_p(x-\alpha)\), breaking ties by any fixed ordering. If
\(\beta\ne\alpha\) and \(v_p(x-\beta)>v_p(\alpha-\beta)\), the
ultrametric equality forces
\(v_p(x-\alpha)=v_p(\alpha-\beta)<v_p(x-\beta)\), a contradiction.
Therefore every other root has \(v_p(x-\beta)\le A_p\), and

\[
\begin{aligned}
v_p(P(x))
&=v_p(c_d)+\sum_\beta m_\beta v_p(x-\beta)\\
&\le m_\alpha v_p(x-\alpha)+v_p(c_d)+dA_p.
\end{aligned}
\]

Since \(v_p(P(x))=v_p(s)+v_p(n!)\ge v_p(s)+v_p(N!)\),
we obtain \(v_p(x-\alpha)\ge(v_p(N!)-C_p)/m_\alpha\). Apply the
ultrametric inequality to two integers of the same color to prove (1).
This reasoning does not require a root to lie in \(\mathbb Q_p\), or the
threshold in (1) to be positive.

For completeness, write \(P=c\prod_j f_j^{e_j}\) with distinct primitive
irreducible polynomials \(f_j\in\mathbb Z[X]\), and let
\(F=\prod_j f_j\). Outside the finite set of primes dividing the nonzero
integer \(c_d\operatorname{disc}(F)\), all roots are integral and distinct
roots have separation of valuation zero. Hence \(A_p=0\),
\(v_p(c_d)=0\), and \(C_p=0\), since \(s\) is integral.
The discriminant of this **squarefree** polynomial is used, not that of
\(P\) when \(P\) has repeated roots.

### C9.5 A cubic-logarithmic count for every fixed polynomial

**Plain statement:** For every fixed \(P\in\mathbb Z[X]\) of degree
\(d\ge2\), and every fixed \(s\in\mathbb Z\setminus\{0\}\),

\[
\#\{1\le n\le X:\ P(x)=s n!\text{ for some }x\in\mathbb Z\}
=O_{P,s}((1+\log X)^3),\qquad X\ge1.
\tag{2}
\]

If \(P\) has only one distinct complex root, the count is in fact bounded.
Otherwise, there exist positive constants \(c,C,N_0\), depending only on
\(P,s\), such that every closed interval \([N,N+H]\), with integer
\(N\ge N_0\) and \(0\le H\le cN/\log(2N)\), contains at most
\(C\log N\) such indices.

**Proof idea:** Compare the p-adic valuation of a nonzero Vandermonde
product with its real size. Weighted Cauchy–Schwarz gives the balanced
degree-\(d\) contribution at every prime. Grouping by one root at one
fixed good prime adds a positive linear-in-\(N\) surplus. Bad primes
cost only a fixed constant per pair after C9.4, and repeated roots use
the reciprocal multiplicities as weights.

#### One distinct root

In this case \(P(X)=c(aX+b)^d\), with nonzero integers \(a,c\) and
integer \(b\), after choosing the primitive linear factor. Rationality
of the root follows from the coefficient of \(X^{d-1}\); Gauss's lemma
then makes \(c\) integral. For every sufficiently large \(n\), Bertrand's
postulate supplies a prime \(q\in(n/2,n]\) not dividing \(cs\).
Taking \(n>\max(4,2|cs|)\) is more than sufficient. Then
\(v_q(s n!)=1\), whereas \(v_q(P(x))=d\,v_q(ax+b)\) is a multiple
of \(d\), a contradiction. No asymptotic packing argument is needed.

#### At least two distinct roots

Use the constants and coloring of C9.4. Write \(m_{\max}<d\) for the
largest root multiplicity, and set

\[
\delta=\frac1{m_{\max}}-\frac1d>0.
\]

Choose once and for all a prime \(p_0\) not dividing
\(s c_d\operatorname{disc}(F)\). Its correction constant is zero.
Choose one integer representative \(x_n\) for every solution index
in \([N,N+H]\), where \(N\ge2\). Distinct indices give distinct
integers, because \(s n!\) is injective there. Partition these integers
by their C9.4 color at \(p_0\); there are at most \(d\) groups.

Consider a group of \(K\ge2\) integers, with root multiplicity \(m\)
at \(p_0\), and let

\[
V=\prod_{i<j}(x_i-x_j)\ne0,\quad
M=\log N!,\quad D=H\log(2N),\quad
w_0=v_{p_0}(N!)\log p_0.
\]

For each prime \(p\le N\), let \(k_\alpha\) be its color counts. Then

\[
S_p:=\sum_\alpha\frac{\binom{k_\alpha}{2}}{m_\alpha}
=\frac12\left(\sum_\alpha\frac{k_\alpha^2}{m_\alpha}
-\sum_\alpha\frac{k_\alpha}{m_\alpha}\right)
\ge\frac12\left(\frac{K^2}{d}-K\right),
\tag{3}
\]

by weighted Cauchy–Schwarz and \(m_\alpha\ge1\). Also
\(0\le S_p\le\binom K2\). Cross-color differences of integers have
nonnegative valuation, so (1) yields

\[
v_p(V)\ge v_p(N!)S_p-C_p S_p
\ge\frac{v_p(N!)}2\left(\frac{K^2}{d}-K\right)
-C_p\binom K2.
\tag{4}
\]

In particular, (3) was multiplied only by the **nonnegative**
\(v_p(N!)\); no reversal of inequality is hidden when
\(v_p(N!)-C_p<0\).

At \(p_0\), the whole group has one color, so
\(S_{p_0}=\binom K2/m\). The improvement over (3) is

\[
\frac12\left[K^2\left(\frac1m-\frac1d\right)
+K\left(1-\frac1m\right)\right]
\ge\delta\binom K2.
\tag{5}
\]

Summing (4), using (5), \(\sum_{p\le N}v_p(N!)\log p=M\),
and the nonnegative valuations at primes above \(N\), gives

\[
\log|V|\ge
\frac12\left(\frac{K^2}{d}-K\right)M
+\binom K2(\delta w_0-C_*).
\tag{6}
\]

There is a constant \(A=A(P,s)\ge0\) such that, whenever \(H\le N\),

\[
\log|x_i-x_j|\le\frac{M+D}{d}+A.
\tag{7}
\]

Indeed, the leading term of the fixed polynomial gives
\(|x|\le C_{P,s}(n!)^{1/d}\) for all the solutions, after enlarging
the constant to cover bounded \(x\), and \(n!\le N!(2N)^H\).
Both signs of \(x\) and a nonmonic leading coefficient are absorbed in
the same fixed constant. Thus (6) and (7) imply

\[
(K-1)\left(\delta w_0-D/d-C_*-A\right)
\le(1-1/d)M.
\tag{8}
\]

This displays the required positive denominator explicitly. Legendre's
formula gives
\(w_0/N\longrightarrow\log p_0/(p_0-1)>0\). Let
\(c_0=\log p_0/[2(p_0-1)]\). For all sufficiently large \(N\),
\(w_0\ge c_0N\). Choose

\[
0<c\le\min(1/2,d\delta c_0/4),
\]

and increase \(N_0\) until \(C_*+A\le\delta c_0N/4\) for
\(N\ge N_0\). If \(H\le cN/\log(2N)\), then
\(D/d\le\delta c_0N/4\), and the parenthesis in (8) is at least
\(\delta c_0N/2\). Since \(M\le N\log N\),

\[
K\le1+\frac{2(1-1/d)}{\delta c_0}\log N.
\]

The same upper bound holds for \(K=0,1\). Summing over the at most
\(d\) groups proves the window bound.

For a dyadic shell \([A,2A-1]\), choose integer spans
\(h=\lfloor cA/\log(4A)\rfloor\) and blocks of \(h+1\) integers,
clipping the last block. There are \(O_{P,s}(\log A)\) blocks. At an
anchor \(N\in[A,2A)\), their span obeys
\(h\le cA/\log(4A)\le cN/\log(2N)\), so each contains
\(O_{P,s}(\log A)\) indices. Hence a shell contains
\(O_{P,s}((\log A)^2)\) indices, and summing shells proves (2).
Finitely many indices below \(N_0\) are absorbed in the constant.

## Stress tests and exact scope

| Potential unsupported shortcut | Correction or counterexample |
| --- | --- |
| A degree-\(d\) polynomial has at most \(d\) roots modulo every prime power | False with repeated roots: \(X^2=0\pmod{p^a}\) has \(p^{\lfloor a/2\rfloor}\) roots. C9.4 instead uses multiplicity-weighted root neighborhoods. |
| Delete every prime dividing a discriminant or resultant | Deleting one fixed prime removes \(v_p(N!)\log p\asymp N\), enough to destroy the surplus. C9.4 retains it with an \(O_{P,s}(1)\) per-pair loss. |
| Use the discriminant of \(P\) when it has repeated roots | It vanishes. Use the squarefree product \(F\) and its nonzero discriminant. |
| Multiply weighted Cauchy–Schwarz by a negative local threshold | Invalid. Equation (4) separates the nonnegative factorial term from the bounded error. |
| The selected root must be rational over \(\mathbb Q_p\) | Unnecessary; valuation and ultrametric comparison hold in a splitting field. |
| Alignment is free for every polynomial | Generally false. Partition into at most \(d\) colors at one fixed prime and sum the group bounds. Brown's symmetry makes its particular alignment free. |
| Every group supplies a positive surplus | False for a single root of multiplicity \(d\); the pure-power case is handled separately by a factorial valuation of one. |
| The leading coefficient must be one | Unnecessary. Its valuations enter \(C_p\), and its real size enters \(A\). |
| Rational coefficients or a fixed denominator in \(s\) require a new argument | Clear a common fixed denominator from the equation to obtain integral \(P,s\); the constants may depend on it. |
| The result is uniform for changing polynomials, growing degree, changing coefficients, or varying \(s\) | Not asserted. All such data are fixed before \(X\) grows. |

The paper of Bui, Pratt and Zaharescu supplies the published benchmark
\(O_{P,s,\varepsilon}(X^{12\sqrt2-16+\varepsilon})\), not this proof.
The determinant comparison is a multiplicity-weighted adaptation of the
larger-sieve mechanism. No novelty, publication, human-review, full Lean
verification, or unconditional-finiteness claim follows from the argument.
