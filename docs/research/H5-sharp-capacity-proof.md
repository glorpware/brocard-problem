# Sharp exponent-layer capacity: explicit bounds and a matching converse

Date: 2026-12-10. Branch: `research/side-exponent-capacity-sharpness`.
Authored proof manuscript; evidence status is recorded in the branch note and
claims database. AI-authored; no human review or Lean verification is claimed.

The first theorem strengthens the unregistered ELC3 draft in
[the earlier capacity note](H-exponent-capacity-extension.md). That draft already
identified whole-block layer capacity and the asymptotic leading constants.
The new explicit constants are 0.924 and 0.462. The new converse attains the
leading constants with coprime whole-block factors whose ratio tends to one,
and permits an explicit nonconsecutive choice. These are separate contributions.

All mathematics here is unconditional. It uses published prime estimates,
exact finite arithmetic, and elementary deductions; no abc, GRH, or December
announcement hypothesis enters. The restricted classification also uses the
published search P2.1 through 10^9; that historical search is not rerun here.

## Part I. Explicit exponent restrictions

## Statement and inputs

Suppose n!+1=m^2 with n>=10^9, and let d_o,d_e be the odd and even
members of {(m-1)/2,(m+1)/2}. For an integer d>=1 define
K_odd(d)=max{v_p(d): p odd prime dividing d}, with the empty maximum zero.
The conclusion is

    K_odd(d_o) > (231/250) sqrt(n) = .924 sqrt(n),
    K_odd(d_e) > (231/500) sqrt(n) = .462 sqrt(n).

The two independent finite certificates establish

    S(y):=sum_{p<=y} log(p)/(p-1) >= log(y)-2891/5000
    for every real 34000<=y<=3600000.                 (F)

Section 1 extends this inequality to every y>=34000. Sections 2–4 give
the uniform factorial deduction, with exact rational margins. Thus this
is not a scan of n>=10^9.

Primary inputs inspected in the source text:

1. Broadbent–Kadiri–Lumley–Ng–Wilk, *Sharper bounds for the Chebyshev
   function theta(x)*, arXiv:2002.11068v2 (27 January 2021),
   <https://arxiv.org/pdf/2002.11068>:
   - Corollary 2.1, PDF page 4: theta(x)<=(1+1.93378e-8)x for x>=0.
   - Corollary 11.1, (3.38), PDF page 16:
     theta(x)<x(1+.024334/log^3 x) for x>1.
   - Corollary 11.2, (3.39), table on PDF page 16:
     |theta(x)-x|<.2x/log^2 x for x>=3594641.
   These are unconditional published estimates. The proof does not use
   the separate lower bound in Corollary 11.1 at 19035709163.
2. Pierre Dusart, *Estimates of some functions over primes without R.H.*, 
   arXiv:1002.0442v1, <https://arxiv.org/pdf/1002.0442>, Theorem 6.11 and
   its proof, PDF pages 10–11. Its displayed identity is

       sum_{p<=y} log p/p
       = log y + E + (theta(y)-y)/y
         - integral_y^infinity (theta(t)-t)/t^2 dt,
       E = -gamma-sum_p log p/[p(p-1)].

   The identity is credited there to Rosser–Schoenfeld (1962), equation
   (4.21). Here it is an inspected primary author statement, not an
   uninspected bibliographic lead. Adding the finite correction
   sum_{p<=y} log p/[p(p-1)] gives the exact formula below.

## 1. Uniform weighted-prime lower bound

Write E_theta(t)=theta(t)-t. The identity just quoted yields

    S(y) = log y-gamma + E_theta(y)/y
           - integral_y^infinity E_theta(t)/t^2 dt
           - sum_{p>y} log p/[p(p-1)].                 (1)

For y>=3600000, the two one-sided theta estimates imply

    E_theta(y)/y > -.2/log^2 y,
    integral_y^infinity E_theta(t)/t^2 dt
      < .024334 integral_y^infinity dt/[t log^3 t]
      = .012167/log^2 y.

Only an upper bound is needed for the integral, because it is subtracted.
Applying a two-sided .2/log^2 error to that integral would waste the
essential strength of the argument.

The positive prime tail is bounded without another prime estimate.
Let M=floor(y). Summation by parts gives

    sum_{j=M+1}^infinity log j/[j(j-1)]
      = log(M+1)/M + sum_{j=M+1}^infinity log(1+1/j)/j
      <= [log(M+1)+1]/M
      <= [log y+2]/(y-1).

The middle inequality uses log(1+1/j)<=1/j and
sum_{j=M+1}^infinity 1/j^2 <=1/M. The last uses M>=y-1,
M+1<=y+1 and log(y+1)<=log y+1 for y>=1. The prime tail
is at most this integer tail. Therefore

    S(y) > log y-gamma-.212167/log^2 y
                    -(log y+2)/(y-1).                (2)

Both positive error functions decrease for y>=3600000. Indeed
the derivative of (log y+2)/(y-1) has numerator
1-1/y-log y-2<0. Exact rational logarithm bounds give

    15.09 < log(3600000) < 15.1,
    .212167/(15.09)^2 +17.1/3599999 < .000937.

Also gamma<.57722. This last numerical fact is certified entirely
elementarily: gamma< H_200000-log(200000), and directed integer
harmonic summation plus rational logarithm intervals give

    H_200000-log(200000)<.577218166<.57722.

Consequently the total subtracted constant in (2) is less than
.57722+.000937=.578157<.5782=2891/5000. Together with (F),

    S(y) >= log y-.5782 for every real y>=34000.      (3)

To certify (F) for real y it suffices to check the endpoint y=34000,
the left limits at every prime in the interval, and y=3600000:
S is constant between successive primes while log y increases.
The jump at a prime is positive. A check only at primes *after*
adding that prime would not suffice.

## 2. Whole blocks and a lower bound for excluded mass

Put F=n!, N=F/4, and a=(m-1)/2. Then a(a+1)=N and gcd(a,a+1)=1.
Every odd prime p dividing a normalized neighbor has its entire
factorial exponent e_p=v_p(F) there. The even normalized neighbor
has the complete normalized 2-block 2^(e_2-2).

Write delta=0 for the odd neighbor and delta=1 for the even one, and
let c=(231/250)2^(-delta). Suppose for contradiction K_odd(d)<=c sqrt(n).
Set k=floor(c sqrt(n)) and y=n/(k+1). If an odd prime p<=y divided d,
then e_p>=floor(n/p)>=k+1, contradicting that cap. Hence no odd
prime at most y divides d.

Let B(y)=sum_{p<=y}e_p log p, including p=2. The selected odd-prime
blocks are a subset of the blocks with p>y. Since e_2<=n, one has

    log d <= log F-B(y)+delta*n log2.                 (4)

For delta=1 this deliberately replaces the exact addition
(e_2-2)log2 by the larger n log2. For delta=0 no 2-block is added.
There is no claim that these upper capacities can all be attained
by a consecutive factor.

By Legendre's digit-sum formula,

    e_p = [n-s_p(n)]/(p-1)
        >= n/(p-1)-log n/log p-1.

Indeed n has floor(log_p n)+1 base-p digits, each at most p-1.
Multiplying by log p and summing gives

    B(y)/n >= S(y)-[pi(y)log n+theta(y)]/n.           (5)

Let E(n,y) denote the bracketed error divided by n. An elementary
prime count suffices: apart from 2 and 3, primes are congruent to
1 or 5 modulo 6, so pi(y)<=y/3+2. Corollary 2.1 also implies
theta(y)<=U y with U=1.00000002. Thus

    E(n,y) <= [(log n)/3+U] y/n + 2 log n/n.         (6)

No external bound for pi is used.

## 3. Every real cutoff and error is controlled uniformly

Since n>=10^9, sqrt(n)>31600. Also c<=.924, so

    k+1 <= c sqrt(n)+1
        <= (.924+1/31600)sqrt(n)<.925 sqrt(n).

Consequently y>sqrt(n)/.925>31600/.925>34000, in the domain
of (3). In the other direction k+1>c sqrt(n), even when
c sqrt(n) is an integer, so y<sqrt(n)/c. Both directions matter.

For t=(log n)/2, log(1+u)<=u gives

    log y >= t-log c-1/[c sqrt(n)].                  (7)

Combining (3), (4), (5), and (7), with
log c+delta log2=log(.924), yields

    log d/n
       <= log F/n - t + log(.924)+.5782
          + E(n,y)+1/[c sqrt(n)].                    (8)

Every normalized neighbor satisfies

    log d >= (log F)/2-(3/2)log2,                    (9)

because a+1<=2a and F=4a(a+1)<=8a^2. Meanwhile an integral
comparison gives

    log F <= n log n-n+log n+1.                      (10)

In (6), y/n<1/[c sqrt(n)], and c>=.462. Both
((log n)/3+U)/sqrt(n) and log n/n decrease throughout n>=10^9.
Since log(10^9)<21 and sqrt(10^9)>31600, exact rational comparison
gives the uniform bound

    E(n,y)+1/[c sqrt(n)]
      < (8.00000002+1)/(.462*31600)+42/10^9
      < .000617.                                   (11)

The remaining factorial-size and normalized-height error is

    (log n+1)/(2n)+(3 log2)/(2n)
      < (log n+4)/(2n)
      <= [log(10^9)+4]/(2*10^9)
      <25/(2*10^9)<.00000002.                       (12)

All these estimates are uniform and use no rounding of sqrt(n).

## 4. The contradiction and strict integer conclusion

Inequalities (8) and (9) force

    0 <= log(.924)+.5782-.5
         + E(n,y)+1/[c sqrt(n)]
         +(log n+1+3 log2)/(2n).

But exact rational logarithm intervals certify

    .5-log(.924)-.5782 > .000843.

By (11) and (12), the displayed right side is less than

    -.000843+.000617+.00000002=-.00022598<0.

This contradiction excludes K_odd(d)<=c sqrt(n), including its
floor boundary, and proves the two strict bounds in the statement.
Using the less-rounded rational majorants, the independently certified
positive contradiction margin is greater than .000226680703623.


## Part II. Restricted classifications and scope

For every hypothetical solution at n>=10^9, the odd normalized neighbor has
an odd prime exponent at least 29220, and the even normalized neighbor has
an odd prime exponent at least 14610. The integer endpoints follow from

    29219^2 = 853749961 < (231/250)^2*10^9 = 853776000,
    14609^2 = 213422881 < (231/500)^2*10^9 = 213444000.

The normalized even neighbor also has v_2=v_2(n!)-2>=floor(n/2)-2>29220.
Unnormalizing multiplies both neighbors by 2 and preserves their odd exponents.
Thus each of m-1,m+1,(m-1)/2,(m+1)/2 has a prime exponent at least 29220.
The odd part of each has an odd prime exponent at least 14610.

An integer is k-free when every prime exponent is less than k. Combining the
tail just proved with P2.1, and checking the known pairs, gives:

- If either m-1 or m+1, or either normalized neighbor, is 29220-free,
  the positive solutions are exactly (4,5),(5,11),(7,71).
- If the odd part of either neighbor is 14610-free, the same list is complete.

The conditions hold for all three known pairs. They allow arbitrary prime
support but impose a restriction on exponents. They do not classify unrestricted
solutions, establish unconditional finiteness, or extend a search range.

The published comparison is Naciri (2025), Theorem 1(i), for 7-free neighbors;
main H5.7 has the reviewed 10-free version. The unregistered preceding ELC2
argument proposed 28901-free; it is acknowledged as prior work. No publication
priority claim is made for the new constants or general method.

## Part III. Exact leading constants for balanced whole-block factors

## 1. Definitions and the exact capacity

For n >= 4 put N=n!/4. Its complete prime-power blocks are

    b_p = p^{v_p(N)}.

For odd p write e_p=v_p(n!)=v_p(N). Set

    c_* = exp(1/2 - gamma),
    c_epsilon = c_* / 2^epsilon,  epsilon in {0,1},
    B_epsilon(n,k) = b_2^epsilon * product_{p odd, e_p <= k} b_p.

Here epsilon=0 prescribes an odd selected factor, and epsilon=1 prescribes an
even selected factor containing the complete 2-block. Every selected factor u
is required to be a unitary divisor: u divides N and gcd(u,N/u)=1. Define
K_odd(u)=max_{p odd,p|u} v_p(u), with maximum zero for an empty set.

For such a u of the prescribed parity, the implication

    K_odd(u) <= k  ==>  u <= B_epsilon(n,k)

is exact. It uses indivisibility of complete prime-power blocks. The two parity
cases below are separate constructions, not a simultaneous cap on both factors
of one split. In every split the 3-block must belong to one of the factors.

## 2. A uniform enough tail asymptotic, without summing PNT errors

Fix 0<c<1 and let k=floor(c sqrt(n)), y=n/(k+1). For sufficiently large n,
y>sqrt(n). For odd primes p:

    e_p <= k  iff  p>y.

Indeed p<=y forces floor(n/p)>=k+1. For p>y, p^2>n and
e_p=floor(n/p)<=k. This respects the strict endpoint p>y, including when y
is an integer prime. The prime 2 lies below y and is handled separately.

Define the logarithmic complete-block prefix

    S(n,y) = sum_{p<=y} v_p(N) log p.

For A=floor(log n/log p), Legendre's formula gives

    0 <= n/(p-1)-v_p(n!) < A+2.

After multiplication by log p, the error is at most 3 log n for p<=n.
Consequently

    S(n,y) = n sum_{p<=y} log p/(p-1)
             + O(pi(y) log n) - 2 log 2.

Since y~sqrt(n)/c, the prime number theorem makes the displayed error
O(sqrt(n))=o(n). Applying the weighted-prime sum only ONCE at y yields

    S(n,y) = n(log y-gamma)+o(n)
           = n(0.5 log n-log c-gamma)+o(n).

No estimate is obtained by naively summing k separate o(n/j) errors.
Stirling gives log N=n log n-n+o(n). Finally

    log b_2 = (n-s_2(n)-2) log 2 = n log 2+O(log n),

so, for each fixed c in (0,1),

    log B_epsilon(n,floor(c sqrt(n))) - 0.5 log N
        = n log(c/c_epsilon) + o(n).                       (1)

All limits concern n through all sufficiently large integers. Epsilon has only
two values, so no problematic moving parameter is hidden in this statement.

## 3. Necessity below the threshold and attainment at the threshold

Let 0<c<c_epsilon. Every eligible u with K_odd(u)<=c sqrt(n) satisfies

    log(u/sqrt(N)) <= n log(c/c_epsilon)+o(n).

The right side is negative by a fixed multiple of n. Thus no sequence of such
factors can have log(u/sqrt(N))=o(n), much less u/sqrt(N)->1. This is the exact
capacity obstruction; applying it to consecutive normalized Brocard factors
recovers the leading necessary constants.

At c=c_epsilon, take every permitted block:

    u=B_epsilon(n,floor(c_epsilon sqrt(n))),  v=N/u.

This is a unitary split of the prescribed parity and has

    K_odd(u)<=c_epsilon sqrt(n),
    log(u/sqrt(N))=o(n),  log(v/sqrt(N))=o(n).

This critical construction alone does NOT give u/v->1. An o(n) logarithmic
error can still correspond to a very large multiplicative discrepancy.

## 4. A simple supercritical construction with a polynomial balance factor

For any c>c_epsilon choose c' with

    c_epsilon < c' < min(c,1),
    delta=log(c'/c_epsilon) in (0,1/4).

This is always possible, since c_epsilon<1. Let k=floor(c' sqrt(n)). The
logarithmic mass of terminal primes n/2<p<=n is

    theta(n)-theta(n/2) = n/2+o(n).

Their exponents are exactly one. Include the forced 2-block if epsilon=1 and
all permitted NONterminal odd blocks. The resulting bulk has logarithm

    0.5 log N + (delta-1/2)n+o(n),

which is below the target. The complete permitted mass is above the target by
delta n+o(n). Add terminal primes until the product first reaches sqrt(N).
Because every added prime is at most n, the resulting unitary divisor satisfies

    sqrt(N) <= u < n sqrt(N),
    sqrt(N)/n < v <= sqrt(N),
    K_odd(u) <= c sqrt(n).

Thus even a simple greedy method gives a polynomial balance factor, stronger
than exp(o(n)). This is still far weaker than a unit difference.

## 5. Dense products of terminal primes

The following elementary lemma, combined with PNT, improves the construction
to relative balance tending to one.

Let p_1<...<p_m be the primes in (n/2,n], and put

    Gamma_n = max_{1<=j<m} p_{j+1}/p_j.

PNT implies Gamma_n->1. To see the required uniformity, fix eta>0. PNT implies
that (x,(1+eta)x] contains a prime for every sufficiently large real x. Apply
this at each p_j>=n/2, then let eta decrease. No quantitative short-interval
theorem is needed.

Let T=T_n be positive and suppose

    10(log n)^2 <= T = o(n).

Choose the least r such that the product of the r largest terminal primes has
logarithm at least T. Denote the logarithms of the smallest/largest r-prime
products by L_r,U_r. Since every terminal prime lies between n/2 and n,

    T/log n <= r <= T/log(n/2)+1.

Hence r>=10 log n, and r=o(n/log n). PNT therefore guarantees that the first r
terminal primes are at most 2n/3 and the last r are at least 5n/6. Consequently

    U_{r-1}-L_r
      >= (r-1) log(5n/6)-r log(2n/3)
       = r log(5/4)-log(5n/6) > 0

for large n. By the minimal choice of r,

    L_r < U_{r-1} < T <= U_r.                              (2)

There is a monotone path from the smallest r-element index subset to the largest
one, incrementing one index at a time while preserving strict ordering. For
example, move the last index to m, then the next-to-last to m-1, and so on.
Each elementary move changes the product by p_{j+1}/p_j<=Gamma_n. This path
starts below exp(T) and ends above it by (2). The adjacent products Q_-,Q_+
straddling the target therefore satisfy

    Q_- <= exp(T) <= Q_+,
    Q_+/Q_- <= Gamma_n.                                   (3)

The products are squarefree products of terminal primes. The argument does not
enumerate all 2^m subsets. One can follow at most r phases of the path and use
binary search in its crossing phase; see the exact algorithm below.

The same proof also handles T=delta n+o(n) for a fixed sufficiently small
delta>0 (for example delta<1/12): then r~delta n/log n, still fewer than the
primes available in each of (n/2,2n/3] and [5n/6,n].

## 6. Relative balance at the optimal leading constant

It is possible to obtain the leading threshold itself, with an o(sqrt(n))
allowance in the exponent cap, by an explicit capacity scan.

Let L_n=ceil(log_2 n), R_n=n^(10 L_n), and choose k_n as the smallest positive
integer for which

    B_epsilon(n,k_n) >= sqrt(N) R_n.                       (4)

The test is exact: B_epsilon(n,k)^2 >= N*n^(20 L_n).
Existence holds for all sufficiently large n. Indeed fix
c_epsilon<c<1; equation (1) supplies a positive linear surplus, while
log R_n=O((log n)^2)=o(n).

Equation (1), applied at each fixed c below and above c_epsilon, also proves

    k_n/sqrt(n) -> c_epsilon.                             (5)

This sandwich argument uses only fixed-c asymptotics; it does not substitute a
moving c into an unproved uniform error estimate.

Set B=B_epsilon(n,k_n) and T=log B-0.5 log N. By minimality in (4),

    log R_n <= T < log R_n
          + log(B_epsilon(n,k_n)/B_epsilon(n,k_n-1)).

For large n, (5) ensures k_n+1<sqrt(n). Increasing the depth cutoff from k-1
to k adds exactly the odd primes in

    n/(k+1) < p <= n/k,

each with exponent k. The length of this interval is n/(k(k+1))=O(1) for
k=k_n~c_epsilon sqrt(n). Thus only O(1) integers, hence O(1) primes, enter
the capacity; their combined logarithmic weight is O(sqrt(n) log n).
It follows that

    10(log n)^2 <= T = O(sqrt(n) log n) = o(n).             (6)

The lower inequality follows from L_n>=log n/log 2 and log 2<1.
Apply the terminal-product lemma to T and let Q_-,Q_+ be as in (3). All terminal
primes are in B, because their exponents equal one and k_n>1. Define

    u_- = B/Q_-,   v_- = N/u_-,
    u_+ = B/Q_+,   v_+ = N/u_+.

These are integer unitary splits; they retain the prescribed 2-block allocation.
The subscript refers to the removed product, so their orientation is

    1 <= u_-/sqrt(N) <= Gamma_n,
    Gamma_n^{-1} <= u_+/sqrt(N) <= 1.

Consequently u_-/v_- and v_+/u_+ are at most Gamma_n^2 and tend to one.
Both lower-side and upper-side versions are available for each prescribed
parity, in separate splits. In particular

    u/sqrt(N) -> 1,  v/sqrt(N) -> 1.

Every odd block of exponent greater than one that was included in B is retained.
The cutoff k_n is an actual jump of B by its minimality, so at least one prime
has exponent exactly k_n; it is not a terminal prime. Hence, for large n,

    K_odd(u_-) = K_odd(u_+) = k_n,
    K_odd(u_+)/sqrt(n) -> c_epsilon,
    K_odd(u_-)/sqrt(n) -> c_epsilon.                       (7)

This is the sharp leading-constant converse. It is stronger than merely saying
that every fixed supercritical constant allows exp(o(n)) balance.

## 7. Exact algorithm for the terminal-product step

No logarithms are needed to implement the balancing step once N,B and the
ordered terminal primes are available. Put Z=B^2.

1. Multiply largest terminal primes one at a time; stop at the first r for which
   Q_max^2*N >= Z. For sufficiently large n the lemma ensures this r exists.
2. Start with Q=product of the first r terminal primes and indices (1,...,r).
   Check Q^2*N<=Z. For the asymptotic construction this follows from (2);
   a finite program must explicitly report failure if it does not hold.
3. Process coordinates from r down to 1. Coordinate j has upper limit m-r+j.
   The later coordinates are already at their upper limits. Temporarily compute
   the product obtained by moving coordinate j to its upper limit.
4. If that product still has Q^2*N<=Z, accept the move and continue. Otherwise,
   binary-search the first index at which Q^2*N>=Z. The two consecutive indices
   at this crossing provide Q_-,Q_+ and their exact adjacent-prime ratio.
5. Set u=B/Q and v=N/u, with exact division. Verify uv=N, gcd(u,v)=1, the parity,
   all odd exponents, and the integer inequalities proving the Gamma_n bound.

There are O(r) phases and O(log m) evaluations in the one crossing phase,
in addition to constructing the initial products. The arithmetic operates on
large integers but does not search the exponential set of prime subsets.

For a finite implementation that uses the exact reservation (4), some small n
may have no capacity crossing at all or may fail the overlap condition. Those
are reported finite boundary cases, not counterexamples to an eventual theorem.
No numerical onset is extracted in this note.

## 8. Scope and limitations

The exact leading constants c_*=exp(1/2-gamma) for the odd side and c_*/2 for
the even side are therefore optimal for a method using complete-block capacity
and even asymptotically exact relative size balance alone. The constructions
carry every factorial prime power wholly on one side and retain coprimality.

The construction does not impose consecutivity. A factor ratio tending to one gives
|u-v|=o(sqrt(N)), whereas Brocard requires |u-v|=1. Since sqrt(N) grows on a
factorial scale, this is an enormous unresolved gap. The construction is not a
family of hypothetical solutions, and cannot be cited as a counterexample to
any theorem that uses the unit-gap condition in an essential way.

The result says more than a weak bound on arbitrary divisors, and less than a
barrier to all arithmetic methods: character restrictions, exact residues,
Pell compatibility, or a direct use of the unit gap can reject these factors.
Both parity versions remain distinct. The full 3-block precludes imposing both
sqrt-scale caps on the two sides simultaneously.


### Choosing a nonconsecutive split explicitly

The two straddling products give two selected factors of the SAME prescribed
parity, one strictly below and one strictly above sqrt(N). The inequalities are
strict because N=n!/4 is nonsquare for n>=4: a prime in (n/2,n] supplied by
Bertrand has exponent one and is odd. Each factor pair has one even and one odd
member. Hence the two same-parity selections give different unordered factor
pairs, rather than swapping the members of one pair. A positive integer N has
at most one consecutive unordered factor pair, since x(x+1) is strictly
increasing for positive x. At least one of the two constructions therefore has
|u-v|>1. Choose it by an exact integer comparison. This preserves relative
balance and K_odd(u)=k_n, and makes the capacity converse an explicit family
of nonconsecutive near-balanced factorizations for every sufficiently large n.

The optional assertion that a prescribed parity can lie on either side of the
square root applies before selecting the nonconsecutive pair; the nonconsecutive
selection does not assert a prescribed size orientation.
