# Independent hostile review of C9.1–C9.5

Date: 2026-12-10. Review type: independent written mathematical audit by an
AI referee. This report is not a Lean verification, a novelty assessment,
or a human referee report.

## Inputs and independence

The review was formed from `branches/C-brown-index-count-r4.md` and
`branches/C-polynomial-factorial-count-r4.md`. The repository `AGENTS.md` was
read; its two referenced files under `~/workspace` were absent. The task's
requirement of unconditional mathematics governs this review. No abc,
announced conjectural theorem, computational search range, or claim missing
from the selected base is used below. The baseline `branches/C-analytic.md`
was inspected for the stated published benchmark, but none of its analytic
claims is an input to this proof check.

I did not read the arithmetic, packing, or literature review reports, the
handoff, the claims register, or the authors' verdicts before forming my
assessment. The sole subsequent manuscript change reported to me was the
removal of a stray prose `+`; the final hashes below include that correction.

The exact manuscripts to which this report applies have SHA-256 hashes:

| Manuscript | SHA-256 |
| --- | --- |
| `branches/C-brown-index-count-r4.md` | `01176923c0e9219ea60b3d1d58bc3beee281e7101f4ef83045c78cdb49e8a83e` |
| `branches/C-polynomial-factorial-count-r4.md` | `17762bf05bf17d3595debb4955a9c35ad6612acf7d2a52713541ca1e0cd5ff87` |

## Verdict

**No first invalid inference was found.** All five written claims pass the
audit on the stated hypotheses. No mathematical correction is required by
this review.

| Claim | Verdict | Principal reason |
| --- | --- | --- |
| C9.1 | PASS | Full prime-power assignments, all four root signs, agreement divisibility, and the squared-gcd identity are valid. |
| C9.2 | PASS | The weighted Gram expansion and the odd-cardinality refinement have the stated coefficients and inequality directions. |
| C9.3 | PASS | The signed height, dyadic mass, every numerical bound for all integer `N >= 64`, and the closed integer-block partition are valid. |
| C9.4 | PASS | Closest-root clustering works with multiplicity, nonmonic polynomials, nonrational local roots, and bad primes; the correction constants have finite support. |
| C9.5 | PASS | The Vandermonde comparison supplies a positive denominator on the specified windows. Constants depend only on the fixed data, and the pure-power case is correctly separated. |

The conclusion accepted here is a written unconditional counting bound.
The general argument does not prove finiteness; the separate one-root case
does prove finiteness.

## C9.1: arithmetic and signs

For every Brown index `k >= 4`, the positive square root `m_k` is odd, and
`a_k = (m_k-1)/2` is an integer at least 2. Both `a_k` and `-a_k-1` give
the same positive value `k!/4` under `x(x+1)`. Since adjacent integers are
coprime, every full block `p^{v_p(N!/4)}` lies entirely in exactly one of
`x` and `x+1`. This also applies at 2: `v_2(N!/4) >= 1` for `N >= 4`.
Replacing `x` by `-x-1` complements every assignment, including the dyadic
assignment.

For two selected signed roots, agreement at a prime means the same
residue, 0 or -1, modulo its full block. Blocks belonging to different
primes are coprime, so their product divides the difference. That
difference cannot vanish: equality would imply `i!/4 = j!/4`, whereas
factorials are strictly increasing for `4 <= i < j`. Thus the argument
does not accidentally infer a height bound from a divisor of zero. It
does not require distinct sign rows as an additional hypothesis.

The independent identity is also exact. From

$$
v(v+1)=Ru(u+1)
$$

one gets

$$
Ru-v=v^2-Ru^2.
$$

Consequently `gcd(u,v)^2` divides `Ru-v`, including signed `u,v`. If
`Ru=v`, substitution gives `R(R-1)u^2=0`. Here `R>1` and `u` is a
nonzero root, so this possibility is excluded. The four absolute values
in the manuscript are respectively

$$
F,quad F+R-1,quad J,quad J+R-1,
$$

where `F=Ra-b>0` and `J=Ra+b+1`. The positivity proof uses the strictly
increasing map `t(t+1)` on nonnegative real numbers and is valid. The
largest displayed value is `J+R-1 = R(a+1)+b`, as claimed. This entire
squared-divisor argument is auxiliary; a failure of a proposed stronger
interpretation of it would not be an input to the actual packing proof.

## C9.2: weighted Gram and parity bounds

For weighted rows `v_i`, every diagonal inner product is `M`. The aligned
coordinate contributes exactly `K^2 w` to the squared norm of the row
sum. The other contributions are squares and are nonnegative. Thus

$$
K^2w\le KM+K(K-1)E.
$$

For `K>0`, the rearrangement is

$$
K(w-E)\le M-E.
$$

Division is legitimate because `w-E>0`. For `K=0` the conclusion holds
because `M >= w > E`; no division by `K` is needed.

For odd `K`, each unaligned coordinate sum is an odd integer, so its
square is at least 1. The stronger lower bound is `K^2 w + M-w`.
For odd `K>1`, subtracting and dividing by `K-1` gives

$$
K(w-E)\le M-w,
$$

which is the stated refinement. The alternative formula with
`4 floor(K^2/4)` agrees with the even and odd cases. It can also be
obtained by summing weighted disagreements over unordered row pairs:
each unaligned coordinate separates at most `floor(K^2/4)` pairs.
There is no independence or randomness assumption on the rows.

## C9.3: numerical bounds and integer endpoints

The normalization at 2 is legitimate for every index in the window,
because the fixed dyadic block divides exactly one of `a_i,a_i+1`.
It produces roots which may be negative. The proof correctly uses

$$
|x_i|\le a_i+1\le\sqrt{i!/4}+1\le2\sqrt{i!/4}.
$$

The last inequality holds already for `i!/4 >= 1`, so the manuscript's
`i!/4 >= 6` is sufficient. With `D=H log(2N)` and `N+H <= 2N`, this
yields

$$
|x_i-x_j|\le4\sqrt{N!/4}\thinspace e^{D/2}.
$$

Taking twice the logarithm and subtracting `M=log(N!/4)` leaves
`E=D+4 log 2`. The negative root has therefore not been assigned the
height of its positive companion, and no prime-power mass is counted
twice in the identity `2 log G_ij-M`.

All subsequent uniform numerical estimates check as follows:

1. If `2^j <= N < 2^{j+1}` and `N >= 64`, then `j >= 6` and the binary
   digit sum is at most `j+1`. The inequality `j+3 <= 2^{j-2}` holds at
   6 and propagates by induction. Hence `s_2(N)+2 <= N/4`.
2. Legendre's identity gives `w_2=(N-s_2(N)-2) log 2`. Therefore
   `w_2 >= (3N/4) log 2 >= N/2`, using `log 2 > 2/3`.
3. `D <= N/10`, and `E <= N/10+4 <= N/4` already for
   `N >= 80/3`, in particular throughout `N >= 64`.
4. `M <= N log N`, `E >= 0`, and `w_2-E >= N/4`, so the Gram bound
   gives `K <= 4 log N`. It remains valid for an empty window or `H=0`.
5. The logarithm constants do not depend on rounded decimals. The
   displayed series proves `log 2 > 2/3`. The first four terms of
   `e^{7/10}` already sum to `12013/6000 > 2`, proving `10 log 2 < 7`.

For the global count, the interval endpoints are integer endpoints,
and the block size is `L_j=h_j+1`. A full block has exactly `L_j`
integers and span `h_j`; successive blocks neither overlap nor leave a
gap. The clipped final block has smaller or equal span. The monotonicity
of `t/log(2t)` on `t >= 64` proves that every anchor meets the same
window hypothesis. Since

$$
L_j>\frac{2^j}{7(j+1)},
$$

the block count is at most the integer `7(j+1)`, including the ceiling.
Every anchor is below `2^{j+1}`, which gives the claimed shell bound
`28 log 2 (j+1)^2`. Truncating the final shell for real `X` adds no
indices. The 63-term allowance below 64 avoids dependence on any finite
Brocard search. Thus the explicit global sum, and hence its cubic
logarithmic order, follow for the entire stated range.

## C9.4: local clustering, bad primes, and multiplicity

Let `alpha` maximize `v_p(x-alpha)`. If another root `beta` satisfied
`v_p(x-beta)>v_p(alpha-beta)`, ultrametric equality would force
`v_p(x-alpha)=v_p(alpha-beta)<v_p(x-beta)`, contradicting the choice.
Consequently all other-root distances have valuation at most `A_p`.
This argument remains valid when roots have negative valuation, and it
does not require roots in `Q_p` itself.

The polynomial factorization therefore gives

$$
m_\alpha v_p(x-\alpha)
\ge v_p(n!)-\lbrace v_p(c_d)+dA_p-v_p(s)\rbrace
\ge v_p(N!)-C_p.
$$

The use of `d A_p`, in place of the slightly smaller
`(d-m_alpha) A_p`, only weakens the estimate. Applying the ultrametric
inequality to two integers with the same assigned root proves C9.4.
A negative right-hand side causes no problem at this stage.

The finite-support assertion also holds for nonmonic and repeated-root
polynomials. The primitive squarefree factor product `F` has nonzero
integer discriminant. If `p` does not divide `c_d disc(F)`, then every
factor's leading coefficient is a unit, all roots are integral, and the
discriminant identity forces all distinct-root separations to have
valuation zero. Thus `A_p=0`, `v_p(c_d)=0`, and `C_p=0` because `s` is
an integer. In particular, the proof does not silently use the possibly
zero discriminant of `P`, and `C_*` is a finite constant.

The following adversarial examples show that these qualifications are
material, while not contradicting the manuscript:

| Shortcut being tested | Explicit obstruction |
| --- | --- |
| Ignore root multiplicity in root counts modulo prime powers | `P=X^2(X-1)` has ten roots modulo 81: the nine multiples of 9 and the residue 1. Its degree is only 3. |
| Ignore the leading coefficient in a local lower bound | Take `P=60X(X-1)`, `s=1`, `N=5`. The solutions `(n,x)=(5,2),(6,4)` have the same closest root 0 at 2. Here `v_2(5!)=3`, but `v_2(2-4)=1`. The manuscript correctly has `C_2=v_2(60)=2`, giving equality in its bound. |
| Ignore the bad-prime root-separation correction | Take `P=40X(X-9)`, `s=-1`, `N=6`. Both `x=3` and `x=6` solve `P(x)=-6!`. At 3, both tie between roots 0 and 9 and receive the same color under a fixed root ordering. Yet `v_3(3-6)=1 < v_3(6!)=2`. The manuscript has `A_3=2`, `C_3=4`, and makes no false zero-error assertion. |

The last example concerns two integer solutions at one index, which is
allowed in the local lemma. The counting proof later selects only one
representative per index and separately establishes distinctness.

## C9.5: determinant comparison and quantified constants

For a fixed `p_0` color group, the representative integers are distinct:
equality would give equality of `s n!` at distinct `n >= 2`. Thus the
Vandermonde product is a nonzero integer and both its factorization into
prime valuations and its logarithmic height are legitimate.

With root counts `k_alpha` and multiplicities `m_alpha`, weighted
Cauchy–Schwarz gives

$$
\sum_\alpha k_\alpha^2/m_\alpha\ge K^2/d,
\qquad
\sum_\alpha k_\alpha/m_\alpha\le K.
$$

Together these give the manuscript's lower bound for `S_p`. Also
`0 <= S_p <= binom(K,2)`. The proof correctly handles the potential
negative-threshold trap by writing

$$
v_p(V)\ge t_p S_p-C_p S_p
\ge t_p\frac{K^2/d-K}{2}-C_p\binom K2,
\qquad t_p=v_p(N!)\ge0.
$$

For comparison, multiplying the lower bound for `S_p` directly by a
negative threshold would be invalid: with `d=2`, `K=2`, both objects
in one multiplicity-one color, one has `S_p=1` and
`(K^2/d-K)/2=0`; multiplying by -1 reverses their ordering. The
manuscript does not make this inference.

At `p_0`, the exact excess over the balanced estimate is

$$
\binom K2/m-\frac{K^2/d-K}{2}
=\frac{K^2(1/m-1/d)+K(1-1/m)}2
\ge\delta\binom K2.
$$

Here `1/m-1/d >= delta>0` and `1-1/m >= 0`. Summation over primes
therefore gives equation (6), with one error `C_*` per pair. If
`p_0>N`, its factorial valuation and claimed extra term are both zero;
there is no omitted-prime problem. Once `N` is sufficiently large,
that fixed prime supplies the required positive linear contribution.

For completeness, the real-height constant can be made explicitly
dependent only on `P,s`. Write `P=c_d X^d+sum_{r<d}c_r X^r`, and set

$$
R=\max\left(1,\frac{2\sum_{r<d}|c_r|}{|c_d|}\right),
\qquad
B=\max\left(R,\left(\frac{2|s|}{|c_d|}\right)^{1/d}\right).
$$

For `|x|>=R`, leading-term dominance gives
`|P(x)| >= |c_d||x|^d/2`; smaller `x` are covered by `R`.
Hence every solution has `|x| <= B(n!)^{1/d}` and one can take
`A=log(2B)>=0` in equation (7). This verifies the uniformity of the
height estimate for positive and negative representatives alike.

Subtracting the two determinant bounds, and dividing by `K/2` for
`K>=2`, gives exactly

$$
(K-1)(\delta w_0-D/d-C_\ast-A)\le(1-1/d)M.
$$

There is no lost factor of 2 or of `K-1` in this cancellation.

All constants can be selected before the interval varies. Choose a
fixed prime `p_0` outside the finite forbidden set, set
`c_0=log(p_0)/(2(p_0-1))`, and choose the manuscript's positive `c`.
Increase an integer `N_0>=2` until both `w_0>=c_0 N` and
`C_*+A<=delta c_0 N/4` hold for every `N>=N_0`. Legendre's formula
ensures the first requirement, and the second is a fixed linear
threshold. Then `H<=cN/log(2N)` gives `H<=N` and
`D/d<=delta c_0 N/4`, so the denominator is at least
`delta c_0 N/2`. For example, a valid window constant is

$$
C=d\left(\frac1{\log2}+
\frac{2(1-1/d)}{\delta c_0}\right).
$$

This absorbs the additive 1 in each of at most `d` groups for
`N>=2`. No constant depends on `N,H,X` after the fixed polynomial and
`s` are chosen. The stated dyadic blocks have span `h` and size `h+1`;
their count is at most `log(4A)/c+1`. Their window eligibility and the
summation of quadratic logarithmic shell bounds are valid. One may
enlarge `N_0` to a power of two if desired, with the finite initial
range still absorbed into the constant.

### The pure-power exception

If there is only one distinct root, its rationality follows from the
coefficient of `X^{d-1}`. A primitive integral linear factor and Gauss's
lemma give exactly `P=c(aX+b)^d` with integral `a,b,c` and `ac!=0`.
For integer `n>max(4,2|cs|)`, Bertrand's postulate gives a prime in
`(n/2,n]`; it exceeds `|cs|` and therefore divides neither `c` nor
`s`. Its factorial valuation is 1, while the polynomial's valuation is
a multiple of `d>=2`. This contradiction is valid for either sign of
`c,s`, and does not require the prime to avoid `a`. Thus the claimed
bounded count in this separate case is justified.

## Scope of the accepted conclusion

The general conclusion is `O_{P,s}((1+log X)^3)` solution indices, with
an `O_{P,s}(log N)` bound in the stated windows. The Brown constants
are explicit. The proof does not assume an infinite solution set, and
it does not rule one out. In particular, the inequalities for a singleton
do not supply a contradiction. The manuscript's distinction between a
counting improvement and unconditional Brocard finiteness is correct.

The large apparent improvement over the benchmark is a reason for
independent checking, but is not itself a logical objection. This report
checks the displayed deduction and does not settle historical priority,
publication suitability, or the exact scope of external literature. It
authorizes no promotion to a formalized status.
