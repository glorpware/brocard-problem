# Weighted sign packing and the global Brown-index count

Date: 2026-12-10. Baseline: `1b9187c444631a7887f18b80a284ffe490832830`.

**Scope and status.** This is a self-contained packing proof, constant audit,
and exact finite verification. It uses no abc hypothesis, announced theorem,
prime-distribution estimate, or classification of Brown indices. The only
arithmetic input to the counting implications is the explicitly stated row
construction below; that input is to be audited separately. The written
argument has not been checked in Lean. No claims database or generated index
is changed by this note. The referenced upstream workspace instruction files
were absent in this environment; repository `AGENTS.md` and the README status
rules were read.

Throughout, `log` denotes the natural logarithm. Let

\[
 B(X)=\#\{n\in\mathbb Z:1\le n\le X,\ n!+1\text{ is a square}\}.
\]

## 1. The exact packing statement

Let finitely many nonnegative coordinate weights have total mass \(M\).
Suppose \(K\ge0\) rows have signs \(\sigma_{ic}\in\{-1,1\}\), and write
\(v_{ic}=\sigma_{ic}\sqrt{w_c}\). One coordinate, of weight \(w>0\), has
the same sign in every row. Assume

\[
 \langle v_i,v_j\rangle\le E<w\qquad(i\ne j).
 \tag{1}
\]

Thus \(\|v_i\|^2=M\) and \(M\ge w\). The same theorem holds if several
coordinates are fixed in every row and \(w\) is their combined weight.

### Proposition 1: the sharp scalar bound

For \(K\ge1\),

\[
 \boxed{K(w-E)\le M-E.}\tag{2}
\]

The binary signs give the additional inequality

\[
 \boxed{K(w-E)\le M-w\quad\text{if }K\ge3\text{ is odd}.}\tag{3}
\]

Consequently, for every \(K\ge0\),

\[
 \boxed{K\le\max\left\{1,
 2\left\lfloor\frac{M-E}{2(w-E)}\right\rfloor\right\}.}\tag{4}
\]

This is the best bound using only \(M,w,E\), with the remaining positive
weights and the number of coordinates unrestricted.

**Proof by Gram sums.** Put \(T=M-w\). Every residual coordinate sum is an
integer of the same parity as \(K\), so

\[
 K^2w+(K\bmod2)T
 \le\left\|\sum_i v_i\right\|^2
 \le KM+K(K-1)E.\tag{5}
\]

For \(K>0\), discarding the parity term and dividing by \(K\) gives (2).
For odd \(K>1\), rearranging (5) and dividing by \(K-1\) gives (3).
Put \(A=(M-E)/(w-E)=1+T/(w-E)\ge1\). An even \(K\) satisfies \(K\le A\).
An odd \(K\ge3\) satisfies \(K+1\le A\). These imply (4). The cases
\(K=0,1\) are explicit exceptions to the division steps, and satisfy (4).
In particular, (3) must not be applied to a singleton.

**Independent weighted-distance proof.** The weighted Hamming distance is
\(d_{ij}=(M-\langle v_i,v_j\rangle)/2\ge(M-E)/2\). A residual coordinate
whose plus sign occurs \(a\) times contributes \(w_ca(K-a)\) to
\(\sum_{i<j}d_{ij}\). Since \(a(K-a)\le\lfloor K^2/4\rfloor\),

\[
 K(K-1)(M-E)\le4\lfloor K^2/4\rfloor(M-w).\tag{6}
\]

For even and odd \(K>1\), this is respectively (2) and (3). This is the
weighted binary Plotkin argument; the proof above does not require an
external coding-theory theorem.

### Sharpness and the precise limitation

For even \(K\ge2\), take a column for every \(K/2\)-element subset of the
rows, with plus signs on that subset and minus signs off it. Give these
\(\binom K{K/2}\) columns equal weights summing to \(T=M-w\), and add the
common coordinate of weight \(w\). Each residual column is balanced, and
each distinct pair has inner product

\[
 w-\frac{T}{K-1}.
\]

This is at most \(E\) exactly when \(K\le A\). Therefore every even
cardinality permitted by (2) is realizable. If the maximum in (4) is one,
a singleton realizes it. This proves sharpness of (4).

For odd \(K\ge3\), instead use all columns with \((K-1)/2\) plus signs.
Every column sum has absolute value one and each distinct pair has inner
product \(w-T/K\). Thus (3) is also sharp as a statement for fixed odd
cardinality. For example \(w=1,E=0,M=4\) admits both a sharp even code of
size four and a sharp odd code of size three. The empty family is permitted.

At equality in the even case, the full Gram matrix has eigenvalues
\(M-E\), with multiplicity \(K-1\), and \(Kw\), with multiplicity one.
It has positive determinant. A determinant contradiction cannot follow
from these scalar hypotheses alone. Extra restrictions on the actual
arithmetic rows or columns would be needed.

## 2. The arithmetic input and the requested finite window

The counting implication uses the following input, with all its
quantifiers retained:

> **Row input.** For each integer \(N\ge64\) and each admissible integer
> \(H\ge0\), the Brown indices in the closed integer interval
> \([N,N+H]\) supply sign rows with a common coordinate at the prime two,
> total weight \(M=\log(N!/4)\), common weight
> \(w_2=(N-s_2(N)-2)\log2\), and pairwise inner products at most
> \(E=H\log(2N)+4\log2\). For the fixed explicit bound below,
> admissibility means \(H\le N/(10\log(2N))\). Sections 4 and 5 explicitly
> require the stronger version of this input for every \(0\le H\le N\).

Here \(s_2(N)\) is the number of ones in the binary expansion of \(N\).
The natural coordinate weights are

\[
 w_2=(v_2(N!)-2)\log2,\qquad
 w_p=v_p(N!)\log p\quad(p\text{ odd},\ p\le N).
\]

Their sum is \(M\), and the binary digit identity
\(v_2(N!)=N-s_2(N)\) follows by summing the geometric contributions of
each binary digit in \(\sum_{j\ge1}\lfloor N/2^j\rfloor\).

### 2.1 Audit of the requested inequalities

Put \(r=\lfloor\log_2N\rfloor\ge6\). Then
\(s_2(N)+2\le r+3\le2^r/5\le N/5\). The middle inequality holds at
\(r=6\) and is preserved when \(r\) increases by one. Therefore

\[
 w_2\ge\frac45N\log2>\frac N2.\tag{7}
\]

Also

\[
 0\le E\le\frac N{10}+4\log2
 <\frac N{10}+4\le\frac{13N}{80}<\frac N4.\tag{8}
\]

Since \(M\le N\log N\), (2) gives

\[
 K\le\frac{M-E}{w_2-E}\le4\log N\quad(K\ge1).\tag{9}
\]

For \(K=0\), (9) holds directly. It is not necessary to divide by zero
or assume a Brown index exists in the interval. These estimates also show
\(E<w_2\), so the packing hypotheses have the required sign.

### 2.2 An improved constant: \(K\le2\log N\)

The integer restriction on \(H\) permits the stronger uniform estimate

\[
 \boxed{w_2-E\ge N/2\quad(N\ge64),}\qquad
 \boxed{K\le2\log N.}\tag{10}
\]

For \(N\ge128\), write \(r=\lfloor\log_2N\rfloor\ge7\). Then
\(s_2(N)+6\le r+7\le7N/64\), since \((r+7)/2^r\) decreases from
\(14/128\). Consequently

\[
 w_2-E\ge(N-s_2(N)-6)\log2-N/10
 \ge\left(\frac{57}{64}\log2-\frac1{10}\right)N>N/2.\tag{11}
\]

All logarithmic comparisons here and below follow, for example, from

\[
 \log2=2\sum_{j\ge0}\frac1{(2j+1)3^{2j+1}}
 >\frac{842}{1215}>0.693.
\]

For \(64\le N\le127\), the increasing function
\(x/\log(2x)\) shows \(H\le2\) throughout and \(H\le1\) for \(N\le96\).
Indeed \(\log(2N)\ge7\log2\),
\(127/(70\log2)<3\), and \(96/(70\log2)<2\).
For \(N=64\), one has \(w_2-E\ge50\log2>32\). In the remaining ranges,
use \(\log(2N)\le8\log2\) and the following elementary digit bounds:

| Integer range | Bound on \(s_2(N)\) | Bound on \(H\) | Lower bound for \(w_2-E\) |
| --- | ---: | ---: | --- |
| 65–75 | 4 | 1 | \((N-18)\log2\) |
| 76–96 | 6 | 1 | \((N-20)\log2\) |
| 97–104 | 5 | 2 | \((N-27)\log2\) |
| 105–127 | 7 | 2 | \((N-29)\log2\) |

In each row, substituting the left endpoint and
\(\log2>842/1215\) gives a value greater than \(N/2\). The comparison
persists as \(N\) increases, since \(\log2>1/2\). This proves (10).
Now apply (2), \(E\ge0\), and \(M\le N\log N\); the empty case remains
immediate. The finite script independently checks the entire 64–127 range
with rational logarithm enclosures. Its smallest ratio
\((w_2-E)/N\), with maximal admissible integer \(H\), occurs at \(N=111\)
and lies between 0.520866811817 and 0.520866811818.

## 3. An explicit global bound with actual closed integer blocks

Let \(X\ge64\), \(t=\lfloor\log_2X\rfloor\), and for each
\(6\le j\le t\) set

\[
 D_j=2^j,\quad U_j=\min(2^{j+1}-1,\lfloor X\rfloor),\quad
 h_j=\left\lfloor\frac{D_j}{10\log(2D_j)}\right\rfloor,\quad L_j=h_j+1,
\]

\[
 q_j=\left\lceil\frac{U_j-D_j+1}{L_j}\right\rceil.
\]

For \(0\le r<q_j\), take the closed integer block

\[
 I_{j,r}=\left[D_j+rL_j,
       \min(D_j+(r+1)L_j-1,U_j)\right].\tag{12}
\]

These blocks are nonempty, disjoint, and cover precisely
\([D_j,U_j]\cap\mathbb Z\). In particular, the final shorter block is
included, even if it is a singleton. Its left endpoint \(N\) is at least
\(D_j\) and its width \(H\) is at most \(h_j\). Monotonicity of
\(x/\log(2x)\) gives

\[
 H\le\frac{D_j}{10\log(2D_j)}\le\frac N{10\log(2N)}.
\]

Furthermore \(L_j>D_j/(10\log(2D_j))\), so

\[
 q_j\le10\log(2D_j)+1.\tag{13}
\]

Each block contains at most \(2\log N\le2\log(2D_j)\) Brown indices by
(10). There are at most 63 positive indices below 64, without using any
finite search. Therefore the explicit bound is

\[
 \boxed{B(X)\le63+
 20(\log2)^2\sum_{k=7}^{t+1}k^2+
 2\log2\sum_{k=7}^{t+1}k.}\tag{14}
\]

Writing \(m=t+1\), the right side is

\[
 63+20(\log2)^2\left(\frac{m(m+1)(2m+1)}6-91\right)
 +2\log2\left(\frac{m(m+1)}2-21\right).\tag{15}
\]

For \(X<64\), the trivial bound \(B(X)\le\lfloor X\rfloor\) suffices
when \(X\ge1\). If an independently verified classification through 63 is
used, the initial 63 in (14)–(15) may be replaced by 3. No such search is
being assumed here.

If only the originally requested \(K\le4\log N\) is retained, replace the
coefficients 20 and 2 in (14) by 40 and 4. Both versions are
\(O((\log X)^3)\). The leading coefficient supplied by (14) is
\(20/(3\log2)\), approximately 9.61797. There is no missing final block or
rounding assumption in this construction.

## 4. Optimizing the asymptotic window constant

**Additional input scope for this section:** the same arithmetic row
construction and the same \(E=H\log(2N)+4\log2\) must hold for every
integer \(0\le H\le N\). This is stronger than the window hypothesis of
Section 2, although it need not be a stronger number-theoretic assumption
if proved by the same elementary arithmetic argument.

Fix \(0<\alpha<\log2\), and take

\[
 h(N)=\left\lfloor\frac{\alpha N}{\log(2N)}\right\rfloor.
\]

For all sufficiently large \(N\), one has \(0\le h(N)\le N\),
\(E\le\alpha N+4\log2\), and

\[
 w_2-E\ge(\log2-\alpha)N-O(\log N)>0.
\]

Thus the count in a full block \([N,N+h(N)]\) satisfies, uniformly as
\(N\to\infty\),

\[
 K\le\left(\frac1{\log2-\alpha}+o(1)\right)\log N.\tag{16}
\]

No Stirling formula is needed for this upper bound: use
\(M\le N\log N\) and \(s_2(N)=O(\log N)\).

Choose a sufficiently large fixed integer \(a_0\), and define actual
successive integer endpoints by

\[
 a_{r+1}=a_r+h(a_r)+1.
\]

The closed blocks \([a_r,a_{r+1}-1]\) are consecutive and disjoint. For a
given \(X\), include every such block whose left endpoint is at most
\(\lfloor X\rfloor\), and truncate the final block at \(\lfloor X\rfloor\).
Its count is no larger than the full-block count in (16).

For \(F(x)=(\log x)^3/3\) and \(L=a_{r+1}-a_r\),

\[
 F(a_r+L)-F(a_r)=\int_{a_r}^{a_r+L}\frac{(\log u)^2}{u}\,du
 =(\alpha+o(1))\log a_r.\tag{17}
\]

To make the estimate explicit enough for summation, note that
\(L/a_r=\alpha/\log(2a_r)+O(1/a_r)=O(1/\log a_r)\). The integrand
throughout the block is \((1+o(1))(\log a_r)^2/a_r\), uniformly for
\(a_r\ge A\) as \(A\to\infty\). Alternatively, the lower bound
\(L(\log a_r)^2/(a_r+L)\) already suffices. For every \(\varepsilon>0\),
choose \(A\) so that (16) has coefficient at most
\(1/(\log2-\alpha)+\varepsilon\) and (17) is at least
\((\alpha-\varepsilon)\log a_r\), with \(\varepsilon<\alpha\).
Sum this comparison and telescope \(F\).

If \(a_R\le X<a_{R+1}\), monotonicity of \(x/\log(2x)\) gives

\[
 a_{R+1}\le X+\frac{\alpha X}{\log(2X)}+1
 =X\bigl(1+O(1/\log X)\bigr).
\]

Thus using the full successor in the telescoping sum changes
\((\log X)^3\) by only \(O(\log X)\). Letting \(X\to\infty\), then
\(\varepsilon\downarrow0\), proves

\[
 \boxed{B(X)\le\left(\frac1{3\alpha(\log2-\alpha)}+o(1)\right)
 (\log X)^3.}\tag{18}
\]

The product \(\alpha(\log2-\alpha)\) is maximal at
\(\alpha=\log2/2\). Hence this one-coordinate argument gives

\[
 \boxed{B(X)\le\left(\frac4{3(\log2)^2}+o(1)\right)(\log X)^3,}
 \tag{19}
\]

with leading coefficient approximately 2.77516. This is an asymptotic
bound, and does not replace the finite threshold and explicit constants
in (14).

## 5. Several primes improve the constant, not this order

After aligning the coordinate at two, partition the rows according to
their sign at three. Within each of the two classes, both coordinates are
fixed. The combined common weight is

\[
 W=w_2+w_3=cN+O(\log N),\qquad
 c=\log2+\frac{\log3}{2}.
\]

Here \(v_3(N!)=N/2+O(\log N)\) follows directly from the floor sum for
the valuation. Applying (2) to each class gives

\[
 K\le\frac{2(M-E)}{W-E}
 \le\left(\frac2{c-\alpha}+o(1)\right)\log N
 \quad(0<\alpha<c).\tag{20}
\]

The empty and singleton classes are included: \(M\ge W>E\) makes the
right side of the individual bound at least one. Under the extended row
input of Section 4, the same adaptive blocks now give

\[
 B(X)\le\left(\frac2{3\alpha(c-\alpha)}+o(1)\right)(\log X)^3.
\]

Optimize at \(\alpha=c/2\), approximately 0.621227, which is still less
than \(\log2\). The resulting improvement is

\[
 \boxed{B(X)\le\left(\frac8{3(\log2+\tfrac12\log3)^2}+o(1)\right)
 (\log X)^3.}\tag{21}
\]

The leading coefficient is approximately 1.72746226. This refinement uses
the natural weight at three, information beyond the scalar triple
\((M,w_2,E)\).

More generally, take the first \(r\) primes, align two, and partition by
the other \(r-1\) signs. Write

\[
 c_r=\sum_{p\text{ among the first }r\text{ primes}}\frac{\log p}{p-1}.
\]

The resulting optimized coefficient is

\[
 \frac{4\,2^{r-1}}{3c_r^2}.\tag{22}
\]

Among this simple fixed-prime partition family, \(r=2\) minimizes the
coefficient. Indeed \(c_2>\sqrt2c_1\). For every \(r\ge2\), the next
increment is at most \(\log5/4<1/2\), whereas
\((\sqrt2-1)c_r\ge(\sqrt2-1)c_2>1/2\). The last comparison follows from
\(\log2>0.69\), \(\log3>1.09\), and \(\sqrt2-1>0.41\): their product
bound is \(0.41(0.69+1.09/2)>1/2\). These elementary strict inequalities
can all be verified by the same positive logarithm series used above.
Thus \(c_{r+1}<\sqrt2c_r\), so (22) increases after \(r=2\).

This is optimality within the specified partition family, not among all
possible uses of prime signs.

## 6. What these arguments can and cannot improve

**Choice of a single coordinate.** For \(N\ge64\), the natural coordinate
at two is the largest. Section 2 gives \(w_2\ge(4/5)N\log2\). For an odd
prime \(p\),

\[
 w_p\le N\frac{\log p}{p-1}\le\frac N2\log3<\frac45N\log2.
\]

The middle inequality uses the decreasing function
\(\log x/(x-1)\), and the strict final inequality is equivalent to
\(3^5<2^8\). Choosing another single aligned prime therefore cannot
improve the scalar denominator. Row flips to make that coordinate common
are legitimate only when the arithmetic input controls the resulting
pairwise inner products; a one-sided bound must not silently be assumed
invariant under arbitrary row flips.

**Changing coordinate weights.** Increasing a coordinate which is already
common by \(\delta\) raises \(M,w,E\) by the same \(\delta\), so (2) is
unchanged. Arbitrary reweighting of other coordinates does not preserve
the arithmetic bound \(E\). In particular, discarded coordinates may
have negative pair contribution. New weights require a new verified
pairwise estimate; they are not a free optimization.

**Why the aggregate argument gives a logarithm locally.** In these
windows \(M\asymp N\log N\) and every fixed collection of small-prime
weights is \(\asymp N\). The sharp examples in Section 1 admit
\(K\asymp\log N\). Thus a smaller-order local estimate does not follow
from the scalar data alone. The actual factorial prime weights may admit
additional structure; sharpness for arbitrary weights does not refute
that possibility.

**Why separate window packing gives a cube globally.** A window of width
\(\asymp N/\log N\) contains at most \(O(\log N)\) rows by this method.
Adaptive summation integrates \((\log N)^2/N\), yielding
\(O((\log X)^3)\). The optimized constants in Sections 4–5 do not alter
these scales. This is a limitation of this combination of estimates, not
a lower bound on the true Brown-index count.

**Determinants.** The extremal even Gram matrices in Section 1 have full
rank, so the scalar information alone does not create a rank defect.
An arithmetic determinant method involving factorial products or
polynomial evaluations would use additional hypotheses and needs its
own integrality, degree, height, and nonvanishing arguments. No exclusion
of such methods, or assertion that a cubic logarithmic bound is optimal
for Brown indices, is made here.

## 7. Exact finite checks and reproduction

Run:

```sh
python3 scripts/analysis/brown_packing_synthetic.py
```

The script uses integer and `Fraction` arithmetic for every decision. It
does not calculate factorials or search for Brown indices. It verifies
each admitted code in two ways: the Gram-sum identity and weighted
Hamming-distance double counting.

The retained run gave:

| Check | Exact scope and result |
| --- | --- |
| Empty and singleton families | Both pass, including a singleton for which the odd formula without its \(K>1\) restriction would fail |
| Balanced sharp examples | Every size 2 through 10; even sizes attain (2), odd sizes attain (3); every off-diagonal inner product is exactly zero |
| Weights \((1,1,1,1)\) | All 256 subsets inspected; admissible counts by size 0–4 are 1, 8, 16, 8, 2 |
| Weights \((2,1,1,1,1)\) | All 65,536 subsets inspected; admissible counts by size 0–2 are 1, 16, 40 |
| Weights \((3,1,2,3,4)\) | All 65,536 subsets inspected; admissible counts by size 0–4 are 1, 16, 56, 32, 8 |
| Finite window margin | All 64 integers \(64\le N\le127\), maximal integer \(H\) certified by rational logarithm enclosures, satisfy \(w_2-E>N/2\) |
| Closed dyadic partition | 330 clipped intervals, dyadic exponents 6–60; all 30,421 blocks checked; 116 intervals end with a singleton |

For subsets of at least two rows, the script takes \(E\) to be the exact
maximum off-diagonal inner product and checks the subset if \(E<w\).
For smaller subsets it supplies a fixed admissible \(E\). Thus the
exhaustive check does not silently omit an inconvenient pair bound.

The logarithm enclosures use

\[
 \log y=2\sum_{j=0}^{L-1}\frac{z^{2j+1}}{2j+1}+R_L,
 \quad z=\frac{y-1}{y+1},\qquad
 0\le R_L\le\frac{2z^{2L+1}}{(2L+1)(1-z^2)},
\]

after reducing \(y\) by powers of two. Consequently the numerical checks
do not depend on floating-point rounding. They verify the stated finite
cases and support reproducibility; the all-parameter conclusions rest on
the written proofs above.
