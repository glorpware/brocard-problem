# K4: power weights and the universal transition at logarithmic sampling

**Evidence status: derived written proofs, refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database).**
No complete Lean verification is claimed. These results are unconditional and
do not use the standing abc hypothesis. No novelty or priority claim is made.

Written on 2026-12-09. Claim IDs:
**K4.15** for fixed power weights and **K4.16** for the uniform transition when
the weight exponent tends to one.

## 1. Definitions, quantifiers, and input

Fix a real base $b>1$ and a positive integer block length $r$. Put

$$
L=\log b,\qquad e(t)=\exp(2\pi i t),\qquad
x_n=\log_b(n!),\qquad
z_n=(x_n,x_{n+1},\ldots,x_{n+r-1})\bmod1\in\mathbb T^r,
$$

where $\mathbb T=\mathbb R/\mathbb Z$. All logarithms without a subscript
are natural. Indices start at $n=1$, including every finite initial term.
The horizon $N$ counts starting indices; its last block ends at $N+r-1$.

For every real $s$ and positive integer $N$, define

$$
W_s(N)=\sum_{n=1}^N n^{-s},\qquad
\nu_{N,s}^{(r)}=\frac1{W_s(N)}\sum_{n=1}^N n^{-s}\delta_{z_n}.
\tag{1.1}
$$

All weights are positive, even when $s$ is negative. There is no requirement
that the weights decrease in the fixed $s$ statements. Define the progression
map and its Haar probability law by

$$
\Phi_r(u,v)=(u+jv\bmod1) _ {j=0}^{r-1},\qquad
H_r=\Phi_r(\mathbb T^2),\qquad
\mathcal H_r=(\Phi_r) _ \ast(du\thinspace dv).
\tag{1.2}
$$

For $r=1$, this is uniform circle measure. For $r\ge2$, the first two
coordinates determine $u,v$, and $H_r$ is a two-dimensional torus. For
$r\ge3$ its points satisfy

$$
z_{j+2}-2z_{j+1}+z_j=0\pmod1\qquad(0\le j\le r-3).
\tag{1.3}
$$

For a fixed integer Fourier vector $h=(h_0,\ldots,h_{r-1})$, put

$$
A=\sum_jh_j,\qquad B=\sum_jjh_j,\qquad
t_B=\frac{2\pi B}{L},\qquad
a_h(n)=e\negthinspace\left(\sum_jh_jx_{n+j}\right).
\tag{1.4}
$$

The Haar moment under convention (1.4) is

$$
\int_{H_r}e(h\cdot z)\thinspace d\mathcal H_r(z)
=\int_{\mathbb T^2}e(Au+Bv)\thinspace du\thinspace dv
={\bf1} _ {A=B=0}.
\tag{1.5}
$$

For $r\ge3$, a nonzero vector can satisfy $A=B=0$: $(1,-2,1)$ is an
example. Its limiting moment is **one**, not zero. Every error estimate below
compares with the correct moment (1.5).

### Precisely the existing input used

The [K4.6 proof, §3](K4-adjacent-correlations.md) establishes the
following two facts, uniformly over positive integer indices, with constants
depending only on the fixed $b,r,h$:

$$
A\ne0\quad\Longrightarrow\quad
S_h(X):=\sum_{n\le X}a_h(n)=O_{b,r,h}(\sqrt X)
\qquad(X\ge1),
\tag{1.6}
$$

and, when $A=0$,

$$
a_h(n)=n^{it_B}+O_{b,r,h}(1/n).
\tag{1.7}
$$

The finitely many small values in (1.6) are absorbed by enlarging its constant.
For real $X\ge1$, the sum means $n\le\lfloor X\rfloor$, so the same bound
holds. For clarity, (1.7) follows from the exact identity

$$
\sum_jh_jx_{n+j}=B\log_b n+R_h(n),\qquad
R_h(n)=\frac1L\sum_jh_j\sum_{\ell=1}^j\log(1+\ell/n),
\tag{1.8}
$$

with

$$
|R_h(n)|\le\frac{D_h}{Ln},\qquad
D_h=\sum_j|h_j|\frac{j(j+1)}2.
\tag{1.9}
$$

The inequality $|e(u)-e(v)|\le2\pi|u-v|$ proves (1.7) with an error constant
$2\pi D_h/L$. These statements retain the finite initial indices, rather
than assuming an asymptotic formula already valid at $n=1$.

The source of (1.6) is the inspected second-derivative estimate and exact
trigamma series recorded in that earlier note; no new analytic theorem is
imported here. All weighting, normalization, and transition arguments are
proved below by summation by parts and explicit integrals.

## 2. Fixed power weights: complete classification (K4.15)

### Theorem 2.1

Fix $b>1$, $r\ge1$, and a real exponent $s$ **before** sending $N$ to
infinity.

1. **If $s<1$**, let $T_s$ have density $(1-s)t^{-s}$ on $(0,1)$, independently
   of a uniform circle variable $U$. Along every sequence $N_k\to\infty$
   for which $\tau_{N_k}=\log_b N_k\bmod1\to\tau$ on the circle,

   $$\nu_{N_k,s}^{(r)}\Longrightarrow \mu_{s,\tau}^{(r)}:={\rm Law} \bigl(U+j(\tau+\log_bT_s)\bmod1\bigr) _ {j=0}^{r-1}. \tag{2.1}$$

   These are all the cluster laws. For $r=1$ they coincide with uniform
   circle measure. For $r\ge2$ they are pairwise distinct as $\tau$ varies,
   so there is no global weak limit. Every coordinate is uniform, but no two
   distinct coordinates are independent in any of these cluster laws.

2. **If $s=1$**, there is a global limit

   $$\nu_{N,1}^{(r)}\Longrightarrow\mathcal H_r. \tag{2.2}$$

   Distinct coordinates are pairwise independent uniforms. For $r\ge3$,
   the full block is not mutually independent.

3. **If $s>1$**, there is a global atomic limit

   $$\nu_{N,s}^{(r)}\longrightarrow \nu_{\infty,s}^{(r)}= \frac1{\zeta(s)}\sum_{n=1}^{\infty}n^{-s}\delta_{z_n}, \qquad \zeta(s)=\sum_{n=1}^{\infty}n^{-s}. \tag{2.3}$$

   Convergence holds in total variation, with

   $$\sup_E|\nu_{N,s}^{(r)}(E)-\nu_{\infty,s}^{(r)}(E)| \le\frac{\sum_{n>N}n^{-s}}{\zeta(s)} \le\frac{N^{1-s}}{(s-1)\zeta(s)}. \tag{2.4}$$

   In particular the limit is not a continuous equidistribution law. Its
   marginals are atomic. If $r\ge3$, it is not concentrated on $H_r$.

The assertions include every fixed negative $s$. They do not assert
uniformity of the fixed $s<1$ error estimates as $s$ approaches one; the
different, uniform assertion needed for that passage is Theorem 5.1 below.

### 2.1 Normalization and weighted Fourier moments for $s<1$

For every fixed real $s<1$, elementary sum--integral comparison gives

$$
W_s(N)=\frac{N^{1-s}}{1-s}+O_s(1+N^{-s}).
\tag{2.5}
$$

For $s\ge0$, compare the positive decreasing function $x^{-s}$ with its
integral on each unit interval. The error is bounded by an absolute constant,
and the lower endpoint of the integral contributes another fixed constant.
For $s<0$ the function is increasing; using the other endpoint of each unit
interval bounds the error by $O_s(N^{-s})$. Thus (2.5) holds on both sides
of zero. In particular $W_s(N)\sim N^{1-s}/(1-s)$.

When $A\ne0$, summation by parts is the exact identity

$$
\sum_{n=1}^N n^{-s}a_h(n)
=N^{-s}S_h(N)+s\int_1^N S_h(x)x^{-s-1}\thinspace dx.
\tag{2.6}
$$

Taking absolute values uses $|s|$, so this step is valid for negative $s$
as well. Insert (1.6). For $s<1/2$, the bound is
$O_{b,r,h,s}(N^{1/2-s})$; at $s=1/2$ it is $O_{b,r,h}(1+\log N)$; and
for $1/2<s<1$ it is bounded independently of $N$. After division by (2.5),

$$
\frac{\sum_{n\le N}n^{-s}a_h(n)}{W_s(N)}
=O_{b,r,h,s}(\rho_s(N)),\qquad A\ne0,
\tag{2.7}
$$

where, for $N\ge2$,

$$
\rho_s(N)=
\begin{cases}
N^{-1/2},&s<1/2,\\
(1+\log N)N^{-1/2},&s=1/2,\\
N^{s-1},&1/2<s<1.
\end{cases}
\tag{2.8}
$$

Now suppose $A=0$. Multiplying (1.7) by $n^{-s}$ introduces a total error
bounded by a constant times $\sum_{n\le N}n^{-s-1}$. Also, for
$f(x)=x^{-s+it_B}$,

$$
\left|\sum_{n=1}^N f(n)-\int_1^N f(x)\thinspace dx\right|
\le |f(N)|+\int_1^N|f'(x)|\thinspace dx
\le N^{-s}+|{-s+it_B}|\int_1^N x^{-s-1}\thinspace dx.
\tag{2.9}
$$

The first inequality follows by separating $f(N)$ and comparing $f(n)$
with its integral on $[n,n+1]$ for $n<N$. Thus it is valid for complex
$f$ and includes the endpoint $n=N$.

For $s<1$, evaluation of the integral gives

$$
\int_1^N x^{-s+it_B}\thinspace dx
=\frac{N^{1-s+it_B}-1}{1-s+it_B}.
\tag{2.10}
$$

The denominator cannot vanish because $1-s>0$. Combining (1.7),
(2.5), and (2.9)--(2.10) gives

$$
\frac{\sum_{n\le N}n^{-s}a_h(n)}{W_s(N)}
=e(B\log_b N)\frac{1-s}{1-s+it_B}
 +O_{b,r,h,s}(\eta_s(N)),\qquad A=0,
\tag{2.11}
$$

where

$$
\eta_s(N)=
\begin{cases}
N^{-1},&s<0,\\
(1+\log N)/N,&s=0,\\
N^{s-1},&0<s<1.
\end{cases}
\tag{2.12}
$$

Indeed, both the error in (1.7) and the sum--integral error are
$O_{s,t_B}(N^{-s})$ for $s<0$, $O_{t_B}(1+\log N)$ for $s=0$, and
$O_{s,t_B}(1)$ for $s>0$. The error in the normalization (2.5) is no larger
at the resulting normalized scales. These estimates also include $B=0$.
Every quantity in (2.8) and (2.12) tends to zero for its stated fixed range.

### 2.2 Identification, completeness, and nonindependence

The density of $T_s$ is normalized because
$(1-s)\int_0^1t^{-s}\thinspace dt=1$. The Fourier moment of the proposed law (2.1)
is zero for $A\ne0$, by independence and uniformity of $U$. If $A=0$, it is

$$
e(B\tau)(1-s)\int_0^1t^{-s+it_B}\thinspace dt
=e(B\tau)\frac{1-s}{1-s+it_B}.
\tag{2.13}
$$

The integral is absolutely convergent for every fixed $s<1$. Equations
(2.7) and (2.11) identify every limiting Fourier moment along a convergent
horizon phase. Uniform approximation by trigonometric polynomials, with all
measures of mass one, proves weak convergence in (2.1).

Every phase $\tau$ occurs: for a representative $q\in[0,1)$, the horizons
$N_k=\lceil b^{k+q}\rceil$ tend to infinity and have circle phases tending
to $\tau$. Conversely, compactness of the circle lets one extract a
convergent phase from any sequence of horizons. Applied after a proposed
weakly convergent subsequence, this identifies every possible cluster law.

If $r\ge2$, the Fourier vector $(-1,1,0,\ldots,0)$ has moment

$$
e(\tau)\frac{1-s}{1-s+2\pi i/L},
\tag{2.14}
$$

which is nonzero and distinguishes all circle phases. This proves both
distinctness of the cluster laws and absence of a global limit. For $r=1$,
all nonzero characters have $A\ne0$, so the global marginal law is uniform.

Every coordinate of (2.1) is uniform, since it is a translate of $U$
conditional on $T_s$. For any two distinct positions $j,k$, the character
of their difference has moment

$$
e((k-j)\tau)\frac{1-s}{1-s+2\pi i(k-j)/L}\ne0.
\tag{2.15}
$$

Independent uniform coordinates would give zero for this character. Thus
no such pair is independent. For $r\ge3$, all these laws are supported on
$H_r$, with the constraint (1.3).

### 2.3 The critical and summable cases

The $s=1$ assertion is K4.9, and also follows from the stronger uniform
estimate in Theorem 5.1 below. Formula (1.5) identifies its limit as
$\mathcal H_r$. For distinct positions $j,k$, a character of their pair
has average

$$
\int_{\mathbb T^2}e(p(u+jv)+q(u+kv))\thinspace du\thinspace dv
={\bf1} _ {p+q=0,\ jp+kq=0}.
\tag{2.16}
$$

Since $j\ne k$, both equations imply $p=q=0$. The pair is therefore
uniform on $\mathbb T^2$. For $r\ge3$, the constraint (1.3) prevents
mutual independence of the whole block.

For $s>1$, the normalized measure on positive integer indices with mass
$n^{-s}/\zeta(s)$ has tail mass
$q_N=\sum_{n>N}n^{-s}/\zeta(s)$. Conditioning on $n\le N$ gives the
index weights in (1.1). On that index space the total-variation distance,
under convention $\sup_E|\mu(E)-\nu(E)|$, is exactly $q_N$.
Pushforward under $n\mapsto z_n$ cannot increase this distance, even if
different indices have identical phase vectors. Integral comparison gives
$\sum_{n>N}n^{-s}\le N^{1-s}/(s-1)$, proving (2.3)--(2.4).

The limit has an atom of mass at least $1/\zeta(s)$ at $z_1$, and each
marginal is supported on a countable set. For $r\ge3$, its exact block
points have second difference

$$
x_{n+2}-2x_{n+1}+x_n=\log_b\frac{n+2}{n+1}.
\tag{2.17}
$$

For all sufficiently large finite $n$, this number lies strictly between
zero and one, so $z_n\notin H_r$. Each such index has positive mass in
(2.3). Thus the atomic limit is not concentrated on the progression torus.
It is determined by the complete sequence of exact finite values, not by
replacing those values with their large $n$ progression approximation.

## 3. Increment density and weighted proximity oscillations

This section remains in the fixed regime $s<1$. Set $a=1-s>0$.
The variable $\log_bT_s$ has density $aL\exp(aLy)$ on $y<0$.
Summing over its integer translates gives the wrapped density

$$
w_{b,s}(v)=\frac{aL\thinspace b^{av}}{b^a-1},\qquad0\le v<1.
\tag{3.1}
$$

Values at the endpoints can be chosen arbitrarily. This density is positive,
bounded, and normalized. Its Fourier moment is

$$
\int_0^1 e(Bv)w_{b,s}(v)\thinspace dv
=\frac{a}{a+2\pi iB/L}.
\tag{3.2}
$$

Consequently, for $r\ge2$, (2.1) has positive bounded density, as a measure
on $H_r$, relative to $\mathcal H_r$; its increment coordinate has density
$w_{b,s}(v-\tau\bmod1)$. Its support is all of $H_r$. For $r=1$, the
law is simply uniform circle measure and no increment is observed.

For a fixed tolerance $0\le d<1$, write

$$
E_d(n):\quad\exists m\in\mathbb Z_{\ge0},\quad|b^m-n!|\le d\thinspace n!,
$$

and let $I_d$ be the corresponding closed logarithmic arc, as in the
[K4.7 proof, §5.1](K4-adjacent-correlations.md). Its length is

$$
\ell(d)=\min\negthinspace\left(1,\frac{\log((1+d)/(1-d))}{L}\right).
\tag{3.3}
$$

For fixed $d_0,\ldots,d_{r-1}\in[0,1)$, define

$$
P_{s,b,\mathbf d}^{(r)}(\tau)
=\int_0^1\int_0^1
\prod_{j=0}^{r-1}{\bf1} _ {I_{d_j}}
\bigl(u+j(\tau+\log_b t)\bmod1\bigr)
\thinspace du\thinspace a t^{-s}\thinspace dt.
\tag{3.4}
$$

Then the weighted frequency satisfies

$$
\frac1{W_s(N)}\sum_{n=1}^N n^{-s}
\prod_{j=0}^{r-1}{\bf1} _ {E_{d_j}(n+j)}
=P_{s,b,\mathbf d}^{(r)}(\tau_N)+o(1).
\tag{3.5}
$$

Indeed, every coordinate of each cluster law is uniform, so the boundary of
the product of arcs has measure zero, even when a window is a singleton.
Weak convergence therefore gives the event limit along each convergent
horizon phase. The function (3.4) is continuous in $\tau$: condition on
$t$, bound a change in the product of indicators by the sum of their
symmetric differences in $u$, and integrate the resulting translation bounds.
They tend to zero uniformly in $t$, and $a t^{-s}$ has integral one.
Compactness of the circle then proves the moving-phase statement (3.5).
No quantitative error for these discontinuous indicators is claimed here.

### Adjacent events

Assume $r=2$ and

$$
0<d_0,d_1<\frac{b-1}{b+1}.
\tag{3.6}
$$

Put $\ell_i=\log((1+d_i)/(1-d_i))/L\in(0,1)$ and
$c_i=-\log(1-d_i^2)/(2L)$ for $i=0,1$. The closed arcs have these lengths
and midpoints. The overlap computation in K4.7, or direct integration of
the arc Fourier coefficients, gives

$$
\boxed{
P_{s,b,d_0,d_1}^{(2)}(\tau)=\ell_0\ell_1+
2\operatorname{Re}\sum_{k=1}^{\infty}
\frac{\sin(\pi k\ell_0)\sin(\pi k\ell_1)}{\pi^2k^2}
\frac{a\thinspace e(k(\tau+c_0-c_1))}{a+2\pi i k/L}.
}
\tag{3.7}
$$

The overlap series is absolutely convergent before multiplication by the
increment moment (3.2), so termwise integration is justified. In particular,
the first Fourier coefficient is nonzero. The profile is continuous and
nonconstant; its cluster values form the nondegenerate interval between its
minimum and maximum. Equation (3.5) and attainment of every horizon phase
show that the weighted adjacent-event frequency has **no limit** for every
fixed $s<1$ under (3.6).

The phase mean is $\ell_0\ell_1$. The uniform tail after $K\ge1$ positive
Fourier modes is bounded by

$$
|\text{tail}|\le\frac{aL}{\pi^3}\sum_{k>K}k^{-3}
\le\frac{(1-s)L}{2\pi^3K^2}.
\tag{3.8}
$$

This is only an analytic truncation bound; numerical rounding needs its own
enclosure. The first inequality uses
$|a/(a+2\pi i k/L)|\le aL/(2\pi k)$. In particular, as a statement about
the family of limiting profiles,

$$
\sup_\tau|P_{s,b,d_0,d_1}^{(2)}(\tau)-\ell_0\ell_1|
\le\frac{(1-s)L}{\pi^3}\sum_{k=1}^{\infty}k^{-3}
\longrightarrow0\qquad(s\uparrow1).
\tag{3.9}
$$

Formula (3.9) alone does not interchange $s$ and $N$ in (3.5). The uniform
estimate below supplies that missing justification, including approach from
above one.

If one tolerance is zero, the weighted adjacent frequency tends to zero.
If either tolerance is at least $(b-1)/(b+1)$, its event holds for every
factorial and the pair frequency tends to the other marginal length. These
are the degenerate cases excluded by (3.6). For $s>1$, any fixed event has
the exact limiting weighted sum of its indicators under (2.3), by total
variation; it need not have the product of the arc lengths.

## 4. Uniform estimates near the critical weight

The next estimates are uniform simultaneously for

$$
N\ge2,\qquad \frac34\le s\le\frac54.
\tag{4.1}
$$

Write $\delta=s-1$ and $Y=\log N>0$. Define

$$
J_s(N)=\int_1^N x^{-s}\thinspace dx
=\begin{cases}
(1-N^{-\delta})/\delta,&\delta\ne0,\\
Y,&\delta=0.
\end{cases}
\tag{4.2}
$$

Because $s>0$ in (4.1), $x^{-s}$ is decreasing. Unit-interval comparison gives

$$
0\le W_s(N)-J_s(N)\le1.
\tag{4.3}
$$

In particular $W_s(N)\ge J_s(N)>0$.

### Lemma 4.1: normalization bounds

Uniformly in (4.1),

$$
\frac1{W_s(N)}\le\delta_++\frac1Y,
\qquad\delta_+=\max(\delta,0),
\tag{4.4}
$$

and

$$
\frac{N^{-\delta}+1}{W_s(N)}\le|\delta|+\frac2Y.
\tag{4.5}
$$

**Proof.** If $\delta\le0$, then $J_s(N)\ge Y$, proving (4.4).
If $\delta>0$, set $z=\delta Y$. Since $e^z-1\ge z$,

$$
\frac1{J_s(N)}
=\frac{\delta}{1-e^{-z}}
=\delta+\frac{\delta}{e^z-1}
\le\delta+\frac1Y.
$$

For $\delta\ne0$, a direct calculation valid with either sign gives

$$
\frac{N^{-\delta}+1}{J_s(N)}
=|\delta|\frac{e^{|\delta|Y}+1}{e^{|\delta|Y}-1}
=|\delta|+\frac{2|\delta|}{e^{|\delta|Y}-1}
\le|\delta|+\frac2Y.
$$

At $\delta=0$ the ratio is $2/Y$. Replacing $J_s(N)$ in the denominators
by the larger $W_s(N)$ proves both claims. $\square$

### Lemma 4.2: bounded numerator for $A\ne0$

For every fixed $b,r,h$ with $A\ne0$,

$$
\left|\sum_{n=1}^N n^{-s}a_h(n)\right|
\le C_{b,r,h}
\quad\text{uniformly in (4.1).}
\tag{4.6}
$$

**Proof.** Let $|S_h(x)|\le C\sqrt x$ for $x\ge1$, as in (1.6).
Equation (2.6) and (4.1) give

$$
\left|\sum_{n=1}^N n^{-s}a_h(n)\right|
\le C N^{1/2-s}+\frac54C\int_1^\infty x^{-5/4}\thinspace dx
\le6C.
$$

The lower exponent $5/4$ comes from $s+1/2\ge5/4$, and the integral is
four. No finite initial segment has been discarded. $\square$

### Lemma 4.3: uniform complex-power comparison for $A=0$

For every fixed real $t$, uniformly in (4.1),

$$
\sum_{n=1}^N n^{-s+it}=\int_1^N x^{-s+it}\thinspace dx+O_t(1).
\tag{4.7}
$$

Also, multiplying the error in (1.7) by $n^{-s}$ and summing gives a
uniform $O_{b,r,h}(1)$ error.

**Proof.** Formula (2.9) applies without change. Its right side is at most

$$
1+\left(\frac54+|t|\right)\int_1^\infty x^{-7/4}\thinspace dx
=1+\frac43\left(\frac54+|t|\right),
$$

because $N^{-s}\le1$ and $s+1\ge7/4$. For the residual error, the
sum $\sum n^{-s-1}$ is at most $1+\int_1^\infty x^{-7/4}\thinspace dx=7/3$.
Both bounds are independent of $N$ and the particular $s$ in (4.1).
$\square$

## 5. A universal triangular-weight law (K4.16)

### Theorem 5.1: uniform Fourier bound

Fix $b>1$, $r\ge1$, and $h\in\mathbb Z^r$. There is a constant
$C_{b,r,h}$, independent of $N$ and $s$, such that for every pair in (4.1),

$$
\boxed{
\left|
\int e(h\cdot z)\thinspace d\nu_{N,s}^{(r)}(z)-{\bf1} _ {A=B=0}
\right|
\le C_{b,r,h}\left(|s-1|+\frac1{\log N}\right).
}
\tag{5.1}
$$

**Proof.** If $A\ne0$, divide (4.6) by $W_s(N)$ and use (4.4). This
proves even the bound $O_{b,r,h}(\delta_++1/\log N)$ in that case.

If $A=B=0$, (1.7) reads $a_h(n)=1+O_{b,r,h}(1/n)$. Lemma 4.3 gives

$$
\sum_{n\le N}n^{-s}a_h(n)=W_s(N)+O_{b,r,h}(1).
$$

After normalization and (4.4), the difference from the target moment one
is again $O_{b,r,h}(\delta_++1/\log N)$.

It remains to consider $A=0$, $B\ne0$. Then $t=t_B\ne0$. Lemma 4.3
and exact integration give

$$
\sum_{n\le N}n^{-s}a_h(n)
=\frac{N^{-\delta+it}-1}{-\delta+it}+O_{b,r,h}(1).
\tag{5.2}
$$

Since $|{-\delta+it}|\ge|t|$, the modulus of the explicit term divided
by $W_s(N)$ is at most

$$
\frac1{|t|}\frac{N^{-\delta}+1}{W_s(N)}
\le\frac1{|t|}\left(|\delta|+\frac2{\log N}\right).
$$

The normalized error in (5.2) is bounded by (4.4). The target moment is
zero, proving (5.1) in the final case. The zero vector $h=0$ has moment
exactly one and is included. $\square$

### Corollary 5.2: arbitrary approach to one, from either side

Let $(s_N) _ {N\ge1}$ be **any real sequence** with $s_N\to1$. It need not
be monotone, approach from one side, have a prescribed rate, or satisfy any
condition involving $(s_N-1)\log N$. Then, for fixed $b>1$ and $r\ge1$,

$$
\nu_{N,s_N}^{(r)}\Longrightarrow\mathcal H_r.
\tag{5.3}
$$

Each fixed Fourier moment has error

$$
O_{b,r,h}\negthinspace\left(|s_N-1|+\frac1{\log N}\right)
$$

from (1.5). The implied constant is the same uniform constant from
Theorem 5.1; only the horizon after which (4.1) applies can depend on the
chosen sequence.

**Proof.** Eventually $s_N\in[3/4,5/4]$. The right side of (5.1) tends
to zero, so every Fourier moment tends to (1.5). Trigonometric-polynomial
approximation on the compact torus proves (5.3). Arbitrary early values,
including negative ones, do not affect a limit over horizons. $\square$

Moreover every fixed initial set of indices has vanishing weight. For
fixed $M$ and all sufficiently large $N$,

$$
\frac{\sum_{n=1}^M n^{-s_N}}{W_{s_N}(N)}
\le M\left((s_N-1) _ ++\frac1{\log N}\right)\longrightarrow0,
\tag{5.4}
$$

where the numerator is at most $M$ once $s_N>0$. This explains why the
atomic fixed $s>1$ regime does not obstruct the triangular limit, even when
each sufficiently large $s_N$ exceeds one. The order of quantifiers matters:
holding $s>1$ fixed and sending $N$ to infinity gives (2.3); letting its
value approach one with $N$ gives (5.3).

### Fixed proximity events under triangular weights

For fixed $d_0,\ldots,d_{r-1}\in[0,1)$, the null-boundary argument used
for (3.5) applies to $\mathcal H_r$, because every coordinate is uniform.
Consequently

$$
\frac1{W_{s_N}(N)}\sum_{n=1}^N n^{-s_N}
\prod_{j=0}^{r-1}{\bf1} _ {E_{d_j}(n+j)}
\longrightarrow
\int_{\mathbb T^2}\prod_{j=0}^{r-1}
{\bf1} _ {I_{d_j}}(u+jv)\thinspace du\thinspace dv.
\tag{5.5}
$$

For two distinct positions the limit is the product of their marginal arc
lengths; for $r\ge3$ it is not generally the product of all marginal
lengths. No error rate for these discontinuous event probabilities is
claimed merely from the fixed-character estimate (5.1).

## 6. Interpretation and limits

| Sampling rule | Block behavior |
|---|---|
| Fixed $s<1$, including negative $s$ | A full circle of horizon-dependent cluster laws; uniform coordinates but dependent pairs |
| Fixed $s=1$ | Global Haar law on the progression torus; pairwise independence |
| Fixed $s>1$ | Global atomic law determined by exact finite-index values |
| Any real $s_N\to1$ | The same global progression-Haar law, regardless of the side or speed of approach |

The transition theorem is stronger than pointwise convergence of the
fixed $s$ cluster laws as $s\uparrow1$: it controls a changing exponent at
each horizon and also includes exponents above one. The Fourier estimate
is not uniform in a growing block length, growing frequency, or varying
base. Its constants may depend on $b,r,h$.

These are deterministic weighted empirical laws. They do not make a fixed
factorial random, establish an additional Brocard exclusion, or control the
relative tolerance $1/n!$. The weights apply to starting indices and the
base remains fixed. No finite computation is used to prove an unrestricted
statement here. K4.15 and K4.16 are recorded as `derived`.
