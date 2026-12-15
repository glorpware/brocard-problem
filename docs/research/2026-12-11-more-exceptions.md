# Products amplify the zero alternative

This uses [R1.71](2026-12-11-hankel-gap.md), [R1.72–74](2026-12-11-hankel-windows.md) and their notation. The character comparison (1) there still holds if the number of primes through $n$ giving $-1$ is $o(n/\log n)$. The proof already gives an error $O_H((\log n)/n)$ per prime after normalization at any fixed test $H$. This is a sequential statement, uniform over any family with a common $o(n/\log n)$ upper bound. Real zeros remain unrestricted.

Take fixed $B,C$ as in R1.72, and a fixed $c$ as below. Use distinct indices in each relation. Take $T=T(n)\ge n$ and a positive integer $h=h(n)$ with

$$
hT\le c n^{2-B}/\log n,\qquad
 0<c<\frac{\kappa_B}{2(1-B)(2-B)}.
$$

For any positive multiple $F$ of $n!$, if the differences $t^2-F$, $1\le t\le T$, admit a nonempty square product, then at least

$$
\binom{\lfloor b n\rfloor}{h}                                     \tag{1}
$$

distinct squarefree conductors $q$, with $b=b(B,c)>0$ fixed and $n$ large, have exceptional characters at $n$. Moreover $q\equiv(-1)^h\bmod 8$, $\log q<\kappa_B n^{1-B}$ and all prime factors lie in $(n/3,2T]$. At $h=1$ the count in R1.73 becomes linear. Taking fixed $0<\alpha<1-B$, $T=\lfloor n^{1+\alpha}\rfloor$ and $h=\lfloor c n^{2-B}/(T\log n)\rfloor$, the count is $\exp(\Omega_{B,c,\alpha}(n^{1-B-\alpha}))$ by $\binom{K}{h}\ge(K/h)^h$.

Indeed every relation has $k\ge(1/(2-B)-o(1))n$ by R1.71 since $\log T\le(2-B)\log n+O(1)$ and $T\le n^{3/2}$. The sum of $\log D_t$ on the relation, $D_t=\operatorname{sf}(F-t^2)$, is at most

$$
2T\log(6T/n)+O(T)\le(2c(1-B)+o(1))n^{2-B}/h
$$

by the same incidence argument. Take $\epsilon>0$ with $2c(1-B)<(\kappa_B-\epsilon)/(2-B)$. At least $\lfloor b n\rfloor$ of the positions have
$\log D_t<(\kappa_B-\epsilon)n^{1-B}/h$
for some $b>0$. On any $h$ of them take the squarefree part $q$ of the product of the $D_t$. The signed discriminant $(-1)^h q$ is $1\bmod8$ because each $D_t\equiv7\bmod8$ and every removed odd square is $1\bmod8$. For odd $h$ the congruence excludes $q=1$. For even $h$ that equality gives a square product of at most $h$ terms. Any equality between conductors of two distinct $h$-subsets gives a square product on their nonempty symmetric difference of at most $2h$ terms, of even cardinality. Both contradictions follow from the minimum length since $h=O(\sqrt n/\log n)$.

This signed squarefree discriminant gives a primitive quadratic character of conductor $q$. On the primes through $n/3$ it is one, by first dividing out $p^{2v_p(t)}$ in each $t^2-F$, as in [R1.67](2026-12-11-low-differences.md), and then passing to its signed squarefree part. All square factors removed when passing from the product of the $D_t$ to $q$ are invertible at these primes. Above $n/3$ and through $n$, at primes not dividing any of the chosen $t$, each signed factor $-D_t$ is square and nonzero modulo the prime. At most $h$ primes can be lost since $T<(n/3)^2$ eventually. Thus (1) of the previous note with the expanded prime allowance applies, forcing an exceptional zero because the log conductor has fixed slack. This proves the alternatives. No assertion about the distinctness of the zeros is needed.

For the original offset graph R1.42, one can also take many products. Select $s$ nonsquare vertices, all in unmarked components and omitting at least one vertex of every such component. If their degree sum is at most

$$
(\kappa_B-\epsilon)n^{1-B}/(2\log n)
$$

for fixed $0<\epsilon<\kappa_B$, there are at least $2^s-1$ distinct exceptional conductors $q\equiv1\bmod8$, all with $\log q<\kappa_B n^{1-B}$. Indeed no nonempty subset of these vertices is a relation since the component indicators form a disjoint basis. Each vertex has positive degree, giving $s=O(\sqrt n/\log n)$. For every nonempty subset, take the squarefree part of the product of its $d_a$ from R1.74. The degree bound controls the sum of their logarithms. These products give distinct nontrivial conductors as above. The only possible negative symbols through $n$ are at the $O(s)$ primes above $n/3$ dividing some $a^2-1$ in the subset. Apply the same comparison to finish.
