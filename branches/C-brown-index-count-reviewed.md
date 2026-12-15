# Counting Brown indices by weighted prime-power assignments

All logarithms in this note are natural. A Brown index is a positive integer
`n` such that `n! + 1` is a square. Write

$$
B(X)=\operatorname{card}\lbrace1\le n\le X:n!+1=m^2\text{ for some }m\in\mathbb Z\rbrace.
$$

The original written deduction passed independent AI review.
No abc hypothesis, GRH hypothesis, announced theorem, or finite search beyond
the calculations explicitly recorded in the research handoff is used.
The Lean references below identify the proofs of the counting theorem and its arithmetic ingredients.

The input was the owner's *Counting Brown indices* brief, sections 3–4,
read on 2026-12-10. Neither of the draft counting notes nor the four named
analytic Lean modules exists at the selected base
`1b9187c444631a7887f18b80a284ffe490832830`. The reconstruction here is new to
this branch; it does not silently import the unavailable checkpoint.

## The result and its scope

For integers `N >= 64` and `H >= 0` satisfying

$$
H\le\frac{N}{10\log(2N)},
$$

the closed interval `[N,N+H]` contains at most `4 log N` Brown indices.
Consequently

$$
\boxed{B(X)\ll (1+\log X)^3\qquad(X\ge1).}
$$

The estimate controls how many indices can occur. It supplies no upper bound
for an individual solution index and does not prove finiteness.

### C5.20 Signed prime-power agreement identities

Plain statement: Fix an integer `N >= 4`, put `T=N!/4`, and take distinct
Brown indices `i,j >= N`. For either signed root `x` of `x(x+1)=i!/4` and
either signed root `y` of `y(y+1)=j!/4`, partition the full prime powers in
`T` according to whether they divide the root or its successor. The product
`U` of the assignments on which the two rows agree is exactly
`gcd(T,x-y)`; the complementary product `V` is exactly `gcd(T,x+y+1)`.
Both differences are nonzero. Here gcd is nonnegative, including for signed
integer arguments.

Proof idea: Each full prime power lies in exactly one of two coprime
consecutive integers. Agreement makes the difference zero modulo that
prime power; disagreement makes it `+1` or `-1` modulo that prime power.

**Proof.** Choose the positive square root `m_i` of `i!+1` and put
`a_i=(m_i-1)/2`. This is an integer, since `i!` is divisible by four, and

$$
a_i(a_i+1)=i!/4.
$$

Both `a_i` and `-a_i-1` solve the same quadratic equation. For every prime
`p|T`, put `q_p=p^{v_p(T)}`. Since `T|i!/4` and `gcd(x,x+1)=1`, precisely
one of `q_p|x` and `q_p|x+1` holds. Record it by `s_i(p)=+1` or `-1`.
For a pair of rows, agreement gives `q_p|(x-y)`, whereas disagreement
gives `x-y` congruent to `+1` or `-1` modulo `q_p`. These facts prove

$$
U=\prod_{s_i(p)=s_j(p)}q_p=\gcd(T,x-y).
$$

The complementary calculation proves

$$
V=\prod_{s_i(p)\ne s_j(p)}q_p=\gcd(T,x+y+1),\qquad UV=T.
$$

If `x=y`, or if `x=-y-1`, their quadratic products are equal, so `i!=j!`.
Factorial is strictly increasing on indices at least two; this contradicts
`i!=j` as indices. Thus both integer arguments in the displayed gcds are
nonzero and `U<=|x-y|`, `V<=|x+y+1|`.

The lower endpoint is essential: encoding indices below `N` against `N!/4`
is not justified. A symmetric window must first be reanchored at its lower
endpoint. For the same index with its two opposite roots, `x+y+1=0`; the
gcd identity still holds but the corresponding positive magnitude bound
cannot be used. This note always chooses one row per distinct index.

**Independent squared-gcd calculation.** For `i<j`, set `R=j!/i!>1`.
For any signed roots `u,v` at these indices,

$$
v(v+1)=R u(u+1),\qquad Ru-v=v^2-Ru^2.
$$

It follows that `gcd(u,v)^2` divides `Ru-v`. This integer is nonzero:
if `v=Ru`, the quadratic equation gives `R(R-1)u^2=0`, impossible since
`u(u+1)>0` and `R>1`.

For each of the four intersections of two assignment partitions, replace
`x` by either `x` or `-x-1`, and likewise for `y`, to put that intersection
on the root side. Its product `c` then divides both chosen roots, so

$$
c^2\mid Ru-v,\qquad
c^2\le R|u|+|v|.
$$

This checks all four sign combinations. The direct product identity for
`U` is the more efficient bound for the counting proof.

**Lean:** [`Brocard.Analytic.signed_agreements`](../lean/Brocard/Analytic/SignedAgreements.lean) first identifies both gcds for any positive modulus dividing both consecutive products. Strict factorial growth rules out zero arguments at distinct indices.

### C5.21 Weighted sign packing with an aligned coordinate

Plain statement: Let `K` sign rows have nonnegative coordinate weights
totalling `M`, and suppose one coordinate of weight `w` has the same sign
in every row. If each distinct pair has weighted inner product at most
`E<w`, then either `K=0` or

$$
K\le\frac{M-E}{w-E}=1+\frac{M-w}{w-E}.
\tag{1}
$$

Proof idea: Expand the squared norm of the sum of the rows after scaling
coordinate `p` by the square root of its weight. The common coordinate
contributes `K^2 w`; diagonal terms total `KM`; off-diagonal terms total
at most `K(K-1)E`.

**Proof.** Set `z_i(p)=sqrt(w_p)s_i(p)`. The coordinate in question gives

$$
K^2w\le\Big\Vert\sum_i z_i\Big\Vert^2
 =KM+\sum_{i\ne j}\langle z_i,z_j\rangle
 \le KM+K(K-1)E.
\tag{2}
$$

For `K>0`, divide by `K` and rearrange to obtain (1); the divisor `w-E`
is positive. For `K=0` the assertion is immediate, without division.

There is a parity refinement when the rows really are signs. If `K` is
odd, every other coordinate sum has square at least one. For odd `K>=3`,
(2) therefore strengthens to `K<=(M-w)/(w-E)`. For even `K`, (1) is sharp
at the level of this scalar information: take equally weighted columns
over all balanced sign columns. This refinement is not needed below.

**Lean:** [`Brocard.Analytic.SignPacking.parity_bound`](../lean/Brocard/Analytic/WeightedSignPackingEnergy.lean) proves the energy and parity bounds from the signs themselves, including the empty and singleton cases.

### C5.22 Uniform Brown count in a closed short interval

Plain statement: For integers `N>=64`, `H>=0` with
`H<=N/(10 log(2N))`, at most `4 log N` Brown indices lie in `[N,N+H]`.

Proof idea: Orient each quadratic root so the entire base power of two
lies on its root side. Common assignments divide a nonzero root difference.
Their logarithmic mass bounds pairwise inner products; the aligned
dyadic coordinate supplies a positive packing margin of at least `N/4`.

**Proof.** Fix, for this entire closed window,

$$
T=N!/4,\quad M=\log T,\quad D=H\log(2N),\quad
E=D+4\log2,\quad w_p=v_p(T)\log p.
$$

Choose `x_i` from `a_i,-a_i-1` so that `q_2|x_i`. This is possible and
unique because the two consecutive factors are coprime. Thus every
dyadic sign is `+1`. Each signed representative obeys

$$
|x_i|\le\sqrt{i!/4}+1\le2\sqrt{i!/4}.
$$

Since `H<=N` and `i<=N+H`,

$$
\frac{i!}{N!}\le(2N)^H=e^D,
\qquad |x_i-x_j|\le4\sqrt{Te^D}.
$$

C5.20 and `x_i!=x_j` give the required bound with its stated constant:

$$
\begin{aligned}
\sum_{p|T}w_p s_i(p)s_j(p)
 &=2\log U-M\\
 &\le2\log|x_i-x_j|-M\\
 &\le D+4\log2=E.
\end{aligned}
\tag{3}
$$

The size estimate covers negative representatives. Using `x_i<=sqrt(i!/4)`
without absolute values would not establish (3).

Legendre's formula, with `s_2(N)` the binary digit sum, gives

$$
w_2=(N-s_2(N)-2)\log2.
$$

Here is a uniform elementary check of the numerical margin. Keeping only
the first three terms of Legendre's sum and using `log2>2/3`,

$$
\begin{aligned}
w_2&\ge\left(\frac{7N}{8}-5\right)\log2\\
&\ge\frac{7N}{12}-\frac{10}{3}\ge\frac N2
\qquad(N\ge64).
\end{aligned}
$$

Also, `log2<1` and the window hypothesis imply

$$
E\le N/10+4\log2<N/10+4\le N/4.
$$

Thus `w_2-E>=N/4>0`. If the count `K` is positive, C5.21 gives

$$
K\le\frac{M-E}{w_2-E}\le\frac{4M}{N}\le4\log N.
$$

For `K=0` the conclusion holds directly. No step assumes that the window
contains two solutions, or any solution at all. Identical sign words need
not be ruled out in advance: (3) would itself exclude them when `E<M`.
At smaller anchors sign words can coincide; at `N=5`, the positive roots
`5` and `35` for indices `5` and `7` have the same word modulo `30`.

**Lean:** [`Brocard.Analytic.closed_factor_window`](../lean/Brocard/Analytic/ClosedFactorWindow.lean) counts the filtered closed interval directly. It also proves the same bound when the input consists of indices with arbitrary signed factor roots.

### C5.23 Global cubic-logarithm bound

Plain statement: Unconditionally, `B(X)=O((1+log X)^3)` for real `X>=1`.
For `X>=64`, an explicit bound is

$$
B(X)\le63+
\sum_{r=6}^{\lfloor\log_2X\rfloor}
\left(40((r+1)\log2)^2+4(r+1)\log2\right).
\tag{4}
$$

Proof idea: Cover each dyadic interval by consecutive disjoint integer
blocks, each satisfying C5.22 with its own lower endpoint. There are
`O(log N)` blocks per dyadic interval and `O(log N)` solutions per block.

**Proof with actual blocks.** For `A=2^r`, `r>=6`, put

$$
h_A=\left\lfloor\frac{A}{10\log(2A)}\right\rfloor,
\qquad J_A=\left\lceil\frac{A}{h_A+1}\right\rceil.
$$

For `j=0,...,J_A-1`, take the integer block

$$
[N_j,N_j+H_j],\quad N_j=A+j(h_A+1),\quad
H_j=\min(h_A,2A-1-N_j).
$$

These blocks are nonempty, disjoint, and cover all integers in `[A,2A)`.
The last block is explicitly shortened, so there is neither a missing
endpoint nor a double count. The function `t/log(2t)` is increasing for
`t>=64`; hence

$$
0\le H_j\le h_A\le\frac{A}{10\log(2A)}
\le\frac{N_j}{10\log(2N_j)}.
$$

Every block therefore contains at most `4 log N_j<=4 log(2A)` Brown
indices. Since `h_A+1>A/(10 log(2A))`,

$$
J_A\le\frac{A}{h_A+1}+1<10\log(2A)+1.
$$

The count on `[A,2A)` is bounded by
`40(log(2A))^2+4 log(2A)`. The integers below 64 contribute at most 63.
Sum over `r=6,...,floor(log_2 X)`; using a whole last dyadic interval can
only increase the upper bound. This proves (4), and summing squares of
`r+1` proves the stated cubic logarithm. For `1<=X<64`, the trivial bound
is absorbed in the same big-O statement.

**Lean:** [`Brocard.Analytic.explicit_dyadic_sum`](../lean/Brocard/Analytic/ExplicitDyadicSum.lean) checks (4), beginning with 63 terms below 64 and including the last slab at an exact power of two. The same file gives coefficients 20 and 2 in place of 40 and 4 by using the tighter local count.

## Relation to published counting and to finiteness

C5.1 cites Bui, Pratt and Zaharescu, *Power savings for counting solutions
to polynomial-factorial equations*, Adv. Math. 422 (2023), 109021,
[DOI](https://doi.org/10.1016/j.aim.2023.109021), Theorem 1.1 and Remark 1.4.
Their fixed-polynomial result gives the verified published Brown benchmark
`O_epsilon(X^(12 sqrt(2)-16+epsilon))`. The argument here uses a different
counting mechanism and is a branch deduction, not an attribution to that
paper or a priority claim.

The weighted argument is also a direct prime-power larger-sieve argument.
Gallagher, [*A larger sieve*, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1),
assigns weight `log p` to each selected modulus `p^j`. To recover the
weight `v_p(T) log p`, use all levels through `v_p(T)` or the direct
coprime-prime-power divisibility proof above. Counting only one level
while multiplying its Gallagher weight by the exponent is not a stated
application of that theorem.

The strongest obstruction remaining is already visible at `K=1`: (2)
then reduces to `w_2<=M`, which is always true. An isolated large solution
is entirely consistent with this argument. The abstract infinite set
`{2^k:k>=1}` has only `O(log X)` members below `X` and is compatible with
the order of these local bounds. No closure operation is known that turns
one Brown solution into enough further solutions to violate the count.
Finiteness would require an additional eventual obstruction for a single
index, a last-index bound, or a proven amplification implication of that
kind. Ordinary integer abc supplies conditional finiteness in the
project, but is not used in any claim of this note.

The fixed-polynomial extension and its bad-prime obstruction are developed
separately in `C-polynomial-factorial-count-reviewed.md`.
