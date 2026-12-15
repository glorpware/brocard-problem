# The exact price of pruning by an interval

For $n\ge4$ fix $T=n!/4$, $d=\pi(n)$, $L=\log n$, and weights $w_p=v_p(T)\log p$ for primes $p\le n$. For independent equiprobable signs let $Z=\sum_p w_p s_p$, so $Z=\log(u/v)$ for a uniform ordered coprime split $uv=T$. Write $f$ for the strictly positive continuous density of the limit of $Z/n$ from I4.4. We need no numerical estimate for $f(0)$.

## 1. Local counts including a finite deletion

There is an absolute $c>0$ such that if $h=h_n\to0$ and

$$
h\ge \exp(-c L^{3/2}/\sqrt{\log L}),
$$

then uniformly over $x\in\mathbb R$,

$$
\Pr(|Z/n-x|\le h)=2h(f(x)+o(1)).
 \tag{1}
$$

This remains true on omitting any fixed number of terms with $w_p=O(L)$, uniformly for a given constant and number of omissions. The exponent in (1) goes past each fixed power $L^b$, $b<3/2$, in the earlier heuristic target R4.3. It remains far from the Brown scale $1/(n\sqrt T)$.

**Proof.** Denote the characteristic function of the remaining sum divided by $n$ by $\phi_n(t)$. It is a product of cosines. It converges on bounded intervals uniformly to the characteristic function $\phi$ in I4.4 by the common-sign coupling and $L^2$ convergence. The omitted terms have size $O(L/n)$ each. Let

$$
U=\exp(3c L^{3/2}/\sqrt{\log L}).
$$

We will prove convergence in $L^1(\mathbb R)$ after truncating $\phi_n$ to $[-U,U]$. By symmetry take $t>0$.

For large $t\le c_0 n/L$, use primes between $10t\log t$ and $20t\log t$, with $c_0>0$ sufficiently small. These primes are at most $n$ and $n/(2p)\le v_p(T)\le n/(p-1)$. Their arguments $tw_p/n$ are between two positive absolute constants less than one. There are $\gg t$ such terms by the prime number theorem even after deletions, giving $|\phi_n(t)|\le\exp(-c_1t)$ with $c_1>0$. This also bounds the limiting transform for large $t$.

For the other ranges write $\tau=t/n$ and use the primes in $(n/2,n]$, of exponent one. If $c_0/L\le\tau\le1$, use the two bands $(.51n,.60n]$, $(.90n,n]$. The arguments from distinct bands differ by between $\tau\log(3/2)$ and $\tau\log 2$. At least one entire band stays a distance $\gg 1/L$ from $\pi\mathbb Z$. Hence $|\phi_n(t)|\le \exp(-c_2 n/L^3)$ for some $c_2>0$.

For $1\le\tau\le n^{.9}$, among **all integers** $m\in(n/2,n]$ the number with

$$
\left\Vert\tau\log m/\pi\right\Vert\le\delta,\qquad \delta=L^{-2}
 \tag{2}
$$

is $O(n\delta+\tau)=o(n/L)$, since each of $O(\tau)$ possible integer targets costs length $O(n\delta/\tau)$ plus one. Here $\Vert\cdot\Vert$ denotes distance to the nearest integer. The number of primes in that interval is $\gg n/L$. Thus the remaining primes give $|\phi_n(t)|\le\exp(-c_3 n/L^5)$ for some $c_3>0$.

Finally let $n^{.9}\le\tau\le U/n$. Use the following input with fixed constants, stated in [the uniform-cutoff note](2026-12-11-growing-digits.md). It is the Karatsuba derivative test in J. W. Sander, [*Prime power divisors of binomial coefficients*](https://doi.org/10.1515/crll.1992.430.1), J. reine angew. Math. 430 (1992), pp. 2–3 Lemma 1, with absolute saving constant as in Y.-F. S. Pétermann, [*On an estimate of Walfisz and Saltykov for an error term related to the Euler function*](https://www.numdam.org/item/JTNB_1998__10_1_203_0.pdf#page=8), J. Théor. Nombres Bordeaux 10 (1998), p. 209 Lemma C.

For every positive integer $k\le H=\lceil L^6\rceil$, take $g(x)=(k\tau/\pi)\log x$, $\nu=\log_n(k\tau/\pi)$ and $d'=\lceil 10\nu\rceil$. For $n/2\le x\le2n$,

$$
\log_n(|g^{(s)}(x)|/s!)=\nu-s+O((s+\log s)/L)=\nu-s+o(1)
$$

uniformly for $2\le s\le d'+1$, where $.89\le\nu\le 3c\sqrt{L/\log L}$ eventually. Take $1.45\nu\le s\le3\nu$ as in §2 of that note. These supply at least $.02d'$ integers between 2 and $d'$ and give the lower and upper derivative bounds with exponents $.72s,.24s$ respectively. Order $d'+1$ satisfies the upper bound with exponent $.80(d'+1)$. For interval parameter $n$ starting at $\lfloor n/2\rfloor+1$ the test gives

$$
\left|\sum_{n/2<m\le n}\exp(2\pi i g(m))\right|
 \ll n \exp(-\gamma L/(d')^2)\ll n L^{-5}
$$

by choosing $c$ small in terms of the absolute $\gamma>0$. To majorize the indicator in (2), average $\mathbf 1_{\lbrace\Vert x\Vert\le 2\delta\rbrace}$ over $[-\delta,\delta]$ periodically. The mean is $4\delta$. Nonzero Fourier coefficients are $O(\min(1/|k|,1/(\delta k^2)))$ by direct integration. Summation gives a bound $O(n\delta+nL^{-5}\log H+n/(\delta H))=o(n/L)$ for the number of such integers. This proves the same prime-product bound as in the previous range. Crucially this test never has to handle an exponential sum over primes.

The uniform tail bounds imply the claimed $L^1$ convergence since $U\exp(-c_3 n/L^5)\to0$. For fixed $\epsilon>0$ choose smooth compactly supported majorant and minorant of the indicator of $[-1,1]$ with integrals within $\epsilon$ of 2. For either such function $G$, Fourier inversion gives

$$
h^{-1}\mathbb E G((Z/n-x)/h)
 =\frac1{2\pi}\int_{\mathbb R}\widehat G(ht)\phi_n(t)e^{-itx}\thinspace dt
$$

using $\widehat G(t)=\int G(y)e^{-ity}\thinspace dy$. Here and in (1), $Z$ denotes the residual sum when there are omissions. The portion $|t|>U$ costs $O_G(1/(h^2U))=o(1)$ by two integrations by parts. The rest differs uniformly by $o(1)$ from $f(x)\int G$ by $L^1$ convergence and dominated convergence. Let $\epsilon\downarrow0$, using boundedness of $f$. This also proves the same result with strict endpoints.

## 2. The decision tree

An interval certificate for the complete solution list is a binary tree. At each internal node choose any as yet unassigned prime, possibly depending on earlier answers, and branch on its sign. Put

$$
a=2\operatorname{arsinh}(1/(2\sqrt T)).
$$

At a leaf either all signs are known, or the partial sum $S$ and total free weight $W$ satisfy $|S|>W+a$. This last rule is precisely the exclusion from the continuous interval $[S-W,S+W]$. Since $|u-v|=2\sqrt T\sinh(|Z|/2)$ and $u=v$ is impossible for a coprime split of $T>1$, full assignments with $|Z|\le a$ have $|u-v|=1$ and thus correspond to a solution. Let $B_n$ be the minimum leaf count in this model. Then

$$
B_n\sim 4 f(0)\thinspace2^{\pi(n)}\frac{\log n}n .
 \tag{3}
$$

A fixed order, largest weights first, attains the asymptotic minimum. The result applies in particular to negative instances. A decision procedure that can use other certificates, merge states, exploit symmetry, or stop at the first positive witness is outside this model.

**Lower bound.** Each weight is at least $\log(n/2)$ for large $n$. Indeed for odd $p$ and $j=\lfloor n/p\rfloor$, $p^j\ge p\thinspace2^{j-1}\ge p(j+1)/2>n/2$, and the dyadic block grows exponentially. In a pruned leaf, take $S>W+a$ by reversal. All completions have $Z>a$, and any completion that does not take every remaining sign negative has $Z>a+2\log(n/2)$. There is thus at most one assignment per leaf with $|Z|\le2\log(n/2)$. Counting them by (1) proves the lower bound in (3).

**Upper bound.** Choose the fixed order and prune at the first eligible node. For any fixed integer $k\ge1$, the final $k$ weights sum to $W_k\sim k L$ by the lower bound and the supply of primes in $(n/2,n]$. Among prefixes with $k$ free signs, a prefix is an internal node exactly when $|S|\le W_k+a$. Its ancestors then pass automatically because their intervals contain its interval. The proportion of all $2^{d-k}$ prefixes that pass is $(2f(0)+o(1))k L/n$ by (1) with $k$ omissions.

For $k$ at most the number of primes in $(n/2,n]$ one has $W_k\le kL$. Every completion of a passing prefix has $|Z|\le 2kL+a$. Covering by $O(k)$ intervals of radius $L$ and applying the uniform bound in (1) gives a proportion $O(kL/n)$. For larger $k$ this bound follows from the prime number theorem and the trivial bound one. Since $\sum_{k\ge1} k2^{-k}=2$, summing internal nodes and adding one for a full binary tree proves (3).

The negative conclusion is specific. A single Brown hit is exponentially scarce among assignments, but even the optimal adaptive choice of the next prime cannot make interval-only exhaustive proof cheap. Computing $n!$ and its integer square root directly is polynomial in $n$.

## 3. Finite optimality

In fact descending order is exactly optimal for any finite list of positive weights and tolerance $a\ge0$, with an arbitrary initial shift of the interval. Always stop at the first prunable node. At an internal node the sum $S$ includes the initial shift, and $W$ denotes remaining weight. Assigning a weight $w$ leaves the positive child live exactly if $S\le W+a-2w$, and the negative child live exactly if $S\ge -W-a+2w$. Here live means its interval still intersects the target, even if no coordinates remain. Each indicator is nonincreasing in $w$. Thus swapping adjacent queries in a fixed order to put the larger first weakly reduces the number of internal nodes at the intervening depth. At all subsequent depths the count is unchanged because interval containment makes the live status after both queries independent of their order, and any such live assignment reaches that depth. Induct on the number of free weights to cover adaptive trees. For an arbitrary first query, by induction each live subtree may be replaced at no extra cost by descending order of the remaining list. This gives a fixed order and adjacent swaps put the first query in its sorted position. Empty lists and already pruned nodes need no queries. This proves the claim, which also minimizes leaf counts since the trees are full.
