# What is forced onto one side of a Brown split?

## A single orientation for the doubled count

A doubled index has $n!=4t^2(t^2-1)$ with integral $t$. Write $D(X)$ for their number through $X$. With $\rho_f$ of [the signed kernel](2026-12-11-signed-kernel.md),

$$
\limsup_{X\to\infty}D(X)(\log\log X)^2/(\log X)^3\le4/(3\rho_f).
 \tag{5}
$$

This beats the $\pi^2/3$ in the earlier unreviewed symmetric packing manuscript. The difference is to use the **positive** root $x_i=t_i^2-1$ of $x_i(x_i+1)=i!/4$ at every doubled index, even when it is odd. Each prime still occurs to full power on precisely one side. There is no need to identify the parity of that root.

Fix a large integral $N$, $L=\log N$, $M=\log L$ and take $H=\lfloor NM^2/L\rfloor$, $J=\lfloor N/(2H)\rfloor$. For $1\le k\le J$ odd every prime in $((N+H)/(k+1),N/k]$ exceeds $\sqrt{N+H}$ and has exponent $k$ throughout $[N,N+H]$. It cannot divide the square $x_i+1$. Thus its full block is on the same side across *all* doubled indices. The combined weight $W$ of these disjoint bands is

$$
W=\sum_{k\le J,\ k\ \text{odd}} k[\vartheta(N/k)-\vartheta((N+H)/(k+1))]
 =\tfrac12 N\log J+O(N)=(1/2+o(1))NM .
$$

Indeed Corollary 1.2 and Table 1 of D. R. Johnston and A. Yang, Some explicit estimates for the error term in the prime number theorem, [J. Math. Anal. Appl. 527 (2023), 127460](https://doi.org/10.1016/j.jmaa.2023.127460), [arXiv:2204.01980](https://arxiv.org/pdf/2204.01980#page=2), give $\vartheta(x)=x+O(x\exp(-c\sqrt{\log x}))$ for some $c>0$ by decreasing the exponent. The total error after replacing both endpoints by their main terms is $O(J N\exp(-c'\sqrt L))=o(N)$. The main terms are $N/(k+1)-kH/(k+1)$, with $HJ=O(N)$ and $\log J=M-2\log M+O(1)$. These are the stable bands of [C5](../../branches/C-polynomial-stable-valuation-count.md).

Use the original unnormalized vectors $z_i$ of [the signed kernel](2026-12-11-signed-kernel.md) in this interval. Write $Q=\log((N+H)!/4)\sim NL$, $G=Q-\log(N!/4)\sim NM^2$. The projection onto precisely these bands has constant pair inner product $W$ including on the diagonal. The full off-diagonal absolute bound $M_j-M_i+4\log2$ still holds, with $M_i=\log(i!/4)$, since both factors' divisibilities hold for the two positive roots. Use the same signed rank Gram test with $K$ selected points in increasing order and scale $u=2bQ/(SW)\asymp L/M$. The Riemann and telescoping bounds in that proof now give

$$
W[K u S+O(K+u^2)]\le bQK+G[u^2J_f+O(u)]+O(Ku).
$$

Here $J_f$ denotes its integral cap called $J$ in the kernel proof. The two errors linear in $K$ are $o(QK)$, while $W u^2+Gu=o(Gu^2)$. Thus

$$
K\le (1+o(1)) QG/(\rho_f W^2)=(4/\rho_f+o(1))L.
$$

Use consecutive blocks with next start $N+H+1$, ending the last block early if necessary. For $P(x)=(\log x)^3/(3(\log\log x)^2)$, the increment $P(N+H+1)-P(N)$ is $(1+o(1))L$ by differentiation, as $H/N\sim M^2/L$. The possible overshoot is $O(\log X)=o(P(X))$. Sum after an arbitrarily large starting point and let the relative error shrink. This proves (5). In the known solutions, $x_i+1$ equals $3,6,36$ at $4,5,7$ respectively and only $7$ is counted.

## Small squarefree sides

For fixed $0<\delta\le1$ let $D_\delta(X)$ count the indices $4\le n\le X$ with $n!/4=a(a+1)$ and

$$
\log\min(\operatorname{sf}(a),\operatorname{sf}(a+1))
 \le n/(\log n)^\delta ,
$$

where $\operatorname{sf}$ is the product of primes of odd exponent. With any fixed positive constant factor on the right, the same bound holds:

$$
\limsup_{X\to\infty}
 \frac{D_\delta(X)(\log\log X)^2}{(\log X)^3}
 \le \frac4{3\rho_f\delta^2}.
 \tag{1}
$$

This includes every fixed squareclass on either side at $\delta=1$. The upper coefficient is below $1.644666/\delta^2$ for the signed certificate. In particular the class allowed here at $\delta=1$ grows as large as $\exp(n/\log n)$, far beyond a fixed power of $n$. The threshold describes the smaller squarefree part, and does not require the other one to be small.

To prove this, use the reviewed one-class proof above with the same $N,H,L,M,Q,G$ but replace $J$ by $\lfloor L^\delta/(3M^2)\rfloor\le N/(2H)$. The odd bands have weight $W=(\delta/2+o(1))NM$. For each index $i$ orient the sign row so the small-squareclass side has negative sign. All stable blocks have positive sign except those dividing that side, of total weight at most

$$
J\log\min(\operatorname{sf}(a),\operatorname{sf}(a+1))
 \ll N/M^2=o(W).
$$

This uses odd exponent on the stable bands. The allowed sign flip preserves the absolute inner-product bound. In the coordinate space of the layers, project on the **line** spanned by the vector of positive square roots of $\log p$ on the selected bands, zero elsewhere. Its norm is $\sqrt W$. The projected scalar of each row on the positive unit vector is at least $\sqrt W(1-O(1/M^3))$. Shrink each row separately by a positive factor at most one to make this scalar a common $\sqrt{W'}$, with $W'/W\to1$. Diagonal and absolute off-diagonal bounds still hold. Now the rank-kernel proof applies with the exact common $W'$, giving the extra factor $1/\delta^2$ in (1). This sign-independent normalization avoids using signed kernel entries against one-sided projection inequalities.

More generally let $\mathcal K$ be any **fixed** subset of the positive integers with $\sum_{k\le x,k\in\mathcal K}1/(k+1)\sim d\log x$ for $d>0$. For fixed $0<\eta<1/2$ consider the Brown indices $n$ such that at least fraction $1/2+\eta$ of the logarithmic mass of the prime blocks with $e_p=v_p(n!/4)\in\mathcal K$ and $e_p\le (\log n)^\delta$ is assigned to one side. The same limsup for this count is bounded by

$$
\frac1{3\rho_f((2\eta)^2 d\delta)^2}.
 \tag{2}
$$

Indeed all the corresponding primes exceed $\sqrt{n+H}$ for large $n\in[N,N+H]$ since their exponents are small. Their full set at $n$ has weight $(d\delta+o(1))NM$ by the identical prime number theorem estimate without the $H$ term, using $n$ as both endpoints of the window. It contains the stable subset with $k\in\mathcal K$ and $k\le J$, whose weight is also $(d\delta+o(1))NM$. Thus the remaining mass is $o(NM)$ uniformly on this window. After orientation the signed mass on the stable projection has magnitude at least $(2\eta-o(1))W$ and the same scaling argument uses $W'\sim(2\eta)^2 W$. This last substitution squares the bias again in the count. Equivalently the bound is $1/(48\rho_f\eta^4d^2\delta^2)$.
