# PRO-06 — Residual conductor barriers for factorial representations

**Date:** 12 December 2026. **Status:** unconditional candidate deductions, written by AI and pending independent human review. Scoped independent AI reviews and exact computations are recorded below. No claim is formally verified.

## 0. Strongest statement, effect on Brocard, and delivery record

This manuscript does **not** prove that the only positive solutions of
\(n!+1=m^2\) are \((4,5),(5,11),(7,71)\). It proves no new Brown index exclusion and does not prove unconditional finiteness. Its main result eliminates a precise proposed route: a hypothetical unbounded sequence of factorial Frey representations cannot be reduced to uniformly bounded rational levels by choosing an odd residual prime, changing the rational isogeny representative, or applying scalar twists. It also quantifies what happens to ramification after changing the ground field, and treats a different elliptic construction.

Here is the principal statement, with the solution hypothesis separated from the unconditional arithmetic sequence. Write
\[
 e_p(n)=v_p(n!),\qquad
 R_\ell(n)=\prod_{\substack{3\le p\le n\;\mathrm{prime}\\p\ne\ell,\ \ell\nmid e_p(n)}}p
 \quad(\ell\text{ an odd prime}).
\]

**Main result, PRO-06-L1–L4.** For every Brown index \(n\ge8\), choose the even signed integer \(A\) satisfying \(A(A+1)=n!/4\), and let \(V_\ell=E_A[\ell]\), where \(E_A:y^2=x(x-A)(x+1)\). The exact prime-to-\(\ell\) Artin conductor is
\[
 \boxed{C_\ell(n)=
 2^{\mathbf1_{\ell\nmid(e_2(n)-6)}}R_\ell(n).}                 \tag{0.1}
\]
For all positive integers \(n\), whether Brown or not, the arithmetic profiles satisfy
\[
 \boxed{\lim_{n\to\infty}\frac{1}{n}
       \min_{\ell\ \mathrm{odd\ prime}}\log R_\ell(n)
       =c_3:=\frac{\log3}{2}+\frac{\pi}{6\sqrt3}
       =0.851606038373091\ldots .}                              \tag{0.2}
\]
The uniform quantifier over \(\ell\), which may vary with \(n\), is proved rather than inferred from a fixed-prime limit. At every solution the conductor of
\(\chi\otimes\operatorname{Sym}^{d}(E'[\ell])\) is at least
\(R_\ell(n)^d\), for every rationally isogenous \(E'\), every continuous scalar character \(\chi:G_{\mathbb Q}\to\overline{\mathbb F}_\ell^\times\), and \(1\le d<\ell\). These are conductors of the actual representations; arbitrary semisimplified tensor subquotients are outside the statement.

Over any number field \(K\) of degree \(D\), with prime-to-\(\ell\) conductor ideal \(\mathfrak f\) for a scalar twist of \(V_\ell|_{G_K}\), one has
\[
 (|D_K|\operatorname N\mathfrak f)^{1/D}
      \ge C_\ell(n)^{1-1/\ell},\qquad
 (|D_K|^2\operatorname N\mathfrak f)^{1/D}
      \ge C_\ell(n).                                           \tag{0.3}
\]
The first exponential rate \(\tfrac23c_3\) is sharp if an unbounded Brown subsequence exists: a specifically constructed cubic field removes all prime-to-three residual inertia, but its root discriminant has precisely that exponential rate. Thus bounded extension degree alone is not an obstruction; the discriminant cost is essential.

A separate result, **PRO-06-L5**, concerns \(C_n:y^2=x^3+n!\). For \(\ell\ge5\), its residual conductor with \(2,3,\ell\) omitted has exact minimum over quadratic twists
\[
 \boxed{\min_d N_{\ge5,\ne\ell}(C_n^{(d)}[\ell])
 =\prod_{\substack{5\le p\le n\;\mathrm{prime}\\p\ne\ell,\ 3\nmid e_p(n)}}p^2.} \tag{0.4}
\]
Its logarithm is \(2c_3n+o(n)\), uniformly in \(\ell\ge5\). This family exists at nonsolutions too: a Brown solution adds the marked point \((1,m)\), information that the conductor alone forgets.

The analytic input is the ordinary prime number theorem. Tate uniformization, local reduction theory, semistable modularity and a published level-lowering theorem are used with their hypotheses stated below. **No abc, GRH, numerical Szpiro bound, announced theorem, or unproved uniformity principle is used.** The asymptotic statements do not supply a numerical onset. The finite prime-band bound in §3 is effective as written.

### Provenance and exact scope of access

| Item | Observed record |
|---|---|
| Assignment | PRO-06 |
| Model exposed in this session | ChatGPT, GPT-6 Astra Pro as exposed; the owner explicitly supplied `gpt-6-astra-pro` for commit attribution in the authorized continuation |
| Repository | `glorpware/brocard-problem`, read through the connected GitHub integration |
| Required base | `d3214ab3cca2a42008a472f947825ba8df06fa7b` |
| Observed live main tip | `d3214ab3cca2a42008a472f947825ba8df06fa7b`; the compare endpoint returned `identical`, ahead 0, behind 0 |
| Intended branch | `research/pro-06-automorphic` |
| Intended and delivered path | `docs/research/2026-12-12-pro-06-automorphic.md` |
| Delivery mode | Originally delivered standalone; the owner subsequently authorized checkpoint publication, continued research, a second push and a pull request |
| Remote changes | Authorized checkpoint publication is being prepared on the specified branch; the subsequent revision and final handoff record verified remote results. No merge is authorized or performed |
| Workspace instructions | The supplied user instructions and pinned repository `AGENTS.md` were read. The referenced owner files `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were unavailable in this session |
| Local environment | Python 3.12.16; SymPy was already present. Sage, PARI/GP, cypari2, Lean and Lake were not available. Nothing was installed |
| Project checks | No complete Git checkout or owner workspace was available: `python3 -I scripts/check.py` and the owner `python3 tools/check.py` were not run |
| Formal verification | No Lean source is claimed or supplied; no pinned build or axiom audit was run |

Only temporary labels PRO-06-L1–L6 are proposed. Official claim IDs, the database, digests, indexes and Lean registration are left to the integrator.

## 1. Comparison with the pinned project

The following were read at the required base: `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`, `claims.sql`, and all four requested starting files. The SQL dump was loaded into an in-memory SQLite database and relevant statements, dependencies and review records were inspected. Three continuations and the isogeny-tower note were also read because they materially change what counts as a distinct contribution.

| Existing work | Scope and recorded status at the base | Relation to this manuscript |
|---|---|---|
| E3.1–E3.3, `branches/E-factorial-conductors.md` | Exact factorial-j conductor and the semistable Frey models; E3.1–2 `derived`, E3.3 polynomial identities `formalized` | The model calculation is reconstructed below; its conductor alone is not offered as new |
| E3.20–E3.24, `branches/E-frey-two-isogeny-optimality.md`; `ai/E3.20.md` | Exact rational two-isogeny discriminant maximum for positive consecutive factors with **32 dividing their product**; E3.20 is `derived`, with a recorded passed AI review | This hypothesis is exactly the factorial range \(n\ge8\); it covers none of the three known solutions. We study residual inertia and conductor, not another discriminant maximum |
| E7.1–E7.4, `branches/E-frey-odd-isogenies.md` | No rational odd-prime cyclic isogenies for nonsingular integral \(A\), including quadratic twists; E7.1–3 `derived`, with recorded AI reviews | The irreducibility argument is reconstructed in §4 and transfers the residual statement to every rational isogeny representative |
| E3.25–E3.29, `branches/E-frey-isogeny-towers.md` | Discriminant amplification and field/conductor cost in quadratic towers; written infinite deductions `heuristic` | Our field-cost result concerns residual inertia, permits arbitrary finite extensions, and explicitly exhibits degree-\(\ell\) fields that kill it |
| E3.30–E3.36, `branches/E-frey-odd-neutrality.md` | E3.30 already asserts full odd-primary images and simultaneous special-linear independence from two-primary torsion; E3.30–34 `heuristic`, without a recorded independent review | Full images and independence are not new PRO-06 claims. They are not needed for the conductor proofs |
| E7.5–E7.14, `branches/E7-pure-cubic-sclass.md`, `branches/E7-quartic-resolvent.md` | Pure cubic S-class and quartic-resolvent constructions; infinite deductions `heuristic`; finite arithmetic E7.9 and E7.14 `computed` | Their parity obstruction already has a documented nonsolution control at \(n=9\). We do not promote these provisional claims or repeat the construction as a new obstruction |

The contribution offered for integration is the exact residual-conductor ledger, the sharp **uniform** constant in (0.2), its persistence for specified representation operations, the sharp residual ramification/discriminant tradeoff, and the independently analyzed CM companion. No mathematical priority claim is made. Readable immutable links to all project comparison files are given in §10.

## 2. PRO-06-L1: minimal models and the local representation ledger

### 2.1 Construction and displayed invariants

Suppose \(n!+1=m^2\), \(n\ge4\), and \(m>0\). Since \(m\) is odd, put
\(a=(m-1)/2\). Then \(a(a+1)=n!/4\). Exactly one of \(a,-a-1\) is even; call it \(A\). Thus \(A\ne0,-1\), possibly negative, and
\[
 A(A+1)=n!/4.
\]
For the displayed equation
\[
 E_A:y^2=x^3+(1-A)x^2-Ax
\]
the standard Weierstrass formulas give
\[
 c_4=16(A^2+A+1),\quad
 c_6=32(A-1)(A+2)(2A+1),\quad
 \Delta=16A^2(A+1)^2=(n!)^2.                                   \tag{2.1}
\]
These are displayed-model invariants. The last equality is **not** the minimal discriminant formula for \(n\ge8\).

At an odd prime \(p\mid A(A+1)\), \(c_4\equiv16\pmod p\). Hence this equation is minimal at \(p\) and has multiplicative reduction of type
\(I_{2v_p(A(A+1))}\), with conductor exponent one. At any odd prime outside \(A(A+1)\) it has good reduction. These minimality and reduction criteria, and the general invariant formulas, are standard [C, §3.1–3.2; DDT, §1.1 and §2.2].

The split signs also matter. If \(p\mid A\), the node at the origin has tangent cone \(y^2=x^2\), so reduction is split. If \(p\mid A+1\), translate \(x=-1+z\); the tangent cone is \(y^2=-z^2\). Thus
\[
 \epsilon_p=
 \begin{cases}
 +1,&p\mid A,\\
 \left(\dfrac{-1}{p}\right),&p\mid A+1.
 \end{cases}                                                    \tag{2.2}
\]
Here \(\epsilon_p=+1\) denotes split and \(-1\) nonsplit multiplicative reduction. In particular every bad \(p\equiv1\pmod4\) is split, regardless of the allocation of its factorial prime power.

### 2.2 The prime two, including the boundary cases

Let \(t=v_2(A)\). For any nonzero even integer \(A\), the complete relevant table is

| \(t\) | A minimal equation | \(v_2(\Delta_{\min})\) | Reduction at 2 | Conductor exponent at 2 |
|---:|---|---:|---|---:|
| 1 | Original displayed equation | 6 | III | 5 |
| 2 | Original displayed equation | 8 | \(I_1^*\) | 3 |
| 3 | Original displayed equation | 10 | III* | 3 |
| 4 | Equation (2.3) | 0 | Good | 0 |
| \(\ge5\) | Equation (2.3) | \(2t-8\) | Split \(I_{2t-8}\) | 1 |

For \(t\ge4\), substitute \(x=4X\), \(y=8Y+4X\). The resulting integral model is
\[
 Y^2+XY=X^3-\frac A4X^2-\frac A{16}X,                           \tag{2.3}
\]
with
\[
 c_{4,\min}=A^2+A+1,\quad
 c_{6,\min}=\frac{(A-1)(A+2)(2A+1)}2,\quad
 \Delta_{\min}=\frac{A^2(A+1)^2}{256}.                           \tag{2.4}
\]
The odd \(c_4\) proves minimality at two. For \(t\ge5\), reduction is \(Y^2+XY=X^3\), with two distinct tangent lines \(Y=0\), \(Y=X\). Thus it is split, including when \(A<0\). For \(t=4\), the discriminant is a unit.

Here are sufficient details to reproduce the small rows using Tate's algorithm as printed in [C, §3.2, pp.66–68]. For \(t\le3\), (2.1) has discriminant valuation \(4+2t<12\), so it is already minimal. At \(t=1\), \(b_8=-A^2\) has valuation two, giving type III and conductor exponent \(6-1=5\). For \(t\ge2\), first set \(y=Y+x\), giving coefficients \([2,-A,0,-A,0]\). The auxiliary cubic is
\[
 T^3-(A/2)T^2-(A/4)T.
\]
If \(A=4u\), \(u\) odd, this reduces to \(T(T+1)^2\). Moving its double root to zero with \(x=X+2\) gives
\([2,6-4u,4,12-20u,8-24u]\). The first quadratic in the \(I_m^*\) branch is separable since \(a_3/4=1\); hence the type is \(I_1^*\) and the conductor exponent is \(8-1-4=3\). If \(A=8u\), the cubic has a triple root, \(a_3=a_6=0\), and \(v_2(a_4)=3\); the algorithm gives III* and exponent \(10-7=3\). In particular that row is not \(I_3^*\).

In the factorial specialization,
\[
 t=e_2(n)-2=
 \begin{cases}1,&n=4,5,\\2,&n=6,7,\\\ge5,&n\ge8.\end{cases}
\]
The intermediate values three and four never occur. This verifies the exact range of E3.20: **among factorial candidates, \(32\mid A(A+1)\) if and only if \(n\ge8\)**.

For every hypothetical Brown \(n\ge8\), therefore,
\[
 \boxed{\Delta_{\min}(E_A)=(n!/64)^2,
 \quad N(E_A)=P_n:=\prod_{p\le n}p.}                            \tag{2.5}
\]
Write \(\nu_p=v_p(\Delta_{\min})\). Then
\[
 \nu_2=2e_2(n)-12,\qquad \nu_p=2e_p(n)\quad(p\le n\text{ odd}). \tag{2.6}
\]

The three known pairs have to be checked with the small rows, not (2.5):

| \((n,m)\) | \(A\) | Minimal discriminant | Conductor | Matching minimal coefficients / LMFDB |
|---|---:|---:|---:|---|
| \((4,5)\) | 2 | 576 | 96 | \([0,-1,0,-2,0]\), 96.a3 |
| \((5,11)\) | −6 | 14,400 | 480 | After \(x=X-2\): \([0,1,0,-10,8]\), 480.g3 |
| \((7,71)\) | −36 | 25,401,600 | 840 | After \(x=X-12\): \([0,1,0,-420,3168]\), 840.j4 |

The identities \(24+1=25\), \(120+1=121\), \(5040+1=5041\) were checked exactly. The model/conductor table also agrees with independently stored database rows [DB]. No conductor software was run locally.

### 2.3 Inertia away from the residual prime

Let \(\ell\) be odd and \(V_\ell=E_A[\ell]\). At a multiplicative prime \(p\ne\ell\), Tate uniformization, after an unramified quadratic splitting extension if needed, gives on inertia
\[
 \bar\rho_\ell(\sigma)=
 \begin{pmatrix}1&\nu_p\bar t_\ell(\sigma)\\0&1\end{pmatrix},   \tag{2.7}
\]
where the tame character \(\bar t_\ell\) is onto \(\mathbb F_\ell\). One direct derivation is to work over \(\mathbb Q_p^{\mathrm{nr}}\): the torsion is generated by a primitive \(\ell\)-th root of unity and an \(\ell\)-th root of the Tate parameter \(q\), and \(v_p(q)=\nu_p\). Units have \(\ell\)-th roots over this unramified field, since \(p\ne\ell\). The extension is therefore unramified exactly when \(\ell\mid\nu_p\). This also proves the statement for \(\ell=3\); it is not an unjustified application of a source assuming \(\ell\ge5\). See [R, Proposition 3.4] and [DDT, Proposition 2.12].

Wild inertia acts trivially. If \(\ell\nmid\nu_p\), the inertia-fixed subspace has dimension one, so its Artin conductor exponent is one; otherwise it is zero. At good primes \(p\ne\ell\), inertia is trivial. Applying (2.6) proves (0.1). This is an equality, including its factor at two.

At an odd removed bad prime, the resulting unramified Frobenius polynomial is
\[
 T^2-\epsilon_p(p+1)T+p\pmod\ell.                              \tag{2.8}
\]
The unramified splitting character takes Frobenius to \(\epsilon_p\); the two diagonal characters of the Tate representation are that character times \(\bar\chi_\ell\) and times 1. At a retained bad prime this describes the diagonal characters, but inertia is still nontrivial. **Locally semisimplifying before computing the conductor would erase the transvection and invalidate the calculation.**

At a good prime \(p>n\), \(p\ne\ell\), the polynomial is
\[
 T^2-a_pT+p,\qquad
 a_p=-\sum_{x\bmod p}\left(\frac{x(x-A)(x+1)}p\right),
\]
reduced modulo \(\ell\). Full rational two-torsion gives \(a_p\equiv p+1\pmod4\). These traces retain information not present in the conductor; no theorem excluding their simultaneous realization is proved here.

### 2.4 The residual characteristic is a different local problem

The prime \(p=\ell\) is deliberately absent from the prime-to-\(\ell\) conductor. The restriction to odd residual primes also matters: \(E_A[2]\) is the trivial representation because all two-torsion is rational. Using it discards the factorial inertia and does not meet the irreducibility hypothesis in the level-lowering argument. If \(\ell>n\), the curve has good reduction there and \(E_A[\ell]\) extends to a finite flat group scheme over \(\mathbb Z_\ell\). For good ordinary reduction, inertia has semisimplification \(1\oplus\bar\chi_\ell\); for good supersingular reduction it has the usual level-two fundamental-character alternative. No ordinary assumption follows from the factorial equation [DDT, Proposition 2.11].

For \(\ell\ge5\) and \(\ell\le n\), reduction is multiplicative and the local representation is an unramified quadratic twist of
\(\begin{pmatrix}\bar\chi_\ell&*\\0&1\end{pmatrix}\). The precise finite-flat criterion is
\[
 E_A[\ell]\text{ is finite flat at }\ell
 \quad\Longleftrightarrow\quad
 \ell\mid\nu_\ell
 \quad\Longleftrightarrow\quad
 \ell\mid e_\ell(n).                                          \tag{2.9}
\]
This use is within [R, Proposition 3.5]'s stated range; [DDT, Proposition 2.12(d)] gives the local statement as well. Finite flatness does not mean unramifiedness: the cyclotomic determinant is ramified at \(\ell\). The modular argument below explicitly takes \(\ell=5\).

## 3. PRO-06-L2: how much conductor must remain?

### 3.1 An effective band that cannot be removed

For every \(n\ge9\), if \(n/3<p\le n\), then \(p>\sqrt n\), and
\[
 e_p(n)=\lfloor n/p\rfloor\in\{1,2\}.
\]
For \(n=8\) the same assertion follows directly from the primes \(3,5,7\). No odd prime divides either one or two. Consequently, for every \(n\ge8\) and every odd \(\ell\),
\[
 \prod_{\substack{n/3<p\le n\;\mathrm{prime}\\p\ne\ell}}p
       \mid R_\ell(n),
 \qquad
 \log R_\ell(n)\ge\vartheta(n)-\vartheta(n/3)-\log n,            \tag{3.1}
\]
where \(\vartheta(x)=\sum_{p\le x}\log p\).

This includes the entire requested band \((n/2,n]\): every such prime has \(\nu_p=2\), so none with \(p\ne\ell\) can disappear from the residual conductor. If \(p=\ell\ge5\) is in this band, (2.9) fails because \(e_\ell(n)=1\); thus it also remains in the weight-two modular level considered in §4. The omission of the residual prime from (3.1) is a definition, not an unexplained removal.

### 3.2 Fixed residual prime: exact asymptotic constant

For any fixed odd \(\ell\), define
\[
 D_\ell=\sum_{j\ge1}\frac{1}{\ell j(\ell j+1)},\qquad
 c_\ell=1-D_\ell.
\]
Then
\[
 \lim_{n\to\infty}\frac{\log R_\ell(n)}n=c_\ell.                \tag{3.2}
\]
Indeed fix \(K\ge1\). When \(n>(K+1)^2\), every prime in
\((n/(k+1),n/k]\), \(1\le k\le K\), has factorial valuation exactly \(k\). The logarithmic contribution of the retained primes in these intervals is
\[
 \sum_{\substack{1\le k\le K\\\ell\nmid k}}
 [\vartheta(n/k)-\vartheta(n/(k+1))],                           \tag{3.3}
\]
apart from omission of \(p=\ell\), which changes the sum by at most \(\log n\). The remaining primes have total logarithm at most \(\vartheta(n/(K+1))\). The prime number theorem \(\vartheta(x)/x\to1\) [PNT, (1.1)] first sends (3.3), divided by \(n\), to
\(\sum_{1\le k\le K,\ell\nmid k}1/(k(k+1))\). Letting \(K\to\infty\) proves (3.2). The possible prime two contributes only a bounded error.

### 3.3 Uniformity when the residual prime changes with n

For the lower bound in (0.2), retain only the finitely many intervals in (3.3). The prime number theorem error is \(o_K(n)\) **uniformly in \(\ell\)**: each of the finitely many interval terms has coefficient zero or one. Furthermore
\[
 \sum_{\substack{1\le k\le K\\\ell\nmid k}}\frac1{k(k+1)}
 \ge 1-\frac1{K+1}-D_\ell
 \ge 1-\frac1{K+1}-D_3,                                      \tag{3.4}
\]
because every summand of \(D_\ell\) decreases with \(\ell\ge3\). Thus
\[
 \liminf_{n\to\infty}\inf_{\ell\;\mathrm{odd\ prime}}
       \frac{\log R_\ell(n)}n\ge 1-D_3-\frac1{K+1}.
\]
Let \(K\to\infty\). For the opposite bound choose \(\ell=3\) and use (3.2). This proves the claimed uniform limit without interchanging an infinite minimum and a pointwise asymptotic. The minimum exists: all \(\ell>n\) give the same product.

The constant can be evaluated elementarily:
\[
 D_3=\sum_{j\ge1}\left(\frac1{3j}-\frac1{3j+1}\right)
     =\int_0^1\frac{x^2}{1+x+x^2}\,dx,
\]
so
\[
 1-D_3=\int_0^1\frac{1+x}{1+x+x^2}\,dx
       =\frac12\log3+\frac{\pi}{6\sqrt3}.
\]
Equation (0.1) changes logarithms by at most \(\log2\), so the same limit holds for \(C_\ell(n)\). Since \(\log P_n\sim n\), the best possible odd residual choice retains asymptotically at least 85.1606% of the logarithm of the original conductor. This does **not** say that \(\ell=3\) minimizes the product at every finite \(n\). For example \(R_3(9)=35\) while \(R_7(9)=15\).

The exact bound (3.1) is immediately computable at any specified \(n\). No numerical threshold for \(R_\ell(n)\ge\exp((c_3-\varepsilon)n)\) is asserted; deriving one requires an explicit prime-number-theorem error bound and a specified \(\varepsilon\).

## 4. PRO-06-L6: one legitimate level-lowering application, with ell = 5

This section identifies the modular alternatives that actually remain. Its purpose is to avoid claiming that a ramification calculation by itself proves the existence of a lower-level newform or a contradiction.

### 4.1 Irreducibility and rational isogenies

We reconstruct the relevant E7 proof rather than assuming an unverified full-image statement. The three rational points \((0,0),(A,0),(-1,0)\) give full rational two-torsion. Suppose an odd-prime rational cyclic \(q\)-isogeny exists. Choose independent rational two-torsion points \(P,Q\), form \(f:E\to E'=E/\langle P\rangle\), and let \(g:E'\to E\) be the dual.

One has \(g(E'[2])=\langle P\rangle\). The inverse image \(g^{-1}(\langle Q\rangle)\) is a Galois-stable order-four group whose two-torsion is only \(\ker g\), hence is cyclic. Pulling back the stable order-\(q\) subgroup through the isomorphism \(E'[q]\simeq E[q]\), and adding it to this order-four group, gives a rational cyclic \(4q\)-isogeny on \(E'\). The published rational cyclic-degree list allows only \(q=3\) [CL, Theorem 4.6].

For \(q=3\), the division polynomial is
\[
 \Psi_A(X)=3X^4+4(1-A)X^3-6AX^2-A^2.
\]
A stable order-three subgroup is equivalent to a rational root. The identity
\[
 (A+X^2(2X+3))^2-4[X(X+1)]^3=-\Psi_A(X)                       \tag{4.1}
\]
excludes such a root for integral nonsingular \(A\). Here are the details. Write a root as \(x=u/v\) in lowest terms; the rational-root theorem gives \(v=1\) or 3. The cases \(x=0,-1\) force \(A=0,-1\). Otherwise (4.1) makes
\[
 \left(\frac{A+x^2(2x+3)}{2x(x+1)}\right)^2=x(x+1).
\]
Thus \(u(u+v)\) is a square. The factors are coprime; their nonnegative absolute values must be squares differing by \(v\). Difference one gives only \(x=0,-1\). Difference three gives \(x=1/3,-4/3\). But
\[
 \Psi_A(1/3)=-\frac{(A+1)(27A-5)}{27},\quad
 \Psi_A(-4/3)=-\frac{A(27A+32)}{27},
\]
so integrality of \(A\) again forces a singular parameter. The division-polynomial interpretation is standard [Debry, §1, p.597]; the arithmetic proof is the existing E7 argument.

Hence \(E_A[\ell]\) is irreducible over \(\mathbb F_\ell\) for every odd \(\ell\). For the level-lowering theorem this suffices. If absolute irreducibility is required in another formulation, a retained transvection together with irreducibility gives it: an invariant line over an algebraic closure would have to be the unique fixed line of that transvection, a line already defined over \(\mathbb F_\ell\), contradicting irreducibility.

Every rational isogeny has the same target as a cyclic isogeny after removal of a multiplication factor. Indeed its kernel has invariant factors \(\mathbb Z/r\times\mathbb Z/s\), \(r\mid s\); its subgroup killed by \(r\) is all of \(E[r]\), so the map factors through \([r]\), leaving a cyclic kernel of order \(s/r\). Its order has no odd prime divisor by the preceding argument. Thus every rational isogeny representative is reachable through two-isogenies, and all its odd torsion modules agree with those of \(E_A\). This does not claim that every isogeny degree is a power of two: \([3]\) has degree nine.

### 4.2 Exact choices in the level-lowering theorem

Fix **\(\ell=5\)** and a hypothetical Brown \(n\ge8\). The curve is semistable of squarefree conductor \(P_n\); it is modular by [W, Theorem 0.4]. Its residual representation is irreducible by §4.1.

There is a prime \(q\ne5\) dividing \(P_n\) at which the representation is not finite in Ribet's terminology. To see this, choose a Bertrand prime \(p_0\in(n/2,n]\). If \(p_0\ne5\), its discriminant valuation is two. If \(p_0=5\), use \(q=3\): since
\(0<e_3(n)<n/2<5\), the valuation \(2e_3(n)\) is not divisible by five. Keep this prime \(q\) throughout the lowering.

Ribet [R, Theorem 5.1] applies to an irreducible representation modular at squarefree level \(N\), with a retained nonfinite prime \(q\mid N\), \(q\ne\ell\). A prime \(p\mid N\) where the representation is finite can be removed; the theorem allows \(p=\ell\). For \(p\ne5\), finiteness means unramifiedness, already computed in §2.3. At \(p=5\), it means finite flatness, checked by (2.9).

Applying that theorem successively yields modularity in weight two at level
\[
 \boxed{M_5(n)=\prod_{\substack{p\le n\;\mathrm{prime}\\5\nmid\nu_p}}p,
 \quad\nu_2=2e_2(n)-12,\quad\nu_p=2e_p(n)\ (p\text{ odd}).}     \tag{4.2}
\]
This is the assertion **modular at the displayed level**, not an assertion that the associated newform has rational coefficients or corresponds to another elliptic curve over \(\mathbb Q\). Nor do we need to assert that this is the exact minimal level among every possible formulation. Away from five its support is forced by the residual conductor. Its prime-to-five part is exactly \(C_5(n)\), and
\[
 C_5(n)\le M_5(n)\le5C_5(n),\qquad
 \log M_5(n)=c_5n+o(n),\quad
 c_5=1-\sum_{j\ge1}\frac1{5j(5j+1)}>c_3.                       \tag{4.3}
\]
Every prime in \((n/2,n]\) stays in (4.2), including five if five lies in the band. In fact (3.1) gives the larger surviving band away from the residual characteristic. This rules out a descent to a fixed finite collection of rational levels; it does not rule out eliminating a growing set of modular forms by additional information.

The first unresolved step in a proposed contradiction is now explicit: prove that no weight-two form at this growing level can satisfy the correlated local and Frobenius data, rather than treating the mere existence of such a level as impossible.

## 5. PRO-06-L3: twists, symmetric powers and self-tensors

Let \(\chi:G_{\mathbb Q}\to\overline{\mathbb F}_\ell^\times\) be continuous. Its image is finite of order prime to \(\ell\). At a prime dividing \(C_\ell(n)\), the inertia of \(V_\ell\) is generated by a nontrivial unipotent matrix \(U\) of order \(\ell\).

The kernel of \(\chi\) on inertia still maps onto that order-\(\ell\) subgroup. Namely, if \(\rho(g)=U\) and \(\chi(g)\) has order \(r\), then \(g^r\) lies in the kernel of \(\chi\), while \(U^r\) remains a generator because \((r,\ell)=1\). Scalar twisting cannot cancel this monodromy.

For \(1\le d<\ell\), realize \(\operatorname{Sym}^d U\) on homogeneous polynomials by \(Y\mapsto Y+X\). Its fixed space is exactly the line spanned by \(X^d\). To prove this, set \(X=1\); if a nonconstant polynomial has degree \(j\le d<\ell\), its finite difference has nonzero leading coefficient \(j\) times the original leading coefficient. It cannot be invariant under translation by one.

Consequently
\[
 a_p(\chi\otimes\operatorname{Sym}^d V_\ell)\ge d
 \quad\text{at every }p\mid C_\ell(n),
\]
and
\[
 N^{(\ell)}(\chi\otimes\operatorname{Sym}^d V_\ell)
       \ge C_\ell(n)^d\ge R_\ell(n)^d.                         \tag{5.1}
\]
If \(\chi\) is unramified at \(p\), the exponent is exactly \(d\). If it is ramified there, the only possible fixed line for the unipotent subgroup is acted on nontrivially by \(\chi\), so the fixed space is zero; the exponent is at least \(d+1\), with any Swan contribution nonnegative. §4.1 transfers this to all rational isogeny representatives. In particular it covers quadratic twists of those curves.

For odd \(\ell\),
\[
 \operatorname{Ad}^0(V_\ell)
 \simeq\operatorname{Sym}^2(V_\ell)\otimes\det(V_\ell)^{-1},
\]
so the trace-zero adjoint has exponent two at each retained prime. Also
\(V_\ell\otimes V_\ell^*\simeq1\oplus\operatorname{Ad}^0(V_\ell)\), with the same exponent two. This natural self-coupling increases the conductor contribution rather than erasing it.

There is an essential boundary to the conclusion: \(\wedge^2V_\ell=\det V_\ell\) is cyclotomic and unramified outside \(\ell\). It is a counterexample to any assertion that all tensor operations preserve factorial ramification. At \(d=\ell\), the additional invariant \(Y^\ell-X^{\ell-1}Y\) also shows why the degree restriction is necessary. The claim concerns the stated actual representations, not arbitrary subquotients or their local semisimplifications; no symmetric-power automorphy theorem is invoked.

## 6. PRO-06-L4: base change and the cost of killing inertia

Let \(K/\mathbb Q\) be any finite extension, not assumed Galois, of degree \(D\). Let \(\mathfrak f\) be the conductor ideal away from primes over \(\ell\) of \(\chi\otimes V_\ell|_{G_K}\), where \(\chi\) is any continuous scalar character of \(G_K\).

At a rational prime \(p\mid C_\ell(n)\), denote by \(e_v,f_v,\delta_v\) the ramification index, residue degree and different exponent of \(K_v/\mathbb Q_p\). The Tate parameter satisfies \(v_v(q)=e_vv_p(q)\). Applying the local argument of §2.3 over \(K_v\) shows directly that the original residual inertia survives exactly when \(\ell\nmid e_v\), even for non-Galois extensions. By §5 a scalar twist cannot remove surviving inertia. Thus
\[
 a_v\ge\mathbf1_{\ell\nmid e_v},\quad
 \delta_v\ge e_v-1,\quad
 \sum_{v\mid p}e_vf_v=D.                                      \tag{6.1}
\]
The different inequality and its norm/discriminant relation are [S, Theorems 12.27 and 12.17]. They hold for wild extensions too.

If \(\ell\nmid e\), then \(e-1+\mathbf1_{\ell\nmid e}=e\). If \(\ell\mid e\), then \(e\ge\ell\) and \(e-1\ge(1-1/\ell)e\). Therefore
\[
 \begin{aligned}
 v_p(|D_K|\operatorname N\mathfrak f)
 &\ge\sum_{v\mid p}f_v(e_v-1+\mathbf1_{\ell\nmid e_v})\\
 &\ge D(1-1/\ell).
 \end{aligned}
\]
Multiplying over retained primes proves the first inequality in (0.3). The elementary inequality
\(2(e-1)+\mathbf1_{\ell\nmid e}\ge e\) proves the second. Both estimates use actual local conductors and different exponents, so an induction theorem or a semisimplification argument is unnecessary.

Uniformly in \(K,\chi,\ell\), these costs have respective lower rates
\[
 \exp\bigl((\tfrac23c_3-o(1))n\bigr),\qquad
 \exp\bigl((c_3-o(1))n\bigr)                                   \tag{6.2}
\]
along any unbounded hypothetical Brown sequence. The second discriminant weight is the natural rank-two weight in conductor-of-induction formulas, but that formula is not needed for the proof.

### Sharp control: degree three can kill every retained prime

The following construction prevents an overstatement of the obstruction. Set \(C=C_\ell(n)\), a squarefree integer coprime to \(\ell\). If \(C>1\), take
\[
 K=\mathbb Q(C^{1/\ell}).
\]
At every \(p\mid C\), \(X^\ell-C\) is Eisenstein, giving degree \(\ell\) and a unique prime with ramification index \(\ell\). This ramification is tame because \(p\ne\ell\), including \(p=2\) when two divides \(C\). It kills all of (2.7). At every other prime away from \(\ell\), the original representation was already unramified, so its restriction stays unramified. Hence
\[
 \mathfrak f(V_\ell|_{G_K})=1\quad\text{away from }\ell.
\]
The tame different exponent at \(p\mid C\) is \(\ell-1\), while the polynomial discriminant has absolute value \(\ell^\ell C^{\ell-1}\). Since the field discriminant divides the order discriminant,
\[
 C^{1-1/\ell}\le\operatorname{rd}(K)
       \le\ell C^{1-1/\ell}.                                 \tag{6.3}
\]
For \(C=1\), take \(K=\mathbb Q\). In particular choosing \(\ell=3\) proves that the first rate in (6.2) is sharp. The second is already sharp at the exponential scale by taking \(K=\mathbb Q\), \(\chi=1\), \(\ell=3\). These sharpness assertions concern actual curves only along an unbounded Brown subsequence, if one exists; the arithmetic limits for \(C_\ell(n)\) are unconditional for all integers \(n\).

A representation can therefore acquire fixed ramification support over cubic fields while the fields vary with exponentially growing root discriminant. Applying a theorem uniform only for a fixed number field would leave precisely that variation uncontrolled.

## 7. PRO-06-L5: a different construction, the CM companion

Let \(F=n!\) and
\[
 C_F:y^2=x^3+F.
\]
This curve exists for every \(n\). A Brown solution supplies the integral point \((1,m)\). We analyze its residual representations as an alternative to the consecutive-factor Frey curve.

### 7.1 Minimality and inertia at p at least five

For a prime \(p\ge5\), write \(v_p(F)=6q+r\), \(0\le r<6\), and \(F=p^{6q+r}u\), \(p\nmid u\). The change \(x=p^{2q}X\), \(y=p^{3q}Y\) gives
\(Y^2=X^3+p^ru\), with discriminant \(-432p^{2r}u^2\). Since \(2r<12\), this integral equation is minimal at \(p\).

For \(\ell\ge5\), \(p\ne\ell\), the local table is

| \(r\) | Kodaira type | \(v_p(\Delta_{\min})\) | Inertia order | Residual conductor exponent |
|---:|---|---:|---:|---:|
| 0 | \(I_0\) | 0 | 1 | 0 |
| 1 | II | 2 | 6 | 2 |
| 2 | IV | 4 | 3 | 2 |
| 3 | \(I_0^*\) | 6 | 2 | 2 |
| 4 | IV* | 8 | 3 | 2 |
| 5 | II* | 10 | 6 | 2 |

The Kodaira column agrees with the published sextic-twist table [BD, §6.6, pp.34–35]. The residual conductor column has the following direct proof, which does not assume global residual irreducibility.

Over \(\mathbb Q_p^{\mathrm{nr}}\), every unit has a sixth root by Hensel's lemma, because \(p\nmid6\). Adjoining a sixth root \(b\) of \(F\) has tame ramification degree \(e=6/\gcd(6,r)\). The isomorphism to \(Y^2=X^3+1\) identifies inertia with
\[
 (X,Y)\longmapsto(\zeta^2X,\zeta^3Y),\quad\zeta\in\mu_e.
\]
The curve with coefficient one has good reduction. Its prime-to-\(p\) torsion is unramified, so this twist cocycle accounts for the inertia action. A nonidentity automorphism of order 2, 3 or 6 fixes respectively 4, 3 or 1 geometric points. It therefore cannot fix all \(\ell^2\) torsion points when \(\ell\ge5\); the action on that torsion is faithful. Its matrix has order \(e\), determinant one, and is semisimple because \(e\mid6\) is prime to \(\ell\). If a nonidentity such matrix had eigenvalue one, both eigenvalues would be one and semisimplicity would force the identity. Thus the fixed space is zero whenever \(r\ne0\). The Swan conductor vanishes, proving exponent two. When \(r=0\), it is zero.

No assertion from this tame calculation is made at \(p=2,3,\ell\), or at residual characteristics 2 and 3. Omitting those factors suffices for the lower bound.

There is a concrete issue at residual characteristic three: \(C_F\) always has the Galois-stable order-three subgroup \(\{O,(0,\sqrt F),(0,-\sqrt F)\}\). The two affine points are flexes (their tangent is horizontal), so they have order three. Thus \(C_F[3]\) is reducible; the irreducible level-lowering application of §4 cannot simply be transferred to it. This observation does not rule out a different method using three-adic extensions or the marked point.

### 7.2 Exact optimum over all quadratic twists

A quadratic twist has equation
\[
 C_F^{(d)}:y^2=x^3+d^3F,
 \quad d\in\mathbb Q^\times/\mathbb Q^{\times2}.
\]
Twisting replaces \(r\) by \(r+3v_p(d)\pmod6\). It can produce zero exactly when \(3\mid e_p(n)\); otherwise the conductor exponent remains two. At primes outside the factorial support, a ramified twist only introduces a new exponent two. All minimizing local choices are simultaneously realized by the squarefree integer
\[
 d_0=\prod_{\substack{5\le p\le n\;\mathrm{prime}\\e_p(n)\equiv3\pmod6}}p.
\]
This proves (0.4), including attainability of the minimum. Applying (3.2) at three, and losing at most \(O(\log n)\) on omitting \(2,3,\ell\), proves
\[
 \log\min_d N_{\ge5,\ne\ell}(C_F^{(d)}[\ell])
       =2c_3n+o(n),                                           \tag{7.1}
\]
uniformly over \(\ell\ge5\).

The conclusion is not that these representations are globally impossible: they exist at every \(n\). It is that this construction also fails to give bounded levels through quadratic twisting and residual conductor deletion. A useful further obstruction must remember the marked point with x-coordinate one.

### 7.3 Why unrestricted sextic twisting changes the problem

An arbitrary sextic twist can make the curve constant, \(C_1:y^2=x^3+1\), but transports a hypothetical Brown point to
\[
 (F^{-1/3},mF^{-1/2})\in C_1(K_n),\qquad
 K_n=\mathbb Q(F^{1/6}).
\]
For \(n\ge8\), every prime in \((n/2,n]\) is greater than three and has valuation one in \(F\). The polynomial \(X^6-F\) is Eisenstein at such a prime; hence \([K_n:\mathbb Q]=6\), and all these primes are totally and tamely ramified. Their different exponent is five. It follows that
\[
 \operatorname{rd}(K_n)
 \ge\prod_{n/2<p\le n}p^{5/6}
 =\exp((5/12+o(1))n).                                        \tag{7.2}
\]
A fixed elliptic curve over fields of fixed degree but growing discriminant is not a fixed-field problem. No fixed-field finiteness theorem has been applied uniformly here.

## 8. Exact experiments and negative controls

All decisions in the programs below use integer arithmetic. Decimal logarithms are descriptive output only. Two distinct arithmetic methods are required before a finite range is called cross-checked. Neither formula testing nor matrix testing is represented as an independent implementation of Tate's algorithm, computation of division fields, or proof of the asymptotic theorem.

### 8.1 Main arithmetic and representation controls

The first program has the following scopes:

- Factorial conductor profiles: sieve plus Legendre's formula versus trial primes plus repeated division of the explicitly multiplied factorial, for every \(8\le n\le1000\) and ten specified odd residual primes.
- All residual choices through \(n=500\): a second product construction factors the exponents and assembles deleted primes; all odd primes up to \(n\), plus the first prime above \(n\), are checked. Larger residual primes give the same profile as that last choice.
- Larger samples at \(100,1000,10000,100000\): Legendre valuations are compared with cumulative trial factorization of each integer up to \(n\).
- Invariants: general Weierstrass formulas and the independent product of squared root differences are compared for 256 even parameters in \([-256,256]\setminus\{0\}\); 32 integral changes of model are checked. These are arbitrary consecutive-integer controls, not 256 Brocard indices.
- The symmetric-power ranks and base-change inequalities are regression controls for the proved algebra. They are not described as independently computed Galois conductors.

The strongest negative control is
\[
 A=224,\qquad4A(A+1)=201600=5\cdot8!,\qquad5\cdot8!+1=449^2.
\]
Its odd valuations at \((3,5,7)\) are \((2,2,1)\), while those of \(8!/4\) are \((2,1,1)\). Each is either one or two; the dyadic minimal-discriminant valuation is two in both profiles. Consequently the **entire collection** of odd residual conductor numbers agrees with the formal \(n=8\) prescription:
\[
 C_\ell=\begin{cases}210/\ell,&\ell=3,5,7,\\210,&\ell>7.\end{cases}
\]
Yet \(200^2<8!+1=40321<201^2\). Thus even all odd residual conductor profiles together do not recover the factorial equation. This control does not assert equality of full local extension classes or good-prime Frobenius traces.

Save the following block as `pro06_verify.py` and run exactly:

```bash
python3 -I pro06_verify.py
```

```python
from math import comb, factorial, isqrt, log, prod
from fractions import Fraction


def primes(n):
    flags = bytearray(b'\x01') * (n + 1)
    flags[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p:n+1:p] = b'\x00' * ((n-p*p)//p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def legendre(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def valuation(a, p):
    a = abs(a)
    assert a
    total = 0
    while a % p == 0:
        a //= p
        total += 1
    return total


def factor_trial(a):
    out = {}
    d = 2
    while d*d <= a:
        while a % d == 0:
            out[d] = out.get(d, 0) + 1
            a //= d
        d += 1
    if a > 1:
        out[a] = out.get(a, 0) + 1
    return out


def residual_product(exponents, ell):
    return prod(p for p, e in exponents.items()
                if p != 2 and p != ell and e % ell)


# Method A uses a sieve and Legendre. Method B uses trial primes and
# repeated division of the independently multiplied factorial.
ells = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
all_primes = primes(1009)
assert all_primes == [p for p in range(2, 1010) if trial_prime(p)]
F = 1
profile_checks = 0
all_ell_checks = 0
band_checks = 0
for n in range(1, 1001):
    F *= n
    if n < 8:
        continue
    ea = {p: legendre(n, p) for p in all_primes if p <= n}
    eb = {p: valuation(F, p) for p in range(2, n+1)
          if trial_prime(p)}
    assert ea == eb
    for ell in ells:
        Ra = residual_product(ea, ell)
        Rb = prod(p for p in eb if p > 2 and p != ell
                  and valuation(F, p) % ell != 0)
        assert Ra == Rb
        # Exact dyadic term of the semistable factorial profile.
        assert ((2*ea[2]-12) % ell == 0) == ((eb[2]-6) % ell == 0)
        profile_checks += 1
    for p, e in ea.items():
        if 3*p > n:
            assert e in (1, 2)
            band_checks += 1
    if n <= 500:
        # Independent factor-the-exponents construction of deleted primes.
        odd_P = prod(p for p in eb if p > 2)
        deleted = {}
        for p, e in eb.items():
            if p == 2:
                continue
            for ell in factor_trial(e):
                if ell > 2 and p != ell:
                    deleted[ell] = deleted.get(ell, 1) * p
        next_prime = next(p for p in all_primes if p > n)
        candidates = [p for p in all_primes if 2 < p <= n] + [next_prime]
        for ell in candidates:
            divisor = deleted.get(ell, 1) * (ell if ell <= n else 1)
            assert odd_P % divisor == 0
            assert residual_product(ea, ell) == odd_P // divisor
            all_ell_checks += 1
print('factorial profile rows (n=8..1000, ten residual primes):', profile_checks)
print('all residual choices (n=8..500, primes<=n plus first>n):', all_ell_checks)
print('prime-band valuation checks:', band_checks)


# Larger profiles: independent cumulative factorization of each integer.
sample_n = {100, 1000, 10000, 100000}
accumulated = {}
big_primes = primes(max(sample_n))
sample_rows = []
for n in range(1, max(sample_n)+1):
    for p, e in factor_trial(n).items():
        accumulated[p] = accumulated.get(p, 0) + e
    if n in sample_n:
        ea = {p: legendre(n, p) for p in big_primes if p <= n}
        assert ea == accumulated
        Ra = residual_product(ea, 3)
        Rb = prod(p for p, e in accumulated.items() if p >= 5 and e % 3)
        assert Ra == Rb
        sample_rows.append((n, sum(p >= 5 and e % 3 != 0 for p,e in ea.items()),
                            Ra.bit_length(), f'{log(Ra)/n:.9f}'))
print('n retained-primes-for-ell3 bitlength(R3) log(R3)/n [display only]')
for row in sample_rows:
    print(*row)


def invariants(a1, a2, a3, a4, a6):
    b2 = a1*a1 + 4*a2
    b4 = a1*a3 + 2*a4
    b6 = a3*a3 + 4*a6
    b8 = a1*a1*a6 - a1*a3*a4 + 4*a2*a6 + a2*a3*a3 - a4*a4
    c4 = b2*b2 - 24*b4
    c6 = -b2**3 + 36*b2*b4 - 216*b6
    D = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    assert c4**3 - c6*c6 == 1728*D
    return c4, c6, D


raw_checks = normalized_checks = 0
for A in range(-256, 257, 2):
    if A == 0:
        continue
    N = A*(A+1)
    c4, c6, D = invariants(0, 1-A, 0, -A, 0)
    assert c4 == 16*(N+1)
    assert c6 == 32*(2*A+1)*(N-2)
    roots = [0, A, -1]
    assert D == 16*prod((roots[i]-roots[j])**2
                        for i in range(3) for j in range(i))
    raw_checks += 1
    if A % 16 == 0:
        nc4, nc6, nD = invariants(1, -A//4, 0, -A//16, 0)
        assert (nc4, nc6, nD) == (c4//16, c6//64, D//4096)
        assert nD == N*N//256
        normalized_checks += 1
print('raw-model invariant controls:', raw_checks)
print('normalized-model invariant controls:', normalized_checks)
print('known n m A raw=minimal-discriminant conductor')
for n, m in [(4, 5), (5, 11), (7, 71)]:
    assert factorial(n)+1 == m*m
    a = (m-1)//2
    A = a if a % 2 == 0 else -a-1
    D = invariants(0, 1-A, 0, -A, 0)[2]
    f2 = {1: 5, 2: 3}[valuation(A, 2)]  # proved by hand in the text
    conductor = 2**f2 * prod(p for p in primes(n) if p > 2)
    print(n, m, A, D, conductor)


# Strong negative control: a nearby generalized-factorial equation.
A = 224
assert 4*A*(A+1) == 5*factorial(8)
assert 5*factorial(8)+1 == 449**2
assert 200**2 < factorial(8)+1 < 201**2
actual_bad = factor_trial(A*(A+1))
virtual_bad = factor_trial(factorial(8)//4)
assert actual_bad.keys() == virtual_bad.keys() == {2,3,5,7}
for ell in ells:
    ea = residual_product(actual_bad, ell)
    eb = residual_product(virtual_bad, ell)
    da = 2*valuation(A,2)-8
    db = 2*legendre(8,2)-12
    Na = ea * (2 if da % ell else 1)
    Nb = eb * (2 if db % ell else 1)
    assert Na == Nb == 210 // (ell if ell in [3,5,7] else 1)
print('A=224 negative control: 5*8!+1=449^2; all odd-ell conductor profiles coincide')


def rank_mod(M, ell):
    M = [[x % ell for x in row] for row in M]
    r = 0
    for j in range(len(M[0])):
        pivot = next((i for i in range(r, len(M)) if M[i][j]), None)
        if pivot is None:
            continue
        M[r], M[pivot] = M[pivot], M[r]
        u = pow(M[r][j], -1, ell)
        M[r] = [x*u % ell for x in M[r]]
        for i in range(len(M)):
            if i != r:
                t = M[i][j]
                M[i] = [(x-t*y) % ell for x,y in zip(M[i],M[r])]
        r += 1
    return r


matrix_checks = 0
for ell in [3,5,7,11,13,17,19]:
    for degree in range(1,ell):
        # Basis X^(d-j)Y^j, translation Y -> Y+X.
        T = [[comb(j,i) if i <= j else 0 for j in range(degree+1)]
             for i in range(degree+1)]
        for scalar in range(1,ell):
            M = [[scalar*T[i][j] - (1 if i == j else 0)
                  for j in range(degree+1)] for i in range(degree+1)]
            assert rank_mod(M,ell) == (degree if scalar == 1 else degree+1)
            matrix_checks += 1
print('symmetric-power/scalar matrix controls:', matrix_checks)


base_change_checks = 0
for ell in [3,5,7,11,13,17,19]:
    for e in range(1,201):
        a = int(e % ell != 0)
        assert Fraction(e-1+a,e) >= Fraction(ell-1,ell)
        assert 2*(e-1)+a >= e
        base_change_checks += 1
print('base-change local integer controls:',base_change_checks)
print('All exact assertions passed. No finite computation proves the asymptotic theorem.')
```

Observed output:

```text
factorial profile rows (n=8..1000, ten residual primes): 9930
all residual choices (n=8..500, primes<=n plus first>n): 26044
prime-band valuation checks: 54523
n retained-primes-for-ell3 bitlength(R3) log(R3)/n [display only]
100 19 103 0.711280147
1000 134 1158 0.801976857
10000 1023 12152 0.842291583
100000 8036 122472 0.848909658
raw-model invariant controls: 256
normalized-model invariant controls: 32
known n m A raw=minimal-discriminant conductor
4 5 2 576 96
5 11 -6 14400 480
7 71 -36 25401600 840
A=224 negative control: 5*8!+1=449^2; all odd-ell conductor profiles coincide
symmetric-power/scalar matrix controls: 880
base-change local integer controls: 1400
All exact assertions passed. No finite computation proves the asymptotic theorem.
```

### 8.2 Independent CM-companion calculation

The second program compares sieve/Legendre valuations with trial primes/direct factorial division for \(4\le n\le200\) and nine residual primes. It verifies the attaining twist using division of \(d^3n!\) directly. For \(4\le n\le20\), it independently exhausts every squarefree twist supported on the relevant primes. The local proof shows that primes outside this support cannot improve the minimum.

Save the block as `pro06_cm_verify.py` and run:

```bash
python3 -I pro06_cm_verify.py
```

```python
from math import factorial, isqrt, prod, gcd

def prime_trial(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

def primes_sieve(n):
    a=[True]*(n+1)
    if n>=0: a[0]=False
    if n>=1: a[1]=False
    for p in range(2,isqrt(n)+1):
        if a[p]:
            for k in range(p*p,n+1,p): a[k]=False
    return [p for p in range(2,n+1) if a[p]]

def legendre(n,p):
    s=0
    while n:
        n//=p; s+=n
    return s

def divide_value(a,p):
    e=0
    while a%p==0:
        a//=p; e+=1
    return e

ell_values=[5,7,11,13,17,19,23,29,31]
checks=0
for n in range(4,201):
    F=factorial(n)
    pa=primes_sieve(n)
    pb=[p for p in range(2,n+1) if prime_trial(p)]
    assert pa==pb
    ea={p:legendre(n,p) for p in pa}
    eb={p:divide_value(F,p) for p in pb}
    assert ea==eb
    d=prod(p for p in pa if p>=5 and ea[p]%6==3)
    for ell in ell_values:
        predicted=prod(p*p for p in pa if p>=5 and p!=ell and ea[p]%3)
        actual=prod(p*p for p in pb if p>=5 and p!=ell and divide_value(d**3*F,p)%6)
        assert predicted==actual
        checks+=1
print('valuation-and-attaining-twist checks:',checks)

minimum_checks=0
for n in range(4,21):
    F=factorial(n)
    ps=[p for p in range(5,n+1) if prime_trial(p)]
    for ell in ell_values:
        predicted=prod(p*p for p in ps if p!=ell and legendre(n,p)%3)
        best=None
        for mask in range(1<<len(ps)):
            d=prod(p for i,p in enumerate(ps) if (mask>>i)&1)
            actual=prod(p*p for p in ps if p!=ell and divide_value(d**3*F,p)%6)
            best=actual if best is None else min(best,actual)
        assert best==predicted
        minimum_checks+=1
print('exhaustive twist-minimum checks:',minimum_checks)
print('n F Brown p>=5 valuations minimum-with-ell=31 d')
for n in [4,5,6,7,8,9,10,15,16,20]:
    F=factorial(n)
    ps=[p for p in range(5,n+1) if prime_trial(p)]
    es=[(p,legendre(n,p)) for p in ps]
    d=prod(p for p,e in es if e%6==3)
    minimum=prod(p*p for p,e in es if p!=31 and e%3)
    b=isqrt(F+1)**2==F+1
    print(n,F,b,es,minimum,d)

# Matrix controls for the claimed inertia characters; not curve computations.
def mm(a,b,l):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%l for i in range(2) for j in range(2))
I=(1,0,0,1)
matrices={1:I,2:(-1,0,0,-1),3:(0,-1,1,-1),6:(0,-1,1,1)}
mat_checks=0
for ell in ell_values:
    for e,raw in matrices.items():
        M=tuple(x%ell for x in raw)
        cur=I
        order=None
        for k in range(1,7):
            cur=mm(cur,M,ell)
            if cur==I: order=k; break
        assert order==e
        det_im=((1-M[0])*(1-M[3])-M[1]*M[2])%ell
        assert (det_im==0)==(e==1)
        mat_checks+=1
print('inertia matrix controls:',mat_checks)
```

Observed output:

```text
valuation-and-attaining-twist checks: 1773
exhaustive twist-minimum checks: 153
n F Brown p>=5 valuations minimum-with-ell=31 d
4 24 True [] 1 1
5 120 True [(5, 1)] 25 1
6 720 False [(5, 1)] 25 1
7 5040 True [(5, 1), (7, 1)] 1225 1
8 40320 False [(5, 1), (7, 1)] 1225 1
9 362880 False [(5, 1), (7, 1)] 1225 1
10 3628800 False [(5, 2), (7, 1)] 1225 1
15 1307674368000 False [(5, 3), (7, 2), (11, 1), (13, 1)] 1002001 5
16 20922789888000 False [(5, 3), (7, 2), (11, 1), (13, 1)] 1002001 5
20 2432902008176640000 False [(5, 4), (7, 2), (11, 1), (13, 1), (17, 1), (19, 1)] 2613444058225 1
inertia matrix controls: 36
```

For example, the known solution \(n=7\) and nonsolutions \(n=8,9\) have identical factorial valuations at every prime at least five: \(e_5=e_7=1\). Their truncated optimum at residual prime 31 is the same integer \(1225\). The positive and negative controls therefore agree precisely where a conductor-only contradiction would need to distinguish them.

### 8.3 Delivery validation and checks not run

Both Python blocks were extracted from the assembled manuscript and executed with Python 3.12.16 using the commands printed above. Both completed successfully, and each captured output matched its manuscript output block byte-for-byte. The extracted source matched the displayed source, both programs parsed successfully, and the final text had balanced code fences and no unresolved placeholders. This delivery replay confirms the reproducibility of the reported finite runs; it is not an additional independent mathematical method.

No numerical field-discriminant computation, enumeration of modular forms, Selmer-group computation, new Brown search frontier, Sage/PARI/Magma conductor computation, repository consistency checker, owner workspace checker, or Lean build/axiom audit was run. The two programs are arithmetic checks of the stated formulas and controls; they do not upgrade the infinite deductions to formalized status. All complete code for the experiments used as evidence in this manuscript is included above.

## 9. Failed routes, hostile review, and the next lemma

### 9.1 Routes tested and why the proposed contradiction stops

1. **Remove every prime in a large factorial band by level lowering.** This fails locally: \(\nu_p=2\) in the upper half, and \(\nu_p=2\) or 4 in the upper third. Odd residual characteristics do not divide these valuations. §4 supplies an actual, properly scoped lowering result, but its target level grows exponentially.
2. **Choose the residual prime depending on n.** Pointwise conductor asymptotics would not settle this. The uniform proof in §3 does; the best logarithmic constant is \(c_3>0\).
3. **Choose another rational isogeny representative or a scalar twist.** Odd torsion is unchanged by the available two-isogenies; scalar characters cannot cancel an order-\(\ell\) unipotent subgroup. These operations do not evade the lower bound.
4. **Use the adjoint or self-tensor to couple local data.** These constructions retain exponent two at each surviving prime. A determinant can erase the inertia, but also discards the factorial information; there is no contradiction from it.
5. **Pass to an extension of bounded degree.** A blanket obstruction is false: the cubic construction in §6 kills all prime-to-three inertia. The corrected invariant is conductor together with field discriminant, with a sharp exponential cost. This is a constructive counterexample to the stronger failed route.
6. **Use the CM companion and quadratic twists.** The exact optimum (0.4) still grows exponentially. Allowing all sextic twists makes the curve fixed but moves the marked point to varying fields of growing discriminant.
7. **Use full odd images or a pure cubic parity obstruction as a new discovery.** Those directions already appear in E3.30 and E7.5–14. The project already records a parity false positive. Their existence does not supply the missing global impossibility here.

### 9.2 Hostile checks and scope of review

A fresh-context AI referee, `/root/hostile_review`, independently read the local and conductor proofs, the E7 argument, and Ribet’s original theorem statement. It reported no fatal gap in the exact conductor, uniform limit, scalar-twist and symmetric-power bounds, base-change cost inequalities, or the weight-two existence statement at five. Its material scope corrections were incorporated: the field-extension result concerns discriminant together with conductor, and the lowering conclusion is modularity at the stated level, without asserting an exact newform level. It also checked the pure-root-field countercontrol including the prime two. Its assembled-manuscript review required the sign-union and residual-prime clarification in §9.3; that correction was incorporated.

A separate local-arithmetic agent independently challenged the conductor proof and the CM-companion proof, including their ranges at two, three, and the residual prime, and reported no gap. The primary author re-read the cited sources and assembled the proofs. This is scoped AI review of written arguments, not independent human peer review, an exhaustive audit of the repository, or formal verification. All proposed infinite deductions retain candidate status. The completed manuscript and extracted code were additionally checked as recorded in §8.

The following substantive failure modes were checked:

| Objection | Resolution or limitation |
|---|---|
| The displayed equation is not minimal at two | The rational change of variables is explicit; known pairs use the separate additive rows |
| E3.20 might cover the three known solutions | It does not; the exact factorial onset of its two-adic hypothesis is eight |
| Local semisimplification could erase inertia | Conductors are computed on actual representations; global irreducibility is separately established for the modular application |
| A varying residual prime invalidates a fixed-prime estimate | The finite-interval proof has an error uniform in the residual prime |
| The residual characteristic was removed without checking | It is absent by definition from the Artin conductor; finite flatness is checked separately for the explicit weight-two application at five |
| Level lowering might land on an elliptic curve | Only modularity at the stated level is claimed; no rational coefficient-field assertion is made |
| Quadratic twists could cancel unipotent inertia | Their scalar characters have order prime to the residual characteristic; §5 proves the obstruction for all scalar characters |
| A bounded-degree extension could remove all ramification | It can; §6 constructs it and records the unavoidable field discriminant |
| The CM table may fail at small or residual primes | Its theorem explicitly omits \(2,3,\ell\) and assumes \(\ell\ge5\) |
| Numerical agreement could prove an infinite theorem | Every infinite conclusion has a written proof; the finite experiments test formulas and boundary cases only |
| A conductor lower bound is itself a global contradiction | It is not. Modular forms of growing level remain an uncontrolled space of alternatives |

### 9.3 Strongest objection left and the next test

The strongest objection is that **a growing conductor is compatible with the existence of a representation**. The principal results eliminate a bounded-level strategy in the specified construction classes; they do not eliminate a strategy that handles growing levels. The curve at \(A=224\) and the CM nonsolution controls demonstrate the information loss concretely.

A precise next lemma to test is the following *target*, not an established result. For \(\ell=5\), start with the characteristic-five systems of Hecke eigenvalues in weight two at \(M_5(n)\). For an auxiliary prime \(q>n\), define the finite trace set
\[
 \mathcal T_{q,n}=
 \left\{-\sum_{x\bmod q}\left(\frac{x(x-a)(x+1)}q\right)\bmod5:
       a\in\mathbb F_q,\ 4a(a+1)\equiv n!\pmod q\right\}
       \subseteq\mathbb F_5.
\]
A Brown solution forces the reduced eigenvalue at every such \(q\) into \(\mathcal T_{q,n}\). At each removed odd prime \(p\ne5\), impose the necessary sign-union version of (2.8): the reduced trace lies in \(\{p+1\}\pmod5\) if \(p\equiv1\pmod4\), and in \(\{p+1,-(p+1)\}\pmod5\) if \(p\equiv3\pmod4\). This allows both possible allocations between \(A\) and \(A+1\) without assuming a global \(A\). If two is removed, its split multiplicative reduction gives trace \(3\pmod5\). At five, removal is governed by finite flatness, and no unramified Frobenius trace condition is imposed. Find an explicit infinite class of \(n\) and a finite, constructible list of auxiliary primes for each \(n\), for which no eigenvalue system at \(M_5(n)\) satisfies all these conditions. To demonstrate a specifically correlated modular obstruction, test cases in which every individual trace set is nonempty: an empty set already gives an ordinary quadratic-nonresidue witness. This criterion is well-defined without assuming a global integer \(A\) exists. Its success uniformly in \(n\), or even for a new infinite class, is unproved here, and the modular-form enumeration was not run.

For the CM route, a distinct next lemma would identify a Kummer or Selmer class attached specifically to the marked point \((1,m)\), prove its required local conditions, and show that no such class lies in a rigorously controlled global group for an infinite class of \(n\). Proving merely positive rank, or the existence of an arbitrary Selmer class, would not force or exclude x-coordinate one. No such vanishing theorem has been obtained in this investigation.

These are research targets. No claimed numerical threshold is extracted from an ineffective theorem, no conditional finiteness result is promoted to classification, and no announced result is used to bridge the remaining gap.

## 10. Sources, inspected passages, and immutable project links

The primary references below were opened and the cited passages inspected. They support standard inputs; the factorial specialization and quantitative deductions above are AI candidate proofs, not claims quoted from those sources.

- **[R]** Kenneth A. Ribet (1990), *From the Taniyama–Shimura conjecture to Fermat's last theorem*, **Annales de la Faculté des Sciences de Toulouse**, series 5, **11**(1), 116–139. DOI [10.5802/afst.698](https://doi.org/10.5802/afst.698). [Author PDF](https://math.berkeley.edu/~ribet/Articles/toulousela.pdf). Propositions 3.3–3.5, author-PDF pp.6–7, and Theorem 5.1, p.12. The local discussion initially assumes residual prime at least five; the extension of the prime-to-residual Tate argument to three is supplied in §2.3 above. Theorem 5.1 itself states characteristic greater than two and explicitly permits removal of the residual prime when finite flat.
- **[DDT]** Henri Darmon, Fred Diamond and Richard Taylor (1995), *Fermat's Last Theorem*, **Current Developments in Mathematics 1995**, 1–154. DOI [10.4310/CDM.1995.V1995.N1.A1](https://doi.org/10.4310/CDM.1995.V1995.N1.A1). [Author PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf), online revision dated 9 September 2007. Proposition 1.5 (Tate uniformization), Propositions 2.11–2.13, especially 2.12(c),(d), printed pp.57–58 of that PDF, for ramification and finite flatness. This is an authored exposition of the underlying theorems, not a claim that PRO-06 verified their proofs formally.
- **[C]** John E. Cremona (1997), *Algorithms for Modular Elliptic Curves*, second edition, Cambridge University Press. [Author's Chapter III](https://johncremona.github.io/book/fulltext/chapter3.pdf), §3.1 invariant formulas and §3.2, printed pp.66–68, Tate algorithm. The small-dyadic calculations in §2.2 are explicit applications, not a software output.
- **[CL]** Garen Chiloyan and Álvaro Lozano-Robledo (2021), *A classification of isogeny-torsion graphs of Q-isogeny classes of elliptic curves*, **Transactions of the London Mathematical Society**, DOI [10.1112/tlm3.12024](https://doi.org/10.1112/tlm3.12024), [arXiv:2001.05616v3](https://arxiv.org/abs/2001.05616). Theorem 4.6, printed p.8, gives the rational cyclic-degree classification used in §4.1. The original classification papers are cited there; they were not separately verified in this session.
- **[Debry]** Christophe Debry (2014), *Beyond two criteria for supersingularity: coefficients of division polynomials*, **Journal de Théorie des Nombres de Bordeaux 26**(3), 595–605. [Primary PDF](https://www.numdam.org/item/JTNB_2014__26_3_595_0.pdf), §1, p.597. The generic three-division polynomial and torsion interpretation are the input; the integral rational-root exclusion is reconstructed explicitly.
- **[W]** Andrew Wiles (1995), *Modular elliptic curves and Fermat's Last Theorem*, **Annals of Mathematics 141**(3), 443–551. DOI [10.2307/2118559](https://doi.org/10.2307/2118559). [Publisher record](https://annals.math.princeton.edu/1995/141-3/p01), [primary article copy](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf). Theorem 0.4: semistable elliptic curves over \(\mathbb Q\) are modular. No general conjectural automorphy assertion is used.
- **[PNT]** Atle Selberg (1949), *An elementary proof of the prime-number theorem*, **Annals of Mathematics 50**(2), 305–313. DOI [10.2307/1969455](https://doi.org/10.2307/1969455). [Primary article copy](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf), §1, equation (1.1), explicitly states \(\vartheta(x)/x\to1\). This is the only analytic input to (0.2); no error term or numerical onset is borrowed from it.
- **[S]** Andrew V. Sutherland (2021), MIT 18.785 Lecture 12, *The different and the discriminant*, 20 October 2021. [Author PDF](https://math.mit.edu/classes/18.785/2021fa/LectureNotes12.pdf), Theorem 12.17, p.6, and Theorem 12.27, p.10. These authored notes state the norm-of-different formula and \(\delta\ge e-1\), with equality in the tame case, used in §§6–7.
- **[BD]** Jerzy Browkin and Daniel Davies (2009), *Refined Kodaira classes and conductors of twisted elliptic curves*, **Dissertationes Mathematicae 463**, 1–45. DOI [10.4064/dm463-0-1](https://doi.org/10.4064/dm463-0-1). [Publisher PDF](https://impan.pl/shop/en/publication/transaction/download/product/88139), §6.1, p.29, and §6.6, pp.34–35, for quadratic/sextic twists and the table for \(p>3\). The residual-inertia proof in §7.1 is included explicitly.
- **[DB]** LMFDB, elliptic-curve data inspected 12 December 2026: [96.a3](https://www.lmfdb.org/EllipticCurve/Q/96/a/3), [conductor 480 listing](https://www.lmfdb.org/EllipticCurve/Q/480/) row 480.g3, and [conductor 840 listing](https://www.lmfdb.org/EllipticCurve/Q/840/) row 840.j4. The listing rows include the matching minimal coefficient vectors and discriminants. The individual 480.g3 and 840.j4 pages were inaccessible during the local auditor's lookup; the complete conductor listing pages were inspected instead. This is an external database comparison, not a local rerun of its algorithms.

All repository references in §1 are to the same immutable base:

- [AGENTS.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/AGENTS.md), [README.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/README.md), [ai/DIGEST.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/DIGEST.md), [ai/P.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/P.md), [INDEX.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/INDEX.md), [claims.sql](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql).
- [E-factorial-conductors.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-factorial-conductors.md), [E-frey-two-isogeny-optimality.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-frey-two-isogeny-optimality.md), [ai/E3.20.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/E3.20.md).
- [E-frey-odd-isogenies.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-frey-odd-isogenies.md), [E-frey-isogeny-towers.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-frey-isogeny-towers.md), [E-frey-odd-neutrality.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-frey-odd-neutrality.md).
- [E7-pure-cubic-sclass.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E7-pure-cubic-sclass.md), [E7-quartic-resolvent.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E7-quartic-resolvent.md).

**Checkpoint handoff:** the original standalone manuscript has been recovered byte-for-byte (SHA-256 `9eb4d38a40969712c5334e9dd2cb4a7a9f7d2aecc97f53dad45cbbc9051029f5`). The owner authorized publishing this progress on `research/pro-06-automorphic`, continuing the research, and opening a pull request after the final push. Shell Git authentication was unavailable; the connected GitHub integration confirmed write access, the pinned live main tip and the absence of the requested branch and report path. This checkpoint preserves the mathematical results; verified publication details and continuation results will be recorded in the next revision. The remaining mathematical gap is stated in §9.3.
