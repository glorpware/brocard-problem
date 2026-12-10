# H3: prior classifications and attribution

Literature check completed on 2026-12-10. The primary papers below were read
from publisher-hosted PDF text, including their statements, methods, and
references. This note records attribution; it does not change the claims
database or certify a historical computation.

## Notation must be translated

The repository uses

\[
P_k(a)=a(a+1)\cdots(a+k-1).
\]

Abe and Wada write the last offset as \(n\), so their product has
\(k=n+1\) factors. Their positive-start domain is the same as ours.
Their positive roots correspond to our integer roots by changing the sign.

## Abe, 2000

Nobuhisa Abe, *On the Diophantine equation
\(x(x+1)\cdots(x+n)+1=y^2\)*, Proceedings of the Japan Academy, Series A,
Mathematical Sciences **76** (2000), no. 2, 16–17.
[DOI: 10.3792/pjaa.76.16](https://doi.org/10.3792/pjaa.76.16).

The theorem on p. 16 completely treats odd \(n\le15\). In repository
notation, length four is an identity, length six has the sole positive
solution \((a,y)=(2,71)\), and lengths 2, 8, 10, 12, 14, and 16 have none.
The method uses a rational polynomial approximation to the square root,
proves a strict square bracket above an explicit cutoff, and checks the
remaining starts computationally. Remark 1 proposes extension to later odd
offsets; that remark is not a theorem.

Primary PDF:
[Abe, pp. 16–17](https://projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-76/issue-2/On-the-Diophantine-equation-xx--1-dotsm-x-/10.3792/pjaa.76.16.pdf#page=1).

## Wada, 2003

Hideo Wada, *On the Diophantine equation
\(x(x+1)\cdots(x+n)+1=y^2\) (\(17\le n=\mathrm{odd}\le27\))*
Proceedings of the Japan Academy, Series A, Mathematical Sciences **79**
(2003), no. 5, 99–100.
[DOI: 10.3792/pjaa.79.99](https://doi.org/10.3792/pjaa.79.99).

Wada establishes absence of positive solutions for lengths
18, 20, 22, 24, 26, and 28. His method already uses multiple denominator
steps, Descartes' sign rule, numerical root determination, and a finite
start search. For reciprocal denominator \(\varepsilon<1\), his approximants
are \(G_r=G-(2r-1)\varepsilon\); the integral case uses \(G_r=G-r\).

The final paragraph explicitly leaves offset \(n=29\), hence length 30,
uncompleted because of its computational size. The recorded first bound is
23,060,745,354,661,304,625,864. This establishes what that paper did not
complete; it does not establish the present worldwide literature status.

Primary PDF:
[Wada, pp. 99–100](https://projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-79/issue-5/On-the-Diophantine-equation-xx--1dotsm-x--n/10.3792/pjaa.79.99.pdf#page=1).

## Bilu–Kulkarni–Sury, 2004

Yu. F. Bilu, M. Kulkarni, and B. Sury, *The Diophantine equation
\(x(x+1)\cdots(x+(m-1))+r=y^n\)*, Acta Arithmetica **113** (2004),
no. 4, 303–308.
[DOI: 10.4064/aa113-4-1](https://doi.org/10.4064/aa113-4-1).

Theorem 1.2 gives effective finiteness at each fixed product length, with
explicitly listed exceptional families. This supplies general context,
not a completed length-30 classification. Their varying-length Theorem 1.4
assumes that the shift is not an \(n\)-th power in \(\mathbb Q\); it cannot
be applied to shift one and square roots. Theorem 1.1 likewise excludes
perfect-power shifts. The introduction identifies shift \(\pm1\) as a
difficult case. The bibliography also gives Y. Alemu (1995), an earlier
lead whose full paper was not read during this check.

Primary PDF:
[Bilu–Kulkarni–Sury, pp. 303–308](https://www.impan.pl/shop/en/publication/transaction/download/product/83311).

## Position of the present branch

The intended contribution is an independently reproducible exact certificate
method and completed repository coverage. Published classifications must be
credited even when the implementation, verification, and proof organization
are independently developed. A previously unfinished repository case is not
automatically an open mathematical problem.

The present gap projection uses the finite sets

\[
S_p=\{Z(u)-Dv\pmod p:v^2\equiv F(u)\pmod p\}.
\]

Excluding every bounded integer gap through these sets avoids reliance on
numerical root isolation for the individual gap equations. Exact identity
checks, explicit domain endpoints, independently constructed modular tables,
and independent finite traversals are the locally verified evidence. This
description makes no claim that the general Runge strategy or multiple-step
idea originated in this branch.

Targeted searches for the exact equation, Wada's paper, offset 29, length 30,
and later citations did not identify a later primary source settling length
30. That search was not exhaustive enough to establish novelty. Appropriate
wording is that the branch completes a case beyond the endpoint stated in
Wada's paper, subject to the branch's own verification, with no priority
claim. Brocard's conjecture remains outside the scope of any fixed-length
classification.

## Source-access notes

The two Project Euclid papers were available as retrieved complete PDF text
through their indexed page-specific URLs. Some direct URL requests returned
a security page; the complete retrieved text was used instead. No missing
equations were inferred from a secondary summary. The Bilu–Kulkarni–Sury PDF
was directly readable from the journal publisher. A search result at
`mathdiscoveries.org` was only a discovery lead and is not evidence for any
claim in this note. No primary-paper binaries are copied into the repository.
