# Choosing blocks for reconstruction

The [modular method](B-support-reconstruction.md) uses a product $V$
of selected blocks and an upper bound $Z$ on the part assigned to
one neighbor. Its precision depends on $V/Z^2$. Suppose all we
know about that neighbor is an upper bound $K$ on the number of
selected primes it contains. The following optimization allows
**any subset** of the selected blocks in $V$. It treats all
placements of at most $K$ of them as possible, without imposing
balance or adjacency. Logarithms are natural.

### B8.114 The best guarantee from a count

**Plain statement:** Give $L$ blocks weights $w_1\ge\cdots\ge w_L>0$,
where $w_i$ is the logarithm of the block. For a subset with product
$V$ let $Z$ be the product of its $K$ heaviest blocks, or all if
fewer, with $0\le K\le L$. With $T(s)=\sum_{i>s}w_i$,

$$
\max_V \log(V/Z^2)
 =\max\bigl(\lbrace0\rbrace\cup
   \lbrace2T(s+K)-T(s):0\le s\le L-K\rbrace\bigr).
$$

**Proof idea:** At most $K$ chosen weights count negatively. Fix the
last negatively charged index when $K>0$ and at least $K$ blocks
are chosen. The preceding $K-1$ charges cost least if chosen
immediately before it. All blocks after this index contribute
positively.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.best_tail_at_cut`](../lean/drafts/OptimalTail.lean) — The optimal charged and uncharged weights at a fixed cut.

**Proof.** The empty product gives zero. For $K=0$ use all blocks.
A nonempty selection of at most $K$ has negative value. For a
selection of at least $K>0$ let $j$ be the index of its $K$-th
heaviest member, breaking ties by index. All missing terms after
$j$ can be added with positive sign. The absolute cost of the first
$K$ members is at least the sum of the $K$ consecutive weights
ending at $j$. Choosing exactly this final segment, from $j-K+1$
to $L$, attains the resulting bound with $s=j-K$.

### B8.115 Weights in order of size

**Plain statement:** In $N=n!/4$ take the full prime powers
$p^{e_p}$ selected by fixed residue and valuation cells as in
[B8.81](B-valuation-support.md), with positive fraction $\rho$
and constant $\kappa$ from JVR (6.1). For a positive integer
budget $K$ and a scale $y$ satisfying

$$
n^\eta\le y=o(n),\qquad K\sim \rho y/\log y
 \quad(0<\eta<1\ \text{fixed}),
$$

the ordered weights in B8.114 satisfy, uniformly for $s/K$ in
any compact subinterval of $(0,\infty)$,

$$
T(s)/n=\rho\log(n/y)+\kappa-\rho\log(s/K)+o(1). \tag{1}
$$

**Proof idea:** The weight above a prime cutoff is known to
secondary order. A short final band argument extends it to the
remaining sublinear cutoffs above the earlier upper endpoint. Conversion to prime
counts gives the location of a given rank. The slight difference
between sorting by prime and by block size costs $o(n)$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.sorting_loss`](../lean/drafts/SupportRankOrder.lean) — Transferring the ranking between two uniformly close weight functions. Prime asymptotics are separate.

**Proof.** Denote by $W(x)$ the weight of selected primes above
$x$, divided by $n$. For fixed $t>0$,

$$
W(ty)=\rho\log(n/y)+\kappa-\rho\log t+o(1).
$$

Use B8.81 with exponent $\eta/2$ whenever its upper cutoff permits.
Above that cutoff put $J=\lfloor n/(ty)\rfloor\to\infty$ and take
the complete bands $1\le k<J$ in
[JVR (6.15)](../docs/research/web-joint-valuation-residue-support.md).
The range there includes $J$. The errors still sum to $o(1)$,
the remaining partial band costs $O(1/J)+o(1)$ by the full band
estimate and the main sum is $\rho\log J+\kappa+o(1)$ by (6.1).

For every prime the normalized weight differs from
$\log p/(p-1)$ by $O(\log n/n)$, by summing the floor errors
in the factorial valuation and its geometric tail. The change at
two also fits. Hence on $ay<p\le by$ for fixed $0<a<b$, it is
$(1+o(1))(\log y/y)/(p/y)$ uniformly. Subdivide $[a,b]$ into
finitely many intervals. On each interval $(u,v]$ the normalized
mass tends to $\rho\log(v/u)$, and multiplying by the two endpoint
values $u,v$ bounds the scaled count in the limit. Refining the
partition therefore gives $\rho(b-a)$ for the limiting count
times $\log y/y$. The contribution below $ay$ to that scaled
count has limsup at most $a$ by the prime number theorem, as used
in JVR (6.5). Letting $a$ decrease to zero puts the selected prime
of rank $\lfloor tK\rfloor$ at $(t+o(1))y$. In particular every
fixed multiple of $K$ is available eventually.

Using this rank instead of $ty$ in $W$ costs $o(1)$ by squeezing
between fixed nearby multiples of $y$. Finally $\log p/(p-1)$
decreases with $p$. On any $s=O(K)$ blocks the total normalized
approximation error is $O(K\log n/n)=o(1)$. Comparing the two
maximizing sums, the $s$ smallest primes and the $s$ heaviest
blocks therefore differ in total weight by $o(n)$. This proves
(1) for fixed ratios with rounding. A finite mesh and monotonicity
of both tails give the asserted uniformity.

### B8.116 Optimal loss in the logarithm

**Plain statement:** Under B8.115 the best value of
$\log(V/Z^2)/n$ over all subsets is

$$
\rho\log(n/y)+\kappa-\rho\log4+o(1). \tag{2}
$$

Omitting the $K$ heaviest blocks and taking the rest attains
this up to $o(1)$. Every final segment within $o(1)$ of the
normalized optimum omits $(1+o(1))K$ blocks.

**Proof idea:** Omitting too few blocks makes the largest possible
loss expensive. Omitting too many shrinks the product itself.
Between those extremes the constant to maximize is the logarithm
of $t/(1+t)^2$ up to a fixed positive factor and a constant.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.log_tail_loss`](../lean/drafts/OptimalLogLoss.lean) — The scalar logarithmic maximum and its equality case.

**Proof.** Write $C=\rho\log(n/y)+\kappa$, which tends to
infinity. At $s=K$ the final segment in B8.114 gives
$C-\rho\log4+o(1)$ after normalization, using (1) twice.
For $0\le s\le K/10$ we have

$$
2T(s+K)-T(s)\le2T(K)-T(\lfloor K/10\rfloor).
$$

After division by $n$ the right side is $C-\rho\log10+o(1)$.
For $s\ge5K$ use $2T(s+K)-T(s)\le T(5K)$, giving at most
$C-\rho\log5+o(1)$. A final segment shorter than $K$ has
nonpositive value as well. In the remaining compact range (1)
gives, uniformly at $t=s/K$,

$$
(2T(s+K)-T(s))/n=C+\rho\log(t/(1+t)^2)+o(1).
$$

The continuous term has its unique maximum at one since
$(1+t)^2-4t=(1-t)^2$. This proves (2) and the assertion about
near equality. The maximum concerns the guarantee against arbitrary
placements, including ones with impossible neighbor sizes.

### B8.117 A digit measuring the split

**Plain statement:** At $N=h(h+1)$ with $h\ge1$, take any $V>1$
dividing $N$, put $U=N/V$ and use the digit $A$ and columns of
[B8.111](B-middle-convergent.md) at $j=\max\lbrace i:q_i^2<V\rbrace$.
Then

$$
\log\frac{\gcd(V,h+1)}{\gcd(V,h)}
   =(-1)^{j+1}\log(A/2+d/z),\qquad
 V/z^2\le A\le2V/z^2.
$$

For $U>V$ the least period after the integer
part is at most $4+2\log z/\log\varphi$, with
$\varphi=(1+\sqrt5)/2$.

**Proof idea:** The smaller part of $V$ is the retained denominator.
The adjacent determinant tells which neighbor contains the larger
part. Growth of the denominators bounds how early the large digit
must occur.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.digit_ratio`](../lean/drafts/SupportDigit.lean) — Both signed measurements and the two digit bounds given the split.
- [`Brocard.Draft.Support.period_bound`](../lean/drafts/SupportDigit.lean) — The length bound from a live denominator and the word length of B8.113.

**Proof.** With the orientation of B8.109 the larger part $q$
of $V$ divides $E$, and
$\sigma=E-D=ad-bz=(-1)^{j+1}$ by the recurrence.
Now $V/z^2=q/z=A/2+d/z$ and $0\le d\le z$, $A\ge2$.
This gives both assertions about the digit. The denominators
satisfy $q_i\ge\varphi^{i-1}$ for $i\ge0$, by induction from
$q_0=1$, $q_1\ge1$ and $\varphi^2=\varphi+1$.
Use $q_j=z$ and [B8.113](B-central-period.md).

The formula is a signed measurement. For $V_1,V_2>1$ with $V_1 V_2\mid N$ the
measurements for $V_1,V_2$ add to the one for their product,
even with common primes, since each prime of $N$ divides only
one neighbor. Coprimality suffices for
additivity of the logarithmic ratio. Adjacency gives its expression
in terms of the digits.

### B8.118 Reconstruction with a moving budget

**Plain statement:** In B8.115 suppose a Brown neighbor has at
most $K$ selected primes. Omit the $K$ heaviest selected blocks
and let $V$ be the product of the rest, with $Z$ as in B8.114.
For all sufficiently large such indices, write $M=V/Z^2$ and
$R=\lfloor\sqrt N\rfloor+1$. The digit $A$ in B8.117 satisfies

$$
\frac{\log A}{n}\ge\frac{\log M}{n}
 =\rho\log(n/y)+\kappa-\rho\log4+o(1),
$$

and depth $k=\max\lbrace1,\lfloor\log(2R)/\log M\rfloor\rbrace$
suffices for the modular method.

**Proof idea:** The count bounds the smaller denominator before
its primes are known. This forces a large digit. In the modular
method each additional lift gains a factor $V/Z^2$. The exact
depth test compares integer powers.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.precision_bound`](../lean/drafts/SupportPrecision.lean) — Integer comparison of the two precision inequalities.
- [`Brocard.Draft.Support.unique_at_depth`](../lean/drafts/SupportPrecision.lean) — Uniqueness after choosing the depth. The asymptotic choice is in the text.

**Proof.** By B8.115–116,
$\log V/n=\rho\log(n/y)+\kappa+o(1)$,
$\log Z/n=\rho\log2+o(1)$ and $M\to\infty$. The part
of $V$ on the sparse side is at most $Z<\sqrt V$, hence is
the retained $z$ by B8.109. This gives $A\ge V/z^2\ge M$
by B8.117. The numerator satisfies $a=Ez/V\le RZ/V$
since $E$ is one of the neighbors. If $\lfloor RZ/V\rfloor=0$
there is no such split. Otherwise use that integer as bound in
[B8.99](B-support-reconstruction.md). Indeed

$$
M^{k+1}>2R\quad\Longrightarrow\quad
 V^k>2(RZ/V)Z^{2k+1}.
$$

All blocks are whole prime powers so the required unitary and
coprimality conditions hold. Equivalently take the first $k\ge1$
with $V^{k+1}>2RZ^{2k+2}$. A power of two within a factor
two above $R$ can replace it with a corresponding change in
the integer test. There is no speed claim.

Every prescribed $o(n/\log n)$ budget is covered, for every
fixed nonempty selector. Increase the budget if necessary to
$K\ge\lceil n^{2/3}\rceil$, still $o(n/\log n)$, and take
$y=K\log K/\rho$. Then $y=o(n)$, $\log y\sim\log K$
and B8.115 applies. No majority of the cells is needed.

### B8.119 The boundary at fixed depth

**Plain statement:** Fix an integer $k\ge1$ with
$b=1-1/(2\rho(k+1))>0$ and write

$$
C_k=\frac{\rho}{4b}
 \exp\left(\frac{\kappa+1/(2(k+1))}{\rho}\right).
$$

If a Brown neighbor contains at most $K$ selected primes and
$\limsup K\log n/n^b<C_k$, then depth $k$ suffices eventually
with a suitable subset, allowing a larger budget. If $\liminf K\log n/n^b>C_k$
then for all sufficiently large $n$, every subset fails
$M^{k+1}>2R$ in the count model of B8.114.

**Proof idea:** At the boundary the leading logarithms cancel.
The constant in the best remaining logarithm decides the test.
Monotonicity in the budget handles strict one-sided limits.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.threshold_margin`](../lean/drafts/SupportThreshold.lean) — The sign of the limiting scalar margin, with loss factor four.

**Proof.** First use $K\sim c n^b/\log n$ with $c>0$.
Take $y=(bc/\rho)n^b$. The best $\log M/n$ is

$$
\frac{\log n}{2(k+1)}+\kappa-\rho\log(4bc/\rho)+o(1)
$$

by B8.116. By comparison of $\sum_{j=1}^n\log j$ with
its integral, $\log(2R)/n=(\log n-1)/2+o(1)$.
The difference after multiplying the first display of this proof
by $k+1$ is $(k+1)\rho\log(C_k/c)+o(1)$. For a limsup
strictly below $C_k$ enlarge the budget to the integer part
of such an envelope with intermediate $c$. For a liminf strictly
above, decrease it that way. Increasing the budget cannot improve
the guarantee for any subset, with $Z=V$ once the budget covers
that subset. The equality case is undecided. Failure of this
sufficient test rules out neither reconstruction by other information
nor a Brown index.
