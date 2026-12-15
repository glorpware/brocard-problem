# E6 round four — Dyadic power exclusion and torsion-resolved primitive mass

Base commit: 1c92167d024aa056102c273b49db5451121cb450.
Continuation of [E6](../../branches/E-factorial-elliptic-denominators.md),
[E6.7–E6.11](../../branches/E-factorial-elliptic-refinements.md), and
[round three](E6-depth-profile-draft.md).

**Status:** research draft, awaiting independent mathematical referee and
full project validation. The earlier E6.1–E6.11 results are used within
their recorded evidence scope. New claims are not registered or promoted
in claims.sql; generated indexes are unchanged. No claim of mathematical
novelty is made. The current runtime has the prior round's standalone
scan, Python 3.13 and the authorized GitHub connector, but not the full
clone, external workspace rules, pinned Lean installation, or subagent
facility. No independent reviewer was available. The auxiliary Lean
file is unbuilt. No Brocard index is excluded. No new premise from the
announced Alpöge statements is needed in this round.

## Summary of proposed results

* Unconditional complete exclusion of perfect powers in the fixed
  denominator sequence, improving E6.6; for every n >= 4, every
  factorial quotient is also not a perfect power, for all exponents.
* An explicit lower bound for its k-th-power-free part, of size
  2^(n^2/2-O(n log n)), uniformly over exponents and admissible indices.
* Exact torsion-resolved local valuation laws, and unconditional
  primitive prime-power mass asymptotics for all four components.
* Collective CM height bound at fixed rank: small Gaussian annihilator
  norms cannot carry the primitive mass of the numerator. In particular
  a primitive numerator prime is at least r^(2-o(1)), without abc.
* Ordinary abc implies simple primitive mass separately for every
  component. CM point-order counting then forces primes of valuation
  one exceeding r^(3-epsilon) in each component, for every epsilon > 0
  and all sufficiently large r.
* Consequently the factorial quotient contains a split primitive prime
  exceeding (n!)^(5/6-epsilon) unconditionally, and under abc a simple
  primitive prime exceeding (n!)^(5/4-epsilon), for large n.
* Unconditional lower bounds on the number of distinct primes above n
  in every factorial quotient and numerator component, exponential in
  a positive constant times sqrt(n/log n); under abc such bounds also
  hold for valuation-one primes.
* Finite arithmetic verification: 1,227 good-prime rank comparisons,
  609 split CM orbit norms, 43,008 exact component valuation comparisons,
  192 torsion translations, 32 doubling identities, and dyadic layer
  bounds checked through n=100,000.

The optimal leading coefficient of log R_n/log(n!) is **not** resolved.
The strongest unconditional coefficient remains 5/12. The results here
instead exploit additional consequences of that index growth.

## Notation and previous inputs

Let E: y^2 = x^3 - 36x, P=(12,36), Q=2P=(25/4,-35/8).
For r>=1 write x(rQ)=a_r^2/b_r^2 in lowest terms, and take positive c_r,d_r
with a_r^2-6b_r^2=c_r^2 and a_r^2+6b_r^2=d_r^2.
E6.1 identifies all positive primitive tuples with this orbit; its full
Mordell–Weil input from LMFDB 576.c3 is retained and not recomputed.
The pair (a_r,b_r) is coprime, b_r even, and a_r coprime to 6.

Use E6.2's exact rank rho_p and initial valuation lambda_p:
v_p(b_r) is zero if rho_p does not divide r, and otherwise
lambda_p + v_p(r/rho_p). At p=2,3 the special formulas are
v_2(b_r)=1+v_2(r), v_3(b_r)=v_3(r). For good p>=5,
rho_p divides #E(F_p)/4, rho_p <= p/2 and rho_p<p.
Write R_n for the least index with n! | b_r, so R_n | r is equivalent.
E6.7 gives h(x(rQ))=log(a_r^2)=kappa*r^2+O(1) with 3<kappa<4.
E6.11 gives lambda_p log p=O(p) at split primes, O(p^2) at inert primes,
and log R_n >= (5/12)log(n!)+(5/12)n log log n-O(n).
The doubling formula in E6.1 gives the exact integer identity

$$
b_{2r}=2a_rb_rc_rd_r.
$$

## A. Perfect powers are completely excluded (unconditional)

First observe the stronger pairwise coprimality. Since a,b are coprime,
the two equations show gcd(b,c)=gcd(b,d)=1. A prime common to a and
either c or d divides 6, which is impossible since gcd(a,6)=1.
Also c,d are odd because a odd and b even. Neither c nor d is divisible
by 3 since c^2,d^2 are congruent to a^2 modulo 3.
A prime common to c,d divides 12b^2; coprimality with b and 6 excludes
it. Thus a,b,c,d are pairwise coprime, and a,c,d are coprime to 6.

Use Darmon–Merel's Main Theorem, part 1: the equation
X^m+Y^m=2Z^m has no nontrivial primitive integer solution for any m>=3.
For positive primitive triples this forbids distinct positive m-th
powers in arithmetic progression. The author-hosted version's pp. 1–3
were opened and the Main Theorem on p. 2 inspected visually in this run.
The theorem is unconditional; no use is made of the different
modularity premise appearing in part 3.
[Henri Darmon and Loic Merel, *Winding quotients and some variants of
Fermat's Last Theorem*, J. reine angew. Math. 490 (1997), 81–100,
author version pp. 1–3](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf).

If r is odd, v_2(b_r)=1, so b_r is not a k-th power for k>=2.
If r=2u, the identity b_{2u}=2a_u b_u c_u d_u and coprimality imply
that a_u,c_u,d_u would all be k-th powers if b_{2u} were such a power.
This would give C^(2k)+D^(2k)=2A^(2k), with 0<C<A<D and
gcd(A,C,D)=1, a contradiction. Indeed c_u<a_u<d_u since b_u>0.
Thus no b_r is a perfect power for any r>=1. All b_r>=2.

Even the odd part of b_{2u} cannot be a k-th power: the three odd,
pairwise coprime factors a_u,c_u,d_u remain unchanged on removing all
factors of 2. This directly strengthens E6.6; Nowroozi–Siksek's
finiteness theorem is not needed for this particular curve. Transfer
to all primitive tuples uses E6.1.

## B. A uniform dyadic power-free obstruction for factorial quotients

For every good prime p dividing a_u c_u d_u, coprimality gives p not
dividing b_u, while p divides b_{2u}. By E6.2, rho_p divides 2u but
not u. Thus

$$
v_2(\rho_p)=1+v_2(u).
$$

In particular p>=2 rho_p >= 2^(v_2(u)+2).

Fix n>=4 and r with n! | b_r. Put

$$
s=v_2(r),\qquad h=\lfloor\log_2(n/2)\rfloor,\qquad L=s-h.
$$

From the dyadic law s>=v_2(n!)-1 >= floor(n/2) because n>=4.
For m=floor(n/2)>=2, 2^m>m+1/2>=n/2; the first inequality follows
by induction from m=2. Hence s>h and L>=1. Iterated doubling gives

$$
b_r=2^L b_{r/2^L}\prod_{j=1}^L a_{r/2^j}c_{r/2^j}d_{r/2^j}.
$$

Each layer is odd and coprime to the denominator at its half-index.
All layers are mutually coprime: every earlier (smaller-index) layer
divides the denominator at the next larger layer's index, by the
doubling formula. Equivalently their prime sets have distinct
v_2(rho_p). In the layer with v_2(rho_p)=i in {h+1,...,s}, all
primes satisfy p>=2^(i+1)>n. No exponent in these layers is changed
by removing n!, and no exponent is augmented by another layer.

For k>=2 define pf_k(B)=prod_p p^(v_p(B) mod k), allowing B=1.
By A and Darmon–Merel, each triple a,c,d in every layer has a prime
with exponent not divisible by k. Such a prime contributes at least
p>=2^(i+1) to pf_k(b_r/n!). Distinct layers give distinct primes.
Therefore

$$
\omega(\operatorname{pf} _ k(b_r/n!))\ge L,\qquad
\boxed{\operatorname{pf} _ k(b_r/n!)\ge
2^{(s-h)(s+h+3)/2}.}
$$

This holds for all n>=4, all admissible r, and all integer k>=2 at
once, without abc. In particular b_r/n! is never one or a perfect
power. The exponent in the displayed bound is increasing in s>=h,
so it can be evaluated at s_0=v_2(n!)-1. Legendre gives
s_0=n-s_2(n)-1, where s_2(n) is the binary digit sum. Thus the
uniform lower bound is 2^(n^2/2-O(n log n)). The big-O loss is
independent of r and k.

Examples of minimum L and exponent, using s_0:

| n | L | exponent |
|---:|---:|---:|
| 4 | 1 | 3 |
| 6 | 2 | 7 |
| 8 | 4 | 22 |
| 10 | 5 | 30 |
| 100 | 91 | 4732 |
| 1000 | 985 | 494470 |
| 10000 | 9982 | 49954919 |
| 100000 | 99978 | 4999449879 |

These are lower bounds, not actual prime factorizations. A powerful
integer need not be a perfect power, so this does NOT prove that
all factorial quotients are nonpowerful unconditionally. The small
quotient cases n=2,3 are not classified here (n=0,1 follow from A).
An analogous conclusion for any prescribed divisor M of b_r holds
if at least one of the high dyadic layers has 2-adic rank exponent
strictly exceeding those of all good primes dividing M.

## C. Torsion-resolved exact local valuations

For the three nonzero rational 2-torsion points T=(e,0), use labels
F_T(r)=a_r,c_r,d_r for e=0,6,-6 respectively. Fix a good p>=5.
If p divides F_T(r), its denominator b_r is a unit at p and
rQ reduces to T. Conversely, reduction to T makes the corresponding
factor divisible by p, since its squared numerator is a_r^2-e b_r^2
and b_r is a unit. The good-prime torsion points remain distinct.

If rho_p is odd, p cannot divide any of the three factors.
If rho_p=2m, there is a unique nonzero T_p=(mQ mod p).
The condition rQ=T_p modulo p is equivalent to m|r and r/m odd.
For such r, E6.2 and the doubling factorization give exactly

$$
v_p(F_{T_p}(r))=v_p(b_{2r})=\lambda_p+v_p(r/m).
$$

Every other numerator component has valuation zero. At indices
rho_p|r, only b_r has a positive valuation. At primes 2,3 all three
numerator components are units, with the denominator valuations
already given by E6.2.

For p|a_r, the two squared congruences imply
c_r^2/d_r^2=-1 modulo p (the denominator here is a unit).
Hence **every prime of a_r is split in Q(i)**. In particular all primes
of the a-labeled primitive mass below are split. For split primes
with even rank rho and T_p=(0,0), also [i]T_p=T_p. In the quotient
of the Z[i]-orbit by the cyclic group generated by Q, the order g
of [i]Q divides rho/2, since (rho/2)[i]Q lies in that cyclic group.
This supplies an additional exact norm check in the finite scan.

## D. Primitive mass without abc, in each component

Use the height form of Siegel's theorem: at any fixed place v,
the local height of nP+T is o(h(nP+T)) as n goes to infinity when
P is nontorsion and T fixed torsion. For the archimedean place over Q
this local height is log max(1,|x|). The formulation is given explicitly
by Verzobio, Proposition 2.1, and follows from Silverman's version of
Siegel. [M. Verzobio, *Primitive divisors of sequences associated to
elliptic curves*, arXiv:1906.00632v1 (2019), p.4, Proposition 2.1;
journal publication JNT 209 (2020), 378–390](https://arxiv.org/pdf/1906.00632).
The proposition and Theorem 1.3 were inspected as page images.
We use the proposition rather than assuming any effective or uniform
version of Siegel or just citing eventual primitive divisor existence.

For T=O or a nonzero 2-torsion point, the canonical x-height of rQ+T
is kappa*r^2 because torsion translation preserves canonical height.
The naive x-height differs from this by a bounded amount. The exact
translation formula

$$
x(S+(e,0))=e+\frac{(e-e')(e-e'')}{x(S)-e}
$$

follows from the slope addition formula; no point considered is torsion.
For our tuples the three reduced coordinates are

$$
x(rQ+(0,0))=-36b_r^2/a_r^2,\quad
x(rQ+(6,0))=6d_r^2/c_r^2,\quad
x(rQ+(-6,0))=-6c_r^2/d_r^2.
$$

These fractions are reduced by the proved coprimality including 6.
The denominator of each x-coordinate is the square of its corresponding
component. For a reduced rational x=A/B, the identity
h(x)-log max(1,|x|)=log B is exact. Apply the fixed-place Siegel estimate
at infinity to the four sequences. This proves unconditionally

$$
\log a_r\sim\log b_r\sim\log c_r\sim\log d_r
\sim (\kappa/2)r^2.
\tag{D1}
$$

In particular the height asymptotic for b_r in the round-three draft
does not require abc. No numerical onset is claimed.

Define the full primitive denominator mass at r and the three
torsion-resolved masses at rank 2r:

$$
G_r=\prod_{\rho_p=r}p^{\lambda_p},\qquad
G_{r,T}=\prod_{\substack{p\ge5,\ \rho_p=2r\cr\overline{rQ}=T}}
p^{\lambda_p}.
$$

These products are finite: their factors divide b_r or F_T(r)
respectively. E6.2 yields
log b_r=sum_{j|r}log G_j+xi_r with 0<=xi_r<=log r.
For the three components C gives

$$
\log F_T(r)=
\sum_{\substack{j\mid r\cr r/j\ {\rm odd}}}\log G_{j,T}+\xi_{r,T},
\qquad 0\le \xi_{r,T}\le\log r.
$$

The extra term sums v_p(r/j) log p over the relevant primes and is
bounded by log r because each individual contribution is at most
v_p(r) log p and each prime is counted only once.

Ordinary Möbius inversion for b and inversion over odd divisors for
F_T, together with (D1), yield

$$
\boxed{\log G_r=(\kappa/2)J_2(r)+o(r^2),}
\tag{D2}
$$

$$
\boxed{\log G_{r,T}=(\kappa/2)r^2
\prod_{\substack{\ell\mid r\cr\ell\text{ odd prime}}}(1-\ell^{-2})
+o(r^2).}
\tag{D3}
$$

Here J_2(r)=r^2 prod_{ell|r}(1-ell^-2). For the error inversion,
if |E(j)|<=epsilon*j^2 beyond a fixed cutoff, the sum of absolute
errors over divisors of r is at most epsilon*zeta(2)*r^2 plus a fixed
finite sum. The lifting errors total at most tau(r)*log r=o(r^2).
Hence both error terms are valid along all positive integers r, not
just primes or a fixed dyadic subsequence. The product in (D3) is
bounded below by 1/zeta(2)>0. Thus at every sufficiently large r
each of the four masses is nonempty. The sum of the three formulas
(D3) agrees with (D2) at 2r, since J_2(2r)=3r^2 times the odd-prime
product. For r>=2, the primitive primes of b_{2r} are partitioned by
the three torsion labels (bad primes have ranks 1 and 3).
This is an unconditional asymptotic for primitive *prime powers*;
it does not assert that the primitive primes have valuation one.

## E. Aggregate Gaussian annihilator bound and large split primes

This improves the previous use of complex multiplication in a new
direction. Fix an integer rank m>=1. For each split good p with rho_p=m,
choose one prime ideal of K=Q(i) above p and reduce there. In the
Euclidean ring O_K=Z[i], the annihilator of Qbar is an ideal I_p=(alpha).
By E6.11,

$$
(m)\subseteq I_p,\quad
N(I_p)=\operatorname{card}(\mathbb Z[i]\overline Q)\le \operatorname{card}E(\mathbb F_p)/4<p.
$$

Also E6.11 proves the unit-formal-endomorphism comparison
v_mathfrak_p(x([alpha]Q))=-2 lambda_p. The absolute x-height has
normalization 1/[K:Q]=1/2, so the chosen place contributes exactly
lambda_p log p to it. Nonzero alpha acts on nontorsion Q with
nontorsion image, so the height is well-defined.

Group all such p with the *same* ideal I. Choose a generator alpha of
I; different generators differ by Gaussian units and have the same
norm. The same point [alpha]Q works for all these places. They are
distinct places, and all height contributions are nonnegative. By the
uniform height bound from E6.11,

$$
\sum_{\substack{p\ {\rm split}\cr\rho_p=m,\ I_p=I}}
\lambda_p\log p\le h(x([\alpha]Q))\le\kappa N(I)+C_K.
$$

This aggregation is essential; multiplying a separate bound at each
prime would lose the gain.

There are at most tau(m)^2 ideals containing (m). Indeed for each
rational prime power ell^e||m, the number of ideal exponent choices
is (e+1)^2 if split, e+1 if inert, and 2e+1<=(e+1)^2 if ramified.
It follows for every X>=1 that

$$
\boxed{\sum_{\substack{p\ {\rm split\ good}\\
\rho_p=m,\ N(I_p)\le X}}\lambda_p\log p
\le(\kappa X+C_K)\tau(m)^2.}
\tag{E1}
$$

In particular this bounds the contribution of p<=X because N(I_p)<p.
This argument uses no abc or prime-order distribution conjecture.

Apply (E1) with m=2r to the a-labeled mass G_{r,(0,0)}. By C all its
primes split, and by D3 its log is bounded below by a positive constant
times r^2 for all sufficiently large r. Thus if Y_r is its largest
primitive prime,

$$
Y_r\gg r^2/\tau(2r)^2=r^{2-o(1)}\quad\text{as a lower bound}.
\tag{E2}
$$

More precisely, for every fixed epsilon>0, the contribution of primes
p<=r^(2-epsilon), or of ideals N(I)<=r^(2-epsilon), is o(r^2):
use the standard elementary divisor bound tau(m)=O_delta(m^delta)
for every delta>0. For completeness, choose a fixed prime threshold
above which ell^delta>=2; for all e>=1, e+1<=2^e<=ell^(delta e).
At each of the finitely many smaller primes the ratios
(e+1)/ell^(delta e) have bounded supremum. Multiply the bounds.
Hence almost all of the logarithmic primitive mass of a_r comes from
primes with p>r^(2-epsilon). The existence consequence (E2) does not
mean all its primitive primes meet this bound.

If n!|b_r and n>=4, r is even and a_{r/2} divides b_r. Its primitive
prime at rank r from (E2) exceeds n for sufficiently large n (since
r>=R_n and the earlier unconditional bounds grow much faster than n).
Therefore, uniformly over admissible r,

$$
P^+(b_r/n!)\ge r^{2-\epsilon}
$$

eventually for every epsilon>0, absorbing the factor 2 from r/2
by starting with a smaller epsilon. Combining E6.11 with this
conclusion yields the unconditional statement: for every epsilon>0,
all sufficiently large n and all admissible r,

$$
\boxed{P^+(b_r/n!)>(n!)^{5/6-\epsilon}.}
\tag{E3}
$$

Here P^+ denotes largest prime factor. The identified prime is split
and primitive at rank r, though its exponent is not known to be one.
The bound is asymptotic; there is no numerical onset. The ideal sum
for m near p still permits polynomial depths, so (E1) alone does not
resolve the depth-distribution criterion of the previous round.

## F. Ordinary abc: simple primitive mass and cubic-size primes

Assume ordinary integer abc (E1.1 / Brocard.AbcBound, with unspecified
K_epsilon for every epsilon>0). No explicit announced constants enter.
For a primitive tuple, 36b^4+c^2d^2=a^4 is a coprime triple because
gcd(a,6b)=1. Its radical is at most 6 rad(a)rad(b)rad(c)rad(d).
Since b,c<a and d<sqrt(2)*a, we have
log(abcd)<=4 log a + log sqrt(2). Consequently abc yields

$$
0\le\sum_{f\in\lbrace a,b,c,d\rbrace}\log(f/\operatorname{rad}(f))
\le\frac{4\epsilon}{1+\epsilon}\log a+O_\epsilon(1).
$$

Let epsilon decrease to zero after r goes to infinity. Each repeated
prime mass is o(r^2), using log a=O(r^2). At exponents e>=2, e<=2(e-1),
so the log contribution of all prime powers with exponent >=2 is
also o(r^2) in each component.

In (D2) and (D3) we may therefore restrict each product to lambda_p=1
with exactly the same asymptotic. Denote the restricted products
U_r and U_{r,T}. This proves the round-three simple denominator
formula by a different argument and extends it to all three components.

Now count possible primes of a prescribed rank m. For Y>=5,
put A_m(Y)=# {p<=Y : p>=5 prime, rho_p=m}.
For every counted prime, #E(F_p)=4mt for some positive integer
t<= (Y+1+2sqrt(Y))/(4m) = O(Y/m). At an inert prime p+1=4mt,
giving at most one p per t. At a split prime write p=u^2+v^2.
The trace is twice one signed coordinate, so after choosing that
coordinate as u,

$$
\operatorname{card}E(\mathbb F_p)=(u-1)^2+v^2=4mt.
$$

The trace possibilities (indeed a more precise formula) and the
inert trace zero were inspected in [Walsh, Theorem 2.1 and §2,
pp.185–186](https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_55_from184to188.pdf).
Only the set of possible traces, not a sign convention, is used.
Each integer representation of 4mt as a sum of two squares specifies
at most one p through p=(u-1+1)^2+v^2. The number of ordered signed
representations of N is at most 4 tau(N), by Gaussian factorization
(equivalently the classical two-square representation formula).
Because 4mt=O(Y), the divisor estimate above gives, uniformly in m,

$$
A_m(Y)\ll_\eta (Y/m+1)Y^\eta
\qquad(\eta>0).
$$

After absorbing the log Y factor in a slightly larger exponent,
the same bound applies to the sum of log p at these primes.

For any fixed 0<delta<1, put Y=r^(3-delta) and m=r or 2r.
Choosing eta sufficiently small, that sum is
O(r^(2-delta+(3-delta)eta)+r^((3-delta)eta))=o(r^2).
The positive primitive simple mass asymptotics for U_r and U_{r,T}
then imply that almost all their log mass lies at p>r^(3-delta).
In particular each component has a simple primitive prime exceeding
r^(3-delta) for all sufficiently large r. Larger delta follow by
weakening the assertion. This uses abc for the simple mass, not for
counting possible point orders.

For n!|b_r, a simple primitive prime of b_r at rank r and
p>r^(3-delta) exceeds n and remains of valuation one in b_r/n!.
By E6.11, for every fixed epsilon>0, under ordinary abc and for all
sufficiently large n uniformly over admissible r, there exists a prime

$$
\boxed{p>(n!)^{5/4-\epsilon},\qquad
v_p(b_r/n!)=1,\quad \rho_p=r.}
\tag{F1}
$$

Choose delta small enough compared with epsilon so that
(3-delta)*(5/12)>5/4-epsilon, and absorb the lower-order error.
For epsilon<1/4 this prime is even greater than n! for large n.
This strengthens the prior conditional nonpowerful obstruction.
The condition lambda_p=1 and rho_p=r ensures no extra exponent from
rank lifting at r; do not infer (F1) unconditionally.

## G. Many distinct primes above the factorial range

Write an admissible r=2^s u with odd u and s,h as in B.
By D3, for each sufficiently large index j there is a primitive
prime in each of a_j,c_j,d_j, of rank 2j. Use the indices
j=2^(t-1)d where h+1<=t<=s and d|u. They all tend uniformly to
infinity as n grows (j>=2^h). For each j, the three primes are
distinct by coprimality, and different j give different ranks.
All have rank dividing r, and are above n because
p>=2 rho_p>=2^(t+1)>n. Thus unconditionally, uniformly for large n,

$$
\boxed{\omega_{>n}(b_r/n!)\ge3(s-h)\tau(u).}
\tag{G1}
$$

For each of a_r,c_r,d_r, apply D3 instead at indices j=2^s d for d|u.
The ratio r/j is odd, so C shows that each corresponding primitive
prime divides the corresponding component at r. Again they are all
distinct, and p>=2 rho_p>=2^(s+2)>n. This gives

$$
\omega_{>n}(a_r),\ \omega_{>n}(c_r),\ \omega_{>n}(d_r)\ge\tau(u).
\tag{G2}
$$

In fact every prime of a_r,c_r,d_r is above n for these r, since its
rank has 2-adic valuation s+1 by C.

For a quantitative bound on tau(u), use E6.11's fixed C>0 with
lambda_p log p<=Cp for split good primes. Put X=c sqrt(n log n)
with c sufficiently small, e.g. c=1/(4sqrt(max(C,1))).
Every split good prime p<=X satisfies k_p(n)-lambda_p>=1 eventually:
for p<=n^(1/4), lambda_p<=Cp/log p and n/p dominates this
uniformly; for larger p<=X, log p>=(log n)/4 so
lambda_p<=4Cp/log n, and n/p>=16 max(C,1)p/log n.
Use k_p>=n/p-1. Thus E6.2 forces every such p into R_n and hence
into the odd part u of any admissible r. The prime number theorem
in the fixed progression p=1 mod 4 gives at least
c_1 sqrt(n/log n) such primes for a fixed positive c_1 at large n.
Therefore tau(u)>=2^(c_1 sqrt(n/log n)).
Equations (G1)–(G2) give an unconditional lower bound
exp(c_2 sqrt(n/log n)) on the number of distinct primes >n in each
of the quotient and the three numerator components. The constants
and onset are not numerical.

Under ordinary abc, the same argument can count valuation-one primes,
with care about lifting. If r is n-smooth, every primitive prime >n
is coprime to r and remains simple, so (G1)–(G2) hold with valuation-one
counts. This includes r=R_n since R_n|n!. For arbitrary admissible r,
among divisors d|u at least ceil(tau(u)/2) have 2^s d>=sqrt(r),
by pairing d with u/d (their scaled product is 2^s*r>=r).
For the numerator components use j=2^s d with this condition; each
simple primitive p has p>=4j>r/j, so cannot acquire an extra exponent
from r/j. For the quotient, use the last dyadic rank layer
m=2^s d>=sqrt(r), j=m/2; all three simple primitive primes at rank m
satisfy p>=2m>r/m, so cannot acquire a lifting exponent either.
All these primes exceed n and the indices j tend uniformly to infinity.
Thus the quotient has at least 3ceil(tau(u)/2) simple primes above n
and each numerator component at least ceil(tau(u)/2), for sufficiently
large n, under abc. These yield the same exponential lower scale.
This result is not an asymptotic for the actual number of factors.

## H. Computation and verification scope

New [script](../../scripts/geometry/elliptic_torsion_layers.py),
[certificate](../computations/elliptic-torsion-layers.json).
The script imports the preceding round's x-only ladder and Ward
recurrence. It computes ranks by affine baby-step/giant-step using
the Hasse/4 bound independently of CM candidate orders; compares
with the preceding modular rank stripping (or known exact ranks at
5,7); computes torsion labels by affine multiplication and checks
their x-coordinates by the independent ladder for p>=11.
It directly counts the split Gaussian orbit by enumerating the
cyclic subgroup generated by Q and the order g of iQ in its quotient.
All norms are rho*g, g|rho, norm<p; for label a it checks g|rho/2.
At p=2,3 it uses the earlier exact special laws. The counts at good
primes p<=10000 are 185 label a, 27 label c, 161 label d, and 854
with odd rank. These are finite labels, not densities.

The independent rational calculation forms rQ by exact Fraction
chord-and-tangent addition for 1<=r<=64. It extracts the four roots,
checks the two square identities and y-coordinate, coprimality, all
component valuations at every prime <=1000, the three explicit
torsion translations, and the denominator doubling identity through
2r<=64. It compares all 43,008 component valuations with C and the
bad-prime laws. This comparison checks finite arithmetic, not the
universal theorem. The 1,227 good-prime rank comparisons consist of
1,225 independent BSGS/modular rank checks and two exact small-prime
rank checks. Split orbit norms are checked at 609 primes. Factorial
layer-bound arithmetic was checked at every n=4,...,100000; the closed
sum was compared to its direct summation for n<=1000.

The script was executed twice with Python 3.13.5, yielding byte-for-byte
identical JSON. The uploaded script/certificate Git blob identifiers
were verified to equal the locally tested file identifiers. The full
existing project test suite, typechecking, formatting and claim
registry validation were not run. The script is standalone research
code and may require style/type adjustments during integration.

Reproduce from repository root:

~~~sh
python3 scripts/geometry/elliptic_torsion_layers.py > /tmp/e6-layers.json
cmp /tmp/e6-layers.json docs/computations/elliptic-torsion-layers.json
~~~

SHA-256 of tested script:
588a23bf67261216fef792fdb595be7826cabb9c5c585a561119c59cbfcc8663.
SHA-256 of certificate:
f4a55f3ed05bf9effd1287bcfb8adea0dd4ebcbe4d966d3deb91e2d0ecf2f207.
Canonical local-table and split-orbit hashes are in the certificate.

The [Lean draft](../../lean/FactorialEllipticLayersDraft.lean) attempts
only algebraic auxiliary statements, with the arithmetic-progression
obstruction explicitly abstracted as a hypothesis. Lean is unavailable;
no build, full formalization or axiom audit is claimed.

## I. Integration and limitations

Proposed claim groups A–G are not assigned registered IDs. A–E and
unconditional G rely on E6.1–E6.3, E6.7, E6.11 as indicated, plus
Darmon–Merel, Siegel, and elementary analytic number theory. F and the
last part of G additionally use ordinary abc. In particular the
primitive prime-power mass in D and large split prime bound in E
do not assume abc, whereas simple prime statements in F and the
last part of G do. The asymptotic conclusions are ineffective here.
No assertion about the announcement or its extra hypotheses is
needed. The entire previous round remains unrefereed; results in
this document do not rely on its unproved depth-distribution or
cross-rank claims. Its script is reused for computations only.
The complete perfect-power obstruction A–B applies to the fixed
d=6 family, not to arbitrary factorial shifts or to all powerful
numbers. Nothing here resolves the polynomial-depth sparsity
criterion or improves the leading lower coefficient for R_n.

A separate reviewer should check the Darmon–Merel hypotheses,
dyadic coprimality and bound endpoints, height normalization and
translation reduction, Möbius errors, ideal grouping with the same
global point at all chosen places, uniform rank counting, and the
valuation-one lifting in G. The finite code should be rerun and
independently reviewed. Only then integrate the new claims and
generated files into a full checkout, and check Lean with the pinned
toolchain. The current work intentionally leaves main unchanged.
