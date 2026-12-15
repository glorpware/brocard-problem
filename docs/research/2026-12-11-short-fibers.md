# Quadratic tests in very short samples

Take integers $X,Z$. Write $L=\log X$, $M=\log L$, and sample uniformly on any $Z$ consecutive integers in $[X,2X)$. Put $R=\log Z$ and use the root mean square on this sample. We may also restrict to one residue class modulo any fixed positive integer, with the implied constants allowed to depend on the modulus. The conclusions apply when $R/M\to\infty$, even if $Z=X^{o(1)}$.

## 1. A uniform local count for a fixed kernel

Write $\operatorname{fr} _ r(a)$ for the integer obtained by reducing each prime exponent modulo $r$ into $[0,r-1]$, with $r\ge2$ an integer. For any positive integer $d$, any $1\le h\le\log Z$ and any $X\ge Z$ sufficiently large with $Z$ large, at most

$$
O(Z^{1-1/64})                                                   \tag{1}
$$

indices in the sample have $\operatorname{fr} _ r((n+1)\cdots(n+h))=d$. The constant is absolute. In particular it need not grow with the size of the product or with $X/Z$.

Each prime dividing $d$ divides some $n+i$ for $1\le i\le h$. A prime $p>Z^{1/8}$ alone restricts the count to at most $h(Z/p+1)$, which suffices. Otherwise consider primes dividing $d$ with $p>h^2$. If their product reaches $Z^{1/8}$, take a subproduct $q$ between $Z^{1/8}$ and $Z^{1/4}$, by stopping when the lower bound is reached. The Chinese remainder theorem allows at most $h^{\omega(q)}\le\sqrt q$ classes of $n$ modulo $q$, giving $O(Z/\sqrt q)$ indices.

In the remaining case let $S$ contain all primes through $h^2$ and all prime divisors of $d$. It has $O(R^2)$ elements. The integer $u=\operatorname{fr} _ r(n+1)$ has prime support in $S$, because any prime $p>h$ occurring in $n+1$ divides none of $n+2,\ldots,n+h$. For $u<Z^{1/8}$ write $n+1=u j^r$. Consecutive such numbers with $u$ fixed are spaced by at least $\sqrt{X}$ in the interval, because $u j^{r-1}\ge\sqrt{u j^r}$. Thus these choices contribute $O(Z^{1/8}(1+Z/\sqrt X))$.

For $u\ge Z^{1/8}$ take a divisor $v$ of $u$ in $[Z^{1/8},Z^{1/4}]$ by multiplying primes with repetition. The count is at most

$$
2Z\sum_{v\ge Z^{1/8},\ p\mid v\Rightarrow p\in S}\frac1v
 \le 2Z^{1-1/32}\prod_{p\in S}(1-p^{-3/4})^{-1}.
$$

The log of the product is $O(\sqrt R)$ just by summing $j^{-3/4}$ for $2\le j\le 1+|S|$. This proves (1).

## 2. Arbitrary sparse prime sets

Fix $0<\alpha<B$ and an integer $m\ge2$. For $X^\alpha\le P\le X^B$ let $\mathcal P\subseteq(P,2P]$ consist of $D_0\ge1$ primes. At each choose any nontrivial unit character $\chi_p$ of order dividing $m$, and any complex $\gamma_p$ on the nonnegative integers of modulus at most one. These choices are fixed before sampling. Write $e_p=v_p(n!/4)$, $U_p=(n!/4)/p^{e_p}$. We claim

$$
\left\Vert\frac{1}{D_0}\sum_{p\in\mathcal P}
            \gamma_p(e_p)\chi_p(-U_p)\right\Vert_2
 \ll_{m,\alpha,B}
 \sqrt{\frac{M+\log(P/D_0)}{R}}.                                \tag{2}
$$

The mean square is trivially at most one. The new features compared with [N4.74](2026-12-11-factorial-unit-law.md) and [N4.78](2026-12-11-cyclotomic-units.md) are the short samples and the normalization by the actual set size. For the entire prime interval and $Z\ge X^\theta$ the bound becomes $O_\theta(\sqrt{M/L})$ for **every** fixed $\theta>0$.

Here are the changes in the proof. Put $B_0=M+\log(P/D_0)$ and $H=\lfloor aR/B_0\rfloor$ with $a>0$ sufficiently small depending on $m,\alpha,B$. We may take $a<\alpha/10$ and suppose $H\ge2$, else use the trivial bound. Thus $D_0\ge P e^{-aR}\ge X^{9\alpha/10}$ and $H\le R$. Separate the exact orders $r\mid m$ and keep $D_0$ in the denominator of each sum. Likewise it suffices to take unit phases $\gamma_p$ by averaging two unit choices.

At distance $1\le h\le H$, for each order $r$, the prime sum of $\chi_p(d)$ over its subset can exceed $D_0/H$ in absolute value for at most

$$
\exp(O_{m,\alpha,B}(h B_0))
$$

positive $r$-th-power-free $d\le(2X)^h$. For $r=2$ use equation (3) of N4.74. With $k=\lceil4h/\alpha\rceil$, the power coefficients have total at most $D_0^k$ and maximum $k!$. Thus the bound there is now $1+O((C k P H^2/D_0)^k)$. For other orders use the same coefficient replacement in equation (2) of [N4.77](2026-12-11-cyclotomic-units.md). There $k=O_{r,\alpha}(h)$, the box volume is $O_r((2P)^k)$, and a large sum must have a class contributing at least $D_0/(H h_K)$ in the notation of that proof. The bound is $O_r((C_r k P H^2/D_0)^k)$ again. In both arguments the choices of moment and box are independent of set size and of the length sampled. Also $\log(kH^2)=O(M)$.

By (1), summing over these kernels and $h\le H$ costs at most $O(Z^{1-1/128})$ pairs if $a$ is sufficiently small. In each block of length $H$ delete both endpoints of all such pairs. The vectors supported on the chosen order, with coordinates $\gamma_p(e_p)\chi_p(-U_p)/\sqrt{D_0}$, then have squared norm at most one and absolute mutual inner products at most $2/H$ by the quotient identity in N4.74 or N4.78. Indeed only $O_\alpha(h)$ crossing primes may spoil the identity, and $H^2=o(D_0)$. As in N4.74 §1.3, the Gram matrix has absolute row sums at most three. Apply the bound to the vector constant $1/\sqrt{D_0}$ on $\mathcal P$. Each block contributes at most three to the sum of squares apart from deletions. The final shorter block is harmless. The deleted fraction is $O(Z^{-1/128})$, so the root mean square is $O(1/\sqrt H)$. This proves (2). Restriction to one fixed progression only changes the bound by a constant by nonnegativity.

## 3. How many test primes are available?

Use $D=\operatorname{sf}(n!)$, and, for $j\ge2$, let $t_j=\omega(f_j)$ count the odd primes $p\le n$ with $p\nmid D$ and $2^j\mid p-(D/p)$, as in [B5.16](2026-12-11-redei.md). Suppose $J=J(X)\ge2$ is an integer with

$$
J(M+J)=o(R).
$$

Then in probability, uniformly over the allowed intervals,

$$
\max_{2\le j\le J}
 \left|2^{j-1}t_j/\pi(n)-(1-\log 2)\right|=o(1).                  \tag{3}
$$

In fact the maximum tends to zero in mean square. Thus for nearly every sampled index there are about $(1-\log2)\pi(n)/4$ primes at level three. This is the size of the set of tests. It gives no lower bound for the number detecting a given ramified vector.

To prove this, a tested prime needs

$$
p\equiv\pm1\bmod 2^j,\quad e_p>0\ \text{even},\quad
 \xi_p=(-U_p/p)=1.
$$

This follows since at even valuations $(U_p/p)=(D/p)$ and $(-1/p)$ distinguishes the two classes. For $p>\sqrt n$, $e_p=\lfloor n/p\rfloor$. For each of the two classes, the number of primes with positive even $e_p$ is uniformly

$$
(1-\log2+o(1))\frac{\pi(n)}{\varphi(2^j)}.                       \tag{4}
$$

Indeed $J=o(\sqrt L)$. Use H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory* (Cambridge University Press, 2006), [DOI](https://doi.org/10.1017/CBO9780511618314), [Corollary 11.20, (11.33)–(11.35)](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/15.0_pp_358_396_Primes_in_arithmetic_progressions_II.pdf#page=24). For powers of two the only possible exceptional terms come from the finitely many primitive real characters of conductor dividing 8, since every odd square is $1\bmod8$ and every such unit is a square modulo each power of two by lifting one bit at a time. Their real zeros are bounded away from 1, so that term is negligible. The estimate applies uniformly for $x\ge X^{1/3}$ here. For fixed $k$ count primes in $(n/(k+1),n/k]$ for positive even $k$, obtaining the normalized term $1/(k(k+1))$. The tail $k>K$ costs $O(1/K)$ after normalization by the same prime bound at $n/K$, with $K$ fixed first. Sum the series over even $k$, which gives $1-\log 2$.

For each $j$, write $2t_j=N_j+S_j$, with $N_j$ the number of primes in both indicated classes with positive even valuation and $S_j$ the sum of $\xi_p$ on these primes before requiring the last sign. Primes $p\le\sqrt X$ cost $o(1)$ after multiplying by $2^{j-1}/\pi(n)$, uniformly in $j$. For the rest take dyadic bands $(P,2P]$ down from $2X$, allowing the last band to extend below $\sqrt X$. Their sizes in the two residue classes together are $\asymp P/(2^j L)$ uniformly by the same theorem. Use (2) with the mask $\gamma_p(e)=\mathbf1_{e>0,\ e\ {\rm even}}$, also removing unwanted primes in the last band by a fixed zero mask. The root mean square of the normalized fluctuation per band is $O((P/X)\sqrt{(M+j)/R})$. Summation by the triangle inequality gives $O(\sqrt{(M+j)/R})$. Summing squares of these bounds for $2\le j\le J$ proves (3). The deterministic errors from (4) and the very small primes were uniform before summation and are taken directly in the maximum.

## 4. A lower obstruction to prefix tests

For any set $S$ of odd primes through $c\sqrt{L M}$ with $c>0$ sufficiently small, in a sample $Z\ge X^\theta$ for a fixed $\theta>0$ put $h=|\lbrace p\in S:p\equiv1,7\bmod8\rbrace|$. Then

$$
\Pr\big(\gcd(f_3,\prod_{p\in S}p)=1\big)=(1+o(1))(3/4)^h.          \tag{5}
$$

Here $c$ may depend on $\theta$. Indeed for the indicated primes the two coordinates in [A7.17](2026-12-11-growing.md), (12), are independent fair bits up to total variation $O(e^{-c_1\sqrt{L/M}})$. Use the left endpoint $Y\in[X,2X)$ as the base there, and exponent $\theta/2$ since $Y^{\theta/2}\le Z\le Y$ eventually. One of the four possibilities makes the prime eligible. Other primes in $S$ are never eligible. By the prime number theorem $h\le (2c+o(1))\sqrt{L/M}$, so for small enough $c$ the absolute error is negligible compared with the displayed probability. Thus every such sample contains indices with no added row through that cutoff, even though [B5.13](2026-12-11-redei.md) gives $\dim W_1\ge1$. This excludes a whole family of proposed absolute prefix bounds. A bound on the ordinal of the first **eligible** prime that rejects a word is a different question.
