# Quadratic units through and beyond the index

Let $X\to\infty$ be an integer and $L=\log X$, $M=\log L$. Write

$$
N=n!/4,\quad e_p=v_p(N),\quad U_p=N/p^{e_p},\quad
 \epsilon_p=(-1)^{e_p},\quad \xi_p=\left(\frac{-U_p}{p}\right)\quad(p>2).
$$

The parity sign is defined also at 2. At odd primes above $n$ we take $e_p=0$ and $U_p=N$. Let $b_{n,p}=e_p\log p/n$ and $\lambda_p=\log p/(p-1)$. Write $W'$ for the product of the full blocks of $N$ at odd $p$ for which $e_p$ is odd or $\xi_p=-1$. This agrees with B5.20 because at even valuations the stripped factorial has the same squareclass as the squarefree part of $n!$ modulo $p$.

## 1. A uniform estimate at large primes

Let $I$ be $Z\ge X^\theta$ consecutive integers in $[X,2X)$, for some fixed $0<\theta\le1$. Write $\Vert\cdot\Vert_2$ for the root mean square on $I$. Fix $0<\alpha<B$. Suppose $X^\alpha\le P\le X^B$, and for each prime $P<p\le 2P$ let $\gamma_p$ be *any* function on the nonnegative integers of modulus at most one, fixed independently of $n$. Then

$$
\left\Vert\frac{\log P}{P}\sum_{P<p\le2P}
       \gamma_p(e_p)\xi_p\right\Vert_2 \ll_{\alpha,B,\theta} H^{-1/2},                 \tag{1}
$$

where, with a sufficiently small fixed $a>0$ depending on these parameters,

$$
H=\begin{cases}
  \lfloor aL/M\rfloor,&\theta>1/2,\\
  \lfloor L^{\theta/2}\rfloor,&0<\theta\le1/2.
 \end{cases}
$$

In particular this applies at $P$ of order $X$, where completing a joint sum at two primes would give a bound of the order of the entire sample. Even the signs imposed at the individual valuation levels can be chosen adversarially before sampling. The implied constant is independent of the functions. The result is not simultaneous control of every function at a single index.

### 1.1. Close rows and exceptional squareclasses

First take $|\gamma_p(j)|=1$. Put $D=\pi(2P)-\pi(P)\asymp P/\log P$ and let $v_n$ have $p$ coordinate $\gamma_p(e_p(n))\xi_p(n)/\sqrt D$. For $1\le h\le H$ and $n,n+h\in I$, write $P_h(n)=\prod_{i=1}^h(n+i)$ and $d=\operatorname{sf}(P_h(n))$. At every prime $p$ outside the divisors of $P_h(n)$ the valuations agree and the quotient of the stripped factorials is $P_h(n)$. Hence

$$
\left|\langle v_{n+h},v_n\rangle
   -\frac1D\sum_{P<p\le2P}\left(\frac{d}{p}\right)\right|
 \ll_{\alpha} h/D,                                                    \tag{2}
$$

by bounding the number of crossing primes by $h\log(2X)/\log P$. We count positive squarefree $d\le(2X)^h$ with absolute character average exceeding $1/H$.

Each $d>1$ supplies a distinct primitive quadratic character of conductor at most $4d$, agreeing at odd primes with the displayed symbol. Add $d=1$ separately. Let $Q=\lceil4(2X)^h\rceil$ and take $k=\lceil 4h/\alpha\rceil$. For large $X$, $P^k\ge Q^2$. The $k$-th power of a prime sum is a character sum on integers at most $(2P)^k$ with nonnegative coefficients of sum $D^k$ and each at most $k!$ by unique factorization. The multiplicative large sieve gives

$$
\operatorname{card}\lbrace d\rbrace\le1+(Q^2+(2P)^k)\thinspace k! D^k (H/D)^{2k}
           \le 1+(C_{\alpha,B} k L H^2)^k.                           \tag{3}
$$

Here and below $\operatorname{card}\lbrace d\rbrace$ counts only the exceptional squareclasses. This is the method of N4.67 applied to *ratios* of factorials. It needs no zero hypothesis. The precise large sieve invoked is the Bombieri–Davenport inequality in K. S. Kedlaya, [*Notes on analytic number theory*, §16.2, Theorem 16.2, (16.2.1)](https://kskedlaya.org/ant/chap-largesieve2.html), online edition accessed December 2026. We discard the weights $q/\varphi(q)\ge1$. For the primitive characters use H. L. Montgomery and R. C. Vaughan (2006), *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, [DOI](https://doi.org/10.1017/CBO9780511618314), [§9.3, Theorem 9.13 and proof, pp. 295–297](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf#page=16). Prime counts here and below use [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3).

### 1.2. A fiber needs only its first entry

For fixed $d$ the squarefree part $u$ of $n+1$ divides

$$
A=d\prod_{p\le h}p.
$$

Indeed any prime $p>h$ dividing $n+1$ occurs in no other factor. For any one $u$, writing $n+1=u j^2$ leaves at most $1+O(Z/\sqrt{Xu})$ integers $j$, by spacing or the difference of square roots. Thus, for any fixed $0<s\le1/2$, the fiber size is at most

$$
\ll X^s \prod_{p\mid A}(1+p^{-s})
       {}+ (Z/\sqrt X)\prod_{p\mid A}(1+p^{-1/2}).                         \tag{4}
$$

We used $u\le2X$ in the first term. Since $\omega(A)\ll hL$, the logarithm of the first product is $O_s((hL)^{1-s})$ by using only distinctness of the primes. The second product is no larger.

For $\theta>1/2$ take $s=1/2$. Then $(hL)^{1-s}=o(L)$, uniformly, and (4) is at most $X^{1/2+o(1)}$. In (3) the logarithm is at most $C' _ {\alpha,B}aL$ for large $X$. Choose $a$ so that $C' _ {\alpha,B}a<(\theta-1/2)/2$. For $\theta\le1/2$ take $s=3\theta/4$. Now $(1+\theta/2)(1-s)<1$, so again $(hL)^{1-s}=o(L)$, and (3) is $X^{o(1)}$. In both ranges, summing over the $H$ possible distances, at most $O(Z X^{-c})$ pairs have absolute inner product above $2/H$ for some fixed $c>0$, using (2).

### 1.3. The quadratic mean

Partition $I$ into consecutive blocks of at most $H$ indices, all but possibly the last of size $H$. Remove both endpoints of every exceptional pair. Within each block the remaining Gram matrix has absolute row sums at most $1+H(2/H)=3$. Thus for the unit vector with all entries equal to $1/\sqrt D$ the sum of squared inner products with the remaining rows of this block is at most three. Indeed, the squared norm of any linear combination of these rows is at most three times the sum of the squared moduli of the coefficients, by expanding and applying $2|uv|\le |u|^2+|v|^2$. Use the inner products as the coefficients with the matching conjugation and apply Cauchy–Schwarz. The removed rows cost at most their number. Summing and taking square roots proves (1). For $|\gamma_p(j)|\le1$ write each value as the average of two unit phases, and apply the result twice.

As one application, choose $P=2X$. Along almost every $n\in[X,2X)$, $(1/2+o(1))D$ of the primes $2X<p\le4X$ see $n!$ as a quadratic residue. To obtain this statement from (1), choose the fixed coefficient $(-1/p)$ and apply Chebyshev with threshold $H^{-1/4}$. It also holds with the same asymptotic proportion just among primes in any fixed subinterval $(cX,dX]$ above $2X$, $2\le c<d$ fixed, by partition and the prime number theorem. It does not assert anything similar for $n!+1$.

## 2. The middle primes

We also need a bound covering smaller $P$. For $P\ge4$ with $P\le Z$, use the same odd-prime functions. Then

$$
\left\Vert\frac{\log P}{P}\sum_{P<p\le2P}
       \gamma_p(e_p)\xi_p\right\Vert_2
 \ll P^{-1/12}+\left[(1/P+P/Z)\log^2(2P)\right]^{1/4}.                \tag{5}
$$

Here we may even take any interval of $Z$ integers $n\ge4$. For each $p$ use phases of modulus one as before. This time use $J=\lfloor P^{1/3}\rfloor$, $w=(\log P)/P$, and extend each $f_p(n)=\gamma_p(e_p)\xi_p$ by zero off $I$. For $0\le h<J$ let

$$
C_h(n)=w\sum_{P<p\le2P} f_p(n+h)\overline{f_p(n)}.
$$

On the common support and for $h>0$ the difference from $w\sum_p(P_h(n)/p)$ is bounded by $w$ times the number of crossing primes. Here $(P_h(n)/p)$ means a Legendre symbol. The pointwise error is $O(1)$ and its mean absolute value is $O(h/P+h/Z)$, since each prime has at most $h(1+Z/p)$ crossings. Thus its normalized mean square is $O(h/P)$ for $P\le Z$.

Expand the polynomial character at each prime in normalized Fourier coefficients modulo $p$. Its constant has modulus $O(h/\sqrt p)$ by the complete Weil bound for the $h<p$ distinct roots, for example M. Z. Garaev, F. Luca and I. E. Shparlinski (2004), [*Character sums and congruences with n!*](https://arxiv.org/pdf/math/0403422#page=5), Trans. Amer. Math. Soc. 356, 5089–5102, [DOI](https://doi.org/10.1090/S0002-9947-04-03612-8), §2, proof of Theorem 1 with $k=h,m=0,K=h+1$ and constant phase. The other frequencies are distinct, spaced by $1/(4P^2)$ or more modulo one. The squared coefficient sum including $w$ is $O((\log P)/P)$ by Parseval. The geometric sum and absolute row bound as in [B5.38](2026-12-11-exceptional-pairs.md) bound their normalized mean square by $O((1/P+P/Z)\log^2(2P))$. Restricting to the common support only decreases the sum of squares. Hence

$$
Z^{-1}\sum_n |C_h(n)|^2
 \ll h^2/P+(1/P+P/Z)\log^2(2P)
$$

for $1\le h<J$, and the left side is $O(1)$ at $h=0$.

For precision, let $S=w\sum_p f_p$. The identity

$$
\Vert S\Vert_2^2=\frac{w^2}{Z}\sum_{p,q}\sum_{n\in\mathbb Z}
       \frac1J\sum_{t=0}^{J-1}f_p(n+t)\overline{f_q(n+t)}
$$

and Cauchy–Schwarz in $(p,q,n)$, with total normalized weight $O(1)$ on the union of supports, give

$$
\Vert S\Vert_2^4\ll\frac1{JZ}\sum_{h=0}^{J-1}\sum_n |C_h(n)|^2.
$$

This follows by expanding the two shifts and translating the earlier to $n$. Their difference occurs with multiplicity at most $J$ for each sign. The result is $O(J^{-1}+J^2/P+(1/P+P/Z)\log^2(2P))$. Taking fourth roots gives (5).

## 3. Fluctuations of the first modulus

Now sample $n$ uniformly in $I$ with $\log(X/Z)=o(\sqrt{L/M})$, and optionally restrict to any fixed residue class modulo a fixed positive integer. The conclusion also holds for natural density, by joining dyadic intervals with a negligible bounded initial range. Then

$$
\frac{\log W'-(3/4)\log(n!)}n
 \quad\Longrightarrow\quad
 \frac14-\log 2+\sum_{p>2}\lambda_p(B_p-3/4),                         \tag{6}
$$

where $B_p$ are independent Bernoulli variables of parameter $3/4$. The same convergence holds jointly with any fixed finite set of valuation parities and odd-prime quadratic unit signs, using the same limiting bits, and second moments converge. The series converges in mean square and has full support with no atoms.

To see the tail estimate needed here, write $b_{n,p}=(X/n)c_p(e_p)$ with $c_p(k)=k\log p/X$. On a dyadic prime interval $P<p\le2P$, for $n\le2X$ and odd $p$, we have $0\le c_p(e_p)\le C\log P/P$, using $e_p\le2X/(p-1)$. One may truncate the function outside the relevant range. The factor $X/n$ has modulus at most one. Set $V=Z/L^{12}$. Use (1) on at most $O(M+\log(X/Z))$ dyadic intervals from $V$ to $2X$ with $\theta=3/4$, $\alpha=1/2$, $B=2$, with the functions including $c_p(e_p)$ and $1+\epsilon_p$, factored by their common bound. Use (5) below $V$, adding over dyadic intervals starting at $Y\ge4$. Incomplete final bands are obtained by zeroing coefficients. By the triangle inequality,

$$
\left\Vert\sum_{\substack{p>Y\cr p\ {\rm odd}}}
      b_{n,p}(1+\epsilon_p)\xi_p\right\Vert_2
 \ll Y^{-1/12}+(\log(2Y))^{1/2}Y^{-1/4}
       +L^{-5/2}+(M+\log(X/Z))\sqrt{M/L}.                              \tag{7}
$$

Restriction to the fixed progression costs a bounded factor. Thus first letting $X$ and then $Y$ tend to infinity makes this tail negligible.

The two other ingredients are the [valuation bias and its second moment](2026-12-11-parity.md), (1), (4), and the [joint digit estimate](2026-12-11-growing.md), (10). They give convergence of

$$
\sum_{p\le n} b_{n,p}\epsilon_p
 \quad\text{to}\quad \log2-1+\sum_p\lambda_p\sigma_p
$$

in law with mean-square negligible tails after subtracting the constant, using independent fair signs $\sigma_p$. For fixed primes the signs $\xi_p$ at odd primes tend jointly to independent fair signs independent of the $\sigma_p$. The arguments apply to intervals inside $[X,2X)$ by taking their left endpoint as the base, and reducing the fixed lower exponent for the length. For example, in the valuation calculation one may use $\sqrt X$ for the split in (1) of the signed-block note with $\alpha=1/3$. Since the indicator of a selected block at odd $p$ is

$$
1-\tfrac14(1+\epsilon_p)(1+\xi_p),
$$

subtracting $3\log N/(4n)$ gives an odd valuation term with coefficient $-1/4$, the unit term of (7) with coefficient $-1/4$, and a deterministic contribution $-3b_{n,2}/4$. The odd valuation term has the same constant $\log2-1$ after removing its dyadic coordinate. The coefficient $b_{n,2}$ tends to $\log2$, and the change to $\log(n!)$ costs $O(1/n)$. These constants give $1/4-\log2$ in (6). The variables $B_p=1-(1+\sigma_p)(1+\xi_p^\ast)/4$ use the independent limiting signs $\xi_p^\ast$, giving probability $3/4$ of selection. Finite truncation followed by the tail bounds proves (6) and convergence of the second moments by the triangle inequality for norms. Unique factorization makes all sums from distinct binary choices on any finite set of primes distinct. Conditioning on the outside bounds any atom by $(3/4)^k$ for arbitrary $k$. The coefficients tend to zero, have divergent sum and summable squares. Finite choices can approach any prescribed real number by stepping in the desired direction, and the remaining tail can have arbitrarily small variance. This proves full support.

Thus the typical first modulus has logarithm near three quarters of the log factorial, and its fluctuations on the scale $n$ remain nondegenerate. In particular (6) concerns *ordinary* indices. The size obstruction at Brown indices with square upper neighbor lies at a moving threshold tending to minus infinity on this scale. Neither the limiting law nor the fixed-prime limits exclude the hypothetical exceptional indices.
