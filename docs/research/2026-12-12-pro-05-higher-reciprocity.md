# PRO-05 — Higher reciprocity after the quadratic baseline

## Main result, status, and consequence for Brocard

**This investigation does not classify the solutions of `n! + 1 = m²`, and does not prove unconditional finiteness.** It establishes the following unconditional restrictions and limitations. The deductions in this manuscript are **AI-generated candidates pending independent mathematical review**; the finite checks described below were actually run, and separate AI agents reviewed the principal arguments. No new claim is presented as formally verified or as a priority claim.

1. **A useful test before the remaining factors are reconstructed.** Once the quadratic conditions at every place and every factorial support prime have been imposed, certain quartic residue conditions form a linear system over `F₂` in the remaining prime-block placement bits. This system rejects

   \[
   n=22,\qquad (A,B)=(4199,42),
   \]

   although the complete baseline leaves two possible placements, both with the upper factor larger than the lower one. Only the placement of `11²` matters: the row at `13` requires it to be upper, whereas the row at `17` requires it to be lower. Moreover,

   \[
   42\cdot10^2-4199\cdot1^2=1.
   \]

   Thus this pair even has a positive integral point. Its rejection uses factorial exponents and limited placement data beyond ordinary norm or integral Pell solubility. The result is an **elementary quartic-character refinement**, not a new quartic reciprocity law.

2. **An integral class obstruction genuinely invisible to quadratic class characters.** At `n=40`, put

   \[
   D=\operatorname{sf}(40!)=3829070245,
   \quad A=805,\quad B=4756609,
   \quad \mathcal O=\mathbb Z[\sqrt D].
   \]

   This pair passes the same complete quadratic baseline. Nevertheless the equation `Bv² − Au² = 1` has no positive integral solution. For the invertible ideal

   \[
   \mathfrak b=(B,\sqrt D),\qquad C=\mathrm{Cl}^{+}(\mathcal O),
   \]

   the explicit certificates below prove

   \[
   0\ne[\mathfrak b]\in 2C\cap C[2].
   \]

   Consequently every quadratic class character is trivial on this ideal class, but some character of `2`-power order at least `4` detects it. The integral obstruction is evaluated through a Pell descent certificate; **a particular detecting character, its minimal order, and a class-field polynomial have not been computed**. This is a structural strengthening, without a claim of lower computational cost.

3. **Several natural higher-Galois tests cannot supply the desired extra obstruction.** After the full Hilbert-symbol baseline, the first dihedral lift exists even with no new finite ramification outside `2AB`; alternating triple Massey products admit a vanishing defining system; and every higher Massey product over `Q` already known to be defined contains zero. Requiring every defining system to vanish is false even at the known solutions. Requiring every admissible auxiliary Rédei symbol to vanish is also false: at the genuine solution `n=4`,

   \[
   [-2,3,73]=1,\qquad [-2,3,97]=0
   \]

   in additive Rédei notation.

The two positive results concern individual candidate squareclasses. The finite examples lie well inside existing search ranges and do not extend a numerical Brocard bound. Neither ordinary `abc`, GRH, nor any announced result is used. There is no ineffective-to-effective threshold inference.

## 1. Definitions and an exact quadratic baseline

Throughout, `sf(r)` denotes the positive squarefree part of a positive integer `r`. Fix `n≥4` and write

\[
F=n!,\qquad N=F/4=\prod_{p\le n}p^{e_p},
\qquad D=\operatorname{sf}(F)=\operatorname{sf}(N),
\qquad T=\sqrt{N/D}.
\]

Here `e₂=v₂(n!)−2`, and `e_p=v_p(n!)` for odd `p`. All these exponents are positive. Also `D>1`: a prime in `(n/2,n]`, supplied by Bertrand's theorem, has factorial valuation one.

At a Brown index, `m` is odd and

\[
a=(m-1)/2,\quad b=a+1,\quad ab=N,
\quad a=Au^2,\quad b=Bv^2,
\quad Bv^2-Au^2=1. \tag{1}
\]

The integers `A,B` are coprime, positive, and squarefree, and `AB=D`. Since consecutive integers are coprime, every complete block `p^{e_p}` goes to exactly one side. Define a placement bit `x_p=0` for the lower side and `x_p=1` for the upper side. Then

\[
 A=\prod_{e_p\text{ odd}}p^{1-x_p},\qquad
 B=\prod_{e_p\text{ odd}}p^{x_p}, \tag{2}
\]

\[
 u=\prod_p p^{(1-x_p)\lfloor e_p/2\rfloor},\qquad
 v=\prod_p p^{x_p\lfloor e_p/2\rfloor},\qquad uv=T. \tag{3}
\]

Equations (3) describe a global factorial allocation. The screening algorithm below retains only the information it needs from them.

### 1.1 The rational conic baseline `Q₀(A,B)`

Define `Q₀(A,B)` by

\[
(-A,B)_w=1\qquad\text{at every place }w\text{ of }\mathbb Q, \tag{4}
\]

where the Hilbert symbol is `+1` precisely when the associated quaternion algebra splits, equivalently when `X²+AY²−BZ²=0` has a nonzero local point. Hasse–Minkowski makes (4) equivalent to rational solubility of this conic; see [R1, Theorem 2.7.1 and Definition 2.7.2, pp. 35–36]. In this setting a nonzero rational point has `X≠0`, because `A/B` is not a rational square. Normalizing `X=1` gives (1) with rational `u,v`; the trivial point when `B=1` can be replaced by a nonzero rational point using the usual parametrization.

For odd primes dividing `AB`, (4) reads

\[
\left(\frac Bp\right)=1\ (p\mid A),
\qquad
\left(\frac{-A}p\right)=1\ (p\mid B). \tag{5}
\]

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

\[
N_p^{\times}=p-2-\chi_p(AB)-\chi_p(B)-\chi_p(-A). \tag{6}
\]

For `p≥7`, this is at least `p−5>0`. Every such unit point is nonsingular and lifts. The only possible omitted case is `n=4,p=5`. The four partitions of `D=6` reduce, by the dyadic row, to `(A,B)=(2,3)`, and `u=v=1` works modulo `5`. Finally, positive real points exist by choosing any sufficiently large positive `u` and setting `v=sqrt((1+Au²)/B)`. This proves the equivalence. ∎

The distinction in the last sentence of L1 is substantive. Independent local solutions are allowed to have unrelated unit parts. A **single global positive rational pair** with all the prescribed valuations would already be the integer pair in (3), by unique factorization. Requiring the exact equality `uv=T` locally from the outset is a stronger baseline and may subsume the quartic refinement. All gain claims in this manuscript are relative to the explicit baseline `Q` just defined.

### 1.3 Norm identities and the quadratic symbols already forced

From (1), the element `1+u√(−A)` has norm `Bv²`. Hence the global quaternion class `(-A,B)` is zero. Bilinearity and `(r,−r)=0` give

\[
(-A,D)=(-A,AB)=0,\qquad (B,D)=(B,AB)=0. \tag{7}
\]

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

\[
Q_p(c)=\left(\frac cp\right)_4=c^{(p-1)/4}\pmod p\in\{+1,-1\}. \tag{8}
\]

It is `+1` when `c` is a fourth power. No symbol in this section is evaluated unless the quadratic baseline has made it defined.

**PRO-05-L2 — Quartic placement restriction.** Let a Brown split have the data (1)–(3). For every `p≡1 mod 4` dividing `A` or `B`, respectively,

\[
Q_p(B)=\chi_p(v)\quad(p\mid A),
\qquad
Q_p(-A)=\chi_p(u)\quad(p\mid B). \tag{9}
\]

For a fixed candidate `(A,B)` passing `Q`, all equations (9) form an affine linear system over `F₂` in the remaining placement bits. Among the even-exponent blocks, only those with `e_q≡2 mod 4` can occur in the system. If it is inconsistent, that pair cannot occur in a Brown split.

**Proof.** If `p|A`, (1) gives `Bv²≡1 mod p`; in particular `p∤v`. Raising to `(p−1)/4` gives `Q_p(B)χ_p(v)=1`, which is the first identity. If `p|B`, the same argument applied to `−Au²≡1` gives the second.

Put `h_q=floor(e_q/2) mod 2`, and for `q≠p` put `ℓ_p(q)=(1−χ_p(q))/2∈F₂`. The character exponents are

\[
\chi_p(v)=(-1)^{\sum_{q\ne p}h_q\ell_p(q)x_q}\quad(p\mid A),\qquad
\chi_p(u)=(-1)^{\sum_{q\ne p}h_q\ell_p(q)(1-x_q)}\quad(p\mid B). \tag{10}
\]

The odd-exponent locations are fixed by `(A,B)`, and the baseline may force additional locations. Substitution leaves affine equations in the free even-exponent bits. A block with even `e_q` contributes only when `h_q=1`, equivalently `e_q≡2 mod 4`. This proves the statement. ∎

The algorithm is: compute the factorial valuations; choose the proposed squareclasses; enforce `Q`; form the selected rows (9); and solve by binary Gaussian elimination. The algorithm is **existential over the allowed remaining bits**: rejection means that no assignment satisfies the system. An arbitrary choice of a bit followed by failure would not suffice.

For a given pair, the number of row and column entries is at most quadratic in `π(n)`, and ordinary binary elimination is polynomial in that dimension. The coefficients use modular arithmetic and exponents modulo `4`. This avoids enumeration of all remaining allocations and avoids constructing their large products. There is no claim that scanning every squareclass is polynomial, or that this is faster than a direct integer square-root test of `n!+1`.

Only rows at `p|D`, `p≡1 mod 4`, are included in this theorem and the reported experiment. Additional order-four tests at even-valuation primes are not silently included.

### 2.1 PRO-05-L3 — The explicit contradiction at `n=22`

Here

\[
N=22!/4=2^{17}3^9 5^4 7^3 11^2\cdot13\cdot17\cdot19,
\quad A=13\cdot17\cdot19=4199,
\quad B=2\cdot3\cdot7=42.
\]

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

\[
\chi_p(v)=\chi_p(7)\chi_p(11)^t=-(-1)^t. \tag{11}
\]

But

\[
Q_{13}(42)=3^3\bmod13=+1,
\qquad Q_{17}(42)=8^4\bmod17=-1. \tag{12}
\]

Equations (9)–(12) give `t=1` and `t=0`. Their sum over `F₂` is the certificate `0=1`. This rejects the proposed squareclasses without selecting the final block placement and without computing the exact factors.

Two hostile controls prevent weaker interpretations. First, reconstructing the two possible allocations **only for verification** gives

\[
(a,b)=(508079,553063956480000)
\quad\text{or}\quad
(4199,66920738734080000).
\]

Both satisfy `b>a`; a reversed orientation is not the reason for the exclusion. Second, `u=1,v=10` satisfies (1). Thus no condition on `(A,B)` alone that holds for every integral point of the conic can reject this pair. The extra information in L2 is exactly the factorial exponent pattern and the shared placement bit.

### 2.2 Representative sensitivity and a precise limitation

The quartic symbol alone is not a function of a rational squareclass. If `p∤r`, replacing `B` by `Br²` multiplies `Q_p(B)` by `χ_p(r)`. Under the simultaneous coordinate change `v↦v/r`, the right side of (9) acquires the same factor. The coupled equation is invariant, provided the transformation is a `p`-adic unit change. Nonunit transformations require the valuations to be recomputed. The implemented test fixes canonical positive squarefree `A,B`, so it has no arbitrary representative choice, auxiliary prime, or norm witness.

**PRO-05-L4 — The selected character screen cannot classify Brown indices by itself.** For every `n≥8`, the pair `(D,1)` with every block placed lower passes `Q` and all selected quartic rows. Indeed, `e₂≥3`, the dyadic condition is `B≡1 mod 8`, and the odd and quartic rows all read `1=1`. This allocation has `b=1<a`; an exact ordering test removes it, but ordering is not part of this local character screen. The statement is a proved limitation of the specified screen, not a limitation of all possible higher-order methods. At `n=7`, some upper blocks are essential to realize the true pair `(35,1)`.

## 3. An integral obstruction beyond all quadratic class characters

The preceding test needs factorial placement information. A different route retains integrality of a norm witness instead.

### 3.1 PRO-05-L5 — The correct narrow ideal criterion

Let `D>1` be squarefree and `AB=D` with `A,B` coprime positive squarefree integers. Work in the **specified order**

\[
\mathcal O=\mathbb Z[\sqrt D],\qquad
\mathfrak b=(B,\sqrt D).
\]

Then

\[
Bv^2-Au^2=1\text{ for some }u,v\in\mathbb Z_{>0}
\quad\Longleftrightarrow\quad
[\mathfrak b]=0\text{ in }\mathrm{Cl}^{+}(\mathcal O). \tag{13}
\]

Here `Cl⁺` is the group of proper invertible fractional ideals modulo principal ideals generated by totally positive elements. Additive notation is used for classes.

**Proof.** The index of `b` in `O` is `B`. Its square is generated by `B²,B√D,D`; Bezout for `A,B` shows that it equals `B O`. Hence `b` is invertible, has norm `B`, and its class has order at most two.

A solution gives `β=Bv+u√D∈b` with

\[
N_{K/\mathbb Q}(\beta)=B^2v^2-Du^2=B,
\qquad K=\mathbb Q(\sqrt D).
\]

Both embeddings are positive, since `Bv>u√D`. The containment `(β)⊂b` and equal index give equality, proving narrow principality. Conversely, a totally positive generator `β=x+y√D` of `b` has `B|x` and norm `B`. Put `v=x/B` and `u=|y|`. If `y=0`, necessarily `B=1`; multiplying by a sufficiently large totally positive Pell unit gives nonzero `y`. Conjugation or multiplication by a unit can ensure positive coordinates. This proves (13). ∎

The order matters: write `f=[O_K:O]` for its conductor parameter. It equals `2` if `D≡1 mod 4`, and `1` otherwise. Passing to the maximal order without tracking this change can turn an integral problem into a different one. Narrow, rather than ordinary, principality also matters; for example, `A=1` includes the negative Pell problem.

In class-field language, (13) is an identity test for the Artin class of `b` in the narrow ring class field. For ideals prime to the conductor, the reciprocity pairing is

\[
\mathrm{Cl}^{+}(\mathcal O)\times
\operatorname{Hom}(\mathrm{Cl}^{+}(\mathcal O),\mathbb C^\times)
\longrightarrow\mathbb C^\times,
\quad(c,\chi)\longmapsto\chi(c). \tag{14}
\]

The finite conductor divides `f O_K`, with the real places included for the narrow condition; a minimal conductor is not asserted. This is the usual global Artin reciprocity/existence construction applied to the congruence subgroup of the order [R5, Chapter V, §§3 and 5]. A solution forces `χ([b])=1` for **every** such character. Rejection needs **one** character with a nontrivial value. The ideal class itself, not a freely chosen norm witness, is the input.

### 3.2 PRO-05-L6 — At most one nontrivial upper squareclass is integrally soluble

For fixed squarefree `D>1`, there is at most one pair `(A,B)` with `AB=D` and `B>1` for which (1) has positive integral solutions. The pair `(D,1)` always has positive integral solutions. More explicitly, define

\[
H=\{x+y\sqrt D\in\mathbb Z[\sqrt D]:
x^2-Dy^2=1,\ x\text{ odd},\ y\text{ even},\ x+y\sqrt D>0\}.
\]

The conjugate of each element of `H` is its positive inverse. Let `ε=x₀+y₀√D>1` generate this infinite cyclic group and put

\[
A_0=\operatorname{sf}((x_0-1)/2),\qquad
B_0=\operatorname{sf}((x_0+1)/2).
\]

The integrally soluble pairs are exactly the distinct pairs in

\[
\{(D,1),(A_0,B_0)\}. \tag{15}
\]

**Proof.** Pell's equation supplies a nontrivial positive norm-one unit; squaring it puts it in `H`. This subgroup is cyclic by the elementary discreteness argument: a bounded interval for a positive unit and its inverse bounds the integer coordinates, so a least element `ε>1` exists, and division by a power of `ε` leaves no element strictly between `1` and `ε`.

The two consecutive integers `(x₀−1)/2` and `(x₀+1)/2` have product `D(y₀/2)²`, so their squarefree parts are coprime and multiply to `D`. Any solution of (1) gives

\[
\eta=Bv^2+Au^2+2uv\sqrt D\in H,
\quad\eta=\varepsilon^k\quad(k\ge1).
\]

For `k=2r`, the doubling identity gives `(x_k+1)/2=x_r²` and `(x_k−1)/2=Dy_r²`; hence `(A,B)=(D,1)`.

For odd `k`, choose positive integers `u₀,v₀` with `(x₀−1)/2=A₀u₀²`, `(x₀+1)/2=B₀v₀²`. Set

\[
\lambda=v_0\sqrt{B_0}+u_0\sqrt{A_0},\qquad
\lambda^{-1}=v_0\sqrt{B_0}-u_0\sqrt{A_0};
\quad\lambda^2=\varepsilon.
\]

The binomial expansion of `(λ^k+λ^(−k))/2` is an integer multiple of `√B₀`; that of `(λ^k−λ^(−k))/2` is an integer multiple of `√A₀`. Squaring gives `(x_k+1)/2` and `(x_k−1)/2`, respectively. Thus their squareclasses remain `B₀,A₀`. The powers `ε` and `ε²` realize the listed pairs. ∎

In particular, **any exhibited integral solution with upper class `B₁>1` identifies the unique nontrivial pair**. One need not prove that its associated unit is fundamental. The two pairs in (15) may coincide. One must not assert that `B=1` is equivalent to an even exponent relative to this particular subgroup generator: if `B₀=1`, odd powers also have trivial upper class. This distinction accommodates `n=7`.

This is classical Pell descent, closely related to Dirichlet's result presented in [R2, Theorem 3.3, pp. 6–7]. The explicit subgroup prevents parity and order conventions from being suppressed.

### 3.3 PRO-05-L7 — The `n=40` exclusion certificate

Take

\[
A=805=5\cdot7\cdot23,\qquad
B=4756609=11\cdot13\cdot29\cdot31\cdot37.
\]

Their product is `D=3829070245=sf(40!)`. A baseline-admissible placement is

| Lower blocks | Upper blocks |
|---|---|
| `2³⁶, 3¹⁸, 5⁹, 7⁵, 17², 19², 23` | `11³, 13³, 29, 31, 37` |

Every relevant odd Legendre symbol is `+1`, and the dyadic condition is `B≡1 mod 8`. The complete local data are printed in Experiment C. All placements happen to be forced for this pair.

A different nontrivial pair with the same `D` has the following exact integral point:

\[
\begin{aligned}
A_1&=509795,& B_1&=7511,\\
u_1&=59429332046972077566819731,\\
v_1&=489609407511731041655494194.
\end{aligned}
\]

Direct integer multiplication gives

\[
A_1B_1=D,\qquad B_1v_1^2-A_1u_1^2=1. \tag{16}
\]

Because `B₁>1`, L6 says that the only integrally soluble pairs are `(D,1)` and `(509795,7511)`. Our candidate is neither. Therefore it has no positive integral point, and L5 gives `[b]≠0`. This is a finite **certificate for a theorem excluding all integral points of this fixed conic**, not a bounded search for `u,v`.

Continued fractions and an independent Chakravala recurrence produced exactly the same unit used for (16). Their agreement is recorded in Experiment C. Neither minimality nor a regulator bound is needed in the proof of the exclusion.

### 3.4 PRO-05-L8 — Quadratic class characters all miss this obstruction

For the same `A,B,D`, the identity

\[
B-A\cdot32^2=1983^2,\qquad 1983=3\cdot661 \tag{17}
\]

gives the totally positive norm witness

\[
\alpha=\frac{B+32\sqrt D}{1983},\qquad N\alpha=B.
\]

Since `D≡1 mod 4`, the order has conductor `2`. The denominator is odd, the irrational coefficient is even, and the norm is odd; thus `α` is a unit of `O⊗Z₂`. This verifies the conductor condition directly.

Define the split ideals

\[
I=(3,\sqrt D-1)(661,\sqrt D-19).
\]

The two displayed roots are legitimate, and the numerator selects precisely these primes:

| Rational prime | Root of `D` | `B+32r mod p` | `B−32r mod p` |
|---:|---:|---:|---:|
| 3 | 1 | 0 | 2 |
| 661 | 19 | 0 | 106 |

The numerator norm is

\[
B^2-1024D=B\cdot1983^2=18704361248001.
\]

At each displayed split prime the numerator therefore has valuation two at the selected prime and zero at its conjugate. At each ramified prime over `p|B`, it has valuation one. The norm accounts for all other primes, and the conductor has already been checked. Hence

\[
(\alpha)=\mathfrak b\,I/\overline I.
\]

Because `I overline(I)=(1983)` with a positive rational generator, narrow ideal classes satisfy

\[
[\mathfrak b]=-2[I]. \tag{18}
\]

Together with L5 and L7, this proves

\[
0\ne[\mathfrak b]\in2C\cap C[2],\qquad C=\mathrm{Cl}^{+}(\mathcal O). \tag{19}
\]

Every homomorphism `C→{±1}` is trivial on `2C`. Finite abelian characters separate points, so some character of the `2`-primary part takes value `−1` on `[b]`; it must have order at least `4`. This proves the higher-character distinction without computing that character. In particular, **order four is not asserted to suffice**: an element in `4C` could require a character of larger order.

The fixed class `[b]` is independent of the rational norm witness and the auxiliary split ideals. These choices certify (18); they do not define the obstruction. Changes to rational squareclass representatives must also transport the integral lattice/order, or they change the integral problem. The explicit test is strictly stronger than quadratic class characters, but the present calculation is not an explicitly evaluated Rédei symbol. The related maximal-order descent is discussed in [R3, §6, especially Theorem 6.4]; that paper's `X²−ΔY²=4` conventions are not substituted for the order used here.

The distinction from Section 2 is useful: the `n=22` pair passes even (13), by `u=1,v=10`, yet fails the factorial placement sieve. Conversely, L7 excludes the `n=40` pair even without any factorial exponent restriction. No general comparison of the computational costs is claimed.

## 4. Precisely specified higher-Galois routes that fail

### 4.1 PRO-05-L9 — Rational-point identities cannot separate `Q₀` survivors

Consider any predicate of `(A,B)` which is necessary for **every rational solution** of (1). If `(A,B)` passes `Q₀`, Hasse–Minkowski supplies such a rational point, so the predicate holds. Therefore no family consisting only of these rational-point identities can reject a `Q₀` survivor. This logical statement includes the repeated rational norm tests in (7). It does not cover integral points, fixed factorial valuations, conductor conditions on particular witnesses, or prescribed Frobenius values.

### 4.2 PRO-05-L10 — The first dihedral lift remains automatic with restricted support

Assume `Q₀(A,B)` and `B>1`. Then

\[
E=\mathbb Q(\sqrt{-A},\sqrt B)
\]

is contained in a degree-eight dihedral extension `L/Q` unramified at every finite prime outside

\[
S=\{2\}\cup\{p:p\mid AB\}. \tag{20}
\]

Infinity is allowed. No additional Frobenius or conductor prescription at the primes in `S` is asserted.

**Proof.** From (4), choose a nonzero rational norm witness

\[
\gamma=x+y\sqrt{-A}\in K_0=\mathbb Q(\sqrt{-A}),
\qquad N\gamma=Bz^2.
\]

Here `z,y≠0`. At any odd `ℓ∤AB`, the quadratic field `K₀` is unramified. If `ℓ` splits, the valuations of `γ` at its two primes have even sum and therefore the same parity. If it is inert, there is one prime valuation. Multiply `γ` by the squarefree product `t` of those finitely many `ℓ` where this common or unique valuation is odd. Then `δ=tγ` has even valuation at every prime outside `S`, and `Nδ=B(tz)²`.

Set `L=E(√δ)`. A quadratic extension of an odd-residue-characteristic local field generated by an element of even valuation is unramified or split. The preceding fields are also unramified outside `S`, so the ramification claim follows.

The extension `L/E` is genuinely quadratic. An element of `K₀` which becomes a square in `K₀(√B)` lies in `K₀^{×2}` or `B K₀^{×2}`; either possibility would make its rational norm a square, contrary to `Nδ=B(tz)²`. The squareclasses `−A,B` are independent. If `w=√δ`, define involutions `s,r` by

\[
s(\sqrt{-A})=-\sqrt{-A},\quad s(\sqrt B)=\sqrt B,
\quad s(w)=tz\sqrt B/w,
\]

\[
r(\sqrt{-A})=\sqrt{-A},\quad r(\sqrt B)=-\sqrt B,
\quad r(w)=w.
\]

They respect the defining relations, and `(sr)²(w)=−w`. Thus they generate the dihedral group of order eight. ∎

For `B=1`, the prescribed quotient characters have rank one. Demanding a proper dihedral realization of a rank-two quotient would be an artificial rejection. The rank-one representation has the evident lift to the upper-unitriangular group with only its first adjacent entry nonzero.

This proves a restriction on one **precisely specified** restricted-ramification approach. It does not say that all cohomology of `G_{Q,S}`, or all embedding problems with fixed local restrictions, reduce to the absolute-Galois problem.

### 4.3 PRO-05-L11 — Massey products: existential and universal choices differ

Put

\[
\alpha=[-A],\qquad\beta=[B]\quad\text{in }H^1(G_{\mathbb Q},\mathbb F_2).
\]

The baseline gives `α∪β=β∪α=0`. Both alternating triple products are therefore defined. Harpaz–Wittenberg prove that every defined higher Massey product of degree-one classes over a number field contains zero, for every length at least three and every prime coefficient [R4, Theorem 1.3]. Their Corollary 2.3 and Remark 2.4 distinguish existence of a lift from a lift of a prescribed defining system.

In particular,

\[
0\in\langle\alpha,\beta,\alpha\rangle,
\qquad0\in\langle\beta,\alpha,\beta\rangle. \tag{21}
\]

These existential tests reject no baseline survivor. More generally, an algorithm which has already established that a higher product is defined gains nothing by asking only whether *some* defining system makes it zero.

The opposite quantifier is wrong as well. Choose a zero-valued defining system for `⟨α,β,α⟩`. Write its two intermediate cochains as `c,d`, so its value is represented by `α∪d+c∪α`. Adding the cocycle `[-1]` to `c` preserves the defining-system equations and changes the value by `[-1]∪α`. This is nonzero: its real Hilbert symbol is

\[
(-1,-A)_\infty=-1.
\]

Consequently this triple has **both zero and nonzero values for every pair under consideration**, including the three true solutions and including `B=1`. A rule demanding vanishing for all defining systems rejects even those controls.

For products of length at least four, adjacent cup-product vanishing alone is not a proof of definedness. No such assertion is used here. Nor does an absolute vanishing theorem automatically apply to a quotient with prescribed ramification: inflation need not preserve a nonvanishing obstruction. L10 handles only the particular first dihedral lifting problem stated there. A viable fixed-system test would need a canonical arithmetic system attached to the factorial data and a proof that actual Brown solutions realize that system.

### 4.4 Rédei symbols: admissibility, choices, and an actual-solution countercontrol

Use additive symbols in `F₂`. For squareclasses `a,b,c`, the standard admissibility conditions are all pairwise Hilbert symbols equal to `+1` everywhere and

\[
\gcd(\Delta(a),\Delta(b),\Delta(c))=1,
\qquad\Delta(1)=1. \tag{22}
\]

With the required minimal ramification, `[a,b,c]` is the Artin value of an ideal of norm `|c₀|` in a cyclic quartic extension of `Q(√ab)`; negative `c` includes an infinite prime. A trivial input gives zero. The normalization removes the allowed twisting indeterminacy, and reciprocity makes the symbol trilinear and symmetric under permutations [R6, Definitions 7.5–7.8, Lemma 7.7, Theorem 7.9]. At `2`, minimality is essential; an arbitrary norm witness does not automatically give the normalized field.

The natural-looking choice `[-A,B,AB]` satisfies the pairwise cup conditions by (7), but (22) fails at `n=4,5`: the discriminant triples are `(-8,12,24)` and `(-20,24,120)`, both with common gcd `4`. It cannot be evaluated there under this definition. At `n=7`, the upper input is trivial. Replacing the third input by `−AB` instead fails at infinity, since both `−A` and `−AB` are negative.

**PRO-05-L12 — An admissible auxiliary symbol need not vanish at a Brown index.** At the true solution `n=4`, take

\[
a=-2,\quad b=3,\quad \gamma=1+\sqrt{-2},\quad N\gamma=3,
\]

\[
L=\mathbb Q(\sqrt{-2},\sqrt3,\sqrt{1+\sqrt{-2}}),
\qquad K=\mathbb Q(\sqrt{-6}).
\]

This is the splitting field of `f(X)=X⁴−2X²+3`. Its polynomial discriminant is `2¹⁰·3`, so no odd prime other than `3` can ramify. At `3`, `√(−2)` already belongs to `Q₃`. The splitting field is locally a compositum of quadratic extensions and has ramification index at most two, while `K/Q` already has index two there. Hence `L/K` is unramified at every odd prime. Both quadratic discriminants `−8,12` are even, so the dyadic clauses in the cited minimal-ramification definition impose no additional condition for this pair. Thus this is a permissible Rédei field, cyclic quartic over `K`.

For `q=73,97`, we have `q≡1 mod 24`. The three pairwise Hilbert conditions for `(-2,3,q)` hold at `2,3,q,∞` and are automatic elsewhere. The gcd in (22) is one. If `r²≡−2 mod q`, the multiplicative symbol is

\[
(-1)^{[-2,3,q]}=\left(\frac{1+r}{q}\right). \tag{23}
\]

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

The closest external comparison is classical descent on Pell conics. Lemmermeyer's first paper attributes the uniqueness of a nontrivial soluble descendant to Dirichlet [R2]. The third paper separates rational Selmer conditions from integral points and connects the remaining obstruction with a narrow class group [R3, §6]. Its Theorem 6.7 also gives a quartic condition under the explicit hypothesis that the discriminant is a product of primes `1 mod 4`; that hypothesis is not valid for arbitrary factorial squareclasses and is not imported here. Stevenhagen supplies the normalized Rédei framework, while Harpaz–Wittenberg prevents an incorrect existential Massey obstruction.

The repository's assumptions about ordinary `abc` and a December 2026 announcement remain separate from this report. The user requested an unconditional main result; no argument here uses those hypotheses. The classification and unconditional finiteness questions remain open in the cited repository status. Unreviewed and unrerun leads have not been promoted to facts.

## 6. Reproducible exact experiments

All three programs below use the Python standard library. They were run with **Python 3.12.16** on 12 December 2026, without `-O` and without installing software. Save each complete fenced program under the indicated filename and use the exact command shown. The code is included in this single manuscript; no external data file is required.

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
                b *= p ** e
                if e % 2:
                    B *= p
            else:
                a *= p ** e
                if e % 2:
                    A *= p
        if not two_formula(A, B, pe[0][1], sides[0]):
            continue
        if any(character(B if side == 0 else -A, p) != 1
               for (p, e), side in zip(pe, sides) if p != 2):
            continue
        u, v = isqrt(a // A), isqrt(b // B)
        assert A * u * u == a and B * v * v == b
        quartic = all(
            pow((B if side == 0 else -A) % p, (p - 1) // 4, p)
            == character(v if side == 0 else u, p) % p
            for (p, e), side in zip(pe, sides)
            if e % 2 == 1 and p % 4 == 1)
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
    even_residues = {(2 ** r * w) ** 2 % 8 for w in (1, 3, 5, 7)}
    odd_residues = {w * w % 8 for w in (1, 3, 5, 7)}
    us, vs = ((even_residues, odd_residues) if side == 0
              else (odd_residues, even_residues))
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
            fourths = {x ** 4 % p for x in range(1, p)}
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
    assert rejected == [(14, 39, 22), (19, 4199, 55), (22, 4199, 42),
                        (40, 805, 4756609), (47, 1517, 70858281),
                        (50, 2727566, 26273)]
    direct = []
    for n in range(4, 51):
        value = factorial(n) + 1
        root = isqrt(value)
        if root * root == value:
            direct.append((n, root))
    assert direct == [(row[0], 2 * row[1] * row[3] ** 2 + 1) for row in solutions]
    print('range: 4..50; independent methods agree at all 47 indices')
    print('totals [baseline classes, baseline placements, quartic classes, quartic placements]:', totals)
    print('rejected squareclasses:', rejected)
    print('exact solutions [n,A,B,u,v]:', solutions)
    print('direct factorial-square controls:', direct)
    for n in (4, 5, 7, 14, 22):
        print('controls', n, exhaustive(n)[0])


if __name__ == '__main__':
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
    roots = [r for r in range(q) if (r*r + 2) % q == 0]
    euler = [pow((1+r) % q, (q-1)//2, q) for r in roots]
    quartic_roots = [x for x in range(q)
                     if (x**4 - 2*x*x + 3) % q == 0]
    assert len(roots) == 2 and len(set(euler)) == 1
    assert len(quartic_roots) == (4 if euler[0] == 1 else 0)
    square_residues = {x*x % q for x in range(1, q)}
    assert all(t % q in square_residues for t in (-1, 2, 3))
    # All allowed twists for this pair lie in the squareclass span of -1,2,3.
    for t in (1, -1, 2, -2, 3, -3, 6, -6):
        assert [pow((t*(1+r)) % q, (q-1)//2, q) for r in roots] == euler
    print(f'q={q}; roots(-2)={roots}; Euler={euler}; '
          f'quartic_roots={quartic_roots}')

assert 3*1**2-2*1**2 == 1  # True Brown-index control at n=4.
assert pow(5, 36, 73) == 72  # A nonminimal twist can change the value.
print('allowed twists verified; twist 5 is excluded by ramification at 5')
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
    while p*p <= n:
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
    assert a0*a0 < D
    m, q, a = 0, 1, a0
    hprev, h = 1, a
    kprev, k = 0, 1
    steps = 0
    while h*h-D*k*k != 1:
        m = q*a-m
        q = (D-m*m)//q
        a = (a0+m)//q
        hprev, h = h, a*h+hprev
        kprev, k = k, a*k+kprev
        steps += 1
    return h, k, steps

def pell_chakravala(D):
    a, b = isqrt(D)+1, 1
    k = a*a-D
    steps = 0
    while k != 1:
        modulus = abs(k)
        g = gcd(b, modulus)
        assert a % g == 0
        period = modulus//g
        r = ((-a//g)*pow(b//g, -1, period)) % period if period > 1 else 0
        t = (isqrt(D)-r)//period
        candidates = [r+(t+j)*period for j in (-1, 0, 1, 2)
                      if r+(t+j)*period >= 0]
        m = min(candidates, key=lambda x: (abs(x*x-D), x))
        assert (a*m+D*b) % modulus == 0
        assert (a+b*m) % modulus == 0
        assert (m*m-D) % k == 0
        a, b, k = ((a*m+D*b)//modulus,
                   (a+b*m)//modulus, (m*m-D)//k)
        assert a*a-D*b*b == k
        steps += 1
        assert steps < 10000
    return a, b, steps

def integral_pairs(D):
    x, y, steps = pell_cf(D)
    if y % 2:
        x, y = x*x+D*y*y, 2*x*y
    L, R = (x-1)//2, (x+1)//2
    A = B = 1
    for p, e in factor(D):
        assert e == 1
        if L % p == 0:
            A *= p
        else:
            B *= p
    assert isqrt(L//A)**2 == L//A
    assert isqrt(R//B)**2 == R//B
    return {(D, 1), (A, B)}, (x, y)

def local_choices(n, A, B, direct=False):
    assert gcd(A, B) == 1 and A*B == sf(factorial(n))
    out = []
    for p, e in factor(factorial(n)//4):
        sides = []
        for side in ('L', 'U'):
            if e % 2 and ((A % p == 0) != (side == 'L')):
                continue
            if p == 2:
                if side == 'L':
                    ao = A//2 if A % 2 == 0 else A
                    good = (B - (1 << e)*ao) % 8 == 1
                else:
                    bo = B//2 if B % 2 == 0 else B
                    good = ((1 << e)*bo - A) % 8 == 1
            else:
                residue = (B if side == 'L' else -A) % p
                good = (residue in {(x*x) % p for x in range(1, p)}) if direct else pow(residue, (p-1)//2, p) == 1
            if good:
                sides.append(side)
        out.append((p, e, ''.join(sides)))
    return out

for n, A, B, u, v in [(4,2,3,1,1),(5,5,6,1,1),(7,35,1,1,6),(22,4199,42,1,10)]:
    assert B*v*v-A*u*u == 1
    pairs, unit = integral_pairs(A*B)
    assert (A,B) in pairs
    euler = local_choices(n,A,B)
    assert euler == local_choices(n,A,B,direct=True)
    assert all(c for p,e,c in euler)
    print('positive',n,(A,B),'integral witness',(u,v),'local',euler)

n, A, B = 40, 805, 4756609
D = A*B
cf = pell_cf(D)
chak = pell_chakravala(D)
assert cf[:2] == chak[:2]
pairs, unit = integral_pairs(D)
assert (A,B) not in pairs
choices = local_choices(n,A,B)
assert choices == local_choices(n,A,B,direct=True)
assert all(c for p,e,c in choices)
assert isqrt(factorial(n)+1)**2 != factorial(n)+1
print('n40 local choices',choices)
print('n40 allowed integral pairs',sorted(pairs))
print('n40 unit',unit)
print('n40 CF steps',cf[2],'Chakravala steps',chak[2])

# The exclusion only needs this nontrivial descendant certificate, not minimality.
A0, B0 = 509795, 7511
u0 = 59429332046972077566819731
v0 = 489609407511731041655494194
assert A0*B0 == D
assert B0*v0*v0-A0*u0*u0 == 1
assert (2*B0*v0*v0-1, 2*u0*v0) == unit
print('n40 descendant certificate', (A0, B0, u0, v0), 'gap', 1)

# Rational norm and conductor-unit certificate for the principal genus.
z, w = 1983, 32
assert z == 3*661
assert B-A*w*w == z*z
assert B*B-w*w*D == B*z*z > 0
assert B % 2 == z % 2 == 1 and w % 2 == 0
for p, r in [(3, 1), (661, 19)]:
    assert all(p % d for d in range(2, isqrt(p)+1))
    assert (r*r-D) % p == 0
    assert (B+w*r) % p == 0
    assert (B-w*r) % p != 0
    assert B % p != 0 and z % (p*p) != 0
print('n40 rational norm certificate', (B, w, z), 'numerator norm', B*z*z)
print('n40 split ideals', [(3, 1), (661, 19)], 'conductor', 2)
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

## 7. Failed routes and hostile self-review

| Objection or failure mode | Resolution or remaining limitation |
|---|---|
| The odd-prime quadratic tests might omit a condition at `2`, infinity, or an even-valuation block. | L1 supplies the complete dyadic valuation table, real sign condition, every support-prime placement, and off-support unit-point count. |
| The new test might only repackage a condition already in the baseline. | `n=22` explicitly passes `Q`; two contradictory quartic rows reject it. Its actual integral point shows that factorial placement data are essential. |
| A full local equality `uv=T` might already contain the quartic obstruction. | Correct. That stronger baseline is explicitly not claimed to be surpassed. The baseline here fixes valuations and local solubility, not local unit products. |
| The example might fail only because the factors are reversed. | Both `n=22` allocations have `b>a`. The smaller `n=14` example has this defect and is not the main certificate. |
| The quartic symbol might change with squareclass representative. | It can; L2 uses canonical representatives, and the coupled equation transforms consistently when the coordinates are transported. |
| The ideal argument might confuse the maximal order, the order of conductor `2`, or ordinary and narrow classes. | L5 specifies `Z[√D]` and total positivity. L8 verifies the conductor unit directly for the `n=40` witness. |
| The enormous Pell certificate might require an unproved assertion that it is fundamental. | It does not. L6 shows that any nontrivial upper-class point fixes the unique nontrivial pair. |
| Nonzero `2`-torsion in a class group might already be detected by quadratic characters. | The explicit relation `[b]=−2[I]` places this particular class in `2C`, making all quadratic characters trivial. |
| A detecting character might have to be octic or higher. | This remains possible. No explicit quartic character or normalized Rédei value is claimed for `n=40`. |
| Massey vanishing might mean all defining systems vanish. | It means existence of one vanishing choice. L11 constructs a nonzero alternative at every candidate, including the controls. |
| Absolute vanishing might settle all restricted-ramification or integral problems. | It does not. The no-gain result is limited to the defined absolute products and the specific dihedral lift in L10. |
| A candidate Rédei symbol might be undefined or choice-dependent. | Conditions (22), the real place, and the permitted minimal twists are checked for every evaluated symbol. The canonical-looking triples at `n=4,5` are explicitly rejected as undefined. |
| Agreement of two programs might prove the infinite conjecture. | Only their stated finite outputs are cross-checked. The infinite statements have separate proofs; the Brown classification is not among them. |

**Strongest remaining objection.** Neither positive mechanism controls all factorial squareclasses for growing `n`. The simple character screen has the proved `(D,1)` survivor family in L4, and the integral ideal test always permits `(D,1)` by Pell's equation. Exact ordering and factorial coefficient constraints must therefore still do substantial work. The `n=40` class obstruction also has no established cost advantage over reconstructing its forced factor allocation. These are substantive gaps between the present restrictions and a classification proof.

**Next precise lemma to test.** For the explicit `n=40` order and ideal, determine whether

\[
[\mathfrak b]\notin4\mathrm{Cl}^{+}(\mathcal O). \tag{24}
\]

If (24) holds, duality supplies a character of order exactly four detecting `[b]`; construct its cyclic quartic class field with the correct conductor and compute the Artin value. If `[b]∈4C`, determine the least `r` for which its image in `C/2^rC` is nonzero and construct a character of order exactly `2^r`. This would turn the existential higher-character conclusion into a concrete normalized reciprocity certificate. It would still leave the factorial `(D,1)` branch and uniform exclusion problem unresolved.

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
| Delivery mode | The initial manuscript was delivered without remote writes. The owner subsequently authorized a checkpoint commit and push on the assigned branch, further research, a final commit and push, and a pull request. This revision is the checkpoint prepared for that authorized delivery; its remote commit and ref are verified separately after creation. |
| Workspace instructions | The supplied user instructions and fetched project `AGENTS.md` were read. The referenced `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were unavailable; the corresponding `/workspace` paths were also absent. Their contents were not inferred. |
| Required source reading | `README.md`, `ai/DIGEST.md`, `ai/P.md`, relevant `INDEX.md` entries, all four requested starting files, and relevant `claims.sql` records were read at the base. |
| Referenced proof inspection | Read `lean/Brocard/Side/FactorialCoreNorms.lean`, `lean/Brocard/Modular/CharacterRows.lean`, and the relevant `branches/A-arithmetic.md` passages. Registry verification statuses were distinguished from locally rerun verification. |
| Source integrity | Local bytes of the ten initial source files were checked against GitHub's returned Git blob SHA-1 values after removing a transport-added final newline. All ten matched. |
| Exact arithmetic | Experiments A, B, C completed successfully; all decisions use integers, finite fields, or exact ideal identities. |
| Independent finite methods | Per-candidate screen counts agree by two methods on `4..50`; direct square roots agree with exact allocation on the finite Brown list; Rédei controls agree by characters and polynomial roots; the `n=40` unit agrees by continued fractions and Chakravala. |
| Deliverable replay | All three complete Python blocks were extracted from this manuscript and rerun successfully, including again before the authorized checkpoint on 2026-12-12 with Python 3.12.16. Their standard outputs matched the three printed output blocks exactly. The two displayed `n=22` allocations were also independently checked for product and ordering. |
| Hostile review | Separate AI agents reviewed the quartic certificate, the local baseline, the no-gain arguments, and the order/conductor/genus proof. No independent human review has occurred. |
| Project checker | `python3 -I scripts/check.py` was not run: shell clone failed because GitHub authentication was unavailable, and a full repository checkout is absent. The checker entry point was read through the connector; it requires `src/brocard_tools/check.py` and the repository data. The connector delivery does not substitute for this project check. |
| Owner workspace checker | `python3 tools/check.py` was not run: the owner workspace was unavailable. |
| Lean | No new Lean source was written. No pinned Lean build or axiom audit was run. No PRO-05 claim is labeled formalized. |
| Unrun work | A concrete detecting higher class character for `n=40`, minimal character order, class-field polynomial, and tests beyond the stated input range were not established. |

No official claim IDs, database rows, digests, shared indexes, or Lean registration files were changed. Temporary labels `PRO-05-L1` through `PRO-05-L12` are for integration review only. The artifact and its runnable code are the complete requested deliverable.

## References

**[R1]** Bjorn Poonen (2006), *Lectures on rational points on curves*, March 5, 2006 version, author-hosted lecture notes, Theorem 2.7.1, Definition 2.7.2 and subsequent discussion, pp. 35–36. [Author PDF](https://math.mit.edu/~poonen/papers/curves.pdf). These are explicitly draft notes; the cited statement is the classical Hasse–Minkowski theorem for conics. The relevant pages were read.

**[R2]** Franz Lemmermeyer (2003), *Higher Descent on Pell Conics I. From Legendre to Selmer*, arXiv:math/0311309, Theorem 3.3 and its proof, pp. 6–7. [arXiv](https://arxiv.org/abs/math/0311309), [PDF](https://arxiv.org/pdf/math/0311309). The cited discussion presents the historical Dirichlet descendant result. The order/parity specialization in L6 is proved here rather than assumed from a differently normalized equation.

**[R3]** Franz Lemmermeyer (2003), *Higher Descent on Pell Conics III. The First 2-Descent*, arXiv:math/0311310, §6, pp. 14–17, especially Theorem 6.4 and Theorem 6.7. [arXiv](https://arxiv.org/abs/math/0311310), [PDF](https://arxiv.org/pdf/math/0311310). The maximal-order normalization and the discriminant restrictions of the quartic theorem were checked.

**[R4]** Yonatan Harpaz and Olivier Wittenberg (2023), *The Massey vanishing conjecture for number fields*, **Duke Mathematical Journal** 172(1), 1–41. DOI [10.1215/00127094-2022-0004](https://doi.org/10.1215/00127094-2022-0004). [arXiv:1904.06512](https://arxiv.org/abs/1904.06512). Theorem 1.3, Proposition 2.2, Corollary 2.3 and Remark 2.4; arXiv v2 PDF pp. 3 and 5. The theorem and the defining-system qualification were read.

**[R5]** J. S. Milne (2020), *Class Field Theory*, version 4.03, August 6, 2020, Chapter V, §§3 and 5; in particular the reciprocity and existence theorems, V.5.3 and V.5.5. [Author PDF](https://www.jmilne.org/math/CourseNotes/CFT.pdf). Used for the class-field interpretation of the independently proved ideal criterion, not for the integer exclusion certificate itself.

**[R6]** Peter Stevenhagen (2022; first online 2021), *Rédei reciprocity, governing fields, and negative Pell*, **Mathematical Proceedings of the Cambridge Philosophical Society** 172(3), 627–654. DOI [10.1017/S0305004121000335](https://doi.org/10.1017/S0305004121000335). [arXiv:1806.06250](https://arxiv.org/abs/1806.06250). Definitions 7.5–7.8, Lemma 7.7, Theorem 7.9 and Corollary 8.2, arXiv v3 pp. 17–23. The admissibility, dyadic normalization, twisting and symmetry statements were read.

**[S1] Pinned repository material.** [AGENTS.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/AGENTS.md); [README.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/README.md); [ai/DIGEST.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/DIGEST.md); [ai/P.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/P.md); [INDEX.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/INDEX.md); [claims.sql](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql).

**[S2] Closest repository branches and proof sources.** [B-modular.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/B-modular.md); [B-local-power-audit.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/B-local-power-audit.md); [N-factorial-norm-sieve.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/N-factorial-norm-sieve.md); [ai/N4.69.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/N4.69.md); [A-arithmetic.md](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/A-arithmetic.md); [FactorialCoreNorms.lean](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/lean/Brocard/Side/FactorialCoreNorms.lean); [CharacterRows.lean](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/lean/Brocard/Modular/CharacterRows.lean).
