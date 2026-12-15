# A cumulative Fourier budget for the Legendre floors

All estimates are unconditional and asymptotic. The only imported project result for the full range is [A7.8](../../branches/A-growing-digits.md) above its existing cutoff. The local estimate below uses the Karatsuba derivative test directly.

## 1. Statement

Write $L=\log n$, $\mathrm e(t)=\exp(2\pi i t)$ and $\Vert t\Vert=\min_{a\in\mathbb Z}|t-a|$. There exist absolute constants $C,c>0$ with the following property. For every sufficiently large integer $n$ and integer $P$ with

$$
\tfrac12\exp(C L^{3/4})\le P\le \exp(L/\log L),
 \qquad l=\log P,\quad J=\lfloor L/l\rfloor,\quad Z=l^3/L^2,
$$

let $\alpha_1,\ldots,\alpha_J$ be real. Suppose the **first** nonintegral $\alpha_j$ has $j<J$ and $\Vert\alpha_j\Vert\ge\exp(-Z)$. Then on every subinterval $I\subseteq(P,2P]$

$$
\left|\sum_{p\in I}\log p\thinspace
   \mathrm e\negthinspace\left(\sum_{i=1}^{J}\alpha_i\lfloor n/p^i\rfloor\right)\right|
 \ll P \exp(-cZ).                                                    \tag{1}
$$

Sums indexed by $p$ are over primes. The last floor may vary slowly, so no saving is asserted for a test just on that floor.

In particular the [A7.8 estimate](2026-12-11-growing-digits.md) holds with

$$
Y=\exp(C L^{3/4})                                                   \tag{2}
$$

in place of $\exp(C L^{3/4}(\log\log L)^{1/4})$. This removes the iterated logarithm in the A7.9 error, A7.11 recovery cutoff and the auxiliary ray cutoff there. It does not by itself increase the constant $1/(4\log 2)$ in A5.19.

Here $J\to\infty$, $Z\gg L^{1/4}$, $Z=o(l)$ and $J=o(l)$. By choosing $C$ large we can make $Z/J\ge l^4/L^3$ greater than any prescribed absolute constant throughout the range. Constants below can be chosen in the order indicated in §4.

## 2. Smooth phases at larger frequencies

For real coefficients $a_i$, let

$$
F(x)=n\sum_{i=j}^J a_i x^{-i},\qquad
 |a_j|\ge\exp(-Z),\quad |a_i|\le\exp(Z).
$$

For $1\le j<J$ the following estimates hold with some absolute $b>0$

$$
\left|\sum_{m\in I}\mathrm e(F(m))\right|
 +\left|\sum_{p\in I}(\log p)\mathrm e(F(p))\right|
 \ll P\exp(-bZ),                                                    \tag{3}
$$

where $m$ runs through integers. For $j=J$ the integer estimate still holds if $n/P^J\ge P^{9/10}$ and $|a_J|\ge1$.

The derivative test we use is A. A. Karatsuba's, in J. W. Sander (1992), [*Prime power divisors of binomial coefficients*](https://doi.org/10.1515/crll.1992.430.1), J. reine angew. Math. 430, 1–20, [Lemma 1, pp. 2–3](https://www.digizeitschriften.de/download/pdf/243919689_0430/log4.pdf#page=3). For absolute constants see also Y.-F. S. Pétermann (1998), [*On an estimate of Walfisz and Saltykov for an error term related to the Euler function*](https://www.numdam.org/item/JTNB_1998__10_1_203_0.pdf#page=8), J. Théor. Nombres Bordeaux 10, 203–236, Lemma C, p. 209, [DOI](https://doi.org/10.5802/jtnb.225). We state the form used here to specify all uniformities. For positive integers $U,M,d$, suppose on $[M,M+U]$ the phase $f$ has continuous derivatives through order $d+1$, $d\ge3$, with

$$
|f^{(d+1)}|/(d+1)!\le U^{-0.80(d+1)},\qquad
 U^{-0.72s}\le |f^{(s)}|/s!\le U^{-0.24s}
$$

for at least $0.02d$ distinct integers $2\le s\le d$ in the second condition. Then any initial sum of $1$ to $U$ terms starting at the positive integer $M$ is $O(U^{1-\gamma/d^2})$ for absolute $\gamma>0$. These parameters allow $c_4=0.04$ since $0.72+0.04<0.80$.

Use this on variables $U\ge P^{1/4}$, where $U$ is integral and $x\in[U/2,4U]$. It suffices to show, uniformly for $2\le s\le d+1$,

$$
\log_U(|f^{(s)}(x)|/s!)=\nu-s+o(1),\qquad
 0.9\le\nu\le 6 L/l,\qquad d=\lceil10\nu\rceil.                    \tag{4}
$$

Indeed $1.45\nu\le s\le3\nu$ gives at least $1.55\nu-1\ge0.02d$ integers, all at least two, with $0.30<1-\nu/s<0.67$. For $s=d+1$, $1-\nu/s>0.90$. Thus the saving is $\exp(-b_0 Z)$ for example with $b_0=\gamma/(4\cdot61^2)$, since $d\le61L/l$.

For $f(x)=F(vx)$ with integer $1\le v\le P^{2/3}$ put $U=\lceil P/v\rceil$ and $U^\nu=n |a_j|/(Uv)^j$. For $j<J$ this is at least $P\exp(-Z-O(J))$, giving the required lower bound on $\nu$. The integer sum uses $v=1$, including the stated $j=J$ case. For the bilinear estimate take dyadic $U,V$ with $UV\asymp P$ within a factor four and $P^{1/3}/2\le U,V\le 2P^{2/3}$. For distinct integers $V<v,w\le2V$ use

$$
f(x)=F(vx)-F(wx),\qquad U^\nu=n|a_j|U^{-j}|v^{-j}-w^{-j}|.
$$

The mean value theorem gives $|v^{-j}-w^{-j}|\ge(2V)^{-j-1}$. Hence $U^\nu\ge(P/V)\exp(-Z-O(J))\gg U\exp(-Z-O(J))$ for $j<J$. All upper bounds on $\nu$ follow from $n\exp(Z+O(J))$ as a bound for $U^\nu$ and $U\ge P^{1/4}$.

For the leading term the derivative divided by $s!$ has magnitude

$$
U^{\nu-s}\binom{j+s-1}{s}(U/x)^{j+s}.
$$

The extra factors have logarithm $O(J+s)=o(l)$. For $i>j$, the ratio of the derivative of the $i$-th term to this one in absolute value is at most

$$
\exp(2Z)\thinspace2^{i+s} i\thinspace(c_1P)^{j-i}
$$

for an absolute $c_1>0$. In the bilinear case use
$|v^{-i}-w^{-i}|\le(i/j)\min(v,w)^{j-i}|v^{-j}-w^{-j}|$ by integration. The sum of the ratios is $o(1)$ as $Z+J+s=o(l)$. This proves (4). The permitted segments for $x$ have at most $U$ integers, start no lower than $U/2$ and extend by $U$ within $[U/2,4U]$.

For clarity the prime reduction uses the arithmetic convolution identity

$$
\Lambda=\Lambda_{\le}+\mu_{\le}\ast\log
 -\Lambda_{\le}\ast\mu_{\le}\ast1+\Lambda_{>}\ast(\mu_{>}\ast1)
$$

with cutoff $P^{1/3}$, $1$ the constant function, $\mu$ the Möbius function and $\Lambda$ the von Mangoldt function. Expand using $1\ast\Lambda=\log$ and $1\ast\mu$ the convolution identity. The first term is absent on $I$. The next two terms use the estimate for $F(vx)$ with $v\le P^{2/3}$ and coefficients bounded by $1$ and $\log v$. Partial summation removes $\log x$ at cost $O(L)$. The total of $\lceil P/v\rceil$ is $O(PL)$. In the last term the $x$ coefficient is bounded by the divisor count $\tau(x)$ and the $v$ coefficient by $O(L)$. By Cauchy–Schwarz in $x$, each dyadic box has squared sum

$$
\ll U L^5\left(VU+V^2 U\exp(-b_0Z)\right).
$$

Indeed $\sum_{x\le2U}\tau(x)^2\ll U L^3$ by summing $2U/(gab)$ for pairs of divisors $ga,gb$ with $\gcd(a,b)=1$. The diagonal costs $U$ and every off-diagonal term uses (4) on the intersection of its two product intervals. Summing $O(L^2)$ boxes and removing prime powers of exponent at least two at cost $O(\sqrt P L^2)$ proves (3) after reducing $b$.

## 3. Approximating one digit

Take representatives $|\alpha_i|\le1/2$. For any such $\alpha$ set $g(t)=\mathrm e(-\alpha\lbrace t\rbrace)$, so that
$\mathrm e(\alpha\lfloor t\rfloor)=\mathrm e(\alpha t)g(t)$.
Write $\Vert Q\Vert_1$ for the sum of absolute Fourier coefficients of a trigonometric polynomial $Q$. Define the Fejér kernel and its circular convolution with $g$ by

$$
K_H(t)=\frac1H\left|\sum_{a=0}^{H-1}\mathrm e(at)\right|^2,
 \qquad g_u=K_{2^u}\ast g\quad(u=0,1,\ldots).
$$

Here $K_H$ has mean one, Fourier coefficients $(1-|k|/H) _ +$ and $K_H(t)\ll\min(H,1/(H\Vert t\Vert^2))$ by the geometric series. Thus $|g_u|\le1$ and $\Vert g_u\Vert_1\ll u+1$ since $|\widehat g(k)|\ll1/|k|$ for $k\ne0$ by integration.

There exist nonnegative trigonometric polynomials $E_u$ of degree at most $2^u$ such that

$$
|g-g_u|\le E_u,\qquad
 \widehat E_u(0)\ll (u+1)2^{-u},\qquad \Vert E_u\Vert_1\ll1.              \tag{5}
$$

In the convolution at $t$, the Lipschitz error away from a jump is bounded by a constant times the first absolute moment of $K_{2^u}$, which is $O((u+1)2^{-u})$ by integration. Crossing a jump costs at most twice its mass outside radius $\Vert t\Vert$, which is $O(\min(1,2^{-u}/\Vert t\Vert))$, interpreted as $O(1)$ at a jump. Take $E_u$ to be a sufficiently large absolute constant times

$$
(u+1)2^{-u}+\sum_{v=0}^{u}2^{v-u}\thinspace K_{2^v}(t)/2^v .
$$

Indeed $K_H(t)/H\ge4/\pi^2$ for $\Vert t\Vert\le1/(2H)$ by the sine formula. The largest $v\le u$ with $2^v\Vert t\Vert\le1/2$ supplies the needed term. Taking means and coefficient sums proves (5).

Set $D_0=g_0$, $D_u=g_u-g_{u-1}$ for $u\ge1$. Then $\Vert D_u\Vert_1\ll u+1$, and $|D_u|$ is bounded by $B_u=E_{u-1}+E_u$ for $u\ge1$, with $B_0=1$. Both $B_u$ and $E_u$ have coefficient sum at most an absolute $A_0\ge1$ and mean at most $A_0(u+1)2^{-u}$.

## 4. Stop at a cumulative budget

First consider the digits $i=1,\ldots,J-1$ with $t_i=n/m^i$. For a positive integer $T$ we approximate $\prod_{i<J}g^{(i)}(t_i)$, superscripts referring to the choice $\alpha_i$. The approximant is

$$
Q=\sum_{u_1+\cdots+u_{J-1}\le T}
       \prod_{i<J}D^{(i)} _ {u_i}(t_i),\qquad u_i\ge0.
$$

It has coefficient sum at most $\exp(A_1(J+T))$ for an absolute $A_1$. For example multiply every summand's coefficient bound by $2^{T-\sum u_i}\ge1$ and sum the resulting geometric series with linear weights. Each individual frequency has magnitude at most $2^T$.

To bound the error, expand the digits from left to right. At digit $i$ with prefix sum $s=\sum_{k<i}u_k\le T$ write the exact identity

$$
g^{(i)}=\sum_{u=0}^{T-s}D^{(i)} _ u+(g^{(i)}-g^{(i)} _ {T-s}).
$$

In the remainder term leave all later digits exact and use their modulus one. Thus the absolute error is majorized by the nonnegative polynomial

$$
R=\sum_{i=1}^{J-1}\ \sum_{u_1+\cdots+u_{i-1}\le T}
 E_{T-s}(t_i)\prod_{k<i}B_{u_k}(t_k).
$$

Again $\Vert R\Vert_1\le\exp(A_1(J+T))$, enlarging $A_1$ if necessary. Its constant coefficient in the independent variables satisfies

$$
\widehat R(0)\le 2^{-T/2}\exp(A_2J)
$$

for an absolute $A_2$. In fact each summand uses indices summing to exactly $T$ after appending $T-s$, so extract $2^{-T/2}$ and sum the means using $\sum_{u\ge0} A_0(u+1)2^{-u/2}<\infty$. The integer part of (3) applies to every nonconstant frequency vector of $R$ since the last digit is absent. Thus

$$
\sum_{m\in I}R(t_1,\ldots,t_{J-1})
 \ll P\big(2^{-T/2}\exp(A_2J)+\exp(A_1(J+T)-bZ)\big).              \tag{6}
$$

For the final digit use $g_T^{(J)}$ outright. Since its modulus is at most one, the full product error after both replacements is bounded by $R+E_T(t_J)$, by replacing the last digit first. If $n/P^J\ge P^{9/10}$, (3) gives

$$
\sum_{m\in I}E_T(n/m^J)\ll P((T+1)2^{-T}+\exp(-bZ)).
$$

Otherwise $x=n/m^J\le P^{9/10}$. On $x<1$ we can simply omit the last digit, whose floor is zero, splitting $I$ at $n^{1/J}$ if needed. On $x\ge1$ use $|dm/dx|=m/(Jx)\le2P/(Jx)$. By periodicity and nonnegativity the integral of $E_T(n/m^J)$ is $\ll P(1+l)(T+1)2^{-T}$, summing over unit intervals in $x$. Its integer sum differs by $O(P^{9/10}2^T)$, since $\sup|E_T|\ll1$, $\sup|E_T'|\ll2^T$ by (5), and the sum-integral error is at most a constant times the supremum plus total variation. On the piece where we omit the last digit set $\alpha_J=0$ and use the exact last factor one. All errors transfer to prime sums with at most a factor $O(L)$ since they are nonnegative majorants.

Finally multiply the approximant by $\mathrm e(\sum_i\alpha_i t_i)$. Its coefficient sum before this modulation is $\le\exp(A_1(J+T))$, adjusting $A_1$ to include $g_T^{(J)}$. Each resulting phase has coefficients $a_i=\alpha_i+k_i$ for integers $|k_i|\le2^T$. At integral $\alpha_i$ the factor $g^{(i)}$ is constant, and no new frequency is introduced there. The first nonintegral index from the hypothesis thus gives the leading nonzero coefficient, of magnitude at least $\exp(-Z)$. Apply the prime part of (3).

Choose $T=\lfloor\kappa Z\rfloor$ with $0<\kappa<\min(1/2,b/(4A_1))$ so $2^T+1\le\exp(Z)$. Choose $C$ sufficiently large that $A_1J\le bZ/4$ and $A_2J\le(\log 2)T/4$. The main terms in (6), the last digit errors and the expanded prime sum now all save $\exp(-cZ)$ after decreasing $c>0$, since $Z=o(l)$ and $\log L=o(Z)$. This proves (1).

## 5. Consequences and limits

For any prescribed $J-1$ parity bits of the floors $\lfloor n/p^i\rfloor$ with $1\le i<J$, the sum of $\log p$ on that pattern is

$$
2^{1-J}\sum_{p\in I}\log p+O(P\exp(-cZ)).
$$

This follows by finite Fourier inversion with total coefficient sum one. The same formula holds with both prime sums restricted to any prescribed parity of the last floor. Keep the two terms with all earlier frequencies zero together. The absolute error can be made $o(P2^{-J})$ by increasing $C$. No independence for the slow digit alone is assumed.

For (2), put all $\alpha_i=\alpha$ and use Legendre's formula. On these intervals $\Vert\alpha\Vert\ge L^{-A}$ implies $\Vert\alpha\Vert\ge\exp(-Z)$ for each fixed $A>0$ eventually. Partial summation gives the bound $O(\exp(-cZ))$ with weights $(\log p)/p$. Replacing these by $v_p(n!/4)(\log p)/n$ costs $O((\log P)/P+PL/n)$ per dyadic interval by summing the elementary floor errors. There are $O(L)$ intervals. Above $\exp(L/\log L)$ apply the reviewed A7.8 directly, since this boundary exceeds its old lower cutoff. Thus, for any fixed $A,B>0$, some $D>0$ gives $O_{A,B}(L^{-B})$ uniformly on all subintervals of $(Y,n/L^D]$.

In the proof of [A7.9–11](2026-12-11-growing-digits.md#4-consequences) the resulting omitted mass is $O(L^{3/4})$ before division by $L+O(1)$, giving $O(L^{-1/4})$ in the all-moduli law. For $N=n!/4=AE$ split into odd and even exponent blocks, and $G(z)$ the product of odd blocks through $z$, cancellation at $\alpha=1/2$ gives $n^{-1}\log(E/A)\le\log Y+O(\log L)$ and $2n^{-1}\log G(Y^3)\ge2\log Y+O(1)$. Thus $E<AG(Y^3)^2+G(Y^3)$ with the new cutoff. The ramified-prime test on $(\sqrt Y,Y]$ uses (2) with half the final constant, so double that constant before fixing $Y$ for the ray application. No numerical onset or exclusion of all doubled solutions results.

Here is the size calculation for the [single-order test](2026-12-11-ambiguous-order.md). Write $b_p=v_p(N)(\log p)/n$ and let $Q_Y$ contain the full blocks at every odd prime of odd valuation and every odd prime through $Y$, with any overlap counted once. Then

$$
\frac{2\log Q_Y-\log N}{n}
 =\sum_{p\le Y} b_p-2b_2-\sum_{p>Y}(-1)^{v_p(N)} b_p
 =\log Y+O(\log L)>0
$$

eventually. The first sum is given by the prime mass estimate of A7.8. The middle range of the last sum cancels by (2), and the last $p>n/L^D$ cost $O(\log L)$. Also the blocks of odd valuation on $(\sqrt Y,Y]$ alone have mass $\tfrac14\log Y+O(1)$ with this normalization, by using the cutoff with half the final constant as above.

Two limits on the formulation of (1) are visible on the same sequence. Take $P=2^{r^4}$, $n=P^r$, $J=r$, so $Z=(\log 2)r^2$ and $P$ lies in the permitted range for all sufficiently large $r$. For $p>P$ the last floor is identically zero. If the sole nonintegral coefficient is $\alpha_{J-1}=P^{-2}$, the phase lies between zero and $1/P$. In either case the full prime sum has magnitude asymptotic to $P$. The slow digit alone and arbitrary approach to integral frequencies cannot satisfy a uniform saving.
