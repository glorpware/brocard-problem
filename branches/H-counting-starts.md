# How many starts can give a square?

**Precise connection.** Fix the length $k$, vary the positive integer start $a$ and ask when

$$
F(a)=1+a(a+1)\cdots(a+k-1)
$$

is a square. The factorial problem takes $a=1$. Below, a candidate is a start still to be tested. A solution is a start that works. The algorithms are proved to exist with polynomial bit complexity in the numerical value of $k$. They have not been implemented here. The counting results are unconditional, independently reviewed AI deductions with no Lean declaration.

The case $k=4$ is essential. Every start then works. The point $(k,a)=(6,2)$ is a control inside the direct prefix.

### H3.49 · Paying for denominators

**Plain statement:** For even $k\ge6$ write $Y=\sqrt{F}$ at infinity, $m=k/2$, and let $q$ have degree at most $d$. There is a lattice of rational $q$ containing the integer coefficient lattice with log index at least $(d+1)^2\log(d+1)/4-O(d^2)$, on which $M=4^{m+d}q$ and the polynomial part $V$ of $MY$ both take integer values on integers.

**Proof idea:** At each odd prime impose divisibility of both polynomial functions before dividing out a common prime power. In the falling factorial basis many high terms already vanish as functions modulo that power. Counting the image bounds the cost of the two conditions together. Multiplying the resulting kernel sizes over the primes gives the gain.

[Details](../docs/research/2026-12-12-integer-valued.md).

### H3.50 · Finding every solution in polynomial time

**Plain statement:** All a≥1 with 1+∏_{i=0}^{k−1}(a+i) square for even k≥6 can be enumerated deterministically in bit complexity polynomial in k, with O(k^(4/3)) candidate starts from one initial interval and the integer roots of a single nonzero polynomial. This is a worst-case construction, polynomial in the numerical length.

**Proof idea:** Use H3.49 to make the Laurent tail of $MY$ smaller than one on a whole half-line. The volume bound on a lattice of coefficients and truncated tails pays for the worst-case loss of the Lenstra–Lenstra–Lovász reduction algorithm. At a square, $MY-V$ must therefore vanish. The polynomial $V^2-M^2 F$ is nonzero, since a polynomial square would split the $k$ distinct linear factors between two monic polynomials differing by two, impossible at zero for $k\ge6$. Factor the resulting polynomial and check the integer roots along with the prefix. This improves the [quadratic prefix construction](H-higher-order-laurent.md).

[Details](../docs/research/2026-12-12-integer-valued.md).

### H3.51 · Many short bands

**Plain statement:** For even k≥6 there is a deterministic polynomial-time algorithm in k finding all positive starts where the product of k consecutive integers plus one is square, with O(k(log k/log log k)²) candidate starts, including the direct prefix and candidate polynomial roots. This does not give a near-linear running time.

**Proof idea:** On a bounded interval the approximation can tolerate a small polynomial part. Choose $M$ and $V$ independently from integer-valued polynomials, whose binomial bases save the product of two sets of factorials in the volume. Bands with endpoints in ratio about $\log k$ cost $O(k\log k/\log\log k)$ degrees each. An initial direct check and one terminal polynomial cover the two ends.

[Details](../docs/research/2026-12-12-short-bands.md).

### H3.52 · Short ranges of starts, either parity

**Plain statement:** For large k of either parity and 1≤X≤k², with L=log(X+k), the number of positive a≤X where the product of k consecutive integers from a plus one is square is O(L+X L²/k). For X=k^(3/2+ε) and fixed 0<ε<1/2 this is o(k).

**Proof idea:** Starts in an interval of width at most $k/(10L)$ have a long common product. Orient the square roots to agree modulo a large power of two. At every odd prime power of the common product the roots are signs. Too much agreement forces the root difference to be larger than its real size. Summing the resulting negative inner products bounds the number in one interval, after which we add over intervals.

[Details](../docs/research/2026-12-12-linear-count.md).

### H3.53 · Actual solutions

**Plain statement:** There is an absolute C such that every even k≥6 admits at most Ck positive integers a for which 1+∏_{i=0}^{k−1}(a+i) is a square. Neither an upper bound Ck for the largest start nor an exclusion of a=1 follows.

**Proof idea:** H3.52 gives $o(k)$ solutions through $k^{7/4}$. Starting that far out lets us apply the volume test from H3.50 with a degree parameter equal to a sufficiently large constant times $k$. Its single polynomial has only linearly many roots. The remaining finitely many lengths are covered by H3.50. This bound counts starts and does not determine their maximum.

[Details](../docs/research/2026-12-12-linear-count.md).


### H3.54 · An asymptotic upper constant for the count of positive starts

**Plain statement:** Let S_k be the positive integer a with 1+∏_{0≤i<k}(a+i) square. As k tends to infinity through even integers, |S_k|≤(9/8+o(1))k.

**Proof idea:** Use the square of the centered start as variable. Integer-valued polynomials on square arguments give a large lattice. Count independent short pairs, allowing for their common polynomial factors. Each successful start above the short interval cutoff imposes a common root.

[Details](../docs/research/2026-12-12-sublinear.md).

### H3.55 · A bound for the product of all successful starts

**Plain statement:** As k→∞ through even integers, the sum of log a over the starts S_k of H3.54 is at most ((5+3√3)/4+o(1))k log k.

**Proof idea:** Choose the dimension and truncation differently. Control the product of the common integer roots by the remaining coefficients in each of the two rank cases.

[Details](../docs/research/2026-12-12-sublinear.md).

### H3.56 · The largest few starts share one height budget

**Plain statement:** For even k→∞ and any b(k)→∞, the sum of log a over a in S_k with a≥k^b(k) is ≤(1/4+o(1))k log k. The same holds for any choice of o(k) members of S_k. In particular the jth largest, if it exists and 1≤j=o(k), is at most k^((1/4+o(1))k/j).

**Proof idea:** An estimate of the Laurent moments near the endpoint forces a lower bound for the degree after truncation. This sharpens the product estimate for very large starts. Split an arbitrary small subfamily at a slowly growing power of the length.

[Details](../docs/research/2026-12-12-sublinear.md).


### H3.57 · An improved count from the winding around each real cut

**Plain statement:** Let S_k be the positive integer starts a for which 1+∏_{0≤i<k}(a+i) is a square. As k tends to infinity through even integers, |S_k|≤(11/10+o(1))k. This count leaves a=1 open.

**Proof idea:** For many large starts the interpolation pairs would have a common ratio. On the complement of the real cuts, harmonic measures record how much each distant zero contributes to the winding of the two branches. The winding is even on each cut except where an endpoint is a root of the norm polynomial. The resulting discrepancy forces at least $k/16$ further roots in the polynomial in the squared variable, counted with multiplicity. The lost degree makes the upper bound for the number of common multiples smaller than the lattice lower bound.

[Details](../docs/research/2026-12-12-winding.md).
