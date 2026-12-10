# A10 — Coupling the exceptional prime to other constraints

This note continues [A10.23–A10.31](A-exceptional-prime-lifting.md), which
completely classified lifting at the exceptional prime. Here
we determine the missing companion-prime unit condition, combine it with
quadratic reciprocity, and obtain an explicit bound for an entire family
of lower-square distances. All new mathematical conclusions are unconditional;
none uses ordinary abc, an effective abc constant, GRH, or a density hypothesis.
No claim of novelty or priority is made.

A10.32 is `formalized`: the full Lean build of the repository (Lean 4.24.0,
pinned Mathlib) and the axiom audit passed on 2026-12-09 with only the
standard axioms. A10.33–A10.35 and A10.38 are `derived`: their written
proofs were refereed on 2026-12-09 by a fresh Claude agent (recorded in the
claims database). A10.36–A10.37 are `computed` over their stated ranges.
A10.39 is `heuristic`: it has a written derivation and a numerical check,
and awaits a referee.

The main window throughout the local-classification sections is

\[
 n\ge32,\qquad p\text{ prime},\qquad p+2\le n<2p,
 \qquad p\equiv5,7\pmod8.
\]

Put

\[
 G_{n,p}(W)=(W^2+p+1)^2-(n!+1).
\]

A prime witness for A10.1 means an odd prime q at which both -p and -p-2
are quadratic nonresidues. Zero is a square residue, so a zero character
is never counted as a witness.

### A10.32 Companion congruence at every available factorial power

**Plain statement:** Let n,m,w,p,q,k be natural numbers, q prime,
q dividing p+2, and 2 a nonsquare modulo q. If n!+1=m²,
m=w²+p+1, and q^k divides n!, then

\[
 q^k\mid w^2+p+2,
 \qquad -(p+2)\text{ is a square modulo }q^k.
\]

This statement needs neither primality of p nor the close-window bounds.
The k=0 conclusion uses the one-element residue ring and is included.

**Proof idea:** The factorization

\[
 n!=(w^2+p)(w^2+p+2)
\]

is exact. The first factor is a q-unit: if it were zero modulo q,
then w² would equal 2 modulo q. Cancel that unit from the prime-power
divisibility. The final square witness is w itself.

**Lean:** `Brocard.ExceptionalPrime.companion_prime_power` in
[CompanionPrimePower.lean](../lean/Brocard/Arithmetic/CompanionPrimePower.lean).
This finite divisibility statement does not itself formalize all the
local sufficiency statements that follow.

### A10.33 Complete companion criterion and all smooth local tests

**Plain statement:** In the stated window, let q be an odd prime dividing p+2 with
\((2/q)=-1\), and put

\[
 r=v_q(p+2),\qquad c=(p+2)/q^r.
\]

Then E=v_q(n!) is strictly greater than r. The quartic G_{n,p} has a
root in the q-adic integers if and only if

\[
 \boxed{r\text{ is even and }-c\bmod q\text{ is a nonzero square}.}\tag{C}
\]

If C fails, the first impossible modulus at this prime is q^(r+1).
Every lower power has the root W=0. If C passes, roots exist to all
precisions. The older A10.8 companion condition retained only evenness
of r and therefore does not give the complete criterion.

**Proof idea:** Establish the strict factorial valuation margin, remove
the forced valuation, and apply the local square criterion. The details follow.

**Why E>r:** Since p+2 is 1 or 7 modulo 8, a prime q with (2/q)=-1
cannot equal p+2. It is a proper divisor of the odd number a=p+2.
If r=1, then a>=3q and E>=floor(a/q)>=3. If r>=2, then
E>=floor(a/q)>=q^(r-1)>=r+1. The last inequality follows by induction
from q>=3. Thus q^(r+1) divides n! in every case.

**Necessity and first failure:** Modulo q,

\[
 G_{n,p}(W)\equiv W^2(W^2-2).
\]

The nonsquare hypothesis forces W=0 modulo q. Its other factor
W²+p is a unit. At precision q^(r+1), the equation therefore requires

\[
 W^2\equiv-(p+2)\pmod{q^{r+1}},
\]

which holds precisely when r is even and -c is square modulo q.
If that fails, there is no root at that power. At every power q^j
with j<=r, W=0 works because G_{n,p}(0)=p(p+2)-n! has valuation r.

**Sufficiency:** Let b be the unique q-adic square root of 1+n!
congruent to 1 modulo q. Simple-root Hensel lifting gives b, and
(b-1)(b+1)=n! with b+1 a unit shows v_q(b-1)=E. The branch m=b
would require W²=b-p-1=2 modulo q and is impossible. The other branch
requires

\[
 W^2=-b-p-1=-(p+2)-(b-1).
\]

Its valuation is r and its leading unit is -c, since E>r. The usual
odd-prime square criterion therefore proves sufficiency and gives
exactly two q-adic roots when C passes. This is the same elementary
valuation-removal and simple-root argument used in A10.26.

**The other primes q<=n:**

- If q is odd and q does not divide p(p+2), any root modulo q is
  simple: W is a unit, W²+p+1 is 1 or -1, and the derivative is
  4W(W²+p+1). Thus a root exists at every power exactly when at
  least one of -p and -p-2 is a square modulo q.
- If q divides p+2 but (2/q)=1, the branch W²=-p=2 modulo q
  is simple and always lifts.
- At q=p, A10.26 is the complete criterion, including the older
  Wilson condition and any singular exceptional digit.
- At 2, there is no additional obstruction. Write n!=16u. The equation z+4z²=u has a root in the 2-adic
  integers by simple-root Hensel lifting, because its derivative is odd.
  Setting a=1+8z gives a²=1+n! and a=1 modulo 8. For p=7 modulo 8 take m=a;
  for p=5 modulo 8 take m=-a. In either case m-p-1=1 modulo 8,
  so it is a square in the 2-adic integers.

Consequently G_{n,p} has a root modulo **every positive integer whose
prime divisors are at most n** if and only if all three conditions hold:

1. No A10.1 prime witness q<=n exists.
2. The complete companion condition C holds at every relevant divisor
   of p+2.
3. The complete exceptional-prime criterion of A10.26 holds.

For the forward implication restrict to each prime power. For the
reverse implication combine the individual prime-power roots using the
Chinese remainder theorem. This is a complete classification of these
smooth local tests. It does not assert an integer root, or classify
primes larger than n.

### A10.34 Moving norm certificates and six necessary primes

**Plain statement:** Under H and C below, every M_r with 1<=r<p has
a prime divisor q_r>n and is c_r q_r with c_r positive, odd and less
than 2r+1. If p>7, the six displayed linear expressions are all prime.

**Proof idea:** A Jacobi-symbol identity supplies a negative-character
prime factor. The companion condition prevents it from being ramified
to odd exponent, so H forces it above n. Small cofactor elimination
then proves the first five auxiliary expressions prime.

#### Abstract hypotheses

Let p>=5 be prime with p=5 or 7 mod 8 and let n>=p+2. Assume:

- (H) no odd prime q<=n has both (-p/q)=(-p-2/q)=-1;
- (C) the strong companion criterion above holds at every q|(p+2) for
  which (2/q)=-1.

Every actual exceptional lower-square configuration satisfies H and C.
For each integer 1<=r<p, put

\[
M_r=(2r+1)p-2r^2=2r(p-r)+p>0,
\qquad x=p-2r,
\qquad D=p(p+2).
\]

Then M_r is odd, M_r=p mod 4, and

\[
D=x^2+2M_r,\qquad
\left(\frac{-p}{M_r}\right)
=\left(\frac{M_r}{p}\right)
=\left(\frac{-2r^2}{p}\right)
=\left(\frac{-2}{p}\right)=-1.\tag{1}
\]

The first equality in the Jacobi calculation follows from reciprocity:
M_r and p have the same residue modulo 4, so the reciprocity sign cancels
the (-1/M_r) sign. Since 0<r<p, p does not divide M_r.

#### Elimination of ramified negative-character factors

Consider a prime q|M_r with (-p/q)=-1 and odd multiplicity. If also
q|p+2, then (-p/q)=(2/q)=-1, so C applies. Write
D=q^(2e)d. Its leading unit d is a nonsquare modulo q: C says that
-(p+2)/q^(2e) is square, while p=-2 modulo q, so d is 2 times that square.
For any integer x, the valuation of D-x^2 is even. Unequal valuations
give the smaller of two even exponents. At equal valuations, the
nonsquare leading unit of D cannot cancel the square leading unit of x^2.
This includes x=0 directly. Since q is odd,
v_q(M_r)=v_q(D-x^2) must be even, a contradiction.

Thus any negative-character prime occurring to odd multiplicity is
unramified in D. From D=x^2 mod q, x is then a unit and

\[
\left(\frac{-p-2}{q}\right)=\left(\frac{-p}{q}\right)=-1.
\]

Equation (1) guarantees at least one such prime. By H it must exceed n.

#### General certificate

Every M_r has a prime divisor q_r>n. Moreover,

\[
M_r=c_rq_r,\qquad c_r\text{ positive and odd},\qquad c_r<2r+1.\tag{2}
\]

The bound follows from q_r>n>p and M_r/p<2r+1. In fact
M_r<=p(p+2)/2<p^2 for p>2. Thus q_r is the unique prime divisor of M_r
above n, and occurs to exponent one.

Optional exact corollary: q_r are distinct for 1<=r<=(p-1)/2. If a
prime q>n>p divides both M_r and M_s, then it divides

\[
M_r-M_s=2(r-s)(p-r-s).
\]

For distinct r,s in this half interval, neither nonzero factor on the
right can be divisible by q, because its absolute value is <p.
This yields (p-1)/2 distinct primes above n. It does not by itself give
an upper-bound contradiction; there are no justified global conclusions
from this count in the present note.

#### Six necessary primes

Under the same hypotheses with p>7, each of

\[
p,\quad3p-2,\quad5p-8,\quad7p-18,\quad9p-32,\quad11p-50
\]

is prime. Actual A10.15 configurations have p>=17, so these six values
are distinct. Here is a concise proof from (2).

- r=1: c_1 is positive odd and <3, hence c_1=1.
- r=2: c_2 is 1 or 3. If c_2=3, then 3|5p-8, hence p=1 mod 3 and
  3|p+2. The ramified-factor argument above forces v_3(M_2) even,
  whereas M_2=3q_2 and q_2>n>p>=5 give v_3(M_2)=1. Thus c_2=1.
- r=3: c_3 is 1,3 or 5. The value 7p-18 is not divisible by 3. If c_3=5,
  then p=4 mod 5. But this makes 3p-2 divisible by 5; since 3p-2>=13,
  this contradicts the already proved primality of M_1. Thus c_3=1.
- r=4: c_4 is 1,3,5 or 7. The value 9p-32 is not divisible by 3. If c_4=5,
  then p=3 mod 5, so 5|p+2 and the same ramified-factor argument
  forces v_5(M_4) even, contradicting M_4=5q_4. If c_4=7, then
  p=2 mod 7. Both -p=-2 and -p-2=-4 are nonsquares modulo 7,
  giving an H witness at 7. The congruence p=2 mod 7 and primality
  imply p>=23, so 7<=n. Thus c_4=1.

- r=5: the cofactor is one of 1,3,5,7,9. Primality of M_2 forces
  p=2 modulo 3 for p>7, so 3 does not divide M_5=11p-50. As p>7,
  5 does not divide M_5 either. A factor 7 would give p=2 modulo 7,
  which already violates H at 7. Therefore the cofactor is 1 and M_5
  is prime. The A10.15 window has p>=17, so r=5<p is legitimate.

#### Standalone first form

For every prime \(p\equiv5,7\pmod8\), there is a simultaneous
nonsquare witness \(q\mid3p-2\), so \(q\le3p-2\). If \(3p-2\)
is composite, such a witness lies below p. Thus the necessary primality
of 3p-2 under H does not require C. For r=1,
gcd(p-2,3p-2)=gcd(p-2,4)=1. Hence every negative Jacobi factor from
(1) is already a simultaneous nonsquare witness. If 3p-2 were composite,
any prime divisor is <=(3p-2)/3<p, contradicting H. This is an especially
short specialization of the mechanism of A10.4.

#### Congruence consequences and limitation

For actual p>7, the prime pattern implies

\[
p=2\pmod3,\qquad p=1\text{ or }2\pmod5,
\qquad p\bmod7\in\{1,4,5,6\}.
\]

Together with p=5 or 7 mod 8, the first two conditions give
p mod 120 in {47,71,77,101}.

These six of the necessary primes are not sufficient, and they are not all
of the necessary primes: [A10.39](#a1039-the-even-half-of-the-norm-family-heuristic)
adds 4p-1 and 8p-9 from the other half of the same family. The actual Wilson candidate
\((n,p)=(274,167)\) passes the full companion and exceptional-prime tests,
and all six numbers

\[
167,\ 499,\ 827,\ 1151,\ 1471,\ 1787
\]

are prime. Nevertheless its least A10.1 witness is 23: both
\(-167\equiv17\) and \(-169\equiv15\pmod{23}\) are nonsquares.
This example is independently checked in the computation report.
Its value 4p-1=667=23*29 is composite, and 23 is exactly the witness (A10.39).
No sufficiency for Brown solutions or for all local tests is asserted.


### A10.35 Lower distances one below a square


#### Statement

**Plain statement:** Let \(n,m,w,t\in\mathbb N\) with \(t\ge2\). Suppose

\[
n!+1=m^2,\qquad m=w^2+t^2-1.
\]

Then **n<2t+3**. More specifically:

1. If t is odd and 3 does not divide t, then n<2t-3.
2. If t is even and 3 does not divide t, then n<2t+3.
3. If 3 divides t, then
   \[
   v_3(n!)\le 2v_3(t),\qquad n\le6v_3(t)+2,
   \qquad t\ge3^{\lceil v_3(n!)/2\rceil}.
   \]

Consequently, for n>=3, a distance s=t^2-1 of this form satisfies

\[
4(s+1)>(n-3)^2.
\]

The first two bounds are explicit certificates, not claims of optimal constants.

**Proof idea:** For 3 not dividing t, find a simultaneous nonsquare
witness among the prime factors of 2t-3 or 2t+3. If 3 divides t,
the factorial valuation in a sum of two squares gives the bound.

#### Proof when 3 does not divide t

Choose L=2t-3 if t is odd and L=2t+3 if t is even. Then L is positive,
L=3 mod 4, and gcd(t,L)=gcd(t,3)=1. Its factorization therefore contains a
prime q=3 mod 4 to odd exponent, and q does not divide t. Modulo q,

\[
t\equiv\pm3/2,\qquad 2-t^2\equiv-1/4.
\]

Both -t^2 and 2-t^2 are nonzero negatives of squares, hence nonsquares
modulo q. If q<=n, the Brown equation gives m=+1 or -1 modulo q, while
w^2=m-t^2+1 is respectively 2-t^2 or -t^2. This is impossible by A10.1.
Thus n<q<=L, proving the stated parity bounds.

#### Proof when 3 divides t

Factor exactly:

\[
n!=(w^2+t^2)(w^2+t^2-2).
\]

The second factor is w^2+1 modulo 3 and is a 3-adic unit. In the first
factor there is no cancellation between the two square terms at 3:

\[
v_3(w^2+t^2)=2\min(v_3(w),v_3(t))\le2v_3(t),
\]

with the obvious interpretation for w=0. Indeed, after removing their
common 3-power, a sum of two squares with at least one unit is 1 or 2
modulo 3. This proves the valuation inequality. Since floor(n/3)<=v_3(n!),
we obtain n<=6v_3(t)+2. Put v=v_3(t)>=1. The elementary inequality
3^v>=3v and t>=3^v now imply n<=2t+2, hence n<2t+3.

The displayed exponential divisibility lower bound for t follows directly
from 2v_3(t)>=v_3(n!). The quadratic distance inequality follows by squaring
2t>n-3 when n>=3.

#### Exceptional-prime consequence

For the close lower-square window, A10.15 gives s=p+1 and p+2<=n. If
p+2=t^2, then t is odd and >=3. The preceding theorem gives
n<2t+3<=t^2<=n, a contradiction. Thus **p+2 is not a square**.
Equivalently, no lower distance s=t^2-1 can lie in the close window
2<=s<n, n>=32. This is a lower-distance result: A10.2 concerns the
opposite, upper-shift family c=u^2+-1 and does not overlap this assertion.


### A10.36 Independent comparison of the coupled tests

The computation applies the new companion criterion and the auxiliary
prime conditions to the same 4326 exact Wilson candidates as A10.29.
Two independent implementations compare every new field. One uses
trial factorization, Euler characters and trial primality; the other
uses a smallest-factor sieve, explicit square-residue sets and sieved
primality. Each also verifies E>r on the relevant companion inputs.

The source is [exceptional_prime_coupling.py](../scripts/arithmetic/exceptional_prime_coupling.py),
and its compact output is [a10-exceptional-prime-coupling.json](../docs/data/a10-exceptional-prime-coupling.json).
The cumulative counts are:

| Inclusive range | Wilson | Old norm | Full companion | Exceptional | M1 prime | M2 prime | M3 prime | M4 prime | M5 prime |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1001–20000 | 981 | 357 | 283 | 157 | 43 | 14 | 6 | 2 | 2 |
| 20001–100000 | 3278 | 1127 | 954 | 505 | 89 | 22 | 13 | 4 | 2 |
| 32–100000 | 4326 | 1517 | 1258 | 671 | 135 | 38 | 21 | 7 | 5 |

The five final pairs are \((274,167)\), \((6950,6101)\),
\((11976,6101)\), \((66598,62927)\), and \((94389,62927)\).
Their existing A10.1 witnesses still exclude each one.

Reproduction (about one minute; it recomputes both baseline tables of A10.29):

```sh
uv run python scripts/arithmetic/exceptional_prime_coupling.py \
  --start 32 --through 100000 --prime-through 1000000 \
  --witness-through 1000 \
  --output docs/data/a10-exceptional-prime-coupling.json
```

The output is deterministic. The report carries the SHA-256 of the script,
of the baseline rows (`72a43949…`, the same as in A10.29), of the complete
coupling rows (`6c406aab…`), of the prime-only rows of A10.37 (`7d9a5a87…`)
and of the lower-distance certificate rows (`9db9ed2c…`). The fields
`norm_pass`, `full_lift_pass` and `least_shift_witness` are taken over from
the A10.29 table; the two coupling methods compare only the new fields.

The full companion condition reduces 1517 old norm survivors to 1258,
and reduces the 797 survivors of norm plus exceptional tests to 671.
The example (n,p)=(66,61) demonstrates the missing unit condition:
p+2=63=3²*7, but -7=2 modulo 3 is nonsquare. It passes both older
filters, has quartic roots modulo 9, and has none modulo 27.

All 4326 original candidates already have an A10.1 witness. These new
conditions therefore add zero finite exclusion coverage beyond the full
existing A10.1 test in that range. The reduced lists are candidates of
necessary filters, not Brocard solutions.

The script also checks 6666 explicit certificates for the lower family
through t=10000 and 30100 exact valuation identities for its 3-divisible
branch. These finite checks supplement the unrestricted written proof.

### A10.37 A Wilson pair whose least A10.1 witness exceeds 107

No claim asserts that 107 bounds the least witness in general: A10.30 found
that bound only for n up to 100000. A targeted extension beyond that range
found the exact Wilson pair

\[
 (n,p)=(119191,115781).
\]

Both p and p+2=115783 are prime. The companion condition passes.
Every A10.1 prime test q<=107 passes, and the report supplies 27 explicit
simple-root certificates for the odd primes in that range. These roots
lift to every q-power. The dyadic branch also passes, as p=5 modulo 8.

Nevertheless the exceptional-prime test fails:

\[
 A\equiv1348\pmod p,
 \qquad A/2\equiv674\pmod p,
\]

and 674 is a nonresidue. The first exceptional failure is therefore p³.
An exact factorial independently reproduces the modular product:

\[
 n!\bmod p^3=18083668938951.
\]

The least full A10.1 witness is 149, so the pair is still excluded once
that larger prime is admitted. This is one targeted example, not an
exhaustive extension of the earlier factorial scan. It demonstrates
independent exceptional-prime information beyond **all powers** of the
fixed small-prime list, even for an actual factorial candidate.

A separate two-method prime-only scan through 10^6 covers 39292 primes
p=5,7 modulo 8. The only observed least-witness values larger than p
are (5,13),(7,19),(13,37). This finite observation is not a theorem that
all larger p have a witness below p. The record witness table and the
46 primes with least witness above 107 are in the data report. This
prime-only scan imposes no factorial Wilson condition.

### A10.38 No uniform finite list of shift primes

**Plain statement:** Every finite set Q of odd primes misses infinitely
many primes p=7 modulo 8: for each such p, -p is a square modulo
every q in Q, so none of those q is an A10.1 witness.

**Proof idea:** For every finite set Q of odd primes, let L=8 times their product.
Dirichlet's theorem gives infinitely many primes

\[
p=-1\pmod L.
\]

Such primes are 7 mod 8, and for every q in Q one has -p=1 mod q.
Thus none of those q can be a simultaneous nonsquare witness. In
particular, no fixed finite collection such as q<=107 excludes all primes
in the exceptional residue classes.

This is deliberately a statement about unrestricted primes p. It does
NOT prove the existence of factorial/Wilson candidates surviving that
list, nor of primes satisfying the new six-prime pattern. Indeed, if 5
is in Q, the constructed p=4 mod 5 makes 3p-2 composite; the first moving
norm certificate then guarantees a different witness below p. Thus the
fixed-list limitation and the moving-prime theorem are compatible.

The explicit p=13 example already refutes the unrestricted assertion
that a simultaneous witness always occurs below p: its least witness is 37.
It is not a counterexample under the full A10.15 constraints; its Wilson
index 17 is outside n>=32 and its companion 15 fails the norm condition.

### A10.39 The even half of the norm family (heuristic)

**Status:** heuristic. The derivation below was written during the merge
review of 2026-12-09 by the reviewing Claude agent. It has a numerical check
and no referee yet, so nothing may build on it.

**Plain statement:** Assume the hypotheses H and C of A10.34 (p a prime that
is 5 or 7 modulo 8, n at least p+2, no A10.1 witness up to n, and the
companion criterion). For an integer j with 0 <= j <= (p-3)/2 put

\[
N_j=p(p+2)-(p-1-2j)^2=4(j+1)p-(2j+1)^2 .
\]

Then every N_j has a prime divisor q_j>n, and N_j=c_j q_j with c_j positive,
odd and less than 4(j+1). In particular, for p>7:

- 4p-1 is prime;
- 8p-9 is prime;
- 12p-25 is a prime, or 7 times a prime with p=5 modulo 7.

A10.34 uses the differences D-x^2 with x=p-2r, which is always odd. This is
the same family with x even, x=p-1-2j. Every actual configuration of A10.15
satisfies H and C, so these are further necessary conditions on its
exceptional prime.

**Proof idea:**

1. N_j is positive because 0<p-1-2j<p, and it is 3 modulo 4 because
   4(j+1)p is divisible by 4 and (2j+1)^2 is 1 modulo 4. It is prime to p
   because 0<2j+1<p.
2. Jacobi symbol. Since N_j is 3 modulo 4, (-p/N_j)=-(p/N_j). Reciprocity
   gives (p/N_j)(N_j/p)=(-1)^((p-1)/2), because (N_j-1)/2 is odd. Also
   (N_j/p)=(-(2j+1)^2/p)=(-1/p)=(-1)^((p-1)/2). So (p/N_j)=1 and

   \[
   \left(\frac{-p}{N_j}\right)=-1 .
   \]

   This step holds for every odd prime p; it needs no condition modulo 8.
3. So some prime q divides N_j to an odd power with (-p/q)=-1. If q divided
   p+2, then (2/q)=(-p/q)=-1, C would apply at q, and the argument of A10.34
   ("Elimination of ramified negative-character factors") would make the
   exponent of q in D-x^2=N_j even. So q does not divide D=p(p+2). From
   D=x^2 modulo q the number x is a unit and (-p-2/q)=(-p/q)=-1: q is an
   A10.1 witness, and H forces q>n.
4. Since q_j>n>p and N_j<4(j+1)p, the cofactor c_j is below 4(j+1). It is
   odd because N_j is. Since N_j<p(p+2)<n^2, the prime q_j is unique and
   occurs once.
5. j=0: c_0 is 1 or 3. If 3 divides 4p-1 then p=1 modulo 3, so 3 divides
   p+2 and (-p/3)=-1, while 4p-1=3q_0 contains 3 exactly once. Step 3
   forbids this. So 4p-1 is prime.
6. j=1: c_1 is 1, 3, 5 or 7. The number 8p-9 is not divisible by 3. If 5
   divides it then p=3 modulo 5, so 5 divides p+2 and (-p/5)=-1, with 5
   occurring exactly once: forbidden by step 3. If 7 divides it then p=2
   modulo 7, and -p=5, -p-2=3 are both nonsquares modulo 7: a witness at
   7<=n, against H. So 8p-9 is prime.
7. j=2: c_2 is odd and below 12. The number 12p-25 is divisible neither by
   3 nor (for p>5) by 5. If 11 divides it then p=3 modulo 11, and -p=8,
   -p-2=6 are both nonsquares modulo 11, against H. If 7 divides it then
   p=5 modulo 7 and -p=2 is a square modulo 7, which nothing above forbids.
   So c_2 is 1 or 7.

**Numerical check (not a proof):**

- The committed test `test_even_norm_family_lemma` in
  [test_exceptional_prime_coupling.py](../tests/test_exceptional_prime_coupling.py)
  checks steps 1–3 without assuming H or C: for every odd prime p<400 and
  every admissible j<8, the Jacobi symbol is -1, and every prime dividing
  N_j to an odd power with (-p/q)=-1 either is an A10.1 witness or divides
  p+2 with C failing there. It also checks the factorizations quoted below.
- A one-off run of the same check during the review covered every odd prime
  p<3000 and j<40 (16,683 pairs), and the residue facts of steps 5–7 for
  every prime 11<=p<200000. Its script is not committed.
- The conclusions of steps 5–7 cannot be tested on an instance. As for
  A10.34, no prime 13<p<=10^6 that is 5 or 7 modulo 8 satisfies H even with
  n=p+2: each has an A10.1 witness below p.
- As filters on the A10.36 table (a one-off count, script not committed): of
  the 671 pairs that pass the companion and exceptional criteria, 128 have
  4p-1 prime and 30 of those also have 8p-9 prime. Of the five final pairs
  of A10.36 only the two with p=62927 remain (251707 and 503407 are prime).
  For p=167, 4p-1=667=23*29; for p=6101, 4p-1=24403=23*1061. In both cases
  23 is the least A10.1 witness of the pair. Every pair in the table is
  already excluded by A10.1, so this adds no finite coverage either.

**What it would add:** two more necessary primes for the exceptional prime,
eight linear forms in all with A10.34, and an explanation of why the pair
(274,167) passes the six forms of A10.34 and still fails A10.1.

**Lean:** none.


## Research decision and evidence boundary

This note establishes a stronger companion test, an explicit
moving-prime mechanism with six necessary primes, and a quadratic lower bound
for a structured distance family. It also shows that the bound 107 on the
least witness, observed for n up to 100000 in A10.30, does not persist
beyond that range. The general estimate from the first
norm polynomial is q<=3p-2; this alone does not force q<=n when
p>n/2. No unconditional exclusion of the A10.15 window is proved. The subsequent
[A10.40–A10.49 continuation](A-chebotarev-window.md) excludes it under
Dirichlet GRH B3.15, with a second proof independent of the new prime table.

In particular, one may not convert a simultaneous character bound for
an integer into a simultaneous prime witness: sign patterns (-1,+1)
and (+1,-1) can multiply to (-1,-1) without either prime factor having
the desired two signs. No such analytic inference is used here.

Written proofs, computation and Lean verification have separate statuses
in the claims database. The compiled Lean statement A10.32 does not
formalize the full local classification or the reciprocity argument.

## Primary sources

None of these sources has a DOI. Each cited item was read in the linked PDF
on 2026-12-09.

- Keith Conrad, *Hensel's lemma*, expository note, University of Connecticut
  (undated; retrieved 2026-12-09): Theorem 2.1 (simple-root lifting),
  Example 2.9 (a unit is a square exactly when it is one modulo an odd
  prime) and Theorem 4.5 (a 2-adic unit is a square exactly when it is 1
  modulo 8). Used in A10.33.
  [Author PDF](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf).
- David Vogan, *Beginning number theory*, course note, MIT (undated;
  retrieved 2026-12-09): pp. 3–4, definition of the Jacobi symbol by the
  prime factorization, and its reciprocity laws. Used in A10.34 and A10.39.
  [MIT PDF](https://math.mit.edu/~dav/euclidC.pdf).
- Steven Charlton, *Primes — Handout 3: Jacobi symbols*, course handout,
  Universität Hamburg (course folder `primes_17`; retrieved 2026-12-09):
  Proposition 3 (quadratic reciprocity for Jacobi symbols). Used in A10.34
  and A10.39.
  [Author PDF](https://www.math.uni-hamburg.de/personen/charlton/teaching/primes_17/handout3_jacobi_symbol.pdf).
- Andrew V. Sutherland (2015), *18.785 Number theory I, Lecture 17:
  Dirichlet characters and primes in arithmetic progressions*, MIT lecture
  notes, 10 November 2015: Theorem 17.1 (Dirichlet's theorem). Used in
  A10.38.
  [MIT PDF](https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf).

These sources support the standard local and reciprocity tools. The
Brocard specializations are proved in this note; they are not attributed
to the references as published statements about these exact configurations.
