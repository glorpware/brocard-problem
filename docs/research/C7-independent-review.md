# Independent adversarial review of C7.1–C7.2

## Verdict and reviewed scope

**C7.1: PASS. C7.2: PASS for the stated fixed-polynomial, fixed-multiplier, integer-variable problem.** I found no mathematical obstruction in the argument. The fixed bad-prime losses, root multiplicities, strict Hensel threshold, exact displacement, and the sign of the additional linear term all check out. The short-window estimate and the dyadic covering establish

\[
\#\{1\le n\le X:\exists x\in\mathbb Z,
 P(x)=s n!\}\ll_{P,s}(1+\log X)^3
\]

for each fixed \(P\in\mathbb Z[x]\) of degree \(d\ge2\) and fixed \(s\in\mathbb Z\setminus\{0\}\). No abc assumption, GRH, or prime-distribution theorem beyond Bertrand's postulate in the exceptional case is used.

This verdict concerns the mathematical deductions in the supplied manuscript. It is not a certification of priority, of a complete literature search, or of claims in other repository documents.

### Review isolation and identification

- Manuscript: `branches/C-polynomial-factorial-count-r2.md`.
- Repository HEAD independently checked: `1b9187c444631a7887f18b80a284ffe490832830`.
- The manuscript was an untracked candidate file in that checkout; the reviewed contents are identified by the digest below, rather than asserted to belong to the baseline commit.
- Manuscript SHA-256: `51b670e79139443c2a6ba3399167272f855c6671acf1ef07256f76da5e8df6cb`.
- Read inputs: this manuscript and the primary sources identified below. No other workers' reports, verdicts, or repository handoff conclusions were read.
- Review date: 2026-12-10.

Two small presentation clarifications would improve the statement without changing either verdict: explicitly include \(N_0\ge\max(2,p_0)\), and either declare the window length \(H\) integral or use \(\lfloor H\rfloor\) wherever a factorial appears. The table's restriction on rational \(x\) is unnecessarily conservative; a fixed denominator reduction extends the result to rational \(x\), as explained below.

## 1. C7.1: full reconstruction of the local argument

### 1.1 The integer Bézout constant exists

Use the factorization

\[
P=c\prod_{j=1}^{t}f_j^{m_j},\qquad
d=\sum_jm_j\deg f_j,
\]

where the primitive irreducible factors are pairwise nonassociate. Here and below, “distinct irreducible factors” has its standard factorization meaning, which excludes associates such as \(f\) and \(-f\).

For \(i\ne j\), coprimality over \(\mathbb Q[x]\) supplies a rational-coefficient Bézout identity. Clearing its coefficient denominators gives a nonzero integer in the ideal \((f_i,f_j)\subset\mathbb Z[x]\). Characteristic zero makes each irreducible \(f_j\) separable, so the same argument gives a nonzero integer in \((f_j,f_j')\). A common nonzero integer multiple of these finitely many constants, \(c\), and the leading coefficients is a valid \(D\). A multiple of an integer already in one of these ideals remains in that ideal.

Thus neither an integral Bézout identity with right side 1 nor monicity has been silently assumed. The construction also works for linear factors: their derivative is a nonzero constant.

### 1.2 Evaluation gives exactly the needed valuation controls

Fix \(p\), let

\[
a=v_p(c),\quad b=v_p(D),\quad
t_j=v_p(f_j(x)),\quad E=v_p(P(x)),
\]

and assume \(x\in\mathbb Z\) and \(P(x)\ne0\). All \(t_j\) and \(E\) are finite nonnegative integers. Since the Bézout coefficients evaluate to integers, evaluation proves

\[
\min(t_i,t_j)\le b,\qquad
\min\{t_j,v_p(f_j'(x))\}\le b.
\]

If all \(t_j\le2b\), then

\[
E=a+\sum_jm_jt_j
\le a+2b\sum_jm_j\le a+2db.
\]

Consequently the manuscript's strict hypothesis \(E>a+2db\) gives an index \(j\) with \(t_j>2b\). It is unique, because otherwise the first minimum bound fails. For every \(i\ne j\), \(t_i\le b\). Also

\[
r:=v_p(f_j'(x))\le b,
\]

so the derivative is nonzero and \(t_j>2r\). The argument does not use the derivative of \(P\), which would be inappropriate at its multiple roots. In particular, there is no missing exclusion of primes dividing a multiplicity \(m_j\).

The selected factor satisfies

\[
t_j
=\frac{E-a-\sum_{i\ne j}m_it_i}{m_j}
\ge\frac{E-a-db}{m_j}.
\]

### 1.3 Hensel's hypothesis and exact displacement agree with the source

Keith Conrad's *Hensel's Lemma*, Theorem 4.1, printed p. 6, assumes
\(|f(x)|_p<|f'(x)|_p^2\). Its conclusion includes a root in \(\mathbb Z_p\) and the exact equality
\(|x-\alpha|_p=|f(x)/f'(x)|_p\). This is precisely the strict inequality \(t_j>2r\) and exact valuation formula

\[
v_p(x-\alpha)=t_j-r
\]

used in the manuscript. The source was checked directly; its full statement also gives uniqueness in the stated neighborhood, rather than a claim about all roots modulo every prime power. [Primary source: Conrad, Theorem 4.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf).

It follows that

\[
\begin{aligned}
v_p(x-\alpha)
&\ge\frac E{m_j}-\frac{a+db}{m_j}-b\\
&\ge\frac E{m_j}-\bigl(a+(d+1)b\bigr).
\end{aligned}
\]

The second inequality is valid because \(m_j\ge1\) and \(a,b\ge0\). Thus the proposed

\[
L_p=a+(d+1)b
\]

is a valid, conservative loss. There is no reversed inequality or invalid integer rounding.

### 1.4 Labels and their multiplicities are legitimate

Distinct factors cannot share a root over \(\mathbb Q_p\): their Bézout identity would give \(D=0\) after evaluation at that root. Each factor is separable over \(\mathbb Q_p\), so any root of \(f_j\) in \(\mathbb Z_p\) has multiplicity exactly \(m_j\) as a root of \(P\). There are at most \(\deg f_j\) such roots. Hence the labels obey

\[
\sum_{\alpha}m_\alpha\le
\sum_jm_j\deg f_j=d.
\]

The labels are actual integral \(p\)-adic roots. They are not all residue classes solving \(P(z)\equiv0\pmod{p^e}\), whose number can grow with \(e\). Nonintegral roots of a nonmonic polynomial need not be included, and do not affect the bound.

For points assigned the same root, the ultrametric inequality gives

\[
v_p(x-y)\ge
\frac{\min\{v_p(P(x)),v_p(P(y))\}}{m_\alpha}-L_p.
\]

No consistency of labels between different primes is required. For each prime the assignments are made separately, and only the valuations of the same integer Vandermonde product are subsequently summed.

### 1.5 Bad primes really have only fixed total loss

If \(p\nmid D\), then \(a=b=L_p=0\), because \(D\) is a multiple of \(c\). The threshold is simply \(E>0\). At these primes the selected factor has unit derivative and its residue-class root lifts uniquely.

At each of the finitely many primes dividing \(D\), choose a common sufficiently large \(N_0\) such that

\[
v_p(N!)>v_p(c)+2d\,v_p(D)
\quad(N\ge N_0).
\]

This is possible simultaneously because \(v_p(N!)\to\infty\) for every fixed prime. For a solution with \(n\ge N\),

\[
v_p(P(x))=v_p(s)+v_p(n!)\ge v_p(N!),
\]

using exactly the hypothesis \(s\in\mathbb Z\setminus\{0\}\). Thus the bad-prime threshold is valid uniformly throughout every subsequent window. If one of these primes has no integral \(p\)-adic root, the argument simply shows that there are no such large solutions.

Finally,

\[
\sum_pL_p\log p
=\log|c|+(d+1)\log|D|=C_P<\infty.
\]

The loss is fixed per pair; it does not contain \(v_p(N!)\). The proof does not discard the order-\(N\) factorial mass at the bad primes. This resolves the critical bad-prime objection.

## 2. C7.2: full reconstruction of the counting step

### 2.1 One fixed good prime can be chosen without a splitting theorem

Choose any prime \(p_0\nmid D\). This requires only the existence of a prime outside a finite set. If \(P\) has no root modulo \(p_0\), then \(P(x)=s n!\) is impossible for \(n\ge p_0\). This branch already has finitely many indices.

Otherwise, for \(N\ge p_0\), every solution has a label at \(p_0\), with at most \(d\) possible labels. If \(P\) has at least two distinct complex roots, every root of every factor has multiplicity \(m_0\le d-1\). This multiplicity statement is unchanged upon passing to \(\mathbb Q_{p_0}\). Therefore the forthcoming gain is strictly positive in every nonempty group.

There is no implicit demand that a chosen irreducible factor split completely, no need to select primes in a specified Frobenius class, and no use of Chebotarev or GRH.

### 2.2 Distinctness and the lower bound at a general prime

For one root group, choose one integer \(x_i\) for each distinct index \(n_i\in[N,N+H]\). Since \(s\ne0\) and the factorial values are distinct for these positive indices, the \(x_i\) are distinct. Hence

\[
V=\prod_{i<j}|x_i-x_j|
\]

is a positive integer. All integer differences have nonnegative valuation at every prime, including pairs with different labels.

Write \(K\) for the group size, \(e_p=v_p(N!)\), and \(k_\alpha\) for the group occupancies of the labels at \(p\). Summing C7.1 over equal-label pairs gives

\[
v_p(V)\ge
\frac{e_p}{2}\sum_\alpha
\frac{k_\alpha^2-k_\alpha}{m_\alpha}
-\frac{L_p}{2}\sum_\alpha(k_\alpha^2-k_\alpha).
\]

Now weighted Cauchy–Schwarz yields

\[
K^2\le
\left(\sum_\alpha\frac{k_\alpha^2}{m_\alpha}\right)
\left(\sum_\alpha m_\alpha\right)
\le d\sum_\alpha\frac{k_\alpha^2}{m_\alpha}.
\]

Moreover \(\sum k_\alpha/m_\alpha\le K\), and
\(\sum(k_\alpha^2-k_\alpha)\le K^2\). These prove the stated bound

\[
v_p(V)\ge\frac{e_p}{2}(K^2/d-K)
-\frac{L_p}{2}K^2.
\]

If this right side is negative for a small group, it is still a valid lower bound. The proof never substitutes an unsigned expression for a quantity whose sign matters.

### 2.3 The improved prime has the stated positive linear correction

At \(p_0\), all points have one label, and \(L_{p_0}=0\), giving

\[
v_{p_0}(V)\ge\frac{e_{p_0}}{2m_0}(K^2-K).
\]

Subtracting the generic lower-bound expression gives **exactly**

\[
\frac{e_{p_0}}2
\left[
\left(\frac1{m_0}-\frac1d\right)K^2
+\left(1-\frac1{m_0}\right)K
\right].
\]

Both terms are nonnegative, and the quadratic coefficient is strictly positive. In particular, the linear correction has a plus sign. Discarding it weakens a lower bound and is legitimate. This point is decisive: using the opposite sign or losing an uncontrolled linear term would change the comparison.

Since

\[
\sum_{p\le N}e_p\log p=\log N!=M,
\qquad
\sum_{p\le N}L_p\log p\le C_P,
\]

and valuations at primes greater than \(N\) are nonnegative, one obtains

\[
2\log V\ge
(M/d+g_N-C_P)K^2-MK,
\]

where

\[
g_N=\left(\frac1{m_0}-\frac1d\right)e_{p_0}\log p_0.
\]

The fixed-prime improvement is added only after replacing its generic contribution; there is no double counting.

### 2.4 The upper bound has the correct exponent and constants

For a fixed polynomial with nonzero leading coefficient \(a_d\), there is \(T\) such that
\(|P(x)|\ge |a_d||x|^d/2\) whenever \(|x|\ge T\). The finitely bounded range \(|x|<T\) can be absorbed into a fixed constant. Consequently each solution satisfies

\[
|x_i|\le C_{P,s}\bigl((N+H)!\bigr)^{1/d}.
\]

This estimate applies equally to negative integer \(x_i\), negative \(s\), and nonmonic \(P\). Enlarge \(C_{P,s}\) to make \(A=\log(2C_{P,s})\ge0\). With

\[
R=\log((N+H)!/N!),
\]

each pair has logarithmic distance at most \((M+R)/d+A\). Therefore

\[
2\log V\le
K(K-1)((M+R)/d+A)
\le K^2((M+R)/d+A).
\]

Combining the bounds gives

\[
(g_N-C_P-R/d-A)K^2\le MK.
\]

For \(K>0\) and positive denominator, division yields exactly manuscript equation (12).

For \(K=0\), no division is needed. For \(K=1\), \(V=1\); all preceding inequalities remain valid, and division by \(K\) is harmless. The case \(H=0\), and singleton final blocks in the covering, therefore cause no exception.

### 2.5 The short-window constants can be chosen uniformly

For fixed \(p_0\), Legendre's formula gives

\[
e_{p_0}=\frac{N-s_{p_0}(N)}{p_0-1}
=\frac{N}{p_0-1}+O_{p_0}(\log N).
\]

Since \(1\le m_0\le d-1\),

\[
\frac1{m_0}-\frac1d\ge\frac1{d(d-1)}.
\]

Thus, with the manuscript's

\[
\gamma_*=
\frac{\log p_0}{(p_0-1)d(d-1)},
\]

we have \(g_N\ge\gamma_*N/2\) for every sufficiently large \(N\), uniformly in all groups. There are finitely many labels, and the displayed lower bound already gives uniformity without taking a separate minimum over them.

For

\[
c=\min(1,d\gamma_*/8),\qquad
0\le H\le cN/\log(2N),
\]

we have \(H\le N\) when \(N\) is large. Consequently
\(R\le H\log(2N)\le cN\), and \(R/d\le\gamma_*N/8\). Enlarge \(N_0\) again so that \(C_P+A\le\gamma_*N/8\). Then

\[
g_N-C_P-R/d-A\ge\gamma_*N/4.
\]

Since \(M\le N\log N\), each group has size at most
\(4\gamma_*^{-1}\log N\); summing over at most \(d\) groups gives the local bound stated in the manuscript. Every threshold depends only on the fixed equation.

### 2.6 The dyadic covering really is uniform

For an integer dyadic base \(B=2^j\ge N_0\), set

\[
h=\left\lfloor\frac{cB}{\log(2B)}\right\rfloor.
\]

Partition the integers in \([B,2B)\) into consecutive, disjoint blocks containing \(h+1\) integers, except possibly the final shorter block. A full block has span \(h\), not \(h+1\). Its base \(N\ge B\) satisfies

\[
h\le\frac{cB}{\log(2B)}
\le\frac{cN}{\log(2N)},
\]

because \(x/\log(2x)\) is increasing for \(x\ge2\). Thus the local estimate applies at each block's actual base. The final block has smaller span and also qualifies.

The number of blocks is

\[
\left\lceil\frac{B}{h+1}\right\rceil
\le\frac{\log(2B)}c+1.
\]

Each block contains \(O_{P,s}(\log B)\) solution indices, because its base is less than \(2B\). The range therefore contributes \(O_{P,s}((\log B)^2)\). Summing these contributions through \(j\le\log_2X\) gives \(O_{P,s}((1+\log X)^3)\). Indices before the first admissible dyadic base form a fixed finite set.

For real window length \(H\), replace it by \(\lfloor H\rfloor\): since \(N\) and all indices are integers, the set being counted is unchanged. This is the minor notational clarification needed for the displayed factorials.

## 3. The one-root exception is handled correctly

If \(P\) has only one distinct complex root, the primitive factorization has a single linear factor and

\[
P(x)=c(ax+b)^d,
\quad c,a\in\mathbb Z\setminus\{0\},\quad b\in\mathbb Z.
\]

An irreducible factor of degree at least two would have distinct conjugate roots in characteristic zero, so it cannot occur. The scalar \(c\) is integral by the primitive factorization; no rational scalar has been hidden here.

For sufficiently large \(n\), Bertrand's postulate provides a prime \(n/2<p\le n\), and this interval lies above every prime divisor of \(cs\). Thus

\[
v_p(s n!)=1,
\qquad
v_p(c(ax+b)^d)=d\,v_p(ax+b)\in d\mathbb Z_{\ge0},
\]

which is impossible for \(d\ge2\). It is unnecessary to exclude primes dividing \(a\): the right-hand valuation is a multiple of \(d\) regardless. Negative coefficients or a negative multiplier do not change this valuation contradiction.

This case has no sufficiently large solutions, so it satisfies the local and global counting statements. Applying the fixed-prime gain with \(m_0=d\) would be invalid, but the manuscript explicitly avoids doing so.

## 4. Denominators and exact scope

### Fixed rational coefficients or multiplier

The manuscript's denominator-clearing statement is correct. If \(P\in\mathbb Q[x]\) and \(s\in\mathbb Q\setminus\{0\}\) are fixed, multiply by a fixed common denominator \(q\) so that \(qP\in\mathbb Z[x]\) and \(qs\in\mathbb Z\setminus\{0\}\). The degree and integer solution indices are unchanged. Any newly introduced bad primes are fixed, so the same theorem applies.

### Rational variables

The theorem is stated for integer \(x\), and its proof does use integrality of differences. However, the scope table's suggestion that unrestricted rational denominators are a substantive obstruction is too conservative for this fixed equation.

Indeed, let \(a_d\) be the nonzero integer leading coefficient of \(P\), and write a rational solution as \(x=u/v\) in lowest terms, with \(v>0\). Multiplying \(P(u/v)=s n!\) by \(v^d\) and reducing modulo \(v\) gives \(v\mid a_d\). Thus the denominators of actual solutions are automatically bounded by a fixed coefficient. Set \(y=a_dx\in\mathbb Z\) and

\[
Q(y)=a_d^{d-1}P(y/a_d)\in\mathbb Z[y].
\]

Its leading coefficient is 1, and the equation becomes

\[
Q(y)=a_d^{d-1}s\,n!,
\]

which falls under C7.2. This extends the count to rational \(x\), and, after the preceding denominator clearing, to fixed rational \(P,s\) as well. This observation is an optional strengthening; the unnecessarily narrow scope statement does not invalidate either submitted claim.

### Limits of the established conclusion

The proof does not give coefficient-uniform constants for varying \(P\) or \(s\). In particular, the bad-prime constants, the selected prime, the height constant, and the starting threshold depend on the fixed equation. The polylogarithmic bound also does not imply finiteness of the full index set. The review does not infer either stronger conclusion.

## 5. Published comparison and source checks

The published comparison has the same basic fixed-input domain. Bui, Pratt, and Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, **Advances in Mathematics 422 (2023), 109021**, DOI [10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021), Theorem 1.1, bounds the number of eligible indices in \([N,2N)\) by \(C(P,s)N^{33/34}\). Remark 1.4 records the improved exponent \(12\sqrt2-16+\varepsilon\) available from their method for fixed small \(\varepsilon>0\). The integer variable is not restricted to nonnegative values in that theorem.

The theorem and remark were checked in the primary Oxford repository's indexed version-of-record pages and directly against arXiv:2204.08423v1, printed p. 2. The journal page numbering places the theorem across printed pp. 2–3 and the remark on p. 3. Primary links:

- [Oxford repository publication record](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68).
- [Oxford version-of-record PDF, p. 2](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=2).
- [Oxford version-of-record PDF, p. 3](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=3).
- [Authors' arXiv preprint](https://arxiv.org/pdf/2204.08423).

The polylogarithmic conclusion of C7.2 is quantitatively stronger than this particular published bound. That comparison does not itself establish novelty and was not used to validate the proof. The proof was checked by reconstructing its local and global inequalities independently.

## 6. Actionable disposition

| Item | Disposition | Reason |
| --- | --- | --- |
| C7.1 local root-label lemma | Pass | Integer Bézout constants, strict Hensel hypothesis, displacement, multiplicities, and finite losses all justify the claim. |
| C7.2 for fixed integral \(P,s\), integer \(x\) | Pass | Positive fixed-prime gain exceeds window growth and fixed losses; covering gives the cubic logarithm. |
| Empty and singleton groups | Pass | Empty groups are not divided by; the empty Vandermonde product is 1 for singleton groups. |
| Nonmonic polynomials and either sign of \(x\) | Pass | Local constants and absolute-value height bounds cover them. |
| Pure linear powers | Pass | The separate Bertrand valuation contradiction is valid. |
| Fixed rational \(P,s\) | Pass as corollary | Clear fixed denominators first. |
| Real-valued \(H\) in the local statement | Clarify notation | Replace by its floor before forming factorials. No change to the count. |
| Threshold \(N_0\) | Clarify explicitly | Include \(N_0\ge\max(2,p_0)\) along with the stated large-\(N\) conditions. |
| Rational \(x\) scope table | Optional correction | Actual rational solution denominators divide the fixed leading coefficient; a change of variable gives the same bound. |
| Finiteness, uniformity in varying coefficients, or priority | Not established by this review | These are separate claims beyond C7.1–C7.2. |

There is no blocking mathematical repair to request for either C7.1 or C7.2 on its stated domain.

## 7. Final-text confirmation

On 2026-12-10, I reread the revised manuscript through the end of C7.2 and independently computed the SHA-256 of the complete file as:

`f16ebe43a7387b41f3c2b8a005062e3519b213272621392315c1ae5478d3cc78`

This matches the final digest supplied for confirmation. Relative to the initially reviewed text, C7.2 now explicitly requires integer window length `H` and explicitly includes `N_0>=max(2,p_0)`. Both nonblocking presentation clarifications identified above are therefore resolved. The introductory change to “independently AI-reviewed written conclusion” does not alter the mathematical statement. The equations and proof deductions of C7.1–C7.2 remain unchanged.

**The PASS verdict for C7.1 and C7.2 is confirmed for this final file hash, with the same fixed-input scope stated in the opening verdict of this report.** The newly added C7.3 section is outside this final-text confirmation and is not assigned a verdict here; the denominator observation in the original report is not a substitute for a separate review of that new section's exact wording.
