# Counting projections on a moving band

A Brown index $n\ge4$ has $T_n=n!/4=a_n b_n$ with
$b_n=a_n+1$ and $a_n>0$. Give a prime dividing $T_n$ sign
$\sigma_n(p)=1$ on one side and $-1$ on the other. We can
interchange the sides independently at every index. All
logarithms are natural. At a large integer anchor $N$ take

$$
L=\log N,\qquad z_i=(\sigma_i(p)\sqrt{\log p/p}) _ {p\le N}
 \quad (i\ge N).
$$

Let $f$ be any test function in
[C10.2](C-signs-and-approximation.md), and use the notation
of its [proof](../docs/research/2026-12-11-signed-kernel.md).
Thus $f$ is real, continuous, piecewise linear and compactly
supported, with nonzero integral. Set

$$
B(u)=\int_{\mathbb R} f(v)f(v+u)\thinspace dv,\quad b=B(0),\quad
 S=\int_{\mathbb R}B(u)\thinspace du,\quad
 J\ge\int_{\mathbb R}|u B(u)|\thinspace du,\quad
 \rho_f=\frac{S^2}{4bJ}.
$$

The constant in [C10.3](C-signs-and-approximation.md) allows
$\rho_f>0.81070175$. These are AI-written extensions of C10.2,
C10.8 and [B8.108](B-band-bias.md).

### B8.148 An interval estimate from a common projection

**Plain statement:** Let $h=h(L)>0$ tend to infinity with
$h=o(L)$. Take $0<\Delta=\Delta(N)=o(1)$ such that
$\Delta L/h\to\infty$. Suppose $K$ distinct Brown indices
$i\in[N,N(1+\Delta)]$ satisfy

$$
|\langle z_i,v\rangle|^2\ge (A-o(1))h                         \tag{1}
$$

for the same real unit vector $v$, with fixed $A>0$ and
a uniform error. Then

$$
K\le (1+o(1))\frac{\Delta L^2}{\rho_f A^2 h^2}.            \tag{2}
$$

The vector can be chosen anew in every interval.

**Proof idea:** Reverse orientations and shorten individual rows
to give the same projection. Weight pairs by the autocorrelation
of a function of the distance between their ranks in the list.
The height bound on pair agreements makes the off-diagonal
contribution telescope. The shrinking interval is still long
enough for the endpoint errors to disappear.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.shorten_projection`](../lean/drafts/CommonProjection.lean) — Reversing and shortening rows without increasing absolute pair products.
- [`Brocard.Draft.Support.signed_projection_energy`](../lean/drafts/SignedProjectionEnergy.lean) — The signed Gram inequality for rows with equal projection, assuming the kernel test.
- [`Brocard.Draft.Support.rank_gap_sum`](../lean/drafts/RankGapSum.lean) — Telescoping all gaps with one fixed separation in rank.

**Proof.** For $i<j$ in the interval the pair estimates take the
form

$$
\Vert z_i\Vert^2=L+O(1),\qquad
 |\langle z_i,z_j\rangle|
 \le (j-i)\log(N(1+\Delta))/N+O(1).                         \tag{3}
$$

Indeed [C5.20](../ai/C5.20.md) and the signed-root bound used
in C10.2 give absolute correlation at factorial weights of
$i$ at most $\log T_j-\log T_i+4\log2$. Divide by $i$.
Replacing these weights by $\log p/p$ and restricting to $p\le N$
costs $O(1)$ by the floor estimate of
[B8.101](B-support-spacing.md), uniformly on each sign set.
The norm follows by the same estimate and Stirling.

Put $W=(A+o(1))h>0$ at or below the common lower bound in (1).
Multiply each row by a real scalar of absolute value at most one
so the new projection on $v$ is $\sqrt W$. All upper bounds in
(3) persist. Order the indices $i_1<\cdots<i_K$. At scale $t\ge1$
test the Gram matrix of the parts orthogonal to $v$ against
$B((r-s)/t)$. The sum of the entrywise products is nonnegative
by integrating a squared norm as in C10.2. Therefore, with
$G=\Delta\log(N(1+\Delta))$,

$$
W\sum_{r,s=1}^K B((r-s)/t)
 \le b K(L+O(1))+
       2G\sum_{d\ge1}d\thinspace|B(d/t)|+O(Kt).
$$

Here $\sum_{r=1}^{K-d}(i_{r+d}-i_r)\le d\Delta N$ by counting
how often each consecutive gap occurs. The uniform $O(1)$
in (3) costs $O(Kt)$ since $B$ has compact support.

The Lipschitz Riemann estimates from C10.2 give

$$
\sum_{r,s=1}^K B((r-s)/t)=KtS+O(K+t^2),\qquad
 2\sum_{d\ge1}d\thinspace|B(d/t)|\le t^2J+O(t).
$$

These hold also when $K$ is smaller than the scaled support.
With $t=2bL/(WS)\asymp L/h$, the errors $O(KW+Kt)$ are
$o(KL)$ since $h\to\infty$ and $h=o(L)$. The errors
$O(W t^2+Gt)$ are $o(Gt^2)$ since $W=o(G)$.
Hence $(b-o(1))KL\le(1+o(1))Gt^2J$, giving (2).

### B8.149 A common set for moving, selected prime bands

**Plain statement:** Let $h(t)>0$ be eventually nondecreasing,
$h(t)\to\infty$, $h(t)=o(t)$ and $h(t+1)\sim h(t)$.
For fixed $u>0$ take the primes

$$
i\exp(-u h(\log i))<p\le i                               \tag{4}
$$

in a fixed union of reduced progressions. In the special
case $h(t)=\log t$ and $0<u\le1$ allow any fixed selection
of joint cells (progression and residue of ${e_p=v_p(T_i)}$)
as in [B8.76](B-valuation-support.md). Call this set $U_i$,
and let $d$ be its fraction of all cells, counted equally.
Write $\mu(P)=\sum_{p\in P}\log p/p$ and
$\mu_i(P)=\sum_{p\in P}v_p(T_i)\log p/i$.
Then

$$
\mu(U_i),\ \mu_i(U_i) = du h(\log i)+O(1)
$$

for each measure separately. In $[N,N(1+\Delta)]$ with $0<\Delta=o(1)$ one
can use a common $V_N\subseteq\lbrace p:p\le N\rbrace$ with
$\mu(U_i\mathbin{\triangle}V_N)=o(h(L))$ uniformly.
For the joint cells case require $\Delta=(\log L)^2/L$.
No Brown hypothesis is needed for these mass estimates.

**Proof idea:** The terminal prime bands give the selected
weight. For a fixed progression the endpoints can move at
a negligible cost. For a valuation test, discard the small
part where the exponent could change during the interval.
The same discarded set bound works for every selection.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.stable_exponent`](../lean/drafts/StableExponent.lean) — A fixed first floor and inclusion in the moving band for every integer in the window.

**Proof.** The estimate for both measures follows from the
tail calculation in [B8.108](B-band-bias.md), using (6.15)
in the [support manuscript](../docs/research/web-joint-valuation-residue-support.md)
for cutoffs above the range of B8.81. The weight calculation
there uses no majority requirement. In particular each
terminal valuation $k$ in a progression has leading normalized
weight $1/(\varphi(d_0)(k+1))$ for the fixed progression
modulus $d_0$, which can be composite.
The harmonic sum over the selected residues gives the stated
coefficient. Throughout, passage between $\mu_i$ and $\mu$
costs $O(1)$ in total absolute weight by B8.101.

For progressions alone use $V_N=U_N$. The logarithms of
the two lower endpoints differ by $o(h(L))$ uniformly,
by monotonicity and $h(L+1)\sim h(L)$. For endpoints
$1\le\alpha\le\beta$ the mass of all primes in
$(\alpha,\beta]$ is $\log(\beta/\alpha)+O(1)$ by the norm
estimate in B8.101. This also handles the upper endpoints.

In the joint case set $M=\log L$ and
$J_0=\lfloor L^u/(3M^2)\rfloor$. For $1\le k\le J_0$ retain
the stable primes in

$$
N(1+\Delta)/(k+1)<p\le N/k .
$$

Throughout the interval they have valuation $k$ since
$p>\sqrt{N(1+\Delta)}$. They are above the cutoff in (4)
since $k+1<(\log i)^u$. Filter these fixed bands by the
desired cells to obtain $V_N\subseteq U_i$ for every $i$.

Before filtering, their total $\mu$-weight is $uM+o(M)$.
Indeed this is the stable-band calculation in
[the proof of C10.9](../docs/research/2026-12-11-stable-bands.md#small-squarefree-sides)
for all positive integers $k$ and $\delta=u$. Rounding the
right endpoint $N(1+\Delta)$ upward, if needed, still gives
the same lower bound. One can instead use its floor in
the band endpoints, as only integer indices occur.
The full band before filtering has weight $uM+O(1)$.
Its discarded part thus has $\mu$-weight $o(M)$ uniformly.
Applying any selection cannot increase this absolute loss.

### B8.150 Simultaneous bias on disjoint bands

**Plain statement:** Use $h$ of B8.149 and a fixed $t_0$ so large
that $h$ is positive and nondecreasing thereafter. Put

$$
I_h(X)=\int_{t_0}^{\log X}\frac{t^2}{h(t)^2}\thinspace dt .
$$

Take finitely many disjoint sets $U_{j,i}$ at each index $i$,
each a band of B8.149 or a difference of nested such bands.
Use the same $h$ and suppose that
$\mu_i(U_{j,i})=(d_j+o(1))h(\log i)$ with $d_j>0$.
Fix real $\beta_j$ not all zero. Count the Brown indices through
$X$ at which for one choice of orientation, simultaneously,

$$
\sum_{p\in U_{j,i}}\sigma_i(p)\thinspace\mu_i(\lbrace p\rbrace)
     \ge (\beta_j d_j-o(1))h(\log i)
$$

for all $j$ with $\beta_j>0$, with the reversed upper bound
$(\beta_j d_j+o(1))h(\log i)$ when $\beta_j<0$.
Errors use fixed envelopes tending to zero.
The count $K(X)$ satisfies

$$
\limsup_{X\to\infty}\frac{K(X)}{I_h(X)}
 \le\frac1{\rho_f(\sum_j\beta_j^2d_j)^2}.                  \tag{5}
$$

For $h(t)=\log t$, $I_h(X)\sim(\log X)^3/(3(\log\log X)^2)$.

**Proof idea:** Use one test vector with the specified coefficients
on the disjoint parts. The vector works for the whole short
interval because the selected prime sets change by negligible
weight. Optimize by taking the coefficients to match the
guaranteed biases. Sum B8.148 on a partition in logarithmic scale.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.disjoint_projection`](../lean/drafts/DisjointProjection.lean) — The signed sum of inequalities, including negative and zero coefficients.
- [`Brocard.Draft.Support.normalized_projection`](../lean/drafts/DisjointProjection.lean) — A lower bound for squared projection after normalization, with errors.

**Proof.** For $h(t)=\log t$ choose $\Delta=(\log L)^2/L$.
Otherwise choose $\Delta=\sqrt{h(L)/L}$. Both meet the
hypotheses of B8.148 and B8.149. The latter gives common sets
$V_{j,N}$ by taking the same differences, since the loss on
a difference is at most the sum of the losses on its parts.
We can make the $V_{j,N}$ disjoint in a fixed order by removing
overlaps, which have total $\mu$-mass $o(h(L))$ by comparison
at $i=N$ with the disjoint $U_{j,N}$.

Put $D=\sum_j\beta_j^2d_j>0$. Form $v_0$ on primes through
$N$ with entries $\beta_j\sqrt{\log p/p}$ for $p\in V_{j,N}$
and zero elsewhere. Since $h(\log i)\sim h(L)$ uniformly,

$$
\Vert v_0\Vert^2=(D+o(1))h(L),\qquad
 \langle z_i,v_0\rangle\ge (D-o(1))h(L)
$$

after the indicated orientation. We used B8.101 for the
uniform $O(1)$ cost of changing the weights on both sign
sets. Thus (1) holds for $v_0/\Vert v_0\Vert$ with $A=D$.

Starting sufficiently late, take successive integer anchors
$N'=\lfloor N(1+\Delta)\rfloor+1$. The increment of $\log N$
is $(1+o(1))\Delta$ since $N\Delta\to\infty$. The increment
of $I_h$ is therefore $(1+o(1))\Delta L^2/h(L)^2$ by the same
local uniformity. This integral diverges since $h(t)=o(t)$.
The last, possibly overshooting, increment is negligible
compared with $I_h(X)$, by integrating over the preceding
unit interval and using monotonicity. Sum (2) and let the
starting point tend to infinity, obtaining (5).
The equivalence for $h(t)=\log t$ follows by differentiation.

### B8.151 Arbitrary harmonic selections through the stable range

**Plain statement:** Keep $h$ of B8.149. For fixed $u>0$
with $\limsup_{t\to\infty}u h(t)/\log t\le1$, select in
(4) the primes in each reduced class $r\bmod q$ whose
exponent lies in a fixed set $\mathcal K_r$ satisfying

$$
\sum_{\substack{k\le y\cr k\in\mathcal K_r}}\frac1{k+1}
   =(d_r+o(1))\log y \qquad(y\to\infty).
$$

Here $q$ is fixed and exponents are positive integers.
Both masses in B8.149 equal $(d u+o(1))h(\log i)$ with
$d=\sum_r d_r/\varphi(q)$. With $\Delta=(\log L)^2/L$
the common-set conclusion holds as well. These bands can
also be used in B8.150, together with its progression bands.

**Proof idea:** Only a logarithmic density of the chosen
exponents is needed. Keep all exponents through the smaller
of the stable cutoff and a fixed fraction of the upper
exponent. Truncation loses a negligible fraction of the
logarithm even at the endpoint.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.stable_exponent`](../lean/drafts/StableExponent.lean) — A fixed first floor and inclusion in the moving band for every integer in the window.

**Proof.** On the band in (4) the exponent equals
$\lfloor i/p\rfloor$ for large $i$. Sum (6.15) as in
[B8.108](B-band-bias.md), now over the chosen exponents
up to $\lfloor\exp(u h(\log i))\rfloor-1$. The omitted
partial band costs $O(1)$ and we sum a uniform error
$o(1)$ in total since even the full range lies below
$(\log i)^2$ eventually. This gives the formula for $\mu_i$,
and B8.101 gives it for $\mu$.

Take $M=\log L$ and

$$
J_0=\left\lfloor \tfrac13\min(\exp(u h(L)),L/M^2)\right\rfloor .
$$

Then $\log J_0=u h(L)+o(h(L))$. If the second cutoff
wins, $u h(L)\ge M-2\log M$ and $u h(L)\le(1+o(1))M$,
which proves this also in that case. Retain the unfiltered
stable intervals of B8.149 through $J_0$. Their primes have
exponent $k$ and exceed the moving lower bound since
$k+1<\exp(u h(L))$ eventually.
As in C10.9 the unfiltered mass in factorial weights at $N$,
divided by $N$, is $\log J_0+O(1)$ since $J_0\Delta\le1$
and $J_0\le L$. Thus the loss before filtering is
$o(h(L))$ in $\mu$ by B8.101 and the full-band formula.
The fixed exponent and progression tests agree on every
retained prime. Finish exactly as in B8.149–150 with this
$\Delta$, for which $\Delta L/h(L)\to\infty$.

### B8.152 Fewer selected primes on either side

**Plain statement:** Fix a selection as in B8.151 with
$d>0$. Write $F_i$ for the smaller of the two counts of
selected primes in the neighbors of a Brown index $i$,
using the whole prime range and exponents in $T_i$.
Fix $\delta>0$ with
$\limsup_{t\to\infty}\delta h(t)/\log t\le1$. If $K(X)$
counts those indices through $X$ with

$$
F_i\le i\exp(-\delta h(\log i)+o(h(\log i)))/\log i ,
 \qquad\text{then}\qquad
 \limsup_{X\to\infty}\frac{K(X)}{I_h(X)}
       \le\frac1{\rho_f(d\delta)^2}.                         \tag{6}
$$

This uses a fixed error envelope. The bound also holds
if the condition instead uses the smaller log product
of **distinct** selected primes, without the denominator
$\log i$ on the right. In particular every fixed envelope
$F_i\le b_i i/\log i$ with $b_i\to0$ gives $o((\log X)^3)$.

**Proof idea:** One selected prime in the moving band can
carry only a bounded number of layers relative to the
inverse sparsity threshold. The sparse side accounts for
a negligible fraction of those layers. Orient away from
that side and apply the one-band estimate. An arbitrarily
slowly growing cutoff handles arbitrary vanishing envelopes.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.sparse_band_count`](../lean/drafts/SparseBandCount.lean) — Block weight and signed excess from a count or a bound on the sum of logarithms.

**Proof.** Take $0<u<\delta$ and put $L_i=\log i$,
$h_i=h(L_i)$. Above $i\exp(-u h_i)$ we have
$e_p\le\exp(u h_i)$ for large $i$ because $p>\sqrt i$.
The normalized mass contributed there by the sparse side is
at most

$$
\frac{\exp(u h_i)}i\thinspace F_i L_i
 \le \exp(-(\delta-u)h_i+o(h_i))=o(1).
$$

For the log product version replace $F_i L_i$ by that
log product and use the corresponding side. By B8.151
and B8.150 with $\beta=1$ this gives (6) with $u$ in
place of $\delta$. Take $u\uparrow\delta$.

For a given nonnegative envelope $b_i\to0$, choose increasing
real numbers $t_k$ for integers $k\ge1$ with $t_k\ge e^k$,
$t_{k+1}\ge t_k+2$ and $b_i\le e^{-k}$ for $i\ge e^{t_k}$.
Take $h(t)=k$ for $t_k\le t<t_{k+1}$, and $h(t)=1$
before $t_1$. This meets B8.149 with $h(t)\le\log t$
eventually. Apply (6) at $\delta=1$ and use
$I_h(X)=o((\log X)^3)$, by bounding $1/h(t)^2$ past
each fixed $t_k$ by $1/k^2$.
