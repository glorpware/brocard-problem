# Primary-source audit: a uniform local bound for prime-supported integers

Date: 2026-12-10. Research branch: `research/side-moving-prime-smooth-support`.
Author: independent source-specialization subagent `scope_smooth`.
Status: corrected written deduction passed two independent AI hostile reviews; see [review mapping](T6-registration-and-review-map.md). No Lean verification claimed.

**Correction record.** Root identified a transcription error in the first draft: the
factor in source equation (1.10) is `(a^(2) e p^kappa)^k`, with Euler’s
number `e`, rather than the ramification index `e_p`. Enlarged visual inspection
of printed page 320 confirmed the correction. The original draft’s constant
`2^(9k+18)(k+1)^5` was not justified by its derivation and is withdrawn.
The corrected derivation below retains the extra `e^k` and uses
`2^(10k+18)(k+1)^5`. The source maximum and all quantifiers are unchanged.

## 1. Source actually inspected

Kunrui Yu, *p-adic logarithmic forms and a problem of Erdős*,
Acta Mathematica **211** (2013), 315–382,
DOI [10.1007/s11511-013-0106-x](https://doi.org/10.1007/s11511-013-0106-x).

The complete journal PDF was downloaded by an ordinary unauthenticated HTTPS
request from the Tsinghua mathematical-paper archive:

<https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf>

Local source: `/workspace/scratch/ec00d901d7a5/yu2013.pdf`, 1,085,080 bytes,
SHA-256 `b61c0c55abe88b0717f7dccd2ff791f68480aa85e73fa856718c16e68b9ec2df`.
The text of printed pages 318–324 was inspected. Printed pages 320, 323 and
324 were also rendered and visually inspected to resolve formula layout.
The specific input is **Theorem 2, equation (1.27), printed page 323**,
using (1.5), (1.6), (1.10), (1.16), (1.19), (1.21), (1.23), (1.26),
and the numerical constants (1.29)–(1.30). No proof or claimed result from
the 2026 announcement enters this application.

Yu (2007), *P-adic logarithmic forms and group varieties III*,
Forum Mathematicum **19** (2), 187–280, DOI
<https://doi.org/10.1515/FORUM.2007.009>, was identified but its original PDF
was not obtained. The publisher HTML and bibliographic record were read;
the PDF endpoint returned a challenge/empty response. The old draft's
quotation from Bugeaud's notes is therefore **not** being promoted as an
independently inspected original statement. The 2013 theorem replaces that
input, with its own constants and its explicit maximum retained.

An alternative primary source, Yu (1999), *p-adic logarithmic forms and
group varieties II*, Acta Arithmetica **89**, 337–378, was obtained from
the official publisher's public CC-BY download:
<https://www.impan.pl/shop/en/publication/transaction/download/product/110761>.
Its first three printed pages were inspected. Local file `yu1999.pdf`,
400,952 bytes, SHA-256
`5caa9d90742661045332e15ac4b38f03eeff82c41b341f6b01ea5f90648c068d`.
Its Kummer condition is unnecessary in the argument below, so no Kummer
specialization is a dependency of the proposed result.

## 2. Proposed local theorem

Let

\[
Y=\prod_{j=1}^k q_j^{r_j}>1,
\]

where the \(q_j\) are distinct rational primes and the \(r_j\) are positive
integers. Let \(p\nmid Y\) be any rational prime, let \(h=\log Y\), and put

\[
\mathcal C_k=2^{10k+18}(k+1)^5,\qquad
\mathcal M=\max\{\log(8h),\log p\}.
\]

For **each** sign,

\[
\boxed{
v_p(Y\pm1)
<\mathcal C_k\,\frac{p}{(\log p)^2}
\left(\prod_{j=1}^k\log q_j\right)\mathcal M .
}
\tag{L}
\]

The bound is uniform in \(p,k,q_j,r_j\). In particular,
\(\log\mathcal C_k=(10k+18)\log2+5\log(k+1)=O(k)\), with an absolute
implied constant. The maximum in \(\mathcal M\) is an essential retained
source condition. This audit does not justify deleting it.

## 3. Checking the field, rank, units and height parameters

Apply Yu's Theorem 2 to \(\Xi=Y^2\), using \(\alpha_j=q_j\) and
\(b_j=2r_j\). Distinct rational primes are multiplicatively independent
over any extension field, so the rank is exactly \(k\). Consequently the
minimizing set in (1.21) is the whole set, and

\[
\Omega=\prod_{j=1}^k h_0(q_j)=\prod_{j=1}^k\log q_j.
\]

The supplementary height factors in (1.25) occur only on the empty
complement and contribute 1. No lower cutoff on \(\log q_j\) is silently
assumed. All bases are local units, because \(p\nmid Y\), and
\(\Xi\ne1\), because \(Y>1\).

For odd \(p\), choose \(K=\mathbb Q\). For \(p=2\), choose
\(K=\mathbb Q(\zeta_3)\), as required by (1.5). The polynomial
\(x^2+x+1\) is irreducible modulo 2, so the place above 2 is unramified
of residue degree 2. All required source parameters are:

| Local prime | Field | \(d\) | \(e_{\mathfrak p}\) | \(f_{\mathfrak p}\) | source \(q^u\) | \(p^\kappa\) | \(a^{(2)}\) | \(c^{(2)}\) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | \(\mathbb Q(\zeta_3)\) | 2 | 1 | 2 | 3 | 4 | 13 | 406 |
| 3 | \(\mathbb Q\) | 1 | 1 | 1 | 2 | 3 | 7 | 648 |
| \(p\ge5\) | \(\mathbb Q\) | 1 | 1 | 1 | 2 | 1 | 7 | \(557(p-1)/(p-2)\) |

The exponent \(\kappa\) is determined by source (1.2):
\(p^{\kappa-1}(p-1)\le2e_{\mathfrak p}<p^\kappa(p-1)\).
In every case \(e_{\mathfrak p}=1\), so Yu's ideal valuation of a rational
integer is its ordinary \(p\)-valuation. Also \(\log^*d=1\), and the
group index \(\delta\) in (1.6) is at least 1. This uses only that the
specified group is a subgroup of the finite residue multiplicative group;
one need not compute the index or assume the extra Kummer condition (1.7).

Since \(h\ge\log2>2/3\) and \(r_j\le h/\log2\), the real number
\(B=8h\) satisfies (1.23): it exceeds 3 and every \(2r_j\).
Finally, \(v_p(Y\pm1)\le v_p(Y^2-1)\).

## 4. Explicit simplification of the source constant

Write \(t=f_{\mathfrak p}\log p\) and

\[
F_k=\frac{(k+1)^{k+1}}{(k-1)!},\qquad
D_k=1+\frac{4+\log(2(k+1))}{\log2}.
\]

Combining source (1.10) with (1.26), and retaining all maxima, gives the
upper bound

\[
\begin{aligned}
v_p(Y^2-1)
<&\;(k+1)\frac{c^{(2)}}{p^\kappa}
 (a^{(2)}e p^\kappa)^k F_k
 \frac{d^{k+2}\log^*d}{q^u t^3}\,\Omega\\
&\quad\times
 \max\left\{\frac{p^{f_{\mathfrak p}}}{\delta},
             \frac{e^k}{k^k}t^{k+1}\right\}
 \max\{4+\log((k+1)d),e_{\mathfrak p},t\}
 \max\{\log B,t\}.
\end{aligned}
\tag{1}
\]

In the factor `(a^(2) e p^kappa)^k` the unsubscripted `e` is Euler’s
number. The ramification index is written `e_{mathfrak p}` elsewhere and
equals 1 in our fields; these are different quantities.

The rank-one improvement factor \(1/4000\) in the theorem is simply
discarded, so the same bound is valid at \(k=1\).

The following elementary estimates hold uniformly for every \(k\ge1\):

1. Maximizing \(t^{k+1}e^{-t}\) at \(t=k+1\) gives
   \[
   \frac{e^k}{k^k}t^{k+1}\le(k+1)e^t.
   \]
   Since \(e^t=p^{f_{\mathfrak p}}\) and \(\delta\ge1\), the first
   maximum in (1) is at most \((k+1)p^{f_{\mathfrak p}}\).
2. The parameter table gives
   \[
   c^{(2)}/p^\kappa\le743,\quad
   a^{(2)}e p^\kappa\le52e,\quad
   d^{k+2}/q^u\le2^{k+1}.
   \]
3. As \(t\ge\log2\), the second maximum is at most \(tD_k\).
4. \(p^{f_{\mathfrak p}}\le2p\),
   \(\max\{\log B,t\}\le2\mathcal M\), and \(t\ge\log p\).

It follows that the right-hand side of (1) is at most

\[
5944\,(104e)^k(k+1)^2F_kD_k
\frac p{(\log p)^2}\Omega\mathcal M.
\tag{2}
\]

For \(k\ge2\), use
\((k-1)!\ge((k-1)/e)^{k-1}\) and
\((1+2/(k-1))^{k-1}\le e^2\) to obtain
\(F_k\le e^{k+1}(k+1)^2\). The same inequality at \(k=1\)
is immediate from \(F_1=4\). Further, writing
\(z=\log(2(k+1))\ge\log4>4/3\), the inequality \(\log2>2/3\)
gives

\[
D_k<7+\tfrac32z\le7z\le7(k+1).
\]

Using \(e<3\), the coefficient in (2) is therefore strictly below

\[
124824\,936^k(k+1)^5
<2^{10k+18}(k+1)^5=\mathcal C_k.
\]

This proves (L), with an ample explicit margin. No asymptotic simplification
has been used in the local theorem itself.

## 5. Consequences available to the main proof

If all the bases are at most \(n\), let \(L=\log n\). Then (L) immediately
gives

\[
v_p(Y\pm1)
<\mathcal C_k\frac p{(\log p)^2}L^k
\max\{\log(8h),\log p\}.
\]

If \(X=Y\pm1>0\) is also \(n\)-smooth, summing over its complete prime
support yields

\[
\log X<\mathcal C_k L^k\max\{\log(8h),L\}
\sum_{p\le n}\frac p{\log p}.
\tag{3}
\]

There is no restriction on the number of prime divisors of \(X\).
The exact prime sum can be kept, or bounded elementarily by
\(2n^2\) for \(n\ge2\). Thus root can eliminate \(h\) and retain
\(\log h=O(\log n+k\log\log n+k)\) in the relevant rank range.

For a prescribed moving prime \(p\le n^\alpha\), \(\alpha<1/2\),
the remaining local factor is \(p\), while the factorial lower depth is
of order \(n/p\). This is the source of \(2\log p\) in the eventual
support inequality. The coefficient \(1-2\alpha\) remains attainable
because \(\log\mathcal C_k=O(k)\). These final height and support
deductions are for root's separate proof; they have not been independently
reviewed by this source auditor.

## 6. Scope of the audit

Established here as a written, inspectable derivation: the uniform local
inequality (L) from an actually inspected primary theorem, including
\(p=2\), \(k=1\), all source maxima, and all field-dependent constants.

Not asserted: verification of Yu's long proof; inspection of Yu (2007);
the old draft's smaller constant \((16e)^{2(k+1)}k^{5/2}\log^2(2k)\);
any improvement of an existing Brocard numerical search range; Lean
compilation or an axiom audit; a new publication priority claim.
