# Character roots, factorial bounds and local factors at two

**December 12, 2026 · Informal AI mathematics.** See the [review record](../../branches/V-factorial-field.md) for V5.72–80.
This supplements [Squares in the factorial field](2026-12-12-field-squares.md),
especially §§5–8 and 10. The arguments use no conjectural hypotheses.
The finite check in §6 has two implementations. The proofs are separate
from that computation. No human or Lean verification is claimed.

A **Brown index** is a positive integer $n$ such that $n!+1=m^2$ for a
positive integer $m$. Put

$$
P_n(X)=\prod_{j=1}^n(X-j),\qquad G_n(X)=P_n(X)+(-1)^n,\qquad
 F_n(Y)=G_n(Y^2).
$$

* For any finite group, one positive-degree character root of one plus
  $t$ regular copies determines all the others. They are genuine
  characters. Section 1 gives the exact count.
* A bound on the least common multiple sharpens the factorial imbalance
  from $n=400$ onward. The elementary argument for orders now applies to
  the power order from 240 and to the multiplier ring at Brown indices
  from 32,000. These thresholds still work after allowing denominators
  that are powers of two for integral elements.
* Sections 4–5 give the degrees, ramification indices and residue degrees
  of **all** factors of $G_n$ and $F_n$ over $\mathbb Q_2$ for $n\ge5$.
  At $n\equiv7\bmod8$ every irreducible factor of $G_n$ splits into
  two on substituting $Y^2$. A cubic residue factor behaves differently
  at 42 and 98. We compute the 2-part of the two polynomial order indices.
* Section 6 excludes $n=2^a$ for $3\le a\le128$ by explicit primes.
  This leaves the general Brown problem open.

## 1. Counting positive-degree roots

Let $H$ be a finite group of order $N$, let $r$ be its regular character
and let $t\ge0$ be an integer. A virtual character is an integral linear
combination of irreducible complex characters. Multiplication is pointwise,
as for the characters of tensor products.

Suppose a virtual character $\chi$ satisfies $\chi^2=1+tr$ with
$\chi(1)=m>0$. Then $m^2=1+tN$. The full set of positive-degree roots
consists of

$$
\lambda\chi,\qquad \lambda\in\operatorname{Hom}(H,\lbrace1,-1\rbrace), \tag{1}
$$

each occurring once. Every one is a genuine character. For example, on
$S_n$ with $n\ge2$ there are exactly two whenever a root exists. The
transpositions are conjugate and generate $S_n$, and the trivial character
and the sign character realize the two choices.

**Proof.** More generally, suppose $\chi\bar\chi=1+tr$ and $\chi(1)=m>0$.
Its absolute value away from the identity is one. With the squared norm
given by the mean of squared absolute values,

$$
\left\Vert\chi-\frac mN r\right\Vert^2=1-\frac1N<1.
$$

Irreducible characters are orthonormal, and the multiplicity of an
irreducible $V$ in $r$ is its dimension. Indeed, averaging the action on
the space of linear maps gives the inner product of two characters as
the dimension of the equivariant maps. Schur's lemma gives orthonormality,
and evaluating the inner product with $r$ gives the multiplicity. Thus the
integral multiplicity of $V$ in $\chi$ is within distance less than one
of $m\dim(V)/N>0$. It is nonnegative.

If $\psi$ is another such character of positive degree, then
$\lambda=\psi\bar\chi-tr$ is a virtual character of degree one and norm
one. Its integral multiplicities have sum of squares one. Its degree
forces it to be a linear character. At the identity and at every other
element we have $\psi=\lambda\chi$. Conversely all linear twists preserve
the absolute-value equation. For the square equation both characters are
$1$ or $-1$ away from the identity, so exactly the twists in (1) work.
The character $\chi$ never vanishes, giving uniqueness of the twist.

There is an analogous statement for virtual finite $H$-sets. Write $r$
now for the regular set, and multiply by Cartesian product. A **mark** at
a subgroup counts its fixed points, extended by subtraction. Marks are
multiplicative and determine virtual sets. Indeed the orbits $H/J$, up to
conjugacy of $J$, form an additive basis. Ordered by subgroup size, their
mark matrix is triangular with diagonal $|N_H(J)/J|>0$, since a subgroup
fixing a coset lies in its stabilizer.

Given a root $X$ of $1+tr$ of positive cardinality $m$, all roots of
positive cardinality are uniquely $UX$ with $U$ a unit of cardinality
one. To see this, every mark of a unit is a unit of $\mathbb Z$ and
therefore squares to one. For a second root $Y$, the marks of $XY-tr$
are one at the trivial subgroup and $\pm1$ elsewhere. Hence $XY-tr$ is a
unit whose product with $X$ equals $Y$, as the marks show. No mark of
$X$ vanishes. For nontrivial $H$ an actual set root has one global fixed
point and exactly one point fixed by each nontrivial subgroup. Every
remaining orbit is free. Conversely a point and $(m-1)/N$ free orbits
have the required marks whenever this number is a nonnegative integer.
Consequently an actual set root exists exactly when $1+tN=m^2$ with
$m>0$ and $m\equiv1\bmod N$, and is unique up to isomorphism. The same
test follows directly from cardinality for $N=1$.

## 2. A factorial imbalance with explicit constants

Write $v_p$ for the exponent of $p$ and use natural logarithms. For $n\ge4$
put

$$
D_n=2^{v_2(n!)-1}\prod_{\substack{p\le n\cr p\equiv3\ (4)}}p^{v_p(n!)}.
$$

The products indexed by $p$ run over primes. We prove

$$
\log(D_n^2/n!)>
 \begin{cases}
 n/12 & 400\le n<10\thinspace000,\\
 0.202n & n\ge10\thinspace000.
 \end{cases} \tag{2}
$$

The first bound therefore holds for all $n\ge400$. The improvement comes
from a three-part multinomial estimate for the sum of prime-power weights.

### The least common multiple

Set $L_n=\operatorname{lcm}(1,\ldots,n)$ and $L_0=1$. Then

$$
\log L_n<1.22n\qquad(n\ge1). \tag{3}
$$

For $1\le n\le9$ the values $1,2,6,12,60,60,420,840,2520$ are at most
$3^n$. For $n\ge10$ put

$$
a=\lfloor n/2\rfloor,\quad b=\lfloor n/3\rfloor,\quad c=n-a-b,\quad
 M=\frac{n!}{a!b!c!}.
$$

We have $n/6\le c\le(n+7)/6$. For a prime power $q$ with $c<q\le n$,
the integer $j=\lfloor n/q\rfloor$ lies between 1 and 5. Its contribution
to the corresponding prime exponent in $M$ is
$j-\lfloor j/2\rfloor-\lfloor j/3\rfloor\ge1$. All other contributions
are nonnegative by the floor inequality. Hence $L_n\mid M L_c$.

The ratio $M/(2^a3^b6^c)$ equals the product of the binomial probabilities
of $a$ successes in $n$ trials with probability $1/2$, and $b$ successes
in $n-a$ trials with probability $2/3$. For fixed probability the largest
point mass cannot increase with the number of trials, since the next
masses are weighted averages of adjacent ones. The maxima at 10 and 5
trials respectively are $252/1024<1/4$ and $80/243<1/3$. Thus
$M\le2^a3^b6^c/12$. The rounding factor in

$$
2^a3^b6^c
 =\exp\negthinspace\left(n\left(\tfrac23\log2+\tfrac12\log3\right)\right)
 3^{n/2-a}2^{n/3-b}
$$

is at most $\sqrt3\thinspace2^{2/3}<3$. The coefficient of $n$ in the exponent
is below $1.012$. Induction now gives

$$
\log L_n<1.22(n+7)/6+1.012n-1.38<1.22n
$$

using $\log4>1.38$ and $n\ge10$.

### Transfer to the signed sum

Let $\xi(j)$ be zero on even $j$, and $1,-1$ at $1,3$ modulo four.
Write $\Lambda(p^j)=\log p$ for $j\ge1$ and set $\Lambda=0$ elsewhere.
Define

$$
\begin{aligned}
 T&=\sum_{p\le n}\xi(p)v_p(n!)\log p,\\
 S&=\sum_{d\le n}\xi(d)\Lambda(d)\lfloor n/d\rfloor,\\
 W&=\sum_{j\le n}\xi(j)\log j\lfloor n/j\rfloor,\qquad
 K(k)=\sum_{a\le k}\xi(a)\lfloor k/a\rfloor.
 \end{aligned}
$$

Thus $\log(D_n^2/n!)=(v_2(n!)-2)\log2-T$. The difference $S-T$
counts even powers of primes $3\bmod4$ twice. Keeping just the powers
$3^2,3^4,7^2,11^2,19^2,23^2$ gives

$$
S-T>0.418n-26. \tag{4}
$$

Indeed, twice the sum of $\log p/p^j$ for these six powers exceeds
$0.418$ and twice the sum of $\log p$ is below 26. The estimate uses
$\lfloor n/p^j\rfloor>n/p^j-1$ even for a power above $n$.

In $W$ pair the term at $a=3\bmod4$ with the one at $a+2$, using a
zero floor past $n$. For $a=3,7,11,15,19$, the sum of
$\log(a+2)/(a+2)-\log(a)/a$ is below $-0.122$, and rounding the negative
terms costs less than $\sum\log a<12$. For all later pairs the floors
are nonincreasing, so each pair contributes at most

$$
\frac{n}{a+2}\log(1+2/a)\le\frac{2n}{a(a+2)}
 \le\frac n2\left(\frac1{a-2}-\frac1{a+2}\right).
$$

Telescoping from 23 gives

$$
W<-0.122n+12+n/42. \tag{5}
$$

All logarithm estimates here and below can be checked by removing powers
of two to leave $1\le y\le2$. Put $z=(y-1)/(y+1)$. The sum
$2\sum_{i=0}^5z^{2i+1}/(2i+1)$ underestimates $\log y$ by at most
$2z^{13}/(13(1-z^2))$. Use the same bounds for $\log2$.

Write $\beta=\sum_{a\ge1}\xi(a)/a=\pi/4$. We use
$1.273<1/\beta<1.274$, by taking eight and nine terms in each of the
alternating series for $\arctan(1/2)+\arctan(1/3)=\pi/4$. Expanding
$\log j=\sum_{d\mid j}\Lambda(d)$ gives

$$
W=\sum_{d\le n}\xi(d)\Lambda(d)K(\lfloor n/d\rfloor).
$$

We will bound $E(k)=|k-K(k)/\beta|$ in order to compare $S$ and $W/\beta$.

For $k\ge2$ choose the positive multiple $l$ of four nearest $\sqrt{2k}$,
breaking ties either way among positive multiples. Up to $l$ the rounding
in $K(k)$ costs at most $l/4$ in absolute value, since the nonzero signs
have equal counts. The remaining alternating sum of floors is between
zero and $k/(l+1)$. The corresponding tail of the series for $\beta$ is

$$
\int_0^1\frac{x^l}{1+x^2}\thinspace dx
 \ \in\left[\frac1{2(l+1)},\frac1{2l}\right]
$$

by $2x\le1+x^2\le2$. Thus

$$
|K(k)-\beta k|\le\frac l4+\frac{k}{2l}
 =\sqrt{k/2}+\frac{(l-\sqrt{2k})^2}{4l}
 \le\sqrt{k/2}+\frac14 .
$$

This gives $E(k)\le0.91\sqrt{k}+1/3$.

The small values matter because $k=\lfloor n/d\rfloor$ stays small on
long intervals in $d$. In each row the middle entry is the maximum of
$\max(1000k-1273K(k),1274K(k)-1000k)$. To reproduce it start at $K(0)=0$
and add $\sum_{a\mid k}\xi(a)$ at step $k$.

| $k$ | Upper bound on $1000E(k)$ | Step bound on $E(k)$ |
|---|---:|---:|
| 1 | 274 | 0.28 |
| 2–4 | 548 | 0.55 |
| 5–9 | 1370 | 1.37 |
| 10–19 | 1466 | 1.47 |
| 20–23 | 1658 | 1.66 |
| 24–52 | 2359 | 2.38 |

Keep the last step after 52 and add $0.91\sqrt{k}-2$ from 53 onward.
This dominates the bound above. By (3),
$\sum_{d\le y}\Lambda(d)=\log L_{\lfloor y\rfloor}\le1.22y$ for $y\ge0$.
Every initial interval thus costs at most 1.22 times its length in
$\Lambda$-weight. Summing levels gives the same bound times the integral
for any nonnegative decreasing weight. Each step from $k\ge j$ has
length $n/j$ in $d$. For the extra tail integrate $0.91\sqrt{n/d}-2$
from zero to $n/53$. We obtain

$$
\begin{aligned}
 |S-W/\beta|
 &\le\sum_{d\le n}\Lambda(d) E(\lfloor n/d\rfloor)\\
 &\le1.22n\left(
 0.28+\frac{0.27}2+\frac{0.82}5+\frac{0.10}{10}
 +\frac{0.19}{20}+\frac{0.72}{24}
 +\frac{1.82}{\sqrt{53}}-\frac2{53}\right)<1.026n.
 \end{aligned}
$$

The last inequality uses $\sqrt{53}>7.28$.

Now combine (4), (5) and $1/\beta>1.273$. The last column follows by
summing $\lfloor n/2^j\rfloor$ over $j\ge1$, which gives $n$ minus the
number of ones in its binary expansion, so $v_2(n!)-2\ge n-\log_2 n-3$.

| Range | $(S-T)/n$ | $W/n$ | $T/n$ | $(v_2(n!)-2)/n$ |
|---|---:|---:|---:|---:|
| $n\ge400$ | $>0.353$ | $<-0.068$ | $<0.587$ | $>0.970$ |
| $n\ge10\thinspace000$ | $>0.415$ | $<-0.096$ | $<0.489$ | $>0.998$ |

Since $0.970\cdot0.693-0.587>1/12$ and
$0.998\cdot0.693-0.489>0.202$, this proves (2).

### Consequences for the signs

Suppose $n\ge400$ is Brown. Write $\epsilon\in\lbrace1,-1\rbrace$ for the sign of
$m\bmod4$. Let $B$ be the product of the full powers $p^{v_p(n!)}$ of
those odd primes in $D_n$ for which $m\equiv-\epsilon\bmod p$.
The two integers $m-1,m+1$ have greatest common divisor 2, so each
odd prime power in $n!$ lies entirely
on one side. Exactly one factor of 2 goes to $m+\epsilon$. Consequently
$D_n/B\mid m-\epsilon$. Since $m+1<2\sqrt{n!}$, (2) gives

$$
\log B>\tfrac12\log(D_n^2/n!)-\log2>
 \begin{cases}
 n/26 & 400\le n<10\thinspace000,\\
 n/10 & n\ge10\thinspace000.
 \end{cases} \tag{6}
$$

For every $n\ge400$, even without assuming that $n$ is Brown, the signs
modulo $n$ can be arbitrary in the weaker equation $m^2-1=Un!$. Prescribe
one of $\pm1$ at each full odd prime power $p^{v_p(n)}$ in $n$, and also
at the 2-part when $4\mid n$.
The signs coincide modulo 2. For each integer $k\ge1$, there exist
arbitrarily large positive $m$ with those residues,
$U\equiv1\bmod(n!)^k$, and $\log B>n/4$ with $B$ defined as above.

Indeed take $\epsilon$ from the prescribed 2-part or choose either sign
if free. Give every prime $p\equiv3\bmod4$ through $n$ outside the
divisors of $n$ the opposite sign. Choose the other signs freely where
unspecified. Solve $m^2\equiv1+n!\bmod(n!)^{k+1}$. Each odd-prime sign
lifts by the unit derivative. At two start from $\epsilon\bmod2^v$ for
$v=v_2(n!)$. At precision $2^j$, $j\ge v$, adding $2^{j-1}$ toggles
the next bit of the square and preserves the sign modulo $2^{v-1}$,
which suffices since $v-1\ge v_2(n)$. The Chinese remainder theorem
gives an unbounded progression.

Each $v_p(n!)\le n/(p-1)$. The odd primes discarded from $D_n$ divide $n$.
After 3 these primes are at least 7 with product at most $n$. Therefore

$$
\begin{aligned}
 \log B
 &\ge\log D_n-n\log2-n\left(\frac{\log3}{2}+\frac{\log n}{6}\right)\\
 &> n\left(\frac{\log n}{3}-\frac12-\log2-\frac{\log3}{2}\right)>n/4.
 \end{aligned}
$$

Here (2) gives $\log D_n>\tfrac12\log(n!)$, and integration gives
$\log(n!)>n\log n-n$. The final inequality uses $\log400>5.99$,
$\log2<0.694$ and $\log3<1.099$. The multiplier varies with the lift.
The prescribed signs need not come from a Brown root.

## 3. Bounds in the power order and the multiplier ring

For $n\ge8$ let $\alpha$ be a root of $G_n$, $K=\mathbb Q(\alpha)$,
$\mathcal O$ its ring of integers, $R=\mathbb Z[\alpha]$ and
$u_j=\alpha-j$ for $1\le j\le n$. Set $r_0=\lceil n/2\rceil$ and

$$
B_n^\ast=\frac{r_0!}{(8/3)^{r_0}(n+1)^{(\lfloor n/2\rfloor+1)/2}}.
$$

For an order $R\subseteq T\subseteq\mathcal O$ with $[T:R]<B_n^\ast$, the
units $-1,u_1,\ldots,u_{n-1}$ form a basis modulo unit squares, and
$\alpha$ cannot be written $\epsilon\gamma^2$ with $\epsilon\in T^\times$
and $\gamma\in T$. The index test applies in particular to

* $T=R$ whenever $n\ge240$,
* $T=(I:I)=\lbrace z\in K:zI\subseteq I\rbrace$, where $I=(m,\alpha) _ R$, whenever
  $n\ge32\thinspace000$ is Brown.

The second assertion concerns the multiplier ring of $I$. No upper
bound on $[\mathcal O:R]$ is assumed.

### Proof of the index test

First $G_n$ is irreducible. If it had a proper factorization, Gauss's
lemma gives monic integral factors. At $1,\ldots,n$ their values are
opposite units for odd $n$ and equal units for even $n$. The corresponding
sum or difference has degree below $n$ and vanishes at all $n$ points.
The sum cannot vanish identically, and equality of the factors gives
$G_n=U^2$. Then $U-1$ and $U+1$ partition the nodes into two sets of
$n/2$ roots each. At 1 the nonzero factor has absolute value 2 and is
a product of $n/2$ distinct positive differences, impossible for $n\ge8$.

There is a root $\alpha_j$ within $1/8$ of each node $j$. At either
endpoint the absolute value of $P_n$ is at least

$$
\frac18\prod_{i=1}^{j-1}(i-1/8)\prod_{i=1}^{n-j}(i-1/8)>1.
$$

The minimum for fixed $n$ has the lengths as equal as possible, by moving
one factor from the longer product to the shorter. Lengths 3 and 4 already
give a strict inequality. Thus the endpoint signs are opposite, giving
$n$ distinct real roots. In particular
$|\alpha_i-\alpha_j|\ge(3/4)|i-j|$. At the node itself $G_n(j)=(-1)^n$,
so the root is to the right for odd $j$ and to the left for even $j$.

Consider the square equation

$$
\beta^2=f(\alpha),\qquad f(X)=\pm X^b\prod_{j\in A}(X-j),\quad
 b\in\lbrace0,1\rbrace,\quad A\subseteq\lbrace1,\ldots,n\rbrace,\quad
 |A|\le\lfloor n/2\rfloor,\quad \deg f>0.
$$

If $\beta\in T$, multiplication by $D=[T:R]$ gives
$D\beta=P(\alpha)$ with $P\in\mathbb Z[X]$ of degree $r<n$. We must
have $2r\ge n$. Otherwise $P^2-D^2 f$ has degree below $n$ and vanishes
at $\alpha$, impossible because $f$ has a simple root. Interpolating $P$
at $\alpha_1,\ldots,\alpha_{r+1}$ bounds its nonzero integral leading
coefficient in absolute value by

$$
D(n+1)^{(\lfloor n/2\rfloor+1)/2}
 \left(\frac43\right)^r
 \sum_{j=1}^{r+1}\frac{1}{(j-1)!(r+1-j)!}
 =D(n+1)^{(\lfloor n/2\rfloor+1)/2}\frac{(8/3)^r}{r!}.
$$

The numerator bound uses $|P(\alpha_j)|=D\sqrt{|f(\alpha_j)|}$ and
each denominator uses the spacing above. Since $r!/(8/3)^r$ increases
for $r\ge r_0$, necessarily $D\ge B_n^\ast$.

The identity $\prod_{j=1}^n u_j=(-1)^{n+1}$ shows that the $u_j$ are
units. A product using more than half of them can be replaced by the
complementary product up to sign and a unit square. This reduces every
nontrivial relation on $-1,u_1,\ldots,u_{n-1}$, with or without a factor
$\alpha$, to the square test just proved or to the impossibility of a
square root of $-1$ in a real field. A product of the displayed $u_j$
cannot use all $n$ indices, so complementation introduces no spurious
trivial relation.

There are at most $n$ independent classes of units modulo their squares.
Indeed the logarithms of absolute values under the $n$ embeddings lie
in the sum-zero hyperplane. A bounded set of logs comes from finitely
many units since bounded conjugates bound the integer coefficients of
their characteristic polynomials. Thus the image is discrete. A maximal
real independent set of $r\le n-1$ image vectors generates a lattice of
finite index in the image by reduction to its bounded fundamental
parallelepiped. The image modulo its double therefore has $2^r$ elements,
by scaling indices. The kernel consists of $\pm1$. This proves the
basis assertion, and any expression $\alpha=\epsilon\gamma^2$ would
give one of the excluded relations by multiplying by the inverse unit.

### The two thresholds

At a Brown index set $x=-\alpha$ and
$Q(X)=(-1)^nG_n(-X)=\prod_{j=1}^n(X+j)+1=\sum q_iX^i$. Then
$q_0=m^2$, $q_1=n!\sum_{j=1}^n1/j$. For $d=\gcd(m,q_1)$ the multiplier
ring $S=(I:I)$ has

$$
[S:R]=d\le nL_n. \tag{7}
$$

In fact $I=m\mathbb Z+\sum_{j=1}^{n-1}\mathbb Z x^j$. Write
$mz=a_0m+\sum_{j=1}^{n-1}a_jx^j$ for $z\in S$. Comparing coefficients
in $xz\in I$ gives $m\mid q_1a_{n-1}$ and
$a_{i-1}\equiv q_i a_{n-1}\bmod m$ for $2\le i<n$. Thus
$a_{n-1}\bmod m$ determines the coset of $z$ modulo $R$ and has at most
$d$ possibilities. The element $\sum_{i=1}^n q_i x^{i-1}/d$ has coset
of order $d$. It belongs to $S$ since its products with $m,x$ lie in
$I$. Multiplication on the full lattice $I$ also gives integrality of
every element of $S$. Finally $d$ is coprime to $n!$, so it divides
$L_n\sum_{j=1}^n1/j\le nL_n$.

Integration gives $r!>(r/\exp(1))^r$, and $\exp(1)<11/4$. Thus

$$
B_n^\ast>\frac1{\sqrt{n+1}}
       \left(\frac{3n}{44\sqrt{n+1}}\right)^{r_0}.
$$

The base increases with $n$. At 240 it exceeds $21/20$, whose logarithm
exceeds $0.048$. Hence $\log B_n^\ast>0.024n-\tfrac12\log(n+1)>0$ from
240 onward. At 32,000 the base exceeds 12 and $\log12>2.48$, so

$$
\log B_n^\ast>1.24n-\tfrac12\log(n+1)>1.22n+\log n\ge\log d
$$

by (3) and (7). The middle inequality holds at 32,000 and its margin
increases thereafter.

### Consequences for class groups

Write $\rho$ for the dimension over $\mathbb F_2$ of the ordinary ideal
class group's elements killed by 2, and $\delta$ for the kernel dimension
of $R^\times/R^{\times2}\to\mathcal O^\times/\mathcal O^{\times2}$.
For $\ell=\lfloor(n-1)/2\rfloor$ the improved thresholds give

$$
\rho+\delta\ge\ell-2\qquad(n\ge240).
$$

If $n\ge400$ and $(\alpha)=J^2$ in $\mathcal O$, then $[J]$ generates
a direct factor of order two and $\rho+\delta\ge\ell-1$.

We recall the class field input. Totally positive field squareclasses
generating square ideals and represented by unit squares modulo four at
the primes over two give everywhere unramified quadratic extensions,
allowing the trivial extension. This space has dimension $\rho$. See
David S. Dummit and John Voight (2018), [*The 2-Selmer group of a number
field and heuristics for narrow class groups and signature ranks of units*,
Proceedings of the London Mathematical Society, Propositions 4.8 and
4.13(d), (4.14)](https://arxiv.org/pdf/1702.00092)
([DOI](https://doi.org/10.1112/plms.12143)). The ordinary class group
acts by the Artin map, sending each prime to its Frobenius. See Andrew
V. Sutherland, MIT 18.785 *Number Theory I* (2019), [Lecture 21, §§21.1
and 21.3](https://math.mit.edu/classes/18.785/2019fa/LectureNotes21.pdf)
and [Lecture 22, §§22.5–6](https://math.mit.edu/classes/18.785/2019fa/LectureNotes22.pdf).

Put $u_0=\alpha$, $v_i=u_{2i}u_{2i+1}$ for $0\le i\le\ell$. These are
totally positive by the root locations above. For $i\equiv j\bmod2$,
$v_i v_j\equiv v_i^2\bmod4$. Products of the $v_i$ with $1\le i\le\ell$
using an even number of indices of each parity are unit squares modulo
four and form a space of dimension $\ell-2$ in $R^\times/R^{\times2}$.
The pairs use disjoint indices and
omit $u_1$, so independence follows from the basis and the single product
relation among all the $u_j$ up to sign. At most $\delta$ dimensions
disappear in the maximal order. A unit there which is a square in the
field has a unit square root by integrality of the root and its inverse.
This proves the first inequality.

Suppose now that $(\alpha)=J^2$. Then $J$ is integral by ideal
factorization, and taking norms gives $n!+1=(N J)^2=m^2$. Every prime
of $J$ contains $\alpha$ and lies above a prime exceeding $n$. For
positive $i,j$ of equal parity, the Artin sign on $\sqrt{v_i v_j}$ at
$J$ is

$$
\chi(A_i A_j),\qquad A_i=2i(2i+1),\qquad
 \chi(k)=\left(\frac{k}{m}\right),
$$

where the last symbol is the Jacobi symbol. Indeed $v_i v_j$ reduces to
$A_i A_j$. At a prime of norm $p^f$ the Frobenius sign is the Legendre
symbol at $p$ raised to the $f$-th power, by the finite-field square
criterion. Multiplying with the ideal exponents gives the formula.

If all these signs were positive, $\chi(A_i)$ would depend only on the
parity of $i$. Put $A=\chi(2),\ B'=\chi(3),\ C=\chi(5)$. The two
constants from indices 1 and 2 are $AB',C$. Multiplicativity gives

$$
\chi(4r+1)=C\chi(r)\quad(r\ge1),\qquad
 \chi(4r+3)=B'\chi(2r+1)\quad(r\ge0)
$$

whenever the arguments are at most $n$. At 9 and 7 one gets $CA=1$
and $\chi(7)=1$. At 15 one gets $B'C=B'$, hence $A=C=1$. At 21 one
gets $B'=1$. Induction now gives $\chi(k)=1$ through $n$. For primes
$p\equiv3\bmod4$ through $n$, quadratic reciprocity gives
$\chi(p)=\epsilon(m/p)$, with $\epsilon$ as in §2 and $(m/p)$ the
Legendre symbol. See Richard G. Swan (1962), [*Factorization of polynomials
over finite fields*, Pacific Journal of Mathematics 12, §3](https://msp.org/pjm/1962/12-3/pjm-v12-n3-p27-p.pdf)
([DOI](https://doi.org/10.2140/pjm.1962.12.1099)), applied multiplicatively
in the odd denominator. As $m\equiv\pm1\bmod p$, this would force
$m\equiv\epsilon\bmod p$ for every such $p$ and $B=1$, contrary to (6).

Some Artin character therefore takes $[J]$ to $-1$. Since $[J]^2=1$,
the class group is the direct product of that character's kernel and
$\langle[J]\rangle$.
Finally $v_0v_2$ is totally positive, a unit square modulo four at two,
and generates $J^2$. Its field squareclass cannot have a unit representative
since that would make $J$ principal. It contributes one more independent
class, proving the stronger bound.

## 4. Local factors at two

We classify the factors over $\mathbb Q_2$ for $n\ge5$. First we give
the tables for even indices. The odd indices have simple residue roots
for $G_n$, and their classification is at the end of this section.

### Even indices

Let $n\ge6$ be even, $n/2=2^a s$ with $s$ odd, and put $D=2^a$.
Over $\mathbb F_2$ define

$$
Z=X(X+1),\qquad M=Z^s+1,\qquad
 g_0=X^2+X+1,\qquad g_1=X^3+X+1.
$$

The polynomial $M$ is squarefree since $M'=Z^{s-1}$. We have
$\bar G_n=M^D$ and $\bar F_n=M^{2D}$ in the respective variables.
For each monic irreducible $g\mid M$ of degree $f$ there is a unique
monic factor $G_g$ of $G_n$ over $\mathbb Z_2$ lifting $g^D$, by coprime
factor lifting. Write $F_g=G_g(Y^2)$, the corresponding lift of $g^{2D}$.
These blocks may factor further.

A pair $(e,f')$ in the tables denotes **one irreducible factor over
$\mathbb Q_2$** with ramification index $e$, residue degree $f'$ and
degree $ef'$. A prefix $2\times$ means two distinct such factors.
Each row applies to just the indicated $g$. Take the exceptional rows
first.

| Condition | $G_g$ | $F_g$ |
|---|---|---|
| $n\equiv6\bmod8$, $g=g_0$ | $(1,2)$ | $2\times(1,2)$ |
| $n\equiv42\bmod112$, $g=g_1$ | $(1,3)$ | $(1,6)$ |
| $n\equiv98\bmod112$, $g=g_1$ | $(1,3)$ | $2\times(1,3)$ |
| $n\equiv4\bmod8$, $g=g_0$ | See next table | See next table |
| All other blocks | $(D,f)$ | $(2D,f)$ |

In the remaining case $n=4s$ with $s\ge3$ odd, put

$$
h=(s-1)/2,\qquad d=v_2(s^2-1),\qquad w=(s^2-1)/2^d.
$$

Here $d\ge3$. The answer for **$g_0$ only** is

| Condition | $G_{g_0}$ | $F_{g_0}$ |
|---|---|---|
| $d$ odd | $(2,2)$ | $(4,2)$ |
| $d$ even, $w\equiv1\bmod4$ | $2\times(1,2)$ | $2\times(2,2)$ |
| $d$ even, $w\equiv3\bmod4$, $h$ odd | $(2,2)$ | $2\times(2,2)$ |
| $d$ even, $w\equiv3\bmod4$, $h$ even | $(2,2)$ | $(2,4)$ |

The four rows occur for $n=12,36,28,100$ respectively. Section 5 proves
this second table. In particular for even $n\ge6$ both $G_n$ and $F_n$
are irreducible over $\mathbb Q_2$ exactly when $n$ is a power of two.
Indeed for $s>1$ the factor $Z+1$ and its nonconstant complement in $M$
are coprime. For $s=1$ the only factor is $g_0$ and $8\mid n$.

### Local arguments used in both tables

Extend the valuation $v(2)=1$ to the algebraic closure. We use standard
facts about finite extensions of complete discretely valued fields. See
Andrew V. Sutherland, MIT 18.785 *Number Theory I* (2019), [Lecture 10,
Theorems 10.6, 10.15 and 10.25](https://math.mit.edu/classes/18.785/2019fa/LectureNotes10.pdf)
and [Lecture 11, Lemmas 11.2, 11.4 and Theorem 11.5](https://math.mit.edu/classes/18.785/2019fa/LectureNotes11.pdf).
A finite extension of $\mathbb Q_2$ has degree $ef$ and contains an
unramified subfield of degree $f$ with the same residue field. An
Eisenstein polynomial over a complete discrete valuation ring generates a
totally ramified extension of its degree. Its root generates the full
valuation ring over the base ring.

Fix a root $x$ of $g$ in $\mathbb F_{2^f}$ and let $L$ be the unramified
extension of $\mathbb Q_2$ with that residue field. Over $L$, lift the
factor $(X-x)^D$ of $\bar G_n$ or $(Y-x)^{2D}$ of $\bar F_n$. A root
of such a lift generates a field containing $L$, since its residue
generates $\mathbb F_{2^f}$ and lifts by a simple root of a monic lift
of $g$. Thus a degree $j$ factor irreducible over $L$ in this block
gives degree $fj$ over $\mathbb Q_2$. Distinct irreducible factors over
$L$ above the same $x$ give distinct factors over $\mathbb Q_2$. An
embedding carrying one root to another with the same residue fixes $x$
and therefore fixes $L$. This accounts for the whole block over
$\mathbb Q_2$ by degrees.

For a root $\alpha$ of $G_g$ with minimal polynomial $P$, put
$E=\mathbb Q_2(\alpha)$. If $\alpha$ is a square in $E$, then $P(Y^2)$
has two factors of degree $\deg P$. Each square root generates $E$, and an
embedding exchanging them would fix $\alpha$, hence $E$. A nonsquare
gives a single factor with field $E(\sqrt{\alpha})$.

We also use the following test in any finite extension $E$ of $\mathbb Q_2$.
Write $\mathcal O_E$ for its valuation ring. For $t\in\mathcal O_E$,
the unit $1+4t$ is a square precisely when the trace of $\bar t$ to
$\mathbb F_2$ is zero. Otherwise its square root generates the unramified
quadratic extension. Indeed, a square root $y$ must have $v(y-1)\ge1$.
If $v(y-1)<1$, the product $(y-1)(y+1)$ would have valuation less than
two. Writing $y=1+2z$ reduces the equation to $z^2+z=t$. The residue
map $z\mapsto z^2+z$ has two-element kernel and image the trace-zero
space. Trace is onto since its defining polynomial in a field of $2^f$
elements has degree $2^{f-1}$ and is nonzero. A residue root lifts by
the unit derivative, and an irreducible reduction gives the unramified
quadratic. In particular a rational 2-adic unit congruent to 1 modulo
eight is a square.

### The Eisenstein blocks for $4\mid n$

Take $H=G_n$ or $F_n$ and a lift $\omega$ of the residue $x$ to
$\mathcal O_L$. Set $z=\omega$ or $\omega^2$ respectively and
$u=z(z-1)$. Both $z$ and $z-1$ are units and $\bar u^s=1$.
There are $n/4$ nodes in each class modulo four. Expanding one correction
at a time around the nodes 0 and 1 gives

$$
P_n(z)\equiv u^{n/2}
 \left(1-2\frac n4\left(\frac1z+\frac1{z-1}\right)\right)\pmod4.
$$

Since $u^s\equiv1\bmod2$ and $D$ is even, $u^{n/2}\equiv1\bmod4$.
Consequently

$$
\overline{H(\omega)/2}=1+\frac{n/4}{\bar u}.
$$

This is nonzero unless $n/4$ is odd and $g=g_0$, since $\bar u=1$
requires $x^2+x+1=0$ for either substitution. The complementary factor
to the lift at $x$ takes a unit value at $\omega$. Therefore the lift
translated by $\omega$ is Eisenstein, giving the last row of the first
table in these cases.

### Simple residue roots for $n=4b+2$

Here $s=2b+1$, $D=1$ and every $G_g$ defines the unramified field $L$.
Take a root $\alpha$ with residue $x$. We first test whether $\alpha$
is a square modulo four in $\mathcal O_L$. If $\sigma$ is the automorphism
lifting Frobenius, then

$$
\alpha\text{ is a square modulo four}
 \iff G_n(\alpha^2)\equiv0\bmod4.
$$

In fact $\alpha\equiv y^2\bmod4$ implies
$\sigma(\alpha)\equiv\sigma(y)^2\equiv y^4\equiv\alpha^2\bmod4$.
Conversely the vanishing implies the last congruence between
$\sigma(\alpha)$ and $\alpha^2$ by uniqueness of the simple lift of
$x^2$. Apply $\sigma^{-1}$. If the test fails, take any lift $y$ of
the residue square root of $x$. Then $(Y+y)^2-\alpha$ is Eisenstein
at two over $L$, giving the default row for $F_g$.

There are $b+1$ nodes congruent to 2 and $b$ congruent to 3 modulo four.
For $z,z-1$ units,

$$
P_n(z)\equiv[z(z-1)]^s
 \left(1-\frac{2(b+1)}z-\frac{2b}{z-1}\right)\pmod4.
$$

Use $[\alpha(\alpha-1)]^{2s}\equiv P_n(\alpha)^2=1\bmod4$ and
$\alpha^2-1=(\alpha-1)^2+2(\alpha-1)$. Substitution gives

$$
\overline{G_n(\alpha^2)/2}
 =1+\frac1{x+1}+\frac{b+1}{x^2}+\frac b{(x+1)^2}
 =\frac{x^4+x^3+x^2+b+1}{x^2(x+1)^2}. \tag{8}
$$

For odd $b$ the numerator is $x^2g_0(x)$. Lift a root of $g_0$ to a
primitive cube root $\zeta$ in $L$. Direct reduction using
$\zeta^2+\zeta+1=0$ gives $P_6(\zeta)\equiv-1$ and
$P_8(\zeta)\equiv1\bmod8$. For instance
$P_4(\zeta)\equiv3+4\zeta$ and
$(\zeta-5)(\zeta-6)\equiv5+4\zeta\bmod8$. Since a block of eight
consecutive factors is unchanged modulo eight by a cyclic reordering
of the residues, $\alpha\equiv\zeta\bmod8$ for every $n\equiv6\bmod8$.
The unit $\zeta$ is a square and $\alpha/\zeta\equiv1\bmod8$ is a
square by the trace test. This gives the first row.

For even $b$ the numerator in (8) is $(x+1)g_1(x)$. The cubic $g_1$
has no binary root and is irreducible. At a root $x$, the element
$x(x+1)$ has order seven since it is neither zero nor one in
$\mathbb F_8$. Thus $g_1\mid M$ exactly when $7\mid s$. Together with
$n\equiv2\bmod8$, this means $n\equiv42\bmod56$.

The two classes modulo 112 must be distinguished. Take the lift $\eta$
of $x$ satisfying $\eta^3+6\eta^2+5\eta-1=0$. Modulo eight,
$\eta^7\equiv1$, and the following products can be checked by successive
multiplication.

| $j$ | $P_j(\eta)\bmod8$ |
|---:|---|
| 8 | $4+5\eta^2$ |
| 42 | $3+4\eta$ |
| 56 | $1+4\eta+4\eta^2$ |
| 98 | $3+4\eta^2$ |
| 112 | $1$ |

For a direct recurrence, multiplication of $A+B\eta+C\eta^2$ by
$\eta-j$ sends the coefficient triple to
$(C-jA,\ A-5C-jB,\ B-(6+j)C)$. The 112-block therefore preserves
every product modulo eight. The 56-block does not. In both classes
$\bar G_n'(x)=[x(x+1)]^{s-1}=x+1$, since $x^3=x+1$ and $7\mid s$.
Taylor expansion modulo eight and the unit derivative now give

$$
\alpha\equiv
 \begin{cases}
 \eta+4 & n\equiv42\bmod112,\\
 \eta+4(1+\eta)& n\equiv98\bmod112.
 \end{cases}
$$

After division by $(\eta^4)^2\equiv\eta\bmod8$, the unit has form
$1+4t$ with $\bar t=x^{-1}$ or $x^{-1}+1$ respectively. The reciprocal
polynomial $X^3+X^2+1$ gives trace one for $x^{-1}$, and the trace of
1 is one in degree three. The first case gives an unramified sextic,
the second two unramified cubics. This proves the first table apart from
the case deferred to §5.

### Odd indices

For odd $n\ge5$ write $a=(n-1)/2$, $b=a+1$ and
$c=\lfloor(n+1)/4\rfloor$. Here
$\bar G_n=X^a(X+1)^b+1$ is squarefree. Exactly one of $a,b$ is odd,
so any zero of the derivative lies at 0 or 1. For each monic irreducible
$g\mid\bar G_n$ of degree $f$ let $G_g$ lift $g$ and set $F_g=G_g(Y^2)$
as before. Then $G_g$ is a single unramified factor of degree $f$.

| Condition | $F_g$ |
|---|---|
| $n\equiv7\bmod8$, every $g$ | $2\times(1,f)$ |
| $n\equiv53\bmod56$, $g=X^3+X^2+1$ | $2\times(1,3)$ |
| All other blocks | $(2,f)$ |

Let $\alpha$ be a root of $G_g$ with residue $x$. The Frobenius test
modulo four applies as before. There are $c$ nodes of each of the two
classes 2 and 3 modulo four. Thus

$$
P_n(z)\equiv z^a(z-1)^b
 \left(1-\frac{2c}z-\frac{2c}{z-1}\right)\pmod4
$$

for $z,z-1$ units. Using $P_n(\alpha)=1$ in the calculation of (8)
and recalling that $G_n=P_n-1$, we obtain

$$
\overline{G_n(\alpha^2)/2}
 =\frac{b x^2(x+1)+c}{x^2(x+1)^2}.
$$

Whenever this is nonzero, the translated quadratic is Eisenstein as
before. For $n\equiv1,3\bmod8$ the numerator is $x^2(x+1)$ or 1,
respectively, so there is no exception.

For $n\equiv7\bmod8$ put $n+1=8k$. As polynomials,
$P_4(X-4)\equiv P_4(X)\bmod8$, since $P' _ 4\equiv0\bmod2$. Thus
$P_8\equiv P_4^2\bmod8$. This gives

$$
\alpha\equiv\alpha-8k=P_{8k}(\alpha)\equiv P_4(\alpha)^{2k}\pmod8.
$$

The congruence is to a unit square. The trace test then gives an actual
square in the unramified field, proving the first row for all $g$.

For $n\equiv5\bmod8$ the numerator is $x^3+x^2+1$. Its roots have order
seven and satisfy $x+1=x^{-2}$. Consequently $x^a(x+1)^b=x^{-a-2}=1$
exactly when $7\mid a+2$, which here means $n\equiv53\bmod56$.
Take the lift $\theta$ of $x$ satisfying $\theta^3-5\theta^2-6\theta-1=0$.
Then $\theta^7\equiv1\bmod8$ and

$$
P_{53}(\theta)\equiv P_{56}(\theta)\equiv1+4(\theta+\theta^2)\pmod8 .
$$

These identities follow by multiplying by $\theta-j$ on triples via
$(A,B,C)\mapsto(C-jA,\ A+6C-jB,\ B+(5-j)C)$. For $n=53+56l$ this
gives $P_n(\theta)\equiv1+4(l+1)(\theta+\theta^2)\bmod8$. Since
$\bar G_n'(x)=1/(x+1)=x^2$, the simple root has

$$
\alpha/(\theta^4)^2=1+4t,\qquad
 \bar t=(l+1)(x^{-2}+x^{-1}).
$$

Indeed the correction from $\theta$ to $\alpha$ divided by 4 reduces to
$(l+1)(x+x^2)/x^2$. The trace of $\bar t$ is zero, proving the second
row for both possible parities of $l$.

## 5. The remaining quadratic residue factor for $n=4s$

Assume $s=2h+1\ge3$ is odd. Continue to write $d=v_2(s^2-1)$ and
$w=(s^2-1)/2^d$. We work over the unramified quadratic field $L$ with
residue field $\mathbb F_4$. Choose $\omega$ with
$\omega^2-\omega+1=0$, so $\bar\omega$ is a root of $g_0$ and
$-\omega$ is a primitive cube root of unity.

The main calculation identifies the field of a root $\alpha$ of $G_n$
reducing to $\bar\omega$ as

$$
E=\mathbb Q_2(\alpha)=L\bigl(\sqrt{s^2-1}\bigr). \tag{9}
$$

This includes the case $E=L$, in which the block has two different
roots over $L$ with that residue.

### Centering the four consecutive factors

Put $Q(X)=X^2-5X+5$, so $P_4=Q^2-1$. Write

$$
X_0=X-4h,\qquad T=Q(X_0),\qquad \lambda=2X_0-5,\qquad
 \lambda^2=4T+5 .
$$

The $s$ blocks in the product for $P_n$ have arguments $X_0-4i$ with
$-h\le i\le h$. Since
$Q(X_0-4i)=T+16i^2-4i\lambda$, pairing $i$ and $-i$ gives

$$
\begin{aligned}
 G_n(X)&=R(T),\qquad R(T)=1-(1-T^2)\prod_{i=1}^{h} A_i(T),\\
 A_i(T)&=1-2(U^2+B)+(U^2-B)^2,\qquad
 U=T+16i^2,\quad B=16i^2(4T+5).
 \end{aligned}
$$

The sign uses that $s$ is odd. In particular
$R(T)\equiv1-(1-T^2)^s\bmod16$. We claim that

$$
R(0)\equiv \frac{20}{3}(s^2-1)s\pmod{2^{d+5}},\qquad
 R'(0)\equiv0\pmod{2^{d+3}}. \tag{10}
$$

The factor $1/3$ represents the inverse of three in $\mathbb Z_2$.

Let $u=v_2(h(h+1))=d-2\ge1$. For any integral polynomial $H$ with
$H(0)=0$,

$$
2^{u-1}\mid\sum_{i=1}^{h} H(i).
$$

Indeed, the sum on a full block of length $2^u$ is divisible by $2^{u-1}$
by induction from $u=1$. The two half-blocks agree term by term modulo
$2^{u-1}$. Either $h$ or $h+1$ is a multiple of $2^u$, and in the latter
case the extra endpoint contributes a multiple of $2^u$.

Direct expansion at $z=i^2$ gives

$$
\begin{aligned}
 A_i(0)&=1-160z+5888z^2-40960z^3+65536z^4=1+32b_i,\\
 A_i'(0)&=-192z+5120z^2-16384z^3 .
 \end{aligned}
$$

Each $b_i$ is an integral polynomial in $i$ with zero constant term.
For $j\ge1$, the power sum $p_j=\sum_i b_i^j$ is divisible by $2^{u-1}$.
Let $e_j$ denote the elementary symmetric sums in the $b_i$, with $e_0=1$.
Comparing coefficients of the derivative of $\prod_i(1+b_i t)$ with
the product times $\sum_i b_i/(1+b_i t)$ gives

$$
j e_j=\sum_{l=1}^j(-1)^{l-1}p_l e_{j-l}.
$$

Thus $v_2(32^j e_j)\ge5j+u-1-v_2(j)\ge u+8$ for $j\ge2$,
with zero understood to have infinite valuation. Only the linear sum
in the product $\prod A_i(0)$ matters modulo $2^{u+7}$. In that sum
the coefficients of $z^2,z^3,z^4$ are all multiples of 256. The same
block argument leaves

$$
R(0)\equiv160\sum_{i=1}^h i^2
 =\frac{80}{3}h(h+1)(2h+1)
 =\frac{20}{3}(s^2-1)s\pmod{2^{u+7}}.
$$

For the derivative, $A_i'(0)/64$ is an integral polynomial with zero
constant term. Modulo $2^u$, replace $1/A_i(0)$ by the first $u$ terms
of the geometric series in $-32b_i$. Applying the block argument to
the resulting polynomial shows that
$\sum_i A_i'(0)/A_i(0)$ is divisible by $2^{u+5}$. Multiplying by
$-\prod_i A_i(0)$ gives $R'(0)$. This proves (10).

### The local quadratic in the centered variable

Modulo two, the root zero of $R$ has multiplicity two, since $s$ is odd.
Lift this coprime block to write

$$
R(T)=(T^2+bT+c)V(T),\qquad V(0)\in\mathbb Z_2^\times .
$$

From (10), $v(c)=d+2$ and $v(b)\ge d+2$, using
$R'(0)=bV(0)+cV'(0)$. The coefficient of $T^2$ gives $V(0)\equiv s\bmod8$
by $R(T)\equiv1-(1-T^2)^s\bmod16$. Hence

$$
c\equiv \frac{20}{3}(s^2-1)\pmod{2^{d+5}}.
$$

Since $v((b/2)^2)\ge2d+2\ge d+5$, the quantity
$\Delta=(b/2)^2-c$ satisfies

$$
\frac{\Delta}{4(s^2-1)}\equiv-\frac53\equiv1\pmod8 .
$$

It follows that $\Delta$ has the squareclass of $s^2-1$ over $\mathbb Q_2$.
The two distinct roots $t=-b/2\pm\sqrt\Delta$ have valuation $1+d/2>2$,
since $v(b/2)\ge d+1$.

For each $t$, the equation $Q(X-4h)=t$ has a unique lift of
$\bar\omega$ in $L(t)$ by its unit derivative. Conversely a root
$\alpha$ reducing to $\bar\omega$ generates a field containing $L$, and
$Q(\alpha-4h)$ must be one of these two $t$, since $V(0)$ is a unit.
This proves (9).

### Taking the second square root

We have $Q(\omega-4h)\equiv4(1-\omega+h)\bmod8$. Since $v(t)>2$,
the unit derivative gives $\alpha\equiv\omega\bmod4$ and

$$
\alpha=\omega(1+4z),\qquad
 \bar z=1+(h+1)\bar\omega^{-1}. \tag{11}
$$

Indeed $Q(\alpha-4h)-Q(\omega-4h)$ is $\alpha-\omega$ times a unit
reducing to one. In all cases below $E$ has residue field $\mathbb F_4$,
so $\operatorname{Tr}(\bar z)=h+1\bmod2$. The trace of 1 in degree two
is zero and that of $\bar\omega^{-1}$ is one.

If $d$ is even and $w\equiv1\bmod4$, then $w$ is a square in $L$ by
the trace test of §4, since $(w-1)/4$ is rational and integral. Both
$t$ therefore belong to $L$, giving two unramified quadratics for
$G_{g_0}$. In each case $-\omega$ is a square in $L$ since it has
order three. Thus $\alpha$ has the form $-y^2(1+4z)$ for a unit $y$.
The equation for $\sqrt\alpha/y$ translated by 1 is Eisenstein at two,
with constant $2+4z$. This gives two factors with $(e,f')=(2,2)$ for
$F_{g_0}$.

If $d$ is even and $w\equiv3\bmod4$, the same trace test shows that
$-w$ is a square in $L$. Hence $E=L(\sqrt{-1})$, a ramified quadratic
over $L$ by the Eisenstein polynomial $(X+1)^2+1$. There is one quartic
factor of $G_{g_0}$. Now $\omega$ is a square in $E$. By (11) and the
trace test, $\alpha$ is a square for odd $h$. For even $h$ its square
root generates an unramified quadratic extension. This gives the last
two rows of the second table for even indices.

If $d$ is odd, $E=L(\pi)$ with $\pi^2=2w$, a ramified quadratic by
Eisenstein. Choose $y\in L$ with $y^2=-\omega$. For $\beta^2=\alpha$,
write $Z=(\beta/y-1)/\pi$. Equation (11) gives

$$
Z^2+\frac{\pi}{w}Z+\frac{1+2z}{w}=0 .
$$

Translate by $Z=1+V$. The linear coefficient $2+\pi/w$ is divisible
by $\pi$. The constant $(w+1+\pi+2z)/w$ is divisible by $\pi$ exactly
once, since $w+1$ and $2z$ belong to $\pi^2\mathcal O_E$. Thus the
translated polynomial is Eisenstein at $\pi$. This proves the first
row and completes the classification.

### Corollary on indices of the polynomial orders at two

For $H=G_n$ or $F_n$ let $A_H=\mathbb Z_2[X]/(H)$ and let
$\mathcal O_H$ be the product of the valuation rings of the fields of
its irreducible factors over $\mathbb Q_2$. The factors are distinct
by the arguments above. Define $i(H)$ by
$[\mathcal O_H:A_H]=2^{i(H)}$. Put $c_2=i(F_n)-2i(G_n)$. For $n\ge5$
the factor classifications give the following exact indices.

| Condition | $i(G_n)$ | $c_2$ |
|---|---:|---:|
| $n\equiv7\bmod8$ | 0 | $n$ |
| $n\equiv53\bmod56$ | 0 | 3 |
| All other odd $n$ | 0 | 0 |
| $8\mid n$ | 0 | 0 |
| $n\equiv6\bmod8$ | 0 | 2 |
| $n\equiv42\bmod56$ | 0 | 3 |
| $n\equiv2\bmod8$ and $7\nmid n$ | 0 | 0 |
| $n=4s$, $s$ odd, $d$ odd | $d+1$ | 2 |
| $n=4s$, $s$ odd, $d$ even, $w\equiv1\bmod4$ | $d+4$ | 0 |
| $n=4s$, $s$ odd, $d$ even, $w\equiv3\bmod4$ | $d+2$ | 4 |

**The base order.** The coprime blocks over $\mathbb Z_2$ split the
order by the Chinese remainder theorem. In the block lifting $g^m$ the
order contains $\mathcal O_L$. To see this, lift the residue generator
to a root of a monic integral lift of $g$ by Newton iteration inside the
block order. The initial error is nilpotent modulo two and the derivative
is a unit there by coprimality with $g^m$. At each step the derivative
remains a unit and the error is squared up to a ring factor. Thus iteration
converges by completeness. The root generates $\mathcal O_L$, since its
residue generates the unramified residue extension. This also applies
when the block order has several field factors, using the same residue
generator in each.

In the default rows for both parities, the simple lifts or translated
Eisenstein generators in §4 give the full valuation rings in both
orders. The simple lifts for $G_n$ when $4\nmid n$ are likewise
maximal. For $G_n$ this leaves only $g_0$ when $n=4s$ with $s$ odd.
In that block let $t=Q(X-4h)$ in the order. The reduction of $t$ is
$g_0(X)$ in $\mathbb F_2[X]/(g_0^2)$, a nonzero nilpotent. Thus $1,t$
are a basis over $\mathcal O_L$ by reduction modulo two, since their
reductions span the two-dimensional space over $\mathbb F_4$. In
particular the block order is $\mathcal O_L[t]$. As $V(t)$ is a unit
for the complement in the factorization of $R$, we have $t^2+bt+c=0$.

Set $r=\lfloor(d+2)/2\rfloor$ and $\sigma=(t+b/2)/2^r$. By the
calculation of $\Delta$, we have

$$
\sigma^2=2^{d\bmod2} w\kappa^2
 \quad\text{for some }\kappa\in\mathbb Z_2^\times .
$$

Passing to $\mathcal O_L[\sigma]$ costs index $2^{2r}$ by the two bases
$1,t$ and $1,\sigma$. For odd $d$ this is the full order by Eisenstein.
For even $d$ and $w\equiv3\bmod4$, translation by 1 makes the equation
of $\sigma/\kappa$ Eisenstein. For even $d$ and $w\equiv1\bmod4$, the
two components of $\sigma$ are opposite units of $L$. The order
$\mathcal O_L[\sigma]$ consists of pairs in $\mathcal O_L^2$ congruent
modulo two, of index $|\mathbb F_4|=4$. These three cases give the
column $i(G_n)$.

**The relative order.** With $X=Y^2$, the order $A_{F_n}$ has basis
$1,Y$ over $A_{G_n}$. Passing to the same basis over $\mathcal O_{G_n}$
costs index $2^{2i(G_n)}$. What remains is the index of
$\mathcal O_E[Y]/(Y^2-\alpha)$ in its full order for each field $E$
from $G_n$, with the indices multiplied over all components.

If $\alpha=y^2(1+4u)$ with $y$ a unit, adjoining
$Z=(Y/y-1)/2$ gives $Z^2+Z=u$. The latter order is full by its
separable reduction, including when it splits into a product of two
copies of $\mathcal O_E$. The basis change contributes index
$|\mathcal O_E/2\mathcal O_E|=2^{[E:\mathbb Q_2]}$. This applies to
the simple-root exceptions for both parities in §4 and to even $d$ with
$w\equiv3\bmod4$ here. For $n\equiv7\bmod8$ the degrees of the affected
fields sum to $n$. In the case of odd $d$, the Eisenstein
calculation above replaces 2 by $\pi$ in the basis change and gives
index $|\mathbb F_4|=4$. For even $d$ with $w\equiv1\bmod4$, each
relative generator already gives the full order by the translated
Eisenstein equation without division. This proves the last column.

**Application to §3.** Return to the notation $R=\mathbb Z[\alpha]$
and $S=(I:I)$ of §3, the latter when $n$ is Brown. For $n\ge240$
the 2-part of $[\mathcal O:R]$ is $2^{i(G_n)}$, by completion of the ring
of integers
([Sutherland, Lecture 11, Corollary 11.26](https://math.mit.edu/classes/18.785/2019fa/LectureNotes11.pdf)).
When $i(G_n)>0$ we have $n=4s$ with $s$ odd. Exactly one of $s-1,s+1$
has valuation one, so $2^d\le2(s+1)$. Thus in all cases

$$
2^{i(G_n)}\le8n+32<n^2 .
$$

Indeed in the nonzero cases the index is at most $16\cdot2^d$.
For an order $T$ in §3 let $T^{(2)}$ consist of the elements of
$\mathcal O$ taken into $T$ by some nonnegative power of two. This is
an order and $T^{(2)}/T$ is the 2-primary subgroup of $\mathcal O/T$.

For $n\ge264$ the base in the lower bound for $B_n^\ast$ exceeds $11/10$,
so $\log B_n^\ast>0.0475n-\tfrac12\log(n+1)>\log(8n+32)$. The last
margin increases from 264. From 240 through 263 the only nonzero
$i(G_n)$ occur at $244,252,260$, with values $4,8,8$. The bound in §3
gives $\log B_n^\ast>\log16$ from 240. From 252 the base exceeds $27/25$,
giving $\log B_n^\ast>0.038n-\tfrac12\log(n+1)>\log256$.
The unit basis and the exclusion of $\alpha=\epsilon\gamma^2$ therefore
apply also to $R^{(2)}$ at every $n\ge240$.

At a Brown index $[S:R]$ in (7) is odd. Hence $[S^{(2)}:S]=2^{i(G_n)}$
and $[S^{(2)}:R]<n^3\exp(1.22n)$. For Brown $n\ge32\thinspace000$
this is still below $B_n^\ast$ because
$0.02n>3\log n+\tfrac12\log(n+1)$. The same conclusions apply to
$S^{(2)}$. The odd part of $[\mathcal O:R]$ remains uncontrolled.

## 6. Two finite checks for powers of two

For each exponent $a=3,\ldots,128$ put $n=2^a$. Take the corresponding
positive even offset $r$ in [the table in §10 of the companion
article](2026-12-12-field-squares.md) and put $p=n+r+1$. The two methods
in [powers_two.py](../../scripts/arithmetic/powers_two.py) each certify
$p$ prime and compute a nonzero nonsquare residue of $n!+1$ modulo $p$.
They agree on the prime, residue and sign in each of the 126 rows.
The common input is the sequence of offsets. No code from the article
is executed. Its decimal offsets joined by commas without spaces or a
trailing delimiter have SHA-256
`ddb415099e481a32ca35ea957d740e8627ed167ed18d3cd4bab2866cfdb29b05`.

### Method A uses one generator of full order

Factor $p-1$ with multiplicities and check the product. Recursively
certify every distinct prime factor $q$ down to 2. Seek one $b$ with

$$
b^{p-1}\equiv1\bmod p,\qquad
 b^{(p-1)/q}\not\equiv1\bmod p\quad\text{for every }q\mid p-1
 \text{ prime}.
$$

The first condition gives a unit of order dividing $p-1$. Any proper
divisor would divide $(p-1)/q$ for some such $q$, so the order is exactly
$p-1$. A composite modulus has fewer units. For factoring, this method
tries small divisors through 100 and compares a quadratic orbit at two
speeds. The base-two Fermat test only selects a candidate for recursion.

Compute $f=r!\bmod p$ by successive modular multiplications. Wilson's
theorem follows by pairing each nonzero residue with its inverse, leaving
$1,-1$. Reflecting the last $r$ factors gives $n!f\equiv-1\bmod p$
because $r$ is even. The method records $1-f^{p-2}\bmod p$ and tests

$$
(f(f-1))^{(p-1)/2}\equiv-1\bmod p .
$$

Here $f(f-1)\equiv f^2(n!+1)\bmod p$, and a nonzero square raised to
$(p-1)/2$ would give 1.

### Method B bounds every prime divisor from below

Independently split a divisor $F$ of $p-1$ until $F^2>p$. Check divisibility
after each factor. For each distinct prime $q$ used in $F$, recursively
certify $q$ and seek a base $b_q$, allowed to depend on $q$, with

$$
b_q^{p-1}\equiv1\bmod p,\qquad
 \gcd\negthinspace\left(b_q^{(p-1)/q}-1,p\right)=1.
$$

For any prime divisor $l$ of $p$, the order of $b_q$ modulo $l$ divides
$p-1$ and does not divide $(p-1)/q$. Hence the full $q$-part of $p-1$
divides $l-1$. Thus $F\mid l-1$, giving $l>\sqrt p$ and proving
primality. This method uses trial division to settle candidates up to
1,000. For splitting it strips divisors below 1,000 and compares quadratic
orbit points to checkpoints renewed after doubling blocks. The base-three
Fermat test only selects a candidate for recursion. Both methods stop
with an error if a required certificate cannot be found.

Starting at $n=8$ and doubling, form the literal integer
$T=\prod_{j=n+1}^{p-1} j$ and use the inverse modulo $p$ to compute
$1-T^{-1}\bmod p$. This is $n!+1\bmod p$ by Wilson. Evaluate its Jacobi
symbol by removing powers of two and exchanging odd arguments by quadratic
reciprocity, as in [Swan, §3](https://msp.org/pjm/1962/12-3/pjm-v12-n3-p27-p.pdf).
Since the denominator has been proved prime, a value of $-1$ excludes
a square.

### Reproduction

Run from the repository root with its Python 3.14.6 environment. The
verifier needs only the standard library. The [tests](../../tests/test_powers_two.py)
use the project's existing pytest dependency.

```sh
nice -n 19 .venv/bin/python -IB scripts/arithmetic/powers_two.py
nice -n 19 .venv/bin/python -IB -m pytest -p no:cacheprovider -q tests/test_powers_two.py
```

The verifier prints

```text
a=3..128 nonresidues=126
max_offset=3538 offset_sum=54638
rows_sha256=ac46441df21e7748df9a0e2b70a486241195f8d6c1c83053fa9375fdf86f0d4d
```

The digest covers the ASCII rows in increasing exponent order, each
containing $a,r,p$, the least nonnegative residue of $n!+1$ and its
character, separated by single spaces and terminated by a line feed.
The tests also check small literal factorials, corrupted inputs, missing
prime factors, false positives, the rational bounds of §§2–3, and the
local calculations in §§4–5. In particular they enumerate squares modulo
eight in the unramified quadratic and cubic rings, compare (10) with
the coefficients obtained by pairing nodes $j$ and $n+1-j$, and lift
the full centered quadratic factor in 15 examples.

This calculation excludes 126 specified indices. It gives no bound on
the number of larger exponents that might be Brown.
