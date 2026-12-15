# Independent weighted-sign packing and global counting report

## Scope and provenance

This is an independent derivation from the mathematical inputs supplied to the
packing investigator. It uses no existing packing proof or referee verdict. The
repository orientation was read with `git show` at the verified baseline
`1b9187c444631a7887f18b80a284ffe490832830`: `AGENTS.md`, the opening of `README.md`,
and the opening of `ai/DIGEST.md`. The owner-level workspace instruction files
were reported absent. No existing repository source or claim record was edited.

The finite evidence is in `packing-check.py` and `packing-check-results.json`.
Packing checks use exact rational arithmetic and synthetic sign matrices. They
do not use factorial values or known Brocard solutions. Decimal arithmetic is
used only for numerical diagnostics of the integer block constructions. The
proofs below, not those diagnostics, establish the statements for all parameters.

All logarithms below are natural. Write `a = log 2` when convenient. A *window*
is the inclusive integer interval `[N,N+H]`, so its cardinality is `H+1`.

## 1. The sharp universal packing inequality

Let the coordinate weights be `w_j >= 0`, with total

$$
M=\sum_jw_j.
$$

Let there be `K >= 0` sign rows `sigma_i in {-1,+1}^d`. One coordinate, say
coordinate zero, has weight `w` and the same sign in every row. Suppose every
distinct pair satisfies

$$
\langle\sigma_i,\sigma_k\rangle_w
=\sum_jw_j\sigma_{ij}\sigma_{kj}\le E<w.
$$

Put `T=M-w >= 0` and `delta=w-E > 0`. Then the division-free inequality valid
also for empty and singleton families is

$$
\boxed{\quad
 K(K-1)(M-E)\le4\left\lfloor\frac{K^2}{4}\right\rfloor(M-w).
 \quad} \tag{1}
$$

For positive `K`, the usual Gram-matrix estimate is

$$
\boxed{\quad K\le\frac{M-E}{w-E}.\quad} \tag{2}
$$

The signs give a parity refinement of (2):

$$
\begin{array}{ll}
K\ge2\text{ even}: &(K-1)\delta\le T,\\
K\ge3\text{ odd}: &K\delta\le T.
\end{array} \tag{3}
$$

Consequently the best universal integer cap using only `M,w,E` is

$$
\boxed{\quad
 K\le \max\left\lbrace1,
 2\left\lfloor\frac{M-E}{2(w-E)}\right\rfloor\right\rbrace.
 \quad} \tag{4}
$$

"Best universal" here allows the number of other coordinates and their
nonnegative weights to vary. If all individual weights or a dimension are fixed,
additional constraints can give a smaller answer.

### Proof by summing all rows

For each coordinate let `S_j=sum_i sigma_ij`. Direct expansion gives

$$
\sum_jw_jS_j^2
=KM+2\sum_{i<k}\langle\sigma_i,\sigma_k\rangle_w
\le KM+K(K-1)E. \tag{5}
$$

The aligned coordinate contributes `K^2 w`. Every other `S_j` has the parity of
`K`, so `S_j^2 >= 0` for even `K` and `S_j^2 >= 1` for odd `K`. Hence

$$
K^2w+(K\bmod2)(M-w)\le KM+K(K-1)E. \tag{6}
$$

Dropping the parity term and dividing by positive `K delta` proves (2) for
`K>=1`. Keeping it proves (3): for odd `K`, subtract and factor the result as

$$
(K-1)\lbrace K(w-E)-(M-w)\rbrace\le0.
$$

Division by `K-1` is valid only for `K>=2`; this is why the singleton case must
not be subjected to the odd-row inequality. Rearranging (6), using
`K^2-(K mod 2)=4 floor(K^2/4)`, proves (1) directly for every `K>=0`.

To deduce (4), put `r=T/delta`. An even `K` is at most `r+1`. If an odd `K>=3`
is admissible, then `K<=r`, so the next even integer `K+1` is at most `r+1`.
Thus a universal maximum above one can always be taken even, giving (4).

### Equivalent weighted-distance proof

For a pair of rows let `d_ik` be the total weight of coordinates where the signs
disagree. The pairwise assumption gives

$$
d_{ik}\ge(M-E)/2.
$$

The aligned coordinate contributes no distance. At any other coordinate with
`b` positive signs, exactly `b(K-b)<=floor(K^2/4)` unordered pairs disagree.
Summing over coordinates and pairs therefore gives

$$
\binom K2\frac{M-E}{2}
\le\sum_{i<k}d_{ik}
\le\left\lfloor\frac{K^2}{4}\right\rfloor(M-w),
$$

which is (1). This second derivation is independent of the sum-of-rows identity.

### Sharpness and equality constructions

For any `K>=2`, make one residual coordinate for every subset of the row labels
of size `floor(K/2)`. Give these coordinates equal weights totaling `T`. In a
coordinate indexed by a subset, assign `+1` on that subset and `-1` elsewhere.
Add the aligned coordinate of weight `w`.

Permutation symmetry makes all off-diagonal inner products equal. Every
residual column sums to zero for even `K`, and to `-1` for odd `K`. It follows
either by counting or by (5) that their common full inner product is

$$
\begin{cases}
w-T/(K-1),&K\text{ even},\\
w-T/K,&K\text{ odd}.
\end{cases} \tag{7}
$$

Thus (3) is sufficient as well as necessary when the other weights may vary.
For any `M>=w>=0` and `E<w`, construction (7) at the even size in (4) attains the
universal cap whenever that cap exceeds one. A single row attains the cap one.

Examples:

| K | M | w | E | Equality |
|---:|---:|---:|---:|---|
| 2 | 2 | 1 | 0 | Ordinary bound and sign bound |
| 4 | 4 | 1 | 0 | Ordinary bound and sign bound |
| 6 | 6 | 1 | 0 | Ordinary bound and sign bound |
| 3 | 4 | 1 | 0 | Odd parity bound; ordinary bound permits four |
| 5 | 6 | 1 | 0 | Odd parity bound; ordinary bound permits six |
| 4 | 5/2 | 1 | 1/2 | Positive error; both bounds attained |
| 4 | 7 | 1 | -1 | Negative error; both bounds attained |

For `M=5,w=1,E=0`, (2) allows five but (4) permits only four. Four rows are
attained with `T=4` and pairwise inner product `-1/3`. This demonstrates an actual
integer improvement, not merely an equality-case observation.

### Edge cases and limitations

* `K=0`: (1) is `0<=0`; do not divide by `K`.
* `K=1`: the pairwise condition is vacuous. The odd-row inequality in (3) does
  not apply. Formula (4) explicitly retains the singleton.
* `T=0`: all positive weight is aligned, so at most one row is possible when
  `E<w`.
* Zero coordinate weights cause no difficulty.
* Only an upper bound on off-diagonal inner products is required. No absolute
  value bound is needed in this packing step.
* The strict condition `E<w` is essential. At `E=w`, balanced constructions with
  fixed positive `T` exist at every even size; there is no dimension-independent
  finite cap.
* Duplicated rows are automatically impossible in an admissible family with
  two or more rows, since their inner product would be `M>=w>E`.
* Aligning a coordinate by independently flipping whole rows can change the
  pairwise upper bound. This proof assumes that both alignment and the stated
  correlation bound hold for the resulting rows.

## 2. Consequence of the proposed explicit Brown-window estimates

Assume each integer window `[N,N+H]`, where

$$
N\ge64,\qquad 0\le H\le\frac{N}{10\log(2N)},
$$

has sign rows with the hypotheses above and parameters

$$
M=\log(N!/4),\quad
w=(N-s_2(N)-2)\log2,\quad
E=H\log(2N)+4\log2.
$$

The proposed numerical estimates hold for every such integer `N,H`:

$$
M\le N\log N,\qquad w\ge N/2,\qquad E\le N/4. \tag{8}
$$

For the middle estimate, `s_2(N)<=log_2 N+1` gives

$$
w\ge N\log2-\log N-3\log2.
$$

The difference between this lower bound and `N/2` is increasing for `N>=64`,
and its value at 64 is `55 log2-32>0`; the elementary inequality `log2>2/3`
already suffices for both statements. For the error estimate,

$$
E\le N/10+4\log2\le N/4
$$

at `N>=64`. Finally `log(N!/4)<=N logN` follows by bounding every factorial
factor by `N`.

For a nonempty window family, (2) and (8) imply

$$
K\le\frac{N\log N-E}{N/2-E}
\le\frac{N\log N-N/4}{N/4}
=4\log N-1. \tag{9}
$$

The second inequality follows because the fraction is increasing in `E<N/2`.
The same numerical conclusion holds trivially for an empty family. Including
parity gives the optional integer refinement

$$
K\le2\left\lfloor2\log N-\tfrac12\right\rfloor. \tag{10}
$$

One can always also cap `K` by the window cardinality `H+1`. This elementary
cap matters for the small windows near the starting threshold.

## 3. Actual dyadic blocks, including the final block

Let `x=floor X>=64`, `J=floor(log_2 x)`, and let `B(x)` count the indices in
question up to `x`. Partition the integer range into dyadic shells

$$
I_j=[2^j,\min(2^{j+1}-1,x)]\cap\mathbb Z,
\qquad 6\le j\le J.
$$

For each shell put

$$
Y_j=2^j,\quad
h_j=\left\lfloor\frac{Y_j}{10\log(2Y_j)}\right\rfloor,\quad
\ell_j=h_j+1,
$$

and let `q_j=|I_j|`, `r_j=ceil(q_j/ell_j)`. Its actual blocks, numbered
`0<=k<r_j`, are

$$
\left[Y_j+k\ell_j,
\min\lbrace Y_j+(k+1)\ell_j-1,\thinspace2^{j+1}-1,\thinspace x\rbrace\right]\cap\mathbb Z. \tag{11}
$$

Every block is nonempty. Consecutive blocks and shells meet without a gap or
overlap. The last block of each shell may be shorter than `ell_j`; its actual
`H` is its right endpoint minus its left endpoint, so `0<=H<=h_j`. In
particular a last block with a single index has `H=0` and is valid.

The function `t/log(2t)` is increasing for `t>=64`. Therefore any block start
`N>=Y_j` satisfies

$$
H\le h_j\le\frac{Y_j}{10\log(2Y_j)}
\le\frac{N}{10\log(2N)}.
$$

Thus every block is covered by (9). Moreover

$$
r_j\le\frac{q_j}{\ell_j}+1
\le\frac{Y_j}{\ell_j}+1
<10\log(2Y_j)+1,
$$

and every block start lies below `2Y_j`. A completely explicit bound is

$$
B(x)\le B(63)+
\sum_{j=6}^{J}r_j\thinspace[4(j+1)\log2-1]. \tag{12}
$$

Using the integer cap (10) and each block's cardinality can tighten this finite
sum. For a simple closed form, replace the bracket by `4(j+1)log2` and use the
bound on `r_j` to obtain

$$
\begin{split}
B(x)\le B(63)
&+40(\log2)^2\left[
\frac{(J+1)(J+2)(2J+3)}6-91\right]\\
&+4\log2\left[\frac{(J+1)(J+2)}2-21\right].
\end{split} \tag{13}
$$

This is `O((log X)^3)`, with a leading coefficient
`40/(3 log2)` after expressing it in natural logarithms. The incomplete last
dyadic shell and its incomplete last block are both explicitly covered by
(11); neither needs padding past `x` or assuming a full window of solutions.

## 4. A more efficient explicit adaptive summation

The following gives a smaller simple finite bound. Set `N_0=64` and recursively

$$
h_i=\left\lfloor\frac{N_i}{10\log(2N_i)}\right\rfloor,
\qquad N_{i+1}=N_i+h_i+1.
$$

Let `r` be the last index with `N_r<=x`. Use the full inclusive blocks
`[N_i,N_{i+1}-1]` for `i<r`, and the final truncated block `[N_r,x]`. Its actual
`H=x-N_r` is between zero and `h_r`, so (9) still applies.

Define `F(t)=log^3(2t)` and `L=log(2N_i)`. Since

$$
\frac{N_{i+1}-N_i}{N_i}\ge\frac1{10L},
$$

and `log(1+u)>=u-u^2/2` for `u>=0`,

$$
\begin{split}
F(N_{i+1})-F(N_i)
&\ge3L^2\log\left(1+\frac1{10L}\right)\\
&\ge\frac3{10}L-\frac3{200}.
\end{split}
$$

Multiplying by `40/3` gives at least `4L-1/5`, which exceeds the local cap
`4 logN_i-1`. Thus the full blocks telescope. The final block contributes at
most `4 log x-1`, giving

$$
\boxed{\quad
B(X)\le B(63)+\frac{40}{3}
 \lbrace\log^3(2X)-\log^3(128)\rbrace
 +4\log X-1,\qquad X\ge64.
\quad} \tag{14}
$$

Here `B(X)=B(floor X)`. For a bound that uses no finite solution enumeration,
one may simply replace `B(63)` by 63 for positive indices. This report does not
use any enumeration of Brown indices below 64.

## 5. Optimizing the leading asymptotic constant

This subsection uses the wider arithmetic window input separately supplied by
the parent investigator:

> For every integer `N>=64` and `0<=H<=N`, the constructed sign rows obey
> `E <= H log(2N)+4 log2`, with the same `M` and aligned `w` as above.

That wider range is necessary to choose the optimal block length below. It is
not a consequence of the restricted-window statement in Section 2. The packing
argument itself requires only `E<w`; for the block lengths below this holds for
all sufficiently large `N`.

Fix any constant `0<theta<a=log2`, and, past a fixed sufficiently large initial
index, use adaptive blocks with

$$
h(N)=\left\lfloor\frac{\theta N}{\log N}\right\rfloor,
\qquad N'=N+h(N)+1. \tag{15}
$$

These have `h(N)<=N`. Put `L=logN`. Elementary integral bounds for the factorial
and `s_2(N)=O(logN)` give

$$
M=NL-N+O(L),\qquad w=aN+O(L).
$$

For (15) the permitted error is

$$
E=h(N)\log(2N)+4a=\theta N+O_\theta(N/L).
$$

Therefore (2) yields the uniform local bound

$$
K(N)\le\frac{L}{a-\theta}+O_\theta(1). \tag{16}
$$

The integer rounding contributes only `O(1)` to the block length. In particular

$$
\log N'-\log N=\frac\theta L+O_\theta(L^{-2}),
$$

so

$$
(\log N')^3-(\log N)^3=3\theta L+O_\theta(1), \tag{17}
$$

and

$$
(\log N')^2-(\log N)^2=2\theta+O_\theta(L^{-1}). \tag{18}
$$

Equation (18) proves that there are `O_theta((log X)^2)` full blocks. Combining
(16) and (17), summing, and charging `O_theta(log X)` for the last partial block
therefore proves

$$
\boxed{\quad
B(X)\le\frac{1}{3\theta(a-\theta)}(\log X)^3
+O_\theta((\log X)^2).
\quad} \tag{19}
$$

The quadratic `theta(a-theta)` has maximum `a^2/4` at `theta=a/2`. Consequently
the optimized consequence of the wider window lemma is

$$
\boxed{\quad
B(X)\le\frac{4}{3(\log2)^2}(\log X)^3
+O((\log X)^2)
=\left(2.77515864134\ldots+o(1)\right)(\log X)^3.
\quad} \tag{20}
$$

This is a rigorous summation with slowly varying integer blocks. It does not
assume that a formal infinitesimal density calculation is itself a proof. The
first `N` for which the denominator is positive and the constants hidden in the
error terms are fixed once `theta` is fixed. The finitely many preceding indices
are absorbed in the error term.

If only the restricted window range in Section 2 is used, the analogous
asymptotic calculation with `h(N)=floor(N/(10 log(2N)))` gives

$$
B(X)\le\frac1{3(1/10)(\log2-1/10)}(\log X)^3+O((\log X)^2),
$$

whose leading coefficient is `5.61974066906...`. It is smaller than the explicit
coarse coefficient `40/3` because it retains the true leading aligned weight
`(log2)N` instead of replacing it by `N/2`.

The optimality assertion here concerns optimizing the parameter `theta` in
this packing and block argument. It does not assert that the actual Brown
count has this order of growth or that a different arithmetic input cannot
improve the bound.

## 6. Reproducible finite evidence and interpretation

Run from any directory:

```bash
python3 /workspace/scratch/ab24ff1f659c/packing-check.py > /workspace/scratch/ab24ff1f659c/packing-check-results.json
```

The exact packing checks cover all subsets of all sign rows with zero through
three residual coordinates, for every positive coordinate weight in `{1,2,3}`.
There are 2,634 admissible families and 5,268 tested error choices. The program
checks both the norm identity and the distance/parity inequality, not merely the
final numerical cap. It also checks:

* Equality constructions for every `K=2,...,10`.
* Sharp cap attainment at 171 rational parameter triples, including zero tail
  mass, zero aligned weight, positive errors, and negative errors.
* Five explicit empty/singleton cases.
* Balanced examples illustrating why `E=w` permits arbitrarily large families.
* Complete coverage, admissible window widths, and final truncation for both
  adaptive and dyadic constructions at endpoints 64, 65, 66, 127, 128, 1,000,
  1,000,000, and 1,000,000,000,000.

The adaptive endpoint 64 consists of the singleton last block `[64,64]` with
`H=0`; endpoint 65 has the full block `[64,65]`; endpoint 66 has a second
singleton block. These directly exercise the otherwise easily omitted final
block case. At `X=10^12` the adaptive last block is
`[998961871450,1000000000000]`: its actual `H=1038128550` is below its allowed
full-window `H=3527017969`.

These conclusions use no `abc` hypothesis. They are elementary consequences of
the stated arithmetic sign-window input. Establishing that input for Brown
solutions belongs to the separate arithmetic investigation. A bound
`B(X)=O((log X)^3)` proves sparsity, but permits infinitely many indices and does
not classify all solutions or give a largest possible index.
