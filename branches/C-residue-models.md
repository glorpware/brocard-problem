# False splits that satisfy genuine congruences

**Precise link.** A solution at $i\ge4$ requires $a_i b_i=i!/4$, $\gcd(a_i,b_i)=1$ and $b_i-a_i=1$. The constructions here always give $b_i-a_i>1$. They preserve the real logarithmic balance and the joint inequalities of [C10.7](C-signs-and-approximation.md) and now require actual prime power blocks to pass specified local tests. Thus all these conditions combined still permit $\gg(\log X)^3$ indices through $X$. Every assertion is for sufficiently large indices.

## Independent choices of the modulus and character rows

Use the selected indices of C10.7 in shells $N\le i\le1.01N$, $N=100\cdot4^h$, $L=\log N$ and $M=\log L$. Let $P_*(i)$ be the prime-profile threshold of [A5.29](A-prime-profile.md). At each row prescribe an arbitrary positive modulus $P\le i^\delta$ and a set $S$ of odd primes through $i$ with $\sum_{p\in S}\log p\le(P_*(i)-C)\log i$. Here $\delta>0$ is an absolute small constant and $C$ an absolute large one. See [the full construction](../docs/research/2026-12-11-arithmetic-model.md).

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
