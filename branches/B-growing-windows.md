# B3 · A single witness prime and growing runs

**Precise link.** An odd prime $p>n$ witnesses $n$ when the Legendre symbol $(\frac{n!+1}p)$ is $-1$. Such an $n$ is not Brown. A zero is never a witness. Put $W_j=j!(j!-(-1)^j)$, so B3 transfers the test at $n=p-1-j$ to $W_j$. We measure probabilities on primes uniformly in $[X,2X)$. [Proofs for moving windows](../docs/research/2026-12-11-wilson.md).

### B3.21 A prime average for a short list of squareclasses

**Plain statement:** For fixed $0<c<2$ take at most a fixed power of $\log X$ distinct positive squarefree integers $d\le X^c$. The mean over primes of $|\sum_d a_d(\frac d p)|^2$ is $O_c(\sum_d |a_d|^2)$ for arbitrary complex coefficients.

**Proof idea:** Majorize the square at primes by an upper sieve over integers. For distinct classes remove the shared odd factors by inclusion-exclusion and use reciprocity. Burgess gives a power saving for the remaining odd character since its modulus is at most $X^{2c}$. A discrepancy only at two gives a bounded periodic sum. The sieve level can be made small enough to preserve the saving while retaining the correct diagonal scale.

### B3.22 Distinct witnesses just beyond the index

**Plain statement:** For any integer $D=D(X)\to\infty$ with $\limsup D\log\log X/\log X\le2$, both the count of witness pairs $X\le n<2X$, $n<p\le n+D$, and the count of distinct witnessed $n$ are asymptotic to $DX/(2\log X)$.

**Proof idea:** A prime close to half the larger offset distinguishes the two squareclasses of widely separated $W_j$ in the same dyadic segment. This bounds repetitions sufficiently for B3.21 to give cancellation. Discard incidences where removing square factors lost a zero and account for the two endpoints. A two-prime upper sieve makes repeats of a witnessed index negligible. Approach the constant two by truncation.

### B3.23 Word occurrences near the lower run threshold

**Plain statement:** Put $J=\lfloor\log X/(\log\log X)^2\rfloor$. For each fixed nonnegative integer $b$ and any one specified word of signs of length $\lfloor\log_2 J\rfloor-b$, the probability that it is absent from the $J$ consecutive symbols $(\frac{W_j}p)$ starting at $j=1$ has limsup $O(2^{-b})$ with an absolute constant.

**Proof idea:** Keep starts whose increments contain large prime factors and disjoint parity coordinates, using the short-interval theorem of Matomäki and Radziwiłł. An equality of squareclasses between subsets in two words forces their transition primes to match. For most subsets two such matches determine the second start. A residue count handles the rest. Expand the word indicator, collect equal classes and use B3.21 with the collision bound.

### B3.24 Tight location of the longest run

**Plain statement:** In $p-1-J,\ldots,p-2$ let $L_p$ be the longest consecutive run witnessed by the same $p$, or zero if none. The limsup probability of $L_p<\lfloor\log_2 J\rfloor-b$ or $L_p\ge\lfloor\log_2 J\rfloor+b$ is $O(2^{-b})$ for each fixed integer $b\ge0$, with an absolute constant.

**Proof idea:** B3.23 gives the lower tail for the all-negative word. For the upper tail bound the probability at a given start by two to the negative rank of its squareclasses. Almost all starts lose at most one rank by spacing ratios of integers with specified squarefree parts. Even at exceptional starts a Taylor expansion of a square root forbids short even products of the even increments from being squares. Sum the resulting bounds on dyadic segments, using subruns near the start of the list.

### B3.25 Replay of Wilson and reflected quartic tests

**Plain statement:** For primes through 3000 and $0\le j<32$ with $p-1-j\ge4$, the longest run among 13,527 tested positions was 12. Among 3,972 reflected rows at $p\equiv1\bmod4$, $|s|\le9$, $|s|<(p-1)/2$ and $(p-1)/2+s\ge4$, there were 234 strict and 1,729 broad exclusions as defined in U3.11, with 17 simultaneous strict pairs at $4\le s\le9$.

**Replay.** Run `python3 -I scripts/modular/wilson_windows.py`. Euler powers on the shifted Wilson rows agree with direct factorials and enumerated squares. At the half-factorial the quadratic formula agrees with direct quartic images for both possible signs. The script checks $s=3,p=53$ and the pair $s=\pm4,p=313$, and rejects a one-sign false positive at $s=3,p=137$.
