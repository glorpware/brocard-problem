# An arctangent test at fixed height

We replace the broad Gaussian estimate
in the fixed-height case of [bounded-zeros](2026-12-11-bounded-zeros.md). We use only that note's notation,
elementary sign argument and the same opened sources [MV], [PNT], [ES].
Neither counting conclusion is an input.

Fix $1/2\le B<1$, $\tau=1-B$ and **any fixed** $T>0$. In the first conclusion
of [bounded-zeros](2026-12-11-bounded-zeros.md) we may take

$$
g=T\min\lbrace\arctan(\tau/T),\thinspace\pi/4\rbrace.                               \tag{A1}
$$

In particular, at $B=1/2$ this improves the exponent $3/4$ of B5.38 for every
fixed $T>1/\pi$, subject to the stated restriction on nonreal zeros. At $T=1/2$
the dyadic count under that hypothesis is $O(X^{1-\pi/8}e^{CR})$, and at $T=1$
it is $O(X^{1-\arctan(1/2)}e^{CR})$. Constants may depend on $C_0,B,T$.
The unconditional assertion is that three distinct classes of exceptional
indices in a window of diameter $X^g e^{-CR}$ force a nonreal zero violating
the test for one of the three quotient characters.

## The transform

Let $\delta=L^{-1/4}$, $A=(T^2+\delta^2)/T$. For $\Re s>-\delta$ set

$$
F(s)=A\left(\arctan\negthinspace\frac{s+\delta}{T}-\arctan\negthinspace\frac{\delta}{T}\right),
 \qquad Q_d(s)=\exp(-dF(s)+s^2),\qquad d\in I=[L-JR,L-R].
$$

Use the analytic branch of $\arctan$ on the right half-plane real on its positive
axis. Indeed for $a>0$ the difference of principal logarithms of $1+i(a+ib)$
and $1-i(a+ib)$ divided by $2i$ gives

$$
\Re\arctan(a+ib)=\tfrac12\operatorname{Arg}(1-a^2-b^2+2ia)
 \quad(0<\operatorname{Arg}<\pi).
$$

The difference of arguments lies in $(0,\pi)$ since its sine is positive and
the two arguments lie on opposite sides of zero. Thus this real part increases
with $b^2$, and is at least $\pi/4$ when $|b|\ge1$. Consequently for
$u\ge0$ we have $\Re F(u+it)\ge F(u)$ and

$$
\Re F(u+it)\ge g-O_T(\delta)\qquad
       \text{if }u\ge\tau\ \text{or } |t|\ge T .                 \tag{A2}
$$

Use $A\ge T$, $A\arctan(\delta/T)=O_T(\delta)$, and (A1).

Define the real function

$$
k_d(x)=\frac1{2\pi}\int_{\mathbb R}Q_d(it)e^{itx}\thinspace dt .
$$

On any closed finite substrip of $\Re s>-\delta$, $Q_d(u+it)$ is bounded
by a parameter-dependent constant times $e^{-t^2}$. The contour can be
shifted to $u=-\delta/2$ for $x\ge0$ and to $u=2$ for $x\le0$, replacing
the integrand by $Q_d(u+it)e^{(u+it)x}$. The same shifts hold for the derivative.
Fourier inversion on the imaginary axis and analytic continuation give
$\int k_d(x)e^{-sx}\thinspace dx=Q_d(s)$ for $-\delta/2<\Re s<2$.

Use the even function

$$
w_d(x)=e^{-x/2}k_d(x)+e^{x/2}k_d(-x).
$$

It and its derivative decay as $O_{d,\delta,T}(e^{-(1/2+\delta/2)|x|})$
for large $X$ by the two shifts. The bilateral transform evaluated at
$\rho-1/2$ is $Q_d(1-\rho)+Q_d(\rho)$.
The contour $u=1/2$ gives the uniform bound

$$
\Vert w_d\Vert_\infty+\Vert w_d'\Vert_\infty\ll e^{-dF(1/2)},
$$

by integrating $(1+|t|)e^{-t^2}$ and using $\Re F(1/2+it)\ge F(1/2)$.
The contour $u=2$ gives $|k_d(-\log m)|\ll m^{-2} e^{-dF(2)}$ for $m\ge1$.

## Prime sum

Let $\chi$ be any of the three quotient characters in the statement, of
conductor $q$, and suppose it passes the test at height $T$. Then
$\log q\ll L X^g e^{-CR}$. Apply [MV, Theorem 12.13, (12.20)–(12.22)]
to $2\pi w_d(-2\pi y)$. The preceding decay and the smoothness of $w_d$
verify all test hypotheses with, for example, $\delta_0=\delta/4$.
Exactly as in (6) of [bounded-zeros](2026-12-11-bounded-zeros.md), we obtain

$$
2\sum_m \frac{\chi(m)\Lambda(m)}m k_d(\log m)
 =w_d(0)\log q-\sum_\rho (Q_d(\rho)+Q_d(1-\rho))
       +O(e^{-dF(1/2)}+e^{-dF(2)}).
$$

The reflected term on the prime side costs $O(e^{-dF(2)})$ by the shift to
two and convergence of $\sum_m\Lambda(m)/m^2$. Both transforms are positive
on real zeros, with a minus sign on the right. Every nonreal zero has both
$u=\Re\rho$ and $u=1-\Re\rho$ at least $\tau$, or else $|\Im\rho|>T$.
Thus (A2) bounds the nonreal zero contribution in absolute value by

$$
\ll \log(2q)\exp(-dg+O_T(d\delta)).
$$

Indeed $|e^{s^2}|\le e^{1-t^2}$ on the full zero strip, and the zero
count in [MV, Theorem 14.5 and Corollary 14.7] bounds the sum of these
Gaussian weights by $O(\log(2q))$. The conductor and error terms satisfy
the same estimate. Since $d=L+O(JR)$ and $L\delta=R$, choosing $C$ large
in terms of $J,T$ gives the uniform one-sided bound

$$
\sum_m \frac{\chi(m)\Lambda(m)}m k_d(\log m)\le o(1).            \tag{A3}
$$

## Returning to the interval of primes

Although $k_d$ need not be nonnegative, the translation to $d$ leaves
a Gaussian to sufficient accuracy. Put $D=L\delta/(T^2+\delta^2)$,
so $D\asymp_T L^{3/4}$. Uniformly for $d\in I$ we have

$$
\begin{split}
 \sqrt D\thinspace|k_d(d+\sqrt D\thinspace x)|&\ll_T e^{-|x|},\\
 \sup_{x\in\mathbb R}
 \left|\sqrt D\thinspace k_d(d+\sqrt D\thinspace x)
       -(4\pi)^{-1/2}e^{-x^2/4}\right|&=o_T(1).
 \end{split}
\tag{A4}
$$

Here are details. In a neighborhood of zero of radius depending only on $T$,
the analytic continuation from the right gives

$$
F(s)=s-\frac{\delta}{T^2+\delta^2}s^2+O_T(|s|^3),
$$

since $F'(s)=(T^2+\delta^2)/(T^2+(s+\delta)^2)$.
For $|u|\le D^{-1/2}=o(\delta)$ we have

$$
\Re F(u+it)-F(u)\gg_T \delta\min(t^2,1).
$$

Indeed for $|t|\le1$ differentiate the argument formula with respect to $b^2$.
The derivative after halving is $a/((1-a^2-b^2)^2+4a^2)$, with
$a=(u+\delta)/T\asymp_T\delta$ and $b=t/T$. For larger $t$ use monotonicity.
In the contour integral for $k_d(d+\sqrt D\thinspace x)$ shift to
$u=-\operatorname{sgn}(x)/\sqrt D$. The real prefactor is bounded by

$$
\exp\big(d(u-F(u))+u^2-|x|\big)\ll_T e^{-|x|}
$$

by Taylor expansion and $L D^{-3/2}=o(1)$. The remaining integral is
$O_T(D^{-1/2})$ by the preceding inequality and $e^{-t^2}$. This proves
the first line.

On the original contour put $t=v/\sqrt D$. The centered transform
$Q_d(iv/\sqrt D)e^{idv/\sqrt D}$ tends uniformly on each bounded $v$-interval
to $e^{-v^2}$ by the same expansion, since $d/L\to1$ and $L D^{-3/2}=o(1)$.
For $|v|\le\sqrt D$ its modulus is at most $e^{-c_T v^2}$, and the integral
in $v$ outside this range is $O_T(\sqrt D e^{-c_T D})$ by the bounds just
proved. Convergence in $L^1(dv)$ gives the second line of (A4) uniformly in
$x$ by Fourier inversion.

It follows that

$$
\sum_m\frac{\Lambda(m)}m
 \left|k_d(\log m)-G_D(\log m-d)\right|=o_T(1)
$$

uniformly for $d\in I$. On $|\log m-d|\le U\sqrt D$ use the second line of
(A4) and the bounded mass in each unit log interval, first with $U$ fixed.
The remaining tails are $O_T(e^{-cU})$ by the first line and the Gaussian
bound, so then let $U$ increase. Inserting this comparison into (A3) gives
a uniform upper bound $o(1)$ for the Gaussian sum, with $D$ independent of
$d$. Integrating over $I$ and using the endpoint estimate of [bounded-zeros](2026-12-11-bounded-zeros.md)
§3 costs $O(1+\sqrt D)=o(R)$. After discarding the proper prime powers as
there, each character therefore satisfies
$\sum_{\log p\in I}w_p\chi(p)\le o(R)$. Together these contradict (4) of that
note. This proves (A1) and the claimed alternative.
