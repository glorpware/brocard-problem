# How many splits can give the same residues?

## 1. Two lists

Let $N=\prod_{i=1}^r F_i$, with $F_i>1$ pairwise coprime. A word $y\in\lbrace0,1\rbrace^r$ denotes $b_y=\prod_i F_i^{y_i}$ and $a_y=N/b_y$. For a positive divisor $Q\mid N$ put $Q_i=(Q,F_i)$. Study any single fiber of either of these maps, with arbitrary fixed target.

* The difference $b_y-a_y\bmod Q$.
* The multiplicative map with coordinates in the units modulo $Q_i$ (discard trivial moduli)

$$
\Phi_i(y)=\prod_{j\ne i} F_j^{y_j}(-N/F_i)^{-y_i}\pmod{Q_i}.
$$

The latter extends to a homomorphism on $\mathbb Z^r$. Its value at row $i$ is $b_y$ when $y_i=0$, and $-1/a_y$ when $y_i=1$. Thus its unit target $(1,\ldots,1)$ is exactly the first map's target 1, for every $Q$. For $Q=N$ the empty word always passes and A4.1 shows that every other passer gives $b=a+1$. With $N=n!/4$, $n\ge4$ and the prime power blocks, this is precisely Brocard's problem.

For $b_z>b_y$ let $A$ be the product of blocks gained going from $y$ to $z$, $B$ of those lost and $C$ of agreements. Thus $b_z/b_y=A/B$ in lowest terms, $A>B$ and $N=ABC$. For either kind of collision,

$$
(C,Q)\mid A-B,\qquad A>(C,Q).                                  \tag{1}
$$

In a row of agreement the two $b$'s, or the two $a$'s, are equal units modulo $Q_i$ after reduction, so their ratio gives (1). For $\Phi$ the complete criterion is (1) with

$$
(AB,Q)\mid 1+C(A-B)^2.                                          \tag{2}
$$

Indeed the coordinate of $\Phi(z-y)$ is $-1/(B^2 C)$ on a gain and $-A^2 C$ on a loss, so setting those to one proves (2) in both directions. For $Q=N$, $B=1$ implies $C\mid A-1$, $A\mid C+1$, hence $A=C+1$. Every such adjacent split gives an equality of $\Phi$ for *each* assignment on the unchanged blocks. With $B>1$ the equality need not involve an adjacent split. For $N=70$, $(A,B,C)=(7,2,5)$ passes, whereas $70$ is strictly between $7\cdot8$ and $8\cdot9$.

For a full $\Phi$ collision at $N=n!/4$, the quadratic character attached to $-\operatorname{sf}(C)$ is nonprincipal. It has no inert odd prime of odd valuation in $n!$. Such a prime in $C$ is ramified and on $AB$ the symbol of $-C$ is one by (2). Each conductor prime is at most $n$, and the conductor is at most eight times the odd part $d$ of $\operatorname{sf}(C)$. Hence [A5.26 and the argument for (Q1)](2026-12-11-prime-profile.md) give

$$
\log_n d\ge\frac{\log\log n}{4\log 2}
   -\tfrac12\log_2(\log\log n)+\log_2(\log\log\log n)-O(1).
$$

Indeed below the displayed threshold by a sufficiently large constant, the conductor version in §7 would force positive inert mass.

## 2. At most five for the full system

This applies to both maps, for all $N$. If there are six words, order them by strictly increasing $b$. For each pair $i<j$, the log weight on blocks gained strictly exceeds the weight on agreements by (1). On a binary column $x$ put $f_{ij}(x)=[x_i<x_j]-[x_i=x_j]$. In lexicographic order on pairs use coefficients

$$
(12,6,6,3,0,\quad6,10,7,4,\quad8,5,2,\quad9,6,\quad6).
$$

Then $\sum_{i<j}c_{ij} f_{ij}(x)\le0$ on every column. Here is a short finite verification. For each of the 64 columns take the sum of coefficients on the rising pairs, subtract the sum on equal pairs and maximize over the last three bits. In increasing binary order on the first three bits the maxima are

$$
0,0,0,0,0,0,-18,-27.
$$

Weight each column by $\log F$ for its block and sum. This contradicts strict positivity on all pairs. [The Lean proof](../../lean/Brocard/Arithmetic/AssignmentBound.lean) checks this argument for arbitrary integer block factors greater than one, with the strict product inequality as input.

Five cannot be excluded from strict gain over agreement and increasing heights alone. In the following order, give the columns

$$
01110,\ 01010,\ 01101,\ 00111,\ 01011,\ 00101,\ 00110,\ 01001,\ 00011,\ 10011
$$

the respective positive real weights

$$
4,\ 12,\ 4,\ 4,\ 4,\ 13,\ 12,\ 12,\ 6,\ 12 .
$$

The row sums are $12,36,37,54,55$ and every margin is at least 1. This is a feasibility example for the inequalities only. It leaves open the maximum attainable size for the actual multiplicative map.

## 3. Partial moduli and the half threshold

Write $M=\log N>0$ and $W=\log Q$. Put $h_y=\log b_y/M$. Give block $i$ normalized weight

$$
w_i=(\log F_i+2\log Q_i)/M .
$$

Map bits to $\pm\sqrt{w_i}$, with positive sign on ones. Two distinct words in the same list have inner product

$$
<1-2W/M+2|h_z-h_y|.                                             \tag{3}
$$

Indeed the weights on differences before normalization sum to $\log(AB)+2W-2\log(C,Q)>2W-\log(A/B)$ by (1). Subtract twice this quantity from $M+2W$.

Fixing the bits on a prefix of total normalized weight $U$ reduces the right side by $U$ on the remaining coordinates. When

$$
g=2W/M-1+U>0,
$$

each such sublist has $O(g^{-3/2})$ words, absolutely. Here is the height refinement. On remaining coordinates set $x_y=\sum_i (2y_i-1)\log F_i/(2M)$. Differences agree with those of $h$, $|x_y|\le1/2$, and the linear functional with coefficients $\log F_i/(M\sqrt{w_i})$ has norm at most one and takes value $2x_y$. In a group of $k$ words of the same sign of $x$ with $|x|\ge r$, in an interval of length at most $(g+r^2)/4$, the squared norm of the mean is at least $4r^2$ and at most

$$
3/k+(1-1/k)(-g/2+r^2/2).
$$

Thus $k\ll1/(g+r^2)$ as $g\le4$. Split each sign into $|x|<\sqrt g$ (use $r=0$) and dyadic ranges $[r,2r)$ starting at $\sqrt g$. Subdivide each at the displayed length. This costs $O(1+g^{-1/2})$ groups at the center and $O(1+1/r)$ on each outer range. The geometric sum proves the assertion, including when nothing remains.

Consequently $Q\ge N^{1/2+\epsilon}$ gives list size $O(\epsilon^{-3/2})$ for each $\epsilon>0$. For $N=n!/4$ in full prime power blocks, even $\log Q\ge M/2-cn$ with fixed $c\ge0$ gives size $O_c((\log n)^{3/2})$. Fix the bits through a sufficiently large constant prime, costing a bounded factor. By Legendre's formula the fixed unnormalized weight is at least $(2c+1)n$ for all large $n$, since $\sum_p\log p/(p-1)$ diverges. Thus $g\gg 1/\log n$. No location of the checked prime factors is needed.


## 4. Checking small primes below half

For $N=n!/4$ in prime power blocks take $Q=\prod_{p\le n^\alpha}p^{v_p(N)}$, with fixed $0<\alpha<1/2$. Let $H$ be the maximum list size over either map and all targets. Set $\gamma$ equal to Euler's constant. Then

$$
\limsup_{n\to\infty}\frac{\log H}{n^\rho/\log n}
 \le .612\ e^{(5\gamma-1)/m}/\rho,\qquad
 (\rho,m)=
 \begin{cases}
 (1-4\alpha,1)&0<\alpha\le1/5,\\
 ((1-2\alpha)/3,3)&1/5<\alpha<1/2.
 \end{cases}                                                     \tag{4}
$$

In particular this is a subexponential list in the number of blocks even for a small fixed $\alpha$.

Use [W4.19–20, §§3–4](2026-12-11-spectral-periods.md), in the normalization of those proofs. Put $L=\log n$ and use $w_p'=(v_p(N)+2v_p(Q))\log p/n$. By the prime sum in that note, $W/n=\alpha L-\gamma+o(1)$ and $M/n=L-1+o(1)$. Fix small $\epsilon>0$. Group words by intervals of length $\epsilon n$ in $\log b$. This gives $O_\epsilon(L)$ groups. By (3), after rescaling, the off-diagonal bound is

$$
D=(1-2\alpha)L+2\gamma-1+2\epsilon+o(1).
$$

The diagonal value $(M+2W)/n$ exceeds $D$ for large $n$. Use the W4.20 restrictions and spectral sets at

$$
Y=n^\rho\exp((5\gamma-1)/m-J+4\epsilon),
$$

with $J,E$ exactly as in §4 there. In the case $m=3$, $200Y<n^\alpha$ eventually, so all weights used for the W4.20 lower bound are tripled. Thus
$A+\lambda\ge 3(\log Y-\gamma+J)+o(1)$. When $m=1$, the fixed prefix through $.75Y$ contains every checked block, also for $\alpha=1/5$ because $.75\exp(5\gamma-1-J)>1$. Here $J<.6$ from the same finite table, $\gamma>.55$ also follows from $\gamma\ge\sum_{j=1}^{20}1/j-\log 21$. The prefix contributes its full squared projection including the extra $2W/n$. Thus $A+\lambda\ge\log Y-\gamma+J+2W/n+o(1)$. In both cases the gain over $D$ is at least $\epsilon$ eventually, at unchanged cost $\exp((E+o(1))Y/\log Y)$. By W4.19 we pay at most an additional $O_\epsilon(L)$ per group. Take the logarithm, pass to the upper limit, use $E e^{-J}<.612$, and let $\epsilon$ decrease to zero.

For every fixed $0<\alpha<1/2$ this uses $\pi(n^\alpha)$ full rows and imposes no extra height condition. These list sizes alone provide neither an enumeration algorithm running in the stated bounds nor a proof that the unit target has only its empty assignment.
