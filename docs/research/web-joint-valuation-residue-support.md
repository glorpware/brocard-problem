# Joint prime residues and factorial valuations in consecutive factors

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
\[
 N=N_n=n!/4,\quad L=\log N,\quad e_p=v_p(N),\quad w_p=e_p\log p.
 \tag{1.1}
\]
All logarithms are natural. A **unitary split** means
\[
 AB=N,\qquad A,B\in\mathbb Z_{>0},\qquad \gcd(A,B)=1.
 \tag{1.2}
\]
Every complete prime-power block p^{e_p} belongs wholly to one factor.

At a Brown index n!+1=m^2, put
\[
 A=(m-1)/2,\qquad B=(m+1)/2.
\]
Then m is odd and
\[
 AB=N,\quad \gcd(A,B)=1,\quad B-A=1,\qquad
 \log A=\tfrac12L+o(1),\quad \log B=\tfrac12L+o(1).
 \tag{1.3}
\]
Stirling therefore gives
\[
 \frac{\log A}{n}=\frac{\log B}{n}
 =\tfrac12(\log n-1)+o(1).
 \tag{1.4}
\]
These implications quantify over any hypothetical unbounded sequence
of Brown indices; their existence is not asserted.

Fix positive integers h,d and put K=h phi(d). The K joint cells are
\[
 {\cal C}_{s,r}(n)=
 \{p\le n:p\nmid d,\ p\equiv s\pmod d,\ e_p\equiv r\pmod h\},
 \tag{1.5}
\]
where s is a reduced residue modulo d and r is any residue modulo h.
For d=1 use its single residue class. Index the cells by j and write
\[
 k_j(D)=\#\{p\in{\cal C}_j(n):p\mid D\}.
\]
The finitely many primes dividing d have total weight O_d(n)=o(L).
The exact valuation is always used inside the congruence.

A selector S is any fixed subset of these cells. It need not be a
Cartesian product. Write
\[
 \rho=|S|/K,\qquad k_S(D)=\sum_{j\in S}k_j(D).
 \tag{1.6}
\]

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
\[
 \sum_{\substack{p\in{\cal C}_j(n)\\n^a<p\le n^b}}w_p
 =\left(\frac{b-a}{K}+o(1)\right)L.
 \tag{2.1}
\]
This is the repository's B8.23 [R1], not a newly claimed result.
An independent AI audit in this conversation found no substantive
gap in its fixed-parameter proof. It checked the derivative estimate,
Vaughan identity, Type I/II ranges, close-pair deletion, progression
twists, torus boundaries, and endpoint limits. Section 6 supplies a
stronger quantitative argument and also recovers (2.1). Neither
argument requires the September 2026 preprint mentioned in R1.

### JVR.1: capacity from the number of blocks

Uniformly over all unitary divisors D of N,
\[
 \boxed{\frac{\log D}{L}
 \le\frac1K\sum_j
     \frac{\log(1+k_j(D))}{\log n}+o(1).}
 \tag{2.2}
\]
The error tends to zero independently of D. No rate is asserted.

**Proof.** Legendre's formula gives
\[
 w_p\le n\frac{\log p}{p-1}\le\frac{2n\log n}{p}.
 \tag{2.3}
\]
Let a_j=log(1+k_j(D))/log n. For large n, a_j lies in [0,1].
Fix a mesh eta=1/q and set
\[
 t_j=\min(1,\eta\lceil a_j/\eta\rceil+\eta).
\]
Then t_j<=a_j+2eta, and if t_j<1 then t_j>=a_j+eta.
Selected blocks below n^{t_j} have weight at most
(t_j/K+o(1))L by (2.1). The error is uniform over the finite
list of cells and mesh points. Those above n^{t_j} have weight at most
\[
 2k_j(D)n^{1-t_j}\log n\le2n^{1-\eta}\log n=o(L).
\]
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
\[
 \boxed{\prod_{j\in S}(1+k_j(D))
       \ge n^{\,|S|-K/2-o(1)}.}
 \tag{2.4}
\]
The quantified meaning is that for each epsilon>0 the exponent may
be replaced by |S|-K/2-epsilon at every sufficiently large Brown
index. All the finitely many subsets can be treated simultaneously.

Indeed (1.3) and (2.2) give sum_j a_j>=K/2-o(1).
The cells outside S contribute at most K-|S|; exponentiate.

If rho>1/2, then for every epsilon>0,
\[
 \boxed{k_S(D)\ge n^{\beta-\epsilon},\qquad
        \beta=1-\frac1{2\rho}>0}
 \tag{2.5}
\]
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
\[
 b_{h,r}=\sum_{\substack{k\ge1\\k\equiv r\pmod h}}
                 \frac1{k(k+1)}.
 \tag{3.1}
\]
These constants are positive and sum to one over r. Then
\[
 \boxed{\#{\cal C}_{s,r}(n)
       \sim\frac{b_{h,r}}{\varphi(d)}\frac n{\log n}.}
 \tag{3.2}
\]

**Proof.** Fix T. For n>(T+1)^2, each interval
(n/(k+1),n/k], k<=T, lies above sqrt n. There e_p=floor(n/p),
apart from the irrelevant fixed-prime normalization. The prime number
theorem in a fixed progression [R3] gives its count as
\[
 \left(\frac1{\varphi(d)k(k+1)}+o(1)\right)\frac n{\log n}.
\]
All omitted primes lie below n/(T+1); their normalized total
count has upper limit at most 1/(T+1). Take n to infinity first,
then T to infinity. Changing the valuation at 2 changes at most
one counted prime. QED.

For h=2,
\[
 b_{2,1}=\sum_{\ell\ge0}
 \left(\frac1{2\ell+1}-\frac1{2\ell+2}\right)=\log2,\qquad
 b_{2,0}=1-\log2.
 \tag{3.3}
\]
Odd valuations thus contain a proportion log 2 of the primes but
only one half of the factorial logarithmic mass. The two notions
of density cannot be interchanged.

Put mu_S=phi(d)^{-1} sum_{(s,r) in S} b_{h,r}. Every unitary split has
\[
 k_S(A)+k_S(B)\sim\mu_S n/\log n.                            \tag{3.4}
\]
For Brown indices with rho>1/2, one factor contains at least half
this count and the other obeys (2.5), giving
\[
 k_S(A)k_S(B)\ge n^{1+\beta-o(1)}.                          \tag{3.5}
\]

## 4. The complete exponent region for logarithmic balance

### JVR.4: necessary and sufficient conditions

Fix theta in (0,1). Vectors alpha,beta in [0,1]^K occur as limits
\[
 \frac{\log A_n}{L}\to\theta,\qquad
 \frac{\log(1+k_j(A_n))}{\log n}\to\alpha_j,\qquad
 \frac{\log(1+k_j(B_n))}{\log n}\to\beta_j                    \tag{4.1}
\]
for exact unitary splits A_n B_n=N_n, defined for all sufficiently
large n, if and only if
\[
 \boxed{\max(\alpha_j,\beta_j)=1\ \ (\text{every }j),\qquad
        \frac1K\sum_j\alpha_j\ge\theta,\qquad
        \frac1K\sum_j\beta_j\ge1-\theta.}                   \tag{4.2}
\]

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
\[
 \log M_n=o(\log n).
 \tag{5.1}
\]
Every feasible profile in JVR.4 can be realized with
\[
 \boxed{M_n\mid A_n,\qquad B_n\equiv1\pmod{M_n},
        \qquad B_n-A_n\equiv1\pmod{M_n}.}                   \tag{5.2}
\]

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
\[
 M_n=\operatorname{lcm}(1,\ldots,\lfloor y_n\rfloor).
 \tag{5.3}
\]
The empty lcm is one. The prime number theorem gives
log M_n=O(y_n)=o(log n): the logarithm of this lcm is
sum_{p^a<=y_n} log p, with prime term asymptotic to y_n and
higher powers O(sqrt(y_n)(log y_n)^2).
One split can therefore satisfy every gap congruence with modulus
at most y_n, for example y_n=log n/log log n.

This does not use a growing analytic modulus. The cell parameters
h,d remain fixed; M_n is treated by altering a small number of blocks.

**Positive order and nonadjacency.** For theta=1/2 the same
limiting profiles can be required to satisfy
\[
 A_n<B_n,\qquad B_n/A_n\to\infty,\qquad B_n-A_n>1.            \tag{5.4}
\]
To prove this even for boundary profiles, fix 0<epsilon<1.
Keep alpha, replace beta_j by beta_j+epsilon(1-beta_j),
and target theta_epsilon=1/2-epsilon/4.
The A capacity remains at least one half, the B capacity is at
least 1/2+epsilon/2, and the maximum conditions persist.
Apply JVR.4 and (5.2). Beyond a sufficiently large threshold,
make each exponent error at most epsilon and each of the
construction and congruence mass errors at most epsilon L/16.
Then log A/L<=1/2-epsilon/8.

Now take epsilon=1/j and successive increasing thresholds,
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
\[
 c_E=\lim_{J\to\infty}
 \left(\sum_{\substack{1\le k\le J\\k\bmod h\in E}}\frac1{k+1}
       -\frac{|E|}{h}\log J\right),
 \qquad \kappa=\frac1{\varphi(d)}\sum_s c_{E_s}.
 \tag{6.1}
\]
The limit exists because the partial sums of the centered periodic
indicator are bounded. More explicitly, with delta=|E|/h,
\[
 c_E=\delta(\gamma-1)
       +\sum_{k\ge1}\frac{\mathbf1_E(k)-\delta}{k+1}.
 \tag{6.2}
\]
The series converges by summation by parts. An empty E gives zero.

### JVR.6: the joint tail theorem

For every fixed 0<eta<1 there is a fixed D>0 such that, uniformly for
\[
 n^\eta\le y\le x_n=\frac{n}{\lfloor(\log n)^D\rfloor+1},
\]
\[
 \boxed{\frac1n
 \sum_{\substack{y<p\le n\\p\text{ selected at }n}}e_p\log p
       =\rho\log(n/y)+\kappa+o(1).}
 \tag{6.3}
\]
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
\[
 \sum e(f(m))\ll_{C,k,\epsilon}
 H^{1+\epsilon}
 \left(\lambda^{1/(k(k-1))}
 +H^{-1/(k(k-1))}
 +H^{-2/(k(k-1))}\lambda^{-2/(k^2(k-1))}\right).
 \tag{6.4}
\]
A negative derivative is handled by conjugation. The same paper's
equation (1), at k=2, gives the ordinary second-derivative estimate.

The fixed-modulus prime number theorem [R3, Section 2] gives
\[
 \vartheta(t;d,s)=\frac{t}{\varphi(d)}
                +O_{d,B}(t/(\log t)^B)
 \tag{6.5}
\]
for every fixed B>0. The source states the stronger exponential
error for psi; removing higher prime powers gives (6.5).
Only fixed d is used.

### 6.2 A mixed derivative lemma

Suppose M>=n^{eta/4}, a phase has derivatives of the orders being
used comparable in absolute value to R M^{-j}, with fixed
comparison constants, and
\[
 \ell^Q\le R\le n\ell^{K_0}.
\]
Each derivative is nonzero and has constant sign.

If R<=M, the second-derivative estimate bounds a sum on any
subinterval of length at most M by
\[
 O(\sqrt R+M/\sqrt R).
 \tag{6.6}
\]
This is O(M ell^{-C}) for any prescribed fixed C if Q is
sufficiently large. The term sqrt R is at most sqrt M.

If R>M, take one fixed integer k>8/eta. Eventually
R<=M^{5/eta}. Applying (6.4), and replacing the shorter interval
length by O(M), gives
\[
 O\left(M^{1+\epsilon}
 \left((RM^{-k})^{1/(k(k-1))}
       +M^{-1/(k(k-1))}
       +R^{-2/(k^2(k-1))}\right)\right).
 \tag{6.7}
\]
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
\[
 F(t)=n\sum_{j=1}^{J}a_j t^{-j}+\theta t,\qquad
 J\le2/\eta,\quad |a_1|\ge c>0,\quad |a_j|\le2\ell^{K_0},
 \tag{6.8}
\]
where J,c,K_0,theta are fixed except for the allowed coefficient
sizes. On the dyadic range t comparable to P, the first reciprocal
term dominates each derivative of fixed order at least two.
The ratio of the sum of later terms to it is O(ell^{K_0}/P)=o(1).
The linear twist disappears after two derivatives.

We claim that, for every fixed C>0, a sufficiently large fixed D
gives
\[
 \sum_{p\in I}(\log p)e(F(p))\ll P\ell^{-C}                  \tag{6.9}
\]
for every subinterval I of (P,2P] in [n^eta,n/ell^D].
The constants are uniform over the indicated coefficients.

Here are the convolution and size details. Let u=v=floor(P^{1/3});
subscripts 1 truncate mu and Lambda at u and v, respectively,
and subscripts 2 denote the complementary functions.
Dirichlet convolution gives the exact Vaughan identity
\[
 \Lambda=\mu_1*\log+\Lambda_1-\mu_1*1*\Lambda_1
                       +\mu_2*1*\Lambda_2.
 \tag{6.10}
\]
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
\[
 \sum_{m\asymp M}|A_m|^2\ll M\ell^3,
\]
because |A_m|<=tau(m) and
sum_{m<=2M}tau(m)^2
<=2M sum_{b,c<=2M}gcd(b,c)/(bc)=O(M ell^3).
After Cauchy--Schwarz, separate the pairs of the other variable
with |v-w|<W ell^{-A_0}. There are
O(W^2 ell^{-A_0}+W) such pairs.
For all remaining pairs F(vt)-F(wt) has amplitude
\[
 R\asymp T|v-w|/W\gg\ell^{D-A_0}.
\]
Later reciprocal terms remain smaller by O(ell^{K_0}/P),
including for close pairs: the common factor |v-w| cancels in
the comparison. Their common allowed inner range is an interval.

The derivative lemma gives an inner bound M ell^{-U}
with U as large as needed. Before summing dyadic rectangles,
Cauchy--Schwarz bounds the square of the Type II sum by
\[
 O\left(P^2\ell^5
       (\ell^{-A_0}+W^{-1}+\ell^{-U})\right).
\]
Choose A_0,U large relative to C, and then D large enough.
There are at most O(ell^2) rectangles. Higher prime powers cost
O(sqrt P ell^2). All these losses are absorbed, proving (6.9).

### 6.4 Smoothing the exact Legendre floors

Fix a nonintegral rational alpha and replace it by a representative
with 0<|alpha|<=1/2. We prove, for every B>0 and a suitable D,
\[
 \sum_{p\in I}\frac{v_p(n!)\log p}{n}
       e(\alpha v_p(n!)+\theta p)=O(\ell^{-B})              \tag{6.11}
\]
uniformly on intervals I in [n^eta,n/ell^D].
Only finitely many alpha and theta will be used.

Cut dyadic intervals at the finitely many points n^{1/j}.
On each piece retain exactly the active Legendre floors
n/p^j>=1. Their number is bounded in terms of eta.
This truncation matters: retaining an inactive digit close to zero
would invalidate the discontinuity estimate below.

Write
\[
 e(\alpha\lfloor t\rfloor)=e(\alpha t)g(t),
 \qquad g(t)=e(-\alpha\{t\}).
\]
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
\[
 O(\delta P\log n+P^{9/10}).                               \tag{6.12}
\]
Only centers at positive integers occur, since the retained digit
is at least one.

If T_j>=P^{9/10}, use the widened majorant
\[
 J_\delta(x)=\frac1{2\delta}\int_{-\delta}^{\delta}
           \mathbf1_{\{\|x-t\|\le2\delta\}}\,dt
       \ge\mathbf1_{\{\|x\|\le\delta\}}.
\]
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
\[
 \sum_{n^\eta<p\le n/\ell^D}
 \left|\frac{v_p(n!)\log p}{n}-\frac{\log p}{p}\right|
 \ll \ell^{-D}+\ell n^{-\eta}.                             \tag{6.13}
\]
Indeed |v_p(n!)-n/p|<=1+n/(p(p-1)); use
vartheta(x)=O(x) and a convergent reciprocal-square tail.
Taking D>B gives the claimed (6.11), and also its version with
weight (log p)/p.

### 6.5 Completion of the tail proof

Expand the valuation-residue indicator by the h characters and
the prime progression by the exact finite identity
\[
 \mathbf1_{p\equiv s\bmod d}
   =d^{-1}\sum_{\ell'=0}^{d-1}e(\ell'(p-s)/d).
\]
All nonzero valuation frequencies are covered by (6.11).
For the zero valuation frequency use (6.5) and partial summation.
Thus in any middle interval (y,x_n], the selected normalized
weight is
\[
 \rho\log(x_n/y)+o(1),                                    \tag{6.14}
\]
uniformly for the stated lower endpoints.

Put J=floor((log n)^D). Above x_n=n/(J+1) all primes exceed
sqrt n eventually, and v_p(n!)=floor(n/p).
For 1<=k<=J the kth band has normalized weight in progression s
\[
 \frac{k}{n}
 \left(\vartheta(n/k;d,s)-\vartheta(n/(k+1);d,s)\right)
 =\frac1{\varphi(d)(k+1)}+O(\ell^{-B_1}).                  \tag{6.15}
\]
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
\[
 c_E=-\frac{|E|}{h}\log h
       -\frac1h\sum_{\substack{1\le a\le h\\a\bmod h\in E}}
                         \psi((a+1)/h).
 \tag{6.16}
\]
This is optional closed notation for the convergent expression (6.1).
For all residues c_E=gamma-1; for the odd residue modulo two,
c_E=(gamma-log 2)/2. The latter agrees with B8.58 [R6].
Different valuation residue sets of the same cardinality can have
different secondary constants.

## 7. A sharp support constant for either neighbor

### JVR.7: support above a specified prime scale

Assume rho>1/2 and put
\[
 \beta=1-\frac1{2\rho},\qquad
 c=\exp((\kappa+1/2)/\rho).
 \tag{7.1}
\]
For either Brown neighbor D and every fixed 0<=lambda<c,
\[
 \boxed{\#\{p\mid D:p\text{ selected},\ p>\lambda n^\beta\}
 \ge\left(\frac{\rho(c-\lambda)}{\beta}-o(1)\right)
             \frac{n^\beta}{\log n}.}                     \tag{7.2}
\]

More generally, suppose a fixed finite set T of primes is known
to divide the opposite neighbor. Set
\[
 W(T)=\sum_{p\in T}\frac{\log p}{p-1},\qquad
 c_T=c\exp(W(T)/\rho).
 \tag{7.3}
\]
Then replace c by c_T in (7.2), for 0<=lambda<c_T.
No selection condition on the fixed primes in T is required.

**Proof.** Let Z_D(y) be the selected normalized weight above y
assigned to D. The opposite factor has normalized logarithm
(1/2)(log n-1)+o(1) by (1.4). Its fixed T blocks, all below y
eventually, consume W(T)+o(1) of this budget. Hence (6.3) gives
\[
 Z_D(y)\ge
 \rho\log(n/y)+\kappa-\tfrac12(\log n-1)+W(T)+o(1)
 =\rho\log(c_T n^\beta/y)+o(1),                            \tag{7.4}
\]
uniformly on a fixed power range containing the relevant y.

Take 0<eta<beta, z=max(n^eta,lambda n^beta), X=c_T n^beta.
Uniform integration gives
\[
 (z-1)Z_D(z)+\int_z^X Z_D(y)\,dy
 \ge\rho\bigl(X-z-\log(X/z)\bigr)+o(X).
 \tag{7.5}
\]
A selected prime p>z contributes exactly
\[
 (\min(p,X)-1)e_p\log p/n
\]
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
\[
 \#\{p\le x:p\text{ selected at }n\}
      =(\rho+o(1))\frac{x}{\log x},                        \tag{8.1}
\]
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
\[
 X_n=c(1+\epsilon_n)n^\beta,\quad
 V_n=\prod_{\substack{p>X_n\\p\text{ selected}}}p^{e_p},
 \quad U_n=N/V_n.
 \tag{8.2}
\]
These are exact coprime factors. By (6.3), (7.1), and Stirling,
\[
 \log U_n=L/2+o(n),\quad \log V_n=L/2+o(n),\quad
 \log(U_n/V_n)\sim2\rho\epsilon_n n\longrightarrow\infty.
 \tag{8.3}
\]
The errors are dominated by the choice of epsilon_n; the
O(log n)/n Stirling remainder is dominated as well.
Thus U_n-V_n>1 eventually.

The selected primes in U_n are precisely those at most X_n, so
(8.1) gives
\[
 \boxed{k_S(U_n)=
 \left(\frac{\rho c}{\beta}+o(1)\right)
                   \frac{n^\beta}{\log n}.}               \tag{8.4}
\]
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
\[
 p\equiv3,5,7\pmod8,\qquad 4\nmid e_p.
 \tag{9.1}
\]
There are nine selected cells out of sixteen:
\[
 \rho=9/16,\qquad \beta=1/9.
\]
JVR.2--3 already give, for either Brown neighbor D,
\[
 k_S(D)\ge n^{1/9-\epsilon}\quad(\epsilon>0),\qquad
 \prod_{j\in S}(1+k_j(D))\ge n^{1-o(1)},\qquad
 k_S(A)k_S(B)\ge n^{10/9-o(1)}.                            \tag{9.2}
\]

For E={1,2,3} modulo four, (6.16) gives
\[
 c_E=\frac34\gamma-\frac{\pi}{8}-\frac14\log2,\quad
 \kappa=\frac9{16}\gamma-\frac{3\pi}{32}-\frac3{16}\log2.
\]
For completeness, the complementary residue zero has
c_{ {0} }=-(log4+psi(5/4))/4.
Using psi(5/4)=psi(1/4)+4 and
psi(1/4)=-gamma-pi/2-3log2 [R5] proves the displayed values.

Set
\[
 C_*=\exp\left(\gamma-\frac\pi6-\frac{\log2}{3}+\frac89\right).
 \tag{9.3}
\]
For either normalized neighbor and every fixed 0<=lambda<C_*,
\[
 \boxed{\#\{p\mid D:p\equiv3,5,7\pmod8,\ 4\nmid e_p,\
                    p>\lambda n^{1/9}\}
 \ge\left(\frac{81}{16}(C_*-\lambda)-o(1)\right)
                  \frac{n^{1/9}}{\log n}.}                \tag{9.4}
\]
In particular the leading coefficient at lambda=0 is
(81/16) C_*. This is an exact symbolic constant, not a
numerically fitted value. There is no numerical onset.

The combined raw count on the two factors has a different constant:
\[
 k_S(A)+k_S(B)\sim
 \left(\frac{3\pi}{32}+\frac{9\log2}{16}\right)\frac n{\log n}.
 \tag{9.5}
\]
Indeed
\[
 b_{4,0}=\int_0^1\frac{x^3}{(1+x)(1+x^2)}\,dx
        =1-\frac\pi8-\frac34\log2.
\]
This follows by summing the geometric series in (3.1) under
the integral and taking partial fractions. Multiply its
complement by 3/4 to obtain (9.5).

Replacing 4 not dividing e_p by 3 not dividing e_p in (9.1)
gives rho=1/2 exactly. The positive support-exponent conclusion
then disappears in the logarithmic-balance relaxation, even
with the growing gap congruences of Section 5.

## 10. The first gap and the next lemma

At a genuine consecutive split,
\[
 \log(B/A)=2\operatorname{arsinh}(1/(2\sqrt N))
         =N^{-1/2}+O(N^{-3/2}).                            \tag{10.1}
\]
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
> \[
> k_S(D)\ge
> \left(\frac{81}{16}C_*+\delta\right)
>                    \frac{n^{1/9}}{\log n}.
> \]
> The positive excess must use B-A=1 or an exact consequence of it.

JVR.8 proves that this target cannot follow from only the exact
factorial product, coprimality, and o(n) balance. If proved, it
would exclude the near-minimal-support subclass, not classify
all Brown indices by itself. The ultimate pointwise task is
still to exclude the exact unitary divisor pair with gap one.

One possible route to JVR-NL is to retain the actual congruences
\[
 B\equiv1\pmod{p^{e_p}}\ (p\mid A),\qquad
 A\equiv-1\pmod{p^{e_p}}\ (p\mid B)
\]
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
