# The next pairing on the surviving classes

Work over $\mathbb Q$. Take $a>0$, $b=a+1$, $32\mid ab$ and
$m=2a+1$. Write

$$
E:y^2=x(x+a)(x+b),\qquad C:y^2=x(x^2-2mx+1).
$$

The isogeny $\phi:E\to C$ kills $(0,0)$ and has dual
$\widehat\phi$. In the notation of
[E3.72–73](E-selmer-growth.md), the radical $W$ on the
dual-isogeny Selmer space is identified with $\operatorname{Sel} _ 2(E)$.
This gives a precise link to one more stage of descent on the Brown
curve $C$ when $ab=n!/4$. The arguments below are AI-written.
They require neither abc nor finiteness of a Tate–Shafarevich group.

### E3.126 A second pairing from three plane conics

**Plain statement:** For $[d],[e]\in W$, let $(d_1,d_2,d_3)=(d,u,v)$
be the canonical lift in E3.73, so $d=uv$. Use $(e_1,e_2,e_3)$
for the other lift. On the intersection

$$
d_i X_i^2=(x-\theta_i)T^2,\quad
 (\theta_1,\theta_2,\theta_3)=(0,-a,-b)                 \tag{1}
$$

eliminate $x$ by taking differences. Let $L_i$ be a tangent line
at any rational point of the conic omitting $X_i$. With cyclic
indices take $f_i=L_{i+1}/L_{i+2}$. The Cassels–Tate pairing on
$\operatorname{Sel} _ 2(E)$ in sign notation is

$$
\beta_2(d,e)=\prod_w\prod_{i=1}^3 (f_i(P_w),e_i) _ w,   \tag{2}
$$

where $P_w$ is any point of (1) over the completion at $w$
off the three lines, and the parentheses denote the quadratic
Hilbert symbol. Its radical is the image of $\operatorname{Sel} _ 4(E)$.

**Proof idea:** Projection away from each coordinate is a double
cover of a soluble conic. The pullback of a tangent cuts out twice
a fiber. Comparing fibers identifies which two-torsion point a
ratio of lines represents. The three ratios multiply to one, so
they meet the hypotheses of the explicit pairing formula.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.conic_halving`](../lean/drafts/ConicHalving.lean) — The halving identities and doubling with Mathlib's affine addition formulas at the given slope.
- [`Brocard.Draft.Frey.conic_sign_change`](../lean/drafts/ConicSignChange.lean) — The change of coordinates under a pair of sign flips, with nonzero denominator assumed.

**Proof.** By [E3.73, §15](../docs/research/web-frey-two-selmer-growth.md)
this is a smooth everywhere locally soluble two-covering.
Differences in (1) give nonsingular conics on omitting $X_i$
since the roots are distinct. They have rational points by
Hasse–Minkowski [S, Theorem 11.12]. Generic local points exist
on the smooth curve since it already has a local point and the
excluded set is finite.

Here is a check of the indices in (2). Over an algebraic closure put
$z_i=\sqrt{d_i}X_i/T$, taking the product of the square roots
to be $d$. Then $z_i^2=x-\theta_i$ and the covering has ordinate
$y=z_1z_2z_3$. Write $s=\sum z_i$, $h=\sum_{i<j} z_i z_j$.
The map to $E$ with coordinates

$$
\xi=x+h,\qquad \upsilon=sh-y=\prod_{i<j}(z_i+z_j)
$$

identifies the geometric covering with $E$. Indeed
$\xi-\theta_i=(z_i+z_j)(z_i+z_k)$ for distinct indices.
At a generic point the tangent has slope $s$, as follows by
summing the products of two of the three factors $\xi-\theta_i$
to obtain $2s\upsilon$. Since
$s^2=3x-\sum\theta_i+2h$, doubling gives $(x,y)$.
The map extends over the smooth projective curve. It has degree
one since the covering and doubling both have degree four.

Let $\sigma_i$ change the sign of $X_i$. Changing both $z_j,z_k$
for $j,k\ne i$, $j\ne k$, sends

$$
(\xi-\theta_i,\upsilon)\longmapsto
 (A_i/(\xi-\theta_i),-A_i\upsilon/(\xi-\theta_i)^2),
 \quad A_i=(\theta_i-\theta_j)(\theta_i-\theta_k).
$$

This is translation by $T_i=(\theta_i,0)$ by the chord rule.
The class of a fiber $F_j$ of projection away from $X_j$ is
represented by $P+\sigma_j P$ for geometric $P$, since the
conic is a projective line geometrically. Thus $F_j-F_k$
represents $T_i$ under the geometric identification of the
degree-zero Picard group. Each $L_j$ cuts out twice the fiber
over the tangency point, with multiplicities. It follows that
$\operatorname{div}(f_i)=2(F_{i+1}-F_{i+2})$ for those fibers.
The functions are rational and their product is one.

These are properties (i)–(iii) of [FSS, §4]. The sign change
calculation also identifies the three coordinates with (4.1)
there. A pair of sign changes acts by $T_i$, which pairs
trivially with itself and by $-1$ with the other two nonzero
two-torsion points under the Weil pairing. This is the same
order as the square roots of $d_i$ in the covering. Apply
[FSS, (4.2), Theorem 6.3 and the start of §4] for (2) and the
radical assertion.

## Sources

- [FSS] Tom Fisher, Edward F. Schaefer and Michael Stoll,
  *The yoga of the Cassels–Tate pairing*, LMS Journal of
  Computation and Mathematics 13 (2010), 451–460,
  [§4, (4.1)–(4.2)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/050D1C1B9EA8B1F6057352CE7C4EC7C5/S1461157010000185a.pdf/the-yoga-of-the-cassels-tate-pairing.pdf#page=5)
  and [Theorem 6.3](https://doi.org/10.1112/S1461157010000185).
- [S] Andrew V. Sutherland, *Introduction to Arithmetic Geometry*,
  MIT 18.782 (2013), [Lecture 11, Theorem 11.12](https://math.mit.edu/classes/18.782/2013fa/LectureNotes11.pdf#page=4).
