# Quadratic fields in which a factorial is an ideal norm

An integral ideal in a quadratic field can have norm $n!$ only when every inert prime has even valuation in $n!$. Conversely this parity condition suffices for an ideal norm, by multiplying prime ideals above the split, ramified and inert primes. Principality is a stronger condition.

At a Brown index $n\ge4$, write $n!/4=a(a+1)$ and $a=A u^2$, $a+1=Bv^2$ with $A,B$ positive squarefree. In $\mathbb Q(\sqrt{-A})$, the element $2u\sqrt{-A}(1+u\sqrt{-A})$ has norm $n!$. In $\mathbb Q(\sqrt B)$ when $B>1$, the analogous element $2v\sqrt B(1+v\sqrt B)$ also has norm $n!$, since the two unscaled factors have norms $-(a+1)$ and $-a$. Both are algebraic integers. The following bounds apply to each of these fields, including the imaginary field if $B=1$.

### N4.67 A short list of polynomial-size field discriminants across an interval

**Plain statement:** Fix $A_0>0$ and let $k=\lceil2A_0\rceil$. Among all quadratic fields of absolute discriminant at most $X^{A_0}$, at most $O_{A_0}((\log X)^k)$ admit an integral ideal of norm $n!$ for *any* integer $X\le n\le3X/2$. This is unconditional. The list bounds distinct fields across the interval, and a field may recur.

**Proof idea:** Every prime in $(3X/4,X]$ occurs exactly once in every such factorial. Each is split or ramified in an eligible field. Apply the multiplicative large sieve to products of $k$ distinct primes from this fixed interval.

Let $P$ count these primes and $Q=\lfloor X^{A_0}\rfloor$. For large $X$, $P\asymp X/\log X$. Use coefficient one on each of the $\binom Pk$ products, zero elsewhere, with length $\lfloor X^k\rfloor$. At most $t=\lfloor\log Q/\log(3X/4)\rfloor=O_{A_0}(1)$ terminal primes divide any eligible discriminant. Its primitive quadratic character has sum at least $\binom{P-t}k$ on the products. The large sieve, with weights $q/\varphi(q)\ge1$, bounds the number of these characters by

$$
\frac{(Q^2+\lfloor X^k\rfloor-1)\binom Pk}{\binom{P-t}k^2}\ll_{A_0}(\log X)^k .
$$

Distinct fundamental discriminants give distinct primitive characters. [Kedlaya, *Notes on analytic number theory*, Theorem 16.2](https://kskedlaya.org/ant/chap-largesieve2.html)

### N4.68 Exponential discriminant size under Dirichlet GRH

**Plain statement:** Assume Dirichlet GRH, including RH for the Riemann zeta function. For all sufficiently large $n$, every quadratic field admitting an integral ideal of norm $n!$ has $\log|\Delta|>0.17\sqrt n$. The conclusion applies separately to each nontrivial signed squarefree core of a Brown pair. N3.10 previously proposed an exponential scale for an imaginary field norm. Here the constant is explicit and the ideal-norm statement includes both signatures.

**Proof idea:** Inert primes are absent in every odd factorial valuation band. A triangular weight makes their absence detectable in a smoothed prime sum. The prime ideal theorem under GRH bounds this excess in terms of the discriminant.

Let $\chi$ be the primitive character of the field, $x=cn$ with $c=5/4$, and $W=\sum_{m\le x}(x-m)\Lambda(m)\chi(m)$. On primes $p>\sqrt n$ with $\lfloor n/p\rfloor$ odd, the character is $1$ except at ramified primes, where it is zero. Start from the lower bound $-1$ everywhere, then add twice the weight on these odd bands, losing at most $x\log|\Delta|$ to ramification. Proper prime powers have total weight $O(x^{3/2}\log^2 x)$. The ordinary prime number theorem on each fixed band $(n/(j+1),n/j]$ evaluates its weight after division by $n^2$ as $\int_{1/(j+1)}^{1/j}(c-t)\thinspace dt$. Truncating at $j=J$ leaves a tail $O(1/J)$ by the Chebyshev bound. The baseline contributes $-c^2/2+o(1)$. Summing over odd $j$ uses the alternating sums of $1/j$ and $1/j^2$, giving uniformly

$$
W\ \ge\ n^2(2c\log 2-\pi^2/12-c^2/2+o(1))-x\log|\Delta| .
$$

Since $\zeta_K=\zeta L(\cdot,\chi)$, $W$ is the difference of the first integrated Chebyshev functions of $K$ and $\mathbb Q$. Dirichlet GRH supplies the needed Dedekind GRH. In degree two the smoothed bound gives

$$
|W|\le 0.5375\thinspace x^{3/2}\log|\Delta|
       +O(x^{3/2}+x\log|\Delta|+x\log x),
$$

with an absolute implied constant. Combining and dividing gives a uniform lower limit for $\log|\Delta|/\sqrt n$ of at least $(2c\log 2-\pi^2/12-c^2/2)/(0.5375c^{3/2})>0.1719$. This leaves large discriminants possible. [Grenié and Molteni, *Explicit smoothed prime ideals theorems under GRH*, Theorem 1.1](https://arxiv.org/pdf/1312.4465)

### N4.69 Integral witnesses for the two norm identities

**Plain statement:** If $Au^2=a$ and $Bv^2=a+1$, the two displayed elements in the integral quadratic rings of radicands $-A$ and $B$ have norm $4a(a+1)$. This algebraic statement allows arbitrary integer radicands.

**Proof idea:** Use multiplicativity of the quadratic norm. In the first ring the two factors have norms $4a$ and $a+1$. In the second they have norms $-4(a+1)$ and $-a$. Multiplication gives the claimed positive product at a Brown pair.

**Lean:** [Brocard.FactorialCores.paired_norms](../lean/Brocard/Side/FactorialCoreNorms.lean).

## A test using only low nonreal zeros

**Precise link to the explicit formula.** Fix $1/2\le B<1$ and $C>1/\pi$. Say a primitive nonprincipal quadratic character $\chi$ of conductor $q$ passes the zero test at $X$ if every nonreal nontrivial zero $\rho$ of $L(s,\chi)$ with $|\Im\rho|\le C\log\log X$ has $1-B\le\Re\rho\le B$. This test leaves real zeros and all higher zeros unrestricted. The estimates below are uniform for fixed $B,C$. Each has an unconditional reading by contraposition. A violation for sufficiently large $X$ forces a nonreal zero outside the strip at that height or lower. No numerical threshold is asserted.

### N4.70 Testing a set of splitting conditions

**Plain statement:** Suppose $\chi$ passes the zero test and never takes $-1$ on primes in a fixed set of logarithmic bands relative to $X$, as in (16) of the proof. Then $\liminf\log q/X^{1-B}$ along any such sequence is bounded below by the convolution quotient in (16) for each admissible test function.

**Proof idea:** A pair of translated convolutions in Weil's explicit formula measures the desired prime bands. Add a central term to pay for zeros inside the strip by making the real part of the transform nonnegative there. On the central line the transform is an exact square. Multiply the translated transform by an analytic function with very fast decay to suppress all high zeros, and bound the unwanted prime bands by the worst possible sign. The [full proof](../docs/research/2026-12-11-weil-strip.md) §§2–4 includes the real-axis argument, order of limits and conductor terms. Only the two sets of bands defined in §4 are used here.

### N4.71 Factorial fields and the cost of a small discriminant

**Plain statement:** Suppose $\chi(p)\ne-1$ at every odd prime with odd valuation in $n!$. For all sufficiently large $n$, if $\chi$ passes the zero test at $n$ then $\log q>0.36\sqrt n$ for $B=1/2$ and $\log q>0.72 n^{1-B}$ for fixed $B>1/2$, with $0.825$ available at $B=7/8$. This applies separately to either nontrivial signed quadratic field of a Brown pair and to every quadratic field admitting an integral ideal of norm $n!$.

**Proof idea:** In each fixed band of primes comparable with $n$, the factorial valuation is $\lfloor n/p\rfloor$ for large $n$. An inert prime cannot have odd valuation in an ideal norm, and N4.69 supplies both integral witnesses when the corresponding field exists. Take a nonnegative function with fourteen steps, count the triangles in its self-convolution and charge every prime outside $(n/2,n]$ negatively. [The resulting inequality](../docs/research/2026-12-11-weil-strip.md) §5 uses only elementary rational bounds. Its zero test is weaker than the global hypothesis of N4.68.

### N4.72 A finite signed test for the central line

**Plain statement:** At $B=1/2$ two integer lower sums for one fixed function in N4.70 exceed $0.39$. The values rounded down in units of $10^{-7}$ are $3902423$ and $3903078$.

**Proof idea:** Use 170 signed coefficients, divide each linear segment into 1,024 cells and certify the parity of the valuation throughout each cell when possible. One implementation advances integer bounds for the exponential and integrates a lower chord. The other computes a Taylor enclosure directly at every endpoint and takes a minimum. The [finite check](../docs/research/2026-12-11-weil-strip.md) §6 supplies the extra input for replacing $0.36$ by $0.39$ in N4.71. The two lower bounds need not coincide. Run `.venv/bin/python -O -I scripts/analytic/weil_weights.py`.

### N4.73 The initial prime interval

**Plain statement:** If $\chi(p)\ne-1$ for every prime $p\le X$ and $\chi$ passes the zero test at $X$, then $\log q\ge(1-o(1))\sqrt X$ for $B=1/2$. For fixed $B>1/2$ the corresponding bound is $(1/(1-B)-o(1))X^{1-B}$.

**Proof idea:** Support the test on $[-R,0]$, so that all sums of two arguments remain nonpositive. There is then no negative contribution from untested primes in the limiting integral. The exponential function with parameter $1-B$ gives a quotient tending to $1/(2(1-B))$ as $R$ grows. Apply [equation (16)](../docs/research/2026-12-11-weil-strip.md) with $R$ fixed first.
