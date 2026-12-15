# An integer-valued approximation and a polynomial-time algorithm for each even length

**PRO-12. Unconditional.** For any even $k\ge6$ write

$$
F(X)=1+\prod_{i=0}^{k-1}(X+i),\qquad m=k/2 .
$$

There is a deterministic algorithm, polynomial in the numerical parameter $k$ in bit operations, that returns **every** positive integer $a$ for which $F(a)$ is a square. The algorithm needs only $O(k^{4/3})$ candidate starts, counting individually tested starts and the distinct integer roots of a single auxiliary polynomial. In particular the number of such starts is $O(k^{4/3})$. The size parameter is $k$, not its binary length.

The previous [H3.40](../../branches/H-higher-order-laurent.md) gave a prefix of $32k^2$ plus the roots of a polynomial of degree $O(k\log k)$ by an effective pigeonhole construction. The gain here comes from allowing rational polynomial coefficients at **odd** primes. Both polynomials in the approximation still take integer values on the integers. Their joint divisibility conditions cost less than the denominators gain. This is separate from the [dyadic fixed-divisor theorem](2026-12-12-dyadic.md).

This bound has large constants. It gives a complexity guarantee for a whole family, without a practical timing prediction. It neither rules out all roots nor removes the need to examine $a=1$, the factorial case.

## 1. Laurent series and a lattice of multipliers

Set $R=2k$. We use the positive square root at infinity

$$
Y(X)=\sqrt{F(X)}=X^m\sum_{j\ge0}c_j X^{-j},\qquad c_0=1 .
$$

On $|u|\le1/R$ the polynomial $u^kF(1/u)=\prod_i(1+iu)+u^k$ has no zero. The product has modulus at least $2^{-k}$, greater than $|u|^k$. Its square root normalized at zero is analytic on a neighborhood of that disk and has modulus at most $2^k$. Cauchy's estimate gives $|c_j|\le 2^k R^j$. The denominator of $c_j$ divides $4^j$ by expanding the formal binomial series about 1. Indeed the coefficient of order $h\ge1$ in the binomial series for the square root is $(-1)^{h-1}\binom{2h-2}{h-1}/(h 2^{2h-1})$, and the numerator divided by $h$ is the difference of two adjacent binomial coefficients. Only $h\le j$ occurs.

Choose integers $d\ge1$, $N=d+1$, $A\ge2R$. Put

$$
C=4^{m+d},\qquad L=C2^kR^m .
$$

For rational $q(X)=\sum_{i=0}^d q_i X^i$ let

$$
M=Cq,\qquad V(q)=[CqY] _ {\ge0},\quad
 L_j(q)=[X^{-j}]CqY=C\sum_{i=0}^d q_i c_{m+i+j}\quad(j\ge1).
$$

Brackets with subscript $\ge0$ retain the polynomial part. For integral $q$, $V(q)$ has integer coefficients because it uses only $c_0,\ldots,c_{m+d}$. In general the coefficient of $q_i$ in $L_j$ has modulus at most $L R^{i+j}$.

For every odd prime $p\le N/2$ take $s_p=\lfloor N/(2p)\rfloor$, and let $D=\prod p^{s_p}$. Define the rational lattice $\mathcal L$ by

$$
q=g/D,\quad g\in\mathbb Z[X],\quad \deg g\le d,\qquad
 g(a)\equiv V(g)(a)\equiv0\bmod D\quad\text{for all integers }a .
$$

It contains $\mathbb Z^N$ in coefficient coordinates. Both $M$ and $V(q)$ take integer values everywhere on $\mathbb Z$ for $q\in\mathcal L$.

**Index gain.** Set

$$
I=\prod_{3\le p\le N/2}p^{s_p N-p s_p(s_p+1)}
$$

where this and subsequent $p$-products are over primes. Then

$$
[\mathcal L:\mathbb Z^N]\ge I,\qquad
 \log I\ge\tfrac14 N^2\log N-O(N^2). \tag{1}
$$

To see this, reduce integer polynomials modulo $p^s$ as *functions*. Expand each polynomial in the monic falling factorials $X(X-1)\cdots(X-j+1)$, including 1. The expansion has integer coefficients. Each basis polynomial is divisible at integer arguments by $j!$, hence by $p^{\lfloor j/p\rfloor}$. At any degree the number of possible functions is at most

$$
p^{\sum_{j\ge0}\max(0,s-\lfloor j/p\rfloor)}
   =p^{p s(s+1)/2}.
$$

Thus the image of the linear map $g\mapsto(g,V(g))$ into pairs of such functions has size at most $p^{p s(s+1)}$, while the coefficient domain has $p^{sN}$ elements. The kernel lower bound multiplies by the Chinese remainder theorem. Distinct elements of the kernel modulo $D$ give the corresponding cosets of $\mathbb Z^N$. This proves the index bound.

For each prime the exponent is at least $N^2/(4p)-N$ by completing the square and using $p\le N/2$. For the estimate use $\sum_{p\le x}\log p=O(x)$ from the central binomial coefficients on dyadic intervals, and $\sum_{p\le x}(\log p)/p\ge\log x-O(1)$ from
$\log(\lfloor x\rfloor!)\le x\sum_{p\le x}\log p/(p-1)$ and convergence of $\sum_p(\log p)/(p(p-1))$. Omitting 2 costs a constant inside the last prime sum.

## 2. One short vector for the entire tail

Write $T=A/R\ge2$ and $H=T^d/(8NL)$. Embed $\mathcal L$ by the injective rational linear map

$$
\Phi(q)=\left( (q_i R^i/H) _ {0\le i\le d},
                     (4d\thinspace L_j(q)/A^j) _ {1\le j\le d}\right). \tag{2}
$$

If $\Vert\Phi(q)\Vert_2<1$ then at every real $x\ge A$ we have

$$
\begin{aligned}
 |M(x)Y(x)-V(q)(x)|
 &\le\sum_{j=1}^d |L_j(q)|x^{-j}+\sum_{j>d}NLH(R/x)^j\\
 &\le\tfrac14+\frac{NLH\thinspace T^{-d}}{T-1}\le\tfrac38 .
 \end{aligned}
$$

In particular at an integer square this difference is an integer of absolute value below 1. It must vanish, even if $M(x)=0$. Thus every such start is a root of

$$
E=V(q)^2-M^2 F,\qquad \deg E\le m+d-1, \tag{3}
$$

where the degree bound follows by factoring the difference of squares and using that $MY-V(q)$ has only negative powers at infinity.

For nonzero $q$, $E$ cannot vanish identically. Otherwise $F$ would be a rational-function square and hence a polynomial square in $\mathbb Q[X]$. For a monic square root $W$, the degree $m$ monic factors $W-1$ and $W+1$ split the distinct linear factors of $\prod_i(X+i)$. At $X=0$ the nonvanishing factor would have absolute value 2 and also be a product of $m$ distinct positive integers, at least $m!>2$.

**Covolume.** In its $N$-dimensional span, $\Phi(\mathcal L)$ has covolume at most

$$
U=2^N N^{N/2}\ I^{-1}\ R^{dN/2} H^{-N}\ T^{d(d-1)/2}. \tag{4}
$$

Indeed, the input lattice contributes at most $1/I$. Factor $R^i/H$ out of column $i$ of the matrix of (2). The top block becomes the identity, and the entries in lower row $j$ are bounded by $4dLH T^{-j}\le T^{d-j}$. Factor these latter bounds from the respective rows. Every remaining $N$-row minor has absolute determinant at most $N^{N/2}$ by Hadamard. Since the row factors are at least 1, each original minor costs at most their full product in addition to the column factors. There are fewer than $2^{2N}$ minors. Taking the square root of the sum of their squares proves (4) by Cauchy–Binet.

We use the sufficient condition

$$
(2^{d+1}\sqrt N)^N U<1. \tag{5}
$$

A cube of side $2U^{1/N}$ in orthonormal coordinates on the span has volume greater than the covolume. Project onto a fundamental parallelepiped by lattice translations. Two points have the same projection, hence there is a nonzero lattice vector of length at most $2\sqrt N U^{1/N}$. The factor $2^d$ left in (5) pays for finding such a vector up to the approximation factor in §3.

Set $A=d$ and try successive doublings of $d$ starting at $2R$ until (5) holds. This is a rational test after squaring. For $d\ge2R$ the logarithm of its left side is at most

$$
\tfrac{dN}{2}\log(R^2/A)-\tfrac{N^2}{4}\log N
        +O(d^2+dk\log k). \tag{6}
$$

In fact the two $T$ exponents from (4) and $H^{-N}$ sum to $-d(d+3)/2\le-dN/2$, and $N\log L=O(d^2+dk\log k)$. At $d\asymp c k^{4/3}$ with $d\ge c k^{4/3}$, division by $d^2$ leaves at most $\log 2-\tfrac34\log c+O(1)+o(1)$ as $k$ grows. The constant in $O(1)$ is absolute. A sufficiently large fixed $c$ makes this negative. For each fixed $k$ the test also eventually succeeds since the negative $d^2\log d$ term dominates. Thus the first successful $d$ is $O(k^{4/3})$ without a need to know the asymptotic constants.

## 3. Construction in polynomial time

The following details justify a bit-complexity statement, including how to find a lattice basis and how to handle the rectangular embedding. Polynomial time throughout means in $k$ and $d$. It is enough to work at polynomially many bits.

1. Form the series coefficients through $m+2d$ by successive comparison of squares. Their sizes and denominators are bounded in §1. The integers $D,C$ have polynomial bit length and the primes needed for $D$ are found by trial division.
2. To enforce the congruences defining $\mathcal L$, it suffices to test $a=0,\ldots,m+d$. Finite differences give the expansion of each polynomial in the integer-valued basis $\binom Xj$, so divisibility at these points implies it at every integer. Starting with the standard basis of the integral coefficient lattice for $g$, impose each value congruence one prime power at a time, in layers $p^u$, $u=1,\ldots,s_p$. At layer $u$ the linear form already takes values divisible by $p^{u-1}$ on the current basis. Divide these values by $p^{u-1}$ and reduce modulo $p$. If the row is nonzero choose a pivot column. Subtract a multiple from 0 to $p-1$ of this column from each other column to kill its entry, then multiply the pivot column by $p$. This gives a basis of the kernel because the pivot coefficient must now be divisible by $p$ in the intermediate basis. Each step increases the maximum entry bit length by $O(\log p)$ at most, and there are polynomially many steps. Divide the final columns by $D$.
3. Apply (2) to this basis and clear all denominators by a common positive integer $J$. Denote the resulting $(2d+1)\times N$ integer matrix by $B$. All bit lengths remain polynomial, including for a product of the denominators. Complete it to a square integer matrix by adjoining $K_0 e_i$ for the last $d$ coordinate vectors, where $K_0=2J\prod_{i=1}^{N}(1+\Vert B_i\Vert_1)$ and $B_i$ are its original columns. The top block of $B$ is nonsingular. Any vector of the completed lattice outside the original span has length at least $2J$. Indeed, it is an original lattice vector plus $K_0 w$ for an integral $w$ independent of the original columns. The volume with $w$ appended to those columns is at least 1 by an integer minor. Dividing by the original volume bounds the perpendicular distance from below, proving the assertion after multiplication by $K_0$. Vectors in the span use no added columns.
4. Apply the Lenstra–Lenstra–Lovász algorithm to this full-rank integer basis. By [Propositions (1.11) and (1.26)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=4), the first reduced vector is nonzero and at most $2^d$ times the length of any nonzero vector, and the reduction takes polynomial bit complexity. By (5) and the cube argument it has length less than $J$. Consequently it lies in the original span. Divide by $J$ and read $q$ from the first $N$ coordinates to obtain the required vector in (2).
5. Clear denominators in (3), take the primitive part and factor over $\mathbb Q$ by [Theorem (3.6) of the same paper](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=18) if the degree is positive. Keep integer roots at least $A$ from the linear factors. Test each and also $1,\ldots,A-1$ by direct multiplication and integer square root. The root bit lengths are polynomial by the rational root theorem after removing any power of $X$. There are at most $A-1+m+d-1$ candidates. This proves the claimed complexity and count.

A. K. Lenstra, H. W. Lenstra Jr. and L. Lovász (1982), [Factoring polynomials with rational coefficients](https://doi.org/10.1007/BF01457454), *Mathematische Annalen* 261, 515–534. The reduction and factoring results are used for their worst-case guarantees. No experimental basis selection is needed in the proof.
