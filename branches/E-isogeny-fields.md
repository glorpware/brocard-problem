# Isogeny tests for two factorials

**Precise comparisons.** Use the [quartic notation](E-height-and-radicals.md)
for a pair of Brown indices $4\le k<n$. In this note $\mathcal D_r$
means the least **field degree** for a Jacobian isogeny, with no bound
on the degree of the map or condition on polarizations. The two
[geometry](../docs/research/2026-12-12-geometry-supplement.md) and
[odd-degree](../docs/research/2026-12-12-odd-descent.md) supplements
give proofs. Permute one coefficient triple $(-a,b,-1)$ against
the other. Write $v_i$ for the three coordinate ratios and
$A_\pi=v_1/v_3$, $B_\pi=v_2/v_3$. At prime $p$ use
$e_j(p)=v_p(j!/4)$.

### E2.24 Primes distinguishing two twists

**Plain statement:** Among primes splitting completely in any finite abelian extension of $\mathbb Q$ containing $\mu_{2r}$, the relative Dirichlet density distinguishing the two point counts modulo $r^2$ is $4/9$ at $r=3$ and at least $1/(6r-5)$ for $r\ge4$.

**Proof idea:** Boundary points contribute $r$ times a sum of three character kernel indicators. Interior points vanish modulo $r^2$. The two cubic product characters are independent. In higher degrees the difference is nonzero and has at most $6r-5$ Fourier coefficients. Cauchy–Schwarz and orthogonality bound its support from below, and Chebotarev gives the density.

### E2.25 The quartic maximum and its obstruction

**Plain statement:** We have $\mathcal D_4=16$ exactly when the two sets of square classes of $a_j,b_j,N_j$ are disjoint. If $\mathcal D_4=4$ and both odd-prime witness patterns $(e_n\text{ odd},4\mid e_k)$ and $(4\mid e_n,e_k\text{ odd})$ occur, the product of $p^{e_k}$ over odd primes with both exponents nonzero modulo four is at most $b_n+b_k$.

**Proof idea:** The two corrected fourth-power classes generate a group of order sixteen exactly when independent modulo squares. Dependence for some permutation is the intersection test. At degree four the group must be cyclic and yields a relation with two odd labels. The witnesses force a zero label on one neighbor at each index. The displayed product divides the difference of the two consistently signed neighbors.

### E2.26 Two-index distribution below a moving gap

**Plain statement:** Let $4\le k<n$ vary with $n\to\infty$, $h=n-k=o(n)$ and $\log h/\log n\to\alpha>0$. For fixed $0<u<v<\alpha$, the sum of $e_k(p)\log p$ on $n^u<p\le n^v$ in each pair of valuation classes $(e_n,e_k)\bmod4$, divided by $\log(n!/4)$, tends to $(v-u)/16$.

**Proof idea:** Subdivide the band away from the finitely many exponent transitions. The fractional parts from $n/(4p^i)$ and $h/(4p^i)$ become jointly uniform in the relevant coordinates. The mixed frequency estimate in §5 uses the derivative bound on both parts of the prime sum, including noncancellation when $\alpha=1$. Conditioning on all but the first coordinates leaves two independent uniform residues. The endpoints removed have arbitrarily small mass.

### E2.27 Only two eventual quartic possibilities

**Plain statement:** For all sufficiently large $n$ every Brown pair $k<n$ has $\mathcal D_4\in\lbrace8,16\rbrace$. No numerical onset is known from this argument.

**Proof idea:** For sublinear gaps the common-prime bound in §4 and E2.26 force a product above the allowed half mass. The small logarithmic gap case uses the weaker bound (7), without assuming both witnesses. Pass otherwise to a limit of $k/n$. For an interior limit, each possible sign in (12) forces more than half the mass onto one neighbor, using a separate translated estimate at rational limits. For limit zero the vanishing-ratio bound in §5 contradicts degree four. These cases exhaust subsequences.

### E2.28 Exact densities on the three pairs

**Plain statement:** In odd degree $r\ge5$ the relative density in E2.24 equals $(r-1)(6r-11)/r^3$ for $(4,5),(4,7)$ and $(r-1)(4r-6)/r^3$ for $(5,7)$.

**Proof idea:** Generators from the three relevant primes give three independently uniform residues over the abelian base. Compare the six kernel conditions, allowing coincidences in the two sums. Splitting the count according to the shared variable gives the two numerators in §1. The denominators concern split primes alone.

### E2.29 The minimum degree in odd degree at least five

**Plain statement:** For odd $r\ge5$ put $g_\pi=\gcd(r,\text{all two-row minors})$ of the two prime valuation columns of $A_\pi,B_\pi$. Then $\mathcal D_r=r^2/\max_\pi g_\pi$, attained even for curve isomorphism. It is $r^2$ for $(4,5),(4,7)$ and $r^2/\gcd(r,3)$ for $(5,7)$.

**Proof idea:** Decompose the Fermat Jacobian into character lines. The type analysis in §§3–5 forces a matching over the isogeny field with roots of unity adjoined, including exceptional degrees 9, 15 and 21. For each permutation the generated subgroup order divides the corresponding field degree and is attained by adjoining real roots. At every prime dividing $r$ the valuation matrix has a unit entry by E2.15. Elimination computes the order from the minors. Take the smallest of the six orders.

### E2.30 A criterion over a specified field

**Plain statement:** For nonzero diagonal coefficient triples over a number field $T$ in odd degree $r\ge3$, the Jacobians are isogenous over $T$ exactly when for each $d\mid r$, $d\ge5$, some matched ratios $A_{\pi_d},B_{\pi_d}$ are $d$-th powers in $T(\mu_d)$, and if $3\mid r$ the total coefficient product ratio is a cube in $T$.

**Proof idea:** Analyze the Galois action on the projectors onto lines of exact order $d$. Aoki's classification and the explicit mixed-order cases of §6 give necessity. For sufficiency choose the permitted permutation separately at each order. Sum the corresponding projected maps over their orbits. The resulting invariant matrix is invertible, so a rational combination descends to an isogeny after clearing denominators. Degree 21 shows why a test only at the largest order can fail.

### E2.31 The quartic algebra comparison at every completion

**Plain statement:** Over a number field $K$ with $a,b\ne0$, the fourth-root algebras of $ab$ and $a/b$ are isomorphic exactly if one of $\pm a,\pm b$ is a square. If this fails, the finite places of failure have Dirichlet density $1/([K(\mathrm i):K]2^d)$, where $d$ is the rank of the two square classes in $K(\mathrm i)$.

**Proof idea:** Compare quadratic factors over the square root of the product, including all split cases. The criterion is equivalent to one of $a,b$ being square after adjoining $\mathrm i$. If neither is, a unique element of the resulting multiquadratic group negates both roots. Count this conjugation-invariant condition by Chebotarev. In particular failure is always detected locally.
