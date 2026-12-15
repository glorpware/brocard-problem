# An unramified character at every factorial input

We address the last proposed exclusion in
[the division-field manuscript, §36](../docs/research/web-odd-division-field-maximality.md).
The extension in that manuscript detects squareness by its *own*
ramification. There is also a second extension. Allowing it changes
what can be learned from the abstract class group.

These are AI-written arguments. No class groups have been computed.
No abc or analytic zero hypothesis is needed.

## Fields and characters

Let $n\ge8$, $C=n!+1$, $N=n!/4$, and let $d_F$ be the squarefree
part of $C$. Use $B_n:y^2=x^3+Cx^2+CNx$. Choose a nonempty finite set
$I$ of primes $\ell\equiv1\bmod4$, $5\le\ell\le n$, and for each choose
$k_\ell\ge1$ and a cyclic subgroup
$T_\ell\subset B_n[\ell^{k_\ell}]$ of order $\ell^{k_\ell}$.
Write $s_\ell=\lceil k_\ell/2\rceil$ and
$H_\ell=((\mathbb Z/\ell^{s_\ell}\mathbb Z)^\times)^2$ of even order
$h_\ell=\varphi(\ell^{s_\ell})/2$. Let

$$
K=\prod_{\ell\in I}\mathbb Q(T_\ell)\thinspace\mathbb Q(\zeta_{\ell^{s_\ell}})^+,
 \qquad H=\prod_{\ell\in I}H_\ell,\qquad
 \delta=(-1,\ldots,-1)\in H .
$$

Here field products mean composita, the plus sign denotes the maximal
real subfield and $\mathbb Q(T_\ell)$ fixes the line setwise.
Let $S$ contain exactly the finite primes of $K$ over $p\le n$.

Write $G_K$ for the absolute Galois group. On the quotient by
$T_\ell$ the action is a scalar $\mu_\ell$. Put
$\theta=(\mu_\ell^{-2}\bmod\ell^{s_\ell}) _ \ell:G_K\to H$ and let
$J$ be the field cut out by $\theta$. The input
[E7.58](E-factorial-odd-image.md) supplies full simultaneous image
including five. Thus ODF25 and ODF28 apply at every input. In particular
$\theta$ is onto, and trivial on decomposition groups at $S$ and at real
places. The case $|I|=1$ is included throughout.

### E7.59 The inertia character is the same at every level

**Plain statement:** Let $\chi_C$ be the quadratic character of
$\mathbb Q(\sqrt C)$, trivial when $C$ is square. Embed signs in $H$
by $\iota(-1)=\delta$. At every finite prime of $K$, the restrictions
of $\theta$ and $\iota\circ\chi_C$ to inertia agree. Both are trivial
on the decomposition groups at $S$ and at real places.

**Proof idea:** A fourth root of $C$ gives good reduction outside the
factorial primes. On inertia the square of its scaling acts by the
same sign as the action on $\sqrt C$. On a stable line quotient this
determines the square of the scalar, independently of the line.

**Proof.** For odd $p\le n$, $C\equiv1\bmod p$ is a local square.
At two $C\equiv1\bmod8$ suffices, and $C>0$ at the real place. Use
ODF25 for $\theta$ there. For $p>n$ choose a local embedding and
$u^4=C$. For an element $g$ of absolute inertia over $\mathbb Q_p$ put
$\xi=g(u)/u\in\mu_4$. The fourth roots of unity are unramified, so
$\chi_C(g)=\xi^2$ and $g^2(u)/u=\xi^2$. The good model of ODF23,
obtained by dividing the coordinates by $u^2,u^3$, reduces to
$Y^2=X^3+\bar N X$ when $p\mid C$. Its inertia scaling for $g^2$
is the identity if $\xi^2=1$ and negation otherwise. Reduction on
$\text{prime-to-}p$ torsion therefore gives

$$
\rho_{\ell^{k_\ell}}(g)^2=\chi_C(g)\thinspace I_2 .
$$

If $p\nmid C$, good reduction and the unramified fourth root give the
same identity. Now restrict to inertia over $K$, a subgroup of this
inertia preserving every chosen line. On the quotient
$\mu_\ell(g)^2=\chi_C(g)$, whose inverse is itself. This covers the
primes of $K$ ramified over $p$ as well as those corresponding to
fixed lines. In particular one must restrict the quadratic character
to $K$ before comparing the two local characters.

### E7.60 A full localized class quotient for every input

**Plain statement:** At every $n\ge8$, for every such set of primes,
levels and lines, the ordinary localized ideal class group
$\operatorname{Cl}(\mathcal O_{K,S})$ surjects onto $H$. The character
$\theta^\circ=\theta\thinspace(\iota\circ\chi_C)$ gives this quotient. It equals
the original character at square inputs.

**Proof idea:** Multiplication cancels inertia and leaves the required
splitting. At a nonsquare input the quadratic field is independent of
the entire chosen odd division field. The character therefore still
takes every value even when restricted to the kernel of the sign.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ClassTwist.onto_quotient`](../lean/drafts/ClassCharacterTwist.lean) — An abstract group quotient after cancelling a common quadratic character. The local and class field theory inputs are in the text.

**Proof.** At square inputs use ODF25–26 and ODF28 directly.
Otherwise some $p\mid d_F$ has odd valuation in $C$, and $p>n$.
The quadratic field ramifies there. The joint division field
$\mathcal L=\prod_{\ell\in I}\mathbb Q(B_n[\ell^{k_\ell}])$ has
full product image. By ODF5 and the Weil pairing all its abelian
subfields lie in the cyclotomic field of conductor dividing
$\prod_\ell\ell^{k_\ell}$. These are unramified at $p$.
Consequently $\mathcal L\cap\mathbb Q(\sqrt C)=\mathbb Q$.
Since $K\subseteq J\subseteq\mathcal L$, it follows that

$$
\operatorname{Gal}(J(\sqrt C)/K)=H\times\lbrace\pm1\rbrace
$$

via $(\theta,\chi_C)$. Projection to $H$ after multiplying by the
diagonal sign is surjective. Its kernel is
$\lbrace(1,1),(\delta,-1)\rbrace$. By E7.59 it kills every finite inertia group
and the entire decomposition groups at $S$ and the real places.
The ordinary Hilbert class field theorem and localization, exactly
as in ODF26, give the asserted quotient.

In fact the field $J^\circ$ cut out by $\theta^\circ$ is the **maximal**
everywhere unramified subextension of $J(\sqrt C)/K$. At a nonsquare
input, for any $p\mid d_F$ the exterior inertia generator has two
eigenlines in each module by ODF23. By simultaneous transitivity
one can choose a prime with the chosen lines as those eigenlines,
as in ODF28. Its relative inertia maps onto $\langle(\delta,-1)\rangle$.
Hence every everywhere unramified subextension kills that group.
For $d_F>1$ we also have $J\cap J^\circ=J^{\langle\delta\rangle}$, recovering exactly
the one factor of two lost *inside* $J$ at a nonsquare input.

**Source.** Andrew V. Sutherland, *18.785 Number Theory I*, MIT
(2016), [Lecture 22, §§22.5–22.6](https://math.mit.edu/classes/18.785/2016fa/LectureNotes22.pdf).
For the reduction and determinant inputs see ODF23 and ODF5–6 and
their sources. The twist here changes a character over $K$. Quadratically
twisting the elliptic curve itself leaves every $\mu_\ell^{-2}$ unchanged.

### E7.61 The proposed exponent obstruction fails

**Plain statement:** There is no $n\ge8$ at which five is reducible
for $B_n$ or one of the proposed single-prime class group exponents
fails divisibility by $h_\ell$. The analogous obstruction forbidding
the entire product quotient also fails at every index.

**Proof idea:** E7.56 excludes the first alternative. Apply E7.60 to
a singleton and to the full chosen set. A surjection onto a cyclic
group forces divisibility of the exponent by its order.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ClassTwist.forced_exponent`](../lean/drafts/ClassCharacterTwist.lean) — The cyclic quotient implication only.

In particular the degree-twelve field at five always has even
localized class number. At thirteen, when $n\ge13$, the corresponding
degree-84 field always has a localized quotient of order six.
These conclusions do not turn nonsolutions into unramified examples
for the original extension $J/K$. Its relative discriminant formula
is unchanged.

### E7.62 What a principal ideal test would measure

**Plain statement:** For an element $\alpha\in K^\times$ whose
principal fractional ideal is prime to the primes over $d_F$,
the original Artin character satisfies

$$
\theta((\alpha))=\iota\bigl(\chi_C(\operatorname{N} _ {K/\mathbb Q}
                    ((\alpha)))\bigr).
$$

Here the right side uses the quadratic character on rational ideals
and therefore the absolute norm. The same formula holds after
deleting all factors at $S$.

**Proof idea:** The unramified twist is trivial on principal ideals.
The character pulled up from the rationals acts on Frobenius by the
residue degree. Multiplying over prime factors gives the norm character.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.ClassTwist.mem_twist_ker`](../lean/drafts/ClassCharacterTwist.lean) — The character identity on the kernel. The ideal norm argument is in the text.

**Proof.** Write $\theta$ also for the Artin character of $J/K$ on
ideals away from the indicated primes. There $\chi_C$ is unramified
over the rational field, since $C\equiv1\bmod8$. For a prime
$\mathfrak p$ over $p$, its arithmetic Frobenius restricts to the
$f(\mathfrak p/p)$-th power of rational Frobenius on the quadratic
field. Thus the product of $\theta$ with the displayed norm character
is the Artin character of $J^\circ/K$. It is trivial on principal
ideals by E7.60. The norm character is its own inverse, and both
factors are trivial at $S$ by E7.59.

For odd positive integer norms coprime to $C$, the sign is just the
Jacobi symbol of $C$ against the norm. A nontrivial value still
rules out a Brown input. This reformulates the remaining search as
a square-character witness on norms, without any abstract class-group
deficiency. No uniform source of such witnesses is asserted.
