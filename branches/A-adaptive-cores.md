# Forcing many primes almost as large as the index

**Precise link.** Retain the [odd-valuation rows](A-two-stage-cores.md) on coprime splits $ab=n!/4$. At each odd prime $p$ of odd factorial valuation the required Legendre symbol is $(b/p)=1$ if $p\mid a$ and $(-a/p)=1$ if $p\mid b$. Write $L=\log n$, $M=\log L$, $N=\log M$ and $\log_2 x=(\log x)/\log 2$. The [proof](../docs/research/2026-12-11-adaptive-cores.md) treats the following larger conductor range.

Let $\chi$ be a nonprincipal primitive quadratic Dirichlet character of conductor $q\le n^{cM}$, all of whose prime factors are at most $n$. Fix $0<c<1/(2\log 2)$ and $0<\eta<\min(1/100,1-2c\log 2)$. In decreasing order write the odd prime factors of $q$ as $p_1,p_2,\dots$, padding with ones. Put $\beta_0=C_0 L^{-1/4}M/N$ for a sufficiently large absolute $C_0$. For $\beta_0\le\beta\le1/M$ the condition used below is that some integer $k\ge0$ satisfies

$$
2^k\beta\le\eta/100,\qquad p_{k+2}\le n^{1-10\beta 2^k}.
$$

### A5.20 Differencing according to the large prime factors

**Plain statement:** Under this condition A5.17's twisted sum estimate holds with $\delta=\beta/10^5$, on every scale $n^{1-\beta/10}\le X\le4n$.

**Proof idea:** Peel off at most $k$ very large factors before expanding the prime multipliers. Separate the remaining differences according to how much room is left on the resulting progressions. Charge early collisions before taking the final differences, so the shorter shifts pay for fewer square roots. The complete sums are small outside the two collision sets. If all odd factors are small, combine some into a final modulus and use the Chinese remainder theorem.

### A5.21 A lower bound for the weight of failed rows

**Plain statement:** Under the same condition the sum $I_n(\chi)$ of $(\log p)/p$ over odd primes of odd factorial valuation with $\chi(p)=-1$ is $\gg_{c,\eta} L(\beta N/M)^2$.

**Proof idea:** Apply A5.20 to the large variables in the rough sum and to the prime sum near the top. In the sieve tail use a growing exponential weight. The new small-prime cutoff is still large enough for A7.13. Interpolate between the signed sum and a nonnegative one as in A5.13. Its positive prime terms force the stated mass.

### A5.22 A profile of the largest primes on each side

**Plain statement:** For any fixed $0<c'<1/(2\log 2)$, put $d=\operatorname{sf}(a)$ or $d=\operatorname{sf}(b)>1$ in a split passing the rows. If $d\le n^{c'M}$, take $c>c'$ as above. Then for every $0\le k\le\lfloor\log_2(\eta/(100\beta_0))\rfloor$, its $(k+2)$-nd largest odd prime factor exceeds $n^{1-10\beta_0 2^k}$, for all sufficiently large $n$.

**Proof idea:** Take the primitive character associated with $-\operatorname{sf}(a)$ or with $\operatorname{sf}(b)$. Its conductor is at most $4d$, its odd factors are exactly those of $d$ and its failed-row weight is zero. Apply A5.21 with $\beta=\beta_0$ to exclude every permitted index of a small factor. Only a square on the upper side gives the principal character.

### A5.23 A quantitative size and support threshold

**Plain statement:** For either allowed $d$ in A5.22, with no upper size bound, $\log_n d\ge M/(4\log 2)-\log_2 M+\log_2 N-O(1)$. If $d\le n^{c'M}$ in A5.22, then for any fixed $0<\varepsilon<1/4$ at least $\lfloor(1/4-\varepsilon)\log_2 L\rfloor$ of its primes exceed $n^{1-L^{-\varepsilon/2}}$. The same conclusions hold for both distances of A5.15 and the ramified products of A6.92, including after dropping a possible factor of 2.

**Proof idea:** Fix $c'$ strictly between the two leading constants. Larger products satisfy the size bound directly. Otherwise sum the lower bounds from A5.22, whose geometric losses are bounded. For the support claim stop earlier, when the individual losses are $O(L^{-\varepsilon}M/N)$. Apply the same proof to the original signed characters supplied by A5.15 and A6.92 and only then discard factors of 2.
