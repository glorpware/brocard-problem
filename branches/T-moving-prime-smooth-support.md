# T6 — One factorial valuation at a moving prime

Date: 2026-12-10. Base: `1b9187c444631a7887f18b80a284ffe490832830`.
Research branch: `research/side-moving-prime-smooth-support`.

**Evidence:** T6.1-T6.5 and T6.7-T6.8 are independently AI-reviewed written
deductions (`derived`); T6.6 is an independently reproduced finite computation
(`computed`). The auxiliary Lean source remains unbuilt (`draft`). See the
[review and registration map](../docs/research/T6-registration-and-review-map.md)
and [evidence handoff](../docs/research/T6-moving-prime-closeout.md).
No abc, GRH, or announced hypothesis is used. The non-elementary input is Yu's
published 2013 Theorem 2, whose statement and parameter definitions were
inspected in the original journal PDF. No human review or formalization is claimed.

## Scope, prior work, and the question settled

A positive integer is **n-smooth** if all its prime divisors are at most n;
1 is smooth. Throughout, X and Y are positive n-smooth integers with
|X-Y|=1, n>=4. Write

\[
E_n(p)=v_p(n!/4)=v_p(n!)-2\mathbf1_{p=2},\qquad k=\omega(Y).
\]

The prescribed prime p divides X and satisfies v_p(X)>=E_n(p). No condition
is imposed on omega(X), on the height of either member, on the remaining
valuations, or on XY. All logarithms are natural.

T1.22–T1.23 treat fixed primes; the unregistered
[T4 section 6](../docs/research/T4-summed-height-rank-three.md) already proposes
eliminating the opposite height by summing local valuations. That mechanism is
prior work. Here the prescribed prime moves with n, the full parameter
dependence is retained, and an inspected primary theorem replaces the
uninspected 2007 input. The explicit inequality below implies uniform support
growth for p<=A*n^alpha, alpha<1/2. An elementary argument gives a much better
rank-one square-root threshold. A counterfamily shows why p cannot be arbitrary.

The binary rank-one classification is implicit in the Bang–Zsigmondy argument
underlying T1.6 and its finite checks. Its separate elementary proof here is
useful because it needs only one prescribed depth and has no primitive-divisor
or logarithmic-form input. No publication priority is asserted.

The concurrent `research/side-uniform-sparse-support` branch subsequently
registered T5 for elementary prime-power neighbours, including fixed-prime
classifications for p=2,3,5. Its binary classification overlaps T6.5 here;
its general-rank deliverable concerns n!+1. This branch's central deliverable
is the moving-prime, arbitrary-opposite-support obstruction T6.1-T6.3 and
the stronger elementary moving-prime barrier in T6.4. Following the final
coordination refresh, all original T5 labels in this branch were moved to T6.
The review reports retain their original labels and input hashes; the mapping
note identifies the exact unchanged mathematical content.

### T6.1 Uniform local bound with the prime and rank both variable

**Plain statement:** Put

\[
C_k=2^{10k+18}(k+1)^5.
\]

If Y=prod(q_j^r_j)>1 with distinct rational primes q_j and positive r_j,
h=log Y, and p does not divide Y, then

\[
v_p(Y^2-1)<C_k\frac{p}{(\log p)^2}
 \left(\prod_{j=1}^k\log q_j\right)
 \max\{\log(8h),\log p\}. \tag{1}
\]

Each of v_p(Y-1) and v_p(Y+1) obeys the same bound. This includes k=1 and
p=2, and log C_k=O(k) with an absolute implied constant.

**Proof idea:** Apply Yu, *p-adic logarithmic forms and a problem of Erdős*,
Acta Mathematica 211 (2013), Theorem 2, equation (1.27), printed p.323,
to Xi=Y^2 and the bases q_j with exponents 2r_j. Take K=Q for odd p and
K=Q(zeta_3) for p=2. Distinct rational primes give full multiplicative rank,
so the height product is exactly prod(log q_j); the supplementary height
floors are absent. The dyadic place has e=1,f=2. Use delta>=1 and B=8h.

The [full source audit](../docs/research/T6-yu-source-audit.md) reproduces the
parameter specialization and bounds every factor in the source constant.
In particular, it retains max(log B,f log p). Its final coefficient is
at most 124824*936^k*(k+1)^5<C_k. The first draft mistakenly read Euler's
e in source (1.10) as a ramification index; that draft and its smaller
constant were withdrawn before review. The corrected formula above is the
only local bound used here. No Kummer independence hypothesis is needed.

### T6.2 Height elimination and an explicit one-depth obstruction

**Plain statement:** Let L=log n, k>=1, and set

\[
U=4C_kn^2L^k,\qquad H=2U\log(8U).
\]

For every smooth pair as above,

\[
\log Y<H,\qquad
\max\{\log(8\log Y),L\}<2\log(8U). \tag{2}
\]

If n>=8 and v_p(X)>=E_n(p), necessarily k>=1 and

\[
\boxed{n<4C_k\left(\frac p{\log p}\right)^2
 L^k\log(32C_kn^2L^k).} \tag{3}
\]

Failure of this strict inequality excludes that proposed n,p,k. Passing it
does not establish existence.

**Proof idea:** Coprimality makes every prime ell of X eligible for (1).
Since X>=Y-1>=Y/2>Y/e, putting h=log Y gives log X>h-1. Sum the
local estimates over all the prime divisors of X, weighted by log ell:

\[
h-1<C_kL^k\max\{\log(8h),L\}
 \sum_{\ell\le n}\frac\ell{\log\ell}
 \le2C_kn^2L^k\max\{\log(8h),L\}. \tag{4}
\]

The last bound uses log ell>=log2>1/2 and at most n primes, each <=n.
It also holds when X=1, since then h-1<0. No support bound for X was used.

If h<n, then h<H immediately. If h>=n, then h>=4,
max(log(8h),L)=log(8h), and h<2(h-1), so (4) implies
h<U log(8h). The function t/log(8t) is increasing for t>=n. At t=H,

\[
\log(8H)=\log(16U\log(8U))<2\log(8U),
\]

because log(8U)<4U for U>=1. Thus H/log(8H)>U, which rules out h>=H.
This proves both assertions (2), including all small-height cases. Inserting
(2) in (1) yields

\[
v_p(X)<2C_k\frac p{(\log p)^2}L^k\log(32C_kn^2L^k). \tag{5}
\]

The factorial depth estimate is uniform, not a fixed-prime limit:

\[
E_n(p)\ge\frac n{2p}\quad(n\ge8,\ p\le n). \tag{6}
\]

For odd p, floor(n/p)>=n/(2p), since n/p>=1. For p=2 use two floors:
E_n(2)>=floor(n/2)+floor(n/4)-2>=3n/4-4>=n/4.
Combining (5) and (6) proves (3).

If k=0, then Y=1, X=2, p=2. The prescribed depth is at most one only
at n=4,5. These are the only rank-zero exceptions, and neither enters (3).
Using v_2(n!) in place of v_2(n!/4) would already lose valid examples at n=4.

### T6.3 Uniform support growth and the fixed-rank transition

**Plain statement:** For all eligible configurations with n>=4,

\[
\boxed{k(\log\log n+23)>
 \log n-2\log p-\log\log n-6.} \tag{7}
\]

Consequently, for every fixed A>=2, 0<=alpha<1/2 and eta>0, there is an
effective N(A,alpha,eta) such that n>=N and p<=A*n^alpha imply

\[
\boxed{k\ge(1-2\alpha-\eta)\frac{\log n}{\log\log n}.} \tag{8}
\]

Uniformity includes the prime, both supports, and all exponents. The factor
A permits fixed primes at alpha=0. For each fixed K>=1 and epsilon>0,
eventually there is no eligible pair with k<=K and

\[
p\le\frac{\sqrt n}{(\log n)^{(K-1)/2+\varepsilon}}. \tag{9}
\]

More precisely, along every unbounded eligible sequence with k<=K,

\[
\liminf\frac{p(\log n)^{(K-1)/2}}{\sqrt n}
 \ge\frac1{4\sqrt{C_K}}. \tag{10}
\]

**Proof idea:** Since k+1<=2^k,
log C_k<23k: indeed log C_k<=(15k+18)log2<=33k log2<23k.
The elementary upper bound log2<25/36 verifies the final strict inequality.
If L<e, the right side of (7) is negative. If k>L/log L, (7) is
automatic. In the remaining case L>=e and k<=L/log L,

\[
\log(32C_kn^2L^k)<\log32+23k+2L+k\log L<28L.
\]

Taking logarithms in (3) gives
L<k(log L+23)+2log p+log L+log112-2log log p.
The last two constant terms obey log112-2log log p<6 for p>=2:
log2>2/3 gives 112/(log2)^2<252<e^6.
This proves (7). Replacing log p by log A+alpha L and dividing by
log L+23 proves (8), with an effective onset directly from (7).

For (9), replace k by K in (3); all factors increase. Let
beta=(K-1)/2+epsilon and P=sqrt(n)/L^beta. Eventually P>=4, and
p/log p<=P/log P for p<=P: t/log t increases for t>e and its values
at 2 and 4 agree. Division of (3) by n would force

\[
1<4C_K L^{K-2\beta}
 \frac{2L+K\log L+\log(32C_K)}{(L/2-\beta\log L)^2}
 =(32C_K+o(1))L^{-2\varepsilon},
\]

which is impossible. Keeping (log p)^2 is what saves a full logarithmic
power in this threshold.

For (10), consider a subsequence on which its left-hand ratio is bounded.
Equation (7) forces log p/L>=1/2-o(1), while boundedness gives the
opposite upper bound, hence log p~L/2 and p tends to infinity. Legendre's
digit estimate gives
E_n(p)>=n/(p-1)-L/log p-1-2*1_{p=2}=(1-o(1))n/p.
Use (5) with K and log(32C_K n^2 L^K)~2L to obtain
(1-o(1))n/p<(16C_K+o(1))p L^{K-1}. This is (10).
Unbounded-ratio subsequences require no argument. These constants are not
claimed optimal; T6.4 substantially improves the rank-one case.

### T6.4 Elementary prime-power obstruction and its square-root scale

**Plain statement:** Suppose Y=q^r, q<=n prime, and X=Y±1 is n-smooth.
Define

\[
D(n)=2+\sum_{\substack{\ell\le n\\\ell\text{ odd prime}}}(\ell-1).
\]

Then r<2D(n)<=2n^2, with no bound on omega(X). If p carries the
prescribed depth, the following exact integer inequalities are necessary:

\[
\boxed{p^{E_n(p)}<2n^{p+1}\ (p\text{ odd}),\qquad
       2^{E_n(2)}<2n^4\ (p=2).} \tag{11}
\]

For every unbounded sequence of such rank-one configurations,

\[
\boxed{\liminf\frac p{\sqrt n}\ge\frac1{\sqrt2}.} \tag{12}
\]

**Proof idea:** X=1 forces q=2,r=1, so first assume X>1. For an odd
prime ell of X, d=ord_ell(q) divides both ell-1 and 2r. Elementary lifting
gives v_ell(q^(2r)-1)=v_ell(q^d-1)+v_ell(r), hence

\[
\ell^{v_\ell(X)}<q^{\ell-1}\ell^{v_\ell(r)}.
\]

At ell=2, q is odd and
v_2(q^(2r)-1)=v_2(q^2-1)+v_2(r), so
2^{v_2(X)}<q^2 2^{v_2(r)}. These lifting identities follow by binomial
expansion for a prime multiplier and for multipliers prime to ell.
Multiplication over all prime divisors of X gives

\[
X<q^{D(n)}\prod_{\ell\mid X}\ell^{v_\ell(r)}\le q^{D(n)}r.
\]

Here D(n)>=4. If r>=2D(n), induction gives
2^{r-D(n)}>=r+1: the starting inequality is 2^D>=2D+1 at D>=4,
and each further doubling preserves it. Therefore
X>=q^r-1>=q^D(r+1)-1>q^D r, a contradiction.
Finally D(n)<=sum_{prime ell<=n}ell<=n(n+1)/2<=n^2.
The local estimates with r<2n^2 now give (11).

The binary inequality excludes p=2 eventually. For odd p, use
E_n(p)>=floor(n/p) in (11), put L=log n, and obtain

\[
n\log p<p(p+1)L+p\log p+p\log2. \tag{13}
\]

On a subsequence with bounded p/sqrt(n), its right side is at most
(p^2+3p)L<=2p^2 L. Thus p^2>n log3/(2L), which together with the
upper bound forces log p/L->1/2. Divide (13) by nL: the terms other
than p^2/n tend to zero. This gives p^2/n>=1/2-o(1). Any violation
of the universal liminf conclusion would have such a bounded subsequence,
proving (12). There is no assertion that the constant is attained.

### T6.5 Sharp classification for a single binary depth at rank one

**Plain statement:** With p=2 and Y a prime power, no eligible pair exists
for any n>=10. For each of n=8 and n=9, the unique pair is
X=2400, Y=2401=7^4. Thus the cutoff 10 is sharp in this one-depth model.
The complete table for smaller n is given in T6.6.

**Proof idea:** For n>=24, the binary inequality (11) is impossible.
At n=24,25, E_n(2)=20 and
2^20=1048576>2*24^4=663552 and >2*25^4=781250.
Increasing n by two increases E_n(2) by at least one, whereas
((n+2)/n)^4<2 for n>=24; the anchor is
13^4=28561<41472=2*12^4. Induction on the two parities proves the
entire tail. T6.4 reduces 4<=n<=23 to finitely many q,r, and the
two exact methods in T6.6 exhaust them. The cutoff uses that finite
certificate; it is not a proof by sampling small heights.

### T6.6 Exact finite evidence and exceptional cases

**Plain statement:** The complete binary rank-one enumeration for
4<=n<=23, odd primes q<=n, 1<=r<2D(n), and both signs contains exactly
the following 27 ordered pairs (X,Y), counted separately at each n:

| n | Allowed (X,Y) |
| --- | --- |
| 4 | (2,3), (4,3), (8,9) |
| 5 | (2,3), (4,3), (4,5), (6,5), (8,9), (10,9), (24,25), (80,81) |
| 6 | (4,3), (4,5), (8,9), (24,25), (80,81) |
| 7 | (4,3), (4,5), (8,7), (8,9), (24,25), (28,27), (48,49), (80,81), (2400,2401) |
| 8, 9 | (2400,2401) at each index |
| 10 through 23 | None |

**Proof idea:** Two separately written programs examine 17,558 signed cases.
The [producer](../scripts/arithmetic/moving_prime_support.py) uses an
Eratosthenes sieve, Legendre floors, iterative powers and prime removal.
The [verifier](../scripts/arithmetic/verify_moving_prime_support.py) uses
trial primality, direct exact factorial division, descending exponents,
a modular depth filter and repeated gcd saturation. They share no helper
code. The verifier finds 234 binary congruence passes and 27 smooth tuples.
The sorted (n,X,Y,q,r) CSV digest in both is
`ad704dc4e4ce540463224118ef5316ccab0a0bd18b3884adf1fe279ed064deb1`.

A [separate diagnostic](../scripts/arithmetic/moving_prime_support_census.py)
compares an SPF scan of every adjacent integer pair with multiplicative
generation of smooth numbers. For 4<=n<=40 and max(X,Y)<=20000, both give
8,270 oriented eligible-prime records. Counts by k=0,...,5 are
2,431,3004,3552,1259,22. This diagnostic has an explicit height limit and
is not used to prove an unbounded result. It also checks the Fermat examples
below by exact primality and factorization.

The [committed reports](../docs/data/moving-prime-support/) retain complete
binary tuples, the diagnostic digest, and integer tail anchors. Reproduction:

```sh
python3 scripts/arithmetic/moving_prime_support.py
python3 scripts/arithmetic/verify_moving_prime_support.py
python3 scripts/arithmetic/moving_prime_support_census.py
```

### T6.7 An infinite counterfamily for unrestricted prescribed primes

**Plain statement:** There are infinitely many eligible configurations
with p=n and k=1. Therefore a theorem forcing growing opposite support
cannot hold uniformly over all prescribed primes p<=n.

**Proof idea:** For j>=2 put F_j=2^(2^j)+1, let p_j be its largest prime
divisor, and take n=p_j, X=F_j, Y=2^(2^j). Both members are n-smooth,
they differ by one, and k=1. Since p_j is odd,
v_{p_j}(n!/4)=1<=v_{p_j}(X). Fermat numbers are pairwise coprime:
F_j-2 is the product of the preceding Fermat numbers, so a shared divisor
of F_i and F_j would divide 2, impossible for odd numbers. Thus the p_j
are distinct and unbounded. No unproved Fermat primality conjecture is used.
The same pair works for every n in [p_j,2p_j-1].

The first four examples use n=p equal to 17,257,65537,6700417; the last
has X=4294967297=641*6700417 and Y=4294967296. This counterfamily refutes
the unrestricted-prime extension. It does not prove optimality of either
alpha=1/2 or the rank-one constant 1/sqrt2.

### T6.8 Auxiliary positive-depth transfer

**Plain statement:** For real N,p,d,B, if p>0, N<=2*p*d and d<B, then
N<2*p*B. This is only the elementary final multiplication used when a
factorial lower depth meets a local upper bound.

**Proof idea:** Multiply d<B by the positive real number 2p and apply
transitivity with the non-strict lower inequality.

**Lean:** `Brocard.movingPrimeDepthTransfer` in
`lean/Brocard/Smooth/MovingPrimeDepthTransfer.lean` is a draft source,
not a compiled result. It formalizes exactly this scalar statement;
it does not formalize Yu's theorem, the height argument, or T6.3.
The pinned Lean 4.24.0 executable and Mathlib build are unavailable in
this environment. No successful Lean build or axiom audit is asserted.

## Exact implication for Brocard and the remaining obstruction

For n!+1=m^2 with n>=4, put a=(m-1)/2 and b=(m+1)/2. They are coprime,
consecutive, n-smooth, and ab=n!/4. Every prime p<=n places its full
factorial block on one member. The results above constrain the support of
the opposite member, and (11) can reject a proposed prime-power allocation.

Their distinct scope is that only one factorial valuation is needed.
They do not improve R4.7's stronger sidewise support bound under the full
factorial-product condition. They exclude no new interval of Brocard indices
and prove neither the unrestricted conjecture nor unconditional finiteness.

The main unresolved mathematical question is the optimal transition in the
one-depth model when p is on the scale of sqrt(n), with bounded opposite
support. Can configurations of fixed rank occur near that scale, or can the
necessary bound be strengthened substantially? Turning these necessary
conditions into a complete obstruction for all factorial allocations is a
separate open problem.

## Continuation (2026-12-11)

[The T6.9–T6.15 continuation](T-moving-prime-stewart-order.md) gives a stronger rank-one
barrier beyond every fixed polylogarithmic enlargement of sqrt(n),
transfer to full Fermat-quotient depth, and a finite order-cap census.
Its new written arguments await independent hostile review; the finite
results are computed. The original reviewed statements above are unchanged.

[Final continuation T6.16–T6.21](T-moving-prime-rank-padding.md): arbitrary fixed support and positive support growth at the square-root scale. See the [final handoff](../docs/research/T6-final-handoff.md). The new written deductions are unreviewed; T6.21 is computed.
