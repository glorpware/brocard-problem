# Prime counts on each side

**Precise statements and proofs.** [Support bounds](../docs/research/2026-12-12-support-budget.md).
For a Brown index $n\ge4$ let $a=(m-1)/2$, $b=a+1$ and
$F=n!=4ab$. Where $b=t^2$, let $R_s$ contain exactly the
odd primes $p\mid t+s$ with $e_p=v_p(F)$ odd, for $s=\pm1$.
Use $L=\log n$, mass $w_p=e_p\log p/n$ and
$C_k(S)=\prod_{i=1}^k q_i^{2/(q_i-1)}$ for the first $k$ primes
outside a finite forbidden set $S$. To interpret computed rows at
a hypothetical further solution use P4 for $10^5$ and the published
P2.1 for $10^9$. The estimates below have no effective asymptotic onset.

### B8.55 A support bound for either normalized neighbor and both outer factors

**Plain statement:** If $k=\omega(d)$ and $S$ is a set of excluded primes, then $n<\mathrm e\thinspace C_k(S)^r$. Take $r=1$ for $d=a,b$, or $r=2$ for $n\ge100$ and $d=t\pm1$ or its half when exactly divisible by two.

**Proof idea:** The digit sum in Legendre's formula saves one in $v_p(d)\le(n-1)/(p-1)$. Choose the smallest allowed primes since $\log p/(p-1)$ decreases. Integrate the concave logarithm on centered unit intervals to get $F>n\sqrt{2n/\mathrm e}(n/\mathrm e)^{n-1}$. On the respective ranges $F\le6d^2$ or $F\le768d^4$, and the prefactor exceeds these constants.

### B8.56 Strict threshold crossings at four cutoffs

**Plain statement:** The first $k$ with $\mathrm e\thinspace C_k(S)^r>10^9$ for $S=\varnothing,\lbrace2\rbrace,\lbrace3\rbrace,\lbrace2,3\rbrace$ respectively are $3630,6772,5948,11133$ at $r=1$ and $50,89,78,141$ at $r=2$. All 32 cells in the four-cutoff table are strict on both sides.

**Computation:** One method uses a prime sieve and a positive series in a reduced natural logarithm argument. The second uses trial division and repeated squaring with outward rounding for binary logarithms. Both compare consecutive prefix products and check the boundary primes. The largest boundary pair is $117989,117991$.

### B8.57 The two even valuation classes and the two outer sides

**Plain statement:** For sufficiently large solutions with $b=t^2$, at least $n\exp(-C L^{3/4})$ odd primes divide $t$ in each of $e_p\equiv0,2\bmod4$, for an absolute $C$. Each outer factor has at least $\sqrt n\exp(-C L^{3/4})$ odd primes with odd $e_p$.

**Proof idea:** The central primes consume all but $O(L^{3/4})$ of the even-valuation mass. The two outer factors must therefore each contribute odd-valuation mass $L/4+O(L^{3/4})$. Apply the uniform valuation estimates up to a slightly smaller power of $n$ on each list. Each larger prime supplies at most $L/(p-1)$, yielding the counts.

### B8.58 The constant in the large odd-valuation tail

**Plain statement:** Uniformly for $n^{1/3}\le y\le n/(\lfloor L^D\rfloor+1)$ with sufficiently large fixed $D$, the mass above $y$ in odd exponents is $\tfrac12(\log(n/y)+\gamma-\log2)+o(1)$. Here $\gamma$ is Euler's constant.

**Proof idea:** Split at the upper endpoint of this range. On the lower portion use the uniform cancellation in A7.8 and partial summation, absorbing the digit correction. On the upper portion keep the constant from the sum of the odd Legendre bands. The prime number theorem error is uniform after summation over the polylogarithmic number of bands. Each even residue modulo four separately has mass $\tfrac14\log(n/y)+O(1)$ for $n^{1/3}\le y\le n$.

### B8.59 Ramified primes above the square root on both sides

**Plain statement:** Set $c=\mathrm e^{\gamma+1/2}/2>1$. For each sign $s$, any fixed $0\le\lambda<c$ and large solutions with $b=t^2$, at least $(c-\lambda-o(1))\sqrt n/L$ members of $R_s$ exceed $\lambda\sqrt n$.

**Proof idea:** Subtract from B8.58 the largest available opposite mass. Integrate the resulting lower bound from $\max(n^{1/3},\lambda\sqrt n)$ to $c\sqrt n$, including the endpoint term of §5. Each prime pays at most the logarithm of the upper endpoint. A fixed finite set $T$ of odd primes dividing the opposite factor replaces $c$ by $c\prod_{p\in T}p^{2/(p-1)}$. Include two only for the heavy opposite valuation when $t$ is odd.

### B8.60 How the omitted product affects both support sizes

**Plain statement:** Put $B_s=(t+s)/\prod_{p\in R_s}p^{e_p}$. At sufficiently large upper-square solutions $|R_s|\ge(c-o(1))B_{-s}^{2/n}\sqrt n/L$ and $\omega(t)\gg n/(L(B_+B_-)^{2/n})$.

**Proof idea:** The combined logarithmic mass of the remainders is $O(L^{3/4})$ after dividing by $n$. Thus the variable upper limit $c\sqrt n B_{-s}^{2/n}$ stays in the uniform range of B8.58. Repeat the integral argument. For the central count use the smaller of the missed masses in the two even residue classes. Each unused odd half-block of a capacity contributes its square to the corresponding $B_s$.
