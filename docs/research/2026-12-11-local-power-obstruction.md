# A conditional lower bound on the number of primes needed to evade the global power condition

The only conjectural input is A8.84, the Dedekind generalized Riemann hypothesis for every number field. This is used as an explicit hypothesis, with no reliance on a proof announcement.

## Statement

Assume A8.84. Let $n\ge e^{40}$ be an integer and $N=n!/4=ab$ a split into positive coprime integers. Use $e_p(n)=v_p(N)$. A unit passes a character test when the character takes the value one on it. For a prime power $2\le m\le(\log n)^2$ put

$$
R_m(v)=\prod_{\substack{p\mid v\cr m\nmid v_p(v)}}p.
$$

Assume that for every prime $q\mid a$ the unit $b$ passes every character of order dividing $m$ modulo $q^{v_q(N)}$. Then one of the following holds.

* $b=z^m$ for some positive integer $z$.
* $m$ is a power of two, $m\ge8$, and $b=2^{m/2}z^m$ for some positive integer $z$.
* $\displaystyle\log R_m(b)\ge\frac{\sqrt n}{50\varphi(m)}$.

The second case genuinely passes the stated tests at primes of $a$. If $-a$ passes every quadratic test at primes of $b$, then

$$
\log R_2(a)\ge\sqrt n/50.                                             \tag{1}
$$

The bound (1) uses only the quadratic tests on $-a$. In particular it bounds the logarithm of the squarefree part of $a$, regardless of how many prime factors occur to even powers.

For $t=\lfloor c\log n\rfloor$, $c>0$ fixed, set $H=\operatorname{lcm}(1,\ldots,t)$. Every split passing all tests of orders at most $t$ at both sides satisfies (1) for sufficiently large $n$. On the $b$ side, either $b=z^H$ or $b=2^{H/2}z^H$ or

$$
\sum_{\substack{p\mid b\cr H\nmid v_p(b)}}\log p\ \ge\ \frac{\sqrt n}{50t}. \tag{2}
$$

If $c>1/2$, for almost all $n$ only (2) is available when $b>1$. Thus such a survivor, if it exists, needs at least $\sqrt n/(50t\log n)$ primes in $b$ with exponents not divisible by $H$. This last assertion concerns all survivors with $b>1$ and imposes no balance condition. It gives no existence claim beyond $c=1/2$.

## Smoothed prime ideal counts

For a number field $E$ write $d_E=[E:\mathbb Q]$, $\Delta_E$ for the absolute discriminant and

$$
c_E(v)=\frac{1}{d_E}\sum_{N\mathfrak p^a=v}\log N\mathfrak p
$$

where the sum is over prime ideals and positive integers $a$. Define $(x) _ +=\max(x,0)$ and

$$
W(v)=(n-v) _ +-2(3n/4-v) _ + +(n/2-v) _ + .
$$

This triangular weight is supported on $n/2<v<n$ up to zero endpoints, with maximum $n/4$. We claim that

$$
\left|\sum_v W(v)c_E(v)-\frac{n^2}{16d_E}\right|
 \le n^{3/2}\left(1.44\thinspace\frac{\log\Delta_E}{d_E}+16\right).            \tag{3}
$$

Indeed, for $x\ge n/2$ the first integrated prime ideal estimate in Grenié and Molteni, Theorem 1.1, under A8.84, gives

$$
\left|\sum_v(x-v) _ + c_E(v)-\frac{x^2}{2d_E}\right|
 \le x^{3/2}\left(0.54\thinspace\frac{\log\Delta_E}{d_E}+6\right).
$$

For $E\ne\mathbb Q$ the coefficient of $\log\Delta_E/d_E$ is at most $0.5375+1.0155/\sqrt x+x^{-3/2}<0.54$, and the remaining positive terms are bounded by $5.3879+(\log x+8.3419)/\sqrt x+4x^{-3/2}<6$. For $\mathbb Q$ the separate bound gives $0.0462+1.838/\sqrt x<6$. Use this at the three points in $W$. Their absolute coefficients after scaling add to $1+2(3/4)^{3/2}+(1/2)^{3/2}<8/3$, proving (3).

For every rational prime $q$ and $a\ge1$ we have $0\le c_E(q^a)\le\log q$. In fact, a prime ideal above $q$ of residue degree $f$ contributes $f\log q/d_E$ if $f\mid a$ and zero otherwise. The sum of the residue degrees is at most $d_E$ by reduction of the ring of integers modulo $q$ and the Chinese remainder theorem. There are no terms off prime powers.

## Comparing two fields

Let $v=b$ with positive sign, or $v=a$ with negative sign and $m=2$. In either case denote the signed integer by $v^\ast$ and put

$$
A=\operatorname{sgn}(v^\ast)\prod_{p\mid v}p^{v_p(v)\bmod m},
 \quad R=R_m(v)=\operatorname{rad}(|A|),\quad
 F=\mathbb Q(\zeta_m),\quad L=F(\beta),\quad \beta^m=A.
$$

Thus $v^\ast/A$ is a positive integer $m$-th power. We first suppose $L\ne F$.

For a prime $n/2<q<n$, one has $v_q(N)=1$. If $q\nmid R$, this forces $q\nmid v$, so $q$ lies on the opposite side. If $F$ has a degree-one prime at $q$, then $q\equiv1\bmod m$. Indeed $q>m$ and the $m$ distinct roots of unity remain distinct on reduction because $X^m-1$ is separable modulo $q$. In the cyclic group $\mathbb F_q^\times$, passing all characters of order dividing $m$ implies that $v^\ast$ is an $m$-th power. Hence $A$ is also an $m$-th power modulo $q$. Both $X^m-1$ and $X^m-A$ split into distinct roots over $\mathbb F_q$. This implies $c_L(q)=c_F(q)=\log q$. Otherwise, if $F$ has no degree-one prime, neither does $L$ and both coefficients are zero.

For clarity, the complete splitting argument uses only the separability within each of the two polynomials. Choose a homomorphism from the ring of integers of $L$ to $\overline{\mathbb F} _ q$ over $q$. Precomposing it with the $d_L$ automorphisms of the splitting field gives $d_L$ maps distinct already on the generators $\beta,\zeta_m$, since the relevant roots remain distinct. The number of all such maps is at most $d_L$ by the residue-degree bound. Postcomposing any of these maps with Frobenius fixes the two generator images, hence fixes the map. All images lie in $\mathbb F_q$, giving $d_L$ degree-one primes as claimed. The argument for $F$ uses just $\zeta_m$.

Consequently

$$
\left|\sum_v W(v)(c_F(v)-c_L(v))\right|
 \le \frac n4(\log R+\sqrt n\log n).                                 \tag{4}
$$

The variable in this sum is only a summation index. Exceptional primes in the support must divide $R$, and for prime powers $q^a$ with $a\ge2$ the total cost before multiplying by $n/4$ is at most $\sum_{q\le\sqrt n}\lfloor\log n/\log q\rfloor\log q\le\sqrt n\log n$.

## Discriminants

We need the uniform bounds

$$
\frac{\log\Delta_F}{d_F}\le\log d_F,\qquad
 \frac{\log\Delta_L}{d_L}\le\log d_L+\log R.                           \tag{5}
$$

An integral rational basis, meaning a $\mathbb Q$-basis consisting of algebraic integers, gives an upper bound on the field discriminant by the absolute square of its embedding determinant. This follows by the integer change of basis from an integral basis of the ring of integers. Powers of $\zeta_m$ and Hadamard's inequality give the first bound.

Write $k=[L:F]$. For any integer $s$ with $0\le s<m$ a $\mathbb Q$-basis of $L$ is

$$
\zeta_m^i\ \frac{\beta^{s+j}}
    {\prod_{p\mid A}p^{\lfloor(s+j)v_p(A)/m\rfloor}},
 \qquad 0\le i<d_F,\quad 0\le j<k .
$$

Indeed the consecutive powers of $\beta$ come from multiplying a power basis over $F$ by $\beta^s$, and the denominators are rational scalars. Each element is integral because its $m$-th power is a rational integer. The logarithm of its absolute value in any embedding equals

$$
\sum_{p\mid A}\lbrace(s+j)v_p(A)/m\rbrace\log p .
$$

Averaging over $s$ from $0$ to $m-1$ makes each fractional part have average at most $1/2$, since the residues are uniform on a subgroup. Thus for some $s$ the sum of these logarithms over all basis columns is at most $(d_L/2)\log R$. Hadamard's bound for the squared embedding determinant gives the second part of (5).

## Quantitative conclusion

We have $d_F=\varphi(m)\le m$, $2d_F\le d_L\le m^2$. Subtract (3) for the two fields and use (4) and (5). After division by $n^{3/2}$ this gives

$$
\frac{\sqrt n}{32\varphi(m)}
 \le (1.44+1/(4\sqrt n))\log R
       +4.32\log m +32+\tfrac14\log n
 \le 1.45\log R+2\log n .
$$

For the last bound set $y=\log n\ge40$. Then $\log m\le2\log y$ and $8.64\log y+32\le1.75y$ by checking $y=40$ and comparing derivatives. Also

$$
2(\log n)^3/\sqrt n \le 2\cdot40^3 e^{-20}
 < 1/32-1.45/50
$$

by monotonicity and $e>5/2$. This proves $\log R\ge\sqrt n/(50\varphi(m))$ when $L\ne F$.

## The exceptional radicals

For $v^\ast=-a$ and $m=2$, $A$ is negative and $F=\mathbb Q$, so $L\ne F$. This proves (1).

For $v^\ast=b$ suppose $L=F$ and $A\ne1$. Write $m=\ell^j$ with $\ell$ prime. Let $r<j$ be the smallest $\ell$-adic valuation of any positive exponent in $A$, and write $A=B^{\ell^r}$ and $h=\ell^{j-r}$. Some prime exponent in $B$ is coprime to $h$. The polynomial $X^h-B$ is irreducible over $\mathbb Q$. In fact a monic rational factor of degree $d$ has constant coefficient of absolute value $B^{d/h}$, so the indicated prime valuation forces $h\mid d$. The positive real root $B^{1/h}$ lies in $F$ because all the $m$-th roots of $A$ do. If $h>2$, its real field is not normal, as some conjugates are nonreal. This contradicts containment in the abelian extension $F/\mathbb Q$.

Thus $h=2$, $m=2^j$ and $B>1$ is squarefree. For $j=1,2$ the field $F$ contains no real quadratic field. For $j\ge3$ its only real quadratic subfield is $\mathbb Q(\sqrt2)$. Indeed $(\mathbb Z/2^j\mathbb Z)^\times$ is generated by $-1,5$ of independent orders $2,2^{j-2}$, since $v_2(5^{2^s}-1)=s+2$ by repeated squaring. There are exactly three subgroups of index two and the three quadratic subfields generated by $i,\sqrt2,\sqrt{-2}$ occur already for $j=3$. Hence $B=2$, giving $b=2^{m/2}z^m$.

Conversely, for such $b$ every prime $q$ of $a$ is odd. If $m\nmid q-1$, then $\gcd(m,q-1)\mid m/2$ and $2^{m/2}$ is an $m$-th power in the field. If $m\mid q-1$, the field contains a primitive eighth root $\xi$ and $(\xi+\xi^{-1})^2=2$, so the same conclusion holds. Since $q\nmid m$, an $m$-th root lifts one digit at a time to the full required power of $q$. This verifies the tests at primes of $a$ only.

Finally take all maximal prime powers $m\mid H$. If the third alternative occurs for any of them, (2) holds. Otherwise the exponents in $b$ are all multiples of $H$, except possibly the exponent at $2$, which can be $H/2$ modulo $H$ by the Chinese remainder theorem. This gives the two displayed forms of $b$. For $c>1/2$ put $H_X=\operatorname{lcm}(1,\ldots,\lfloor c\log X\rfloor)$. For $X\le n<2X$, either form of $b>1$ forces some $p\le n$ with $H_X/2\mid e_p(n)$. Since $H_X/2=X^{c+o(1)}$ by the prime number theorem as in [the window estimate](2026-12-11-windows.md), the elementary first-moment estimate (5) of [the window estimate](2026-12-11-windows.md) makes this exceptional on a set of density zero.

## Source

Loïc Grenié and Giuseppe Molteni, [Explicit smoothed prime ideals theorems under GRH](https://arxiv.org/pdf/1312.4465#page=3), Mathematics of Computation **85** (2016), 1875–1899, [DOI](https://doi.org/10.1090/mcom3039). Theorem 1.1, first integrated estimate for a general field and for $\mathbb Q$, with the definition of the prime ideal sum on p. 1. The proof here uses A8.84 explicitly.
