# Products of a small fraction of the largest primes

This argument assumes **[Dirichlet GRH, B3.15](B-witness-scales.md)**.
Fix an integer $d\ge1$. Use $A>0.29$ from
[I4.29](I4-terminal-characters.md), take a positive integer multiple
$B$ of $d$ and let $G$ consist of units modulo $B$ that
are one modulo $d$. Put $L=\log n$.
Let $\mathcal P$ consist of the primes in $(n/2,n]$ belonging
to $G$, after any $o(n/L)$ deletions. Onset may depend on
that deletion bound. Write
$m=|\mathcal P|$, $K=n/L^2$. In the range below,
$m\sim n/(2\varphi(d)L)$ by the prime number theorem in fixed
progressions as in [B8.115](B-optimal-cutoff.md).

### I4.35 Simultaneous selection in a residue and a short interval

**Plain statement:** Assume Dirichlet GRH. Select each prime
of $\mathcal P$ independently with probability $\beta=K/m$.
Let $W$ be their product and $S=2\log W$, with mean $\mu$
and standard deviation $\sigma$ for $S$. For $0<h\le1$ and
fixed $a<A/\varphi(d)$ suppose

$$
\log B+\log(1/h)\le a\sqrt n.
$$

Then $\mu\sim2KL$, $\sigma\sim2\sqrt K L$, and uniformly in
$g\in G$ and real $x$,

$$
\frac{|G|\sigma}{h}\Pr(W\equiv g\bmod B,\ x<S<x+h)
 =\frac1{\sqrt{2\pi}}\exp(-(x-\mu)^2/(2\sigma^2))+o(1). \tag{1}
$$

Either endpoint may be included. For bounded $(x-\mu)/\sigma$
the number of such subsets has logarithm asymptotic to
$K\log(m/K)\sim n\log\log n/L^2$.

**Proof idea:** Use the explicit formula on the chosen
progression for nontrivial characters and for high frequencies.
At the other frequencies compare disjoint prime intervals to
exclude a common phase. A Gaussian estimate near zero then
gives both the probability and the number of choices.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.mixed_decay`](../lean/drafts/MixedDecay.lean) — Exponential product estimate given the unit phases.

**Proof.** The mean and variance follow by summing
$2\beta\log p$ and $4\beta(1-\beta)(\log p)^2$.
For a character $\psi$ of $G$, the transform
$\mathbb E[\psi(W)e^{isS}]$ has factors
$1-\beta+\beta\psi(p)p^{2is}$. Thus its magnitude is at most

$$
\exp\left(-\frac{\beta(1-\beta)}2
 \sum_{p\in\mathcal P}|1-\psi(p)p^{2is}|^2\right).
$$

Fix small $\eta>0$ so $a+2\eta<A/\varphi(d)$ and take
$T=h^{-1}e^{\eta\sqrt n}$. Apply I4.30 with $v=2s$ through
$|s|\le T$, using $\log B+\log(2+2T)\le(a+2\eta)\sqrt n$.
Unless $\psi$ is principal and $|s|<1$, the bound is
$\exp(-c_1 K)$ for some fixed $c_1>0$. The factor $|G|T$
for the interval of integration and the characters is
$\exp(O(\sqrt n))$, negligible in comparison.

For the principal character at $1/(4L)\le |s|\le1$, pair
primes from $(.55n,.65n]$ with primes from $(.8n,.9n]$.
Each interval has $\gg_d n/L$ available primes after deletions
and excluding those dividing $B$. The phase differences in
magnitude lie between a fixed positive multiple of $1/L$
and $2\log 2<\pi$. For each pair at least one chord to
one has length $\gg1/L$ by the triangle inequality. This
bounds the product by $\exp(-c_2 K/L^2)$ for some $c_2>0$.
At $|s|\le1/(4L)$ each chord is $\gg |s|L$, giving
$\exp(-c_3 s^2\sigma^2)$. At $s=v/\sigma$ with $v$ fixed,
the centered transform tends to $e^{-v^2/2}$. Indeed the
third absolute moments of the centered summands sum to
$O(KL^3)=o(\sigma^3)$, and the maximum summand divided
by $\sigma$ tends to zero. Expand each factor through
degree two as in [I4.28](I4-tilted-splits.md).

Smooth both endpoints on scale $h/L$ exactly as in
[I4.32](I4-tilted-congruences.md). The normalized tail cost
above $T$ is $O_r(\sigma |G|T(L/(hT))^r)=o(1)$ for a
large enough fixed integer $r$. On the remaining principal
range use $s=v/\sigma$. The smooth interval factors divided
by $h$ converge to one after removal of the translation phase,
since $h/\sigma\to0$. Gaussian inversion proves (1).

In the central range, each admissible subset has size
$(1+o(1))K$ since $2\log p=2L+O(1)$ and
$\sigma=o(\mu)$. Thus the negative logarithm of each subset
probability is $(1+o(1))K\log(m/K)$, uniformly, since
$m\log(1/(1-\beta))=O(K)$. Formula (1) gives negative
logarithm $O(\sqrt n)$ for their total probability. This
is $o(K\log(m/K))$, proving the count.
