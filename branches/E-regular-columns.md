# Using the exceptional upper primes as well

We continue [E3.76–79](E-cross-residue-rank.md). The letters $P,Q,W,N$
keep their meanings there. This AI argument uses the block calculation
in [§16 of the Selmer manuscript](../docs/research/web-frey-two-selmer-growth.md).
The prime estimate applies to arbitrary balanced coprime splits.
Its interpretation in descent is specific to the Brown case.

Let $T$ be the primes $q\mid b$ with $q\equiv3\bmod4$ and $e_q$ odd,
and $t=|T|$. Call the other odd upper columns of $L$ regular, so these
are precisely $Q_1=\lbrace q\mid b:q\equiv1\bmod4\rbrace$. Write $j$ for the
binary rank of the rectangle $P\times Q_1$.

### E3.80 Adding two independent contributions

**Plain statement:** For the matrix of (16.2), the pairing rank $\rho$
is at least $2j+2\lfloor t/2\rfloor$. The bound remains true if one
includes any additional lower rows or upper columns of $L$ on which the
upper form vanishes against all upper vectors when computing $j$.

**Proof idea:** Retain an invertible cross minor using only regular
columns. Then include the largest even number of exceptional columns.
The additional entries pairing their vectors with the lower vectors
do not spoil invertibility.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.combined_minor`](../lean/drafts/PairingMinor.lean) — The kernel calculation for an invertible cross minor and an invertible exceptional block.

**Proof.** In this order the selected principal matrix is

$$
\begin{pmatrix}0&J&X\cr J^\top&0&0\cr X^\top&0&D\end{pmatrix}
$$

where $J$ is the chosen invertible $j$ by $j$ minor. The even-dimensional
$d=2\lfloor t/2\rfloor$ block $D$ has zero diagonal and ones off it.
It is invertible in characteristic two since the square of the all-ones
matrix is zero in even dimension. Reading the kernel equations in the
order second, third, first forces the three inputs to vanish. The proof
also works with either block empty. The extra columns here may be taken
from the actual coordinate basis outside $T$, including two when $2\mid b$.

### E3.81 The cost of a small exceptional set

**Plain statement:** Fix $0\le\beta<1$. Along balanced coprime splits
with $t\le n^{\beta+o(1)}$, for every fixed $\epsilon>0$ we have eventually

$$
j\ \ge\ n^{(1-\beta)/(3-\beta)-\epsilon}.
$$

**Proof idea:** If few exceptional primes are assigned to $b$, almost
all their high blocks lie on the lower side. Even allowing every
ineligible block in $b$, they and the small exceptional blocks do not
fill half the weight. The missing regular primes give the second dense
interval for the product argument in E3.78.

**Proof.** Measure block weight in units of $W$. Write $c=(1-\beta)/2$
and choose any fixed $0<\delta<c$. By [B8.23](B-modular.md), all primes
$3\bmod4$ with even valuation have weight $1/4+o(1)$ in total, and
two has weight $o(1)$. The exceptional primes on the upper side up to
$n^{\beta+\delta}$ have weight at most $(\beta+\delta)/4+o(1)$.
Those above it have weight $O(n^{-\delta+o(1)})$ by the block
size bound in E3.76. Regular primes up to $n^{c-\delta}$ have weight
at most $(c-\delta)/2+o(1)$. The sum of these budgets is

$$
1/4+(\beta+\delta)/4+(c-\delta)/2+o(1)=1/2-\delta/4+o(1).
$$

Hence $Q_1$ has weight at least $\delta/4+o(1)$ above $n^{c-\delta}$.
Among all primes $3\bmod4$ of odd valuation above $n^{1-\delta}$
the weight is $\delta/4+o(1)$. Only $o(1)$ of this is in $b$
since $1-\delta>\beta+\delta$. Thus $P$ has that much high weight.
These bounds survive removal of $o(1)$ weight.

Choose $0<\tau<c/(1+c)$. We can fix $\delta$ small enough that
$\tau/(1-\delta)+\tau/(c-\delta)<1$. Apply the dyadic extraction of
E3.76 and the product proof of E3.78, now with these lower bounds for
$x,y$. In particular both exceed $\tau$, and the sieve parameter $\lambda>0$
can be fixed with $2\lambda<1-\tau/(1-\delta)-\tau/(c-\delta)$. This gives
$j\gg_\tau n^\tau\log n$ with constants also depending on $\beta$
and the chosen parameters. Since $c/(1+c)=(1-\beta)/(3-\beta)$,
the assertion follows. No limiting distribution of the split is used.

### E3.82 A stronger exponent for the pairing

**Plain statement:** For every fixed $\epsilon>0$ and all sufficiently
large Brown indices the pairing in (16.2) has
$\rho\ge n^{2-\sqrt3-\epsilon}$. Under the descent identification in
FS1 and FS7 the Tate–Shafarevich group of $C_m:y^2=x^3-2mx^2+x$
has an orthogonal elementary
two-primary summand of at least this dimension.

**Proof idea:** The exponent for the regular columns decreases as
more exceptional primes are allowed. The exceptional set already
contributes its size up to one to the pairing rank. Equate those
two exponents, then apply the appropriate estimate at each index.

**Proof.** Set $\beta=2-\sqrt3$, the root in $(0,1)$ of
$\beta=(1-\beta)/(3-\beta)$. If $t>n^\beta$, E3.80 gives
$\rho\ge t-1>n^\beta-1$. Otherwise E3.81 applies with this fixed
$\beta$, and E3.80 gives $\rho\ge2j$. The bounds are uniform on the
two cases for Brown neighbors. In either case the displayed principal
matrix in E3.80 already supplies an even-dimensional nondegenerate
subspace of the required size. Split it off as in E3.79.

This improves the exponent for the pairing. For $L$ itself the
unrestricted conclusion remains E3.78. No upper bound precluding
this summand is known from these arguments.
