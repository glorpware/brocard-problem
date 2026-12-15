# A polylogarithmic count for all Brown indices

Let $B(X)$ count the positive integers $n\le X$ for which $n!+1$ is a square. We prove unconditionally that $B(X)=O((1+\log X)^3)$. Every index is counted regardless of its Pell exponent, squarefree parts, or distance from the three known solutions. The result permits infinitely many widely separated solutions.

For comparison, Bui, Pratt and Zaharescu prove a power saving for general polynomial-factorial equations and explicitly state its application to this problem. Their Theorem 1.1 gives $O(X^{33/34})$ here. The proof below uses the two roots of the square congruence, the full prime powers in one common factorial, and the large contribution of the power of two. [Bui, Pratt and Zaharescu, *Advances in Mathematics* 422 (2023), Theorem 1.1 and Remark 1.4](https://arxiv.org/pdf/2204.08423#page=2)

### C5.12 The square of a common divisor bounds a pairwise overlap

**Plain statement:** Suppose $v(v+1)=Ru(u+1)$ with $u,v,R\in\mathbb Z$, $u\ne0$, and $R>1$. Then $\gcd(u,v)^2\le R|u|+|v|$. For a pair of consecutive positive integers $a,a+1$, the signed representatives $a$ and $-(a+1)$ both have product $u(u+1)=a(a+1)$. Thus either member can be used independently at either index.

**Proof idea:** The difference $Ru-v=v^2-Ru^2$ is a multiple of the square of the gcd. If it vanished, substitution of $v=Ru$ would give $R(R-1)u^2=0$. Therefore the square of the gcd is at most $|Ru-v|$, and the triangle inequality finishes.

**Lean:** [Brocard.Analytic.factorial_pair_gcd_bound](../lean/Brocard/Analytic/FactorialPairGcd.lean).

### C5.13 Bounding the number of sign vectors with a common coordinate

**Plain statement:** Give a finite coordinate set nonnegative real weights $w_p$ of total mass $M$. Suppose $K$ sign vectors all equal $+1$ at $p_0$. If the weighted inner product of any two distinct rows is at most $E<w_{p_0}$, then $K(w_{p_0}-E)\le M-E$.

**Proof idea:** Sum all rows. At $p_0$ the sum is $K$, so its squared weighted norm is at least $K^2w_{p_0}$. Expanding the same norm by pairs gives at most $KM+K(K-1)E$. Divide by $K$ when $K>0$. The empty case follows from $M\ge w_{p_0}>E$.

**Lean:** [Brocard.Analytic.weighted_sign_packing](../lean/Brocard/Analytic/WeightedSignPacking.lean).

### C5.14 A uniform local bound and a global bound for all solutions

**Plain statement:** Let $N\ge64$ be an integer and $0\le H\le N/(10\log(2N))$ an integer. The closed interval $[N,N+H]$ contains at most $4\log N$ Brown indices. Consequently $B(X)=O((1+\log X)^3)$ with an absolute constant.

**Proof idea:** Each solution in the interval partitions the same factorial into prime powers assigned to two coprime consecutive integers. Orient the partition so the power of two always lies on the same side. Two different solutions can agree on at most a little over half of the total logarithmic weight, because the product of the prime powers on which they agree divides a small, nonzero difference. The dyadic weight is large enough for C5.13 to bound the number of partitions.

**The common modulus.** Put $T=N!/4$, $M=\log T$ and $D=H\log(2N)$. For a Brown index $i$ in the interval write $m_i^2=i!+1$ with $m_i>0$, and $i!/4=a_i(a_i+1)$ with $a_i=(m_i-1)/2$. The factors are coprime. For each prime $p\mid T$, write $q_p=p^{v_p(T)}$ and $w_p=\log q_p$. These pairwise coprime prime powers have product $T$ and total weight $M$. Since $T\mid i!/4$, each $q_p$ divides exactly one of $a_i,a_i+1$. Choose $x_i=a_i$ or $x_i=-(a_i+1)$ so that $q_2\mid x_i$. Both choices satisfy $x_i(x_i+1)=i!/4$. Thus distinct indices give distinct $x_i$, since factorials strictly increase here.

**Agreement at a pair of indices.** Define $s_i(p)=+1$ if $q_p\mid x_i$ and $-1$ if $q_p\mid x_i+1$. If $s_i(p)=s_j(p)$ then $x_i\equiv x_j\bmod q_p$. Hence the product of all agreeing $q_p$ divides $|x_i-x_j|$ for $i\ne j$, by coprimality. Since $i!/4\le T e^D$, either choice of $x_i$ has $|x_i|\le 1+\sqrt{i!/4}\le2\sqrt T e^{D/2}$. Therefore

$$
\sum_p w_p s_i(p)s_j(p)
 =2\sum_{s_i(p)=s_j(p)}\log q_p-M
 \le 2\log|x_i-x_j|-M
 \le D+4\log 2=:E .
$$

In particular $E\le N/4$ for $N\ge64$.

**The power of two.** Let $s_2(N)$ be the binary digit sum. Legendre’s identity and $s_2(N)\le1+\log N/\log2$ give

$$
w_2=(N-s_2(N)-2)\log2\ \ge\ (N-3)\log2-\log N\ \ge\ N/2 .
$$

For the last inequality, at $N=64$ it reads $55\log2\ge32$, and the difference increases thereafter since $\log2-1/N>1/2$. Every row has $s_i(2)=+1$. C5.13 gives $K N/4\le M$ for the number $K$ of rows. The bound $M\le N\log N$ proves the local estimate.

**Summing over indices.** For an integer $k\ge6$ partition $[2^k,2^{k+1})$ into blocks of

$$
1+\left\lfloor\frac{2^k}{10(k+2)\log2}\right\rfloor
$$

consecutive integers, allowing a shorter last block. At a block starting at $N$, its length minus one is at most $N/(10\log(2N))$. There are at most $1+10(k+2)\log2$ blocks, each containing at most $4(k+1)\log2$ solutions. Summing these quadratic bounds over $k\le\log X/\log2$, and adding the first 63 indices, proves the global estimate. In particular, if the positive solutions form an infinite increasing sequence $(n_j)$, then $\log n_j\gg j^{1/3}$.

**A second pairwise proof.** C5.12 gives the needed correlation bound without using the congruence for the signed difference. For $i<j$, write $I=i!/4$, $R=j!/i!$. Each of the four intersections of the two partitions has product dividing the gcd of corresponding side representatives $u,v$. Their sizes satisfy $|u|\le2\sqrt I$ and $|v|\le2\sqrt{RI}$. Hence the logarithmic weight of each intersection is at most

$$
\tfrac12\log(4R\sqrt I)\ \le\ M/4+D/2+\log 2.
$$

Indeed $\log(I/T)+\log R\le D$. The two agreeing intersections give an inner product at most $2D+4\log2\le N/4$ for $N\ge64$. This replaces the agreement calculation in the first proof and gives the same local and global bounds.

**Lean:** [`Brocard.Analytic.local_global_brown_count`](../lean/Brocard/Analytic/RealBrownCount.lean) uses the checked short-window estimate and converts C5.17 to a bound at every real endpoint. The proof explicitly rules out zero as an index.

### C5.15 A bound from two residue classes at coprime moduli

**Plain statement:** Let distinct integers lie in an interval of diameter at most $U$. At each of finitely many pairwise coprime positive moduli $q$, suppose each integer is congruent to zero or minus one. Suppose all are zero at one modulus $q_0$. With $M=\sum_q\log q$ and $E=2\log U-M<\log q_0$, their number $K$ satisfies $K(\log q_0-E)\le M-E$.

**Proof idea:** For two distinct integers the product of all moduli on which they choose the same class divides their nonzero difference. Its logarithm is therefore at most $\log U$. The sign vectors recording the class choices have correlation at most $E$, so C5.13 applies.

**Lean:** [Brocard.Analytic.divisor_packing](../lean/Brocard/Analytic/DivisorPacking.lean).

### C5.16 Factorial indices give an aligned family of integers

**Plain statement:** For any finite set of Brown indices in $[N,N+H]$ with $N\ge64$ and $H\le N$, there are distinct signed integers $x_i$ satisfying the residue classes and dyadic alignment used in C5.14. Their diameter is at most $4\sqrt{N!/4}\exp(H\log(2N)/2)$.

**Proof idea:** Orient the coprime split $i!/4=a_i(a_i+1)$ by choosing $a_i$ or $-(a_i+1)$ to be divisible by the full power of two in $N!/4$. Every other prime power in $N!/4$ divides the chosen integer or its successor. Different indices give different products, hence different signed integers. Bound the sizes of the two neighbors using $i!\le N!(2N)^H$. In the same file, a second lemma gives the simpler lower bound $N/4$ for the logarithmic weight of two.

**Lean:** [Brocard.Analytic.brown_window_data and brown_window_dyadic_weight](../lean/Brocard/Analytic/BrownWindowData.lean).

### C5.17 An explicit formal bound for the full Brown solution set

**Plain statement:** For every natural number $X$, the number of $0\le n\le X$ with $n!+1=m^2$ for some natural number $m$ is at most $10000(\lfloor\log_2 X\rfloor+2)^3$. At $X=0$ the integer logarithm is defined as zero. The constant is chosen for a uniform bound down to the first index.

**Proof idea:** Apply C5.15 to C5.16's signed integers with $M=\log(N!/4)$ and $E=4\log 2+H\log(2N)$. If $H\log(2N)\le N/16$, the dyadic weight is at least $N/4$ and $E\le N/8$. Thus at most $8\log N$ indices lie in the interval. C5.19 sums this bound through the next power of two. The Lean statement counts the actual set defined by the factorial equation.

**Lean:** [Brocard.Analytic.brown_index_count](../lean/Brocard/Analytic/BrownPolylogCount.lean).

### C5.19 Dyadic summation of a logarithmic local bound

**Plain statement:** Suppose a property of natural numbers holds at most $8\log N$ times in each interval $[N,N+H]$ with $N\ge64$, $H\le N$ and $H\log(2N)\le N/16$. Through $2^k$ there are then at most $10000(k+1)^3$ indices with that property, including the endpoints.

**Proof idea:** Split the range into intervals bounded by successive powers of two. A dyadic interval at exponent $j$ needs only $O(j+1)$ short intervals, each contributing $O(j+1)$ indices. Summing their quadratic contributions gives the cubic bound for all $k$ and absorbs the finite prefix.

**Lean:** [Brocard.Analytic.dyadic_polylog_count](../lean/Brocard/Analytic/DyadicPolylogCount.lean).
