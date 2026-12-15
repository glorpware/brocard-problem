# At most linearly many positive starts per even length

**PRO-12. Unconditional.** For even $k\ge6$ the number of positive integers $a$ for which $1+\prod_{i=0}^{k-1}(a+i)$ is a square is $O(k)$, with an absolute implied constant. In fact for each fixed $0<\epsilon<1/2$, the number with $a\le k^{3/2+\epsilon}$ is

$$
O(k^{1/2+\epsilon}\log^2 k)=o(k).
$$

The second conclusion holds also for odd $k$ tending to infinity. These are counts of actual solutions. The [algorithm](2026-12-12-short-bands.md) has a separate bound for candidates prior to checking.

## 1. Short intervals of starts have a large common product

Let $X\ge1$ and put $L=\log(X+k)$. For all sufficiently large $k$ and $1\le X\le k^2$ divide the possible starts through $X$ into intervals $[b,b+h]$ of integer endpoints with $0\le h\le\lfloor k/(10L)\rfloor$. Use the maximum width except at the end. Every product in one interval contains

$$
C=\prod_{t=b+h}^{b+k-1}t .
$$

Write $C=2^e C_o$ with $C_o$ odd. Then $e\ge\lfloor(k-h)/2\rfloor$ just by counting even terms. At each successful start take the sign of its square root $y$ for which $y\equiv1\bmod2^{e-1}$. This is possible since $2^e\mid(y-1)(y+1)$ and the two neighbors of the odd number $y$ have greatest common divisor 2. At every odd prime-power block $p^\nu\parallel C_o$, each chosen $y$ reduces to a sign. Record these signs as a row, with weights $\nu\log p$ of total $W=\log C_o\le k L$.

Distinct starts have distinct absolute roots by strict monotonicity. For two rows from different starts, if $G$ is the product of blocks on which they agree then $2^{e-1}G\mid y-y'$. Since each product has only $h$ terms outside the common list,

$$
2^{e-1}G\le |y-y'|\le 2\sqrt{2C\exp(hL)} .
$$

Consequently the weighted inner product is at most

$$
2\log G-W\le hL+(5-e)\log2\le-k/10
$$

for all sufficiently large $k$, uniformly over the stated range of $X$. Expanding the nonnegative squared norm of the sum of $s$ rows gives $0\le s W-s(s-1)k/10$, so $s\le1+10L$. This is the weighted sign argument of [C5.13–14](../../branches/C-brown-index-count.md) on a moving overlap of products. Covering the starts takes at most $1+10XL/k$ intervals. Thus their solution count is

$$
O\big(L+X L^2/k\big).
$$

This proves the assertion through $k^{3/2+\epsilon}$. The argument uses no parity hypothesis on $k$.

## 2. A linear degree covers everything beyond the prefix

Now take $k$ even and $A=\lceil k^{7/4}\rceil$. For large $k$ we have $A\ge4k$. The [single-tail estimate (6)](2026-12-12-integer-valued.md#2-one-short-vector-for-the-entire-tail) only needs $A\ge2R$ independently of the degree. With $R=2k$ and degree parameter $d=\lceil c k\rceil$ it gives

$$
\log\big((2^{d+1}\sqrt{d+1})^{d+1}U\big)
 \le -\tfrac18 d^2\log k+O(d^2+kd\log k).
$$

Indeed the positive logarithm is $\log(R^2/A)\le\tfrac14\log k+\log4$, while the negative term includes $-\tfrac14(d+1)^2\log(d+1)$. Choose the absolute constant $c$ sufficiently large. The right side becomes negative, so a nonzero polynomial of degree at most $k/2+d-1=O(k)$ contains every solution in the remaining tail among its roots. The first part with $\epsilon=1/4$ gives $o(k)$ earlier solutions. For each of the finitely many smaller even lengths the same single-tail algorithm gives a finite list, so an absolute constant works throughout.

**Limits.** This does not classify the even lengths, bound the largest positive start by a polynomial or preclude $a=1$. At $k=4$ the identity $1+a(a+1)(a+2)(a+3)=(a^2+3a+1)^2$ gives infinitely many starts. The nonsquare-polynomial hypothesis in the tail argument is essential. The logarithmic local count is an upper bound and gives no procedure for finding the successful starts without further tests.
