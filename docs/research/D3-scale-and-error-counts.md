# D3.21–D3.22 — scale-dependent interval bounds and near-power errors

Date: 2026-12-10. Status: heuristic; written arguments and author self-audit
only. No abc input and no independent referee. The preceding D3.12–13
5/6 bound remains a proof candidate. These results refine its local
consequences and generalize it, not reduce the general global exponent.

Source: Bui, Pratt and Zaharescu,
[Power savings for counting solutions to polynomial-factorial equations,
Adv. Math. 422 (2023), 109021](https://arxiv.org/html/2204.08423v1).
Read Theorem 1.1, Remark 1.4, §§3,4,7 and especially §8(5),
which proposes power savings for near-power equations without specifying
the error-to-saving function. We supply a quantitative candidate using
the D3.11 weighted boxes. No novelty beyond comparison to this paper
is asserted.

## 1. Master height and pattern bound

Fix r>=2, mu>0, t>=2 with t>b=1+1/mu, and choose

$$
b<q<t,\quad a=\max(0,(q^2-t)/(2(t-q))),\quad
 0<\theta<\frac{q-b}{q+b a}.
$$

Suppose at every index n in a set S there is a positive integer x
satisfying

$$
|s_0 n!-a_0 x^r|\le C_0 x^{r-1-\mu},
$$

with fixed positive real constants a_0,s_0,C_0. Only integer x
is required here; the constants can be real. This includes a fixed
depressed integer polynomial of degree r with its next nonzero
term of degree at most r-1-mu, and a fixed multiplier.
For an arbitrary fixed polynomial of degree r, normalize by
translation, denominator clearing and splitting signs as in D3.13,
which gives mu=1. The stronger lacunary claims apply to the
normalized polynomial with the displayed missing coefficients.

At a fixed pattern of t indices n,n-beta_1,...,n-beta_(t-1)
with distinct positive beta_i divisible by r, largest beta<=N^theta,
and n in [N,2N], put J_i=beta_i-1 and p_i=n^(beta_i/r)x_i,
p_0=x. If R_i=n!/(n-beta_i)!, then f_{J_i}(1/n)^r=n^beta_i/R_i.
Since beta_i=o(N), log x=(n/r)log N+O(N) and x_i=x^(1+o(1))
uniformly. Subtract the two power approximations:

$$
|p_i^r-(x f_{J_i}(1/n))^r|
 \ll n^{\beta_i}x_i^{r-1-\mu}
          {}+ f_{J_i}(1/n)^r x^{r-1-\mu}
 =x^{r-1-\mu+o(1)}.
$$

The exponents in the last expression are valid also when
r-1-mu is negative, since log x_i/log x->1. Also
log f_{J_i}(1/n)=O(B^2/N)=o(N) for theta<1.
Dividing by the sum of monomials in the difference of positive
rth powers (at least x^(r-1)) gives E<=x^(-mu+o(1)).
All constants depend only on the fixed data.

For each pattern in a window [L,L+eta N] contained in [N,2N],
choose d=floor(lambda L/r), m=floor(qd), with lambda chosen
strictly between

$$
\frac{1}{q(1-\theta)-1-a\theta}
 \quad\text{and}\quad
 \frac{\mu}{1+a\theta}.                              \tag{1}
$$

The height hypothesis is precisely the strict inequality making
this possible. By D3.11,
log H/(d log N)<=a theta+o(1) uniformly over all B<=N^theta.
The error terms from log C, rounding, and r^(2d) are o(d log N).
If the number h of occurrences exceeds C_1 B for a sufficiently
large fixed C_1, averaging the residual Wronskian order using
D3.17 (2)–(3) gives KB/d<=t/C_1+o(1) (a cruder degree bound
td+S_t B suffices). Use D3.17's exact evaluation inequality (5).
Ignoring the arbitrarily small overheads eta N and t d/C_1,
its two logarithms divided by log N are bounded by

$$
(1+a\theta)d-\mu L/r,\qquad
 L/r-(q(1-\theta)-1-a\theta)d .
$$

They have strict negative margins by (1). First choose eta>0
small enough, then C_1 sufficiently large, and finally N sufficiently
large in the fixed data. The errors E<=x^(-mu+o(1)) are uniform.
This contradicts a nonzero integer. Summing over O_eta(1) relative
windows, every such fixed pattern occurs O(B) times in [N,2N].

A fixed parameter theta can be decreased at will; there is no
need for theta<=1/2 here since beta=o(N) and log f_i=o(log x).
The counting applications below use theta<=1/(t+1) anyway.

## 2. Interval envelope (D3.21)

For an interval I of length 1<=H<=N inside [N,2N], choose a
positive integer M<=N^theta. In disjoint consecutive blocks
of (t-1)r+1 solution indices, discard a final incomplete block.
Blocks of span >M number at most H/M. Every remaining block
contains t indices of one residue class modulo r, determining
one of at most M^(t-1) backward-gap patterns. Their endpoints
are distinct between different blocks. By §1 each pattern has
O(M) occurrences. Therefore

$$
|S\cap I|\ll 1+H/M+M^t.
$$

Choosing M comparable to min(H^(1/(t+1)),N^theta) gives

$$
\boxed{|S\cap I|\ll 1+\max(H^{t/(t+1)}, H N^{-\theta}).} \tag{2}
$$

For H=N, a saving theta is valid whenever theta<=1/(t+1)
and the height condition is strict. The equality at the
pattern endpoint is permitted if the height condition has slack.
For uniform intervals not inside one dyadic block, split into
at most two dyadic intervals when Y>=H, or use the global
dyadic sum when Y<H. This extends the global-exponent form
to arbitrary intervals as in D3.13.

For Brocard mu=1, optimal height saving with t functions is
theta_t=(sqrt(t-1)-1)^2/t (D3.11), with q=1+sqrt(t-1).
Use t=3,4,5 and take any fixed strict theta below the respective
height ceiling (the five-function endpoint 1/6 has slack).
For H=N^eta, 0<=eta<=1, and any fixed epsilon>0, we get
O(N^(E(eta)+epsilon)), where

$$
A_3=1-2\sqrt2/3,\quad A_4=1-\sqrt3/2,
$$

$$
E(\eta)=
 \begin{cases}
 3\eta/4,&0\le\eta\le4A_3,\\
 \eta-A_3,&4A_3\le\eta\le5A_3,\\
 4\eta/5,&5A_3\le\eta\le5A_4,\\
 \eta-A_4,&5A_4\le\eta\le6A_4,\\
 5\eta/6,&6A_4\le\eta\le1.
 \end{cases}
$$

This is the minimum of the three maxima in (2), allowing an
epsilon for the strict height endpoint. The breakpoints are
approximately .22876, .28595, .66987, .80385. More functions
do not improve this envelope through (2), since t/(t+1)>=6/7
for t>=6 while the five-function bound has exponent 5 eta/6.
At eta=1 the previous global 5/6 candidate is unchanged.

### Subpower intervals: a logarithmic refinement

For H=N^o(1) with H>=1, use D3.18 in the single relative window
I of length H=o(N), with t=3 and mu=1. Uniformly for M<=H, the
fixed triple count is O(B log(8B)/log N), *without* an additive 1
in the bound; if the upper bound is below 1, there is no pattern.
The same disjoint-block argument gives

$$
|S\cap I|\ll 1+H/M+M^3\log(8M)/\log N .
$$

For H>=1 choose M between 1 and H (integer rounding changes
bounds by a factor at most 2), comparable to
min(H,(H log N/log(8H log N))^(1/4)).
If the second expression exceeds H, use M=floor(H) and
H^4 log(8H log N)<=H log N, so the final term is bounded.
If H=1 the trivial count applies. Otherwise this yields

$$
|S\cap I|\ll
 1+H^{3/4}\left(\frac{\log(8H\log N)}{\log N}\right)^{1/4}.
$$

The logarithmic cluster exclusion D3.19 gives separately
O(1+H log log N/log N) by partitioning into intervals of
length c log N/log log N for fixed c<1/48.
Taking the smaller of these estimates gives a stronger subpower
envelope. All asymptotics are along H=N^o(1), or uniformly with
a fixed upper bound H<=N^eta(N), eta(N)->0.
For polynomial H, use (2), not the subpower formula.

## 3. Near-power saving as a function of approximation error (D3.22)

Section 1 applies directly to the set

$$
|n!-x^r|\le C x^{r-1-\mu},\quad x\in\mathbb Z_{>0},
$$

for fixed C>0 and mu>0. For a fixed integer polynomial with
a gap of k>=2 degrees from the leading to the next nonzero term
(after normalization), use mu=k-1. Thus the improvement
covers equations beyond Brocard's square-plus-one.

For any t>b=1+1/mu, define the ceiling

$$
\Theta_t(\mu)=\sup_{b<q<t}\frac{q-b}{q+b\max(0,(q^2-t)/(2(t-q)))}.
$$

Every saving theta<Theta_t(mu) with theta<=1/(t+1) is obtainable
by §1–2. The supremum over q has an explicit maximizing point

$$
q_\ast=\frac{t(b-1)+\sqrt{t(t-1)(b^2-2b+t)}}{t+b-2}.
$$

Indeed on q^2<=t the ratio is 1-b/q and increases.
On q^2>t it is 2(q-b)(t-q)/[(b-2)q^2+2tq-bt].
Its derivative has sign opposite to
(t+b-2)q^2+2t(1-b)q+t(b-t).
This quadratic has one positive and one negative root
(t>b, b>1), and the ratio is positive in (b,t) and tends
to zero at both endpoints. If b<sqrt(t), at sqrt(t) the
quadratic equals 2t(b-1)(1-sqrt(t))<0. Hence q_* is in the
second region and is the maximum. This gives a closed formula
for optimizing the height part.

Examples with exact rational q, theta and strict height margin
q-b-theta(q+b a)>0 are listed below. The nine rows were checked
independently by the two scalar inequalities in (1).

| mu | t | q | theta | Counting exponent 1-theta |
|---:|---:|---:|---:|---:|
| 1/20 | 51 | 30 | 1/52 | 51/52 |
| 1/10 | 27 | 16 | 1/28 | 27/28 |
| 1/4 | 12 | 7 | 1/13 | 12/13 |
| 1/2 | 7 | 13/3 | 3/25 | 22/25 |
| 1 | 5 | 3 | 1/6 | 5/6 |
| 3/2 | 4 | 5/2 | 1/5 | 4/5 |
| 2 | 4 | 7/3 | 1/5 | 4/5 |
| 3 | 3 | 39/20 | 1/4 | 3/4 |
| 4 | 3 | 19/10 | 1/4 | 3/4 |

For the Brocard near-square condition |n!-x^2|<=C (n!)^alpha
with 0<=alpha<1/2, take mu=1-2alpha, after enlarging C by
a fixed factor, since x^2 is asymptotic to n!. The row mu=1
includes the original shift one; mu=1/2 treats shifts of size
(n!)^(1/4). The rows mu>1 are useful for higher-degree lacunary
polynomials, not for Brown pairs (where mu=1).

A simple explicit saving valid for every 0<mu<=1 is

$$
\theta=\frac1{\lceil3(1+1/\mu)\rceil+1}.
$$

Choose t=ceil(3b), q=3b/2. Then
a<=3b/4 and the height ratio >=2/(3b+6)>1/(3b+1)>=1/(t+1)
for b>=2. Thus the pattern endpoint is valid.
This answers the quantitative parameter question in BPZ §8(5)
within the proposed proof, rather than merely asserting existence
of some unspecified positive saving.

As mu->0+, the supremal saving from this particular box/pattern
scheme is asymptotic to (sqrt(2)-1)mu. To check: set b=1+1/mu
and t/b->lambda>1. The maximizing q_*/b->2lambda/(lambda+1).
Substitution gives
b Theta_t(mu)->(lambda-1)^2/(2lambda).
Meanwhile b/(t+1)->1/lambda. Their minimum is maximized at
lambda=1+sqrt(2), where both equal sqrt(2)-1.
If t/b->infinity, the pattern ceiling times b tends to zero.
If t/b->1, write q in (b,t); q^2-t>=b^2-t is of order b^2,
and b Theta<=2(q-b)(t-q)/(q^2-t) ->0, uniformly.
Every sequence of parameters can thus be reduced to the
bounded-ratio limits or these two boundary cases. Integer t
rounding is negligible for the lower bound. This is only
optimality inside the displayed height construction and
pattern count, not an optimal result for the Diophantine problem.

## 4. Remaining obstacles

There is no improved general global exponent below 5/6 in
this note. Local spacing and lacunary/near-power error estimates
are separate advances. To remove the O(B) occurrence cost,
see the full approximant-module basis experiment in the
companion note. The analytic proofs remain heuristic under
the repository's independent-review convention. All numerical
examples are exact rational arithmetic, not verified claims
about individual Brown solutions.
