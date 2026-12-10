# Independent hostile review of E7

## Verdict and scope

**Verdict: the stated mathematical result passes this review. No substantive gap or counterexample was found.** This is a review of the written argument with its cited theorem dependency, not a formal verification and not a claim of publication-level peer review.

Reviewed file: `/workspace/scratch/f57403ed0b70/brocard-side/branches/E-frey-odd-isogenies.md`.

Reviewed SHA-256: `44a4b2ef4786f9a166728006e0173991a9bbb0a8edb6cac49f8766d5c8a2c4aa`.

The precise conclusion supported is: for every integer `A != 0,-1`, the elliptic curve `y^2 = x(x-A)(x+1)` has no rational cyclic odd-prime isogeny; all rational isogeny targets, up to rational isomorphism, belong to its degree-two component; the absence of odd-prime edges holds at every vertex; and these conclusions hold for quadratic twists of this curve. The conclusion about arbitrary maps is the stated factorization `phi = theta o [r]`, where theta is rational and cyclic of degree a power of two. It is not a statement that the degree of every map is a power of two.

The reviewed argument depends on the established classification of rational cyclic isogeny degrees. I reopened the cited author paper and verified the relevant theorem statement. I did not reprove that classification or inspect every original proof contributing to it.

No exact two-isogeny graph, minimal-discriminant maximum, Szpiro constant, numerical cutoff, new excluded factorial index, or Lean formalization is certified by this review. I made no edit to the proof, source code, or another branch.

## 1. Integral arithmetic and all signed cases

I expanded the completed-square identity independently. The left side has coefficients

`A^2 + 4 A x^3 + 6 A x^2 - 3 x^4 - 4 x^3`,

which is exactly `-Psi_A(x)`. The sign and every coefficient are correct.

The rational-root denominator reduction is valid even when the polynomial has nontrivial content: a reduced rational root `u/v`, with `v > 0`, has `v | 3`. Removing content could further restrict the denominator, but is unnecessary. The zero constant term at `A=0` causes no difficulty; the proof handles `x=0` directly and the leading coefficient remains three.

For `x != 0,-1`, the definition of z is legitimate and gives `(v z)^2 = u(u+v)`. The implication from rational square root of an integer to integer square root is valid. Coprimality is correctly preserved, since `gcd(u,u+v) = gcd(u,v) = 1`.

The signed split is exhaustive:

- If `-v < u < 0`, the product is negative.
- If `u >= 0`, its coprime nonnegative factors are individually squares.
- If `u <= -v`, the coprime nonnegative factors are `-u-v` and `-u`, and their difference is v.

There is no omitted negative-root branch. For `v=1`, only the square pair `(0,1)` occurs. For `v=3`, only `(1,4)` occurs. Consequently the only possible reduced rational roots before substituting A are `0,-1,1/3,-4/3`.

The substitutions in equation (2) are correct. At `x=1/3`, the two possible A values are `-1` and `5/27`; at `x=-4/3`, they are `0` and `-32/27`. The two nonintegral values cannot enter the claimed integral family. The factorizations at A equal to zero and minus one are correct and establish the converse of Proposition 1.

## 2. Division polynomial, singularity, and rational kernels

I reopened [Debry, section 1, printed page 597](https://www.numdam.org/item/JTNB_2014__26_3_595_0.pdf). The general formula for the third division polynomial and its stated torsion interpretation support the use made of them. With the displayed Weierstrass coefficients one obtains `b2=4(1-A)`, `b4=-2A`, `b6=0`, and `b8=-A^2`, hence exactly the stated polynomial.

The cubic has a repeated root precisely for A equal to zero or minus one. Thus the polynomial statement at those two A values is an algebraic control and is not being misinterpreted as an elliptic-curve exception.

A rational cyclic order-three subgroup has two nonzero points, P and minus P, and Galois stability fixes their common x-coordinate. Conversely a rational root gives a stable pair. A rational y-coordinate is not required. For nonsingular A there is no hidden intersection with two-torsion: evaluation at the three roots of the cubic gives `Psi_A(0)=-A^2`, `Psi_A(-1)=-(A+1)^2`, and `Psi_A(A)=-A^2(A+1)^2`, all nonzero. This also removes any possible zero-denominator concern in the auxiliary tangent argument.

The tangent calculation has the correct sign. For a nonzero affine point with nonzero y, equality of the x-coordinates of twice the point and the point means twice the point is the point or its negative. The first possibility would make the point the identity, and is impossible here. The second gives order exactly three.

I reopened [Sutherland, Lecture 5, Theorem 5.11 and the following field-of-definition discussion](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec05.pdf). The text explicitly distinguishes a Galois-invariant subgroup from a subgroup all of whose points are rational, and supplies a quotient over the field of subgroup definition. The quotient-isogeny inference is justified.

## 3. The full-two-torsion reduction and the degree classification

The construction of a cyclic subgroup of order four on the two-isogenous curve is correct. The decisive points are as follows.

First, the dual-isogeny identities put `g(E'[2])` inside `<P>`. Its order is two because the kernel of g has order two and lies in `E'[2]`. Thus the image is exactly `<P>`.

Second, `H = g^{-1}(<Q>)` has order four and is Galois stable. If a point of H is killed by two, its image under g lies in both `<P>` and `<Q>`. Independence makes that intersection trivial. Therefore `H[2]` equals the kernel of g and has order two. An order-four group with only two points killed by two is cyclic. This correctly excludes the otherwise dangerous possibility of a Klein four group. Taking Q equal to P would fail, as the draft itself notes.

Third, on p-torsion the degree-two isogeny g is injective for odd p, hence an isomorphism because both geometric p-torsion groups have order `p^2`. The inverse image D of the stable order-p subgroup is stable and cyclic of order p. The two subgroups H and D intersect trivially and have coprime orders, so their sum is a cyclic stable subgroup of order `4p`.

I reopened [Chiloyan–Lozano-Robledo, Theorem 4.6, printed page 8 of arXiv v3](https://arxiv.org/pdf/2001.05616), including the page image. The union of its three cases is exactly the list used in the draft, with degree one harmlessly added for convenience. Among numbers of the form `4p` for odd prime p, only 12 belongs to the list. The theorem has no non-CM hypothesis. In particular, the non-CM restriction in the immediately preceding Theorem 4.5 does not carry into Theorem 4.6.

Only the necessary direction is used: a rational elliptic curve with a rational cyclic subgroup produces a noncuspidal rational point of `X_0(4p)`. No converse about descent from coarse modular points, and no claim about rational generators of the cyclic subgroup, is needed. Exceptional automorphisms and CM do not create an omitted case in this implication.

## 4. Arbitrary isogenies and descent of the factorization

Theorem 4 does not make the common mistake of assuming that every geometric prime-order subgroup in a rational kernel is itself rational.

For a finite subgroup K of the geometric torsion of an elliptic curve in characteristic zero, the invariant factors have the stated form `Z/r x Z/s`, with `r | s`. The subgroup killed by r has `r^2` elements; since it lies in `E[r]`, also of size `r^2`, it equals `E[r]`. Consequently quotienting by `[r]` is legitimate. The kernel of the remaining isogeny is `[r]K`, which is cyclic of order `s/r`.

The rationality assertion is correct. Over the algebraic closure, existence follows from the kernel containment. The factor theta is unique because `[r]` is surjective. Applying any rational Galois automorphism to `phi = theta o [r]` gives a second factorization with the same phi and `[r]`; uniqueness forces theta to be fixed. Thus theta is defined over the rationals.

If an odd prime divides the order of the cyclic kernel, its unique subgroup of that prime order is characteristic in the kernel and hence Galois stable. Theorem 3 excludes it. The remaining cyclic two-power kernel has characteristic subgroups of every intermediate two-power order, so the quotient chain is rational. This covers noncyclic original kernels and curves with CM as well.

The no-odd-edge assertion at all vertices also follows: a two-power isogeny is a Galois-equivariant isomorphism on p-torsion for odd p. Pulling back a stable order-p subgroup would contradict the starting result. The distinction between targets and map degrees is maintained; multiplication by three is a valid counterexample to the stronger, false degree claim.

## 5. Quadratic twists

The displayed twist model is correct for every nonzero rational d. An isomorphism from the original curve over `Q(sqrt(d))` is `(x,y) -> (d x,d sqrt(d) y)`. Its Galois discrepancy is multiplication by the quadratic character, hence by a scalar sign.

For every subgroup, negation preserves the subgroup as a set. Therefore twisting preserves, in both directions, the property that the corresponding subgroup is Galois stable. The proof does not assume the points themselves are rational, and does not fail at the integral CM parameters. Applying the arbitrary-kernel argument again to each twist is valid.

This proves the claims for quadratic twists. It does not justify a statement about all quartic or sextic twists at exceptional j-invariants, and the draft correctly avoids that claim. It also does not transfer the factorial curve's conductor value to arbitrary quadratic twists; section 4 applies that imported conductor value to the stated factorial curve.

## 6. Exact computational evidence and independent controls

I read the entire supplied `division_arithmetic.py`, then executed:

```text
python3 /workspace/scratch/f57403ed0b70/division_arithmetic.py
```

The program exited successfully with status `passed`. Its default exhaustive rational-root candidate scan covers 511 nonsingular integral A values from -256 through 256: 255 negative and 256 positive. It evaluates 26,124 candidates, with no counterexample. The coefficient identities, singular controls, and square-product numerator classification also pass. The supplementary rational-parameter controls cover 162 nonsingular cases and are accurately described as finite controls.

I additionally performed a separate calculation using Python's `Fraction`, constructing the b-invariants directly rather than importing the supplied verifier. It produced:

| A | x | Curve right side | Independent check |
|---|---|---|---|
| `5/27` | `1/3` | `16/243` | Third division polynomial zero; no rational y |
| `-32/27` | `-4/3` | `-16/243` | Third division polynomial zero; no rational y |
| `-128/3` | `16/9` | `160000/729` | `(16/9,400/27)` doubles to `(16/9,-400/27)` |
| `351/1024` | `9/16` | `50625/262144` | `(9/16,225/512)` doubles to `(9/16,-225/512)` |

The negative right side in the second row is consistent with an imaginary quadratic generator and a rational subgroup. It is not a counterexample to the subgroup argument.

The scaled integral-root control `Y^2=X(X+384)(X+9)` also passes independently: `(16,400)` lies on the curve and doubles to `(16,-400)`. The pairwise root differences are 9, 375, and 384, so there is no difference-one pair. This correctly refutes an extension to arbitrary integral triples of roots.

These computations support the written proof and catch signs and transcription errors. They do not replace the infinite arithmetic argument, the group-theoretic argument, or the cyclic-degree classification. No Lean source was compiled or claimed verified.

## 7. Exact factorial consequence

The reduction from a solution with `n >= 4` is sound. The factorial is divisible by eight, so m is odd; `a=(m-1)/2` is integral and at least two. The consecutive integers a and `a+1` have exactly one even member, so the even choice from `{a,-a-1}` exists and is never zero or minus one. It satisfies `A(A+1)=n!/4`.

I checked the known solution controls directly: `(n,m)=(4,5),(5,11),(7,71)` give the selected even A values 2, -6, and -36. They satisfy the required identity and fall within the theorem, without being excluded by it.

I also read E3.2 in `branches/E-factorial-conductors.md` to check what section 4 imports. Its conductor claim is specifically stated for `n >= 8` and for the even-root model used here. The new odd-isogeny argument is valid already at `n >= 4`, while its cited conductor payoff keeps the stricter `n >= 8` threshold. There is no conflation of these ranges.

The newly established payoff is completeness of the set of rational isogeny targets. Therefore a maximum proved over the complete two-primary component is automatically a maximum over the full rational isogeny class. Establishing such a maximum remains separate work. The proof supplies neither that maximum nor a numerical inequality strong enough to exclude any additional factorial index. The draft states this limitation accurately.

## 8. Corrections and optional clarifications

There are **no mathematical corrections required for the main result**. The following are editorial improvements only:

1. When describing the full isogeny class, explicitly say “up to Q-isomorphism,” and if desired note that a power of two includes degree `2^0=1`. These are the standard conventions already implicit in the proof.
2. If “maximum of minimal discriminants” is intended as the quantity relevant to a Szpiro inequality, write “maximum of the absolute minimal discriminant.” Equality of the two sets of targets transfers either interpretation, but the absolute-value convention is clearer for the application.
3. The sentence saying the exact verifier compares with the b-invariant formula can be made more literal: the supplied verifier checks the independently obtained doubling expression against the displayed specialization of that formula; it does not itself build general b-invariants. The separate referee calculation did build them directly and confirmed the result.
4. Replace the pending-review status only with a precise statement that this independent mathematical audit passed. Do not describe it as a Lean verification, external peer review, or independent reproof of the full cyclic-degree classification.

Subject to these scope conventions, the branch is mathematically ready for its stated handoff. The boundary with the separate two-isogeny graph and discriminant analysis has been respected.

## 9. Addendum: independently replayed modular certificate

After the main review, the author supplied `scripts/geometry/frey_odd_isogeny_modular.py` and `docs/data/E7-odd-isogeny-modular.json`. I read the complete modular script and independently invoked its certificate replay:

```text
python3 /workspace/scratch/f57403ed0b70/brocard-side/scripts/geometry/frey_odd_isogeny_modular.py --verify /workspace/scratch/f57403ed0b70/brocard-side/docs/data/E7-odd-isogeny-modular.json
```

It exited successfully and reported 511 verified parameters. The logic is valid: a rational root has reduced denominator dividing three, so at every prime other than three it reduces to a finite-field root. One completely enumerated root-free residue field therefore excludes a rational root for that integral parameter. The producer uses Horner evaluation of the b-invariant specialization; the replay uses the independently written doubling numerator. No earlier arithmetic-verifier function is imported.

The recorded witness distribution is `{5:307, 7:88, 11:64, 13:16, 17:16, 19:4, 23:8, 29:8}`. I separately checked that the maximum actual witness is 29, all witnesses respect the stated prime limit, and the excluded-parameter metadata is exactly `[-1,0]`. This is independent finite support for the same 511 cases, with no extension beyond that range and no change to the theorem verdict.

## 10. Final-version spot-check

I subsequently read the refreshed E7 file with claim labels E7.1–E7.4. Its SHA-256 is `aefa5add2f16f6416c018a87be9c9890a4f760874ef8b7971e0fabea3871674a`. The mathematical proof and its scope remain consistent with the reviewed draft. The labels correctly assign the integral rational-root classification to E7.1, the no-odd-prime theorem to E7.2, the full-class and quadratic-twist conclusions to E7.3, and finite computational support to E7.4.

The rational-isomorphism convention, empty chain, degree one, absolute global minimal discriminant, and verifier wording now incorporate the editorial clarifications. The evidence status accurately distinguishes a passed AI mathematical audit from external human peer review or a Lean formalization. E7.4 confines the dual-method claim to the 511 nonsingular integral parameters and explicitly separates the 162 one-program rational controls.

I additionally reran both repository scripts and compared their complete stdout bytes with the committed JSON artifacts. Both comparisons were identical: the arithmetic report contains 3,109 bytes and the modular certificate 16,940 bytes. Thus the new byte-reproducibility sentence was independently checked. The verdict remains **pass, with no required mathematical correction**. Earlier references in this report to Proposition 1 and Theorems 3–4 concern the preceding draft and correspond to E7.1–E7.3 in the final version.
