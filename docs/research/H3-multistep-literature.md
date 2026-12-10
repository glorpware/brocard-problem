# H3 multistep reduction: literature and formal-source scope

Date: 2026-12-10. This note records the source consulted for the method; it does
not claim priority for the method or the resulting classifications.

## Primary source read

Szabolcs Tengely and Maciej Ulas, *Power values of sums of certain products of
consecutive integers and related results*, arXiv:1809.04304v1, 2018,
[§4, printed pp. 6–7](https://arxiv.org/pdf/1809.04304).
[Version and bibliographic record](https://arxiv.org/abs/1809.04304v1).

The authors approximate a polynomial square root by its polynomial part and
clear its denominators. They replace the first neighboring square by several
denominator steps, then solve a smaller bounded interval together with finitely
many shifted-polynomial equations. Their worked example reduces more than three
million equations to fewer than six thousand. This is a direct methodological
precedent for K82. Their equations involve a product plus sums of shorter
products, so their computed classifications do not imply the classifications of
`P_k(a)+1` in this repository.

No numerical constant or outside theorem from that paper is an assumption of
the present certificate. The polynomial identities, strict inequalities, and
finite modular exclusions are checked separately. Neither ordinary abc nor
the project's additional standing hypotheses is needed.

## Integer reduction represented in the Lean source

Let `D,F,Z,B,J,y` be integers satisfying

\[
D>0,\quad F=y^2,\quad B>0,\quad J>0,\quad Z>0,
\quad D^2F=Z^2-B,\quad (Z-J)^2<D^2F.
\]

After replacing `y` by its nonnegative root, set `j=Z-Dy`. The upper identity
and `B>0` give `Dy<Z`. If `Z>=J`, the strict lower bound and `Z-J>=0`
give `Z-J<Dy`. If `Z<J`, the inequality `j<=Z<J` follows directly from
`Dy>=0`. Consequently

\[
1\le j<J,\qquad D\mid Z-j,\qquad 2jZ-j^2=B.
\]

The residue condition is necessary: replacing the condition by `j=0` when
`Z` is divisible by `D` would be incorrect. Strictness at the upper endpoint
is also necessary: a bracket with step `J` excludes gap `J` and leaves only
gaps `1,...,J-1`.

This argument applies to any integral polynomial identity of the displayed
form. It does not assert that any chosen polynomial has the required signs;
the certificate must establish those signs and the lower-square inequality.

## Formal status and reproduction blocker

The source [MultistepEvenProducts.lean](../../lean/MultistepEvenProducts.lean)
contains three proof attempts for the elementary gap identities and bounds.
It contains no `sorry` or additional axiom. **It is a draft, not a checked
formalization.** At the time of writing, this environment has neither a Lean
executable nor the repository's pinned Lean 4.24.0/Mathlib build cache. Therefore
no compilation or axiom audit has been performed, and no claim is promoted to
`formalized` on the basis of this file.

It is intentionally standalone and is not added to generated `Brocard.lean`
or the project axiom audit. With the pinned environment restored, the first
step is `cd lean && lake env lean MultistepEvenProducts.lean`, followed by
`#print axioms` for each declaration. Successful checks would verify only the
three explicitly stated algebraic reductions. Polynomial coefficients,
modular tables, interval coverage, and complete classifications would still
require their own verification.
