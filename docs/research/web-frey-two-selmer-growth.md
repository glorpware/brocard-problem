# Factorial Frey curves: Selmer groups, a reciprocity matrix, and explicit Sha classes

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> [E3.66–75](../../branches/E-selmer-growth.md) record the reviewed
> deductions FS1–10. [E3.76–79](../../branches/E-cross-residue-rank.md)
> resolve the proposed rank target (19.1) and give a quantitative bound.
> [Low ranks](../../branches/E-rank-spacing.md) impose an additional
> counting restriction. The [Dirichlet GRH estimates](../../branches/E-character-rank.md)
> use the separate hypothesis B3.15.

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

### Finalized continuation: an explicit higher-descent obstruction

Sections 13--20 resolve the first higher-descent question from the original closeout. The Cassels--Tate pairing on \(V\) is a finite quadratic-residue matrix with every local factor specified. Its radical is \(\operatorname{Sel}_2(E)\), and modulo \([N]\) it is the image of \(\operatorname{Sel}_4(C_m)\to\operatorname{Sel}_2(C_m)\).

If \(t\) counts primes \(q\equiv3\bmod4\) to odd exponent in the upper neighbor \(b\), there is an explicitly represented orthogonal summand
\[
 (\mathbb Z/2\mathbb Z)^{2\lfloor t/2\rfloor}
 \subseteq\operatorname{Sha}(C_m)[2^\infty].
\]
Every nonzero class in it has an everywhere locally soluble quartic with no rational point. This depends on allocation; no growth assertion for \(t\) at every Brown index is made. The complete matrix, independent local criterion, higher filtration and remaining gap follow below. No new index is excluded.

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
The uncounted primes are at most \(n/(2J+3)\), apart from the already negligible small-prime contribution. Their limsup after division by \(n/\log n\) is at most \(1/(2J+3)\), using the ordinary prime number theorem; the progression version would give a smaller upper bound.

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

### Original next structural lemma, resolved in the continuation

The explicit basis makes a more concrete, intermediate question possible:

> For the squareclasses in (1.9), determine the classes in
> \(V/\langle[N]\rangle\simeq\operatorname{Sel}_2(C_m)\) that lift under
> \(\operatorname{Sel}_4(C_m)\to\operatorname{Sel}_2(C_m)\), by an explicit
> higher-descent obstruction retaining \(a,b\) and their full prime-power
> valuations.

The map here is induced by \(C_m[4]\xrightarrow{[2]}C_m[2]\). The known rational subgroup \(\langle[-a],[-b]\rangle\) must be retained. This was the open lemma at the first closeout. Sections 13--16 now give the complete obstruction formula, its radical, and an independent local description. The current gap is stated in Section 19.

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


## 13. Continuation: an explicit higher-descent obstruction

This continuation resumes the same branch at 0ec9c0b85c23a384408aee8d1269867e5973fb4b and resolves the original Section 9's next lemma. The Brocard classification remains open. All deductions remain **AI-written mathematics pending independent review**.

Retain
\[
 b=a+1,\quad N=ab,\quad m=a+b>0,\quad32\mid ab,\quad
 \phi:E\to C,\quad\widehat\phi:C\to E.
\]
The space \(V\), its bases, and \(\mathcal S,s,\varepsilon\) are as in FS1.
Let \(\beta\) be the Cassels--Tate pairing on \(V\), pulled back from
\(\operatorname{Sha}(C)[\widehat\phi]=\operatorname{Sha}(C)[2]\). Write its values multiplicatively in \(\{1,-1\}\), identifying \(0,1/2\in\mathbb Q/\mathbb Z\) with \(1,-1\).

For a signed squarefree representative \(d\), put
\[
 \alpha_p(d)=v_p(d)\in\{0,1\},\qquad d_p=d/p^{\alpha_p(d)}.
\]
At odd primes use the Legendre symbol of the unit \(d_p\); at two use
\((w/2)=(-1)^{(w^2-1)/8}\) for odd signed integers \(w\).

### Theorem FS7: the complete reciprocity matrix

For \([d],[e]\in V\),
\[
 \boxed{\displaystyle
 \beta(d,e)=\prod_{p\mid b}
 \left(\frac{d_p}{p}\right)^{\alpha_p(e)}
 \left(\frac{e_p}{p}\right)^{\alpha_p(d)}.}                         \tag{13.1}
\]
The prime two occurs exactly when \(b\) is even. The expression is well-defined on squareclasses, bilinear, symmetric and alternating.

Choose a basis \(g_1,\ldots,g_v\) of \(V\), and define
\[
 (-1)^{M_{ij}}=\beta(g_i,g_j),\qquad
 \rho=\operatorname{rank}_{\mathbb F_2}M,\qquad W=\operatorname{rad}\beta.
\]
Then
\[
 \boxed{W\simeq\operatorname{Sel}_2(E),}                            \tag{13.2}
\]
using the injection induced by \(\phi:E[2]\to C[\widehat\phi]\). Under
\(q:V\to V/\langle[N]\rangle\simeq\operatorname{Sel}_2(C)\),
\[
 \boxed{\operatorname{im}(\operatorname{Sel}_4(C)\to
 \operatorname{Sel}_2(C))=q(W)=W/\langle[N]\rangle.}                 \tag{13.3}
\]

Writing \(r\) for the common rank, and
\(t_E=\dim\operatorname{Sha}(E)[2]\), \(t_C=\dim\operatorname{Sha}(C)[2]\),
\[
 \boxed{r+t_E=s-\varepsilon-\rho,\qquad t_C-t_E=\rho,}              \tag{13.4}
\]
\[
 \dim\operatorname{im}(\operatorname{Sel}_4(C)\to\operatorname{Sel}_2(C))
 =s+1-\varepsilon-\rho.                                           \tag{13.5}
\]
In particular,
\[
 \rho\text{ is even},\quad0\le\rho\le s-\varepsilon,\quad
 r\le s-\varepsilon-\rho,\quad t_C\ge\rho.                         \tag{13.6}
\]
No finiteness hypothesis on full Tate--Shafarevich groups is used.

The classical radical statements are [PS, Proposition 2.9], [HD, Theorem 2.1] and [FSS, Section 4 and Theorem 6.3]. The family-specific formula and its local factors are proved next.

## 14. Proof of the pairing formula

### 14.1 A pushout function from the split cubic

In coordinates \(U,Z,W_0\), the original covering satisfies
\[
 D_d:\quad W_0^2=dU^4+mU^2Z^2+(N/d)Z^4,\qquad
 dW_0^2=(dU^2+aZ^2)(dU^2+bZ^2).                                  \tag{14.1}
\]
For \(\pi_d:D_d\to E\), take
\[
 f_d=(dU^2+aZ^2)/Z^2=(x+a)\circ\pi_d.                             \tag{14.2}
\]
Since \(\operatorname{div}_E(x+a)=2[T_a]-2[O]\), \(T_a=(-a,0)\),
one has \(\operatorname{div}(f_d)=2B_d\) with
\(B_d=\pi_d^*([T_a]-[O])\). Pullback on Jacobians is \(\phi:E\to C\).
Thus the class of \(B_d\) in \(\operatorname{Pic}^0(D_d)\simeq C\) is
\(\phi(T_a)=(0,0)\), the nonzero point in \(C[\widehat\phi]\).
This makes \(f_d\) a pushout function for the next isogeny descent.

The classical formula [HD, Section 3, printed pp. 7--8] gives
\[
 \beta(d,e)=\prod_v(f_d(P_v),e)_v,\qquad P_v\in D_d(\mathbb Q_v),    \tag{14.3}
\]
with points avoiding zeros and poles. Local duality ensures independence of local choices; Hilbert reciprocity makes rational constant rescaling harmless. A smooth local curve has points outside the finite excluded set.

Equivalently choose \(P=(x,y)\in E(\mathbb Q_v)\) with \([x]=[d]\); its preimage on \(D_d\) exists, and
\[
 \lambda_v(d,e)=(x+a,e)_v.                                        \tag{14.4}
\]
Generic points suffice; local constancy handles exceptional torsion coordinates.

### 14.2 Odd primes and infinity

For odd \(p\),
\[
 \lambda_p(d,e)=
 \begin{cases}
 (d,e)_p,&p\mid a,\\
 (-1)^{\frac{p-1}{2}\alpha_p(d)\alpha_p(e)},&p\mid b,\\
 1,&p\nmid ab.
 \end{cases}                                                     \tag{14.5}
\]
For \(p\mid a\), if \(v_p(x)\le0\), the ratio \(1+a/x\) is a square unit.
If \(v_p(x)>0\), then \(x+b\equiv1\bmod p\) is square; the curve forces
\([x+a]=[x]\).

For \(p\mid b\), nonpositive \(v_p(x)\) makes \(1+b/x\) square, hence \(x+a\) square. Positive \(v_p(x)\) gives \([x+a]=[-1]\), trivial when \(p\equiv1\bmod4\). Suppose \(p\equiv3\bmod4\) and \(h=v_p(b)\) is odd. A positive \(k=v_p(x)\) must be odd: \(k<h\) would make \(x(x+b)\) square, contradicting the nonsquare \(x+a\); \(k>h\) forces \(k+h\) even; \(k=h\) is already odd. Negative \(k\) is even by the leading cubic term. Therefore \([x+a]=[-1]^{\alpha_p(d)}\). If \(h\) is even instead, \(p\notin\mathcal S\); \(d,e\) and \(x+a\) are units modulo squares, so the Hilbert factor is one.

At an odd good prime, \(e\) is a unit modulo squares and \(v_p(x+a)\) is even. Negative \(v_p(x)\) is covered by the cubic leading term; near \(x=-a\), the other two factors are units; the remaining integral cases are immediate. This proves the final line.

At infinity the generic \(x\) lie in \((0,\infty)\) or \((-b,-a)\), where the signs of \(x\) and \(x+a\) agree. Hence
\[
 \lambda_\infty(d,e)=(d,e)_\infty.                                \tag{14.6}
\]

### 14.3 Every dyadic factor

Define \(\chi(d)\in\mathbb F_2\) by \((d,-1)_2=(-1)^{\chi(d)}\).
For \(d=2^\alpha u\), \(u\) odd, this is \((u-1)/2\bmod2\). Then
\[
 \lambda_2(d,e)=
 \begin{cases}
 (d,e)_2,&32\mid a,\\
 1,&32\mid b,\ \varepsilon=1,\\
 (-1)^{\chi(d)\chi(e)},&32\mid b,\ \varepsilon=0.
 \end{cases}                                                     \tag{14.7}
\]
If \(h=v_2(a)\ge5\) and \(v_2(x)\le h-3\), then \(1+a/x\in1+8\mathbb Z_2\) is square. Otherwise \(v_2(x)\ge h-2\ge3\), so \(x+b\equiv1\bmod8\) is square. Both give \([x+a]=[x]\).

If \(h=v_2(b)\ge5\) and \(v_2(x)\le h-3\), the square ratio \(1+b/x\) forces \(x+a\) square. Otherwise \(v_2(x)\ge3\), and \(x+a\equiv-1\bmod8\). Only the classes \(1,-1\) occur. For \(\varepsilon=1\), every allowed \(e\) satisfies \((e,-1)_2=1\).

For \(\varepsilon=0\), write \(a=-s_0^2\) over \(\mathbb Q_2\), since
\(-a=1-b\equiv1\bmod32\). If \(x+a=t_0^2\), the norm identity
\(x=s_0^2+t_0^2\) gives \(\chi(d)=0\). If \(x+a=-t_0^2\), then
\[
 -b/x=1+\bigl(y/(xt_0)\bigr)^2
\]
is a norm. Since \(\chi(-b)=1\), it follows that \(\chi(d)=1\).
This proves (14.7).

### 14.4 Hilbert reciprocity

For odd \(p\), with \(d=p^\alpha d_p,\ e=p^\gamma e_p\),
\[
 (d,e)_p=(-1)^{\frac{p-1}{2}\alpha\gamma}
                    (d_p/p)^\gamma(e_p/p)^\alpha.                \tag{14.8}
\]
At two, write \(d=2^\alpha u,\ e=2^\gamma v\), and set
\(\omega(u)=(u^2-1)/8\bmod2\). Then
\[
 (d,e)_2=(-1)^{\chi(d)\chi(e)+\alpha\omega(v)+\gamma\omega(u)}.       \tag{14.9}
\]
Multiply (14.3) by \(\prod_v(d,e)_v=1\). Infinity and all primes of \(a\) cancel. At odd primes of \(b\), (14.5) cancels the diagonal sign in (14.8). For even \(b\), the first exponent in (14.9) cancels (14.7) when \(\varepsilon=0\); when \(\varepsilon=1\) it is already zero on \(V\). Only the residue-symbol factors in (13.1) remain. For even \(a\), its whole dyadic factor cancels instead.

The expression is bilinear on squareclasses; diagonal values are squares of signs and equal one. This also verifies alternation directly.

### 14.5 Radical and dimensions

The isogeny Selmer sequence injects \(j:\operatorname{Sel}_2(E)\to V\), since \(\operatorname{Sel}_{\phi}(E)=0\). Its image is the isogeny-pairing radical [PS, Proposition 2.9]. The ordinary pairing on \(\operatorname{Sel}_2(C)\) is pulled back from the same \(\operatorname{Sha}(C)[2]\) pairing, and its radical is the image of \(\operatorname{Sel}_4(C)\) [FSS]. Since \(\ker q=\langle[N]\rangle\) is rational, (13.2)--(13.3) follow.

The rational subspace \(T_{\rm rat}=\langle[-a],[-b]\rangle\) has dimension two and lies in \(W\). Thus \(\rho\le\dim V-2=s-\varepsilon\).
The ordinary Selmer sequence for \(E\) has rational-point dimension \(r+2\).
Taking dimensions proves (13.4)--(13.6).

## 15. Independent full-two-torsion description of the radical

For a signed squarefree \(d\in V\), factor it uniquely as
\[
 d=u v,\qquad v>0,
\]
where every prime of \(|u|\) divides \(a\), every prime of \(v\) divides \(b\), and \(u\) carries the sign of \(d\). Two goes to the factor containing it.

### Theorem FS8: canonical second coordinate and exact local conditions

One has \([d]\in W\) exactly when all rows below hold.

| Place or case | Condition |
| --- | --- |
| Every odd \(p\mid a\) | \((v/p)=1\) |
| Odd \(q\mid b,\ q\equiv1\pmod4\) | \((u/q)=1\) |
| Odd \(q\mid b,\ q\equiv3\pmod4\) | \(\alpha_q(v)\equiv v_q(b)(1-(u/q))/2\pmod2\) |
| \(32\mid a\) | \(v\equiv1\pmod8\) |
| \(32\mid b\) | \(u\equiv1,7\pmod8\), and \((v,-1)_2=(u,-1)_2^\varepsilon\) |

For even \(v_q(b)\), the third row is already \(V\)'s support restriction.
For \(32\mid b,\varepsilon=1\), the last Hilbert equality is already \(V\)'s dyadic condition. All conditions are linear in prime/sign exponents over \(\mathbb F_2\).

When they hold, the unique lift to \(\operatorname{Sel}_2(E)\) is the Kummer triple \(([d],[u],[v])\), represented by
\[
 \mathcal Q_d:\quad uY^2=dX^2+aT^2,\qquad vZ^2=dX^2+bT^2           \tag{15.1}
\]
in \(\mathbb P^3\). Its map to \(E\) is
\(x=dX^2/T^2,\ y=dXYZ/T^3\); its degree-two map to \(D_d\) is
\((U,Z_{\rm old},W_0)=(X,T,YZ)\).

**Proof.** Full two-descent represents a class by a squareclass triple with product one. Its Kummer map is
\(([x],[x+a],[x+b])\), with the usual torsion values. The local image has size four at an odd prime and eight at two, by maximal isotropy [SSD, Section 2, equations (7)--(11)].

The support restriction can be proved directly. Put \(t=x+a\), so
\(y^2=t(t-a)(t+1)\). For any prime not dividing \(a\), positive \(v_p(t)\) makes the other factors units; negative \(v_p(t)\) gives total valuation \(3v_p(t)\). Both force \(v_p(t)\) even. Similarly \(t=x+b\), with
\(y^2=t(t-b)(t-1)\), confines the third coordinate's support to \(b\). The third coordinate is positive at infinity, including its torsion specialization. Thus coprimality of \(a,b\) forces the lift's coordinates to be \((d,u,v)\). No global auxiliary squareclass remains free.

The complete local images for pairs \(([x],[x+a])\) are:

| Place | Image |
| --- | --- |
| Odd \(p\mid a\) | \((d_0,d_0)\), arbitrary local \(d_0\) |
| Odd \(q\mid b,\ q\equiv1\pmod4\) | \((d_0,1)\), arbitrary \(d_0\) |
| Odd \(q\mid b,\ q\equiv3\pmod4,\ v_q(b)\) odd | \((d_0,[-1]^{v_q(d_0)})\), arbitrary \(d_0\) |
| Odd \(q\mid b,\ q\equiv3\pmod4,\ v_q(b)\) even | All unit-class pairs |
| Odd \(p\nmid ab\) | All unit-class pairs |
| \(2,\ 32\mid a\) | \((d_0,d_0)\), arbitrary \(d_0\) |
| \(2,\ 32\mid b,\varepsilon=0\) | \((d_0,[-1]^{\chi(d_0)})\), arbitrary \(d_0\) |
| \(2,\ 32\mid b,\varepsilon=1\) | \((d_0,z_0)\), with \(\chi(d_0)=0,\ z_0\in\{1,-1\}\) |
| \(\mathbb R\) | Equal signs in the two coordinates |

Containment follows from Section 14 and the first-coordinate images already established. Each odd-prime candidate has four elements and each dyadic candidate eight; local cardinalities prove equality. The good-prime row is also the standard unramified image.

Substitute \((d,u)=(uv,u)\). The odd rows become the Legendre conditions. For even \(a\), the odd number \(v\) must be square over \(\mathbb Q_2\), meaning \(v\equiv1\bmod8\). For even \(b\), \(u\) must have class \(1\) or \(-1\), and the remaining equation is
\(\chi(v)=\varepsilon\chi(u)\). This proves necessity and sufficiency.

The standard covering construction gives (15.1). Its coefficients and root differences \(a,b,b-a\) are nonzero, so it is a smooth genus-one covering. Substitution verifies the maps. Uniqueness also follows from injectivity of \(j\). \(\square\)

**Proof pitfall.** Solubility of three separate quotient conics does not imply local solubility of their intersection. Every odd \(p\mid a\) remains a row even when \(v_p(a)\) is even. Replacing \(a\) by its squarefree part and deleting such primes loses a genuine condition. The proof uses the complete local Kummer group.


## 16. Block structure and exact rank decomposition

For each odd \(p\in\mathcal S\), put
\[
 p^\star=(-1)^{(p-1)/2}p.
\]
Use the basis \([p^\star]\) for these primes, \([2]\), and \([-1]\) when
\(\varepsilon=0\). In that case this is an elementary change of basis from (1.9); when \(\varepsilon=1\), it is (1.9) itself.

Let \(\mathcal U\) be spanned by the generators at primes of \(a\), together with \([-1]\) when present. Let \(\mathcal B\) be spanned by the favorable prime generators of \(b\). Put \([2]\) into the factor containing two. Then
\[
 V=\mathcal U\oplus\mathcal B.
\]
The subspace \(\mathcal U\) is isotropic: its elements have zero valuation at all primes of \(b\).

Define
\[
 \mathcal T=\{q\mid b:q\text{ odd},\ q\equiv3\pmod4,\
                      v_q(b)\text{ odd}\},\qquad t=|\mathcal T|.
\]
Positivity of \(b\) gives
\[
 t\equiv\varepsilon\pmod2.                                        \tag{16.1}
\]
Write \([z/p]=(1-(z/p))/2\in\mathbb F_2\) for an additive residue symbol.
In this ordered basis,
\[
 M=\begin{pmatrix}0&L\\L^{\mathsf T}&D_0\end{pmatrix},               \tag{16.2}
\]
where the cross-block entries are
\[
\begin{array}{c|c}
\text{row and column}&L\text{ entry}\\ \hline
p^\star,q^\star\quad(p\mid a,\ q\mid b\text{ odd}) &[q/p]\\
2,q^\star\quad(2\mid a)&[q/2]\\
p^\star,2\quad(2\mid b)&[2/p]\\
-1,q^\star&[{-1}/q]\\
-1,2&0
\end{array}                                                       \tag{16.3}
\]
The block \(D_0\) is zero except on the \(t\) columns indexed by \(\mathcal T\), where it equals \(J_t+I_t\): zero diagonal, one off the diagonal.

This follows from (13.1) and quadratic reciprocity. In particular
\((p^\star/q)=(q/p)\); two upper-neighbor odd generators pair nontrivially precisely when both primes are \(3\bmod4\). The two factors for an upper-neighbor generator \(2\) cancel by \((q/2)=(2/q)\).

For
\[
 \ell=\operatorname{rank}L,\qquad K_L=\ker L\subseteq\mathcal B,
\]
one has the exact identity
\[
 \boxed{\rho=2\ell+\operatorname{rank}(D_0|_{K_L}).}                \tag{16.4}
\]
Here \(D_0|_{K_L}\) means the bilinear form restricted to
\(K_L\times K_L\), represented in any basis of \(K_L\), rather than
the linear map from \(K_L\) to the dual of the whole space \(\mathcal B\).
Indeed \((u,v)\in\ker M\) requires \(v\in K_L\) and
\(L^{\mathsf T}u=D_0v\). The latter is solvable exactly when \(D_0v\) annihilates \(K_L\), or \(v\in\operatorname{rad}(D_0|_{K_L})\).
For every such \(v\), its \(u\)-fiber has dimension
\(\dim\mathcal U-\ell\). Counting dimensions proves (16.4).

In particular,
\[
 \boxed{\rho\ge\max\{2\ell,t-\varepsilon\}.}                        \tag{16.5}
\]
The second bound is the rank of the principal block \(J_t+I_t\), whose kernel is zero for even \(t\), and the all-ones line for odd \(t\). If \(t\le1\), then \(D_0=0\) and \(\rho=2\ell\).

A uniform theorem on the cross-residue rank \(\ell\) would force separate Tate--Shafarevich growth. The present work determines the exact matrix and its rank decomposition; it does not prove that uniform arithmetic theorem.

## 17. Explicit independent Hasse-principle failures

### Theorem FS9: a visible elementary two-primary summand

Put
\[
 h=t-\varepsilon=2\lfloor t/2\rfloor.
\]
Then
\[
 \boxed{\operatorname{Sha}(C)[2^\infty]\text{ contains an orthogonal
 direct summand }(\mathbb Z/2\mathbb Z)^h.}                         \tag{17.1}
\]
Its generators have explicit representatives among the original quartics \(D_d\).

If \(\varepsilon=0\), take
\[
 H=\langle[q]:q\in\mathcal T\rangle\subset V.
\]
Here \(t\) is even and \(\dim H=t\).

If \(\varepsilon=1\), choose \(q_0\in\mathcal T\), and take
\[
 H=\langle[q_0q]:q\in\mathcal T\setminus\{q_0\}\rangle\subset V.
\]
Here \(t\) is odd and \(\dim H=t-1\). The positive representatives have signed odd part \(1\bmod4\), hence belong to \(V\). The cases \(t=0,1\) both give \(H=0\).

Every nonzero class in \(H\) gives an everywhere locally soluble \(D_d\) with no rational point. Its class in \(\operatorname{Sel}_2(C)\) does not lift to \(\operatorname{Sel}_4(C)\).

**Proof.** For \(\varepsilon=0\), distinct basis primes pair to \(-1\) by quadratic reciprocity. The additive matrix on \(H\) is \(J_h+I_h\), nonsingular since \(h\) is even.

For \(\varepsilon=1\), the \(t\) vectors \([-q]\) again have additive off-diagonal pairing one. The generators of \(H\) are \(e_0+e_i\); two distinct such generators have pairing \(1+1+1=1\), with zero diagonal. The same nonsingular matrix \(J_h+I_h\) results.

Thus \(H\cap W=0\). Since the rational-point subgroup of \(V\) is contained in \(W\), the quotient map \(V\to\operatorname{Sha}(C)[2]\) is injective on \(H\), and its image is nondegenerate for the Cassels--Tate pairing. For any element of \(\operatorname{Sha}(C)[2^\infty]\), its pairing functional on this finite subgroup is represented by a unique element of that subgroup. Subtracting this element gives an orthogonal complement. This proves the direct-summand assertion without assuming the ambient group finite.

A nonzero element of \(H\) cannot lift through (13.3), and its quartic therefore cannot have a rational point. Local solubility holds by FS1. \(\square\)

There is an independent check using FS8. Every representative \(d\in H\) is a positive product of primes of \(\mathcal T\); its canonical split is \(u=1,\ v=d\). For any selected \(q\mid d\), the local row would demand
\[
 1=\alpha_q(v)\equiv v_q(b)[1/q]=0\pmod2.
\]
The higher covering therefore has a local obstruction, although the original quartic is locally soluble at every place. Global uniqueness of the second coordinate is the essential step.

The same obstruction has an elementary projective proof which includes
points with \(T=0\). If \(\mathcal Q_d\) had a \(\mathbb Q_q\)-point,
choose primitive coordinates \((X,Y,Z,T)\in\mathbb Z_q^4\). Its first
equation modulo \(q\) is \(Y^2\equiv-T^2\), since \(q\mid b\) and
\(a=b-1\). As \(q\equiv3\bmod4\), this forces \(q\mid Y,T\).
Then \(dX^2=Y^2-aT^2\) is divisible by \(q^2\); because
\(v_q(d)=1\), one has \(q\mid X\). The second equation
\(dZ^2=dX^2+bT^2\) now has right side divisible by \(q^3\), so
\(q\mid Z\). This contradicts primitivity. Thus the obstruction to
the uniquely possible higher covering is independent of affine charts.

The construction supplies \(2^h-1\) distinct nonzero Tate--Shafarevich classes. It does not assert that their displayed curves are pairwise nonisomorphic as abstract curves.

Combining the results,
\[
 \boxed{t_C\ge\rho\ge\max\{2\ell,t-\varepsilon\},}                  \tag{17.2}
\]
\[
 \boxed{r+t_E=s-\varepsilon-\rho\le s-t.}                           \tag{17.3}
\]
For a Brown solution, \(\mathcal T\) consists of the odd-valuation primes \(3\bmod4\) assigned to the upper neighbor \(b\). No positive growth rate for \(t\) is asserted. The asymptotic number of all such factorial primes does not determine which factor receives them.

## 18. Full two-primary structure and every lifting image

### Theorem FS10: the isogeny identifies the doubles

Let
\[
 X_E=\operatorname{Sha}(E)[2^\infty],\qquad
 X_C=\operatorname{Sha}(C)[2^\infty].
\]
Then \(\phi:X_E\to X_C\) is injective,
\(\widehat\phi:X_C\to X_E\) is surjective, and
\[
 \boxed{\phi(X_E)=2X_C.}                                         \tag{18.1}
\]
For every \(k\ge1\),
\[
 \boxed{\phi(\operatorname{Sha}(E)[2^k])
        =2\operatorname{Sha}(C)[2^{k+1}].}                        \tag{18.2}
\]

**Proof.** The kernel of \(\phi\) on \(\operatorname{Sha}(E)\) is zero by (7.1). The image--annihilator theorem [HD, Theorem 3.1(ii), or PS, Theorem 3], applied to \(\widehat\phi\), makes it surjective on Tate--Shafarevich groups. That theorem does not assume finite groups. Restriction to the two-primary parts remains surjective by primary decomposition of torsion groups. Composition gives (18.1).

If \(\phi(x)\) is killed by \(2^k\), injectivity forces \(2^kx=0\). Therefore
\[
 \phi(X_E[2^k])=X_C[2^k]\cap2X_C=2X_C[2^{k+1}],
\]
which proves (18.2). \(\square\)

The fixed-primary structure theorem and Cassels--Tate duality give a noncanonical decomposition
\[
 X_C\simeq
 (\mathbb Q_2/\mathbb Z_2)^\delta
 \oplus\bigoplus_{j\ge1}(\mathbb Z/2^j\mathbb Z)^{2e_j},             \tag{18.3}
\]
with finite \(\delta\ge0\) and only finitely many \(e_j\ne0\).
The divisible subgroup is the pairing radical; the finite reduced quotient has a perfect alternating pairing [Mi, I.6, Remarks 6.7, 6.10 and Theorem 6.13].

To see the even multiplicities, choose a reduced-group element of maximal order \(2^j\), choose a partner pairing with it to an element of that order, and split off the resulting two cyclic factors by orthogonality. Induction proves the claim. The extension by the divisible subgroup splits because divisible abelian groups are injective.

Equation (18.1) gives
\[
 X_E\simeq
 (\mathbb Q_2/\mathbb Z_2)^\delta
 \oplus\bigoplus_{j\ge2}(\mathbb Z/2^{j-1}\mathbb Z)^{2e_j}.         \tag{18.4}
\]
Consequently
\[
 t_C=\delta+2\sum_{j\ge1}e_j,\qquad
 t_E=\delta+2\sum_{j\ge2}e_j,\qquad
 \boxed{\rho=2e_1.}                                               \tag{18.5}
\]
The explicit summand in FS9 supplies \(h/2\) of these exponent-two pairs.

For \(k\ge1\), put
\[
 L_k=\operatorname{im}\bigl(
 \operatorname{Sel}_{2^k}(C)\to\operatorname{Sel}_2(C)\bigr),
\]
with map induced by multiplication by \(2^{k-1}\) on torsion. Then
\[
 \boxed{\dim L_k=r+1+\delta+2\sum_{j\ge k}e_j.}                     \tag{18.6}
\]
Its image in \(\operatorname{Sha}(C)[2]\) is \(2^{k-1}X_C[2^k]\), while the rational-point term maps onto
\(C(\mathbb Q)/2C(\mathbb Q)\), of dimension \(r+1\). Equation (18.3) gives the remaining dimension.

Thus
\[
 \dim\operatorname{Sel}_2(C)-\dim L_k=2\sum_{j<k}e_j,\qquad
 \dim L_k-\dim L_{k+1}=2e_k.                                      \tag{18.7}
\]
Every dimension loss is even. The images eventually stabilize, with
\[
 \boxed{\dim\bigcap_{k\ge1}L_k=r+1+\delta.}                         \tag{18.8}
\]
The stable classes can include divisible Tate--Shafarevich 2-torsion. Survival through every finite two-power descent does not by itself prove rational solubility.

The unconditional parity conclusion is
\[
 r+\delta\equiv s-\varepsilon\pmod2.                              \tag{18.9}
\]
Removing \(\delta\) requires an additional premise. Likewise \(\rho=0\) says only \(e_1=0\); higher exponent blocks and a divisible subgroup may remain.

## 19. Finalized scope, remaining gap, and next lemma

### Completed part of the research

The original next lemma is now resolved:

1. The first isogeny Selmer space \(V\) is explicit.
2. Its Cassels--Tate pairing is the residue formula (13.1).
3. Its radical is independently characterized by the complete local conditions of FS8.
4. That radical modulo \([N]\) is precisely the image of the \(4\)-Selmer group.
5. Specified upper-neighbor primes produce an explicit nondegenerate Tate--Shafarevich summand and Hasse-principle failures.
6. The abstract higher filtration is described without finite full \(\operatorname{Sha}\).

Every prime in the support of \(a\) is retained, including those to even exponent. At this first higher-descent stage, the remaining exponent dependence is parity and the dyadic case. Formula (13.1) does not recover the full factorial exponents. It precisely states what this descent sees; it does not prove those data determine the consecutive factors.

### An abstract compatibility result

Put \(D=s-\varepsilon\). The exact identities are
\[
 r+t_C=D,\qquad t_C-t_E=\rho.
\]
For any even \(0\le\rho\le D\), they are compatible with
\[
 r=D-\rho,\qquad X_E=0,\qquad X_C=(\mathbb Z/2\mathbb Z)^\rho
\]
with a perfect alternating pairing. The unique maps to and from \(X_E=0\) satisfy the required injection, surjection, adjointness and compositions: multiplication by two on \(X_C\) is zero.

More precisely, the actual abstract space \(V\) with its matrix can be accommodated: set \(W=\operatorname{rad}\beta\), declare \(W\) to be a rational-point space of dimension \(r+2\), and set \(X_C=V/W\) with its induced perfect pairing. The distinguished rational line \([N]\) gives the required quotient \(V/\langle[N]\rangle\); higher images stabilize at \(W/\langle[N]\rangle\). If the subgroup of FS9 is included, the already proved constraint is \(\rho\ge h\).

This is a statement of abstract consistency, not a construction of elliptic curves or Brown solutions. It shows that even maximal allowed pairing rank can be absorbed by finite Tate--Shafarevich torsion. These dimension identities and pairing data alone do not give a contradiction.

### First unresolved arithmetic step

No uniform lower bound for \(\ell=\operatorname{rank}L\), or for the allocation statistic \(t\), is proved from the full factorial equation. Prime counts without allocation information and random-matrix expectations do not establish one.

A concrete next arithmetic lemma is:

> Under the factorial valuations and the consecutive factorization
> \(a(a+1)=n!/4\), prove a uniform lower bound for the rank of the explicit
> cross-residue matrix \(L\) in (16.3), retaining every prime on both sides.

One precise initial target, deliberately weaker than a specified growth
rate, is the following **unproved proposed lemma**:
\[
 \forall B\in\mathbb Z_{>0}\ \exists n_B\in\mathbb Z_{>0}\
 \forall n\ge\max\{8,n_B\}\ \forall m\in\mathbb Z_{>0},\quad
 n!+1=m^2\ \Longrightarrow\ \operatorname{rank}_{\mathbb F_2}L\ge B.
                                                                    \tag{19.1}
\]
The original manuscript leaves this target open. It asserts divergence
along any hypothetical unbounded sequence of Brown indices and supplies
no effective threshold. Allocation-free prime counts alone do not prove
(19.1).

**15 December follow-up.** [E3.78](../../branches/E-cross-residue-rank.md)
proves (19.1) by amplifying both sides with squarefree products in a
quadratic large sieve. [E3.82](../../branches/E-regular-columns.md)
also uses the exceptional block of the pairing.

Such a result would force a separate lower bound for
\(\dim\operatorname{Sha}(C)[2]\) by (17.2). An exclusion would still need an independent global incompatibility.

For the next descent stage, the explicit intersections (15.1) are available. One can ask for the next higher pairing on the surviving classes and a factorial-specific rank theorem. No formula or uniform bound for that next pairing is asserted. The higher filtration specifies why vanishing of the first pairing does not settle the next one.

The Brocard classification, unconditional finiteness, and exclusion of any new index remain outside the proved conclusions. Ordinary abc and the project's announced standing hypotheses were not used.

## 20. Continuation sources and audit record

**[HD]** Tom Fisher, *Higher descents on an elliptic curve with a rational 2-torsion point*, Mathematics of Computation 86 (2017), no. 307, 2493--2518; arXiv:1509.03234. Read Theorem 2.1 (printed p. 4), Theorem 3.1 (p. 6), and the pushout/Hilbert-symbol formula in Section 3 (pp. 7--8). Theorem 3.1 explicitly does not require finite Tate--Shafarevich groups. [Primary preprint](https://arxiv.org/pdf/1509.03234).

**[PS]** Tom Fisher, *The Cassels--Tate pairing and the Platonic solids*, Journal of Number Theory 98 (2003), 105--155. Read the author PDF's Theorem 3 (printed p. 16), its proof, and Proposition 2.9 (pp. 19--20), for isogeny image--annihilator and Selmer-radical statements. [Author PDF](https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp.pdf).

**[FSS]** Tom Fisher, Edward F. Schaefer and Michael Stoll, *The yoga of the Cassels--Tate pairing*, LMS Journal of Computation and Mathematics 13 (2010), 451--460, DOI 10.1112/S1461157010000185. Read Section 4 and Theorem 6.3 (p. 459), identifying the explicit and Cassels--Tate pairings and recording the \(2\)-to-\(4\) radical property. [Publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/050D1C1B9EA8B1F6057352CE7C4EC7C5/S1461157010000185a.pdf/div-class-title-the-yoga-of-the-cassels-tate-pairing-div.pdf).

**[SSD]** Alexei Skorobogatov and Peter Swinnerton-Dyer, *2-Descent on elliptic curves and rational points on certain Kummer surfaces*, Advances in Mathematics 198 (2005), 448--483, DOI 10.1016/j.aim.2005.06.005. Read Section 2, pp. 453--454, equations (7)--(11), for triples, torsion values and local maximal-isotropic images. Only these unconditional preliminaries are used; later Kummer-surface results with finiteness hypotheses are not invoked. [Author-hosted published PDF](https://www.ma.imperial.ac.uk/~anskor/SSD_AM.pdf).

**[Mi]** J. S. Milne, *Arithmetic Duality Theorems*, second edition, 2006. Read I.6, Remark 6.7 (p. 77), Remark 6.10 (p. 79), and Theorem 6.13(a) (p. 82), for fixed-primary structure, adjointness, alternation for the elliptic rational-divisor polarization, and the divisible radical. [Author's book](https://jmilne.org/math/Books/ADTnot.pdf).

The continuation reread AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main, still at b8e880e8832e69f9c555d469284b6b92043a58f6. The starting live inventory had no open PRs. The only neighboring reservation advanced since the preceding final check was frey-archimedean-degree at 236750b83c3cd35789459d7888971fdfb5700a34. Its completed manuscript was read and still expressly excludes Selmer groups, rank and Tate--Shafarevich groups. No overlap requiring a scope change was found.

The final pre-commit inventory contained 24 branches, including main,
and no open PRs. The new reservation full-unit-triple-descent at
a13bce1b720fc909f87de8527b0b56acc1540250 was read in full: it concerns
K125/K128, cubic descent for three prime-power assignments sharing a
full unit-residue tuple, and expressly leaves Selmer groups to this
reservation. Three advanced neighboring manuscripts were also inspected:
frey-archimedean-degree at 54ee098f0bbb01ea9804186440678e3e67cf6fac,
joint-valuation-residue-support at 4d8f1d6b5cbae665df86b83c4ea5e1729aa14acb,
and odd-division-field-maximality at 9f28c36b41beaf0db28f895c93b84f9c85a85285.
Their continuations concern analytic modular-degree bounds, support
spacing, and projective division fields and class groups, respectively.
No overlap requiring a change of direction was found. These are recorded
snapshots, not an assertion that neighboring branches cannot later advance.

A last read before publishing inspected frey-archimedean-degree at
4ae04efdc18eb2927dad25d0f3b4e536ed536299 and the completed
full-unit-triple-descent manuscript at ff49797486738a1adb015d09458d46e7e7d526f5.
The former adds its final review and presentation corrections; the latter
develops rational target heights, a weighted Hesse cubic and an integer
cubic recurrence for assignment triples. Both retain their disjoint scopes.
The branch count, main tip and empty open-PR list were unchanged.

The same branch and base are retained; only this manuscript is edited. The unavailable external-workspace guidance is already recorded in Section 11. No mathematical code, Lean, experiment, numerical enumeration, counterexample search, merge, force push or deletion is used.

Parallel read-only AI work checked the pairing and local factors, independently derived its radical using full two-torsion, and audited the primary-group structure, explicit Hasse-principle failures and abstract limitation. These are AI checks, not human review or formal verification. The general duality machinery is classical, with no priority claim made for it. All family-specific formulas remain pending independent review.

Three final readers then checked the assembled Sections 13--20, including
source locations, isogeny directions, dyadic cases, the rank decomposition,
projective boundary points and the possible divisible subgroup. They found
no substantive correction necessary. The final text clarifies that the
rank in (16.4) is the rank of a restricted bilinear form and includes the
elementary projective obstruction above. This audit does not change the
pending-independent-review status.
