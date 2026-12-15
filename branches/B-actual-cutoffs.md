# How often the doubled tests decide

**Precise link.** Use the [block notation and ordinary sample of A7.15–20](A-factorial-signs.md). The [fixed-cutoff proof](../docs/research/2026-12-11-parity.md), [growing-cutoff proof](../docs/research/2026-12-11-growing.md) and [ray application](../docs/research/2026-12-11-ramified-cutoff.md) describe all factorial indices. None asserts a frequency conditional on a solution.

### B8.34 The exact two local branches

**Plain statement:** For $p\mid N$ the equation $T^2(T^2-1)=N$ has a $p$-adic solution divisible by $p$ exactly when $e_p$ is even and $-U_p$ is square modulo $p$ for odd $p$, or $e_2$ is even and $U_2\equiv2^{e_2}-1\bmod8$ at two. For $n\ge8$ the unit branch at each such prime is always possible.

**Proof idea:** In the divisible branch lift the unit $s=(T/p^{e_p/2})^2$ in $p^{e_p}s^2-s=U_p$ by its unit derivative. The square condition for $s$ is precisely the displayed one, retaining the $2^{e_2}$ term at $n=7$. For the unit branch lift $T^2$ from one. The local choices can all be met to arbitrary finite precision by the Chinese remainder theorem. This imposes neither a global size restriction nor a common factorization into whole blocks.

**Lean:** [`Brocard.Upper.normalized_branches`](../lean/Brocard/Modular/NormalizedBranches.lean) The central test works for any positive normalized input. The unit result for factorials assumes n ≥ 8.

### B8.35 A finite recovery cutoff in the limiting distribution

**Plain statement:** Put $G_n(y)=\prod_{p\le y,\thinspace p\mid A}p^{e_p}$ and let $Y_n$ be the first integer $y\ge1$ with $E<AG_n(y)^2+G_n(y)$, or infinity if none. Then $\Pr(Y_n>y)$ tends to $\Pr(c+\sum_p\lambda_p\sigma_p\ge\sum_{p\le y}\lambda_p(1-\sigma_p))$ for each fixed $y$, strictly between zero and one and tending to zero as $y$ grows.

**Proof idea:** Divide the inequality by $A$, take logarithms and divide by $n$. The extra correction is at most $(\log2)/n$, so A7.18 applies with no boundary atom. The limiting threshold has bounded variance and divergent mean. Under the strict inequality B8.28 recovers the omitted square for a doubled solution. Failure of the inequality does not reject the solution, as $n=7,y=1$ shows.

### B8.36 Exact survival frequency after fixed eligibility checks

**Plain statement:** Let $B_{n,y}$ contain all even-exponent blocks, requiring also the divisible branch of B8.34 at primes through $y$. Every doubled solution needs $Z_{n,y}=\log(B_{n,y}^2/N)/n>0$, and for fixed $y$ the limiting probability is that $c+\sum_p\lambda_p\xi_{p,y}>0$, for independent signs with positive probability $1/8$ at tested two, $1/4$ at tested odd primes and $1/2$ elsewhere.

**Proof idea:** The prime blocks in $t^2$ for a doubled solution must all be available, giving the strict size test. At a fixed prime the independent valuation and unit limits in A7.17 give the displayed chances. Apply the joint limit A7.18, leaving the atomless unused sign series. Its full support makes each limiting survival probability strictly between zero and one.

### B8.37 The two decay rates as the tests grow

**Plain statement:** As $y\to\infty$, the negative logarithm of $\Pr(Y_n>y)$ is asymptotic to $4A_\ast\sqrt y/\log y$ if $\sqrt y=o(Y_0)$, and that of $\Pr(Z_{n,y}>0)$ to $(9/2)A_\ast y^{1/3}/\log y$ if $y^{1/3}=o(Y_0)$. Each constant uses its own law in [equation (9)](../docs/research/2026-12-11-parity.md), and the rates hold also for the limiting probabilities in B8.35–36.

**Proof idea:** For the recovery event the sign becomes $2\sigma_p-1$ on the tested segment. Its mean is $-1$, while the eligibility sign has mean $-1/2$ at odd primes. For a common mean $-b$ tilt the independent law at scale $T/\log T$ with $T$ proportional to $y^{b/(1+b)}$. Computing the derivative and value of the log moment generating function determines both constants. A7.15–19 transfer the result at fixed tolerance, then the tolerance tends to zero. The equivalence is for logarithms of probabilities.

### B8.38 A second cutoff given the ramified relation

**Plain statement:** Let $T_n$ be the first integer $y\ge2$ for which the product of all blocks at $p\le y$ or of odd valuation exceeds $\sqrt N$. For fixed $y$ the tail $\Pr(T_n>y)$ tends to $\Pr(c-\sum_{p\le y}\lambda_p+\sum_{p>y}\lambda_p\sigma_p\ge0)$, and for $y\to\infty$ with $y^2=o(Y_0)$ its negative logarithm is asymptotic to $e^{C-c-J_{\rm fair}} y^2/(2\log y)$ with the [specified constants](../docs/research/2026-12-11-ramified-cutoff.md).

**Proof idea:** In the undoubled branch the ramified relation of A6.84 together with individual order levels at tested odd primes determines the block labels there. Trying the two dyadic signs gives at most two candidates once the size threshold holds. The failure event replaces the initial signs by $-1$ in A7.18. Removing these signs from the fair series subtracts a second copy of their total weight in the tilted derivative. The same moment calculation as in A7.20 then uses $T$ proportional to $y^2$. The size law requires no knowledge of the actual order levels.


### B8.39 Finite controls for both local branches and the cutoff

**Plain statement:** For $4\le n\le300$, $Y_n$ of B8.35 is infinite precisely at $10,48,49,54,78,79$. The B8.34 criteria agree with direct residue searches for all 3,148 blocks at primes through 31, with the unit-branch check restricted to the 3,136 blocks at $n\ge8$.

**Replay.** Run `python3 -I scripts/arithmetic/jet_controls.py`. Direct factorial division agrees with floor sums on all 10,384 blocks. The strict test uses the actual prefix and the preceding prefix, checking the final inequality at $G=A$ in the infinite cases. The script also compares all 80,000 binary characters in the A7.17 calculation for $1\le n\le20000$ against a running product of odd parts modulo eight, and checks the numerical inequalities used in A12.1 and A12.7. Unit searches use $p^2$ for odd primes and 256 at two, so this finite control does not by itself establish the local lifting statement.
