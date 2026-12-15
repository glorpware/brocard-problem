# Many false character assignments even at growing orders

## 1. Statement

Let $N=n!/4$ for $n\ge4$. For each prime $p\le n$ put $e_p=v_p(N)$ and $U_p=N/p^{e_p}$. Split $N=ab$ with $a,b$ positive and coprime. A true Brown split has $b=a+1$. The order $H$ test, for any integer $H\ge2$, checks at each $p$ **every multiplicative character of the unit group modulo $p^{e_p}$ whose order divides $H$**. If $p\mid a$ the unit $b$ must have character value one. If $p\mid b$ the unit $-a$ must have character value one. This includes the full dyadic unit group. For every finite unit group, the character of any order dividing $H$ is a product of its prime-power components. Thus this condition is equivalent to passing all tests at each maximal prime power dividing $H$, including every character at that prime-power order and its divisors. A wrong split passing all these tests is a false survivor.

Let $X$ be a large integer. Choose fixed $1/2<\alpha<1$ and $0<u<(1-\alpha)/2$, and write $P=X^\alpha$. Uniformly for each integer $2\le H\le X^u$, there is $\delta>0$ depending only on $\alpha,u$ such that at all but $O(X^{1-\delta})$ integers $X\le n<2X$ one has

$$
\operatorname{card}\lbrace P<p\le2P:H\mid e_p,\ -U_p\in(\mathbb F_p^\times)^H\rbrace
 =(1+O(X^{-\delta}))\frac1H
 \sum_{P<p\le2P}\frac1{\gcd(H,p-1)} .
 \tag{1}
$$

The sum runs over primes. In particular for every fixed $\epsilon>0$ the count is at least $P X^{-\epsilon}/H$ for sufficiently large $X$ at the retained indices. Every nonempty subset of these primes gives a different false survivor by putting their whole prime powers in $b$ and all other blocks in $a$. They are all unbalanced, with $1<b<a$. Thus adding even the inequality $b>a$ defeats this construction.

Consequences include the following.

* Any prescribed $H=H(X)\le X^u$, $H\ge2$, is permitted for fixed $0<u<1/4$ by choosing $\alpha$ appropriately. This goes beyond B6.1 and B6.3 and permits prime powers, composite orders and growing orders in the same argument. The exceptions may depend on $H$.
* For every fixed $0<c<1/4$, at almost every $n$ there are at least $2^{n^{1/4}}$ different wrong assignments **each passing every character test of order at most $c\log n$**. The tests need not have comparable orders.
* For $0<u<1/11$, there is a choice of $\alpha$ giving (1) at almost every index in the interval **simultaneously for all $2\le H\le X^u$**. Each order bound can have its own set of independent choices.

The information is stronger than an average number of free blocks on this band. We allow all prime divisors of $H$, work at individual indices outside an exceptional set, and allow $H$ to grow. Results at fixed $H$ using slower powers of $p$ and estimates of the total mass involve different ranges. The reason for retaining this argument alongside the stronger window method is the simultaneous conclusion for polynomially many values of $H$. The comparison with the approach of N4.50–51 is at the level of method. We do not use their conclusions.

## 2. The two parts of the count

Write $\mathcal P$ for the primes in $(P,2P]$, $D=|\mathcal P|\asymp P/\log P$ by the prime number theorem. Put $d_p=\gcd(H,p-1)$ and $A=D^{-1}\sum_{p\in\mathcal P}1/d_p$. By summing over divisors of $H$,

$$
\sum_{p\in\mathcal P}d_p\le\sum_{d\mid H}d\operatorname{card}\lbrace p\in\mathcal P:d\mid p-1\rbrace
 \ll P\tau(H)=P X^{o(1)}.
$$

Here $H<P$ and the elementary divisor bound follows for each $\epsilon>0$ from $t+1\le q^{\epsilon t}$ at primes $q\ge2^{1/\epsilon}$ and a bounded extra factor for each smaller prime. Cauchy–Schwarz gives $A\ge X^{-o(1)}$, uniformly.

For $n\in I=[X,2X)\cap\mathbb Z$ and $p\in\mathcal P$ one has $e_p=\lfloor n/p\rfloor$ since $p^2>2X$. Write $I_p(n)=\mathbf1_{H\mid\lfloor n/p\rfloor}$, a periodic function modulo $Hp$ which is one on the first $p$ residues. The count divided by $D$ is

$$
F(n)+S(n),\qquad
 F(n)=\frac1D\sum_{p\in\mathcal P}\frac{I_p(n)}{d_p},\qquad
 S(n)=\sum_{p,\chi}w_{p,\chi} f_{p,\chi}(n),
$$

where $\chi$ ranges over nonprincipal characters of $\mathbb F_p^\times$ of order dividing $H$, $w_{p,\chi}=1/(D d_p)$, and

$$
f_{p,\chi}(n)=\mathbf1_I(n)I_p(n)\chi(-U_p).
$$

Take the last function to be zero off $I$. Indeed the field unit group is cyclic and its $H$-th powers are exactly the kernel of a character of order $d_p$. Summing all powers of that character gives the indicator after division by $d_p$. The total nonnegative weight is at most one.

Write $\Vert\cdot\Vert_2$ for the root of the mean square on $I$, and use $X^{o(1)}$ for uniform losses. We will prove

$$
\Vert F-A/H\Vert_2^2\le X^{o(1)}\left(\frac1{HP}+\frac P X +\frac{H^2}{P^2}\right),\quad
 \Vert S\Vert_2^2\le \frac{X^{o(1)}}{H^2}
 \left((H/P)^{1/6}+ H\sqrt{P/X}\right).
 \tag{2}
$$

## 3. Separating the frequencies

For a periodic function modulo $Hp$, use normalized Fourier coefficients at frequencies $a/(Hp)$ modulo one. Call a frequency shared if it belongs to $(1/H)\mathbb Z$. All the other frequencies for $p\in\mathcal P$ are distinct and pairwise separated by at least $1/(4HP^2)$ modulo one, by taking a common denominator. For an exponential sum with these distinct frequencies and coefficients $c_j$,

$$
\left\Vert\sum_j c_j\mathrm e(\theta_j n)\right\Vert_2^2
 \ll (1+HP^2\log X/X)\sum_j|c_j|^2,\qquad \mathrm e(t)=\exp(2\pi i t).
 \tag{3}
$$

To see this expand the square, bound each normalized geometric sum by $\min(1,1/(2X\Vert\theta_i-\theta_j\Vert))$ for $i\ne j$, and use $2|c_i c_j|\le |c_i|^2+|c_j|^2$. The separation bounds the absolute row sums by the displayed factor by summing a harmonic progression.

For $F$, the shared coefficient at zero is $A/H$. At each other shared frequency, the normalized coefficient of one $I_p$ has modulus at most $1/p$, by summing the exponential over $p$ terms modulo $H$. Thus the total absolute contribution of all the latter frequencies is at most $H/P$. On unshared frequencies the sum of squared coefficients after weights is at most $1/(HD)$ by disjointness and Parseval for each $I_p$. Apply (3) to prove the first estimate in (2).

## 4. Differencing on the selected blocks

For $0\le h<J=\lfloor(P/H)^{1/3}\rfloor$ define

$$
C_h(n)=\sum_{p,\chi} w_{p,\chi} f_{p,\chi}(n+h)\overline{f_{p,\chi}(n)} .
$$

We claim

$$
\Vert S\Vert_2^4\le \frac{X^{o(1)}}{H^2}
     \left(\frac{\Vert C_0\Vert_2^2}J+\frac2J\sum_{1\le h<J}\Vert C_h\Vert_2^2\right),
 \qquad \Vert C_0\Vert_2\le X^{o(1)}/H .
 \tag{4}
$$

To retain the factor $H^{-2}$ it is important to use the sparsity of the support before Cauchy–Schwarz. For $X-J\le n<2X$, the number of $p$ for which $I_p(n+t)=1$ at any $0\le t<J$ is $O(P/H)$. Indeed $r=\lfloor(n+t)/p\rfloor$ is of size $\asymp X/P$, with $O(X/(PH))$ possible multiples of $H$, since $X/P\gg H$. For each such $r$, $n/(r+1)<p\le(n+J)/r$ has length $O((P^2+JP)/X)=O(P^2/X)$ and $P^2>X$. Even counting integers suffices. This proves the claim on $C_0$.

For the other assertion write $i,j$ for the two prime-character labels with weights $w_i,w_j$. Express $\Vert S\Vert_2^2$ as the weighted sum over $i,j$, divided by $X$, of the sum over $X-J\le n<2X$ of

$$
J^{-1}\sum_{0\le t<J} f_i(n+t)\overline{f_j(n+t)} .
$$

This uses the extension by zero. The weighted measure of the support in $(i,j,n)$, with the same normalizing factor $1/X$, is at most $O((P/(HD))^2)$ by the preceding count. Apply Cauchy–Schwarz. In the sum of squared moduli expand the two translates. For each pair of translates the weighted sums over $i,j$ give the squared modulus of $C_h$ at the earlier translate, with $h$ the difference in absolute value. Summing over $n$ gives exactly $X\Vert C_h\Vert_2^2$ since both translates must lie in $I$. This proves (4).

For $1\le h<J<p$, two selected indices at distance $h$ must be in the **same** block of length $p$, since $H\ge2$. There is no crossing of a multiple of $p$. On $n,n+h\in I$ the autocorrelation at one label is therefore the periodic function modulo $Hp$ defined by

$$
K_{p,\chi,h}(n)=\mathbf1_{0\le n\bmod Hp<p-h}\space
       \chi\left(\prod_{j=1}^h(n+j)\right).
$$

The character is extended by zero. The test only uses the restriction of characters to units, so two characters with the same restriction there give the same condition. By Parseval the sum of its squared Fourier coefficients is at most $1/H$. Combining the characters at a single $p$ by the triangle inequality and then using (3), the unshared frequencies of their weighted sum over primes have squared norm at most

$$
(1+HP^2\log X/X)/(HD)
$$

up to an absolute constant. Restricting to $n,n+h\in I$ can only decrease this norm.

At a shared frequency $b/H$ a single normalized coefficient is at most

$$
O\left(\frac{h\log P}{H\sqrt P}\right).
 \tag{5}
$$

Indeed on $0\le n<p$ the polynomial character vanishes at the final $h$ arguments. The required complete additive twists at frequencies $a/p$ are $O(h\sqrt p)$ uniformly by the mixed Weil bound in the proof of Theorem 1 of Garaev, Luca and Shparlinski, with the product of $h$ distinct consecutive linear factors. Interpolate the frequency $b/H$ by the finite Fourier expansion modulo $p$ of the sequence $\mathrm e(-bn/H)$ on $0\le n<p$. Its normalized coefficients have absolute sum $O(\log p)$ by the geometric bound $\min(1,1/(2p\Vert b/H-a/p\Vert))$ with the exact-match term bounded by one. This proves (5).

The total weights are at most one. Orthogonality over a full period $H$ and covering $I$ by at most $1+X/H$ such periods bounds the squared norm of the shared contribution by $O(h^2\log^2 P/(HP))$. Thus

$$
\Vert C_h\Vert_2^2\le X^{o(1)}\left(\frac{1+h^2}{HP}+\frac P X\right).
$$

Substituting in (4) and using the stated $J$ gives (2).

## 5. Exceptions, orders and size

Put $\Delta=\min((\alpha-u)/6,(1-\alpha)/2-u)>0$. Both estimates in (2) are at most $H^{-2}X^{-\Delta+o(1)}$ since $4u-2\alpha<0$ and $2\alpha-4u\ge\Delta$ in this range. Indeed $2\alpha-4u\ge1-\alpha-2u$ for $\alpha\ge1/2, u\le(1-\alpha)/2$. The latter displayed comparison need only be used for $\alpha\ge1/2$, and can also be checked by $3\alpha-1-2u\ge4\alpha-2$. Therefore for each $0<\delta<\Delta/3$, Chebyshev at relative tolerance $X^{-\delta}$ bounds the exceptional proportion by $X^{-\Delta+2\delta+o(1)}$. This proves (1). When $7u<\alpha<1-4u$ one has $\Delta>u$, so choosing $\delta$ small allows summation over $H\le X^u$. Such an $\alpha>1/2$ exists for $u<1/11$.

For each selected prime, $p>H$, so the local $H$-th power condition lifts from the field to $p^{e_p}$ by adjusting one digit at a time, since $H$ is invertible there. If $p\mid b$, the quotient $b/p^{e_p}$ is an $H$-th power. Hence $-a=-U_p/(b/p^{e_p})$ is an $H$-th power locally. If $p\mid a$, $b$ itself is an $H$-th power and a unit. Thus every such assignment passes. Their upper factors satisfy

$$
\log b\le \sum_{P<p\le2P}\lfloor n/p\rfloor\log p=O(n)=o(\log N),
$$

so all are wrong for large $n$. The count of nonempty subsets of $r$ good primes is $2^r-1$.

Finally take $H=\operatorname{lcm}(1,\ldots,\lfloor c\log(2X)\rfloor)$. The prime number theorem gives $H=X^{c+o(1)}$. Choose $c<u<1/4$ and $1/2<\alpha<1-2u$. Since $\alpha-u>1/4$, (1) gives more than $X^{1/4+\eta}$ independent choices for some fixed $\eta>0$. Each order at most $c\log n$ divides $H$, proving the asserted simultaneous test failure after summing dyadic intervals.

## Inputs

* M. Z. Garaev, F. Luca and I. E. Shparlinski, [Character sums and congruences with n!](https://arxiv.org/pdf/math/0403422#page=5), Trans. Amer. Math. Soc. 356 (2004), 5089–5102, [DOI](https://doi.org/10.1090/S0002-9947-04-03612-8). Theorem 1, proof on pp. 4–5 of the preprint. Use the complete mixed estimate for $\Psi_{k,m}$ with $k=h,m=0$, an extra constant polynomial phase, $K=h+1\le J<p$, and an arbitrary linear twist.
* [NIST DLMF §27.2(i)](https://dlmf.nist.gov/27.2#E3), prime number theorem. For the least common multiple, $\log \operatorname{lcm}(1,\ldots,t)=\sum_{p^j\le t}\log p\sim t$ follows by partial summation, since powers with $j\ge2$ contribute $O(\sqrt t\log^2 t)$.
