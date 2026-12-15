# Three tests of a balanced split

Let $n\ge4$, $T=n!/4$, $M=\log T$, $d=\pi(n)$ and $w_p=v_p(T)\log p$ for primes $p\le n$. Every choice of signs $s_p\in\lbrace1,-1\rbrace$ gives an ordered coprime split $uv=T$. Its logarithmic imbalance is $z=\sum_p w_p s_p=\log(u/v)$, using $u$ for the positive signs. This section tests what would be needed to deduce global information from one exceptionally small imbalance. It uses no hypothesis on the distribution of solutions.

## 1. Small ball probabilities and the spacing threshold

For any two distinct sign choices let $U,V$ be the products over the changed coordinates in each direction and $D=\log(UV)$ the weighted Hamming distance. Then

$$
|z-z'|=2|\log(U/V)|=4\operatorname{arsinh}\frac{|U-V|}{2\sqrt{UV}}
 \ge 4\operatorname{arsinh}\frac{1}{2\sqrt T}.
$$

Equality occurs only if $UV=T$ and $|U-V|=1$, and conversely these conditions give equality. Thus the exact spacing endpoint is attained precisely by complementary sign choices at a solution. In particular with independent fair signs the probability of $|z|\le 2\operatorname{arsinh}(1/(2\sqrt T))$ is exactly $2^{1-d}$ for a solution and zero otherwise.

More generally, fix $\alpha>0$. Let $B_\alpha$ be the maximum number of sign choices in any interval of length $2T^{-\alpha}$. Then

$$
B_\alpha\ll_\alpha 1\quad(\alpha>1/4),\qquad
 B_{1/4}\ll\log n,\qquad
 \log B_\alpha\ll_{\alpha} n^{1-4\alpha}/\log n\quad
 (0<\alpha<1/4).
$$

Indeed by the first inequality before replacing $UV$ with $T$, any two choices in such an interval have $D\ge2\alpha M-O(1)$, since $\sinh x\le2x$ for $0\le x\le1$. In a subfamily of $K$ choices that agree on all primes through $y$, let $W$ be the total weight of the free coordinates. Sum the distances over unordered pairs. If a column has $b$ positive signs it contributes $b(K-b)w_p\le K^2 w_p/4$. Thus

$$
\binom K2(2\alpha M-O(1))\le K^2 W/4 .
$$

For $\alpha>1/4$ leave all coordinates free. For $\alpha=1/4$ fix just the sign at two, costing two classes but removing weight $(n-O(\log n))\log2$ from $M\asymp n\log n$. For the last case take $y=Cn^{1-4\alpha}$ with $C$ sufficiently large. Legendre's formula and the prime estimates in [the period proof, (4)](2026-12-11-spectral-periods.md) give $W=M-n(\log y-\gamma+o(1))=4\alpha M-n(\log C+1-4\alpha-\gamma+o(1))$, where $\gamma$ is Euler's constant. The same pair bound gives $O_\alpha(\log n)$ choices per class. There are at most $2^{\pi(y)}$ classes. In particular for every fixed $\alpha>0$, the concentration probability is $2^{-d+o(d)}$ even at the best center. This uses $\pi(n)\gg n/\log n$ and the prime number theorem.

A polynomial-in $d$ lower bound on the probability would be exponentially too large. See H. Nguyen and V. Vu, *Optimal inverse Littlewood–Offord theorems*, Adv. Math. 226 (2011), Theorem 2.8, [preprint](https://arxiv.org/pdf/1004.3967#page=8). Rescaling the coefficient vector and the radius by the same norm leaves this issue unchanged. The observation concerns that hypothesis at these radii. It puts no restriction on applying inverse results at much larger radii if a further argument returns to the small scale.

## 2. A two-state obstruction in the energy model

For the single-spin flip Metropolis chain at inverse temperature $\beta>0$, choose a prime uniformly, flip its sign and accept an increase $\Delta$ in $z^2$ with probability $\exp(-\beta\Delta)$. Always accept a nonincrease. The stationary mass is proportional to $\exp(-\beta z^2)$ by direct detailed balance. Opposite spins here mean complementary sign vectors. Conditioning on every other coordinate, the ratio of the product of the two same-sign masses to the product of the two opposite-sign masses at $p,q$ is $\exp(-8\beta w_p w_q)<1$. This violates the ferromagnetic lattice inequality on every two-spin face. Changing signs of the variables cannot reverse every interaction when there are at least three, since each pair would need opposite changes.

For every sufficiently large $n$, the spectral gap $1-\lambda_2$ with eigenvalues in descending order satisfies

$$
1-\lambda_2 \le 2\exp[-4\beta\log(n/2)(\log(n/2)-\log2)].
$$

This holds on the entire sequence regardless of whether a complementary pair is consecutive.

First there is a row with $|z|\le\log2$ for all large $n$. Reserve and arbitrarily match the same number $\gg n/\log n$ of primes in $(.51n,.60n]$ and $(.90n,n]$, available by the prime number theorem. Each pair can be assigned opposite signs to contribute either sign of an amount between $\log(3/2)$ and $\log 2$. The remaining primes through $\sqrt n$ have weights at most $n\log2$, since $\log t/(t-1)$ decreases. Assign them greedily against the current sum, leaving magnitude at most $n\log2$. Those above $\sqrt n$ still available have individual weights $O(\sqrt n\log n)$ and total weight $(1/2+o(1))n\log n$ by the same elementary estimates, since the reserve costs $O(n)$. Continue greedily until they are exhausted. The residual magnitude is now $O(\sqrt n\log n)$ because a step reduces the magnitude by its weight until the first crossing of zero, and afterward the maximum step bounds it. Greedily use the reserved differences, whose total dominates this error. The same argument gives the claimed row.

Fix a row of least absolute imbalance. Since each odd prime with $k=\lfloor n/p\rfloor$ satisfies $p^k\ge p\thinspace2^{k-1}\ge p(k+1)/2>n/2$, and the dyadic block is eventually larger too, a flip costs at least $4\log(n/2)(\log(n/2)-\log2)$ in energy. The row has stationary mass $\pi\le1/2$ by global sign reversal. For its indicator the inner product with identity minus the transition operator is $\pi$ times its exit probability and the variance is $\pi(1-\pi)$. Subtract the mean and expand in an orthonormal eigenbasis of the reversible matrix to see that this quotient bounds $1-\lambda_2$ from above. This proves the estimate. A slow rate at low temperature therefore cannot, by itself, identify a solution.

The full partition sum at $\beta=T/n$ does distinguish the two cases. At a solution the two ground states alone contribute at least $2\exp(-1/n)$ because $2\operatorname{arsinh}(1/(2\sqrt T))\le1/\sqrt T$. Otherwise every gap $|u-v|$ exceeds $n$, since it is coprime to $T$ and cannot be zero or one. Consequently $|z|\ge 2\operatorname{arsinh}(n/(2\sqrt T))\ge n/(2\sqrt T)$ eventually. The sum is at most $2^d\exp(-n/4)=o(1)$. Estimating the partition sum with absolute error below $1/2$ here would suffice to decide squarehood at a given large $n$. The gap estimate explains the obstruction to doing it by unrestricted single-spin mixing.

## 3. The characteristic-zero polynomial analogue

Over any characteristic-zero field let $P(t)=\prod_p(t+p)^{e_p}$ with $e_p=v_p(T)$. Then $P(0)=T$, but $1+4P$ cannot be a polynomial square for $n\ge8$. If it were $X^2$, differentiation gives $X\mid P'$ and $X$ is coprime to $P$. The polynomial $P'$ contains every factor $t+p$ at least $e_p-1$ times. Thus $\deg X\le d-1$. But $2\deg X=\sum e_p\ge e_2+d-1>2(d-1)$, since $e_2\ge\lfloor n/2\rfloor+1\ge\pi(n)$ by the first three floors in Legendre's formula from $n=8$ on.

This is a precise comparison with the jet problem. A square at $t=0$ gives no divisibility of $P'(0)$ by the square root. In fact for a solution with $n\ge63$, the short-congruence argument in [A12.2](2026-12-11-jet.md) implies $m\nmid P'(0)$ for $m=\sqrt{n!+1}$ by taking all weights one and using positivity. At $n=4$ the specialization is $T=6$, $P(t)=(2+t)(3+t)$, and $1+4P=(2t+5)^2$. At $n=5$, $1+4P$ has odd degree but takes the square value 121 at zero. Thus specialization really does lose the derivative information.
