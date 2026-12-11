# V5 · Estimating forced mixed traces

**Precise link.** [V5.2](V-alternating-characters.md) gives a virtual character, a difference of two characters of finite dimensional representations, for each Brown root. Its behavior on permutations with several prime divisors in their order is the difficulty. [Full argument and polynomial certificate](../docs/research/2026-12-11-character-disk.md). These are unconditional written results. No extension of an optimal subgroup character to the whole alternating group is assumed.

### V5.14 Mixed traces on blocks of four letters

**Plain statement:** On $r$ disjoint Klein four-groups and a cyclic group of odd prime order $q$, prescribe constant opposite signs $\alpha,\beta$ on the two nonidentity axes and a degree congruent to these signs modulo $4^r,q$ respectively. Mixed traces $h_j$ depending only on the number $j$ of nonidentity four-group blocks come from a virtual character exactly when they are integers congruent to $\alpha$ modulo $q$ and their order-$k$ differences at zero are divisible by $4^k$ for $1\le k\le r$, with $h_0=\beta$.

**Proof idea:** Take integral Fourier coefficients on the cyclic subgroup first. On each four-group block a nontrivial character sums to minus one off the identity. Applying these characters on $k$ blocks gives the divided differences. Conversely the trivial-character average on a block is also an integral combination of the identity and the divided first difference. Thus all required multiplicities are integers on the four-group product. The congruences modulo $q$ then permit extension over the last factor.

### V5.15 The exact exponential rate on a subgroup

**Plain statement:** In V5.14 let $B_r(q)$ be the minimum possible largest absolute mixed trace. Let $T_r(q)$ minimize the maximum of $|F((1-x)/4)|$ on $|x|=1$ over integer polynomials of degree at most $r$ with $F(0)=0$ and $4^rF(1/4)$ prime to $q$. For fixed $q$ the limit of $(1+B_r(q))^{1/r}$ equals $1/\inf_{k\ge1} T_k(q)^{1/k}$.

**Proof idea:** Subtract the value at zero to put the traces in a translate of an integer lattice. Its dual vectors are the nonconstant coefficients of the polynomials in the statement, up to scale. The nonzero pairing modulo $q$ gives a lower bound. Periodizing a Gaussian gives the reverse estimate up to factors polynomial in dimension and $q$. Multiplication of polynomials gives the limit. The proof also covers $q$ tending to infinity subexponentially in $r$ by requiring only $F(1/4)\ne0$ in the limiting minimization.

### V5.16 A polynomial certificate for a uniform rate

**Plain statement:** For $q\ne5$ in V5.15 and $r\ge60$, $1+B_r(q)\ge (7740\cdot10^{18})^{\lfloor r/60\rfloor}/\sqrt r$.

**Proof idea:** Write $v=1-2t$ and use the degree-60 polynomial $t^{43}v^9(t^2+v^2)^4$. Its value at $1/4$ has only 2 and 5 in the numerator after clearing the denominator. The squared modulus on the circle reduces to a univariate polynomial in a squared sine. The only possible positive maxima occur at two roots of a quadratic. Rational brackets for them give the stated bound after taking powers.

### V5.17 Large traces at many mixed orders

**Plain statement:** For every sufficiently large Brown index $n$, at least a constant times $\sqrt n/(\log n)^2$ odd primes $q\le n/\log n$ have the following property. Every virtual character of V5.2 with the solution's degree and signs has absolute trace at least $\exp(0.21n)$ on some element of exact order $2q$.

**Proof idea:** Both signs account for half the logarithm of $n!$ up to an error of order $n$. After removing a small-prime prefix and the primes above $n/\log n$, each sign still has weight at least $n$ if the prefix is chosen appropriately. Take a prime with sign opposite 2. Fill the remaining letters with disjoint four-groups of double transpositions. The mixed products of equal block count are conjugate by even permutations. The bound follows from V5.16 with $r=(1/4+o(1))n$.
