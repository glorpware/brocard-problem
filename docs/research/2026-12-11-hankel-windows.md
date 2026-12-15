# Low zeros forced by a relation

Use $L=\log n$, $1/2\le B<1$, $C>1/\pi$, both fixed, and

$$
\kappa_B=\begin{cases}1&B=1/2,\cr1/(1-B)&B>1/2.\end{cases}
$$

Call a primitive nonprincipal quadratic character of conductor $q$ exceptional at $n$ if one of its nonreal nontrivial zeros has

$$
0<|\Im\rho|\le C\log\log n,\qquad \Re\rho\notin[1-B,B].
$$

The following are unconditional alternatives. Supposing no such exceptional zeros for the specified characters gives conditional bounds. There is no assumption concerning real zeros.

## 1. Almost full initial intervals

The proof of [N4.73, (9)](2026-12-11-weil-strip.md) still gives

$$
\log q\ge(\kappa_B-o(1)) n^{1-B}                                  \tag{1}
$$

for nonexceptional characters if the condition $\chi(p)\ne-1$ fails at $O(1)$ primes through $n$, with a fixed bound on their number. Indeed for any fixed test in (16) there, the relevant compact support has $p\asymp n$. Changing a bounded number of terms in the prime sum with $H$ before division by $\sqrt n$ costs $O_H((\log n)/\sqrt n)$. The rest of the proof including the final test limit is unchanged.

## 2. A low-difference relation forces many exceptional conductors

Fix any

$$
0<c<\frac{\kappa_B}{2(1-B)(2-B)},\qquad
 T=\left\lfloor c n^{2-B}/L\right\rfloor.
$$

For all sufficiently large $n$, uniformly for every positive multiple $F$ of $n!$, either the numbers $t^2-F$ for $1\le t\le T$ are independent modulo rational squares, or there are

$$
\gg_{B,c} n^B\log n
$$

distinct odd squarefree conductors $q\equiv7\bmod 8$, with $\log q<\kappa_B n^{1-B}$ and prime factors all in $(n/3,2T]$, whose quadratic characters are exceptional at $n$. In particular the conditional range under the zero test extends to any $c<2/3$ at $B=1/2$. For $B=7/8$ the exponent of $n$ in $T$ is $9/8$.

Suppose $I$ gives a nonempty square product. By [the gap bound](2026-12-11-hankel-gap.md), (2), its size is

$$
k\ge (1/(2-B)-o(1))n,                                             \tag{2}
$$

using $n\le T\le n^{3/2}$ eventually, and treating $k>n$ separately. For $D_t=\operatorname{sf}(F-t^2)$ each $D_t$ is $7\bmod 8$ and has no prime divisor through $n/3$, as in [the low-difference proof](2026-12-11-low-differences.md), taking the split there at $n^{4/5}$ instead of $n^{2/3}$ so that $T<p^2$ above the split. Every prime of $D_t$, $t\in I$, divides $t-s$ or $t+s$ for a distinct $s\in I$, hence is at most $2T$. For the primitive character of the signed squareclass $-D_t$, of conductor $D_t$, every odd prime $p\le n$ not dividing $t$ gives symbol one by reduction modulo $p$. At two the symbol is one as well. Below $n/3$ there is no exception and only a bounded number of larger primes can divide $t$.

A prime $p>n/3$ divides $D_t$ at most $2(T/p+1)$ times since $t^2\equiv F\bmod p$. Therefore

$$
\sum_{t\in I}\log D_t
 \le 2\sum_{n/3<p\le2T}(T/p+1)\log p
 \le(2c(1-B)+o(1)) n^{2-B}.                                       \tag{3}
$$

Here we used $\sum_{p\le x}(\log p)/p=\log x+O(1)$ as in A5.13 and $\sum_{p\le x}\log p=O(x)$. Choose a small $\epsilon>0$ depending only on $B,c$ so that $2c(1-B)<(\kappa_B-\epsilon)/(2-B)$. Equations (2)–(3) give $\gg_{B,c} n$ positions with $\log D_t<(\kappa_B-\epsilon)n^{1-B}$. Their characters must be exceptional by (1). Each conductor occurs $O(1+T/n)$ times by taking any one of its prime factors, proving the count. Multiple characters can have a common zero, so this counts conductors only.

## 3. Short neighborhoods in the original offset graph

For all sufficiently large integers $n$, let $m\ge2$ be an integer with $n!\mid m^2-1$, put $H_a=a^2+2am+1$ for any subset of offsets $2\le a\le n-1$, and $d_a=\operatorname{sf}(H_a)$. If $d_a>1$ then $d_a\equiv1\bmod8$ with all its prime factors above $n/3$ by R1.53. At every odd prime $p\le n$ not dividing $(a-1)(a+1)$ the value $H_a$ reduces to a nonzero square, since $m\equiv\pm1\bmod p$. At two and at primes through $n/3$ the character of $d_a$ is one by the same local calculation as in R1.53. The other primes through $n$ dividing $(a-1)(a+1)$ are bounded in number, uniformly. Thus (1) applies to every such nonexceptional $d_a$.

In the parity graph of R1.42 every odd-valuation prime of a nonsquare vertex in an unmarked component is paired with exactly one other vertex, and divides $ab-1$ for that neighbor $b$. Hence

$$
\log d_a\le 2\deg(a)\log n.
$$

For any fixed $0<\epsilon<\kappa_B/2$, every such vertex of degree below $(\kappa_B/2-\epsilon)n^{1-B}/\log n$ yields an exceptional character for all sufficiently large $n$. Any $D$ distinct such vertices for a single $n,m$ and offset set yield at least $D/2$ distinct exceptional conductors, by taking a prime of each $d_a$. If no character attached to a nonsquare vertex in an unmarked component is exceptional, the nonsquare relation dimension is at most

$$
(2/\kappa_B+o(1))\thinspace\frac{\operatorname{card}\lbrace\text{offsets}\rbrace\log n}{n^{1-B}},
$$

because the unmarked components are disjoint, and every nonsquare component must have at least the displayed degree threshold in vertices. Let $\epsilon$ decrease after the limit. Square vertices are isolated and can be added separately using R1.51 or, at $\log m\le C_0 nL$, the [proof of R1.46, §5](2026-12-11-probe-rank.md), giving at most $\log_2 L+O_{C_0}(1)$ square vertices even at this more general height.

All the comparisons use the existing proofs of R1.42, R1.46, R1.51–53, A5.13 and N4.70–73, with the indicated changes. For the primitive character convention see H. L. Montgomery and R. C. Vaughan (2006), *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, [DOI](https://doi.org/10.1017/CBO9780511618314), §9.3, Theorem 9.13 and proof, pp. 295–297. There is no unconditional exclusion of the exceptional characters and no implication that a Brown solution forces a relation.
