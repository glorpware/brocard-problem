# Counting indices in a polynomial–factorial equation

### C5.18 A determinant bound for every fixed polynomial

**Plain statement:** Fix a polynomial \(P\in\mathbb Q[T]\) of degree \(d\ge2\) and a nonzero rational number \(s\). The number of positive integers \(n\le X\) for which \(P(x)=s\,n!\) has an integer solution is \(O_{P,s}((\log(2X))^3)\). There are constants \(c,C>0\) depending only on \(P,s\) such that \([N,N+cN/\log N]\) contains at most \(C\log N\) such indices for every sufficiently large integer \(N\).

**Proof idea:** Take one root for each solution index in a short interval. Products of differences of these roots form a nonzero Vandermonde determinant. A change of polynomial basis makes a large factorial divisor visible in its columns. At one fixed prime, selecting roots in the same residue class supplies the extra divisibility that bounds their number.

Clear denominators so that \(P\in\mathbb Z[T]\) and \(s\in\mathbb Z\setminus\{0\}\). Write \(P=b\prod_\nu F_\nu^{m_\nu}\) with \(b\) a nonzero integer and the \(F_\nu\) distinct primitive integral irreducibles of positive degree, chosen up to sign. If some \(m_\nu=d\), then \(P=bF_\nu^d\) and \(F_\nu\) is linear. For all sufficiently large \(n\), Bertrand's postulate gives a prime \(n/2<p\le n\) avoiding \(bs\). The two sides of the equation have valuations at \(p\) respectively divisible by \(d\) and equal to one. Henceforth \(m_\nu\le d-1\) for every \(\nu\).

Choose a fixed prime \(p\) avoiding \(bs\), the leading coefficients and discriminants of the \(F_\nu\), and their pairwise resultants. This excludes only finitely many primes. Put \(e=v_p(N!)\), \(B=N!/p^e\) and \(L=\log(N!)\). For \(N\ge p\), choose one witness \(x_i\) at each of \(K\) solution indices in \([N,N+H]\), where \(0\le H\le N\). Distinct indices have distinct witnesses since their factorials differ. If \(K>0\), at least \(r\ge K/d\) witnesses have the same residue modulo \(p\), since \(P\) has at most \(d\) roots modulo \(p\). Exactly one factor \(F_\nu\) vanishes at this residue and its derivative there is a unit. Write \(m=m_\nu\). On these \(r\) witnesses \(p^{\lceil e/m\rceil}\mid F_\nu(x_i)\). The quotient \((F_\nu(x_i)-F_\nu(x_j))/(x_i-x_j)\) is congruent to \(F_\nu'(x_i)\) modulo \(p\). Thus \(p^{\lceil e/m\rceil}\mid x_i-x_j\) for each distinct pair.

Put \(A=\binom r2\), \(T=\sum_{j=0}^{r-1}\lfloor j/d\rfloor\), \(a=\operatorname{lc}(P)\), and \(V=\prod_{i<j}(x_j-x_i)\ne0\), after numbering the selected witnesses. The basis polynomials \(T_0(Z),\ldots,T_{r-1}(Z)\), where \(T_j(Z)=Z^{j\bmod d}P(Z)^{\lfloor j/d\rfloor}\), have degrees \(j\) and leading coefficients \(a^{\lfloor j/d\rfloor}\). The triangular change of columns from the monomials gives
\[
 \det(T_j(x_i))=a^T V .
\]
Column \(j\) is divisible by \(B^{\lfloor j/d\rfloor}\) since \(B\mid P(x_i)=s\,n_i!\). Also \(p^{A\lceil e/m\rceil}\mid V\). Because \(p\) and \(B\) are coprime, \(B^T p^{A\lceil e/m\rceil}\mid a^T V\). Taking logarithms of this nonzero determinant gives
\[
 \log|V|\ \ge\ T(\log B-\log|a|)+(A/m)e\log p .
\]
Here \(0\le A/d-T=\sum_{j<r}(j\bmod d)/d\le r(d-1)/d\). Using \(0\le\log B\le L\) and \(T\le A/d\) gives
\[
 \log|V|\ \ge\ \frac{A}{d}L
   +A(1/m-1/d)e\log p-\frac{d-1}{d}rL-\frac{A}{d}\log|a|.
\]

Polynomial growth gives \(|x_i|\le C_{P,s}(n_i!)^{1/d}\) for either sign of \(x_i\). Thus
\[
 \log|V|\le \frac A d \bigl(L+H\log(2N)\bigr)+O_{P,s}(A).
\]
Since \(e\ge\lfloor N/p\rfloor\) and \(1/m-1/d\ge1/(d(d-1))\), the extra term in the lower bound is at least a fixed positive multiple of \(AN\) for large \(N\). Choose \(c>0\) small enough that for \(H\le cN/\log N\) this term absorbs the \(AH\log(2N)/d\) and \(O_{P,s}(A)\) errors with half its size to spare. Comparison yields \(AN\ll_{P,s}rL\). It follows that \(r\ll_{P,s}\log N\), including \(r=1\), and \(K\le dr\). Each \([Y,2Y)\) is covered by \(O_{P,s}(\log Y)\) such intervals, since the permitted length there is at least \(cY/\log(2Y)\). Summing \(O_{P,s}((\log Y)^2)\) over dyadic \(Y\le X\) proves the assertion.

For comparison, the published power-saving estimate for fixed integer \(P,s\) has exponent \(33/34\), with the refinement \(12\sqrt2-16+\varepsilon\). [H. M. Bui, K. Pratt and A. Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, Advances in Mathematics 422 (2023), 109021, Theorem 1.1 and Remark 1.4](https://doi.org/10.1016/j.aim.2023.109021)

**Lean:** [`Brocard.PolynomialCount.rational_coefficients_count`](../lean/Brocard/Analytic/RationalCoefficients.lean) restricts the rational witnesses of C7.3 to integers and recovers both the short interval and the cubic bound with \(\log(2X)\).
