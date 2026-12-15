# A strip test approaching the square-root exponent

We use notation, the elementary
three-index mass argument (4), and the same opened sources as [the Gaussian argument](2026-12-11-bounded-zeros.md).
The other low-zero conclusions are not inputs here.

Here $B=1/2$. Allow $1/2\le T\le\log L$ to vary with $X$ and set

$$
E=e^{-\pi T},\quad
 K(E)=2\frac{1+E}{1-E}
   -\frac{1+E/5}{1-E/5}+\frac{1-9E/5}{1+9E/5},\qquad
 g=1/K(E).
$$

Among three exceptional indices of distinct squareclasses in an interval of
diameter $X^g e^{-CR}$, some quotient character has a nonreal nontrivial zero
off the line of real part $1/2$, of absolute height at most $T$. The constant
$C$ can depend on $C_0$ alone. Consequently, if all relevant pairs pass the zero test,
the interval count on $Z$ consecutive integers is $O(1+ZX^{-g}e^{CR})$.

In particular, $T=(\log L)/(8\pi)$ suffices for the bound
$O(1+Z X^{-1/2} e^{C'R})$, changing the constant. Indeed
$K(E)=2+O(E^2)$ and $K(E)>2$ for $0<E\le1/4$ by expanding the fractions
to first order with remainder. The estimate is for three distinct classes.
It does not give the stronger pair conclusion of §4 of [the Gaussian argument](2026-12-11-bounded-zeros.md).
The growth rate of $T$ in this argument matches the scale suggested by the
harmonic comparison in [the harmonic estimate](2026-12-11-height-barrier.md).

## 1. Harmonic estimates on a strip

Throughout this section, let $b>0$ with $v_0=e^{-\pi b}\le1/4$. Put

$$
c=b+(\log 5)/\pi,\qquad h=b-(\log(9/5))/\pi>0.
$$

For $j>0$, $z=x+it$ with $0<x<1$ define the holomorphic functions

$$
P_j(z)=\frac2\pi\arctan\negthinspace\left[\tanh(\pi j/2)\cot(\pi z/2)\right],
 \qquad f(z)=1+P_c(z)-2P_b(z)+P_h(1-z).
$$

The cotangent has positive real part here, and the branch of arctangent is
the branch taking values in $(0,\pi/2)$ on the positive axis. Writing $p_j=\Re P_j$, one gets

$$
\pi p_j(x+it)=
 \arctan\negthinspace\left[\tanh\negthinspace\frac{\pi(j+t)}2\cot\negthinspace\frac{\pi x}2\right]
 +\arctan\negthinspace\left[\tanh\negthinspace\frac{\pi(j-t)}2\cot\negthinspace\frac{\pi x}2\right]. \tag{1}
$$

In fact the ratio of $1+i\tanh(\pi j/2)\cot(\pi z/2)$ and its counterpart
with a minus sign equals the ratio of the two sines at $\pi(z\pm ij)/2$.
The two sines have positive real part. Take the difference of their arguments and
continue the identity from $t=0$. Thus $0\le p_j\le1$, with $p_j\le1-x$
by bounding both arctangents by $\pi(1-x)/2$. At $x=0$ the limiting value
is $1$ for $|t|<j$ and $0$ for $|t|>j$. At $x=1$ it is zero.
The functions $p_j$ tend to zero uniformly in $x$ as $|t|\to\infty$ for
each fixed $j$, using (1) and the uniform convergence of the two hyperbolic
tangents to opposite signs. For uniformity over the cotangent use
$|d\arctan(vy)/dv|\le1/(2v)$ for $v,y>0$.

We claim

$$
\Re f(z)\ge0,\qquad
 \Re f(z)\ge1\quad\text{if }x=1/2\ \text{or } |t|\ge b.             \tag{2}
$$

The first bound follows from $p_c\ge p_b$ in (1). For $x=1/2$, (1) gives

$$
p_j(1/2+it)=\tfrac12\int_{-j}^j\operatorname{sech}(\pi(t-v))\thinspace dv.
$$

Thus the interval $b<|v|<c$ must outweigh $h<|v|<b$ in this integral.
At $t=0$ the difference is nonnegative since
$p_j(1/2)=1/2-(2/\pi)\arctan(e^{-\pi j})$ and
$\arctan(v_0/5)+\arctan(9v_0/5)\le2\arctan v_0$ by concavity.
At arbitrary $t$, the ratio

$$
\frac{\operatorname{sech}(\pi(t-v))+\operatorname{sech}(\pi(t+v))}
      {2\operatorname{sech}(\pi v)}
 =\frac{\cosh(\pi t)}{1+\sinh^2(\pi t)/\cosh^2(\pi v)}
$$

increases with $v\ge0$. This preserves the inequality.

To check $t=b$, write $y=\tan(\pi x/2)>0$ and

$$
A=\tanh(\pi(c+b)/2),\quad B_0=\tanh(\pi(c-b)/2)=2/3,\quad
 C_1=\tanh(\pi b),\quad
 D_1=\tanh(\pi(h+b)/2)\ge71/89,\quad J_1=\tanh(\pi(b-h)/2)=2/7.
$$

The lower bound for $D_1$ uses $(1-9v_0^2/5)/(1+9v_0^2/5)$ and $v_0\le1/4$.
By (1), $\pi(\Re f(x+ib)-1)$ equals

$$
2\arctan(y/C_1)-\arctan(y/A)-\arctan(y/B_0)
        +\arctan(yD_1)-\arctan(yJ_1).
$$

Here $A\ge C_1$ and
$D_1-J_1\ge1/2\ge 1/B_0-1/C_1$. The last arctangent difference is at least
$\arctan(y/B_0)-\arctan(y/C_1)$ by the tangent difference formula, since
$D_1J_1\le1\le1/(B_0C_1)$, with both differences in $[0,\pi/2)$.
This proves the inequality at $t=b$.

For $t>b$, use the harmonic minimum principle on $0<x<1$. The limiting
values on both vertical sides are at least one, including lower limits
at the jumps $t=c$ and at the corners. In particular as $x\downarrow0$,
$t\to b$ from above, $p_c\to1$ and $p_b\le1/2$ by (1). At infinity the
limit is one. Reflection gives the result for negative $t$ as well.
This proves (2).

The function $f$ extends analytically to a fixed neighborhood of zero,
is odd there, and satisfies

$$
f(z)=K(v_0)z+O(|z|^3)
$$

uniformly for the stated $b$. Indeed near zero use
$P_j(z)=1-(2/\pi)\arctan(\tan(\pi z/2)/\tanh(\pi j/2))$ for $j=b,c$
and $P_h(1-z)=(2/\pi)\arctan(\tanh(\pi h/2)\tan(\pi z/2))$.
The parameters in these expansions stay bounded, and the linear coefficient
is $2\coth(\pi b/2)-\coth(\pi c/2)+\tanh(\pi h/2)=K(v_0)$.

## 2. Analytic test with Gaussian damping

Set $\delta=L^{-2}$, $b=(1-2\delta)T$, $v_0=e^{-\pi b}$. Then $v_0<1/4$
eventually, and $K(v_0)^{-1}=g+O(\delta)$ uniformly, since $T e^{-\pi T/2}$
is bounded. Use $f$ from §1 and

$$
F(s)=\frac{f(\delta+(1-2\delta)s)}{(1-2\delta)K(v_0)},\qquad
 Q_d(s)=\exp(-dF(s)+R s^2),\qquad d\in I=[L-JR,L-R].
$$

Here $J$ is the fixed constant of §1 of [the Gaussian argument](2026-12-11-bounded-zeros.md). On the enlarged
strip $-\delta/2\le\Re s\le1+\delta/2$ we have $\Re F\ge0$. At $\Re s=1/2$
or $|\Im s|\ge T$ the bound is $\Re F\ge g-O(\delta)$ by (2).
It also holds throughout the line $\Re s=1+\delta/2$, since the real part
$x$ of the argument of $f$ there is $1-O(\delta)$ and $p_b\le1-x$.

Define

$$
k_d(y)=\frac1{2\pi}\int_{\mathbb R}Q_d(it)e^{ity}\thinspace dt,\qquad
 w_d(y)=e^{-y/2}k_d(y)+e^{y/2}k_d(-y).
$$

The kernels are real by conjugation. Since $|Q_d(u+it)|\le e^{R(u^2-t^2)}$
on the enlarged strip, the contour shifts to either boundary, replacing
the integrand by $Q_d(u+it)e^{(u+it)y}$. This also works for the derivative.
Hence $w_d$ and its derivative decay as $O_{X}(e^{-(1/2+\delta/2)|y|})$.
Fourier inversion and continuation give $\int k_d(y)e^{-sy}\thinspace dy=Q_d(s)$
in the interior, and the bilateral transform of $w_d$ at $\rho-1/2$ is
$Q_d(\rho)+Q_d(1-\rho)$.

For a quotient character $\chi$ as above with conductor $q$, suppose the
test passes at height $T$. Apply [MV, Theorem 12.13, (12.20)–(12.22)] to
$2\pi w_d(-2\pi y)$, with $\delta_0=\delta/4$. The variation and integrability
hypotheses follow from the preceding bounds, and the function is smooth.
The contour $u=1/2$ gives $\Vert w_d\Vert_\infty+\Vert w_d'\Vert_\infty \ll \exp(-gL+O_J(R))$, sufficient for the gamma terms as in (6) of
[the Gaussian argument](2026-12-11-bounded-zeros.md). The contour $u=1+\delta/2$ gives
$|k_d(-\log m)|\ll m^{-1-\delta/2}\exp(-gL+O_J(R))$, so the reflected
prime sum costs $O(\delta^{-2}\exp(-gL+O_J(R)))$ using $\Lambda(m)\le\log m$.
Real zeros contribute nonpositively on the right, and for every other zero

$$
|Q_d(\rho)|+|Q_d(1-\rho)|
 \ll \exp(-gL+O_J(R)-R|\Im\rho|^2).
$$

This bounds the nonreal zero sum in absolute value by
$O(\log(2q)\exp(-gL+O_J(R)))$ by [MV, Theorem 14.5 and Corollary 14.7],
including multiplicities. Thus the explicit formula gives

$$
\sum_{m\ge1}\frac{\chi(m)\Lambda(m)}m k_d(\log m)
 \le O((\delta^{-2}+\log(2q))\exp(-gL+O_J(R)))=o(1)                \tag{3}
$$

since $\log q\ll L X^g e^{-CR}$ with $C$ sufficiently large.

## 3. Uniform return to primes

Put $D=R$ and let $G_D$ be the Gaussian of [the Gaussian argument](2026-12-11-bounded-zeros.md). Uniformly for
the parameters above we have

$$
\sqrt D\thinspace k_d(d+\sqrt D\thinspace y)
 =\frac{e^{-y^2/4}}{\sqrt{4\pi}}+o(1),
 \qquad \sqrt D\thinspace|k_d(d+\sqrt D\thinspace y)|\ll(1+y^2)^{-1}.               \tag{4}
$$

Indeed the centered Fourier transform in the inversion integral is

$$
H(v)=e^{-v^2}\exp\left(-d(F(iv/\sqrt D)-iv/\sqrt D)\right).
$$

It is bounded in modulus by $e^{-v^2}$. The expansion at zero in §1 gives
$F(s)=s+O(\delta+|s|^3)$ uniformly near zero. As $L\delta=o(1)$ and
$L D^{-3/2}=o(1)$, the transforms converge in $L^1$ to $e^{-v^2}$ uniformly.
This proves the first assertion. To obtain the second integrate by parts
twice. For $|v|\le c_0\sqrt D$ with $c_0$ small and fixed,
$F'(s)=1+O(\delta+|s|^2)$ and $F''(s)=O(\delta+|s|)$ at $s=iv/\sqrt D$
by the same uniform analytic expansion. Thus the first two derivatives
of $H$ are bounded by a fixed polynomial in $|v|$ times $e^{-v^2}$, using
the same two small parameters. Outside this range Cauchy's estimates on
circles of radius $\delta/2$ around the imaginary axis bound derivatives
of order $j\le2$ of $e^{-dF(s)}$ by $O(\delta^{-j})$ since $\Re F\ge0$.
This costs at most a polynomial in $L$ times $(1+v^2)e^{-v^2}$ for $H''$,
negligible in that tail. In particular $\int|H''|\ll1$ and the boundary
terms vanish, proving (4).

The weights $\Lambda(m)/m$ have uniformly bounded sum per unit log interval
by the Chebyshev bound [PNT]. On $|\log m-d|\le U\sqrt D$ use the uniform
approximation in (4), with $U$ fixed, to replace $k_d(\log m)$ by
$G_D(\log m-d)$ in (3). Outside this range the absolute error is $O(1/U)$
for $U\ge1$ by the second estimate of (4). Thus the total error is $o(1)$
uniformly by then increasing $U$. Integrate over $d\in I$. The endpoint
argument of [the Gaussian argument](2026-12-11-bounded-zeros.md) §3 costs $O(1+\sqrt D)=o(R)$, and the proper
prime powers in $I$ cost $o(1)$. Each passing character therefore has
$\sum_{\log p\in I}w_p\chi(p)\le o(R)$. If all three pass this contradicts
(4) of [the Gaussian argument](2026-12-11-bounded-zeros.md), as required.

## 4. Checking explicit heights

For $0<E<1$, $K$ increases since

$$
K'(E)=\frac4{(1-E)^2}-\frac{2/5}{(1-E/5)^2}
                         -\frac{18/5}{(1+9E/5)^2}>0 .
$$

Also $K(E)-2=4E^2(65-9E)/((1-E)(5-E)(5+9E))$. To see the size of the gain one may use

$$
\pi>16(1/5-1/(3\cdot5^3)+1/(5\cdot5^5)-1/(7\cdot5^7))-4/239
     \gt314159/100000.
$$

This follows by the alternating series in $\pi=16\arctan(1/5)-4\arctan(1/239)$, itself obtained by tangent addition. The finite rational sum $\sum_{j=0}^{11}(314159/200000)^j/j!$ exceeds $25000/5197$, so $E<r^{2T}$ with $r=5197/25000$. Direct comparison of the fractions gives

$$
1/K(r)>0.41349,\qquad 1/K(r^2)>0.49532,\qquad 1/K(r^4)>0.49999 .
$$

These are lower bounds on the gains at heights $1/2,1,2$ respectively. The count obtained using any of them assumes the corresponding zero tests.
