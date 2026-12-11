# V5 · Prescribing marks and bounding mixed orders

A mark at a subgroup is the number of points fixed by every element of that subgroup. For a virtual set, subtract the two fixed-point counts. The [full proof](../docs/research/2026-12-11-permutation-marks.md) separates interpolation, control of traces and positivity. The last two assertions apply to $A_n$ with $n\ge4$ and the signs and degree satisfying the congruences in [V5.2](V-alternating-characters.md).

### V5.18 Subgroup marks from sign congruences

**Plain statement:** On any finite group, the prime-power congruences lift to a difference of two permutation characters. The same finite actions realize every nontrivial subgroup mark with a common sign, and all their mark differences depend only on subgroup order.

**Proof idea:** In a finite group of order $N$, prescribe signs $\epsilon_p=\pm1$ with $N_p\mid m-\epsilon_p$, where $N_p$ is the full $p$-part. For a prime $\ell$ take sets of subsets of the regular action. Their marks are binomial coefficients. Choose the size to give a unit modulo $\ell$ at one subgroup and zero on every subgroup with opposite sign. Multiply the resulting separating functions, adjust the degree by regular copies and combine the multipliers by Bézout.

**Lean:** `Brocard.Alternating.exists_permutation_sign_lift`.

### V5.19 Simultaneous bounds on mixed traces

**Plain statement:** For $A_n$ a virtual permutation character of degree $m$ exists with the prescribed mark at each nontrivial common-sign subgroup and absolute trace at most half the product of the cycle lengths at every nonidentity element. In particular these traces are at most $3^{n/3}/2$ in magnitude.

**Proof idea:** Start with V5.18. A determinant constructs an integral change of the trace at one mixed cycle type by exactly the product of the lengths. Other affected types have fewer cycles. Work from more cycles to fewer, rounding to the nearest multiple. The unwanted changes never affect the prescribed marks. The resulting marks at arbitrary mixed subgroups need no longer depend just on order.

### V5.20 Positivity on all sufficiently small supports

**Plain statement:** If $m>0$ the same character in V5.19 is a genuine character on every subgroup moving at most $k$ letters in total with $k!\exp(2\sqrt k)\le2m$. At sufficiently large Brown indices this includes $k=\lfloor n/2+c n/\log n\rfloor$ for any fixed $c\le(\log 2)/2$.

**Proof idea:** In every irreducible multiplicity the contribution at the identity dominates the possible negative contributions by V5.19. Bound the total product of cycle lengths over the symmetric group by extracting a coefficient of $\exp(x/(1-x))$. The endpoint follows by keeping a second term in the expansion of $\log(k!)$. No conclusion about positivity on the whole group follows.
