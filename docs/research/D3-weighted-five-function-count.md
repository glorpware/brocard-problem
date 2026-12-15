# D3 continuation: weighted integer boxes and five-function counting

Date: 2026-12-10. Parent: 83f67d2d622ee6bae28e2ba4087d70d96d662d96.
Status: heuristic (complete written proof candidates, author self-check only;
no independent AI/human referee available in this follow-up environment).
Unconditional: no abc, announcement, or other conjectural input.
The existing D3.1 conjecture is not promoted before independent review.

Subsequent review on `research/side-pade-triple-cutoff`: D3.11's integer
construction and exact five-function specialization passed an independent
hostile referee and are now `derived`. This does not cover the asymptotic
q-optimization discussion or D3.12–D3.13, which remain `heuristic`.
See [the scoped review](D3-triple-cutoff-reviews.md).

## 1. Main statements and provenance

D3.11: degree-weighted integer box lemma and its five-function specialization.
D3.12: a uniform prescribed five-index pattern bound and interval count

$$
\operatorname{card}\lbrace Y<n\le Y+H:n!+1=m^2\text{ for some integer }m\rbrace\ll H^{5/6}
 \qquad(Y\ge0,\ H\ge1).
$$

D3.13: the same uniform interval bound for every fixed integer polynomial
of degree at least two and fixed nonzero integer multiplier of n!.
D3.14: multi-column reduced Wronskian and exceptional-denominator formula,
in the companion note. D3.15–16 concern maximal-order matrix arithmetic.

This builds on Bui, Pratt and Zaharescu (BPZ),
[Power savings for counting solutions to polynomial-factorial equations,
Adv. Math. 422 (2023), 109021](https://doi.org/10.1016/j.aim.2023.109021).
The [primary preprint](https://arxiv.org/html/2204.08423v1) was inspected
at Remark 1.4, §§3–7 and §8(1),(5). In particular, BPZ already proposes
using more than three solutions in a related approximate-equation problem.
The new deductions below are the weighted box, a specific five-function
budget and the uniform interval argument; they are not attributed to BPZ.
Their stated optimized exponent is 12 sqrt(2)-16+epsilon, about 0.970563.
A literature search did not establish that the present proof is globally novel.
The comparison is only with the cited paper.

## 2. Integrality and a degree-weighted box (D3.11)

Let r>=2 be an integer, 0=J_0<J_1<...<J_(t-1)=B, and

$$
Q_J(z)=\prod_{j=1}^J(1-jz),\qquad f_J(z)=Q_J(z)^{-1/r}.
$$

All branches have constant term 1 at the origin. Put
g_J(w)=f_J(r^2 w), and T=2r^2 B.

The coefficient of w^k in (1-r^2 j w)^(-1/r) is

$$
j^k r^k\thinspace\frac{\prod_{u=0}^{k-1}(1+ru)}{k!}.
$$

It is integral: for a prime p|r, v_p(r^k)>=k>=v_p(k!);
for p not dividing r, among u=0,...,k-1 at least floor(k/p^a)
satisfy 1+ru=0 mod p^a, for every a>=1. The empty product is 1.
Convolving gives integer coefficients b_(J,v) of g_J. Since
(1/r)_k/k!<=1, composition counting gives

$$
|b_{J,v}|\le (r^2B)^v {v+J-1\choose J-1}\le 2^B T^v
$$

for J>=1; J=0 is the constant series and satisfies the same bound.

Take d>=1, 1<=m<t(d+1), and write u=t(d+1), delta=u-m,
C=t(d+1)2^B+1. For a positive integer X consider all arrays
0<=a_(i,k)<=X T^k, 0<=i<t, 0<=k<=d. The number of arrays is
at least X^u T^(t d(d+1)/2).
Map each array to the first m integer Taylor coefficients of
sum_i (sum_k a_(i,k)w^k) g_(J_i)(w). The coefficient in row v
is nonnegative (all these b's are nonnegative) and at most
t(d+1)2^B X T^v. Therefore that row takes at most C X T^v values,
and the entire output takes at most C^m X^m T^(m(m-1)/2) values.
No independence assumption on the rows is needed.

If

$$
X^\delta > C^m T^{m(m-1)/2-t d(d+1)/2},                 \tag{1}
$$

two distinct arrays collide. Their difference gives integer
polynomials U_i, not all zero, whose coefficients satisfy
|[w^k]U_i|<= X T^k and whose form has order at least m.
Set

$$
P_i(z)=r^{2d}U_i(z/r^2),\quad R(z)=\sum_iP_i(z)f_{J_i}(z).
$$

The P_i are integral, with degrees <=d and coefficients bounded by
r^(2d) X T^k. Both each P_i f_{J_i} and their sum have coefficient
bounds H T^v with H=C r^(2d) X, by convolution. In particular
R has its first m Taylor coefficients zero. This argument uses
actual variable boxes, not an unjustified application of uniform
Siegel's lemma to a nonintegral matrix.

### Exact five-function specialization

Take t=5, m=3d, delta=2d+5, X=C^2 T^d. The exponents in the ratio
of the input lower bound to the output upper bound are
2 delta - m=d+10 and

$$
d\delta+\tfrac52 d(d+1)-\tfrac12 m(m-1)=9d.
$$

Thus (1) holds strictly. We obtain a nonzero polynomial vector with

$$
\operatorname{ord} _ 0 R\ge 3d,\qquad
 |[z^v\rbrack(P_i f_{J_i})|,\ |[z^v]R|
 \le H T^v,\qquad H=r^{2d}C^3 T^d.                    \tag{2}
$$

This construction is not maximal order. It buys sufficient height
control instead of insisting on the degree-independent exception
budget of the earlier D3.8 theorem.

### General asymptotic tradeoff

For fixed t and 2<q<t, choose m=floor(qd). The logarithm of the
minimal X sufficient for (1) is bounded by

$$
\log X\le a_t(q)d\log T+O_{t,q}(d+B+\log(d+1)+\log T),
 \quad a_t(q)=\max\lbrace0,(q^2-t)/(2(t-q))\rbrace.
$$

This follows by taking logarithms of (1), choosing an integer above
the indicated real threshold (and >=1), and using m=qd+O(1).
The error estimate is uniform for d>=1 with fixed t,q.
For B<=N^theta and d proportional to N, the evaluation proof below
can work if q(1-theta)-2>2a_t(q)theta. Optimizing yields

$$
\theta_{\rm height}(t)=\frac{(\sqrt{t-1}-1)^2}{t},
 \qquad q=1+\sqrt{t-1}.
$$

Indeed for q^2>=t, (q-2)/(q+2a)=(q-2)(t-q)/(t(q-1)),
whose derivative vanishes at q-1=sqrt(t-1); for q^2<=t,
the ratio is (q-2)/q and increases. For t=3 the saving is
1-2sqrt(2)/3=0.0571909..., compared with the BPZ optimized
saving 17-12sqrt(2)=0.0294373.... The three-function
height bound alone thus already supplies a better exponent
2sqrt(2)/3+epsilon under the same general evaluation framework.
The five-function proof below avoids relying on this optimization.

## 3. Independence, a polynomial rank certificate, and denominators

For any active subset I of indices for which P_i is nonzero, write
s=|I|, h_i=P_i f_{J_i}, S=s(s-1)/2. These h_i are independent over
constants. In fact the f_J are independent over C(z): clear denominators
and examine a polynomial relation at the largest branch point index
J with nonzero coefficient. Every lower-index term is analytic near
1/J after continuing from the real interval to its left; the largest
term has local exponent integer minus 1/r. Raising a purported
identity to the r-th power gives incompatible orders of vanishing
modulo r, or an immediate contradiction if the lower-index sum is
identically zero. If J=0 alone, independence is trivial.
This also shows that R from (2) is not identically zero.

Let W be the ordinary Wronskian of the active h_i. Analytic independence
implies W is not identically zero (the quotient-and-derivative
induction of D3.4, or echelonization of analytic jets).
A simple polynomial certificate suffices for the counting proof:

$$
D(z)=r^S Q_B(z)^S\thinspace W(z)/\prod_{i\in I} f_{J_i}(z).
$$

The normalized logarithmic derivatives are sums of rational simple
poles with denominator r Q_B. By induction the normalized kth
derivative has denominator dividing r^k Q_B^k, with an integral
polynomial numerator of degree at most d+k(B-1). To see the
degree increment, write A_k=r^k Q_B^k h_i^(k)/f_i; then
A_(k+1)=r Q_B A_k'+(r Q_B f_i'/f_i-r k Q_B') A_k.
Hence D is a nonzero integer polynomial of degree at most
s d+S(B-1). In the five-function case this is <=5d+10B.
A sharper pole and origin reduction is recorded separately in D3.14;
the weaker bound here is enough and avoids dependence on that result.

At any alpha=1/n, n>B, let a=ord_alpha D. The derivative matrix
with rows k=0,...,a+s-1 has rank s. Otherwise a nonzero constant
combination of its columns would vanish to order at least a+s.
Replace a column having nonzero coefficient by that combination.
The determinant would then vanish to order at least a+1, a contradiction.
Here the other factors in D are nonzero at alpha, so its order equals
the order of W. This includes s=1; the high-order construction
actually precludes a single active component, but no full-support
claim is needed. It is important not to require all five P_i nonzero.

Use Hasse derivatives and normalize by Q_B rather than a factorial:

$$
A_{i,k}(z)=Q_B(z)^k\frac{(P_i f_{J_i})^{(k)}(z)}
                           {k! f_{J_i}(z)}.
$$

For each k, r^(2k) A_{i,k} is an integer polynomial of degree
<=d+k(B-1). This follows by extracting the coefficient of u^k from

$$
P_i(z+u)\prod_{j<=J_i}
 \left(1-\frac{j u}{1-jz}\right)^{-1/r}.
$$

A term with P_i derivative order v contributes degree
<=d-v+kB-(k-v)=d+k(B-1) after Q_B^k clearing; its denominators
divide r^(2(k-v)), by the coefficient integrality proved in §2.
For k<=K, therefore

$$
Z=r^{2K} n^{d+KB}
$$

is a common positive integer denominator at z=1/n. Row scaling
by nonzero Q_B(alpha)^k/k! and column scaling by nonzero f_i(alpha)
preserve rank.

## 4. Prescribed five-index patterns (D3.12 and D3.13)

We give the general polynomial proof, with Brocard a direct special case.
Fix r>=2, nonzero integer s_0 and an integer polynomial F of degree r.
It suffices to treat a positive leading coefficient a, positive s_0,
positive root variable x, and zero coefficient of x^(r-1). To justify
the last restriction for arbitrary F=a X^r+b X^(r-1)+... with a!=0,
put y=r a x+b and G(y)=(r a)^r F((y-b)/(r a)). This is integral,
has zero coefficient of y^(r-1), and the multiplier becomes
(r a)^r s_0. Separate the signs of y, replace y by -y when necessary,
and multiply both sides by -1 when necessary. Cases with opposite
leading and multiplier signs have bounded roots and finitely many
indices; the finitely many small indices may always be absorbed into
constants. For each admissible index choose any positive root. All
constants below may depend on the fixed normalized polynomial and
multiplier.

Let N be large, N<=L<=2N, and restrict n to the half-open interval
[L,L+N/100) intersected with [N,2N). Fix four positive distinct offsets

$$
0<\beta_1<\beta_2<\beta_3<\beta_4\le N^{1/6},
 \qquad r\mid\beta_i.
$$

Take beta_0=0, J_0=0 and J_i=beta_i-1, B=J_4. Each pattern occurrence
is an n for which s_0(n-beta_i)!=F(x_i), i=0,...,4, with x_i positive
integers; write x=x_0. All n-beta_i are positive for large N.
We claim that the number of such starts is at most 1000 B, uniformly
in the offsets and L for all sufficiently large N. The constant 1000
is deliberately loose.

### Rational approximations from the factorial identities

For i>=1 put alpha=1/n and p_i=n^(beta_i/r)x_i, an integer; p_0=x.
Then

$$
f_{J_i}(\alpha)^r=\frac{n^{\beta_i}}{n!/(n-\beta_i)!}.
$$

For Brocard (r=2, F(x)=x^2-1, s_0=1) the exact identity is

$$
p_i^2-x^2 f_{J_i}(\alpha)^2
   =n^{\beta_i}(1-1/(n!/(n-\beta_i)!)).
$$

In particular |p_i-xf_{J_i}(alpha)|<=n^beta_i/x.
For general normalized F=a x^r+O_F(x^(r-2)), large positive x_i
satisfy x_i asymptotic to (s_0(n-beta_i)!/a)^(1/r), and
uniformly for beta_i<=N^(1/6),

$$
\log x=(n/r)\log N+O_F(N),\qquad
 x_i=x^{1+o(1)},\qquad n^{\beta_i}=x^{o(1)}.
$$

The middle relation follows by bounding the change of log factorial
by beta_i log(2N)=o(N log N). Subtracting the two leading-power
identities gives

$$
p_i^r-(x f_{J_i}(\alpha))^r
   =O_F(n^{\beta_i}x_i^{r-2}+f_{J_i}(\alpha)^r x^{r-2})
   =x^{r-2+o(1)} O_F(1).
$$

All quantities are positive, f_{J_i}(alpha)>=1 and
f_{J_i}(alpha)^r<=exp(O(B^2/N))=O(1), so division by
the sum of r monomials in the difference of powers proves

$$
\max_i |p_i-x f_{J_i}(\alpha)|\le x^{-1+o(1)}.       \tag{3}
$$

The o(1) is uniform over the chosen offsets and interval, with F,s_0 fixed.

### One weighted construction serves all occurrences

Set d=floor(4L/(5r)), and choose the five polynomials from (2).
They depend on the offsets and L, not on the eventual occurrence n.
Since B<=N^(1/6), T=2r^2 B and

$$
\log H\le \tfrac16 d\log N+O_{r}(N),                \tag{4}
$$

uniformly. Suppose the number h of occurrences exceeds 1000 B.
By summing orders of D over the h distinct reciprocal points, some
occurrence has a<= (5d+10B)/h. Set K=a+s-1. Thus

$$
KB \le (5d+10B)/1000+4B
 \le 0.008 N/r+o(N) \le N/(100r)
$$

for sufficiently large N (r fixed). Also K<=KB as B>=1.
The second inequality uses L<=2N and B=o(N). The rank assertion
in §3 applies at this occurrence.

Let alpha=1/n. On the complex disk |z-alpha|<=1/N, |z|<=2/N.
The coefficient bounds (2) and 2T/N<1/2 give

$$
|P_i(z) f_{J_i}(z)|\le 2H,\qquad
 |R(z)|\le 2H(2T/N)^{3d}.
$$

Cauchy's coefficient estimate on that disk, and the inequalities
0<Q_B(alpha)<=1 and f_i(alpha)>=1, give for k<=K

$$
|A_{i,k}(\alpha)|\le 2H N^k,\qquad
 \left|\sum_i A_{i,k}(\alpha) f_i(\alpha)\right|
 \le 2H N^k(2T/N)^{3d}.                            \tag{5}
$$

Here f_i abbreviates f_{J_i}. The functions are analytic on a
neighborhood of the disk, since 2/N<1/B. Cauchy uses Hasse derivatives,
so no k! growth is being dropped. No assumption K=o(N) is made;
the cost K log N is included below, including when B is fixed.

The active vector (p_i) is nonzero (each p_i>0). Rank s implies some
row k<=K has nonzero dot product with this vector. By §3

$$
1\le \left|Z\sum_i A_{i,k}(\alpha)p_i\right|.
$$

But (3) and (5) bound the right side by the sum of

$$
10ZH N^K x^{-1+o(1)},\qquad
 2ZH N^K x(2T/N)^{3d}.
$$

Using (4), log Z<=(d+KB)log N+O_r(N), and
log(2T/N)<=-(5/6)log N+O_r(1), the logarithms of these
two bounds, divided by log N, are at most

$$
\tfrac76d+KB+K-n/r+o(N),\qquad
 n/r-\tfrac43d+KB+K+o(N).                            \tag{6}
$$

All errors are uniform in the stated range; in particular
KB=O(N), K=O(N), and Stirling's O(N) error divided by log N is o(N).
Since KB+K<=N/(50r), d=4L/(5r)+O(1), and L<=n<L+N/100,
the two leading quantities in (6) are bounded respectively by

$$
-L/(15r)+N/(50r)+o(N)
 \le -7N/(150r)+o(N),
$$

$$
-L/(15r)+3N/(100r)+o(N)
 \le -11N/(300r)+o(N).
$$

Both go to minus infinity linearly in N. Thus the original two
positive upper bounds tend to zero uniformly, contradicting the
nonzero integer. This proves the claimed pattern bound, including
the endpoint beta_4<=N^(1/6); no epsilon loss is hidden in it.

## 5. From a fixed pattern to a uniform interval bound

Consider any interval I of length H>=1 contained in [N,2N),
N sufficiently large and H<=N. Put M=floor(H^(1/6)); it is at
least 1, at most N^(1/6), and comparable to H^(1/6).
Partition the ordered solution indices in I into disjoint consecutive
blocks of 4r+1 indices, leaving at most 4r unused. If a block has
span >M, its interval is disjoint from the other block intervals;
there are at most H/M such blocks. Every remaining complete block
contains at least five indices of one residue class modulo r.
Choose five and take the largest as n. Their four backward gaps
are positive distinct multiples of r at most M, and thus determine
one of at most M^4 patterns. Distinct blocks give distinct n.

Divide [N,2N) into at most 101 half-open windows of length N/100
(the integer rounding can instead be absorbed by using a real L;
only d is required to be an integer). §4 bounds each fixed pattern
by 1000 B<=1000 M in each window. If M is too small to contain
four distinct positive multiples of r there are simply no such
patterns. Consequently

$$
\operatorname{card}\lbrace\text{solution indices in I}\rbrace
 \ll_r 1+H/M+M^5\ll_r H^{5/6}.
$$

The onset N_0 may depend on F,s_0 but is uniform in H and I.
Bounded N are absorbed into the implied constant. Summing dyadically
proves the global O(X^(5/6)) bound. For an arbitrary interval
(Y,Y+H], if Y>=H>=1 use at most two dyadic intervals with N comparable
to Y and apply the local result (subdividing if necessary). If Y<H,
the global bound through 2H suffices. Thus the bound is uniform
over all starting indices, not just intervals longer than a specified
power of N. A finite set of sign-normalized polynomials from §4
does not change the exponent.

This proof uses only the crude rank certificate of §3. It does not
depend on the previous sharp degree-one ECT intervals, on the
maximal-order finite computations, or on abc.

## 6. Optimization boundary and open directions

For fixed t functions and order qd, the same rank accounting
gives O(B) occurrences per fixed pattern when B<=N^theta,
theta strictly below theta_height(t). In the two inequalities
analogous to (6), choose d proportional to L/r between
1/(q(1-theta)-a theta-1) and 1/(1+a theta), then shorten the
relative window and enlarge the constant in the pattern bound
to preserve a fixed positive margin. Group (t-1)r+1 indices
and sum over at most M^(t-1) patterns: cost H/M+M^t.
For a global interval, theta is therefore limited by both
theta_height(t) and 1/(t+1). The integer endpoint is usable when
the height inequality has strict slack, as explicitly shown for t=5.

| functions t | optimal height saving | pattern-count saving ceiling |
|---:|---:|---:|
| 3 | (sqrt(2)-1)^2/3 = 0.05719... | 1/4 |
| 4 | (sqrt(3)-1)^2/4 = 0.13397... | 1/5 |
| 5 | 1/5 | 1/6 |
| 6 | (sqrt(5)-1)^2/6 = 0.25464... | 1/7 |
| >=7 | increasing height ceiling | <=1/8 |

Five functions optimize this particular construction plus crude
pattern counting. More functions alone are not a route to a
better exponent. A sharper occurrence bound o(B), a method that
uses several short independent Padé forms without paying B times
the derivative order in the denominator, or genuinely near-maximal
controlled-height forms would change this balance.
For example, if a five-function construction could give O(1)
occurrences per pattern while keeping the height range theta<1/5,
the combinatorial cost would become H/M+M^4 and the saving could
approach 1/5. This is a target, not a result.

## 7. Self-audit and limitations

- Integer box collision: compared product of input ranges with
  the product of individual integer row ranges; strict surplus is
  C^(d+10) T^(9d). Scaling back by r^(2d) makes all polynomial
  coefficients integral. Reconstruction is not via fractional
  box variables.
- Independence: use the largest branch point and clear rational
  denominators; omit inactive columns. Wronskian nonzero is not
  assumed merely from generic numerical rank.
- Evaluation rank: use the actual multiplicity, at a nonzero
  regular reciprocal. No bound at the origin is asserted.
- Common denominators: Hasse derivatives have denominators
  r^(2k), degree <=d+k(B-1), not just d+k. Both KB and K are
  retained in (6).
- Endpoint: the rank cost is bounded by a fixed small fraction
  of N/r, not incorrectly called o(N) when beta_4 is fixed.
- Uniformity: d is chosen before selecting n, on a fixed relative
  window. The same coefficient and rank bounds hold for every
  occurrence. Short intervals do not require a separate Stirling scale.
- Combinatorics: count disjoint blocks, not all five-tuples; every
  selected occurrence is distinct and the number of patterns is <=M^4.
- The proof remains an author-checked research candidate. No independent
  review or new Lean build is claimed. The environment has no prior
  local checkout, workspace-wide rules, pinned Lean executable, or
  subagent tool. The branch was read and updated through authenticated
  GitHub. See the draft auxiliary scalar file and exact arithmetic
  experiment; neither verifies this analytic proof.
- Even if independently confirmed, this does not prove finiteness,
  eliminate an isolated fourth solution, or yield an explicit
  numerical all-index cutoff. No priority claim is made.
