# How often the first modulus is insufficient

**Precise link.** Write $F=n!=Ds^2$ with $D$ squarefree. Let $W'$ consist of the full odd-prime powers of $F$ for which $p\mid D$ or $(-D/p)=-1$. The [size test](B-elementary-descent.md) rules out a square upper neighbor when $4W'(W'+1)>F$ and permits direct reconstruction from the remaining squarefree candidates. The [pair argument](../docs/research/2026-12-11-exceptional-pairs.md) asks how often the size test fails on *all* indices.

### B5.38 A bound on every interval

**Plain statement:** For $X$ large, $R=(\log X)^{3/4}$, and $Z$ consecutive integers in $[X,2X)$, at most $O(Z^{3/4}\exp(CR))$ indices have $4W'(W'+1)\le F$. This also bounds the number with $\log W'\le\tfrac12\log F+C_0 nR$ for each fixed $C_0\ge0$, with constants allowed to depend on $C_0$.

**Proof idea:** In a prime band just above $\sqrt Z$, the even-valuation blocks must nearly all have the same prescribed character. Two exceptional indices a short distance apart therefore give a large sum of characters of a product of consecutive integers. The higher factorial floors change parity at most once per prime throughout the interval. Bound the mean square by spacing the unshared Fourier frequencies and splitting the single sign changes into prefixes. Complete character sums bound the two shared frequencies. Finally count nearby pairs. This improves the exceptional set in B5.22 and gives no improvement to the much smaller count of actual solutions in C10.3.

## Nearby exceptions force low zeros

Use the larger exceptional set of B5.38 with fixed $C_0$. Write $L=\log X$, $R=L^{3/4}$, $1/2\le B<1$ fixed and $\tau=1-B$. For exceptional $u<v$ with distinct squareclasses of $u!,v!$ the test at height $T$ asks that every nonreal nontrivial zero of the primitive quadratic Dirichlet $L$-function for $\sqrt{v!/u!}$ up to absolute height $T$ lie in $1-B\le\Re s\le B$. Real zeros are unrestricted.

**Precise link.** The next alternatives concern failure of the size test, whether or not a Brown solution exists. They give conditional scarcity estimates for this much larger set. See [the full argument](../docs/research/2026-12-11-bounded-zeros.md).

### B5.39 Character bias from exceptional triples and pairs

**Plain statement:** Suppose exceptional indices lie in a window of diameter $\sqrt X$ and have distinct factorial squareclasses. On the prime band $L-JR\le\log p\le L-R$ for a sufficiently large fixed $J$, a triple forces the sum of the three quotient characters weighted by $\log p/p$ to total $\gg R$. A pair alone forces this much positive bias for its character after restricting to even $\lfloor u/p\rfloor$.

**Proof idea:** Every exceptional index has only $O(R)$ bad weight on the even rows by B5.38. The primes dividing a term between indices cost $o(1)$ in this band. Elsewhere the quotient character is a product of two signs. On almost all the even rows those signs agree. For three signs the sum of the three products is always at least minus one, so even the other half of the band cannot cancel the gain.

### B5.40 One-sided prime estimate with unrestricted real zeros

**Plain statement:** Let a primitive nonprincipal quadratic character of conductor $q$ pass the zero test at $T$. For $d>D>0$, $M=2+T+D^{-1}$ and $G_D$ the centered Gaussian density of variance $2D$, the sum of $\chi(m)\Lambda(m)G_D(\log m-d)/m$ over positive integers is at most a constant times $M^2[\log(qM)(e^{-\tau d+D\tau^2}+e^{-DT^2})+e^{D-d}]$.

**Proof idea:** Use the explicit formula with two Gaussian centers at $\pm(d-D)$ and complete both squares. The transform is positive at real zeros and those terms enter with a minus sign. For the other zeros bound the transformed test separately inside and outside the height cutoff. Sum by the elementary zero count and estimate the reflected prime term in unit intervals.

### B5.41 A triple forces a violation at bounded height

**Plain statement:** For $\sqrt{\tau(1-\tau)}\le T\le\sqrt L$ put $g=\tau T^2/(T^2+\tau^2)$. Three exceptional indices of distinct classes within diameter $H=X^g e^{-CR}$ force some pair to fail at height $T$, for a sufficiently large fixed $C$. If all such pairs pass, there are at most three exceptional indices per window of diameter $H$ and $O(1+Z/H)$ in $Z$ consecutive integers.

**Proof idea:** The logarithm of each conductor is bounded by $O(HL)$. Choose the variance in B5.40 to balance the costs of low and high zeros. Integrate over the full logarithmic band, losing only $O(1+\sqrt L)$ at its endpoints. This contradicts B5.39. By A11.5 the only possible duplication is an adjacent pair ending at a square, and at most one fits in the window.

### B5.42 A close pair forces a violation at subpolynomial height

**Plain statement:** Two exceptional indices in distinct classes at distance at most $X^\tau e^{-CR}$ must fail the test at height $e^{KR}$ for suitable fixed $C,K>0$.

**Proof idea:** The parity restriction for a single pair costs up to $O(e^{JR})$ boundary points. Use a Gaussian of width comparable to $e^{-2JR}$ in B5.40, with $K=3J$. The total error near the boundaries tends to zero by counting integers, even with endpoint atoms. Integrating over the even rows now contradicts B5.39.

### B5.43 Conditional interval count under Dirichlet GRH

**Plain statement:** Assuming B3.15, two exceptional indices within $\sqrt X e^{-CR}$ of each other must be $r^2-1,r^2$. The exceptional count on $Z$ consecutive integers is $O(1+Z X^{-1/2} e^{CR})$.

**Proof idea:** Take $B=1/2$ in B5.42. The hypothesis supplies every required zero test. A11.5 identifies the duplicate class, and subdividing the interval gives the count.

## How low a fixed height can work?

Here $B,T$ are fixed with $1/2\le B<1$ and $T>0$. Keep $\tau=1-B$. The gain $g$ means the **unconditional alternative** in B5.41 with diameter $X^g e^{-CR}$ and the **conditional** count there if the relevant pairs pass the test. The next bounds concern this particular way of forcing zeros.

### B5.44 A fixed-height gain from an arctangent

**Plain statement:** For every fixed $T>0$ the gain $g=T\min(\arctan(\tau/T),\pi/4)$ is valid. In particular with $B=1/2$ and $T=1$ the exponent in the conditional count over $[X,2X)$ drops from $3/5$ to $1-\arctan(1/2)$.

**Proof idea:** Use the real part of an arctangent to suppress both zeros near the line and zeros at larger heights. Translate slightly to make the transform analytic past the boundary. The inverse kernel can change sign, so compare its rescaled density in the center and on both tails to a Gaussian. This gives a one-sided estimate strong enough to contradict the three-sign lower bound of B5.39. See [the contour argument](../docs/research/2026-12-11-arctangent.md).

### B5.45 A linear term and two arctangents

**Plain statement:** Both gains (1) and (2) in [the refinement](../docs/research/2026-12-11-arctangent-heights.md) are valid. At $B=1/2$ they give $g>0.2505,0.405,0.484$ at heights $0.256,1/2,1$ respectively.

**Proof idea:** Moving the two singularities of one arctangent inward improves the gain at low heights. A second pair of singularities farther out allows subtraction of a scaled arctangent. Verify the lower bound on each side of the forbidden rectangle by an argument formula and concavity. Apply the harmonic minimum principle outside it. A negative cubic coefficient gives exactly the central Gaussian approximation needed in B5.44.

### B5.46 A barrier for the transform criterion

**Plain statement:** For a holomorphic map of the right half-plane into itself extending analytically across zero with value zero and derivative one there, a uniform lower bound $g$ on its real part along the three far sides of $0<x\le\tau,\ |t|\le T$ satisfies $g\le T/(1+2\sum_{j\ge1}\operatorname{sech}(j\pi\tau/T))$. This criterion cannot improve the global exponent $3/4$ at $T\le1/4$.

**Proof idea:** Compare with the [harmonic function](../docs/research/2026-12-11-height-barrier.md) taking zero on the near side and one on the other three sides. Small logarithmic barriers handle the corners. The derivative at the origin has an explicit Fourier series. Fourier transformation of the hyperbolic secant gives the symmetric expression. This limits the stated criterion only.

### B5.48 A strip test approaching the square-root exponent

**Plain statement:** At $B=1/2$ and $1/2\le T\le\log L$, B5.41 holds with $g=1/K(e^{-\pi T})$ for the [rational function $K$](../docs/research/2026-12-11-strip-bound.md). At heights $1/2,1,2$ this gives respectively $g>0.41349,0.49532,0.49999$. Taking $T=(\log L)/(8\pi)$ suffices for the conditional count $O(1+ZX^{-1/2}e^{C'R})$.

**Proof idea:** Prescribe step functions on the two boundaries of a vertical strip. Compare the harmonic extensions on the center line by pairing the two signs of the height. The choice of steps cancels the linear term in $e^{-\pi T}$ in the normalizing derivative. A separate Gaussian controls the inverse transform uniformly as $T$ grows. Apply the explicit formula as in B5.40 and use the three-sign contradiction. This does not give the individual pair test of B5.42.
