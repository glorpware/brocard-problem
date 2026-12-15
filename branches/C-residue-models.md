# False splits that satisfy genuine congruences

**Precise link.** A solution at $i\ge4$ requires $a_i b_i=i!/4$, $\gcd(a_i,b_i)=1$ and $b_i-a_i=1$. The constructions here always give $b_i-a_i>1$. They preserve the real logarithmic balance and the joint inequalities of [C10.7](C-signs-and-approximation.md) and now require actual prime power blocks to pass specified local tests. Thus all these conditions combined still permit $\gg(\log X)^3$ indices through $X$. Every assertion is for sufficiently large indices.

## Independent choices of the modulus and character rows

Use the selected indices of C10.7 in shells $N\le i\le1.01N$, $N=100\cdot4^h$, $L=\log N$ and $M=\log L$. Let $P_\ast(i)$ be the prime-profile threshold of [A5.29](A-prime-profile.md). At each row prescribe an arbitrary positive modulus $P\le i^\delta$ and a set $S$ of odd primes through $i$ with $\sum_{p\in S}\log p\le(P_\ast(i)-C)\log i$. Here $\delta>0$ is an absolute small constant and $C$ an absolute large one. See [the full construction](../docs/research/2026-12-11-arithmetic-model.md).

### C10.37 Residue coverage by a small set of prime powers

**Plain statement:** Put $K$ equal to the smallest power of two at least $2L^2$. Outside the original reserves, $S$ and the primes of $P$, one can choose prime blocks of odd valuation with total log weight $O(N/L^{20})$ whose subset products cover the units modulo $P$ together with the units modulo every $p\in S$, $p\nmid P$, taken modulo $K$-th powers.

**Proof idea:** A5.29 supplies disjoint generating sets for the quotient modulo squares. For the first unit group separately, a sieve controls every subgroup of index at least three, and A5.29 suffices for index two. For characters of order dividing $K$ use their order-two power on the first sets. For higher orders take the $K$-th power on the second sets. Finite Fourier inversion then gives positive probability at every target under independent subset selection.

### C10.38 Balancing the factors while preserving the tests

**Plain statement:** The row's entire collection of prescribed unit data can be kept unchanged through logarithmic adjustments of both signs, first of total capacity $\gg N/L^9$, then down to final error $K N^{-J+1/16}$ with $J=\lfloor L/(500M)\rfloor$. The blocks used have total logarithmic weight $O(N/L^6)$.

**Proof idea:** Work with primes of valuation exactly $K$. An upper sieve in arithmetic progressions leaves enough well-separated pairs of equal residue modulo $P$. For successively smaller adjustments, sort products of distinct unused primes by residue and by bins in the logarithm. Extreme products in a crowded bin give a step with upper and lower bounds. Each new stage has greater capacity than the error left by the preceding one.

### C10.39 A regular model passing prescribed character tests

**Plain statement:** The model can satisfy $b_i-a_i\equiv1\bmod P$ and all characters of two-power order at most $(\log i)^2$ modulo each $p\in S$, evaluated on $b_i$ if $p\mid a_i$ and $-a_i$ otherwise, with value one. Both squarefree parts have logarithm $\gg i$, and $\log(b_i/a_i)=(1+o(1))N^{-J+1/8}$.

**Proof idea:** Start from C10.7 with its original coarse reserve still available. Keep each tested prime's side fixed and use C10.37 to supply all the multipliers by the Chinese remainder theorem. The prescribed multipliers on the two sides are $b_i^{-1}$ and $-a_i$ for the current factors. C10.38 now brings the logarithms to a target that guarantees strict nonadjacency. The changes cost less than the existing joint error margins even after summing over the shell.

## Testing odd orders as well

See [the character argument](../docs/research/2026-12-11-odd-orders.md). For C10.40–42 use $L=\log n$, $M=\log L$, $\log B\le .01LM$ with every prime-power divisor of $B$ at most $L^2$.

### C10.40 Cancellation for a prime-order character on integers

**Plain statement:** For a primitive character of odd prime order and conductor dividing $B$, the sum over any interval in $[1,X]$ is $O_A(X L^{-A})$ for $n^{.10}\le X\le n$ and any fixed $A>0$.

**Proof idea:** Primitivity leaves at most one repeated prime factor, at the character order. Set that component aside when forming a final squarefree factor. Remove the other groups by periodic Cauchy–Schwarz differences, using conjugates for the complex weights. The multiplicative Weil bound counts distinct roots even for those conjugates. Averaging the collisions at the remaining primes gives a power saving before reversing the differences.

### C10.41 Odd orders detect many moving blocks

**Plain statement:** For every character $\chi$ modulo $B$ of order having an odd factor, the primes $n^{.2}<p\le n^{.99}$ with $\chi(p)^{v_p(n!)}\ne1$ have total $\sum(\log p)/p\gg L$, uniformly.

**Proof idea:** Reduce to odd prime order by taking a power. A nonnegative sieve square and C10.40 bound the weighted sum of $1+\Re\chi$ on rough integers near the upper end of the range. If too few blocks changed the character, A7.8 would force positive real means with controlled imaginary parts on every fixed logarithmic prime band. The contributions of primes and products of two primes alone then exceed the sieve bound, including at order three.

### C10.42 Simultaneous generation by the weighted blocks

**Plain statement:** Among $\exp(L^{.74})<p\le n$ there are at least $\exp(L^{.73})$ pairwise disjoint sets of prime indices, each with $p^{v_p(n!)}$ generating the whole unit group modulo $B$.

**Proof idea:** A prime-order character detects a proper subgroup by enlarging it to a maximal one. C10.41 supplies sufficiently many columns for odd order, and A5.29 does so for order two. Greedy generation consumes only $O(LM)$ indices per set. This statement concerns generation as a group, with no restriction on repetitions in a product.

### C10.43 Prescribed orders on the regular model

**Plain statement:** In C10.39 suppose instead that every prime-power divisor of $P$ and each $p\in S$ is at most $(\log i)^2$, $\sum_{p\in S}\log p\le .009(\log i)\log\log i$, and the tested orders are all divisors of an arbitrary integer $2\le K\le4(\log N)^2$. The model retains the same congruence, squarefree sizes, balance and joint bounds.

**Proof idea:** Replace the quotient modulo squares by the quotient modulo $K$-th powers. C10.41 and A5.29 supply generating sets by prime-order characters, now permitting some primes of even valuation. None can involve a block of valuation $K$, since its image is trivial in that quotient. The second generating stage and both balancing reserves still fit, including for odd $K$. The same product distribution and final adjustment complete the construction.

## Every small modulus on the same split

Write $L=\log n$, $M=\log L$, $x=(P_\ast(n)-C)L$ with a sufficiently large absolute $C$, and $B=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$. See [the full proof](../docs/research/2026-12-11-long-modulus.md).

### C10.44 A trigonometric sieve for characters of large order

**Plain statement:** Uniformly for characters modulo $B$ of order at least 8 or of order 3, 5 or 7, there are $\gg n/L$ primes $.6n<p\le.9n$ with $|1-\chi(p)|\ge .01$.

**Proof idea:** A sieve square multiplied by a nonnegative trigonometric polynomial penalizes concentration near one. All its nonconstant frequencies give cancellation by periodic differencing. For odd orders below eight, the conductor is smaller because its primes lie in a fixed progression up to one exception. Truncated inclusion-exclusion handles imprimitive characters on the inner intervals. The remaining constant term alone cannot pay for every prime in the interval.

### C10.45 Unit coverage using a negligible part of the height

**Plain statement:** One can choose $O(L^5)$ distinct primes above $\exp(L^{.74})$ through $n$ whose full factorial blocks cover every unit modulo $B$ by subset products. This allows an arbitrary forbidden set of $O(n/L^3)$ primes in $(n/2,n]$.

**Proof idea:** Use A5.29 below $n/2$ to generate the quotient modulo squares many times. This separates characters of orders 2, 4 and 6. Sample the other primes from one common interval independent of the character and use C10.44 to control the average Fourier coefficients. The sum of their absolute values over nonprincipal characters is less than one for some choice. Every target then occurs.

### C10.46 Preserving a modulus larger than any fixed power

**Plain statement:** For every sufficiently large $n$ and every unit $t\bmod B$, there is a coprime split $ab=n!/4$ with $a$ even, $b-a>1$, $b-a\equiv t\bmod B$, both squarefree parts of logarithm $\gg n$ and $\log(b/a)\le\exp(-L^2/(1000M))$.

**Proof idea:** Reserve the C10.45 primes and extra groups of large primes. In a log bin, requiring equal residues costs a factor of $B$ in the number of products available. The spacing between distinct such products gains the same factor back. With slightly longer products this gives all required logarithmic steps. Choose the exact residue by moving a subset of the first reserve, then adjust the imbalance to a tiny nonzero target without changing it.

### C10.47 Simultaneous congruences at cubic-logarithmic density

**Plain statement:** On the C10.7 regular selection of $\gg(\log X)^3$ indices through $X$, C10.46 holds with arbitrary independently prescribed unit targets while retaining all joint bounds of C10.7.

**Proof idea:** Put the extra reserves outside the original ones. Begin with the existing sign rows before their final coarse balancing. The total log weight changed outside the original reserves is negligible even after summing over the shell, so the joint bounds still hold with the allowed spacing constant. Taking $t=1$ gives actual congruences at every modulus through $x$ on each false split.

## A larger cutoff and many compatible assignments

For the rest of this branch take any fixed $0<c<1/(2\log 2)$ and replace $x$ by $cLM$ in the definition of $B$. The threshold for $n$ may depend on $c$. See [the extensions](../docs/research/2026-12-11-longer-modulus.md).

### C10.48 A variable sieve depth

**Plain statement:** There are fixed $k,\epsilon>0$ depending only on $c$ such that every character modulo $B$ of order at least $k$ or prime order $\ell\ge5$ has $|1-\chi(p)|\ge\epsilon$ at $\gg_c n/L$ primes $.6n<p\le.9n$.

**Proof idea:** In C10.44 the allowable sieve exponent $\sigma$ only has to satisfy $2\tau\log 2<1-2\sigma$ when the conductors have logarithm at most $\tau LM$. For large orders choose a short sieve and a longer trigonometric sum of length $k>1/\sigma$. For the finitely many remaining orders $\ell\ge5$, use a length-five test. The progression restriction on conductor primes gives enough saving to take $\sigma=.22$.

### C10.49 The order-three obstruction and semiprimes

**Plain statement:** For every character of order three modulo $B$, more than $n^{.2}$ primes $p$ in $[n^{.25},n^{.8}]\cup(.6n,.9n]$ satisfy $\chi(p)^{v_p(n!)}\ne1$, even after discarding $O(n/L^3)$ primes above $n/2$.

**Proof idea:** The available sieve exponent $.24$ is too small to settle this by primes alone. Under the opposite hypothesis, A7.8 makes at least two thirds of the primes in the interior bands contribute character one, up to a negligible error. Count products of two such primes between $.6n$ and $.9n$. On normalizing by $.3n/L$, they raise the lower bound from 3 to more than $13/3$, whereas the trigonometric sieve gives at most $25/6+o(1)$.

### C10.50 Corrections outside a fixed positive power

**Plain statement:** For some $\alpha>0$ depending on $c$, the covering blocks of C10.45 can be taken above $n^\alpha$ for this larger $B$, again using $O_c(L^5)$ primes and allowing $O(n/L^3)$ deletions above $n/2$. Consequently C10.47 holds all the way through $cLM$.

**Proof idea:** Use the fixed-parameter inert mass of A5.29 since the second conductor prime is small. This gives many order-two witnesses separated from both ends of the prime range. C10.48–49 supply the odd prime orders and all high orders. Repeating the Fourier argument achieves every unit with total log weight $O_c(L^6 n^{1-\alpha})$. This fits the balancing capacity and joint error terms.

### C10.51 Many false splits with arbitrary prescribed small sides

**Plain statement:** At every sufficiently large $n$, any assignment of all blocks through $n^\alpha$ and any unit target modulo $B$ for either $b-a$ or $\Phi$ admit at least $2^{\pi(n)-O_c(n/L^2)}$ coprime splits. They have $b-a>1$, $0<\log(b/a)\le\exp(-L^2/(1000M))$ and both squarefree parts of logarithm $\gg n$.

**Proof idea:** Take the reserves beyond the prescribed primes. Choose the unreserved primes above $n/L$ freely except for splitting the largest band by cardinality. Two intermediate prime ranges absorb even the worst allowed imbalance. The unit correction and residue-preserving groups then apply without touching the free or prescribed signs. At a fixed prefix the targets for $\Phi$ and $b-a$ differ just by inversions at the primes on side $b$.
