# I4 · Restricting the search among coprime splits

**Precise link.** Write $T=n!/4$, $d=\pi(n)$, $L=\log n$ for $n\ge4$. For each prime $p\le n$ put $w_p=v_p(T)\log p$. An ordered coprime split $uv=T$ gives $Z=\log(u/v)=\sum s_p w_p$ by assigning signs $s_p=+1$ to primes of $u$ and $-1$ to primes of $v$. Let $f$ be the positive density in I4.4. The Brown endpoint is $a=2\operatorname{arsinh}(1/(2\sqrt T))$. [Limits and trees](../docs/research/2026-12-11-interval-search.md) · [Spacing, energy and polynomials](../docs/research/2026-12-11-balanced-tests.md)

### I4.10 A uniform local law down to a subexponential radius

**Plain statement:** For some absolute $c>0$, any $h\to0$ with $h\ge\exp(-c L^{3/2}/\sqrt{\log L})$ and independent fair signs, $\Pr(|Z/n-x|\le h)=2h(f(x)+o(1))$ uniformly in real $x$. This remains true with strict endpoints and after omitting a fixed number of terms of weight $O(L)$.

**Proof idea:** On bounded frequencies use the coupling in I4.4. At moderate frequencies there are many cosine factors away from absolute value one. For the highest frequencies apply the Karatsuba derivative test on integers to bound the number near resonance, leaving enough primes even after deletions. The truncated characteristic functions therefore converge in integral norm. Smooth upper and lower approximations give the uniform local law.

At an internal node query any unassigned sign. A leaf must either have no free signs or have assigned sum $S$ and total free weight $W$ with $|S|>W+a$. This is an exhaustive enumeration model. It allows neither a separate arithmetic certificate nor early termination on one positive hit.

### I4.11 Largest weight first is exactly optimal

**Plain statement:** With any finite positive weights, initial shift and nonnegative tolerance in this interval model, querying in decreasing order of weight and pruning as soon as possible minimizes the number of leaves among adaptive trees.

**Proof idea:** At a live node, increasing the queried weight can only shrink the interval available to either child of a given sign. Swapping a larger weight forward one step can only reduce the intervening number of internal nodes. The later counts are unchanged by containment of the intervals. Induct on the remaining number of coordinates to sort both adaptive subtrees before these swaps. Leaf count is one plus the internal count.

### I4.12 Exact asymptotic price of an interval certificate

**Plain statement:** The minimum number of leaves for the Brown endpoint is asymptotic to $4 f(0)2^{\pi(n)}\log n/n$, including along nonsolutions.

**Proof idea:** Every remaining weight is at least $\log(n/2)$ eventually, so at most one assignment per leaf has $|Z|\le 2\log(n/2)$. I4.10 counts these assignments. For the largest-first upper bound, the final $k$ weights sum to $(1+o(1))kL$ for fixed $k$. Apply the local law with $k$ deletions to count the surviving prefixes. A uniform covering bound justifies summation using $\sum k2^{-k}=2$.

### I4.13 Exact spacing and failure of a concentration hypothesis

**Plain statement:** Distinct signed sums differ by at least $2a$, with equality precisely for complementary splits at a solution. In any interval of length $2T^{-\alpha}$ the maximum count for fixed $\alpha>0$ is bounded if $\alpha>1/4$, is $O(\log n)$ at $1/4$ and has logarithm $O_\alpha(n^{1-4\alpha}/\log n)$ below $1/4$. Thus even at the best center the probability is $2^{-d+o(d)}$, below the inverse-polynomial hypothesis of Nguyen and Vu.

**Proof idea:** Compute the difference using the two products of flipped blocks. An integer gap of at least one gives the spacing and forces large weighted Hamming distance in a short interval. Sum these distances over all pairs. Fix the signs through a suitable cutoff so the total weight still free gives a strict saving in this comparison. At the critical exponent fixing two's sign suffices.

### I4.14 A spectral obstruction to local thermal sampling

**Plain statement:** For the Metropolis chain proposing one uniformly chosen sign flip at inverse temperature $\beta>0$ and energy $Z^2$, the spectral gap is at most $2\exp[-4\beta\log(n/2)(\log(n/2)-\log2)]$ for all sufficiently large $n$. With at least three coordinates no changes of sign convention can make all two-coordinate interactions ferromagnetic.

**Proof idea:** Detailed balance gives a negative interaction on each pair, and making every pair have opposite orientation is impossible. Reserve pairs of primes near $n$ whose weights have comparable differences. Greedy balancing before and after releasing the reserve gives $|Z|\le\log2$. A minimum-energy state therefore has exponentially small exit probability, and its stationary mass is at most half by sign symmetry. Apply the Rayleigh quotient to the centered indicator of that state.

### I4.15 A partition sum that distinguishes solutions

**Plain statement:** With $\beta=T/n$, the sum of $\exp(-\beta Z^2)$ over all assignments is at least $2\exp(-1/n)$ at a solution and $o(1)$ otherwise as $n$ grows.

**Proof idea:** Both complementary assignments at a solution have $|Z|=a\le1/\sqrt T$. Otherwise the integer gap exceeds $n$ because it is coprime to every prime through $n$. This gives $|Z|\ge n/(2\sqrt T)$ eventually. Summing over $2^{\pi(n)}$ states still gives a vanishing bound.

### I4.16 What the polynomial analogue loses under specialization

**Plain statement:** Over characteristic zero put $P(t)=\prod_{p\le n}(t+p)^{v_p(T)}$. Then $1+4P(t)$ cannot be a polynomial square for $n\ge8$, but at a hypothetical Brown index $n\ge63$ its square root at zero does not divide $P'(0)$.

**Proof idea:** A polynomial square root would divide $P'$ while being coprime to $P$. The number of distinct factors bounds the degree still available in $P'$, and the exponent at two alone violates that bound. The short-derivative test A12.2 with weights one rules out the specialized divisibility. At five the value is square although the polynomial has odd degree.
