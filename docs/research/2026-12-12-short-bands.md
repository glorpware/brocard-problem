# Nearly linear candidate lists for consecutive products

**PRO-12. Unconditional.** For even $k\ge6$ the positive starts at which

$$
F(X)=1+\prod_{i=0}^{k-1}(X+i)
$$

is a square can all be found in time polynomial in $k$, using

$$
O\left(k\left(\frac{\log k}{\log\log k}\right)^2\right) \tag{1}
$$

candidate starts as $k\to\infty$. This counts the individually tested prefix and all distinct positive integer roots used as candidates, before final checking. The exponent in the polynomial running time is **not** asserted to be near one. The counting assertion also bounds the number of positive integral solutions with positive square root.

The [single-tail argument](2026-12-12-integer-valued.md) kept the nonnegative part of one Laurent expansion exact, making the error tend to zero all the way to infinity. On a bounded band it can have a small polynomial part. We choose the two integer-valued polynomials $V$ and $M$ independently before approximating. This yields substantially more choices of coefficients.

## 1. One band

Let $m=k/2$, $R=2k$, $Y=\sqrt F$ and $c_j$ be as in §1 of the single-tail argument. On $A\le x\le B$ with integers $2R\le A<B$, put $T=A/R$, $W=B/A$. Choose an integer $d\ge k$, and put

$$
D=d+1,\qquad n=m+d+1,\qquad N=n+D,\qquad
 L=2^kR^m,\qquad H=T^d/(8DL).
$$

Use all pairs $(V,M)$ of rational polynomials of degrees at most $m+d,d$, respectively, each taking integer values at all integers. Finite differences give the basis $\binom Xj$ for each of the two integer modules. In monomial coordinates the product lattice has covolume

$$
1/(G_nG_D),\qquad G_b=\prod_{j=0}^{b-1}j! .
$$

Write $U_j=[X^j\rbrack(V-MY)$ and $L_j=[X^{-j}]MY$ for the indices in the following rational linear embedding, with $M_i=[X^i]M$:

$$
\Psi(V,M)=
 \left(
 (4nB^j U_j) _ {0\le j<n},\space
 (R^i M_i/H) _ {0\le i<D},\space
 (4dL_j/A^j) _ {1\le j\le d}
 \right). \tag{2}
$$

A vector of length below one gives $|V(x)-M(x)Y(x)|\le 1/4+1/4+1/8<1$ throughout the band. The first term bounds the polynomial part and the second the first $d$ negative powers. The rest is at most

$$
DLH\sum_{j>d} T^{-j}=1/(8(T-1))
$$

by $|c_j|\le2^kR^j$. At any positive integer square in the band we have $V(x)=M(x)Y(x)$. For a nonzero vector, $E=V^2-M^2F$ is a nonzero rational polynomial of degree at most $2(m+d)$, since $F$ is not a rational-function square. This also covers $M=0$. Every candidate required for this band is among the integer roots of $E$.

## 2. A volume test with polynomial-time construction

The real input change $(V,M)\mapsto(V-[MY] _ {\ge0},M)$ has determinant 1. The first block in (2) then acts on separate coordinates from the last two blocks. Their images are orthogonal. Computing the first determinant directly and repeating the bound (4) of the single-tail argument on the last two blocks gives the covolume bound

$$
\mathcal U=
 \frac{(4n)^n B^{n(n-1)/2}}{G_nG_D}\thinspace
 2^D D^{D/2} R^{dD/2} H^{-D} T^{d(d-1)/2}.
 \tag{3}
$$

In the last two blocks, after factoring $R^i/H$ from column $i$, row $j$ of the bottom block has entries at most $4dLH T^{-j}\le T^{d-j}$. This explains why the growing dimension of the first block requires no extra minor factor.

The following test suffices, and can be evaluated by exact integer comparisons after squaring:

$$
(2^{N+d}\cdot2\sqrt N)^N\mathcal U<1. \tag{4}
$$

As in [the constructive proof, §3](2026-12-12-integer-valued.md#3-construction-in-polynomial-time), a cube in the span supplies a nonzero vector of length at most $2\sqrt N\mathcal U^{1/N}$. The first $N$ rows are nonsingular, so the same denominator clearing and completion by large multiples of the remaining coordinate vectors work. Lenstra–Lenstra–Lovász reduction in dimension $N+d$ loses a factor at most $2^{(N+d-1)/2}$ in length. Thus (4) gives a vector of length less than one in the original span and lattice after undoing the scale. All matrix entries have bit length polynomial in $k,d,\log B$, from the series bounds, the explicit binomial bases and the displayed scaling factors. The rational polynomial $E$ can be factored and its integer roots checked in polynomial time as there.

## 3. Covering the starts

Test $1\le a<2R$ directly. Use consecutive bands $[A,B)$ from $2R$ to $R^2$, with $B=\min(R^2,wA)$ where $w$ is the binary digit length of $k$. For each band independently start at $d=k$ and double until (4) holds. The bound on a closed interval applies to this half-open interval.

Here is the size of the first successful degree. From elementary integral comparison,

$$
\log G_b=\tfrac12 b^2\log b+O(b^2)
$$

by summing $\log(j!)=j\log j+O(j)$. On these bands, the logarithm of the left side in (4) is at most

$$
d^2\left(\log(R/d)+\tfrac12\log W\right)
       +O(d^2+kd\log k). \tag{5}
$$

In detail, the factorials subtract at least $d^2\log d-O(d^2)$ since $n,D\ge d$. The positive powers of $B$ cost $\tfrac12 d^2\log B+O(kd\log k)$ since $B\le R^2$ and $d\ge k$. The last three factors in (3) contribute at most $\tfrac12d^2\log(R^2/A)+O(kd\log k+d^2)$ after inserting $H$. All remaining factors including the reduction loss cost $O(d^2)$. The constants are absolute.

Now let $f(k)=\log k/\log\log k$. For
$c k f(k)\le d\le 2c k f(k)$ with $c$ a sufficiently large fixed constant,

$$
\log(R/d)+\tfrac12\log W
 \le-\tfrac12\log\log k+\log\log\log k+O(1).
$$

The positive error in (5) divided by $d^2$ is at most $C(1+c^{-1}\log\log k)$ for an absolute $C$. Choose $c>4C$ and take $k$ large enough. This makes (5) negative. For each fixed $k$ the test terminates as well by the $-d^2\log d$ term. Thus each band costs $O(k f(k))$ candidates. There are $O(f(k))$ bands since the ratio of the terminal and initial cutoffs is $R/2$ and $\log w\sim\log\log k$.

Finally take $A=R^2$ in the single-tail test (5) of that paper, **independently** of its multiplier degree. Start at $d=k$ and double $d$ with $A$ fixed. The derivation of its bound (6) only uses $A\ge2R$ through that estimate. Now $\log(R^2/A)=0$, giving

$$
-\tfrac14(d+1)^2\log(d+1)+O(d^2+dk\log k).
$$

Hence $d=O(k)$ suffices, by the same doubling argument. All remaining starts are checked via the positive integer roots of that single-tail polynomial, at most $m+d-1$. This proves (1).

## 4. Limits

Taking a nonzero polynomial alone gives no uniform exclusion of its integer roots. Conversely the additional freedom of $V$ is legitimate precisely because $B$ is finite. Letting $B$ grow without controlling $B/A$ invalidates (5) as a useful negative estimate. All three ranges are necessary in the method as given. The known square at $k=6,a=2$ belongs to the direct prefix, and the identity at $k=4$ violates the nonsquare input. The first start is in the direct prefix for every $k$, so an exclusion of all large Brown indices has not been obtained.

This is an existence and worst-case complexity proof. It makes no claim that the resulting matrices have been reduced in practice. For the algorithmic inputs see A. K. Lenstra, H. W. Lenstra Jr. and L. Lovász (1982), [Factoring polynomials with rational coefficients](https://doi.org/10.1007/BF01457454), *Mathematische Annalen* 261, 515–534, Propositions (1.11), (1.26) and Theorem (3.6), used in the linked construction.
