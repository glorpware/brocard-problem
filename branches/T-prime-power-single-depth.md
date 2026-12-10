# Rank-one complement: one prescribed factorial valuation

**Evidence:** T1.24 and T1.26 are independently AI-reviewed written deductions;
T1.25 is a finite computation with two distinct exact methods. See the
[scoped hostile review](../docs/research/side-rank-one-hostile-review.md).
The statement deliberately concerns a single prescribed prime, complementing
T1.6 (which prescribes both 2 and 3). No moving-prime or general-support theorem
is claimed here.

### T1.24 An elementary exponent ceiling and local prime-power bound

Plain statement: an n-smooth neighbour of u^r with 2<=u<=n and n>=4
requires r<n^2; each prime-power part p^v_p(X) is less than n^(2p).

Proof idea: sum the elementary local lifting identities, retaining the
product of the prime parts of r, then compare powers of two.

Let n >= 4, let 2 <= u <= n be an integer, let r >= 1, and assume
X = u^r + delta > 0 is n-smooth, where delta is either -1 or +1. Then

    r < n^2.

This is an auxiliary ceiling, not an assertion that n^2 is optimal. It avoids
any use of the primitive-divisor theorem. The base need not be prime.

Proof. For a prime q dividing X, q does not divide u and X divides u^(2r)-1.
For odd q, put d = ord_q(u). If q divides X then d divides 2r. Lifting the
exponent, and using d | q-1, gives

    v_q(X) <= v_q(u^(2r)-1)
            = v_q(u^(2(q-1))-1) + v_q(r).

For q=2, u is odd and the same equality for the larger expression follows
by applying LTE to u^2, which is 1 modulo 8. Hence for every q dividing X,

    q^v_q(X) < u^(2(q-1)) q^v_q(r).

If X=1 then u=2,r=1, and the conclusion is immediate. Otherwise multiplying
over q|X, and writing S_n=sum_(q<=n, q prime)(q-1), gives

    X < u^(2 S_n) prod_(q|X) q^v_q(r) <= u^(2 S_n) r.

The product of the q-parts of r is at most r; counting r separately at every
prime would introduce an unnecessary loss. Since X >= u^r-1 >= u^r/2,

    u^(r-2 S_n) < 2 r.                                 (1)

Suppose r>=n^2. The exponent r-2S_n is then positive, because
2S_n <= 2 sum_(j=2)^n (j-1) = n(n-1). The ratio
2^(r-2S_n)/r increases with the integer r>=2, since the ratio of its
successive values is 2r/(r+1)>1. Thus it suffices to check

    2^(n^2-2 S_n) > 2 n^2.

For n>=8 the left side is at least 2^n. The inequality 2^n>2n^2 holds
at 8 and propagates by increments of one, since
((n+1)/n)^2 <= (9/8)^2 < 2. At n=4,5,6,7 the exact values of
2S_n are 6,14,14,26, so the remaining four comparisons are

    2^10 > 32, 2^11 > 50, 2^22 > 72, 2^23 > 98.

Replacing u by 2 in (1) is legitimate in this contradiction regime, where
r-2S_n>0. The displayed comparisons contradict (1) and prove r<n^2.
This argument uses only integer inequalities and LTE.

#### One local valuation bounds the index

Under the same assumptions, if p is a prime dividing X then

    p^v_p(X) < u^(2(p-1)) p^v_p(r) <= u^(2(p-1)) r
              < n^(2p).                              (2)

Prescribing v_p(X) >= v_p(n!/4), with n>=4, therefore requires

    p^v_p(n!/4) < n^(2p).

Exact endpoint blocks prove that this is impossible at all n>=N_p, where

| p | N_p | Required exponents throughout N_p,...,N_p+p-1 |
|---|---:|---:|
| 2 | 24 | 20 |
| 3 | 48 | 22 |
| 5 | 125 | 31 |

For each endpoint in a block the script compares the two integers in (2).
The endpoint inequalities propagate in increments of p: the factorial
valuation increases by at least one, whereas ((n+p)/n)^(2p) decreases in n
and is already less than p at N_p. The exact positive propagation margins
p*N_p^(2p) - (N_p+p)^(2p) are, respectively,

    206576
    19095483591
    3278027954587392578125.

The hypothesis p | X is automatic here for n>=N_p. If p>n or the prescribed
valuation is zero at a small n, the finite enumeration below does not invoke
(2) and handles it directly.

### T1.25 Complete finite classification for a prime-power member

Plain statement: the finite domains below have exactly 27,16,43
accepted tuples respectively.

Proof idea: two complete integer computations use different pruning,
prime generation, target construction, and smoothness tests.

Now require u=q to be prime. For each p=2,3,5 enumerate 4<=n<N_p,
each prime q<=n, each exponent 1<=r<n^2 and each delta in {-1,1}.
Keep exactly the tuples with X=q^r+delta n-smooth and
p^v_p(n!/4) | X. The lemma and the endpoint blocks prove that these finite
domains cover every possibility; finite computation only handles these
remaining bounded domains.

The primary method uses a sieve, Legendre's formula, an LTE-derived necessary
step for r, and prime-by-prime removal from X. For odd p, if d=ord_p(q) and
t=v_p(q^d-1), the necessary step is

    (d/gcd(d,2)) p^max(0,v_p(n!/4)-t).

For p=2 it is 2^max(0,v_2(n!/4)-v_2(q^2-1)). These filters concern
X | q^(2r)-1 and are necessary, not sufficient. The actual sign and required
valuation are checked on X. When the target is zero the step is one; when
q=p and the target is positive no candidate is possible.

The reference method computes the factorial itself, generates primes by
trial division, and visits *every* exponent via the recurrence
q^(r+1) = q*q^r modulo p^v_p(n!/4). A candidate's smoothness is decided by
repeated gcd removal with the primorial. It does not use LTE to prune the
domain or factor X prime by prime. Repeated gcd termination at 1 is
equivalent to all prime divisors belonging to that primorial.

Both complete methods returned the same tuple lists and the following sharp
index sets (run with `--method both`, exit status 0):

| Prescribed p | Admissible n | Number of (n,q,r,delta) tuples |
|---|---|---:|
| 2 | 4,5,6,7,8,9 | 27 |
| 3 | 4,5,6,7,8 | 16 |
| 5 | 4,5,6,7,8,9,10,11,12,13,14 | 43 |

Sharp endpoint witnesses are Y=7^4, X=2400 at n=9 for p=2;
Y=5^3, X=126 at n=8 for p=3; and Y=7^2, X=50 at n=14 for p=5.
The full tuple lists preserve all smaller witnesses, signs and exponents.

The primary method tested 629,264,1455 exponents in the three respective
domains. The full reference recurrence tested 30219,412216,15762262 exponents.
The source SHA-256 for this run is
`c72074b401351c90eb05d8556fc290f6af5a7c748028bb3c1f938969bd1a0a52`;
the JSON output SHA-256 is
`316b993729a9cd482fbb80738790997ed33410659c051712010091f2bc4a3908`.
The complete report is [the committed JSON](../docs/data/sparse-support-rank-one.json).
Reproduce it with:

```sh
python3 scripts/arithmetic/sparse_support_rank_one.py --method both
```

### T1.26 Sharp global one-depth classification

Plain statement: for n>=4 and p in {2,3,5}, positive consecutive
n-smooth X,Y with Y a prime power and v_p(X)>=v_p(n!/4) exist
exactly for n=4,...,9 when p=2; n=4,...,8 when p=3; and
n=4,...,14 when p=5.

Proof idea: T1.24 and the exact endpoint blocks exclude every index
above the finite domains of T1.25. The complete tuple lists prove
existence or nonexistence at every remaining index. Thus the infinite
claim uses both a written tail proof and a finite exact census. The
three endpoint witnesses show that each upper endpoint is sharp.

#### Factorial equation scope and limitations

For a Brocard solution with n>=4, the normalized adjacent factors are
(m-1)/2 and (m+1)/2 and their product is n!/4. Each p-power lies entirely
in one member. The result excludes a prime-power opposite member beyond
the displayed single-prime thresholds; it does not assert that a listed
smooth pair has product n!/4. In particular the p=2 survivor at n=9 is
only a survivor of that one-valuation relaxation and is not a new Brocard
solution. The established two-depth T1.6 conclusion remains stronger when
both factorial depths are available together. The utility here is a sharp
one-depth result and an elementary treatment of the rank-one exception in
support-growth arguments.

Neither the written argument nor the finite computation is Lean-verified.
An independent hostile AI referee checked the LTE equality, the exponent
bound, the endpoint propagation, and the completeness of both finite scans;
the referee also reran both methods and reproduced the complete output hash.
