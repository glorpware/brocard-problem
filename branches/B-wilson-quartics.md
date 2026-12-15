# Square upper neighbors at Wilson offsets

**Precise statements and proofs.** Compare [PRO-02 §§3 and 7.6](../docs/research/2026-12-12-pro-02-fundamental-unit.md)
with [PRO-04 §§2 and 11](../docs/research/2026-12-12-pro-04-square-neighbor.md).
See also [the joint argument](../docs/research/2026-12-12-wilson-joint.md).
Take $p$ prime and $1\le d<p$. Let $T_d$ mean that
$4u^2(u^2-1)\equiv(p-d)!\pmod p$ is soluble. This is necessary for
a solution at $n=p-d$ with $(m+1)/2$ square, by
[A6.99](A-pro-coefficients.md). The ordinary test asks whether
$1+(p-d)!$ is square modulo $p$. Densities are relative to primes
in the stated set with **fixed** offsets. A common prime examines
different indices. No result here covers every possible index.

### B3.62 Exact criteria at the first three offsets

**Plain statement:** For $p\ge5$, $T_1$ holds just at $\pm1\bmod8$ and $T_3$ just at $\pm1\bmod16$. The test $T_2$ passes exactly at $7\bmod8$, or $1\bmod8$ with $2^{(p-1)/4}\equiv(-1)^{(p-1)/8}\bmod p$.

**Proof idea:** Wilson gives $(-1)^d/(d-1)!$. The first quartic asks for a square root of $1/2$. In the third write $2u=z+1/z$ to obtain $z$ of order sixteen, fixed or inverted by Frobenius. In the second the two candidates for $u^2$ are $(1\pm\sqrt2)/2$, of product $-1/4$. For $p\equiv1\bmod8$, use $(1+\sqrt2)/2=\sqrt2(2+\sqrt2)/4$ and the offset-three criterion. At $p\equiv7,9\bmod16$ the third test excludes an upper square beyond the ordinary test.

### B3.63 Dihedral classification at every remaining fixed offset

**Plain statement:** For $d=2$ or $d\ge4$ the quartic splitting group is dihedral of order eight. The density of $T_d$ is $3/8$ and that of ordinary passage with $T_d$ failing is $1/8$. The corresponding pairs of densities for $d=1,3$ are $(1/2,1/2)$ and $(1/4,1/4)$.

**Proof idea:** Put $r=(-1)^d/(d-1)!$. Except at 1 and 3 the classes of $1+r,-r$ are independent by the denominator and the sign or residue modulo three of their product. Beyond the two square roots, adjoining $\sqrt{(1+\sqrt{1+r})/2}$ costs degree two by its norm. Of the eight permutations preserving opposite pairs, three fix a root. Four pass the ordinary test. Apply Chebotarev to these fixed fields, using the quadratic and cyclic quartic exceptions separately.

### B3.64 Joint passage at a single prime and the limits of fixed offsets

**Plain statement:** For $(T_1,T_2,T_3)$ the patterns $000,100,101,110,111$ have densities $8,1,1,3,3$ divided by 16, and no other patterns occur for $p\ge5$. Any finite set of offsets can pass together at a positive density of primes.

**Proof idea:** The field $\mathbb Q(\zeta_{16},\sqrt[4]2)$ has degree sixteen as the real fourth-root field is not normal. For primes 1 or 9 modulo sixteen the two fourth-power signs separate central elements. Combine their individual densities $1/16$ with the other residue classes using B3.62. For many offsets, complete splitting in the compositum suffices. For a different limitation, $n=k(H+1)!+1$ has no prime among the next $H$ integers.

### B3.65 Congruence tables fail at offset two

**Plain statement:** For every $M\ge1$ a positive fraction of primes $p\equiv1\bmod M$ pass $T_2$ and a positive fraction fail it. Each fraction is half if $8\mid M$.

**Proof idea:** The central sign change negates four roots and fixes the maximal abelian subfield $\mathbb Q(\sqrt2,i)$. It and the identity are compatible with the identity on the cyclotomic field. Chebotarev gives each compatible element positive density. At a multiple of eight these are all possibilities in the progression.

### B3.66 Twenty offsets through ten thousand

**Plain statement:** For offsets 1 through 20, prime $p\le10000$ and $p-d\ge4$, all 24467 tests agree. Of the 1226 complete triples, 224 pass together.

**Computation:** Compare direct factorial residues and exhaustive counts of quartic images with the Wilson complements and quadratic root counts. Include degenerate equations in the comparison. Pattern counts in the order of B3.64 are 623, 74, 75, 230, 224. PRO-04 also obtains 454 passes at offset two. The smaller prime 5 enters the first test alone in this sample.

### B3.67 Exact commutator rank for any list of dihedral offsets

**Plain statement:** For the compositum of any finite list of dihedral fields of B3.63, with any finite abelian extension, the derived group has rank $\dim\langle[1+r_d]\wedge[-r_d]\rangle$ for $r_d=(-1)^d/(d-1)!$. Each single test has both outcomes at positive density in the primes $1\bmod M$ for every $M$.

**Proof idea:** Over the squareclass span the sign image is the full dual, since a proper image would fix a nonsquare root. On each dihedral factor the alternating commutator pairing is the unique nonzero one in dimension two. Pairing dual basis vectors gives the columns of the exterior-product matrix, and every commutator belongs to that span. The added abelian component is trivial on commutators. For one test both central elements occur over the identity in the cyclotomic extension. Only one fixes a root.

### B3.68 Two independent central changes for every odd prime

**Plain statement:** At $d=2$ and $d=q+1,q+2$ for all odd primes $q\le H-2$, the central changes are independent. In primes $1\bmod M$ for any multiple of $M_H$ in (2), all these $1+2r$ tests are independent fair bits while every corresponding ordinary test passes.

**Proof idea:** Kill the sign class first. At each new $q$ project onto the pairs $\lbrace q,\ell\rbrace$ for primes $\ell>q+1$. The rows show $q!+1$ and $(q+1)!-1$ modulo squares. Their nonzero images are distinct by reduction modulo eight or inspection at three. The second image never vanishes. Recover any missing rows as $[q!]\wedge[-1]$, independent with $[2]\wedge[-1]$ by the largest prime. Now prescribe trivial abelian restriction and count each central pattern by Chebotarev.

### B3.69 Exponential upper bound for complete passage

**Plain statement:** Fix $H\ge5$. For $r$ odd primes $q\le H-2$ of which $b$ are Brown, the density of passing every $T_1,\ldots,T_H$ lies between $2^{3-2H}$ and $(3/16)(5/8)^{r-b}2^{-b}$. In any reduced progression modulo $M$, omit $q\mid M$ in both counts and drop $3/16$ for a valid upper bound.

**Proof idea:** A root at offset three includes a root at one, and costs degree four. Offset two then costs at most two and each later offset at most four. The stabilizer gives the lower bound. Conditional on the abelian data each positive $-r_d$ symbol costs at least half the central choices. In each pair the two signs are the fresh sign at $q$ times known signs. Their mean cost factor is at most $5/8$, or $1/2$ by the ordinary test at a Brown prime. Average from the last pair back. The initial triple contributes $3/16$ without a progression.

### B3.70 A lower bound on the number of failed tests

**Plain statement:** In any reduced progression modulo $M$, for fixed $H\ge5$ let $r$ count odd primes $q\le H-2$ with $q\nmid M$. At every threshold the limiting probability of at least that many failed $T_{q+2}$ is at least the corresponding $\operatorname{Binomial}(r,1/4)$ tail.

**Proof idea:** The symbols for $(q+1)!$ are independent fair signs by their triangular dependence on the small-prime residues. At a positive sign, a failed ordinary test forces failure. Otherwise a fair central choice forces failure. Couple independent fair bits on the positive rows, using auxiliary bits for forced failures. These failures are contained in the actual set. Unconditioning the signs gives the binomial tail.

### B3.71 Every diverging window accumulates failures in density

**Plain statement:** For any integer $H(p)\to\infty$ with $H(p)<p-4$ and fixed $k$, the proportion of primes in any fixed reduced progression with at most $k$ failed tests among $T_1,\dots,T_{H(p)}$ tends to zero.

**Proof idea:** Every sufficiently late such window contains each given fixed prefix. Thus the upper limiting proportion of primes with at most $k$ failures is bounded by the fixed-prefix lower tail in B3.70. This bound tends to zero as the fixed prefix grows. No uniform error in Chebotarev is needed and the result gives no rate in $H(p)$.


### B3.72 Exponential lower-tail estimate from both Wilson offsets

**Plain statement:** In B3.70 the number of retained pairs with a failure dominates $\operatorname{Binomial}(r,3/8)$. The number $L$ of individual failures across both offsets satisfies $\mathbb E z^L\le((5+2z+z^2)/8)^r$ for $0\le z\le1$ in the fixed-window limiting law.

**Proof idea:** Charge a failure using an independent fair coin on each positive denominator sign. Conditional on the past residues and charges, opposite signs give generating function $(1+z)/2$. Equal signs give $(5+2z+z^2)/8$, larger by $(1-z)^2/8$. The conditional chance of any charge is at least $3/8$, so thinning gives independent Bernoulli lower bounds. Iteration proves the estimate, with an exponentially small lower tail below $(1/2-\epsilon)r$ for fixed $0<\epsilon<1/2$.
