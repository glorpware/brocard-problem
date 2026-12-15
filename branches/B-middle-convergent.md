# A square test at the middle convergent

Take positive integers $U,V$ with $V>1$ and put
$N=UV$, $\alpha=\sqrt N/V$. The factors can have common primes.
For Brocard take $N=n!/4$ at $n\ge4$. A square $4N+1$ is
equivalent to $N=DE$ for positive neighbors $D,E$. A square $N$
cannot do this, since $4N+1$ lies between successive squares.

Use the ordinary simple continued fraction with digits $A_i$.
Start the columns at $(p_{-1},q_{-1})=(1,0)$ and
$(p_0,q_0)=(A_0,1)$. Each next column is $A_{i+1}$ times
the current one plus the previous one. Thus adjacent determinants
have absolute value one. From $q_1$ on the denominators strictly
increase and, for an infinite expansion, tend to infinity.
For rationals take the finite expansion with last digit at least
two, except for integers. A cutoff always retains the **last**
eligible column, even when $q_0=q_1=1$.

### B8.109 Which fraction can give the neighbors

**Plain statement:** Let $a/z$ be the last convergent of $\alpha$
with $z^2<V$. Then $4N+1$ is square exactly when

$$
a>0,\qquad |Va^2-Uz^2|=az. \tag{1}
$$

The same test works using the continued fraction of any positive
$R$ with $|R-\alpha|<(\sqrt2-1)/V$.

**Proof idea:** Distribute $V$ between the two neighbors. Dividing
both by $V$ gives fractions with determinant of magnitude one.
Throughout the open interval between them the fraction with smaller
denominator has the smallest absolute error after clearing the
denominator, up to a known cutoff. A short argument with adjacent
columns identifies it even for a terminating expansion.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Middle.fraction_test`](../lean/drafts/MiddleFraction.lean) — Exact factor test for a positive reduced candidate.
- [`Brocard.Draft.Middle.solution_of_fraction`](../lean/drafts/MiddleFraction.lean) — Applies the reverse implication to a factorial.
- [`Brocard.Draft.Middle.unique_short_column`](../lean/drafts/MiddleLocation.lean) — Minimal error between the two neighbor fractions.
- [`Brocard.Draft.Middle.last_eligible`](../lean/drafts/MiddleBest.lean) — Selection at the cutoff, including termination.
- [`Brocard.Draft.Middle.neighbor_columns`](../lean/drafts/MiddleNeighbors.lean) — Splits V without assuming it is coprime to U.
- [`Brocard.Draft.Middle.last_or_final`](../lean/drafts/MiddleForward.lean) — Existence on a positive Mathlib stream.
- [`Brocard.Draft.Middle.inside_radius`](../lean/drafts/MiddleRadius.lean) — The strict error margin for h ≥ 1.
- [`Brocard.Draft.Middle.solution_iff_perturbed`](../lean/drafts/MiddlePerturbed.lean) — Factorial equivalence on the actual stream, for either ordering.

**Proof.** If $N=DE$ with $|E-D|=1$, split $V=zq$ with
$z=\gcd(D,V)$ and $q=\gcd(E,V)$. These are coprime and unequal
as $V>1$. Label the neighbors so that $z<q$. Put $a=E/q$,
$r=D/z$. Then $ar=U$, $z^2<V<q^2$ and

$$
E/V=a/z,\qquad D/V=r/q,\qquad aq-rz=\sigma=\pm1.
$$

Both fractions are reduced. Let $R$ lie strictly between them.
Then $|a-Rz|<1/q$ and $a-Rz,r-Rq$ have opposite signs.
Every integer column $(p,t)$ with $0<t<q$ can be written
$x(a,z)+y(r,q)$ with integers $x,y$. If $y\ne0$, the integers
$x,y$ are nonzero of opposite signs, so $|p-Rt|>|a-Rz|$.
If $y=0$ only $(a,z)$ attains equality.

For completeness, the last convergent $(P,T)$ at $T^2<V$
minimizes $|p-Rt|$ for $0<t<\sqrt V$. If final, its error is
zero. Otherwise write $(B,F)$ for the preceding column and
$\theta$ for the next complete quotient, so
$R=(P\theta+B)/(T\theta+F)$ by substitution. Thus
$B-RF=-\theta(P-RT)$. For $(p,t)=x(P,T)+y(B,F)$ a strictly
smaller error requires $|x-\theta y|<1$. If $y>0$ this gives
$x\ge\lfloor\theta\rfloor$, hence $t$ is at least the next
denominator. If $y<0$ it makes $t$ negative. If $y=0$ it forces
the zero column. This proves $(P,T)=(a,z)$.

Writing $h=\min(D,E)$, the distance from $\sqrt N$ to $h$
is $1/(1+\sqrt{1+1/h})\ge\sqrt2-1$. The distance to $h+1$
is strictly greater than $1/2$. Thus both $\alpha$ and every
$R$ in the stated range belong to the open interval.

Conversely, (1) and coprimality give $a\mid U$, $z\mid V$.
With $r=U/a$, $q=V/z$ the two integers $aq,rz$ differ by
one and multiply to $N$. This implication needs no error estimate.

The uniform strict radius is sharp. For $U=1,V=2$ at $R=1/2$
the last denominator below $\sqrt2$ belongs to $0/1$ and (1)
fails even though $4N+1=9$.

### B8.110 A sufficient test on denominators alone

**Plain statement:** Assume $U<V$ and $N$ is nonsquare. For $\alpha$
itself write $b/d,a/z,c/w$ for the previous, retained and next
columns at the cutoff above, allowing the initial $1/0$. If
$z(w+d)=2V$, then $a(c+b)=2U$, the next digit is even and
$4N+1$ is square.

**Proof idea:** The denominators predict two candidate factors,
initially allowed to be half integers. The complete quotient puts
their product so close to the target that the predicted numerator
sum must be exact. Coprimality forces the next digit to be even.
The repeated denominator one needs a separate short estimate.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Middle.square_of_sums`](../lean/drafts/MiddleSums.lean) — Once both sums are known, parity and the explicit square follow. See B8.112 for the interval step.

**Proof.** Write the next complete quotient as $\theta=A+t$ with
$A\ge1$ an integer, $0<t<1$. Then $w=Az+d$, $c=Aa+b$,
$0\le d\le z<w$, $\sigma=ad-bz=\pm1$ and

$$
T=w+tz,\qquad a-\alpha z=\sigma/T .
$$

Put $q=(w+d)/2=V/z$, $r=(c+b)/2$, $E=aq$. Then
$aq-rz=\sigma$, $q<w<T$ and $\sqrt N=E-\sigma q/T$.
Subtracting $arV=E(E-\sigma)$ from $N$ gives

$$
V(U-ar)=\sigma E\frac{tz-d}{T}+\frac{q^2}{T^2}.
$$

Now $2|tz-d|<T$, since $tz<w$ and $2d\le w$.
Also $2q<T^2$ as $w\ge2$. Thus

$$
2|U-ar|\le\frac{2a|tz-d|}{zT}+\frac{2q}{zT^2}
 <\frac{a+1}{z}.
$$

Every column from index zero satisfies $0\le a\le z$ since
$0<\alpha<1$ and the recurrence preserves these inequalities
after the first digit. When $a<z$ this forces $2U=2ar$ by
integrality.

If $a=z$, reduction forces $a=z=1$ at index one, $b=0,d=1$.
Here $w=2V-1$ and $\alpha=1-1/T$. Hence $V>U>V-2V/(2V-1) \ge V-2$, so $U=V-1=ar$ again. Finally
$2V=Az^2+2zd$ and $2U=Aa^2+2ab$. As $\gcd(a,z)=1$, $A$
is even. Thus $q,r$ are integers and $(aq+rz)^2=4UV+1$.

### B8.111 The exact digit and both sums

**Plain statement:** For every $V>1$ dividing $N$ with $4N+1$
square, write the columns as in B8.110, allowing any $U=N/V>0$.
There is an integer $m\ge1$ with

$$
q=mz+d,\quad r=ma+b,\quad A=2m,\qquad
 z(w+d)=2V,\quad a(c+b)=2U,
$$

where $q,r$ come from the neighbors in B8.109. In particular
$z(w+d)=2V$ is an exact square test for $U<V$ and nonsquare $N$.

**Proof idea:** The two determinants at the retained fraction have
the same sign. Hence the other neighbor column is an integer
translate of the previous one by a multiple of the retained column.
A square root estimate places the next complete quotient strictly
between twice that multiple and the following integer.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Middle.next_digit`](../lean/drafts/MiddleDigit.lean) — The next digit and both sums from the determinant and complete quotient.
- [`Brocard.Draft.Middle.hit_of_neighbors`](../lean/drafts/MiddleForward.lean) — A genuine split gives the denominator identity on the stream in either order.

**Proof.** Use B8.109 at $\alpha$. Then $a>0$, $E=aq$,
$D=rz$ and $aq-rz=\sigma=\pm1$. Since

$$
a-\alpha z=(E-\sqrt N)/q
 =\frac{\sigma}{q+\sqrt N/a}
 =\frac{ad-bz}{z\theta+d},
$$

we have $ad-bz=\sigma$. Subtracting determinants gives
$(r,q)=(b,d)+m(a,z)$ for some integer $m$, positive since
$q>z\ge d$. Equating denominators gives

$$
\theta-2m=\frac d z+\frac{\sqrt N-E}{az}.
$$

The second term has magnitude strictly below $1/z$. At $d=0$
the determinant is $-1$ and the correction is positive. At
$d=z$ we are at index one with $z=d=1$ and determinant $+1$,
so the correction is negative. Thus $0<\theta-2m<1$ in every
case. The recurrences now give $w+d=2q$, $c+b=2r$.
The converse in the stated range is B8.110.

**Example.** For $N=7!/4=1260$ take $U=20$, $V=63$. The three
columns are $1/2,4/7,9/16$. Thus $7(16+2)=126$,
$4(9+1)=40$ and the recovered neighbors are $36$ and $35$.
For $U>V$ the denominator equality alone can fail as a criterion.
At $U=27$, $V=2$ the first three columns are
$3/1,4/1,11/3$. Here $1(3+1)=4$ but $4N+1=217$ lies strictly
between $14^2$ and $15^2$.

### B8.112 An integer certificate at any position

**Plain statement:** For $U<V$, $4N+1$ is square exactly when
$z(w+d)=2V$ at some three consecutive columns of $\alpha$.
That position is unique when it exists. Terminating expansions
are allowed, and the first triple can start at $1/0$.

**Proof idea:** The interval of possible values of $\alpha$ for a
given prefix has two rational endpoints. Both squared endpoints,
scaled by $2V$, are less than one away from the same integer.
This captures $2U$ without a test for irrationality or an estimate
of a square root.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Middle.Columns.of_stream`](../lean/drafts/MiddleColumns.lean) — Integral coordinates and unit determinant at an actual position.
- [`Brocard.Draft.Middle.denominator_certificate`](../lean/drafts/MiddleInterval.lean) — Integer endpoint inequalities imply the numerator sum, parity and the square.
- [`Brocard.Draft.Middle.square_and_cut_of_live`](../lean/drafts/MiddleReverse.lean) — Any live hit determines the cutoff and the square.
- [`Brocard.Draft.Middle.unique_position`](../lean/drafts/MiddleReverse.lean) — Uniqueness among actual positions, including a finite expansion.
- [`Brocard.Draft.Middle.solution_iff_middle_hit`](../lean/drafts/MiddleBrown.lean) — The factorial square criterion using Mathlib's denominators.
- [`Brocard.Draft.Middle.solution_iff_unique_hit`](../lean/drafts/MiddleBrown.lean) — The equivalent statement with a unique live hit.

**Proof.** For necessity use B8.111. Conversely use the notation
of B8.110 but allow the next digit $A$ to be final. Always
$1\le z\le w$ and $0\le d\le z$. Equality $z=w$ would give
$z=w=1,d=0$ and violate $z(w+d)=2V$. Thus $w>z$,
$0\le a\le z$, $0\le c<w$ by reduction. By substitution,
$\alpha$ lies between $c/w$ and $(c+a)/(w+z)$, with endpoints
allowed. Put $L=a(c+b)$ and consider the two triples

$$
(x,y,B)=(c,w,A),\quad (c+a,w+z,A+2).
$$

In both cases $ay-zx=\sigma=\pm1$, $2V=z(2y-Bz)$ and
$L=a(2x-Ba)$. Thus

$$
2Vx^2-Ly^2=B-2\sigma x(y-Bz).
$$

At the first endpoint its magnitude is at most $A+2cd$.
For $d=0$ this is at most $w<w^2$. For $d>0$ use
$A\le w-d$, $2d\le w$ and $c\le w-1$ to get at most
$w^2-d$. At the second endpoint $A+2\le y+1$,
$2(z-d)\le y-1$ and $x\le y-1$. Thus the bound there is
$y+1+(y-1)^2<y^2$ since $y\ge3$. The scaled squares at
both endpoints belong to $(L-1,L+1)$, so $2U=L$.

The parity and determinant argument in B8.110 gives $4N+1$
square. The products $q_i(q_{i+1}+q_{i-1})$ strictly increase
where defined, since $q_i$ is positive and nondecreasing for
$i\ge0$ and $q_{i+2}>q_{i+1}$. Thus the only possible hit
is the one in B8.111. If there is no next digit after the last
eligible denominator the answer is negative.

### B8.120 Exact comparison on small inputs

**Plain statement:** For $1\le U<V\le1499$, the three-denominator
test agreed with enumeration of consecutive products on all
1,122,751 pairs. There were 6,348 hits, including 2,528 with
$\gcd(U,V)>1$.

**Proof idea:** The first method generates the continued fraction
using integer complete quotients. It checks both endpoints and the
actual factors at every hit. The second starts from the consecutive
products and enumerates their factorizations without any square roots.

**Computation.** Run this from the project repository.

```sh
nice -n 19 ionice -c3 python3 -I scripts/modular/middle_convergent.py
```

The [script](../scripts/modular/middle_convergent.py) starts with
$(\sqrt N+P)/Q$ at $(P,Q)=(0,V)$. A digit is
$\lfloor(\lfloor\sqrt N\rfloor+P)/Q\rfloor$. For digit $A$,
inversion of the fractional part gives
$P'=AQ-P$ and $Q'=(N-P'^2)/Q$. A zero $Q'$ marks termination.
The other method loops over $1\le h<1499$ and $h<V\le1499$,
retaining $U=h(h+1)/V$ exactly when integral. This covers the
range since $h(h+1)<V^2$ implies $h<V$, and $h<V$ implies
$h(h+1)<V^2$.

The [tests](../tests/test_middle_convergent.py) check direct
squaring through $V=100$, the early and repeated denominators,
two splittings of $7!/4$, and deliberate faults in the columns,
interval, digit and hit sets. The comparison is finite and says
nothing about a fourth Brown index.
