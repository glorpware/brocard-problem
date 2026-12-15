# From the ramified relation to the required depth at two

**Precise link.** See the [proofs and algorithms](../docs/research/2026-12-12-compressed-conics.md) for
PRO-01, PRO-02 and PRO-05. For a squarefree $D>1$, let $G$ be the
narrow class group of the maximal order $\mathcal O$ of $\mathbb Q(\sqrt D)$.
Use $\eta>1$ for the least totally positive unit and
$\delta=\operatorname{sf}(\operatorname{Tr}\eta+2)$ for the unique
nontrivial ramified relation. The order of $\eta$ modulo $p\mathcal O$
has 2-part $2^{\lambda_p}$. Write $B(D)$ for the largest $b$ with
$\eta^{12}\equiv1\bmod 2^b\mathcal O$. In a factorial application take
$D=\operatorname{sf}(n!)$. The count of norm equations below gives
no bound on their individual cost.

### B5.60 One norm equation per independent surviving word at each depth

**Plain statement:** For each $k\ge1$ a basis of generators for the lifts $L_k$ of (2) can be found with $\sum_{j=1}^k(1+r_{2^{j+1}}(G))\le k+v_2(|G|)-r_2(G)$ rational norm equations. Here $r_{2^i}$ counts cyclic factors of the 2-part of order at least $2^i$.

**Proof idea:** Work modulo positive rational scalars on both elements and ideals. A lift pairs a ramified word with a totally positive element whose ideal represents the word modulo $2^j$. A square norm makes the element a double in this quotient by dividing by the positive square root and applying the norm-one identity. Thus the kernel on words at level $j$ is exactly the doubles of the previous lifts, trivial at the first step. The genus of the remaining ideal modulo ramified genera gives the obstruction to one more step. Keep its kernel, including the combinations with old lifts, and solve only for a basis of the projected words. The projected dimension is one plus the dimension of $G[2]\cap 2^jG$ by A6.84. Each cyclic factor of order $2^a$ adds at most $a-1$ solves to the $k$ for the principal relation.

### B5.61 Simultaneous local measurements from a single lift

**Plain statement:** Write $2^s$ for the exponent of the 2-part of $G$. At $k\ge\max(1,s)+R-1$, $R\ge1$, the ratio of any lift with nonidentity word to its conjugate has the image of an odd power of $\eta$, simultaneously in any prescribed finite family of homomorphisms from totally positive norm-one elements to abelian groups of exponent dividing $2^R$.

**Proof idea:** From level $\max(1,s)$ only the word $\delta$ survives besides the identity. Choose $1+\eta$ as its lift at every later step, including that level. By B5.60 the earlier contributions are multiplied by $2^R$ and vanish in the targets. The chosen ratio is $\eta$ and all remaining adjustments are even powers in the image. At a split prime, divide each component by the power of that prime given by its own valuation before taking the quotient. This multiplicative normalization covers denominator primes. Odd powers preserve the order of the 2-part, while full orders can differ even at $D=2,p=7$.

### B5.62 A necessary equality between dyadic depth and the largest odd order

**Plain statement:** At a Brown index $n\ge4$ with $m+\sqrt{n!}=\eta^h$ and $T=\lfloor v_2(n!)/2\rfloor$, one has $B(D)+v_2(h)=T+2$ and $v_2(h)+1=\max_{2<p\le n}\lambda_p$ over primes. In particular $B(D)\ge T+3-\lfloor\log_2(n+1)\rfloor$.

**Proof idea:** A unit congruent to 1 at depth at least two gains exactly $v_2(j)$ digits on raising it to $j$. For $\alpha=m+\sqrt{n!}$, $\alpha^2-1=2\sqrt{n!}\alpha$ has depth $1+T$. Compute the depth of $\alpha^{12}-1$ using both the sixth power of $\alpha^2$ and the $h$-th power of $\eta^{12}$. At an odd prime the solution reduces to a sign times a factor of odd order, and at least one sign is minus by A6.80. This gives the maximum. The 2-part divides one of $p-1,p+1$ at unramified primes and is at most two at the others.

### B5.63 Exact depth threshold for the dyadic row on the true word

**Plain statement:** For every squarefree $D>1$ the class of $\delta$ belongs to $H_D$ in B5.52 exactly when $B(D)$ is at least 4 for even $D$ or $D\equiv3\bmod8$, and at least 5 in all other cases.

**Proof idea:** Cubing puts $\eta^3=x+y\sqrt D$ in the integer order. The trace identity gives $\delta=\operatorname{sf}(2(x+1))$ and $\eta^{12}-1=4xy\sqrt D\thinspace\eta^6$ gives $B=2+v_2(xy)$. For even $x$, a valuation of one forces $D\equiv3\bmod8$ and fails the row. At higher valuations $D\equiv7\bmod8$ and the row requires $8\mid x$. For odd $x$ and $v_2(x^2-1)\ge5$ both possible signs work by B5.52's residue argument. Valuation three forces even $D$ and fails. At valuation four the possible classes are $-5D$ and 5, each allowed exactly at $D\equiv3\bmod8$.

### B5.64 The actual ramified relation must pass at two without any size test

**Plain statement:** At every Brown index $n\ge8$, the actual word $\delta$ passes the row B5.52 whether or not a fourth power has already been excluded.

**Proof idea:** For $j=\lfloor\log_2 n\rfloor\ge4$, $T\ge2^{j-1}-1$ and $v_2(h)\le j$ by B5.62. This gives depth at least five. At 12–14 the bounds are five and two, and at 15 they are five and three with even $D$. At 8–11 the only possible odd prime with order divisible by eight is 7 and it is ramified. Thus $v_2(h)\le1$, and the pairs $(D,T)$ are $(70,3),(70,3),(7,4),(77,4)$. Each meets B5.63. The odd rows through $n$ at level three still require the appropriate exponent bound in B5.16.

### B5.65 Comparing the words, order heights and depths through 736

**Plain statement:** Over $4\le n\le736$ the measured depths range from 3 to 11. Only $4,5,7,11$ meet the equality obtained by eliminating $v_2(h)$ in B5.62.

**Computation:** The two algorithms independently check every word until the first singleton and all 51,873 odd order heights. They share a lattice reduction routine to find witnesses and check the resulting certificates separately. The first uses 4,869 norm solves. At 40 the first singleton is 7511 at level three. At 736 the last word to pass PRO-01's odd rows differs from the true relation. At 727 the true word passes both screens but gives $5+3-1=7$ instead of 362. At 11 the forced upper factor 81 gives $4\cdot81\cdot80\ne11!$, so equality alone fails as a sufficient test.
