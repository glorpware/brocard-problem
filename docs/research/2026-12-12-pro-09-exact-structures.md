# PRO-09 — Which exact structures retain the shift by one?

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> One local replay used a different Python version. Its mathematical output agrees.

## Main result and status

**Strongest statements.** Two unconditional classifications now delimit the proposed structures.

**PRO-09-L11 (all integral factorial moment lifts).** For every integer \(n\geq1\) and every integer \(t\geq0\), define
\[
B_n(t)=\bigl((i+j)!\bigr)_{0\leq i,j<n}+t e_0e_0^T.
\]
Then
\[
B_n(t)=YY^T\text{ for some }Y\in M_n(\mathbb Z)
\quad\Longleftrightarrow\quad
1+nt\text{ is a square in }\mathbb Z.
\]
The constructive proof in §13 clears denominators by a recursive rational orthogonal transformation and the factorial divisibility of successive rows. At the exact Brocard mass \(t=(n-1)!\), **even the full integral Gram condition is automatic**. It cannot provide an additional obstruction to a Brown solution. The proof covers a stated larger class of triangular integer matrices; it is not merely an example-by-example observation.

**PRO-09-L12 (all virtual factorizations of the shifted regular object).** For every \(n\geq1\), in each of the Burnside ring \(A(S_n)\) and the complex representation ring \(R_{\mathbb C}(S_n)\), the element one plus the regular object has a factorization into two nonunits if and only if \(n\in\{4,5\}\). Moreover, in any such factorization the two factors are equal. Here “irreducible element” means a nonzero nonunit with no factorization into two nonunits; it does not mean an irreducible representation or a prime ideal. The proof in §12 reduces all factorizations to the square-root classification below.

The known solution \(7!+1=71^2\) therefore refutes even the weaker proposed lift to two possibly different virtual tensor factors. In the other direction, the integral factorial moment construction always lifts a numerical square and hence cannot distinguish a hypothetical new Brown solution. These are complementary failure theorems for precisely defined classes of models.

**PRO-09-L1 (classification of two structural lifts).** For every integer \(n\geq1\), let \(S_n\) act on itself by left translation, let \(A(S_n)\) be its Burnside ring, and let \(R_{\mathbb C}(S_n)\) be its complex representation ring. Then

\[
\begin{aligned}
1+[S_n]\text{ is a square in }A(S_n)
&\iff n\in\{4,5\},\\
1+[\mathbb C[S_n]]\text{ is a square in }R_{\mathbb C}(S_n)
&\iff n\in\{4,5\}.
\end{aligned}
\]

The rings allow virtual objects, meaning integer linear combinations, including negative coefficients. At \(n=4,5\) the representation roots can nevertheless be chosen to be actual representations. In contrast, the actual \(S_n\)-set \(S_n\sqcup\{\infty\}\) is never an equivariant Cartesian square for any \(n\geq2\).

These are unconditional statements about precisely specified models. Their proofs appear below, including a finite certificate checked by two independent exact methods. **The AI deductions and their integration are candidates pending independent mathematical review; this manuscript is not formally verified.** No priority claim is made. The representation question is closely related to the established theory of sharp characters.

**What this changes for Brocard.** Since \(7!+1=71^2\), the implication

\[
n!+1\text{ is a numerical square}
\quad\Longrightarrow\quad
1+\mathrm{Reg}_{S_n}\text{ has a representation-ring square root}
\]

is false, even allowing virtual representations. Thus the failure of this structural lift at every \(n\geq6\) is **not** an exclusion of Brown indices in that range. The result rules out a natural class of proposed proofs and explains exactly why the successful models at \(n=4,5\) do not extend to \(n=7\).

The other constructions give complementary outcomes:

- The proposed cyclic matrix has Smith form \(\operatorname{diag}(1,\ldots,1,P+1)\), for every positive product \(P=b_1\cdots b_r\). Its cokernel forgets the factors completely.
- A shifted factorial moment matrix retains a substantial lattice, but its rational and integral Gram obstructions and its bilinear metabolizer obstruction vanish whenever \(n!+1\) is a square. Its Smith form is determined explicitly. The smaller core lattice still has a separate residue obstruction, which does not transfer back from the full Hankel matrix.
- Polynomial deformation retains the individual factors. Its polynomial-square classification is classical and is reconstructed here: for \(Q_n(X)=\prod_{j=1}^n(X+j)+1\), the polynomial is a square exactly at \(n=4\), although its value at zero is also a square at \(n=5,7\).
- A monogenic algebra retains an additional derivative invariant. At a square specialization \(Q(0)=m^2\), a canonical ideal \(I=(m,x)\) satisfies
  \[
  (x)/I^2\cong\mathbb Z/\gcd(m,Q'(0))\mathbb Z.
  \]
  This distinguishes equal-product inputs, but the disappearance of that obstruction is not forced by a Brown solution.

**The Brocard–Ramanujan classification is not proved here. Nor is unconditional finiteness proved.** The three familiar solutions are verified directly; the work below addresses structural consequences and their failure modes, rather than presenting a finite search as a classification.

---

## 1. Definitions and the character construction

A **Brown index** is a positive integer \(n\) for which \(n!+1=m^2\) for a positive integer \(m\).

For a finite group \(G\), the Burnside ring \(A(G)\) is the additive group generated by isomorphism classes of finite \(G\)-sets, subject to disjoint-union relations. Multiplication is Cartesian product with diagonal action. Its elements are virtual finite \(G\)-sets. The unit \(1\) is one fixed point, and the cardinality homomorphism sends an actual set to its number of elements. For background, see [R12, §1]; the argument below does not require the table of marks.

The complex representation ring \(R_{\mathbb C}(G)\) is defined similarly using direct sum and tensor product. Linearization
\[
A(G)\longrightarrow R_{\mathbb C}(G),\qquad [Y]\longmapsto[\mathbb C[Y]]
\]
is a ring homomorphism. The regular representation has character \(\rho_G(1)=|G|\), \(\rho_G(g)=0\) for \(g\ne1\).

A square in either ring is a substantially stronger condition than having square cardinality or dimension. The difference is the issue under investigation.

### 1.1 Existence at \(n=4,5\), with an exact explanation

Let \(x\in A(S_n)\) be the natural \(n\)-point set. Let \(J_k\) be the set of ordered injective \(k\)-tuples from that set. An ordered injective \(k\)-tuple, together with one more point, either extends to an injective \((k+1)\)-tuple or repeats exactly one of its \(k\) coordinates. This is an equivariant decomposition, giving
\[
[J_{k+1}]=(x-k)[J_k].
\]
Consequently
\[
[J_4]=x(x-1)(x-2)(x-3).
\]

The polynomial identity
\[
(X^2-3X+1)^2=1+X(X-1)(X-2)(X-3)
\tag{1}
\]
holds in every commutative ring. Applying it in \(A(S_n)\) gives
\[
w_n^2=1+[J_4],\qquad w_n=x^2-3x+1.
\tag{2}
\]
For \(n\geq4\), \(J_4\cong S_n/S_{n-4}\). It is regular exactly when \(n=4\) or \(5\), because \(S_0\) and \(S_1\) are trivial. Thus (2) proves the existence part of PRO-09-L1 in both rings.

This identifies the first factorial-specific step: the stabilizer of four ordered distinct points in \(S_n\) has order \((n-4)!\). For \(n\geq6\), formula (2) gives
\[
\dim(w_n)^2=(n^2-3n+1)^2=1+\frac{n!}{(n-4)!},
\]
not \(1+n!\). At \(n=7\), it produces \(29^2=841\), whereas Brocard gives \(71^2=5041\). Retaining the stabilizer is essential.

The virtual-set root linearizes to an actual representation. Let \(E=\mathbb C^n\) be the point permutation representation and \(V\) its standard summand. Let
\[
K=\ker\!\left(\mathbb C[\{\text{two-element subsets}\}]
   \longrightarrow E\right),
\]
where \(\{i,j\}\) maps to \(e_i+e_j\). The map is surjective for \(n\geq3\), since, for distinct \(i,j,k\),
\[
e_i=\tfrac12\big((e_i+e_j)+(e_i+e_k)-(e_j+e_k)\big).
\]
Set \(W_n=K\oplus\bigwedge^2V\).

For \(g\in S_n\), write \(f\) for its number of fixed points and \(c_2\) for its number of 2-cycles. The two-subset character is \(\binom f2+c_2\), while
\[
\chi_{\wedge^2 V}(g)
=\frac{(f-1)^2-(f+2c_2-1)}2.
\]
Therefore
\[
\chi_{W_n}(g)=f^2-3f+1,\qquad
\dim W_n=n^2-3n+1.
\tag{3}
\]
At \(n=4,5\), every nonidentity permutation has \(f\in\{0,1,2,3\}\), where (3) is \(1,-1,-1,1\), respectively. At the identity its value is \(5\) or \(11\). Squaring these character values proves
\[
W_n\otimes W_n\cong \mathbf1\oplus\mathbb C[S_n]
\qquad(n=4,5).
\]

### 1.2 A degree obstruction that includes virtual roots

**PRO-09-L2.** Let \(G\) be any finite group, and let \(\chi\) be a virtual complex character satisfying \(\chi^2=1+\rho_G\). Then \(\chi\) has exactly two distinct irreducible constituents, each with coefficient \(+1\) or \(-1\). In particular,
\[
|\chi(1)|\leq 2D(G),
\]
where \(D(G)\) is the largest irreducible degree.

**Proof.** Off the identity, \(\chi(g)^2=1\), so \(\chi(g)\in\{-1,1\}\). At the identity, \(\chi(1)^2=|G|+1\). Hence its Hermitian character norm is
\[
\langle\chi,\chi\rangle
=\frac{|\chi(1)|^2+|G|-1}{|G|}=2.
\]
Writing \(\chi=\sum_\lambda a_\lambda\chi_\lambda\), with integer coefficients, character orthogonality gives \(\sum a_\lambda^2=2\). Exactly two coefficients are therefore \(\pm1\). The degree bound follows. This argument does not assume in advance that the group's irreducible characters are real. \(\square\)

For \(S_n\), irreducible degrees \(f^\lambda\) are indexed by partitions \(\lambda\vdash n\). They equal the numbers of standard Young tableaux. We use
\[
f^\lambda=\sum_{\mu\nearrow\lambda}f^\mu,\qquad
\sum_{\mu\vdash n-1}(f^\mu)^2=(n-1)!,
\tag{4}
\]
and the hook-length formula
\[
f^\lambda=\frac{n!}{\prod_{(i,j)\in\lambda}h_{ij}}.
\tag{5}
\]
The tableau interpretation makes the first identity in (4) immediate by removing the box containing \(n\); the second is the regular-representation degree identity. The hook-length formula is Frame–Robinson–Thrall [R1, Theorem 1, p. 318]. The independent computation below uses (4) and (5) separately.

Write \(D_n=\max_{\lambda\vdash n}f^\lambda\). We now prove
\[
4D_n^2<n!\qquad(n\geq7).
\tag{6}
\]

For \(n\geq24\), let \(c\) be the number of removable corners of \(\lambda\). The \(c\) distinct positive row lengths imply
\[
\frac{c(c+1)}2\leq n.
\]
If \(c\leq6\), then \(4c\leq24\leq n\). If \(c\geq7\), then \(4c\leq c(c+1)/2\leq n\). Cauchy–Schwarz and (4) give
\[
(f^\lambda)^2
 \leq c\sum_{\mu\nearrow\lambda}(f^\mu)^2
 <c(n-1)!\leq\frac{n!}{4}.
\]
The strict inequality is justified: the predecessor set is a proper subset of the partitions of \(n-1\). For \(n\geq4\), one partition cannot have both the one-row and the one-column partitions of size \(n-1\) as predecessors. Every omitted irreducible has positive degree.

For \(7\leq n\leq23\), the following complete enumeration gives (6). Every partition was evaluated independently by hook products and by the tableau recurrence. Both methods agree entry by entry, and the sum of squared degrees equals \(n!\) at each index.

| \(n\) | Number of partitions | \(D_n\) | \(4D_n^2<n!\) |
|---:|---:|---:|:---:|
| 7 | 15 | 35 | yes |
| 8 | 22 | 90 | yes |
| 9 | 30 | 216 | yes |
| 10 | 42 | 768 | yes |
| 11 | 56 | 2310 | yes |
| 12 | 77 | 7700 | yes |
| 13 | 101 | 21450 | yes |
| 14 | 135 | 69498 | yes |
| 15 | 176 | 292864 | yes |
| 16 | 231 | 1153152 | yes |
| 17 | 297 | 4873050 | yes |
| 18 | 385 | 16336320 | yes |
| 19 | 490 | 64664600 | yes |
| 20 | 627 | 249420600 | yes |
| 21 | 792 | 1118939184 | yes |
| 22 | 1002 | 5462865408 | yes |
| 23 | 1255 | 28542158568 | yes |

If a representation-ring root existed at \(n\geq7\), PRO-09-L2 and (6) would imply
\[
\sqrt{n!+1}=|\chi(1)|\leq2D_n<\sqrt{n!},
\]
a contradiction. The remaining excluded indices \(n=1,2,3,6\) have \(n!+1=2,3,7,721\), respectively, which are nonsquares; for the last, \(26^2<721<27^2\).

This proves the representation-ring classification. A Burnside-ring root would linearize to a representation-ring root, so it proves the Burnside-ring nonexistence as well. Together with §1.1, PRO-09-L1 is proved. \(\square\)

The finite portion of this proof is a reproducible exact certificate, not a purported search for all Brown indices. Section 9 contains its complete code and output.

### 1.3 Equal order does not determine the representation invariant

This invariant is not just a function of the integer product. Both \(S_4\) and the cyclic group \(C_{24}\) have order \(24\). The former has the tensor square root above. In the latter every irreducible has degree one, so PRO-09-L2 would force a root of dimension at most two, incompatible with \(24+1=5^2\).

More generally, for every integer \(t\geq3\), the generic square product \(P=t^2-1\) gives a cyclic group \(C_P\) for which \(1+\rho_{C_P}\) has no virtual character square root. Thus a square numerical order does not supply the needed character. The group structure supplies genuinely additional information, but Brocard's equation does not force that information to take the desired value.

---

## 2. Actual counting objects: a complete obstruction

**PRO-09-L3.** For every finite group \(G\) of order \(q>1\), the \(G\)-set
\[
X=G_{\rm regular}\sqcup\{\infty\}
\]
has no nontrivial equivariant Cartesian factorization \(X\cong Y\times Z\). One factor must be a singleton. In particular it is not an actual equivariant square.

**Proof.** The \(G\)-fixed point count of \(X\) is one, so \(Y\) and \(Z\) each have exactly one globally fixed point. For every nonidentity \(g\), the equality
\[
1=|X^{\langle g\rangle}|=|Y^{\langle g\rangle}|\,|Z^{\langle g\rangle}|
\]
shows that each factor has exactly one point fixed by \(g\). If a point other than its global fixed point had a nontrivial stabilizer, that stabilizer would fix two points, a contradiction. All remaining orbits are free.

Thus \(|Y|=1+aq\), \(|Z|=1+bq\) for nonnegative integers \(a,b\), and
\[
1+q=(1+aq)(1+bq)
\quad\Longrightarrow\quad a+b+abq=1.
\]
Its only nonnegative solutions are \((a,b)=(1,0),(0,1)\). \(\square\)

This obstruction applies even to the known Brown solutions. Forgetting the action always permits an \(m\)-by-\(m\) arrangement when the cardinality is \(m^2\); that arrangement does not provide an action on the two factors making the original bijection equivariant.

A positive control shows the precise scope. Let \(X_c=\{\infty\}\sqcup cG\). The same proof gives
\[
X_c\cong Y\times Y
\iff c=2a+qa^2\text{ for some integer }a\geq0,
\]
with \(Y=\{\infty\}\sqcup aG\). The diagonal product of two free \(G\)-orbits is a union of \(q\) free orbits. This proves sufficiency as well as necessity. The code checks this orbit decomposition for \(2\leq q\leq8\), \(0\leq a\leq3\).

The distinction between an actual set, a virtual set, and an actual representation is material: the actual-set model fails at all three known solutions; virtual sets and actual representations work at \(4,5\); even virtual representations fail at \(7\).

---

## 3. Integral presentations and pairings

### 3.1 The seed matrix forgets the factorization

For positive integers \(b_1,\ldots,b_r\), \(r\geq3\), set \(P=\prod b_i\), \(N=P+1\), and let \(A(b)\) have diagonal entries \(b_i\), superdiagonal entries \(1\), bottom-left entry \((-1)^{r-1}\), and all other entries zero.

**PRO-09-L4.**
\[
\det A(b)=P+1,\qquad
\operatorname{SNF}A(b)=\operatorname{diag}(1,\ldots,1,N),
\qquad
\operatorname{coker}A(b)\cong\mathbb Z/N\mathbb Z.
\]

**Proof.** A contributing permutation must either choose every diagonal entry or, once it chooses one superdiagonal/corner entry, follow the entire cycle. The identity contributes \(P\). The full cycle has sign \((-1)^{r-1}\), exactly cancelled by the bottom-left entry, and contributes \(1\).

The minor in rows \(1,\ldots,r-1\) and columns \(2,\ldots,r\) is triangular with diagonal entries all one. It has determinant one. Hence the product of the first \(r-1\) Smith invariant factors is one, by the determinantal-divisor characterization [R2, Theorem 2.4]. The final factor is \(N\). \(\square\)

This proof works unchanged for every positive product. Permuting the factors, or replacing them by an entirely different list with the same product and length, leaves the Smith form unchanged. No step uses \(b_i=i\).

### 3.2 Which self-dual subgroup is actually justified?

The nonsymmetric matrix naturally gives a perfect pairing between **two** groups,
\[
\operatorname{coker}A^T\times\operatorname{coker}A
 \longrightarrow\mathbb Q/\mathbb Z,\qquad
([u],[v])\longmapsto u^TA^{-1}v\pmod{\mathbb Z}.
\]
It does not, without a chosen identification, give a symmetric self-pairing.

A nonsingular bilinear pairing \(\beta:C\times C\to\mathbb Q/\mathbb Z\) is called **metabolic** here if some subgroup \(H\) equals its annihilator
\[
H^\perp=\{z:\beta(z,h)=0\text{ for every }h\in H\}.
\]
This is a statement about bilinear pairings. No conclusion about a quadratic refinement at the prime two is being asserted. Wall [R10, §§1–2] supplies background on nonsingular finite pairings and annihilators; the special cases used here are proved explicitly.

**PRO-09-L5.** Every nonsingular bilinear pairing on the cyclic group \(C=\mathbb Z/m^2\mathbb Z\) is metabolic.

**Proof.** For a generator \(e\), write \(\beta(e,e)=u/m^2\pmod{\mathbb Z}\). Nonsingularity means \(\gcd(u,m^2)=1\). The unique subgroup \(H=mC\) has order \(m\), and
\[
\beta(me,me)=u=0\pmod{\mathbb Z}.
\]
Thus \(H\subseteq H^\perp\). Nonsingularity gives \(|H^\perp|=|C|/|H|=m\), so equality holds. \(\square\)

Therefore a cyclic-cokernel metabolizer cannot exclude any candidate whose determinant is already a square. Conversely, for a nonsingular finite pairing, a self-annihilating subgroup requires square group order. In this cyclic family the test is exactly the original square test.

Square order alone is insufficient for a general pairing. On \(C=(\mathbb Z/3\mathbb Z)^2\), set
\[
\beta((x_1,x_2),(y_1,y_2))=(x_1y_1+x_2y_2)/3\pmod{\mathbb Z}.
\]
No nonzero vector is isotropic: modulo three its self-pairing numerator is \(1\) or \(2\). Thus this order-nine pairing has no metabolizer.

The symmetric replacement
\[
\mathcal H(A)=\begin{pmatrix}0&A\\A^T&0\end{pmatrix}
\]
does not repair the problem. Its cokernel is the sum of the two dual cokernels, with an off-diagonal linking pairing. Either summand is self-annihilating for every \(P\), including \(P=6!=720\). Its determinant has absolute value \(N^2\) whether or not \(N\) is square. The extra symmetry has made the desired condition automatic.

---

## 4. Factorial moments: a richer exact construction and a stronger limitation

The moment construction uses the entire factorial moment sequence, rather than a presentation of one integer. For \(n\geq1\), define
\[
H_n=((i+j)!)_{0\leq i,j<n},\qquad
B_n(t)=H_n+t e_0e_0^T.
\]
Analytically, \(H_n\) is the moment matrix of \(e^{-x}\,dx\) on \([0,\infty)\), and \(B_n(t)\) adds mass \(t\) at zero. This is an Uvarov-type modification [R4]. All proofs and decisions below can be made with integer and rational arithmetic.

### 4.1 Determinant and rational Gram factorization

Let
\[
C_{ij}=i!\binom ij\quad(j\leq i),\qquad
C_{ij}=0\quad(j>i),\qquad s_i=(-1)^i.
\]
Vandermonde's identity gives
\[
(CC^T)_{ij}=i!j!\sum_k\binom ik\binom jk
=i!j!\binom{i+j}{i}=(i+j)!.
\]
Also \(Cs=e_0\), by the binomial theorem. Hence
\[
B_n(t)=C(I_n+tss^T)C^T.
\tag{7}
\]
Since \(s^Ts=n\),
\[
\det B_n(t)=\left(\prod_{j=0}^{n-1}(j!)^2\right)(1+nt).
\tag{8}
\]
Choosing \(t=(n-1)!\) makes the last factor exactly \(n!+1\).

**PRO-09-L6.** For every \(n\geq1\) and rational \(t\geq0\), \(B_n(t)\) is rationally isometric to the standard positive quadratic form of dimension \(n\) if and only if \(1+nt\) is a rational square.

**Proof.** If \(1+nt=m^2\), take
\[
T=I_n+\frac{m-1}{n}ss^T.
\]
Direct multiplication gives \(T^2=I_n+tss^T\). Thus
\[
B_n(t)=(CT)(CT)^T
\tag{9}
\]
with an invertible rational matrix \(CT\). Conversely, a rational Gram factorization makes the determinant a rational square; (8) then makes \(1+nt\) a rational square. \(\square\)

For integral \(t\), a rational square root of the integer \(1+nt\) is integral. Thus at a Brown index the rational isometry is explicitly constructed. No additional rational quadratic-form invariant can exclude such an index in this family.

The determinant-square implication is special to (7), not a general theorem about symmetric matrices. For example, \(\operatorname{diag}(3,3)\) has square determinant nine but is not rationally isometric to \(I_2\). An isometry would represent three as a sum of two rational squares. Clearing denominators and reducing modulo three forces both numerators, then the denominator, to be divisible by three, contradicting a primitive choice.

### 4.2 The bilinear metabolizer also exists

At a Brown index, (9) realizes the integral lattice with Gram matrix \(B_n\) as a full lattice \(L\subset\mathbb Q^n\) with the standard scalar product. Put \(U=\mathbb Z^n\) and let \(L^*\) denote the dual lattice. Define
\[
M=L+(U\cap L^*).
\]
This lattice is integral: each summand is integral, and cross-pairings are integral because the second summand lies in \(L^*\).

For full commensurable lattices, duality interchanges sum and intersection. Since \(U^*=U\) and \(L^{**}=L\),
\[
M^*=L^*\cap(U+L)=L+(U\cap L^*)=M.
\]
The middle equality follows directly by subtracting an element of \(L\subseteq L^*\). Thus \(M\) is an integral unimodular overlattice. The finite subgroup \(M/L\) of \(L^*/L\) equals its annihilator. This proves the claimed bilinear metabolizer, rather than inferring it just from square determinant. The duality identities can also be proved by choosing rational bases and clearing denominators.

Conversely, a bilinear metabolizer forces \(|L^*/L|=\det B_n\) to be square. By (8), that is equivalent to \(n!+1\) being square. Therefore the bilinear-metabolizer criterion is also exactly equivalent to the original numerical test for this particular family.

### 4.3 Its entire Smith form

**PRO-09-L7.** For \(t=(n-1)!\),
\[
\operatorname{SNF} B_n(t)=
\operatorname{diag}\big((0!)^2,(1!)^2,\ldots,((n-2)!)^2,
((n-1)!)^2(n!+1)\big).
\tag{10}
\]
The same formula with \(1+nt\) replacing \(n!+1\) holds whenever \(t\) is a nonnegative integer multiple of \((n-1)!\). For \(n=1\), the displayed Smith form means the single entry \(1+t\); the preceding list is empty.

**Proof.** First,
\[
\operatorname{SNF}H_n=\operatorname{diag}((j!)^2)_{j=0}^{n-1}.
\tag{11}
\]
For completeness, the monic polynomials
\[
\ell_j(X)=\sum_{k=0}^j(-1)^{j+k}\frac{j!}{k!}\binom jkX^k
=(-1)^j e^X\frac{d^j}{dX^j}(X^je^{-X})
\]
have integer coefficients and a unit triangular coefficient matrix. Integration by parts gives
\[
\int_0^\infty \ell_i(x)\ell_j(x)e^{-x}\,dx
=(j!)^2\delta_{ij}.
\]
For \(i<j\), the \(j\)-th derivative of \(\ell_i\) is zero; for \(i=j\), it is \(j!\), and the remaining integral is \(j!\). Boundary terms vanish. This gives a unimodular integral congruence to the diagonal in (11), whose entries form a divisibility chain. This classical factorial-moment Smith form also appears as a specialization of Miller–Stanton [R3].

A calculation from \(H_n=CC^T\) gives
\[
(H_n^{-1}e_0)_i=\frac{(-1)^i}{i!}\binom n{i+1}.
\tag{12}
\]
Indeed, the inverse Pascal matrix has entries \((-1)^{i-j}\binom ij\), and the final sum is \(\sum_{j=i}^{n-1}\binom ji=\binom n{i+1}\).

Thus \(w=tH_n^{-1}e_0\) is integral and
\[
B_n(t)=H_nR,\qquad R=I+w e_0^T.
\]
All columns of \(R\) except its first are standard basis vectors. Its cokernel is cyclic of order \(1+w_0=1+nt\).

Every prime dividing \(\det H_n\) is at most \(n-1\), whereas \(1+nt\equiv1\pmod{n!}\). At primes dividing \(\det H_n\), \(R\) is invertible, so \(B_n\) has the same primary Smith data as \(H_n\). At primes dividing \(1+nt\), \(H_n\) is invertible and \(R\) supplies one cyclic primary factor. Combining the primary data with the divisibility chain (11) gives (10). \(\square\)

This construction retains factorial torsion, but the entire contribution from the shift is again a single cyclic factor, coprime to that torsion.

### 4.4 What happens to a second sequence quantity?

For a fixed mass \(t\), the normalized Hankel determinants are \(1+kt\), so a square at one index does not force a square at an adjacent index. At the three Brown controls, use the same mass for \(B_n(t)\) and \(B_{n-1}(t)\):

| Brown index \(n\) | Mass \(t=(n-1)!\) | Square factor \(1+nt\) | Previous factor \(1+(n-1)t\) |
|---:|---:|---:|---:|
| 4 | 6 | 25 | \(19\), between \(4^2\) and \(5^2\) |
| 5 | 24 | 121 | \(97\), between \(9^2\) and \(10^2\) |
| 7 | 720 | 5041 | \(4321\), between \(65^2\) and \(66^2\) |

Moreover the chosen mass itself changes with \(n\); this is not one fixed orthogonal-polynomial system in which a square propagates.

The first use of the factorial sequence is the Vandermonde factorization of \(H_n\). Replacing those moments by arbitrary prefix products destroys that identity. Nevertheless, once \(H_n\) is fixed, replacing the target factorial \(P=n!\) by any \(P\) divisible by \(n\) and taking \(t=P/n\) leaves the rational-isometry equivalence intact. If \(n!\mid P\), the same Smith formula applies. For example
\[
m=1+n!,\quad P=m^2-1=n!(n!+2),\quad t=P/n
\]
gives square hits for every \(n\), with all the asserted structural consequences. These controls show exactly which part is specific to factorial moments and which part cannot distinguish the target product.

### 4.5 The integral core has a different obstruction

Equation (9) alone is rational. Integral factorization requires a further argument. The continuation in §13 supplies that argument for the full Hankel matrix. The core considered in this subsection behaves differently, and the full Hankel condition does not imply the core condition.

A concrete control is \(G=I_{12}+2J\), where \(J\) is the all-one matrix. Its determinant is \(25\), and \(T=I+J/3\) satisfies \(T^2=G\). Yet \(G\) has no factorization \(XX^T\) with integral \(12\times12\) \(X\).

Here is a proof. In the metric \(G\), let \(L=\mathbb Z^{12}\), \(u=(1,\ldots,1)^T\). Its discriminant group is cyclic of order \(25\): the relations \(G(e_i-e_j)=e_i-e_j\) identify all quotient generators, and the remaining relation is \(25e_1=0\). It therefore has at most one subgroup of order five. The integral unimodular overlattice
\[
M=L+\mathbb Z(u/5)
\]
exists: \(G(u/5)=5u\), \((u/5)^TG(u/5)=12\), and its index over \(L\) is five. It is consequently the unique integral unimodular overlattice.

Under the isometry \(T\), its vectors have the form
\[
z+\left(\frac S3+k\right)u,\qquad z\in\mathbb Z^{12},\quad
S=\sum z_i,\quad k\in\mathbb Z.
\]
If \(3\mid S\), this is an integer vector whose coordinate sum \(5S+12k\) is divisible by three, and so it cannot have squared norm one. If \(3\nmid S\), every coordinate has distance at least \(1/3\) from zero, giving squared norm at least \(12/9>1\). Therefore \(M\) has no norm-one vector and is not the standard integer lattice. An integral Gram factorization would embed \(L\) in that standard lattice at index five, producing precisely such an overlattice, a contradiction.

**PRO-09-L10 (the remaining integral condition).** Let \(n\geq2\), \(t\geq0\) be integers, and \(1+nt=m^2\) with \(m\geq1\). Then
\[
I_n+tJ=XX^T\text{ for some }X\in M_n(\mathbb Z)
\quad\Longleftrightarrow\quad m\equiv1\text{ or }-1\pmod n.
\tag{13}
\]

**Proof.** Write the rows of an integral \(X\) as \(v_1,\ldots,v_n\). Their pairwise differences have squared norm two. For \(i<n\), set \(r_i=v_i-v_n\). Then
\[
r_i\cdot r_i=2,\qquad r_i\cdot r_j=1\quad(i\ne j).
\]
Each \(r_i\) is supported on two coordinates, with entries \(\pm1\). Their supports are distinct, since two vectors with the same two-coordinate support have even inner product. The supports intersect pairwise in exactly one coordinate.

A family of distinct pairwise-intersecting two-element subsets is a star or a triangle: after taking \(\{a,b\},\{a,c\}\), any member missing \(a\) must be \(\{b,c\}\), and then there are no other distinct members. A single support or two supports are already stars.

The triangle case can occur only when \(n=4\). Coordinate sign changes put its three vectors in the form
\(e_1+e_2,e_1+e_3,e_2+e_3\). Equality of the norms of \(v_n\) and \(v_n+r_i\) would require
\[
(v_n)_1+(v_n)_2=(v_n)_1+(v_n)_3
=(v_n)_2+(v_n)_3=-1,
\]
forcing three half-integer coordinates. This is impossible.

In the star case all \(n\) coordinates are used. A signed coordinate permutation puts
\(r_i=e_i-e_n\). Equality of row norms gives
\((v_n)_i=(v_n)_n-1\) for \(i<n\).
Thus the rows become \(e_i+c(1,\ldots,1)\), for a common integer \(c\), and
\[
XX^T=I_n+(2c+nc^2)J.
\]
It follows that \(m=|1+nc|\), proving necessity. Conversely, choose a sign \(\varepsilon\) for which \(\varepsilon m\equiv1\pmod n\), put \(c=(\varepsilon m-1)/n\), and take \(X=I_n+cJ\). \(\square\)

The proof of the rank-12 control above is independent of this classification; (13) also excludes it immediately, since \(5\not\equiv\pm1\pmod{12}\).

For the factorial core \(I_n+(n-1)!J\), condition (13) is an additional condition on a putative root. It is not proved here that a Brown solution satisfies it. Congruence \(m^2\equiv1\pmod{n!}\) alone does not force it: at \(n=12\),
\[
m=299622401,\qquad m\equiv5\pmod{12},\qquad
m^2-1=187418128\cdot12!.
\tag{14}
\]
Thus even a product containing every factorial prime power can have a square successor and fail this integral Gram condition. The multiplier in (14) is not one. This is the exact limitation that a future factorial-specific argument must address.

---

## 5. A fourth construction: polynomial deformation and specialization

Define
\[
Q_n(X)=\prod_{j=1}^n(X+j)+1,\qquad Q_n(0)=n!+1.
\]
Adding one is visible before specialization. Polynomial squareness and reducibility have consequences for an entire algebraic family, not merely its value at zero.

The relevant classification is classical (Westlund and Flügel, 1909; see the verified account [R5, p. 453] and the unverified original-publication leads [R6]). The following proof reconstructs the needed statement without depending on an inaccessible original.

**PRO-09-L8 (classical statement, reconstructed).** Let \(a_1,\ldots,a_r\) be distinct integers, \(r\geq1\), and
\[
F(X)=\prod_{i=1}^r(X-a_i).
\]
Then \(F-1\) is irreducible over \(\mathbb Q\). The polynomial \(F+1\) is reducible if and only if it is a polynomial square, and that occurs precisely in the following two cases:

1. \(r=2\) and the roots differ by two;
2. \(r=4\) and the roots are four consecutive integers.

In particular, \(Q_n\) is a polynomial square precisely when \(n=4\), and is irreducible at every other positive index.

**Proof.** By Gauss's lemma, a nontrivial factorization of a monic integer polynomial over \(\mathbb Q\) can be taken to have monic integer factors \(U,V\).

If \(F-1=UV\), evaluating at each \(a_i\) gives \(U(a_i)V(a_i)=-1\), hence \(U(a_i)=-V(a_i)\). The polynomial \(U+V\) has degree less than \(r\) and vanishes at all \(r\) distinct \(a_i\); it must be zero, contradicting monicity.

If \(F+1=UV\), then \(U(a_i)=V(a_i)=\pm1\). Similarly \(U-V=0\), so \(F+1=U^2\). Put \(\deg U=k\), giving \(r=2k\) and
\[
F=(U-1)(U+1).
\]
The roots of the two monic degree-\(k\) factors partition the \(a_i\). Let \(a\) be the smallest root. The factor not vanishing at \(a\) has value \(2\) or \(-2\). Its \(k\) roots are all greater than \(a\), so its absolute value at \(a\) is a product of \(k\) distinct positive integers. Therefore \(k!\leq2\), and \(k\leq2\).

For \(k=1\), the sole gap is two. For \(k=2\), the two roots of the opposite factor must be \(a+1,a+2\), since their distinct positive gaps have product two. The two monic quadratic factors differ by a constant, so their root sums agree; the remaining root is \(a+3\).

Conversely,
\[
(X-a)(X-a-2)+1=(X-a-1)^2,
\]
and
\[
z(z-1)(z-2)(z-3)+1=(z^2-3z+1)^2.
\]
These prove sufficiency. \(\square\)

For the factorial family,
\[
Q_4(X)=(X^2+5X+5)^2.
\]
But \(Q_5\) and \(Q_7\) are irreducible, even though their constant terms are \(11^2\) and \(71^2\). Thus neither polynomial squareness nor polynomial reducibility is forced by a square value at zero. Irreducibility by itself cannot exclude a Brown index.

The argument through \(k!\leq2\) works for arbitrary distinct integer factors; the use of the consecutive list enters only when specializing the classified root configurations to \(1,\ldots,n\). Reordering does not change the polynomial. Equal products need not give the same polynomial: \((1,2,3,4)\) and \((1,1,1,24)\) both have product \(24\), but only the first produces a polynomial square. The second list has repeated entries, so it is an explicit control outside the distinct-root hypothesis, verified directly.

Identity (1), used in the Burnside ring, is the same classical four-consecutive-factor identity. The two constructions have different specialization maps: evaluation at an integer versus passage from a natural point set to its action. This explains their agreement at some small indices without producing a universal lift from a Brown square.

## 6. Retaining the polynomial algebra: an exact ideal consequence

Polynomial squareness is too strong, but the polynomial can still be used to construct an algebra whose specialization has order \(m^2\).

Let \(Q\in\mathbb Z[X]\) be monic of positive degree, with \(Q(0)=m^2\) and \(m\) a positive integer. Put
\[
R=\mathbb Z[X]/(Q),\qquad x=X\bmod Q,\qquad
I=(m,x),\qquad h=Q'(0),\qquad d=\gcd(m,h).
\]
Write \(Q(X)=m^2+Xg(X)\). Then \(g(0)=h\).

**PRO-09-L9.**
\[
[R:I]=m,\qquad (x)/I^2\cong\mathbb Z/d\mathbb Z,\qquad
[R:I^2]=m^2d.
\tag{15}
\]
Moreover,
\[
I^2=(x)\iff I\text{ is invertible}\iff d=1.
\tag{16}
\]
The word invertible refers to a fractional ideal in \(R\otimes\mathbb Q\). No assumption that \(R\) is a domain, integrally closed, or a Dedekind order is needed.

**Proof.** The ring \(R\) is free over \(\mathbb Z\) with its power basis. Since \(Q(0)\ne0\), \(x\) is invertible over \(\mathbb Q\), hence is a nonzerodivisor in \(R\). Also
\[
R/(x)\cong\mathbb Z/m^2\mathbb Z,\qquad
R/I\cong\mathbb Z/m\mathbb Z.
\]
Using \(xg(x)=-m^2\),
\[
I^2=(m^2,mx,x^2)=x(g(x),m,x).
\]
Multiplication by \(x\) identifies
\[
(x)/I^2\cong R/(g(x),m,x)
\cong\mathbb Z/(h,m)\cong\mathbb Z/d\mathbb Z.
\]
This proves (15) and the equality condition in (16). Here \(d\) is the **order** of the quotient, not its module length.

If \(d=1\), then \(I^2=(x)\), and \(x^{-1}I\) is an inverse fractional ideal. Conversely suppose \(p\mid d\) is prime. The element \(u=g(x)/p\) does not belong to \(R\), because \(g\) is monic of degree \(\deg Q-1\). Yet \(ux=-m^2/p\in I\). Also \(um=(m/p)g(x)\in I\): its constant coefficient is divisible by \(m\), since \(p\mid h\), and its other terms are multiples of \(x\). Thus \(uI\subseteq I\). An invertible ideal would imply \(uR=uII^{-1}\subseteq II^{-1}=R\), forcing \(u\in R\), a contradiction. \(\square\)

For \(Q_n(X)=\prod_{j=1}^n(X+j)+1\),
\[
h_n=Q_n'(0)=\sum_{j=1}^n\frac{n!}{j}
=n!\,H_n^{\rm harm}.
\tag{17}
\]
The superscript distinguishes the harmonic number from the moment matrix used above.

The known solutions give the following exact controls.

| Input factors | Product plus one | \(m\) | \(Q'(0)\) | \(d=\gcd(m,Q'(0))\) | \(I^2=(x)\)? | \([R:I^2]\) |
|---|---:|---:|---:|---:|:---:|---:|
| \(1,2,3,4\) | 25 | 5 | 50 | 5 | no | 125 |
| \(1,2,3,4,5\) | 121 | 11 | 274 | 1 | yes | 121 |
| \(1,2,3,4,5,6,7\) | 5041 | 71 | 13068 | 1 | yes | 5041 |
| \(1,1,1,24\) | 25 | 5 | 73 | 1 | yes | 25 |
| \(1,2,2,6\) | 25 | 5 | 52 | 1 | yes | 25 |

The first and fourth rows have the same number of factors, the same product, the same matrix determinant, and the same cyclic cokernel; their ideal-square obstructions differ. This is the requested separation by a retained invariant.

At \(n=4\), \(Q_4=(X^2+5X+5)^2\), so the algebra is nonreduced. Treating it as a number field would invalidate a proof. Statement (15) remains valid precisely because its proof avoids that assumption.

### 6.1 Relation to the original matrix

The characteristic polynomial of the matrix in §3 is
\[
f_b(T)=\prod_i(T-b_i)+(-1)^r=(-1)^rQ_b(-T).
\]
This follows from the same two-permutation determinant calculation. The vectors
\[
e_r,\ A e_r,\ \ldots,\ A^{r-1}e_r
\]
form a unimodular basis: for \(k<r\), \(A^ke_r\) has entry one at position \(r-k\) and vanishes in smaller positions. In this basis \(A\) is the companion matrix of \(f_b\). Therefore its integral similarity class retains the entire multiset of factors, unlike its Smith equivalence class.

Reordering the \(b_i\) gives the same polynomial and hence integrally similar matrices. Changing the factor multiset can change the derivative obstruction even at fixed product. The experimental code uses \(f_b\); the substitution \(x=-T\) changes derivative signs but leaves every gcd and ideal index in (15) unchanged.

### 6.2 A factorial-specific obstruction to an unjustified ideal hypothesis

If \(n=p-1\) for an odd prime \(p\), Wilson's theorem gives \(p\mid n!+1\). In the field \(\mathbb F_p\),
\[
\sum_{j=1}^{p-1}j^{-1}=\sum_{j=1}^{p-1}j=0.
\]
Thus \(p\mid h_n\). If such an \(n\) is Brown, then \(p\mid m\), so \(p\mid d\), and the ideal \(I\) is noninvertible. Also \(p^2\mid(p-1)!+1\), the familiar necessary Wilson-prime condition.

This is conditional on a Brown solution at that index, not an assertion that infinitely many such solutions exist. It shows why assuming invertibility for every Brown solution is untenable; \(n=4\), \(p=5\), is already a realized counterexample.

The diagnostic scan \(1\leq n\leq200\) found
\(\gcd(n!+1,h_n)>1\) exactly at \(n=p-1\) for odd primes \(p\leq199\). The gcd was \(p\), except at \(p=5,13\), where it was \(p^2\). Two independent formulas for \(h_n\) were checked. This finite pattern is not promoted to a universal theorem or a Brown-index exclusion.

### 6.3 What additional algebraic theorem would help?

When \(n\ne4\), §5 shows that \(Q_n\) is irreducible, so \(R\) is an order in a number field. If a Brown solution also has \(d=1\), the invertible ideal \(I\) has square equal to a principal ideal. Its class is therefore killed by two in the ideal class group of invertible ideals of this order. A theorem excluding the required ideal class, or bounding generators of a principal \(I\), could supply information that the cyclic cokernel loses.

No such theorem uniform in \(n\) is proved here. Nor does an arbitrary order's class number being odd immediately settle Brocard: it would make \(I\) principal when \(d=1\), and the resulting generator equation would still need analysis. The index, unit, and conductor issues cannot be silently discarded. The derivative criterion concerns the distinguished root of the monogenic presentation; it is not an assertion that the entire number-field extension is unramified.

---

## 7. Comparison on the same tests

The constructions were selected against the same criteria: an exact occurrence of \(+1\), a consequence forced by a numerical square, retention of the factors, and a theorem capable of adding a restriction.

| Construction | Exact shift | What a square actually forces | Additional available structure | First possible failure |
|---|---|---|---|---|
| Cyclic matrix \(A(b)\) | The extra determinant permutation contributes \(1\) | Cyclic group of square order; any nonsingular bilinear self-pairing is metabolic | Smith form, dual pairing | These properties hold for every generic product \(m^2-1\); no factorial information remains |
| Shifted factorial moments \(B_n\) | A point mass gives determinant factor \(1+nt=n!+1\) | Integral square Gram factorization, hence also the rational and bilinear consequences | Smith form and integral lattices | The full Hankel tests are automatic by L11; the separate core residue condition is not forced by Hankel integrality |
| Regular action plus a point | Disjoint union with a fixed point | Only square cardinality | Actual and virtual Burnside rings; representation characters | Actual square decomposition never exists; even the virtual lift fails at the known \(n=7\) |
| Polynomial deformation \(Q_n\) | Addition of the constant polynomial \(1\) | A square value at \(X=0\) | Irreducibility and polynomial-square theorems | Square specialization does not force either a polynomial square or reducibility |
| Monogenic algebra and \(I=(m,x)\) | \(R/(x)\) has order \(m^2\) | An index-\(m\) ideal and exact obstruction quotient (15) | Invertible ideals, order class groups, local root multiplicity | Invertibility is not forced; when it holds, the class-group information has not been bounded uniformly |

Here are the common small controls.

| \(n\) | \(n!+1\) | Numerical square? | Actual equivariant set square? | Virtual Burnside / representation square? | Polynomial square \(Q_n\)? |
|---:|---:|:---:|:---:|:---:|:---:|
| 4 | 25 | yes | no | yes | yes |
| 5 | 121 | yes | no | yes | no |
| 6 | 721 | no | no | no | no |
| 7 | 5041 | yes | no | no | no |

For the three square rows, both the cyclic pairing test and the full integral moment-lattice test pass automatically. The ideal-square test instead fails at \(4\) and passes at \(5,7\). The integral core test passes at \(4,5,7\), since the respective roots are \(1\pmod n\); it has not been derived as a universal Brown consequence.

### Product and reordering screen

- **Pure product invariant:** the seed Smith form and its cyclic-metabolizer property depend only on \(P+1\).
- **Factorial moment invariant:** the matrix has factorial entries and retains their torsion, but the extra determinant factor is controlled by one scalar parameter. Replacing \(P\) by \(P=m^2-1\) in an integral mass \(t=P/n\) gives the same rational and integral full-Hankel equivalence. General moments do not satisfy the factorial Vandermonde identity.
- **Group invariant:** \(S_4\) versus \(C_{24}\) is an equal-order separating pair for square roots. For arbitrary nonunit factorizations the stronger separating pair is \(S_7\) versus \(C_{5040}\), proved in §12. The \(S_n\) proof first uses the full permutation structure in the stabilizer calculation and the partition-indexed irreducible degrees.
- **Polynomial and algebra invariants:** they retain the multiset through coefficients such as \(\sum P/b_i\). All reorderings are identical. The inputs \((1,2,3,4)\) and \((1,1,1,24)\) separate them at fixed product.
- **Integral core invariant:** it depends on both the chosen dimension and the square root modulo that dimension. The product in (14) has all factorial divisibility but fails it.

None of these observations asserts that the ordering of a commutative product should matter. The meaningful distinction is between retaining the individual factors, retaining their prefix sequence where a recurrence uses it, and retaining only their product.

---

## 8. Existing work, access record, and hostile review

### 8.1 Comparison with the pinned repository

All repository comparisons refer to the read-only observed base
**d3214ab3cca2a42008a472f947825ba8df06fa7b**.

The supplied user instructions and the repository's AGENTS.md were read. So were README.md, ai/DIGEST.md, ai/P.md, INDEX.md, claims.sql, and the four requested starting manuscripts. The additional obstacle manuscript branches/G-obstacles.md was read. The SQL dump was loaded into an in-memory SQLite database and relevant claim, source, and review rows were queried. The written proofs in the supplied branches were inspected; their Lean builds and finite searches were not rerun.

| Existing material | Observed recorded status and scope | Relation to PRO-09 |
|---|---|---|
| F1–F3, F5, branches/F-models.md | heuristic: subset-product, lattice, code, and generalized-factorial approaches | No prior theorem about the present cyclic Smith form or virtual \(S_n\) square was identified in the inspected entries |
| F4.1 | published: Takeda's Carlitz-factorial analogue in a polynomial ring over a finite field | A different factorial and a different base ring; it does not transfer to integer Brocard |
| T2.1 / T2.2, branches/T-cross-field-connections.md | formalized prescribed-coordinate Mordell equivalence / derived positive-rank consequence | Their distinction between an exact point and a weaker invariant is analogous to the distinction between square cardinality and a structural lift |
| T3.1 | formalized classification of the fixed degree-four polynomial \((q^2-1)(q^2-q)+1\) | A specific group-order polynomial; changing normalization changes its \(+1\) equation |
| V3.2, branches/V-combinatorics.md | derived eventual exponent restriction that still permits squares | Does not exclude the square exponent in Brocard |
| V3.4 / V3.10 | derived / formalized deductions with ordinary abc explicitly assumed | Not used in any PRO-09 result; no cutoff inferred |
| V2.5 / V2.6, branches/V-factorial-shifts.md | derived classifications or reductions with smallest factorial index at least two | Their hypotheses explicitly omit the shift \(1=1!\), so they do not classify Brocard |
| G1 / G10 / G21, branches/G-obstacles.md | blocked routes: fixed moduli, roots modulo a factorial, or matching valuations without fixing the multiplier | Formula (14) is a concrete control for the same multiplier issue; the tensor-square counterexample is a different failure of a proposed lift |
| P and P2.1 | conjecture for the classification; published search through \(10^9\) recorded separately | Neither the recorded range nor the larger reported searches are re-certified by this manuscript |

The claims database is used here as evidence of recorded scope, not as a substitute for checking a proof. No official claim identifier, database row, digest, shared index, or Lean registration was edited.

For the recorded historical search, the primary bibliographic record of Berndt–Galway [R11] was checked. Its reported computation was not repeated, and no new Brocard search record is claimed.

The closest external work is the sharp-character literature [R7–R9]. A character root here has off-identity values \(\{-1,1\}\) and \(\chi(1)^2-1=|G|\), placing it in precisely that setting when both values occur. The 1992 classification paper itself was inaccessible. Its title and bibliography were checked on an author's publication list; its classification is **not invoked**. The proof in §1 is supplied independently.

The polynomial result in §5 is already classical, not an originality claim. Jones–Lamarche [R5] explicitly records the Westlund–Flügel result. The factorial Hankel Smith form is also established background [R3]; the shifted formula, explicit rational factorization, and their failure as Brocard exclusions are worked out here.

### 8.2 Hypotheses and logical status

All displayed PRO-09 results use elementary algebra and number theory, finite-group character theory, the hook-length formula, and exact finite computations where specified. They use neither ordinary abc nor GRH, nor any announced result.

The repository's AGENTS.md records standing conditional research hypotheses, including ordinary abc and the December 2026 announcement. This assignment explicitly seeks an unconditional main result. None of those hypotheses enters the present deductions. An ineffective finiteness theorem has not been converted into a numerical threshold. Finiteness and classification remain separate unresolved conclusions for the original equation.

No Lean source was produced. Therefore there is no claimed Lean build, pinned-toolchain verification, or axiom audit. Internal AI cross-review is not human review or formal verification.

### 8.3 Hostile self-review

**Objection 1: the main theorem excludes a known solution.** Correct—and that is its role. It refutes the proposed lift, not \(n=7\). Reversing this interpretation would produce an invalid Brocard proof. The manuscript states the counterexample before using the classification.

**Objection 2: virtual objects might repair the actual-set obstruction.** They do repair it at \(4,5\). PRO-09-L1 explicitly includes signed Burnside classes and virtual characters, so they do not repair it at \(7\) or any \(n\geq6\).

**Objection 3: the character norm argument might assume real irreducibles.** It does not. A putative square forces the character's own values to be \(\pm1\) off the identity. Its Hermitian norm is then two for any finite group.

**Objection 4: a finite degree table cannot prove a statement for all \(n\).** The table is used only for \(7\leq n\leq23\). The corner-count argument proves the bound for every \(n\geq24\). Both methods for the finite table, their complete range, and their outputs are included.

**Objection 5: square determinant does not imply a self-dual subgroup.** That inference is never used in general. The cyclic case is proved directly; the moment case uses an explicit rational isometry and a constructed unimodular overlattice. The order-nine anisotropic pairing is an explicit counterexample to the unrestricted assertion.

**Objection 6: a rational Gram factorization might be mistaken for an integral one.** PRO-09-L11 now proves full Hankel integrality by a separate denominator-controlled construction. PRO-09-L10 classifies the core \(I+tJ\). An integral core factorization yields an integral Hankel factorization, but the converse is false: \(n=12,t=2\) and the infinite factorial-divisible family in §13 are explicit counterexamples. The nonunimodular matrix \(C\) is exactly why the two questions differ.

**Objection 7: irreducibility should prevent a square constant term.** The actual \(Q_5,Q_7\) counterexamples disprove that implication. The polynomial theorem is a theorem about the whole polynomial.

**Objection 8: the ideal argument might incorrectly use Dedekind factorization.** It uses only a monic quotient ring and the nonzerodivisor \(x\). It expressly includes the nonreduced \(n=4\) algebra. No class-group argument is applied until invertibility and the relevant order have been specified.

**Objection 9: the computation may silently share one algorithm twice.** The essential degree certificate uses a hook product and a branching recursion. Determinants use fraction-free elimination and different independent algorithms. Smith checks by all minors are distinguished from formula comparisons. The exact ranges where only one numerical Smith algorithm was run are identified below.

**Objection 10: the apparent main result may already be known.** The sharp-character literature is directly relevant, and the polynomial theorem is classical. No priority claim is made. The contribution sought here is an auditable diagnosis for this research task, with exact counterexamples and clearly scoped constructions.

Three independent AI subtasks reviewed the matrix/algebra, moment/lattice, and symmetry constructions. Cross-review found no mathematical gap in the supplied proofs; it corrected the wording “module length” to “order” in (15) and retained the distinction between the core lattice and the Hankel lattice. These checks do not promote the deductions to an official project status.

### 8.4 The strongest objection left and the next lemma

The strongest objection is that **no invariant developed here both follows from every Brown solution and excludes every sufficiently large factorial index**. Some stronger structures fail at known solutions; the structures actually forced by a square can be automatic or admit generic square controls.

A precise next lemma to test is:

> **PRO-09-N1, unproved candidate.** For every \(n\geq8\) and every positive integer \(m\) with \(m^2=n!+1\), must \(m\equiv1\) or \(-1\pmod n\)?

By PRO-09-L10, this is equivalent to asking whether every such Brown solution has an integral Gram factorization of the core \(I_n+(n-1)!J\). It passes \(n=4,5,7\) as controls, but no proof is supplied, and (14) shows that factorial divisibility of \(m^2-1\) alone cannot prove it. Even a proof of PRO-09-N1 would be a restriction, not a classification: the surviving sign cases would still need exclusion.

The candidate is already automatic when \(n\) is an odd prime power, twice an odd prime power, or a power of two. For an odd prime power, \(\gcd(m-1,m+1)\mid2\) puts that entire prime power into one factor; in the twice-odd case the parity of \(m\) gives the same conclusion modulo \(n\). For \(n=2^a\geq4\), the exact identity \(v_2(n!)=n-1\geq a+1\), together with the fact that one of \(m-1,m+1\) has 2-adic valuation one, forces the other to be divisible by \(2^a\). The unproved content therefore concerns compatibility of signs across different prime-power components. The control at \(n=12\) is chosen to expose precisely that issue.

A separate algebraic next test is to study the order class of \(I=(m,x)\) when \(d=1\), keeping the exact derivative obstruction and the possibility \(d>1\). In particular, a proof must cover the possible prime-boundary indices of §6.2 rather than assuming them away. Neither proposed next step is counted as a result.

### 8.5 Initial delivery and environment record

- Assignment: **PRO-09**.
- Model label actually exposed in this session: **ChatGPT, GPT-6 Astra Pro**. An exact machine-readable API model identifier was not exposed; none was guessed.
- Intended branch: **research/pro-09-exact-structures**.
- Intended tracked path: **docs/research/2026-12-12-pro-09-exact-structures.md**.
- Initial delivery mode: manuscript file. At that stage, the launching request included an authorization sentence as a quoted template but did not issue that authorization; no remote write was attempted. The later owner authorization and Git delivery are recorded in §11.
- Initial repository access: read-only GitHub connector reads succeeded for the listed files and live main metadata.
- Requested base: **d3214ab3cca2a42008a472f947825ba8df06fa7b**.
- Observed live main tip: **d3214ab3cca2a42008a472f947825ba8df06fa7b**. Equality verifies the requested ancestry trivially at the observation.
- Local checkout: absent. Read-only source snapshots were used for inspection.
- Referenced owner workspace files at ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md were absent in this execution environment. The supplied user instructions and the accessible repository instructions were followed within this scope.
- Project checker, python3 -I scripts/check.py: **not run**, because a complete checkout with its supporting project files was not available.
- Owner workspace checker, python3 tools/check.py: **not run**, owner workspace absent.
- Lean build and axiom audit: **not run**; no Lean verification claimed.
- At the initial delivery, commit, remote branch creation, and push were **none**. This historical status is superseded by the verified checkpoint and authorized continuation in §11.
- Arithmetic environment: Python **3.12.16**, SymPy **1.14.0**, already installed. No software was installed.
- Initial manuscript check: all five original embedded Python programs were extracted into a fresh temporary directory and executed. Every program returned exit status **0**, produced no standard-error output, and reproduced its recorded standard output exactly. The extracted code also matched the separately run source files byte for byte.
- Research/check date: **12 December 2026**.

The only intended deliverable is this Markdown manuscript. Its embedded scripts reproduce all reported experiments; intermediate source snapshots and temporary scripts are not proposed repository changes.

---

## 9. Reproducible experiments

Every numerical decision below uses integers or exact rationals. A finite result is called cross-checked only where two independent methods are specified. The small Brown lists are controls, not new search records.

Copy each fenced Python block into the filename named above it, in an otherwise arbitrary working directory. Run the exact command given below each filename. The scripts do not need repository access. The original symmetry and integral-core scripts use only the Python standard library. The matrix, moment, and polynomial scripts additionally use SymPy 1.14.0. Among the continuation programs in §16, the derivative program uses only the standard library and the other three use SymPy. All dependencies were already present; none was installed.

Before copying the first two scripts, create their directories:

```bash
mkdir -p pro09_symmetry pro09_matrix
```

### 9.1 Symmetry and irreducible degrees

**Input and independence.** Every partition of \(n\), \(1\leq n\leq23\), is checked by hook products and independently by tableau branching. Integer square roots are compared with an independent binary search. At \(n=4,5,6,7\), all permutations are enumerated and their fixed points and two-subsets counted directly; this is compared with cycle partitions and the independent conjugacy-class size formula. The positive finite-\(G\)-set controls use \(2\leq q\leq8\), \(0\leq a\leq3\).

**Actual command:** python3 pro09_symmetry/check_symmetry.py


**Complete code:**

```python
#!/usr/bin/env python3
"""Exact PRO-09 symmetry checks; Python 3 standard library only."""

from functools import lru_cache
from itertools import permutations
from math import factorial, isqrt


@lru_cache(None)
def partitions(n, top=None):
    if n == 0:
        return ((),)
    if top is None:
        top = n
    return tuple(
        (a,) + tail for a in range(min(n, top), 0, -1) for tail in partitions(n - a, a)
    )


def hook_degree(lam):
    hooks = 1
    for i, row in enumerate(lam):
        for j in range(row):
            hooks *= row - j + sum(other > j for other in lam[i + 1 :])
    numerator = factorial(sum(lam))
    assert numerator % hooks == 0
    return numerator // hooks


@lru_cache(None)
def branching_degree(lam):
    if not lam:
        return 1
    total = 0
    for i, row in enumerate(lam):
        if i + 1 == len(lam) or row > lam[i + 1]:
            pred = lam[:i] + (row - 1,) + lam[i + 1 :]
            pred = tuple(a for a in pred if a)
            total += branching_degree(pred)
    return total


def binary_sqrt(x):
    lo, hi = 0, x + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


def cycle_types_from_permutation(p):
    seen = set()
    lengths = []
    for i in range(len(p)):
        if i in seen:
            continue
        j, k = i, 0
        while j not in seen:
            seen.add(j)
            k += 1
            j = p[j]
        lengths.append(k)
    return tuple(sorted(lengths, reverse=True))


def class_size(lam):
    counts = {}
    for a in lam:
        counts[a] = counts.get(a, 0) + 1
    denominator = 1
    for a, count in counts.items():
        denominator *= a**count * factorial(count)
    return factorial(sum(lam)) // denominator


print("n p(n) max_degree strict_4M2_lt_factorial square_root_or_dash")
for n in range(1, 24):
    vals = []
    for lam in partitions(n):
        h = hook_degree(lam)
        b = branching_degree(lam)
        assert h == b, (n, lam, h, b)
        vals.append(h)
    assert sum(d * d for d in vals) == factorial(n)
    maximum = max(vals)
    r1, r2 = isqrt(factorial(n) + 1), binary_sqrt(factorial(n) + 1)
    assert r1 == r2
    square = str(r1) if r1 * r1 == factorial(n) + 1 else "-"
    print(n, len(vals), maximum, 4 * maximum * maximum < factorial(n), square)

print("S7_degree_multiset", sorted(hook_degree(lam) for lam in partitions(7)))

# First character check: enumerate every permutation and directly count
# its fixed points, its fixed two-subsets, and fixed points of its square.
for n in (4, 5, 6, 7):
    failures = 0
    char_by_class = {}
    class_counts = {}
    for p in permutations(range(n)):
        fixed = sum(p[i] == i for i in range(n))
        fixed_pairs = sum(
            {p[i], p[j]} == {i, j} for i in range(n) for j in range(i + 1, n)
        )
        fixed_square = sum(p[p[i]] == i for i in range(n))
        standard = fixed - 1
        exterior = (standard * standard - (fixed_square - 1)) // 2
        char = (fixed_pairs - fixed) + exterior
        assert char == fixed * fixed - 3 * fixed + 1
        target = 1 + (factorial(n) if p == tuple(range(n)) else 0)
        if char * char != target:
            failures += 1
        typ = cycle_types_from_permutation(p)
        assert typ not in char_by_class or char_by_class[typ] == char
        char_by_class[typ] = char
        class_counts[typ] = class_counts.get(typ, 0) + 1
    # Second character check: enumerate cycle partitions, use the independent
    # conjugacy-class size formula, and compare the entire class table.
    failures_by_classes = 0
    for typ in partitions(n):
        f = typ.count(1)
        chi = f * f - 3 * f + 1
        target = 1 + (factorial(n) if typ == (1,) * n else 0)
        assert char_by_class[typ] == chi
        assert class_counts[typ] == class_size(typ)
        if chi * chi != target:
            failures_by_classes += class_size(typ)
    assert failures == failures_by_classes
    print(
        "Wn_character",
        n,
        "degree",
        n * n - 3 * n + 1,
        "tensor_square_failures",
        failures,
        "out_of",
        factorial(n),
    )
    if n in (4, 5):
        print(
            "class_character_table",
            [(typ, class_counts[typ], char_by_class[typ]) for typ in partitions(n)],
        )

# Positive controls for the finite-G-set theorem: X_c=one point+c free orbits
# is a Cartesian square precisely when c=2a+q*a*a. Check several cyclic groups
# by an explicit construction of the diagonal product and its stabilizers.
for q in range(2, 9):
    for a in range(4):
        Y = [(-1, 0)] + [(orbit, x) for orbit in range(a) for x in range(q)]

        def action(g, y):
            orbit, x = y
            return y if orbit == -1 else (orbit, (x + g) % q)

        fixed_pairs = 0
        remaining = set((y, z) for y in Y for z in Y)
        orbit_count = 0
        while remaining:
            y, z = next(iter(remaining))
            orbit = {(action(g, y), action(g, z)) for g in range(q)}
            remaining.difference_update(orbit)
            if len(orbit) == 1:
                fixed_pairs += 1
            else:
                assert len(orbit) == q
                orbit_count += 1
        assert fixed_pairs == 1
        assert orbit_count == 2 * a + q * a * a
print("G_set_controls q=2..8 a=0..3 PASS")
```

**Observed output (exit status 0):**

```text
n p(n) max_degree strict_4M2_lt_factorial square_root_or_dash
1 1 1 False -
2 2 1 False -
3 3 2 False -
4 5 3 False 5
5 7 6 False 11
6 11 16 False -
7 15 35 True 71
8 22 90 True -
9 30 216 True -
10 42 768 True -
11 56 2310 True -
12 77 7700 True -
13 101 21450 True -
14 135 69498 True -
15 176 292864 True -
16 231 1153152 True -
17 297 4873050 True -
18 385 16336320 True -
19 490 64664600 True -
20 627 249420600 True -
21 792 1118939184 True -
22 1002 5462865408 True -
23 1255 28542158568 True -
S7_degree_multiset [1, 1, 6, 6, 14, 14, 14, 14, 15, 15, 20, 21, 21, 35, 35]
Wn_character 4 degree 5 tensor_square_failures 0 out_of 24
class_character_table [((4,), 6, 1), ((3, 1), 8, -1), ((2, 2), 3, 1), ((2, 1, 1), 6, -1), ((1, 1, 1, 1), 1, 5)]
Wn_character 5 degree 11 tensor_square_failures 0 out_of 120
class_character_table [((5,), 24, 1), ((4, 1), 30, -1), ((3, 2), 20, 1), ((3, 1, 1), 20, -1), ((2, 2, 1), 15, -1), ((2, 1, 1, 1), 10, 1), ((1, 1, 1, 1, 1), 1, 11)]
Wn_character 6 degree 19 tensor_square_failures 16 out_of 720
Wn_character 7 degree 29 tensor_square_failures 92 out_of 5040
G_set_controls q=2..8 a=0..3 PASS
```




### 9.2 Matrix presentations and ideal-square indices

**Input and independence.** Factorial matrices for 3 <= n <= 12, four equal-product or reordered controls, generic products (1,m-1,m+1) for 2 <= m <= 30, and all 750 tuples of length three or four with entries 1,...,5. The 160 square tuples in the latter collection undergo the ideal-index test; this is not a claim that the full matrix routine was run for all 750 tuples. Determinants use a standalone Bareiss routine versus SymPy Berkowitz. Smith forms are checked against the independently evaluated unit-minor/determinant certificate. The ideal index is computed from a Hermite basis of the full ideal-generator matrix and compared with the separately proved gcd formula. The characteristic polynomial and companion similarity are verified by exact matrix equalities. The anisotropic pairing control checks all nine vectors over the field of three elements.

The derivative in this script belongs to f_b(T), so the signs differ from Q_b'(0) at even length. Section 6.1 proves that the ideal indices and gcds agree.

**Actual command:** python3 pro09_matrix/matrix_experiments.py

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact PRO-09 checks; Python 3.12.16, SymPy 1.14.0; no floating point."""

from itertools import product
from math import factorial, gcd, isqrt, prod
import platform
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form, hermite_normal_form

T = sp.Symbol("T")


def presentation(b):
    r = len(b)
    assert r >= 3
    A = sp.diag(*b)
    for i in range(r - 1):
        A[i, i + 1] = 1
    A[r - 1, 0] = (-1) ** (r - 1)
    return A


def poly_product(b):
    # Coefficients in ascending order, computed independently of matrices.
    coeff = [1]
    for x in b:
        out = [0] * (len(coeff) + 1)
        for j, a in enumerate(coeff):
            out[j] -= x * a
            out[j + 1] += a
        coeff = out
    coeff[0] += (-1) ** len(b)
    return coeff


def companion(coeff):
    r = len(coeff) - 1
    C = sp.zeros(r)
    for j in range(r - 1):
        C[j + 1, j] = 1
    for i in range(r):
        C[i, r - 1] = -coeff[i]
    return C


def bareiss(M):
    # Fraction-free determinant independent of SymPy's Berkowitz algorithm.
    B = [list(map(int, row)) for row in M.tolist()]
    r = len(B)
    if r == 0:
        return 1
    denom = sign = 1
    for k in range(r - 1):
        if B[k][k] == 0:
            j = next((j for j in range(k + 1, r) if B[j][k]), None)
            if j is None:
                return 0
            B[k], B[j] = B[j], B[k]
            sign = -sign
        pivot = B[k][k]
        for i in range(k + 1, r):
            for j in range(k + 1, r):
                z = B[i][j] * pivot - B[i][k] * B[k][j]
                assert z % denom == 0
                B[i][j] = z // denom
        for i in range(k + 1, r):
            B[i][k] = 0
        denom = pivot
    return sign * B[-1][-1]


def check_matrix(b):
    r = len(b)
    A = presentation(b)
    N = prod(b) + 1
    assert bareiss(A) == N == int(A.det(method="berkowitz"))
    assert bareiss(A[: r - 1, 1:r]) == 1
    S = smith_normal_form(A, domain=sp.ZZ)
    diag = tuple(abs(int(S[i, i])) for i in range(r))
    assert diag == (1,) * (r - 1) + (N,)
    coeff = poly_product(b)
    assert list(reversed(A.charpoly(T).all_coeffs())) == coeff
    v = sp.eye(r)[:, r - 1]
    cyclic = [v]
    for _ in range(r - 1):
        v = A * v
        cyclic.append(v)
    B = sp.Matrix.hstack(*cyclic)
    assert abs(bareiss(B)) == 1
    assert A * B == B * companion(coeff)
    return N, coeff


def check_ideal(b):
    N = prod(b) + 1
    m = isqrt(N)
    if m * m != N:
        return None
    coeff = poly_product(b)
    r = len(b)
    C = companion(coeff)
    I = sp.eye(r)
    # All R-module generators of I^2=(m^2,mt,t^2) in the power basis.
    generators = sp.Matrix.hstack(m * m * I, m * C, C * C)
    H = hermite_normal_form(generators)
    actual_index = abs(bareiss(H))
    d = gcd(m, coeff[1])
    assert actual_index == m * m * d
    assert int(abs(H.det(method="berkowitz"))) == actual_index
    return m, coeff[1], d, actual_index


print("Python", platform.python_version(), "SymPy", sp.__version__)
print("factorial rows: n N square (m,fprime0,d,index_I2)")
for n in range(3, 13):
    b = tuple(range(1, n + 1))
    N, coeff = check_matrix(b)
    assert poly_product(tuple(reversed(b))) == coeff
    row = check_ideal(b)
    print(n, N, row is not None, row)
print("same-product controls: b N (m,fprime0,d,index_I2)")
for b in [(1, 2, 3, 4), (4, 3, 2, 1), (1, 1, 1, 24), (1, 2, 2, 6)]:
    N, _ = check_matrix(b)
    print(b, N, check_ideal(b))
count = squares = 0
for r in (3, 4):
    for b in product(range(1, 6), repeat=r):
        count += 1
        coeff = poly_product(b)
        N = prod(b) + 1
        assert coeff[0] == (-1) ** r * N
        if check_ideal(b) is not None:
            squares += 1
print("bounded product ideal controls:", count, "tuples;", squares, "square cases")
for m in range(2, 31):
    b = (1, m - 1, m + 1)
    N, _ = check_matrix(b)
    answer = check_ideal(b)
    assert N == m * m and answer[2] == 1
print("generic (1,m-1,m+1): all m=2..30 passed, d=1")
# Counterexample to square order implying an isotropic subgroup.
nonzero_isotropic = [
    (a, b)
    for a, b in product(range(3), repeat=2)
    if (a, b) != (0, 0) and (a * a + b * b) % 3 == 0
]
assert nonzero_isotropic == []
print("diag(1,1)/3 on (Z/3)^2: nonzero isotropic vectors =", nonzero_isotropic)
print("ALL ASSERTIONS PASSED")
```

**Observed output (exit status 0):**

```text
Python 3.12.16 SymPy 1.14.0
factorial rows: n N square (m,fprime0,d,index_I2)
3 7 False None
4 25 True (5, -50, 5, 125)
5 121 True (11, 274, 1, 121)
6 721 False None
7 5041 True (71, 13068, 1, 5041)
8 40321 False None
9 362881 False None
10 3628801 False None
11 39916801 False None
12 479001601 False None
same-product controls: b N (m,fprime0,d,index_I2)
(1, 2, 3, 4) 25 (5, -50, 5, 125)
(4, 3, 2, 1) 25 (5, -50, 5, 125)
(1, 1, 1, 24) 25 (5, -73, 1, 25)
(1, 2, 2, 6) 25 (5, -52, 1, 25)
bounded product ideal controls: 750 tuples; 160 square cases
generic (1,m-1,m+1): all m=2..30 passed, d=1
diag(1,1)/3 on (Z/3)^2: nonzero isotropic vectors = []
ALL ASSERTIONS PASSED
```

### 9.3 Shifted factorial moments

**Input and independence.** For 1 <= n <= 12, determinant calculations use a standalone fraction-free Bareiss algorithm and a separate rational Gaussian elimination. Square decisions use integer square roots and prime-exponent parity. For 1 <= n <= 7, Smith forms are independently checked by the gcds of every minor, not only by comparison with the closed formula. For 8 <= n <= 12, only the SymPy Smith calculation and comparison with the proved formula were run; those rows are not described as an independent computational Smith cross-check. The rational Gram factors at n=4,5,7 are checked by exact multiplication.

The previous-determinant values have direct strict integer-square brackets. Equal-product and reordering controls use n=4,5,6,7. The generic square family m=1+n!, P=m^2-1 is checked for 3 <= n <= 10; these are not factorial solutions.

**Actual command:** python3 pro09_moments.py

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact checks for PRO-09 shifted factorial-moment constructions.

Run with: python3 pro09_moments.py
Requires the already available SymPy; tested with Python 3.12.16/SymPy 1.14.0.
No floating point calculations are used.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def bareiss(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    previous, sign = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((r for r in range(k + 1, n) if a[r][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def fraction_determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    d = Fraction(1)
    for k in range(len(a)):
        pivot_row = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            d = -d
        pivot = a[k][k]
        d *= pivot
        for i in range(k + 1, len(a)):
            multiplier = a[i][k] / pivot
            for j in range(k + 1, len(a)):
                a[i][j] -= multiplier * a[k][j]
            a[i][k] = 0
    assert d.denominator == 1
    return d.numerator


def matrix(n, t):
    return [
        [factorial(i + j) + (t if i == j == 0 else 0) for j in range(n)]
        for i in range(n)
    ]


def smith_from_all_minors(a):
    n, previous, answer = len(a), 1, []
    for k in range(1, n + 1):
        divisor = 0
        subsets = list(combinations(range(n), k))
        for rows in subsets:
            for columns in subsets:
                minor = [[a[i][j] for j in columns] for i in rows]
                divisor = gcd(divisor, abs(bareiss(minor)))
        assert divisor % previous == 0
        answer.append(divisor // previous)
        previous = divisor
    return answer


def is_square_by_factorization(x):
    return all(exponent % 2 == 0 for exponent in sp.factorint(x).values())


def expected_smith(n, t):
    return [factorial(i) ** 2 for i in range(n - 1)] + [
        factorial(n - 1) ** 2 * (1 + n * t)
    ]


known = []
for n in range(1, 13):
    t, N = factorial(n - 1), factorial(n) + 1
    b = matrix(n, t)
    determinant = bareiss(b)
    assert determinant == fraction_determinant(b)
    assert determinant == prod(factorial(i) ** 2 for i in range(n)) * N
    square = isqrt(N) ** 2 == N
    assert square == is_square_by_factorization(N)
    if square:
        known.append(n)
        C = sp.Matrix(n, n, lambda i, j: factorial(i) * (comb(i, j) if j <= i else 0))
        s = sp.Matrix([(-1) ** i for i in range(n)])
        T = sp.eye(n) + sp.Rational(isqrt(N) - 1, n) * s * s.T
        X = C * T
        assert X * X.T == sp.Matrix(b)
    S = smith_normal_form(sp.Matrix(b), domain=sp.ZZ)
    smith = [abs(int(S[i, i])) for i in range(n)]
    assert smith == expected_smith(n, t)
    if n <= 7:
        assert smith == smith_from_all_minors(b)
    print(
        f"n={n:2d} N={N:9d} square={str(square):5s} "
        f"det_methods=agree smith_minor_check={n <= 7}"
    )

assert known == [4, 5, 7]
print("square_indices_1_to_12 =", known)

# Neighboring determinant factors for the same measure t, not varying t.
for n in known:
    t = factorial(n - 1)
    previous = 1 + (n - 1) * t
    lower = isqrt(previous)
    assert lower**2 < previous < (lower + 1) ** 2
    print(
        "neighbor",
        n,
        "mass",
        t,
        "previous_factor",
        previous,
        "between",
        lower**2,
        (lower + 1) ** 2,
    )

# A reordered input and an unrelated equal-product input give identical models.
for n in (4, 5, 6, 7):
    original = list(range(1, n + 1))
    reverse = original[::-1]
    generic_same_product = [1] * (n - 1) + [factorial(n)]
    models = [
        matrix(n, prod(b) // n) for b in (original, reverse, generic_same_product)
    ]
    assert models[0] == models[1] == models[2]
print("reordering/equal_product_controls n=4,5,6,7: identical")

# Infinite-family pattern: m=1+n!, P=m^2-1, mass=P/n.
# For each listed n this is a nonfactorial product with a square shifted factor.
for n in range(3, 11):
    m = 1 + factorial(n)
    P = m * m - 1
    assert P % n == 0
    t = P // n
    assert t % factorial(n - 1) == 0
    b = matrix(n, t)
    d = bareiss(b)
    assert d == fraction_determinant(b)
    assert isqrt(d) ** 2 == d
    S = smith_normal_form(sp.Matrix(b), domain=sp.ZZ)
    assert [abs(int(S[i, i])) for i in range(n)] == expected_smith(n, t)
print("generic_square_controls n=3..10: all passed")
print("generic_n6: m=721 product=519840 mass=86640")
```

**Observed output (exit status 0):**

```text
n= 1 N=        2 square=False det_methods=agree smith_minor_check=True
n= 2 N=        3 square=False det_methods=agree smith_minor_check=True
n= 3 N=        7 square=False det_methods=agree smith_minor_check=True
n= 4 N=       25 square=True  det_methods=agree smith_minor_check=True
n= 5 N=      121 square=True  det_methods=agree smith_minor_check=True
n= 6 N=      721 square=False det_methods=agree smith_minor_check=True
n= 7 N=     5041 square=True  det_methods=agree smith_minor_check=True
n= 8 N=    40321 square=False det_methods=agree smith_minor_check=False
n= 9 N=   362881 square=False det_methods=agree smith_minor_check=False
n=10 N=  3628801 square=False det_methods=agree smith_minor_check=False
n=11 N= 39916801 square=False det_methods=agree smith_minor_check=False
n=12 N=479001601 square=False det_methods=agree smith_minor_check=False
square_indices_1_to_12 = [4, 5, 7]
neighbor 4 mass 6 previous_factor 19 between 16 25
neighbor 5 mass 24 previous_factor 97 between 81 100
neighbor 7 mass 720 previous_factor 4321 between 4225 4356
reordering/equal_product_controls n=4,5,6,7: identical
generic_square_controls n=3..10: all passed
generic_n6: m=721 product=519840 mass=86640
```

### 9.4 Polynomial specialization and the derivative diagnostic

**Input and independence.** All 511 nonempty subsets of {-4,-3,...,4} are tested. Polynomial squareness is decided both by exact factorization and by independent triangular reconstruction of a monic square root followed by polynomial multiplication. Reordering is checked for every subset. Irreducibility is additionally checked by SymPy; the all-index irreducibility conclusion comes from the proof in section 5, not from this finite test. The factorial specialization controls use 1 <= n <= 12; the generic products (1,t-1,t+1) use 3 <= t <= 20. The integer-square column here is redundant with the independent moment and symmetry square checks over the displayed range.

The derivative diagnostic covers 1 <= n <= 200. It compares h_n = n h_(n-1) + (n-1)! with the direct sum of n!/j, using independent factorial construction and gcd implementations. Its output is a finite pattern, not a conjectural or proved uniform classification of the gcd.

**Actual command:** python3 pro09_polynomials.py

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact polynomial-specialization controls for PRO-09; SymPy 1.14.0."""

from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, isqrt, prod
import sympy as sp

X = sp.Symbol("X")


def polynomial(roots):
    return sp.Poly(prod(X - a for a in roots) + 1, X, domain=sp.QQ)


def square_by_factorization(f):
    coefficient, factors = sp.factor_list(f)
    assert coefficient == 1
    return all(exponent % 2 == 0 for _, exponent in factors)


def square_by_coefficients(f):
    # Independent triangular reconstruction of the monic square root.
    degree = f.degree()
    if degree % 2:
        return False
    k = degree // 2
    target = [Fraction(int(f.nth(i).p), int(f.nth(i).q)) for i in range(degree + 1)]
    root = [Fraction(0)] * (k + 1)
    root[k] = Fraction(1)
    for j in range(k - 1, -1, -1):
        known = sum(
            root[a] * root[k + j - a] for a in range(j + 1, k) if 0 <= k + j - a <= k
        )
        root[j] = (target[k + j] - known) / 2
    square = [
        sum(root[a] * root[d - a] for a in range(k + 1) if 0 <= d - a <= k)
        for d in range(2 * k + 1)
    ]
    return square == target


def classification(roots):
    a = tuple(sorted(roots))
    return (len(a) == 2 and a[1] - a[0] == 2) or (
        len(a) == 4 and a == tuple(range(a[0], a[0] + 4))
    )


exceptions = []
checked = 0
for r in range(1, 10):
    for roots in combinations(range(-4, 5), r):
        f = polynomial(roots)
        a = square_by_factorization(f)
        b = square_by_coefficients(f)
        assert a == b == classification(roots)
        assert (not f.is_irreducible) == a
        assert polynomial(roots[::-1]) == f
        checked += 1
        if a:
            exceptions.append(roots)
print("distinct_root_subsets_checked", checked)
print("square_exceptions", exceptions)

print("n constant integer_square polynomial_square")
for n in range(1, 13):
    f = polynomial(tuple(-i for i in range(1, n + 1)))
    N = factorial(n) + 1
    assert f.nth(0) == N
    a, b = square_by_factorization(f), square_by_coefficients(f)
    assert a == b == (n == 4)
    print(n, N, isqrt(N) ** 2 == N, a)

for roots in [(-1, -2, -3, -4), (-1, -1, -1, -24), (-2, -3, -4), (-2, -4)]:
    f = polynomial(roots)
    a, b = square_by_factorization(f), square_by_coefficients(f)
    assert a == b
    print("control", roots, "constant", f.nth(0), "polynomial_square", a)

# Generic square values at zero need not lift to polynomial squares.
for t in range(3, 21):
    f = polynomial((-1, -(t - 1), -(t + 1)))
    assert f.nth(0) == t * t
    assert not square_by_coefficients(f)
    assert not square_by_factorization(f)
print("generic_products t=3..20: square_values, no_polynomial_squares")

# A derivative diagnostic, not a proposed Brown-index exclusion.
hits = []
F, h = 1, 0
for n in range(1, 201):
    h, F = n * h + F, n * F
    independent = sum(factorial(n) // j for j in range(1, n + 1))
    assert h == independent
    g = gcd(F + 1, h)
    assert g == sp.gcd(factorial(n) + 1, independent)
    if g > 1:
        hits.append((n, g))
expected = [
    (p - 1, p * p if p in (5, 13) else p)
    for p in range(3, 201)
    if all(p % d for d in range(2, isqrt(p) + 1))
]
assert hits == expected
print("derivative_gcd_scan n=1..200: exactly n=p-1 for odd primes p<=199;")
print("gcd=p, except p=5,13 where gcd=p^2")
```

**Observed output (exit status 0):**

```text
distinct_root_subsets_checked 511
square_exceptions [(-4, -2), (-3, -1), (-2, 0), (-1, 1), (0, 2), (1, 3), (2, 4), (-4, -3, -2, -1), (-3, -2, -1, 0), (-2, -1, 0, 1), (-1, 0, 1, 2), (0, 1, 2, 3), (1, 2, 3, 4)]
n constant integer_square polynomial_square
1 2 False False
2 3 False False
3 7 False False
4 25 True True
5 121 True False
6 721 False False
7 5041 True False
8 40321 False False
9 362881 False False
10 3628801 False False
11 39916801 False False
12 479001601 False False
control (-1, -2, -3, -4) constant 25 polynomial_square True
control (-1, -1, -1, -24) constant 25 polynomial_square False
control (-2, -3, -4) constant 25 polynomial_square False
control (-2, -4) constant 9 polynomial_square True
generic_products t=3..20: square_values, no_polynomial_squares
derivative_gcd_scan n=1..200: exactly n=p-1 for odd primes p<=199;
gcd=p, except p=5,13 where gcd=p^2
```

### 9.5 Integral Gram matrices: exhaustive small controls

**Input and independence.** For n=2,3,4 and t=0,...,6, the search enumerates every possible integer row of squared norm t+1 and searches for n rows with all off-diagonal inner products t. The coordinate bound is complete because any such coordinate has absolute value at most floor(sqrt(t+1)). This search does not use the residue criterion to prune candidates. Its result is then compared with the independent square-and-congruence criterion of PRO-09-L10.

The two larger matrices and the factorial-divisible control are exact checks of the proved criterion and displayed arithmetic; they were not subjected to a brute-force Gram search. Their nonexistence conclusion follows from PRO-09-L10, not from an unreported search.

**Actual command:** python3 pro09_integral_gram.py

**Complete code:**

```python
#!/usr/bin/env python3
"""Exhaustive exact small Gram-factorization checks; no external dependencies.

Run: python3 pro09_integral_gram.py
The brute force enumerates every possible integral row vector of the required
norm and searches the complete finite compatibility graph for an n-clique.
It does not use the theorem or the determinant criterion to prune the search.
"""

from itertools import product
from math import factorial, isqrt


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def brute_gram(n, t):
    radius = isqrt(t + 1)
    rows = [
        v for v in product(range(-radius, radius + 1), repeat=n) if dot(v, v) == t + 1
    ]
    adjacent = [set() for _ in rows]
    for i, u in enumerate(rows):
        for j in range(i + 1, len(rows)):
            if dot(u, rows[j]) == t:
                adjacent[i].add(j)
                adjacent[j].add(i)

    def search(chosen, candidates):
        if len(chosen) == n:
            return chosen
        if len(chosen) + len(candidates) < n:
            return None
        while candidates:
            i = min(candidates)
            candidates.remove(i)
            result = search(chosen + [i], candidates & adjacent[i])
            if result is not None:
                return result
            if len(chosen) + len(candidates) < n:
                return None
        return None

    indices = search([], set(range(len(rows))))
    if indices is None:
        return False, len(rows)
    witness = [rows[i] for i in indices]
    assert all(
        dot(witness[i], witness[j]) == t + (i == j) for i in range(n) for j in range(n)
    )
    return True, len(rows)


def arithmetic_criterion(n, t):
    N = 1 + n * t
    m = isqrt(N)
    return m * m == N and m % n in (1, n - 1)


count = successes = 0
max_rows = 0
for n in range(2, 5):
    positive = []
    for t in range(7):
        found, row_count = brute_gram(n, t)
        max_rows = max(max_rows, row_count)
        expected = arithmetic_criterion(n, t)
        assert found == expected, (n, t, found, expected)
        count += 1
        successes += found
        if found:
            positive.append(t)
    print(f"n={n} t=0..6: brute_force=criterion; positive_t={positive}")
print(
    f"PASS cases={count} positive={successes} negative={count - successes} "
    f"max_row_candidates={max_rows}"
)

# These three larger controls are proved-criterion checks, not brute-force runs.
for n, t, m in ((8, 1, 3), (12, 2, 5)):
    assert 1 + n * t == m * m
    assert not arithmetic_criterion(n, t)
    print(f"criterion_control n={n} t={t} m={m} m_mod_n={m % n}: no_integral_Gram")

n, m = 12, 299622401
P = m * m - 1
assert P % factorial(n) == 0
k = P // factorial(n)
assert k == 187418128
t = P // n
assert t % factorial(n - 1) == 0
assert not arithmetic_criterion(n, t)
print(f"factorial_divisible_control n={n} m={m} m_mod_n={m % n}")
print(f"product={P}; multiplier_of_12_factorial={k}; mass={t}")
print(
    "criterion: square determinant, full factorial divisibility, "
    "no integral Gram factorization"
)
```

**Observed output (exit status 0):**

```text
n=2 t=0..6: brute_force=criterion; positive_t=[0, 4]
n=3 t=0..6: brute_force=criterion; positive_t=[0, 1, 5]
n=4 t=0..6: brute_force=criterion; positive_t=[0, 2, 6]
PASS cases=21 positive=8 negative=13 max_row_candidates=96
criterion_control n=8 t=1 m=3 m_mod_n=3: no_integral_Gram
criterion_control n=12 t=2 m=5 m_mod_n=5: no_integral_Gram
factorial_divisible_control n=12 m=299622401 m_mod_n=5
product=89773583181004800; multiplier_of_12_factorial=187418128; mass=7481131931750400
criterion: square determinant, full factorial divisibility, no integral Gram factorization
```

---

## 10. References and source-verification record

References below distinguish a proof source actually consulted from a bibliographic lead. Page numbers refer to the published pagination unless explicitly identified as preprint pages. The elementary proofs in this manuscript do not assume any unverified classification theorem.

**[R1]** J. S. Frame, G. de B. Robinson, and R. M. Thrall (1954), “The Hook Graphs of the Symmetric Group,” *Canadian Journal of Mathematics* **6**, 316–324. DOI: [10.4153/CJM-1954-030-1](https://doi.org/10.4153/CJM-1954-030-1). **Consulted:** primary full text, Theorem 1, p. 318. This is the hook-length formula used in (5), separately checked against tableau branching in the finite certificate.

**[R2]** Richard P. Stanley (2016), “Smith normal form in combinatorics,” *Journal of Combinatorial Theory, Series A* **144**, 476–495. [arXiv:1602.00166](https://arxiv.org/abs/1602.00166); [author's manuscript](https://math.mit.edu/~rstan/papers/snf_survey.pdf). **Consulted:** §§2.2–2.3, Theorems 2.3–2.4, for the cokernel interpretation and determinantal divisors. These are standard background; the unit-minor certificate for the present matrix is proved in §3.1.

**[R3]** Alexander R. Miller and Dennis Stanton (2018; published online 2017), “Orthogonal polynomials and Smith normal form,” *Monatshefte für Mathematik* **187**, 125–145. DOI: [10.1007/s00605-017-1082-6](https://doi.org/10.1007/s00605-017-1082-6); [arXiv:1704.03539](https://arxiv.org/abs/1704.03539). **Consulted:** primary preprint, Theorem 1 on preprint p. 3, Corollary 10 on p. 7 and Corollary 11 on p. 8. Specializing the factorial parameters to one gives the unshifted Smith form (11). The publisher's record confirms the journal volume, pages, and 2018 issue date.

**[R4]** V. B. Uvarov (1969), “The connection between systems of polynomials that are orthogonal with respect to different distribution functions,” *Zhurnal Vychislitel'noi Matematiki i Matematicheskoi Fiziki* **9**(6), 1253–1262; English translation, *USSR Computational Mathematics and Mathematical Physics* **9**(6), 25–36. DOI: [10.1016/0041-5553(69)90124-4](https://doi.org/10.1016/0041-5553(69)90124-4); [primary archive record and original scan](https://www.mathnet.ru/eng/zvmmf7099). **Consulted:** original §2, pp. 1261–1262, beginning with equation (19), concerning addition of finitely many point masses. The specific determinant and Gram identities here are proved directly, rather than imported from that transformation theory.

**[R5]** Lenny Jones and Alicia Lamarche (2016), “The irreducibility of polynomials related to a question of Schur,” *Involve* **9**(3), 453–464. DOI: [10.2140/involve.2016.9.453](https://doi.org/10.2140/involve.2016.9.453); [publisher full text](https://msp.org/involve/2016/9-3/involve-v9-n3-p09-p.pdf). **Consulted:** §1, p. 453, and the bibliography. The opening paragraph explicitly records the classical Westlund–Flügel classification reconstructed in §5.

**[R6] Historical original-publication leads — full texts unverified in this session.** The following metadata were checked against [R5]'s bibliography. They are provided for attribution and further checking; no original proof is claimed to have been read.

- J. Westlund (1909), “On the irreducibility of certain polynomials,” *American Mathematical Monthly* **16**(4), 66–67. DOI: [10.1080/00029890.1909.11997486](https://doi.org/10.1080/00029890.1909.11997486).
- W. Flügel (1909), “Solution to problem 226,” *Archiv der Mathematik und Physik* **15**, 271.
- I. Schur (1908), “Problem 226,” *Archiv der Mathematik und Physik* **13**(3), 367.

**[R7]** Peter J. Cameron and Masao Kiyota (1988), “Sharp characters of finite groups,” *Journal of Algebra* **115**(1), 125–143. DOI: [10.1016/0021-8693(88)90285-2](https://doi.org/10.1016/0021-8693(88)90285-2). **Consulted:** publisher abstract and bibliographic record; the definition is also available in the accessible primary source [R9, §1]. The full 1988 paper was not used as a proof dependency.

**[R8] Closest classification lead — theorem unverified.** Peter J. Cameron, Toshitaka Kataoka, and Masao Kiyota (1992), “Sharp characters of finite groups of type \(\{-1,1\}\),” *Journal of Algebra* **152**(1), 248–258. DOI: [10.1016/0021-8693(92)90099-8](https://doi.org/10.1016/0021-8693(92)90099-8). The publication is listed in [Cameron's primary publication list](https://webspace.maths.qmul.ac.uk/p.j.cameron/pub9.html), and in [R9]. **Access status:** full text inaccessible; no theorem number, hypotheses, or classification conclusion is attributed to it here. PRO-09-L1 is proved independently.

**[R9]** Masao Kiyota (2006), “Type transformations for sharp characters,” *RIMS Kôkyûroku* **1466**, 35–37. [Primary author PDF](https://www.math.sci.ehime-u.ac.jp/before2019/cohomology2005/kiyota.pdf); [publisher volume contents](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/1466.html). **Consulted:** §1, Definition 1; §2, Theorem 2 and its final remarks. This gives the relevant sharp-character definition and explicitly distinguishes a generalized character from an actual character after a polynomial transformation. No classification cited within this note is assumed here.

**[R10]** C. T. C. Wall (1963, publisher bibliographic year), “Quadratic forms on finite groups, and related topics,” *Topology* **2**, 281–298. DOI: [10.1016/0040-9383(63)90012-0](https://doi.org/10.1016/0040-9383(63)90012-0); [primary paper scan](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallform.pdf). **Consulted:** §§1–2, pp. 281–285, for finite pairings and annihilators; the scan's printing line says 1964. The present arguments do not invoke Wall's classification of finite quadratic forms or infer a quadratic refinement from a bilinear form.

**[R11]** Bruce C. Berndt and William F. Galway (2000), “On the Brocard–Ramanujan Diophantine equation \(n!+1=m^2\),” *The Ramanujan Journal* **4**(1), 41–42. DOI: [10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276); [author-institution publication record](https://experts.illinois.edu/en/publications/on-the-brocard-ramanujan-diophantine-equation-n-1-msup2sup/). **Consulted:** primary metadata and abstract, together with the repository's P2.1 entry. The full article and its computation were not independently reproduced. Its reported search through \(10^9\) is historical context, not a check performed in PRO-09.

**[R12]** Erkki Laitinen (1979), “On the Burnside ring and stable cohomotopy of a finite group,” *Mathematica Scandinavica* **44**, 37–72. DOI: [10.7146/math.scand.a-11795](https://doi.org/10.7146/math.scand.a-11795); [publisher record and PDF](https://journals.msp.org/mscand/article/view/1852). **Consulted:** §1, p. 40, for Burnside-ring background and the mark homomorphisms. No stable-cohomotopy result is used in this manuscript.

### Pinned project sources

The project is [glorpware/brocard-problem](https://github.com/glorpware/brocard-problem). All project-source assertions in §8 were read at [base d3214ab3cca2a42008a472f947825ba8df06fa7b](https://github.com/glorpware/brocard-problem/tree/d3214ab3cca2a42008a472f947825ba8df06fa7b), including the requested instructions, digest, principal problem page, index, and SQL dump. The most directly relevant linked documents are:

- [F-models.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/F-models.md).
- [V-combinatorics.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/V-combinatorics.md).
- [T-cross-field-connections.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/T-cross-field-connections.md).
- [V-factorial-shifts.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/V-factorial-shifts.md).
- [G-obstacles.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/G-obstacles.md).
- [claims.sql](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql).

The status labels quoted from those files are the repository's recorded labels. They do not constitute fresh verification of the associated Lean sources, build environment, announced results, or computation records.


## 11. Authorized continuation and Git delivery

### 11.1 First progress checkpoint

On 12 December 2026 the owner explicitly requested committing and pushing this progress, continuing PRO-09, and committing, pushing, and opening a pull request at the end of the session. This supersedes the earlier restriction on remote writes and pull-request creation. The owner also explicitly authorized using the exposed model label **GPT-6 Astra Pro** in commit attribution because no exact API identifier was exposed.

The repository and live main were reread. The live tip remained **d3214ab3cca2a42008a472f947825ba8df06fa7b**, and the exact research ref was absent. The saved first manuscript was recovered and verified against SHA-256 **31655871df0cae059cfffb5316c7d160a74b7a841716d2285e5c2efab2930889** before this continuation.

A fresh shell clone failed because the shell had no GitHub credentials. The connected GitHub integration has repository write access and is used for branch delivery. No credentials were requested, no Git identity configuration was changed, and no existing branch was overwritten. The only proposed tracked file remains `docs/research/2026-12-12-pro-09-exact-structures.md`. The project and owner-workspace checkers remain unavailable through this delivery route.

Before preparing this checkpoint, the five original embedded programs were extracted and rerun in a fresh directory. All returned exit status zero with empty standard error and exact agreement with the captured outputs in §9.

The first checkpoint was created as **80a6d311a44c5b9c6caa2f84bcb77d2d5d571424**, with sole parent **d3214ab3cca2a42008a472f947825ba8df06fa7b** and only the designated report path changed. The new branch was initially reserved at the pinned base. The owner then explicitly authorized the connected GitHub identity **glorpware <glorpware@proton.me>**, whose display name differs from the base author's **glorpy** while its email is identical. No Git identity setting was changed. After that authorization, a non-forced update with the expected old SHA published the checkpoint, and a fresh GitHub read verified **refs/heads/research/pro-09-exact-structures** at the full checkpoint hash above.

The continuation below is the final research update on that branch. Its commit must be a direct child of the checkpoint. Final publication, ref, parent, changed-path, and pull-request read-backs are reported in the handoff; a commit cannot contain its own final hash. A GitHub API ref update is the remote publication mechanism here; no authenticated shell push is claimed.

## 12. Every nonunit factorization collapses to a square

**PRO-09-L12.** For every positive integer n, the elements

\[
1+[S_n]\in A(S_n),\qquad
1+[\mathbb C[S_n]]\in R_{\mathbb C}(S_n)
\]

admit a factorization into two nonunits if and only if n is 4 or 5. In either ring every factorization into two nonunits is necessarily a square: its two factors are equal.

Thus these elements are **irreducible elements of their rings** for all n outside {4,5}. Here irreducible means a nonzero nonunit whose every factorization has a unit factor. This is not a statement that the representation 1+Reg is an irreducible representation, and it is not a claim that the principal ideal is prime. At n=7 the principal ideal is explicitly not prime.

This is stronger than excluding identical tensor factors: even two initially different virtual factors cannot realize the numerical square at n=7. It remains a no-go theorem for the structural implication, not a Brown-index exclusion.

### 12.1 Burnside factorization collapse for every finite group

**Statement.** Let G be any finite group of order q>=1. In its Burnside ring A(G), put r=[G/{1}] and a=1+r. If uv=a, then either u or v is a unit, or u=v. A unit arising here satisfies u^2=1. In particular a admits a nonunit factorization if and only if it is a square.

**Proof of the mark facts used.** Every finite G-set is a disjoint union of transitive orbits, so A(G) is a free abelian group on the classes [G/H], with H running through subgroup conjugacy classes. For each H, the fixed-point mark

\[
\phi_H(X)=|X^H|
\]

extends to a ring homomorphism A(G)->Z. The mark matrix has entries |(G/K)^H|. This is zero unless H is conjugate to a subgroup of K, while its diagonal entry at H=K is |N_G(H):H|>0. Ordering subgroup classes by size makes the matrix triangular with nonzero diagonal. The joint mark map is therefore injective over Z and over Q. The marks of r are q at H={1} and zero otherwise.

Now suppose uv=1+r. Write d=phi_1(u) and e=phi_1(v), so de=q+1. At every nontrivial subgroup H,

\[
\phi_H(u)\phi_H(v)=1.
\]

Both marks are integers, hence each is +1 or -1 and they are equal. Consequently u-v has zero mark at every nontrivial subgroup. Injectivity over Q gives

\[
u-v=\frac{d-e}{q}\,r.
\]

The coefficient of the free-orbit basis vector r on the left is integral, so q divides d-e.

If |d|=1, then every mark of u is +1 or -1; mark injectivity gives u^2=1, hence u is a unit. The same applies if |e|=1. Otherwise d,e have the same sign and absolute values at least two. Replace (u,v) by (-u,-v) if necessary to arrange d,e>=2. Since de=q+1,

\[
|d-e|\leq \frac{q+1}{2}-2<q.
\]

Together with q|(d-e), this implies d=e; mark injectivity then gives u=v. Reversing the common sign change preserves equality. Conversely a square root of a is a nonunit because its augmentation has absolute value sqrt(q+1)>1. This includes q=1: there are no nontrivial subgroup marks, but the same argument applies in A({1})=Z, where a=2. QED.

### 12.2 Representation factorization collapse for integer-valued characters

**Statement.** Let G be a finite group all of whose irreducible complex characters are integer-valued. Put rho=Reg_G and a=1+rho in R_C(G). If uv=a, then either one factor is a unit, or u=v. A unit factor in such a factorization is plus or minus a one-dimensional character.

**Proof.** Let chi and psi be the virtual characters of u,v, and d=chi(1), e=psi(1). Since de=q+1>0, the dimensions are nonzero and have the same sign. At every g!=1, chi(g)psi(g)=1. The integer-valued hypothesis forces chi(g)=psi(g)=+1 or -1. Thus

\[
\chi-\psi=\frac{d-e}{q}\rho.
\]

Taking the inner product with the trivial character proves that (d-e)/q is an integer. When |d|,|e|>=2 the same bound as in §12.1 forces d=e and hence chi=psi. If |d|=1, then |chi(g)|=1 for every g, so its Hermitian norm is one. The expansion into irreducible characters therefore has exactly one coefficient +1 or -1. Its degree forces that constituent to be one-dimensional, so u is a unit. QED.

**Why S_n satisfies the hypothesis, without importing a character table.** Let g in S_n have order r. Its eigenvalues in a complex representation are r-th roots of unity, so chi(g) is an algebraic integer in Q(zeta_r). Every Galois automorphism zeta_r->zeta_r^k, gcd(k,r)=1, sends chi(g) to chi(g^k). The powers g and g^k have the same cycle lengths and are conjugate. Therefore chi(g) is fixed by the full cyclotomic Galois group. It is rational and an algebraic integer, hence an integer. Integer combinations give the same conclusion for virtual characters.

### 12.3 Consequence for S_n and exact scope

Apply §12.1 to A(S_n), §12.2 to R_C(S_n), and then the preceding PRO-09-L1. A nonunit factorization exists precisely for n=4,5. The exclusions n=1,2,3,6 follow from the previously proved square reduction and 2,3,7,721 being nonsquares. The all-index n>=7 exclusion is already furnished by the character-degree theorem and its finite certificate; no new search threshold is asserted.

At n=4,5 the explicitly constructed square roots from the manuscript are nonunits. At n=7, 7!+1=71^2 does not even lift to two distinct virtual tensor factors. In particular replacing W tensor W by U tensor V, with either equal or unequal dimensions, does not repair the symmetric-group construction.

The first step specific to S_n on the representation side is the conjugacy of g and g^k for gcd(k,ord(g))=1. The degree bound later uses the partition structure. The Burnside factorization-collapse lemma itself works for every finite group; its specialization to n=4,5 uses the S_n square-root classification.

### 12.4 Generic cyclic controls: distinct factors can succeed

For q>=1, write the complex representation ring of C_q as Z[t]/(t^q-1), where t is a faithful one-dimensional character. Whenever q+1=ab with a,b>=2, define actual representations

\[
U=\sum_{i=0}^{a-1}t^i,
\qquad
V=\sum_{j=0}^{b-1}t^{aj}.
\]

Every integer from 0 to ab-1 occurs exactly once as i+aj. Consequently

\[
UV=\sum_{k=0}^{q}t^k
=1+\sum_{k=0}^{q-1}t^k
=1+\mathrm{Reg}_{C_q}.
\]

The factors have dimensions a and b and are nonunits. They are distinct in the examples below.

- C_5: (1+t)(1+t^2+t^4)=1+Reg, with dimensions 2 and 3. This disproves the representation version of §12.1 without the integer-character hypothesis.
- C_24: U=1+t+t^2+t^3+t^4 and V=1+t^5+t^10+t^15+t^20 give a 5-by-5 tensor factorization with U!=V. The original degree-norm lemma excludes every virtual square root for C_24, since every irreducible degree is one and 5>2.
- C_5040: take a=b=71. This gives two distinct actual representations of dimension 71 with UV=1+Reg. Thus S_7 and C_5040 have the same order and the same numerical square 5041, but the former element has no nonunit factorization and the latter does.

The last example is the requested generic product screen in full generality: for every m>=3, q=m^2-1 gives actual balanced factors in R_C(C_q), while the element is not a square by the norm-two degree bound. Equal dimensions and equal tensor factors are different conditions.

**Additional complete cyclic classification.** In A(C_q), the element 1+[C_q] has a nonunit factorization if and only if q=3. Indeed §12.1 reduces to a square, and linearization plus the degree bound forces sqrt(q+1)<=2. Only q=3 survives, and ([C_3]-1)^2=1+[C_3] proves existence. This includes q=1,2 by the nonsquare dimensions 2,3.

### 12.5 The principal-ideal quotient depends only on the group order

**PRO-09-L13.** In each of A(G) and R_C(G), for every finite G of order q,

\[
R/(1+\mathrm{Reg}_G)\cong\mathbb Z/(q+1)\mathbb Z,
\]

canonically by augmentation/dimension modulo q+1. The free-orbit class is meant in A(G).

**Proof in an abstract form.** Let R be a commutative ring, let epsilon:R->Z be a unital ring map, and let r satisfy rz=epsilon(z)r for every z and epsilon(r)=q. These identities hold for the regular orbit and regular representation. For every z,

\[
(z-\epsilon(z))(1+r)=z-\epsilon(z).
\]

Thus every class modulo (1+r) is the class of its integer augmentation. Also

\[
(1+r)((q+1)-r)=q+1,
\]

because r^2=qr. This shows Z/(q+1) maps onto the quotient. Conversely epsilon modulo q+1 is a ring map annihilating 1+r, and its composition with this scalar map is the identity of Z/(q+1). Both maps are inverse. QED.

The ideal is prime exactly when q+1 is prime. This does not equate ideal primality with element irreducibility. The element 1+Reg is a nonzerodivisor, since all its character values (or all its marks) are nonzero. Thus prime q+1 does imply irreducibility: if a=uv and (a) is prime, say u=aw, cancel the nonzerodivisor a in a=awv to obtain wv=1.

For C_q, the cyclic construction in §12.4 handles every composite q+1, proving the exact classification

\[
1+\mathrm{Reg}_{C_q}\text{ is irreducible in }R_C(C_q)
\iff q+1\text{ is prime}.
\]

At S_7, by contrast, 1+Reg is an irreducible nonzerodivisor but its quotient is Z/71^2. The scalar 71 is not in its ideal while 71*71 is. This explicitly verifies the nonprime assertion, and illustrates why passing to the ideal quotient again forgets the structure detected by factorization.

In an irreducible-character basis, multiplication by 1+Reg has matrix I+d d^T, where d is the vector of irreducible degrees. Its determinant is 1+sum(d_i^2)=q+1 and its Smith form is diag(1,...,1,q+1). The latter also follows from the quotient theorem. Thus a new matrix realization built from the full representation ring has exactly the same cyclic-cokernel collapse. Keeping the ring multiplication, rather than only this cokernel, is essential.

### 12.6 No higher tensor powers, for any finite group

**PRO-09-L14.** For every finite group G and every integer k>=3, the element 1+Reg_G is not a kth power in R_C(G). It is therefore not a kth power in A(G) either. No integer-valued-character hypothesis is needed.

**Proof.** Suppose chi^k=1+rho and write d=|chi(1)|. Then d>=2 and q=d^k-1. Off the identity, chi(g)^k=1, so |chi(g)|=1. Character orthogonality gives an integer norm

\[
\langle\chi,\chi\rangle
=\frac{d^2+q-1}{q}
=1+\frac{d^2-1}{d^k-1}.
\]

For k>=3 this lies strictly between 1 and 2, a contradiction. Burnside roots would linearize to representation roots. QED.

This is another structural failure theorem, not an exclusion of numerical equations q+1=d^k. For example q=7 yields the numerical cube 8, but no virtual tensor cube exists for any group of order 7.


### 12.7 An infinite class of irreducible elements with nonprime principal ideals

For every prime \(p\geq7\), set \(n=p-1\). Wilson's theorem gives \(p\mid n!+1\), and \(1<p<n!+1\), so \(n!+1\) is composite. Yet \(n\geq6\), so PRO-09-L12 makes one plus the regular object irreducible in both rings for \(S_n\). PRO-09-L13 makes its principal ideal nonprime. This produces infinitely many such examples without assuming that any new Brown index exists.

The regular-element identity used in §12.5 and the injective mark map are established background; see [R13, §2 and Lemma 3.1]. The shifted factorization arguments above are included in full, and no priority claim is made. The all-group Burnside lemma is genuinely more general than a factorial statement; the first symmetric-group-specific steps are the cyclotomic character argument and the partition-degree bound in §1.

## 13. Integral Gram factorization of the full factorial moment matrix is automatic

**PRO-09-L11.** Let `n >= 1` and `t >= 0` be integers, and put

\[
B_n(t)=((i+j)!)_{0\le i,j<n}+t e_0e_0^T.
\]

There exists an integral square matrix `Y` of order `n` satisfying `B_n(t)=YY^T` if and only if `1+nt` is a square integer.

Consequently, for the factorial mass `t=(n-1)!`, even an **integral** square Gram factorization of the full shifted factorial Hankel matrix supplies no obstruction beyond Brocard's original numerical square condition. This strengthens the rational-isometry and bilinear-metabolizer no-go results in the initial report. It does not settle the separate integral-core conjecture PRO-09-N1.

The proof gives a constructive finite recursion. It also proves a more general statement: replace the factorial-binomial matrix `C` below by any invertible integral lower-triangular matrix such that `Cs=e_0` and every entry of row `i` is divisible by `i!`; the same equivalence holds for `CC^T+t e_0e_0^T`.

### 13.1 Exact setup

Let

\[
C_{ij}=i!\binom ij\quad(j\le i),\qquad s_n=(1,-1,1,\ldots)^T.
\]

As already proved in PRO-09, `Cs_n=e_0`, `CC^T=((i+j)!)`, and

\[
X_n(a):=C+a e_0s_n^T,
\qquad X_n(a)X_n(a)^T=B_n(2a+na^2).
\tag{G1}
\]

If `1+nt=m^2`, choose `a=(m-1)/n`. Then `1+na=m` is integral and `2a+na^2=t` is integral. Write `a=u/d` in lowest terms, with `d>0`. The first identity gives `d|n`. Put `n=dr`. The second gives

\[
d\mid u(ru+2),\qquad\text{hence}\qquad d\mid ru+2.
\tag{G2}
\]

All facts about `C` used in the construction are lower triangularity, `Cs_n=e_0`, and divisibility of row `i` by `i!`. Every leading `k` by `k` block retains those properties.

### 13.2 Two orthogonal operations

The full-sign reflection is

\[
R_k=I_k-\frac2k s_ks_k^T.
\]

It is rational orthogonal, and, for every admissible leading block,

\[
X_k(a)R_k=X_k\!\left(-a-\frac2k\right).
\tag{G3}
\]

For `d>=2`, let `b=d^2`, let `s_b` be the alternating sign vector of length `b`, and set

\[
v_d=s_b-d e_0,\qquad
H_d=I_b-\frac{v_dv_d^T}{d(d-1)}.
\tag{G4}
\]

Since `v_d^Tv_d=2d(d-1)` and `v_d^Ts_b=d(d-1)`, this matrix is orthogonal and

\[
H_d s_b=d e_0.
\tag{G5}
\]

Its entries have denominators dividing `d(d-1)`, which divides `d!`. A consecutive block of the full sign vector can be either `s_b` or `-s_b`; its image is correspondingly `d e_0` or `-d e_0`.

### 13.3 Denominator-controlled induction

We first prove the following stronger auxiliary assertion by strong induction on `n`:

> If `a=u/d` is reduced, `1+na` and `2a+na^2` are integers, and `d^2<=n`, there is a rational orthogonal matrix `Q` such that `X_n(a)Q` is integral and every denominator of `Q` divides `(n-1)!`.

The assertion holds uniformly for all `C` in the more general lower-triangular class stated above.

**Case `d=1`.** Take `Q=I_n`.

**Case `d=2`.** Here `u` is odd. Integrality of `u+n u^2/4` forces `4|n`. Use a leading block of size four and partition the remaining coordinates into blocks of size four. Set

\[
Q=\operatorname{diag}(R_4,H_2,\ldots,H_2).
\]

On the head, (G3) replaces `a` by `-a-1/2`, which is integral. On each tail, the only nonzero contribution from a row indexed below four is in row zero, where (G5) replaces `a s_4` by `±2a e_0`, an integral vector. Rows indexed at least four are divisible by `4!` and clear all denominators, which divide two. Thus `X_n(a)Q` is integral and the denominator bound holds.

**Case `d>=3`.** Write

\[
n=q d^2+k,\qquad k=d r',\qquad 0\le r'<d.
\]

The assumption `d^2<=n` gives `q>=1`. Equation (G2) implies `d|r'u+2`; therefore `r'=0` would imply `d|2`, which is impossible. Consequently

\[
d\le k<n,\qquad 1\le r'<d.
\]

Define

\[
a'=-a-\frac2k=-\frac{r'u+2}{d r'}.
\]

The numerator `r'u+2` is divisible by `d`, so the reduced denominator `d'` of `a'` divides `r'`. In particular

\[
(d')^2\le(r')^2<dr'=k.
\]

Also `1+ka'` is integral and

\[
t_k:=2a'+k(a')^2=2a+ka^2
=(2a+na^2)-q u^2
\]

is integral. Its nonnegativity follows from `1+k t_k=(1+ka)^2>=0`: because `k>=2`, an integral `t_k` could not be negative. Thus the induction hypothesis applies at the smaller dimension `k` and coefficient `a'`. It supplies an orthogonal `Q'` with denominators dividing `(k-1)!` such that `X_k(a')Q'` is integral.

Set

\[
Q=\operatorname{diag}(R_kQ',H_d,\ldots,H_d),
\tag{G6}
\]

with `q` tail blocks. The head denominators divide `k(k-1)!=k!`. The tail denominators divide `d(d-1)|d!|k!`. Therefore every denominator of `Q` divides `k!`, and hence `(n-1)!`.

For each row indexed below `k`, the head is integral by (G3) and the induction hypothesis. By lower triangularity, the tail is zero except for row zero; its pieces `a(±s_{d^2})` become `±u e_0` under (G5). Every row indexed `i>=k` is just the corresponding row of `C`, and is divisible by `i!`, hence by `k!`, so multiplication by `Q` also leaves it integral. This completes the auxiliary induction.

### 13.4 Removing the small-denominator assumption

If `d^2>n`, write `n=dr`, so `r<d`. By (G2),

\[
a'=-a-\frac2n=-\frac{ru+2}{dr}
\]

has reduced denominator `d'` dividing `r`. Hence `(d')^2<=r^2<n`. The auxiliary assertion applies to `X_n(a')`, yielding an orthogonal `Q'` whose denominators divide `(n-1)!`. Equation (G3) gives

\[
X_n(a)(R_nQ')=X_n(a')Q',
\]

which is integral. The denominators of the combined orthogonal transformation are only asserted to divide `n!`, not `(n-1)!`. For example `n=5,m=4` needs an outer reflection with denominator five. This uses the already proved auxiliary assertion at dimension `n`; there is no circular induction, because that assertion itself only called smaller dimensions.

Thus in every case an integral `Y=X_n(a)Q` exists, proving sufficiency in PRO-09-L11. Necessity follows from

\[
\det B_n(t)=(\det C)^2(1+nt).
\]

An integral square Gram factorization makes `1+nt=(det Y/det C)^2` a rational square; a rational square root of an integer is integral. The case `n=1` is included directly. This proves the equivalence.

### 13.5 Explicit rank-twelve certificate and infinite controls

For `m=12c+5`, put

\[
t=\frac{m^2-1}{12}=12c^2+10c+2,\qquad a=c+\frac13.
\]

Use the constant orthogonal matrix

\[
Q_{12}=\operatorname{diag}(R_3,H_3),
\]

whose denominators divide six. Its leading block acts on `s_3=(1,-1,1)`; the actual nine-coordinate tail begins with `-1`, so (G5) gives the negative sign in the fourth coordinate. Then `Y=X_{12}(a)Q_{12}` has first row

\[
(-c,\ c+1,\ -c-1,\ -3c-1,\ 0,\ldots,0).
\tag{G7}
\]

Rows one and two are unchanged from `C`. Every subsequent row is `C_iQ_{12}` and is integral because `6|i!` for `i>=3`. Orthogonality gives `YY^T=B_{12}(t)`.

At `m=5,t=2`, the first row is `(0,1,-1,-1,0,...,0)`. This is a small explicit control where the full Hankel matrix is an integral Gram matrix but the core `I_{12}+2J` is not, by PRO-09-L10.

Now take `F=12!`, `m_0=299622401`, and

\[
m_k=m_0+kF,\qquad
t_k=\frac{m_k^2-1}{12},\qquad k\ge0.
\]

The established exact equality `m_0^2-1=187418128 F` implies `F|(m_k^2-1)` for every `k`. Thus each `t_k` is a nonnegative integer multiple of `11!`. Also `m_k≡5 mod12`. Therefore **none of the corresponding cores has an integral square Gram factorization, while every full Hankel matrix does**. This is an infinite family of generic masses at fixed rank twelve; it is not an infinite family of Brown indices or factorial solutions.


### 13.6 Which factorial information is used?

The scalar identity \(1+nt=m^2\) supplies a rational Gram factor for every parameter \(t\). Passing to an integer Gram factor uses more than that scalar: the matrix \(C\) is lower triangular, satisfies \(Cs=e_0\), and every entry of its row \(i\) is divisible by \(i!\). Those three properties are the first exact inputs using the factorial moment structure. They are also sufficient for the whole argument, so the theorem applies to every invertible integral triangular matrix in that stated class.

Consequently this is a failure theorem for a meaningful class of realizations, not a claim that arbitrary positive definite matrices with square determinant are integer Gram matrices. It also explains why the core counterexample survives: the identity matrix used as the core's \(C\) does not have the factorial row divisibility at ranks where the argument needs it. In particular full Hankel integrality cannot prove PRO-09-N1.

The independent proof audit checked the small-denominator induction, the \(d=2\) case, positivity of the smaller integer mass, and the distinction between the bounds \((n-1)!\) and \(n!\). It found no gap. The computational controls and complete program are in §16.2. These are AI checks, not independent human review or formal verification.

## 14. The derivative obstruction determines an exact larger order

Let \(Q\in\mathbb Z[X]\) be monic of degree \(r\geq1\), with \(Q(0)=m^2\) and integer \(m>0\). Put \(R=\mathbb Z[X]/(Q)\), \(x=X\bmod Q\), \(K=R\otimes_{\mathbb Z}\mathbb Q\), and \(I=(m,x)\). Write \(Q=m^2+Xg\), \(h=Q'(0)=g(0)\), and \(d=\gcd(m,h)>0\). The multiplier ring is

\[
S=(I:I)=\{\alpha\in K:\alpha I\subseteq I\}.
\]

**PRO-09-L15 (exact multiplier order).**

\[
\boxed{S=R+\mathbb Z\frac{g(x)}d,\qquad S/R\cong\mathbb Z/d\mathbb Z.}
\]

Every element of \(S\) is integral over \(\mathbb Z\). If \(Q\) is irreducible, then \(K\) is a number field and

\[
d\mid[\mathcal O_K:R].
\]

In particular, at an actual Brown solution with \(n!=m^2-1\) and \(n\ne4\), every prime dividing \(d\) divides the index of the factorial power order in its maximal order. The condition \(d=1\) does not assert that \(R\) is maximal: the multiplier calculation detects only the defect associated with this particular ideal.

### Proof, including all inclusions

First suppose \(r=1\). Then \(Q=X+m^2\), \(R=\mathbb Z\), \(g=h=1\), \(d=1\), and \(I=m\mathbb Z\). Hence \(S=\mathbb Z\), proving every assertion in this case.

Now suppose \(r\geq2\) and write

\[
Q(X)=X^r+c_{r-1}X^{r-1}+\cdots+c_1X+m^2.
\]

The power basis identifies \(I\), as an additive lattice, with

\[
m\mathbb Z\oplus\mathbb Zx\oplus\cdots\oplus\mathbb Zx^{r-1}.
\]

Certainly \(R\subseteq S\). Put \(u=g(x)/d\). The relation \(xg(x)=-m^2\) gives \(ux=-m^2/d\in m\mathbb Z\), since \(d\mid m\). Also \(um=(m/d)g(x)\) lies in \(I\): its nonconstant coefficients are integers and its constant coefficient is \(m(h/d)\), a multiple of \(m\). Because \(I\) is the \(R\)-ideal generated by \(m,x\), these tests prove \(uI\subseteq I\). Thus \(R+\mathbb Zu\subseteq S\).

Conversely, let \(\alpha\in S\). The condition \(m\alpha\in I\) forces

\[
\alpha=a_0+\frac{a_1}{m}x+\cdots+\frac{a_{r-1}}m x^{r-1},\qquad a_i\in\mathbb Z.
\]

Reduce \(\alpha x\) using the defining monic relation. Its constant coefficient is \(-ma_{r-1}\), already a multiple of \(m\). Its coefficient of \(x\) is \(a_0-c_1a_{r-1}/m\); for \(2\leq k\leq r-1\), the coefficient of \(x^k\) is \((a_{k-1}-c_ka_{r-1})/m\). Therefore

\[
m\mid c_1a_{r-1},\qquad
a_{k-1}\equiv c_k a_{r-1}\pmod m\quad(2\le k\le r-1).
\]

The first condition says \(a_{r-1}=(m/d)t\) for an integer \(t\). The remaining conditions show

\[
\alpha\equiv\frac{t}{d}\bigl(g(x)-h\bigr)
\equiv\frac{t}{d}g(x)\pmod R,
\]

where the last step uses \(h/d=c_1/d\in\mathbb Z\). This proves \(S\subseteq R+\mathbb Zu\). Since \(g\) is monic of degree \(r-1\), the coset \(u+R\) has exact additive order \(d\). Thus \(S/R\) is cyclic of order \(d\).

The set \(S\) is a ring because sums and products of multipliers preserve \(I\). Each \(\alpha\in S\) acts by an integer matrix on the free abelian group \(I\). Its characteristic polynomial is monic over \(\mathbb Z\); Cayley–Hamilton makes that polynomial annihilate \(\alpha\) on \(I\). Since \(I\) contains the nonzerodivisor \(m\), it annihilates \(\alpha\) as an element of \(K\). Thus \(\alpha\) is integral over \(\mathbb Z\). If \(Q\) is irreducible, \(K\) is a number field (characteristic zero ensures separability), and \(S\) lies in its ring of integers \(\mathcal O_K\). The tower of finite lattice indices gives \([\mathcal O_K:R]=[\mathcal O_K:S]d\). \(\square\)

An exact discriminant consequence is

\[
\operatorname{disc}(S)=\operatorname{disc}(Q)/d^2.
\]

For \(r\geq2\), the displayed description gives the integral basis
\(1,x,\ldots,x^{r-2},g(x)/d\) for \(S\). Its change-of-basis determinant from the power basis is \(1/d\). Taking determinants of trace Gram matrices proves the formula. When \(Q\) is irreducible the discriminants are nonzero. For nonreduced algebras the same matrix identity holds with zero discriminants, but there is no assertion of a finite maximal-order index. For example \(Q=X^2+9\), \(m=d=3\) gives \(S=\mathbb Z[x/3]\cong\mathbb Z[i]\), and discriminants \(-36,-4\).

### 14.1 PRO-09-L16: a prime-divisor reflection identity

Write F_n=n!, h_n=F_n H_n, with H_n=sum_(j=1)^n 1/j, and set F_0=1,H_0=h_0=0. Let p be an odd prime, 1<=n<p, and r=p-1-n. All congruences involving H have denominators prime to p. Then

\[
F_nF_r\equiv(-1)^{r+1}\pmod p,
\qquad H_n\equiv H_r\pmod p.
\]

Indeed, Wilson's theorem and the tail product give
\((p-1)!=n!\prod_{j=1}^r(p-j)\equiv(-1)^rF_nF_r\).
Also H_(p-1)=0 modulo p, and the final r reciprocals sum to -H_r, so H_n=H_r modulo p.

Consequently,

\[
\boxed{p\mid(F_n+1),\ p\mid h_n
\iff
p\mid(F_r-(-1)^r),\ p\mid h_r.}
\]

If p divides F_n+1, necessarily p>n, so this applies to every odd prime divisor relevant to the derivative diagnostic. If n is odd, r is odd, and the reflected condition is again the plus-one condition. Odd-index witnesses therefore occur in reflected pairs, possibly a fixed point n=r=(p-1)/2. This explains 1777+2229=4006 for p=4007. At an even index, reflection instead leads to factorial minus one. The boundary n=p-1 corresponds to r=0 and the trivial zero conditions F_0-1=h_0=0.

### 14.2 PRO-09-L17: half-index quotients with explicit hypotheses

For an odd prime p put n=(p-1)/2 and define the integer Fermat and Wilson quotients

\[
q_p(2)=\frac{2^{p-1}-1}{p},\qquad
W_p=\frac{(p-1)!+1}{p}.
\]

Then

\[
\boxed{H_n\equiv-2q_p(2)\pmod p.}
\]

This has a short self-contained proof. Divide the binomial identity 2^p-2=sum_(k=1)^(p-1) binom(p,k) by p. Since binom(p,k)/p=(1/k)binom(p-1,k-1) is congruent to (-1)^(k-1)/k modulo p,

\[
2q_p(2)\equiv\sum_{k=1}^{p-1}\frac{(-1)^{k-1}}k
=H_{p-1}-2\sum_{j=1}^n\frac1{2j}
\equiv-H_n\pmod p.
\]

Now assume additionally that p divides n!+1. The reflection identity at r=n gives F_n^2=(-1)^(n+1) modulo p; since F_n=-1 modulo p, n must be odd. Define the integer A_p=(n!+1)/p. Working modulo p^2 in Z localized away from p,

\[
\begin{aligned}
(p-1)!&=(-1)^nF_n^2\prod_{j=1}^n(1-p/j)\\
&\equiv-(-1+pA_p)^2(1-pH_n)\\
&\equiv-1+p(2A_p+H_n)\pmod{p^2}.
\end{aligned}
\]

Thus

\[
\boxed{W_p\equiv2A_p-2q_p(2)\pmod p,}
\qquad
\boxed{p^2\mid n!+1\iff W_p+2q_p(2)\equiv0\pmod p.}
\]

The second equivalence retains the stated prerequisite p|n!+1.

**Actual Brown consequence.** Suppose n!+1=m^2 and the odd prime p=2n+1 divides m. Then n is odd and W_p+2q_p(2)=0 modulo p. Moreover

\[
p\mid\gcd(m,h_n)\iff q_p(2)\equiv0\pmod p.
\]

If this local ideal obstruction occurs, p is simultaneously a base-2 Wieferich prime and a Wilson prime: the first congruence is q_p(2)=0 and the Brown condition then forces W_p=0. These statements do not claim that p=2n+1 divides every Brown m. That additional hypothesis cannot be omitted.

At the known Brown solution n=5,m=11, q_11(2)=5 and W_11=1 modulo 11. Their combination vanishes, and the derivative ideal is invertible at 11. This is a positive control.

### 14.3 The small derivative-gcd pattern breaks at n=1755

Let \(\Gamma_n=\gcd(n!+1,h_n)\). The original diagnostic through \(n=200\) was correctly stated as finite evidence. Two independent exact methods, described below, now agree for every \(n\) from \(1\) through \(5000\). There are exactly \(671\) indices with \(\Gamma_n>1\). They are all the prime-boundary indices \(n=p-1\) for odd \(p\leq5001\), plus precisely three additional indices:

| \(n\) | \(p=\Gamma_n\) | \((n!+1)\bmod p^2\) | \(((n!+1)/p)\bmod p\) | \(v_p(n!+1)\) | \(v_p(h_n)\) | \(q_p(2)\bmod p\) | \(W_p\bmod p\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1755|3511|12112950|3450|1|1|0|3389|
|1777|4007|14465270|3610|1|1|1264|948|
|2229|4007|5389415|1345|1|1|1264|948|

At the boundary \(\Gamma_{p-1}=p\) in this finite range, except \(p=5,13,563\), where it is \(p^2\). The first nonboundary failure of the apparent pattern is \(n=1755\).

The 3511 witness is the fixed point of reflection and has vanishing Fermat quotient. Its Wilson quotient is nonzero, so the half-index identity independently explains why 3511 divides 1755!+1 to odd exponent one. All three rows are nonsolutions of Brocard because the displayed exact prime valuation is one. They are counterexamples to a universal classification of derivative zeros; they are not counterexamples to a theorem quantified only over Brown indices.

In particular, repeated roots modulo p at these nonsquare inputs do not by themselves imply that the associated order is nonmaximal. PRO-09-L15 uses the crucial square-constant hypothesis Q(0)=m^2, which makes the constant term divisible by p^2 when p|m.


The witness derivative valuations have a second independent check modulo \(p^2\):
\[
h_{1755}\equiv358122\pmod{3511^2},\qquad
h_{1777}\equiv6503361\pmod{4007^2},\qquad
h_{2229}\equiv769344\pmod{4007^2}.
\]
Each residue is divisible by its indicated prime and not by its square. These residues are computed both from the full integer derivative recurrence and from
\(n!\sum_{j=1}^n j^{-1}\pmod{p^2}\), using separate modular products and inverses. The entire scan, exact commands, full program, finite ranges, and captured output appear in §16.3.

The quotient definitions and classical prime terminology are compared with Crandall, Dilcher, and Pomerance [R14, pp. 433–434]. The congruences used here are proved above. No historical or current search record from that paper is represented as rerun.

## 15. A square discriminant and reducibility at every prime still do not supply a square root

This fourth direction keeps the polynomial algebra and asks whether its distinguished root becomes a square. It is independent of the group action and of the moment construction. The square constant term has an exact discriminant consequence, but two known Brown solutions show why that consequence is insufficient.

For \(n\geq1\), put
\[
G_n(X)=\prod_{j=1}^n(X-j)+(-1)^n=(-1)^nQ_n(-X),
\qquad F_n(Y)=G_n(Y^2).
\]

**PRO-09-L18 (square discriminant, local reducibility, and a failed field lift).** The following statements hold unconditionally.

1. For every \(n\geq1\),
   \[
   \operatorname{disc}(F_n)
   =4^n(n!+1)\operatorname{disc}(G_n)^2.
   \tag{24}
   \]
   For \(n\ne4\), \(F_n\) is separable, and its nonzero discriminant is a square in \(\mathbb Z\) if and only if \(n\) is Brown.
2. At every Brown index, \(F_n\bmod p\) is reducible over \(\mathbb F_p\) for **every** prime \(p\). This is an all-prime conclusion, not an extrapolation from a prime scan.
3. Nevertheless \(F_5\) and \(F_7\) are irreducible over \(\mathbb Q\). If \(\alpha\) is the class of \(X\) in \(K_n=\mathbb Q[X]/(G_n)\), then, for \(n=5,7\),
   \[
   N_{K_n/\mathbb Q}(\alpha)=n!+1=m^2,
   \qquad \alpha\notin K_n^{\times2}.
   \]
   In the order \(R_n=\mathbb Z[\alpha]\), the ideal \(I=(m,\alpha)\) is invertible and satisfies \(I^2=(\alpha)\). Thus even these ideal and norm conditions do not force the distinguished element to be a square.

### 15.1 Proof of the discriminant and all-prime assertions

Let the roots of a monic polynomial \(G\) of degree \(n\) be \(\alpha_1,\ldots,\alpha_n\). First assume they are distinct and nonzero. The roots of \(G(Y^2)\) are \(\pm\sqrt{\alpha_i}\). A pair belonging to the same \(\alpha_i\) contributes \(4\alpha_i\) to the discriminant. The four differences between the pairs belonging to distinct \(\alpha_i,\alpha_j\), after squaring, contribute \((\alpha_i-\alpha_j)^4\). Therefore
\[
\operatorname{disc}(G(Y^2))
=4^n(-1)^nG(0)\operatorname{disc}(G)^2.
\]
Both sides are polynomial expressions in the coefficients, so the identity also holds when roots repeat. Here \((-1)^nG_n(0)=n!+1\), proving (24).

For \(n\ne4\), §5 proves that \(Q_n\), hence \(G_n\), is irreducible in characteristic zero and therefore separable. Its constant term is nonzero. The roots of \(F_n\) are consequently distinct. In (24), \(4^n\operatorname{disc}(G_n)^2\) is a nonzero integer square. Dividing by it shows that a square discriminant is equivalent to \(n!+1\) being a rational square; an integer with a rational square root has an integer square root.

Now suppose \(n\) is Brown. At \(p=2\), the reduction of \(G_n(Y^2)\) is \(G_n(Y)^2\bmod2\). At any prime dividing the discriminant, the reduction is not squarefree, and hence is reducible: irreducible polynomials over a finite field are separable. The leading coefficient is one, so reduction does not lower the degree.

At a remaining odd prime, let the distinct roots of the reduction lie in a finite splitting field, and let \(\Delta\) be their Vandermonde product. Its square is the nonzero reduction of the integer square \(\operatorname{disc}(F_n)\). Thus \(\Delta\) itself lies in \(\mathbb F_p\): the two square roots of that nonzero square already belong to \(\mathbb F_p\). Frobenius fixes \(\Delta\), so its permutation of the roots is even. If the degree-\(2n\) polynomial were irreducible, Frobenius would be a single \(2n\)-cycle, which is odd. This contradiction proves reducibility. When \(n=4\), one can instead use directly
\[
F_4(Y)=(Y^4-5Y^2+5)^2.
\]
No density theorem, GRH, or numerical bound on a first prime is involved.

### 15.2 Two finite certificates of global irreducibility

The following four factorizations are identities modulo their indicated primes. Every displayed factor is irreducible over that finite field, as certified by the complete independent polynomial-arithmetic program in §16.4.

| \(n\) | Prime | Complete factorization of \(F_n\bmod p\) | Irreducible degrees |
|---:|---:|---|---|
| 5 | 3 | \((Y^5-Y+1)(Y^5-Y-1)\) | \(5,5\) |
| 5 | 7 | \((Y^2+1)(Y^8-2Y^6+3Y^4+3Y^2-2)\) | \(2,8\) |
| 7 | 3 | \((Y^6-Y^4+Y^2+1)(Y^8+Y^2-1)\) | \(6,8\) |
| 7 | 7 | \((Y^7+3Y^6+Y^5+3Y^3+2Y^2+3Y-1)(Y^7-3Y^6+Y^5+3Y^3-2Y^2+3Y+1)\) | \(7,7\) |

For completeness, the certificate uses this standard finite-field criterion, with its justification included. A monic degree-\(d\) polynomial \(f\in\mathbb F_p[Y]\) is irreducible if and only if
\[
Y^{p^d}\equiv Y\pmod f,
\quad
\gcd\bigl(f,Y^{p^{d/\ell}}-Y\bigr)=1
\quad\text{for every prime }\ell\mid d.
\tag{25}
\]
Indeed \(Y^{p^k}-Y\) is the product, without repetitions, of the monic irreducible polynomials whose degrees divide \(k\). This follows because its derivative is \(-1\), its roots are precisely the finite field with \(p^k\) elements, and a root's minimal-polynomial degree is the size of its Frobenius orbit. The first test in (25) therefore makes every irreducible factor of \(f\) have a degree dividing \(d\), without repetitions. Any proper divisor \(e\mid d\) divides \(d/\ell\) for some prime \(\ell\mid d/e\); the remaining tests exclude every such degree. Hence the only possible factor is one irreducible of degree \(d\). Conversely an irreducible degree-\(d\) polynomial satisfies all the tests. See [R15] for the algorithmic background; this proof is sufficient for the present certificates.

Suppose a monic \(F_n\) had a nontrivial rational factor of degree \(e\). Gauss's lemma gives monic integer factors, whose degrees survive reduction at every prime. Thus \(e\) must be a nonempty proper subset sum of the irreducible degrees in **each** row for that \(n\). For \(n=5\), the possible degrees at \(3\) are \(\{5\}\), while those at \(7\) are \(\{2,8\}\). For \(n=7\), they are respectively \(\{6,8\}\) and \(\{7\}\). Both intersections are empty. This proves rational irreducibility. As a second independent finite method, direct exact factorization over \(\mathbb Q\) with SymPy gives the same conclusion for each polynomial.

This argument deliberately uses two reducible reductions with incompatible factor degrees. No irreducible reduction can exist here, by §15.1.

### 15.3 Why the ideal square does not become an element square

For \(n=5,7\), let \(\alpha\) be a root of \(G_n\). Since \(\prod\alpha_i=(-1)^nG_n(0)=m^2\), its norm is a square. If \(\alpha=\beta^2\) in \(K_n\), then \(\beta\) would be a root of \(F_n\) whose degree over \(\mathbb Q\) is at most \(n\). That contradicts the proved irreducibility of \(F_n\), of degree \(2n\).

To apply PRO-09-L9 without a sign ambiguity, use the isomorphism from \(\mathbb Z[x]/(Q_n)\) to \(\mathbb Z[\alpha]\) sending \(x\) to \(-\alpha\). The ideals \((x)\) and \((\alpha)\), and \((m,x)\) and \((m,\alpha)\), agree under this map. The original exact values are
\[
\gcd(11,274)=1,
\qquad \gcd(71,13068)=1.
\]
PRO-09-L9 therefore makes \(I\) invertible and gives \(I^2=(\alpha)\) in both cases. This is compatible with a nontrivial order class of order dividing two, or with a residual nonsquare unit if the ideal class vanishes. No class-number or unit-square conclusion has been established here.

The discriminant identity works for any monic \(G\); it alone does not use consecutive factors. The factorial input first enters through the exact specialization \(G_n(0)=(-1)^n(n!+1)\), the irreducibility theorem in §5, and the explicit \(n=5,7\) certificates. The known solutions themselves refute the proposed implication from square norm and principal ideal square to a square element. The stronger conjecture that every square discriminant \(F_n\) must be reducible over \(\mathbb Q\) is therefore also false.


## 16. Complete runnable continuation experiments

The four programs below complement the five original programs in §9, making nine complete runnable programs in the single deliverable. All arithmetic decisions use integers or exact rationals. A hash printed by the Gram program identifies a fully reconstructed integer matrix; it is not substituted for the exact matrix-identity checks performed in that program.

Save each block under the named filename in any directory and run the indicated command with Python 3.12.16; SymPy 1.14.0 is needed except for §16.3. No repository files, network access, package installation, or hidden data are needed. The captured outputs below are actual outputs. The final assembly check extracts all nine blocks from this manuscript and compares fresh runs with every captured output.


### 16.1 All factorizations and quotient controls

**Input and independent methods.** Positive unordered scalar dimension pairs are checked for \(1\leq n\leq12\), by exhaustive trial divisors and by SymPy divisors. These are necessary scalar conditions only: the surviving pair \((71,71)\) at \(n=7\) is excluded as a representation lift by the proof, not by this scalar test.

For \(1\leq q\leq64\), all 81 constructed cyclic factorizations are checked by integer cyclic convolution and independently by polynomial multiplication followed by reduction modulo \(T^q-1\). The separate \(C_5,C_{24},C_{5040}\) controls distinguish the integer-character hypothesis, square roots, and unequal tensor factors.

For \(1\leq q\leq32\), a complete positive-augmentation factorization enumeration in \(A(C_q)\) uses divisors and signs in the triangular mark table. Every accepted result is independently verified by the transitive-orbit product formula. There are 97 ordered factorizations, and only \(q=3\) has nonunit factors. Negative-augmentation pairs are the common negatives of these and were not separately enumerated.

For \(1\leq q\leq16\), one Burnside and one representation multiplication matrix are checked, giving 32 cases. SymPy's Smith algorithm agrees with explicit integral elementary row and column reductions. These are structural checks, not a search for Brown indices.

**Filename:** `pro09_factorization_checks.py`

**Exact command:**

```bash
python3 pro09_factorization_checks.py
```

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact controls for PRO-09 shifted-regular factorization lemmas.

Python 3.12 and SymPy 1.14. No repository files or external data needed.
"""

from fractions import Fraction
from itertools import product
from math import factorial, gcd, isqrt, lcm

from sympy import Matrix, Poly, Symbol, ZZ, divisors, eye
from sympy.matrices.normalforms import smith_normal_form


def trial_divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))


def cyclic_convolution(a, b):
    q = len(a)
    c = [0] * q
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj:
                c[(i + j) % q] += ai * bj
    return c


def polynomial_product(a, b):
    q = len(a)
    x = Symbol("x")
    pa = Poly.from_dict({(i,): ai for i, ai in enumerate(a) if ai}, x, domain=ZZ)
    pb = Poly.from_dict({(i,): bi for i, bi in enumerate(b) if bi}, x, domain=ZZ)
    r = (pa * pb).rem(Poly(x**q - 1, x, domain=ZZ))
    return [int(r.nth(i)) for i in range(q)]


def geometric_factors(q, a, b):
    assert a * b == q + 1
    u = [0] * q
    v = [0] * q
    for i in range(a):
        u[i % q] += 1
    for j in range(b):
        v[(a * j) % q] += 1
    return u, v


def marks_matrix(q, ds):
    return [[q // d if d % h == 0 else 0 for d in ds] for h in ds]


def solve_marks(table, marks):
    """Independent rational back substitution in the triangular mark table."""
    r = len(marks)
    x = [Fraction(0)] * r
    for i in range(r - 1, -1, -1):
        x[i] = (
            Fraction(marks[i]) - sum(table[i][j] * x[j] for j in range(i + 1, r))
        ) / table[i][i]
    if any(v.denominator != 1 for v in x):
        return None
    return tuple(int(v) for v in x)


def burnside_product(q, ds, a, b):
    """Orbit decomposition: [G/H_d][G/H_e]=(q/lcm(d,e))[G/H_gcd(d,e)]."""
    positions = {d: i for i, d in enumerate(ds)}
    out = [0] * len(ds)
    for i, d in enumerate(ds):
        for j, e in enumerate(ds):
            out[positions[gcd(d, e)]] += a[i] * b[j] * (q // lcm(d, e))
    return tuple(out)


def burnside_factorizations(q):
    ds = trial_divisors(q)
    table = marks_matrix(q, ds)
    target = [0] * len(ds)
    target[0] += 1  # regular orbit G/{1}
    target[-1] += 1  # one fixed point G/G
    target = tuple(target)
    answers = []
    for d in trial_divisors(q + 1):
        e = (q + 1) // d
        for signs in product((-1, 1), repeat=len(ds) - 1):
            a = solve_marks(table, (d,) + signs)
            b = solve_marks(table, (e,) + signs)
            if a is None or b is None:
                continue
            assert burnside_product(q, ds, a, b) == target
            answers.append((d, e, a, b))
    return answers


def diagonalize_representation_matrix(d):
    """Explicit integer row/column operations; d[0]=1 is required."""
    assert d[0] == 1
    r = len(d)
    m = eye(r) + Matrix(d) * Matrix(d).T
    a = m.copy()
    for j in range(1, r):
        a[:, j] = a[:, j] - d[j] * a[:, 0]
    for i in range(1, r):
        a[0, :] = a[0, :] + d[i] * a[i, :]
    for i in range(1, r):
        a[:, 0] = a[:, 0] - d[i] * a[:, i]
    expected = eye(r)
    expected[0, 0] = 1 + sum(v * v for v in d)
    assert a == expected
    return m, int(expected[0, 0])


for n in range(1, 13):
    q, N = factorial(n), factorial(n) + 1
    dd = trial_divisors(N)
    assert dd == [int(d) for d in divisors(N)]
    nonunit = [(d, N // d) for d in dd if 1 < d <= N // d]
    survivors = [(d, e) for d, e in nonunit if (d - e) % q == 0]
    expected = [(isqrt(N), isqrt(N))] if isqrt(N) ** 2 == N else []
    assert survivors == expected
    print(
        f"S_{n}: positive unordered nonunit dimension pairs={len(nonunit)}; "
        f"congruence survivors={survivors}"
    )

cyclic_cases = 0
for q in range(1, 65):
    for a in trial_divisors(q + 1):
        b = (q + 1) // a
        if not (2 <= a <= b):
            continue
        u, v = geometric_factors(q, a, b)
        expected = [2] + [1] * (q - 1)
        assert cyclic_convolution(u, v) == expected
        assert polynomial_product(u, v) == expected
        assert sum(u) == a and sum(v) == b
        cyclic_cases += 1
print(
    f"cyclic actual factors: {cyclic_cases} cases for 1<=q<=64; "
    "convolution=polynomial remainder"
)
for q, a, b in ((5, 2, 3), (24, 5, 5), (5040, 71, 71)):
    u, v = geometric_factors(q, a, b)
    assert u != v
    expected = [2] + [1] * (q - 1)
    assert cyclic_convolution(u, v) == expected
    assert polynomial_product(u, v) == expected
    if q <= 24:
        print(
            f"C_{q}: dims=({a},{b}), U_exponents={[i for i, x in enumerate(u) if x]}, "
            f"V_exponents={[i for i, x in enumerate(v) if x]}; U!=V"
        )
    else:
        print(f"C_{q}: dims=({a},{b}), U!=V; both exact products equal 1+regular")

total = 0
nonunit_groups = []
for q in range(1, 33):
    answers = burnside_factorizations(q)
    nonunit = [(d, e, a, b) for d, e, a, b in answers if d > 1 and e > 1]
    assert all(a == b for d, e, a, b in nonunit)
    assert len(nonunit) == (1 if q == 3 else 0)
    # Positive-augmentation units are 1, and also the quotient sign if q is even.
    assert len(answers) == (4 if q % 2 == 0 else 2) + (1 if q == 3 else 0)
    total += len(answers)
    if nonunit:
        nonunit_groups.append(q)
print(
    f"cyclic Burnside factors: complete positive-augmentation enumeration "
    f"1<=q<=32; {total} ordered factorizations; "
    f"nonunit groups={nonunit_groups}; all verified by orbit multiplication"
)

snf_cases = 0
for q in range(1, 17):
    # Representation ring of C_q, all irreducible degrees equal one.
    rep, N = diagonalize_representation_matrix([1] * q)
    actual = [abs(int(x)) for x in smith_normal_form(rep, domain=ZZ).diagonal()]
    assert actual == [1] * (q - 1) + [N]
    # Burnside ring of C_q, in the transitive-orbit basis.
    ds = trial_divisors(q)
    dim = [q // d for d in ds]
    burn = eye(len(ds))
    for j, d in enumerate(dim):
        burn[0, j] += d
    reduced = burn.copy()
    for i in range(1, len(ds)):
        reduced[0, :] = reduced[0, :] - dim[i] * reduced[i, :]
    expected = eye(len(ds))
    expected[0, 0] = N
    assert reduced == expected
    actual = [abs(int(x)) for x in smith_normal_form(burn, domain=ZZ).diagonal()]
    assert actual == [1] * (len(ds) - 1) + [N]
    snf_cases += 2
print(
    f"principal-ideal quotient matrices: {snf_cases} cases, 1<=q<=16; "
    "Smith algorithm=explicit integer row/column reduction"
)
print(
    "PASS: all computations exact; these are structural controls, not a Brown-index search"
)
```

**Observed output (exit status 0, empty standard error):**

```text
S_1: positive unordered nonunit dimension pairs=0; congruence survivors=[]
S_2: positive unordered nonunit dimension pairs=0; congruence survivors=[]
S_3: positive unordered nonunit dimension pairs=0; congruence survivors=[]
S_4: positive unordered nonunit dimension pairs=1; congruence survivors=[(5, 5)]
S_5: positive unordered nonunit dimension pairs=1; congruence survivors=[(11, 11)]
S_6: positive unordered nonunit dimension pairs=1; congruence survivors=[]
S_7: positive unordered nonunit dimension pairs=1; congruence survivors=[(71, 71)]
S_8: positive unordered nonunit dimension pairs=1; congruence survivors=[]
S_9: positive unordered nonunit dimension pairs=3; congruence survivors=[]
S_10: positive unordered nonunit dimension pairs=1; congruence survivors=[]
S_11: positive unordered nonunit dimension pairs=0; congruence survivors=[]
S_12: positive unordered nonunit dimension pairs=2; congruence survivors=[]
cyclic actual factors: 81 cases for 1<=q<=64; convolution=polynomial remainder
C_5: dims=(2,3), U_exponents=[0, 1], V_exponents=[0, 2, 4]; U!=V
C_24: dims=(5,5), U_exponents=[0, 1, 2, 3, 4], V_exponents=[0, 5, 10, 15, 20]; U!=V
C_5040: dims=(71,71), U!=V; both exact products equal 1+regular
cyclic Burnside factors: complete positive-augmentation enumeration 1<=q<=32; 97 ordered factorizations; nonunit groups=[3]; all verified by orbit multiplication
principal-ideal quotient matrices: 32 cases, 1<=q<=16; Smith algorithm=explicit integer row/column reduction
PASS: all computations exact; these are structural controls, not a Brown-index search
```


### 16.2 Universal integral Hankel certificates

**Input and independent methods.** The constructor covers all 80 pairs satisfying \(1\leq n\leq30\), \(1\leq m\leq n\), and \(m^2\equiv1\pmod n\), with \(t=(m^2-1)/n\). This finite range is one complete set of positive residue representatives; it is not a computational assertion about every unbounded \(m\). The all-parameter theorem is proved in §13.

Each constructed matrix is verified twice. First, plain Python integer row dot products are compared entry by entry with the factorial moment formula. Second, independently generated monic Laguerre coefficients give an integral triangular matrix \(U\); the transformed rows are checked with SymPy against \(D(I+tss^T)D\), where \(D=\operatorname{diag}(i!)\), and \(UC=D\) is checked separately. Orthogonality, denominator bounds, and integrality are also checked directly.

Integer square-root decisions are compared with an independently coded binary search. For \(1\leq n\leq30\) and \(0\leq t\leq10\), the program records 69 square and 261 nonsquare determinant factors. Those 261 negative decisions use the proved determinant obstruction; no exhaustive Gram search is claimed.

The eight separately constructed controls are \((n,t)=(4,6),(5,24),(7,720),(8,1),(12,2),(15,1),(65,3),(77,15)\). They include the known Brown cases, full-Hankel/core separations, and two nested recursions. The nonsolution \((6,120)\) is rejected. Only \(k=0,\ldots,4\) of the infinite rank-twelve family in §13.5 were numerically checked; its all-\(k\) conclusion is algebraic. The proof and program were independently reviewed and rerun by a second AI agent.

**Filename:** `pro09_full_hankel_gram.py`

**Exact command:**

```bash
python3 pro09_full_hankel_gram.py
```

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact integral Gram certificates for shifted factorial Hankel matrices."""

from functools import lru_cache
from math import comb, factorial, isqrt, lcm
import hashlib
import json

from sympy import Matrix, Rational, diag, eye, zeros


def signs(n):
    return Matrix([(-1) ** i for i in range(n)])


def reflection(n):
    s = signs(n)
    return eye(n) - Rational(2, n) * s * s.T


@lru_cache(None)
def tail_householder(d):
    """Orthogonal d^2 block; sends alternating signs to d*e_0."""
    assert d >= 2
    b = d * d
    s = signs(b)
    v = s.copy()
    v[0] -= d
    return eye(b) - Rational(1, d * (d - 1)) * v * v.T


def small_denominator_q(n, a):
    """Requires denom(a)^2 <= n; result denominator divides (n-1)!."""
    a = Rational(a)
    d = int(a.q)
    assert d * d <= n
    assert n % d == 0
    assert (2 * a + n * a * a).q == 1
    if d == 1:
        return eye(n)
    if d == 2:
        assert n % 4 == 0
        return diag(reflection(4), *[tail_householder(2)] * ((n - 4) // 4))
    q, k = divmod(n, d * d)
    assert q >= 1 and k >= d and k % d == 0
    r = k // d
    assert 1 <= r < d
    aprime = -a - Rational(2, k)
    assert int(aprime.q) <= r
    assert int(aprime.q) ** 2 < k
    head = reflection(k) * small_denominator_q(k, aprime)
    return diag(head, *[tail_householder(d)] * q)


def orthogonal_q(n, a):
    a = Rational(a)
    d = int(a.q)
    assert n % d == 0
    assert (2 * a + n * a * a).q == 1
    if d * d <= n:
        q = small_denominator_q(n, a)
        bound = factorial(n - 1)
    else:
        aprime = -a - Rational(2, n)
        assert int(aprime.q) <= n // d
        assert int(aprime.q) ** 2 < n
        q = reflection(n) * small_denominator_q(n, aprime)
        bound = factorial(n)
    den = lcm(*(int(x.q) for x in q))
    assert bound % den == 0
    assert q * q.T == eye(n)
    return q, den


def binary_sqrt(v):
    lo, hi = 0, v + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= v:
            lo = mid
        else:
            hi = mid
    return lo


def certificate(n, t):
    assert n >= 1 and t >= 0
    N = 1 + n * t
    m = isqrt(N)
    assert m == binary_sqrt(N)
    if m * m != N:
        return None
    a = Rational(m - 1, n)
    q, den = orthogonal_q(n, a)
    c = Matrix(n, n, lambda i, j: factorial(i) * comb(i, j) if j <= i else 0)
    s = signs(n)
    e = zeros(n, 1)
    e[0] = 1
    y = (c + a * e * s.T) * q
    assert all(v.q == 1 for v in y)
    y = [[int(y[i, j]) for j in range(n)] for i in range(n)]

    # First certificate validation: plain Python integer row dot products.
    for i in range(n):
        for j in range(n):
            want = factorial(i + j) + (t if i == j == 0 else 0)
            assert sum(y[i][k] * y[j][k] for k in range(n)) == want

    # Second validation: independently generated monic Laguerre coefficients.
    u = [
        [
            ((-1) ** (i + j) * factorial(i) // factorial(j) * comb(i, j))
            if j <= i
            else 0
            for j in range(n)
        ]
        for i in range(n)
    ]
    z = [[sum(u[i][k] * y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    zmat = Matrix(z)
    dd = diag(*[factorial(i) for i in range(n)])
    assert zmat * zmat.T == dd * (eye(n) + t * s * s.T) * dd
    assert Matrix(u) * c == dd
    return m, den, y


def main():
    complete_residue_cases = 0
    max_den = 1
    for n in range(1, 31):
        for m in range(1, n + 1):
            if (m * m - 1) % n:
                continue
            t = (m * m - 1) // n
            got, den, _ = certificate(n, t)
            assert got == m
            max_den = max(max_den, den)
            complete_residue_cases += 1
    print(
        f"PASS complete residues: n=1..30, 1<=m<=n, m^2=1 mod n; "
        f"cases={complete_residue_cases}; max_Q_denominator={max_den}"
    )

    positive = negative = 0
    for n in range(1, 31):
        for t in range(11):
            m = isqrt(1 + n * t)
            assert m == binary_sqrt(1 + n * t)
            if m * m == 1 + n * t:
                positive += 1
            else:
                negative += 1
    print(
        f"PASS square-decision controls: n=1..30, t=0..10; "
        f"positive={positive}; negative={negative}"
    )

    for n, t in [
        (4, 6),
        (5, 24),
        (7, 720),
        (8, 1),
        (12, 2),
        (15, 1),
        (65, 3),
        (77, 15),
    ]:
        m, den, y = certificate(n, t)
        core = m % n in {1 % n, (-1) % n}
        print(
            f"PASS n={n} t={t} m={m}: integral_Hankel=True; "
            f"integral_core={core}; Q_denominator={den}"
        )
        if n == 12 and t == 2:
            print("rank12_small_first_row=" + str(y[0]))
    assert certificate(6, 120) is None
    print("PASS n=6 t=120: nonsquare determinant factor 721, no integral Gram")

    f = factorial(12)
    m0 = 299622401
    for k in range(5):
        m = m0 + k * f
        assert (m * m - 1) % f == 0
        t = (m * m - 1) // 12
        assert t % factorial(11) == 0 and m % 12 == 5
        got, den, y = certificate(12, t)
        assert got == m
        raw = json.dumps(y, separators=(",", ":")).encode()
        digest = hashlib.sha256(raw).hexdigest()
        print(
            f"PASS factorial-divisible control k={k}: m={m}; "
            f"Q_denominator={den}; Gram_factor_sha256={digest}"
        )


if __name__ == "__main__":
    main()
```

**Observed output (exit status 0, empty standard error):**

```text
PASS complete residues: n=1..30, 1<=m<=n, m^2=1 mod n; cases=80; max_Q_denominator=42
PASS square-decision controls: n=1..30, t=0..10; positive=69; negative=261
PASS n=4 t=6 m=5: integral_Hankel=True; integral_core=True; Q_denominator=1
PASS n=5 t=24 m=11: integral_Hankel=True; integral_core=True; Q_denominator=1
PASS n=7 t=720 m=71: integral_Hankel=True; integral_core=True; Q_denominator=1
PASS n=8 t=1 m=3: integral_Hankel=True; integral_core=False; Q_denominator=4
PASS n=12 t=2 m=5: integral_Hankel=True; integral_core=False; Q_denominator=6
rank12_small_first_row=[0, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0]
PASS n=15 t=1 m=4: integral_Hankel=True; integral_core=False; Q_denominator=30
PASS n=65 t=3 m=14: integral_Hankel=True; integral_core=False; Q_denominator=60
PASS n=77 t=15 m=34: integral_Hankel=True; integral_core=False; Q_denominator=42
PASS n=6 t=120: nonsquare determinant factor 721, no integral Gram
PASS factorial-divisible control k=0: m=299622401; Q_denominator=6; Gram_factor_sha256=289afd5d528c25100d3059de3f7957b4fdab77849e23295af972230c4ccc2d4e
PASS factorial-divisible control k=1: m=778624001; Q_denominator=6; Gram_factor_sha256=da4fb01f335827615accb68fc907c56f63c97d7f1e8fc7eeed3cd80d7fc0b13a
PASS factorial-divisible control k=2: m=1257625601; Q_denominator=6; Gram_factor_sha256=fc60de1508c81562b6daf4222ad38f5083ad3cc4cea22fe201d26ba3c541775e
PASS factorial-divisible control k=3: m=1736627201; Q_denominator=6; Gram_factor_sha256=3b6fa04902d9631c7ed23624aa65691a2c2b13f91bb62e8197713548e4e4ef57
PASS factorial-divisible control k=4: m=2215628801; Q_denominator=6; Gram_factor_sha256=056f120792611b22e30824ff0e353eb76e59bb7edc347b282ee8a06558b7173e
```


### 16.3 Derivative gcds, valuations, reflection, and multiplier orders

**Input and independent methods.** For every \(1\leq n\leq5000\), method A uses the integer factorial/derivative recurrence and `math.gcd`. Method B forms reduced harmonic fractions, independently rebuilds each factorial with `math.factorial`, and uses a separately coded Euclidean algorithm. If \(H_n=A/B\) is reduced, then \(B\mid n!\) and \(\gcd(n!+1,n!H_n)=\gcd(n!+1,A)\). The methods agree at all 5000 indices. A sieve and exhaustive trial division independently enumerate the relevant primes.

The three exceptional witnesses are checked with full integers and separate modular products. Both \(v_p(n!+1)=1\) and \(v_p(h_n)=1\) are confirmed by nonzero residues divisible by \(p\) modulo \(p^2\). The second derivative-residue method uses a sum of modular inverses, independently of the integer derivative recurrence. Fermat quotient residues use full exponentiation versus repeated modular doubling; Wilson quotient residues use full factorials versus modular products.

Reflection is checked at all 4180 pairs \((p,n)\) with odd prime \(p\leq199\), \(1\leq n<p\). The lifted half-index identity is checked at all 14 cases in that prime range satisfying its prerequisite \(p\mid n!+1\), with \(n=(p-1)/2\).

For the multiplier-order formula, generic polynomial multiplication independently tests every basis vector of \(I\) for 21321 candidate residue classes, arising from 396 monic polynomials. The complete input range is degree \(r=1,\ldots,4\), \(m=1,\ldots,6\); for \(r\geq2\), the linear coefficient ranges from \(-2\) to \(2\) and every higher nonleading coefficient from \(-1\) to \(1\). Degree one uses \(Q=X+m^2\). The resulting multiplier cosets agree exactly with \(R+\mathbb Zg/d\). This finite comparison supports, but does not replace, the all-degree proof.

**Filename:** `pro09_derivative_checks.py`

**Exact command:**

```bash
python3 pro09_derivative_checks.py
```

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact PRO-09 derivative continuation; Python standard library only."""

from fractions import Fraction
from itertools import product
from math import factorial, gcd, isqrt

LIMIT = 5000


def euclid(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def prime_trial(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def primes_sieve(bound):
    a = bytearray(b"\x01") * (bound + 1)
    a[0:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if a[p]:
            a[p * p : bound + 1 : p] = b"\x00" * ((bound - p * p) // p + 1)
    return [p for p in range(2, bound + 1) if a[p]]


# Method A: integer derivative recurrence; math.gcd.
F, h = 1, 0
values_a = []
for n in range(1, LIMIT + 1):
    h, F = n * h + F, n * F
    values_a.append(gcd(F + 1, h))

# Method B: reduced harmonic fractions; independently rebuilt factorials;
# a separate Euclidean gcd.  If H=A/B in lowest terms, B divides n!,
# and gcd(n!+1,n!H)=gcd(n!+1,A).
H = Fraction(0)
values_b = []
for n in range(1, LIMIT + 1):
    H += Fraction(1, n)
    F = factorial(n)
    assert F % H.denominator == 0
    values_b.append(euclid(F + 1, H.numerator))
assert values_a == values_b

ps = primes_sieve(LIMIT + 1)
assert ps == [p for p in range(2, LIMIT + 2) if prime_trial(p)]
expected = {
    p - 1: p * p if p in (5, 13, 563) else p for p in ps if p > 2 and p - 1 <= LIMIT
}
extras = [(1755, 3511), (1777, 4007), (2229, 4007)]
expected.update(extras)
hits = {n: g for n, g in enumerate(values_a, 1) if g > 1}
assert hits == expected
print("gcd_scan n=1..5000: two exact methods agree at all 5000 indices")
print("nontrivial_gcd_count", len(hits))
print("boundary n=p-1: gcd=p, except p=5,13,563 where gcd=p^2")
print("nonboundary_extras", extras)
print("first_nonboundary_index", min(n for n, _ in extras))


def modular_factorial(n, modulus):
    out = 1
    for j in range(1, n + 1):
        out = out * j % modulus
    return out


def valuation(a, p):
    assert a != 0
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


# Check every reflection identity at every nonzero index for odd p<=199.
reflection_checks = 0
half_checks = 0
for p in primes_sieve(199)[1:]:
    fac, harm = [1], [0]
    for n in range(1, p):
        fac.append(fac[-1] * n % p)
        harm.append((harm[-1] + pow(n, -1, p)) % p)
    for n in range(1, p):
        r = p - 1 - n
        assert fac[n] * fac[r] % p == (-1) ** (r + 1) % p
        assert harm[n] == harm[r]
        a = (fac[n] + 1) % p == 0 and harm[n] == 0
        b = (fac[r] - (-1) ** r) % p == 0 and harm[r] == 0
        assert a == b
        reflection_checks += 1
    n = (p - 1) // 2
    q = (pow(2, p - 1, p * p) - 1) // p
    assert harm[n] == -2 * q % p
    if fac[n] == p - 1:
        A = (factorial(n) + 1) // p
        W = (factorial(p - 1) + 1) // p
        assert n % 2 == 1
        assert (W - 2 * A + 2 * q) % p == 0
        assert (A % p == 0) == ((W + 2 * q) % p == 0)
        half_checks += 1
print("reflection_identities p<=199:", reflection_checks, "pairs checked")
print(
    "half_index_quotient_identity p<=199:",
    half_checks,
    "cases with p dividing n!+1 checked",
)

# Witnesses: full integers versus independent modular products/inverse sums.
print("n p N_mod_p2 N_over_p_mod_p h_mod_p2 v_p_N v_p_h q2_mod_p W_mod_p")
for n, p in extras:
    assert prime_trial(p)
    F, h = 1, 0
    for j in range(1, n + 1):
        h, F = j * h + F, j * F
    assert F == factorial(n)
    N = F + 1
    residue = (modular_factorial(n, p * p) + 1) % (p * p)
    assert residue == N % (p * p)
    harm = sum(pow(j, -1, p) for j in range(1, n + 1)) % p
    assert harm == h * pow(F, -1, p) % p == 0
    harm_p2 = sum(pow(j, -1, p * p) for j in range(1, n + 1)) % (p * p)
    h_mod_p2 = modular_factorial(n, p * p) * harm_p2 % (p * p)
    assert h_mod_p2 == h % (p * p)
    assert h_mod_p2 % p == 0 and h_mod_p2 != 0
    vN, vh = valuation(N, p), valuation(h, p)
    assert vN == vh == 1
    q = ((2 ** (p - 1) - 1) // p) % p
    twopower = 1
    for _ in range(p - 1):
        twopower = 2 * twopower % (p * p)
    assert q == (twopower - 1) // p
    W = ((factorial(p - 1) + 1) // p) % p
    assert W == ((modular_factorial(p - 1, p * p) + 1) % (p * p)) // p
    print(n, p, residue, (N // p) % p, h_mod_p2, vN, vh, q, W)
assert factorial(5) + 1 == 11**2
q11 = ((2**10 - 1) // 11) % 11
W11 = ((factorial(10) + 1) // 11) % 11
assert (W11 + 2 * q11) % 11 == 0
print("known_solution n=5,p=11: q2_mod_p=", q11, "W_mod_p=", W11)


# Generic multiplication in Z[X]/Q, using coefficient arrays, ascending.
def multiply_mod(a, b, q):
    r = len(q) - 1
    c = [0] * (2 * r - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] += ai * bj
    for k in range(2 * r - 2, r - 1, -1):
        for j in range(r):
            c[k - r + j] -= c[k] * q[j]
    return c[:r]


def brute_multiplier_classes(m, q):
    # alpha*m in I makes alpha mod R represented by
    # alpha=(a1*x+...+a_(r-1)*x^(r-1))/m, 0<=ai<m.
    # Test multiplication by every Z-basis vector of I directly.
    r = len(q) - 1
    basis = [[m] + [0] * (r - 1)]
    basis += [[int(i == j) for i in range(r)] for j in range(1, r)]
    accepted = set()
    tested = 0
    for a in product(range(m), repeat=r - 1):
        tested += 1
        numerator = [0] + list(a)
        ok = True
        for b in basis:
            c = multiply_mod(numerator, b, q)
            if c[0] % (m * m) or any(t % m for t in c[1:]):
                ok = False
                break
        if ok:
            accepted.add(a)
    return accepted, tested


cases = residues = 0
for r in range(1, 5):
    for m in range(1, 7):
        coefficient_choices = (
            [()]
            if r == 1
            else (
                (h,) + tail
                for h in range(-2, 3)
                for tail in product(range(-1, 2), repeat=r - 2)
            )
        )
        for coeffs in coefficient_choices:
            q = [m * m] + list(coeffs) + [1]
            h = q[1]
            d = gcd(m, h)
            actual, checked = brute_multiplier_classes(m, q)
            # g_i=q_(i+1), and g/d has integer constant coefficient h/d.
            predicted = {
                tuple(((m // d) * t * q[i + 1]) % m for i in range(1, r))
                for t in range(d)
            }
            assert actual == predicted
            assert len(actual) == d
            cases += 1
            residues += checked
print(
    "multiplier_ring:",
    cases,
    "monic polynomials;",
    residues,
    "residue classes exhaustively checked; all agree with R+Z*g/d",
)
print("ALL CHECKS PASSED")
```

**Observed output (exit status 0, empty standard error):**

```text
gcd_scan n=1..5000: two exact methods agree at all 5000 indices
nontrivial_gcd_count 671
boundary n=p-1: gcd=p, except p=5,13,563 where gcd=p^2
nonboundary_extras [(1755, 3511), (1777, 4007), (2229, 4007)]
first_nonboundary_index 1755
reflection_identities p<=199: 4180 pairs checked
half_index_quotient_identity p<=199: 14 cases with p dividing n!+1 checked
n p N_mod_p2 N_over_p_mod_p h_mod_p2 v_p_N v_p_h q2_mod_p W_mod_p
1755 3511 12112950 3450 358122 1 1 0 3389
1777 4007 14465270 3610 6503361 1 1 1264 948
2229 4007 5389415 1345 769344 1 1 1264 948
known_solution n=5,p=11: q2_mod_p= 5 W_mod_p= 1
multiplier_ring: 396 monic polynomials; 21321 residue classes exhaustively checked; all agree with R+Z*g/d
ALL CHECKS PASSED
```


### 16.4 Globally irreducible square-root lifts with reducible reductions

**Input and independent methods.** The only factorial indices are \(n=5,7\). Direct exact factorization over \(\mathbb Q\) is compared with the independently implemented finite-field certificate in §15.2. The latter uses four fixed factorizations at \(p=3,7\), verifies their products by integer coefficient multiplication modulo \(p\), proves all eight factors irreducible by (25), and intersects the possible degrees of rational factors. Its polynomial Euclidean algorithm, modular powering, and prime-divisor calculation are written explicitly and do not call SymPy's finite-field factorization.

The discriminant identity is additionally checked by exact symbolic discriminants against the proved root-pair formula. The finite-field routine is challenged with a repeated factor, a product of distinct linear factors, and \(Y^2+1\), which is irreducible at \(3\) but reducible at \(5\). No bounded prime scan is used to infer all-prime reducibility; that part follows from the proof in §15.1.

**Filename:** `pro09_field_extension.py`

**Exact command:**

```bash
python3 pro09_field_extension.py
```

**Complete code:**

```python
#!/usr/bin/env python3
"""Exact certificates for two globally irreducible Brocard square-root lifts."""

from math import factorial, isqrt
import sympy as sp


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b, p):
    c = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] += v
    for i, v in enumerate(b):
        c[i] += v
    return trim([v % p for v in c])


def mul_int(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] += u * v
    return trim(c)


def rem(a, b, p):
    a = trim([v % p for v in a])
    b = trim([v % p for v in b])
    assert b
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b):
        c = a[-1] * inv % p
        k = len(a) - len(b)
        for j, v in enumerate(b):
            a[j + k] = (a[j + k] - c * v) % p
        a = trim(a)
    return a


def gcd_poly(a, b, p):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, rem(a, b, p)
    if not a:
        return []
    c = pow(a[-1], -1, p)
    return [(v * c) % p for v in a]


def pow_poly(a, k, f, p):
    b = [1]
    a = rem(a, f, p)
    while k:
        if k & 1:
            b = rem(mul_int(b, a), f, p)
        a = rem(mul_int(a, a), f, p)
        k //= 2
    return b


def prime_divisors(n):
    ans = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ans.append(n)
    return ans


def rabin(f, p):
    f = trim([v % p for v in f])
    d = len(f) - 1
    assert d >= 1 and f[-1] == 1
    x = rem([0, 1], f, p)
    if pow_poly([0, 1], p**d, f, p) != x:
        return False
    for ell in prime_divisors(d):
        h = add(pow_poly([0, 1], p ** (d // ell), f, p), [0, -1], p)
        if gcd_poly(f, h, p) != [1]:
            return False
    return True


def subset_sums(degrees):
    sums = {0}
    for d in degrees:
        sums |= {s + d for s in list(sums)}
    return sums


# Each coefficient list is in increasing degree. These four factorizations
# are fixed certificates, not outputs trusted from SymPy's finite-field code.
certificates = {
    (5, 3): [[1, -1, 0, 0, 0, 1], [-1, -1, 0, 0, 0, 1]],
    (5, 7): [[1, 0, 1], [-2, 0, 3, 0, 3, 0, -2, 0, 1]],
    (7, 3): [[1, 0, 1, 0, -1, 0, 1], [-1, 0, 1, 0, 0, 0, 0, 0, 1]],
    (7, 7): [[-1, 3, 2, 3, 0, 1, 3, 1], [1, 3, -2, 3, 0, 1, -3, 1]],
}

y = sp.symbols("y")
for n in (5, 7):
    f = [1]
    for j in range(1, n + 1):
        f = mul_int(f, [-j, 0, 1])
    f[0] += (-1) ** n
    expr = sum(c * y**i for i, c in enumerate(f))
    qq = sp.factor_list(expr)[1]
    assert len(qq) == 1 and qq[0][1] == 1
    assert sp.degree(qq[0][0], y) == 2 * n
    possible = set(range(1, 2 * n))
    for p in (3, 7):
        factors = certificates[n, p]
        product = [1]
        for factor in factors:
            assert rabin(factor, p)
            product = mul_int(product, factor)
        assert trim([v % p for v in product]) == trim([v % p for v in f])
        degrees = [len(factor) - 1 for factor in factors]
        possible &= subset_sums(degrees)
        print(
            f"n={n} p={p}: certified_irreducible_degrees={degrees}; "
            f"possible_Q_factor_degrees={sorted(possible)}"
        )
    assert not possible
    g = sp.prod(y - j for j in range(1, n + 1)) + (-1) ** n
    disc_g = int(sp.discriminant(g, y))
    disc_f = int(sp.discriminant(expr, y))
    assert disc_f == 4**n * (factorial(n) + 1) * disc_g**2
    assert isqrt(disc_f) ** 2 == disc_f
    print(
        f"n={n}: QQ_factorization and independent modular certificate agree; "
        "discriminant_formula=PASS; discriminant_square=True"
    )

# Controls for the standalone finite-field test: repeated and reducible inputs.
assert not rabin([1, 2, 1], 3)  # (y+1)^2
assert not rabin([-1, 0, 1], 7)  # (y-1)(y+1)
assert rabin([1, 0, 1], 3)  # y^2+1
assert not rabin([1, 0, 1], 5)  # (y-2)(y+2)
print(
    "PASS: 4 fixed modular factorizations, 8 factor certificates, "
    "2 rational irreducibility proofs, 4 finite-field negative/positive controls"
)
```

**Observed output (exit status 0, empty standard error):**

```text
n=5 p=3: certified_irreducible_degrees=[5, 5]; possible_Q_factor_degrees=[5]
n=5 p=7: certified_irreducible_degrees=[2, 8]; possible_Q_factor_degrees=[]
n=5: QQ_factorization and independent modular certificate agree; discriminant_formula=PASS; discriminant_square=True
n=7 p=3: certified_irreducible_degrees=[6, 8]; possible_Q_factor_degrees=[6, 8]
n=7 p=7: certified_irreducible_degrees=[7, 7]; possible_Q_factor_degrees=[]
n=7: QQ_factorization and independent modular certificate agree; discriminant_formula=PASS; discriminant_square=True
PASS: 4 fixed modular factorizations, 8 factor certificates, 2 rational irreducibility proofs, 4 finite-field negative/positive controls
```


## 17. Final assessment, new references, and verification limits

### 17.1 What the continuation changes

The initial square-lift classification is strengthened to a classification of **all** nonunit factorizations in both symmetric-group rings. Allowing different virtual factors cannot repair the failure at \(n=7\). The quotient-ring theorem gives a precise warning about a further loss of structure: despite detecting different factorization behavior, every such principal-ideal quotient is the same scalar ring \(\mathbb Z/(|G|+1)\).

The moment construction has now been pursued through the integral level. The all-parameter theorem proves that the full factorial Hankel lattice always has an integral square Gram realization when its shifted determinant is square. The proof retains the factorial rows and explicitly clears every rational denominator. It closes the full-Hankel route as an extra obstruction and supplies infinitely many controls showing why its conclusion does not descend to the core.

The polynomial algebra retains information that the cyclic cokernel discards. PRO-09-L15 identifies the entire multiplier ring attached to the canonical ideal, rather than only the size of its obstruction quotient. PRO-09-L17 gives an unconditional implication about a single Brown solution: if \(p=2n+1\) is prime and divides its square root, then its Wilson and Fermat quotients satisfy the stated congruence, and a derivative obstruction at \(p\) forces both classical prime conditions. The hypothesis \(p\mid m\) is essential.

The derivative scan's first nonboundary witness and the globally irreducible \(F_5,F_7\) are counterexamples to plausible auxiliary implications. They do not refute Brocard's proposed classification, and they do not justify assuming a property only at hypothetical new Brown indices.

### 17.2 Hostile review of the continued proofs

**Factorization is not cardinality.** The \(S_7/C_{5040}\) pair has identical order and identical numerical square, yet opposite answers for nonunit factorization. The integer-valued-character hypothesis is proved for \(S_n\) and explicitly fails in the cyclic controls. Augmentation \(\pm1\) is shown to imply a unit only under the factorization equation; no general assertion that augmentation detects units is made.

**Irreducible is not prime.** The principal-ideal quotient is computed explicitly. At \(S_7\), the irreducible element has quotient \(\mathbb Z/71^2\); the scalar \(71\) is a direct witness of nonprimality. Infinite examples at \(n=p-1\), \(p\geq7\), do not assume further Brown solutions.

**Rational orthogonality does not ordinarily give integrality.** The full-Hankel proof supplies the missing denominators. In the induction the head factor is \(R_kQ'\), with \(Q'\) bounded by \((k-1)!\); the resulting bound is \(k!\), which divides all later row factorials. Replacing the auxiliary bound by \(k!\) would create a genuine gap. The outside reflection is separately bounded by \(n!\). Parameters of either sign are allowed.

**The larger order needs the square constant term.** The nonreduced \(n=4\) case is covered by the multiplier identity but excluded from assertions about a number field's maximal order. Repeated roots at the three derivative witnesses do not by themselves imply nonmaximality. When \(d=1\), the computed multiplier ring is \(R\); that does not prove \(R\) is the maximal order.

**A square norm and a principal ideal square do not give an element square.** The \(n=5,7\) examples satisfy both conditions and have a square discriminant. Their square-root polynomials are globally irreducible, even though reducible at every prime. The report proves the global irreducibility by two exact methods and the all-prime assertion algebraically.

**Finite checks do not prove an unbounded classification.** The 5000-index derivative scan, the 80 Gram residue representatives, and the two field examples have their exact ranges stated. The all-index statements use written proofs. There is no inferred cutoff, no hidden floating-point decision, and no new Brocard search record.

**Review is limited.** Independent AI subtasks reviewed the main proof branches and cross-reviewed the critical extensions; the Gram proof and field certificate received a second audit and rerun. These are candidates pending independent mathematical review. No human referee or formal proof checker is claimed.

### 17.3 Strongest objection left and the next lemma

The strongest remaining objection is unchanged: no construction here supplies a property that is forced at every Brown solution and then excludes all sufficiently large factorial indices. The integral-Hankel theorem proves that one substantial candidate cannot do so, while \(n=7\) disproves the strongest symmetry lift. The field examples also prevent treating a square norm as a square element.

The next precise lemma remains **PRO-09-N1** from §8.4:
\[
\forall n\geq8\ \forall m\geq1,\qquad
m^2=n!+1\ \Longrightarrow\ m\equiv\pm1\pmod n.
\]
It is **unproved**. It is automatic for the prime-power classes explained there; the unresolved part is the compatibility of signs across different prime-power components. The new full-Hankel result cannot establish it, since full integrality is automatic while core integrality can fail even in an infinite family whose masses are multiples of \((n-1)!\). Any next proof must use the exact multiplier one in \(m^2-1=n!\), not only the inclusion \(n!\mid m^2-1\). A proof would be a restriction on one possible solution, still not a classification of Brown indices.

For the algebraic branch, the next concrete computation would be the order class of \(I\) and the residual unit squareclass, with the multiplier order fixed explicitly by L15. That computation has **not** been run here. The \(n=5,7\) controls must remain in any such test; a proposed principle that incorrectly turns them into square elements is already disproved.

### 17.4 Additional primary-source comparison

**[R13]** Dylan Johnston, Diego Martín Duro, and Dmitriy Rumynin (2025), “Global representation ring and Knutson Index,” *Communications in Algebra* **53**(11), 4793–4804. DOI: [10.1080/00927872.2025.2498055](https://doi.org/10.1080/00927872.2025.2498055); [arXiv:2403.18498](https://arxiv.org/abs/2403.18498); [primary published PDF](https://wrap.warwick.ac.uk/id/eprint/191039/2/Global%20representation%20ring%20and%20Knutson%20Index.pdf). **Consulted:** opening of §2 on the PDF's printed article p. 2, for the regular-element identity, and Lemma 3.1 on printed p. 4, for the triangular and injective mark map. These are background for §§12.1 and 12.5. No shifted factorization classification is attributed to the paper.

**[R14]** Richard Crandall, Karl Dilcher, and Carl Pomerance (1997), “A search for Wieferich and Wilson primes,” *Mathematics of Computation* **66**(217), 433–449. DOI: [10.1090/S0025-5718-97-00791-6](https://doi.org/10.1090/S0025-5718-97-00791-6); [author-hosted full text](https://math.dartmouth.edu/~carlp/PDF/paper111.pdf). **Consulted:** pp. 433–434, definitions and background. The historical large search in that paper was not rerun. The factorial reflection and half-index application in §14 are proved directly, without claiming priority or a current prime-search record.

**[R15]** Michael O. Rabin (1980), “Probabilistic Algorithms in Finite Fields,” *SIAM Journal on Computing* **9**(2), 273–280. DOI: [10.1137/0209024](https://doi.org/10.1137/0209024). **Consulted:** publisher metadata and abstract; an institution-hosted scan of the earlier report was accessible, but no original theorem/page is claimed as verified from that scan. The criterion actually read is Theorem 1 (“Rabin's test”) in the [official FLINT algorithm documentation](https://flintlib.org/doc/algorithms/polynomials/irreducibility.html), observed on 12 December 2026. Equation (25) and its proof are supplied here; the certificate code implements polynomial arithmetic directly and does not require FLINT.

The older sharp-character classification lead [R8] remains unverified and is still not a dependency. No priority claim is made for any reconstructed or AI-derived statement.

### 17.5 Final check record and project scope

- The only tracked deliverable is `docs/research/2026-12-12-pro-09-exact-structures.md`.
- The pinned base is **d3214ab3cca2a42008a472f947825ba8df06fa7b**. The first published checkpoint is **80a6d311a44c5b9c6caa2f84bcb77d2d5d571424**, verified on **research/pro-09-exact-structures**.
- The final prepublication read again found live main at **d3214ab3cca2a42008a472f947825ba8df06fa7b** and the research branch at the checkpoint above. The requested base ancestry is therefore verified by equality. The final update uses the checkpoint as its sole parent and expected old ref.
- The final assembly check uses a fresh directory, extracts all nine complete Python programs from this manuscript, executes them, and requires exit status zero, empty standard error, and exact agreement with every recorded output. Its actual outcome is recorded below after the run.
- Python 3.12.16 and SymPy 1.14.0 were already available. No software was installed.
- The repository consistency checker `python3 -I scripts/check.py` and the owner-workspace checker `python3 tools/check.py` were **not run**: the authenticated integration provided GitHub operations, while a complete shell checkout and the owner workspace were unavailable.
- No Lean source was produced. There was **no** pinned Lean build or axiom audit, and the manuscript is **not formally verified**.
- No official claim IDs, database rows, digests, shared indexes, Lean registrations, other tracked files, or main-branch commits were changed. Those tasks remain with the integrator.
- No ordinary abc, GRH, announced theorem, ineffective-to-effective conversion, or conjectural classification was used.
- The original Brocard classification and unconditional finiteness remain unresolved by this work.

**Final extraction outcome:** all nine extracted programs returned exit status **0**, produced **empty standard error**, and reproduced the captured standard output **exactly**. All five original code blocks matched the initial manuscript byte for byte; the four new blocks matched their separately executed source files. Python syntax checks, code-fence balance, and trailing-whitespace checks passed. The proofs received the independent AI reviews described above. These checks do not substitute for the unavailable project checker, independent human review, or formal verification.

The separate Git whitespace command produced no diagnostics. Its no-index comparison exit status was 1 because the file differs from an empty input; that exit status is not reported as zero.
