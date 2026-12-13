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


---

## 11. Continuation: analytic primary-component tests and simultaneous rational reconstruction

**13 December 2026; GPT-6.2, commit identifier gpt-6.2-sol-web. New AI mathematical deductions pending review.** Sections 0–10 and their provenance are retained. No research code, Lean, experiments, numerical enumeration, or counterexample searches were used. The results below use established class number formulas, elementary local algebra, the prime number theorem, and, in Section 15.2 only, the Baker–Harman–Pintz short-prime-interval theorem. No abc, GRH or announced theorem is used. There is no new excluded individual index or claimed unconditional finiteness. In particular, a formally equivalent analytic test is not a practical substitute for testing the square directly.

The new contribution is threefold:

- Exact valuations at **every factorial prime** of the quadratic p-adic L-values forced by a Brown point, including the correct dyadic normalization. This makes the preceding exponent obstruction into a certificate depending on Dirichlet characters rather than requiring the fundamental Pell unit.
- A low-precision reconstruction of a **single common rational invariant**, using only primes above n/4 and at most two p-adic digits of their L-values. This retains information lost by separate vanishing or exponent tests. An elementary real separation bound gives a mathematically complete, though expensive, analytic decision criterion.
- Many growing ramified primes must have very large unit-coefficient depths at Brown points. A theoretical construction explains why an unrestricted bound on these depths across all quadratic fields is impossible: one must exploit the exact factorial kernel and its height.

### 11.1. Notation

Retain F=n!=Ds^2, e_p=v_p(F), K=Q(sqrt D), the order O=Z[s sqrt D], G=Pic^+(O), A=ker(G -> Pic^+(O_K)), and h=[O_K^{times,+}:O^{times,+}] from Sections 1–10. The following assumes n>=6 and D>1 unless otherwise indicated. All sufficiently large n satisfy D>1 by (6.1); at every Brown point it is automatic.

Write Delta for the **fundamental discriminant** of K, not 4F, and put

\[
d_0=\sqrt{\Delta/D}=\begin{cases}1&D\equiv1\bmod4,\\2&D\equiv2,3\bmod4.\end{cases}
\qquad \chi=\chi_\Delta=(\Delta/\cdot).
\]

Let \(c_K=|\operatorname{Pic}^{+}(\mathcal O_K)|\) and let \(\eta>1\) generate the totally positive maximal-order units. Thus \(c_K\) is a class number, distinct from the positive unit index \(h\). The number

\[
\rho=\frac{c_K}{h}
\]

is a positive rational. For each prime p use the Kubota–Leopoldt L-function in the normalization of [6, Theorem 2.1], and the p-adic logarithm with \(\log_p p=0\), killing roots of unity. Valuations on algebraic extensions are normalized by \(v_p(p)=1\). All congruences between rational p-adic quantities mean divisibility in \(\mathbb Z_p\) (or the indicated valuation inequality), not a congruence of real logarithms.

## 12. Exact analytic valuation identity (FOE.10)

### 12.1. A p-adic norm-one calculation

**Lemma.** Suppose \(F=n!\), \(n\ge6\), and \(m^2=F+1\). Put \(\alpha=m+\sqrt F\). For every prime \(p\le n\) there is a sign \(\sigma_p\in\{\pm1\}\) such that

\[
\frac{\log_p\alpha}{\sqrt F}
\equiv \sigma_p
\pmod{p^{e_p-\mathbf1_{\{2,3\}}(p)}}.
\tag{12.1}
\]

In particular the quotient lies in \(\mathbb Z_p^\times\) and

\[
v_p(\log_p\alpha)=e_p/2.
\tag{12.2}
\]

**Proof.** For odd p, the coprime-at-p factors \(m-1,m+1\) imply \(m\equiv\sigma_p\bmod p^{e_p}\). At two, \(m\) is odd and one of these factors has valuation exactly one, giving \(m\equiv\sigma_2\bmod 2^{e_2-1}\). Here \(e_2\ge4\) and \(e_3\ge2\) for n>=6. In a completion containing \(\sqrt F\), let \(t=\sqrt F/m\), of positive valuation. The identity \(\alpha^{-1}=m-\sqrt F\) gives

\[
2\log_p\alpha=\log_p\frac{1+t}{1-t}
=2\sum_{j\ge0}\frac{t^{2j+1}}{2j+1}.
\]

Both logarithm series converge; division by 2 is legitimate even at 2 since we are in characteristic zero. Thus

\[
\frac{\log_p\alpha}{\sqrt F}
=\frac1m\left(1+\sum_{j\ge1}
\frac{F^j}{(2j+1)m^{2j}}\right).
\]

For \(p\ge5\), \(p^j>2j+1\) for j>=1, so \(v_p(2j+1)\le j-1\) and the tail is divisible by \(p^{e_p}\). For p=3, \(3^{j+1}>2j+1\) gives \(v_3(2j+1)\le j\), and the tail is divisible by \(3^{e_3-1}\) since \(e_3\ge2\). At p=2 all denominators \(2j+1\) are odd, so the tail is divisible by \(2^{e_2}\). The stated congruences follow from the corresponding congruences on \(1/m\). All precisions are at least one, so the quotient is a unit. This proves (12.1)–(12.2). No assumption on p being split, inert or ramified is needed.

### 12.2. Class number formula, with the narrow normalization

The quadratic p-adic class number formula, [6, Theorem 2.1] or [7, Theorem 2.6], yields, up to a simultaneous choice of sign of the square root and regulator,

\[
L_p(1,\chi)=\left(1-\frac{\chi(p)}p\right)
\frac{c_K\log_p\eta}{\sqrt\Delta}.
\tag{12.3}
\]

Indeed, if \(\varepsilon\) is the ordinary generator positive in the chosen real embedding, the ordinary formula has numerator \(2h_K\log_p\varepsilon\). If its norm is -1, then \(c_K=h_K\) and \(\eta=\varepsilon^2\); if its norm is +1, then \(c_K=2h_K\) and \(\eta=\varepsilon\). Both cases give exactly the same numerator in (12.3). The Euler factor must remain present at unramified primes. For valuations and squares all choices of sign are immaterial.

Define a rational p-adic invariant using only the known field and factorial:

\[
V_p=\frac{d_0}{s}\left(1-\frac{\chi(p)}p\right)^{-1}L_p(1,\chi)\in\mathbb Q_p.
\tag{12.4}
\]

The p-adic L-value is in \(\mathbb Q_p\) since the character is rational-valued (also directly from the series in Section 14). At a Brown point, \(\eta^h=\alpha\) by Section 5. Consequently

\[
V_p=\pm\rho\frac{\log_p\alpha}{\sqrt F}.
\tag{12.5}
\]

For all p<=n put

\[
q'_p=\left\lfloor\frac{e_p-1}{2}\right\rfloor
-\mathbf1_{\{p=2,\ 2\mid D\}}.
\]

**Theorem (exact valuations).** At every Brown n>=6,

\[
\boxed{v_p(L_p(1,\chi))=q'_p+v_p(c_K)-v_p(h)\quad(p\le n).}
\tag{12.6}
\]

Proof: take valuations in (12.3), use (12.2), and subtract \(v_p(h)\). For odd p ramified in K, \(v_p(\Delta)=1,\chi(p)=0\), so the constant term is \((e_p-1)/2\). For odd unramified p it is \(e_p/2-1\), since \(v_p(1-\chi(p)/p)=-1\). At two the three possibilities are: even D, discriminant valuation 3 and \(e_2=2v_2(s)+1\); odd D≡3 mod 4, discriminant valuation 2 and even \(e_2\); odd D≡1 mod 4, discriminant valuation zero and Euler-factor valuation -1. These give the stated correction. In particular the exceptional factor of 3 in Q from the cyclic local construction is **not** lost in this logarithmic identity: the Brown unit itself is already deep enough for (12.1). There is instead a factor of 2 lost if D is even.

Taking the product over p<=n yields an equality of positive rationals

\[
\prod_{p\le n}p^{v_p(L_p(1,\chi))}
=\frac{T_n}{2^{\mathbf1_{2\mid D}}}
\frac{(c_K)_{\le n}}{(h)_{\le n}},
\tag{12.7}
\]

where \(z_{\le n}=\prod_{p\le n}p^{v_p(z)}\) for a positive integer z. No integrality of an individual value at 2 has been assumed.

### 12.3. Finite exclusion and aggregate excess budgets (FOE.11)

Recall the explicit \(H_n\) in (1.6), and set

\[
C_n=2\sqrt D(1+\tfrac12\log D),
\]

the unconditional upper bound on \(c_K\) from (7.2). If \(H_n=0\), the preceding exclusion already applies; otherwise let \(l_p=v_p(L_p(1,\chi))\), integers since the nonzero values are rational p-adic numbers. Nonvanishing follows also from (12.3): a p-adic logarithm of a non-torsion algebraic unit in a finite extension cannot vanish, since a power lies in the neighborhood where the logarithm is injective.

Define the deficit and excess products

\[
D_-=\prod_{p\le n}p^{\max(0,q'_p-l_p)},\qquad
D_+=\prod_{p\le n}p^{\max(0,l_p-q'_p)}.
\]

At a Brown point, (12.6) gives **divisibilities**, not just inequalities:

\[
D_-\mid h,\qquad D_+\mid c_K.
\tag{12.8}
\]

Thus either \(D_->H_n\) or \(D_+>C_n\) excludes Brownness. Also each \(l_p<q'_p-\lfloor\log_p H_n\rfloor\) is a one-prime exclusion. In particular, for \(p>H_n\) the valuation at a solution is exactly \(q'_p+v_p(c_K)\), not just a lower bound.

For large n, \(H_n=O(\log n)\) and \(\log C_n=\frac12(\log2)n+o(n)\) by Sections 6–7. Let \(\mathcal P\) be any subset of primes p>H_n up to n. At a Brown point the total excess-weight bound is

\[
\sum_{p\in\mathcal P}(l_p-q'_p)\log p\le\log C_n.
\tag{12.9}
\]

For terminal primes n/2<p<=n, q'_p=0 for all sufficiently large n. By the prime number theorem their total weight is \(n/2+o(n)\). Therefore Brownness requires

\[
\sum_{\substack{n/2<p\le n\\l_p=0}}\log p
\ge\left(\frac{1-\log2}{2}-o(1)\right)n.
\tag{12.10}
\]

More generally, among primes n/4<p<=n, the weight of primes with exact minimal valuation \(l_p=q'_p\) is at least \((3/4-\log2/2-o(1))n\). These are restrictions on **one index**, not averages over indices. The terminal-prime condition is useful because the vanishing of a Bernoulli congruence there is charged entirely to the maximal-order class number rather than to conductor depth.

No theorem that the actual factorial characters violate either budget is asserted.

## 13. An exact primary-component test in the third factorial band (FOE.12)

Here assume \(n\ge16\) and a prime \(p\ge5\) with

\[
(n+2)/4<p\le n/3.
\tag{13.1}
\]

Then \(p>\sqrt n\), so \(e_p=3,\ p\mid D,\ v_p(s)=1\), and \(v_p(f)=1\).

**Lemma (no contributions from other conductor primes).** For every prime \(p\ge5\) with \((n+2)/4<p\le n\), the p-part of \(U_f\) is of order p if \(e_p=3\), and trivial if \(e_p=1,2\).

Proof: every odd q dividing f satisfies q<=n/2; if q>n/2 its factorial valuation is exactly one and it cannot divide s. For an odd q and a>=1,

\[
|U_{q^a}|=q^{a-1}(q-\chi(q)).
\tag{13.2}
\]

Reduction modulo q has residue algebra \(\mathbb F_q\times\mathbb F_q\), \(\mathbb F_{q^2}\), or \(\mathbb F_q[X]/(X^2)\) in the split, inert or ramified case. Counting its units and dividing by q-1 gives q-1, q+1, or q respectively. Reduction from q^a to q contributes a factor \(q^{a-1}\) after removing scalars, since unit lifts contribute \(q^{2(a-1)}\) and scalar lifts \(q^{a-1}\). For q≠p odd, neither q nor q-\chi(q) is divisible by p: when \(\chi(q)=\pm1\), the latter is even and at most n/2+1<2p, and when \(\chi(q)=0\) it equals q. The dyadic local factor has order with no prime divisors beyond 2,3 by the analogous count over \(\mathbb F_2\) and its quadratic residue algebras. At q=p, e_p is 1,2 or3. In the first case there is no conductor factor, in the second a conductor of valuation one unramified at p gives order p-\chi(p), and in the third the ramified factor has order p. This proves the lemma. The small endpoint correction +2 in (13.1) avoids a possible q=2p-1 contribution.

For (13.1), write \(\eta=x+y\sqrt D\), with x,y positive integral or half-integral. At this odd ramified p, x is a p-unit by the norm-one equation. The p-primary part of \(U_f\) is exactly the ramified residue quotient at p. Hence its quotient by the global cyclic unit image is

\[
\boxed{
A[p^\infty]\simeq
\begin{cases}
C_p,&v_p(y)\ge1,\\
1,&v_p(y)=0.
\end{cases}}
\tag{13.3}
\]

Indeed \(\eta\) is scalar modulo p exactly when \(v_p(y)\ge1\); otherwise it has order p in this local quotient. No other local factor contributes to the p-part of its global order, by the lemma.

A second use of the norm-one logarithm identity, this time with \(t=y\sqrt D/x\) of valuation at least 1/2, gives

\[
v_p(\log_p\eta)=v_p(y)+1/2,\qquad p\ge5,\ p\mid D.
\tag{13.4}
\]

For clarity, dividing the series by \(t\) gives \(1+\sum_{j\ge1}t^{2j}/(2j+1)\), with tail of valuation at least 1 since \(v_p(2j+1)\le j-1\). The identity holds in the finite local field and uses no Brown premise.

By (12.3),

\[
v_p(L_p(1,\chi))=v_p(c_K)+v_p(y).
\tag{13.5}
\]

The exact sequence (2.1) and (13.3) now give

\[
\begin{aligned}
v_p(|G|)&=v_p(c_K)+\min(1,v_p(y)),\\
p\nmid|G|&\iff v_p(L_p(1,\chi))=0.
\end{aligned}
\tag{13.6}
\]

Thus a p-adic unit value gives an **independent** certificate that both the full p-class group and its conductor kernel have trivial p-part. This is a concrete way to achieve FOE.9 rather than merely restating it using another unspecified group exponent. Conversely, divisibility of the L-value may come from \(c_K\) and does not alone imply a nontrivial conductor kernel.

If n is Brown and \(p>H_n\), (13.4), (12.2) and \(\alpha=\eta^h\) give \(v_p(y)=1\) exactly. In particular \(A[p^\infty]\cong C_p\), and \(v_p(L_p(1,\chi))=1+v_p(c_K)\).

### 13.1. Generalized Bernoulli certificate with p-free conductor

For p as in (13.1) put \(\psi=\chi\,(\cdot/p)\), interpreted as the primitive character of conductor Delta/p, that is, remove the ramified quadratic character at p. Set \(k=(p-1)/2\). The published generalized AAC congruence, or the interpolation and congruence formulas in [7, Theorem 2.3, Proposition 2.4, Corollary 2.5], give

\[
L_p(1,\chi)\equiv 2B_{k,\psi}\pmod p,
\qquad
B_{k,\psi}=(\Delta/p)^{k-1}
\sum_{a=1}^{\Delta/p}\psi(a)B_k(ap/\Delta).
\tag{13.7}
\]

Indeed \(\omega^{-k}=(\cdot/p)\) on the units, where \(\omega\) is the Teichmüller character. The interpolation value at \(1-k\) is \(-(1-\psi(p)p^{k-1})B_{k,\psi}/k\). For p>=5, \(k\ge2\) and \(-1/k\equiv2\bmod p\). The Bernoulli polynomial denominator is prime to p because its degree k<p-1, by von Staudt–Clausen; the conductor is prime to p as well. Hence the congruence is well-defined. The primitive character at p must be removed before using the p-free conductor.

It follows that

\[
\boxed{p>H_n,\quad B_{(p-1)/2,\psi}\not\equiv0\bmod p
\quad\Longrightarrow\quad n!+1\text{ is nonsquare}.}
\tag{13.8}
\]

This certifies the vanishing p-primary exponent in FOE.9 for this entire **conditional-on-a-character-sum** family, with no fundamental-unit input, and with an explicit finite sum in the known D. It proves no uniform nonvanishing for these varying factorial characters.

## 14. Low-precision reconstruction of a common rational invariant (FOE.13)

A limitation of the preceding primewise tests is that they use only valuations. At a Brown point there is much stronger joint information: the normalized L-values must agree, up to a sign at each prime, with **one bounded rational number**. Squaring removes the independently varying signs.

Let \(n\ge16\), \(H_n\ge1\), and define

\[
\mathcal L_n=\{p\text{ prime}:p\ge5,\ (n+2)/4<p\le n,\ p>H_n\},
\qquad M_n=\prod_{p\in\mathcal L_n}p.
\]

For each p in this set, e_p is 1,2 or3, and \(q'_p=0,0,1\), respectively.

**Theorem (reconstruction).** If n is Brown, each V_p in (12.4) is p-integral, and its residue mod p satisfies

\[
V_p^2\equiv(a/b)^2\bmod p
\tag{14.1}
\]

for a single coprime pair of positive integers \(a,b\) with \(a\le C_n,\ b\le H_n\). One can take \(a/b=\rho=c_K/h\) in lowest terms. If

\[
M_n>C_n^2H_n^2,
\tag{14.2}
\]

there is **at most one** such positive reduced fraction, irrespective of Brownness.

Proof: at a Brown point p>H_n implies p is prime to h and hence \(\rho\in\mathbb Z_p\). Equations (12.1),(12.5) prove (14.1) and the bounds follow from (7.2),(1.6). If two candidate fractions satisfy (14.1), every p in \(\mathcal L_n\) divides \(a_1^2b_2^2-a_2^2b_1^2\) since both denominators are p-units. Their product divides this integer, whose absolute value is at most \(C_n^2H_n^2\). Under (14.2) it is zero. Positivity and reducedness imply the two fractions coincide.

Condition (14.2) holds for all sufficiently large n: \(H_n=O(\log n)\), the prime number theorem gives \(\log M_n=(3/4+o(1))n\), whereas \(\log(C_n^2H_n^2)=(\log2+o(1))n\), and \(3/4>\log2\). No numerical onset is claimed. For n where the finite condition fails, nonexistence of a fraction is still an exclusion, but uniqueness is not guaranteed.

The large primes suffice with at most **two** p-adic digits of \(L_p(1,\chi)\). At e_p=1, p is ramified and s is a p-unit, so (12.4) needs the value mod p. At e_p=2, p is unramified and \(v_p(s)=1\); the factor \(p/(p-\chi(p))\) cancels that p, so again the value mod p suffices. At e_p=3, p is ramified and \(v_p(s)=1\); one first checks divisibility by p, then divides the value mod p^2 by p to obtain the required residue. A nonintegral V_p itself excludes Brownness at any p in \(\mathcal L_n\).

### 14.1. Explicit rational sums for the two digits

This step avoids evaluating the p-adic logarithm of any algebraic unit, or any infinite p-adic series to unspecified precision. Let p>=5 and \(N_p=\operatorname{lcm}(\Delta,p)\); then \(v_p(N_p)=1\). For \(p\nmid a\) let \(u_a=a^{p-1}-1\), divisible by p. Define

\[
Z_p=\sum_{\substack{1\le a<N_p\\p\nmid a}}\chi(a)
\left[
-\frac{u_a-u_a^2/2}{(p-1)N_p}
+\frac1{2a}+\frac{N_p}{12a^2}
\right].
\tag{14.3}
\]

All summands are rational p-integers. The exact convergent formula of Fieker–Zhang [6, Theorem 2.3] gives

\[
\boxed{L_p(1,\chi)\equiv Z_p\pmod{p^2}.}
\tag{14.4}
\]

For completeness, the series in that theorem has summand

\[
-\frac{\log_p a}{N_p}+
\sum_{j\ge1}(-1)^j \frac{N_p^{j-1}B_j}{j a^j}.
\]

By Fermat's theorem, \(\log_p a=(p-1)^{-1}\log_p(1+u_a)\). The log tail after the quadratic term is divisible by \(p^3\) because \(k-v_p(k)\ge3\) for all k>=3 at p>=5. Division by N_p costs one p-adic digit. The terms j=1,2 are respectively \(1/(2a)\) and \(N_p/(12a^2)\). Odd j>=3 vanish. For even j>=4, von Staudt–Clausen gives \(v_p(B_j)\ge-1\), so the term has valuation at least \(j-2-v_p(j)\ge2\) (use \(5^{j-3}>j\) for j>=4 to bound \(v_p(j)\le j-4\) when needed, or directly \(5^{j-2}>j\)). The valuations tend to infinity, so reduction of the convergent series and finite sum is legitimate. This proves (14.4). No computation of the sum has been performed.

Consequently (14.1)–(14.2) form a finite, unit-free rational-congruence criterion using elementary arithmetic on the known factorial squarefree kernel. The conductor of the character can be exponentially large in n; this is a **precision** reduction, not a claim of low total computational complexity.

### 14.2. A complete analytic criterion and why its real part is expensive (FOE.14)

The classical real quadratic class number formula in the narrow conventions of Section 7 (see also main E3.4–6) is

\[
\sqrt\Delta L(1,\chi)=c_K\log\eta.
\tag{14.5}
\]

Define \(B_F=\sqrt{F+1}+\sqrt F>1\), a positive real algebraic unit of degree at most four. At a Brown point, \(B_F=\alpha\), and (14.5) gives

\[
\frac{\sqrt\Delta L(1,\chi)}{\log B_F}=\frac{a}{b}.
\tag{14.6}
\]

Conversely, if this positive real quotient is rational, then n is Brown. In fact put \(U=\eta^{c_K}\in K^\times\). Equality to a positive fraction a/b gives \(U^b=B_F^a\). If F+1 is nonsquare, \(\sqrt{F+1}\notin K\): otherwise its squarefree part would equal D>1, contrary to \(\gcd(F,F+1)=1\). There is an automorphism of \(K(\sqrt{F+1})/K\) which sends \(B_F\) to \(\sqrt F-\sqrt{F+1}=-B_F^{-1}\). Applying it to the equality forces \(B_F^{2a}=(-1)^a\), impossible since B_F>1 and a>0. This proves the converse. It is a rationality reformulation, not a proof of rationality or irrationality for the family.

A fully explicit positive separation can be obtained **without a Pell calculation**. From periodicity of the nonprincipal character and partial summation, \(|L(1,\chi)|\le2+\log\Delta\): sum the first Delta terms by the harmonic bound, and bound the tail by 1 using partial sums of absolute size at most Delta. Set

\[
W=H_n\sqrt\Delta(2+\log\Delta)+C_n\log B_F,\qquad
\epsilon_n=e^{-1}(1+e^W)^{-3}.
\tag{14.7}
\]

If \(a\le C_n,\ b\le H_n\) are positive integers and n is not Brown, then

\[
\left|b\sqrt\Delta L(1,\chi)-a\log B_F\right|\ge\epsilon_n.
\tag{14.8}
\]

Indeed \(Z=U^b B_F^{-a}\) is an algebraic unit in the field \(K(\sqrt{F+1})\) of degree at most four, and \(Z\ne1\) by the automorphism argument. All its conjugates have absolute value at most \(\exp(W)\): the conjugates of U are U and U^{-1}, and those of B_F are among \(\pm B_F,\pm B_F^{-1}\). The nonzero algebraic integer \(Z-1\) has nonzero integral norm, so its absolute value at the chosen real place is at least \((1+e^W)^{-3}\). Write \(t=b\log U-a\log B_F\); if \(|t|\le1\), the mean value theorem gives \(|e^t-1|\le e|t|\). If \(|t|>1\), (14.8) is immediate. This proves the separation.

Thus under the finite hypotheses of Section 14 and (14.2), one has an exact theoretical decision rule:

1. If a required V_p is nonintegral, or no bounded positive reduced fraction matches the residues (14.1), the index is not Brown.
2. Otherwise the fraction is unique. The index is Brown **if and only if** its real difference in (14.8) is less than \(\epsilon_n\).

Necessity follows from (14.6) and sufficiency from (14.8). The real comparison is mathematically finite: partial summation provides error bounds for the L-series, and one can enclose the real logarithm with rigorous rational interval bounds. Since the difference is either zero or at least \(\epsilon_n\), a comparison with \(\epsilon_n/2\) at sufficient precision terminates. These are mathematical statements, not a proposed computation in this run.

The separation constant is extremely small, since \(C_n\) is of size \(\exp((\log2/2+o(1))n)\). An ordinary asymptotic class-number estimate does not give this precision. This explains a limitation of the analytic reformulation: the easy asymptotic separation for **two rational candidates** is not a separation for the real L-expression from a rational. The norm argument pays for the latter. The simple square test is vastly cheaper than this general-purpose analytic decision procedure.

## 15. Growing ramified depths and the limitation of a uniform AAC argument (FOE.15–17)

### 15.1. Exact depth and a superpolynomial coefficient floor

For any Brown point, any ramified prime \(p\ge5\), and \(\eta=x+y\sqrt D\), equations (12.2),(13.4) imply

\[
\boxed{v_p(y)=\frac{e_p-1}{2}-v_p(h).}
\tag{15.1}
\]

The half-integral coordinates cause no valuation issue at odd p. In particular, whenever p>H_n, the subtraction is zero. This is an equality of depths, not a lower bound coming just from divisibility.

One simple consequence not requiring a growing-prime-band equidistribution theorem is as follows. Put \(R_s=\prod_{p\ge5,\ p\mid D}p^{v_p(s)}\). For each fixed J, the odd Legendre bands with \(e_p=2j-1\), \(2\le j\le J\), supply

\[
\liminf_{n\to\infty}\frac{\log R_s}{n}
\ge\sum_{j=2}^{J}(j-1)\left(\frac1{2j-1}-\frac1{2j}\right).
\]

Indeed all primes in those finitely many bands exceed \(\sqrt n\) for large n, and the prime number theorem applies at each fixed dilation. The sum diverges with J by comparison with \(1/(4j)\). Therefore \(\log R_s/n\to\infty\) for the entire factorial sequence. At a Brown point, the product of ramified p-powers in the numerator of y (only denominators 1 or2) has logarithm at least \(\log R_s-\log h\), by (15.1). Since \(h=O(\log n)\), it follows that along any unbounded sequence of Brown points,

\[
\frac{\log(2y)}{\log D}\longrightarrow\infty.
\tag{15.2}
\]

In particular the fundamental unit coefficient exceeds every fixed power of its squarefree radicand eventually on such a sequence. This is a weak consequence of the stronger weighted odd-block arguments already on main (A6.101/A6.94); its proof here only uses fixed prime bands. It highlights the height restriction missing from the unrestricted AAC model below. The same argument yields \(h=o(\log n)\), since \(\log\eta>\log(y\sqrt D)=\omega(n)\). No assertion that an unbounded sequence exists is made.

### 15.2. Polynomially deep coefficients at many growing primes

**Theorem.** For every sufficiently large Brown index n, there are at least \(n^{19/59}/32\) distinct ramified primes p, each of size comparable to \(n^{40/59}\), such that

\[
v_p(y)\ge n^{19/59}/32.
\tag{15.3}
\]

The numerical onset is unspecified. Use the Baker–Harman–Pintz theorem [8, Theorem 1]: for every sufficiently large real x, there is a prime in \([x-x^{21/40},x]\).

Proof: put \(K_0=n^{19/59}/8\) (a real number). For each odd integer \(k\in[K_0,2K_0]\), take \(x=n/k\). The Legendre band has width

\[
x-\frac{n}{k+1}=\frac{n}{k(k+1)}.
\]

Its ratio to \(x^{21/40}\) equals \(n^{19/40}/(k^{19/40}(k+1))\). Since \(k\le n^{19/59}/4\), this ratio is at least \(4^{59/40}/(1+1/k)>1\). Hence the BHP interval lies strictly above \(n/(k+1)\) and yields a prime p in \((n/(k+1),n/k]\). The bands are disjoint; their primes satisfy \(p\asymp n^{40/59}\), in particular \(p>\sqrt n\), \(p\ge5\), \(p>H_n\) for all sufficiently large n. Thus \(e_p=k\) is odd, p ramifies, and (15.1) gives \(v_p(y)=(k-1)/2\ge K_0/4\) for large n. There are at least \(K_0/4\) odd integers in the band for large n. This proves (15.3).

This also supplies high L-value divisibility at those primes by (13.5), which is valid at every ramified p>=5, not only the third factorial band. More precisely \(v_p(L_p(1,\chi))\ge n^{19/59}/32\).

**Conditional consequence:** A bound
\[
\max_{\substack{p\ge5\\p\mid D_n}} v_p(y_n)
=o((\log D_n)^{19/59})
\]
on the **specific factorial squarefree-kernel sequence**, where \(y_n\) is the coefficient of its least positive norm-one maximal-order unit, would imply finitely many Brown indices. The quantifiers and the changing fields matter. This is a new sufficient target, not an established general bound. It supplies no effective classification.

### 15.3. Why a general uniform ramified-depth bound cannot work

The literal uniform ramified-coefficient question posed in [7, p. 6, Question 1] must not be assumed in the present argument. The following elementary existence construction shows that there is no universal fixed bound for the coefficient valuation even for a single fixed odd prime in unrestricted real quadratic fields. It also accommodates arbitrarily prescribed simultaneous depths. The elementary mechanism is close to the primitive-unit controls A6.103–105 already integrated on main; no literature-priority claim is made. This is an existence proof by squarefree values of two linear forms, not a numerical search for counterexamples.

Fix a nonempty finite set of odd primes \(\mathcal S\) and integers \(k_p\ge1\) for p in \(\mathcal S\). Put

\[
R=\prod_{p\in\mathcal S}p,\qquad S=\prod_{p\in\mathcal S}p^{k_p}.
\]

There exist infinitely many positive squarefree integers

\[
d=R b(2+RS^2b),\qquad b\equiv1\bmod 2R.
\tag{15.4}
\]

To prove this, let \(b\) vary in the indicated progression. The two factors b and \(2+RS^2b\) are odd, coprime to R and mutually coprime (their gcd divides 2). At every prime \(\ell\nmid2R\), excluding square factors in the two linear values removes exactly two distinct residue classes modulo \(\ell^2\); the slopes are invertible there. Excluding the finitely many primes \(\ell\le Y\) has density \((2R)^{-1}\prod_{\ell\le Y,\ell\nmid2R}(1-2/\ell^2)\), bounded below by a fixed positive constant independent of Y, by convergence of the sum of reciprocal squares. For b<=X the number of exclusions caused by primes \(\ell>Y\) is at most \(2X\sum_{\ell>Y}\ell^{-2}+O_{R,S}(\sqrt X)\), since the two linear values are positive and \(O_{R,S}(X)\). Choose fixed Y so the tail is less than half the positive lower density, then let X tend to infinity. Infinitely many squarefree values follow, with p|d exactly once for p in \(\mathcal S\).

For such d put \(t=1+RS^2 b\). Direct expansion gives

\[
t^2-dS^2=1,\qquad \epsilon=t+S\sqrt d.
\tag{15.5}
\]

Since R,S,b are odd, \(d\equiv3\bmod4\) (S^2≡1 mod4), so the maximal order has integer coordinates and negative norm -1 is impossible modulo four. For all sufficiently large b, \(2t<d\), because d is quadratic and t linear in b. Every positive norm-one unit greater than one in this maximal order exceeds \(2\sqrt d\); if \(\epsilon\) were a proper power of the generator, it would therefore exceed \(4d\), whereas \(\epsilon<2t<d\). Thus \(\epsilon\) is the actual fundamental unit, and its coefficient is exactly S. In particular its valuations at p in \(\mathcal S\) are exactly the prescribed k_p, and all such primes are ramified.

The model shows why (15.3) cannot itself contradict an unrestricted theorem on ramified valuations. The factor \(d\ge R^2 S^2 b^2\) in the construction gives \(S<\sqrt d/R\), while the factorial case requires the opposite extreme (15.2), \(y>D^C\) for every fixed C at large Brown points. The exact factorial-height coupling is a substantial additional restriction. A proof of a uniform upper depth bound for that particular sequence must use it, not just the fact that the prime ramifies.

## 16. Self-audit, dependencies, first gap and next lemma

**Audit and limitations.** The new written deductions have been checked for sign, Euler-factor, conductor, and valuation conventions, including small primes. No independent referee was available in this continuation; all new labels remain pending independent review. The previous AI review provenance in Section 9 pertains to the preceding turn, not to these new results.

- Equation (12.6) subtracts \(v_p(h)\) and adds \(v_p(c_K)\); neither can be silently omitted. For p>H_n the former vanishes. At p=2 the discriminant rather than squarefree radicand determines the correction. The p=3 exceptional cyclic quotient loss of Section 3.4 is not a loss in the logarithm of the already-deep Brown unit.
- The upper bound on \(v_p(2j+1)\) used in (12.1) and (13.4) depends on p>=5; at 3 the factorial precision is at least two. Division by 2 in the norm-one identity is performed in a characteristic-zero field, not modulo two.
- Equation (13.3) uses the strict endpoint \((n+2)/4\) to rule out p-divisibility from a different local factor q. A global p-class need not be a conductor class; the implication in (13.8) is from a unit L-value and not from a mere vanishing congruence.
- In (14.3), \(N_p\) is the least common multiple of the **fundamental** character conductor and p. The two-digit truncation includes the \(B_1,B_2\) terms and the quadratic correction to the logarithm before division by \(N_p\). The square of V_p is used because choices of local root sign are independent.
- Uniqueness of the rational fraction in Section 14 is not its existence, nor does existence prove Brownness. The additional real condition is essential. The separation (14.8) is finite but very inefficient, and uses an actual norm argument rather than equating a close real approximation with equality.
- The polynomial exponents 19/59 and 40/59 in (15.3) arise from fitting an interval of length \(n/k^2\) around \(n/k\) to the BHP exponent 21/40. The constant 1/8 in K_0 leaves strict room for the endpoints. The proof needs BHP, not GRH or an unproved prime-gap bound.
- The infinite model in Section 15.3 has variable d and loses the exact factorial radical and height. It is not a sequence of Brown solutions, and no assertion of a new numerical exclusion follows. The earlier A6.103–105 controls are relevant precedent.

**Verified references for this continuation.**

[6] Claus Fieker and Yinan Zhang, *An application of the p-adic analytic class number formula*, LMS Journal of Computation and Mathematics 19(1) (2016), 217–228, [DOI](https://doi.org/10.1112/S1461157016000097), [publisher full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5AF6C8AA639096F737C10056CA814DB9/S1461157016000097a.pdf/an_application_of_the_padic_analytic_class_number_formula.pdf). Inspected Theorem 2.1 on p. 218 and Theorem 2.3 on p. 219 in text and rendered pages. The former includes the Euler factor even for ramified primes and is for any prime. The latter is the convergent formula used to derive the rational two-digit truncation. No algorithmic complexity or heuristic claim in the paper is used.

[7] Nic Fellini, *Congruence relations of Ankeny–Artin–Chowla type for real quadratic fields*, [arXiv:2410.20934v3](https://arxiv.org/pdf/2410.20934v3), 8 November 2024. Read Theorem 1.1 (p. 3), p. 6 Question 1, and Theorem 2.3, Proposition 2.4, Corollary 2.5 and Theorem 2.6 (pp. 8–9), with rendered relevant pages inspected. Use the classical p-adic class number formula and interpolation congruence, not the general AACM conjecture, nor its composite variant, nor any asserted numerical classification. The existence construction in Section 15.3 is a direct deduction addressing the literal unrestricted uniform question.

[8] R. C. Baker, G. Harman and J. Pintz, *The difference between consecutive primes, II*, Proceedings of the London Mathematical Society 83 (2001), 532–562, [DOI](https://doi.org/10.1112/plms/83.3.532), [full text](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf), p. 532, Theorem 1. Inspected statement and rendered first page. The input is the existence of a prime in \([x-x^{0.525},x]\) for all sufficiently large x; no numerical onset is imported.

[9] The classical von Staudt–Clausen theorem in its denominator form, checked in the [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Von_Staudt-Clausen_theorem). Only \(v_p(B_j)\ge-1\) and integrality at p when \(j<p-1\) are used, along with \(B_1=-1/2\), \(B_2=1/6\), and the vanishing of odd Bernoulli numbers beyond degree one. References [1]–[4] of the original manuscript continue to justify order theory, Minkowski and PNT.

**First gap and precise next lemma.** The immediately actionable target is now a pointwise character-sum statement with no Pell unit or class group in its formulation. For each sufficiently large n, show that at least one prime p in \(((n+2)/4,n/3]\) has

\[
B_{(p-1)/2,\ \chi_{\Delta_n}(\cdot/p)}\not\equiv0\bmod p
\tag{16.1}
\]

with the primitive character of conductor \(\Delta_n/p\). This would settle the entire tail by (13.8), since eventually \(p>H_n\). It is **not proved**. It requires control of generalized Bernoulli values for a highly structured moving quadratic character; a density result for all quadratic fields or all n is insufficient to exclude an isolated new index. A stronger alternative is to prove a uniform contradiction to (14.1) from the joint residues (14.3), or a failure of either budget (12.8) for every outstanding n. Another independent sufficient target is the factorial-specific depth upper bound described after (15.3). The new explicit sums and reconstruction do not establish any of these uniform contradictions.

**Coordination.** Rechecked the remote branch tip at entry (4b6892d3ce6e1eaaef3756f0fa1315e20c99004e), main and all live branch listings, and empty open PR/issue lists. Two newly observed branches, web-odd-kummer-rigidity and web-character-template-distance, reserve respectively the signed Galois group of the odd factorial polynomial and fixed Dirichlet-character templates for the prime-block assignment; their scope notes were read. Neither concerns the p-adic class number ratio of the quadratic factorial order. The previously inspected continued-fraction, odd power-free height and Wilson branches remain distinct. No new branch was created. The sole manuscript is extended; no shared index or claim registry is edited, no merge, force-push or deletion is performed.


---

## 17. Final continuation: canonical signed reconstruction and ramified dihedral extensions

**13 December 2026; GPT-6.2, identifier gpt-6.2-sol-web. AI mathematical deductions pending independent review.** Sections 0–16 are retained with their provenance. This is the final research handoff on the reserved topic. No Lean, research code, numerical experiments, searches for counterexamples or enumeration of factorial indices were performed. The results below are unconditional deductions; no use is made of abc, GRH, the December announcement, or any unreviewed project claim. The conjecture remains open and no new individual index or finite range is excluded.

The principal improvements are:

1. The sign in the p-adic class number formula can be fixed **coherently at every prime**, using the same positive cyclotomic unit. This preserves the complete factorial prime-power assignment, not just its squared residues.
2. For every n>=64, the dyadic L-value alone has **at most one** compatible bounded positive rational class-number-to-unit-index ratio and its dyadic sign. After that, one scaled digit at each odd prime suffices to reconstruct the two coprime consecutive factors of n!/4. This is an exact finite analytic criterion; no high-precision real L-value comparison is required.
3. At an odd ramified prime p>=5, the entire narrow ring-class tower of p-power conductor stabilizes at precisely the valuation of the fundamental unit coefficient. At a Brown point, the exact factorial valuations determine these stabilization depths up to the small global unit index. They also force explicitly constrained dihedral extensions, including a single compositum whose rotation group has superexponentially growing order in n.

The results are structural reductions, not a new practical square-testing procedure. In particular, the previous uniform Bernoulli nonvanishing target remains open.

## 18. Coherent signs of the analytic invariants (FOE.18)

Retain the notation of Section 11: F=n!, F=Ds^2, D>1 squarefree, K=Q(sqrt D), positive fundamental discriminant Delta=d_0^2 D, quadratic character chi=chi_Delta, c_K=|Pic^+(O_K)|, eta>1 the generator of totally positive units, h the factorial-order positive unit index, and V_p as in (12.4). Fix the positive real square roots throughout this section. When applying a p-adic embedding, map **all** the algebraic numbers in a formula by that same embedding.

The sign ambiguity in (12.3) was harmless for the earlier valuation and squared-residue tests. It is not harmless if independently chosen signs are to be interpreted as assignments of prime powers to the lower or upper normalized neighbor. The following fixes the normalization.

### 18.1. A single positive cyclotomic unit

Let zeta=exp(2 pi i/Delta), and define the real Gauss sum and the cyclotomic product

\[
\tau=\sum_{u\bmod\Delta}\chi(u)\zeta^u,\qquad
C=\prod_{\substack{1\le u<\Delta\\(u,\Delta)=1}}
(1-\zeta^{-u})^{-\chi(u)}.
\]

The character is primitive, nontrivial, real and even. Thus tau is real and tau^2=Delta. Here are the elementary Gauss-sum facts used. If k is a unit modulo Delta, substitution gives
\(\sum_u\chi(u)\zeta^{ku}=\chi(k)\tau\).
If k is not a unit, primitivity supplies a unit t congruent to one modulo Delta/gcd(k,Delta) on which chi is nontrivial. Otherwise chi would factor through that proper divisor of Delta, since reduction of units to a divisor of a modulus is surjective. Substitution by t proves that the sum is zero. Finite Fourier orthogonality now gives
\(\varphi(\Delta)|\tau|^2=\Delta\varphi(\Delta)\).
Evenness makes tau real. No choice of sign in the quadratic Gauss-sum evaluation needs to be imported.

The product C is a unit: each ratio \((1-\zeta^{-u})/(1-\zeta^{-1})\) for a unit u is an algebraic unit, by geometric sums both for it and for its inverse (take an inverse of u modulo Delta). The denominator factors cancel because the sum of chi over the units is zero. Conjugate terms pair to positive real factors, so C>0. For a cyclotomic automorphism indexed by t, permutation of the factors sends C to \(C^{\chi(t)}\). The same automorphism sends tau to \(\chi(t)\tau\). Consequently \(C\in\mathbb Q(\tau)=K\), and its norm is one.

For 0<R<1, the real logarithmic series for \(|1-R\zeta^u|\), followed by the Gauss-sum identities just proved, gives

\[
-\sum_u\chi(u)\log|1-R\zeta^u|
=\tau\sum_{k\ge1}\frac{\chi(k)R^k}{k}.
\]

Let R tend to one from below. On the finite sum all factors with nonzero character are nonzero at R=1. On the right Abel's limit is L(1,chi), since the Dirichlet series converges by bounded character partial sums. Therefore \(\log C=\tau L(1,\chi)\).

Put \(\varepsilon_0=\tau/\sqrt\Delta\in\{-1,1\}\) and \(U=C^{\varepsilon_0}\). The real narrow class number formula (14.5) implies

\[
\log U=\sqrt\Delta L(1,\chi)=c_K\log\eta>0,\qquad U=\eta^{c_K}.
\tag{18.1}
\]

In particular U is the same fixed positive norm-one unit for all primes. This proof also identifies the sign without assuming the positive Gauss-sum convention.

### 18.2. Sign-normalized p-adic formula

The closed cyclotomic logarithm formula in [6, Theorem 2.2, p. 218] gives, in any p-adic embedding,

\[
L_p(1,\chi)=\left(1-\frac{\chi(p)}p\right)\frac{\tau}{\Delta}\log_p C
=\left(1-\frac{\chi(p)}p\right)\frac{\log_p U}{\sqrt\Delta}.
\]

Hence the invariant in (12.4) satisfies the following **signed**, rather than squared, equality at every prime:

\[
\boxed{V_p=\frac{\log_p U}{\sqrt F}.}
\tag{18.2}
\]

The right side is in Q_p and independent of the embedding: conjugation sends U to U^{-1} and sqrt F to its negative, leaving the ratio unchanged. Thus the same real orientation is retained for all primes. Arbitrarily negating V_p at a prime is not permitted in the ensuing reconstruction.

Suppose now \(n\ge6\) is Brown with positive root m. By (5.1), \(\alpha=m+\sqrt F=\eta^h\). Define the sign \(\sigma_p\) as the actual root sign: \(m\equiv\sigma_p\pmod{p^{e_p}}\) for odd p, and \(m\equiv\sigma_2\pmod{2^{e_2-1}}\) at two. These signs are unique. Let \(a/b=c_K/h\) in positive reduced terms. Equation (12.1) and the coherent orientation give

\[
\boxed{bV_p\equiv\sigma_p a
\pmod{p^{r_p+v_p(a)}}},
\qquad
r_p=e_p-\mathbf1_{\{2,3\}}(p).
\tag{18.3}
\]

Indeed \(bV_p=a\log_p\alpha/\sqrt F\) holds exactly. In particular it is valid to divide by a after taking enough precision; division by a possibly nonunit rational must not be done at insufficient precision.

No new assumption is made on p being split, inert or ramified. The elementary logarithm calculation in Section 12.1 handles all three, including p=2 and p=3.

## 19. Single-prime uniqueness with an explicit onset (FOE.19)

The squared large-prime reconstruction of Section 14 required a product of primes exceeding a squared height bound. At a *single* prime we can compare the two possible signs directly, reducing the requisite modulus to a first power of the height bound. The dyadic factor of the factorial is particularly effective.

Define integer bounds using only the known factorial and its squarefree kernel:

\[
d=\lfloor\log_2 D\rfloor,\quad
L=\lfloor\log_2 F\rfloor+1,\quad
S=\lceil\sqrt D\rceil,\qquad
C^*=2S(d+2),\quad H^*=\left\lfloor\frac{L+4}{d}\right\rfloor.
\tag{19.1}
\]

Here d>=1, H^*>=1, and both C^*,H^* are obtainable by integer comparisons, without any real L-value, regulator or class number. These coarse bounds are deliberately chosen for an elementary explicit threshold.

At a Brown point \(a/b=c_K/h\) in lowest terms satisfies \(a\le C^*,b\le H^*\). In fact (7.2) gives
\(c_K\le2\sqrt D(1+\tfrac12\log D)\le C^*\).
By (5.2), \(c(D)\ge1/2\) gives
\(\eta\ge\sqrt{1+D/4}+\sqrt D/2>\sqrt D\).
Also \(\alpha=m+\sqrt F<3\sqrt F\), so
\(\log_2\alpha<L/2+2\).
Taking the ratio in (5.1) gives \(h<(L+4)/d\), and hence \(h\le H^*\).

**Theorem.** For every integer n>=64 with D>1,

\[
\boxed{2^{e_2-1}>2C^*H^*.}
\tag{19.2}
\]

Let r be the smallest positive integer with \(2^r>2C^*H^*\). There is **at most one triple**

\[
(a,b,\sigma_2),\qquad
1\le a\le C^*,\quad 1\le b\le H^*,\quad (a,b)=1,
\quad \sigma_2\in\{-1,1\},
\tag{19.3}
\]

such that \(bV_2-\sigma_2 a\in2^r\mathbb Z_2\). If n is Brown, this triple exists, is exactly the reduced ratio c_K/h and its actual dyadic sign.

**Proof of the explicit threshold.** Taking the squarefree kernel after removing the square \(\lfloor n/2\rfloor!^2\) gives

\[
D\le \frac{n!}{(\lfloor n/2\rfloor!)^2}\le n2^n.
\]

For even n the quotient is the central binomial coefficient; for odd n=2k+1 it is \((k+1)\binom{n}{k}\). Also S<=2 sqrt D, (d+2)/d<=3, and \(L+4\le2n^2\) for n>=4, since \(F\le n^n\) and \(\log_2 n\le n-1\). Hence

\[
C^*H^*\le6S(L+4)\le24n^{5/2}2^{n/2}.
\]

Legendre's digit-sum formula gives \(e_2=n-s_2(n)\) and \(s_2(n)\le\lfloor\log_2 n\rfloor+1\). Thus
\(2^{e_2-1}\ge2^n/(4n)\).
The desired strict inequality follows from \(2^{n/2}>192n^{7/2}\), valid at n=64 because \(2^{32}>192\cdot2^{21}\), and thereafter because the logarithmic derivative of their ratio is \((\log2)/2-7/(2n)>0\). This verifies the onset without a numerical search or PNT.

For uniqueness, suppose two triples satisfy the congruence. Multiplying each by the other's denominator and subtracting yields

\[
2^r\mid \sigma_{2,1}a_1b_2-\sigma_{2,2}a_2b_1.
\]

The absolute value is at most \(2C^*H^*<2^r\), so this integer vanishes. Positivity forces equality of the signs, and equality of the two reduced fractions forces both coordinates to agree. This reasoning does **not** require V_2 to be 2-integral, nor either denominator to be odd. At Brownness (18.3), r<=e_2-1, and the bounds prove existence. QED.

The same direct comparison works at any single prime p with \(p^{r_p}>2C^*H^*\). For each fixed p, Legendre's formula gives \(r_p=n/(p-1)+O_p(\log n)\); by (6.1) and (19.1),
\(\log(2C^*H^*)=\tfrac12(\log2)n+o(n)\).
Thus p=2,3,5 individually suffice eventually, because
\(\log p/(p-1)>\tfrac12\log2\).
These are independent reconstructions in the sense of using distinct completions, not statistically independent data. At a Brown point their recovered fractions agree. For fixed p>=7 this particular raw-precision inequality fails eventually, as the opposite coefficient comparison holds. This is not a prohibition on higher-precision or multi-prime reconstruction.

## 20. Complete signed analytic criterion with a factorial-scale precision budget (FOE.20–21)

### 20.1. The criterion

The following exact characterization supersedes the expensive real comparison of Section 14.2 **when the additional signed data at all factorial primes are used**. It does not claim that the earlier squared data alone suffice.

Assume n>=64, D>1. First require the unique candidate triple (19.3) with its dyadic congruence at the precision r. If none exists, exclude n. For each odd prime p<=n, require a sign \(\sigma_p\in\{-1,1\}\) with

\[
\frac{bV_p}{a}\equiv \sigma_p\pmod p.
\tag{20.1}
\]

This is a valuation assertion in Q_p; it in particular requires integrality and a unit residue. Such a sign, if it exists, is unique because p is odd. If no sign exists at any of the primes, exclude n. Retain the sign at 2 from the original candidate.

Put \(w_p=e_p-2\mathbf1_{\{2\}}(p)\), and define two positive integers from the signs:

\[
A=\prod_{\substack{p\le n\\\sigma_p=+1}}p^{w_p},
\qquad
B=\prod_{\substack{p\le n\\\sigma_p=-1}}p^{w_p}.
\tag{20.2}
\]

Their product is F/4 by construction. Then

\[
\boxed{
n!+1\text{ is a square}
\quad\Longleftrightarrow\quad
\text{the candidate and every sign exist, and } B-A=1.
}
\tag{20.3}
\]

**Proof.** If Brown, then (19.3) is the actual ratio and dyadic sign; (18.3) gives every odd sign, since \(r_p\ge1\). Each odd prime power of F belongs wholly to m-1 if the sign is +1 and to m+1 otherwise. At two, the chosen sign identifies the neighbor with the higher valuation e_2-1; the opposite neighbor has valuation 1. Dividing each by 2 assigns \(2^{e_2-2}\) exactly to the higher-valuation neighbor of the normalized pair. Thus \(A=(m-1)/2\), \(B=(m+1)/2\), and B-A=1.

Conversely, the signs in (20.2) imply AB=F/4 regardless of whether any Brown solution exists. If B-A=1, the positive integer m=A+B satisfies

\[
m^2=(B-A)^2+4AB=1+F.
\]

This proves sufficiency without computing or certifying the underlying fundamental unit or class number. QED.

There is also a CRT formulation: the signs specify \(m\equiv\sigma_p\bmod p^{e_p}\) at odd p and \(m\equiv\sigma_2\bmod2^{e_2-1}\). All are compatible and determine one residue modulo F/2. That residue has a positive representative \(1<m\le\sqrt{F+1}\) if and only if it supplies a Brown root. Indeed its square minus one is a positive multiple of F, and at that height must equal F; the dyadic square congruence follows directly from \(m=\sigma_2+2^{e_2-1}t\) with \(e_2\ge3\). The modulus F/2 exceeds the candidate height for F>=24. The ordered factor criterion (20.3) is preferable because it explicitly checks the missing gap one and the global orientation.

In particular, proving a uniform failure of the dyadic reconstruction, a missing odd sign, or a gap other than one would now settle the tail. Merely producing the signs or the rational fraction does not establish Brownness. A finite analytical test of this kind is still an equivalent characterization, not by itself a proof of failure.

### 20.2. Explicit finite p-adic approximations at all primes

The criterion needs only finite precision. Write \(\lambda_p=L_p(1,\chi)\) and \(q'_p\) as in Section 12.2. Directly from (12.4), the rational scaling factor defining V_p has p-valuation \(-q'_p\), whether or not n is Brown.

At the dyadic stage, precision \(N_2=r+q'_2\) for \(\lambda_2\) suffices: its induced error in \(bV_2\) is in \(2^r\mathbb Z_2\) for all positive integer denominators b. For the odd sign at a specified candidate, precision

\[
N_p=\max(1,\,1+q'_p+v_p(a)-v_p(b)),\qquad p\le n,\ p\ \text{odd},
\tag{20.4}
\]

suffices. Multiplication by b/a and by the rational scaling factor sends an error of this depth to p Z_p, so it determines both integrality and the required residue, even when the unscaled V_p is not integral. In particular no unknown p-adic valuation of the fundamental unit is needed to choose the precision.

For completeness, the general Fieker–Zhang expansion [6, Theorem 2.3] gives an explicit finite rational expression at each of these precisions. For any prime p and integer N>=1, let

\[
Q_p=\begin{cases}4&p=2,\\p&p\text{ odd},\end{cases}
\quad M=\operatorname{lcm}(\Delta,Q_p),\quad
k=\begin{cases}2&p=2,\\p-1&p\text{ odd},\end{cases}
\quad J=2(N+5).
\]

Set

\[
\begin{split}
Z_{p,N}=\sum_{\substack{1\le u<M\\(u,p)=1}}\chi(u)
\left[
-\frac{1}{Mk}\sum_{j=1}^{J}
\frac{(-1)^{j+1}(u^k-1)^j}{j}
+\sum_{j=1}^{J}
\frac{(-1)^j M^{j-1}B_j}{j u^j}
\right].
\end{split}
\tag{20.5}
\]

Then

\[
\boxed{L_p(1,\chi)-Z_{p,N}\in p^N\mathbb Z_p.}
\tag{20.6}
\]

To verify truncation, \(v_p(u^k-1)\ge1\) by Fermat for odd p and by odd-square congruences at p=2 (in fact >=3). Also \(v_p(M)\le3\) because Delta is fundamental, \(v_p(k)\le1\), and \(v_p(M)\ge1\). The logarithmic identity \(\log_p u=k^{-1}\log_p(u^k)\) is valid including p=2. For every integer j>=4, \(v_p(j)\le j/2\), from \(2^{j/2}\ge j\). Thus each logarithmic summand beyond J has valuation at least \(j/2-4>N\). The Bernoulli summands beyond J have valuation at least \(j-2-v_p(j)\ge j/2-2>N\), using von Staudt–Clausen as in Section 14.1. Both tails tend to zero p-adically; the finite outer sum cannot reduce the stated precision. At two the individual rational terms need not be integral, which is why the conclusion is expressed as a valuation on the *difference*. The auxiliary cutoff is intentionally conservative.

This provides a formulation of all tests (19.3), (20.1) using only specified finite rational sums of a known Dirichlet character and ordinary Bernoulli numbers. No series is truncated by a heuristic rule, and no actual factorial-index calculation is undertaken.

### 20.3. Aggregate precision

The total weighted required precision is substantially smaller than the previous real norm-separation bound, despite involving all factorial primes. For each candidate,

\[
\sum_{p\le n}N_p\log p
\le \log T_n+\vartheta(n)+\log C^*+r\log2
=\tfrac12\log F+O(n).
\tag{20.7}
\]

Indeed \(N_p\le1+q'_p+v_p(a)\) for odd p (here \(q'_p\ge0\)), the sum of the positive numerator valuations is at most log a, and \(\sum q'_p\log p=\log T_n-\mathbf1_{2\mid D}\log2\). Including the dyadic term \(r+q'_2\) yields the displayed upper bound after allowing the extra positive log 2 in vartheta(n). The exact identity \(\log T_n+\vartheta(n)=\tfrac12\log F+\tfrac12\log D\), the prime number theorem consequence (6.1), and (19.1) show \(\log C^*=O(n)\), \(r\log2\le\log(2C^*H^*)+\log2=O(n)\). All constants in the asymptotic bound are uniform over candidates.

Equation (20.7) measures only precision, not runtime, data storage, or number of terms in (20.5). The character conductor Delta can be exponentially large in n. This criterion is not a faster alternative to the direct integer square test. Its potential research value is that the data specify an exact signed factorization of the factorial rather than merely class-number growth.

## 21. A genus-theoretic refinement of the valuation and reconstruction budgets (FOE.22)

Let t be the number of distinct prime divisors of Delta. The elementary narrow genus lower bound

\[
2^{t-1}\mid c_K
\tag{21.1}
\]

can be proved here without any genus-field distribution theorem. For each ramified rational prime take its prime ideal in O_K. The square of that ideal is generated by the positive rational prime. Subset products therefore define a map from the elementary binary group of rank t to Pic^+(O_K). If a subset product with rational norm d_S (the squarefree product of its primes) is generated by a totally positive z, then \(z^2/d_S\) is a totally positive unit. Its class modulo squares of totally positive units is independent of the chosen generator. It gives a homomorphism on the kernel of the subset map, because multiplying two subset products removes their common ideal squares via positive rational generators.

This homomorphism is injective: a trivial image gives \(z^2/d_S=u^2\) for a totally positive unit u, hence z/u is a totally positive square root of d_S. For a nonempty subset d_S is squarefree and greater than one; such a square root cannot be totally positive in a real quadratic field (if it belongs to the field, its two real conjugates have opposite signs). Thus the only trivial image comes from the empty subset. The totally positive units modulo their squares have order two, so the original kernel has order at most two. Its image is an elementary 2-subgroup of order at least \(2^{t-1}\), proving (21.1). This is the usual elementary ramified-ideal part of genus theory; compare the related proof already on main in docs/research/2026-12-12-adjacent-determinants.md, Section 6.

Consequently, at any Brown point,

\[
v_2(L_2(1,\chi))\ge q'_2+t-1-\lfloor\log_2 H^*\rfloor,
\qquad
2^{\max(0,t-1-\lfloor\log_2 H^*\rfloor)}\mid a.
\tag{21.2}
\]

The valuation assertion is valid even if its right side is negative, and follows immediately from (12.6). The second uses the reduced numerator of c_K/h. This supplies a further exact test before reconstruction; it is not by itself a contradictory lower bound. One can restrict the numerator in (19.3) to multiples of this known power of two. The odd-prime excess product (12.8) can likewise spend at most \(C^*/2^{t-1}\) rather than C^* on its odd part, because (21.1) reserves that dyadic factor of c_K. This refinement does not supply a uniform failure of either budget.

## 22. Exact ramified conductor towers and the dihedral consequence (FOE.23–24)

This section returns to the original class-group question and describes the entire local tower, rather than only the large-prime third band. It requires no global Brown hypothesis until Section 22.3.

### 22.1. Stabilization at a ramified prime

Fix any real quadratic K=Q(sqrt D), D>1 squarefree, and its totally positive generator \(\eta=x+y\sqrt D\) with x,y integral or half-integral. Let \(p\ge5\) ramify in K and put \(r=v_p(y)\ge0\). For \(j\ge0\) define the order \(\mathcal O_j=\mathbb Z+p^j\mathcal O_K\), its narrow class group \(G_j\), and \(A_j=\ker(G_j\to\operatorname{Pic}^+(\mathcal O_K))\).

For j>=1 the local quotient \(U_{p^j}\) from (3.1) has order \(p^j\), by (13.2) since chi(p)=0, and is cyclic: Section 3.3 constructs a generator \(1+\sqrt D\) of exact order \(p^j\). At this ramified p, x is a p-unit by the norm-one equation. Section 3.1 proves that raising a unit with p-integral coordinates and unit constant term to the p-th power increases the coefficient valuation by exactly one, including the initial valuation zero. The least power of p that makes eta scalar modulo \(p^j\) is therefore \(p^{\max(0,j-r)}\). Since the local quotient is a p-group, this is its full scalar return order. The narrow exact sequence (2.1) now gives

\[
\boxed{A_j\cong C_{p^{\min(j,r)}},\qquad
|G_j|=c_K p^{\min(j,r)}.}
\tag{22.1}
\]

This includes j=0, the maximal order. The maps between successive orders induce surjections of their narrow class groups and of the kernels (equivalently by the local reductions and the common maximal-order target). Thus the class numbers grow by exactly p at each stage up to j=r and are constant at all subsequent stages; when r=0 there is no growth at all. This is a genuine stabilization of the groups under the natural surjections, not just of their orders.

In particular the eventual p-primary order in the class-number tower is exactly

\[
p^{v_p(c_K)+r}=p^{v_p(L_p(1,\chi))},
\tag{22.2}
\]

by (13.5), which was proved for every ramified p>=5. The earlier third-band result (13.6) is a special finite-depth case when no other prime contributes to the factorial conductor's p-part.

### 22.2. A dihedral extension with prescribed inertia and conductor

Suppose r>=1, still for a fixed real quadratic field and p>=5 ramified. Let \(\mathfrak p\) be the unique prime of O_K above p, so \(p\mathcal O_K=\mathfrak p^2\).

There is a totally real field \(L_p^*/K\), cyclic of degree \(p^{k_p}\), with

\[
\boxed{
r\le k_p\le r+v_p(c_K),\qquad
e_{\mathfrak p}(L_p^*/K)=p^r,\qquad
\mathfrak f(L_p^*/K)=\mathfrak p^{2r}.
}
\tag{22.3}
\]

Here \(\mathfrak f\) is the finite conductor ideal of the abelian extension; no other finite prime ramifies. Moreover \(L_p^*/\mathbb Q\) is Galois with dihedral group of order \(2p^{k_p}\).

**Proof.** By the order ray-class correspondence of [1, Theorems 1.2 and 1.3], impose both real places and take the finite modulus to be the unit ideal of \(\mathcal O_r\). Its class field \(H_r^+\) has Galois group \(G_r\), contains the maximal-order narrow Hilbert class field \(H_K^+\), and lies in the narrow ray class field of modulus \(p^r\mathcal O_K=\mathfrak p^{2r}\). Thus only \(\mathfrak p\) can ramify at a finite place. Under Artin reciprocity, the kernel of the map to the maximal-order class group is the subgroup fixing \(H_K^+\). It is exactly the inertia group at \(\mathfrak p\): the fixed field of inertia is unramified at every finite prime, hence is contained in the maximal abelian extension unramified at finite primes, \(H_K^+\); the reverse inclusion follows from unramifiedness of \(H_K^+\). The kernel is cyclic of order \(p^r\) by (22.1).

In a finite abelian p-group, any element of order \(p^r\) has a projection of order \(p^r\) onto one of its cyclic factors (take the maximum of its coordinate orders). Apply this to a generator of the inertia subgroup in the p-primary part of \(G_r\). Projection onto the chosen cyclic factor, after discarding the other primary components, gives a surjection \(G_r\to C_{p^{k_p}}\) which is injective on that inertia subgroup. The exponent k_p satisfies the stated inequalities by the order formula (22.1). Its fixed-field quotient gives \(L_p^*/K\) with the required inertia; it is totally real because real-place ramification has order at most two whereas the extension degree is odd.

The conductor upper bound was already supplied by the containing ray class field. For exactness, the element \(z=1+p^{r-1}\sqrt D\) is a local unit at \(\mathfrak p\), congruent to one modulo \(\mathfrak p^{2r-1}\) but not scalar modulo \(p^r\). Its coefficient has valuation r-1. Add a sufficiently large rational integer multiple of \(p^r\) to obtain a totally positive integral lift with the same local residue. Its principal maximal-order ideal is trivial in the narrow ray class group of modulus \(\mathfrak p^{2r-1}\). Its image in \(A_r=U_{p^r}/\langle\eta\rangle\) is nontrivial: eta is scalar modulo \(p^r\) by the depth definition, whereas z is not. The projection defining \(L_p^*\) is injective on \(A_r\), so that principal ray class has nontrivial image in the extension. Therefore the character quotient cannot factor through the smaller ray modulus. As the extension has odd degree the real places can be omitted, and its finite conductor is exactly \(\mathfrak p^{2r}\).

Finally the order and the full narrow modulus are invariant under the nontrivial automorphism of K/Q. By naturality of Artin reciprocity the class field is normal over Q and the automorphism acts on its class group by conjugation of ideals. This action is inversion: choose representatives coprime to the conductor, for which an ideal times its conjugate is generated by its positive rational norm (extend to the maximal order and contract back). Thus every subgroup defining a cyclic quotient is invariant. The field \(L_p^*\) is Galois over Q, and a lift of conjugation in its Galois group acts by inversion on the cyclic subgroup of odd order. The square of that lift is fixed by inversion, hence is the identity since the subgroup has odd order. The Galois group is the indicated dihedral semidirect product. QED.

One must not assume that the inertia subgroup splits as a direct factor of the ring class group. The construction chooses a cyclic quotient that is *injective* on inertia, and may require the larger exponent \(k_p>r\). In particular if \(p\nmid c_K\), one can take \(k_p=r\) and the extension is totally ramified at \(\mathfrak p\). The claim of total ramification without that premise would not follow.

### 22.3. One large dihedral field forced by a Brown point

Assume n>=6 is Brown and let

\[
\mathcal R=\prod_{\substack{p\ge5\\p\mid D}}p^{r_p^*},
\qquad r_p^*=v_p(y),
\qquad R_s=\prod_{\substack{p\ge5\\p\mid D}}p^{v_p(s)}.
\]

This r_p^* is a coefficient depth, distinct from the precision r_p of (18.3). By (15.1), for each such prime
\(r_p^*=v_p(s)-v_p(h)\); hence

\[
\boxed{\frac{R_s}{h}\le\mathcal R\le R_s.}
\tag{22.4}
\]

More exactly \(\mathcal R=R_s/\prod_{p\ge5,p\mid D}p^{v_p(h)}\). If \(\mathcal R>1\), form the compositum of the fields in (22.3) for the primes with positive depth \(r_p^*\). The degrees over K are powers of distinct odd primes. The fields are Galois over K and linearly disjoint jointly: inductively a new prime-power degree is coprime to the product of the preceding degrees. Their direct-product Galois group over K is cyclic, of order

\[
N=\prod_{\substack{p\ge5,p\mid D\\r_p^*>0}}p^{k_p},
\qquad
\boxed{\mathcal R\mid N,\qquad N/\mathcal R\mid c_K.}
\tag{22.5}
\]

Indeed (22.3) bounds each excess exponent by \(v_p(c_K)\). The compositum is normal over Q; conjugation acts by inversion on each cyclic factor, so its group over Q is dihedral of order 2N by the same odd-order argument. It is totally real. At each p in the product, inertia has order exactly \(p^{r_p^*}\), since all other component extensions are unramified at that prime and restriction of inertia to a component is surjective. Its finite conductor over K is exactly \(\mathcal R\mathcal O_K\): the class-field conductor of a compositum of abelian extensions is the least common multiple of the individual conductors, as follows from factoring the corresponding quotient maps through a common ray modulus. Thus the Galois obstruction has specified inertia and a controlled excess over the ramified-depth product.

From Section 15.1, \(\log R_s/n\to\infty\) on the factorial sequence, whereas at Brown points \(h=O(\log n)\) and \(\log c_K=O(n)\). Consequently, along any hypothetical unbounded sequence of Brown points,

\[
\log\mathcal R=\log R_s+O(\log\log n),\qquad
\log N=\log R_s+O(n),\qquad
\frac{\log N}{\log D}\longrightarrow\infty.
\tag{22.6}
\]

In particular \(\mathcal R>1\) eventually and the forced cyclic rotation degree exceeds every fixed power of D. At primes in the growing bands of Section 15.2 the individual forced inertia depths are also polynomially growing in n.

These extensions are not claimed to violate a known discriminant or class-field bound. Their conductor grows with the factorial, and a large class-field extension is consistent with the general structure of real quadratic ring class fields. The genuine additional restriction is the exact coupling of the field D_n, conductor prime depths, and size of the Brown unit. To use this as an exclusion, an independent bound on the existence or conductor depths of these particular dihedral extensions is still required.

The established connection of AAC-type questions with dihedral extensions appears in [7, Section 6] and its cited references. The higher-power tower and simultaneous compositum just proved use the order exact sequence and standard class-field correspondence directly, rather than assuming a conjectural p-rationality statement or relying on the proof of that paper's Theorem 6.4.

## 23. Final audit and research disposition

### 23.1. Scope of the completed investigation

The original reservation sought a cyclic subgroup of the narrow factorial-order class group and a pointwise obstruction independent of direct Pell-regulator calculation. The manuscript now contains:

- FOE.1–9: cyclic-subgroup construction, the exact finite annihilator divisibility, asymptotic height and index bounds, and the original open exponent target.
- FOE.10–17: exact p-adic L-value valuations, a third-band Bernoulli test, joint squared rational reconstruction, the preceding real separation bound, growing ramified coefficient depths, and an unrestricted-field depth construction showing the need for factorial specificity.
- FOE.18–24: coherent signs, an explicit single-prime reconstruction threshold, a complete signed finite analytic criterion, a uniform truncation and precision budget, narrow genus divisibility, and the exact ramified class-field tower and its dihedral consequence.

These are internal manuscript labels only. The shared claim database and indexes are untouched. The work is ready for integration review, but not represented as a completed proof of Brocard's conjecture.

### 23.2. Adversarial checks and qualifications

- The sign choices in the earlier valuation statements are harmless there. Squared residues alone lost the actual assignments; the additional signed theorem fixes orientation using one explicit cyclotomic unit and uses more primes. The claim in Section 14.2 about the additional real check refers to its particular squared criterion, not to all possible analytic tests.
- The dyadic reconstruction proof uses the strict inequality \(2^r>2C^*H^*\), not a comparison with the unsquared numerator alone. Both denominators can be even in the competing triples; the cross-multiplication proof is valid without dividing by either at 2.
- The onset 64 uses no observed factorial examples. It is a deliberately conservative integer comparison. The bounds (19.1) are not claimed optimal.
- The scaled odd sign requires enough digits to divide by a, including its p-part. In particular one unscaled digit of the L-value need not be enough at a highly ramified prime. The bound (20.7) counts precision, not the number of arithmetic operations.
- The sign-to-neighbor formula removes two dyadic valuation units from n!, and assigns the remaining block according to the actual root sign. Assigning \(2^{e_2}\) to one normalized neighbor would be incorrect.
- A candidate fraction that survives the congruences is not asserted to be the actual class-number ratio at a nonsolution. Sufficiency of (20.3) uses the exact gap one and AB=F/4, not a claim that the analytic approximations imply equality of real logarithms.
- In Section 14.1 the elementary bound \(5^{j-3}>j\) for j>=4 alone suffices for the omitted even Bernoulli terms; the weaker alternative estimate with exponent j-2 need not be invoked. The new all-prime truncation proof does not rely on that alternative.
- The p-primary stabilized ring class group need not itself be cyclic, even though its conductor kernel is. The dihedral quotient is chosen to inject inertia, with its degree explicitly allowed to contain an extra factor dividing the p-part of the maximal-order class number. The compositum uses pairwise coprime degrees, not an unsupported independence assumption.
- The generalized Bernoulli criterion (13.8) uses a primitive character of conductor Delta/p; it does not evaluate the imprimitive character obtained by treating the ramified factor as zero at p. The Euler factor remains in the nonramified class number formula. These conventions were rechecked against [6] and [7].
- The unrestricted-field example of Section 15.3 and the general tower theorem (22.1) prevent treating high ramified depth or large dihedral degree alone as an impossible property of all quadratic fields. No uniform restriction on the factorial field sequence has been proved.
- All new results have undergone a written self-audit; there is no independent referee or formal verification for this final continuation. Earlier independent AI-review descriptions refer to the first turn. No claim of priority in the mathematical literature is made.

### 23.3. References rechecked in this continuation

No new conjectural input has been imported.

- [6] Fieker–Zhang (2016), [publisher full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5AF6C8AA639096F737C10056CA814DB9/S1461157016000097a.pdf/an_application_of_the_padic_analytic_class_number_formula.pdf), rendered pp. 218–219, Theorems 2.1–2.3. Theorem 2.2 supplies the signed cyclotomic logarithm formula and Theorem 2.3 the all-prime expansion, with modulus divisible by 4 at two. The sign argument, truncation and reconstruction are derived above.
- [7] Fellini (2024), [arXiv:2410.20934v3, full HTML](https://arxiv.org/html/2410.20934v3), [PDF](https://arxiv.org/pdf/2410.20934), rendered pp. 8–9 and Sections 3 and 6. Rechecked the interpolation convention, Proposition 2.4, Corollary 2.5, Theorem 2.6, and the stated contextual connection to p-rationality/dihedral fields. No composite AACM conjecture or uniform nonvanishing is assumed.
- [1] Kopp–Lagarias, [arXiv:2212.09177v3](https://arxiv.org/pdf/2212.09177), rendered pp. 4–5, Theorems 1.2–1.3, and Theorem 7.5. These establish the order-class-field correspondence, compatibility with the maximal-order Artin map, and inclusions with both real places. The inertia identification, cyclic quotient argument, exact conductor and dihedral compositum are our deductions from the correspondence and standard ray-class conductor definitions.
- The real quadratic narrow class number identity is the same classical formula as in (14.5); the Gauss-sum sign convention and real cyclotomic product identity used to compare it with [6] are justified directly in Section 18.

### 23.4. First unresolved step and the most useful next lemma

The earlier uniform Bernoulli nonvanishing problem (16.1) remains the cleanest pointwise sufficient target. It is not established even asymptotically in this manuscript. In particular a result for almost all indices or a heuristic independence model cannot exclude a single additional index.

A sharper reformulation of the signed route is the following *open* deterministic obstruction: for every sufficiently large n, either there is no bounded triple (19.3) satisfying its dyadic congruence, or at least one scaled odd-prime residue (20.1) is not a sign, or the signed factor products (20.2) differ by something other than one. By (20.3) this is equivalent to eventual non-Brownness. The next genuinely new lemma must prove some part of that obstruction for an independently specified family, not merely recast the condition. In the field-theoretic route, an independent uniform upper bound on ramified conductor depths for the factorial fields that conflicts with (15.1) or (22.3) would likewise be substantive progress.

To turn any eventual theorem into the full classification, the proof must supply an effective onset overlapping a rigorously justified initial classification; this manuscript supplies neither the needed uniform exclusion nor its effective onset. The finite reconstruction threshold 64 is a uniqueness threshold, not a nonsolution threshold.

**Disposition:** finalize this branch as a collection of unconditional, review-pending structural deductions and exact certificates with explicit limitations. Do not mark the Brocard conjecture proved, and do not promote any label to formalized or independently reviewed on the basis of this final self-audit.

### 23.5. Coordination

At entry rechecked main at 5cd33a380926705e083a3addbebe7515b05ac389 and this branch at 1a9c8f13d3fce612628d99e8656502a496e67646, all remote branch listings, and empty open PR and issue lists. Re-read the changed live scope notes (continued-fraction periods, Wilson-row rank, fixed residue-class templates); their work remains distinct from coherent p-adic signs and ramified quadratic ring-class towers. The odd factorial-polynomial Kummer manuscript studies different degree-n fields and binary modules, not the real quadratic conductor towers here. No overlap requiring a reservation change was identified. Rechecked remote branches and PRs before committing; the same base and own prior tip were returned, with no additional branch. No new branch, merge, force-push, deletion or edits to main or any other manuscript. The referenced local workspace guidance files remained unavailable. The final commit is restricted to this manuscript and is intended for integrator review.
