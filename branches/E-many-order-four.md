# Many square upper neighbors with large summands of both orders

Use [E3.130](E-both-orders.md) for the related family

$$
C_D(B):y^2=x(x^2-2D(2B^2-1)x+1),\quad D=\pm1,\quad B\ge2.
$$

Write $X_D(B)$ for its two-primary Tate–Shafarevich group over
$\mathbb Q$. All logarithms are natural. This is a construction
with $a=B^2-1$ and $b=B^2$. Its members would yield Brown indices only under the
additional requirement that $4B^2(B^2-1)$ is a factorial.

### E3.133 A quantitative supply of examples

**Plain statement:** Fix $\alpha,\gamma\ge0$ with
$0<\alpha+\gamma<1/2$. Set $L=\log X$, $l=\log L$. For all
large $X$ at least

$$
X^{\thinspace1-3(\alpha+\gamma)/2-o(1)}                            \tag{1}
$$

integers $B\in[X/2,X]$ satisfy $B\equiv1\bmod16$,
$B\equiv4\bmod9$, and have the following property for **both**
signs. There is an orthogonal summand in $X_D(B)$ of the form

$$
(\mathbb Z/2\mathbb Z)^{s_1}\oplus
  (\mathbb Z/4\mathbb Z)^{s_2},\qquad
  s_1\ge\alpha L/l,\qquad s_2\ge\gamma L/l,                 \tag{2}
$$

with the two parts perfect and orthogonal. This is unconditional.

**Proof idea:** Use one invertible prime matrix and divide the
columns according to the desired proportions. Prescribe the three
sets of prime divisors by congruences. A fourth set of divisors
arises from the remaining factor of $B$. For many choices it costs
only a lower-order loss. Vary the row set and control how often
one $B$ can occur.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.many_parameters`](../lean/drafts/ManyParameters.lean) — The multiplicity bound from the powerset of the distinct-prime support.

**Proof.** Put $c=(\alpha+\gamma)/2$ and

$$
r=\left\lceil\alpha L/(2l)\right\rceil,\quad
 j=\left\lceil\gamma L/(2l)+6\sqrt L\right\rceil,\quad k=r+j .
$$

Then $k=(c+o(1))L/l$, $k\log k=(c+o(1))L$. Apply
[E3.131](E-many-minors.md) to get at least $X^{c-o(1)}$ distinct
row sets $P$. For each one choose a **single** nonsingular set of
columns, split as $Q$ of size $j$ and $R$ of size $r$. Let

$$
D_R=\prod_{q\in R}q,\qquad M=144\prod_{p\in P\cup Q}p.
$$

Seek $B=D_R z$ with

$$
B\equiv1\bmod16,\qquad B\equiv4\bmod9,\qquad
 B\equiv1\bmod p\ (p\in P),\qquad
 B\equiv-1\bmod q\ (q\in Q).
$$

All primes in the minor exceed three eventually. These are a
single reduced class for $z$ modulo $M$ since $D_R$ is
coprime to $M$. In particular $32\mid B^2-1$ and
$v_3(B^2-1)=1$. Using $Y$ from E3.131,

$$
D_R M\le144Y^{2k}=X^{4c+o(1)} .
$$

Consequently the interval $X/2\le D_R z\le X$ contains
at least $X^{1-4c-o(1)}$ terms of the progression. Since
$1-4c>0$, [E3.132](E-many-minors.md) with
$\eta=(1-4c)/2$ leaves at least half of them with
$\omega(z)\le6\sqrt L$. Each gives a distinct $B$ for this
$P$. Additional powers of a prime of $R$ in $z$ are harmless.

In E3.130 the ranks are $u=k$ and $r$ since the full matrix
is invertible. The number of additional odd primes of $B$ is
at most $\omega(z)$. Thus $s_1=2r$ and
$s_2=2\max(0,k-r-h)$ there satisfy (2).

Finally each $P$ producing a given $B$ is a subset of the prime
divisors of $B-1$. Even $2^{\omega(B-1)}=X^{o(1)}$ uniformly.
Indeed $w=\omega(B-1)$ implies $(w+1)!\le B-1\le X$, giving
$w=O(L/l)$ by the largest half of the factors. The chosen
columns and split are fixed once $P$ is given. Therefore we
counted at least $X^{c-o(1)}X^{1-4c-o(1)}/X^{o(1)}$ distinct
parameters, as claimed.
