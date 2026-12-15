# A11.3: complete factorial-block mass at a fixed number of dyadic scales

Proof note for A11.3 (`derived`). The proof was refereed on 2026-12-09 by a fresh
Claude agent (recorded in the claims database). No person has checked it.

The proof uses one published analytic input: Sander's exponential-sum Theorem 2
(Section 2). Sections 3–7 are the proof. Section 8 describes a second route through
Sander's joint-distribution Theorem 3; A11.3 does not rely on it, because the printed
proof of that theorem has a recorded defect. The result does not use abc and does not
assert uniformity when the number of scales grows. Its measure is different from the
logarithmic prime support in `branches/A-dyadic-squarefree.md`.

## 1. Statement and normalization

Let `s>=1` be fixed, put `q=2^s` and `A=2^(s-1)`, and encode the increasing
dyadic parity profile of a prime by

$$
r_s(p;n)=\sum_{i=0}^{s-1}
  \bigl(v_p((2^i n)!)\bmod2\bigr)2^{s-1-i}.
$$

The smallest factorial supplies the most significant bit. For
`0<=r<q`, define the mass of its complete prime-power blocks in `n!` by

$$
B_{s,r}(n;a,b)=
\sum_{\substack{n^a<p\le n^b\cr r_s(p;n)=r}}
v_p(n!)\log p,
\qquad 0\le a\le b\le1.
\tag{1}
$$

All prime sums are over primes, and logarithms are natural. Write
`F_n=log(n!)`, with `n>=2` when dividing by `F_n`.

**Fixed-scale block-mass theorem.** For every fixed positive integer `s`,

$$
\sup_{\substack{0\le r<2^s\cr0\le a\le b\le1}}
\left|
\frac{B_{s,r}(n;a,b)}{F_n}-\frac{b-a}{2^s}
\right|\longrightarrow0
\qquad(n\longrightarrow\infty).
\tag{2}
$$

In particular,

$$
\sum_{\substack{p\le n\cr r_s(p;n)=r}}
v_p(n!)\log p
=\left(2^{-s}+o_s(1)\right)\log(n!).
\tag{3}
$$

The restriction to fixed `s` is part of the theorem. No numerical onset or
rate uniform in `s` is extracted. The endpoint uniformity in (2) is obtained
after proving convergence on fixed intervals; it does not require uniform
Sander estimates with an unbounded number of Legendre terms.

## 2. Published input: Sander's exponential-sum theorem

J. W. Sander, *Prime power divisors of binomial coefficients*, Journal für
die reine und angewandte Mathematik **430** (1992), 1--20,
[DOI](https://doi.org/10.1515/crll.1992.430.1).

Conventions (printed p. 2). Let `r` be a positive integer, `h_1,...,h_r` real
numbers and `j_1,...,j_r` positive integers with

$$
h=h_1\ge1,\qquad H=\max_i|h_i|,\qquad
1\le j=j_1<j_2<\cdots<j_r\le J,
$$

and put

$$
\Lambda(X,Y)=\left(\frac{\log X}{\log Y}\right)^2.
$$

All explicit and implicit constants may depend only on `J`, and `c` denotes a
positive constant whose value may change from one line to the next.

**Theorem 2 (printed p. 13).** Let `2<=N<=x^(1/j)`. Then, with
`e(t)=exp(2 pi i t)`,

$$
\sum_{p\le N}
e\left(x\left(\frac{h_1}{p^{j_1}}+\cdots+\frac{h_r}{p^{j_r}}\right)\right)
\ll\left(
N^{1-c\Lambda(N,xH)}+N^{(j+2)/2}x^{-1/2}+N^{5/6}H^2
\right)(\log xH)^{4J}.
\tag{4}
$$

The conventions and the theorem statement were read in the primary paper
([scan](https://d-nb.info/1211032906/34)) on 2026-12-09. No numerical value
of `c` is required below.

The paper is used as a published analytic input, not as a proof formalized
here, and its Lemmas 1–8, which lead to Theorem 2, were not re-proved. The
repository digest `docs/reference/papers/L026-sander-1992/digest.md` records
slips elsewhere in the paper: the exponent in the statement of Theorem 1, the
printed proof of Theorem 3 (Section 8 below), and a case not treated in the
text of Lemma 6. That last case (`x Delta_1<=2` in the digest's notation) is
harmless: the bound claimed there is then at least the trivial bound. A11.3
therefore stands or falls with the statement (4).

## 3. Exact digit identity on an interior power band

Fix an integer `J>=1` and real endpoints satisfying

$$
\frac1{J+1}<a<b<\frac1J.                                    \tag{5}
$$

Set `x=n/2`. For all sufficiently large `n`, and every prime
`n^a<p<=n^b`,

$$
p^{J+1}>An,\qquad p^J<n.
\tag{6}
$$

For the first inequality it suffices that
`n^((J+1)a-1)>A`; for the second use `bJ<1`. Therefore all the factorials
`n!,...,(An)!` have exactly their first `J` nonzero terms in Legendre's
formula on this band.

Put

$$
z_j=\lbrace x/p^j\rbrace,\qquad d_j=\lfloor qz_j\rfloor
\quad(1\le j\le J).
$$

For `0<=i<s`, integer parts of `x/p^j` disappear modulo two after
multiplication by `2^(i+1)`, so

$$
\begin{aligned}
v_p((2^i n)!)\bmod2
&=\sum_{j=1}^J\lfloor 2^{i+1}z_j\rfloor\pmod2\\
&=\sum_{j=1}^J
  \left\lfloor\frac{d_j}{2^{s-1-i}}\right\rfloor\pmod2.
\end{aligned}                                               \tag{7}
$$

The second equality is exact on every interval
`[d_j/q,(d_j+1)/q)`, including its lower endpoint. Hence the encoded profile
is the bitwise exclusive-or

$$
r_s(p;n)=d_1\mathbin{\mathrm{xor}}\cdots
                 \mathbin{\mathrm{xor}}d_J.                 \tag{8}
$$

This is not ordinary addition modulo `q`. In particular, single-coordinate
equidistribution of `v_p(n!) modulo q` alone would not justify (8) or the
joint-profile claim.

Partition `[0,1)^J` into its `q^J` half-open grid boxes. For any prescribed
profile `r`, exactly `q^(J-1)` boxes have the exclusive-or in (8) equal to
`r`: the first `J-1` labels are arbitrary and the last is uniquely
determined. Their union, denoted `U_r`, has Lebesgue measure

$$
\operatorname{vol}(U_r)=1/q.                                 \tag{9}
$$

No stochastic independence assumption about actual primes is made here.
Equation (9) is a finite combinatorial count of the grid boxes; Section 4
applies the equidistribution argument to their union `U_r`.

## 4. Weighted equidistribution on one fixed band

Keep the band (5) and `x=n/2`. For large `n`, every cutoff `n^a<=P<=n^b`
satisfies `P<=(n/2)^(1/J)`, because `b<1/J`.

For any fixed nonzero integer frequency vector `h=(h_1,...,h_J)`, delete
zero coordinates and, if necessary, conjugate to make the first remaining
coefficient positive. Theorem 2 applies to

$$
\sum_{p\le P}
e\left(x\sum_{j=1}^J\frac{h_j}{p^j}\right),
\qquad e(t)=\exp(2\pi it).
$$

On the fixed band, `H=max|h_j|` is constant. If `j_0` is
the first nonzero coordinate, then `j_0<=J`; our band also satisfies
`P<=x^(1/J)<=x^(1/j_0)`. The first error term of (4) has
a fixed power saving because `Lambda(P,xH)>=a^2/4` eventually. The
second, divided by `P`, is bounded using `j_0<=J`:

$$
P^{j_0/2}(n/2)^{-1/2}
\le P^{J/2}(n/2)^{-1/2}
\le\sqrt2\thinspace n^{(bJ-1)/2},                                     \tag{10}
$$

which has a fixed power saving, and the additional
`P^(5/6)H^2` term has a fixed power saving as well. Since `P` lies between
fixed powers of `n`, the powers of `log n` can be absorbed by decreasing a
positive saving exponent. Hence, for this
fixed frequency, the displayed exponential sum is `O_h(P^(1-delta_h))`
for some `delta_h>0`, uniformly for `n^a<=P<=n^b`.

One can now work directly with the desired reciprocal-log weights and
avoid any separate lower bound for `pi(P)`. Partial summation gives

$$
\sum_{n^a<p\le n^b}\frac{\log p}{p}
 e\left(\frac n2\sum_{j=1}^J\frac{h_j}{p^j}\right)
=O_h(n^{-a\delta_h}\log n).
\tag{11}
$$

The partial summation uses the exponential-sum bound only at cutoffs inside
the band. No valuation identity is assumed outside the band (5).

The total positive weight in this band is
`L_n=(b-a)log n+O(1)` by the elementary estimate (14) of Section 5, which
does not depend on this section. Normalize the weighted point measure
at `({x/p},...,{x/p^J})` by `L_n`. Its integral against each nonconstant
Fourier character tends to zero by (11), and its integral against the
constant character is one. Thus its integrals against every fixed finite
trigonometric polynomial tend to the polynomial's torus integral.

Approximate the indicator of the fixed union `U_r` above and below by
continuous functions, and approximate those uniformly by finite
trigonometric polynomials. Its boundary has measure zero, so the
integral gap between the upper and lower approximations can be made
arbitrarily small. The approximations and their finitely many frequencies
are chosen before `n` tends to infinity. By (8) and (9) this proves

$$
\sum_{\substack{n^a<p\le n^b\cr r_s(p;n)=r}}
\frac{\log p}{p}
=\left(\frac{b-a}{q}+o(1)\right)\log n.
\tag{12}
$$

There are only the fixed number `q` of profiles, so (12) is uniform in `r`
for fixed `s`. This argument needs the published exponential-sum theorem and
the usual fixed-box Fourier approximation, and no prime-count lower
estimate. It is not a new proof of the underlying exponential-sum estimate.

## 5. The complete-block weight

The elementary estimates needed to pass from (12) to the
factorial weight are recorded explicitly. Legendre's formula implies

$$
\frac np-1\le v_p(n!)\le\frac n{p-1},\qquad
\left|v_p(n!)-\frac np\right|
\le1+\frac n{p(p-1)}.
$$

Consequently, for **every** subset `S` of the primes up to `n`,

$$
\left|
\sum_{p\in S}v_p(n!)\log p
-n\sum_{p\in S}\frac{\log p}{p}
\right|
\le\theta(n)
+n\sum_{m=2}^{\infty}\frac{\log m}{m(m-1)}
=O(n).                                                      \tag{13}
$$

Here `theta(n)=O(n)` is sufficient; it follows, for example, from Rosser
and Schoenfeld's Theorem 9 used in the companion support note. The
convergent series has an absolute sum. Crucially, (13) is one global
`O(n)` estimate, not an `O(n)` error for each prime or each valuation.

Applying (13) to the full factorization of `n!` and using
`log(n!)=n log n+O(n)` gives the elementary prime Mertens estimate

$$
\sum_{p\le y}\frac{\log p}{p}=\log y+O(1)
\quad(y\ge1),                                               \tag{14}
$$

first for integer `y`, then for real `y` by taking its integer part.
The estimate for `log(n!)` follows already by comparing the sum of
`log k` with its integral; a sharpened Stirling formula is unnecessary.
Thus (14), used in Section 4, introduces no additional distribution
hypothesis.

Combining (12), (13), and `F_n=n log n+O(n)` proves, on every fixed band
(5),

$$
\frac{B_{s,r}(n;a,b)}{F_n}
\longrightarrow\frac{b-a}{q}.                               \tag{15}
$$

## 6. Removing the power-band boundaries

From (13) and (14), the mass of **all** primes in any power interval is

$$
\frac1{F_n}\sum_{n^u<p\le n^v}v_p(n!)\log p
=(v-u)+O(1/\log n)
\quad(0\le u\le v\le1),                                    \tag{16}
$$

with an absolute error constant independent of the endpoints. This
estimate controls discarded primes without imposing a profile condition.

Fix `s` and then fix `eta>0`. Discard a short interval at zero; only
finitely many boundaries `1/J` then remain. Discard short neighborhoods
of those boundaries and of one, with total removed power-coordinate
length less than `eta`. What remains is a finite union of disjoint
intervals with endpoints strictly inside bands of the form (5). The
number of intervals and their endpoints depend on `eta`, but not on `n`.

Apply (15) on this finite collection. By (16), the total unselected mass
of the discarded prime ranges is at most

$$
\bigl(\eta+o_{\eta}(1)\bigr)F_n.
$$

The mass selected by any one profile is no larger. Any endpoints can be
assigned using intervals open on the left and closed on the right.
Each individual prime contributes at most `n` because
`v_p(n!) log p <= n log p/(p-1) <= n`. Thus the fixed finite number
of possible endpoint primes costs only `O_eta(n)=o_eta(F_n)`.
Therefore taking `n` to
infinity first and `eta` to zero afterwards proves (3). Intersecting
the retained bands with any fixed interval `(a,b]` gives the same proof
of (15) for arbitrary fixed `0<=a<=b<=1`.

The order of choices is essential: `s` is fixed first, then the finite
cover is fixed, then `n` tends to infinity, and only afterwards does
`eta` tend to zero. There is no assertion that Sander's constants are
uniform as the number of omitted-band boundaries tends to infinity.

## 7. Uniformity in the interval endpoints, for fixed s

For each fixed `s,r`, write

$$
H_{n,r}(t)=\frac{B_{s,r}(n;0,t)}{F_n},\qquad0\le t\le1.
$$

The preceding argument proves `H_(n,r)(t)->t/q` for each fixed `t`.
Each `H_(n,r)` is nondecreasing. To make convergence uniform, fix an
integer grid of mesh `1/m`. For a point between two successive grid
points, monotonicity traps `H_(n,r)(t)` between the endpoint values;
the limiting values differ by `1/(mq)`. Thus

$$
\limsup_{n\to\infty}
\sup_{0\le t\le1}|H_{n,r}(t)-t/q|\le1/(mq).
$$

Let `m` tend to infinity. There are only the fixed finite number `q`
of profiles, so the convergence is uniform in `r` as well. Finally,

$$
B_{s,r}(n;a,b)/F_n=H_{n,r}(b)-H_{n,r}(a),
$$

which proves (2). This final monotonicity argument makes no assertion
about a growing value of `s`.

## 8. A second route through Sander's Theorem 3 (not relied on)

This section is a remark. The proof of A11.3 is Sections 2–7 and does not
use anything below.

Sander's Theorem 3 on printed p. 14 gives a joint fractional-part estimate.
For fixed integer `J>=1`, `2<=P<=x^(1/J)`, and `0<sigma_j<=1`, let

$$
D(\boldsymbol\sigma;P,x)
=\operatorname{card}\lbrace p\le P:\lbrace x/p^j\rbrace<\sigma_j\quad(1\le j\le J)\rbrace.
$$

For every positive `epsilon`,

$$
D(\boldsymbol\sigma;P,x)
=\left(\prod_{j=1}^J\sigma_j\right)\pi(P)
+O\left(
\left(P^{1-c\Lambda(P,x)}
+P^{(J+2)/2+\epsilon}x^{-1/2}\right)(\log x)^{4J}
\right).
\tag{17}
$$

The theorem statement on p. 14 was read in the primary paper on 2026-12-09.
All constants are allowed to depend on the fixed `J`, `epsilon`, and the
finite boxes used below.

**Source caveat.** The statement (17) has been checked against the primary
source; its proof has not been re-proved here. The
repository digest records apparent slips in the printed box-approximation
proof on pp. 15--17. In particular, the p. 16 display that removes two
corner boxes from an expanded `J`-dimensional box misses mixed-coordinate
boundary strips when `J>1`. That display was also inspected in the
original image. The error concerns the written manipulation, and is not
a counterexample to the published theorem statement: the omitted boundary
slabs have the usual `O(J Delta)` volume for fixed `J`. Because of this
defect the route below is conditional on the statement (17) and is not the
proof of A11.3.

Strict upper endpoints in (17) are useful: inclusion-exclusion counts a
half-open box `prod_j[u_j,v_j)` exactly. An anchored box with a zero upper
endpoint is identically empty; an upper endpoint one is permitted by the
source. Thus the rational grid of Section 3 has no unassigned boundary points.

**Counting on one fixed band.** For an arbitrary cutoff `P`, define the
auxiliary count

$$
N_r(P;x)=\operatorname{card}\lbrace p\le P:(\lbrace x/p\rbrace,\ldots,\lbrace x/p^J\rbrace)\in U_r\rbrace.
$$

Granting (17), there is a positive `delta`, with constants depending on the
fixed `s,J,a,b`, such that

$$
N_r(P;n/2)=\frac1q\pi(P)+O_{s,J,a,b}(P^{1-\delta})
\tag{18}
$$

uniformly for `n^a<=P<=n^b` and `0<=r<q`, as `n` grows.

For large `n`, the source hypothesis `P<=(n/2)^(1/J)` holds because
`b<1/J`. Also `Lambda(P,n/2)>=a^2`. Choose `epsilon>0` with
`b(J+2epsilon)<1`. The first error term of (17), divided by `P`, has a
fixed power saving. The second relative error satisfies

$$
P^{J/2+\epsilon}(n/2)^{-1/2}
\le\sqrt2\thinspace n^{(b(J+2\epsilon)-1)/2},                         \tag{19}
$$

which also has a fixed power saving. Since `P` lies between fixed powers
of `n`, the powers of `log n` can be absorbed by decreasing a positive
saving exponent. Inclusion-exclusion uses finitely many anchored boxes
per grid box, and there are only the fixed number `q^(J-1)` of selected
boxes. This gives (18), uniformly in `r` for fixed `s`.

Below `n^a`, `N_r` is only an auxiliary fractional-part count; it need not
describe the factorial profile. The difference
`N_r(Z;n/2)-N_r(Y;n/2)` describes exactly the selected primes when
`n^a<=Y<=Z<=n^b`, because these lower primes cancel. No valuation identity
is being assumed outside the band (5).

**Partial summation.** Let `g(t)=log(t)/t`. Applying partial summation to
(18) on `Y=n^a`, `Z=n^b` gives

$$
\begin{split}
\sum_{\substack{Y<p\le Z\cr r_s(p;n)=r}}\frac{\log p}{p}
&=\frac1q\sum_{Y<p\le Z}\frac{\log p}{p}
+O_{s,J,a,b}(Y^{-\delta}\log Y)\\
&=\frac{b-a}{q}\log n+O_{s,J,a,b}(1).
\end{split}                                                \tag{20}
$$

For the discrepancy term, the endpoint products are bounded by
`O(Y^(-delta) log Y)`; the integral is bounded by a constant times
`integral_Y^infinity (log t)t^(-1-delta)dt`, of the same order. The
argument also works uniformly in subinterval endpoints within this one
fixed band.

Equation (20) is a quantitative form of (12). Used in place of (12), it
gives (15), (3) and (2) by the same weight replacement and cover arguments.

## 9. Boundaries of the conclusion

The equal shares in (3) are compatible with unequal logarithmic prime-support
shares. Weighting by `v_p(n!)` changes the measure; replacing that weight by
one changes both its normalization and its limiting distribution.

For a growing number of scales, the present argument would need estimates
that control the `q^J` grid and its approximation errors as `q=2^s` grows.
The cutoff ensuring `p^(J+1)>An` also depends on `A`. In addition, the
small-prime and band-boundary truncations must be controlled simultaneously.
The fixed-`s` proof supplies no such rate or uniformity. It must not be used
to infer a relative error smaller than `2^(-s)` for moving `s`.

This block-mass theorem describes joint valuation statistics. It does not
force an allocation of the prime-power blocks between adjacent factors
of `n!/4`, and provides no exclusion of another Brocard solution by itself.

## References

- J. W. Sander, *Prime power divisors of binomial coefficients*, J. reine
  angew. Math. **430** (1992), 1--20.
  [DOI](https://doi.org/10.1515/crll.1992.430.1) ·
  [Primary-paper scan](https://d-nb.info/1211032906/34).
  Conventions and definition of `Lambda`, p. 2; exponential-sum Theorem 2,
  p. 13 (the input of the proof); joint-distribution Theorem 3, p. 14, and
  box-approximation discussion, p. 16 (Section 8 only).
- J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some
  functions of prime numbers*, Illinois J. Math. **6** (1962), 64--94,
  Theorem 9, p. 71, for a global `theta(x)=O(x)` bound.
  [DOI](https://doi.org/10.1215/ijm/1255631807).
- Repository A8.46 and A7.7 in `branches/A-arithmetic.md`, for the related
  single-modulus weighting argument. The joint-profile exclusive-or
  argument above is stated separately and does not rely on A7.5's
  unreviewed uniformity claim.
