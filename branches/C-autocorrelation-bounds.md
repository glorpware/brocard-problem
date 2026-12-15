# Two tests for the leading coefficient of the cubic count

Use [C10.52–56](C-autocorrelation-grid.md). A finite
matrix test can bound how good the ratio $\rho_f$ can be.
A specific signed spline gives an upper bound on the count
of Brown indices. These are different directions of inequality.
Neither tests the sharpness of the actual count. The proofs below
are AI-written, with the larger integer checks identified separately.

### C10.57 A short triangular certificate on the grid of step 1/128

**Plain statement:** Put $q=128$, $U=3243/4000=0.81075$,
$n=13284$, $r=528$, $P=10^{20}$. Take integers $z_t$
for $0\le t<n$ and rows of integers $f_{i,j}$ for
$0\le i\le r$, $1\le j\le i$. Use

$$
R(i,t)=P z_t-\sum_{j=1}^i f_{i,j}z_{|t-j|}.
$$

If the following integer tests hold then $\rho_\ast\le U$.

1. $z_0=(Uq-1)P$ and $q|P+z_t|\le tP$ for $1\le t<n$.
2. For $0\le i\le r$,
   $P+\sum_j |f_{i,j}|\le3000P$, $R(i,0)\ge75P^2$ and
   $|R(i,t)|\le10^{28}$ for $1\le t\le i$.
3. $|R(r,t)|\le10^{28}$ for $r<t<n$.

**Proof idea:** Use a different triangular row for each
initial length. Reuse the last row translated to every
subsequent position. Only one additional entry needs checking
for each translation, because the original matrix is constant
along diagonals.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Kernel.translated_rows`](../lean/drafts/TranslatedRows.lean) — Proves the full positive definiteness implication for normalized lags and rows, including translation and zero padding.
- [`Brocard.Draft.Kernel.grid_margin`](../lean/drafts/GridMargin.lean) — Uses tests 2 and 3 as explicit inequalities after embedding in the reals. Includes the numerical strict margin and all translations.
- [`Brocard.Draft.Kernel.extend_grid_certificate`](../lean/drafts/GridExtension.lean) — Takes positive semidefiniteness from the row test and extends test 1 to all positive lags at step 1/128.

**Proof.** Apply C10.52 with $h=1/q$ and $m=n-1$. Indeed
$n\ge U q^2=1660416/125$ and test 1 gives the entry bounds
for $d_k=z_k/P$. For $D=(d_{|i-j|})$ let $A$ have unit
diagonal, and entries $-f_{l,j}/P$ at $(i,i-j)$ for
$l=\min(i,r)$, $1\le j\le l$, zero elsewhere off the diagonal.
Then

$$
(AD) _ {i,i-t}=R(l,t)/P^2,\qquad 0\le t\le i.
$$

Tests 2 and 3 give C10.53 with $B=3000$, $a=75$ and
$e=10^{-12}$. Here $n B e<1$, as required. This proves
positive definiteness, conditional on the stated finite tests.

### C10.58 Integer data for the upper test

**Plain statement:** The generated list of 13284 lags and
529 rows satisfies the three tests of C10.57 in two exact
checks. This records finite evidence for its premise.

**Proof idea:** Compute each residual by its defining sum.
Independently multiply two integer polynomials for each row
and extract coefficients, with enough bits to handle negative
digits without carry errors. Check the two descriptions of the
box and of the row norm as well.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Kernel.coeff_residual`](../lean/drafts/TriangularPolynomial.lean) — Proves the coefficient rule for every row and lag, including empty rows. The numerical run remains separate.

**Computation.** The [integer script](../scripts/analytic/autocorrelation_grid.py)
specifies the certificate without storing a matrix. Run from the repository root

```sh
nice -n 19 ionice -c3 python3 -I scripts/analytic/autocorrelation_grid.py
```

Start with $z_0$ as specified, the empty row and a variable
$p=z_0$. At step $k>0$ let $f$ be the latest row, and take

$$
w=\left\lfloor\sum_{j=1}^{\min(k-1,r)} f_j z_{k-j}/P\right\rfloor .
$$

For $k>r$ put $z_k=w$ and keep the last row.
For $1\le k\le r$ put $d=kP/q$. In the ordered list
$(1.90873,1),(2.1384,-1)$ take the first $(x,s)$
with $qx-k\ge-1/2$. For this choice put

$$
z_k=-P+s\min(d,\lfloor 2d(qx-k)\rfloor).
$$

If neither qualifies, clip $w$ to $[-P-d,-P+d]$.
With $c_k=\lfloor(z_k-w)P/p\rfloor$ put
$f_{k,j}=f_j-\lfloor c_k f_{k-j}/P\rfloor$ for $1\le j<k$
and $f_{k,k}=c_k$. Decrease $p$ by
$\lfloor c_k(z_k-w)/P\rfloor$. Only the resulting data
matter. No guarantee on prediction errors is assumed.

For each $0\le i\le r$ let $N=i+1$ except that $N=n$ at $r$.
Take polynomials with ascending coefficients

$$
(P,-f_{i,1},\ldots,-f_{i,i}),\qquad
 (z_i,z_{i-1},\ldots,z_1,z_0,z_1,\ldots,z_{N-1}),
$$

where the initial reversed part has length $i$.
Coefficient $i+t$ in their product is precisely $R(i,t)$
for $0\le t<N$. Use a power of 256 strictly larger than
twice the absolute sum of the first list times the maximum
of one and the largest absolute entry of the second.
It represents each input and product coefficient with
absolute value strictly below half the base. Adding half the
base to every digit therefore lets us read the signed
coefficients back without ambiguity.

Both methods gave the same residuals. The extrema were

$$
\begin{aligned}
 \max_i(P+\textstyle\sum_j|f_{i,j}|)&=295282673459294443988516,\\
 \min_i R(i,0)&=759031969295024656220108347079785729653952,\\
 \max_{i,\thinspace1\le t<N}|R(i,t)|&=127499042923100859054463931.
\end{aligned}
$$

The [tests](../tests/test_autocorrelation_grid.py) include
the last lag, sign changes, corruptions and exact cutoffs.
C10.57 remains a conditional implication.

### C10.59 A cubic count with coefficient below 0.532687

**Plain statement:** A signed linear spline gives
$\rho_f>0.81073054$ in C10.2, even with an upper bound
on the absolute moment. Thus the number of Brown indices
$n\le X$ satisfies

$$
\operatorname{card}\lbrace n\le X:n!+1\text{ is a square}\rbrace
 \le 0.532687(\log X)^3+O((1+\log X)^2).
$$

**Proof idea:** Combine translates of a tent using integer
heights of both signs. Its autocorrelation is a sum of
translates of a fixed cubic spline. Bound the absolute
moment after collecting equal shifts. The heights and
partial sums give a rational comparison with room to
round up the leading coefficient.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Kernel.counting_log_bounds`](../lean/drafts/CountingLogBounds.lean) — Uses Mathlib's bounds on log 2 and a fifteen-term expansion of log (3/4) with an explicit remainder.
- [`Brocard.Draft.Kernel.cubic_spline_coefficient`](../lean/drafts/CubicSplineCoefficient.lean) — Takes the three scaled spline moments as inputs. Uses the explicit logarithm bounds to prove the strict comparisons.

**Proof.** Take the [230 heights](../docs/data/c-signed-spline.json)
in order and append the reverse excluding the center.
This defines $v_0,\ldots,v_{458}$, with other entries zero.
Let $h(u)=\max(0,1-|u|)$, $f(u)=\sum_j v_j h(u-j)$
and $A_k=\sum_{j=0}^{458-k} v_j v_{j+k}$ for $0\le k\le458$.
As in the [tent calculation of C10.3](../docs/research/2026-12-11-signed-kernel.md#exact-kernel-certificate),
$B$ has coefficient $A_{|k|}$ at the translate of $h\ast h$
by $k$. Its values at the center and first neighbor use
$(h\ast h)(0)=2/3$ and $(h\ast h)(1)=1/6$. The absolute
first moments of the translates are $7/15,61/60,|k|$
for $|k|=0,1,\ge2$ respectively. The triangle inequality
therefore gives an admissible cap $J'$ with

$$
S=\left(\sum_j v_j\right)^2,\quad 3b=2A_0+A_1,\quad
 30J'=14A_0+61|A_1|+60\sum_{k=2}^{458}k|A_k|.
$$

Here are intermediate sums for direct verification by
multiplication and addition. The sum of the heights is
$15342218$, $A_0=1204702463930$, $A_1=1204605906908$
and $A_{239}+4A_{240}+A_{241}=-2894810348$, so
$B(240)<0$. In row $l$ add
$k|\sum_{j=0}^{458-k}v_j v_{j+k}|$ from $k=l$ through
$\min(l+49,458)$.

| $l$ | Sum | $l$ | Sum |
| ---: | ---: | ---: | ---: |
| 2 | 1441454023488120 | 252 | 1004213929272 |
| 52 | 2839230776143036 | 302 | 12657250908 |
| 102 | 2105569937078164 | 352 | 348292386 |
| 152 | 666785116419908 | 402 | 10788014 |
| 202 | 35606816397598 | 452 | 538010 |

This gives

$$
(S,3b,30J')=(235383653159524,3614010834768,425470180814341368),
 \qquad \frac{90S^2}{4(3b)(30J')}>0.81073054.
$$

For the logarithms take $z=(a-1)/(a+1)$ for $a=2,3$.
Integrating the geometric series gives

$$
0<\log a-2\sum_{j=0}^9\frac{z^{2j+1}}{2j+1}
 <\frac{2z^{21}}{21(1-z^2)}.
$$

Adding the bounds with weights $1,1/2$ yields
$1.24245329<c<1.24245333$. Now
$3\cdot 1.24245329^2\cdot 0.81073054\cdot 0.532687>2$,
so C10.2 gives the claimed coefficient.

### C10.60 Finite cross-check of the signed spline

**Plain statement:** For the heights in C10.59 two integer
methods give the same 459 nonnegative-lag coefficients and
$(S,3b,30J')$. They also reproduce the negative value of $B$
at 240.

**Proof idea:** One method takes scalar products of shifts.
The other squares a polynomial with symmetric coefficients
by integer arithmetic. Recover all its coefficients and
compute the same three quantities using the two directions
of translation and the individual intervals of the spline.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Kernel.coeff_square_lag`](../lean/drafts/SymmetricSplineLag.lean) — Proves the coefficient identity for any reflected integer polynomial, independently of this choice of heights.

**Computation.** The [search](../scripts/analytic/spline_search.py)
starts with the 68 left heights in C10.3. It adjusts them by
rounded integer steps, smoothing the absolute values when choosing
a direction and scoring each candidate by the original rational
formula rounded down at scale $10^{15}$. After extending the tails
through 92 entries, it refines the grid by $5/2$, runs the final
stages and rescales the center to 100000. It prints the 230 heights
in JSON. The search need not find an optimum.

Regenerate the file on standard output with Python 3.14.6

```sh
nice -n 19 ionice -c3 python3 -I scripts/analytic/spline_search.py
```

Run the independent [checker](../scripts/analytic/signed_spline.py)
from the repository root

```sh
python3 -I scripts/analytic/signed_spline.py
```

Write $V(z)=\sum_{j=0}^{458}v_j z^j$. Reflection gives
$V(z)^2=z^{458}V(z)V(z^{-1})$. Its coefficients fit in
balanced base $2\cdot459\max_j v_j^2+1$. The second method
sums all coefficients for $S$, accumulates the weights
$7/15,61/60,|k|$ against their absolute values for $J'$,
and uses $x^2+xy+y^2$ on each consecutive pair of heights
$x,y$ for $3b$, including the outer ramps to zero.
Both methods give the three integers above, with cap ratio

$$
\frac{17314207554600966483684970805}{21356303379635135352663820592}.
$$

The [tests](../tests/test_signed_spline.py) include zero integral,
negative correlation, missing entries and corrupted moments.

### C10.61 How much coefficient improvement remains in C10.2?

**Plain statement:** Under the three finite tests in C10.57,

$$
0.81073054<\rho_\ast\le 0.81075,\qquad
 0.532674<\inf_f \frac{2}{3c^2\rho_f}<0.532687 .
$$

This concerns only the leading coefficient from C10.2.

**Proof idea:** The explicit spline gives one attainable ratio
and the matrix implication bounds every ratio. Invert the
bounds using both sides of the logarithm estimate. Keep
the matrix premise explicit when stating a limitation.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Kernel.coefficient_interval`](../lean/drafts/CoefficientInterval.lean) — Numerical interval at a given ratio including the supremum if it satisfies the two bounds. The grid ceiling is an input.

**Proof.** Use C10.59 for the lower bound on $\rho_\ast$ and
C10.57 for the upper bound, so their gap is below $1/50000$.
The infimum is $2/(3c^2\rho_\ast)$ by continuity and positivity.
Allowing larger caps for $J$ leaves the infimum unchanged.
The upper bound follows from C10.59. For the other direction
use $3\cdot1.24245333^2\cdot0.81075\cdot0.532674<2$.
The finite computation C10.58 records evidence for the
premise. No restriction on other counting arguments follows.
