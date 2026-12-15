# Factorials as signed sums of cubes

The Brocard equation asks for $n!=m^2-1^2$. What changes if both bases vary
and the exponent rises to three? [Erdős and Obláth, pp. 241–242](https://www.renyi.hu/~p_erdos/1937-09.pdf)
set up both signs and then restrict to coprime bases. The common divisor
matters for [Erdős problem 399](https://www.erdosproblems.com/399), as
$10!=48^4-36^4$ demonstrates. Here the bases may have any common divisor.
All arguments below are unconditional. None excludes another Brown index.

Write $N=n!=x^3+y^3$ where $x\ge y$, $xy\ne0$ and $y$ can be negative.
Thus $a=x+y>0$ and $Q=x^2-xy+y^2=N/a$. Put $g=\gcd(x,|y|)$,
$u=x/g$, $v=y/g$, $A=a/g$ and $B=Q/g^2$. Let $d$ be the squarefree kernel
of $3Q$, equivalently of $3B$.

### V4.10 The cubic norm identity

**Plain statement:** For integers $u,v$,

$$
4(u^2-uv+v^2)=(u+v)^2+3(u-v)^2.
$$

**Proof idea:** Expand the two squares. Applying the identity to $x,y$
gives $a^3\le4N$ and reduces either sign to a square test.

**Lean:** [Brocard.Carries.cubic_norm](../lean/Brocard/V/CubicNorm.lean).
The statement covers the identity alone.

### V4.1 Character equations for the squarefree kernel

**Plain statement:** Let $n\ge6$, $e_p=v_p(N)$. The possible prime divisors
of $d$ lie in the column set

$$
\mathcal C=\lbrace q\le n\text{ prime}:q\equiv1\bmod3,\ e_q\ne2\rbrace
\ \cup\ \lbrace3:3\mid e_3\rbrace.
$$

For every prime $p$ in the row set
$\mathcal R=\lbrace p\le n:p\text{ prime},\ p>2,\ p\equiv2\bmod3,\ 3\nmid e_p\rbrace$
we have $(d/p)=1$, in Legendre symbol notation. If
$p\equiv1\bmod3$ and $3v_p(a)>e_p$, then $(d/p)=1$ as well.
Together with the valuation choices below these give a finite exact procedure
when followed by the square test.

**Proof idea:** The identity $B=A^2-3uv$ gives $\gcd(A,B)\mid3$ since
$u,v$ are coprime. A prime $p\equiv2\bmod3$ cannot divide $B$. Indeed
$u^3\equiv(-v)^3\bmod p$ would give $u\equiv-v\bmod p$ by injectivity
of cubing, and then $B\equiv3v^2\not\equiv0$. This includes $p=2$.
At 3 the equivalence $3\mid B\iff3\mid A$ holds and in this case
$v_3(B)=1$, since $9\mid A^2$ and $3\nmid uv$.

For each $p$ abbreviate $e=e_p$, $t=v_p(g)$, $r=e-3t$ and $i=v_p(a)$.
The following table exhausts the possibilities, with $0\le t\le\lfloor e/3\rfloor$.

| Condition | Allocation after dividing out $g^3$ | $i$ | $v_p(Q)$ |
| --- | --- | ---: | ---: |
| $r=0$ | Neither factor | $t$ | $2t$ |
| $r>0$, $p\ne3$ | $p^r$ in $A$ | $t+r$ | $2t$ |
| $r>0$, $p\equiv1\bmod3$ | $p^r$ in $B$ | $t$ | $2t+r$ |
| $r\ge2$, $p=3$ | $3^{r-1}$ in $A$ and $3$ in $B$ | $t+r-1$ | $2t+1$ |

A split prime (one congruent to 1 modulo 3) enters $d$ only through an odd
$r>0$ in the third row. For $e=2$ this is impossible. Each other positive
$e$ allows an odd $r$ in that row by choosing $t=0$ for odd $e$ and $t=1$
for even $e\ge4$. At 3 the extra 3 in $3Q$ contributes to $d$ precisely in
the first row, possible only for $3\mid e_3$. This proves the column bound.

For $p\in\mathcal R$, the second row is forced. Every split prime with
$3i>e$ likewise lies in the second row. In both cases $p\mid A$ and
$3B\equiv9v^2\not\equiv0\bmod p$, proving the character condition.
Using the primitive norm here matters when $p\mid g$.

Write $d=\prod_{q\in\mathcal C}q^{z_q}$, with $z_q\in\lbrace0,1\rbrace$. The mandatory
conditions give the homogeneous system $Mz=0$ over $\mathbb F_2$ with
$M_{p,q}=(1-(q/p))/2$. For each kernel vector retain the table entries
consistent with $v_p(3Q)\bmod2$ and the split-prime tests. Enumerate their
products $a=\prod p^i$ with $a^3\le4N$. Recover $b\ge0$ from
$3b^2=4N/a-a^2$. Require $b\equiv a\bmod2$ and $b\ne a$. Conversely these
conditions give $x=(a+b)/2$, $y=(a-b)/2$ with $xy\ne0$ and $x^3+y^3=N$
by V4.10. Thus the final test is sufficient as well as necessary.

### V4.2 More mandatory equations than variables asymptotically

**Plain statement:** With $s_3=\sum_{3\nmid j,\ j\ge1}1/(j(j+1))$,

$$
|\mathcal R|-|\mathcal C|\sim
\left(\frac{s_3}{2}-\frac5{12}\right)\frac n{\log n},
\qquad \frac{s_3}{2}-\frac5{12}>0.
$$

**Proof idea:** For fixed $j$ and $n>(j+1)^2$, primes in
$(n/(j+1),n/j]$ have $e_p=j$. Each of the two reduced residue classes
modulo 3 contributes asymptotically $n/(2j(j+1)\log n)$ such primes by
[Bennett, Martin, O'Bryant and Rechnitzer, Corollary 1.7](https://arxiv.org/pdf/1802.00085#page=7).
After retaining $j\le J$ the discarded count is at most $\pi(n/(J+1))$.
Divide by $n/\log n$, take $n\to\infty$ and then $J\to\infty$. The rows
have coefficient $s_3/2$ and the columns omit just the $j=2$ band from
the split primes, giving $(1-1/6)/2$. The exceptional primes 2 and 3
contribute bounded errors. Finally

$$
1-s_3=\sum_{k\ge1}\frac1{3k(3k+1)}
<\frac1{12}+\frac19\left(\frac14+\int_2^\infty x^{-2}\thinspace dx\right)=\frac16.
$$

The row count gives no lower bound on rank. Even full column rank
leaves the vector $z=0$ corresponding to $d=1$.

### V4.3 Exact cubic search and residual square class

**Plain statement:** For nonnegative $n\le800$ and positive bases,
the only sum is $2!=1^3+1^3$ and there are no differences. At every
$801\le n\le2000$ a representation of either sign would require $d=1$,
equivalently $Q=3w^2$ for an integer $w$. V4.5–V4.6 below settle that remaining class on this interval.

**Proof idea:** For $n=0,1,2$, use the minimum positive sum 2 and minimum
positive difference 7. At $n=3,4,5$ we have $e_3=1$, impossible in the
valuation table. For $n\ge6$ run
[the two searches](../scripts/v_power_differences.py) with
`python3 scripts/v_power_differences.py`.

1. Sieve primes and take Legendre floor sums. Obtain the variable columns
   from the parity choices for $i$. Use Euler's criterion, row elimination
   and back-substitution. Starting at the least allowed $a$, enumerate
   multipliers recursively and test $b^2$.
2. Factor each multiplier by trial division. Construct the columns directly
   from $\mathcal C$ and tabulate nonzero modular squares. Accumulate column
   dependencies by eliminating their first nonzero coordinate. Enumerate
   $k=v_p(Q)$ directly, comparing $k$ with $2(e-k)$ to distinguish the
   first, third and remaining rows of the table. Expand divisors down from
   the maximum $Q$ subject to $4Q^3\ge N^2$. Solve the quadratic in $x$
   with discriminant $12Q-3a^2$ and substitute the bases into the cubes.

The script checks equality of factorizations, kernel sets, surviving
divisor sets under $a=N/Q$ and recovered pairs. Both implementations use
V4.1. They cannot independently certify its mathematical assumptions.
For $6\le n\le800$ exactly 33,174 values of $a$ survive to the root test.
Every test fails. All nonzero counts are given below.

| $n$ | Count | $n$ | Count | $n$ | Count |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 78 | 1 | 763 | 1 | 795 | 531 |
| 163 | 1,388 | 789 | 1 | 796 | 7,003 |
| 448 | 1 | 790 | 13 | 797 | 1,098 |
| 642 | 3 | 791 | 1 | 798 | 17,222 |
| 760 | 1 | 792 | 3 | 799 | 2,846 |
| 762 | 1 | 794 | 33 | 800 | 3,027 |

For $801\le n\le2000$ discard $d=1$ before divisor enumeration. No
remaining class reaches the root test. This extra computation tests a
necessary condition only.

### V4.4 Cost of a small squarefree kernel

**Plain statement:** Put $N=G^3 C$ for cube-free $C$, $h=G/g$, and
$I(z)=\prod_{p\equiv2\bmod3}p^{v_p(z)}$ as in
[E1.9–E1.10](E-geometry.md#e19-the-common-divisor-in-cubic-representations).
For either sign at $n\ge7{,}000{,}000$,

$$
\frac{hd}{I(h)^3}>\exp(n/3).
$$

Along any sequence of representations with $n\to\infty$,

$$
\liminf\frac1n\log\frac{hd}{I(h)^3}\ \ge\ \frac{\log3}6+\frac14.
$$

In particular $d=1$ forces $g<G\exp(-n/3)$ in the explicit range.

**Proof idea:** Let $P$ be the product of split primes in $(n/2,n]$.
They have $e_p=1$ so each divides either $A$ or $d$ by V4.1.
The inert part $I(C)I(h)^3$ divides $A$ and is coprime to $P$. Thus
$I(C)I(h)^3 P\mid A d$. Now $A^3\le4Ch^3$, so

$$
\frac{hd}{I(h)^3}\ge P\thinspace\frac{I(C)}{(4C)^{1/3}}.
$$

The proof of E1.10 bounds the second factor below by $\exp(n/10)$ in
the stated range. With $\theta_1$ the logarithmic prime sum in the split
class, the same [Corollary 1.7](https://arxiv.org/pdf/1802.00085#page=7)
gives $|\theta_1(z)-z/2|<z/500$ for $z\ge10^6$. Hence
$\log P=\theta_1(n)-\theta_1(n/2)>(1/4-3/1000)n$ and
$1/10+1/4-3/1000>1/3$. For the limit use $\log P/n\to1/4$ and the
unconditional limits $\log I(C)/n\to(\log3)/2$, $\log C/n\to\log3$
from E1.8–E1.9.

### V4.5 A second character system when the first kernel is trivial

**Plain statement:** Suppose $d=1$. Then $B=3z^2$ for a positive odd
integer $z$. All prime factors of $z$ $q$ satisfy $q\equiv1\bmod3$ and
$e_q\ge2$. At each of the following primes we must have $(z/p)=1$.

- $p\equiv11\bmod12$ and $3\nmid e_p$.
- $p\equiv1\bmod12$ and $e_p=1$.

Here the primes in both lists divide $N$. In particular, even when
$3Q$ is a square, the square class of its **primitive** root supplies
additional constraints.

**Proof idea:** Since $3B$ is square, the table in V4.1 at 3 forces
$3\mid A$ and $v_3(B)=1$. All other prime divisors of $B$ are split
primes, with even valuation. Set $b'=u-v$. V4.10 gives

$$
L=2z-b',\qquad R=2z+b',\qquad LR=3(A/3)^2.
$$

Both factors are positive. A common odd prime would divide $z,b'$
and hence $A$ by this identity, impossible since $\gcd(A,B)\mid3$
and $3\nmid z$. If $u,v$ have opposite parity the factors are odd.
Otherwise $u,v$ are both odd, and $b'$ is even. Now
$z^2=(b'/2)^2+3(A/6)^2$ with $z$ odd. Modulo 4 this forces $b'/2$
odd. Thus $4\mid L,R$ and $L+R=4z$ has valuation two, proving that
$\gcd(L,R)=4$ in this case. In either case the gcd is square, so
each factor is a square or three times a square.

Each listed $p$ divides $A$. For the first list this follows from the
inert row in V4.1. In the second list the valuation one cannot enter
$g^3$ or $3z^2$. By quadratic reciprocity $(3/p)=1$ on both lists.
Exactly one of $L,R$ vanishes modulo $p$, and the other equals $4z$
modulo $p$. Its character gives the result.

For computation use one binary column per split $q$ with $e_q\ge2$,
now encoding $v_q(z)\bmod2$. Once a kernel vector is fixed, keep
the following allocations, in the notation of V4.1.

- At 3 require $r\ge2$ and $i=t+r-1$.
- Elsewhere $i=t+r$ is allowed with zero bit.
- For split primes and even $r$ one may take $i=t$ with bit
  $r/2\bmod2$. At $r=0$ the two rules agree.

The zero vector is still possible in the linear system. Its effect is
to force a fourth power in $B/3$. For example a split prime with $e=2$
then contributes $p^2$ to $a$, where V4.1 alone allowed contribution one.
No assumption on the rank is needed.

### V4.6 Completing the cubic search through 2000

**Plain statement:** For $0\le n\le2000$, arbitrary positive bases and
either sign, the only representation is $2!=1^3+1^3$. The base gcd is
unrestricted.

**Proof idea:** Combine V4.3 with the following finite check. Every
$6\le n\le2000$ has an empty set of surviving linear factors in V4.5.
Each kernel vector either has an empty local allocation list or gives a
minimum $a$ with $a^3>4N$.
The methods agree on all 2,005 locally feasible supports and their minima
before testing size, as well as on the empty final sets. The least ratio
$a^3/(4N)$ is 75, attained by $a=60$ at $n=6$.

1. [Column method](../scripts/v_cubic_lift.py) uses a sieve, Legendre sums,
   column dependencies and allocation by $t$.
2. [Row method](../scripts/v_cubic_second.py) uses trial factors of successive
   integers, row reduction and a direct enumeration of $i$. Away from 3,
   $e-i$ is even. If $3i\ge e$ the bit is zero. If $3i<e$ the prime is
   split and the bit is $(e-3i)/2\bmod2$. At 3 require $e-i$ odd and
   $3i>e$.

Run `python scripts/v_cubic_lift.py` from the project root to compare
both. The two computations share the mathematical argument in V4.5.
The [tests](../tests/test_v_cubic_lift.py) include actual positive and
negative summands with $d=1$ to check the sieve beyond empty outputs.
The obstacle to a uniform proof is quantitative. Neither the rank of
this second system nor the lower bound for the smallest surviving $a$
is controlled for every large index.
