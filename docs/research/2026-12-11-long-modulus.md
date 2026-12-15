# False splits satisfying all the small congruences simultaneously

In this argument a split means $ab=n!/4$, $\gcd(a,b)=1$, with $a$ even. We require $b-a>1$, so there is no equality by construction. The same split will satisfy many actual local equations $b-a\equiv1$, as well as very tight balance in the real logarithm. This limits strategies for improving the Brown count that use only this information.

## Statement

Let $L=\log n$, $M=\log L$, $P_\ast=M/(4\log 2)-\frac12\log_2 M+\log_2\log M$. For some absolute $C$, put

$$
x=(P_\ast-C)L,\qquad B=\operatorname{lcm}(1,2,\ldots,\lfloor x\rfloor).
$$

For every sufficiently large $n$, there is a split as above satisfying

$$
\log\operatorname{sf}(a),\log\operatorname{sf}(b)\gg n,\qquad
 0<\log b-\log a\le\exp(-L^2/(1000M)),\qquad b-a\equiv 1\pmod B.     \tag{1}
$$

In the last congruence one may replace $1$ by **any unit** modulo $B$. Even more, on the full regular selection of C10.7 these choices can be made with arbitrary unit targets chosen independently in advance, retaining all its joint bounds, all anchors and all the inequalities (M1), (M2). Thus a set of size $\gg(\log X)^3$ through $X$ survives this combined relaxation.

The argument below uses [A5.29](2026-12-11-localized-cores.md), [§2 of A5.20](2026-12-11-adaptive-cores.md), [C10.7](2026-12-11-regular-signs.md), the elementary finite Fourier and sieve identities of [arithmetic-model](2026-12-11-arithmetic-model.md) and classical results specified below. In particular no condition about prime zeros is needed. The two features are a trigonometric sieve that controls large-order characters directly and a way to make tiny changes in the logarithm while preserving residues even when $B$ exceeds every fixed power of $n$.

## 1. Characters away from the real ones

By the prime number theorem with the error in [sharp-gap (6)](2026-12-11-sharp-gap.md), $\log B=x+o(L)$, also $\log B\le .365LM$ for all large $n$. We claim that if $\chi$ is a character modulo $B$ of order at least 8, or of order 3, 5 or 7, then

$$
\operatorname{card}\lbrace.6n<p\le .9n:\ |1-\chi(p)|\ge .01\rbrace\gg n/L,                 \tag{2}
$$

where $p$ runs over primes, uniformly.

Use $k=8$ in the first case, $k=3$ in the second. For $1\le j<k$ let $\psi$ be the primitive character inducing $\chi^j$, of conductor $q\mid B$. It is nonprincipal. With $k=3$, $q$ is smaller than the general bound. Its local factors have odd prime order $\ell=3,5,7$ whenever nontrivial. Apart from the prime at $\ell$, their primes satisfy $p\equiv1\bmod\ell$ by the order of the group of units. By the prime number theorem in these fixed progressions we have $\log q\le .19LM$ eventually. Here prime powers beyond the first contribute $O(\sqrt x\log x)=o(L)$. One can use the progression formula with exceptional term retained in A. Strömbergsson, [*Analytic Number Theory — Lecture Notes Based on Davenport’s Book*, Theorem 15.1 and (528), pp. 222, 230](https://www2.math.uu.se/~ast10761/analtalt08/www_notes.pdf#page=222), Uppsala University, [fall 2008 edition](https://www2.math.uu.se/~ast10761/analtalt08/analtalt08.html). For a fixed modulus a possible fixed exponent $\beta<1$ contributes $o(x)$.

For $n^{1-2\sigma}\le X\le n$, uniformly on subintervals of $[1,X]$, we have

$$
\sum_{m\in I}\psi(m)\ll_A X L^{-A}\qquad(A>0),                 \tag{3}
$$

using the parameters

$$
(k,\sigma,b)=(8,.15,.65)\quad\text{or}\quad (3,.35,.29).
$$

Here are details of the differencing. For $q\le n^{.02}$ use full periods. Otherwise choose $q_0\mid q$ squarefree and coprime to $q/q_0$ by multiplying primes above $L^{.98}$ occurring to exponent one until $n^{.001}$ is reached. The omitted logarithmic weight is $o(L)$, and $q_0\le n^{.002}$ eventually. Group the remaining full prime powers into $q_1,\ldots,q_s\le n^b$ greedily. Each group except the last has logarithm at least $bL-\log x$. Thus $d=2^s\le L^{.46}$ eventually, since $.19(\log 2)/.29<.46$ and $.365(\log 2)/.65<.46$.

Use independent shifts $h_j q_j$, $1\le h_j\le H=\lfloor n^{.004}\rfloor$, in the periodic Cauchy–Schwarz step [A5.20, (6)](2026-12-11-adaptive-cores.md). Indeed $H q_j\le X$. At step $j$ the current product of translates of local components at $q_j$, possibly conjugated, is periodic modulo $q_j$ and bounded by one. Average the translated sum using this periodicity, apply Cauchy–Schwarz on the union of translates of the remaining interval (span $\le2X+2$), and expand. The diagonal costs $O(1/H)$ after normalization, and each positive shift difference occurs at most $H$ times. For $U_j$ the expected absolute remaining sum divided by $X$ after $j$ steps this gives $U_{j-1}^2\ll H^{-1}+U_j$ by Cauchy–Schwarz also on the earlier choices. Intersections remain intervals.

After all steps, modulo each $p\mid q_0$ there are $d$ translates at the subset sums of the shifts. For distinct translates the complete sum divided by $p$ is bounded by $d/\sqrt p$. The local character has some order $e>1$ by primitivity. It is applied to a monic polynomial with these $d$ distinct roots up to negation, with exponents $1$ or $e-1$ according to conjugation. This is not an $e$-th power. Use the distinct-root version in S. Kim, C. H. Yip and S. Yoo (2024), *Explicit constructions of Diophantine tuples over finite fields*, The Ramanujan Journal 65, 163–172, Lemma 2.1, [DOI](https://doi.org/10.1007/s11139-024-00888-5). For uniform residues modulo $p$ the collision probability is at most $d^2/p$, by varying a single differing bit's shift. The actual density of shift vectors modulo $q_0$ is at most $d$ times uniform, since $q_0\le H$. By the Chinese remainder theorem,

$$
U_s\ll q_0/X+d\prod_{p\mid q_0}(d/\sqrt p+d^2/p)
 \ll q_0/X+d q_0^{-.02}.
$$

Indeed $d\le L^{.46}$ and $p>L^{.98}$. The first term covers the incomplete period. Iteration gives $U_0\ll\exp(-cL/d)$ for some absolute $c>0$, since the exponents on the absolute constants sum geometrically. This proves (3).

Use the sieve square of arithmetic-model (2) for the trivial modulus with $z=n^\sigma$. Thus $G=\sum_{d\le z}\mu^2(d)/\varphi(d)\ge\log z$, $\lambda_1=1$, $|\lambda_d|\le d/\varphi(d)\le 2^{\omega(d)}$ on squarefree support and $\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/G$. Multiply the square by

$$
1+2\sum_{j=1}^{k-1}(1-j/k)\Re\chi^j(m).
$$

On units this equals $|1+\chi(m)+\cdots+\chi(m)^{k-1}|^2/k$, and on nonunits it equals 1. The trigonometric terms involve the imprimitive powers, with value zero on nonunits. For $r=[d,e]$ coprime to $B$ the sum of $\chi^j(m)$ on multiples of $r$ in $(.6n,.9n]$ has absolute value $\ll_A(n/r)L^{-A}$. For $r$ not coprime to $B$ the sum vanishes.

To justify this estimate, in the sum over $t$ with $rt\in(.6n,.9n]$ use the indicator of coprimality with $B$ on $\psi(t)$. Replace it by the alternating sum over squarefree divisors of $B$ with at most $\lfloor M^2\rfloor$ prime factors. The pointwise error is at most the number of such divisors of $t$ of degree $\lfloor M^2\rfloor+1$ by partial binomial summation. Its total is at most

$$
\frac nr\frac{(\sum_{p\le x}1/p)^{\lfloor M^2\rfloor+1}}{(\lfloor M^2\rfloor+1)!}
 \ll_A(n/r)L^{-A},
$$

using even $\sum_{p\le x}1/p\le 1+\log x$. Every divisor used is $\le\exp(O(M^3))=n^{o(1)}$. Estimate (3) holds unchanged for $X\ge n^{1-2\sigma-.003}$, since still $H q_j\le X$ with a power margin. Apply it on each progression by extracting the divisor, and sum reciprocal weights bounded by $\prod_{p\le x}(1+1/p)\le\exp(1+\log x)$, increasing $A$ as necessary. This proves the claimed imprimitive estimate.

The total off-constant terms thus cost $o(n/L)$ since
$\sum_{d,e}|\lambda_d\lambda_e|/[d,e]\le\prod_{p\le z}(1+8/p)\ll L^8$
by elementary Mertens. The constant term costs at most $.3n/(\sigma L)+O(z^2(1+\log z)^2)$ by the square identity, exactly as in arithmetic-model. At a prime with $|1-\chi(p)|<.01$ the sieve square is 1 and the other factor at least $k(1-(k-1)/200)^2>1/\sigma$. Comparing to $(.3+o(1))n/L$ primes proves (2).


## 2. A small supply of blocks reaching every unit

Put $g_p=p^{v_p(n!/4)}\bmod B$ for $p>x$. Reserve at most $O(L^5)$ distinct primes, all above $\exp(L^{.74})$, whose subset products of $g_p$ reach every unit modulo $B$. We may insist on avoiding an arbitrary forbidden set of $O(n/L^3)$ primes in $(.5n,n]$, with no exclusions below it. The onset may depend on the implied constant in the forbidden-set size. The implied constant in the reserved count is absolute for large enough $n$.

Indeed, order two characters have primitive conductors satisfying $T=\log_n q\le P_\ast-C_0$ in [A5.29](2026-12-11-localized-cores.md), choosing $C$ large enough. Estimates (L2) and (L2a) give at least $\exp(L^{.74})$ primes between $\exp(L^{.74})$ and $n/2$ with odd valuation and character value $-1$. This follows also as in arithmetic-model by substituting the upper endpoint for $T$ in (L2a) and dividing (L2) by the maximum individual weight. Greedily choose $\lceil L^3\rceil$ disjoint sets of primes there, each generating $G/G^2$ for $G=(\mathbb Z/B)^\times$. As long as the span is proper there is a nontrivial order two character vanishing on it in additive notation, and each set needs at most $\log_2|G|\ll LM$ columns. Every character of order 2, 4 or 6 is bounded away from 1 on some member of each set, by taking a power to order two.

Choose another $\lceil L^3\rceil$ distinct primes uniformly without replacement from **all** the unexcluded primes in $(.6n,.9n]$, independently of the character being tested. For each character covered by (2) a positive absolute fraction of the available primes remains good, even conditional on any previous selections. On such a prime $v_p(n!/4)=1$ and $|(1+\chi(g_p))/2|\le1-c$ for absolute $c>0$. Thus the expected modulus of the Fourier coefficient of the uniform subset-product distribution is $\ll\exp(-c' L^3)$ for each nontrivial character, including those handled in the preceding paragraph. Here we use $\prod_p |(1+\chi(g_p))/2|$ and conditional expectation successively. Sum over $|G|-1\le\exp(O(LM))$ characters. There is a choice with the sum less than one, giving coverage by finite Fourier inversion as in arithmetic-model. The combined logarithmic weight of all reserved primes is

$$
\ll L^6 n\exp(-L^{.74}).                                         \tag{4}
$$

This follows from $v_p(n!)\le n/(p-1)$.

## 3. Balancing while keeping the residues

Use the construction of C10.7 on $N\le n\le1.01N$, $N=100\cdot4^h$, $D=\log N$, $E=\log D$, $J=\lfloor D/(500E)\rfloor$. For a single unrestricted $n$ we can instead take $N=n$. Only the supply of $\gg N/D$ primes in $(.51N,N]$ and a preliminary balance are needed then. We give that preliminary step below. Apply §2 avoiding both original reserves of C10.7 in this interval. Every prime of the interval has factorial exponent one.

Use yet more disjoint primes in $(.51N,N]$, avoiding the original reserves and §2. Choose groups of two subproducts $R_1>R_2$ with no common factor, congruent modulo $B$, so putting one in each factor gives either sign of $\log(R_1/R_2)$ with unchanged residues. We need the following groups, disjoint also across stages.
* $\lceil N e^{-\sqrt D}\rceil$ groups of magnitude between $e^{-D^{.4}}$ and 1.
* For every $\lambda=1/4,2/4,\ldots,J$, $\lceil N^{2/5}\rceil$ groups of magnitude between $N^{-\lambda}$ and $N^{-\lambda+1/16}$.

To produce a fine group, let $u=\lfloor\lambda+\log_N B\rfloor+1$. From remaining primes form all products of $u$ distinct primes, giving at least

$$
(cN/(Du))^u\ge N^{u-.02}
$$

distinct integers for a fixed $c>0$, since $u\le D/(500E)+O(E)$, $\log u\le E$. There remain $\gg N/D$ primes throughout, since all groups use at most $O(D N e^{-\sqrt D}+D^2 N^{2/5})$. Group the products by residue modulo $B$ and by intervals of length $N^{-\lambda+1/16}$ for their logarithms in $[0,uD]$. Some class has at least $1+N^{u-\lambda}/B$ members, since $N^{u-\lambda}/B\ge1$ and $N^{1/16-.02}/(2uD)\to\infty$. Its extreme products differ by at least $N^{u-\lambda}$, using **spacing by $B$** within a residue class. As each product is $\le N^u$, their logarithms differ by at least $N^{-\lambda}$. Cancel common primes, all units modulo $B$.

For a first-stage group take $u=\lfloor\log_N B\rfloor+2=O(E)$ and logarithmic bins of length 1. Now there are at least $N^u\exp(-O(E^2))$ products, so some class has at least $1+N^u\exp(-D^{.4})/B$ members. Indeed $N^u/B\ge N$ and $D^{.4}$ dominates $E^2$. The same spacing and cancellation give the first kind of group.

Start before the original balancing of C10.7. Outside the original reserves the single sums are $O(N/D^3)$, and each sign has $\gg N$ log weight from $(.51N,N]$ as in arithmetic-model. We may choose the new groups after these signs are fixed. For a single arbitrary $n=N$, use just an original coarse reserve of $\lfloor N/D^3\rfloor$ of the large primes. First split the nonreserved primes in $(.51N,N]$ greedily into two parts to leave imbalance $O(D)$ and secure $\gg N$ on each sign. Omit these primes from the two stages that follow. Put the dyadic block into $a$, choose all remaining blocks at primes at most $N/D^5$ greedily to minimize the absolute imbalance, then choose the remaining nonreserved blocks by the same rule. The first stage leaves $O(N)$ since each weight is $O(N)$. The second stage has total weight $\gg N\log D$ by (M3), and leaves $O(D^6)$. The initial choice in $(.51N,N]$ only removes $O(N)$ weight from the second stage.

Omit the new groups temporarily and put all §2 primes on the $a$ side. The cost is $o(N/D^6)$ by (4) and the counts in §3. Choose arbitrary signs in the original fine reserve, where present. Use the original coarse reserve of weight $\asymp N/D^2$ to bring the imbalance to $O(D)$. Insert the new groups provisionally. At each prime power $p^f\parallel B$, one of the two products $a_0,b_0$ is divisible by $p^f$ since $x\ll L M$, and the other is a unit. To reach a prescribed unit $t$, prescribe the multiplier $U=t/b_0$ if $p\mid a_0$ and $U=-a_0/t$ if $p\mid b_0$, each modulo $p^f$. Move a subset of §2 blocks from $a$ to $b$ with this simultaneous image, giving $b-a\equiv t\bmod B$. Reorienting any group preserves this congruence.

Before counting the groups the residual logarithm is bounded by $O(D)$ plus twice (4). Greedily orient the first-stage groups to put $\log a-\log b$ within 1 of $-N^{-J+1/8}$, possible since $N\exp(-\sqrt D-D^{.4})$ dominates that residual. Use the fine stages greedily toward the same target. Each stage has capacity at least $N^{2/5-\lambda}$, exceeding the previous error bound $N^{-\lambda+1/4+1/16}$, and the last leaves error at most $N^{-J+1/16}$. Consequently $\log b-\log a=(1+o(1))N^{-J+1/8}$, proving (1), including $b-a>1$ by the factorial size. The weight $\gg N$ on each side in the high primes was affected by $o(N)$ only and proves both squarefree lower bounds.

On the regular shells every changed sign outside the original reserves costs in total $o(N/D^6)$ per row at any anchor. Original reserve signs are unrestricted in the pair and higher estimates of C10.7. Even $O(D^2)$ rows combined cost $o(N/D^4)$ extra, so exactly the final comparison in arithmetic-model applies on enlarging the absolute spacing parameter if necessary. This proves the simultaneous statement. Nothing in the construction forces adjacency or passes congruences modulo arbitrary larger prime powers.
