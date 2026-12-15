# Distance between two compatible squarefree cores

For $n\ge4$ write $F=n!$, $N=F/4$, $D=\operatorname{sf}(N)$ and let $\mathcal C_n$ be the set of positive divisors $k\mid D$ such that at every odd $p\mid D$

$$
(k/p)=1\quad(p\nmid k),\qquad (-(D/k)/p)=1\quad(p\mid k).
$$

Every coprime positive split $ab=N$ passing the odd-valuation quadratic rows gives $k=\operatorname{sf}(b)\in\mathcal C_n$. Conversely every such $k$ is realized by a split for these rows alone. Assign to $b$ precisely the full prime powers with prime dividing $k$ and put the rest in $a$. Then $a,b$ differ from $D/k,k$ respectively by square factors, invertible at the rows where the corresponding Legendre symbols are needed.

The set $\mathcal C_n$, including $1$, is a binary vector space when divisors are identified with their supports. If $k,l\in\mathcal C_n$, put $g=\gcd(k,l)$, $k=g u$, $l=g v$, so $d=\operatorname{sf}(kl)=uv$. Check the following cases only at odd $p\mid D$. At $p\nmid d$ either both are prime to $p$, in which case multiply their upper symbols, or both are divisible by $p$, in which case multiply the symbols of $-D/k,-D/l$. Both give $(d/p)=1$ since removing square factors does not change a nonzero symbol. At $p\mid d$ multiply one upper and one lower symbol. This gives $(-(D/d)/p)=1$ since again the products differ from the desired arguments by rational squares which are units at $p$. For example, when $p\mid k$ alone the product is $-(D/d)v^2$. When $p$ divides both $k$ and $l$, the product of the two lower arguments is $d(D/(gd))^2$.

For any fixed $c<1/(8\log2)$ with $c>0$, all sufficiently large $n$ and all distinct $k,l\in\mathcal C_n$ we consequently have by [the growing bound](2026-12-11-rough-cores.md)

$$
n^{c\log\log n}<\operatorname{sf}(kl)<D n^{-c\log\log n}.
$$

The individual Hamming distances of the supports also satisfy, for every fixed $0<c'<1/(4\log2)$,

$$
c'\log\log n < \omega(\operatorname{sf}(kl))
    <\omega(D)-c'\log\log n.
$$

For this last strengthening observe that the only uses of $\log q\le c L M$ in [the growing bound](2026-12-11-rough-cores.md) are the packing $t\le\lceil2cM+4\rceil$ and the crude bound $\omega(q)\ll L M$, where $L=\log n$, $M=\log L$. When $\omega(q)\le c'M+1$, choose $c$ with $c'/2<c<1/(8\log2)$ and use one factor per prime power. The dyadic factor counts at most once. All estimates then hold unchanged. The two character conductors of the split for $d$ have at most $\omega(d)+1,\omega(D/d)+1$ prime factors respectively, each at most $n$. As $d>1$, both signed characters are nonprincipal, proving the two strict inequalities. In fact each of these signed conductors requires more than $c'M$ factors if packed into pairwise coprime factors at most $n$: remove the chosen $q_0$ factors by dividing each bin by its gcd with $q_0$ and omit empty bins. The bound $\omega(q)\ll LM$ follows automatically from such a packing if it exists.

Only odd-valuation rows at odd primes have been used. Equal upper squarefree parts can still occur for distinct assignments of even prime-power blocks. In particular this distance bound has no conflict with the small-support false survivors in [the growing-order character tests](2026-12-11-growing-orders.md), whose upper squarefree parts are all one when the order bound is even.
