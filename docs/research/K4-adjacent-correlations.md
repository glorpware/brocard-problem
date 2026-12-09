# K4: adjacent factorial phases and their sampling laws

Status: **derived, following the independent [proof review](K4-correlations-review.md)**. The arguments
below are unconditional. They do not use the repository's standing abc
hypothesis. No Lean verification of these complete arguments is claimed.

The registry statements are K4.6 (fixed blocks and their subsequential
laws), K4.7 (oscillating proximity-event frequencies), and K4.9 (logarithmic
sampling). The labels identify the proposed mathematical statements; their
evidence status must be managed separately in the claims database.

## 1. Scope and conclusions

Fix a real base \(b>1\), and write
\[
 L=\log b,\qquad e(t)=\exp(2\pi i t),\qquad
 x_n=\log_b(n!),\qquad \mathbb T=\mathbb R/\mathbb Z.
\]
Here and throughout, \(\log\) is the natural logarithm. Integer bases \(b\ge2\)
give the usual interpretation in terms of powers and leading digits.

For every fixed integer \(r\ge1\), consider the empirical measure
\[
 \nu_N^{(r)}
   =\frac1N\sum_{n=1}^N
       \delta_{(x_n,x_{n+1},\ldots,x_{n+r-1})\bmod1}
       \quad\text{on }\mathbb T^r.
 \tag{1}
\]
The last block is allowed to end at \(N+r-1\); \(N\) counts starting indices.

The results proved below are:

1. If \(N_j\to\infty\) and \(\log_b N_j\bmod1\to\tau\) **on the circle**,
   then \(\nu_{N_j}^{(r)}\) converges weakly to the law
   \[
      \bigl(U+j(\tau+\log_b T)\bmod1\bigr)_{j=0}^{r-1},
      \qquad U,T\text{ independent uniform variables on }[0,1).
      \tag{2}
   \]
   The value at \(T=0\) can be assigned arbitrarily; this event has probability
   zero.
2. For \(r\ge2\), the measures (1) have no single weak limit. Their cluster
   measures are exactly the circle-indexed family (2). Every coordinate is
   uniform, but adjacent coordinates are not independent.
3. For any two tolerances
   \[
       0<d_0,d_1<\frac{b-1}{b+1},
       \tag{3}
   \]
   the natural proportion of starting indices where both \(n!\) and
   \((n+1)!\) lie within their respective relative tolerances of a power of
   \(b\) has no limit. Its subsequential limits are given by an explicit
   continuous, nonconstant function of \(\tau\).
4. If starting indices instead receive weights \(1/n\), normalized by the
   harmonic sum, the whole sequence of empirical measures converges to the law
   \[
       (U+jV\bmod1)_{j=0}^{r-1},
       \qquad U,V\text{ independent uniform variables on }\mathbb T.
       \tag{4}
   \]
   In (4), any two distinct coordinates are independent. For \(r\ge3\), the
   entire block is not mutually independent.

These are statements about fixed-base logarithmic phases and fixed relative
windows. They do not address a window of width \(1/n!\), or squares whose base
varies with \(n\), and do not imply a Brocard exclusion.

## 2. Analytic inputs and provenance

Only a classical second derivative estimate, elementary integration, and
standard approximation of continuous functions on a torus are needed.

The exponential-sum input is Graham and Kolesnik, Theorem 2.2, printed p. 8:
if \(f\) has two continuous derivatives on an interval and
\(\lambda\le |f''|\le a\lambda\), where \(\lambda>0\) and \(a\ge1\), then
\[
  \left|\sum_{m<n\le M}e(f(n))\right|
     \ll a(M-m)\sqrt{\lambda}+\lambda^{-1/2}.
 \tag{5}
\]
The constant is absolute. The hypotheses and proof were inspected in the
[publisher's excerpt][GK]. We apply it only with a fixed comparison factor.

For \(x>0\), the exact trigamma series [NIST DLMF 5.15.1][DLMF] gives
\[
 \frac{d^2}{dx^2}\log\Gamma(x+1)
       =\sum_{k=1}^{\infty}\frac1{(x+k)^2}.
 \tag{6}
\]
Comparing a decreasing positive summand with its integral gives
\[
    \frac1{x+1}
       \le\frac{d^2}{dx^2}\log\Gamma(x+1)
       \le\frac1x.
 \tag{7}
\]
The lower comparison integrates from \(1\) to infinity, and the upper one
from \(0\) to infinity. Thus no differentiated asymptotic remainder is used.

The qualitative failure of independent consecutive factorial phases is already
consistent with published work: Cai, Hildebrand and Li, Corollary 2.10(ii) and
Example 2.11(2), printed p. 10, give maximal local Benford order \(1\) for
factorials in every integer base \(b\ge2\). Their Definition 2.1 uses full
logarithmic phases, rather than only single first digits. Their Lemma 3.2 gives
the torus Fourier criterion used below. These statements were checked in the
[primary paper][CHL]. The present note makes no claim of novelty or priority;
it supplies explicit laws and proofs for this repository's sampling questions.

The increment law in (2) is also known in one dimension. Chuang Xu,
*The distributional asymptotics mod 1 of \((\log_b n)\)*, Uniform Distribution
Theory 14 (2019), 105--122 (repository L103), studies the empirical measures
of \(\log_b n\bmod1\), their rotated negative-exponential cluster laws, and
quantitative convergence for integer bases. The abstract, preliminaries, and
Theorem 3.1 were inspected in the [published paper][Xu]. Thus the marginal
\(\tau+\log_bT\bmod1\) is not presented as a discovery. The present proof
combines that elementary logarithm law with cancellation in the factorial
phase to describe whole factorial blocks and their proximity events.

The rotation convention here is fixed independently by the identity
\(\log_b n=\log_b N+\log_b(n/N)\). We express the law directly by random
variables, so no conversion between a source's rotation and distribution
function notation is needed. Xu's quantitative rate is not an input.
Equations (14)--(18) determine our positive rotation and all constants used
here.

The corresponding repository leads are L98 (Graham--Kolesnik) and L104
(Cai--Hildebrand--Li). The paper-digests branch contains their detailed source
digests. The proof here uses the continuous estimate (5), not the separate
discrete-derivative lemma stated in L104.

## 3. Fourier averages for an arbitrary fixed block

Fix \(r\ge1\) and an integer vector
\(\mathbf h=(h_0,\ldots,h_{r-1})\). Define
\[
 A=\sum_{j=0}^{r-1}h_j,\qquad
 B=\sum_{j=0}^{r-1}j h_j,\qquad
 t_B=\frac{2\pi B}{L},
 \tag{8}
\]
and
\[
 F_{\mathbf h}(N)
   =\frac1N\sum_{n=1}^N
       e\!\left(\sum_{j=0}^{r-1}h_jx_{n+j}\right).
 \tag{9}
\]
Every implied constant below may depend on \(b,r,\mathbf h\). There is no
claim of uniformity when the block length or Fourier frequencies grow with
\(N\).

### Lemma 3.1: complete Fourier asymptotic

For \(N\ge2\),
\[
 F_{\mathbf h}(N)=
 \begin{cases}
 O_{b,r,\mathbf h}(N^{-1/2}),& A\ne0,\\[3pt]
 \displaystyle
 \frac{e(B\log_b N)}{1+i t_B}
       +O_{b,r,\mathbf h}\!\left(\frac{\log(N+1)}N\right),
       & A=0.
 \end{cases}
 \tag{10}
\]
The second line includes \(B=0\), in which case its main term is \(1\).

#### Proof when \(A\ne0\)

For real \(x>0\), interpolate the exact factorial phase by
\[
 f_{\mathbf h}(x)
  =\frac1L\left[
       A\log\Gamma(x+1)
       +\sum_{j=0}^{r-1}h_j\sum_{\ell=1}^{j}\log(x+\ell)
     \right].
 \tag{11}
\]
Empty inner sums are zero. The Gamma recurrence shows that
\(f_{\mathbf h}(n)=\sum_jh_jx_{n+j}\) at every positive integer \(n\).

Put \(C_{\mathbf h}=\sum_jj|h_j|\). By (7),
\[
 f_{\mathbf h}''(x)
   =\frac1L\left[
        A\frac{d^2}{dx^2}\log\Gamma(x+1)
        -\sum_jh_j\sum_{\ell=1}^j(x+\ell)^{-2}
      \right],
 \tag{12}
\]
where the absolute value of the second sum is at most
\(C_{\mathbf h}/x^2\). If
\[
 x\ge x_0=\max\left(1,\frac{4C_{\mathbf h}}{|A|}\right),
\]
then the reverse triangle inequality, \(x+1\le2x\), and the ordinary triangle
inequality give respectively
\[
 \frac{|A|}{4Lx}
       \le |f_{\mathbf h}''(x)|
       \le\frac{5|A|}{4Lx}.
 \tag{13}
\]
In particular, on \([M,2M]\) beyond \(x_0\), (5) applies with
\(\lambda=|A|/(8LM)\) and comparison factor \(10\). It bounds every sum
over an integer subinterval of that dyadic block by
\(O_{b,r,\mathbf h}(\sqrt M)\).

Partition the range after a fixed integer exceeding \(x_0\) into successive
dyadic blocks, with a possibly shortened last block. The sum of their square
roots is \(O(\sqrt N)\), because it is a geometric sum. The omitted initial
segment has fixed length depending only on the parameters. Consequently the
unnormalized sum in (9) is \(O_{b,r,\mathbf h}(\sqrt N)\). Division by \(N\)
proves the first line of (10).

#### Proof when \(A=0\)

The exact factorial ratios give
\[
 \sum_jh_jx_{n+j}
     =B\log_b n+R_{\mathbf h}(n),
 \qquad
 R_{\mathbf h}(n)
    =\frac1L\sum_jh_j\sum_{\ell=1}^j
                       \log\left(1+\frac{\ell}{n}\right).
 \tag{14}
\]
Since \(0\le\log(1+z)\le z\) for \(z\ge0\),
\[
 |R_{\mathbf h}(n)|
       \le\frac{D_{\mathbf h}}{Ln},
 \qquad
 D_{\mathbf h}=\sum_j|h_j|\frac{j(j+1)}2.
 \tag{15}
\]
Using \(|e(s)-e(t)|\le2\pi|s-t|\), the difference between the
unnormalized sum in (9) and \(\sum_{n\le N}n^{i t_B}\) is
\(O_{b,r,\mathbf h}(\log(N+1))\).

For every fixed real \(t\), comparison with the integral on \([1,N+1]\)
gives
\[
 \sum_{n=1}^N n^{it}
    =\frac{N^{1+it}}{1+it}
            +O_t(1+\log(N+1)).
 \tag{16}
\]
For completeness, on each interval \([n,n+1]\) the sum--integral difference
is bounded by the integral of \(|(x^{it})'|=|t|/x\). Their total is at most
\(|t|\log(N+1)\). Evaluating the integral, replacing \(N+1\) by \(N\) in
its upper endpoint, and treating the lower endpoint add at most \(2\) in
absolute value. This proves (16), including \(t=0\). Equations (14)--(16),
followed by division by \(N\), prove the second line of (10). \(\square\)

## 4. K4.6: all subsequential laws of a fixed block

For \(\tau\in\mathbb T\), define \(\mu_\tau^{(r)}\) by (2). Its definition
does not depend on the representative of \(\tau\).

### Theorem 4.1: block limit and cluster measures

Let \(b>1\) and \(r\ge1\) be fixed.

If \(N_k\to\infty\) and \(\log_b N_k\bmod1\to\tau\) in \(\mathbb T\), then
\[
                   \nu_{N_k}^{(r)}\ \Longrightarrow\ \mu_\tau^{(r)}.
 \tag{17}
\]
For \(r=1\), every \(\mu_\tau^{(1)}\) is uniform measure. For \(r\ge2\),
the measures \(\mu_\tau^{(r)}\) are pairwise distinct, and the cluster set of
\(\nu_N^{(r)}\) is exactly
\(\{\mu_\tau^{(r)}:\tau\in\mathbb T\}\). In particular there is no weak
limit as \(N\to\infty\).

#### Proof

The Fourier moment of (2) at \(\mathbf h\) is
\[
 \begin{aligned}
 \int_{\mathbb T^r}e(\mathbf h\cdot\mathbf z)\,d\mu_\tau^{(r)}(\mathbf z)
   &=\mathbb E[e(AU+B\tau+B\log_b T)]\\
   &=
   \begin{cases}
      0,&A\ne0,\\[2pt]
      \displaystyle\frac{e(B\tau)}{1+i t_B},&A=0.
   \end{cases}
 \end{aligned}
 \tag{18}
\]
Here \(\mathbb E[e(AU)]=0\) for a nonzero integer \(A\), and
\(\int_0^1t^{i t_B}\,dt=(1+i t_B)^{-1}\). The integral at zero is an
improper integral with an absolutely integrable integrand.

Equations (10) and (18) show convergence of every Fourier moment along the
stated subsequence. Trigonometric polynomials uniformly approximate continuous
functions on the compact torus, and all measures have total mass one.
Therefore Fourier-moment convergence implies weak convergence, proving (17).

For any \(\tau\in\mathbb T\), choose a representative \(s\in[0,1)\) and
\(N_k=\lceil b^{k+s}\rceil\). Then
\(\log_b N_k-(k+s)\to0\), so these integers realize (17), including \(s=0\).
Circle convergence removes the coordinate ambiguity between \(0\) and \(1\).

Conversely, from any sequence of horizons tending to infinity one can extract
a subsequence for which \(\log_b N\bmod1\) converges, by compactness of the
circle. Thus every weak cluster measure has the stated form. When \(r\ge2\),
the character with \(\mathbf h=(-1,1,0,\ldots,0)\) has \(A=0,B=1\) and
moment
\[
                  \frac{e(\tau)}{1+2\pi i/L}.
 \tag{19}
\]
This moment distinguishes all values of \(\tau\) on the circle. Hence there
are multiple cluster measures and no single weak limit. For \(r=1\), every
nonzero character has \(A\ne0\), giving uniform measure. \(\square\)

### Density, support, and the two-dimensional constraint

The circle-valued variable \(V_\tau=\tau+\log_bT\bmod1\) has density
\[
  w_{b,\tau}(v)=w_b(v-\tau\bmod1),\qquad
  w_b(s)=\frac{L\,b^s}{b-1},\quad 0\le s<1.
 \tag{20}
\]
To see this, \(\log_bT\) has density \(Lb^y\) on \(y<0\). Summing this
density over its integer translates gives (20), by a geometric series.
Values at the jump point can be assigned arbitrarily. The density integrates
to one, is bounded above and below by positive constants, and is nonconstant.

Conditional on any value of \(V_\tau\), each \(U+jV_\tau\) is uniform.
Consequently every marginal of \(\mu_\tau^{(r)}\) is uniform.
For \(r=2\), its joint density relative to uniform measure on \(\mathbb T^2\)
is
\[
          (z_0,z_1)\longmapsto
                   w_b(z_1-z_0-\tau\bmod1).
 \tag{21}
\]
This is not the constant density of two independent uniform variables.

For \(r\ge2\), the support is exactly the image of
\[
 \Phi_r:\mathbb T^2\longrightarrow\mathbb T^r,\qquad
        (u,v)\longmapsto(u,u+v,\ldots,u+(r-1)v).
 \tag{22}
\]
The first two coordinates recover \(u\) and \(v\), so this is a
two-dimensional torus. For \(r\ge3\) it is a proper subtorus, described by
\[
          z_{j+2}-2z_{j+1}+z_j=0\quad\text{in }\mathbb T,
          \qquad 0\le j<r-2.
 \tag{23}
\]
The support assertion follows from the positive density in (20) and uniform
\(U\). Thus the limiting measure is singular relative to uniform measure on
\(\mathbb T^r\) when \(r\ge3\).

The constraint can also be seen before taking any limit:
\[
 x_{n+j+2}-2x_{n+j+1}+x_{n+j}
      =\log_b\left(\frac{n+j+2}{n+j+1}\right)\longrightarrow0.
 \tag{24}
\]
It is a limiting constraint; the finite blocks do not satisfy (23) exactly.

### A moving-law formulation

Put \(\tau_N=\log_b N\bmod1\). Equations (10) and (18), first for
trigonometric polynomials and then by uniform approximation, also prove
\[
 \int f\,d\nu_N^{(r)}-\int f\,d\mu_{\tau_N}^{(r)}
                         \longrightarrow0
 \quad\text{for every }f\in C(\mathbb T^r).
 \tag{25}
\]
This is a qualitative weak approximation by an explicitly varying law, not a
uniform numerical error bound for arbitrary discontinuous tests.

## 5. K4.7: proximity-event frequencies oscillate

For \(0\le d<1\), define
\[
 E_d(n)=
 \left\{\text{there is }q\in\mathbb Z_{\ge0}
                    \text{ with }|b^q-n!|\le d\,n!\right\}.
 \tag{26}
\]
For a real base \(b>1\) these are still well-defined powers; integer bases
give the usual integer-power interpretation.

### 5.1 Exact reduction to a circle arc

Let
\[
 I_d=[-\log_b(1+d),-\log_b(1-d)]\bmod1.
 \tag{27}
\]
If the length of the displayed real interval is at least one, its image is
the whole circle. If \(d=0\), it is a singleton. Then
\[
                 E_d(n)\quad\Longleftrightarrow\quad x_n\bmod1\in I_d.
 \tag{28}
\]
Indeed, for \(y=n!\ge1\),
\[
  |b^q-y|\le dy
    \ \Longleftrightarrow\
  \log_b(1-d)\le q-\log_b y\le\log_b(1+d).
 \tag{29}
\]
Membership in (27) initially allows any integer \(q\). If such a \(q\) is
negative, \(b^q<1\le y\), and replacing it by \(q=0\) can only decrease the
distance to \(y\). Thus nonnegative exponents give exactly the same event.

Write
\[
 \ell(d)=\min\left(1,
        \frac{\log((1+d)/(1-d))}{L}\right).
 \tag{30}
\]
This is the arc's measure. It is strictly between zero and one exactly when
\(0<d<(b-1)/(b+1)\).

### 5.2 General fixed-block proximity law

For fixed \(d_0,\ldots,d_{r-1}\in[0,1)\), let
\[
 P_{b,\mathbf d}^{(r)}(\tau)
  =\int_0^1\int_0^1
        \prod_{j=0}^{r-1}
            {\bf1}_{I_{d_j}}\bigl(u+j(\tau+\log_b t)\bmod1\bigr)
       \,du\,dt.
 \tag{31}
\]
Along every subsequence in Theorem 4.1,
\[
  \frac1{N_k}\#\{1\le n\le N_k:E_{d_j}(n+j)\text{ for every }j<r\}
         \longrightarrow P_{b,\mathbf d}^{(r)}(\tau).
 \tag{32}
\]
The boundary of the product of arcs is contained in finitely many sets where
a coordinate equals a specified endpoint. Each such set has
\(\mu_\tau^{(r)}\)-measure zero, because that coordinate is uniform.
Thus weak convergence implies (32), including singleton or full-circle arcs.
This argument is valid even though the block measure is singular for \(r\ge3\).

The function in (31) is continuous in \(\tau\). For instance, for any fixed
\(t\ne0\), translation of \(u\) in an arc indicator changes its integral by
at most the measure of the arc's symmetric difference; summing over the
finitely many coordinates bounds the change in the product. This bound tends
to zero as the circle distance between the two phases tends to zero, uniformly
in \(t\). Equivalently, one can use the null-boundary argument with the
continuous family of measures.

Compactness and (32) therefore also give the moving version
\[
  \frac1N\#\{1\le n\le N:E_{d_j}(n+j)\text{ for every }j<r\}
             =P_{b,\mathbf d}^{(r)}(\tau_N)+o(1).
 \tag{33}
\]
Here all parameters are fixed. No quantitative error for these indicators is
asserted.

### 5.3 Adjacent pairs: convolution and explicit Fourier series

Take \(r=2\), write \(I=I_{d_0}\), \(J=I_{d_1}\), and define their circle
overlap
\[
 C_{I,J}(v)=\int_0^1{\bf1}_I(u){\bf1}_J(u+v\bmod1)\,du.
 \tag{34}
\]
Then
\[
 P_{b,d_0,d_1}(\tau)
    =\int_0^1 C_{I,J}(\tau+\log_b t\bmod1)\,dt
    =\int_0^1 C_{I,J}(v)w_b(v-\tau\bmod1)\,dv.
 \tag{35}
\]
This is an exact one-dimensional integral of a continuous, piecewise linear
function against the elementary density (20).

Suppose both tolerances satisfy (3). Put
\[
 \ell_i=\frac{\log((1+d_i)/(1-d_i))}{L},\qquad
 c_i=-\frac{\log(1-d_i^2)}{2L},\qquad i=0,1.
 \tag{36}
\]
The arc \(I_{d_i}\) has length \(\ell_i\in(0,1)\) and midpoint \(c_i\)
modulo one. Its Fourier coefficient at a nonzero integer \(k\) is
\[
 a_{i,k}
     =\int_{\mathbb T}{\bf1}_{I_{d_i}}(u)e(-ku)\,du
     =e(-kc_i)\frac{\sin(\pi k\ell_i)}{\pi k}.
 \tag{37}
\]
Fubini's theorem shows that the Fourier coefficient of (34) is
\(a_{0,-k}a_{1,k}\). These coefficients are \(O(k^{-2})\); hence their
series converges absolutely and represents the continuous overlap function.
Integrating it term by term in (35), or using (18), gives
\[
 \boxed{
 P_{b,d_0,d_1}(\tau)
    =\ell_0\ell_1+
       2\,\operatorname{Re}\sum_{k=1}^{\infty}
       \frac{\sin(\pi k\ell_0)\sin(\pi k\ell_1)}
            {\pi^2k^2}
       \frac{e(k(\tau+c_0-c_1))}{1+2\pi i k/L}.
 }
 \tag{38}
\]
The series is absolutely and uniformly convergent. Truncating after \(K\ge1\)
terms has the rigorous uniform error
\[
 \left|\text{tail after }K\right|
   \le \frac{L}{\pi^3}\sum_{k>K}k^{-3}
   \le \frac{L}{2\pi^3K^2}.
 \tag{39}
\]
The first inequality uses \(|\sin|\le1\) and
\(|1+2\pi i k/L|^{-1}\le L/(2\pi k)\); the second uses an integral.
Formula (39) controls Fourier truncation only. Any numerical use must
separately enclose the logarithms, trigonometric evaluations, and rounding.

For a common tolerance \(d_0=d_1=d\), the midpoints cancel:
\[
 P_{b,d,d}(\tau)
      =\ell^2+
       2\,\operatorname{Re}\sum_{k=1}^{\infty}
         \left(\frac{\sin(\pi k\ell)}{\pi k}\right)^2
         \frac{e(k\tau)}{1+2\pi i k/L}.
 \tag{40}
\]
An alternative finite piecewise integral follows from
\[
 C_{I,I}(v)
       =\max(0,\ell-v)+\max(0,\ell+v-1),
       \qquad 0\le v<1.
 \tag{41}
\]
This formula is valid for every \(0\le\ell\le1\), including
\(\ell>1/2\), where both summands can be positive. Splitting (35) at the
breakpoints of (41) and at \(\tau\) yields only integrals of a linear
function times \(b^v\), so the probability is also elementary on each phase
interval.

### Theorem 5.1: precise failure of a natural pair density

If (3) holds, \(P_{b,d_0,d_1}\) is nonconstant and the frequency on the
left of (33), for \(r=2\), has no limit. Its cluster set is exactly
\[
       \left[\min_{\tau\in\mathbb T}P_{b,d_0,d_1}(\tau),
             \max_{\tau\in\mathbb T}P_{b,d_0,d_1}(\tau)\right],
 \tag{42}
\]
an interval of positive length. Its mean over the horizon phase is
\[
             \int_0^1P_{b,d_0,d_1}(\tau)\,d\tau=\ell_0\ell_1.
 \tag{43}
\]

#### Proof

The coefficient of \(e(\tau)\) in (38) is
\[
   \frac{\sin(\pi\ell_0)\sin(\pi\ell_1)}{\pi^2}
       \frac{e(c_0-c_1)}{1+2\pi i/L},
 \tag{44}
\]
which is nonzero because \(0<\ell_i<1\). Thus the continuous function
is nonconstant. Every phase \(\tau\) is attained as a subsequential horizon
phase by Theorem 4.1. Equations (32)--(33) show that the cluster set of the
frequencies is exactly the image of \(P\). The image of a compact connected
circle under a continuous real function is the closed interval (42).
Nonconstancy makes its endpoints distinct. Integrating the uniformly
convergent series (38) annihilates all nonzero Fourier terms and gives (43).
\(\square\)

If one tolerance is zero, the corresponding singleton event has limiting
frequency zero, so the pair frequency tends to zero. If either tolerance is at
least \((b-1)/(b+1)\), its event holds for every \(n\), and the pair frequency
converges to the other arc's measure. These are precisely the degenerate
cases excluded by (3).

Equation (43) is a mean over horizon phases. It is not a natural-density
limit, and it does not justify replacing the pair count at a particular large
horizon by the product of its marginal densities.

## 6. K4.9: logarithmic sampling restores pairwise independence

Put
\[
 H_N=\sum_{n=1}^N\frac1n,\qquad
 \lambda_N^{(r)}
   =\frac1{H_N}\sum_{n=1}^N\frac1n
       \delta_{(x_n,\ldots,x_{n+r-1})\bmod1}.
 \tag{45}
\]
This is a different empirical probability measure from (1).

### Theorem 6.1: logarithmic block law

For every fixed \(b>1\) and \(r\ge1\), the measures (45) converge weakly
to the image of uniform measure on \(\mathbb T^2\) under \(\Phi_r\):
\[
                  \lambda_N^{(r)}
                     \Longrightarrow\operatorname{Law}
                           (U+jV\bmod1)_{j=0}^{r-1}.
 \tag{46}
\]
At each fixed Fourier vector \(\mathbf h\), the error in the corresponding
Fourier moment is \(O_{b,r,\mathbf h}(1/H_N)\).

#### Proof

Write \(a_n=e(\sum_jh_jx_{n+j})\), with \(A,B\) as in (8).

If \(A\ne0\), Lemma 3.1 gives
\(S(M)=\sum_{n\le M}a_n=O_{b,r,\mathbf h}(\sqrt M)\).
Summation by parts gives exactly
\[
 \sum_{n=1}^N\frac{a_n}{n}
     =\frac{S(N)}N+
        \sum_{m=1}^{N-1}S(m)
                    \left(\frac1m-\frac1{m+1}\right).
 \tag{47}
\]
The first term is bounded, and the series of absolute bounds for the second
is dominated by a constant times \(\sum m^{-3/2}\). Thus the weighted
sum is \(O_{b,r,\mathbf h}(1)\), and its normalization by \(H_N\) tends
to zero with the asserted error.

If \(A=0\), (14)--(15) give
\[
        a_n=n^{i t_B}+O_{b,r,\mathbf h}(1/n).
 \tag{48}
\]
After multiplication by \(1/n\), the total contribution of this error is
bounded by the convergent sum \(\sum n^{-2}\).

When also \(B=0\), (48) shows that the weighted sum is
\(H_N+O_{b,r,\mathbf h}(1)\), so its normalized limit is \(1\).
When \(B\ne0\), compare \(\sum_{n\le N}n^{it_B-1}\) with its integral.
The integral on \([1,N+1]\) is bounded by \(2/|t_B|\). The sum--integral
error is bounded by
\[
   \int_1^{N+1}|(x^{it_B-1})'|\,dx
        \le |it_B-1|\int_1^\infty x^{-2}\,dx
        =|it_B-1|.
 \tag{49}
\]
Consequently the weighted sum is \(O_{b,r,\mathbf h}(1)\) in this case
as well, and its normalized limit is zero.

The limiting moment is therefore \(1\) if \(A=B=0\), and \(0\)
otherwise. These are exactly the moments
\(\int_{\mathbb T^2}e(Au+Bv)\,du\,dv\) of the measure on the right of
(46). Uniform approximation by trigonometric polynomials proves (46), as
in Theorem 4.1. \(\square\)

For any distinct integers \(j,k\), the map
\((u,v)\mapsto(u+jv,u+kv)\) preserves uniform probability measure onto
\(\mathbb T^2\). One way to check this without invoking a change-of-variables
formula for a covering map is to compute a character:
\[
 \mathbb E[e(h(U+jV)+q(U+kV))]
    ={\bf1}_{h+q=0,\ jh+kq=0}.
 \tag{50}
\]
Since \(j\ne k\), both equations force \(h=q=0\). Hence any two distinct
coordinates in (46) are independent uniforms, including adjacent ones.

For \(r\ge3\), (23) still holds with probability one in the limiting
measure, so all coordinates cannot be mutually independent. The phrase
“pairwise independent” must not be strengthened to joint independence.

In particular, for any \(d_0,d_1\in[0,1)\),
\[
 \frac1{H_N}\sum_{n=1}^N\frac{{\bf1}_{E_{d_0}(n)}
                                  {\bf1}_{E_{d_1}(n+1)}}n
         \longrightarrow\ell(d_0)\ell(d_1).
 \tag{51}
\]
The null-boundary argument from Section 5 applies unchanged. More generally
the logarithmic frequency of a fixed \(r\)-block event is
\[
 \int_{\mathbb T^2}\prod_{j=0}^{r-1}
             {\bf1}_{I_{d_j}}(u+jv)\,du\,dv,
 \tag{52}
\]
which is not generally a product for \(r\ge3\).

## 7. Interpretation, limits, and verification scope

The fixed-base marginal distribution, independence between two suitably
unrelated bases at one index, independence between consecutive indices, and
the distribution under a different sampling weight are separate assertions.
The present calculation distinguishes them explicitly:

| Sampling and coordinates | Limiting behavior |
|---|---|
| Uniform starting index, one factorial phase | Uniform circle measure |
| Uniform starting index, fixed block of length at least two | No single limit; the family (2) describes all cluster laws |
| Uniform starting index along a fixed horizon phase | Nonuniform increment density (20), with uniform individual coordinates |
| Logarithmic starting-index weights, two positions | Two independent uniform phases |
| Logarithmic weights, three or more consecutive positions | Pairwise independent phases with the progression constraint (23) |

Every block length, base, tolerance, and Fourier frequency is fixed before
taking \(N\to\infty\). The estimates do not establish a block law when
\(r\) grows with \(N\). The Fourier bounds do not by themselves give the
same rate for discontinuous event counts; (33) and (51) are stated only with
the convergence justified above.

Nothing here makes a deterministic value of \(n!+1\) random. In particular,
fixed relative windows and fixed-base powers do not resolve the unit-shift
square problem. The explicit dependence is useful for preventing unsupported
independence assumptions in models of factorials.

This note contains written proofs and primary-source checks. Its mathematical
claims passed the independent hostile-referee review linked above and have
derived status. No computation is used as evidence for the
unrestricted conclusions, and no complete Lean theorem for (17), (38), or
(46) has been checked here.

[GK]: https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf
[DLMF]: https://dlmf.nist.gov/5.15.E1
[CHL]: https://arxiv.org/pdf/1808.01496
[Xu]: https://www.sav.sk/journals/uploads/0315143107%20Xu.pdf
