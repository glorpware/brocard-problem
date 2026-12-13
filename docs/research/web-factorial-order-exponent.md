# Factorial orders: a cyclic subgroup and an exponent obstruction

**AI mathematical work pending review.** Author/model: gpt-6-pro-web. Date: 13 December 2026.

This manuscript supplies an unconditional necessary condition for a Brown index: the narrow class group of the order \(\mathbb Z[\sqrt{n!}]\), and already the kernel of its extension to the maximal order, must contain an element of nearly factorial-square-root order. The finite statement retains prime-power divisibility, and gives an exclusion criterion from an independently proved annihilator.

**It does not prove the Brocard conjecture, exclude a new individual index, or establish a new finite search range.** Its contribution is a structural restriction with a precise remaining gap. The proofs below use classical quadratic-order theory, Minkowski's theorem and the prime number theorem. They use neither abc nor GRH, announced results, the repository's claim A6.116, nor a computational experiment. No literature-priority claim or human-review claim is made.

## 0. Reservation, scope and coordination

- Key: factorial-order-exponent.
- Branch: research/web-factorial-order-exponent.
- Sole edited manuscript: docs/research/web-factorial-order-exponent.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation commit: [b6f2e655340ef63b094a9f521e06041d329a3a90](https://github.com/glorpware/brocard-problem/commit/b6f2e655340ef63b094a9f521e06041d329a3a90).
- Reserved question: can explicit cyclic principal-unit subgroups at the conductor force a large class-group exponent at a hypothetical Brown index, without simply computing the same Pell regulator?
- Method: local coefficient valuations, the narrow change-of-order exact sequence, an elementary Brown unit-index bound, and prime-factorial asymptotics.
- Scope: pure mathematics. No Lean, research code, experiments, numerical enumeration, or counterexample searches. Shared indexes and the claim database are left to the integrator.

The required AGENTS.md, README.md, ai/DIGEST.md and ai/P.md were read, together with relevant main-branch research, integration notes, all live research scopes, and open PR/issue lists. The referenced local ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md were unavailable at the inspected paths. The user's pure-mathematics and single-manuscript instructions govern this work.

All eight live PRO branches had zero commits ahead of main; their work was integrated. Existing main directions on scalar return orders, conductor-tower class numbers and higher 2-primary ranks, including B5.16 and E3.4-E3.6, were inspected. This note isolates a large cyclic subgroup, an exact annihilator divisibility, and its factorial-scale consequence.

The active scopes remained disjoint at the post-reservation and pre-manuscript rechecks:

| Branch | Inspected tip | Scope |
|---|---|---|
| research/web-A6.109 | 4933da3eac8b32943c901651fa8efdaa570feff2 | Continued-fraction returns and periods |
| research/web-E2.12 | b09ec500d770ed0b7f44f1f6fed21c8ddcc1a46b | Odd power-free heights and polynomial models |
| research/wilson-smooth-density-2026-12-13 | b343e9abaa7a11ac0b895a21a161ffdc16cebe3b | Wilson squareclasses and smooth-density independence |

Main was still at the stated base. Open PRs were empty at the latest check; open issues were empty at initialization. The branch and manuscript were absent before creation. The reservation was immediately committed, pushed, verified, and followed by a collision check.

The labels FOE.1–FOE.9 below are internal manuscript labels, not additions to the shared claim registry.

## 1. Definitions and main results

Fix an integer \(n\ge4\), and write

\[
F=n!=Ds^2,\qquad D\ \text{squarefree},\qquad
P=P_n=\prod_{p\le n}p,\qquad e_p=v_p(F).
\]

The quadratic-order statements assume \(D>1\). This holds automatically at any Brown index: \(m^2-1\) cannot itself be a positive square when \(m\ge2\). The asymptotic argument below also proves \(D>1\) for all sufficiently large \(n\), without a separate nonsquare-factorial theorem. A Brown index means an integer \(n\) for which \(n!+1=m^2\) for an integer \(m>0\).

Put

\[
K=\mathbb Q(\sqrt D),\qquad
\mathcal O=\mathbb Z[\sqrt F]=\mathbb Z[s\sqrt D],
\]

and let \(\mathcal O_K\) be the maximal order. Its integral basis gives

\[
\mathcal O=\mathbb Z+f\mathcal O_K,\qquad
f=
\begin{cases}
2s,&D\equiv1\pmod4,\\
s,&D\equiv2,3\pmod4.
\end{cases}
\tag{1.1}
\]

Here \(f\mathcal O_K\) is the conductor ideal. In particular, every prime dividing \(f\) is at most \(n\). The conductor convention agrees with [2, Example 2.1].

Use the narrow ideal class groups of invertible proper fractional ideals, with principal generators required to be positive in both real embeddings:

\[
G=\operatorname{Pic}^{+}(\mathcal O),\qquad
A=\ker\!\left(G\longrightarrow\operatorname{Pic}^{+}(\mathcal O_K)\right).
\]

For a finite abelian group \(B\), \(\exp(B)\) denotes its exponent. A positive integer \(E\) is an annihilator of \(B\) if \(b^E=1\) for every \(b\in B\), equivalently if \(\exp(B)\mid E\).

Let \(\eta>1\) generate the totally positive units of \(\mathcal O_K\), and define the positive unit index

\[
h=[\mathcal O_K^{\times,+}:\mathcal O^{\times,+}].
\]

The letter \(h\) always means this unit index; maximal-order class numbers will carry a subscript \(K\).

Define the following explicit integers:

\[
T=T_n=\prod_{p\le n}p^{\lfloor(e_p-1)/2\rfloor}
=\frac{sD}{P}=\frac{\sqrt{FD}}{P},
\tag{1.2}
\]

\[
\delta=\delta_n=
\begin{cases}
3,&D\equiv6\pmod9\ \text{and }v_3(s)\ge2,\\
1,&\text{otherwise},
\end{cases}
\qquad Q=Q_n=\frac{T}{\delta}.
\tag{1.3}
\]

The product in (1.2) has nonnegative integer exponents. In the exceptional case, \(v_3(T)=v_3(s)\ge2\), so \(\delta\mid T\).

The principal conclusions are as follows.

**FOE.1 — Cyclic subgroup and exact annihilator divisibility.** The group

\[
U_f=(\mathcal O_K/f\mathcal O_K)^\times/
             (\mathbb Z/f\mathbb Z)^\times
\]

contains a cyclic subgroup \(C\) of exact order \(Q\). Its image \(J\) in \(A\) is cyclic and satisfies

\[
|J|=\frac Qd,\qquad d\mid\gcd(Q,h).
\tag{1.4}
\]

Consequently \(A\) contains a cyclic subgroup of order \(Q/\gcd(Q,h)\). For every positive annihilator \(E\) of \(A\),

\[
\boxed{\frac{Q}{\gcd(Q,E)}\mid h.}
\tag{1.5}
\]

The exponent of \(G\) is one possible choice of \(E\).

**FOE.2 — Finite Brown obstruction.** Put

\[
c(D)=
\begin{cases}
1/2,&D\equiv5\pmod8,\\
4,&D\equiv1\pmod8,\\
2,&2\mid D,\\
1,&D\equiv3\pmod4,
\end{cases}
\]

\[
H_n=\left\lfloor
\frac{\operatorname{arsinh}\sqrt F}
     {\operatorname{arsinh}(c(D)\sqrt D)}
\right\rfloor.
\tag{1.6}
\]

If \(n\) is Brown, then \(1\le h\le H_n\). Thus \(H_n=0\) excludes Brownness. For any independently established positive annihilator \(E\) of \(A\),

\[
\boxed{
\frac{Q_n}{\gcd(Q_n,E)}>H_n
\quad\Longrightarrow\quad
n!+1\text{ is not a square}.
}
\tag{1.7}
\]

An upper bound for an exponent is not automatically an annihilator and cannot be substituted for \(E\) in this gcd formula.

**FOE.3 — Size forced at a hypothetical large solution.** Let

\[
\kappa=1-\frac{\log2}{2}.
\]

At Brown indices tending to infinity, the cyclic group \(J\subseteq A\) satisfies

\[
\boxed{
|J|\ge \sqrt{n!}\exp\!\left(-(\kappa+o(1))n\right).
}
\tag{1.8}
\]

Moreover,

\[
\frac{\log|J|}{\log(n!)}\longrightarrow\frac12,\qquad
\frac{\log\exp(A)}{\log(n!)}\longrightarrow\frac12,\qquad
\frac{\log\exp(G)}{\log(n!)}\longrightarrow\frac12,\qquad
\frac{\log|G|}{\log(n!)}\longrightarrow\frac12.
\tag{1.9}
\]

These are implications along any hypothetical unbounded sequence of Brown indices, not an assertion that such a sequence exists.

**FOE.4 — Index bound without a Brown hypothesis.** For every \(n\ge4\) with \(D>1\), the same constructed cyclic image satisfies

\[
\boxed{
[G:J]\le
4\delta\,n\left(1+\frac12\log D\right)\frac{P_n}{\sqrt D}.
}
\tag{1.10}
\]

In particular,

\[
[G:J]\le\exp\!\left((\kappa+o(1))n\right).
\tag{1.11}
\]

This index conclusion alone does not make \(G\) cyclic or bound its number of invariant factors.

## 2. The narrow change-of-order sequence

The required exact sequence is

\[
1\longrightarrow
\mathcal O_K^{\times,+}/\mathcal O^{\times,+}
\longrightarrow U_f
\longrightarrow G
\longrightarrow\operatorname{Pic}^{+}(\mathcal O_K)
\longrightarrow1.
\tag{2.1}
\]

It is the specialization of Kopp–Lagarias [1, Theorem 6.5, equation (6.1)] with both real places imposed at both levels, finite moduli \(\mathcal O\) and \(\mathcal O_K\), and common ideal \(f\mathcal O_K\). Since \(\mathcal O/f\mathcal O_K=\mathbb Z/f\mathbb Z\), the middle quotient is exactly \(U_f\). No extra sign factor remains because the archimedean conditions agree.

For clarity about positivity, any invertible residue class has a totally positive lift: add a sufficiently large positive integer multiple of \(f\) to an integral lift. The lift need not be a global unit. The standard extension/contraction construction sends it to the narrow class of its contracted principal maximal-order ideal. See also the ordinary sequence and its construction in [2, pp. 15–16, equations (5.4)–(5.7)].

Let \(H\subseteq U_f\) be the image of \(\mathcal O_K^{\times,+}\). It is cyclic, generated by the residue class of \(\eta\), and has order \(h\). Indeed a totally positive maximal-order unit has scalar residue precisely when it belongs to \(\mathcal O\); its inverse then also belongs to \(\mathcal O\), by norm one and conjugation. Thus

\[
A\simeq U_f/H.
\tag{2.2}
\]

This is the only class-field-theoretic input to the finite divisibility argument.

## 3. Local construction of the cyclic subgroup

The Chinese remainder theorem gives

\[
U_f\simeq
\prod_{p^a\parallel f}U_{p^a},\qquad
U_{p^a}=
(\mathcal O_K/p^a\mathcal O_K)^\times/
(\mathbb Z/p^a\mathbb Z)^\times.
\tag{3.1}
\]

We construct an element in each factor whose order is the \(p\)-part of \(Q\). These orders are powers of different primes. Their product therefore has order \(Q\) and generates one cyclic subgroup, not merely a collection of unrelated subgroups.

### 3.1 Odd-prime coefficient lemma

For an odd prime \(p\), the basis \(1,\sqrt D\) is an integral basis after localization at \(p\). Hence a unit \(A+B\sqrt D\) has scalar residue modulo \(p^a\) exactly when \(p^a\mid B\).

Suppose \(p\nmid A\). The coefficient of \(\sqrt D\) in its \(p\)-th power is

\[
pA^{p-1}B+
\sum_{\substack{3\le j\le p\\j\ {\rm odd}}}
\binom pj A^{p-j}B^jD^{(j-1)/2}.
\tag{3.2}
\]

Write \(r=v_p(B)\).

If \(p\nmid D\) and \(r\ge1\), the first term has valuation \(r+1\). Every intermediate term has valuation at least \(1+jr>r+1\); the last has valuation \(pr>r+1\). Thus raising to the \(p\)-th power increases \(v_p(B)\) by exactly one. The new constant coefficient remains a \(p\)-unit.

If \(p\mid D\), \(p\ge5\), and \(r\ge0\), squarefreeness gives \(v_p(D)=1\). The intermediate valuations are at least

\[
1+jr+(j-1)/2>r+1,
\]

and the last valuation is \(pr+(p-1)/2>r+1\). Again the increase is exactly one, and the constant coefficient stays a unit.

The same ramified argument works for \(p=3\) once \(r\ge1\): directly,

\[
[\sqrt D](A+B\sqrt D)^3=3A^2B+DB^3
\]

has term valuations \(r+1\) and \(1+3r\), which are distinct. The case \(p=3,r=0\) must be treated separately.

### 3.2 Odd unramified primes

Let \(p\) be odd with \(p\nmid D\) and \(a=v_p(s)=v_p(f)\ge1\). Choose the local unit

\[
\gamma=1+p\sqrt D.
\]

Its norm \(1-p^2D\) is a \(p\)-unit. The coefficient lemma yields

\[
v_p([\sqrt D]\gamma^{p^j})=j+1.
\]

The least \(p\)-power making the class scalar modulo \(p^a\) is \(p^{a-1}\), so its exact order is \(p^{a-1}\), including the trivial case \(a=1\). Because \(e_p=2a\), this is precisely

\[
p^{\lfloor(e_p-1)/2\rfloor}.
\]

This proof includes unramified \(p=3\).

### 3.3 Ramified primes at least five

Let \(p\ge5\), \(p\mid D\), and \(a=v_p(s)=v_p(f)\). If \(a=0\), there is no local conductor factor. Otherwise choose

\[
\gamma=1+\sqrt D.
\]

The norm \(1-D\) is a \(p\)-unit. Starting at coefficient valuation zero, the lemma gives

\[
v_p([\sqrt D]\gamma^{p^j})=j.
\]

The scalar class has exact order \(p^a\). Since \(e_p=2a+1\), this again supplies the full factor in \(T\).

### 3.4 Ramified three and the exact exceptional loss

Let \(3\mid D\) and \(a=v_3(s)=v_3(f)\).

If \(D\equiv3\pmod9\), use \(\gamma=1+\sqrt D\). Its first cube has coefficient \(3+D\) of valuation one. Every later cubing increases the valuation exactly once by the lemma. Its scalar order modulo \(3^a\) is \(3^a\).

If \(D\equiv6\pmod9\) and \(a=1\), the same \(\gamma\) is nonscalar modulo three but has scalar cube. Its class has exact order three. There is no loss at this depth.

If \(D\equiv6\pmod9\) and \(a\ge2\), use

\[
\gamma=1+3\sqrt D.
\]

Its coefficient starts at valuation one; every cubing increases that valuation exactly once. Its scalar order is \(3^{a-1}\). This is the sole factor of three removed in (1.3).

The loss at these exceptional depths reflects an actual local obstruction. Every scalar class in the ramified quotient has a representative \(1+t\sqrt D\), because a local unit has unit constant coefficient. Its cube has coefficient

\[
3t+Dt^3=3t\left(1+\frac D3t^2\right).
\]

When \(D/3\equiv2\pmod3\), this coefficient is divisible by nine whether or not \(3\mid t\). Its constant coefficient remains a three-adic unit. Further cubings increase the coefficient valuation at least once. Therefore every class modulo \(3^a\), \(a\ge2\), is killed by \(3^{a-1}\). The chosen generator attains that order. A different generator cannot restore a cyclic factor of order \(3^a\) in this local quotient.

When \(a=0\), no three-adic factor is present.

### 3.5 The dyadic factor, including the conductor correction

If \(D\) is even, put \(b=v_2(s)\). Then \(v_2(f)=b\), \(e_2=2b+1\), and \(\mathcal O_K=\mathbb Z[\sqrt D]\). Choose

\[
\gamma=1+\sqrt D.
\]

It has odd norm. For its successive squares,

\[
(A+B\sqrt D)^2=(A^2+DB^2)+2AB\sqrt D.
\tag{3.3}
\]

The constant coefficient stays odd, and \(v_2(B)\) increases exactly once at every squaring, starting from zero. Scalar membership modulo \(2^b\) is exactly \(v_2(B)\ge b\). The order is \(2^b\), the required dyadic factor of \(T\).

If \(D\) is odd, write \(e_2=2b\). Since \(n\ge4\), \(e_2\ge3\); in this even-valuation case \(b\ge2\). Choose

\[
\gamma=1+2\sqrt D.
\]

Its norm is odd; in (3.3), \(A\) remains odd and \(B\) remains even. Hence

\[
v_2([\sqrt D]\gamma^{2^j})=j+1.
\]

For \(D\equiv3\pmod4\), the conductor valuation is \(b\), and scalar membership requires \(v_2(B)\ge b\).

For \(D\equiv1\pmod4\), put \(\omega=(1+\sqrt D)/2\). The conductor valuation is \(b+1\), while

\[
A+B\sqrt D=(A-B)+2B\omega.
\]

Scalar membership modulo \(2^{b+1}\) requires \(v_2(2B)\ge b+1\), again \(v_2(B)\ge b\). The scalar coefficient \(A-B\) is odd, so this scalar residue is a unit.

In both odd-\(D\) cases the exact scalar order is \(2^{b-1}\), which equals \(2^{\lfloor(e_2-1)/2\rfloor}\). No dyadic factor is lost.

### 3.6 Assembly

Every local element used is a unit at the relevant prime, as witnessed by its norm. For each local factor, a power of the displayed prime kills its class and the preceding prime power does not; this proves the asserted exact order.

The local orders multiply to \(T/\delta=Q\). Applying (3.1) therefore proves that \(U_f\) contains a cyclic subgroup \(C\) of exact order \(Q\). This proves the local part of FOE.1.

## 4. Quotienting by global units

Let \(J\) be the image of \(C\) in \(A=U_f/H\). Put

\[
d=|C\cap H|.
\]

Since \(C\) and \(H\) have orders \(Q\) and \(h\),

\[
d\mid\gcd(Q,h),\qquad |J|=Q/d.
\]

A cyclic group has a subgroup of every order dividing its order, so \(J\) contains a cyclic subgroup of order \(Q/\gcd(Q,h)\). This does not assert that \(J\) itself has exactly that smaller order, or that it is a direct factor of \(G\).

If \(E\) annihilates \(A\), then \(u^E\in H\) for every \(u\in U_f\). In particular,

\[
C^E\subseteq H.
\]

The image of the power map on a cyclic group of order \(Q\) has order

\[
|C^E|=\frac Q{\gcd(Q,E)}.
\]

Lagrange's theorem proves (1.5). Equivalently, prime by prime,

\[
v_p(Q)\le v_p(E)+v_p(h),
\qquad\text{or}\qquad Q\mid Eh.
\tag{4.1}
\]

No Brown hypothesis has been used in this section.

## 5. Why a Brown point has a small unit index

### 5.1 The fundamental unit of the factorial order

Every totally positive unit \(\beta>1\) of \(\mathcal O=\mathbb Z[\sqrt F]\) has the form

\[
\beta=x+y\sqrt F,\qquad x,y\in\mathbb Z,\qquad
x^2-Fy^2=1.
\]

Its conjugate is \(1/\beta\); consequently \(x>0\) and \(y>0\), so \(y\ge1\). Thus

\[
\beta=\sqrt{1+Fy^2}+y\sqrt F
\ge\sqrt{1+F}+\sqrt F.
\]

At a Brown index the lower bound is attained by

\[
\alpha=m+\sqrt F,\qquad m^2=F+1.
\]

It is therefore the least totally positive unit of \(\mathcal O\) greater than one. The real quadratic unit theorem gives

\[
\mathcal O^{\times,+}=\langle\eta^h\rangle,
\]

so at a Brown point

\[
\eta^h=\alpha,\qquad
h=\frac{\log(m+\sqrt F)}{\log\eta}
=\frac{\operatorname{arsinh}\sqrt F}{\log\eta}.
\tag{5.1}
\]

The unit theorem used here is classical; see [3, Chapter 5]. This argument does not assume that \(\alpha\) is fundamental in the maximal order.

### 5.2 A uniform coefficient floor

Write the totally positive maximal-order unit as

\[
\eta=x+y\sqrt D,\qquad x,y>0,\qquad x^2-Dy^2=1.
\]

We claim \(y\ge c(D)\).

For \(D\equiv5\pmod8\), maximal-order coordinates are integral or half-integral, so \(y\ge1/2\).

For \(D\equiv1\pmod8\), half-integral coordinates would give odd integers \(a,b\) with \(a^2-Db^2=4\), impossible modulo eight. Thus \(x,y\) are integral. Odd \(y\) would give \(x^2\equiv2\pmod8\). If \(y\equiv2\pmod4\), it would give \(x^2\equiv5\pmod8\). Both are impossible; hence \(4\mid y\).

For even squarefree \(D\), the coordinates are integral and \(D\equiv2\pmod4\). Odd \(y\) would give \(x^2\equiv3\pmod4\). Thus \(2\mid y\).

For \(D\equiv3\pmod4\), integrality already gives \(y\ge1\).

Since

\[
\eta=\sqrt{1+Dy^2}+y\sqrt D,
\]

we obtain

\[
\log\eta\ge\operatorname{arsinh}(c(D)\sqrt D).
\tag{5.2}
\]

Equations (5.1) and (5.2) prove \(1\le h\le H_n\) at a Brown point. Combining with (1.5) proves FOE.2.

### 5.3 Prime-power consequences and the distinction between bounds and annihilators

**FOE.5.** Suppose \(n\) is Brown and \(E\) annihilates \(A\). Then \(H_n\ge1\), and for every prime \(p\),

\[
v_p(E)\ge
\max\!\left(0,\ v_p(Q)-\lfloor\log_p H_n\rfloor\right).
\tag{5.3}
\]

Indeed (4.1) gives \(v_p(Q)\le v_p(E)+v_p(h)\), while \(p^{v_p(h)}\le h\le H_n\). In particular, if \(p>H_n\), then the entire \(p\)-part of \(Q\) divides \(E\).

The aggregate condition \(Q/\gcd(Q,E)\le H_n\) is stronger than the separate inequalities (5.3): all missing prime powers must fit in the same integer \(h\), rather than each independently receiving the whole budget \(H_n\).

For example, for any fixed integer \(k\ge3\), every sufficiently large Brown index forces

\[
\prod_{\substack{n/(k+1)<p\le n/k\\p\ {\rm prime}}}
p^{\lfloor(k-1)/2\rfloor}
\ \mid\ \exp(A).
\tag{5.4}
\]

To see this, the asymptotic unit bound proved below gives \(H_n=O(\log n)\). In the fixed band, \(p>\max(H_n,\sqrt n,3)\) eventually, so \(v_p(n!)=k\), and the exceptional factor \(\delta\) does not affect \(p\). Apply (5.3) and multiply the relatively prime powers. This is a theoretical prime-band consequence, not an enumeration of indices.

If only \(\exp(A)\le B\) is known, \(B\) need not be an annihilator. There is nevertheless a valid size test: since \(\exp(A)\ge |J|\ge Q/h\), a Brown index must satisfy

\[
\exp(A)\ge Q/H_n.
\tag{5.5}
\]

Thus a proved bound \(B<Q/H_n\), with \(H_n\ge1\), excludes Brownness. The gcd test requires an actual annihilator; the size test requires only a valid numerical upper bound.

## 6. Factorial asymptotics, with the limiting argument justified

All logarithms are natural unless a base is displayed. Let

\[
\vartheta(x)=\sum_{p\le x}\log p.
\]

We use the prime number theorem in the form \(\vartheta(x)=x+o(x)\); see [4, equation (1.1)].

**FOE.6 — Squarefree kernel.**

\[
\log D=(\log2)n+o(n).
\tag{6.1}
\]

**Proof.** Fix a positive integer \(L\), and define

\[
S_L(n)=\sum_{j=1}^{L}
\left[
\vartheta\!\left(\frac n{2j-1}\right)
-\vartheta\!\left(\frac n{2j}\right)
\right].
\]

When \(n>(2L+1)^2\), every prime greater than \(n/(2L+1)\) is greater than \(\sqrt n\). For such a prime,

\[
v_p(n!)=\lfloor n/p\rfloor.
\]

The intervals

\[
\frac n{2j}<p\le\frac n{2j-1},\qquad 1\le j\le L,
\]

are exactly the bands in that range with odd factorial valuation. These primes contribute to \(D\); all other possible contributions are at most \(n/(2L+1)\). Hence

\[
S_L(n)\le\log D\le
S_L(n)+\vartheta\!\left(\frac n{2L+1}\right).
\tag{6.2}
\]

Apply the prime number theorem with \(L\) fixed. The lower and upper limiting ratios are trapped between

\[
\sum_{j=1}^{L}\left(\frac1{2j-1}-\frac1{2j}\right)
\quad\text{and}\quad
\sum_{j=1}^{L}\left(\frac1{2j-1}-\frac1{2j}\right)
+\frac1{2L+1}.
\]

Let \(L\) tend to infinity. The sums approach \(\log2\), proving (6.1). There is no use of the prime number theorem uniformly over a growing collection of intervals. \(\square\)

The exact identity (1.2) now gives

\[
\begin{aligned}
\log Q
&=\frac12\log F+\frac12\log D-\vartheta(n)-\log\delta\\
&=\frac12\log F-\kappa n+o(n).
\end{aligned}
\tag{6.3}
\]

The bounded loss is at most \(\log3\), including both small primes.

Elementary integral comparison of \(\sum_{j=1}^n\log j\) with \(\int_1^n\log t\,dt\) gives

\[
\log(n!)=n\log n-n+O(\log n).
\tag{6.4}
\]

Since \(c(D)\) lies between \(1/2\) and \(4\),

\[
\operatorname{arsinh}(c(D)\sqrt D)=\tfrac12\log D+O(1),
\]

and similarly \(\operatorname{arsinh}\sqrt F=\tfrac12\log F+O(1)\). Consequently the ratio defining \(H_n\) is

\[
\left(\frac1{\log2}+o(1)\right)\log n.
\]

At Brown indices,

\[
h\le\left(\frac1{\log2}+o(1)\right)\log n.
\tag{6.5}
\]

Finally \(|J|=Q/d\ge Q/h\). Equations (6.3) and (6.5) imply

\[
\log|J|\ge
\frac12\log(n!)-\kappa n+o(n),
\tag{6.6}
\]

which proves (1.8). Equivalently, for every \(\epsilon>0\), all sufficiently large Brown indices satisfy

\[
|J|\ge \sqrt{n!}\exp\!\left(-(\kappa+\epsilon)n\right).
\]

This quantifier formulation avoids interpreting the \(o(1)\) as a numerical bound at a particular index.

## 7. Upper class-number bound and the cyclic-subgroup index

**FOE.7.** Without a Brown hypothesis,

\[
|G|\le
\frac{4\sqrt F\,n(1+\tfrac12\log D)}h.
\tag{7.1}
\]

**Proof.** Let \(h_K\) and \(h_K^+\) be the wide and narrow maximal-order class numbers. Minkowski's theorem [3, Theorem 4.3, printed p. 70] gives an integral ideal representative of every wide class with norm at most

\[
\tfrac12\sqrt{\Delta_K}\le\sqrt D.
\]

The number of integral ideals of norm \(r\) in a quadratic field is at most the divisor function \(d(r)\). At a prime power \(p^j\), the split case has \(j+1\) ideals, and the inert and ramified cases have at most one; multiplication gives the bound. Therefore

\[
h_K\le\sum_{r\le\sqrt D}d(r)
=\sum_{ab\le\sqrt D}1
\le\sqrt D\sum_{a\le\sqrt D}\frac1a
\le\sqrt D\left(1+\tfrac12\log D\right).
\]

The narrow-to-wide kernel has order at most two: there are four real sign patterns, and the signs of the unit \(-1\) already identify opposite patterns. Thus

\[
h_K^+\le2\sqrt D\left(1+\tfrac12\log D\right).
\tag{7.2}
\]

The scalar units embed in the residue units, and \(|\mathcal O_K/f\mathcal O_K|=f^2\), so

\[
|U_f|\le\frac{f^2}{\varphi(f)}
=f\prod_{p\mid f}\frac p{p-1}
\le f\prod_{j=2}^{n}\frac j{j-1}
=fn.
\tag{7.3}
\]

The empty product when \(f=1\) causes no difficulty. Taking orders in (2.1) and using \(f\le2s\) proves

\[
|G|=\frac{h_K^+|U_f|}{h}
\le\frac{4s\sqrt D\,n(1+\tfrac12\log D)}h,
\]

as claimed. \(\square\)

Since \(h\ge1\) and \(\log D\le\log F\le n\log n\), (7.1) implies

\[
\log|G|\le\tfrac12\log F+O(\log n).
\tag{7.4}
\]

At a Brown index,

\[
|J|=\exp(J)\le\exp(A)\le\exp(G)\le|G|.
\]

Combining (6.6), (7.4), and \(\log F\sim n\log n\) proves all four limits (1.9), completing FOE.3.

For the index statement retain the factor \(1/h\) in (7.1), rather than dropping it. Because \(|J|=Q/d\) with \(d\le h\),

\[
[G:J]\le
\frac{4\sqrt F\,n(1+\tfrac12\log D)}Q
=
4\delta\,n(1+\tfrac12\log D)\frac P{\sqrt D}.
\]

The unit index cancels, so no Brown assumption is used. Equations (6.1) and the prime number theorem give (1.11), proving FOE.4.

## 8. What is narrowed, and what remains open

### 8.1 Precise restricted-family exclusions

**FOE.8.** For every fixed \(\epsilon>0\), all sufficiently large indices satisfying

\[
\exp(A_n)\le (n!)^{1/2-\epsilon}
\tag{8.1}
\]

are non-Brown.

Indeed (6.6) forces a lower bound with logarithm \(\tfrac12\log(n!)-O(n)\), while the logarithm of (8.1) is \((\tfrac12-\epsilon)\log(n!)\); the difference tends to infinity because \(\log(n!)/n\to\infty\).

More sharply, for every fixed \(\epsilon>0\), all sufficiently large indices satisfying

\[
\exp(A_n)\le\sqrt{n!}\exp\!\left(-(\kappa+\epsilon)n\right)
\tag{8.2}
\]

are non-Brown. Apply (6.6) with error bounded by \(\epsilon n/2\).

Both conclusions also hold if \(A_n\) is replaced by \(G_n\). In particular, a family with \(\exp(A_n)\le\exp(Cn)\) for a fixed \(C\) has only finitely many Brown indices.

These statements do not assert that any given set of integers satisfies the displayed exponent bounds. No such new family is established here, so there is no new individual exclusion or effective numerical cutoff to report.

### 8.2 Structural explanation

Factorial valuations make the conductor large. Each sufficiently deep conductor prime contributes a cyclic principal-unit factor. Because these factors have orders at different primes, they combine into a single cyclic subgroup.

Passing from residue units to ideal classes can remove only the intersection with the global positive-unit image. A Brown point makes the factorial-order fundamental unit exactly \(m+\sqrt{n!}\), and this keeps that image's order at most logarithmic in \(n\). Most of the constructed cyclic subgroup therefore survives.

This distinguishes three quantities that cannot be interchanged: the class number \(|G|\), the exponent \(\exp(G)\), and the index \(h\) of positive unit groups. A large class number alone would not force a large element order. Here an element is produced before quotienting, and its surviving order is controlled explicitly.

At a Brown point \(\mathcal O=\mathbb Z[\alpha]\), where \(\alpha=m+\sqrt{n!}\) is a unit. The setting therefore also meets the subject of unit-generated quadratic orders; class-number estimates in [5] provide context. None of those estimates is used to prove the cyclic subgroup or the exponent bound here.

### 8.3 First gap

The exact missing input is an independently justified restriction on the exponent of the conductor kernel \(A_n\), or on one of its primary components, that conflicts with (1.5) or (5.3).

The present argument supplies a lower bound at a Brown point and a compatible general upper bound. Those bounds do not contradict each other. In particular, (7.1) is too large to exclude Brownness.

Finding \(\exp(A_n)\) by first determining the same Pell unit and its scalar return order can reintroduce the original difficulty. That is not an independent proof of exclusion. Genus information about a quotient of exponent two also does not bound the odd prime powers required by (5.3).

### 8.4 An explicit next lemma

**FOE.9 — Target lemma, open; not an asserted result.** Let \(\mathcal S\) be an explicitly described set of integers \(n>7\) with \(D_n>1\) and \(H_n\ge1\). For every \(n\in\mathcal S\), find a prime \(p\) such that

\[
q_p=v_p(Q_n)>\lfloor\log_p H_n\rfloor
\]

and prove, independently of a Pell-regulator lower bound, that

\[
\exp\!\left(A_n[p^\infty]\right)
\ \mid\
p^{\,q_p-\lfloor\log_p H_n\rfloor-1}.
\tag{8.3}
\]

Here \(A_n[p^\infty]\) denotes the subgroup of elements of \(p\)-power order. Such a lemma would contradict (5.3), proving that \(\mathcal S\) contains no Brown index.

For primes \(p>H_n\), this target simplifies to showing that the \(p\)-primary exponent is at most \(p^{q_p-1}\), whereas Brownness forces at least \(p^{q_p}\). It is enough to obtain the contradiction at a single prime for each index; bounding the whole class number is unnecessary.

No nonempty new family \(\mathcal S\) with property (8.3) is proved in this manuscript. An alternative sufficient next lemma is a uniform exponent bound of the form (8.2) with effective constants, followed by a separate rigorous treatment of the remaining finite interval. That alternative also remains open.

## 9. Proof challenges and review status

Three independent AI review tasks checked local orders, the unit-index and annihilator argument, and the asymptotic/class-number bounds. This is adversarial AI checking, not independent human validation or formal verification. All proposed additions remain pending mathematical review.

The checks materially changed or clarified the argument:

1. The full ramified three-adic quotient cannot always be treated as cyclic. The exceptional case \(D\equiv6\pmod9\), \(v_3(s)\ge2\), requires a factor-three loss. The proof now establishes the exact local exponent in that case.
2. The half-integral maximal basis changes the conductor at two. Tracking the coefficient of \(\omega=(1+\sqrt D)/2\) restores the full desired dyadic factor.
3. The actual image has order \(Q/d\), with \(d\mid\gcd(Q,h)\); it need not have order exactly \(Q/\gcd(Q,h)\).
4. Narrow and ordinary unit images cannot be interchanged. The exact sequence uses both real places at both levels.
5. \(H_n=0\) must be handled before taking \(\log_p H_n\) or dividing by \(H_n\).
6. A numerical upper bound on an exponent need not annihilate the group. The gcd and size criteria are stated separately.
7. The squarefree-kernel estimate uses a fixed number of prime bands before taking the limit. No unproved uniform interchange is needed.
8. Retaining \(1/h\) in the class-number upper bound shows that the cyclic-subgroup index estimate is unconditional.
9. No result here shows that \(G_n\) is cyclic, that its cyclic subgroup is a direct summand, that the Brocard solution set is finite, or that there is any newly excluded integer.
10. No dependence on abc, GRH, A6.116, an announced December 2026 theorem, a numerical computation, or a counterexample search is concealed in the proofs.

## 10. Verified references and dependency notes

The cited mathematical statements were checked in the linked primary documents on 13 December 2026.

1. **Gene S. Kopp and Jeffrey C. Lagarias**, *Ray class groups and ray class fields for orders of number fields*, Essential Number Theory **4** (2025), 1–65. [DOI](https://doi.org/10.2140/ent.2025.4.1); [author preprint](https://arxiv.org/pdf/2212.09177). The exact sequence used is Theorem 6.5, equation (6.1), Section 6.2, printed p. 33 of the inspected preprint. Both real embeddings are retained at both levels; this is the narrow specialization, not the ordinary-class specialization.
2. **Keith Conrad**, *The conductor ideal of an order*. [Author's notes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/conductor.pdf). Example 2.1 identifies the quadratic conductor; pp. 15–16, equations (5.4)–(5.7), give the ordinary order-change sequence and its ideal construction. The narrow statement is supplied by reference 1.
3. **J. S. Milne**, *Algebraic Number Theory*, version 3.08, 19 July 2020. [Author's course notes](https://www.jmilne.org/math/CourseNotes/ANT.pdf). Theorem 4.3, printed p. 70, is the Minkowski ideal-class representative bound. Chapter 5 supplies the unit theorem. The divisor-count estimate and all factorial-order consequences above are derived in this manuscript.
4. **Atle Selberg**, *An Elementary Proof of the Prime-Number Theorem*, Annals of Mathematics **50** (1949), 305–313. [Primary-paper scan](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf). Equation (1.1), p. 305, is the prime number theorem in the theta-function form. The parity-band argument for the squarefree part is supplied in Section 6 above.
5. **Gene S. Kopp and Jeffrey C. Lagarias**, *Unit-generated orders of real quadratic fields I. Class number bounds*, [author preprint, arXiv:2512.11311](https://arxiv.org/pdf/2512.11311). Theorem 1.2 concerns class-number growth in unit-generated orders. Cited only for context, not as a premise of FOE.1–FOE.8.

**Handoff.** Review FOE.1 and the small-prime construction first; then verify the specialization of the narrow sequence and the finite obstruction. The first unresolved mathematical task is FOE.9. The branch is intended for review by the integrator; no shared claim status or index has been changed.
