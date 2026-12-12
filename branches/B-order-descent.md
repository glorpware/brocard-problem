# Two size tests and reconstruction by residues

**Precise link.** Continue [the order test](B-order-ranks.md) with $F=n!=Ds^2$, $n\ge4$. For an odd prime dividing $F$ let $e_p=v_p(F)$, and set $r_p=1$ if $p\mid D$, $r_p=v_2(p-(D/p))$ otherwise. Write $W'$ for the product of the full blocks $p^{e_p}$ at $r_p=1$. At a solution write $a=(m-1)/2$, $m+\sqrt F=\eta^h$ and $u=v_2(h)$ as in B5.16. Use $d=\operatorname{sf}(\operatorname{Tr}\eta+2)$, with the possible extra factor 2 from the real field.

### B5.19 The first order levels determine higher congruences

**Plain statement:** For $0\le j\le u$, the half-trace $A_j$ of $\eta^{h/2^j}$ is integral. Write $b_p=1$ if $p\mid d$ at ramification or $(d/p)=-1$ elsewhere, and zero otherwise. Modulo $p^{e_p}$ the half-trace is 1 for $r_p\le u-j$ and $(-1)^{b_p}$ for $r_p=u-j+1$, while for $r_p=u-j+2$ and $b_p=1$ it is divisible by $p^{e_p/2}$.

**Proof idea:** Recursively $A_{j-1}=2A_j^2-1$. The local order exponent is at most $r_p$, attaining it exactly when the bit is one by the norm character or the ramified relation. At a given step a residue of order one, two or four determines whether the block enters $A_j-1$, $A_j+1$ or $A_j^2$. The [product identity](../docs/research/2026-12-11-mass-ladder.md) gives the full valuation.

### B5.20 Two sharp size obstructions

**Plain statement:** If $u\ge1$ then $F\ge4W'(W'+1)$. If $u\ge2$ then $F\ge16W'(W'+1)(2W'+1)^2$. Equality is possible in the first at $7!$ and the second at the nonfactorial $97^2-1$.

**Proof idea:** In the first case $W'$ divides $a$ by B5.19. In the second it divides $A_1-1$, which is even and positive. Thus $A_1\ge2W'+1$. Substitute this in $F=4A_1^2(A_1^2-1)$. When the second inequality fails, B5.16 forces a nonzero vector at level 3.

### B5.21 Two residue reconstructions from ramified vectors

**Plain statement:** For $u=0$, a nonidentity $d\in W_{f_2}$ dividing $D$ gives $a$ uniquely when $4W'(W'+1)>F$. For $u=1$, a nonidentity $d\in W_{f_3}$ gives $A_1$ uniquely if $W'\prod_{r_p=2,\ b_p=1}p^{e_p/2}\ge F^{1/4}$. Uniqueness means at most one possible value per vector, which can still fail the original equation.

**Proof idea:** For odd $h$ the odd-power trace identity gives $d=\operatorname{sf}(a+1)$ and hence $d\mid D$. For $u=1$ the vector may need the extra ramified factor 2 even when $2\nmid D$. Use B5.19 at levels zero and one respectively, including the symbols at unramified primes with $r_p=1$. In each case [the size test](../docs/research/2026-12-11-mass-ladder.md) puts the desired value strictly below its modulus.

### B5.22 Frequency of an insufficient first modulus

**Plain statement:** For any fixed $\epsilon>0$ the number of $4\le n\le X$ with $4W'(W'+1)\le n!$ is $O_\epsilon(X^{11/12+\epsilon})$, before asking for a Brown pair.

**Proof idea:** By A7.9 the odd ramified blocks alone have half the logarithmic mass asymptotically. A small first modulus therefore forces a large fixed-sign bias in the even-valuation stripped units. Apply the second-moment estimate from B8.32 on a band just above the square root and sum dyadically. The result concerns the cost of checking each remaining vector. It does not bound how many vectors occur.

### B5.23 The finite effect of the reconstruction

**Plain statement:** Among the 159 indices left by B5.18 through 8,192, the stronger mass and rank test keeps 51. The representative size tests keep $4,5,7,19$, and the necessary dyadic divisibility removes 19.

**Proof idea:** Run `.venv/bin/python -O -I scripts/modular/order_descent.py` on the initial range from 4 to 736. The two calculations use the norm-one group order or stripped factorials, and solve the congruences by different Chinese remainder formulas. They compare 43 primitive and 195 square-root records. [Reproduction and limitations](../docs/research/2026-12-11-mass-ladder.md) include both strict boundary examples.

[Successive rational norm equations](B-conic-tower.md) refine the binary test independently of the size conditions.
