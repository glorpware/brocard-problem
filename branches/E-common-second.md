# A common part of the two second pairings

Keep $B,b=B^2,a=B^2-1$ and $A_\pm$ from
[E3.128](E-square-pairing.md). Thus $B\ge2$ and $32\mid ab$.
For $D=\pm1$ write
$$
 E_D:y^2=x(x+Da)(x+Db),\quad
 C_D:y^2=x(x^2-2D(2a+1)x+1).
$$
Use $\beta_2^D$ for the ordinary Cassels–Tate pairing on
$\operatorname{Sel}_2(E_D)$ with values in $\{1,-1\}$. The
calculation works without the odd prime hypothesis in E3.102.
Transferring it to $C_-$ by E3.127 will require that hypothesis.

### E3.129 The same formula on both signs

**Plain statement:** Use the subspace $H_0$ of positive squarefree
$d$ supported on primes $1\bmod4$ in $A_-\cup A_+$, with
$d\equiv1\bmod8$ and $(d/q)=1$ at **every** odd $q\mid B$.
The triples $(d,d,1)$ belong to both two-Selmer groups, with
the roots in the order $0,-Da,-Db$. For $d,e\in H_0$,
$$
 \beta_2^+(d,e)=\beta_2^-(d,e)=\prod_{p\in A_+}(d,e)_p.     \tag{1}
$$

**Proof idea:** The correction of E3.128 disappears on $H_0$.
For the other sign, write $d$ as a sum of two squares to find
both tangents. Away from primes of $a$ one obtains a trivial
symbol. Over the primes of $a$ the two tangents can be compared
even when their coefficients become singular on reduction.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.negative_tangent`](../lean/drafts/NegativeTangents.lean) — Factorization for a tangent on the negative covering and the auxiliary divided-line identity.
- [`Brocard.Draft.Frey.negative_residue`](../lean/drafts/NegativeTangents.lean) — The square factor at primes of B + 1 when d is a unit.
- [`Brocard.Draft.Frey.shared_prime_square`](../lean/drafts/SharedPrime.lean) — The nonzero square residue after division by d, given the local equations and the sign choice.

**Proof.** Only the negative sign remains by E3.128. Its two
quadrics, on setting the denominator to one, are
$$
 dY^2=w^2+1,\qquad dX^2=w^2+B^2.                           \tag{2}
$$
They represent $(d,d,1)$ by the same full two-descent as
[E3.73, §15](../docs/research/web-frey-two-selmer-growth.md).
We check local solubility before evaluating. At infinity, at two
and at odd primes of $B$, $d$ is locally square and there is
a point with denominator zero. At an odd prime outside $aB$
all unit pairs are in the Kummer image. Indeed, all roots and
root differences are integral with the **differences** units.
For each coordinate the valuation of a negative-valuation
$x$ must be even by the curve equation, and a positive valuation
of a difference $x-\theta_i$ leaves the other two units. The
torsion specializations give units too. This gives containment,
and equality follows since the local quotient by doubling has
size four. For the latter count, reduction has a kernel uniquely
divisible by two at good odd primes, and the finite reduction
group has all four two-torsion points. Equivalently use the local
cardinality argument of E3.73.

At $p\mid a$ odd and $p\equiv1\bmod4$, multiply $w$ in the
positive-sign equations by a square root of $-1$ and do the
same with $X,Y$. This gives (2). At $p\mid a$, $p\equiv3\bmod4$,
$d$ is a unit and some $w$ modulo $p$ has
$(w^2+1)/d$ a nonzero square. Indeed $w^2+1$ and $dY^2$
range over sets of size $(p+1)/2$, and $w^2+1$ never vanishes.
Since $B^2\equiv1\bmod p$, lift both square roots at that $w$.

Write $d=s^2+t^2$ with coprime integral $s,t$. This uses the
sum of two squares theorem at primes $1\bmod4$, or directly
the Euclidean algorithm in $\mathbb Z[i]$. For each such prime
$p$ a root of $-1$ modulo $p$ makes $p$ reducible there, giving
a factor of norm $p$. Multiplication gives the representation
and squarefreeness gives coprimality. Include $d=1$.
The two rational tangency points in $(Y,w)$ and $(X,w)$ are
$(1/s,t/s)$ and $(B/s,Bt/s)$, taking $s\ne0$. For $c=1,B$ put
$U_1=Y,U_B=X$ and
$$
 L_c=dU_c-tw-cs,\qquad
 L_c(dU_c+tw+cs)=(sw-ct)^2.                                \tag{3}
$$
These are the two tangents, indexed here by $c$. The geometric
argument of [E3.126](E-second-pairing.md) uses only distinct
rational roots and the soluble covering, so applies unchanged to
$0,a,b$. The product of the two functions needed against $(e,e,1)$
has the class of $F=L_1L_B$. Work at generic points. The real,
dyadic and odd symbols at primes of $B$ are one because $e$
is locally square there.

We now treat each odd $p\nmid B$.

1. If $d$ is locally square, take $w$ of very negative valuation
   and take the square roots in (2) so that both $U_c/w$ approach
   the same $1/\sqrt d$ in $\mathbb Q_p$. Choose the sign so that
   $\sqrt d-t\ne0$. Then $F/w^2$ approaches $(\sqrt d-t)^2\ne0$,
   so $F$ is square. This works also when $e$ has odd valuation.
2. If $d$ is a nonsquare unit, $w$ is integral since otherwise
   (2) would force $d$ square. Both $U_c$ are integral.
   The two factors on the left of (3) cannot both vanish
   modulo $p$. That would give $U_c=0$, $w^2=-c^2$ and
   $tw=-cs$ modulo $p$, forcing $c^2d=0$ modulo $p$.
   Hence each $L_c$ has even valuation. This suffices if
   $p\nmid a$, since then $e$ is a unit.
   At $p\mid a$ choose signs so that $X\equiv Y\bmod p$.
   For $B\equiv1\bmod p$ the two lines are congruent,
   and the common sign can be chosen to make their common
   value nonzero, by (3) and the preceding nonvanishing.
   Thus $F$ is square. For $B\equiv-1\bmod p$,
   $$
     F\equiv(dY-tw)^2-s^2=d(w-tY)^2\bmod p.
   $$
   Here $t$ is a unit since $d$ is a nonsquare unit, and
   $w,Y$ cannot both vanish. Choose the common sign to make
   $w-tY$ nonzero modulo $p$. Thus $F$ has class $d$.
3. For $p\mid d$ we have $p\equiv1\bmod4$, $p\mid a$ and
   $s,t$ units. As $v_p(d)=1$, negative valuation of $w$
   is impossible by parity in (2), and $X,Y$ are integral.
   Choose the sign of $w$ so that $tw\equiv s\bmod p$,
   possible since $w^2\equiv-1$ and $t^2\equiv-s^2$.
   If $B\equiv1\bmod p$, both lines are $-2s$ modulo $p$.
   If $B\equiv-1\bmod p$, the identity
   $$
      (tw+Bs)(tw-Bs)=d(t^2X^2-B^2)
   $$
   gives
   $$
      L_B/d=X-\frac{t^2X^2-B^2}{tw-Bs}
            \equiv\frac{(sX+1)^2}{2s}\pmod p .
   $$
   Choose the sign of $X$ for nonzero numerator. Since
   $L_1\equiv-2s\bmod p$ and $-1$ is square, $F/d$ is
   a square unit. Thus even with $p\mid e$ the symbol is
   exactly $(d,e)_p$.

These cases give (1), using the odd Hilbert symbol formula in
[Sutherland, Lecture 10, Theorem 10.7](https://math.mit.edu/classes/18.782/2013fa/LectureNotes10.pdf#page=2)
as in E3.128. The local sign choices may vary with $p$ by
[Fisher, Schaefer and Stoll, §4 and Theorem 6.3](https://doi.org/10.1112/S1461157010000185),
cited in E3.126.
