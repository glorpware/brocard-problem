# Rational target height and cubic descent in a full unit-residue fiber

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> [A4.37–51](../../branches/A-full-unit-descent.md) record TD1–15.
> For triples [A4.53](../../branches/A-unit-height.md) improves TD9 to
> $N<H^4$. For pairs at height at least two see
> [A4.75](../../branches/A-unit-constant.md), which gives
> $N<H^{(21+\sqrt{21})/6}$.

## 0. Reservation, outcome, and evidence status

**The Brocard--Ramanujan classification remains open.** This manuscript proves structural restrictions on the full unit-residue map used to study coprime factorizations of n!/4. It excludes no new Brown index and changes no certified finite range.

- Date: 14 December 2026.
- Author/model attribution: gpt-6-pro-web (AI).
- Branch: research/web-full-unit-triple-descent.
- Sole edited file: docs/research/web-full-unit-triple-descent.md.
- Base: live main at [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Initial reservation: [a13bce1b720fc909f87de8527b0b56acc1540250](https://github.com/glorpware/brocard-problem/commit/a13bce1b720fc909f87de8527b0b56acc1540250).
- Primary question: new structural direction **full-unit-triple-descent**, addressing the arbitrary-fiber question K125 and the fixed-constant-product extension K128.
- Background, not new claims: the definition of the full unit map, the pair criterion A4.3, and A4.18, A4.24--A4.36.
- Evidence: **AI-written mathematical deductions pending independent review**. Parallel AI audits are recorded below. They are not human review or formal verification. The TD labels are local to this manuscript; no shared registry entries are added.

The final principal conclusions are:

1. **Exact height extrema and a stronger triple obstruction.** The fifth-power image bound is sharpened in TD8 to the exact maximum \(M(H)=(H^2-H+1)(H^3-2H^2+3H-1)\), with a complete equality classification and singleton extremal fibers. For three assignments TD9 proves \(N^2<4H_N(t)^9\), improving the required height exponent from \(1/5\) to \(2/9\).
2. **An elliptic interpretation with nonperiodic dynamics.** A hypothetical triple gives two points on a smooth weighted Hesse cubic related by an explicitly defined automorphism. For the positive integer parameter \(d=D^3\alpha\beta\gamma\), that automorphism is an infinite-order translation when \(d\ge2\). The sole exceptional parameter \(d=1\) has order six.
3. **The endpoint cubic-recurrence bound.** TD10 removes the earlier epsilon loss and proves
   \[
   G<2^{(\sqrt5-1)/8}D^{(35-15\sqrt5)/2}B^{(3+\sqrt5)/2}.
   \]
   The power of D is optimal for the displayed abstract recurrence hypotheses at this fixed B exponent. Full exceptional triples satisfy the slightly stronger D exponent \(13/\lambda^3\), where \(\lambda=(3+\sqrt5)/2\), because they obey an additional arithmetic restriction.
4. **Exact arithmetic reconstruction and a separate conditional exclusion.** TD13 reduces the six changed-block congruences to one cyclic congruence. TD14 determines the only possible constant product D from the six nonconstant products: one modular inverse must divide their lattice index. Under ordinary integer abc, TD15 gives a radical lower bound for any triple and excludes all triple fibers for sufficiently large factorial inputs, with an explicit cutoff in the unspecified abc constant. This conditional auxiliary exclusion does not classify Brocard solutions.

TD1--TD14 are unconditional under their displayed arithmetic hypotheses. TD15 alone assumes the ordinary integer abc inequality, with its quantifiers and constant stated explicitly. No announced theorem, GRH, conjectural numerical value of an abc constant, or finite Brocard search is used. No Lean, research code, experiments, numerical enumeration, or counterexample search was performed. The explicit sharpness families and the finitely many algebraic cases in a torsion proof are proved symbolically. Sections 11--16 contain the completed continuation and supersede the earlier handoff where indicated.

The special target relevant to Brocard is exactly 1. It already has at most two assignments, one empty. The new general height theorem isolates that target as an exception; it does not eliminate it.

## 1. Definitions and the complete pair criterion

Let
\[
N=\prod_{i=1}^{s}F_i>1,\qquad F_i>1,
\]
where the integer blocks \(F_i\) are pairwise coprime. A binary assignment gives
\[
b=\prod_{y_i=1}F_i,\qquad a=N/b,\qquad \gcd(a,b)=1.
\]
Its full unit target \(\Phi(y)\) is the unique
\(t\in(\mathbb Z/N\mathbb Z)^\times\) such that
\[
t\equiv b\pmod a,\qquad ta\equiv-1\pmod b.                 \tag{1.1}
\]
An empty modulus imposes no condition. This is the Chinese remainder form of the coordinate definition in [A4]. At a block assigned to a the coordinate is b; at a block assigned to b it is \(-a^{-1}\).

Complementation interchanges a and b and sends the target to
\[
t\longmapsto-t^{-1}.                                      \tag{1.2}
\]

For two assignments with \(b_1<b_2\), let G, B, C be respectively the products of blocks gained, lost, and unchanged. Then
\[
N=GBC,\quad \gcd(G,B)=\gcd(G,C)=\gcd(B,C)=1,\quad G>B.
\]
Write their factor pairs as
\[
(a_1,b_1)=(GV,BU),\qquad (a_2,b_2)=(BV,GU),\qquad UV=C.
\]
Comparing the two targets on unchanged, gained, and lost blocks gives the exact equivalence
\[
\Phi(y_1)=\Phi(y_2)
\quad\Longleftrightarrow\quad
\begin{cases}
C\mid G-B,\\
G\mid1+CB^2,\\
B\mid1+CG^2.
\end{cases}                                                \tag{1.3}
\]
For example, on a gained block the ratio of the new coordinate to the old one is \(-1/(B^2C)\); on a lost block it is \(-G^2C\). This proves both necessity and sufficiency. The criterion is existing A4.3, reproduced to fix conventions.

## 2. An optimal obstruction from rational target height

For a unit target t define
\[
H_N(t)=
\min_{\substack{u,v\in\mathbb Z\setminus\{0\}\\
\gcd(u,v)=1,\ \gcd(v,N)=1\\
u\equiv tv\pmod N}}
\max(|u|,|v|).                                             \tag{2.1}
\]
Such representatives exist, for example with denominator 1. Since t is a unit, each representative in (2.1) also satisfies \(\gcd(u,N)=1\). The height-one targets are exactly 1 and -1.

### TD1. Fifth-power height theorem

Suppose an assignment with factors \(a,b\) realizes a target represented by \(u/v\) as in (2.1). If
\[
H=\max(|u|,|v|)\ge2,
\]
then
\[
\boxed{N<H^5.}                                            \tag{2.2}
\]

Consequently, for every coprime block system,
\[
\boxed{\operatorname{im}\Phi\cap
 \{t:H_N(t)\le N^{1/5}\}=\{1,-1\}.}                        \tag{2.3}
\]
The two classes coincide when \(N=2\).

**Proof.** By (1.1), membership is equivalent to
\[
u\equiv vb\pmod a,\qquad ua\equiv-v\pmod b.
\]
Reducing at a and b separately gives the equivalent single divisibility
\[
N\mid u^2a-v^2b+uv.
\]
Thus
\[
K=\frac{u^2a-v^2b+uv}{N}\in\mathbb Z.                     \tag{2.4}
\]

If \(K=0\), reduction modulo u gives \(u\mid v^2b\). Primitivity and \(\gcd(u,N)=1\) imply \(|u|=1\). Reduction modulo v likewise gives \(|v|=1\). Hence \(K\ne0\) under the height hypothesis.

The transformation
\[
(a,b,u,v)\longmapsto(b,a,-v,u)
\]
preserves all hypotheses and changes K to -K. We may therefore take \(K>0\). Simultaneous negation of u and v then permits \(v>0\).

Equation (2.4) gives
\[
a(u^2-Kb)=v(vb-u).
\]
Since \(\gcd(a,v)=1\), there is an integer e with
\[
Kb=u^2-ve,\qquad ae=vb-u.                                 \tag{2.5}
\]
It cannot be zero: \(e=0\) would give \(u=vb\), hence \(v=1\) by primitivity and \(u=b=1\) by \(\gcd(u,N)=1\).

If \(e<0\), put \(f=-e\ge1\). Then \(af=u-vb>0\), so u is positive and
\[
N=\frac{b(u-vb)}f
 \le b(u-vb)\le\frac{u^2}{4v}\le\frac{H^2}4<H^5.
\]

If \(e>0\), the first equation of (2.5) gives \(b<u^2\). Put \(U=|u|\). The second gives \(a\le vb+U\), whence
\[
N\le vb^2+Ub<vU^4+U^3.                                  \tag{2.6}
\]
Primitivity and \(H\ge2\) imply \(U\ne v\). If \(U=H\), then
\[
vU^4+U^3\le(H-1)H^4+H^3
=H^5-H^4+H^3<H^5.
\]
If \(v=H\), then \(U\le H-1\) and
\[
HU^4+U^3\le HU^3(U+1)\le H^2(H-1)^3<H^5.
\]
This proves (2.2). Empty and all-one assignments realize 1 and -1; (2.3) follows. \(\square\)

The exponent five has a concrete origin. Once the nonzero quotient K has been normalized to be positive, either the factorization is already small, or (2.5) forces \(b<u^2\) and \(a<vu^2+|u|\). Their product has scale at most the fifth power of the representative height.

### TD2. Sharpness for image membership

For every integer \(h\ge3\), put
\[
u=h,\quad v=h-1,\quad
b=h^2-h+1,\quad
a=h^3-2h^2+h-1,\quad N_h=ab.                              \tag{2.7}
\]
Use a and b themselves as the two blocks. Then the target
\(t_h\equiv u/v\pmod{N_h}\) is attained, is not 1 or -1, and
\[
\boxed{H_{N_h}(t_h)=h,\qquad (h-1)^5<N_h<h^5.}             \tag{2.8}
\]

**Proof.** Both factors exceed one. The identities
\[
b=u^2-v=uv+1,\qquad a=vb-u=uv^2-1
\]
give \(\gcd(a,b)=\gcd(uv,ab)=1\). Explicitly, reduce b modulo u and v, and a modulo u and v; the residues are respectively \(-v,u^2,-v^2,-u\), all units at the relevant prime divisors. Also \(\gcd(a,b)=\gcd(u,b)=1\).

The equalities
\[
u-vb=-a,\qquad ua+v=(uv-1)b
\]
prove membership through (1.1). Equivalently \(K=e=1\) in (2.4)--(2.5).

The target cannot be 1 or -1, since that would make \(N_h\) divide 1 or \(2h-1\), whereas \(N_h>2h-1\). Direct expansion gives
\[
N_h=h^5-3h^4+4h^3-4h^2+2h-1,
\]
\[
N_h-(h-1)^5=h\bigl(2(h-1)^3-1\bigr)>0.
\]
The upper bound follows also from \(a<h^3,b<h^2\).

The displayed representative has height h. A representative of height \(2\le H\le h-1\) would contradict TD1 and \(N_h>(h-1)^5\); height one was excluded. Thus its minimum height is exactly h. \(\square\)

In particular \(N_h/H_{N_h}(t_h)^5\to1\). No smaller power of H, even with a fixed multiplicative constant, can replace \(H^5\) in a universal image-membership bound. This family contains single image points. It is not a family of triples or factorial inputs.

### The exceptional targets and the exact Brocard connection

For \(t=1\), use \(u=v=1\) in (2.4). The condition is
\[
N\mid a-b+1.
\]
Since \(ab=N\), its only possible multiples in the permitted interval are 0 and N. The value N forces \(b=1,a=N\); the value 0 forces \(b=a+1\). Strict monotonicity of \(b-N/b\) proves uniqueness of the latter pair. Complementation gives the analogous statement for -1. Therefore
\[
|\Phi^{-1}(t)|\ge3\quad\Longrightarrow\quad
H_N(t)>N^{1/5}.                                           \tag{2.9}
\]

For \(N=n!/4\), \(n\ge4\), using complete prime-power blocks, a nonempty assignment at target 1 is equivalent to
\[
ab=N,\qquad b-a=1,
\]
and hence to
\[
n!+1=(2a+1)^2.
\]
Thus the remaining Brocard case is exactly the zero quotient \(K=0\) deliberately separated in the proof of TD1. The theorem proves that every fixed rational target other than \(\pm1\), whenever its numerator and denominator are units modulo N, disappears from the full image once N reaches the fifth power of its height. It does not prove the analogous statement for 1.

## 3. A weighted Hesse cubic attached to a triple

Assume three distinct assignments share one full target and are ordered by \(b_1<b_2<b_3\). Let \(p_i\) be the product of blocks where word i alone is one, \(q_i\) the product where it alone is zero, and D the product of blocks where all three agree. Empty products are 1. These seven positive integers are pairwise coprime and
\[
N=D\,p_1p_2p_3q_1q_2q_3.
\]
If U is the common all-one factor, then
\[
b_i=U p_iq_jq_k\quad(\{i,j,k\}=\{1,2,3\}).
\]
This common factor cancels from every comparison and ratio below.
For a pair \(i<j\), with k the remaining index, put
\[
G_{ij}=p_jq_i,\quad B_{ij}=p_iq_j,\quad C_{ij}=Dp_kq_k.
\]
By (1.3), the positive integers
\[
\alpha=\frac{G_{12}-B_{12}}{C_{12}},\quad
\beta=\frac{G_{23}-B_{23}}{C_{23}},\quad
\gamma=\frac{G_{13}-B_{13}}{C_{13}}
\]
satisfy
\[
\begin{aligned}
p_2q_1-p_1q_2&=D\alpha p_3q_3,\\
p_3q_2-p_2q_3&=D\beta p_1q_1,\\
p_3q_1-p_1q_3&=D\gamma p_2q_2.
\end{aligned}                                             \tag{3.1}
\]

### TD3. Smooth cubic and exact translation correspondence

Put \(A=\alpha\beta\gamma\). The two points
\[
P=(p_1:p_2:p_3),\qquad Q=(q_1:q_2:q_3)
\]
lie on the smooth genus-one curve
\[
\mathcal C:\quad
\beta X^3-\gamma Y^3+\alpha Z^3-D^2A XYZ=0.                \tag{3.2}
\]
The bilinear equations (3.1) define an automorphism
\(\sigma_D:\mathcal C\to\mathcal C\), with
\[
\sigma_D(P)=Q,\qquad \sigma_D^{-1}=\sigma_{-D}.             \tag{3.3}
\]
It has no geometric fixed point and therefore is a translation after choosing an origin.

**Proof.** Consider
\[
K_D(P)=
\begin{pmatrix}
D\beta p_1&-p_3&p_2\\
p_3&-D\gamma p_2&-p_1\\
-p_2&p_1&D\alpha p_3
\end{pmatrix}.
\]
Equations (3.1) are \(K_D(P)Q=0\), and expansion gives
\[
\det K_D(P)
=D(\beta p_1^3-\gamma p_2^3+\alpha p_3^3-D^2A p_1p_2p_3).
\]
Thus P lies on (3.2). Swapping P and Q changes D to -D in the bilinear equations, so Q lies on the same cubic.

A singular point with one zero coordinate would have all coordinates zero by the derivative equations. At a point with no zero coordinate, multiplying those derivative equations gives
\[
D^6A^2=-27,
\]
which is impossible for positive D and A. Thus the cubic is smooth.

On this cubic the matrix has rank exactly two. Rank at most one would make all cofactors vanish, hence all partial derivatives of its determinant vanish, contradicting smoothness. Its kernel line is therefore a morphism to the projective plane, described by nonvanishing cofactor charts. The swapped equations show that its image is on \(\mathcal C\) and that \(\sigma_{-D}\) is its inverse.

If Q were proportional to P, the cross-product equations
\[
P\times Q=-D(\beta p_1q_1,-\gamma p_2q_2,\alpha p_3q_3)
\]
would force every coordinate of P to vanish. Hence there is no fixed point.

For completeness, an automorphism of an elliptic curve, after choosing an origin over an algebraic closure, has the form \(R\mapsto u(R)+T\), where u preserves the origin [S, III.4.7--4.8]. If \(u\ne1\), the nonzero endomorphism \(1-u\) is surjective and provides a fixed point. Thus \(u=1\), proving the translation assertion. \(\square\)

On the positive-coordinate chart an explicit formula is
\[
\sigma_D(P)=
\bigl(
p_1p_2+D\alpha p_3^2:
p_2^2+D^2\alpha\beta p_1p_3:
p_2p_3-D\beta p_1^2
\bigr).                                                   \tag{3.4}
\]
These coordinates come from a cross product of two independent rows in an equivalent matrix for (3.1). Other cofactor charts cover the possible base points of this particular coordinate formula; the intrinsic automorphism has none. For an actual positive Q, (3.4) in particular forces
\[
p_2p_3>D\beta p_1^2.
\]
The first two coordinates are already positive. Clearing denominators or dividing by the common gcd in (3.4) is necessary before interpreting the resulting coordinates as block products.

### Exact arithmetic conditions that the cubic alone omits

The following converse makes the loss of information explicit. Start with positive pairwise coprime integers
\[
D,p_1,p_2,p_3,q_1,q_2,q_3
\]
and positive integers \(\alpha,\beta,\gamma\) satisfying (3.1). For each \(i<j\), impose additionally
\[
G_{ij}\mid1+C_{ij}B_{ij}^{\,2},\qquad
B_{ij}\mid1+C_{ij}G_{ij}^{\,2}.                            \tag{3.5}
\]
Then these data yield three distinct assignments in one full unit fiber: take every nonunit among the seven factors as a block, put D in the all-zero class, and use the six indicated singleton-one/singleton-zero patterns. Equations (3.1) make the \(b_i\) strictly ordered; (1.3) and (3.5) prove equality of every target coordinate.

Conversely, any actual triple yields precisely these conditions, with the seven products formed from the original blocks. For a prescribed block system, each product must also be a union of whole prescribed blocks. The genus-one equation alone does not enforce (3.5), coprimality, or that union condition.

## 4. The translation has infinite order

### TD4. Explicit order theorem

Set
\[
d=D^3\alpha\beta\gamma.
\]
For positive integer parameters, the automorphism in TD3 has infinite order whenever \(d\ge2\). When \(d=1\), it has exact order six.

**Normalization.** Choose cube roots
\[
c_1^3=\beta,\quad c_2^3=-\gamma,\quad c_3^3=\alpha,
\quad k=-Dc_1c_2c_3.
\]
Then \(k^3=d\). The change
\[
(x,y,z)=(c_1X,c_2Y,c_3Z)
\]
takes (3.2) to
\[
H_k:\quad x^3+y^3+z^3+k^2xyz=0.                           \tag{4.1}
\]
The bilinear correspondence becomes
\[
\mathbf x\times\mathbf y
 =k(\mathbf x\circ\mathbf y),
\]
where the second product is coordinatewise. With origin
\(O=(1:-1:0)\), its value at O is \((1:-1:-k)\).

The point O is a flex: its tangent is
\(3(x+y)-k^2z=0\), and substitution into (4.1) leaves a nonzero multiple of \(z^3\). Hence the translation identified in TD3 is by \((1:-1:-k)\). This normalization belongs to the classical Hesse pencil [HD, Section 2]. It is also the bilinear point correspondence for the parameters \(S(1,-1,-k)\) of a three-dimensional Sklyanin algebra [RW, (1.3)--(1.5)]. No theorem about those noncommutative algebras is used here.

**A rational integral model.** Put
\[
E_d:\quad
Y^2=X^3-27d^2(d^2-216)X
 +54d^2(d^4+540d^2-5832).                                \tag{4.2}
\]
Its discriminant is
\[
\Delta(E_d)=-2^{12}3^{12}d^4(d^2+27)^3\ne0.
\]
For \(u_0=3(x+y)-k^2z\), the formulas
\[
\begin{aligned}
X&=-12k^2(d^2+27)\frac z{u_0}-9d^2,\\
Y&=-108d(d^2+27)\frac{x-y}{u_0}
\end{aligned}                                             \tag{4.3}
\]
give an isomorphism of (4.1) with (4.2), over the cube-root extension, sending O to infinity.

Here is a check of the normalization. On \(z\ne0\), write
\(s=(x+y)/z\), \(w=(x-y)/z\), and \(u=3s-k^2\). Equation (4.1) becomes
\[
u w^2=-\frac{u^3+6k^2u^2+9k^4u+4(k^6+27)}{27}.
\]
Setting \(x_0=-12(k^6+27)/u\), then
\(X=k^2x_0-9d^2\) and \(Y=9dx_0w\), gives (4.2). These substitutions have rational inverses on their open domains, and extend over the smooth projective curves. They also give (4.3).

The points \((1:-1:\pm k)\) map to
\[
\pm T_d,\qquad
T_d=(3d^2+324,\;216(d^2+27)).                              \tag{4.4}
\]
Thus our oriented correspondence is translation by \(-T_d\). An isomorphism over the finite extension suffices for its order; no unproved identification of the rational Jacobian is needed.

**Infinite order.** We use the integrality part of Lutz--Nagell: on a nonsingular equation \(Y^2=X^3+aX+b\) with \(a,b\in\mathbb Z\), a nonidentity rational torsion point has integral coordinates [S, VIII.7.2(a)]. This statement does not require the displayed equation to be minimal.

The chord-and-tangent formulas give
\[
2T_d=(81-6d^2,\;27(d^2+27)),                              \tag{4.5}
\]
\[
3T_d=(3d^2+36,\;216(1-d^2)).                              \tag{4.6}
\]
Suppose \(d\ge2\) and \(T_d\) is torsion. The tangent slope at \(3T_d\) is
\[
\mu=-15-\frac{24}{d^2-1}.
\]
Its y-coordinate is nonzero, so \(6T_d\) is finite. Since
\[
X(6T_d)=\mu^2-2X(3T_d)
\]
would be integral, \(\mu\) must be an integer. Therefore \(d^2-1\mid24\), leaving only \(d=2,3,5\).

For even d, including 2, doubling (4.5) gives
\[
X(4T_d)=\frac{9d^4+210d^2+81}{4},
\]
which is not integral because the numerator is \(1\bmod4\). The point \(4T_d\) is finite since (4.5) has nonzero y-coordinate.

For \(d=5\), the joining slope of \(2T_d\) and \(3T_d\) is
\[
-27-\frac{192}{d^2-5},
\]
which is nonintegral. Their x-coordinates are distinct, so the finite point \(5T_d\) has nonintegral x-coordinate.

For \(d=3\), the formulas give
\[
3T_3=(63,-1728),\qquad 4T_3=(675,-18468).
\]
Their joining slope is \(-465/17\); hence \(7T_3\) has nonintegral x-coordinate. These contradictions prove infinite order for every \(d\ge2\).

For \(d=1\), (4.6) gives \(3T_1=(39,0)\), a nonidentity point of order two; \(T_1\) is not itself of order two. Its order is exactly six. \(\square\)

In particular, for \(d\ge2\) every geometric orbit of \(\sigma_D\) is infinite: a repeated point would give a nonzero torsion multiple of \(T_d\). If the original cubic has a rational point, its rational automorphism already generates infinitely many rational points there. This is a limitation as well as a structural description. The existence of the cubic cannot be turned into a finite-point contradiction without retaining the arithmetic conditions (3.5).

For factorial prime-power blocks at \(n\ge8\), the existing reciprocity argument A4.20 gives \(D>1\). Thus any hypothetical triple in that setting belongs to the infinite-order case. This last specialization uses A4.20, not a new proof of its reciprocity statement.

## 5. An exact cubic recurrence in the exceptional branch

We now give a result in explicitly stated integer variables. It is independent of the elliptic interpretation and of any claim that its recurrence preserves full assignments.

Assume
\[
D\ge2,\qquad B,G,r,q\in\mathbb Z_{>0},\qquad
\gcd(B,G)=\gcd(B,D)=\gcd(G,D)=1,
\]
\[
rG=B^3-D,\qquad qB=r^3-D^2.                              \tag{5.1}
\]
These are the exceptional-case identities from A4.25 and A4.31, where \(h=D\) and the middle certificate satisfies \(s=r^2\). For the abstract result here, (5.1) is the entire starting assumption. It immediately implies
\[
B<r^3,\qquad G<B^{8/3}.                                  \tag{5.2}
\]

Let \(F_0=0,F_1=1\) be the Fibonacci sequence. Define
\[
a_0=1,\quad a_1=2,\quad a_{i+1}=3a_i-a_{i-1},
\quad a_i=F_{2i+1},
\]
and
\[
\varepsilon_0=\varepsilon_1=1,\qquad
\varepsilon_{i+1}=-\varepsilon_i\varepsilon_{i-1}.
\]
The signs have period \(+,+,-\). Starting with
\[
X_{-1}=G,\quad X_0=B,\quad X_1=r,
\]
define successive quotients by
\[
\boxed{X_{i-1}X_{i+1}=X_i^3-\varepsilon_iD^{a_i}.}        \tag{5.3}
\]
In particular,
\[
X_2=q,\qquad
X_3=\frac{q^3+D^5}{r},\qquad
X_4=\frac{X_3^3-D^{13}}q.
\]

### TD5. Integrality without termination

Every term of (5.3) is a nonzero integer and
\[
\gcd(X_i,D)=\gcd(X_i,X_{i+1})=1
\]
with absolute values understood in gcds. Terms need not remain positive.

**Proof.** The first two equations are (5.1), and their coprimalities follow by reduction modulo B, G, and primes dividing D. The first continuation uses the equations at indices 0 and 1 to produce \(X_3\). Suppose two consecutive recurrence equations have been established. Modulo \(X_i\) they give
\[
X_{i-1}^3\equiv\varepsilon_{i-1}D^{a_{i-1}},\qquad
X_{i-1}X_{i+1}\equiv-\varepsilon_iD^{a_i}.
\]
Cube the latter and use the former, canceling units. The result is
\[
X_{i+1}^3\equiv
-\varepsilon_i\varepsilon_{i-1}
D^{3a_i-a_{i-1}}
=\varepsilon_{i+1}D^{a_{i+1}}
\pmod{X_i}.
\]
Thus the next quotient is integral.

Reducing the recurrence modulo each prime dividing D preserves coprimality to D. A prime dividing two adjacent terms would then divide D, a contradiction. A zero numerator would imply \(X_i^3=\varepsilon_iD^{a_i}\), impossible because \(D>1\), \(a_i>0\), and \(\gcd(X_i,D)=1\). This completes the induction. \(\square\)

The nonzero conclusion is specific to \(D>1\). The existing \(D=1\) descent has separate termination and parity issues and a stronger bound \(G<2^{7/34}B^{89/34}\) [G]. It is not covered or improved by TD5.

### TD6. Explicit bounds at any fixed depth

For \(k\ge2\), put
\[
e_k=\frac{F_{2k+2}}{F_{2k}}.
\]
If
\[
B\ge(4D^{a_k})^{3^k},                                    \tag{5.4}
\]
then
\[
\boxed{G<4B^{e_k}.}                                      \tag{5.5}
\]

**Proof.** Every neighboring quotient is a nonzero integer, so
\[
|X_{j-1}|\le |X_j|^3+D^{a_j}.                             \tag{5.6}
\]
Induction using (5.4) gives, for \(0\le j\le k\),
\[
|X_j|\ge
\frac{B^{1/3^j}}{2^{(1-3^{-j})/2}}
>
\frac{B^{1/3^j}}{\sqrt2}
>2D^{a_k}.                                                \tag{5.7}
\]
At an induction step the preceding lower bound is greater than \(2D^{a_j}\), so (5.6) gives \(|X_j|^3>|X_{j-1}|/2\). The geometric sum of the powers of \(1/3\) yields the denominator in (5.7).

The positive starting terms and (5.7) make each term through \(X_k\) positive. Put \(L_j=\log X_j\). For \(0\le j<k\),
\[
L_{j+1}=3L_j-L_{j-1}+\delta_j,\qquad
\delta_j=\log\left(1-\frac{\varepsilon_jD^{a_j}}{X_j^3}\right),
\quad |\delta_j|<\log2.
\]
Solving this finite linear recurrence gives
\[
L_k=F_{2k+2}\log B-F_{2k}\log G+
\sum_{j=0}^{k-1}F_{2(k-j)}\delta_j.
\]
Since \(\sum_{h=1}^kF_{2h}=F_{2k+1}-1=a_k-1\) and \(L_k>0\),
\[
G<2^{(a_k-1)/F_{2k}}B^{e_k}<4B^{e_k}.
\]
The final inequality follows from \(a_k<2F_{2k}\). \(\square\)

Define
\[
\alpha_k=\frac83-e_k,\quad
M_k=a_k3^k\alpha_k,\quad
C_k=4^{1+3^k\alpha_k}.
\]
Below the threshold (5.4), use (5.2); above it, use TD6. This proves the uniform bound
\[
\boxed{G<C_kD^{M_k}B^{e_k}\qquad(k\ge2).}                 \tag{5.8}
\]
Here \(\alpha_k\ge0\), including \(\alpha_2=0\).

Writing
\[
\lambda=\frac{3+\sqrt5}{2},
\]
the Fibonacci formula gives
\[
e_k=\lambda+\frac{\sqrt5}{\lambda^{2k}-1}.
\]
Hence for every \(\epsilon>0\), choosing an integer \(k\ge2\) with \(e_k<\lambda+\epsilon\) makes (5.8) the explicit statement
\[
\boxed{G<C_\epsilon D^{M_\epsilon}B^{\lambda+\epsilon}},
\quad C_\epsilon=C_k,\quad M_\epsilon=M_k.                \tag{5.9}
\]
The constants are not uniform in \(\epsilon\) as it tends to zero.

### TD7. A simpler finite threshold

Under (5.1), if
\[
B\ge2D^{104},
\]
then
\[
\boxed{G<B^{55/21}.}                                     \tag{5.10}
\]

**Proof.** Put \(w=(q^3+D^5)/r=X_3>0\). TD5 gives
\[
q\mid w^3-D^{13}.
\]
If \(q<D^{13}\), then
\[
B<\frac{r^3}{q}\le\frac{(q^3+D^5)^3}{q}
=q^8+3D^5q^5+3D^{10}q^2+\frac{D^{15}}q<2D^{104}.
\]
For the last inequality, the first term is less than \(D^{104}\), and the sum of the other three is at most
\(3D^{70}+3D^{36}+D^{15}<D^{104}\) for \(D\ge2\).

Thus \(q\ge D^{13}\). The integer \(w^3-D^{13}\) is nonzero by coprimality to D. If negative, its absolute value is smaller than q, which contradicts divisibility. Therefore \(w^3\ge q+D^{13}\).

For \(q\ge D\), \(D\ge2\), expansion gives
\[
(q^3+D^5)^3<q^8(q+D^{13}).
\]
After canceling \(q^9\) and dividing by \(D^5q^6\), it suffices that
\[
3+\frac{3D^5}{q^3}+\frac{D^{10}}{q^6}
\le3+3D^2+D^4<D^{10}\le D^8q^2.
\]
Consequently \(r^3<q^8\), and
\[
B<r^3/q<r^{21/8},\qquad G<B^3/r<B^{55/21}.
\]
\(\square\)

## 6. Consequences and their exact quantifiers

For every fixed \(D\ge2\) and every \(\epsilon>0\), TD6 gives
\[
G<B^{\lambda+\epsilon}
\]
once B exceeds an explicit threshold. Choose k with \(e_k\le\lambda+\epsilon/2\) and take
\[
B\ge\max\{(4D^{a_k})^{3^k},\,4^{2/\epsilon}\}.
\]

More generally, consider any sequence satisfying (5.1), with \(B\to\infty\) and \(\log D=o(\log B)\). Taking logarithms in (5.8), first for fixed k and then letting k increase, proves
\[
\limsup\frac{\log G}{\log B}\le\lambda.                    \tag{6.1}
\]
For an exceptional triple, \(C=(G-B)/D\) and \(N=BGC\), so
\[
N<BG^2/D.
\]
Thus along the same kind of sequence,
\[
\boxed{\limsup\frac{\log N}{\log B}
\le4+\sqrt5<25/4.}                                       \tag{6.2}
\]
Equivalently \(B\ge N^{\,1/(4+\sqrt5)-o(1)}\). This improves the A4.33 bound \(N<B^{25/4}\) only on the stated family. It does not replace that uniform bound for arbitrary growth of D.

There is a direct factorial specialization. Let \(N=n!/4\), let the blocks be its full prime powers, and consider a hypothetical sequence of exceptional triple fibers with \(n\to\infty\). For \(n\ge8\), A4.20 supplies the required \(D\ge2\). If D contains \(\omega(D)=o(\log n)\) distinct primes, then
\[
\log D\le n(\log2)\omega(D)=o(n\log n).
\]
Indeed \(v_p(N)\le n/(p-1)\) and \(\log p/(p-1)\le\log2\). On the other hand (5.2) and \(N=BG(G-B)/D\) give \(N<B^{19/3}\), while
\[
\log(n!/4)\ge\lfloor n/2\rfloor\log(n/2)-\log4
\]
and the elementary upper bound \(n!\le n^n\) show that \(\log N\) has order \(n\log n\). Hence \(\log D=o(\log B)\), and (6.1)--(6.2) apply. This hypothesis concerns the primes placed on the same side in all three assignments; it is not established for every triple.

## 7. First gaps and the next precise obligations

### What has been proved, and what has not

The height obstruction TD1 is optimal for the general image problem. Brocard's target is excluded from its nonzero-quotient argument. Even excluding every general triple would not eliminate a possible second assignment at target 1.

The elliptic theorem preserves all agreement equations and identifies their dynamics exactly. It does not preserve or automatically enforce (3.5), positivity, pairwise coprimality, or the prescribed full prime powers. Infinite order means there is no periodicity contradiction on the ambient cubic.

The cubic recurrence preserves divisibility and neighboring coprimality. It may have negative terms. No claim is made that a recurrence step constructs another full unit-fiber triple. The proof therefore supplies bounds, not a descending chain of genuine solutions.

### A concrete next lemma for the reserved triple question

For fixed positive \(D,\alpha,\beta,\gamma\), take a positive primitive integral point \(P=(p_1:p_2:p_3)\) on (3.2), form Q by the primitive integral normalization of (3.4), and require Q to be positive. The exact missing arithmetic statement is whether the seven products
\[
D,p_1,p_2,p_3,q_1,q_2,q_3
\]
can be pairwise coprime while all six changed-block divisibilities (3.5) hold. A useful next lemma would prove a specific obstruction to this simultaneous occurrence, first for the subfamily (5.1), or for factorial prime-power products. Merely producing or excluding some rational points on the cubic does not settle this condition.

The existing middle certificate supplies another precise test for that exceptional subfamily. Write \(N=BGC\) and
\[
x=\frac{b_1}{b_2},\qquad y=\frac{b_2}{b_3}.
\]
A4.24--A4.25 give
\[
xy=B/G,\qquad x+y=\frac{r^2}{DB}-\frac1N.
\]
Therefore
\[
\mathcal D=
\left(\frac{r^2}{DB}-\frac1N\right)^2-\frac{4B}{G}          \tag{7.1}
\]
must be a nonnegative rational square. The resulting rational roots must also encode compatible whole blocks. The first gap in a mutation-based descent is the absence of a proof that these extra conditions are preserved, or contradicted, when the signed recurrence reaches its first nonpositive term. Establishing such a compatibility or obstruction lemma would go beyond the size bounds proved here.

For the original Brocard conjecture, the further missing step remains sharper: exclude the nonempty \(K=0\) assignment at target 1 for every outstanding factorial input. None of TD1--TD7 asserts this.

## 8. Adversarial checks and review record

All results remain **AI work pending independent external review**.

- The target-height argument was developed independently of the cubic argument and audited separately. The audit checked numerator and denominator units, both sign normalizations, integrality of e, its zero case, both signs of e, and exact minimum height in the sharpness family.
- The elliptic correspondence was derived independently by a kernel-matrix method and by the normalized Hesse form. The order calculation was checked in both the short model displayed here and an independent integral generalized Weierstrass model. The orientation correction is explicit: (3.1) corresponds to \(-T_d\).
- The recurrence argument was checked for signed terms, the no-zero induction, coefficient exponents, the finite threshold, and the order of the two limits in (6.1). Negativity and varying D are retained as genuine limitations.
- The sharpness family proves optimality for image membership only. It supplies no three-word target, no factorial solution, and no experimental evidence.
- No assertion uses the repository's finite no-triple search A4.36. No calculation here changes its range or repeats it.
- No new result is promoted to formalized or added to the claim database. Classical external theorems and new AI deductions are kept distinct.
- Three final read-only AI audits reviewed the completed text: Sections 1--2 and the factorial specialization; Sections 3--4 and their external inputs; and Sections 5--7 independently of the recurrence derivation. All three found no mathematical correction required. Their optional clarifications about the all-one factor, coordinate charts, the first recurrence step, and factorial hypotheses have been incorporated. This remains AI review, not external certification.

## 9. Coordination record and checked sources

### Repository coordination

Before creating this branch, read AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, the December 14 integration, the proof tree, the A4 assignment note, and the relevant triple/descent proofs. The live list contained 22 research branches and no open PRs. Parallel read-only audits inspected the eight PRO manuscripts, the Wilson handoff, and all nine earlier web reservations. The four newer manuscripts on joint support, modular degree, two-Selmer growth, and odd division fields were also inspected.

The present question was unclaimed. It concerns one arbitrary full-unit fiber, not the distinct-index determinants of the higher-intersection branch, the mixed-prefix carries of R3.83, or any of the reserved Frey/Pell/Wilson/support problems. The initial reservation was committed immediately, its remote tip and exact file content were verified, and the post-reservation branch recheck found no competing scope.

The final pre-commit recheck contained 24 branches including main and this branch, with no open PRs and main still at the stated base. The advanced neighboring manuscripts were read at [54ee098f0bbb01ea9804186440678e3e67cf6fac](https://github.com/glorpware/brocard-problem/commit/54ee098f0bbb01ea9804186440678e3e67cf6fac) (archimedean modular degree), [4d8f1d6b5cbae665df86b83c4ea5e1729aa14acb](https://github.com/glorpware/brocard-problem/commit/4d8f1d6b5cbae665df86b83c4ea5e1729aa14acb) (joint valuation/residue support), and [9f28c36b41beaf0db28f895c93b84f9c85a85285](https://github.com/glorpware/brocard-problem/commit/9f28c36b41beaf0db28f895c93b84f9c85a85285) (odd division fields). Their continued scopes remain distinct and acknowledge this reservation. No second branch or shared-file edit was made.

The last branch read-back also inspected the modular-degree manuscript at [4ae04efdc18eb2927dad25d0f3b4e536ed536299](https://github.com/glorpware/brocard-problem/commit/4ae04efdc18eb2927dad25d0f3b4e536ed536299). Its additional committed-text review and presentation corrections did not change its scope or create an overlap.

The external instruction files referenced by AGENTS.md,
~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md,
were absent, including at their /workspace counterparts. Their contents were not inferred. The user's pure-mathematics and sole-manuscript instructions govern this work.

### Repository antecedents

All links in this list refer to the base-main versions unless otherwise specified.

- **[A4]** [Full unit-map definition and A4.3](2026-12-11-assignment-lists.md); [claim guide A4.18 and A4.24--36](../../branches/A-assignment-lists.md). Existing definition and pair criterion, not new claims.
- **[T]** [Restrictions on a triple](2026-12-11-triple-restrictions.md). Source of the exceptional case \(h=D,s=r^2\) and the cubic divisibilities.
- **[X]** [Second descent for the exceptional triple](2026-12-11-exceptional.md). Existing \(qB=r^3-D^2\), \(r\mid q^3+D^5\), and \(N<B^{25/4}\).
- **[G]** [Gain estimate when D=1](2026-12-11-gain-bound.md). Existing \(G<2^{7/34}B^{89/34}\); not improved here.
- **[U]** [Unique middle and full reconstruction](2026-12-11-unique-middle.md). Existing quadratic test and the bound of three; neither is claimed anew.
- **[R]** [Triple reciprocity restrictions](2026-12-11-structure.md). Source of A4.20 and \(D>1\) when \(4\mid N\).

### Verified mathematical sources and exact uses

- **[S] Joseph H. Silverman**, *The Arithmetic of Elliptic Curves*, second edition, Springer, 2009, DOI [10.1007/978-0-387-09494-6](https://doi.org/10.1007/978-0-387-09494-6). [Text consulted](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf). III.4.7--4.8, printed p. 71, supplies the decomposition of a morphism into a translation and an origin-preserving homomorphism. VIII.7.2(a), printed p. 240, supplies integrality of rational torsion coordinates on an integral short Weierstrass equation. These exact passages, including the stated hypotheses, were opened and checked.
- **[HD] Michela Artebani and Igor Dolgachev**, *The Hesse pencil of plane cubic curves*. [Author-hosted text](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/hesse09.pdf), Section 2. Checked for the classical Hesse form, flex-point origin, and geometric context. Our specific change of variables and order calculation are proved explicitly here.
- **[RW] Daniel J. Reich and Chelsea Walton**, *Explicit representations of 3-dimensional Sklyanin algebras associated to a point of order 2*, [arXiv:1512.09167v2](https://arxiv.org/abs/1512.09167), equations (1.3)--(1.5), pp. 1--2. Checked for the bilinear relations, Hesse cubic, and translation normalization. Used only to identify the additional connection; no representation-theoretic theorem or computation is imported.

No literature-priority claim is made for the new elementary or specialized structural statements. Their novelty assertion is limited to the repository material inspected.

## 10. Reserved continuation and finalization scope

Resumed the same branch from [ff49797486738a1adb015d09458d46e7e7d526f5](https://github.com/glorpware/brocard-problem/commit/ff49797486738a1adb015d09458d46e7e7d526f5) at the user's request to deepen this path and finalize it. The live inventory again contained 24 branches, main remained at the original base, and no open PR was returned. The current two-Selmer manuscript at 25af29bed41f7522f1cc425e3ac1b31d7357c153 was checked and remains disjoint: its Selmer, Cassels--Tate, and higher lifting questions do not claim the full-unit fiber problem.

The continuation stays within K125/K128 and this manuscript. Its three concrete tasks are to sharpen the exact extremal rational-height bound, investigate the arithmetic restrictions omitted by the Hesse correspondence, and analyze the signed cubic recurrence at its limiting exponent. Only rigorous symbolic deductions will be retained. Any proposed obstruction that is not proved will remain an explicit gap. The final handoff will state what this direction has and has not established for the original Brocard target.

## 11. The exact maximal modulus at a given rational height

### TD8. Exact maximum, equality cases, and singleton fibers

Suppose a primitive representative u/v of height \(H\ge2\) realizes an assignment. Then
\[
\boxed{N\le M(H):=(H^2-H+1)(H^3-2H^2+3H-1).}             \tag{11.1}
\]
For every integer \(H\ge2\), equality is attained. Up to simultaneous sign change of u,v and complementation of the assignment, the equality data are exactly
\[
u=-H,\quad v=H-1,\quad K=e=1,
\]
\[
b=H^2-H+1,\qquad a=(H-1)b+H=H^3-2H^2+3H-1.             \tag{11.2}
\]
The corresponding target has minimum height H and a singleton fiber. Its complementary target has the same properties. Existence in a prescribed block system requires that the two factors in (11.2) be unions of whole blocks; choosing those two factors as the blocks always realizes equality.

**Proof of the maximum.** Use TD1 to normalize \(K>0,v>0\), retaining
\[
Kb=u^2-ve,\qquad ae=vb-u.
\]
If \(e<0\), TD1 gives \(N\le H^2/4<M(H)\). The case e=0 is impossible. If \(e>0\), put \(U=|u|,V=v\). Since K and e are positive integers,
\[
b\le U^2-V,\qquad a\le Vb+U,
\]
so
\[
N\le f(U,V):=(U^2-V)\bigl(V(U^2-V)+U\bigr).             \tag{11.3}
\]
Here \(U^2>V\), \(\max(U,V)=H\), and \(U\ne V\) by primitivity.

On the boundary \(U=H,1\le V\le H-1\),
\[
\partial_V f=H^4-4H^2V+3V^2-H,\qquad
\partial_V^2 f=-4H^2+6V<0.
\]
The first derivative is smallest at V=H-1. With z=H-2 its value there is
\[
z^4+4z^3+7z^2+5z+1>0.
\]
Thus f is strictly increasing in V on this interval and its maximum is \(f(H,H-1)=M(H)\).

On the boundary \(V=H,U^2>H,U\le H-1\),
\[
\partial_U f=4HU(U^2-H)+3U^2-H>0.
\]
The maximum, if this interval is nonempty, is f(H-1,H), and
\[
M(H)-f(H-1,H)=H(H-1)(3H^2-3H+1)>0.                       \tag{11.4}
\]
For H=2 the latter interval is empty. This proves (11.1).

**Equality and minimum height.** The strict boundary comparisons force \(U=H,V=H-1\). Equality in (11.3) forces \(K=e=1\) and u=-U, yielding (11.2). Conversely those equations give K=e=1 directly. Since b is one modulo H and a is minus one modulo H, while both are one modulo H-1, all numerator and denominator unit conditions hold. Also \(\gcd(a,b)=\gcd(H,b)=1\). Thus the data realize the target
\[
t_H\equiv-\frac H{H-1}\pmod{M(H)}.
\]
This target is neither 1 nor -1: these alternatives would require M(H) to divide 2H-1 or 1, respectively, whereas M(H)>2H-1. Finally,
\[
M(H)-(H-1)^5
=H\bigl(2(H-1)^3+2(H-1)^2+2(H-1)+1\bigr)>0.             \tag{11.5}
\]
TD1 excludes every smaller height at least two; height one was just excluded. Hence \(H_{M(H)}(t_H)=H\).

**Singleton property.** Fix the representative \(u=-H,v=H-1\) at N=M(H). Every positive-K assignment must attain equality throughout the proof, so it has the unique factor pair (11.2). A negative-K assignment would, after complementation and simultaneous sign change, have \(U'=H-1,V'=H\). The strict inequality (11.4), or the smaller bound in the negative-e case, excludes it. Complementation gives the same conclusion for \(-t_H^{-1}=(H-1)/H\). This proves the full assertion. \(\square\)

Thus the exact maximal-modulus examples intrinsically have one assignment. The sharp fifth-power image behavior cannot itself provide a triple at the same height.

## 12. A stronger rational-height obstruction for three assignments

### TD9. Triple-height theorem

For any coprime block system and any unit target t,
\[
\boxed{|\Phi^{-1}(t)|\ge3\quad\Longrightarrow\quad
N^2<4H_N(t)^9.}                                         \tag{12.1}
\]
Equivalently,
\[
H_N(t)\le(N^2/4)^{1/9}
\quad\Longrightarrow\quad |\Phi^{-1}(t)|\le2.             \tag{12.2}
\]
The height-one targets satisfy (12.2) by Section 2. The new argument handles every H>=2 and uses no exceptional-triple reduction.

**Selecting two signs.** Fix a minimum-height primitive representative u/v. Every assignment gives the nonzero integer K from (2.4), and
\[
K(b)=\frac{u^2}{b}-\frac{v^2b}{N}+\frac{uv}{N}
\]
is strictly decreasing for b>0. Three assignments therefore give three distinct nonzero integers K. Two have the same sign. Complement all the selected data if necessary and simultaneously negate u,v if necessary. We may assume
\[
b_1<b_2,\qquad K_1>K_2>0,\qquad v>0.
\]
Their height H is unchanged. If either associated e is negative, TD1 gives \(N\le H^2/4\), already sufficient. Under the contradiction hypothesis
\[
N\ge2H^{9/2},                                           \tag{12.3}
\]
both e_i are positive integers.

**An exact equal-invariant lemma.** Define
\[
J_i=K_i^2e_i\in\mathbb Z_{>0}.
\]
If \(J_1=J_2\), then u>0 and
\[
\boxed{N^4<u^{18}/36.}                                  \tag{12.4}
\]
To prove this, write \(K_1=gc,K_2=gd\) with \(c>d\ge1\), \(\gcd(c,d)=1\). Equality of J gives
\[
e_1=Ed^2,\qquad e_2=Ec^2
\]
for a positive integer E. The identities \(K_i b_i=u^2-ve_i\) and b2>b1 imply
\[
u^2>vE(c^2+cd+d^2).                                     \tag{12.5}
\]
Also \(Ne_i=b_i(vb_i-u)\). Multiplying these equations by c^2,d^2 respectively, equating, substituting for c b1 and d b2, and cancelling c-d gives
\[
v^2E(c+d)\bigl(2u^2-vE(c^2+d^2)\bigr)
=ug\bigl(u^2+vEcd\bigr).                                \tag{12.6}
\]
By (12.5), the first parenthesis exceeds the second positive parenthesis. Thus u>0 and \(ug>v^2E(c+d)\). Consequently their common invariant satisfies
\[
J=g^2c^2d^2E>
\frac{v^4E^3c^2d^2(c+d)^2}{u^2}
\ge\frac{36v^4}{u^2}.                                   \tag{12.7}
\]
On the other hand the exact expression
\[
J=\frac{(u^2-ve_i)^2(v-u/b_i)}{N}
\]
is less than \(vu^4/N\), since u,e_i,K_i are positive. Combining this with (12.7) gives \(N<u^6/(36v^3)\). Combining it with J>=1 gives N<vu^4. Multiplying the first inequality by the cube of the second proves (12.4).

**Large N forces equal invariants.** Put \(A=vu^4/N\). The same exact expression gives
\[
J_i=A-R_i-\operatorname{sgn}(u)S_i,
\]
where
\[
R_i=\frac{v^2e_i(2u^2-ve_i)}N>0,
\qquad
S_i=\frac{|u|(u^2-ve_i)^2}{Nb_i}>0.                       \tag{12.8}
\]
Because \(b_i<u^2\),
\[
e_i=\frac{b_i(vb_i-u)}N<\frac{H^5+H^3}{N}.
\]
Under (12.3), this yields
\[
R_i<\frac{2H^4(H^5+H^3)}{N^2}
\le\frac{1+H^{-2}}2\le\frac58.                          \tag{12.9}
\]
Since e_i>=1,
\[
N\le b_i(vb_i-u)\le H b_i(b_i+1)\le2H b_i^2.
\]
Therefore
\[
S_i<\frac{H^5}{Nb_i}
\le\frac{\sqrt2 H^{11/2}}{N^{3/2}}
\le\frac1{2H^{5/4}}<\frac14.                            \tag{12.10}
\]
If u>0, both J_i lie in the interval (A-7/8,A). If u<0, both lie in (A-5/8,A+1/4). Each interval has length less than one, so the two integer invariants must coincide. The lemma gives \(N^4<H^{18}/36\), contradicting (12.3). This proves TD9. \(\square\)

The new height exponent is 2/9. It is a necessary condition for a triple, not an existence statement. The proof's specific gap below the scale N=2H^(9/2) is that the interval containing the possible J values need no longer have length less than one. Improving the result requires further spacing or divisibility information about distinct K^2e values, or additional block arithmetic.

## 13. The endpoint recurrence bound and its precise sharpness

Write throughout this section
\[
\lambda=\frac{3+\sqrt5}{2},\quad
\eta=\frac5{\lambda^2}=\frac{35-15\sqrt5}{2},\quad
S=\frac{\lambda^{-2}}{1-\lambda^{-3}}=\frac{\sqrt5-1}{8}.
\]
Here S is only a numerical constant, unrelated to cyclic sums used later.

### TD10. An explicit endpoint theorem

Under exactly the hypotheses (5.1),
\[
\boxed{G<2^S D^\eta B^\lambda.}                          \tag{13.1}
\]
Thus the epsilon in TD6 is unnecessary when the signed recurrence is followed to its first threshold.

**Proof.** Retain TD5 and let k be the first index i>=0, if one exists, with
\[
X_i\le D^{a_i/3}.
\]
The starting equations give B^3>D and r^3>D^2, so k>=2. Every term through X_k is positive: before this first index the recurrence numerator is positive, and its preceding denominator is positive. Set \(L_i=\log X_i\) through index k. For i<k,
\[
L_{i+1}=3L_i-L_{i-1}+\delta_i,
\quad
\delta_i=\log\left(1-\frac{\varepsilon_iD^{a_i}}{X_i^3}\right).
\]
The errors are negative when \(\varepsilon_i=1\) and lie in \((0,\log2)\) when \(\varepsilon_i=-1\), namely when i is 2 modulo 3.

Put \(U_i=L_{i-1}-\lambda L_i\). The identity \(\lambda+\lambda^{-1}=3\) gives
\[
\log G-\lambda\log B
=\lambda^{-k}(L_{k-1}-\lambda L_k)
 +\sum_{j=0}^{k-1}\lambda^{-j}\delta_j.                   \tag{13.2}
\]
The next term \(X_{k+1}\) is a nonzero integer even if it is negative. Hence
\[
X_{k-1}\le\left|X_k^3-\varepsilon_kD^{a_k}\right|.
\]
Equality \(X_k^3=D^{a_k}\) is impossible by coprimality to D. Thus this last bound is strictly less than \(D^{a_k}\) for \(\varepsilon_k=1\) and less than \(2D^{a_k}\) for \(\varepsilon_k=-1\). As \(L_k\ge0\),
\[
L_{k-1}-\lambda L_k
<a_k\log D+\mathbf1_{k\equiv2\ (3)}\log2.
\]
Discarding negative errors in (13.2) gives
\[
\log G-\lambda\log B
<\frac{a_k}{\lambda^k}\log D
 +(\log2)\sum_{\substack{0\le j\le k\\j\equiv2\ (3)}}\lambda^{-j}.
                                                                    \tag{13.3}
\]
If \(\varphi=(1+\sqrt5)/2\), the Fibonacci formula yields
\[
\frac{a_k}{\lambda^k}
=\frac{\varphi}{\sqrt5}
 +\frac{\varphi^{-1}}{\sqrt5\lambda^{2k}}.
\]
This decreases with k, and for \(k\ge2\) it is at most \(a_2/\lambda^2=\eta\). The geometric sum of all positive-error weights is S. This proves (13.1) in the first-threshold case.

If no such index exists, all \(X_i>D^{a_i/3}>1\). The finite logarithmic identity in TD6, with negative errors discarded, gives
\[
\log G<e_k\log B+
(\log2)\sum_{\substack{0\le j<k\\j\equiv2\ (3)}}
\frac{F_{2(k-j)}}{F_{2k}}.
\]
Since \(F_{2(k-j)}/F_{2k}\le\lambda^{-j}\), letting k tend to infinity gives
\[
\log G\le\lambda\log B+S\log2.
\]
The factor \(D^\eta>1\) makes this strictly stronger than (13.1). \(\square\)

The real normalization
\[
Y_i=-\varepsilon_i X_iD^{-a_i/3},\qquad
a_{-1}=1,\quad\varepsilon_{-1}=-1,
\]
satisfies the autonomous equation
\[
Y_{i-1}Y_{i+1}=Y_i^3+1.
\]
This follows from \(a_{i-1}+a_{i+1}=3a_i\) and \(\varepsilon_{i-1}\varepsilon_{i+1}=-\varepsilon_i\). It explains the natural threshold used above; no external theorem about this recurrence is invoked.

### TD11. The D exponent is optimal for the abstract hypotheses

For every integer \(D\ge2\), define
\[
q=1,\qquad r=D^5+1,\qquad B=r^3-D^2,
\]
\[
G=\frac{B^3-D}{r}
=r^8-3r^5D^2+3r^2D^4-D.                                 \tag{13.4}
\]
These satisfy all hypotheses (5.1). Indeed B is congruent to \(-D^2\) modulo r, so \(B^3-D\) is divisible by r. Positivity follows from \(r>D^2\) and \(B>r>D\). Both B and G are one modulo D, and any common prime divisor of B,G would divide D by the first equation in (5.1), which is impossible.

As D tends to infinity,
\[
r\sim D^5,\qquad B\sim D^{15},\qquad G\sim D^{40}.
\]
Since \(\eta=40-15\lambda\),
\[
\boxed{\frac{G}{D^\eta B^\lambda}\longrightarrow1.}       \tag{13.5}
\]
Thus no fixed constant and smaller D exponent can replace eta in (13.1) while keeping the B exponent lambda and only assumptions (5.1). This does not claim that the numerical coefficient \(2^S\) is optimal, or that lambda is independently optimal for fixed D.

This symbolic family has \(X_2=X_3=1\) and \(X_4=1-D^{13}<0\). It does not give full triples. For an actual exceptional triple, the all-agree product D divides \(C=(G-B)/D\), requiring
\[
D^2\mid G-B.
\]
But (13.4) has r and B congruent to one modulo \(D^2\), while G is congruent to \(1-D\) modulo \(D^2\). Therefore
\[
\frac{G-B}{D}\equiv-1\pmod D.
\]
This identifies an explicit full-triple condition omitted by the sharp abstract recurrence system. \(\square\)

### TD12. Using additional arithmetic from genuine exceptional triples

The already established exceptional-triple bound [X] is
\[
r\le D^4q^3.
\]
Under this extra inequality, TD10 improves to
\[
\boxed{G<2^S D^{\eta_*}B^\lambda,
\qquad\eta_*:=13/\lambda^3<\eta.}                        \tag{13.6}
\]
The extra hypothesis is essential to the scope of this refinement.

**Proof.** In the threshold argument, if \(k\ge3\) then \(a_k/\lambda^k\le a_3/\lambda^3=\eta_*\). If k=2, then \(q\le D^{5/3}\), and
\[
U_2=\log r-\lambda\log q
\le4\log D+(3-\lambda)\log q
\le\left(4+\frac5{3\lambda}\right)\log D.
\]
Both initial errors \(\delta_0,\delta_1\) are negative. Hence (13.2) gives
\[
U_0<\frac{4\lambda+5/3}{\lambda^3}\log D
<\frac{13}{\lambda^3}\log D,
\]
where \(\lambda<17/6\). The no-threshold case is unchanged. This proves (13.6). \(\square\)

For a genuine exceptional triple \(N=BG(G-B)/D\). In particular TD10 gives the unconditional explicit inequality
\[
\boxed{N<2^{(\sqrt5-1)/4}
D^{34-15\sqrt5}B^{4+\sqrt5}.}                            \tag{13.7}
\]
The stronger version replaces the D exponent by \(2\eta_*-1\), which is positive and smaller. Keeping the simpler expression in (13.7), if \(D\le B^\theta\) with
\[
0\le\theta<\frac{6-\sqrt5}{124},
\]
the B exponent \(4+\sqrt5+(34-15\sqrt5)\theta\) is below 25/4. If \(\Delta_\theta\) is the difference from 25/4, then for
\[
B\ge2^{(\sqrt5-1)/(4\Delta_\theta)}
\]
the multiplicative constant is absorbed and (13.7) improves the old \(N<B^{25/4}\) bound. Thus the new theorem also applies to a specified positive polynomial growth rate of D, beyond the earlier condition \(\log D=o(\log B)\).

## 14. Exact arithmetic reconstruction from the nonconstant products

### TD13. One cyclic congruence is necessary and sufficient

Retain the seven pairwise coprime positive products and the agreement equations (3.1). Set
\[
T_i=p_iq_i,\qquad M=T_1T_2T_3=N/D,
\]
\[
R=p_1^2p_3q_2^2q_3+
  p_1p_2^2q_1q_3^2+
  p_2p_3^2q_1^2q_2.                                    \tag{14.1}
\]
Then \(\gcd(R,M)=1\), and all six changed-block divisibilities (3.5) are equivalent to
\[
\boxed{M\mid1+DR.}                                     \tag{14.2}
\]

**Proof.** Put D in the all-zero class, which is permitted because the pair criterion depends only on the product of the constant blocks. The three assignments are
\[
\begin{array}{lll}
b_1=p_1q_2q_3,&a_1=Dp_2p_3q_1,\\
b_2=p_2q_1q_3,&a_2=Dp_1p_3q_2,\\
b_3=p_3q_1q_2,&a_3=Dp_1p_2q_3.
\end{array}
\]
Thus \(b_1a_2+b_2a_3+b_3a_1=DR\). At each nonconstant factor greater than one exactly one of these three cyclic products survives modulo that factor: the unique zero-to-one transition around the three rows. The other two products contain the factor. The surviving product divided by D uses only the other coprime factors, so is a unit. This also proves \(\gcd(R,M)=1\).

At a zero-to-one transition, equality of target coordinates is precisely
\[
b_{\rm zero}a_{\rm one}\equiv-1.
\]
Every full triple therefore satisfies (14.2).

Conversely, (14.2) enforces that transition equality at every nonconstant factor. The agreement equations equate the coordinates of the other two rows, which have the same bit there. For example, modulo p1, rows 2 and 3 have bit zero and
\[
b_3-b_2=q_1(p_3q_2-p_2q_3)\equiv0\pmod{p_1}.
\]
Modulo q1, those rows have bit one and
\[
a_2-a_3=Dp_1(p_3q_2-p_2q_3)\equiv0\pmod{q_1}.
\]
The other factors are identical by cycling indices. Agreement on the constant factors also follows from (3.1). Thus all three full targets coincide, proving sufficiency and hence (3.5). \(\square\)

For the successive ratios
\[
x=\frac{p_1q_2}{p_2q_1},\qquad
y=\frac{p_2q_3}{p_3q_2},
\]
one has \(R/M=x+y+1/(xy)\). The certificate is therefore equivalently
\[
D\left(x+y+\frac1{xy}\right)+\frac1M\in\mathbb Z.
\]
The existing cyclic integrality statement is thus sufficient as well as necessary once the agreement equations are imposed. For the unscaled ratio sums, the exact difference is
\[
\left(x+y+\frac1{xy}\right)
-\left(\frac1x+\frac1y+xy\right)
=\frac{(1-x)(1-y)(1-xy)}{xy}
=d=D^3\alpha\beta\gamma.
\]
The two certificate expressions obtained by multiplying each sum by D and adding 1/M therefore differ by the integer Dd. Thus reverse-cycle integrality is redundant.

### TD14. A modular inverse selects the only possible constant product

Now start with only six pairwise coprime positive integers p_i,q_i, ordered by
\[
\frac{p_1}{q_1}<\frac{p_2}{q_2}<\frac{p_3}{q_3}.
\]
Let T_i,M,R be as above, and put
\[
\Delta_{12}=p_2q_1-p_1q_2,\quad
\Delta_{23}=p_3q_2-p_2q_3,\quad
\Delta_{13}=p_3q_1-p_1q_3.
\]
Require the three positive agreement quotients
\[
A_{12}=\Delta_{12}/T_3,\quad
A_{23}=\Delta_{23}/T_1,\quad
A_{13}=\Delta_{13}/T_2                                  \tag{14.3}
\]
to be integers. If any quotient is not integral, no completion is possible. When they are integral, define
\[
L=\gcd(A_{12},A_{23},A_{13}).
\]
Because the ordering is strict, M>1. The coprimality \(\gcd(R,M)=1\) holds directly from the cyclic monomials, so there is a unique integer
\[
1\le D_0<M,\qquad D_0\equiv-R^{-1}\pmod M.               \tag{14.4}
\]
There is a full-unit triple with precisely these nonconstant products and some positive constant product D if and only if
\[
\boxed{D_0\mid L.}                                     \tag{14.5}
\]
If so, D is unique and
\[
D=D_0,\qquad
(\alpha,\beta,\gamma)=(A_{12},A_{23},A_{13})/D_0.
\]
For a fixed input N and its prescribed blocks, additionally require \(N=D_0M\) and that all seven products are unions of whole prescribed blocks.

**Proof.** For an admissible constant product, the agreement equations require D to divide all three A values, hence L. The quotients are units against the two involved T products:
\[
\gcd(A_{12},T_1T_2)=
\gcd(A_{23},T_2T_3)=
\gcd(A_{13},T_1T_3)=1.                                  \tag{14.6}
\]
For example, each prime dividing T1 or T2 is coprime to Delta12 by the pairwise coprimality of the original six factors. Dividing by T3 preserves this property. Consequently \(\gcd(L,M)=1\), and every D dividing L is coprime to M.

Any completion has
\[
0<D\le A_{12}\le\Delta_{12}<p_2q_1\le M.
\]
TD13 therefore forces D to equal the least positive residue D0 in (14.4). Conversely, if D0 divides L, the three quotients divided by D0 give positive agreement parameters, and (14.4) supplies the exact cyclic certificate. TD13 constructs the triple. \(\square\)

### The lattice content retained by the geometry

The determinant identity
\[
A_{12}p_3^2q_3+A_{23}p_1^2q_1=A_{13}p_2^2q_2           \tag{14.7}
\]
and (14.6) show that every pairwise gcd among the three A values equals L. Thus their quotients by L are pairwise coprime. The three absolute minors of the rank-two integer matrix with rows
\[
P=(p_1,p_2,p_3),\qquad Q=(q_1,q_2,q_3)
\]
are \(A_{23}T_1,A_{13}T_2,A_{12}T_3\). By (14.6), after division by L these are pairwise coprime. Hence
\[
\gcd(\text{all two-by-two minors})=L.                    \tag{14.8}
\]
Equivalently, if \(\Lambda=\mathbb ZP+\mathbb ZQ\) and \(\operatorname{Sat}(\Lambda)=(\Lambda\otimes\mathbb Q)\cap\mathbb Z^3\),
\[
\boxed{[\operatorname{Sat}(\Lambda):\Lambda]=L.}          \tag{14.9}
\]
For an elementary proof of this index formula, a unimodular integer change of coordinates carries the primitive normal vector of the rational row plane to (0,0,1). The transformed rows lie in \(\mathbb Z^2\times\{0\}\), where their index is the absolute two-by-two determinant. The gcd of the minors is invariant under the change of coordinates, proving (14.9).

If a full completion exists and \(g=\gcd(\alpha,\beta,\gamma)\), then L=Dg, the quotients \(\alpha/g,\beta/g,\gamma/g\) are pairwise coprime, and \(\gcd(g,M)=1\). The Hesse cubic and its translation parameter can be written
\[
A_{23}X^3-A_{13}Y^3+A_{12}Z^3
-A_{12}A_{23}A_{13}XYZ=0,
\]
\[
d=A_{12}A_{23}A_{13}.                                   \tag{14.10}
\]
The matrix defining the correspondence likewise uses only the three A values. These geometric data are entirely independent of which divisor D of L is proposed. The arithmetic condition (14.5) selects at most one such divisor. This precisely identifies information omitted by the original geometric interpretation.

## 15. A separate ordinary-abc obstruction to factorial triples

### TD15. Conditional radical bound and an explicit K-dependent cutoff

This section alone uses the ordinary integer abc assumption. In the form needed here, for a specified \(\epsilon>0\) there is a constant \(K_\epsilon\ge1\) such that every equation of coprime positive integers
\[
A+B=C
\]
satisfies
\[
C\le K_\epsilon\operatorname{rad}(ABC)^{1+\epsilon}.
                                                               \tag{15.1}
\]
The radical is the product of distinct prime divisors, with rad(1)=1. This is the standing assumption stated in [the repository's abc branch](../../branches/E-geometry.md#e1-the-abc-conjecture-and-powers-near-a-factorial), whose existing Brocard-finiteness result is background. No numerical value of K_epsilon is assumed, and no announced effective strengthening is used.

If a full-unit triple exists for N with all-agree product D, then, for every \(0<\epsilon<1\) for which (15.1) holds,
\[
\boxed{N^{1-\epsilon}D^{2+4\epsilon}
<K_\epsilon^3\operatorname{rad}(N)^{3+3\epsilon}.}        \tag{15.2}
\]
Equivalently, under ordinary abc, for every \(\rho>0\),
\[
\boxed{ND^{2+\rho}
<K_{\rho/(6+\rho)}^{3+\rho/2}
\operatorname{rad}(N)^{3+\rho}.}                         \tag{15.3}
\]
These inequalities require only the three agreement divisibilities and the block identities, not the additional changed-block congruences.

**Proof.** For each ordered pair, write
\[
G_{ij}=B_{ij}+h_{ij}C_{ij}.
\]
The two summands are coprime because the three pair products are pairwise coprime and \(\gcd(B_{ij},h_{ij})=1\). Also their product with the sum has radical
\[
\operatorname{rad}(h_{ij}N)
\le h_{ij}\operatorname{rad}(N).
\]
Applying (15.1) and using \(h_{ij}<G_{ij}/C_{ij}\) gives
\[
G_{ij}
\le K_\epsilon\bigl(h_{ij}\operatorname{rad}(N)\bigr)^{1+\epsilon}
<K_\epsilon\left(\frac{G_{ij}}{C_{ij}}
\operatorname{rad}(N)\right)^{1+\epsilon}.
\]
Thus
\[
C_{ij}^{1+\epsilon}
<K_\epsilon\operatorname{rad}(N)^{1+\epsilon}G_{ij}^{\epsilon}.
\]
The six nonconstant products give the exact identities
\[
C_{12}C_{23}C_{13}=ND^2,
\]
\[
G_{12}G_{23}G_{13}
=\frac ND\frac{G_{13}}{B_{13}}
\le\left(\frac ND\right)^2.
\]
Multiplication yields
\[
(ND^2)^{1+\epsilon}
<K_\epsilon^3\operatorname{rad}(N)^{3+3\epsilon}
(N/D)^{2\epsilon}.
\]
Rearrangement proves (15.2). Taking \(\epsilon=\rho/(6+\rho)\) and raising to \(1/(1-\epsilon)\) proves (15.3). \(\square\)

For example, along any sequence of triple moduli with N tending to infinity, ordinary abc implies
\[
\liminf\frac{\log\operatorname{rad}(N)}{\log N}\ge\frac13.
\]
To justify the quantifiers, first fix rho in (15.3), discard the factor D>=1, let N tend to infinity so its fixed constant disappears after division by logN, and only then let rho decrease to zero. In particular an unbounded family with \(\log\operatorname{rad}(N)=o(\log N)\) cannot contain triples beyond some threshold under abc.

### Factorial specialization with an explicit dependence on K

Set \(K=\max(1,K_{1/2})\). Squaring (15.2) at epsilon=1/2 gives
\[
ND^8<K^6\operatorname{rad}(N)^9.                          \tag{15.4}
\]
For \(N=n!/4\), \(n\ge4\),
\[
\operatorname{rad}(N)\le P(n):=\prod_{p\le n}p\le4^n.
\]
Here is an elementary proof of the last estimate, so no prime-number asymptotic is needed. The initial integers n=1,2 are immediate. For n=2m, all primes in (m,2m] divide the integer binomial coefficient, whence
\[
P(2m)\le P(m)\binom{2m}{m}\le4^m4^m.
\]
For n=2m+1, all primes in (m+1,2m+1] divide \(\binom{2m+1}{m}\). Its two equal central binomial terms are at most their total sum, so this coefficient is at most \(2^{2m}=4^m\). Therefore
\[
P(2m+1)\le P(m+1)4^m\le4^{2m+1}.
\]
This completes the induction.

If \(n\ge2^{40}\), then
\[
\begin{aligned}
\log_2(n!/4)
&\ge\lfloor n/2\rfloor\log_2(n/2)-2\\
&\ge\frac{39}{2}(n-1)-2\\
&=19.5n-21.5\ge19n.
\end{aligned}
\]
Using D>=1 in (15.4) gives
\[
19n\le\log_2N
<6\log_2K+9\log_2\operatorname{rad}(N)
\le6\log_2K+18n.
\]
Thus n<6log_2K. Every factorial triple therefore satisfies the explicit conditional bound
\[
\boxed{n<\max\{2^{40},\ 6\log_2\max(1,K_{1/2})\}.}       \tag{15.5}
\]
This is a cutoff as a function of an unspecified abc constant. It is not an unconditional numerical exclusion range. It applies to three-word full-unit fibers and does not eliminate Brocard's possible second assignment at target 1.

## 16. Final assessment, remaining lemma, and review handoff

### Completed results and their status

The completed result is a structural restriction and reconstruction theory for the reserved full-unit fiber question. The original Brocard--Ramanujan classification and the unconditional existence or nonexistence of arbitrary three-word fibers remain open here.

| Statements | Established conclusion | Hypotheses and limit |
| --- | --- | --- |
| TD1--TD2, sharpened by TD8 | Exact maximum M(H); equality targets have singleton fibers | Arbitrary coprime blocks, H>=2. Does not exclude target 1 |
| TD9 | A triple requires N²<4H_N(t)^9 | Unconditional, all coprime block systems. No assertion that triples exist |
| TD3--TD4 | Exact Hesse translation, infinite order for d>=2 | Full arithmetic requires TD13--TD14 |
| TD5--TD7, sharpened by TD10--TD12 | Endpoint gain bound, optimal D exponent for the abstract system, refinement for actual exceptional triples | D>=2. The sharpness family violates a necessary full-triple condition |
| TD13--TD14 | One exact congruence and a unique possible D0, which must divide lattice index L | Exact completion for fixed nonconstant products; no uniform factorial obstruction |
| TD15 | Radical bound and eventual exclusion of all factorial triple fibers | Conditional on ordinary abc, with a cutoff depending on unspecified K_(1/2) |

All new results are **written AI deductions pending independent external review**. They have not been promoted in the shared registry. No human review or formal verification is claimed.

### The first remaining arithmetic gap

For a prescribed factorial block system, let the six nonconstant products satisfy TD14. Their product M fixes D=N/M, and agreement requires D to divide the lattice index L. The exact remaining full-unit test is now
\[
DR+1\equiv0\pmod M,
\]
or equivalently D=D0. No uniform proof has been obtained that this equality fails for every relevant factorial configuration. The Hesse equation, infinite-order translation, and height inequalities do not supply such a failure on their own. No distribution assumption about the modular inverse D0 is made.

A concrete **next lemma to attempt, not proved here**, is the restricted obstruction: for factorial full-prime-power blocks at n>=8, in the exceptional subfamily \(\gamma=D\) and \(s=r^2\), show that at least one nonconstant full block F satisfies
\[
DR+1\not\equiv0\pmod F.
\]
Equivalently, show D0 differs from the prescribed N/M on that subfamily. Such a lemma would eliminate the exceptional case of the existing triple dichotomy; its other case would still require treatment. The endpoint estimate and \(D^2\mid G-B\) are necessary restrictions available for that task, not proofs of it.

The height method has a separate precise limit: below N=2H^(9/2), its interval estimate no longer forces two positive integer invariants K²e to agree. Further improvement needs spacing or divisibility information tied to the same block system.

For Brocard itself, even a complete exclusion of three-word fibers would leave the possible nonempty K=0 assignment at target 1. Its exclusion for all outstanding factorial indices is not established. TD15 does not improve the repository's separate abc-dependent Brocard-finiteness theorem; it addresses all unit targets of the auxiliary triple problem.

### Continuation coordination and proof review

The continuation was reserved on the existing branch at [6fa28046899dd35e0329a5ef61239169ede444ec](https://github.com/glorpware/brocard-problem/commit/6fa28046899dd35e0329a5ef61239169ede444ec), and its remote tip was read back. Main remained at the original base. No new research branch or open PR appeared during the continuation checks. One additional feature branch, feat/lean-structural-lemmas, appeared and advanced to [4b94a18f0b3726624629a52df28e8fedef4323b3](https://github.com/glorpware/brocard-problem/commit/4b94a18f0b3726624629a52df28e8fedef4323b3). Its mathematical handoff was read: it covers least-root lifting, reflected-radius separation, and factorial-successor gcds, all distinct from this reservation. The final pre-publication inventory contained 25 branches and no open PRs.

The last scope read also inspected the feature branch's continuation at [6ae06b1613400b46d0afac4036da6b2982753dc4](https://github.com/glorpware/brocard-problem/commit/6ae06b1613400b46d0afac4036da6b2982753dc4). Its seven-term successor windows, signed-radius compatibility, and least-root completion retain distinct scopes. All research-branch tips other than this manuscript's own continuation remained unchanged.

The exact height maximum was independently derived and audited, including its sign-sensitive equality case and singleton conclusion. The triple-height proof was independently checked through the exact K²e identity, the interval of width 7/8, and the equal-invariant contradiction. Two reviewers checked the endpoint argument, first-threshold positivity, signed continuation, constants, scope of optimality, and genuine-triple refinement. The primary author and a separate reviewer checked the cyclic reconstruction and its converse, the lattice index, every abc exponent, and the elementary factorial cutoff. Final read-only reviews also examined the actual written continuation. They led to an explicit N-to-infinity quantifier in the radical asymptotic and clarification of the factor D between the two cyclic certificate expressions; no unresolved mathematical objection remained.

The existing source [X] supplying \(r\le D^4q^3\) was reread. The standing abc formulation and existing E1.1/E1.11 conclusions were checked in [E-geometry](../../branches/E-geometry.md) and attributed as background. All new continuation proofs are included here; they import no new external theorem beyond the explicitly assumed abc inequality in TD15. The parent workspace instruction files referenced by AGENTS.md remain unavailable, as recorded in Section 9.

Only this manuscript is edited. Shared claims, indexes, other manuscripts, main, and the separate feature branch remain with their owners. The branch is left unmerged with a committed research handoff.
