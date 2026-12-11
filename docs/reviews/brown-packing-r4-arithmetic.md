# Brown packing, round 4: arithmetic review

Date: 2026-12-10. Baseline: `1b9187c444631a7887f18b80a284ffe490832830`.

This report is unconditional. It does not use abc, the December announcement,
an effective-prime theorem, or an unproved distribution assumption. The source
inputs inspected were A1/A3 in `claims.sql` and their elementary arguments in
`branches/A-arithmetic.md`. No other agent's draft or checkout was read. The
agreement-product argument was developed first; the coordinator subsequently
requested the general gcd-square identity and its auxiliary Lean draft.

The repository's `AGENTS.md` was read. Its referenced files
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` are absent from this
environment. The user's explicit unconditional scope overrides the repository's
standing research hypotheses.

## 1. Exact setup and two different meanings of distinctness

Let integers `4 <= N <= U` be fixed, and put

\[
 M=M_N=N!/4,\qquad M_i=i!/4,\qquad K_i=i!/N!.
\]

For each Brown index `i` in `[N,U]`, let `m_i` be the positive integer satisfying
`m_i^2=i!+1`. It is odd. Write

\[
 a_i=(m_i-1)/2,\qquad
 x_i^+=(m_i-1)/2=a_i,\qquad
 x_i^-=(-m_i-1)/2=-a_i-1.
\]

Both signed roots are integers, neither is zero, and

\[
 x_i^\epsilon(x_i^\epsilon+1)=M_i.
 \tag{1}
\]

All the *integers* `x_i^epsilon` are distinct. At a fixed index, the two roots
differ by `m_i>0`. At different indices, equality of the roots would imply
equality of their products in (1), hence equality of the factorials. Factorial
is strictly increasing on integer indices at least 2.

This does **not** establish that their encoded rows below are distinct. A finite
counterexample is given in Section 8. No packing proof may silently substitute
distinct integers for distinct encoded rows.

The common modulus must divide every `M_i`. Thus `N` is a lower endpoint, not an
arbitrary centre of an interval extending to indices below `N`. For a symmetric
interval around some centre, replace the baseline by its integer lower endpoint.

## 2. Binary block assignments, including the full power of two

For each prime `p <= N`, let

\[
 e_p=v_p(M),\qquad q_p=p^{e_p}.
\]

In particular,

\[
 e_2=v_2(N!)-2\geq1.
\]

For a signed root `u`, consecutive integers `u,u+1` are coprime, including when
they are negative. Since `M | u(u+1)`, exactly one of

\[
 q_p\mid u,\qquad q_p\mid u+1
\]

holds. Define its bit `b_p(u)` to be 0 in the first case and 1 in the second.
The entire prime power goes to one side. This is the exact A1/A3 split applied
to the common modulus.

This definition works without an exception at `p=2`. It is preferable to coding
`m_i` by the residues `+1,-1` modulo `q_2`, since these residues coincide when
`q_2=2`. The correct equivalent statement in the square-root variable is

\[
 2u+1\equiv 1\pmod{2q_2}\quad\hbox{or}\quad
 2u+1\equiv-1\pmod{2q_2}.
\]

The two roots at one index give complementary bits at every prime, because
`-u-1` exchanges the roles of `u` and `u+1`.

## 3. Exact agreement and disagreement identities

For any two roots `u,v` satisfying `M | u(u+1), v(v+1)`, define

\[
 G=\prod_{b_p(u)=b_p(v)}q_p,
 \qquad D=\prod_{b_p(u)\ne b_p(v)}q_p=M/G.
\]

Then, with gcd understood to be nonnegative,

\[
 \boxed{G=\gcd(M,u-v),\qquad D=\gcd(M,u+v+1).}
 \tag{2}
\]

Proof: if the bits agree, `u-v` is zero modulo `q_p`, whereas `u+v+1` is
congruent to 1 or -1 modulo `q_p`. If the bits differ, these roles reverse.
Consequently each full block occurs in exactly the stated gcd. This proves
equality, not only divisibility, and includes `q_2`.

For different Brown indices `i<j`, put `u=x_i^epsilon`, `v=x_j^delta`. Then

\[
 u-v=(\epsilon m_i-\delta m_j)/2,
 \qquad u+v+1=(\epsilon m_i+\delta m_j)/2.
\]

Both integers are nonzero. Thus

\[
 \begin{array}{c|cc}
 &G\text{ upper bound}&D\text{ upper bound}\\ \hline
 \epsilon=\delta &(m_j-m_i)/2&(m_j+m_i)/2\\
 \epsilon=-\delta &(m_j+m_i)/2&(m_j-m_i)/2
 \end{array}
 \tag{3}
\]

These are simultaneous restrictions, not independent alternatives. Since
`GD=M`, either upper bound also gives the reciprocal lower bound on the other
quantity. For example, when the signs agree,

\[
 \frac{2M}{m_i+m_j}\leq G\leq\frac{m_j-m_i}{2}.
 \tag{4}
\]

At the **same** index, the only distinct roots are `u,-u-1`. Here

\[
 G=\gcd(M,2u+1)=1,\qquad D=M,\qquad u+v+1=0.
 \tag{5}
\]

It would be false to infer `D <= |u+v+1|` in (5). A nonzero target is indispensable
when converting divisibility into an upper bound.

### Uniform endpoint form

Define

\[
 B_U=\frac{\sqrt{U!+1}+\sqrt{(U-1)!+1}}{2}.
 \tag{6}
\]

For different indices in `[N,U]`, the larger is at most `U` and the smaller at
most `U-1`. Therefore both `G,D <= B_U`. For the two distinct roots at one
index, `G=1 <= B_U` separately. Hence **every pair of distinct signed integer
roots has `G <= B_U`**.

If `B_U < M`, this also proves injectivity of the encoding: identical rows would
give `G=M`. This is a sufficient condition, not a necessary one.

For different indices only, put `W=log M` and

\[
 \eta=\frac{\log(B_U^2/M)}{\log M}.
\]

Then

\[
 \boxed{\left|\frac{2\log G}{\log M}-1\right|\leq\eta.}
 \tag{7}
\]

If `eta<0`, the existence of two different indices is already impossible. This
case should not be hidden by describing (7) as a usual nonnegative error bound.
For reference, an exact formula without an extraneous factor of 4 is

\[
 \frac{B_U^2}{M}
 =\frac{U!}{N!}
 \left(\sqrt{1+\frac1{U!}}
       +\frac1{\sqrt U}\sqrt{1+\frac1{(U-1)!}}\right)^2.
 \tag{8}
\]

This is sharper than the simpler height `sqrt(U!+1)`. No asymptotic estimate is
needed for (2)--(8).

## 4. A square divides the scaled difference

Here the hypothesis can be stated entirely over integers. Suppose

\[
 v(v+1)=R u(u+1),\qquad g\mid u,\qquad g\mid v.
\]

Then

\[
 Ru-v=v^2-Ru^2,
 \qquad
 \boxed{g^2\mid Ru-v.}
 \tag{9}
\]

Indeed, write `u=ga`, `v=gb`; the quotient on the right is exactly
`b^2-Ra^2`. This argument needs no coprimality, positivity, or factorial input.
In particular it applies with `g=gcd(u,v)` for signed roots.

If additionally `R>1` and `u != 0`, then

\[
 Ru-v\ne0.
 \tag{10}
\]

For if `v=Ru`, the given equation reduces to

\[
 R(R-1)u^2=0,
\]

which is impossible. The assumptions in (10) matter: `R=1,u=v` gives a zero
target, as does `u=v=0` for any `R`.

For Brown indices `i<j`, take `R=j!/i!>1`. Every one of the two roots at `i` is
nonzero, so (10) applies to all four pairs of roots, without a sign exception.

## 5. All four cells of two assignment rows

For a fixed root pair `u,v`, write

\[
 Q_{ab}=\prod_{b_p(u)=a,\ b_p(v)=b}q_p,
 \qquad a,b\in\{0,1\}.
\]

These four products are pairwise coprime and multiply to `M`. Their diagonal
product is `G=Q_00 Q_11`; their off-diagonal product is `D=Q_01 Q_10`.
Applying (9) to the four pairs `u,-u-1` and `v,-v-1` gives

\[
 \begin{array}{c|c}
 \text{cell square}&\text{nonzero integer it divides, if }i<j\\ \hline
 Q_{00}^2&Ru-v\\
 Q_{01}^2&Ru+v+1\\
 Q_{10}^2&R(u+1)+v\\
 Q_{11}^2&R(u+1)-(v+1)
 \end{array}
 \tag{11}
\]

For example, `Q_01` divides both `u` and `v+1`, so apply (9) to `u,-v-1`.
Changing a target's sign does not change divisibility. All targets in (11) are
nonzero by (10) applied to the appropriate signed pair.

For transparent size bounds, start with the positive roots `a=a_i,b=a_j`, and
set

\[
 F=Ra-b,\qquad H=Ra+b+1.
\]

All four positive targets are

\[
 F,\quad H,\quad H+R-1,\quad F+R-1.
 \tag{12}
\]

Here `F>0`: the increasing function `t(t+1)` on nonnegative integers gives

\[
 (Ra)(Ra+1)-R a(a+1)=R(R-1)a^2>0,
\]

so `b<Ra`. Thus each corresponding cell is bounded by the square root of its
own target in (12), and every cell for every orientation satisfies

\[
 Q_{ab}^2\leq R(a_i+1)+a_j.
 \tag{13}
\]

Two useful exact cross-checks are

\[
 FH=R(R-1)a_i^2,
\]

\[
 (F+R-1)(H+R-1)=R(R-1)(a_i+1)^2.
 \tag{14}
\]

These identities do not imply an extra bound by themselves; all quotients must
still be retained.

### Uniform fourth-root scale bound

Let `T=U!/N!`, and define

\[
 C_{N,U}=
 T\frac{\sqrt{N!+1}+1}{2}
 +\frac{\sqrt{U!+1}-1}{2}.
 \tag{15}
\]

For `N<=i<j<=U`,

\[
 R(a_i+1)+a_j\leq C_{N,U}.
\]

To verify the endpoint choice exactly, put `t=i!`, `s=j!`. The left side is

\[
 \frac{s}{2(\sqrt{t+1}-1)}
 +\frac{\sqrt{s+1}-1}{2},
\]

which decreases with `t` and increases with `s`. Consequently

\[
 \boxed{Q_{ab}\leq\sqrt{C_{N,U}}\quad(a,b\in\{0,1\}).}
 \tag{16}
\]

The exact, orientation-dependent (11)--(13) are stronger than their uniform
replacement (16). The bound (16) controls *one cell*. It does not replace the
sharper direct bound `Q_00 Q_11 <= B_U` on total agreement.

Writing `M=N!/4`, the exact value in (15) has leading size
`sqrt(M) (T+sqrt(T))`. Thus the cell restriction has the fourth-root scale
`M^(1/4) (T+sqrt(T))^(1/2)`. This describes the scale only; the stated theorem is
the exact inequality (16).

## 6. Additional factorial valuations

At the lower actual index `i`, let `u,v` be any signed roots at `i<j`, and let
`d=gcd(u,v)`. Every prime dividing `d` contributes its *entire* block from `M_i`
to `d`. For if `e=v_p(M_i)` and `r=v_p(R)`, the coprime consecutive-factor
identities give

\[
 v_p(u)=e,\qquad v_p(v)=e+r,
\]

whenever `p|d`. In particular `v_p(d)=e`. Let

\[
 R_d=\prod_{p\mid d}p^{v_p(R)}.
\]

Then (9) strengthens to

\[
 \boxed{d^2R_d\mid Ru-v.}
 \tag{17}
\]

When `r>0`, the two terms in `v^2-Ru^2` have valuations `2e+2r` and `2e+r`,
which differ. Therefore the exact valuation is

\[
 v_p(Ru-v)=2e+r\quad(p\mid d,\ p\mid R).
 \tag{18}
\]

When `r=0`, their difference still has valuation at least `2e`, which proves
(17) at all primes. Again, `p=2` requires no exception because the equation is
written with `M_i=i!/4` and consecutive integer factors.

For a baseline cell `Q_00`, the full lower-index gcd `d` may contain additional
primes and higher powers than `Q_00`; only `Q_00 | d` is automatic. Replacing
`d` by `Q_00` in exact valuation claims would lose this distinction.

## 7. A useful single-row balance identity

For a signed root `u` at index `i`, let `A=gcd(M,u)` and `M/A=gcd(M,u+1)`.
There are positive integers `k_0,k_1` with

\[
 |u|=Ak_0,\quad |u+1|=(M/A)k_1,\quad k_0k_1=K_i.
\]

Hence

\[
 \log A-\tfrac12\log M
 =\tfrac12\log K_i-\log k_0
 +\tfrac12\log\frac{|u|}{|u+1|}.
 \tag{19}
\]

In particular

\[
 \left|\log A-\tfrac12\log M\right|
 \leq\tfrac12\log K_i
 +\tfrac12\log\frac{m_i+1}{m_i-1}.
 \tag{20}
\]

This bound applies equally to the two complementary roots. It can be combined
with (3) and (11) if a packing argument needs individual row masses as well as
pairwise agreement. It is not an assumption that the baseline rows are exactly
balanced.

## 8. Boundary example: distinct integers, identical rows

Use `N=5`, `M=30`, and the two supplied Brown examples

\[
 (i,m_i,a_i)=(5,11,5),\qquad (j,m_j,a_j)=(7,71,35).
\]

For the three baseline blocks `2,3,5`, both positive roots have bits

\[
 (1,1,0).
\]

Thus their integers differ, but their rows coincide. Here

\[
 G=M=30=(71-11)/2,
\]

so the upper inequality in (3) is attained. Their negative roots `-6,-36`
also give identical complementary rows. At the smaller baseline `N=4`, the same
two indices likewise collide modulo `M=6`.

Other boundary requirements are: use `N>=4`; treat same-index complements
separately; require a nonzero integer before applying a divisibility size bound;
retain the full `2^(v_2(N!)-2)` block; and use strict `B_U<M`, not `B_U<=M`, for
the stated injectivity certificate.

## 9. Finite replay and auxiliary formal source

Owned replay script:
`scripts/analysis/brown_arithmetic_replay.py`.

Command run:

```text
python scripts/analysis/brown_arithmetic_replay.py --polynomial-radius 200
```

All assertions passed. The separate polynomial sweep checks every admissible
integer pair `-200<=u,v<=200`, deriving `R` from the ratio when `u(u+1)!=0`;
for zero products it checks `-3<=R<=3`. There are 4,215 checked polynomial
triples. Their ordered SHA-256 is

```text
7bc5a9ef092a1781be3d61e8ea536481bbfbc2f6e3bd6062e4a04d82566cf21a
```

The factorial replay uses only the three **explicitly supplied** examples
`(n,m)=(4,5),(5,11),(7,71)`. It checks 16 signed pair/baseline cases and seven
same-index complementary cases. The signed-pair SHA-256 is

```text
7a024ea63d794ff0d055679b889a143973ea3d7a56e5e9339504f0135a527a19
```

The replay checks the gcd identities, the four square divisibilities, nonzero
targets, (14), the valuation strengthening (17)--(18), and the explicit row
collisions. This is finite identity regression, **not new Brown-search
coverage**, and it does not substitute for the proofs above.

The auxiliary source `lean/Brocard/Analytic/FactorialPairGcdR4.lean` contains one
declaration:

```text
Brocard.Analytic.common_factor_sq_dvd_scaled_difference
```

Its header names Claim C9.6. It proves the intended general implication in (9)
by divisibility witnesses and polynomial normalization. It contains no proof
placeholder, but is explicitly an **unverified draft**: the coordinator reports
that the pinned Lean/Lake toolchain and cache are unavailable. No compilation or
formalization claim is made. The larger arithmetic statement intended for C9.1
is a written derivation, not a Lean-verified theorem.
