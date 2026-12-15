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

## A wider exclusion range with sparse exceptions

Take the all-plus target. Put $1/\sqrt e<\theta\le1$ and fix $0<C<\theta\sqrt e/(2\log2)$. The [proof](../docs/research/2026-12-11-dense-inert.md) uses $L=\log X$, $M=\log L$, the primitive character $\chi$ of a signed squarefree integer $u\ne0,1$, and $I_n(\chi)=W(u)$. This yields a larger leading constant than A5.27 on most indices. It allows a power-sized exceptional set that might contain every Brown index.

### A5.37 Cancellation before the least-nonresidue argument

**Plain statement:** Suppose $\chi$ has conductor $q\le X^{C'M}$ with prime factors at most $2X$. For fixed $b_1>\max(1,2C'\log2)$ and $A>0$, its sum through any $R\ge X^{b_1}$ is $O_A(RL^{-A})$.

**Proof idea:** In the presence of a prime factor at least $X^h$ for small fixed $h>0$, keep that prime for the final complete sum. Merge the remaining factors until no two fit in one differencing bin. The alternative with all primes small permits much denser packing and a terminal product excluding the very smallest primes. In both cases the number of shifts in the last polynomial leaves room for a saving by the complete character bound. Apply the iterative inequality of R1.52.

### A5.38 Inert primes above a power cutoff

**Plain statement:** For $C<C'<\theta\sqrt e/(2\log2)$ and the conductors of A5.37, there are fixed $0<\delta<r<\theta$ such that $\sum_{X^\delta<p\le X^r,\thinspace\chi(p)=-1}1/p$ is bounded below by a positive constant.

**Proof idea:** Sieve small primes out of a logarithmic interval ending at exponent $b$ with $b_1<b<r\sqrt e$, taking $b_1$ near its lower limit. Group by halving the exponent and truncate inclusion-exclusion at increasing orders. A5.37 gives small signed mass. The harmonic mass on any translate has a common upper bound by multiplying by small smooth numbers. The larger primes can account for only $\log(b/r)<1/2$ in reciprocal sum, so some inert mass must lie inside the band.

### A5.39 Simultaneously many failed rows

**Plain statement:** For some constants $\mu,\kappa>0$, outside $O(Z X^{-\kappa})$ indices in **every** interval of $Z\ge X^\theta$ consecutive integers in $[X,2X)$, every signed squarefree $u\ne0,1$ of size at most $n^{C\log\log n}$ with prime factors at most $n$ has $I_n(\chi)>\mu\log n$.

**Proof idea:** First list the possible labels at any near agreement, using only common odd-valuation primes within short subintervals. The product test behind A5.32 keeps this union below $O_\gamma(X^\gamma L)$ for arbitrarily small fixed $\gamma$, decreasing the allowed error. For each listed label the inert primes of A5.38 are a fixed set. A7.16 makes a large bias in their valuation parities exceptional with a power saving. This leaves room to sum over the list.

### A5.40 Consequences for all ramified vectors

**Plain statement:** At the same good indices as in A5.39, after adjusting constants, every nonidentity $d\in W_1$ has both $d$ and $\operatorname{sf}(Dd)$ larger than $n^{C\log\log n}$ even after removing a factor of two, where $D=\operatorname{sf}(n!)$. Each contains more than $C\log\log n$ odd primes. The size and count statements also hold for both squarefree parts of an odd-row passing split except for the square upper case on that side.

**Proof idea:** The ramified rows of B5.12 force the characters of $d$ and $-\operatorname{sf}(Dd)$ each to have zero inert mass. This works also with the extra column at two. Apply A5.39 with a slightly larger $C$ and use the size of the largest allowed prime. For a split use the two signed characters of A5.27.

## Comparing ramified vectors of unrestricted height

Here are consequences of [the moving-window proof](../docs/research/2026-12-11-rigidity.md). Fix $0<C<\sqrt e/(2\log 2)$ and $\varepsilon>0$. Put $L=\log X$, $M=\log L$, $H=\lfloor\rho L\rfloor$. For suitable fixed $\rho,\kappa>0$ the conclusions below hold simultaneously outside $O(X\exp(-\kappa L\log M/M))$ starts $X\le x<2X$. Write $G=\prod_{j=1}^H(x+j)$, $D_N=\operatorname{sf}(N!)$, $E=\lbrace p>2:p\mid D_x,\ p\nmid G\rbrace$ with $p$ prime. Use $w(p)=(\log p)/p$.

At any $N\in[x,x+H]$ take any $d\in W_1(N)$ of [B5.12](B-order-ranks.md) including the identity, with the extra column at two when applicable. Call $d$ and $-\operatorname{sf}(D_Nd)$ the two signed labels. The profile is the subset of $E$ dividing $d$.

### A5.41 Cancellation for arbitrary subsets of increments

**Plain statement:** For every nonempty subset of $x+1,\ldots,x+H$ let $R$ be the squarefree part of its product. Then each sum of $w(p)(R/p)$ over odd primes up to $X$ or over odd primes dividing $D_x$ has modulus at most $\varepsilon L$, simultaneously for all these subsets.

**Proof idea:** In short pieces freeze the large primes, take a high moment and use A5.31 to get short lists for large character sums. Outside a further small set each increment supplies more than $L/2$ log weight of prime divisors unique to that increment and having odd exponent. A listed $R$ would therefore have too many factors dividing the increments. Sample those primes by log weight up to a small product threshold and average the hit conditions by the Chinese remainder theorem. The bound is uniform over the subsets.

### A5.42 Separation of arbitrary ramified vectors

**Plain statement:** For any two choices, even at the same index, either the positive labels agree, the negative labels agree, or the product of primes in the symmetric difference of their profiles exceeds $X^{CM}$. This holds without a size restriction on either label.

**Proof idea:** Apply the estimates behind A5.41 to the squarefree parts of the products of like-signed labels. If the profiles are too close, one product is unbiased both on the odd ramified primes and on a narrower band near $X$, as is the product of the increments between the indices. The two symbols cannot both be negative at a stable ramified prime. The narrow band first forces the other product to be small. The entire ramified set and A5.39 then force it to be one. At equal indices the products coincide, so the narrow and full tests apply directly.

### A5.43 Recurrence of a profile and the additional rows

**Plain statement:** Each represented profile has one common signed label and at most one pair per index. A signed label $a$ recurring at $k$ distinct indices has $\sum_{p\mid a}w(p)\le(2^{-k}+\varepsilon)L$. For $k$ occurrences in $W_{f_3}$ the union of its prime divisors up to $X$ above two and all primes $2<p\le X$ with $p\equiv\pm1\bmod8$ and $(a/p)=-1$ has weight at most $(2^{1-k}+\varepsilon)L$.

**Proof idea:** Pairs sharing a coordinate pairwise must have a common coordinate, so apply A5.42. At an odd prime dividing that label outside $G$, the opposite labels are residues. Their ratios force all factorial increments from the first occurrence to be squares modulo that prime. For the indicated extra primes the level-three tests force the same conclusion. Expanding the simultaneous residue indicators gives A5.41 for each nonconstant term, and the normalized coefficients sum to one.
