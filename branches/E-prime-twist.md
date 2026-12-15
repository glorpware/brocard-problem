# A single adjustable twisting prime

Use $a,b,N,m$ and the conventions of
[E3.93–94](E-twist-pairing.md). Here $b=a+1$, $a>0$ and
$32\mid N=ab$. No factorial hypothesis is needed initially.
For an odd prime $\ell\nmid N$, consider the curves
$E_\ell,C_\ell$, so $C_\ell$ is the quadratic twist of $C_1$
by $\ell$. We can reduce the number of local restrictions by
choosing the progression of $\ell$.

### E3.98 One linear condition on products

**Plain statement:** Take $\ell\equiv m\bmod8$. On the primes
allowed in E3.93 for $D=\ell$, take positive squarefree products
$d$ subject only to $(d/\ell)=1$. These classes lie in
$\operatorname{Sel} _ {\widehat\phi_\ell}(C_\ell/\mathbb Q)$.
Their pairing is the restriction of (2) of E3.94 plus

$$
\mathbf1_{2\mid a}\thinspace rr^\top,\qquad r_p=[-1/p]
$$

on **all** the chosen coordinates. In particular this extra
matrix is independent of $\ell$ for a fixed set of primes.

**Proof idea:** The prescribed class makes the opposite local
image at two trivial. The pushout symbol there is either trivial
or the full symbol of the two products. The symbol of two odd
units at two separates into their two mod-four characters.
The condition at the twisting prime is a single linear equation.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.twisting_equation`](../lean/drafts/TwistingEquation.lean) — The symbol of the product is one exactly on the kernel of the binary sum of nonsquare indicators.

**Proof.** At odd primes and infinity apply the proofs of
E3.93 and E3.94. They only need the local square at $\ell$,
positivity and the support restriction. To check the opposite
image on $C_\ell$ at two, nonzero valuations of $x$ are even by
the unit leading and trailing coefficients. For $v_2(x)>0$,
remove $\ell^2 x$ and the remaining factor is $1\bmod8$.
For $v_2(x)<0$, remove $x^3$ with the same conclusion.
For a unit $x\not\equiv\ell m\bmod8$, the ratio
$1-\ell^2F/(x-\ell m)^2$ is one modulo eight. The remaining
units satisfy $x\equiv\ell m\equiv1\bmod8$. Every case gives
a square, so orthogonality puts no condition on $d$ at two.

Take a generic point of $E_\ell$ with $[x]=[d]$ over $\mathbb Q_2$.
As in E3.94 put $h=v_2(N)$. If $a$ is even, $\ell\equiv m\equiv1\bmod8$.
For $v_2(x)\le h-3$, $1+\ell a/x$ is square, and otherwise
$x+\ell b$ is square since $b\equiv1\bmod32$ and $8\mid x$.
Thus $[x+\ell a]=[d]$. If $b$ is even, $\ell\equiv m\equiv-1\bmod8$.
For $v_2(x)\le h-3$, $1+\ell b/x$ is square, making $x+\ell a$
square. Otherwise $x+\ell a\equiv1\bmod8$ since $a\equiv-1\bmod32$.
The pushout contribution is therefore $(d,e) _ 2$ for $a$ even
and one for $b$ even. The exponent of $(d,e) _ 2$ is exactly the
form $rr^\top$ by (14.9) of the Selmer paper. Multiplicativity
of $(d/\ell)$ gives the asserted linear condition.

### E3.99 Completing a symmetric matrix over the binary field

**Plain statement:** Let $B$ be a symmetric binary matrix on
two disjoint finite sets of coordinates $I,J$. Only the diagonal
entries on $J$ can vary. Write $r$ for the rank of the **whole
rows** of $I$, $k=|J|$ and $R=r+k$. The largest attainable rank
is $R$. For a completion $M$, restrict the form to

$$
H_M=\lbrace x:x^\top Mx=0\rbrace.
$$

The largest attainable rank there is

- $R$ if the fixed diagonal on $I$ is zero and the completion
  with zero diagonal throughout has rank $R$,
- $R-1$ if $R$ is odd,
- $R-2$ otherwise.

**Proof idea:** A deficient completion has a null vector that
meets a changeable coordinate. Flip just that diagonal bit. This
cuts the kernel by exactly one dimension. For a nonalternating
completion the final hyperplane contains the entire radical,
and parity determines the exact restriction cost.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.flip_rank`](../lean/drafts/DiagonalFlip.lean) — An allowed flip meeting a null vector raises the rank by exactly one.
- [`Brocard.Draft.Frey.complete_diagonal`](../lean/drafts/CompleteDiagonal.lean) — Iteration to the exact minimal kernel of a diagonal completion, before the local hyperplane.
- [`Brocard.Draft.Frey.diagonal_restriction`](../lean/drafts/DiagonalRestriction.lean) — The diagonal functional defines an alternating restriction, with a rank loss of one or two in the nonalternating case.
- [`Brocard.Draft.Frey.exact_diagonal_loss`](../lean/drafts/AlternatingRank.lean) — Parity by induction on a hyperplane, giving the exact loss for each nonalternating completion.
- [`Brocard.Draft.Frey.max_ambient`](../lean/drafts/MaximumDiagonal.lean) — Exact maximum for a family with the prescribed fixed rows and all coordinate flips.
- [`Brocard.Draft.Frey.max_restricted`](../lean/drafts/MaximumDiagonal.lean) — The maximizing restriction and the three cases, given the ambient maximum.
- [`Brocard.Draft.Frey.coordinate_max`](../lean/drafts/CoordinateMaximum.lean) — Instantiation for arbitrary diagonal changes on the J coordinates, with the exact rank of the fixed whole rows.

**Proof.** The $I$-rows span a fixed space of dimension $r$,
so the rank cannot exceed $R$. The kernel supported on $I$
has dimension $|I|-r$, by symmetry. Below rank $R$ the full
kernel has larger dimension. Pick $v$ in it with $v_j=1$ at
some $j\in J$. Then

$$
\ker(M+e_j e_j^\top)=\ker M\cap\lbrace x:x_j=0\rbrace.
$$

Indeed, multiplying the new kernel equation by $v^\top$ gives
$x_j=0$. The reverse inclusion is immediate. The flip raises
rank by one and leaves all the $I$-rows unchanged. Iterate up
to $R$. This works when either set is empty.

Over $\mathbb F_2$ the function $x\mapsto x^\top Mx$ is
linear with coefficient vector the diagonal. Its kernel contains
the radical. Quotient by that radical, leaving a nondegenerate
form of dimension $s=\operatorname{rank} M$. If the diagonal
is zero, the form is alternating and nothing is lost. Otherwise
the image of $H_M$ is a hyperplane whose orthogonal complement
has dimension one. The restricted rank is between $s-2$ and
$s-1$. Since it is alternating its rank is even, as one sees
by successively splitting off pairs with pairing one. To see this
in terms of kernels, for a nonzero alternating form $F$ choose
$x$ with $F(x,-)\ne0$. The hyperplane $U=\ker F(x,-)$ contains
the radical. Its orthogonal complement has dimension one more
than the radical, and $x$ lies in $U\cap U^\perp$ outside
the radical. Hence restriction to $U$ increases nullity by one
and drops rank by two. Induction starting from the zero form
proves the parity statement. Thus a full-rank completion in
the sense $s=R$ gives the asserted values. A smaller ambient rank cannot improve them, since its
restriction also has even rank. For $R=0$ the first case always
applies.

### E3.100 The exact maximum for the prime-twist family

**Plain statement:** Partition the odd primes of $N$ into $I,J$
according as the valuation is even or odd. Start with the matrix
of E3.98 on **all** these primes with every $\theta_p$ set to zero.
Write $r$ for the rank of its $I$-rows, $k=|J|$, $R=r+k$ and
$M_0=8\prod_{p\mid N,\ p\text{ odd}}p$. Among all primes
$\ell\nmid 2N$, $\ell\equiv m\bmod8$, the maximum pairing rank
on the classes of E3.98 is exactly the value of E3.99 with these
sets and this starting matrix. Some such prime
$\ell\ll M_0^{5.18}$ therefore gives an orthogonal elementary
summand of dimension at least $R-2$ in
$\operatorname{Sha}(C_\ell/\mathbb Q)[2^\infty]$.

**Proof idea:** Each prime in $J$ allows either diagonal bit and
all primes of $I$ can be kept by fixing their bits. A prime in
one reduced progression realizes all these choices. The linear
condition at that prime is exactly the vanishing of the diagonal
functional. Removing a prime of $I$ cannot raise the optimum.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.prime_diagonal`](../lean/drafts/PrimeDiagonal.lean) — The diagonal sign in terms of the Legendre symbol at the twisting prime.

**Proof.** For $p\mid a$ the diagonal of (2) of E3.94 is
$[-1/p]+[\ell/p]$, for $p\mid b$ it is $[-1/p]+[\ell/p]$
as well, now coming entirely from $\theta_p$. Thus the
diagonal after E3.98 is $[\ell/p]$ for even $a$ and
$[-1/p]+[\ell/p]$ for even $b$. This is $[p/\ell]$ in both
cases by reciprocity since $\ell\equiv m\bmod8$. Consequently
the condition $(d/\ell)=1$ cuts out exactly $H_M$.

Choose $\theta_p=0$ for all $p\in I$, as required for their
inclusion. Prescribe either bit independently at each $p\in J$.
For every odd prime choose a nonzero residue realizing the required
symbol of $\ell$ or $-\ell$. By the Chinese remainder theorem
these classes and $m\bmod8$ specify a reduced class modulo $M_0$.
By T. Xylouris, *On the least prime in an arithmetic progression
and estimates for the zeros of Dirichlet L-functions*, Acta
Arithmetica 150 (2011), [DOI](https://doi.org/10.4064/aa150-1-4),
[Theorem 1.1, p. 66](https://www.impan.pl/shop/en/publication/transaction/download/product/83078#page=2),
this class contains a prime $\ell\ll M_0^{5.18}$ with absolute
implied constant. The statement was read in the journal article.

This realizes every completion allowed in E3.99. Conversely, if
some $I$-coordinates are absent for a given prime, set $\theta=0$
there while leaving all other bits as they were. The old matrix
and its linear condition are the restrictions to the old support.
So the maximum over the full family already occurs with all primes
allowed. To obtain a summand, take a complement to the radical in
the maximizing restricted space. The restriction to that complement
is nondegenerate and splits off by [E3.96](E-pair-of-signs.md).
This is an exact optimization for the indicated local family. It
does not optimize all of the two-primary group of any twist.

### E3.101 Application to the factorial with fewer prescribed primes

**Plain statement:** Fix $\epsilon>0$. For every sufficiently large
Brown index $n$, put $N=n!/4$ and write $k$ for the number of odd
primes with odd valuation in $N$. Some prime

$$
n<\ell,\qquad
 \log\ell\le(5.18\log2+o(1))n
$$

gives an orthogonal elementary direct summand of
$\operatorname{Sha}(C_\ell/\mathbb Q)[2^\infty]$ of dimension at least

$$
k+n^{1/3-\epsilon},\qquad
 k\sim(\log 2)n/\log n.
$$

In particular this is an auxiliary curve depending on the solution.

**Proof idea:** Use the even-valuation primes on one side as
rows against every prime on the other. The same two-band argument
that gave a one-third exponent provides a large minor. Keep all the
odd valuations and just enough even primes to retain this minor.
The product of primes in these constraints is substantially smaller
than the product of all primes up to $n$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.large_representative`](../lean/drafts/LargeRepresentative.lean) — The residue count ensuring that the selected progression omits all primes through n.

**Proof.** Use the starting matrix of E3.100. For any fixed
$0<\tau<1/3$, the rank of the even-valuation rows is
$\gg_\tau n^\tau\log n$. Indeed in the proof of
[E3.95](E-pair-of-signs.md), replace the primes $1\bmod4$
by the odd primes with even $v_p(N)$. By [B8.23](B-modular.md)
their weight above $n^{1-\delta}$ is again
$\delta/2+o(1)$ in units of $\log N$. The opposite side supplies
at least $\delta+o(1)$ in units of $\log N$ from unrestricted
primes above $n^{1/2-\delta}$. The argument of E3.77–78 works for these two
sets in either order. The off-diagonal rectangle uses exactly
the original symbols or their transposes with one possible
outer product added, which costs at most one in rank.

Take $\max(0,1/3-\epsilon)<\tau<1/3$, and set $h=\lceil n^\tau\rceil$.
Retain an invertible minor of order $h$ from that rectangle.
Choose $I'\subseteq I$ to include just its even-valuation rows
and any even-valuation columns it uses, so $|I'|\le2h$.
On $I'\cup J$ the $I'$-rows still have rank at least $h$.
Apply E3.99 there. We need only prescribe the bits for $I'\cup J$,
and $\ell\bmod8$, to obtain rank at least $k+h-2$ after imposing
the one local equation. We ignore all further eligible primes.
The maximum is now taken just on this support.

The new modulus is $M'=8\prod_{p\in I'\cup J}p$.
By [E3.71](E-selmer-growth.md) in both odd classes modulo four,
$k\sim(\log 2)n/\log n$. Thus
$\log M'\le\log8+(k+2h)\log n\le(\log2+o(1))n$.
For large $n$ take two primes in $(n/2,n]$ by the prime number
theorem. Both are in $J$, and their prescribed signs together
admit more than $n$ different pairs of residues, since each
prime $p$ allows $(p-1)/2$ choices. Hence the required signs
give a reduced class whose least positive representative exceeds
$n$. By the Xylouris bound used in E3.100 this gives a prime
$\ell>n$ with $\ell\ll (M')^{5.18}$. No hidden coincidence
with an omitted prime of $N$ is possible. Splitting off the
nondegenerate space as before proves the assertion since
$h-2\ge n^{1/3-\epsilon}$ eventually.

### E3.103 Smaller primes under Dirichlet GRH

**Plain statement:** Assume [Dirichlet GRH, B3.15](B-witness-scales.md).
At every sufficiently large Brown index the exact maximum in
E3.100 can be realized with
$\log\ell\le(2\log2+o(1))n/\log n$. For the lower bound in
E3.101 with any fixed $\epsilon>0$, it suffices to take
$\log\ell\le(2(\log2)^2+o(1))n/\log n$.
Both bounds still allow $\ell>n$.

**Proof idea:** Prescribe only the signs and the class modulo
eight. Fourier expansion over the independent signs costs a
factor of two per prime in the main term. A smoothed character
bound puts a prime in the required set with this extra hypothesis.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.prescription`](../lean/drafts/PrimePrescription.lean) — A finite sign prescription from uniform product estimates. The hypothesis on character sums is external.

**Proof.** Suppose the signs are prescribed at $s$ odd primes
from $[1,n]$. On the unit group modulo eight times their product,
use the $s$ Legendre symbols and the two independent characters
modulo eight. These detect all $2^{s+2}$ joint values by the
Chinese remainder theorem. Expanding the indicator of the
required signs and class modulo eight on units gives one term
for each product character, with coefficient $\pm2^{-s-2}$.
Only the empty product is principal and its coefficient is
positive. Extend them all by zero off the units.

Take $X=2^{2s+4} n^6$. Apply [I4.29](I4-terminal-characters.md)
with its size parameter $X$ and frequency zero to the primes
in $(X/2,X]$. The modulus has logarithm $O(n)$ by the prime
number theorem and $\log X=O(n)$, so its uniformity requirement
holds. After weighting the indicator by the nonnegative triangle
of I4.29, the main term is $A\sqrt X/2^{s+2}=A n^3$ with
$A>0$. The error is $O(n^2)$ since the absolute coefficients
sum to one. Thus a matching prime exists in the band. In
E3.100 take $s=\pi(n)-1$. In E3.101 we need only
$s=k+O(n^\tau)$ with fixed $\tau<1/3$. Substitution proves
both bounds. This uses no hypothesis about elliptic curve
$L$-functions.
