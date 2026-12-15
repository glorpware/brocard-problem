# Entire blocks of nonsquares that pass the nearby prime tests

**Scope.** This is an integration of [PRO-10](2026-12-12-pro-10-independent.md)
with [B3.26](2026-12-11-first-prime-matrices.md#1-prime-clusters-in-one-chosen-progression)
and the [weighted count](../../branches/C-brown-index-count.md). Here $\log$ is
natural and $\log_j$ denotes its $j$-fold iterate. No conjectural input is used.

For large $X$ put $L=\log X$, $R=\log L$. Let $n$ be an integer. The box of
side $u$ at $n$ consists of

$$
s(n+i)!+a^2,\qquad 0\le i<u,\quad 1\le s,a\le u
 \tag{1}
$$

with all three parameters integral. The first entry is $n!+1$.

## Two consequences

1. **Many starts, narrow interval.** For every fixed $\eta>0$ and all
   sufficiently large $X$ there are at least
   $X\exp(-R^{1+\eta})$ starts $X/2\le n<X$ with the following properties.
   Take $H=\lfloor R^{1/4}\rfloor$ and
   $u=\lfloor(\tfrac12\log H)^{1/3}\rfloor$.
   Every entry of (1) is a positive nonsquare. Every entry has a square
   root modulo every integer whose prime factors are at most
   $n+u+\lceil R\rceil$. At least $c\min(1,\eta)\log R$ distinct primes
   lie in $(n+u,n+H]$ for an absolute $c>0$.
2. **More primes, wider interval.** For all sufficiently large $X$ one
   can take $H=\lfloor L^{1/4}\rfloor$ and the same formula for $u$,
   require at least $c\log L$ primes in $(n+u,n+H]$, and test through
   $n+u+\lfloor L^{1/3}/(5R)\rfloor$. At least $X\exp(-L^{1/3})$
   starts have all these properties.

In both conclusions there are no primes in $(n,n+u]$. Thus the primes
in the short interval include the first indicated number of exterior
primes for **every** factorial in the box. The endpoints grow with $X$.
In particular, each fixed positive family in PRO-10-L13 is eventually
inside the first box. For every fixed $\eta$ the loss in the depth constant
is eventually smaller than division by $\log_4 n$. The onset can depend on
$\eta$. The full test intervals may be taken pairwise disjoint inside $[X/2,X)$.

This extends the simultaneous family and width in PRO-10. B3.27 already
allows arbitrary signs for a fixed number of consecutive factorials at
the common first exterior primes for $(n+i)!+1$. Its sign control is stronger in that direction.
Here the signs are positive, the number of rows and coefficients can grow
together, and the conclusion includes **all** primes through a given width.
None of these results bounds the first obstructing prime from above.

## Uniform removal of actual squares

For positive integers $s,a\le e^{X/1000}$ there are
$O((\log X)^2)$ indices $X/2\le j<2X$ for which $s j!+a^2$ is square,
with an absolute constant. This is a uniform quadratic specialization
of the counting argument. C7.2 treats fixed polynomials.

To see this, start a block at an integer $N\ge X/2$ and let
$0\le j-N\le N/(12\log(2N))$. For each prime $p\le N$ give it the modulus

$$
q_p=p^{\max(0,v_p(N!)-v_p(2a))}
$$

and weight $\log q_p$. Their total $M$ is at least
$\log(N!)-\log(2a)$ and at most $N\log N$. If $x_j^2=s j!+a^2$, at
least one of $x_j\pm a$ is divisible by $q_p$, since the smaller valuation
is at most $v_p(2a)$. Choose the sign of $x_j$ to make $x_j\equiv a$
at 2. At every prime label the resulting integer by one matching sign
in $x_j\equiv\pm a\bmod q_p$, always using plus at 2.

For distinct indices the absolute values differ. Agreement of labels
makes $x_j-x_{j'}$ divisible by the product of the agreeing moduli.
The weighted inner product of two sign vectors is at most

$$
2\log|x_j-x_{j'}|-M
 \le N/12+\log(4(s+a^2))+\log(2a)<N/8,
$$

since $j!\le N!\exp(N/12)$. The shared coordinate has weight at least
$\lfloor N/2\rfloor\log 2-\log(2a)>N/4$ for large $X$.
The squared norm of the sum of $K$ vectors lies between $K^2N/4$
and $KM+K(K-1)N/8$, so $K\le8\log N$. Blocks of
$1+\lfloor X/(24\log(4X))\rfloor$ consecutive indices suffice to cover
the range in $O(\log X)$ blocks. This proves the bound, including the
loss at primes dividing $2a$. In particular excluding every start at which
**any** entry of (1) is square costs $O(u^3 L^2)$ starts.

## A common progression for the entire box

Allow any integer $H\to\infty$ with $H\le L^{1/4}$, and the same $u$
as above. Let $Y$ be an integer with

$$
H\le Y\le L^{1/3}/(5R),\qquad C\le k\le H^{1/32},
$$

where $k$ is an integer and $C$ exceeds the absolute threshold in B3.26.
We construct at least

$$
X\exp\lbrace-O(kH(\log H)^2+Y\log Y+k^5+kR)\rbrace
 \tag{2}
$$

starts with all tests through $n+Y+u$, no prime in $(n,n+u]$,
and $\gg\log k$ primes in $(n+u,n+H]$. All constants are absolute.
Take the exceptional factor $B$ of B3.26 at scale $X/2$ **before**
choosing a congruence class. It is 1 or a prime $\gg R$ by the choice in
the proof of that claim. In particular $u=o(B)$ when $B$ is prime.

### 1. Offsets with even exceptional valuation

For a multiple $h$ of 8 with $H/64\le h\le H$ put $r=h-i-1$ and

$$
C_{h,i,s,a}=r!\big(a^2r!+(-1)^{h-i}s\big).
$$

All $r$ tend to infinity and $r\gg H$, so these integers are positive.
For $p=n+h$ prime, Wilson's theorem gives
$(n+i)!\equiv(-1)^{h-i}/r!\pmod p$. Thus (1) has the same quadratic
character as $C_{h,i,s,a}$. We need $\gg H$ candidate offsets $h$.
If $B=1$ all are candidates. For prime $B$ require
$h\not\equiv1\bmod B$ and $v_B(C_{h,i,s,a})$ even for **every** entry.

* If $B>H/16$, take multiples of 8 in $[H/64,H/32]$, so $r<B$.
  For fixed $(i,s,a)$ discard the $h$ for which $B$ divides the second
  factor. For consecutive discarded $r$ at distance $d$, the parity
  sign is constant and $s,a$ are units modulo $B$. Therefore
  $(r+1)\cdots(r+d)\equiv1\bmod B$. For each $d\le H^{1/3}$ there
  are at most $d$ starts by the degree bound over the field, with no
  repeated residues. Larger gaps number at most $H^{2/3}$ by total
  length. Thus the loss over the box is $O(u^3 H^{2/3})=o(H)$.
* If $B\le H/16$, use full blocks $[tB,(t+1)B)$ contained in
  $[H/4,H]$. There are at least $3H/(4B)-2\ge10$ consecutive such
  blocks. A positive absolute fraction have $t+v_B(t!)$ even.
  In fact, pair successive blocks disjointly. Their parities differ
  except possibly when $B\mid t+1$ for the first index of a pair.
  Among $J$ consecutive indices this spoils at most $J/B+1$ pairs.
  In each even block retain multiples of 8 with $tB+u+1\le h<(t+1)B$.
  This gives $\gg B$ choices per block, avoids residue 1, and puts
  all the $r$ in that same block. Then $v_B(r!)=t+v_B(t!)$ is positive
  and even, and $a^2r!+(-1)^{h-i}s$ is a unit.

This second case is needed for the wider interval. Deleting a prime from
the modulus without controlling its valuation could change the signs.

### 2. Choose a translate by averaging

Let $D$ be the product of all the $C_{h,i,s,a}$ on the candidates,
so $\log D\ll H^2(\log H)^2$. For the moment use the potentially large
modulus $M_0$ equal to 8 times every distinct odd prime dividing $D$
except $B$. Choose $b_0$ uniformly modulo $M_0$ with $b_0\equiv1\bmod8$.
For each fixed $h$ the probability that $b_0+h$ is a unit is

$$
\prod_{\substack{q\mid M_0\cr q>2}}\left(1-\frac1q\right)
 \gg 1/\log H,
$$

where products indexed by $q$ here are over primes. For a short proof,
put $z=H^4$ and $\sigma=1+1/\log z$. The inverse product through $z$
is bounded by

$$
\zeta(\sigma)\exp\left(\sum_{q\le z}\frac{\log q}{(q-1)\log z}\right)
 \ll \log z .
$$

Use $1-e^{-x}\le x$ for each factor, $\zeta(\sigma)\le1+\log z$,
and partial summation with $\sum_{q\le x}\log q=O(x)$.
For the last estimate, primes between $m$ and $2m$ divide
$\binom{2m}m\le4^m$, and summing over powers of two suffices.
Above $z$, $\sum_{q\mid D,\thinspace q>z}1/q\le\log D/(z\log z)=o(1)$.

Given the unit condition, $b_0+h$ is uniform among the odd-component
unit classes and equals 1 modulo 8. At any prime $p\equiv b_0+h\bmod M_0$
larger than $B$ and not dividing $D$, reciprocity gives

$$
\left(\frac{C_{h,i,s,a}}p\right)
  =\prod_{\substack{q\mid C_{h,i,s,a}\cr q\ne2,\thinspace q\ne B}}
   \left(\frac{b_0+h}q\right)^{v_q(C_{h,i,s,a})}.
$$

The vector of the $u^3$ right sides is a homomorphism on the product
of the odd unit groups. The fraction in its kernel is at least
$2^{-u^3}$. Thus one translate makes at least
$\gg H 2^{-u^3}/\log H$ offsets units with all signs positive.
This exceeds $k$ for large $H$. Linearity of expectation suffices.
No independence between offsets enters.

The restriction $p>B$ in the preceding display can be relaxed to
$p\ne B$ when $B$ is prime. All the applications below have $p>B$
since B3.26 supplies $B\le X/2$.

### 3. Shorten the modulus and cover the other positions

Keep any $k$ of these good offsets. Reduce $M_0$ to its divisor $M_1$
using just their factors, still including 8 and excluding $B$.
Keep $b_0$ modulo $M_1$. All the chosen signs persist and
$\log M_1\ll k H(\log H)^2$. Also $D<X/2$ eventually. Thus a hit prime
above $n$ cannot divide any of the original factors.

For each unchosen position $1\le v\le Y+u$ choose a distinct prime
$q_v\in(Y^2,Y^3]$ not dividing $BD$. The prime number theorem gives
$\gg Y^3/\log Y$ primes in that interval. At most
$1+O(H^2(\log H)^2)$ are forbidden. Impose

$$
n\equiv b_0\bmod M_1,\qquad n\equiv-v\bmod q_v
$$

and call the combined class $b\bmod M$. All these $n+v$ are composite
on our range since $q_v<n$. For chosen $h$, $b+h$ is a unit modulo
$M$ since $0<|h-v|<q_v$. The offsets form an admissible tuple.
Indeed all primes up to $k$, other than possibly $B$, divide $M_1$
because $r!\mid C_{h,i,s,a}$ and $r>k$. The shifts omit $-b$ at each
of these primes and omit 1 at $B$ when present. At larger primes their
cardinality suffices.

Now $(M,B)=1$ and

$$
\log M\ll k H(\log H)^2+Y\log Y,\qquad
 \log M\le o(L^{1/3})+3(Y+u)\log Y\le(1/5+o(1))L^{1/3}.
$$

The choices $h\le H$ and $k\le H^{1/32}$ meet the offset and tuple
bounds of B3.26 at scale $X/2$. Apply it to obtain
$\gg(X/M)e^{-C k^5}L^{-k}$ starts with $\gg\log k$ prime hits.
They are all above $n+u$, and each has nonzero square residues for
all entries by step 2. At an odd prime these lift to every power
because the derivative is a unit.

For each entry, at primes $p\le n+i$ not dividing $2a$, lift the
simple root $a$. For $p\mid2a$, write $e=v_p(a)$. The factorial
contains $p^{2e+3}$ uniformly for large $X$, since $p\le 2u$
and $e=O(\log(2u))$. Divide the entry by $p^{2e}$ and lift the unit
square residue at odd $p$. At 2 the quotient is 1 modulo 8, hence
is a square to all depths by successive bit lifting. Multiplying
the root back by $p^e$ is allowed. The Chinese remainder theorem
now gives every required modulus. The uniform removal bound above
is negligible compared with the count, proving (2).
Moreover all selected starts lie in a single residue class modulo $M$.
Since position 1 is blocked, $M\ge q_1>Y^2>Y+u$. The intervals
$[n,n+Y+u]$ are disjoint, and discarding at most one at the right
endpoint does not change the estimates.

### 4. Parameters

For the narrow interval take $Y=\lceil R\rceil$,
$H=\lfloor R^{1/4}\rfloor$, $k=\lfloor R^\delta\rfloor$ with
$\delta=\min(1/256,\eta/2)$. The exponent in (2) is
$o(R^{1+\eta})$, and $\log k\sim\delta\log R$.
For the wider interval take $Y=\lfloor L^{1/3}/(5R)\rfloor$,
$H=\lfloor L^{1/4}\rfloor$, $k=\lfloor H^{1/32}\rfloor$.
Here $\log M\le(1/5+o(1))L^{1/3}$ and $Ck^5+kR=o(L^{1/3})$.
Use the count immediately before removing actual squares to keep
the leading constant below 1. This proves both conclusions.


## The upper neighbor survives simultaneous power tests

One can impose the following extra conditions simultaneously with each
of the two conclusions above by changing the progression. This combines
the exterior-prime tests with [PRO-04](2026-12-12-pro-04-square-neighbor.md).
There is an absolute $c_0>0$ such that, writing
$g=\lfloor c_0\log H\rfloor$, the following holds for every $0\le i<u$
and $1\le s,a\le u$. Set $G=s(n+i)!/a^2$, which is an integer for
large $X$, $E=v_2(G)$ and

$$
K=2^{E-4}\prod_{3\le\ell\le g,\ \ell\ {\rm prime}}
       \ell^{v_\ell(G)-1}.
$$

For every positive integer $k$ with all prime factors at most $g$,
the equation

$$
4 T^k(T^k-1)=G \tag{3}
$$

has roots modulo **every** integer supported up through the stated
width **if and only if** $k\mid K$. It never has an integer root.
In particular at the start
itself both the quartic and all the indicated higher upper-neighbor
tests pass. This does not impose a common bounded representative or the
exact global allocation of factorial prime powers.

### Extra conditions on the candidate offsets

Include also $r!$ as a character test for every $i$, where $r=h-i-1$
as before. Its exceptional valuation is already even. These factors
can be included in $D$ without changing the order of its logarithm.
Take $c_0$ small enough that $u\le g$, $g<B$ if $B$ is prime,
and

$$
A=8\prod_{3\le\ell\le g,\ \ell\ {\rm prime}}\ell\le H^{1/8}
$$

for large $H$. This is possible by the bound on $B$, $\log H\le R/4$
and the elementary prime estimate in step 2. First take the candidates
of step 1. Before any pigeonhole step, discard offsets for which some
$d_t=h-t$, $1\le t<u$, is prime, is divisible by $B$ when prime,
is divisible by $q^2$ for a prime $q>g$, or has no prime divisor
exceeding $g$. Here the second exclusion concerns a prime $B$.
For each $t$ the first three exclusions cost
$O(H/\log H+H/g+1)$ by the prime number theorem, $B>g$ when
present, and $\sum_{q>g}H/q^2=O(H/g)$. For the last, the number
of integers up to $H$ with all prime factors at most $g$ is at most

$$
H^{1/2}\prod_{q\le g}(1-q^{-1/2})^{-1}
 \le H^{1/2}\exp(O(\sqrt g)).
$$

The first bound sums $\sqrt{H/d}$ over such integers, and the second
uses $\sum_{j=2}^{g}j^{-1/2}=O(\sqrt g)$. All deletions together
cost $o(H)$. Each remaining $d_t$ has a prime $q_t>g$ of exponent
one, distinct from $B$, and these primes are private to their respective
$d_t$ since the differences are below $u$. Put $r_i=h-i-1$ and
$r_\ast=h-u$. Each $q_t\le r_0/2$ by compositeness. There are no primes
in $(r_\ast,r_0]$.

Then pass to a most frequent residue $h_0\bmod A$ among
them. At least $\gg H^{7/8}$ remain. Pigeonholing **after** step 1
avoids any equidistribution assumption on the exceptional valuations.

Choose $b_0\equiv -1-h_0\bmod A$ and average on all other components
of $M_0$. Here $A\mid M_0$ since $r>g$. For each of these offsets the
unit probability is still $\gg1/\log H$. A hit prime $p$ satisfies
$p\equiv-1\bmod A$. Thus $(2/p)=1$, and quadratic reciprocity for
odd $q\ne p$ gives $(q/p)=(-p/q)$, which is 1 for $q\le g$.
On the remaining odd components other than $B$, the residues
$-(b_0+h)\bmod q$ are again independent uniform units **for fixed**
$h$, conditional on the unit condition.

We want the prescribed signs $(r_i!/p)=(-1)^i$ together with
$(C_{h,i,s,a}/p)=1$ for every entry. For this one fixed $h$ the
following assignment demonstrates that the prescribed sign vector
is in the image of the character homomorphism.

1. Initially give each prime through $r_\ast$ sign $+1$, disregarding
   $B$. Switch each $q_t$ to $-1$, making every $d_t$ negative in
   character. Choose a spare prime $r_0/2<q_0\le r_\ast$ other than $B$
   by the prime number theorem. Its sign can be used to set
   $(r_0!/p)=1$, since it occurs once in each factorial and in none
   of the $d_t$. Removing the $d_t$ successively gives the desired
   factorial signs.
2. Factor the second term of $C_{h,i,s,a}$ as
   $s V$, where $V=a^2r_i!/s+(-1)^i$. For large $H$ every prime
   through $r_i$ divides $r_i!/s$, as does 4. Indeed for primes at
   most $u$ the factorial exponents exceed the exponents in $s$ by
   at least two, and larger primes cannot divide $s$. Thus all prime
   divisors of $V$ exceed $r_\ast$ and $V\equiv(-1)^i\bmod4$.
   Assign the sign $(-1/q)$ to every available prime $q>r_\ast$.
   This is consistent across entries. The omitted $B$ has even
   valuation in $V$ by step 1 of the original construction, and
   $s$ has sign 1. Hence $(V/p)=(-1/V)=(-1)^i$ in Jacobi notation,
   making every $C_{h,i,s,a}$ positive in character.

The available signs can all be prescribed because the variable
components are full unit groups and the primes up through $g$ retained
sign $+1$. The prescriptions for different offsets need not agree.
For fixed $h$ the nonempty fiber of the $u^3+u$ characters again has
conditional probability at least $2^{-u^3-u}$. Averaging therefore retains

$$
\gg H^{7/8}2^{-u^3-u}/\log H
$$

offsets for some translate. This exceeds $H^{1/32}$ eventually.
Keep $k_{\rm tuple}$ of them with the tuple size of step 4, shorten
the modulus and block the other positions as in step 3. The factor
$A$ persists, since the retained factorials still contain all its odd
prime factors. The counts, the box tests and the nonsquare removal
are unchanged.

### Extraction of powers

At an exterior hit prime $p$ we have $p\nmid G$ and $1+G$ is a
nonzero square since $a^2(1+G)$ passed the test. For $k\mid K$, both roots of
$4Y(Y-1)=G$ are nonzero and simple. Every odd prime factor of $k$
is absent from $p-1$, and $v_2(p-1)=1$. For odd $k$ every nonzero
residue is a $k$-th power. For even $k$ use
$(n+i)!\equiv(-1)^i/r_i!$ modulo $p$. Its character is positive by
the factorial signs and $p\equiv3\bmod4$. As $s\le g$, also $G$
is a square. Thus the product $-G/4$ of the two roots
is a nonsquare. Exactly one root is a square, and every square is a
$k$-th power by cyclicity. In both cases the corresponding root
of (3) lifts since $p\nmid k$.

At any interior prime $p\le n+i$ lift the root near 1 of
$Y(Y-1)=G/4$. Its distance to 1 has valuation $v_p(G/4)$.
If $p$ is odd, the $p$-th power map sends $1+p^b\mathbb Z_p$
onto $1+p^{b+1}\mathbb Z_p$ for $b\ge1$. Indeed the polynomial
$((1+p^b z)^p-1)/p^{b+1}$ is integral and equals $z$ modulo $p$,
so every target lifts by the unit derivative. The same proof at 2
works for $b\ge2$. The remaining part of the exponent, coprime to $p$,
is handled by simple lifting at 1. The exponents in $K$ are just small
enough for these extractions, since at two the starting valuation is
$E-2$. Apply the Chinese remainder theorem for each modulus.
An integer solution would make $s(n+i)!+a^2=a^2(2T^k-1)^2$,
already excluded.

### Why the exponent range is exact

If a prime $\ell\le g$ exceeds its allowed exponent in $k$, the
test modulo $\ell^{v_\ell(G)+1}$ fails. For odd $\ell$ put
$e=v_\ell(G)\ge1$. Then $\ell^e\mid k$. A multiple of $\ell$ for $T$
would give valuation at least $k>e$. For a unit, $T^k\equiv1\bmod\ell$
would imply $T^{k/\ell^e}\equiv1\bmod\ell$ by the Frobenius identity.
Raising back to $\ell^e$ then gives $T^k\equiv1\bmod\ell^{e+1}$,
also impossible.

At two assume $E\ge7$, as holds uniformly here. If $v_2(k)>E-4$,
odd $T$ would give $v_2(T^k-1)\ge v_2(k)+2>E-2$ by repeated
squaring. Even $T$ would require $k\mid E-2$, whereas
$k\ge2^{E-3}>E-2$. This proves necessity. The classification is
restricted to exponents with no prime factor exceeding $g$.

## Audit of the original distribution step

The theorem above uses the progression result B3.26. The following
independent check also addresses PRO-10 §4.8.4 with the original tuple
and its exceptional-prime choice. At (U14) one needs common endpoints
for the different moduli at each fixed offset. The displayed (7.2) of
Ford et al. controls a sum of absolute values **at a fixed endpoint**.
Their (7.3) has a sum of individual suprema. The numerical summation
in PRO-10 would need a stronger reading of (7.2) to pass directly
between those displays. Here is a route that keeps the endpoint fixed.
It does not dispute the cited distribution theorem.

Use $T$ as in (U7), $Z=T\log^4 T$, $V=T^{5/12}$.
Take (7.2) for $1<r<D_0=\exp(2c_0\sqrt{\log T})$, with the
zero-free exception removed. As explained in PRO-10 §4.8.3, the same
estimate applies after excluding **any** prime factor of the exceptional
primitive conductor. Indeed every induced character has modulus divisible
by that conductor. In the original tuple a prime factor outside $Q$
exists by the lower bound on the conductor and $v_2(Q)=3$.
For B3.26 itself the original choice of the largest such factor in
Ford et al. suffices. Here and below $B=1$ if no exception is present.

Write $\psi(z;v,b)$ for the sum of von Mangoldt weights in the residue
class, $\psi(z)$ for the unrestricted sum and $\psi(z,\chi)$ for the
twisted sum. At each fixed $2\le z\le Z$ character orthogonality gives

$$
\begin{aligned}
 &\sum_{\substack{v\le V\cr(v,B)=1}}\max_{(b,v)=1}
 \left|\psi(z;v,b)-\frac{\psi(z)}{\varphi(v)}\right|\\
 &\quad\ll V\log^2 Z+
 \log(2V)\sum_{\substack{1<r\le V\cr(r,B)=1}}
 \frac1{\varphi(r)}\sum_{\chi\bmod r}^{\ast}|\psi(z,\chi)| .
\end{aligned}
$$

The star denotes primitive characters. The conductor-one contribution
cancels the main term. Passing from an induced character to its
primitive character loses only prime powers over primes dividing $v$,
at most $O(\log^2 Z)$ per character before averaging. For a fixed
primitive character sum $1/\varphi(rh)$ over multiples of $r$ using
$\varphi(rh)\ge\varphi(r)\varphi(h)$ and
$\sum_{h\le V}1/\varphi(h)\ll\log(2V)$. The latter follows by
expanding $h/\varphi(h)=\sum_{d\mid h}\mu^2(d)/\varphi(d)$
and using convergence of $\prod_q(1+1/(q(q-1)))$.

By (7.2) the inner conductor sum below $D_0$ is
$\ll T\exp(-c_0\sqrt{\log T})$. For $D\le r<2D$, $D\ge D_0$,
use Akbary–Hambrook's Theorem 1.2 with $x=Z$ and cutoff $2D$.
Divide their bound by $D$ to obtain

$$
\ll (Z/D+Z^{1/2}D+Z^{2/3}\sqrt D+Z^{5/6})(\log Z)^{7/2}.
$$

For $D\le V$ the last three powers of $T$ are at most $11/12$.
After summing dyadically, subtracting higher prime powers at cost
$O(V\sqrt Z\log^2 Z)$ and absorbing logarithms, partial summation
gives (U14) for prime counts with some $c_2>0$. Indeed one can bound
the sum of the maxima of the integrals by integrating the sum of the
maxima of the absolute discrepancies. The estimate is uniform for
each fixed endpoint. The two endpoints for each $L_i$ in (U13)
are independent of $d$, as required. This argument also supplies
the common-endpoint bound (3) used to establish B3.26.

## Sources and proof status

These are informal AI arguments. No numerical onset or formal verification
is claimed. The analytic input in B3.26 uses the following statements.

* K. Ford, B. Green, S. Konyagin, J. Maynard and T. Tao (2018),
  [Long gaps between primes](https://arxiv.org/pdf/1412.5029#page=32),
  *J. Amer. Math. Soc.* 31, 65–105, Definition 2, Lemma 7.1, Corollary 6
  and Lemma 7.2 with (7.2)–(7.3), preprint pp. 31–33.
  Their proof takes the Corollary 6 parameter to be
  $\exp(c_1\sqrt{\log(X/2)})$, giving $B\gg R$ when prime.
* J. Maynard (2016), [Dense clusters of primes in subsets](https://compositio.nl/Content/prize2018_maynard.pdf#page=3),
  *Compositio Math.* 152, 1517–1554, DOI
  [10.1112/S0010437X16007296](https://doi.org/10.1112/S0010437X16007296),
  equation (2.1), Hypothesis 1 and Theorem 3.1, pp. 1518–1519.
  Only the first conclusion is needed.
* A. Akbary and K. Hambrook (2015),
  [A variant of the Bombieri–Vinogradov theorem with explicit constants and applications](https://arxiv.org/pdf/1309.2730#page=2),
  *Math. Comp.* 84, 1901–1932, DOI [10.1090/S0025-5718-2014-02919-0](https://doi.org/10.1090/S0025-5718-2014-02919-0), Theorem 1.2, (1.1), preprint p. 2.
  This mean value estimate is used in the audit.
* The prime number theorem bounds the excluded prime offsets and supplies
  the blocking and spare primes. B3.26 also uses it for prime density.
  See NIST [DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3).
  For reciprocity see [DLMF §27.9, (27.9.1)–(27.9.3)](https://dlmf.nist.gov/27.9).
