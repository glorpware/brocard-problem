# Why the spectral inequalities imply H

This appendix to the [conditional proof](conditional-height.md) proves two implications. Throughout, [H and the jet convention](conditional-height.md#1-the-height-input) have exactly the quantifiers in §1 of the proof.

1. **G implies H.** G is the statement `Cyclic.Global Shape.Local` used in OpenAI’s Lean proof of Beal’s conjecture. We spell out the part of G we use, including the local rules.
2. **C implies H.** C consists of the printed two-layer inequality for one nonrational point at interval endpoint 3 and the first-coefficient rules specified in §3 below. This route does not require G.

These are alternative conditional deductions. The common source of the two estimates is the spectral method. Neither route assumes that the statement of Beal’s conjecture implies a bound for factorials. Its exponent restrictions and the 3-fullness restriction in [B, Theorem 1.2](#sources) would miss the simple primes of $n!$.

## 1. Common data and normalization

Assume the antecedent of H. Fix a root $t$ of $X^2-kX+1$ in $\overline{\mathbb Q}$. It is an algebraic unit with roots $t,t^{-1}$ real and positive, one strictly greater than 1 and the other strictly smaller. Every conjugate of either lies in $(0,k)$.

Use the two ratios $T=t,-t$. Take $A^2=t$ and write them as $T=A/B$ with $B=A^{-1},-A^{-1}$, respectively. For either ratio these are algebraic units. Every complex embedding $\sigma$ satisfies

$$
\log\bigl(|\sigma A|^{2/3}+|\sigma B|^{2/3}\bigr)
 \le\log 2+\tfrac13\log k \le M,\qquad M=\tfrac13\log k+1.
$$

Indeed the two powers are the cube roots of the two positive roots. Also $M\ge9$ since $k\ge2^{36}$ and $\log2>0.69$. Use the elementary [bounds on logarithms](conditional-height.md#4-the-analytic-comparison) throughout.

### Two signs

Negating an integral argument preserves $J_p(x;c,d)$ whenever $d\le c$. In (1) of the proof, $V(D(-1))\ge0$, so the product rule at $(-1)x$ gives the assertion even if $d>0$. Thus for every fixed embedding at $p$ the two ratios pass the inactive test together if $e_p=0$. Otherwise they pass the tests at opposite signs with the same depth $r=e_p/2$. This includes $p=2$, where it is important to retain the prescribed signs even though the residues agree.

Number the signs by $\varepsilon=(-1)^j$, with $j=0$ short and $j=1$ long. Define

$$
S_0=\tfrac14\log(4/3),\qquad S_1=\tfrac14\log12,\qquad
 \lambda_j=\sqrt3\thinspace\exp(-S_j/2)-1 .
$$

The eighth powers of $1+\lambda_0,1+\lambda_1$ are $243/4,27/4$. They exceed $(5/3)^8,(19/15)^8$, respectively, by integer multiplication. In particular

$$
\lambda_0>2/3,\quad \lambda_1>4/15,\quad
 (\lambda_0+\lambda_1)/2>7/15. \tag{9}
$$

For both routes it suffices to obtain the following bounds on the two individual gains, in units of $\log p$. The last column follows by averaging and using (9).

| Local situation | Lower bound for the ratio tested at $j$ | Lower bound on the average |
| --- | --- | --- |
| $e_p=0$ | $0$ | $0$ |
| $e_p=1$ | $-1/2$ | $-1/2$ |
| $p\ne3,\ e_p\ge2$ | $\lambda_j(r-1)$ | $7(e_p-2)/30$ |
| $p=3,\ e_p\ge5$ | $\lambda_j(r-5/2)$ | $7(e_p-5)/30$ |

The last column is a lower bound, attained by the simplified credits obtained by replacing $\lambda_0,\lambda_1$ with $2/3,4/15$. The source slopes give a strictly larger average whenever the usable depth is positive. No strict inequality is needed at $e_p=2$ or $e_3=5$.

## 2. The cyclic source statement implies H

### What G supplies

We invoke the exact [global proposition](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Global.lean#L17-L59) with [the local predicate](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Local.lean#L14-L55). All references here use the [fixed revision](#sources). The following is the specialization used in this proof.

Use [shape hex](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Cover.lean#L21-L44) of degree 3, a primitive cube root $w$, $q=3$, an index set of two elements and two unit pairs $(A_i,B_i)$. Let the finite set of ratios $R$ contain both quotients, avoid $0,1,-1$ and satisfy the following rule for every endomorphism $\sigma$ of $\overline{\mathbb Q}$. For every $u\in R$, if $\sigma w=w$ then $\sigma u\in R$, and otherwise $(\sigma u)^{-1}\in R$. Our choice

$$
R=\lbrace t,t^{-1},-t,-t^{-1}\rbrace
$$

has four elements and is closed under both conjugation and inversion. The polynomial condition on $w$ is $w^2+w+1=0$.

The source uses $(2/3)\min(V(A_i),V(B_i))$ at each finite embedding. This is zero on our units, so the cap can be the zero function. With the complex bound $M$ of §1, the required lower bound on $M$ is 9. For a finitely supported function $g_p$ on rational primes, assume the following local condition. For every $p$ and every embedding of $\overline{\mathbb Q}$ into $\overline{\mathbb Q} _ p$, there are two admissible gains $d_1,d_2$ for the embedded ratios with $d_1+d_2\ge2g_p$. Then G gives

$$
\sum_p g_p\log p
 \le M+\tfrac12\log3+
       \max\lbrace0,\log6+5\log3-2\log2-4.83\rbrace.
 \tag{10}
$$

Indeed the logarithm of the frame size in the general formula is $\log(3\cdot4/2)$ and the budget at $q=3$ is $5\log3-2\log2-4.83$. The terms after $M$ sum to less than 2 by the bounds on $\log2,\log3$. This gives $(\log k)/3+3$ as required by H.

### Why the gains are admissible

The source [jets](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets.lean#L13-L36) are defined on the whole algebraic closure. Their additive error has valuation at least $\min(V(x),V(y))$, and their multiplicative error satisfies (1). Their restrictions to integral inputs are jets in the sense of the proof. Thus our tests supply the universal derivative bounds that the source needs. When $e_p=0$, $p\ne3$ and $V(T)=0$ exactly, so the inactive clause with both valuation and loss zero gives gain zero.

For $e_p>0$ the test at $j$ supplies the required jet bound on $T-(-1)^j$ at $(r,r-1)$. Set $w_p=\mathbf1_{p=3}$, $\delta=w_p/2$, and $f_j=(1-j)\delta$. The depth in the source is

$$
b=r-w_p+\delta-2f_j.
$$

Both remaining clauses require $\delta<r-w_p$. This holds even at $r=1/2$ away from 3 and at $r=5/2$ over 3.

* The light clause permits $2f_j+\min(0,b-1)$. For $e_p=1$, this equals $-1/2$.
* The active clause requires $c\le b$, $d\le b-1$, $0\le d\le c$. It permits
  $2f_j+\sqrt3\thinspace\exp(-S_j/2)\sqrt{d(2c-d)}-c$ at $q=3$. For $p\ne3$ and $r\ge1$ take $c=d=r-1$. At 3 the depths are $r-3/2,r-1/2$ in that order. Take $c=d=r-5/2$ for both. Since $c=d\ge0$, the expression is $2f_j+\lambda_j c$.

This proves all rows of the table. The order of the signs may vary with the embedding, but the lower bound for their average does not. Thus $g_p=g(p,e_p)$ satisfies (10), proving **G implies H**.

## 3. The printed inequality implies H

### The external input C

Take [S, §2.1 and Corollary 3.5, pp. 19–21](#sources), at interval endpoint 3, with the sign $+1$ allowed for every nonrational mark. We use the bound $K_{+1}(3)<0$ from the table on p. 21. We also use the coefficient rules in [B, §4.3, Lemma 4.1](#sources). Here are the precise parts needed.

Work in a finite Galois extension $E/\mathbb Q$. At a finite place $v\mid p$ put $n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]$ and $\nu_v=V\log p$. With a fixed real Euclidean metric of determinant one at infinity, define

$$
h([X])=\frac1{[E:\mathbb Q]}\sum_{\sigma:E\hookrightarrow\mathbb C}\log\Vert\sigma X\Vert
 -\sum_v n_v\min_i\nu_v(X_i)
$$

for a nonzero row $X$ of length two. Given a point $P\in\mathbb P^1(E)\setminus\mathbb P^1(\mathbb Q)$, choose at each $v$ a basis $(\alpha,\beta)$ of $\mathbb Z^2$ and an integral local parameter $u$ with $P=[\alpha+u\beta]$. Take $S=h(\alpha)\ge0$ for the flags used below. Suppose

$$
\nu_v(u)\ge c\ge0,\qquad \nu_v(\partial u)\ge d,\qquad d\le c,
$$

with $c,d$ zero off a finite set. The first coefficient $\partial$ is the one in [S, §1](#sources), obtained by subtracting the multiplicative lift from the algebraic lift, dividing by the first-order parameter and evaluating. The bound we use is

$$
\sum_v n_v b_v\le 2h(P),\qquad
 b_v=\tfrac32\max_{\eta\ge0}\left\lbrace
 \int_1^3\min(\eta,d/x,2c/x-\eta)\thinspace\frac{dx}{x}-S\eta
 \right\rbrace. \tag{11}
$$

This drops the negative constant. The charge $S$ satisfies $S\ge\max\lbrace h(\alpha),-\log3\rbrace$. No condition of total reality on $P$ is needed.

At each prime fix **one** first-order parameter $\xi_p$ as in [B, §4.3](#sources) for the whole calculation. For each integral algebraic argument choose a system of compatible roots to define its lift, with $\partial0=0$. When changing lifts of individual arguments below, keep $\xi_p$ fixed. The following three facts from [B, Lemma 4.1](#sources) suffice.

- Polynomial relations over $\mathbb Z_p$ between integral arguments hold after formal differentiation with coefficients $\partial x_i$, up to an integral error.
- The product rule is exact for compatible multiplicative lifts.
- Changing the root system for $x\ne0$ changes $\partial x/x$ by an integral element.

The first fact applied to $x+y-z=0$ gives the first error bound in (1). For a product of nonzero arguments use compatible lifts for that product and then change back. Each change in the product formula has valuation at least $V(x)+V(y)$. This proves the other bound, including zero inputs by $\partial0=0$. Thus $\partial$ is among the jets tested by H. In the local computations below write $D=\partial$.

### Marks and flags

Take a primitive cube root $\zeta$ and, for each $T$, a root $U^3=T$. Enlarge $E$ to contain these and all the data in §1, taking a finite Galois closure. The marked point tested in (11) is

$$
P=[L(U)],\qquad L(Z)=P_0+Z P_1=(1-Z,\zeta-\zeta^2 Z).
$$

The determinant of the two coefficient rows is $\rho=\zeta-\zeta^2$, with $\rho^2=-3$. The projective map is injective. Under a complex embedding, conjugation takes $[L(U)]$ to $[L(1/\bar U)]$. If this point were rational we would have $|U|=1$, impossible since $|T|\ne1$.

Use the Gram matrix of [B, §3.2](#sources),

$$
\frac2{\sqrt3}\begin{pmatrix}1&1/2\cr1/2&1\end{pmatrix}.
$$

It is positive definite with determinant one. Substitution gives $\Vert L(U)\Vert^2=\sqrt3(1+|U|^2)$ at every complex embedding, including those exchanging $\zeta$ and $\zeta^2$. The coordinates are integral, so the finite part of the height is nonpositive. At infinity use

$$
1+|U|^2=\frac{|A|^{2/3}+|B|^{2/3}}{|B|^{2/3}}.
$$

The mean of $\log|B|$ is zero because $B$ is an algebraic unit. Hence $2h(P)\le M+\tfrac12\log3$.

The six targets, called flags, are $[L(\omega)]$ for $\omega^3=\varepsilon$. The table gives $L(\omega)=M_\omega\alpha$ and a choice of $\beta$ with $\det(\alpha,\beta)=1$. Substitute $\zeta^2=-1-\zeta$ to check each row. Since $\alpha=(x,y)$ is primitive, its height is the logarithm of its norm. The form $x^2+xy+y^2$ equals 1 for the first three rows and 3 for the last three.

| $\omega$ | $\alpha$ | $\beta$ | $M_\omega$ | $h(\alpha)$ |
| --- | --- | --- | --- | --- |
| $1$ | $(0,1)$ | $(-1,0)$ | $\rho$ | $S_0$ |
| $\zeta$ | $(1,-1)$ | $(0,1)$ | $1-\zeta$ | $S_0$ |
| $\zeta^2$ | $(1,0)$ | $(0,1)$ | $1-\zeta^2$ | $S_0$ |
| $-1$ | $(2,-1)$ | $(1,0)$ | $1$ | $S_1$ |
| $-\zeta$ | $(1,1)$ | $(0,1)$ | $1+\zeta$ | $S_1$ |
| $-\zeta^2$ | $(1,-2)$ | $(0,1)$ | $1+\zeta^2$ | $S_1$ |

### Local coordinates, including the places over 3

In the following estimates we work in units of $V$, multiplying by $\log p$ only in (11). Put $w=\mathbf1_{p=3}$ and $\delta=w/2=V(\rho)$. The relation $\zeta^2+\zeta+1=0$ and $2\zeta+1=\rho$ give $V(D\zeta)\ge-\delta$. Thus $V(D\omega)\ge-\delta$ for all six roots. More generally, a polynomial in integral arguments with ordinary integer coefficients inherits any common nonpositive lower bound on the valuations of their derivatives by (1).

If $e_p=0$, then $p\ne3$. We have $V(DT)\ge0$, and $U^3=T$ gives $V(DU)\ge0$ since $3U^2$ is a unit. The matrix with rows $P_0,P_1$ has unit determinant locally. At least one entry of $L(U)$ is a unit. Use it as denominator in a coordinate chart, taking the two coordinate vectors in the appropriate order as basis. The quotient has integral derivative by the product rule applied after clearing its unit denominator. Take $c=d=0$.

Now let $e_p>0$ and let $\varepsilon$ be the sign prescribed **for this ratio** at this place. We have

$$
V(T-\varepsilon)\ge r,\qquad V(D(T-\varepsilon))\ge r-1.
$$

Put $s=r-w$. Among the three roots $\omega^3=\varepsilon$ all pairwise differences have valuation $\delta$. As $r>3\delta$, the factorization of $U^3-\varepsilon$ forces exactly one $\omega$ with $V(U-\omega)>\delta$. The other two factors have valuation $\delta$ each. This holds at 2 within the chosen sign. Set $X=U-\omega$. Then $V(X)\ge r-2\delta=s>\delta$.

We claim $V(DX)\ge s-1$. First, (1) applied to $U^3=(T-\varepsilon)+\varepsilon$ gives

$$
V(DU)\ge\min(0,r-1)-w
$$

because $U$ is a unit. Using $U=X+\omega$ proves the claim immediately if $r=1/2$, when $w=0$. Otherwise $r\ge1$, so initially $V(DX)\ge-w$. Factor

$$
T-\varepsilon= X B_0,\qquad B_0=3\omega^2+3\omega X+X^2.
$$

The other two factors give $V(B_0)=w$. We have $V(DB_0)\ge0$. For $w=0$ every input derivative is integral. For $w=1$, use $s\ge3/2$, $V(D3)\ge0$, $V(D\omega)\ge-1/2$ and $V(DX)\ge-1$. In the first two monomials the factor 3 covers either possible derivative loss. In the last, $V(D(X^2))\ge s-1$. All addition errors are integral. The product rule on $XB_0$ now gives

$$
w+V(DX)\ge\min(r-1,s,s+w)=r-1,
$$

as claimed. In particular $V(DU)\ge-1/2$ in all cases by $U=X+\omega$.

Write $L(\omega)=M_\omega\alpha$ and set $\xi=V(M_\omega)$. We have $\xi=(1-j)\delta$. Indeed the second coordinate of $L(\omega)$ is $\zeta^2(1-\omega)+\rho$, so the minimum of the two valuations is $\min\lbrace V(1-\omega),\delta\rbrace$. At 3 the short roots reduce to 1 and have $V(1-\omega)\ge1/2$, while the long roots reduce to $-1$. Away from 3 the minimum is zero.

Use the integral basis $(\alpha,\beta)$ in the table. Write $K=\det(\alpha,P_1)$ and $B_1=\det(L(U),\beta)$. Since $M_\omega K=\rho$ and $B_1=M_\omega+X\det(P_1,\beta)$, we have

$$
V(K)=\delta-\xi,\quad V(B_1)=\xi,\quad
 u=\frac{\det(\alpha,L(U))}{B_1}=\frac{KX}{B_1},
 \quad V(u)\ge b:=s+\delta-2\xi.
$$

Here $P=[\alpha+u\beta]$. Both $K$ and $B_1$ are integral polynomials in $U,\zeta$. Their derivatives have valuation at least $-1/2$, hence at least their own valuations minus 1. First (1) gives $V(D(KX))\ge V(K)+s-1$. Then use (1) on $uB_1=KX$ to get

$$
V(Du)\ge b-1.
$$

Thus, away from 3 we have $b=r$, and at 3 we have $b=r-3/2+j$. The latter formula uses the selected sign, with no freedom to substitute the opposite flag.

### Integrating the local bound

For $r=1/2$ take $c=0$, $d=-(\log p)/2$. Setting $\eta=0$ in (11) gives $b_v\ge d$. Otherwise take

$$
c=d=\begin{cases}
  (r-1)\log p & p\ne3,\\
  (r-5/2)\log3 & p=3.
 \end{cases}
$$

The contact and derivative bounds just proved justify both choices. If $c=0$ take $\eta=0$. For $c=d>0$, let $\eta=c\thinspace\exp(-S_j/2)/\sqrt3$ and $x_0=c/\eta$. We have $0<S_j<\log3$, so $1<x_0<3$. In the minimum in (11) the first term attains it for $x\le x_0$ and the last for $x\ge x_0$. The integral minus the charge is

$$
\eta\bigl(\log(x_0^2/3)-S_j\bigr)+2c(1/x_0-1/3)
 =2\eta-2c/3.
$$

Multiplication by $3/2$ gives $\lambda_j c$. This proves the table in §1 in units of $\log p$. Apply (11) separately to the two marks in the same Galois field. At each place the two signs yield the lower bound $g(p,e_p)\log p$ on their average. Since $\sum_{v\mid p}n_v=1$, we obtain

$$
\sum_p g(p,e_p)\log p\le M+\tfrac12\log3<\tfrac13\log k+3.
$$

This proves **C implies H**.

## Scope of the Lean checks

The [cyclic adapter](../../lean/drafts/ConditionalHeight/Cyclic.lean) imports the two OAI declarations for G and its local predicate. It assumes G explicitly. The upstream [line supplying G](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L36) uses `global_of_spectral @Spectral.inequality localBridge`. A [separate source witness](../../lean/drafts/ConditionalHeight/Upstream.lean) applies that term. The [source audit](height-sources.md) records the exact imports and the [verification guide](height-verification.md) explains the port, build and checks.

The adapter replaces two exact bounds with estimates. The frame has at most four elements, and for any complex root $z$ the bound $|z|^2\le k|z|+1$ implies $|z|\le2k$. This still gives $\log 2+\tfrac13\log(2k)\le M$. No OAI import appears in the [classification from H](../../lean/drafts/ConditionalHeight/Classification.lean).

The application with G as an explicit argument reads as follows.

```lean
import drafts.ConditionalHeight.Classification
import drafts.ConditionalHeight.Cyclic

open OAI.NumberTheory.Beal.Cyclic
open Brocard.Draft.ConditionalHeight

example (G : Global Shape.Local) : Brocard.Conjecture :=
  conjecture_of_height (height_of_cyclic G)
```

The [partial formalization of the printed route](../../lean/drafts/ConditionalHeight/Printed.lean) starts with the objective in (11). It evaluates the two test weights and proves the weighted summation with the two upper bounds as premises. The passage from the printed theorems to admissible data and those upper bounds remains a written proof. The [sign calculation](../../lean/drafts/ConditionalHeight/Signs.lean) is shared. The [complete cyclic route](../../lean/drafts/ConditionalHeight/SourceClassification.lean) applies the source witness to the pair classification and the project conjecture. Both conclusions checked with Lean 4.36.0 using the three standard axioms.

## Sources

All links use OpenAI’s [Math Release at commit `d8a83e95f278`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md). The preprints are the December 14, 2026 editions. The authors supply OAI identifiers and GitHub links.

- **G.** OpenAI (2026), [Lean formalization of Beal’s conjecture](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L31-L44). Line 36 uses [`global_of_spectral`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Bridge.lean#L35-L36) with [`Spectral.inequality`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/SpectralBound/Inequality.lean#L21) and [`localBridge`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/LocalEstimate.lean#L88). Their conclusion is the proposition used in §2. The authors’ [scope note](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md) distinguishes their Lean proof from their printed proof and identifies which results have formal counterparts. Upstream uses [Lean 4.34.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/lean-toolchain) and [Mathlib `d13f23b723b8`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/lake-manifest.json). The [Brocard toolchain](../../lean/lean-toolchain) is 4.36.0. The [standalone build](height-verification.md#reproduction) uses an explicit compatibility patch to compile the 798 reachable OAI modules under Brocard’s pins.
- **B.** OpenAI (2026), [*Beal’s conjecture and primes of order three*](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf), OpenAI Math Release preprint, §§1.1, 3.1–3.2 and 4.3, especially equations (3.1)–(3.3) and Lemma 4.1. Identifier `OAI:Beals-conjecture-and-primes-of-order-three-December-14-2026`. The marked points, metric and flags come from this paper. For $k=4a+2$ the larger root is $(\sqrt{a+1}+\sqrt a)^2$. This equals $(1+r)/(1-r)$ with $r=\sqrt{a/(a+1)}$, so it is exactly the cubic coordinate $U^3$ of cover D over $1=(-a)+(a+1)$. The reverse order negates $U^3$.
- **S.** OpenAI (2026), [*Absolute spectral height inequalities on the projective line*](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf), OpenAI Math Release preprint, §§1, 2.1 and 3.4, Corollary 3.5, equations (3.11)–(3.12) and the table on p. 21. Identifier `OAI:Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026`. This is reference [31] in B.

The two source PDFs have the following SHA-256 digests.

```text
B  3f090021c5c0f91171a41263b1286b29cba1c7c12d13b3a15ac820b7330389fe
S  ceb103a5340739235684658f612f1eeebae88ffa1ba492c72710cf0fd58598b1
```

The Brocard deductions and the comparison here are AI-authored. [Review and verification scope](conditional-height.md#verification-and-reproduction).
