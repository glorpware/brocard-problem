# Odd-order characters on the weighted prime blocks

Sections 1–4 use [A7.8](2026-12-11-growing-digits.md) and the elementary differencing inequality [(6) of A5.20](2026-12-11-adaptive-cores.md). The complete multiplicative character estimate is cited in §2. No lower bound for primes in progressions of the growing moduli is assumed.

## 1. Statement

Let $L=\log n$, $M=\log L$. Let $B$ be an arbitrary modulus with
$$
      \log B\le .01 L M,\qquad p^a\parallel B\ \Longrightarrow\ p^a\le L^2.
$$
For every character $\chi$ modulo $B$ of odd prime order $\ell$, uniformly for all sufficiently large $n$,
$$
 \sum_{\substack{n^{.2}<p\le n^{.99}\\
                  \chi(p)^{v_p(n!)}\ne1}}
                  \frac{\log p}{p}\gg L .                            \tag{1}
$$
In particular $\gg n^{.2}$ distinct primes in that range change this character when their whole factorial block is moved from one factor to the other. The same bound holds for every character of order having an odd factor, by raising to a suitable power.

The analogous assertion for order two is not proved here. But A5.29 gives at least $\exp(L^{.74})$ changing odd-valuation primes above $\exp(L^{.74})$ for each such character. Together these results imply that the residue columns $p^{v_p(n!)}\bmod B$ for $\exp(L^{.74})<p\le n$ admit at least $\exp(L^{.73})$ generating sets disjoint in their prime indices of $(\mathbb Z/B)^\times$. Indeed a proper subgroup lies in a subgroup of prime index, since a maximal proper subgroup of a finite abelian group has simple abelian quotient. A character of this prime order detects elements outside that subgroup. Greedy selection needs at most $\log_2 B=O(LM)$ elements to generate the full group. This argument concerns generation as a group and does not by itself give coverage by products with no repetitions.

## 2. Character sums on ordinary integers

Replace $\chi$ by its inducing primitive character modulo $q\mid B$. This does not change it on the primes in (1). We use the primitive version from now on, including on composite integers. Its order is still $\ell$, with $\ell\le L^2$ since the original character has a nontrivial local component. For every $n^{.10}\le X\le n$ and every subinterval $I$ of $[1,X]$ we claim
$$
                     \sum_{m\in I}\chi(m)\ll_A X L^{-A}              \tag{2}
$$
for any fixed $A>0$.

Here are the changes and details for complex characters in the small-factor argument of A5.20 §2.2, in 2026-12-11-adaptive-cores.md. If $q\le n^{.03}$, use zero mean on complete periods. Otherwise every $p\mid q$ except possibly $p=\ell$ occurs only once, since the kernel of reduction modulo $p$ has prime-power order supported at $p$ and a homomorphism of order dividing $\ell$ kills it for $p\ne\ell$. Set aside the prime power at $\ell$ and all $p\le L^{1/2}$ when choosing a final modulus. Their total log size is $O(\sqrt L M)=o(L)$. From the other primes form a squarefree product $q_0$ by multiplying until $n^{.01}$ is first reached. Then $q_0\le n^{.011}$. Group all remaining prime powers into pairwise coprime factors $q_1,\ldots,q_s\le n^{.07}$ in order, starting a fresh factor before exceeding the cap. Every completed factor except possibly the last exceeds $n^{.06}$. Thus $s\le1+M/6$ and $d=2^s\ll L^{.12}$.

Apply (6) of A5.20 to remove each $q_j$ in turn with independent shifts $1\le h_j\le H=\lfloor n^{.02}\rfloor$. Indeed $H q_j\le X$ and the remaining weight at each step is bounded by one. The removed part is a product of translates of the character component or its conjugate, hence periodic modulo $q_j$. If $U_j$ is the mean absolute value of the remaining sum divided by $X$ after $j$ steps, one has
$$
                 U_{j-1}^2\ll H^{-1}+U_j .
$$
This follows by averaging the translates of the remaining part, extended by zero off its interval, and applying Cauchy–Schwarz on the union of translated intervals of total span $\le 2X+2$. Each nonzero shift difference occurs at most $H$ times. Averaging over previous shifts uses Cauchy–Schwarz again. After all steps the interval is still an interval, and at each $p\mid q_0$ the product involves the $d$ translates by $\sum_j\epsilon_j h_j q_j$ for binary vectors $\epsilon$. The factors are the local character or its conjugate.

If the $d$ translates are distinct modulo $p$, the complete sum divided by $p$ has magnitude at most $d/\sqrt p$. Indeed the product is the character on a monic polynomial with these $d$ distinct roots, each having multiplicity 1 or $\ell-1$ according to conjugation, and it is not an $\ell$-th power. We use the formulation with the number of **distinct** roots in Seoyoung Kim, Chi Hoi Yip and Semin Yoo (2024), [Explicit constructions of Diophantine tuples over finite fields](https://doi.org/10.1007/s11139-024-00888-5), The Ramanujan Journal 65, 163–172, §2.1, Lemma 2.1. Each local component is nontrivial by primitivity, so has order $\ell$.

Under uniform shift residues modulo $p$ the collision probability is at most $d^2/p$, by selecting a differing bit whose coefficient is a unit. The actual probability of any shift vector modulo $q_0$ is at most $2^s/q_0^s=d/q_0^s$, since $q_0\le H$. By the Chinese remainder theorem the average absolute complete sum divided by $q_0$ is therefore bounded above by
$$
         d\prod_{p\mid q_0}(d/\sqrt p+d^2/p)\le d q_0^{-.2}
$$
eventually, since $p>L^{1/2}$ and $d\ll L^{.12}$. The incomplete period costs $O(q_0/X)$. Thus $U_s\ll n^{-.001}$ for large $n$. The recurrence gives $U_0\ll \exp(-c L/d)$ for some absolute $c>0$, by summing the geometric series of exponents of its absolute constants. This proves (2).

## 3. A nonnegative weighted upper bound

Put $y=n^{.2}$, $z=n^{.44}$. Use squarefree sieve divisors $d\le z$ whose prime factors are all at most $y$, including 1. Call this divisor set $\mathcal D$. Write
$$
 G=\sum_{d\in\mathcal D}\frac1{\varphi(d)},\quad
 b_r=\frac{\mu(r)}{\varphi(r)G}\quad(r\in\mathcal D),\quad
 \lambda_d=d\sum_{r\in\mathcal D,\ d\mid r}\mu(r/d)b_r\quad(d\in\mathcal D)
$$
with $\mu$ the Möbius function. Then $\lambda_1=1$, $|\lambda_d|\le d/\varphi(d)\le 2^{\omega(d)}$ by factoring out $\varphi(d)$, and
$$
 \sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
  =\sum_{r\in\mathcal D}\varphi(r)\left(\sum_{d\in\mathcal D,\ r\mid d}\lambda_d/d\right)^2
  =\sum_{r\in\mathcal D}\varphi(r)b_r^2=1/G.
$$
Here $[d,e]$ is least common multiple, and the middle equality uses finite Möbius inversion on the divisor-closed set.

Grouping integers by their radical and extending the prime exponents gives
$$
 \begin{split}
 G&\ge\sum_{m\le z,\ p\mid m\Rightarrow p\le y}1/m\\
  &\ge\log z-\sum_{y<p\le z}\frac{\log(z/p)+O(1)}p\\
  &=(.88-.2-.44\log(2.2)+o(1))L>.332 L
 \end{split}                                                         \tag{3}
$$
for large $n$. Indeed the harmonic sum over multiples of $p$ is the displayed summand. Partial summation from $\sum_{p\le x}(\log p)/p=\log x+O(1)$ gives this asymptotic, and $\log(2.2)<.79$.

Let $\mathcal I=(n^{.98},n^{.99}]$. On positive integers $1+\Re\chi(m)$ is nonnegative. The weight $(\sum_{d\in\mathcal D,\ d\mid m}\lambda_d)^2$ is nonnegative and equal to one for any integer with no prime factor through $y$. It follows that
$$
 \sum_{\substack{m\in\mathcal I\\p\mid m\Rightarrow p>y}}
       \frac{1+\Re\chi(m)}m
 \le \frac{.01 L}{G}+o(1)
 \le .01\cdot 3.02+o(1).                                             \tag{4}
$$
To check the first inequality expand the square. For $r=[d,e]\le n^{.88}$ the untwisted inner sum over multiples of $r$ is $.01L/r+O(n^{-.98})$. The sum of the endpoint errors is $O(n^{-.98} z^2(1+\log z)^2)=o(1)$ since $\sum_{d\le z}\tau(d)\le z(1+\log z)$. For the twisted term factor out $\chi(r)/r$ and use (2) over dyadic pieces on $\mathcal I/r$ and partial summation, costing $O_A(L^{1-A}/r)$. Every inner scale is at least $n^{.10}$. Finally
$$
 \sum_{d,e\in\mathcal D}|\lambda_d\lambda_e|/[d,e]
         \le\prod_{p\le z}(1+8/p)\ll L^8
$$
by the same Mertens estimate. Choose $A$ sufficiently large. This proves (4).

## 4. Primes and semiprimes alone exceed this bound under small failure mass

Suppose (1) fails along a sequence, so the sum there is $o(L)$. On the specified prime range this also gives $o(1)$ in weights $1/p$. Write $t_p=(\log p)/L$. For any fixed nonempty interval $J\subseteq(.2,.99]$ of positive length,
$$
 \sum_{t_p\in J}\frac1p=\int_J\frac{dt}t+o(1),\qquad
 \sum_{\substack{t_p\in J\\\ell\mid v_p(n!)}}\frac1p
        =\frac1\ell\int_J\frac{dt}t+o(1).                             \tag{5}
$$
For the second statement use (1) of A7.8, in 2026-12-11-growing-digits.md, at the nonconstant frequencies $j/\ell$ in the finite Fourier formula for divisibility by $\ell$. The distances are at least $L^{-2}$, and the prime range lies entirely inside its permitted interval. Replacing the A7.8 weights $v_p(n!/4)(\log p)/n$ by $(\log p)/p$ costs $o(1)$ in total variation there by the first-floor error and the higher-power tails. Partial summation then gives (5) uniformly in $\ell$, since the divisibility expansion has coefficient sum one.

On the primes of this interval outside the $o(1)$ failures, $\chi(p)=1$ whenever $\ell$ does not divide the valuation. For $\ell=3$ each other value has real part at least $-1/2$ and imaginary part of magnitude at most $\sqrt3/2$. For $\ell\ge5$ use the bounds $-1$ and 1 instead. Consequently, with $a_J=\int_J dt/t$,
$$
 \Re\sum_{t_p\in J}\frac{\chi(p)}p\ge \tfrac12 a_J-o(1),\qquad
 \left|\Im\sum_{t_p\in J}\frac{\chi(p)}p\right|
                     \le \tfrac{\sqrt3}{6}a_J+o(1).                 \tag{6}
$$
In particular the real part of the product of two such interval sums is at least $(1/4-3/36)a_J a_{J'}-o(1)=a_J a_{J'}/6-o(1)$.

Take only primes and products of two primes in (4), keeping the factor $1+\Re\chi$. Single primes contribute at least $3/2$ times the integral of $dx/x$ on $(.98,.99]$ up to $o(1)$. For products of two primes use (6) on a fixed mesh of rectangles contained in the region $t,u>.2$, $.98<t+u\le.99$. Counting ordered pairs and dividing by two gives a lower bound, including on repeated primes by nonnegativity. First pass to a lower limit on the sequence and then refine the mesh, losing no mass since the region is bounded away from the axes and has polygonal boundary. The combined lower limit is at least
$$
 \begin{split}
 &\frac32\int_{.98}^{.99}\frac{dx}{x}
       +\frac{7}{12}\iint_{\substack{t,u>.2\\ .98<t+u\le.99}}\frac{dt\,du}{tu}\\
 &=\int_{.98}^{.99}\left(\frac32+\frac76\log(x/.2-1)\right)\frac{dx}{x}
    > .01\cdot3.05 .
 \end{split}
$$
Use $x=t+u$ for the identity and $\log(3.9)>4/3$ for the inequality. The two elementary decimal log inequalities here and in (3) follow, for instance, from the exponential series with geometric remainder. This contradicts (4) and proves (1).

## 5. Applying this to false splits

In [the construction with genuine local tests](2026-12-11-arithmetic-model.md) choose $P=B_1$ with $B_1$ a positive integer $\le i^\delta$, and choose a set $S$ of odd primes $\le (\log i)^2$ with $\sum_{p\in S}\log p\le .009(\log i)\log\log i$. For simplicity take $B_1$ with every prime-power divisor at most $(\log i)^2$. Choose any prescribed integer $K$ with $2\le K\le 4(\log N)^2$, per row. Replace the family of character tests on $S$ by **all characters of order dividing $K$**, including odd orders. All the conclusions with this change hold, now allowing even valuations among the first correction primes. Taking $K=\operatorname{lcm}(1,\ldots,\lfloor c\log\log i\rfloor)$ for small enough absolute $c>0$ permits all orders through $c\log\log i$ at once.

Here are the changes. Consider first even $K$. Corrections from real characters stay disjoint from the balancing reserves. If $K$ is small, the reserve interval $(i/(K+1),i/K]$ may approach $N/2$. For even $K\ge2$ its upper endpoint is still below $.51N$ and the interval has length $\gg N/L^4$. Its other estimates are unchanged, as the separation ensures bounded nonzero movement after multiplication by $K$. In the first generating stage replace $G_0/G_0^2$ by $G_0/G_0^K$. For any proper subgroup choose a prime-order character of the quotient detecting a nonmember, by passing to a maximal containing subgroup. It lifts to a character on the units modulo $B_1\prod_{p\in S,\ p\nmid B_1}p$, a modulus satisfying the hypotheses of (1). For order two use A5.29. For odd order use (1), with $n=i$.

For odd order the changing primes may have even valuation, but no prime of valuation exactly $K$ can change a character of order dividing $K$. They are thus disjoint from the balancing reserves, and for large $N$ their upper bound $i^{.99}$ keeps them below the original C10.7 reserves. Their size and supply suffice for the same first greedy selection and weight bound. If a nonprincipal character of $G_0$ has order dividing $K$, it factors through this first quotient, so every first generating set gives a nonidentity value. Otherwise its $K$-th power is nonprincipal and factors through $A$, exactly as before. This proves the amendment for even $K$. For odd $K\ge3$ either restrict to $2K\le4(\log N)^2$ and double, or directly use the original argument with odd $K$ and no first-stage order-two character. In the latter option the second generating stage still needs to avoid the new reserves when selecting real-character pivots. For odd $K\le4 L^2$ those reserves are a subset of primes above $N/(4L^2+1)$, whereas the real-character pivots of bounded conductor exponent in that stage are below $i^{1-c_2 2^{-\delta}}$ by (L2a). Thus either option works in its indicated range.
