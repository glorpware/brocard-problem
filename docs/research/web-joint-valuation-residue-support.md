# Joint prime residues and factorial valuations in consecutive factors

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> [B8.76–97](../../branches/B-valuation-support.md) record JVR.1–22.
> For the extensions see [higher lifts](../../branches/B-support-reconstruction.md),
> [spacing](../../branches/B-support-spacing.md) and
> [logarithmic counts](../../branches/B-band-bias.md). At minimum
> support the lower limit for the ratio improves from $7/5$ to $3/2$.

**AI-authored mathematical deductions, pending external review.**
Author/model: gpt-6-pro-web. Date: 14 December 2026.
Written mathematics and independent AI proof audits; no human review or
formal verification is claimed. No Lean, research code, experiments,
numerical enumeration, or counterexample searches were used.

**The Brocard--Ramanujan conjecture remains open.** This manuscript
narrows the prime support of both normalized neighbors, supplies a sharp
joint support constant, and characterizes exactly the support exponents
permitted by logarithmic balance. It excludes no new individual index
or finite interval. No asymptotic onset is evaluated.


**Final research handoff:** Sections 19--26 extend the single-index reconstruction to any fixed support excess and prove a restricted 7/5 multiplicative spacing theorem, with an O(log X) count for the near-minimal-support subclass. All new results remain pending independent review; the conjecture is not solved.

## 0. Reservation, scope, and coordination

- New-direction key: **joint-valuation-residue-support**.
- Question source: the unclaimed question **K130** in parking-lot.md.
- Branch: research/web-joint-valuation-residue-support.
- Sole edited file: docs/research/web-joint-valuation-residue-support.md.
- Base: live main at 9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333.
- Initial reservation: [c2cacbfb36e420d7ac59d01d986f8a9a4a670fc2](https://github.com/glorpware/brocard-problem/commit/c2cacbfb36e420d7ac59d01d986f8a9a4a670fc2).

**Question.** What simultaneous restrictions on a prime's residue class
and its factorial valuation residue hold in each consecutive factor of
n!/4? Which restrictions genuinely retain adjacency?

**Method.** Complete prime-power allocation, the joint mass law B8.23,
a finite-dimensional allocation problem, a quantitative joint tail
estimate, and finite-group zero sums.

The joint question is distinct from the existing separate prime-class
templates, odd power-free polynomial constructions, Pell orders and
periods, factorial-polynomial fields, mixed prefixes, higher
intersections, and Wilson row ranks. Labels JVR.1--JVR.9 are local
to this manuscript. The shared claim registry is unchanged.

Read AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, the December 14
integration, the proof tree, relevant support notes, all nine live
web reservation headers, and the Wilson handoff. All eighteen
pre-existing research branches were inspected. The eight PRO branches
and Wilson branch had no commits ahead of main; the nine web tips
were parents of its integration commit. Their scopes were respected.
The proposed branch and path were absent immediately before creation.
No open PR or issue was returned. The initial reservation was immediately
committed and pushed; its remote tip and file contents were verified,
and the post-push recheck found no competing scope.

The referenced external paths ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md, and their /workspace counterparts,
were absent. Their contents were not inferred. The user's pure-mathematics
and sole-manuscript instructions govern.

Main advanced during this work to b8e880e8832e69f9c555d469284b6b92043a58f6.
The three new commits concern formalization of existing Pell/omission
statements. The B8.23 proof was checked to be byte-for-byte unchanged.
No competing branch or open PR appeared. This branch retains its
authorized base; no merge or rebase was performed.

**Hypotheses.** No ordinary abc, announced theorem, GRH, numerical abc
constant, or finite Brocard search is used. The analytic moduli are
fixed throughout. A separate construction permits a growing modulus
for the gap without invoking prime distribution in that modulus.

## 1. Definitions and principal results

For n>=4 put

$$
N=N_n=n!/4,\quad L=\log N,\quad e_p=v_p(N),\quad w_p=e_p\log p.
 \tag{1.1}
$$

All logarithms are natural. A **unitary split** means

$$
AB=N,\qquad A,B\in\mathbb Z_{>0},\qquad \gcd(A,B)=1.
 \tag{1.2}
$$

Every complete prime-power block p^{e_p} belongs wholly to one factor.

At a Brown index n!+1=m^2, put

$$
A=(m-1)/2,\qquad B=(m+1)/2.
$$

Then m is odd and

$$
AB=N,\quad \gcd(A,B)=1,\quad B-A=1,\qquad
 \log A=\tfrac12L+o(1),\quad \log B=\tfrac12L+o(1).
 \tag{1.3}
$$

Stirling therefore gives

$$
\frac{\log A}{n}=\frac{\log B}{n}
 =\tfrac12(\log n-1)+o(1).
 \tag{1.4}
$$

These implications quantify over any hypothetical unbounded sequence
of Brown indices; their existence is not asserted.

Fix positive integers h,d and put K=h phi(d). The K joint cells are

$$
{\cal C} _ {s,r}(n)=
 \lbrace p\le n:p\nmid d,\ p\equiv s\pmod d,\ e_p\equiv r\pmod h\rbrace,
 \tag{1.5}
$$

where s is a reduced residue modulo d and r is any residue modulo h.
For d=1 use its single residue class. Index the cells by j and write

$$
k_j(D)=\operatorname{card}\lbrace p\in{\cal C} _ j(n):p\mid D\rbrace.
$$

The finitely many primes dividing d have total weight O_d(n)=o(L).
The exact valuation is always used inside the congruence.

A selector S is any fixed subset of these cells. It need not be a
Cartesian product. Write

$$
\rho=|S|/K,\qquad k_S(D)=\sum_{j\in S}k_j(D).
 \tag{1.6}
$$

The main results are:

| Local label | Result | Precision and scope |
|---|---|---|
| JVR.1 | Uniform capacity inequality for arbitrary unitary divisors | Fixed cells; o(L) mass |
| JVR.2 | Simultaneous support inequalities for both Brown neighbors | Positive selector exponent when rho>1/2 |
| JVR.3 | Exact asymptotic count of primes in each cell | Different constants from factorial mass |
| JVR.4 | Complete feasible region of support exponents | Exact coprime splits with prescribed logarithmic share |
| JVR.5 | Every feasible profile survives subpolynomial gap moduli | Ordered nonadjacent splits; M_n=n^{o(1)} |
| JVR.6 | Quantitative joint tail with a secondary constant | Fixed analytic moduli; uniform o(n) error |
| JVR.7 | Sharp leading support constant and prime-tail bound | Brown neighbors or balance at precision o(n) |
| JVR.8 | Nonadjacent splits attain that leading constant | Balance at precision o(n); not an adjacency claim |
| JVR.9 | Explicit joint restriction modulo 8 and valuation modulo 4 | A concrete consequence, with no numerical onset |

**Two distinct balances.** JVR.4--5 use log A/L -> 1/2. JVR.7--8
require the stronger log A=log B=L/2+o(n). Brown neighbors satisfy
both. A generic logarithmically balanced split does not inherit the
sharp leading constant.

## 2. The joint mass input and uniform capacity

### Background: existing B8.23

For every fixed 0<=a<b<=1,

$$
\sum_{\substack{p\in{\cal C} _ j(n)\cr n^a<p\le n^b}}w_p
 =\left(\frac{b-a}{K}+o(1)\right)L.
 \tag{2.1}
$$

This is the repository's B8.23 [R1], not a newly claimed result.
An independent AI audit in this conversation found no substantive
gap in its fixed-parameter proof. It checked the derivative estimate,
Vaughan identity, Type I/II ranges, close-pair deletion, progression
twists, torus boundaries, and endpoint limits. Section 6 supplies a
stronger quantitative argument and also recovers (2.1). Neither
argument requires the September 2026 preprint mentioned in R1.

### JVR.1: capacity from the number of blocks

Uniformly over all unitary divisors D of N,

$$
\boxed{\frac{\log D}{L}
 \le\frac1K\sum_j
     \frac{\log(1+k_j(D))}{\log n}+o(1).}
 \tag{2.2}
$$

The error tends to zero independently of D. No rate is asserted.

**Proof.** Legendre's formula gives

$$
w_p\le n\frac{\log p}{p-1}\le\frac{2n\log n}{p}.
 \tag{2.3}
$$

Let a_j=log(1+k_j(D))/log n. For large n, a_j lies in [0,1].
Fix a mesh eta=1/q and set

$$
t_j=\min(1,\eta\lceil a_j/\eta\rceil+\eta).
$$

Then t_j<=a_j+2eta, and if t_j<1 then t_j>=a_j+eta.
Selected blocks below n^{t_j} have weight at most
(t_j/K+o(1))L by (2.1). The error is uniform over the finite
list of cells and mesh points. Those above n^{t_j} have weight at most

$$
2k_j(D)n^{1-t_j}\log n\le2n^{1-\eta}\log n=o(L).
$$

If t_j=1 this range is empty. Add the exceptional fixed-prime
weight, sum, take the upper limit in n, then let eta tend to zero.
This proves the uniform assertion. QED.

**Useful consequence.** Any set of n^{o(1)} complete factorial blocks
has total weight o(L), uniformly over the set. Apply (2.2) with
h=d=1. Equivalently, cut at n^eta: the lower blocks have at most
(eta+o(1))L weight and the selected upper blocks have o(L) weight;
then let eta tend to zero.

### JVR.2: simultaneous inequalities for Brown neighbors

For either D=A or D=B and every subset S of the cells,

$$
\boxed{\prod_{j\in S}(1+k_j(D))
       \ge n^{\thinspace|S|-K/2-o(1)}.}
 \tag{2.4}
$$

The quantified meaning is that for each epsilon>0 the exponent may
be replaced by |S|-K/2-epsilon at every sufficiently large Brown
index. All the finitely many subsets can be treated simultaneously.

Indeed (1.3) and (2.2) give sum_j a_j>=K/2-o(1).
The cells outside S contribute at most K-|S|; exponentiate.

If rho>1/2, then for every epsilon>0,

$$
\boxed{k_S(D)\ge n^{\beta-\epsilon},\qquad
        \beta=1-\frac1{2\rho}>0}
 \tag{2.5}
$$

eventually. Use
product_{j in S}(1+k_j)<= (1+k_S)^{|S|}, first with a
slightly smaller error to absorb the addition of one.

For a Cartesian selector with prime-class fraction u and
valuation-class fraction v, rho=uv. The joint threshold is uv>1/2.
If its valuation residues are all nonzero modulo h, these primes
also divide the h-th-power-free part of D.

A nonproduct example fixes a table f on the reduced residues modulo d
and selects e_p not congruent to f(p mod d) modulo h. For h>=3,
rho=1-1/h, so both neighbors have at least
n^{(h-2)/(2(h-1))-epsilon} prime divisors violating that table,
eventually for each epsilon>0.

## 3. Prime counts have a different distribution

### JVR.3: the raw count in a cell

Define

$$
b_{h,r}=\sum_{\substack{k\ge1\cr k\equiv r\pmod h}}
                 \frac1{k(k+1)}.
 \tag{3.1}
$$

These constants are positive and sum to one over r. Then

$$
\boxed{\operatorname{card}{\cal C} _ {s,r}(n)
       \sim\frac{b_{h,r}}{\varphi(d)}\frac n{\log n}.}
 \tag{3.2}
$$

**Proof.** Fix T. For n>(T+1)^2, each interval
(n/(k+1),n/k], k<=T, lies above sqrt n. There e_p=floor(n/p),
apart from the irrelevant fixed-prime normalization. The prime number
theorem in a fixed progression [R3] gives its count as

$$
\left(\frac1{\varphi(d)k(k+1)}+o(1)\right)\frac n{\log n}.
$$

All omitted primes lie below n/(T+1); their normalized total
count has upper limit at most 1/(T+1). Take n to infinity first,
then T to infinity. Changing the valuation at 2 changes at most
one counted prime. QED.

For h=2,

$$
b_{2,1}=\sum_{\ell\ge0}
 \left(\frac1{2\ell+1}-\frac1{2\ell+2}\right)=\log2,\qquad
 b_{2,0}=1-\log2.
 \tag{3.3}
$$

Odd valuations thus contain a proportion log 2 of the primes but
only one half of the factorial logarithmic mass. The two notions
of density cannot be interchanged.

Put mu_S=phi(d)^{-1} sum_{(s,r) in S} b_{h,r}. Every unitary split has

$$
k_S(A)+k_S(B)=(\mu_S+o(1)) n/\log n.                            \tag{3.4}
$$

For Brown indices with rho>1/2, one factor contains at least half
this count and the other obeys (2.5), giving

$$
k_S(A)k_S(B)\ge n^{1+\beta-o(1)}.                          \tag{3.5}
$$

## 4. The complete exponent region for logarithmic balance

### JVR.4: necessary and sufficient conditions

Fix theta in (0,1). Vectors alpha,beta in [0,1]^K occur as limits

$$
\frac{\log A_n}{L}\to\theta,\qquad
 \frac{\log(1+k_j(A_n))}{\log n}\to\alpha_j,\qquad
 \frac{\log(1+k_j(B_n))}{\log n}\to\beta_j                    \tag{4.1}
$$

for exact unitary splits A_n B_n=N_n, defined for all sufficiently
large n, if and only if

$$
\boxed{\max(\alpha_j,\beta_j)=1\ \ (\text{every }j),\qquad
        \frac1K\sum_j\alpha_j\ge\theta,\qquad
        \frac1K\sum_j\beta_j\ge1-\theta.}                   \tag{4.2}
$$

**Necessity.** JVR.1 gives the sums. By (3.2) each cell has
n^{1+o(1)} primes and is partitioned between A and B, forcing
the maximum condition.

**Sufficiency.** Choose x_j in [1-beta_j,alpha_j] with
sum_j x_j=K theta. The intervals are nonempty and their total
endpoints bracket K theta by (4.2).

If alpha_j<1, then beta_j=1. Initially give A all cell primes
p<=n^{x_j}, and B the rest. If beta_j<1, do the symmetric
construction, giving B the prefix p<=n^{1-x_j}.
If both exponents are one, use either prefix construction.
Equation (2.1) assigns weight (x_j/K+o(1))L to A in this cell.

To attain exact counts, choose for each cell a fixed positive
integer t_j representing its valuation residue. The primes in its
progression within (n/(t_j+1),n/t_j] form a reservoir of order
n/log n, and each reservoir block has weight O_{h,d}(log n).
For each requested exponent a>0, reserve floor(n^a/(log n)^2)
distinct reservoir primes for that side. Reserve none for a=0.
The two packets can be chosen disjointly even if both exponents
are one. Force these assignments after the prefix allocation.

The total changed weight is O(n/log n)=o(L).
A side of exponent a<1 has at most n^a plus its packet size
primes, and the packet supplies exponent a. All nonreserved
reservoir primes remain on the side whose exponent is one.
A side of exponent one has its exponent-one packet and at most
n primes. Zero exponents remain zero. Assign the finitely many
primes dividing d arbitrarily. This proves (4.1). QED.

For rho>1/2 and theta=1/2, give A exponent
beta=1-1/(2rho) on every selected cell and exponent one elsewhere;
give B exponent one on selected cells and zero elsewhere.
These profiles satisfy (4.2). Thus (2.5) and (3.5) have sharp
exponents within the balance relaxation.

At rho=1/2, zero selected support exponent on one side is possible.
For rho<1/2, all selected primes can be assigned to the other
side, with the required remaining logarithmic mass drawn from
the complement. These are existence statements for relaxed
factorizations, not Brown solutions.

## 5. Exact gap congruences and the zero-sum connection

### JVR.5: every subpolynomial modulus can be imposed

Let M_n be any positive integer sequence with

$$
\log M_n=o(\log n).
 \tag{5.1}
$$

Every feasible profile in JVR.4 can be realized with

$$
\boxed{M_n\mid A_n,\qquad B_n\equiv1\pmod{M_n},
        \qquad B_n-A_n\equiv1\pmod{M_n}.}                   \tag{5.2}
$$

**Proof.** The case M_n=1 needs no change. Eventually 4M_n<=n,
so M_n divides n!/4, since 4M_n is itself a factor in n!.
Move into A every block whose prime divides M_n.
The remaining blocks in B have residues in
G_n=(Z/M_n Z)^times.

Among |G_n|+1 prefix products of |G_n| group elements, two
coincide. Their intervening nonempty subsequence has product one.
Repeatedly extract such subsequences from B until at most
|G_n|-1 residual blocks remain. Keep the extracted subsequences
in B, and transfer only the residual blocks to A.
The retained product is one modulo M_n.

At most omega(M_n)+phi(M_n)-1=n^{o(1)} blocks change sides.
Their total weight is o(L) by JVR.1, and changing n^{o(1)}
counts preserves every positive limiting exponent and exponent zero.
Thus (4.1) and (5.2) hold simultaneously. QED.

This is the elementary finite-group argument behind the Davenport
constant [R4]; the needed bound is proved above, with no appeal
to the deeper results on that constant.

For any positive y_n=o(log n), take

$$
M_n=\operatorname{lcm}(1,\ldots,\lfloor y_n\rfloor).
 \tag{5.3}
$$

The empty lcm is one. The prime number theorem gives
log M_n=O(y_n)=o(log n). Indeed the sum of log p over prime powers
p^a<=y_n is asymptotic to y_n as y_n tends to infinity and is O(y_n)
also for bounded positive y_n, vanishing below two.
One split can therefore satisfy every gap congruence with modulus
at most y_n, for example y_n=log n/log log n.

This does not use a growing analytic modulus. The cell parameters
h,d remain fixed; M_n is treated by altering a small number of blocks.

**Positive order and nonadjacency.** For theta=1/2 the same
limiting profiles can be required to satisfy

$$
A_n<B_n,\qquad B_n/A_n\to\infty,\qquad B_n-A_n>1.            \tag{5.4}
$$

To prove this even for boundary profiles, fix 0<epsilon<1.
Keep alpha, replace beta_j by beta_j+epsilon(1-beta_j),
and target theta_epsilon=1/2-epsilon/4.
The A capacity remains at least one half, the B capacity is at
least 1/2+epsilon/2, and the maximum conditions persist.
Apply JVR.4 and (5.2). Beyond a sufficiently large threshold,
make each exponent error at most epsilon and each of the
construction and congruence mass errors at most epsilon L/16.
Then log A/L<=1/2-epsilon/8.

Now take epsilon=1/j for j>=2 and successive increasing thresholds,
also requiring L/j to tend to infinity along the diagonal
choice j=j(n)->infinity. The original exponent limits and balance
survive, while log(B/A)>=L/(4j(n))->infinity. This proves (5.4).

Thus the exact factorial product, every feasible joint exponent
profile, positive order, and all gap congruences through any
o(log n) cutoff can coexist in nonadjacent factors.
This is a mathematical construction, with no enumeration or search.

## 6. Quantitative joint tails and their secondary constant

For each reduced residue s modulo d let E_s be its selected valuation
residues modulo h, and put delta_s=|E_s|/h. Then
rho=phi(d)^{-1} sum_s delta_s. For E subset of Z/hZ define

$$
c_E=\lim_{J\to\infty}
 \left(\sum_{\substack{1\le k\le J\cr k\bmod h\in E}}\frac1{k+1}
       -\frac{|E|}{h}\log J\right),
 \qquad \kappa=\frac1{\varphi(d)}\sum_s c_{E_s}.
 \tag{6.1}
$$

The limit exists because the partial sums of the centered periodic
indicator are bounded. More explicitly, with delta=|E|/h,

$$
c_E=\delta(\gamma-1)
       +\sum_{k\ge1}\frac{\mathbf1_E(k)-\delta}{k+1}.
 \tag{6.2}
$$

The series converges by summation by parts. An empty E gives zero.

### JVR.6: the joint tail theorem

For every fixed 0<eta<1 there is a fixed D>0 such that, uniformly for

$$
n^\eta\le y\le x_n=\frac{n}{\lfloor(\log n)^D\rfloor+1},
$$

$$
\boxed{\frac1n
 \sum_{\substack{y<p\le n\cr p\text{ selected at }n}}e_p\log p
       =\rho\log(n/y)+\kappa+o(1).}
 \tag{6.3}
$$

All h,d,E_s,eta are fixed before n grows. The onset and the error
may depend on them. This does not assert uniformity in growing
analytic moduli.

The secondary constant cannot be inferred from (2.1), whose error
is only o(n log n). A proof with the stronger precision follows.

### 6.1 The analytic inputs, stated precisely

Write ell=log n and e(t)=exp(2 pi i t).

Heath-Brown [R2, Theorem 1] gives, for a fixed integer k>=3,
a k-times continuously differentiable real phase on an interval
of length H with
0<lambda<=f^{(k)}<=C lambda,

$$
\sum e(f(m))\ll_{C,k,\epsilon}
 H^{1+\epsilon}
 \left(\lambda^{1/(k(k-1))}
 +H^{-1/(k(k-1))}
 +H^{-2/(k(k-1))}\lambda^{-2/(k^2(k-1))}\right).
 \tag{6.4}
$$

A negative derivative is handled by conjugation. The same paper's
equation (1), at k=2, gives the ordinary second-derivative estimate.

The fixed-modulus prime number theorem [R3, Section 2] gives

$$
\vartheta(t;d,s)=\frac{t}{\varphi(d)}
                +O_{d,B}(t/(\log t)^B)
 \tag{6.5}
$$

for every fixed B>0. The source states the stronger exponential
error for psi; removing higher prime powers gives (6.5).
Only fixed d is used.

### 6.2 A mixed derivative lemma

Suppose M>=n^{eta/4}, a phase has derivatives of the orders being
used comparable in absolute value to R M^{-j}, with fixed
comparison constants, and

$$
\ell^Q\le R\le n\ell^{K_0}.
$$

Each derivative is nonzero and has constant sign.

If R<=M, the second-derivative estimate bounds a sum on any
subinterval of length at most M by

$$
O(\sqrt R+M/\sqrt R).
 \tag{6.6}
$$

This is O(M ell^{-C}) for any prescribed fixed C if Q is
sufficiently large. The term sqrt R is at most sqrt M.

If R>M, take one fixed integer k>8/eta. Eventually
R<=M^{5/eta}. Applying (6.4), and replacing the shorter interval
length by O(M), gives

$$
O\left(M^{1+\epsilon}
 \left((RM^{-k})^{1/(k(k-1))}
       +M^{-1/(k(k-1))}
       +R^{-2/(k^2(k-1))}\right)\right).
 \tag{6.7}
$$

All three terms in parentheses save a fixed power of M, so one
sufficiently small fixed epsilon preserves that saving. Replacing
the shorter length is valid because its three exponents before
substitution of lambda are positive. Possible endpoint terms
are absorbed after decreasing the saving exponent.

The split at R=M is essential: the factor M^epsilon in (6.4)
alone would not give a logarithmic saving when R is only a power
of log n.

### 6.3 Prime exponential sums for reciprocal phases

Consider P>=n^eta/2 and a phase

$$
F(t)=n\sum_{j=1}^{J}a_j t^{-j}+\theta t,\qquad
 J\le2/\eta,\quad |a_1|\ge c>0,\quad |a_j|\le2\ell^{K_0},
 \tag{6.8}
$$

where J,c,K_0,theta are fixed except for the allowed coefficient
sizes. On the dyadic range t comparable to P, the first reciprocal
term dominates each derivative of fixed order at least two.
The ratio of the sum of later terms to it is O(ell^{K_0}/P)=o(1).
The linear twist disappears after two derivatives.

We claim that, for every fixed C>0, a sufficiently large fixed D
gives

$$
\sum_{p\in I}(\log p)e(F(p))\ll P\ell^{-C}                  \tag{6.9}
$$

for every subinterval I of (P,2P] in [n^eta,n/ell^D].
The constants are uniform over the indicated coefficients.

Here are the convolution and size details. Let u=v=floor(P^{1/3});
subscripts 1 truncate mu and Lambda at u and v, respectively,
and subscripts 2 denote the complementary functions.
Dirichlet convolution gives the exact Vaughan identity

$$
\Lambda=\mu_1\ast\log+\Lambda_1-\mu_1\ast1\ast\Lambda_1
                       +\mu_2\ast1\ast\Lambda_2.
 \tag{6.10}
$$

It follows from Lambda=mu*log, log=1*Lambda and mu*1 being the
convolution identity. Lambda_1 vanishes on the interval.

The Type I outer variable is at most P^{2/3}, and the inner scale
M is at least a constant times P^{1/3}>=n^{eta/4} eventually.
The phase F(tz) has derivative amplitude
T comparable to n|a_1|/P. Thus T is at least c ell^D.
Coefficients of the grouped third convolution are bounded by
sum_{b|t} Lambda(b)=log t. The first convolution has coefficient
at most one and an inner logarithm removed by partial summation.
The derivative lemma and sum_{t<=P^{2/3}}1/t=O(ell)
give (6.9) for these terms after paying fixed logarithmic factors.

For Type II use variable scales M,W with MW comparable to P
and both at least a constant times P^{1/3}.
The coefficient A_m=sum_{b|m,b>u}mu(b) satisfies

$$
\sum_{m\asymp M}|A_m|^2\ll M\ell^3,
$$

because |A_m|<=tau(m) and
sum_{m<=2M}tau(m)^2
<=2M sum_{b,c<=2M}gcd(b,c)/(bc)=O(M ell^3).
After Cauchy--Schwarz, separate the pairs of the other variable
with |v-w|<W ell^{-A_0}. There are
O(W^2 ell^{-A_0}+W) such pairs.
For all remaining pairs F(vt)-F(wt) has amplitude

$$
R\asymp T|v-w|/W\gg\ell^{D-A_0}.
$$

Later reciprocal terms remain smaller by O(ell^{K_0}/P),
including for close pairs: the common factor |v-w| cancels in
the comparison. Their common allowed inner range is an interval.

The derivative lemma gives an inner bound M ell^{-U}
with U as large as needed. Before summing dyadic rectangles,
Cauchy--Schwarz bounds the square of the Type II sum by

$$
O\left(P^2\ell^5
       (\ell^{-A_0}+W^{-1}+\ell^{-U})\right).
$$

Choose A_0,U large relative to C, and then D large enough.
There are at most O(ell^2) rectangles. Higher prime powers cost
O(sqrt P ell^2). All these losses are absorbed, proving (6.9).

### 6.4 Smoothing the exact Legendre floors

Fix a nonintegral rational alpha and replace it by a representative
with 0<|alpha|<=1/2. We prove, for every B>0 and a suitable D,

$$
\sum_{p\in I}\frac{v_p(n!)\log p}{n}
       e(\alpha v_p(n!)+\theta p)=O(\ell^{-B})              \tag{6.11}
$$

uniformly on intervals I in [n^eta,n/ell^D].
Only finitely many alpha and theta will be used.

Cut dyadic intervals at the finitely many points n^{1/j}.
On each piece retain exactly the active Legendre floors
n/p^j>=1. Their number is bounded in terms of eta.
This truncation matters: retaining an inactive digit close to zero
would invalidate the discontinuity estimate below.

Write

$$
e(\alpha\lfloor t\rfloor)=e(\alpha t)g(t),
 \qquad g(t)=e(-\alpha\lbrace t\rbrace).
$$

Take H=ceil(ell^{K_0}) and delta=H^{-1/2}.
Average g on [-delta,delta] and truncate its Fourier series at H.
The coefficient sum is O(1+log H); convolution improves its tail
to O(1/(H delta))=O(delta). The approximation has magnitude at
most 1+O(delta), and error O(delta) except at distance delta
from an integer, where use O(1).

Count exceptional points over all integers m in a dyadic interval,
not just primes. For an active digit let T_j=n/P^j.
If T_j<P^{9/10}, inverse images of the intervals near positive
integers have total length O(delta P log n), and there are
O(P^{9/10}) such intervals. The integer count is therefore

$$
O(\delta P\log n+P^{9/10}).                               \tag{6.12}
$$

Only centers at positive integers occur, since the retained digit
is at least one.

If T_j>=P^{9/10}, use the widened majorant

$$
J_\delta(x)=\frac1{2\delta}\int_{-\delta}^{\delta}
           \mathbf1_{\lbrace\Vert x-t\Vert\le2\delta\rbrace}\thinspace dt
       \ge\mathbf1_{\lbrace\Vert x\Vert\le\delta\rbrace}.
$$

Its mean is 4delta, and its Fourier coefficient sum through H is
O(1+log H). Truncate and add C/(H delta) to preserve
pointwise majorization. Every nonconstant term has phase
k n/m^j and amplitude at least P^{9/10}. The derivative argument
of Section 6.2 now gives a fixed power saving, so the integer
count is O(delta P+P^{1-c_0}) for some fixed c_0>0.

Multiplication by (log p)/p converts (6.12) to
O(delta ell^2+P^{-1/10}ell) per piece. Over O(ell) pieces,
with a fixed number of active digits, the total is
O(delta ell^3+n^{-c_1}) for some c_1>0.
Choose K_0>2B+8 to make it O(ell^{-B}).
The off-jump errors obey the same bound.

After expanding the smoothed product, every phase has
a_j=k_j+alpha in (6.8). In particular |a_1|>=||alpha||>0.
The coefficient sum costs only O((1+log H)^J), with J fixed,
not H^J. Apply (6.9) with a sufficiently strong saving and
partial summation by 1/p, at cost O(1/P).
The O(ell) pieces and coefficient factors are absorbed by
choosing C sufficiently large.

Finally

$$
\sum_{n^\eta<p\le n/\ell^D}
 \left|\frac{v_p(n!)\log p}{n}-\frac{\log p}{p}\right|
 \ll \ell^{-D}+\ell n^{-\eta}.                             \tag{6.13}
$$

Indeed |v_p(n!)-n/p|<=1+n/(p(p-1)); use
vartheta(x)=O(x) and a convergent reciprocal-square tail.
Taking D>B gives the claimed (6.11), and also its version with
weight (log p)/p.

### 6.5 Completion of the tail proof

Expand the valuation-residue indicator by the h characters and
the prime progression by the exact finite identity

$$
\mathbf1_{p\equiv s\bmod d}
   =d^{-1}\sum_{\ell'=0}^{d-1}e(\ell'(p-s)/d).
$$

All nonzero valuation frequencies are covered by (6.11).
For the zero valuation frequency use (6.5) and partial summation.
Thus in any middle interval (y,x_n], the selected normalized
weight is

$$
\rho\log(x_n/y)+o(1),                                    \tag{6.14}
$$

uniformly for the stated lower endpoints.

Put J=floor((log n)^D). Above x_n=n/(J+1) all primes exceed
sqrt n eventually, and v_p(n!)=floor(n/p).
For 1<=k<=J the kth band has normalized weight in progression s

$$
\frac{k}{n}
 \left(\vartheta(n/k;d,s)-\vartheta(n/(k+1);d,s)\right)
 =\frac1{\varphi(d)(k+1)}+O(\ell^{-B_1}).                  \tag{6.15}
$$

Choose the PNT error exponent B_1>D+2. Summing the errors gives
o(1). The selected terminal bands contribute
rho log J+kappa+o(1) by (6.1).
Since log(x_n J)=log n+o(1), adding (6.14) proves (6.3).
The normalization at 2 is absent above n^eta.

For a fixed power band with positive lower exponent, subtracting
two instances of (6.3), or using one tail when the upper endpoint
is n, recovers (2.1). For a zero lower exponent first omit
p<=n^epsilon. Their total weight is at most
(epsilon+o(1))n log n by (2.3), the PNT, and partial summation.
Let epsilon tend to zero after n grows. This also proves the
endpoint form of (2.1).

### 6.6 Evaluating the constant

Let a in {1,...,h} represent a residue, using a=h for residue zero.
The digamma recurrence and asymptotic [R5] give

$$
c_E=-\frac{|E|}{h}\log h
       -\frac1h\sum_{\substack{1\le a\le h\cr a\bmod h\in E}}
                         \psi((a+1)/h).
 \tag{6.16}
$$

This is optional closed notation for the convergent expression (6.1).
For all residues c_E=gamma-1; for the odd residue modulo two,
c_E=(gamma-log 2)/2. The latter agrees with B8.58 [R6].
Different valuation residue sets of the same cardinality can have
different secondary constants.

## 7. A sharp support constant for either neighbor

### JVR.7: support above a specified prime scale

Assume rho>1/2 and put

$$
\beta=1-\frac1{2\rho},\qquad
 c=\exp((\kappa+1/2)/\rho).
 \tag{7.1}
$$

For either Brown neighbor D and every fixed 0<=lambda<c,

$$
\boxed{\operatorname{card}\lbrace p\mid D:p\text{ selected},\ p>\lambda n^\beta\rbrace
 \ge\left(\frac{\rho(c-\lambda)}{\beta}-o(1)\right)
             \frac{n^\beta}{\log n}.}                     \tag{7.2}
$$

More generally, suppose a fixed finite set T of primes is known
to divide the opposite neighbor. Set

$$
W(T)=\sum_{p\in T}\frac{\log p}{p-1},\qquad
 c_T=c\exp(W(T)/\rho).
 \tag{7.3}
$$

Then replace c by c_T in (7.2), for 0<=lambda<c_T.
No selection condition on the fixed primes in T is required.

**Proof.** Let Z_D(y) be the selected normalized weight above y
assigned to D. The opposite factor has normalized logarithm
(1/2)(log n-1)+o(1) by (1.4). Its fixed T blocks, all below y
eventually, consume W(T)+o(1) of this budget. Hence (6.3) gives

$$
Z_D(y)\ge
 \rho\log(n/y)+\kappa-\tfrac12(\log n-1)+W(T)+o(1)
 =\rho\log(c_T n^\beta/y)+o(1),                            \tag{7.4}
$$

uniformly on a fixed power range containing the relevant y.

Take 0<eta<beta, z=max(n^eta,lambda n^beta), X=c_T n^beta.
Uniform integration gives

$$
(z-1)Z_D(z)+\int_z^X Z_D(y)\thinspace dy
 \ge\rho\bigl(X-z-\log(X/z)\bigr)+o(X).
 \tag{7.5}
$$

A selected prime p>z contributes exactly

$$
(\min(p,X)-1)e_p\log p/n
$$

on the left. This is at most log X: for p<=X use
e_p<=n/(p-1); for p>X also use the decrease of
log t/(t-1) for t>1.
Divide (7.5) by log X=beta log n+O(1).
Since X-z=(c_T-lambda+o(1))n^beta, (7.2) follows.
The counted set p>z is contained in the requested set p>lambda n^beta.
QED.

The proof applies equally to exact unitary splits with
log A=log B=L/2+o(n). It does not apply with the stated constant
under the weaker condition log A/L->1/2 alone.

For the full selector, rho=1 and kappa=gamma-1; (7.2) gives
the known leading coefficient 2 exp(gamma-1/2) at scale
sqrt n/log n [R6]. If selection restricts only a fraction u>1/2
of prime residue classes, then kappa=u(gamma-1), recovering
the earlier B8.71 constant [R6]. JVR.7 handles the genuinely joint
and nonproduct residue rules.

## 8. Sharpness without adjacency

### JVR.8: the constant is optimal for the stated relaxation

For 0<tau<1 fixed and x comparable to n^tau, the proof of (6.11)
also gives

$$
\operatorname{card}\lbrace p\le x:p\text{ selected at }n\rbrace
      =(\rho+o(1))\frac{x}{\log x},                        \tag{8.1}
$$

uniformly when x/n^tau stays in a fixed compact subinterval of
(0,infinity).

Here are the weight details. Choose 0<eta<tau. The cumulative
sum of (log p)/p times
(1_selected-delta_{p mod d}) on (n^eta,t] is O(ell^{-B})
uniformly by (6.11), (6.13), and the finite Fourier expansions.
Abel summation with t/log t changes this to
O((x/log x)ell^{-B}) in the unweighted count.
Primes below n^eta are negligible, and the fixed-progression
PNT gives the baseline rho x/log x.
The restriction tau<1 is essential: at tau=1 the constants
are those of JVR.3, not generally rho.

Choose epsilon_n->0 slowly enough to dominate the uniform o(1)
error in (6.3) for x comparable to c n^beta, and require
epsilon_n>=(log n)^{-1/2}. Put

$$
X_n=c(1+\epsilon_n)n^\beta,\quad
 V_n=\prod_{\substack{p>X_n\cr p\text{ selected}}}p^{e_p},
 \quad U_n=N/V_n.
 \tag{8.2}
$$

These are exact coprime factors. By (6.3), (7.1), and Stirling,

$$
\log U_n=L/2+o(n),\quad \log V_n=L/2+o(n),\quad
 \log(U_n/V_n)\sim2\rho\epsilon_n n\longrightarrow\infty.
 \tag{8.3}
$$

The errors are dominated by the choice of epsilon_n; the
O(log n)/n Stirling remainder is dominated as well.
Thus U_n-V_n>1 eventually.

The selected primes in U_n are precisely those at most X_n, so
(8.1) gives

$$
\boxed{k_S(U_n)=
 \left(\frac{\rho c}{\beta}+o(1)\right)
                   \frac{n^\beta}{\log n}.}               \tag{8.4}
$$

For a fixed set T required on the opposite side, insert its
blocks into V_n and use c_T instead of c. Its fixed-prime
weight nW(T)+O(log n) exactly compensates that change, and
removing finitely many selected primes changes no leading count.

This proves sharpness for the o(n)-balance relaxation, not for
actual Brown solutions. Section 5 proves a different sharpness
statement at the coarser o(L) scale with growing gap congruences.
No assertion combines its growing congruences with the sharp
constant and o(n) balance of this section.

## 9. Explicit example and its exact constant

### JVR.9: prime classes modulo eight and valuation modulo four

Take h=4,d=8 and select

$$
p\equiv3,5,7\pmod8,\qquad 4\nmid e_p.
 \tag{9.1}
$$

There are nine selected cells out of sixteen:

$$
\rho=9/16,\qquad \beta=1/9.
$$

JVR.2--3 already give, for either Brown neighbor D,

$$
k_S(D)\ge n^{1/9-\epsilon}\quad(\epsilon>0),\qquad
 \prod_{j\in S}(1+k_j(D))\ge n^{1-o(1)},\qquad
 k_S(A)k_S(B)\ge n^{10/9-o(1)}.                            \tag{9.2}
$$

For E={1,2,3} modulo four, (6.16) gives

$$
c_E=\frac34\gamma-\frac{\pi}{8}-\frac14\log2,\quad
 \kappa=\frac9{16}\gamma-\frac{3\pi}{32}-\frac3{16}\log2.
$$

For completeness, the complementary residue zero has
c_{ {0} }=-(log4+psi(5/4))/4.
Using psi(5/4)=psi(1/4)+4 and
psi(1/4)=-gamma-pi/2-3log2 [R5] proves the displayed values.

Set

$$
C_\ast=\exp\left(\gamma-\frac\pi6-\frac{\log2}{3}+\frac89\right).
 \tag{9.3}
$$

For either normalized neighbor and every fixed 0<=lambda<C_*,

$$
\boxed{\operatorname{card}\lbrace p\mid D:p\equiv3,5,7\pmod8,\ 4\nmid e_p,\space
                    p>\lambda n^{1/9}\rbrace
 \ge\left(\frac{81}{16}(C_\ast-\lambda)-o(1)\right)
                  \frac{n^{1/9}}{\log n}.}                \tag{9.4}
$$

In particular the leading coefficient at lambda=0 is
(81/16) C_*. This is an exact symbolic constant, not a
numerically fitted value. There is no numerical onset.

The combined raw count on the two factors has a different constant:

$$
k_S(A)+k_S(B)\sim
 \left(\frac{3\pi}{32}+\frac{9\log2}{16}\right)\frac n{\log n}.
 \tag{9.5}
$$

Indeed

$$
b_{4,0}=\int_0^1\frac{x^3}{(1+x)(1+x^2)}\thinspace dx
        =1-\frac\pi8-\frac34\log2.
$$

This follows by summing the geometric series in (3.1) under
the integral and taking partial fractions. Multiply its
complement by 3/4 to obtain (9.5).

Replacing 4 not dividing e_p by 3 not dividing e_p in (9.1)
gives rho=1/2 exactly. The positive support-exponent conclusion
then disappears in the logarithmic-balance relaxation, even
with the growing gap congruences of Section 5.

## 10. The first gap and the next lemma

At a genuine consecutive split,

$$
\log(B/A)=2\operatorname{arsinh}(1/(2\sqrt N))
         =N^{-1/2}+O(N^{-3/2}).                            \tag{10.1}
$$

All mass comparisons above use adjacency only to obtain the two
heights. JVR.8 shows that even the sharp secondary constant
permits a ratio tending to infinity. JVR.5 independently shows
that every feasible exponent profile permits many growing
congruence tests together with an unbounded ratio.

**First gap.** No argument here transfers the capacity restrictions
to a lower bound on the exact signed logarithmic difference
in (10.1). The present estimates have lost precisely that
difference, and the sharpness constructions demonstrate the loss.

A concrete next lemma is the following narrower, adjacency-sensitive
target. It is an **open target**, not a deduction or an assumed
hypothesis of any theorem above.

> **JVR-NL.** With the fixed selector (9.1), prove that there exist
> constants delta>0 and n_0 such that every Brown index n>=n_0
> and both normalized neighbors D satisfy
>
> $$k_S(D)\ge \left(\frac{81}{16}C_\ast+\delta\right) \frac{n^{1/9}}{\log n}.$$
>
> The positive excess must use B-A=1 or an exact consequence of it.

JVR.8 proves that this target cannot follow from only the exact
factorial product, coprimality, and o(n) balance. If proved, it
would exclude the near-minimal-support subclass, not classify
all Brown indices by itself. The ultimate pointwise task is
still to exclude the exact unitary divisor pair with gap one.

One possible route to JVR-NL is to retain the actual congruences

$$
B\equiv1\pmod{p^{e_p}}\ (p\mid A),\qquad
 A\equiv-1\pmod{p^{e_p}}\ (p\mid B)
$$

inside a near-extremal support analysis. The construction in
Section 5 only shows that a subpolynomial common modulus is
insufficient at the exponent scale. It does not prove anything
about the complete factorial prime-power congruences.
No independence of the actual allocation signs is assumed.

## 11. Proof challenges, review record, and limitations

The following points were explicitly challenged before this manuscript
was committed:

1. **Joint versus marginal distribution.** Separate residue and valuation
   marginals do not imply a joint law. The progression is inserted as a
   linear phase before the derivative argument.
2. **Exact valuation residues.** Replacing e_p by n/p is allowed for
   numerical weights with a bounded total error, never inside its
   congruence condition.
3. **Qualitative versus secondary precision.** B8.23 alone gives o(n log n).
   Section 6 proves the stronger o(n) tail independently.
4. **Small derivative amplitudes.** A factor M^epsilon would overwhelm a
   desired logarithmic saving. The second-derivative range (6.6) repairs
   that issue.
5. **Higher-floor discontinuities.** Inactive floors near zero must be
   removed. The jump indicator must be widened before smoothing to give
   a true majorant.
6. **Two densities.** Cell masses are uniform; total cell counts have the
   constants b_{h,r}. Formula (8.1) applies on fixed sublinear power
   scales only.
7. **Boundary support profiles.** Exact exponent-zero cases and endpoints
   of the feasible intervals are included. The positive-order construction
   uses an explicit diagonal argument.
8. **Growing gap moduli.** The number of moved blocks is subpolynomial.
   Their total mass is controlled by JVR.1, not by a crude largest-block
   estimate, which would be insufficient here.
9. **The two sharpness results.** Growing gap congruences are proved at
   the o(L) balance scale; the leading constant is attained at o(n)
   balance. These claims are not conflated.

A separate AI agent independently derived and audited the feasible-region
and finite-group arguments, including the subpolynomial-modulus extension.
Another independently audited B8.23, the raw-count lemma, and the full
quantitative tail proof. The tail audit checked frequency dependence,
subinterval estimates, smoothing budgets, terminal PNT errors, the
layer-cake calculation, and the nonadjacent sharpness construction.
The root incorporated the active-floor, widened-majorant, and
small-amplitude corrections before writing the final proof.

All new results remain **AI mathematical deductions pending external
review**. No human review, formal verification, computation, finite
Brocard exclusion, or claim of literature priority is made.
The existing sources are used only at the explicitly stated levels.

## 12. References and precise source roles

Sources below were opened and their relevant statements checked on
14 December 2026. No external claim is inferred from an unread citation.

**R1. Existing project joint mass theorem.** B8.23 in
[branches/B-modular.md at the base commit](https://github.com/glorpware/brocard-problem/blob/9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333/branches/B-modular.md).
Its fixed-parameter result is background. Its proof, not a cited
recent preprint, was audited and used. The corresponding section
on main at b8e880e is unchanged.

**R2. Primary derivative estimates.** D. R. Heath-Brown,
*A New k-th Derivative Estimate for Exponential Sums via
Vinogradov's Mean Value*, arXiv:1601.04493v3 (7 March 2016),
equation (1), printed p. 1, and Theorem 1, printed p. 3.
[Primary PDF](https://arxiv.org/pdf/1601.04493).
Only the stated second- and fixed higher-derivative estimates
are imported.

**R3. Fixed-modulus prime number theorem.** Ze'ev Rudnick,
*Primes in arithmetic progressions: fixed modulus*, course
notes, 26 May 2015, Section 2, printed p. 2.
[Author-hosted PDF](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf).
The notes state psi(x;q,a)=x/phi(q)+O(x exp(-c sqrt(log x)))
for fixed q. Removing higher prime powers supplies (6.5).
No growing-modulus form is needed.

**R4. Zero-sum terminology.** A. Geroldinger, M. Liebmann and
A. Philipp, *On the Davenport constant and on the structure
of extremal zero-sum free sequences*, arXiv:1009.5835,
introduction.
[Primary PDF](https://arxiv.org/pdf/1009.5835).
This supplies terminology only. The finite-group bound used in
Section 5 is proved directly; none of the paper's deeper
theorems or conjectures is assumed.

**R5. Special-function identities.** NIST Digital Library of
Mathematical Functions:
[5.5.2](https://dlmf.nist.gov/5.5.E2), the digamma recurrence;
[5.11.2](https://dlmf.nist.gov/5.11.E2), its asymptotic;
[5.4.12--13 and 5.4.19](https://dlmf.nist.gov/5.4),
the values at 1, 1/2 and rational arguments.
These evaluate (6.16) and (9.3). The convergent definition
(6.1) does not require that notation.
Stirling's expansion is [5.11.1](https://dlmf.nist.gov/5.11.E1).

**R6. Prior project comparisons.**
[E2.44--47](https://github.com/glorpware/brocard-problem/blob/9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333/branches/E-web-residual-mass.md),
[B8.71--72](https://github.com/glorpware/brocard-problem/blob/9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333/branches/B-web-character-distance.md),
[B8.58](https://github.com/glorpware/brocard-problem/blob/9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333/branches/B-neighbor-support.md),
and [R4.7](https://github.com/glorpware/brocard-problem/blob/9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333/branches/R-factor-support.md).
The new question is their joint extension K130. The separate
previous support estimates are attributed, not renamed.

**Coordination closeout.** The live branch list and open PRs were
rechecked during development after main advanced. No competing
reservation appeared. The sole deliverable is this manuscript.
The final remote tip and one-file change are verified after the
commit, rather than represented here by a self-referential hash.


## 13. Continuation (14 December 2026): stability, dyadic reconstruction, and larger congruence ranges

**AI written deductions pending independent review.** Continuation author:
GPT-6.2; requested web attribution label gpt-6.2-sol-web (the exact
thinking-effort setting is not independently verified here). No new branch,
Lean, research code, experiments, numerical enumeration, or counterexample
search. No independent new AI referee is claimed for this continuation;
the proofs were challenged by the author. The earlier authorship and evidence
record above is preserved. No abc, GRH, announced theorem or finite Brown
classification is used. The new analytic deductions use the preceding
JVR.6 and (8.1), with their existing pending-review status. They do not
independently certify that earlier analytic proof.

**Scope:** continue the precise K130 / JVR-NL question on the same branch.
The new results are a sharp stability law at the support minimum, an exact
adjacency-sensitive dyadic reconstruction gate for near-minimal support,
a strengthened bound for small squarefree parts, and a stronger simultaneous
congruence limitation. These do not cover all Brown indices.

### 13.1 Coordination

Resumed the verified previous tip 13bf0ceaf7cc4311bed0c174f9935f26d1fef6ff.
Rechecked all live refs and open PRs at the beginning and before writing.
Main is b8e880e8832e69f9c555d469284b6b92043a58f6, as at the preceding closeout.
Three new reservations appeared since the preceding turn. Their topic notes
were read at their live tips:

- frey-archimedean-degree (f234642): periods and modular degree.
- frey-two-selmer-growth (b61b507): two-isogeny Selmer growth.
- odd-division-field-maximality (aac37d2): odd division representations.

None claims this branch's support, stability or congruence problem.
No open PR was returned, and no overlapping new reservation was found.
The original branch and base are retained. Only this manuscript is edited.
The external workspace instructions noted in Section 0 remain unavailable.
No changes to the shared registry are made.

## 14. JVR.10: sharp quantitative stability of a minimum-support split

Fix a selector S of density rho>1/2 as in Section 6. Write

$$
b=1-\frac1{2\rho},\qquad c=\exp((\kappa+1/2)/\rho),
 \qquad X=c n^b,\qquad K_0=\operatorname{card}\lbrace p\le X:p\text{ selected}\rbrace.
$$

Here b denotes a real exponent, not a factor. By (8.1),

$$
K_0\sim \rho X/\log X.
$$

All limits use fixed selector data. The deterministic reference split is

$$
V=\prod_{\substack{p>X\cr p\text{ selected}}}p^{e_p},\qquad
 U=N/V.
$$

JVR.6 and Stirling give log U=log V=L/2+o(n).
For an arbitrary unitary split D E=N satisfying the stronger balance
log D=log E=L/2+o(n), define exact exchanged blocks

$$
a=\gcd(U,E),\qquad z=\gcd(V,D),\qquad
 D=Uz/a,\qquad E=Va/z.
 \tag{14.1}
$$

Thus a divides U, z divides V, both are unitary divisors there, and
gcd(a,z)=1. The reference and actual prime allocations differ on precisely
the primes dividing az. Write

$$
\Delta_n=k_S(D)/(\rho X/\log X)-1.
$$

**Theorem.** Along any sequence of such splits with
limsup Delta_n <= epsilon for a fixed epsilon>=0,

$$
\boxed{\limsup_{n\to\infty}\frac{\log(az)}{n}
       \le 2\rho\operatorname{arcosh}(1+\epsilon/2).}
 \tag{14.2}
$$

Individually,

$$
\limsup\frac{\log a}{n},\quad
 \limsup\frac{\log z}{n}
 \ \le\ \rho\operatorname{arcosh}(1+\epsilon/2).
 \tag{14.3}
$$

In particular at the asymptotic minimum (epsilon=0), all disagreements
carry o(n) total logarithmic weight, not merely o(L). This compares the
actual prime allocation to one specified arithmetic partition, without
assuming independence of assignment signs.

**Proof.** Use the normalized block weight w(p)=e_p log p/n.
Let R consist of selected p<=X moved from U to E, and Q of selected
p>X moved from V to D. Let F consist of unselected primes moved from U to E.
Write

$$
r_n=\sum_{p\in R}w(p),\quad
 u_n=\sum_{p\in F}w(p),\quad
 x_n=\sum_{p\in Q}w(p).
$$

These are nonnegative. Equation (14.1) and balance give
r_n+u_n=x_n+o(1). The exact count difference is
k_S(D)-K_0=|Q|-|R|. Also

$$
w(p)\le\frac{\log p}{p-1},\qquad
 w(p)\ge\frac{\log p}{p}-\frac{\log p+2\log2}{n}.
 \tag{14.4}
$$

The upper bound decreases for p>1. The lower bound follows from
the first Legendre floor, with the normalization at 2 explicitly
subtracted. Hence x_n <= |Q| log X/(X-1)=O(1) under the count hypothesis.
The other two normalized weights are bounded as well.

Pass to any subsequence with x_n->x, r_n->r, u_n->u; then x=r+u.
The following two extremal count comparisons are the key:

$$
\liminf |Q|\frac{\log X}{X}\ge \rho(e^{x/\rho}-1),\qquad
 \limsup |R|\frac{\log X}{X}\le \rho(1-e^{-r/\rho}).
 \tag{14.5}
$$

To prove the first, put Z=X exp(x/rho), I=selected primes in (X,Z],
and t_Z=log Z/(Z-1). For any fixed multiplier Z/X the estimates
(6.3), (8.1) give

$$
\sum_{p\in I}w(p)=\rho\log(Z/X)+o(1),\quad
 |I|\frac{\log X}{X}=\rho(Z/X-1)+o(1).
$$

The formula also holds for Z=X with I empty.
For p>Z, w(p)-t_Z<=0. For p<=Z, (14.4) gives
w(p)-t_Z >= -O(log Z/Z^2+log Z/n), uniformly for all sufficiently
large n; log p/p is decreasing on [3,infinity), and the prime 2 is
also above the moving lower bound. On (X,Z] the count is
O(X/log X), so the sum of its negative errors is o(1).
Consequently

$$
\sum_{p\in Q}(w(p)-t_Z)
 \le\sum_{p\in I}(w(p)-t_Z)+o(1).
$$

Both weights tend to x, and t_Z X/log X -> X/Z.
Rearranging proves the first inequality of (14.5).

For the second put Z=X exp(-r/rho), J=selected primes in (Z,X].
The same asymptotics give its weight r+o(1) and count
rho(1-Z/X)X/log X+o(X/log X). Here w(p)-t_Z<=0 on J;
the possible negative error below Z is o(1) in total, since the
number of such primes is O(X/log X). Therefore

$$
\sum_{p\in R}(w(p)-t_Z)
 \ge\sum_{p\in J}(w(p)-t_Z)-o(1).
$$

Rearrangement gives the second comparison, also for r=0.
These arguments do not assume monotonicity of exact Legendre valuations;
they compare the one-sided bounds (14.4) with a common threshold.

Subtract the inequalities for the counts. Since r<=x,

$$
\liminf\Delta_n\ge
 e^{x/\rho}+e^{-r/\rho}-2
 \ge 2\cosh(x/\rho)-2.
 \tag{14.6}
$$

It follows that x<=rho arcosh(1+epsilon/2).
Every subsequential limit obeys this bound. As
log z/n=x_n and log a/n=r_n+u_n=x_n+o(1),
(14.2)--(14.3) follow. QED.

The stronger first inequality of (14.6) charges unselected blocks
placed on the opposite side: equality in the second comparison with
the hyperbolic cosine requires u=0. A simple weaker consequence is
arcosh(1+epsilon/2)<=sqrt(epsilon), from cosh t>=1+t^2/2.

### 14.1 Sharpness of the stability law (JVR.11)

For any fixed x>=0, begin with the reference U,V. Move all selected blocks
in (X exp(-x/rho),X] to V, and all those in (X,X exp(x/rho)] to U.
These are disjoint bands. Let D be the resulting U-side and E the V-side.

By JVR.6 the two exchanged weights both tend to x when divided by n,
and (8.1) gives their exact leading counts. Thus

$$
\frac{\log(az)}{n}\to 2x,\qquad
 \Delta_n\to 2\cosh(x/\rho)-2,\qquad
 \log D=\log E=L/2+o(n).
 \tag{14.7}
$$

For x=0 no blocks are exchanged. For positive x this saturates the
bound (14.2). It proves optimality for the stated balance relaxation,
not for exact adjacency. Section 17 strengthens this sharpness to
include simultaneous gap congruences beyond the old subpolynomial
modulus range.

## 15. JVR.12: a full-dyadic adjacency gate for near-minimal support

At a Brown index let D be either normalized neighbor and E the other.
Their difference E-D is sigma in {+1,-1}. Suppose along such indices

$$
\limsup \Delta_n\le\epsilon,\qquad
 \rho\operatorname{arcosh}(1+\epsilon/2)<\frac{\log2}{2},
 \qquad 1+\epsilon<2^{1/\rho}.
 \tag{15.1}
$$

The inequalities are strict and epsilon>=0 is fixed.

Then for every sufficiently large index along the sequence:
(i) D is even; (ii) the rational correction in (14.1), including its
orientation, is uniquely determined by one rational residue modulo
the entire dyadic block of N.

Indeed if D is odd, the fixed opposite-prime version of JVR.7
with T={2} would give k_S(D)/(\rho X/log X)>=2^{1/rho}-o(1),
contradicting the second inequality in (15.1). Hence D is even.
All primes dividing V exceed X, so V is odd for large n; since
E is odd, a and z are odd too.

Put

$$
e=v_2(N)=n-s_2(n)-2,\quad M=2^e,\quad H=2^{\lfloor(e-2)/2\rfloor}.
 \tag{15.2}
$$

Here s_2(n) is the binary digit sum and e/n->1 by Legendre's formula.
For e>=2, 2H^2<M. By (14.3) and the first inequality in (15.1),
a,z<=H eventually. The exact adjacency condition gives

$$
Va\equiv \sigma z\pmod M
 \quad\Longleftrightarrow\quad
 V(\sigma a/z)\equiv1\pmod M.
 \tag{15.3}
$$

All rational congruences here have odd denominators, hence are defined.
There is at most one signed reduced fraction of the form sigma a/z with
1<=a,z<=H, both odd. If two existed, the congruence would imply

$$
M\mid\sigma a z'-\sigma' a'z,\qquad
 |\sigma a z'-\sigma' a'z|\le 2H^2<M.
$$

The determinant is therefore zero, and positivity and reducedness
give the same fraction and sign. This argument is independent of
an integer square root of n!+1 and does not require enumeration.

**Exact gate after the asymptotic reduction.** Form the reference U,V at
the prescribed real cutoff X. If no signed rational satisfying (15.3)
and the height bounds exists, the near-minimal-support alternative is
impossible. If it exists, test the necessary unitary conditions a|U,
z|V, gcd(a,U/a)=gcd(z,V/z)=1. Finally the exact equation is

$$
Va^2-Uz^2=\sigma az.                                     \tag{15.4}
$$

Under the divisor conditions this equation is equivalent to E-D=sigma,
because E-D=(Va^2-Uz^2)/(az). Together with DE=N it is sufficient
for a Brown solution, regardless of whether the support bound was used.
The reconstructed pair must also obey the proposed support restriction
to belong to that subclass.

**Concrete scope for (9.1).** rho=9/16, b=1/9, c=C_*.
The hypotheses (15.1) hold with epsilon=1/4:
rho arcosh(1+1/8)<=rho/2=9/32<log 2/2, and 5/4<2^(16/9).
Consequently the above unique-residue gate applies eventually
throughout the class

$$
k_S(D)\le \frac54\frac{81}{16}C_\ast
                        \frac{n^{1/9}}{\log n}.
 \tag{15.5}
$$

This does not assert an effective onset. The exact congruence and
uniqueness hold for any index satisfying the displayed arithmetic
hypotheses; the support-to-height transfer is asymptotic.

More generally, any fixed finite set T of primes on E must obey

$$
W(T)=\sum_{p\in T}\frac{\log p}{p-1}\le \rho\log(1+\epsilon)
 \tag{15.6}
$$

in the limit, by applying JVR.7 with its stated fixed T correction.
In the equality case no strict exclusion follows. In particular every
fixed prime with weight strictly above the right side is forced onto D
eventually; at epsilon=0 every fixed prime is eventually on D.
For a finite T occurring on only a subsequence apply the same argument
to that subsequence.

### 15.1 Remaining pointwise height question

For odd V and M=2^e define

$$
{\cal H} _ n(V)=\frac1n\min\lbrace\log(az):
 a,z\text{ positive odd coprime integers},\ Va\equiv\pm z\pmod M\rbrace.
$$

The set is nonempty (take a=1 and the positive residue of V modulo M).
Equation (14.2) proves that a near-minimal Brown side needs

$$
\limsup{\cal H} _ n(V)\le
 2\rho\operatorname{arcosh}(1+\epsilon/2).
$$

Thus a uniform positive lower bound on this actual modular rational
height would prove a positive support excess, with the coefficient
given by (14.6) and the dyadic allocation constraint (15.1).
There is no such lower bound here: V is a prescribed prime product
whose residue is not known to be equidistributed or far from small
rational numbers. Its ordinary real size is not a substitute.
This is the first unresolved arithmetic step of this reduction.

## 16. Squarefree parts and the near-extremal allocation

For a positive integer t, sf(t) is the product of primes with odd
valuation. The squarefree part here is not the radical.

### 16.1 JVR.13: a specified terminal squareclass

Use the selector (9.1) and reference U,V. JVR.3 with h=2, d=8 gives

$$
\frac{\log\operatorname{sf}(U)}n\longrightarrow\frac{\log2}{4},
 \qquad
 \frac{\log\operatorname{sf}(V)}n\longrightarrow\frac{3\log2}{4}.
 \tag{16.1}
$$

To verify this, the odd exponent primes of U outside p<=X are
exactly those congruent to 1 modulo 8. The selected odd primes below
X contribute at most theta(X)=o(n), and the prime 2 is immaterial.
Each of the four prime classes has odd-valuation count
(log 2/4+o(1)) n/log n. For any fixed eta>0, primes below n^(1-eta)
have negligible count and logarithmic weight on this scale;
the remaining log p/log n is between 1-eta and 1. Taking eta to zero
converts the count into (16.1). The two reference squarefree parts
multiply to sf(N).

Since a,z are unitary divisors on opposite sides,

$$
\operatorname{sf}(D)=\operatorname{sf}(U)
            \operatorname{sf}(z)/\operatorname{sf}(a).
$$

Both exchanged squarefree logarithms lie between zero and the
corresponding exchanged logarithm. Therefore the absolute change
is at most max(log a,log z), not their sum.
The analogous relation holds for E. Under the stability hypothesis,

$$
\limsup\left|\frac{\log\operatorname{sf}(D)}n-\frac{\log2}{4}\right|
 \le \rho\operatorname{arcosh}(1+\epsilon/2),
 \tag{16.2}
$$

and replace log2/4 by 3log2/4 for E. In particular at the support
minimum the squarefree logarithms have the two distinct fixed limits
(16.1), rather than merely tending to infinity. At every fixed
terminal band, mismatched prime counts are o(n/log n) when epsilon=0:
each mismatch there contributes at least log p to log(az)=o(n).

If one squarefree logarithm is o(n), a strict support excess follows
already from (16.2). Specifically if log sf(D)=o(n), then
liminf k_S(D)/(\rho X/log X) is at least

$$
1+2\left(\cosh\left(\frac{\log2}{4\rho}\right)-1\right)>1.
 \tag{16.3}
$$

If log sf(E)=o(n), replace log2 by 3log2 in the numerator.
For proof, take a subsequence approaching the liminf if finite and
apply (16.2); an infinite liminf already satisfies the bound.
These are strict improvements for specified subclasses; they use
balance and the small-squareclass premise, not adjacency itself.

### 16.2 JVR.14: a sharp support exponent with a sparse squareclass

Again fix (9.1). Suppose for some fixed 0<=alpha<=1, along a sequence
of logarithmically balanced unitary splits,

$$
\log\operatorname{sf}(D)\le n^{\alpha+o(1)}.
$$

Let beta be any limit of log(1+k_S(D))/log n. Then

$$
\boxed{\beta\ge B(\alpha):=
 \begin{cases}
 1-8\alpha/3,&0\le\alpha\le3/11,\\
 (3-2\alpha)/9,&3/11\le\alpha\le1.
 \end{cases}}
 \tag{16.4}
$$

This applies to every Brown sequence with the indicated squareclass
condition, with the usual equivalent epsilon-loss interpretation.

**Proof.** The sixteen joint cells fall into four groups:

| | selected | unselected |
|---|---:|---:|
| odd valuation | 6 | 2 |
| even valuation | 3 | 5 |

An odd cell of D has count at most n^(alpha+o(1)) since each such prime
contributes at least log2 to log sf(D). A selected cell has count
at most k_S(D). Applying (2.2) on a subsequence realizing beta,

$$
8\le 5+2\alpha+3\beta+6\min(\alpha,\beta).
$$

The right hand side is increasing in beta. At beta=alpha it equals
5+11alpha, so solving on the two sides of that breakpoint gives
(16.4), including equality at alpha=3/11. QED.

If alpha<1, the opposite neighbor E contains all but o(n/log n) of
the selected odd-valuation primes, since those on D number at most
n^(alpha+o(1)). JVR.3 therefore gives

$$
k_S(E)\ge (3\log2/4-o(1))\thinspace n/\log n.                       \tag{16.5}
$$

The bound for D is sharp at the logarithmic-balance level: in JVR.4
choose exponents 1 on the five unselected even cells, alpha on the two
unselected odd cells, B(alpha) on the three selected even cells and
min(alpha,B(alpha)) on the six selected odd cells. Give E exponent one
on every cell. The sum for D is exactly eight. Thus the feasible-region
theorem constructs such factors with the stated support exponent and
squarefree logarithm at most n^(alpha+o(1)), since each prime logarithm
is at most log n. If alpha=0 the squarefree logarithm may be zero or
subpolynomial; the construction is not claimed to have an exact square.

For actual square neighbors, alpha=0 applies and both selected support
exponents are one. This does not settle the existence of square-neighbor
solutions; it proves that this family is outside the near-minimal
support regime. For arbitrary Brown solutions the necessary alpha
restriction has not been established.

## 17. JVR.15: congruence barriers at a superlogarithmic cutoff

This section strengthens both Section 5 and the sharpness results.
Write

$$
M(y)=\operatorname{lcm}(1,\dots,\lfloor y\rfloor),\qquad
 \lambda(M)=\exp((\mathbb Z/M\mathbb Z)^\times).
$$

Here exp of a group is its exponent (not the real exponential).
Davenport's constant d(G) in this section means the least positive
length of a sequence guaranteeing a nonempty identity-product
subsequence; it is not the zero-sum-free maximum.

### 17.1 Two published inputs

For finite abelian G, the van Emde Boas--Kruyswijk bound, in Alford,
Granville and Pomerance [R7, Theorem 2, p.706], gives

$$
d(G)\le \left\lceil \exp(G)(1+\log(|G|/\exp(G)))\right\rceil.
 \tag{17.1}
$$

The maximum order of an element equals the exponent for finite
abelian groups. The ceiling suffices for our application.

The standard upper-bound sieve, as stated in Luca--Pomerance
[R8, Lemma 3.1, second assertion, p.6 of the author PDF], gives,
uniformly for positive integers k and t>1,

$$
\operatorname{card}\lbrace q\le t:q,\ kq+1\text{ prime}\rbrace
 \ll \frac{k}{\varphi(k)}\frac{t}{(\log t)^2}.
 \tag{17.2}
$$

Both relevant pages were opened and their rendered originals inspected
during this continuation. No conjecture on prime pairs is assumed.

### 17.2 A small exponent of the universal small-modulus group

**Lemma.** As y tends to infinity,

$$
\boxed{\log\lambda(M(y))\ll
                  y\log\log y/\log y.}                    \tag{17.3}
$$

**Proof.** The Chinese remainder theorem and Euler's theorem imply
lambda(M(y)) divides the lcm of p^(a-1)(p-1) over primes p<=y,
with a=floor(log y/log p). Each such totient is <=y.
Consequently every prime power dividing lambda(M(y)) is <=y.
The contribution of powers beyond the first is
O(sqrt(y) log y). The first powers of primes q<=y/log y contribute
O(y/log y), by the prime number theorem.

If q>y/log y divides lambda(M(y)), then for large y it exceeds sqrt y.
It cannot arise from p^(a-1) because that would require p^2<=y.
Thus q divides p-1 for some prime p<=y, so p=kq+1 with
1<=k<=log y. By (17.2), the number of such q for a given k is at most

$$
O\left(\frac{k}{\varphi(k)}\frac{y/k}{\log^2(y/k)}\right)
 =O\left(\frac{y}{\varphi(k)\log^2 y}\right)
$$

uniformly in this range. Multiplying by log y and summing gives
O((y/log y) sum_{k<=log y}1/phi(k)).
For completeness,

$$
\sum_{k\le T}\frac1{\varphi(k)}
 =\sum_{d\le T}\frac{\mu^2(d)}{d\varphi(d)}
                         \sum_{j\le T/d}\frac1j
 \ll 1+\log T,
$$

using k/phi(k)=sum_{d|k}mu^2(d)/phi(d); the infinite sum of
mu^2(d)/(d phi(d)) converges by its Euler product.
The resulting large-prime contribution is
O(y log log y/log y). Add the other two bounds. QED.

In particular log lambda(M(y))=o(y), a useful contrast with
log M(y)~y. The calculation did not require any growing-modulus
prime number theorem.

### 17.3 The new cutoff

Fix b>0 as in Section 14. There exists an absolute-for-fixed-b
constant c_b>0 such that for every integer sequence y_n->infinity with

$$
y_n\le c_b\frac{\log n\thinspace\log\log n}{\log\log\log n}          \tag{17.4}
$$

for all sufficiently large n, the Davenport constant of
G_n=(Z/M(y_n)Z)^times satisfies

$$
d(G_n)=O(n^{b/2}).
 \tag{17.5}
$$

No numerical value for c_b is claimed. Indeed log M(y)=O(y)
and (17.1)--(17.3) give log d(G_n) <=
O(y log log y/log y)+O(log(2+y)).
At the upper envelope in (17.4) the first expression is at most
C c_b log n eventually for an absolute C. Monotonicity of the
elementary bound for sufficiently large y allows smaller cutoffs.
Choose c_b so that C c_b<b/3; the logarithmic additive term is
o(log n), giving (17.5). For the little-o version of (17.4),
d(G_n)=n^{o(1)}. An explicit scale not needing the unknown constant
is y_n=floor(log n sqrt(log log n)), which is in the little-o range.

The modulus M(y_n) itself can be much larger than any fixed power of n;
its group exponent rather than its size is the crucial quantity.
It nevertheless divides N for large n: every prime power p^a<=y_n
is available in n!, and for p=2 the factor 2^(a+2)<=4y_n<=n
guarantees availability after dividing by four. All its prime factors
are <=y_n=o(n^b).

### 17.4 JVR.16: sharp support and stability with all these congruences

Fix a selector rho>1/2 and any fixed x>=0. For all sufficiently
large n there exist exact unitary splits D E=N with

$$
\log D=\log E=L/2+o(n),\quad E>D,\quad E/D\to\infty,
$$

$$
\Delta_n\to2\cosh(x/\rho)-2,\qquad
 \frac{\log(az)}{n}\to2x
$$

(where a,z refer to the unshifted reference X), and simultaneously

$$
\boxed{M(y_n)\mid D,\qquad E\equiv1\pmod{M(y_n)},\qquad
                   E-D\equiv1\pmod q\quad(1\le q\le y_n).}
 \tag{17.6}
$$

Here y_n may obey (17.4), including the explicit superlogarithmic example.

**Proof.** Start from the reference partition with slightly smaller
cutoff X'=X(1-eta_n), where eta_n>0 will tend to zero sufficiently
slowly. Swap the two bands of Section 14.1 using X' instead of X.
The E-side consists entirely of selected primes above
X' exp(-x/rho), which is comparable to X. In particular E is
coprime to M(y_n), and D contains all its required prime powers.

Use the group G_n and repeatedly extract identity-product subsequences
of the blocks in E until fewer than d(G_n) remain. Transfer just the
residual blocks to D. The retained product E is one modulo M(y_n).
Each moved prime is at least a fixed positive multiple of X, so
its normalized block weight is O(log X/X). By (17.5) the total
number transferred is o(X/log X), and total logarithmic weight
transferred is o(n). These losses are uniform for X'/X in [1/2,1]
and the fixed x. Thus the leading count, both exchanged masses and
the stronger balance are unaffected. Relative to the unshifted
reference the extra disagreements due to the slight cutoff shift
have weight o(n) by JVR.6 and count o(X/log X) by (8.1), uniformly
on the fixed multiplicative ranges involved.

Before the residual transfer the log E minus L/2 is
rho eta_n n+o(eta_n n) if eta_n is chosen slowly enough.
Indeed the reference tail gains -rho log(1-eta_n)n,
and the two bands' weights still cancel to o(n), uniformly.
Choose eta_n tending to zero but dominating the uniform errors
(including the transfer bound), and with eta_n n tending to infinity.
The final E is then larger than D, with log(E/D) tending to infinity.
The congruence survives since it holds by the retained product.
This proves (17.6) and all the claimed limits. QED.

At x=0 this combines the previously separate sharpness statements
JVR.5 and JVR.8, and permits a much larger common modulus. At x>0 it
also attains the exact quantitative stability law. It does not
impose the full old-prime blocks of N in the common modulus;
notably the dyadic precision in (15.2) has order n in its exponent,
whereas M(y_n) uses only order log y_n at 2.

**Full exponent region as well.** If y_n is in the little-o
version of (17.4), then d(G_n)=n^{o(1)}. Starting with any feasible
profile of JVR.4, move the at most pi(y_n)=n^{o(1)} blocks at primes
dividing M(y_n) into A, then extract identity products from B as in
Section 5 using the sharper residual bound. The number of changed
blocks is n^{o(1)}, so JVR.1 gives o(L) total weight, and each
limiting exponent is preserved. The same diagonal argument as
Section 5 yields the ordered nonadjacent construction. Here no
o(n) balance is asserted for arbitrary profiles; that stronger
precision in the preceding theorem uses the large-prime support of E.

## 18. Continuation audit and next obligations

The main mathematical gains are exact in the stated asymptotic models.
They narrow any hypothetical near-minimal Brown split to an explicit
reference and a small, uniquely determined signed rational correction.
The strict support increase for small squarefree labels is proved in
that subclass. It is not an unconditional positive increase for
both neighbors of every Brown index.

Self-audit and potential failure points:

- The reference cutoff X grows like n^b with b>0 fixed. The weighted
  tail and unweighted sublinear count inputs are those of JVR.6 and
  (8.1); the latter is not applied at scale n. Their uniformity over
  fixed multiplicative ranges is essential.
- The proof of (14.5) avoids ordering exact valuations. In the region
  below each comparison point the total possible negative error is
  o(1), because O(X/log X) primes times
  O(log X/X^2+log X/n) tends to zero. Above the point the upper
  bound is exact; no error times all primes through n is used.
- In the stability theorem log D=log E=L/2+o(n) is essential,
  not only log D/L->1/2. Boundedness of the exchanged mass follows
  from the selected count bound before subsequential limits are used.
- Rational reconstruction uses both signs and strict 2H^2<M.
  Denominators are odd; the dyadic normalization in N is e=v_2(n!)-2.
  There is no guarantee a small fraction exists or that it passes
  the divisor tests. The proof does not turn uniqueness into absence.
- The squarefree argument uses the parity kernel, not the complete
  prime-power mass; the asymptotic coefficient is converted from
  the raw count, not from the uniform valuation-mass law.
- The Carmichael exponent is not the group order; the lcm can be
  very large even when the zero-sum bound is small. Lemma (17.3)
  controls all prime powers, and the uniform sieve is used with
  t=y/k, k<=log y. No assertion relies on the 2026 preprints about
  Davenport's constant.
- The modulus M(y_n) need not be <=n. Its divisibility in N is
  proved prime power by prime power. Only large-prime residual
  transfers are used for the sharp-constant and o(n) statements.
- These are written proofs, not finite verification. The preceding
  AI review status is inherited only for earlier inputs; there has
  been no new independent referee pass in this continuation.

**First open step for the near-minimum class.** Determine a positive
uniform lower bound for the actual dyadic rational height in Section
15.1, or prove that its unique reconstructed small fraction fails the
unitary conditions or (15.4) for every sufficiently large n in the
specified class. The exact missing congruence is not replaced by a
fixed-prime residue estimate. A uniform lower bound at the full
dyadic precision would produce a strict support excess through the
sharp inequality (14.6).

A next lemma that does not assume any distribution of actual factorial
products would suffice in a weaker form: for the concrete selector,
prove that there is a fixed h_0>0 such that for all sufficiently large
n, every pair of odd coprime unitary divisors a|U, z|V with
Va congruent to plus or minus z modulo 2^e satisfies log(az)>=h_0 n.
This is an open target. If proved, (14.2) would give a positive
increase over the sharp support constant (with D even, or else JVR.7
already gives a larger constant). It would not exclude the more
diffuse solutions. The superlogarithmic constructions explain why a
proof using only much smaller common moduli cannot establish the same
adjacency-sensitive support improvement.

### Additional checked references

**R7.** W. R. Alford, A. Granville and C. Pomerance, *There are
infinitely many Carmichael numbers*, Annals of Mathematics (2) 139
(1994), 703--722, Theorem 2, printed p.706.
[Author-hosted scan](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=4),
[official publication and DOI](https://annals.math.princeton.edu/1994/193-3/p06).
The scan's running header says volume 140, whereas the journal's
official article record says 139; the theorem and printed page agree.
Only its finite abelian group identity-product bound is used.

**R8.** Florian Luca and Carl Pomerance, *On the range of Carmichael's
universal-exponent function*, author manuscript dated August 23, 2013,
Lemma 3.1, second assertion, printed p.6.
[Author-hosted PDF](https://www.math.dartmouth.edu/~carlp/rangeoflambda12.pdf#page=6).
The stated uniform upper-bound sieve is the only imported estimate
beyond the earlier sources. The Carmichael exponent bound (17.3)
and its applications are derived here, not attributed to that paper.
No priority claim is made.

**Continuation closeout.** Live reservations and open PRs were rechecked
before the update; the remote tip and one-file change are checked after
the commit. The classification remains open, with no new finite range
excluded.


## 19. Final continuation: unrestricted fixed excess, two-index residue laws and multiplicative spacing

**Final manuscript checkpoint, 14 December 2026. AI written deductions pending
independent review.** The research direction K130 is now closed for this
conversation, not proved to completion as a conjecture. The classification
of Brown indices remains open. No new individual index or finite interval
is excluded. All deductions in Sections 19--26 are mathematical, without
Lean, research code, experiments, enumeration of candidate solutions or
counterexample searches. The new proofs were self-audited; no fresh independent
referee is claimed. No abc, GRH, announced hypothesis or finite Brown search
is used. The analytic support-to-height deductions use the preceding JVR.6,
JVR.7 and JVR.10, with their pending-review status. The new moving two-index
law is proved using the same classical analytic tools but with a new
dominant-phase analysis.

Resumed the sole manuscript at 8f1bcc26a253f70ccb7b9c249f57e40602ed6c88.
All refs and open PRs were rechecked at the start and before the final
write. Main remains b8e880e8832e69f9c555d469284b6b92043a58f6. New or
advanced scopes were inspected at frey-archimedean-degree (fd762cf),
frey-two-selmer-growth (0ec9c0b), odd-division-field-maximality (08ea194),
and full-unit-triple-descent (a13bce1). These concern distinct invariants
or full unit-target triples, not joint support and its reference partition.
The pair divisibility below is the known C5.40 refinement, reproved here
for the needed common blocks; general multi-index counting and Pell
periods remain with their existing reservations. C10.19--20 uses moving
reciprocal phases for valuation parity correlations; the present
fixed-dimensional mod-four limit at arbitrary bounded index ratios
is a separate application, not an assertion of priority for the method.
No competing reservation or open PR was found. The original branch and
base are unchanged. The referenced parent workspace files are still
unavailable. The previous evidence and attribution records are preserved;
this continuation uses GPT-6.2, with the requested gpt-6.2-sol-web
commit label (the exact thinking-effort setting is not independently
verified).

### 19.1 Final results at a glance

In the concrete selector (9.1), put rho=9/16, b=1/9 and X=C_* n^b.
The final results are:

- JVR.17: a single rational reconstruction from a fixed prime prefix
  handles every fixed multiplicative excess, not only the 25 percent
  subclass and not only the even orientation.
- JVR.18: the exchanged block height is bounded in terms of a support
  exponent s, even when the excess grows polynomially.
- JVR.19: a modular reconstruction using the entire reference U works
  for s<1/3; a real continued-fraction reconstruction works for s<5/9.
- JVR.20: a moving two-index joint valuation law on fixed logarithmic
  prime bands, with exact rational-line and independent torus limits.
- JVR.21: two Brown indices with a neighbor of selected support exponent
  b+o(1) must have multiplicative separation at least 7/5-o(1).
  Thus for each fixed support envelope n^(b+o(1)), the qualifying
  counting function is at most (1/log(7/5)+o(1)) log X.
- JVR.22: at the limiting gap ratio 7/5, the discrepancy |5m-7n|
  must have power exponent one; more generally, support exponents
  below 2/9 force a fixed multiplicative gap, and support exponents
  from 2/9 up to 1/3 obey an explicit polynomial spacing restriction.

The pointwise reconstruction gates are necessary conditions plus exact
final arithmetic tests, not a uniform exclusion theorem. The spacing
results do not exclude a single isolated fourth index.

## 20. JVR.17: a prime-prefix rational reconstruction allowing omitted blocks

Here the selector is arbitrary with fixed rho>1/2 and b as in Section 14.
Write N=n!/4, L=log N, X=c n^b, and

$$
K_n=\rho X/\log X,\qquad
 V=\prod_{\substack{p>X\cr p\text{ selected}}}p^{e_p},\qquad U=N/V .
$$

Suppose D,E are the two positive consecutive factors of N at a Brown
index, and E-D=sigma in {+1,-1}. As in (14.1), put

$$
a=\gcd(U,E),\quad z=\gcd(V,D),\quad
 D=Uz/a,\quad E=Va/z .
$$

All exchanged prime powers are complete; a and z are positive and
coprime, and a|U, z|V are unitary divisors. The exact equality is

$$
Va^2-Uz^2=\sigma az.                                      \tag{20.1}
$$

Let P be a fixed positive prime cutoff, and define

$$
M=\prod_{p\le P}p^{e_p},\qquad W(P)=\sum_{p\le P}\frac{\log p}{p-1}.
$$

Eventually P<X and M divides U with complete prime-power blocks; in
particular gcd(M,V)=1. Put g=gcd(M,a). At primes of M not in a, D
is divisible by the full block. There E is congruent to sigma.
Primes of M in a contribute exactly their full block to g. Hence

$$
M/g\mid Va-\sigma z,\qquad M\mid g(Va-\sigma z).           \tag{20.2}
$$

This remains valid if D is odd, if a contains the full dyadic block,
and if some other small primes are omitted from D. Equation (20.2)
alone does not enforce the adjacency congruences at omitted primes:
it is a necessary, not sufficient, condition. Equation (20.1) is
retained as the final exact test.

### 20.1 Finite reconstruction lemma (including nonunit numerators)

Let M>1, gcd(V,M)=1, and let H,G>=1 be integer bounds. Suppose

$$
1\le a,z\le H,\quad \gcd(a,z)=1,\quad
 1\le g=\gcd(M,a)\le G,\quad M\mid g(Va-\sigma z).
$$

If M>2(GH)^2, at most one signed reduced ratio sigma z/a can occur.

Proof: take R to be the least positive residue of V modulo M. Each
candidate gives a nonzero vector (g a,sigma g z) in the lattice

$$
\Lambda=\lbrace(q,t)\in{\mathbb Z}^2:\ t\equiv Rq\pmod M\rbrace.
$$

Its two coordinates have magnitude at most GH. The determinant of
any two such vectors is a multiple of M and has magnitude at most
2(GH)^2<M. It must vanish. The positive first coordinate and
gcd(a,z)=1 determine a,z and sigma from their common slope.
No assumption that a is invertible modulo M is used.

There is an exact continued-fraction description, not just uniqueness.
For a candidate let k=(Rga-sigma gz)/M. Reducing the fraction k/(ga)
gives p/q with q<=GH and

$$
0<|Rq-Mp|\le GH,\qquad
 |R/M-p/q|\le GH/(Mq)<1/(2q^2).
$$

The strict nonzero residual follows from gcd(R,M)=1 and q<M.
Legendre's criterion for rational approximation [R9] makes p/q a
convergent of R/M. At most one such reduced convergent with the
indicated denominator and residual bounds can occur: the determinant
argument shows collinearity, and gcd(p,q)=1 then fixes the positive
denominator and numerator of the convergent. Its residual divided
by q is the signed correction sigma z/a. Conversely, any recovered
ratio must still pass a,z<=H, g<=G, the exact divisibility (20.2),
the unitary conditions and (20.1). This is a finite mathematical
reconstruction criterion, not an executed search.

There is also a necessary partial-quotient condition. For a
nonterminal convergent p_j/q_j of R/M, its error is
1/[q_j^2(tail_{j+1}+q_{j-1}/q_j)] by the determinant identity for
consecutive convergents. The complete quotient tail_{j+1} is between
the next partial quotient A_{j+1} and A_{j+1}+1. Thus
the above residual bound implies

$$
A_{j+1}+2> M/(GHq_j)\ge M/(GH)^2 .                       \tag{20.3}
$$

The terminal convergent R/M has residual zero and cannot be the
candidate. Either finite continued-fraction convention is harmless:
the strict Legendre inequality identifies a convergent; the
nonterminal error identity applies in a convention containing it.
The cases q=1 and initial convergent are included.

### 20.2 Any fixed multiplicative excess

Fix C>=1, and consider every sufficiently large Brown index with

$$
k_S(D)\le C K_n .
$$

By JVR.10 put

$$
H_C=\rho\operatorname{arcosh}((C+1)/2).
$$

The exchanged heights satisfy max(log a,log z)<= (H_C+o(1)) n,
uniformly on this class. By JVR.7 with fixed forbidden primes,
as in (15.6), any fixed finite set T of primes on E must have

$$
W(T)\le\rho\log C
$$

if it occurs at arbitrarily large indices of this class. For the
finitely many subsets of primes <=P this yields, uniformly,

$$
\log g/n\le\rho\log C+o(1).
$$

Choose any fixed t>H_C and v>rho log C. The prime number theorem
and partial summation give W(P)->infinity, so choose a fixed P
with W(P)>2(t+v). Legendre's formula gives log M/n->W(P).
Take H=ceil(exp(tn)), G=ceil(exp(vn)); eventually M>2(GH)^2.
The finite criterion of Section 20.1 therefore applies.

This proves the claimed reconstruction for every fixed C, regardless
of parity or omissions. Unlike the previous dyadic gate, the
threshold is not restricted by one prime block. In the concrete
selector the old 25 percent threshold is subsumed; the old dyadic
gate can still use a smaller modulus in that particular subclass.

Furthermore (20.3) implies that along this class the maximum partial
quotient of the continued fraction of (V mod M)/M satisfies

$$
\liminf\frac{\log(2+\max A_j)}n
 \ge W(P)-2(H_C+\rho\log C)                               \tag{20.4}
$$

for every fixed P with positive right side. Use t,v arbitrarily
close to the strict lower limits. The error statements are
asymptotic, with no evaluated onset. In particular at C=1 the
right side is W(P); any such unbounded sequence requires a partial
quotient exponentially large at essentially the full logarithmic
size of every fixed prefix modulus. No bound excluding those
partial quotients has been proved here.

The proof uses the full prime powers of the prefix, rather than a
modulus formed from small integers only. It is not contradicted by
JVR.16: the latter modulus has much smaller prime-power exponents.

## 21. JVR.18--19: a polynomial support envelope and two reconstruction scales

Fix an arbitrary selector rho>1/2 and suppose, along a sequence of
logarithmically balanced unitary splits DE=N,

$$
\log D=\log E=L/2+o(L),\qquad k_S(D)\le n^{s+o(1)}
 \quad(b\le s\le1).
$$

In this section the weaker balance precision is sufficient for
the normalized exponents. The reference U,V satisfies log U=log V=
L/2+o(n), by JVR.6. With a,z as before,

$$
\boxed{\limsup\frac{\log a}{L},\space
        \limsup\frac{\log z}{L}\le\rho(s-b).}              \tag{21.1}
$$

Proof: all primes in z are selected, exceed X, and divide D.
Fix delta>0 with s+delta<1, and put Y=n^(s+delta).
The full selected block weight in (X,Y] is
(rho(s+delta-b)+o(1))L by the difference of the tail estimates.
Above Y, the selected primes in D number at most n^(s+o(1));
each complete block has log weight at most 2n log n/Y by
Legendre's formula. Their combined weight is o(L). Let delta
decrease to zero. At s=1 use the entire V of log weight
(1/2+o(1))L=rho(1-b)L+o(L). Since
log a-log z=log U-log D=o(L), (21.1) follows.
If s<b, the earlier support bound JVR.2 rules out this sequence.
For Brown neighbors, or with a common bound |log D−L/2|<=eta(n)L
for a specified eta(n)->0, the conclusions hold uniformly for a fixed envelope
k_S(D)<=n^s, or k_S(D)<=n^(s+xi(n)) with a specified xi(n)->0,
by the sequential criterion for a uniform asymptotic bound.

For a Brown solution, (20.1) holds exactly, so there are two
ways to use (21.1):

**Full reference modulus.** Take M=U, g=a in the finite lemma.
With a,z<=H=N^t (round to an integer), it suffices that U>2H^4.
Thus the gate applies at every sufficiently large qualifying
index whenever

$$
\rho(s-b)<1/8,\quad\text{equivalently}\quad
                  s<1-\frac{3}{8\rho}.                    \tag{21.2}
$$

Choose t strictly between rho(s-b) and 1/8. This is a modular
reconstruction at the larger modulus U, distinct from the
fixed-prefix gate which has log M of order n.

**Real reference approximation.** Put T=sqrt(V/U)>0. Dividing
(20.1) by Ua^2 gives the exact equality

$$
T^2-(z/a)^2=\frac{\sigma z}{Ua}.
$$

Consequently

$$
0<|T-z/a|
 =\frac{z/a}{U(T+z/a)}<1/U.                                \tag{21.3}
$$

If a,z<=H and U>2H^2, there is at most one such reduced
positive fraction z/a: two distinct fractions differ by at
least 1/H^2>2/U. Moreover (21.3) is less than 1/(2a^2),
so Legendre's theorem makes z/a a convergent of T.
Its sign sigma is fixed by T-z/a. All comparisons can be
made as inequalities of positive rational squares; no
numerical approximation is required. A rational T causes
no exception to the strict approximation argument.

Choose t between rho(s-b) and 1/4. The sufficient condition
for the large-index real gate becomes

$$
\boxed{s<1-\frac1{4\rho}.}                                 \tag{21.4}
$$

For the concrete selector rho=9/16, b=1/9, these two ranges
are respectively s<1/3 and s<5/9. They are strict; nothing is
asserted at the endpoints. The real gate can use a larger
support exponent but depends on the real square root of a
reference ratio. In fact T=sqrt(N)/U, so it is not an
independent way to evaluate the original square root, and no
speed advantage or automatic rejection follows. Its value
is the specified denominator and unitary-divisor constraints.
Neither gate proves that the reconstructed correction fails
for every index in its range.

## 22. JVR.20: a moving two-index joint valuation law

This section proves the input for the final spacing result.
It concerns prime statistics for arbitrary integer indices n,m,
not presumed Brown. All analytic moduli and the number of active
Legendre floors on a fixed power band are fixed.

Let n,m tend to infinity with n<m and m/n->r, 1<=r<infinity.
Fix h,d>=1 and a reduced progression s_0 modulo d. Write
e_p(n)=v_p(n!/4), e_p(m)=v_p(m!/4). Consider a fixed power band
with coordinate x=log p/log n, bounded away from zero and one.
On a closed subband I=[l,u] strictly between 1/(J+1) and 1/J,
the number J of active floors is the same for n and m for all
large n, by m/n=O(1). The prime 2 is absent. Use the torus
coordinates

$$
t_j=\lbrace n/(hp^j)\rbrace,\quad t' _ j=\lbrace m/(hp^j)\rbrace,\quad 1\le j\le J.
$$

Normalize the positive measure in the progression by assigning
each such prime mass log p/(p log n).

If r is irrational, the limiting measure on the band is
(u-l)/phi(d) times full Haar measure on the 2J-dimensional
torus. In particular the two valuation residues are independent
uniform residues modulo h.

If r=A/B is rational in lowest terms, put delta_n=Bm-An.
Pass, if necessary, to a subsequence on which

$$
\chi=\lim\frac{\log(1+|\delta_n|)}{\log n}\in[0,1]
$$

exists. When chi=0 the case delta_n=0 is allowed, even
infinitely often. Avoid also the finitely many positive
breakpoints chi/j and (1-chi)/(j-k) for distinct active digit
indices j,k. On each remaining closed subband, each pair
(t_j,t'_j) has the following Haar law:

- if jx<chi throughout the band, the pair is uniform on the
  two-dimensional torus;
- if jx>chi throughout the band, the pair has Haar law
  (B t,A t) mod 1 for uniform t on the circle.

The J pairs are independent under the limit measure. Thus the
two valuation residues are obtained by adding the J independent
digit-pair residues modulo h. One full-torus pair suffices to
make the resulting sum uniform on the two-dimensional residue
group. If all pairs have rational-line law, the sum is the
J-fold convolution of that single digit-pair law.

These statements are limits along the specified sequence,
not a claim of uniform estimates over all growing h,d, J or
rational denominators.

### 22.1 Proof by fixed Fourier frequencies

Fix integer Fourier coefficients alpha_j,beta_j, not all zero.
Their phase, before imposing a prime progression, is

$$
F(p)=\frac1h\sum_{j=1}^J(\alpha_j n+\beta_j m)p^{-j}.
$$

In the irrational case every nonzero coefficient pair gives a
coefficient comparable in magnitude to n. The first nonzero
power dominates by a fixed power of n throughout the band.

In the rational case a nonzero coefficient with
B alpha_j+A beta_j !=0 has magnitude comparable to n.
A resonant coefficient with B alpha_j+A beta_j=0 is exactly
beta_j delta_n/B. For chi>0 its nonzero magnitude has exponent
chi in n; when chi=0 it is at most subpolynomial. The sizes of
the corresponding terms on a dyadic segment p comparable to
P=n^x have exponents 1-jx and chi-jx, respectively. Away
from the listed breakpoints, these exponents are either
strictly negative for all nonzero terms, or a single
positive exponent is strictly greatest, separated from the
others and from zero by a fixed margin on the closed band.
The margin may depend on the band and sequence. If chi=1
the crossover values are zero and there is still a unique
largest exponent among different powers. The comparison
does not require a particular sign of delta_n.

In the first case F(p)->0 uniformly; the Fourier character
tends to one. In the second case let the dominant term have
amplitude T=|c_j|P^(-j), where c_j is its coefficient including
1/h. For some fixed eta_0>0 we have n^eta_0<<T<<n.
Every other term is smaller by a fixed power of n. The same
dominance holds for any prescribed fixed derivative order,
because the active degrees and derivative orders are fixed.
The relevant exponential sum over primes is

$$
\sum_{P<p\le Y}\log p\ e(F(p)+\theta p)
             =O(P n^{-\eta_1})                            \tag{22.1}
$$

uniformly on each dyadic subinterval in the closed band,
for fixed theta and some eta_1>0.

Here is the verification that the moving, possibly nonleading
dominant term permits (22.1). The derivative estimate is
Heath-Brown's Theorem 1 [R2], rechecked on the rendered printed
page 3 in this continuation. If n^{l/4}<=M=O(n), a derivative of
fixed order k has magnitude comparable to R M^(-k) with
n^zeta<<R<<n, and 0<zeta fixed, choose a fixed k>8/l. The
bound (6.7), with sufficiently small fixed epsilon, then
gives O(M n^(-zeta')) for some zeta'>0. All length exponents
before substituting the derivative size are positive, so it
holds on any subinterval of length O(M) by replacing the
interval length by O(M). Conjugation handles a negative
dominant derivative. This step never uses the logarithmic
amplitude regime.

Use the exact Vaughan decomposition (6.10) at cutoff P^(1/3).
For Type I the inner scales M>=cP^(1/3) and derivative
amplitude comparable to T give that power saving uniformly.
The grouped coefficient is at most log t as explained in
Section 6.3, and partial summation for the inner logarithm
and the outer harmonic sum cost only logarithmic factors.

For Type II, with inner scales M,W comparable to the
factor ranges, MW comparable to P and M,W>=cP^(1/3), apply
Cauchy--Schwarz to the variable with divisor-bounded
coefficient (its second moment is O(M(log n)^3)).
Expand pairs v,w in the other variable. Pairs with
|v-w|<W n^(-eta_0/2) number O(W^2 n^(-eta_0/2)+W);
bound their inner sums trivially. On the other pairs the
amplitude of the dominant term of F(vt)-F(wt) is comparable
to T |v-w|/W>=c n^(eta_0/2). For every fixed inverse power j,

$$
|v^{-j}-w^{-j}|\asymp_j |v-w| W^{-j-1}.
$$

Hence the same dominant term remains separated by a fixed
power from the other terms, even for close pairs retained
in the estimate. It is not necessary that it be the smallest
inverse-power degree. The common allowed inner interval
satisfies the derivative hypotheses; the linear twists
have zero derivative of order k. The resulting Type II
square estimate is bounded by

$$
O\big(P^2(\log n)^5
       (n^{-\eta_0/2}+W^{-1}+n^{-\zeta'})\big).
$$

Taking square roots, summing at most O((log n)^2) dyadic
pieces and removing prime powers of exponent >=2 (cost
O(sqrt(P)(log n)^2)) proves (22.1), after reducing the saving.
All inner scales exceed n^{l/4} eventually. This uses the
same classical Vaughan identity and moment bound proved
in Sections 6.2--6.3, with the altered dominant term
explicitly checked.

Impose the fixed prime progression by the finite additive
Fourier expansion of its indicator. The bound (22.1) holds
for every one of its fixed linear twists. Partial summation
by 1/p and the O(log n) dyadic pieces show that the normalized
weighted Fourier coefficient tends to zero in the oscillatory
case. In the vanishing-phase case, the fixed-progression
PNT gives the Fourier coefficient (u-l)/phi(d).
The zero frequency has that same mass.

For irrational r this is the Fourier characterization of
full Haar measure. For rational r a frequency is in the
annihilator precisely when each active full-torus pair has
zero coefficients, and each rational-line pair satisfies
B alpha_j+A beta_j=0. This is precisely the condition that
all the phase terms tend to zero. Thus the limit is the
product of the asserted Haar laws. The Fourier criterion
follows by trigonometric polynomial approximation to
continuous functions. Each individual coordinate has uniform
marginal under either Haar law because A,B are nonzero
integers. Boundaries of the floor-residue grid have measure
zero. Continuous upper and lower approximations therefore
allow the exact residue events, including boundary points
at finite n. Finally
floor(n/p^j) mod h = floor(h{n/(hp^j)}), and similarly
for m, gives the convolution statement. QED.

### 22.2 Extending across a range of power exponents

On any fixed positive range [a,b'] contained in (0,1),
there are finitely many active digit breakpoints and finitely
many rational resonance and crossover breakpoints. Remove
open neighborhoods of total length at most epsilon, keeping
a finite union of closed subbands. Apply the preceding
limit on each. By fixed-progression PNT and partial summation,
the total normalized weight of the removed intervals is
at most O(epsilon)+o(1), even without a residue restriction.
Let epsilon decrease to zero after the index limit.
In this way the bandwise probability lower bounds can be
integrated on the power coordinate. No quantitative moving
Fourier dimension or prime short-interval estimate is being
claimed. Endpoint exponents 1 and a fixed positive lower
cutoff are approached from the interior in the same way.

## 23. Rational-line residue probabilities

We need lower bounds for the joint event of both valuations
being zero modulo four. Here h may first be arbitrary.

On the rational line with fixed coprime positive A,B, the
single digit-pair law is

$$
\mu_{A,B}=\operatorname{law}
  (\lfloor h B t\rfloor\bmod h,\lfloor h A t\rfloor\bmod h),
  \qquad t\text{ uniform in }[0,1).
$$

### 23.1 A nonnegative one-digit correlation

Write t=(j+u)/(AB), with j uniform on {0,...,AB-1}
and u uniform on [0,1), independent. By coprimality,
j mod A and j mod B are independent. The event of a
zero first digit residue is (j mod A+u)/A<1/h.
The analogous condition uses B for the other digit.
Thus conditional on u the two probabilities are
nonincreasing functions f_A(u), f_B(u), each having
mean 1/h. Their product has mean at least the product
of their means: integrate
(f_A(u)-f_A(v))(f_B(u)-f_B(v))>=0 over the unit square.
Consequently

$$
\mu_{A,B}(0,0)\ge 1/h^2.                                  \tag{23.1}
$$

This uses the common starting endpoint of both digit
intervals. It would not be justified for arbitrary translated
intervals, or for sums of several digits by this argument alone.

### 23.2 The convolution bound for many digits

Define the homomorphism

$$
\phi:(\mathbb Z/h\mathbb Z)^2\longrightarrow\mathbb Z/h\mathbb Z,
      \qquad (r,s)\longmapsto A r-B s.
$$

It is surjective since gcd(A,B)=1; its kernel has size h
and is generated by (B,A). Write instead
t=(j+u)/(hAB), j uniform on {0,...,hAB-1}. The digit pair
is (floor(j/A),floor(j/B)) mod h. Increasing j by AB
adds (B,A), so its law is invariant under this kernel.
Its image under phi equals j mod B minus j mod A.
By CRT these residues are independent uniforms on
{0,...,B-1} and {0,...,A-1}, reduced modulo h.

Let q_A=(A mod h)/A and q_B=(B mod h)/B, with least
nonnegative remainders, and q=q_A q_B. A uniform integer
on {0,...,A-1} reduced modulo h has law
(1-q_A)U_h+q_A nu_A, where U_h is uniform on the residue
group and nu_A is uniform on the initial remainder
interval (omit it if the remainder is zero). The analogous
decomposition holds for B. Taking their difference gives
(1-q)U_h+q nu for some probability law nu. Its J-fold
convolution is (1-q^J)U_h+q^J nu^{*J}. Kernel invariance
is preserved by convolution, so

$$
\boxed{\mu_{A,B}^{\ast J}(0,0)\ge(1-q^J)/h^2.}                 \tag{23.2}
$$

In particular if either A or B is divisible by h the
joint law of the summed residues is exactly uniform.
For A=B=1 the digits on the two sides are equal;
the summed pair is uniform on the diagonal and its
zero-pair probability is 1/h. This separate case is
stronger than the trivial lower bound from (23.2).
These exact probability calculations concern the
torus limit, not a statistical independence hypothesis
for actual prime assignments.

For the boundary ratio A/B=7/5 and h=4, a useful exact
one-digit improvement is

$$
\mu_{7,5}(0,0)=1/16+1/560.                                \tag{23.3}
$$

Indeed in the first representation above,
f_7(u)=(1+1_{u<3/4})/7 and
f_5(u)=(1+1_{u<1/4})/5. Their product has integral
(1+3/4+1/4+1/4)/35=9/140=1/16+1/560.
Here q=(3/7)(1/5)=3/35. All constants are symbolic,
with no numerical experiments.

## 24. A full-valuation divisibility for two exact adjacent splits

Return to two Brown indices n<m, and choose any one of
their normalized neighbors D_n,D_m. A signed integer
x is D_n if this is the smaller neighbor and -D_n if it
is the larger. Thus x(x+1)=N_n and |x|=D_n. Choose y
similarly at m. Let R=N_m/N_n=m!/n!>1.

The known pair identity (C5.40) is

$$
Rx-y=y^2-Rx^2\ne0.
$$

Nonvanishing follows by substituting y=Rx into
y(y+1)=R x(x+1), which would give R(R-1)x^2=0.
If p divides both D_n and D_m, then v_p(x)=e_p(n) and
v_p(y)=e_p(m)=e_p(n)+v_p(R). Both terms on the right
are divisible by p^(e_p(n)+e_p(m)), including when
the valuation increases between indices. Therefore

$$
\boxed{\prod_{p\mid\gcd(D_n,D_m)}p^{e_p(n)+e_p(m)}
               \ \mid\ Rx-y.}                             \tag{24.1}
$$

This is the full-valuation part of the sharper C5.40
divisibility, not merely the square of the earlier gcd.
The direct proof avoids confusion of the two sets of
factorial powers. Also

$$
\log|Rx-y|\le\log R+\tfrac12 L_n+O(1).
$$

When m/n->r<infinity, Stirling gives
log R=(r-1)n log n+o(n log n).
For any prime subset, replacement of e_p(n)log p by
n log p/p costs O(n) in absolute total error; explicitly
sum the bound 1+n/[p(p-1)] for Legendre's error, add
the fixed normalization at 2, and use PNT.
The same holds at m, with O(m). In particular for common
prime support P_{n,m},

$$
\liminf\frac1{\log n}
       \sum_{p\in P_{n,m}}\frac{\log p}{p}\ge c_1
 \quad\Longrightarrow\quad
 \boxed{(1+r)c_1\le r-1/2.}                                \tag{24.2}
$$

The assertion holds with c_1 any valid lower limit;
the normalization on the two indices is kept separately
before applying (24.1). No counting estimate for unrestricted
Brown indices is imported.

## 25. JVR.21--22: multiplicative spacing and a support-gap tradeoff

Use only the concrete selector p congruent to 3,5,7 modulo
8 and e_p not divisible by 4. It has rho=9/16 and b=1/9.
At each qualifying index n choose one neighbor D_n with
the stipulated support bound, with no need to orient it
by parity. Let U_n,V_n be the reference partition at
X_n=C_* n^b.

### 25.1 The common reference mass

For n<m with ratio tending to r<infinity, every prime
below n^(b-epsilon) is in both U_n and U_m eventually.
Every prime congruent to 1 modulo 8 is in both references
as long as p<=n, since it is unselected. By fixed-progression
PNT and partial summation, the union of these two sets
has normalized reciprocal logarithmic weight tending
from below, as epsilon decreases to zero, to

$$
b+(1-b)/4=1/3.
$$

We can add the disjoint set of primes congruent to 3,5,7
modulo 8 above n^(b+epsilon) with both e_p(n) and
e_p(m) zero modulo 4. They are unselected at both indices.
They have, by Section 22, at least the bandwise
probability for the zero-zero event multiplied by
the progression factor 3/4 and integrated over
the power range from b to 1. This is a lower bound:
no independence of the two true neighbor assignments
has been assumed.

If r is irrational, the zero-zero probability is 1/16
everywhere. If r=1, any band has either uniform pair
law or uniform diagonal residue law, giving at least
1/16 as well. If r=A/B>1 is rational, a one-floor
band x>1/2 has probability at least 1/16 by (23.1);
on a multi-floor band with J>=2, (23.2) gives at least
(1-q^2)/16 with q=((A mod 4)/A)((B mod 4)/B).
A full-torus digit pair gives exactly 1/16 and does
not weaken the lower bound. The same statements hold
after passing to a subsequence for chi, and integrating
the fixed-band bounds as in Section 22.2.

Denote a valid lower bound for common reference support
weight, divided by log n, by c_ref. We have proved

$$
\begin{split}
 c_{\rm ref}&\ge 3/8 &&(r\text{ irrational or }r=1),\\
 c_{\rm ref}&\ge 3/8-(7/384)q^2 &&(r=A/B>1).
 \end{split}                                               \tag{25.1}
$$

Indeed the base uniform added mass is
(3/4)(1-b)/16=1/24, and the possible loss is at most
(3/4)(1/2-b)q^2/16=7q^2/384. This proof does not replace
joint valuation residues by their marginal laws.

### 25.2 Transfer to actual neighbors

The primes in U_n but not in D_n are precisely the primes
of the exchanged factor a_n. For a support exponent at
most s_n tending in upper limit to s>=b, (21.1) gives
log a_n/L_n<=rho(s-b)+o(1). Hence these removed primes
have total reciprocal logarithmic weight at most
(rho(s-b)+o(1))log n. This follows by the uniform weight
replacement just before (24.2). For m the same assertion
uses log m/log n->1 at finite ratio. If the corresponding
upper exponent at m is s', a valid lower bound for the
common actual mass in (24.2) is therefore

$$
c_1=c_{\rm ref}-\rho(s+s'-2b).                            \tag{25.2}
$$

Only the moved-out products are subtracted; the moved-in
products do not destroy common reference primes.

In particular when both support exponents are b+o(1),
all reference support lost by either neighbor is o(log n)
in this measure. This is stronger than needed for fixed
multiplicative excess C, and applies even if the excess
over K_n grows subpolynomially.

### 25.3 The 7/5 multiplicative gap theorem

Suppose a sequence of pairs n<m of Brown indices tending
to infinity has both selected support exponents b+o(1).
Then

$$
\boxed{\liminf m/n\ge7/5.}                                \tag{25.3}
$$

Proof: if this fails, take a subsequence with m/n->r
in [1,7/5). The actual common mass satisfies (25.1)
with no loss in (25.2). If r=1 or irrational, (24.2)
requires (1+r)3/8<=r-1/2, hence r>=7/5, contradiction.

Otherwise write r=A/B>1 in lowest terms. B=1 or 2
is impossible for 1<r<7/5. For B=3 necessarily A=4,
so q=0 and again the bound is 3/8. For B>=4 use

$$
q\le9/(AB)\le9/B^2,\qquad
 (7/384)q^2\le189/(128 B^4).
$$

On the other hand the required common mass upper bound
from (24.2) differs from 3/8 by

$$
\frac38-\frac{r-1/2}{1+r}
 =\frac{7B-5A}{8(A+B)}
 \gt\frac5{96B}.
$$

The numerator is a positive integer and A/B<7/5.
For B>=4, B^3>=64>567/20, so
189/(128B^4)<5/(96B). The lower bound in (25.1)
still strictly exceeds the permissible upper bound.
This gives the contradiction in the rational case.
The elementary comparisons include all rational ratios
below 7/5, however large their fixed denominators.
QED.

An immediate corollary is a restricted counting law.
Fix a function xi(n)->0 and count indices for which
some neighbor satisfies k_S(D)<=n^(b+xi(n)).
For every fixed 0<eta<2/5, sufficiently late pairs have
m/n>=7/5-eta by the compactness argument above.
Ordering those indices and multiplying successive ratios
gives

$$
\boxed{\limsup_{Y\to\infty}
       \frac{\operatorname{card}\lbrace\text{qualifying Brown }n\le Y\rbrace}{\log Y}
                       \le\frac1{\log(7/5)}.}               \tag{25.4}
$$

The same bound holds for every fixed multiplicative
excess k_S(D)<=C K_n. To see inclusion, take a fixed
xi tending to zero large enough to absorb the fixed
constant and logarithmic factor. If C<1 there are
eventually no such indices by JVR.7. No uniform onset
in C or xi is asserted. This is a genuine improved
upper order for this specified subclass only, not for
all Brown indices.

### 25.4 The boundary ratio cannot be approached at a power-saving rate

Suppose both exponents are b+o(1) and m/n->7/5.
Then necessarily

$$
\boxed{\frac{\log(1+|5m-7n|)}{\log n}\longrightarrow 1.}   \tag{25.5}
$$

Otherwise pass to a subsequence with the limit chi<1.
On a subband with power x<chi, the first digit pair is
full torus, so the summed residue probability is exactly
1/16. For x>chi all pairs are rational-line pairs.

If chi>1/2, all multi-floor bands are thus uniform and
the one-floor range x>chi has positive length 1-chi,
where (23.3) strictly increases the zero-zero mass above
1/16. This makes c_ref>3/8, contradicting (24.2)
at r=7/5. If chi<=1/2, the whole one-floor range
of length 1/2 gives the gain 1/560 in probability.
The possible multi-floor loss is bounded by
(7/384)(3/35)^2=3/22400 in normalized common mass;
the one-floor gain in common mass is
(3/4)(1/2)(1/560)=3/4480.
Their difference is 3/5600>0. Again c_ref>3/8.
Equality at a breakpoint is immaterial by the omitted
neighborhood argument. This proves (25.5). It does not
rule out convergence to 7/5 at discrepancy n^(1-o(1)),
nor establish a larger fixed gap constant.

### 25.5 Larger polynomial support and the small-gap tradeoff

For n<m with m/n->1, pass to a subsequence on which

$$
\chi=\lim\frac{\log(1+m-n)}{\log n}\in[0,1]
$$

exists. Now A=B=1. For x<chi the first digit pair
is full torus and the summed residue pair is uniform;
for x>chi all digit pairs are diagonal and the summed
residues coincide uniformly. The integrated common
reference mass is at least

$$
c_{\rm ref}=\frac38+\frac9{64}
                  (1-\max(\chi,1/9)).                     \tag{25.6}
$$

This follows from the base 1/3, plus the class factor
3/4 times probability 1/16 on the part of (b,1)
below chi and probability 1/4 above chi. The term
b=1/9 accounts for the prefix already counted.

Let the two upper support exponents be s,s' in [b,1].
Inserting (25.6) and (25.2) in (24.2), with r=1,
proves the tradeoff

$$
\boxed{\frac{s+s'}2\ge
   \frac29+\frac{1-\max(\chi,1/9)}8.}                       \tag{25.7}
$$

For example if both neighbors have support at most
n^(s+o(1)) at their respective indices, with s<2/9,
there cannot be pairs with m/n->1. Thus for each
fixed s<2/9 and each prescribed vanishing exponent
error, the restricted count is O(log Y), by the same
compactness and multiplicative packing argument.
For 2/9<=s<1/3, (25.7) excludes chi<=1/9 and
requires chi>=25/9-8s. Equivalently, for any fixed
epsilon>0, sufficiently late pairs in this specified
class satisfy

$$
m-n\ge n^{25/9-8s-\epsilon}.
$$

If this failed, select a sequence violating it.
The exponent on the right is at most one and below
one after subtracting epsilon; hence m/n->1 and
a subsequence for chi contradicts (25.7).
For epsilon large enough that the exponent is nonpositive,
the inequality is automatic. At s=1/3 the argument
does not give a positive polynomial gap restriction
because the plateau max(chi,1/9) permits small chi.
These are exact implications about the joint low-support
class, not improvements to the best general Brown
count for unrestricted indices.

## 26. Final self-audit, dependencies and handoff

The final mathematical direction can be summarized by the
following three successive levels of information:

1. **Capacity and sharpness.** JVR.1--9 characterize which
   simultaneous support exponents are possible under
   logarithmic balance and give the exact selector-dependent
   leading constant. JVR.10--11 quantify how close a
   near-minimal allocation is to the reference partition.
   JVR.15--16 show that a substantial growing family of
   low-precision congruences cannot improve that relaxation.
2. **Single-index exact gates.** JVR.12, JVR.17 and JVR.19
   use exact adjacency to reconstruct at most one correction.
   In the fixed-excess regime a fixed prime prefix suffices
   even with erasures of entire blocks. At polynomial support
   exponents the full reference modulus and real ratio
   extend the scope to s<1/3 and s<5/9 for the concrete
   selector. The uniquely possible correction must satisfy
   the full unitary conditions and the exact equation.
3. **Recurrence restriction.** JVR.20 proves the moving
   joint residue input; JVR.21--22 combine it with the
   complete two-index valuation divisibility to show a
   7/5 multiplicative gap for asymptotically minimum
   support exponents and stronger sparse-support counting
   and gap constraints than balance alone can establish.

### 26.1 Challenges checked

- The rational reconstruction in Section 20 does not assume
  invertibility of a modulo the prefix. A prime block moved
  out of U is charged to g=gcd(M,a); the remaining congruence
  is exact. The finite determinant bound counts both signs.
  The final equation cannot be replaced by the erased
  prefix congruence. Continued fractions serve to identify
  the one possible direction; they do not prove it absent.
- For the exponent envelope in (21.1), the tail cutoff is
  chosen at s+delta with delta fixed before n increases.
  The endpoint s=1 uses the full reference tail, so the
  proof does not apply a sublinear estimate beyond its
  range. All gates have strict height inequalities.
- The real target is sqrt(N)/U. It therefore does not
  constitute a numerically independent square test or
  prove any complexity improvement. No search was run.
- The two-index analytic proof never treats a nearly
  resonant Fourier coefficient as comparable to n.
  Its actual power exponent chi is retained. A dominant
  reciprocal power may have a higher degree than a
  nonleading term; the Type II difference bound shows
  why this dominance survives. Small, vanishing amplitudes
  contribute character value one rather than cancellation.
- The law on a rational line has uniform coordinate
  marginals, so floor-grid boundaries have Haar measure
  zero. The number of floors is fixed on each retained
  closed band. Removed bands are paid for before letting
  their total length go to zero. No approximation of
  valuations inside their residue classes was used.
- A one-digit correlation lower bound does not automatically
  extend to multiple digits. Section 23.2 uses the quotient
  by the cyclic kernel and its convolution mixture to
  bound all J. The special r=1 diagonal case is explicit.
- The spacing theorem keeps the later valuation at the
  later index. Replacing (24.1) by just a gcd square would
  lose the factor 1+r in (24.2). Reference disagreement
  losses are charged on both indices with their respective
  weights; no near-equality of the two actual neighbors
  across different indices is assumed.
- Irrational and rational limit ratios are both considered;
  the rational denominators in (25.3) need not be bounded
  in advance. A convergent subsequence has a fixed ratio,
  and the proof treats that ratio. The compactness argument
  gives eventual multiplicative separation without claiming
  any explicit numerical onset. At the equality ratio 7/5,
  the distinct case chi=1 is not rejected.
- The new counting laws concern only explicitly specified
  support envelopes, not all Brown indices. They are
  compatible with infinitely many qualifying indices at
  exponential spacing, and with an isolated fourth index.
  No independent new reviewer or formal checker has been
  used. A careful human or separate-model referee should
  first audit the moving-phase estimates of Section 22
  and the earlier secondary-tail theorem JVR.6.

### 26.2 First remaining pointwise gap

For the concrete selector, let U,V be the actual reference
products and let M be a fixed prime prefix with W(P)
sufficiently large relative to the prescribed support
excess. We still have no uniform lower bound for the
height of the actual small lattice direction
t congruent to (V mod M) q modulo M, or proof that its
reconstructed unitary correction fails (20.1).
In particular, a very large continued-fraction partial
quotient of (V mod M)/M has not been excluded by
any of the proven distribution results. They govern
prime counts and logarithmic weights, not the residue
of the multiplicative prime product at the full prefix
precision. Neither uniqueness nor the new pair separation
implies absence.

A concrete remaining lemma, sufficient for a strict
improvement over the minimum-support constant but not
the full classification, is:

> Fix the concrete selector (9.1). Prove that there are
> a fixed prefix P and h_0>0 such that, for every sufficiently
> large n, no positive coprime unitary divisors a|U, z|V
> with max(log a,log z)<h_0 n satisfy
> (M/g)|(Va +/- z) for g=gcd(M,a).

One can instead try to prove a suitable bound on the
maximum partial quotient of (V mod M)/M using (20.4),
or use the final exact equation for the unique possible
small ratio. These targets are open, not deductions.
The first target would force positive exchange height
and then, by JVR.10, a positive support excess; the
already larger odd-side lower bound in JVR.7 covers
the opposite allocation if applicable. A solution with
much more diffuse support can escape all these gates.
The general problem therefore still requires a new
pointwise argument that covers such allocations as well.

### 26.3 Evidence and sources for the final continuation

Earlier source roles and hypotheses in Section 12 and
Section 18 are unchanged. The only additional named
external input is the classical continued-fraction
criterion below. Heath-Brown's Theorem 1 was reopened
and the rendered statement on printed page 3 inspected
during this continuation. Its proof is not reproduced.
The fixed-progression PNT is the same R3 input already
stated in (6.5); only fixed moduli are used in all new
analytic applications. The finite group, residue
probability, lattice determinant and exact pair
divisibility arguments are proved here directly.

**R9.** Frits Beukers, *Elementary Number Theory*,
Utrecht University, fall semester 2013 course notes,
Theorem 8.1.5 (Legendre), printed p.84, chapter 8.
[Author-hosted PDF](https://webspace.science.uu.nl/~beuke106/getaltheorie/getalscript.pdf#page=88).
The rendered page was inspected. The theorem identifies
a reduced fraction as a convergent under the strict
error bound 1/(2q^2); no stronger approximation result
is imported. The next-partial-quotient bound in (20.3)
uses the elementary continued-fraction determinant identity.

**R10.** Prior project pair and analytic comparisons:
[C5.40 at the current main snapshot](https://github.com/glorpware/brocard-problem/blob/b8e880e8832e69f9c555d469284b6b92043a58f6/branches/C-brown-index-count-r3.md)
includes the full valuation increase refinements; the
present application rederives (24.1) from the exact
quadratic identity.
[C10.19--20](https://github.com/glorpware/brocard-problem/blob/9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333/branches/C-moving-valuation-signs.md)
uses competing reciprocal-power phases for moving parity
correlations and is related analytic background. The
mod-four rational-line limit and its use with the
near-minimal selector reference are the present direction.
No mathematical priority over the literature is asserted.

**Handoff:** JVR.1--22 are internal labels, with the new
deductions remaining pending independent review. All
proofs, hypotheses, limitations, and the first missing
pointwise lemma are in this one manuscript. No shared
claim status, index or other file has been changed.
The reserved branch's mathematical exploration is
finalized, without a proof of the classification.
The remote tip and exact one-file change are verified
after the final commit. Main is not merged, rebased or
modified by this conversation.
