# Distances between two reflected pairs at one prime

Fix an odd prime $p$. For an index $0\le x\le(p-1)/2$ write
$x'=p-1-x$. Call $x$ a hit here when $p^2$ divides both $x!+1$
and $x'!+1$. The midpoint is allowed. We compare **two** hits.
Their distance is also the difference of their radii in
[U1.19–21](W-structural-drafts.md). This is a stronger hypothesis
than divisibility of either central product alone.

For a positive integer $m$ put

$$
F_m(T)=\prod_{j=0}^{m-1}(T-j(j+1))-1,\qquad
 D_m=|\operatorname{Res}(F_m,F_m')|.
$$

The integer $D_m$ is the absolute discriminant, with $D_1=1$.
These AI arguments need no abc or zeta hypothesis. The related
mixed-precision discussion in [U3.10](U-correlated-prime-witnesses.md)
is background. We give the full argument used here.

### U1.22 A stationary root from two reflected products

**Plain statement:** Suppose $x<y=x+2m\le(p-1)/2$. It suffices that
$x!\equiv y!$ and $y'!\equiv x'!$ modulo $p^2$, even with different
residues for the two congruences. Then for $t=(x+m)(x+m+1)$,

$$
p^2\mid F_m(t),\qquad p\mid F_m'(t).
$$

The reduced values of $t$ are distinct for distinct starts at the same
gap.

**Proof idea:** Compress the even block by pairing its outside factors.
Reflection shifts the compressed argument by a single multiple of $p$
whose coefficient is a unit. Subtract the two polynomial values to
recover a derivative modulo $p$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ReflectedGap.stationary`](../lean/drafts/ReflectedStationary.lean) — Compression and the derivative test. The same file gives injectivity in arg_separate.

**Proof.** Write $P_d(X)=\prod_{j=1}^d(X+j)$. Pair
$(x+m-j)(x+m+1+j)=t-j(j+1)$. Thus $P_{2m}(x)-1=F_m(t)$.
The second start $y'=p-1-x-2m$ gives

$$
t'=(p-1-x-m)(p-x-m)=t+p(p-2x-2m-1).
$$

Both starts have factorial prime to $p$, so both polynomial values
are zero modulo $p^2$. Taylor expansion over the integers gives
$p^2\mid p(p-x-y-1)F_m'(t)$. Since $0<p-x-y-1<p$, this proves the
claim. For distinct starts with centers $u=x+m$ and $v=z+m$ the
difference of arguments is $(u-v)(u+v+1)$. Both factors are units
modulo $p$ because the centers lie strictly below $(p-1)/2$.

### U1.23 Charging all pairs to one discriminant

**Plain statement:** If $s$ starts satisfy U1.22 at gap $2m$ for one
prime, then

$$
2s\le m,\qquad p^{2s}\mid D_m,\qquad
 1\le D_m\le m^{2m^2-m}.
$$

For any such pair, as $p\to\infty$ the gap $2m$ is at least
$(2\sqrt2-o(1))\sqrt{\log p/\log\log p}$.

**Proof idea:** Each compressed start is a distinct double root
modulo $p$. If the second derivative is a unit, adjust the root
by a multiple of $p$ to kill the derivative modulo $p^2$. Otherwise
evaluation and differentiation give two independent rows modulo $p$.
All the rows used this way are independent together. Compare with
the product of the values at the real critical points.

**Proof.** Abbreviate $F=F_m$. Distinct double roots give $2s\le m$
by degree. In the monomial basis of $\mathbb Z[T]/(F)$ take the
matrix $M$ of multiplication by $F'$, whose determinant has absolute
value $D_m$. For each of the $s$ integers $t$ just obtained, use
one of two constructions.

- If $p\nmid F''(t)$ choose $z$ with
  $F'(t)/p+zF''(t)\equiv0\bmod p$. At $t_\ast=t+pz$ both $F$ and $F'$
  vanish modulo $p^2$. The row evaluating degree $<m$ representatives
  at $t_\ast$ therefore annihilates $M$ modulo $p^2$.
- If $p\mid F''(t)$, both evaluation at $t$ and evaluation of the
  derivative at $t$ annihilate $M$ modulo $p$. Indeed both $F'B$ and
  its derivative vanish there for every polynomial $B$, and reducing
  modulo $F$ preserves this property because $F,F'$ also vanish.

Modulo $p$ these rows are independent by polynomial interpolation:
prescribe the values modulo $T-t$ in the first case and modulo
$(T-t)^2$ in the second. The factors are coprime and their combined
degree is at most $m$. Complete the rows to a square integer matrix
with determinant prime to $p$ by extending a basis modulo $p$.
Multiplication on the left gives two factors of $p$ per start in the
determinant, proving the divisibility.

The polynomial $P_{2m}-1$ is separable over $\mathbb Q$ by
[U1.12](../docs/research/U-resonant-spacing.md). As it is the
composition $F_m((X+m)(X+m+1))$, a repeated complex root of $F_m$
would give one of $P_{2m}-1$. This proves $D_m>0$.
For $m\ge2$ the $m-1$ critical points of $F_m$ are real and in
$[0,m(m-1)]$ by Rolle applied to $F_m+1$. There
$|F_m|\le (m(m-1))^m+1\le m^{2m}$. The resultant is, up to sign,
$m^m$ times the product of $F_m$ at these points. This proves the
bound, also valid at $m=1$. Now $p^2\le D_m$ implies
$\log p\le m^2\log m$. If $m\le\sqrt{\log p}$ substitute
$\log m\le(\log\log p)/2$. Larger $m$ suffice directly.

### U1.24 A count on intervals of radii

**Plain statement:** Suppose the hits of one parity in an interval
of span $2H$ number $k$. For any integer $J\ge1$,

$$
(J+1)k\le H+J+1+
 \min\left(\tfrac12\binom{J+2}3,\space
 \frac{J(J+1)^2(J+2)}{12}\frac{\log J}{\log p}\right).
$$

**Proof idea:** Divide the differences of indices by two, then apply
the translate count from W1.13. At every gap use the better of the
degree bound and the determinant bound. Summing each separately gives
the stated closed form.

**Proof.** The compressed gap $m$ occurs at most $m/2$ times by
U1.23 and also at most $m^2\log m/\log p$ times there. As in
[W1.13](W-long-successors.md), translate the compressed indices by
$0,\ldots,J$. A gap $m$ contributes $J+1-m$ times to the total of
the pair intersections. The two sums of $(J+1-m)m^i$ from $1$ to $J$
for $i=1,2$ are respectively $\binom{J+2}3$ and
$J(J+1)^2(J+2)/12$, by induction on $J$. Bound $\log m$ by $\log J$
to finish.

### U1.25 Certificates for the first eight even gaps

**Plain statement:** For $1\le m\le8$, the absolute discriminants
$D_m$ have no repeated prime factor above $2m$. The certificate gives
a factorization and an integer polynomial identity

$$
A_m F_m+B_m(F_m')^2=D_m
$$

in every case.

**Proof idea:** Compute the Sylvester determinant by fraction-free
elimination. Independently compute the determinant of the matrix
of Newton sums. Its factorization as a Vandermonde matrix times its
transpose gives the discriminant. Check the identities at more points
than their degrees, then verify every prime factor by order witnesses.

Run from the repository root with

```sh
python3 -I scripts/modular/reflected_gap.py
```

The [script](../scripts/modular/reflected_gap.py) reads the
[certificate](../docs/data/u-reflected-gap.json). The two determinant
methods agree. The second constructs the coefficients by elementary
symmetric sums and expands by subsets of columns. For the Newton sums
$s_i$ of the roots of $F_m$, including $s_0=m$, its matrix is
$(s_{i+j}) _ {0\le i,j<m}$. Newton's recursion follows by comparing
coefficients in the formal expansion of $F_m'/F_m$ at infinity.

| $2m$ | Decimal digits of $D_m$ | Primes of multiplicity at least two |
| --- | --- | --- |
| 2 | 1 | None |
| 4 | 1 | 2 |
| 6 | 4 | None |
| 8 | 10 | 2 |
| 10 | 19 | None |
| 12 | 32 | 2 |
| 14 | 49 | 3 |
| 16 | 71 | 2 |

The calculation is finite. To reproduce it, the two coefficient
arrays in each case use ascending order. They are obtained by
multiplying the Bézout identity for $F_m$ and $(F_m')^2$ over
$\mathbb Q$ by $D_m$. Verification uses only integer arithmetic.
For a listed prime $q>2$ the record gives a generator and all
prime factors of $q-1$ with multiplicities, each certified earlier
or equal to two. The verifier checks the full order by modular powers.
It also checks with binary powering that the order stays $q-1$
modulo every prime divisor of $q$, using gcds. No probable-prime
result is used.

### U1.26 At least eighteen between two lower endpoints

**Plain statement:** For any odd prime, two distinct hits in $[0,(p-1)/2]$ are at least 18 apart. In particular any
two reflected pairs of odd indices whose four factorial successors
are all divisible by $p^2$ have radii differing by at least 18.
This remains true with a self-reflected hit at the midpoint.

**Proof idea:** Each short gap would give a stationary compressed
argument. The integer identities in U1.25 force a square divisor of
the corresponding constant. All repeated factors are too small
for the indices to lie below $p$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.ReflectedGap.no_short`](../lean/drafts/ReflectedGapCertificates.lean) — The eight identities, factorizations and Lucas certificates for the finite step.
- [`Brocard.Draft.ReflectedGap.endpoint_gap`](../lean/drafts/ReflectedEndpointGap.lean) — The gap under four divisibilities. The same file treats general even gaps and supplies parity via Wilson.

**Proof.** All hits are odd. Indeed Wilson gives
$-1\equiv(-1)^x x!\thinspace x'!\equiv(-1)^x\bmod p$, including at the
midpoint. Suppose $y-x=2m\le16$. The hypotheses of U1.22 hold with
all four residues equal to $-1$. We have $2m<p$, and
$p^2\mid F_m(t)$ and $p\mid F_m'(t)$. Here is a certificate proof
of the contradiction. In the eight displayed cases the arrays in U1.25
satisfy $\deg A_m\le2m-3$ and $\deg B_m\le m-1$, with $A_1=0$.
Consequently the identity has degree at most $3m-3$. Its verified
values at $0,\ldots,3m-3$ prove the identity over the integers.
For example at gap four it is

$$
-4(T^2-2T-1)+(2T-2)^2=8.
$$

For each proposed prime $q$, the order check works inductively.
If $g^{q-1}=1\bmod q$ but $g^{(q-1)/\ell}\ne1\bmod q$ for every
prime $\ell\mid q-1$, the order is $q-1$. All $q-1$ nonzero
residues must therefore be units, proving primality. The exact products
in the certificate now imply $p^2\nmid D_m$ for $p>2m$. Evaluation
of the identity at $t$ gives the opposite divisibility. This also
proves the conclusion for the more general two equalities in U1.22.

For comparison, [U1.17](U-external-prime-depth.md) bounds one pair's
distance across the midpoint. Here it is the **difference of two
radii** that matters. No exclusion at gap 18 is claimed.

**The gap-four question in the [Lean notebook](../docs/research/lean-ideas.md).**
Even $x!\equiv y!$ and $H_x\equiv H_y\bmod p$ suffice here, where
$H_j=\sum_{i=1}^j1/i$ in $\mathbb F_p$. By the product rule these
give $P_4(x)=1$, $P_4'(x)=0$ modulo $p$. As $2x+5=x+y+1$ is a
unit, the compressed derivative $2(t-1)$ vanishes. But $F_2(1)=-2$
is nonzero.

The harmonic and central tests alone still allow gap four if the
midpoint is included. Take $p=11$ and radii zero and four. The
central defects are zero and $105^2-4^4=89\cdot121$. Also
$H_1=H_5=W_{11}=1\bmod11$ since $H_5=137/60$ and
$(10!+1)/11=329891$. Yet $1!+1$ and $9!+1$ are both $2\bmod121$,
while $5!+1=121$. The missing test is the initial factorial
congruence in [U1.11](U-external-prime-depth.md).
