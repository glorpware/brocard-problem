# A limitation of the fixed-height transform criterion

We bound the exponent available from the sufficient conditions (3) in
[arctangent-heights](2026-12-11-arctangent-heights.md). Other applications of an explicit formula could be stronger.

Suppose $F_0$ is holomorphic on $\Re s>0$, analytic near $0$, with $F_0(0)=0$
and $F_0'(0)=1$. Suppose $\Re F_0\ge0$ on this half-plane and
$\Re F_0\ge g$ on the three sides $x=\tau$ or $|t|=T$ of the rectangle
$0<x\le\tau,\ |t|\le T$, where $s=x+it$ and $g,\tau,T>0$. Then

$$
g\le \frac{\tau}{1+2\sum_{j\ge1}\operatorname{sech}(j\pi T/\tau)}
   = \frac{T}{1+2\sum_{j\ge1}\operatorname{sech}(j\pi\tau/T)}
   <\min(\tau,T).                                                \tag{1}
$$

In particular this criterion for the exponent $1-g$ cannot improve $3/4$
at $T\le1/4$. For $\tau=1/2$ and $T=32/125$ the bound is less than $0.254$,
compared to the achieved $g>0.2505$. Indeed $e^{125\pi/64}<500$ by
$125\pi/64<6.15$, $e<2.72$ and $e^{0.15}<1/0.85$, so the second denominator
exceeds $1+4/501$. The elementary bounds on $e$ follow from its series
through degree five with a geometric tail, and $\pi<22/7$ follows for
example by integrating $x^4(1-x)^4/(1+x^2)$ from zero to one.

To prove (1), compare $\Re F_0/g$ with the harmonic function

$$
U(x,t)=\frac x\tau+\frac2\pi\sum_{j\ge1}
 \frac{\sin(j\pi x/\tau)}j
 \frac{\cosh(j\pi t/\tau)}{\cosh(j\pi T/\tau)}.
$$

It converges with derivatives locally uniformly for $|t|<T$ and has values
zero and one on the open vertical sides. It is bounded and tends to one
on each open horizontal side. To see the latter facts put
$r=e^{-\pi(T-|t|)/\tau}$, $\theta=\pi x/\tau$ and replace the hyperbolic
quotient by $r^j$. The error in the quotient is $O(e^{-j\pi T/\tau})$,
continuous up to the boundary and zero at $|t|=T$. The remaining sine
series is $\arg(1-r e^{-i\theta})$ before multiplication by $2/\pi$,
by the logarithm series, and tends to $(\pi-\theta)/2$ for $0<\theta<\pi$.

The minimum principle gives $\Re F_0/g\ge U$. The corners require no
continuity assumption. Add to the difference $\epsilon$ times the sum over
all four corners $c$ of $\log(M/|s-c|)$, with $M$ larger than the rectangle's
diameter. The resulting harmonic function has nonnegative lower limits at
every boundary point, since $U$ is bounded, and then let $\epsilon$ decrease
to zero. Dividing by $x$ on $t=0$ and taking the limit from the right proves
the first bound in (1).

For the equality, for $a>0$ the period-one sum
$\sum_{n\in\mathbb Z}\operatorname{sech}(\pi a(x+n))$ has Fourier coefficients
$a^{-1}\operatorname{sech}(\pi m/a)$ at integers $m$. In fact integration after
unfolding and rescaling uses

$$
\int_{\mathbb R}\frac{e^{-2\pi i v y}}{\cosh(\pi y)}\thinspace dy
     =\frac1{\cosh(\pi v)}.
$$

Shift the integral up by $i$. The vertical edges tend to zero and the sole
pole at $i/2$ has residue $e^{\pi v}/(\pi i)$, giving the factor
$2e^{\pi v}/(1+e^{2\pi v})$. The coefficients decay exponentially, so the
Fourier series equals the continuous periodic function everywhere, for example
by taking the Fejér means. Evaluate at zero with $a=T/\tau$ to obtain (1).
