# The resolution of the consecutive-triple bound

Throughout, $P_n=\prod_{p\le n}p$, $\vartheta(n)=\log P_n$, $T=2^{90}$, $M=2^T$ and $K_0=2^M$. All unmarked logarithms are natural. At a hypothetical solution put $b=(1+\sqrt{n!+1})/2$. For $n\ge4$, $4(b-1)b=n!$ and $\operatorname{rad}((b-1)b)=P_n$. The explicit rational abc inequality used below is [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality): it was announced without a published proof, the released archive states it with a proof placeholder, and this project assumes it. Conditional on E1.43 at $j=0$, $b\le K_0 P_n^2$. The following height comparison also makes sense at a nonsolution, with $b$ interpreted as a real number. It pinpoints what this particular necessary test can exclude.

### E1.29 How closely can the adjacent abc triple locate the last index?

**Plain statement:** Put

$$
d_0=89+5/\log2,\quad d_1=d_0-\frac{d_0}{T\log 2},\quad
d_\pm=d_1\pm\frac{10000}{T^2},\qquad U_\pm=\frac{2M}{T-d_\pm}.
$$

Conditional on E1.43 at $j=0$, every solution satisfies $n<U_+$. In particular $n<2M/(T-96.213475204445)$. Conversely, and without any hypothesis, every integer $4\le n\le U_-$ passes the numerical test $b\le K_0P_n^2$. The relative width $(U_+-U_-)/U_-$ is below $20001/T^3$, about $1.05\times10^{-77}$. This is an upper bound on what further sharpening of this single numerical test can gain. Compared to E1.22's strongest rational bound, the relative improvement is approximately $(99-d_0)/T=2.25\times10^{-27}$. Its rounded dyadic bound had an additional factor of nearly two.

**Proof idea:** Let $A=2M/T=2^{T-89}$. If $4\le n\le A$, then $n!\le n^n\le (2^T)^n\le 2^{2M}=K_0^2$, which implies $b<K_0$ since $K_0\ge2$. For $n\ge A$ compare

$$
J(n)=\frac{2\log b-2M\log2-4\vartheta(n)}n,\qquad
g(n)=\log n-5-\frac{2M\log 2}{n}.
$$

Dusart's Theorem 4.2 gives $|\vartheta(n)-n|<0.2n/\log^2 n$ for $n\ge3594641$. The factorial obeys
$1\le\log n!-(n\log n-n)\le1+\log n$ by comparison with the integral of $\log x$. Moreover $2\log b=\log n!-\log4+2\operatorname{arsinh}(1/\sqrt{n!})$, whose last term lies between 0 and 2. Therefore

$$
|J(n)-g(n)|\le (\log n+5)/n+0.8/\log^2 n < 5/T^2.
$$

Indeed $A>T^6$, $\log A>T/2$, and $(\log n+5)/n$ decreases in this range. [Dusart, Theorem 4.2](https://doi.org/10.1007/s11139-016-9839-4) · [Tabulated bound](https://math.colgate.edu/~integers/s52/s52.pdf#page=5)

The function $g$ increases. At $U(d)=2M/(T-d)$ it is exactly $(d-d_0)\log2-\log(1-d/T)$. For $d=d_1+\eta/T^2$, $\eta=\pm10000$, use $0<d<97$ and

$$
0\le-\log(1-z)-z\le z^2/[2(1-z)],\quad z=d/T.
$$

The difference $|g(U(d))-\eta\log2/T^2|$ is less than $5200/T^2$: indeed $|(d-d_0)/T|<200/T^2$, and the displayed second-order remainder is below $5000/T^2$. Since $10000\log2>6900$, $J(n)<0$ for $A\le n\le U_-$ and $J(n)>0$ for $n\ge U_+$. This proves both inequalities. The decimal corollary can be checked without floating-point assumptions by bracketing $\log2=2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)$; 25 terms suffice, using a geometric upper bound for the tail.

**Other parameters of E1.43 on this triple.** On the entire incumbent range $n<2^{T-88}<M$ one has $P_n\le4^n$, so $K_0P_n^2<2^{5M}$. But already $K_1=2^{M^{4096}}>2^{5M}$, and the constants increase with $j$. Thus all higher parameters give larger right-hand sides at every remaining index. An improvement by a whole dyadic exponent needs different information from this optimization.

### E1.30 Sharp sufficient constants after a verified search

**Plain statement:** Suppose that at a solution beyond a search frontier $N$ one can establish the restricted estimate $b\le C P_n^s$. The bounds below on $C$ suffice to classify every index beyond that frontier. Each listed exponent is the largest integer $E$ for which $C=10^E$ passes the comparison with $\sqrt{n!}/(2P_n^s)$ on the whole remaining tail.

| Search input $N$ | $s$ | Minimizing index | Sufficient $C$ |
|---:|---:|---:|---:|
| 110000, project P4 and R3.23 | 1 | 110001 | $10^{205778}$ |
| 110000 | $3/2$ | 110001 | $10^{181970}$ |
| 110000 | 2 | 110001 | $10^{158162}$ |
| $10^9$, Berndt–Galway | 1 | 1000000001 | $10^{3848571756}$ |
| $10^9$ | $3/2$ | 1000000001 | $10^{3631431251}$ |
| $10^9$ | 2 | 1000000009 | $10^{3414290746}$ |

**Proof idea:** Write $Q_{2s}(n)=n!/(4P_n^{2s})$. A solution forces $Q_{2s}(n)<C^2$. For $1\le s\le2$, in each 210-step interval above 100000 at most 48 new primes occur, since $\varphi(210)=48$. Hence

$$
Q_{2s}(n+210)/Q_{2s}(n)\ge (n+1)^{210}/(n+210)^{192}>1
$$

for $n\ge100001$. For instance, $n+210<2(n+1)$ and $(n+1)^{18}>2^{192}$. It is enough to compare the next 210 values exactly. At slope 2 the unique minimum beyond $10^9$ occurs nine steps later. At smaller slopes, ratios to this minimum only increase for later indices. The other eight indices satisfy the slope-two comparison with the first index, except the ninth which crosses it; the ratios at positions 2 through 8 likewise can only increase as the slope decreases. Thus **the whole tradeoff** for $1\le s\le2$ uses just the first and ninth positions. The switch is at

$$
s_\ast=
\frac{\log\prod_{i=2}^{9}(10^9+i)}
 {2\log((10^9+7)(10^9+9))}
 =1.999999999758725289\ldots .
$$

For $s<s_\ast$ the minimum is at $10^9+1$; for $s>s_\ast$ it is at $10^9+9$, and they tie at $s_\ast$. At the local frontier the first index wins already at slope two and hence throughout the interval. These are sufficient targets for a family-specific bound. The global constant $K_0$ of E1.43 at slope two is immensely larger, so E1.43 does not supply them.

At $10^9+9$ the certified interval for $\log_{10}\sqrt{Q_4}$ is $[3414290746.755552,3414290746.755554]$. The standard-library program uses a weighted Eratosthenes sieve on the $O(\sqrt n)$ distinct floor quotients. Initialize the count at $v$ to $v-1$ and the log sum to $\log(v!)$. At prime $p$, for $v\ge p^2$ put $u=\lfloor v/p\rfloor$. Removing $p$ times the still-surviving integers in $(p-1,u]$ subtracts their count times $\log p$ plus the difference of their log sums. Descending $v$ preserves the previous-stage values. Robbins's inequalities initialize the large factorials by differences from $\lfloor\sqrt n\rfloor!$, eliminating the Stirling constant. Every operation rounds outward in fixed-point arithmetic. An optional second path (`--gmp-check`) constructs the full GMP primorial, uses directed MPFR log-gamma and logarithms, and verifies the finite window minima by products from the initial endpoint. It needs the gmpy2 package, which is not an approved tool in this workspace, so the three constants at $10^9$ rest on the standard-library program alone. The three constants at 110000 also agree with a comparison of plain big integers in `tests/test_computed_claim_scripts.py`. [Robbins, inequalities (1)–(2)](https://heuklyd.github.io/papers/pdf/Robbins-1955.pdf) · [Berndt–Galway search](https://doi.org/10.1023/A:1009873805276)

Run the published-frontier calculation with `python scripts/geometry/height_threshold.py`; use `--frontier 110000` for the local data. The optional path is `uv run --no-project --with gmpy2==2.3.2 python scripts/geometry/height_threshold.py --gmp-check`; it downloads gmpy2 and needs the owner's approval first. Without the package the option stops with a message.

### E1.31 Translating a proposed abc constant into an index

**Plain statement:** Suppose $C\ge1$, $s\ge1$, and that at a solution with $n\ge4$ one has $b\le C P_n^s$. Write $c_0=1.00000075$ and $H=2\log C+\log4-1$. Then

$$
n<\frac{H}{W_0(H e^{-1-2sc_0})},
$$

where $W_0(x)$ is the positive solution of $w e^w=x$ for $x>0$. At fixed $s$ the right side is asymptotic to $2\log C/\log\log C$ as $C\to\infty$. This estimates the value of improving the constant at any proposed slope.

**Proof idea:** From $n!<4b^2$, $\vartheta(n)<c_0 n$ and the integral factorial bound, $n(\log n-1-2sc_0)<H$. The left side is nonpositive up to $e^{1+2sc_0}$ and increases strictly thereafter. Substituting $n=e^{1+2sc_0+w}$ gives the stated positive root. For the asymptotic, $W_0(x)+\log W_0(x)=\log x$ gives $W_0(x)\sim\log x$. [Platt and Trudgian, Corollary 2](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=2)

**Verification scope.** A standalone Lean file checks two elementary power comparisons in E1.29; it compiles with `lake env lean` under Lean 4.24.0 and the pinned Mathlib, and is outside the project build and axiom audit. The analytic error bound, the sieve proof and the inversion have written proofs. [Lean source](../lean/HeightCutoffBoundary.lean)

### E1.39 Nearly the same bound from a vanishing fraction of the factorial primes

**Plain statement:** Suppose $a,a+1$ are positive $n$-smooth integers, $B=a(a+1)$, $n\ge4$. Require only $v_p(B)\ge v_p(n!/4)$ for primes $p\le y$. Write $T=2^{90}$ and $M=2^T$. Conditional on E1.43 at $j=0$ (exponent two, constant $K_0=2^M$), the following bounds hold even when $B$ has arbitrary size.

| Which factorial valuations are required? | Necessary bound on $n$ |
|---|---:|
| $p\le\lfloor\sqrt n\rfloor$ | $n<4M/(T-108)$ |
| $p\le\lfloor n/\log_2 n\rfloor$ | $n<2M/(T-185)$ |

The second bound exceeds the upper cutoff of E1.29 by a relative amount of about $7.17\times10^{-26}$. By the prime number theorem the fraction of all primes through $n$ retained here is asymptotic to $1/\log_2 n$. Only lower bounds for their valuations enter the hypothesis. For instance $224\cdot225=5(8!/4)$ satisfies the second row at $n=8$. Methods for this larger family can use divisibility while leaving the exact product and the allocation of primes above $y$ free. [Earlier fixed-prime estimates](E-two-prime-obstruction.md) · [Examples from complete smooth-neighbour tables](T-smooth-profiles.md)

**Proof idea:** Write $R=\operatorname{rad}(B)$ and $E=B/R$. Under E1.43 at $j=0$ the adjacent triple gives $E<K_0^2R^3\le K_0^2P_n^3$. For **any** partition $t_1+\cdots+t_k=n$ with $1\le t_i\le y$, the product of the $t_i!$ divides $n!$ by the multinomial identity. It is supported on primes through $y$. The valuation hypotheses therefore give

$$
E\ge\frac{\prod_i t_i!}{4P_y}.
$$

At each controlled prime, passing from $B$ to $E$ removes at most one copy, and passing from $n!$ to $n!/4$ removes exactly two copies of 2. This also proves the same inequality for any list of blocks of total length at most $n$.

For $y=\lfloor\sqrt n\rfloor$, take $k=\lfloor n/y\rfloor$ blocks of length $y$ and put $x=\log_2 n$. For $n\ge2^{20}$ use $y\ge\sqrt n/2$, $ky\ge n-y$, $y!\ge(y/4)^y$ and $P_y\le4^y$. Then

$$
\log_2 E\ge(n-y)(x/2-3)-2y-2\ge n(x/2-4).
$$

Indeed $y(x/2-1)+2<n$, since $x/\sqrt n$ decreases for $n\ge2^{20}$. From $\log_2 E<2M+6n$ obtain $n(x-20)<4M$. If $n\ge4M/T$, then $x\ge T-88$ and the desired bound follows. All smaller indices already satisfy it.

For $y=\lfloor n/x\rfloor$, it suffices to consider $n\ge2M/T$. Set $k=\lceil n/y\rceil$ and split $n$ into $k$ blocks differing in size by at most one. Every block has length at most $y$. Convexity of $t\log t$, $t!\ge(t/e)^t$ and $P_y\le4^y$ give

$$
\frac{\log_2 E}{n}\ge x-\log_2 k-\log_2 e-\frac{2y+2}{n}.
$$

Here $x\ge T-89$, $k\le x+2$ since $x^2<n-x$, and $y/n\le 1/x$. Thus $\log_2 k-\log_2 x+(2y+2)/n<0.001$. The global prime estimate gives $3\log_2 P_n/n<3(1.00000075)/\log 2<4.329$, and $\log_2 e<1.443$. Consequently $n(x-\log_2 x-5.773)<2M$. Since $x-\log_2 x$ increases and $\log_2(T-89)<90$, its value is greater than $T-179$. The stated bound follows. [Platt–Trudgian, Corollary 2](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=2)

### E1.40 Improved bounds from two, ten or eleven fixed prime valuations

**Plain statement:** Suppose $a,a+1$ are $n$-smooth, $n\ge4$, and require $v_p(a(a+1))\ge v_p(n!/4)$ only at the primes in the indicated set. Write $M=2^{2^{90}}=\log_2K_0$. Conditional on E1.43 at the parameter $j$ shown in each row, the bounds are

| Prime set | Parameter $j$ of E1.43 | Upper bound on $n$ |
|---|---:|---:|
| $2,3$ | 8 | $70\log_2 K_8$ |
| All primes through 29 | 0 | $54M$ |
| All primes through 31 | 0 | $10M$ |

The first two improve the earlier constants $128$ and $64$ in E1.28. Adding the valuation at 31 improves the ten-prime estimate by more than a factor of five. These bounds apply to a larger family than the exact factorial equation.

**Proof idea:** Put $S=\sum_{p\text{ selected}}\log(p)/(p-1)$. Legendre's digit formula gives $\log E\ge n S-\pi(31)\log n-2\vartheta(31)-\log 4$ for $E=a(a+1)/\operatorname{rad}(a(a+1))$. At $n\ge2^{20}$ the subtracted terms cost less than $0.0003n$, by monotonicity of $\log n/n$ and $P_{31}\le4^{31}$. E1.26, applied to the inequality E1.43 at parameter $j$, gives $\log E<2\log K_j+(1+2/(j+1))\thinspace1.00000075 n$. The three values of $S$ exceed $1.2424$, $3.026$ and $3.14$, respectively. Subtract the slope and the error from each lower bound. The remainders exceed $2\log2/70$, $2\log2/54$ and $2\log2/10$. Smaller indices already satisfy the claimed bounds. The rational-series method in E1.28 verifies these short log sums. [Earlier theorem and log enclosure](E-two-prime-obstruction.md#e128-explicit-cutoffs-from-two-or-ten-fixed-primes)

### E1.41 The entire upper half of the primes can be discarded at zero cost

**Plain statement:** Suppose $a,b=a+1$ are positive $n$-smooth integers, $n\ge4$. For each prime $p\le n/2$ require $v_p(ab)\ge v_p(n!/4)$. If $b\le C R^s$ for $R=\operatorname{rad}(ab)$, $C\ge1$, $s\ge1$, then

$$
b_n:=\frac{1+\sqrt{1+n!}}2\le C P_n^s.
$$

This is the **exact** height comparison for a Brown pair, including its finite-size correction. Taking $C=K_0$, $s=2$ (the case supplied by E1.43 at $j=0$) transfers the full E1.29 upper bound, with its dependence on E1.43, to these smooth neighbours. The displayed implication itself uses no hypothesis beyond $b\le CR^s$. A near match to the size of the bound was sufficient in E1.39. Here the numerical test agrees at every index.

**Proof idea:** Every prime $n/2<p\le n$ occurs exactly once in $n!/4$ (for $n\ge4$ these primes are odd). Since $\operatorname{rad}(n!/4)=P_n$, the controlled prime powers alone imply $E=ab/R\ge n!/(4P_n)$. On the other hand

$$
E\le C^2 R^{2s-1}-C R^{s-1}\le C^2 P_n^{2s-1}-C P_n^{s-1}.
$$

The first inequality uses monotonicity of $b(b-1)$ for $b\ge1$. The second follows because $C t^{s-1}(Ct^s-1)$ is a product of nonnegative nondecreasing functions on $t\ge1$. Multiply by $4P_n$ and solve the quadratic inequality for $b_n$. This gives exactly the desired conclusion. For $n=8$, $a=224$ meets all required depths and $a(a+1)=5(8!/4)$, so the hypotheses genuinely admit nonfactorial products. [Valuation example](T-smooth-profiles.md)

The same standalone Lean file checks the integer product transfer in the last step, with the radical multiple and height inequality as hypotheses. [Lean source](../lean/HeightCutoffBoundary.lean)
