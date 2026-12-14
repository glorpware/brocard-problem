# Odd division fields of a hypothetical Brocard solution

## Reservation, result, and evidence status

**The classification remains open.** This manuscript gives an unconditional
structural theorem about any further solution. It excludes no new factorial
index and changes no certified search interval.

- Date: 14 December 2026.
- Author/model attribution: gpt-6-pro-web (AI).
- Branch: research/web-odd-division-field-maximality.
- Base: live main at
  [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Initial reservation:
  [4f992762e2736a885039a525e135bd9fdaa01cbd](https://github.com/glorpware/brocard-problem/commit/4f992762e2736a885039a525e135bd9fdaa01cbd).
- Owned file: docs/research/web-odd-division-field-maximality.md only.
- Primary question: a new direction, **odd division field maximality**.
  Background claims E7.1–E7.3 and E3.37 keep their existing ownership.
- Evidence status: **AI written deductions pending independent review**.
  Two parallel AI checks examined the local/group arguments and a separate
  adversarial check examined exceptional cases. This is not human review or
  formal verification. The ODF labels below are local manuscript labels,
  not additions to the claims database.

### Main conclusion

Suppose positive integers \(n,m\) satisfy
\[
 n!+1=m^2,\qquad n\ge8,
\]
and put
\[
 a=\frac{m-1}{2},\qquad
 E_a:\ y^2=x(x-a)(x+1).
\]
Then for **every odd integer \(M>1\)**,
\[
 \boxed{\rho_{E_a,M}(G_{\mathbb Q})
        =\operatorname{GL}_2(\mathbb Z/M\mathbb Z).}                 \tag{0.1}
\]
In particular, the odd prime-power division fields at distinct primes are
mutually linearly disjoint over \(\mathbb Q\). The conclusion also holds for every quadratic
twist and every curve in its rational isogeny class.

Consequently, if \(C\) is cyclic of order \(M\) and \(P\) has exact order \(M\),
their exact fields of definition have degrees
\[
 [\mathbb Q(C):\mathbb Q]
   =\Psi(M):=M\prod_{\ell\mid M}(1+\ell^{-1}),\qquad
 [\mathbb Q(P):\mathbb Q]
   =J_2(M):=M^2\prod_{\ell\mid M}(1-\ell^{-2}).                       \tag{0.2}
\]
The notation \(\mathbb Q(C)\) means the field over which the subgroup is
stable, not the field containing all its points.

No nontrivial odd cyclic isogeny becomes available over an odd-degree field,
an abelian extension, or any tower of quadratic extensions. Over the maximal
solvable extension, the odd torsion consists exactly of the \(3\)-primary
torsion. These statements constrain possible descents; they do not by
themselves contradict the factorial equation.

### Method and boundaries

The proof connects three pieces of structure:

1. A prime above \(n/2\), with a replacement at \(3\), supplies a factorial
   valuation prime to each odd torsion characteristic.
2. Tate uniformization turns this valuation into a complete unipotent
   subgroup at every prime-power level. The integral-Frey isogeny
   obstruction supplies irreducibility.
3. Elementary matrices and a subdirect-product argument give the full
   odd image and exact orbit sizes.

This is a specialization and synthesis of classical Tate–Serre methods;
no literature-priority claim is made. E7.7 and E7.12 already discuss full
image modulo three. E3.37 describes residual inertia. The additional
project content is the uniform witness, all odd prime powers, their joint
image, and exact field restrictions.

This manuscript does not redo residual-conductor minimization, the
rational 2-isogeny graph, marked cubic class groups, factorial-polynomial
Kummer fields, Pell orders, assignment-support counts, or Wilson
independence.

No abc hypothesis, announced theorem, GRH, numerical constant conjecture,
or unproved uniformity principle is used. The project's standing hypotheses
are not needed. No Lean, research code, experiments, enumeration, or
counterexample search was performed.

## 1. Setup and the imported irreducibility theorem

Write \(G_{\mathbb Q}=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)\).
For an elliptic curve \(E/\mathbb Q\), its torsion group \(E[M]\) is a free
rank-two module over \(\mathbb Z/M\mathbb Z\); a basis defines
\[
 \rho_{E,M}:G_{\mathbb Q}\longrightarrow
     \operatorname{GL}_2(\mathbb Z/M\mathbb Z).
\]
Changing the basis conjugates the image. Full image is therefore
basis-independent.

At a Brown index \(n\ge8\), the integer \(m\) is odd, \(a>0\), and
\[
 a(a+1)=\frac{n!}{4}.                                                \tag{1.1}
\]
The roots \(0,a,-1\) are distinct, so \(E_a\) is an elliptic curve with full
rational 2-torsion.

The existing reviewed claims
[E7.1–E7.3](../../branches/E-frey-odd-isogenies.md)
give the following fact.

**Integral-Frey irreducibility.** For every integer
\(A\notin\{0,-1\}\) and every odd prime \(\ell\),
\[
 E_A[\ell]\quad\hbox{is an irreducible }G_{\mathbb Q}\hbox{-module}.
                                                                    \tag{1.2}
\]
Equivalently, \(E_A:y^2=x(x-A)(x+1)\) has no rational cyclic
\(\ell\)-isogeny.

For self-containment, here is the arithmetic and group reduction behind
that input. Its proof is background, not a new ODF claim.

### 1.1 The obstruction at three

The 3-division polynomial is
\[
 \psi_{3,A}(X)=3X^4+4(1-A)X^3-6AX^2-A^2.
\]
The standard division-polynomial formula is recorded in [D], section 1.
Direct algebra gives
\[
 \bigl(A+X^2(2X+3)\bigr)^2-4\bigl(X(X+1)\bigr)^3
       =-\psi_{3,A}(X).                                             \tag{1.3}
\]
Suppose \(x=u/v\) is a rational root, in lowest terms, with \(v>0\).
The rational-root theorem implies \(v=1\) or \(3\).
The cases \(x=0,-1\) force \(A=0,-1\). Otherwise (1.3) implies that
\[
 z=\frac{A+x^2(2x+3)}{2x(x+1)}
 \quad\hbox{satisfies}\quad z^2=x(x+1).
\]
Thus \(u(u+v)\) is an integer square, since it is the square of \(vz\).
The two factors are coprime. If both are positive, they are squares; if
both are negative, their absolute values are squares. Opposite signs are
impossible.

Two nonnegative squares differing by \(1\) are \(0,1\). Two differing
by \(3\) are \(1,4\), as follows by factoring the difference of squares.
The only remaining rational possibilities are \(x=1/3,-4/3\), and
\[
 \psi_{3,A}(1/3)=-\frac{(A+1)(27A-5)}{27},\qquad
 \psi_{3,A}(-4/3)=-\frac{A(27A+32)}{27}.
\]
For integral \(A\), these vanish only at the singular parameters
\(-1,0\). Hence there is no rational root for a nonsingular integral
parameter.

A stable cyclic subgroup of order three consists of \(O,P,-P\), and
therefore has rational \(x(P)\). Conversely a rational root of \(\psi_3\)
makes this subgroup stable. Stability, rather than a rational generator,
is the appropriate condition for a rational quotient isogeny [S].

### 1.2 Excluding the other odd primes

Suppose a curve \(E/\mathbb Q\) with full rational 2-torsion has a stable
cyclic subgroup of odd prime order \(\ell\). Choose independent nonzero
\(P,Q\in E[2]\), let \(f:E\to E'=E/\langle P\rangle\), and let
\(g:E'\to E\) be the dual two-isogeny.

Since \(g(E'[2])=\langle P\rangle\), the stable group
\(g^{-1}(\langle Q\rangle)\) has order four and precisely two elements
killed by two. It is cyclic. Also \(g:E'[\ell]\to E[\ell]\) is an
equivariant isomorphism. Pulling back the odd subgroup and adjoining this
cyclic group of order four gives a stable cyclic subgroup of order
\(4\ell\) on \(E'\).

The rational cyclic-isogeny degree classification in [CL], Theorem 4.6,
allows
\[
 1\le d\le19,\qquad\hbox{or}\qquad
 d\in\{21,25,27,37,43,67,163\}.
\]
The only member of the form \(4\ell\), for odd prime \(\ell\), is \(12\).
Thus \(\ell=3\), already excluded in section 1.1. This proves (1.2),
including CM parameters. It uses an isogeny-degree classification, not
a rational-point torsion classification.

## 2. ODF1: a uniform factorial valuation witness

**Lemma ODF1.** For every integer \(n\ge8\) and every odd prime \(\ell\),
there is an odd prime \(p\le n\), different from \(\ell\), such that
\[
 \ell\nmid 2v_p(n!).                                                 \tag{2.1}
\]

**Proof.** Bertrand's postulate [B], applied to
\(\lfloor n/2\rfloor\), supplies a prime
\[
 n/2<q\le n.
\]
Here \(q\ge5\). Its only positive multiple at most \(n\) is \(q\), so
\(v_q(n!)=1\).

If \(\ell\ne q\), take \(p=q\). If \(\ell=q\), take \(p=3\). Counting
multiples of each power of three gives
\[
 0<v_3(n!)=\sum_{j\ge1}\left\lfloor\frac{n}{3^j}\right\rfloor
       <\sum_{j\ge1}\frac{n}{3^j}=\frac n2<\ell.                     \tag{2.2}
\]
Since \(\ell\) is odd, it divides neither \(v_3(n!)\) nor
\(2v_3(n!)\). Also \(3\ne\ell\), because \(\ell=q\ge5\).
This proves (2.1). \(\square\)

The strict bound is on \(v_3(n!)\), not necessarily on twice that
valuation. Primality and oddness of \(\ell\) justify the final inference.
This avoids any finite boundary computation.

## 3. ODF2: factorial valuations produce complete inertia groups

For the integral equation \(E_A:y^2=x^3+(1-A)x^2-Ax\), the invariants are
\[
 c_4=16(A^2+A+1),\qquad \Delta=16A^2(A+1)^2.                         \tag{3.1}
\]
At an odd prime \(p\mid A(A+1)\), one has \(c_4\equiv16\pmod p\).
The equation is minimal at \(p\): a scaling to an integral model of
smaller discriminant would decrease the valuation of \(c_4\) by a
positive multiple of four, which is impossible for a unit. Its singular
reduction is nodal, hence multiplicative. Therefore
\[
 v_p(\Delta_{\min})=2v_p(A(A+1)).
\]
At the Brown parameter, this becomes
\[
 v_p(\Delta_{\min})=2v_p(n!).                                        \tag{3.2}
\]
No assertion about a dyadic minimal equation is needed.

We use the following local lemma, giving more than a residual
transvection.

**Lemma ODF2.** Let \(E/\mathbb Q_p\) have multiplicative reduction, and
let \(\ell\ne p\) be a prime. Put
\(\nu=v_p(\Delta_{\min})\). If \(\ell\nmid\nu\), the image of inertia
on \(T_\ell(E)\), in a suitable basis, contains
\[
 U(\mathbb Z_\ell)=
 \left\{\begin{pmatrix}1&t\\0&1\end{pmatrix}:t\in\mathbb Z_\ell\right\}.
                                                                    \tag{3.3}
\]
In particular it contains all these matrices modulo every \(\ell^k\).

**Proof.** Nonsplit multiplicative reduction becomes split over an
unramified quadratic extension; its twisting character is trivial on
inertia. This precise qualification is in [DDT], Proposition 1.5 and
Proposition 2.12. It therefore suffices to use the Tate uniformization
\[
 E(\overline{\mathbb Q}_p)
       \simeq\overline{\mathbb Q}_p^\times/q_E^{\mathbb Z},
 \qquad v_p(q_E)=\nu.                                                \tag{3.4}
\]
Compatible roots of unity and roots of \(q_E\) give a basis of the Tate
module. Because \(\ell\ne p\), inertia fixes all \(\ell\)-power roots of
unity, and acts in that basis by upper unipotent matrices. The local
uniformization and torsion exact sequence are also in [T], Appendix IV
A.1.1–A.1.3.

Here is a direct verification that the parameter in (3.3) is arbitrary.
Let \(K^{\rm nr}\) be the maximal unramified extension of the local field.
Its residue field is algebraically closed, and it is henselian.
Every unit has an \(\ell^k\)-th root in \(K^{\rm nr}\), by Hensel's lemma;
the roots of unity of that order also lie there. Write
\(q_E=\pi^\nu u\). Since \(\gcd(\nu,\ell)=1\),
\[
 K^{\rm nr}(q_E^{1/\ell^k})
       =K^{\rm nr}(\pi^{1/\ell^k}).                                  \tag{3.5}
\]
For example, Bezout's identity for \(\nu,\ell^k\) proves the reverse
inclusion after removing the unit \(u\).
The right extension has degree \(\ell^k\), by the valuation criterion
for \(X^{\ell^k}-\pi\). Its automorphisms multiply the chosen root by
every \(\ell^k\)-th root of unity. Thus the inertia coefficients exhaust
\(\mathbb Z/\ell^k\mathbb Z\) at every level. Compactness makes the
inverse-limit image closed, so it is all of \(\mathbb Z_\ell\).
\(\square\)

Combining ODF1 and ODF2 produces a complete root subgroup in the image
for every odd \(\ell\), with no dependence on a conjectural estimate.

## 4. ODF3: generation over prime-power rings

**Lemma ODF3.** Let \(R=\mathbb Z/\ell^k\mathbb Z\). Suppose
\(H\le\operatorname{GL}_2(R)\) contains a conjugate of
\[
 U(R)=\{U(t):t\in R\},\qquad
 U(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix},
\]
and its reduction modulo \(\ell\) is irreducible. Then
\[
 \operatorname{SL}_2(R)\subseteq H.                                 \tag{4.1}
\]

**Proof.** Work in a basis where \(U(R)\subset H\), and let
\(L=Re_1\) be its fixed line. Irreducibility supplies \(g\in H\) such
that \(gL\) and \(L\) are distinct modulo \(\ell\). Thus generators
\(e_1\) of \(L\) and \(e_2\) of \(gL\) form an \(R\)-basis.

In that basis the original group consists of all upper unipotents,
and \(gU(R)g^{-1}\) consists of all lower unipotents
\[
 V(t)=\begin{pmatrix}1&0\\t&1\end{pmatrix}.
\]
To check fullness of both parameter sets, their nilpotent matrices are
primitive and have image equal to kernel, respectively \(Re_1\) and
\(Re_2\). Their nonzero coefficients in these positions are units;
multiplication by a unit permutes \(R\).

Upper and lower elementary matrices generate \(\operatorname{SL}_2(R)\).
Indeed, the first column of a determinant-one matrix has a unit entry.
An elementary row interchange, if needed, puts a unit in the upper
position. Elementary row operations then reduce the matrix to
\(\operatorname{diag}(s,s^{-1})\), \(s\in R^\times\). These diagonals
are elementary too: put
\[
 w(s)=U(s)V(-s^{-1})U(s)
       =\begin{pmatrix}0&s\\-s^{-1}&0\end{pmatrix};
 \qquad w(s)w(-1)=\operatorname{diag}(s,s^{-1}).
\]
This proves (4.1). \(\square\)

This proof includes \(\ell=3\). It does **not** infer prime-power
surjectivity from residual surjectivity alone. That inference can fail
at three; [T], printed IV-28, explicitly discusses the exception.
The complete root groups from ODF2 remove that difficulty.

## 5. ODF4: full image at every odd prime power

**Proposition ODF4.** Under (1.1), for every odd prime \(\ell\) and
\(k\ge1\),
\[
 \rho_{E_a,\ell^k}(G_{\mathbb Q})
       =\operatorname{GL}_2(\mathbb Z/\ell^k\mathbb Z).               \tag{5.1}
\]

**Proof.** Section 1 supplies irreducibility modulo \(\ell\).
ODF1–ODF2 supply the complete root group at level \(\ell^k\).
ODF3 therefore places \(\operatorname{SL}_2\) in the image.

The nondegenerate, alternating, Galois-equivariant Weil pairing gives
\[
 \det\rho_{E_a,\ell^k}=\chi_{\ell^k},                                \tag{5.2}
\]
where \(\chi_{\ell^k}\) is the cyclotomic character; see [W].
The identity follows by evaluating the pairing on a basis and its
image under a Galois element. Over \(\mathbb Q\), this character has
image \((\mathbb Z/\ell^k\mathbb Z)^\times\). A subgroup containing the
kernel of determinant and mapping onto its target is the whole group.
\(\square\)

The same proof gives a useful general criterion, independent of
factoriality.

**General criterion.** If \(A\in\mathbb Z\setminus\{0,-1\}\) and for
every odd \(\ell\) there is an odd \(p\ne\ell\) with
\[
 p\mid A(A+1),\qquad \ell\nmid v_p(A(A+1)),                            \tag{5.3}
\]
then every odd prime-power image of \(E_A\) is full. Conversely,
failure of fullness at any power of an odd \(\ell\) forces
\[
 \ell\mid v_p(A(A+1))
       \quad\hbox{for every odd }p\ne\ell.                            \tag{5.4}
\]
Only this necessary implication is asserted: (5.4) is not claimed
sufficient for image failure.

## 6. ODF5: proving independence across odd primes

Individual surjectivity does not generally imply joint surjectivity.
The required group argument is included in full.

### 6.1 The finite group inputs

For \(R=\mathbb Z/\ell^k\mathbb Z\) and odd \(\ell\),
\[
 [\operatorname{GL}_2(R),\operatorname{GL}_2(R)]
       =\operatorname{SL}_2(R).                                    \tag{6.1}
\]
Determinant gives one inclusion. The other follows from elementary
generation and
\[
 [\operatorname{diag}(2,1),U(t)]=U(t),\qquad
 [\operatorname{diag}(1,2),V(t)]=V(t).
\]
Here the commutator convention is \(xyx^{-1}y^{-1}\).

For \(\ell\ge5\), the group \(\operatorname{SL}_2(R)\) is perfect.
The diagonal \(D=\operatorname{diag}(2,2^{-1})\) lies in it and
\[
 [D,U(t)]=U(3t).
\]
Since \(3\) is invertible, this gives every upper elementary matrix
as a commutator inside \(\operatorname{SL}_2(R)\). Using \(D^{-1}\)
and lower matrices gives every lower one.

The reduction kernel modulo \(\ell\) is an \(\ell\)-group, with
successive congruence quotients additive groups over \(\mathbb F_\ell\).
The classical simplicity of \(\operatorname{PSL}_2(\mathbb F_\ell)\)
for \(\ell\ge5\) consequently shows that the only nonabelian simple
composition factor of \(\operatorname{SL}_2(R)\) is
\(\operatorname{PSL}_2(\mathbb F_\ell)\). The groups for distinct
primes \(\ell\ge5\) are nonisomorphic, since their orders
\(\ell(\ell^2-1)/2\) are strictly increasing.

At three, \(\operatorname{SL}_2(\mathbb F_3)\) is solvable: its
quotient by the center is \(A_4\). The congruence kernel is a
3-group, so \(\operatorname{SL}_2(\mathbb Z/3^k\mathbb Z)\) is
solvable as well. It is not treated as perfect.

These classical group facts, including the distinction at three
and Goursat's lemma, are documented in [Z], section 3.
The commutator identities above supply the finite-ring steps directly.

### 6.2 The subdirect-product lemma

**Lemma ODF5.** Let \(\ell_1,\ldots,\ell_r\) be distinct odd primes,
let \(k_i\ge1\), and put
\[
 G_i=\operatorname{GL}_2(\mathbb Z/\ell_i^{k_i}\mathbb Z),
 \qquad S_i=\operatorname{SL}_2(\mathbb Z/\ell_i^{k_i}\mathbb Z).
\]
If \(H\le\prod_iG_i\) surjects onto each factor, then
\[
 [H,H]=\prod_iS_i,\qquad H=\det^{-1}(\det H).                          \tag{6.2}
\]

**Proof.** First prove that every subgroup \(K\le\prod_iS_i\)
surjecting onto each factor is the whole product. If the prime three
occurs, order its factor first. Induct on the number of factors.

Suppose the assertion holds for the earlier factors
\(A=\prod_{i<r}S_i\), and write \(B=S_r\), with \(\ell_r\ge5\).
The projection of \(K\) to \(A\) is full by the induction hypothesis,
and the projection to \(B\) is full by assumption.
Goursat's lemma makes \(K\) a fiber product over a common quotient
\(Q\) of \(A\) and \(B\). Explicitly,
\[
 N_A=\{a:(a,1)\in K\},\qquad N_B=\{b:(1,b)\in K\}
\]
are normal, and the pairs in \(K\) identify
\(A/N_A\simeq B/N_B=Q\).

A nonabelian simple composition factor of \(Q\) would occur in
both \(A\) and \(B\), which the preceding distinctness excludes.
Thus \(Q\) is solvable. But it is a quotient of the perfect group
\(B\), so it is perfect. A finite solvable perfect group is trivial.
Consequently \(K=A\times B\), completing the induction.

Now take \(K=[H,H]\). It lies in \(\prod_iS_i\) and its projection
onto the \(i\)-th factor is \([G_i,G_i]=S_i\), by (6.1) and
surjectivity. The first part of the proof gives
\(K=\prod_iS_i\). This is the kernel of the joint determinant, which
proves the second identity in (6.2). \(\square\)

The induction rules out relations among three or more fields as well
as pairwise entanglements. Merely checking pairwise intersections
would not have sufficed.

## 7. ODF6: maximal odd image, twists, and isogeny classes

**Theorem ODF6.** If \(n\ge8\) and \(n!+1=m^2\), then (0.1)
holds for every odd \(M>1\). Moreover,
\[
 \rho_{E_a,\mathrm{odd}}(G_{\mathbb Q})
       =\prod_{\ell\ {\rm odd}}\operatorname{GL}_2(\mathbb Z_\ell).
                                                                    \tag{7.1}
\]

**Proof.** Write \(M=\prod_i\ell_i^{k_i}\). The Chinese remainder
theorem and ODF4 make its Galois image a subdirect product of the
groups in ODF5. The joint determinant is \(\chi_M\), whose image
over \(\mathbb Q\) is all of \((\mathbb Z/M\mathbb Z)^\times\).
Equation (6.2) proves (0.1). The profinite image is compact, hence
closed, and has full image in every finite odd quotient. This proves
(7.1). \(\square\)

It follows that any finite collection
\[
 \mathbb Q(E_a[\ell_1^{k_1}]),\ldots,
 \mathbb Q(E_a[\ell_r^{k_r}])
\]
at distinct odd primes is mutually linearly disjoint over \(\mathbb Q\).
Also, putting \(L_M=\mathbb Q(E_a[M])\),
\[
 L_M\cap\mathbb Q^{\rm ab}=\mathbb Q(\zeta_M),                         \tag{7.2}
\]
because the commutator is exactly \(\operatorname{SL}_2\) and its
fixed field is the determinant, or cyclotomic, field.

### Quadratic twists

A quadratic twist replaces \(\rho\) by \(\chi\rho\), with
\(\chi:G_{\mathbb Q}\to\{\pm1\}\). At any odd finite level it leaves
the determinant unchanged, and its values on commutators agree with
those of \(\rho\). Since the original image is full, the twisted
image contains
\[
 [\operatorname{GL}_2(\mathbb Z/M),\operatorname{GL}_2(\mathbb Z/M)]
       =\operatorname{SL}_2(\mathbb Z/M).
\]
Its determinant is still full, so the twisted image is full.
This argument allows ramified quadratic twists; it does not assume
that such a twist retains multiplicative reduction over the original
local field.

### Rationally isogenous curves

E7.3 shows that every curve in the rational isogeny class is reached,
up to rational isomorphism, by rational two-isogenies. For completeness,
an arbitrary rational isogeny has geometric kernel
\(\mathbb Z/r\times\mathbb Z/s\), \(r\mid s\). Its subgroup killed by
\(r\) is \(E[r]\), so the isogeny factors through \([r]\), leaving a
rational cyclic kernel. Any odd prime divisor of that remaining
kernel would contradict (1.2). Its degree is therefore a power of two.

A two-power isogeny induces equivariant isomorphisms on all odd
torsion modules. Full odd image follows throughout the class.
The same reasoning applies after twisting, since scalar signs
preserve stable subspaces.

An arbitrary isogeny degree need not be a power of two: \([3]\)
has degree nine. The conclusion concerns the cyclic remainder and
the existence of a two-primary route between rational vertices.

## 8. ODF7: exact fields of points, coordinates, and kernels

Fix any curve covered by ODF6, an odd \(M>1\), and
\(L_M=\mathbb Q(E[M])\). Identify its Galois group with
\(G_M=\operatorname{GL}_2(\mathbb Z/M\mathbb Z)\).

**Proposition ODF7.** For every point \(P\) of exact order \(M\)
and every cyclic subgroup \(C\) of order \(M\),
\[
 [\mathbb Q(P):\mathbb Q]=J_2(M),\qquad
 [\mathbb Q(x(P)):\mathbb Q]=J_2(M)/2,\qquad
 [\mathbb Q(C):\mathbb Q]=\Psi(M).                                   \tag{8.1}
\]
Each equality holds for every choice, not only for a minimal orbit.

**Proof.** At \(M=\ell^k\), a vector has exact order \(\ell^k\)
precisely when at least one coordinate is a unit. There are
\(\ell^{2k}-\ell^{2k-2}\) such vectors. Any primitive vector can
be completed to a basis over the local ring, so \(\operatorname{GL}_2\)
acts transitively on them. The Chinese remainder theorem gives
\(J_2(M)\) primitive vectors for general \(M\), still one orbit.
Orbit–stabilizer proves the point assertion.

A cyclic subgroup of order \(M\) is a primitive rank-one direct
summand, with exactly \(\varphi(M)\) generators. Its orbit therefore
has
\[
 J_2(M)/\varphi(M)
     =M\prod_{\ell\mid M}(1+\ell^{-1})=\Psi(M)
\]
members. Its setwise stabilizer fixes exactly its field of
definition. The quotient-isogeny theorem [S] makes this the least
field over which the cyclic kernel defines an isogeny.

For a Weierstrass \(x\)-coordinate, precisely \(P\) and \(-P\)
have the same \(x\). They are distinct because \(M\) is odd and
greater than one. Dividing the primitive-vector orbit by this
single global sign gives \(J_2(M)/2\). Even when \(M\) has several
prime factors, the divisor is two, not \(2^{\omega(M)}\).
\(\square\)

In particular, for any number field \(K\),
\[
 \begin{split}
 P\in E(K),\ \operatorname{ord}(P)=M
       &\ \Longrightarrow\ J_2(M)\mid[K:\mathbb Q],\\
 C\text{ stable over }K,\ |C|=M
       &\ \Longrightarrow\ \Psi(M)\mid[K:\mathbb Q].                \tag{8.2}
 \end{split}
\]
These are divisibility statements, not just lower bounds.

The primitive-coordinate polynomial
\[
 \prod_{\substack{P\in E[M],\ \operatorname{ord}(P)=M\\
                  \text{one representative of each }\{P,-P\}}}
     (X-x(P))
\]
belongs to \(\mathbb Q[X]\) and is irreducible of degree \(J_2(M)/2\).
At prime \(M=\ell\), this is the usual odd division polynomial
up to its leading scalar. For composite \(M\), the full division
polynomial also includes lower-order torsion; only its primitive
part is asserted irreducible.

For simultaneous point or kernel choices at distinct primes, orbit
sizes multiply exactly, by ODF6. For disjoint sets \(I,J\) of primes,
the field generated by kernels of orders \(\ell^{a_\ell}\)
(\(\ell\in I\)) and points of orders \(\ell^{b_\ell}\)
(\(\ell\in J\)) has degree
\[
 \prod_{\ell\in I}\ell^{a_\ell-1}(\ell+1)
 \prod_{\ell\in J}\ell^{2b_\ell-2}(\ell^2-1).                         \tag{8.3}
\]
Several choices at the same prime may have different stabilizers;
(8.3) does not assert their independence.

## 9. ODF8: normal closures and exact Galois degree costs

Let \(Z_M=(\mathbb Z/M\mathbb Z)^\times I\) be the scalar subgroup
and put \(L_M^{\rm proj}=L_M^{Z_M}\).

**Proposition ODF8.** The normal closure of \(\mathbb Q(C)\) is
\(L_M^{\rm proj}\), and the normal closure of \(\mathbb Q(P)\) is
\(L_M\). Hence the exact least degrees of Galois fields defining
the respective structures are
\[
 \begin{split}
 [L_M^{\rm proj}:\mathbb Q]
   &=\prod_{\ell^k\parallel M}\ell^{3k-2}(\ell^2-1),\\
 [L_M:\mathbb Q]
   &=\prod_{\ell^k\parallel M}
          \ell^{4k-3}(\ell-1)^2(\ell+1).                            \tag{9.1}
 \end{split}
\]

**Proof.** In a Galois extension, the normal closure of the fixed
field of a subgroup \(B\) is the fixed field of its core, the
intersection of all conjugates of \(B\).

For the setwise stabilizer of \(C\), the core preserves every
primitive line. Preserving \(Re_1\) and \(Re_2\) makes a matrix
diagonal; preserving \(R(e_1+e_2)\) makes its diagonal entries
equal. Thus the core is exactly \(Z_M\).

For the stabilizer of \(P\), the core fixes every primitive
vector. In particular it fixes \(e_1,e_2\), so it is trivial.

Reduction from \(\operatorname{GL}_2(\mathbb Z/\ell^k)\) to
\(\operatorname{GL}_2(\mathbb F_\ell)\) has kernel of size
\(\ell^{4k-4}\), while
\[
 |\operatorname{GL}_2(\mathbb F_\ell)|
       =(\ell^2-1)(\ell^2-\ell).
\]
This gives the second product in (9.1). Dividing by
\(\varphi(M)=|Z_M|\) gives the first. \(\square\)

If \(K/\mathbb Q\) is Galois and defines a kernel \(C\), it contains
\(L_M^{\rm proj}\). If it contains a primitive point \(P\), it
contains \(L_M\). Thus the corresponding entries in (9.1) divide
\([K:\mathbb Q]\), and the bounds are attained by those fields.

| Structure | Least degree over \(\mathbb Q\) | Least Galois degree over \(\mathbb Q\) |
| --- | ---: | ---: |
| Cyclic \(\ell^k\)-kernel | \(\ell^{k-1}(\ell+1)\) | \(\ell^{3k-2}(\ell^2-1)\) |
| Point of exact order \(\ell^k\) | \(\ell^{2k-2}(\ell^2-1)\) | \(\ell^{4k-3}(\ell-1)^2(\ell+1)\) |

For example, a three-isogeny kernel has field degree four, but its
normal closure has degree twenty-four. A point of order three has
field degree eight, with normal closure of degree forty-eight.
These are exact group orders derived from the theorem, not
numerical searches.

## 10. ODF9: what quadratic and solvable descents can obtain

### Odd-degree and abelian fields

Since \(\Psi(M)\) is even for every odd \(M>1\), (8.2) excludes
nontrivial odd cyclic isogenies over every odd-degree number field.
It also excludes nonzero odd torsion points there.

Over an abelian extension, the residual image contains the
commutator \(\operatorname{SL}_2\), which has no fixed primitive
vector and no stable primitive line. Thus there are no such
points or cyclic isogenies over \(\mathbb Q^{\rm ab}\).

### Quadratic towers, including the entire two-power division field

Let \(\mathbb Q^{(2)}\) be the union of all finite Galois
extensions of \(\mathbb Q\) with 2-group Galois group. A finite
tower of quadratic extensions lies in this field: successively
adjoining all conjugates realizes its normal closure inside
iterated extensions by elementary abelian 2-groups.

No cyclic odd kernel is defined over \(\mathbb Q^{(2)}\), and
there is no nonzero odd torsion point there. Indeed, any finite
subgroup or point defined over this union is defined over a
finite Galois 2-extension. But the first product in (9.1), for
any \(M>1\), is divisible by an odd prime \(\ell\mid M\).
It cannot divide a power of two.

In particular,
\[
 E\bigl(\mathbb Q(E[2^\infty])\bigr)_{\rm tors,odd}=0,                 \tag{10.1}
\]
and no cyclic odd isogeny appears over that field. Every curve
under consideration has a rational point of order two. This is
immediate for the original curve and its twists; at another
rational isogeny-class vertex, the dual of the last two-isogeny
supplies such a point. Hence its image modulo two has order one
or two. The kernel of reduction from level \(2^k\) to level two
is a 2-group, so every finite two-power division group is a
2-group as required. Full rational 2-torsion need not persist
at every isogenous vertex.

Thus a quartic field defining a three-isogeny kernel is not a
tower of quadratic extensions: its normal closure has group
\(\operatorname{PGL}_2(\mathbb F_3)\simeq S_4\) and degree twenty-four.
The degree four alone would not reveal that obstruction.

### Solvable fields

Let \(\mathbb Q^{\rm solv}\) be the union of finite solvable Galois
extensions of \(\mathbb Q\). Then
\[
 \boxed{E(\mathbb Q^{\rm solv})_{\rm tors,odd}=E[3^\infty].}           \tag{10.2}
\]

For \(\ell\ge5\), the normal closure of a cyclic \(\ell\)-kernel
field has group \(\operatorname{PGL}_2(\mathbb F_\ell)\), with
nonabelian simple composition factor
\(\operatorname{PSL}_2(\mathbb F_\ell)\). The point field has
the same obstruction. Neither can be contained in a solvable
Galois extension.

Conversely, \(\operatorname{GL}_2(\mathbb Z/3^k)\) is solvable:
its congruence kernel is a 3-group and
\(\operatorname{GL}_2(\mathbb F_3)/\{\pm I\}\simeq S_4\)
is solvable. Thus the entire \(3^k\)-division field lies in
\(\mathbb Q^{\rm solv}\) for every \(k\). This proves (10.2).

Likewise, among odd \(M>1\), a cyclic \(M\)-isogeny can be
defined over a field with solvable normal closure exactly when
\(M\) is a power of three. This concerns the source curve \(E\);
it does not assert that arbitrary isogenies of odd square degree
are absent.

### A limited intersection statement

If \(F_2=\mathbb Q(E[2^\infty])\), then for every odd \(M\),
\[
 F_2\cap L_M=F_2\cap\mathbb Q(\zeta_M).                              \tag{10.3}
\]
To prove the nontrivial inclusion, the finite Galois group of
\(F_2\cap L_M\) is a 2-group quotient of \(G_M\).
Each elementary root group at an odd prime has odd prime-power
order, so maps trivially to that quotient. These root groups
generate \(\operatorname{SL}_2(\mathbb Z/M)\). The quotient
therefore factors through determinant, proving (10.3).

This is a containment and reduction of the intersection problem;
it does not compute the cyclotomic intersection on the right or
claim independence from the two-primary field.

## 11. ODF10: a control family and the limit of the method

**Proposition ODF10.** There are infinitely many positive integral
parameters \(A\), with no imposed factorial equation, for which
every odd image of \(E_A\) is full.

**Proof.** Fix distinct odd primes \(p,q\), and impose
\[
 A\equiv p\pmod {p^2},\qquad
 A\equiv -1+q\pmod {q^2}.                                           \tag{11.1}
\]
The Chinese remainder theorem supplies an infinite arithmetic
progression of positive solutions. It has
\(v_p(A(A+1))=v_q(A(A+1))=1\): at the first prime \(A+1\) is a
unit, and at the second prime \(A\) is a unit. For every odd
\(\ell\), at least one of \(p,q\) differs from \(\ell\), so
(5.3) holds. The general criterion, ODF5, and the cyclotomic
determinant prove the conclusion. \(\square\)

Thus maximal odd image supplies no contradiction by itself, even
within the integral family. An argument retaining additional
factorial-specific information is not ruled out. The progression
is not evidence that the factorial equation has another solution.

The known Brown parameters at \(n=5,7\) also satisfy the same
local criterion, using the primes three and five. Their
valuations in \(n!\) are respectively \(1,1\) and \(2,1\).
Thus the argument is compatible with known solutions without
requiring a computation of their division fields.

## 12. The first gap, an exact exclusion target, and the next lemma

### First gap toward classifying Brown indices

Nothing proved above forces the actual factorial Frey curve to
have a smaller odd image. In fact, the equation forces the
maximal one. No new \(n\) has been excluded.

To obtain a contradiction, an additional factorial-specific
construction would have to produce a point or subgroup over a
field that cannot support it. The simplest precise target is:

> **Next exclusion lemma to investigate (not proved or assumed).**
> For a specified unbounded class of candidate indices
> \(\mathcal N\subseteq\{8,9,\ldots\}\), construct from the
> factorial identities, under the Brown hypothesis, an odd
> integer \(M_n>1\), a number field \(K_n\), and a
> \(G_{K_n}\)-stable cyclic subgroup
> \(C_n\subset E_{a_n}[M_n]\) of order \(M_n\), such that
> \[
>   \Psi(M_n)\nmid[K_n:\mathbb Q].
> \]
> Then ODF7 excludes every Brown index in \(\mathcal N\).

An odd-degree \(K_n\) would suffice. A quadratic tower would
also suffice by ODF9, even when its degree is divisible by
\(\Psi(M_n)\). This is a sufficient missing lemma, not a
claim that such a construction exists. A uniform version
covering all remaining indices would solve the classification;
the present work does not make that step easier by assertion.

### Why the existing cubic resolvent does not fill the gap

The project already attaches a pure cubic field
\(\mathbb Q(\sqrt[3]{n!})\) to the 3-division structure in
[E7.7](../../branches/E7-pure-cubic-sclass.md).
The cubic resolvent describes a partition of the four projective
3-torsion lines into two pairs. It does not single out a line.

In group terms, the action of \(S_4\) on the three partitions
into pairs has degree three, whereas the action on the four
lines has degree four. A stable partition is not a stable
cyclic subgroup. Accordingly, neither the cubic field nor any
quadratic extension of it can define a three-isogeny kernel:
their degrees over \(\mathbb Q\) are three and six, respectively,
and neither is divisible by four. The norm and class-group
conditions in the existing work are compatible with this
restriction.

This distinction is the first concrete obstruction to using
that existing field as the missing descent.

### A separate structural continuation

Equation (10.3) reduces any entanglement with the two-power
division field to a cyclotomic intersection. A narrower next
structural question is to determine that intersection from the
actual squareclasses of \(a\) and \(a+1\), while retaining the
factorial valuation profile. No equality with a specified finite
two-power level is asserted. Solving this separate question
would refine the full adelic structure, not automatically
exclude a Brown index.

## 13. Adversarial checks and evidence limits

The final draft was read in parallel for sections 1–7 and sections 6–12.
No blocking mathematical defect was reported. The final revision qualified
independence by distinct primes, corrected the E7 section references, and
used a rational point of order two rather than full rational 2-torsion
for arbitrary isogenous vertices. The cubic-field statement now covers
any quadratic extension without an ambiguous degree description.
This records AI review activity only; the evidence status remains pending
independent review.

The written checks made the following distinctions explicit.

- The replacement prime is \(3\), not the torsion characteristic.
  The strict estimate \(v_3(n!)<n/2<\ell\) handles that case.
- The odd local equation is minimal because \(c_4\) is a unit.
  No unverified claim about reduction at two is used.
- Nonsplit multiplicative reduction involves an unramified
  quadratic character. General ramified twists are handled
  separately by commutators.
- The lifting argument uses entire elementary root groups.
  Residual surjectivity at three is not used as a substitute.
- The cross-prime proof uses induction on subdirect products;
  pairwise field intersections alone are insufficient.
- The special linear group at three is solvable and nonperfect.
  The proof places it first and invokes perfectness only at
  primes at least five.
- A rational cyclic subgroup is distinct from a rational point.
  Its exact degree cost is \(\Psi(M)\), not \(J_2(M)\).
- Normal-closure degree restrictions require a Galois field.
  They do not replace the smaller degrees of arbitrary fields.
- Negation of a point is one global sign, including for
  composite \(M\).
- Solvable extensions and quadratic towers are different:
  three-power torsion is available in the former, absent in
  the latter.
- The infinite progression (11.1) is a proof of a limitation,
  not a numerical control or a counterexample search.
- All new labels remain pending review. No conclusion is
  promoted to formalized or added to the shared registry.

## 14. Sources inspected and dependency record

All the following sources were opened and the indicated statements
checked on 14 December 2026. No long quotation is reproduced.

**[B]** Paul Erdős, *Beweis eines Satzes von Tschebyschef* (1932),
pp. 194–198.
[Primary scan](https://users.renyi.hu/~p_erdos/1932-01.pdf).
The opening statement and proof give Bertrand's postulate.
Used only for the interval prime in ODF1.

**[CL]** Garen Chiloyan and Álvaro Lozano-Robledo,
*A classification of isogeny-torsion graphs of \(\mathbb Q\)-isogeny
classes of elliptic curves*, arXiv:2001.05616v3, Theorem 4.6,
printed p. 8.
[Author preprint](https://arxiv.org/pdf/2001.05616).
Used for the rational cyclic-degree list in section 1.2.
The primary preprint was inspected; no claim is made to have
inspected the publisher's copy or the original Kenku proof.

**[D]** Christophe Debry, *Beyond two criteria for supersingularity:
coefficients of division polynomials*, Journal de Théorie des
Nombres de Bordeaux 26(3) (2014), 595–605, section 1, p. 597.
[Primary PDF](https://www.numdam.org/item/JTNB_2014__26_3_595_0.pdf).
Used for the general third division polynomial and its torsion
interpretation; the integral-parameter obstruction is reproduced
algebraically in section 1.1.

**[DDT]** Henri Darmon, Fred Diamond, Richard Taylor,
*Fermat's Last Theorem*, inspected author PDF dated 9 September 2007,
Proposition 1.5 and preceding Tate-period identity, printed p. 20;
Proposition 2.12, printed pp. 57–58.
[Author PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf).
Used for Tate uniformization, \(v_p(q_E)=v_p(\Delta_{\min})\),
and the unramified character in the nonsplit multiplicative case.
The dates and printed page numbers describe this inspected version.

**[T]** Jean-Pierre Serre, *Abelian \(\ell\)-adic Representations and
Elliptic Curves*, McGill lectures, originally 1968, inspected reprint.
[Scan](https://www.math.mcgill.ca/darmon/courses/18-19/gs/serre-mcgill.pdf).
Chapter IV section 3.2, printed IV-20–21: residual transvection
and irreducibility. Appendix IV A.1.1–A.1.3, printed IV-29–34:
Tate torsion and Kummer description. Printed IV-28:
failure of naive lifting at three.
The exact inertia-image step is proved in ODF2 rather than
left as an appeal to an exercise.

**[Z]** David Zywina, *Open image computations for elliptic curves
over number fields*, section 3, Lemmas 3.1–3.4, pp. 11–12.
[Author PDF](https://davidzywina.github.io/papers/OpenImageANTS.pdf).
Used for the classical group-theoretic background, especially
Goursat and the simple-quotient distinction at three.
The finite-ring commutator and subdirect-product proofs are
written explicitly in section 6.

**[W]** Andrew Snowden, *Math 679, Lecture 2: Elliptic curves*,
2013, section “The Weil pairing”.
[Author course notes](https://websites.umich.edu/asnowden/teaching/2013/679/L02.html).
Used for the nondegenerate alternating equivariant pairing;
equation (5.2) follows from its action on a basis.
The cyclotomic Galois group over \(\mathbb Q\) supplies the
full determinant.

**[S]** Andrew Sutherland, *18.783 Elliptic Curves, Lecture 5:
Isogeny Kernels and Division Polynomials*, 18 September 2025,
Theorem 5.11 and its field-of-definition discussion, p. 5.
[MIT notes](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec05.pdf).
Used only for the correspondence between stable finite kernels
and quotient isogenies over their field of definition.

**Repository dependencies and overlap boundaries.**
E7.1–E7.2 are reproduced in section 1; the E7.3 factorization is
reproduced in section 7 for the isogeny-class extension. E3.37 supplies compatible prior residual-inertia context,
but the local argument here is self-contained from the cited standard
theorems. E7.7 and E7.12 already give modulo-three results; they are
not relabeled as new. No PRO-06 conductor bound, cubic class-number
hypothesis, or factorial-polynomial Kummer claim is used as an input.

## 15. Coordination and handoff

Before reservation, AGENTS.md, README.md, ai/DIGEST.md and ai/P.md
were read, along with the December 14 integration and source summaries.
All nineteen then-live research branches and their topic manuscripts
were inspected: ten web branches, eight PRO branches, and Wilson.
There were no open pull requests or issues.

The eight PRO tips and Wilson tip were already ancestors of the recorded
main. Existing web reservations cover continued fractions, factorial
orders, power-free neighbors, character distance, mixed-prefix carries,
odd/even factorial root fields, cubic gap collisions, intersection
bounds, and joint valuation/residue support. In particular,
research/web-joint-valuation-residue-support reserves K130.
None owns the full odd-division-field question here.

Immediately after the reservation commit, branch tips were rechecked:
the other nineteen research tips and main were unchanged, this
branch pointed to the reservation commit, and there were still no
open PRs. The final live inventory check also found all other branch
tips and main unchanged, no new competing reservation, and no open PRs.

The host files referenced by AGENTS.md,
~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md, were
unavailable both at those locations and the corresponding mounted
workspace paths. This is a limitation of the environment, not a claim
that those instructions have been satisfied. The accessible repository
instructions and the user's explicit pure-mathematics,
single-manuscript workflow were followed.

Git clone authentication was unavailable. The connected GitHub interface
created exactly this one branch from the recorded main and committed
the reservation; the same interface is used for the completed
manuscript and remote-tip verification. Only this manuscript is changed.
No merge, force push, deletion, registry edit, or research code is part
of the handoff.

**For the integrator:** retain pending-review status until the final
manuscript receives an independent check. The main claims to audit are
ODF1–ODF6 and the core calculations in ODF8. ODF7–ODF10 are explicit
consequences and controls. The classification gap is section 12.
