# A second valuation digit and a one-third order cutoff

## 1. Statement

Use the notation of [the first character estimate](2026-12-11-growing-orders.md) §1. For fixed

$$
\frac13<\alpha<\frac12,\qquad 0<u<\frac{1-\alpha}2,
 \qquad P=X^\alpha,
$$

the estimate (1) there still holds, with a possibly smaller power saving. The conclusion remains uniform in a single choice of $2\le H\le X^u$, with an exceptional set that may depend on $H$. Thus that estimate applies for each prescribed test of orders dividing $H\le X^u$ for every fixed $0<u<1/3$, using a suitable band. In particular for each fixed $0<c<1/3$, at almost every index $n$ there are at least $2^{n^\eta}$ distinct wrong assignments passing *all* the tests of order at most $c\log n$, for every fixed $0<\eta<1-3c$. For $c\ge1/4$ use the least common multiple argument of [the first character estimate](2026-12-11-growing-orders.md) with $c<u<1/3$, $1/3<\alpha<\min(1/2,1-2u)$ and $0<\eta<\alpha-u$. For $c<1/4$ see the end of §5.

Here $P^2<X<P^3$ changes the problem. The exact factorial exponent now reads

$$
e_p=\lfloor n/p\rfloor+\lfloor n/p^2\rfloor
$$

for $X\le n<2X$, $P<p\le2P$, for $X$ large. We retain both floors. Frequencies from different primes can cluster too closely to apply the spacing estimate (3) of that note. We count near pairs by a planar lattice argument instead.

Use $X^{o(1)}$ for losses bounded by each fixed positive power for sufficiently large $X$, uniformly in the parameters with $\alpha,u$ fixed. The following three quantities are each bounded by a fixed negative power of $X$:

$$
H/P,\qquad H^2P/X,\qquad P^2/X.
 \tag{6}
$$

Fix a sufficiently small $\kappa>0$ depending only on the gaps in (6) and put $T=X^\kappa$. All fixed losses $T^A$ below can be absorbed by choosing $\kappa$ once sufficiently small. In particular $TH=o(P)$. Use

$$
R=1+\lceil4HP^2/X\rceil,\qquad
 \mathcal P=\lbrace p:P<p\le2P\rbrace,\qquad D=|\mathcal P|\asymp P/\log P .
$$

## 2. A planar lattice estimate

Let $a,b\in\lbrace0,\ldots,H-1\rbrace$ and let $f$ be a real function on $[1/2,2]$ of the form $f(r)=A r-B/r$ with $|A|,|B|\le 2TH$. Let $d=\gcd(a,b,H)$ and $D_0=H/d$. The number of triples $(p,q,m)$ of **integers** satisfying

$$
P<p,q\le2P,\quad m\equiv a q-bp\pmod H,\quad
 |m+f(q/p)|\le R
$$

is at most

$$
T X^{o(1)}(1+R)P^2/D_0.                      \tag{7}
$$

No primality or distinctness is needed for (7).

For fixed $m$ the congruence, if soluble, defines a translate of a planar integer lattice $\Lambda$ of index $D_0$, the kernel of the indicated linear map. The set of allowed slopes $r=q/p$ is a union of at most two closed intervals (possibly points), by monotonicity on the two sides of the possible critical point. The family of all the resulting intervals $J$, indexed also by $m$, has multiplicity $O(1+R)$ and cardinality $O(TH+R)$. Each cuts out a convex region in the indicated square of area $O(P^2|J|)$. If the points of the translate there are noncollinear, triangulate their convex hull using all points as vertices. With $k\ge3$ points there are at least $k-2$ nondegenerate triangles, by first triangulating the extreme polygon and inserting points one at a time, subdividing edges when needed. Every triangle has area at least $D_0/2$ by the determinant of two independent lattice differences. Summing the resulting bounds gives $O((1+R)P^2/D_0)$.

It remains to count the collinear cases. The cost of one point per interval is acceptable since $D_0\le H\le P$. For each interval with at least two collinear points, choose a shortest nonzero lattice vector $v$ parallel to their line, with either orientation, and write $s=|v|$ for its Euclidean length. There are at most $1+O(P/s)$ such points. If $s>D_0$, the total extra cost is $O((TH+R)P/D_0)$, as required.

For $s\le D_0$ let $\delta_v(r)$ be the angular distance modulo $\pi$ from $v$ to the direction $(1,r)$, and $d_J=\min_{r\in J}\delta_v(r)$. The extra number after the first point is at most

$$
O\left(\frac P s \min(1,|J|/d_J)\right),
$$

using 1 in the minimum when $d_J=0$. Indeed the determinant of two extreme points in these coordinates is at most $4P^2|J|$ and at least a constant times $P$ times their separation times $d_J$, by taking the determinant with their difference. Consecutive points are at distance at least $s$.

For a fixed $v$, the sum of the minima over the entire interval family is $O((1+R)\log X)$. To see this, at most $O(1+R)$ intervals have $d_J<X^{-10}$ since the corresponding slopes are within $O(X^{-10})$ of each other and $\sup|f'|\ll TH$. For the rest the minimum is at most a constant times $\int_J dr/\delta_v(r)$, since $\arctan r$ is 1-Lipschitz. Sum by the multiplicity bound and use $d(\arctan r)/dr\ge1/5$ on this range. Finally,

$$
\sum_{v\in\Lambda,\ 0<|v|\le D_0}\frac1{|v|}\ll\log(2D_0).
$$

On each dyadic ball of radius $S\in[1,2D_0]$, collinear points number $O(S)$ by integrality, and otherwise the same triangulation bounds their number by $O(1+S^2/D_0)=O(S)$. The collinear contribution is therefore bounded as in (7). This proves the estimate.

## 3. Smoothing just the high digit

Use a nonnegative smooth function $w$ supported in $[-2,3]$ with $0\le w\le1$ and $\Vert w^{(j)}\Vert_\infty\ll_j X^{j\kappa/2}$ at every fixed order. Write

$$
\Phi_p^w(n)=\sum_{d\in\mathbb Z} w(n/p^2-d)
      \mathbf1_{H\mid\lfloor n/p\rfloor+d}.
$$

We will use two such functions $w_-,w_+$ bracketing the indicator of $[0,1)$, with $\int w_\pm=1+O(X^{-\kappa/2})$. Take a smooth transition on intervals of length $X^{-\kappa/2}$ at both ends, with the smaller support inside $[0,1]$ and the larger containing that interval. We also use $w_-^2$, and fixed smooth upper envelopes equal to 1 throughout $[-1,2]$. In each use $w$ is common to all primes.

Suppose $K_p$ is a function modulo $p$ bounded in absolute value by 1. For $b=0,\ldots,H-1$, put

$$
c_{p,i}=\frac1p\sum_{r=0}^{p-1} K_p(r)\mathrm e(-ir/(Hp)),\qquad i\equiv b\pmod H,\quad -Hp/2<i\le Hp/2 .
$$

Then

$$
H\Phi_p^w(n) K_p(n)=
 \sum_{b=0}^{H-1}
 \sum_{i\equiv b\ (H)}c_{p,i}
 \sum_{z\in\mathbb Z}\widehat w(z+b/H)
 \mathrm e\left(\left(\frac i{Hp}+\frac{Hz+b}{Hp^2}\right)n\right),
 \tag{8}
$$

with $i$ in the displayed range, $\widehat w(t)=\int_\mathbb R w(x)\mathrm e(-tx)\thinspace dx$. Indeed expand the congruence additively. The first factor $K_p(n)\mathrm e(b\lfloor n/p\rfloor/H)$ has exactly the finite Fourier expansion over the indicated $i$. The second is obtained by periodizing $w(x)\mathrm e(-bx/H)$ and restoring the phase $\mathrm e(bx/H)$ at $x=n/p^2$. Repeated integration by parts gives rapid enough decay to retain only $|z|\le T$ with pointwise error $O(X^{-10})$ in (8). For example sum the estimate $O_j(X^{j\kappa/2}|z|^{-j})$ over the tail and absorb the polynomially many other indices by taking $j$ sufficiently large.

For a finite exponential sum over frequencies $\theta$, the mean square over $0\le n\le 2X$ normalized by $X$ is at most an absolute constant times

$$
\sum_{\Vert\theta-\theta'\Vert\le 1/X}|a_\theta a_{\theta'}|.
 \tag{9}
$$

Frequencies may be listed with repetition. To prove this convolve the discrete measure of coefficients on the circle with the indicator of $[-1/(16X),1/(16X)]$. Its Fourier coefficients are the sums in question up to sign and the factor $\int_{-1/(16X)}^{1/(16X)}\mathrm e(nt)\thinspace dt$, of modulus at least $c/X$ for $|n|\le2X$. Apply Parseval and bound interval overlaps by $1/(8X)$, zero beyond distance $1/(8X)$.

We give two uses of (8)–(9). In each, $|\gamma_p|\le1$ are arbitrary fixed coefficients, $C$ in an exponent $T^C$ denotes an absolute constant that can be enlarged, and $\Vert\cdot\Vert$ denotes the root mean square normalized by $X$ on any subset of $[0,2X]\cap\mathbb Z$.

## 4. The estimates for pure floors and polynomial characters

For $K_p=1$ we claim

$$
\left\Vert\frac1D\sum_{p\in\mathcal P}\gamma_p
       (H\Phi_p^w-\widehat w(0))\right\Vert^2
 \ll T^C X^{o(1)}\left(\frac{HR}P+\frac{P^2}X\right).
 \tag{10}
$$

The term $i=z=0$ has been subtracted. One has $|c_{p,i}|\ll\min(1,H/|i|)$ for nonzero $i$, by geometric summation. Sum first for fixed $z$ by the triangle inequality, costing at most $O(T^2)$ in the squared norm. For any one prime the frequencies indexed by $i$ have spacing at least $1/(3HP)$ for large $X$, since the residual shifts with different residues $b$ differ by at most $1/p^2$ for the same $z$. Therefore the same-prime terms in (9) contribute $O(H/D)$ after averaging. The sum of squares of the $c_{p,i}$ is $H$ here by Parseval separately for each $b$.

Now take distinct $p,q$. For fixed $z$, terms with $i=0$ cannot be close to a term with nonzero $i'$ since $TH=o(P)$ and $HP=o(X)$. If both are zero then $z\ne0$ and $|z/p^2-z/q^2|\le1/X$ implies $|p-q|\ll P^3/X$. Their cost after division by $D^2$ is at most $X^{o(1)}(1/P+P^2/X)$.

Denote the two remaining nonzero indices by $i,j$. No wrapping around the circle can contribute a pair across the endpoints $\pm1/2$. The unshifted frequency $i/(Hp)$ exceeds $-1/2$ by at least $1/(2Hp)\ge1/(4HP)$, and the same holds at $q$. Both upper endpoints are at most $1/2$ and both perturbations are $O(T/P^2)=o(1/(HP))$. Also $1/X=o(1/(HP))$. Write $A=Hz+(i\bmod H)$ and $B=Hz+(j\bmod H)$. A necessary condition for closeness is

$$
|iq-jp+A q/p-B p/q|\le R.                              \tag{11}
$$

Here $R\ll H$ and $|A|+|B|\ll TH$. Since $TH=o(P)$, $i,j$ have like sign and comparable sizes, say $|i|,|j|\asymp K$ on a dyadic range. Their ratio $j/i$ differs from $q/p$ by $O(TH/(KP))$. Replacing $q/p$ in $A q/p-B p/q$ by $j/i$ therefore costs $O(T^2H^2/(KP))$. For each fixed $i,j$, the integer $iq-jp$ lies in an interval of length $O(R+T^2H^2/(KP))$ and is a multiple of $g=\gcd(i,j)$. Each value allows at most $O(1+Pg/K)$ pairs of integers $p,q$ by the general solution of a linear equation. Thus the number of near pairs on this dyadic range is at most

$$
X^{o(1)}\big(K^2(1+R+T^2H^2/(KP))+PK(1+R+T^2H^2/(KP))\big)
$$

by $\sum_{|i|,|j|\asymp K}\gcd(i,j)\ll K^2\log(2K)$, from summing common divisors. Multiply by $O(\min(1,H/K)^2)$ and divide by $D^2$. This gives at most $T^C X^{o(1)} HR/P$ since the terms with $R$ are largest around $K=H$, and the terms with $T^2H^2/(KP)$ cost $O(T^2 H^2/P^2)$ up to $X^{o(1)}$. This proves (10).

For $1\le h\le T$, take $K_p$ to be any combination of the nonprincipal characters at $\prod_{j=1}^h(n+j)$ with total absolute coefficient at most one, as in [the first character estimate](2026-12-11-growing-orders.md) §4. In this case

$$
\left\Vert\frac1D\sum_p\gamma_p H\Phi_p^w K_p\right\Vert^2
 \ll T^C X^{o(1)} HR/P.                                \tag{12}
$$

All $|c_{p,i}|\ll h\log P/\sqrt P$ by the same mixed Weil bound and interpolation as in (5) there. The diagonal over primes again costs $O(H/D)$ at each $z$ by spacing and Parseval. For distinct primes use (11) also allowing zero indices. For fixed residues $a=i\bmod H,b=j\bmod H$ and fixed $p,q,m=iq-jp$, there are at most a bounded number of such $i,j$. Indeed differences are multiples of $(p,q)$ since $p,q$ are distinct primes, and the multiplier is divisible by $H$ since $p,q>H$. The indices lie in intervals of lengths $O(Hp),O(Hq)$. We can therefore apply (7) for each residue pair, with $A=Hz+a,B=Hz+b$. By

$$
\sum_{0\le a,b<H}\gcd(a,b,H)
 \le H^2\sum_{d\mid H}1/d\ll H^2\log(2H),
$$

the total pair count is $\ll TX^{o(1)} P^2 H(1+R)$. Multiply by $O(h^2\log^2 P/P)$, divide by $D^2$ and absorb the sum over $z$ as above. This proves (12).

## 5. Returning to the exact count

By (6) both right sides in (10) and (12) are $O(X^{-\delta_0})$ for some $\delta_0>0$ if $\kappa$ is chosen sufficiently small. Let $I_p$ now denote the indicator $H\mid e_p$. For the smooth lower count use the weight $\Phi_p^{w_-}(n)$ in place of $I_p(n)$ and use the same local tests on $-U_p$. The total difference, after normalization by $H/D$, is bounded by $D^{-1}\sum_p H(\Phi_p^{w_+}-\Phi_p^{w_-})$. This is $O(X^{-\delta_1})$ in root mean square by (10), for some $\delta_1>0$. The principal part of the lower count after the same normalization equals $A_0=D^{-1}\sum_p 1/d_p$ with such a power-saving error, by (10) with $\gamma_p=1/d_p$ and the integral of $w_-$. Here $d_p=\gcd(H,p-1)$.

Use the notation of (4) of [the first character estimate](2026-12-11-growing-orders.md) for the remaining character sum $S$, now with

$$
f_{p,\chi}(n)=\mathbf1_I(n)\Phi_p^{w_-}(n)\chi(-U_p),
 \qquad J=\lfloor T\rfloor .
$$

The weighted measure of the support in the translated Cauchy–Schwarz step is $O(H^{-2})$. To see this take a fixed smooth function $w_\ast$ equal to 1 on $[-1,2]$ as above. If some translate $n+t$, $0\le t<J$, is active at $p$, then $\lfloor(n+t)/p\rfloor$ equals $\lfloor n/p\rfloor+v$ for $v=0$ or 1. With $d=\lfloor (n+t)/p^2\rfloor$, the term indexed by $d+v$ in $\Phi_p^{w_\ast}(n)$ then occurs and has value one since $n/p^2-(d+v)\in[-1-J/p^2,1]$. For this use choose $w_\ast$ equal to 1 also down to $-3/2$. Thus the total active label weight at $n$ is at most $D^{-1}\sum_p\Phi_p^{w_\ast}(n)$. Its squared norm is $O(H^{-2})$ by (10), and the same bound holds for $\Vert C_0\Vert^2$.

For $1\le h<J$, on $n,n+h\in I$ the product $f_{p,\chi}(n+h)\overline{f_{p,\chi}(n)}$ equals

$$
\Phi_p^{w_-^2}(n)\chi\left(\prod_{j=1}^h(n+j)\right)
 +O(h X^{\kappa/2}/P^2).
$$

It matters here that the high digit was smoothed. For odd $p$, $1\le k<p$, $n=kp^2-1$ and $H=2$, the valuation jumps from $kp+k-2$ to $kp+k$, both even. With both indices active the unsmoothed ratio is nonzero, although the polynomial character vanishes at this crossing.

If the shift crosses no multiple of $p$ this follows by the derivative bound on $w_-$ and cancellation of the fixed factors in the unit. At a single multiple of $p$ not divisible by $p^2$ the two exponents differ by one, so both sides vanish. Crossing a multiple of $p^2$ also makes the character on the right vanish. On the left at least one of the two weights is $O(hX^{\kappa/2}/P^2)$ since $w_-$ vanishes at both endpoints. Outside the overlap of the two intervals the product is zero. Consequently (12) gives $H^2\Vert C_h\Vert^2\ll X^{-\delta_2}$ with $\delta_2>0$ after reducing $\kappa$ if necessary. The translated Cauchy–Schwarz inequality now gives $H^4\Vert S\Vert^4\ll J^{-1}+X^{-\delta_2}$.

The normalized full count thus differs from $A_0$ in root mean square by a fixed power saving. Since $A_0\ge X^{-o(1)}$ as in [the first character estimate](2026-12-11-growing-orders.md) §2, Chebyshev proves the claimed relative error outside a power-saving exceptional set. Only the same primary estimates as in that proof have been used.

The entire band contributes only $O(n)$ to $\log b$, by summing $\lfloor n/p\rfloor\log p$ and $\lfloor n/p^2\rfloor\log p$ separately. The wrong assignments again have $1<b<a$. For the exponent $\eta$ stated at the start, choose $u$ close enough to $c$ and then $\alpha$ close enough to $1-2u$ from below if that endpoint is at most $1/2$. When $1-2u>1/2$, the full exponent $1-3c$ need not be accessible in this lower band alone. For $c<1/4$ use the original upper band with $\max(1/2,c+\eta)<\alpha<1-2u$ and $u$ close enough to $c$.
