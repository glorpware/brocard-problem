# False positives for many simultaneous character tests

**Precise link.** For $n\ge4$ write $N=n!/4=ab$ with $a,b$ positive and coprime. A solution has $b=a+1$. Put $e_p=v_p(N)$ and $U_p=N/p^{e_p}$. At $p\mid a$ the unit $b$ must equal 1 modulo $p^{e_p}$. At $p\mid b$ the same holds for $-a$. The order $H$ test requires every multiplicative character of order dividing $H$ to have value one on these respective units, also at 2. B6.1–3 considered fixed orders. This file quantifies the failure of growing collections of tests.

When $H\mid e_p$, $p>H$ and $-U_p$ is an $H$-th power modulo $p$, call $p$ eligible. In an interval $(P,2P]$ write $D$ for the prime count, $d_p=\gcd(H,p-1)$ and

$$
A(P,H)=\frac1H\sum_{P<p\le2P}\frac1{d_p}.
$$

Throughout, $n$ ranges over integers in $[X,2X)$, $P=X^\alpha$, and $2\le H\le X^u$ is a prescribed integer. A power saving in the count means relative error $O(X^{-\delta})$ outside $O(X^{1-\delta})$ indices for some fixed $\delta>0$. Exponents $\alpha,u$ are fixed before $X$ grows. The exceptional set can depend on $H$ unless specified.

### B6.4 Free choices at larger primes

**Plain statement:** For $1/2<\alpha<1$ and $0<u<(1-\alpha)/2$, the eligible count is $A(P,H)$ with a power saving. For $0<u<1/11$ one can choose $\alpha$ to have the estimate simultaneously for every such $H$. Every nonempty subset of eligible primes gives a different wrong assignment passing the tests, with $1<b<a$.

**Proof idea:** Above the square root the valuation has one floor. Separate the frequencies of the divisibility test by their denominators. For nonprincipal characters use short differences on the selected blocks, retaining their small support before applying Cauchy–Schwarz. Complete character sums bound the few frequencies shared between primes. Put the chosen blocks in $b$ and lift the unit test modulo their full powers. Their combined logarithm is $O(n)$, which ensures the wrong orientation. See the [one-floor proof](../docs/research/2026-12-11-growing-orders.md).

### B6.5 Free choices below the square root

**Plain statement:** For $1/3<\alpha<1/2$ and $0<u<(1-\alpha)/2$ the same count and wrong assignments hold for each prescribed $H$.

**Proof idea:** The exponent now has a second floor. Smooth only this digit to avoid a simultaneous jump by two when crossing a multiple of $p^2$. A planar lattice estimate counts close frequencies from distinct primes by the slopes of their pairs. The first and second moments for that expansion preserve the saving after the same character differences. See the [two-floor proof](../docs/research/2026-12-11-subroot-orders.md).

### B6.6 Divisibility via Mellin separation

**Plain statement:** For fixed $b_0>0$ there is $\sigma>0$ such that if $\alpha\ge1/2-\sigma$ and $X/(HP)\ge X^{b_0}$, the mean square of $D^{-1}\sum_{P<p\le2P}\gamma_p(H\mathbf1_{H\mid e_p}-1)$ saves a power of $X$ for any fixed coefficients $|\gamma_p|\le1$.

**Proof idea:** Express the divisibility test as short intervals about the multiples $kH$, with a correction from the higher digit. A Fourier transform in the logarithmic variable separates the sums over primes and over $k$. A derivative test after finitely many differences saves a power in the latter sum. A maximal second moment handles the moving cutoff of the correction. See the [Mellin estimate](../docs/research/2026-12-11-principal.md).

### B6.7 Comparing nearby primes over many common multiples

**Plain statement:** For any fixed $0<u<1/2$ and $1/2<\alpha<1-u$, the eligible count is $A(P,H)$ with a power saving. The nonprincipal part satisfies the explicit second-moment bound (2) in the [window proof](../docs/research/2026-12-11-windows.md).

**Proof idea:** Partition the primes into short windows of width $P^2/(4X)$. At a fixed index only $O(X/(HP))$ windows can contribute, and two selected primes in one window must share the same floor $kH$. Difference the two stripped factorials in the remainder variable, then average the resulting shifted polynomials over $k$. Distinct $k$ give genuinely distinct shifts at the other prime. Completing at that single prime now saves a power. B6.6 handles the principal contribution.

### B6.8 The half-logarithm threshold away from equality

**Plain statement:** For $H_n=\operatorname{lcm}(1,\ldots,\lfloor c\log n\rfloor)$, fixed $0<c<1/2$ and $0<\eta<1-2c$, almost every $n$ has at least $2^{n^\eta}$ different assignments with $1<b<a$ and $b$ a global $H_n$-th power passing every character test of order at most $c\log n$. For any $\epsilon>0$ the number of such global-power assignments is at most $2^{n^{1-2c+\epsilon}}$ at almost every index. For fixed $c>1/2$ almost every index has no global $H_n$-th power $b>1$ in a coprime split.

**Proof idea:** In B6.7 use the least common multiple through the upper end of each dyadic interval. The prime number theorem puts this at $X^{c+o(1)}$, so taking $\alpha$ near $1-c$ leaves enough eligible primes. For the upper bound use the lower endpoint's least common multiple. Each exponent value persists for at most $p$ indices, giving the first moment (5) in the window proof. The upper bounds apply to global powers only. The lower examples all violate the elementary ordering required of a Brown pair.

### B6.9 An estimate close to the threshold

**Plain statement:** Let $\mathcal B_H(n)$ count the passing assignments with $1<b<a$ and $b$ a global $H$-th power. If $t=\log(\sqrt X/H)$ and $t/\log\log X\to\infty$, then $\log\log_2(1+\mathcal B_H(n))=2t+O(\sqrt{t\log\log X})$ outside $o(X)$ indices.

**Proof idea:** Use Matomäki and Teräväinen's theorem on products of two primes in short intervals. Rescaling the interval by many integers gives a supply of primes whose factorial valuations are exactly divisible by $H$ in the sense $H\mid e_p$. An upper sieve removes primes with too large a local index $d_p$. The explicit estimate behind B6.7 still works in this thinner range. Apply the first moment for the other direction. See [§§1–3](../docs/research/2026-12-11-endpoint-orders.md).

### B6.10 Oscillation at exactly half the logarithm

**Plain statement:** For $c=1/2$, the set of indices admitting even one of the false assignments counted by $\mathcal B_{H_n}(n)$ has lower natural density zero and upper natural density one.

**Proof idea:** The logarithm of the least common multiple is Chebyshev's second function. By Littlewood's oscillation theorem it lies sufficiently far below its argument infinitely often for B6.9 to cover almost all indices up to a sequence of endpoints. On a second sequence it lies so far above its argument that the first moment excludes every eligible exponent at almost all indices. Use divisibility of successive least common multiples to transfer between fixed and moving cutoffs as in [§4](../docs/research/2026-12-11-endpoint-orders.md).

### B6.11 A conditional obstruction for each prime-power order

**Plain statement:** Assume the generalized Riemann hypothesis for Dedekind zeta functions (A8.84) and $n\ge e^{40}$. For a prime power $2\le m\le(\log n)^2$, if $b$ passes the tests of order dividing $m$ at all primes of $a$, either $b=z^m$, or $m$ is a power of two at least 8 and $b=2^{m/2}z^m$, or $\sum_{p\mid b,\ m\nmid e_p}\log p\ge\sqrt n/(50\varphi(m))$. The quadratic tests on $-a$ at primes of $b$ alone force $\log\operatorname{sf}(a)\ge\sqrt n/50$.

**Proof idea:** Compare primes splitting completely in a cyclotomic field with those splitting in its extension by the required radical. At primes above $n/2$ the valuation is one, so only factors already counted can obscure the comparison. Bound the relative discriminant cost by reducing exponents before adjoining the root. The smoothed prime ideal theorem forces many exceptions when the extension is nontrivial. The real radical can lie in the cyclotomic field only in the two cases stated. See the [conditional proof](../docs/research/2026-12-11-local-power-obstruction.md).

### B6.12 Many exceptional exponents above the threshold, conditionally

**Plain statement:** Under A8.84, for fixed $c>1/2$ and almost every $n$, any split with $b>1$ passing all tests through $\lfloor c\log n\rfloor$ needs at least $\sqrt n/(50c\log^2 n)$ primes of $b$ whose exponents are not divisible by $H_n$.

**Proof idea:** Apply B6.11 to the maximal prime powers in $H_n$. If the third alternative never occurs, combining the exponent congruences leaves only a global power or its stated exception at 2. Both require an exponent divisible by $H_n/2$, excluded at almost all indices by the same first moment. Each remaining prime contributes at most $\log n$. This gives a necessary condition even without any ordering assumption.
