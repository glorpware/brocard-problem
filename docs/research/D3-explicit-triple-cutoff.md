# An explicit Padé obstruction to three factorial squares

Date: 2026-12-10. Research branch: `research/side-pade-triple-cutoff`.
Base: `1b9187c444631a7887f18b80a284ffe490832830`.
Status: written proof passed two independent AI hostile-referee reviews.
The exact authored review snapshot is preserved at commit
`88cfaa21785673e87fd16213036c268ace0ad530`;
[review scope and evidence](D3-triple-cutoff-reviews.md).
No abc, announcement, GRH, or other conjectural hypothesis is used.

## 1. Statement and comparison

Call a positive integer j a Brocard index if j!+1 is an integer square.

**Theorem.** Let 0 < beta1 < beta2 be even integers and put B=beta2-1.
For every integer

\[
                 n\ge (16B)^{64B},                         \tag{1}
\]

the three integers n, n-beta1, n-beta2 cannot all be Brocard indices.

The existing D3.20 proposal used exponent 96B and had no independent
review. The theorem strengthens that numerical endpoint and supplies a
self-contained proof of the finite implication it needs. It does not
require the unreviewed asymptotic portions of D3.17, the proposed 5/6
counting theorem, or a short-basis height conjecture. It gives no exclusion
of an isolated solution and no proof that the total solution set is finite.

For example, the pattern n,n-6,n-12 is excluded for n >= 176^704.
The earlier proposal required n >= 176^1056. The gap-two/four pair
classification C5.6 already handles any pattern containing a pair at
distance two or four; the example avoids those already classified gaps.
These cutoffs are far beyond a practical exhaustive search.

**Explicit window corollary.** If W>=4 is an integer and
Y >= (16(W-1))^(64(W-1)), the interval [Y,Y+W] contains at most four
Brocard indices. Five indices would contain three of the same parity;
apply (1) with B<=W-1 and use the increasing function
b -> (16b)^(64b) for b>=1. For W<4, the same count is immediate.

The qualitative fixed-window phenomenon is older: Berend and Osgood,
*On the equation P(x)=n! and a question of Erdős*, J. Number Theory
42 (1992), 189–193, Lemma 2, give an eventual bound of 2r indices in
each fixed-length window for a degree-r polynomial. Their proof excludes
fixed same-residue triples. The contribution here is an explicit
quantitative cutoff and a reviewed strengthening within this repository,
not a claim to the first qualitative theorem.

Bui, Pratt and Zaharescu (BPZ), *Power savings for counting solutions to
polynomial-factorial equations*, Advances in Mathematics 422 (2023),
109021, Theorem 1.1, prove the count O(N^(33/34)); their Remark 1.4
states the optimized exponent 12 sqrt(2)-16+epsilon. Their Lemma 3.3
gives the factorial-to-approximation reduction, and Sections 4–7 develop
Padé construction, rank restoration and denominator control. The proof
below gives those prerequisites in the precise form used here. No
priority claim follows from the targeted literature search.

## 2. A finite approximation lemma

Let r>=2 and t>=2 be integers, and choose integers
0=J0<J1<...<J(t-1)=B. Define

\[
 Q_J(z)=\prod_{j=1}^J(1-jz),\quad f_J(z)=Q_J(z)^{-1/r},
 \quad T=2r^2B,
\]

using the branches with f_J(0)=1. Let d>=1 and
t-1<=m<t(d+1) be integers, and set

\[
 \delta=t(d+1)-m,\quad
 A=\frac{m(m-1)-td(d+1)}2,\quad C=t(d+1)2^B+1.
\]

Suppose an integer X>=1 satisfies

\[
                     X^\delta>C^mT^A,\qquad H=r^{2d}CX.   \tag{2}
\]

There is one nonzero integral polynomial vector P=(P_i), with degrees
at most d, such that R=sum_i P_i f_(J_i) has order at least m at zero,
and every Taylor coefficient of R and of every P_i f_(J_i) is bounded
in absolute value by H T^v at degree v.

For any integer h>=1 and any h distinct integers n_j>4T, this same vector has at least one
point alpha=1/n, with n among the n_j, at which the following assertion
holds. Put

\[
 K=\left\lfloor\frac{\delta-1+\binom t2(B-1)}h\right\rfloor+t-1.
\]

For any integers x>=1 and p_i with p_0=x, define
E=max_i |p_i-x f_(J_i)(alpha)|. If the p_i on the active components
of P form a nonzero vector, then

\[
 1\le 2H r^{2K} n^{d+KB}\bigl(tE+x(2T/n)^m\bigr).        \tag{3}
\]

For a family of approximants, positivity of every p_i at every candidate
point suffices. The point is selected by the fixed form and the rank
argument before the approximant at that point is used. In this paper
only h=1 and positive p_i are needed.

### 2.1 Integer construction and coefficient height

For g_J(w)=f_J(r^2w), each factor has coefficient

\[
 [w^k](1-r^2jw)^{-1/r}
 =j^k r^k\frac{\prod_{u=0}^{k-1}(1+ru)}{k!}\in\mathbb Z.
\]

Indeed, for a prime p dividing r the factor r^k supplies at least
v_p(k!) powers of p. If p does not divide r, every residue class
solving 1+ru=0 mod p^a occurs at least floor(k/p^a) times in
0<=u<k. Summing over a clears the p-part of k!. This proof includes
composite r. Positivity and composition counting give

\[
 0\le [w^v]g_J\le (r^2B)^v {v+J-1\choose J-1}
                      \le 2^B T^v
\]

for J>=1; g_0=1 satisfies the same bound separately.

Take all integer arrays 0<=a_(i,k)<=X T^k, with 0<=k<=d.
There are at least X^(t(d+1)) T^(td(d+1)/2) arrays. The first m
coefficients of sum_i(sum_k a_(i,k)w^k)g_(J_i) have at most
C^m X^m T^(m(m-1)/2) different possible values: row v is a
nonnegative integer at most (C-1)X T^v, and its count including
zero is at most C X T^v. Hypothesis (2) gives a strict collision.
Subtract two arrays and call the resulting polynomials U_i. Define

\[
                  P_i(z)=r^{2d}U_i(z/r^2).
\]

Since k<=d, the coefficient rescaling r^(2(d-k)) preserves integrality.
Convolution bounds every component and their sum by H T^v; the factor
C dominates the number of terms and 2^B. The first m coefficients
of R vanish. No row-independence or full-support assumption is used.

If A>0, one may take X=floor((C^m T^A)^(1/delta))+1. Then

\[
 \log H\le 2d\log r+\log C+\log2+
                    \frac{m\log C+A\log T}{\delta}.       \tag{4}
\]

The unrestricted version requires the positive part of the last
fraction. Only A>0 will be used for the explicit theorem.

### 2.2 Origin multiplicity and rank

Discard P_i=0, leaving s active functions h_i=P_i f_(J_i).
The f_J are independent over C(z): at the largest occurring J>0,
only its term has a nonintegral local exponent at 1/J. After clearing
rational coefficients, multiplication by a nonzero polynomial can add
only an integer to this exponent, whereas all lower-J terms are
analytic there. The case of the single function f_0 is immediate.
It follows that the active h_i are independent over constants, their
Wronskian W is nonzero, and R is not identically zero.

Put S=s(s-1)/2. The polynomial

\[
               D(z)=r^S Q_B(z)^S W(z)/\prod_i f_(J_i)(z)
\]

where the product runs over active indices, is nonzero, integral,
and of degree at most sd+S(B-1). For clarity,
the normalized derivative numerator
A_k=r^k Q_B^k h_i^(k)/f_(J_i) satisfies

\[
 A_{k+1}=rQ_B A_k'
 +(rQ_B f_(J_i)'/f_(J_i)-rkQ_B')A_k.
\]

Thus A_k is integral of degree at most d+k(B-1), proving the
determinant claim. Replace one column of W by the sum of the active
columns. The new column consists of R and its derivatives, so D
has order at least m-s+1 at zero. This is nonnegative since
m>=t-1>=s-1. Therefore the total multiplicity at nonzero regular
points is at most

\[
 sd+S(B-1)-m+s-1
       \le \delta-1+\binom t2(B-1).                       \tag{5}
\]

At a regular point alpha where D has multiplicity a, derivative rows
0 through a+s-1 have rank s. Otherwise a nonzero constant combination
of the h_i would vanish to order at least a+s. Replacing a column
whose combination coefficient is nonzero with that combination would force the Wronskian to have order at
least a+1, contradicting its order a. This also covers s=1, which
is allowed in the general lemma. Averaging (5) over the h points
gives the asserted row bound K at some point.

### 2.3 Denominators and the nonzero integer

Use normalized Hasse derivatives

\[
 A_{i,k}(z)=Q_B(z)^k\frac{(P_i f_(J_i))^{(k)}(z)}{k! f_(J_i)(z)}.
\]

Extracting the coefficient of u^k in

\[
 P_i(z+u)\prod_{j\le J_i}
          \left(1-\frac{ju}{1-jz}\right)^{-1/r}
\]

shows r^(2k) A_(i,k) is an integer polynomial of degree at most
d+k(B-1). A polynomial derivative of order v contributes degree
at most d-v; the other factors have total denominator degree k-v.
Clearing Q_B^k leaves degree at most d-v+kB-(k-v).
The same coefficient integrality used above clears the rational
binomial coefficients. Hence

\[
                  Z=r^{2K}n^{d+K(B-1)}                  \tag{6}
\]

is a common integer denominator at alpha=1/n for all k<=K.
The row and column normalizations preserve rank. A nonzero active
p-vector therefore gives some row with a nonzero dot product;
Z times that dot product is a nonzero integer of absolute value >=1.

On the disk |z-alpha|<=1/n, one has |z|<=2/n and 2T/n<1/2.
The series are analytic there. Coefficient bounds and Cauchy's
estimate give

\[
 |A_{i,k}(alpha)|\le2Hn^k,\qquad
 |\sum_i A_{i,k}(alpha)f_(J_i)(alpha)|
          \le2Hn^k(2T/n)^m.
\]

Here 0<Q_B(alpha)<=1 and f_J(alpha)>=1, so the normalization
only decreases these upper bounds. Substitute p_i=x f_i+error,
sum at most t errors, and combine n^K with (6). This proves (3).
In particular, both the r^(2K) and the K(B-1) denominator costs
have been retained.

## 3. Exact reduction from factorial squares

Assume the three indices in the theorem are Brocard indices. Choose
positive roots x,x_1,x_2, and put beta0=0, J0=0,
J_i=beta_i-1, p_0=x, p_i=n^(beta_i/2)x_i. The p_i are positive
integers because the gaps are even. With
F_i=n!/(n-beta_i)!, one has the exact identities

\[
 f_(J_i)(1/n)^2=n^{beta_i}/F_i,
\]

\[
 p_i^2-x^2 f_(J_i)(1/n)^2=n^{beta_i}(1-F_i^{-1}).
\]

Divide by p_i+x f_(J_i)(1/n)>=x to obtain

\[
                E\le n^{B+1}/x.                         \tag{7}
\]

No asymptotic error is used in this reduction. The positivity also
settles the nonzero-active-vector hypothesis of (3).

## 4. Uniform endpoint proof for exponent 64

Put L=log n and choose

\[
 r=2,\quad t=3,\quad T=8B,\quad
 d=\lfloor343n/1000\rfloor,\quad
 \delta=\lceil d/(5B)\rceil,\quad m=3(d+1)-\delta.
                                                               \tag{8}
\]

The original first test used d=floor(17n/50); the final choice (8)
balances the two error terms after conservative rational rounding.

### 4.1 Elementary endpoint consequences

Because B>=3 and n>=(16B)^(64B),

\[
 L\ge64B\log(16B)>576,\qquad n\ge(16B)^8>10^6.
\]

For the strict logarithmic inequality use log48>3, which follows
from e<3. Also

\[
 \frac{342n}{1000}\le d\le\frac{343n}{1000},\qquad
 d\ge10000B^2,\qquad B+1\le n/10000.                    \tag{9}
\]

The floor loss is at most one and n>=1000. The other bounds follow
already from n>=(16B)^8: 16^8 B^6>=30000 and
16^8 B^8>=10000(B+1) for B>=3. In particular d>=90000.
We have d+1<=n, n>4T, 2<=m<3(d+1), and

\[
 m\ge(44/15)d,\qquad m/\delta\le16B,\qquad
                    0<A\le3(d+1)^2.                    \tag{10}
\]

Indeed delta<=d/(5B)+1 and B>=3 prove the lower bound on m;
delta>=d/(5B) and d>=15 prove m/delta<=16B.
For A>0 one may use m>=2d+2. For the upper bound use
m<=3d+2 in the defining quadratic expression.

Since C<=4n2^B and log4+B log2<L, one has log C<=2L.
Choose X as in (4). Substituting (9)–(10) into (4) gives

\[
 \frac{\log H}{dL}
 <\frac{2}{L}+\frac{2(1+16B)}d+\frac1{dL}
                         +\frac{15}{64}(1+1/d)^2
\]

\[
 \le\frac1{288}+\frac{49}{45000}
       +\frac1{90000\cdot576}+\frac{15}{64}\frac{1001}{1000}
 =\frac{12398599}{51840000}<\frac6{25}.                  \tag{11}
\]

For the second term, (1+16B)/B^2 decreases for B>=3; the maximum
is attained at B=3. The square bound holds because d>=90000.
The height bound is therefore uniform in both n and B.

### 4.2 Rank and approximation budgets

For h=1, the lemma gives K=delta+3B-2. Thus

\[
 KB\le d/5+3B^2\le(201/1000)d.                         \tag{12}
\]

Moreover K log4/(dL)<1/1000 and log2/(dL)<1/1000,
using (9), L>576 and B>=3. Consequently

\[
 \frac{\log(2H4^K n^{d+KB})}{L}
 <d(1+6/25+201/1000+1/1000+1/1000)
 =\frac{1443}{1000}d<\frac{29}{20}d.                   \tag{13}
\]

The decay of the remainder is bounded in the opposite direction:

\[
 m\left(1-\frac{\log(2T)}L\right)
 \ge\frac{44}{15}\frac{191}{192}d
 =\frac{2101}{720}d>\frac{35}{12}d.                    \tag{14}
\]

Finally the elementary factorial bounds
n log n-n+1 <= log(n!) <= n log n yield

\[
 \frac{499}{1000}n\le\frac{\log x}{L}
                              \le\frac{501}{1000}n.    \tag{15}
\]

For the lower bound, 1/2-1/(2L)>499/1000 since L>576;
for the upper bound use n!+1<=2n^n and n>=1.

Insert (7), (13), (14), (15) into (3). The first term on its
right is at most

\[
 3n^{(29/20)d+B+1-(499/1000)n}
                   \le3n^{-31n/20000},                 \tag{16}
\]

and the second is at most

\[
 n^{(501/1000)n-(35/12-29/20)d}
                   \le n^{-3n/5000}.                   \tag{17}
\]

The exact linear inequalities follow from (9), with no decimal
rounding. For n>=10000 both positive exponents 31n/20000 and
3n/5000 exceed one, so the sum of (16) and (17) is at most
4/n<1. This contradicts (3), proving the theorem.

## 5. Verification scope and remaining question

The general argument is an independently AI-reviewed written proof. Independent coefficient
computations test the two Hasse constructions, exact denominator and
degree boundaries, and selected active-column ranks. The retained
controls demonstrate that omitting r-scaling, replacing r^(2k) by
r^k, or shortening the degree to d+k can fail. These controls support
the proof audit; the finite grid is not its justification.

The rational endpoint certificate checks the exact budgets (11)–(17)
in two ways, including an independent integer cross-multiplication
checker. It does not enumerate factorials up to the endpoint. The
auxiliary Lean source records the final scalar implication; it remains
an uncompiled draft because the pinned Lean executable is unavailable.
No Lean verification of the analytic theorem is claimed.

The main unresolved step is to obtain a sufficiently small explicit
cutoff for growing-gap patterns, or another obstruction that addresses
an isolated hypothetical solution. A triple theorem alone permits an
arbitrarily sparse infinite set. This branch does not promote the
separate unreviewed counting or full-module height arguments.

## Sources read

- BPZ, primary preprint: https://arxiv.org/html/2204.08423v1,
  Theorem 1.1, Remark 1.4, Lemma 3.3, Sections 4–7.
  DOI: https://doi.org/10.1016/j.aim.2023.109021.
- Berend–Osgood, original article, Lemma 2 and its proof, pp. 190–192;
  DOI: https://doi.org/10.1016/0022-314X(92)90020-P.
  The available article OCR has degraded formulas; it is used only
  for the qualitative comparison, not as an input to the proof.
- Repository D3.11 and D3.17–D3.20, main commit above:
  `D3-weighted-five-function-count.md` and `D3-near-maximal-rank.md`.
  The general finite argument is prior repository work, reviewed and
  restated here; the exponent-64 budgets are the branch's strengthening.
