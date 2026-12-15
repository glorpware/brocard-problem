# The exponents of two ratios and the gaps they control

**Precise connection.** Suppose $n,R$ are integers, $n\ge10^9$, $R\ge n+1$, $N=n!$, $B=\log R$, $x^2=N+1$ and $y^2=RN+1$ with $x,y$ positive integers. Put $K=\mathbb Q(\sqrt R)$,

$$
\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1).
$$

At distance $j$ the multiplier $R$ equals $(n+j)!/n!$. Write $A,B_0,C,D,p,q,k,\ell$ for the [four-cell data](C-multiplier-regulator.md) of C5.52, with its second cell renamed $B_0$. For a nonsquare multiplier these ratios have norm one. A global power of either one constrains how whole prime powers can occur in the cells.

The arithmetic tests C5.66–68, C5.72, C5.77 and C5.78 are unconditional. Zeta hypotheses enter only where named. These are independently reviewed AI deductions with no Lean declarations. C5.76 records a computation.

### C5.66 · Odd powers of each ratio

**Plain statement:** If $B\le\sqrt n/45$, a positive odd integer exponent $m$ with either $\gamma_\pm=w^m$ in $K$ belongs to $\lbrace1,3,5\rbrace$. The seventh- and fifteenth-power exclusions hold up to $B\le1.00001\sqrt n/17$.

**Proof idea:** A larger exponent would supply a divisor that is prime at least seven, or 9, 15 or 25. Clear denominators in a reciprocal cyclotomic factor of $w^2$. Its real size gives a large lower bound, but its prime powers must fit in the factorial and the small multiplier. The order of $w^2$ confines almost all those primes to two residue classes. Explicit progression estimates and a separate calculation for modulus nine make the available weight too small. The enlarged range for 7 and 15 is checked in [§1 of the three-exponent proof](../docs/research/2026-12-12-three-exponents.md).

[Details](../docs/research/2026-12-12-odd-exponents.md).

### C5.67 · Every exponent and the unit case

**Plain statement:** If $B\le\sqrt n/45$, every positive integer exponent of either ratio in $K$ divides 12 or 10. If a ratio is a unit the log of the least unit greater than one is $>(\log N)/24$. At fixed gap this gives $\operatorname{sf}(R)\gg_j n^2 h_K^2$ in that case, where $h_K$ is the ordinary class number.

**Proof idea:** For eighth powers the norm of the root can be positive or negative. In the negative case an inert prime in the critical cell must be seven modulo sixteen, so one needs a different character from [C5.56](C-small-field-tests.md). The same convolution gives the required strict deficit. For twentieth powers an order-forty condition gives two classes with too little weight. The largest remaining exponent is twelve, and each ratio exceeds $\sqrt N$. Apply [C5.50](C-multiplier-regulator.md) for the class number consequence.

[Details](../docs/research/2026-12-12-full-exponent.md).

### C5.68 · Three possible tests, all of bounded degree

**Plain statement:** In the range $B\le1.00001\sqrt n/17$, a pair forces three Galois fields of degrees $\ell-1,\ell(\ell-1),\ell(\ell-1)$ for some $\ell\in\lbrace3,5,7\rbrace$. At least one must violate the stated smoothed estimate.

**Proof idea:** Try a cube root unless one ratio is already a cube. Try a fifth root next, then a seventh. In the last case one ratio is a cube and the other a fifth power by C5.66, reducing the price of ramification. The group involution conjugating $K$ and inverting roots of unity and the chosen radical is central. Passing to its fixed field halves all three degrees while preserving the splitting condition by the oddness of $\ell$. The sum of the three logarithmic root discriminants is below $c_\ell B+12$, for $c_\ell=13/6,23/10,25/14$ respectively. This is small enough to contradict the three estimates together.

[Details](../docs/research/2026-12-12-three-exponents.md).

### C5.69 · Hypothesis for the three possible tests

For every Galois extension of Q of degree in {2,4,6,20,42} whose Galois group has a cyclic normal subgroup with cyclic quotient, every zero of its Dedekind zeta function with 0<Re s<1 has Re s=1/2. Unproved hypothesis.

This assumption is about Dedekind zeta functions. The nonabelian fields are not covered by Dirichlet GRH alone.

[Details](../docs/research/2026-12-12-three-exponents.md).

### C5.70 · Distances through 89

**Plain statement:** Under C5.69 there are no simultaneous squares in the range of C5.68. Every pair of Brown indices n,n+j with n≥10⁹ has j>√n/(17 log n). With P2.1 the pairs at distances ≤89 are exactly (4,5),(5,7),(4,7). This is conditional and concerns pairs only.

**Proof idea:** Under C5.69 the prime-ideal theorem of Grenié and Molteni supplies all three estimates in C5.68. A gap at most the proposed bound keeps $B\le j\log(n+j)$ in the excluded range. The gap bound is increasing and already exceeds 89 at $10^9$. At earlier starts the published computation through $10^9$ leaves only the three known indices, whose endpoints at these distances are also in the published range.

[Details](../docs/research/2026-12-12-three-exponents.md).

### C5.71 · The fourth-power exception

**Plain statement:** Assume [Dirichlet GRH](../ai/B3.15.md) and $B\le\sqrt n/107$. One ratio must be $z^4$ with $z=\sqrt2\thinspace v$, $v\in K$ of norm $1/2$. Every prime congruent to 3 or 5 modulo eight then occurs to even exponent in $R$. At gap three this requires $n+2\equiv0\bmod8$ or $\pm1\bmod16$.

**Proof idea:** The [quadratic splitting argument](C-small-field-tests.md) over the smaller cyclotomic base forces a norm-one square root in $K$ for exactly one ratio. The full base leaves only a fourth root outside $K$, since otherwise the fields would all be abelian and the smoothed estimates would apply. Its norm gives the valuation test. The reduced traces require $q$ square, $k$ a fourth power and $\sqrt q\thinspace D+\sqrt k$ square for the plus sign. For the minus sign use $p,\ell,C$ instead. For each fixed gap the forbidden residue classes of exact valuation one give density zero by the Chinese remainder theorem.

[Details](../docs/research/2026-12-12-dirichlet-gap.md).

### C5.72 · Many primes of exact valuation one

**Plain statement:** Fix 0<δ<1/2. For every sufficiently large n and every integer n^δ≤j≤√n there are ≫_δ j/log j primes r≡3 mod 8, 3j/4<r≤4j/5, with v_r((n+j)!/n!)=1. Unconditional.

**Proof idea:** Sum primes in the indicated progression with weight $\log r$. Differencing the oscillatory phases in a prime-sum decomposition gives uniform distribution of the fractional parts of $n/r$. On the first half-interval only one multiple of $r$ occurs. Where the analogous phase $n/r^2$ oscillates, multiples of $r^2$ have negligible weight. In the rest of the range one can count them directly by writing them as $m r^2$ with small $m$.

[Details](../docs/research/2026-12-12-dirichlet-gap.md).

### C5.73 · A forbidden interval under Dirichlet GRH

**Plain statement:** Assuming B3.15, for every fixed δ>0 and all sufficiently large n no Brown pair n,n+j has n^δ≤j≤√n/(108 log n). This leaves bounded and subpower gaps open.

**Proof idea:** The upper gap bound puts the factorial quotient in the range of C5.71. The lower bound makes C5.72 available for $0<\delta<1/2$, and the claimed interval is empty eventually for larger $\delta$. Any one prime supplied by C5.72 contradicts the valuation test.

[Details](../docs/research/2026-12-12-dirichlet-gap.md).

### C5.74 · The exceptional square root

**Plain statement:** At a fixed gap $j\ge2$ under Dirichlet GRH, a positive integer power exponent in $K$ of $\beta=z^2$ can only be one or three for sufficiently large $n$. If $R-1$ is fourth-power-free, $\beta$ is the least unit greater than one or its cube. At gap three the odd part of $R$ is seven modulo eight except possibly when $v_2(R)=3$ and the odd part is one modulo eight.

**Proof idea:** The trace has denominator the square of a fourth root of a divisor of $R-1$. Its denominator under iteration is an exact power. A forbidden exponent would produce a trace quotient whose primes split in a constrained abelian field. Their factorial weight under the smoothed prime estimate cannot contain that quotient. The two-adic alternatives follow by separating the parity of the numerator, with the exceptional even cell specified in the proof.

[Details](../docs/research/2026-12-12-traces.md).

### C5.75 · An explicit fifth-power test

**Plain statement:** Assume B3.15 and simultaneous squares as in C5.66, with log R≤0.45n^(3/10). Neither ratio is a fifth power in Q(√R), so every positive integer exponent divides 12. This covers the exponent test for gaps through ten, not their unconditional exclusion.

**Proof idea:** Every prime except five in the primitive factor would split in an abelian field of degree four. For the small primes use the necessary split condition in $\mathbb Q(\sqrt5)$ and a direct bound. For the two remaining ranges integrate the smoothed prime-ideal estimates in the quadratic and quartic fields. The contributions telescope, leaving a strict deficit even at $10^9$.

[Details](../docs/research/2026-12-12-fifth-power.md).

### C5.76 · What the valuation filter retains

In the inclusive windows of 100000 starts from 1, 100000 from 10⁹+1 and 1000000 from 10¹⁵+1, the even-valuation test of C5.71 for R=(n+1)(n+2)(n+3) retains 584, 189, 814 starts. Also removing squares in [n,n+4] leaves 527, 189, 814 respectively. Finite filter counts only, independent of the truth of GRH.

Run `python3 -I scripts/distances/gap_three_norms.py --large`. One implementation factors the terms in segments. Another enumerates both signs of $a^2-2b^2$ in a reduced range. They agree on the individual terms before the three-way intersection. The first interval is a control below the analytic cutoff. None of these counts is a count of Brown pairs.

[Details](../docs/research/2026-12-12-dirichlet-gap.md).

### C5.77 · An analytic cutoff four times smaller than C5.10

**Plain statement:** For every n≥250000000000000, at least one of n!+1 and (n+1)!+1 is nonsquare, unconditionally. This analytic bound uses no prefix search.

**Proof idea:** Set $R=n+1$ in C5.50. Even with class number one and the largest possible squarefree part, its upper bound would require $\sqrt n$ to be smaller than an explicit expression of logarithmic growth. At the endpoint the sides exceed 15.8 million and fall below 15.56 million respectively. Their ratio moves strictly farther apart as $n$ increases.

[Details](../docs/research/2026-12-12-adjacent-quotients.md).

### C5.78 · Two coprime factors of the multiplier minus one

**Plain statement:** For n≥10⁹ and n+1≤R≤(n/14)² integral, simultaneous squares 1+n!, 1+R n! force R−1 to be a product of two coprime positive integers neither dividing four. With P2.1, any adjacent Brown pair other than (4,5) starts at n with at least two distinct odd prime factors or divisible by eight with an odd prime factor.

**Proof idea:** In this range the class number bound is incompatible with the least-unit lower bound in C5.67, so neither ratio is a unit. The two traces show that neither $k$ nor $\ell$ can divide four. Any prime common to them divides $x$ and $y$, so exceeds $n$, while its square divides $R-1<n^2$. Thus $k,\ell$ give the required factorization. Set $R=n+1$ for the adjacent case and use [P2.1](../ai/P2.1.md) for the small starts.

[Details](../docs/research/2026-12-12-adjacent-quotients.md).
