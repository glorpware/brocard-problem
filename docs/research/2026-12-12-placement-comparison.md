# Does the fourth power test replace the class character?

**No, in either direction, even for ordered allocations.** The
allocation at 48 in [B6.28](../../ai/B6.28.md) passes all the local
fourth powers and fails the prescribed character. At **19** the character
survives and the fourth power test fails. Together with the order
of the factors these tests exclude every allocation at $8\le n\le736$.
See §5 for the comparison of the two conditions before testing any
numerical gap. The numerical range is small by the standards of
[direct searches](../../ai/P2.1.md). Its purpose is to measure what
each obstruction does.

There is also a result for **all** $n\ge8$. A Brown index forces a
nonidentity element in $Z_3$, the kernel of PRO-01 with the extra
dyadic row. No block-mass precondition on the odd-valuation primes is
needed. The proof uses a bias of the *complete* factorial blocks
between the two values of $(2/p)$.

Use [the placement notation and proof of the prescribed
character](2026-12-12-quartic-placements.md). In particular $F=n!$,
$N=F/4=DT^2$, $D$ squarefree. Write $e_p=v_p(N)$ here. The primes
$p\le n$ with $x_p=1$ supply their entire blocks $p^{e_p}$ to $b$,
the others to $a$. Thus $ab=N$, $A=\operatorname{sf}(a)$,
$B=\operatorname{sf}(b)$, $AB=D$. We call the allocation **ordered**
when $b>a$. A solution would have $b-a=1$. The symbols $Q$, $Y_j$,
$Z_j$, $P_j$ have the meanings of that article, §§1–2. The lift test
refers to (1) there with the required square and dyadic conditions on
the character. We include the trivial character. These are informal
AI deductions and computations.

## 1. A uniform split-prime inequality

For **every** $n\ge4$,

$$
Y=\prod_{\substack{p\le n\cr p\equiv \pm1\bmod8}}p^{v_p(F)}
       \quad\text{satisfies}\quad 4Y^2\le6^{-n/4}F.                       \tag{1}
$$

Equality holds just at four. For $n=5,6$ and every $n\ge8$
we show $4Y^2<e^{-n/2}F$, stronger since $e^2>6$.
For $n>10^8$ use the stronger estimate
$2\log Y<\log F-n$ in [the signed exponent argument,
§2](2026-12-12-signed-exponents.md). At four $Y=1$ and at seven
$F/(4Y^2)=180/7$ with $180^4>7^4\cdot6^7$. At $5,6,8,14$ directly
$F/(4Y^2)>3^{n/2}$. From 8 through 13 and 14 through 16 the ratio
grows by a factor $n+1$ at every step. Since $e<3$ this settles
all small cases. Here is a short treatment of the rest.

Sum only over the two displayed residue classes, and put

$$
S(x)=2\sum_{p\le x}\frac{\log p}{p-1},\qquad
     U(x)=2\sum_{p\le x}\log p .
$$

By Legendre's formula $2\log Y\le nS(n)$. It suffices to show
$S(n)<\log n-1-(\log4)/n-1/2$ by integration of $\log x$. For the
prefix $17\le n<256$ use monotonicity on each row.

| Range | Upper bound on $S$ at right | Lower bound on $\log n-1-(\log4)/n$ at left |
| --- | ---: | ---: |
| 17–22 | 1.01 | 1.74 |
| 23–30 | 1.30 | 2.06 |
| 31–70 | 1.88 | 2.38 |
| 71–136 | 2.68 | 3.23 |
| 137–255 | 3.23 | 3.90 |

For the arithmetic of this table, the primes through 256 and the
integers $j$ with $2^j\le p^{64}<2^{j+1}$ are

```text
7 17 23 31 41 47 71 73 79 89 97 103 113 127 137 151 167 191 193 199 223 233 239 241
179 261 289 317 342 355 393 396 403 414 422 427 436 447 454 463 472 484 485 488 499 503 505 506
```

Bound $\log p$ between $0.6931j/64$ and $0.6932(j+1)/64$.
For the bounds on $\log2$, sum
$2\sum_{r=0}^4 3^{-2r-1}/(2r+1)$ and bound the tail by
$2\cdot3^{-11}/(11(1-1/9))$. The same table gives
$S(256)<3.23$, $U(256)/256>0.84$.

For $m=256\le n\le10^8$,
[Ramaré and Rumely (1996), Theorem 2, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2)
and the final paragraph of that page give $U(x)\le x+4\sqrt x$
for $m\le x\le n$. Indeed use $\theta\le\psi$ and the sharper
absolute error $\sqrt x$ for $\psi$ in each of the two classes
modulo 8. By partial summation,

$$
\begin{aligned}
 S(n)&\le S(m)+\frac{m}{m-1}
 \left(\frac{U(n)}n-\frac{U(m)}m+\int_m^n\frac{U(x)}{x^2}\thinspace dx\right)\\
 &< 3.23+\frac{256}{255}
        \left(1-0.84+\log(n/256)+8/16\right)\\
 &< \log n-1.59 .
\end{aligned}
$$

Here $1/(p-1)\le m/((m-1)p)$ for the tail, the remaining square-root
term is negative, $\log 256>5.54$ and $\log(10^8/256)<13$
(the latter follows by summing $\sum_{j=0}^{20}13^j/j!$).
Indeed $3.23+(0.16+8/16)256/255+13/255-5.54=-40709/25500$.
Also $(\log4)/256<0.008$. This proves (1).

## 2. A nonidentity word is necessary

Let $n\ge8$. Since $Y_2\subseteq Z_3$, trivial $Z_3$ leaves only
$B=1$ by [B6.24](../../ai/B6.24.md). By [B6.26](../../ai/B6.26.md)
this leaves only the identity lift, $x_2=0$, with all boundary bits
zero. An odd prime of $D$ is lower, and so is an odd inert prime,
since the upper choice requires $-D$ to be square there. Thus $b$ is
supported on $P_3$, where $(2/p)=1$. This gives
$b^2\le Y^2<N$, contrary even to ordering. In particular

$$
n\text{ Brown},\ n\ge8\quad\Longrightarrow\quad Z_3\ne\lbrace1\rbrace.   \tag{2}
$$

More precisely, over $B=1$ no ordered allocation can be represented
by the identity triple, even if $Z_3$ is nontrivial. This uses the
exact kernel on the character side. In the case $B>1$ it is already
$B$ itself that supplies a nonidentity word. By
[B5.56](../../ai/B5.56.md), the same argument eliminates every
ordered lift at $737\le n\le32768$.

A related direct application removes the fourth-power alternative.
Let $m+\sqrt F=\gamma^4$ for a totally positive unit at a solution
with $n\ge4$. Write $v$ for the trace of $\gamma$, an integer.
Then $2m=v^4-4v^2+2$, hence $v$ is even and
$b=(m+1)/2=(v^2/2-1)^2$. It is odd. Every prime of $b$ has
$(2/p)=1$ since $v^2\equiv2\bmod p$. Again $b\le Y$, impossible.
This argument needs no search for Brown indices.

**Which word is forced?** In fact the particular word
$\delta_D$ of [A6.84](../../ai/A6.84.md) must survive. To see the
connection, the fourth-power alternative in
[PRO-01, §§3–4 and §13](2026-12-12-pro-01-quadratic-rank.md)
has just been excluded, so take $\beta=m+\sqrt F$ if $B>1$,
or $\beta=v+u\sqrt D$ if $B=1$, $b=v^2$, $a=Du^2$. The former
unit cannot be square by the trace identity, and in the latter
case $\beta^2=m+\sqrt F$ so $\beta$ cannot be square either.
Both units lie in the integral-coordinate order. PRO-01 gives
$d=\operatorname{sf}(\operatorname{Tr}\beta+2)\in Z_3\setminus\lbrace1\rbrace$
since this is where its size hypothesis was needed. For $B>1$
we have $d=B$. For either choice, put $\operatorname{Tr}\beta+2=dt^2$.
Then $(1+\beta)/t$ is totally positive with square $d\beta$ and
norm $d$. It is integral in the maximal order and generates the
product of the ramified prime ideals above $d$. By uniqueness of
that nonempty relation, $d=\delta_D$. Thus the remaining question
can be posed for one distinguished class without computing the
entire rank.

## 3. A certificate in the other direction

Take $n=19$, $D=230945$, $A=4199$, $B=55$ and place the blocks as

$$
a=3^8\cdot13\cdot17\cdot19=27549639,\qquad
   b=2^{14}5^3 7^2\cdot11=1103872000.
$$

This has $b>a$, $4ab=19!$. At each odd prime the opposite signed
coefficient is square. Roots for $B$ at $3,13,17,19$ are $1,4,2,6$,
and for $-A$ at $5,7,11$ they are $1,1,5$. At 2 we have
$-A\equiv1\bmod8$. Use the following inputs to (12)–(14) of
[the character test](2026-12-12-quartic-placements.md).

$$
(X,Y,Z)=(367,3,56),\qquad x_2=w=1,\qquad t=1615=5\cdot17\cdot19.
$$

Indeed $X^2+AY^2=BZ^2=172480$, $X$ is prime to $2N$, and
$32\mid BZ^2$. At $p=5,11,13,17,19$ replace the factor $p$ of
$t$ when present by $-D/p$. The residues of the adjusted $tX$
are respectively $1,3,9,4,4$, squares in every case. The dyadic
row holds since $tX\equiv1\bmod8$. The only odd split prime
through 19 is 3. Take $s=2$ there. Then $2(X+Zs)t\equiv1\bmod3$
gives the lower bit as required. Thus we have a lift.

But $b-a\equiv10\bmod13$, and the nonzero fourth powers there
are $1,3,9$. This rejects the assignment even by PRO-05-L2, which
uses only primes of $D$. Together with the ordered example at 48
this separates the two obstructions in both directions.

## 4. All local fourth powers form one quadratic map

For every placement put

$$
r_p(x)=(-1)^{x_p}\prod_{\substack{q\le n\cr q\ne p}}
                  q^{e_q(x_p\oplus x_q)} ,
$$

where products are over primes and $\oplus$ is addition modulo two.
This is the signed unit side at $p$. It agrees with $b-a$ modulo
$p^{e_p}$. Thus for odd $p$ it determines its local square and
fourth-power status by simple-root lifting. At 2, $e_2\ge5$
and odd squares and fourth powers are exactly the units congruent
to 1 modulo 8 and 16 respectively. For the latter, a square root
of a unit congruent to 1 modulo 16 is congruent to $\pm1\bmod8$,
so choose a square root which is itself square.

The space of $Q$ placements is binary linear, since $Q$ is exactly
that all $r_p$ are local squares. The image under the lift test
is also a subspace by [B6.25](../../ai/B6.25.md). Work on either
of these subspaces $V$. At $p\equiv1\bmod4$ let $f_p(x)$ be the bit
of $r_p$ modulo local fourth powers within the local squares
(0 for fourth power, 1 otherwise). At 2 use the bit distinguishing
$1,9\bmod16$. At $3\bmod4$ no further test remains. Write
$\ell_p$ for the bit of the Legendre symbol, or the bit of $(2/\cdot)$
for odd arguments when $p=2$. For the rows used here
$\ell_p(-1)=0$. Define on **all** bit vectors

$$
L_p(z)=\sum_{q\ne p} e_q\ell_p(q)(z_q+z_p)
                     \quad\text{in }\mathbb F_2 .
$$

We use $L_p$ only in this section, separately from the sign in
(13) of the character test. The complete fourth-power map
$f=(f_p) _ p$ has polarization

$$
f_p(x+y)+f_p(x)+f_p(y)=L_p(x\wedge y),                    \tag{3}
$$

where $\wedge$ means the **coordinatewise product**.

In fact the ratio $r_p(x+y)/(r_p(x)r_p(y))$ is the inverse square
of the product of those $q^{e_q}$ crossing the cut at $p$ in both
words. The bit of a square modulo fourth powers is $\ell_p$ of
its root, also at 2. Thus the right side before simplification
is $\sum e_q\ell_p(q)(x_q+x_p)(y_q+y_p)$.
Use $L_p(x)=L_p(y)=0$ to reduce it to (3). This proves the
formula without choosing a primitive root.

Here are two consequences.

1. The polarization factors through the two upper squareclasses.
   Indeed, when $B(x)=1$, every $x_q$ with $e_q$ odd vanishes.
   The remaining term in $L_p(x\wedge y)$ is $y_p L_p(x)=0$.
   The same argument applies to $y$. Thus on each fiber of
   $x\mapsto B(x)$ the map is affine with **one common linear
   part**. If the dimension of the image of $B$ is at most one,
   the alternating polarization vanishes and $f$ itself is linear.
   This dimension condition holds on $Q$ throughout $8\le n\le32768$
   by [B6.29](../../ai/B6.29.md) (twenty nonidentity classes at
   twenty distinct indices) and B5.56.
2. More generally, if $K_0=\ker(B| _ V)$ and
   $r=\dim B(V)$, compute $f$ on bases of $K_0$ and a complement
   and use only $\binom r2$ additional vectors $L(x_i\wedge x_j)$.
   In the quotient by $f(K_0)$ the resulting quadratic system in
   $r$ bits is exactly the test that *some* placement in a given
   fiber passes. Each passing fiber has $2^{\dim K_0-\dim f(K_0)}$
   placements passing the fourth powers, before ordering. Indeed
   (3) shows $f(x+k)=f(x)+f(k)$ for $k\in K_0$. This count applies
   to any subset of the rows as well.

This complements [the general character lifting
algorithm](../../branches/N4-character-lifting.md) and its use
of integer carries. It gives the mixed terms between different
upper classes and the same fiber count after the class character
constraint. It does not assert a global linear map for higher
orders or decide ordering by linear algebra.

### An ordered counterexample to removing the dimension hypothesis

Use the same prime-block tests at the support of the nonfactorial
$N=2^6\cdot113\cdot(449\cdot881\cdot977)^5$. Take upper supports
$\lbrace881,977\rbrace$ and $\lbrace449,977\rbrace$. Their sum as bit vectors has
upper support $\lbrace449,881\rbrace$. Even the smallest upper product is
larger than its complement, since
$(449\cdot881/977)^5>2^6\cdot113$. All three signed differences
are 1 modulo 16. In the order $113,449,881,977$ the entries in
row $p$, column $q$ of $q^{(p-1)/4}\bmod p$ are

```text
  0  98  98  15
 67   0 382  67
387 494   0 387
252 725 725   0
```

Primality uses trial division through 31 and the entries use
repeated squaring. All off-diagonal entries square to $-1$.
At each odd prime multiply the two entries on the opposite side.
The fifth powers leave them unchanged and both $-1$ and $2^6$
are fourth powers there. The results are all $+1$ for each of the
first two allocations and all $-1$ for their sum. Thus all three
pass $Q$. On this space of placements the simultaneous fourth
powers do **not** form a subspace. This example does not claim
that either placement passes the prescribed character.

### A nonlinear example even after the prescribed lift

Now take $N=2^6\cdot401\cdot(449\cdot881\cdot929)^5$.
Use only primes in the support throughout. Every odd support
prime is $1\bmod16$ and enters $D$ once. Thus all the odd
placements are determined by $B$ and $Q$ forces 2 lower, since
$-D$ is not a square at 2. Hence $K_0=0$.

Here are three placements with $b=B^5$. The third is the sum of
the first two. Each row gives the primitive conic point $(X,Y,Z)$
of (12) in [the character argument, §5](2026-12-12-quartic-placements.md),
and a square root of $X$ at each odd support prime in increasing order.

| $B$ | $X$ | $Y$ | $Z$ | Roots |
|---:|---:|---:|---:|---|
| $449\cdot881$ | 96025 | 6792 | 6593 | 97, 76, 107, 333 |
| $449\cdot929$ | 315759 | 4840 | 4481 | 184, 191, 19, 269 |
| $881\cdot929$ | 27489 | 3464 | 1625 | 107, 10, 313, 174 |

Check $X^2+(D/B)Y^2=B Z^2$ and $\gcd(X,2D)=\gcd(X,Y,Z)=1$
by substitution. Each $Y$ is divisible by 8, $X\equiv\pm1\bmod8$
and $D\equiv1\bmod8$. Thus (14) there holds with
$x_2=w=0,t=1$ since $-D$ represents $-1$ at 2 and there are no
odd unramified support primes. All three are ordered since even
$(449\cdot881/929)^5>2^6\cdot401$. All three have $b-a\equiv1\bmod16$.
At the odd support primes the fourth-power table for the primes
in the same order as above is

```text
  0  20 381 381
 67   0 382 382
494 494   0 387
324 324 605   0
```

Again, every off-diagonal entry squares to $-1$. The product
of the two entries across a given cut is $+1$ at every row for
the first two placements and $-1$ at every row for the third.
This verifies $Q$ in all three cases and gives the claimed
nonlinearity even on the lift space, surviving modulo $f(K_0)$.
It does not exhibit a factorial with this behavior.

## 5. All retained placements through 736

We applied the tests separately at every integer $8\le n\le736$.
Every local character pattern is from the two independent methods
of B6.29. The comparison uses the full set of patterns including
those over the identity upper class.

| Upper class | After lift | Ordered among those | Also pass PRO-05-L2, ignoring order | Also pass all support fourth powers, ignoring order |
|---|---:|---:|---:|---:|
| $B=1$ | 368083 | 0 | 3445 | 2415 |
| $B>1$ | 10 | 3 | 0 | 0 |

Counts include $b=1$ on purpose. In each row the last three
columns apply tests to the first count. Here are all the failures
of PRO-05-L2 among the ten placements. Each row has only one
pattern on 2 and the boundary, before choosing the free prime
when present. The two sets separated by a slash are in order
lower, upper for that prime.

| $n$ | Free prime | Ordered | Failing primes of $D$ |
| ---:| ---: | --- | --- |
| 14 | none | no | 13 |
| 19 | none | yes | 13 |
| 40 | none | no | 13, 29 |
| 57 | none | yes | 5, 29, 37 |
| 58 | none | yes | 5, 53 |
| 59 | none | no | 41 |
| 65 | 31 | neither | 37 / 13, 17, 53, 61 |
| 123 | 47 | neither | 37, 41, 97, 109 / 13, 37, 73, 97, 113 |

Thus ordering and the lift by themselves leave **three** allocations.
The elementary selected rows exclude all of them. Together with (1)
and B5.56, this gives the combined exclusion for $8\le n\le32768$.
It supplies neither an onset of full rank nor any extension of the
published search.

### Reproduction

Run from the root with CPython 3.14.6.

```bash
python3 -I -B -O scripts/modular/placement_comparison.py
uv run --no-sync pytest -q tests/test_placement_comparison.py
```

The [script](../../scripts/modular/placement_comparison.py) compares
two determinations for every retained pattern.

* Use a prime sieve, Legendre valuations and Euler powers. Parameterize
  the remaining bits on $P_3$. Evaluate each row at the base and at
  each single flip, using $r_p$. By §4 that determines the entire
  affine system in these bits. Eliminate rows to get *all* passing
  products. The largest possible $b$ before the fourth-power rows
  takes all free primes.
* Use trial primes and factor $N$ by division. Recover the allowed
  sides by square tables. Check each allocation directly by computing
  $b-a$ and testing fourth-power tables, and take the actual maximum.

Both sets of surviving products, free primes, maxima and the details
in the second table agree exactly. The script hashes the common data
in index, class and pattern order, including empty sets. The last
three lines are

```text
square total, selected, full 368083 3445 2415
nonsquare total, ordered 10 3
SHA-256 4b5bac6715e57acd8a08885dfe8541fd92ee39017890b6c5fa34170293f0bceb
```

The [tests](../../tests/test_placement_comparison.py) include the
small rational brackets in §1, the examples in §§3–4, the change
at 31, an injected false maximum and a check for inputs below
the stated domain. The executed runs made no formal verification.

**References.** Olivier Ramaré and Robert Rumely (1996),
[*Primes in arithmetic progressions*](https://doi.org/10.1090/S0025-5718-96-00669-2),
Math. Comp. **65**, 397–425, Theorem 2, p. 398. See the [companion
proof](2026-12-12-quartic-placements.md) for the class field inputs
and the [source review](2026-12-12-pro-sources.md) for the exact
PRO-01 comparison beyond 736.

A useful next target is to exploit (3) on the quotient by $f(K_0)$.
A product of two independent surviving upper classes must be corrected
by that cross term. Does the factorial force a nonzero obstruction
in this quotient, or does the requirement of a prescribed lift
already eliminate all such pairs?
