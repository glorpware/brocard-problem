# E7 — Odd-prime isogenies of integral factorial Frey curves

## Result and status

For every integer $A\notin\lbrace0,-1\rbrace$, let

$$
E_A:\quad y^2=x(x-A)(x+1).
$$

This curve has **no rational cyclic isogeny of odd prime degree**.
Every elliptic curve over $\mathbb Q$ rationally isogenous to $E_A$
is, up to $\mathbb Q$-isomorphism, reachable by a sequence of rational
degree-two isogenies (the empty chain includes the starting class).
Both conclusions hold for every quadratic twist of $E_A$.

The proof is unconditional. It uses the published classification of
rational cyclic isogeny degrees, together with an elementary
3-division-polynomial argument. It uses neither abc nor any announcement
adopted as a standing hypothesis by the project.

**Evidence status:** E7.1-E7.3 are `derived`: the complete written
argument passed a fresh hostile AI referee, and the group reductions
also passed a separate independent audit. E7.4 is `computed` over its
stated finite range. This is not external human peer review.
[Full referee report](../docs/research/E7-odd-isogeny-referee.md) and
[group audit](../docs/research/E7-odd-isogeny-group-audit.md). The accompanying Lean source contains auxiliary algebra only
and has not been built: Lean, Lake and the pinned toolchain are absent.
Do not interpret the source as a formalization of this theorem.

This branch complements
[research/side-frey-two-isogeny-optimality](https://github.com/glorpware/brocard-problem/tree/614ff8436c2ed95ea9628db3b985e451a74e4844).
That earlier reservation owns the exact 2-isogeny graph and discriminant
maxima. The result here shows that its completed 2-primary analysis will
already cover the whole rational isogeny class. No graph formula or
discriminant maximum from that branch is asserted or registered here.

## 1. The arithmetic obstruction at degree three

Put

$$
\Psi_A(X)=3X^4+4(1-A)X^3-6AX^2-A^2.
$$

### E7.1 — Exact rational-root classification at integral A

**Plain statement:** For $A\in\mathbb Z$, the polynomial $\Psi_A$ has a rational root
if and only if $A=0$ or $A=-1$. More precisely,

$$
\Psi_0(X)=X^3(3X+4),\qquad
\Psi_{-1}(X)=(X+1)^3(3X-1).
$$

**Proof idea:** Reduce rational roots to denominator one or three, then
classify two coprime squares with difference one or three.

**Proof.** Direct expansion gives

$$
\boxed{\bigl(A+X^2(2X+3)\bigr)^2
       -4\bigl(X(X+1)\bigr)^3=-\Psi_A(X).} \tag{1}
$$

Suppose $\Psi_A(x)=0$, with $x=u/v$ in lowest terms and $v>0$.
The rational-root theorem gives $v\mid3$, because the leading
coefficient is three. Thus $v=1$ or $v=3$.

If $x=0$, substitution gives $A=0$; if $x=-1$, it gives $A=-1$.
Otherwise define

$$
z=\frac{A+x^2(2x+3)}{2x(x+1)}.
$$

Equation (1) implies $z^2=x(x+1)$. Consequently
$(vz)^2=u(u+v)$. A rational number whose square is an integer is an
integer, so $u(u+v)$ is an integer square. Moreover
$\gcd(u,u+v)=\gcd(u,v)=1$.

There is no solution with $-v<u<0$, since that product is negative.
When $u\ge0$, coprimality shows that $u$ and $u+v$ are
nonnegative integer squares. When $u\le-v$, the same is true for
$-u-v$ and $-u$. Their difference is $v$.

For $v=1$, two nonnegative squares differ by one only as $0,1$,
because $(s-r)(s+r)=1$. Hence $x=0,-1$, already treated.

For $v=3$, two nonnegative squares differ by three only as $1,4$,
because $(s-r)(s+r)=3$. Therefore $u=1$ or $u=-4$, giving
$x=1/3$ or $x=-4/3$. Exact substitution gives

$$
\Psi_A(1/3)=-\frac{(A+1)(27A-5)}{27},\qquad
\Psi_A(-4/3)=-\frac{A(27A+32)}{27}. \tag{2}
$$

The first can vanish for integral $A$ only at $-1$, and the second
only at zero. The displayed factorizations prove the converse. $\square$

### Why this is the right polynomial

For the integral Weierstrass model of $E_A$,
$a_1=a_3=a_6=0,\ a_2=1-A,\ a_4=-A$. The standard formula
$\psi_3=3X^4+b_2X^3+3b_4X^2+3b_6X+b_8$ gives exactly $\Psi_A$.
Its roots are the x-coordinates of the nonzero geometric 3-torsion
points. The formula and torsion interpretation are inspected in
Debry, section 1, printed page 597 [D].

A rational cyclic subgroup of order three has the form
$\lbrace O,P,-P\rbrace$. Its Galois stability forces $x(P)\in\mathbb Q$.
Conversely, a rational root of $\psi_3$ gives this stable subgroup:
Galois can only exchange its two nonzero points. The quotient isogeny
is defined over $\mathbb Q$, by the finite-subgroup quotient theorem
[S, Theorem 5.11 and its field-of-definition discussion].
This requires a rational **subgroup**, not a rational point $P$.
Since $A=0,-1$ are precisely the singular models, E7.1
excludes a rational cyclic 3-isogeny for every elliptic curve in the
stated integral family.

There is also a direct algebraic check on the division polynomial.
Writing $f_A(x)=x(x-A)(x+1)$, the tangent doubling formula gives

$$
4f_A(x)\bigl(x(2P)-x(P)\bigr)
=f_A'(x)^2-4f_A(x)(1-A+3x)=-\Psi_A(x).
$$

For a nonsingular point with $f_A(x)\ne0$, $x(2P)=x(P)$
is equivalent to $2P=-P$; $2P=P$ would force $P=O$.
The arithmetic verifier compares this construction with the displayed
specialization of the b-invariant formula. The independently authored
modular checker constructs the b-invariant specialization for its Horner
evaluation and replays certificates with the doubling numerator.

## 2. Why no odd prime other than three needs testing

### E7.2 — Integral Frey curves have no odd-prime cyclic isogenies

**Plain statement:** For every integer $A\ne0,-1$, $E_A$ has no rational
cyclic isogeny of odd prime degree.

**Proof idea:** A curve with full rational 2-torsion and an odd-prime
p-isogeny would give a cyclic 4p-isogeny on a 2-isogenous curve. The
published degree list forces p=3, which E7.1 excludes.

The general group reduction is: if $E/\mathbb Q$ has full rational
2-torsion and admits a rational cyclic p-isogeny for odd prime p, then p=3.

**Proof.** Choose independent nonzero points $P,Q\in E[2]$.
Let $f:E\to E'=E/\langle P\rangle$ be the rational quotient of
degree two, and let $g:E'\to E$ be its dual. The identities
$fg=[2] _ {E'}$ and $gf=[2] _ E$ imply

$$
g(E'[2])=\langle P\rangle.
$$

Indeed, the image is contained in $\ker f=\langle P\rangle$;
the kernel of $g$ has order two, so the image of the four-element
group $E'[2]$ has order two.

Consider $H=g^{-1}(\langle Q\rangle)$. It is a Galois-stable
group of order four. If $T\in H[2]$, its image is in both
$\langle P\rangle$ and $\langle Q\rangle$, hence is zero.
Thus $H[2]=\ker g$ has order two, and $H$ is cyclic.
Using $P$ instead of the independent $Q$ would give a noncyclic
group and would invalidate this step.

Let $C\subset E[p]$ be the rational cyclic subgroup of order p.
Since p is odd, $g:E'[p]\to E[p]$ is a Galois-equivariant
isomorphism: its kernel has order two. The inverse image
$D=(g| _ {E'[p]})^{-1}(C)$ is therefore a stable cyclic group of order p.
The direct sum $H+D$ is cyclic of order $4p$, and is Galois stable.
It defines a rational cyclic $4p$-isogeny on $E'$.

The published cyclic-degree classification [CL, Theorem 4.6] permits

$$
1\le N\le19,\quad\text{or}\quad
N\in\lbrace21,25,27,37,43,67,163\rbrace.
$$

Of these degrees, only $12$ equals $4p$ for an odd prime p.
Hence p=3. $\square$

This argument uses the classification for a cyclic kernel on a
2-isogenous curve; it does not confuse rational torsion orders with
rational isogeny degrees. The classification also covers CM curves.
No non-CM assumption is imposed on $E_A$.

Since the three distinct points $(0,0),(A,0),(-1,0)$ give full
rational 2-torsion on $E_A$, E7.1 and this reduction prove:

#### Conclusion — No odd-prime edges

For every integer $A\ne0,-1$, $E_A$ has no rational cyclic
isogeny of odd prime degree.

## 3. The full rational isogeny class and quadratic twists

### E7.3 — The full rational class, including quadratic twists

**Plain statement:** For every $A\in\mathbb Z\setminus\lbrace0,-1\rbrace$, every nonzero rational
isogeny $\phi:E_A\to F$ factors as

$$
\phi=\theta\circ[r]
$$

for some positive integer r and a rational cyclic isogeny
$\theta:E_A\to F$ of degree a power of two. Consequently the full
rational isogeny class is the component generated by rational
degree-two isogenies, up to rational isomorphism. Degree $2^0=1$ is
allowed. The same conclusions hold for every quadratic twist.

**Proof idea:** Remove the full multiplication kernel from any isogeny,
leaving a cyclic kernel. Every odd-prime divisor would contradict E7.2.
Twisting changes the Galois action by a scalar sign, which preserves
subgroup stability.

**Proof.** In characteristic zero a finite geometric kernel K has
invariant factors
$K\simeq\mathbb Z/r\mathbb Z\times\mathbb Z/s\mathbb Z$, $r\mid s$.
The subgroup $K[r]$ has $r^2$ elements, so it equals $E_A[r]$.
Thus $\phi$ factors through $[r]$. The remaining isogeny $\theta$
has kernel $[r]K$, which is cyclic of order $s/r$.
Its rationality follows from uniqueness of the factorization:
Galois fixes $\phi$ and $[r]$, so fixes $\theta$.

If an odd prime p divided $s/r$, the unique order-p subgroup of
$\ker\theta$ would be Galois stable, contradicting E7.2.
Hence $s/r$ is a power of two. The unique subgroups of the successive
orders in this cyclic kernel are Galois stable; quotienting them
successively factors $\theta$ into rational 2-isogenies. $\square$

The no-odd-prime conclusion also holds at **every vertex** of this
class. A 2-power isogeny induces a Galois-equivariant isomorphism on
p-torsion for every odd p, so a stable order-p subgroup at another
vertex would pull back to one on $E_A$.

The degree of an arbitrary isogeny need not be a power of two.
For example $[3]$ always has degree nine and kernel
$E_A[3]\simeq(\mathbb Z/3\mathbb Z)^2$. The theorem concerns cyclic
kernels and possible target curves. It preserves this necessary
distinction.

#### Quadratic twists

Fix $d\in\mathbb Q^\times$. One model of the quadratic twist is

$$
E_A^{(d)}:\quad y^2=x(x-dA)(x+d).
$$

Over $\mathbb Q(\sqrt d)$ it is isomorphic to $E_A$, with Galois
actions differing by a scalar sign. Every subgroup is invariant under
negation. Hence a cyclic subgroup of any given order is Galois stable
on the twist exactly when its corresponding subgroup is stable on
$E_A$. E7.2 applies to the twist, and E7.3 then applies
with that twist as its starting curve.

This is a statement about quadratic twists, including at CM parameters;
it makes no claim about all higher-order twists at exceptional j-values.

## 4. Exact consequences for the factorial equation

Suppose $n!+1=m^2$, with $m>0$ and $n\ge4$, and put
$a=(m-1)/2$, $b=a+1$. Choose the even integer $A$ from
$\lbrace a,-b\rbrace$, as in E3.2. It is different from zero and minus one.
The Frey curve attached to this hypothetical solution therefore has
no odd-prime edge anywhere in its rational isogeny class.

For $n\ge8$, E3.2 already identifies its conductor as
$P_n=\prod_{p\le n}p$. The new theorem settles the missing
completeness issue for discriminant amplification: once every curve
in its rational 2-isogeny component has been considered, passing to
odd-degree cyclic isogenies cannot reveal another rational curve.
Any maximum of absolute global minimal discriminants established for that component
is therefore the maximum for the full rational isogeny class.

This does **not** establish the 2-component maximum itself, a Szpiro
constant, a new bound on n, or exclusion of any new index. The known
solutions remain compatible. The practical next question is whether
the complete discriminant envelope, together with a justified numerical
inequality, can reach an already certified factorial range.

## 5. Failed stronger statements and exact controls

Integrality of A cannot be discarded. These nonsingular rational
parameters have rational roots of the 3-division polynomial:

| A | Rational root x | What it tests |
|---|---:|---|
| $5/27$ | $1/3$ | Rational 3-isogeny without a rational point in this kernel |
| $-32/27$ | $-4/3$ | Negative x and negative A |
| $-128/3$ | $16/9$ | A rational point of order three, with $y=400/27$ |

For the first row, $y^2=16/243$, a nonsquare in $\mathbb Q$.
The two geometric points still form a rational kernel. For the last
row direct doubling gives $(x,y)\mapsto(x,-y)$.
Thus full rational 2-torsion alone does not exclude odd-prime isogenies.

An adjacent pair of integer roots is also substantive. Clearing
denominators in the last example produces

$$
Y^2=X(X+384)(X+9),\qquad P=(16,400),
$$

with $2P=-P$. Its three roots are integral but have no difference one.

The polynomial cases $A=0,-1$ are positive root controls and singular
curves, not exceptions among elliptic curves. The second failed stronger
claim, that every isogeny degree must be a power of two, is refuted
uniformly by $[3]$.

## 6. Finite verification

### E7.4 — Two exact rational-root checks

**Plain statement:** All 511 nonsingular integral parameters in
$-256\le A\le256$ pass two independent exact checks: the division
polynomial has no rational root in every case. This finite computation
is separate from the infinite theorem.

**Proof idea:** One implementation exhausts all 26,124 candidates supplied
by the rational-root theorem. A separately authored implementation gives
a prime $p\ne3$ where the quartic has no root in $\mathbb F_p$ for each
parameter; any rational root would reduce at that prime because its
reduced denominator divides three. All witness primes are at most 29.

Both outputs reproduce byte for byte. The modular certificate is replayed
using the doubling numerator, independently of its producer's Horner
evaluation. Singular and four nonintegral controls were also checked by
the referee. The additional 162 rational-parameter controls are reported
as one-program controls, outside the dual-method claim range.

[Arithmetic report](../docs/data/E7-odd-isogeny-arithmetic.json) ·
[Modular certificate](../docs/data/E7-odd-isogeny-modular.json) ·
[Commands and scope](../docs/research/E7-odd-isogeny-handoff.md).

## Sources and reproducibility

[D] Christophe Debry, *Beyond two criteria for supersingularity:
coefficients of division polynomials*, Journal de Theorie des Nombres
de Bordeaux 26(3) (2014), 595-605.
[Primary PDF](https://www.numdam.org/item/JTNB_2014__26_3_595_0.pdf).
Section 1, printed p.597: general $\psi_3$, b-invariants, and the torsion
interpretation. Opened and inspected in this research.

[CL] Garen Chiloyan and Alvaro Lozano-Robledo, *A classification of
isogeny-torsion graphs of Q-isogeny classes of elliptic curves*,
Transactions of the London Mathematical Society (2021),
[DOI 10.1112/tlm3.12024](https://doi.org/10.1112/tlm3.12024);
[author preprint, arXiv:2001.05616v3](https://arxiv.org/pdf/2001.05616).
Theorem 4.6, printed p.8: the complete cyclic-degree list.
Theorem 4.3 and the graph tables were read for context but are not
needed for the proof above. The original Kenku proof was not accessible;
it is not represented here as read.

[S] Andrew Sutherland, MIT 18.783, Fall 2025, Lecture 5,
[Isogeny kernels and division polynomials](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec05.pdf).
Theorem 5.11 and its adjoining discussion: finite stable subgroups,
quotients and fields of definition. Theorem 5.25: degree of $[r]$.
Opened and inspected. We do not use its general prime-degree
factorization corollary to assert rationality of arbitrary intermediate
subgroups; the rational cyclic-kernel factorization is proved above.

Finite computation and review commands are recorded in
[the handoff](../docs/research/E7-odd-isogeny-handoff.md). No mathematical
priority claim is made; the new contribution is the proved repository
reduction and its precise application to the factorial Frey family. The finite controls test
formulas, signs and exceptional parameters; the infinite theorem rests
on the written proof, not extrapolation from a scan.

## Continuation (2026-12-11)

[E7.5–E7.10: pure cubic S-class obstruction and full mod-3 image](E7-pure-cubic-sclass.md) gives the next written deductions and finite parity certificates. These new proofs await independent review; the earlier E7.1–E7.3 review status is unchanged.
