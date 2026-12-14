# Factorial Frey curves: an exact 2-Selmer space and a forced growth law

## Status, ownership, and result

**The Brocard classification remains open.** This manuscript gives an unconditional necessary structure for any further positive solution of \(n!+1=m^2\). It excludes no new index and changes no certified finite range.

- Date: 14 December 2026.
- Author/model: gpt-6-pro-web (AI).
- Branch: research/web-frey-two-selmer-growth.
- Owned file: docs/research/web-frey-two-selmer-growth.md only.
- Base: live main at [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Initial reservation: [b61b5077d8cc7261635201b75a0437009b9de6f6](https://github.com/glorpware/brocard-problem/commit/b61b5077d8cc7261635201b75a0437009b9de6f6).
- Primary question: new direction, **Frey two-Selmer growth**.
- Evidence status: **AI-written mathematics pending independent review**. Parallel AI checks of the local calculations, exact sequences, and source statements are recorded below. They are neither human review nor formal verification. The FS labels are local manuscript labels, not registry additions.
- No abc, GRH, BSD, finiteness of the full Tate-Shafarevich group, or announced hypothesis is assumed in the proved statements.

### Main consequence for the factorial equation

Suppose \(n\ge8\), \(m>0\), and \(m^2=n!+1\). Write
\[
 a=\frac{m-1}{2},\qquad b=a+1,\qquad N=ab=\frac{n!}{4},
 \qquad C_m:\ y^2=x^3-2mx^2+x.
\]
Define the integer depending only on \(n\)
\[
 K(n)=\#\{p\le n:p\equiv1\pmod4\}
       +\#\{p\le n:p\equiv3\pmod4,\ v_p(n!)\text{ odd}\}.             \tag{0.1}
\]
Then
\[
 \boxed{\operatorname{rank}C_m(\mathbb Q)
       +\dim_{\mathbb F_2}\operatorname{Sha}(C_m/\mathbb Q)[2]\ \ge K(n)-1,}
                                                                         \tag{0.2}
\]
and
\[
 \boxed{\dim_{\mathbb F_2}\operatorname{Sel}_2(C_m/\mathbb Q)\ge K(n).}
                                                                         \tag{0.3}
\]
Moreover,
\[
 K(n)=\left(\frac{1+\log2}{2}+o(1)\right)\frac n{\log n}.              \tag{0.4}
\]
The logarithm is natural. Equation (0.4) is a theorem about the explicitly defined prime count for all \(n\), not an assumption that there are infinitely many Brown indices. In particular, for every \(\eta>0\), all sufficiently large hypothetical Brown indices satisfy
\[
 \operatorname{rank}C_m(\mathbb Q)+\dim\operatorname{Sha}(C_m)[2]
 \ge\left(\frac{1+\log2}{2}-\eta\right)\frac n{\log n}.                \tag{0.5}
\]
No numerical onset is claimed.

The manuscript proves a stronger exact statement, including an explicit basis of the relevant Selmer group and its locally soluble genus-one coverings. The factorial-specific conclusion is the Selmer interpretation of a guaranteed set of contributing primes. Its prime-count asymptotic is a specialization of the previously reserved JVR.3, acknowledged and reproved for self-containment in Section 8. The isogeny-descent and local-duality tools are classical; no literature-priority claim is made.

## 1. General setup and exact theorem

It is useful to prove the structural statement in a larger family first. Let \(m>1\) be an odd integer and put
\[
 F=m^2-1,\qquad N=F/4,\qquad
 a=(m-1)/2,\quad b=(m+1)/2.
\]
Thus \(N=ab=a(a+1)\). Assume
\[
 v_2(F)\ge7,\qquad\text{equivalently }32\mid N.                       \tag{1.1}
\]
Every Brown solution with \(n\ge8\) satisfies (1.1), because the factorial contains at least seven factors of two.

Consider
\[
 E:\ y^2=x^3+mx^2+Nx=x(x+a)(x+b),\qquad
 C:\ y^2=x^3-2mx^2+x.                                                \tag{1.2}
\]
The first curve is a rational translation of the positive-parameter Frey curve \(y^2=x(x-a)(x+1)\). It is deliberately not replaced by a quadratic twist to impose a preferred dyadic minimal equation: the real place and the sign of \(m\) are essential here.

Let \(\phi:E\to C\) be the degree-two isogeny with kernel \(\{O,(0,0)\}\), and let \(\widehat\phi:C\to E\) be its dual. Away from the kernel,
\[
 \phi(x,y)=\left(x+m+\frac Nx,\ y\left(1-\frac N{x^2}\right)\right).   \tag{1.3}
\]
In particular, its first coordinate is \(y^2/x^2\). The relation \(m^2-4N=1\) gives the displayed equation for \(C\).

Let
\[
 \mathcal S(F,m)=
 \left\{p\mid F:\ p\text{ odd},\
 v_p(F)\text{ odd}\ \text{or}\ \left(\frac mp\right)=1\right\},
 \qquad s=|\mathcal S(F,m)|.                                        \tag{1.4}
\]
All Legendre symbols in (1.4) are nonzero, because \(m^2\equiv1\pmod p\).

For a positive integer \(t\), write \(t_{\rm odd}=t/2^{v_2(t)}\). Define
\[
 \varepsilon=
 \begin{cases}
  1,&b_{\rm odd}\equiv3\pmod4,\\
  0,&b_{\rm odd}\equiv1\pmod4.
 \end{cases}                                                       \tag{1.5}
\]
An alternative formula, proved in Section 5, is
\[
 \varepsilon=1
 \quad\Longleftrightarrow\quad
 m\equiv-1\pmod{64}\ \text{and}\
 F/2^{v_2(F)}\equiv1\pmod4.                                        \tag{1.6}
\]

Write \([d]\) for the squareclass of \(d\in\mathbb Q^\times\), with multiplication of classes interpreted as addition in an \(\mathbb F_2\)-vector space. Put
\[
 V_{\mathcal S}=\langle[-1],[2],[p]:p\in\mathcal S\rangle,
\]
and
\[
 V=
 \begin{cases}
 V_{\mathcal S},&\varepsilon=0,\\
 \{[d]\in V_{\mathcal S}:(d,-1)_2=1\},&\varepsilon=1.
 \end{cases}                                                       \tag{1.7}
\]
Here \((\,\cdot\,,\,\cdot\,)_2\) is the quadratic Hilbert symbol. For the signed squarefree representative of \(d\), the condition in the second line means that its **signed odd part** is \(1\bmod4\). The sign must not be discarded.

### Theorem FS1: exact Selmer description

Under (1.1),
\[
 \operatorname{Sel}_{\phi}(E/\mathbb Q)=\{1\},
 \qquad
 \operatorname{Sel}_{\widehat\phi}(C/\mathbb Q)=V.                    \tag{1.8}
\]
An explicit basis of \(V\) is
\[
 \begin{cases}
 [-1],[2],[p]\ (p\in\mathcal S),&\varepsilon=0,\\
 [2],\ [(-1)^{(p-1)/2}p]\ (p\in\mathcal S),&\varepsilon=1.
 \end{cases}                                                       \tag{1.9}
\]
Consequently,
\[
 \dim V=s+2-\varepsilon.                                           \tag{1.10}
\]

There is an exact sequence
\[
 0\longrightarrow E(\mathbb Q)/2E(\mathbb Q)
 \longrightarrow V
 \longrightarrow\operatorname{Sha}(C/\mathbb Q)[2]\longrightarrow0,                \tag{1.11}
\]
and hence
\[
 \boxed{\operatorname{rank}C(\mathbb Q)+\dim\operatorname{Sha}(C)[2]=s-\varepsilon.}
                                                                         \tag{1.12}
\]
Also,
\[
 \operatorname{Sel}_2(C/\mathbb Q)\simeq V/\langle[N]\rangle,\qquad
 \dim\operatorname{Sel}_2(C)=s+1-\varepsilon.                         \tag{1.13}
\]

The Tate-Shafarevich group in (1.11) need not be assumed finite. Its displayed 2-torsion subgroup is finite, as a quotient of a finite Selmer group.

### Explicit coverings

For every signed squarefree representative \(d\) of a class in \(V\), one has \(d\mid N\), and the smooth projective completion of
\[
 \mathcal D_d:\quad
 W^2=dU^4+mU^2V^2+\frac Nd V^4                                     \tag{1.14}
\]
is a genus-one \(\widehat\phi\)-covering with Jacobian \(C\). Here \(V\) in the quartic is a homogeneous coordinate, not the squareclass space; the context distinguishes them. Every such covering has a point over \(\mathbb R\) and every \(\mathbb Q_p\).

On the chart with nonzero \(U,V\), the covering map to \(E\) is
\[
 x=\frac{dU^2}{V^2},\qquad y=\frac{dUW}{V^3}.                        \tag{1.15}
\]
A rational point on the smooth completion exists exactly when \([d]\) lies in the rational-point subgroup of (1.11).

The defining quartic has four distinct roots over an algebraic closure: as a quadratic in \((U/V)^2\), its discriminant is \(m^2-4N=1\), and neither root is zero. Thus no singular genus-zero degeneration is being counted as a covering.

## 2. Classical inputs and conventions

For a rational isogeny \(\psi:A\to B\), use the convention
\[
 0\longrightarrow B(\mathbb Q)/\psi A(\mathbb Q)
 \longrightarrow\operatorname{Sel}_{\psi}(A/\mathbb Q)
 \longrightarrow\operatorname{Sha}(A/\mathbb Q)[\psi]\longrightarrow0.             \tag{2.1}
\]
In particular, the curve in the subscripted Selmer notation is the **source**. The ordinary multiplication-by-two sequence is
\[
 0\longrightarrow A(\mathbb Q)/2A(\mathbb Q)
 \longrightarrow\operatorname{Sel}_2(A/\mathbb Q)
 \longrightarrow\operatorname{Sha}(A/\mathbb Q)[2]\longrightarrow0.                \tag{2.2}
\]

We use classical two-isogeny descent, its \(x\)-coordinate Kummer map and quartic coverings as described in [ALP, Section 2, equations (3)–(4) and the following homogeneous spaces]. For a completion \(K\), the \(\phi\)-Kummer map on \(C(K)\) is
\[
 \delta_\phi(P)=
 \begin{cases}
 [x(P)],&x(P)\ne0,\\
 [1],&P=O\text{ or }(0,0).
 \end{cases}                                                       \tag{2.3}
\]
The special value at \((0,0)\) is the coefficient of \(x\) on \(C\), namely \(1\). The dual Kummer map on \(E\) has special value \([N]\) there.

Let
\[
 H_v=\delta_\phi(C(\mathbb Q_v)),\qquad
 \widehat H_v=\delta_{\widehat\phi}(E(\mathbb Q_v)).
\]
Local Tate duality gives
\[
 \widehat H_v=H_v^\perp                                             \tag{2.4}
\]
under the quadratic Hilbert pairing [KLO, Lemma 5 in the published article; Lemma 3.2 in the author version]. Both kernels are rational groups of order two. Their nondegenerate Weil-induced pairing has the unique nontrivial value \(-1\), so the squareclass identifications give the ordinary Hilbert symbol, without a coefficient twist.

As an independent normalization check, Cassels's formula is
\[
 \frac{\#\operatorname{Sel}_\phi(E)}
      {\#\operatorname{Sel}_{\widehat\phi}(C)}
 =\prod_v\frac{|H_v|}{2}.                                         \tag{2.5}
\]
This is [KLO, Theorem 6; author version Theorem 3.3]. It is a formula for finite Selmer groups and does not require finite \(\operatorname{Sha}\).

At an odd prime of good reduction, \(|H_p|=2\). One verification uses [DD, Lemmas 4.2(2), 4.3]: the local cokernel/kernel ratio is the Tamagawa ratio, which is one at good reduction, and the rational kernel has order two. The remaining bad-prime and dyadic calculations below are proved directly.

## 3. Triviality of the first isogeny Selmer group

### Lemma FS2: every finite-place \(x\)-valuation is even

Let \(K=\mathbb Q_p\), and let \((x,y)\in C(K)\) with \(x\ne0\). If \(v_p(x)>0\), the expression \(x^2-2mx+1\) is a unit, so
\[
 v_p(y^2)=v_p(x).
\]
If \(v_p(x)<0\), the unique term of lowest valuation in \(x^3-2mx^2+x\) is \(x^3\), so
\[
 v_p(y^2)=3v_p(x).
\]
Both equalities force \(v_p(x)\) even. This includes \(p=2\), since \(m\) is integral. The exceptional points in (2.3) have trivial squareclass. \(\square\)

Every global \(\phi\)-Selmer squareclass therefore has even valuation at every finite prime. It is represented by \(1\) or \(-1\). For real \(x<0\),
\[
 x^3-2mx^2+x<0
\]
because \(m>0\). Thus \(C(\mathbb R)\) has no point with negative \(x\), and \(H_\infty=\{1\}\). The class \(-1\) fails this local condition. This proves
\[
 \operatorname{Sel}_{\phi}(E)=\{1\}.                                \tag{3.1}
\]
This conclusion itself holds for every positive odd \(m>1\); condition (1.1) is only needed for the later uniform dyadic description.

For an elementary check of the Kummer kernel, suppose a point \((X,Y)\in C(K)\) has \(X=u^2\ne0\). The quadratic
\[
 t^2+(m-u^2)t+N=0
\]
has discriminant \(Y^2/u^2\). Its roots lie in \(K\), are nonzero, and give preimages \((t,ut)\) under (1.3), choosing the sign to recover \(Y\). The point \((0,0)\in C\) is the image of the two nonkernel rational two-torsion points of \(E\). This confirms the direction of the descent.

## 4. Every odd local image

At an odd prime \(p\nmid F\), both curves have good reduction, because their displayed discriminants are
\[
 \Delta_E=16N^2,\qquad \Delta_C=64F.
\]
Therefore \(H_p\) is the two-element unit-squareclass subgroup: Lemma FS2 puts it in that subgroup, and the good-reduction local ratio gives its size.

Now let \(p\mid F\) be odd, write \(e=v_p(F)\), and use
\[
 y^2=x\bigl((x-m)^2-F\bigr).                                        \tag{4.1}
\]

### Lemma FS3: local image at an odd bad prime

One has
\[
 H_p=
 \begin{cases}
 \{1\},&e\text{ odd or }(m/p)=1,\\
 \text{all unit squareclasses},&e\text{ even and }(m/p)=-1.
 \end{cases}                                                       \tag{4.2}
\]

**Proof.** If \(v_p(x)>0\), the factor \(x^2-2mx+1\) is \(1\bmod p\) and hence a square unit. If \(v_p(x)<0\), factor the cubic as \(x^3(1-2m/x+1/x^2)\); the parenthesized factor is again a square unit. Thus any nonunit \(x\) contributes only the trivial squareclass.

For a unit \(x\not\equiv m\pmod p\), (4.1) shows that the second factor is a square unit, since \(F\equiv0\pmod p\). Hence \(x\) must be square. A nontrivial class is possible only if \(x\equiv m\pmod p\) and \((m/p)=-1\).

Assume this last condition and put \(z=x-m\). If \(e\) is odd, \(2v_p(z)\ne e\). When \(2v_p(z)<e\), the factor \(z^2-F\) is a square times a unit in \(1+p\mathbb Z_p\), hence a square. This conflicts with the nonsquare class of \(x\). When \(2v_p(z)>e\), the right side of (4.1) has odd valuation \(e\), also impossible.

Finally suppose \(e=2k\), and write \(F=p^{2k}w\), \(w\in\mathbb Z_p^\times\). There is a residue \(t\bmod p\) such that \(t^2-w\) is a nonzero nonsquare. Indeed, counting
\[
 r^2=t^2-w
 \quad\Longleftrightarrow\quad
 (t-r)(t+r)=w
\]
over \(\mathbb F_p\) gives exactly \(p-1\) pairs and therefore
\[
 \sum_{t\in\mathbb F_p}\left(\frac{t^2-w}{p}\right)=-1.
\]
Take an integral lift of such \(t\), and put \(x=m+p^kt\). This is a nonsquare unit, but \(x(t^2-w)\) is a nonzero square modulo \(p\). Hensel lifting supplies \(y/p^k\) satisfying (4.1). The nontrivial unit class occurs, proving (4.2). \(\square\)

There is a direct reduction-theoretic interpretation. At an odd \(p\mid F\), both equations are minimal and multiplicative, since
\[
 c_4(E)=16(N+1),\qquad c_4(C)=16(4F+1)
\]
are units. Their minimal discriminant valuations are \(2e\) and \(e\), respectively. The node of \(E\bmod p\) has tangent coefficient \(m\); reduction is split precisely when \((m/p)=1\). In the split case the Tamagawa ratio is \(e/(2e)=1/2\); in the nonsplit case it is \(1/2\) for odd \(e\), and one for even \(e\). This agrees with the normalization \(|H_p|/2\) and with [DD, Theorem 6.1].

## 5. The exact prime-two correction

### Lemma FS4: a two-adic norm criterion

For \(t\in\mathbb Q_2^\times\), write \(t=2^h u\) with \(u\in\mathbb Z_2^\times\). Then
\[
 t=X^2+Y^2\text{ for }X,Y\in\mathbb Q_2
 \quad\Longleftrightarrow\quad u\equiv1\pmod4.                       \tag{5.1}
\]
This is equivalently the norm criterion from \(\mathbb Q_2(i)\), or \((t,-1)_2=1\).

For necessity, use the convention \(v_2(0)=+\infty\) and let \(r=\min(v_2(X),v_2(Y))\). Since \(t\ne0\), this minimum is finite. Unequal valuations give total valuation \(2r\) and odd part \(1\bmod4\). Equal valuations give total valuation \(2r+1\), since two odd squares sum to \(2\bmod8\); the odd part is again \(1\bmod4\).

For sufficiency, an odd unit \(u\equiv1\bmod8\) is a square in \(\mathbb Q_2\). If \(u\equiv5\bmod8\), write \(u=(\sqrt{u-4})^2+2^2\). Multiplication by \((1+i)^h\), with negative powers allowed, supplies a norm representation for \(2^hu\). The criterion that a two-adic odd unit is square exactly at residue \(1\bmod8\) follows by lifting odd roots one binary digit at a time. \(\square\)

### Lemma FS5: exact dyadic Kummer image

Under (1.1),
\[
 H_2=
 \begin{cases}
 \{1\},&\varepsilon=0,\\
 \{1,-1\},&\varepsilon=1.
 \end{cases}                                                       \tag{5.2}
\]

**Proof.** Since \((m-1)(m+1)\) is divisible by \(2^7\), one of its two factors has valuation one and the other has valuation at least six. Thus
\[
 m\equiv1\ \text{or}\ -1\pmod{64}.                                 \tag{5.3}
\]

By Lemma FS2 a nonzero \(v_2(x)\) is even. If positive, it is at least two and \(x^2-2mx+1\equiv1\bmod8\), so \(x\) is square. The negative-valuation case follows after factoring out \(x^3\), or by the involution \(x\mapsto1/x\) induced by the point \((0,0)\).

Suppose \(x\) is a unit and \(x\not\equiv m\bmod8\). Then \(r=v_2(x-m)\le2\), and
\[
 1-\frac{F}{(x-m)^2}\in1+8\mathbb Z_2.
\]
The second factor in (4.1) is a square, forcing \(x\) square. If \(m\equiv1\bmod8\), all remaining units are already squares. Here \(a\) is divisible by 32 and \(b\equiv1\bmod32\), so \(\varepsilon=0\).

If \(m\equiv-1\bmod8\), the only possible additional squareclass is \(-1\). In this case \(v_2(b)\ge5\). It remains to decide whether a point with \(x=-u^2\), \(u\) odd, exists.

Write \(z=y/u\). The equation of \(C\) becomes
\[
 z^2=-(u^4+2mu^2+1).
\]
Using \(m+1=2b\), this is equivalent to
\[
 \left(\frac{z}{2u}\right)^2+
 \left(\frac{u^2-1}{2u}\right)^2=-b.                                \tag{5.4}
\]
Thus occurrence of the class \(-1\) implies that \(-b\) is a sum of two squares in \(\mathbb Q_2\). Lemma FS4 makes this exactly \(b_{\rm odd}\equiv3\bmod4\).

Conversely suppose \(-b=X^2+Y^2\). Because \(v_2(b)\ge5\), the valuation calculation in Lemma FS4 gives \(X,Y\in4\mathbb Z_2\). Choose
\[
 u=Y+\sqrt{1+Y^2}.
\]
The square root exists, \(u\) is odd, and
\[
 u^{-1}=\sqrt{1+Y^2}-Y,\qquad
 \frac{u^2-1}{2u}=Y.
\]
Set \(z=2uX\), \(x=-u^2\), and \(y=uz\). These satisfy (5.4) and hence the equation of \(C\). This supplies the class \(-1\). Vanishing \(X\) or \(Y\) causes no exception. \(\square\)

To obtain (1.6), note that when \(b\) is even, \(a=b-1\equiv-1\bmod32\), and
\[
 F/2^{v_2(F)}=a\,b_{\rm odd}\equiv-b_{\rm odd}\pmod4.
\]
When \(a\) is even, \(b_{\rm odd}=b\equiv1\bmod32\), so \(\varepsilon=0\).

### A binary expression for the factorial unit

For the factorial specialization the odd unit can also be specified directly from the binary digits. Write
\[
 n=\sum_{j\ge0}\beta_j2^j,\qquad
 s_2(n)=\sum_j\beta_j,\qquad J(n)=\sum_j\beta_j\beta_{j+1}.
\]
Then
\[
 \boxed{\frac{n!}{2^{v_2(n!)}}
 \equiv(-1)^{\,n-s_2(n)-\lfloor n/2\rfloor+J(n)}\pmod4.}             \tag{5.5}
\]

Indeed, if \(O(t)\) is the product of the odd positive integers at most \(t\), then
\[
 \frac{n!}{2^{v_2(n!)}}=\prod_{k\ge0}O(\lfloor n/2^k\rfloor),
 \qquad O(t)\equiv(-1)^{\lfloor(t+1)/4\rfloor}\pmod4.
\]
For each integer \(t\),
\[
 \lfloor(t+1)/4\rfloor=\lfloor t/4\rfloor+
 {\bf1}_{t\equiv3\pmod4}.
\]
The first terms sum to
\[
 \sum_{k\ge0}\lfloor n/2^{k+2}\rfloor
 =v_2(n!)-\lfloor n/2\rfloor
 =n-s_2(n)-\lfloor n/2\rfloor,
\]
and the indicators count precisely the adjacent pairs of binary digits equal to \(11\). This proves (5.5), without enumeration. Modulo two, the floor-tail sum equals \(\sum_{j\ge2}\beta_j=s_2(\lfloor n/4\rfloor)\). Thus an equivalent shorter formula is
\[
 \frac{n!}{2^{v_2(n!)}}
 \equiv(-1)^{\,s_2(\lfloor n/4\rfloor)+J(n)}\pmod4.                  \tag{5.6}
\]
Together with (1.6), this determines the dyadic correction from the root's sign modulo 64 and a binary statistic of \(n\).

## 6. From the local images to the entire dual Selmer group

For odd \(p\), the two-element unit-squareclass subgroup of \(\mathbb Q_p^\times/\mathbb Q_p^{\times2}\) is its own Hilbert-orthogonal complement. The Hilbert symbol of two units is one, and nondegeneracy proves the assertion. At two, the orthogonal complement of \(\langle-1\rangle\) is the norm subgroup of \(\mathbb Q_2(i)\), described in Lemma FS4.

Combine local duality (2.4) with Sections 3–5:

| Place | \(H_v\) | Dual condition on \([d]\) |
| --- | --- | --- |
| Odd \(p\in\mathcal S\) | Trivial | None |
| Odd \(p\mid F,\ p\notin\mathcal S\) | Unit squareclasses | \(v_p(d)\) even |
| Odd \(p\nmid F\) | Unit squareclasses | \(v_p(d)\) even |
| \(2,\ \varepsilon=0\) | Trivial | None |
| \(2,\ \varepsilon=1\) | \(\langle-1\rangle\) | Signed odd part of \(d\) is \(1\bmod4\) |
| Real place | Trivial | No sign restriction |

The Selmer definition therefore gives precisely (1.7). There are no further cross-prime conditions: each place has been accounted for, and the only condition that couples prime signs is the single displayed dyadic one.

For \(\varepsilon=0\), the squareclasses \(-1,2,p\) are independent by signs and prime valuations. For \(\varepsilon=1\), the dyadic condition removes exactly one dimension, because \((-1,-1)_2=-1\). Multiplying each \(p\equiv3\bmod4\) by \(-1\) gives the basis in (1.9); valuations again prove its independence. This proves (1.8)–(1.10).

For a separate check of every constant term, the factors in (2.5) are
\[
 \frac{|H_\infty|}{2}=\frac12,\qquad
 \frac{|H_2|}{2}=2^{\varepsilon-1},\qquad
 \frac{|H_p|}{2}=
 \begin{cases}
  1/2,&p\in\mathcal S,\\
  1,&p\text{ odd},\ p\notin\mathcal S.
 \end{cases}
\]
Their product is \(2^{-s+\varepsilon-2}\). With (3.1), Cassels's formula reproduces \(\#V=2^{s+2-\varepsilon}\).

## 7. Rational points, Tate-Shafarevich classes, and covering equations

Apply (2.1) to \(\phi\). Its Selmer group is trivial, so
\[
 C(\mathbb Q)=\phi E(\mathbb Q),\qquad \operatorname{Sha}(E)[\phi]=0.               \tag{7.1}
\]
Since \(\widehat\phi\phi=[2]\),
\[
 \widehat\phi C(\mathbb Q)=2E(\mathbb Q).                            \tag{7.2}
\]

On the Tate-Shafarevich groups,
\[
 \operatorname{Sha}(C)[\widehat\phi]=\operatorname{Sha}(C)[2].                                  \tag{7.3}
\]
One inclusion follows from \(\phi\widehat\phi=[2]\). Conversely, if \(2\xi=0\), then \(\phi(\widehat\phi\xi)=0\); (7.1) forces \(\widehat\phi\xi=0\). This is valid even if the full groups have divisible parts.

Applying (2.1) to the dual isogeny, together with (7.2)–(7.3), gives exactly (1.11). The group \(E(\mathbb Q)[2]\) has four elements, so
\[
 \dim_{\mathbb F_2}E(\mathbb Q)/2E(\mathbb Q)
 =\operatorname{rank}E(\mathbb Q)+2.
\]
Isogenous curves have equal Mordell-Weil rank: their maps compose to multiplication by two and become isomorphisms after tensoring with \(\mathbb Q\), with \(\tfrac12\widehat\phi\) inverse to \(\phi\). Taking dimensions proves (1.12).

For completeness, \(C\) has exactly one nonzero rational point of order two. Its other two roots are \(m\pm\sqrt{F}\), and
\[
 (m-1)^2<m^2-1<m^2
\]
for \(m>1\). Hence \(F\) is nonsquare. The standard isogeny Selmer sequence, with its kernel term kept correctly, gives
\[
 0\to
 E(\mathbb Q)[\phi]/\widehat\phi(C(\mathbb Q)[2])
 \to V\to\operatorname{Sel}_2(C)\to\operatorname{Sel}_\phi(E).
\]
See [CP, equation (2.3)] for this form. The initial term has order two and maps to the class \([N]\), the Kummer value of \((0,0)\in E\). It is nontrivial since \(a^2<N<(a+1)^2\). The final group is trivial, proving (1.13).

The standard descent quartic in [ALP] is
\[
 dW^2=d^2U^4+mdU^2V^2+NV^4;
\]
dividing by \(d\) gives (1.14). Formula (1.15) verifies its map by substitution. Smooth completion is necessary: points with \(U=0\) or \(V=0\) supply some of the identity and torsion cases.

The four known rational two-torsion squareclasses on \(E\) are
\[
 [1],\quad[N],\quad[-a],\quad[-b].                                  \tag{7.4}
\]
Their coverings have visible rational points: for \(d=1\) take \(V=0\); for \(d=N\) take \(U=0\); for \(d=-a\) or \(-b\) take \(U=V=1,\ W=0\). Formula (1.14) is valid for these representatives even if they are not squarefree. The two negative classes are independent, because neither is square and their product \([N]\) is nontrivial.

Thus quotienting \(V\) by the known torsion subspace \(\langle[-a],[-b]\rangle\) leaves precisely
\[
 s-\varepsilon
\]
dimensions to be supplied by independent rational points or by \(\operatorname{Sha}(C)[2]\). A locally soluble quartic without a rational point supplies a Tate-Shafarevich class; it is not a contradiction to the existence of \(m\).

## 8. What the factorial valuations force

At a Brown solution, the favorable set has an especially transparent description:
\[
 \mathcal S=
 \{p\le n:\ p\text{ odd},\
 p\equiv1\pmod4\ \text{or}\ p\mid a\ \text{or}\ v_p(n!)\text{ odd}\}.
                                                                         \tag{8.1}
\]
Indeed \(m=2a+1\) is \(1\bmod p\) when \(p\mid a\), and \(-1\bmod p\) when \(p\mid b\). Consequently every prime \(1\bmod4\) is favorable, whatever its allocation. A prime \(3\bmod4\) can fail to be favorable only when it belongs to \(b\) with even factorial valuation.

In particular,
\[
 s=K(n)+
 \#\{p\le n:p\equiv3\pmod4,\ v_p(n!)\text{ even},\ p\mid a\}
 \ \ge K(n).                                                       \tag{8.2}
\]
This is an exact disjoint decomposition. Equations (1.12)–(1.13), together with \(0\le\varepsilon\le1\), prove (0.2)–(0.3).

### Proposition FS6: recalled prime-count input in a fixed progression

This is the \(h=2\), odd-valuation specialization of the earlier result JVR.3 in the live joint-valuation/residue-support manuscript [JVR]. In that notation the constant is \(b_{2,1}=\log2\). The count itself is not a new claim of this branch; the proof below makes the Selmer application self-contained. For \(K(n)\), take \(d=4\) and the three cells \((1,0),(1,1),(3,1)\).

Fix coprime integers \(c,q\), \(q\ge2\). Then
\[
 \#\{p\le n:p\equiv c\pmod q,\ v_p(n!)\text{ odd}\}
 =
 \left(\frac{\log2}{\varphi(q)}+o(1)\right)\frac n{\log n}.            \tag{8.3}
\]

**Proof.** Primes \(p\le\sqrt n\) contribute at most \(\sqrt n=o(n/\log n)\). For \(p>\sqrt n\),
\[
 v_p(n!)=\lfloor n/p\rfloor.
\]
For any fixed \(j\ge0\), valuation \(2j+1\) is therefore realized on
\[
 \frac n{2j+2}<p\le\frac n{2j+1}.                                  \tag{8.4}
\]
For each fixed finite collection \(0\le j\le J\), the prime number theorem in the fixed progression \(c\bmod q\) gives a total of
\[
 \left[
 \frac1{\varphi(q)}
 \sum_{j=0}^{J}\left(\frac1{2j+1}-\frac1{2j+2}\right)+o(1)
 \right]\frac n{\log n}.
\]
The uncounted primes lie below \(n/(2J+3)\), apart from the already negligible small-prime contribution. Their limsup after division by \(n/\log n\) is at most \(1/(2J+3)\), using the ordinary prime number theorem; the progression version would give a smaller upper bound.

First let \(n\to\infty\) for fixed \(J\), then let \(J\to\infty\). The alternating harmonic sum tends to \(\log2\). This proves (8.3). Only fixed-modulus PNT is used; see [SP, Theorem 2.1]. No uniform result over a growing number of intervals or growing modulus is assumed. \(\square\)

Taking \(q=4,c=3\) in (8.3), and adding the PNT count for \(p\equiv1\bmod4\), proves (0.4). The coefficient is not merely the contribution of primes above \(n/2\): all odd valuation bands contribute the alternating harmonic sum.

A useful exact cardinality consequence is
\[
 \#\operatorname{Sel}_2(C_m)\ge2^{K(n)}.                             \tag{8.5}
\]
For any rank upper bound \(r(C_m)\le R\), whether proved separately or explicitly assumed, one also has
\[
 \#\operatorname{Sha}(C_m)[2]\ge2^{\max(0,K(n)-1-R)}.                              \tag{8.6}
\]
The qualification on \(R\) is essential; no such small rank bound is supplied here.

## 9. First gap and the next lemma

### What has actually been narrowed

A further Brown solution cannot have both small Mordell-Weil rank and small Tate-Shafarevich 2-torsion on \(C_m\). The exact allowed space is (1.7), not an unspecified collection of local constraints. All its covering classes are given by (1.14).

If \(r(C_m)\le \rho n/\log n\) along a hypothetical unbounded Brown sequence, for a fixed \(\rho<(1+\log2)/2\), then
\[
 \dim\operatorname{Sha}(C_m)[2]\ge
 \left(\frac{1+\log2}{2}-\rho-o(1)\right)\frac n{\log n}.
\]
This is a conditional deduction with the rank bound explicit. It is not an unconditional lower bound for either rank or \(\operatorname{Sha}[2]\) separately.

### First unresolved step toward exclusion

There is no established upper bound, for this factorial specialization, that contradicts
\[
 r(C_m)+\dim\operatorname{Sha}(C_m)[2]=s-\varepsilon.
\]
Large Selmer groups and nontrivial Tate-Shafarevich groups are allowed. Ordinary local solubility, even at every place, is already fully satisfied by the explicit covering space.

A sufficient pointwise next inequality would be
\[
 r(C_m)+\dim\operatorname{Sha}(C_m)[2]<K(n)-1                                    \tag{9.1}
\]
on a specified remaining range. No proof of (9.1) is given. An asymptotic upper bound with coefficient strictly below \((1+\log2)/2\) would yield eventual exclusion, with an unspecified onset unless effective constants were also established. Full classification would still require the resulting finite gap to be covered by existing evidence or a separate proof.

Equation (9.1) identifies the missing quantitative theorem; naming it does not establish it. It cannot be justified by a generic expectation of small ranks, average Selmer statistics, or an assumption that locally soluble quartics have rational points.

### Next structural lemma to investigate

The explicit basis makes a more concrete, intermediate question possible:

> For the squareclasses in (1.9), determine the classes in
> \(V/\langle[N]\rangle\simeq\operatorname{Sel}_2(C_m)\) that lift under
> \(\operatorname{Sel}_4(C_m)\to\operatorname{Sel}_2(C_m)\), by an explicit
> higher-descent obstruction retaining \(a,b\) and their full prime-power
> valuations.

The map here is induced by \(C_m[4]\xrightarrow{[2]}C_m[2]\). A proof would distinguish genuinely global information from the local conditions already exhausted. The known rational subgroup \(\langle[-a],[-b]\rangle\) must be retained. No formula for this obstruction or bound on its rank is claimed.

A computed or proved nontrivial obstruction for one covering would identify a Tate-Shafarevich phenomenon; it would not on its own exclude the Brown parameter. Any exclusion must explain why the whole necessary structure cannot occur.

## 10. Adversarial checks and limitations

1. **Isogeny direction.** The trivial group is \(\operatorname{Sel}_{\phi}(E)\), whereas the explicit large group is \(\operatorname{Sel}_{\widehat\phi}(C)\). The three dimensions are \(s+2-\varepsilon\) for this dual group, \(s+1-\varepsilon\) for \(\operatorname{Sel}_2(C)\), and \(s-\varepsilon\) for rank plus \(\operatorname{Sha}(C)[2]\).

2. **Torsion kernel.** In the sequence relating the three Selmer groups, the initial group is the kernel of the relevant isogeny, not all of the target's two-torsion. Here it removes the specific nontrivial class \([N]\). The direct argument (7.1)–(7.3) independently establishes the rank/Sha identity.

3. **The prime two.** No inference from a nonminimal dyadic discriminant is used. Lemma FS5 computes the Kummer image itself and preserves the root's sign. The simplification \(m>0\) is used at the real place and must not be replaced by an untracked quadratic twist.

4. **Factor two in source formulas.** The published KLO Lemma 7 prints the local image size equal to a Tamagawa ratio. With the stated definitions it requires division by two on the image-size side; its good-reduction remark and [DD, Lemma 4.2(2)] make the normalization explicit. This manuscript uses KLO's correctly normalized local-duality lemma and Cassels product, proves bad local images directly, and keeps \(|H_v|/2\) throughout.

5. **Local versus global.** Every basis class yields an everywhere locally soluble quartic. This does not assert a rational point, and a failure of rational solubility is compatible with a Brown solution.

6. **No hidden finiteness premise.** Only finite Selmer groups and \(\operatorname{Sha}[2]\) occur. Finiteness of the entire Tate-Shafarevich group, BSD, and parity identifications involving divisible parts are not imported.

7. **Asymptotic quantifiers.** The PNT argument fixes the interval cutoff before taking \(n\to\infty\). It gives no effective onset. The exact lower bound \(K(n)-1\) does not have this asymptotic limitation.

8. **Scope of the method.** The exact theorem applies to all positive consecutive \(a,b\) with \(32\mid ab\). Its existence is not special to factorials. The factorial specialization forces the uniformly large prime set in (0.1), but no established upper bound contradicts it.

9. **Evidence status.** The proof was checked in parallel for local signs, the dyadic norm criterion, the binary unit identity, Selmer orientation, torsion dimensions, and the prime-count limit. It remains AI-written mathematics pending independent review. No human verification, Lean build, or computational experiment is claimed.

## 11. Coordination and provenance

The initial mandatory reads were AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main. Additional scope checks included the December 14 integration, the proof tree, INDEX.md, the relevant Frey two-isogeny papers, and the marked cubic-field Selmer work.

The parent files ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md referenced by AGENTS.md were not available in this environment. The explicit user instruction to do pure mathematics and edit only this manuscript was followed.

All 20 pre-existing research branches and their topic manuscripts were inspected, using three parallel read-only audits. Their scope ledger was:

| Branch or branch group | Scope checked |
| --- | --- |
| research/pro-01-quadratic-rank | Distinguished ramified squareclass and dyadic kernel |
| research/pro-02-fundamental-unit | Exact factorial coefficient and short Pell periods |
| research/pro-03-binomial-pell | Binomial order hierarchy and finite-local realization |
| research/pro-06-automorphic | Residual conductor and coupled modular conditions |
| research/pro-07-factoradic | Carries, zero runs, and global-sign prefixes |
| research/pro-08-integral-points | Fermat twists, conductors, and fixed-curve barriers |
| research/pro-09-exact-structures | Characters, Gram forms, and ideal lifts |
| research/pro-10-independent | Exterior-prime false positives and local limitations |
| research/wilson-smooth-density-2026-12-13 | Wilson squareclasses, valuation rank, and smoothness |
| research/web-A6.109 | Continued-fraction periods and exact terminal coefficients |
| research/web-E2.12 | Residual power-free heights and two-sided mass |
| research/web-R3.83 | Mixed prefixes, carries, and terminal quotient digits |
| research/web-character-template-distance | Residue-class placement and distance from templates |
| research/web-even-reflection-norm-descent | Even factorial-polynomial fields and norm descent |
| research/web-factorial-order-exponent | Quadratic-order exponents and local analytic invariants |
| research/web-gap-three-cubic-collision | Noncoprime roots at gap three |
| research/web-higher-intersection-determinants | Multiple-index assignment intersections and counts |
| research/web-joint-valuation-residue-support | Joint prime-residue and valuation support |
| research/web-odd-division-field-maximality | Odd torsion images, entanglement, and field degrees |
| research/web-odd-kummer-rigidity | Odd factorial-polynomial Kummer relations |

The eight PRO branches and the Wilson branch were ancestors of the base main. The latest changed neighboring manuscript, odd-division-field-maximality at aac37d228ed335840b94085abd1b14f7a6bdc56a, was reread before reservation; its scope remained odd division fields.

The new branch and manuscript were both absent before creation. The reservation was committed immediately after branch creation. The subsequent remote read verified its tip as b61b5077d8cc7261635201b75a0437009b9de6f6 and rechecked every branch. There were no open pull requests at the pre-reservation check and no overlapping reservation was found.

At the final pre-commit recheck, main remained at the same base and there were no open pull requests. The later branch research/web-frey-archimedean-degree, at f234642f6ab7e68d83513cdf50e2f61e070191b4, was read: it explicitly acknowledges this branch's prior Selmer reservation and reserves period areas, modular degree, and Faltings-height normalization instead. The updated joint-valuation-residue-support manuscript at 8f1bcc26a253f70ccb7b9c249f57e40602ed6c88 was also reread; it acknowledges this reservation and retains its support/stability/congruence scope. Its pre-existing JVR.3 supplies the prime-count input just credited in Section 8. Neither recheck requires a change of scope.

This manuscript does not duplicate the existing isogeny discriminant envelopes, odd division-field work, or the strict Selmer group for the different CM curve \(y^2=x^3+n!\). Shared indexes and the claims database are unchanged.

After the full manuscript was pushed at [f3def2c152086ecc5e44418f623e1cb6206ca4a1](https://github.com/glorpware/brocard-problem/commit/f3def2c152086ecc5e44418f623e1cb6206ca4a1), two independent AI readers audited the assembled proof and verified the cited classical statements. No substantive gap was reported. The final wording makes the scaled inverse isogeny explicit and states the valuation-at-zero convention. This review does not change the pending-independent-review status.

The post-push reservation check found that odd-division-field-maximality had advanced to 08ea1940ea30e3d6da31b9240def2f5af25dcbcd. Its continuation was inspected: the added two-adic division-field and adelic-intersection work explicitly excludes Selmer groups and ranks and acknowledges this reservation. The subsequent pre-final-commit check found no further branch changes and no open PRs. Comparison with the recorded base verified that this branch changes only the owned manuscript.

No Lean, research code, numerical experiment, enumeration, or counterexample search was performed. Repository reads, manuscript commits and source inspection were the only tool-assisted activities.

## 12. Verified primary sources and repository antecedent

**[JVR]** Repository manuscript *Joint prime residues and factorial valuations in consecutive factors*, local result JVR.3 and equations (3.1)–(3.3), on research/web-joint-valuation-residue-support. The current text was read at 8f1bcc26a253f70ccb7b9c249f57e40602ed6c88. It proves the more general joint prime count; its \(h=2\) specialization is reproduced in Section 8. This is AI-written repository work pending review, distinct from the published classical inputs below. [Pinned manuscript](https://github.com/glorpware/brocard-problem/blob/8f1bcc26a253f70ccb7b9c249f57e40602ed6c88/docs/research/web-joint-valuation-residue-support.md).

**[ALP]** Julián Aguirre, Álvaro Lozano-Robledo and Juan Carlos Peral, *Elliptic curves of maximal rank*, author manuscript, Section 2, printed pp. 3–4. The Kummer exact sequences, quartic coverings and squareclass-support argument were read. These are classical descent inputs, not claimed as new here. [Author PDF](https://alozano.clas.uconn.edu/wp-content/uploads/sites/490/2014/01/ALP-2-23-07.pdf).

**[KLO]** Zev Klagsbrun and Robert J. Lemke Oliver, *The distribution of the Tamagawa ratio in the family of elliptic curves with a two-torsion point*, Research in the Mathematical Sciences 1, article 15 (2014), DOI 10.1186/s40687-014-0015-4. Read the published Lemma 5 (local duality), Theorem 6 (Cassels product), and definitions of the local images; compare author-version Lemma 3.2 and Theorem 3.3 on printed p. 4. The normalization issue in Lemma 7 is handled in Section 10. [Published article](https://link.springer.com/article/10.1186/s40687-014-0015-4) · [Author PDF](https://lemkeoliver.github.io/papers/12-TamagawaTwoTorsion.pdf).

**[DD]** Tim Dokchitser and Vladimir Dokchitser, *Local invariants of isogenous elliptic curves*, Transactions of the American Mathematical Society 367 (2015), 4339–4358; arXiv:1208.5519v4. Read Notation 4.1, Lemmas 4.2(2) and 4.3 on printed p. 8, and Theorem 6.1 on printed p. 14. These verify the local cokernel/kernel normalization and the multiplicative-reduction comparison. [Primary text](https://arxiv.org/pdf/1208.5519).

**[CP]** Jerson Caro and Hector Pasten, *On the fibres of an elliptic surface where the rank does not jump*, Bulletin of the Australian Mathematical Society 108 (2023), 276–282, DOI 10.1017/S0004972722001368. Read the multiplication-by-two sequence and equation (2.3), printed p. 279, to verify the exact torsion-kernel term. No rank theorem from this paper is invoked. [Publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/65EB1F7EF72A498724E6D7551A76C920/S0004972722001368a.pdf/on-the-fibres-of-an-elliptic-surface-where-the-rank-does-not-jump.pdf).

**[SP]** Ivan Soprounov, *A short proof of the prime number theorem for arithmetic progressions*, author-hosted note, Theorem 2.1, p. 1. Read the fixed-modulus PNT statement used in Proposition FS6. Its nonvanishing input is classical; no effectiveness or growing-modulus extension is imported. [Author PDF](https://academic.csuohio.edu/soprunov-ivan/wp-content/uploads/sites/93/2023/02/primes.pdf).

Cassels's original 1965 paper is the source attributed by KLO for (2.5); this run verified the formula in KLO's readable primary article and does not claim to have rechecked Cassels's original proof. The broader use of isogeny imbalance to produce large Selmer groups is established in this literature. The contribution recorded here is the explicit consecutive-factor specialization and its factorial forcing, not a priority claim for that general mechanism.
