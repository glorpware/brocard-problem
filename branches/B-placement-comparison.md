# Fourth powers and prescribed class characters

**Precise statements and proofs.** [Placement comparison](../docs/research/2026-12-12-placement-comparison.md).
Use [B6.23–29](B-quartic-placements.md) with $F=n!$, $N=F/4=ab$,
$a,b$ assigned complete coprime blocks, $B=\operatorname{sf}(b)$,
$A=\operatorname{sf}(a)$, $D=AB$. An ordered placement has $b>a$.
Write $Q$ for the ordinary local placement space and $Z_3$ for the
PRO-01 kernel with the dyadic row of B5.52. The lift requires the
particular local signs of B6.25.

### B6.31 Uniform upper bound for complete split-prime blocks

**Plain statement:** For every $n\ge4$, $Y=\prod_{p\le n,\ p\equiv\pm1\bmod8}p^{v_p(F)}$ satisfies $4Y^2\le6^{-n/4}F$, with equality only at four. Except at four and seven, $4Y^2<e^{-n/2}F$.

**Proof idea:** Above $10^8$ use A6.114. Up to that cutoff control the weighted sum of $\log p/(p-1)$ by partial summation over the two classes, separating the 24 primes up to 256. The explicit estimates of Ramaré and Rumely bound the tail. For the initial ranges compare individual products and use their growth between split primes.

### B6.32 A distinguished rejecting-prime target without the size assumption

**Plain statement:** At every Brown index $n\ge8$, the unique nonempty totally positive ramified relation $\delta_D$ lies in $Z_3\setminus\lbrace1\rbrace$. Every ordered allocation admitting the prescribed lift requires $Z_3\ne\lbrace1\rbrace$.

**Proof idea:** An identity lift over $B=1$ places the upper product entirely on primes splitting in $\mathbb Q(\sqrt2)$, so $b^2\le Y^2<N$ contradicts the ordering. Nontrivial $B$ already contributes a nonidentity word. At a solution a fourth power of the unit would make $b=(v^2/2-1)^2\le Y$ by the trace identity. Thus PRO-01 applies to the unit or its nonsquare square root without an extra size test. For that unit $\beta$, write $\operatorname{Tr}\beta+2=dt^2$. The positive generator $(1+\beta)/t$ has norm $d$ and square $d\beta$, identifying the word with $\delta_D$.

### B6.33 The prescribed lift can miss a failed fourth power

**Plain statement:** Among ordered allocations the prescribed lift and the local fourth powers are incomparable. At nineteen the lift passes but a fourth-power row fails, whereas at forty-eight every local fourth power passes but the lift fails.

**Proof idea:** At nineteen put $A=4199$, $B=55$ and place $3^8,13,17,19$ below. The conic point $(367,3,56)$ and adjusting multiplier $1615$ satisfy all the specified character signs including two. Yet $b-a\equiv10\bmod13$, outside $\lbrace1,3,9\rbrace$. B6.28 supplies the reverse example.

### B6.34 Quadratic polarization of the placement test

**Plain statement:** On $Q$ or the lifted subspace the vector $f$ of fourth-power failure bits satisfies $f(x+y)+f(x)+f(y)=L(x\wedge y)$, with $L$ the square-test rows in §4 and $\wedge$ coordinatewise product. The polarization factors through the two upper squareclasses.

**Proof idea:** At a prime $p$ use the signed block product across the cut containing $p$. Comparing the product for the sum with the two factors gives an inverse square on the intersection. Its quartic bit is the quadratic bit of its root, including the test modulo sixteen. Cancel the two zero quadratic rows. If either class is one the polarization vanishes, giving the same linear part on every fiber. For $K_0=\ker B$, a passing fiber has $2^{\dim K_0-\dim f(K_0)}$ passes before ordering.

### B6.35 Nonlinearity can survive the character requirement

**Plain statement:** For the modified product $N=2^6\cdot401\cdot(449\cdot881\cdot929)^5$ on its support, two ordered lifted placements pass all fourth powers and their ordered lifted sum fails.

**Proof idea:** Take the first two upper supports $\lbrace449,881\rbrace,\lbrace449,929\rbrace$. The three conic points and residues in §4 certify the prescribed lift with two below. The table of fourth powers gives the stated failure pattern. Here $K_0=0$ so adjustment within the same class cannot repair it.

### B6.36 The combined placement test through 736

**Plain statement:** Among all 368093 lifted allocations at $8\le n\le736$ only three are ordered, at $19,57,58$. Each fails PRO-05-L2. None over $B=1$ is ordered.

**Computation:** One method computes all passing products by solving the affine rows on the free primes. The other reconstructs each allocation, enumerates fourth powers and checks both the ordering and the maxima. Of 368083 identity-class placements 3445 pass the selected rows and 2415 all rows. All ten placements with $B>1$ fail the selected rows.
