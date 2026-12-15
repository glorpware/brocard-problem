# A gap bound from odd residue multiplicities

Write $P(X)=\prod_{t\in I}(X-t^2)$ for any set of $k=2u\ge2$ distinct integers $1\le t\le T$. Work over the rationals. Take the positive leading branch at infinity and put

$$
\sqrt{P(X)}=\sum_{j\ge0}f_jX^{u-j},\qquad f_0=1,\qquad
 S(X)=\sum_{j=0}^u f_jX^{u-j}.
$$

Let $r\ge1$ be least with $f_{u+r}\ne0$. Such $r$ exists since $P$ has simple roots. Then

$$
r\ll (kT\log(2k))^{1/3}.                                           \tag{1}
$$

This complements [the low-difference argument](2026-12-11-low-differences.md) and doubles its range constant. The gap estimate is a statement about all sets $I$ as above. It needs no sign or residue assumption about factorials.

## 1. What a long gap forces in odd characteristic

The polynomial $R=P-S^2$ has degree $u-r$, by factoring the difference at infinity. In particular $r\le u$, and its leading coefficient is $2f_{u+r}$. Consider the polynomial

$$
W=SP'-2S'P=SR'-2S'R,\qquad \deg W\le k-r-1.
$$

All coefficients are integral away from two, since $4^jf_j$ is integral by the binomial recursion. Fix any odd prime $r/2<p\le r$. Reduce modulo $p$. There are at most $p$ distinct roots of $P$ since they are all residues. Hence $\gcd(P,P')$ has degree at least $k-p$, including the case $P'=0$. This gcd divides $W$, so $W$ vanishes identically in this characteristic.

For $\lambda\in\mathbb F_p$ write $e_\lambda$ and $a_\lambda$ for the root multiplicities of $P$ and $S$ respectively, taking zero at nonroots. Both polynomials remain monic. At every root of $P$, comparing the coefficient of $(X-\lambda)^{e_\lambda+a_\lambda-1}$ in $W$ gives

$$
e_\lambda-2a_\lambda\equiv0\bmod p.
$$

When $e_\lambda$ is odd this integer is nonzero, hence $e_\lambda+2a_\lambda\ge p$. The sum of these budgets over the field is at most $2k$. Thus at most $2k/p$ residues $\lambda$ have odd multiplicity.

## 2. A determinant in characteristic two

Now form the single polynomial over $\mathbb F_2$

$$
A(z)=\sum_{t\in I}(z^{T+t}+z^{T-t}).
$$

Take $T$ integral, rounding down if needed. Its $2k$ exponents are distinct. Modulo $z^p-1$ it has a representative with at most $4k/p$ terms. Indeed, after a shift of the exponents by $-T$, at any nonzero residue $b$ the coefficient counts the indices $t$ with $t^2\equiv b^2\bmod p$ modulo two. At residue zero the contributions cancel in pairs.

We may take $r\ge16$, since smaller $r$ satisfy (1) with an absolute constant. Let $d=2\lceil8k/r\rceil\le2k$ and take the $d$ by $d$ determinant

$$
D(z)=\det\big[A(z^{i+j+1})\big] _ {0\le i,j<d}.
$$

It is nonzero. Write the matrix as a sum over exponents $a$ of $A$ of the outer products $z^a v_a v_a^{\mathsf T}$ with $v_a=(1,z^a,\ldots,z^{(d-1)a})^{\mathsf T}$. Expanding by multilinearity, each contributing set $a_1<\cdots<a_d$ contributes exactly

$$
z^{\sum a_i}\prod_{i<j}(z^{a_i}-z^{a_j})^2 .
$$

This follows by taking the determinant of the selected columns and then of the selected rows, each a Vandermonde determinant. Its leading exponent is $\sum_{j=1}^d(2j-1)a_j$. The unique maximum is attained by choosing the $d$ largest exponents, so cancellation in characteristic two is impossible. In particular $\deg D\le2Td^2$.

For each prime as above the matrix agrees modulo $z^p-1$ with a polynomial matrix of rank at most $d/2$ over $\mathbb F_2(z)$. Use the sparse representative of $A$ and the same outer products, since $4k/p\le8k/r\le d/2$. Expanding the determinant in columns of this matrix plus columns divisible by $z^p-1$, every surviving term must use at least $d/2$ of the latter. Thus $(z^p-1)^{d/2}$ divides $D$. For distinct odd primes the polynomials $(z^p-1)/(z-1)$ are pairwise coprime, since a common root would be one, where the value is nonzero. Consequently

$$
2Td^2\ \ge\ \deg D\ \ge\ (d/2)\sum_{r/2<p\le r}(p-1)
 \gg d r^2/\log r
$$

for large $r$ by the prime number theorem. Since $d\ll k/r$, this proves (1).

## 3. Long low-difference relations

Put $L=\log n$, $M=\log L$, take $n!\mid F$, $F>0$, and $n\le T\le n^{3/2}$. Uniformly for any nonempty square product of elements $t^2-F$, $1\le t\le T$ distinct, its size $k$ satisfies

$$
k\log T\ \ge\ \log F-O\negthinspace\left(k+(kT\log(2k))^{1/3}\log(2T)\right).   \tag{2}
$$

In particular for $\log T\sim L$ it has $k\ge(1-o(1))n$.

Indeed every factor is negative for large $n$, hence $k=2u$ and $P(F)$ is a square. The expansion at infinity gives

$$
|4^u(\sqrt{P(F)}-S(F))|\le 4^u 2^k(2T^2)^{u+1}/F
$$

as in the low-difference proof, since $\sum_j|f_j|/(2T^2)^j\le2^k$. The expression inside the absolute value is an integer. If it is nonzero this yields (2). If it is zero, the entire series after $S(F)$ vanishes. The first nonzero coefficient has modulus at least $4^{-(u+r)}$. Compare to all later terms after multiplying by $F^r$, obtaining

$$
4^{-(u+r)}\le \sum_{j>u+r}|f_j| F^{u+r-j}
 \le 2^k (2T^2)^{u+r+1}/F .
$$

This proves (2) by (1). When $k\le n$ the error in (2) is $o(nL)$ uniformly for $T\le n^{3/2}$. For $\log T\sim L$, $k>n$ already suffices and $\log F\ge (1-o(1))nL$.

It follows that the whole sequence on $1\le t\le\lfloor c n L^2/M\rfloor$ is independent in $\mathbb Q^\times/\mathbb Q^{\times 2}$ for any fixed $0<c<1/(8\log2)$ and all sufficiently large $n$, uniformly for every positive multiple $F$ of $n!$. Indeed the incidence calculation up to (1) of the low-difference proof uses only that $c$ is fixed and positive. Its more restrictive cap on $c$ is first needed when comparing to a lower bound. Thus that calculation gives $k\le(8c\log2/(1-\eta)+o(1))n$ for every fixed $0<\eta<1$, contradicting (2) on choosing $\eta$ small. The analytic input in the gap argument alone is [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3). Nothing here forces a relation at a Brown root. The theorem concerns the low end of the square differences.

As a check on the distinction between the first omitted and first nonzero terms, use $I=\lbrace1,4,7,8\rbrace$. Then $1^2+8^2=4^2+7^2=65$ and the roots are symmetric about $65/2$. After translation the monic quartic is even, so its square-root expansion has no inverse first power and its inverse second power is nonzero since the quartic is not a square. Thus $r=2$, unchanged by translating back. The assumption $r=1$ for every set would fail.
