# A5 and A7 · Limits of the prime estimates and an integer comparison

**Precise link.** The proof of [A5.27](A-prime-profile.md) combines the parity of the Legendre floors at primes and cancellation for a quadratic character by removing conductor factors. The next results address the two steps separately. Write $L=\log n$ and $M=\log L$.

### A5.35 A sharp cost threshold for one dilation

**Plain statement:** Use the nonnegative dilation weights, shifts and costs in [(1)–(4) of the proof](../docs/research/2026-12-11-cube-sharp.md). With $D=2^k\to\infty$ terminal positions, dilators in $(B,2B]$, range $Y$, $\log B\ge(\log Y)^{2/3}$ and $D\le\log Y$, the largest normalized cost is at least $10^{-3}$ whenever $D\log B\ge(1+5\eta)\log Y$ for fixed $0<\eta<1/20$. Below $D\log(2B)\le\log Y$, with sufficiently long shifts, these costs can all tend to zero.

**Proof idea:** Small diagonal and discard costs prevent the mass from being concentrated on very heavy points. Most labels must contain large prime powers. If the combined least common multiple stays small, many terminal positions share those powers. Fourier averaging forces almost all shift coordinates to satisfy large divisibility conditions. Counting them against the capped weight proves the obstruction. For the converse use the second moment of the number of dilators dividing a given integer.

### A5.36 Why this dilation alone cannot raise the leading coefficient

**Plain statement:** For a hypothetical conductor with $k+1$ primes all in $(n/2,n]$, $k\sim cM$, $1/(4\log 2)<c<1/(2\log 2)$, the A5.20 strategy of retaining one factor and paying the unsigned costs of A5.35 cannot certify relative $o(1)$ cancellation on intervals of length $X=n^{1-\gamma}$ with $\gamma\asymp L^{-1/4}$.

**Proof idea:** After expanding the dilators each progression has length at most $2X+O(1)$, too short to shift by another such prime. Thus this strategy needs the other $k$ factors removed before expansion. Fitting even one of these shifts requires $B\gg n^\gamma$, so $D\log B$ exceeds the threshold with $Y$ about $2BX$. The proven range of A5.20 stays below this obstruction. The estimate neither constructs such a Brown conductor nor addresses methods preserving cancellation between final progressions.

### A7.21 Cancellation over integer arguments by entropy

**Plain statement:** For $C(LM)^{2/3}\le l=\log P\le L/M$, $P$ integral and $J=\lfloor L/l\rfloor$, choose any subset of the first $J$ floors $\lfloor n/m^j\rfloor$ that includes at least one with $j<J$. The sign given by the parity of their sum, multiplied by $\exp(2\pi i\theta m)$ for any real $\theta$, has sum $O(P\exp(-c\sqrt l/J))$ over integers in any subinterval of $(P,2P]$, for absolute $c,C>0$.

**Proof idea:** [The entropy proof](../docs/research/2026-12-11-trajectory.md) starts at the first included digit. Its derivatives determine the later phases modulo suitable periods. A large bias would give a probability distribution with little entropy loss compared to uniform sampling. On expanding intervals almost orthogonal phase differences force a short list of derivative values at each sample. Reusing the earlier samples controls the total information in those lists. This contradicts the spread of a high Taylor coefficient.

### A7.22 Progressions, squarefree arguments and the prime obstruction

**Plain statement:** The absolute estimate of A7.21 survives restriction to any one progression, or to squarefree integers after reducing $c$. Counts of prescribed patterns on early digits also have the same absolute error, even with both counts restricted to one last parity.

**Proof idea:** Expand the progression indicator by additive characters. For squarefree integers truncate the Möbius expansion over square divisors and bound the rest by their total number of multiples. The parity indicator expansion has total absolute coefficient one. Restricting to primes is unresolved in this argument because derivatives in $x$ of $n/(vx)$ acquire factors $v^s$ which can erase later digits on reducing modulo two. Hence this cutoff for integers does not improve A7.13 for primes.
