# U1.18 Quadratic characters at two reflected factorial indices

Let $r\ge1$ be odd and let $p>2r+1$ be a prime congruent to one modulo
four. Set

$$
h=(p-1)/2,\qquad a=h-r,\qquad b=h+r,\qquad
 L=(2r-1)!!=\prod_{j=1}^r(2j-1).
$$

The two indices are positive and odd, satisfy $a+b=p-1$, and differ by
$2r$. Write $\chi(t)=(t/p)$ for the Legendre symbol, extended to zero.
Division in its argument uses the residue field.

**Statement.** If $a!+1$ and $b!+1$ are both squares, then $\chi(L)=1$.
This includes the case when either factorial successor vanishes modulo $p$.
In fact, if $\chi(L)=-1$, exactly one of the two successors is a quadratic
nonresidue modulo $p$. For each fixed odd $r\ge3$, this test excludes
simultaneous solutions at a set of primes of relative density exactly
$1/2$ among the primes congruent to one modulo four.

## Proof independent of the half-factorial sign

Write $x=a!\bmod p$ and $y=b!\bmod p$. Wilson reflection gives $xy=1$
because $a$ is odd. In particular, both are units. The central product
from [U1.11](U-central-reflection.md) gives

$$
4^r\thinspace y/x=\prod_{j=1}^r\bigl(p^2-(2j-1)^2\bigr)
 \equiv-L^2\pmod p.
$$

It follows that $x^2=-(2^r/L)^2$ in the residue field. Choose either
square root $i$ of $-1$ there. The two possible values of $x$ are
$\pm i\thinspace2^r/L$. Both signs have the same character since $\chi(-1)=1$.
Euler's criterion gives $\chi(i)=(-1)^{(p-1)/4}$. This equals $\chi(2)$
by the supplementary law for two, since $p$ is one or five modulo eight.
As $r$ is odd,

$$
\chi(x)=\chi(i)\chi(2)^r\chi(L)=\chi(L).
$$

Now $1+x=x(1+y)$. If either successor is zero modulo $p$, then both
are zero, $x=-1$ and $\chi(L)=\chi(-1)=1$. Otherwise

$$
\chi(1+x)\chi(1+y)=\chi(x)=\chi(L).
$$

When $\chi(L)=-1$ the two nonzero characters are opposite, proving the
claim. No assumption about lifting a zero residue is needed.

## Prime density for a fixed radius

For odd $r\ge3$, Bertrand's postulate supplies a prime $\ell$ with
$r<\ell<2r$. It is odd and appears exactly once in $L$, since no multiple
larger than $\ell$ can occur. Hence the squarefree part $D$ of $L$ is an
odd integer greater than one. For $p\equiv1\pmod4$ and $p>2r+1$,
quadratic reciprocity gives

$$
\chi(L)=\prod_{q\mid D}\left(\frac{p}{q}\right),
$$

where the product is over prime divisors. In the reduced residue classes
modulo $4D$ with residue one modulo four, exactly half have product $-1$.
Indeed, fix every component except the one modulo $\ell$. Exactly half of
the nonzero residues modulo $\ell$ are squares, and the Chinese remainder
theorem allows each choice independently. The
[prime number theorem in fixed arithmetic progressions, Chapter 11](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf)
gives equal limiting prime proportions for these reduced residue classes.
The finitely many primes below the size threshold do not affect the ratio.
Thus, with $r$ fixed,

$$
\lim_{X\to\infty}
 \frac{\operatorname{card}\lbrace2r+1<p\le X:\ p\text{ prime},\ p\equiv1\pmod4,\quad
                      (L/p)=-1\rbrace}
      {\operatorname{card}\lbrace p\le X:\ p\text{ prime},\ p\equiv1\pmod4\rbrace}
 =\frac12.
$$

The limit measures the indices rejected by this particular test. Other
tests can also reject pairs in the complementary classes. The modulus
depends on $r$, so this argument gives no uniform error for growing $r$.

## A gap of six and the boundary case

At $r=3$, $L=15$. For primes $p>7$ congruent to one modulo four, the
rejecting classes are exactly $13,29,37,41\bmod60$. For example, take
$p=29$. Then $a=11$, $b=17$, and $11!\equiv11$, $17!\equiv8\pmod{29}$.
The successor residues are $12$ and $9$. Here $12^{14}\equiv-1\pmod{29}$
and $9=3^2$, so the pair is excluded. At $p=17$ the same radius gives
$a=5$ and $b=11$ with both successor residues equal to two, a square
modulo $17$. The local test accepts even though $11!+1$ is not a square,
as $6317^2<39916801<6318^2$.

At $r=1$, $L=1$ and the character is always positive. The gap-two
classification in [C5.6](../../branches/C-analytic.md#c56) uses other
information. The paired character test alone cannot identify a solution
at an individual index or classify pairs of arbitrary gaps.

## Even radii

For each fixed even $r\ge2$, take primes $p>2r+1$ congruent to three
modulo four so that both indices are odd. Remove the finite set of
primes dividing $C=L^2-4^r$. This integer is nonzero by parity.
U1.11 rules out a zero successor residue for the remaining primes.
A test of relative prime density $1/4$ in this class excludes
simultaneous solutions as follows.

The same calculation now gives $x=\pm2^r/L$. If both successors are
squares, the ratio identity forces $\chi(x)=1$. Since $\chi(-1)=-1$
and $r$ is even, the only possible choice is $x=\chi(L)2^r/L$.
For $r\ge4$ put $A=L-2^r$. The inequality $105>16$ at $r=4$ persists
as $L$ grows by a factor $2r+1>2$ at each step. Thus $A>0$.
Also $A\equiv2\pmod3$, so $A$ is a nonsquare. The conditions
$\chi(L)=-1$ and $\chi(A)=1$ would give
$\chi(1+x)=\chi(A)\chi(L)=-1$, a contradiction.
For $r=2$ use $L=3$ and $A=L+4=7$ instead. The conditions
$\chi(L)=1$ and $\chi(A)=-1$ give the same contradiction.

In both cases $L$ and $A$ are positive odd coprime nonsquares.
For $L$ use Bertrand's postulate as above, including $r=2$.
Coprimality follows because their difference is a power of two.
Their nontrivial squarefree parts are therefore coprime. On the class
$p\equiv3\pmod4$ quadratic reciprocity contributes a fixed sign to each
of the two characters. The Chinese remainder theorem and the same
fixed-modulus prime number theorem give all four sign patterns relative
density $1/4$ each. Discarding the primes dividing $C$ changes none
of these limiting proportions. This argument identifies one sufficient
pattern and gives no upper bound of $1/4$ on all possible exclusions.
