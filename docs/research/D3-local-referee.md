# Independent AI referee report: D3 local Wronskians and D3.10

**Date:** 2026-12-10.

**Verdict:** PASS for the written mathematical statements and proofs identified
below, after three boundary qualifications were applied. This is an independent
AI proof review, not human peer review and not a Lean verification of the full
analytic results.

## Reviewed material and independence

The reviewer read the complete file
`docs/research/D3-local-wronskians-theory.md`, including every proof, endpoint,
exception, and limitation statement. The reviewed version has SHA-256
`6fff71dc17bcab65849a9ffc54e2ca3677e2cb6e22408987d5fd000157324ea6`.
The final file, after its evidence-status line was updated to link this
review, has SHA-256 `03885465e468630a22ea18faf15f87e86b2ab484b820ab24700dcb7d9f5d8136`.
Later changes to evidence-status wording do not enlarge this review's scope;
changes to mathematical content require another check.

The reviewer was the separate `pade_literature` research agent. It did not
write the reviewed local-Wronskian note and was asked to search for errors after
the theory agent had completed it. It independently reconstructed the
arguments and used a separate symbolic calculation for the finite polynomial
identities. The reviewer did author the companion note about the actual
three-column Padé determinant; that companion note is not certified by this
report and was assigned to a different reviewer. Both agents are AI systems
working in the same research session, so this is not external publication
review or a claim of independent human validation.

## Proof scope

### Analytic independence and rational numerators

Lemma 2.1 is valid for distinct nonnegative indices. At the largest index
with nonzero coefficient, the square of the remaining analytic expression
has even order at the first new branch point, whereas multiplication by its
single vanishing linear factor gives odd order. The continuation interval is
connected, and lower-index factors remain analytic across that branch point.
Zero higher-index coefficients can be removed before continuing the relation.
The argument therefore also covers an identity initially given on a smaller
open real interval.

The analytic Wronskian criterion is justified by the quotient-and-derivative
induction in the note. Recurrence (3.1), its denominator `2^r Q^r`, the
degree increment `B-1`, and determinant factorization (3.3) all agree with
direct differentiation. Every ordered subfamily is independent, so each
integer numerator is nonzero even when it has a zero at the origin.

### Explicit coefficient bound and local zero count

The coefficient norm estimates hold: `||Q||_1=(B+1)!`, and the two derivative
or logarithmic-numerator norms are at most `B (B+1)!`. Combining these
with the degree bound gives precisely the coefficient
`2k+B+(4B-2)r` in the recurrence estimate. The stated common `C` covers every
row used in every prefix. Determinant expansion then yields the claimed `U`.
The case `N=1` also satisfies this coefficient bound, with exponent zero.

After removal of the exact power of the origin, the constant coefficient is
a nonzero integer. The sum of the remaining terms has absolute value at most
`z U <= 1/2` on the proposed interval. This proves nonvanishing, including
the right endpoint, without assuming that the original numerator has a
nonzero constant coefficient.

The ECT conclusion follows from the stated quotient-Wronskian identity and
Rolle induction. Counting multiplicities at a finite closed endpoint is
legitimate because the functions extend analytically to a neighborhood of
that endpoint. Any purported infinite zero set would supply arbitrarily
large finite sets, which the same argument excludes. The jet-rank conclusion
at `1/n` follows directly from the full Wronskian. The exclusion of zero from
the general interval is necessary and is preserved.

### Constant coefficients

Theorem 4.1 is valid for `1 <= A < B` on the whole real domain `z < 1/B`.
The variables `j/(1-jz)` are positive and strictly increasing in `j` there.
The cross-term decomposition of the third Wronskian has only positive
summands, and the first two prefix Wronskians are nonzero. The restriction
`A>=1` correctly excludes the duplicate constant function at `A=0`.

### Degree-one families and the sharp integer endpoint

The derivative identity (5.1) and moment formula (5.2) are correct. In the
large-index argument, `S_3 <= M S_2` has the required inequality direction;
the completed square leaves `S_1^2(S_1^2-16 M^2/3)/16`. The right-endpoint ratio bound is correct on the larger interval
`[0,1/(J+1)]`. Its lower bound is `(J+1)H_J/J−1`, where `H_J` is the
harmonic sum. The increment is at least `1/(J+1)^2` by `H_J<=J`.
Its value at index 12 is exactly `785633/332640 > 7/3`, giving the
strict positive margin for every `J>=12`. The alternative sum-of-squares
identity expands to the stated expression. The smallest admissible integer
denominator is then `J+1`, as any smaller positive integer places the first
pole in the closed interval.

For `J=3`, the positive translation at 13 and the negative value at 12
place a zero strictly between `1/13` and `1/12`. Every smaller positive
integer endpoint denominator either includes that zero or fails to stay
inside the regular domain. At a zero of the full Wronskian, its kernel
supplies a nontrivial combination with four vanishing jets. Independence
ensures that this combination is not identically zero. This proves failure
of ECT itself, rather than merely failure of a sufficient sign criterion.

The full sharp-endpoint upgrade was reviewed after its incorporation in
Section 5. The correct least integer denominators for `J=3,...,11` are
`13,7,7,8,9,9,10,11,12`. All translated polynomial coefficients are
positive. For `J=3,...,7`, the preceding integer gives a strictly negative
value, so continuity and the kernel argument exclude every larger regular
interval with a smaller integer denominator. For `J=8,...,11`, that previous
endpoint is already a pole. For `J=1,2`, the complete regular interval is
ECT and the smallest reciprocal denominator is `J+1`. These cases and
the analytic argument above exhaust every positive integer index. The
conclusion is about whole intervals, not isolated evaluation points.

The same kernel argument validates the global failure for every `J>=3`:
the value at zero is positive, while normalization by the fourth power of
the diverging final term gives the negative limiting coefficient `-3/16`
near the first pole. The `J=1,2` negative Wronskians are compatible with
ECT; positivity of every prefix is not required.

## Independent exact arithmetic checks

A separate SymPy calculation reconstructed the rational moment expression
directly from the sums of powers of `j/(1-jz)`. Exact cancellation, not
floating-point evaluation, verified all of the following:

* The `J=2` factorization into the negative factor `-3/16`, the square
  of the difference, and the positive quadratic factor.
* Both displayed `H_3` and `H_4` numerator identities, with factor
  `3/Q_J^4`.
* Every displayed coefficient in `G_3(y+13)` and `G_4(y+7)`.
* Every degree, positive content, minimum translated coefficient, and
  preceding regular integer value in the nine-row certificate table for
  `J=3,...,11`. The independent construction worked in the reciprocal
  variable directly: `D=prod(x−j)`, `u_j=jD/(x−j)`, `T_r=sum u_j^r`,
  and `C=T_1^4+12T_2^2−16T_1 T_3`. Taking the primitive part and shifting
  by the proposed integer endpoint reproduced all entries using exact
  polynomial arithmetic.
* `H_3(1/12)=-166081/5308416` and the earlier normalized Wronskian
  values `12` at zero and `-157456/27` at `1/4`.
* The exact harmonic endpoint value `785633/332640` for index twelve.
* The polynomial formula at zero and its translation by `J=y+3`.

These finite checks support the displayed identities. The unrestricted
interval conclusions additionally depend on the written positivity and
analytic arguments assessed above.

## Required qualifications, now applied

The review requested and verified three wording repairs:

1. The block-family parameters are explicitly integers `t>=1` and `d>=0`.
2. The separate `B=0` statement uses the natural order `1,z,...,z^d` when
   claiming constant nonzero prefix Wronskians on the whole real line.
   An arbitrary permutation would not have that property at zero.
3. The asymptotic limitation involving growing `B` explicitly assumes
   `N>=2`. For `N=1`, the coefficient bound has `U=1`, so the original
   unqualified obstruction sentence had a trivial counterexample.

No unresolved mathematical objection remains to the corrected statements
within the scope above.

## Additional independent review: D3.10 arithmetic exceptions

**Verdict: PASS.** The reviewer also read the complete separately authored
`docs/research/D3-arithmetic-exceptions.md`, SHA-256
`8f29e9419b7d2b2372d45a5a333108a52cbb569370d0d6b1a717dc12b8b97b38`.
The root researcher wrote this argument. The reviewer independently assessed
the leading-coefficient and integer-divisibility deductions, using D3.7 as
their stated prerequisite. The D3.7 proof itself was assigned to another
referee.

With all three polynomials of the same exact degree `d`, the leading
normalized derivative coefficients in column `i` are the leading coefficient
of that polynomial times `1`, `e_i`, and `e_i(e_i−1)`, where
`e_i=d−J_i/2`. Adding the second coefficient row to the third gives the
ordinary Vandermonde determinant. Its sign and factor are exactly
`−AB(B−A)/8`. This argument still holds if an individual entry vanishes:
the three exponents are distinct, so their determinant is nonzero. Scaling
by the leading coefficient of `8 Q_B²` gives the specified integer
`−AB(B−A)(B!)² c_0 c_1 c_2`. Removing the forced power at zero preserves
that coefficient and lowers the degree by exactly the power removed.

The factors `(nz−1)^{a_n}` are primitive and pairwise relatively prime over
the rational polynomial ring. Their product divides the numerator there;
its constant coefficient is a unit, so coefficient recursion proves the
integer quotient directly. Comparison of leading coefficients proves the
product divisibility with multiplicities. The argument does not require the
integers `n` to be pairwise coprime. Taking valuations at primes larger than
`B` eliminates the entire factorial and branch-support prefactor. Taking
logarithms gives the claimed multiplicity count and its restricted-tail
version. The note correctly requires `n>B` for the minimal determinant and
`n>M` for the enlarged determinant, where the extra forced factors otherwise
invalidate this inference.

As a consistency check, the reviewer inspected all 70 records in the stated
finite certificate file and recomputed the exact leading coefficient from
the three supplied polynomials, the degree of the raw numerator and the
degree after removal of the origin factor. All 70 agree with the formulas.
For each raw residual polynomial, an independent reciprocal translation at
the recorded tail threshold had strictly same-sign coefficients. Direct
integer evaluation found no zero in the finite preceding range `B<n<tail`.
This checks the arithmetic consequences for the stored records; it is not
an independent derivation of every Padé nullspace vector or Taylor order.

The leading-coefficient formula is conditional on equal exact component
degrees. The sharp residual degree `2B−3` additionally requires the specified
exact Taylor order `3d+2`. No general conclusion about the heights or the
absence of exceptional reciprocal zeros follows from those examples.

## Exclusions from this review

This report does not verify the claims registry, the entire software
implementation, a project-wide Lean build, or the correspondence of every
English statement to a Lean declaration. It does not certify the companion
Padé determinant note. It does not assert a better Brocard counting exponent,
finiteness, or classification. The distinction between full-basis
Wronskians and determinants formed from chosen polynomials is mathematically
necessary and is explicitly maintained in the reviewed note.
