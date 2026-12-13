# Ideas raised by the Lean formalization

These are research questions suggested by the proofs. They have no claim status. A useful answer should specify the extra hypothesis it uses and preserve the three known solutions.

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
