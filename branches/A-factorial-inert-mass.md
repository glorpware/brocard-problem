# A5 · How large must the squarefree parts be?

Write $F=n!$, $N=F/4$, $L=\log n$ and $M=\log L$. A split here is $ab=N$ with positive coprime $a,b$. The squarefree part $\operatorname{sf}(z)$ is the product of primes with odd exponent in $z$. The notation $(u/p)$ means the Legendre symbol. In this branch a split passes the **quadratic rows** when, for each odd $p$ with $v_p(F)$ odd,

$$
p\mid a\Rightarrow (b/p)=1,\qquad
 p\mid b\Rightarrow (-a/p)=1 .
$$

For $b=a+1$ these follow immediately. They are a subset of the tests in [B5.6](B-modular.md). All conclusions are unconditional. They strengthen the unreviewed polynomial target A5.4. The stronger lower bound on discriminants in [N4.68](N-factorial-norm-sieve.md) assumes Dirichlet GRH.

The connection with quadratic fields is **precise**. For a primitive quadratic character $\chi$, put

$$
I_n(\chi)=\sum_{\substack{p\le n,\ p\ {\rm odd}\cr v_p(F)\ {\rm odd}\cr\chi(p)=-1}}\frac{\log p}p.
$$

This measures obstructions to representing $F$ as an ideal norm, even without principality. A split passing the rows has $I_n=0$ for the characters of $\mathbb Q(\sqrt{-\operatorname{sf}(a)})$ and, unless $b$ is square, $\mathbb Q(\sqrt{\operatorname{sf}(b)})$. The bounds below are for each sufficiently large $n$. No numerical starting point is obtained.

Full proofs are in [the signed Euler product](../docs/research/2026-12-11-positive-jumps.md), [dilation before differencing](../docs/research/2026-12-11-dilated-difference.md), [the growing bound](../docs/research/2026-12-11-rough-cores.md) and [the distance between assignments](../docs/research/2026-12-11-row-distance.md).

### A5.8 A support restriction from signed Euler products

**Plain statement:** Suppose real Dirichlet characters $\chi_n$ have sums $O(X n^{-\sigma})$ on all subintervals of $[1,X]$ for $n^{1-\gamma}\le X\le4n$, with $\sigma,\gamma$ fixed in $(0,1)$. In any weak limit of the masses $\chi_n(p)\log p/(p L)$ placed at $\log p/L$, nonnegativity on $(0,1)$ forces zero mass on $(1-\gamma,1)$.

**Proof idea:** Take a smooth test inside the top interval. Short character sums force a normalized sum over all integers to vanish in the limit. Fourier inversion expresses the limit using the exponential of the corresponding prime integral. Positive jumps below 1 give a probability law, and jumps at or above 1 cannot reach the test interval. One jump into its interior and a small total of all the others would give positive mass.

### A5.9 A uniform inert-prime obstruction at the Burgess scale

**Plain statement:** For every fixed $\epsilon>0$, all nonprincipal primitive quadratic characters of conductor at most $n^{4-\epsilon}$ have $I_n(\chi)\gg_\epsilon L$. Thus any quadratic field admitting an integral ideal of norm $n!$ has larger absolute discriminant.

**Proof idea:** Suppose the inert mass were negligible. B8.23 gives half the prime weight to odd valuations on each fixed power band. The limiting signed measure is therefore nonnegative there. Near the upper end, Vaughan's identity, Burgess's estimate and differencing show that the character does not correlate with the parity of $\lfloor n/p\rfloor$. This would force the entire signed mass to be positive in an interval where A5.8 forbids it. An inert prime has even valuation in any ideal norm.

### A5.10 Dilation before differencing a smooth character

**Plain statement:** Fix $A>0$. For every nonprincipal primitive quadratic character of conductor $q\le n^A$ with prime factors at most $n^{1+\eta}$ the character sum hypothesis of A5.8 holds with some $\eta,\gamma,\sigma>0$ depending only on $A$.

**Proof idea:** Multiply the interval by many integers prime to $q$ and carry the resulting divisor weight through period shifts that remove one factor of $q$ at a time. Expand the weights only in the last sum. Each choice gives at most one progression with step prime to the final factor. Bound full periods by the polynomial Weil estimate and control incomplete ones by a translated second moment. Choosing the dilation sufficiently small keeps the progression losses below the saving.

### A5.11 A positive inert mass at every fixed power for smooth conductors

**Plain statement:** For fixed $A>0$, every nonprincipal primitive quadratic character of conductor $q\le n^A$ with prime factors at most $n^{1+\eta(A)}$ has $I_n(\chi)\gg_A L$ for some $\eta(A)>0$.

**Proof idea:** The character cancellation needed in A5.9 occurs in intervals starting near the origin on scales no larger than $4n$. Apply A5.10 there. The upper prime band can be narrow but its width on the logarithmic scale is fixed for each $A$. The proof does not give a lower constant uniform in growing $A$.

### A5.12 Character cancellation under a changing phase

**Plain statement:** Fix $0<c<1/(8\log2)$ and set $\theta=2c\log2$. For nonprincipal primitive quadratic characters with $q\le n^{c M}$ and primes through $n$, there exists $\delta\asymp_c L^{-\theta}$ giving cancellation by any power of $L$ in the sum of $\chi(x)\mathrm e(f(x))$ on subintervals of $[1,X]$, for $n^{1-10\delta}\le X\le4n$ and continuously differentiable real phases of total variation at most $n^{3\delta}$.

**Proof idea:** In A5.10 use prime dilations so that each integer has few contributing divisors. Retain the phases with the divisor weights until the last sum. Their variation is then affordable before taking the successive square roots in the differencing estimate. The number of shifts in one last polynomial is $O(L^\theta)$, so counting possible collisions still leaves a saving.

### A5.13 Inert mass at a growing power of the index

**Plain statement:** For the characters and $c,\theta$ of A5.12, $I_n(\chi)\gg_c L^{1-2\theta}/M^2$.

**Proof idea:** Sum $\chi(m)/m$ over a narrow band near $n$ and discard integers with small prime divisors. Inclusion-exclusion and A5.12 give a small sum. Expand the same sum in prime products, replacing $\chi(p)$ by $\max(0,\chi(p)+(-1)^{v_p(F)})$. A7.8 controls the oscillatory error and any remaining error costs inert mass. The prime terms alone in the resulting nonnegative sum are too large unless that mass meets the bound.

### A5.14 A pointwise squarefree restriction on both neighbors

**Plain statement:** For every fixed $0<c<1/(8\log2)$ and every sufficiently large $n$, all splits passing the quadratic rows satisfy $\operatorname{sf}(a)>n^{c\log\log n}$ and either $\operatorname{sf}(b)=1$ or $\operatorname{sf}(b)>n^{c\log\log n}$. In particular this holds at every Brown solution.

**Proof idea:** Each signed squarefree part gives a character with zero inert mass. All its prime factors are at most $n$ and its conductor is at most four times the squarefree part. Apply A5.13 with a slightly larger $c$. The signed lower character is always nonprincipal. For square $b$ the upper character is trivial, as the example $(35,36)$ requires.

### A5.15 Distance between compatible squarefree parts

**Plain statement:** Write $D=\operatorname{sf}(N)$. The possible upper squarefree parts for the quadratic rows form a binary space under symmetric difference of prime supports. For distinct members $k,l$, both $d=\operatorname{sf}(kl)$ and $D/d$ exceed $n^{c\log\log n}$ and contain more than $2c\log\log n$ different primes for every fixed $0<c<1/(8\log2)$ and all sufficiently large $n$.

**Proof idea:** Multiply the two upper or two lower symbols where the rows agree, and one of each where they disagree. This gives another compatible split, to which A5.14 applies. In A5.12 the real restriction is on the number of coprime factors of size at most $n$. Using one factor per prime power proves the stronger support bound. These distances say nothing about changes only at even-exponent blocks.

### A5.16 Exact support spaces through index 2048

**Plain statement:** For $4\le n\le2048$ the odd-valuation rows admit an upper squarefree part greater than one at 1,882 indices. Adding the remaining odd-prime rows leaves 35 such indices, last 474. The largest two nullities are 3 and 2, respectively. Neither calculation includes dyadic rows.

**Proof idea:** In one computation take Legendre floors, build rows from tables of squares and eliminate the largest bit first. For a prime outside $D$, the two admissibility symbols have product $(-D/p)$, so only a positive product imposes a condition. Independently update $D$ by removing squares, build column syndromes by Euler's criterion, eliminate the smallest bit first and test both admissible placements directly. The resulting spaces agree as sets of integers. Summing nonidentity sizes gives 3,486 and 43. All 1,549 cases with $D\not\equiv3\bmod4$ have a nontrivial choice before adding the other odd rows.

Run `.venv/bin/python -O -I scripts/arithmetic/ramified_rows.py` at the repository root. The tests also enumerate all block assignments at every index from 4 through 16. The repeated last exception in the earlier B5.9 experiment refers to a different selection of rows. These finite data give no eventual rank theorem.
