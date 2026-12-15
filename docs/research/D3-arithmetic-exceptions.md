# D3.10 — Arithmetic restrictions on exceptional reciprocals

**Scope:** an unconditional consequence of the [reduced determinant
identity](D3-pade-determinant.md). No hypothesis about abc, the existence of
further Brown pairs, or the heights of the Padé polynomials is needed.

Let $1\le A<B$ be integers. Suppose $P_0,P_1,P_2\in\mathbf Z[z]$ all
have the **same exact degree** $d\ge0$, and denote their leading coefficients
by $c_0,c_1,c_2$. Use $J_0=0$, $J_1=A$, $J_2=B$ and the notation
$Q_J=\prod_{j=1}^J(1-jz)$, $f_J=Q_J^{-1/2}$ from D3.7. Define

$$
\mathcal N=8Q_B^2\thinspace\frac{W(P_0,P_1f_A,P_2f_B)}{f_A f_B}.
$$

This is a nonzero integer polynomial. Its degree and leading coefficient
are **exactly**

$$
\deg\mathcal N=3d+2B-3,\qquad
C=\operatorname{lc}(\mathcal N)
=-AB(B-A)(B!)^2c_0c_1c_2.
$$

If $m=\operatorname{ord} _ 0(P_0+P_1f_A+P_2f_B)\ge2$, the polynomial
$E=\mathcal N/z^{m-2}$ therefore has degree $3d+2B-1-m$ and leading
coefficient $C$. In particular the degree in D3.8 is exactly $2B-3$ when
the degree conditions here hold and $m=3d+2$. Neither exact component
degrees nor exact Taylor order are asserted universally by D3.8.

## Proof of the leading coefficient

For the rational expressions in the normalized derivative columns put
$e_i=d-J_i/2$ and $L_i=f_{J_i}'/f_{J_i}$. At infinity,
$L_i=-J_i/(2z)+O(z^{-2})$ and $L_i'=J_i/(2z^2)+O(z^{-3})$.
The first three entries of column $i$, starting with derivative order zero,
are consequently

$$
\begin{pmatrix}
c_i z^d+O(z^{d-1})\\
c_i e_i z^{d-1}+O(z^{d-2})\\
c_i e_i(e_i-1)z^{d-2}+O(z^{d-3})
\end{pmatrix}.
$$

This follows by substituting $P_i'+L_iP_i$ and
$P_i''+2L_iP_i'+(L_i'+L_i^2)P_i$. The formulas include cancellations
such as $e_i=0$. Adding the second row of the coefficient determinant to
the third gives a Vandermonde determinant. Its value is

$$
\prod_{i<j}(e_j-e_i)
=(-A/2)(-B/2)((A-B)/2)=-AB(B-A)/8.
$$

The three exponents are distinct. Multiplication by the leading term
$8(B!)^2z^{2B}$ of $8Q_B^2$ proves both assertions. Removing a power
of $z$ changes the degree by that power and leaves the leading coefficient
unchanged.

## Divisibility of the exceptional denominators

For each integer $n>B$ let $a_n=\operatorname{ord} _ {1/n}\mathcal N$.
Only finitely many are positive. Then

$$
\boxed{\quad \prod_{n>B} n^{a_n}\ \mid\ |C|.\quad}
$$

Indeed, the primitive integer factors $(nz-1)^{a_n}$ for distinct $n$
are relatively prime over $\mathbf Q[z]$. Their product divides
$\mathcal N$ over $\mathbf Q[z]$. It is primitive by Gauss's lemma,
so the quotient is an integer polynomial. Equivalently, its constant
coefficient is $1$ or $-1$, and coefficient recursion from the constant
term proves the integrality of the already known polynomial quotient.
Comparing leading coefficients proves the divisibility, with multiplicities.
No pairwise coprimality of the **integers** $n$ is required.

This gives two tests for a proposed exceptional set:

* A prime $p>B$ dividing an exceptional integer $n$ must divide at least
  one of $c_0,c_1,c_2$. More precisely
  $\sum_{n>B}a_n v_p(n)\le\sum_{i=0}^2 v_p(c_i)$ for such $p$.
* The total multiplicity is at most
  $\lfloor\log|C|/\log(B+1)\rfloor$. When $m\ge2$ it is also bounded by
  $3d+2B-1-m$; take the smaller of these two bounds. Replacing $B+1$
  in the logarithmic denominator by $X>B$ gives the bound for $n\ge X$.

These are restrictions on zeros of the **selected determinant**, not
exclusions of Brocard solutions. They apply to $\Delta_B(1/n)$ for $n>B$
and to $\Delta_M(1/n)$ for $n>M\ge B$. For $B<n\le M$ the extra
factor $(Q_M/Q_B)^3$ can vanish automatically. The origin is not one
of the evaluation points. The leading-coefficient argument relies on equal
degrees; with unequal degrees the exponents can coincide, and cancellation
must be checked again.

In the [70 exact configurations](../data/D3-pade-certificates.json) all
three degrees equal the specified $d$ and the form has order exactly
$3d+2$. Thus the observed residual degree $2B-3$ has a structural explanation.
Attaining this degree need not produce any integer reciprocal zero: all
70 examples have none. An unrestricted height estimate for the coefficients
$c_i$ remains a separate issue.
