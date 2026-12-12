# How often the first modulus is insufficient

**Precise link.** Write $F=n!=Ds^2$ with $D$ squarefree. Let $W'$ consist of the full odd-prime powers of $F$ for which $p\mid D$ or $(-D/p)=-1$. The [size test](B-elementary-descent.md) rules out a square upper neighbor when $4W'(W'+1)>F$ and permits direct reconstruction from the remaining squarefree candidates. The [pair argument](../docs/research/2026-12-11-exceptional-pairs.md) asks how often the size test fails on *all* indices.

### B5.38 A bound on every interval

**Plain statement:** For $X$ large, $R=(\log X)^{3/4}$, and $Z$ consecutive integers in $[X,2X)$, at most $O(Z^{3/4}\exp(CR))$ indices have $4W'(W'+1)\le F$. This also bounds the number with $\log W'\le\tfrac12\log F+C_0 nR$ for each fixed $C_0\ge0$, with constants allowed to depend on $C_0$.

**Proof idea:** In a prime band just above $\sqrt Z$, the even-valuation blocks must nearly all have the same prescribed character. Two exceptional indices a short distance apart therefore give a large sum of characters of a product of consecutive integers. The higher factorial floors change parity at most once per prime throughout the interval. Bound the mean square by spacing the unshared Fourier frequencies and splitting the single sign changes into prefixes. Complete character sums bound the two shared frequencies. Finally count nearby pairs. This improves the exceptional set in B5.22 and gives no improvement to the much smaller count of actual solutions in C10.3.
