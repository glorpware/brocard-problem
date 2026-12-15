# Counting Brown indices by factorial prime-power assignments

## Scope and provenance

Let `log` denote the natural logarithm and let

$$
B(X)=\operatorname{card}\lbrace n\in\mathbb Z_{>0}:n\le X,\ n!+1=m^2\text{ for some }m\in\mathbb Z\rbrace.
$$

This investigation starts at the GitHub-verified default-branch commit
`1b9187c444631a7887f18b80a284ffe490832830`. The checkpoint
`9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495` named in the supplied research brief
was unavailable from GitHub and the inspected authorized checkouts. The proposed
Brown and polynomial counting notes and four named Lean modules were absent at
the selected base. The supplied brief is the attributed source of the Brown
packing proposal; this note reconstructs it rather than representing an absent
draft as a verified repository theorem. See the provenance and verification
record in `docs/research/brown-packing-handoff.md`.

C6.1–C6.4 received independent AI review. C6.9 records finite checks.
See [the review](../docs/reviews/brown-count-hostile-review.md) and the
Lean references at the individual claims for the scope of verification.

All results below are unconditional. Neither ordinary abc, the project's
announcement hypotheses, GRH, nor a large finite Brown search is used.
The proof is written mathematics; its review and build status are recorded
separately in the claim register. No claim of publication priority is made.

## The theorem

For real `X >= 1`,

$$
B(X)\ll(1+\log X)^3.
\tag{1}
$$

A refinement of the same argument gives

$$
\limsup_{X\to\infty}\frac{B(X)}{(\log X)^3}
\le \frac{8}{3(\log 2+\tfrac12\log3)^2}.
\tag{2}
$$

The bound concerns the number of indices, not the number of signed roots. It
does not prove unconditional finiteness or classify an individual large index.
For comparison, the published benchmark C5.1 is the bound
`O_{P,s,epsilon}(X^(12 sqrt(2)-16+epsilon))` from Bui, Pratt and Zaharescu,
*Power savings for counting solutions to polynomial-factorial equations*,
Advances in Mathematics 422 (2023), 109021, Theorem 1.1 and Remark 1.4,
DOI <https://doi.org/10.1016/j.aim.2023.109021>. The branch's written proof
and that published result have different verification histories.

### C6.1 Signed prime-power arithmetic

**Plain statement:** Nearby Brown indices give distinct signed integer roots
of `x(x+1)=i!/4`. The complete prime-power blocks of `N!/4` on which two
assignments agree divide their nonzero difference. Choosing the even root
aligns the entire power-of-two block for every row.

**Proof idea:** Coprimality of consecutive integers assigns each full prime
power to exactly one factor. Agreement gives a common congruence, and the
factorial equation proves distinctness.

Fix integers `N >= 4`, `0 <= H <= N`, and put

$$
T=N!/4,\qquad M=\log T,\qquad D=H\log(2N).
$$

For every prime `p | T`, define `q_p=p^{v_p(T)}` and `w_p=log(q_p)`.
Thus the `q_p` are pairwise coprime, their product is `T`, and
`sum_p w_p=M`. All these quantities are fixed for the entire window.

For a Brown index `i` in the closed interval `[N,N+H]`, choose the positive
root `m_i` and put `a_i=(m_i-1)/2`. Since `i >= 4`, the root is odd and

$$
a_i(a_i+1)=i!/4.
$$

Exactly one of `a_i` and `-(a_i+1)` is even. Let `x_i` be that even root.
Both choices satisfy `x_i(x_i+1)=i!/4`, and the entire `q_2` divides `x_i`:
the other consecutive factor is odd. At every prime `p | T`, exactly one
of `x_i` and `x_i+1` is divisible by `q_p`. Define `s_i(p)=+1` in the first
case and `-1` in the second. Then `s_i(2)=+1` for every row.

If `i != j`, equality `x_i=x_j` would imply `i!=j!`. Factorials are
strictly increasing for indices at least 2, so the signed integers are
distinct. There is no need to assume injectivity of the assignment vectors.
Indeed, such vectors can coincide at small indices: at baseline `N=5`,
the positive normalized roots 5 and 35 for indices 5 and 7 have the same
assignments modulo `T=30`.

For a pair of distinct indices let

$$
A_{ij}=\prod_{s_i(p)=s_j(p)}q_p.
$$

At an agreeing coordinate both roots are congruent to 0, or both to -1,
modulo `q_p`. Pairwise coprimality therefore gives

$$
A_{ij}\mid x_i-x_j,\qquad 1\le A_{ij}\le |x_i-x_j|.
\tag{3}
$$

In fact `A_ij=gcd(T,x_i-x_j)`: at a disagreeing prime the difference is
`+1` or `-1` modulo that prime. This argument includes `p=2` without a
loss of one or two powers after the normalization by 4.

Consequently

$$
\sum_{p\mid T}w_p s_i(p)s_j(p)
 =2\log A_{ij}-M
 \le 2\log|x_i-x_j|-M.
\tag{4}
$$

For either signed representative, `|x_i| <= sqrt(i!/4)+1 <= 2sqrt(i!/4)`.
Since `i <= N+H <= 2N`,

$$
i!/4\le T(2N)^H=T e^D.
$$

Thus `|x_i-x_j| <= 4sqrt(T)e^(D/2)`, and (4) gives exactly

$$
\sum_p w_p s_i(p)s_j(p)\le D+4\log2=:E.
\tag{5}
$$

The constant covers negative representatives as well as positive ones. No
heuristic distribution of prime assignments is involved.

#### Independent squared-gcd check

Let `i<j`, `R=j!/i!>1`, and independently choose signed roots `u,v` with
`u(u+1)=i!/4` and `v(v+1)=j!/4`. Then

$$
Ru-v=v^2-Ru^2,
 \qquad \gcd(u,v)^2\mid Ru-v.
\tag{6}
$$

If `Ru=v`, substitution gives `R(R-1)u^2=0`, impossible since `R>1`
and `u(u+1)>0`. Thus the right-hand side of (6) is nonzero, for every
choice of the signs. Replacing `u` by `-u-1` and/or `v` by `-v-1` gives
the same assertion for the four intersections of the two prime-power
partitions. If `Q_ab` is the product of the baseline blocks assigned to
the selected factor on both rows, then

$$
Q_{ab}^2\le |RU-V|\le 4R\sqrt{i!/4},
 \quad
 \log Q_{ab}\le \tfrac14\log(i!/4)+\tfrac12\log R+\log2.
\tag{7}
$$

These are genuine independent intersection restrictions. Summing their
coarse upper bounds gives `2D+4log2`, not the sharper error `D+4log2`.
The latter comes from the agreement-product argument (3)-(5). This
distinction prevents a factor-of-two error in an alternative reconstruction.

**Lean:** [`Brocard.Analytic.signed_window`](../lean/Brocard/Analytic/SignedWindow.lean) checks the assignments and correlations. The same module proves the stronger bound

$$
\left|\sum_p w_p s_i(p)s_j(p)\right| \le H\log(2N)+\log 3
$$

for distinct indices and arbitrary orientations. Put $T_i=i!/4$. The identity

$$
(u-v)^2+(u+v+1)^2=2T_i+2T_j+1
$$

bounds both diagonals. If $i<j$, then $2T_i+1\le T_j$, so either square is at most $3T_j\le3T(2N)^H$. Taking the log of the agreement product gives the upper bound. Reversing one orientation negates the correlation. See `window_correlation_abs`. This refinement is from the AI-written Lean proof and falls outside the earlier manuscript review.

### C6.2 Weighted sign packing

**Plain statement:** Suppose `K` weighted sign vectors have total coordinate
weight `M`, share fixed signs on coordinates of total weight `W`, and all
distinct-row inner products are at most `E<W`. Then, for `K>0`,
`K <= (M-E)/(W-E)`. The empty set satisfies every nonnegative count bound.

**Proof idea:** Expand the squared norm of the sum. The aligned coordinates
give a lower bound `K^2 W`; the diagonal and off-diagonal terms give an
upper bound `K M + K(K-1)E`.

Give row `i` the real vector with coordinates `sqrt(w_p)s_i(p)`. Then

$$
K^2W
 \le \sum_p w_p\left(\sum_i s_i(p)\right)^2
 = KM+\sum_{i\ne j}\sum_p w_p s_i(p)s_j(p)
 \le KM+K(K-1)E.
\tag{8}
$$

When `K>0`, division by `K` and `W-E` yields

$$
K\le\frac{M-E}{W-E}.
\tag{9}
$$

For `K=0`, do not perform either division by `K` or a subsequent
cancellation that presupposes nonemptiness. The proof does not require
the vectors themselves to be distinct; the pairwise hypothesis is what
matters. The method is the weighted binary Plotkin argument. A parity
refinement and exact synthetic sharpness examples are recorded in
`docs/reviews/brown-count-packing.md`.

**Lean:** [`Brocard.Analytic.aligned_sign_packing`](../lean/Brocard/Analytic/AlignedPacking.lean) handles a finite set of aligned coordinates and includes the empty family.

### C6.3 The stated short window and integer blocks

**Plain statement:** For integers `N>=64` and
`0<=H<=N/(10log(2N))`, there are at most `4log N` Brown indices in the
closed interval `[N,N+H]`. A partition into actual integer closed blocks
then gives a cubic logarithmic global bound.

**Proof idea:** The dyadic coordinate has weight at least `N/2`, the error
is at most `N/4`, and `M<=Nlog N`. Every dyadic interval has `O(log N)`
admissible integer blocks, including its last possibly shorter block.

Legendre's formula gives

$$
w_2=(N-s_2(N)-2)\log2.
$$

Using `s_2(N)<=log_2 N+1`,

$$
w_2\ge N\log2-\log N-3\log2\ge N/2\quad(N\ge64).
\tag{10}
$$

For completeness, the last difference at 64 is `55log2-32>0`, and its
derivative for real `N>=64` is `log2-1/2-1/N>0`. The elementary bounds
`2/3<log2<1` suffice for both assertions. Likewise

$$
E\le N/10+4\log2\le N/4,
\quad M=\log(N!/4)\le N\log N.
\tag{11}
$$

Equations (9)-(11), with `W=w_2`, prove `K<=4log N` for `K>0`; for
`K=0` it is immediate. In particular the case `H=0` is included. The
independent packing report also proves a tighter `2log N` bound with
the integer endpoint cases audited separately; the stated `4log N`
version already proves (1).

Here is a completely specified partition. For each integer `j>=6`, set

$$
A=2^j,\quad h=\left\lfloor\frac{A}{10\log(2A)}\right\rfloor,
 \quad L=h+1,\quad U=\min(2A-1,\lfloor X\rfloor).
$$

If `U>=A`, form the disjoint closed blocks

$$
[A+rL,\ \min(A+(r+1)L-1,U)]
\quad
\left(0\le r<\left\lceil\frac{U-A+1}{L}\right\rceil\right).
\tag{12}
$$

Their number is at most `10log(2A)+1`. Their integer diameters are at
most `h`; the function `t/log(2t)` increases for `t>=64`, so each
diameter is admissible for its own left endpoint. Their left endpoints
are below `2A`, so each block has count at most `4log(2A)`. This argument
includes the final short block or singleton and does not double-count
dyadic endpoints. Taking the trivial bound 63 below 64 gives, for
`X>=64` and `t=floor(log_2 X)`,

$$
B(X)\le63+
 40(\log2)^2\sum_{k=7}^{t+1}k^2
 +4\log2\sum_{k=7}^{t+1}k.
\tag{13}
$$

Empty sums are zero; for `1<=X<64` use `B(X)<=floor X`. No published
search interval is needed to justify this explicit bound.

**Lean:** [`Brocard.Analytic.shifted_dyadic_sum`](../lean/Brocard/Analytic/ShiftedDyadicSum.lean) checks (13) with the summation index starting at seven. The same file checks (14) from the packing review.

### C6.4 Optimized cubic logarithmic coefficient

**Plain statement:** The unconditional limsup bound (2) follows by also
partitioning on the sign at 3 and using longer adaptive integer blocks.

**Proof idea:** Each of two classes has aligned weight
`(log2+(log3)/2)N+O(log N)`. Choose a window diameter asymptotic to
half this coefficient times `N/log N`, then telescope the integral
of `(log t)^2/t` over the actual integer blocks.

The arithmetic proof (5) holds for every integer `0<=H<=N`; its
restriction to `N/(10log(2N))` was needed only for (11).
After aligning the dyadic sign, partition the rows by their sign at 3.
Within either class, coordinates 2 and 3 are aligned and have total weight

$$
W_N=w_2+w_3=cN+O(\log N),\qquad
 c=\log2+\tfrac12\log3.
\tag{14}
$$

Indeed, `v_p(N!)=(N-s_p(N))/(p-1)` for each fixed prime `p`.
Also `M<=Nlog N`. Fix any real `0<alpha<c` and take

$$
H_N=\left\lfloor\frac{\alpha N}{\log(2N)}\right\rfloor.
$$

For all sufficiently large `N`, `H_N<=N`, `E<=alpha N+4log2<W_N`,
and (9), applied separately to the two classes, gives the uniform bound

$$
\operatorname{card}\lbrace\text{Brown indices in }[N,N+H_N]\rbrace
 \le\left(\frac{2}{c-\alpha}+o(1)\right)\log N.
\tag{15}
$$

The error here depends on the anchor `N` alone, and tends to zero uniformly
for its window. Empty classes cause no difficulty.

Choose a sufficiently large integer `a_0` and recursively set
`a_(r+1)=a_r+H_(a_r)+1`. These endpoints increase without bound, and
the blocks `[a_r,a_(r+1)-1]` partition all integers from `a_0` onward.
With `F(t)=(log t)^3/3` and `L=H_N+1`, the mean value theorem gives

$$
F(N+L)-F(N)
 =\int_N^{N+L}\frac{(\log u)^2}{u}\thinspace du
 =(\alpha+o(1))\log N.
\tag{16}
$$

Given any positive tolerance, (15)-(16) therefore bound each sufficiently
late block count by `(2/(alpha(c-alpha))+tolerance)` times its increment
of `F`. Summing telescopes. The last block may be shortened at `floor X`;
upper-bound its count by that of the full block. Its full successor endpoint
is `X(1+O(1/log X))`, so replacing `X` by that endpoint changes `F(X)`
by `O(log X)=o((log X)^3)`. The finitely many initial blocks also vanish
after division by `(log X)^3`. Consequently

$$
\limsup_{X\to\infty}\frac{B(X)}{(\log X)^3}
 \le\frac{2}{3\alpha(c-\alpha)}.
$$

Choosing `alpha=c/2` proves (2). This is a constant optimization within
this packing argument, not a claim of an optimal possible counting theorem.

## Strongest objections and remaining obstruction

The tests that matter to the proof are structural:

1. A signed representative may be negative. The absolute-value bound above
   explicitly covers both roots; using only the positive root's height
   would not justify an estimate for the aligned system.
2. The modulus and weights must stay fixed across the whole window.
   Substituting a different factorial into each row's coordinate weights
   would invalidate the common Gram-matrix calculation.
3. Distinct integer representatives are needed before taking a logarithm
   of a difference. They follow from factorial strictness; distinct sign
   patterns need not be assumed.
4. The whole dyadic block lies in the even normalized factor. This fact
   uses `x(x+1)=i!/4`, whose two factors are coprime, and should not be
   replaced by an incorrect two-root assertion for `m^2=1 mod 2^e`.
5. Independent squared-gcd estimates (7) are valid, but their crude sum
   has a larger error than (5). The manuscript uses (3) for the sharp error.
6. Empty classes, singleton windows, floor functions and the final block
   are handled explicitly; no continuity of the solution count is assumed.

An infinite sequence can obey (1), (2), and all the stated local count
bounds. For example, sufficiently late members of `{2^(2^k):k>=1}`
have at most one element in each of these short windows and cumulative
count `O(log log X)`. This example is a logical comparison, not a claim
that any of those indices is Brown.

Finiteness requires additional arithmetic information that rules out
every sufficiently large *individual* index, or a uniform total bound
for `B(X)` independent of `X`. Neither the weighted-packing calculation
nor its polynomial determinant extension supplies that missing step.
In the Pell formulations, divisibility or return to a full conductor is
still weaker than having the exact prescribed coefficient. Nothing in
this counting theorem closes that pointwise obstruction.

## Verification scope

The independent arithmetic and packing reports contain exact finite
stress tests of the generic lemmas. They do not simulate nonexistent
large Brown solutions, and their tested ranges are not enlarged Brown
search bounds. A fresh independent review passed the complete mathematical manuscript before
the written deductions were promoted to `derived`. The review record and
actual commands/results are in the handoff. Evidence-status prose and the
finite-check inventory were integrated after the mathematical review.


### C6.9 Exact finite consistency and failure controls

**Plain statement:** The committed arithmetic, packing, polynomial and fresh
review scripts reproduce the finite input ranges and outputs recorded in
`docs/data/brown-count-validation.json`. The root assignments are checked by
congruence enumeration and CRT, the packing identities by Gram and weighted
Hamming sums, and the polynomial determinant by Bareiss elimination and an
independent Vandermonde product. Invalid hypotheses have explicit failure
controls. These computations do not prove an infinite counting theorem.

**Proof idea:** Retain the exact finite inputs, use mathematically distinct
integer/rational calculations for the same identities, and reproduce each
program from the coordinator environment. The separately written hostile
checker supplies further independent cases. Floating-point values at the
end of that checker illustrate counterexamples and the coefficient only;
the recorded determinant, divisibility and sign-code cases are exact.

See `scripts/brown_count_arithmetic_replay.py`,
`scripts/analysis/brown_packing_synthetic.py`,
`scripts/analysis/brown_polynomial_replay.py`, and
`scripts/analysis/brown_count_hostile_checks.py` for the complete procedures.
