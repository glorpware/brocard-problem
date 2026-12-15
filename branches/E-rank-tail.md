# Turning a small rank into a missing band

Use [E3.117–118](E-rank-endpoint.md). For disjoint sets $P,Q$
of odd primes through $n$ let $r(P,Q)$ be the binary rank of
$([q/p]) _ {p\in P,q\in Q}$ using Legendre symbols.
Write $L=\log n$, $M=\log L$, $G=M^2/L^3$,
and let $h=h(L)\to\infty$, $h=o(L)$. For a set of primes
$P$ put

$$
m_P(u)=\frac1n\sum_{\substack{p\in P\cr p>n\exp(-u h)}}
               v_p(n!)\log p .
$$

This measure counts complete prime powers, in units of $n$.
E3.150–151 allow any split. E3.152 uses Brown indices.

### E3.150 Two cutoffs for the rank deficit

**Plain statement:** Suppose for fixed $\kappa>0,C>0$ that

$$
r(P,Q)\le C\sqrt n\thinspace G\thinspace e^{-\kappa h}.                       \tag{1}
$$

For any fixed $0<\epsilon<4\kappa$ we have

$$
\sup_{\substack{u,v\ge0\cr u+v\le4\kappa-\epsilon}}
       \min(m_P(u),m_Q(v))=o(1).
$$

At $u=0$ we may replace $m_P(0)$ by $L|P|/n$,
and likewise at $v=0$ for $Q$. All bounds are uniform
over the indicated sets and cutoffs.

**Proof idea:** If both bands have positive mass, their
cutoffs give a rank lower bound. The exponent is half the
logarithm of the factorial index less a quarter of the total
width on the log scale, up to a quadratic error. That error
is negligible compared with the fixed margin in (1).

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.two_cutoff_exponent`](../lean/drafts/TwoCutoffExponent.lean) — The uniform margin in the rank exponent with an explicit allowance for the quadratic remainder.

**Proof.** Otherwise take a sequence and a fixed $b>0$ on
which both masses, or the stated substitutes, are at least
$b$. Write $x=L-uh$, $y=L-vh$. Both are at least $L/2$
eventually. By E3.118 applied with $X=\exp x$, $Y=\exp y$,

$$
\frac{r(P,Q)}G\gg_b \exp\left(\frac{xy}{x+y}\right),\qquad
 \frac{xy}{x+y}
 =\frac L2-\frac{(u+v)h}4-\frac{(u-v)^2h^2}{4(x+y)} .
$$

The final loss is $O_\kappa(h^2/L)=o(h)$ uniformly.
This contradicts (1) by a factor tending to infinity since
the gain before that loss is at least $\epsilon h/4$.
The count replacements at the endpoints are precisely those
of E3.118.

### E3.151 A symmetric interval detects inexpensive deletions

**Plain statement:** Partition the odd primes through $n$
between two sides. On each side keep a fixed selection as in
[B8.149](B-moving-band-kernel.md) of fraction $d>0$, the same
selection on both sides, obtaining $P_0,Q_0$. Fix $s>0$ with
$s<4\kappa$. Require the mass estimate of B8.149 throughout
$0<u\le s$, so $s\le1$ in its valuation-dependent case.
Delete primes of total block weight at most $\lambda n h$,
where $0\le 2\lambda<d s$, obtaining $P,Q$. If (1) holds in
either direction after deletion, then for some $0\le t\le s/2$,

$$
\left|
 m_{P_0}(s-t)-m_{P_0}(t)-m_{Q_0}(s-t)+m_{Q_0}(t)
 \right|\ge (d s-2\lambda-o(1))h .                         \tag{2}
$$

The bias in (2) concerns the original assignment.

**Proof idea:** Move two cutoffs in opposite directions with
their widths summing to $s$. At every step at least one side
has small remaining weight. At a transition both have small
weight. Undoing the deletions then forces an imbalance on the
interval between the two cutoffs.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.closed_tail_sublevel`](../lean/drafts/CutoffTransition.lean) — Closed sublevels of sums of nonnegative weights with strict cutoffs.
- [`Brocard.Draft.CrossResidue.cutoff_transition`](../lean/drafts/CutoffTransition.lean) — A simultaneous threshold by connectedness of a closed interval.
- [`Brocard.Draft.CrossResidue.restored_bias`](../lean/drafts/RestoredBias.lean) — The original signed excess with an explicit cost for restoring the two sides.

**Proof.** Write $m=m_{P_0}+m_{Q_0}$. By B8.149 we have
$m(u)=d u h+o(h)$ uniformly for $0\le u\le s$. Indeed this
holds on any fixed finite grid, including zero. Between points
use monotonicity and then let the fixed mesh tend to zero.

By E3.150, for every $x+y=s$ with $x,y\ge0$ at least one of
$m_P(x),m_Q(y)$ is at most one, for all sufficiently large $n$.
We can find such a pair with **both** at most one. If
$m_P(s)\le1$ take $x=s,y=0$. Otherwise take

$$
x=\inf\lbrace u\in[0,s]:m_P(u)>1\rbrace,\qquad y=s-x.
$$

The strict cutoff gives left continuity for both functions.
Thus $m_P(x)\le1$ (also at zero) and $x<s$. For every
$u\in(x,s]$ we have $m_P(u)>1$, so $m_Q(s-u)\le1$.
Taking $u\downarrow x$ proves the assertion for $Q$.

Undoing the deletions gives
$m_{P_0}(x)+m_{Q_0}(y)\le\lambda h+2$. Interchange sides
and cutoffs if needed so $x\le y$. Then

$$
m_{P_0}(y)-m_{P_0}(x)-m_{Q_0}(y)+m_{Q_0}(x)
 =m(x)+m(y)-2(m_{P_0}(x)+m_{Q_0}(y))
 \ge (d s-2\lambda-o(1))h.
$$

Take $t=x$. The absolute value allows either original order.

### E3.152 Counting low ranks after arbitrary deletions

**Plain statement:** At Brown indices $n$ use the split into
consecutive factors $a,b$ of $n!/4$. In E3.151 take $h$ as
in B8.149. Let $s_\ast=4\kappa$ for a progression selection,
$s_\ast=\min(4\kappa,1)$ for a valuation-dependent selection.
Set $A=d s_\ast$ and $D=A-2\lambda>0$, $\lambda\ge0$.
Let $K(X)$ count such indices through $X$ where **some**
allowed deletions of total weight at most $\lambda n h$
give (1) in **either** direction. Then for every fixed
integer $m\ge1$ with $\lambda/m<D$,

$$
\limsup_{X\to\infty}\frac{K(X)}{I_h(X)}
 \le \frac{\sum_{j=0}^{m-1}(A-(2j+1)\lambda/m)^2}
          {\rho_f (D-\lambda/m)^4}.                         \tag{3}
$$

Here $\rho_f,I_h$ are as in [B8.150](B-moving-band-kernel.md).
For zero budget take $m=1$ to get $1/(\rho_f A^2)$.

**Proof idea:** The interval produced by E3.151 can shrink
only by the budget for deletions. Test a fixed set of midpoints
in this range. The error costs at most one grid step in
weight. Count each of these fixed biases using B8.150.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.budget_midpoint`](../lean/drafts/MidpointBudget.lean) — Choosing a midpoint including a zero-width grid and endpoint error.
- [`Brocard.Draft.CrossResidue.move_symmetric_band`](../lean/drafts/MidpointBudget.lean) — The loss on changing the two endpoints in weights scaled by the selected fraction.

**Proof.** Fix $0<s<s_\ast$ close enough to $s_\ast$ that
$D'=ds-2\lambda-\lambda/m>0$. E3.151 forces
$t\le\lambda/d+o(1)$, since the absolute bias in (2)
cannot exceed the total mass $(d(s-2t)+o(1))h$. Thus for
one of

$$
t_j=\frac{(2j+1)\lambda}{2md},\qquad 0\le j<m,
$$

we have $|t-t_j|\le\lambda/(2md)+o(1)$, including at
$\lambda=0$. Changing both endpoints costs at most
$(\lambda/m+o(1))h$ by the uniform total estimate in the
proof of E3.151. The interval between $t_j$ and $s-t_j$
has coefficient $d_j=ds-(2j+1)\lambda/m>0$. Its absolute
bias is at least $(D'-o(1))h$.

Use B8.150 separately with one such band, of bias fraction
$\beta=D'/d_j$. At $t_j=0$ use the whole band ending at $n$.
For each fixed $j$ the upper bound is
$d_j^2/(\rho_f (D')^4)$. This counts the original assignment
regardless of the number of choices of deleted primes.
Sum over $j$ and then let $s\uparrow s_\ast$.
