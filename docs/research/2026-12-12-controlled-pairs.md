# Changing the order of a hypothetical Brown unit

**Informal AI mathematics, 12 December 2026.** The [claim index](../../INDEX.md)
records the review status. The deductions below do not use abc, the
announcement hypotheses, a search for Brown indices or an asymptotic onset.

Suppose $n\ge4$ and $n!+1=m^2$ with $m>0$. How does the exponent of
$m+\sqrt{n!}$ change when we enlarge the order at the top of the binomial
chain? Two conclusions hold at a **single** such $n$.

* On the way to the squarefree radicand only the last copy of each
  conductor prime can matter. If the set of primes in the radicand
  itself stays unchanged, the relative index is one or three. Section 2
  specifies exactly when three is possible.
* For every even radicand, a square root has odd first coordinate.
  Combining the [PRO-03](2026-12-12-pro-03-binomial-pell.md) support
  test with the odd branch of [PRO-04](2026-12-12-pro-04-square-neighbor.md)
  gives two inequalities in $n$ that suffice for primitivity in
  **all** such orders at once.

Two integer calculations agree on both inequalities at every
$4\le n\le10\thinspace000$. They also check the individual orders in PRO-03
Experiment H through 500 and settle its four remaining implications.
The computations concern necessary conditions. At least two
of the actual changes of order in that experiment have index two.

## 1. Divisibility of the integer-coordinate exponent

Write

$$
F=n!=Ds^2,\qquad k=\lfloor n/2\rfloor,\quad L=k!,\qquad
 C=F/L^2=Df^2,\quad s=fL,\qquad e_p=v_p(F),
$$

with $D$ squarefree. The integer $C$ is $\binom{2k}k$ for even $n$
and $(2k+1)\binom{2k}k$ for odd $n$. In either case it is even by
$\binom{2k}k=2\binom{2k-1}{k-1}$. At a solution $F=m^2-1$ lies
strictly between consecutive squares, so $D>1$.

Let $E_d$ be the group of totally positive units in $\mathbb Z[\sqrt d]$.
For $d=Dc^2$ it consists of the members of $E_D$ with coefficient of
$\sqrt D$ divisible by $c$. The inverse is the conjugate. Write

$$
U=m+s\sqrt D=\eta^H,\qquad \eta^j=X_j+Y_j\sqrt D
$$

for the generator $\eta>1$ of $E_D$. Under the solution premise,
existence of a generator follows by minimizing among the units in
$(1,U]$. There are finitely many by the bound on their integral traces,
and division by powers of the least one proves generation. All exponents
here use the indicated integer coordinates. The maximal order can be
larger.

**Exponent bound.** For every prime $q$ and $a\ge1$,

$$
q^a\mid H\ \Longrightarrow\ 2aq\le n.
 \qquad\text{In particular}\qquad H\mid L.                    \tag{1}
$$

The divisibility follows since $v_q(H)\le\lfloor k/q\rfloor\le v_q(k!)$.
The elementary proof below makes the local consequences independent
of a global classification of the possible exponents.

For $a=1$, the case $q=2$ follows from $n\ge4$. For odd $q\mid H$
write $\eta^{H/q}=x+y\sqrt D$, $A=Dy^2=x^2-1$ and expand

$$
(x+\sqrt A)^q=m+T_q\sqrt A,\qquad F=AT_q^2,\qquad
 T_q\equiv qx^{q-1}\pmod A.                                  \tag{2}
$$

The positive integer $T_q>1$ is odd. If $x$ is odd only the first
term of the coefficient is odd, and if $x$ is even only the last is.
Take a prime $\ell\mid T_q$. Since $\ell^2\mid F$, we have $2\ell\le n$.
If $\ell\mid A$, (2) forces $\ell=q$. Otherwise $x+T$ in
$\mathbb F_\ell[T]/(T^2-A)$ has norm one and is nonscalar, but its
$q$-th power is scalar. Its class modulo the two scalar signs has order
$q$, which divides $(\ell-(A/\ell))/2\le\ell$. Here $(A/\ell)$ denotes
the Legendre symbol. To see the group size, the solutions of
$X^2-AY^2=1$ other than $(-1,0)$ are parametrized by
$u=Y/(X+1)$ with $1-Au^2\ne0$, giving
$X=(1+Au^2)/(1-Au^2)$ and $Y=2u/(1-Au^2)$.
Thus $q\le\ell$ in all cases.

For $a\ge2$ suppose $n<2aq$. The first coordinate of $\eta$
is at least two, so $\eta\ge2+\sqrt3>7/2$ and

$$
(7/2)^{q^a}<\eta^{q^a}\le U<2\sqrt{F+1}\le(2aq)^{aq}.
$$

The last inequality uses $F+1\le(2aq)^{2aq-1}$ and $2aq\ge8$.
In the following three ranges we have
$(7/2)^{q^{a-1}}\ge(2aq)^a$, a contradiction after raising to $q$.

| Prime | Starting $a$ | Initial comparison |
|---|---:|---|
| $q=2$ | 5 | $(7/2)^{16}>20^5$ |
| $q=3$ | 3 | $(7/2)^9>18^3$ |
| $q\ge5$ | 2 | $(7/2)^5>20^2$, then $7/2>((q+1)/q)^2$ |

To advance $a$ by one, raise the comparison to $q$ and use
$(2aq)^{aq-a-1}\ge8^{a-1}\ge2^{a+1}\ge(1+1/a)^{a+1}$.
For the remaining $(q,a)=(2,2),(2,3),(2,4),(3,2)$ the direct bound
$(7/2)^{2q^a}>4((2aq-1)!+1)$ holds in each case. This proves (1).

## 2. First returns and the last copy of a conductor prime

Let $\rho(u)$ be the first positive $j$ with $u\mid Y_j$, for $u\mid s$.
We have $\rho(1)=1$. By group membership the returning exponents are
exactly the multiples of $\rho(u)$, so $\rho(u)\mid H$ and the return
at a least common multiple is the least common multiple of the returns.
For $p\mid s$ put $r_p=\rho(p)$ and $z_p=v_p(Y_{r_p})$. The lifting
calculation of PRO-03-L4 gives

$$
v_p(Y_H)=z_p+v_p(H/r_p).
$$

Indeed once $p$ divides the coefficient, the first coordinate is a unit
modulo $p$. Raising to a power prime to $p$ preserves the valuation
by the linear term in the binomial expansion. Raising to $p$ gains
exactly one digit. For odd $p$ all higher terms have larger valuation
than the linear term, and at two the new coefficient is $2XY$.
Together with $Y_H=s$ and (1) this gives

$$
z_p=v_p(f)+v_p(L)-v_p(H)+v_p(r_p)
       \ \ge\ v_p(f)+v_p(r_p).                                \tag{3}
$$

For every $g\mid f$ set $d_g=C/g^2$ and $R(g)=[E_{d_g}:E_C]$.
By (3), for every $u\mid f$,

$$
\rho(u)=\rho(\operatorname{rad}u)=\operatorname{lcm} _ {p\mid u}r_p,
 \qquad R(g)=\frac{\rho(f)}{\rho(f/g)}.                       \tag{4}
$$

Here $\operatorname{rad}u$ is the product of its distinct prime divisors
and an empty least common multiple is one.
Indeed a return modulo $p$ already returns modulo the full power of
$p$ in $f$. Also $E_{d_g}=\langle\eta^{\rho(f/g)}\rangle$. Hence
two choices of $g$ leaving the same primes in $f/g$ give the same
unit group. A partial decrease of a positive exponent cannot change it.

**Preserving radicand support.** Suppose every prime of $C$ still
divides $d_g$. A prime lost from $f/g$ must then divide $D$. At an
odd prime $p\mid\gcd(f,D)$ write $\eta=X+Y\sqrt D$. If $p\mid Y$
then $r_p=1$. Otherwise $r_p=p$ by $Y_j\equiv jX^{j-1}Y\bmod p$.
For $p\ge5$ this would give $z_p=1$ by expanding $Y_p$. The linear
term has valuation one, each interior term has both a binomial factor
divisible by $p$ and a factor $D$, and the last has $D^{(p-1)/2}$.
This contradicts (3). At $2\mid\gcd(f,D)$,
odd $Y$ gives odd $X$ and $(r_2,z_2)=(2,1)$, again impossible.
At $3\mid\gcd(f,D)$ the last term can cancel the linear term.

It follows that $R(g)=1$ except precisely when

$$
3\mid\gcd(f,D),\quad 3\nmid f/g,\quad r_3=3,\quad
 3\nmid\rho(f/g).                                             \tag{5}
$$

In this case $R(g)=3$ by (4). In particular $z_3\ge v_3(f)+1$
is necessary there. Since $3\nmid Y$ and
$Y_3=Y(3+4DY^2)$, this also requires $D\equiv6\bmod9$.
These are conditional statements at a solution, including the case
where $U$ is already a proper power in $E_C$.

The exception matters for the algebra. With **nonfactorial** input
$F=6\cdot198^2$, take $D=6$, $f=3$ and $L=66$. The least unit is
$5+2\sqrt6$ since coefficient one fails. Its first three coefficients
are $2,20,198$, and its cube is $485+198\sqrt6$.
The change from radicand 54 to 6 preserves the primes and has index three.

**Joint changes.** Even without (3), the quotient formula in (4) and
the least common multiple law give

$$
\gcd(R(g_1),R(g_2))=R(\gcd(g_1,g_2)).                         \tag{6}
$$

Indeed $\operatorname{lcm}(f/g_1,f/g_2)=f/\gcd(g_1,g_2)$.
Thus changes at distinct single primes have pairwise coprime indices.
At a fixed $n$ at most one can have even index, whatever the number
of even local bounds. Joint removal can introduce prime factors absent
from both individual indices. For $D=2$ the generator is
$\eta=3+2\sqrt2$ since coefficient one fails. Its first six coefficients are
$2,12,70,408,2378,13860$, giving $\rho(3)=2$, $\rho(11)=\rho(33)=6$.
With $f=33$ and $L=420$ the individual indices are $1,3$ and the joint
index is $6$. Here the nonfactorial target is $F=2\cdot13860^2$.
Keeping that target but taking $f=9$ and $L=1540$ gives
$\rho(9)=6>\rho(3)=2$. In this case $H=6\nmid L$ and even
a partial decrease from $9$ to $3$ changes the group. Thus the
first equality in (4) needs more than general Pell theory.

## 3. The four unresolved controlled pairs

A **controlled pair** consists of $n\ge4$ and an odd prime $p$ with
$p^2\parallel C$. Put $d=C/p^2$. The scalar return in $E_d$ modulo $p$
gives

$$
r=R(p)\mid M_p=\frac{p-(d/p)}2.                              \tag{7}
$$

This is the norm-one group count in §1. The map from $E_d$ to that
group modulo scalars has kernel $E_C$.

Let $a=[E_C:\langle U\rangle]$. Then
$[E_d:\langle U\rangle]=ar$. This distinction gives two different
rules for using [PRO-03-L7 and L10](2026-12-12-pro-03-binomial-pell.md).

1. Write $\gamma$ for the generator of $E_d$. At $r>1$ let $B_r$
   be the coefficient of $\sqrt d$ in $\gamma^r$. The coefficient
   in $\gamma$ is prime to $p$, since otherwise $\gamma\in E_C$.
   Thus $v_p(B_r)$ is also the Lucas sequence depth of L7. Since
   $U=(\gamma^r)^a=m+pL\sqrt d$, lifting gives
   $v_p(B_r)=1+v_p(L)-v_p(a)$. The L7 depth formula holds when
   $p\nmid a$, in particular when $a=1$. At $f=3$ in the same
   $\sqrt2$ example, take $U=(3+2\sqrt2)^6$ and $L=4620$.
   Here $r=2$, $a=3$, $v_3(12)=1$ and $v_3(3L)=2$.
2. Every prime $q\mid r$ makes $U$ a $q$-th power in $E_d$
   **for every $a$**. Therefore excluding such powers for all
   $q\mid M_p$ forces $r=1$ without assuming top-order primitivity.
   This alone leaves $a$ undetermined.

### Restricting the odd capacity to the order

More generally take $F=dt^2$ with $d$ even. A square root
$x+y\sqrt d$ of $U$ in $E_d$ gives

$$
x^2-dy^2=1,\quad x\text{ odd},\quad
 t=2xy,\quad F=\Phi(x),\qquad \Phi(X)=4X^2(X^2-1).
$$

For each odd prime $\ell\mid x$ we must have $\ell\nmid d$,
$2v_\ell(x)=e_\ell$ and $(-d/\ell)=1$. Indeed $dy^2\equiv-1\bmod\ell$
and $x$ is coprime to $x^2-1$. Define

$$
K(d)=\prod_{\substack{\ell\le n\ \mathrm{odd\ prime}\\
      \ell\nmid d,\ e_\ell\ \mathrm{even},\ (-d/\ell)=1}}\ell^{e_\ell/2}.
$$

Thus $x\mid K(d)$ and $\Phi(K(d))\ge F$ is necessary by monotonicity on
the positive integers. For $\ell\nmid d$ in this product, $d$, $D$
and $F/\ell^{e_\ell}$
differ modulo $\ell$ only by nonzero square factors. This is precisely
the odd product $V_n$ of [PRO-04-L6](2026-12-12-pro-04-square-neighbor.md)
with all primes dividing $d$ removed. In particular

$$
K(C/p^2)=
 \begin{cases}
 K(C)p^{e_p/2},&2\mid M_p,\\
 K(C),&2\nmid M_p .
 \end{cases}                                                 \tag{8}
$$

Here $e_p$ is even and $(-d/p)=1$ exactly when $p\equiv(d/p)\bmod4$.
When $r$ is even and $a$ odd the square root in $E_d$ lies outside
$E_C$, so $p\nmid y$. Then $2xy=pL$ forces the whole factor $p^{e_p/2}$
into $x$. The **exclusion** by $\Phi(K(d))<F$ needs no assumption on $a$.

Write $W_d=\prod_{\ell\mid d}\ell^{e_\ell}$ over primes.
Experiment H uses the strict tests

$$
W_d^2>4F\quad(q=2),\qquad
 (W_d/q^{\lambda_q})^q>F\quad(q\ge3),\qquad
 \lambda_q=e_q\mathbf1_{q\mid d}.                             \tag{9}
$$

The square test follows from $W_d\mid4(x^2-1)$ at a square, since
$F=4x^2(x^2-1)$ and $x$ is coprime to $d$.
The odd tests follow from (2) as in §4 below. The restricted
square test subsumes the first one since $K(d)^2\le F/W_d$.
If $W_d^2>4F$ then $\Phi(K(d))<4F^2/W_d^2<F$.

For $4\le n\le500$ the two methods in §5 agree on all 834 pairs.

| Test | Count |
|---|---:|
| $M_p=1$ | 57 |
| $M_p>1$ and (9) passes at every prime divisor | 773 |
| Still unresolved by (9) | 4 |
| $W_d^2>4F$ on its own, across all pairs | 826 |
| Even $M_p$ | 428 |
| Even $M_p$ and $\Phi(K(d))<F$ | 428 |

The first three rows form a partition. In each of the four remaining
pairs $M_p=2$. The two right columns give the binary lengths of the
actual integers compared.

| $(n,p)$ | $K(d)$ | $\Phi(K(d))$ | $F$ |
|---|---|---:|---:|
| $(26,5)$ | $3^5\cdot5^3$ | 62 | 89 |
| $(113,3)$ | $3^{27}\cdot13^4\cdot43\cdot53$ | 277 | 613 |
| $(240,5)$ | $5^{29}\cdot17^7\cdot29^4\cdot37^3\cdot53^2\cdot97\cdot101$ | 625 | 1557 |
| $(241,5)$ | $5^{29}\cdot7^{19}\cdot19^6\cdot23^5\cdot29^4\cdot53^2\cdot89\cdot97\cdot103\cdot109$ | 907 | 1565 |

Consequently at a hypothetical solution in this range all controlled
enlargements have $R(p)=1$. The actual $R(3)$ at $n=16$
and $R(5)$ at $n=26$ are both two. The larger generators are
$13311+352\sqrt{1430}$ and $645+\sqrt{416024}$. Their return depths
are three and one against L7 targets three and three. The first
passes that depth check despite having the wrong coefficient.
The second is one of the four pairs above. An independently certified
nontrivial index combined with the conditional conclusion excludes
the corresponding Brown configuration.

## 4. A simultaneous test for every even radicand

Define

$$
\begin{aligned}
 P&=\prod_{\substack{\ell\ \mathrm{odd\ prime}\cr e_\ell\ \mathrm{odd}}}
           \ell^{e_\ell},&
 Q&=\max\big(\lbrace1\rbrace\cup\lbrace\ell^{e_\ell}:\ell\mid P,\ \ell\text{ prime}\rbrace\big),\\
 B&=2^{e_2}P/Q,&
 V_n&=\prod_{\substack{\ell\le n\ \mathrm{odd\ prime}\\
         e_\ell\ \mathrm{even},\ (-D/\ell)=1}}\ell^{e_\ell/2}.
 \end{aligned}
$$

**Sufficient criterion.** At any $n\ge4$, if

$$
B^3>F,\qquad \Phi(V_n)<F,                    \tag{10}
$$

then at a Brown solution $U$ generates $E_d$ for **every** representation
$F=dt^2$ in positive integers with $d$ even. In particular this covers
every $g\mid f$ for which $C/g^2$ is even, including every odd $g$.

To prove this, fix any such $d$. Section 3 excludes squares by
$K(d)\le V_n$. Suppose instead that $U=(x+y\sqrt d)^q$ for some odd
prime $q$. In (2) put $A=dy^2=x^2-1$. Every prime of $d$ divides
$A$, and $\gcd(A,T_q)\mid q$. Consequently every full block
$\ell^{e_\ell}$ with $\ell\mid d$, $\ell\ne q$, divides $A$.
The prime two and all primes of $P$ necessarily divide $d$.
Losing at most one odd block leaves $A\ge B$. But
$T_q\ge qx^{q-1}>A^{(q-1)/2}$ gives $F>A^q\ge B^3$,
a contradiction. This excludes every prime divisor of
$[E_d:\langle U\rangle]$.

Both bounds use the smallest possible even radicand
$\delta=D$ for even $D$ and $\delta=4D$ for odd $D$. In the second
case $s$ is even since $e_2\ge3$. Thus $\delta$ is available,
$K(\delta)=V_n$, and $\delta$ has exactly the obligatory prime support.
At a solution satisfying (10), $H\mid2$. Indeed $\eta^2$ belongs to
$E_\delta$ since squaring $X+Y\sqrt D$ gives coefficient $2XY$,
and $E_\delta$ is generated by $U=\eta^H$.

More precisely $H=2$ exactly when $(m+1)/2=u^2$ for some integer
$u>0$, necessarily even under (10). A square root forces the displayed
square. Conversely $F=4u^2(u^2-1)$ implies $\gcd(u,D)=1$ by valuations,
including at two, so $2u\mid s$ and $u+(s/(2u))\sqrt D$ is the root.
If $u$ were odd, the same divisibility and sign argument as in §3
would give $u\mid V_n$, impossible. At $n=7$ one has
$71+12\sqrt{35}=(6+\sqrt{35})^2$ while $71+6\sqrt{140}$ is
fundamental. This explains the qualification on even radicands.
These statements concern the orders with integer coordinates only.

### Exact extrema for a given number of deletions

The same calculation gives a pointwise test even if (10) is
inconclusive. Fix $j\ge0$. Allow those $g\mid f$ for which $d_g$ is
even and at most $j$ primes disappear from the support of $C$.
List the blocks $\ell^{e_\ell}$ for **odd** primes $\ell\mid C$ with
$e_\ell$ even in decreasing order $A_1,A_2,\ldots$. Separately list the
square roots of the blocks on that list with $(-D/\ell)=1$ in
decreasing order $J_1,J_2,\ldots$. Extend both lists by ones. Then

$$
\begin{aligned}
 B_j&=\min_{g,\ q\ \mathrm{odd\ prime}}\frac{W_{d_g}}
                 {q^{e_q\mathbf1_{q\mid d_g}}}
      =\frac{W_C}{(A_1\cdots A_j)\max(Q,A_{j+1})},\\
 K_j&=\max_g K(d_g)=K(C)J_1\cdots J_j.
 \end{aligned}
\tag{11}
$$

Every listed prime has positive even valuation in $C$. Deleting
any subset is possible by taking the full corresponding powers in $f$.
No other primes can disappear while $d_g$ stays even.
For the first line at most $j$ listed blocks can be deleted.
The exceptional prime $q$ then removes at most one further listed
block or one obligatory odd block. The largest possible product
lost is therefore the greater of $A_1\cdots A_{j+1}$ and
$A_1\cdots A_j Q$. Either value is attainable by deleting the
first $j$ available blocks and choosing the exceptional prime accordingly,
using a prime outside the support for a factor of one. For the second
line only a deleted block with positive character increases $K(d_g)$,
by its square root. This proves both extrema separately.

Thus $B_j^3>F$ and $\Phi(K_j)<F$ suffice simultaneously for all these
orders. The two extrema may use different deletions. Once the first
list is exhausted, (11) gives exactly $B,V_n$ from (10).

## 5. Reproduction, controls and scope

The [script](../../scripts/arithmetic/controlled_pairs.py) checks (10)
for $4\le n\le10\thinspace000$. It separately checks every controlled pair
through 500. From the repository root with its Python 3.14 environment,
run the following commands.

~~~sh
python -IBO scripts/arithmetic/controlled_pairs.py
python -IB -m pytest -q -p no:cacheprovider tests/test_controlled_pairs.py
~~~

Both methods use exact integers. The script checks equality for each
$n$, including its factorial, all valuations, eligible primes, products,
decisions and the ordered list of pairs. For each pair it compares
$d,M_p,W_d$, the prime divisors tested, the unresolved subset, all
eligible half-exponents and the product. A mismatch or an inconclusive
combined test raises an error even with `-O`.

* **Direct products.** Trial division supplies primes. Recompute $F$
  with the factorial function, use Legendre sums for valuations and
  Euler's criterion on $-D$ for eligibility. Form $B$ directly from
  odd-exponent blocks and the power of two. Divide $F$ by $L^2$,
  check exact square divisibility for each odd prime and recompute
  the support and symbols from $d$. Test (9) after dividing out
  the exceptional block.
* **Cumulative products.** Sieve primes and tabulate the nonzero
  squares by multiplication. Factor each successive multiplier at
  the active primes. Maintain $F/\ell^{e_\ell}$ modulo $\ell$
  by multiplying the stripped parts, starting at $(\ell-1)!\equiv-1$
  by pairing inverses. Divide $F$ by the product of all optional
  blocks and $Q$ to get $B$. Compare $B^2$ with $F/B$ and
  $(2V_n^2-1)^2$ with $F+1$. Identify each $v_p(C)$ by counting odd
  Legendre quotients, since $\lfloor n/p^i\rfloor-2\lfloor k/p^i\rfloor$
  is the parity of $\lfloor n/p^i\rfloor$. Obtain $M_p$ by enumerating the
  norm-one pairs using the stripped $p$-unit in the square class of $d$.
  Divide away unsupported blocks for $W_d$, use (9) with the exceptional
  factor moved to the right, and restrict the global list for $K(d)$.

The full script output on CPython 3.14.6 was

~~~text
n=4..10000 both uniform tests passed at 9997
n=4..500 pairs=834 coarse=826 even_bound=428
automatic=57 additional=773 unresolved=4
square exclusions=834 including all 428 even bounds
n p M (prime, half-exponent) bits(Phi(K)) bits(F)
26 5 2 ((3, 5), (5, 3)) 62 89
113 3 2 ((3, 27), (13, 4), (43, 1), (53, 1)) 277 613
240 5 2 ((5, 29), (17, 7), (29, 4), (37, 3), (53, 2), (97, 1), (101, 1)) 625 1557
241 5 2 ((5, 29), (7, 19), (19, 6), (23, 5), (29, 4), (53, 2), (89, 1), (97, 1), (103, 1), (109, 1)) 907 1565
~~~

All 18 [tests](../../tests/test_controlled_pairs.py) passed. They enumerate
all even radicands through ten, compare (11) with direct enumeration at small
inputs, check the H counts and both actual index-two examples, and
inject discrepancies and inconclusive results. With
$F=288$, $C=18$, $p=3$, $L=4$ the identity
$17+12\sqrt2=(3+2\sqrt2)^2$ gives $K(2)=3$ and $\Phi(3)=288$.
Equality must survive. The ramified example in §2 checks that a
genuine cube can also survive its own test. Neither synthetic target
is a factorial.

### Relation to the existing results

* [V1.5–8](../../branches/V-carry-orders.md) and
  [V1.16–27](../../branches/V-binomial-returns.md) supply the support,
  return and primitivity framework. V1.7 supplies $a=1$ through
  $10^7$ and separately for all sufficiently large $n$. V1.24 concerns
  even and odd radicands with few support deletions eventually.
  Equation (10) covers arbitrarily many deletions at a single index
  when two numerical conditions hold and the radicand stays even.
  [V1.14–15](../../branches/V-recursive-descent.md) consider the cost
  of **adding** primes to pass the older support threshold. Equation
  (11) optimizes two different bounds at fixed deletion count.
* [A6.37](../../ai/A6.37.md) and [A6.48–50](../../ai/A6.48.md)
  already use scalar orders, exact depths and ramified primes.
  The implication from (1) to (3) and (4) makes the dependence on
  complete conductor powers explicit. The [square-root placement
  rule](2026-12-12-period-and-support.md) gives the precise orders
  containing that root once the square upper neighbor is known.
* The parity-only capacity appears in [A6.19](../../ai/A6.19.md).
  The sign is in [B8.32](../../ai/B8.32.md),
  [PRO-02-L9](2026-12-12-pro-02-fundamental-unit.md) and PRO-04-L6.
  PRO-04-L9 already reports no odd-parity capacity survivors through
  $10\thinspace000$. Section 3 uses its sign test inside each particular order.
  Section 4 pairs that test with a uniform odd-prime inequality.
* [A6.94](../../ai/A6.94.md) gives an eventual maximal-order exponent
  bound. The [signed exponent argument, §3](2026-12-12-signed-exponents.md)
  gives the stronger all-index restriction that the maximal-order
  exponent divides six. **If that result is used**, $H\mid6$ by
  subgroup inclusion. Then $r\mid\gcd(6,M_p)$ in §3. Since all
  $R(p)$ divide $H$ and are pairwise coprime by (6), at most two
  distinct primes can have $R(p)>1$ at one solution.
  In the depth formula of §3 with $r>1$ a correction is possible only for
  $p=3$, $r=2$, $a=3$, $H=6$. The conclusions through (11) do
  not require this additional input.

For comparison, taking the asymptotic estimate
$\log W_D\sim\frac12\log F$ from V1.4 gives $\log B\sim\frac12\log F$.
Indeed $e_2\log2=O(n)$ and $\log Q=O(n)$ by
$e_\ell\le n/(\ell-1)$. This gives the first inequality of (10)
eventually without a numerical onset. The second still needs pointwise
control beyond the finite experiment. A heuristic model for the signs
in $V_n$ gives no bound at a prescribed $n$. The finite checks
do not extend a search range for Brown indices.

## 6. A smaller common exponent by looking at the last power

There is a useful sharpening of (1). With exactly its hypotheses,

$$
q^a\mid H \quad\Longrightarrow\quad 4q^a-2\le n
        \qquad(q\ {\rm prime},\ a\ge1).                         \tag{12}
$$

In particular

$$
H\ \mid\ J=\operatorname{lcm}\big(1,\ldots,
                    \lfloor(n+2)/4\rfloor\big)\ \mid\ L .
$$

We still use only integer coordinates and no search threshold.

Let $w=\eta^{H/q^a}$ and $w^{q^{a-1}}=x+\sqrt A$,
where $A=Dy^2=x^2-1$ with $y$ a positive integer.
Use the coefficient $T_q$ of (2) for the last power. With one
exception it has an **odd** prime divisor $\ell\ne q$.

* For $q\ge5$, $T_q$ is odd and $T_q>q$. Reduction modulo $q$
  gives $A^{(q-1)/2}$ and when $q\mid A$ one has $v_q(T_q)=1$.
  Indeed the leading term $qx^{q-1}$ has valuation one and all
  other terms have valuation at least two.
* For $q=3$, $T_3=(2x-1)(2x+1)$ with coprime odd factors greater
  than one. At least one contributes such a prime.
* For $q=2$ and $a\ge2$, $x$ is odd, being the first coordinate
  of a square of norm one. Then $T_2=2x$ with $x>1$.
* For $q=2,a=1$ the desired $n\ge6$ follows from
  $F=4x^2(x^2-1)$, which has valuation at least four at two.

In the first three cases $\ell\nmid A$ by (2). The class of
$w^{q^{a-1}}$ modulo $\ell$ is nonscalar since $\ell\nmid y$.
The next power is scalar since $\ell\mid T_q$. Thus the class
of $w$ in the norm-one group modulo the two signs has order
exactly $q^a$. The order of that group is $(\ell-(D/\ell))/2$
by the count in §1. Consequently $\ell\ge2q^a-1$. As
$\ell^2\mid F$, inequality (12) follows.

In (3) the lower bound consequently improves to
$z_p\ge v_p(s/J)+v_p(r_p)$ for every $p\mid s$.
Thus **every** divisor $u$ of $s/J$ satisfies
$\rho(u)=\rho(\operatorname{rad}u)$ by the argument of (4).
This covers the whole earlier range since $f\mid s/J$.
