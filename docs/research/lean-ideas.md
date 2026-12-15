# Ideas raised by the Lean formalization

These questions are suggested by the proofs. Links distinguish steps that have since been checked in Lean. A useful answer should specify the extra hypothesis it uses and preserve the three known solutions.

## Drafts from the six-branch integration

[The 15 December guide](2026-12-15-six-branches.md) maps the written
claims to standalone sources. These have had static review only.

- **Questions 2–3.** [B8.105](../../branches/B-band-bias.md)
  uses a centered projection on a band instead of fixing individual
  signs. [B8.101](../../branches/B-support-spacing.md) bounds the two
  same-side intersections $D_n\cap D_m$ and $E_n\cap E_m$ using a
  single difference of signed roots. The cofactor question in §3
  remains open.
- **Question 4.** [U1.19–21](../../branches/W-structural-drafts.md)
  treat compatible signed radius tests. [U1.22–26](../../branches/U-reflected-gap.md)
  treat actual reflected factorial hits.
- **Questions 11–12.** [B8.98–100](../../branches/B-support-reconstruction.md)
  absorb omitted primes with powers of a shared denominator. A fixed
  number of lifts suffices for a nonempty fixed selection among the
  $h\varphi(d)$ cells with fixed moduli and support exponent $0\le s<1$. Optimal precision by block remains open.

## 1. Which sign cuts fit the four intersections?

[C5.52](../../branches/C-multiplier-regulator.md) constructs the intersections from two pairs of coprime numbers. [C5.41](../../branches/C-brown-index-count-r3.md) allows an arbitrary balanced cut of the rows at each coordinate. At an actual pair the cut also determines two factors of the predecessor of the factorial quotient. For three rows, the decompositions at the three pairs must come from the same eight intersections. Can the identities for the three predecessors exclude all simultaneous extremizers of the weighted bound? Start with exact equality in the column square bound and eliminate the eight products using the three differences of consecutive factors.

## 2. Can alignment at several primes be obtained without losing every gain to partitioning?

The multiple-coordinate inequality of [C6.2](../../branches/C-brown-index-count-fourier.md) charges only the sum of the aligned weights. Conditioning on the sign at a second prime can cost a factor of two in the number of row classes. The loss is smaller if the two classes must have different diameters. Use the full prime-power agreement gcds to bound the sum of the two resulting diameters, including pairs in opposite classes. Test the proposed inequality first on arbitrary roots of the same congruence, then on roots with exact factorial products.

## 3. Can the two diagonals improve the window estimate?

For two signed factors \(u,v\) from distinct indices \(i,j\), put \(T_i=i!/4\). The [formal identity](../../lean/Brocard/Analytic/SignedWindow.lean) gives
\[
 (u-v)^2+(u+v+1)^2=2(T_i+T_j)+1.
\]
At a common modulus \(T=N!/4\), let \(A,B\) be the complementary gcds from [C8.1](../../branches/C-brown-index-count-r2.md). Thus \(AB=T\). Put \(d=(u-v)/A\) and \(f=(u+v+1)/B\). The two integers satisfy \(df=(T_i-T_j)/T\). If \(c=\log(A/B)\) is the sign correlation, the normalized equation reads
\[
 d^2 \exp(c)+f^2 \exp(-c)=\frac{2(T_i+T_j)+1}{T},
\]
with natural logarithms. Can a lower bound for the *integer* cofactor on the larger diagonal, summed over pairs in a window, reduce the off-diagonal error? At a single pair a cofactor may be one. Test the variation of these cofactors over three indices, using the multiplicative relation between the three factorial ratios.

## 4. How far apart must two candidate radii be at the same prime?

The [signed transfer test](../../lean/Brocard/Modular/SignedReflection.lean) suggests fixing \(p\) first. Write \(L_r=(2r-1)!!\), \(\eta=(-1)^{(p+1)/2}\) and \(D_r=L_r^2-\eta4^r\). Suppose \(p^j\) divides both \(D_r\) and \(D_{r+d}\), with \(d>0\). Set \(M=\prod_{i=1}^d(2r+2i-1)\). Subtracting \(M^2D_r\) from \(D_{r+d}\) gives \(\eta4^r(M-2^d)(M+2^d)\). At an odd prime the two factors cannot both vanish, so \(p^j\le M+2^d\). For \(j=2\), \(p>2(r+d)+1\) rules out \(d=1,2\). This already applies before either candidate supplies a factorial hit.

Can the next gap be ruled out using the *same* harmonic sum at the two smaller endpoints? For two odd reflected pairs the radii have the same parity. At gap four, subtracting the two harmonic conditions removes the Wilson quotient. Compare the resulting polynomial in the smaller radius with \(M\pm16\) by the resultant method in [U1.12](../../branches/U-external-prime-depth.md). Keep the initial factorial condition and any exceptional primes separate.

**Partial answer.** For two pairs of factorial successors vanishing
modulo \(p^2\), the gap is at least 18 by
[U1.26](../../branches/U-reflected-gap.md). At gap four it already
suffices to require equal lower factorial and harmonic residues modulo
\(p\). If the initial factorial condition is dropped and the midpoint
is allowed, \(p=11\) and radii zero and four pass both remaining tests.

## 5. Can varying discriminants include the exceptional value zero?

[C7.4](../../lean/Brocard/Analytic/AffineSquareCount.lean) works for \(x^2=s n!+b\) with small signed \(s,b\ne0\). The common factor \(2b\) in the labels makes the argument collapse at \(b=0\). In that case \(s n!\) square forces the squarefree kernel of \(n!\) to divide \(s\). Factor out \(\lfloor n/2\rfloor!^2\). Each prime above \(\sqrt n\) occurs in the remaining integer at most once, and the smaller primes together contribute at most \(n^{\sqrt n}\), by counting base-\(p\) carries. The [kernel size proof](../../lean/Brocard/Arithmetic/KernelSize.lean) now makes this quantitative. Splitting at the fourth root and using a primorial bound improves the logarithmic loss to at most \(16\log 2\sqrt n\). The [quadratic bound](../../lean/Brocard/Analytic/AffineSquareCount.lean) includes the singular discriminant.

For \(r\)-th powers replace the two equal blocks by \(r\) copies of \(\lfloor n/r\rfloor!\) and quantify how fast \(r\) may grow.

## 6. Can a first hit itself improve the constants for subsequent windows?

The [single-prime proof](../../branches/C-polynomial-factorial-count-r3.md#a-single-earlier-value-controls-later-residues) uses just one prime dividing a polynomial value exactly once. All primes \(n_0/2<p\le n_0\) avoiding \(sA\) work at the same earlier index. For later indices with a common residue modulo \(p\), an interpolation argument bounds the number of deep classes by \(d-1\). Can the dependence on \(p\) be removed by summing the gains over the entire band? First test the fact that only roots of \(P\bmod p\) occur in the shallow classes, so there are at most \(d\) of those. When a shallow root is simple, the whole class shares the full depth \(v_p(N!)\). A useful estimate must pay for conditioning on classes without losing the determinant contribution from the other primes.

## 7. How much can a single exact valuation tell us about a polynomial?

The [multiple-root exclusion](../../lean/Brocard/Analytic/MultipleRootExclusion.lean) obtains a simple complex root from any integer value divisible exactly once by a prime away from the leading coefficient. No discriminant bound enters. The same factorization suggests a test at a prescribed higher valuation \(r\). Write a primitive polynomial as \(\prod Q_i^{m_i}\). A value of valuation \(r\) requires \(r=\sum m_i v_p(Q_i(x))\), and the terms with positive valuation require simultaneous roots modulo \(p\). Can one combine this semigroup restriction across the valuation bands of \(n!\) for polynomials varying with \(n\)? A first test is to allow one simple factor of small degree and ask whether all valuation-one blocks must be forced into it at too high a total height.

## 8. Can several forced primes share one last multiplier?

The [prime-power bound](../../lean/Brocard/V/ExponentDivisibility.lean) extracts an odd prime of exact scalar return \(q^a\) for every such factor of the exponent exceeding two, taking the return relative to the appropriate intermediate unit. For the original unit the return at that prime must have the full \(q\)-part. Can two prime powers force *different* witnesses or, if the witness is shared, force a larger joint return? Start with exponent six and check the separate multipliers for the last square and cube. The coefficient of a sixth power contains overlapping factors. A count that assumes disjointness would lose precisely the case of interest.

## 9. Where does the permutation construction stop working?

In [the modified-chain proof](../../lean/Brocard/V/ModifiedChain.lean) the difference of two outputs of \(q\mapsto q(1+Gq)\) factors as \((q-r)(1+G(q+r))\). At every prime dividing \(G=n!/4\) the second factor is a unit. At an odd prime outside this support an output \(S\) requires \(1+4GS\) to be a square. This connects the sharp internal countermodels directly to the external prime sieve. For a bounded multiplier range, how many external primes force the first admissible \(S>1\) past that range? Keep the bound on \(S\) explicit, since a finite set of local tests cannot rule out arbitrarily large members of an already admissible progression.

## 10. Can an exterior prime distinguish two successive chains?

The [nested examples](../../lean/Brocard/V/NestedDilation.lean) can keep the embedded generator fixed through arbitrarily many rows. The [minimum ratio](../../lean/Brocard/V/LeastDilationRatio.lean) constrains the exponent jump between multipliers that preserve internal precision. A prime dividing the quotient of the two Pell coefficients sees the smaller unit acquire finite order. Can one force a prime larger than the factorial index at **every** strict jump, with a quantitative lower bound in terms of the prescribed precision? Separate old primes dividing the jump itself from primes whose first return occurs at the new exponent.

## 11. Can the two branches of one quadratic be compared across primes?

For [B8.44](../../lean/Brocard/Modular/ForcedOmission.lean) put \(N=AC^2\), \(Y=t^2\), \(b_0=0\), \(b_{j+1}=b_j^2-N\). At a selected odd prime the exact depth of \(Y-b_{j+1}\) is \((j+2)e_p\). At an omitted odd prime the small root is instead \(1-Y\), since \(C=tD\) and \(Y=1+AD^2\). The same recurrence therefore approximates complementary roots at disjoint sets of primes. Can one use the known factorization of \(N\) to bound the least simultaneous representative without listing the subsets? A first step is to compare several truncations of the power series for the small root, whose coefficients are signed Catalan numbers. Any gain must account for the size of the chosen truncation and the denominators of rational approximations.

## 12. How should one distribute extra precision among unequal blocks?

The [arbitrary-precision proof](../../lean/Brocard/Modular/SecondPrecision.lean) shows that the same recurrence measures the actual defect at every selected prime, even at a false candidate. The sharp one-of-three example in [B8.54](../../lean/Brocard/Modular/OneOfThree.lean) tests how far a count of blocks can go. What is the optimal rule if each prime can be tested to a different depth? For a block \(p^h\) each additional level contributes \(2h\log p\) to the logarithm of the modulus. The endpoint bound gives an explicit sufficient total. The open question is when eligibility, the dyadic label and quadratic reciprocity force a strictly smaller sufficient total. First compare the two exceptional residues in [B8.49](../../lean/Brocard/Modular/SharpOmission.lean) with the case where exactly one odd prime has been tested at extra depth.
