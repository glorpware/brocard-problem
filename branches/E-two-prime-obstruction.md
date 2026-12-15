# E1 — How much of the factorial does the unit equation need?

### E1.25 Two factorial valuations force a large prime in consecutive integers

**Plain statement:** Let $F=n!$ and $n\ge8$. Suppose $a$ is a positive integer, $B=a(a+1)$, and

$$
v_2(B)\ge v_2(F/4),\qquad v_3(B)\ge v_3(F).
$$

Under ordinary integer abc, uniformly over these $a$, as $n\to\infty$,

$$
\log\prod_{\substack{q\mid B\cr q>n}}q\ \ge\ (S-1-o(1))n,\qquad
P^+(B)\ \ge\ (S-o(1))n,\qquad S=\log2+\tfrac12\log3=1.242453\ldots .
$$

Here $P^+$ denotes the largest prime factor. In particular the two valuations eventually rule out an $n$-smooth consecutive pair. The size of $a$, the presence of the other primes below $n$ and the allocation of the 2- and 3-powers to the two neighbours are all unrestricted. A Brocard pair requires $B=F/4$, which is $n$-smooth.

**Proof idea:** Write $R=\operatorname{rad}(B)$ and $E=B/R$. Applying abc to $a+1=b$ gives $b\le K_\varepsilon R^{1+\varepsilon}$. Since $a(a+1)<b^2$, one obtains

$$
E<K_\varepsilon^2 R^{1+2\varepsilon}.
$$

For any fixed finite set $S_0$ of primes, factorial-sized valuations at those primes (allowing a bounded subtraction at each) imply by Legendre's formula that

$$
\log E\ge n\sum_{p\in S_0}\frac{\log p}{p-1}-O_{S_0}(\log n).
$$

One copy of each prime has already been removed in $E$. For $S_0=\lbrace2,3\rbrace$, division by $n$ and passage to the lower limit give $\liminf\log R/n\ge S/(1+2\varepsilon)$ along *any* sequence of admissible pairs. Now let $\varepsilon$ decrease to zero. The primes through $n$ contribute at most $\vartheta(n)\sim n$. Also $\log R\le\vartheta(P^+(B))$, so the prime number theorem gives the second conclusion. This order of limits allows the constant to depend on $\varepsilon$.

The weight $\log p/(p-1)$ decreases for $p>1$. No single prime exceeds the budget one. The only pairs of distinct primes exceeding it are $\lbrace2,3\rbrace$, $\lbrace2,5\rbrace$ and $\lbrace2,7\rbrace$: $\log3/2+\log5/4<1$ and $\log2+\log11/10<1$. This identifies which pairs this argument can use. It leaves open what finer methods can show with one valuation.

### E1.26 The excess prime-power inequality

**Plain statement:** Writing $R=\operatorname{rad}(a(a+1))$, a numerical estimate $a+1\le K R^{1+\varepsilon}$ implies $a(a+1)/R<K^2R^{1+2\varepsilon}$.

**Proof idea:** Square the first bound, use $a(a+1)<(a+1)^2$, and divide by $R>0$.

**Lean:** `Brocard.adjacent_radical_excess`. The formal statement checks this scalar inequality. Legendre's formula, the limits and the moving largest-prime conclusion are the written argument in E1.25. [AdjacentRadicalExcess.lean](../lean/Brocard/Geometry/AdjacentRadicalExcess.lean)

### E1.28 Explicit cutoffs from two or ten fixed primes

**Plain statement:** Both bounds here are conditional on [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality), the explicit rational abc inequality with constants $K_j=2^{2^{2^{12j+90}}}$. It was announced without a published proof, the released archive states it with a proof placeholder, and this project assumes it. At its parameter $j=8$ the abc exponent is $1+1/9$. Under E1.43 at $j=8$, if the two valuations above hold and $B$ is $n$-smooth, then

$$
n<2^{\thinspace2^{186}+7}.
$$

This endpoint controls arbitrary consecutive pairs with the two valuations. The bound E1.22 for the exact equation is smaller. Under E1.43 at $j=0$, the ten valuations at the primes through 29 give $n<2^{2^{90}+6}$ (second paragraph below).

**Proof idea:** Put $H=2^{2^{186}}$ so $K_8=2^H$. Legendre's digit formula gives $v_p(n!)=(n-s_p(n))/(p-1)$ and $s_p(n)\le(p-1)(1+\log_p n)$. Thus $\log E\ge S n-2\log n-4\log2-2\log3$. For $\log n\ge1000$ the last three terms cost less than $10^{-6}n$. Smoothness gives $\log R\le\vartheta(n)<1.00000075n$. Since $S>1.2424$ and $1.2424-10^{-6}-(11/9)1.00000075>2\log2/128$, the excess inequality forces $n<128H$ in this range. Smaller $n$ already satisfy the bound. The parameter is the first in the family of E1.43 with $1+2/(j+1)<S$. [Statement and source of E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) · [Platt–Trudgian, Corollary 2](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/2016.Platt.pdf#page=2)

The same calculation quantifies the tradeoff between the abc exponent and the amount of factorial data retained. Take the ten primes through 29 and require only $v_p(B)\ge v_p(n!/4)$ there. Their weight sum $S_{29}=\sum_{p\le29}\log p/(p-1)>3.026$. This already admits $j=0$, the smallest constant in E1.43. The first nine primes have total weight below 2.906. Since the weights decrease with the prime, ten is the smallest set size that crosses three by this argument. Indeed,

$$
\log E\ge S_{29}n-10\log n-2\sum_{p\le29}\log p-2\log2.
$$

For $\log n\ge1000$ the subtracted error is below $0.001n$. The digit-bound argument above gives this estimate prime by prime. The numerical lower bound for $S_{29}$ can be checked in rational arithmetic by summing the first 80 terms of $2\sum_{k\ge0}((p-1)/(p+1))^{2k+1}/(2k+1)$ for each logarithm. The remaining sum for each log is at most $2t^{161}/(161(1-t^2))$, where $t=(p-1)/(p+1)$. This also checks the nine-prime upper bound. Since $3.026-0.001-3(1.00000075)>2\log 2/64$, an $n$-smooth pair carrying only these ten valuations must, under E1.43 at $j=0$, satisfy

$$
n<64\cdot2^{2^{90}}=2^{\thinspace2^{90}+6}.
$$

This follows from $\log E<2(\log2)2^{2^{90}}+3\vartheta(n)$; smaller $n$ already satisfy the bound. Thus dispensing with the exact height and all the factorial valuations above 29 enlarges the **dyadic upper bound** by a factor of just $2^{94}$. This compares the two conditional bounds, without estimating where the last actual exception lies.

### What a practical bound must improve

There is a choice of four allocations of the two prime powers to consecutive integers. If they divide opposite sides, the smaller cofactors satisfy an equation of the form $2^u x-3^v y=\pm1$, with $x,y$ still smooth under the hypothesis. If they divide the same side, that side is a multiple of $2^u3^v$. A specialized estimate for either case can keep the places 2 and 3 fixed as $n$ grows. Counting $S$-units for fixed $S$ alone leaves the cofactors' allowed primes growing with $n$. A practical target is to show that the log of the excess contributed by 2 and 3 is at most $1.2421n$ for all $n$-smooth neighbours with $n\ge100001$. This is enough even at the P4 frontier: $(2\log n+4\log2+2\log3)/n$ decreases there and is less than $0.00029$ at $10^5$, whereas $S-1.2421>0.00035$. The target only constrains two valuations. The finite catalogue below provides adversarial examples before one attempts a uniform version. [Catalogue test](T-smooth-profiles.md)
