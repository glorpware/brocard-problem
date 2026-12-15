# A direct lift of a signed neighbor

Let $N=UV=DE$ with positive integers. The reference factors $U,V$
may have common primes. Call $E$ the neighbor being recovered.
As in [B8.121](B-partial-powers.md) write $V=qz$, $E=qa$ and
$Uz=aD$, with positive integers $q,z,a$. Let $\sigma=\pm1$,
$b=\sigma a$, and $G=E-D-\sigma$. Initially $G$ need not vanish.
Use the [integral pairs](B-binary-lift.md) $(x_k,y_k)$ at depth
$k\ge0$, starting at $(0,1)$.

### B8.128 The exact error and a normalized gap test

**Plain statement:** If $G=0$ then

$$
b y_k-x_k z=b(-qb)^k. \tag{1}
$$

For every proposed placement and each $k\ge1$,

$$
a q^k\mid b y_k-x_k z\quad\Longleftrightarrow\quad q^k\mid G.
 \tag{2}
$$

In particular, if $|G|<q^k$, this tests $E-D=\sigma$ exactly even
when $a,q$ share primes.

**Proof idea:** The integral error evolves linearly under one more
multiplication. A wrong gap supplies a forcing term with a factor
$a$. After taking this factor out, the remaining coefficient of
the gap is invertible at every prime of $q$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.splitError_exact`](../lean/drafts/SupportBinaryGap.lean) — The signed error at all depths for an exact split.
- [`Brocard.Draft.Support.splitError_iff`](../lean/drafts/SupportBinaryGap.lean) — The normalized gap test for any nonzero a dividing b.

**Proof.** Write $d_k=b y_k-x_k z$. By the product in B8.126,
$x_{k+1}=U y_k$, $y_{k+1}=V x_k-y_k$.
Since $qb^2-b-Uz=aG$, we have

$$
d_0=b,\qquad d_{k+1}=-qb\thinspace d_k+aG y_k .
$$

This proves (1). In general
$d_k=b(-qb)^k+aG C_k$ with $C_0=0$ and
$C_{k+1}=y_k-qb C_k$. Thus $C_{k+1}\equiv(-1)^k\bmod q$.
Cancel $a$ first, then use $\gcd(C_k,q^k)=1$ for $k\ge1$.
This proves both implications, including when $q=1$.

Equation (1) implies the valuation in B8.126 directly. At a
prime of $q$, adjacency forces $p\nmid D$, so $p\nmid z$
when $z\mid D$, as in B8.121. There $v_p(q)=v_p(V)$ and
$v_p(b)=v_p(U)$. In the false assignment $U=V=a=q=3$,
$z=D=1$, $\sigma=1$, the first error is $-6$. The normalized
test asks for divisibility by nine and rejects it. The strict
gap bound matters. At $U=V=q=a=2$, $D=z=1$,
$\sigma=k=1$, the test passes but $G=2=q^k$.

### B8.129 One sequence for all the primes

**Plain statement:** Define $X_k=Vx_k$, $Y_k=y_k$. These depend
only on $N$. Given $G=0$ and $s=\sigma E$, they satisfy

$$
X_0=0,\quad Y_0=1,\quad X_{k+1}=N Y_k,\quad Y_{k+1}=X_k-Y_k,
 \qquad sY_k-X_k=s(-s)^k. \tag{3}
$$

For each prime $p\mid N$, write $e_p=v_p(N)$. Modulo every
$p^g$ with $1\le g\le(k+1)e_p$, $X_k/Y_k$ gives the unique
root of $t^2-t=N$ congruent to zero modulo $p$. The other
root is $1-X_k/Y_k$.

**Proof idea:** Multiply (1) by $q$. For the two local roots
one can dispense with the actual assignment. The norm identity
works for every $N$ and its error is divisible by $N^{k+1}$.
The derivative at either residue modulo $p$ is a unit, even at two.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.neighbor_scaled`](../lean/drafts/SupportNeighborRoots.lean) — Independence of the reference factorization.
- [`Brocard.Draft.Support.neighbor_error`](../lean/drafts/SupportNeighborRoots.lean) — Evaluation at an integral root.
- [`Brocard.Draft.Support.neighbor_local_roots`](../lean/drafts/SupportNeighborRoots.lean) — The root in each class modulo a prime power, including two.

**Proof.** The recurrence gives (3) and $Y_k\equiv(-1)^k\bmod N$.
The coordinates can be computed modulo any chosen modulus by
[B8.126](B-binary-lift.md), for instance with $V=N,U=1$ when
$N>1$. In these coordinates the form identity reads

$$
X_k^2-X_kY_k-NY_k^2=(-N)^{k+1}.
$$

So $Y_k$ is invertible at every indicated prime and the two
displayed residues solve the equation independently of the
existence of a global split. Any root reduces to zero or one
modulo $p$. Two roots in the same class have difference times
their sum minus one divisible by $p^g$. The latter factor is
a unit. At adjacency $s$ is a root and lies in the zero class
exactly when $p\mid E$, since $\gcd(D,E)=1$.

### B8.130 Correcting a proposed assignment

**Plain statement:** Fix an integer $j=k+1\ge1$ and any divisor
$M>1$ of $N^j$. At each prime power exactly dividing $M$, guess
whether the prime divides $E$ or $D$. Combine the corresponding
roots from B8.129 by the Chinese remainder theorem, using the
zero class for $E$, to obtain $0\le C<M$. If $G=0$, define
$T$ as the product of the entire prime powers of $M$ at the
wrong guesses. Then

$$
T=M/\gcd(M,C-s).
$$

If $|s|\le R$ and $2R T^2<M$, a convergent $u/v$ of $C/M$
has $v=T$ and $s=C-Mu/v$. At most one integer in $[-R,R]$
satisfies this strict test, even without knowing $T$ in advance.

**Proof idea:** Each prime power is either completely right or
wrong already modulo the prime. The fraction $(C-s)/M$ therefore
retains exactly the erroneous blocks in its reduced denominator.
Its proximity to $C/M$ identifies it in the continued fraction.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.recover_integer`](../lean/drafts/SupportCorrect.lean) — Convergent recovery given a qualifying multiplier.
- [`Brocard.Draft.Support.unique_integer`](../lean/drafts/SupportCorrect.lean) — Uniqueness even for unequal qualifying multipliers.

**Proof.** The local statement and the gcd formula follow from
B8.129. In lowest terms $(C-s)/M=u/T$, and
$|C/M-u/T|=|s|/M<1/(2T^2)$. Apply the convergent criterion
used in [B8.99](B-support-reconstruction.md), also for a
denominator of one. For uniqueness, two such reduced fractions
with denominators $T,T'$ would differ by at most $2R/M$,
strictly less than $1/(TT')$. The assertion for all integers
uses $T=M/\gcd(M,C-s)$ as the definition regardless of
whether $s$ is a root.

For a solution $R=\lfloor\sqrt N\rfloor+1$ works for either
orientation. Scan the convergents, keep only integral candidates
in range passing the strict denominator bound, then check
$s(s-1)=N$ exactly. For $C=0$ the only convergent is zero,
so no nonzero neighbor passes this bound. No solution is presumed
in making the guesses or constructing $C$. At equality the
all-integer uniqueness fails. For $M=4,C=2,R=2$, both
$2$ and $-2$ have $T=1$.

### B8.131 Choosing the precision prime by prime

**Plain statement:** Among selected primes $p_i$ with exponents
$e_i$ in $N$, allow at most $K$ wrong guesses, with
$0\le K\le L$ and $L$ the number of selected primes. Allow
every error set of size at most $K$, regardless of feasibility
for adjacent factors. Use moduli supported on these primes,
including $M=1$ with score one. At depth
$k=j-1$ the best worst-case value of $M/T^2$ in B8.130 is
the score in [B8.123](B-partial-powers.md) with exponent limits
$j e_i$. This includes the choices $M=V^j$ and may strictly
improve the sufficient test even for a true split.

**Proof idea:** A unit of precision at a prime can now be used
independently of the depth. The cost of an error is the whole
assigned precision at that prime. Compare the exact threshold
optimum with the choices in which every exponent is a multiple
of the depth plus one.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.optimizer_dominates`](../lean/drafts/SupportOptimize.lean) — The same comparison with the expanded lists of available powers.

**Proof.** Use $M=\prod p_i^{g_i}$, $0\le g_i\le j e_i$.
The worst $T$ is the product of the $K$ largest $p_i^{g_i}$,
charging unused blocks at one. Thus the optimization is exactly
B8.123 with the stated substitution. We include the empty
choice of score one as a convention. It cannot pass $M/T^2>2R$
for $R\ge1$. With $g_i=j f_i$ the score is $(V/Z^2)^j$ as
in B8.125. Dividing the logarithmic bounds of
B8.122 for the expanded list by $j$ leaves the same main term and
divides the bound on logarithmic rounding loss by $j$.
This comparison applies for $2K\le L$.

For example $N=29\cdot30$ with all four primes selected, $K=1$
and $j=3$. Guess all four primes on $E=30$. Among cubes of
divisors, once the largest prime is fixed we can include all
smaller primes. The best scores according as that prime is
$2,3,5,29$ are $(1/2)^3,(2/3)^3,(6/5)^3,(30/29)^3$.
All miss $2R=60$. At powers $8,27,25,29$ we get $M=156600$,
$T=29$, $M/T^2=5400/29>60$. The residue is $C=129630$
and the convergent $24/29$ recovers $30$.
