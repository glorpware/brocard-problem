# Independent hostile review: polynomial–factorial counting

## Verdict

**C5.24: PASS for the revised manuscript identified below.** I found no counterexample and no unsupported substantive step in its proof of

\[
\#\{n\in\mathbb Z_{\ge0}:n\le X,\ P(x)=s n!\text{ for some }x\in\mathbb Z\}
\ll_{P,s}(1+\log X)^3\qquad(X\ge1),
\]

for fixed \(P\in\mathbb Z[x]\), \(\deg P\ge2\), and fixed nonzero integer \(s\). The finite-prime grouping really does overcome the entire discarded bad-prime mass. The multiplicity-weighted collision estimate preserves the necessary coefficient \(1/d\).

**C5.25: PASS.** In this manuscript C5.25 is the counterexample to an arbitrary-one-good-prime *argument*, rather than another statement of the counting theorem. Its example \(P(x)=x(x-2)\), \(s=1\), with the prime 2 discarded and grouping only at 3, gives a negative leading denominator coefficient as asserted.

The initial version omitted explicit treatment of empty groups before division, an explicit requirement \(N\ge\max S\), and an exact integer-window cover. I reported those points independently. I subsequently reread the revised passages: all three are now supplied, and the permitted integer window diameters are explicitly quantified. **No substantive required repair remains in the revised argument.** This is a mathematical referee assessment of a written proof, not formal verification, a publication claim, or a determination of priority.

## 1. Scope, independence, and source check

- Repository baseline: `1b9187c444631a7887f18b80a284ffe490832830`; the worktree HEAD matched that commit.
- Target: `brown-packing/branches/C-polynomial-factorial-count-reviewed.md`.
- Final reviewed target SHA-256: `9cb4641e6e82f3145713200660eb6a71ce1821a2a8441d3439b09cfd74928cf2`.
- Final whitespace normalization: exactly one terminal newline was removed after the substantive review. I reread the final manuscript and verified that appending one newline to its bytes reproduces the previously reviewed SHA-256, `3e2535fc7f76a5c51ff54a4e7858851f4689d66a9fd20f605a1397d6fa2d5d5c`. No mathematical text changed; both PASS verdicts apply to the final artifact identified above.
- Review date: 2026-12-10.
- I read the target and its named primary-source comparisons, and reconstructed its local and global inequalities independently. I did not consult other agent reports or a claims-register verdict.
- The worktree `AGENTS.md` was read. No abc, GRH, announced theorem, or other conjectural input is used in this review or needed by the proof.

The author-hosted [Bui–Pratt–Zaharescu arXiv text, Theorem 1.1 and Remark 1.4](https://arxiv.org/html/2204.08423v1) gives the published-comparison scope: fixed integer polynomial of degree at least two, fixed nonzero integer multiplier, and a dyadic count bounded by \(C(P,s)N^{33/34}\), with the refined exponent stated in Remark 1.4. The displayed journal-version bound was also checked in the indexed [published text, page 3](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=3). Those results establish the comparison, not the new estimate.

[Gallagher, *A larger sieve*, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1), was read through its indexed primary-PDF text. It explicitly permits a finite collection of prime-power moduli and requires a positive denominator. Direct PDF opening failed in the retrieval tool. The present audit does not depend on an unchecked extension of that theorem: the determinant calculation below is sufficient on its own. In particular, Gallagher's name cannot replace either the multiplicity calculation or the denominator check.

## 2. Factorization, bad primes, and local lifting

Write

\[
P=c\prod_{j=1}^t f_j^{e_j},\qquad d=\sum_j e_jd_j,
\]

with primitive, pairwise distinct irreducible integer factors. Gauss's lemma gives an integer nonzero content \(c\). In characteristic zero these irreducible factors are separable, their discriminants are nonzero, and distinct factors have nonzero pairwise resultants.

The manuscript's exceptional set is sufficient. Removing prime divisors of \(cs\), the leading coefficients, the discriminants, and the pairwise resultants ensures all of the following at a good prime:

1. Each factor has its intended degree modulo \(p\).
2. Every root of a factor modulo \(p\) is simple as a root of that factor.
3. Distinct factors cannot share a root modulo \(p\).
4. The content and multiplier are \(p\)-adic units.

For linear factors, including prime divisors of the leading coefficient already ensures the nonzero derivative is a unit. The alternative resultant-with-derivative convention is also sufficient. There is no missing nonmonic denominator here.

Fix a nonempty solution group and a good prime \(p\le N\). Each selected value \(x_i\) is a root of \(P\) modulo \(p\), because \(p\mid N!\mid n_i!\). Its label is a pair consisting of an irreducible factor and one of its simple roots modulo \(p\). Exactly one factor is divisible by \(p\) at \(x_i\). Thus, with label multiplicity \(e_a\),

\[
e_a v_p(f_j(x_i))=v_p(P(x_i))=v_p(n_i!)\ge E_p,
\quad E_p=v_p(N!).
\]

The simple-root Hensel induction applies to \(f_j\), not to the repeated polynomial \(P\). It implies that all members of label \(a\) occupy one residue class modulo

\[
p^{\lceil E_p/e_a\rceil}.
\]

Consequently two members of the same label have difference divisible by that power. This is valid even when label multiplicities differ, and the ceiling can safely be weakened to \(E_p/e_a\) in an inequality. No claim that \(P\) has at most \(d\) roots modulo \(p^{E_p}\) is used.

If the label occupancies are \(k_a\), the sum of their available multiplicities satisfies

\[
\sum_a e_a\le\sum_j e_jd_j=d.
\]

For the nonempty case the denominator in weighted Cauchy–Schwarz is positive, giving

\[
\sum_a\frac{k_a^2}{e_a}\ge\frac{K^2}{\sum_a e_a}\ge\frac{K^2}{d},
\qquad
\sum_a\frac{k_a}{e_a}\le K.
\]

Therefore the precise local deduction is

\[
2v_p(\Delta)
\ge E_p\sum_a\frac{k_a(k_a-1)}{e_a}
\ge E_p\left(\frac{K^2}{d}-K\right).
\]

This verifies (4.1). Negative right sides for small \(K\) are harmless lower bounds. An empty solution group is omitted before this calculation; it contributes zero to the count.

## 3. Grouped primes and the exact determinant comparison

If there are at least two distinct complex roots, then \(e_*<d\). This remains true when a single irreducible factor has degree greater than one: each of its distinct complex roots has multiplicity \(e_j\), and \(e_jd_j\le d\). Hence

\[
\delta=\frac1{e_*}-\frac1d>0.
\]

At a selected good prime, a group with one common label satisfies

\[
2v_p(\Delta)\ge\frac{E_p}{e_a}K(K-1)
\ge E_p\left(\frac{K^2}{e_*}-K\right).
\]

To check the last inequality without suppressing the linear term, subtract its right side from the preceding expression. The result, after removing \(E_p\), is

\[
\left(\frac1{e_a}-\frac1{e_*}\right)K^2
+\left(1-\frac1{e_a}\right)K\ge0.
\]

Thus (4.2) is valid for all nonnegative integer \(K\). Partitioning at finitely many fixed primes costs at most \(d^{|S|}\) groups. No independence of labels at different primes, splitting density, equidistribution, or Chebotarev input is assumed.

The revised condition \(N\ge\max(\{2\}\cup S)\) is sufficient for every selected prime to appear in \(F_N\) and to supply a label. Applying (4.1) at unselected good primes and (4.2) at selected primes gives exactly

\[
2\log|\Delta|
\ge K^2A_N-KF_N,
\qquad A_N=\frac{F_N}{d}+\delta L_S.
\]

There is no double counting: selected primes replace the baseline local inequality with a stronger one; their extra contribution is precisely \(\delta K^2L_S\). Discarding bad-prime valuations is legitimate because \(\Delta\) is a nonzero integer.

Distinctness of the \(x_i\) follows from distinct indices \(n_i\ge2\) and strict increase of the factorial there. The polynomial need not be injective. Selecting one witness \(x_i\) per index therefore gives a nonzero integer Vandermonde product.

Polynomial growth gives the stated uniform bound in \(n\). For example, if \(a_d\) is the leading coefficient and \(M=\sum_{j<d}|a_j|\), then for

\[
|x|\ge R:=\max(1,2M/|a_d|)
\]

one has \(|P(x)|\ge |a_d||x|^d/2\). A valid choice is

\[
C=\max\left(1,R,(2|s|/|a_d|)^{1/d}\right).
\]

The small values of \(x\) also satisfy the resulting bound because \(n!\ge1\). Signs of \(x\), \(s\), and the leading coefficient cause no problem after absolute values are taken.

Every pairwise difference has absolute value at most

\[
B_N=2C((N+H)!)^{1/d},
\]

so the upper bound is exactly \(2\log|\Delta|\le K(K-1)b_N\), not \(K^2b_N\). Combining the two inequalities gives

\[
K^2(A_N-b_N)\le K(F_N-b_N).
\]

For \(K\ge1\) and \(D_N=A_N-b_N>0\), division proves (4.5). For \(K=0\), no division is needed. For \(K=1\), the empty Vandermonde product equals 1 and both original determinant inequalities remain valid.

There is also no concealed negative-numerator problem. Since \(L_S\le F_N\) and \(0<\delta\le1-1/d\),

\[
A_N\le F_N,
\qquad F_N-b_N\ge A_N-b_N=D_N>0.
\]

This checks the endpoint cases and the sign conditions required by the exact quotient.

## 4. The finite-prime repair and fixed dependencies

The proof correctly retains the complete scale of the discarded mass:

\[
L-F_N=\sum_{p\in\mathcal B}v_p(N!)\log p
\le NC_{\mathcal B}.
\]

Here a prime exceeding \(N\) has zero valuation, so summing over the fixed set is harmless. Treating this loss as bounded independently of \(N\) would be a fatal error; the manuscript does not do so.

For fixed \(p\), Legendre's digit-sum formula gives an explicit version of the other estimate:

\[
0\le\frac{N\log p}{p-1}-v_p(N!)\log p\le\log N+\log p.
\]

Consequently, writing \(m=|S|\) and \(Q_S=\sum_{p\in S}\log p\),

\[
L_S\ge NC_S-m\log N-Q_S.
\]

The prime sum used to choose \(S\) diverges by the elementary factorial argument printed in the manuscript. Removing finitely many bad primes leaves it divergent. Thus one can fix a finite \(S\), depending only on \(P,s\), such that

\[
\gamma:=\delta C_S-\frac{C_{\mathcal B}+1}{d}>2.
\]

If any selected prime lacks a root, all indices at least that prime are impossible; this is an alternative finite conclusion, not an obstruction to selecting \(S\). Otherwise every actual large solution can be assigned all the required labels.

For each integer \(0\le H\le\lfloor N/\log(2N)\rfloor\), the factorial increment is at most \(N\), because \(N+H\le2N\). The exact lower bound becomes

\[
D_N\ge\gamma N-\delta m\log N-\delta Q_S-\log(2C).
\]

Choose one fixed threshold \(N_0\ge\max(64,\max S)\) large enough that

\[
\delta m\log N+\delta Q_S+\log(2C)\le N
\quad(N\ge N_0).
\]

Such a threshold exists because \(\log N/N\to0\). It follows that \(D_N\ge(\gamma-1)N>N\). This explicitly validates the manuscript's positive-denominator conclusion and shows that the error constants cannot depend on the chosen solutions, the window, or \(X\).

Since \(b_N>0\), the exact quotient now gives

\[
K\le\frac{F_N-b_N}{D_N}\le\frac{F_N}{N}
\le\frac{\log(N!)}{N}\le\log N.
\]

Summing over the fixed number of groups proves (4.7). The implied constant and the threshold may be extremely large, especially for \(e_*=d-1\), but this is compatible with the asserted \(O_{P,s}\) notation. There is no uniform claim for varying \(P\) or \(s\).

## 5. Exact integer covering

I checked the revised construction, including the shortened final block. For a dyadic integer \(A\ge N_0\), set

\[
h=\lfloor A/\log(2A)\rfloor,
\quad q=h+1,
\quad J=\lceil A/q\rceil.
\]

The starting points \(N_j=A+jq\), for \(0\le j<J\), satisfy \(N_j\le2A-1\). Blocks of integer diameter

\[
H_j=\min(h,2A-1-N_j)
\]

are nonnegative, disjoint on integer points, and cover exactly the integers in \([A,2A)\). Consecutive starts are separated by \(h+1\), rather than by \(h\), so there is no repeated endpoint.

The function \(t/\log(2t)\) is increasing for \(t\ge2\), as its derivative has numerator \(\log(2t)-1>0\). Therefore

\[
H_j\le h\le\frac{N_j}{\log(2N_j)}.
\]

Because \(H_j\) is an integer, it is also at most the floor of the last expression, which is the exact hypothesis of revised (4.7). Further,

\[
J<\log(2A)+1,
\qquad\log N_j\le\log(2A).
\]

Each dyadic shell thus contains \(O_{P,s}((\log A)^2)\) indices. The finite initial part contributes \(O_{P,s}(1)\). Summing the squared dyadic logarithms, and allowing the last shell to extend beyond \(X\), yields \(O_{P,s}((1+\log X)^3)\). The revised cover has no endpoint or floor gap.

## 6. One distinct complex root and fixed denominators

If all complex roots coincide, the root is rational by the coefficient identity

\[
r=-a_{d-1}/(da_d).
\]

Write \(r=u/v\), with fixed integers \(u,v\) and \(v>0\). One can use the explicit integral equation

\[
a_d(vx-u)^d=v^d s n!.
\]

This verifies the manuscript's denominator-clearing assertion without requiring monicity. For sufficiently large \(n\), Bertrand's postulate supplies a prime \(p\in(n/2,n]\) larger than every prime divisor of \(a_dv^ds\). Then \(v_p(n!)=1\), while the left-hand valuation is a multiple of \(d\). The left side is nonzero because \(s n!\ne0\). The resulting contradiction is valid for every \(d\ge2\).

The broader perfect-power observation is correct after clearing a fixed denominator. Likewise, if every multiplicity is at least two, a prime in \((n/2,n]\) outside the finite bad set would force \(1=e_jv_p(f_j(x))\), which is impossible.

For the optional rational-coefficient extension, multiplication by one fixed common denominator replaces \(P\) by an integer polynomial and \(s\) by a fixed integer multiple of \(s\). All additional bad primes and growth constants remain fixed. No denominator depending on \(n\), \(N\), or \(X\) is introduced.

## 7. Direct check of C5.25

Take \(P=x(x-2)\) and \(s=1\). The only needed bad prime is 2, arising from the pairwise resultant. Here \(d=2\), \(e_*=1\), and \(\delta=1/2\). Grouping only at 3 gives, already for zero window diameter,

\[
D_N=\frac12v_3(N!)\log3
-\frac12v_2(N!)\log2-\log(2C).
\]

Its leading term is

\[
N\left(\frac{\log3}{4}-\frac{\log2}{2}\right)
=\frac N4\log\frac34<0,
\]

with error \(O(\log N)\). A positive window diameter can only reduce this denominator. Thus this particular discarded-bad-prime estimate fails even before accommodating window growth. The calculation is a valid counterexample to the proposed arbitrary-one-prime shortcut; it does not contradict the counting theorem or rule out a one-prime argument that retains bad-prime information.

## 8. Required revisions and limits of this verdict

The initially required technical revisions have been incorporated and reread:

| Point | Revised treatment | Verdict |
| --- | --- | --- |
| Selected primes possibly exceeding \(N\) | Explicit \(N\ge\max(\{2\}\cup S)\), included in the final threshold | Resolved |
| Division by \(K\) for empty groups | Empty groups handled separately; division restricted to \(K\ge1\); \(K=1\) convention stated | Resolved |
| Floors, final partial block, and allowed window lengths | Integer \(H\) quantified, exact disjoint blocks displayed, monotonicity and block count supplied | Resolved |

No further mathematical revision is required for the claimed fixed-\(P,s\) asymptotic. For a self-contained final theorem statement, explicitly writing \(n\in\mathbb Z_{\ge0}\) (or \(n\ge1\)) and \(X\ge1\) would remove a routine domain convention. The explicit positive-numerator observation and threshold bound in this report could also be added for readability; they are deductions from existing hypotheses, not additional assumptions.

This review does not establish uniform constants in varying polynomials or multipliers, finiteness in the remaining cases, an upper bound for the largest solution, novelty relative to the entire literature, or a proof checked by a formal system. The verdict concerns the displayed unconditional counting proof and C5.25's specific obstruction calculation.
