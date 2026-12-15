# A coprime reduction for the quadratic large sieve

We seek a quantitative version of [E3.77](E-cross-residue-rank.md)
near the limiting product sizes. Take $m$ a positive integer,
$(a_n)$ a finitely supported complex sequence on positive odd
squarefree integers, and $\chi_m(n)=(m/n)$ the Jacobi symbol in
the denominator, including $\chi_m(1)=1$. Coefficients at all
other positive integers are taken to be zero. A star on a sum
restricts each starred index to positive odd squarefree integers.

### E3.108 The extra terms are squares

**Plain statement:** For each fixed $m$,

$$
\begin{aligned}
 &\sum_{\Delta}^{\ast}
   \sum_{\substack{u,v\cr(u,v)=1}}^{\ast}
   a_{\Delta u}\overline{a_{\Delta v}}\chi_m(u)\chi_m(v)\\
 &\qquad=\sum_{h\mid m}
   \left|\sum_{(m,n)=h}^{\ast} a_n\chi_m(n/h)\right|^2
 \ \ge\ \left|\sum_n^{\ast}a_n\chi_m(n)\right|^2 .
 \end{aligned} \tag{1}
$$

No absolute values are needed around the coprime double sums
on the left. This also holds when $m$ has a square factor.

**Proof idea:** Cancel the common divisor of the two indices
before evaluating their Jacobi symbols. A nonzero term then
requires their prime factors dividing $m$ to match exactly.
On each matching class canceling the other common primes
has no effect on the product of signs.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.QuadraticSieve.coprime_identity`](../lean/drafts/CoprimeJacobi.lean) — The finite complex identity with Δ taken to be the gcd of the two indices.
- [`Brocard.Draft.QuadraticSieve.coprime_majorant`](../lean/drafts/CoprimeJacobi.lean) — The square on the class with gcd one gives the lower bound.

**Proof.** Fix two indices $i,j$ with nonzero coefficients.
The only occurrence of $a_i\overline{a_j}$ on the left
in the formal expansion is at $\Delta=(i,j)$ with
$u=i/\Delta,\ v=j/\Delta$. If $(m,i)\ne(m,j)$ then, by
squarefreeness, some prime of $m$ divides exactly one index.
It survives in $u$ or $v$, giving zero, and there is no pair
in a common class on the right. If $(m,i)=(m,j)=h$, then
$h\mid\Delta$ and $(m,\Delta/h)=1$ by squarefreeness. Therefore

$$
\chi_m(i/h)\chi_m(j/h)
 =\chi_m(u)\chi_m(v)\chi_m(\Delta/h)^2
 =\chi_m(u)\chi_m(v).
$$

This gives termwise equality with the expanded square for $h$,
including $i=j$. Keeping only the square for $h=1$ proves the
inequality since all other indices have $\chi_m(n)=0$. An
individual summand indexed by $\Delta$ need not be nonnegative.

### E3.109 Gaussian cancellation on coprime pairs

**Plain statement:** Let $q>1$ be odd squarefree with
$q\equiv1\bmod4$. For $X\ge3$, $q\le4X^2$, $X\le M\le X^2$
and $K=(X^2/M)(\log X)^2$, write $s(r)$ for the squarefree part
of $|r|$ when $r\ne0$. Put

$$
g(t)=e^{-\pi t^4},\qquad
 I=\int_{\mathbb R}g(t)\thinspace dt,\qquad
 R(y)=\sum_{j\in\mathbb Z\setminus\lbrace0\rbrace}g(j/y)-Iy\quad(y>0).
$$

Uniformly for each fixed $A>0$,

$$
\begin{aligned}
 &\sum_{\substack{r\in\mathbb Z\setminus\lbrace0\rbrace\cr s(r)>K}}
     e^{-\pi(r/M)^2}(r/q)\\
 &=\sum_{\substack{s\le K\cr s\ \mathrm{squarefree}}}
    (s/q)\sum_{d\mid q}\mu(d)
    \left[\frac{M}{\sqrt q}
      R\left(\frac{\sqrt q}{d\sqrt{Ms}}\right)
      -R\left(\frac{\sqrt M}{d\sqrt s}\right)\right]
      +O_A(X^{-A}).
 \end{aligned}
\tag{2}
$$

The outer sum on the right uses **positive** $s$, including even ones.

**Proof idea:** Complete the sum on the left before removing
small squarefree parts. Gaussian summation exchanges $M$ and
$q/M$. In the transformed sum only small squarefree parts
matter. In both sums separate a square factor and impose
coprimality on it. The two integral terms agree for every
choice of $s,d$ and cancel.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.gaussian_fourier`](../lean/drafts/GaussianFourier.lean) — Gaussian summation grouped by residues, including summability. The Fourier eigenvalue identity is assumed.

**Proof.** For $\chi(r)=(r/q)$ the finite Fourier sum
$\sum_{a\bmod q}\chi(a)e^{2\pi iak/q}$ equals $\sqrt q\thinspace\chi(k)$
for all integers $k$. See K. Soundararajan, *Nonvanishing of
quadratic Dirichlet L-functions at* $s=1/2$, Annals of Mathematics
152 (2000), 447–488, [§2.2, p. 456, before Lemma 2.3](https://arxiv.org/pdf/math/9902163#page=10).
We checked the normalization there. Its multiplier is one for
$q\equiv1\bmod4$. The transform of $e^{-\pi(t/M)^2}$ at frequency
$\xi$ is $M e^{-\pi(M\xi)^2}$ with negative Fourier exponent.
For $M=1$ differentiation and integration by parts give the
equation $f'=-2\pi\xi f$ with $f(0)=1$ by the Gaussian integral.

Periodize this Gaussian with period $q$. Its Fourier coefficients
are the transform at $k/q$ divided by $q$, by integration over
all translates. The series converges absolutely and represents
the continuous periodization by Fourier uniqueness. Sum at the
integer residues against $\chi$ to obtain

$$
\sum_{r\in\mathbb Z} e^{-\pi(r/M)^2}\chi(r)
 =\frac M{\sqrt q}\sum_{r\in\mathbb Z}
   e^{-\pi(r M/q)^2}\chi(r).
$$

Both zero terms vanish. On the right, omitting $s(r)>K$ costs
$O_A(X^{-A})$ since $|r|M/q>K M/q\ge(\log X)^2/4$ there.
For example keep half the exponential for this bound and sum
the remaining Gaussian at cost $O(1+q/M)$.

Now subtract the terms with $s(r)\le K$ at the original scale.
In each short sum write $r=s j^2$ or $-s j^2$, accounting
for both signs by $j\in\mathbb Z\setminus\lbrace0\rbrace$ since $\chi$
is even. The character factor is $(s/q)\mathbf1_{(j,q)=1}$.
Use $\sum_{d\mid(j,q)}\mu(d)$ for the indicator and sum over
$j/d$. Inserting $R$ is exact since

$$
\frac M{\sqrt q}\cdot\frac{\sqrt q}{d\sqrt{Ms}}
 =\frac{\sqrt M}{d\sqrt s}.
$$

All rearrangements preceding the finite truncation are absolutely
convergent.

### E3.110 Separating the remainder

**Plain statement:** For the function $R$ above and $0<t<1$,
there exists a function $G_t$ such that

$$
R(y)=\int_{\mathbb R}G_t(v)y^{t+iv}\thinspace dv,\qquad
 \int_{\mathbb R}|G_t(v)|\thinspace dv\ll \frac1{t(1-t)}. \tag{3}
$$

The implied constant is absolute.

**Proof idea:** The error in a Riemann sum is controlled by
total variation. The same applies after differentiating with
respect to $\log y$. Subtract the integral and take the Fourier
transform on that logarithmic scale.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.remainder_mellin`](../lean/drafts/MellinRemainder.lean) — Inversion from the two growth bounds, continuity and vertical integrability, with the sign and norm normalization.

**Proof.** For $j=0,1,2$ let $g_j(w)=(-w\thinspace d/dw)^j g(w)$.
These functions are rapidly decreasing with their derivatives
and have integral $I$ by parts. Thus

$$
(y\thinspace d/dy)^j R(y)=\sum_{k\ne0}g_j(k/y)-Iy\ll \min(y,1).
$$

Termwise differentiation on compact subintervals of $y>0$
is justified by rapid decrease. For $y\le1$ use
$g_j(w)\ll |w|^{-2}$ for $|w|\ge1$. For $y\ge1$, the error
including the zero term is at most $\int|g' _ j|$ by integrating
over each interval $[k/y,(k+1)/y]$ and multiplying by $y$.
The omitted term is bounded.

Consequently $H(x)=e^{-tx}R(e^x)$ and its first two derivatives
are integrable with norms $O(t^{-1}+(1-t)^{-1})$. They tend to
zero at both ends. With
$G_t(v)=(2\pi)^{-1}\int H(x)e^{-ivx}\thinspace dx$ the same bound
multiplied by $(1+v^2)^{-1}$ follows by two integrations by
parts. Fourier inversion for an integrable continuous function
with integrable transform now gives (3). One can also multiply
the inversion integral by $e^{-\epsilon v^2}$ inside the integral,
use the Gaussian transform and let $\epsilon$ decrease to zero.
The normalized Gaussians converge as an approximate identity
and the original integral converges by domination.
