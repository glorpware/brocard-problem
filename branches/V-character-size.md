# V5 · Extending trace tables and measuring their cost

**Precise link.** Let $n\ge4$, $G=A_n$ and $N=|G|$. The degree $m\in\mathbb Z$ and the signs $\epsilon_p$ for primes $p\le n$ satisfy $m\equiv\epsilon_p$ modulo the full $p$-part of $N$. By [V5.2](V-alternating-characters.md) this is exactly what is needed to realize the signs on nonidentity elements of prime power order by a degree $m$ virtual character. A common-sign subgroup is a nontrivial subgroup for which every prime dividing its order has the same sign. The [mark construction](V-permutation-marks.md) also prescribes the fixed-point counts of such subgroups.

## One odd cycle and an arbitrary power of two

[Proofs, the integral tests and a control at twelve letters](../docs/research/2026-12-11-extension.md). Fix an odd prime $q\le n-4$ of opposite sign to two and put $d=n-q$. Select the even cycle types $\lambda$ on $d$ letters with lengths among $1,2,\ldots,2^k$ restricted to powers of two, where $k\ge1$ can be infinite. Index the identity by $0$. Write $p_\lambda$ for the product of the power sums with those indices.

### V5.35 Exact simultaneous extension to the alternating group

**Plain statement:** Prescribe traces $h_\lambda$ at the selected types times a disjoint $q$-cycle, with $h_0=\epsilon_q$. They are feasible exactly when the other entries are integers congruent to $\epsilon_2$ modulo $q$ and $\sum c_\lambda h_\lambda$ is integral for every integral symmetric function $\sum c_\lambda p_\lambda$ supported on the selected types. Tables passing separately for each $q$, even with different $k$, extend together by one virtual set preserving every common-sign mark.

**Proof idea:** A character supported on even 2-elements from such a symmetric function restricts to twice a virtual character. Check this by reducing the sign-fixed rows of the character table modulo two on distinct odd parts. Pair half the restriction with the difference of two eigenspaces of the odd cycle. For sufficiency, use the self-dual symmetric function lattice and triangular integral generators to separate all the odd cycles. Extend to the symmetric group, correct the degree by regular copies and restrict the fixed-point prescription to the required subgroups.

### V5.36 Exact optimization and an exponential rate

**Plain statement:** Let $B_{d,k}(q)$ minimize $\max_{\lambda\ne0}|h_\lambda|$ subject to V5.35 and let $T_{d,k}(q)$ minimize $\sum |c_\lambda|$ over its tests with identity coefficient nonzero modulo $q$. For fixed $k$ and fixed $q$, $\log(1+B_{d,k}(q))/d$ tends to $\sup_b -\log T_{b,k}(q)/b$. For $q\to\infty$ with $\log q=o(d)$ replace the modular condition in the supremum by $c_0\ne0$.

**Proof idea:** Subtract the value at zero. The remaining vectors lie in a translate of $q$ times a lattice whose dual consists of the projected tests. A small test pairs to a nonzero integer, giving the lower bound. The Gaussian comparison in [V5.15](V-character-disk.md) gives the upper bound up to factors subexponential in $d$. Test polynomials multiply and one can add fixed letters. The argument includes $k=\infty$.

### V5.37 Involutions lose nothing on extension

**Plain statement:** At $k=1$ the minimum in V5.36 equals exactly the subgroup minimum $B_{\lfloor d/4\rfloor}(q)$ in V5.15. The limiting exponent per letter is at most $\log(1+\sqrt2)/4$ for this problem and at most $\log(3)/4$ even allowing all powers of two.

**Proof idea:** Set $p_1=1$ and $x=p_2$. With parity imposed the integral test ring becomes the polynomials over the integers in $(1-x^2)/4$. These are exactly the divided differences of [V5.14](V-character-disk.md). For the bounds eliminate lengths at least eight and use weighted discrete orthogonal polynomials to control coefficients at the two centers $x=\pm1$. Taking powers removes polynomial factors. The exact equality only optimizes these specified mixed types.

## All mixed orders at once

[Four-variable argument and application to subgroups](../docs/research/2026-12-11-upper.md). Let $\rho=341/250$ and let $p(n)$ denote the number of partitions of $n$.

### V5.38 A bound on power-sum coefficients

**Plain statement:** In any nonzero homogeneous integral symmetric function of degree $d$, the sum of absolute power-sum coefficients is at least $\rho^{-d}$.

**Proof idea:** Taking a leading coefficient in a variable of weight at least six costs at most its weight per occurrence. Treat the four remaining nontrivial variables with discrete orthogonal polynomials on integer intervals. Splitting into even and odd exponents at the two centers for $p_2$ gives effective weights $3,4,4,5$. Compare the successive weighted coefficient bounds using four rational inequalities. A tensor power removes the polynomial loss.

### V5.39 A smaller uniform upper bound for traces

**Plain statement:** One can achieve every common-sign mark by a virtual $G$-set of cardinality $m$ whose nonidentity traces are bounded in magnitude by $4n^2p(n)^{3/2}\rho^n$. At sufficiently large Brown indices one can simultaneously achieve the rate $\exp((\log\rho+o(1))n)$ and honest characters on all subgroups together moving at most $\lfloor n/2+(\log 2)n/(2\log n)\rfloor$ letters each.

**Proof idea:** Use the lattice of mark corrections supported on partitions containing both signs. Differentiating at one or two distinguished parts reduces the lower bound for its dual to V5.38. The transference estimate of V5.15 gives the first assertion. For the simultaneous assertion scale each coordinate by a weight that is small on average after adding fixed letters. The identity then dominates the character inner products on every indicated subgroup. This improves the rate in V5.19 without asserting positivity on $G$.

## Largest dimensions and mixed energy

[Proof from the local sine kernel](../docs/research/2026-12-11-plancherel.md) and [rounding argument for the energy](../docs/research/2026-12-11-energy.md). For a random subset of $M$ sites, a Hermitian determinantal kernel $K$ gives each inclusion probability by the corresponding principal minor. Write $a(K)$ for the largest probability of any exact configuration.

### V5.40 Stability of the largest configuration probability

**Plain statement:** If $Q$ is an orthogonal projection and the squared Frobenius distance between $K$ and $Q$ is $o(M)$ then $\log a(K)-\log a(Q)=o(M)$.

**Proof idea:** Adding or removing a small number of dimensions costs only binomial factors by expansion of minors. For equal ranks, rotate one projection to the other through a unitary close to the identity. Its matrix of minors has subexponential absolute row sums by exponential moments of the number of changed sites. This compares the two maxima in both directions. For a general kernel, round its eigenvalues and control the Bernoulli mixture of projections, including its large deviations.

### V5.41 The local cost of a Fourier projection

**Plain statement:** On $L$ sites project onto $s$ consecutive Fourier frequencies with $s/L\to r$. Then $-\log a(Q)/L$ tends to $C(r)=-r\log r+2r\sum_{j\ge1}J(j/r)$ for $r>0$, with $C(0)=0$ and $C(r)=C(1-r)$, where $J$ is the logarithm minus its linear interpolant on the positive integers.

**Proof idea:** The Fourier determinant is a product of chord lengths on a circle. Concavity makes distances between sites a fixed number of steps apart as equal as possible. Rounding the regularly spaced positions down realizes every required spacing simultaneously. Bound the interpolation losses by a summable inverse square. Complementing the Fourier projection gives the symmetry.

### V5.42 The most likely partition at random size

**Plain statement:** Give partitions of arbitrary size $j$ the probabilities $e^{-n}n^j(f^\lambda/j!)^2$, where $f^\lambda$ is the corresponding irreducible degree. The logarithm of the largest probability is $-(2d_\ast+o(1))\sqrt n$ with $d_\ast=\pi\int_0^1 C(r)\sin(\pi r)\thinspace dr$.

**Proof idea:** Encode a partition by its occupied integer positions $\lambda_i-i$. Use the local kernel theorem of Borodin, Okounkov and Olshanski on compact interior intervals. Fourier projections on short blocks approximate the kernel in mean square by Parseval and the expected size identity. Apply V5.40 and V5.41 and take Riemann sums. A factorial estimate controls partitions leaving the finite window, even relative to the small largest probability.

### V5.43 The largest degree at fixed size

**Plain statement:** For the largest irreducible degree $D_n$ of $S_n$, $\log(\sqrt{n!}/D_n)=(d_\ast+o(1))\sqrt n$, with $2/3<d_\ast<3/4$ and $d_\ast$ given by V5.42.

**Proof idea:** Compare a maximizing partition in V5.42 with the Poisson mass at its size. This puts its size within $o(n^{3/4})$ of $n$. Principal minor bounds give many adjacent particle-vacancy pairs of each orientation near the center. The logarithmic interaction formula for the hook product lets one move a sparse collection of particles to reach the exact target size at cost $o(\sqrt n)$. The symmetry and interpolation bound in V5.41 give explicit rational bounds on the integral. The proof does not obtain the quantitative error term of Aggarwal and Elboim.

### V5.44 A two-sided energy inequality

**Plain statement:** Let $B$ be the elements with both signs among the prime divisors of their order, or all mixed-order elements, and let $b$ count their symmetric-group cycle types. Among degree $m$ virtual characters taking the prescribed traces off $B$ away from identity, the minimum of $N^{-1}\sum_{g\in B}|\chi(g)|^2$ lies between $|m|/D_n-m^2/N-1$ and $n^2b/4$. The upper bound can hold with every absolute multiplicity at most $\sqrt{m^2/N+1}+n\sqrt{\log(8(n+1)^4)}$.

**Proof idea:** Integer multiplicities force the full squared norm to be at least $|m|/D_n$. For an upper bound, mark one or two cycle lengths and induce arbitrary irreducibles on the remaining letters. The corrections span the mixed types and satisfy a uniform squared norm estimate by orthogonality. Randomly round the coordinates in a basis. A local lemma argument keeps every multiplicity small while bounding the conditional expectation of the energy.

### V5.45 An unavoidable cost at Brown degree

**Plain statement:** For either choice of $B$ at sufficiently large Brown indices, the minimum in V5.44 is at least $\exp((d_\ast-o(1))\sqrt n)$ and at most $\exp((\pi\sqrt{2/3}+o(1))\sqrt n)$.

**Proof idea:** Here $m^2=n!+1$ makes the subtracted terms bounded. Insert V5.43 in the lower bound. Bound $b$ by the partition count, using its generating function and the sum of inverse squares. This compares total energy over the whole group with the separate pointwise restrictions on a few cycle types.
