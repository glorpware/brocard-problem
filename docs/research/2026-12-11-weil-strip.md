# A low-zero alternative for quadratic symbols of factorials

## 1. Statement

Let $X\to\infty$ and fix $1/2\le B<1$ and $C>1/\pi$. For a primitive nonprincipal quadratic character $\chi$ of conductor $q$ write $\rho$ for any **nonreal nontrivial** zero of its Dirichlet $L$-function. Consider the condition

$$
0<|\Im\rho|\le C\log\log X\quad\Longrightarrow\quad
 1-B\le\Re\rho\le B.                                                \tag{7}
$$

There is no constraint on real zeros or on higher zeros. The following statements are uniform in the character for fixed $B,C$. They can equally be read as unconditional alternatives forcing a nonreal zero outside the displayed strip at the indicated small height.

1. For $X=n$ an integer, suppose $\chi(p)\ne-1$ at every odd prime $p\le n$ with $v_p(n!)$ odd. Then (7) gives, for all sufficiently large $n$,

$$
\log q>
 \begin{cases}
 0.39\sqrt n & B=1/2,\\
 0.72 n^{1-B} & 1/2<B<1 .
 \end{cases}                                                       \tag{8}
$$

At $B=7/8$ the second constant can be replaced by $0.825$. The first constant uses two reproducible integer lower sums below. A short proof without them gives $0.36$ at $B=1/2$.
2. Suppose $\chi(p)\ne-1$ for every prime $p\le X$. Under (7),

$$
\log q\ge
 \begin{cases}
 (1-o(1))\sqrt X & B=1/2,\\
 (1/(1-B)-o(1)) X^{1-B} & 1/2<B<1 .
 \end{cases}                                                       \tag{9}
$$

The **prime condition** in (8) holds for every quadratic field admitting $n!$ as an integral ideal norm, since an inert prime has even valuation in such a norm. For coprime positive $a,b$ with $ab=n!/4$, take the characters of $-\operatorname{sf}(a)$ and $+\operatorname{sf}(b)$, the latter only if $\operatorname{sf}(b)>1$. Here $\operatorname{sf}$ is the squarefree part. At each odd prime with odd valuation require $(b/p)=1$ if $p\mid a$ and $(-a/p)=1$ if $p\mid b$. Then one character vanishes at $p$ and the other equals 1. This proves the prime condition for any such split. Brown solutions pass by $b=a+1$. The upper exception occurs at $n=7$, $a=35$, $b=36$. The nonreal zero hypothesis must be imposed separately for each character to deduce a conductor bound. N4.68 gave $0.17\sqrt n$ in the ideal-norm problem under full Dirichlet GRH including RH. We do not assume any zero hypothesis unconditionally or claim a numerical onset.

## 2. A transform positive on a strip

Write $a=B-1/2$, and use the bilateral transform

$$
\mathcal L g(z)=\int_{\mathbb R}g(x)e^{zx}\thinspace dx .
$$

Take a fixed bounded real function $g$ of compact support and bounded variation, nonzero in $L^2$. Require $g\ge0$ if $a>0$. Write $\widetilde h(x)=h(-x)$, $G=\mathcal L g$, $H=g\ast g$ and $g_\pm(x)=e^{\pm ax}g(x)$. Define the compactly supported even function

$$
k_X(x)=\frac{X^a(g_+\ast\widetilde g_+)(x)+X^{-a}(g_-\ast\widetilde g_-)(x)}
                   {\cosh(ax)},\quad
 K_X=\mathcal L k_X.
$$

It is Lipschitz with constant $O_g(X^a)$ by translation in $L^1$ of a bounded variation function. Its transform is $O_g(X^a/(1+|\Im z|^2))$ throughout $|\Re z|\le1/2$. Indeed its second distributional derivative is a finite measure of total variation $O_g(X^a)$ by convolution of the two first derivatives, then the product rule with a smooth factor on a fixed compact set. Also $G(z)=O_g(1/(1+|\Im z|))$ on any fixed vertical strip. On either boundary $\Re z=\pm a$,

$$
\Re K_X(a+it)=\Re K_X(-a+it)
     =X^a|G(a+it)|^2+X^{-a}|G(-a+it)|^2 .                         \tag{10}
$$

This uses the cosine transform of the even numerator after the denominator cancels.

Choose $1/C<\alpha<\pi$ and a small fixed $\epsilon>0$, and put

$$
M(z)=\exp(-\epsilon\cos(\alpha z)),\qquad
 V_X(z)=X^zG(z)^2+X^{-z}G(-z)^2 .
$$

For some $b>1/2$ with $\alpha b<\pi/2$,

$$
|M(u+it)|\le \exp(-\epsilon\cos(\alpha b)\cosh(\alpha t))
 \quad (|u|\le b).
$$

Use the even transform

$$
P_X=
 \begin{cases}
 M(K_X+V_X)&a=0,\\
 K_X+M V_X&a>0.
 \end{cases}                                                       \tag{11}
$$

If $a>0$, (10) gives $\Re P_X\ge0$ on the two boundary lines by the triangle inequality. The minimum principle gives this throughout the intervening strip, by decay on the horizontal sides of expanding rectangles at each fixed $X$. On the real axis $k_X\ge0$ and $G$ is real, so $P_X$ is nonnegative there as well. If $a=0$, $K_X(z)=2G(z)G(-z)$ and the sum $K_X+V_X$ is the square of $X^{z/2}G(z)+X^{-z/2}G(-z)$, real nonnegative on both the real and imaginary axes. The multiplier is positive there too.

## 3. Application of Weil's explicit formula

The following statements use H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press (2006), [DOI](https://doi.org/10.1017/CBO9780511618314), [§12.2, Theorem 12.13, (12.20)–(12.22)](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/16.0_pp_397_418_Explicit_formulae.pdf#page=14), and [§14.1, Theorem 14.5 and Corollary 14.7](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/18.0_pp_452_462_Zeros.pdf#page=5).

Let $H_\epsilon$ be the inverse transform of $M G^2$. This is a real function with

$$
|H_\epsilon(x)|+|H_\epsilon'(x)|\ll_{g,\epsilon,\alpha,b} e^{-b|x|},
 \qquad
 \sup_x e^{b|x|}|H_\epsilon(x)-H(x)|=o_{\epsilon\to0}(1).          \tag{12}
$$

In detail use the ordinary Fourier inversion integral $(2\pi)^{-1}\int M(it)G(it)^2e^{-itx}\thinspace dt$. Shift to $\Re z=b$ for positive $x$ and $-b$ for negative $x$, valid by the uniform transform decay. The derivative costs a factor $|z|$. For the difference use dominated convergence with the integrable majorant $2|G(\pm b+it)|^2$ and inversion for $G^2$. These inverse transforms have the stated bilateral transforms by Fourier inversion and analytic continuation to $|\Re z|<b$.

Write $k_X^\ast=k_X$ if $a>0$. At $a=0$ use the inverse transform of $M K_X$ instead, independent of $X$ and satisfying the analogous (12) with limit $2g\ast\widetilde g$. The inverse transform of $P_X$ is

$$
w_X(x)=k_X^\ast(x)+H_\epsilon(x-\log X)+H_\epsilon(-x-\log X).
$$

It is real and even. Apply Theorem 12.13 with its function $F(y)=2\pi w_X(-2\pi y)$. This satisfies the exponential integrability of both function and variation for $0<\delta_0<b-1/2$, continuity and the condition at zero by local Lipschitz continuity. We obtain

$$
\sum_\rho P_X(\rho-1/2)
  = w_X(0)\log q
  -2\sum_{m\ge1}\frac{\chi(m)\Lambda(m)}{\sqrt m}w_X(\log m)
  +O_{g,\epsilon,\alpha,b}(X^a).                                    \tag{13}
$$

Here $\Lambda$ is the von Mangoldt function. The conductor-independent gamma term has this size since $w_X(0)$ and the Lipschitz constant there are $O(X^a)$, and away from zero the gamma kernel decays exponentially while the function is uniformly $O(X^a)$. The principal-character residues are absent. The constant term in the coefficient of $\log q$ is

$$
w_X(0)=k_X^\ast(0)+O(X^{-b}),\quad
 k_X^\ast(0)=
 \begin{cases}
 2\Vert g\Vert_2^2+o_{\epsilon\to0}(1)& a=0,\\
 X^a\Vert g_+\Vert_2^2+X^{-a}\Vert g_-\Vert_2^2 &a>0 .
 \end{cases}                                                       \tag{14}
$$

We only need consider $\log q=O(X^{1-B})$ along a candidate sequence for a smaller bound. The sum in (13) converges absolutely by the displayed transform bounds and the zero count of Corollary 14.7, giving $O(T\log(qT))$ zeros with $|\Im\rho|\le T$ for $T\ge4$, including multiplicities. With the endpoint convention of Theorem 14.5 the two-sided count is at most $2N(T+1,\chi)$ by conjugation, also for zeros of height zero. At heights up to $T=C\log\log X$ each real part of a summand is nonnegative by (7), (10)–(11) and the real-axis argument. Above $T$, the terms from $K_X$ have absolute sum

$$
O(X^a\log(qT)/T)=o(\sqrt X)
$$

by dyadic decomposition. The remaining terms cost

$$
\ll X^{1/2}\exp(-c_{\epsilon,\alpha,b}(\log X)^{\alpha C})
             \log(qT)/T=o(1)
$$

since $\alpha C>1$. Thus the left side of (13) is bounded below by $-o(\sqrt X)$. This argument damps the translated test. Damping the entire transform when $a>0$ would require a separate sign argument in the strip.

The central part of the prime sum is $O(X^a)$ by fixed compact support or (12). The reflected part with argument $-\log m-\log X$ costs $O(X^{-b})$ since $b>1/2$. We conclude

$$
2\sum_{m\ge1}\frac{\chi(m)\Lambda(m)}{\sqrt m}
             H_\epsilon(\log(m/X))
 \le k_X^\ast(0)\log q+o(\sqrt X).                                    \tag{15}
$$

Replacing $H_\epsilon$ by $H$ here costs $o_{\epsilon\to0}(1)\sqrt X$ uniformly by (12), splitting into dyadic intervals on either side of $X$ and using $\sum_{m\le y}\Lambda(m)=O(y)$. The geometric ratio on the upper side is less than one precisely because $b>1/2$. Thus take $X\to\infty$ first and then $\epsilon\to0$.

## 4. The integral to be optimized

In the factorial case write $\Omega=\lbrace x:\lfloor e^{-x}\rfloor\text{ is odd}\rbrace$. In the initial-prime case write $\Omega=(-\infty,0]$. For any real number $u$ put

$$
J_x(u)=
 \begin{cases}
 u&x\in\Omega,\\
 -|u|&x\notin\Omega .
 \end{cases}
$$

In the compact support of $H(\log(m/X))$ one has $m\asymp_g X$. Proper prime powers cost $O_g(\log^2 X)$ in (15) with $H$. Primes dividing $q$ cost $O_g(X^{-1/2}\log q)$. Other primes in $\Omega$ have $\chi(p)=1$, since in the factorial application $p>\sqrt n$ eventually, and all other contributions are bounded below using $-|\cdot|$. By the [prime number theorem](https://dlmf.nist.gov/27.2#E3), applied on a compact interval with only finitely many discontinuities, the lower bound for the single sum with $H$, divided by $\sqrt X$, is

$$
A(g)+o(1),\qquad A(g)=\int e^{x/2}J_x((g\ast g)(x))\thinspace dx.
$$

Take $g(x)=e^{-ax}h(x)$ and $\tau=1-B$. Then (14)–(15) give

$$
\liminf \frac{\log q}{X^{1-B}}
 \ \ge\ (1+\mathbf1_{a>0})\thinspace
  \frac{\int e^{\tau x} J_x((h\ast h)(x))\thinspace dx}{\int h^2}.              \tag{16}
$$

This is for any sequence of eligible inputs tending to infinity. The bounded-ratio assumption imposed earlier suffices by passing to a subsequence realizing any finite lower limit.

For (9), take $h(x)=e^{\tau x}\mathbf1_{[-R,0]}(x)$. The ratio of integrals equals $\int_{-R}^0 e^{2\tau x}\thinspace dx$, tending to $1/(2\tau)$ as $R\to\infty$. Each test uses $R$ fixed. This proves (9).

## 5. A short exact test for factorials

Set $l=(\log2)/16$. Use a step function $h$ on 14 successive intervals of width $l$ starting at $-11l$, zero elsewhere. Its values are

$$
(2,4,6,8,10,11,12,12,11,10,8,6,4,2).
$$

It is symmetric about $-4l$. Hence $h\ast h$ is symmetric about $-8l$, supported within $14l$ of that center and nonnegative. Keep just $-16l\le x\le0$ as the good band up to endpoints, charging every other point negatively. After symmetry the exponential becomes $2^{-\tau/2}\cosh(\tau(x+8l))$. The centered band has hyperbolic cosine at least 1, the outside at most $\cosh(14l\tau)$. The ratio in (16) is at least

$$
\frac{2^{-\tau/2} l}{2\cdot970}
       (20912-1560\cosh(14l\tau)).                                \tag{17}
$$

In detail the energy is $970l$. Each product of entries numbered $i,j$ from 0 to 13 gives a triangle of area $l^2$ times that product, centered at $(i+j-21)l$. Its fraction in the band is one, one half, zero as $|i+j-13|$ is less than, equal to or above 8. Summing twice the inside and outside weights gives 20912 and 1560.

For $0<\tau\le1/2$, $\log2>.693$, $2^{-\tau/2}>.84$, $\cosh(14l\tau)<1.05$. Hence (17) exceeds $.36$. At $\tau=1/8$ the last two estimates improve to $.957$ and $1.004$, giving twice (17) above $.825$. The elementary bounds follow from the positive series $\log2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$ through $j=3$ with a geometric tail, squaring the rational lower estimates repeatedly, and the series for $\cosh$ using $\log2<.694$ and a geometric tail after the fourth power.

## 6. A signed test at the central line

Use $a=0$ and the 170 integer entries in the constant `COEFFICIENTS` of [the exact test](../../scripts/analytic/weil_weights.py), on successive intervals of width $h_0=1/50$ starting at $-3$. Denote them by $c_i$ for $0\le i<170$ and take $h$ to be this step function, zero outside. The code only verifies a fixed rational inequality. The following details give a finite certificate independent of any integration library.

The support of $h\ast h$ is contained in $[-6,4/5]$. At the nodes $x_j=-6+jh_0$ it equals $h_0 b_j$ with $b_j=\sum_i c_i c_{j-1-i}$ (out-of-range entries zero). Between nodes it is linear. Divide each interval into $Q=1024$ cells and put $R=2^{80}$. At a cell's two endpoints let $u,v$ be $Q/h_0$ times these linearly interpolated values, both integers. Enclose $R e^{x/2}$ throughout the cell by positive integers $l_0,r_0$ from below and above. Call the cell certified if $\lfloor R^2/l_0^2\rfloor=\lfloor R^2/r_0^2\rfloor$ is odd.

On a certified cell lower-bound the exponential times the interpolated value using the smaller of the two linear functions $l_0 z,r_0 z$ on $z\in[u,v]$ (or $[v,u]$), in the indicated units. Otherwise use $-r_0|z|$. These functions are concave. The average of their two endpoint values is a lower bound for the cell average. Sum twice these averages and divide by $100 R Q^2\sum c_i^2$ to lower-bound the ratio in (16). Alternatively use the minimum endpoint value, dividing their sum by $50 R Q^2\sum c_i^2$.

The first method propagates fixed-point enclosures from zero to the leftmost node and then rightwards, using $1+r\le e^r\le1/(1-r)$ and the reciprocal inequalities at $r=1/(100Q)$. Round outwards after each multiplication. The second method computes the degree 26 Taylor polynomial at each endpoint exactly by integer arithmetic. The absolute tail for $|x/2|\le3$ is at most $2\cdot 3^{27}/27!$. It uses the interval minimum and an independent computation of the nodal values.

Run the repository command `.venv/bin/python -O -I scripts/analytic/weil_weights.py`. The two exact lower ratios, rounded down after multiplication by $10^7$, are respectively 3902423 and 3903078. Both exceed $0.39$ in original units. The discrepancy between these two conservative estimates is allowed. Each calculation checks a sufficient finite inequality for the first line of (8) via (16). That refinement uses computed input. The $0.36$ inequality uses §5 alone. No numerical upper bound on the optimal test is asserted.

## 7. Interpretation

The gain from the narrow window (7) comes from an analytic multiplier of modulus at most one throughout a strip of half-width greater than $1/2$. It makes the contribution from higher zeros negligible for the translated test. The central majorant only needs an integrable tail. At $B=1/2$ positivity is an exact square, allowing signed weights. At fixed $B>1/2$ the two boundary contributions have different orders in $X$, explaining the factor two in (16). The statement for fixed $B>1/2$ is not uniform as $B$ decreases to $1/2$.
