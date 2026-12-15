# D3.17–D3.20 — near-maximal weighted Padé forms and pointwise exclusion

Date: 2026-12-10; parent 8885c53bfb4ca8539bc2355b49d065520560f3e2.
Status: heuristic (complete written proofs; author self-audit only).
All deductions here are unconditional, without abc or announced conjectures.
No independent AI referee or Lean build is available in this environment.

Subsequent review on `research/side-pade-triple-cutoff`: the finite lemma
in Section 1 is now recorded separately as reviewed claim D3.26; the
explicit triple cutoff D3.20 follows from the stronger reviewed exponent-64
theorem D3.27. The asymptotic claims D3.17–D3.19 remain `heuristic`.
See [the proof](D3-explicit-triple-cutoff.md) and
[the independent review scopes](D3-triple-cutoff-reviews.md).

The earlier D3.11–13 weighted five-function argument was rechecked:
the integer box exponent, depressed-polynomial normalization, Taylor
integrality, nonzero active columns, Hasse denominator, Cauchy disk,
negative margins, and disjoint-block combinatorics are consistent.
This is not an independent review; D3.12–13 retain their previous status.
For context, BPZ [Theorem 1.1, Remark 1.4 and §§5–8](https://arxiv.org/html/2204.08423v1)
were read again. Their method counts occurrences of fixed patterns;
the pointwise bounds below retain the origin multiplicity explicitly.
No worldwide novelty or priority claim is made.

## 1. A reusable finite integer inequality (D3.17)

Let r>=2, t>=2, 0=J_0<...<J_(t-1)=B, and

$$
Q_J(z)=\prod_{j=1}^J(1-jz),\quad f_J=Q_J^{-1/r},
 \quad T=2r^2 B,\quad C=t(d+1)2^B+1.
$$

Use the real-positive branches at real z<1/B. Write d>=1,
t-1<=m<t(d+1), and

$$
\delta=t(d+1)-m,\quad
 A=m(m-1)/2-td(d+1)/2.
$$

By D3.11, if a positive integer X satisfies

$$
X^\delta>C^m T^A,
$$

there is a nonzero integer polynomial vector P with degrees <=d and
R=sum P_i f_i of order at least m, such that every component and R
has coefficient bound H T^v, H=r^(2d) C X. For the near-maximal
regime A>0, take X=floor((C^m T^A)^(1/delta))+1, so that

$$
\log H\le 2d\log r+\log C+\log 2+
                    (m\log C+A\log T)/\delta.           \tag{1}
$$

If A can be negative use X=floor(max(1,(C^m T^A)^(1/delta)))+1
and take the positive part of the exponent in (1).

Omit identically zero components; there are s<=t active functions.
They are independent over constants by the largest branch point
argument (D3.11–13). Their Wronskian W, divided by the product of
their f_i, has a nonzero polynomial numerator after multiplication
by r^S Q_B^S, S=s(s-1)/2. Its degree is <=sd+S(B-1). Replacing a
column by the sum shows origin order >=m-s+1. Consequently the sum
of multiplicities at any h distinct positive regular reciprocals
is at most

$$
D_{\rm res}=\delta-1+t(t-1)(B-1)/2.                    \tag{2}
$$

Indeed sd+S(B-1)-m+s-1 <= td+t(t-1)(B-1)/2-m+t-1.
This uses the older crude denominator clearing, not D3.14.
With the multicolumn pole reduction of D3.14, one can replace the
last term by ell-S_t, ell=sum_(i<j)(J_j-J_i), S_t=t(t-1)/2,
provided the active set is the full set; the crude bound is used
throughout this note.

For h>=1 reciprocals alpha_j=1/n_j, n_j>4T, one has
some point where the normalized Hasse derivative rows

$$
A_{ik}(\alpha)=Q_B(\alpha)^k
       \frac{(P_i f_i)^{(k)}(\alpha)}{k! f_i(\alpha)}
$$

have rank s by row order

$$
K=\lfloor D_{\rm res}/h\rfloor+t-1.                    \tag{3}
$$

The proof is the actual multiplicity rank lemma: a nonzero constant
combination of columns with order >=a+s contradicts Wronskian order a.
The common denominator is now retained in its exact degree form:

$$
Z=r^{2K} n^{d+K(B-1)},                                \tag{4}
$$

not n^(d+KB). This follows by extracting [u^k] of
P_i(z+u) product_(j<=J_i)(1-ju/(1-jz))^(-1/r):
after Q_B^k clearing and r^(2k) scaling the degree is <=d+k(B-1).
Use the disk |z-alpha|<=1/n, on which |z|<=2/n. The functions
are analytic, 0<Q_B(alpha)<=1 and f_i(alpha)>=1. Cauchy's
estimate and the coefficient bound give

$$
|A_{ik}(\alpha)|\le 2H n^k,\quad
 |\sum_i A_{ik}(\alpha)f_i(\alpha)|
           \le 2H n^k(2T/n)^m.
$$

For any integers x>=1 and p_i with p_0=x, put
E=max_i |p_i-xf_i(alpha)|. If the active p-vector is nonzero,
some row has a nonzero dot product with it. Combining (3) and (4)
gives the necessary inequality at at least one of the h points:

$$
\boxed{1\le 2H r^{2K} n^{d+KB}
              \big(t E+x(2T/n)^m\big).}                 \tag{5}
$$

If p_i>0 all active vectors are nonzero. For arbitrary rational
approximations with E<1 and x>=1 they are also nonzero when x>1.
The improvement over the loose bound in the previous note is the
cancellation of the derivative's n^k cost against the -k in
the cleared polynomial degree. Formula (5) holds for a single
point and for an averaged family. The same form must be used at
every point when h>1.

## 2. Pointwise simultaneous approximation (D3.17)

For fixed t,r and a positive numerator error exponent mu, put

$$
b=1+1/\mu,\quad S_t=t(t-1)/2,\quad
 \sigma=t/b-1,\quad c_{t,\mu}=\sigma^2/(4S_t).
$$

Assume t>b. For every fixed 0<c<c_(t,mu), there are constants
n_0,C_0>0, depending on t,r,mu,c, with the following property.
For all n>=n_0 and all distinct branch indices as in §1 satisfying

$$
B\log(2r^2 B)\le c\log n,
$$

there are no integers x>=n^(C_0(B^2+1)), p_0=x,p_1,...,p_(t-1)
such that

$$
\max_i |p_i-x f_{J_i}(1/n)|\le x^{-\mu}.               \tag{6}
$$

All bounds are uniform over the allowed indices and all such x.
The constants are existential here; §4 gives a separate explicit
Brocard cutoff. In the regime B log B=o(log n), (6) rules out
every exponent mu>1/(t-1) for sufficiently large denominators.

Proof (sequential form implies the uniform assertion).
If the conclusion were false, take a sequence of counterexamples
with n->infinity and D=log x/log n satisfying D/(B^2+1)->infinity.
Indeed failure for every n_0,C_0 allows n>=j and D>=j(B^2+1).
Set tau=log T/log n; B tau<=c implies tau->0 (if B bounded this
is immediate, otherwise B->infinity along a subsequence).
Choose a constant kappa>0 with S_t/kappa+kappa c<sigma; for
example kappa=sqrt(S_t/c). Put

$$
d=\lfloor(\mu+1)D/t\rfloor,\quad
 \delta=\lceil\kappa d\tau\rceil,\quad m=t(d+1)-\delta.
$$

For large n, d->infinity, d/(B^2+1)->infinity, delta>=1,
delta/d->0, m/d->t. Here (1) yields

$$
\log H/(d\log n)\le S_t/\kappa+o(1).
$$

To verify this without requiring d tau->infinity, note that
A<=S_t(d+1)^2 exactly (use m<=t(d+1)),
delta>=kappa d tau, and
(m/delta) log C/(d log n)
=O((B+log(d+1))/(d log T))=o(1).
The rounding contributes at most 1 to delta.
With h=1, (2)–(3) give K B/d<=kappa B tau+O_t((B^2+B)/d)
<=kappa c+o(1). Since K=O(d) and r is fixed, the 2K log r
term is o(d log n). The logarithms of the two terms in (5),
divided by d log n, are at most

$$
1+S_t/\kappa+\kappa c-\mu D/d+o(1),\qquad
 1+S_t/\kappa+\kappa c+D/d-t+o(1).
$$

Now mu D/d -> mu t/(mu+1)=t/b=1+sigma and
D/d-t -> -mu t/(mu+1). Both margins are strictly negative.
The nonzero integer in (5) is impossible. This proves the
sequential assertion, hence the stated uniform constants.

Consequence: for t>=3 and

$$
B\log(2r^2B)\le c\log n,\qquad
 c<1/(2t(t-1)^3),
$$

the t real numbers 1,f_(J_1)(1/n),...,f_(J_(t-1))(1/n)
are Q-linearly independent for all sufficiently large n.
Choose mu strictly between 1/(t-1) and 1/(t-2) with
c<c_(t,mu). If the Q-span dimension were <=t-1, select a basis
including 1; simultaneous Dirichlet pigeonholing of the at most
t-2 other basis numbers yields arbitrarily large common
denominators with errors O_n(x^(-1/(t-2))). Clear the fixed
rational coefficient denominators in the dependent coordinates;
the implicit constant can depend on that n. If the basis is all
rational, exact approximation works with multiples of denominators.
For irrational coordinates, denominators from Dirichlet must
be unbounded, since bounded denominators could not have errors
tending to zero. At each fixed n these approximations violate (6).
The constant need not be uniform in n for this last argument
because (6) applies to all sufficiently large x for each n.
For t=2, take mu>1 arbitrarily large: for c<1/4 the same argument
excludes rationality. This is a separate consequence of the
approximation theorem, not an assumption of evaluation independence.

## 3. Refined occurrence bound in the subpower regime (D3.18)

Fix r,t,mu as above. Let N tend to infinity, B=N^o(1), and
suppose h>=1 distinct n in a single window [L,L+o(N)] contained
in [N,2N], where N<=L<=2N. At each occurrence assume there is
an integer denominator x with

$$
\log x/\log N=(L/r)(1+o(1)),\quad E\le x^{-\mu+o(1)}
$$

uniformly over the points. The indices J_i are identical for the
whole window. Put tau_N=log T/log N and

$$
C_{t,\mu}=4S_t/\sigma^2=1/c_{t,\mu}.
$$

For every fixed epsilon>0, for sufficiently large N,

$$
\boxed{h<(C_{t,\mu}+\epsilon)B\tau_N.}                  \tag{7}
$$

If the right side is below one there is no occurrence.
The assertion is uniform along all sequences satisfying these
hypotheses; for an ordinary uniform estimate fix any upper bound
B<=N^eta(N) and window length<=N eta(N), with eta(N)->0, and
uniform approximation errors. This is not a claim for all h
points spread over [N,2N] with no small-relative-window restriction.

For proof assume h >= (C_(t,mu)+epsilon) B tau_N, set
kappa=2S_t/sigma and use §2's construction with
d=floor((mu+1)L/(rt)) and tau_N in delta. The height bound is
S_t/kappa+o(1), and by (2)–(3)

$$
KB/d\le\kappa B\tau_N/h+
                 O_t((B^2+B)/d)\le\kappa/(C_{t,\mu}+\epsilon)+o(1).
$$

We used h>=1 and B=N^o(1). The sum of the two costs is strictly
below sigma, since S_t/kappa=sigma/2 and
kappa/C_(t,mu)=sigma/2. At the selected n, log n/log N=1+o(1);
the use of n rather than N in (5) changes normalized exponents
by o(1) because KB=O(d), m=O(d). The same two negative budgets
as §2 give a contradiction. This proves (7).
For Brocard mu=1, the constant is 8t(t-1)/(t-2)^2.
In particular it is 48 for t=3, 24 for t=4, and 160/9 for t=5.
Fixed patterns (bounded B) eventually have no occurrences.
This is stronger locally than the O(B) occurrence bound.

## 4. Logarithmic clusters and an explicit three-index cutoff (D3.19–20)

Let n be the largest of t Brocard indices of the same parity, and
let beta_i be the distinct positive even backward gaps. Put
J_i=beta_i-1 and J_0=0. With x the largest-index Brown root and
p_i=n^(beta_i/2) x_i, the exact difference-of-squares calculation
in D3.11–13 gives

$$
|p_i-x f_{J_i}(1/n)|\le n^{\beta_i}/x .
$$

When B=max J_i=O(log n/log log n), this is x^(-1+o(1)),
since log x=(n/2)log n+O(n) and B^2=o(n).
Choose a fixed mu<1 sufficiently close to 1 in §2. For every
fixed t>=3 and c<(t-2)^2/(8t(t-1)), all sufficiently large n
have no t same-parity Brocard indices in a backward span
c log n/log log n. The inequality for B log T/log n follows
from B<=c log n/log log n. For an interval [Y,Y+c log Y/log log Y]
with large Y, the same statement applies at its largest member
(use a slightly larger c still strictly below the threshold).
Thus it contains at most 2(t-1) Brocard indices. In particular
the bound is FOUR indices for any c<1/48. For t=4 the constant
is 1/24; for t=5 it is 9/160; for t=6 it is 1/15.
The limit of the constants as t->infinity is 1/8, not a result
at t=infinity. Each assertion has t fixed. No pairwise gap
bound is claimed: two very close solutions need not violate this.
These are unconditional proof candidates, not a finite classification.

### Explicit version for two prescribed even gaps

Suppose beta_1<beta_2 are positive even integers, B=beta_2-1>=3.
The following fully explicit, conservative result follows from (5):

$$
\boxed{ n\ge (16 B)^{96 B}\ \Longrightarrow\space
    n,n-\beta_1,n-\beta_2\ \text{cannot all be Brocard indices}. } \tag{8}
$$

Proof. Put L=log n, t=3,r=2,T=8B,d=floor(17n/50),
delta=ceil(d/(4B)), m=3(d+1)-delta. The stated cutoff gives
L>=96B log(2T)>=864 (log(16B)>=log 48>3),
n>= (16B)^8, d>=10000 B^2, d>=339n/1000,
B+1<=n/1000. These elementary bounds follow from B>=3,
the floor loss <=1 and 16^8 B^8 >= (100000 B^2);
in particular n>=1000. We have m>= (35/12)d, m<t(d+1)
and m>=2. Also 2T/n<1/2.
With C=3(d+1)2^B+1, log C<=2L. Indeed d+1<=n and
C<=4n2^B, with log 4+B log 2<=L.
From delta>=d/(4B), m/delta<=13B, and A<=3(d+1)^2,
(1) yields

$$
\frac{\log H}{dL}
 \le\frac{1+2(1+13B)L}{dL}+\frac2L+
                \frac18(1+1/d)^2
 \le 29/10000+1/400+(1001/1000)/8 < 7/50.
$$

Here log 2<1 and log 4<2; all rounding is upwards.
For one point, (2)–(3) give K<=delta+3B-2
<=d/(4B)+3B, hence KB<=251d/1000 using d>=10000B^2.
The entire prefactor in (5) then satisfies

$$
\frac{\log(2H4^K n^{d+KB})}{L}
 \le d\left(1+7/50+251/1000+
                      (251/1000)/400+1/800\right)
 < (7/5)d.
$$

The x bound follows from the elementary integral for log(n!)
and n!<=n^n:

$$
499n/1000\le \log x/L\le501n/1000.
$$

For the lower bound log(n!)>=n log n-n+1; the upper
uses log(n!+1)<=n log n+log 2.
Moreover m(1-log(2T)/L)>=(35/12)(287/288)d >29d/10.
Using E<=n^(B+1)/x, the first term in (5) is at most

$$
3 n^{(7/5)d+B+1-499n/1000}\le3 n^{-22n/1000},
$$

and the second at most

$$
n^{501n/1000-(29/10-7/5)d}\le n^{-15n/2000}.
$$

Both are below 1/2 for n>=1000 (the second exponent is -7.5
at 1000, the first -22). This contradicts (5).
This gives a symbolic finite upper endpoint for every fixed
even-gap triple. It does NOT bridge the huge unsearched
interval or replace C5.6's much stronger gap-two/four pair theorem.

## 5. Evidence and limits

The main arguments use a uniform strict margin, not an
unjustified limit with B or t fixed when it is varying. The
pointwise result requires a denominator threshold and does
not assert an irrationality bound for small denominators.
The explicit scalar inequalities were checked by exact rational
arithmetic in the companion experiment; a Lean arithmetic draft
is recorded but not built. No independent review has occurred.
See D3-scale-and-error-counts.md for the interval envelope and
near-power consequences, and D3-approximant-modules.md for the
attempt to remove the derivative cost on polynomial spans.
