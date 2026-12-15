# A limit on repeated differencing with absolute values at the final dilation expansion

This estimate applies to a single integer dilation followed by ordinary periodic differencing. It allows arbitrary nonnegative majorants for the dilation weights, including highly nonuniform choices of the dilators. The obstruction is a lower bound on the loss from the final progressions containing at most one integer. It does not apply to a method that retains cancellation between these progressions.

## 1. Statement

Fix $0<\eta<1/20$. Let $B,Y,k$ be positive integers, put $\ell=\log Y$ and $D=2^k$, and suppose along a sequence $Y\to\infty$ that

$$
\log B\ge \ell^{2/3},\qquad D\to\infty,\qquad D\le \ell,
 \qquad D\log B\ge (1+5\eta)\log Y. \tag{1}
$$

Take pairwise coprime positive integers $q_1,\ldots,q_k$ and positive integers $H_i\le B$ with $H_i q_i\le Y$. The shift variables $h_i$ are independent and uniform on the integers from 1 through $H_i$. Write

$$
s_\epsilon=\sum_{i=1}^j \epsilon_i q_i h_i,\qquad \epsilon\in\lbrace0,1\rbrace^j,
$$

with $j$ specified by the context, and use $s_\emptyset=0$. Consider any nonnegative weights

$$
W(y)=\sum_{B<b\le 2B} W_b(y),\qquad
 W_b(y)=0\text{ unless }1\le y\le Y\text{ and }b\mid y,
 \qquad \frac1Y\sum_y W(y)=1. \tag{2}
$$

All variables in sums except real parameters are integers.

Set $A_0(y)=W(y)$. At step $j+1$ for $0\le j<k$, form

$$
A^\ast_{j+1}(y)=A_j(y) A_j(y+h_{j+1}q_{j+1}),\qquad
 A_{j+1}(y)=\omega_{j+1}(y,\mathbf h)A^\ast_{j+1}(y)
$$

where $A_j$ also depends on the first $j$ shifts, which are kept the same in both factors. Each $\omega_{j+1}$ may be any indicator depending on the displayed variables. This allows discarding entire terms before expanding the weights. Define the diagonal and discarded costs by

$$
T_j=\frac1{H_{j+1}Y}\mathbb E\sum_y A_j(y)^2,
 \qquad R_{j+1}=\frac1Y\mathbb E\sum_y(A^\ast_{j+1}(y)-A_{j+1}(y)). \tag{3}
$$

Write $\Omega_k(y,\mathbf h)$ for the product of all indicators in the expansion of $A_k$, so $A_k=\Omega_k\prod_{\epsilon} W(y+s_\epsilon)$. The final cost of interest is

$$
U=\frac1Y\mathbb E\sum_y \Omega_k(y,\mathbf h)
 \sum_{\substack{(b_\epsilon)\in(B,2B]^{D}\\
                  \operatorname{lcm} _ \epsilon b_\epsilon>Y}}
          \prod_{\epsilon\in\lbrace0,1\rbrace^k} W_{b_\epsilon}(y+s_\epsilon). \tag{4}
$$

Indeed, fixing the shifts and the tuple in this inner sum leaves at most one possible $y$ in $[1,Y]$, by the elementary common-multiple property of two solutions of the same congruences.

**Claim.** Eventually along every such sequence one has

$$
\max\left( U^{1/D},\ \max_{0\le j<k}(T_j+R_{j+1})^{1/2^{j+1}}\right)\ge 10^{-3}. \tag{5}
$$

Thus the usual Cauchy–Schwarz bounds with absolute values charged for the diagonal, the discards, and each individual final dilator tuple cannot certify even relative $o(1)$ cancellation under (1). Here the normalization in (2) is by unsigned mass. For a character sum on a full interval with unit weights, the absolute value of each dilation summand has exactly this majorant after scaling and ignoring character zeros. Terms of weight zero may instead be omitted directly. The result is a statement about the costs (3) and (4), not a lower bound on any signed character sum.

## 2. A positive comparison and a forced cap

Suppose all terms on the left of (5) are less than $\lambda=10^{-3}$. For any $0\le W'\le W$ use the same indicators and also discard every shift vector as soon as two of its subset sums are equal as integers. Denote the resulting weights by $A' _ j$ and let $S_j=Y^{-1}\mathbb E\sum_y A' _ j(y)$. We show that

$$
S_0\ge 1/4\quad\Longrightarrow\quad S_j\ge 8(1/32)^{2^j}\quad(0\le j\le k). \tag{6}
$$

For a nonnegative function $a$ on $[1,Y]$, extended by zero, and $Hq\le Y$, sum its $H$ translates $a(y+uq)$, $1\le u\le H$. Their union has size at most $2Y$. By Cauchy–Schwarz and expanding the square,

$$
\left(Y^{-1}\sum a\right)^2\le
 4\left(\frac1{HY}\sum_y a(y)^2+
 \frac1{HY}\sum_{h=1}^H\sum_y a(y)a(y+hq)\right).
$$

Use this for $A' _ j$, then average and use Jensen. Previously surviving subset sums can collide across the next two halves for at most $4^j$ choices of $h_{j+1}$, since each pair fixes one possible value. Each such value costs at most $\sum_y A_j(y)^2$ by Cauchy–Schwarz. The original discarded costs can only decrease by positivity. Hence

$$
S_j^2\le4\big(S_{j+1}+R_{j+1}+(1+4^j)T_j\big).
$$

Under the induction hypothesis the two costs inside the parentheses are together at most $S_j^2/8$, since $(1+4^j)(32\lambda)^{2^{j+1}}\le8$. This proves (6).

Put $V=10^{-3} H_k^{2/D}$. Take $W'=W\mathbf1_{W>V}$. If its normalized mass is at least $1/4$, (6) at $k-1$ gives

$$
T_{k-1}\ge H_k^{-1} V^{D/2} S_{k-1}
 \ge 8(10^{-3}/32)^{D/2},
$$

since every nonzero $A' _ {k-1}$ exceeds $V^{D/2}$. This exceeds $\lambda^D$, contradicting the small diagonal hypothesis. Thus more than three quarters of the normalized mass is on $W\le V$. In particular

$$
V^D=10^{-3D} H_k^2\le10^{-3D} B^2. \tag{7}
$$

## 3. Large factors in the labels

Use constants

$$
m_0=\lceil 6/\eta\rceil,\qquad \rho=\frac{\eta^2}{2m_0^2},\qquad
 K=1000(m_0+1/\rho),\qquad z=\ell^K.
$$

Let $b^+$ denote the part of $b$ supported on primes greater than $z$, with full multiplicities. Since $D\to\infty$, we have $V\le B^{o(1)}$ by (7).

There are at most $B^{1-\eta/(4K)}$ labels $b\in(B,2B]$ with $b^+< B^{1-\eta}$ for large $Y$. Indeed the complementary part $d$ then exceeds $B^{\eta}$. The count is at most

$$
2B\sum_{d>B^{\eta},\ p\mid d\Rightarrow p\le z}\frac1d
 \le 2B^{1-\eta/(2K)}\prod_{p\le z}(1-p^{-1+1/(2K)})^{-1}.
$$

The logarithm of this product is $O_K(\ell^{1/2})$ by summing over all integers from 2 through $z$. This is $o(\log B)$ by (1). The union of the multiples of these labels in $[1,Y]$ has density at most $B^{-\eta/(4K)}$. On $W\le V$ its total normalized weight is $o(1)$.

Henceforth let $W'$ equal $W$ restricted to $W\le V$ and to the complement of this union. It has $S_0\ge1/4$, so (6) holds. We show that the contribution to $S_k$ from tuples with least common multiple at most $Y$ is negligible.

The following elementary estimate will be used twice. If a positive integer $N$ has $\log N\le 3\ell^2$, at most $B^{5/K}$ of its divisors $a\le2B$ have all prime factors greater than $z$. Indeed their number is at most

$$
(2B)^{4/K}\prod_{p\mid N,\ p>z}(1-p^{-4/K})^{-1}.
$$

Each $p^{-4/K}<\ell^{-4}$ and there are $O(\ell^2)$ factors, giving the assertion.

## 4. Counting the shift vectors and starting points

Take independent uniform $y$ on $[1,Y]$ and shifts as in §1. We bound the probability that the subset sums are distinct, the values $y+s_\epsilon$ all lie in $[1,Y]$, and there exists a tuple with least common multiple at most $Y$ and with

$$
b_\epsilon\mid y+s_\epsilon,\qquad b_\epsilon^+\ge B^{1-\eta}\quad\text{for every }\epsilon.
$$

For such a tuple put

$$
r_\epsilon=\gcd\left(b_\epsilon^+,\prod_{\nu\ne\epsilon} b_\nu^+\right).
$$

The product of $b_\epsilon^+/r_\epsilon$ divides the least common multiple of the $b_\epsilon$. At any prime at most one exponent in this product is positive, and then it is no larger than the maximum exponent. Call a vertex good if $r_\epsilon\ge B^\eta$. At least $\eta D$ vertices are good, since otherwise the product just bounded would have logarithm greater than $(1-\eta)(1-2\eta)D\log B>\log Y$ by (1).

Select good vertices greedily while each selected $r_\epsilon$ increases the current least common multiple by a factor at least $B^{\eta/2}$, starting from 1. Stop either upon reaching $B^3$ or when no further selection is possible.

### 4.1. The selected least common multiple reaches $B^3$

This case requires $Y\ge B^3$ since the selected least common multiple divides that of the original labels. At most $m_0$ vertices were selected. Fix the shifts. For each vertex $r_\epsilon$ divides the nonzero integer

$$
\prod_{\nu\ne\epsilon}|s_\nu-s_\epsilon|.
$$

Indeed $\gcd(b_\epsilon^+,b_\nu^+)$ divides the corresponding difference, and the product of these gcds is a multiple of $r_\epsilon$. The integer displayed has logarithm at most $D\log(kY)\le3\ell^2$ for large $Y$. By §3 there are at most $B^{5/K}$ choices for $r_\epsilon$ at each selected vertex. For a fixed list of vertices and divisors the proportion of $y$ with the required congruences is at most $B^{-3}+1/Y\le2B^{-3}$. Taking the union over lists of length at most $m_0$ bounds the probability in this case by

$$
O_\eta(D^{m_0} B^{5m_0/K-3})\le B^{-2.9}.
$$

### 4.2. The selected least common multiple stays below $B^3$

There are at most $m_0$ selected vertices. Every good vertex shares a divisor at least $B^{\eta/2}$ with the least common multiple of the selected $r$ values. Thus with at least one selected vertex it shares a divisor at least $B^{\eta/(2m_0)}$, by taking the product of the pairwise gcds. Some selected vertex $\alpha$ satisfies

$$
\gcd(r_\alpha,y+s_\epsilon)\ge B^{\eta/(2m_0)}\quad\text{for at least }\eta D/m_0\text{ vertices }\epsilon. \tag{8}
$$

Put $t=y+s_\alpha$ and $r=r_\alpha\mid t$. Taking the average over all $D$ vertices gives

$$
\rho\log B\le \frac1D\sum_\epsilon \log\gcd(r,y+s_\epsilon)
 =\sum_{p^a\mid r,\ a\ge1}(\log p)\Pr_\epsilon(p^a\mid y+s_\epsilon),
$$

where $p$ runs over primes and the probability is uniform in the vertex alone. Call a prime power on the right popular if its probability is at least $\rho/4$. The total contribution from the others is at most $(\rho/4)\log r\le(\rho/2)\log B$. Consequently the product $R$ of the largest popular power at each participating prime has $\log R\ge(\rho/2)\log B$. Here popularity is inherited by all lower powers of the same prime. Also $R\mid r$.

For each popular $p^a$, at most a constant $C_1$ depending only on $\eta$ of the coordinates $h_i$ fail to be divisible by $p^a$. To see this, write

$$
y+s_\epsilon=t+\sum_{i=1}^k (\epsilon_i-\alpha_i)q_i h_i.
$$

At most one of the $q_i$ is a nonunit modulo $p^a$, by pairwise coprimality. If $m\ge1$ coefficients $q_i h_i$ are nonzero modulo $p^a$, finite Fourier inversion bounds the probability of divisibility by the average over $u\bmod p^a$ of the product of $|\cos(\pi q_i h_i u/p^a)|$ over these $m$ indices. Hölder bounds this by $O(m^{-1/2}+1/p)$. Indeed for each factor the average of its $m$-th power equals the average of $|\cos(\pi v/Q)|^m$ over a cyclic group of order $Q$ a power of $p$ with $Q\ge p$. This is $O(1/Q+1/\sqrt m)$ by $|\cos(\pi x)|\le\exp(-c\Vert x\Vert_{\mathbb R/\mathbb Z}^2)$ for absolute $c>0$ and comparison with the Gaussian integral. Since $p>z$ tends to infinity, popularity bounds $m$ in terms of $\eta$. Adding at most one index for the possible nonunit $q_i$ proves the assertion, including when $m=0$.

It follows that

$$
\sum_{i=1}^k\log\frac{R}{\gcd(R,h_i)}\le C_1\log R.
$$

Apply the preceding coordinate bound to the largest popular power at each prime, charging its whole logarithm whenever it does not divide a coordinate. For $k$ sufficiently large, at least $k/2$ coordinates therefore have $\gcd(R,h_i)\ge\sqrt R\ge B^{\rho/4}$.

For a fixed choice of $\alpha$ change the variable $y$ to $t=y+s_\alpha$. For each shift vector this is an injection into $[1,Y]$ on the event considered. We can now upper bound the count by summing over all $t$ in this interval and over independent unconstrained shifts. For any fixed $t$, the divisors of $t$ of size in $[B^{\rho/4},2B]$ supported on primes greater than $z$ number at most $B^{5/K}$ by §3. The proportion of each coordinate range divisible by any of these is at most $B^{5/K-\rho/4}$, by counting positive multiples. Independence and a union bound over the chosen coordinates and over $\alpha$ give probability at most

$$
D\thinspace2^k(B^{5/K-\rho/4})^{k/2}\le B^{-3}
$$

for large $Y$, since $k\to\infty$.

## 5. Conclusion and range

The probability of the event in §4 is $O(B^{-2.9})$. On it the whole product of the restricted weights is bounded by $V^D\le10^{-3D} B^2$. Off the event there is no contribution of the tuples with least common multiple at most $Y$ to $S_k$. By positivity, the contribution of the other tuples is at most $U$. Therefore

$$
8(1/32)^D\le S_k\le U+O(10^{-3D} B^{-0.9}),
$$

which is impossible if $U<\lambda^D$. This proves (5).

The threshold $D\log B=\log Y$ is sharp to first order for these costs when the shifts are long enough. Indeed if $D\log(2B)\le\log Y$ then the cost $U$ is zero for every choice of weights. Take all indicators one and take $W$ constant on the set of $y\le Y$ divisible by some $b\in(B,2B]$, normalized by (2), and zero elsewhere. For each such $y$ assign its weight to any one allowed label. Then $W\ll\log(2B)$ as $D\to\infty$. To see this, the count $f(y)$ of allowed labels has average $\gg1$ by summing $\lfloor Y/b\rfloor/Y$, and second moment at most

$$
\sum_{B<b,c\le2B}\frac{\gcd(b,c)}{bc}\ll\log(2B)
$$

by bounding the numerator by the sum of common divisors and summing first over the divisor, since $\sum_{B<b\le2B,\ d\mid b}1/b\ll1/d$. Apply Cauchy–Schwarz. Thus $T_j^{1/2^{j+1}}\ll\log(2B)H_{j+1}^{-1/2^{j+1}}$. If $\min_i\log H_i/(D\log\log(3B))\to\infty$, all the costs in (5) are $o(1)$. This comparison addresses only those costs. A nontrivial final character estimate still needs a sufficiently long progression.

In the notation of A5.20 take $L=\log n$, $X=n^{1-\gamma}$ with $\gamma\asymp L^{-1/4}$, take $Y=2BX$ up to harmless integer rounding, and suppose the $k$ factors removed before expansion all lie in $(n/2,n]$. Then fitting even one shift needs $B\gg n^\gamma$, and $H_i\le B$ eventually. Thus $\log B\ge(\log Y)^{2/3}$ eventually, even if $B$ is very large. For every fixed $0<\epsilon<1/4$, if $L^{1/4+\epsilon}\le D\le L^{1/2}$ then all the size hypotheses hold eventually. More precisely, for $D\to\infty$ and $D\le L$ the condition $D\log B\ge(1+5\eta)\log Y$ follows from $D\gamma\ge1+6\eta$ and $\gamma=o(1)$ in this range of gaps, by $\log Y\le\log B+L+O(1)$ and $\log B\ge\gamma L-O(1)$. Indeed $(D-1-5\eta)(\gamma L-O(1))/L$ is at least $(1+6\eta)(1-o(1))$. The argument also covers the larger logarithmic gaps $\gamma$ used in A5.20 and the subsequent profile bound. If $D\le L$ but $Y<n$, it is possible that $D>\log Y$. In that case $H_i=1$ follows from $H_i q_i\le Y<n<2q_i$, so $T_0\ge1$ by Cauchy–Schwarz. This deals with the endpoint separately.

To spell out the restriction, in [A5.20](2026-12-11-adaptive-cores.md) one large factor is retained, and the proved range $\beta 2^k\le\eta/100$ with $B=\lfloor n^\beta\rfloor$ is safely below this obstruction. Consider extending that strategy to a hypothetical conductor with $k+1$ primes all in $(n/2,n]$, keeping one of them for the final estimate. For a tuple of labels coprime to these primes the common multiple is at least $B$. The interval after expansion has length at most $2X+O(1)<n/2$, so the other $k$ primes cannot be removed by ordinary shifts in that interval. Taking all $k$ steps before expansion gives $D=L^{c\log 2+o(1)}$ for $k\sim c\log\log n$. For $1/(4\log 2)<c<1/(2\log 2)$ this lies in the obstructed range above. This is a worst-case restriction on that particular strategy. No such Brown conductor has been shown to exist.

Within this model the bound rules out improving the leading coefficient $1/(4\log 2)$ in this regime by changing the nonnegative majorants, by choosing dilators from a dense set with a small common multiple, or by benefiting from compatibility alone at the final expansion. It does not exclude using a different arrangement of shifts, retaining cancellation among terminal tuples, new prime estimates, or a method using more of the Brown equation.
