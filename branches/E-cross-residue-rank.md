# Growth of the cross-residue rank

We address [(19.1) of the Selmer manuscript](../docs/research/web-frey-two-selmer-growth.md).
The rank estimate is a statement about primes and binary matrices.
Only its interpretation in a Tate–Shafarevich group uses descent.
The arguments are AI-written and have no Lean or human verification.

Write $F=n!$, $N=F/4$, $e_p=v_p(N)$, $W=\log N$ for $n\ge8$.
Consider **any** coprime split $ab=N$ such that
$\log a/W,\log b/W\to1/2$. Define two disjoint sets of odd primes

$$
P=\lbrace p\mid a\rbrace,\qquad
 Q=\lbrace q\mid b:q\equiv1\bmod4\text{ or } e_q\text{ odd}\rbrace.
$$

Here and below the sets exclude two. Let $L_0$ have rows $p\in P$,
columns $q\in Q$ and entries $[q/p]=(1-(q/p))/2$ in $\mathbb F_2$,
where $(q/p)$ is the Legendre symbol. For Brown neighbors
$a=(m-1)/2$, $b=(m+1)/2$, this is precisely the odd prime rectangle
of (16.3). Indeed $m\equiv1$ at the lower primes and $m\equiv-1$
at the upper primes. We keep the original matrix $L$ intact and
only use $\operatorname{rank}L\ge\operatorname{rank}L_0$.

### E3.76 Two dense sets of primes

**Plain statement:** For each fixed $0<\eta<1/3$, both $P,Q$ have
positive fractions of $W$ in blocks above $n^{1/3-\eta}$.
At least one has a positive fraction above $n^{1-\eta}$.
Each such tail contains a dyadic interval $(X,2X]$ with
$\gg_\eta X/\log n$ members, where $X$ is at least half the cutoff.

**Proof idea:** A prime is eligible if it is $1\bmod4$ or its
factorial valuation is odd. Three quarters of each fixed logarithmic
band are eligible by [B8.23](B-modular.md). Every eligible block
outside one side has to fit on the other. The block size bound
turns the excess into a dense interval.

**Proof.** In $(n^u,n]$ the eligible mass is
$(3(1-u)/4+o(1))W$. At $u=1/3-\eta$ this exceeds the capacity
of either side by $(3\eta/4+o(1))W$. Thus at least that much
is in **each** set. At $u=1-\eta$ the union has at least
$(3\eta/4+o(1))W$, so one set gets at least half that amount.
Apply this with $\eta/2$ to keep even the bottom interval above
the original cutoff for large $n$. Divide each required tail into $O(\log n)$ dyadic intervals from
the top. One carries $\gg_\eta n$ weight since $W\sim n\log n$.
On it $e_p\log p\le n\log n/(p-1)\ll n\log n/X$, proving the count.
These statements also hold after removing $o(W)$ total block weight
from the two sets. The onsets depend on the balance and removal errors.

### E3.77 From prime products to binary rank

**Plain statement:** Let $P',Q'$ be disjoint finite sets of odd primes.
Take the sets $\mathcal M,\mathcal T$ of products of $k$ distinct
members of $P'$ and $l$ distinct members of $Q'$, respectively,
both nonempty. If their elements are at most $M,T$ respectively,
then the binary rank $r$ of $([q/p]) _ {p\in P',q\in Q'}$ satisfies

$$
2^r\gg_\delta
 \frac{|\mathcal M|\thinspace|\mathcal T|}{(MT)^\delta(M+T)}
 \qquad(\delta>0). \tag{1}
$$

**Proof idea:** The signed row of a product is determined by the
sum of its binary prime rows. Many products must therefore have
exactly the same signs at every column product. A quadratic large
sieve bounds the size of one such family by testing its common signs.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.rank_of_sieve`](../lean/drafts/CrossResidueSieve.lean) — The finite inequality with the sieve estimate as an explicit input.
- [`Brocard.Draft.CrossResidue.prime_product_rank`](../lean/drafts/JacobiProducts.lean) — The Jacobi symbols on products of distinct primes, assuming a restricted second moment.

**Proof.** Choose integer upper bounds $M,T$. For each $d\in\mathcal M$
form the sum in $\mathbb F_2^{Q'}$ of the rows for $p\mid d$.
There are at most $2^r$ sums, so some class $\mathcal D$ has
$|\mathcal D|\ge|\mathcal M|/2^r$. By multiplicativity of the
Jacobi symbol in both inputs,

$$
(t/d)=(-1)^{\sum_{p\mid d,\ q\mid t}[q/p]}
 \quad(t\in\mathcal T,\ d\in\mathcal D).
$$

All these signs are nonzero and for a fixed $t$ they are the same.
Fix $d_0\in\mathcal D$ and take $c_t=(t/d_0)$ on $\mathcal T$
and zero elsewhere. [Heath-Brown, Theorem 1](https://doi.org/10.4064/aa-72-3-235-275)
gives, with stars denoting positive odd squarefree indices,

$$
|\mathcal D|\thinspace|\mathcal T|^2
 \le\sum_{d\le M}^{\ast}\left|\sum_{t\le T}^{\ast}c_t(t/d)\right|^2
 \ll_\delta (MT)^\delta(M+T)|\mathcal T|.
$$

Cancel to obtain (1). The coefficients are allowed to depend on
the chosen class. No independence of residue symbols is assumed.

**Source.** D. R. Heath-Brown, *A mean value estimate for real character
sums*, Acta Arithmetica 72 (1995), 235–275, Theorem 1, p. 237,
[DOI](https://doi.org/10.4064/aa-72-3-235-275). The statement and the
star convention were checked on the journal page. The use of prime
products is related to [U3.18](U-mirror-distribution.md). Here both
sides are amplified, and a binary row class gives exact agreement.

### E3.78 A power lower bound for the full cross block

**Plain statement:** For every fixed $\epsilon>0$, along all such
balanced splits, $\operatorname{rank} _ {\mathbb F_2}L_0\ge n^{1/4-\epsilon}$ eventually. This persists after deleting $o(W)$
weight. In particular (19.1) holds for the full $L$ at hypothetical
Brown indices, without assuming that any exist arbitrarily far out.

**Proof idea:** Choose one dense interval per side, one near exponent
one and the other above exponent $1/3-\eta$. Form squarefree products
with nearly equal upper bounds on the two sides. The cost of requiring
distinct unordered factors is small enough for (1) to give a power
bound. The limiting exponent comes from $1+3=4$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.logarithmic_rank`](../lean/drafts/AmplifiedRank.lean) — The binomial lower bound and both integer rounding costs. The symbols X and Y in this draft are logarithms.
- [`Brocard.Draft.CrossResidue.quarter_power`](../lean/drafts/QuarterPowerRank.lean) — A finite version with exponent 1/4 − ε from explicit prime counts and sieve bounds, including passage to the larger matrix.

**Proof.** Take $0<\tau<1/4$ and $H=n^\tau\log n$.
Choose $\eta>0$ small enough that

$$
\tau\left(\frac1{1/3-\eta}+\frac1{1-\eta}\right)<1.
$$

From E3.76 take intervals $(X,2X]$ for $P'$ and $(Y,2Y]$ for $Q'$,
using the higher tail on whichever side has it. Put
$x=\log(2X)/\log n$, $y=\log(2Y)/\log n$.
In some order $x,y$ are bounded below by $1/3-\eta,1-\eta$.
We may start the dyadic partition at $n$, so both are at most one.
Set

$$
k=\lfloor H/\log(2X)\rfloor,\quad
 l=\lfloor H/\log(2Y)\rfloor,\quad M=T=\lfloor e^H\rfloor.
$$

Both product sets fit these bounds. There are more than $k,l$
available primes respectively since $\min(x,y)>\tau$.
Distinct subsets give distinct products. From
$\binom{D}{k}\ge(D/k)^k$ for $D\ge k$,

$$
\log|\mathcal M|\ge k(\log|P'|-\log k)
 \ge (1-\tau/x-o(1))H,
 \qquad
 \log|\mathcal T|\ge(1-\tau/y-o(1))H.
$$

Indeed $|P'|\gg_\eta n^x/\log n$, $\log k=\tau\log n+O_\eta(1)$,
and rounding costs $O(\log n)=o(H)$. The same bounds hold for $Q'$.
Equation (1) now gives

$$
r\log2\ge(1-\tau/x-\tau/y-2\delta-o(1))H.
$$

Fix $\delta>0$ small enough that the coefficient stays positive
uniformly. Thus $r\gg_\tau n^\tau\log n$. For the stated bound
choose $\max(0,1/4-\epsilon)<\tau<1/4$. The proof uses fixed
parameters throughout. It neither takes $\delta$ to zero with $n$
nor proves an endpoint bound with exponent exactly $1/4$.
For Brown neighbors without deletions the balance error is uniform, giving a single
onset for each $\epsilon$.

**Using the finite draft.** Give the theorem `quarter_power`
the parameter $e=\min(\epsilon/2,1/8)$ in place of its $\epsilon$.
Use $\tau=1/4-e$, $\eta=e/3$, $\delta=e/8$. The two endpoint inputs
are $B=\log(2X)$ and $C=\log(2Y)$ in the notation above.
In either order their lower bounds are $(1-e)\log n/3$ and
$(1-e)\log n$. For $A=(1/4-e/2)\log n$ the required number
$k\exp(B-A)$ is at most $3\exp(B)n^{-e/2}/(1-e)$.
The available $\gg_\eta\exp(B)/\log n$ suffices eventually,
and likewise for $C$. Also $B+C\le2\log n=o(n^\tau)$.
In the sieve extend coefficients by zero and omit nonnegative
outer terms. Its constant on the two product sets is at most
$2C_\delta\exp((1+e/4)H)$, eventually bounded by
$\exp((1+e/2)H)$ as required. The draft's bound $n^\tau$ exceeds
$n^{1/4-\epsilon}$ because $e<\epsilon$.

### E3.79 What the rank forces in descent

**Plain statement:** With the Selmer identification and pairing of
FS1 and FS7, the curve $C_m:y^2=x^3-2mx^2+x$ at a Brown index has
an orthogonal elementary two-primary summand of dimension at least
$2n^{1/4-\epsilon}$ for each fixed $\epsilon>0$ and all sufficiently
large such indices.

**Proof idea:** Pick an invertible square minor of the cross block.
The corresponding lower and upper generators form a nondegenerate
alternating subspace even if the upper block is nonzero. Its image in
the Tate–Shafarevich group splits off by pairing with this finite subspace.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.split_off`](../lean/drafts/PairingSplitting.lean) — Orthogonal decomposition assuming a perfect restriction. Descent and analytic estimates remain external.

**Proof.** In [§16](../docs/research/web-frey-two-selmer-growth.md)
take a rank-size minor $J$ of $L_0$. The selected generators have
matrix $\left(\begin{smallmatrix}0&J\cr J^\top&D'\end{smallmatrix}\right)$.
The top equation of its kernel kills the second coordinate and the
bottom kills the first. The rational-point space is in the radical
of the full form, so the chosen subspace injects into
$\operatorname{Sha}(C_m)[2]$. Every pairing functional on this
finite subspace is represented by a unique member. Subtracting that
member splits off the subspace orthogonally in
$\operatorname{Sha}(C_m)[2^\infty]$, as in FS9. E3.78 gives the dimension.
No finiteness hypothesis on the ambient group is needed.
This yields no contradiction with the abstract possibilities in §19.
The next question is whether one can bound the dimension of this
particular summand from above by an independent arithmetic argument.
