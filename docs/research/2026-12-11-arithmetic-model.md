# A regular cubic-logarithmic model with genuine local arithmetic tests

This uses [the regular model C10.7](2026-12-11-regular-signs.md) and [the lower bound A5.29](2026-12-11-localized-cores.md). The needed sieve bound is proved below.

## Scope

Retain the shells, regular spacing, factorial weights, sign convention at $2$, and all the conclusions (M1), (M2) and finite joint-sign inequalities of C10.7. Thus there are $\gg(\log X)^3$ selected indices through $X$. Interpret the sign $+1$ on a prime block as putting the entire block in $a_i$, and $-1$ as putting it in $b_i$. Then $a_i b_i=i!/4$, $\gcd(a_i,b_i)=1$.

There are absolute $\delta>0$ and $C>0$ such that at **every** selected index $i$ we may prescribe, before choosing signs, both of the following, separately for every row.

* An arbitrary positive integer $P=P_i\le i^\delta$.
* Any set $S=S_i$ of odd primes at most $i$ with
$$
 \sum_{p\in S}\log p\le (P_*(i)-C)\log i,\qquad
 P_*(i)=\frac{\log\log i}{4\log 2}
  -\tfrac12\log_2\log\log i+\log_2\log\log\log i .
$$

Simultaneously with all the C10.7 conclusions, the splits may be chosen to satisfy
$$
 \begin{split}
 b_i-a_i&>1,\qquad b_i-a_i\equiv1\pmod P,\\
 \log\operatorname{sf}(a_i),\ \log\operatorname{sf}(b_i)&\gg i,       \tag{1}\\
 \chi(b_i)&=1\quad(p\mid a_i),\qquad
 \chi(-a_i)=1\quad(p\mid b_i) \qquad(p\in S).
 \end{split}
$$
In the last line take every character modulo $p$ of 2-power order at most $(\log i)^2$. These are genuine single-prime tests, including the quadratic tests of B5. The squarefree parts are taken modulo squares.

In particular $S$ can contain all odd primes through $c\log i\log\log i$ for any fixed $c<1/(4\log 2)$ by the prime number theorem, with onset depending on the fixed $c$. Then all characters of 2-power order there are included. Also $P$ can be $\operatorname{lcm}(1,\ldots,\lfloor c'\log i\rfloor)$ for small enough fixed $c'>0$, since the logarithm of this least common multiple is $O(c'\log i)$ by the elementary prime estimate of C10.7 and the negligible prime powers. The quantifiers are important. Different prescriptions may give different splits. We do not obtain all quadratic rows up to $i$ or equality $b_i-a_i=1$.

## A sieve bound for the odd order part

Write $N=100\cdot4^h$, $L=\log N$, $M=\log L$, so $N\le i\le1.01N$. For an interval of length $D$ lying above $z=N^{2/5}$ and a reduced residue class modulo $P$, the number of primes in that class and interval is at most
$$
 \frac{D}{\varphi(P)\log z}+O(z^2(1+\log z)^2).                       \tag{2}
$$
For a proof put
$$
 G=\sum_{m\le z,\ (m,P)=1}\frac{\mu(m)^2}{\varphi(m)},\qquad
 y_m=\frac{\mu(m)}{\varphi(m)G}\quad(m\le z,\ (m,P)=1)
$$
and zero otherwise, where $\mu$ is the Möbius function. Define $\lambda_d=d\sum_{d\mid m}\mu(m/d)y_m$, summing over multiples. Then $\lambda_1=1$ and the support is squarefree $d\le z$ coprime to $P$. For such $d$, $|\lambda_d|\le d/\varphi(d)$ by factoring out $\varphi(d)$ and bounding the remaining sum by $G$. Consequently $\sum_d|\lambda_d|\le\sum_{d\le z}\tau(d)\le z(1+\log z)$, where $\tau$ counts divisors. Majorize the prime indicator by $(\sum_{d\mid n}\lambda_d)^2$. Summing over the interval in the prescribed residue class gives the error in (2) and main term $D/P$ times
$$
 \sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
   =\sum_r\varphi(r)\left(\sum_{r\mid d}\lambda_d/d\right)^2
   =\sum_r\varphi(r)y_r^2=1/G.
$$
Here $[d,e]$ denotes least common multiple, and the middle identity is finite Möbius inversion. Finally $G\ge\sum_{m\le z,(m,P)=1}1/m$ by grouping the latter sum according to the product of distinct prime factors and extending their exponents to infinity. The latter sum is at least $(\varphi(P)/P)\sum_{m\le z}1/m$ by separating factors supported at primes of $P$. This proves (2).

Take $\delta<10^{-3}$. In $(.51N,N]$, the primes contained in any subgroup of $(\mathbb Z/P)^\times$ of index at least three number at most
$$
 \frac{.49N}{3\log z}+O(P z^2(1+\log z)^2).
$$
By the prime number theorem with the [error quoted in sharp-gap (6)](2026-12-11-sharp-gap.md) this leaves $\gg N/L$ primes outside the subgroup, uniformly. The same sieve bound will also ensure separated pairs in a shorter interval.

## The available correction primes

Suppress the row subscript $i$ and put $v_r=v_r(i!/4)$. Let $K$ be the smallest power of two at least $2L^2$, so $2L^2\le K<4L^2$. Ignore primes of $S$ dividing $P$ in the following group, because the exact congruence will handle them. Put
$$
 A=(\mathbb Z/P)^\times,\qquad
 F=\prod_{p\in S,\ p\nmid P}
       (\mathbb Z/p)^\times/\big((\mathbb Z/p)^\times\big)^K,\qquad
 G_0=A\times F .
$$
For $P=1$ take $A$ trivial. For a prime $r\le i$ outside $S$ and not dividing $P$, let $g_r$ be the image of $r^{v_r}$ in $G_0$. These are precisely the changes to the unit factors of the upper product when a block is moved from lower to upper. We have $\log|G_0|=O(LM)$ and $F$ has exponent dividing $K$.

We construct a set of distinct correction primes $r$ of odd valuation, disjoint from the original C10.7 coarse and fine reserves in $(.51N,N]$. We also exclude all primes in $S$ and those dividing $P$, a total of $O(LM)$ exclusions. Its elements will satisfy
$$
   \sum_{\text{correction }r} v_r\log r\ll N/L^{20},                 \tag{3}
$$
and every element of $G_0$ will be a product of some subset of the $g_r$ on this set.

First, each nontrivial homomorphism from $G_0/G_0^2$ to $\{\pm1\}$ lifts to a nonprincipal real character modulo $P\prod_{p\in S,\ p\nmid P}p$ by the Chinese remainder theorem. The primitive character inducing it has conductor dividing this modulus, since one can take a smallest divisor through which the character factors. Its conductor primes are all at most $i$. For $C$ large enough the conductor bound of A5.29 holds, since the base-$i$ logarithm of the modulus is at most $P_*(i)-C+\delta$. Thus after the exclusions there are at least $\exp(L^{.74})$ primes $r\ge\exp(L^{.74})$ of odd valuation with this homomorphism taking value $-1$ on $g_r$. Indeed in (L2a) of localized-cores, for $0\le T\le P_*(i)-C_0$ the lower endpoint is at least $\exp(c_1 L^{3/4})$ for an absolute $c_1>0$, by substitution at the upper endpoint and eventual monotonicity. The lower bound (L2) for the weighted sum on that band is at least $L^{3/4-o(1)}$. Divide by the maximum individual weight. The upper endpoint is $o(N)$ uniformly since $2^{-T} L\to\infty$ uniformly there, so neither original reserve interferes.

Choose $\lceil L^8\rceil$ pairwise disjoint sets of these available odd-valuation primes, each generating $G_0/G_0^2$ under the map $r\mapsto g_r\bmod G_0^2$. This is possible greedily. A proper subspace of the elementary abelian group is detected by some nontrivial homomorphism as above, and one generating set needs at most $\log_2|G_0|=O(LM)$ elements by successive enlargement. The zero space needs none.

Next consider the projection to $A$. There exists an absolute $a\in(0,1/100)$ such that for every proper subgroup of $A$ there are $\gg N^{3a}$ available primes $r\ge N^{4a}$ of odd valuation whose images lie outside this subgroup. If its index is two use A5.29 as above with the smaller conductor bound $T\le\delta\le1$. In this case the two endpoints have exponents bounded away from zero and one respectively, by absolute constants, so choosing $a$ small enough works. If the index is at least three, use (2) and the prime supply right after it. These primes have $v_r=1$ because $i\le1.01N$, and the original reserves use $o(N/L)$ primes. All the previous choices for the elementary abelian quotient use only polynomially many in $L$.

Fix $\delta>0$ sufficiently small that $\delta<10^{-3}$ and $5\delta<a$. Greedily choose $\lceil N^{5\delta}\rceil$ further pairwise disjoint sets, each generating $A$ under the projection, using only these primes $r\ge N^{4a}$. Each set needs at most $\log_2|A|=O(L)$ primes. Across both stages (3) follows from $v_r\log r\le 2i L/(r-1)$ for large $N$ and the indicated sizes and counts.

To see subset coverage, include each correction prime independently with probability $1/2$. For any nonprincipal character $\chi$ on $G_0$ the Fourier coefficient of the product distribution is $\prod_r(1+\chi(g_r))/2$, where the factor $1/2$ occurs separately for each $r$. If $\chi$ has order $q$ then each nonidentity value costs a factor at most $\cos(\pi/q)\le\exp(-2/q^2)$ in modulus.

* If $q\mid K$, then $\chi^{q/2}$ is a nontrivial real character and each elementary abelian generating set includes a nonidentity value. Thus the product coefficient is at most $\exp(-L^4/8)$ in modulus.
* Otherwise $\chi^K$ is nonprincipal and factors through $A$. Each generating set of the second kind supplies a nonidentity value. Since $q\le PK\le N^{2\delta}$ eventually, the coefficient is at most $\exp(-2 N^\delta)$.

As $\log|G_0|=O(LM)$ the sum of these absolute values is $o(1)$, giving strictly positive probability at every element by finite Fourier inversion. For completeness, on any finite abelian group, a character on a subgroup extends across one extra generator $x$ by choosing an $m$-th root of its value on $x^m$, with $m$ the order modulo the subgroup. These $m$ choices are precisely the extensions to the enlarged group. It follows by induction that the character count equals the group order and that any nonidentity element is detected by a character, by first prescribing the latter on the cyclic subgroup it generates. Multiplication by that character permutes all characters, giving a vanishing sum at the nonidentity element. This proves the inversion assertion here.

## Two forms of balancing that preserve the residues

For the row $i$ use a separate reserve from primes
$$
                  i/(K+1)<r\le i/K .
$$
They all have $v_r=K$ since $r>\sqrt i$. Thus they are disjoint from the correction sets and the original reserves, and have trivial images in $F$. Exclude primes in $S$ and dividing $P$. Write $D_0=i/(K(K+1))$ for the interval length. By the prime number theorem with arbitrary log power error as in sharp-gap (6), the available primes number $(1+o(1))D_0/L\gg N/L^5$.

Choose $\lfloor N/L^9\rfloor$ disjoint pairs of primes in this interval, equal modulo $P$ and separated by at least $D_0/100$. Such pairs are plentiful. In a maximal pairing all unmatched primes in each residue class lie in an interval of length at most $D_0/100$. Apply (2) on one such interval per class, extending by one at either end if necessary. The unmatched count is at most $D_0/(100\log z)+O(Pz^2(1+\log z)^2+1)$, leaving $\gg D_0/L$ pairs. Place one member on either side. Each orientation has the same local residue effects and its signed logarithmic contribution is of the form $\pm K\log(r/s)$ for $r>s$. The magnitude is bounded above and below by fixed positive constants, using the specified separation and the ratio of the endpoints.

For finer adjustments let $J=\lfloor L/(500M)\rfloor$. For each $\lambda=1/4,2/4,\ldots,J$ choose $\lceil N^{2/5}\rceil$ mutually disjoint groups of further primes in the same interval. In each group the two subproducts $R_1,R_2$ of the underlying primes are equal modulo $P$ and
$$
                N^{-\lambda}\le\log(R_1/R_2)\le N^{-\lambda+1/16}.
$$
Indeed set $u=\lfloor\lambda\rfloor+1$. As in C10.7 there remain $\gg N/L^5$ primes even after the earlier choices, since the fine groups use $O(L^2 N^{2/5})$ primes. There are at least
$$
        (c_0 N/(u L^5))^u\ge N^{u-.02}
$$
distinct products of $u$ such primes for an absolute $c_0>0$ and large $N$, uniformly for $u\le J+1$. Sort them by residue modulo $P$ and by intervals of log length $N^{-\lambda+1/16}$ in $[0,uL]$. Some class contains at least
$$
        N^{u-\lambda+1/16-.02}/(2uLP)\ge 1+N^{u-\lambda}
$$
products by the choice of $\delta$. Its extreme products differ by at least $N^{u-\lambda}$ as integers and are at most $N^u$, giving the required logarithmic gap. Cancel common factors, which are units modulo $P$, and use the remaining primes as the next group. Placing one subproduct on each side with exponent $K$ gives either sign of $K\log(R_1/R_2)$ with unchanged local residue effects.

These two forms of balancing affect an arbitrary anchored sign product by at most twice their combined row weight for a change on one row, since the anchor is no larger than the row. The total row weight of these reserves is $O(N/L^6)$, as each prime costs $O(K L)$. Different rows may use different reserves.

## Assembling the rows

Start with C10.7 at the stage just before its original coarse and fine balancing, where all other signs are fixed, row singles excluding these reserves are $O(N/L^3)$, pairs are $O_\eta(Nd/L)$ and higher products are $O(N\sqrt{kd})$ with allowance for the original reserves. Here $d$ is the span of row numbers. We may also assume for each row the primes in $(.51N,N]$ outside the original reserves put $\gg N$ log weight on each side. Indeed their signs in C10.7 are independent and fair, the total log weight there is $\gg N$, and the same elementary concentration estimate there allows the additional single tests with failure probability $o(1)$ over $O(L^2)$ rows.

Make the following changes on each row independently, leaving the dyadic sign fixed.

1. Set aside the two balancing reserves of the preceding section, temporarily omitting them from the signed sum. Put all correction primes on the lower side. The cost of these changes is $O(N/L^6)$ by the reserve weight and (3). Assign the original fine reserve signs arbitrarily. Its weight is $O(L^3 N^{2/5})$. The original coarse reserve now reduces the remaining signed sum to $O(L)$ by the same greedy argument as C10.7, since its total weight is $\asymp N/L^2$. At this point any tested prime in $S$ and any prime of $P$ has its side fixed. None of these primes belongs to the correction sets or to the two balancing reserves.
2. Insert provisional orientations for all pairs and groups in the two balancing reserves, yielding a split $a_0,b_0$ with all correction primes still lower. Moving a subset of those primes to the upper factor multiplies it by a product with some image $U$ in $G_0$, and divides the lower factor by the same product. At $p^f\parallel P$ we have $p^f\mid i!/4$ eventually, uniformly since $P\le i^\delta$. If $p\mid a_0$ prescribe $U\equiv b_0^{-1}\pmod{p^f}$. If $p\mid b_0$ prescribe $U\equiv -a_0\pmod{p^f}$. These unit prescriptions combine in $A$ and ensure $b_i-a_i\equiv1\pmod P$. For $p\in S$ not dividing $P$ make the same prescriptions in the corresponding quotient in $F$, reducing modulo $p$. This gives the asserted character identities because every character of order dividing $K$ is trivial on $K$-th powers. By the subset coverage argument a single choice realizes all prescriptions simultaneously. Every later reorientation of the two balancing reserves preserves both unit products in all tested components.
3. Once again compute the signed logarithmic sum omitting the two balancing reserves. Its magnitude is $O(L+N/L^{20})$ by (3). Use the separated pairs greedily toward the negative target $-N^{-J+1/8}$. Their total available movement $\gg N/L^9$ suffices to leave a bounded error. Use each stage of fine groups greedily in increasing order of $\lambda$. The first stage gives movement at least $K N^{2/5-1/4}$, and each later stage gives at least $K N^{2/5-\lambda}$, exceeding the preceding error $K N^{-\lambda+1/4+1/16}$. The final error is at most $K N^{-J+1/16}=o(N^{-J+1/8})$. Thus $\log a_i-\log b_i=-(1+o(1))N^{-J+1/8}$. This implies the first part of (M1), and $b_i-a_i>1$ eventually by $a_i b_i=i!/4$ and $\log(i!)\asymp i\log i$.

For the other estimates compare to the original C10.7 construction with arbitrary orientations on its own reserves, which that proof permits in the pair and higher-product estimates. Each changed row outside those original reserves costs $O(N/L^6)$ at every anchor by monotonicity of the weights. For any one shell product, even the sum of this cost over all $O(L^2)$ rows is $O(N/L^4)$. This is absorbed by the C10.7 pair and higher-product bounds with absolute slack, taking the spacing constant sufficiently large as in its final comparison. Its treatment of other anchors and different shells is unchanged. The retained large prime supply on each side costs at most $o(N)$ in changes from any reserves and corrections. Its primes have valuation one, proving the squarefree bounds in (1). Thus this model lies outside the small-label case on both sides.

No rank assumption on the full B5 matrix is used. Conversely, satisfying a nearly complete independent subsystem would not by itself ensure that almost every prime test holds, since a single discarded independent equation can enter many dependent equations. The conclusion above concerns only the actual single-prime tests specified in (1).
