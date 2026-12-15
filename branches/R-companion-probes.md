# Companion probes and early square differences

**Precise link.** Take $n$ sufficiently large and $m\ge2$ an integer satisfying $n!\mid m^2-1$. Thus every positive Brown root is covered. Write $L=\log n$, $M=\log L$, $A=(m-1)/2$, $B=(m+1)/2$. Bounded height means $\log m\le C_0 nL$ with $C_0$ fixed. A relation is a subset with square product, and nullity is the dimension of this space over the two-element field. The rank equals the number of probes minus this dimension. None of the following forces a nonempty relation at a solution.

## Keeping one coordinate fixed

Fix $C\ge1$, $T=\lfloor Cn\rfloor$ and let $D$ be the smallest power of two greater than $T$. For $2\le x\le T$ consider the entries of this table, working with each column of one row separately. See [the proof with the signed product correction](../docs/research/2026-12-11-fixed-coordinate.md).

| Row $Z$ | Negative | Positive |
|---|---|---|
| $A$ | $B-Ax^2$ | $BD^2-Ax^2$ |
| $B$ | $Bx^2-AD^2$ | $Bx^2-A$ |

### R1.58 Few nonsquares can participate

**Plain statement:** At any height the union of nonsquare positions in all relations of one column of one row has size $O_C(n/L^2)$. In the two families $1-2t(t+1)(m-1)$ and $1+2t(t+1)(m+1)$ on $1\le t\le\lfloor(n-1)/2\rfloor$, every relation consists only of singleton squares, so the negative family is independent.

**Proof idea:** Every prime through $n/3$ sees an even exponent and a square unit. A nonsquare position in a relation can have odd valuations only at shared primes in $(n/3,2T]$. Each such prime divides a bounded number of values within the column. Quadratic reciprocity and R1.52 limit how many small squarefree parts are possible. The others cost order $L^2$ each out of total log weight $O_C(n)$. On the shorter adjacent range, putting $x=2t+1$ makes sharing impossible.

### R1.59 Short relations with a common constant square

**Plain statement:** At bounded height, on each column in row $Z$ there are characters $\chi_p$ of the relation space at primes $p\mid Z$ with $\left|\sum_{p\mid Z}v_p(Z)\log p\thinspace\chi_p(I)\right|\ll\sqrt{k L\log Z}$ for each relation $I$ of size $1\le k\le C_1n/L^2$, with $C_1$ fixed.

**Proof idea:** Write each entry as $d^2+c_x Z$ with the same $d=1$ or $D$. The polynomial approximation of R1.43 can now use denominator $4d^2$ regardless of $k$, allowing a longer truncation. For a negative column multiply the positive product root by $(-1)^{k/2}$ so the local signs multiply correctly even for an odd overlap. The local divisibility of the two integer evaluations then bounds the total weight of each sign class. Omitting the correction fails for the probes at $3,87,2607$ in the first negative column with $m=17$.

### R1.60 A row with very small nullity

**Plain statement:** At bounded height one row has nullity at most $\log_2 L+O_{C,C_0}(1)$ in each of its two columns separately. Consequently one of the two adjacent families in R1.58 meets this bound for all $1\le t<n$. Selecting the row with even $Z$ instead gives $O_{C_0}(M)$ for each column on $2\le x\le n$ or the odd progression $x=2t+1$, $1\le t<n$.

**Proof idea:** Choose the row carrying more weight from primes through a sufficiently large fixed bound. On a short common support, average R1.59 over the subspace killed by the characters at those primes. Only the identity escapes the bias bound, so the subspace has at most order $L$ elements. Apply this first to singleton squares and then use R1.58 for the remaining support. For the dyadic rule use a smaller support budget, grouping the disjoint component basis available on these two ranges. The assertion gives no joint bound on the two columns together.

## Rational shifts

For primitive pairs of integers $1\le v<u\le N$ use $H_\sigma(u,v)=u^2+2\sigma m u v+v^2$, $\sigma=\pm1$. These are $(mv+\sigma u)^2-(m^2-1)v^2$. A prime is private if it divides just one value in the family. The [box and disk proof](../docs/research/2026-12-11-rational-box.md) takes $N\ge\sqrt n$ with $\log\log N=o(L)$.

### R1.61 Few repetitions of a rational squareclass

**Plain statement:** At each sign, a given signed squareclass occurs at most $4N$ times in the box, with no bound on $\log m$ from above.

**Proof idea:** Represent the pairs as edges of a bipartite graph. A short cycle gives a square product with a square leading coefficient as a polynomial of $m$. The expansion at infinity must then agree with an exact polynomial value by the lower bound on $m$. A nonzero residual polynomial with small coefficients rules that out. A graph with more edges than claimed has a nonempty subgraph of minimum degree three, which forces a short cycle by breadth-first expansion.

### R1.62 Private large primes in the whole box

**Plain statement:** All but $O(N^2\log\log N/L)$ signed probes have a private prime above $2N^2$ occurring to odd exponent. For fixed $K\ge1/2$ and $N\le n^K$ the exception bound improves to $O_K(N^2(1+\log(N^2/n))/L^2)$, giving rank $(6/\pi^2)n^2-O(n^2/L)$ at $N=n$.

**Proof idea:** The two roots modulo a shared prime give either equal or reciprocal signed slopes. Determinants bound both the prime and the number of occurrences. At small primes the squareclass is locally a square, which limits the number of possible small conductors by character orthogonality on products of small primes. In polynomial boxes R1.52 strengthens that estimate. Use R1.61 for these small conductors, and bound the others by their cost in log weight.

### R1.63 Exact structure on the disk

**Plain statement:** On $u^2+v^2\le n$, every negative probe and every positive nonsquare has a private odd-valuation prime above $n$. Thus the nullity equals the number of positive squares, at most $\log_2 L+O_{C_0}(1)$ at bounded height, and at most $\log_2 L-\log_2(2\log2)+o(1)$ at Brown height.

**Proof idea:** Cauchy–Schwarz bounds the two possible determinants at a shared prime by $n$. Local squareness of the stripped unit now extends through $n$ because $|u\pm v|\le\sqrt{2n}$. The negative sign rules out a trivial squarefree part by reduction at two. For singleton squares use R1.43 and R1.46 with denominators $u+\epsilon v$, retaining the large dyadic valuation of $m-\epsilon$. Averaging over the singleton space bounds its dimension.

## Both roots at once

Now let $F$ be any positive multiple of $n!$, and put $K=\mathbb Q[X]/(X^2-F-1)$ with $M_0$ the class of $X$. Set $H_a=a^2+2aM_0+1$, $Q_a=(a^2-1)^2-4a^2 F$ for $2\le a<n$. When $F+1=m^2$, being a square in $K$ means being square at both evaluations $m$ and $-m$. See [the paired proof](../docs/research/2026-12-11-paired.md).

### R1.64 A minimum length at both roots

**Plain statement:** Uniformly in $F$, every nonempty relation among the norms $Q_a$ has length at least $(1-o(1))\sqrt n$, and so does every relation among the $H_a$ in $K$. With $\log F\ge C nL$ for fixed $C>0$ the lower bound is $(\sqrt C-o(1))\sqrt n$.

**Proof idea:** Every norm is negative and a norm relation gives a polynomial in $F$ with square leading coefficient. A too-short product forces the square root to equal its polynomial part at infinity. Integrality then prevents any prime above the larger of $\sqrt n$ and the relation length from dividing exactly one offset. This halves the cost of the large denominators in the common multiple. The residual polynomial is nonzero with coefficients too small to vanish at $F$.

### R1.65 Square-root nullity in the quadratic algebra

**Plain statement:** The nullity in $K^\times/K^{\times2}$ is at most $(1+o(1))\sqrt n$, or $(1/\sqrt C+o(1))\sqrt n$ under the extra height assumption in R1.64. For rational norm probes the same bound holds on $a\le n/2$.

**Proof idea:** Keep separate parity equations at the two local roots at split primes. The remaining relevant primes need only a norm equation. All rows have support at most two, and the dyadic unit forces the sign of a norm with even valuations to be positive. The resulting space contains the algebra relations and has a disjoint basis consisting of norm relations. Use R1.64 on this basis. Without separating roots, the norm row at $13$ for $n=12,F=4\cdot12!$ meets four offsets.

### R1.66 Paired probe computations

**Plain statement:** At $F=Qn!$, $4\le n\le13$, $1\le Q\le12$, all 120 norm kernels are trivial. For $14\le n\le100$, $Q=1,2$ every one of the 9,570 offsets has a private odd-valuation witness.

**Evidence.** [Exact replay](../docs/research/2026-12-11-probe-computations.md) by product enumeration versus signed rows, followed by two independent ways to strip possible shared factors. A single positive-root square does not force any simultaneous relation.

## Below the factorial square root

Write $D_t=\operatorname{sf}(F-t^2)$ for $1\le t\le T<\sqrt F$. A relation now concerns the numbers $t^2-F$. These probe the other end of the sequence from the positive offsets near $\sqrt F$.

### R1.67 Full initial rank for every multiple

**Plain statement:** For every fixed $0<c<1/(16\log2)$ and all sufficiently large $n$, the numbers $t^2-F$ for $1\le t\le T=\lfloor c nL^2/M\rfloor$ are independent modulo rational squares, uniformly in positive multiples $F$ of $n!$.

**Proof idea:** The [low-difference proof](../docs/research/2026-12-11-low-differences.md) uses local squares through $n/3$ and the fact that shared primes cannot exceed $2T$. By R1.52 very few $D_t$ on a relation can have small logarithm. Counting prime occurrences in the remaining positions bounds its length by $(8c\log2+o(1))n$. The integer polynomial part of the expansion at infinity, after scaling, forces any relation to have at least $(1/2-o(1))n$ terms. The two bounds conflict.

### R1.68 Low-difference computations

**Plain statement:** At $4\le n\le12$, $1\le Q\le12$, $F=Qn!$, $T=\min(14,\lfloor\sqrt{F-1}\rfloor)$, 12 of 108 inputs have nonempty relations, with maximum nullity three. At $13\le n\le100$, $Q=1,2$, $T=4n$, all 39,776 positions have a private prime of odd valuation.

**Evidence.** [Exact replay](../docs/research/2026-12-11-probe-computations.md) by signed subset products versus binary elimination, followed by prime stripping through $2T$ versus removing common factors with the product of differences. The nonsquare verdict agrees in every case. The two remaining integers need not be equal.

## A determinant across two characteristics

The [gap proof](../docs/research/2026-12-11-hankel-gap.md) treats the missing terms of the expansion itself. R1.69–70 are independent of any factorial identity.

### R1.69 Missing coefficients force repeated residues

**Plain statement:** For $k=2u\ge2$ distinct positive integers $t\le T$, put $P(X)=\prod_t(X-t^2)$ and let $S$ be the polynomial part of its monic square root at infinity. If the first term after $S$ is of order $X^{-r}$, then $1\le r\le u$, and at most $2k/p$ residues among the $t^2$ have odd multiplicity modulo each odd prime $p\le r$.

**Proof idea:** The nonzero polynomial $P-S^2$ has degree $u-r$. The derivative combination $SP'-2S'P$ has degree at most $k-r-1$. Modulo $p$ it is divisible by the greatest common divisor of $P$ and $P'$, of degree at least $k-p$, so it vanishes. At a root of odd multiplicity $e$, the difference between $e$ and twice the multiplicity in $S$ must be a nonzero multiple of $p$. Summing these costs gives the claim.

### R1.70 A Hankel bound for a gap in the expansion

**Plain statement:** With the notation of R1.69, one has $r\ll(kT\log(2k))^{1/3}$ uniformly over the sets.

**Proof idea:** Over the two-element field encode the exponents $T\pm t$ in a single polynomial $A$. For $r/2<p\le r$, reduction modulo $z^p-1$ leaves at most $4k/p$ terms by R1.69. Form a determinant of $A(z^{i+j+1})$ of size about $16k/r$. Its leading term comes from a unique set of largest exponents, yet each sparse reduction forces a high power of $z^p-1$ to divide it. Compare the forced degree from distinct primes to the maximum possible degree. The example $t\in\lbrace1,4,7,8\rbrace$ has $r=2$, so a gap cannot simply be ruled out.

### R1.71 Twice the range at every height

**Plain statement:** R1.67 holds for every fixed $0<c<1/(8\log2)$. More generally if $n\le T\le n^{3/2}$ every nonempty relation of length $k$ satisfies $k\log T\ge\log F-O(k+(kT\log(2k))^{1/3}\log(2T))$.

**Proof idea:** A square product has an integer square root. If this differs from the polynomial part, clear its denominators and use the real tail estimate. If the two agree, the first nonzero remaining coefficient must cancel against all later terms. Its denominator is controlled, and R1.70 says that it must occur soon enough to yield the same main bound. When $\log T\sim L$ the minimum length is now $(1-o(1))n$. Comparing with the same incidence count as R1.67 doubles the range constant.

## What an unusually short relation would imply about zeros

Fix $1/2\le B_0<1$ and $C>1/\pi$. Call a primitive nonprincipal quadratic character exceptional at $n$ if one of its nonreal nontrivial zeros has $0<|\Im\rho|\le C\log\log n$ and $\Re\rho\notin[1-B_0,B_0]$. Put $\kappa=1$ for $B_0=1/2$ and $\kappa=1/(1-B_0)$ otherwise. The [low-zero proof](../docs/research/2026-12-11-hankel-windows.md) gives alternatives. It leaves the possible existence of exceptional characters open.

### R1.72 Removing a bounded number of primes

**Plain statement:** For a nonexceptional character of conductor $q$ with at most a fixed number of primes $p\le n$ giving value $-1$, one has $\log q\ge(\kappa-o(1)) n^{1-B_0}$.

**Proof idea:** In N4.73 fix one of the compactly supported tests before taking the limit. Each omitted negative symbol in its main prime sum costs at most order $(\log n)/\sqrt n$ before the final normalization. This leaves the limiting inequality unchanged. Take the same sequence of fixed tests to recover the constant.

### R1.73 A longer interval or many exceptional conductors

**Plain statement:** For any fixed $0<c<\kappa/(2(1-B_0)(2-B_0))$ put $T=\lfloor c n^{2-B_0}/L\rfloor$. A nonempty low-difference relation through $T$ at any positive multiple of $n!$ forces $\gg_{B_0,c}n^{B_0}\log n$ distinct exceptional conductors $q\equiv7\bmod8$ with $\log q<\kappa n^{1-B_0}$ and every prime divisor in $(n/3,2T]$.

**Proof idea:** By R1.71 the length is at least $(1/(2-B_0)-o(1))n$. Each character attached to $-D_t$ can fail its prime test only at a bounded number of primes dividing $t$. Count the total log weight of the $D_t$ over the relation using at most two residues per prime. This forces order $n$ positions below the threshold of R1.72 with fixed slack. Any prime of one such conductor bounds the number of its repetitions. A common zero of several characters is allowed.

### R1.74 Low-degree vertices at arbitrary multiplier heights

**Plain statement:** For any fixed $0<\epsilon<\kappa/2$ and any single graph of R1.42 at sufficiently large $n$, each $D$ distinct nonsquare vertices in unmarked components of vertex degree below $(\kappa/2-\epsilon)n^{1-B_0}/L$ yield at least $D/2$ distinct exceptional conductors. If no character of a nonsquare vertex in an unmarked component is exceptional, the nullity on nonsquares is at most $(2/\kappa+o(1))$ times the number of offsets times $L/n^{1-B_0}$.

**Proof idea:** At an offset $a$ the possible small negative symbols occur only at the boundedly many large prime divisors of $a^2-1$. Each prime of the squarefree part of the probe divides $ab-1$ for some neighbor $b$, so its log size is budgeted by twice the degree times $L$. R1.72 forces an exception below the degree threshold. Each conductor occurs at most twice by the shared-prime property. Without exceptions, count disjoint components before letting $\epsilon$ decrease to zero.

[Amplification by taking products](../docs/research/2026-12-11-more-exceptions.md). Keep $B_0,C,\kappa$ as in R1.72 and fix $c$ in the range of R1.73. The alternatives below are unconditional. Exceptional refers only to the nonreal zeros in the stated height and real-part window.

### R1.75 Products of a low-difference relation

**Plain statement:** For $T\ge n$ and a positive integer $h$ with $hT\le c n^{2-B_0}/L$, a nonempty square product of distinct $t^2-F$, $1\le t\le T$, at any positive multiple $F$ of $n!$ forces at least $\binom{\lfloor b n\rfloor}{h}$ distinct exceptional conductors for some $b=b(B_0,c)>0$. They satisfy $q\equiv(-1)^h\bmod8$, $\log q<\kappa n^{1-B_0}$ and have all prime factors in $(n/3,2T]$. For $T=\lfloor n^{1+\alpha}\rfloor$, $0<\alpha<1-B_0$, the bound reaches $\exp(\Omega(n^{1-B_0-\alpha}))$.

**Proof idea:** R1.72 still holds with $o(n/L)$ bad primes by the same normalized error estimate. The incidence argument leaves a positive fraction of $n$ positions with log conductor below the threshold divided by $h$, with fixed slack. Products of $h$ of their characters have at most $h$ possible bad primes through $n$. Two equal conductors would give a nonempty relation of length at most $2h$, contradicting R1.71. The linear bound at $h=1$ strengthens R1.73.

### R1.76 Products of vertices from unmarked components

**Plain statement:** Take $s$ distinct nonsquare vertices as in R1.74, omitting at least one vertex of every unmarked component. If their degree sum is at most $(\kappa-\epsilon)n^{1-B_0}/(2L)$ for fixed $0<\epsilon<\kappa$, there are at least $2^s-1$ distinct exceptional conductors $q\equiv1\bmod8$ with $\log q<\kappa n^{1-B_0}$.

**Proof idea:** The selected vertices are independent because a relation has to be a union of whole components. Their degree sum bounds the logarithm of every product conductor. Each vertex loses only boundedly many prime tests, so R1.75's estimate with the extended allowance applies. Every nonempty subset gives a different conductor. Their exceptional zeros need not be distinct.
