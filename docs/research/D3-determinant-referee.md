# D3.7–D3.9: independent referee report on the three-column determinant

**Date:** 2026-12-10. **Reviewer:** independent ChatGPT subagent, separate
from the author of [the three-column Padé determinant note](D3-pade-determinant.md).
The reviewer also wrote the separate block-basis Wronskian note. This is an AI
mathematical review, not a human review, a formal proof, or a literature-wide
novelty assessment.

**Verdict: PASS after corrections.** I read the complete determinant note and
checked the arguments identified below. The initial uniform rank conclusion
incorrectly included the origin. The corrected statement applies the uniform
bound only at **nonzero** regular points. The coefficient-height asymptotic
now requires `d >= 1`, and the relaxed-order comparison retains the three
nonzero components and `0 < epsilon < 1`. These qualifications were checked
in the revised text.

## 1. D3.7: pole cancellation, degree, and the reduced determinant

* At `z=1/j`, after dividing the columns by their analytic function factors,
  the derivative rows have potential pole orders `0,1,2`. The coefficient of
  the possible triple pole is a determinant in the three residues, times the
  three polynomial values. The residues are in `{0,-1/2}`. Two coincide, so
  that determinant vanishes, even when some polynomial values are zero. Thus
  each pole has order at most two. Multiplication by `Q_B^2` removes all
  finite poles of the rational expression.
* At infinity the logarithmic derivatives and their derivatives have orders
  `O(1/z)` and `O(1/z^2)`. The three derivative rows lower total degree by
  `0+1+2=3`, proving the upper bound `sum d_i + 2B - 3`. No leading-term
  noncancellation is needed.
* The rational squareclasses of `Q_A`, `Q_B`, and `Q_B/Q_A` are all
  nontrivial under `1 <= A < B`. The stated squaring argument excludes a
  rational relation between `1,f_A,f_B`. Constant independence of the three
  nonzero polynomial multiples follows; the quotient argument for analytic
  functions then gives a nonidentically-zero Wronskian.
* The second iterated differential row equals the ordinary second row scaled
  by `T^2`, plus `T'` times the first iterated row. Row subtraction leaves
  the determinant factor `T^3`. At `T=2Q_M` this gives precisely
  `Delta_M = Q_B (Q_M/Q_B)^3 (8N)`. For integer input the entries of the
  iterated matrix are integer polynomials. At `M=B`, division by the known
  factor `Q_B`, whose constant coefficient is 1, preserves integrality by
  recursion from the lowest coefficient. This verifies the factor `8`.
* Replacing one column by the column sum yields entries of orders at least
  `m,m-1,m-2` at zero. The other factors are analytic units there; removal
  of `z^(m-2)` is justified for `m>=2`. For distinct nonzero points away
  from the roots of `Q_M`, all omitted factors are units. Summing
  multiplicities over those points cannot exceed the residual polynomial
  degree `3d+2B-1-m`.
* At a regular point of actual determinant order `a`, rank deficiency through
  derivative order `a+2` would supply a constant combination with all jets
  through that order zero. Replacing a column whose coefficient is nonzero
  forces Wronskian order at least `a+1`; that contradicts its definition.
  The change from ordinary derivatives to iterates of `T d/dz` is triangular
  with nonzero diagonal when `T(alpha) != 0`. The column factors are also
  nonzero. This proves the rank conclusion.

## 2. D3.8: maximal Taylor order and boundary cases

The dimension count gives a nonzero rational solution to `3d+2` homogeneous
constraints in `3d+3` unknowns. Rational-function independence prevents an
identically-zero form. The two-column Wronskian numerator has degree at most
`2d+|S|-1` after clearing its logarithmic denominator. It is nonzero because
`S` is nonempty and `g` is irrational. Its origin order is at least the
form order minus one. Thus the two-term bound `2d+|S|` is valid, including
the pair `f_A,f_B` after division by the unit `f_A` at zero.

At `d>=B-1`, the difference `(3d+2)-(2d+B)=d+2-B` is at least one. All
three polynomial components must be nonzero. Consequently the residual
exception count is bounded by `2B-3`, independently of `d`, and the rank is
three by derivative order `2B-1` at each **nonzero** point with
`Q_M(alpha) != 0`. The argument does not require uniqueness of the Taylor
system's nonzero solutions or equality of actual order with `3d+2`.

The origin restriction is necessary. For example, take `A=1,B=2,d=2`.
Any maximal-order form has order at least eight at zero, so the sum of the
three ordinary derivative columns vanishes through derivative order three.
At zero the ordinary-to-iterated transformation remains invertible, while
`2B-1=3`. Hence it would be false to claim rank three there by that fixed
order. This does not affect the general rank lemma using the actual local
order `a`.

The generic height argument uses a full-rank selection of rows and `r+1`
columns containing `r` independent columns. Signed minors give a nonzero
integer kernel vector, and the selected independent rows span all rows.
The binomial expansion clears denominators by `4^(L-1)` and gives the stated
entry bound `2^B(8B)^(L-1)`. Hadamard's bound gives the stated logarithmic
upper bound for `d>=1`. It is an upper bound for a construction, not a lower
bound for all admissible Padé forms. The relaxed-order comparison correctly
uses the floor loss of at most one and does not imply an improved counting
exponent.

## 3. D3.9: high multiplicity at an arbitrary regular point

For rational `0<alpha<1/B`, the polynomial `Q_B(alpha+t)/Q_B(alpha)` has
rational coefficients and constant term 1. Its square root with constant
term 1 has rational Taylor coefficients, by coefficient recursion. The
truncation through degree `d` therefore yields a rational polynomial in `z`
with value 1 at `alpha`. Multiplication by `f_B` makes the third column a
constant plus an error of order at least `d+1`. The derivative orders then
force Wronskian order at least `d-1`, not merely a sampled determinant zero.
The first two polynomial coefficients are 1; a nonconstant common polynomial
factor cannot explain the example. Nonidentical vanishing follows from
D3.7. The counterexample imposes no high origin order or controlled-height
condition, so it does not conflict with D3.8.

## 4. Source and computational scope

I reopened the [primary arXiv version of Bui, Pratt and Zaharescu](https://arxiv.org/html/2204.08423v1#S5),
checking the square-root specialization in equations (12)–(15), determinant
(18), Lemmas 5.4 and 5.6, the role of the evaluation-point order in the
counting framework, and the question in Section 8(1). These statements are
consistent with the source. I have not independently refereed the entirety
of that paper. The polynomial reduction in the branch note has its own proof.

I also inspected the primary exact-arithmetic implementation
[`pade_certificates.py`](../../scripts/approximation/pade_certificates.py).
The Taylor recurrence matches `2Q f' + Q'f=0`. The cleared derivative rows
match the scaled ordinary derivatives, so division of their three-row
determinant by `Q_B` produces `8N`. The program's Taylor limit `4d+2B`
exceeds the bound `3d+2B-1` for the form order, obtained from the nonzero
numerator and origin subtraction. The nullspace-selection loop has enough
trial values: each nonidentically-zero block has a nonzero coordinate
polynomial in the trial parameter of degree at most the nullity minus one.
The union of its three possible root sets therefore cannot exhaust the loop
when a triple with all components nonzero exists.

For a primitive residual polynomial with nonzero constant coefficient,
reversal changes evaluation at `1/n` to an ordinary polynomial at positive
`n`, up to a nonzero factor. After normalizing the leading sign, every
coefficient of its translate is eventually positive. Nonnegative translated
coefficients and a positive constant term remain so under a further positive
shift. This verifies termination and monotonicity of the binary search. The
exhaustive finite prefix and translated positive tail cover all `n>B`; the
prefix cap raises an error instead of emitting a partial certificate.
As controls, both `1-8z+15z^2` and its negative returned exactly `n=3,5`
for `B=2`, with a positive tail from 6. A nonzero constant polynomial
returned no exception. The `A=1,B=2,d=2` control gave form order 8,
numerator origin order 6 and residual degree 1.

These code checks are supplementary. Separate independent reproduction is
needed for the stored computational range; this report does not substitute
for that reproduction, a full repository test run, or a pinned Lean audit.
The verdict covers the written claims D3.7–D3.9 with their explicit
hypotheses, not a Brocard classification, a better counting exponent, or
an assertion of priority.
