# Quadratic rows with larger conductors

**Precise connection to character sums.** For $F=n!$, set $L=\log n$, $M=\log L$, and write $\operatorname{sf}(a)$ for the positive squarefree part of $a>0$. Use the [quadratic rows](A-factorial-inert-mass.md) at the odd primes $p$ of odd valuation in $F$. For a coprime split $ab=F/4$, these require $b$ to be a quadratic residue at $p\mid a$ and $-a$ at $p\mid b$. Write $I_n(\chi)$ for the sum of $(\log p)/p$ over these primes where $\chi(p)=-1$.

The [proof](../docs/research/2026-12-11-two-stage-cores.md) increases the size constant in A5.14–15. Throughout this file fix $0<c<1/(4\log 2)$ and $\theta=c\log 2$. The character $\chi$ is nonprincipal, primitive and quadratic, has conductor at most $n^{cM}$ and all its conductor primes are at most $n$. There is no evaluated onset.

### A5.17 Expanding the prime weights in the middle

**Plain statement:** There exists $\delta\asymp_c L^{-\theta}/M$ for which the absolute value of the sum of $\chi(x)\exp(2\pi i f(x))$ on any interval in $[1,X]$ is $O_{c,J}(X L^{-J})$ for each fixed $J>0$, whenever $n^{1-10\delta}\le X\le4n$ and the real continuously differentiable phase $f$ has total variation at most $n^{3\delta}$.

**Proof idea:** Enlarge the summation interval by multiplying the argument by a prime. Remove only very large factors of the conductor by differencing before expanding the prime weights. Every resulting progression still has room for the second round of differences, which removes all but one factor. For each fixed prime tuple count collisions over every shift, assigning zero to incompatible progressions. A complete polynomial character sum and its correlations then give enough saving to absorb both sets of square roots.

### A5.18 Inert mass after two rounds of differences

**Plain statement:** Uniformly for these characters, $I_n(\chi)\gg_c L^{1-2\theta}/M^4$.

**Proof idea:** Use A5.17 on the long variables in the prime sums and in the rough integer sums of A5.13. The small-prime cutoff has logarithm of order $L^{1-\theta}/M^2$, which still exceeds the digit threshold in A7.8. The nonnegative replacement in A5.13 forces inert primes of total reciprocal weight at least a constant times $L^{-\theta}/M^2$. Multiplying by the log of the cutoff gives the result.

### A5.19 Large squarefree parts on both sides

**Plain statement:** For all sufficiently large $n$, every split passing these rows has $\operatorname{sf}(a)>n^{c\log\log n}$ and either $\operatorname{sf}(b)=1$ or $\operatorname{sf}(b)>n^{c\log\log n}$. For distinct compatible upper parts $k,l$, the same lower bound holds for both $\operatorname{sf}(kl)$ and $\operatorname{sf}(F)/\operatorname{sf}(kl)$.

**Proof idea:** The signed characters of $-\operatorname{sf}(a)$ and $\operatorname{sf}(b)$ take only values zero and one on the test primes. Apply A5.18 with a little slack for the dyadic conductor. Only the upper square can give a principal character. Apply this to the product in A5.15 to get the distance statement. The separate lower bound for the number of supporting primes remains the one in A5.15.

Every Brown solution passes the rows since $b-a=1$. The [ramified relation](A-ray-blocks.md) explains why they can also admit nontrivial upper parts independently of that gap.
