# PRO-03 — What the binomial Pell hierarchy records, and what it does not

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> Appendix A now extracts eight programs. Section 13.1 distinguishes the one precision example from a whole progression.

## Strongest results and status

**Unconditional fixed-field refinement (PRO-03-L9).** Fix \(n\ge4\),
write \(F=n!\), \(k=\lfloor n/2\rfloor\), and let
\(\beta=A+B\sqrt F\) generate the totally positive units of
\(\mathbb Z[\sqrt F]\). Then \(\gcd(B,F)=1\) if and only if
the following fixed-field realization property holds: for every positive
integer \(M\) supported on primes at most \(n\), infinitely many
integer squares \(S>1\), supported only on primes above \(n\), satisfy
\(S\equiv1\pmod M\), and the modified factorial chain
\(\widetilde C_j=S n!/(j!)^2\) has a common fundamental totally
positive unit with second coordinate exactly \(j!\) in every row.
The quadratic field remains \(\mathbb Q(\sqrt{n!})\), and the first
coordinate can retain \(A\pmod{n!}\). All radicand valuations at
factorial primes are unchanged. The proof, exceptional small-prime
controls, and a sharp sufficient fundamentality bound appear in
Section 13.1. This result uses no baseline analytic or primitivity premise.

This strengthens the initial negative result: retaining the original
field does not remove the finite-local-information obstruction in the
compatible regime. Exact prime support and central-binomial height remain
unpreserved and therefore remain possible sources of a genuine exclusion.
At \(n=10\), the compatible seed is
\(8193151+4301\sqrt{10!}\); its square multiplier already gives a
modified top radicand \(4661647452\), with fundamental coordinate
\(5!=120\), in the original field \(\mathbb Q(\sqrt7)\).

**Original all-index negative result, with a precise scope.** Fix any integer
\(n\ge4\), put \(F=n!\), \(k=\lfloor n/2\rfloor\),
\(L=k!\), and \(C_j=F/(j!)^2\). For every positive integer \(M\)
whose prime divisors are at most \(n\), there are infinitely many integers
\(S>1\), all of whose prime divisors exceed \(n\), for which the modified
radicands \(\widetilde C_j=S C_j\) satisfy all of the following:

1. \(\widetilde C_j\equiv C_j\pmod M\), for every \(1\le j\le k\).
2. \(v_p(\widetilde C_j)=v_p(C_j)\), for every prime \(p\le n\) and every row.
3. \(\widetilde C_j=(j+1)^2\widetilde C_{j+1}\), for \(j<k\).
4. A single unit \(\widetilde m+j!\sqrt{\widetilde C_j}\) is the
   fundamental totally positive unit in **every** order
   \(\mathbb Z[\sqrt{\widetilde C_j}]\).

Thus the exact coordinates \(j!\), simultaneous primitivity, all adjacent
unit-group indices equal to one, every factorial-prime carry valuation,
and any prescribed finite congruence precision of the radicands can
coexist. Their incompatibility cannot prove Brocard in the relaxed class
of radicands having those properties. The construction changes the
quadratic field in general, introduces prime factors above \(n\), and
changes the height. It does **not** refute a method that retains the
exact radicand, its prime support, or a suitable size constraint.
The precise statement and elementary proof are **PRO-03-L1** below.

There is also a negative control inside the actual binomial family:

\[
n=11,\qquad C_5=2772,\qquad
\eta_5=246401+4680\sqrt{2772},\qquad 4680=39\cdot5!.
\]

Every adjacent totally positive unit-group index is one, but \(11\) is
not a Brown index. This disproves sufficiency of equality of all the
groups in the prescribed chain. It does not disprove an additional
exact-valuation test: the excess \(39\) contains the factorial prime
\(3\). See **PRO-03-L6**.

The exact index formula, valid without squarefreeness or coprimality
assumptions on a conductor ratio \(q\), is

\[
\boxed{\rho(q)=\operatorname{lcm}_{p^e\parallel q}
 r_p p^{\max(e-z_p,0)},\quad
 r_p=\min\{r\ge1:p\mid B_r\},\quad z_p=v_p(B_{r_p}).}
\tag{0.1}
\]

Here \(A_r+B_r\sqrt C=\eta^r\) for the fundamental totally positive
unit of \(\mathbb Z[\sqrt C]\). The index equals \(\rho(q)\) for
the suborder \(\mathbb Z[q\sqrt C]\). In the factorial hierarchy,
all adjacent indices equal one if and only if \(L\mid B_1\). Under
top-order primitivity, the exact coordinate condition is \(B_1=L\). The unrestricted
Brown criterion, not assuming primitivity at the largest order, is
\(B_{\rho(L)}=L\). These statements are **PRO-03-L2** and
**PRO-03-L4**; their classical ingredients are not claimed as new.

**What this changes for Brocard.** It identifies a specific loss of
information in the hierarchy and supplies controls against attempts to
recover equality from divisibility. It also isolates exact first-return depth, gives finite support
certificates, and records the uniform enlargement consequence already
implicit in V1.8. The latter covers every integral factorial row, including
permissible rows beyond the prescribed half-factorial endpoint.
It proves neither finiteness of Brown indices nor the classification
\(\{4,5,7\}\), and it supplies no new Brown index or enlarged numerical
exclusion range.

All deductions originating in this manuscript are **AI deductions,
candidates pending independent human mathematical review**. Separate AI
agents checked the principal constructions and the local lifting
arguments, but this is not human review or formal verification. No
ordinary abc conjecture, GRH, announced theorem, effective conjecture,
or other unproved mathematical input is used in the main results.

**Identification.** Assignment PRO-03; date 2026-12-12; model as exposed
in the session: **GPT-6 Astra Pro**. The owner supplied
`gpt-6-astra-pro` for Git attribution in the authorized continuation.
The runtime deployment identifier was not independently exposed.
Both the requested base and the observed live `main` tip were
`d3214ab3cca2a42008a472f947825ba8df06fa7b`. The initial manuscript-only
phase was followed by explicit authorization to commit and push this
report, continue the research, and open a pull request.
Branch: `research/pro-03-binomial-pell`.
Only tracked path: `docs/research/2026-12-12-pro-03-binomial-pell.md`.
The initial checkpoint was published and its branch ref was read back
at `9b333ca651cf9ac48946a8fe5a225866dbf78c5b`. This revision adds the
continued research. The owner explicitly approved the integration
author name `glorpware`; the base author was named `glorpy`, with the
same email. Detailed access and check records appear in Section 12.

## 1. Definitions and elementary structure

A **Brown index** is a positive integer \(n\) for which
\(n!+1=m^2\) for some positive integer \(m\). Directly,
\(4!+1=25\), \(5!+1=121\), and \(7!+1=5041\).
The cases \(n=1,2,3\) give \(2,3,7\), respectively, and are not
squares. Throughout the mathematical development, \(n\ge4\).

Set

\[
 F=n!,\qquad k=\lfloor n/2\rfloor,\qquad L=k!,\qquad
 C=C_k=\frac{F}{L^2},\qquad q_j=\frac{L}{j!}.
\tag{1.1}
\]

These are integers because \((j!)^2\mid(2j)!\mid n!\) for
\(j\le k\). Also

\[
C_j=q_j^2 C,\quad
C=\begin{cases}\binom{2k}{k},&n=2k,\\
(2k+1)\binom{2k}{k},&n=2k+1.
\end{cases}
\tag{1.2}
\]

A prime in \((n/2,n]\), supplied by Bertrand's postulate, occurs to
exponent one in \(n!\); it does not divide \(j!\). Hence every
\(C_j\) is nonsquare. All the orders

\[
\mathcal O_j=\mathbb Z[\sqrt{C_j}]
=\mathbb Z[q_j\sqrt C]
\]

belong to the same real quadratic field, and
\(\mathcal O_1\subseteq\cdots\subseteq\mathcal O_k\).
The additive order index is
\([\mathcal O_{j+1}:\mathcal O_j]=j+1\). An additive order index is
not in general the corresponding unit-group index.

For an order \(\mathcal O\), let \(E^+(\mathcal O)\) denote its
units positive in both real embeddings. Such units have norm \(+1\).
Classical Pell theory gives
\(E^+(\mathbb Z[\sqrt C])=\langle\eta\rangle\), where
\(\eta=a+b\sqrt C>1\) is unique and \(a,b\) are positive integers.
The term **fundamental** always has this specified-order, norm-one
meaning. It does not mean the least positive-real unit of either norm,
and it does not implicitly refer to the maximal order.

For completeness, once a least positive norm-one unit \(\eta>1\)
exists, generation is elementary. Given another positive unit \(u>1\),
choose \(r\ge0\) with \(\eta^r\le u<\eta^{r+1}\). The unit
\(u\eta^{-r}\) lies in \([1,\eta)\), so minimality forces it to be
one. Existence and computation by continued fractions are standard
Pell theorems; see Conrad, *Pell's Equation, I*, Theorem 5.3, pp. 6–7,
and Stoll (2006), Section 21 [E1–E2].

For fixed \(C\), positive solutions are strictly ordered by their
second coordinate: \(a=\sqrt{1+Cb^2}\) and
\(a+b\sqrt C\) both strictly increase with \(b>0\).
This elementary fact will certify fundamental units by excluding
smaller coordinates.

### Conductors and the maximal-order conversion

Write \(F=Ds^2\), with \(D>1\) squarefree, and
\(f_j=s/j!\). If

\[
\delta=\begin{cases}2,&D\equiv1\pmod4,\\1,&D\equiv2,3\pmod4,
\end{cases}
\]

then the conductor of \(\mathcal O_j=\mathbb Z[f_j\sqrt D]\)
in the maximal order is \(\delta f_j\). Consequently consecutive
conductors have ratio \(j+1\), including all repeated prime factors.
For a step \(\mathbb Z[q\sqrt C]\subset\mathbb Z[\sqrt C]\),
the relative conductor ideal is \(q\mathbb Z[\sqrt C]\).
Indeed an element \(a+qb\sqrt C\) of the smaller order remains in
that order after multiplication by \(\sqrt C\) exactly when \(q\mid a\).

## 2. Comparison with the pinned baseline

The following statuses were read from `claims.sql` at the pinned base;
they are repository statuses, not new verification claims by this
manuscript. The corresponding proofs were read where indicated.

| Existing result | Recorded status and scope | Relationship to PRO-03 |
| --- | --- | --- |
| V1.1 and V1.9, [B1] | `formalized`: binomial-coordinate identity and odd Legendre quotients | The starting identities and carry data are already present. They are rederived below for self-containment. |
| V1.5, [B1] | `derived`: for \(n\ge100\), \(W_C^2>4n!\) forces a Brown unit to be fundamental in \(\mathbb Z[\sqrt C]\) | Dividing the radicand by a square while preserving its prime support does not change this support test. Such an operation is not claimed as additional eventual progress. |
| V1.6–V1.7, [B1] | V1.6 `computed`; V1.7 `derived`: the exact fundamental-coordinate criterion holds for \(4\le n\le10^7\), and separately for all sufficiently large \(n\) | There is no explicit onset for the asymptotic range. The two ranges must not be joined into a claim covering every \(n\ge4\). The ten-million experiment was not rerun here. |
| V1.8, [B1] | `derived`: almost every intermediate conductor forces primitivity; its proof identifies many primes obstructing membership of a square root | L11 extracts the stronger uniform support-deletion conclusion already implicit in that proof. It is not presented as an independent improvement. |
| V1.13–V1.15, [B2] | V1.13–14 `heuristic`, V1.15 `computed`: another explicit support conductor and finite greedy-conductor checks | These are different orders; the effective cutoff there is not an effective cutoff for V1.7. |
| R4.21 and R4.23, [B3] | `derived`: conductor gluing and exact coefficient at the first return | The return-index versus excess-coefficient distinction is already present. Our index formula specializes it to the entire factorial chain and makes the precise divisibility criterion explicit. |
| A6.48–A6.49, [B4] | `derived`: local ranks, exact depths, and late conductor growth | Prime-power lifting and an exact-depth obstruction are established baseline methods, not a new general theory here. |
| A6.67, [B5] | `derived`: for \(n\ge5\), the complete factorial-smooth conductor profile is determined by the internal valuations of one fundamental coefficient | A stronger existing obstruction to treating deeper internal tests as independent. Its \(n=4\), \(p=3\) exception is essential. |
| A6.75–A6.76, [B6] | `heuristic`: external prime-power and mixed-conductor profiles | The database does not permit treating these unreviewed written arguments as already established project theorems. They are not needed for our main result. |
| R4.12, [B7] | `formalized`: arbitrarily high Pell returns preserve fixed finite congruences and internal valuations, with a nonsolution at \(n=10\) | Its periodic construction returns to the seed coefficient 4301. PRO-03-L9 instead normalizes that coefficient to one at arbitrary factorial-prime precision, absorbs it into the radicands, and proves common fundamentality with exact factorial coordinates in the same field. |

In V1.5, \(W_C=\prod_{p\mid C}p^{v_p(n!)}\). V1.4 gives
\(\log W_C/\log(n!)\to\log2\) for the binomial radicand; the
baseline uses this to obtain eventual primitivity. That analytic premise
is **not needed** in PRO-03-L1, L2, L3, L4, L5, L6, L9, or L10.
The later asymptotic consequences in L11 explicitly identify their
baseline dependence; no effective onset is inferred. Whenever a
consequence below assumes that a Brown unit is fundamental at the top,
the assumption is explicit. V1.7 supplies it only in its stated ranges.

The closest external general results are the change-of-order unit and
class-group sequence of Kopp and Lagarias (2025), Theorem 6.5 [E3], and
Lucas valuation formulas of Sanna (2016), Theorem 1.5 and Corollaries
1.6–1.7 [E4]. The relevant elementary specialization is proved in
Section 4, including the dyadic and ramified-three qualifications.
No priority claim is made for any part of this manuscript.

## 3. Exact information in the whole hierarchy

### PRO-03-L2 — Endpoint membership and the first exact return

Let \(n\ge4\) and use (1.1). Let
\(\eta=a+b\sqrt C>1\) generate \(E^+(\mathcal O_k)\), and write

\[
\eta^r=A_r+B_r\sqrt C,\qquad
\rho(d)=\min\{r\ge1:d\mid B_r\},\qquad \rho(1)=1.
\tag{3.1}
\]

Then the following statements hold unconditionally.

1. \(E^+(\mathcal O_j)=\langle\eta^{\rho(q_j)}\rangle\), and

   \[
   [E^+(\mathcal O_{j+1}):E^+(\mathcal O_j)]
   =\frac{\rho(q_j)}{\rho(q_{j+1})}.
   \tag{3.2}
   \]

2. All adjacent unit-group indices are one if and only if
   \(L\mid b\). In that event the generator common to every row has
   row-\(j\) coordinate \((b/L)j!\).

3. A Brown solution exists if and only if

   \[
   \boxed{B_{\rho(L)}=L.}
   \tag{3.3}
   \]

4. If the Brown unit is fundamental in \(\mathcal O_k\), then all
   adjacent indices are one and \(b=L\). Conversely, \(b=L\)
   immediately gives a Brown solution.

**Proof.** An element \(A+B\sqrt C\) belongs to
\(\mathbb Z[d\sqrt C]\) exactly when \(d\mid B\). For a norm-one
unit, membership also puts its inverse \(A-B\sqrt C\) in that order.
Reduction modulo \(d\) maps \(\eta\) into the finite group
\((\mathbb Z[T]/(T^2-C,d))^\times\). Scalar units form a subgroup.
The exponents returning to scalars therefore form a subgroup of
\(\mathbb Z\), equal to \(\rho(d)\mathbb Z\); it is nonzero
because the finite group is finite. This proves the generation formula.
Since \(q_j=(j+1)q_{j+1}\), the corresponding subgroups are nested,
and their cyclic index is the quotient in (3.2).

Multiplying all adjacent indices telescopes to \(\rho(L)\).
They are positive integers, so they all equal one exactly when
\(\rho(L)=1\), equivalently \(L\mid b\). In that case
\(b/q_j=(b/L)j!\), proving the coordinate assertion.

The fundamental unit of \(\mathcal O_1=\mathbb Z[\sqrt F]\) is

\[
\eta^{\rho(L)}=A_{\rho(L)}+R\sqrt F,
\qquad R=\frac{B_{\rho(L)}}L\in\mathbb Z_{>0}.
\tag{3.4}
\]

If \(R=1\), its norm gives \(A_{\rho(L)}^2-F=1\). Conversely,
a Brown unit \(m+\sqrt F\) has the smallest possible positive
integral second coordinate, namely one. It is therefore fundamental
in \(\mathcal O_1\), so it must equal (3.4), giving \(R=1\).
The last assertion follows by taking the top-order generator itself.
\(\square\)

This proof does not assume V1.7. Outside the ranges where top-order
primitivity is established, a Brown unit could a priori be a proper
power in \(\mathcal O_k\); (3.3) remains valid. It would be an error
to replace (3.3) everywhere by \(b=L\) without a primitivity argument.

### Which simultaneous local congruences are forced?

For a fixed top-order unit \(A+B\sqrt C\), membership in **all** the
orders is exactly the single condition

\[
L\mid B
\quad\Longleftrightarrow\quad
v_p(B)\ge v_p(k!)\quad\text{for all primes }p\le k.
\tag{3.5}
\]

The intermediate membership conditions are \(q_j\mid B\), and
each \(q_j\) divides \(L=q_1\). Thus they add no further membership
condition after the smallest-order condition. If \(B=LR\), the norm
equation becomes

\[
A^2-FR^2=1.
\tag{3.6}
\]

Writing \(e_p=v_p(F)\), this implies, for every odd \(p\le n\),
\(A\equiv\pm1\pmod{p^{e_p}}\). At two, since \(e_2\ge3\),
it implies \(A\equiv\pm1\pmod{2^{e_2-1}}\). For odd primes
this follows because \(\gcd(A-1,A+1)\mid2\); at two, the two even
neighbors have valuations one and at least \(e_2-1\).
These are precisely consequences of substituting \(B=L\) in the
target norm equation, with equality weakened to \(B=LR\).

No claim is made that the successive indices are useless to compute.
For example a nontrivial index contradicts a separately established
top-order primitivity premise. The point is narrower: repeated
membership of the same unit supplies divisibility; it does not determine
the excess \(R\). The exact height in (3.4) is still missing.

## 4. Exact indices at composite conductor ratios

### PRO-03-L4 — Prime-power lifting after the first scalar return

Let \(C>1\) be any nonsquare integer, let
\(\eta=a+b\sqrt C>1\) be the fundamental totally positive unit in
\(\mathbb Z[\sqrt C]\), and use (3.1). For a prime \(p\), set
\(r_p=\rho(p)\) and \(z_p=v_p(B_{r_p})\ge1\). Then, for all
positive integers \(r,e,d\),

\[
v_p(B_r)=
\begin{cases}
0,&r_p\nmid r,\\
z_p+v_p(r/r_p),&r_p\mid r,
\end{cases}
\qquad
\rho(p^e)=r_p p^{\max(e-z_p,0)},
\tag{4.1}
\]

\[
\rho(d)=\operatorname{lcm}_{p^e\parallel d}\rho(p^e),
\qquad
[E^+(\mathbb Z[\sqrt C]):E^+(\mathbb Z[d\sqrt C])]=\rho(d).
\tag{4.2}
\]

The empty least common multiple equals one. The assertions do not
require \(p\nmid2C\), squarefree \(C\), or coprimality of \(d\)
with any conductor.

**Proof of the lifting step.** Suppose \(U=X+Y\sqrt C\) has norm
one and \(p\mid Y\). Then \(p\nmid X\). For \(p\nmid t\),
the coefficient of \(\sqrt C\) in \(U^t\), divided by \(Y\), is
\(tX^{t-1}\pmod p\), so its valuation is zero.
For odd \(p\), the coefficient in \(U^p\) is

\[
pX^{p-1}Y+
\sum_{\substack{3\le h\le p-2\\h\text{ odd}}}
\binom ph X^{p-h}Y^hC^{(h-1)/2}
+Y^pC^{(p-1)/2}.
\tag{4.3}
\]

The first term has valuation \(1+v_p(Y)\). Every middle term has
strictly larger valuation, as does the last, since
\(p\,v_p(Y)>1+v_p(Y)\) for \(p\ge3\), \(v_p(Y)\ge1\).
Thus a \(p\)-th power raises the valuation exactly by one.
For \(p=2\), \(X\) is odd and the doubled coefficient is \(2XY\),
which again raises the valuation exactly by one. Factoring an exponent
into a \(p\)-coprime part and a power of \(p\) proves

\[
v_p([\sqrt C]U^t)=v_p(Y)+v_p(t).
\tag{4.4}
\]

The subgroup argument in Section 3 gives \(p\mid B_r\) exactly when
\(r_p\mid r\). Apply (4.4) to \(U=\eta^{r_p}\) to obtain (4.1).
The Chinese remainder theorem, or just simultaneous divisibility by
the prime powers of \(d\), gives the least common multiple in (4.2).
The unit-index statement was proved in Section 3. \(\square\)

The sequence \(B_r/b\) is the Lucas sequence
\(U_0=0,U_1=1,U_{r+2}=2aU_{r+1}-U_r\). Thus (4.1) is a
Pell specialization of the valuation theory in Sanna [E4]. The
baseline [B4, Section 2] already proves the same lifting mechanism in
its squarefree-order notation. The value here is the precise application
to every nonsquare radicand and every adjacent factorial ratio, rather
than a claim of a new general lifting theorem.

### Initial ranks, repeated factors, and the exceptional prime three

For odd \(p\nmid C\), the norm-one group of
\(\mathbb F_p[T]/(T^2-C)\) is cyclic of order
\(p-(C/p)\); its scalar norm-one subgroup is \(\{1,-1\}\).
Therefore

\[
r_p\mid\frac{p-(C/p)}2.
\tag{4.5}
\]

If \(p\mid C\), the residue algebra has \(T^2=0\), and
\(a\equiv\pm1\pmod p\). Expanding \((a+bT)^r\) gives
\(a^r+ra^{r-1}bT\). Consequently \(r_p=1\) if \(p\mid b\),
and \(r_p=p\) otherwise.

When \(p\mid C\), \(p\nmid b\), and \(p\ge5\), the first
term in the coefficient of \(\eta^p\) has valuation one and all
remaining terms have valuation at least two, so \(z_p=1\).
At \(p=3\), however,

\[
B_3=b(4a^2-1)=b(3+4Cb^2).
\tag{4.6}
\]

Cancellation is possible if \(v_3(C)=1\). Explicitly,

\[
(4+\sqrt{15})^3=244+63\sqrt{15},\qquad
\rho(3)=\rho(9)=3,\quad \rho(27)=9.
\tag{4.7}
\]

This refutes the unqualified rule “a ramified prime always has
\(\rho(p^e)=p^e\).” If \(v_3(C)\ge2\) and \(3\nmid b\),
(4.6) does instead give \(z_3=1\).

Repeated factors and shared factors of ranks cannot be suppressed.
For \(\eta=3+2\sqrt2\),

\[
\rho(3)=2,\quad \rho(9)=6,\quad \rho(4)=2,\quad
\rho(36)=\operatorname{lcm}(6,2)=6.
\tag{4.8}
\]

Replacing a conductor ratio by its radical loses information; multiplying
the prime-power ranks also gives a wrong answer in (4.8).

### The dyadic formula

The integer-basis formula at two is

\[
(r_2,z_2)=
\begin{cases}
(1,v_2(b)),&2\mid b,\\
(2,1+v_2(a)),&2\nmid b.
\end{cases}
\tag{4.9}
\]

Indeed \(B_2=2ab\) is even. If \(b\) is odd, the first return is
two; if \(b\) is even, it is one. Formula (4.1) now handles every
power of two. For instance \(8+3\sqrt7\) has ranks
\(2,2,2,2,4\) at moduli \(2,4,8,16,32\). A long initial plateau
is compatible with an entirely elementary Pell unit.

### Norm minus one and half-integral units

If \(\theta>1\) generates the full unit group modulo signs and
\(N(\theta)=-1\), then the totally positive generator is
\(\theta^2\). If the least exponent returning \(\theta\) to a
suborder is \(e\), the index of the totally positive groups is
\(e/\gcd(e,2)\), not necessarily \(e\).
For \(\mathbb Z[2\sqrt2]\subset\mathbb Z[\sqrt2]\),
\(1+\sqrt2\) returns first at exponent two, while the totally
positive generator \(3+2\sqrt2\) already belongs to both orders.
The totally positive index is one.

For \(D\equiv1\pmod4\), use
\(\omega=(1+\sqrt D)/2\) in the maximal order. If
\(\eta^r=A_r+B_r\omega=(x_r+y_r\sqrt D)/2\), then
\(B_r=y_r\), and membership in \(\mathbb Z[f\sqrt D]\)
requires \(2f\mid y_r\). Merely imposing \(f\mid y_r\) is
wrong. At \(D=5\),

\[
\frac{3+\sqrt5}{2},\quad
\left(\frac{3+\sqrt5}{2}\right)^2=\frac{7+3\sqrt5}{2},\quad
\left(\frac{3+\sqrt5}{2}\right)^3=9+4\sqrt5.
\tag{4.10}
\]

The first return to \(\mathbb Z[\sqrt5]\) is three. Formula
(4.9) applies only after converting to an integer-coefficient generator
of the specified order. At \(n=6\), the relevant top order is
\(\mathbb Z[\sqrt{20}]\), whose generator is \(9+2\sqrt{20}\).

## 5. Carry data and artificial chains preserving finite precision

### PRO-03-L5 — Exact carry identities, both parities

For every prime \(p\),

\[
c_p:=v_p(C)=\sum_{a\ge1}
\left(\left\lfloor\frac n{p^a}\right\rfloor
-2\left\lfloor\frac k{p^a}\right\rfloor\right)
=\sum_{a\ge1}\left(\left\lfloor\frac n{p^a}\right\rfloor\bmod2\right).
\tag{5.1}
\]

**Proof.** Count the multiples of each \(p^a\) in a factorial to
obtain Legendre's formula. Integer divisions commute, so
\(\lfloor k/p^a\rfloor=\lfloor\lfloor n/p^a\rfloor/2\rfloor\).
Subtracting twice this integer quotient leaves its parity. All sums
are finite. \(\square\)

For even \(n=2k\), \(c_p\) counts the carries when adding \(k+k\)
in base \(p\). For odd \(n=2k+1\), one must add \(v_p(2k+1)\)
to the carry count for \(\binom{2k}{k}\). For example, at \(n=7\),
the prime \(7\) divides \(C=140\), although it contributes no carry
to the addition \(3+3\) in base seven. Formula (5.1) handles this
automatically. This is the classical Legendre/Kummer framework; see
Granville [E5].

At two, both parities give

\[
v_2(C)=s_2(k)>0,
\tag{5.2}
\]

where \(s_2(k)\) is the number of ones in the binary expansion of
\(k\). Indeed \(v_2(k!)=k-s_2(k)\), obtained by summing the binary
digits in Legendre's formula, and \(s_2(2k)=s_2(k)\). The extra
factor \(2k+1\) is odd. In particular \(C\) is even.

### PRO-03-L3 — A fundamental unit with any prescribed second coordinate

For arbitrary positive integers \(L,t\), define

\[
D_t=t^2L^2+2t,\qquad M_t=tL^2+1.
\tag{5.3}
\]

Then \(D_t\) is nonsquare and the fundamental positive norm-one
solution of \(x^2-D_ty^2=1\) is exactly \((M_t,L)\).

**Proof.** We have
\((tL)^2<D_t<(tL+1)^2\), since \(2t<2tL+1\).
Direct substitution gives \(M_t^2-D_tL^2=1\). For \(1\le y<L\),

\[
(tLy)^2<D_ty^2+1<(tLy+1)^2;
\tag{5.4}
\]

the difference between the rightmost square and the middle integer
is \(2ty(L-y)>0\). Thus no smaller second coordinate is possible.
Monotonicity of positive units proves fundamentality. \(\square\)

Taking \(L=k!\) and
\(D_{t,j}=D_t(L/j!)^2\) gives an arbitrarily long factorial-scaled
chain in which the same fundamental unit has exact coordinate \(j!\)
in every row. Each order contains the top fundamental generator, so
all their totally positive groups coincide. Already \(t=1\) is an
explicit infinite negative control against a purely structural exclusion.

### PRO-03-L1 — Full finite-precision realization at factorial primes

Fix \(n\ge4\) and a positive \(n\)-smooth integer \(M\), meaning
that every prime divisor of \(M\) is at most \(n\). There are
infinitely many distinct pairs \((S,\widetilde m)\) satisfying all
four properties in the opening statement, with \(S>1\) and
\(\gcd(S,F)=1\).

**Proof.** Put

\[
A=F/4,\qquad N=\operatorname{lcm}(M,\operatorname{rad}(F)),
\qquad f(X)=AX^2+X-1.
\tag{5.5}
\]

Every prime \(p\le n\) divides \(A\): this is immediate at odd
primes, and \(8\mid F\) handles two. Modulo each \(p\mid N\),
the polynomial \(f\) has the unique root \(1\), and
\(f'(X)=2AX+1\equiv1\pmod p\).

Here is the lifting argument explicitly, without an unproved local
input. Suppose \(p^e\mid f(u)\). For \(h\in\{0,\ldots,p-1\}\),

\[
f(u+hp^e)\equiv f(u)+hp^e f'(u)\pmod{p^{e+1}}.
\tag{5.6}
\]

Since \(f'(u)\) is a unit modulo \(p\), precisely one digit \(h\)
lifts the root to modulus \(p^{e+1}\). Induction and the Chinese
remainder theorem produce one residue class \(Q\pmod N\) with
\(f(Q)\equiv0\pmod N\). It contains infinitely many positive
integers \(Q\).

For any such positive \(Q\), define

\[
S=Q(1+AQ),\qquad t=CQ/2,\qquad
\widetilde m=1+FQ/2,\qquad
\widetilde F=SF,\qquad \widetilde C_j=S C_j.
\tag{5.7}
\]

By (5.2), \(t\) is a positive integer. The root condition gives
\(S\equiv1\pmod N\), hence \(\gcd(S,F)=1\). Also

\[
\widetilde C_k=t^2L^2+2t,\qquad
\widetilde m=tL^2+1,\qquad
\widetilde m^2-\widetilde F=1.
\tag{5.8}
\]

PRO-03-L3 proves that the top fundamental coordinate is exactly
\(L\). The unit lies in every intermediate order with coordinate
\(j!\); no smaller unit can exist in a suborder. Alternatively,
apply L3 in row \(j\) with \(J=j!\) and
\(t_j=t(L/J)^2\); then
\(\widetilde C_j=t_j^2J^2+2t_j\) and
\(\widetilde m=t_jJ^2+1\).

The relation \(S\equiv1\pmod M\) proves all required radicand
congruences. Coprimality with \(F\) preserves every valuation at
\(p\le n\). Since \(S=Q(1+AQ)>1\), it has a prime divisor,
and every such divisor exceeds \(n\). The chain identities follow
by multiplication by the common factor \(S\). Finally \(S\) strictly
increases with positive \(Q\), giving infinitely many distinct
examples for each fixed \(n,M\). \(\square\)

**Simplest choice.** To preserve all carry valuations without demanding
higher precision, take \(Q=1\). Then

\[
S=1+F/4,\qquad
\widetilde C_k=C(1+F/4),\qquad
\widetilde m=F/2+1.
\tag{5.9}
\]

At \(n=7\), this gives
\(\widetilde C_k=140\cdot1261=176540\),
\(1261=13\cdot97\), and the fundamental solution
\(2521^2-176540\cdot6^2=1\). Every prime through seven has
exactly the same radicand valuation as in \(C_3=140\).

### Logical boundary of the negative result

The quantifiers are \(\forall n\,\forall M\,\exists^\infty S\),
with \(M\) fixed before the construction. They do not assert that a
single \(S>1\) is congruent to one at every precision.
They also do not preserve the original quadratic field, arbitrary
chosen trace-sign data, or the absence of primes above \(n\).
The explicit construction has
\(\widetilde m\equiv1\pmod{F/2}\), a particular permitted local
sign pattern.

For the true radicand,
\(C\le4^k\) in even parity and \(C\le(2k+1)4^k\) in odd
parity, by the binomial sum. The multiplier \(S\) changes this
global height. Thus a contradiction using exact prime support or a
central-binomial height estimate is fully compatible with L1. The
theorem rules out only exclusions based on the stated invariant
package in a class of radicands that discards those global restrictions.

## 6. An actual binomial counterexample and the required checks

### PRO-03-L6 — The entire chain can have index one at a nonsolution

At \(n=11\), the fundamental norm-one unit of the top order is

\[
\eta_5=246401+4680\sqrt{2772},\qquad
4680=39\cdot120.
\tag{6.1}
\]

It generates the totally positive groups of all five orders, yet
\(11!+1\) is nonsquare.

**Proof and reproducible certificate.** Since \(2772=6^2\cdot77\),
start in \(\mathbb Z[\sqrt{77}]\). The exact continued fraction is

\[
\sqrt{77}=[8;\overline{1,3,2,3,1,16}].
\]

The successive convergents before the period closes are
\(8/1,9/1,35/4,79/9,272/31,351/40\); their norms
\(x^2-77y^2\) are \(-13,4,-7,4,-13,1\).
The fundamental norm-one unit is \(351+40\sqrt{77}\).
Its coefficient is not divisible by six, while its square is

\[
(351+40\sqrt{77})^2=246401+28080\sqrt{77}
=246401+4680\sqrt{2772}.
\]

The first scalar return modulo six is therefore two, proving (6.1).
Independently, exhaustive integer square-root enumeration over
\(1\le y\le4680\) for \(2772y^2+1\) finds exactly
\((x,y)=(246401,4680)\). Complete code and output are in Experiments
A and B. PRO-03-L2 now gives all adjacent indices equal to one, with
coordinates \(39j!\). Finally,

\[
6317^2=39904489<11!+1=39916801<39917124=6318^2.
\tag{6.2}
\]

This establishes the nonsolution independently of the unit calculation.
\(\square\)

| \(j\) | \(C_j\) | Fundamental first coordinate | Fundamental second coordinate |
| ---: | ---: | ---: | ---: |
| 1 | 39,916,800 | 246,401 | 39 |
| 2 | 9,979,200 | 246,401 | 78 |
| 3 | 1,108,800 | 246,401 | 234 |
| 4 | 69,300 | 246,401 | 936 |
| 5 | 2,772 | 246,401 | 4,680 |

### Required endpoint comparisons

The relative-index vector below is ordered by
\(j=1,\ldots,k-1\), with entry
\([E^+(\mathcal O_{j+1}):E^+(\mathcal O_j)]\).
Every listed endpoint was independently obtained by continued fractions
and complete coordinate enumeration; every remaining row was compared
between direct continued fractions and recurrence from the enumerated
endpoint. In particular \(C_3=20\) at six and \(C_3=140\) at seven.

| \(n\) | \(k\) | \(C_k\) | Fundamental \((a,b)\) | \(k!\) | Brown? | Relative indices |
| ---: | ---: | ---: | --- | ---: | :---: | --- |
| 4 | 2 | 6 | \((5,2)\) | 2 | Yes | \((1)\) |
| 5 | 2 | 30 | \((11,2)\) | 2 | Yes | \((1)\) |
| 6 | 3 | 20 | \((9,2)\) | 6 | No | \((1,2)\) |
| 7 | 3 | 140 | \((71,6)\) | 6 | Yes | \((1,1)\) |
| 8 | 4 | 70 | \((251,30)\) | 24 | No | \((2,1,2)\) |
| 10 | 5 | 252 | \((127,8)\) | 120 | No | \((1,1,1,3)\) |
| 11 | 5 | 2772 | \((246401,4680)\) | 120 | No | \((1,1,1,1)\) |

The examples also distinguish two different failures: a fundamental
coordinate smaller than \(k!\), as at six and ten, and one larger than
\(k!\), as at eight and eleven. A smaller coordinate alone needs a
primitivity premise or a check of subsequent powers before it excludes
the target coordinate. Experiment A explicitly follows the powers.

At the known Brown index seven,

\[
71+6\sqrt{140}=(6+\sqrt{35})^2.
\tag{6.3}
\]

The left side is fundamental in \(\mathbb Z[\sqrt{140}]\), while
the right side is a proper square in the maximal order
\(\mathbb Z[\sqrt{35}]\). Any blanket extension of top-order
primitivity to the maximal order is already contradicted by a known
solution.

## 7. A controlled enlargement and the exact factorial depth

### PRO-03-L7 — A nontrivial final conductor removal needs a deep return

Assume \(n\ge4\), \(p\) is an odd prime with
\(p^2\parallel C_k\), and the Brown unit
\(U=m+L\sqrt{C_k}\) is fundamental in \(\mathcal O_k\).
Put \(d=C_k/p^2\), and let \(\gamma=x+y\sqrt d\) generate the
totally positive units of the larger order \(\mathbb Z[\sqrt d]\).
Let \(r\) be the relative unit index, so \(\gamma^r=U\).
If \(r>1\), then

\[
p\nmid y,\qquad
r\mid\frac{p-(d/p)}2,\qquad p\nmid r,
\tag{7.1}
\]

\[
\boxed{v_p\bigl(U_r(2x,1)\bigr)=1+v_p(k!).}
\tag{7.2}
\]

Here \(U_0(2x,1)=0\), \(U_1(2x,1)=1\), and
\(U_{a+2}(2x,1)=2xU_{a+1}(2x,1)-U_a(2x,1)\).

**Proof.** The index is the first scalar return of \(\gamma\)
modulo \(p\). If \(p\mid y\), that return is one, contrary to
\(r>1\). Since \(p\nmid d\), (4.5) gives (7.1). On rewriting
\(U\) in the larger order, its second coordinate is \(pL\).
The recurrence for powers of \(\gamma\) therefore gives the exact
identity

\[
y\,U_r(2x,1)=pL.
\tag{7.3}
\]

Taking valuations proves (7.2). Formula (5.1) shows that
\(v_p(C_k)\ge2\) implies \(p^2\le n\), hence \(p\le k\).
Thus \(v_p(k!)\ge1\): the first return has depth at least two,
and often much greater. \(\square\)

This is an unconditional implication with an explicit primitivity
premise. V1.7 can supply that premise in its recorded ranges; it is not
silently supplied for every \(n\). If an independently computed
nontrivial return has smaller depth than (7.2), it excludes a fundamental
Brown unit at that index. If the return has index one, this particular
test gives no exclusion.

**Concrete inconclusive control.** At \(n=16\), \(C_k=12870\),
\(p=3\), and \(d=1430\). The fundamental unit of the larger order
is \(13311+352\sqrt{1430}\). Its first scalar return modulo three
has index two and coefficient \(9370944\), whose three-adic depth is
three, exactly \(1+v_3(8!)\). The resulting top generator is
\(354365441+3123648\sqrt{12870}\). The depth condition therefore
passes, although the top coordinate is not \(8!=40320\).
Experiment D checks the larger generator by CF and complete coordinate
enumeration through 352, then compares its first-return square with
an independently computed CF generator in the top order. This example
shows that satisfying the required depth is insufficient. In particular,
a claim of shallow returns at every actual index \(n\ge8\) is false.

For comparison, a shallow return really occurs at \(n=26\):
\(C_k=10400600\), \(p=5\), and
\(d=416024=645^2-1\). The larger generator \(645+\sqrt d\)
has first scalar return two, coefficient \(1290\), and depth one,
whereas \(1+v_5(13!)=3\). Its square is
\(832049+258\sqrt{10400600}\). Thus the controlled-extension
condition rejects a fundamental Brown unit here. Experiment D checks
both the passing example at sixteen and this rejecting example; neither
is a new numerical exclusion range.

### Why a universal shallow-return assertion is false

Let \(k\ge3\), \(L=k!\), and choose any odd prime \(p\le k\).
Set

\[
x=pL/2,\qquad d=x^2-1,\qquad C^*=p^2d.
\tag{7.4}
\]

The unit \(\gamma=x+\sqrt d\) is fundamental because its second
coordinate is one. Modulo \(p\), its coefficient is nonzero and
\(\gamma^2\) is scalar, so its first return has index two. Hence

\[
\gamma^2=(2x^2-1)+L\sqrt{C^*}
\tag{7.5}
\]

is fundamental in \(\mathbb Z[\sqrt{C^*}]\), and
\(p^2\parallel C^*\). Its first-return coefficient in the larger
order is \(2x=pL\), with depth \(1+v_p(L)\). This realizes
exactly the large depth in (7.2), for arbitrarily large \(k\).
For example \(k=3,p=3\) gives \(d=80,C^*=720\) and
\(161+6\sqrt{720}\).

Thus a bound on such depths must use something specific to the actual
central-binomial radicand. The general local index mechanism cannot
supply a uniform depth-one assertion.

Support-preserving removals are a different issue. For \(p\ge5\)
with \(p^3\mid C_k\), the ramified depth-one formula can show that
a fundamental Brown unit stays fundamental after removing \(p^2\).
At three one must exclude the cancellation case \(v_3(C_k)=3\).
Under V1.5's support criterion the same preservation already follows
because the prime support is unchanged. This route was therefore not
retained as an additional main result.

## 8. Continued fractions and approximation: what has to be specific

### PRO-03-L8 — The approximation is the usual exact Pell approximation

For any positive solution \(m^2-CL^2=1\),

\[
0<\frac mL-\sqrt C
=\frac1{L^2(m/L+\sqrt C)}
<\frac1{2\sqrt C\,L^2}.
\tag{8.1}
\]

Also \(\gcd(m,L)=1\), since a common prime would divide one in
the norm equation. Both assertions follow directly from the equation.
The approximation is a continued-fraction convergent by the classical
convergent criterion; see Stoll [E2, Section 21].

There is no contradiction in (8.1), even with \(L=k!\) and
fundamentality. The family of PRO-03-L3 has explicitly

\[
\sqrt{t^2L^2+2t}=[tL;\overline{L,2tL}],
\tag{8.2}
\]

and its second convergent is
\((tL^2+1)/L\). To verify (8.2), the first complete quotient has
denominator \(2t\) and integer part \(L\); the next has denominator
one and integer part \(2tL\), after which the state repeats.
Thus even an arbitrary factorial denominator can be the fundamental
Pell denominator of a quadratic irrational with a period of length two.

Using only the small error or the denominator's factorial divisibility
does not improve on ordinary Pell theory. A fixed-irrational
approximation theorem would also need its dependence on the changing
radicand controlled: here \(C=C_k\) varies with \(n\). No such
uniform central-binomial estimate is proved in this manuscript.

## 9. Failed routes and hostile self-review

The investigation continued beyond the first group-index observation.
The following are the principal failures and the exact point where each
route stops.

| Proposed step | Objection or counterexample | Retained conclusion |
| --- | --- | --- |
| Treat all rows as independent Pell conditions | They are the same unit in nested orders; all memberships reduce to \(L\mid B\) | Formula (3.2) describes a useful computation, not independent Diophantine equations. |
| Infer the Brown condition from all unit indices being one | The actual \(n=11\) chain has all indices one and excess \(39\) | The missing datum is equality of the coefficient, not further internal membership. |
| Declare the carry vector incompatible with the exact factorial coordinate and simultaneous primitivity | PRO-03-L1 preserves every factorial-prime valuation and finite radicand precision while realizing exact coordinates in all rows | Exact support, height, or another global property must enter. |
| Use the conductor ratio's radical, or multiply local ranks | (4.8) gives different ranks at three and nine, and \(\rho(36)=6\), not twelve | Keep the full prime powers and take an LCM. |
| Give every ramified prime seed depth one | \(4+\sqrt{15}\) has third coefficient \(63\) | Treat the ramified-three seed explicitly; lifting after the seed remains exact. |
| Use the smallest positive-real unit without checking its norm | \(1+\sqrt2\) versus \(3+2\sqrt2\) gives different return indices | Use totally positive generators throughout. |
| Transfer integer-order primitivity to the maximal order | The known \(n=7\) solution is the square in (6.3); half-integral units also alter indices | The order and basis are part of every statement. |
| Remove conductor factors while preserving support and call this new eventual primitivity | The support criterion V1.5 is unchanged | This is an application of an existing result. |
| Bound all unramified first-return depths by one | The family (7.4) has arbitrarily large factorial depth | A useful depth bound must exploit the specific central-binomial input. |
| Turn (8.1) alone into an irrationality obstruction | The explicit period-two family satisfies the same estimate with exact denominator \(k!\) | A new approximation argument needs a genuinely radicand-specific estimate. |

**Strongest objection left.** The main negative construction deliberately
adds primes above \(n\). Since the real \(C_k\) is \(n\)-smooth,
its complete prime factorization and the known size already distinguish
it from every constructed radicand. Consequently this manuscript does
not establish impossibility of all approaches based on the binomial
Pell hierarchy. It establishes insufficiency of the specified restricted
information and rejects several tempting implications. A global
support/height argument remains open.

**Other review checks.** All subgroup directions in (3.2) are fixed:
the larger order has the larger unit group. Conductor ratios can be
composite and can share primes with the initial conductor. The odd
factor \(2k+1\) is included in (1.2) and (5.1). The finite-precision
quantifiers do not become an infinite-precision statement about one
integer. PRO-03-L1 retains a common field within each artificial chain and may
change the original field. PRO-03-L9 preserves the original field exactly
when its stated coprime-seed condition holds. Neither theorem preserves
exact prime support or central-binomial height.
No numerical onset has been extracted from V1.7's asymptotic premise.

Independent AI reviews checked the proofs of the exact lifting formula,
the construction (5.7), the coprimality and valuation claims, and the
scope limitations. One initially proposed unqualified ramified-prime
removal was rejected because of (4.7); it is not used as a theorem.
The final manuscript still requires independent human review. No Lean
source was produced, and no part of it is described as formally verified.

## 10. Experiments, exact arithmetic, and reproducibility

All eight programs in Appendix A are complete, standard-library Python
programs. Every arithmetic decision uses integers, `isqrt`, exact
recurrences, or modular arithmetic. No floating-point tolerance is used.
Each block names the file to save and gives its exact command and output.

| Experiment | Inputs and independent methods | Outcome and scope |
| --- | --- | --- |
| A: prescribed endpoints and artificial chains | Required \(n=4,5,6,7,8,10\), plus eleven: direct CF against complete endpoint-coordinate enumeration, then recurrence through every row. Brown verdicts for \(2\le n\le30\): direct factorial square test against CF plus the Pell orbit. Artificial \(k=1,\ldots,7\), \(t=1,\ldots,4\): CF and coordinate enumeration. | All required comparisons agree. The Brown verdicts in the stated small range are \(4,5,7\); this is not a new search range. Twenty-eight artificial chains pass. |
| A: carry-preserving controls | \(n=4,\ldots,30\): direct valuations, Legendre sums, and base-\(p\) carries with the odd factor. CF of every artificial row; independent full coordinate enumeration for \(n=4,\ldots,14\). | 178 prime valuations and 223 CF rows checked; 47 rows have the second independent enumeration. The larger artificial row range is not called independently enumerated. |
| B: conductor-ratio formula | Every nonsquare \(C=2,\ldots,50\), every \(q=1,\ldots,36\). Formula from prime-power ranks and depths, direct modular recurrence, and independently computed CF unit for \(q^2C\). | All 1,548 triples agree. Additional ramified-three, dyadic, LCM, and \(n=11\) controls pass. |
| C: finite-precision construction | \(n=4,\ldots,14\), \(h=1,2,3\), \(M=\operatorname{rad}(n!)^h\). CF versus exhaustive coordinate enumeration in every row. Root construction versus exhaustive polynomial-root enumeration for \(n=4,\ldots,7\), \(h=1,2\). | 33 constructions, 141 independently checked Pell rows, 648 valuation checks; eight root comparisons across 46,212 residues. |
| D: deep-return controls | \(k=3,\ldots,7\) and every odd prime \(p\le k\); the \(n=16,p=3\) and \(n=26,p=5\) illustrations. CF, coordinate enumeration, and direct modular returns. | Nine artificial deep-return examples and both concrete central-binomial illustrations agree. |
| E: exploratory larger endpoint screen | \(n=31,\ldots,60\), at most 100,000 CF steps per radicand, modular coordinates and saturated size tracking. Eight small controls independently checked by enumeration. | 28 endpoints resolved; none has \(L\mid B_1\). Cases 53 and 60 reached that run's cap. Experiment F later resolves both and cross-checks the complete range; this original output remains historical evidence. |
| F: complete endpoint census | Every index 4 through 60: direct modular CF versus full-integer balanced-matrix CF in the squarefree part and exact conductor transfer. Equal-radicand cases also have coordinate enumeration. | All 57 cases agree; 53 and 60 are resolved. Flat endpoints are exactly 4, 5, 7, 11, with excesses 1, 1, 1, 39. |
| G: fixed-field construction | Eight seeds; 85 local lifts by binary powering and independent linear recurrence; 20 mixed CRT cases at three progression points; two n=10 examples in every row by CF and coordinate enumeration. | All pass, including nine equality controls and the nonunique n=4,p=3 lift. Higher precision uses M=243. |
| H: finite support certificates | All 834 controlled-extension pairs through n=500: divisibility versus carries, prime products versus gcd saturation, Euler criterion versus finite-ring enumeration. Selected units use CF and coordinate enumeration. | 57 automatic index-one bounds; 773 further sufficient certificates; four unresolved pairs. These are hypothetical-Brown implications, not an actual-index census. |


Experiment F upgrades the original endpoint scan to a two-route finite
statement on every \(4\le n\le60\), including both formerly capped
cases. Its independent implementation transfers the full-integer seed
from the squarefree order and verifies exact norms. The flat endpoints
are exactly \((n,B_1/k!)=(4,1),(5,1),(7,1),(11,39)\).
There is no nontrivial coprime excess among these flat top-order chains.
This does not preclude compatible seeds in \(\mathbb Z[\sqrt{n!}]\),
as the \(n=10\) example of PRO-03-L9 shows. The two questions concern
different orders. No experiment enlarges the known Brocard exclusion range.

## 11. Next lemma to test

The continuation changes the original priority. Under the precisely
identified eventual baseline premises, L11 already forces index one
in every single-prime enlarged integer order. A nontrivial return in
such an order is then enough to exclude a Brown unit; a separate
shallow-depth inequality is unnecessary in that eventual domain.
The finite depth test remains useful when the support criterion is
unresolved, as \(n=26,p=5\) illustrates. Existence of a useful
nontrivial return is not automatic: if the top generator is already
fundamental in the integer-basis squarefree order, all intervening
integer-order indices are one. The baseline's residual index-one case
therefore remains an obstacle.

A concrete next lemma is an **effective version of the uniform
single-prime support bound**:

> Find an explicit integer \(N\) and a proof that, for every
> \(n\ge N\) and every odd prime \(p\) with
> \(p^2\parallel C_k\),
> \[
> \left(\frac{W_{C_k}}{p^{v_p(n!)}}\right)^2>4n!.
> \]

This is not asserted here. The aggregate carry-mass limit implies
an unspecified eventual range because a single deleted prime block
has logarithmic weight at most \(n\log2=o(\log(n!))\).
An explicit onset requires effective analytic estimates or a different
uniform proof. The 834 finite certificates in Experiment H cannot
supply that onset, and their four unresolved pairs are not a list of
possible Brown indices.

Even an effective proof would provide a restriction, not a classification.
The remaining global problem is to exploit the exact \(n\)-smooth
central-binomial radicand and its prescribed height to rule out the
fundamental coefficient \(k!\). L9 shows that retaining the original
field, internal valuations, finite radicand precision, and factorial
trace signs still does not do this in the compatible regime if support
and height are relaxed. An eventual regulator inequality must specify
which smaller-unit alternative it permits and why its quantifiers apply
to the actual binomial family.

The initial computational next step has been completed: Experiment F
resolves both capped cases and establishes the flat-chain census through
sixty by two exact arithmetic routes. The broader question of an actual
flat top chain with excess supported only above \(n\) remains open
beyond that finite census. No infinite-family assertion is inferred.


## 12. Access, attribution, and check record

### Repository and workspace access

- The GitHub connector read the repository at
  `d3214ab3cca2a42008a472f947825ba8df06fa7b`. A live `main` branch
  read returned that same full hash. Thus the observed tip equals the
  pinned base; no nontrivial ancestry inference is needed.
- `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`,
  all four requested starting files, and `claims.sql` were retrieved.
  Relevant additional proof files [B4–B7] were also read. The SQL dump
  was loaded into an in-memory SQLite database to inspect statements,
  dependencies, sources, reviews, and status distinctions. No registry
  entry, digest, shared index, or Lean registration was edited.
  Fourteen retrieved source files were also checked byte-for-byte by
  their Git blob hashes against the connector's pinned-file receipts.
  The restored SQL dump contained 1,516 claim records; V1.7's dependency
  list was P3, V1.1, V1.4, V1.5, and V1.6.
- The repository's `AGENTS.md` points to `~/workspace/AGENTS.md` and
  `~/workspace/rules/mathematics.md`; neither was present in this
  environment. The user-supplied workspace instructions were available.
  The requested unconditional scope is respected without using the
  repository's optional standing conjectural assumptions.
- The initial phase used a selected-file read-only snapshot. The owner
  subsequently authorized committing and pushing this branch, continuing
  the research, and opening a pull request. The original saved report
  was recovered with SHA-256
  `039d16051b12a466e5ce6e5345add95470ccd1fa9ebd3e1d2a4218600743a692`
  (87,984 bytes). The continuation read the live `main` ref and base Git
  object: `main` still equals the pinned base. The complete base tree
  listing was not truncated (3,577 entries); the intended report path is
  absent. The exact branch search returned no branch and no further page.
- Shell Git authentication was unavailable (`could not read Username`),
  while the authenticated GitHub integration confirmed write access to
  the correct repository. The continuation therefore uses the authorized
  integration workflow, creating a one-file commit on the pinned base
  before exposing it as the new branch. Parent, changed-path, identity,
  and ref readbacks are delivery gates. No local Git identity is changed.
  The initial checkpoint preserves the previously completed mathematics.
  The owner explicitly approved using the integration's author name
  `glorpware` in place of the base's `glorpy`; the author email matches.
  After that approval, the new branch was created and read back at
  `9b333ca651cf9ac48946a8fe5a225866dbf78c5b`. Its sole parent is the
  pinned base, and the changed-file comparison contains only this report.
  This continuation is prepared as a second commit whose parent is that
  checkpoint. Final tip and pull-request receipts are external to this
  file, so the file does not require a self-referential commit hash.

### Selected source identities returned by GitHub

| Pinned source | Git blob SHA |
| --- | --- |
| `AGENTS.md` | `d73a1e4f33f55a822b59a9b8d3edeb8c2e216ccd` |
| `README.md` | `707c2b4d7516c34c2b8d382e3583c11a4e65560a` |
| `ai/DIGEST.md` | `bb3b3a43104fc57547dfe4dd9f83e52828912a5c` |
| `ai/P.md` | `a7c30e96d15d1100d874e4a3deaf920b3e1384c3` |
| `INDEX.md` | `59127b32f4628082842b4471aa9508ce6a3645bf` |
| `branches/V-carry-orders.md` | `8c7dd55634e49538d863c47b6e505331b9d87e9d` |
| `branches/V-recursive-descent.md` | `597c21adf0c7739036a53b806d581527f40d872a` |
| `branches/R-factorial-pell-surfaces.md` | `3ec73fb7948e0c801dbae8d3908a484dbb452034` |
| `ai/V1.7.md` | `d930193655b9db0195f95acb12a7859a29f58bd8` |
| `claims.sql` | `db4d5a95bac955e77d1da941160eccd55ad90904` |

### Actual verification and unavailable checks

The experiments were executed with Python **3.12.16**, on Linux x86-64,
using only the standard library. The programs embedded in Appendix A
were extracted from the manuscript and rerun; the recorded successful
outputs were compared with the embedded expected outputs. The continuation
adds three complete programs, independent arithmetic cross-checks, and
separate AI proof reviews of L9–L11. All eight complete programs were
then extracted from this final manuscript and rerun: every process exited
zero, wrote no stderr, and matched its complete embedded expected stdout.
Python compilation, paired mathematical delimiters, and code-fence
balance also passed. These checks do not constitute a Lean build. No package
installation or remote computation service was required.

The repository consistency command `python3 -I scripts/check.py` was
**not run**: the session had selected source files rather than a complete
checkout with the project's dependencies. The owner-workspace
`python3 tools/check.py` was also **not run**, since that workspace and
checker were unavailable. Neither `lean` nor `lake` was on `PATH`;
the pinned Lean 4.24.0 build and axiom audit were **not run**. No Lean
source is included and no formal verification is claimed. Repository
claims marked `formalized` above retain only their recorded baseline
status, not a newly reproduced build.

The owner supplied `gpt-6-astra-pro` for commit attribution in the
continuation. The exposed model name remains GPT-6 Astra Pro, and the
runtime deployment identifier is independently unavailable. No Git
identity setting is changed. All new labels in this file are temporary
PRO-03 labels for integration review.

## 13. Continuation: the original field, enlarged orders, and exact finite checks

### 13.1. PRO-03-L9 — Fixed-field finite-precision realization

Status: unconditional written deduction, AI candidate pending independent
human review. No formal verification or priority claim. All notation refers
to integer-basis orders and totally positive units.

#### The theorem

Fix \(n\ge4\), and write \(F=n!\), \(k=\lfloor n/2\rfloor\),
\(L=k!\), \(C_j=F/(j!)^2\), and \(C=C_k\). Let
\(\beta=A+B\sqrt F>1\) be fundamental in
\(E^+(\mathbb Z[\sqrt F])\). The following are equivalent:

1. \(\gcd(B,F)=1\).
2. There is an integer \(S>1\) such that the integral chain
   \(\widetilde C_j=S C_j\) has the original quadratic field,
   preserves every radicand valuation at primes \(p\le n\), and
   has a common fundamental totally positive unit with exact second
   coordinates \(j!\).
3. For every positive \(n\)-smooth integer \(M\), there are
   infinitely many such \(S\), additionally satisfying
   \(S\equiv1\pmod M\). The common first coordinate can be chosen
   congruent to \(A\pmod F\).

The quantifiers in (3) allow a different infinite family for each finite
modulus. Every constructed \(S\) is a square with all prime factors
greater than \(n\). **Exact prime support and central-binomial height
are not preserved.** Thus this is no Brocard classification or finiteness
theorem. The seed criterion is already baseline A6.64; the PRO-03
conclusion combines it with arbitrary finite coefficient precision and
simultaneous fundamentality after absorbing the coefficient into the
radicand. No new general coprime-dilation theorem is claimed.

#### PRO-03-L9a — A sharp sufficient height condition

For nonsquare integer \(D>1\), any positive norm-one unit
\(m+L\sqrt D\) is fundamental in \(\mathbb Z[\sqrt D]\) if
\[
4D>L^2-4.
\tag{H}
\]
Indeed, a proper power is at least the square of a smaller positive unit
\(x+y\sqrt D\). Its second coefficient is consequently at least
\(2xy\ge2\sqrt{D+1}>L\), since \(y\ge1\) and
\(x^2=1+Dy^2\). This is a contradiction. Equality cannot be included:
for every integer \(x\ge2\), set \(D=x^2-1\), \(L=2x\).
Then \(4D=L^2-4\), whereas
\((2x^2-1)+L\sqrt D=(x+\sqrt D)^2\) is not fundamental.

#### Coefficient digit-lifting, including parity

Write \(\beta^h=A_h+B_h\sqrt F\). Suppose first that \(n\ge6\)
and \(\gcd(B,F)=1\). We prove that, for every positive
\(n\)-smooth \(N\), one odd exponent progression satisfies
\(B_h\equiv1\pmod N\).

For an odd \(p\le n\), the norm gives \(A\equiv\pm1\pmod p\).
For odd \(h\), expansion gives
\(B_h\equiv hA^{h-1}B\equiv hB\pmod p\). There is therefore
exactly one odd class modulo \(2p\) giving coefficient one modulo
\(p\).

Suppose the odd exponent is chosen to precision \(p^e\), \(e\ge1\),
and set \(\delta=2p^e\). Then
\[
v_p(B_\delta)=e,
\qquad A_\delta\equiv1\pmod{p^{e+1}}.
\tag{L1}
\]
For the first assertion start at \(\beta^2\), whose coefficient
\(2AB\) is a \(p\)-adic unit. In its \(p\)-th power the linear
term has valuation one and every other term has valuation at least two.
For \(p\ge5\), the interior terms contain both the binomial factor
\(p\) and \(F\), and the last term contains
\(F^{(p-1)/2}\). For \(p=3\), use \(9\mid F\), valid for
\(n\ge6\). Each further \(p\)-th power raises the coefficient
valuation exactly by one, by the already proved elementary lifting
step PRO-03-L4. This proves \(v_p(B_\delta)=e\).
As \(\delta\) is even, \(A_\delta\equiv1\pmod p\).
The norm equation and invertibility of \(A_\delta+1\) modulo
\(p\) give
\(v_p(A_\delta-1)=v_p(F)+2e\ge e+1\), proving (L1).

For \(d\in\{0,\ldots,p-1\}\), the scalar coordinate of
\(\beta^{d\delta}\) is one modulo \(p^{e+1}\), while its
second coordinate is \(dB_\delta\pmod{p^{e+1}}\). Multiplication
therefore gives
\[
B_{h+d\delta}\equiv B_h+dA_hB_\delta\pmod{p^{e+1}}.
\tag{L2}
\]
Both \(A_h\) and \(B_\delta/p^e\) are invertible modulo \(p\),
so precisely one digit \(d\) lifts the coefficient condition to the
next precision. The resulting odd class modulo \(2p^{e+1}\) has
the desired residue throughout.

At two, \(A,B\) are odd and \(8\mid F\). Every odd exponent
starts with odd coefficient. For \(\delta=2^e\), \(e\ge1\),
doubling gives \(v_2(B_\delta)=e\). Moreover
\(A_2=1+2FB^2\equiv1\pmod{16}\), and further doublings keep
\(A_\delta\equiv1\pmod4\). Thus
\[
v_2(A_\delta-1)=v_2(F)+2e-1\ge e+1.
\]
Equation (L2), now with \(d\in\{0,1\}\), again has a unit
coefficient after division by \(2^e\). It uniquely lifts the odd
exponent class from modulus \(2^e\) to \(2^{e+1}\).

For each odd prime-power factor \(p^e\parallel N\), retain the
lifted class modulo \(p^e\), and impose one common odd parity. For
the two-part retain the class modulo \(2^{\max(1,v_2(N))}\).
These moduli are pairwise coprime, so CRT gives one exponent class
modulo
\[
T=2^{\max(1,v_2(N))}
  \prod_{\substack{p^e\parallel N\\p\text{ odd}}}p^e.
\]
All its members are odd and satisfy \(B_h\equiv1\pmod N\).
Infinitely many members are positive.

At \(n=4,p=3\) the preceding odd-prime uniqueness argument is false;
its exceptional depth was already retained in PRO-03-L4. The needed
existence still follows directly. At \(n=4,5\), the fundamental units
are \(5+\sqrt{24}\) and \(11+\sqrt{120}\), so \(B=1\).
Choose a positive period \(t\) of \(\beta\) in the finite group
of units of \((\mathbb Z/N\mathbb Z)[T]/(T^2-F)\). Every exponent
\(h=1+2tu\) is odd and has coefficient one modulo \(N\).
This handles both small indices without a false uniqueness statement.

#### Proof of the equivalence

For (1) implies (3), take
\(N=\operatorname{lcm}(M,\operatorname{rad}(F))\), and choose
arbitrarily large positive odd \(h\) in the progression just proved.
Put \(R=B_h\), \(S=R^2\), and \(\widetilde C_j=R^2C_j\).
Then \(R\equiv1\pmod N\), so \(\gcd(R,F)=1\),
\(S\equiv1\pmod M\), and all factorial-prime radicand valuations
are unchanged. For sufficiently large \(h\), \(R>1\), and every
prime divisor of \(S\) exceeds \(n\). The field is unchanged, and
\[
\beta^h=A_h+R\sqrt F=A_h+j!\sqrt{\widetilde C_j}.
\]
This has the exact coordinate in every row. At the top row it is
fundamental once \(4CR^2>L^2-4\), by L9a. Every smaller order
contains this top fundamental unit, so the positive-unit groups all
have that same generator.

There is an explicit sufficient exponent bound. Positive unit
multiplication gives \(B_h\ge hB\) by induction. With
\(a_0=\lfloor\sqrt C\rfloor\), every exponent
\[
h\ge H=\max\left(3,1+\left\lfloor\frac{L}{2Ba_0}\right\rfloor\right)
\]
has \(R>1\) and \(4CR^2>L^2-4\). Choose members of the CRT
progression above this bound. The coefficients strictly increase, so
the square multipliers are distinct. Finally odd \(h\) gives
\(A_h\equiv A^h\equiv A\pmod F\). This retains the original
factorial trace signs. No arbitrary higher trace precision is claimed;
it would need separate compatibility with the norm equation.

The implication (3) implies (2) is immediate. For (2) implies (1),
same-field equality forces \(S\) to be an integer square. Write
\(\sqrt{SC}=a+b\sqrt C\), with rational \(a,b\), and square.
Irrationality gives \(ab=0\); equality of nontrivial quadratic fields
excludes \(b=0\). Thus \(S=b^2\). An integer that is a rational
square is an integer square, so \(S=R^2\). Valuation preservation
gives \(\gcd(R,F)=1\). The exact-coordinate unit has
\(m^2-FR^2=1\), hence \(m+R\sqrt F=\beta^h\). Every
coefficient of a power is divisible by \(B\); therefore
\(\gcd(B,F)=1\), as claimed.

#### Exact examples

At \(n=10\), the fundamental target-order unit is
\(8193151+4301\sqrt{3628800}\). Here \(C=252\), \(L=120\),
and \(\gcd(4301,10!)=1\). Already the seed gives
\[
S=4301^2=18498601,\qquad \widetilde C=4661647452,
\]
with fundamental solution \((8193151,120)\). Both fields are
\(\mathbb Q(\sqrt7)\); the altered radicand is much larger and
contains prime divisors above ten.

For deeper precision choose \(M=3^5=243\). The implemented
digit-lifting algorithm returns \(h=233\pmod{486}\), and
\(\gcd(233,10!)=1\). Its coefficient \(R=B_{233}\) has 5,573
bits, and \(CR^2\) has 11,153 bits. The coefficient is one modulo
243, beyond the depth \(v_3(10!)=4\), while the altered top
fundamental coordinate remains exactly 120. Direct continued fractions
and complete coordinate enumeration agree in all five rows. Both
examples retain first-coordinate residue \(935551\pmod{10!}\).

**Integration check.** The congruence modulo 486 controls only the
coefficient modulo 243. For instance \(h=1205=233+2\cdot486\)
gives \(\gcd(B_h,10!)=5\). For the roughness condition as well use
\(h=4121\bmod17010\), with \(17010=\operatorname{lcm}(243,\operatorname{rad}(10!))\).
The representative 4121 is coprime to \(10!\) and differs from 233 by
\(8\cdot486\).

#### Comparison and limitations

Baseline A6.64 gives the coprime seed criterion, A6.65 the factorial-prime
valuation law with its exception at four, and A6.68 the fixed factorial
block assignment and coefficient residues modulo \(F\). The earlier
finite-precision Pell-dilation route R4.12 also keeps the field while
changing the coefficient. At its nonsolution seed \(n=10\), however,
periodicity returns to coefficient \(4301\), rather than to coefficient
one, at arbitrary precision. The digit-lifting argument above normalizes
a coprime coefficient to one at arbitrary \(n\)-smooth precision;
this is not obtained merely by returning to the seed. The additional
PRO-03 conclusion is that the coefficient
can be absorbed into the radicands while obtaining exact factorial
coordinates and common fundamentality, including arbitrary finite
internal radicand precision. No priority claim is made.

The unchanged field does not mean unchanged orders or conductors.
The artificial chains introduce factors above \(n\); both their prime
support and height differ from the true binomial chain. The result
only applies to compatible seeds: \(n=6,8,11\) fail the criterion,
whereas the earlier field-changing theorem still covers those indices.
CRT uses one shared exponent and parity condition, not unrelated local
exponents. Fundamentality follows from the explicit height inequality,
not from a claim that arbitrary powers remain fundamental. The trace
assertion is only modulo \(F\). None of these conclusions proves a
new Brown exclusion range, finiteness, or classification.

#### Verification

Run `python3 check_fixed_field.py`. The adjacent complete script uses
only Python's standard library and exact arithmetic. Eight specified
seed cases are computed, and the \(n=10\) seed is independently
enumerated through coordinate 4301. There are 85 local lifting cases
checked by binary pair powering and a separately implemented linear
recurrence; 20 mixed-modulus CRT cases are checked at three progression
members each. Both explicit fixed-field \(n=10\) examples are checked
in every row by continued fractions and exhaustive coordinate enumeration.
Nine equality controls check the sharpness boundary. Full stdout is reproduced in
Experiment G below. The name `check_fixed_field.out` refers to that
output in the original run.

### 13.2. Complete finite census through sixty

**Finite result, unconditional, pending independent human review.** For every
integer \(4\le n\le60\), let \(B_n\) be the second coordinate of the
fundamental totally positive unit in \(\mathbb Z[\sqrt{C_k}]\), where
\(C_k=n!/(k!)^2\) and \(k=\lfloor n/2\rfloor\). The exact computation gives

\[
\{(n,B_n/k!):4\le n\le60,\ k!\mid B_n\}
=\{(4,1),(5,1),(7,1),(11,39)\}.
\]

This range contains no flat factorial chain with a nontrivial excess
\(R=B_n/k!>1\) coprime to \(n!\). This is a finite statement about
hierarchy diagnostics, not a new exclusion range for Brocard. It upgrades
Experiment E's single-method evidence and resolves its two capped cases;
the original output remains the accurate historical record of that run.

Factor \(C_k=D f^2\), with \(D>1\) squarefree. Let
\(\epsilon=u+v\sqrt D\) generate the totally positive units of
\(\mathbb Z[\sqrt D]\), and write
\(\epsilon^r=X_r+Y_r\sqrt D\). Then

\[
r_f=\min\{r\ge1:f\mid Y_r\},\qquad
\eta_k=X_{r_f}+(Y_{r_f}/f)\sqrt{C_k}.
\]

The powers belonging to \(\mathbb Z[f\sqrt D]\) have exponents divisible
by \(r_f\), so the first return generates its positive unit group. All
orders here use the integer basis; no maximal-order or half-integral
identification is implicit.

Route A streams the CF convergents of \(\sqrt{C_k}\) modulo
\(k!\operatorname{rad}(n!)\), keeping a saturated coordinate to compare
with \(k!\). Route B computes the **full integer** Pell seed of \(\sqrt D\)
using a separate period generator and a balanced matrix product. It checks
the norm exactly, finds the first return modulo \(f\) by a finite
residue-pair orbit, raises the full seed to that exponent, and divides
the second coordinate by \(f\). It checks the resulting norm exactly and
compares the coefficients and saturated size with Route A.

Both routes use classical CF theory [E1–E2]; they are separate exact
arithmetic implementations, not separate foundational proofs. In 54 of
57 cases \(f>1\), so Route B additionally uses a different radicand and
an exact order transfer. The remaining cases \(n=4,5,8\) have independent
exhaustive coordinate enumeration. Eleven small controls include
norm-minus-one seeds, integer-basis orders in the half-integral situation,
and the genuine \(n=11\) flat nonsolution.

| \(n\) | \(C_k\) | Squarefree \(D\) | \(f\) | Return \(r_f\) | CF period of \(\sqrt{C_k}\) | CF period of \(\sqrt D\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 | 26283682246249512 | 14900046624858 | 42 | 12 | 106600 | 9044 |
| 60 | 118264581564861424 | 7391536347803839 | 4 | 1 | 153646 | 154718 |

For \(n=53\), the fundamental second coordinate has 185461 binary digits
and
\[
\gcd(B_{53},26!)=27500,
\qquad v_2(B_{53})=2<23=v_2(26!).
\]
For \(n=60\), it has 266276 binary digits and
\[
\gcd(B_{60},30!)=18750,
\qquad v_2(B_{60})=1<26=v_2(30!).
\]
A single small-prime coordinate valuation therefore disproves flatness
in each case. The large coordinates are computed exactly, with no
floating-point decision.

**Actual run:** Python 3.12.16; input \(n=4,\ldots,60\); cap 250000
convergents for each routine; 57 completed cases and no caps. Largest
observed periods: 153646 and 154718, respectively. All 57 exact norm,
coefficient, and size comparisons pass. There are 54 nontrivial conductors
and 28 nontrivial first returns. No package installation was used.


### 13.3. PRO-03-L10 — Exact prime-index inequalities and a finite support test

This elementary lemma refines the use of the support criterion V1.5
when the primes dividing a possible relative index are already restricted.
It does not assert a new general theorem about Pell groups.

Let \(n\ge4\), \(F=n!\), \(F=dt^2\), and suppose
\(U=m+t\sqrt d\) is a Brown unit. Put

\[
e_q=v_q(F),\qquad \lambda_q=e_q\mathbf1_{q\mid d},\qquad W_d=\prod_{\ell\mid d,\ \ell\ {\rm prime}}
\ell^{e_\ell}.
\]

For every prime \(q\), if \(U\) is a \(q\)-th power of a
totally positive unit of \(\mathbb Z[\sqrt d]\), then

\[
q=2\Longrightarrow W_d^2<4F,
\qquad
q\ge3\Longrightarrow W_d^q<Fq^{q \lambda_q}.
\tag{L10.1}
\]

Consequently either reversed strict inequality rules out that prime
factor of the unit index. These are exact integer comparisons, with
no asymptotic premise or cutoff.

**Proof.** Write the proposed root as \(x+y\sqrt d\), with
positive integral coordinates and norm one, and put
\(A=dy^2=x^2-1>0\). For an integer \(V_q\), binomial expansion
gives

\[
(x+\sqrt A)^q=m+V_q\sqrt A,\quad
F=AV_q^2,\quad
V_q\equiv qx^{q-1}\pmod A.
\]

Since \(\gcd(x,A)=1\), every common divisor of \(A,V_q\)
divides \(q\). If \(q\) is odd, every full factorial block
\(\ell^{e_\ell}\) for \(\ell\mid d\), \(\ell\ne q\),
therefore divides \(A\). Thus \(W_d\le A q^{\lambda_q}\). In particular, when
\(q\nmid d\), no exceptional supported block is lost.
The positive binomial expansion gives
\(V_q\ge qx^{q-1}>A^{(q-1)/2}\), so \(F>A^q\), proving
the second inequality.

For \(q=2\), \(F=4A(A+1)\). Each odd prime supported on
\(d\) belongs to \(A\), and its entire factorial power belongs
to \(A\), since \(\gcd(A,A+1)=1\). If \(2\mid d\), then
\(A\) is even and its entire factorial two-power divides \(4A\).
Hence \(W_d\mid4A\) in either case. It follows that
\(W_d^2\le16A^2<16A(A+1)=4F\). \(\square\)

**Application to a controlled prime extension.** Suppose \(p\) is
odd, \(p^2\parallel C_k\), \(d=C_k/p^2\), and the Brown unit
is fundamental in \(\mathbb Z[\sqrt{C_k}]\). The relative
index in \(\mathbb Z[\sqrt d]\) divides

\[
M_p=\frac{p-(d/p)}2.
\]

For every prime \(q\mid M_p\), test

\[
W_d^2>4F\quad(q=2),\qquad
W_d^q>Fq^{q \lambda_q}\quad(q\ge3).
\tag{L10.2}
\]

If all applicable tests pass, the relative index is one. When
\(M_p=1\), that conclusion is automatic. **This application retains
the top-order primitivity premise.** The inequalities (L10.1) themselves
do not require it: they exclude a specified prime power in the larger
order regardless of the index in the original order.

For \(n\ge100\), the single inequality \(W_d^2>4F\) excludes
every prime index and hence proves primitivity in the larger order.
Indeed \(q^{e_q}\le3^{n/2}\) for odd primes \(q\), by
Legendre's bound and the decrease of \(\log u/(u-1)\). Also
\(F>27^n\): the integral bound
\(\log(n!)\ge n\log n-n+1\), together with \(e<3\), is
sufficient for \(n\ge100\). A proper odd prime power would give
\(W_d<F^{1/3}3^{n/2}<F^{1/2}\), a contradiction. This recovers
V1.5 with its recorded cutoff; no improved cutoff is claimed.

**Finite audit and complementary controls.** Experiment H below
examines all 834 pairs \((n,p)\) with \(4\le n\le500\), odd
\(p\), and \(p^2\parallel C_k\). The local bound equals one
in 57 pairs. In a further 773 pairs, (L10.2) excludes every prime
divisor of the possible relative index. Four pairs are unresolved by
this sufficient test:

\[
(26,5),(113,3),(240,5),(241,5).
\]

These are implications about a hypothetical fundamental Brown unit,
not an assertion that all the actual relative indices equal one.
At \(n=16,p=3\), the actual relative index is two. The depth test
in PRO-03-L7 passes, but (L10.2) rejects that hypothetical Brown
configuration. At \(n=26,p=5\), the support inequality is unresolved
and the depth test rejects it. The two tests are therefore not identical
at these small inputs. This is not a new Brown exclusion range.

### 13.4. PRO-03-L11 — A uniform consequence already implicit in V1.8

**Status and closest-work correction.** The following uniform
small-support-deletion result is already implicit in the proof of
pinned baseline V1.8. It is an application of that proof, not an
independent improvement. Its analytic input comes from V1.4, recorded
as a derived claim. The carry-equidistribution input has not been newly
formally verified here; Sander's input was not reconstructed from a
fully accessible primary text in this continuation. No abc, GRH, or
announced-result hypothesis is used, and no numerical onset is supplied.

Write \(F=Ds^2\), \(C_k=Df^2\), with \(D>1\) squarefree,
so \(s=fk!\). For every fixed \(0<\varepsilon<1/2\), there
is an unspecified \(N_\varepsilon\) such that, for every
\(n\ge N_\varepsilon\) and every \(h\) with \(h^2\mid C_k\),
the following implication holds. Define

\[
T_h=\{p:p\mid C_k,\ p\nmid C_k/h^2\}.
\]

If \(|T_h|\le n^{1/2-\varepsilon}\), then every Brown unit
is fundamental in

\[
\mathbb Z[\sqrt{C_k/h^2}]
=\mathbb Z[(f/h)\sqrt D].
\tag{L11.1}
\]

Here \(h\mid f\), because \(D\) is squarefree. The quantifier
over \(h\) is uniform, and only primes disappearing from the
radicand support are counted. The orders use the integer basis; no
automatic transfer to a half-integral maximal-order basis is made.

**Analytic premises used by the baseline argument.** Put
\(e_p=v_p(F)\) and \(c_p=v_p(C_k)\). The required parts of
V1.4 are precisely

\[
\frac{\log W_D}{\log F}\longrightarrow\frac12,
\qquad
W_D=\prod_{p\mid D}p^{e_p},
\tag{L11.2}
\]

and, for every fixed \(1/3<a<b<1/2\),

\[
\frac{1}{\log F}
\sum_{\substack{n^a<p\le n^b\\c_p=2}}e_p\log p
\longrightarrow\frac{b-a}{4}.
\tag{L11.3}
\]

These are carried-forward analytic premises from the derived baseline.
The elementary deduction from them is given in full below; it does
not replace their analytic proof.

**Proof.** Let \(U\) be a Brown unit and let its index in the
positive unit group of \(\mathbb Z[\sqrt D]\) be \(r\).
If an odd prime \(q\) divides \(r\), PRO-03-L10 gives

\[
W_D<F^{1/q}q^{e_q}
\le F^{1/3}3^{n/2}=F^{1/3+o(1)},
\]

contradicting (L11.2) for sufficiently large \(n\). Thus \(r\)
is a power of two. If \(r=1\), \(U\) is fundamental in
every intervening order containing it, and there is nothing to prove.

Otherwise its unique positive norm-one square root belongs to the
integer-basis squarefree order. Write that root as
\(x+y\sqrt D\), and set \(A=Dy^2=x^2-1\). Then

\[
F=4x^2Dy^2=4A(A+1),\qquad s=2xy.
\]

The dyadic part of PRO-03-L10's proof gives \(W_D\mid4A\).
It follows from (L11.2) and \(A<\sqrt F\) that

\[
\sum_{p\nmid D}v_p(A)\log p
\le \log A-\log W_D+\log4=o(\log F).
\tag{L11.4}
\]

Set \(\eta=\varepsilon/2\), and choose fixed
\(\max(1/3,1/2-\eta)<a<b<1/2\). The primes in (L11.3)
have \(p\parallel f\) and \(p\nmid D\), because
\(c_p=2\). If such a prime divides \(y\), then it cannot
divide \(x\), and its entire factorial block
\(e_p\log p\) appears in the left side of (L11.4). Those
primes therefore have only \(o(\log F)\) total weight.

By (L11.3), the remaining primes have positive constant times
\(\log F\) total weight. They satisfy

\[
p\parallel f,\qquad p\mid x,\qquad p\nmid y.
\tag{L11.5}
\]

Each block has weight at most \(O(n^{1-a}\log n)\), by
Legendre's bound. Since \(\log F\sim n\log n\), there are
\(\gg n^a\), and hence at least \(n^{1/2-\eta}\), distinct
primes satisfying (L11.5), once \(n\) is sufficiently large.
Call these primes the blocking set \(B_U\). The constants and
the onset can be chosen uniformly over a hypothetical Brown unit:
the omitted-weight estimate is bounded by the fixed quantities
\(F,W_D\), and the band mass depends only on \(n\).

Suppose \(U\) were nonfundamental in
\(\mathbb Z[(f/h)\sqrt D]\). Its index there divides \(r\),
so it is an even power. Its unique positive square root must then
belong to this order, meaning \(f/h\mid y\). For each
\(p\in B_U\), this requires \(p\nmid f/h\). Since
\(p\parallel f\) and \(p\nmid D\), it follows that
\(p\in T_h\). Therefore

\[
|T_h|\ge|B_U|\ge n^{1/2-\eta}
>n^{1/2-\varepsilon},
\]

contrary to the hypothesis. This proves (L11.1). \(\square\)

**A weaker derivation requiring only one scalar carry limit.** The
aggregate input \(\log W_{C_k}/\log F\to\log2\) alone
also gives a support-deletion bound, but it is weaker than the
corollary above. Set \(\delta=\log2-1/2\). For any fixed
\(0<\xi<\delta\), deletion at at most
\(n^{\delta-\xi}\) support primes preserves
\(W_{C_k/h^2}^2>4F\) eventually. Indeed, for any set \(T\)
of \(t\) primes,

\[
\sum_{p\in T}e_p\log p
\le n\sum_{i\le t}\frac{\log p_i}{p_i-1}
\le n\log t+O(n\log\log(3t)),
\]

where \(p_i\) is the \(i\)-th prime. The first inequality
uses the decrease of \(\log u/(u-1)\). The second follows
from \(p_t=O(t\log(2t))\) and
\(\sum_{p\le x}\log p/p=\log x+O(1)\), since changing
\(p\) to \(p-1\) in the denominator changes the sum by
a bounded amount. Rosser–Schoenfeld (1962), Theorem 3 and its
corollary, p. 69, and Theorem 6, p. 70, supply stronger versions.
Thus \(\log W_{C_k/h^2}\ge(1/2+\xi+o(1))n\log n\),
and PRO-03-L10 applies. For \(t=0,1\), treat the sum as
\(O(n)\). This scalar argument is retained to make the weaker
input requirement explicit, not as a claimed improvement over V1.8.

Even without these additional prime estimates, each prime block
has weight at most \(n\log2\). Hence, for each prescribed
function \(g(n)=o(\log n)\), the aggregate carry limit gives
primitivity uniformly over all \(|T_h|\le g(n)\), with onset
possibly depending on \(g\).

**Effect on the proposed depth route.** For an eventual Brown index,
every single-prime enlarged integer order is primitive. A computed
nontrivial return itself then excludes a Brown solution; its seed
depth need not be compared with \(1+v_p(k!)\). This does not
prove the existence of a nontrivial return. It changes the next
question to whether a useful nontrivial extension can always be found,
with separately controlled finite and eventual ranges. The finite
depth criterion remains useful where a support inequality or the
eventual primitivity result has not been established.

**Comparison with V1.8.** Its displayed statement is a density claim
about divisors of the square-part conductor. Its proof supplies the
blocking set (L11.5), which already proves the stronger uniform
support-deletion conclusion stated here. The density statement alone
would not imply that conclusion; the actual blocking-set proof does.
Neither conclusion asserts primitivity in the maximal order. No
priority claim is made.

#### Corollary: every integral factorial row, including those past \(k\)

For all sufficiently large \(n\), a Brown unit is fundamental in
every order

\[
\mathbb Z\!\left[\sqrt{n!/(j!)^2}\right]
\quad\text{for every }j\ge1\text{ with }(j!)^2\mid n!.
\tag{L11.6}
\]

For \(j\le k\), this follows from primitivity at \(k\) and
membership in the smaller order. For \(j>k\), the two-adic
valuation formula \(v_2(j!)=j-s_2(j)\) implies

\[
2j-2s_2(j)\le n-s_2(n),\qquad
j-k\le s_2(j)\le\lfloor\log_2 n\rfloor+1.
\]

Here \(j\le n\) follows immediately from divisibility. Put
\(h=j!/k!\). Then \(h^2\mid C_k\), and \(h\) is a product
of at most \(\lfloor\log_2 n\rfloor+1\) integers at most
\(n\). Therefore

\[
|T_h|\le\omega(h)\le\log_2 h
\le(\lfloor\log_2 n\rfloor+1)\log_2 n
=O((\log n)^2),
\]

which falls within (L11.1), for example with \(\varepsilon=1/4\).
This proves (L11.6), with the same unquantified analytic onset.

The extension is nonempty at actual small inputs: \(n=10\) and
\(n=11\) both permit \(j=6>k=5\), with radicands seven and
77 respectively. At \(n=11\), the generator
\(351+40\sqrt{77}\) in the extra row squares to the generator
of row five. Thus the original prescribed chain is flat, but its
extension to the final integral factorial row has relative index two.
This is a direct finite calculation, not an application of an eventual
theorem at eleven. Experiment H checks these two maximum rows by
divisibility and by independent prime-valuation capacity tests; their
generators are checked by continued fractions and exhaustive smaller-
coordinate enumeration. This is a controlled extension adding
information outside the prescribed chain, not a contradiction to
PRO-03-L2's characterization inside that chain.


#### Hostile review of the continuation

The central analytic dependencies are precisely (L11.2) and
(L11.3), carried forward from derived baseline V1.4 as used in
V1.8, not freshly proved from an accessible copy of Sander's theorem. The elementary finite
lemma and its experiment do not depend on it. None of the asymptotic
corollaries has a numerical onset, and the 834 finite cases do not
fill that gap. The tests are sufficient, not necessary: the four
unresolved pairs are not Brown candidates certified to survive all
other tests. The local-index application uses top-order primitivity;
removing that premise would invalidate the use of \(M_p\) as a
bound for the Brown unit's full index in the larger order. All orders
in the new statements use the integer basis, so half-integral maximal
units have not been silently included. The new conclusions remain
AI deductions pending independent mathematical review.


## References and source limits

### Pinned project sources

All links in this list use the observed base, not a moving branch.

- **[B0]** *Brocard–Ramanujan problem*: [README](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/README.md),
  [claims database](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql),
  [claim index](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/INDEX.md).
  AI-authored project material, observed 2026-12-12. Its own disclosure
  distinguishes machine checks, AI reviews, and the absence of human review.
- **[B1]** *V1 — The Pell equation from a central binomial coefficient*,
  [V-carry-orders](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/V-carry-orders.md),
  especially V1.1, V1.4–V1.9; [V1.7 digest](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/V1.7.md).
  Read together with its SQL statements and reviews 346 and 449.
- **[B2]** *V third investigation — recursive norm descent and small-conductor witnesses*, 2026-12-10,
  [V-recursive-descent](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/V-recursive-descent.md),
  V1.13–V1.15.
- **[B3]** *Factorial Pell surfaces and the arithmetic of specialization*,
  [R-factorial-pell-surfaces](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-factorial-pell-surfaces.md),
  R4.21–R4.23, especially the first-return excess and the \(n=10\) example.
- **[B4]** [A-pell-multiprime-plateaus](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/A-pell-multiprime-plateaus.md),
  Sections 2–5 and claims A6.48–A6.50: lifting, exact valuation
  signatures, conductor growth, and the ramified-three exception.
- **[B5]** [A6 exact-dilation proof](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/docs/research/A6-exact-dilation-proof.md),
  Theorem 1b and Theorem 5; [A-pell-exact-dilation-spectrum](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/A-pell-exact-dilation-spectrum.md),
  A6.67. The SQL record cites AI review 648; that is not human review.
- **[B6]** [A-pell-conductor-closure](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/A-pell-conductor-closure.md),
  A6.75–A6.76. Written arguments recorded as `heuristic` at this base.
- **[B7]** *Which factorial prime powers can lie on the same side of a solution?*,
  [R-pell-block-signs](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-pell-block-signs.md),
  R4.10–R4.12. This is the closest existing finite-precision
  comparison; its varying coordinate must not be conflated with our
  varying radicand.

### External mathematical sources inspected

- **[E1]** Keith Conrad, *Pell's Equation, I*, undated author's notes,
  University of Connecticut. [Author PDF](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/pelleqn1.pdf).
  Lemma 5.2 and Theorem 5.3, pp. 6–7, give ordering and generation;
  Theorem 7.5, pp. 12–13, separates the norm \(-1\) and norm \(+1\)
  powers. Inspected 2026-12-12. No publication year is inferred.
- **[E2]** Michael Stoll, *Introductory Number Theory*, Spring 2006,
  Course 100 331, university lecture notes.
  [Author PDF](https://www.mathe2.uni-bayreuth.de/stoll/lecture-notes/IntroductoryNumberTheory.pdf).
  Section 21, pp. 43–49, especially Theorem 21.7 and the subsequent
  continued-fraction development. Used as classical background.
- **[E3]** Gene S. Kopp and Jeffrey C. Lagarias (2025), *Ray class
  groups and ray class fields for orders of number fields*,
  **Essential Number Theory 4(1)**, 1–65.
  DOI: [10.2140/ent.2025.4.1](https://doi.org/10.2140/ent.2025.4.1);
  [arXiv:2212.09177](https://arxiv.org/abs/2212.09177).
  Theorem 6.5, Section 6.2; the inspected November 30, 2024 author
  version has the statement on p. 33:
  [author PDF](https://gskopp.com/wp-content/uploads/2024/12/rayclassgroupsrayclassfields_kopplagarias.pdf).
  The general exact sequence supplies comparison context. No class-number
  assertion is needed to prove our main negative result.
- **[E4]** Carlo Sanna (2016), *The p-adic valuation of Lucas
  sequences*, **The Fibonacci Quarterly 54(2)**, 118–124.
  [Journal PDF](https://fq.math.ca/Papers1/54-2/Sanna02242016.pdf).
  Theorem 1.5 and Corollaries 1.6–1.7, p. 119, distinguish the
  ramified initial depth from subsequent lifting. The inspected PDF
  contains the proof. Our integer-order specialization is proved in
  Section 4, so it does not depend on importing an unchecked convention
  for the Lucas parameters.
- **[E5]** Andrew Granville (1997), *Arithmetic properties of binomial
  coefficients I: Binomial coefficients modulo prime powers*,
  **Canadian Mathematical Society Conference Proceedings 20**, 253–275
  (pagination as listed on the author's publication page).
  [Author publication record](https://intra.dms.umontreal.ca/~andrew/1997.php);
  [author's electronic introduction](https://dms.umontreal.ca/~andrew/Binomial/intro.html),
  paragraph on Kummer's carry formula. Formula (5.1) is independently
  proved here from factorial valuations.

- **[E6]** J. Barkley Rosser and Lowell Schoenfeld (1962), *Approximate
  formulas for some functions of prime numbers*, Illinois Journal of
  Mathematics **6**(1), 64–94. DOI:
  <https://doi.org/10.1215/ijm/1255631807>. Theorem 3 and its corollary,
  p. 69; Theorem 6, p. 70; equation (2.31), p. 68. The primary article
  was inspected in the scanned copy at
  <https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf>.

### Analytic input carried forward, not fully reverified here

- **[E7]** J. W. Sander (1992), *Prime power divisors of binomial
  coefficients*, Journal für die reine und angewandte Mathematik
  **430**, 1–20. DOI: <https://doi.org/10.1515/crll.1992.430.1>.
  The pinned baseline identifies the conventions on p. 2 and Theorem 2
  on p. 13 as inputs to V1.4. Publisher metadata and the primary first
  page were accessible; direct attempts to retrieve the complete cited
  PDF at <https://d-nb.info/1211032906/34> and the DigiZeitschriften
  copy failed in this continuation. No secondary AI summary is treated
  as verification. L11 states its carried-forward analytic premises
  explicitly and proves the downstream implications; L1–L10 do not
  depend on this analytic input.

### Inaccessible or unverified leads; no dependency

Bruce C. Berndt and William F. Galway (2000), *On the
Brocard–Ramanujan Diophantine equation \(n!+1=m^2\)*,
**The Ramanujan Journal 4(1)**, 41–42,
[DOI 10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276):
bibliographic metadata and the baseline's statement were available, but
the attempted author-PDF retrieval was inaccessible in this session.
Its search result was not rerun or used as a finite input to our proofs.
The original Kummer (1852) paper was identified bibliographically but its
theorem text was not inspected; no claim of having verified that original
source is made. Neither lead is needed for the conclusions above.



## Appendix A — Complete runnable experiments

Save each Python block under its indicated filename. Run with ordinary
Python, without `-O`, so that the exact assertions remain active. No
third-party package is required. Each output block is the complete
stdout from a successful run with exit code zero; the explicit caps and
single-method qualifications in Experiment E remain part of that result.

For convenience, from a fresh working directory containing this
manuscript at its intended path, the following command extracts all eight
programs. The individual run commands follow their program titles.

```bash
python3 - <<'EXTRACT'
from pathlib import Path
import re
report = Path('docs/research/2026-12-12-pro-03-binomial-pell.md')
pattern = r'<!-- runnable: ([A-Za-z0-9_.-]+) -->\n```python\n(.*?)\n```'
programs = re.findall(pattern, report.read_text(), re.S)
# Fix: the first five programs were joined by three more in the continuation.
assert len(programs) == 8
for name, code in programs:
    Path(name).write_text(code + '\n')
EXTRACT
```

### Experiment A — Required cases, exact-coordinate checks, and artificial chains

Includes every row of the required cases, the n=11 negative control, the small Brown-verdict comparison, composite-ratio controls, and both artificial families.

**Save as:** `check_pro03.py`. **Exact command:**

```bash
python3 check_pro03.py
```

<!-- runnable: check_pro03.py -->
```python
#!/usr/bin/env python3
"""Exact-arithmetic, standard-library-only checks for PRO-03.

Run: python3 check_pro03.py
No numerical decision uses floating point.
"""

from math import factorial, gcd, isqrt


def cf_fundamental(d, max_steps=1_000_000):
    """Least positive solution of x*x-d*y*y=1 by sqrt(d) convergents."""
    a0 = isqrt(d)
    assert 1 < d and a0 * a0 != d
    m, den, a = 0, 1, a0
    p_old, p = 0, 1
    q_old, q = 1, 0
    for steps in range(1, max_steps + 1):
        p_old, p = p, a * p + p_old
        q_old, q = q, a * q + q_old
        if p * p - d * q * q == 1:
            return p, q, steps
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
    raise RuntimeError(("continued-fraction step cap exceeded", d, max_steps))


def coordinate_enumeration(d, bound):
    """Independent exact enumeration of EVERY coordinate 1 <= y <= bound."""
    found = []
    for y in range(1, bound + 1):
        x = isqrt(d * y * y + 1)
        if x * x - d * y * y == 1:
            found.append((x, y))
    return found


def multiply(d, u, v):
    x, y = u
    xx, yy = v
    return x * xx + d * y * yy, x * yy + y * xx


def first_return(d, unit, modulus):
    """First power whose sqrt(d) coefficient is 0 modulo modulus.

    The invertible multiplication map acts on at most modulus**2 states.
    The scalar-return set is a subgroup of the generated cyclic group.
    """
    assert modulus >= 2
    x, y = unit
    assert x * x - d * y * y == 1
    a, b = 1, 0
    for exponent in range(1, modulus * modulus + 1):
        a, b = (a * x + d * b * y) % modulus, (a * y + b * x) % modulus
        if b == 0:
            return exponent
    raise AssertionError("invertible finite orbit did not return")


def power(d, unit, exponent):
    result = (1, 0)
    for _ in range(exponent):
        result = multiply(d, result, unit)
    return result


def factorial_coordinate_in_orbit(d, unit, target):
    """Independent of direct testing of n!+1; use the Pell recurrence."""
    x, y = unit
    while y < target:
        x, y = multiply(d, (x, y), unit)
    return y == target


def primes_through(bound):
    return [
        p for p in range(2, bound + 1) if all(p % q for q in range(2, isqrt(p) + 1))
    ]


def valuation(value, prime):
    assert value > 0
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def factorial_valuation(n, prime):
    result = 0
    while n:
        n //= prime
        result += n
    return result


def addition_carries(k, prime):
    """Number of carries in adding k+k in base prime."""
    carries, incoming = 0, 0
    while k:
        digit = k % prime
        incoming = (2 * digit + incoming) // prime
        carries += incoming
        k //= prime
    return carries


def main():
    print("REQUIRED CASES: CF versus coordinate enumeration plus unit recurrence")
    print("n k C_k x_k y_k k! Brown relative_indices")
    for n in (4, 5, 6, 7, 8, 10, 11):
        k = n // 2
        f, target = factorial(n), factorial(k)
        d = f // (target * target)
        x, y, _ = cf_fundamental(d)
        # This proves the endpoint's first coordinate independently of CF.
        enumerated = coordinate_enumeration(d, y)
        assert enumerated == [(x, y)]
        current_d, current_unit = d, enumerated[0]
        indices = []
        rows = [(k, current_d, *current_unit)]
        # Work from the largest order downwards without continued fractions.
        for j in range(k - 1, 0, -1):
            ratio = j + 1
            exponent = first_return(current_d, current_unit, ratio)
            xx, yy = power(current_d, current_unit, exponent)
            assert yy % ratio == 0
            current_d *= ratio * ratio
            current_unit = (xx, yy // ratio)
            # Compare with a separately run continued fraction for this row.
            assert cf_fundamental(current_d)[:2] == current_unit
            indices.append(exponent)
            rows.append((j, current_d, *current_unit))
        brown = isqrt(f + 1) ** 2 == f + 1
        assert brown == factorial_coordinate_in_orbit(d, (x, y), target)
        print(n, k, d, x, y, target, brown, list(reversed(indices)))
        print(" rows (j,C_j,x_j,y_j):", list(reversed(rows)))

    print("BROWN RANGE: direct isqrt versus continued fractions and Pell powers")
    direct, pell, divisible = [], [], []
    for n in range(2, 31):
        f, target = factorial(n), factorial(n // 2)
        d = f // (target * target)
        unit = cf_fundamental(d)[:2]
        if isqrt(f + 1) ** 2 == f + 1:
            direct.append(n)
        if factorial_coordinate_in_orbit(d, unit, target):
            pell.append(n)
        if n >= 4 and unit[1] % target == 0:
            divisible.append((n, unit[1] // target))
    assert direct == pell
    print("range 2..30: direct =", direct, "; Pell =", pell)
    print("range 4..30 with k! dividing fundamental y: (n,y/k!) =", divisible)

    print("PRIME-POWER AND COMPOSITE NEGATIVE CONTROLS")
    for modulus in (2, 3, 4, 8, 9, 12, 16, 25, 27, 36):
        exponent = first_return(2, (3, 2), modulus)
        x, y = power(2, (3, 2), exponent)
        # Independent CF calculation for the restricted order.
        assert cf_fundamental(2 * modulus * modulus)[:2] == (x, y // modulus)
        print("D=2 unit=(3,2) modulus=", modulus, "first_return=", exponent)

    print("ARTIFICIAL CHAINS: t=1..4 and k=1..7")
    count = 0
    for k in range(1, 8):
        target = factorial(k)
        for t in range(1, 5):
            d = t * t * target * target + 2 * t
            m = t * target * target + 1
            # CF and complete small-coordinate enumeration independently agree.
            assert cf_fundamental(d)[:2] == (m, target)
            assert coordinate_enumeration(d, target) == [(m, target)]
            # Check every row and every relative index.
            for j in range(1, k + 1):
                dj = d * (target // factorial(j)) ** 2
                assert cf_fundamental(dj)[:2] == (m, factorial(j))
                if j < k:
                    next_d = d * (target // factorial(j + 1)) ** 2
                    assert first_return(next_d, (m, factorial(j + 1)), j + 1) == 1
            count += 1
    print("passed", count, "artificial chains; every relative index is 1")
    k, t = 4, 1
    target = factorial(k)
    d, m = t * t * target * target + 2 * t, t * target * target + 1
    print("example: k=4 t=1 C=", d, "unit=", (m, target))
    print(
        " rows:",
        [
            (j, d * (target // factorial(j)) ** 2, m, factorial(j))
            for j in range(1, k + 1)
        ],
    )

    print("CARRY-VALUATION-PRESERVING ARTIFICIAL CHAINS")
    valuation_checks, row_checks, enumeration_checks = 0, 0, 0
    for n in range(4, 31):
        k = n // 2
        f, target = factorial(n), factorial(k)
        c = f // (target * target)
        assert c % 2 == 0 and f % 8 == 0
        t = c // 2
        extra = 1 + f // 4
        d = c * extra
        m = f // 2 + 1
        assert gcd(extra, f) == 1
        assert d == t * t * target * target + 2 * t
        for p in primes_through(n):
            legendre = factorial_valuation(n, p) - 2 * factorial_valuation(k, p)
            carries = addition_carries(k, p) + (valuation(n, p) if n % 2 else 0)
            assert valuation(c, p) == legendre == carries == valuation(d, p)
            valuation_checks += 1
        for j in range(1, k + 1):
            dj = d * (target // factorial(j)) ** 2
            assert cf_fundamental(dj)[:2] == (m, factorial(j))
            if j < k:
                next_d = d * (target // factorial(j + 1)) ** 2
                assert first_return(next_d, (m, factorial(j + 1)), j + 1) == 1
            row_checks += 1
            if n <= 14:
                assert coordinate_enumeration(dj, factorial(j)) == [(m, factorial(j))]
                enumeration_checks += 1
    print(
        "range n=4..30:",
        valuation_checks,
        "prime valuations and",
        row_checks,
        "CF rows passed; every relative index is 1",
    )
    print(
        "independent complete coordinate enumeration n=4..14:",
        enumeration_checks,
        "rows passed",
    )
    print("example n=7: C=140, extra=1261=13*97, D=176540, fundamental=(2521,6)")

    print("NORM -1 CONTROL")
    assert 1 * 1 - 2 * 1 * 1 == -1
    assert multiply(2, (1, 1), (1, 1)) == (3, 2)
    assert cf_fundamental(2)[:2] == (3, 2)
    assert cf_fundamental(8)[:2] == (3, 1)
    assert first_return(2, (3, 2), 2) == 1
    print("Z[2sqrt(2)] subset Z[sqrt(2)]: totally-positive index 1;")
    print("the smaller positive-real unit 1+sqrt(2) has norm -1 and is absent.")

    print("HALF-INTEGRAL CONTROL")
    # Pairs (x,y) represent (x+y sqrt(5))/2 in the maximal order.
    a, b = 2, 0
    powers = []
    for _ in range(3):
        assert (3 * a + 5 * b) % 2 == 0 and (a + 3 * b) % 2 == 0
        a, b = (3 * a + 5 * b) // 2, (a + 3 * b) // 2
        powers.append((a, b))
    assert powers == [(3, 1), (7, 3), (18, 8)]
    assert cf_fundamental(5)[:2] == (9, 4)
    assert cf_fundamental(20)[:2] == (9, 2)
    print("((3+sqrt(5))/2)^r numerator pairs for r=1,2,3:", powers)
    print("first integer-coefficient return is r=3, giving 9+4sqrt(5).")
    print("C_3 at n=6 is 20 and its generator is 9+2sqrt(20).")

    print("BROWN CONTROL IN A PROPER ORDER")
    assert cf_fundamental(35)[:2] == (6, 1)
    assert multiply(35, (6, 1), (6, 1)) == (71, 12)
    assert cf_fundamental(140)[:2] == (71, 6)
    print("n=7: 71+6sqrt(140)=(6+sqrt(35))^2;")
    print("fundamental in Z[sqrt(140)], but a square in the maximal order.")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
```

**Complete recorded output (exit code 0):**

<!-- expected-output: check_pro03.py -->
```text
REQUIRED CASES: CF versus coordinate enumeration plus unit recurrence
n k C_k x_k y_k k! Brown relative_indices
4 2 6 5 2 2 True [1]
 rows (j,C_j,x_j,y_j): [(1, 24, 5, 1), (2, 6, 5, 2)]
5 2 30 11 2 2 True [1]
 rows (j,C_j,x_j,y_j): [(1, 120, 11, 1), (2, 30, 11, 2)]
6 3 20 9 2 6 False [1, 2]
 rows (j,C_j,x_j,y_j): [(1, 720, 161, 6), (2, 180, 161, 12), (3, 20, 9, 2)]
7 3 140 71 6 6 True [1, 1]
 rows (j,C_j,x_j,y_j): [(1, 5040, 71, 1), (2, 1260, 71, 2), (3, 140, 71, 6)]
8 4 70 251 30 24 False [2, 1, 2]
 rows (j,C_j,x_j,y_j): [(1, 40320, 31752504001, 158131255), (2, 10080, 126001, 1255), (3, 1120, 126001, 3765), (4, 70, 251, 30)]
10 5 252 127 8 120 False [1, 1, 1, 3]
 rows (j,C_j,x_j,y_j): [(1, 3628800, 8193151, 4301), (2, 907200, 8193151, 8602), (3, 100800, 8193151, 25806), (4, 6300, 8193151, 103224), (5, 252, 127, 8)]
11 5 2772 246401 4680 120 False [1, 1, 1, 1]
 rows (j,C_j,x_j,y_j): [(1, 39916800, 246401, 39), (2, 9979200, 246401, 78), (3, 1108800, 246401, 234), (4, 69300, 246401, 936), (5, 2772, 246401, 4680)]
BROWN RANGE: direct isqrt versus continued fractions and Pell powers
range 2..30: direct = [4, 5, 7] ; Pell = [4, 5, 7]
range 4..30 with k! dividing fundamental y: (n,y/k!) = [(4, 1), (5, 1), (7, 1), (11, 39)]
PRIME-POWER AND COMPOSITE NEGATIVE CONTROLS
D=2 unit=(3,2) modulus= 2 first_return= 1
D=2 unit=(3,2) modulus= 3 first_return= 2
D=2 unit=(3,2) modulus= 4 first_return= 2
D=2 unit=(3,2) modulus= 8 first_return= 4
D=2 unit=(3,2) modulus= 9 first_return= 6
D=2 unit=(3,2) modulus= 12 first_return= 2
D=2 unit=(3,2) modulus= 16 first_return= 8
D=2 unit=(3,2) modulus= 25 first_return= 15
D=2 unit=(3,2) modulus= 27 first_return= 18
D=2 unit=(3,2) modulus= 36 first_return= 6
ARTIFICIAL CHAINS: t=1..4 and k=1..7
passed 28 artificial chains; every relative index is 1
example: k=4 t=1 C= 578 unit= (577, 24)
 rows: [(1, 332928, 577, 1), (2, 83232, 577, 2), (3, 9248, 577, 6), (4, 578, 577, 24)]
CARRY-VALUATION-PRESERVING ARTIFICIAL CHAINS
range n=4..30: 178 prime valuations and 223 CF rows passed; every relative index is 1
independent complete coordinate enumeration n=4..14: 47 rows passed
example n=7: C=140, extra=1261=13*97, D=176540, fundamental=(2521,6)
NORM -1 CONTROL
Z[2sqrt(2)] subset Z[sqrt(2)]: totally-positive index 1;
the smaller positive-real unit 1+sqrt(2) has norm -1 and is absent.
HALF-INTEGRAL CONTROL
((3+sqrt(5))/2)^r numerator pairs for r=1,2,3: [(3, 1), (7, 3), (18, 8)]
first integer-coefficient return is r=3, giving 9+4sqrt(5).
C_3 at n=6 is 20 and its generator is 9+2sqrt(20).
BROWN CONTROL IN A PROPER ORDER
n=7: 71+6sqrt(140)=(6+sqrt(35))^2;
fundamental in Z[sqrt(140)], but a square in the maximal order.
ALL CHECKS PASSED
```

### Experiment B — Prime-power formula versus modular recurrence and order-by-order continued fractions

The exact input set is C=2,...,50 excluding squares and q=1,...,36. The ramified-three, dyadic, LCM, and n=11 controls are part of the same runnable program.

**Save as:** `check_indices.py`. **Exact command:**

```bash
python3 check_indices.py
```

<!-- runnable: check_indices.py -->
```python
from math import factorial, isqrt, lcm


def pell(C):
    a0 = isqrt(C)
    assert a0 * a0 != C
    u, d, a = 0, 1, a0
    hm2, hm1, km2, km1 = 0, 1, 1, 0
    while True:
        h, k = a * hm1 + hm2, a * km1 + km2
        if h * h - C * k * k == 1:
            return h, k
        hm2, hm1, km2, km1 = hm1, h, km1, k
        u = d * a - u
        d = (C - u * u) // d
        a = (a0 + u) // d


def mul(C, z, w):
    a, b = z
    c, d = w
    return a * c + C * b * d, a * d + b * c


def power(C, unit, e):
    ans = (1, 0)
    while e:
        if e & 1:
            ans = mul(C, ans, unit)
        unit = mul(C, unit, unit)
        e //= 2
    return ans


def factors(q):
    ans = []
    p = 2
    while p * p <= q:
        e = 0
        while q % p == 0:
            q //= p
            e += 1
        if e:
            ans.append((p, e))
        p += 1
    if q > 1:
        ans.append((q, 1))
    return ans


def valuation(x, p):
    assert x != 0
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def direct_rank(C, unit, q):
    if q == 1:
        return 1
    a, b = unit
    x, y = 1, 0
    for r in range(1, q * q + 1):
        x, y = (a * x + C * b * y) % q, (a * y + b * x) % q
        if y == 0:
            return r
    raise AssertionError((C, q))


def formula_rank(C, unit, q):
    ans = 1
    for p, e in factors(q):
        r = direct_rank(C, unit, p)
        z = valuation(power(C, unit, r)[1], p)
        ans = lcm(ans, r * p ** max(0, e - z))
    return ans


count = 0
for C in range(2, 51):
    if isqrt(C) ** 2 == C:
        continue
    unit = pell(C)
    for q in range(1, 37):
        r = formula_rank(C, unit, q)
        assert direct_rank(C, unit, q) == r
        x, y = pell(C * q * q)
        assert power(C, unit, r) == (x, q * y)
        count += 1
print("index triples (prime-power formula, modular recurrence, independent CF):", count)
print("ramified-three control: C=15, unit=(4,1)")
for q in (3, 9, 27, 81, 12, 36):
    print(q, direct_rank(15, (4, 1), q))
print("two-adic controls: C, unit, ranks at 2,4,8,16,32")
for C in (2, 3, 7, 8, 12, 15, 24):
    u = pell(C)
    print(C, u, [direct_rank(C, u, q) for q in (2, 4, 8, 16, 32)])
print("composite control: C=2, unit=(3,2), rank(9),rank(4),rank(36)")
print(*[direct_rank(2, (3, 2), q) for q in (9, 4, 36)])
print("genuine flat non-Brown chain: n=11")
C = 2772
u = pell(C)
hits = []
for y in range(1, 4681):
    x = isqrt(C * y * y + 1)
    if x * x == C * y * y + 1:
        hits.append((x, y))
assert hits == [u] == [(246401, 4680)]
print("CF and y=1..4680 enumeration:", hits)
F = factorial(11)
r = isqrt(F + 1)
assert r * r < F + 1 < (r + 1) * (r + 1)
print("square bracket:", r * r, F + 1, (r + 1) * (r + 1))
for j in range(1, 6):
    Cj = F // factorial(j) ** 2
    bj = 39 * factorial(j)
    assert 246401**2 - Cj * bj * bj == 1
    assert direct_rank(C, u, factorial(5) // factorial(j)) == 1
    print("row:", j, Cj, 246401, bj)
```

**Complete recorded output (exit code 0):**

<!-- expected-output: check_indices.py -->
```text
index triples (prime-power formula, modular recurrence, independent CF): 1548
ramified-three control: C=15, unit=(4,1)
3 3
9 3
27 9
81 27
12 6
36 6
two-adic controls: C, unit, ranks at 2,4,8,16,32
2 (3, 2) [1, 2, 4, 8, 16]
3 (2, 1) [2, 2, 4, 8, 16]
7 (8, 3) [2, 2, 2, 2, 4]
8 (3, 1) [2, 4, 8, 16, 32]
12 (7, 2) [1, 2, 4, 8, 16]
15 (4, 1) [2, 2, 2, 4, 8]
24 (5, 1) [2, 4, 8, 16, 32]
composite control: C=2, unit=(3,2), rank(9),rank(4),rank(36)
6 2 6
genuine flat non-Brown chain: n=11
CF and y=1..4680 enumeration: [(246401, 4680)]
square bracket: 39904489 39916801 39917124
row: 1 39916800 246401 39
row: 2 9979200 246401 78
row: 3 1108800 246401 234
row: 4 69300 246401 936
row: 5 2772 246401 4680
```

### Experiment C — Finite congruence precision with exact fundamental factorial coordinates

The tested moduli are rad(n!)**h for n=4,...,14 and h=1,2,3. Exhaustive polynomial-root comparisons are restricted to n=4,...,7 and h=1,2; every tested Pell row has an independent coordinate enumeration.

**Save as:** `pro03_precision_control.py`. **Exact command:**

```bash
python3 pro03_precision_control.py
```

<!-- runnable: pro03_precision_control.py -->
```python
#!/usr/bin/env python3
"""Exact finite-precision negative controls for PRO-03; stdlib only."""

from math import factorial, gcd, isqrt, prod


def primes_up_to(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def valuation(a, p):
    assert a > 0
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def hensel_crt_root(A, primes, h):
    """Unique root of q+A*q*q-1 modulo product(p**h)."""
    answer, modulus = 0, 1
    for p in primes:
        assert A % p == 0
        q, power = 1, p
        for _ in range(1, h):
            f = q + A * q * q - 1
            assert f % power == 0
            digit = -(f // power) % p  # derivative is 1 modulo p
            q += digit * power
            power *= p
            assert (q + A * q * q - 1) % power == 0
        correction = ((q - answer) * pow(modulus, -1, power)) % power
        answer += modulus * correction
        modulus *= power
    assert 0 < answer < modulus
    return answer, modulus


def fundamental_cf(D):
    """First positive Pell solution by exact continued fractions."""
    a0 = isqrt(D)
    assert a0 * a0 < D
    m, d, a = 0, 1, a0
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    steps = 0
    while True:
        x, y = a * pm1 + pm2, a * qm1 + qm2
        steps += 1
        if y > 0 and x * x - D * y * y == 1:
            return x, y, steps
        pm2, pm1, qm2, qm1 = pm1, x, qm1, y
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d


def first_solution_by_coordinates(D, upper):
    """Independent exact enumeration, including every 1 <= y <= upper."""
    for y in range(1, upper + 1):
        z = D * y * y + 1
        x = isqrt(z)
        if x * x == z:
            return x, y
    return None


def main():
    controls = chain_rows = valuation_checks = 0
    brute_cases = brute_residues = 0
    max_cf_steps = 0
    max_coordinate = 0
    for n in range(4, 15):
        F, L = factorial(n), factorial(n // 2)
        C, A = F // (L * L), F // 4
        primes = primes_up_to(n)
        radical = prod(primes)
        assert C % 2 == 0
        for h in range(1, 4):
            Q, M = hensel_crt_root(A, primes, h)
            assert M == radical**h
            R = Q * (1 + A * Q)
            Cnew = C * R
            Fnew = F * R
            x = 1 + (F // 2) * Q
            assert R > 1 and (R - 1) % M == 0
            assert gcd(R, F) == 1
            assert Cnew % M == C % M
            assert x * x - Cnew * L * L == 1
            controls += 1
            max_coordinate = max(max_coordinate, L)
            for j in range(1, n // 2 + 1):
                J = factorial(j)
                old = F // (J * J)
                new = Fnew // (J * J)
                assert new == old * R and (new - old) % M == 0
                for p in primes:
                    assert valuation(new, p) == valuation(old, p)
                    valuation_checks += 1
                a, b, steps = fundamental_cf(new)
                assert (a, b) == (x, J)
                assert first_solution_by_coordinates(new, J) == (x, J)
                max_cf_steps = max(max_cf_steps, steps)
                chain_rows += 1
            if n <= 7 and h <= 2:
                roots = [q for q in range(M) if (q + A * q * q - 1) % M == 0]
                assert roots == [Q]
                brute_cases += 1
                brute_residues += M
    print("n=4..14; h=1..3; M=rad(n!)**h")
    print(f"controls={controls}; chain_rows={chain_rows}")
    print(f"small_prime_valuation_checks={valuation_checks}")
    print(f"CF_vs_coordinate_enumeration={chain_rows}; max_coordinate={max_coordinate}")
    print(f"max_CF_convergents={max_cf_steps}")
    print(f"brute_root_cases={brute_cases}; brute_residues={brute_residues}")
    print("all exact assertions passed")


if __name__ == "__main__":
    main()
```

**Complete recorded output (exit code 0):**

<!-- expected-output: pro03_precision_control.py -->
```text
n=4..14; h=1..3; M=rad(n!)**h
controls=33; chain_rows=141
small_prime_valuation_checks=648
CF_vs_coordinate_enumeration=141; max_coordinate=5040
max_CF_convergents=2
brute_root_cases=8; brute_residues=46212
all exact assertions passed
```

### Experiment D — Deep first returns and actual passing/rejecting controls

Includes nine artificial deep-return examples, the inconclusive n=16 depth condition, and the rejecting n=26 condition. The n=16 top generator is independently transferred from the completely enumerated larger-order generator.

**Save as:** `pro03_extension_controls.py`. **Exact command:**

```bash
python3 pro03_extension_controls.py
```

<!-- runnable: pro03_extension_controls.py -->
```python
#!/usr/bin/env python3
"""Exact controlled-extension and deep-return checks for PRO-03."""

from math import factorial, isqrt


def cf(d):
    a0 = isqrt(d)
    assert a0 * a0 < d
    u, den, a = 0, 1, a0
    pp, p, qq, q = 0, 1, 1, 0
    while True:
        pp, p = p, a * p + pp
        qq, q = q, a * q + qq
        if p * p - d * q * q == 1:
            return p, q
        u = den * a - u
        den = (d - u * u) // den
        a = (a0 + u) // den


def enumerate_coordinates(d, limit):
    result = []
    for y in range(1, limit + 1):
        x = isqrt(d * y * y + 1)
        if x * x - d * y * y == 1:
            result.append((x, y))
    return result


def rank(d, x, y, p):
    a, b = 1, 0
    for r in range(1, p * p + 1):
        a, b = (a * x + d * b * y) % p, (a * y + b * x) % p
        if b == 0:
            return r
    raise AssertionError("no scalar return")


def valuation(a, p):
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


count = 0
for k in range(3, 8):
    L = factorial(k)
    for p in range(3, k + 1, 2):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        x = p * L // 2
        d, C = x * x - 1, p * p * (x * x - 1)
        target = (2 * x * x - 1, L)
        assert cf(d) == (x, 1)
        assert enumerate_coordinates(d, 1) == [(x, 1)]
        assert rank(d, x, 1, p) == 2
        assert valuation(C, p) == 2
        assert valuation(2 * x, p) == 1 + valuation(L, p)
        assert cf(C) == target
        assert enumerate_coordinates(C, L) == [target]
        count += 1
print("artificial deep-return controls k=3..7, odd primes p<=k:", count)
print("all CF, coordinate-enumeration, rank, and valuation checks passed")
n, p = 16, 3
L = factorial(n // 2)
C = factorial(n) // (L * L)
d = C // (p * p)
assert C == 12870 and d == 1430
assert cf(d) == (13311, 352)
assert enumerate_coordinates(d, 352) == [(13311, 352)]
assert rank(d, 13311, 352, p) == 2
# Independently transfer the enumerated larger-order generator by recurrence.
return_coefficient = 2 * 13311 * 352
top_pair = (2 * 13311**2 - 1, return_coefficient // p)
assert return_coefficient == 9370944
assert cf(C) == top_pair == (354365441, 3123648)
assert valuation(return_coefficient, 3) == 3
assert 1 + valuation(L, 3) == 3
assert top_pair[1] != L
print("n=16: C=12870, d=1430, larger unit=(13311,352), relative index=2")
print("first-return coefficient=9370944, v3=3; required 1+v3(8!)=3")
print("top fundamental=(354365441,3123648), target 8!=40320; depth passes")
n, p = 26, 5
L = factorial(n // 2)
C = factorial(n) // (L * L)
d = C // (p * p)
assert C == 10400600 and d == 416024 == 645**2 - 1
assert cf(d) == (645, 1)
assert enumerate_coordinates(d, 1) == [(645, 1)]
assert rank(d, 645, 1, p) == 2
assert cf(C) == (832049, 258)
assert enumerate_coordinates(C, 258) == [(832049, 258)]
assert valuation(2 * 645, p) == 1
assert 1 + valuation(L, p) == 3
print("n=26: C=10400600, d=416024, larger unit=(645,1), relative index=2")
print("first-return coefficient=1290, v5=1; required 1+v5(13!)=3")
print("top fundamental=(832049,258), target 13!=6227020800; depth rejects")
```

**Complete recorded output (exit code 0):**

<!-- expected-output: pro03_extension_controls.py -->
```text
artificial deep-return controls k=3..7, odd primes p<=k: 9
all CF, coordinate-enumeration, rank, and valuation checks passed
n=16: C=12870, d=1430, larger unit=(13311,352), relative index=2
first-return coefficient=9370944, v3=3; required 1+v3(8!)=3
top fundamental=(354365441,3123648), target 8!=40320; depth passes
n=26: C=10400600, d=416024, larger unit=(645,1), relative index=2
first-return coefficient=1290, v5=1; required 1+v5(13!)=3
top fundamental=(832049,258), target 13!=6227020800; depth rejects
```

### Experiment E — Exploratory bounded modular continued-fraction screen

Historical run: this screen alone was not independently cross-checked and its 100000-step cap left n=53 and n=60 unresolved. Experiment F later resolves both and cross-checks the entire range. The original code and output below are retained unchanged; no capped result was treated as an exclusion.

**Save as:** `search31_60.py`. **Exact command:**

```bash
python3 search31_60.py
```

<!-- runnable: search31_60.py -->
```python
#!/usr/bin/env python3
"""Bounded modular CF search, n=31..60, cap=100000 steps per radicand.

This is a discovery screen, not independently cross-checked evidence of
fundamentality. Norm-one fundamental coefficients are computed modulo
k! * rad(n!), with positive coordinate saturation at k!+1.
"""

from math import factorial, gcd, isqrt, prod


def primes_through(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def modular_fundamental(d, modulus, coordinate_limit, cap=100_000):
    a0 = isqrt(d)
    assert a0 * a0 != d
    m, den, a = 0, 1, a0
    pp, p, qq, q = 0, 1, 1, 0
    pps, ps, qqs, qs = 0, 1, 1, 0
    partials = []
    for step in range(1, cap + 1):
        partials.append(a)
        pp, p = p, (a * p + pp) % modulus
        qq, q = q, (a * q + qq) % modulus
        pps, ps = ps, min(coordinate_limit, a * ps + pps)
        qqs, qs = qs, min(coordinate_limit, a * qs + qqs)
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
        if (m, den, a) == (a0, 1, 2 * a0):
            # The convergent just computed has norm (-1)**step.
            if step % 2:
                # Square the norm -1 convergent without materializing it.
                p, q = (p * p + d * q * q) % modulus, (2 * p * q) % modulus
                qs = min(coordinate_limit, 2 * ps * qs)
            assert (p * p - d * q * q - 1) % modulus == 0
            return step, p, q, qs, partials
    return None


def exact_from_partials(d, partials):
    pp, p, qq, q = 0, 1, 1, 0
    for a in partials:
        pp, p = p, a * p + pp
        qq, q = q, a * q + qq
    assert p * p - d * q * q == (-1) ** len(partials)
    if len(partials) % 2:
        p, q = p * p + d * q * q, 2 * p * q
    assert p * p - d * q * q == 1
    return p, q


def main():
    # Independent exhaustive enumeration checks the modular algorithm on
    # norm -1, Brown, non-Brown, and divisible-but-not-exact controls.
    controls = (
        (2, 1, 3, 2),
        (6, 2, 5, 2),
        (30, 2, 11, 2),
        (20, 6, 9, 2),
        (140, 6, 71, 6),
        (70, 24, 251, 30),
        (252, 120, 127, 8),
        (2772, 120, 246401, 4680),
    )
    for d, l, expected_x, expected_y in controls:
        modulus = l * 2 * 3 * 5 * 7 * 11
        result = modular_fundamental(d, modulus, l + 1)
        assert result is not None
        _, xmod, ymod, ysat, _ = result
        found = []
        for y in range(1, expected_y + 1):
            x = isqrt(d * y * y + 1)
            if x * x - d * y * y == 1:
                found.append((x, y))
        assert found == [(expected_x, expected_y)]
        assert (xmod, ymod, ysat) == (
            expected_x % modulus,
            expected_y % modulus,
            min(l + 1, expected_y),
        )
    print("8 controls cross-checked by exhaustive coordinate enumeration")
    print("n C period L_divides_Y Y_gt_L quotient_coprime status")
    capped, divisible, candidates = [], [], []
    for n in range(31, 61):
        l = factorial(n // 2)
        f = factorial(n)
        d = f // (l * l)
        radical = prod(primes_through(n))
        modulus = l * radical
        result = modular_fundamental(d, modulus, l + 1)
        if result is None:
            capped.append(n)
            print(n, d, "CAP_100000", "unresolved")
            continue
        period, xmod, ymod, ysat, partials = result
        is_divisible = ymod % l == 0
        is_larger = ysat == l + 1
        quotient_coprime = is_divisible and gcd(ymod // l, radical) == 1
        print(n, d, period, is_divisible, is_larger, quotient_coprime, "screened")
        if is_divisible:
            divisible.append(n)
        if is_divisible and is_larger and quotient_coprime:
            candidates.append(n)
            # Reconstruct only if a rigorous loose bit bound is manageable.
            bound_bits = 2 * sum((a + 1).bit_length() for a in partials) + 10
            if bound_bits <= 100_000:
                x, y = exact_from_partials(d, partials)
                assert x % modulus == xmod and y % modulus == ymod
                assert y > l and y % l == 0 and gcd(y // l, f) == 1
                print(
                    "exact candidate",
                    n,
                    "x_bits",
                    x.bit_length(),
                    "y_bits",
                    y.bit_length(),
                )
                if y.bit_length() <= 10_000:
                    print("exact x =", x)
                    print("exact y =", y)
                    print("exact quotient y/L =", y // l)
            else:
                print(
                    "candidate exact reconstruction not attempted: loose bit bound",
                    bound_bits,
                )
    print("CAPPED_UNRESOLVED", capped)
    print("DIVISIBLE_ENDPOINTS", divisible)
    print("CANDIDATES", candidates)
    print("This modular screen has not been independently cross-checked.")


if __name__ == "__main__":
    main()
```

**Complete recorded output (exit code 0):**

<!-- expected-output: search31_60.py -->
```text
8 controls cross-checked by exhaustive coordinate enumeration
n C period L_divides_Y Y_gt_L quotient_coprime status
31 4808643120 88 False True False screened
32 601080390 396 False True False screened
33 19835652870 38 False True False screened
34 2333606220 50 False True False screened
35 81676217700 612 False True False screened
36 9075135300 660 False True False screened
37 335780006100 592 False True False screened
38 35345263800 168 False True False screened
39 1378465288200 596 False True False screened
40 137846528820 104 False True False screened
41 5651707681620 96 False True False screened
42 538257874440 970 False True False screened
43 23145088600920 364 False True False screened
44 2104098963720 886 False True False screened
45 94684453367400 18232 False True False screened
46 8233430727600 2068 False True False screened
47 386971244197200 3290 False True False screened
48 32247603683100 3492 False True False screened
49 1580132580471900 3432 False True False screened
50 126410606437752 8196 False True False screened
51 6446940928325352 18358 False True False screened
52 495918532948104 38280 False True False screened
53 26283682246249512 CAP_100000 unresolved
54 1946939425648112 8568 False True False screened
55 107081668410646160 53196 False True False screened
56 7648690600760440 64398 False True False screened
57 435975364243345080 11410 False True False screened
58 30067266499541040 9322 False True False screened
59 1773968723472921360 15784 False True False screened
60 118264581564861424 CAP_100000 unresolved
CAPPED_UNRESOLVED [53, 60]
DIVISIBLE_ENDPOINTS []
CANDIDATES []
This modular screen has not been independently cross-checked.
```

### Experiment F — Complete standalone squarefree-transfer cross-check

**Save as:** `pro03_squarefree_transfer.py`. **Exact command:**

```bash
python3 pro03_squarefree_transfer.py
```

<!-- runnable: pro03_squarefree_transfer.py -->
```python
#!/usr/bin/env python3
"""PRO-03: exact squarefree-order transfer versus direct modular CF.

Run: python3 pro03_squarefree_transfer.py
Input: every n=4,...,60; both CF routines cap at 250000 convergents.
Only Python's standard library is used. Do not run with -O.
"""

from math import factorial, gcd, isqrt, prod

CAP = 250_000


def primes(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def vp(x, p):
    assert x > 0
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def factorial_vp(n, p):
    e = 0
    while n:
        n //= p
        e += n
    return e


def direct_modular_cf(C, modulus, coordinate_limit):
    """Route A: streamed convergents of sqrt(C), modulo a specified modulus."""
    a0 = isqrt(C)
    assert a0 * a0 < C
    m, denominator, a = 0, 1, a0
    h0, h1, k0, k1 = 0, 1, 1, 0
    hs0, hs1, ks0, ks1 = 0, 1, 1, 0
    for period in range(1, CAP + 1):
        h0, h1 = h1, (a * h1 + h0) % modulus
        k0, k1 = k1, (a * k1 + k0) % modulus
        hs0, hs1 = hs1, min(coordinate_limit, a * hs1 + hs0)
        ks0, ks1 = ks1, min(coordinate_limit, a * ks1 + ks0)
        m = denominator * a - m
        numerator = C - m * m
        assert numerator % denominator == 0
        denominator = numerator // denominator
        a = (a0 + m) // denominator
        if (m, denominator, a) == (a0, 1, 2 * a0):
            if period % 2:
                h1, k1 = ((h1 * h1 + C * k1 * k1) % modulus, 2 * h1 * k1 % modulus)
                ks1 = min(coordinate_limit, 2 * hs1 * ks1)
            assert (h1 * h1 - C * k1 * k1 - 1) % modulus == 0
            return period, h1, k1, ks1
    raise RuntimeError(f"Route A capped: C={C}, cap={CAP}")


def matrix_mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h


def matrix_product(partials, start, stop):
    if stop - start == 1:
        return partials[start], 1, 1, 0
    middle = (start + stop) // 2
    return matrix_mul(
        matrix_product(partials, start, middle), matrix_product(partials, middle, stop)
    )


def squarefree_exact_cf(D):
    """Route B seed: full integer convergent by balanced matrix product.

    The seed is in Z[sqrt(D)], not implicitly in the maximal order.
    """
    root = isqrt(D)
    assert root * root < D
    P, Q = 0, 1
    partials = []
    for period in range(1, CAP + 1):
        a = (root + P) // Q
        partials.append(a)
        next_P = a * Q - P
        assert (D - next_P * next_P) % Q == 0
        Q, P = (D - next_P * next_P) // Q, next_P
        if Q == 1:
            assert P == root
            x, _, y, _ = matrix_product(partials, 0, len(partials))
            assert x * x - D * y * y == (-1) ** period
            if period % 2:
                x, y = x * x + D * y * y, 2 * x * y
            assert x * x - D * y * y == 1
            return period, x, y
    raise RuntimeError(f"Route B capped: D={D}, cap={CAP}")


def multiply(U, V, D):
    x, y = U
    a, b = V
    return x * a + D * y * b, x * b + y * a


def unit_power(U, exponent, D):
    out = (1, 0)
    while exponent:
        if exponent & 1:
            out = multiply(out, U, D)
        exponent //= 2
        if exponent:
            U = multiply(U, U, D)
    return out


def first_return(D, x, y, f):
    if f == 1:
        return 1
    a, b, X, Y = x % f, y % f, 1, 0
    # There are at most f**2 residue pairs; the unit acts invertibly.
    for r in range(1, f * f + 1):
        X, Y = (a * X + D * b * Y) % f, (b * X + a * Y) % f
        if Y == 0:
            return r
    raise AssertionError("Finite unit orbit did not return")


def check_small_controls():
    count = 0
    for D, target in [
        (2, (3, 2)),
        (3, (2, 1)),
        (5, (9, 4)),
        (6, (5, 2)),
        (7, (8, 3)),
        (15, (4, 1)),
        (30, (11, 2)),
        (70, (251, 30)),
        (20, (9, 2)),
        (140, (71, 6)),
        (2772, (246401, 4680)),
    ]:
        _, x, y = squarefree_exact_cf(D)
        hits = []
        for b in range(1, target[1] + 1):
            a = isqrt(D * b * b + 1)
            if a * a - D * b * b == 1:
                hits.append((a, b))
        assert hits == [(x, y)] == [target]
        _, xm, ym, ys = direct_modular_cf(D, 1000003, target[1] + 1)
        assert (xm, ym, ys) == (x % 1000003, y % 1000003, y)
        count += 1
    return count


def main():
    print("small controls independently enumerated:", check_small_controls())
    flat = []
    coprime_excess = []
    max_direct = max_squarefree = 0
    nontrivial_conductors = nontrivial_returns = 0
    print("n C_period D_period f return flat gcd(excess,n!)_if_flat")
    for n in range(4, 61):
        k, F, L = n // 2, factorial(n), factorial(n // 2)
        C = F // (L * L)
        ps = primes(n)
        exponents = [(p, factorial_vp(n, p) - 2 * factorial_vp(k, p)) for p in ps]
        D = prod(p for p, e in exponents if e % 2)
        f = prod(p ** (e // 2) for p, e in exponents)
        assert D * f * f == C and D > 1
        radical = prod(ps)
        modulus = L * radical
        pc, xc, yc, ysat = direct_modular_cf(C, modulus, L + 1)
        pd, u, v = squarefree_exact_cf(D)
        r = first_return(D, u, v, f)
        X, Y = unit_power((u, v), r, D)
        assert Y % f == 0
        B = Y // f
        assert X * X - C * B * B == 1
        assert (X % modulus, B % modulus, min(B, L + 1)) == (xc, yc, ysat)
        max_direct = max(max_direct, pc)
        max_squarefree = max(max_squarefree, pd)
        nontrivial_conductors += f > 1
        nontrivial_returns += r > 1
        is_flat = B % L == 0
        excess_gcd = None
        if is_flat:
            R = B // L
            excess_gcd = gcd(R, F)
            flat.append((n, R))
            if R > 1 and excess_gcd == 1:
                coprime_excess.append(n)
        print(n, pc, pd, f, r, is_flat, excess_gcd)
        if n in (53, 60):
            deficient = [
                (p, vp(B, p), factorial_vp(k, p))
                for p in ps
                if p <= k and vp(B, p) < factorial_vp(k, p)
            ]
            print(
                "RESOLVED",
                n,
                "C",
                C,
                "D",
                D,
                "f",
                f,
                "return",
                r,
                "X_bits",
                X.bit_length(),
                "B_bits",
                B.bit_length(),
            )
            print("DEFICIENT_PRIMES", n, deficient)
            print("B_mod_L", n, B % L)
            print("gcd_B_L", n, gcd(B, L))
    print("RANGE 4..60; cases=57; cap_per_CF=250000; unresolved=[]")
    print("MAX_PERIODS", max_direct, max_squarefree)
    print(
        "NONTRIVIAL_CONDUCTORS",
        nontrivial_conductors,
        "NONTRIVIAL_RETURNS",
        nontrivial_returns,
    )
    print("FLAT_ENDPOINTS_n_R", flat)
    print("FLAT_NONTRIVIAL_COPRIME_EXCESS", coprime_excess)
    print("All 57 exact norms and both-route coefficient comparisons passed.")


if __name__ == "__main__":
    main()
```

**Complete recorded output (exit code 0):**

<!-- expected-output: pro03_squarefree_transfer.py -->
```text
small controls independently enumerated: 11
n C_period D_period f return flat gcd(excess,n!)_if_flat
4 2 2 1 1 True 1
5 2 2 1 1 True 1
6 2 1 2 1 False None
7 4 2 2 2 True 1
8 6 6 1 1 False None
9 2 6 3 1 False None
10 4 4 6 2 False None
11 12 6 6 2 True 3
12 8 2 2 2 False None
13 8 4 2 2 False None
14 6 4 2 1 False None
15 12 8 6 2 False None
16 16 8 3 2 False None
17 4 4 3 1 False None
18 2 2 2 1 False None
19 12 16 2 1 False None
20 58 62 2 1 False None
21 38 36 2 1 False None
22 4 4 2 1 False None
23 2 2 2 1 False None
24 188 86 2 2 False None
25 184 86 10 2 False None
26 4 2 10 2 False None
27 16 8 30 3 False None
28 64 22 30 3 False None
29 472 70 30 6 False None
30 102 94 12 1 False None
31 88 46 12 2 False None
32 396 206 3 2 False None
33 38 40 3 1 False None
34 50 42 6 1 False None
35 612 216 30 3 False None
36 660 216 10 3 False None
37 592 304 10 2 False None
38 168 184 10 1 False None
39 596 588 30 1 False None
40 104 100 6 1 False None
41 96 72 6 1 False None
42 970 1002 2 1 False None
43 364 360 2 1 False None
44 886 874 2 1 False None
45 18232 3136 30 6 False None
46 2068 1008 60 2 False None
47 3290 3278 60 1 False None
48 3492 1724 30 2 False None
49 3432 1724 210 2 False None
50 8196 2812 42 3 False None
51 18358 6218 42 3 False None
52 38280 3228 42 12 False None
53 106600 9044 42 12 False None
RESOLVED 53 C 26283682246249512 D 14900046624858 f 42 return 12 X_bits 185488 B_bits 185461
DEFICIENT_PRIMES 53 [(2, 2, 23), (3, 0, 10), (5, 4, 6), (7, 0, 3), (11, 1, 2), (13, 0, 2), (17, 0, 1), (19, 0, 1), (23, 0, 1)]
B_mod_L 53 198199604662982886086282500
gcd_B_L 53 27500
54 8568 4240 28 2 False None
55 53196 13434 28 4 False None
56 64398 64782 2 1 False None
57 11410 11358 2 1 False None
58 9322 9186 4 1 False None
59 15784 15812 4 1 False None
60 153646 154718 4 1 False None
RESOLVED 60 C 118264581564861424 D 7391536347803839 f 4 return 1 X_bits 266305 B_bits 266276
DEFICIENT_PRIMES 60 [(2, 1, 26), (3, 1, 14), (5, 5, 7), (7, 0, 4), (11, 0, 2), (13, 0, 2), (17, 0, 1), (19, 0, 1), (23, 0, 1), (29, 0, 1)]
B_mod_L 60 167218419010127284395439064193750
gcd_B_L 60 18750
RANGE 4..60; cases=57; cap_per_CF=250000; unresolved=[]
MAX_PERIODS 153646 154718
NONTRIVIAL_CONDUCTORS 54 NONTRIVIAL_RETURNS 28
FLAT_ENDPOINTS_n_R [(4, 1), (5, 1), (7, 1), (11, 39)]
FLAT_NONTRIVIAL_COPRIME_EXCESS []
All 57 exact norms and both-route coefficient comparisons passed.
```

### Experiment G — Fixed-field realizations and sharp height controls

**Save as:** `check_fixed_field.py`. **Exact command:**

```bash
python3 check_fixed_field.py
```

<!-- runnable: check_fixed_field.py -->
```python
#!/usr/bin/env python3
"""Exact fixed-field controls for PRO-03; standard library only."""

from math import factorial, gcd, isqrt
import json


def pair_power(a, b, d, exponent, modulus=None):
    x, y = 1, 0
    while exponent:
        if exponent & 1:
            x, y = x * a + d * y * b, x * b + y * a
            if modulus:
                x %= modulus
                y %= modulus
        a, b = a * a + d * b * b, 2 * a * b
        if modulus:
            a %= modulus
            b %= modulus
        exponent //= 2
    return x, y


def pell_cf(d):
    a0 = isqrt(d)
    assert a0 * a0 != d
    m, den, a = 0, 1, a0
    p0, p1, q0, q1 = 0, 1, 1, 0
    for step in range(1, 1000001):
        p, q = a * p1 + p0, a * q1 + q0
        if p * p - d * q * q == 1:
            return p, q, step
        p0, p1, q0, q1 = p1, p, q1, q
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
    raise RuntimeError("CF cap reached")


def brute_coordinate(d, maximum):
    hits = []
    for y in range(1, maximum + 1):
        x = isqrt(d * y * y + 1)
        if x * x - d * y * y == 1:
            hits.append((x, y))
    return hits


def trial_factors(value):
    out = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            out[p] = out.get(p, 0) + 1
            value //= p
        p += 1
    if value > 1:
        out[value] = out.get(value, 0) + 1
    return out


def coefficient(a, b, f, exponent, modulus):
    return pair_power(a, b, f, exponent, modulus)[1]


def local_root(a, b, f, p, e):
    if p == 2:
        h = 1
        assert b % 2 == 1
        for depth in range(1, e):
            step = 2**depth
            roots = [
                h + digit * step
                for digit in (0, 1)
                if coefficient(a, b, f, h + digit * step, 2 * step) == 1
            ]
            assert len(roots) == 1
            h = roots[0]
        return h % (2**e), 2**e
    candidates = [h for h in range(1, 2 * p, 2) if coefficient(a, b, f, h, p) == 1]
    assert len(candidates) == 1
    h = candidates[0]
    for depth in range(1, e):
        step = 2 * p**depth
        roots = [
            h + digit * step
            for digit in range(p)
            if coefficient(a, b, f, h + digit * step, p ** (depth + 1)) == 1
        ]
        if f == 24 and p == 3:
            assert roots
        else:
            assert len(roots) == 1
        h = roots[0]
    return h % (p**e), p**e


def crt(residues):
    x, modulus = 0, 1
    for a, m in residues:
        assert gcd(modulus, m) == 1
        x += modulus * ((a - x) * pow(modulus, -1, m) % m)
        modulus *= m
        x %= modulus
    return x, modulus


def lift_root(a, b, f, modulus):
    factors = trial_factors(modulus)
    factors[2] = max(factors.get(2, 0), 1)
    h, period = crt([local_root(a, b, f, p, e) for p, e in sorted(factors.items())])
    assert h % 2 == 1
    assert coefficient(a, b, f, h, modulus) == 1 % modulus
    assert coefficient(a, b, f, h + period, modulus) == 1 % modulus
    return h, period


def valuation(value, p):
    e = 0
    while value % p == 0:
        value //= p
        e += 1
    return e


def main():
    seeds = {}
    for n in (4, 5, 6, 7, 8, 10, 11, 12):
        f = factorial(n)
        a, b, steps = pell_cf(f)
        seeds[n] = (a, b)
        print("seed", n, "coprime", gcd(b, f) == 1, "CF_steps", steps)
    assert seeds[10] == (8193151, 4301)
    assert {n: gcd(b, factorial(n)) == 1 for n, (a, b) in seeds.items()} == {
        4: True,
        5: True,
        6: False,
        7: True,
        8: False,
        10: True,
        11: False,
        12: True,
    }
    assert brute_coordinate(factorial(10), 4301) == [(8193151, 4301)]
    exceptional_roots = [h for h in range(1, 18, 2) if coefficient(5, 1, 24, h, 9) == 1]
    assert exceptional_roots == [1, 7, 13]
    print("n4_mod9_nonunique_odd_roots", exceptional_roots)
    # Exhaustive modular recurrence is independent of binary pair powering.
    lift_cases = 0
    for n in (4, 5, 7, 10, 12):
        f = factorial(n)
        a, b = seeds[n]
        for p in (2, 3, 5, 7):
            if p > n:
                continue
            for e in range(1, 6):
                modulus = p**e
                h, period = lift_root(a, b, f, modulus)
                x, y = 1, 0
                for exponent in range(1, h + 1):
                    x, y = (a * x + f * b * y) % modulus, (b * x + a * y) % modulus
                assert y == 1
                lift_cases += 1
    print("local_lift_cases", lift_cases, "binary_vs_linear_recurrence_PASS")
    # Mixed moduli include precision beyond the 3-adic depth of 10!.
    mixed = 0
    for n in (4, 5, 7, 10, 12):
        f = factorial(n)
        a, b = seeds[n]
        rad = 1
        for p in trial_factors(f):
            rad *= p
        for m in (rad, rad * 8, rad * 9, rad * 25 if n >= 5 else rad * 27):
            h, period = lift_root(a, b, f, m)
            assert gcd(h, f) == 1
            for shift in range(3):
                aa, bb = pair_power(a, b, f, h + shift * period, m * f)
                assert bb % m == 1
                assert aa % f == a % f
            mixed += 1
    print("mixed_CRT_cases", mixed, "three_progression_points_each_PASS")
    n = 10
    f = factorial(n)
    l = factorial(n // 2)
    c = f // (l * l)
    a, b = seeds[n]
    root, period = lift_root(a, b, f, 3**5)
    while gcd(root, f) != 1:
        root += period
    print("n10_precision_root", root, "period", period, "modulus", 3**5)
    for h, m in ((1, 1), (root, 3**5)):
        aa, r = pair_power(a, b, f, h)
        d = c * r * r
        assert aa * aa - d * l * l == 1
        assert gcd(r, f) == 1
        assert r * r % m == 1 % m
        assert 4 * d > l * l - 4
        assert aa % f == a % f
        got = pell_cf(d)
        assert got[:2] == (aa, l)
        assert brute_coordinate(d, l) == [(aa, l)]
        rows = 0
        for j in range(1, n // 2 + 1):
            jj = factorial(j)
            dj = d * (l // jj) ** 2
            assert pell_cf(dj)[:2] == (aa, jj)
            assert brute_coordinate(dj, jj) == [(aa, jj)]
            rows += 1
        print(
            "fixed_field",
            json.dumps(
                {
                    "n": n,
                    "h": h,
                    "M": m,
                    "R_bits": r.bit_length(),
                    "Cstar_bits": d.bit_length(),
                    "rows": rows,
                    "top_CF_steps": got[2],
                    "coordinate": l,
                    "trace_mod_F": aa % f,
                    "checks": "PASS",
                },
                sort_keys=True,
            ),
        )
        if h == 1:
            print("n10_small", aa, r, r * r, d)
    # Sharpness of the sufficient fundamental bound: equality can fail.
    for x in range(2, 11):
        d = x * x - 1
        l = 2 * x
        assert 4 * d == l * l - 4
        assert pair_power(x, 1, d, 2) == (2 * x * x - 1, l)
        assert pell_cf(d)[:2] == (x, 1)
    print("height_bound_equality_controls", 9, "PASS")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
```

**Complete recorded output (exit code 0):**

<!-- expected-output: check_fixed_field.py -->
```text
seed 4 coprime True CF_steps 2
seed 5 coprime True CF_steps 2
seed 6 coprime False CF_steps 4
seed 7 coprime True CF_steps 2
seed 8 coprime False CF_steps 16
seed 10 coprime True CF_steps 8
seed 11 coprime False CF_steps 4
seed 12 coprime True CF_steps 56
n4_mod9_nonunique_odd_roots [1, 7, 13]
local_lift_cases 85 binary_vs_linear_recurrence_PASS
mixed_CRT_cases 20 three_progression_points_each_PASS
n10_precision_root 233 period 486 modulus 243
fixed_field {"Cstar_bits": 33, "M": 1, "R_bits": 13, "checks": "PASS", "coordinate": 120, "h": 1, "n": 10, "rows": 5, "top_CF_steps": 6, "trace_mod_F": 935551}
n10_small 8193151 4301 18498601 4661647452
fixed_field {"Cstar_bits": 11153, "M": 243, "R_bits": 5573, "checks": "PASS", "coordinate": 120, "h": 233, "n": 10, "rows": 5, "top_CF_steps": 6, "trace_mod_F": 935551}
height_bound_equality_controls 9 PASS
ALL CHECKS PASS
```

### Experiment H — Exact controlled-enlargement support certificates

The complete code below runs only exact integer decisions. It checks
the candidate pairs by direct divisibility and independently by carry
counts; checks each support product by Legendre prime blocks and
independently by gcd saturation; and checks every local torus-order
bound by Euler's criterion and independently by enumerating the finite
norm-one ring. The selected global generators are checked by CF and
exhaustive coordinate enumeration, and their transfers by recurrence
and a separate CF calculation in the smaller order.

Exact command:

```bash
python3 extension_support.py
```

Range: all \(4\le n\le500\), all odd \(p\) with
\(p^2\parallel C_k\); selected Pell controls at \(n=10,16,26\),
a known Brown proper-square control at \(n=7,d=35\),
and extra factorial rows at \(n=10,11\).

<!-- runnable: extension_support.py -->
```python
#!/usr/bin/env python3
"""Exact support-loss certificates for integer-order enlargements.

Run: python3 extension_support.py
No numerical claim about Brown indices is made: the output certifies
conditional primitivity implications at the printed finite inputs.
"""

from math import factorial, gcd, isqrt


def primes_to(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def valuation(a, p):
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def legendre(n, p):
    out = 0
    while n:
        n //= p
        out += n
    return out


def support_gcd(F, d):
    # No prime factorization or valuation formula in this second method.
    w = gcd(F, d)
    while True:
        extra = gcd(F // w, w)
        if extra == 1:
            return w
        w *= extra


def support_product(n, d, primes):
    w = 1
    for p in primes:
        if p > n:
            break
        if d % p == 0:
            w *= p ** legendre(n, p)
    return w


def exact_prime_factors(a):
    out = []
    for p in range(2, isqrt(a) + 1):
        if a % p == 0:
            out.append(p)
            while a % p == 0:
                a //= p
    if a > 1:
        out.append(a)
    return out


def cf_unit(D):
    a0 = isqrt(D)
    assert a0 * a0 != D
    m, d, a = 0, 1, a0
    hm2, hm1, km2, km1 = 0, 1, 1, 0
    for step in range(100000):
        h, k = a * hm1 + hm2, a * km1 + km2
        if h * h - D * k * k == 1:
            return h, k
        hm2, hm1, km2, km1 = hm1, h, km1, k
        m = d * a - m
        assert (D - m * m) % d == 0
        d = (D - m * m) // d
        a = (a0 + m) // d
    raise RuntimeError("CF cap")


def enum_unit(D, cap):
    for y in range(1, cap + 1):
        x = isqrt(1 + D * y * y)
        if x * x - D * y * y == 1:
            return x, y
    raise AssertionError("no solution within cap")


def coefficient_power(D, x, y, r):
    a, b = 1, 0
    for _ in range(r):
        a, b = a * x + D * b * y, a * y + b * x
    return a, b


def main():
    limit = 500
    primes = primes_to(limit)
    rows = []
    counts = dict(
        cases=0,
        automatic_index_one=0,
        exact_bound_pass=0,
        exact_bound_unresolved=0,
        coarse_support_pass=0,
    )
    for n in range(4, limit + 1):
        F, L = factorial(n), factorial(n // 2)
        C = F // (L * L)
        candidate_direct = [
            p
            for p in primes
            if p <= n and p != 2 and C % (p * p) == 0 and C % (p * p * p) != 0
        ]
        candidate_carries = []
        for p in primes:
            if p > n:
                break
            t, carries = n, 0
            while t:
                t //= p
                carries += t % 2
            if p != 2 and carries == 2:
                candidate_carries.append(p)
        assert candidate_direct == candidate_carries
        for p in primes:
            if p * p > n:
                break
            if p == 2 or C % (p * p) or C % (p * p * p) == 0:
                continue
            counts["cases"] += 1
            assert valuation(C, p) == 2
            d = C // (p * p)
            W = support_product(n, d, primes)
            assert W == support_gcd(F, d)
            symbol = pow(d % p, (p - 1) // 2, p)
            symbol = -1 if symbol == p - 1 else symbol
            assert symbol in (-1, 1)
            squares = {a * a % p for a in range(1, p)}
            assert symbol == (1 if d % p in squares else -1)
            bound = (p - symbol) // 2
            norm_one = sum(
                (a * a - d * b * b - 1) % p == 0 for a in range(p) for b in range(p)
            )
            assert norm_one == 2 * bound
            qs = exact_prime_factors(bound)
            passed = []
            for q in qs:
                if q == 2:
                    passed.append(W * W > 4 * F)
                else:
                    e = legendre(n, q)
                    assert e == valuation(F, q)
                    # The exceptional q-block matters only if q is in d.
                    loss = e if d % q == 0 else 0
                    passed.append(W**q > F * q ** (q * loss))
            coarse = W * W > 4 * F
            counts["coarse_support_pass"] += coarse
            if not qs:
                counts["automatic_index_one"] += 1
            elif all(passed):
                counts["exact_bound_pass"] += 1
            else:
                counts["exact_bound_unresolved"] += 1
            rows.append((n, p, bound, tuple(qs), all(passed), coarse))
    print("range: n=4..500; odd p with p^2 exactly dividing C_k")
    print("counts:", counts)
    unresolved = [(n, p, b, qs) for n, p, b, qs, ok, _ in rows if not ok]
    print("unresolved exact finite criteria:", unresolved)
    print("all support products cross-checked by gcd saturation: PASS")
    print(
        "candidate pairs: direct valuations vs carries; local bounds: Euler vs finite-ring counts: PASS"
    )
    print("selected controls: n,p,d,unit,relative_index,top_unit,criterion")
    for n, p in ((10, 3), (16, 3), (26, 5)):
        F, L = factorial(n), factorial(n // 2)
        C, d = F // (L * L), F // (L * L * p * p)
        x, y = cf_unit(d)
        assert (x, y) == enum_unit(d, y)
        r = 1
        while coefficient_power(d, x, y, r)[1] % p:
            r += 1
            assert r <= p + 1
        a, b = coefficient_power(d, x, y, r)
        assert b % p == 0
        assert (a, b // p) == cf_unit(C)
        row = next(z for z in rows if z[0:2] == (n, p))
        print((n, p, d, (x, y), r, (a, b // p), row[4]))
    assert unresolved
    F, d = factorial(7), 35
    W = support_product(7, d, primes)
    assert W == support_gcd(F, d) == 35
    assert cf_unit(d) == enum_unit(d, 1) == (6, 1)
    assert coefficient_power(d, 6, 1, 2) == (71, 12)
    assert W * W < 4 * F
    print(
        "known Brown proper-square control: n=7,d=35,W=35; square exclusion does not fire: PASS"
    )
    print("extra factorial rows: n,j_max,C_j,generator,extension_index")
    for n in (10, 11):
        F, k = factorial(n), n // 2
        j = k
        while F % (factorial(j + 1) ** 2) == 0:
            j += 1
        j_other = max(
            v
            for v in range(1, n + 1)
            if all(2 * legendre(v, p) <= legendre(n, p) for p in primes if p <= n)
        )
        assert j == j_other == 6
        d = F // factorial(j) ** 2
        x, y = cf_unit(d)
        assert (x, y) == enum_unit(d, y)
        h = factorial(j) // factorial(k)
        r = 1
        while coefficient_power(d, x, y, r)[1] % h:
            r += 1
        a, b = coefficient_power(d, x, y, r)
        assert (a, b // h) == cf_unit(F // factorial(k) ** 2)
        print((n, j, d, (x, y), r))
    print("finite implications and negative controls: PASS")


if __name__ == "__main__":
    main()
```

<!-- expected-output: extension_support.py -->
```text
range: n=4..500; odd p with p^2 exactly dividing C_k
counts: {'cases': 834, 'automatic_index_one': 57, 'exact_bound_pass': 773, 'exact_bound_unresolved': 4, 'coarse_support_pass': 826}
unresolved exact finite criteria: [(26, 5, 2, (2,)), (113, 3, 2, (2,)), (240, 5, 2, (2,)), (241, 5, 2, (2,))]
all support products cross-checked by gcd saturation: PASS
candidate pairs: direct valuations vs carries; local bounds: Euler vs finite-ring counts: PASS
selected controls: n,p,d,unit,relative_index,top_unit,criterion
(10, 3, 28, (127, 24), 1, (127, 8), True)
(16, 3, 1430, (13311, 352), 2, (354365441, 3123648), True)
(26, 5, 416024, (645, 1), 2, (832049, 258), False)
known Brown proper-square control: n=7,d=35,W=35; square exclusion does not fire: PASS
extra factorial rows: n,j_max,C_j,generator,extension_index
(10, 6, 7, (8, 3), 2)
(11, 6, 77, (351, 40), 2)
finite implications and negative controls: PASS
```
