# How far can the weighted sign argument go?

Unconditional written proof. All logarithms are natural. Sources of the model are [C8.1 and C8.4](../../branches/C-brown-index-count-r2.md) and [the layered model, §3](brown-optimal-packing-closeout.md). The latter draft gives a one-sided example of size at least a constant times $(\log X)^3/\sqrt{\log\log X}$. The construction below is self-contained. It keeps both signs of the pair inequality and imposes a much finer one-row test.

## C10.1 · The loss in passing to pair correlations

Set $T_i=i!/4$, $M_i=\log T_i$, $w_p(i)=v_p(T_i)\log p$ for $i\ge4$. For each index in a set $S$, assign one sign $s_i(p)$ to every prime $p\le i$, with $s_i(2)=1$. Set

$$
Z_i=\sum_{p\le i}w_p(i)s_i(p),\qquad C_{ij}=\sum_{p\le i}w_p(i)s_i(p)s_j(p)\quad(i<j).
$$

**Theorem.** There is an infinite set $S$ of size $\operatorname{card}(S\cap[1,X])\gg(\log X)^3$ with assignments satisfying

$$
|C_{ij}|\le\tfrac12(M_j-M_i),\qquad
|Z_i|\le \exp\left(-\frac{(\log i)^2}{1000\log\log i}\right).
\tag{1}
$$

In particular these tests with the usual Brown upper bound $M_j-M_i+4\log 2$ for the pair correlation cannot by themselves give $o(\log^3 X)$, even with row balance to every fixed inverse power. The factor $1/2$ in (1) is extra slack in the examples. We do not assume it for actual solutions.

**Why these variables.** Each Brown solution gives an even signed root $x_i$ of $x_i(x_i+1)=T_i$. Mark the complete prime powers in $|x_i|$ positive and those in $|x_i+1|$ negative. Then $|Z_i|=\log(1+1/a_i)\le 1/a_i$ where $a_i=(\sqrt{4T_i+1}-1)/2$. The pair agreement product divides $x_i-x_j$ and the disagreement product divides $x_i+x_j+1$. Both integers are nonzero and of absolute value at most $4\sqrt{T_j}$, giving the usual bound in both directions. Each synthetic sign row also specifies a root modulo $T_i$ by the Chinese remainder theorem. We never require its least representative to have the Brown height. In particular (1) permits enormous absolute gaps between the two factors. This is a limitation of a relaxation, with no lower bound for the true solution count.

## Proof

Work in $[N,1.01N]$ with large integral $N$, $L=\log N$. The letter $p$ always denotes a prime. Constants chosen below are absolute and independent of $N$. The plan is to choose $\asymp L$ clusters of $\asymp L$ rows each. Small primes are used to balance columns between clusters, large primes to balance rows within a cluster. Two small reserves correct the errors.

### Elementary estimates and supplies

Write $a_p=\log p/(p-1)$. For $N\le t\le 1.01N$ and $p\le t$,

$$
0\le t a_p-w_p(t)\le O(\log N),\qquad
\sum_{p\le t}(t a_p-w_p(t))=O(N).
\tag{2}
$$

Indeed, the digit sum in Legendre's formula costs at most $(1+\log_p t)\log p$, with an additional $2\log 2$ at 2. The elementary bounds $\pi(t)\ll t/\log t$ and $\log(t!)=t\log t+O(t)$ therefore give $\sum_{p\le y} a_p=\log y+O(1)$ as well.

Here are elementary details ensuring the supply of primes, to keep the construction independent of a prime distribution theorem. Write $\theta(u)=\sum_{p\le u}\log p$. For integer $u$, the primes in $(\lceil u/2\rceil,u]$ divide $\binom u{\lfloor u/2\rfloor}$. Iteration yields $\theta(u)\le 2u\log 2+O(\log u)$, and counting primes above and below $\sqrt u$ gives the stated bound on $\pi$. We may take $N$ divisible by 100. In $\binom N{N/2}\ge 2^N/(N+1)$ the primes up to $\sqrt N$ contribute $O(\sqrt N\log N)$ to the logarithm by the floor formula for valuations. Larger primes have exponent at most one, and those in $(N/3,N/2]$ are absent. Thus

$$
\theta(N)-\theta(N/2)\ge N(\log 2)/3-o(N).
$$

Primes in $(N/2,0.51N]$ divide $\binom{0.51N}{0.01N}\le(51e)^{0.01N}$. Hence $\gg N/L$ primes lie in $(0.51N,N]$. Each has constant weight $\log p$ throughout our interval.

Of these primes reserve $\lfloor N^{3/4}\rfloor$ for rounding (§3 below). Keep the remaining ones available to select a second, disjoint reserve of $O(L^2 N^{2/5})$ primes for fine balance (§4). Choose both sets before assigning signs. All other primes form the ordinary supply.

### 1. Coding the ordinary small primes

Take $K$ a power of two in $(L/(2C),L/C]$ with $C$ a sufficiently large fixed constant. Let $G$ be the vector space of binary strings of length $\log_2 K$, with addition modulo two. For $r,v\in G$ put $\chi_v(r)=(-1)^{r\cdot v}$. A cluster will use every nonzero $r\in G$ once. The full sum $\sum_{v\in G}\chi_v(r)$ vanishes for nonzero $r$ by pairing terms on one set bit.

Let $B>10$ be a large fixed constant and $Y=N/B$. Index the primes starting at 1. Make 2 a singleton and the next two primes a pair. For each $b\ge1$ partition indices $[4^b,4^{b+1})$ into consecutive groups of size $2k$ with $k=2^b$. Allow a truncated final group at $Y$. In each group put consecutive primes into pairs, with a possible last singleton. Use the same rule with $k=1$ for the two initial groups.

Assign one bin $v\in G$ to the whole group. Its load is twice the sum of $a_p$ over the first primes of the pairs and any singleton. The total load is at most $\log Y+O(1)$: the extra cost of all pairs is bounded by the total variation of the decreasing $a_p$, and there are at most two singletons. Assign the initial singleton to bin zero, and each next group to a least loaded bin. For large $N$ every final bin has load at most

$$
(\log Y+C_1)/K \tag{3}
$$

for an absolute $C_1$ independent of fixed $B$. Indeed the $j$-th prime is at least $j+1$, so a group at scale $b$ has load $O((b+1)2^{-b})$. Thus all loads per group are bounded absolutely, and all groups starting after index $L^8$ cost $o(1/K)$. The earlier groups have total $O((\log L)^2)$ by summing $\log(j+1)/j$. At the end of those groups every bin has at most their average plus the largest single load. Choose $C$ larger than twice that absolute maximum plus 10. The final average is at least $(\log Y-O(1))/K$, so a final maximum received a late group. At that last assignment it was least loaded, proving (3).

For cluster number $c=0,1,\ldots$, give the pair numbered $u=0,\ldots,k-1$ signs

$$
+\chi_v(r)\thinspace(-1)^{u\cdot(c\bmod k)},\qquad
 -\chi_v(r)\thinspace(-1)^{u\cdot(c\bmod k)}
$$

using binary strings of length $b$ for the second character. A singleton uses the first sign. The sign of 2 is always positive.

For any distinct clusters $c,c'$ and any rows, the correlation on $p\le Y$ at the smaller index $i$ has absolute value

$$
O\big(N(1+|c-c'|)\big). \tag{4}
$$

Indeed by (2) we may replace $w_p(i)$ by $i a_p$ at cost $O(N)$. For complete groups where $k$ does not divide $c-c'$, the sum of the sign products is zero. Subtract the last weight in each such group. The resulting total error in units of $i$ on scale $b$ is at most $2k$ times the variation on that scale, hence $O((b+1)2^{-b})$, summable. A truncated group costs $O(1)$. For $k$ dividing $c-c'$, indices are at most $4|c-c'|^2$ apart from the initial groups. The crude total is $O(1+\log^2(2+|c-c'|))=O(1+|c-c'|)$. This proves (4). All primes above $Y$ together have weight $O_B(N)$ by (2), irrespective of their signs.

Choose cluster starts $t_c=N+c\lceil A N/L\rceil\le1.005N$, with $A$ sufficiently large depending on $B$ and the constants in (4). Within each cluster use indices $i=t_c+j\lceil\sqrt N\rceil$ for $1\le j<K$ in any bijection with nonzero rows $r$. These lie below $1.01N$. For distinct clusters $M_j-M_i$ (here $i<j$ are the actual indices) is at least $AN|c-c'|/2$ for large $N$. Taking $A$ large ensures (1) for all intercluster pairs, regardless of the remaining decisions.

### 2. Balancing the ordinary large primes at one cluster start

Work separately at each start $t=t_c$. Record in each bin $v$ the total weight $W_v$ on small primes and their signed sum $D_v$ with $\chi_v(r)$ removed. For every pair with signs opposite in that sum,

$$
w_p(t)+w_q(t)+|w_p(t)-w_q(t)|\le 2t a_p\qquad(p<q).
$$

Consequently $W_v+|D_v|\le t(\log Y+C_1)/K$. Let $b_t$ be the total weight of ordinary primes at $t$ divided by $K$. Since the reserves cost $o(N)$ and $\log T_t\ge t(\log N-2)$ for large $N$, fix $B$ large enough that

$$
b_t-W_v\ge |D_v|+t/K.
$$

Distribute the ordinary primes $Y<p\le t$ into the bins by adding to a least loaded bin using actual weights. Each such weight is $O_B(L)$ by (2) or the floor formula. Every bin finishes within $O_B(L)$ of $b_t$: a maximal bin was updated, and at its last update was no larger than the final minimum. In each bin choose the orientation of each added prime to oppose the current signed sum, then multiply that orientation by $\chi_v(r)$ for row $r$. Since the added weight exceeds $|D_v|$, the final absolute signed sum before this multiplication is $O_B(L)$.

Walsh cancellation for $r$ and for the nonzero sum of any distinct $r,r'$ now gives ordinary single sums and ordinary pair correlations $O_B(KL)$ at $t$. Assign arbitrary signs for ordinary primes first appearing between $t$ and each row. Passing to each actual modulus changes any of these estimates by at most $O(K\sqrt N L)$ since this bounds the logarithm of the factorial ratio. Let $E=O_B(K\sqrt N L)$ denote a common bound for these errors and sums.

### 3. Correcting all the ordinary errors in one cluster

Write $W$ for the total weight of the rounding reserve, so $W\asymp N^{3/4}L$. Choose signs on it one row at a time. When filling a row, take the preceding rows of reserve signs together with the constant row 1 as the rows of a matrix $U$. There are at most $K$ rows. For the new signs $z$ require $U\thinspace\mathrm{diag}(\log p)\thinspace z$ to cancel all its ordinary correlations with preceding rows, at the appropriate smaller indices, and its own ordinary single sum. This is possible with errors at most $K L$ in each entry.

Indeed let $d$ be the desired correction, $\Vert d\Vert_\infty\le E$. By induction the matrix $V=U\thinspace\mathrm{diag}(\log p)\thinspace U^t$ has diagonal $W$ and off-diagonal entries bounded by $E+KL$, since earlier corrections met the targets to this accuracy. Hence $V$ is invertible and $\Vert V^{-1}d\Vert_\infty\le 2E/W$, by considering a coordinate of largest absolute value in the solution and using $K(E+KL)=o(W)$. The real vector $z=U^t V^{-1} d$ solves the system and has entries of absolute value at most $2KE/W<1$. While more than $K$ coordinates lie strictly between $-1,1$, vary just those along a nonzero null vector of the constraint matrix until one hits an endpoint. This keeps all equations true. Rounding the remaining coordinates to a nearest sign costs at most $KL$ in any equation. This proves the induction, including the first row.

Even arbitrary signs on the fine reserve change a pair correlation by $O(L^3 N^{2/5})=o(\sqrt N L)$. Since distinct rows in a cluster have $M_j-M_i\ge\sqrt N L$, all pair bounds follow.

### 4. Fine balance of every row

Let $J=\lfloor L/(100\log L)\rfloor$. For each $\alpha=1/4,2/4,\ldots,J$ preselect $\lceil N^{2/5}\rceil$ disjoint groups of primes in the fine reserve, each offering a signed sum $\pm h$ with

$$
N^{-\alpha}\le h\le N^{-\alpha+1/16}. \tag{5}
$$

To see availability, at each choice $\gg N/L$ primes are still free in the supply, since we used only $O(J^2N^{2/5})$ in addition to the rounding reserve. Take $d=\lfloor\alpha\rfloor+1$. All products of $d$ different available primes are distinct integers $\le N^d$, and their number is at least $(cN/(dL))^d$ with $c>0$ fixed. For sufficiently large $N$ this is at least $N^{d-1/32}$ uniformly since $d\le L/(100\log L)+1$. Their logarithms range over length at most $dL$. Partition into intervals of width $N^{-\alpha+1/16}$. Some interval contains at least $N^{d-\alpha+1/32}/(2dL)$ products, hence at least $1+N^{d-\alpha}$. Its extreme products differ by at least $N^{d-\alpha}$ as integers, and their logarithms therefore differ by at least $N^{-\alpha}$. Remove common factors from both products. Their remaining primes, at most $2d$ in number, give (5) with opposite assignments on the two sides. Reserve these primes and continue.

For each row separately start with error at most $KL$ after §3. Choose each group's sign against the current error in ascending order of $\alpha$. At the first stage the total available movement is at least $N^{2/5-1/4}>KL$. At every later stage it is at least $N^{2/5-\alpha}$, exceeding the preceding error bound $N^{-\alpha+1/4+1/16}$. Thus after each stage the absolute error is at most the maximum step there. At the end $N^{-J+1/16}$ is smaller than the right side of (1). These decisions do not alter any earlier pair guarantee.

### 5. Infinite set

Use $N=100\cdot 4^h$ for every sufficiently large integer $h$. Between shells $M_j\ge 3M_i$ for the larger index $j$ by the factorial estimates, so $|C_{ij}|\le M_i$ suffices. Each shell supplies $\gg L^2$ rows. Summing over the complete shells through $X$ proves the assertion. No assumption of independence or random distribution enters.
