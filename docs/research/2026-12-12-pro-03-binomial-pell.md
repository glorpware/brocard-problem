# PRO-03 — What the binomial Pell hierarchy records, and what it does not

## Strongest result and status

**Unconditional negative result, with a precise scope.** Fix any integer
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
recover equality from divisibility. It also isolates the unusually deep
first return required at a controlled enlargement of the largest order.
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
The checkpoint is prepared against the pinned base; verified delivery
receipts are recorded in the continuation handoff. Detailed access and
check records appear in Section 12.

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
| V1.13–V1.15, [B2] | V1.13–14 `heuristic`, V1.15 `computed`: another explicit support conductor and finite greedy-conductor checks | These are different orders; the effective cutoff there is not an effective cutoff for V1.7. |
| R4.21 and R4.23, [B3] | `derived`: conductor gluing and exact coefficient at the first return | The return-index versus excess-coefficient distinction is already present. Our index formula specializes it to the entire factorial chain and makes the precise divisibility criterion explicit. |
| A6.48–A6.49, [B4] | `derived`: local ranks, exact depths, and late conductor growth | Prime-power lifting and an exact-depth obstruction are established baseline methods, not a new general theory here. |
| A6.67, [B5] | `derived`: for \(n\ge5\), the complete factorial-smooth conductor profile is determined by the internal valuations of one fundamental coefficient | A stronger existing obstruction to treating deeper internal tests as independent. Its \(n=4\), \(p=3\) exception is essential. |
| A6.75–A6.76, [B6] | `heuristic`: external prime-power and mixed-conductor profiles | The database does not permit treating these unreviewed written arguments as already established project theorems. They are not needed for our main result. |
| R4.12, [B7] | `formalized`: arbitrarily high Pell returns preserve fixed finite congruences and internal valuations, with a nonsolution at \(n=10\) | That construction keeps a field fixed and changes the coordinate. PRO-03-L1 changes the radicand while keeping the exact factorial coordinate and simultaneous fundamentality. The distinction is material. |

In V1.5, \(W_C=\prod_{p\mid C}p^{v_p(n!)}\). V1.4 gives
\(\log W_C/\log(n!)\to\log2\) for the binomial radicand; the
baseline uses this to obtain eventual primitivity. That analytic premise
is **not needed** in PRO-03-L1, L2, L3, L4, L5, or L6. Whenever a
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
integer. The artificial construction retains a common field within
each chain, not the original field across different constructions.
No numerical onset has been extracted from V1.7's asymptotic premise.

Independent AI reviews checked the proofs of the exact lifting formula,
the construction (5.7), the coprimality and valuation claims, and the
scope limitations. One initially proposed unqualified ramified-prime
removal was rejected because of (4.7); it is not used as a theorem.
The final manuscript still requires independent human review. No Lean
source was produced, and no part of it is described as formally verified.

## 10. Experiments, exact arithmetic, and reproducibility

All five programs in Appendix A are complete, standard-library Python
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
| E: exploratory larger endpoint screen | \(n=31,\ldots,60\), at most 100,000 CF steps per radicand, modular coordinates and saturated size tracking. Eight small controls independently checked by enumeration. | 28 endpoints resolved; none has \(L\mid B_1\). Cases 53 and 60 reach the cap. The full range has **not** been independently cross-checked. |

The set of endpoints with \(L\mid B_1\) reported by Experiment A
on \(4\le n\le30\) is \(4,5,7,11\). Only the explicitly
enumerated endpoints have an independent fundamental-coordinate check;
the full divisibility-set scan uses the CF implementation once and is
not promoted to a two-method finite theorem. Its Brown verdicts have
the separate direct-square comparison described above.

The larger screen was motivated by a concrete remaining question: can
an actual central-binomial chain have all indices one while its excess
\(B_1/L>1\) is coprime to \(n!\)? Such an example would survive
both the prescribed chain and all exact internal valuations. None was
found in the resolved screen. The caps are unresolved observations,
not evidence that those indices are Brown or non-Brown. This experiment
does not alter any existing global or finite classification.

## 11. Next lemma to test

A specific local target is suggested by PRO-03-L7:

> **Unproved proposed test, not used above.** For the actual
> \(C=C_k\), and an odd \(p\) with \(p^2\parallel C\), suppose
> the larger order \(\mathbb Z[\sqrt{C/p^2}]\) has nontrivial first
> scalar return \(r\) modulo \(p\). Can one prove, after an explicit
> onset and with stated exceptions, that its seed coefficient satisfies
> \(v_p(B_r)<1+v_p(k!)\)?

Here \(B_r\) means the coefficient of \(\sqrt{C/p^2}\) in the
\(r\)-th power of that larger order's fundamental generator; it is
not the top-order coefficient notation used in Section 3.

> The control at sixteen shows that an assertion with onset eight and
> no further exceptions would already be false.

A proof would exclude a fundamental Brown unit whenever such a prime
and nontrivial return are certified. It would still need an argument
that a useful prime exists, and the top-order primitivity premise would
still need its proper domain. This is therefore a restriction problem,
not an asserted route to a completed classification. The general family
(7.4) rules out proving it from local unit theory alone. Any valid proof
has to retain the actual central-binomial radicand, its support, or its
height. No uniform assertion of this form was proved or systematically
tested in this session.

For a narrower computational continuation, resolve the capped cases
53 and 60 in Experiment E with an independent algorithm, then test
whether any actual chain with all indices one has an excess supported
only above \(n\). The baseline already shows the corresponding deeper
internal tests can miss \(n=10\), but that index has a nontrivial
index in the prescribed top-to-bottom chain. Keeping these two
questions separate prevents an overstatement of the negative result.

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
  This checkpoint contains the previously completed mathematics; further
  findings and verified commit receipts belong to the continuation.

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
outputs were compared with the embedded expected outputs. No package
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
manuscript at its intended path, the following command extracts all five
programs. The individual run commands follow their program titles.

```bash
python3 - <<'EXTRACT'
from pathlib import Path
import re
report = Path('docs/research/2026-12-12-pro-03-binomial-pell.md')
pattern = r'<!-- runnable: ([A-Za-z0-9_.-]+) -->\n```python\n(.*?)\n```'
programs = re.findall(pattern, report.read_text(), re.S)
assert len(programs) == 5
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
    return [p for p in range(2, bound + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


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
    print(" rows:", [(j, d * (target // factorial(j)) ** 2, m, factorial(j))
                       for j in range(1, k + 1)])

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
    print("range n=4..30:", valuation_checks, "prime valuations and", row_checks,
          "CF rows passed; every relative index is 1")
    print("independent complete coordinate enumeration n=4..14:", enumeration_checks,
          "rows passed")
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
    assert a0*a0 != C
    u, d, a = 0, 1, a0
    hm2, hm1, km2, km1 = 0, 1, 1, 0
    while True:
        h, k = a*hm1+hm2, a*km1+km2
        if h*h-C*k*k == 1:
            return h, k
        hm2, hm1, km2, km1 = hm1, h, km1, k
        u = d*a-u
        d = (C-u*u)//d
        a = (a0+u)//d

def mul(C, z, w):
    a,b = z
    c,d = w
    return a*c+C*b*d, a*d+b*c

def power(C, unit, e):
    ans = (1,0)
    while e:
        if e & 1:
            ans = mul(C, ans, unit)
        unit = mul(C, unit, unit)
        e //= 2
    return ans

def factors(q):
    ans = []
    p = 2
    while p*p <= q:
        e = 0
        while q % p == 0:
            q //= p
            e += 1
        if e:
            ans.append((p,e))
        p += 1
    if q > 1:
        ans.append((q,1))
    return ans

def valuation(x,p):
    assert x != 0
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e

def direct_rank(C, unit, q):
    if q == 1:
        return 1
    a,b = unit
    x,y = 1,0
    for r in range(1,q*q+1):
        x,y = (a*x+C*b*y)%q, (a*y+b*x)%q
        if y == 0:
            return r
    raise AssertionError((C,q))

def formula_rank(C, unit, q):
    ans = 1
    for p,e in factors(q):
        r = direct_rank(C,unit,p)
        z = valuation(power(C,unit,r)[1],p)
        ans = lcm(ans, r*p**max(0,e-z))
    return ans

count = 0
for C in range(2,51):
    if isqrt(C)**2 == C:
        continue
    unit = pell(C)
    for q in range(1,37):
        r = formula_rank(C,unit,q)
        assert direct_rank(C,unit,q) == r
        x,y = pell(C*q*q)
        assert power(C,unit,r) == (x,q*y)
        count += 1
print('index triples (prime-power formula, modular recurrence, independent CF):',count)
print('ramified-three control: C=15, unit=(4,1)')
for q in (3,9,27,81,12,36):
    print(q,direct_rank(15,(4,1),q))
print('two-adic controls: C, unit, ranks at 2,4,8,16,32')
for C in (2,3,7,8,12,15,24):
    u = pell(C)
    print(C,u,[direct_rank(C,u,q) for q in (2,4,8,16,32)])
print('composite control: C=2, unit=(3,2), rank(9),rank(4),rank(36)')
print(*[direct_rank(2,(3,2),q) for q in (9,4,36)])
print('genuine flat non-Brown chain: n=11')
C = 2772
u = pell(C)
hits = []
for y in range(1,4681):
    x = isqrt(C*y*y+1)
    if x*x == C*y*y+1:
        hits.append((x,y))
assert hits == [u] == [(246401,4680)]
print('CF and y=1..4680 enumeration:', hits)
F = factorial(11)
r = isqrt(F+1)
assert r*r < F+1 < (r+1)*(r+1)
print('square bracket:',r*r,F+1,(r+1)*(r+1))
for j in range(1,6):
    Cj = F//factorial(j)**2
    bj = 39*factorial(j)
    assert 246401**2-Cj*bj*bj == 1
    assert direct_rank(C,u,factorial(5)//factorial(j)) == 1
    print('row:',j,Cj,246401,bj)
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
    return [p for p in range(2, n + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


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
            assert M == radical ** h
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
                roots = [q for q in range(M)
                         if (q + A * q * q - 1) % M == 0]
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
        a, b = (a*x + d*b*y) % p, (a*y + b*x) % p
        if b == 0:
            return r
    raise AssertionError('no scalar return')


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
        d, C = x*x - 1, p*p*(x*x - 1)
        target = (2*x*x - 1, L)
        assert cf(d) == (x, 1)
        assert enumerate_coordinates(d, 1) == [(x, 1)]
        assert rank(d, x, 1, p) == 2
        assert valuation(C, p) == 2
        assert valuation(2*x, p) == 1 + valuation(L, p)
        assert cf(C) == target
        assert enumerate_coordinates(C, L) == [target]
        count += 1
print('artificial deep-return controls k=3..7, odd primes p<=k:', count)
print('all CF, coordinate-enumeration, rank, and valuation checks passed')
n, p = 16, 3
L = factorial(n // 2)
C = factorial(n) // (L*L)
d = C // (p*p)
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
print('n=16: C=12870, d=1430, larger unit=(13311,352), relative index=2')
print('first-return coefficient=9370944, v3=3; required 1+v3(8!)=3')
print('top fundamental=(354365441,3123648), target 8!=40320; depth passes')
n, p = 26, 5
L = factorial(n // 2)
C = factorial(n) // (L*L)
d = C // (p*p)
assert C == 10400600 and d == 416024 == 645**2 - 1
assert cf(d) == (645, 1)
assert enumerate_coordinates(d, 1) == [(645, 1)]
assert rank(d, 645, 1, p) == 2
assert cf(C) == (832049, 258)
assert enumerate_coordinates(C, 258) == [(832049, 258)]
assert valuation(2*645, p) == 1
assert 1 + valuation(L, p) == 3
print('n=26: C=10400600, d=416024, larger unit=(645,1), relative index=2')
print('first-return coefficient=1290, v5=1; required 1+v5(13!)=3')
print('top fundamental=(832049,258), target 13!=6227020800; depth rejects')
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

This full n=31,...,60 screen is not independently cross-checked. The 100000-step cap leaves n=53 and n=60 unresolved. Eight small controls are independently enumerated; no capped result is treated as an exclusion.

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
    return [p for p in range(2, n + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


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
    controls = ((2, 1, 3, 2), (6, 2, 5, 2), (30, 2, 11, 2),
                (20, 6, 9, 2), (140, 6, 71, 6), (70, 24, 251, 30),
                (252, 120, 127, 8), (2772, 120, 246401, 4680))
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
        assert (xmod, ymod, ysat) == (expected_x % modulus,
                                    expected_y % modulus,
                                    min(l + 1, expected_y))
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
                print("exact candidate", n, "x_bits", x.bit_length(), "y_bits", y.bit_length())
                if y.bit_length() <= 10_000:
                    print("exact x =", x)
                    print("exact y =", y)
                    print("exact quotient y/L =", y // l)
            else:
                print("candidate exact reconstruction not attempted: loose bit bound", bound_bits)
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
