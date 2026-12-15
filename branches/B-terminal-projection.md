# Counting by a fixed proportion of the primes

Use the Brown signs, test function $f$ and $\rho_f$ of
[B8.148](B-moving-band-kernel.md). Write $L=\log N$,
$\Delta=L^{-1/2}$, $N_1=\lfloor N(1+\Delta)\rfloor$.
A band with exponent $k$ has one logarithmic layer for
each integer $1\le j\le k$. At index $i\in[N,N_1]$
use the real row $z_i$ with coordinates

$$
z_i(p,j)=N^{-1/2}\sigma_i(p)\sqrt{\log p}\thinspace
              \mathbf 1_{j\le v_p(T_i)}
 \quad(p\le N_1,\ 1\le j\le v_p(T_{N_1})),\qquad T_i=i!/4.
$$

Absent layers are zero, including all layers with $p>i$.
We retain the exact factorial weights here. The bounded
error in the prime-weight substitution in B8.148 would be
too large for a fixed lower bound on the squared projection.

### B8.153 A fixed squared projection with exact layers

**Plain statement:** Suppose that in every sufficiently large
window $[N,N_1]$ a single unit vector $v_N$ satisfies
$|\langle z_i,v_N\rangle|^2\ge A-o(1)$ for all the
selected Brown indices, with $A>0$ fixed and uniform
error. Their count $K(X)$ through $X$ satisfies

$$
\limsup_{X\to\infty}\frac{K(X)}{(\log X)^3}
 \le \frac1{3\rho_f A^2}.                                  \tag{1}
$$

**Proof idea:** Use the exact signed-root inequality for
each pair in place of the prime-weight approximation. It
leaves an exponentially small error in the logarithmic
scale. The same signed autocorrelation now applies at a
scale comparable to $\log N$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.earlier_layer_bound`](../lean/drafts/EarlierLayerBound.lean) — Exact absolute correlation using C6.1 at the earlier index, with log(2i) as gap coefficient.

**Proof.** As in [C10.2](C-signs-and-approximation.md),
for $i<j$ we have

$$
\Vert z_i\Vert^2\le(1+o(1))L,\qquad
 |\langle z_i,z_j\rangle|
 \le (j-i)\log N_1/N+4(\log2)/N .
$$

Indeed the common layers are exactly those of $T_i$ and
[C5.20](../ai/C5.20.md) applies with either orientation.
In B8.148 take $W=A+o(1)$ at or below the lower bound,
$t=2bL/(WS)$ and $G=\Delta\log N_1$. If there are $k$
selected indices in this interval, the Gram estimate after
equalizing projections gives

$$
W(k t S+O(k+t^2))\le (1+o(1))b k L+
 G(t^2 J+O(t))+O(k t/N).
$$

The errors here are $o(kL+Gt^2)$ since $t\asymp L$ and
$G\to\infty$. Thus $k\le(1+o(1))\Delta L^2/(\rho_f A^2)$.
The increase in $(\log N)^3/3$ at the next anchor $N_1+1$
is $(1+o(1))\Delta L^2$. The final overshoot is negligible.
Sum as in B8.150 to obtain (1).

### B8.154 Optimal coefficients under a single prime-count constraint

**Plain statement:** Let $0\le g_k\le1$ for $k\ge1$, set
$w_k=g_k/(k+1)$, and suppose $\lbrace k:g_k>0\rbrace$ is unbounded.
Fix

$$
0<2\theta<\sum_{k\ge1} w_k/k .
$$

There is a unique $r>0$ with

$$
b_k=\min(1,r/k),\qquad 2\theta=\sum_k (1-b_k)w_k/k.
$$

For side fractions $0\le x_k\le1$ with
$\sum_k x_k w_k/k\le\theta$ and real coefficients $c_k$
satisfying $0<\sum_k w_k c_k^2<\infty$ and
$\sum_k w_k|c_k|<\infty$, one has

$$
\max_c\ \inf_x
 \frac{\sum_k w_k c_k(1-2x_k)}
      {\sqrt{\sum_k w_k c_k^2}}
  =\sqrt{Q(\theta)},\qquad Q(\theta)=\sum_k w_k b_k^2.       \tag{2}
$$

The optimum uses $c=b$. Finite truncations approach it.

**Proof idea:** A real parameter caps the cost of each
misassigned prime. Saturate the cap in the bands with large
exponent. For a matching upper bound let the fractions on
those bands vary so that the residual signal equals $b$
against every candidate $c$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.prime_cost_signal`](../lean/drafts/PrimeCostSignal.lean) — The guaranteed signal for capped coefficients on a finite list of bands.
- [`Brocard.Draft.Support.matching_fractions`](../lean/drafts/PrimeCostSignal.lean) — The common assignment giving the opposite Cauchy bound on any finite list.

**Proof.** For $r\ge0$ the sum defining $2\theta$ is continuous
by the summable bound $1/(k(k+1))$, strictly decreasing by
unbounded support and tends to zero. This gives existence and
uniqueness. The coefficients $b$ satisfy both convergence
conditions and $0<Q(\theta)<\infty$. The identity

$$
\sum_k w_k b_k(1-b_k)=2r\theta
$$

follows since $b_k=r/k$ whenever $1-b_k\ne0$.
For any feasible $x$, $\sum_k w_k b_k x_k\le r\theta$, so
the numerator at $c=b$ is at least $Q(\theta)$.
The feasible fractions $x_k=(1-b_k)/2$ give numerator
$\sum_k w_k c_k b_k$ for any $c$. Apply Cauchy–Schwarz.
The numerator for truncated $b$ converges uniformly over
$x$ by absolute summability, and the denominator tends to
$\sqrt{Q(\theta)}>0$. This proves (2). The optimization is
only for the stated continuous relaxation.

### B8.155 Counting a sparse side at a fixed prime density

**Plain statement:** For each positive integer $k$ fix a
selection of reduced classes modulo a common fixed $q$
of fraction $g_k$. Use the hypotheses and $Q(\theta)$ of
B8.154. Let $F_i$ count the selected primes, using
$k=v_p(T_i)>0$, on whichever side of the Brown split has
fewer of them. Count the Brown indices through $X$ with
$F_i\le(\theta+o(1))i/\log i$, using a fixed error envelope.
For any fixed finite set of primes $P$, this count satisfies

$$
\limsup_{X\to\infty}\frac{K(X)}{(\log X)^3}
 \le\frac{2^{|P|}}{3\rho_f\big(Q(\theta)+
                \sum_{p\in P}\log p/(p-1)\big)^2}.          \tag{3}
$$

One can also use the smaller log product of distinct selected
primes with bound $(\theta+o(1))i$.

**Proof idea:** Work with finitely many stable exponent bands.
The capped coefficients charge the sparse side at most a
constant times its prime count. The uncapped coordinates
at the fixed small primes give extra projection after splitting
the list by their signs. Finally increase the finite cutoff.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.capped_layer_cost`](../lean/drafts/FixedLayerCost.lean) — The cap times the sum of logarithms bounds the signed loss before doubling.
- [`Brocard.Draft.Support.extra_layer_projection`](../lean/drafts/FixedLayerCost.lean) — A fixed aligned contribution adds to both the signal and the squared norm.

**Proof.** Orient away from the sparse side, choosing one
orientation in a tie. For fixed $J$ and $1\le k\le J$ use
the selected primes in

$$
N_1/(k+1)<p\le N/k .
$$

They have exponent $k$ throughout the window and are disjoint
from $P$ eventually. Their total layer mass, in units of $N$,
is $w_k+o(1)$ by the fixed-progression estimate in
[B8.78](B-valuation-support.md), since $N_1/N\to1$.
Take a test vector with entries $b_k\sqrt{\log p/N}$ on
their layers. Its squared norm is
$\sum_{k\le J}w_k b_k^2+o(1)$. Its inner product with
every selected row is at least

$$
\sum_{k\le J} w_k b_k - 2r\theta-o(1).
$$

Indeed $k b_k\le r$ and $\log p\le L$, so the negative
layers before doubling cost at most $r L F_i/N\le r\theta+o(1)$.
For the log product use its bound directly.

Separate the list into at most $2^{|P|}$ classes by the
signs on $P$. In each class add the entries of the common
rows on the layers of $T_N$ at those primes. This adds
$\sum_{p\in P}\log p/(p-1)+o(1)$ to both the guaranteed
inner product and the squared norm by the factorial
valuation formula. In particular $\lfloor N/p^j\rfloor/N$
sums to $1/(p-1)+o(1)$ for each fixed $p$, and removing
two layers at two costs $o(1)$.

As $J\to\infty$ the limiting bounds for both quantities
tend to $Q(\theta)+\sum_{p\in P}\log p/(p-1)$, by the
identity in B8.154. Thus any smaller positive constant
is a uniform lower bound on the squared projection after
normalizing the test vector, for fixed sufficiently large
$J$ and then large $N$. Apply B8.153, sum the classes and
take the limit of these constants.

### B8.156 A lower bound without finding the optimal cap

**Plain statement:** With the notation of B8.154 we have

$$
Q(\theta)=
 \max_{R>0}\left\lbrace\sum_k w_k(2c_k-c_k^2)-4R\theta\right\rbrace,
 \qquad c_k=\min(1,R/k).
$$

If $g_k=1/2$ on odd $k$ and zero elsewhere, and
$\theta=1/(32m)$ for an integer $m\ge1$, then writing
$H_m=\sum_{j=1}^m 1/j$,

$$
Q(\theta)\ge\frac{H_m}4+\frac m{2(m+1)}
              -\frac{m^2}{8(m+1)^2}-\frac14 .              \tag{4}
$$

In particular $Q(1/2048)+\log 2>2$ in this case.

**Proof idea:** Use the feasible side fractions from B8.154
in the linear test. Completing the square bounds its value,
with equality at the optimal cap. On the odd bands, compare
the resulting tail at an explicit cap with an integral.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.dual_signal`](../lean/drafts/DualSignal.lean) — A cap gives a finite lower bound on the squared signal.
- [`Brocard.Draft.Support.dual_signal_eq`](../lean/drafts/DualSignal.lean) — Equality for the cap saturating the cost at the optimal coefficients.
- [`Brocard.Draft.Support.odd_signal_bound`](../lean/drafts/OddSignalBound.lean) — The harmonic inequality at 64 from (4), using Mathlib’s lower bound on log 2.

**Proof.** Use the optimum $b$ in B8.154. For every $R>0$,

$$
\sum_k w_k c_k(1-b_k)\le 2R\theta,\qquad
 2c_k b_k-c_k^2\le b_k^2 .
$$

Combine and sum using absolute convergence. At $R=r$ both
bounds are equalities. In the odd case the admissible range
includes every stated $\theta$ by the $k=1$ term.
Take $R=2m$, $k=2j-1$. Then $w_k=1/(4j)$, $c_k=1$ for
$j\le m$ and $c_k\ge m/j$ otherwise. Since $2x-x^2$
is increasing on $[0,1]$, the tail is at least

$$
\sum_{j>m}\frac14\left(\frac{2m}{j^2}-\frac{m^2}{j^3}\right)
 \ge\int_{m+1}^\infty\frac14
       \left(\frac{2m}{t^2}-\frac{m^2}{t^3}\right)dt
 =\frac{m}{2(m+1)}-\frac{m^2}{8(m+1)^2}.
$$

The integrand decreases for $t\ge m+1$. Also $4R\theta=1/4$.

For $m=64$ the trapezoid inequality for the convex function
$1/t$ gives

$$
H_{64}\ge H_{16}+2\log 2-\tfrac12(1/16-1/64).
$$

Use $H_{16}=2436559/720720$ and
$\log2>2\sum_{j=0}^4 3^{-(2j+1)}/(2j+1)=4297606/6200145$
by integrating the geometric series for $2/(1-t^2)$
from zero to $1/3$. In (4) with the added $\log2$ this
gives a lower bound exceeding two by at least
$1634719993/9835579353600$.
