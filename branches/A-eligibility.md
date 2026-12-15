# Eligibility for an upper square

**Precise statements and proofs.** Compare [PRO-02 §§7.1 and 7.7](../docs/research/2026-12-12-pro-02-fundamental-unit.md)
with [PRO-04 L6](../docs/research/2026-12-12-pro-04-square-neighbor.md),
and see [the interval analysis](../docs/research/2026-12-12-eligibility-intervals.md).
Set $F=n!=Ds^2$ with $D$ squarefree, $e_p=v_p(F)$ and
$U_p=F/p^{e_p}$. Call $p>2$ eligible if $e_p>0$ is even and
$(-U_p/p)=1$. Call 2 eligible when $e_2=4$ and $D\equiv3\bmod8$,
or $e_2\ge6$ is even and $D\equiv7\bmod8$.
Define $K$ by taking every eligible block $p^{e_p/2}$ at odd primes
and $2^{e_2/2-1}$ at 2 if eligible. Write $K_{\rm odd}$ for the
odd part. The eligibility frequencies at one prime are averages
over indices. They give no independence over primes at a chosen index.

### A9.38 Exact complete-block capacity condition

**Plain statement:** At a solution $n\ge4$ with $(m+1)/2=t^2$, $t\mid K$ and $4K^2(K^2-1)\ge F$. For any odd $p$ with positive even exponent, eligibility is equivalent to $-\prod_i d_i!$ being square modulo $p$ for the base $p$ digits $d_i$ of $n$.

**Proof idea:** From $F=4t^2(t^2-1)$ each odd prime of $t$ takes exactly half its exponent in $F$. After stripping that exponent the negative cofactor is a square modulo $p$. At an even $t$ the remaining odd unit has squareclass $t^2-1$ modulo eight. This gives the two dyadic cases and hence the capacity by monotonicity. Stripping the odd-prime multiples recursively by Wilson gives $U_p\equiv(-1)^{e_p}\prod d_i!\bmod p$, recovering N4.26 at level one.

**Lean:** [`Brocard.Upper.upper_capacity`](../lean/Brocard/Arithmetic/UpperCapacity.lean) proves the divisibility and size bound at a solution and the digit test. The more general `quartic_capacity` needs only the quartic identity.

### A9.39 Exact Fourier count on prime-power intervals

**Plain statement:** Set $A=\lceil L/2\rceil$, $B=\lfloor L/2\rfloor$, $S=\sum_{d<p}\chi_p(d!)$, $T=\sum_{d<p}(-1)^d\chi_p(d!)$ from digit zero and $\epsilon=\chi_p(-1)$. For $L\ge1$ the count on $0\le n<p^L$ is $(p^L+p^A+\epsilon(S^L+S^AT^B))/4-(p+\epsilon S)/2$.

**Proof idea:** Expand the parity and digit-sign indicators, using $e_p\equiv\sum i d_i\bmod2$. The alternating digit positions give $T$ in the mixed term, and the others give $S$. Subtract the indices below $p$. Both nontrivial digit sums have magnitude at most $p-2$, since both signs occur. Aligned blocks with fixed prefix only change term signs. This alone gives uniform density $1/4$ on initial intervals of length $X$ for $p\le P$ when $P\log P=o(\log X)$.

### A9.40 Dyadic eligibility from the 32-state digit system

**Plain statement:** The dyadic eligibility set has natural density $1/8$. The only contribution with $e_2=4$ is $n=7$.

**Proof idea:** Track $n\bmod4$, the valuation parity and $U_2\bmod8$. Each state has two incoming binary edges and two outgoing edges. From residue zero the words 100, 1100 and 10100 change the last two components by $(1,3),(0,7),(0,5)$, generating all eight possibilities. Two final bits prescribe the residue. Padding through the zero loop gives an irreducible aperiodic doubly stochastic chain, hence uniform limiting frequencies on binary blocks and initial intervals. Four states qualify beyond seven. Compare A9.25–27.

### A9.41 Capacity and digit checks through ten thousand and on full digit blocks

**Plain statement:** From 4 to 10000 the capacity test retains exactly $7,48,49,78,96,192,480,526,1162,1440,1920,2436$. On $[0,2^{20})$ dyadic eligibility holds at 131073 indices.

**Computation:** Compare explicit kernels and Euler characters with Legendre valuations and digit products, then compare the digit states by separate recurrences. The generic dyadic count 131072 gains the qualifying row at seven. Formula (C7) confirms the odd counts on five full blocks. All 99 controls $4t^2(t^2-1)$ for $2\le t\le100$ pass. A survivor needs further tests.

### A9.42 Extremes of the eligibility frequency on translated intervals

**Plain statement:** For each $0<\epsilon<1$ and all odd primes $p\le H^{2-\epsilon}$, the supremum and infimum of eligibility frequencies on $[A,A+H)$ over integers $A\ge0$ are $1/4\pm g(H/p)/(4H/p)+O_\epsilon(H^{-c_\epsilon})$, respectively. Here $c_\epsilon>0$ and $g(x)=x$ through 2, then $2-\operatorname{dist}(x,2\mathbb Z)$. The infimum formula also holds at $A=0$.

**Proof idea:** At $p\le H^{1/4}$, combine the even digit positions with a character-sum saving on each full digit. Otherwise split into blocks of length $p$. Each eligible valuation contributes half the sampled block up to the incomplete factorial character error. The valuation sign alternates except at one and at multiples of $p$. The exceptional joins cost little when $H>p(p-1)$. Otherwise at most one lies inside, giving the extremal integral $g$. Starts $0$ and $p(p-1)$ attain the signed extremes of that integral.

### A9.43 Precisely which prime cutoffs give uniform density one quarter

**Plain statement:** For real $P(H)\ge3$ the eligibility frequencies converge uniformly to $1/4$ for all odd primes through $P(H)$ and all nonnegative interval starts if and only if $P(H)=o(H)$. The same equivalence holds for initial intervals alone. For every $H$ a larger prime can give frequency one.

**Proof idea:** The function $g$ in A9.42 is bounded by two. Conversely on a subsequence with $P(H)\ge\delta H$ and $0<\delta\le1$, Bertrand supplies an odd prime between $\delta H/2$ and $\delta H$. The initial interval then loses at least $\delta/8$ up to the vanishing error. For a control choose a prime $p>2H$ that is 1 modulo eight and every odd prime through $H$. At $2p+j$ with $0\le j<H$ the stripped unit is $2j!$ and $-2j!$ is square by reciprocity.

### A9.44 Absolute character biases summed over the prime set

**Plain statement:** Let $D_p$ subtract half the positive even valuation frequency from the eligibility frequency over any $H$ consecutive nonnegative indices. Uniformly for $Y\ge H\ge3$, $\sum_{2<p\le Y}\frac{\log p}{p-1}|D_p|\ll H^{-c}+Y^{1/8}(\log(2Y))^{1/4}H^{-1/4}$ for some $c>0$.

**Proof idea:** The character part of the proof of A9.42 gives power savings through $H$. Above it, sum the incomplete-block estimate over dyadic bands whose total weight is bounded using a central binomial coefficient. The estimates hold for every prefix with the original error budget. On intervals inside $[X,2X)$ with $H/(\sqrt X\log X)\to\infty$, partial summation therefore compares the mean of $\log K_{\rm odd}/n$ with one quarter of the actual positive even block weight divided by $n$, to $o(1)$. The absolute values can still be taken before adding across primes.

### A9.45 Equivalence with the dyadically adjusted exceptional set

**Plain statement:** For $n\ge4$ put $W''=F/(4K^2)$. The capacity test passes exactly when $F\ge4W''(W''+1)$. The number of passes on any $Z$ consecutive indices in $[X,2X)$ is $O(Z^{3/4}\exp(C(\log X)^{3/4}))$ for large $X$.

**Proof idea:** The odd part of $W''$ is $W'$ of B5.38 because odd eligible primes are exactly its missing blocks. The dyadic factor is one when eligible and $2^{e_2-2}$ otherwise. The capacity inequality reduces to $K^2\ge W''+1$. Substitute back and use $W''\ge W'$ to apply B5.38. The interval count is for this necessary condition alone.

### A9.46 Exact best translated interval with at most one digit wrap

**Plain statement:** For odd prime $p$ and $1\le H\le p$, the maximum eligibility frequency over translated intervals is $1/2+\max_j(|S(I_1)|+|S(I_2)|)/(2H)$, where $I_1,I_2$ split the cyclic interval of length $H$ starting at $j\bmod p$ at the wrap and $S(I)=\sum_{d\in I}\chi_p(d!)$.

**Proof idea:** Each piece lies in a single valuation block, bounding its contribution by half the length plus half the magnitude of the factorial sign sum. Start at $bp^4+mp^2-p+j$ for $0\le b<p$ and $1\le m<p$. Both blocks have positive even valuation. Choose $m$ to prescribe the ratio $\chi_p(-m)$ of the two signs, then $b$ to set the common sign. This attains the upper bound. The minimum is zero at start zero.

### A9.47 Exact length of the longest run of eligible indices

**Plain statement:** Let $R_p$ be the longest consecutive run of nonzero quadratic residues modulo an odd prime $p$ within $1,\ldots,p-1$. Let $u_p,v_p$ be the lengths of those starting at 1 and ending at $p-1$, with zero for a missing run. The longest interval of eligible indices has length $\max(R_p+1,u_p+v_p+2)$.

**Proof idea:** Within one digit block the factorial sign stays constant precisely when all intervening multipliers are squares. Thus one may use a longest run and its preceding digit. Across a wrap use the two endpoint runs and a preceding digit in each piece. A nonresidue separates the runs, so the total is at most $p$. A9.46 realizes both constructions, including all three digits at three. No complete digit block qualifies since the factorial signs take both values. Thus no run can cross two boundaries and the bound holds without a length restriction.
