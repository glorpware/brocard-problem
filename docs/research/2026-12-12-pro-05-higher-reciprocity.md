# PRO-05 — Higher reciprocity after the quadratic baseline

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> The final download resolves the checkpoint’s question about membership in four times the narrow class group.

## Main result, status, and consequence for Brocard

**An unconditional order-eight class-field obstruction rejects a candidate squareclass that passes the complete quadratic baseline.** It does not classify the solutions of `n!+1=m²` and does not prove unconditional finiteness. All new deductions here are **AI-generated candidates pending independent mathematical review**. Exact finite checks were run by independent methods, but no new statement is formally verified and no priority claim is made.

The strongest statement concerns

$$
n=40,\qquad A=805,\qquad B=4756609,\qquad
 D=AB=\operatorname{sf}(40!)=3829070245,
$$

$$
\mathcal O=\mathbb Z[\sqrt D],\qquad C=\mathrm{Cl}^{+}(\mathcal O),
 \qquad \mathfrak b=(B,\sqrt D).
$$

This pair passes the baseline `Q(40;A,B)` defined in Section 1, including the factorial valuations at `2`, every support-prime placement, real signs, and independent local unit conditions outside the support. Nevertheless,

$$
\boxed{0\ne[\mathfrak b]\in4C\setminus8C.}
$$

Thus **every class character of order dividing four misses the obstruction, while an exact order-eight character detects it**. Section 3 constructs an explicit normalized quartic class field and a genus twist yielding a character `ψ′` that is trivial on all two-torsion. The family of characters `λ` satisfying `λ²=ψ′` in the specified class-field setting is nonempty. Every member has order eight and takes the computed value `λ([b])=−1`. Its common restriction to `2C` is evaluated through a choice-independent half-ideal pairing. No octic defining polynomial is needed for this value; no particular polynomial has been constructed.

A positive integral solution of `Bv²−Au²=1` would make `b` narrow principal, contradicting this value. This supplies a small-certificate exclusion without reconstructing the factorial factors and independently of the large Pell witness retained as a separate check. The two-primary class-group structure is also determined:

$$
C[2^\infty]\simeq\mathbb Z/8\mathbb Z\times(\mathbb Z/2\mathbb Z)^6.
$$

Three complementary results delimit what this changes:

1. **The entire quadratic class-character family adds nothing to the rational Hilbert baseline.** For every coprime positive squarefree `A,B` with `AB>1`, `Q₀(A,B)` is equivalent to `[b]∈2Cl⁺(Z[√AB])`. This includes the conductor-two issue. The higher obstruction therefore retains information that all quadratic class characters lose.

2. **Limited factorial placement data gives a separate elementary quartic obstruction.** At `n=22`, `(A,B)=(4199,42)` passes the complete baseline with two possible placements. The quartic rows at `13` and `17` require opposite placements of the single free block `11²`. Yet `42·10²−4199·1²=1`. This rejects a factorial candidate that remains integrally soluble as a conic. It is an elementary character refinement, not a new reciprocity law.

3. **Several natural absolute-Galois tests cannot separate baseline survivors.** The first dihedral lift exists even without new finite ramification outside `2AB`; alternating triple Massey products admit a vanishing defining system; every higher Massey product over `Q` already known to be defined contains zero. Universal vanishing of every defining system is false. Universal vanishing of auxiliary Rédei symbols is also false: at the genuine solution `n=4`, `[-2,3,73]=1` and `[-2,3,97]=0` in additive notation.

The `n=40` pair is also rejected by the elementary quartic factorial-placement screen and by its forced factor ordering; the new class-field result is not claimed to surpass those stronger screens on this example. Its gain is a precise integral obstruction, of minimal order eight, beyond the specified quadratic baseline and all class characters of order at most four. The finite examples lie inside existing search ranges and extend no numerical Brocard bound. Neither ordinary `abc`, GRH, nor an announced result is used. No numerical threshold is inferred from an ineffective theorem.

## 1. Definitions and an exact quadratic baseline

Throughout, `sf(r)` denotes the positive squarefree part of a positive integer `r`. Fix `n≥4` and write

$$
F=n!,\qquad N=F/4=\prod_{p\le n}p^{e_p},
\qquad D=\operatorname{sf}(F)=\operatorname{sf}(N),
\qquad T=\sqrt{N/D}.
$$

Here `e₂=v₂(n!)−2`, and `e_p=v_p(n!)` for odd `p`. All these exponents are positive. Also `D>1`: a prime in `(n/2,n]`, supplied by Bertrand's theorem, has factorial valuation one.

At a Brown index, `m` is odd and

$$
a=(m-1)/2,\quad b=a+1,\quad ab=N,
\quad a=Au^2,\quad b=Bv^2,
\quad Bv^2-Au^2=1. \tag{1}
$$

The integers `A,B` are coprime, positive, and squarefree, and `AB=D`. Since consecutive integers are coprime, every complete block `p^{e_p}` goes to exactly one side. Define a placement bit `x_p=0` for the lower side and `x_p=1` for the upper side. Then

$$
A=\prod_{e_p\text{ odd}}p^{1-x_p},\qquad
 B=\prod_{e_p\text{ odd}}p^{x_p}, \tag{2}
$$

$$
u=\prod_p p^{(1-x_p)\lfloor e_p/2\rfloor},\qquad
 v=\prod_p p^{x_p\lfloor e_p/2\rfloor},\qquad uv=T. \tag{3}
$$

Equations (3) describe a global factorial allocation. The screening algorithm below retains only the information it needs from them.

### 1.1 The rational conic baseline `Q₀(A,B)`

Define `Q₀(A,B)` by

$$
(-A,B) _ w=1\qquad\text{at every place }w\text{ of }\mathbb Q, \tag{4}
$$

where the Hilbert symbol is `+1` precisely when the associated quaternion algebra splits, equivalently when `X²+AY²−BZ²=0` has a nonzero local point. Hasse–Minkowski makes (4) equivalent to rational solubility of this conic; see [R1, Theorem 2.7.1 and Definition 2.7.2, pp. 35–36]. In this setting a nonzero rational point has `X≠0`, because `A/B` is not a rational square. Normalizing `X=1` gives (1) with rational `u,v`; the trivial point when `B=1` can be replaced by a nonzero rational point using the usual parametrization.

For odd primes dividing `AB`, (4) reads

$$
\left(\frac Bp\right)=1\ (p\mid A),
\qquad
\left(\frac{-A}p\right)=1\ (p\mid B). \tag{5}
$$

At an odd prime not dividing `AB`, both entries are units and the Hilbert symbol is automatically `+1`. At infinity it is `+1` because `B>0`. The condition at `2` is included in (4), but in this positive-coefficient setting it is already forced by all the odd-prime conditions (5), through the Hilbert product formula [R5, V.5.4]. This redundancy for the rational conic does not remove the stronger factorial valuation conditions at `2` given below.

This rational baseline omits the factorial valuations at primes whose exponent is even. The next baseline includes them.

### 1.2 The factorial placement baseline `Q(n;A,B)`

**Definition.** A candidate pair passes `Q(n;A,B)` if at least one choice of the even-exponent placement bits, together with the odd-exponent placements forced by (2), satisfies all conditions in the following table. No exact products `a,b,u,v` need to be formed.

| Place or block | Lower placement `x_p=0` | Upper placement `x_p=1` |
|---|---|---|
| Odd `p≤n` | `B` is a nonzero square modulo `p` | `−A` is a nonzero square modulo `p` |
| `p=2`, `e₂=1` | `B−1−A≡0 (mod 8)` | `B−A−1≡0 (mod 8)` |
| `p=2`, `e₂=2` | `B≡5 (mod 8)` | `A≡3 (mod 8)` |
| `p=2`, `e₂≥3` | `B≡1 (mod 8)` | `A≡7 (mod 8)` |
| Infinity | Positive real `u,v` exist | Positive real `u,v` exist |

For an even exponent at an odd `p∤AB`, at least one of the two Legendre symbols must therefore be `+1`. If exactly one is `+1`, the block is forced to that side; if both are `+1`, both placements remain. This is the required split condition away from `AB`: a possible assignment cannot place the block on a side whose opposite quadratic coefficient is a nonresidue.

**PRO-05-L1 — Exact local scope of the baseline.** The above conditions are necessary and sufficient for the following precisely local problem: for every prime `p`, independently choose a solution of (1) in `Z_p` with the valuations prescribed by the same placement vector, and require `u,v` to be units at every `p>n`; at the real place require them to be positive. In particular, `Q` implies `Q₀`. This statement does **not** require `uv=T` as an equality in every `Q_p`.

**Proof.** At an odd prime whose block is lower, choose `u` with the required valuation. Then `1+Au²` is a unit congruent to `1` modulo `p`. A `p`-adic square root of `(1+Au²)/B` exists exactly when `B` is a nonzero square modulo `p`, by simple-root lifting. It has valuation zero. For an upper block, choose `v` with its prescribed valuation and solve `u²=(Bv²−1)/A`; the condition is that `−A` be a nonzero square. This also handles the even-exponent blocks, because their chosen variable is divisible by `p` despite `p∤AB`.

At `2`, every odd square is `1 mod 8`, and every odd `2`-adic unit congruent to `1 mod 8` is a square. If the even factor has valuation one, its squarefree coefficient is even and its square variable is odd, giving the first dyadic row. Valuation two gives an even factor congruent to `4 mod 8`, giving the second row. At valuation at least three, the even factor is `0 mod 8`, giving the third row. Conversely, choose the variable on the even side with its required valuation; the table makes the expression for the odd square congruent to `1 mod 8`, so it lifts. Thus these are full `2`-adic conditions, not just necessary mod-8 heuristics.

For an odd prime `p>n`, both coefficients are units. Write `χ_p` for the Legendre character. The number of affine solutions of (1) over `F_p` is `p−χ_p(AB)`: this follows from `Σ_t χ_p(t²−c)=−1` for `c≠0`, which in turn counts `(t−s)(t+s)=c`. Removing the disjoint coordinate axes leaves

$$
N_p^{\times}=p-2-\chi_p(AB)-\chi_p(B)-\chi_p(-A). \tag{6}
$$

For `p≥7`, this is at least `p−5>0`. Every such unit point is nonsingular and lifts. The only possible omitted case is `n=4,p=5`. The four partitions of `D=6` reduce, by the dyadic row, to `(A,B)=(2,3)`, and `u=v=1` works modulo `5`. Finally, positive real points exist by choosing any sufficiently large positive `u` and setting `v=sqrt((1+Au²)/B)`. This proves the equivalence. ∎

The distinction in the last sentence of L1 is substantive. Independent local solutions are allowed to have unrelated unit parts. A **single global positive rational pair** with all the prescribed valuations would already be the integer pair in (3), by unique factorization. Requiring the exact equality `uv=T` locally from the outset is a stronger baseline and may subsume the quartic refinement. All gain claims in this manuscript are relative to the explicit baseline `Q` just defined.

### 1.3 Norm identities and the quadratic symbols already forced

From (1), the element `1+u√(−A)` has norm `Bv²`. Hence the global quaternion class `(-A,B)` is zero. Bilinearity and `(r,−r)=0` give

$$
(-A,D)=(-A,AB)=0,\qquad (B,D)=(B,AB)=0. \tag{7}
$$

Thus asking again whether `n!` is a rational norm from `Q(√(−A))` or `Q(√B)` cannot add to (4). The integral norm witnesses in repository N4.69 supply more concrete identities, but do not by themselves prove principality for an arbitrary candidate split. When `B=1`, its Kummer class is zero and there is no nontrivial real quadratic field `Q(√B)`. This case must be retained.

The required controls are

| `n` | `A` | `B` | `u` | `v` | `a,b` |
|---:|---:|---:|---:|---:|---|
| 4 | 2 | 3 | 1 | 1 | `2,3` |
| 5 | 5 | 6 | 1 | 1 | `5,6` |
| 7 | 35 | 1 | 1 | 6 | `35,36` |

Each passes `Q` and every necessary condition proved below.

## 2. A quartic system using only limited placement data

For a prime `p≡1 mod 4` and a nonzero quadratic residue `c mod p`, define the real quartic symbol

$$
Q_p(c)=\left(\frac cp\right) _ 4=c^{(p-1)/4}\pmod p\in\lbrace+1,-1\rbrace. \tag{8}
$$

It is `+1` when `c` is a fourth power. No symbol in this section is evaluated unless the quadratic baseline has made it defined.

**PRO-05-L2 — Quartic placement restriction.** Let a Brown split have the data (1)–(3). For every `p≡1 mod 4` dividing `A` or `B`, respectively,

$$
Q_p(B)=\chi_p(v)\quad(p\mid A),
\qquad
Q_p(-A)=\chi_p(u)\quad(p\mid B). \tag{9}
$$

For a fixed candidate `(A,B)` passing `Q`, all equations (9) form an affine linear system over `F₂` in the remaining placement bits. Among the even-exponent blocks, only those with `e_q≡2 mod 4` can occur in the system. If it is inconsistent, that pair cannot occur in a Brown split.

**Proof.** If `p|A`, (1) gives `Bv²≡1 mod p`; in particular `p∤v`. Raising to `(p−1)/4` gives `Q_p(B)χ_p(v)=1`, which is the first identity. If `p|B`, the same argument applied to `−Au²≡1` gives the second.

Put `h_q=floor(e_q/2) mod 2`, and for `q≠p` put `ℓ_p(q)=(1−χ_p(q))/2∈F₂`. The character exponents are

$$
\chi_p(v)=(-1)^{\sum_{q\ne p}h_q\ell_p(q)x_q}\quad(p\mid A),\qquad
\chi_p(u)=(-1)^{\sum_{q\ne p}h_q\ell_p(q)(1-x_q)}\quad(p\mid B). \tag{10}
$$

The odd-exponent locations are fixed by `(A,B)`, and the baseline may force additional locations. Substitution leaves affine equations in the free even-exponent bits. A block with even `e_q` contributes only when `h_q=1`, equivalently `e_q≡2 mod 4`. This proves the statement. ∎

The algorithm is: compute the factorial valuations; choose the proposed squareclasses; enforce `Q`; form the selected rows (9); and solve by binary Gaussian elimination. The algorithm is **existential over the allowed remaining bits**: rejection means that no assignment satisfies the system. An arbitrary choice of a bit followed by failure would not suffice.

For a given pair, the number of row and column entries is at most quadratic in `π(n)`, and ordinary binary elimination is polynomial in that dimension. The coefficients use modular arithmetic and exponents modulo `4`. This avoids enumeration of all remaining allocations and avoids constructing their large products. There is no claim that scanning every squareclass is polynomial, or that this is faster than a direct integer square-root test of `n!+1`.

Only rows at `p|D`, `p≡1 mod 4`, are included in this theorem and the reported experiment. Additional order-four tests at even-valuation primes are not silently included.

### 2.1 PRO-05-L3 — The explicit contradiction at `n=22`

Here

$$
N=22!/4=2^{17}3^9 5^4 7^3 11^2\cdot13\cdot17\cdot19,
\quad A=13\cdot17\cdot19=4199,
\quad B=2\cdot3\cdot7=42.
$$

The baseline is completely explicit:

| Prime | Exponent in `N` | Allowed side | Check |
|---:|---:|---|---|
| 2 | 17 | Upper | `A≡7 mod 8` |
| 3 | 9 | Upper | `−A≡1 mod 3` |
| 5 | 4 | Upper | `B≡2` is a nonresidue, `−A≡1` is a residue |
| 7 | 3 | Upper | `−A≡1 mod 7` |
| 11 | 2 | Either | `B≡9` and `−A≡3` are residues |
| 13 | 1 | Lower | `B≡3≡4² mod 13` |
| 17 | 1 | Lower | `B≡8≡5² mod 17` |
| 19 | 1 | Lower | `B≡4≡2² mod 19` |

Let `t=1` mean that `11²` is upper. The squareclass of `v` is then `7·11^t`. In particular, at both `p=13` and `p=17`,

$$
\chi_p(v)=\chi_p(7)\chi_p(11)^t=-(-1)^t. \tag{11}
$$

But

$$
Q_{13}(42)=3^3\bmod13=+1,
\qquad Q_{17}(42)=8^4\bmod17=-1. \tag{12}
$$

Equations (9)–(12) give `t=1` and `t=0`. Their sum over `F₂` is the certificate `0=1`. This rejects the proposed squareclasses without selecting the final block placement and without computing the exact factors.

Two hostile controls prevent weaker interpretations. First, reconstructing the two possible allocations **only for verification** gives

$$
(a,b)=(508079,553063956480000)
\quad\text{or}\quad
(4199,66920738734080000).
$$

Both satisfy `b>a`; a reversed orientation is not the reason for the exclusion. Second, `u=1,v=10` satisfies (1). Thus no condition on `(A,B)` alone that holds for every integral point of the conic can reject this pair. The extra information in L2 is exactly the factorial exponent pattern and the shared placement bit.

### 2.2 Representative sensitivity and a precise limitation

The quartic symbol alone is not a function of a rational squareclass. If `p∤r`, replacing `B` by `Br²` multiplies `Q_p(B)` by `χ_p(r)`. Under the simultaneous coordinate change `v↦v/r`, the right side of (9) acquires the same factor. The coupled equation is invariant, provided the transformation is a `p`-adic unit change. Nonunit transformations require the valuations to be recomputed. The implemented test fixes canonical positive squarefree `A,B`, so it has no arbitrary representative choice, auxiliary prime, or norm witness.

**PRO-05-L4 — The selected character screen cannot classify Brown indices by itself.** For every `n≥8`, the pair `(D,1)` with every block placed lower passes `Q` and all selected quartic rows. Indeed, `e₂≥3`, the dyadic condition is `B≡1 mod 8`, and the odd and quartic rows all read `1=1`. This allocation has `b=1<a`; an exact ordering test removes it, but ordering is not part of this local character screen. The statement is a proved limitation of the specified screen, not a limitation of all possible higher-order methods. At `n=7`, some upper blocks are essential to realize the true pair `(35,1)`.

## 3. An integral obstruction beyond all quadratic class characters

The preceding test needs factorial placement information. A different route retains integrality of a norm witness instead.

### 3.1 PRO-05-L5 — The correct narrow ideal criterion

Let `D>1` be squarefree and `AB=D` with `A,B` coprime positive squarefree integers. Work in the **specified order**

$$
\mathcal O=\mathbb Z[\sqrt D],\qquad
\mathfrak b=(B,\sqrt D).
$$

Then

$$
Bv^2-Au^2=1\text{ for some }u,v\in\mathbb Z_{>0}
\quad\Longleftrightarrow\quad
[\mathfrak b]=0\text{ in }\mathrm{Cl}^{+}(\mathcal O). \tag{13}
$$

Here `Cl⁺` is the group of proper invertible fractional ideals modulo principal ideals generated by totally positive elements. Additive notation is used for classes.

**Proof.** The index of `b` in `O` is `B`. Its square is generated by `B²,B√D,D`; Bezout for `A,B` shows that it equals `B O`. Hence `b` is invertible, has norm `B`, and its class has order at most two.

A solution gives `β=Bv+u√D∈b` with

$$
N_{K/\mathbb Q}(\beta)=B^2v^2-Du^2=B,
\qquad K=\mathbb Q(\sqrt D).
$$

Both embeddings are positive, since `Bv>u√D`. The containment `(β)⊂b` and equal index give equality, proving narrow principality. Conversely, a totally positive generator `β=x+y√D` of `b` has `B|x` and norm `B`. Put `v=x/B` and `u=|y|`. If `y=0`, necessarily `B=1`; multiplying by a sufficiently large totally positive Pell unit gives nonzero `y`. Conjugation or multiplication by a unit can ensure positive coordinates. This proves (13). ∎

The order matters: write `f=[O_K:O]` for its conductor parameter. It equals `2` if `D≡1 mod 4`, and `1` otherwise. Passing to the maximal order without tracking this change can turn an integral problem into a different one. Narrow, rather than ordinary, principality also matters; for example, `A=1` includes the negative Pell problem.

In class-field language, (13) is an identity test for the Artin class of `b` in the narrow ring class field. For ideals prime to the conductor, the reciprocity pairing is

$$
\mathrm{Cl}^{+}(\mathcal O)\times
\operatorname{Hom}(\mathrm{Cl}^{+}(\mathcal O),\mathbb C^\times)
\longrightarrow\mathbb C^\times,
\quad(c,\chi)\longmapsto\chi(c). \tag{14}
$$

The finite conductor divides `f O_K`, with the real places included for the narrow condition; a minimal conductor is not asserted. This is the usual global Artin reciprocity/existence construction applied to the congruence subgroup of the order [R5, Chapter V, §§3 and 5]. A solution forces `χ([b])=1` for **every** such character. Rejection needs **one** character with a nontrivial value. The ideal class itself, not a freely chosen norm witness, is the input.

### 3.2 PRO-05-L6 — At most one nontrivial upper squareclass is integrally soluble

For fixed squarefree `D>1`, there is at most one pair `(A,B)` with `AB=D` and `B>1` for which (1) has positive integral solutions. The pair `(D,1)` always has positive integral solutions. More explicitly, define

$$
H=\lbrace x+y\sqrt D\in\mathbb Z[\sqrt D]:
x^2-Dy^2=1,\ x\text{ odd},\ y\text{ even},\ x+y\sqrt D>0\rbrace.
$$

The conjugate of each element of `H` is its positive inverse. Let `ε=x₀+y₀√D>1` generate this infinite cyclic group and put

$$
A_0=\operatorname{sf}((x_0-1)/2),\qquad
B_0=\operatorname{sf}((x_0+1)/2).
$$

The integrally soluble pairs are exactly the distinct pairs in

$$
\lbrace(D,1),(A_0,B_0)\rbrace. \tag{15}
$$

**Proof.** Pell's equation supplies a nontrivial positive norm-one unit; squaring it puts it in `H`. This subgroup is cyclic by the elementary discreteness argument: a bounded interval for a positive unit and its inverse bounds the integer coordinates, so a least element `ε>1` exists, and division by a power of `ε` leaves no element strictly between `1` and `ε`.

The two consecutive integers `(x₀−1)/2` and `(x₀+1)/2` have product `D(y₀/2)²`, so their squarefree parts are coprime and multiply to `D`. Any solution of (1) gives

$$
\eta=Bv^2+Au^2+2uv\sqrt D\in H,
\quad\eta=\varepsilon^k\quad(k\ge1).
$$

For `k=2r`, the doubling identity gives `(x_k+1)/2=x_r²` and `(x_k−1)/2=Dy_r²`; hence `(A,B)=(D,1)`.

For odd `k`, choose positive integers `u₀,v₀` with `(x₀−1)/2=A₀u₀²`, `(x₀+1)/2=B₀v₀²`. Set

$$
\lambda=v_0\sqrt{B_0}+u_0\sqrt{A_0},\qquad
\lambda^{-1}=v_0\sqrt{B_0}-u_0\sqrt{A_0};
\quad\lambda^2=\varepsilon.
$$

The binomial expansion of `(λ^k+λ^(−k))/2` is an integer multiple of `√B₀`; that of `(λ^k−λ^(−k))/2` is an integer multiple of `√A₀`. Squaring gives `(x_k+1)/2` and `(x_k−1)/2`, respectively. Thus their squareclasses remain `B₀,A₀`. The powers `ε` and `ε²` realize the listed pairs. ∎

In particular, **any exhibited integral solution with upper class `B₁>1` identifies the unique nontrivial pair**. One need not prove that its associated unit is fundamental. The two pairs in (15) may coincide. One must not assert that `B=1` is equivalent to an even exponent relative to this particular subgroup generator: if `B₀=1`, odd powers also have trivial upper class. This distinction accommodates `n=7`.

This is classical Pell descent, closely related to Dirichlet's result presented in [R2, Theorem 3.3, pp. 6–7]. The explicit subgroup prevents parity and order conventions from being suppressed.

### 3.3 PRO-05-L7 — The `n=40` exclusion certificate

Take

$$
A=805=5\cdot7\cdot23,\qquad
B=4756609=11\cdot13\cdot29\cdot31\cdot37.
$$

Their product is `D=3829070245=sf(40!)`. A baseline-admissible placement is

| Lower blocks | Upper blocks |
|---|---|
| `2³⁶, 3¹⁸, 5⁹, 7⁵, 17², 19², 23` | `11³, 13³, 29, 31, 37` |

Every relevant odd Legendre symbol is `+1`, and the dyadic condition is `B≡1 mod 8`. The complete local data are printed in Experiment C. All placements happen to be forced for this pair.

A different nontrivial pair with the same `D` has the following exact integral point:

$$
\begin{aligned}
A_1&=509795,& B_1&=7511,\\
u_1&=59429332046972077566819731,\\
v_1&=489609407511731041655494194.
\end{aligned}
$$

Direct integer multiplication gives

$$
A_1B_1=D,\qquad B_1v_1^2-A_1u_1^2=1. \tag{16}
$$

Because `B₁>1`, L6 says that the only integrally soluble pairs are `(D,1)` and `(509795,7511)`. Our candidate is neither. Therefore it has no positive integral point, and L5 gives `[b]≠0`. This is a finite **certificate for a theorem excluding all integral points of this fixed conic**, not a bounded search for `u,v`.

Continued fractions and an independent Chakravala recurrence produced exactly the same unit used for (16). Their agreement is recorded in Experiment C. Neither minimality nor a regulator bound is needed in the proof of the exclusion.

### 3.4 PRO-05-L8 — Quadratic class characters all miss this obstruction

For the same `A,B,D`, the identity

$$
B-A\cdot32^2=1983^2,\qquad 1983=3\cdot661 \tag{17}
$$

gives the totally positive norm witness

$$
\alpha=\frac{B+32\sqrt D}{1983},\qquad N\alpha=B.
$$

Since `D≡1 mod 4`, the order has conductor `2`. The denominator is odd, the irrational coefficient is even, and the norm is odd; thus `α` is a unit of `O⊗Z₂`. This verifies the conductor condition directly.

Define the split ideals

$$
I=(3,\sqrt D-1)(661,\sqrt D-19).
$$

The two displayed roots are legitimate, and the numerator selects precisely these primes:

| Rational prime | Root of `D` | `B+32r mod p` | `B−32r mod p` |
|---:|---:|---:|---:|
| 3 | 1 | 0 | 2 |
| 661 | 19 | 0 | 106 |

The numerator norm is

$$
B^2-1024D=B\cdot1983^2=18704361248001.
$$

At each displayed split prime the numerator therefore has valuation two at the selected prime and zero at its conjugate. At each ramified prime over `p|B`, it has valuation one. The norm accounts for all other primes, and the conductor has already been checked. Hence

$$
(\alpha)=\mathfrak b\thinspace I/\overline I.
$$

Because `I overline(I)=(1983)` with a positive rational generator, narrow ideal classes satisfy

$$
[\mathfrak b]=-2[I]. \tag{18}
$$

Together with L5 and L7, this proves

$$
0\ne[\mathfrak b]\in2C\cap C[2],\qquad C=\mathrm{Cl}^{+}(\mathcal O). \tag{19}
$$

Every homomorphism `C→{±1}` is trivial on `2C`. Finite abelian characters separate points, so some character of the `2`-primary part takes value `−1` on `[b]`; it must have order at least `4`. This was the initial higher-character conclusion. The continuation in L13–L17 sharpens it: order four does not suffice, the minimal detecting order is eight, and a normalized higher Artin pairing is explicitly evaluated.

The fixed class `[b]` is independent of the rational norm witness and the auxiliary split ideals. These choices certify (18); they do not define the obstruction. Changes to rational squareclass representatives must also transport the integral lattice/order, or they change the integral problem. The argument through (19) is strictly stronger than quadratic class characters but does not itself evaluate a Rédei symbol. The following continuation supplies that normalization and a higher pairing. The related maximal-order descent is discussed in [R3, §6, especially Theorem 6.4]; that paper's `X²−ΔY²=4` conventions are not substituted for the order used here.

The distinction from Section 2 is useful: the `n=22` pair passes even (13), by `u=1,v=10`, yet fails the factorial placement sieve. Conversely, L7 excludes the `n=40` pair even without any factorial exponent restriction. No general comparison of the computational costs is claimed.

### 3.5 PRO-05-L13 — The entire quadratic class-character family factors through `Q₀`

For every coprime positive squarefree pair `A,B` with `D=AB>1`, let `O=Z[√D]`, `C=Cl⁺(O)`, and `b=(B,√D)`. Then

$$
Q_0(A,B)
 \iff B\in N_{\mathbb Q(\sqrt D)/\mathbb Q}(\mathbb Q(\sqrt D)^\times)
 \iff [\mathfrak b]\in2C
 \iff \chi([\mathfrak b])=1\quad\text{for every }\chi:C\longrightarrow\lbrace\pm1\rbrace.
$$

This specifies a complete family of tests that adds no obstruction after the rational Hilbert baseline. It is a principal-genus criterion, with the conductor of the particular order included; compare the maximal-order treatment in [R3, §6.3, Theorem 6.4].

**Proof.** The rational equation gives `α=Bv+u√D` with norm `B`, and this construction reverses by dividing the rational coefficient by `B`. Hasse–Minkowski supplies the first equivalence. The last equivalence is finite abelian duality on `C/2C`.

Suppose a rational norm witness exists. When `D≡1 mod 4`, the order has conductor `2` and `B` is odd. There is a norm-`B` unit `x+y√D` in `O⊗Z₂`: if `B≡1 mod 4`, choose `y∈{0,2}` so that `B+Dy²≡1 mod 8` and take its odd square root `x`; if `B≡3 mod 4`, choose `x∈{0,2}` so that `(x²−B)/D≡1 mod 8` and take its odd square root `y`. In either case exactly one choice works, because the two residues differ by four. The conjugate divided by the odd norm is an inverse in the same local order.

Starting from any rational norm witness `α₀`, the parametrization

$$
\alpha(t)=\alpha_0\frac{1+t\sqrt D}{1-t\sqrt D},\qquad t\in\mathbb Q,
$$

covers the norm conic except one point. Density of `Q` in `Q₂` therefore supplies a rational witness in the open set of these conductor units. There are infinitely many local points in that open set, so the omitted point is harmless. Change the sign if necessary to make the witness totally positive. When `D≡2,3 mod 4`, the order is maximal and the conductor-unit adjustment is unnecessary.

Factor its invertible fractional principal ideal away from the conductor. The valuation at the ramified prime over `p|B` is one; at other ramified primes and inert primes it is zero; at a split pair the two valuations are opposite. Thus

$$
(\alpha)=\mathfrak b I/\overline I
$$

for an integral ideal `I` prime to the conductor. Since `I overline(I)=(NI)` with positive rational generator, `[b]=−2[I]`. Conversely, if `[b]=−2[I]`, choose a totally positive generator `γ` of `b I²`. Its norm is `B(NI)²`, and `γ/NI` is a rational norm-`B` witness. The same proof applies to a general invertible integral ideal prime to the conductor, with its positive ideal norm replacing `B`. ∎

### 3.6 PRO-05-L14 — Passing to the maximal order preserves the relevant powers of two

For the remainder of this section fix the `n=40` data. Write

$$
K=\mathbb Q(\sqrt D),\quad
 \mathcal O_K=\mathbb Z[(1+\sqrt D)/2],\quad
 C_K=\mathrm{Cl}^{+}(\mathcal O_K),\quad
 C=\mathrm{Cl}^{+}(\mathbb Z[\sqrt D]).
$$

Extension of ideals gives a surjection `C→C_K` with kernel killed by three. Consequently it induces an isomorphism on the two-primary parts and preserves membership in `2ʳC` for every `r≥1`.

**Proof.** Every maximal-order ideal class has an ideal representative prime to the conductor, whose contraction extends back to that ideal. If such a contracted ideal becomes `(α)` with `α` totally positive, then `α` is a unit at the prime above `2`. Here `D≡5 mod 8`, so

$$
(\mathcal O_K/2\mathcal O_K)^\times\simeq\mathbb F_4^\times
$$

has order three. Hence `α³` reduces to `1`, is a unit in the local order `Z₂[√D]`, and generates the cube of the contracted ideal. Away from `2` the orders coincide. The cube is therefore narrow principal in the original order. This proves the kernel assertion. It is the narrow variant of the conductor exact sequence; see [R7, §5, equations (5.5)–(5.7)], with the positive-generator argument supplied here.

The groups are finite. A homomorphism with odd kernel is an isomorphism on their two-primary parts, while multiplication by `2ʳ` is an automorphism on every odd-order component. This proves the divisibility assertion. ∎

The same symbols for ideals below denote their extensions to `O_K` when taking classes in `C_K`. This convention does not silently identify the two orders.

### 3.7 PRO-05-L15 — A fully normalized quartic class field

Put

$$
d_1=14245=5\cdot7\cdot11\cdot37,\qquad
 d_2=268801=13\cdot23\cdot29\cdot31,
$$

$$
\delta=3221+7\sqrt{d_1},\qquad
 N\delta=9676836=d_2\cdot6^2,
$$

$$
E=\mathbb Q(\sqrt{d_1},\sqrt{d_2}),\qquad
 F=E(\sqrt{-2\delta}).
$$

Then `F/K` is cyclic of degree four and unramified at every finite prime. It is complex at infinity. Its quadratic subfield over `K` is `E`. A splitting polynomial over `Q` is

$$
X^4+12884X^2+38707344.
$$

**Verification of the inputs and conductor.** The positive coprime integers `d₁,d₂` are squarefree fundamental discriminants with product `D`. At each prime of one, the other is a square. The primitive conic witness `(3221,7,6)` gives the cyclic quartic/dihedral construction. The odd unramification assertion follows from the primitive-conic lemma [R6, Corollary 7.4], not merely from the norm identity.

At `2` one must normalize explicitly. Write

$$
\omega=(1+\sqrt{d_1})/2,\quad \omega^2=\omega+3561,
 \quad \beta=-\delta/2=-1607-7\omega.
$$

Since `−2δ=4β`, the relevant square root is also `√β`. We have

$$
\beta-\omega^2=-8(646+\omega).
$$

The polynomial whose root is `(ω+√β)/2` is

$$
T^2-\omega T+1292+2\omega.
$$

Its reduction is `T(T+ω)` over `F₄`, with two distinct roots because `ω` is a unit. Thus `F/E` splits locally at `2`. The extension `E/K` is also unramified there, as it comes from a discriminantal decomposition. This proves the required finite conductor condition. Both real conjugates of `δ` are positive, so `−2δ` is totally negative; ramification at infinity is permitted by the narrow class group. In particular, replacing `Cl⁺` by the ordinary class group here would be wrong.

Choose either faithful quartic Artin character `ψ:C_K→μ₄` of `F/K`. Its two choices are inverses. All values used below are central, hence lie in `{±1}` and agree for both choices. For a relevant prime `p`, select a square root `r` of `d₁ mod p` for which `3221+7r` is nonzero, and evaluate

$$
\left(\frac{-2(3221+7r)}p\right).
$$

When `p|d₁` the root is `0`. When a root makes the radicand zero, use the other unit root. The decomposition in `E/K` and centrality make the answer independent of the permissible root and of conjugation of the prime of `K`. The two independent arithmetic checks are Euler's criterion and direct root enumeration for the displayed polynomial.

| `p` | 5 | 7 | 11 | 13 | 23 | 29 | 31 | 37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ψ(p_p)` | −1 | −1 | +1 | +1 | −1 | −1 | −1 | +1 |

For the candidate `B=11·13·29·31·37`, the product is `+1`. The additive Rédei symbol is therefore

$$
[d_1,d_2,B]=0.
$$

This symbol is defined: all three pairwise Hilbert symbols are `+1` at every place, the triple discriminant gcd is one, and the dyadic normalization has just been proved. Experiment D verifies the finite inputs and the local Hilbert formulas. This is a genuine quartic class field that misses the candidate, rather than a trivial lift.

### 3.8 PRO-05-L16 — An octic Artin pairing with a computed value

Let `η=χ_{−403}` be the quadratic genus character of `K` corresponding to the signed discriminantal divisor

$$
-403=13\cdot(-31),\qquad
 K(\sqrt{-403})/K.
$$

Set `ψ′=ψη`. Then `ψ′` is trivial on all of `C_K[2]` and has exact order four. Hence there exists a character `λ:C_K→μ₈` with `λ²=ψ′`. **Every** such `λ` has exact order eight and satisfies

$$
\boxed{\lambda([\mathfrak b])=-1.}
$$

This is the promised obstruction before the factorial factors are reconstructed.

**Proof of the twist condition.** Order the ramified primes as

$$
P=(5,7,11,13,23,29,31,37).
$$

For a class prime to `D`, the genus character belonging to `p_i^*=(-1)^{(p_i-1)/2}p_i` is computed by the Kronecker symbol of its ideal norm. On the ramified prime classes the additive matrix is

$$
R_{ij}=\begin{cases}
 \mathbf1_{(p_j/p_i)=-1},&i\ne j,\\
 \mathbf1_{((-D/p_i)/p_i)=-1},&i=j.
 \end{cases}
$$

For example, the diagonal formula follows by replacing the ramified ideal over `p` by the positive-norm equivalent ideal obtained from `(pt+√D)/p_p`, with sufficiently large `t` coprime to `D`. Its norm is `pt²−D/p` and is coprime to `D`. The same argument gives the off-diagonal entries.

The genus values of `η` are the sum of rows `13` and `31` of `R`. They are precisely the values of `ψ` in the preceding table. Gauss's ambiguous-class theorem says that these ramified prime classes generate `C_K[2]` [R6, Theorem 2.1 and its first proof]. Thus `ψ′` is trivial on that entire group. The corresponding field is explicitly

$$
F'=E(\sqrt{806\delta}),
$$

because the genus twist multiplies the radicand by `−403`. It is totally real and unramified at all finite primes: both class characters used in its construction are finitely unramified. Its square is the nontrivial genus character for `E/K`, so it still has order four.

For a finite abelian group `G`, a character `χ` is a square of another character exactly when it is trivial on `G[2]`. On a cyclic factor this is the elementary statement that an exponent is divisible by two whenever its value at the element of order two is trivial; on odd-order factors division by two is unique. Applying this to `ψ′` gives `λ²=ψ′`. Since `ψ′` has order four, `λ` has order eight. Class field theory realizes it in a cyclic octic extension of `K`, unramified at finite primes, with possible infinite ramification. No general Massey-vanishing theorem is being used to prescribe this particular lift.

There is no need to select one global square-root character for the evaluation. Define

$$
\Phi:2C_K\longrightarrow\mu_4,\qquad
 \Phi(c)=\psi'(h)\quad\text{for any }h\text{ with }2h=c.
$$

Two choices of `h` differ by an element of `C_K[2]`, annihilated by `ψ′`, so `Φ` is well-defined and is a homomorphism. It is the restriction to `2C_K` of every character satisfying `λ²=ψ′`. Thus the quantifier over global square-root choices is universal after the explicit field and genus twist have been fixed.

Use the already verified norm witness and ideal `I` from (18). Both `3` and `661` split completely in `E`, so the Artin values are central. Their explicit evaluations are

| Prime | Allowed roots of `d₁` used | Unit radicand residues for `−2δ` | `ψ` value | `η` value |
|---:|---|---|---:|---:|
| 3 | 2 | 1 | +1 | −1 |
| 661 | 296, 365 | 651, 346 | −1 | −1 |

The last column uses `(-403/3)=(-403/661)=−1`. Consequently `ψ(I)=−1`, `η(I)=+1`, and `ψ′(I)=−1`. Since `[b]=−2[I]`,

$$
\Phi([\mathfrak b])=\psi'(-[I])=-1.
$$

This proves `[b]≠0` directly from the small certificates `3221,7,6` and `B,32,1983`. It is independent of the large Pell witness, a class-number computation, or an octic defining polynomial. By L5 it excludes every positive integral solution of `Bv²−Au²=1`, and therefore excludes this candidate at `n=40`. Pulling `λ` back along `C→C_K` gives the same order-eight value in the originally specified order. ∎

### 3.9 PRO-05-L17 — Exact depth: `4C` but not `8C`

For this candidate,

$$
0\ne[\mathfrak b]\in4C\setminus8C.
$$

Hence the minimal order of a two-primary class character detecting it is exactly eight. In particular, the preliminary proposed next lemma `[b]∉4C` is **false**.

**First proof of fourth divisibility.** The genus vector of `I` is

$$
g(I)=(1,0,0,1,1,1,1,1)=g(\mathfrak p_{37}).
$$

The principal genus theorem therefore puts `J=I p_37` in `2C_K`. Since `2[p_37]=0`, equation (18) gives `[b]=−2[J]∈4C_K`.

**Independent exact ideal certificate.** Put

$$
\mathfrak p_{43}=(43,\sqrt D-15),\quad
 j=[\mathfrak p_{43}]-[\mathfrak p_{661}],\quad
 \gamma=(66119+\sqrt D)/2.
$$

The element `γ` is an algebraic integer of the maximal order and is totally positive. Its norm is

$$
N\gamma=135662979=37\cdot3\cdot661\cdot43^2.
$$

The numerator selects the roots `1 mod 3`, `−19 mod 661`, and `15 mod 43`. At each split prime its conjugate numerator is nonzero; the ramified factor at `37` has exponent one. Thus

$$
(\gamma)=\mathfrak p_{43}^{2}\mathfrak p_3
          \overline{\mathfrak p} _ {661}\mathfrak p_{37},
 \qquad 2j=-[I]-[\mathfrak p_{37}],
 \qquad 4j=[\mathfrak b].
$$

Experiment E checks these equalities independently using exact norms and residue sets. L14 transfers fourth divisibility back to `C`.

An order-eight character is trivial on `8C`, whereas L16 gives value `−1` on `[b]`; hence `[b]∉8C`. All characters of order dividing four are trivial on `4C`, proving the minimality assertion.

There is a second check of the higher obstruction using only the genus matrix and the existing Pell certificate. The matrix has rank six, so `r₂(C_K)=7` and `r₄(C_K)=1`. Equation (18), nonzero `[b]`, and the one-dimensional space `C_K[2]∩2C_K` imply

$$
C_K[4]=C_K[2]\ \cup\ \bigl([I]+C_K[2]\bigr).
$$

The genus character `θ=χ_{268801}` is trivial on this group but has `θ(j)=−1`; its row vector is `(0,0,0,1,1,1,1,0)` and `g(j)=(1,1,1,1,0,1,1,0)`. If `[b]=8x`, then `j−2x∈C_K[4]`, contradicting that value. This supplies a separate genus-descent check of the minimal-order conclusion.

Finally, `r₂=7`, `r₄=1`, and the exact depth just proved determine the two-primary structure:

$$
C[2^\infty]\simeq C_K[2^\infty]
 \simeq \mathbb Z/8\mathbb Z\times(\mathbb Z/2\mathbb Z)^6.
$$

There is only one cyclic factor of order at least four. Its nonzero element of order two is `[b]`; membership in `4C` and failure of membership in `8C` force that factor to have order eight. No full class-number value or odd-part structure is asserted here.

### 3.10 Choices, lower-level survivors, and the scope of the gain

The inputs are the canonical squarefree integers `A,B`, the order `Z[√D]`, the displayed norm witnesses, the explicit finitely unramified quartic field, and the genus twist `−403`. The evaluator chooses either orientation of its faithful quartic character and any half-ideal; the computed value on `[b]` is the same. Every compatible octic extension character takes the stated value. This is an evaluated class-field obstruction with a specified conductor and specified defining data.

The twist is necessary. The original `ψ` takes value `−1` on the two-torsion class over `5`. Evaluating that uncorrected character on an arbitrary half of `[b]` would therefore change sign after adding this class. The corrected `ψ′` annihilates all two-torsion. Replacing the rational norm witness for `B` changes its half-ideal only by two-torsion, which the corrected pairing annihilates.

Changing a minimally ramified Rédei lift by an allowed quadratic genus twist requires correcting its values on two-torsion again. The corrected quartic characters then differ by a quadratic character trivial on `C_K[2]`. Such a difference is trivial on `I`, because `I p_37∈2C_K`. Thus it cannot change the evaluated value on `[b]`. An arbitrary twist that adds ramification is outside this statement. Rational squareclass representatives likewise require transport of the integral lattice; no invariant integral test is claimed under changing the order.

A fixed auxiliary negative control, `q=23599`, splits in every quadratic genus field. Nevertheless the two roots of `d₁ mod q` are `4569,19030`, both normalized quartic signs are `−1`, and the splitting polynomial has no root modulo `q`. Thus `[d₁,d₂,23599]=1` in additive notation. Its admissibility is checked in Experiment D. This shows the quartic field is nontrivial despite its zero value at `B`; it does not prescribe vanishing at every auxiliary prime. No assertion that this is the smallest control prime is made.

The known solutions `(2,3)`, `(5,6)`, `(35,1)` have narrow principal candidate ideals by their actual integral points, so every class character takes value `+1` on them. At `n=7`, `B=1` gives the identity ideal class directly. The specialized field data in L15 are only asserted for `n=40`; they are not imposed as undefined symbols on other pairs.

The `n=40` pair survives the complete quadratic placement baseline, which is the comparison requested here. It already fails the separate elementary quartic **factorial-placement** screen of Section 2. Its unique baseline placement also has the upper factor `B(11·13)²=97267897441`, whereas the forced lower blocks give `a≥9·2³⁶=618475290624`; thus a partial-product ordering check rejects that placement too. No stronger comparison against these screens is claimed. The class obstruction is structurally different: it excludes the whole integral conic without using any factorial exponent beyond selecting its squareclasses. The `n=22` integral point shows that the integral class obstruction does not subsume the factorial-placement screen. No general comparison in the other direction is established here. No asymptotic cost advantage or uniform Brown exclusion follows.

## 4. Precisely specified higher-Galois routes that fail

### 4.1 PRO-05-L9 — Rational-point identities cannot separate `Q₀` survivors

Consider any predicate of `(A,B)` which is necessary for **every rational solution** of (1). If `(A,B)` passes `Q₀`, Hasse–Minkowski supplies such a rational point, so the predicate holds. Therefore no family consisting only of these rational-point identities can reject a `Q₀` survivor. This logical statement includes the repeated rational norm tests in (7). It does not cover integral points, fixed factorial valuations, conductor conditions on particular witnesses, or prescribed Frobenius values.

### 4.2 PRO-05-L10 — The first dihedral lift remains automatic with restricted support

Assume `Q₀(A,B)` and `B>1`. Then

$$
E=\mathbb Q(\sqrt{-A},\sqrt B)
$$

is contained in a degree-eight dihedral extension `L/Q` unramified at every finite prime outside

$$
S=\lbrace2\rbrace\cup\lbrace p:p\mid AB\rbrace. \tag{20}
$$

Infinity is allowed. No additional Frobenius or conductor prescription at the primes in `S` is asserted.

**Proof.** From (4), choose a nonzero rational norm witness

$$
\gamma=x+y\sqrt{-A}\in K_0=\mathbb Q(\sqrt{-A}),
\qquad N\gamma=Bz^2.
$$

Here `z,y≠0`. At any odd `ℓ∤AB`, the quadratic field `K₀` is unramified. If `ℓ` splits, the valuations of `γ` at its two primes have even sum and therefore the same parity. If it is inert, there is one prime valuation. Multiply `γ` by the squarefree product `t` of those finitely many `ℓ` where this common or unique valuation is odd. Then `δ=tγ` has even valuation at every prime outside `S`, and `Nδ=B(tz)²`.

Set `L=E(√δ)`. A quadratic extension of an odd-residue-characteristic local field generated by an element of even valuation is unramified or split. The preceding fields are also unramified outside `S`, so the ramification claim follows.

The extension `L/E` is genuinely quadratic. An element of `K₀` which becomes a square in `K₀(√B)` lies in `K₀^{×2}` or `B K₀^{×2}`; either possibility would make its rational norm a square, contrary to `Nδ=B(tz)²`. The squareclasses `−A,B` are independent. If `w=√δ`, define involutions `s,r` by

$$
s(\sqrt{-A})=-\sqrt{-A},\quad s(\sqrt B)=\sqrt B,
\quad s(w)=tz\sqrt B/w,
$$

$$
r(\sqrt{-A})=\sqrt{-A},\quad r(\sqrt B)=-\sqrt B,
\quad r(w)=w.
$$

They respect the defining relations, and `(sr)²(w)=−w`. Thus they generate the dihedral group of order eight. ∎

For `B=1`, the prescribed quotient characters have rank one. Demanding a proper dihedral realization of a rank-two quotient would be an artificial rejection. The rank-one representation has the evident lift to the upper-unitriangular group with only its first adjacent entry nonzero.

This proves a restriction on one **precisely specified** restricted-ramification approach. It does not say that all cohomology of `G_{Q,S}`, or all embedding problems with fixed local restrictions, reduce to the absolute-Galois problem.

### 4.3 PRO-05-L11 — Massey products: existential and universal choices differ

Put

$$
\alpha=[-A],\qquad\beta=[B]\quad\text{in }H^1(G_{\mathbb Q},\mathbb F_2).
$$

The baseline gives `α∪β=β∪α=0`. Both alternating triple products are therefore defined. Harpaz–Wittenberg prove that every defined higher Massey product of degree-one classes over a number field contains zero, for every length at least three and every prime coefficient [R4, Theorem 1.3]. Their Corollary 2.3 and Remark 2.4 distinguish existence of a lift from a lift of a prescribed defining system.

In particular,

$$
0\in\langle\alpha,\beta,\alpha\rangle,
\qquad0\in\langle\beta,\alpha,\beta\rangle. \tag{21}
$$

These existential tests reject no baseline survivor. More generally, an algorithm which has already established that a higher product is defined gains nothing by asking only whether *some* defining system makes it zero.

The opposite quantifier is wrong as well. Choose a zero-valued defining system for `⟨α,β,α⟩`. Write its two intermediate cochains as `c,d`, so its value is represented by `α∪d+c∪α`. Adding the cocycle `[-1]` to `c` preserves the defining-system equations and changes the value by `[-1]∪α`. This is nonzero: its real Hilbert symbol is

$$
(-1,-A) _ \infty=-1.
$$

Consequently this triple has **both zero and nonzero values for every pair under consideration**, including the three true solutions and including `B=1`. A rule demanding vanishing for all defining systems rejects even those controls.

For products of length at least four, adjacent cup-product vanishing alone is not a proof of definedness. No such assertion is used here. Nor does an absolute vanishing theorem automatically apply to a quotient with prescribed ramification: inflation need not preserve a nonvanishing obstruction. L10 handles only the particular first dihedral lifting problem stated there. A viable fixed-system test would need a canonical arithmetic system attached to the factorial data and a proof that actual Brown solutions realize that system.

### 4.4 Rédei symbols: admissibility, choices, and an actual-solution countercontrol

Use additive symbols in `F₂`. For squareclasses `a,b,c`, the standard admissibility conditions are all pairwise Hilbert symbols equal to `+1` everywhere and

$$
\gcd(\Delta(a),\Delta(b),\Delta(c))=1,
\qquad\Delta(1)=1. \tag{22}
$$

With the required minimal ramification, `[a,b,c]` is the Artin value of an ideal of norm `|c₀|` in a cyclic quartic extension of `Q(√ab)`; negative `c` includes an infinite prime. A trivial input gives zero. The normalization removes the allowed twisting indeterminacy, and reciprocity makes the symbol trilinear and symmetric under permutations [R6, Definitions 7.5–7.8, Lemma 7.7, Theorem 7.9]. At `2`, minimality is essential; an arbitrary norm witness does not automatically give the normalized field.

The natural-looking choice `[-A,B,AB]` satisfies the pairwise cup conditions by (7), but (22) fails at `n=4,5`: the discriminant triples are `(-8,12,24)` and `(-20,24,120)`, both with common gcd `4`. It cannot be evaluated there under this definition. At `n=7`, the upper input is trivial. Replacing the third input by `−AB` instead fails at infinity, since both `−A` and `−AB` are negative.

**PRO-05-L12 — An admissible auxiliary symbol need not vanish at a Brown index.** At the true solution `n=4`, take

$$
a=-2,\quad b=3,\quad \gamma=1+\sqrt{-2},\quad N\gamma=3,
$$

$$
L=\mathbb Q(\sqrt{-2},\sqrt3,\sqrt{1+\sqrt{-2}}),
\qquad K=\mathbb Q(\sqrt{-6}).
$$

This is the splitting field of `f(X)=X⁴−2X²+3`. Its polynomial discriminant is `2¹⁰·3`, so no odd prime other than `3` can ramify. At `3`, `√(−2)` already belongs to `Q₃`. The splitting field is locally a compositum of quadratic extensions and has ramification index at most two, while `K/Q` already has index two there. Hence `L/K` is unramified at every odd prime. Both quadratic discriminants `−8,12` are even, so the dyadic clauses in the cited minimal-ramification definition impose no additional condition for this pair. Thus this is a permissible Rédei field, cyclic quartic over `K`.

For `q=73,97`, we have `q≡1 mod 24`. The three pairwise Hilbert conditions for `(-2,3,q)` hold at `2,3,q,∞` and are automatic elsewhere. The gcd in (22) is one. If `r²≡−2 mod q`, the multiplicative symbol is

$$
(-1)^{[-2,3,q]}=\left(\frac{1+r}{q}\right). \tag{23}
$$

The two root choices agree because `(1+r)(1−r)=3` and `3` is a square modulo `q`. At `73` the roots are `12,61`, giving two nonresidues `13,62`. At `97` the roots are `17,80`, giving residues `18,81`. Therefore the additive values are `1` and `0`, respectively. Direct enumeration of roots of `f` independently gives zero roots at `73` and four roots at `97`; see Experiment B.

For this pair the allowed rational twists lie in the squareclass span of `−1,2,3`. Both auxiliary primes split in these classes, so those twists preserve the values in (23). Multiplying by `5` would change the value at `73`, but introduces forbidden ramification at `5`. It is not a permitted alternative normalization. Changing `73` to `97` changes the **third input**, rather than revealing indeterminacy in one symbol.

Thus the rule “all admissible auxiliary Rédei symbols must vanish at a Brown solution” is refuted. Requiring merely an arbitrarily chosen vanishing third input is also unsupported as a Brocard obstruction. A useful third input needs an arithmetic prescription tying its Artin value to the factorial allocation. No such general prescription has been proved here.

## 5. Comparison with existing work and claim scope

All repository comparisons refer to the read-only snapshot at

`d3214ab3cca2a42008a472f947825ba8df06fa7b`.

The relevant `claims.sql` rows, dependencies, sources, reviews, and computation records were inspected through an in-memory SQLite database. Statuses below describe that snapshot, not a new certification by this manuscript.

| Existing material | Observed scope and status | Relation to PRO-05 |
|---|---|---|
| B5.1, B5.5, B5.7; B5.8 and B5.11 | Heuristic entries. The Rédei/class-group leads cited by B5.5, B5.8, B5.11 were marked unopened in the database; no review rows were present for those claims. | They motivate candidate squareclass and class-group tests. Their unreviewed quotient assertions are not premises here. |
| B5.6, `Brocard.Characters.assignment_row` | Formalized in the registry. The inspected Lean statement derives a character row from assumed local product identities. | L2 is a specialized, independently written factorial-placement argument. The abstract Lean row does not formally verify the present sieve. |
| B6.1–B6.3 | Heuristic. B6.2 reports a one-method order-dividing-60 computation through 350 and a false allocation at 787; no computation record was attached to B6.2. | Quartic refinement belongs to this existing higher-character program. Experiment A supplies an independent, narrower two-method check; it does not certify the old 350 or 787 claims. |
| A6.8 and A6.16 | A6.8 records the doubled-point identity; A6.16 is heuristic and concerns even Pell index and square upper factor. | L6 states the precise order/parity subgroup and proves the full two-pair statement needed here. There is no novelty claim. |
| B1.2 and B3.18 | Derived, with recorded AI reviews: old primes are locally soluble to all powers; `n=12,15,23` survive every `2n`-smooth modulus for the square test. | No contradiction: PRO-05 couples global squareclasses and block placements; it is not testing existence of an arbitrary local square root of `n!+1`. |
| N4.69 | Formalized in the registry, with source inspected. The statement is an algebraic identity for two explicit integral norms; it allows arbitrary integer radicands. | It does not assert existence of a chosen principal ideal or a normalized higher symbol for every quadratic survivor. |
| N4.67 and N4.68 | Derived. N4.67 is unconditional and bounds a shortlist of polynomial-size discriminants; N4.68 assumes Dirichlet GRH and gives a sufficiently-large discriminant lower bound. | Neither is needed by these deductions. No effective onset is extracted from them. |

The closest external comparison is classical descent on Pell conics and higher halving in narrow class groups. Lemmermeyer's first paper attributes the uniqueness of a nontrivial soluble descendant to Dirichlet [R2]. The third paper separates rational Selmer conditions from integral points and connects the remaining obstruction with a narrow class group [R3, §6]. Its Theorem 6.7 also gives a quartic condition under the explicit hypothesis that the discriminant is a product of primes `1 mod 4`; that hypothesis is not valid for arbitrary factorial squareclasses and is not imported here. Stevenhagen supplies the normalized Rédei framework, while Harpaz–Wittenberg prevents an incorrect existential Massey obstruction. Kolster’s rational-arithmetic algorithm [R8, Theorem 2.6, pp. 79–80, and Theorem 4.1, p. 86] iterates norm equations to determine higher two-power divisibility. The explicit `n=40` calculation belongs to this established descent framework; its contribution here is a fully specified factorial candidate, conductor, corrected character, and evaluated obstruction. The earlier proposed next lemma `[b]∉4C` is disproved, and the next nonzero layer is identified exactly.

The repository's assumptions about ordinary `abc` and a December 2026 announcement remain separate from this report. The user requested an unconditional main result; no argument here uses those hypotheses. The classification and unconditional finiteness questions remain open in the cited repository status. Unreviewed and unrerun leads have not been promoted to facts.

## 6. Reproducible exact experiments

All five programs below use the Python standard library. They were run with **Python 3.12.16** on 12 December 2026, without `-O` and without installing software. Save each complete fenced program under the indicated filename and use the exact command shown. The code is included in this single manuscript; no external data file is required.

### Experiment A: independent factorial-placement and quartic screens

**Range:** every `4≤n≤50`, every squareclass partition, and all baseline-allowed placements. **Method E:** Legendre factorial valuations, complete block allocation, exact products, and Euler criteria. **Method L:** direct factorization of `n!/4`, squareclass enumeration, explicit square/fourth-power residue sets, independent mod-8 enumeration, and binary elimination. The two methods agree on each pair and on its numbers of baseline and quartic placements. Direct integer square roots of `n!+1` independently check the exact Brown list against the allocation method.

The known solutions are positive controls. The `n=22` pair is a rejected quadratic-survivor control; its positive conic point is separately checked in Experiment C. The all-lower `(D,1)` allocation is a deliberate surviving negative control. Counts do not impose `a<b`.

Command: `python3 pro05_sieve.py`

```python
#!/usr/bin/env python3
"""Python 3; exact arithmetic; exhaustive range 4 <= n <= 50.
Method E: enumerate all prime-block allocations and construct u,v.
Method L: enumerate only squareclasses, use residue sets + binary elimination.
No external dependencies.  Run: python3 pro05_sieve.py
"""

from itertools import product
from math import factorial, isqrt


def prime_exp(n):
    out = []
    for p in range(2, n + 1):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            e, q = 0, n
            while q:
                q //= p
                e += q
            e -= 2 if p == 2 else 0
            if e:
                out.append((p, e))
    return out


def character(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 0 if r == 0 else (1 if r == 1 else -1)


def two_formula(A, B, e, side):
    if side == 0:
        if e == 1:
            return (B - 1 - A) % 8 == 0
        if e == 2:
            return B % 8 == 5
        return B % 8 == 1
    if e == 1:
        return (B - A - 1) % 8 == 0
    if e == 2:
        return A % 8 == 3
    return A % 8 == 7


def exhaustive(n):
    pe, result, exact = prime_exp(n), {}, []
    for sides in product((0, 1), repeat=len(pe)):
        A = B = a = b = 1
        for (p, e), side in zip(pe, sides):
            if side:
                b *= p**e
                if e % 2:
                    B *= p
            else:
                a *= p**e
                if e % 2:
                    A *= p
        if not two_formula(A, B, pe[0][1], sides[0]):
            continue
        if any(
            character(B if side == 0 else -A, p) != 1
            for (p, e), side in zip(pe, sides)
            if p != 2
        ):
            continue
        u, v = isqrt(a // A), isqrt(b // B)
        assert A * u * u == a and B * v * v == b
        quartic = all(
            pow((B if side == 0 else -A) % p, (p - 1) // 4, p)
            == character(v if side == 0 else u, p) % p
            for (p, e), side in zip(pe, sides)
            if e % 2 == 1 and p % 4 == 1
        )
        row = result.setdefault((A, B), [0, 0])
        row[0] += 1
        row[1] += int(quartic)
        if b - a == 1:
            exact.append((A, B, u, v))
    return result, exact


def factor_integer(value):
    """Independent exponent calculation by factoring n!/4 directly."""
    result, d = [], 2
    while d * d <= value:
        e = 0
        while value % d == 0:
            value //= d
            e += 1
        if e:
            result.append((d, e))
        d += 1
    if value > 1:
        result.append((value, 1))
    return result


def squares(p):
    return {x * x % p for x in range(1, p)}


def two_residues(A, B, e, side):
    """Direct mod-8 enumeration with prescribed valuations, not a case table.
    Odd units square to 1 mod8; valuations >=2 square to 0 mod8.
    """
    r = e // 2
    even_residues = {(2**r * w) ** 2 % 8 for w in (1, 3, 5, 7)}
    odd_residues = {w * w % 8 for w in (1, 3, 5, 7)}
    us, vs = (
        (even_residues, odd_residues) if side == 0 else (odd_residues, even_residues)
    )
    return any((B * y - A * x - 1) % 8 == 0 for x in us for y in vs)


def solve_binary(rows, nvariables):
    """Return number of solutions by exact Gaussian elimination over F_2."""
    pivots = {}
    for mask, value in rows:
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (mask, value)
                break
            m, b = pivots[pivot]
            mask ^= m
            value ^= b
        if not mask and value:
            return 0
    return 1 << (nvariables - len(pivots))


def linear(n):
    pe = factor_integer(factorial(n) // 4)
    odd = [(p, e) for p, e in pe if e % 2]
    result = {}
    for bits in product((0, 1), repeat=len(odd)):
        fixed = {p: side for (p, e), side in zip(odd, bits)}
        A = B = 1
        for (p, e), side in zip(odd, bits):
            if side:
                B *= p
            else:
                A *= p
        failed = False
        variables = {}
        for p, e in pe:
            if p == 2:
                allowed = [s for s in (0, 1) if two_residues(A, B, e, s)]
            else:
                sq = squares(p)
                allowed = ([0] if B % p in sq else []) + ([1] if -A % p in sq else [])
            if p in fixed:
                if fixed[p] not in allowed:
                    failed = True
                    break
            elif not allowed:
                failed = True
                break
            elif len(allowed) == 1:
                fixed[p] = allowed[0]
            else:
                variables[p] = len(variables)
        if failed:
            continue
        rows = []
        for p, e in odd:
            if p % 4 != 1:
                continue
            side = fixed[p]
            numerator = B if side == 0 else -A
            fourths = {x**4 % p for x in range(1, p)}
            target = int(numerator % p not in fourths)
            constant, mask = 0, 0
            sq = squares(p)
            for q, f in pe:
                if (f // 2) % 2 == 0 or q % p in sq:
                    continue
                if q in fixed:
                    constant ^= int(fixed[q] != side)
                else:
                    mask ^= 1 << variables[q]
                    constant ^= side
            rows.append((mask, target ^ constant))
        result[(A, B)] = [1 << len(variables), solve_binary(rows, len(variables))]
    return result


def main():
    rejected = []
    solutions = []
    totals = [0, 0, 0, 0]
    for n in range(4, 51):
        by_enum, exact = exhaustive(n)
        by_linear = linear(n)
        assert by_enum == by_linear, (n, by_enum, by_linear)
        bad = sorted(pair for pair, counts in by_enum.items() if not counts[1])
        rejected.extend((n, *pair) for pair in bad)
        solutions.extend((n, *row) for row in exact)
        totals[0] += len(by_enum)
        totals[1] += sum(c[0] for c in by_enum.values())
        totals[2] += sum(c[1] > 0 for c in by_enum.values())
        totals[3] += sum(c[1] for c in by_enum.values())
    assert solutions == [(4, 2, 3, 1, 1), (5, 5, 6, 1, 1), (7, 35, 1, 1, 6)]
    assert rejected == [
        (14, 39, 22),
        (19, 4199, 55),
        (22, 4199, 42),
        (40, 805, 4756609),
        (47, 1517, 70858281),
        (50, 2727566, 26273),
    ]
    direct = []
    for n in range(4, 51):
        value = factorial(n) + 1
        root = isqrt(value)
        if root * root == value:
            direct.append((n, root))
    assert direct == [(row[0], 2 * row[1] * row[3] ** 2 + 1) for row in solutions]
    print("range: 4..50; independent methods agree at all 47 indices")
    print(
        "totals [baseline classes, baseline placements, quartic classes, quartic placements]:",
        totals,
    )
    print("rejected squareclasses:", rejected)
    print("exact solutions [n,A,B,u,v]:", solutions)
    print("direct factorial-square controls:", direct)
    for n in (4, 5, 7, 14, 22):
        print("controls", n, exhaustive(n)[0])


if __name__ == "__main__":
    main()
```

Actual output:

```text
range: 4..50; independent methods agree at all 47 indices
totals [baseline classes, baseline placements, quartic classes, quartic placements]: [52, 246, 46, 85]
rejected squareclasses: [(14, 39, 22), (19, 4199, 55), (22, 4199, 42), (40, 805, 4756609), (47, 1517, 70858281), (50, 2727566, 26273)]
exact solutions [n,A,B,u,v]: [(4, 2, 3, 1, 1), (5, 5, 6, 1, 1), (7, 35, 1, 1, 6)]
direct factorial-square controls: [(4, 5), (5, 11), (7, 71)]
controls 4 {(2, 3): [1, 1]}
controls 5 {(5, 6): [1, 1]}
controls 7 {(35, 1): [2, 1]}
controls 14 {(858, 1): [1, 1], (39, 22): [1, 0]}
controls 22 {(176358, 1): [2, 1], (4199, 42): [2, 0]}
```

There are 52 baseline candidate pairs and 246 placements, reduced to 46 pairs and 85 placements by the selected quartic rows. The six completely rejected pairs are exactly those printed. These are counts for this range and this baseline; they do not establish an eventual pattern. In particular, the quartic screen still accepts many nonsolution allocations.

### Experiment B: two admissible Rédei controls and twist sensitivity

**Inputs:** `(-2,3,q)` for `q=73,97`, at the actual Brown solution `n=4`. One method evaluates Euler characters at the two roots of `−2`; the other enumerates roots of `X⁴−2X²+3` directly. Both methods agree. Allowed twists and both conjugate roots are checked. The `q=97` split case is the positive control; the nontrivial value at `q=73` is the negative control for universal vanishing.

Command: `python3 pro05_redei.py`

```python
#!/usr/bin/env python3
"""Exact control for the two admissible Redei symbols at n=4."""

from math import gcd, isqrt

for q in (73, 97):
    assert all(q % d for d in range(2, isqrt(q) + 1))
    assert q % 24 == 1
    assert gcd(gcd(8, 12), q) == 1
    roots = [r for r in range(q) if (r * r + 2) % q == 0]
    euler = [pow((1 + r) % q, (q - 1) // 2, q) for r in roots]
    quartic_roots = [x for x in range(q) if (x**4 - 2 * x * x + 3) % q == 0]
    assert len(roots) == 2 and len(set(euler)) == 1
    assert len(quartic_roots) == (4 if euler[0] == 1 else 0)
    square_residues = {x * x % q for x in range(1, q)}
    assert all(t % q in square_residues for t in (-1, 2, 3))
    # All allowed twists for this pair lie in the squareclass span of -1,2,3.
    for t in (1, -1, 2, -2, 3, -3, 6, -6):
        assert [pow((t * (1 + r)) % q, (q - 1) // 2, q) for r in roots] == euler
    print(f"q={q}; roots(-2)={roots}; Euler={euler}; quartic_roots={quartic_roots}")

assert 3 * 1**2 - 2 * 1**2 == 1  # True Brown-index control at n=4.
assert pow(5, 36, 73) == 72  # A nonminimal twist can change the value.
print("allowed twists verified; twist 5 is excluded by ramification at 5")
```

Actual output:

```text
q=73; roots(-2)=[12, 61]; Euler=[72, 72]; quartic_roots=[]
q=97; roots(-2)=[17, 80]; Euler=[1, 1]; quartic_roots=[9, 42, 55, 88]
allowed twists verified; twist 5 is excluded by ramification at 5
```

The finite code checks the stated residues and polynomial splitting. Minimal ramification and the identification with the normalized Rédei symbol are proved in L12, not inferred from root counts alone.

### Experiment C: an integral obstruction and its genus certificate

**Inputs:** the three required true pairs, the integrally soluble `n=22` candidate, and the `n=40` candidate. Continued fractions and Chakravala independently construct the same norm-one unit for the last discriminant. Euler criteria and direct square lists independently verify the odd-prime local conditions. Exact multiplication verifies (16), (17), and the root/norm data in (18). The finite identities support the all-integral-point exclusion through L5–L8; there is no bounded search in `u,v` masquerading as a nonsolubility proof.

Command: `python3 pro05_integral.py`

```python
#!/usr/bin/env python3
"""Exact examples for the integral Pell obstruction; Python standard library only."""

from math import factorial, gcd, isqrt


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def sf(n):
    ans = 1
    for p, e in factor(n):
        if e % 2:
            ans *= p
    return ans


def pell_cf(D):
    a0 = isqrt(D)
    assert a0 * a0 < D
    m, q, a = 0, 1, a0
    hprev, h = 1, a
    kprev, k = 0, 1
    steps = 0
    while h * h - D * k * k != 1:
        m = q * a - m
        q = (D - m * m) // q
        a = (a0 + m) // q
        hprev, h = h, a * h + hprev
        kprev, k = k, a * k + kprev
        steps += 1
    return h, k, steps


def pell_chakravala(D):
    a, b = isqrt(D) + 1, 1
    k = a * a - D
    steps = 0
    while k != 1:
        modulus = abs(k)
        g = gcd(b, modulus)
        assert a % g == 0
        period = modulus // g
        r = ((-a // g) * pow(b // g, -1, period)) % period if period > 1 else 0
        t = (isqrt(D) - r) // period
        candidates = [
            r + (t + j) * period for j in (-1, 0, 1, 2) if r + (t + j) * period >= 0
        ]
        m = min(candidates, key=lambda x: (abs(x * x - D), x))
        assert (a * m + D * b) % modulus == 0
        assert (a + b * m) % modulus == 0
        assert (m * m - D) % k == 0
        a, b, k = ((a * m + D * b) // modulus, (a + b * m) // modulus, (m * m - D) // k)
        assert a * a - D * b * b == k
        steps += 1
        assert steps < 10000
    return a, b, steps


def integral_pairs(D):
    x, y, steps = pell_cf(D)
    if y % 2:
        x, y = x * x + D * y * y, 2 * x * y
    L, R = (x - 1) // 2, (x + 1) // 2
    A = B = 1
    for p, e in factor(D):
        assert e == 1
        if L % p == 0:
            A *= p
        else:
            B *= p
    assert isqrt(L // A) ** 2 == L // A
    assert isqrt(R // B) ** 2 == R // B
    return {(D, 1), (A, B)}, (x, y)


def local_choices(n, A, B, direct=False):
    assert gcd(A, B) == 1 and A * B == sf(factorial(n))
    out = []
    for p, e in factor(factorial(n) // 4):
        sides = []
        for side in ("L", "U"):
            if e % 2 and ((A % p == 0) != (side == "L")):
                continue
            if p == 2:
                if side == "L":
                    ao = A // 2 if A % 2 == 0 else A
                    good = (B - (1 << e) * ao) % 8 == 1
                else:
                    bo = B // 2 if B % 2 == 0 else B
                    good = ((1 << e) * bo - A) % 8 == 1
            else:
                residue = (B if side == "L" else -A) % p
                good = (
                    (residue in {(x * x) % p for x in range(1, p)})
                    if direct
                    else pow(residue, (p - 1) // 2, p) == 1
                )
            if good:
                sides.append(side)
        out.append((p, e, "".join(sides)))
    return out


for n, A, B, u, v in [
    (4, 2, 3, 1, 1),
    (5, 5, 6, 1, 1),
    (7, 35, 1, 1, 6),
    (22, 4199, 42, 1, 10),
]:
    assert B * v * v - A * u * u == 1
    pairs, unit = integral_pairs(A * B)
    assert (A, B) in pairs
    euler = local_choices(n, A, B)
    assert euler == local_choices(n, A, B, direct=True)
    assert all(c for p, e, c in euler)
    print("positive", n, (A, B), "integral witness", (u, v), "local", euler)

n, A, B = 40, 805, 4756609
D = A * B
cf = pell_cf(D)
chak = pell_chakravala(D)
assert cf[:2] == chak[:2]
pairs, unit = integral_pairs(D)
assert (A, B) not in pairs
choices = local_choices(n, A, B)
assert choices == local_choices(n, A, B, direct=True)
assert all(c for p, e, c in choices)
assert isqrt(factorial(n) + 1) ** 2 != factorial(n) + 1
print("n40 local choices", choices)
print("n40 allowed integral pairs", sorted(pairs))
print("n40 unit", unit)
print("n40 CF steps", cf[2], "Chakravala steps", chak[2])

# The exclusion only needs this nontrivial descendant certificate, not minimality.
A0, B0 = 509795, 7511
u0 = 59429332046972077566819731
v0 = 489609407511731041655494194
assert A0 * B0 == D
assert B0 * v0 * v0 - A0 * u0 * u0 == 1
assert (2 * B0 * v0 * v0 - 1, 2 * u0 * v0) == unit
print("n40 descendant certificate", (A0, B0, u0, v0), "gap", 1)

# Rational norm and conductor-unit certificate for the principal genus.
z, w = 1983, 32
assert z == 3 * 661
assert B - A * w * w == z * z
assert B * B - w * w * D == B * z * z > 0
assert B % 2 == z % 2 == 1 and w % 2 == 0
for p, r in [(3, 1), (661, 19)]:
    assert all(p % d for d in range(2, isqrt(p) + 1))
    assert (r * r - D) % p == 0
    assert (B + w * r) % p == 0
    assert (B - w * r) % p != 0
    assert B % p != 0 and z % (p * p) != 0
print("n40 rational norm certificate", (B, w, z), "numerator norm", B * z * z)
print("n40 split ideals", [(3, 1), (661, 19)], "conductor", 2)
```

Actual output:

```text
positive 4 (2, 3) integral witness (1, 1) local [(2, 1, 'L'), (3, 1, 'U')]
positive 5 (5, 6) integral witness (1, 1) local [(2, 1, 'U'), (3, 1, 'U'), (5, 1, 'L')]
positive 7 (35, 1) integral witness (1, 6) local [(2, 2, 'U'), (3, 2, 'LU'), (5, 1, 'L'), (7, 1, 'L')]
positive 22 (4199, 42) integral witness (1, 10) local [(2, 17, 'U'), (3, 9, 'U'), (5, 4, 'U'), (7, 3, 'U'), (11, 2, 'LU'), (13, 1, 'L'), (17, 1, 'L'), (19, 1, 'L')]
n40 local choices [(2, 36, 'L'), (3, 18, 'L'), (5, 9, 'L'), (7, 5, 'L'), (11, 3, 'U'), (13, 3, 'U'), (17, 2, 'L'), (19, 2, 'L'), (23, 1, 'L'), (29, 1, 'U'), (31, 1, 'U'), (37, 1, 'U')]
n40 allowed integral pairs [(509795, 7511), (3829070245, 1)]
n40 unit (3601034361042152437266286621560726176496484335535734151991, 58194320104671858072671751264198514258275903430283628)
n40 CF steps 99 Chakravala steps 71
n40 descendant certificate (509795, 7511, 59429332046972077566819731, 489609407511731041655494194) gap 1
n40 rational norm certificate (4756609, 32, 1983) numerator norm 18704361248001
n40 split ideals [(3, 1), (661, 19)] conductor 2
```

The program's `integral_pairs` output agrees with the pair classification proved from the displayed certificate. The mathematical argument only needs that certificate and its nontrivial upper class; it does not depend on either numerical method establishing minimality.

### Experiment D: normalized Rédei lift and the octic Artin pairing

**Inputs:** the fixed `n=40` data, all 256 signed discriminantal subsets, the displayed local primes, and the fixed control prime `23599`. Genus rank is checked against complete decomposition enumeration. Quartic signs are checked by explicit polynomial roots; the ramified signs are also checked by residue sets. The raw dyadic twists and the nontrivial auxiliary value are negative controls. These computations validate the arithmetic certificates; the class-field and finite-duality arguments remain mathematical proofs rather than formally checked code.

Command:

```bash
python3 pro05_normalized_redei.py
```

```python
"""Exact PRO-05 n=40 Redei lift; Python 3 standard library only.

Fixed input: D=3829070245, B=4756609. Enumerate all 256 signed
discriminantal subsets of its eight primes. The auxiliary negative
control q=23599 is a fixed input, not a claimed least prime.
"""

from math import gcd, isqrt, prod

P = [5, 7, 11, 13, 23, 29, 31, 37]
PD = [(-1) ** ((p - 1) // 2) * p for p in P]
D, B = 3829070245, 4756609
a, b, x, y, z = 14245, 268801, 3221, 7, 6


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def chi(n, p):
    r = pow(n % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def square_chi(n, p):
    r = n % p
    return 0 if r == 0 else (1 if r in {t * t % p for t in range(p)} else -1)


def factors(n):
    ans = []
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            ans.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        ans.append(n)
    return ans


def hilbert_odd(s, t, p):
    v = w = 0
    while s % p == 0:
        s //= p
        v += 1
    while t % p == 0:
        t //= p
        w += 1
    return chi(-1, p) ** (v * w) * chi(s, p) ** w * chi(t, p) ** v


def admissible(s, t, u):
    # These inputs are positive, odd, and squarefree.
    assert all(v > 0 and v % 2 == 1 for v in (s, t, u))
    disc = [v if v % 4 == 1 else 4 * v for v in (s, t, u)]
    assert gcd(gcd(disc[0], disc[1]), disc[2]) == 1
    for c, d in ((s, t), (s, u), (t, u)):
        assert ((c - 1) // 2 * ((d - 1) // 2)) % 2 == 0  # Hilbert at 2
        assert all(hilbert_odd(c, d, p) == 1 for p in set(factors(c) + factors(d)))
    return True  # infinity is +1; all remaining odd places are units


def rank2(rows):
    m = [r[:] for r in rows]
    r = 0
    for c in range(len(m[0])):
        k = next((k for k in range(r, len(m)) if m[k][c]), None)
        if k is None:
            continue
        m[r], m[k] = m[k], m[r]
        for k in range(len(m)):
            if k != r and m[k][c]:
                m[k] = [s ^ t for s, t in zip(m[k], m[r])]
        r += 1
    return r


assert prod(P) == prod(PD) == D == a * b
assert all(prime(p) for p in P)
R = [[0 if i == j else int(chi(PD[i], P[j]) == -1) for j in range(8)] for i in range(8)]
for j in range(8):
    R[j][j] = sum(R[i][j] for i in range(8) if i != j) % 2
rank = rank2(R)
kernel = [
    mask
    for mask in range(256)
    if all(sum(row[j] * ((mask >> j) & 1) for j in range(8)) % 2 == 0 for row in R)
]
assert len(kernel) == 2 ** (8 - rank)
assert rank == 6
print("genus matrix rank", rank, "r2", 7, "r4", 7 - rank)
print(
    "kernel norm products",
    sorted(prod(P[j] for j in range(8) if mask >> j & 1) for mask in kernel),
)

# Independent method: all signed discriminantal subsets, using square sets.
second_kind = set()
for mask in range(1, 255):
    s = prod(PD[j] for j in range(8) if mask >> j & 1)
    t = D // s
    if s > 0 and all(
        square_chi(t if mask >> j & 1 else s, p) == 1 for j, p in enumerate(P)
    ):
        second_kind.add(tuple(sorted((s, t))))
assert second_kind == {(a, b)}
assert len(second_kind) == 2 ** (7 - rank) - 1
print("nontrivial second-kind decompositions", sorted(second_kind))

assert gcd(gcd(x, y), z) == 1 and x * x - a * y * y == b * z * z
assert admissible(a, b, B)
print("primitive norm witness", (x, y, z), "norm", b * z * z)

# omega=(1+sqrt(a))/2, omega^2=omega+3561.
# beta=-delta/2=-1607-7*omega, beta-omega^2=-8*(646+omega).
assert (a - 1) // 4 == 3561
assert (y - x) // 2 == -1607
assert -1607 - 3561 == -8 * 646 and -7 - 1 == -8
# Polynomial for (omega+sqrt(beta))/2 is
# T^2-omega*T+1292+2*omega, reducing to T(T+omega) over F4.
assert (3561 + 1607) // 4 == 1292 and (1 + 7) // 4 == 2
print("dyadic twist", -2, "beta minus omega squared", (-5168, -8))
squares_mod4 = {
    ((r * r + 3561 * s * s) % 4, (2 * r * s + s * s) % 4)
    for r in range(4)
    for s in range(4)
}
assert (1, 1) in squares_mod4 and (3, 3) not in squares_mod4
# The twists +/-1 have odd 2-adic valuation; among +/-2, only -2
# yields a square unit modulo 4. Thus the raw witness is not normalized.
print(
    "dyadic normalization negative controls",
    "untwisted valuation 1; +2 unit class (3,3) is not square modulo 4",
)


def poly(t, p):
    return (t**4 + 4 * x * t * t + 4 * b * z * z) % p


local = []
for p in factors(B):
    roots = [r for r in range(p) if r * r % p == a % p]
    residues = [(-2 * (x + y * r)) % p for r in roots if (x + y * r) % p]
    signs = [chi(v, p) for v in residues]
    assert signs and len(set(signs)) == 1
    nonzero_roots = [t for t in range(1, p) if poly(t, p) == 0]
    assert (len(nonzero_roots) == 2) == (signs[0] == 1)
    assert len(nonzero_roots) in (0, 2)
    local.append((p, residues, signs[0], nonzero_roots))
print("local (prime,residues,sign,nonzero polynomial roots)", local)
assert prod(t[2] for t in local) == 1
print("Redei additive value at B", 0)

# J=I*P37, I=P3*P661, is in the principal genus; 2[J]=-[b].
# The value at each factor is central, since E/K splits at that factor.
genus_I = [int(chi(pstar, 3) * chi(pstar, 661) == -1) for pstar in PD]
genus_P37 = [row[7] for row in R]
assert genus_I == genus_P37
print("genus I and P37", genus_I, "genus J", [0] * 8)
half_local = []
for p in (3, 661, 37):
    roots = [r for r in range(p) if r * r % p == a % p]
    residues = [(-2 * (x + y * r)) % p for r in roots if (x + y * r) % p]
    signs = [chi(v, p) for v in residues]
    assert signs and len(set(signs)) == 1
    poly_roots = [t for t in range(1, p) if poly(t, p) == 0]
    assert bool(poly_roots) == (signs[0] == 1)
    half_local.append((p, residues, signs[0], poly_roots))
assert prod(item[2] for item in half_local) == -1
print("half-ideal local factors", half_local, "quartic value at J", -1)

# Make the quartic character divisible by 2 in the character group.
# This requires triviality on all C[2], generated by the ramified ideals.
psi_bits = []
for p in P:
    roots = [r for r in range(p) if r * r % p == a % p]
    residues = [(-2 * (x + y * r)) % p for r in roots if (x + y * r) % p]
    signs = [chi(v, p) for v in residues]
    assert signs and len(set(signs)) == 1
    assert all(square_chi(v, p) == signs[0] for v in residues)
    polynomial_roots = [t for t in range(1, p) if poly(t, p) == 0]
    assert bool(polynomial_roots) == (signs[0] == 1)
    psi_bits.append(int(signs[0] == -1))
twists = []
for mask in range(256):
    if all(
        sum(R[i][j] * ((mask >> i) & 1) for i in range(8)) % 2 == psi_bits[j]
        for j in range(8)
    ):
        twists.append((mask, prod(PD[i] for i in range(8) if mask >> i & 1)))
assert twists == [(48, -667), (72, -403), (183, -9501415), (207, -5740735)]
mask, t = min(twists, key=lambda pair: abs(pair[1]))
assert (mask, t) == (72, -403)
eta_I = chi(t, 3) * chi(t, 661)
assert eta_I == 1
psi_I = half_local[0][2] * half_local[1][2]
assert psi_I == -1
print("quartic values on ramified generators (bits)", psi_bits)
print("genus twist solutions (mask,discriminant)", twists)
print(
    "chosen twist",
    t,
    "twisted quartic bits on C[2]",
    [0] * 8,
    "eta(I)",
    eta_I,
    "twisted quartic value at I",
    psi_I * eta_I,
)
print("every octic square-root character has value at b", psi_I * eta_I)

q = 23599
assert prime(q) and all(chi(pstar, q) == 1 for pstar in PD)
assert admissible(a, b, q)
roots = [r for r in range(q) if r * r % q == a % q]
signs = [chi(-2 * (x + y * r), q) for r in roots]
poly_roots = [t for t in range(q) if poly(t, q) == 0]
assert roots == [4569, 19030] and signs == [-1, -1] and poly_roots == []
print(
    "negative control",
    q,
    "quadratic genus signs",
    [1] * 8,
    "square roots",
    roots,
    "quartic signs",
    signs,
    "polynomial roots",
    poly_roots,
)
print("negative-control Redei additive value", 1)
```

Actual output:

```text
genus matrix rank 6 r2 7 r4 1
kernel norm products [1, 7511, 31031, 4756609]
nontrivial second-kind decompositions [(14245, 268801)]
primitive norm witness (3221, 7, 6) norm 9676836
dyadic twist -2 beta minus omega squared (-5168, -8)
dyadic normalization negative controls untwisted valuation 1; +2 unit class (3,3) is not square modulo 4
local (prime,residues,sign,nonzero polynomial roots) [(11, [4], 1, [2, 9]), (13, [12], 1, [5, 8]), (29, [21], -1, []), (31, [12], -1, []), (37, [33], 1, [12, 25])]
Redei additive value at B 0
genus I and P37 [1, 0, 0, 1, 1, 1, 1, 1] genus J [0, 0, 0, 0, 0, 0, 0, 0]
half-ideal local factors [(3, [1], 1, [1, 2]), (661, [651, 346], -1, []), (37, [33], 1, [12, 25])] quartic value at J -1
quartic values on ramified generators (bits) [1, 1, 0, 0, 1, 1, 1, 0]
genus twist solutions (mask,discriminant) [(48, -667), (72, -403), (183, -9501415), (207, -5740735)]
chosen twist -403 twisted quartic bits on C[2] [0, 0, 0, 0, 0, 0, 0, 0] eta(I) 1 twisted quartic value at I -1
every octic square-root character has value at b -1
negative control 23599 quadratic genus signs [1, 1, 1, 1, 1, 1, 1, 1] square roots [4569, 19030] quartic signs [-1, -1] polynomial roots []
negative-control Redei additive value 1
```

### Experiment E: independent genus and ideal audit; conductor cases

**Inputs:** the same eight ramified primes, all 256 subsets, the four prime factors of the norm of `γ`, and all eight `(D mod 8,B mod 8)` conductor cases. This independently written method uses enumerated square sets instead of Euler criteria, column-image generation instead of row elimination, and exact norm/prime-ideal selection instead of a class-group implementation. The vector outside the genus-matrix image is a negative control; the other mod-8 choice fails in each conductor case. It cross-checks the finite arithmetic behind L14–L17 and the general conductor construction.

Command:

```bash
python3 pro05_genus_audit.py
```

```python
from math import prod

P = [5, 7, 11, 13, 23, 29, 31, 37]
D = prod(P)


def chi(a, p):
    return 0 if a % p == 0 else (1 if a % p in {x * x % p for x in range(1, p)} else -1)


def vnorm(a):
    return tuple(int(chi(a, p) == -1) for p in P)


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


R = [tuple(int(chi(q if p != q else -D // p, p) == -1) for p in P) for q in P]
image = {tuple([0] * 8)}
for col in R:
    image |= {add(v, col) for v in image}
ker = []
for mask in range(256):
    v = tuple([0] * 8)
    t = 1
    for i, p in enumerate(P):
        if mask >> i & 1:
            v = add(v, R[i])
            t *= p
    if not any(v):
        ker.append(t)
theta = (0, 0, 0, 1, 1, 1, 1, 0)
tdot = lambda v: sum(a * b for a, b in zip(theta, v)) % 2
vI = vnorm(1983)
vj = add(vnorm(43), vnorm(661))
print("R columns", R)
print("image size", len(image), "kernel products", ker)
print("genus I", vI, "column37", R[-1], "genus j", vj)
assert vI == R[-1]
assert all(tdot(v) == 0 for v in image)
assert tdot(vj) == 1
assert vj not in image
print("theta discriminant", prod(p for p, b in zip(P, theta) if b), "theta(j)", -1)
x = 66119
norm = (x * x - D) // 4
assert (x * x - D) % 4 == 0 and norm == 37 * 3 * 661 * 43**2
assert x * x > D and x > 0
print("gamma norm", norm)
for p, r in [(3, 1), (661, -19), (43, 15), (37, 0)]:
    assert (r * r - D) % p == 0
    assert (x + r) % p == 0
    if p != 37:
        assert (x - r) % p != 0
    print("prime", p, "root", r % p, "numerator residues", (x + r) % p, (x - r) % p)
print("ALL EXACT CERTIFICATE TESTS PASS")

# Exhaust all conductor-two residue cases; the unused choice is a negative control.
for Dmod in (1, 5):
    for Bmod in (1, 3, 5, 7):
        if Bmod % 4 == 1:
            ok = [y for y in (0, 2) if (Bmod + Dmod * y * y) % 8 == 1]
            variable = "y"
        else:
            ok = [x for x in (0, 2) if ((x * x - Bmod) * pow(Dmod, -1, 8)) % 8 == 1]
            variable = "x"
        assert len(ok) == 1
        print("conductor", Dmod, Bmod, variable, ok[0])
```

Actual output:

```text
R columns [(0, 1, 0, 1, 1, 0, 0, 1), (1, 0, 1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1, 1, 0), (1, 1, 1, 1, 0, 0, 1, 1), (1, 0, 0, 0, 1, 0, 1, 1), (0, 0, 1, 0, 0, 1, 1, 1), (0, 1, 0, 1, 0, 1, 0, 1), (1, 0, 0, 1, 1, 1, 1, 1)]
image size 64 kernel products [1, 31031, 7511, 4756609]
genus I (1, 0, 0, 1, 1, 1, 1, 1) column37 (1, 0, 0, 1, 1, 1, 1, 1) genus j (1, 1, 1, 1, 0, 1, 1, 0)
theta discriminant 268801 theta(j) -1
gamma norm 135662979
prime 3 root 1 numerator residues 0 1
prime 661 root 642 numerator residues 0 38
prime 43 root 15 numerator residues 0 13
prime 37 root 0 numerator residues 0 0
ALL EXACT CERTIFICATE TESTS PASS
conductor 1 1 y 0
conductor 1 3 x 2
conductor 1 5 y 2
conductor 1 7 x 0
conductor 5 1 y 0
conductor 5 3 x 0
conductor 5 5 y 2
conductor 5 7 x 2
```

## 7. Failed routes and hostile self-review

| Objection or failure mode | Resolution or remaining limitation |
|---|---|
| The odd-prime quadratic tests might omit a condition at `2`, infinity, or an even-valuation block. | L1 supplies the complete dyadic valuation table, real sign condition, every support-prime placement, and off-support unit-point count. |
| The new test might only repackage a condition already in the baseline. | `n=22` explicitly passes `Q`; two contradictory quartic rows reject it. Its actual integral point shows that factorial placement data are essential. |
| A full local equality `uv=T` might already contain the quartic obstruction. | Correct. That stronger baseline is explicitly not claimed to be surpassed. The baseline here fixes valuations and local solubility, not local unit products. |
| An example may already fail because the factors are reversed. | Both `n=22` allocations have `b>a`. The `n=40` forced allocation is reversed; its purpose is the exact higher-class obstruction, not a claim of superiority to an ordering check. |
| The quartic symbol might change with squareclass representative. | It can; L2 uses canonical representatives, and the coupled equation transforms consistently when the coordinates are transported. |
| The ideal argument might confuse the maximal order, the order of conductor `2`, or ordinary and narrow classes. | L5 specifies `Z[√D]` and total positivity. L8 verifies the conductor unit directly for the `n=40` witness. |
| The enormous Pell certificate might require an unproved assertion that it is fundamental. | It does not. L6 shows that any nontrivial upper-class point fixes the unique nontrivial pair. |
| Nonzero `2`-torsion in a class group might already be detected by quadratic characters. | The explicit relation `[b]=−2[I]` places this particular class in `2C`, making all quadratic characters trivial. |
| A detecting character might have to be octic or higher. | L15–L17 compute a normalized quartic field, correct its two-torsion values, evaluate an octic pairing, and prove that order eight is exactly minimal. The old proposed `[b]∉4C` lemma is false. |
| A quartic character evaluated on a half-ideal might depend on that half. | The original character does: adding the class over `5` flips its value. The explicit genus twist `−403` kills all two-torsion and removes the ambiguity. |
| The new conductor comparison might lose a two-primary class. | The kernel for the conductor-two order is killed by three, and L14 gives the positive-generator proof. |
| An unspecified octic polynomial might leave the obstruction existential. | The global character extension is not unique, but its restriction to `2C_K` is a defined pairing. Every extension has the same computed value on the candidate. A defining polynomial remains uncomputed. |
| Massey vanishing might mean all defining systems vanish. | It means existence of one vanishing choice. L11 constructs a nonzero alternative at every candidate, including the controls. |
| Absolute vanishing might settle all restricted-ramification or integral problems. | It does not. The no-gain result is limited to the defined absolute products and the specific dihedral lift in L10. |
| A candidate Rédei symbol might be undefined or choice-dependent. | Conditions (22), the real place, and the permitted minimal twists are checked for every evaluated symbol. The canonical-looking triples at `n=4,5` are explicitly rejected as undefined. |
| Agreement of two programs might prove the infinite conjecture. | Only their stated finite outputs are cross-checked. The infinite statements have separate proofs; the Brown classification is not among them. |

**Strongest remaining objection.** Neither positive mechanism controls all factorial squareclasses for growing `n`. The simple character screen has the proved `(D,1)` survivor family in L4, and the integral ideal test always permits `(D,1)` by Pell's equation. Exact ordering and factorial coefficient constraints must therefore still do substantial work. The `n=40` obstruction now has small explicit certificates, but no general cost comparison with reconstructing the factors has been established. These are substantive gaps between the present restrictions and a classification proof.

**Next precise lemma to test.** Construct an explicit defining polynomial for one cyclic octic extension of `K=Q(√3829070245)` whose quartic subfield is `F′=E(√(806δ))`, prove that its finite conductor is one, and verify its Artin value at `b` independently of the half-ideal calculation. The existence and candidate value are proved here; the explicit octic field has not been constructed. For Brocard itself, the harder next problem is to combine such integral obstructions with factorial placement constraints uniformly, including the always integrally soluble `(D,1)` family. No present lemma removes that family or bounds all Brown indices.

## 8. Provenance, access, and actual validation

| Item | Observed result |
|---|---|
| Assignment | PRO-05 |
| Model as exposed in this session | ChatGPT, **GPT-6 Astra Pro**. The owner subsequently supplied the attribution ID **`gpt-6-astra-pro`**, which is used in the Git commit trailers. Subagents used the inherited model. |
| Repository | `glorpware/brocard-problem`, accessed through the GitHub connector; repository metadata reports push permission |
| Requested base | `d3214ab3cca2a42008a472f947825ba8df06fa7b` |
| Live `main` observed | `d3214ab3cca2a42008a472f947825ba8df06fa7b`; equality verifies the requested ancestry at observation time |
| Intended branch | `research/pro-05-higher-reciprocity` |
| Intended sole tracked path | `docs/research/2026-12-12-pro-05-higher-reciprocity.md` |
| Delivery mode | The initial manuscript was delivered without remote writes. The owner subsequently authorized a checkpoint commit and push on the assigned branch, further research, a final commit and push, and a pull request. The checkpoint Git object `6fe2be9a55c992b3fb06704e2a883926af0bff42` was created and read back with the pinned base as its sole parent and this report as its sole changed path. Publication is pending an identity exception: the connector uses `glorpware <glorpware@proton.me>`, while the pinned base uses `glorpy <glorpware@proton.me>`. The required exact-name check failed, so no branch ref or pull request has yet been created. The updated research is prepared locally; no remote branch existence is claimed. |
| Workspace instructions | The supplied user instructions and fetched project `AGENTS.md` were read. The referenced `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were unavailable; the corresponding `/workspace` paths were also absent. Their contents were not inferred. |
| Required source reading | `README.md`, `ai/DIGEST.md`, `ai/P.md`, relevant `INDEX.md` entries, all four requested starting files, and relevant `claims.sql` records were read at the base. |
| Referenced proof inspection | Read `lean/Brocard/Side/FactorialCoreNorms.lean`, `lean/Brocard/Modular/CharacterRows.lean`, and the relevant `branches/A-arithmetic.md` passages. Registry verification statuses were distinguished from locally rerun verification. |
| Source integrity | Local bytes of the ten initial source files were checked against GitHub's returned Git blob SHA-1 values after removing a transport-added final newline. All ten matched. |
| Exact arithmetic | Experiments A–E completed successfully; all decisions use integers, finite fields, or exact ideal identities. |
| Independent finite methods | Per-candidate screen counts agree by two methods on `4..50`; direct square roots agree with exact allocation on the finite Brown list; Rédei controls agree by characters and polynomial roots; the `n=40` unit agrees by continued fractions and Chakravala; normalized quartic signs agree with polynomial roots and residue sets; genus-image and ideal certificates agree by independent exact methods. |
| Deliverable replay | The initial three complete Python blocks were replayed before the checkpoint. All five final blocks were extracted and replayed on 2026-12-12 with Python 3.12.16; their standard outputs matched the printed blocks exactly. The two displayed `n=22` allocations were also independently checked for product and ordering. |
| Hostile review | Separate AI agents reviewed the quartic certificate, the local baseline, the no-gain arguments, and the order/conductor/genus proof. The continuation’s normalized lift, corrected pairing, small ideal certificate, and conductor comparison were reviewed across independent agents. No independent human review has occurred. |
| Project checker | `python3 -I scripts/check.py` was not run: shell clone failed because GitHub authentication was unavailable, and a full repository checkout is absent. The checker entry point was read through the connector; it requires `src/brocard_tools/check.py` and the repository data. The connector delivery does not substitute for this project check. |
| Owner workspace checker | `python3 tools/check.py` was not run: the owner workspace was unavailable. |
| Lean | No new Lean source was written. No pinned Lean build or axiom audit was run. No PRO-05 claim is labeled formalized. |
| Unrun work | An octic defining polynomial and a uniform exclusion of all Brown candidates remain uncomputed/unproved. No full class-number or odd-part result is claimed, and no new finite Brown search bound is asserted. |

No official claim IDs, database rows, digests, shared indexes, or Lean registration files were changed. Temporary labels `PRO-05-L1` through `PRO-05-L17` are for integration review only. The manuscript and its embedded runnable code are the sole research deliverable.

## References

**[R1]** Bjorn Poonen (2006), *Lectures on rational points on curves*, March 5, 2006 version, author-hosted lecture notes, Theorem 2.7.1, Definition 2.7.2 and subsequent discussion, pp. 35–36. [Author PDF](https://math.mit.edu/~poonen/papers/curves.pdf). These are explicitly draft notes; the cited statement is the classical Hasse–Minkowski theorem for conics. The relevant pages were read.

**[R2]** Franz Lemmermeyer (2003), *Higher Descent on Pell Conics I. From Legendre to Selmer*, arXiv:math/0311309, Theorem 3.3 and its proof, pp. 6–7. [arXiv](https://arxiv.org/abs/math/0311309), [PDF](https://arxiv.org/pdf/math/0311309). The cited discussion presents the historical Dirichlet descendant result. The order/parity specialization in L6 is proved here rather than assumed from a differently normalized equation.

**[R3]** Franz Lemmermeyer (2003), *Higher Descent on Pell Conics III. The First 2-Descent*, arXiv:math/0311310, §6, pp. 14–17, especially Theorem 6.4 and Theorem 6.7. [arXiv](https://arxiv.org/abs/math/0311310), [PDF](https://arxiv.org/pdf/math/0311310). The maximal-order normalization and the discriminant restrictions of the quartic theorem were checked.

**[R4]** Yonatan Harpaz and Olivier Wittenberg (2023), *The Massey vanishing conjecture for number fields*, **Duke Mathematical Journal** 172(1), 1–41. DOI [10.1215/00127094-2022-0004](https://doi.org/10.1215/00127094-2022-0004). [arXiv:1904.06512](https://arxiv.org/abs/1904.06512). Theorem 1.3, Proposition 2.2, Corollary 2.3 and Remark 2.4; arXiv v2 PDF pp. 3 and 5. The theorem and the defining-system qualification were read.

**[R5]** J. S. Milne (2020), *Class Field Theory*, version 4.03, August 6, 2020, Chapter V, §§3 and 5; in particular the reciprocity and existence theorems, V.5.3 and V.5.5. [Author PDF](https://www.jmilne.org/math/CourseNotes/CFT.pdf). Used for the class-field interpretation of the independently proved ideal criterion, not for the integer exclusion certificate itself.

**[R6]** Peter Stevenhagen (2022; first online 2021), *Rédei reciprocity, governing fields, and negative Pell*, **Mathematical Proceedings of the Cambridge Philosophical Society** 172(3), 627–654. DOI [10.1017/S0305004121000335](https://doi.org/10.1017/S0305004121000335). [arXiv:1806.06250](https://arxiv.org/abs/1806.06250). Definitions 7.5–7.8, Lemma 7.7, Theorem 7.9 and Corollary 8.2, arXiv v3 pp. 17–23. The admissibility, dyadic normalization, twisting and symmetry statements were read. The continuation also uses Theorem 2.1 and its ramified-ideal generation proof, Theorem 3.1, Lemma 4.2, Remark 4.3 and Corollary 7.4 (arXiv pp. 3–8 and 17).

**[R7]** Keith Conrad (undated; accessed 12 December 2026), *The Conductor Ideal of an Order*, author-hosted mathematical notes, §5, pp. 15–16, especially equations (5.5)–(5.7) and Theorem 5.3. [Author PDF](https://kconrad.math.uconn.edu/blurbs/gradnumthy/conductor.pdf). The source states the ordinary conductor sequence; L14 supplies the positive-generator argument for the narrow specialization used here.

**[R8]** Manfred Kolster (2005), *The 2-part of the narrow class group of a quadratic number field*, **Annales des sciences mathématiques du Québec** 29(1), 73–96, Proposition 2.1, Theorem 2.6 and Theorem 4.1. [Journal PDF](https://www.labmath.uqam.ca/~annales/volumes/29-1/PDF/073-096.pdf). Its successive norm-equation method is a primary comparison for the higher halving performed here; no unproved computational assumption from it is needed.

**[S1] Pinned repository material.** [AGENTS.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/AGENTS.md); [README.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/README.md); [ai/DIGEST.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/DIGEST.md); [ai/P.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/P.md); [INDEX.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/INDEX.md); [claims.sql](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql).

**[S2] Closest repository branches and proof sources.** [B-modular.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/B-modular.md); [B-local-power-audit.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/B-local-power-audit.md); [N-factorial-norm-sieve.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/N-factorial-norm-sieve.md); [ai/N4.69.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/N4.69.md); [A-arithmetic.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/A-arithmetic.md); [FactorialCoreNorms.lean](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/lean/Brocard/Side/FactorialCoreNorms.lean); [CharacterRows.lean](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/lean/Brocard/Modular/CharacterRows.lean).
