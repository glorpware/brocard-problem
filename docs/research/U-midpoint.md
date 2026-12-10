# The self-reflecting prime: a Wilson–Fermat obstruction

Let $p=2n+1\ge 5$ be prime, $x=n!$, $F=x+1$ and put

$$
 W_p=\frac{(p-1)!+1}{p},\qquad q_p(2)=\frac{2^{p-1}-1}{p},
 \qquad B_p=W_p+2q_p(2)+p q_p(2)^2.
$$

Wilson's and Fermat's theorems make the quotients integers. No conjectural
hypotheses are used. The assertions below concern **one prime**; passing
at this prime says nothing about other primes or about global squareness.
The proof covers $p=5,7$ as well; the Brocard range $n\ge4$ begins on
this axis at $p=11$.

The combined quotient condition is not new. [John Blythe Dobson's 2017
answer](https://math.stackexchange.com/questions/1949691/find-the-next-wilson-like-prime/2359369#2359369)
explicitly identifies it with lifting the half-factorial **square**
congruence to modulus $p^2$; see also [OEIS A277167](https://oeis.org/A277167).
The distinction here is between the two half-factorial signs, and between
divisibility and local squareness of the successor at higher precision.

## A sign-free necessary condition when $p\equiv3\pmod8$

For any solution $n!+1=m^2$ with $p=2n+1\equiv3\pmod8$ prime, necessarily

$$
 n!\equiv-1\pmod p,\qquad
 W_p+2q_p(2)\equiv0\pmod p.
$$

If $p\mid B_p$ and $p^2\nmid B_p$, an additional necessary condition is

$$
 \left(\frac{B_p/(2p)}p\right)=1,
$$

where division by two in the numerator is in the residue field. Thus
failure of the combined Wilson–Fermat congruence excludes the index
**without first determining the sign of the half factorial**.

The half-factorial sign identity itself is
[B7.1](../../branches/B-modular.md#b71-half-factorial-identity).
Here this eliminates both possible signs when the prime
has this residue class and the combined congruence fails.

## Classification through the third power

Use the local square criterion: a unit which is a square modulo an odd
prime is a square modulo all its powers; a value of valuation one first
fails at depth two; a value of valuation two first fails at depth three
exactly when its leading unit is a nonsquare. This follows by dividing
out the even valuation and lifting a nonzero root one digit at a time.
For a value divisible by $p^3$, zero is a root through depth three.

The pairing $j,p-j$ gives $(-1)^n x^2\equiv-1\pmod p$.

* If $p\equiv1\pmod4$, then $i=x\bmod p$ satisfies $i^2=-1$, and $F$
  is a unit. Its quadratic character equals $(2i)^{(p-1)/4}$ in the
  residue field, since $(1+i)^2=2i$. For $p\equiv1\pmod8$ this simplifies
  to $2^{(p-1)/4}(-1)^{(p-1)/8}$, independent of the choice of $i$.
  For $p\equiv5\pmod8$ the two possible choices give opposite signs.
* If $p\equiv3\pmod4$, then $x\equiv\pm1\pmod p$. At sign $+1$ the
  unit $F\equiv2$ fails already modulo $p$ for $p\equiv3\pmod8$ and
  passes at every depth for $p\equiv7\pmod8$, by the supplementary
  law for the Legendre symbol of two.
* At sign $-1$, $p\mid F$. If $B_p\not\equiv0\pmod p$, then $v_p(F)=1$.
  If $p\mid B_p$ and $p^2\nmid B_p$, then $v_p(F)=2$ and
  $F/p^2\equiv(B_p/p)/2\pmod p$. If $p^2\mid B_p$, then $p^3\mid F$;
  this does not decide higher depths.

In particular the first two displayed necessary conditions together are
also sufficient for **local squareness modulo $p^2$** in the class
$p\equiv3\pmod8$. They do not imply all-depth local squareness.

## Proof of the singular digit formula

All rational congruences use denominators prime to $p$. Put

$$
 P=\prod_{j=1}^n(1-p/j)=(-1)^n\binom{p-1}{n},\qquad
 E=\prod_{j=1}^n(1-p/(2j)).
$$

The odd numerators $p-2j$ run through the positive odd integers below
$p$. Cancelling factorials gives the **exact identity** $P=2^{p-1}E$.
Modulo $p^2$, expanding each side gives

$$
 1-pH_n\equiv(1+pq_p(2))(1-pH_n/2),
 \qquad H_n=\sum_{j=1}^n1/j.
$$

It follows directly that $H_n\equiv-2q_p(2)\pmod p$.

For the extra digit, square each factor of $E$. This gives

$$
 E^2\equiv P+\frac{p^2}{4}\sum_{j=1}^n j^{-2}
 \equiv P\pmod{p^3}.
$$

Indeed the square of $1-p/(2j)$ is $1-p/j+p^2/(4j^2)$, and all other
factors multiplying an extra $p^2$ are one modulo $p$. The full inverse
square sum modulo $p$ equals the full sum of squares by permutation,
and vanishes by $(p-1)p(2p-1)/6$ since $p\ge5$. Pairing $j,p-j$ gives
twice the half sum, which must also vanish. Since $E$ is a unit,
$E\equiv2^{p-1}\pmod{p^3}$ and $P\equiv4^{p-1}\pmod{p^3}$.
This is the classical [Morley congruence; Aebi and Cairns, p. 1](https://arxiv.org/pdf/1302.3678#page=1),
proved here to keep the reduction self-contained.

When $p\equiv3\pmod4$, $n$ is odd and $(p-1)!=-x^2P$. Therefore

$$
 P(1-x)F=P-1+pW_p\equiv pB_p\pmod{p^3}.
$$

At sign $-1$ the coefficient $P(1-x)$ is congruent to two modulo $p$.
Division by this unit gives each valuation statement and the displayed
leading residue. At sign $+1$ that division is invalid; the unit test
above handles this case separately.

## Numerical controls and limitations

| $p$ | $n$ | $x\bmod p$ | $W_p\bmod p$ | $q_p(2)\bmod p$ | $B_p\bmod p^2$ | Local outcome for $F$ |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 11 | 5 | 10 | 1 | 5 | 22 | Valuation two, unit one; $F=121$. |
| 19 | 9 | 18 | 2 | 3 | 179 | Valuation one; depth two rejects. |
| 31 | 15 | 1 | 19 | 6 | 837 | The congruence holds, but $F$ is a unit; every depth accepts. |
| 47 | 23 | 46 | 6 | 44 | 1786 | Valuation two, unit 19; depth three rejects. |
| 59 | 29 | 1 | 27 | 8 | 2580 | The sign $+1$ gives a nonsquare already modulo $59$. |

At $47$, $1786=38\cdot47$, and $19^{23}\equiv-1\pmod{47}$. At $31$,
$837=27\cdot31$ comes from $x\equiv1\pmod{31^2}$ rather than
$x\equiv-1\pmod{31^2}$. These cases demonstrate both the leading-unit
condition and the necessity of tracking the sign when asserting a
positive divisibility result. The congruences impose no known uniform
restriction on the frequency of the exceptional combined quotients.

## Finite check of the combined congruence

The [two-method midpoint data](../data/u-midpoint-1000000.json) cover
$11\le p\le 10^6$, $p\equiv3\pmod4$. Among 19,652 primes congruent to
three modulo eight only $11$ satisfies the combined quotient congruence.
The other 19,651 indices are therefore excluded at this prime by depth two.
Among 19,668 primes congruent to seven modulo eight, the quotient hits
are $31$ and $47$. The sign at $31$ is positive and the sign at $47$
is negative. Consequently the only **singular** midpoint quotient hits
across both classes are $11$ and $47$. The latter fails at depth three.
These results describe a finite family of indices, without a claim about
larger primes or completeness of a general Brocard search.
