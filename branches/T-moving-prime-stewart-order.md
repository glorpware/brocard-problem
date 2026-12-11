# T6 continuation: Stewart's valuation saving and rank-one order certificates

Date: 2026-12-11. Base: eae13d8d1bb3704c8b19f3f2a6dfb0df89e3e9ef.
Branch: research/side-moving-prime-smooth-support.

Evidence: new written deductions T6.9–T6.12 and T6.15 are heuristic in
the repository's evidence vocabulary, pending a fresh independent hostile
referee. This means unreviewed, not that they assume a statistical model.
They are intended unconditional deductions from the explicitly cited
published theorems. T6.13–T6.14 are finite two-method computations.
No Lean build, human review, new Brocard search frontier or new priority
claim is made. The previously reviewed T6.1–T6.8 are unchanged.

## Setup and source audit

Let n>=4, X=q^r+sigma>0, Y=q^r, q prime <=n, r>=1, sigma in {-1,+1}.
Both X,Y are n-smooth, p|X and E=E_n(p)=v_p(n!/4)<=v_p(X).
In this continuation, p is odd unless stated otherwise. The binary
case is already completely treated by T6.5. All logs are natural.
The letter n here is the smoothness bound, not a recurrence exponent.

Prior work: T6.4 gives r<2n^2 and liminf p/sqrt(n)>=1/sqrt(2).
T1.6 already used Bang–Zsigmondy for an exponent cap. T1.19 used
Stewart in a different two-prime-member problem. The aim here is a uniform
moving-p barrier, transfer of depth to the base rather than the exponent,
and exact order-cap enumeration. These are one-depth relaxations, not
assertions of the existence of Brown pairs.

External inputs inspected in this turn:
- C. L. Stewart, *On divisors of Lucas and Lehmer numbers*, Acta Mathematica
  211 (2013), 291–314, DOI 10.1007/s11511-013-0105-y. Author manuscript
  https://arxiv.org/pdf/1008.1274 (v1), printed manuscript pp.3–4.
  Theorem 1 (7) and Theorem 2 (9) were visually checked against PDF pages
  2 and 3 (zero-based). Theorem 1 applies to the homogeneous cyclotomic
  factor of a=q, b=1: for m above an effective threshold depending on
  omega(q)=1 and the discriminant of Q(q)=Q, its greatest prime factor
  exceeds m exp(log m/(104 loglog m)). Theorem 2, for integers a>b>0,
  p not dividing ab, and j>=2, bounds v_p(a^j-b^j) by
  p exp(-log p/(52 loglog p)) log a + v_p(j), with an effective
  threshold for p depending only on omega(ab). Crucially, both thresholds
  are uniform as the prime base q varies. No numerical value of either
  threshold was calculated. The journal bibliographic record and indexed
  statement agree; the full journal PDF endpoint was inaccessible,
  so this is a manuscript-page check, not a journal-page reread.
- K. Gyory and C. Smyth, *The divisibility of a^n-b^n by powers of n*,
  Integers 10 (2010), 319–334, Theorem 13, printed p.325:
  https://www.pure.ed.ac.uk/ws/portalfiles/portal/530468/Gyory_Smyth_Integers.pdf
  PDF page 7 (zero-based) visually checked. With b=1 the primitive-divisor
  exceptions for m>=2 are m=2 and a+1 a power of 2, or a=2,m=6.
  The exponent-one case is handled separately. Neither external proof
  is reconstructed in full. No abc, GRH or announced hypothesis is used.

### T6.9 Sign-adjusted order cap and exact local reduction

Plain statement: for n>=7 the effective length m=r for sigma=-1 and
m=2r for sigma=+1 satisfies m<=n-1. Let d=ord_p(q) and
w=v_p(q^(p-1)-1). For every E>=1,

    D=ord_(p^E)(q)=d*p^max(0,E-w).

An eligible pair has D<=n-1. In fact for the minus sign D|r, and for
the plus sign D|2r but D does not divide r. Passing this condition does
not prove smoothness. Conversely the order cap alone is equivalent to
the existence of an exponent and sign satisfying the local congruence
and the sign-adjusted length cap: if D<=n-1, choose r=D and sigma=-1.

Proof idea: for m>=2 outside the stated exceptions, Bang–Zsigmondy
gives a prime ell with ord_ell(q)=m, hence ell=1 mod m and ell>=m+1.
For the plus sign a primitive divisor of q^(2r)-1 cannot divide
q^r-1 and therefore divides q^r+1. The exceptions m=2 and m=6, and
m=1, meet m<=n-1 for n>=7. For odd p, p is coprime to d and d|p-1.
LTE gives v_p(q^d-1)=w and v_p(q^(dj)-1)=w+v_p(j). This proves the
order formula, including E<=w. The sign implications then follow from
q^r=1 or -1 modulo p^E; -1 is not 1. No test assumes d is even.

### T6.10 A super-polylogarithmic improvement of the square-root barrier

Plain statement: for every fixed c<1/208, eventually every eligible
rank-one configuration satisfies

    p > sqrt(n)*exp(c log n/loglog n).

In particular for every fixed A>0 the ratio p/(sqrt(n)*(log n)^A)
tends to infinity along any unbounded eligible sequence. All onsets
are effective in principle from Stewart and the elementary estimates,
but none is evaluated numerically.

Proof idea: the T6.4 elementary barrier implies p>=sqrt(n)/2 for all
sufficiently large eligible n. Equivalently this follows directly from
its integer inequality, by excluding p<=sqrt(n)/2 eventually. Thus
Stewart's p threshold for omega(q)=1 is eventually met, uniformly.
Write L=log n and f(p)=log p/(52 loglog p) for sufficiently large p.
Use Stewart Theorem 2 with a=q, b=1 and j=2r>=2. Since p is odd and
p divides exactly one of q^r-1,q^r+1,

    E <= v_p(q^(2r)-1) < p exp(-f(p)) log q + v_p(2r).

T6.4 gives r<2n^2, so v_p(2r)<=log(4n^2)/log p=O(1) uniformly in
this range. If p<=n^(3/4), E>=floor(n/p)>=n/p-1 and n/p>=n^(1/4).
Consequently

    p^2 log q * exp(-f(p))/n >= 1-o(1)

uniformly. If p>n^(3/4), the same left side tends to infinity:
log q>=log 2 and f(p)<=L/(52 log L) for large n, by monotonicity of
t/log t for t>e. This proves the displayed necessary inequality on
every eligible sequence, not merely a fixed q.

Since log p>=L/2-log 2, monotonicity also gives
f(p)>=(1/104-o(1))*L/log L. Taking logarithms of the necessary
inequality, using loglog q<=log L, yields

    log(p/sqrt(n)) >= (1/208-o(1))*L/log L.

The loglog q term is negligible relative to L/log L. This proves the
strict claim for c<1/208, and the ratio statement, since L/(log L)^2
tends to infinity. The case p=2 is absent for large n by T6.5. A
uniform bound with an unknown fixed-q threshold would not suffice;
Stewart's dependence only on omega(q) is the decisive input.

### T6.11 No exponent lifting at a prescribed prime eventually

Plain statement: for all sufficiently large eligible rank-one
configurations, p does not divide r and

    v_p(q^(p-1)-1) >= E_n(p).

Moreover r=o(n) uniformly for smooth neighbours of a prime power.
This last assertion concerns all such neighbours, not only those
carrying a prescribed depth.

Proof idea: put m=r or 2r according to the sign. The cyclotomic
factor Phi_m(q,1) divides X (for the plus sign use
q^(2r)-1=(q^r-1)(q^r+1), or the cyclotomic product).
For m sufficiently large, Stewart Theorem 1 therefore gives

    n > m exp(log m/(104 loglog m)).

Its threshold is independent of q, since omega(q)=1 and Q(q)=Q.
Consequently m/n tends to zero uniformly (bounded m is automatic).
More quantitatively, for any fixed c<1/104 eventually
m < n exp(-c log n/loglog n): if m<n^(1/2) this is immediate;
otherwise a violating subsequence would have log m/log n ->1,
and substitution in the displayed bound is a contradiction.

Suppose p|r along an unbounded sequence. By T6.10, p>sqrt(n)
eventually; since r=o(n), v_p(r)=1 and p<=r=o(n), so n/p tends
to infinity. Let s=ord_p(q^2)=d/gcd(d,2). Then s|r and p is
coprime to s, hence s<=r/p. Odd-prime LTE applied to q^(2s)
gives

    E <= v_p(q^(2r)-1)
      = v_p(q^(2s)-1)+v_p(r)
      < 2s log q/log p + 1
      <= 4r/p + 1 = o(n/p).

Here log q<=log n and log p>log n/2. This contradicts
E>=floor(n/p)=(1-o(1))*n/p on the supposed subsequence.
Thus p does not divide r eventually. Applying the formula in T6.9
or LTE directly gives v_p(X)=v_p(q^(p-1)-1), because exactly one
sign is divisible by odd p. The full prescribed depth is therefore
already present in the base's Fermat quotient. Do not infer this at
small n: the lone modular interval in T6.13 requires exponent
lifting before failing the smoothness test.

### T6.12 Combinatorial packing of high-depth prime bases

Plain statement: for an odd prime p, integer e>=1, and n>=2, let
t count primes q<=n, q!=p, with q^(p-1)=1 mod p^e. For every integer
s>=1 such that n^s<p^e,

    binom(t+s,t) <= p-1.

In particular, for fixed 1/2<alpha<1, all sufficiently large n,
and every p<=n^alpha, at most floor(alpha/(1-alpha)) distinct
prime bases q can occur in an eligible rank-one pair at that n,p.

Proof idea: there are exactly p-1 roots of z^(p-1)=1 modulo p^e.
Every nonzero residue modulo p has a unique lift at each digit:
the derivative (p-1)z^(p-2) is a unit, so the binomial expansion
at the next digit gives a unique linear equation. Products of at
most s of the t distinct eligible primes, with repetition,
remain roots; their values are at most n^s<p^e. By unique
factorization all such monomials (including 1) are distinct.
They therefore occupy distinct residues. The number of exponent
vectors of total weight at most s is binom(t+s,t), proving the bound.

For an eligible p at sufficiently large n, T6.10 implies p>sqrt(n).
T6.11 supplies the full depth e=E_n(p) at each possible base.
Take s=floor(n/(4p)); since E>=n/(2p) and log p>log n/2, we
have s log n<=n log n/(4p)<E log p. If p<=n^alpha, s is at
least n^(1-alpha)/8 eventually. If at least m distinct bases
occur for an integer m>alpha/(1-alpha), their monomials alone
give binom(m+s,m)>=s^m/m!>n^alpha>=p, a contradiction. Taking
the least such integer m proves the stated floor bound.
This counts possible bases, not exponents, and does not establish
existence for any of the bases. The full finite binomial bound
also applies with e reduced to account for exponent lifting,
without invoking Stewart. In particular it is usable as a sieve
bound even before any effective onset has been calculated.

### T6.13 Exact large order-cap census (computed)

Plain statement: for 100<=n<=100000, odd primes p<=n/3, and prime
q<=n with p!=q, the complete condition

    ord_(p^E_n(p))(q) <= n-1

holds only for p=181,q=313,544<=n<=723. The depth there is E=3,
and the order is 543. No smoothness assumption enters the census.

Two distinct exact paths in scripts/arithmetic/moving_prime_order_census.py
produce identical interval lists over 34,220,688 (p,q) pairs
(each pair is considered only when 3p<=100000, q<=100000, q!=p).
The LTE path uses trial division primes, floor-sum Legendre,
w by modular powers, and order modulo p. The direct path uses
sieve primes, the base-p digit-sum formula for depth on blocks
[hp,(h+1)p-1], and orders modulo p^E, not the LTE order formula.
They share a factor-list/order-stripping helper; they are two
computational paths, not independently authored or externally reviewed
programs. Each computed order is checked by the full power identity
and by nonidentity after division by each prime factor.

Coverage: for every p,q, n starts at max(100,3p,q).
The depth is constant on each p-block, increasing across blocks.
Put a=floor(log_p(99999)). If order<=99999, the order divides
B=(p-1)*p^a, since the unit group has order (p-1)p^(E-1).
The LTE path stops once E>w+a, and uses the order formula.
The direct path tests q^B=1 mod p^E (increasing precision to
avoid very large modular powers), then computes the exact order
as a divisor of B. A failure at a depth rules out all later
depths for the global B. The direct path may skip w=1:
for h=floor(n/p)>=3 and p>=5, p^(h-2)>h (base h=3, then
induct), hence p^(E-1)>n-1. For p=3 and n>=100, h>=33,
and the same inequality holds. This preliminary rejection is
a necessary consequence of LTE, not a test of smoothness.
The two budget pass totals differ because the direct path skips
w=1 even when it passes the global budget; only final intervals
are compared. Each interval is intersected with n>=q, n>=3p,
n>=100, n<=100000 and n>=order+1. No maximum r or height other
than the proved necessary length cap is assumed in the later
transfer to smoothness.

Observed LTE budget passes 7,954; direct budget passes 1,500.
Both exact interval lists are [[181,313,3,543,544,723]].
Small-ceiling positive control N=2000 produced the same interval.
At p=181,q=313, q^3=1 mod p^2 but not mod p^3; q^543=1 mod p^3,
and neither q^3 nor q^181 is 1 mod p^3. These exact checks certify
order 543 directly.

### T6.14 Exact small smooth-neighbour census (computed)

Plain statement: at 10<=n<=99 and odd p<=n/3, the complete eligible
rank-one tuples are (n,p,q,r,sigma)=(n,7,19,3,+1) for 21<=n<=27.

Two directions in scripts/arithmetic/moving_prime_order_small.py:
forward enumerates n,p,q,r with the sign-adjusted length cap,
uses exact factorial divisibility to find p^E, a modular filter
and prime stripping. Reverse enumerates q,r,sign within the
global cap at n=99, strips every prime <=99, and tests the
resulting factorization at each n that can contain it, using
Legendre floors. Forward checked 654,679 powers, 38 signed
congruence passes; reverse checked 3,675 powers, 156 smooth
at the ceiling. Complete row lists agree. The genuine exception
is X=19^3+1=6860=2^2*5*7^3, Y=6859=19^3. The condition holds
from n=21 (E_21(7)=3) through 27; at 28 the depth increases.
This refutes extending the large finite exclusion indiscriminately
to every index below 100. It is not a Brown pair.

### T6.15 Finite transfer to all smooth prime-power neighbours

Plain statement: for 10<=n<=100000 and prescribed prime p<=n/3,
the only eligible rank-one configurations are the seven in T6.14
(p=7,q=19,r=3,sigma=+1,n=21,...,27). The case p=2 is excluded
by previously reviewed T6.5. This is a written deduction using
finite certificates, not a new unconditional Brocard search range.

Proof idea: T6.9 reduces every possible odd-p pair at n>=100
to the order cap in T6.13. On its lone interval D=543 is odd.
For sigma=+1, 2r must be a positive even multiple of 543,
so 2r>=1086>723>=n, contradicting the cap. For sigma=-1, r
is a positive multiple of 543 with r<=n-1<=722, so r=543.
By Bang–Zsigmondy, q^543-1 has a prime ell with ord_ell(q)=543,
hence ell=1 mod 543. The only possible ell in [2,723] is 544,
which is composite. Thus neither sign is smooth. Combine with
T6.14 and T6.5. This transfer depends on the reviewed T6.5 and
the stated published primitive-divisor theorem; a fresh referee
has not yet checked the new transfer.

## Reproduction and limits

From the repository root, Python 3 (standard library only):

    python scripts/arithmetic/moving_prime_order_census.py --method lte
    python scripts/arithmetic/moving_prime_order_census.py --method direct
    python scripts/arithmetic/moving_prime_order_small.py

The JSON files are in docs/data/moving-prime-support/. The complete
large calculations returned exit code 0 in separate completed runs;
the first attempted joint run timed out during the direct path's
large-modulus checks. It is not counted as a pass. The final direct
version incrementally raises precision and completed; the LTE path
was unchanged. Both output lists were compared programmatically.
The small script executed both methods, checking equality explicitly.
The three outputs and the final two source files were hashed.

SHA-256:
- moving_prime_order_census.py: c6151a10c34c9c37c814f721b0ecbc9845a763294c7f758a52b9852d504ac6ac
- order_lte.json: 398db0a8d7f969973b371fe9feaea8eb76a1fb084589317e1cbf249952b85754
- order_direct.json: 04a7dae2a74863e42714e006d8dfed37f948f97ab5e37f365be545240ff7815e
- moving_prime_order_small.py: 3dfe93e06a0cbafa9b8e3a3ce74ed27702a85aca4f9b4d61c0e8b016b5b205b9
- order_small.json: dc9bcc5759b90b32cf349f7fb4dfe787bad60ff19a98471a2fe4e9b11ceb0f65

No independent hostile referee was available in this continuation.
The standalone Lean file MovingPrimeOrderDraft.lean isolates the
last composite-prime rejection, but the pinned Lean/Lake toolchain
was absent. It is unbuilt and not added to the generated audit.
The external workspace rules were unavailable. The GitHub API
checkout is read/write but the full project is not locally
materialized; the new SQL records and index projection are checked
at the text level, not by a full repository gate. All prior rows
are preserved and no evidence status of a previously reviewed
claim is altered.

## Next mathematical obstruction

The square-root question from the original T6 closeout now has
a stronger answer: no sequence at sqrt(n) times any fixed
polylogarithmic factor is eligible in rank one. The new lower
barrier is subpolynomial relative to sqrt(n), not a fixed extra
power of n. The gap to the unrestricted Fermat counterfamily
p~n remains. T6.12 limits possible prime bases in each moving
range; a further pointwise or averaged bound on these high
Fermat-quotient depths could strengthen the exclusion.
General fixed rank k>=2 is a separate problem: Stewart applied
to the whole base Y has log Y, not the product of its small
prime-base logarithms; one cannot substitute log n for log Y.
The artificial-rank-inflation technique in Stewart's proof is a
literature lead for that next step, not an asserted general theorem.
These results do not improve the full-product R4.7 restriction
and do not resolve any additional Brown index outright.

## Final continuation

The next step described above is addressed in [T6.16–T6.21](T-moving-prime-rank-padding.md), with an explicit rational rank-padding bound and support growth at the square-root transition. These are written unreviewed deductions and a separate exact diagnostic; no prior proof is promoted.
