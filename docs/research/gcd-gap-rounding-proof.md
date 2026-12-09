# The fixed-degree factorial gap--gcd frontier

**Evidence status:** derived written results J8.3/J8.5/J8.6, accepted in
independent hostile reviews [here](gcd-gap-profile-review.md) and
[here](gcd-gap-lean-referee.md). The formal verification of J8.1/J8.2 is
recorded separately in [the verification report](gcd-gap-verification.md). Every use of abc below means the ordinary integer hypothesis
`Brocard.AbcBound`; no numerical abc constant is assumed. This note is not a Lean
verification claim. The construction and its elementary bounds are unconditional;
the limiting lower bounds and rigidity statements are conditional on abc.

The objective is the complete lower boundary for the logarithmic size of the gap
to a fixed-degree power when its common divisor with the factorial is prescribed
on a logarithmic scale. The endpoint with common-divisor exponent zero contains
J7.4. The whole interval, its uniform realization, and its stability statement are
the subject here. This is a claim of a new extension within this repository, not
a claim of priority in the mathematical literature.

## 1. Definitions and the finite abc inequality (J8.1--J8.2)

Let

\[
 F=n!,\quad X=m^k,\quad D=|X-F|>0,\quad
 g=\gcd(F,X)=\gcd(F,D),\quad H=\max(F,X),\quad
 R_n=\prod_{p\le n}p.
\]

Here all products are over primes. For a positive integer z, define

\[
 r_n(z)=\prod_{p>n,\ p\mid z}p,\qquad
 s_n(z)=\prod_{p>n,\ v_p(z)=1}p,\qquad
 L_n(z)=\prod_{p>n}p^{v_p(z)}.
\]

Empty products are one. Thus r is the radical above n, s keeps only the primes
occurring exactly once, and L keeps all multiplicities above n. The identity
`s_n(z) = 1` is allowed. A logarithmic asymptotic for s does not itself assert
that s is greater than one at every finite index.

Choose 0 < epsilon < 1, write a = 1/(1+epsilon), and enlarge its abc constant
K to be at least one. Dividing the positive equation between F, X, and D by g
produces a coprime abc triple of height H/g. Its primes at most n cost at most
R_n in total. Its remaining primes come from m and D, so

\[
 (H/g)^a\le K^aR_n\,r_n(m)r_n(D).                 \tag{1}
\]

The strict convention in `AbcBound` implies this weak inequality. Since g is
supported on primes at most n, the following exact bounds hold:

\[
 r_n(m)^k\le L_n(m)^k\le X/g,\qquad
 r_n(D)\le L_n(D)\le D/g.                         \tag{2}
\]

Equations (1)--(2) give the useful finite inequality

\[
 D\ge\frac{H^{a-1/k}g^{1-a+1/k}}{K^aR_n}.        \tag{3}
\]

This is the strengthened common-divisor inequality already implicit in J7.1,
and stronger than the displayed E1.2 bound. The present work uses it as a
dependency, not as a new discovery. See
[J7.1--J7.4](../../branches/J-integer-shifts.md) and
[E1.2--E1.4](../../branches/E-geometry.md).

### Uniform consequence

For every eta > 0, there is N_eta such that for every n >= N_eta, every m >= 1,
and every k >= 2,

\[
 D\ge F^{1-1/k-\eta}g^{1/k}.                     \tag{4}
\]

To prove this, choose a > 1/2 with 1-a < eta/2. Since R_n <= 4^n and
log(n!)/n tends to infinity, eventually K^a R_n <= F^{eta/2}. In (3) use
H >= F, a-1/k > 0, and g^{1-a} >= 1. The threshold does not depend on m or k.
The factorial is not a kth power for n >= 2: a prime in (n/2,n] occurs exactly
once, by the factorial prime-valuation argument already used in J1.2.

Consequently, whenever along a fixed-degree sequence

\[
 \frac{\log g}{\log F}\to\gamma,\qquad
 \frac{\log D}{\log F}\to\delta,
\]

one has

\[
 \delta\ge 1-\frac1k+\frac\gamma k.              \tag{5}
\]

There is no near-factorial assumption in this necessary lower bound. The range
0 <= gamma <= 1 follows from g dividing F.

## 2. An unconditional construction at every parameter (J8.3)

Fix an integer k >= 2. For every real gamma in [0,1] define

\[
 h=\prod_{p\le n}p^{\lfloor\gamma v_p(F)/k\rfloor},
 \qquad S=h^k,\qquad T=F/S,\qquad t=\lfloor T^{1/k}\rfloor.
                                                               \tag{6}
\]

Set

\[
 m_-=ht,\qquad m_+=h(t+1),\qquad
 D_-=F-m_-^k,\qquad D_+=m_+^k-F,
 \qquad g_\pm=\gcd(F,m_\pm^k).                  \tag{7}
\]

All these are positive integers when n >= 2. Indeed S divides F; T cannot be a
kth power, since that would make F a kth power. More concretely, a prime
q in (n/2,n] has valuation one in T, because its exponent in h is zero.
Therefore T >= q > n/2, and t >= 1. This also proves strict inequalities on
both sides in (7), including gamma = 1.

The floor errors give the uniform estimate

\[
 0\le\gamma\log F-\log S<k\log R_n\le kn\log4. \tag{8}
\]

Because t differs from T^{1/k} by less than one and T > n/2, for either sign

\[
 \frac{m_\pm^k}{F}\longrightarrow1              \tag{9}
\]

uniformly over gamma in [0,1]. Here k is fixed. This uniformity is not an
assertion for arbitrarily growing k.

The mean value theorem, or the factorization of a difference of powers, gives

\[
 D_-\le k h F^{1-1/k},\qquad
 D_+\le k2^{k-1}hF^{1-1/k}.                     \tag{10}
\]

For the upper side, use T^{1/k}+1 <= 2T^{1/k}. These estimates are deliberately
simple and valid at all n >= 2. In particular S divides g_+ and g_-.

## 3. The lower boundary is attained, uniformly (J8.3)

Assume abc. For each fixed k >= 2 and either sign, construction (6)--(7) satisfies

\[
 \frac{\log g_\pm}{\log F}
     =\gamma+o(1),\qquad
 \frac{\log D_\pm}{\log F}
     =1-\frac1k+\frac\gamma k+o(1),              \tag{11}
\]

where both o(1) errors are uniform over gamma in [0,1]. Consequently (11) also
holds for every sequence gamma_n in [0,1], without assuming that gamma_n
converges.

Here is the full comparison, including the possible extra gcd introduced by
rounding. Write L = log F, alpha = log S/L, beta = log g/L, and delta = log D/L,
and let c_k = k2^{k-1}. Because S divides g, beta >= alpha. Equations (4) and
(10) give, for every fixed eta > 0 and all sufficiently large n,

\[
 1-1/k+\beta/k-\eta\le\delta
 \le1-1/k+\alpha/k+\log(c_k)/L.
\]

Thus

\[
 0\le\beta-\alpha\le k\eta+k\log(c_k)/L,
\]

and delta differs from 1-1/k+alpha/k by at most eta+log(c_k)/L. Equation (8)
makes alpha-gamma tend uniformly to zero. Let eta decrease to zero. This proves
(11); it does not assume that the actual gcd is exactly h^k.

### A finite diagnostic for the extra gcd

Let A = K^a R_n, use the same a as in (3), and put G = g/S. Combining (3) with
(10) and H >= F yields

\[
 G\le\left(c_k A T^{1-a}\right)^{1/(1-a+1/k)}.   \tag{12}
\]

Also G <= T because g <= F. To check the algebra, substitute g = SG into (3)
and divide by S^{1/k}F^{1-1/k}; the remaining power of F/S is T^{-(1-a)}.
This finite bound depends on an unspecified abc constant. It is not a numerical
certificate unless that constant is supplied separately.

## 4. Radical mass and primes occurring once (J8.5)

For the same construction, still under abc and uniformly over gamma in [0,1],

\[
 \begin{aligned}
 \frac{\log r_n(D_\pm)}{\log F}
 &=\frac{\log s_n(D_\pm)}{\log F}
   =(1-\gamma)(1-1/k)+o(1),\\
 \frac{\log r_n(m_\pm)}{\log F}
 &=\frac{\log s_n(m_\pm)}{\log F}
   =(1-\gamma)/k+o(1).
 \end{aligned}                                                    \tag{13}
\]

In (13), the equality signs between the two normalized logarithms mean equality
of the stated asymptotic expressions; the radical and single-occurrence products
need not be exactly equal.

**Proof.** By (2), (9), and (11), the two radical logarithms have upper bounds
(1-gamma)/k+o(1) and (1-gamma)(1-1/k)+o(1), respectively. Equation (1) gives
a lower bound a(1-gamma)+o(1) for their sum, for each fixed a < 1. Let a tend to
one. Since 0 <= 1-gamma <= 1, this argument is uniform in gamma. Each radical
therefore attains its own upper bound.

For every positive integer z, primewise comparison gives the exact inequality

\[
 r_n(z)^2\le L_n(z)s_n(z).                        \tag{14}
\]

At a prime of exponent one both sides have exponent two, and at a prime of
exponent at least two the right side has at least exponent two. In (14) use
L_n(D) <= D/g and L_n(m)^k <= X/g from (2), together with s_n(z) <= r_n(z).
This transfers the sharp radical exponents to s, proving (13).

One can express the residual mass by two positive integer quotients:

\[
 \frac{\log\big((D_\pm/g_\pm)/s_n(D_\pm)\big)}{\log F}\to0,
 \qquad
 \frac{\log\big((m_\pm^k/g_\pm)/s_n(m_\pm)^k\big)}{\log F}\to0. \tag{15}
\]

Both quotients are integers because g has no prime divisor above n. Their
logarithms are nonnegative, and their limits follow directly from (11)--(13).
The errors in (15) are uniform in gamma.

The total radical differs from the radical above n by a factor at most R_n.
Therefore for fixed gamma,

\[
 \frac{\log\operatorname{rad}(D_\pm)}{\log D_\pm}
    \to\frac{(k-1)(1-\gamma)}{k-1+\gamma},\qquad
 \frac{\log\operatorname{rad}(m_\pm)}{\log m_\pm}
    \to1-\gamma.                                \tag{16}
\]

This parametrizes every radical-quality exponent rho in [0,1]: set
gamma = (k-1)(1-rho)/(k-1+rho). The resulting gap exponent is
(k-1)/(k-1+rho). These logarithmic statements do not imply squarefreeness or
powerfulness at any particular finite index.

## 5. The minimum gap under an exact radical budget (J8.6)

Fix k >= 2 and a real number rho with 0 < rho <= 1. On each side separately,
let M_{k,rho,+}(n) and M_{k,rho,-}(n) be the least positive D = |m^k-F| over
positive integer m on that side subject to the exact inequality

\[
 \operatorname{rad}(D)\le D^\rho.                \tag{17}
\]

Under abc the admissible set on each side is nonempty for all sufficiently
large n, and

\[
 \frac{\log M_{k,\rho,\pm}(n)}{\log F}
       \longrightarrow\frac{k-1}{k-1+\rho}.      \tag{18}
\]

This is an optimization theorem with an exact finite constraint. It is stronger
than simply constructing numbers whose radical-quality exponents tend to rho.

**Lower bound.** Let b = a-1/k > 0 and A = K^aR_n. Equations (1)--(2) imply

\[
 H^b\le A g^b r_n(D).
\]

The exact relation g r_n(D) <= D, and 0 < b < 1, give

\[
 H^b\le A D^b r_n(D)^{1-b}
       \le A D^b\operatorname{rad}(D)^{1-b}.
\]

Therefore every admissible D, on either side and without any upper bound on m,
satisfies

\[
 \frac{\log D}{\log F}
 \ge\frac{b-\log(A)/\log F}{b+(1-b)\rho}.        \tag{19}
\]

First let n tend to infinity for fixed a, then let a tend to one. Since
log R_n/log F tends to zero, this proves the lower limit in (18). This direct
finite inequality avoids any compactness or near-factorial assumption about
the minimizing sequence.

**Upper bound and existence.** Choose 0 < rho' < rho and take the rounding
construction with

\[
 \gamma'=\frac{(k-1)(1-\rho')}{k-1+\rho'}.
\]

By (16), its radical-quality logarithm tends to rho', so its gaps eventually
satisfy the strict inequality rad(D) < D^rho. Both signs are available by (7).
Their gap logarithms tend to (k-1)/(k-1+rho'), by (11). Therefore the upper limit
of the minimum is at most this value for every rho' < rho. Let rho' increase
to rho. The same argument covers rho = 1; alternatively every positive D
satisfies rad(D) <= D at that endpoint.

The upper bound and eventual existence in fact have an unconditional proof,
using the exact-gcd boundary construction of J8.4 rather than requiring the
conditional equality in (16). For every gap, since g divides F,

\[
 \operatorname{rad}(D)
 \le\operatorname{rad}(g)\operatorname{rad}(D/g)
 \le R_n D/g.                                    \tag{20}
\]

Apply the unconditional construction in
[gcd-gap-construction.md](gcd-gap-construction.md) with gamma' as above and
delta' = (k-1)/(k-1+rho'). It gives log D/log F tending to delta' and
log g/log F tending to gamma'. Equation (20) then gives an upper limit at
most (delta'-gamma')/delta' = rho' for log rad(D)/log D. Thus the exact budget
with rho holds eventually, and the same limiting upper bound follows. Only
the matching universal lower bound in this optimization theorem requires abc.

The endpoint rho = 0 is excluded. The constraint rad(D) <= 1 forces D = 1,
which (4) excludes for all sufficiently large n. The existence of constructed
gaps with limiting radical-quality zero is consistent with that exclusion:
their radicals need not equal one.

For k = 2 and rho = 1/2, (18) gives gap exponent 2/3. This does not contradict
J7.2, where the minimum *powerful* shift has exponent one. Every powerful
integer satisfies rad(D) <= D^{1/2}, but the converse is false. For example,
2^4 * 3 = 48 has radical 6 <= sqrt(48) and still contains the prime 3 with
exponent one. More generally
enough repetition of small prime factors can offset primes occurring once.

## 6. Stability away from the boundary (J8.5)

Consider any sequence with fixed k, n tending to infinity, X/F tending to one,
log g/log F tending to gamma, and log D/log F tending to delta. Define the
nonnegative logarithmic deficits

\[
 A_n=\frac{\log((X/g)^{1/k}/r_n(m))}{\log F},\qquad
 B_n=\frac{\log((D/g)/r_n(D))}{\log F}.           \tag{21}
\]

The powers in (21) are real; no assertion that (X/g)^{1/k} is an integer is
needed. Combining (1) with (21) gives the exact finite bound

\[
 A_n+B_n\le
 \frac{\log D+(\log X)/k-(1+1/k-a)\log g-a\log H
       +a\log K+\log R_n}{\log F}.              \tag{22}
\]

For each fixed a, the upper limit of the right side is
delta+1/k-(1+1/k-a)gamma-a. Letting a tend to one yields

\[
 \limsup(A_n+B_n)\le
 \sigma:=\delta-(1-1/k+\gamma/k).                \tag{23}
\]

In particular sigma >= 0. Replace r by s in (21) to obtain A'_n, B'_n. Equations
(2) and (14) imply A'_n <= 2A_n and B'_n <= 2B_n pointwise, because for either
capacity C one has r^2 <= C s. Hence

\[
 \limsup(A'_n+B'_n)\le2\sigma.                   \tag{24}
\]

Thus the distance above the gap--gcd boundary bounds the total radical deficit.
On the boundary, both deficits vanish and the individual profiles in (13)
follow. This reasoning applies to every near-factorial sequence attaining the
boundary, not only to the rounding construction.

## 7. Endpoints, restrictions, and what is not proved

- At gamma = 0, h = 1, and the construction gives the nearest kth powers on
  each side. Formula (13) recovers J7.4. The earlier endpoint is a dependency and
  a consistency check, not a separately new claim.
- At gamma = 1, h is the largest kth-power divisor root of F. The gap exponent
  is one although D/F tends to zero. All the large-prime radical exponents in
  (13) are zero; their values may still grow as exp(c n) or otherwise below
  every fixed power of n!. No boundedness, smoothness, or absence of large
  primes follows from a zero exponent.
- Uniformity in gamma allows gamma_n approaching one, but the o(1) error need
  not be small relative to 1-gamma_n. No relative asymptotic for the latter
  scale is asserted.
- The construction has fixed degree. Formula (4) is uniform in the degree, but
  this does not make (9)--(16) uniform in an unbounded sequence of degrees.
- The argument in this note identifies the attainable lower boundary of the
  gap--gcd exponents. The separate J8.4 construction in
  [gcd-gap-construction.md](gcd-gap-construction.md) addresses points above it.
- All exact gcds in the experiments must be calculated. Replacing g by h^k
  without proof would suppress the central issue resolved by (11)--(12).
- Ordinary abc supplies no numerical threshold for these asymptotics. Neither
  a finite scan nor this result classifies the remaining Brocard indices.

## 8. Independent computational implementation (J8.7)

The reference implementation is
[gcd_gap_reference.py](../../scripts/generalized/gcd_gap_reference.py). For
gamma = r/s in lowest terms it uses the exact integer exponent
floor(r v_p(F)/(s k)). It factors each integer 2 through n independently by
trial division, multiplies the factorial iteratively, uses bisection for the
integer kth root, and uses Euclid's algorithm for the actual gcds. Its return
value includes the factorial, h, T, the integer root, and both bases, gaps, and
gcds. It does not import the primary implementation.

This implementation provides reproducibility and checks finite algebra. It
does not test the abc conjecture or prove convergence of the recorded ratios.
