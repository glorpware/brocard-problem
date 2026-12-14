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


---

# Continuation: exact mixed-prime entanglement and adelic index

14 December 2026. Local labels ODF11–ODF20, **AI written deductions pending independent review**. Continuation of ODF6 and (10.3) on the same branch. This section studies the two-primary division tower only insofar as it controls odd-prime entanglement, the full adelic image, and torsion over abelian fields. It does not study Selmer groups, ranks, modular degrees, or isogeny discriminant optimization. No new index is certified excluded; no Lean, experiments, enumeration, or research code. The eventual conclusions use the previously reviewed, unconditional analytic input B8.23, not abc or the announced standing hypotheses. The elementary finite-level statements below are independent of B8.23.

## 16. Notation and summary of the new theorems

Put \(b=a+1\), \(N=ab=n!/4\), and keep the positive-parameter model
\[
 E=E_a:y^2=x(x-a)(x+1).
\]
For the field statements, write
\[
 L=\mathbb Q(\zeta_{2^\infty}),\quad
 \Omega=\bigcup_{M\ {\rm odd}}\mathbb Q(\zeta_M),\quad
 F_2=\mathbb Q(E[2^\infty]),\quad K_j=\mathbb Q(E[j]).
\]
Here the union in \(\Omega\) is directed by divisibility. For \(x>0\) an integer define
\[
 d(x)=\prod_{\substack{p\ {\rm odd}\\v_p(x)\ {\rm odd}}}p,\qquad
 d(x)^*=(-1)^{(d(x)-1)/2}d(x),\qquad
 D(x)=\mathbb Q(\sqrt{d(x)^*}).
\]
If \(d(x)=1\), interpret \(D(x)=\mathbb Q\). The signed discriminant \(d(x)^*\) is odd, fundamental when nontrivial, and has absolute value \(d(x)\).

The **full adelic index** means the index of the image in
\(\operatorname{GL}_2(\widehat{\mathbb Z})\), including the factor six for full rational 2-torsion. All image statements are up to a choice of compatible Tate bases.

**ODF11–20 summary.** At any hypothetical Brown index \(n\ge8\) with neither \(a\) nor \(b\) square, the full adelic index is exactly \(48\), and
\[
 F_2\cap\mathbb Q^{\rm ab}=L(\sqrt a,\sqrt b),\qquad
 F_2\cap\Omega=D(a)D(b).
\]
For every odd \(M\), the intersection with the \(M\)-division field is exactly the compositum of those \(D(x)\), \(x=a,b\), for which \(d(x)\mid M\).

If a factor is square, the same full adelic index is exactly \(192\) provided the square factor has an odd prime divisor of valuation \(2\bmod4\). This witness is forced at all sufficiently large hypothetical Brown indices (no numerical onset is given). The two square cases have different abelian fields, described exactly in sections 20–21. The lower-square case is eventually impossible by an elementary terminal-prime argument.

In particular, for every sufficiently large hypothetical Brown index, there are exactly two structural possibilities:

| Case | 2-adic image index in the kernel of reduction modulo two | Full adelic index | Degree of \(F_2\cap\Omega\) | Torsion over \(\mathbb Q^{\rm ab}\) |
| --- | ---: | ---: | ---: | --- |
| Neither factor square | 2 | 48 | 4 | \((\mathbb Z/4)^2\) |
| \(b=t^2\) | 4 | 192 | 8 | \(\mathbb Z/8\times\mathbb Z/4\) |

In both cases the full 2-adic image is the inverse image of its image modulo four. In the second row the odd intersection is \(D(t-1)D(t)D(t+1)\). These are conclusions under the Brown hypothesis, not assertions that either family contains an unbounded sequence of solutions.

## 17. ODF11: the exact modulo-four and modulo-eight commutator

Let \(H\) be the image on \(T_2(E)\), so \(H\subseteq\Gamma_2:=I+2M_2(\mathbb Z_2)\). Denote the closed commutator subgroup by \(H'\). For \(r\ge1\) put
\[
 S(r)=\ker\bigl(\operatorname{SL}_2(\mathbb Z_2)\longrightarrow
 \operatorname{SL}_2(\mathbb Z/2^r\mathbb Z)\bigr).
\]
Write \(T_1=(-1,0)\), \(T_2=(0,0)\), and choose a Tate basis whose reductions in \(E[2]\) are \(T_1,T_2\). Here subscripts on these points are not level numbers.

Yelton's Theorem 1(a) [Y] gives
\[
 K_4=\mathbb Q(i,\sqrt a,\sqrt b).
\]
For a Galois element write its sign changes on \(\sqrt a,\sqrt b,i\) as \(\alpha,\beta,\gamma\in\mathbb F_2\), respectively (zero means unchanged). Then the mod-four action in the chosen basis is
\[
 I+2\begin{pmatrix}\gamma&\alpha+\gamma\\ \beta&0\end{pmatrix}
       \pmod4.                                                     \tag{17.1}
\]
Here is a direct check, including the diagonal entry that cannot be inferred solely from x-coordinates. Put \(v=\sqrt b\). A half of \(T_1\) is
\(P_1=(v-1,iv(v-1))\). Indeed the tangent through \(T_1\) has slope \(i(v-1)\), and its intersection polynomial is \((x+1)(x-(v-1))^2\). Changing the sign of \(i\) negates \(P_1\), adding \(T_1\). Changing the sign of \(v\) gives \((-v-1,iv(v+1))\), which is precisely the translate by \(T_2\) using the addition formula \(x\mapsto-a/x,\ y\mapsto ay/x^2\). This gives the first column. A half \(P_2\) of \(T_2\) has x-coordinate \(i\sqrt a\) or its negative (halving formula, or tangent through \(T_2\)). Translation by \(T_1\) exchanges the two x-values, while translation by \(T_2\) negates the point and fixes x. Thus the top entry in column two is \(\alpha+\gamma\). The determinant modulo four equals the cyclotomic character, \(1+2\gamma\), forcing the remaining diagonal entry to be zero in the increment. Replacing either lift by a different half conjugates by a matrix equal to identity modulo two and does not alter this increment.

Let \(X=E_{12}\), \(Y=E_{21}\), \(C=E_{11}+X\) in \(M_2(\mathbb F_2)\). If neither factor is square, the three signs vary independently: \(a,b\) are positive coprime nonsquares, so \(a,b,ab\) are nonsquares, and \(-1\) is independent of their positive classes. The increment space is \(\langle X,Y,C\rangle\). If \(b\) is square it is \(\langle X,C\rangle\); if \(a\) is square it is \(\langle Y,C\rangle\). Both cannot be squares since positive consecutive squares with difference one are only 0 and 1.

For any \(A,B\) in the increment space,
\[
 [I+2A,I+2B]\equiv I+4[A,B]\pmod8
\]
where the group commutator on the left and additive matrix commutator on the right use the same order convention. Products add the increments modulo eight. Since \([X,Y]=I\), \([C,X]=X\), \([C,Y]=I+Y\) over \(\mathbb F_2\), the image of \(H'\) modulo eight is exactly \(I+4W\), with
\[
 W=\begin{cases}
 \mathfrak{sl}_2(\mathbb F_2)& a,b\text{ nonsquares},\\
 \langle X\rangle& b\text{ square},\\
 \langle I+Y\rangle& a\text{ square}.
 \end{cases}                                                       \tag{17.2}
\]
This distinguishes the two consecutive square cases: \(X\) has rank one whereas \(I+Y\) is invertible over \(\mathbb F_2\).

## 18. ODF12: lift the commutator without a classification of 2-adic images

### Filtration lifting

If a closed subgroup \(J\subseteq S(r)\), \(r\ge2\), maps onto \(S(r)/S(r+1)\simeq\mathfrak{sl}_2(\mathbb F_2)\), then \(J=S(r)\).
Indeed
\[
 (I+2^k A)^2\equiv I+2^{k+1}A\pmod{2^{k+2}}\quad(k\ge2).
\]
Squaring propagates all three independent increments to every higher layer, and successive correction followed by closedness gives every element of \(S(r)\). The layer is precisely trace-zero matrices by the determinant identity, with all three basis directions realized by elementary matrices and a determinant-one diagonal.

Since \(H\subseteq\Gamma_2\), its commutators lie in \(S(2)\). In the nonsquare case (17.2) and the lifting lemma give **\(H'=S(2)\)** exactly. This needs no valuation or prime-distribution assumption.

### A two-direction local lemma

Suppose \(H\subseteq\Gamma_2\) contains complete root groups \(U(2^r\mathbb Z_2)\) and \(V(2^s\mathbb Z_2)\) along transverse primitive lines (the reductions of the lines modulo two must differ), and has an element \(g\) of determinant \(3\bmod4\). Here \(r,s\ge1\). Then
\[
 H'\supseteq S(r+s).                                                \tag{18.1}
\]
In a basis on the two lines, the complete groups are standard upper and lower unipotents, with all their parameters (changes of primitive basis only multiply parameters by units). Set \(k=r+s\ge2\). The commutator of \(U(2^r)\) and \(V(2^s)\) is \(I+2^k I\) modulo \(2^{k+1}\) (the diagonal \(1,-1\) reduces to \(I\)). The omitted higher terms have valuation at least \(k+1\).

Since \(k-1\ge r,s\), the elements \(U(2^{k-1}),V(2^{k-1})\) are also present. For the first one, expand
\[
 [g,U(2^{k-1})]\equiv
 I+2^{k-1}(gXg^{-1}-X)\pmod{2^{k+1}},
\]
using integral \(X=E_{12}\) and that \(gXg^{-1}-X\) is even (the cross term has valuation at least \(2k-1\ge k+1\)). For \(g=(g_{ij})\), its top-right coefficient before the factor \(2^{k-1}\) is \(g_{11}^2/\det(g)-1\equiv2\bmod4\), while the bottom-left coefficient \(-g_{21}^2/\det(g)\) vanishes modulo four. The diagonal contributes at most the scalar direction at the next layer. The analogous lower commutator has bottom-left increment one, top-right zero. Thus the three commutators span the entire trace-zero layer at \(k\). Apply the filtration lifting lemma to \(H'\cap S(k)\). This proves (18.1).

### Finding the directions in the factorial

At an odd prime \(p\) dividing \(a\) or \(b\), section 3 gives multiplicative reduction and discriminant valuation \(2e_p\), \(e_p=v_p(n!)\). The proof of ODF2 with torsion characteristic two gives the complete root group of parameters \(2e_p\mathbb Z_2\), even when \(2e_p\) is not a 2-adic unit. Indeed in (3.5) the ramification degree at level \(2^j\) is \(2^j/\gcd(2^j,2e_p)\); the unit is still a \(2^j\)-th power in the maximal unramified extension since \(p\ne2\). The inverse-limit group is exactly the indicated ideal.

The line reduces to \(T_1\) for \(p\mid a\), and to \(T_2\) for \(p\mid b\). On a Tate curve the nonzero \(\mu_2\) point lies in the nonsingular reduction group; the other two nonzero points have positive parameter valuation \(v(q_E)/2\) and lie outside it. On the given odd-prime minimal equation the two colliding roots reduce to the node. For \(p\mid a\) they are \(0,a\) and for \(p\mid b\) they are \(a,-1\). The remaining nonzero 2-torsion point is the unique nonsingular one. Passing through the unramified split extension does not affect inertia or this line. Thus the two directions are genuinely distinct modulo two.

If one factor is a square and has an odd prime with \(e_p\equiv2\bmod4\), it gives parameter ideal \(4\mathbb Z_2\). Bertrand's prime above \(n/2\) has exponent one and must belong to the other factor, giving parameter ideal \(2\mathbb Z_2\). The determinant condition comes from the Weil pairing over \(\mathbb Q\). Equation (18.1) gives \(H'\supseteq S(3)\). Together with (17.2),
\[
 H'=\{g\in S(2): g\bmod8\in I+4W\},\qquad
 |H'/S(3)|=2                                                       \tag{18.2}
\]
in either square case with this explicit witness.

No step assumes that full residual image lifts at the prime two. Only exact root groups or exact commutator layers are used.

## 19. ODF13: the global adelic index and the abelian field cutoff

Let \(G\) denote the full adelic image and \(G'\) its closed commutator subgroup. By ODF6 the odd image is full. We claim
\[
 G'=H'\times\prod_{\ell\ {\rm odd}}\operatorname{SL}_2(\mathbb Z_\ell).
                                                                    \tag{19.1}
\]
At any finite level, the commutator projects onto the commutator of each of its two factors (the two-primary image and the full odd product). The first is a 2-group; the second is generated by odd-prime-power order elementary root groups and consequently has no nontrivial 2-group quotient. Goursat's lemma gives their full product. Projecting to every finite level, followed by compactness, proves (19.1). In particular this does not require that the 2-primary and odd towers themselves be disjoint.

By the Kronecker–Weber theorem [KW], the closed commutator of the absolute Galois group of \(\mathbb Q\) is the kernel of its full cyclotomic character. The full Weil pairing determinant is this character. Surjectivity of the map onto its image gives \(G'=G\cap\ker(\det)\). Since the determinant on \(G\) is surjective, the index in the ambient group \(\Gamma_2\times\prod_{\ell\ {\rm odd}}\operatorname{GL}_2(\mathbb Z_\ell)\) equals the index of the determinant-one subgroups. By (19.1) this is \([S(1):H']\). The ambient group has index six in the full general linear group. Each successive special-linear layer from \(S(1)\) to \(S(2)\) to \(S(3)\) has size eight, including the first (expand the determinant mod four and realize the three directions).

It follows that
\[
 [\operatorname{GL}_2(\widehat{\mathbb Z}):G]=
 \begin{cases}
 48 &a,b\text{ nonsquares},\\
 192&\text{one factor square and the valuation-two witness holds}.
 \end{cases}                                                       \tag{19.2}
\]
Without the witness, (17.2) still gives index at least 192 in the square cases, not necessarily equality.

Also \(F_2\cap\mathbb Q^{\rm ab}\) is the fixed field of \(H'\). The determinant-one congruence subgroup \(S(r)\) in \(H\) is the subgroup fixing \(K_{2^r}L\). Thus if \(H'\supseteq S(r)\), every abelian subfield of \(F_2\) lies in \(K_{2^r}L\). In the nonsquare case \(H'=S(2)\), giving
\[
 F_2\cap\mathbb Q^{\rm ab}=K_4L=L(\sqrt a,\sqrt b).                  \tag{19.3}
\]
In either square case with witness it suffices to find the maximal abelian subfield of \(K_8L\); no unknown higher division-field generators enter.

For comparison, the generic full-rational-two-torsion adelic problem is studied in [CFZ]. Here one root difference equals one, so its full \(\Gamma_2\) image criterion is not applicable; (17.1)–(19.2) treat this particular deficit explicitly without invoking any database of images.

## 20. ODF14: exact odd intersections, with no square factor

By ODF9, for every odd \(M\) one has
\(F_2\cap K_M=F_2\cap\mathbb Q(\zeta_M)\), including the full odd tower by directed union. The Kronecker–Weber theorem and Chinese remainder theorem identify \(\mathbb Q^{\rm ab}\) with the compositum \(L\Omega\), with independent dyadic and odd cyclotomic Galois factors. Removing the dyadic character factor from the quadratic field \(\mathbb Q(\sqrt x)\) gives \(D(x)\): for example, the odd prime Gauss sums generate \(\sqrt{(-1)^{(p-1)/2}p}\), and \(L\) contains \(i,\sqrt2\). Thus \(L(\sqrt x)=L D(x)\). The odd conductor of \(D(x)\) is precisely \(d(x)\), since each prime dividing that odd fundamental discriminant ramifies, and the Gauss-sum construction places it in \(\mathbb Q(\zeta_{d(x)})\).

Coprimality makes the supports of \(d(a),d(b)\) disjoint. Therefore (19.3) proves
\[
 F_2\cap\Omega=D(a)D(b),\qquad
 F_2\cap K_M=\prod_{\substack{x\in\{a,b\}\\d(x)\mid M}}D(x).         \tag{20.1}
\]
The product denotes compositum. A character which uses both nontrivial quadratic generators has conductor \(d(a)d(b)\), so it cannot enter at a smaller modulus by cancellation. This proves the formula even if one factor is twice a square (its odd discriminant is trivial), but neither is an actual square. In particular the mixed intersection degree is \(2^j\), where \(j\) counts the nontrivial \(d(x)\) dividing \(M\). Nothing in (20.1) assigns the individual prime factors of the known product \(d(a)d(b)=d(n!)\) to the correct sides.

## 21. ODF15–16: square factors produce new abelian fields

In this section assume the square-case witness of section 18 when asserting the entire maximal abelian subfield of \(F_2\). All calculations of the maximal abelian subfield of \(K_8L\) itself hold for the indicated positive square parameters without that witness.

Use Yelton [Y, Theorem 1(a), p. 1] with roots \((a,0,-1)\), hence generators \(A_1=1,A_2=i\sqrt b,A_3=\sqrt a\). Put \(u=\sqrt a\), \(v=\sqrt b\). The formula gives
\[
 K_8L=L(u,v,\sqrt{i(v+u)},\sqrt{iv(u+i)},\sqrt{u(1-v)}).             \tag{21.1}
\]
All choices of square-root sign generate the same fields. In \(L\), both \(2\) and \(i\) are squares. We compare radicands modulo squares in the stated intermediate fields. In particular no claim is made that adjoining a fourth root is automatically abelian.

### ODF15: upper square \(b=t^2\), \(t\ge2\)

Here \(u^2=t^2-1=a\), \(v=t\). From a root \(w^2=t+u\) we obtain
\[
 (w+w^{-1})^2=2(t+1),\quad (w-w^{-1})^2=2(t-1).
\]
Conversely \((\sqrt{t+1}+\sqrt{t-1})/\sqrt2\), with signs giving their product \(u\), is a square root of \(t+u\). Hence the first radicand in (21.1) adds precisely those outer square roots over \(L(u)\).

Next \((u+i)(-u+i)=-t^2\), so
\[
 \frac{(u+i+it)^2}{u+i}=2i(t+1).
\]
The second radicand \(it(u+i)\) consequently has the squareclass of \(t(t+1)\) over \(L(u)\). After the outer roots it adds \(\sqrt t\). Finally \(u(1-t)\) adds \(\sqrt u\), since \(1-t\) is already a square in the field with \(i,\sqrt{t-1}\). Hence the exact equality is
\[
 K_8L=L(\sqrt{t-1},\sqrt t,\sqrt{t+1},a^{1/4}).                    \tag{21.2}
\]
Choose a positive real fourth root. The field \(B=L(\sqrt{t-1},\sqrt t,\sqrt{t+1})\) is abelian over \(\mathbb Q\) and contains \(\sqrt a\). The extra fourth root has degree at most two over \(B\), but cannot be in any abelian extension of \(\mathbb Q\): the real quartic \(\mathbb Q(a^{1/4})\) is not normal. For completeness \(X^4-a\) is irreducible for positive nonsquare \(a\): a rational linear factor is impossible, and factoring as \((X^2+cX+d)(X^2-cX+e)\) forces either \(c=0,e=-d,a=d^2\), or \(d=e,d^2=-a\), both impossible. Its nonreal conjugate \(ia^{1/4}\) is absent from the real root field. Therefore \(K_8L/B\) has degree two and its maximal abelian subfield is exactly \(B\).

With the valuation witness this proves
\[
 F_2\cap\mathbb Q^{\rm ab}=L(\sqrt{t-1},\sqrt t,\sqrt{t+1}),\qquad
 F_2\cap\Omega=D(t-1)D(t)D(t+1).                                   \tag{21.3}
\]
The odd supports of the three integers are pairwise disjoint, since their pairwise gcd divides two. Thus for odd \(M\),
\[
 F_2\cap K_M=\prod_{\substack{x=t-1,t,t+1\\d(x)\mid M}}D(x).         \tag{21.4}
\]
This is not just the original quadratic field of \(\sqrt a\), since that is the product of the outer roots, and the middle root adds another possible character.

### ODF16: lower square \(a=t^2\), \(t\ge1\)

Here \(b=t^2+1\) is nonsquare, \(u=t,v=\sqrt b\). The identities
\[
 \frac{(v+t+i)^2}{v+t}=2(t+i),\qquad
 \frac{(1-v+it)^2}{1-v}=2(1+it)
\]
show the first and third radicands of (21.1) have classes \(t+i\) and \(t(t+i)\) over \(L(v)\): for the last, use \(1+it=i(t-i)\) and \((t+i)(t-i)=v^2\). The middle radicand is equivalent to \(v(t+i)\). It follows that
\[
 K_8L=L(\sqrt t,\sqrt{t+i},b^{1/4}).                                \tag{21.5}
\]
Let \(z=b^{1/4}>0\), \(w=\sqrt{t+i}\), and \(q=zw\). Then \(q^2=v(t+i)\), \(q\bar q=b\). Set \(x=q+\bar q\); its square is \(2b+2t\sqrt b\), and with a consistent sign \(y=2v/x\) has square \(2b-2t\sqrt b\). The field
\[
 T_t=\mathbb Q(\sqrt{2b+2t\sqrt b})
\]
is cyclic quartic. Indeed \(x\) determines \(v\); the norm of \(x^2\) in the quadratic field \(\mathbb Q(v)\) is \(4b\), a rational nonsquare, so adjoining \(x\) has degree two there. The automorphism \(v\mapsto-v,\ x\mapsto y\) exists (both satisfy the conjugate quadratic relation), sends \(y\mapsto-x\), and has order four. The field contains both roots, so this gives the full cyclic group. Also \(q=(x\pm iy)/2\), hence \(L(q)=LT_t\).

Consequently \(B=L(\sqrt t,T_t)\) is an abelian subfield of (21.5), and \(K_8L=B(z)\) because \(w=q/z\). As in the upper-square case \(z\) is a positive real fourth root of a positive nonsquare and cannot lie in any abelian extension. The extension over \(B\) has degree two. This proves, with the witness,
\[
 F_2\cap\mathbb Q^{\rm ab}=L(\sqrt t,T_t).                           \tag{21.6}
\]
This is a cyclic-quartic, rather than solely multiquadratic, phenomenon.

For precision about its odd conductor define \(T_t^{\rm odd}=(LT_t)\cap\Omega\), the field of the odd part of a faithful quartic Dirichlet character of \(T_t\). By Kronecker–Weber, deleting the dyadic component of the character is unambiguous up to choice of faithful generator, and \(LT_t=LT_t^{\rm odd}\). For an odd prime \(p\mid b\), necessarily \(p\equiv1\bmod4\); over \(\mathbb Q_p\) the element \(i\) is available. The field \(T_t\mathbb Q(i)=\mathbb Q(i,q)\) from the displayed formulas, and
\[
 q^4=b(t+i)^2.
\]
If \(e=v_p(b)\), precisely one of \(t+i,t-i\) has valuation \(e\), the other zero. Hence \(v_p(q^4)\) is \(e\) or \(3e\). After an unramified extension the unit part has a fourth root; inertia in this Kummer extension has order \(4/\gcd(4,e)\). At any odd prime outside \(b\) this order is one (unit radicand after the unramified extension adjoining \(i\)). These computations use valuations on the rational local field, not on an arbitrarily ramified extension.

The odd conductor is therefore the squarefree integer
\[
 f_t=\prod_{\substack{p\ {\rm odd},\,p\mid b\\4\nmid v_p(b)}}p,        \tag{21.7}
\]
because a character of 2-power order at an odd prime factors through the units modulo that prime and is nontrivial precisely when inertia is nontrivial. This uses the cyclotomic prime-power decomposition and the total ramification of the local prime-power cyclotomic factor [KW, proof of Proposition 20.3]. The quadratic subfield of \(T_t^{\rm odd}\), if the latter has order four, is \(D(b)\), by squaring the character and removing its dyadic component. At a Brown index with \(a=t^2\), a terminal prime has exponent one in \(b\), so the odd character really has order four. (For general nonfactorial parameters, the odd part may have smaller degree, and no quartic order assertion is made without this witness.) At a Brown index, (21.6) yields
\[
 F_2\cap\Omega=D(t)T_t^{\rm odd}.
\]
The supports of \(d(t)\) and \(f_t\) are disjoint. For odd \(M\), the intersection with \(K_M\) is the compositum of \(D(t)\) if \(d(t)\mid M\), and of the following subfield of \(T_t^{\rm odd}\): the full quartic field if \(f_t\mid M\), its unique quadratic subfield if \(d(b)\mid M\) but \(f_t\nmid M\), otherwise \(\mathbb Q\). This follows by listing the powers of the one quartic character and checking conductors, with no cancellation against the character supported on \(t\).

The lower-square alternative is eventually impossible for factorial inputs (section 23). Its inclusion here isolates the actual field-theoretic distinction; the quartic calculation is not needed for the eventual dichotomy.

## 22. ODF17: exact abelian eight-torsion criterion

For every integer \(a>0\), independently of factoriality, equation (17.2) determines the points of \(E[8]\) rational over \(\mathbb Q^{\rm ab}\): they are precisely the vectors fixed by \(H'\bmod8\). Every point of \(E[4]\) is fixed, because \(K_4\) is abelian. A vector of order eight is primitive, i.e. its mod-two reduction is nonzero.

- If neither factor is square, the trace-zero increment space contains \(I\), so no primitive vector is fixed.
- If \(a\) is square the increment \(I+Y\) is invertible, so again no primitive vector is fixed.
- If \(b\) is square the only condition is that the second coordinate be even. This is the subgroup \(\mathbb Z/8\times\mathbb Z/4\); the points of order eight are precisely those with \(4P=T_1=(-1,0)\).

Thus **there is an abelian point of order eight if and only if the upper factor \(b\) is square**. This statement does not need the local valuation witness. If that witness holds in the upper-square case, \(H'\supseteq S(3)\) also prevents a fixed primitive vector modulo sixteen (its level-three layer contains the identity increment), and therefore prevents all higher 2-power torsion. The nonsquare and lower-square cases already prevent order eight. At a Brown index ODF9 excludes all odd torsion over abelian extensions, so these are also the full torsion groups, with the witness qualification in the upper-square case.

There is an explicit field description for the abelian order-eight points when \(b=t^2\). Halves of \(T_1\) have x-coordinate \(t-1\) or \(-t-1\) and y-coordinate in \(\mathbb Q(i)\) (nonzero purely imaginary). By the divisibility-by-two criterion of Bekker–Zarhin [BZ, Theorem 1.1], halving the first type requires square roots of \(t-1,\ t-1-a=-t(t-1),\ t\); halving the second requires roots of \(-t-1,\ -t(t+1),\ -t\). Any field containing one such order-eight point contains its double and hence \(i\), and must contain each of these square roots. Conversely over the corresponding fields the halves exist, and all four halves differ by rational two-torsion. Thus the exact point fields for these two types are respectively
\[
 \mathbb Q(i,\sqrt t,\sqrt{t-1}),\qquad
 \mathbb Q(i,\sqrt t,\sqrt{t+1}).                                   \tag{22.1}
\]
Their degrees are eight if all three odd squarefree parts are nontrivial, and their compositum has degree sixteen then. We establish precisely that condition eventually in section 23. This gives a concrete torsion criterion equivalent to the square-neighbor alternative, not a construction of such torsion from the factorial hypothesis alone.

## 23. ODF18: factorial-specific eventual restrictions

We now explicitly import the earlier reviewed analytic result [B8.23](../../ai/B8.23.md) and its statement and proof in [B-modular.md](../../branches/B-modular.md#b823-joint-fixed-modulus-valuation-mass-derived). For fixed positive integers \(h,d\), any residue \(r\bmod h\) and reduced class \(s\bmod d\), with \(e_p=v_p(N)\) and \(\mathcal L=\log N\), it gives (using the full band \(0,1\))
\[
 \sum_{\substack{p\le n,\ e_p\equiv r\bmod h\\p\equiv s\bmod d}}
          e_p\log p=\left(\frac1{h\varphi(d)}+o(1)\right)\mathcal L.
                                                                    \tag{23.1}
\]
The prime two contributes only \(O(n)=o(\mathcal L)\). We need only \(h=2,4\) and \(d=1,4,8\), all fixed. This is a previously reviewed written analytic deduction, not a theorem re-proved or independently refereed in this continuation. Its proof imports high-derivative exponential sum estimates and the prime number theorem in progressions; see its full source list. No effective onset is asserted.

From \(b-a=1,ab=N\) we have \(\log a,\log b=(1/2+o(1))\mathcal L\). If a factor is square but has no odd prime of exponent \(2\bmod4\), all its odd prime exponents are \(0\bmod4\). Equation (23.1) with \(h=4,d=1\) would bound its log by \((1/4+o(1))\mathcal L\), impossible for all sufficiently large \(n\). This proves the valuation witness in section 18 eventually for either square case. The quantifier is uniform over all possible splits at the specified \(n\): the mass bound is a statement about the full factorial and does not depend on the split.

### Excluding some elementary degeneracies

The fixed-modulus PNT in progressions [PNT] supplies primes in \((n/2,n]\) in every reduced class modulo eight, for every sufficiently large \(n\). Such primes have exponent one and cannot lie in a square or twice a square. If \(a=c t^2\) for \(c=1,2\), all these primes must divide \(b=ct^2+1\), requiring \((-c/p)=1\), contradicted by an inert class in that interval. If \(b=2t^2\), they must divide \(a=2t^2-1\), requiring \((2/p)=1\), again impossible. These elementary terminal obstructions overlap the project's earlier power-neighbor investigations (A8.6–17); no numerical improvement on them is claimed.

In particular for sufficiently large hypothetical solutions, \(a\) is neither square nor twice square, and \(b\) is not twice square. In the nonsquare case this implies both \(d(a),d(b)>1\). In the square case only \(b=t^2\) survives.

### All three odd squarefree parts in the upper-square field are nontrivial

Suppose \(b=t^2\). Then \(N=t^2(t-1)(t+1)\) and \(\log t=(1/4+o(1))\mathcal L\). The valuation witness shows \(d(t)>1\), since \(e_p=2v_p(t)\) on every odd prime dividing \(t\). If \(t-1=c s^2\) for \(c=1,2\), then \(t=cs^2+1\), so every odd prime dividing \(t\) has \((-c/p)=1\). If \(t+1=2s^2\), then \(t=2s^2-1\) and every odd prime dividing \(t\) has \((2/p)=1\). In each of these three cases the primes dividing \(t\) have even \(e_p\) and belong to one half of the reduced classes for a fixed nonprincipal quadratic character modulo four or eight. By (23.1) their complete factorial-block mass is at most \((1/4+o(1))\mathcal L\), and since \(v_p(t)=e_p/2\) their contribution to \(\log t\) is at most \((1/8+o(1))\mathcal L\). The dyadic contribution is \(O(n)\). This contradicts the required log of \(t\).

The remaining case \(t+1=s^2\) requires separate treatment: every terminal prime of exponent one must divide \(t-1=s^2-2\) (neither \(t^2\) nor \(t+1\) permits exponent one). Thus every such prime has \((2/p)=1\), contradicted by the PNT in progressions. Therefore
\[
 d(t-1)>1,\qquad d(t)>1,\qquad d(t+1)>1
\]
for every sufficiently large hypothetical upper-square solution. This is a finite set of fixed-modulus arguments, not a claim of equidistribution in moduli increasing with \(n\). The mass technique is inherited from B8.23 and related B8.24–25; the use here is to make the degree of the odd intersection in (21.3) exact.

## 24. ODF19: conclude the eventual full-image dichotomy

For large \(n\), section 23 and (20.1) give intersection degree four in the nonsquare case (two independent quadratic fields with disjoint nonempty supports). For an upper square, (21.3) gives degree eight (three independent quadratic fields with pairwise disjoint nonempty supports).

By ODF6 and the elementary field-compositum version of Goursat's lemma, the index of the full adelic image in the product of its own 2-adic projection and the full odd group equals the degree of the intersection of the two division towers. This can be proved at finite levels by the Galois compositum degree formula; the inverse-limit statement follows since the intersection just computed is finite, and the finite indices eventually attain that degree.

Divide the relative adelic indices of (19.2), namely 8 and 32 after removing the factor six, by the respective intersection degrees 4 and 8. The index of \(H\) in \(\Gamma_2\) is therefore 2 or 4. But the images modulo four have exactly sizes 8 or 4 by (17.1), inside the order-sixteen group \(\Gamma_2\bmod4\). Their full inverse images already have the corresponding indices. Equality of indices and containment show that \(H\) is exactly the full inverse image in both eventual cases. In particular the groups in section 16 can be specified as
\[
 H=\begin{cases}
 \{g\in\Gamma_2:g_{22}\equiv1\bmod4\}& a,b\text{ nonsquares},\\
 \{g\in\Gamma_2:g_{22}\equiv1,\ g_{21}\equiv0\bmod4\}& b=t^2,
 \end{cases}
\]
in the basis of section 17 and for sufficiently large hypothetical Brown indices. Equation (17.1) specifies which root-squareclasses label its cosets; a naked matrix group without those determinant-character labels would lose the mixed-prime information.

The conclusions also imply the complete mod-\(2^kM\) image in a direct field-theoretic sense: pairs of 2-adic and odd Galois elements must agree on the specified intersection, and every such compatible pair is attained in the infinite compositum. At any particular finite level one must restrict to the intersection of those finite fields (the whole infinite intersection need not yet lie in the smaller fields). For \(k\ge3\) the entire odd intersection is already visible after adjoining the dyadic cyclotomic tower to \(K_{2^k}\); we do not assert it is contained in \(K_{2^k}\) alone for a prescribed finite \(k\) without checking dyadic factors.

## 25. ODF20: precise remaining exclusion target

There is now an exact algebraic alternative instead of an unspecified two-primary exceptional image. In the generic case any attempt to construct an abelian point of order eight from factoriality would force the upper-square alternative. That alternative, if established, reduces the arithmetic problem to \(n!=4t^2(t-1)(t+1)\) and simultaneously forces the three nontrivial, disjoint odd quadratic characters above.

A concrete next lemma sufficient for a genuine exclusion on a specified family is either of the following, **not proved here**:

1. Construct a factorial-specific point of exact order eight over an abelian field at a candidate Brown index whose upper factor cannot be square (e.g. whose Pell exponent is odd by A6.116). ODF17 would contradict that construction.
2. In the upper-square case, independently force an identification or a missing member among the three characters \(D(t-1),D(t),D(t+1)\) in the odd cyclotomic intersection. Their supports are disjoint and nonempty eventually, so any such equality or a trivial one contradicts ODF15/18. A statement merely that they are quadratic characters supported on primes through \(n\) is insufficient: that is already automatic.

The actual first gap is finding this extra input, not calculating a still larger division degree. We have not proved that factoriality supplies abelian 8-torsion in the generic case, nor an independent constraint on the three characters in the square case. The existing odd-descent target of section 12 remains open. Neither a large Galois image nor an exact finite list of possible image indices contradicts existence of an elliptic curve. No new numerical range, effective onset, or classification of \(n\) follows.

## 26. Sources, self-audit, and coordination for this continuation

**[Y]** Jeffrey Yelton, *A note on 8-division fields of elliptic curves*, arXiv:1704.06190v2 (2 August 2017), Theorem 1(a), printed p. 1. https://arxiv.org/pdf/1704.06190 . Opened and inspected, including the rendered first page. The formulas (21.1) follow by the specified cyclic order of the roots and choices of square roots. The new simplifications of the radicands and determination of the abelian subfields are written out here.

**[BZ]** Boris M. Bekker and Yuri G. Zarhin, *The divisibility by 2 of rational points on elliptic curves*, MPIM preprint 2016-32, Theorem 1.1, printed p. 1 (PDF page 5). https://archive.mpim-bonn.mpg.de/id/eprint/3001/1/preprint_2016_32.pdf . Opened and inspected. Used only for the necessary and sufficient square-root criterion in section 22. The tangent and translation check in section 17 is direct.

**[KW]** Andrew V. Sutherland, MIT 18.785 Number Theory I, Lecture 20, 15 November 2017, Theorem 20.1 and Proposition 20.3. https://math.mit.edu/classes/18.785/2017fa/LectureNotes20.pdf . Opened and inspected the theorem and the prime-power inertia description. Used for the maximal abelian extension of \(\mathbb Q\), the decomposition of cyclotomic characters, and the local conductor calculation. The quadratic Gauss-sum identification is the standard identity \((\sum_{x\bmod p}(x/p)\zeta_p^x)^2=(-1)^{(p-1)/2}p\); the absence of other odd conductor factors follows from CRT.

**[PNT]** Zeév Rudnick, *Primes in arithmetic progressions: fixed modulus*, course notes, 26 May 2015, section 2, p. 2. https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf . Opened and inspected. Only the qualitative fixed-modulus asymptotic for the difference between the counts at \(n\) and \(n/2\) is used. No numerical threshold or counterexample search.

**[CFZ]** David Corwin, Tony Feng, Zane Kun Li, Sarah Trebat-Leder, *Elliptic curves with full 2-torsion and maximal adelic Galois representations*, arXiv:1207.5169v2, Theorem 1.1, p. 2. https://arxiv.org/pdf/1207.5169 . Opened and inspected for background; its maximal-\(\Gamma_2\) hypothesis is not assumed for this family and its theorem is not an input to the new index formula.

**Imported prior results:** ODF1–ODF9 (earlier sections, pending review), reviewed B8.23 with the precise specialization (23.1); prior terminal power tests A8.6–17 and B8.24–25 acknowledged as related arithmetic, not newly registered results. Section 18 uses the same classical Tate argument and sources [DDT], [T] as ODF2. No new theorem is asserted from an uninspected source.

**Self-audit.** Checked the distinctions between \(K_4\) and \(K_4L\), the full adelic image and the product of its local projections, and finite and infinite intersections. The index calculation uses the commutator of the *global* group, not simply the 2-adic determinant kernel. The commutator-layer proof accounts for trace zero in characteristic two, where the identity itself is trace zero. The nonsquare and twice-square cases have the same index formula but not always the same odd intersection degree at small indices. The square-case infinite-field formulas require a valuation-two prime; the mod-eight criterion does not. Both fourth-root nonnormality arguments use positive nonsquares; the lower-square quartic is proved cyclic separately and its exact odd conductor does not assume every odd valuation is odd. The square-neighbor analytic estimates are uniform only in the fixed moduli and do not give a numerical threshold. The two directions in the Tate argument are justified via distinct nonsingular reductions. No external or independent referee was available during this continuation; the derivations have only the stated self-checks and the earlier separately reviewed project inputs. Retain pending-review status.

**Coordination.** Resumed the existing manuscript at commit aac37d228ed335840b94085abd1b14f7a6bdc56a. Live branch inventory and open PRs were checked at the start and again before the commit. Two new reservations, research/web-frey-archimedean-degree and research/web-frey-two-selmer-growth, were read; they explicitly exclude odd division image questions. All other previously inspected reservation tips and main were unchanged. No overlap identified. Only this file is edited; the original sections and their attribution are preserved. The referenced parent workspace files remain unavailable; no local Git authentication or Lean access is needed for this connected-GitHub manuscript update. No merge, force push or deletion. For this continuation use the supplied GPT-6.2 commit attribution convention gpt-6.2-sol-web; the interface thinking-effort setting cannot be independently verified here.
