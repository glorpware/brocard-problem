# How far can a signed autocorrelation take the count?

Take the kernel method in [C10.2](C-signs-and-approximation.md)
with a real, continuous, compactly supported piecewise linear
function $f$ of nonzero integral. Use the exact moment in the
denominator, so

$$
B(u)=\int f(v)f(v+u)\thinspace dv,\quad b=B(0),\quad
 S=\int B(u)\thinspace du,\quad J=\int |u B(u)|\thinspace du,\quad
 \rho_f=\frac{S^2}{4bJ}.
$$

All integrals without limits are over the real line. Using
a larger upper bound for $J$ can only reduce the ratio.
The leading coefficient of $(\log X)^3$ in the upper bound
of C10.2 is $2/(3c^2\rho_f)$ with $c=\log 2+(\log3)/2$.
Thus a large ratio helps. Write $\rho_\ast=\sup_f\rho_f$.
The following AI-written arguments test this method only.

### C10.52 A finite positive semidefinite certificate for an upper bound

**Plain statement:** Take $h>0$, $U>h$, an integer $m\ge0$
with $(m+1)h^2\ge U$, and real numbers $d_0,\ldots,d_m$ with

$$
d_0=U/h-1,\qquad |1+d_k|\le k h \quad(1\le k\le m).
$$

If the real symmetric matrix $(d_{|i-j|}) _ {0\le i,j\le m}$
is positive semidefinite then $\rho_\ast\le U$.

**Proof idea:** Represent the matrix by inner products of
vectors. One orthogonal transformation shifts this list and
extends it to all integer positions. Average the function
over grid cells. The mass is preserved and the absolute
first moment can only fall when replacing the integral by
this discrete sum. The extended inner products now give
the desired inequality.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Kernel.cell_moment_bound`](../lean/drafts/CellMomentBound.lean) — Uses the cell identities, the moment inequality and the nonnegative quadratic form on the extended grid as inputs.
- [`Brocard.Draft.Kernel.ratio_of_dilations`](../lean/drafts/DilationRatio.lean) — Optimizes the dilation exactly, assuming the scaled inequality for positive mass, norm and absolute moment.
- [`Brocard.Draft.Kernel.exists_isometry_of_matching_gram`](../lean/drafts/MatchingGram.lean) — Constructs the shift on the span via a right inverse and extends it to the ambient space, including singular Gram matrices.
- [`Brocard.Draft.Kernel.extend_toeplitz`](../lean/drafts/ExtendToeplitz.lean) — Factors through a Gram matrix and powers of a linear isometry. Any finite list of integer positions can first be translated.

**Proof.** Represent the matrix by vectors $v_0,\ldots,v_m$
in a real Euclidean space, using the spectral theorem or
the quotient of the quadratic form by its kernel. Shifting the
first $m$ vectors to the last $m$ preserves all inner products.
It preserves every linear relation since the norm of the shifted
combination is unchanged. Extend this isometry to an orthogonal
map $T$ of the whole space by matching orthonormal bases of
the complements. Put $v_j=T^j v_0$ for all integers $j$.
Then $\langle v_j,v_\ell\rangle=d_{|j-\ell|}$ where the
extension $d_k=\langle v_0,T^kv_0\rangle$ satisfies
$|d_k|\le d_0$. For $k>m$ this gives
$|1+d_k|\le U/h\le kh$. This includes the case $m=0$.

For $0\le t<h$ put

$$
a_j(t)=\frac1h\int_{t+jh}^{t+(j+1)h} f(v)\thinspace dv,\qquad
 C_k=\int_0^h\sum_{j\in\mathbb Z}a_j(t)a_{j+k}(t)\thinspace dt .
$$

Only finitely many terms are needed uniformly in $t$.
Cauchy–Schwarz gives $C_0\le b$.
Expansion with $v=t+jh$ as the left endpoint gives

$$
C_k=\frac1h\int B(u)\thinspace\Lambda(u/h-k)\thinspace du,\qquad
 \Lambda(x)=\max(0,1-|x|).
$$

Indeed the difference of the two offsets in $[0,h]$ has
triangular density. These translates of $\Lambda$ sum to
one, and the corresponding interpolation of $|k|$ is
exactly $|u/h|$. Hence

$$
h\sum_k C_k=S,\qquad h^2\sum_k |k C_k|\le J.
$$

Also $\sum_k d_{|k|}C_k=\int_0^h\Vert\sum_j a_j(t)v_j\Vert^2dt \ge0$. Therefore

$$
S-J \le h\sum_k(C_k-h|k C_k|)
 \le U C_0-h\sum_k d_{|k|}C_k\le U b.
$$

The term at zero uses $U-hd_0=h$. For other terms use
$(1+d_{|k|})C_k\le h|k C_k|$.

Finally apply this inequality to $f(v/t)/\sqrt t$ for
$t>0$. Its autocorrelation is $B(u/t)$ so the bound reads
$tS-t^2J\le U b$. Both $S=(\int f)^2$ and $J$ are positive
by the hypotheses and continuity at zero. Taking $t=S/(2J)$
gives the claim.

### C10.53 A triangular check on a large matrix

**Plain statement:** Let $D$ be a symmetric real $n$ by $n$
matrix, $n\ge1$. Let $A$ be lower triangular with unit
diagonal, each row of absolute sum at most $B$. Suppose
$(AD) _ {ii}\ge a$, $|(AD) _ {ij}|\le e$ for $i>j$,
$e\ge0$ and $a>n B e$. Then $D$ is positive definite.

**Proof idea:** Multiplying by the transpose turns the tested
entries into bounds on a symmetric matrix. The permitted error
still leaves a positive quadratic form. A unit triangular
matrix is invertible, so this holds for the original matrix.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Kernel.posDef_of_entry_margin`](../lean/drafts/QuadraticMargin.lean) — Quadratic form bound for symmetric errors about a positive diagonal.
- [`Brocard.Draft.Kernel.triangular_margin`](../lean/drafts/TriangularMargin.lean) — Full triangular implication for real matrices with nonnegative row bound.

**Proof.** Put $G=ADA^\top$. For $i>j$ one has
$|G_{ij}|\le eB$, since the $j$-th row of $A$ is supported
through $j$. On the diagonal the same estimate, omitting
the last term, gives $G_{ii}\ge a-eB$. By symmetry

$$
x^\top G x\ge a\sum_i x_i^2-eB\left(\sum_i|x_i|\right)^2
 \ge(a-n B e)\sum_i x_i^2 .
$$

The second step is Cauchy–Schwarz. Use the inverse of
$A^\top$ to conclude.

### C10.54 Compressing a sum of real autocorrelations

**Plain statement:** Let $Y$ be a real positive semidefinite
symmetric matrix indexed by $0,\ldots,m$ with trace one.
Write $a_k=\sum_{j=0}^{m-k}Y_{j,j+k}$ for $0\le k\le m$.
Then some real vector $u$ indexed by $0,\ldots,m$ has
$\sum_j u_j u_{j+k}=a_k$ for every such $k$, extending
$u$ by zero.

**Proof idea:** On the unit circle the diagonal sums form
a nonnegative trigonometric polynomial. Factor roots into
reciprocal pairs, taking half the multiplicity of each
unit-circle root. Keeping conjugate pairs together gives a
real factor. Compare coefficients.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Kernel.coeff_reflected_lag`](../lean/drafts/ReflectedLag.lean) — Coefficient comparison after spectral factorization. Existence of the real factor remains in the written proof.

**Proof.** Here is the polynomial argument for this instance
of Fejér–Riesz factorization. Put $a_{-k}=a_k$ and
$P(z)=\sum_{k=-m}^m a_k z^k$. On $|z|=1$ this is the
Hermitian quadratic form of $Y$ at $(1,z,\ldots,z^m)$.
It is nonnegative by applying the real form to the real and
imaginary parts. It is not identically zero since $a_0=1$.

Take the largest $r\ge0$ with $a_r\ne0$. The real polynomial
$z^r P(z)$ has degree $2r$, nonzero constant term and is
reciprocal. Take all roots of modulus less than one with
multiplicities. For each root on the unit circle take half
its multiplicity. This is integral, since $P(e^{it})$ is
real nonnegative and the order of vanishing in $t$ equals
the root multiplicity. Thus we have $r$ roots, stable under
complex conjugation. Let $F$ be the monic polynomial with
those roots. Then

$$
P(z)=c_0 F(z)F(z^{-1})
$$

as both sides after multiplication by $z^r$ have the same
roots with multiplicities, up to the constant $c_0$.
Evaluate away from the roots on the unit circle to see that
$c_0>0$. The coefficients of $\sqrt{c_0}F$, padded by zeros,
give $u$. This includes the constant case.

### C10.55 A lower bound from a finite vector

**Plain statement:** Take $h>0$ and a real list
$u_0,\ldots,u_m$ with $\sum_j u_j^2=1$. Extend by zero and
write $a_k=\sum_j u_j u_{j+k}$. Then

$$
h\left(1+2\sum_{k=1}^m (a_k-kh|a_k|)\right)
      -h^2/3\le \rho_\ast .                                     \tag{1}
$$

**Proof idea:** Make the vector into a step function on
equal cells. Its autocorrelation interpolates the shifts by
straight lines. Integrating the distance weight is exact
except at the central corner and possible sign cancellations,
which only help. Approximation restores continuity.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Kernel.step_moment_loss`](../lean/drafts/StepMomentLoss.lean) — Uses the mass and tent moment bound for the step profile. Approximation by continuous ramps stays in the manuscript.

**Proof.** If $\sum u_j=0$ then $\sum_{k=-m}^m a_k=0$ and
the left side is negative. Otherwise take $f$ equal to
$u_j/\sqrt h$ on $[jh,(j+1)h)$. Its autocorrelation is
$B(x)=\sum_k a_k\Lambda(x/h-k)$ by the lengths of overlaps,
where $\Lambda(x)=\max(0,1-|x|)$. In particular $b=1$,
$S=h\sum_k a_k$ and

$$
J\le h^2\left(\tfrac13+\sum_{k\ne0}|k a_k|\right)
$$

since the absolute first moment of a translated unit tent
is $|k|$ for nonzero integral $k$ and $1/3$ at zero.
Thus the left side of (1) is at most $S-J$.

Replace jumps by linear ramps in shrinking neighborhoods,
with common compact support and bounded heights. The functions
converge in both $L^1$ and $L^2$ and eventually have nonzero
integral. Their autocorrelations converge uniformly by
Cauchy–Schwarz and have common compact support, giving
convergence of all three moments. For each approximant
$(S-J)/b\le S^2/(4bJ)$ by $(S-2J)^2\ge0$. Pass to the
limit on the left.

### C10.56 Finite optimization with an error of at most one third of a grid square

**Plain statement:** For each integer $q\ge2$ put $h=1/q$,
$m=q^2-1$. Let $U_q$ be the smallest $U$ admitted in C10.52
at that $h,m$. Then

$$
\rho_\ast\le U_q\le\rho_\ast+\frac1{3q^2}.
$$

In fact $U_q$ equals the maximum of the first term in (1)
before subtracting $h^2/3$, over all real unit vectors of
length $q^2$.

**Proof idea:** If the entry bounds and positive semidefiniteness
are incompatible, separate the two convex sets by taking their
nearest points. The separator is itself a positive semidefinite
matrix. Its diagonal sums provide a single vector for the lower
bound. This matches the finite upper test before the cost of
interpolating at the origin.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Kernel.separate_compact_box`](../lean/drafts/CompactSeparation.lean) — Proves the nearest point argument in any real Hilbert space. Trace normalization and the finite matrix objective are separate.
- [`Brocard.Draft.Kernel.lag_box_greatest`](../lean/drafts/BoxObjective.lean) — Takes the finite trace expansion as input and proves the box maximum including zero autocorrelation coefficients.

**Proof.** First allow $U\in[h,1]$. At $U=1$ use
$d_k=\min(0,kh-1)$ for $k\ge1$. The absolute sum of the
off-diagonal entries in a row is at most
$2\sum_{k=1}^{q-1}(1-k/q)=q-1=d_0$. This suffices for
positive semidefiniteness by $2|x_i x_j|\le x_i^2+x_j^2$.
At $U=h$ the diagonal is zero, but $d_1\le h-1<0$, which
is impossible. Compactness gives a minimum $U_q>h$.

For fixed $U$ write $\mathcal D$ for the compact box of
symmetric Toeplitz matrices from the entry constraints,
without requiring positivity. For a positive semidefinite
symmetric $Y$ of trace one and its diagonal sums $a_k$ as
in C10.54, one has

$$
\max_{D\in\mathcal D}\operatorname{tr}(Y D)
 =\frac U h-1+2\sum_{k=1}^m(-a_k+kh|a_k|).
$$

This maximizes each off-diagonal parameter separately.
When $U=U_q$ the maximum is nonnegative because the trace
product of two positive semidefinite matrices is nonnegative.
In particular take $Y=u u^\top$ for any unit vector to bound
the first term of (1) by $U_q$.

For $h\le U<U_q$ take nearest points $D\in\mathcal D$
and $P$ in the closed convex cone of positive semidefinite
matrices, using the trace inner product on symmetric matrices.
They exist by compactness of the box and restriction to a
sufficiently large closed ball for the cone. Write $Y=P-D$.
Differentiating the squared distance along segments gives

$$
\langle Y,D'-D\rangle\le0,\qquad
 \langle Y,P'-P\rangle\ge0
$$

for every $D'$ in the box and $P'$ in the cone. Taking
$P'=0,2P$ gives $\langle Y,P\rangle=0$. Taking $P'=xx^\top$
shows $Y$ is positive semidefinite. It is nonzero and
$\max_{D'}\langle Y,D'\rangle=-\Vert Y\Vert^2<0$. Divide $Y$ by
its positive trace. By the displayed maximum and C10.54
some unit vector makes the first term of (1) strictly larger
than $U$. Take $U\uparrow U_q$ and use compactness of the unit
sphere for attainment of the maximum. C10.52 and C10.55
give the two asserted inequalities.
