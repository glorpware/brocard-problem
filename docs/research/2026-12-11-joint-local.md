# A local law for the real imbalance and all small congruences

## 1. Statement

Here is a quantitative version of two different observations about coprime splits. The high-frequency argument uses products of primes organized by residues and logarithms. It applies also with unit phases given by any one Dirichlet character on the largest primes. The high-frequency estimate here needs neither the logarithmic-phase derivative bound of I4.10 nor cancellation over primes at exponentially large frequencies.

Let $T=n!/4$, $e_p=v_p(T)$, $w_p=e_p\log p$, $L=\log n$, $M=\log L$, and take fixed

$$
0<c<1/(2\log 2),\quad 0<a<1/4,\quad
 x=cLM,\qquad B=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor).
$$

Take a uniform ordered coprime split $uv=T$, i.e. independent fair choices of the side of each block. Let $Z=\log(v/u)$. Let $\mathcal R$ denote either $v-u$ or the multiplicative map $\Phi$ of [A4.3](2026-12-11-assignment-lists.md), both modulo $B$ with the component units identified by the Chinese remainder theorem. Indeed $B\mid T$ for all large $n$. Let $f$ be the everywhere positive bounded continuous density in [I4.4](../../branches/I4-random-coprime-splits.md) for the limit of $Z/n$.

For $h=h_n\to0$, $h\ge\exp(-a L^2/M)$,

$$
\Pr\big(\mathcal R=b,\ |Z/n-z|\le h\big)
   =\frac{2h}{\varphi(B)}\big(f(z)+o(1)\big)                         \tag{1}
$$

uniformly in real $z$ and all $b\in(\mathbb Z/B)^\times$. Strict endpoints are also allowed. With the arithmetic test dropped the factor $1/\varphi(B)$ disappears. This last assertion, also with a bounded number of primes of weight $O(L)$ deleted, strengthens the radius in [I4.10](2026-12-11-interval-search.md).

There is also a result with a growing prescribed prefix. For some fixed $\alpha=\alpha(c)>0$ let $y\to\infty$ with $y\le n^\alpha$ and fix **any** choices at all primes through $y$. Give the remaining coordinates fair independent signs. Write $Z_0$ for the deterministic summands of $Z$ from the prefix, and put $s_y^2=\sum_{p>y}(\log p/(p-1))^2\sim\log y/y$ (sum to infinity). Then

$$
\Pr\big(\mathcal R=b,\ |(Z-Z_0)/(n s_y)-z|\le h\big)
   =\frac{2h}{\varphi(B)}\big((2\pi)^{-1/2}e^{-z^2/2}+o(1)\big),     \tag{2}
$$

with the same uniformity, independent of the choices. Thus a central interval in *residual* height is meant here. These are additive errors inside parentheses.

In particular for the target one in (1), the number of positive $Z$ with $0<Z\le2nh$ is asymptotic to $2^{\pi(n)}\thinspace2h f(0)/\varphi(B)$. This tends to infinity, and all but at most one have $v-u>1$, since $uv=T$ fixes at most one adjacent split. The Brown scale $1/(n\sqrt T)$ lies far below our range.

## 2. A product estimate at high frequencies

Use $\mathcal P=(.6n,.9n]$ on primes, all of exponent one. Fix $a<a'<1/4$. For **any** complex units $\xi_p$ arising as the values on $\mathcal P$ of a common character modulo $B$, including the principal character, we claim that for some $\delta>0$ depending only on $a'$,

$$
\prod_{p\in\mathcal P}\left|\frac{1+\xi_p\exp(2i\tau\log p)}2\right|
 \le\exp(-n^\delta)
 \quad\left(n^{-\delta}\le|\tau|\le\exp(a' L^2/M)\right).            \tag{3}
$$

This remains true on omitting $o(n/L)$ of these primes. In (3) the restriction on $\xi_p$ is important. We need that products of equal residue have equal character values.

Take $\delta>0$ sufficiently small that $4a'+12\delta<1$. Put $D=\min(1,1/(2|\tau|))$ and

$$
u_0=\lfloor\log_n(B/D)\rfloor+2\le a' L/M+O_c(M+1).
$$

Construct $\lfloor n^{1-\delta}\rfloor$ disjoint groups. For each, the available primes in $\mathcal P$ still number $\gg n/L$ since the groups use at most $2u_0$ primes each. Form all products of $u_0$ distinct remaining primes. These give at least

$$
(c_1 n/(u_0 L))^{u_0}\ge n^{u_0-2a'-\delta}
$$

distinct integers for a fixed $c_1>0$, using $\log u_0\le M$ eventually. Sort by residue modulo $B$ and logarithmic bins of width $D$ in $[0,u_0 L]$. Some class contains at least

$$
1+(D/B)n^{u_0-2a'-2\delta}
$$

products. Indeed $2u_0 L=o(n^\delta)$ and $D n^{u_0}/B\ge n$. For the two extremes $R_1>R_2$ in this class, integer spacing by $B$ gives

$$
D n^{-2a'-2\delta}\le\log(R_1/R_2)\le D .
$$

Cancel common primes, and keep the remaining group.

Put $\theta_p=\arg(\xi_p\exp(2i\tau\log p))\in[-\pi,\pi]$. The signed sum of these angles on a group is $2\tau\log(R_1/R_2)\bmod 2\pi$, whose absolute least representative lies between $n^{-2a'-3\delta}$ and 1. Cauchy–Schwarz gives $\sum_{\mathrm{group}}\theta_p^2\ge n^{-4a'-6\delta}/(2u_0)$. Since $|\cos(\theta/2)|\le\exp(-c_2\theta^2)$ there for some absolute $c_2>0$, summing over all groups proves (3). This uses only the prime number theorem for counting available primes and $\log B=O_c(LM)$ for the modulus. The underlying idea is the spacing step in [C10.46](2026-12-11-long-modulus.md).

## 3. Character tests at the lower frequencies

Write $s=1,Z_0=0$ in (1) and $s=s_y$ in (2). Let $Y=(Z-Z_0)/(ns)$. Take $U=\exp(a' L^2/M)$. For a character $\chi$ modulo $B$ put

$$
H_\chi(t)=\mathbb E\big[\chi(\mathcal R)e^{itY}\big],\qquad \tau=t/(ns).
$$

Conditional on the sides at the primes through $x$ and on any prescribed prefix, the other primes are independent. Changing a free block $p>x$ from $u$ to $v$ multiplies the $\Phi$ value by $p^{e_p}$. For the difference map this is true in a component where $u$ vanishes modulo the corresponding prime power of $B$. In the other components the multiplier is its inverse.

For $\Phi$ the conditional character is a constant unit times a product of the values of $\chi(p)^{e_p}$ over the free primes assigned to $v$. For the difference map replace $\chi$ by a character $\psi$ obtained by inverting precisely the local components where the block of that local prime was assigned to $v$. It has the same order as $\chi$. Then the conditional character takes the same product form with $\psi$. In either case

$$
|H_\chi(t)|\le\sup_{\operatorname{ord}\psi=\operatorname{ord}\chi}
 \prod_{p>\max(x,y),\thinspace p\le n}
   \left|\frac{1+\psi(p)^{e_p}\exp(2i\tau w_p)}2\right|,            \tag{4}
$$

where $y=1$ in (1). For $|t|\le U$, $|\tau|\le U$ as $ns\ge1$ eventually. At $|\tau|\ge n^{-\delta}$ apply (3).

For the rest assume $\chi$ is nonprincipal. We use the three supplies from [the proof with the larger modulus](2026-12-11-longer-modulus.md), §§1–3. There exist fixed $k,C_0>0$ and $0<\alpha<.01$ with the following properties.

* Every character of order at least $k$ has $|1-\psi(p)|\ge C_0$ on $\gg_c n/L$ primes in $\mathcal P$.
* For every character of order in $[2,k)$ there are at least $n^{2\alpha}$ primes $p>n^{3\alpha}$ with $|1-\psi(p)^{e_p}|\ge C_0$. Indeed use an order of prime size by taking a power, and shrink $\alpha$ from §3 there so the lower band endpoint exceeds $n^{3\alpha}$. A bounded-order nonidentity root is separated from 1.

When $|\tau|\le n^{-\delta}$ the first set retains half its separation, since $w_p=O(L)$. For bounded orders when $t'=n|\tau|\le n^{2\alpha}$ the second set also retains half its separation since $w_p\le nL/(p-1)$. In the remaining case $n^{2\alpha}\le t'\le n^{1-\delta}$, take primes between $10k t'\log t'$ and $20k t'\log t'$. These lie above $\max(x,y)$ and below $n$. Uniformly for large $n$ the angle $2|\tau|w_p$ lies between $1/(30k)$ and $1/k$, by $n/(2p)\le e_p\le n/(p-1)$. Thus even after multiplication by any root of unity of order below $k$ the phase stays bounded away from 1 by a constant depending on $k$. There are $\gg_c t'$ such primes. Consequently for some $\epsilon>0$

$$
\sup_{\chi\ne1,\ |t|\le U}|H_\chi(t)|\le\exp(-n^\epsilon).         \tag{5}
$$


## 4. The principal character

For the principal character in (1), the characteristic functions converge pointwise by I4.4. With finitely many stated omissions the limit is unchanged since these terms contribute $O(L/n)$. For large $|t|$ through $n^{1-\delta}$ use the primes at $10|t|\log|t|$ to $20|t|\log|t|$ as above with order one. They give an integrable envelope $\exp(-c_3|t|)$ with an absolute $c_3>0$, also with the allowed omissions. At higher frequencies through $U$ use (3).

For (2), partial summation using the prime number theorem gives $s_y^2\sim(\log y)/y$. The Euclidean distance of the free weight vector $(w_p/n) _ {p>y}$ extended by zeros after $n$, from $(\log p/(p-1)) _ {p>y}$, is $O(L/\sqrt n)=o(s_y)$ by (M3) of C10.7 and the convergent tail estimate. The largest normalized entry is $O((\log y)/(y s_y))=o(1)$. Thus for fixed $t$ the cosine product converges to $\exp(-t^2/2)$ by Taylor expansion of $\log\cos$. To bound its tails write $t'=|t|/s_y$. For $t'\le y/(4\log y)$ all arguments are smaller than one in modulus eventually, so we have $\exp(-c_4 t^2)$ as an upper bound. For $y/(4\log y)\le t'\le n^{1-\delta}$ the primes at $10 t'\log t'$ to $20 t'\log t'$ lie above $y$ and give a bound $\exp(-c_5 t')$ as before. After this use (3). These estimates show in either case that $H_1(t)\mathbf 1_{|t|\le U}$ tends to the indicated transform in $L^1$, since $U\exp(-n^\delta)=o(1)$. Here $H_1$ means the principal transform before any additional conditioning in (4).

## 5. Fourier inversion

Use smooth compactly supported majorants and minorants $G$ of the interval indicator on $[-1,1]$ as in I4.10, approximating the integral 2 to arbitrary fixed precision for either endpoint convention. By finite character orthogonality the transform in the inversion of

$$
\frac{\varphi(B)}h\thinspace\mathbb E\big[\mathbf 1_{\mathcal R=b}G((Y-z)/h)\big]
$$

is $\sum_\chi\overline{\chi(b)} H_\chi(t)$ multiplied by $\widehat G(ht)e^{-itz}/(2\pi)$ in the notation of I4.10. On $[-U,U]$ all nonprincipal characters contribute $o(1)$ together by (5), since $\log B=O(LM)$. By §4, Fourier inversion for the limit, and dominated convergence, the principal contribution equals the claimed density at $z$ times $\int G$, with uniform $o(1)$ error. After $U$, using $j$ integrations by parts costs

$$
O_{G,j}\big(B h^{-j} U^{1-j}\big)=o(1)
$$

by choosing a fixed integer $j>a'/(a'-a)$. Let the approximation precision go to zero, using boundedness of both densities. Omitting the arithmetic condition keeps the principal term alone. This proves (1) and (2).
