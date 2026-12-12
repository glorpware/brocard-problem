# A5 · How many small squarefree labels can fit a word of signs?

**Precise link.** Let $L=\log n$, $M=\log L$, $E_n$ the odd primes with odd factorial valuation. Give prime $p$ weight $(\log p)/p$. Prescribe any signs $\sigma_p$ on $E_n$. For a signed squarefree integer $u\ne0$, let $W(u)$ count the weight where $(u/p)=-\sigma_p$, ignoring zeros. A Brown solution supplies two zero-error labels for the all-plus target, $-\operatorname{sf}((m-1)/2)$ and $\operatorname{sf}((m+1)/2)$. The upper label can equal one. This section counts possibilities and does not decide which ones occur.

[Full proof, including small prime factors](../docs/research/2026-12-11-sparse-signs.md). Assume all prime factors of $|u|$ are at most $n^K$, with $K\ge1$ fixed. Heights I and II mean respectively $|u|\le n^{CM}$ and $|u|\le\exp(cL^2/(2\log 2))$ for fixed $C,c>0$.

### A5.31 Near orthogonality at both heights

**Plain statement:** For distinct odd parts $d,e$ of the absolute values, the correlation sum of the two Jacobi symbols $(x/d),(x/e)$ on intervals of at most $Z$ integers is $O_A(ZL^{-A})$ in I for $Z\ge n^b$ and some fixed $b=b(C,K)$. In II it is $O_A(Zn^{-A})$ for $\log Z\ge b L^2/M$ with any fixed $b>c$, for each fixed $A>0$.

**Proof idea:** Extend the differencing in R1.52 by reserving only sufficiently large prime factors for the final complete sum. They supply enough log weight since much smaller primes cannot build the required modulus. At each reserved prime, average the Weil bound plus a separate collision indicator. Independence modulo the reserved product gives a power saving before undoing the differences. Truncate inclusion-exclusion at first passage of a divisor threshold to handle shared primes even in shifted intervals.

### A5.32 Lists for arbitrary requested signs

**Plain statement:** For any fixed $\epsilon>0$, all but $O_\epsilon(L)$ of the labels in I have $|W(u)-L/4|\le\epsilon L$. In II at most $n^{c/a+o(1)}$ fail for each fixed $0<a<\min(1,2\epsilon)$. Both estimates are uniform over all requested signs, with the height constants fixed.

**Proof idea:** Separate four possible factors at two and use reciprocity. Expand a high power of a weighted sum over primes above $n^a$. Unique factorization bounds the squared weight on each product by a factorial times its original weight. Apply A5.31 to bound the norm of the matrix of pairwise correlations on each dyadic interval of products. Combine the intervals and use A7.13 to recover total weight $L/2+o(L)$.

### A5.33 Shorter lists for near agreement

**Plain statement:** At every sufficiently large index the number of labels in I with $W(u)\le A L^{3/4}$, for fixed $A\ge0$, is $O_A(L^{7/8})$. For exact agreement it is at most $L^{1/2+o(1)}$ on a density-one set of indices independent of the requested signs. These upper bounds also hold for disagreements of the actual row outputs in A5.30.

**Proof idea:** Multiply the large-prime test by an Euler product on the smaller tested primes. Each unit of reciprocal mass enters twice in the log of the squared signal and only once in the norm estimate. A7.13 supplies $M/8+O(1)$ reciprocal mass before the large primes. For typical indices use the entire small-prime range and estimate its variance by splitting at multiples of $p^2$ and $r$ for primes $p<r$. The additional row errors at ramified primes can only shrink these lists.

### A5.34 Counting candidates over a whole dyadic interval

**Plain statement:** Fix the target signs across indices, for example all plus. The union of zero-error lists over $X\le n\le2X$ has size $O((\log X)^s)$ for some fixed $s=s(C,K)$ under I and at most $X^{c+o(1)}$ under II, with the height checked at the witnessing index.

**Proof idea:** In I every index in a short fixed-ratio interval has a common band of primes of valuation one. The products in A5.32 then occupy only a bounded number of dyadic intervals. In II divide the indices into pieces of length $X^{1-\theta}$ and use a much broader band. Exclude primes dividing any intervening integer, at negligible reciprocal cost. Apply the same product estimate on each piece and then let $\theta$ tend to zero.
