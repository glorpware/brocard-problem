# Fixed heights with two arctangents

This changes only the transform in the fixed-height argument. All hypotheses and
sources are the same. In particular $0<\tau=1-B\le1/2$ and $T>0$ are fixed.
The conclusions concern three exceptional indices of distinct factorial squareclasses in
diameter $X^g\exp(-CR)$, with $C$ sufficiently large. One quotient character must
have a nonreal zero of absolute height at most $T$ outside the strip $[1-B,B]$.
If all relevant pairs pass the test, the count on $Z$ consecutive integers is
$O(1+ZX^{-g}\exp(CR))$. Constants can depend on all fixed parameters.

## Choices of exponent

* For any $0<c\le1$ one may take
  $$
  g=cT\min\{\arctan(\tau/(cT)),\ \pi/2-\tfrac12\arcsin c\}.        \tag{1}
  $$
  For example at $B=1/2$ and $c=\sqrt3/2$, under the stated zero test this improves the global exponent
  $3/4$ whenever $T>\sqrt3/(2\pi)$. Indeed the first term after multiplication
  by $cT$ increases with $T$ by differentiation, as does the second. At the
  threshold the second equals $1/4$ and the first exceeds it since
  $2\pi/3>\sqrt3$.
* For any $k>1$ set $r=\min(\tau/T,2)$ and choose
  $$
   a\ge\max\left(0,\frac{2k}{k^2-1}-1,\
         \frac{\pi-4\arctan r+2\arctan(r/k)}r\right).
  $$
  One may take
  $$
           g=\frac{\pi T}{a+4-2/k}.                               \tag{2}
  $$
  In particular at $B=1/2$, the following rational choices work.

  | $T$ | $k$ | $a$ | lower bound for $g$ |
  |---|---|---|---|
  | $32/125$ | $57/25$ | $87/1000$ | $0.2505$ |
  | $1/2$ | $8/5$ | $28/25$ | $0.405$ |
  | $1$ | $61/50$ | $413/100$ | $0.484$ |

  These bounds can be checked with rational arithmetic. In order down the table,
  the last expression in the maximum is less than $0.086$, $1.118$, $4.1299$.
  For example use $\pi=4(\arctan(1/2)+\arctan(1/3))$ by the tangent addition
  formula. For $x>1$ reduce by $\arctan x=\pi/2-\arctan(1/x)$, then for
  $1/2<x\le1$ use $\arctan x=\pi/4+\arctan((x-1)/(x+1))$.
  On arguments of magnitude at most $1/2$ the first twelve terms of the
  alternating Taylor series have error at most $2^{-25}/25$.
  The first row shows an improvement whenever the strip test holds through
  height $0.256$, including when a larger height is available. These are
  explicit choices, with no assertion of optimality.

## The common transform argument

Here is the form needed to reuse the calculation of [arctangent](2026-12-11-arctangent.md). Let $F_0$
be holomorphic on the right half-plane, real on the positive axis, analytic
near zero with $F_0(s)=s-b s^3+O(s^5)$, $b>0$. Require
$$
 \begin{split}
 \Re F_0(u+it)&\ge0 &&(u>0),\\
 \Re F_0(u+it)&\ge g &&(u>0,\ u\ge\tau\ \text{or } |t|\ge T),\\
 \Re F_0(u+it)-F_0(u)&\gg u\min(t^2,1) &&(0<u\le u_0,\ t\in\mathbb R)
 \end{split}                                                      \tag{3}
$$
for a sufficiently small fixed $u_0>0$. In the second line $u>0$ is required
in both alternatives. Assume $g\le\tau$.

In the notation of [arctangent](2026-12-11-arctangent.md) let $\delta=L^{-1/4}$, and use
$$
 F(s)=\frac{F_0(s+\delta)-F_0(\delta)}{F_0'(\delta)},\qquad
 D=-L F''(0)/2.
$$
Then $F'(0)=1$, $D\sim 3b L\delta$, and on $\Re s>-\delta$ the real part
is bounded below by $-O(\delta)$, improving to $g-O(\delta)$ in the second
range of (3). These bounds imply the contour bounds for $Q_d(s)$ and (A2).
On the contours $u=1/2$ and $u=2$ use $g-O(\delta)$ in place of $F(u)$
when bounding the gamma and reflected terms. For $|u|\le D^{-1/2}=o(\delta)$,
the third inequality gives $\Re F(u+it)-F(u)\gg\delta\min(t^2,1)$, and
$F(s)=s-(D/L)s^2+O(|s|^3)$ uniformly near zero. These are precisely the
estimates in (A4), with $LD^{-3/2}=o(1)$. Thus the proof of (A3)–(A4)
and the integration over $I$ apply as written.

## Verification for one arctangent

Write $R_j(x,t)=\Re\arctan((x+it)/j)$ for $x,j>0$. By the argument formula
in [arctangent](2026-12-11-arctangent.md) this is half the argument in $(0,\pi)$ of
$j^2-x^2-t^2+2ijx$. It increases with $|t|$ and has derivative
$$
 \partial_t R_j(x,t)=\frac{2jxt}{((j-t)^2+x^2)((j+t)^2+x^2)}.     \tag{4}
$$
Take $F_0(s)=cT\arctan(s/(cT))$. At $|t|\ge T$ the real part of the argument's
input is nonpositive, and $x^2+t^2-c^2T^2\ge2xT\sqrt{1-c^2}$. This gives
$R_{cT}\ge\pi/2-\tfrac12\arcsin c$, also at $c=1$ by the nonpositive real part.
At $x\ge\tau$ use monotonicity in $|t|$. The last bound of (3) follows by (4)
for small $|t|$ and monotonicity thereafter. The cubic coefficient has
$b=1/(3c^2T^2)$, proving (1).

## Verification for two arctangents

Put
$$
 f(z)=a z+4\arctan z-2\arctan(z/k),\qquad
 D_0=a+4-2/k,\qquad F_0(s)=\frac{T}{D_0}f(s/T).
$$
Here $b=(4-2/k^3)/(3D_0 T^2)>0$. For $z=x+it$ with $x>0$ it suffices to
consider $t\ge0$. Since $R_1\ge R_k\ge0$ by the argument formula, $\Re f\ge0$.

On $t=1$ the same formula gives
$$
 \Re f(x+i)=\pi+a x+2\arctan(x/2)
          -\arctan(x/(k-1))-\arctan(x/(k+1)).
$$
The concave function $v\mapsto\arctan(xv)$ on $v>0$ lies below its tangent
at $1/2$. Consequently this expression is at least
$\pi+a x-x(2k/(k^2-1)-1)/(1+x^2/4)\ge\pi$.

It follows that $\Re f\ge\pi$ for $t\ge1$ throughout $x>0$ by the harmonic
minimum principle. Indeed on $x\downarrow0$, $1<t<k$ the limit is $2\pi$,
and for $t>k$ it is $\pi$. At the corner $(0,1)$ the lower limit in this region
is at least $\pi$ since $R_1\ge\pi/4$ there and $R_k\to0$. At $(0,k)$ use
$R_1\to\pi/2$ and $R_k\le\pi/2$. As $|z|\to\infty$ both $R_j$ tend to
$\pi/2$ uniformly, and $ax\ge0$. Thus any sublevel below $\pi$ bounded
away from $\pi$ would achieve an interior minimum.

On $0<t<1$, $0<x\le2$, (4) gives $\partial_t R_k/\partial_t R_1\le 2$.
For $k\le2$ use the bound $k$ since both denominator factors increase.
For $k\ge2$ the ratio is at most $k(4+x^2)/(k^2+x^2)\le2$ since
$(k-2)(2k-x^2)\ge0$. Therefore $\Re f(r+it)\ge f(r)\ge\pi$ by the choice
of $a$. The minimum principle applied on $x\ge r$, $|t|\le1$ now gives
$\Re f\ge\pi$ there too. Also $f'(x)\le D_0$ for real $x\ge0$ by
$4x^2/(1+x^2)\ge 2x^2/(k(k^2+x^2))$, so $g\le rT\le\tau$.

For sufficiently small $x,t>0$ the derivative ratio in (4) is at most
$3/2$ by its limiting value $1/k^3$. Thus
$\partial_t\Re f(x+it)\gg x t$ there. Integrating gives the last bound of
(3) locally, and monotonicity through $t=1$ followed by the uniform lower
bound $\pi$ proves it on the rest of the line for sufficiently small $x>0$.
This verifies (2).
