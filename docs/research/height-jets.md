# A normalized jet from finite extensions

This gives a second way to supply J₁ in the [arithmetic criterion](height-traces.md).
It uses ordinary finite extensions of $\mathbb Q_p$ and does not require
a spectral inequality, period ring, or a theorem on abc.

**Theorem.** For every prime $p$ there exists a jet in the sense of
[H, equation (1)](conditional-height.md#1-the-height-input) with $Dp=1$.
In fact the values can be taken in $\overline{\mathbb Q} _ p$.

Fix $p$ and an algebraic closure with valuation $V(p)=1$. Write
$\mathcal O$ for its valuation ring, and $\mathcal O_K$ for the ring of
integers of any finite subextension $K$. Congruences below in a larger
field are interpreted in its valuation ring. In particular
$x\equiv y\bmod u\mathcal O$ means $V(x-y)\ge V(u)$ for $u\ne0$.
The main point is to match the operators on a smaller field **modulo
the argument**, which is stronger than agreement modulo integral values.

## 1. A finite field extension

Let $K_0$ be the maximal unramified subextension of $K/\mathbb Q_p$,
$A=\mathcal O_{K_0}$, and let $\pi$ be a uniformizer of $K$.
Then $\mathcal O_K=A[\pi]$ and the minimal polynomial $E$ of $\pi$
over $K_0$ is Eisenstein of degree $e=[K:K_0]$. In particular
$V(\pi)=1/e$, $V(E(0))=1$, and $E'(\pi)\ne0$ by separability.
This includes $e=1$. These facts follow from [the local field results
listed below](#references), since the residue fields are finite.

For nonzero $x\in\mathcal O_K$, put $n=eV(x)$ and write
$x=\pi^n U_x(\pi)$, with $U_x\in A[X]$ the polynomial of degree
less than $e$ for the unit $x/\pi^n$. Put $P_x(X)=X^nU_x(X)$ and
$P_0=0$. Then $P_x(\pi)=x$. Write

$$
P_p(X)-p=E(X)Q(X),\qquad Q\in A[X].
$$

Indeed division by the monic $E$ is integral and the remainder vanishes.
Since $P_p(0)=0$, $Q(0)=-p/E(0)$ is a unit. Hence $Q(\pi)$ is a unit
and $P_p'(\pi)=E'(\pi)Q(\pi)\ne0$. Define

$$
T_K(x)=\frac{P_x'(\pi)}{P_p'(\pi)} .
$$

Thus $T_K(p)=1$. If $R\in A[X]$ vanishes at $\pi$, then
$R'(\pi)/P_p'(\pi)\in\mathcal O_K$ by the same division by $E$.
This proves the additive error bound on using $R=P_{x+y}-P_x-P_y$.
For nonzero $x,y$ of orders $n,m$ the difference
$P_{xy}-P_xP_y$ is $X^{n+m}(U_{xy}-U_xU_y)$. The parenthesis
vanishes at $\pi$. Consequently the product error lies in
$\pi^{n+m}\mathcal O_K=xy\mathcal O_K$. The zero cases are exact.
This proves both jet rules. Finally $T_K(A)\subseteq\mathcal O_K$,
since for $a\in A$ the polynomial $P_a-a$ vanishes at $\pi$.

## 2. Matching two levels

Let $K\subseteq L$ be finite subextensions. Their maximal unramified
subfields are nested, since $K_0$ is also an unramified subfield of
$L$. For $D$ equal to any unit multiple of $T_K$ or $T_L$,
its values on $A$ are integral. We claim that for each nonzero
$x\in\mathcal O_K$,

$$
D x \equiv P_x'(\pi)D\pi \pmod{x\mathcal O}. \tag{18}
$$

Here $\pi,P_x$ are the choices at the **smaller** level, even for
$D$ from the larger one. Indeed the rules on integral inputs give
ordinary differentiation modulo $\mathcal O$ for $U_x(\pi)$, because
all coefficients have integral derivative. For $n\ge1$ induction
using the product rule gives
$D(\pi^n)\equiv n\pi^{n-1}D\pi\bmod\pi^n\mathcal O$.
Apply the product rule to $\pi^nU_x(\pi)$. The error for $U_x$
gets multiplied by $\pi^n$, exactly the precision needed. When $n=0$
the ordinary polynomial calculation suffices. The argument uses no
bound on $D\pi$ itself.

For $x=p$, (18) and $V(Dp)=0$ show
$V(P_p'(\pi)D\pi)=0$. It follows that a chosen unit multiple $D_K$
of $T_K$ and the raw operator $T_L$ have nonzero values of the same
valuation on $\pi$. Set

$$
D_L=\frac{D_K\pi}{T_L\pi}\thinspace T_L .
$$

The scalar is a unit of $L$. Both error estimates are therefore preserved
and $D_Lp$ is still a unit. Now (18) applied twice gives
$D_Lx-D_Kx\in x\mathcal O$ for every $x\in\mathcal O_K$, including
zero. We require exact matching only at the chosen uniformizer.

## 3. Passing to the algebraic closure

There is an increasing sequence of finite extensions $K_i$ with
$K_0=\mathbb Q_p$ and union $\overline{\mathbb Q} _ p$. Here the
subscript denotes a level in the sequence. To see this, enumerate the
countably many elements of the closure algebraic over $\mathbb Q$ and
adjoin them successively to $\mathbb Q_p$. For any $x$ algebraic over
$\mathbb Q_p$, approximate its monic minimal polynomial coefficient by
coefficient by monic polynomials over $\mathbb Q$ of the same degree.
Evaluations at $x$ tend to zero. Each evaluation is the product of
the differences between $x$ and the roots, so there are roots arbitrarily
close to $x$. By [Krasner's lemma](#references) a close enough such root
generates a field over $\mathbb Q_p$ containing $x$. If $x\in\mathbb Q_p$
there is nothing to show. This proves the union assertion without
assuming that $\mathbb Q_p$ is countable.

Start with $D_0=T_{\mathbb Q_p}$. Choose $D_{i+1}$ from $D_i$ by
§2. For each $x\in\mathcal O$ define $Dx$ to be its value at the
**first** level containing it. In particular $Dp=1$. At every later
level $j$, $Dx-D_jx\in x\mathcal O$ by finite addition. For integral
$x,y$ choose one level containing both. Changing its values at
$x,y,x+y$ to the selected values alters the additive error only by
an integral element. For the product rule the changes belong to
$xy\mathcal O$, $x(y\mathcal O)$ and $y(x\mathcal O)$ respectively.
Thus the global operator obeys both rules. Embed its values in
$\mathbb C_p$ to obtain exactly the desired codomain. No continuity
or convergence of a sequence of derivatives is required. $\square$

## Consequence for H

Combine this result with the [trace argument](height-traces.md).
It gives **H if and only if (T)** in ordinary mathematics. This existence
proof supplies the jet needed for the reverse implication. The
[separate Lean proof of H](height-verification.md) implies (T) directly.
The [alternative construction](height-traces.md#a-local-source-for-normalized-jets)
uses OpenAI's local Fontaine data.

One can also read off **every** admissible assignment. Use the same
formula for $A(k)$ at all $k>2$ with $4\nmid k$, independently of
the cutoff and the condition at 3. For $k>2$ and $N>0$, the local
tests alone hold exactly when

* $4\nmid k$,
* $N\mid A(k)$, and
* every prime appearing just once in $A(k)$ divides $N$.

Necessity follows from the exponent table, without imposing the
separate minimum exponent at 3. For sufficiency start with the
canonical assignment. Lowering a positive exponent to another
positive exponent weakens both bounds with the same sign. If the
canonical exponent is at least two, its derivative threshold is
nonnegative. Since $Dz-D(z-\varepsilon)$ is integral for every jet,
one can also lower this exponent to zero. A simple prime cannot be
dropped. This proves the characterization. H additionally requires
$k\ge2^{36}$ and $3^5\mid N$.

## References

Andrew V. Sutherland, 2025, *18.785 Number Theory I*, MIT lecture notes.

- [Lecture 10, Extensions of complete DVRs](https://math.mit.edu/classes/18.785/2025/LectureNotes10.pdf),
  Theorems 10.4 and 10.22. These give the extended valuation, maximal
  unramified subfield, and totally ramified extension above it.
- [Lecture 11, Totally ramified extensions and Krasner’s lemma](https://math.mit.edu/classes/18.785/2025/LectureNotes11.pdf),
  Theorem 11.5 and Lemma 11.17. We use the integral generator and
  Eisenstein description, then the inclusion of fields from proximity
  to a separable element. The operator construction is our argument.

This is an AI-authored proof. The [Lean file](../../lean/drafts/ConditionalHeight/JetTower.lean)
checks the scaling and gluing from the stated tower assumptions.
The construction of the finite levels and their comparison remain written
arguments. The [other route](height-traces.md#a-local-source-for-normalized-jets)
uses local Fontaine data and supplies J₁ in Lean without those assumptions.
