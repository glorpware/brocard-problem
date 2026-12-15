# Binary powering for the modular reconstruction

Use the [partial powers](B-partial-powers.md) of B8.121.
Write $N=UV=DE$, $E-D=\sigma=\pm1$, $z=\gcd(D,V)$,
$q=V/z$, $a=E/q$ and $b=\sigma a$. Then $V>1$,
$Vb^2-bz-Uz^2=0$ and $\gcd(z,q)=1$. This construction
also works for coprime reference factors.

### B8.126 An integral lift including the prime two

**Plain statement:** Define

$$
F(x,y)=Vx^2-xy-Uy^2,\qquad
 (x,y)\ast(u,v)=(Vxu+Uyv,\mkern5mu V(xv+yu)-yv).
$$

For $k\ge1$ take $(x,y)$ to be the $(k+1)$-st power of
$(0,1)$ under $\ast$. Then $y$ is a unit modulo $V$ and

$$
F(x,y)=V^k(-U)^{k+1},\qquad
 v_p(by-xz)=k v_p(V)+(k+1)v_p(U)\quad(p\mid q)
$$

for every prime indicated, including two. One can compute the
residue $xy^{-1}\bmod V^k$ with $O(\log(k+1))$ products of
pairs and one modular inversion.

**Proof idea:** The quadratic error of a product is the product of
the two errors times $V$. This allows repeated squaring. The error
factors again using the exact neighbor equation. The second factor
is a unit even when an odd-prime argument based on doubling a
coefficient would fail.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.liftPair_add`](../lean/drafts/SupportBinary.lean) — Composition of two positive powers, including squaring.
- [`Brocard.Draft.Support.liftPair_unit`](../lean/drafts/SupportBinary.lean) — The second coordinate is a unit modulo V.
- [`Brocard.Draft.Support.liftPair_form`](../lean/drafts/SupportBinary.lean) — The integral error before any reduction.
- [`Brocard.Draft.Support.liftPair_residue`](../lean/drafts/SupportBinaryResidue.lean) — Agreement with the original recurrence after clearing the denominator.
- [`Brocard.Draft.Support.liftPair_valuation`](../lean/drafts/SupportBinaryValuation.lean) — The exact integral valuation at every prime of q prime to z.

**Proof.** The product is commutative and associative. For instance,
the assignment

$$
(x,y)\longmapsto
 \begin{pmatrix}Vx&Uy\cr Vy&Vx-y\end{pmatrix}
$$

is injective and multiplication of matrices gives exactly $\ast$.
The determinant is $V F(x,y)$, so
$F((x,y)\ast(u,v))=V F(x,y) F(u,v)$. Induction gives the displayed
error and $y\equiv(-1)^k\bmod V$. Next

$$
z F(x,y)=(by-xz)\bigl(y-q(by+xz)\bigr)
$$

since $qb^2-b=Uz$. The second factor is prime to $q$, as is $z$.
The error is nonzero, giving the exact valuation at each prime
of $q$. This equality is for the **integral** pair before any
modular reduction.

For the computation reduce both entries modulo $V^k$ after every
product. Square the initial pair successively, then multiply the
pairs corresponding to the nonzero binary digits of $k+1$.
This costs at most $2\lfloor\log_2(k+1)\rfloor$ products.
Invert the final second entry once. The resulting $r$ satisfies
$F(r,1)\equiv0\bmod V^k$. There is at most one such residue,
since $F(s,1)-F(t,1)=(s-t)(V(s+t)-1)$. It equals the iterate
$r_k$ in B8.121. Indeed $F(r_j,1)=r_{j+1}-r_j$ and each
successive difference gains a factor $V$ by the recurrence.
Thus the same precision and recovery tests apply, including
when the numerator residue is a nonunit.

This counts pair multiplications. It gives no savings estimate for
the cost of preparing $V$ or expanding a rational continued fraction.

For example take $D=3,E=4,U=6,V=2$. Then $q=2,z=1,b=2$.
At depth two the integral pair is $(-6,13)$, giving $by-xz=32$.
The unreduced iterate is $r_2=66$ and $b-r_2z=-64$. These
two errors have different valuations even though both constructions
give the residue $2\bmod4$.

### B8.127 Two finite comparisons

**Plain statement:** For primes $2,3,5,7,11$, take all positive
exponent vectors up to $(5,4,3,2,2)$ coordinatewise and all
budgets from zero through five. All 1,440 maxima from B8.123
agree with exhaustive enumeration. For $1\le h\le500$, every
divisor $V>1$ of $h(h+1)$, both orientations of the two neighbors
and $1\le k\le4$, all 127,456 lift checks agree.

**Proof idea:** Compare exact rational scores and verify that the
selected powers attain the score. Check the cap inequalities when
applicable. In the second comparison use the original recurrence,
the integral and modular binary products, and factors constructed
directly from the given neighbors. Trial division of $q$ supplies
the primes at which to check the exact valuation.

The recovery test sees only $U,V,k$. The two ways of choosing
the largest denominator bound $Z$ give the following counts, with
$R=h+1$. Each recovery has a unique orientation.

| Test | Recovered signed slopes | Of these, nonunit residues |
| --- | ---: | ---: |
| $V^{k+1}>2RZ^{2k+2}$ | 34,817 | 14,010 |
| $V^k>2\lfloor RZ/V\rfloor Z^{2k+1}$ | 34,825 | 14,012 |

For instance $U=2,V=6,k=4$ gives $b=-1,z=2$ only under
the second bound. Both tests use strict inequalities. A zero
numerator bound allows no recovery. This is a finite check.

Run `python3 -I scripts/modular/partial_power_check.py` from
the repository root. See [the implementation](../scripts/modular/partial_power_check.py)
and its [boundary and fault tests](../tests/test_partial_power_check.py).
