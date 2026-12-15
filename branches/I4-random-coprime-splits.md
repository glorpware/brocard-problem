# I4 — The law of a random coprime factorial split

This branch studies a specified random experiment: independently assign every
complete prime-power block of $n!/4$ to one of two factors. The resulting
distribution describes all coprime splits. It does not assign a probability
to the truth of $n!+1=m^2$ at a fixed integer $n$.

The results below are unconditional; the repository's standing abc hypothesis
is not needed. Their evidence statuses and reviews are recorded in the claims
database. These are written proofs, with separate exact computations where
identified. No complete probabilistic theorem below is claimed to have been
verified in Lean. No claim of novelty is made.

## Definitions and the common probability space

For $n\ge4$, put $N_n=n!/4$. Write an **ordered** coprime factorization as
$N_n=u v$. Each prime $p\le n$ occurs with positive exponent in $N_n$, and
its entire block must go to exactly one of $u,v$. Give every assignment
probability $2^{-\pi(n)}$.

On a common probability space, let $(\epsilon_p) _ p$ be independent signs with
$\Pr(\epsilon_p=1)=\Pr(\epsilon_p=-1)=1/2$. Define

$$
a_p=\frac{\log p}{p-1},\qquad
b_{n,p}=\frac{\bigl(v_p(n!)-2\mathbf1_{p=2}\bigr)\log p}{n}
\quad(p\le n),
$$

$$
X_n=\frac{\log v-\log u}{n}
   =\sum_{p\le n}\epsilon_p b_{n,p},\qquad
X=\sum_p\epsilon_p a_p.
$$

The same sign at a given prime is used for every $n$. This convention is
necessary for assertions about almost-sure convergence of $X_n$ on this
probability space. Independently resampling every row would give the same
individual distributions but a different coupling. If one subsequently
orders the factors by size, the normalized log-ratio has the law of $|X_n|$.

<a id="i44"></a>

### I4.4 A positive analytic non-Gaussian limit law

**Plain statement:** The random variables $X_n$ converge to $X$ in mean
square and, under the common-sign coupling above, almost surely. The limit
has a symmetric probability density $f$ that is strictly positive at every
real number. It is real analytic; in fact it extends holomorphically to
$|\operatorname{Im}z|<\pi/4$. It is not a Gaussian density.

**Proof idea:** The prime weights have finite sum of squares. The factorial
weights approach them, with the precise coupling error given in I4.6.
The product of their cosine characteristic functions decays exponentially,
so Fourier inversion gives an analytic density. Splitting the primes into
two alternating subsequences proves strict positivity by convolution. The
fourth cumulant is negative, which excludes a Gaussian law.

#### Existence and convergence

The variance

$$
V=\sum_p a_p^2
$$

is finite by comparison with $\sum_{m\ge2}(\log m/(m-1))^2$. Therefore the
series defining $X$ converges in $L^2$ by orthogonality. It also converges
almost surely by the summable-variance criterion for independent centered
summands [Durrett, Theorem 2.5.6, printed p. 84](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf#page=92).

For every fixed prime $p$, Legendre's formula gives $b_{n,p}\to a_p$.
Moreover $0\le b_{n,p}\le a_p$ for $n\ge4$ and $p\le n$. Splitting the
sum of squared coefficient errors at a fixed prime cutoff proves
$\mathbb E|X_n-X|^2\to0$. I4.6 gives an exact expression and a sharp
asymptotic for this error.

For completeness, the coupling also gives full almost-sure convergence.
Write $E_n=\mathbb E|X_n-X|^2$. A finite Rademacher sum with coefficient
square-sum $E$ satisfies
$\mathbb E e^{sY}\le e^{s^2 E/2}$, since $\cosh t\le e^{t^2/2}$.
Fatou's lemma passes this bound to the almost-surely convergent error series.
Chernoff's inequality then gives, for every $\eta>0$,

$$
\Pr(|X_n-X|\ge\eta)\le
2\exp\left(-\frac{\eta^2}{2E_n}\right).
$$

The elementary bound $E_n=O((\log n)^2/n)$ in I4.6 makes these probabilities
summable in $n$. Borel–Cantelli, applied to a countable sequence
$\eta\downarrow0$, proves $X_n\to X$ almost surely.

#### Exponential decay of the characteristic function

The characteristic function is

$$
\phi(t)=\prod_p\cos(t a_p).
$$

The products converge uniformly on compact real intervals because
$\sum_p a_p^2<\infty$. They are also the characteristic functions of
partial sums converging to $X$ in $L^2$.

Partial summation from the prime number theorem gives

$$
T(y):=\sum_{p>y}a_p^2\sim\frac{\log y}{y}.
\tag{I4.4.1}
$$

A detailed derivation appears in I4.6. Fix $0<c<\pi/4$ and choose $C>2/\pi$
with $c<1/(2C)$. Put $y=C|t|\log|t|$. The function
$a(x)=\log x/(x-1)$ decreases for $x>1$, and
$|t|a(y)\to1/C<\pi/2$. For sufficiently large $|t|$, therefore,

$$
|\cos(t a_p)|\le\exp(-t^2a_p^2/2)\qquad(p>y).
$$

Here $-\log\cos s\ge s^2/2$ for $|s|<\pi/2$, by the derivative
inequality $\tan s\ge s$ for $s\ge0$. Discard the remaining factors
in absolute value and use (I4.4.1):

$$
|\phi(t)|\le\exp\left(-\frac{t^2T(y)}2\right)
=\exp\left(-\left(\frac1{2C}+o(1)\right)|t|\right).
$$

Thus, for every $0<c<\pi/4$, there is a $T_c$ such that

$$
|\phi(t)|\le e^{-c|t|}\qquad(|t|\ge T_c).\tag{I4.4.2}
$$

Fourier inversion gives the bounded continuous density

$$
f(x)=\frac1{2\pi}\int_{\mathbb R}e^{-itx}\phi(t)\thinspace dt.
\tag{I4.4.3}
$$

The applicable standard statement is [Durrett, Theorem 3.3.14, printed
p. 130](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf#page=138).
All derivatives of $f$ exist and are bounded, by differentiation under the
integral. More strongly, the same integral converges normally on every
compact substrip of $|\operatorname{Im}z|<\pi/4$, by (I4.4.2), and defines
a holomorphic function there. This is a sufficient strip; no maximality
assertion is made.

#### Strict positivity

Separate the primes into odd and even positions in increasing prime order,
and write $X=Y_0+Y_1$ for the independent subseries. For either subsequence,

$$
T_j(y):=\sum_{\substack{p>y\cr p\text{ in subsequence }j}}a_p^2
\sim\frac12T(y).
$$

Indeed $a_p^2$ decreases, so the difference of the two alternating tails
is bounded by the first term of the tail. That term is
$O((\log y)^2/y^2)=o(T(y))$. Applying the same cosine estimate to each
half gives exponential decay for every $c<\pi/8$. Each $Y_j$ consequently
has a bounded, nonnegative real-analytic probability density $g_j$.

Neither density is identically zero, because its integral is one. A
nonzero real-analytic function has isolated real zeros, and hence at most
countably many. For every real $x$,

$$
f(x)=\int_{\mathbb R}g_0(x-y)g_1(y)\thinspace dy>0.
$$

The integrand is positive for $g_1(y)\thinspace dy$-almost every $y$, and that measure
has total mass one. The convolution is continuous, so it equals the
continuous density (I4.4.3) at every point, not just almost everywhere.
Smoothness alone would not imply this positivity; the independent
subseries and analyticity supply the additional argument.

#### The limit is not Gaussian

Let $A_4=\sum_p a_p^4>0$. The independent-sign moment identities give

$$
\mathbb E X=0,\qquad \mathbb E X^2=V,\qquad
\mathbb E X^4=3V^2-2A_4.
$$

The passage from finite sums to $X$ is valid in $L^4$: a tail has fourth
moment at most three times the square of its tail variance. Thus the
fourth cumulant is $-2A_4<0$, whereas a centered Gaussian has fourth
cumulant zero. The persistent contribution of the first few primes is
also why adding more prime blocks does not justify a central limit
approximation. I4.8 records separate certified numerical enclosures for
the moments; no numerical value of $f(0)$ is part of I4.4.

<a id="i46"></a>

### I4.6 Exact coupling error and its asymptotic constant

**Plain statement:** Let $s_p(n)$ be the sum of the base $p$ digits of $n$.
For the common-sign coupling, the exact mean-square error is

$$
E_n=\sum_{p\le n}
\left(\frac{s_p(n)\log p}{n(p-1)}
      +\frac{2\mathbf1_{p=2}\log2}{n}\right)^2
   +\sum_{p>n}\left(\frac{\log p}{p-1}\right)^2.
\tag{I4.6.1}
$$

It obeys the explicit bound below for every $n\ge4$, and

$$
E_n\sim\bigl(\log(2\pi)-\gamma\bigr)\frac{\log n}{n},
\tag{I4.6.2}
$$

where $\gamma$ is Euler's constant. The constant is approximately
$1.2606614015$. This asymptotic specifies no finite numerical cutoff.

**Proof idea:** Legendre's digit-sum identity gives the exact coefficient
error. An elementary digit bound controls small primes. For primes of
size comparable to $n$, the error is governed by $\lbrace n/p\rbrace$; scaled prime
counting turns its squared contribution into a convergent integral.
Partial summation supplies the tail, and Stirling's expansion evaluates
the integral constant.

#### Exact identity and an elementary finite bound

Legendre's formula is

$$
v_p(n!)=\frac{n-s_p(n)}{p-1}.
$$

Subtracting $b_{n,p}$ from $a_p$ and using orthogonality of the centered
signs gives (I4.6.1).

For every integer base $p\ge2$ and $n\ge1$,

$$
s_p(n)\le\frac{(p-1)\log(n+1)}{\log p}.\tag{I4.6.3}
$$

To prove this, write $n=\sum_jd_jp^j$. The product $\prod_j(d_j+1)$ counts
the distinct integers whose base $p$ digits are at most the respective
$d_j$. All lie between zero and $n$, so the product is at most $n+1$.
Concavity of $\log$ gives
$\log(d+1)\ge d\log p/(p-1)$ for $0\le d\le p-1$. Summing over the
digits proves (I4.6.3).

Put $L=\log(n+1)$ and $c_2=2\log2$. For every $n\ge4$,

$$
E_n\le
\frac{\pi(n)L^2+2c_2L+c_2^2}{n^2}
+\left(\frac{n+1}{n}\right)^2
  \frac{(\log n)^2+2\log n+2}{n}.
\tag{I4.6.4}
$$

The first term includes the extra correction at $p=2$. For the second,
$p/(p-1)\le(n+1)/n$ when $p>n$, and the decreasing function
$(\log x/x)^2$, for $x>e$, gives

$$
\sum_{m>n}\left(\frac{\log m}{m}\right)^2
\le\int_n^\infty\left(\frac{\log x}{x}\right)^2dx
=\frac{(\log n)^2+2\log n+2}{n}.
$$

In particular $E_n=O((\log n)^2/n)$ without any prime-distribution
theorem. The error itself is the exact square-sum (I4.6.1), not this
generally loose upper estimate.

#### The prime tail

The [prime number theorem, NIST DLMF (27.2.3)](https://dlmf.nist.gov/27.2.E3)
implies

$$
\sum_{p>y}a_p^2\sim\frac{\log y}{y}.\tag{I4.6.5}
$$

Replacing $(p-1)^{-2}$ by $p^{-2}$ changes the tail by
$O((\log y)^2/y^2)$. For $g(x)=(\log x)^2/x^2$, partial summation gives

$$
\sum_{p>y}g(p)=-g(y)\pi(y)-\int_y^\infty\pi(x)g'(x)\thinspace dx.
$$

The boundary term is asymptotic to $-\log y/y$. Since
$-g'(x)=2\log x(\log x-1)/x^3$, the integral with the minus sign is
asymptotic to

$$
2\int_y^\infty\frac{\log x-1}{x^2}\thinspace dx
=\frac{2\log y}{y}.
$$

The relative prime-counting error is uniformly small for $x\ge y$ as
$y\to\infty$, and the integrand is eventually nonnegative. This proves
(I4.6.5), including the tail coefficient one in (I4.6.2).

#### The contribution from primes at most $n$

The correction at two changes the squared-error sum by at most

$$
\frac{4\log2\log(n+1)+4(\log2)^2}{n^2},
$$

which is negligible compared with $\log n/n$. Consider the uncorrected
coefficients for this asymptotic calculation.

Fix $0<\eta<1$. For $\eta n\le p\le n$ and sufficiently large $n$, one
has $p^2>n$, so $v_p(n!)=\lfloor n/p\rfloor$. Exactly,

$$
a_p-\frac{v_p(n!)\log p}{n}
=\frac{\log p}{n}\left\lbrace\frac np\right\rbrace
+\frac{\log p}{p(p-1)}.
\tag{I4.6.6}
$$

The second term is $O_\eta(\log n/n^2)$ uniformly on this interval and
is negligible, including its cross terms. Also $\log p/\log n\to1$
uniformly there. From the prime number theorem, the measures

$$
\frac{\log n}{n}\sum_{\eta n\le p\le n}\delta_{p/n}
$$

converge to Lebesgue measure on $[\eta,1]$. This follows for intervals
directly from prime counting, and then for bounded Riemann-integrable
functions by step-function approximation. The function $\lbrace1/x\rbrace^2$
has only finitely many discontinuities on this fixed interval. Hence

$$
\frac n{\log n}\sum_{\eta n\le p\le n}
\left(a_p-\frac{v_p(n!)\log p}{n}\right)^2
\longrightarrow\int_\eta^1\lbrace1/x\rbrace^2\thinspace dx.
\tag{I4.6.7}
$$

For $p<\eta n$, (I4.6.3) bounds the limsup of the same normalized sum
by $\eta$, since

$$
\frac n{\log n}\thinspace
\frac{\pi(\eta n)\log^2(n+1)}{n^2}\longrightarrow\eta.
$$

Letting $\eta\downarrow0$ gives the inside contribution

$$
I=\int_0^1\lbrace1/x\rbrace^2\thinspace dx
   =\int_1^\infty\frac{\lbrace t\rbrace^2}{t^2}\thinspace dt.
$$

On each unit interval,

$$
\int_k^{k+1}\frac{(t-k)^2}{t^2}\thinspace dt
=2-\frac1{k+1}-2k\log(1+1/k).
$$

Writing $H_j=\sum_{i=1}^j1/i$, the sum through $k=K$ is

$$
2K+1-H_{K+1}-2K\log(K+1)+2\log(K!).
$$

The [logarithmic Stirling expansion, NIST DLMF
(5.11.1)](https://dlmf.nist.gov/5.11.E1) and
$H_{K+1}-\log K\to\gamma$ therefore give

$$
I=\log(2\pi)-\gamma-1.
$$

Adding the tail coefficient one proves (I4.6.2).

#### Consequence for comparisons of distributions

For any real-valued function with Lipschitz constant one,

$$
|\mathbb Eh(X_n)-\mathbb Eh(X)|\le\sqrt{E_n}.
$$

Both the first and second Wasserstein distances are therefore at most
$\sqrt{E_n}=O(\sqrt{\log n/n})$. This is the cost of the specified
coupling; no assertion of optimality is made.

<a id="i47"></a>

### I4.7 A local law at a proved shrinking scale

**Plain statement:** Let $F_n,F$ be the distribution functions of $X_n,X$,
and let $M=\Vert f\Vert_\infty$. Whenever $0<E_n<1$, their Kolmogorov distance
satisfies

$$
d_K(F_n,F)\le M\sqrt{2E_n\log(1/E_n)}+2E_n
=O\left(\frac{\log n}{\sqrt n}\right).
\tag{I4.7.1}
$$

If $w_n>0$ eventually, $w_n\to0$, and $\log n/\sqrt n=o(w_n)$, then

$$
\sup_{x\in\mathbb R}
\left|\frac{\Pr(x<X_n\le x+w_n)}{w_n}-f(x)\right|
\longrightarrow0.
\tag{I4.7.2}
$$

**Proof idea:** The common-sign coupling has an exponential deviation bound;
the limiting density controls the probability in a tolerance interval.
Choose the tolerance from the exact mean-square error, then subtract
distribution functions at the two ends of a short interval.

For every $h>0$,

$$
F_n(x)\le F(x+h)+\Pr(|X_n-X|>h)
\le F(x)+Mh+2\exp\left(-\frac{h^2}{2E_n}\right),
$$

using the Rademacher deviation bound proved in I4.4. The reverse comparison
is identical. For $0<E_n<1$, choose
$h=\sqrt{2E_n\log(1/E_n)}$; the exponential term is exactly $2E_n$.
This proves the first inequality in (I4.7.1). By I4.6,
$E_n\sim(\log(2\pi)-\gamma)\log n/n$, so
$\log(1/E_n)\sim\log n$, giving the stated rate.

An alternative bound valid for every $n\ge4$ follows from Chebyshev's
inequality:

$$
d_K(F_n,F)\le Mh+E_n/h^2
\quad\Longrightarrow\quad
d_K(F_n,F)\le3\thinspace2^{-2/3}M^{2/3}E_n^{1/3}.
$$

The sharper asymptotic statement (I4.7.1) uses the additional exponential
deviation bound. The constants $M$ and $K=\Vert f'\Vert_\infty$ are finite by
I4.4; no explicit numerical values are required. For every $w>0$,

$$
\sup_x\left|\frac{\Pr(x<X_n\le x+w)}w-f(x)\right|
\le\frac{2d_K(F_n,F)}w+\frac K2w.
\tag{I4.7.3}
$$

The first term compares the endpoint distribution functions. The second
bounds the difference between $f(x)$ and its average on $[x,x+w]$ using
the bounded derivative. The stated assumptions on $w_n$ make both terms
tend to zero.

For every fixed $0<b<1$, positive widths tending to zero and satisfying
$w_n\ge\exp(- (\log n)^b)$ obey $\log n/\sqrt n=o(w_n)$, since
$\tfrac12\log n-(\log n)^b-\log\log n\to\infty$.
This portion of the range described in R4.3 is therefore covered for the
normalized variable here. The full R4.3 range $b<3/2$, in particular its
thinner widths with $b\ge1$, remains unestablished by this argument, as
does its separate RH variant. Those claims retain their own evidence
statuses. I4.9 explains the additional discrete obstruction at the much
smaller scale corresponding to a factor gap of one.

<a id="i45"></a>

### I4.5 Exact finite split counts, reproduced over a stated range

**Plain statement:** For every integer $4\le n\le64$, two independent
integer methods agree on the counts of ordered coprime splits satisfying
$|X_n|\le\log2$, $|X_n|\le\log(3/2)$, $\max(u,v)/\min(u,v)\le2$,
and $|v-u|\le n$, and on the minimum absolute factor gap. There are
61 rows and 2,017,940 ordered assignments in this computation. Only
$n=4,5,7$ have a split in the last window within this checked range.

**Proof idea:** This is a finite computational claim. The first method
builds blocks from Legendre's floor sums and visits all subsets in Gray
code order. The second factors each factorial multiplier by trial division,
builds the blocks independently, and counts divisor products using two
halves, sorted products and exact integer intervals. Their complete rows
must agree before a certificate is written.

| $n$ | Ordered assignments | $\vert X_n\vert\le\log2$ | $\vert X_n\vert\le\log(3/2)$ | Factor ratio $\le2$ | Factor gap $\le n$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 4 | 4 | 2 | 2 | 2 |
| 5 | 8 | 8 | 6 | 2 | 2 |
| 7 | 16 | 14 | 8 | 4 | 2 |
| 10 | 16 | 10 | 6 | 0 | 0 |
| 20 | 256 | 146 | 90 | 14 | 0 |
| 30 | 1,024 | 536 | 322 | 8 | 0 |
| 40 | 4,096 | 2,020 | 1,232 | 58 | 0 |
| 50 | 32,768 | 15,862 | 9,758 | 404 | 0 |
| 64 | 262,144 | 123,044 | 75,136 | 2,222 | 0 |

The logarithmic conditions are evaluated without floating-point logarithms.
For $l=\min(u,v)$ and $h=\max(u,v)$, they are respectively $h\le2^n l$
and $2^n h\le3^n l$. The ratio and gap tests also use integers. The
minimum gap is independently obtained by exhaustive updates and by the
nearest available divisor products around $\sqrt{N_n}$.

The complete rows are in
[random-split-exact.json](../docs/certificates/random-split-exact.json).
Their canonical row SHA-256 is
`dedda4f97a5d84ba3239ac0658e3e69f86de7bb12e6631a7b190ba6e14ba9ae2`.
The original I4.5 entry referred to checks through 100 and five further
indices through 150 whose scripts had been removed. Those larger ranges
are not reproduced or promoted here. This entry records the present,
reproducible range, and makes no new search claim beyond it.

<a id="i48"></a>

### I4.8 Certified moments and finite coefficient errors

**Plain statement:** Summation over all 78,498 primes through $10^6$,
with rigorous bounds for the remaining tail, gives the following outward
enclosures for the limiting law. The exact rational endpoints are stored
in the certificate; these decimal endpoints are rounded farther out.

| Quantity | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| $V=\mathbb E X^2$ | 1.385590022766 | 1.385810522561 |
| $A_4=\sum_p a_p^4$ | 0.367525070305 | 0.367525070306 |
| Fourth cumulant $-2A_4$ | -0.735050140612 | -0.735050140611 |
| $\mathbb E X^4$ | 5.024528992957 | 5.026362272707 |
| Excess kurtosis $-2A_4/V^2$ | -0.382866589849 | -0.382744761811 |

Finite moments are also enclosed at
$n=4,10,20,50,100,1000,10000,100000,1000000$. The part of the coupling
error coming from primes at most $n$ is enclosed at
$n=10,100,1000,10000,100000,1000000$. A separate program checks all
64 reported intervals, including the two tail bounds, by a different
logarithm algorithm, prime generator, factorial valuation identity and
arithmetic representation.

**Proof idea:** One program uses integer bounds for a truncated
inverse-hyperbolic-tangent series and fixed-point rational interval
arithmetic. The other uses directed Decimal arithmetic at 50 significant
digits and adjacent representable bounds around the correctly rounded
logarithm. Both add proved upper bounds for all omitted primes. Exact
integer cross multiplication checks that every independent enclosure lies
inside the primary enclosure.

#### Logarithm and tail certificates

The primary program reduces an integer $q$ as $q=2^e r$, $1\le r<2$,
and puts $z=(r-1)/(r+1)\in[0,1/3)$. It uses 32 terms of

$$
\log r=2\sum_{j=0}^{31}\frac{z^{2j+1}}{2j+1}+R,
\qquad 0\le R\le\frac{2z^{65}}{65(1-z^2)}.
$$

The same formula with $z=1/3$ encloses $\log2$. Every term is bounded
using integer division at scale $10^{24}$; the positive remainder is
rounded upward. All moment arithmetic thereafter retains rational
enclosures. Prime blocks use a sieve and factorial valuations use floor
sums. The independent program instead generates primes by trial division
and uses the base $p$ digit-sum identity for factorial valuations.

For an integer cutoff $P\ge3$, monotonicity and comparison with all integers give

$$
\sum_{p>P}a_p^2\le
\left(\frac{P+1}{P}\right)^2
\frac{\log^2P+2\log P+2}{P},
$$

$$
\sum_{p>P}a_p^4\le
\left(\frac{P+1}{P}\right)^4\frac1{P^3}
\left(\frac{\log^4P}{3}+\frac{4\log^3P}{9}
+\frac{4\log^2P}{9}+\frac{8\log P}{27}+\frac8{81}\right).
$$

These are integral bounds for $(\log x/x)^2$ and $(\log x/x)^4$.
They require no numerical prime number theorem and are deliberately
conservative. The variance enclosure is limited mainly by the tail bound,
not by logarithm rounding. The independent program relies on the documented
correct rounding of Python's Decimal logarithm, and uses the preceding and
following representable values to enclose the exact result; see the
[Python 3.12 Decimal specification](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.ln).
This software check is not a Lean proof or a verified implementation of
the arithmetic runtime.

#### Finite coefficient error is only part of the total error

Write

$$
A_n=\sum_{p\le n}(a_p-b_{n,p})^2,\qquad
E_n=A_n+\sum_{p>n}a_p^2.
$$

| $n$ | Lower bound on $nA_n/\log n$ | Upper bound |
| ---: | ---: | ---: |
| 100 | 0.258177555846 | 0.258177555847 |
| 1,000 | 0.242824951493 | 0.242824951494 |
| 10,000 | 0.236781628525 | 0.236781628526 |
| 100,000 | 0.235579741154 | 0.235579741155 |
| 1,000,000 | 0.237505346860 | 0.237505346861 |

I4.6 proves that the eventual limit of this normalized **inside** term is
$\log(2\pi)-\gamma-1\approx0.2606614015$. These finite values are not
monotone and remain below the limit; they do not prove the asymptotic.
The omitted prime tail contributes a further one to the normalized total
error. Confusing $A_n$ with $E_n$ would miss most of the leading constant.

<a id="i49"></a>

### I4.9 A discrete obstruction at the Brocard gap scale

**Plain statement:** For $n\ge4$, $X_n$ has exactly $2^{\pi(n)}$ distinct
atoms, each of mass $2^{-\pi(n)}$. If $h_n>0$ and
$2^{\pi(n)}h_n\to0$, then for any fixed real $x$ the quantities

$$
\frac{\Pr(|X_n-x|\le h_n)}{2h_n}
$$

cannot converge to the strictly positive finite value $f(x)$.
For the plateau window

$$
h_n=\frac2n\operatorname{arsinh}\left(\frac{n}{2\sqrt{N_n}}\right)
\sim\frac1{\sqrt{N_n}},
$$

the exact probability is

$$
\Pr(|X_n|\le h_n)
=2^{1-\pi(n)}\mathbf1_{\lbrace n!+1\text{ is a square}\rbrace}.
\tag{I4.9.1}
$$

**Proof idea:** Unique prime factorization makes the assignments and their
log-ratios distinct. The smallest positive interval probability is one
atom, which is already too large relative to these widths for a positive
density approximation. The rough-gap plateau I4.1 turns the window
$|v-u|\le n$ into $|v-u|=1$, and the consecutive-factor equivalence A1.1
identifies the latter with Brocard's equation.

Each prime at most $n$ occurs in $N_n$: at two its exponent is at least
one, since $v_2(n!)\ge3$ for $n\ge4$. Assigning all blocks therefore
gives $2^{\pi(n)}$ different values of $u$. Since $v/u=N_n/u^2$, their
log-ratios are also different. An interval mass is an integer multiple
of $2^{-\pi(n)}$. Its normalized value is either zero or at least

$$
\frac1{2^{\pi(n)+1}h_n}\longrightarrow\infty.
$$

Such a sequence cannot converge to any finite positive constant. This
argument uses no conjecture about which indices solve Brocard's equation.

For any ordered split, elementary algebra gives the exact identity

$$
|v-u|=2\sqrt{N_n}\sinh\left(\frac n2|X_n|\right).
$$

Consequently $|X_n|\le h_n$ is equivalent to $|v-u|\le n$. A zero gap
is impossible because $N_n>1$ and the factors are coprime. By I4.1 every
positive gap at most $n$ is one. Equivalently, a prime dividing such a gap
would be at most $n$, so would divide $N_n$, contradicting coprimality.
If a unit-gap split exists, its unordered factors are the unique positive
integers $a,a+1$ with $a(a+1)=N_n$; their two orientations give the
factor of two in (I4.9.1). Also $(2a+1)^2=n!+1$, and the reverse
construction follows from an odd square root of $n!+1$.

Finally $n/\sqrt{N_n}\to0$, so the stated asymptotic for $h_n$ follows
from $\operatorname{arsinh}t\sim t$. Since $\pi(n)\le n$,
$2^{\pi(n)}h_n\to0$: indeed $2^n/\sqrt{n!}\to0$, as seen either
from Stirling's formula or its successive ratio $2/\sqrt{n+1}$.
The literal unit-gap half-width is smaller still,

$$
h_n^{(1)}=\frac2n\operatorname{arsinh}
\left(\frac1{2\sqrt{N_n}}\right)\sim\frac1{n\sqrt{N_n}}.
$$

Both windows contain exactly the same atoms by the plateau property.
The positive analytic limit in I4.4 therefore cannot be extrapolated to
either window. I4.7 is a proved statement at larger widths; I4.9 proves
failure at these much smaller widths. Neither statement classifies all
Brocard indices.

## Reproduction and proof status

From the repository root:

~~~sh
python3 scripts/probability/split_exact_check.py --output docs/certificates/random-split-exact.json
python3 scripts/probability/split_decimal_verify.py --certificate docs/certificates/random-split-exact.json --output docs/certificates/random-split-independent.json
python3 -I scripts/check.py
~~~

The programs use only the Python standard library. The second run records
the SHA-256 of the first certificate and checks 64 interval enclosures;
the first also asserts equality of the two complete finite count tables.
The [independent certificate](../docs/certificates/random-split-independent.json)
records the methods and rounding precision.

I4.4, I4.6, I4.7 and I4.9 have written proofs assessed in the
[independent AI referee record](../docs/reviews/I4-random-coprime-splits-review.md).
I4.5 and I4.8 are finite computations. The auxiliary source
[RandomSplitDraft.lean](../lean/RandomSplitDraft.lean) expresses the
negative fourth-cumulant corollary for a finite sign sum; it does not
formalize the infinite law or error asymptotic. The pinned Lean toolchain
was unavailable in this run (lake: command not found), so this file is
explicitly unbuilt and no new claim is marked formalized.

## Sources and verification scope

- Rick Durrett, *Probability: Theory and Examples*, fifth edition,
  author-hosted version dated January 11, 2019: Theorem 2.5.6, printed p. 84,
  and Theorem 3.3.14, printed p. 130. The statements and adjacent proof text
  were inspected. [Author's text](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf)
- NIST DLMF, §27.2(i), equation (27.2.3), the prime number theorem;
  and §5.11(i), equation (5.11.1), the logarithmic Stirling expansion.
  Both statements were inspected. [Prime counting](https://dlmf.nist.gov/27.2.E3)
  · [Stirling expansion](https://dlmf.nist.gov/5.11.E1)
- Python 3.12 documentation, Decimal.ln and Decimal.next_minus/next_plus:
  correctly rounded logarithms and adjacent representable values.
  [Arithmetic specification](https://docs.python.org/3.12/library/decimal.html)

The coupling constant, characteristic-function estimate, positivity
assembly and local law are the written derivations here, rather than
theorems attributed directly to those references. The separate calculation
and review records specify their own finite ranges and verification methods.

## Continuation (unreviewed draft)

See [Fine local laws and arbitrary prime-prefix assignments](I4-fine-local-law.md) for a subsequent written proof of the full R4.3 fixed b<3/2 width range and a sharp prime-prefix capacity threshold with superpolynomially fine completion. The continuation is not yet independently refereed or Lean-checked; the existing registry statuses are unchanged.
