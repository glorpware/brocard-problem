# V2 — Signed sums of factorials and powerful integers

A positive integer is **powerful** if each prime dividing it occurs at least
twice. Every perfect power of exponent at least two is powerful. For distinct
indices $k>j\ge2$, the only powerful $k!\pm j!$ in the argument below are
$4,8,144$ and $6\thinspace223\thinspace392\thinspace000$. The last is the only one of the four that
is not a perfect power. For three signed terms, the square question reduces
to two positive square shifts and two isolated solutions.

These deductions address [K37](../parking-lot.md) without using abc or the
announcement hypotheses. The restriction $j\ge2$ matters. Allowing $j=1$
in the two-term problem includes the original Brocard equation.

## Prior work and scope

[Erdős and Obláth (1937), §6, pp. 254–255](https://www.renyi.hu/~p_erdos/1937-09.pdf#page=14)
prove finiteness for $k!\pm j!=x^d$ with $k>j>1$ and $d>1$. Their suggested
list includes the equal-index sum $2!+2!$. We use their upper-half prime
argument with an explicit cutoff. See also
[Gawron, Theorem 3.1 and Note 3.2](https://www.impan.pl/shop/en/publication/transaction/download/product/86825#page=3)
for a scaled sum. [Brindza and Erdős (1991), Theorem 1, p. 2](https://doi.org/10.1017/S1446788700033255)
exclude powerful sums of a **fixed** number of distinct factorials when the
**smallest** index is sufficiently large. The next argument quantifies
the number of terms and allows either sign. No priority claim is made.

### V2.10 Prime of exponent one

**Plain statement:** For natural numbers $a\le b$, if $p\mid a$,
$p^2\nmid a$ and $p^2\mid b$, then $p$ divides each of $b+a,b-a$,
and $p^2$ divides neither. For prime $p$ this says the exponent stays one.

**Proof idea:** Both terms are divisible by $p$. Divisibility of either
combination by $p^2$ would give $p^2\mid a$ by subtraction.

**Lean:** `Brocard.Carries.shift_obstruction` in
[ShiftObstruction.lean](../lean/Brocard/V/ShiftObstruction.lean) proves
the divisibility implication, which does not require primality. The prime
estimates, enumeration and classifications below are separate arguments.

### V2.1 Prime divisors of a partial sum

**Plain statement:** Let $2\le j=n_1<\cdots<n_r$, $\epsilon_i\in\lbrace-1,1\rbrace$,
$U_i=\sum_{a\le i}\epsilon_a n_a!/j!$ and $n_{r+1}=\infty$.
If $j!\cdot |U_r|$ is powerful, then, for every $1\le i\le r$,

$$
\prod_{j/2<p\le\min(j,n_{i+1}/2)}p\ \mid\ U_i,\qquad
1\le |U_i|<2n_i!/j!.
$$

Products indexed by $p$ here run over primes.

**Proof idea:** For $j/2<p\le j$ the exponent in $j!$ is one, so
$p\mid U_r$. Every term after $i$ vanishes modulo $p$ in the normalized
sum when $2p\le n_{i+1}$. Distinct primes are coprime. Each factorial
dominates all preceding terms together by comparison with a finite
geometric series of ratio $1/2$, giving both size bounds. In particular
$n_2<2p_0$ for $r\ge2$, where $p_0$ is the first prime above $j/2$
(which is at most $j$ by Bertrand's postulate, including $j=2$ directly).

### V2.2 How many terms can a powerful signed sum require?

**Plain statement:** Along any family of powerful signed sums as in V2.1
with $j\to\infty$,

$$
r\ \ge\ (0.475-o(1))\frac{\log j}{\log\log j}.
$$

**Proof idea:** Write $\vartheta(x)=\sum_{p\le x}\log p$. Suppose a fixed
$0<\alpha<1$ gives $\gg x^\alpha/\log x$ primes in $(x,x+x^\alpha]$
for all large $x$. For $0\le h\le j/2$, packing disjoint intervals of
this type from $j/2$ to $j/2+h$ leaves less than $j^\alpha$ uncovered.
Each complete interval contributes at least a constant times its length
to $\vartheta$. Thus for some constant $C$,

$$
h\le j^\alpha+C\big(\vartheta(j/2+h)-\vartheta(j/2)\big).
$$

Put $d_i=\min(n_i-j,j)$, including $d_{r+1}=j$. Until the first $d_i=j$,
apply this inequality with $h=d_{i+1}/2$ and use V2.1 to obtain

$$
d_{i+1}\le 2j^\alpha+2C(\log 2+d_i\log(2j)).
$$

Starting from $d_1=0$, iteration gives $j\le j^\alpha(C'\log j)^r$
for a constant $C'$ independent of $r,j$. Take logarithms. The input
for $\alpha=0.525$ is the final displayed lower bound, with coefficient
$9/100$, in [Baker, Harman and Pintz, p. 562](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=31).
A prime-existence statement by itself would not supply this estimate.

For comparison, taking [Li's preprint, Theorem 2, p. 2](https://arxiv.org/pdf/2308.04458v8#page=2)
as input would replace $0.475$ by $0.48$. For each fixed sufficiently
small $\delta>0$ use $\alpha=0.52+\delta$ and pack the intervals
backwards from $j/2+h$ using the stated lower coefficient $0.004$.
Then take the limit inferior before sending $\delta$ to zero. No
numerical onset or uniformity in $\delta$ is required for this comparison.

### V2.3 Explicit cutoff for two and three terms

**Plain statement:** If $j\ge800000$, then no signed sum of two or three
distinct factorials with smallest index $j$ is powerful.

**Proof idea:** Use [Dusart, Theorem 5.2, pp. 4–5](https://arxiv.org/pdf/1002.0442#page=4)
in the row $|\vartheta(x)-x|<10x/\log^3x$ for $x>32321$, and
[Proposition 6.8, p. 8](https://arxiv.org/pdf/1002.0442#page=8), which
supplies a prime in $(x,x+x/(25\log^2x)]$ for $x>396738$.
With $L=\log(j/2)>12$, we have $\log(2j)<7L/6$ and, for $0\le h\le j/2$,

$$
\vartheta(j/2+h)-\vartheta(j/2)\ge h-15j/L^3.
$$

V2.1 at $i=1$ gives $n_2-j<j/(25L^2)$, so
$\log|U_2|<\log 2+7j/(150L)$. V2.1 at $i=2$ now gives

$$
\min(n_3-j,j)\le 2\log 2+7j/(75L)+30j/L^3<j.
$$

This excludes two terms, for which $n_3=\infty$. For three terms it
gives $n_3<2j$ and

$$
\frac{\log|U_3|}{j}<
\frac{\log 2}{j}(1+7L/3)+\frac{49}{450}+\frac{35}{L^2}
<0.36.
$$

Here $L/j$ decreases and $L<13$ at $j=800000$. The full band forces
$\log|U_3|/j\ge1/2-15/L^3>0.49$, a contradiction.

### V2.4 Finite check for the two shorter sums

Write $B_j=\prod_{j/2<p\le j}p$, $A=k!+s j!$, $F=n!+tA$ with
$n>k>j\ge2$ and $s,t\in\lbrace-1,1\rbrace$. For $2\le j<800000$ there are exactly
seven triples $(j,k,s)$ with $B_j\mid A/j!$. They are the seven rows in
V2.5. Outside those rows exactly fourteen tuples $(j,k,s,n,t)$ satisfy
$B_j\mid F/j!$. All fourteen have $j\le16$, $n\le25$ and nonsquare $F$.

The [script](../scripts/v_factorial_shifts.py) prints both lists and
compares two exact computations. Run

```sh
python scripts/v_factorial_shifts.py
python -m pytest -q tests/test_v_factorial_shifts.py
```

Both methods use $k<2p_0$. This applies even to the bare divisibility
test because otherwise the two larger terms vanish modulo $p_0$ after
division by $j!$. If a band prime $q$ fails to divide $A/j!$, the same
argument gives $n<2q$ for a passing triple.

1. A sieve groups consecutive $j$ with common $p_0=p$. Let $a$ be the
   group's first index, $c$ the number of primes in $[p,a]$,
   $v=\lfloor\log_2 p\rfloor$ and $b(x)$ the binary digit count.
   Set $u=\lfloor(1+(2p-a-1)b(2p))/v\rfloor$.
   At most $u$ band primes divide $A/j!$ by its size. If $c>u$, some
   prime no larger than the $(u+1)$-st starting at $p$, say $q$, fails.
   Then $cv\ge1+(2q-a-1)b(2q)$ excludes every triple by size.
   For unresolved groups the code uses exact products and the first
   failing prime, discarding individual triples by the same size bound.
2. Trial division generates primes independently. For each $j$, the
   code tests $k!/j!$ incrementally modulo $p_0$. If $B_j$ already
   exceeds $2(2p_0)^{2p_0-1-j}$ by the binary bound, $n\ge2p_0$ is
   necessary, so only residues $\pm1$ need inspection. Remaining
   candidates are tested one prime at a time.

The [tests](../tests/test_v_factorial_shifts.py) also check the original
factorials modulo $B_j^2$ for $2\le j\le40$, and independently bracket
square roots by bisection for the fourteen triples and all seven offsets
through $n=201$.

### V2.5 Powerful pairs and perfect powers

**Plain statement:** For $k>j\ge2$ exactly the first four rows below
are powerful. The first three alone are perfect powers.

| $j$ | $k$ | $s$ | $A=k!+s j!$ | Factorization |
|---:|---:|---:|---:|---|
| 2 | 3 | −1 | 4 | $2^2$ |
| 2 | 3 | +1 | 8 | $2^3$ |
| 4 | 5 | +1 | 144 | $2^4 3^2$ |
| 10 | 13 | −1 | 6223392000 | $2^8 3^4 5^3 7^4$ |
| 6 | 8 | −1 | 39600 | $2^4 3^2 5^2 11$ |
| 6 | 9 | +1 | 363600 | $2^4 3^2 5^2 101$ |
| 10 | 12 | +1 | 482630400 | $2^8 3^4 5^2 7^2 19$ |

**Proof idea:** V2.1, V2.3 and V2.4 leave only the displayed rows.
Check the factorizations by multiplication. The fourth row has exponent
gcd one. In particular the only squares are $3!-2!=2^2$ and
$5!+4!=12^2$. If the diagonal sum is included, $2!+2!=4$ also works.
For $j\ge3$ an odd upper-half prime occurs once in $2j!$.

### V2.6 Signed triples that are squares

**Plain statement:** With $n>k>j\ge2$, every square $F$ is either

- $4!-3!-2!=4^2$ or $6!-5!-4!=24^2$,
- $n!+3!-2!=n!+4$ with $n\ge4$ and $n!+4$ square, or
- $n!+5!+4!=n!+144$ with $n\ge6$ and $n!+144$ square.

Conversely both residual equations give valid triples throughout their
stated ranges. For example $7!+5!+4!=72^2$.

**Proof idea:** V2.1, V2.3 and V2.4 leave the seven offsets in V2.5.
For the last three, V2.10 with $p=11,101,19$ respectively requires
$n<22,202,38$. For $A=6223392000$, the exponent of 5 in $n!\pm A$
is three once $n\ge20$. For $A=8$ the exponent of 2 stays three
once $n\ge6$. For $A=4$ the negative shift fails modulo 3 throughout,
and for $A=144$ the negative shift fails modulo 7 once $n\ge7$.
The two finite square checks in V2.4 give the two isolated values in
the remaining ranges. All sign choices use $F>0$ since $n!>k!+j!$.

The remaining shifts are positive squares, so reducing modulo a divisor
of $n!$ always gives a square. The same obstruction to a local argument
occurs at shift one. An open next step is to exploit the common form
$u^2-1=n!/a^2$ with $a=2,12$: in the respective ranges $a^2\mid n!$
and $a\mid\sqrt{n!+a^2}$. For $n\ge8$ the quotient $n!/a^2$ is a
multiple of four, so $u$ is odd and the consecutive factors $(u-1)/2$,
$(u+1)/2$ multiply to $n!/(4a^2)$. Relative to the original
[consecutive-factor reduction](A-arithmetic.md), only the required
exponents at primes dividing $a$ change.
