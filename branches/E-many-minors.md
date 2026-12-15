# Choosing many residue matrices and small remaining factors

The two estimates here are independent. All logarithms are natural.
Write $\omega(n)$ for the number of distinct prime divisors of a
positive integer, and $[q/p]=(1-(q/p))/2$ for the binary Legendre
symbol on different odd primes.

### E3.131 Many choices of the row primes

**Plain statement:** Let $k$ be a positive integer tending to
infinity and $Y=\lceil k^2(\log k)^6\rceil$. There are at least
$\exp((1-o(1))k\log k)$ distinct sets $P$ of $k$ primes
$1\bmod8$ in $(Y/2,Y]$ for which one can choose $k$ primes
$1\bmod8$ in $(Y/3,Y/2]$ as columns so that the binary
matrix $([q/p])$ is invertible.

**Proof idea:** The rows in any space of dimension less than $k$
must omit at least half the available rows. Otherwise a large prime
rectangle would have too little rank. Choose independent rows one
at a time and remove the multiplicity from their ordering.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.many_row_sets`](../lean/drafts/ManyRowSets.lean) — Growth from a lower bound on the number of one-element extensions of each indexed row set.

**Proof.** Write $I,J$ for the indicated sets of all row and column
primes. By [B8.78](B-valuation-support.md) at modulus eight with
a single valuation class and subtraction at fixed multiples,
both sizes are $\gg Y/\log Y$. For any $I'\subset I$ with at
least $|I|/2$ elements, [E3.117](E-rank-endpoint.md) at $x=y=1$
bounds the rank against $J$ below by a fixed positive multiple of

$$
\sqrt Y\thinspace(\log\log Y)^2/(\log Y)^3 .
$$

Its ratio to $k$ tends to infinity. The estimate is uniform in
$I'$, so for large $k$ the span of any fewer than $k$ rows
contains fewer than half the row **indices**, including any
repeated vectors. Successive choices outside the current span
give at least $(|I|/2)^k$ ordered independent lists, hence at
least $(|I|/(2k))^k$ distinct sets after forgetting the order.
This gives the stated count, since $\log Y=(2+o(1))\log k$.
Each independent set has a nonsingular column minor of order $k$.

### E3.132 A progression with few prime factors left over

**Plain statement:** Fix $\eta>0$ and let $X$ tend to infinity.
In any interval of $N\ge X^\eta$ consecutive terms of a progression
$u+jM$ of positive integers at most $X$, with $M\ge1$ and
$\gcd(u,M)=1$, at least half the terms have
$\omega(u+jM)\le6\sqrt{\log X}$, uniformly in the progression
for sufficiently large $X$.

**Proof idea:** A small prime divides either no term or a single
residue class of the indices. The harmonic sum bounds the mean
number of such primes. Each large prime already uses a substantial
fraction of the allowed logarithmic size.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.half_few_factors`](../lean/drafts/FewFactors.lean) — At least half the terms have weight at most twice the given upper bound for the mean.

**Proof.** Put $L=\log X$ and $Z=\exp(\sqrt L)$. For each
prime $p\le Z$ the proportion of divisible terms is at most
$1/p+1/N$, also when $p\mid M$. The mean number of such prime
divisors is at most

$$
\sum_{2\le m\le Z}1/m+Z/N\le\sqrt L+o(1).
$$

No term has more than $\sqrt L$ distinct prime factors above
$Z$. The overall mean is less than $3\sqrt L$ eventually, giving
the result by summation.
