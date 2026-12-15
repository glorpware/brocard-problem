# A transfer obstruction with one integer numerator at each argument

Compared with [the first array example](2026-12-11-prime-transfer-barrier.md), this version imposes a common numerator at each argument. The allowed perturbation is larger, and the smooth tests and savings differ. It uses that note's signed weight (1)–(2) and its elementary concentration argument, plus the Karatsuba derivative test in §2 of [A7.12](2026-12-11-budgeted-digits.md). Take positive integers $P,J$, positive integer dilations and integer summation arguments. Let $n=P^J$ with $J\to\infty$, $J^2(\log J)^2\ll l=\log P=o(J^3)$, $U=l/J^2$, $L=\log n$, $M=\log L$ and $V=U/M$. Write $F_i(m)=n/m^i$, $g(t)=(-1)^{\lfloor t\rfloor}$. We may take the lower implied factor as large as desired.

There are integers $n_m$ for $P<m\le2P$ such that

$$
n_m\equiv n\pmod{2m^r},\qquad
 0\le n-n_m\le2m^{J-1}\le nP^{-1+o(1)},\qquad
 r=\lfloor\sqrt M\rfloor. \tag{1}
$$

With $Y_i(m)=n_m/m^i$ and $f(m)=\prod_{i\le J}g(Y_i(m))$, the first $r$ arguments agree **modulo 2** with the corresponding true arguments. All digits at any one $m$ have the exact same integer numerator, and the final sign is 1. The following conclusions hold simultaneously.

* $f(p)=1$ at every prime in $(P,2P]$.
* For every subset $S$ of the digits with at least one index below $J$, every real $\theta$, and every interval $I\subseteq(P,2P]$,

$$
\left|\sum_{m\in I}\mathrm e(\theta m)\prod_{i\in S} g(Y_i(m))\right|
 \ll P\exp(-cU). \tag{2}
$$

* For distinct positive integers $v,w\le P^\delta$, $\delta=10^{-4}$, and every interval $I'$ throughout which $vx,wx\in(P,2P]$,

$$
\left|\sum_{x\in I'}\mathrm e(\theta x) f(vx)f(wx)\right|
 \ll (P/v)\exp(-cU). \tag{3}
$$

The bilinear and bounded multiplicative estimates of §4 of [A7.30–31](2026-12-11-small-dilations.md) therefore hold with $Q=P^\delta$ and $Z=\exp(cU)$, as in the final paragraph of [the signed-weight argument](2026-12-11-prime-transfer-barrier.md). In particular the bounded multiplicative estimate is $O(P/\log P)$.
* For $T(m)=\mathrm e(\sum_{i=j}^J \alpha_i Y_i(m))$, real $|\alpha_i|\le\exp(U)$ with $j<J$ and $|\alpha_j|\ge\exp(-U)$, we have

$$
\left|\sum_{p\in I}(\log p)\mathrm e(\theta p) T(p)\right|\ll P\exp(-cU),
 \qquad
 \left|\sum_{x\in I'}\mathrm e(\theta x) T(vx)\right|\ll (P/v)\exp(-cU). \tag{4}
$$

Here $1\le v\le 2P^{2/3}$ and $vx\in(P,2P]$ throughout $I'$. The second bound also holds with the extra factor $\overline{T(wx)}$ for distinct $w$ in the same range, assuming $wx\in(P,2P]$ throughout $I'$. Both evaluations use exactly the same $T$.
* For any fixed $B>0$ the arrays can in addition satisfy the following estimate for $j<J$, integer $0<|k|\le\exp(BV)$ and arbitrary period-two functions $h_i$ of modulus at most 1 with Lipschitz constants at most $\exp(BV)$,

$$
\left|\sum_{m\in I}\mathrm e(\theta m+kY_j(m)/2)\prod_{i>j}h_i(Y_i(m))\right|
 \ll P\exp(-cU). \tag{5}
$$

The constant $c>0$ can be reduced throughout. All exponential phases use $\mathrm e(t)=\exp(2\pi\mathrm it)$.

The numerator in (1) is allowed to vary with $m$. That freedom is essential to the construction. In particular we make no assertion about such prime biases for the fixed numerator of the actual problem.

## 1. Smooth estimates used for the genuine arguments

Let $T_0$ denote $T$ of (4) with $F_i$ in place of $Y_i$. We give the details of uniformity needed from the derivative method. There is an absolute $c_2>0$ so that the genuine versions of (4) hold with $c_2$, even with a restriction of the summation variable $p$ or $x$ to **one residue class modulo $q$** and division of the right side by $q$, for any

$$
\log q\le 100 r^2 U. \tag{6}
$$

For the prime sum we also have the same unrestricted bound $P\exp(-c_2 U)$ if its weight $(\log p)\mathbf1_{m=p}$ is replaced by $A(m)$ of (2) in [the signed-weight argument](2026-12-11-prime-transfer-barrier.md).

Here is a verification. The integer argument uses the derivative test in §2 of [A7.12](2026-12-11-budgeted-digits.md) on $x=x_0+q t$ with $0\le x_0<q$. The linear twist makes no difference to derivatives of order at least 2. More generally let the dilation be $v\le P^{0.81}$, and for differences take $w$ comparable with $v$ and $w\le P^{0.81}$, $w\ne v$. With $X=\lceil P/(qv)\rceil$, the leading amplitude at $x\asymp q X$ is

$$
X^\nu=n |\alpha_j|(q X)^{-j}v^{-j}
 \quad\text{or}\quad
 X^\nu=n |\alpha_j|(q X)^{-j}|v^{-j}-w^{-j}|.
$$

In the difference case $|v^{-j}-w^{-j}|\ge (C v)^{-j-1}$ by the mean value theorem. Thus in either case $X^\nu\ge(P/v)\exp(-U-O(J))$, giving $0.9\le\nu\le 7J$ for large $P$ since $\log q=o(l)$. The $s$-th derivative divided by $s!$ has magnitude $X^{\nu-s+o(1)}$ for $2\le s\le\lceil10\nu\rceil+1$ since the chain rule gives the factor $q^s$, the binomial and dyadic factors have logarithm $O(J+s)$, and later terms have total relative size $P^{-1+o(1)}$. In the difference case this last estimate follows from

$$
|v^{-i}-w^{-i}|\le(i/j)\min(v,w)^{j-i}|v^{-j}-w^{-j}|
$$

by integration. All derivative comparisons hold on the segment extended by $X$ steps from the initial integer, since $x\asymp q X$ there. The same choice of orders $1.45\nu\le s\le3\nu$ as in the cited proof verifies the derivative test. Splitting into a bounded number of segments if necessary gives the integer bound $O(X\exp(-c_3 U))$ with absolute $c_3>0$, since $X\ge P^{0.18}$ and the order is $O(J)$.

For the prime bound it is enough to sum $T_0(a p)\mathrm e(\theta a p)\log p$ on $ap\in I$, with $a=1$ or $a=rs'$ for $r,s'$ in the prime ranges in (2) of the signed-weight construction. In this paragraph these two prime letters are unrelated to the exponent in (1). Thus $a\le P^{2/5}$. We may impose $p\equiv h\bmod q$ and seek $O((P/(a q))\exp(-c_2U))$. Only a unit class matters since $p>q$. Apply the Vaughan identity there with cutoff $N^{1/3}$ for $N=P/a$. In the linear sums with fixed $v'\le N^{2/3}$, the complementary variable lies in a single residue class or the congruence is impossible. The integer estimate applies with dilation $a v'\le P^{4/5}$, and partial summation for a logarithm costs $O(l)$. Summing costs just powers of $l$.

In the last convolution split the variables into dyadic ranges $V',X'$ with $V' X'\asymp N$ and both $\gg N^{1/3}$. Apply Cauchy–Schwarz in the $x$ variable with its divisor-bounded coefficient. Its squared sum is $O(X'l^3)$ by the elementary divisor estimate in the signed-weight proof. After expansion the two variables $v',w'\asymp V'$ must satisfy $v'\equiv w'\bmod q$ and be units, and $x$ lies in one residue class on their common interval. The dilations $a v',a w'$ are $O(P^{4/5})$. The squared sum is therefore

$$
\ll X'l^5\left(V' X'/q+((V')^2/q)(X'/q)\exp(-c_3 U)\right).
$$

Since $q=P^{o(1)}$ the diagonal is negligible. The removal of higher prime powers costs $O(\sqrt N l^2)$ even without the congruence. This proves the claimed progression estimates after summing the boxes and reducing the constant, as $\log l=o(U)$. For the term with $A(m)$ sum the estimates with $q=1$ over the two auxiliary prime factors using the bounded reciprocal sums of (4) in the signed-weight proof, and use partial summation to remove $\log m$. At all-zero frequency we instead have the stronger estimate (1) there with $A(m)$.

## 2. Consequences for a few true digits

We will use products involving at most the first $r$ genuine digits. A product of their signs times $A(m)$ has sum against a linear twist $O(P\exp(-c_4U))$ for some absolute $c_4>0$, including the empty product. The same bound holds without $A$ for a nonempty product. In the case with $A$, one may also insert any of the harmonic and Lipschitz factors of (5) on these first $r$ digits, and a terminal factor $h_J(F_J(m))$. Without $A$ we will need the variant with a nonzero first harmonic, only later Lipschitz factors and no signs.

For completeness, approximate each sign by a period-two polynomial as in §4.3 of [A7.21](2026-12-11-trajectory.md), with interpolation width $\exp(-\varepsilon U)$ and Fejér degree $\lceil\exp(4\varepsilon U)\rceil$, where $0<\varepsilon<\min(c_2/20,1/20)$. There are $O(P\exp(-\varepsilon U))$ exceptions at each digit by the Fejér majorization of §4.2 there and §1 above. The uniform error off the neighborhoods is $O(\exp(-2\varepsilon U))$. The polynomial has modulus at most 1, zero mean and coefficient sum $O(1+U)$ by the bounded variation of the linear interpolation. For a Lipschitz weight use the same Fejér degree, uniform error $O(\exp(-2\varepsilon U))$ and coefficient sum $O((1+U)\exp(BV))$. Indeed the Fourier coefficients at nonzero frequency $k$ are bounded by a constant times variation divided by $|k|$, by shifting the integral by half a wavelength for Lipschitz functions, or integrating by parts for the piecewise linear interpolation. The Fejér error uses the first absolute moment of the kernel as in the trajectory proof.

All errors telescope using $|A|\le1$. The total coefficient sum is

$$
\exp(O(r(\log(2U)+BV)))=\exp(o(U))
$$

because $r=\lfloor\sqrt M\rfloor$, $\log(2U)=O(M)$ and $U\gg M^2$. The terminal factor has variation at most $\exp(BV)$ by monotonicity on $(0,1)$, so remove it by partial summation. The other frequencies are half-integers of absolute value $\le\exp(U)$, with the all-zero case absent whenever $A$ is absent in the stated applications. Section 1 proves the claims.

## 3. Random numerators

For each $m$ put $N_m=m^{J-1-r}$. Start with an integer $K$ uniform in $[0,N_m)$ and set

$$
n_m=n-2m^r K,\qquad Y_i(m)=F_i(m)-2m^{r-i}K.
$$

This gives (1), and $0<Y_J(m)\le F_J(m)<1$ for large $P$ since $F_J(m)\ge2^{-J}$ and $F_J(m)-Y_J(m)<2/m$. Let

$$
\sigma_m=\prod_{i\le r}g(F_i(m)),\qquad
 B_m(K)=\prod_{r<i<J}g(Y_i(m)).
$$

Tilt the uniform probability by the nonnegative weight $1+A(m)\sigma_m B_m(K)$, dividing by its mean to normalize. Make the choices independently for all $m$.

Indeed in base $m$ the digits $k_i$ of $K=\sum_{r<i<J}k_i m^{i-r-1}$ are independent and uniform in $\lbrace0,\ldots,m-1\rbrace$. Modulo 2 the arguments $Y_i$ for $r<i<J$ equal

$$
F_i(m)-2 k_i/m+O(1/m).
$$

By adding independent uniform fractions in $[0,1)$ to each $k_i$ in this last formula one can couple the arguments to independent uniform points modulo 2, at distances $O(1/m)$ each. Thus the probability any sign differs is $O(J/m)$. In particular the normalizing mean is $1+O(J/m)$ and the tilt forces $f(p)=1$ at every prime. Under the starting law, products of bounded period-two Lipschitz factors of Lipschitz constants at most $\exp(BV)$, signs, and the single harmonic in (5), differ in expectation from the corresponding independent uniform integrals by $O_B(J\exp(BV)/m)$, including when a sign and a smooth factor share a coordinate. The terminal argument may be replaced by $F_J(m)$ with an error of the same order.

Under the tilted law a subset of the random signs now has expectation up to $O(J/m)$ equal to 1 for the empty set, zero for a nonempty proper subset of the random indices, and $A(m)\sigma_m$ for the full set. Hence §2 gives (2) in expectation. For the distinct dilations in (3) both exceed 1 and both arguments have $A=0$, so independence and the uniform estimate for the mean of $B_m$ give (3) in expectation.

For (5), the term from density 1 vanishes in the independent uniform calculation if $j>r$. For $j\le r$ it is a bounded constant times the true harmonic and the later true weights through $r$, times the terminal factor. The term from the tilt always has the factor $A(m)\sigma_m$, multiplied by a bounded constant from the random-coordinate integrals and any remaining true factors, including the terminal one. The constants are independent of $m$ by period two. Thus §2 gives (5) in expectation also.

## 4. General real smooth frequencies

Write $T_0$ as in §1. The expectation of $T(m)$ under the tilted law is

$$
T_0(m)D_{N_m}(\omega(m))+O(\exp(-c_5 J)),\qquad
 \omega(m)=2\sum_{i=j}^J\alpha_i m^{r-i},\qquad
 D_N(t)=\frac1N\sum_{k=0}^{N-1}\mathrm e(-k t). \tag{7}
$$

To verify this it remains only to bound the contribution with $B_m(K)$. Replace each sign by $g(F_i(m)-2k_i/m)$ at cost $O(J/m)$ in expectation. The factor $\mathrm e(-K\omega(m))$ splits exactly over the base $m$ digits. For all sufficiently large $m$ and all $a,t\in\mathbb R$,

$$
\left|m^{-1}\sum_{k=0}^{m-1}g(a-2k/m)\mathrm e(kt)\right|\le \rho<1
$$

with an absolute constant $\rho$. For $\Vert t\Vert\ge10/m$ split at the at most two interior jumps and use the geometric sum. Otherwise write $t=z/m$ modulo 1 with $|z|\le10$ and use the integral of $g(a-2x)\mathrm e(zx)$ on $[0,1]$ with a uniform $O(1/m)$ Riemann sum error by bounded variation. This integral depends continuously on $(a\bmod2,z)$ by translation continuity or direct integration. Its modulus is strictly below 1 everywhere, since equality would require a constant integrand almost everywhere, impossible both for $z\ne0$ on each interval of constant sign and for $z=0$ on the whole interval. Compactness gives the bound. Taking the product over $J-1-r$ digits proves (7).

We detail why the factors $D_{N_m}$ do not destroy smooth cancellation. On an interval of integers $x$ with $P<vx\le2P$, put $X=P/v$, $m=vx$, and decompose

$$
\omega(vx)=B(x)+E(x)
$$

by taking the terms with $i\le r$ in $B$. Thus $B$ is a real polynomial of degree at most $r-1$. On the real interval $[X,2X]$ the remaining rational function satisfies

$$
|E^{(s)}(x)|/s!\le P^{-1+o(1)} X^{-s}\quad(0\le s\le r)
$$

by differentiation and $\exp(U+O(J))=P^{o(1)}$.

Call $x$ resonant if $\Vert\omega(vx)\Vert\le\exp(U)/N_{vx}$. Off these integers the geometric sum bounds $|D_{N_{vx}}|\ll\exp(-U)$. If there are $\le X\exp(-U)$ resonant points, this suffices directly for (4) in expectation, even paying a logarithm for prime weights. Otherwise some $r$ resonant integers lie in an interval of length $\lceil\exp(3U)\rceil$, by partitioning $[X,2X]$ into such intervals and counting. At these distinct $x_i$ let $b_i$ be the nearest integer to $\omega(v x_i)$. Interpolate a polynomial $B_0$ of degree $<r$ with values $b_i$. Its coefficients have common denominator

$$
q_v\le\prod_{i<j}|x_i-x_j|\le\exp(3r^2 U)
$$

by the Vandermonde determinant.

Uniformly on $[X,2X]$ we have

$$
|\omega(vx)-B_0(x)|\le P^{-1+o(1)}. \tag{8}
$$

In fact the polynomial interpolating $E(x_i)$ has this bound by the derivative estimate and the interpolation remainder at $x$, of size at most $\sup|E^{(r)}|\prod_i|x-x_i|/r!$ by repeated Rolle's theorem. The errors $b_i-\omega(vx_i)$ have magnitude at most $\exp(U)P^{-(J-1-r)}$ and are amplified by at most $r(2X)^r$ in Lagrange interpolation, since the nodes are distinct integers. This proves (8).

Since $q_v=P^{o(1)}$, if $B_0(x)$ is not integral at an integer $x$, then $\Vert\omega(vx)\Vert\ge1/(2q_v)$ by (8). Thus the factor $D_{N_{vx}}$ is negligible there. On the other residue classes modulo $q_v$ the factor is exactly $D_{N_{vx}}(D(x))$ with $D(x)=\omega(vx)-B_0(x)$. On the whole real interval the latter expression at the integers is represented by the smooth function

$$
\frac{1-\mathrm e(-N_{vx}D(x))}{2\pi\mathrm i N_{vx}D(x)}
 \cdot\frac{2\pi\mathrm i D(x)}{1-\mathrm e(-D(x))},
$$

using continuous extensions. Its supremum is bounded and its total variation is $O(J^2 l)$. Indeed $D(x)$ and $N_{vx}D(x)$ are rational functions with at most $O(J)$ intervals of monotonicity, by clearing the powers of $x$ in their derivatives, with constants allowed. Their sizes are at most $1/4$ and $\exp(O(Jl))$ respectively. The second scalar factor has bounded derivative on $[-1/4,1/4]$, and the derivative of the first as a function of $N_{vx}D(x)$ is $O(1/(1+|N_{vx}D(x)|))$.

For a pair of distinct dilations apply this argument to both expectations in (7), using independence at the two arguments. If either resonant set is sparse, its estimate suffices. Otherwise the two retained sets of classes are periodic with common modulus at most $q_v q_w$, still inside (6). The product of the amplitudes has the same variation bound up to an absolute factor. Apply §1 on each residue class with partial summation and then sum the bounds, cancelling the modulus in the denominator. The single-dilation and prime sums work the same way, using $v=1$ for primes. This proves (4) in expectation since all polynomial losses in $J,l$ have logarithm $o(U)$ and $U=o(J)$.

## 5. Simultaneous choices and scope

The same three-coloring, exponential-moment bound and finite meshes as in §2 of [the signed-weight argument](2026-12-11-prime-transfer-barrier.md) give simultaneous deterministic choices. Specifically the number of terms is $O(X)$ with $X\gg P^{1/3}$, centered fluctuations greater than $X P^{-1/100}$ have probability $O(\exp(-P^{1/4}))$, and the total log cardinality of the nets is $P^{o(1)}$. In the Lipschitz net there, $BV=o(\sqrt l)$ as required. The argument does not require independence between coordinates at a single $m$.

The example enforces a base $m$ digit relation and an integer common numerator locally, along with exact agreement of a growing initial segment modulo 2. It also shows why the estimates listed, even supplemented by these local relations, cannot replace a proof exploiting coherence of the same numerator at different arguments.
