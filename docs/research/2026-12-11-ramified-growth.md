# Two large ramified products at every factorial field

Let $F=n!=Ds^2$ with $D>1$ squarefree and $n\ge4$. For the maximal order of $\mathbb Q(\sqrt D)$, let $\eta>1$ generate the group of totally positive units and write

$$
T=\operatorname{Tr}\eta,\quad C_+=\operatorname{sf}(T+2),\quad C_-=\operatorname{sf}(T-2).
$$

The ramified relation in [the ray proof](2026-12-11-ray-profiles.md) Claim C says the product of the rational primes in the unique nonempty narrow-principal relation among distinct ramified prime ideals is $C_+$. The following lower bounds hold on the entire sequence of factorial fields, without assuming that $F+1$ is a square.

For every fixed $0<c<1/(4\log2)$ and all sufficiently large $n$, each of $C_+,C_-$, **even after removing a possible factor 2**, is larger than $n^{c\log\log n}$ and has more than $c\log\log n$ prime divisors. Their odd prime supports partition the odd ramified primes.

Indeed $T^2-4=D w^2$ for some nonzero integer $w$, and the greatest common divisor of $T-2,T+2$ divides 4. Thus the odd prime supports have the stated property. Moreover $C_+>1$: if $T+2=t^2$ then $\xi=(\eta+1)/t\in\mathbb Q(\sqrt D)$ has $\xi^2=\eta$, is a totally positive algebraic integer by the monic equation over the maximal order and has norm 1. This contradicts the choice of generator. In particular both $C_+$ and $-C_-$ are nontrivial squareclasses. The corresponding characters cannot be negative at an odd prime dividing $D$. At a prime of $C_+$ the trace is $-2\bmod p$, so $T-2\equiv-4$ forces $(-C_-/p)=1$. At a prime of $C_-$ the other factor gives $(C_+/p)=1$. Consequently both characters have zero inert mass. Their conductors have only primes through $n$. Use [the two-stage estimate](2026-12-11-two-stage-cores.md) (21) with $c$ increased slightly for the size claim, and the factor-count variant in [the distance proof](2026-12-11-row-distance.md) for the support claim, absorbing all factors at 2 in the margin. These conclusions also follow with $n^A$ and any fixed support size from [the dilation proof](2026-12-11-dilated-difference.md) even without the growing version.

In particular the odd-valuation rows at odd primes in [the distance proof](2026-12-11-row-distance.md), taken alone, **cannot** eliminate nonsquare upper parts whenever $2\mid D$ or $D\equiv1\bmod4$, at every sufficiently large such $n$. In the first case $C_+\mid D$ and $D/C_+=C_-$ including the factors at 2. In the second case 2 is unramified, so $2\nmid C_+$ by Claim C, and $2\nmid C_-$ follows from $C_+C_-$ having squareclass $D$. Thus $C_+$ supplies a nontrivial member of the space in either case. For $D\equiv3\bmod4$ both trace factors can include 2, which need not be allowed for an upper part. There is no inconsistency with a trivial projected kernel after adding the even-valuation rows.

For clarity the first case occurs infinitely often. At every even integer $n=4j+2$ the parity of $v_2(n!)$ changes from the preceding index. Hence at least one of the two consecutive indices has even $D$. The infinitely many nontrivial odd-row assignments do not guarantee any true solution.

## How even-valuation rows read this class

Suppose $C_+\mid D$ and put $a_0=D/C_+$. The corresponding squarefree split extends to all odd quadratic rows through $n$ exactly when for each odd $p\le n$ with $p\nmid D$ and $(-D/p)=1$ we have $(C_+/p)=1$. Indeed the choice of the whole even-exponent block can place it in the lower part if $(C_+/p)=1$, or in the upper part if $(-a_0/p)=1$. The product of these symbols is $(-D/p)$. The choices for different even-exponent blocks do not affect other quadratic symbols.

At these test primes let $M_p=p-(D/p)$, a multiple of 4. Then $(C_+/p)=-1$ is equivalent to

$$
v_2(\operatorname{ord}(\eta\bmod p\mathcal O))=v_2(M_p).
$$

Indeed the norm-one group in the residue algebra is cyclic of order $M_p$, by the split or nonsplit two-dimensional algebra over the finite field. An element fails to be a square exactly when its order has maximal 2-part. When $\eta\not\equiv-1$ its trace plus two is nonzero modulo $p$ (norm one, reduced algebra, characteristic polynomial). It is a square exactly when $\eta$ is a square in the group. One direction uses $(v+v^{-1})^2$ for a norm-one square root $v$, and the other uses $(\eta+1)/\sqrt{T+2}$. When $\eta\equiv-1$, it is a square because $4\mid M_p$, and $T-2\equiv-4$ gives $(-a_0/p)=1$ since $a_0=C_-$. Thus $(C_+/p)=1$ there also.

This provides a precise obstruction in terms of **a single local order** to extending the distinguished ramified assignment. It says nothing about eliminating upper squares, whose upper class is trivial. It does not assert that a prime with the indicated order always exists.
