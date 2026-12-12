# W4 · A weighted bound for returns of one geodesic

**Precise link.** Put $N_n=n!/4$, $F_n=n!$ for $n\ge4$. For each $n$ take the oriented semicircle joining $\pm\sqrt{F_n}$ and its unit tangent on the modular surface. Denote the least positive period by $\ell_n$. Write $\gamma$ for Euler's constant. [Full proofs](../docs/research/2026-12-11-spectral-periods.md).

### W4.18 The primitive return and its excursion

**Plain statement:** $\ell_n=2\operatorname{arsinh}(c\sqrt{F_n})$ for the least positive integer $c$ with $1+F_nc^2$ square, and $c=1$ exactly at a Brown index. Along any unbounded sequence of Brown indices the period contains a cusp excursion above any fixed height $Y>1$ whose complement has length $2\log Y+o(1)$.

**Proof idea:** A matrix fixing both endpoints has equal diagonal entries $a$ and off-diagonal entries $F_nc,c$ with determinant one. Pell approximation gives a nontrivial translation and its eigenvalues determine the length. The least positive one generates all periods by division with remainder, in the order of discriminant $4F_n$. Parametrizing the lifted semicircle gives the excursion length. Thus an average over a discriminant packet need not settle this question about one orbit.

### W4.19 Projection and adjacency bound for a weighted code

**Plain statement:** Consider sign vectors in a set $C$ with positive weights $w_p$ of sum $W$ and off-diagonal weighted inner products at most $D<W$. Suppose that on a subset of coordinates, every vector after multiplication by $\sqrt{w_p}$ has projection at least $\sqrt A$ on a common unit direction. If $\mathcal B$ is a nonempty family of subsets of the remaining coordinates with induced cube adjacency eigenvalue $\lambda$ (the greatest, using edge weight $w_p$ for changing coordinate $p$), then $(A+\lambda-D)|C|\le(W-D)|\mathcal B|$.

**Proof idea:** Use a nonnegative principal eigenvector as coefficients of a multilinear polynomial on the remaining signs. The square of this polynomial has nonnegative coefficients, as does its product with the weighted coordinate sum minus $\lambda$. Summing each monomial over pairs of rows gives a square. The common projection adds $A$, and the orthogonal remainder contributes nonnegatively. Bound the diagonal by Cauchy–Schwarz.

### W4.20 A choice of restrictions and spectral bands

**Plain statement:** For $w_p=v_p(N_n)\log p/n$ and $Y\to\infty$ with $Y\le n^{1-\xi}$, $\xi>0$ fixed, one may restrict a nonempty code to obtain $A+\lambda\ge\log Y-\gamma+J+o(1)$ at total cost at most $\exp((E+o(1))Y/\log Y)$. Here cost is the ratio of original to retained size times $|\mathcal B|$, and the fixed constants in §4 of the proof satisfy $E e^{-J}<0.612$.

**Proof idea:** Fix a prefix and retain rows differing from a target in specified numbers of places on two bands. A random target and the weight variance of a uniform sample show that one choice works with the stated entropy cost. In the other bands use subsets whose sizes are near a specified fraction. The Rayleigh quotient of a truncated product vector gives their eigenvalue contribution. Add the gains and multiply the costs using disjoint bands. The displayed table and rational enclosures in §4 give the constant.

For fixed real $b,\nu$ set $B(n)=\log\log n+\nu\log\log\log n+b$ for large $n$. Use any fixed finite positive caps at smaller indices. Let $D(X)$ count the distinct reduced fractions $u/v$ of positive integers $u<v$ with some $4\le n\le X$ satisfying $N_n\mid uv$ and $(uv/N_n)(v-u)^2$ at most the cap.

### W4.21 Combined height and gap bound

**Plain statement:** At cap $\exp(nB(n))$ the upper limit of $\log(1+D(X))/(\log X(\log\log X)^{\nu-1})$ is at most $0.612 e^{\gamma+b}$. At cap $N_n^\theta$, $0<\theta<1$ fixed, the upper limit of $\log(1+D(X))/(X^\theta/\log X)$ is at most $0.612 e^{\gamma-\theta}/\theta$.

**Proof idea:** In a short interval of indices give each fraction a sign for every full prime power at its lower endpoint. The product of agreeing powers divides a nonzero cross difference. Grouping by the gap prevents a large height in one row combining with a large gap in another. This bounds every off-diagonal inner product in the group. Apply W4.19–20 with the cutoff just large enough to gain a positive margin, then sum the windows.

### W4.22 Counts of splits, square multipliers and primitive periods

**Plain statement:** Both W4.21 bounds apply to coprime splits $uv=N_n$ with squared gap under the cap, to distinct integers $m>1$ with $m^2-1=Qn!$ for a positive integer $Q$ under the cap, and to such pairs $(n,m)$ restricted to square $Q$ or to $(Q,n!)=1$. They apply also to the count of $n$ with $\ell_n\le\log(4n!)+\log(\text{cap})$.

**Proof idea:** A reduced split gives its index, and a multiplier gives the consecutive pair $(m-1)/2,(m+1)/2$. For square multipliers at indices at least two apart the intervening product would be square, excluded by Erdős–Selfridge. For multipliers coprime to the factorial the earlier one would be even. Thus multiplicity in either class is at most two. Apply W4.18 and $\ell_n\ge\log(4F_nc^2)$ to the least period.
