# V1 — The Pell equation from a central binomial coefficient

Given $F=n!$, put $h=\lfloor n/2\rfloor$, $B=F/(h!)^2$ and
$F=Ds^2$ with $D$ squarefree. For $n\ge4$ a prime in $(n/2,n]$ occurs
once, so $D>1$. Write $B=Df^2$, where $s=fh!$. We study the norm-one
units in the order $\mathbb Z[\sqrt B]\subseteq\mathbb Z[\sqrt D]$.
Here *fundamental* always refers to the least unit greater than one of
norm $+1$ in the specified order. No maximal-order hypothesis is implicit.

The main result is V1.7. For all sufficiently large $n$, a Brown solution
would **generate** the positive norm-one units in the binomial order. This
gives an unconditional obstruction using any single smaller global unit.
V1.8 shows why extending the conclusion to the squarefree order is delicate.
No part of V1 uses abc.

### V1.1 Exact Pell coordinate

**Plain statement:** Put $B=\binom{2h}h$ for $n=2h$ and
$B=(2h+1)\binom{2h}h$ for $n=2h+1$. Then $n!+1=m^2$ if and only if
$m^2-B(h!)^2=1$.

**Proof idea:** Multiply out the binomial coefficient. The same real unit
$m+\sqrt F$ has second coordinate $h!$ here and $s$ in the squarefree order.

**Lean:** [Brocard.Carries.half_factorial_iff](../lean/Brocard/V/HalfFactorial.lean)
expresses the identity over natural numbers with the one on the left of the equality.

### V1.2 Transferring a complete prime power

**Plain statement:** If $p$ is prime, $p\mid A$, $p\nmid k$, every common
divisor of $A,U$ divides $k$, and $p^e\mid AU^2$, then $p^e\mid A$.

**Proof idea:** $p$ cannot divide $U$. Cancel $U^2$ by coprimality.

**Lean:** [Brocard.Carries.block_transfer](../lean/Brocard/V/BlockTransfer.lean).
The Pell-specific common divisor lemma is [A6.6](A-arithmetic.md).

### V1.3 The doubling inequality

**Plain statement:** If $A>0$, $F=4(A+1)A$ and $W\mid4A$, then $W^2<4F$.

**Proof idea:** $W^2\le16A^2<16A(A+1)$.

**Lean:** [Brocard.Carries.double_bound](../lean/Brocard/V/DoubleBound.lean).
The divisibility input is established in V1.5.

### V1.4 The distribution of the number of carries

**Plain statement:** Give each prime $p\le n$ weight $e_p\log p/\log F$,
where $e_p=v_p(F)$. Write $c_p=v_p(B)$. For any fixed subset $S$ of the
nonnegative integers,

$$
\lim_{n\to\infty}\frac1{\log F}
 \sum_{c_p\in S} e_p\log p
 =\sum_{j\ge1}\frac{1}{j(j+1)2^j}
 \sum_{r\in S\cap[0,j]}\binom jr.
$$

In particular, for $W=\prod_{p\mid B}p^{e_p}$,

$$
\log W/\log F\to\log 2,\qquad
 \Pr(c_p\text{ odd})\to1/2,\qquad
 \Pr(c_p=2)\to 3/2-2\log2.
$$

The probability notation refers solely to the indicated finite weights.

**Proof idea:** By Legendre's formula,

$$
c_p=\sum_{i\ge1}\left(\lfloor n/p^i\rfloor-2\lfloor h/p^i\rfloor\right)
 =\sum_{i\ge1}{\bf1} _ {\lbrace n/(2p^i)\rbrace\ge1/2}.
$$

For even $n$ these are the carries when adding $h+h$ in base $p$.
For odd $n$ the additional factor $n$ matters. The identity counts odd
quotients for **both** parities, including primes dividing $n$.

Fix $1/(j+1)<a<b<1/j$. On $n^a<p\le n^b$ precisely the first $j$
quotients can contribute. Use the weighted box equidistribution proved in
[A11.3, §§4–5](../docs/research/A11-block-mass.md#4-weighted-equidistribution-on-one-fixed-band)
for the vector $(\lbrace n/(2p^i)\rbrace) _ {i=1}^j$. The input is
[Sander (1992), Theorem 2, p. 13, conventions p. 2](https://d-nb.info/1211032906/34#page=13).
The proof there before grouping boxes by XOR works for every fixed union of
boxes. In detail, each fixed nonzero frequency has a first nonzero entry
at $i_0\le j$. After possible conjugation the first coefficient is positive.
For $n^a\le P\le n^b$ the three terms in the cited bound, divided by $P$
and ignoring fixed logarithmic powers, save powers of $n$ by
$\Lambda(P,nH/2)\ge a^2/4$, $P^{i_0}/n\le n^{bj-1}$, and $P^{-1/6}$,
respectively ($H$ is the largest absolute frequency). Partial summation
with $\log p/p$ and continuous approximation of box indicators give their
volumes. Replacing $n/p$ by $e_p$ costs $O(n)$ in total logarithmic weight
by A11.3 (13).

Exactly $\binom jr$ of the $2^j$ half-side boxes give $c_p=r$. Thus each
such count has mass $(b-a)\binom jr/2^j+o(1)$. The prime weight of an
arbitrary interval of logarithmic length $u$ is $u+o(1)$ by A11.3 (13–14).
Trim the ends of finitely many bands, send the trimming lengths to zero
after taking limits, and discard $p\le n^{1/(J+1)}$ at cost at most
$1/(J+1)+o(1)$. Now send $J$ to infinity. This argument needs no
equidistribution estimate with a growing dimension.

For $0\le z<1$ the limiting generating function is

$$
\sum_{j\ge1}\frac{((1+z)/2)^j}{j(j+1)}
 =1+\frac{1-z}{1+z}\log\frac{1-z}{2}.
$$

Evaluate at zero and extract the quadratic coefficient. Exactly half the
boxes in every band have odd count. The distinction between the mass
of all factorial powers supported on $B$ and $\log B=O(n)$ is essential.

### V1.5 A finite test for primitivity

**Plain statement:** Let $n\ge100$ and $F=Ct^2$ with positive integers
$C,t$. Set $W_C=\prod_{p\mid C}p^{e_p}$. If $W_C^2>4F$ then any Brown
unit $m+t\sqrt C$ must be fundamental in $\mathbb Z[\sqrt C]$.

**Proof idea:** If it is a proper power, take a prime divisor $\ell$ of
its index. It is the $\ell$-th power of $x+y\sqrt C$ with positive integral
coordinates and norm one. This uses the standard Pell group theorem, e.g.
[Mathlib, pinned Pell source](https://github.com/leanprover-community/mathlib4/blob/f897ebcf72cd16f89ab4577d0c826cd14afaafc7/Mathlib/NumberTheory/Pell.lean)
(`Pell.IsFundamental.eq_pow_of_nonneg`). Set $A=x^2-1=Cy^2$. Expanding
$(x+\sqrt A)^\ell=m+U\sqrt A$ gives $F=AU^2$ and
$U\equiv\ell x^{\ell-1}\pmod A$. Since $\gcd(x,A)=1$ every common
divisor of $A,U$ divides $\ell$. Also $F>A^\ell$ by the positive
binomial expansion of the second coordinate ($U\ge\ell x^{\ell-1}$).

If $\ell=2$, $F=4(A+1)A$. Primes of $C$ cannot divide $A+1$,
so $W_C\mid4A$. V1.3 contradicts the test. For odd $\ell$,
V1.2 gives $W_C\le A\ell^{e_\ell}$. Legendre's bound and the decrease
of $\log u/(u-1)$ on $u>1$ give $\ell^{e_\ell}\le3^{n/2}$.
Now $F>27^n$ from $n=100$ on (check $100!>27^{100}$, then induct).
Hence $W_C<F^{1/3}3^{n/2}<F^{1/2}$, also impossible.

**Lean:** [`Brocard.Orders.finite_primitivity`](../lean/Brocard/V/FinitePrimitivity.lean) The proof allows equality at the support threshold.

### V1.6 Exact interval check

With $C=B$, the inequality $W^2>4F$ holds for $3\le n\le10^7$.
The only failures in $1\le n\le10^7$ are 1 and 2.
[Code](../scripts/v_carry_mass.py) · [Tests](../tests/test_v_carry_mass.py)

```sh
python scripts/v_carry_mass.py --limit 10000000
```

Both methods lower-bound $2\log_2 W-\log_2 F$ by summing $e_p\log_2 p$
with positive sign for $c_p>0$ and negative sign otherwise. The first
maintains the valuations of $F,B$ from a smallest-prime-factor sieve,
using $B(n)/B(n-1)=n$ for odd $n$ and $4/n$ for even $n$. Integer bit
lengths of $p^{16}$ enclose the logarithm. Unresolved comparisons use
$W=\gcd(F,B^n)$ since $e_p\le n$. The second sweeps the multiples of
each prime, recomputes Legendre sums and odd quotients, and accumulates
the changes across $n$. It uses $p^9$ and direct products for unresolved
comparisons. The script compares the answers at **every** index.

### V1.7 Fundamental units in the binomial order

**Plain statement:** For $4\le n\le10^7$ and for all sufficiently large $n$,
a Brown unit is fundamental in $\mathbb Z[\sqrt B]$. In these ranges a Brown
index is equivalent to the fundamental unit having second coordinate $h!$.

**Proof idea:** V1.4 gives $W^2/F=F^{2\log2-1+o(1)}\to\infty$.
Apply V1.5 and, separately, V1.6. Below 100, P3 leaves only
$(B,h!,m)=(6,2,5),(30,2,11),(140,6,71)$. Direct substitution of each
positive smaller coordinate gives no square. Conversely V1.1 suffices.
There is no explicit start for the asymptotic range here.

For example at $n=7$, $71+12\sqrt{35}=(6+\sqrt{35})^2$ but
$71+6\sqrt{140}$ is fundamental in the smaller order. At $n=10$,
$B=252$ and $127+8\sqrt{252}$ has norm one with $8<5!$, so the test
excludes this index. Computing a fundamental unit can itself be expensive.

### V1.8 How much of the conductor is necessary?

**Plain statement:** For each fixed $0<\eta<1/2$ and all sufficiently
large $n$, if there is a Brown unit then it is fundamental in
$\mathbb Z[d\sqrt D]$ for all but at most a fraction
$2^{-n^{1/2-\eta}}$ of the positive divisors $d\mid f$. This statement
uses ordinary counting of divisors. It need not include $d=1$.

**Proof idea:** In $\mathbb Z[\sqrt D]$ an odd prime divisor of the index
is impossible eventually by the odd part of V1.5's argument, since
$\log W_D/\log F\to1/2$ by V1.4 and $1/2>1/3$. If the index is one,
the conclusion follows in every suborder containing the unit. Otherwise
it is a power of two. Write its unique positive norm-one square root as
$x+y\sqrt D$. Then $F=4x^2Dy^2$ and $s=2xy$.
All odd-exponent blocks divide $Dy^2$ except for the possible loss of a
factor 4 at 2, because $x$ is coprime to $Dy^2=x^2-1$. Thus

$$
W_D/4\le Dy^2<\sqrt F,
 \qquad
 \sum_{p\nmid D}v_p(y^2)\log p=o(\log F).
$$

Indeed the latter sum is at most $\log(4Dy^2/W_D)$.

Choose $\max(1/3,1/2-\eta)<a<b<1/2$. Among $n^a<p\le n^b$,
the primes with $c_p=2$ carry weight $(b-a)/4+o(1)$ by the two-digit
case of V1.4. Each has $p\parallel f$, $p\nmid D$. If $p\mid y$
its entire block divides $y^2$, costing part of the negligible sum above.
Thus a positive fraction of $\log F$ in this band comes from primes
$p\mid x$, $p\nmid y$. Each costs at most $O(n^{1-a}\log n)$ by Legendre,
so there are $\gg n^a\ge n^{1/2-\eta}$ such primes for large $n$.
A divisor $d$ containing even one of them prevents the square root from
belonging to $\mathbb Z[d\sqrt D]$. The index there divides the original
power of two, so failure to contain the square root forces index one.
Exactly half the divisor choices omit each of these distinct exponent-one
primes, independently by unique factorization. Multiplication proves the bound.

The outstanding problem is to rule out even the fundamental solution at
the prescribed height. A regulator lower bound exceeding
$\operatorname{arsinh}\sqrt F$ in a single such order would suffice.
Merely passing to a smaller order can turn a proper power into a generator,
as $n=7$ demonstrates. No inference to the maximal order follows.

### V1.9 Exact count of the odd quotients

**Plain statement:** For every prime $p$ and integer cutoff $b$ above
$\lfloor\log_p n\rfloor$ with $n\ge1$,

$$
v_p(n!)=2v_p(\lfloor n/2\rfloor!)+
 \sum_{1\le i<b}\big(\lfloor n/p^i\rfloor\bmod 2\big).
$$

**Proof idea:** In each term of Legendre's formula divide the quotient
by two with remainder. The integer divisions by two and by $p^i$ commute.

**Lean:** [Brocard.Carries.carry_count](../lean/Brocard/V/CarryCount.lean)
also allows zero with Mathlib's natural logarithm convention.
