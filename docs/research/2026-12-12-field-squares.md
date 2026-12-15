# Squares in the factorial field, its orders and two group rings

**December 12, 2026 · Informal AI mathematics.** This article develops
[PRO-09](2026-12-12-pro-09-exact-structures.md), especially §§6, 8.4 and 14–15.
[Later estimates and a second check of the prime table](2026-12-12-field-supplement.md) sharpen §§5–6 and 10. No human or Lean
verification of these extensions is claimed. The [claim index](../../INDEX.md)
records the project's assessments. No result here uses abc or any of the
standing announcement hypotheses.

A **Brown index** is a positive integer $n$ such that $n!+1=m^2$ for a positive
integer $m$. Put

$$
P_n(X)=\prod_{j=1}^n(X-j),\qquad G_n(X)=P_n(X)+(-1)^n,\qquad
 F_n(Y)=G_n(Y^2).
$$

For $n\ne4$ let $\alpha$ be a root of $G_n$, $K=\mathbb Q(\alpha)$,
$R=\mathbb Z[\alpha]$ and $\mathcal O$ the ring of integers of $K$.
We will prove that $[K:\mathbb Q]=n$ and $N_{K/\mathbb Q}\alpha=n!+1$.

The two odd known solutions illustrate four questions about squares.

| Property | $n=5$, $m=11$ | $n=7$, $m=71$ |
|---|---|---|
| Is $\alpha$ a square in $K$? | No | No |
| Is the ideal $(m,\alpha)$ principal in $R$ or $\mathcal O$? | Yes in both | No in either |
| Is $F_n$ irreducible over some completion of $\mathbb Q$? | Yes, precisely at 2 | No |
| Is one plus the regular object of $S_n$ a square in the Burnside or representation ring? | Yes in both rings | No in either |

Here are the general results behind these differences.

* $F_n$ is irreducible over $\mathbb Q$ for **every** $n\ne4$. At a Brown
  index it factors modulo every prime and over every odd $\mathbb Q_p$.
  Sections 2 and 10 give the exact test at two. For even $n\ge6$,
  irreducibility over $\mathbb Q_2$ is equivalent to $n$ being a power of two.
* At a square specialization the multiplier ring makes the canonical
  ideal invertible. Its square is the distinguished principal ideal times
  an explicit conductor. This includes the nonreduced example at four.
  In the maximal order at $n=p-1$, $p\ge7$ prime, $(\alpha)$ always has
  a prime factor of exponent one above $p$.
* For $n\ge10\thinspace000$, if $(\alpha)$ is a square ideal in $\mathcal O$, its
  square root represents a direct factor of order two in the ordinary class
  group, whose 2-rank is at least two. The same holds at seven. The key
  arithmetic input is an explicit imbalance between the factorial prime
  powers in the two odd residue classes modulo four. Section 6 gives a
  separate elementary argument in the power order.
* The integral Gram condition in PRO-09-N1 is equivalent to a square in
  the character or Burnside ring of **any abelian group of order $n$**.
  Section 8 classifies the corresponding squares for $S_n$ with an arbitrary
  number of regular copies when $n\ge7$. Section 10 counts the character
  roots and shows which squares come from actual sets.

The class group assertion requires a square **ideal**. A square norm alone
need not give one. No argument below excludes a fourth index.

## 1. Global irreducibility

### The two degrees

First, $G_n$ is irreducible over $\mathbb Q$ except at four. Here is the
consecutive case of the Westlund–Flügel result recorded by Lenny Jones
and Alicia Lamarche (2016), [*The irreducibility of polynomials related to
a question of Schur*, Involve 9, §1, p. 453](https://msp.org/involve/2016/9-3/involve-v9-n3-p09-p.pdf)
([DOI](https://doi.org/10.2140/involve.2016.9.453)).
We use their historical account and give the proof. Their normalization
in (1-2) moves a node to zero. A translation before substituting $Y^2$
can change the resulting irreducibility question.

By Gauss's lemma a proper factorization can be taken monic over the integers.
At each $1,\ldots,n$ the factors take opposite unit values for odd $n$ and
equal unit values for even $n$. Their sum or difference has degree below
$n$ and vanishes at all $n$ points. The sum cannot vanish identically, and
equality of the factors gives $G_n=U^2$. The roots of $U-1$ and $U+1$
partition $1,\ldots,n$. At 1 the nonvanishing factor has absolute value
2, a product of $n/2$ distinct positive differences. Hence $(n/2)!\le2$.
The case $n=2$ fails because the difference is 1. At four one has
$G_4=(X^2-5X+5)^2$.

Now take $n\ne4$. A root $\beta$ of $F_n$ has $\mathbb Q(\beta^2)$
of degree $n$, so its degree is $n$ or $2n$. Reducibility is equivalent
to $\alpha$ being a square in $K$. In that case the conjugates of $\beta$
give exactly one square root of each conjugate of $\alpha$. Thus

$$
F_n(Y)=(-1)^n U(Y)U(-Y)
 \quad\text{for a monic }U\in\mathbb Z[Y]\text{ of degree }n. \tag{1}
$$

This degree argument works over any field of characteristic zero when
$G_n$ is irreducible there.

### A lower bound at one integer

For $n\ge5$ there is exactly one root $\alpha_j$ of $G_n$ in each
$(j-1/2,j+1/2)$, and

$$
\alpha_j>j\ \text{for odd }j,\qquad
 \alpha_j<j\ \text{for even }j.
$$

Indeed, the absolute product at $k+1/2$ is $B_kB_{n-k}$ with
$B_i=\prod_{l=1}^i(l-1/2)$ and $B_0=1$. The ratio of consecutive products
is $(k+1/2)/(n-k-1/2)$. The minimum is central and at least
$B_2B_3=45/32$ for $n\ge5$. Thus the shift by one preserves the signs at
the endpoints. They alternate, and $G_n(j)=(-1)^n$ gives the indicated
side of $j$. Compare the critical-value argument in
[U2.5](../../branches/U-central-polynomial-states.md).

If (1) holds, write the roots of $U$ as $\epsilon_j\sqrt{\alpha_j}$
with $\epsilon_j=\pm1$. Since $F_n(1)=(-1)^n$, both $U(1)$ and $U(-1)$
have absolute value 1. Yet

$$
|U(-\epsilon_1)|
 \gt2\prod_{j=2}^n\bigl(\sqrt{j-1/2}-1\bigr).
$$

For $j=2,\ldots,9$ lower bounds for the factors, in tenths, are
$2,5,8,11,13,15,17,19$. Squaring checks each bound. Twice their product
divided by $10^8$ is $110853600/10^8>1$, and every further factor exceeds
one. This contradicts (1) for $n\ge9$.

For $n=1,2,3,6,8$, the norms $2,3,7,721,40321$ lie strictly between
consecutive squares with lower roots $1,1,2,26,200$. For the two remaining
indices the following table is enough.

| $n$ | $p$ | $a$ | $G_n(a)\bmod p$ | $G' _ n(a)\bmod p$ | $a^{(p-1)/2}\bmod p$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 7 | 6 | 0 | 1 | $-1$ |
| 7 | 13 | 11 | 0 | 4 | $-1$ |

In each row $Y^2-a$ is irreducible modulo $p$ and divides $F_n$ exactly
once. It is fixed by $Y\mapsto -Y$, so its multiplicity in (1) would be
even. This proves the claimed classification of $F_n$.

## 2. Reduction modulo a prime and factorization over a completion

The difference matters even at the known solutions. Robert Guralnick,
Murray M. Schacher and Jack Sonn (2005), [*Irreducible polynomials which
are locally reducible everywhere*, Proceedings of the American Mathematical
Society 133, §§1–3, Theorem 3.2](https://arxiv.org/pdf/math/0404069)
([DOI](https://doi.org/10.1090/S0002-9939-05-07855-X)), prove the existence
of irreducible polynomials reducible over every $\mathbb Q_p$ in each
composite degree. Here the polynomial is prescribed.

For every $n$,

$$
\operatorname{disc} F_n
 =4^n(n!+1)(\operatorname{disc} G_n)^2.
$$

Each pair $\pm\sqrt{\alpha_i}$ contributes $4\alpha_i$. The cross terms
for two pairs contribute $(\alpha_i-\alpha_j)^4$. When roots repeat both
sides vanish. For $n\ne4$ this is a nonzero square precisely at a Brown
index. At such an index the reduction of $F_n$ is reducible at every prime.
At two it is a square. At primes dividing the discriminant it has repeated
roots. Elsewhere the Vandermonde product of the roots lies in the residue
field because its square is a nonzero square there. Frobenius must act
evenly, ruling out a single cycle of length $2n$. At four the polynomial
is itself a square. This recovers PRO-09-L18.

### Odd primes at odd Brown indices

Suppose $n\ge5$ is odd and Brown. Then $F_n$ is reducible over
$\mathbb Q_p$ for **every odd prime** $p$, including ramified primes.
Here and below we use the elementary coprime factor form of Hensel lifting.
Given a monic product $AB$ correct modulo $p^k$, add $p^k a,p^k b$ to the
factors. Modulo $p$, the correction $aB+bA$ can be prescribed arbitrarily
below the total degree when $\deg a<\deg A$, $\deg b<\deg B$ and $A,B$
are coprime. The linear map has zero kernel and equal dimensions.
Iteration gives factors over $\mathbb Z_p$. A simple root lifts by the
same procedure using its nonzero derivative.

If $G_n\bmod p$ has two distinct irreducible factors, split it into coprime
groups and lift. Otherwise write it as $h^e$ with $h$ monic irreducible of
degree $f$. Both $e$ and $f$ are odd. We cannot have $h=X$, since
$G_n(1)=-1\ne1$ modulo $p$. For a root $a$ of $h$, its finite-field norm
is $(-1)^fh(0)$ and the $e$-th power of that norm is $m^2\bmod p$.
The norm is a nonzero square, so $a$ is a square in $\mathbb F_{p^f}$.
Indeed the quadratic character of the norm raises $a$ to $(p^f-1)/2$.
The square roots $\pm b$ of $a$ each have degree $f$ and lie in disjoint
Frobenius orbits. A power of Frobenius fixing $a$ fixes its entire field.
Thus $h(Y^2)^e$ has two coprime factors of positive degree, and these lift.

### At two

For **every odd $n\ge5$**, put $a=(n-1)/2$, $b=a+1$. Then

$$
F_n\text{ is irreducible over }\mathbb Q_2
 \iff X^a(X+1)^b+1\text{ is irreducible over }\mathbb F_2
       \ \text{and}\ n\not\equiv7\pmod8. \tag{2}
$$

The displayed polynomial on the right is $\bar G_n$. Its derivative
has no zeros outside $0,1$ because exactly one of $a,b$ is odd.
Both points are nonroots. If it factors, coprime lifting applies.

Assume now that $\bar G_n$ is irreducible. Then $G_n$ is irreducible
over $\mathbb Q_2$ by monicity and reduction. Write
$A=\mathbb Z_2[X]/(G_n)$, $z=X\bmod G_n$, $k=A/2A$.
The ring $A$ is complete. An element with nonzero residue has an inverse
by geometric series, so every nonzero element of its fraction field is
a power of 2 times a unit. The degree argument for (1) reduces the question
to whether the unit $z$ is a square in $A$.

First, $z$ is a square modulo 4 precisely when $G_n(z^2)=0\bmod4$.
Lift the simple root $\bar z^2$ to a root of $G_n$ in $A$ modulo 4.
Substitution gives an automorphism $\sigma$ of $A/4A$, since it reduces
to Frobenius on $k$ and its matrix has odd determinant. If $z=y^2$
modulo 4, then $\sigma(z)=\sigma(y)^2=y^4=z^2$ modulo 4 because
$\sigma(y)=y^2$ modulo 2. Conversely the displayed vanishing allows the
substitution $z\mapsto z^2$, whose inverse makes $z$ a square.

There are $c=\lfloor(n+1)/4\rfloor$ nodes in each of the residue classes
2 and 3 modulo 4. Expanding one correction at a time gives, at $T=z^2$,

$$
P_n(T)\equiv T^a(T-1)^b
 \left(1-\frac{2c}{T}-\frac{2c}{T-1}\right)\pmod4.
$$

Here $z$ and $z-1$ are units. Also $z^{2a}(z-1)^{2b}\equiv P_n(z)^2=1$
modulo 4. Using $z^2-1=(z-1)^2+2(z-1)$ gives in $k$

$$
\frac{G_n(z^2)}2
 =\frac{b}{\bar z+1}+\frac{c}{\bar z^2}+\frac{c}{(\bar z+1)^2}
 =\frac{b\bar z^2(\bar z+1)+c}{\bar z^2(\bar z+1)^2}.
$$

The numerator has degree at most three in an element of degree $n$.
It vanishes exactly when $b,c$ are both even, equivalently $n\equiv7\bmod8$.

Finally suppose $z=y^2(1+4t)$ in $A$ with $y$ a unit. Taking determinants
of multiplication modulo 8 gives
$N(1+4t)\equiv1+4\operatorname{Tr}(t)\pmod8$.
Since $N(z)=n!+1\equiv1\bmod8$ and $N(y)$ is odd, $\bar t$ has trace
zero over $\mathbb F_2$. The map $s\mapsto s^2+s$ on $k$ has kernel
of size two and image the trace-zero space. Trace is onto since $n$ is
odd. A root of $s^2+s=\bar t$ lifts to $s^2+s=t$ by its unit derivative.
Now $1+4t=(1+2s)^2$. This proves (2).

For $n\ge7$ the irreducibility in (2) requires $n\equiv1\bmod8$.
Indeed a convenient integral lift $H=X^a(X+1)^b+1$ has

$$
\operatorname{disc}H=(-1)^a n^n+a^a b^b.
$$

Multiply $H'=X^{a-1}(X+1)^{b-1}(nX+a)$ over its roots, using
$H(0)=H(-1)=1$ and $H(-a/n)$, and include the sign $(-1)^a$.
The even member of $a,b$ is at least four, so the residue modulo 8
is $(-1)^a n$. By Richard G. Swan (1962), [*Factorization of polynomials
over finite fields*, Pacific Journal of Mathematics 12, Corollary 3,
p. 1102](https://msp.org/pjm/1962/12-3/pjm-v12-n3-p27-p.pdf)
([DOI](https://doi.org/10.2140/pjm.1962.12.1099)), the parity of the number
of factors of a squarefree binary polynomial equals the parity of its degree
exactly when the discriminant of a monic lift is 1 modulo 8. This leaves
$n\equiv1,7\bmod8$, and (2) removes seven.

For $n=5$, $\bar G_5=X^5+X^4+X^3+X^2+1$ has no linear factor and its
remainder modulo $X^2+X+1$ is $X$. It is irreducible, so $F_5$ stays
irreducible over $\mathbb Q_2$. For $n=7$, (2) gives reducibility there.
Both polynomials split over $\mathbb R$ by §1. In particular $F_7$ is
globally irreducible and reducible over every completion. Section 10
handles the even indices.

## 3. The conductor in the multiplier ring

This calculation works in a more general algebra. Let $Q\in\mathbb Z[X]$
be monic of positive degree $r$ with $Q(0)=m^2$, $m>0$. In this section put

$$
R=\mathbb Z[X]/(Q),\quad x=X\bmod Q,\quad I=(m,x),\quad
 Q=m^2+Xg,\quad g=h+Xw,\quad d=\gcd(m,h).
$$

Here $h=Q'(0)$. Work inside $R\otimes\mathbb Q$. The element $x$ is
invertible there since $xg(x)=-m^2$. No field or reducedness hypothesis
is needed. The factorial case uses $Q=(-1)^nG_n(-X)$ and $x=-\alpha$
when $n\ne4$.

Set $b=m/d$, $c=h/d$, $u=g(x)/d$. The multiplier ring consists of the
elements carrying $I$ into itself. Its conductor back into $R$ consists
of the elements of $R$ taking the whole larger ring into $R$. We have

$$
\begin{aligned}
 S=(I:I)&=R+\mathbb Z u,\qquad [S:R]=d,\\
 \mathfrak f=(R:S)&=(d,x) _ R=(d,x) _ S,\\
 I^{-1}\text{ over }S&=\left(\frac{u}{m},\frac{u-c}{x}\right) _ S,\qquad
 I^2=x\mathfrak f.
 \end{aligned}
\tag{3}
$$

In particular $\mathfrak f$ is invertible over $S$. Writing
$\operatorname{Pic}(S)$ for invertible fractional ideals modulo principal
ones generated by invertible elements of the rational algebra, we get
$[I]^2=[\mathfrak f]$. Deciding whether two kills $[I]$ in this ring
therefore amounts to deciding whether the conductor is principal.

**Proof.** The linear case gives $d=1$, $S=R=\mathbb Z$ and $I=m\mathbb Z$,
and (3) follows directly. For $r\ge2$ the power basis gives
$I=m\mathbb Z+\sum_{j=1}^{r-1}\mathbb Z x^j$. The relations

$$
xu=-bm,\qquad d(u-c)=xw(x),\qquad u^2=cu-b^2w(x)
$$

show $uI\subseteq I$. Conversely write $mz=a_0m+\sum_{j=1}^{r-1}a_j x^j$
for $z\in(I:I)$ and integers $a_i$. If $Q=\sum q_iX^i$, reduction of
$xz$ in the power basis gives

$$
m\mid h a_{r-1},\qquad
 a_{k-1}\equiv q_k a_{r-1}\pmod m\quad(2\le k\le r-1).
$$

Thus $a_{r-1}=b t$ with $t\in\mathbb Z$, and $z-tu\in R$. The coset
$u+R$ has exact order $d$ since $g$ is monic of degree $r-1$.
Multiplication by $x$ kills it. Hence a polynomial in $x$ carries $S$
into $R$ just when its constant term is divisible by $d$. This proves
the conductor description, including stability under $S$.

Multiplying $I$ by the proposed inverse gives the ideal generated over
$S$ by $u,-b,bw(x),u-c$. It contains $b,c$ and these are coprime.
Finally the products forming $I^2$ are the same whether formed over $R$
or $S$, because $I$ is already stable under $S$. Thus

$$
I^2=x(g(x),m,x) _ R=x(h,m,x) _ R=x\mathfrak f.
$$

This proves (3). Over $R$, an inverse exists exactly when $d=1$.
Indeed invertibility forces $(I:I)=R$, and the converse follows from (3).

### The finite quotient and a local obstruction

For $r\ge2$ one obtains

$$
S/\mathfrak f\simeq
 (\mathbb Z/d\mathbb Z)[U]/(U^2-cU+b^2w(0)). \tag{4}
$$

The map sends $U$ to $u$. It is onto by (3), and both sides have $d^2$
elements since $[R:\mathfrak f]=d$. For any positive $d$, the following
is a finite test for an **integral** ideal $J$ of $S$ with $J^2=\mathfrak f$.
Such an ideal contains $\mathfrak f$. Enumerate the ideals of (4) whose
square vanishes and take their inverse images $J$. Check whether the image
of $J^2$ in $S/\mathfrak f^2$ equals $\mathfrak f/\mathfrak f^2$.
This suffices since $J^2$ contains $\mathfrak f^2$. If successful,
$J$ is invertible and $(IJ^{-1})^2=xS$.
Here $IJ^{-1}$ is integral since $I\subseteq\mathfrak f\subseteq J$.

For example, if $d=p$ is an odd prime, (4) has no nonzero ideal of square
zero unless the quadratic has a repeated root. The zero ideal would give
$J=\mathfrak f$, impossible since $\mathfrak f$ is invertible and proper.
In the repeated-root case the only candidate is $(p,x,2u-c) _ S$.
For $Q=X^2+9$, $d=3$ and the quadratic is $U^2+1$, irreducible modulo 3.
For $Q=X^3+9$ we have $u=x^2/3$, $u^2=-x$, $u^3=3$ and
$\mathfrak f=(u)^2$.

Another useful test applies for any $p\mid d$ with $X^4\mid Q\bmod p$.
Neither $\mathfrak f$ nor $xS$ can then be an integral ideal square in $S$.
To see this, map

$$
S\longrightarrow\mathbb F_p[\varepsilon]/(\varepsilon^2),\qquad
 x\longmapsto\varepsilon,\quad u\longmapsto0.
$$

The three relations above hold since $w(X)$ is divisible by $X^2$
modulo $p$. They suffice to present $S$ because $d(u-c)=xw(x)$ eliminates
$x^{r-1}$, the other two relations reduce mixed and higher powers of $u$,
and $1,x,\ldots,x^{r-2},u$ are independent over $\mathbb Q$.
The image of either ideal is $(\varepsilon)$, whereas the only squares
of ideals in the target are zero and the whole ring. This argument concerns
the indicated order. Extending an ideal to a larger order can change its
square status.

### Derivative information at an actual Brown index

For $Q=\prod_{j=1}^n(X+j)+1$ write $H_j=\sum_{i=1}^j1/i$ and $H_0=0$.
Then $h=n!H_n$. Every prime factor of $m$ exceeds $n$, so $d$ divides the
numerator of $H_n$ and

$$
d\le n\thinspace\operatorname{lcm}(1,\ldots,n)\le n4^n. \tag{5}
$$

For the last bound put $L_N=\operatorname{lcm}(1,\ldots,N)$.
A prime power $\le N$ exceeding $\lceil N/2\rceil$ contributes at most
one extra power of its prime beyond $L_{\lceil N/2\rceil}$. The central
binomial coefficient supplies that prime by the factorial valuation
formula. Hence $L_N\mid L_{\lceil N/2\rceil}\binom N{\lfloor N/2\rfloor}$.
Bound the binomial by $2^N$ for even $N$ and by $2^{N-1}$ for odd $N$
using the two equal middle coefficients. Induction from $L_1=1$ works.

Suppose $p$ is odd and $p\mid d$. Put $r=p-1-n$, $A=(-1)^r r!$ and
$W_p=((p-1)!+1)/p$. In the localization away from $p$,

$$
H_r\equiv H_n\equiv0\pmod p,\qquad
 (p-1)!\equiv n! A(1-pH_r)\equiv-A\pmod{p^2}.
$$

The first identity uses the vanishing of the full reciprocal sum modulo
$p$ and the reflected final $r$ terms. The last uses $p^2\mid n!+1$.
In particular

$$
A\equiv1\pmod p,\qquad W_p\equiv(1-A)/p\pmod p.
$$

Thus $p$ is a Wilson prime if and only if $A\equiv1\bmod p^2$ under
these hypotheses. This holds, for example, if $r$ is odd and $r!+1$
is itself a square, since $p\mid r!+1$ then. Compare
[U1.4 and U1.13](../../branches/U-external-prime-depth.md) and PRO-09-L16–17.
The diagnostic $\gcd(n!+1,h)$ outside the Brown equation supplies no
automatic second power of $p$.

At $n=p-1$ with $p\ge5$, a Brown root would give $p\mid d$ by Wilson's
theorem and the reciprocal sum. Here $Q\bmod p=X^{p-1}$. The preceding
dual-number test excludes both ideal squares in $S$ at this boundary.
It leaves the Brown equation possible, as the example $p=5$ shows.
Section 10 gives a separate maximal-order argument for $p\ge7$.

## 4. The two odd known solutions in both orders

For $n=5,7$, respectively, the derivative tests are $\gcd(11,274)=1$
and $\gcd(71,13068)=1$. Thus $I=(m,\alpha)$ satisfies $I^2=(\alpha)$
in $R$ and after extension to $\mathcal O$. The elements
$u_j=\alpha-j$ for $1\le j\le n$ are units in both rings because
$\prod_{j=1}^n u_j=(-1)^{n+1}$.

### Five

The [four-factor identity H3.2](../../branches/H-variants.md) gives

$$
G_5(X)=(X-1)(X^2-7X+11)^2-X.
$$

Thus $\alpha=u_1\beta^2$ with $\beta=\alpha^2-7\alpha+11\in I$.
Since $(\beta)^2=I^2$, the integral ideal $(\beta)I^{-1}$ has square
the whole ring and equals it. Hence $I=(\beta)$ in both orders.
The unit $u_1$ is a nonsquare in $K$ by §1. It is totally positive,
meaning positive under every real embedding.

### Seven

Here is a short certificate independent of class field theory.
We claim that the eight elements

$$
-1,\quad u_1,\ldots,u_6,\quad\alpha
$$

are independent in $K^\times/K^{\times2}$. Suppose their product with
exponents in $\lbrace0,1\rbrace$ is a square. Positivity at the roots near $7,5,3,1$
in turn eliminates $-1$ and $u_6$, then forces the exponents on $u_4,u_5$
to agree and those on $u_2,u_3$ to agree. The four remaining columns
are tested in this order.

| $p$ | $a$ | $G' _ 7(a)\bmod p$ | $u_1$ | $u_2u_3$ | $u_4u_5$ | $\alpha$ |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 11 | 4 | 0 | 1 | 0 | 1 |
| 23 | 9 | 11 | 0 | 1 | 1 | 0 |
| 23 | 12 | 8 | 1 | 1 | 1 | 0 |
| 29 | 23 | 1 | 0 | 1 | 0 | 0 |

In each row $G_7(a)=0\bmod p$. To check, one can use
$G_7(Z+4)=Z^7-14Z^5+49Z^3-36Z-1$. The last four entries are 0 for a
nonzero square and 1 for a nonsquare after substituting $\alpha=a$
modulo $p$. Raising to $(p-1)/2$ checks them. The derivative makes the
root simple, so it lifts to $\mathbb Z_p$ and gives an embedding of $K$
in $\mathbb Q_p$. A square in the field that maps to a unit must reduce
to a square. This avoids any assumption about denominators in $R$.
The last row fixes the second exponent, the first then fixes the fourth,
the second fixes the third, and the third fixes the first.

In a totally real field of degree $n$ the units of any order have at most
$n$ independent classes modulo their own squares. For completeness, their
logarithms of absolute values lie in the sum-zero hyperplane. A bounded
set of logs comes from finitely many units, since bounded conjugates bound
all coefficients of the monic integral characteristic polynomial. Thus
the image $L$ is discrete. A maximal real independent set of $r\le n-1$
members generates a lattice $\Lambda$ of finite index in $L$, by reducing
into its bounded fundamental parallelepiped. Then
$[L:2L]=[\Lambda:2\Lambda]=2^r$ by scaling indices. The kernel consists
of $\pm1$, proving the bound.

The seven displayed units therefore exhaust the image of
$\mathcal O^\times$ in the field squareclasses. The eighth column shows
that $\alpha$ cannot be a unit times a square. If $I\mathcal O$ were
principal its generator would give precisely such an expression.
Consequently $I$ has **exact order two** in both $\operatorname{Pic}(R)$
and the ordinary class group $\operatorname{Cl}(K)$ after extension.

## 5. Detecting the ideal class by rational Jacobi symbols

We can say more at seven and extend this part of the argument to large
indices. The only class field theory input is stated below. The factorial
estimate in the proof is elementary.

**Ideal class criterion.** Let $n=7$ or $n\ge10\thinspace000$. If
$\alpha\mathcal O=J^2$ for an ideal $J$ of $\mathcal O$, then

* $n$ is Brown and $N J=m$,
* $[J]$ generates a direct factor of order two in $\operatorname{Cl}(K)$,
* $\dim_{\mathbb F_2}\operatorname{Cl}(K)[2]\ge2$.

Consequently $\alpha$ cannot be a unit times a square in $K$, with
“unit” meaning a unit of $\mathcal O$. Indeed such a square would give
a principal $J$. At a Brown index in the stated range with $d=1$ the
criterion applies to $J=I\mathcal O$. The class $[I]$ already splits off
a factor of order two in $\operatorname{Pic}(R)$, by (3) and pullback of
the detecting character.
The [existing P4 classification](../../branches/P-problem.md) leaves no
Brown indices between 7 and $10\thinspace000$. Together with norms, it extends
this criterion to every $n\ge7$.

### The unit characters

We use the following standard form of class field theory for a number
field. A totally positive element generating a square ideal and congruent
to a unit square modulo 4 at the primes above 2 defines an everywhere
unramified quadratic extension by adjoining its square root, possibly
the trivial extension. The dimension of this space of field squareclasses
equals the ordinary class group's 2-rank. See David S. Dummit and John
Voight (2018), [*The 2-Selmer group of a number field and heuristics for
narrow class groups and signature ranks of units*, Proceedings of the
London Mathematical Society, Propositions 4.8 and 4.13(d), equation
(4.14)](https://arxiv.org/pdf/1702.00092)
([DOI](https://doi.org/10.1112/plms.12143)). The ordinary class group
acts on each such extension by the Artin map, sending a prime to its
Frobenius. See Andrew V. Sutherland, MIT 18.785 *Number Theory I*
(2019), [Lecture 21, §§21.1 and 21.3](https://math.mit.edu/classes/18.785/2019fa/LectureNotes21.pdf)
and [Lecture 22, §§22.5–6](https://math.mit.edu/classes/18.785/2019fa/LectureNotes22.pdf).
The modulus is trivial because the extension is unramified also at real
places.

Write $u_0=\alpha$, $\ell=\lfloor(n-1)/2\rfloor$ and

$$
v_i=u_{2i}u_{2i+1},\qquad A_i=2i(2i+1)\qquad(0\le i\le\ell).
$$

All $v_i$ are totally positive. By §1 no conjugate lies between $2i$ and
$2i+1$. For $1\le i,j\le\ell$ of the same parity,
$\eta_{ij}=v_i v_j$ is a unit congruent to $v_i^2$ modulo 4.
Let $\theta_{ij}$ be the sign by which the Artin map acts on
$\sqrt{\eta_{ij}}$.

Suppose $\alpha\mathcal O=J^2$. Unique factorization of ideals makes $J$
unique and integral, and norms give $(N J)^2=n!+1$. Put $m=N J$.
We claim

$$
\theta_{ij}([J])=\left(\frac{A_i A_j}{m}\right). \tag{6}
$$

The symbol on the right is the ordinary Jacobi symbol. At a prime
$\mathfrak p\mid J$ of norm $p^f$, the residue of $\alpha$ is zero and
$p>n$. Frobenius raises the square root to $p^f$, so its sign is the
quadratic character of $A_i A_j$ in $\mathbb F_{p^f}$.
For an element of $\mathbb F_p^\times$ this is its Legendre symbol to
the $f$-th power. Multiplying with the ideal multiplicities proves (6).
It requires no assumption that the residual degrees equal one.

At seven take $i=1,j=3$. The symbol is $(252/71)=(7/71)=-1$.
For larger indices we will show that some sign in (6) must also be
negative. This makes $[J]$ a nonsquare in the class group. Since $[J]^2=1$,
the character splits the class group as its kernel times $\langle[J]\rangle$.

For the 2-rank assertion take this nonsquare unit $\eta_{ij}$ and also

$$
\eta_{02}=\alpha u_1u_4u_5.
$$

The latter is totally positive, congruent to $v_0^2$ modulo 4 and generates
$J^2$. It cannot belong to any unit squareclass, since that would make $J$
principal. These two independent classes give the asserted lower bound.
At five a direct check shows why this argument cannot work. In the
coordinate $Z=X-3$,

$$
(Z^3-Z^2-3Z+2)^2-(Z-1)(Z-2)=(Z-2)G_5(Z+3).
$$

Thus $u_4u_5$ is a square there, and so is $\alpha u_1$ by §4.

### Recovering small prime signs

Here is a useful version of the argument that also handles the conductor.
Let $M$ be odd, positive and coprime to $n!$, $n\ge21$, and put
$\chi(k)=(k/M)$. If $\chi(A_i A_j)=1$ for every same-parity pair of
positive indices above, then

$$
\chi(k)=1\qquad(1\le k\le n). \tag{7}
$$

Indeed, $\chi(A_i)$ depends only on the parity of $i$. Write
$A=\chi(2)$, $B=\chi(3)$ and $C=\chi(5)$. The values at $i=1,2$ give
the two constants $AB,C$. Multiplicativity then gives

$$
\chi(4r+1)=C\chi(r),\qquad \chi(4r+3)=B\chi(2r+1)
$$

whenever the corresponding index is positive and the arguments are at
most $n$. At 9 we get $1=CA$. At 7 we get $\chi(7)=1$ and at 15 we
get $BC=B$, so $A=C=1$. At 21 we get $B=1$. The two recurrences and
multiplicativity at 2 finish the induction.

Apply (7) with $M=m$. Since $n!$ is divisible by 8, write
$\epsilon=\pm1$ for the sign of $m$ modulo 4. For every odd prime
$p\le n$, $m\equiv\pm1\bmod p$. For $p\equiv3\bmod4$, quadratic
reciprocity gives

$$
\left(\frac{p}{m}\right)=\epsilon\left(\frac{m}{p}\right).
$$

Here we use the rational law and its supplementary laws, for instance
[Swan, §3](https://msp.org/pjm/1962/12-3/pjm-v12-n3-p27-p.pdf), extended
multiplicatively in the odd denominator. Thus (7) forces
$m\equiv\epsilon\bmod p$ for every such $p$. As $\gcd(m-1,m+1)=2$,
these signs lift to the full odd prime powers in $n!$. At two the chosen
side receives the full power except for one factor of 2. Hence

$$
D_n=2^{v_2(n!)-1}\prod_{\substack{p\le n\cr p\equiv3\ (4)}}p^{v_p(n!)}
 \quad\text{divides }m-\epsilon. \tag{8}
$$

We now show $D_n>m+1$ for $n\ge10\thinspace000$. This proves that a negative
sign in (6) always exists in this range.

### An explicit factorial bias

For every integer $n\ge10\thinspace000$,

$$
\log(D_n^2/n!)>n/20. \tag{9}
$$

Here all logarithms are natural. We give details of the constants to
avoid relying on an asymptotic with an unknown starting point.

Let $\xi$ be the character modulo four, zero on even integers and
$1,-1$ at the odd residues $1,3$. Set

$$
T=\sum_{p\le n}\xi(p)v_p(n!)\log p,\qquad
 S_0=\sum_{d\le n}\xi(d)\Lambda(d)\lfloor n/d\rfloor,
$$

where $\Lambda(p^j)=\log p$ for prime powers $j\ge1$ and $\Lambda$ is
zero otherwise. The difference $S_0-T$ counts the even powers of primes
$3\bmod4$ twice. Keeping just $3^2,3^4,7^2,11^2,19^2,23^2$ gives

$$
S_0-T>0.418n-26>0.415n. \tag{10}
$$

Indeed twice the sum of $\log p/p^j$ for these six powers exceeds
$0.418$ and twice the sum of the six $\log p$ is below 26.

The convolution $\log j=\sum_{d\mid j}\Lambda(d)$ gives

$$
W=\sum_{j\le n}\xi(j)\log j\lfloor n/j\rfloor
 =\sum_{d\le n}\xi(d)\Lambda(d)K(\lfloor n/d\rfloor),\qquad
 K(k)=\sum_{a\le k}\xi(a)\lfloor k/a\rfloor .
$$

Pair each negative term at $a=3\bmod4$ with the positive term at $a+2$,
taking a zero floor past $n$. For $a=3,7,11,15,19$, the sum of
$\log(a+2)/(a+2)-\log(a)/a$ is below $-0.122$, and the total lost by
rounding the negative terms is below 12. Each subsequent pair contributes
at most

$$
\frac{2n}{a(a+2)}
 \le\frac n2\left(\frac1{a-2}-\frac1{a+2}\right)
$$

by monotonicity of the floors and $\log(1+2/a)\le2/a$.
Telescoping from $a=23$ gives

$$
W<-0.122n+12+n/42<-0.096n. \tag{11}
$$

The logarithm bounds here and in (10) can be checked with rational arithmetic.
Extract powers of 2 to leave $1\le y\le2$. For both $\log y$ and $\log2$
use $t=(y-1)/(y+1)$ and sum $2\sum_{j=0}^5 t^{2j+1}/(2j+1)$, with error
between zero and $2t^{13}/(13(1-t^2))$.

We bound the error when replacing $K(k)$ by $\beta k$, where
$\beta=\sum_{a\ge1}\xi(a)/a=\pi/4$. Use $1.273<1/\beta<1.274$,
obtainable from the first eight alternating terms and next-term bounds
for $\arctan(1/2)+\arctan(1/3)$. For $k\ge2$ take $T_0$ a positive
multiple of four nearest $\sqrt{2k}$. Up to $T_0$ the difference between
the two sums is bounded by $T_0/4$ in absolute value, since the nonzero
signs have equal counts and each rounding error costs less than one.
The integer tail is between zero and $k/(T_0+1)$ by alternation.
The reciprocal tail before multiplying by $k$ equals

$$
\int_0^1\frac{x^{T_0}}{1+x^2}\thinspace dx
 \ \in\left[\frac1{2(T_0+1)},\frac1{2T_0}\right]
$$

by $2x\le1+x^2\le2$. Consequently

$$
|K(k)-\beta k|\le T_0/4+k/(2T_0)
 =\sqrt{k/2}+(T_0-\sqrt{2k})^2/(4T_0)
 \le\sqrt{k/2}+1/4 .
$$

This bounds $E(k)=|k-K(k)/\beta|$ by $0.91\sqrt k+1/3$.

The following small values improve the bound where the weight is largest.
They can be checked by adding $\sum_{a\mid k}\xi(a)$ to the previous
value, starting at zero.

| $k$ | Consecutive values of $K(k)$ |
|---|---|
| 1–13 | 1, 2, 2, 3, 5, 5, 5, 6, 7, 9, 9, 9, 11 |
| 14–26 | 11, 11, 12, 14, 15, 15, 17, 17, 17, 17, 17, 20, 22 |
| 27–39 | 22, 22, 24, 24, 24, 25, 25, 27, 27, 28, 30, 30, 30 |
| 40–52 | 32, 34, 34, 34, 34, 36, 36, 36, 36, 37, 40, 40, 42 |

For $1\le k\le52$, a step function bounding $E(k)$ starts at 0.28
and rises to $0.55,1.37,1.47,1.66,2.38$ at $k=2,5,10,20,24$.
Keep its last value thereafter and add $0.91\sqrt k-2$ at $k\ge53$.
This covers the preceding tail bound.

We have $\sum_{d\le y}\Lambda(d)=\log L_{\lfloor y\rfloor}\le1.4y$
by (5), with the sum zero for $y<1$. Thus each nonnegative decreasing
weight in $d$ can be summed against $\Lambda(d)$ at cost at most 1.4
times its integral from zero, by partial summation. The steps at
$k=\lfloor n/d\rfloor\ge j$ have length $n/j$. For the extra tail
integrate $0.91\sqrt{n/d}-2$ up to $n/53$. This gives

$$
\begin{aligned}
 |S_0-W/\beta|
 &\le\sum_{d\le n}\Lambda(d)E(\lfloor n/d\rfloor)\\
 &\le1.4n\left(
 0.28+\frac{0.27}2+\frac{0.82}5+\frac{0.10}{10}
 +\frac{0.19}{20}+\frac{0.72}{24}
 +\frac{1.82}{\sqrt{53}}-\frac2{53}\right)<1.17707n .
 \end{aligned}
$$

The last step uses $\sqrt{53}>7.28$. Combining with (10) and (11) gives
$T<(1.17707-0.096\cdot1.273-0.415)n<0.640n$.
The factorial valuation at two is $n$ minus the number of ones in its
binary expansion, by summing $\lfloor n/2^j\rfloor$. Thus
$v_2(n!)-2\ge n-\log_2 n-3>0.998n$ throughout the stated range.
Now

$$
\log(D_n^2/n!)=(v_2(n!)-2)\log2-T
 \gt(0.998\cdot0.693-0.640)n>n/20,
$$

as required. Since $m+1<2\sqrt{n!}$, (8) is impossible. This completes
the ideal class criterion.

### What survives when the derivative gcd is large

Even without a square ideal in $\mathcal O$, (9) has a consequence for
every Brown root with $n\ge10\thinspace000$. Let $B$ be the product of those full
odd powers in (8) for which $m\equiv-\epsilon\bmod p$. Then $D_n/B$
divides $m-\epsilon$, so

$$
\log B>n/40-\log 2>n/41. \tag{12}
$$

The same unit test detects some conductor cases as well. Suppose $n$ is
Brown with $n\ge21$. If the class of $I$ in $\operatorname{Pic}(S)$ is a
square, its extension $I\mathcal O$
has square class in the sense of belonging to $\operatorname{Cl}(K)^2$.
The norm of $I\mathcal O$ is $[S:I]=dm$. Indeed, an invertible ideal is
locally free of rank one. After localization at each rational prime it
has a single generator over the resulting semilocal ring. To see this,
choose generators at the finitely many maximal ideals and combine their
nonzero classes modulo these ideals by the Chinese remainder theorem.
The resulting element generates at each maximal ideal and hence globally
over that localization. Its multiplication determinant gives the same
local index in both orders. This proves norm preservation.

Every prime of $I\mathcal O$ contains $\alpha$. Applying the calculation
of (6) with denominator $dm$, followed by (7), shows that a square class
in this sense requires

$$
\left(\frac{k}{d}\right)=\left(\frac{k}{m}\right)
 \qquad(1\le k\le n). \tag{13}
$$

The range in (13) matters. At five, $I$ is principal and $d=1$ but
$(2/11)=-1$. For $n\ge10\thinspace000$ the left character must be negative on
all primes contributing to (12). This excludes a square $d$ if $[I]$
is a square. We have no general contradiction for a nonsquare $d$.
Section 10 explains why the lower bound in (12) alone leaves the signs
at the primes dividing $n$ open.

## 6. An elementary bound on denominators

The class field argument over $\mathcal O$ has an elementary counterpart
for orders. It also reveals a difficulty with trying to bound class groups
in this family. The shifted units themselves can force many unramified
quadratic extensions.

For $n\ge8$ set $r_0=\lceil n/2\rceil$ and

$$
B_n^\ast=\frac{r_0!}{(8/3)^{r_0}(n+1)^{(\lfloor n/2\rfloor+1)/2}} .
$$

Let $T$ be an order between $R$ and $\mathcal O$ with
$[T:R]<B_n^\ast$. Then $-1,u_1,\ldots,u_{n-1}$ form a basis of
$T^\times/T^{\times2}$, and there is no expression
$\alpha=\epsilon\gamma^2$ with $\epsilon\in T^\times$, $\gamma\in T$.
For $n\ge400$ this applies at least to $T=R$. For $n\ge90\thinspace000$ at a
Brown index it also applies to the multiplier ring $S$ of §3.

**Proof.** The roots in §1 are within $1/8$ of their nodes for $n\ge8$.
At $j\pm1/8$ the absolute product is at least

$$
\frac18\prod_{k=1}^{j-1}(k-1/8)\prod_{k=1}^{n-j}(k-1/8)>1 .
$$

The minimum occurs when the two lengths are as equal as possible, and
the lengths 3 and 4 already work. Thus
$|\alpha_i-\alpha_j|\ge(3/4)|i-j|$.

Suppose that an element $\beta\in K$ satisfies

$$
\beta^2=f(\alpha),\qquad f(X)=\pm X^e\prod_{j\in A}(X-j),\quad
 e\in\lbrace0,1\rbrace,\quad A\subseteq\lbrace1,\ldots,n\rbrace,\quad
 |A|\le\lfloor n/2\rfloor,\quad \deg f>0.
$$

For any positive integer $D$ with $D\beta\in R$, write
$D\beta=P(\alpha)$, $P\in\mathbb Z[X]$ of degree $r<n$.
Then $2r\ge n$, since otherwise $P^2=D^2 f$ would hold as polynomials
and $f$ has a simple root. Interpolating $P$ at the first $r+1$ conjugates
bounds its nonzero integral leading coefficient by

$$
1\le D(n+1)^{(\lfloor n/2\rfloor+1)/2}
 \left(\frac43\right)^r
 \sum_{j=1}^{r+1}\frac1{(j-1)!(r+1-j)!}
 =D(n+1)^{(\lfloor n/2\rfloor+1)/2}\frac{(8/3)^r}{r!}.
$$

The bound uses $|P(\alpha_j)|=D\sqrt{|f(\alpha_j)|}$ and the spacing.
Since $r!/(8/3)^r$ increases for $r\ge r_0$, necessarily $D\ge B_n^\ast$.

For an alleged relation among the displayed units, or among them and
$\alpha$, we may replace more than half of the unit factors $u_j$ by
the complementary set among $1,\ldots,n$. Indeed the product of all is
$(-1)^{n+1}$, and the change after absorbing a sign is a unit square.
The only remaining nontrivial constant to test is $-1$, excluded by
reality. A square root in $T$ would allow $D=[T:R]$, contradicting the
bound. The unit rank argument of §4 proves that the independent unit
classes exhaust the quotient. This gives both conclusions.

For the thresholds, $r!>(r/3)^r$ follows by integrating $\log x$ and
using $\exp(1)<3$. Thus

$$
B_n^\ast>\frac1{\sqrt{n+1}}
       \left(\frac{n}{16\sqrt{n+1}}\right)^{r_0}.
$$

At $n\ge400$ the base exceeds $6/5$ and
$(6/5)^{r_0}\ge1+n/10>\sqrt{n+1}$. At $n\ge90\thinspace000$ the base exceeds
18. Then $(9/8)^{r_0}>\binom{r_0}{3}/8^3>n\sqrt{n+1}$, giving
$B_n^\ast>n4^n\ge d$ by (5).

### How much 2-rank might already be present?

Let $\rho=\dim_{\mathbb F_2}\operatorname{Cl}(K)[2]$ and let $\delta$
be the dimension of the kernel of
$R^\times/R^{\times2}\to\mathcal O^\times/\mathcal O^{\times2}$.
For $n\ge400$,

$$
\rho+\delta\ge\ell-2,\qquad \ell=\lfloor(n-1)/2\rfloor. \tag{14}
$$

Take products of $v_1,\ldots,v_\ell$ involving an even number of indices
of each parity. These products are totally positive and square modulo 4.
They form a space of dimension $\ell-2$ in $R^\times/R^{\times2}$.
Indeed their supports are disjoint pairs, and even when $u_n$ occurs
the only potential relation among all $u_j$ uses every index, whereas
$u_1$ is absent. At most $\delta$ dimensions disappear in $\mathcal O$.
A unit of $\mathcal O$ square in $K$ has a unit square root in $\mathcal O$
by integrality of the root and its inverse. The class field criterion
in §5 now gives (14), **without** assuming $n$ Brown.

If $[\mathcal O:R]<B_n^\ast$ then $\delta=0$. At an index in §5 where
$(\alpha)$ is a square ideal, $\eta_{02}$ supplies an additional independent
class, giving $\rho+\delta\ge\ell-1$ for $n\ge10\thinspace000$ in that case.
No uniform bound on the index or on $\delta$ is implicit here. In
particular, mere evenness of a class number may already be common to
indices with no connection to a Brown root.

## 7. A single sign, abelian groups and the integral Gram matrix

This section and the next concern two **different group orders**.
Let $n\ge2$ and $t\ge0$ be integers. Write $\mathbf1$ for a column of
ones, $J_n=\mathbf1\mathbf1^T$ and $I_n$ for the identity matrix.
For a finite group $H$, its Burnside ring is the ring of formal differences
of finite $H$-sets, using disjoint union and Cartesian product.
Its complex representation ring uses direct sum and tensor product,
and can be read as the ring of virtual characters. Write $r_H$ for
the regular set or its character in the respective rings. Sending a set
to the character of its permutation representation preserves sums and
products. The constant 1 is the one-point set or trivial character.

The following conditions are equivalent.

1. $1+nt=m^2$ for a positive integer $m\equiv\pm1\bmod n$.
2. $I_n+tJ_n=XX^T$ for some integral $n$ by $n$ matrix $X$.
3. $1+t r_H$ is a square in the Burnside ring for every group $H$ of
   order $n$.
4. $1+t r_H$ is a square in the complex representation ring for some
   abelian group $H$ of order $n$.

One may therefore use a single cyclic group in either ring. Even the
weaker condition $\chi\bar\chi=1+t r_H$ in condition 4 suffices. Here is a
common proof that also classifies the possible matrix rows.

For a list of $n$ integers with sum $m=qn+r$, $0\le r<n$,

$$
n\sum_i a_i^2-m^2\ \ge\ r(n-r), \tag{15}
$$

by summing $(a_i-q)(a_i-q-1)\ge0$. Equality requires each entry to be
$q$ or $q+1$. If $m^2=1+nt$ and the left side is $n-1$, the remainder
is nonzero, and $r(n-r)\ge n-1$ forces $r=1$ or $r=n-1$ with equality.
Compare [V5.8](../../branches/V-alternating-characters.md).

The squared character norm is the mean of the squared absolute values.
For genuine characters the corresponding inner product is the dimension
of the space of equivariant maps, by averaging the action on the space
of linear maps. Schur's lemma and additivity thus make the squared norm
of a virtual character the sum of its squared irreducible multiplicities.

In condition 4, change the sign of a root to give positive degree $m$. Away from
the identity it has absolute value one. An abelian group has $n$ linear
irreducible characters. Their integer multiplicities sum to $m$, and
orthogonality gives $n\sum a_i^2=m^2+n-1$. Thus (15) proves condition 1.
Conversely write $m=\epsilon+nc$, $\epsilon=\pm1$.
Since $r_H^2=n r_H$, the virtual set $\epsilon+c r_H$ squares to
$1+t r_H$ for every $H$ of order $n$. This gives condition 3 and hence 4.

For condition 2, determinants give $1+nt=(\det X)^2=m^2$, $m>0$.
Put $s=X^T\mathbf1$. Then

$$
Xs=m^2\mathbf1,\qquad s^Ts=nm^2,\qquad
 X^TX=I_n+\frac{t}{m^2}ss^T.
$$

The last equality follows by conjugating $XX^T$ by $X$.
Since $\gcd(t,m)=1$, the diagonal entries imply $m\mid s_j$ for each
$j$. If $s_j=0$, column $j$ has squared length one and sum zero, which
is impossible over the integers. Thus all $s_j=\pm m$. Change column
signs so that $s=m\mathbf1$. Now $Xs=m^2\mathbf1$ gives every row sum
$m$. Each row has squared length $1+t$, so (15) applies again.
The rows are permutations of $c\mathbf1^T+\epsilon e_i^T$ with one
exceptional entry in a different position in each row, by invertibility.
Conversely $X=\epsilon I_n+cJ_n$ works directly. This proves the equivalence
without the support classification in PRO-09-L10.

### What the Chinese remainder theorem supplies

For PRO-09-N1 take $t=(n-1)!$. The question is whether every Brown root
at $n\ge8$ has the single sign in condition 1 of §7. For $n\ge4$ let $s$ count the odd
prime divisors of $n$, plus one if $4\mid n$. Among all integers $m$ with
$n!\mid m^2-1$, the possible residues modulo $n$ number exactly $2^s$.
In fact all of them occur with arbitrarily large positive $m$ satisfying

$$
m^2-1=U n!,\qquad U\equiv1\pmod{(n!)^k} \tag{16}
$$

for **each prescribed** $k\ge1$.

The necessity follows as in (8) from the coprimality of the two neighboring
factors away from 2. At 2, $v_2(n!)-1\ge v_2(n)$ when $n$ is even and
$n\ge4$. Hence at each odd prime power in $n$ and at its 2-part when
$4\mid n$, there are just the two signs. Modulo 2 alone they coincide.
To realize any choices, solve $m^2\equiv1+n!\bmod (n!)^{k+1}$.
At odd primes the chosen signs lift by the unit derivative. At 2 start
with the sign modulo $2^a$, $a=v_2(n!)\ge3$. When correct modulo $2^h$,
$h\ge a$, adding $2^{h-1}$ toggles the next bit of the square and
preserves the sign modulo $2^{a-1}$. The Chinese remainder theorem now
gives (16) and an unbounded progression of representatives.

Thus the single sign is automatic when $s=1$. When $s\ge2$, even an
arbitrary prescribed finite precision on the multiplier at all primes
through $n$ permits mixed signs, with the exact factorial valuations.
The multiplier $U$ varies. This leaves $U=1$ open. The distinction at
$n=12$ is related to the loss of mixed traces in
[V5.23](../../branches/V-positive.md). The full factorial moment matrix
is a separate object, treated by PRO-09-L11.

## 8. The symmetric group with any number of regular copies

Now the group is $S_n$ of order $N=n!$. For $n\ge7$ put

$$
\mathcal P=\lbrace p\text{ prime}: n-3<p\le n\rbrace,\qquad
 P=\prod_{p\in\mathcal P}p,\qquad D=N/P.
$$

For each integer $t\ge0$, the following are equivalent.

* $1+t r_{S_n}$ is a square in the Burnside ring.
* $1+t r_{S_n}$ is a square in the complex representation ring.
* $1+tN=m^2$ for some positive integer $m\equiv\pm1\bmod D$.

This gives a proof of the exclusion in PRO-09-L1 that uses no tables of
irreducible degrees. The modulus here retains the full power of two in
$n!$. Compare the alternating-group modulus and sign interpolation in
[V5.4](../../branches/V-alternating-characters.md) and
[V5.18](../../branches/V-permutation-marks.md).

### Necessity

A virtual character root $\chi$ can be chosen to have degree $m>0$.
Its other values are $\pm1$. The numerical equation gives one sign on
each odd prime power in $N$, and one modulo $2^{e-1}$, $e=v_2(N)$.
Restriction to any abelian subgroup of order $d$ gives
$m\equiv\pm1\bmod d$ by (15). Use a three-cycle with a disjoint group
of order four consisting of the identity and the three double
transpositions on four letters. This gives order 12. A three-cycle with
a disjoint $p$-cycle gives order $3p$ for every prime $5\le p\le n-3$.
The common residue at 3 therefore fixes a sign $\epsilon$ with

$$
m\equiv\epsilon\pmod{D/2}. \tag{17}
$$

To recover the last factor of two, observe that on any subgroup $H$ with
$|H|\mid m-\epsilon$, subtracting $(m-\epsilon)/|H|$ regular copies from
the restriction gives degree $\epsilon$ and absolute value one everywhere.
By character orthogonality the result is $\epsilon$ times a linear
character. In particular this applies to $S_{n-3}$, since $(n-3)!\mid D/2$.
All transpositions are conjugate and generate that group. After multiplying
$\chi$ by the sign character of $S_n$ if necessary, we have
$\chi(g)=\epsilon$ for every nonidentity $g$ moving at most $n-3$ letters.

Consider a permutation of prime power order. Its nontrivial cycles generate
a direct product $H$ of cyclic groups. If the cycle lengths are all at most
$n-3$, then $|H|\mid D/2$. For odd order this follows from Lagrange's
theorem and the primes retained in $D$. For order a power of two, a cycle
of length $2^j$ costs $2^j\ge2j$ letters. Hence $v_2(|H|)\le\lfloor n/2\rfloor \le e-1$. The restriction observation and the known values on the individual
cycles give $\chi(g)=\epsilon$ for every such nonidentity product.

For an element of odd prime power order outside the exceptional primes,
the same conclusion holds even on more than $n-3$ letters. Its cyclic
group has order dividing $D/2$, and a real linear character of odd
order is trivial.

Now let $g\ne1$ have no prime divisor of its order in $\mathcal P$
and no cycle of length greater than $n-3$ that is a power of two.
Its component of 2-power order has only cycles of lengths at most
$n-3$. Indeed a larger power of two cannot divide any cycle length
other than itself. Every nontrivial prime power component therefore
has value $\epsilon$. The order of $g$ divides $D/2$ by the same
2-power bound. Its cyclic group is generated by those components,
so the restriction observation gives $\chi(g)=\epsilon$.

It remains to consider a cycle of length in $\mathcal P$ or of length
$L=2^j>n-3$. Each leaves at most two letters. The latter length is unique
if present and $L\ge8$.
For $p\in\mathcal P$ write $\epsilon_p$ for the sign of $m$ modulo $p$.
On a $p$-cycle the value is $\epsilon_p$, by the same restriction argument
with sign $\epsilon_p$ and odd cyclic order. If a disjoint transposition
$\tau$ is present, $2p\mid m-\epsilon_p$ since $m$ is odd. The linear
character is trivial on the $p$-cycle, so the value on the product equals
$\chi(\tau)=\epsilon$. For an $L$-cycle the common value is some
$c=\pm1$, unchanged by adding a disjoint transposition. Indeed the product
of the two cyclic groups has order dividing $2^{e-1}$ by the letter count,
and the linear character with sign $\epsilon$ is trivial on $\tau$.

The average of $\chi$ is an integer. Counting these cycles it equals

$$
\epsilon+\frac{m-\epsilon}{N}
 +\sum_{p\in\mathcal P}\frac{\epsilon_p-\epsilon}{p(n-p)!}
 +\frac{c-\epsilon}{L}, \tag{18}
$$

where the last term is absent if there is no such $L$. The fraction of
pure $p$-cycles is $1/(p(n-p)!)$. For the $L$-cycle one counts all
permutations on the remaining letters, so the fraction is $1/L$.
Each summand in the prime sum has odd reduced denominator since
$(n-p)!\le2$. By (17) the second term has denominator dividing $2P$.
If $c\ne\epsilon$ the last denominator is divisible by four, impossible.
With that term gone, the second denominator must also be odd. This proves
$m\equiv\epsilon\bmod D$.

### A virtual set with the required square

For each $p\in\mathcal P$ identify $p$ letters with $\mathbb F_p$ and
let $N_p$ be the affine group $z\mapsto az+b$ with $a\ne0$, fixing the
remaining $r=n-p$ letters individually. Define the virtual set

$$
T_p=\operatorname{Ind} _ {N_p}^{S_n}([\mathbb F_p]-1).
$$

Induction here places a copy of the $N_p$-set over every coset $gN_p$,
using $S_n\times_{N_p}Y$ for a set $Y$, and extends by subtraction.
Its dimension in this case is $[S_n:N_p]\cdot(p-1)=N/p$.

For a subgroup $H$, its **mark** is its fixed-point count, extended by
subtraction. All marks together determine a virtual set. In fact the
orbit classes $[G/H]$ give a basis indexed by subgroup conjugacy classes.
A subgroup fixing a coset lies in the corresponding conjugate stabilizer.
Ordering by subgroup size gives a triangular mark matrix with positive
diagonal $|N_G(H)/H|$. See also Dylan Johnston, Diego Martín Duro and
Dmitriy Rumynin (2025), [*Global representation ring and Knutson Index*,
Communications in Algebra 53, §3, Lemma 3.1](https://arxiv.org/pdf/2403.18498)
([DOI](https://doi.org/10.1080/00927872.2025.2498055)).

We need the marks of $T_p$ at **all** nontrivial subgroups. Only cosets
$gN_p$ fixed by $H$ can contribute. On such a fiber the action comes from
$g^{-1}Hg\le N_p$.

* If $p\nmid |H|$, the average of an orbit counted over all group elements
  gives a fixed point in the affine line. A nonidentity affine map has
  at most one fixed point, so the virtual contribution is zero.
* If $p\mid |H|$, the conjugate subgroup contains the translations, the
  unique subgroup of order $p$ in $N_p$. Hence the contribution is $-1$.
  If one such coset exists, $H$ has a unique subgroup of order $p$.
  Its support and its normalizer on that support determine the conjugate
  of $N_p$. Indeed any permutation normalizing translations satisfies
  $g(z+1)=g(z)+a$ for a fixed $a\ne0$, hence is affine.
  The normalizer of $N_p$ in $S_n$ therefore consists of $N_p$ and
  arbitrary permutations of the remaining $r$ letters. Exactly $r!$
  cosets give this conjugate.

Thus the only possible nonzero mark away from the trivial subgroup is
$-r!$. A subgroup contributing to one $T_p$ cannot contribute to another
$T_q$, since no distinct primes in $\mathcal P$ divide one another's
predecessors and $|N_p|=p(p-1)$.

Now suppose the numerical condition holds. The integers

$$
b_p=\frac{\epsilon-\epsilon_p}{(n-p)!}
$$

exist because $n-p\le2$. Start with $\epsilon+\sum b_p T_p$.
Its dimension equals $m$ modulo $D$, since $D\mid N/p$. Modulo each
$p\in\mathcal P$ only the corresponding correction can matter.
Wilson's theorem gives $N/p\equiv-(n-p)!\bmod p$, so this dimension
is $\epsilon_p\equiv m\bmod p$. As $D$ and the exceptional primes
are pairwise coprime, add an integer number of regular copies to reach
$m$ exactly. All nontrivial subgroup marks are $\epsilon$ or some
$\epsilon_p$. Their squares are 1, and the trivial mark squares to
$1+tN$. Injectivity of marks proves the desired Burnside square.
Linearization gives the character square. This completes the proof.

For example, at $n=7$ take $m=1009=1+7!/5$. Its sign is negative at 5
and positive modulo $7!/5$. Here $1+T_5$ squares to $1+202r_{S_7}$.

### The original single regular copy

For $n\ge7$ we have $P\le n^2$ because the last three integers contain at
most two odd primes. Also $n!>n^4+2n^2$ from seven onward, by induction
since $(1+1/n)^4<2$. Thus a Brown root would satisfy $m-1>n^2$,
so $D=n!/P>m+1$. The necessary single sign is impossible. At seven
the exact modulus is 144 and $71\not\equiv\pm1\bmod144$.

At four and five take $z$ to be the natural permutation set.
The identity

$$
(z^2-3z+1)^2=1+z(z-1)(z-2)(z-3)
$$

works in the Burnside ring. The product counts ordered injective
four-tuples by successively excluding the already chosen entries.
Their stabilizer is $S_{n-4}$, trivial in exactly these two cases
among $n\ge4$. For $n=1,2,3,6$ the dimensions are already nonsquares.
This recovers PRO-09-L1 in both rings. For a second short check at seven,
restrict a hypothetical root of degree 71 to $S_4\times\langle(56)\rangle$.
One eigenspace of the last transposition has virtual degree 36.
Its trace at $h\ne1$ in $S_4$ is
$(\chi(h)\pm\chi(h(56)))/2\in\lbrace0,\pm1\rbrace$. Its squared norm is $(36^2+k)/24$
for $0\le k\le23$, hence $k=0$. Its trivial multiplicity would then be
$36/24$, impossible.

## 9. Remaining tests

The strongest field implication above starts when the distinguished
principal ideal in the maximal order is a square. At a Brown index $n\ne4$ this
is equivalent by (3) and unique ideal factorization to
$\mathfrak f\mathcal O$ being a square. For $d=1$ it is automatic.
For $d>1$ the first useful local test is to compute the valuations of
$\mathfrak f\mathcal O$ at primes above $d$. A failed integral square
test inside $S$ alone does not determine those valuations. Section 10
settles this test when $n+1$ is prime.

For the square-ideal case, an exclusion would follow from a theorem that
the ordinary class group has no direct factor of order two, or that all
the unit characters in (6) vanish on its elements of order two. A bound
on the dimension of the class group modulo squares has to account for
(14). At seven both obstructions to such an exclusion are realized.
For the remaining conductor cases with $n\ge21$, (13) gives a necessary
condition for $[I]$ to be a square. We have no general reason to assume it is.

For the Gram question, (16) isolates the role of the exact size
$m^2-1=n!$. A cyclic group of order $n$ tests the desired residue, while
$S_n$ imposes a much larger modulus and already fails at
seven. For $n\ge10\thinspace000$ the lower bound on the weight in (12) does
not locate the primes of that sign among the prime divisors of $n$.

## 10. Local factors and the limits of the sign tests

At **every Brown index**, $F_n$ is reducible over every odd $\mathbb Q_p$.
For even $n\ge6$ it is irreducible over $\mathbb Q_2$ exactly when $n$ is
a power of two, whether or not $n$ is Brown. These results complete the
local test in §2. We first isolate the prime where reduction alone
cannot provide two coprime factors.

### When the reduction is a square

Let $n=2k\ge6$ and let $p$ be an odd prime. Then

$$
\bar G_n\text{ is a square in }\mathbb F_p[X]\iff p=n+1. \tag{19}
$$

In this case $\bar G_n=X^n$ by the product over nonzero residues.
If $n=p^a q$ with $a\ge1$ and $p\nmid q$, the reduction is
$((X^p-X)^q+1)^{p^{a-1}}$, an odd power of a squarefree polynomial
by differentiation. Suppose now $\bar G_n=U^2$, $U$ monic, $p\nmid n$.
At three the polynomials $U-1,U+1$ split with disjoint nonempty root
sets among three residues. One has a root of multiplicity
$k>\lceil2k/3\rceil$, impossible in $\bar P_n$.

For $p>3$ set $V=U(X+1)$. Shifting the factorial product gives

$$
XU^2-(X-n)V^2=n.
$$

Thus $U,V$ are coprime. Differentiating gives $V\mid U+2XU'$.
The degree and leading coefficient give $U+2XU'=(n+1)V$, even if
$n+1=0$ in the field. For $U=X^k+AX^{k-1}+BX^{k-2}+\cdots$ this gives

$$
-2A=k(n+1),\qquad -4B=(n+1)\left(\binom k2+(k-1)A\right).
$$

The coefficient of $X^{n-2}$ in $U^2-\bar G_n$ is therefore

$$
0=2B+A^2-\frac{n(n+1)(n-1)(3n+2)}{24}
 =\frac{n(n+1)(4-n)}{48}.
$$

Here the elementary symmetric sum is half the difference between the
square of the sum and the sum of the squares. If $p\le n$, then
$U(0)^2=U(1)^2=1$. The derivative identity at zero gives
$(n+1)^2=1$, forcing $p\mid n+2$, incompatible with the last display.
For $p>n$ only $p=n+1$ remains.

### The boundary prime in the maximal order

Let $p\ge7$ be prime and $n=2k=p-1$. There is a prime $\mathfrak p$
of $\mathcal O$ over $p$ with

$$
v_{\mathfrak p}(\alpha)=1,\qquad
 e_{\mathfrak p}>n/2,\qquad f_{\mathfrak p}=1. \tag{20}
$$

Here $e,f$ denote ramification index and residue degree.
Moreover, $G_n$ and $F_n$ are **both reducible** over $\mathbb Q_p$
if $p$ is Wilson and **both irreducible** there otherwise.

Put $T=XP_n$ and $C=(T'+1)/p\in\mathbb Z[X]$ since $\bar T=X^p-X$.
Some coefficient of $G_n$ below degree $k$ is nonzero modulo $p^2$.
Otherwise $(XG_n)'=pC$ gives $X^k\mid\bar C$.
Differentiating $T(X+1)-T(X)=pP_n(X+1)$ gives

$$
\bar C(Y)-\bar C(Y-1)=-Y^{p-2}.
$$

Writing $\bar C(Y)=Y^k V(Y)$ gives $V(Y)\equiv-Y^{k-1}\bmod (Y-1)^k$.
Thus $V=(Y-1)^k-Y^{k-1}$ by monicity and degree. The coefficient of
$Y^{2k-2}$ in $\bar C$ would be $\binom k2=3/8$ in $\mathbb F_p$.
Directly it is

$$
\frac{p-2}{p}\sum_{1\le i<j<p}ij
 =\frac{(p-1)(p-2)^2(3p-1)}{24}\equiv\frac16\pmod p.
$$

The difference $5/24$ is nonzero.

Use $v_p(p)=1$. All roots have positive valuation by (19). If every
valuation were at least $2/n$, each coefficient below degree $k$ would
have valuation greater than one by the elementary symmetric sums.
Hence one root has valuation $0<t/e<2/n$, where $t$ is the exponent
of the corresponding prime in $(\alpha)$. Indeed
$K\otimes\mathbb Q_p=\mathbb Q_p[X]/(G_n)$ is the product of the
completions of degrees $ef$, and each conjugate in such a factor has
valuation $t/e$. See Sutherland, [Lecture 10, Theorem 10.6](https://math.mit.edu/classes/18.785/2019fa/LectureNotes10.pdf)
and [Lecture 11, Theorem 11.23](https://math.mit.edu/classes/18.785/2019fa/LectureNotes11.pdf).
Since $e\le ef\le n$, necessarily $t=1$, $e>n/2$ and $f=1$, proving (20).

One can read $e$ from $G_n$ modulo $p^2$. The $e$ roots with valuation
$1/e$ are the only ones below $2/n$, since the remaining local degrees
sum to less than $n/2$. They pair under $X\mapsto p-X$ by the symmetry
of $G_n$ and $1/e<1$. There is no rational root, so $e$ is even.
Their product is the unique term of least valuation in the coefficient
of $X^{n-e}$, up to sign. It has valuation one, and all lower coefficients
have valuation greater than one. Thus $n-e$ is the first nonzero degree
modulo $p^2$, counting from the constant term.

The distinguished degree $e$ factor contributes exactly one to
$v_p(G_n(0))$. If $p$ is Wilson, this valuation is at least two, so
another factor is required. Otherwise both polynomials are Eisenstein.
The distinguished factor is always Eisenstein. When $v_p(G_n(0))=2$,
the remaining factor is also Eisenstein, since it reduces to a power
of $X$ and its constant has valuation one. Both remain Eisenstein after
$X=Y^2$, giving exactly two irreducible factors for each polynomial
in this case. At a Brown index the total valuation is even, so at least one
further prime above $p$ has odd exponent in $(\alpha)$. As $p\mid d$
by §3, (20) also gives $v_{\mathfrak p}(\mathfrak f\mathcal O)=1$.

This finishes the exceptional odd prime. For all other odd primes at an
even Brown index $n\ge6$, either $\bar G_n$ has distinct irreducible
factors or it is $h^b$ with $h$ irreducible and $b$ odd by (19).
In the latter case $\deg h$ is even, so $h\ne X$. The norm and disjoint
orbit argument of §2 needs only $b$ odd and $h\ne X$. Thus in both cases
$\bar F_n$ has two coprime nonconstant factors which lift. Together with
§2 and the square at four this proves the odd-prime assertion.

### At two, including the ramification

For even $n\ge6$ write $k=n/2=2^a s$ with $s$ odd. Set $Z=X(X+1)$ and $M=Z^s+1$ over
$\mathbb F_2$. Then $\bar G_n=M^{2^a}$ and $\bar F_n=M^{2^{a+1}}$
in the respective variables. The polynomial $M$ is squarefree by
differentiation. If $s>1$, the factors $Z+1$ and $(Z^s+1)/(Z+1)$
are nonconstant and coprime even after substitution. Thus both
polynomials factor over $\mathbb Q_2$.

Whenever $8\mid n$, let $H=G_n$ or $F_n$ and $D=2^a$ or $2^{a+1}$
respectively. Every irreducible $g\mid M$ of degree $f$ contributes
exactly one irreducible factor of $H$ over $\mathbb Q_2$, of degree
$fD$, residue degree $f$ and ramification index $D$. This implies the
remaining assertion for powers of two since then $M=X^2+X+1$.

To prove this, choose a root $\beta$ of the lift of $g^D$ in $H$.
Write $\bar\beta$ for its residue in the residue field of $\mathbb Q_2(\beta)$.
Lift $\bar\beta$ to a root $\omega$ of a monic integral lift of $g$
inside $A=\mathbb Z_2[\beta]$. Indeed the initial error raised to $D$
lies in $2A$ by the lifted factor equation, and the derivative is a
unit by coprimality with $g^D$ modulo two. Newton iteration squares the
error at every step up to a ring factor and converges by completeness.
As in §2, $\mathbb Z_2[\omega]$ is the valuation ring of an unramified
extension of degree $f$. Over it, lift the factor $(X-\bar\beta)^D$
of $\bar H$. Its complementary factor takes a unit value at $\omega$.

Put $z=\omega$ for $G_n$ and $z=\omega^2$ for $F_n$. Then $z,z-1$
are units and $[z(z-1)]^s\equiv1\bmod2$. Each node class modulo four
occurs $n/4$ times, an even number. Replacing the nodes in classes 2
and 3 by 0 and 1 therefore preserves the product modulo four. Thus

$$
P_n(z)\equiv[z(z-1)]^k\equiv1\pmod4,\qquad H(\omega)\equiv2\pmod4.
$$

The degree $D$ lift becomes Eisenstein after translation by $\omega$.
Its root $\beta-\omega$ generates a totally ramified extension of
degree $D$ and its full valuation ring over $\mathbb Z_2[\omega]$
by [Sutherland, Lecture 11, Lemmas 11.2, 11.4 and Theorem 11.5](https://math.mit.edu/classes/18.785/2019fa/LectureNotes11.pdf).
Since $\omega\in A$, this gives the claimed degree, and $A$ itself
is the full valuation ring.

### Which powers of two remain possible?

Irreducibility at two is compatible with the local square condition.
Indeed $n!+1$ is a square in $\mathbb Z_2$ for every $n\ge4$ by
the lifting in §7. Here is a separate **finite arithmetic exclusion**
for $n=2^a$, $3\le a\le128$. It uses no search result for consecutive
indices. For each exponent take the listed even offset $r$ and put
$p=n+r+1$. The check proves $p$ prime. Wilson's theorem gives
$n!\thinspace r!\equiv-1\bmod p$. Thus $(r!)^2(n!+1)\equiv r!(r!-1)$, a
nonsquare by the last test.

Run the Python 3 certificate with assertions enabled. A trial divisor
is prime because it is the first divisor found. Every other split uses
an exact gcd. The base-two test only selects a branch. Each primality
proof recursively factors $p-1$ and finds a unit of order $p-1$ modulo
$p$, impossible for a composite. Indeed its order divides $p-1$ but
divides no $(p-1)/q$ for $q$ prime dividing $p-1$. Each recursive
factorization uses a smaller argument. A failed split stops the check.

```python
from math import gcd


def factors(x):
    if x == 1:
        return []
    for d in range(2, 101):
        if x % d == 0:
            return [d] + factors(x // d)
    if pow(2, x - 1, x) == 1:
        check_prime(x)
        return [x]
    u = v = 2
    for _ in range(2400):
        u = (u * u + 1) % x
        v = ((v * v + 1) ** 2 + 1) % x
        d = gcd(u - v, x)
        if 1 < d < x:
            return factors(d) + factors(x // d)
    raise ArithmeticError(x)


def check_prime(p):
    qs = set(factors(p - 1))
    assert any(
        pow(b, p - 1, p) == 1 and all(pow(b, (p - 1) // q, p) != 1 for q in qs)
        for b in range(2, 41)
    )


offsets = [
    2,
    2,
    8,
    2,
    2,
    14,
    8,
    6,
    4,
    2,
    26,
    36,
    2,
    2,
    38,
    2,
    20,
    12,
    70,
    48,
    8,
    72,
    70,
    14,
    28,
    2,
    10,
    2,
    94,
    14,
    34,
    24,
    104,
    30,
    68,
    66,
    22,
    96,
    26,
    14,
    28,
    6,
    74,
    126,
    4,
    242,
    260,
    98,
    20,
    20,
    176,
    162,
    50,
    96,
    130,
    68,
    244,
    104,
    56,
    134,
    254,
    36,
    206,
    464,
    70,
    650,
    104,
    104,
    62,
    300,
    196,
    414,
    328,
    14,
    68,
    114,
    350,
    12,
    224,
    462,
    764,
    44,
    170,
    654,
    1210,
    164,
    328,
    1058,
    412,
    264,
    136,
    692,
    8,
    926,
    1084,
    1146,
    442,
    576,
    824,
    3314,
    80,
    336,
    1414,
    902,
    118,
    230,
    1370,
    594,
    164,
    146,
    514,
    594,
    632,
    1946,
    940,
    162,
    452,
    1674,
    1406,
    1838,
    1774,
    2756,
    3538,
    2874,
    3034,
    3300,
]
assert len(offsets) == 126
for a, r in enumerate(offsets, 3):
    assert r > 0 and r % 2 == 0
    p = 2**a + r + 1
    check_prime(p)
    f = 1
    for j in range(2, r + 1):
        f = f * j % p
    assert pow(f * (f - 1), (p - 1) // 2, p) == p - 1
```

A Brown power of two greater than four would therefore require $a\ge129$.
If $2^a+1$ were prime it would have to be Wilson. We have no exclusion
for all larger exponents.

### Genuine characters and the remaining freedom of signs

For any finite group of order $N$, a virtual character $\chi$ of
positive degree $m$ with absolute value one away from the identity is
a genuine character. Indeed for the regular character $r$,

$$
\Vert\chi-(m/N)r\Vert^2=1-1/N<1.
$$

By orthogonality each integral multiplicity in $\chi$ is within distance
less than one of $m\dim(V)/N>0$ for the corresponding irreducible $V$.
Thus every multiplicity is nonnegative.

Whenever the numerical criterion of §8 holds, there are **exactly two**
positive-degree character roots. Its necessity proof determines every
value after normalization at a transposition, and twisting by the sign
character reverses that nonzero value. An actual $S_n$-set
root must have one global fixed point and one fixed point for each
nontrivial subgroup by the marks. All other orbits are free, so such
a root exists precisely when $m\equiv1\bmod N$. At $n=7$, $m=1009$,
only the character and virtual set tests succeed.

Finally, at $n\ge10\thinspace000$ every choice of the signs at the prime powers
in $n$ allowed by §7 remains compatible with **both** (16) and the
lower bound in (12). Choose the sign $\epsilon$ at two freely if it is
unspecified. Give every prime $p\equiv3\bmod4$ through $n$ outside the
divisors of $n$ the opposite sign. Lift by §7 to any prescribed precision.
With $B$ defined by these signs as in (12), we have

$$
\begin{aligned}
 \log B
 &\ge\log D_n-n\log2-n\left(\frac{\log3}{2}+\frac{\log n}{6}\right)\\
 &>n\left(\frac{\log n}{3}-\frac12+\frac1{40}
                  -\log2-\frac{\log3}{2}\right)>n/40.
 \end{aligned}
$$

Indeed $v_p(n!)\le n/(p-1)$, and after 3 the discarded odd primes
are at least 7 with product at most $n$. The second line uses (9)
and $\log(n!)>n\log n-n$ by integration. This leaves the exact
multiplier $U=1$ as an essential extra condition.
