# Two further consequences of the counting proof

These refinements use the proofs in `C-brown-index-count-r3.md` and
`C-polynomial-factorial-count-r3.md`. They have a separate mathematical review
record. All logarithms are natural, and no conjectural hypothesis is used.

### C5.48 A two-prime leading constant for the Brown count

Plain statement: Put \(c=\log2+\tfrac12\log3\). Then
\[
 B(X)\le\frac{8}{3c^2}(\log X)^3+O((\log X)^2).
\]
This is an improvement of the coefficient obtained by using only the
dyadic coordinate. It is not a claim that this coefficient is optimal.

Proof idea: Keep the signed representatives and the common modulus
\(T=N!/4\) from C5.42, including its broader range \(0\le H\le N\).
All signs at 2 agree. Partition the rows according to their sign at 3.
In each of the two classes both coordinates are aligned, so the squared
norm lower bound is \(K_t^2(w_2+w_3)\), where
\[
 w_2=(\log2)N+O(\log N),\qquad
 w_3=v_3(N!)\log3=\tfrac12(\log3)N+O(\log N).
\]
The error bound \(E=H\log(2N)+4\log2\) still holds for every pair
within a class. No new sign flip is performed. C5.41 therefore gives
\[
 K_t\le\frac{M-E}{w_2+w_3-E}
\]
for a nonempty class when the denominator is positive; an empty class
contributes zero. For fixed \(0<\theta<c\), use integer adaptive blocks
with \(H=\lfloor\theta N/\log N\rfloor\). On every sufficiently large
block, \(M=N\log N-N+O(\log N)\),
\(w_2+w_3=cN+O(\log N)\), and
\(E=\theta N+O_\theta(N/\log N)\). Thus the total over both classes is
\[
 K\le\frac{2\log N}{c-\theta}+O_\theta(1).
\]
For consecutive block starts \(N'=N+H+1\),
\[
 (\log N')^3-(\log N)^3=3\theta\log N+O_\theta(1),
 \qquad
 (\log N')^2-(\log N)^2=2\theta+O_\theta(1/\log N).
\]
Exactly as in C5.43, there are \(O_\theta((\log X)^2)\) complete
blocks, the cubic potential telescopes, and the final truncated block costs
\(O_\theta(\log X)\). The leading coefficient is
\(2/[3\theta(c-\theta)]\). Choosing \(\theta=c/2\) gives the assertion.
All indices below the fixed starting threshold are absorbed in the error.

### C5.49 Eventual exclusion when every root is multiple

Plain statement: Let \(P\in\mathbb Z[X]\) be nonconstant, with no simple
root over \(\mathbb C\), and let \(s\ne0\) be a fixed integer. There are
only finitely many solution indices of \(P(x)=s n!\), \(x\in\mathbb Z\).
The multiplicities need not have a common divisor greater than one.

Proof idea: In characteristic zero, factor
\(P=c\prod_\nu F_\nu^{e_\nu}\) over primitive irreducible integral
polynomials. Every \(e_\nu\ge2\) by hypothesis. Let \(F=\prod_\nu F_\nu\).
Beyond a fixed threshold, a Bertrand prime \(p\in(n/2,n]\) avoids
\(cs\operatorname{lc}(F)\operatorname{disc}(F)\). Its factorial
valuation is one. The reductions of the factors are squarefree and pairwise
coprime at this good prime. If \(p\mid P(x)\), exactly one factor
\(F_\nu(x)\) is divisible by \(p\); consequently
\[
 v_p(P(x))=e_\nu v_p(F_\nu(x))\ge2.
\]
If no factor is divisible by \(p\), that valuation is zero. Neither case
equals \(v_p(s n!)=1\), a contradiction. The prime can avoid the fixed
finite set because \(p>n/2\) tends to infinity.

For example \(X^2(X-1)^3\) is not a scalar perfect power, but its
two root multiplicities are both at least two, so this argument applies.
The converse is not asserted: having a simple root is necessary for an
unbounded sequence of solution indices, and is not sufficient for one.

**Lean:** [`Brocard.PolynomialCount.multiple_root_exclusion`](../lean/Brocard/Analytic/MultipleRootExclusion.lean) shows every hit has \(n<2\max(|s|,|\operatorname{lc}(P)|)\). A prime off the leading coefficient dividing one value exactly once detects a nonconstant irreducible factor of multiplicity one. Gauss’s lemma and separability then give a simple complex root. No estimate for the discriminant is needed.
