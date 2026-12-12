# How long a period, and how large a change of order?

[PRO-02](2026-12-12-pro-02-fundamental-unit.md) disposes of
continued fractions of period at most two for its two coefficient
identities. [PRO-03](2026-12-12-pro-03-binomial-pell.md) asks how
much of the top conductor one can remove while retaining primitivity.
We give quantitative restrictions on **one actual index** from both
viewpoints. Everything here is informal AI mathematics.

## 1. Period paid for by a single exponent

Let $n\ge7$, $F=n!=Ds^2$ with $D>1$ squarefree. Let $\eta>1$ be
the least totally positive unit greater than one in the maximal
order of $\mathbb Q(\sqrt D)$. At a solution write
$m+\sqrt F=\eta^h$ and let $\ell$ be the ordinary period length
of $\sqrt D$. Then $\ell$ is even and
$$
       4F < 16^{ht}(n2^{n+1})^{h(\ell+E)/2},                     \tag{1}
$$
where $t\le\ell/2+1$ and $E\le\ell/9+O(1)$ are explicit cycle
parameters defined below.
In particular, at any solution beyond the three known ones:

| Search input | If $h=1$ | If $h=2$ |
| --- | ---: | ---: |
| [P4](../../ai/P4.md) only, $n>10^5$ | $\ell\ge28$ | $\ell\ge14$ |
| [P2.1](../../ai/P2.1.md), $n>10^9$ | $\ell\ge52$ | $\ell\ge26$ |

These rows use earlier search results precisely to bound $n$ from
below. No assertion about an effective onset of $h\le2$ enters.
Using [A6.94](../../ai/A6.94.md) only for the asymptotic assertion,
any sequence of Brown indices tending to infinity satisfies
$$
         \ell\ \ge\ \big(9/(10\log2)-o(1)\big)\log n .              \tag{2}
$$

### The reduced cycle

For $a=\lfloor\sqrt D\rfloor$ put $r=D-a^2$ and $U=2\sqrt D$.
Start at $x_0=a+\sqrt D$ and iterate
$x_{i+1}=1/(x_i-a_i)$ with $a_i=\lfloor x_i\rfloor$.
Both $x_i>1$ and $-1<x_i'<0$ hold, where the prime indicates
quadratic conjugation. This is immediate at zero and follows
at the next step by taking reciprocals. Write
$$
 x_i=(P_i+\sqrt D)/Q_i,\quad
 P_{i+1}=a_iQ_i-P_i,\quad Q_iQ_{i+1}=D-P_{i+1}^2
$$
starting at $P_0=a,Q_0=1$. The recurrences follow by
rationalization. They preserve integer coordinates by reduction
modulo $Q_i$. Moreover $0<P_i<\sqrt D$ by adding and subtracting
the conjugates, and $\sqrt D-P_i<Q_i<\sqrt D+P_i$.
There are finitely many such pairs. Given a successor $y$, its
reduced predecessor $d+1/y$ has $d=\lfloor-1/y'\rfloor$,
so there is no preperiod. After the first step this is also the
continued fraction of $\sqrt D$, giving the period $\ell$.
The sequence of complete quotients has the same least period as
the digits, since an infinite simple continued fraction determines
its value.

The product of the digit matrices
$\left(\begin{smallmatrix}a_i&1\\1&0\end{smallmatrix}\right)$ in
increasing order from 0 to $\ell-1$ takes $(x_0,1)^t$ to
$\Lambda(x_0,1)^t$ with $\Lambda=\prod x_i>1$, by applying the
rightmost factor first. Its bottom row shows
$\Lambda\in\mathbb Z[\sqrt D]$. The conjugate vector gives the
other eigenvalue, so the norm is $(-1)^\ell$. The prime
$3\bmod4$ in $(n/2,n]$ from [Erdős, §15](https://www.renyi.hu/~p_erdos/1935-10.pdf#page=19)
divides $D$, excluding norm $-1$ even for half-integral units by
the congruence $X^2\equiv-4\bmod p$. Thus $\ell$ is even and
$\eta\le\Lambda$. We need no identification of these two units.

### How often can the largest numerator recur?

Work cyclically on the least period. Let $t$ count the indices
with $P_i=a$. Reflection $R(x)=-1/x'$ satisfies $R(x_0)=x_1$
and $R(x_{i+1})=a_i+1/R(x_i)$. By uniqueness of the reduced
predecessor, $R(x_i)=x_{1-i}$. In particular
$R(x_{i+1})=(P_{i+1}+\sqrt D)/Q_i$. Thus if $P_i=P_{i+1}$
then $x_i=x_{-i}$, possible at at most two indices. Of the $t$
cyclic gaps between occurrences of $a$, at most two are 1,
giving $t\le\ell/2+1$.

### Charging each gap to its ends

Put $s_i=a-P_i$ and $H=\prod_{s_i>0}s_i$. Here $a\ge2$ by the
prime $3\bmod4$ cited above if that prime is at least 7. At $n=7$
this is immediate from $D=35$, and at larger $n$ that prime
exceeds 3. Count the cyclic gaps between occurrences of $P_i=a$
by $J,M,G$ for length 1, length 2 and length at least 3. Then
$$
     J\le2,\qquad J+M+G=t,\qquad z=J+2M+3G\le\ell .
$$
Each gap from $i$ to $i+g$ brings in two boundary denominators
$Q_i,Q_{i+g-1}$, with repetition for $g=1$. The product of these
pairs over all gaps is $r^t$ since $Q_{i-1}Q_i=r$ at each occurrence.
For $g=2$, the product of the pair is
$D-P_{i+1}^2\ge2a$. For $g\ge3$, use
$$
 \begin{split}
 Q_i Q_{i+1} &=r+s_{i+1}(2a-s_{i+1}),\\
 Q_{i+1}&\mid 2a-s_{i+1}-s_{i+2},\qquad
 Q_{i+1}\mid r+s_{i+1}s_{i+2}.
 \end{split}
$$
The first divisibility follows from the digit recursion and the
second by subtraction. Since $1\le s_{i+1},s_{i+2}<a$, we obtain
$$
       a<Q_i(r/s_{i+1}+s_{i+2})
               \le Q_i(r+\sqrt a)\sqrt{s_{i+2}} .
$$
The reverse argument at the other end uses $Q_{i+g-1}$ and
$\sqrt{s_{i+g-2}}$. These two interior positions can coincide,
but every position with $s_i>0$ enters with exponent at most one.
Consequently
$$
          r^t H\ \ge\ (2a)^M\big(a/(r+\sqrt a)\big)^{2G}.        \tag{3a}
$$

### The bounds

Multiplying around the cycle and using the adjacent denominator
products gives
$$
          \Lambda^2=\prod_i\frac{\sqrt D+P_i}{\sqrt D-P_i}.
$$
Each factor is less than $U/s_i$ for $s_i>0$, and less than
$U^2/r$ otherwise. Therefore
$$
        \Lambda^2 < U^\ell (U/r)^t/H.
$$
Write $\psi=t(J+G)/(t+2G)$ and $E=\max(J,\psi)$.
If $r\le\sqrt a$, use (3a) and $U<4a$ to bound the extra factor
by $2^M16^G U^J$. If $r\ge\sqrt a$, the bounds $H\ge1$ and
(3a) give two upper bounds
$$
            (U/r)^t,\qquad
            2^M64^G U^{t-M-2G} r^{2G}.
$$
Take their weighted geometric mean with weights
$2G/(t+2G)$ and $t/(t+2G)$. The power of $r$ cancels and the
power of $U$ is $\psi$. Since $M+6G\le4(t+2G)$, in all cases
$\Lambda^2<16^t U^{\ell+E}$.

For $k=\lfloor n/2\rfloor$ the integer $F/(k!)^2$ is the
central binomial coefficient at $2k$, multiplied by $n$ in
the odd case. Its squarefree part is $D$, so $4D\le n2^{n+1}$
for $n\ge7$. Using $(m+\sqrt F)^2>4F$ proves (1).

The counts also give the useful scalar identity
$$
 \psi=\frac{z+4J}{9}+
       \frac{4J^2+2JM-2M^2}{9(t+2G)}.
$$
The numerator on the right is at most $9J^2/2$ and $t+2G\ge z/2$.
For $z\le5$, $\psi\le t\le3$. For $z\ge6$,
$\psi\le(z+8)/9+4/z$, increasing in this range. Thus
$E\le\max(3,(\ell+8)/9+4/\ell)$ for $\ell\ge6$ and $E\le3$
for $\ell<6$.

For explicit comparisons use $n!>(n/e)^n$ by integrating $\log x$,
and $e<11/4$ by bounding the factorial series tail geometrically
after $1/4!$. For $n\ge10^5$ one has $1+\log_2 n<n/5000$,
as is checked first at $10^5$ and then by differentiation. At
the largest excluded even lengths or below, the bounds are

| Lower bound on $n$ | $h$ | Excluded $\ell$ through | Bound on $h(\ell+E)/2$ |
| --- | ---: | ---: | ---: |
| $10^5$ | 1 | 26 | 15 |
| $10^5$ | 2 | 12 | 15 |
| $10^9$ | 1 | 50 | 28.27 |
| $10^9$ | 2 | 24 | 28 |

In each case $ht\le26$ by $t\le\ell/2+1$. The right side
of (1) has binary logarithm less than
$n(h(\ell+E)/2+1/100)$, since $104+29n/5000<n/100$.
But $(4\cdot10^5/11)^{10}>2^{151}$ and
$(4\cdot10^9/11)^8>2^{227}$. This proves both rows of the first
table. Finally use A6.94 **first** to bound $h$ by 2 at sufficiently
large solutions. As $E\le\ell/9+O(1)$ and $t\le\ell/2+1$, (1)
then gives $h\ell\ge(9/(5\log2)-o(1))\log n$, proving (2).

## 2. Exactly where a square root enters

Put $k=\lfloor n/2\rfloor$, $C=F/(k!)^2=Df^2$. For **each**
divisor $g\mid f$, enlarge the order at the top of the binomial
chain by setting
$$
      d=C/g^2,\qquad t=g k!,\qquad \mathcal O(g)=\mathbb Z[\sqrt d].
$$
Suppose $n\ge4$ is Brown and put $\alpha=m+\sqrt F$, $b=(m+1)/2$.
All statements about powers here concern totally positive units.

* If $b$ is nonsquare, none of these orders contains a square root
  of $\alpha$.
* If $b=u^2$, put
  $g_*=\prod_{p\mid u}p^{v_p(f)}$. Then **for every divisor** $g$,
  $$ \alpha\text{ is a square in }\mathcal O(g)\iff g_*\mid g. \tag{3} $$
  In particular the fraction of these orders containing the root
  is $\prod_{p\mid u}(1+v_p(f))^{-1}$.

Indeed, the square of a totally positive unit $x+y\sqrt d$ with
integral coordinates has first coordinate $2x^2-1$. Conversely
the only possible positive root when $b=u^2$ has coordinates
$u,t/(2u)$, with $dt^2=4u^2(u^2-1)$. It belongs to $\mathcal O(g)$
exactly when $\gcd(u,d)=1$. Necessity follows from its norm, and
sufficiency from $d(t/2)^2=u^2(u^2-1)$ since $t$ is even. Each
prime of $u$ has even valuation in $F$, including 2 if $u$ is even.
So each such prime is absent from $D$, and removing it from $d$
costs its **whole** power in $f$. This proves (3) and the count.
At $n=7$ one gets $C=140$, $f=g_*=2$, $u=6$. The order $g=1$
misses the root and $g=2$ has it.

### The cost in factorial blocks

Let $W_z=\prod_{p\mid z}p^{e_p}$, $e_p=v_p(F)$. In the square case
take $d_*=C/g_*^2$. Then
$$
  W_D\mid W_{d_*},\qquad W_{d_*}\mid4(u^2-1),\qquad
  W_{d_*}<2\sqrt F .                                           \tag{4}
$$
This is also the even case of PRO-03-L10. It follows directly
from $p\nmid u$ for every $p\mid d_*$ and $F=4u^2(u^2-1)$.
Define $L=\log n$, $R=L^{3/4}$ for large $n$.
By [A7.9](../../ai/A7.9.md) with the $O(L^{-1/4})$ improvement
in [A7.13](../../ai/A7.13.md) we have
$\log W_D=\frac12\log F+O(nR)$. By [V1.4](../../ai/V1.4.md)
we have $\log W_C=(\log2+o(1))\log F$. Consequently
$$
 \log(W_{d_*}/W_D)=O(nR),\qquad
 \sum_{p\mid g_*}e_p\log p=(\log2-1/2+o(1))\log F.             \tag{5}
$$
The sum concerns the **deleted support**. This follows because
each prime of $g_*$ is deleted in full. By contrast
$\log g_*\le\log f=O(\sqrt n)$ since
$c_p=v_p(C)$ counts odd Legendre quotients by
[V1.9](../../ai/V1.9.md), so $p\mid f$ implies $p\le\sqrt n$,
$v_p(f)\log p\le L/2$, and $\pi(\sqrt n)=O(\sqrt n/L)$.

### The number of deletions

There is an absolute $C_0>0$ such that at every sufficiently large
solution with $b$ square,
$$
                   \omega(g_*)\ \ge\ \sqrt n\exp(-C_0 R).       \tag{6}
$$
In fact, for fixed $J>1$ look at the moving band
$$
              I=(\sqrt n e^{-JR},\sqrt n e^{-R}].
$$
For large $n$ exactly the first two Legendre quotients are nonzero
on $I$. We claim
$$
   \sum_{p\in I,\ c_p=2}e_p\log p
               =\big((J-1)/4+o(1)\big)nR.                      \tag{7}
$$
Here and below the sum is over primes. This is a moving-endpoint
version of the box argument in [A11.3, §§4–5](A11-block-mass.md).
For clarity we give the required uniformity. On this band
$c_p=2$ is the upper-half box in both coordinates
$\{n/(2p)\}$, $\{n/(2p^2)\}$. For any fixed nonzero integer frequency
pair and cutoff $P$ in the closed band, use
[J. W. Sander (1992), Theorem 2, printed p. 13, conventions p. 2](https://d-nb.info/1211032906/34#page=13)
as transcribed in (4) of A11.3. Drop zero coordinates and conjugate
if necessary. We have $P\ge n^{2/5}$, $P\le(n/2)^{1/2}$.
For fixed height the first and third terms save powers of $n$
relative to $P$, since the parameter $\Lambda$ of that theorem
is bounded below by a positive constant and $P^{-1/6}\le n^{-1/15}$.
For first nonzero coordinate $i\le2$ the second saves at least
the factor $(P^i/(n/2))^{1/2}\le\sqrt2 e^{-R}$ up to powers of
$\log n$. All three relative bounds are $O((\log n)^{-4})$.
Partial summation against $\log p/p$ therefore costs at most
$O((\log n)^{-2})$ for each fixed nonzero frequency.
The constant frequency has weight $(J-1)R+O(1)$ by A11.3 (14).
Normalize by it and approximate the box from both sides with
continuous functions and then by fixed trigonometric polynomials.
The boundary has measure zero, giving a fraction $1/4+o(1)$.
Replacing $n/p$ by $e_p$ costs $O(n)$ in the sum by A11.3 (13),
proving (7).

The primes in (7) divide $C$ and miss $D$. Those retained in
$d_*$ have weight at most $K nR$ by (5), with $K$ independent of
$J$. Fix $J>4K+5$. The deleted primes then account for at least
$nR$ for large $n$. Each costs at most $2\sqrt n e^{JR}L$
since $e_p\le n/(p-1)$. This proves (6), for example with
$C_0=J+1$. The argument even gives
$\log g_*\ge (2L/5)\sqrt n\exp(-C_0R)$.

Finally, by A6.94, at sufficiently large solutions the full
exponent $h$ is 1 or 2. Hence (3) describes **all**
nonprimitivity in the family, and the fraction of nonprimitive
orders is at most $2^{-\sqrt n\exp(-C_0R)}$. Deleting fewer than
$\sqrt n\exp(-C_0R)$ support primes always preserves primitivity
in this range. This strengthens the fixed-power saving of
PRO-03-L11. It includes every further integral factorial row
$j>k$ with $(j!)^2\mid F$. Indeed $2(j-s_2(j))\le n-s_2(n)$
for binary digit sum $s_2$, so $j-k=O(\log n)$ and $g=j!/k!$
has only $O((\log n)^2)$ prime divisors. No numerical onset is
inferred from either analytic estimate.

## 3. Arbitrary internal digits and two opposite outcomes

Consider the bottom generator $\beta=A+B\sqrt F>1$ of the totally
positive units in $\mathbb Z[\sqrt F]$, and write
$\beta^j=A_j+B_j\sqrt F$. In this section we do **not** assume
that $n$ is Brown. Call a prime internal if $p\le n$, and assume
$\gcd(B,F)=1$, the necessary seed in PRO-03-L9.

For $n\ge5$, every pair of positive odd integers $i>j$ and
every internal $p$ satisfy
$$
             v_p(B_i-B_j)=v_p(i-j).                             \tag{8}
$$
In fact,
$B_i-B_j=2A_{(i+j)/2}B_{(i-j)/2}$ by the norm-one identity,
$A_r^2\equiv1\bmod F$, and [A6.65](../../ai/A6.65.md)
gives $v_p(B_r)=v_p(r)$ for each $r\ge1$. In particular the
factor 2 cancels the division by two even at the dyadic place.
For every $n$-smooth $N$ this gives a bijection from odd classes
modulo $\operatorname{lcm}(N,2)$ to classes modulo $N$ which
are odd if $N$ is even. The map is induced by $j\mapsto B_j$.
Indeed (8) gives well-definedness and injectivity, and the two
finite sets have equal size. Thus arbitrary internal unit digits
can be targeted simultaneously, including at $n=5$.
At $n=4$ the exceptional law in A6.65 gives three preimages
$1,7,13$ for $B_j\equiv1\bmod9$ among odd classes modulo 18.
In fact for $n=4$ and $9\mid N$ the image comprises exactly
the targets $0,1,-1\bmod9$, subject also to oddness if $N$ is
even. Each has three preimages. Indeed $v_3(B_i-B_j)$ equals
$v_3(i-j)+1$ when $3\mid i-j$, and zero otherwise. The valuation
at 2 remains unchanged. Thus equality modulo $N$ on the outputs
is equality modulo $\operatorname{lcm}(N,2)/3$ on the odd inputs.
The three residues modulo 9 are obtained at exponents $3,1,-1$,
using $B_{-1}=-1$ by inversion and extending the difference identity
to signed odd indices. Counting proves the description. At $9\nmid N$
the original bijection still holds at four.

One must not infer that the internal data decide the outer
multiplier. For every $n\ge4$ with the seed above, fix a positive
$n$-smooth modulus $M$ and a positive integer $i$ coprime to $F$.
Set $q=B_i$ and $N=\operatorname{lcm}(M,F)$. Then $q$ is coprime
to $F$ by A6.65 (including its $n=4$ clause). Choose arbitrarily
large $j\equiv i$ modulo twice the order of $\beta$ modulo $qN$
in the ring with basis $1,\sqrt F$. We may take $j$ coprime to
$F$ by also imposing $j\equiv i\bmod F$. Then
$$
 R=B_j/q\equiv1\bmod N,\qquad
 A_j\equiv A\bmod F,\qquad
 \beta^j=A_j+q\,r!\sqrt{R^2F/(r!)^2}\quad(1\le r\le k).
$$
Here the trace congruence uses odd $j$, $A^2\equiv1\bmod F$,
and the coefficient congruence is taken modulo $qN$ before
dividing. As $j$ increases, $R$ tends to infinity. In each
displayed order the given unit is eventually fundamental by
PRO-03-L9a, since $4R^2F/(k!)^2>(q k!)^2-4$ holds for large $R$.
If $q>1$, $R^2F+1$ cannot be a square, since it would give a
smaller positive unit in the bottom order. Such $q$ occur already
for any $i>1$ coprime to $F$.

On the other hand PRO-03-L9 gives infinitely many $R\equiv1\bmod N$
with the same field, internal radicand valuations, common
fundamentality and first coordinate congruent to $A\bmod F$,
for which $R^2F+1$ **is** square. In this application use the
coefficient-one progression of PRO-03-L9, taking $R=B_j$.
Again $j$ is coprime to $F$ by A6.65. Even the cyclic subgroups
generated by the common units after embedding in the original
bottom ring and reducing modulo **any** $n$-smooth modulus $T$
agree between the two constructions. The order of $\beta\bmod T$
divides $2T$ and raising to $j$ is invertible
on the subgroup. Indeed, for each internal $p$, $\beta^2$ has the form $1+c\sqrt F$
modulo $p$, its $p$-th power is 1 there, and each lift by one
$p$-adic digit costs at most a factor $p$ by binomial expansion.
The least common multiple of the resulting $2p^{v_p(T)}$ divides
$2T$. This comparison concerns subgroups, not equality of chosen
generators modulo all $T$.

For paired choices one can even take **the identical embedded
generator** on the two sides. Choose $i>1$ with $q=B_i\equiv1\bmod N$
by (8) or the period argument of PRO-03-L9 at four. Then $(i,F)=1$
by A6.65. Construct $j$ and $R$ as above. Pair the failing
multiplier $R$ with $qR=B_j$. Both are 1 modulo $N$ and tend
to infinity. The same $\beta^j$ generates the totally positive
units in every row of both chains once $j$ is large, by L9a
applied twice. Its scalar coordinate is identical, and its two
row coordinates $q\,r!$ and $r!$ agree modulo $N$. Yet only the
second chain has $1+(qR)^2F=A_j^2$, with $1+R^2F$ nonsquare.

This pinpoints a limitation of finite internal data in fixed-field
comparisons. The altered chains lose the exact height and prime
support. A test entitled to use either of them escapes the example.

### Prescribing a whole finite tower

In fact one can obtain arbitrarily long finite chains of **nested**
multipliers with the same embedded generator and a single square
outcome. This concerns divisibility of the multipliers and hence
inclusions between the orders at each fixed row.

Fix a seed and $N=\operatorname{lcm}(M,F)$ as above. Take $i>1$
odd with $B_i\equiv1\bmod N$. Let $d\ge1$ be prescribed, put
$i_s=i(1+2N)^s$ for $0\le s<d$ and $q_s=B_{i_s}$. Then
$1<q_0\mid q_1\mid\cdots\mid q_{d-1}$, with strict growth by
monotonicity and divisibility by the binomial theorem.
For $n\ge5$, (8) gives $q_s\equiv1\bmod N$. At four use the
same difference identity with A6.65, whose exceptional valuation
can only increase the divisibility. For $v\ge d$ put
$j=i(1+2N)^v$ and form
$$
   B_j/q_{d-1}\mid\cdots\mid B_j/q_0\mid B_j.
$$
Every member is 1 modulo $N$ and the smallest tends to infinity
as $v$ grows. Use each member as $R$ in turn. The same unit
$\beta^j$ has row coordinates $q_s r!$ for the proper members,
and $r!$ for $R=B_j$. All are fundamental already for $v\ge d$.
Indeed $j=l i_s$ with $l\ge3$, so the binomial expansion gives
$$
      B_j/q_s\ge l A_{i_s}^{l-1}\ge3(1+Fq_s^2)>q_s k!.
$$
Thus $4R^2F/(k!)^2>(q_s k!)^2-4$ for each proper member,
using $F/(k!)^2\ge1$. The last multiplier is even larger and its
row coordinates smaller. Apply PRO-03-L9a. Only the last
multiplier gives a square. Thus even a
prescribed finite length of nested orders, with no change of
generator anywhere in the diagram, can reproduce this ambiguity.

### The smallest possible exponent ratio in this tower

With $F\mid N$ put $\Delta=N$ except at four when $9\mid N$,
where $\Delta=N/3$. The construction above works with
$1+\Delta$ in place of $1+2N$. This is the least possible
successive exponent ratio greater than one among nested
coefficients congruent to one modulo $N$.

Indeed $B_a\mid B_b$ for positive integers $a,b$ exactly when
$a\mid b$. Write $b=ka+r$, $0\le r<a$. Reducing the coefficient
at $b$ modulo $B_a$ gives $A_a^k B_r$, where $A_a$ is invertible
and $0<B_r<B_a$ if $r>0$. For $r=0$ take $B_0=0$.
Now $B_a\equiv1\bmod N$ forces $\gcd(a,N)=1$ by A6.65.
If $B_{ca}\equiv1\bmod N$ then $ca$ is likewise odd.
The exact fibers of the preceding calculation give
$B_{ca}\equiv B_a\bmod N$ for odd $ca$ precisely when
$ca\equiv a\bmod\Delta$, that is, $c\equiv1\bmod\Delta$.
Conversely all such $c>1$ are odd and at least three, so the
same simultaneous height proof applies. This describes the
exponent ratios for this specified divisibility construction.
