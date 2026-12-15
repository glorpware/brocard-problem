# What a small factorial quotient would force

**Precise connection.** Let $n,R$ be positive integers, $N=n!$, and suppose that $x,y$ are positive integer roots of $1+N,1+RN$. A pair of Brown indices $n,n+j$ gives $R=(n+1)\cdots(n+j)$. This branch uses the small multiplier in three ways. See [field tests](C-small-field-tests.md) and [exponents and analytic cutoff](C-exponent-tests.md) for the next steps.

All six results are unconditional AI deductions with independent AI review. The Lean references below identify the formalized statements. The tests concern a pair of squares, so none alone rules out an isolated Brown index.

### C5.50 · How large must the least unit be?

**Plain statement:** Let $R\ge n+1$, $n\ge10^9$, $L=\log n$, $B=\log(R-1)$ and $r=15+1.2\log(L/\log(10^9))$. For nonsquare $R$, with $H$ the logarithm of the least unit greater than one in $\mathbb Q(\sqrt R)$,

$$
B\max(H,8)>n/(215r^2)>48 L^2.
$$

If $B\le6L^2$, square $R$ is impossible and $H$ is bounded above by $\sqrt D(\tfrac14\log D+\log2)/h_K$ with $D$ the squarefree part of $R$ and $h_K$ the ordinary class number.

**Proof idea:** The signs of $x,y$ modulo the full power of seven in $n!$ make a quotient of two numbers of norm $1-R$ extremely close to one at seven. Multiplication by powers of a small unit gives a planar lattice of possible heights. Its two successive minima have bounded product. The logarithm estimate of Bugeaud and Laurent then contradicts that closeness below the stated threshold. A single vanishing exponent and multiplicatively dependent bases have separate elementary bounds. The class number inequality follows from Ramaré's bounds on real characters.

[Details](../docs/research/2026-12-12-regulator-gap.md).

### C5.51 · Square factors at gaps three and five

**Plain statement:** For Brown indices n,n+j with 1≤j≤6 and n≥10⁹, each unit >1 in Q(√((n+j)!/n!)) exceeds n^7. For j=3 any square in [n,n+4] forces the known pair (4,7). For j=5 neither n+1 nor n+5 can be square, nor can n+3 be a square prime to 3. The last two assertions apply to all positive n, using P2.1.

**Proof idea:** The factorial multiplier has logarithm at most $1.00001j\log n$ for these gaps. C5.50 then puts every nontrivial unit above $n^7$ in the chosen embedding. For three terms, deleting a square leaves two factors one or two apart with a small explicit unit. Adding an adjacent square completes four terms, also giving a small unit. For five terms, deleting an outer square leaves four consecutive terms. Dropping the central square gives a unit with denominator three that is integral when the center is prime to three.

See also the [five-vertex classification](R-polynomial-unit-criterion.md).

[Details](../docs/research/2026-12-12-regulator-gap.md).

### C5.52 · The four intersections of signs

**Plain statement:** For $n\ge4$ and $R\ge2$ write

$$
\frac{x-1}2=AB,\quad \frac{x+1}2=CD,\quad
\frac{y-1}2=pAC,\quad \frac{y+1}2=qBD,\qquad pq=R.
$$

One can choose pairwise coprime $A,B,C,D$. Then $k=qD^2-pA^2$ and $\ell=pC^2-qB^2$ are positive with $k\ell=R-1$, $U=(y-x)/2=\ell AD$ and $V=(y+x)/2=kBC$.

**Proof idea:** Assign each prime-power block of $n!/4$ to its two neighboring factors, one for each root. The remaining factors on the second side multiply to $R$, including extra powers of primes already assigned. Subtract the two products in each pair to get $kC=A+qD$ and $\ell D=pC-B$. Multiplying out gives the two diagonals, and their product recovers $R-1$.

[Details](../docs/research/2026-12-12-cross-factors.md).

**Lean:** [`Brocard.Analytic.factorial_four_cells`](../lean/Brocard/Analytic/FourCells.lean) returns all six coprimalities, positivity and both diagonal equations with subtraction cleared.

### C5.53 · A prime in a specified class

**Plain statement:** For each $A>0$ and $0<\epsilon<2$ there are $c,\eta>0$ with this property for all large $n$. Let $1<d\le n^A$ be squarefree and either $d\le n^{2-\epsilon}$ or all its primes $\le n^{1/2+\eta}$. Primes $r\le n$ congruent to one modulo four, with $v_r(n!)$ odd and $d$ a nonsquare modulo $r$, have total weight $\sum(\log r)/r\ge c\log n$.

**Proof idea:** Pair the quadratic characters of $d,-d$ to restrict the prime sum to one residue class. A hyperbola split bounds the sum of their convolution. If the rejected weight were negligible, factorial parity estimates would give nonnegative limiting character mass. The support argument of [A5.8](../ai/A5.8.md) then forces zero mass near the upper end, contradicting cancellation against the factorial parity there.

[Details](../docs/research/2026-12-12-cross-factors.md).

### C5.54 · The two diagonals at gap three

**Plain statement:** For $R=(n+1)(n+2)(n+3)$ neither squarefree part of $U,V$ can lie in C5.53's range for large $n$. If $U$ is square this also holds for the squarefree part of $p\ell$, which cannot be one. If $V$ is square it holds for $pk$, allowing a square exception only on a density-zero set.

**Proof idea:** Off $2R(R-1)$ each odd-valuation prime divides one diagonal and the other is a sign. A small nontrivial squarefree part would therefore contradict C5.53. If a diagonal is square the odd valuations occupy just two cells outside the exceptional primes. Those congruent to three modulo four fill one cell to leading order, leaving almost all others in the second cell. The identities of C5.52 now force an additional quadratic residue there. Congruences distinguish the two square exceptions.

[Details](../docs/research/2026-12-12-cross-factors.md).

### C5.55 · Using Gaussian norms

**Plain statement:** In the second range of C5.53 it suffices to bound the primes $1\bmod4$ by $n^{1+\eta}$ while keeping the old bound on primes $3\bmod4$, with a possibly smaller $\eta$. At large gap-three pairs, square $U$ forces a prime $3\bmod4$ of odd valuation in $p\ell$ between $n^{1/2+\eta}$ and $n+3$, excluding the lower endpoint. For square $V$ the same holds for $pk$ unless it is square.

**Proof idea:** Write the convolution as a character sum over a disk in the Gaussian integers. A split prime separates into two moduli of norm $r$, while an inert prime has norm $r^2$. Dilation and repeated differencing reduce the estimate to complete sums over finite fields and a count of collisions. Finally the square assumption bounds the prime divisors of the relevant squarefree part by $n+3$, so the large prime must be inert.

[Details](../docs/research/2026-12-12-gaussian.md).
