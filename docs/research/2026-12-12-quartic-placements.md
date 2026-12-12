# Quadratic placements and a prescribed quartic character

**A common test for PRO-01 and PRO-05.** Let $n\ge8$ and let
$N=n!/4=DT^2$ with $D>1$ squarefree. Suppose $a(a+1)=N$.
At every prime through $n$ mark which of $a,b=a+1$ it divides,
writing $x_p=0$ for $a$, $x_p=1$ for $b$. Put $B=\operatorname{sf}(b)$
and $K=\mathbb Q(\sqrt{-D})$. Let $C$ be the **ordinary maximal**
ideal class group of this imaginary field.

* The upper squareclasses passing the exact quadratic placement test
  of [PRO-05, §1](2026-12-12-pro-05-higher-reciprocity.md) are in
  bijection with the quadratic characters of $C$ killing the primes
  over every $p\le n$. Include the trivial character. Equivalently
  these are the classes of a binary kernel with the dyadic row of
  [PRO-01, §13](2026-12-12-pro-01-quadratic-rank.md) and no extra
  column at 2.
* The character $\chi_B$ attached to an actual solution must have a
  square root $\lambda$ on $C$ whose value at 2 is trivial. On an odd
  ramified or split prime $p\le n$, at either prime above it, one must have
  $$
           \lambda(\mathfrak p)=\left(\frac2p\right)^{x_p+x_2}.       \tag{1}
  $$
  This specifies a sign even before the factors have been reconstructed.
  For $B>1$ the character has order exactly four. For $B=1$ the
  construction still works, now with order dividing two.
* Test (1) is linear, **including variation of $B$**. Its kernel above
  $B=1$, retaining the lift and the dyadic bit, is exactly the full
  kernel of PRO-01 with the extra dyadic row. This explains why the
  extra column can be necessary even though the upper squareclass
  always divides $D$. It also gives exact counts of the patterns
  detected by (1).

The distinction from the order-eight example of PRO-05 at 40 is
important. That example tests integrality in the **real** field.
Here a quartic character in the **imaginary** field reads placement
data. The term "quartic" in PRO-05 §2 refers to a third test using
characters of residue fields. We give an implementation of (1)
using only one rational conic point per nontrivial upper class,
explain its relation to the real conic method and discuss limitations.
This is AI-written informal mathematics. None of the structural
arguments requires abc, an announcement or a search bound.

## 1. Which local product conditions cost anything?

Use $e_p=v_p(N)$, so $e_2\ge5$ in the main result. Throughout,
$\operatorname{sf}$ takes the positive squarefree part of a positive
integer. For a placement put
$$
 B=\prod_{e_p\ {\rm odd}}p^{x_p},\qquad A=D/B.
$$
The quadratic test $Q$ requires $B$ to be a local unit square for
each lower block and $-A$ to be a local unit square for each upper
block. At odd $p$ use the Legendre symbol, and at 2 require the unit
to be 1 modulo 8. This is precisely PRO-05's test at $n\ge8$.
When the placement is unspecified we ask for at least one such vector.

For **all** $n\ge4$, using the small dyadic rows in the source
when necessary, one may impose both
$$
              Bv^2-Au^2=1,\qquad uv=T                             \tag{2}
$$
independently at every prime $p\le n$, with that common placement,
without changing $Q$. In particular the elementary fourth power
test in PRO-05 is not subsumed by this strengthening.

Indeed solve $Y(Y-1)=N$ in $\mathbb Z_p$ reducing to 1 for a lower
block and to 0 for an upper block. Both roots modulo $p$ are simple.
In the first case $v^2=Y/B$, and in the second $u^2=(Y-1)/A$.
The table is exactly what makes this a unit square. At 2 if
$e_2=2$ the even factor is 4 modulo 8. If $e_2=1$ the table
requires $B-A=1\bmod8$. Then $B(B-1)\equiv AB\equiv N\bmod8$
because $T$ is odd. The unique root of the required parity modulo
8 is $B$. In each case divide $T$ by the chosen unit to get the
other coordinate. The valuations and both equations follow.
Conversely PRO-05-L1 applies upon forgetting the product.
The real place allows the positive pair given by the positive
quadratic root.

By contrast, impose (2) also at **every** $p>n$. Then $4N+1$ is a
square at every finite prime, so has even valuation everywhere and,
being positive, is $m^2$ for a positive integer $m$. Let
$a_0=(m-1)/2$, $b_0=a_0+1$. The upper coefficient is necessarily
$\operatorname{sf}(b_0)$. Otherwise $b_0/B$ and $-a_0/B$ are both
nonsquares in $\mathbb Q$, as is their product $-N/B^2$. An odd prime
$p>n$ can be chosen making both nonresidues by independence of the
two quadratic characters and Dirichlet's theorem. Neither possible
value $b_0,-a_0$ of $Y$ would give $v$.

Even this statement about coefficients does not identify a common
**integer** placement. At $n=7$ take $(A,B)=(35,1)$ and move just
$3^2$ to the lower side. At 3 take $v^2=-35$ and $u=6/v$.
Everywhere else the true solution $u=1,v=6$ works. The imposed
integer products would give $u=3,v=2$, failing even modulo 5.
At $n=22$ both placements in PRO-05-L3 admit (2) separately at
all support primes, yet neither satisfies the two fourth power rows.

## 2. The exact quadratic spaces

Write $P_j$ for the odd primes $p\le n$ outside $D$ satisfying
$2^j\mid p-(D/p)$, for $j=2,3$, and $f_j=\prod_{P_j}p$.
Thus $P_2$ contains exactly the odd split primes of $K$ in range,
and $P_3$ selects those also having $(2/p)=1$. Both statements
follow by taking $p\bmod8$. On the squarefree products of the primes
ramified in the **real** field $\mathbb Q(\sqrt D)$, let $W_{f_j}$
impose these binary tests.

1. For odd $p\mid D$, the word $d$ must be a square in
   $K\otimes\mathbb Q_p$. Equivalently test $d$ modulo $p$ if
   $p\nmid d$, and $-(D/p)(d/p)$ otherwise, with exact integer divisions.
2. For $p\in P_j$ require $(d/p)=1$.

These are [B5.12](../../branches/B-order-ranks.md). Locally a rational
squareclass becomes trivial in the quadratic algebra exactly when it
is 1 or $-D$ over the base, as is seen by squaring $r+s\sqrt{-D}$.
Let $[d]_2$ denote the class over $\mathbb Q_2$ and set
$$
 \begin{split}
 Y_j&=\{d\in W_{f_j}: d\mid D,\ [d]_2\in\langle -D\rangle\},\\
 Z_j&=\{d\in W_{f_j}:[d]_2\in H_D\},\\
 H_D&=\begin{cases}
       \langle 2\rangle & D\equiv7\bmod8,\\
       \langle -D\rangle & \text{otherwise}.
      \end{cases}
 \end{split}                                                     \tag{3}
$$
In particular $Y_j=Z_j$ unless $D\equiv7\bmod8$.
At odd $D\equiv3\bmod8$ the extra column at 2 is killed by the
dyadic row.

**Projection and fibers.** The $Q$ projection onto $B$ is exactly
$Y_2$. At odd ramified primes this is the defining test. At odd
unramified primes the two coefficients $B,-A$ have product $-D$.
If $p$ is inert, exactly one test passes. If $p$ splits, both must
pass and then the choice is free. At 2 the admissible classes are
$B=1$ locally for a lower block and $B=-D$ locally for an upper
block. When $2\mid D$ these classes have different valuation
parities, so the bit agrees with the prescribed coefficient. Both
choices work together exactly when $D\equiv7\bmod8$. It follows
that each $B\in Y_2$ gives exactly
$$
                 2^{|P_2|+[D\equiv7\bmod8]}                        \tag{4}
$$
placements, where square brackets in an exponent mean an indicator.
In fact the whole placement space is binary linear. At inert $p$
the bit records $(B/p)$, and the dyadic bit records which of the
two classes holds when it is forced.

For the additional PRO-05-L2 fourth power rows at $p\mid D$,
$p\equiv1\bmod4$, the matrix on the free columns of (4) is
independent of $B$. Its entry at $q$ is
$\lfloor e_q/2\rfloor(1-(q/p))/2\bmod2$. Switching the side of
$p$ replaces variables by their complements and changes only the
right hand side. Thus the number of placements above a given
$B$ after those rows is either zero or (4) divided by two to
the matrix rank. We do not assume that the right hand sides of
that test depend linearly on $B$. Compare the more extensive
prime-block tests [N4.31–32](../../branches/N-factorial-norm-sieve.md).

**Imaginary genus description.** For $j=2,3$, let $S_j\subset C$
be generated by all ramified prime ideals, all primes above 2,
and the primes above $P_j$. Then
$$
          Y_j\simeq\operatorname{Hom}(C/S_j,\{\pm1\}),\qquad
          d\longmapsto\chi_d\text{ from }K(\sqrt d)/K.                \tag{5}
$$
In $S_2$ one may simply take every prime through $n$, since an
inert prime is principal.

Here is a proof including the change at 2. Genus theory
[Stevenhagen, Theorem 2.1 and §4](https://arxiv.org/abs/1806.06250)
identifies the quadratic characters of $C$ with factorizations
of the fundamental discriminant $\Delta(-D)$ into relatively prime
discriminants, up to interchanging factors. Include $1$.
Exactly one factor is positive. Its squareclass has a positive
squarefree representative $d\mid D$. For odd $D$ the prime
discriminant at 2, if present, is $-4$, so adds no prime to this
representative. Locally at every prime where the character must
be trivial the class $d$ has to become square in $K$. This is
exactly (3) for $Y_j$.

Conversely, take $d\in Y_j$. The extension $K(\sqrt d)/K$
splits at the required primes, and is unramified at every other
finite prime since $d$ is then an odd-place unit. This gives
the stated class character by reciprocity. Positivity distinguishes
the two rational representatives differing by $-D$. This proves
(5) and includes both dyadic splitting and the odd conditions in
one **maximal** imaginary order. It complements
[B5.14–15](2026-12-11-mirrored.md), which do not impose the
factorial dyadic row.

For $B>1$ the factorization is $\Delta(-A)\Delta(B)=\Delta(-D)$.
The ramified primes split in the corresponding genus extension.
It is thus a decomposition of the second kind by Stevenhagen,
Lemma 4.2. In particular the canonical Rédei symbol
$$
                  [-A,B,AB]=0                                    \tag{6}
$$
is defined and vanishes by Proposition 7.10. At $B=1$ the second
slot is trivial. The vanishing in (6) costs nothing after $Q$.
It supplies no general vanishing rule for auxiliary third slots,
as PRO-05-L12 illustrates.

## 3. A Brown index forces a particular restriction on the lift

Write $a=Au^2$, $b=Bv^2$ and $E=K(\sqrt B)$. In $E$ put
$$
          h=1+u\sqrt{-A},\qquad h'=1+v\sqrt B .
$$
We choose the positive real square root of $B$. The identity
$$
          (1+u\sqrt{-A}+v\sqrt B)^2=2hh'                          \tag{7}
$$
gives $h=2h'$ modulo squares. Take
$$
                     L=E\big(\sqrt{2^{x_2}h}\big).
$$
For $B>1$ this is cyclic of degree four over $K$. Indeed the
nontrivial automorphism $\tau$ of $E/K$ sends both displayed
radicals $\sqrt{-A},\sqrt B$ to their negatives, and
$h\tau h=Bv^2$. If $2^{x_2}h$ were a square in $E$, its norm
would be a square in $K$, impossible since $B$ is not. A lift of
$\tau$ sends the last square root to $2^{x_2}v\sqrt B$ divided
by that root, hence its square acts by negation on the root.
For $B=1$ the degree is at most two and $E=K$.

By §2 every prime of $K$ over $p\le n$ splits completely in $E$.
At an odd lower block $h$ reduces to 1. At an odd upper block
$h'$ reduces to 1. Hence $h$ has local squareclass $2^{x_p}$
in either case, by (7). At 2 take the expression corresponding to
the even block. The term added to 1 has valuation $e_2/2>2$
with $v_2(2)=1$. Thus this expression is square by Hensel's lemma.
So $2^{x_2}h$ is locally square at 2. At every odd prime away from
$N$, $h$ is a unit by its norm, and adjoining a square root of an
odd-place unit is unramified. These assertions also apply to $B=1$
by using conjugation over $\mathbb Q$ for the norm.

The field $K$ has no real places. The ordinary class field theorem
therefore gives a character $\lambda$ with fixed field $L$ in the
Hilbert class field, faithful on $\operatorname{Gal}(L/K)$. It
satisfies $\lambda^2=\chi_B$ and is trivial above 2. Formula (1)
follows at odd ramified and split primes by their residue degree
one. At an inert prime the sign is always $+1$ because its ideal
is principal, or because a rational unit is square over the
quadratic residue extension. Both faithful orientations give
exactly the same signs.

## 4. How much freedom remains?

Take the group $\mathcal L$ of triples $(B,x_2,\lambda)$ where
$B\in Y_2$, the dyadic bit is allowed by $Q$, $\lambda^2=\chi_B$,
and $\lambda$ has the required values over 2, the odd ramified
primes and $P_3$. Those are conditions on $S_3$ alone. The odd
ramified bits are prescribed by $B$. Above $P_3$ require the value
1. At $P_2\setminus P_3$ a lift **determines** the bit by (1)
because $(2/p)=-1$. At $P_3$ both choices remain free.
This is a group by multiplication of squareclasses and characters
and addition of bits. Each character has order dividing four.
On projecting to the full placements, including the free bits,
we obtain a binary subspace of the $Q$ space.

One can test the lift by binary linear algebra without choosing
a square root for every candidate. For each of the generating
prime ideals $P$ of $S_3$ let $\sigma(P)$ be the prescribed sign.
Take exactly the binary relations
$$
             \prod P^{z_P}=c^2\quad\text{in } C.                   \tag{8}
$$
Use any half $c$. Impose
$$
                  \prod \sigma(P)^{z_P}=\chi_B(c).                 \tag{9}
$$
These are necessary and sufficient. Indeed $\chi_B$ kills $C[2]$
because ramified ideals generate it, so it admits a square root
in the dual group and the value on the right is independent of
the half. Relative to any such root, (9) says exactly that the
required correction descends to a sign character on the image of
$S_3$ in $C/2C$. It extends by linear algebra. A basis of relations
suffices, since the ratio with the initial root is a sign on each
generator. Both sides of (9) are linear in the unknown binary data
when signs are written additively. The same test with $S_2$ works
if all bits are prescribed.

**Kernel and counts.** There is an exact sequence
$$
          1\longrightarrow Z_3\longrightarrow\mathcal L
              \xrightarrow{B}Y_2                                   \tag{10}
$$
with no surjectivity asserted at the right. For $B=1$ the lift is
quadratic or trivial. If $x_2=0$ it is exactly a character in (5)
for $j=3$, giving the word $d\in Y_3$. If $x_2=1$ then $D\equiv7\bmod8$.
By genus theory write $\lambda=\chi_t$ for a unique positive
$t\mid D$. Since 2 splits in $K$, the dyadic condition gives
$t\equiv1\bmod8$. For odd $p\mid D$ the required value is
$(2/p)$, so $2t$ becomes square locally in $K$ at each such $p$.
The tests above $P_3$ hold for $2t$ as well. This gives
$d=2t\in Z_3$. Conversely an even $d\in Z_3$ at $D\equiv7\bmod8$
has $t=d/2\equiv1\bmod8$. The two odd discriminants of the
squareclasses $t,-D/t$ are coprime and multiply to $-D$,
so $\chi_t$ exists and the tests on $d$ give exactly the required
signs. This identification is multiplicative.

For each $B$ in the image in (10), the number of patterns on
$x_2$ and $P_2\setminus P_3$ is therefore
$$
                   |Z_3|/|Y_2|.                                   \tag{11}
$$
Indeed the number of triples over $B$ is $|Z_3|$, and two lifts
with identical bits differ by precisely a character trivial on
$S_2$. Multiplying (11) by $2^{|P_3|}$ counts the full placements
over this $B$. The dimension of **all** retained patterns, omitting
only the free $P_3$ bits and keeping $B$, is at most $\dim Z_3$.
For any $B$ and fixed admissible $x_2$ with a lift, the count
in (11) with this bit fixed is $|Y_3|/|Y_2|$ by the same argument.
Compare [B5.35–36](../../branches/B-conic-tower.md).

At a solution with $B=1$, the explicit lift of §3 corresponds
under (10) to the word $\operatorname{sf}(2(1+v))$. Indeed (7)
gives the squareclass $2^{x_2}2(1+v)$ in $K$, and every odd prime
outside $D$ appears with even valuation in $1+v$ since
$(v-1)(v+1)=Du^2$. If $x_2=0$, then $v$ is odd and $v-1$ or $v+1$
has valuation one while the other has valuation $e_2-1$.
Thus the word involves the prime 2 only if $D$ is even.
If $x_2=1$ then $v$ is even and the dyadic class of $-D$ is
trivial. Positivity identifies the representative in either case.
If this word is 1, then $(v+1)/2$ is square, so the associated
totally positive unit $v+u\sqrt D$ is itself a square,
by $(v-1)(v+1)=Du^2$. This is precisely where a higher power
or size argument can still be needed. Passing to the kernel
does not by itself exclude an index.

## 5. One conic and the cost of the dyadic row

Fix $B\in Y_2$. Choose a primitive rational conic point in integer
coordinates
$$
          X^2+A Y^2=B Z^2,\qquad X,Z>0,\quad\gcd(X,2N)=1.           \tag{12}
$$
Choose one admissible dyadic bit $w$. We may arrange
$v_2(AY^2)\ge5$ for $w=0$, or $v_2(BZ^2)\ge5$ for $w=1$.
Indeed $Q$ gives rational solubility by PRO-05-L1 and the rational
conic criterion. Use the local points of §1 with $X=1$ through
$n$. A rational parametrization gives simultaneous approximation
at those finitely many places and the real place. More explicitly
use lines through a rational point. Avoid the exceptional parameter
in each open set, approximate the finite local parameters by one
rational number by the Chinese remainder theorem with a variable
prime-to-support denominator for the real approximation, and clear
denominators primitively. The two affine coordinates can be kept
integral at the support, hence $X$ is a unit there. At $B=1$ take
$X=Z=1,Y=0,w=0$.

For $p\in P_2$ let $s^2=B\bmod p$. Choose the sign of $s$ so
$X+Zs$ is nonzero modulo $p$ and set
$$
        L_p=\left(\frac{2(X+Zs)/X}{p}\right).                       \tag{13}
$$
The choice is immaterial when both are units, because
$X^2-BZ^2=-AY^2$ and $-A$ is square there.

**Explicit lift test.** First require $x_2$ to be an admissible bit for $B$ under $Q$.
To get the corresponding patterns of (10), use
a positive squarefree product $t$ of primes ramified in the real
field. Require
$$
 \begin{array}{ll}
 tX\text{ square in }K\otimes\mathbb Q_p
      &p\text{ odd},\ p\mid D,\\
 L_p(tX/p)=1 &p\in P_3,\\
 [tX\,2^{x_2+w}]_2\in\langle -D\rangle .&
 \end{array}                                                       \tag{14}
$$
Here $(tX/p)$ denotes a Legendre symbol. For $p\in P_2\setminus P_3$
read $(-1)^{x_p}=L_p(tX/p)$. All the tests on $t$ and $x_2$ are
affine binary equations. There is no class group computation in
(12)–(14).

To prove the assertion, put $h=X+Y\sqrt{-A}$, $h'=X+Z\sqrt B$.
Identity (7) holds with the leading 1 replaced by $X$. Consider
the fields defined by the square root of $2^{x_2}th$ over $E$.
At odd $p\mid A$ we have $h\sim X$ and at odd $p\mid B$ we have
$h\sim 2X$, where $\sim$ denotes the same local squareclass.
At 2 we have $h\sim 2^w X$. At the split primes in (13) use
$h\sim 2h'$, with the choice of sign there. The extension is
normal over $\mathbb Q$ since conjugating $h$ gives $BZ^2/h$,
in the same squareclass over $E$. Hence either prime of $K$
in a split pair suffices. The two choices of each radical give the same
class in the local algebra by the norm identities. At odd inert
primes through $n$, if $B$ is a local square use $2h'$, and
otherwise $-A$ is a local square and one can use $h$. In either
case take the sign giving a rational unit as $X$ is a unit.
It is square after the unramified quadratic extension. These
computations give exactly (14) and the displayed reading of the
other bits, including the factor $2^{x_2}$ of (1).

At an odd prime away from $N$ the two conjugate factors of $BZ^2$
are coprime locally. A common prime would divide $2X,2Y\sqrt{-A}$,
so primitivity would fail. Each valuation is even, giving
unramifiedness. At 2 (14) gives splitting. Conversely all possible
lifts are obtained this way. For $B>1$ take $r=\pm 2^w$, choosing
the sign so that $\pm X\equiv1\bmod4$. At 2 the radicand $rh$
then has the squareclass of a rational unit congruent to 1 or 5
modulo 8. This gives a split or unramified extension even after
base change. Together with the odd calculations this constructs
an unramified cyclic quartic lift as in Stevenhagen, Corollary 7.4.
Every other square root of the same character
differs by a genus character. On $E$ this multiplies the radicand
by a rational divisor of $D$ up to squares. Replacing a negative
twist by its product with $-D$ makes it positive without changing
the extension. This gives $2^{x_2}t$ with $t$ supported on $2D$.
If $D\equiv1\bmod4$, the bit $x_2=w$ is forced and $X$ is odd,
so (14) removes the extra 2. Thus $t$ always has the stated
support. At $B=1$ the same conclusion follows from genus theory
alone. Orientations of a faithful quartic character coincide on
all the primes in question because the character squares to 1
there. The existence of a correction and the resulting placement
patterns are independent of the adapted conic point. The correcting
words themselves can change. At $n=14,B=22$ the choices $(1,3,4)$
and $(37,1,8)$ give $\{1,22\}$ and $\{78,429\}$ respectively by
substitution in (14), both giving the same placement.

**Check against the real calculation.** Put
$\beta=(BZ+Y\sqrt D)/X$ in the real field. This is totally
positive of norm $B$ and has least integral denominator $X$ in
the maximal order. Indeed $X$ is odd and coprime to $D$, and
primitivity rules out any cancellation at a prime of $X$.
For $p\in P_2$, choose $s$ as above, put $\sqrt A=\sqrt D/s$
in the residue algebra, and write
$$
          \rho=(Zs+Y\sqrt A)/X,\qquad M=p-(D/p).
$$
Then $\rho$ has norm one and $\rho^2=\beta/\bar\beta$ modulo $p$.
The norm-one character $\rho^{M/2}$ is the Legendre symbol of
$N(1+\rho)=2(X+Zs)/X$. Indeed $\rho=(1+\rho)/(1+\bar\rho)$
and the sign follows by exponentiation in the split pair or in
the quadratic finite field. The chosen sign avoids $\rho=-1$.
Thus (13) is exactly the fourth power test
$(\beta/\bar\beta)^{M/4}$ of
[B5.36, §7](2026-12-11-conic-tower.md#7-a-single-rational-point-for-the-second-test).

The first two lines of (14) are exactly the real genus and
translated conic conditions there with starting word $B$ and
parameter $u=0$. The last line adds the test at 2 **on the
correcting word**, in addition to the initial test on $B$.
For fixed $x_2$ imposing that last line either gives the empty
set or leaves a coset of $Y_3$ in the correction variables.
It need not suffice to check (3) on the initial word alone.
There is no claim of independence of the two conic methods.
They describe the same odd-prime equations in different fields.

## 6. Three separating examples

### A false ordered allocation passes every local fourth power test at 48

Take $B=1$, $D=35830670759=13\cdot29\cdot31\cdot37\cdot41\cdot43\cdot47$
and assign the blocks of $2,3,5,19$ to the upper side. Thus
$$
 b=2^{44}3^{22}5^{10}19^2,\qquad
 a=48!/(4b)=1594608733933529396531207759.
$$
We have $b>a$, with $\gcd(a,b)=1$. Even $b-a$ is a fourth power
in **every** $\mathbb Z_p$ for $p\le48$. At odd primes placed
lower this already follows from $b$ being a square when
$p\equiv3\bmod4$. At 3 and 19 use the residues 1 and 11,
both squares. For all remaining odd primes take these fourth roots
and lift by Hensel's lemma.
$$
\begin{array}{c|rrrrrr}
p&5&13&17&29&37&41\\\hline
b-a\bmod p&1&3&4&1&9&37\\
\text{a fourth root}&1&2&6&1&15&8
\end{array}
$$
At 2 we have $b-a\equiv1\bmod16$. Take a square root congruent
to 1 modulo 8, then a second square root. In particular this is a
$Q$ placement passing all the elementary rows of PRO-05.
It does not pass tests requiring the specific residue 1 everywhere.

Nevertheless it fails (1), even allowing arbitrary changes on the
other odd even-exponent blocks. Indeed $D\equiv7\bmod8$ and
$x_2=1$. The word of (10) would be $2t$ with $t\mid D$ and
$t\equiv1\bmod8$. Use the three odd tests at $29,31,17$.
The first two are ramified and the last is in $P_3$, since
$-D\equiv13\bmod17$ and $13\equiv8^2\bmod17$.
The sign bits on the columns $2,13,29,31,37,41,43,47$ are
$$
\begin{array}{c|rrrrrrrr}
 29&1&0&1&1&1&1&1&1\\
 31&0&1&1&1&1&0&1&0\\
 17&0&0&1&1&1&1&0&0\\\hline
 \text{sum mod }2&1&1&1&1&1&0&0&1
\end{array}
$$
Here a 1 denotes a nonsquare, with diagonal entry from $-D/p$.
The last seven entries of the sum are the bits of $(-2/p)$ on
the odd columns. Consequently the three tests require
$(-2/t)=-1$ in Jacobi notation, impossible for $t\equiv1\bmod8$.
This certificate needs neither a discrete logarithm nor an
enumeration of $C$. Its rejection is also visible in the refined
PRO-01 rows at the upper-square word.

### The dyadic condition eliminates both odd patterns at 22

Here $A=4199,B=42,D=176358$, and $(X,Y,Z)=(43,1,12)$ is adapted
to the forced bit $w=x_2=1$ since $42\cdot12^2-4199=43^2$.
There are no $P_3$ rows. For $p=3,7,13,17,19$ the rows of
(14) on $2,3,7,13,17,19$ are
$$
 \begin{pmatrix}
 1&1&0&0&1&0\\
 0&1&1&1&1&1\\
 1&0&1&1&0&1\\
 0&1&1&0&0&0\\
 1&1&0&1&0&0
 \end{pmatrix}.
$$
The right hand side is zero since 43 is square at each prime.
Elimination gives $t=1,42,442,4641$. The odd candidates give
$43t\equiv3\bmod8$, the even ones $43t/2\equiv7\bmod8$.
None represents either 1 or $-D$ over $\mathbb Q_2$ because
$-D/2\equiv5\bmod8$. This rules out the upper class without
using any fourth power residue test on an exact product.
The odd system alone allows **both** placements of $11^2$
as $1,442$ have opposite characters at 11. The integral conic
still has the solution $42\cdot10^2-4199=1$.

### The lift misses a nonprincipal real class at 40

For PRO-05's $A=805,B=4756609$ we have $x_2=0$, $P_2$ empty.
Take $(X,Y,Z)=(18293797,126960,8549)$ and $t=37$. Substitution
verifies (12) with $w=0$. We have $37X\equiv1\bmod8$. For
$p=5,7,11,13,23,29,31,37$ respective roots witnessing the first
line of (14) are $2,1,3,3,4,7,11,18$. At 37 the radicand after
clearing the ramified factor is $-(D/37)X$. Thus (1) passes.
The elementary fourth power rows at 13 and 29 fail on this
placement. In the real narrow class group the candidate ideal
has exact depth $4C^+\setminus8C^+$ by PRO-05-L17. In particular
the imaginary lift does not certify integral solubility of the
real conic.

Taken together, the examples show that neither the elementary
residue test nor this restriction on imaginary class characters
subsumes the other. The first is a statement about one ordered
allocation. No search limit has changed.

## 7. Exact finite comparison

Run from the root with Python 3.14.6.

```sh
python3 -I -B -O scripts/modular/quartic_placements.py
uv run --no-sync pytest -q tests/test_quartic_placements.py
```

The [program](../../scripts/modular/quartic_placements.py) checks
$8\le n\le736$. It computes the bit at 2 and the product of those
$p\in P_2\setminus P_3$ placed upper. A pattern counts once regardless
of lift multiplicity. For the full count also allow every choice
on $P_3$. Both columns of the comparison **already** require the
initial dyadic row of $Q$. "Before" omits only the last line of
(14), retaining the real ramified support for $t$.

1. Prime sieving, Legendre sums, square tables and row elimination
   give the classes in (3). Rotate a certificate of the conic to
   satisfy (12). In the imaginary expression this amounts to multiplying
   $X+Y\sqrt{-A}$ by $(c+h\sqrt{-A})^2$ before removing common
   factors and choosing positive coordinates. Substitution checks
   each result, with a failed short search treated as an error.
   Raise the real norm-one quotient to its quarter order, solve
   the genus and split conditions by rows, then test the dyadic class.
2. Trial division, accumulated exponents, Euler powers, columns
   and direct placement checks give the other input. Apply the
   local test directly to a primitive integral point **without**
   adapting it. For each odd prime where a sign is needed, use
   whichever of $X+Y\sqrt{-A}$ and $2(X+Z\sqrt B)$ has a rational
   square root for its coefficient and a choice of sign giving a
   unit. Primitivity guarantees one. At 2 take roots modulo 64
   and a sign with at most one factor of 2 before the multiplier.
   Indeed the two coefficients cannot both be even, and if both
   are odd one sum is 2 modulo 4. Each root modulo 64 agrees with
   a genuine one modulo 32 by lifting or factoring the difference
   of two squares. This retains the unit modulo 8 after division.
   Reduce columns for the rational twists supported on $2D$.
   To compare the intermediate odd patterns, when $D\equiv1\bmod4$
   first normalize the twist to give even valuation at 2. Otherwise
   the real support already includes 2. This convention is invariant
   under changing the conic point. In fact the two raw radicals
   differ by a rational factor times a square by the norm identity
   (use $z=(1+z)^2/N(1+z)$ for a norm-one ratio $z\ne-1$ after
   rescaling, and a rational factor for $-1$). The rational factor
   has even valuation outside $2D$ by primitivity. At 2 in the
   first case $K$ is ramified and the rational representatives
   differ modulo squares in $K$ by precisely that factor. Since
   $-D$ is odd, this determines the parity correction.

Both methods reuse the project's small conic search to **supply**
points with checked equations, using opposite residue choices.
They share no assumption that a failed search excludes a candidate.
The two tests of the patterns agree exactly, including empty sets.

| Count | Result |
| --- | ---: |
| Indices | 729 |
| Classes including the trivial ones | 749 |
| Nontrivial $B$ after $Q$ | 20 |
| Nontrivial $B$ after the odd lift | 11 |
| Nontrivial $B$ after the full lift | 8 |
| Patterns above nontrivial $B$ before and after the dyadic correction | 13 and 8 |
| Indices with multiple retained patterns over $B=1$ | 70 |

The eight indices are $14,19,40,57,58,59,65,123$. The correction
removes both patterns at each of $22,62$ and the single one at $94$.
At 48 all four preliminary patterns over $B=1$ reduce to one,
and the block $17^2$ remains free. The SHA-256 of the 749 rows
serialized by `report` is
`49fbf3f48ce00865a6dbdd89593dcdf695c7e5e2b5740e9e5edf54cd80592be3`.
The [tests](../../tests/test_quartic_placements.py) change conic
witnesses, force disagreement and check the fourth power control.
These finite results concern the stated filters only.

## 8. Two tempting ways around the obstruction

### Allowing arbitrary defining systems

PRO-05-L10 gives a dihedral lift with no new finite ramification
outside $2AB$, already for the rational conic baseline $Q_0$.
Write $x=[-A], y=[B]$ on that restricted Galois group and take
continuous inhomogeneous cochains over $\mathbb F_2$ with trivial
action. The upper right entry of the unitriangular lift gives
$c$ with $\partial c=x\smile y$. Use $c=0$ at $B=1$.
For pointwise products, set $d=c+xy$. Then
$$
 \begin{split}
 \partial d&=y\smile x,\\
 \partial((1+x)c)&=x\smile d+c\smile x,\\
 \partial((1+y)d)&=y\smile c+d\smile y .
 \end{split}
$$
These follow directly by inserting $c(gh)=c(g)+c(h)+x(g)y(h)$.
Thus both alternating triples contain zero **on the restricted
group**, and the simultaneous cochains define both alternating
fourfold products there. This does not claim that either fourfold
product vanishes on that group. The perturbation of PRO-05-L11
by $[-1]$ in the first triple is still allowed, and its nonzero
real restriction proves nonvanishing for that choice.
A test needs more than an existential triple lift. In §3 the
factorial prescribes a specific family of local restrictions.

### Allowing larger primes

For the unbounded PRO-01 question one can reduce the coefficient
in its conditional estimate (7.2). Take $d\in W_1\setminus\{1,2\}$,
where $W_1$ here uses conductor one. Put
$L=\mathbb Q(\sqrt2,\sqrt{-D},\sqrt d)$ and let $D_o$ be the odd
part of $D$. The three classes are independent by positivity
and squarefreeness. Each odd prime of $D$ appears in exactly
four of the eight character conductors by the nonzero linear
valuation bit. At 2, four characters have even squarefree
radicand, costing exponent 3 each. Of the four with odd radicand,
at most two have discriminant divisible by 4, costing exponent
2 each. Indeed the residue modulo 4 on the odd subgroup is
multiplicative, with rational square factors removed. Thus
$|\operatorname{disc}L|\le 2^{16}D_o^4$ by the conductor-discriminant
formula. Assuming **Dirichlet GRH** as in
[B3.15](../../ai/B3.15.md), [A10.51](../../ai/A10.51.md) applied
to the sign pattern $(+,+,-)$ gives a rejecting eligible prime
$$
                 p\le(16\log(16D_o)+25)^2 .
$$
No such argument here puts $p$ below $n$. The unconditional
[B5.50](../../ai/B5.50.md) has a different scale.

## Sources and next question

* Peter Stevenhagen (2022), [*Rédei reciprocity, governing fields,
  and negative Pell*](https://arxiv.org/abs/1806.06250), Math. Proc.
  Cambridge Philos. Soc. **172**, 627–654, Theorem 2.1, §3,
  Lemma 4.2, Corollary 7.4 and Proposition 7.10.
* For class field theory, rational conics and the lift at restricted
  ramification see [PRO-05](2026-12-12-pro-05-higher-reciprocity.md),
  R1, R5, L1 and L10. For local squareclasses, Dirichlet's theorem
  and the conditional bound see [PRO-01](2026-12-12-pro-01-quadratic-rank.md),
  §§5, 7 and 13, including Bach and Sorenson (1996),
  [*Explicit bounds for primes in residue classes*](https://doi.org/10.1090/S0025-5718-96-00763-6),
  Mathematics of Computation **65**, 1717–1735, §2 and Theorem 5.1.

The next question is whether the factorial data force a comparably
simple prescription one step higher. A putative eighth-order root
of $\lambda$ has to start by annihilating the ramified two-torsion.
Equation (1) shows directly when that fails. An argument demanding
another root without dealing with these signs would need a separate
justification.
