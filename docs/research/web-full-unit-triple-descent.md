# Rational target height and cubic descent in a full unit-residue fiber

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

The three principal conclusions are:

1. **An optimal fifth-power height obstruction.** For a product N of pairwise coprime blocks, every attained unit target other than 1 and -1 has minimum primitive rational height greater than \(N^{1/5}\). An explicit infinite family makes the exponent optimal for image membership. This theorem is elementary and does not assume the existence of a triple.
2. **An elliptic interpretation with nonperiodic dynamics.** A hypothetical triple gives two points on a smooth weighted Hesse cubic related by an explicitly defined automorphism. For the positive integer parameter \(d=D^3\alpha\beta\gamma\), that automorphism is an infinite-order translation when \(d\ge2\). The sole exceptional parameter \(d=1\) has order six.
3. **A uniform cubic-recurrence bound.** In the exceptional branch of the existing triple reduction, an exact signed integer recurrence yields
   \[
   G<C_\epsilon D^{M_\epsilon}B^{(3+\sqrt5)/2+\epsilon}.
   \]
   Constants are explicit below. This improves the known loss-product exponent on families with \(\log D=o(\log B)\), including the factorial specialization stated in Section 6.

These are unconditional statements under their displayed arithmetic hypotheses. No ordinary abc, announced theorem, GRH, conjectural numerical constant, or finite Brocard search is used. No Lean, research code, experiments, numerical enumeration, or counterexample search was performed. The explicit families and the finitely many algebraic cases in a torsion proof are proved symbolically.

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
and positive \(\alpha,\beta,\gamma\) satisfying (3.1). For each \(i<j\), impose additionally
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
