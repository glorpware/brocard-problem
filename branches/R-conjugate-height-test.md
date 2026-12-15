# Which height information detects a rational factorial root?

Let $n\ge12$, $F=n!$, $M=\sqrt{F+1}>0$ in the chosen real embedding and
$k=\mathbb Q(M)$. Thus $k$ is a number field for every index, including
the indices at which $M$ is an integer. Work over an algebraic closure
with the absolute height, normalized as in [R1.36](R-elliptic-probe-heights.md).
Keep its offsets $2\le a\le L$ and $v=L-1$. Put

$$
E_M:y^2=x(x^2+2Mx+1),\qquad
 P_b=(b,\sqrt{b(b^2+2Mb+1)})\quad (b=a\text{ or }-a).
$$

The Kummer coordinate is the image in $E_M/\lbrace\pm1\rbrace\simeq\mathbb P^1$,
namely $x(P_b)=b$. Every doubled Kummer coordinate belongs to $k$.

### R1.39 Two heights detect whether the root is rational

**Plain statement:** For every $n\ge12$ one has the exact equivalence

$$
F+1\text{ is nonsquare}\quad\Longleftrightarrow\quad
 \widehat h_{E_M}(P_2)=\widehat h_{E_M}(P_{-2}).
 \tag{12}
$$

In the square case the absolute difference is at least
$\delta=\tfrac12(\tfrac45\log3-\tfrac78\log2)>0$.
Its sign for the difference in the order $2,-2$ is negative if
$M=1\bmod3$ and positive if $M=-1\bmod3$.

**Proof idea:** In degree two the nonidentity embedding exchanges $M$
and $-M$. The corresponding $x$-dynamics are exchanged by $x\mapsto-x$.
In degree one the relative height detects which of $M-1,M+1$ contains
the full factorial power of three. An absolute bound on the real
error keeps these two alternatives apart at every index in the statement.

Write $f_m(x)=(x^2-1)^2/(4x(x^2+2mx+1))$. As maps of the projective
line, $f_{-M}(x)=-f_M(-x)$. If $[k:\mathbb Q]=2$, absolute logarithmic
height is invariant under conjugation and negation. Consequently

$$
h(f_M^j(a))=h(f_{-M}^j(a))=h(f_M^j(-a))
$$

for every $j\ge0$. This proves equality of the canonical heights for
every offset. It also proves equality at each finite stage.

Now let $M=m$ be an integer. The two primitive starting pairs $(2,1)$,
$(-2,1)$ give raw first iterates $(9,8(4m+5))$, $(9,8(4m-5))$.
Both have positive coordinates. Subsequent iterates use the real
bounds (7)–(9) of R1.36. Here $W_1=1$ on both orbits, since
$9m/(8(4m-5))<1$. In particular $W_j\le32^{2^{j-1}-1}$. Equation (7)
gives $-\log2\le\epsilon_j\le\log(16W_j)$, so each real tail from
$j=1$ in (8) lies between $-(\log2)/12$ and $(13/24)\log2$.
The latter bound sums the series using
$\sum_{j\ge1}4^{-j-1}=1/12$ and
$\sum_{j\ge1}4^{-j-1}2^{j-1}=1/8$.
The first real terms differ by
$\frac14\log((4m+5)/(4m-5))<\frac14\log2$.
Thus the total real difference has magnitude at most $(7/8)\log2$.

The only finite common-factor loss at either starting coordinate is
at 3, by (5)–(6) and their proofs. The dyadic losses vanish because
the coordinates have opposite parity. Put $e=v_3(F)\ge5$. Exactly
one of $2,-2$ reduces to the node $-m$ modulo 3, with initial depth
one. Its loss is $(1-1/e)\log3$, and the other loses zero. The first
offset hits the node precisely when $m\equiv1\bmod3$. Equation (8)
proves (12), the sign, and the gap. Positivity of $\delta$ also follows
from the integer inequality $3^{32}>2^{35}$.

The first doubling already distinguishes the two cases using ordinary
absolute heights. In degree one, $m=\pm1\bmod27$. Exactly one of the
displayed denominators is divisible by 9, so its numerator cancels
completely and the other's numerator stays 9. The real ratio of the two
raw denominators is less than two. In degree two the two absolute heights
are equal by conjugacy. Thus (12) gives an arithmetic interpretation of
the canonical height gap. It supplies no faster integer-square test.

For any fixed even offset $a\ge2$ there is a more detailed formula along
integer configurations $m^2=Qn!+1$ as $n$ tends to infinity:

$$
2(\widehat h(P_a)-\widehat h(P_{-a}))=
 \log\frac{\gcd(m-a,a^2-1)}{\gcd(m+a,a^2-1)}+o(1).
 \tag{13}
$$

To check the real error, the first two denominators have ratio
$(2ma+a^2+1)/(2ma-a^2-1)\to1$. After the first step both orbits are
nonnegative, with $W_1\le a^2$ for $m>a^6$. For each fixed $j\ge1$,
$u_j\le W_j/m\to0$ and $mu_j^2\to0$, so (7) gives $\epsilon_j\to0$.
The negative terms are dominated by $\log2$, and the positive tail tends
to zero by (9). At each odd $p\mid a^2-1$ only one of $a,-a$ hits
the node. Its depth is $v_p(a^2-1)$ and its correction approaches
this integer since $e\ge v_p(n!)\to\infty$. The factor $p^{v_p(a^2-1)}$
occurs in exactly one of the two displayed gcds for large $n$, on the
side with that depth. There are finitely many such $p$ and even $a$
gives zero loss at 2. This proves (13), uniformly in the integer root
at fixed $a$. The two gcds are coprime and multiply to $a^2-1$.
Thus the imbalance records the assignment of these prime powers to
the two neighbors of the root. In particular $|\widehat h(P_2)-\widehat h(P_{-2})|=\tfrac12\log 3+o(1)$ along integral congruence roots, uniformly in $Q$.

### R1.40 The normalized determinant also occurs at nonsolutions

**Plain statement:** For **every** $n\ge12$, form the positive-offset
points over $k(\sqrt{aH_a}:a\in I)$, with $H_a=a^2+2Ma+1$. They
are independent. If $G$ is their height Gram matrix and $H=(\log M)/8$,
then, over all indices $n\to\infty$,

$$
\frac{\det G}{H^v}\longrightarrow e^{-4/3}. \tag{14}
$$

Thus the determinant from R1.37, extended by absolute heights to the
natural number field of the factorial root, takes its cofactor-one
asymptotic even when the root is quadratic irrational. For every prime $p\equiv3\bmod8$ with $p\ge19$, Wilson gives $(p-2)!+1\equiv2\bmod p$, a quadratic nonresidue. This supplies infinitely many nonsolutions in the range of (14). [Prime witnesses](B-witness-scales.md)

**Proof idea:** All places over the factorial primes already have
completion $\mathbb Q_p$. In degree two the height averages the two real
estimates and the two local assignments of the node. Their leading
terms agree. A negative rational norm and the square condition at 2
ensure that the positive-offset points still have distinct characters.

In degree one this is R1.36–37. In degree two, $F+1$ is a square
in each $\mathbb Q_p$ for $p\le n$ by Hensel at odd $p$, and by
$F+1\equiv1\bmod8$ at 2. Each such $p$ splits in $k$. At both places
$M$ has a local sign with $v_p(M\mp1)=v_p(F)$ for odd $p$, or
$v_2(M\mp1)=v_2(F)-1$ at 2. For $p$ odd, the opposite factor is a
unit, and at 2 the opposite factor has valuation one. The local
argument of R1.23 therefore gives even valuation and a square unit
for $H_a$ at both places, including 2. Explicitly write
$H_a=(a+s)^2+2a(M-s)$ for that sign $s$. The bounds
$v_p(F)>2v_p(a+s)$ at odd $p$ and $v_2(F)\ge2v_2(a+s)+4$ preserve
the square class of $(a+s)^2$. [Valuation margins](R-global-shift-squareclasses.md#notation-and-uniform-margins)

Over $k$ use the absolute projective height, i.e. the sum of local
logarithmic maxima with local degrees divided by $[k:\mathbb Q]$.
Formula (8) follows place by place. At a finite place normalize the
pair by a local scalar to make its minimum valuation zero at each
iteration. Homogeneity of degree four makes the discarded valuations
telescope; no global principal-gcd assumption on $\mathcal O_k$ is
required. At $p\nmid2F$ the map (2) has no common projective zero in
the residue field, since such a zero would give $M^2=1$ there. Thus
these places cost zero, even when $k/\mathbb Q$ ramifies. At the two
places over a bad prime apply the local formulas of R1.36 in
$\mathbb Q_p$ and take their arithmetic mean. At the negative real
embedding conjugate the dynamics by $x\mapsto-x$. The first step then
starts from $(-a,1)$ on the positive $M$ curve. Both raw coordinates
after this step are positive, with their maximum between $4Ma^2$ and
$16Ma^2$ and $W_1\le a^2$. The positive embedding keeps the bounds
of R1.36. Hence (10) holds with averaged losses. Inequality (1)
holds with at worst an extra $-(\log2)/4$ on its right. This is
strictly positive since $M>2a^6$: check $12!>4\cdot3^{12}$ for
$n=12,13,14$, $15!>4\cdot5^{12}$ for $15\le n\le17$ and
$18!>4\cdot18^{12}$ for the induction starting at 18.

It remains to justify the character count over $k$. If $aH_a$ and
$bH_b$ have equal squareclass in $k$, the parities at primes through
$n$ force $\operatorname{sf}(a)=\operatorname{sf}(b)$, since each
$H$ is a local square and these primes split. As in R1.36, no prime
ideal above a rational $p>n$ can then divide both $H_a,H_b$ for
$a\ne b$. But $H_a$ must have an odd valuation at at least one such
prime ideal. Otherwise its norm has even valuation at every rational
prime, and

$$
N_{k/\mathbb Q} H_a=(a^2-1)^2-4a^2F<0
$$

would be the negative of a rational square. At 2 this norm is the
product of the two nonzero local squares, contradicting
$-1\notin\mathbb Q_2^{\times2}$. The sign of the norm follows from
$M>2a^6$, or directly from its two real factors. This proves distinctness
of the characters over $k$. Orthogonality follows exactly as before.
The factorial average in R1.37 is uniform in the local sign selected
at each prime and still holds for their mean. Substituting
$\log M=\frac12\log(F+1)$ proves (14).

**Implication for Brocard.** A bound on the absolute difference in
(12) strictly below $\delta$ for every $n\ge12$, obtained without
assuming an automorphism taking $M$ to $-M$, would exclude every
remaining solution in this range. The finite indices below 12 are
already covered by P3. Replacing the number field by the entire
quadratic algebra $\mathbb Q[T]/(T^2-F-1)$ and averaging its two
embeddings enforces symmetry even in the split case. Such an
average cannot supply the needed bound at either individual rational
root. Equation (14) demonstrates this loss of information on the
full sequence. Equation (12) retains the distinction and identifies
the precise cancellation still required.

### R1.41 Recovering individual factorial prime exponents from finite height losses

**Plain statement:** For an integer congruence root $m^2=QF+1$, sums over
consecutive even offsets isolate the contribution of any one odd prime
to the finite part of the height. The sign tells which neighbor contains
the prime and the magnitude determines its full exponent. All choices of
signs and all the factorial exponents at primes through $n$ are compatible
with infinitely many congruence roots having cofactor prime to $F$.

**Proof idea:** In (5) the depth at $+a$ or $-a$ depends on $a-1$ or
$a+1$. Consecutive even offsets have a common endpoint. Every interior
term cancels, including its quadratic correction. At an odd prime endpoint
only that prime can contribute.

For any signed nonzero even integer $b$ let
$\ell_m(b)=\sum_p\mu_{p,b}\log p$, the finite gcd loss of (2) starting
at $(b,1)$. Formula (5) concerns primitive local coordinates and remains
valid for any signed $b$. There is no dyadic loss for even $b$.
For odd $p\mid m^2-1$ put $e_p=v_p(m^2-1)$, take
$t_p\equiv-m\bmod p$ in $\lbrace-1,1\rbrace$, and define
$J_p(u)=b_{e_p}(\min(v_p(u),e_p/2))$ for positive integers $u$.
For every $h\ge1$ this gives

$$
\sum_{j=1}^h\bigl(\ell_m(-2j)-\ell_m(2j)\bigr)
   =\sum_{p\mid m^2-1,\ p\ {\rm odd}}t_p\thinspace J_p(2h+1)\log p. \tag{15}
$$

In fact the summand at $p$ on the left equals
$t_p(J_p(2j+1)-J_p(2j-1))\log p$, and $J_p(1)=0$.
There is no restriction tying $h$ to the earlier positive-offset window.

For an odd prime $l$ take $h=(l-1)/2$ and denote the left side by $S_m(l)$.
It vanishes if $l\nmid m^2-1$. Otherwise

$$
S_m(l)=t_l c(e_l)\log l,\qquad
 c(1)=1/4,\quad c(e)=1-1/e\quad(e\ge2). \tag{16}
$$

The clipping at exponent one matters for every prime in $(n/2,n]$ at
$Q=1$. The positive numbers $c(e)$ are distinct. At general cofactor $Q$, the recovered exponent is $v_l(QF)$. If instead $M=\sqrt{F+1}$
has degree two, the absolute finite losses at $-2j$ and $2j$ agree
place by place after pairing conjugate places. Indeed all possible
bad primes divide $2F$, the odd ones split with opposite node signs and
both places have the same $e_p$. At 2 each loss is zero. Thus every
corresponding absolute sum is zero.

In the integer case the exact cofactor fixes the full support in (16).
At $Q=1$ the following identity uses only the odd-prime signals through $n$
and the two-adic orientation:

$$
\sum_{2<p\le n}\frac{v_p(F)}{c(v_p(F))}\thinspace S_m(p)
 +\bigl(v_2(m+1)-v_2(m-1)\bigr)\log2
 =\log\frac{m+1}{m-1}.
 \tag{17}
$$

Here and in (17) the sum is over primes. The right side is of order
$F^{-1/2}$. The formula follows by factoring the two neighbors, with
$t_p=1$ exactly at the odd primes dividing $m+1$.

This recovers the small difference of logarithms in the consecutive
smooth integer formulation from explicit local height increments. There
is a quantifier obstruction to using the GRH proof's character estimate
on these signs. Fix $n$ and assign arbitrary signs $t_p$ for the primes
through $n$. At odd $p$ prescribe
$m\equiv-t_p+p^{v_p(F)}\bmod p^{v_p(F)+1}$, and prescribe
$m\equiv-t_2+2^{v_2(F)-1}\bmod 2^{v_2(F)}$ at 2. The Chinese remainder
theorem gives arbitrarily large positive $m$, with the exact requested
valuations of $m^2-1$. Their cofactors $Q$ are prime to $F$ and unbounded.
All the prime signals through $n$ are the prescribed ones. A useful bound
on (17) must account for the absence of further prime factors and the
global size of the split. Local prime counts alone impose neither.

[GRH comparison, independent review and reproduction](../docs/research/GRH-covolumes-and-factorial-heights.md)
