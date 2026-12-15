# Removing primes and matching nested orders

**Precise statements and proofs.** See [Period and support, §§2–3](../docs/research/2026-12-12-period-and-support.md).
Use [the notation of V1.16–27](V-binomial-returns.md).
In particular $F=n!=Ds^2$, $n\ge4$, $k=\lfloor n/2\rfloor$,
$C=F/(k!)^2=Df^2$, with $D>1$ squarefree. $W_z$ denotes the
product of the complete prime-power blocks of $F$ at primes of $z$.
In V1.31–32 the coefficients $B_j$ are taken at the **bottom**
order $\mathbb Z[\sqrt F]$. The precision and the length are fixed
before choosing the multipliers.

### V1.28 Exactly which enlarged integer orders contain the square root

**Plain statement:** Write $C=Df^2$ with $D$ squarefree. For a solution, if $(m+1)/2$ is nonsquare no $\mathbb Z[\sqrt{C/g^2}]$, $g\mid f$, contains a totally positive square root of the Brown unit. If $(m+1)/2=u^2$, precisely the multiples of $g_\ast=\prod_{p\mid u}p^{v_p(f)}$ do.

**Proof idea:** A totally positive square root must have first coordinate $u$ since squaring gives $2u^2-1$. Its second coordinate in the order is $gk!/(2u)$, integral exactly when $\gcd(u,C/g^2)=1$ by the norm and $F=4u^2(u^2-1)$. Every prime of $u$ misses $D$, so one must delete its entire power from $f$. The fraction of orders containing the root is $\prod_{p\mid u}(1+v_p(f))^{-1}$. At seven one needs $g_\ast=2$.

**Lean:** [`Brocard.Orders.order_threshold`](../lean/Brocard/V/OrderThreshold.lean) The file also proves the support, divisor count and bound for the threshold.

### V1.29 How much support a change of generator must delete

**Plain statement:** For $L=\log n$ at sufficiently large solutions with square upper factor one has $\sum_{p\mid g_\ast}v_p(F)\log p=(\log2-1/2+o(1))\log F$ and $\omega(g_\ast)\ge\sqrt n\exp(-C_0 L^{3/4})$ for an absolute $C_0$.

**Proof idea:** After the minimal deletion the support weight lies between $W_D$ and $4(u^2-1)$. Thus it retains only $O(nL^{3/4})$ logarithmic mass outside $D$. Compare with $W_C$ for the first formula. On $(\sqrt n e^{-JL^{3/4}},\sqrt n e^{-L^{3/4}}]$ both Legendre quotients are odd on a quarter of the mass asymptotically by Sander and partial summation. Take $J$ sufficiently large. Those primes miss $D$, so at least $nL^{3/4}$ mass there is deleted. Divide by the maximum weight of a block in that band.

### V1.30 Uniform quantitative exception bound across all enlargements

**Plain statement:** For all sufficiently large Brown indices the fraction of $g\mid f$ giving nonprimitivity is at most $2^{-\sqrt n\exp(-C_0(\log n)^{3/4})}$. Removing fewer than $\sqrt n\exp(-C_0(\log n)^{3/4})$ support primes preserves primitivity.

**Proof idea:** By A6.94 only exponents one and two in the maximal order remain in this range. A proper power in any intermediate group therefore means a square. Apply V1.28. Every prime of $g_\ast$ costs at least a factor two in the divisor count and must disappear entirely from the radicand. V1.29 gives the bound, refining the fixed-power form of V1.8 and PRO-03-L11.

### V1.31 Exact isometry of odd exponents at every factorial prime

**Plain statement:** For a bottom generator $\beta=A+B\sqrt F$ with $(B,F)=1$, write $\beta^j=A_j+B_j\sqrt F$. For $n\ge5$, positive odd $i>j$ and every $p\le n$, $v_p(B_i-B_j)=v_p(i-j)$.

**Proof idea:** Use $B_i-B_j=2A_{(i+j)/2}B_{(i-j)/2}$. The scalar coordinate is a unit at every internal prime and A6.65 gives the exact remaining valuation, including at three for $n=5$. For any $n$-smooth $N$ this makes the odd classes modulo $\operatorname{lcm}(N,2)$ map bijectively to classes modulo $N$ with oddness required when $N$ is even. The source and target have the same size.

**Lean:** [`Brocard.Orders.odd_isometry`](../lean/Brocard/V/OddIsometry.lean) also proves the induced bijection of odd residue classes, including the quotient at two.

### V1.32 Indistinguishable embedded generators in nested chains with opposite outcomes

**Plain statement:** For $n\ge4$ with the seed in V1.22, any prescribed $n$-smooth precision and any finite length admit arbitrarily large nested multipliers $R$ equal to one at that precision. In all chains $R^2 C_j$ the identical embedded unit generates every row with coordinates congruent to $j!$ at that precision. Only the largest $R$ gives $R^2F+1$ square.

**Proof idea:** Take $N$ the least common multiple of the precision and $F$. Pick odd $i>1$ with $B_i=1\bmod N$. At indices $i_s=i(1+2N)^s$ the coefficients $q_s=B_{i_s}$ form a strict divisibility chain and remain one modulo $N$, also at four. For a later exponent $j$ divide $B_j$ by each $q_s$ and include $B_j$ itself. The row coefficients are $q_s$ times the desired factorial or the factorial itself. V1.21 gives simultaneous primitivity for large $j$. A square at any proper multiplier would supply a smaller generator. The altered heights and exterior support distinguish them.

**Lean:** [`Brocard.Orders.nested_dilations`](../lean/Brocard/V/NestedDilation.lean) constructs the nested tower at any prescribed length and preserves the embedded generator.
