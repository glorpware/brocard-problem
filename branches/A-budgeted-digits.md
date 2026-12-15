# The Legendre floors at smaller primes

**Precise link.** Write $L=\log n$, $\mathrm e(t)=\exp(2\pi i t)$, $\Vert t\Vert$ for the distance to the nearest integer and $Y=\exp(C L^{3/4})$ for a large enough absolute constant $C$. All estimates below are for sufficiently large $n$. The [proof](../docs/research/2026-12-11-budgeted-digits.md) sharpens [A7.8–11](A-growing-digits.md).

### A7.12 Testing the digits together

**Plain statement:** For an integer $Y/2\le P\le\exp(L/\log L)$ put $J=\lfloor L/\log P\rfloor$ and $Z=(\log P)^3/L^2$. If the first nonintegral real coefficient $\alpha_j$ is before the last index $J$ and $\Vert\alpha_j\Vert\ge\exp(-Z)$, then the sum of $(\log p)\mathrm e(\sum_{i=1}^J\alpha_i\lfloor n/p^i\rfloor)$ over primes in any subinterval of $(P,2P]$ is $O(P\exp(-cZ))$ for some absolute $c>0$.

**Proof idea:** A high derivative estimate gives uniform savings for smooth phases even when allowing coefficients up to $\exp(Z)$. Replace each jump by a series of successively finer trigonometric approximations. Stop when the sum of the refinement levels reaches a small multiple of $Z$. Positive polynomials bound the errors at the first stopped digit and avoid paying for later digits. The last floor, when slow, can be handled directly by variation. Section 5 gives counterexamples without the restrictions on the first nonintegral coefficient.

### A7.13 Parity patterns and block proportions

**Plain statement:** Each parity pattern on the first $J-1$ floors gets $2^{1-J}$ of the prime logarithm sum in A7.12 up to absolute error $O(P\exp(-cZ))$, even if both sums are restricted to one last parity. A7.8 holds with this smaller $Y$, and the error in the uniform exponent law A7.9 is $O(L^{-1/4})$.

**Proof idea:** Expand the parity restrictions in signs. Only terms supported on the last digit can avoid the saving, and together they give the main term. Setting all the frequencies equal tests the factorial valuation itself. For the mass law, combine the existing large-prime argument with the improved estimate on the new range. The omitted logarithmic mass divided by $n$ is now $O(L^{3/4})$.

### A7.14 Two shorter recovery thresholds

**Plain statement:** For $N=n!/4$, the product $Q_Y$ of the full odd-prime blocks at primes through $Y$ or of odd valuation exceeds $\sqrt N$. The recovery statement of A7.11 holds using $Y^3$ with the new $Y$.

**Proof idea:** In $2\log Q_Y-\log N$ the odd and even valuations above $Y$ enter with opposite signs. Their contribution divided by $n$ is $O(\log L)$, while the included small primes give $\log Y+O(1)$. For the second assertion, the odd-valuation blocks up to $Y^3$ contribute enough mass in the interval above $Y$ alone. The comparison with the possible even-block excess is strict for all sufficiently large $n$.
