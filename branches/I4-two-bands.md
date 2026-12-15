# Using two bands of primes to preserve a support constraint

This argument is **unconditional**. A band of unselected primes
can provide the accuracy needed for a very narrow interval.
Another band need only repair some character values, so a much
smaller number of changes there is enough. We first separate
off a quotient on which the original ratio can be tuned without
any long products.

### I4.36 Short selections in a group of bounded exponent

**Plain statement:** Let $Q$ be a finite abelian group in
which every element has order at most a fixed $k\ge2$. Write
$R=1+\log |Q|$. Every sequence of at least $C' _ k R^3$
terms, for a suitable constant $C' _ k$, has a nonempty
subsequence of product one. Moreover if every
nontrivial character detects at least $C_k R^2$ terms in a
sequence, for a suitable $C_k$, then $O_k(R^2)$ of the terms
suffice to express every group element by subset products.
A character detects a term if its value differs from one.

**Proof idea:** Pick short generating sets without reusing
indices. Enough disjoint sets force the product of a uniform
random subset to give every possible value, including one
from a nonempty subset. If the available elements stop
generating the group, continue in the resulting smaller group.
Only logarithmically many reductions can occur.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Split.subset_formula`](../lean/drafts/SubsetCharacters.lean) — Character orthogonality and the exact count of subset products.
- [`Brocard.Draft.Split.subset_hit`](../lean/drafts/SubsetHit.lean) — Nonempty realization under the strict error bound.

**Proof.** A generating sequence contains a generating set
of at most $\log_2 |Q|$ terms, by selecting another term only
when it enlarges the subgroup. A nontrivial character on any
subgroup has some detected term in every generating set of
that subgroup. Each detection contributes at most
$\theta_k=\cos(\pi/k)<1$ to the magnitude of the character
average for a random subset with independent fair bits.
Indeed the order of the value on an element is at most $k$.

Choose $t=\lceil c_k R\rceil$ so large that
$|Q|\theta_k^t<1/2$ and $2^{-t}<1/(2|Q|)$.
With $t$ disjoint nonempty generating sets of a subgroup
$H$, orthogonality gives probability at least $1/(2|H|)$
for each value in $H$. The empty subset costs at most
$2^{-t}$, so a nonempty identity product exists.

For the second assertion keep extracting generating sets
of $Q$ for $t$ steps. The number removed is at most
$t\log_2 |Q|< C_k R^2$ with a suitable constant. If the
remaining elements generated a proper subgroup, some
nontrivial character would take the value one on all
remaining elements.
This follows by taking a nontrivial character of the
quotient. It contradicts the detection count. For trivial
$Q$ use the empty set of terms.

For the first assertion start in $Q$ and continue in smaller
subgroups whenever the remaining terms fail to generate.
At each stage either there is a nonempty identity product
or at most $t\log_2 |Q|$ terms are consumed before the next
drop. At most $\log_2 |Q|$ strict drops are possible.
A term remaining in the trivial group already suffices.
This gives the asserted cubic bound.

For the rest write $L=\log n$, $M=\log L$,
$H_0=L^2/M$, $H_1=L^{5/2}/M^{3/2}$, $N=n!/4$,
$e_p=v_p(N)$. Fix $0<\lambda\le1$ and constants

$$
0\le b_0<\lambda/4,\qquad
 0<a<A_\lambda(b_0)
     =\sqrt{\frac{2}{133.66\lambda}}(\lambda/4-b_0)^{3/2}.
$$

Take a positive integer $B$ with $\log B\le b_0H_0$.
A main band $\mathcal P$ is any set of $\gg n/L$ primes
in $[\xi n,n]$ for fixed $\xi>0$, prime to $B$, with
common fixed exponent $e_p=l\ge1$.

### I4.37 The main band handles high orders and high frequencies

**Plain statement:** Fix $2b_0<\gamma<\lambda/2$. For some
$\delta>0$, uniformly for every Dirichlet character $\chi$
modulo $B$ and $n^{-\delta}\le|\tau|\le e^{aH_1}$,

$$
\sum_{p\in\mathcal P}
 \left|1-\chi(p)^l p^{2il\tau}\right|^2\ge n^{1-\lambda+\delta}.
 \tag{1}
$$

If $\chi$ has order at least $n^\gamma$ this holds for
all smaller frequencies too.

**Proof idea:** Repeat the product argument of I4.24 with
fewer factors so that the loss can be afforded even for
rare changes. Very slow rotation costs a further small power.
At high orders the fraction of residue classes mapping into
a short arc is bounded directly.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.band_chords`](../lean/drafts/BandChords.lean) — From separated angles to the main band estimate, given the counts.

**Proof.** Choose a slightly larger $a'$ below $A_\lambda(b_0)$.
As in [I4.24](I4-product-sums.md) take $d<\lambda/4$
sufficiently close to $\lambda/4$ and choose $\eta$ so that

$$
b_0<d,\qquad
 2d<\eta<\min\lbrace\lambda/2,(d-b_0)^3/(133.66(a')^2)\rbrace.
$$

Use products of $u=\lfloor dL/M\rfloor$ or $u-3$ primes
and the character $\chi^l$ at frequency $l\tau$. For
$1\le|l\tau|\le e^{a'H_1}$ the proof of I4.24 gives at
least half the primes with principal angle in magnitude
above $n^{-\eta}/u$. Indeed the lower bound $\xi n$
changes the logarithm of the smallest product by $O(u)$.
Products of $r$ of half the primes still number at least
$n^{r-2d+o(1)}$. The strict inequalities displayed above
are all that proof needs in the arc estimate and in applying
Ford's bound. For $n^{-\delta}\le |l\tau|\le1$, use the
small-frequency count of [I4.31](I4-phase-bounds.md)
with $\delta<\eta-2d$. This proves (1) on the stated range
by taking $\delta<\lambda-2\eta$ as well.

At order at least $n^\gamma$ the order $D$ of $\chi^l$
is at least $n^\gamma/l$. Use the dyadic integer bound of
[I4.21, §2](../docs/research/2026-12-11-powerful-units.md)
for $|l\tau|\le1$. On $(H,2H]$ the number of units satisfying
the arc condition of radius $\Delta$ is
$O(H(\Delta+1/D)+B)$. Choose
$2b_0<\eta'<\gamma$ and $u'=\lfloor\log_n B\rfloor+3$.
If half the primes have angle at most
$\Delta/u'$ in magnitude for $\Delta=n^{-\eta'}$,
their $u'$-fold products give at least
$n^{u'-2b_0+o(1)}$ integers in the arc. Yet the dyadic
bound gives only $O(n^{u'}(n^{-\eta'}+l n^{-\gamma}) +B u'L)$ integers. This contradiction gives the requisite
half-band count and hence (1), decreasing $\delta$ below
$\lambda-2\eta'$ if necessary.

### I4.38 Splitting off the small orders

**Plain statement:** In addition require every prime of $B$
to be at most $cLM$ with fixed $0<c<1/(2\log2)$. Fix
$0<\nu<\lambda$. To the main band $\mathcal P$ add all
primes in $(.6n,.9n]$, taking the union without repetitions.
One can discard $o(n/L)$ primes from this union so that,
for $G=(\mathbb Z/B)^\times$ and the subgroup $H$ generated
by the remaining $p^{e_p}$, the following hold.

1. Every nonprincipal character of $H$ detects at least
   $n^{1-\nu/2}$ retained blocks.
2. Every character of $Q=G/H$ has order less than a fixed
   $k$. There is a set of $O((1+\log B)^2)$ primes
   $n^{2\alpha}<p\le n$ outside the retained set,
   for some fixed $\alpha>0$, such that
   the products of subsets of their blocks give **every**
   element of $Q$.

**Proof idea:** Delete the few detected blocks whenever a
character is almost trivial on the retained primes. Each
deletion reduces the subgroup by at least a factor of two.
Large orders cannot be lost because the two bands detect
them robustly. Smaller primes supply generators for the
remaining short quotient.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.prune_band`](../lean/drafts/BandPruning.lean) — The total cost of discarding primes at successive subgroup reductions.

**Proof.** All primes in the union are units eventually.
Whenever a nonprincipal character of the current generated
subgroup detects fewer than $n^{1-\nu/2}$ blocks, discard
those blocks. Each such step puts the subgroup inside a
proper kernel. There are at most $\log_2 B$ steps, so the
total discarded is $o(n/L)$. The surviving part of the
main band still satisfies I4.37.

Choose $2b_0<\gamma<\lambda/2$. Any character of $G$
trivial on $H$ must have order below $n^\gamma$ by (1)
at zero. By [I4.22, §3](../docs/research/2026-12-11-powerful-units.md)
each character of order between a sufficiently large fixed
$k$ and $n^\gamma$ (exclusive at the top) has
$|1-\chi(p)|$ bounded below on $\gg n/L$ of the original
terminal primes. Use a slightly larger positive log budget
coefficient than $b_0$, still below $\gamma/2$. Thus some
such prime with $e_p=1$ would remain, excluding all these
orders as well.

By character duality every element of $Q$ has order below
$k$ too. Indeed a character faithful on its cyclic subgroup
extends to $Q$ by adjoining generators as in I4.26.
Now every nonprincipal character of $Q$ lifts to one of $G$
of the same bounded order. By the bounded-order supply
in [I4.31](I4-phase-bounds.md) at zero it detects at least
$n^\alpha/4$ primes above $n^{2\alpha}$ for a sufficiently
small fixed $\alpha>0$. Use its parameters with the
slightly enlarged budget and any admissible frequency
constant. The order cutoff in I4.31 can be increased to
the same fixed $k$ by the bounded-order argument there.
All the detected primes are outside the retained set.
Apply I4.36 in $Q$ to this complement above $n^{2\alpha}$.
This proves the second assertion.

### I4.39 A mixed local law for sparse changes

**Plain statement:** With the hypotheses and retained primes
of I4.38, give each retained prime a direction $\epsilon_p=\pm1$,
constant on the retained main band of size $m$. Put
$K=n^\lambda/L^2$. Independently include each retained prime
with probability $K/m$ on the main band and $n^{\nu-1}$ off it.
For the included primes set

$$
W=\prod p^{\epsilon_p e_p}\bmod B,\qquad
 S=2\sum\epsilon_p e_p\log p .
$$

Uniformly for $g\in H$ and intervals $(s,s+h)$ with
$e^{-aH_1}\le h\le1$ we have

$$
\frac{|H|\sigma}{h}\Pr(W=g,\ s<S<s+h)
 =\frac{e^{-(s-\mu)^2/(2\sigma^2)}}{\sqrt{2\pi}}+o(1), \tag{2}
$$

where $\mu=\mathbb E S$, $|\mu|\sim 2lKL$ and
$\sigma=\sqrt{\operatorname{Var} S}\sim2l\sqrt K L$.
Open or closed endpoints work. At bounded standardized
centers there are $\exp((1+o(1))K\log(m/K))$ choices using
at most $n^\nu$ primes off the main band. Each such choice
uses $(1+o(1))K$ primes on it.

**Proof idea:** The main band supplies the variance and
separates high frequencies. The top primes rule out the
remaining characters of intermediate order, even at the
smaller inclusion probability. The retained subgroup was
chosen so every character of small order is detected many
times. The omitted large subsets cost less probability
than the small interval we need.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.mixed_decay`](../lean/drafts/MixedDecay.lean) — The same estimate with different probabilities on the two bands.

**Proof.** Off the main band the primes are terminal with
$e_p=1$. They contribute $O(n^\nu)$ to the mean in absolute
value and $O(n^\nu L)$ to the variance. The main band gives
the stated equivalents since $\log p=L+O(1)$ and $K/m=o(1)$.
Let $T=\exp(a'H_1)$ with $a<a'<A_\lambda(b_0)$.
For a character of $H$, take any extension $\chi$ to $G$.
In $\mathbb E[\chi(W)e^{i\tau S}]$ a prime included with
probability $\beta_p$ contributes the factor

$$
1-\beta_p+\beta_p(\chi(p)^{e_p}p^{2i\tau e_p})^{\epsilon_p}.
$$

Its magnitude is at most
$\exp(-\beta_p(1-\beta_p)D_p(\tau)/2)$, where
$D_p(\tau)=|1-\chi(p)^{e_p}p^{2i\tau e_p}|^2$.
In particular signs can vary freely in this estimate.

For $n^{-\delta}\le|\tau|\le T$, (1) with $a'$ gives
total magnitude at most $\exp(-n^{c_1})$ for some $c_1>0$
since $K/m\gg n^{\lambda-1}/L$. We may decrease $\delta$
in the count of I4.37 so $\delta<\lambda/2$. For smaller
frequencies and a nonprincipal character of $H$, distinguish
three cases using the **extension's** order.

- At order at least $n^\gamma$, the same main-band estimate
  applies.
- At orders $k$ through $n^\gamma$ exclusive, the terminal
  supply used in I4.38 still has $\gg n/L$ members after
  deletion. Their phase changes from $\tau=0$ are $o(1)$.
  Each $\beta_p$ is at least $n^{\nu-1}$ eventually.
- At order below $k$ every detected phase at zero is
  separated from one by a fixed amount. By I4.38 there are
  at least $n^{1-\nu/2}$ such terms. Their extra phase
  angles are $O(n^{-\delta}L)$.

Thus for the nonprincipal terms the same type of exponential
bound holds throughout $[-T,T]$, decreasing $c_1$ if needed.
For the principal character take the trivial extension.
At $|\tau|\le n^{-\delta}$ all added angles are small, so
the product magnitude is bounded by
$\exp(-c_2\tau^2\sigma^2)$, $c_2>0$. At fixed $v=\tau\sigma$
the centered transform converges to $e^{-v^2/2}$.
The centered third absolute moment sum is $O(KL^3)$,
and $\sigma n^{-\delta}\to\infty$. The Taylor expansion
and smoothing of [I4.26](I4-product-sums.md) now apply.
In detail, convolve intervals enlarged and shortened by
$h/L$ at each end with a smooth probability density supported
on $[-h/L,h/L]$ scaled from a fixed function. After character
orthogonality, inversion and normalization, the tail above
$T$ costs $O_r(\sigma BT(L/(hT))^r)=o(1)$ by choosing
$r$ with $r(a'-a)>a'$. Nonprincipal and high-frequency
terms below $T$ cost $O(\sigma BT e^{-n^{c_1}})=o(1)$.
On the remaining range substitute $v=\tau\sigma$ and use
the Gaussian bound. Since $h/\sigma\to0$, the normalized
interval transforms after translation tend to one. This
proves (2), uniformly in the translation.

If $Z$ counts the off-band choices then
$\mathbb E e^Z\le\exp((e-1)\mathbb E Z)$ with
$\mathbb E Z=O(n^\nu/L)$ by independence. Therefore
$\Pr(Z>n^\nu)\le e^{-n^\nu/2}$ eventually. At bounded
standardized centers (2) gives mass at least
$\exp(-O(H_1))$, so the same asymptotic mass remains.
These choices have main-band size $(1+o(1))K$ from the
interval constraint, constant main direction and
$n^\nu L=o(KL)$. Each has negative log probability
$(1+o(1))K\log(m/K)$: the off-band part costs
$O(n^\nu L)$ and the main-band exclusions cost $O(K)$.
Since $\log(m/K)\to\infty$ and $H_1=o(K)$, the count
follows.
