# B3 · First obstructions at actual consecutive primes

Write $P_j(n)$ for the $j$-th prime strictly greater than $n$. An obstruction is a modulus at which $A_n=n!+1$ has no square root. A sign means the Legendre symbol of $A_n$ at an indicated prime. For $n\ge4$, all prime powers based at primes through $n$ pass. A positive sign at an odd exterior prime implies passage at all its powers by simple-root lifting. Thus if the first negative sign is in column $j$ and all earlier signs are positive, the least obstructing positive modulus is $P_j(n)$ by CRT.

## Many exterior primes

### B3.26 Dense clusters in one chosen progression

**Plain statement:** There are absolute constants $C,X_0$ such that for $X\ge X_0$, $L=\log X$, one factor $B\le X$ equal to one or a prime tending to infinity suffices for the following assertion. Take any $1\le M\le\exp(L^{1/3})$ coprime to $B$, a residue $b\bmod M$ and admissible distinct integer offsets $1\le h_i\le 2L^{1/4}$, $1\le i\le k$, $C\le k\le L^{1/100}$, with every $b+h_i$ coprime to $M$. There are $\gg (X/M)e^{-Ck^5}L^{-k}$ integers $N\equiv b\bmod M$ in $[X,2X-2L^{1/4})$ with at least $(\log k)/(2C)$ of $N+h_i$ prime.

**Proof idea:** Obtain an averaged discrepancy for primes at slope one with one exceptional factor omitted, using Ford, Green, Konyagin, Maynard and Tao. For slope $M$, count in classes modulo $Mq$ and keep track of the changed reference mean and endpoints. This verifies Maynard's hypotheses with exponent $1/4$ and density parameter $1/2$. Apply the cluster theorem and trim the endpoints. See [§1](../docs/research/2026-12-11-first-prime-matrices.md).

### B3.27 Every short matrix of signs at the first primes

**Plain statement:** For fixed integers $H,m\ge1$ and any $a\bmod m$, there are at least $X\exp(-(\log X)^{1/3})$ disjoint intervals of length at most $(\log X)^{1/4}$ in $[X,2X)$ for all large $X$, each realizing all sign matrices of size $H$ by $K\gg_H\log\log X$. For each matrix the rows are consecutive indices starting in the given class, and the columns are the same first $K$ exterior primes for every row and every matrix, all within the interval. In particular any one of these primes can be prescribed separately as the least obstruction for each row.

**Proof idea:** Use dependent random choice to find prime candidates sharing many starts at which each increment admits a prime factor of multiplicity one. Separate those factors from other increments and the anchors setting the overall column signs. A union bound allows every selected subset of columns and every unknown exceptional character. Impose the resulting residues and forbid all unwanted prime locations by CRT. B3.26 produces enough actual columns. See [§§2–4](../docs/research/2026-12-11-first-prime-matrices.md).

### B3.28 A long run with the same least obstructing modulus

**Plain statement:** Put $V=\sqrt{\log\log X\thinspace\log\log\log X}$. For all sufficiently large $X$, at least $X\exp(-(\log X)^{1/3})$ disjoint intervals in $[X,2X)$ each contain $\exp((1/16+o(1))V)$ consecutive indices with the identical least obstruction, their $K$-th exterior prime with $K\gg V$ and distance below $(\log X)^{1/4}$. With $K\gg V/\log V$ one may instead prescribe individually which of the first $K$ primes first obstructs each row.

**Proof idea:** Find long intervals of increments without smooth numbers or repeated large prime factors. Prune candidate columns to make these prime factors usable across the whole family. Assign the needed character signs by reciprocity and CRT, with separate primes for column anchors. For a common obstruction only two column types need to be arranged. A probabilistic choice of assignments before applying B3.26 accommodates both the actual prime subset and the remaining exceptional signs. See [the growing construction](../docs/research/2026-12-11-long-runs.md).

### B3.29 Prime indices all testing one another with the same sign

**Plain statement:** For either prescribed sign and every reduced residue class modulo a fixed positive integer, there are $X^{1-o(1)}$ disjoint clusters of $\gg\log\log X$ consecutive primes in $[X,2X)$ of diameter at most $(\log X)^{1/4}$, all in the class, with $(\frac{p!+1}{q})$ equal to that sign for every pair $p<q$ in a cluster. One can require all these prime indices to be nonsolutions, and for fixed cluster size one can bound the diameter independently of $X$.

**Proof idea:** The exceptional prime in B3.26 must have even valuation or no contribution at the selected differences. Construct a large set of candidates with this property, and isolate a separate sign-controlling prime at each pair difference. Restrict to an admissible tuple and arrange every pair simultaneously. Fill the gaps with composites and use B3.26 to obtain the clusters. C5.17 permits discarding clusters containing any solution. See [proof and examples](../docs/research/2026-12-11-prime-indices.md).

## Explicit diameters and recurrent gaps

### B3.30 Two primes among fifty offsets in a fixed progression

**Plain statement:** For a fixed admissible tuple of 50 distinct positive offsets $h_i$, fixed positive integer $Q$ and residue $\beta\bmod Q$ with every $\beta+h_i$ coprime to $Q$, there are $X^{1-o(1)}$ integers $N\in[X,2X)$ congruent to $\beta$ for which at least two of $N+h_i$ are prime.

**Proof idea:** Extend Polymath's modulus by the constant factor $Q/\operatorname{rad}Q$. The integer counts and the prime averages scale by its reciprocal. Control the prime errors by Bombieri–Vinogradov with divisor weights. Approximate the variational function by smooth tensors supported on boxes strictly separated by the support hyperplanes. The discarded prime square is nonnegative, the remaining pairs have strict support, and the cross main integrals vanish. See [§3](../docs/research/2026-12-11-explicit-next-prime.md) and [the general modulus](../docs/research/2026-12-11-fixed-gaps.md).

A simultaneous certificate for sign $e$ consists of 50 increasing admissible offsets of diameter $D$ and a common shift putting all candidates in positive unit classes modulo $8D!\prod_{d<D,\ d>0\ {\rm odd}}(d!+1)$. For every candidate pair $x<y$ require the Jacobi symbol $(\frac{W_{y-x-1}}y)=e$, $W_d=d!(d!+1)$ for odd $d$. For $e=-1,+1$ respectively write $U_e=356,350$.

### B3.31 Certificates and small-gap obstruction by two integer methods

**Plain statement:** For each $e$, the supplied 50 offsets pass all 1225 tests at diameter $U_e+2$. In diameter $U_e$ there is no compatible 50-element subset of units modulo 840 in any translated interval, even testing only gaps 2, 4, 6, 8 and requiring omission of a residue at 11, 13, 17 and 19.

**Replay.** Run `python3 -I scripts/modular/check_clusters.py` and `python3 -I scripts/modular/crosscheck_clusters.py` on [the certificates](../scripts/modular/cluster_data.py). The full moduli have 205,890 and 198,337 bits respectively. The branch counts from 192 possible starts are $55,4,0$ and $28,14,6,6,0$. See [§§1–2 and 4](../docs/research/2026-12-11-explicit-next-prime.md) for both methods.

### B3.32 Optimal diameter in the simultaneous construction

**Plain statement:** The minimum diameters for such simultaneous certificates are 358 for the negative sign and 352 for the positive sign, subject to the finite checks B3.31.

**Proof idea:** A smaller diameter is even by admissibility. For the four gaps through eight the squarefree parts are $2,42,30,35$, whose symbols on units depend only on the upper candidate modulo 840. A smaller certificate would survive the exclusions in B3.31. The upper bounds are the verified certificates. See [§§1–2](../docs/research/2026-12-11-explicit-next-prime.md).

### B3.33 Nonsolutions at prime indices with an explicit next-prime test

**Plain statement:** Subject to the finite certificates in B3.31, for $X\to\infty$ there are $X^{1-o(1)}$ prime nonsolutions $p\in[X,2X)$ for which the very next prime $q$ witnesses $p$ and $q-p\le358$. There are also $X^{1-o(1)}$ prime nonsolutions there with $q-p\le352$ passing every prime power based at any prime through $q$.

**Proof idea:** Use the certificates in B3.31. Add congruences forcing every intervening location outside the tuple to be composite and apply B3.30. The first two hits are consecutive primes and Wilson translates the Jacobi test. Discard possible solutions by C5.17 and allow up to 50 representations per first hit. See [§3](../docs/research/2026-12-11-explicit-next-prime.md).

### B3.34 Many fixed gaps recur with both signs

**Plain statement:** Fix a reduced class $a\bmod m$. Call an even gap good if for each sign there are infinitely many consecutive primes $p<q$ in that class at that gap, with $p$ a nonsolution and $(\frac{p!+1}{q})$ having that sign. For $P$ the product of primes through 47 not dividing $m$, the lower limit as $D\to\infty$ of the number of good gaps through $mD$ divided by $D$ is at least $\varphi(P)/(98P)$.

**Proof idea:** Select 50 random offsets $mt$ with $1\le t\le D$ and $(t,P)=1$. Almost surely in the limit the differences are well separated and each gives a new prime variable in the Wilson classes. If no pair had a good gap, one could prescribe at each pair a sign occurring only finitely often. This contradicts B3.30 with the intervening locations covered, after removing Brown indices by C5.17. A graph bound turns the absence of independent sets of size 50 in typical fixed samples into the [density estimate](../docs/research/2026-12-11-fixed-gaps.md).
