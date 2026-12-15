# Six supporting primes with a two-prime member

## Result

Let $n\ge304$. Suppose $X,Y$ are consecutive positive integers, all
their prime divisors are at most $n$, and

$$
v_2(X)\ge v_2(n!)-2,\qquad v_3(X)\ge v_3(n!).
$$

If $Y$ has exactly two distinct prime divisors then $XY$ has **at
least seven**. In particular, this rules out the six-prime arrangement

$$
X=2^i3^j t^k z^l,\qquad Y=p^{r_0}q^{s_0}=X\pm1
$$

with positive exponents and six distinct primes. The argument also allows
fewer primes on $X$. It gives no general six-prime classification when
$Y$ has three or more prime divisors.

## Real height and the finite interval

Suppose $\omega(XY)\le6$ and put $H=\log\max(X,Y)$. Both 2 and 3
divide $X$ and $p,q\ge5$. By T1.13, using $\log n>1$,

$$
n<3\cdot30^9 6^{9/2}(\log n)^5.
$$

Since $n/(\log n)^5$ is increasing for $n>e^5$, evaluation at
$10^{30}$ with $\log(10^{30})<70$ proves $n<10^{30}$.
The real logarithm estimate of Bugeaud, Mignotte and Siksek,
[Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21),
applies to the ratio of the smaller member to the larger. As in the
[five-prime derivation](T4-logarithm-bounds.md), using all six factors
as an upper bound yields

$$
H<1.4\cdot30^9 6^{9/2}\log2\log3\thinspace(\log n)^4(1+\log(H/\log2)).
$$

For each row below, evaluating this inequality at $H=2^B\log 2$
gives a contradiction. The function $H/(1+\log(H/\log2))$
increases for $H>\log2$, so every exponent is below $2^B$.

| Upper limit on $n$ | Upper bound on $\log n$ | $B$ |
| --- | ---: | ---: |
| $10^6$ | 13.816 | 78 |
| $10^{30}$ | 70 | 90 |

For $304\le n\le10^6$ the first row suffices.
Since $v_2(304!)-2=299$, we have
$p^{r_0}q^{s_0}\equiv\pm1\bmod 2^{296}$, which contradicts
[the finite pair exclusion T4.7](T4-binary-certificates.md).
In the second implementation of that exclusion, powering a unit congruent
to either sign modulo $2^{296}$ by $2^{314-2}$ yields 1 modulo
$2^{608}$ by repeated squaring. Dividing its difference from 1 by
$2^{314}$ thus gives the full 294 zero bits required in the audit.

## The determinant for all larger indices

Take $10^6\le n<10^{30}$. Write $d=\gcd(r_0,s_0)$,
$u=r_0/d,\ v=s_0/d,\ W=p^u q^v$. Here **both parities of $d$ are
allowed**. Since $W^2\equiv1\bmod24$, for $\ell=2,3$ lifting gives

$$
v_\ell(W^2-1)=v_\ell(Y^2-1)-v_\ell(d)\ge v_\ell(X)-v_\ell(d).
$$

The exponent bound gives $v_\ell(d)<90$. Using the digit formula
and $\log n<70<\min(102\log2,64\log3)$ gives
$v_2(X)>n-105,\ v_3(X)>n/2-65$. Consequently

$$
v_2(W^2-1)\ge n-250,\qquad v_3(W^2-1)\ge n/2-250.
$$

Apply the [mixed interpolation determinant proof](T4-mixed-determinant.md)
with

$$
\alpha=p^2,\qquad\beta=q^{-2},\qquad b_1=u,\qquad b_2=v.
$$

Both rational bases are 1 modulo 24 and multiplicatively independent.
The exponents are coprime, each below $2^{90}$, and
$\alpha^{b_1}\beta^{-b_2}=W^2$.
Below are all changes to that proof.

* Take $L=50$, $N=KL$, and zero-based grids of sizes
  $5\times10$ and $a\times(2a-1)$. Their sum has size
  $R\times S$ with $R=a+4,\ S=2R$. A collision of $v r+u s$
  on the second grid forces $u<a,\ v<2a-1$, so
  $0<\log(W^2-1)<6a\log n<(n-250)\log2$, contradicting the binary
  valuation. Since $a(2a-1)>(K-1)L$, the same Vandermonde argument
  gives a nonzero determinant $D$.
* Estimate (2) there applies unchanged, with $V=n_0-250$ at 2
  and $V=n_0/2-250$ at 3 for each interval starting at $n_0$.
  The normalized lower bound for
  $2(v_2(D)\log2+v_3(D)\log3)/N$ is the sum over
  $\ell=2,3$ of

  $$\log\ell\left(cK(L-1)-\frac{\max(0,cN-V)^2}{cN}\right), \qquad c=v_\ell(24).$$

* In the upper bound, the exponent forms are $f_p=2r,\ f_q=-2s$.
  For the norm $\Vert Ar+Cs\Vert_\ast=\sqrt{A^2/4+C^2}$, their norms are
  1 and 2 and the norm of their sum is $\sqrt5$. Hence the
  maximum of the four corner values is $3+\sqrt5$.
  Formula (3) holds with $G\ge(LS/6)\sqrt{RS/N}\thinspace(3+\sqrt5)$.
  In all rows $T=(R+S)2^{90}\le K2^{89}$ and $\log N<20$,
  giving the upper bound

  $$40+89(K-1)\log2+2K+G\log M$$

  for the same normalized quantity, where $M$ is the interval endpoint.

| Index interval | $\log M$ upper | $a$ | $K$ | $G$ | Lower | Upper |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $10^6$ to $10^7$ | 17 | 501 | 10000 | 44600 | 1441114 | 1395839 |
| $10^7$ to $10^8$ | 19 | 1001 | 40000 | 90000 | 6226920 | 4260619 |
| $10^8$ to $10^{30}$ | 70 | 2501 | 250000 | 220000 | 38918250 | 31341479 |

Each interval gives a contradiction. The first row has the smallest
margin, 45275. This finishes the proof for every $n\ge304$.

## Reproduction and limits

Run `uv run --frozen python scripts/arithmetic/six_mixed.py` at the repository
root. The [verifier](../../scripts/arithmetic/six_mixed.py) checks the
height bounds, grid conditions, numerical constants, and all three
contradictions by integer and rational arithmetic. It brackets logarithms
by reducing to $[1,2]$ and summing the first 64 terms of
$2\operatorname{atanh}((x-1)/(x+1))$ with a geometric tail.
The finite binary exclusion is a separate computational input. No
unproved hypothesis or estimate for arbitrary prime support enters
this corollary.
