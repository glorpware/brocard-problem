# Character estimates that tolerate changing the sign probabilities

Here the inputs are unconditional. Write $L=\log n$, $M=\log L$,
$H_0=L^2/M$, $H_1=L^{5/2}/M^{3/2}$ and $e_p=v_p(n!/4)$.
Use the parameters of [I4.25](I4-product-sums.md):

$$
0<c<1/(2\log2),\quad 0\le b<1/4,\quad
 0<a<\sqrt{2/133.66}\thinspace(1/4-b)^{3/2}.
$$

Suppose $\log B\le bH_0$ and all primes of $B$ are at most
$cLM$. Let $\chi$ be a Dirichlet character modulo $B$ of
order $d$. For primes $p\nmid B$ put

$$
D_p(\tau)=|1-\chi(p)^{e_p}p^{2i\tau e_p}|^2 .
$$

### I4.31 Uniform phase separation at the primes

**Plain statement:** There are fixed $0<\delta<1/4$,
$0<\alpha<1/8$ and an integer $k>1$ such that

$$
\sum_{.6n<p\le.9n} D_p(\tau)\ge n^\delta
$$

for all large $n$ and $n^{-\delta}\le|\tau|\le e^{aH_1}$.
This holds down to $\tau=0$ if $d\ge k$. For $2\le d<k$
and $|\tau|\le n^{-\delta}$ we have instead

$$
\sum_{n^{2\alpha}<p\le n} D_p(\tau)\ge n^\alpha.
$$

In particular, the bounds concern sums of squared separations
and survive a fixed positive lower bound on each sign variance.

**Proof idea:** At high frequencies use the separated primes in
the proof of I4.24. Down to a small inverse power of $n$, the
same counting proof tolerates a loss for the slower rotation.
At smaller frequencies use the prime supplies in the joint
law. For characters of bounded order a band chosen from the
frequency itself covers the range between the two estimates.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.band_chords`](../lean/drafts/BandChords.lean) — From primes outside an arc to the total squared chord distance.

**Proof.** Use the parameters $A=1$ and the choices called $d$
and $\eta$ in I4.24, writing $d_0$ for that proof's $d$.
In particular $2d_0<\eta<1/2$. One can use a slightly larger
frequency exponent than $a$ there. At least half the band has
angle magnitude above $n^{-\eta}/\lfloor d_0 L/M\rfloor$.
This still holds for $n^{-\delta}\le|\tau|\le1$ when
$\delta<\eta-2d_0$. Indeed in the first counting argument,
the total allowed length in a dyadic interval of scale $H$ per
unit class is now $O(H n^{-\eta+\delta})$, with $O(1)$ pieces.
Thus the integer bound summed over intervals is
$O(n^{u-\eta+\delta}+B u L)$, where $u=\lfloor d_0 L/M\rfloor$,
smaller than $n^{u-2d_0+o(1)}$ since $b<d_0$. Using the
chord bound $|1-e^{i\theta}|\ge2|\theta|/\pi$ on the principal
arc gives a sum $\ge n^\delta$ after decreasing $\delta$.
Here $e_p=1$ on the band.

For $d\ge n^\rho$ with $2b<\rho<1/2$ fixed, the
[argument of I4.21, §2](../docs/research/2026-12-11-powerful-units.md)
gives at least half the band with angle above
$n^{-2b-2\eta'}/(\lfloor\log_n B\rfloor+3)$ in magnitude for
$|\tau|\le1$. Here $\eta'>0$ is small enough that
$2b+3\eta'<\rho$ and $4b+8\eta'<1$. Thus the sum again
suffices after decreasing $\delta$. For some fixed $k$ and
$k\le d<n^\rho$, use the supply of I4.22 in §3 there.
On $\gg n/L$ band primes, $|1-\chi(p)|$ is bounded below.
For $|\tau|\le n^{-\delta}$ the additional angle is $o(1)$.

Finally take $2\le d<k$. The bounded-order argument of I4.23,
using [C10.48–50, §§1–3](../docs/research/2026-12-11-longer-modulus.md)
as in [the joint law, §3](../docs/research/2026-12-11-joint-local.md),
gives at least $n^{2\alpha}$ primes above $n^{3\alpha}$ with
$|1-\chi(p)^{e_p}|$ bounded below, for sufficiently small
fixed $\alpha$. Prime orders suffice by taking powers, and
the bounded primitive conductors in the repeated factors
are covered by I4.22. Put $s=n|\tau|$. When $s\le n^{2\alpha}$
the added angle at these primes is $O(L n^{-\alpha})$.
Otherwise, up to $s=n^{1-\delta}$, take primes between
$10ks\log s$ and $20ks\log s$. For large $n$ they are
above $n^{2\alpha}$ and below $n$. The added angle in
magnitude lies between $1/(30k)$ and $1/k$ by
$n/(2p)\le e_p\le n/(p-1)$. This separates the product
from one for every root of unity of order below $k$, on
$\gg s$ primes by the prime number theorem. This proves the
last bound. All decreases of $\delta$ are by fixed amounts
before using the estimates, and we may take $2\alpha<1-\delta$.
