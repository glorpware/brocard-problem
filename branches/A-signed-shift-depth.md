# A10 — Arbitrary-depth local calculus and the quadratic special-shift frontier

Continuation of [A10.51–59](A-signed-square-windows.md), 2026-12-10, based on
8851218ff70263f0a51377f128e923369e724d71. This note distinguishes integer
solutions, p-adic roots, finite congruences, and densities. No novelty or
priority claim is made. The written deductions below have been self-checked
but not independently refereed in this continuation: they retain heuristic
registry status. The two exact computations are registered separately.
The algebraic Lean source is an unbuilt draft. The only conjectural inputs
are B3.15 in A10.68–69 and ordinary integer abc in A10.71.

Set \(T=n!+1\), \(F_{n,c}(w)=(w^2-c)^2-T\). A supported modulus has all prime
divisors at most \(n\), without a bound on their exponents. Throughout the
local results \(n\ge8\). Write \(v_p\) for the normalized prime valuation,
and say a shift passes locally if every supported modulus admits a root.
Such roots may be different for different moduli.

### A10.60 Exact first failing exponent at every supported prime

**Plain statement:** For every integer c and prime p <= n, the following
rules determine the first exponent k >= 1 at which F has no root modulo
p^k, or determine that all powers pass. Put H=c^2-T.

At odd p use \(\chi_p\), the Legendre symbol including zero.

- If either \(\chi_p(c-1)\) or \(\chi_p(c+1)\) equals +1, all powers pass.
- If both are -1, the first failure is k=1.
- Otherwise exactly one is zero and the other is -1. If H=0 all powers
  pass. If H is nonzero let h=v_p(H), U=H/p^h. All powers pass exactly
  when h is even and \(\chi_p(2cU)=1\). Otherwise the first failure is k=h+1.

At p=2, if c is even, all powers pass exactly for c=0 or 2 modulo 8,
and the other two even classes first fail at k=4. If c is odd and H=0,
all pass. Otherwise let h=v_2(H), s=-1 for c=1 modulo 4 and s=+1 for
c=3 modulo 4. Set \(U\equiv (H/2^h)(c-s)/2\pmod8\) (the second factor
is the integer (c-s)/2). Then h>=3 and the first failure is

| Condition | First failing k |
| --- | ---: |
| h even | h+1 |
| h odd, U=3 or 7 mod 8 | h+2 |
| h odd, U=5 mod 8 | h+3 |
| h odd, U=1 mod 8 | all pass |

**Proof idea:** Take the p-adic root r of T near +1, factor F, and inspect
the two possible square targets c+r and c-r. Only a singular target needs
valuation information. The norm H supplies it without computing r.

**Proof.** For odd p, T=1 mod p, and simple Hensel lifting gives the two
roots r and -r in Z_p with r=1 mod p. For p=2, v_2(n!)>=7; the unit-square
criterion gives a root r=1 mod 4, necessarily with
\(v_2(r-1)=v_2(n!)-1\ge6\), since v_2(r+1)=1.
For either p,
\[
F=(w^2-(c+r))(w^2-(c-r)),\qquad H=(c+r)(c-r).
\]
The two roots of T are the only roots in the integral domain Z_p.
All finite powers pass iff a p-adic root exists, by compactness:
the nonempty closed sets of possible w modulo successively higher powers
are nested in Z_p. Conversely a p-adic root reduces to all powers.

For odd p, the factors of F differ by the unit 2r. At any positive
exponent at most one factor can be divisible by p, so root existence
modulo p^k is exactly the square-residue test on at least one target.
The first two cases now follow by the unit-square criterion.
In the remaining case c=+1 or -1 modulo p; choose the sign of r making
t=c +/- r divisible by p, with t'=c -/+ r a unit congruent to 2c
and nonsquare. Since H=tt', when H is nonzero t has valuation h and
unit congruent to U/(2c). Multiplication by the inverse of 2c has the
same Legendre symbol as multiplication by 2c. A nonzero p-adic number
is square iff its valuation is even and its leading unit square modulo p.
If this fails, w=0 works through p^h on the singular branch, and p^(h+1)
is impossible. H=0 makes the zero target a square.

For 2, any root modulo 2 has w parity opposite to c. Hence both
factors of F are even, differing by 2r of valuation 1. One factor has
valuation 1 and the other at least 2. For k>=3 the quartic test modulo
2^k is therefore precisely the union of the two square tests modulo
2^(k-1). This one-bit loss is essential. For even c the targets are
odd; the odd-square criterion is residue 1 modulo 8, giving the stated
classes and depth 4 (all classes pass modulo 8).
For odd c, w is even and only t=c+sr is 0 mod 4. The other target
t'=c-sr has valuation 1, hence h=v_2(t)+1>=3. Its leading unit is
(c-s)/2 modulo 8 since r=1 mod 64. Every odd unit is its own inverse
modulo 8. Therefore t has valuation h-1 and leading unit U.
An odd valuation first fails at square exponent h. An even valuation
h-1 fails at square exponent h+1 if U=3 mod 4, or h+2 if U=5 mod 8;
it never fails if U=1 mod 8. Increasing these square exponents by one
gives the table. H=0 gives a zero target. This proves the rules without
an analytic hypothesis. CRT combines the separately passing prime powers.

### A10.61 Exact local densities, including singular branches

**Plain statement:** Fix n>=8. For odd primes p define
\[
S_p=\chi_p(2)+\chi_p(-2),\quad
w_p=(p-3+S_p)/4,\quad b_p=(2-S_p)/2.
\]
Let d_p(k) be the fraction of all c modulo p^k passing the quartic test.
Then the density of full p-adic passage is
\[
d_p=\frac{3p^2+(2+S_p)p+1}{4p(p+1)}\quad(p\text{ odd}),\qquad d_2=1/3.
\]
The prime-test densities are \(d_p(1)=(3p+3-S_p)/(4p)\) for odd p,
and \(d_2(1)=1\). These numbers are independent of n once p<=n, n>=8.
For fixed n the natural density of integer shifts c passing all supported
moduli exists and equals \(D(n)=\prod_{p\le n}d_p\).

**Proof idea:** Count forbidden and singular residue classes first; then
use the exact distribution of valuations among squares in Z_p.

**Proof.** Count c modulo odd p for which both c-1 and c+1 are nonzero
nonsquares. Off the two exceptional residues +/-1, the indicator is
(1-chi(c-1))(1-chi(c+1))/4. The full character sums of each factor are zero.
The sum of chi(c^2-1) is -1: count solutions to y^2=c^2-1 by factoring
(c-y)(c+y)=1, which has p-1 ordered solutions over F_p. On the nonexceptional
residues the sum of chi(c-1)+chi(c+1) is -S_p. The forbidden class count is
therefore w_p. At +/-1 the other target is +/-2; precisely b_p of these
singular classes have a nonsquare other target.

The additive Haar measure (unit mass on Z_p) of p-adic squares at odd
p is
\[
s_p=\sum_{j\ge0}\frac{p-1}{2p^{2j+1}}=\frac p{2(p+1)}.
\]
In each bad singular class, translation by its chosen root gives all
of p Z_p uniformly. The square density in that class, in the ambient
measure, is \(s_p-(p-1)/(2p)=1/(2p(p+1))\).
All other classes passing mod p pass in full by simple lifting. Hence
\[
d_p=1-(w_p+b_p)/p+b_p/(2p(p+1)).
\]
Simplification gives the displayed formula. At 2 the square measure is
\(\sum_{j\ge0}2^{-2j-3}=1/6\). The two translates by +/-r are disjoint
already modulo 4: a difference of squares cannot equal 2 modulo 4.
The union has measure 1/3.

Finite-depth pass sets for the finite collection of primes <=n are
periodic by CRT, so their natural densities are products. The discrepancy
between a pass at depth k and an actual p-adic square can only occur
where a translated square target is divisible by a power tending to
infinity with k (at 2 account for the one-bit loss and at most two
additional unit bits). Thus the upper density of the discrepancy tends
to zero for this fixed finite collection of primes. Alternatively the
local sets are closed and their boundaries are contained in the finitely
many targets equal to zero; these points have zero Haar measure.
Squeezing between the finite unions of residue classes proves the
natural density and the product formula. This is a fixed-n,
c-range-tending-to-infinity statement, not an independence assumption
about factorial roots or a moving c-window.

### A10.62 Finite-depth error and prime-only asymptotics

**Plain statement:** For odd p let
\[
s_p(k)=p^{-k}+\sum_{j=0}^{\lceil k/2\rceil-1}\frac{p-1}{2p^{2j+1}}.
\]
Then \(d_p(k)=d_p+b_p(s_p(k)-s_p)\), with
\[
s_p(k)-s_p=
\begin{cases}
\frac{p+2}{2(p+1)}p^{-k},&k\ \text{even},\\
\frac{2p+1}{2(p+1)}p^{-k},&k\ \text{odd}.
\end{cases}
\]
For p=2, d_2(1)=d_2(2)=1, and for k>=3,
\[
d_2(k)=
\begin{cases}
1/3+(16/3)2^{-k},&k\ \text{odd},\\
1/3+(20/3)2^{-k},&k\ \text{even}.
\end{cases}
\]
Put \(D_k(n)=\prod_{p\le n}d_p(k)\). For k>=3 and every n>=8,
\[
0\le \log(D_k(n)/D(n))\le36\,2^{-k}.
\]
In particular a common finite depth approximates full local density
uniformly in n, although not the exact set (A10.67).
There exist positive absolute constants C_1,C_2 such that, as n tends to
infinity,
\[
D_1(n)\sim C_1(3/4)^{\pi(n)-1}\log n,\qquad
D(n)\sim C_2(3/4)^{\pi(n)-1}(\log n)^{-1/3}.
\]
Thus D(n)/D_1(n) is asymptotic to a positive constant times
(log n)^(-4/3), unconditionally.

**Proof idea:** Compute the measure of square residue classes at each
finite exponent, retaining the zero class and the two-adic loss of one
bit. Multiply the exact local factors and use Mertens' theorem.

For odd p the allowed nonzero valuations below k are precisely the
even ones with square unit; all targets zero modulo p^k are accepted.
This gives s_p(k). Subtract its geometric-series limit. For odd p a
discrepancy is possible only in the b_p bad singular classes, giving
the finite d_p formula. For 2 let s_2(k) count square residues. Directly
s_2(1)=1, s_2(2)=1/2, and s_2(k)=1/8+s_2(k-2)/4 for k>=3. The first
term counts odd squares and the second counts multiples of 4 that are
squares. The two disjoint translates and the loss of one bit proved in
A10.60 give d_2(k)=2s_2(k-1) for k>=3. Solving this recurrence proves
the stated formula. Replacing k-1 by k here would incorrectly predict
a first obstruction modulo 8 for some even shifts.

For odd p, d_p>=1/2 (by the formula and S_p>=-2), b_p<=2 and
s_p(k)-s_p<=p^(-k). Thus log(d_p(k)/d_p)<=4p^(-k).
The 2-part is at most 20*2^(-k) by log(1+x)<=x. Summing over odd primes,
bounded by all integers j>=3, gives <=4*(3^(-k)+3^(1-k)/(k-1))
<=16*3^(-k) for k>=2. The asserted bound follows.

Finally,
\[
\begin{aligned}
\log(d_p(1)/(3/4))&=(3-S_p)/(3p)+O(p^{-2}),\\
\log(d_p/(3/4))&=(S_p-1)/(3p)+O(p^{-2}).
\end{aligned}
\]
The errors are absolutely summable. Mertens' second theorem gives
sum_{p<=n} 1/p=log log n+B+o(1); the sum of S_p/p converges since
S_p is the sum of two nonprincipal quadratic characters of modulus 8.
For example apply partial summation to the prime number theorem in
the four fixed progressions modulo 8 with its classical
Siegel–Walfisz error; the character main terms cancel and the error
integral converges. This argument needs no GRH. Taking logarithms of
the products and absorbing convergent sums into real constants proves
the asymptotics. Sources: Harper's Cambridge Part III lecture notes 2
(2015), section 7 p. 11 for the fixed-modulus Siegel–Walfisz statement;
Mertens' classical second theorem (e.g. Sutherland, MIT 18.785 lecture
18, Theorem 18.3). No numerical constants C_i are claimed.

### A10.63 Exact finite comparison of the local rules

**Plain statement:** In 8<=n<=40, p<=n prime, 1<=k<=8 and p^k<=4096,
all 508428 residue cases, grouped into 1146 (n,p,k) rows, agree between
the A10.60 first-depth rule and an independent modular image enumeration.
The A10.61–62 finite-density formula agrees on every row; 25675 residue
cases also pass literal quartic enumeration (moduli <=128).

**Proof idea:** Method A uses integer H, exact valuation, leading-unit
and Euler tests. Method B enumerates all squares w^2 and all roots of
the actual T modulo p^k and forms their differences. Method C evaluates
the quartic directly for each c,w at small moduli. Neither modular
enumeration uses the norm rule or the density formulas.

See [script](../scripts/arithmetic/a10_local_depth.py) and
[report](../docs/data/A10-local-depth.json). Ordered row hash:
610574ef4aec88c871cc960bc989fdb24b38fd6090887ea435fcb17e0be085ca.
The computation is unconditional and does not by itself prove A10.60.

### A10.64 Complete special-shift frontier up to u=n

**Plain statement:** Unconditionally, for every n>=16, 1<=u<=n,
and epsilon in {-1,+1}, put c=u^2+epsilon. Every supported prime power
passes except possibly those based on an odd prime p dividing u with
n/3<p<=n and \(\chi_p(2\epsilon)=-1\). At these primes the following
two bands give the exact decision.

- n/2<p<=n: necessarily u=p. If chi(2epsilon)=-1, first failure is p^2.
- n/3<p<=n/2: u=jp, j=1 or 2, and r=n-2p. Put
  \(L=j^2-\epsilon\,r!\pmod p\). If chi(2epsilon)=-1 and L is nonzero
  nonsquare, the first failure is p^3. If L is a nonzero square all
  powers pass. If L=0, use H=c^2-T and the odd singular criterion
  of A10.60; v_p(H)>=3 when H is nonzero.

If chi(2epsilon)=+1 the other branch passes irrespective of L.
In particular **every** u<=n/3 passes at all supported moduli.

**Proof idea:** A square near u^2 in Z_p lifts automatically when the
factorial valuation dominates twice the valuation of u. Only the first
two bands of factorial valuations can interfere for u<=n.

**Proof.** Put E=v_p(n!), and use r_p=1 mod p with r_p^2=T (at 2
take r_2=1 mod 4). The primary square target is
\(u^2-\epsilon(r_p-1)\), and the other is \(u^2+\epsilon(1+r_p)\).
At odd p, v_p(r_p-1)=E. If p does not divide u, or more generally
E>2v_p(u), the primary target has square leading unit and even valuation.
For odd p<=n/3 and v_p(u)=1, E>=3. If a=v_p(u)>=2 then n>=p^a,
so E>=1+p+...+p^(a-1)>2a except p=3,a=2; there n>=16 implies
E>=6>4. The inequality for a>=3 follows already from
1+3+9=13>6 and induction; for a=2,p>=5 it is immediate.
At 2, a=v_2(u) and E>=15. For a<=3 this gives E>=2a+4; for a>=4 use
E>=2^a-1>=2a+4. Thus v_2(r_2-1)=E-1>=2a+3, and the primary target
has odd unit 1 mod 8 after division by 2^(2a). It is a square.

If p>n/3, p^2>n (n>=16); if p divides u, a=1.
The second target is a unit with symbol chi(2epsilon). If it is
nonsquare, use the primary one. In the first band E=1<2, so the
primary target has odd valuation 1 and fails at p^2.
In the second band E=2. Wilson's theorem gives
\[
n!/p^2\equiv 2((p-1)!)^2 r!\equiv2r!\pmod p.
\]
Indeed the two removed p-multiples contribute 1 and 2, the two complete
nonzero residue blocks each contribute (p-1)!, and the remaining block
r!. Since (r_p-1)(r_p+1)=n!, the primary target after division by p^2
is congruent to j^2-epsilon r! modulo p. This proves the two nonzero
cases and, when zero, the need to inspect greater depth. A10.60
gives the exact answer also if cancellation is singular; no finite
cutoff on that cancellation is assumed in the proof.

### A10.65 The sharp asymptotic universal special radius

**Plain statement:** Let b_epsilon(n) be the smallest u in [1,n] for
which c=u^2+epsilon fails a supported prime power, or n+1 if none.
For each sign, unconditionally,
\[
b_\epsilon(n)>n/3,\quad
\liminf_{n\to\infty} b_\epsilon(n)/n=1/3,\quad
\limsup_{n\to\infty} b_\epsilon(n)/n\le1/2.
\]
Eventually b_epsilon(n) is a prime. In particular no universal
guarantee of special-shift lifting for u<=alpha*n with alpha>1/3
can hold for all sufficiently large n.

**Proof idea:** The lower bound is the safe band of A10.64; Wilson's
identities at r=p-1 and r=p-2 give explicit sequences of bad shifts.
The upper bound follows from primes in fixed progressions.

For epsilon=+1 take n=3p-1, u=p and p=3 or 5 mod 8; then r=p-1 and
L=1-(-1)=2, a nonsquare, as is 2epsilon. For epsilon=-1 take n=3p-2,
u=p and p=5 mod 8; then r=p-2 and L=1+1=2, a nonsquare, as is -2.
Both families contain arbitrarily large primes by Dirichlet's theorem.
Along these indices b<=p and p/n tends to 1/3. For any fixed eta>0
(with eta<1/2), the prime number theorem in a fixed progression
modulo 8 gives, for all sufficiently large n, a prime p between
n/2 and (1/2+eta)n with chi(2epsilon)=-1. Then u=p fails by the first
band, proving limsup<=1/2. With eta<1/6 this gives b<2n/3 eventually;
every non-prime candidate in A10.64 has u=2p>2n/3. Hence the least bad
u is prime eventually. A limit equal to 1/3 is a plausible research
target, but no distribution theorem for the shifted factorial
characters needed for it is established here.

### A10.66 Two exact special-frontier scans

**Plain statement:** For every n from 16 to 5000 and 1<=u<=n with
either sign, the two upper-band methods agree on 1103668 failing
(n,u,epsilon,p,k) rows (a row is prime-specific). The computed first
failure exists for both signs at every one of the 4985 indices.
The exponent histogram is k=2:807225; k=3:295123; k=4:1315; k=5:5.
This is a finite statement, not a law for shifted factorial residues.

**Proof idea:** Method A enumerates primes by trial division and uses
the Wilson block formula followed by exact integer norm valuation
on cancellations. Method B sieves primes, accumulates the actual
factorial modulo p^3, lifts r_p one digit at a time (to extra depth
if necessary), and tests its translated square targets against explicit
square-residue sets. Both enumerate the same band defined by A10.64
but neither uses the other method's arithmetic. A separate small
replay checks all primes and all u in 16<=n<=160, rather than only
the upper bands: 690864 prime-specific checks and 2027 failed rows.

[Script](../scripts/arithmetic/a10_special_frontier.py) and
[report](../docs/data/A10-special-frontier.json).
Row SHA-256 5c0cabd8f0fe2c4ced2d6efa4b613cffdbf4db47f8b700840ff8ebffb7bfdde5;
frontier SHA-256 a6c148bfb16b531e6f5bcde15068316deb5bbf92befa1bb0bfea070564d8ef70.
The five depth-5 rows (n,u,epsilon,p,5) are
(23,11,+1,11,5), (26,13,+1,13,5), (38,13,-1,13,5),
(319,107,+1,107,5), (1339,974,-1,487,5).
For epsilon=-1 and +1 respectively, 3749 and 3774 indices have
b<=0.35n; 4931 and 4934 have b<=n/2. The finite observations do not
establish limsup=1/3. The reported frontier at 5000 is u=1669 and
1667 for the minus and plus sign respectively (both first fail at p^3).

### A10.67 No finite-depth exact compression for unrestricted shifts

**Plain statement:** Fix any n>=8 and any finite collection of supported
moduli. There are arbitrarily large positive integer shifts c passing
all these tests but failing some higher supported prime power, with
unbounded first failing depth at that prime. Moreover this remains
true even restricting to c=u^2+epsilon for infinitely many fixed n
for each sign epsilon. Thus A10.58 cannot extend from its bounded
window to all shifts, even with a finite test collection depending on n.

**Proof idea:** Approximate a singular target zero p-adically to an
arbitrarily high odd valuation, and satisfy the finitely many other
prime tests by CRT.

For general c use p=3 and r_3=1 mod 3. Choose an odd h above every
tested exponent at 3 and c=r_3+3^h mod 3^(h+1), interpreting r_3
by reduction. Then c-r_3 has valuation exactly h, whereas c+r_3
is 2 mod 3, a nonsquare. A10.60 gives first failure 3^(h+1).
At every other tested prime q prescribe c=2 modulo its largest
tested power, where c=2 is known locally passing by A10.55.
CRT gives an infinite positive progression of such c; every finite
test passes but the higher 3-power fails.

For the special-shift version choose an odd prime p>=7 with
chi(2epsilon)=-1. For epsilon=-1 use n=3p-1, p=5 or 7 mod 8;
for epsilon=+1 use n=3p-2, p=3 or 5 mod 8. In these bands E=2,
and lambda=-epsilon(r_p-1)/p^2 is a p-adic unit with lambda=-1 mod p
by the same Wilson formula. The simple root j=1 mod p of
j^2+lambda=0 lifts to j_0 in Z_p. Given any odd h as large as desired,
take u=pj with j=j_0+p^h mod p^(h+1). The primary target
u^2-epsilon(r_p-1)=p^2(j^2+lambda) has valuation 2+h because
j+j_0 is a unit. The other target is a nonresidue modulo p.
Consequently p^(h+3) is the first failing power. At all other
tested primes choose u=2 modulo the largest tested power, so that
c=4+epsilon passes there by A10.55 (n>=16).
CRT, now on u, gives arbitrarily large positive integers meeting
these prescriptions. Dirichlet's theorem supplies infinitely many
such fixed indices n for both signs. The example n=20, p=7,
epsilon=-1 already exhibits this phenomenon. The unbounded depths
are about unbounded u at fixed n, not the finite scan u<=n.

### A10.68 Radical-sensitive signed Chebotarev with reduced ramification

**Plain statement:** Assume B3.15. For a nonspecial c with |c|>=2,
let \(R=\operatorname{rad}_{\rm odd}(c^2-1)\). Let U be the product
of the odd primes dividing (c-1)(c+1) whose valuations in both
c-1 and c+1 are even. The empty product is 1. There is an odd
simultaneous nonresidue witness q for the raw radicands satisfying
\[
\sqrt q<
\begin{cases}
8\log R+27,&U=1,\ c\text{ even},\\
8\log R+38,&U=1,\ c\text{ odd},\\
16\log R+48,&U>1,\ c\text{ even},\\
16\log R+70,&U>1,\ c\text{ odd}.
\end{cases}
\]
Thus a shift passing the primes <=n forces the same bounds on sqrt n,
with strict inequality. Uniformly sqrt n <16 log R+70
<=32 log(|c|+1)+70. This improves the constant 84 of A10.52 and
keeps the radical rather than just the magnitude. If no odd raw divisor
is lost on squarefree reduction, the degree-four case halves the
log-radical coefficient. No new analytic conjecture beyond B3.15.

**Proof idea:** Start with the two quadratic fields only. Adjoin a
third square root only if some raw divisor is not already ramified,
and only of the missing odd primes. Count the two-adic discriminant
exponents on the entire character group rather than assigning the
worst exponent to each character independently.

**Proof.** As in A10.52, a=c-1 and b=c+1 are independent rational
squareclasses: neither nor their product c^2-1 is square. The
biquadratic K=Q(sqrt a,sqrt b) has a class negating both roots.
The prime 2 already ramifies in K: if c is even one odd radicand
is 3 mod 4, and removal of odd square factors preserves its class;
if c is odd one of c-1,c+1 has exactly one factor of 2. In both
cases a quadratic subfield has even discriminant.
If U=1 take L=K. Otherwise take L=K(sqrt U); the third generator
is independent because its valuation parity at a missing prime
is nonzero while the first two are zero. Thus h=[L:Q] is 4 or 8
respectively. Every prime dividing 2ab ramifies in L, and the
specified automorphism of K has a lift to L by restriction
surjectivity. Any unramified prime in that class is odd, avoids
every raw divisor, and has both original symbols -1.

By conductor–discriminant, an odd prime in R contributes exponent
exactly h/2 to the discriminant: parity at that prime is a
nonzero linear functional on the character squareclass group.
No other odd prime occurs. For 2, odd squarefree representatives
have discriminant exponent 0 or 2 according as they are 1 or 3
mod 4; even ones have exponent 3. If the parity-at-2 functional
vanishes, the modulo-4 sign on the odd representatives is a
character, so at most h/2 have exponent 2 and the total exponent
is <=h. Otherwise h/2 even classes contribute 3 each, and at
most h/4 of the odd subgroup contribute 2 each. Thus the total
is <=2h. When c is even all chosen generators are odd, including U,
so the first case applies. Consequently D_L<=2^h R^(h/2) for
even c, and D_L<=2^(2h) R^(h/2) for odd c.

Use the published Bach–Sorenson input A10.51:
sqrt q <=4 log D_L+5h/2+5. Substitute h=4 or 8 and log 2<0.7.
The additive margins are respectively <26.2, <37.4, <47.4,
and <69.8, proving the displayed conservative integer constants.
Prime passage requires q>n. The last magnitude bound uses
R<=c^2-1<(|c|+1)^2. This proof includes real and imaginary K
and never assumes a sign condition on the auxiliary automorphism.

### A10.69 Exact quadratic window under Dirichlet GRH

**Plain statement:** Assume B3.15. For n>=2^20 and
2<=|c|<=n^2+1, a shift passes every supported modulus iff
c=u^2+epsilon with 1<=u<=n, epsilon in {-1,+1}, and all of the
two-band tests in A10.64 pass. In particular for
\[
2\le |c|\le \lfloor n/3\rfloor^2+1
\]
the surviving shifts are exactly the special positive shifts.
The asymptotic constant 1/9 in this last quadratic radius cannot
be increased to any larger constant uniformly for all large n,
even under GRH: the explicit special shifts in A10.65 would fail.
This extends the earlier linear window of A10.56.

**Proof idea:** The nonspecial obstruction uses the refined bound
of A10.68; the special part uses only the elementary valuation
budget and the two-band classification.

For |c|<=n^2+1, |c|+1<=(n+1)^2, so a nonspecial witness has
sqrt q <64 log(n+1)+70. For x>=2^20 put y=sqrt x>=1024.
Using log(x+1)<=log(2x)=log2+2log y and
log(y/1024)<=y/1024-1, we get
\[
64\log(x+1)+70\le64(21\log2)+y/8-128+70
< y/8+882.8<y.
\]
The final strict inequality holds at y=1024 and persists as y
increases. Hence q<n for every nonspecial shift in this window.
Every special shift in the window has u<=n (the next possible
u gives c>=n^2+2n). Apply A10.64. The smaller radius forces
u<=floor(n/3) and hence automatic passage. Along the bad special
sequences in A10.65, (u^2+epsilon)/n^2 tends to 1/9; therefore any
larger constant radius includes special shifts that fail for
arbitrarily large n. No claim is made that the threshold 2^20
for the whole quadratic window is sharp.

### A10.70 Two unconditional substitutes for the GRH witness bound

**Plain statement:** (i) For the nonspecial c and R of A10.68,
there is an absolute effective constant C, not evaluated here,
with a raw odd simultaneous witness q<C(8R)^5. Thus prime passage
implies R>(n/C)^(1/5)/8. This sharpens the magnitude-only Linnik
observation A10.22 for rad-small shifts, but does not close the
linear window without GRH.

(ii) Let I be any interval of N consecutive integers and A its
shifts passing all primes <=n. For real Q with 11<=Q<=n,
\[
|A|\le \frac{Q^2+2\pi N}{1+\sum_{p\le Q} w_p/(p-w_p)}
\le \frac{7(Q^2+2\pi N)}{\pi(Q)-4},
\]
where w_2=0, w_p is as in A10.61 and pi(Q) counts primes
(the unadorned pi in 2*pi*N is the circle constant). In particular,
if floor(sqrt N)<=n and N is sufficiently large, |A|=O(sqrt N log N).
The same O(n log n) upper bound holds on intervals of length
O(n^2) by choosing Q=n. Thus even without GRH the linear window
has at most O(sqrt n log n) prime survivors, within a logarithmic
factor of the order of magnitude of the unconditional special
family there. This is a count of allowed shifts, not of Brown indices.

**Proof idea:** The two independent quadratic characters have
conductors dividing 8R; use a single reduced residue class for
Linnik. For counts, apply the large sieve to the exact forbidden
residue count from A10.61.

(i) On the group (Z/8RZ)^* the characters of a,b have independent
squareclasses. Their conductors divide 8R, including the case
where a raw factor occurs only in a square part. Their sign map
onto {+1,-1}^2 is surjective: otherwise a nonempty character
product would be principal. Choose a reduced class with both
signs -1. Every prime in that class avoids 2ab and is a witness.
Xylouris, *Linniks Konstante ist kleiner als 5*, Chebyshevskii
Sbornik 19(3), 2018, 80–94, Theorem 1 p.81
[DOI](https://doi.org/10.22405/2226-8383-2018-19-3-80-94)
gives P(a,q)<C q^5 with effective absolute C. The original
theorem page was read; no numerical C and no claim of current
record exponent is made. Apply it at modulus 8R. This gives
the stated lower bound whenever all primes <=n pass.

(ii) Harper, Cambridge Part III *Elementary Methods in Analytic
Number Theory*, lecture notes 2 (2015), Theorem 6.11 p.10
[PDF](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf),
states the Montgomery arithmetic large sieve with squarefree
denominator sum and factor Q^2+2*pi*N. The theorem page was
inspected. Use indicator coefficients of A. At each p<=Q
exactly w_p residue classes are forbidden by the prime test.
Retain only the q=1 and prime q terms in that denominator,
which are nonnegative. For p>=11, w_p>=(p-5)/4>=p/8,
so w_p/(p-w_p)>=1/7. This proves the inequality (if A is
empty it is automatic). Choose Q=floor(sqrt N) or n as above,
and use the ordinary prime number theorem. The logarithmic
factor has not been optimized. A possible next step is to
retain all squarefree terms and quantify the multiplicative
denominator; it would still be a counting bound, not an
individual witness theorem. In particular a composite with
two negative characters need not contain a prime with both:
the two mixed sign pairs can multiply to the required pair.
Ordinary Burgess bounds for individual nonresidues therefore
do not by themselves remove the GRH hypothesis.

### A10.71 A conditional global radical-split filter on special shifts

**Plain statement:** Assume ordinary integer abc (Brocard.AbcBound).
Fix delta>0 and its constant K_delta from that hypothesis.
If n>=8, n!+1=m^2, W^2=m+u^2+epsilon, W,m,u positive integers,
epsilon=+/-1 and u^2+epsilon>=2, define A=m+epsilon,
B=m-epsilon, a=W-u, b=W+u, D=u^2+2epsilon,
g=gcd(a,b), h=gcd(B,D). Then W>u, A=ab, n!=AB, W^2=B+D,
g divides 2u, h divides D, and
\[
\operatorname{rad}(A)>
 \frac{(b/(gK_\delta))^{1/(1+\delta)}}{\operatorname{rad}(2u)},\qquad
\operatorname{rad}(B)>
 \frac{(W^2/(hK_\delta))^{1/(1+\delta)}}
 {\operatorname{rad}(D)\operatorname{rad}(W)}.
\]
Here D>0 by the stated range. The inequalities impose separate
necessary lower bounds on the two prime supports of the factorial;
their radical product is exactly 2 times the primorial through n.

**Proof idea:** Apply ordinary abc to the close factors of A,
then separately to the square W^2 just above B. Normalize both
triples; do not assume any effective or numerical abc constant.

Indeed W^2-u^2=m+epsilon>0, hence a,b>0.
Then a+2u=b and W^2=B+D. Divide the first triple by g
and the second by h; these are coprime positive abc triples,
with radicals at most rad(2u)rad(A) and rad(D)rad(B)rad(W).
Apply the precise ordinary abc hypothesis as in E1.1 and rearrange.
Since m is odd and gcd(m-1,m+1)=2, rad(A)rad(B)=2 rad(n!).
For delta<1, replacing b by W, g by 2u, h by D and rad(W) by W
gives separate crude lower bounds growing as W^(1/(1+delta))
and W^((1-delta)/(1+delta)), up to the displayed u-dependent
factors and K_delta. These bounds are intended as partition
pruning conditions given a valid abc constant. Their product
does not generally improve the original total-radical abc
bound, and ordinary abc alone supplies no numerical cutoff.
No number-field abc or unpublished announced statement is used.

### A10.72 Algebraic norm bridge (unbuilt Lean draft)

**Plain statement:** For integers w,c,r,T with r^2=T, the two
identities
\[
(w^2-c)^2-T=(w^2-(c+r))(w^2-(c-r)),\quad
c^2-T=(c+r)(c-r)
\]
hold.

**Proof idea:** Substitute T=r^2 and expand. This checks only
the algebraic input to A10.60; valuations, p-adic existence,
density, and analytic results are separate.

Lean: Brocard.RootShift.signed_shift_norm, in
[SignedShiftNorm.lean](../lean/Brocard/Arithmetic/SignedShiftNorm.lean).
Unbuilt draft; the pinned toolchain was unavailable in this continuation.

## Next problems and limits

The exact local criterion now applies without a bound on c, while
the GRH classification extends to a quadratic window. The upper-band
frontier is governed by shifted factorial residues \(1-\epsilon r!\)
rather than by the ordinary prime witnesses. A uniform theorem on
these residues in the narrow bands near n/3 could prove
b_epsilon(n)/n -> 1/3, or disprove that limit. The current finite
data cannot decide it. The arbitrary-depth construction warns
against extrapolating fixed-modulus optimality beyond its domain.
The separate global abc filter is only a necessary condition on
factor partitions, not a classification of integer roots.
Brocard's conjecture remains open. See
[verification and review boundary](../docs/research/A10-depth-continuation-verification.md).
