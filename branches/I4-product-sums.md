# Finer balance from products of large primes

The earlier [joint law](I4-interval-search.md) controls both the
ratio and a prescribed congruence of two coprime factors of $n!/4$.
Counting integer products gives a frequency range with logarithm
of order $(\log n)^2/\log\log n$. Here we apply a character sum
estimate **to those products**. This also works for an arbitrary
positive fraction of the large primes. It will let us reserve
some prime blocks for accuracy without changing the leading support
count.

Write $L=\log n$, $M=\log L$, $H_0=L^2/M$ and
$H_1=L^{5/2}/M^{3/2}$. For $A\ge1$ fixed put

$$
d_\ast=\frac1{2(A+1)},\qquad
 c_A(b)=\sqrt{2/133.66}\thinspace(d_\ast-b)^{3/2}
 \quad(0\le b<d_\ast).
$$

### I4.24 A longer range of frequencies

**Plain statement:** Fix $0\le b<d_\ast$. Let $\mathcal P$ be any set of at least
$\kappa n/L^A$ primes in $(.6n,.9n]$, for fixed $\kappa>0$.
For any positive integer $B$ prime to them with $\log B\le bH_0$,
any Dirichlet character $\chi\bmod B$, any real $\theta$ and
$1\le|\tau|\le\exp(aH_1)$, where $0<a<c_A(b)$ is fixed,

$$
\prod_{p\in\mathcal P}
 \left|\frac{1+e^{i\theta}\chi(p)p^{2i\tau}}2\right|
 \le \exp(-n^\delta)
$$

for some fixed $\delta>0$ and all sufficiently large $n$.
The trivial character modulo one is allowed.

**Proof idea:** If most angles were tiny, many different products
of the same number of primes would have nearly the same angle.
For moderate frequencies count the possible integers directly along
each residue class. For larger frequencies use a short trigonometric
sum to detect the arc. A bound of Ford applies to each harmonic
on an interval of integers containing the products.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ProductSums.arc_count`](../lean/drafts/ProductArc.lean) — The finite trigonometric majorant for the arc. The estimate on characters is a separate input.

**Input.** K. Ford, *Vinogradov's integral and bounds for the
Riemann zeta function*, Proc. London Math. Soc. (3) 85 (2002),
565–633, [DOI](https://doi.org/10.1112/S0024611502013655),
[Corollary 2A, author text p. 4](https://www.ford126.web.illinois.edu/wwwpapers/zetabd.pdf#page=4).
For integers $B<H$, $2\le H\le Bt$, $t>0$ and any character
$\psi\bmod B$, this bounds

$$
\left|\sum_{H<m\le 2H}\psi(m)m^{-it}\right|
 \le10.463 H\frac{\varphi(B)}B
 \exp\left(-\frac{\log^3(H/B)}{133.66\log^2 t}\right).
$$

We use $t>1$. Conjugation allows the other sign.

**Proof.** Take $b<d<d_\ast$ sufficiently near $d_\ast$ and then
choose $\eta$ such that

$$
(A+1)d<\eta<\min\lbrace1/2,(d-b)^3/(133.66 a^2)\rbrace.
$$

Put $u=\lfloor d L/M\rfloor$, $\Delta=n^{-\eta}$. Suppose
at least half the primes have principal argument of
$e^{i\theta}\chi(p)p^{2i\tau}$ of magnitude at most $\Delta/u$.
For $r=u$ or $u-3$, their products of $r$ distinct members
are distinct integers $m$ by unique factorization. There are
at least

$$
\left(\frac{\kappa n}{2r L^A}\right)^r
 = n^{r-(A+1)d+o(1)}
$$

of them, by the binomial coefficient bound. All are units
modulo $B$, in $((.6n)^r,n^r]$, and satisfy

$$
|\arg(e^{ir\theta}\chi(m)m^{2i\tau})|\le\Delta. \tag{1}
$$

First let $B|\tau|\le n^{u-2}$ and take $r=u$.
On a dyadic interval $(H,2H]$ and one fixed unit class,
the allowed real arguments of $m$ form $O(1+|\tau|)$ intervals
of total length $O(H\Delta)$. Indeed the phase is monotone,
with derivative of absolute size comparable to $|\tau|/H$,
and $|\tau|\ge1$. Counting points of spacing $B$ and summing
over the classes costs $O(H\Delta+B|\tau|)$ integers.
Summing over all dyadic intervals meeting the product range
gives $O(n^u\Delta+uL n^{u-2})$, too few.

Otherwise take $r=u-3$. For any dyadic interval meeting the
product range, with $H$ a power of two, we have

$$
\log(H/B)\ge(d-b+o(1))H_0,\qquad H\le n^{u-3}<B|\tau|.
$$

Set $J=\lfloor n^\eta\rfloor$. On the arc $|\lambda|\le\Delta$
each term of $\sum_{j=0}^{J-1}e^{ij\lambda}$ has real part at
least $1/2$. Majorize (1) on the units by four times the squared
modulus of this sum divided by $J^2$, with $\lambda$ the argument
in (1). The diagonal contributes at most $4H/J$ to the count.
For $1\le l<J$ the off-diagonal sums use the character $\chi^l$
or its conjugate and $t=2l|\tau|$, with $H<Bt$ and
$\log t\le aH_1+O(L)$. Ford gives $O(H n^{-\eta})$ for
each, since $H_0^3/H_1^2=L$ and the exponent coefficient
strictly exceeds $\eta$. The normalized coefficients sum to
at most four in absolute value. The total over the dyadic
intervals is $O(n^r n^{-\eta})$, again too few.

Thus at least half the primes have angles larger than $\Delta/u$
in absolute value. For $|\lambda|\le\pi$,
$|\cos(\lambda/2)|\le\exp(-\lambda^2/8)$ by integration of
$\tan x\ge x$ and continuity. The product bound follows for
any $0<\delta<1-2\eta$.

### I4.25 Balance and congruence at finer precision

**Plain statement:** Write $N=n!/4$. Both joint local laws in
[I4.23](I4-interval-search.md) hold for every $h=h_n\to0$ with

$$
h\ge\exp(-a H_1),\qquad 0<a<c_1(b),\quad 0\le b<1/4
$$

at fixed $a,b$. As there, allow any positive integer $B$ with
$\log B\le bH_0$ supported on primes through $cLM$ for fixed
$0<c<1/(2\log 2)$. The assertion is uniform in the modulus,
the unit target and the center.

**Proof idea:** Start with the earlier result on a wider interval,
which controls the low frequencies. On the extra frequency range
the top prime blocks have exponent one, so I4.24 applies after
conditioning on the primes in the modulus. Compare the two
smoothed counts directly. The large-frequency and smoothing
errors are small even after normalization by the number of targets.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ProductSums.window_bounds`](../lean/drafts/ProductWindow.lean) — Endpoint comparison for the two smoothed counts. The limiting local law is in the text.

**Quantifiers.** In a uniform ordered coprime split $uv=N$,
write $Z=\log(v/u)$ and $\mathcal R=v-u$ or the
[map](A-assignment-lists.md) $\Phi$ modulo $B$. Each prime power
of $B$ divides the corresponding prime power of $N$ eventually
by the first floor in the factorial valuation. For every unit
$w\bmod B$,

$$
\Pr(\mathcal R=w,\ |Y-z|\le h)
 =\frac{2h}{\varphi(B)}(F(z)+o(1)). \tag{2}
$$

For $Y=Z/n$ use the positive density $F=f$ of
[I4.4](I4-random-coprime-splits.md). Alternatively there is a
fixed $\alpha>0$ such that we can first prescribe any sides
through $y\to\infty$, $y\le n^\alpha$. Take their signed
contribution $Z_0$, put
$s_y^2=\sum_{p>y}(\log p/(p-1))^2$, and use
$Y=(Z-Z_0)/(n s_y)$ with standard normal density $F$.
This is uniform in the prescriptions and describes the residual
height. Open or closed endpoints work. Taking $B=1$ drops the
arithmetic condition.

**Proof.** Use I4.23 with any fixed $b_0\in(b,1/4)$ and
$0<a_0<1/4-b_0$, decreasing its prefix exponent so $\alpha<1/2$.
Write $h_0=\exp(-a_0H_0)$. Only $h\le h_0$ needs attention.
Normalize the positive measure of $Y$ restricted to the target
by multiplying it by $\varphi(B)$, and call this measure $\nu$.
Its total mass is at most $\varphi(B)$. It is also polynomially
bounded uniformly. Indeed its support lies in $[-n^2,n^2]$
eventually since $s_y^2\sim\log y/y$ by I4.20 and
$|Z-Z_0|\le\log N$. Cover this interval by intervals of
radius $h_0$. By I4.23 each has mass $O(h_0)$ uniformly.

Fix $a<a'<c_1(b)$ and put $T=\exp(a'H_1)$.
For $n^2\le|t|\le T$, we have

$$
|\widehat\nu(t)|\le\varphi(B)\exp(-n^\delta)
$$

for some $\delta>0$. To see this, expand the target by character
orthogonality as in [the joint law, §3](../docs/research/2026-12-11-joint-local.md).
Condition on the sides of the modulus primes. On the terminal
band $(.6n,.9n]$ a change of side multiplies the character
by $\chi(p)$ for the multiplicative map. For the difference
map invert the character in the components where $v$ vanishes.
This still gives one character common to the band. The remaining
factors have magnitude at most one. Apply I4.24 with $A=1$,
$\theta=0$, $\tau=t/n$ or $t/(n s_y)$, and with an exponent
coefficient strictly between $a'$ and $c_1(b)$. The band is
free, has $\gg n/L$ members by the prime number theorem, and
$1\le|\tau|\le T$ eventually.

For a radius $r$ write $K_r=(2r)^{-1}\mathbf1_{[-r,r]}$.
Convolve it with a smooth nonnegative function of integral one
supported on $[-\epsilon,\epsilon]$, obtained by rescaling
a fixed such function, where $\epsilon=h/L$. Compare the
averages against $\nu$ at the same center for $r=h\pm2\epsilon$
and for $r=h_0$. The latter is $F(z)+o(1)$ uniformly by I4.23
and uniform continuity of $F$. The density in I4.4 is uniformly
continuous by its absolutely convergent Fourier integral.

By Fourier inversion the difference is $o(1)$ uniformly.
Indeed for $|t|\le n^2$ the two interval transforms differ by
$O(h_0 |t|)$, giving $O(n^6 h_0)$ by the mass bound.
Up to $T$ use the preceding exponential estimate, giving
$O(T\varphi(B)\exp(-n^\delta))$. Above $T$ take $m$ integrations
by parts in the smooth factor. This costs
$O_m(\varphi(B)\epsilon^{-m}T^{1-m})=o(1)$ on choosing the
fixed integer $m$ with $(m-1)a'>ma$, since $H_0=o(H_1)$.
All transforms here use angular frequency. The smoothed indicators
of radii $h-2\epsilon,h+2\epsilon$ bracket the target indicator
with either endpoint convention. Their normalization factors
divided by $2h$ tend to one, proving (2).

For example, with target $v-u\equiv1\bmod B$, the unrestricted
count with $0<Z<2nh$ is asymptotic to
$2^{\pi(n)}\thinspace2h f(0)/\varphi(B)$. It tends to infinity
since $H_1=o(n/L)$. At most one of these splits has gap one.
The scale $1/(n\sqrt N)$ in [I4.9](I4-random-coprime-splits.md)
is far smaller than the permitted radii.

### I4.26 Flipping a small proportion of one band

**Plain statement:** Let $\mathcal P_0$ be any set of
$\gg n/L$ primes in $[\xi n,n]$, for fixed $\xi>0$. Give each
block the same fixed positive integer exponent $l$. Suppose
$B$ is prime to these primes, $\log B=o(H_0)$, and the exponent
of $(\mathbb Z/B)^\times$ is at most $n^{\lambda/32}$, where
$0<\lambda\le1$ is fixed. After deleting $o(n/L)$ primes we can
prescribe the product of the moved blocks in the subgroup they
generate and target an interval at any bounded standardized center
in their total logarithm at the same time.

**Proof idea:** Thin the band so every nontrivial character of
the remaining subgroup is detected many times. Give each block
a small independent probability of moving. At low frequencies
the principal character has a Gaussian limit. The other characters
and the higher frequencies have small products of local factors.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ProductSums.biased_decay`](../lean/drafts/ProductBias.lean) — The exponential bound on the squared product for any bias in [0,1].

**Precise form.** Write $\mathcal P$ for the retained set,
$m=|\mathcal P|$, and $G$ for the subgroup generated by
$p^l\bmod B$ for $p\in\mathcal P$. Let $K=n^{\lambda+o(1)}$
with $K=o(n/L)$. Move each block independently with probability
$\beta=K/m$. Let $W$ be the product moved, $S=2\log W$,
$\mu=\mathbb E S$, and $\sigma^2=\operatorname{Var}S$.
Then $\mu\sim2lKL$ and $\sigma\sim2l\sqrt K L$. For fixed

$$
0<a<\lambda/\sqrt{32\cdot133.66},\qquad
 e^{-aH_1}\le h\to0,
$$

uniformly in $w\in G$ and real $z$,

$$
\Pr\left(W\equiv w\bmod B,\ \left|(S-\mu)/\sigma-z\right|\le h\right)
 =\frac{2h}{|G|}\left(\frac{e^{-z^2/2}}{\sqrt{2\pi}}+o(1)\right).
 \tag{3}
$$

For bounded centers the logarithm of the number of subsets in
(3) is $(1+o(1))K\log(m/K)$. All those subsets have
$(1+o(1))K$ members. Open endpoints work as well.

**Proof.** Start from $\mathcal P_0$. If some nontrivial character
of the subgroup currently generated differs from one on fewer than
$|\mathcal P_0|n^{-\lambda/4}$ blocks, delete those blocks.
The subgroup order at least halves. At most $\log_2 B$ steps
suffice, so $m\sim|\mathcal P_0|$. Each character of $G$
extends to the ambient finite abelian group. Indeed to adjoin a
generator $g$ of order $r$ modulo the current subgroup, choose
an $r$-th root of the value assigned to $g^r$ as the value at
$g$. The minimality of $r$ makes the extension well defined.

Set $w_p=2l\log p=2l(L+O(1))$, giving the mean and variance
assertions by independence. At frequency $t$ for $(S-\mu)/\sigma$,
write $\tau=t/\sigma$. For a character $\psi$ of $G$, apart
from a centering factor of absolute value one, its transform
has factors

$$
1-\beta+\beta e^{i\theta_p},\qquad
 e^{i\theta_p}=\psi(p^l)e^{2il\tau\log p},\quad |\theta_p|\le\pi.
$$

Their squared absolute values are $1-4\beta(1-\beta)\sin^2(\theta_p/2)$.
Hence the product is bounded by
$\exp(-c\beta\sum\theta_p^2)$ for some absolute $c>0$ eventually.

* For $|\tau|\le n^{-\lambda/4}$, every nontrivial character
has $\gg m n^{-\lambda/4}$ angles of magnitude
$\gg n^{-\lambda/32}$, by the deletion rule and group exponent.
The shift $2l\tau\log p$ is negligible at this scale. For the
trivial character the product is bounded by $\exp(-c' t^2)$
by the variance formula. At fixed $t$ the centered transform
tends to $\exp(-t^2/2)$. Indeed the sum of the third absolute
moments of the centered independent summands divided by
$\sigma^3$ is $O(K^{-1/2})$, and the largest normalized variance
is $O(1/m)$. Taylor expansion of the factors and their logarithms
gives the assertion.
* For $n^{-\lambda/4}\le|\tau|\le1$, the character values have
at most $n^{\lambda/32}$ possibilities. For each value count
all integers in $[\xi n,n]$ with angle at most $n^{-3\lambda/8}$
in absolute value. Monotonicity and the derivative give
$O_{\xi,l}(1+n^{1-3\lambda/8}/|\tau|)$ integers. Even after
multiplying by the number of values this is $o(n/L)$. Hence
$\beta\sum\theta_p^2\gg K n^{-3\lambda/4}$.
* For $1\le|\tau|\le\exp(a'H_1)$ take $a'>a$ still below
$\lambda/\sqrt{32\cdot133.66}$. Apply the small-angle count
in the proof of I4.24 with $A=1$ and the $l$-th power of
an extension of $\psi$. The interval now starts at $\xi n$,
which changes $\log H$ in that proof only by $O(u)$ relative
to $rL$. The extra factor $l$ in the frequency is absorbed by a
slight increase from $a'$ to $a''$ below the same limit.
Choose $d<\lambda/4$ close enough to $\lambda/4$, $b>0$
small enough and then

$$
2d<\eta<\min\lbrace\lambda/2,(d-b)^3/(133.66(a'')^2)\rbrace.
$$

This is possible by the strict bound on $a''$.
At least half the angles have magnitude above $n^{-\eta}/u$,
where $u=\lfloor dL/M\rfloor$. Hence
$\beta\sum\theta_p^2\gg K n^{-2\eta}/u^2$.

Outside the principal low-frequency term the transform is
therefore at most $\exp(-n^\delta)$ for some fixed $\delta>0$
through $|t|\le\exp(a'H_1)$. The principal low-frequency range
expands to the whole line since $\sigma n^{-\lambda/4}\to\infty$.
Its transform restricted to this range tends in integral norm
to the Gaussian transform by the integrable bound above.
Sum by character orthogonality, with at most $B$ terms. After
normalizing by $|G|$ as in I4.25, the same smoothed indicators,
Fourier inversion and tail bound give (3). Here the principal
transform gives the Gaussian density directly, uniformly because
the absolute integral of the transform error tends to zero.

For bounded centers, $S=\mu+O(\sigma)$ forces the indicated
number of moves since $w_p\sim2lL$ uniformly. Each such subset
has probability $\beta^{(1+o(1))K}(1-\beta)^{m-(1+o(1))K}$,
of logarithm $-(1+o(1))K\log(m/K)$. The log probability in
(3) is $O(H_1+\log B)=o(K)$ in absolute value. This proves
the count.
