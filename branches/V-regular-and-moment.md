# Exact tests for adding one

**Precise comparisons.** [PRO-09](../docs/research/2026-12-12-pro-09-exact-structures.md)
supplies full proofs and controls. For a finite group $H$ of order $q$
write $r_H$ for its free transitive set or its regular character.
The Burnside ring allows formal differences of finite $H$-sets, and the
complex representation ring allows virtual characters. Multiplication
uses Cartesian or tensor product respectively. For matrices put
$B_n(t)=((i+j)!) _ {0\le i,j<n}+t e_0e_0^T$, where $e_0$ is the first
coordinate vector, and let $J$ have all entries one.
Use $G_n(X)=\prod_{j=1}^n(X-j)+(-1)^n$ and $F_n(Y)=G_n(Y^2)$.

### V5.51 Actual products and character norms

**Plain statement:** For $q>1$ the regular set plus a fixed point has no Cartesian factorization with both factors of size above one. A virtual character square root of $1+r_H$ has exactly two irreducible constituents with coefficients $\pm1$. In either ring there is no $k$-th root for $k\ge3$.

**Proof idea:** A fixed point in the product gives one in each factor and all other orbits must be free. Their sizes force one factor to be a singleton. For virtual characters the absolute value away from the identity is one. A square root has norm squared two. A higher root of absolute degree $d$ would have nonintegral norm squared $1+(d^2-1)/(d^k-1)$. Linearization covers Burnside roots.

### V5.52 Small symmetric-group degrees

**Plain statement:** For $7\le n\le23$ the largest irreducible degree $D_n$ of $S_n$ satisfies $4D_n^2<n!$.

**Computation:** List all partitions by size. Compare hook products and tableau branching for each partition. Sum squared degrees to check completeness.

### V5.53 The symmetric-group square misses seven

**Plain statement:** For $n\ge1$ the element $1+r_{S_n}$ is a square in either ring precisely for $n=4,5$.

**Proof idea:** Write $x$ for the natural set. The square of $x^2-3x+1$ equals one plus the set of injective four-tuples, regular exactly at four and five. Dimensions exclude the other cases through six. From seven V5.71 gives a table-free exclusion. The product of primes $n-3<p\le n$ is at most $n^2$, less than $m-1$ since $n!>n^4+2n^2$. The required modulus therefore exceeds $m+1$. The independent dimension argument in §1 uses V5.51, the V5.52 check and branching from 24.

### V5.54 Different factors cannot rescue the lift

**Plain statement:** A factorization of $1+r_H$ into two nonunits in the Burnside ring forces equal factors. The same holds for complex representations if all irreducible characters are integer-valued, in particular for $S_n$. In both rings for every finite $H$ the quotient by this element is $\mathbb Z/(q+1)$.

**Proof idea:** Outside the identity the factors have equal marks or character values, each a sign. They differ by an integral multiple of the regular object. The dimensions of nonunit factors have product $q+1$ and difference of absolute value below $q$, forcing equality. For the quotient, multiplication by the regular object kills the augmentation kernel. Multiplication by one plus that object therefore preserves every element of the kernel.

### V5.55 Cyclic presentations lose the ordering

**Plain statement:** With $r\ge3$ positive diagonal entries $b_i$, superdiagonal ones and corner $(-1)^{r-1}$, the matrix has cyclic cokernel of order $1+\prod b_i$. At square order $m^2$ any nonsingular bilinear pairing to $\mathbb Q/\mathbb Z$ has a self-annihilating subgroup.

**Proof idea:** Only the diagonal and the full cycle contribute to the determinant. A unit minor of size $r-1$ gives the Smith form. Multiples of $m$ in the cyclic group annihilate each other and have the required order. None of these steps selects the factorial ordering.

### V5.56 The rational moment form and its integer invariants

**Plain statement:** For rational $t\ge0$ the form $B_n(t)$ is rationally isometric to the identity exactly when $1+nt$ is a rational square. For nonnegative integral multiples of $(n-1)!$ the Smith entries are $(j!)^2$ for $0\le j<n$, with the last multiplied by $1+nt$.

**Proof idea:** Factor through $C_{ij}=i!\binom ij$ and $s_i=(-1)^i$. Vandermonde gives $B_n=C(I+tss^T)C^T$. Scale along $s$ for the rational test and use the determinant for necessity. Integral orthogonal polynomials and the divisibility of $t$ give the determinantal divisors, including the single-entry case.

### V5.57 The smaller integral form tests a single sign

**Plain statement:** For integers $n\ge2,t\ge0$ the matrix $I+tJ$ is $XX^T$ for an integral square matrix precisely when $1+nt=m^2$ for $m>0$ with $m\equiv\pm1\bmod n$.

**Proof idea:** Differences from the last row have norm squared two and mutual dot product one. Their two-coordinate supports force a common coordinate, with the triangle exception ruled out by the required inner products. This gives the congruence. Conversely the uniform rank-one update of the identity realizes either sign after choosing the sign of the root.

### V5.58 The full integral moment condition is automatic

**Plain statement:** For integers $n\ge1,t\ge0$ an integral square matrix $Y$ with $B_n(t)=YY^T$ exists exactly when $1+nt$ is square. The same holds replacing the factorial moment part by $CC^T$ for any invertible integral lower triangular $C$ with $Cs=e_0$ and row $i$ divisible by $i!$.

**Proof idea:** Start with $C+((m-1)/n)e_0s^T$. Its reduced denominator $d$ divides $n$ and satisfies the extra divisibility (G2). The recursive orthogonal transformations in §13 first handle $d^2\le n$ by blocks, then reduce larger denominators to that case. Row divisibility makes the resulting entries integral. Necessity follows by taking determinants. At $n=12,t=2$ this lift works while the smaller one fails.

### V5.59 A conjectural congruence for a Brown root

**Plain statement:** For every Brown index $n\ge8$, does the positive root satisfy $m\equiv\pm1\bmod n$?

**Open question:** The integral core would imply this and the full moment form follows automatically from a numerical square. There is no proved descent from the latter to the former. A residue class can have different signs at different prime powers.

### V5.60 Polynomial squares and irreducibility

**Plain statement:** For a nonempty product $P$ of distinct monic integral linear factors, $P-1$ is irreducible over $\mathbb Q$ and $P+1$ is reducible exactly for two roots at distance two or four consecutive roots. In those two cases it is a square. Thus $G_n$ is irreducible except at four.

**Proof idea:** Evaluate a monic factorization at the roots of $P$. The complementary values are opposite signs or equal signs. Degree then forces a contradiction in the first case and equality of the factors in the second. Comparing the two factors obtained by shifting that square root by one gives the two exceptional configurations.

### V5.61 The defect of an ideal in the power order

**Plain statement:** Let $Q=m^2+Xg$ be monic of positive degree with $m>0$ integral, $R=\mathbb Z[X]/(Q)$, $x=X\bmod Q$, $I=(m,x)$ and $d=\gcd(m,Q'(0))$. Then $(x)/I^2$ is cyclic of order $d$, $I$ is invertible over $R$ exactly at $d=1$, and $(I:I)=R+\mathbb Z g(x)/d$ has index $d$ over $R$.

**Proof idea:** Since $xg(x)=-m^2$, multiplication by $x$ is injective even in this possibly nonreduced ring. Factor $I^2=x(g(x),m,x)$ and reduce the last ideal modulo $x$. If $I$ were invertible its multiplier ring would be $R$. Testing the two generators of $I$ in the power basis gives exactly the displayed larger ring. For $d=1$ the equality $I^2=(x)$ already gives invertibility.

### V5.62 Reflection of a common derivative prime

**Plain statement:** Put $h_n=n!\sum_{i=1}^n1/i$, $h_0=0$. For odd $p>n\ge1$ and $j=p-1-n$, divisibility of $n!+1,h_n$ by $p$ is equivalent to divisibility of $j!-(-1)^j,h_j$ by $p$. At a Brown index with $p=2n+1$ dividing $m$, divisibility of $h_n$ also forces both a Wilson and a base-two Wieferich prime.

**Proof idea:** Reflect the tail by Wilson and pair reciprocals. At the midpoint divide the binomial expansion of $2^p-2$ by $p$ to get the harmonic congruence with minus twice the Fermat quotient. Expanding the factorial modulo $p^2$ gives the Wilson quotient as twice $(n!+1)/p$ minus twice the Fermat quotient modulo $p$ under $p\mid n!+1$. The first term vanishes under the stronger Brown hypothesis. Compare U1.13.

### V5.63 Three extra derivative coincidences

**Plain statement:** For $1\le n\le5000$, $\gcd(n!+1,h_n)>1$ exactly at the odd prime boundaries $n=p-1$ and at $1755,1777,2229$. The extra gcds are $3511,4007,4007$.

**Computation:** Build the derivative recursively and independently recover it from reduced harmonic fractions. Compare the gcds as integers. At all three extra hits both valuations equal one, so they cannot exemplify the square-constant hypothesis of V5.61. The pattern through 200 had omitted all three.

### V5.64 A square discriminant and all-prime reducibility

**Plain statement:** For $n\ge1$ the discriminant of $F_n$ is $4^n(n!+1)\operatorname{disc}(G_n)^2$. At any Brown index $F_n$ is reducible modulo every prime. Nevertheless $F_5,F_7$ are irreducible over the rationals.

**Proof idea:** Pair the two square roots of each root of $G_n$ in the product of differences. Away from the discriminant at an odd prime the square forces even Frobenius, excluding a single even-length cycle. Repeated factors, characteristic two and the square at four are separate. At five and seven the factorizations modulo three and seven admit no common proper factor degree.
