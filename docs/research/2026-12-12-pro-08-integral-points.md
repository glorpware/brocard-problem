# PRO-08 — Fixed curves and the arithmetic that cannot be fixed

## 1. Main result and status

**The Brocard–Ramanujan classification is not proved in this manuscript.** No additional solution is found. The main unconditional result is a quantified obstruction to several specific fixed-object arguments. A single fixed Fermat curve does carry distinct lifts of all hypothetical Brown solutions, but the fields of definition necessarily acquire ramification at new primes. Keeping the ground field fixed instead forces the canonical descent parameters to change. These assertions are proved below, rather than inferred from the absence of an applicable theorem.

All statements newly assembled here are **AI candidate deductions pending independent mathematical review**. Independent AI checks are reported in Section 12; they are not human review or formal verification. No priority claim is made. Published theorems and pre-existing repository claims are identified separately.

### PRO-08-L1 — Quantified obstruction for the canonical power descent

Let $n,m$ be positive integers with $n\ge4$ and $n!+1=m^2$. Call such an $n$ a Brown index. Put

\[
F=n!,\qquad N=F/4,\qquad a=(m-1)/2,\qquad u=\frac a{a+1}.
\]

For an integer $r\ge2$, define

\[
\operatorname{fr}_r(b)=\prod_p p^{v_p(b)\bmod r},\qquad
e_p=v_p(N),\qquad R_r(n)=\operatorname{fr}_r(N),
\]

where residues lie in $\{0,\ldots,r-1\}$. Write uniquely

\[
a=A x^r,\qquad a+1=B y^r,
\]

with $A,B$ positive $r$-th-power-free integers and $x,y$ positive integers. Then:

1. **The descent parameters have a forced growing product.** One has
   \[
   AB=R_r(n),\qquad
   \prod_{n/2<p\le n}p\mid AB,\qquad
   n<2P^+(AB),
   \tag{1.1}
   \]
   where $P^+(b)$ is the largest prime divisor. In particular $AB>1$. For each fixed $r$,
   \[
   \log(AB)=n\log r+o(n).
   \tag{1.2}
   \]
   Thus any fixed finite list of canonical coefficient pairs gives an explicit finite interval to check. The pairs are parameters for **marked diagonal covers**, not an assertion about all abstract curve isomorphism classes.

2. **The same fixed geometric curve is available, with necessarily varying arithmetic.** The point
   \[
   P_n=[\sqrt[r]{a}:1:\sqrt[r]{a+1}]
   \in C_r:\ X^r+Y^r=Z^r
   \tag{1.3}
   \]
   is defined over
   \[
   K_n=\mathbf Q(\sqrt[r]{a},\sqrt[r]{a+1}),\qquad [K_n:\mathbf Q]\le r^2.
   \]
   Throughout, choose positive real radicals and set $\sqrt[r]{u}=\sqrt[r]{a}/\sqrt[r]{a+1}$, so the field $L_n$ below is a subfield of $K_n$. The map $C_r\to\mathbf P^1$, $[X:Y:Z]\mapsto X^r/Z^r$, sends $P_n$ to $u$. Distinct Brown indices give distinct $u$, hence distinct lifted points, regardless of the choices of roots.

3. **A degree-$r$ subfield already has forced discriminant.** Let
   \[
   L_n=\mathbf Q(\sqrt[r]{u}),\qquad
   J_r(n)=\prod_{p\le n}p^{\,r-\gcd(r,e_p)}.
   \]
   Then
   \[
   [L_n:\mathbf Q]=r,\qquad
   J_r(n)\mid |D_{L_n}|,
   \tag{1.4}
   \]
   with $D_L$ the field discriminant. Every number field $K$ containing an $r$-th root of $u$ satisfies
   \[
   \log\operatorname{rd}(K)
   \ge \sum_{p\le n}\left(1-\frac{\gcd(r,e_p)}r\right)\log p
   \ge\left(1-\frac1r\right)
        \bigl(\vartheta(n)-\vartheta(n/2)\bigr),
   \tag{1.5}
   \]
   where $\operatorname{rd}(K)=|D_K|^{1/[K:\mathbf Q]}$ and $\vartheta(t)=\sum_{p\le t}\log p$. In particular,
   \[
   \log|D_{L_n}|\ge (r-1)\bigl(\vartheta(n)-\vartheta(n/2)\bigr)
   =\left(\frac{r-1}{2}+o(1)\right)n.
   \tag{1.6}
   \]

4. **The leading discriminant growth is determined exactly.** For $p\nmid r$,
   \[
   v_p(D_{L_n})=r-\gcd(r,e_p).
   \]
   The contribution of primes dividing $r$ differs from that in $J_r(n)$ by an explicitly bounded amount depending only on $r$. Consequently, for each fixed $r$ and along any unbounded sequence of Brown indices,
   \[
   \frac{\log|D_{L_n}|}{n}\longrightarrow\kappa_r,\qquad
   \frac{\log\operatorname{rd}(K_n)}{n}\longrightarrow\frac{\kappa_r}{r},
   \qquad
   \kappa_r=\sum_{j\ge1}\frac{r-\gcd(r,j)}{j(j+1)}>0.
   \]
   In particular $\kappa_2=\log2$ and $\kappa_4=\frac52\log2+\frac\pi4$. The formulas do not depend on which neighbor receives each prime block.

The elementary proof of (1.1), the asymptotic proof of (1.2), and the local-field proofs of parts 3–4 appear in Sections 3–4. None assumes abc, GRH, a rank conjecture, an announced theorem, or the existence of infinitely many Brown indices. Statements involving an unbounded sequence mean implications along any such hypothetical sequence.

**What this changes for Brocard.** Faltings cannot be applied to (1.3) by silently replacing “bounded degree” with “one fixed number field.” The fields in (1.3) cannot lie in a fixed finite collection along an infinite Brown sequence. Likewise, the descent $By^r-Ax^r=1$ does not reduce to finitely many fixed equations: (1.1) excludes that possibility unless the indices are already bounded. The prime set has been transferred into arithmetic invariants, not removed.

There is also an effective special-case classification, proved in Section 8:

\[
\boxed{\min\{\omega(a),\omega(a+1)\}\le2
\quad\Longleftrightarrow\quad n\in\{4,5,7\}}
\quad\text{at a Brown solution with }n\ge4.
\tag{1.7}
\]

Here $\omega$ counts distinct prime divisors. A proof gives the exact cutoff $n<48$, followed by two independent exact finite checks. Thus every additional Brown solution must have at least three distinct prime divisors in **each** normalized neighbor. This is a classification of a restricted subfamily, not finiteness of all Brown indices.

## 2. Arithmetic on the fixed punctured line

### 2.1 Exact local divisors

For $n\ge4$, $m$ is odd, and

\[
a(a+1)=N,\qquad \gcd(a,a+1)=1.
\tag{2.1}
\]

Let $S_n=\{p\text{ prime}:p\le n\}$. At every $p\in S_n$,

\[
e_p=\sum_{j\ge1}\left\lfloor\frac n{p^j}\right\rfloor
      -2\mathbf1_{p=2}>0.
\tag{2.2}
\]

The positivity at $2$ uses $v_2(n!)\ge3$. Define the disjoint sets

\[
S_- =\{p:p\mid a\},\qquad S_+=\{p:p\mid a+1\};
\qquad S_-\sqcup S_+=S_n.
\]

Using the standard integer-valued valuation $v_p(p)=1$, the finite divisors of the two rational functions evaluated at the point are

\[
\operatorname{div}_{\mathrm{fin}}(u)
 =\sum_{p\in S_-}e_p[p]-\sum_{p\in S_+}e_p[p],
\qquad
\operatorname{div}_{\mathrm{fin}}(1-u)
 =-\sum_{p\in S_+}e_p[p].
\tag{2.3}
\]

In particular,

| Prime location | $v_p(u)$ | $v_p(1-u)$ | Boundary met by the section |
|---|---:|---:|---|
| $p\mid a$ | $e_p$ | $0$ | $0$, with multiplicity $e_p$ |
| $p\mid a+1$ | $-e_p$ | $-e_p$ | $\infty$, with multiplicity $e_p$ |
| $p>n$ | $0$ | $0$ | none |

The section never meets $1$ at a finite prime: $1-u=1/(a+1)$ has no numerator prime. This is a strong feature of the chosen coordinate, but it does not make the other two boundary divisors disappear.

For $U=\mathbf P^1\setminus\{0,1,\infty\}$, the point is integral over $\mathbf Z[S_n^{-1}]$. Its **minimal** prime set of integrality is exactly $S_n$. The whole exponent $e_p$ goes to one side because of (2.1). This block allocation is the same arithmetic already recorded in repository claim A3.1; the formulas here reconstruct it directly.

### 2.2 Height and the real place

With logarithmic Weil height $h(c/d)=\log\max(|c|,|d|)$ for coprime integers $c,d$,

\[
h(u)=h(1-u)=\log(a+1)
=\log\frac{\sqrt{n!+1}+1}{2}
=\frac12\log(n!)-\log2+O((n!)^{-1/2}).
\tag{2.4}
\]

At the real place,

\[
0<u<1,\qquad -\log|1-u|=h(u).
\tag{2.5}
\]

Thus the large real proximity to the missing point $1$ balances the finite denominators supported at the other boundary. By Stirling's formula and the prime number theorem,

\[
h(u)=\tfrac12n\log n-\tfrac12n+O(\log n),
\qquad \log\operatorname{rad}(N)=\vartheta(n)\sim n.
\tag{2.6}
\]

The height is much larger than the logarithmic radical. Turning that comparison into a universal upper bound on height is precisely the missing arithmetic step; it is not supplied by the existence of the fixed curve $U$.

### 2.3 The three mandatory controls

| $n$ | $m$ | $a$ | $N=a(a+1)$ | $u$ | $1-u$ | $h(u)$ |
|---:|---:|---:|---:|---|---|---|
| 4 | 5 | 2 | $6=2\cdot3$ | $2/3$ | $1/3$ | $\log3$ |
| 5 | 11 | 5 | $30=2\cdot3\cdot5$ | $5/6$ | $1/6$ | $\log6$ |
| 7 | 71 | 35 | $1260=2^2 3^2 5\cdot7$ | $35/36$ | $1/36$ | $\log36$ |

For $n=7$, the valuations of $(u,1-u)$ at $2,3,5,7$ are respectively $(-2,-2),(-2,-2),(1,0),(1,0)$. For $n=4$ they are $(1,0),(-1,-1)$; for $n=5$, $(-1,-1),(-1,-1),(1,0)$. Section 11 reproduces all entries with exact rational arithmetic.

### 2.4 An invalid fixed-$S$ proof and its exact failure

The following argument is invalid: “All Brown points lie on $U$. The $S$-unit theorem makes its integral points finite. Therefore there are finitely many Brown indices.” The theorem fixes $S$ **before** choosing the points. Here the appropriate set is $S_n$, which is unbounded if the index set is unbounded.

Indeed, for every integer $a\ge1$, not necessarily arising from a factorial,

\[
\left(\frac a{a+1},\frac1{a+1}\right)
\]

is a unit-equation solution over the prime set dividing $a(a+1)$. These infinitely many points have the same one-side block-allocation pattern and the same vanishing of the finite intersection with $1$. For example $a=8$ gives $u=8/9$, but $4a(a+1)=288$ lies strictly between $5!=120$ and $6!=720$. Thus those features alone do not characterize Brown points.

Fixing a finite set $T$ does repair the quantifiers: any Brown point integral outside $T$ has $S_n\subseteq T$. Bertrand's postulate then gives an explicit upper bound on $n$, as in (1.1). It does not repair the original unrestricted problem.

## 3. Descent parameters: growth, effective bounds, and distinctness

### 3.1 Proof of (1.1)

Coprimality in (2.1) means that reducing exponents modulo $r$ commutes with the product:

\[
A B=\operatorname{fr}_r(a)\operatorname{fr}_r(a+1)
   =\operatorname{fr}_r(N).
\]

If $n/2<p\le n$, then $p\ge3$, $p^2>n$, and $v_p(N)=1$. The exponent of $p$ in $AB$ is therefore one for **every** $r\ge2$. Bertrand's postulate ensures such a prime for every $n\ge4$; at odd $n=2k+1$, a prime strictly between $k$ and $2k$ is also larger than $n/2$, and the small cases pose no exception. Consequently

\[
P^+(AB)>n/2.
\]

If a specified finite list of pairs is $\mathcal T$, let

\[
M=\max\bigl(\{2\}\cup\{P^+(AB):(A,B)\in\mathcal T,\ AB>1\}\bigr).
\]

Every Brown solution assigned to that list satisfies $4\le n<2M$. This is an effective restriction: enumerate that finite interval and test $n!+1$ by exact arithmetic. Neither Faltings nor an ineffective finiteness theorem is needed for this subfamily.

### 3.2 Proof of the asymptotic (1.2)

This estimate is already repository claim **E1.8**, with a written proof and recorded AI reviews. The corresponding published result is Jakimczuk (2017), Theorem 2.1; Broughan (2002), Theorem 1, treats $r=2$ with the stronger error $O(\sqrt n)$. References [J17] and [B02] were opened. The proof is reconstructed to make the dependence on fixed $r$ explicit.

First use $n!$ in place of $N$. For any fixed $J$, once $n>(J+1)^2$, the primes in

\[
\frac n{j+1}<p\le\frac nj,\qquad 1\le j\le J,
\]

have $v_p(n!)=j$. Their logarithmic mass is

\[
\vartheta(n/j)-\vartheta(n/(j+1))
=\frac n{j(j+1)}+o(n).
\]

The primes below $n/(J+1)$ contribute between zero and $(r-1)\vartheta(n/(J+1))$ to the logarithm of the residual part. Divide by $n$, first let $n\to\infty$, and only then let $J\to\infty$. It follows that

\[
\lim_{n\to\infty}\frac{\log\operatorname{fr}_r(n!)}n
=\sum_{j\ge1}\frac{j\bmod r}{j(j+1)}.
\]

If $s_j=j\bmod r$, summation by parts gives, for every $J\ge1$,

\[
\sum_{j=1}^J\frac{s_j}{j(j+1)}
=H_J-H_{\lfloor J/r\rfloor}-\frac{s_J}{J+1}
\longrightarrow\log r.
\tag{3.1}
\]

Dividing $n!$ by $4$ changes just the exponent at $2$; the logarithms of the two residual parts differ by at most $(r-1)\log2$. This proves (1.2). The error term is for each fixed $r$; no uniformity in an unbounded exponent is asserted.

Combining (1.2) with (2.4) yields, along any unbounded Brown sequence,

\[
\frac{\log(a+1)}{\log(AB)}\sim\frac{\log n}{2\log r}\longrightarrow\infty.
\tag{3.2}
\]

This ratio quantifies the height estimate that a uniform theorem would have to control.

### PRO-08-L2 — Near-injectivity of the residual parameter

Fix $r\ge2$. Each value of $R_r(n)$, for integers $n\ge4$, occurs at most twice. If $R_r(n)=R_r(k)$ with $n>k\ge4$, then necessarily

\[
n=k+1\quad\text{and}\quad n\text{ is an }r\text{-th power}.
\tag{3.3}
\]

For **even** $r\ge2$, $R_r(n)$ is injective on the set of Brown indices $n\ge4$.

**Proof.** Equality of residual parts makes every prime exponent in $n!/k!$ divisible by $r$; this integer quotient is an $r$-th power. If $n-k\ge2$, this contradicts the Erdős–Selfridge theorem [ES75, Theorem 1, p. 292] that a product of two or more consecutive positive integers is not a nontrivial perfect power. Thus $n=k+1=t^r$. Three indices with the same residual value would have extreme indices separated by at least two, so the multiplicity is at most two.

If $r$ is even, write $n=q^2$. Were $n-1$ also Brown, say $M^2=(n-1)!+1$, then $M\ge q$, because $(n-1)!\ge n-1$. But

\[
(qM-1)^2<n!+1=(qM)^2-q^2+1<(qM)^2,
\]

where the left difference is $2qM-q^2>0$. This excludes a square at $n$, proving injectivity. □

This strengthens the distinctness audit for the quartic descent $r=4$: hypothetical different Brown indices cannot even have the same product $AB$. It does not bound the number of possible products. No monotonicity of $R_r(n)$ is claimed; for example $R_2(9)=70$ and $R_2(10)=7$.

### 3.3 The varying curves over the rationals and their fixed geometric form

The rational descent point lies on

\[
C_{A,B}:\quad B Y^r-A X^r=Z^r,
\qquad [X:Y:Z]=[x:y:1].
\tag{3.4}
\]

The map to $U$ is $u=A X^r/(B Y^r)$, with $1-u=Z^r/(B Y^r)$. Over an algebraic closure, (3.4) is a Fermat curve. Its geometric genus and map degree are

\[
g_r=\frac{(r-1)(r-2)}2,\qquad \deg(C_{A,B}\to\mathbf P^1)=r^2.
\]

The geometric ramification index at each of $0,1,\infty$ is $r$. The displayed plane model has smooth reduction away from primes dividing $rAB$: its three partial derivatives cannot vanish simultaneously at a projective point at such a prime. This is an upper set of possible bad primes for this model, not an assertion that every divisor of $rAB$ is intrinsically bad for every isomorphic curve.

For $r=2$, the curve has genus zero and some fixed coefficient pairs have infinitely many integral points. For $r=3$, it has genus one: rational points need not be finite, while the affine integral-point problem has different hypotheses. For $r\ge4$, Faltings and Darmon–Granville apply to a **fixed** coefficient pair. In particular Darmon–Granville [DG95, Theorem 2, p. 515] treats fixed coefficients and a fixed signature with reciprocal sum less than one. The signature $(r,r,r)$ meets that condition when $r\ge4$. It supplies no finiteness of the pairs $(A,B)$ in (3.4).

The fixed-data distinction is visible in the proof of [DG95, §3, pp. 526–527]: the coefficient primes enter the set outside which specialized covering fields are unramified; that fixed set and bounded degree allow finitely many fields. Equations (1.1) and (1.5) show exactly why the same step fails here.

## 4. A fixed Fermat curve, with forced field discriminants

### 4.1 Proof of (1.4)–(1.6)

Let $K$ contain $\alpha$ with $\alpha^r=u$. For a finite prime $v\mid p$, use the normalized valuation $v_v$ taking integer values, and write $e_v=e(v/p)$, $f_v=f(v/p)$. Equation (2.3) gives

\[
r v_v(\alpha)=e_v v_p(u)=\pm e_v e_p.
\]

Hence

\[
q_p:=\frac r{\gcd(r,e_p)}\mid e_v
\quad\text{for every }v\mid p.
\tag{4.1}
\]

This holds independently of the allocation of the prime block. In particular, at each prime in $(n/2,n]$, $r\mid e_v$.

At one such prime, either $X^r-u$, or $X^r-u^{-1}$, is Eisenstein over $\mathbf Q_p$. Its constant term has valuation one and its leading coefficient is a unit. Thus $\mathbf Q(\alpha)$ has degree exactly $r$; the same reasoning shows it is totally ramified at every terminal prime. This also proves that the choice of a particular complex root causes no exception.

Let $d_v$ be the local different exponent. The standard local-field inequality $d_v\ge e_v-1$, valid also at wild primes, is [St26, Theorem 4.13 and Corollary 7.2]. If $d=[K:\mathbf Q]$, then

\[
\begin{aligned}
v_p(D_K)
 &=\sum_{v\mid p}f_v d_v\\
 &\ge\sum_{v\mid p}f_v(e_v-1)
 =d-\sum_{v\mid p}f_v
 \ge d\left(1-\frac1{q_p}\right),
\end{aligned}
\tag{4.2}
\]

because $\sum e_v f_v=d$ and $e_v\ge q_p$. Summing (4.2) with weights $\log p$ proves (1.5). For $K=L_n$, $d=r$, the lower bound is the integer $r-\gcd(r,e_p)$, proving the divisibility (1.4). The terminal-prime contribution proves (1.6). No primes dividing $r$ have to be discarded for these lower bounds. □

The prime number theorem in (1.6) provides an asymptotic rate, not a numerical onset. The effective statement for a prescribed field needs no asymptotic theorem: if all its ramified rational primes are at most $M\ge2$, then a lift forces $n<2M$. Indeed, otherwise a terminal prime exceeds $M$ and must ramify by (4.1).

For $r=2$, $u=N/(a+1)^2$, so

\[
L_n=\mathbf Q(\sqrt N)=\mathbf Q(\sqrt{n!}).
\]

Its squarefree defining parameter is $R_2(n)$. For the three known points the fields are $\mathbf Q(\sqrt6)$, $\mathbf Q(\sqrt{30})$, and $\mathbf Q(\sqrt{35})$, with discriminants $24,120,140$, respectively. These follow from the usual quadratic integral bases; they are illustrative exact values, not a number-field census.

### 4.2 A sharper, allocation-independent discriminant estimate

For the specific field $L_n=\mathbf Q(\sqrt[r]{u})$, the lower bound is exact away from the primes dividing $r$:

\[
v_p(D_{L_n})=r-\gcd(r,e_p)\qquad(p\nmid r),
\tag{4.4}
\]

where $e_p=0$ when $p>n$. Moreover,

\[
0\le \log|D_{L_n}|-\log J_r(n)
\le r\sum_{p\mid r}\bigl(1+\lfloor\log_p r\rfloor\bigr)\log p.
\tag{4.5}
\]

**Proof.** Work at $p\nmid r$ over the maximal unramified extension of $\mathbf Q_p$. Every unit has an $r$-th root there: choose a root in the algebraic closure of the finite residue field and apply Hensel's lemma, whose derivative is a unit. The $r$-th roots of unity are there too. If $k=v_p(u)=\pm e_p$, adjoining an $r$-th root of $u$ therefore amounts to adjoining an $r$-th root of $p^k$. Bezout's identity, after dividing $r,k$ by their gcd, shows its ramification index is exactly $q_p=r/\gcd(r,e_p)$. The same holds for every completion of the possibly non-Galois field $L_n$. Tame ramification makes the different exponent $q_p-1$; summing local degrees proves (4.4).

At $p\mid r$, [St26, Theorem 4.13] also gives

\[
d_v\le e_v-1+e_v v_p(e_v).
\]

As $e_v\le r$, the total discriminant exponent is at most $r(1+\lfloor\log_p r\rfloor)$. Combining this with (1.4) proves (4.5). In particular the quotient $|D_{L_n}|/J_r(n)$ is an integer supported on the primes dividing $r$, with bounded exponents depending only on $r$. □

The identical tame argument works for $K_n=\mathbf Q(\sqrt[r]{a},\sqrt[r]{a+1})$: at a prime dividing one neighbor, the root of the other is a root of a unit and adds no ramification over the maximal unramified extension. The degree bound $r^2$ bounds the wild contribution. Consequently

\[
\log\operatorname{rd}(K_n)
=\frac1r\log J_r(n)+O_r(1).
\tag{4.6}
\]

The weighted prime-band proof in Section 3.2 now yields

\[
\frac{\log|D_{L_n}|}{n}\longrightarrow\kappa_r,
\qquad
\frac{\log\operatorname{rd}(K_n)}n\longrightarrow\frac{\kappa_r}{r},
\qquad
\kappa_r=\sum_{j\ge1}\frac{r-\gcd(r,j)}{j(j+1)}>0.
\tag{4.7}
\]

As with (1.2), the limit refers to any unbounded sequence of Brown indices and holds for each fixed $r$; the deterministic expression $\log J_r(n)/n\to\kappa_r$ itself holds over all integers $n\ge4$. The coefficients are bounded and periodic, so the same tail estimate applies. For example $\kappa_2=\log2$, and

\[
\kappa_4=3\sum_{j\text{ odd}}\frac1{j(j+1)}
       +2\sum_{j\equiv2\ (4)}\frac1{j(j+1)}
       =\frac52\log2+\frac\pi4.
\]

The last equality follows from the alternating harmonic and arctangent series. No numerical threshold is inferred from it. The normalized projective height of (1.3) is exactly $h(P_n)=\log(a+1)/r$, since its coordinates are algebraic integers and all conjugates have the same absolute magnitudes. Thus the fixed Fermat curve receives points with height of order $n\log n$, while their normalized field discriminants have logarithm of order $n$.

### 4.3 Why bounded degree does not repair Faltings

The curve $C_r$ in (1.3) is fixed over $\mathbf Q$, is smooth in characteristic zero, and has good reduction away from primes dividing $r$ in its standard plane model. For $r\ge4$ its genus is at least three. These are favorable geometric facts. The points, however, lie over different number fields of degree at most $r^2$, and (1.5) forces unbounded root discriminants along an unbounded Brown sequence.

Faltings says that $C_r(K)$ is finite for **each fixed number field** $K$. It does not say that the union over all fields of degree at most $r^2$ is finite. There is a direct negative control: every integer $b\ge1$ supplies

\[
[\sqrt[r]{b}:1:\sqrt[r]{b+1}]
\]

on the same curve, in degree at most $r^2$, and these points have distinct images $b/(b+1)$.

There are even infinitely many points of degree at most $r-1$. In the affine chart $Z=1$, draw lines $Y=1+tX$ through $[0:1:1]$, with $t\in\mathbf Q\setminus\{0\}$. Substitution gives

\[
\frac{X^r+(1+tX)^r-1}{X}=0.
\tag{4.8}
\]

Apart from finitely many slopes, this polynomial has degree $r-1$ and nonzero constant term $rt$. Any root supplies a non-base point of degree at most $r-1$. Distinct slopes give distinct points. This explicit construction prevents a bounded-degree finiteness theorem from being used at the degree supplied by (1.3).

### 4.4 What is and is not proved about twists

The canonical classes $[a]$, $[a+1]$ in $\mathbf Q^\times/(\mathbf Q^\times)^r$ have representatives $A,B$. Their product contains every terminal prime. These **marked Kummer descent data** cannot lie in a finite list along an infinite Brown sequence. At even $r$, (3.3) makes the product injective on Brown indices.

Unbounded coefficients alone would not prove infinitely many abstract isomorphism classes: all conics with a rational point are rational, and genus-one or higher-genus equations may admit non-obvious changes of variables. The intrinsic ramification statement (1.5) avoids that ambiguity for the explicit fixed-cover lifting construction. Nothing here rules out a different, as yet undiscovered geometric encoding with better arithmetic properties.

## 5. Covers, orbifolds, and the precise scope of the obstruction

### PRO-08-L3 — Fixed boundary multiplicities cannot absorb terminal primes

Fix a finite set $T$ of rational primes. Suppose a proposed condition on $u\in U(\mathbf Q)$ requires that, outside $T$, every positive intersection multiplicity with **both** $0$ and $\infty$ be at least two. This includes a requirement that each such multiplicity be divisible by a specified integer at least two. Then every Brown point satisfying the condition has

\[
n<2\max(T\cup\{2\}).
\tag{5.1}
\]

**Proof.** A terminal prime $n/2<p\le n$ outside $T$ meets exactly one of these two boundaries with multiplicity one, by (2.3). If $n\ge2\max(T\cup\{2\})$, Bertrand supplies such a prime. □

For an orbifold on $\mathbf P^1$ supported at $0,1,\infty$, specify weights $w_b\in\{1,2,\ldots,\infty\}$, with $1/\infty=0$. Its orbifold canonical degree is

\[
-2+\sum_b(1-1/w_b)=1-\sum_b1/w_b.
\]

A positive degree requires every weight to exceed one. Even the weak arithmetic rule “zero intersection or intersection at least the weight” therefore fails for Brown points at the terminal primes outside fixed $T$. The stronger divisibility rule also fails. For an infinite weight, the rule means no positive intersection at all. Thus a fixed hyperbolic orbifold with this standard three-point boundary cannot contain an unbounded Brown sequence as points satisfying those fixed-$T$ rules. Changing $T$, changing the boundary, or changing the notion of an admissible point changes the assertion.

### 5.1 A Galois-cover version

Fix a geometrically connected finite Galois cover $f:C\to\mathbf P^1$, defined together with its deck group over a fixed number field $K_0$, branched only in $\{0,1,\infty\}$. Suppose the ramification indices $e_0,e_\infty$ at $0,\infty$ are both greater than one. There is a fixed finite set $T_f$ of rational primes containing the full bad-model exceptional set in [Ch09, Remark 3.3], primes dividing the group order, and primes ramified in $K_0$.

For a Brown value $u$, define the specialization field $M_u=K_0(f^{-1}(u))$ by adjoining coordinates of all geometric points of the fiber. Since every deck transformation is defined over $K_0$, any one point of this unramified fiber generates the same field. Outside $T_f$, the specialization theorem makes $M_u/K_0$ ramify above every terminal prime $p$. More precisely, for a prime $\mathfrak p$ of $K_0$ above $p$, its inertia is generated by the $I_{\mathfrak p}(u,b)$-th power of a branch-inertia generator. Here the relevant boundary is $b=0$ or $\infty$. Since $p$ is unramified in $K_0$ and $v_p(u)=\pm1$, one has $I_{\mathfrak p}(u,b)=1$; the inertia order is therefore $e_0$ or $e_\infty$, greater than one. This is the precise local statement in Chapdelaine [Ch09, Theorem 3.2 and Remark 3.3, p. 67], citing Beckmann's Theorem 1.2. The original Beckmann article was not separately opened; the quoted formulation and its hypotheses were checked in [Ch09].

Consequently, a fixed finite collection of fields cannot contain these specializations at unbounded Brown indices. Once a concrete $T_f$ and a concrete finite collection of fields are supplied, include their ramified primes in $T$ and apply (5.1). No numerical bad-prime set was computed for an arbitrary cover here.

For a Galois cover whose compactification has positive genus, ramification at each of the three allowed branch points is necessary: a characteristic-zero Galois cover with at most two branch points has genus zero by Riemann–Hurwitz. Thus this covers the usual Galois hyperbolic triangle-cover construction. For a non-Galois cover, the analogous elementary local argument requires **every point** above $0$ and $\infty$ to be ramified; genus alone does not ensure that hypothesis.

### 5.2 A counterexample to an overbroad version

It would be false to remove the requirement about both relevant boundary points. The cover

\[
z^2=1-u
\tag{5.2}
\]

is unramified over $0$, and admits a rational lift exactly when $a+1$ is a square. At $n=7$, $a=35$, it has the rational point $z=1/6$. The terminal primes $5,7$ both belong to $a$, so both meet the unramified cusp $0$.

More generally, a Kummer equation

\[
z^r=c\,u^A(1-u)^B
\]

with $c\in\mathbf Q^\times$, $A,B\in\mathbf Z$, and $\gcd(r,A,B)=1$ is geometrically connected and has branch indices $r/\gcd(r,A)$, $r/\gcd(r,B)$, and $r/\gcd(r,A+B)$ at $0,1,\infty$. If $A\equiv0\pmod r$ or $A+B\equiv0\pmod r$, a relevant cusp can be unramified. The argument does not prove that some terminal prime must fall on its ramified alternative. Resolving (5.2) for every large Brown point would address the separate square-upper-neighbor problem, not follow from the present cover theorem.

## 6. Other fixed targets: what rational maps and rank bounds retain

### PRO-08-L4 — The multiplicative rank is necessarily unbounded

For any set $I$ of Brown indices $n\ge4$, let

\[
\Gamma_I=\langle (u_n,1-u_n):n\in I\rangle
\subset(\mathbf Q_{>0}^{\times})^2.
\]

Then

\[
\operatorname{rank}\Gamma_I\ge \#\{S_n:n\in I\}.
\tag{6.1}
\]

For an infinite right side, the assertion means that arbitrarily large finite independent sets exist.

**Proof.** Select $n_1<\cdots<n_k$ whose sets $S_{n_i}$ strictly increase. Pick $p_i\in S_{n_i}\setminus S_{n_{i-1}}$ for $i>1$, and any $p_1\in S_{n_1}$. The matrix $M_{ij}=v_{p_i}(u_{n_j})$ is upper triangular with nonzero diagonal, since the support of $u_n$ is exactly $S_n$. Its columns are linearly independent over $\mathbf Q$. Thus the $u_{n_i}$, and therefore the pairs, are multiplicatively independent. □

For the three known points, taking rows $2,5,7$ gives

\[
\begin{pmatrix}1&-1&-2\\0&1&1\\0&0&1\end{pmatrix},
\]

with determinant one. If Brown indices were infinite, their distinct prime supports would be infinite, so their group could not be put into a fixed finite-rank multiplicative group, even after taking a divisible hull.

Beukers–Schlickewei [BS96, Theorem 1.1] gives a genuine uniform bound: the equation $x+y=1$ has at most $2^{8\rho+8}$ solutions in the rational-power closure of a rank-$\rho$ finitely generated subgroup of $(\mathbf C^\times)^2$. For all $S_n$-unit pairs, $\rho=2\pi(n)$, giving $2^{16\pi(n)+8}$. The rank of the smaller subgroup generated by Brown points can be lower, but (6.1) shows why it cannot remain bounded in the hypothetical infinite case. The distinction between scalar-unit rank and pair-group rank matters.

### PRO-08-L5 — Direct rational substitutions have a precise limitation

There are three related assertions.

**(a) Regular self-maps of $U$ cannot reduce the prime set.** Every nonconstant regular morphism $U\to U$ in characteristic zero is one of

\[
u,\quad1-u,\quad1/u,\quad1/(1-u),\quad
u/(u-1),\quad(u-1)/u.
\tag{6.2}
\]

To prove this, extend the rational function to a degree-$d$ morphism of projective lines. The inverse images of the three missing points contain at most three geometric points; call their number $s\le3$. Their ramification contribution is $3d-s$. Riemann–Hurwitz [Stacks, §53.12] gives $3d-s\le2d-2$, hence $d\le1$. Nonconstancy forces degree one and a permutation of the three boundary points. Every map in (6.2), and its inverse, expresses the new coordinates as products and ratios of $u,1-u$ up to sign. It therefore preserves their minimal prime support exactly.

The hypothesis is regularity on **all of $U$**. A rational map with extra poles or extra preimages of the target boundary inside $U$ is outside the statement. A map that happens to be defined only at the Brown points has to be analyzed separately.

**(b) Every fixed algebraic relation in $n,a$ already bounds the index effectively.** For every nonzero $P(T,X)\in\mathbf Q[T,X]$, one can compute an integer $B(P)$ such that

\[
n\ge4,\quad4a(a+1)=n!,\quad P(n,a)=0
\quad\Longrightarrow\quad n<B(P).
\tag{6.3}
\]

Here is an explicit procedure, so that “effective” is not inferred from an ineffective theorem. Clear denominators in $P$; let $d=\deg_X P$, let $D=\deg_T P$, and let $H\ge1$ bound the absolute values of its integer coefficients. If $d=0$, Cauchy's root bound gives $B=H+2$. Otherwise put $C=d(D+1)H$, and find the first integer $B$ satisfying

\[
B\ge\max\{4,H+2,2D+1\},\qquad
B!>16C^2 B^{2D}.
\tag{6.4}
\]

This finite search terminates. For $n\ge B$, $n!/n^{2D}$ is increasing: its successive ratio is $(n+1)(n/(n+1))^{2D}\ge n+1-2D>1$, by Bernoulli's inequality. Thus

\[
a\ge\sqrt{n!}/4>Cn^D.
\]

Write $P(T,X)=\sum_{j=0}^d p_j(T)X^j$. The integer $p_d(n)$ is nonzero for $n>1+H$, by Cauchy's bound, and has magnitude at least one. Also $|p_j(n)|\le(D+1)Hn^D$. Therefore

\[
\left|\sum_{j<d}p_j(n)a^j\right|
\le Cn^D a^{d-1}<a^d\le |p_d(n)a^d|.
\]

The leading term cannot cancel. This proves (6.3). It also proves that an infinite set of Brown pairs would be Zariski dense in $\mathbf A^2$. No experiment implementing (6.4) was run; it is an explicitly proved terminating algorithm.

**(c) Rational coordinates cannot give nonconstant images on one positive-genus curve along an infinite Brown set.** Suppose finitely many rational functions of $n,a$ give projective coordinates on a fixed smooth projective curve $C/\mathbf Q$ at infinitely many Brown pairs. By (b), every pulled-back defining equation of $C$ must vanish identically, giving a rational map $\mathbf A^2\dashrightarrow C$. If it were nonconstant, its restriction to a suitable general line would be nonconstant. Properness extends that restriction to $\mathbf P^1\to C$. For $g(C)\ge1$, Riemann–Hurwitz would give

\[
-2=\deg(f)(2g(C)-2)+\deg(R)\ge0,
\]

a contradiction.

Equivalently, either a proposed substitution produces a nonzero polynomial relation, in which case proving that relation at all Brown points already gives effective finiteness by (b), or its equations are identities and its positive-genus image is constant. This is a restriction on a method, not a proof that no useful relation can be discovered.

The scope includes rational formulas in $n,m,n!$, since $m=2a+1$ and $n!=4a(a+1)$, and any fixed finite list of factorial shifts $(n+j)!$, with fixed integer $j$. It excludes radicals, variable shifts such as $\lfloor n/2\rfloor!$, nonalgebraic assignments, and new arithmetic data. A nonconstant rational map depending only on $u$ into a higher-dimensional target has a rational curve as its image; an unlikely-intersection argument must show why that image cannot be an allowed exceptional locus. No such exclusion has been proved here.

## 7. A fixed moduli space: the Frey curve still has growing conductor

This section reconstructs existing repository results **E3.1–E3.2** to audit a genuinely different proposal. It is not a new conductor theorem.

For a Brown solution with $n\ge8$, set

\[
q=\begin{cases}-a,&a\text{ even},\\a+1,&a\text{ odd}.
\end{cases}
\]

Then $q(q-1)=N$ and $32\mid q$, because $v_2(N)\ge5$. The integral equation

\[
E_q:\quad Y^2+XY=X^3+\frac q4X^2+\frac q{16}X
\tag{7.1}
\]

has Weierstrass invariants

\[
c_4=N+1,\qquad \Delta=N^2/256=(n!)^2/2^{12}.
\tag{7.2}
\]

These follow directly from $b_2=q+1,b_4=q/8,b_6=0,b_8=-q^2/256$. At every prime dividing $\Delta$, $c_4$ is a unit. The integral model is consequently minimal and has multiplicative reduction there; all remaining primes are good. The standard local criteria and the conductor exponent one for multiplicative reduction are discussed in [Si09, III §1 and VII §5] and [Su25, §§24.7–24.8]. Thus

\[
\operatorname{cond}(E_q)=\prod_{p\le n}p,
\qquad j(E_q)=256\frac{(N+1)^3}{N^2}
             =64\frac{(n!+4)^3}{(n!)^2}.
\tag{7.3}
\]

The rational function $256(N+1)^3/N^2$ is strictly increasing for $N>2$, since its derivative is $256(N+1)^2(N-2)/N^3$. Hence distinct Brown indices give distinct points on the fixed moduli $j$-line. There is no collapse of images. But the conductor and its prime support grow, so a theorem for good reduction outside a fixed set does not apply to their union.

More quantitatively,

\[
\log|\Delta_{\min}|=2\log(n!)-12\log2,
\qquad \log\operatorname{cond}(E_q)=\vartheta(n),
\]

and the ratio is asymptotic to $2\log n$. A uniform fixed-exponent discriminant/conductor inequality would force finiteness. This is an additional arithmetic input, such as a suitable Szpiro-type hypothesis, not a consequence of merely placing the curves in a fixed moduli space.

The same equation works for arbitrary consecutive integers with the appropriate even member divisible by $32$. For example $a=31$, $q=32$, gives $4a(a+1)=3968$, which is not a factorial. The invariants are $c_4=993$, $\Delta=3844$, and the conductor is $62$. This negative control shows that the construction by itself has not encoded the exact factorial condition.

Repository E3.1 goes further for all $n\ge8$: if $n!+1=d s^2$ with $d$ squarefree, it records a minimum conductor $(\prod_{p\le n}p)d^2$ across the rational curves with the prescribed $j$. Its written proof and database status were read; its full native computation and Lean registration were not rerun here. The present argument uses only the explicitly reconstructed Brown specialization.

## 8. An effective subfamily where the growing set can be controlled

### PRO-08-L6 — A small support on either side bounds $n$

Let $T$ be a finite prime set and define

\[
C_T=\sum_{p\in T}\frac{\log p}{p-1}.
\]

If a Brown solution with $n\ge4$ has either $a$ or $a+1$ supported on $T$, then

\[
\boxed{n<4e^{2C_T}=4\prod_{p\in T}p^{2/(p-1)}.}
\tag{8.1}
\]

The other neighbor may use arbitrary primes through $n$.

**Proof.** Let $b\in\{a,a+1\}$ be the $T$-supported neighbor. Legendre's formula gives

\[
\log b\le \sum_{p\in T}v_p(n!)\log p\le n C_T.
\]

For $F=n!\ge24$, $a=(\sqrt{F+1}-1)/2\ge\sqrt F/3$. Squaring the equivalent nonnegative inequality reduces it to $5F\ge12\sqrt F$, which holds in this range. Therefore

\[
\tfrac12\log(n!)-\log3\le nC_T.
\]

Using $\log(n!)\ge\int_1^n\log t\,dt=n\log n-n+1$,

\[
\log n\le2C_T+1+\frac{2\log3-1}{n}
\le2C_T+\frac34+\frac12\log3
<2C_T+\log4.
\]

The final strict inequality follows from $9e^3<243<256$, using $e<3$. This proves (8.1) without a numerical approximation. □

The function $f(x)=\log x/(x-1)$ decreases strictly for $x>1$: its derivative has numerator $1-1/x-\log x<0$. Thus if $b$ has at most $k$ distinct prime factors, we may replace $T$ in (8.1) by the first $k$ primes, whether or not those are its actual prime divisors. This is a uniform, effective finite bound for every fixed $k$.

For $k=2$,

\[
C_T\le\log2+\tfrac12\log3,
\qquad n<4\cdot2^2\cdot3=48.
\tag{8.2}
\]

The two exact methods in Section 11 agree on $4\le n\le60$, hence on the required range $4\le n\le47$, and return only $(4,5),(5,11),(7,71)$. Each known pair satisfies the support restriction: the neighbor support counts are $(1,1),(1,2),(2,2)$. This proves (1.7), subject to the explicitly reported computational verification of the finite interval. If at most one prime is allowed, the same proof gives $n<16$, and the known cases satisfying that stronger condition are $n=4,5$.

This is closely related to the already-existing capacity arguments R4.6–R4.8. Those include the stronger asymptotic necessity

\[
\omega(b)\ge\bigl(2e^{\gamma-1/2}-o(1)\bigr)\frac{\sqrt n}{\log n}
\qquad(b=a\text{ or }a+1),
\]

with a quantified eventual interpretation. The purpose of (8.1) here is an elementary **explicit cutoff** and a fully reproduced restricted classification. The manuscript makes no priority claim for it and does not infer a numerical threshold from the repository's asymptotic statement.

## 9. Uniform theorems, unsuccessful alternatives, and the next lemma

### 9.1 A common audit of the constructions

| Construction | Fixed geometric data | Point map and distinctness | Arithmetic parameter that still varies | First unsupported step in a finiteness argument |
|---|---|---|---|---|
| $U=\mathbf P^1-\{0,1,\infty\}$ | Curve and three boundary points; genus zero | $n\mapsto a/(a+1)$, injective | $S_n$, height, multiplicative rank | Treating an infinite union of fixed-$S$ finite sets as finite |
| Marked diagonal descent $C_{A,B}$ | Degree $r$, genus $g_r$, geometric signature $(r,r,r)$ | $[x:y:1]$; $u=A x^r/(B y^r)$ | $A,B$, possible bad primes in $rAB$, Jacobian rank not bounded here | Asserting a finite twist list or a uniform height bound |
| Fixed Fermat curve $C_r$ | Curve over $\mathbf Q$, bad reduction contained in $p\mid r$, map degree $r^2$ | (1.3), distinct because $u$ is distinct | Point fields of degree at most $r^2$, with root discriminant growing exponentially in $n$ | Replacing a fixed number field by a degree bound |
| Fixed triangle cover or standard hyperbolic orbifold | Branch points and ramification indices or weights | Specialization above $u$ | Forced terminal-prime ramification, or an exceptional prime set that must grow | Assuming the necessary local multiplicities hold outside one fixed set |
| Fixed elliptic moduli $j$-line | A fixed genus-zero moduli curve | (7.3), strictly increasing | Conductor $\exp(\vartheta(n))$, discriminant of factorial size | Using fixed-good-reduction finiteness with unbounded bad primes |
| Direct rational formulas in $n,a$ into a positive-genus curve | Curve and rational formulas | Either a nonzero algebraic relation or a constant image | New arithmetic relation not supplied | Assuming a nonconstant rational map exists along a dense Brown set |

All constructions are over $\mathbf Q$, except for explicitly specified point fields or the fixed field needed to define a Galois deck group. The geometric genus does not grow in the fixed-$r$ descents. The necessary arithmetic data do.

### 9.2 A genuinely uniform Mordell theorem still does not count the family

Dimitrov–Gao–Habegger [DGH21, Theorem 1.1] proves that for integers $g\ge2,d\ge1$ there is $c(g,d)\ge1$ such that

\[
\#C(K)\le c(g,d)^{1+\rho},\qquad
[K:\mathbf Q]\le d,\qquad
\rho=\operatorname{rank}\operatorname{Jac}(C)(K).
\tag{9.1}
\]

The theorem is unconditional. Applied to (3.4), it removes coefficient-height dependence from a **cardinality bound on each curve**. No uniform bound on the relevant ranks has been proved here. Even if such a rank bound were supplied, a bounded number of points on each of infinitely many curves would still allow one Brown point on each. The same issue arises for one curve over infinitely many fields. Equation (9.1) supplies neither a finite list of parameters nor the needed height cutoff; no effective value of its constant is used.

A negative control is the family

\[
(b+1)Y^r-bX^r=Z^r,\qquad b=1,2,\ldots.
\]

Every member has the rational point $[1:1:1]$, while for $r\ge4$ each has genus at least three. This example does not require the coefficient pairs to be power-free: it tests the logical claim that finite sets on separate fibers give a finite total set.

### 9.3 Nonabelian Chabauty and logarithmic structures

Kim's primary example [K05, Introduction and §3] proves fixed-$S$ finiteness on $U$ using a fixed set of allowed ramification, an auxiliary prime outside $S$, and a dimension comparison for unipotent Selmer varieties. For the present $S_n$, no fixed auxiliary prime remains outside $S_n$ as $n\to\infty$, and the underlying unit rank already grows by (6.1). Reusing that theorem requires new uniform control of the growing local conditions and of the relevant levels and dimension bounds. None is established here. This is not a claim that every possible nonabelian method is impossible.

The logarithmic pair $(\mathbf P^1,\{0,1,\infty\})$ is already fixed. Its logarithmic geometry retains the boundary incidence in (2.3); it does not fix the arithmetic base $\operatorname{Spec}\mathbf Z[S_n^{-1}]$. A root construction along the boundary imposes divisibility conditions on contact orders, and the terminal contacts have order one. Sections 4–5 quantify the fields or exceptional primes needed to compensate. Simply renaming the model as logarithmic or stack-theoretic does not establish that compensation uniformly.

An unlikely-intersection proposal would need an exact ambient variety, a specified class of special subvarieties, and a proof that the actual image is not contained in an allowed exceptional locus. The rational image phenomenon in PRO-08-L5 and the varying moduli conductor show why this is an additional obligation. No instance satisfying it was found.

### 9.4 Retaining local valuations while losing the exact factorial

The repository's Pell-surface comparison is instructive. Its R4.20 excludes nonconstant polynomial units on a fixed six-factor curve, but it does not exclude units on individual integral fibers. At a Brown fiber one must also obtain the **prescribed** factorial coefficient, not merely a coefficient divisible by it.

The concrete R4.23 control can be checked without trusting its broader setup. At $n=10$, let

\[
N=10!/4=907200,\quad b=4096575,\quad t=4301.
\]

Exact multiplication gives

\[
b(b+1)=N t^2,\qquad \gcd(t,N)=1.
\tag{9.2}
\]

Thus all valuations at primes $2,3,5,7$ equal those of $N$, every block lies wholly in one neighbor, and the gap is one. Yet the extra square cofactor makes this a non-Brown point. The original equation also prohibits external primes, and (9.2) has lost that prohibition. Section 11 checks both integer identities. This rejects an attempted repair that keeps only a finite list of internal multiplicities.

### 9.5 Ordinary abc: a separate conditional conclusion

Assume the ordinary integer abc conjecture: for every $\varepsilon>0$, there exists $K_\varepsilon>0$ such that every coprime positive triple $A+B=C$ satisfies

\[
C\le K_\varepsilon\operatorname{rad}(ABC)^{1+\varepsilon}.
\]

Applied to $1+a=a+1$, it gives

\[
\log(a+1)\le\log K_\varepsilon+(1+\varepsilon)\vartheta(n).
\tag{9.3}
\]

Equations (2.4)–(2.6) contradict this for all sufficiently large $n$. This is **conditional finiteness**, already repository E1.1 and covered by Luca [L02, Proposition 1] with $P(X)=X^2-1$. It does not classify the remaining finite set. Ordinary abc does not specify a numerical value for $K_\varepsilon$, so no numerical final-index cutoff follows here.

No GRH result, announced December 2026 statement, effective Mordell claim, uniform Vojta statement, or numerical abc constant is used in PRO-08-L1–L6. The repository's convention of treating some announcements as standing hypotheses does not convert them into unconditional inputs for this assignment. E1.43 is recorded as a conjectural announcement in the examined registry. Its proof was not verified here.

### 9.6 The next lemma to test

A concrete sufficient next target is the following **unproved** uniform height statement for the quartic diagonal family:

> There exist constants $C,K>0$ such that, for every pair of positive coprime fourth-power-free integers $A,B$ and positive integers $x,y$ with $B y^4-A x^4=1$,
> \[
> \log(B y^4)\le C\log(2AB)+K.
> \tag{H4}
> \]

If (H4) held, (1.2) would make its right side $O(n)$ at a Brown point, contradicting (2.4). With explicit $C,K$, an explicit final interval could then be computed; with unspecified constants it would only give finiteness. No unconditional theorem establishing (H4) was identified, and the manuscript does not assert it. Restricting it to the canonical factorial coefficient pairs is a weaker, more targeted question.

Ordinary abc does imply an inequality of this shape. Put $H=B y^4$, so $A x^4=H-1$. Then

\[
\operatorname{rad}(ABxy)\le ABxy\le(AB)^{3/4}H^{1/2}.
\]

Using abc with $0<\varepsilon<1$ bounds

\[
H^{(1-\varepsilon)/2}
\le K_\varepsilon(AB)^{3(1+\varepsilon)/4}.
\]

This calculation labels the exact conjectural height input; it is not an unconditional proof of (H4).

The analogous statement for exponent two is false. The equation $3y^2-2x^2=1$ has infinitely many positive solutions, generated from $(x,y)=(1,1)$ by

\[
(x,y)\longmapsto(5x+6y,\ 4x+5y).
\]

It keeps $A=2,B=3$ fixed while $a=2x^2$ grows without bound. The first three pairs are $(1,1),(11,9),(109,89)$. This is an explicit reason to test a positive-genus family rather than assuming every fixed exponent admits a useful coefficient-height bound.

## 10. Comparison with the shared base and evidence provenance

### 10.1 Repository access and observed state

| Item | Observed value or action |
|---|---|
| Assignment | PRO-08 |
| Date | 2026-12-12 |
| Model as exposed in this session | ChatGPT, **GPT-6 Astra Pro** |
| Commit attribution identifier | `gpt-6-astra-pro`, explicitly supplied by the owner in the continuation instruction; the exposed model name remains as above |
| Repository | `glorpware/brocard-problem` |
| Requested base | `d3214ab3cca2a42008a472f947825ba8df06fa7b` |
| Live `main` tip read through the GitHub connector | `d3214ab3cca2a42008a472f947825ba8df06fa7b` |
| Base relationship | Exact equality with the observed live tip; no separate ancestry inference needed |
| Delivery mode | Authorized GitHub branch delivery through the connected integration; initial standalone version retained as the first research checkpoint |
| Intended branch | `research/pro-08-integral-points` |
| Intended sole tracked path | `docs/research/2026-12-12-pro-08-integral-points.md` |
| Authorized remote scope | This report only, on the PRO-08 branch; an initial progress commit, continued research, a final commit, and a pull request. No merge or shared-index changes |
| Authorization update | The owner subsequently instructed: commit and push current progress, continue research, then commit, push, and create a pull request |

The pinned `AGENTS.md` was read. It refers to `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`; neither was present in this session. No ancestor `AGENTS.md` was present above the session working directory. The instructions supplied directly in the launching chat were available and followed. No owner identity or Git configuration was changed. The connected GitHub account email matches the pinned base author email. An authenticated shell clone was unavailable; the GitHub integration supplies the remote object and reference operations.

At the pinned base, the following requested files were read: `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`, `branches/E-geometry.md`, `branches/E-factorial-binary-forms.md`, `branches/R-factorial-pell-surfaces.md`, `ai/E1.1.md`, and `claims.sql`. Additional relevant proofs read were `branches/E-factorial-conductors.md`, `branches/R-factor-support.md`, and `branches/G-obstacles.md`. The SQL dump was loaded into an **in-memory** SQLite database to inspect claim statements, dependencies, reviews, and statuses; the source dump was not changed. Other independent sessions' unpublished work was not consulted.

### 10.2 Closest existing claims and what is different here

The statuses in this table are **observed registry labels**, not verification results newly earned in this session. Every repository link uses the pinned base.

| Existing material | Registry status observed | Relevant scope | Treatment in this manuscript |
|---|---|---|---|
| [E2, geometry](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-geometry.md) and [G3, obstacles](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/G-obstacles.md) | `heuristic`; `blocked` | Fixed-prime-support finiteness does not handle growing $S_n$ | Quantified by exact support, rank growth, forced ramification, and the endomorphism restriction |
| [E1.1](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/E1.1.md) | `formalized`, `built` in the registry | abc implies finite Brown set, with explicit hypothesis | Reconstructed conditionally; no Lean build rerun, no unconditional use |
| [E1.8](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-geometry.md) | `derived` | $\log\operatorname{fr}_r(n!)/n\to\log r$, fixed $r$ | Reconstructed and applied to the product of canonical descent parameters; credited as existing |
| [E1.18–E1.21](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-factorial-binary-forms.md) | `derived` | E1.18–19 use abc; E1.20 includes a fixed-exponent unconditional descent; E1.21 has unconditional existence and a conditional height conclusion | The fixed forms, coefficients, exponent, and small-prime set must be checked separately; no conditional radical inequality is imported as unconditional |
| [R4.19–R4.23](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-factorial-pell-surfaces.md) | `derived` | Polynomial units versus units on fibers; full-conductor return must attain an exact coefficient | The $n=10$ extra-cofactor example is independently checked in (9.2) |
| [E3.1–E3.2](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/E-factorial-conductors.md) | `derived` | Factorial $j$-invariant and exact conductor/minimal discriminants | Brown specialization reconstructed to display the growing moduli invariant |
| [R4.6–R4.8](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-factor-support.md) | `derived` | Exact block capacity and asymptotic per-factor support bounds | Related to the simpler effective bound (8.1); the finite two-prime classification is fully reproduced here |

The principal additions assembled for PRO-08 are the marked-cover interpretation, the allocation-independent discriminant formulas, the explicit distinction between bounded degree and a fixed field, and a restricted class of rational-map and orbifold obstructions. Their combination does not establish that every geometric approach must fail.

## 11. Reproducible experiments

### 11.1 Exact factorial, block, and negative-control checks

Save the following complete block as `pro08_experiments.py` and run:

```bash
python3 -I pro08_experiments.py > pro08_experiments.out
```

The actual session used Python **3.12.16** on Linux; the program uses only the standard library. The completed final run exited with status **0**.

There are two independent methods for the finite Brown scan: sequential factorial multiplication with `math.isqrt`, and Legendre prime-power reconstruction followed by enumeration of every unordered full-block bipartition. Their overlap is $4\le n\le60$; the trivial cases $n=1,2,3$ are also checked. The latter method never tests a square root of the factorial. Fixing the side containing the 2-block selects exactly one representative of every coprime factor pair.

The residual-factor identities are cross-checked by two independently constructed exponent vectors: a sieve with Legendre's formula, and accumulated trial factorizations of every integer factor. The full range is $4\le n\le1000$, $2\le r\le6$, totaling **4,985 pairs**. The kernel-repetition checks are finite controls of PRO-08-L2, not its proof. The six boundary permutations are checked on all $1\le a\le200$, giving **1,200 support comparisons**. The extra Pell and elliptic examples are exact identity checks. All decisions use integers or `Fraction`; there are no floating-point exclusion decisions.

The powers-of-two size columns in the output are integer `bit_length` values, not certified logarithmic approximations. The program does not compute field discriminants or test any asymptotic limit.

```python
#!/usr/bin/env python3
"""Exact PRO-08 controls; Python standard library only."""
from fractions import Fraction
from math import factorial, gcd, isqrt, prod


def require(test, message):
    if not test:
        raise RuntimeError(message)


def trial_factor(x):
    out = {}
    d = 2
    while d * d <= x:
        while x % d == 0:
            out[d] = out.get(d, 0) + 1
            x //= d
        d += 1
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def sieve(n):
    flags = bytearray(b'\x01') * (n + 1)
    flags[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            for k in range(p * p, n + 1, p):
                flags[k] = 0
    return [p for p in range(2, n + 1) if flags[p]]


def legendre(n, p):
    e = 0
    while n:
        n //= p
        e += n
    return e


def kernel(factors, r):
    return prod(p ** (e % r) for p, e in factors.items())


def val_integer(x, p):
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def val_rational(x, p):
    return val_integer(abs(x.numerator), p) - val_integer(x.denominator, p)


def support_pair(x):
    y = 1 - x
    require(x != 0 and y != 0, 'boundary point')
    return set(trial_factor(abs(x.numerator))) | set(trial_factor(x.denominator)) | set(trial_factor(abs(y.numerator))) | set(trial_factor(y.denominator))


def block_solutions(n):
    # Independent factor reconstruction: trial primality and Legendre sums.
    primes = [p for p in range(2, n + 1)
              if all(p % d for d in range(2, isqrt(p) + 1))]
    blocks = [p ** (legendre(n, p) - (2 if p == 2 else 0))
              for p in primes]
    N = prod(blocks)
    ds = [blocks[0]]  # one representative of each unordered bipartition
    for b in blocks[1:]:
        ds += [d * b for d in ds]
    answer = []
    for d in ds:
        other = N // d
        if abs(d - other) == 1:
            answer.append((n, 2 * min(d, other) + 1))
    return sorted(answer)


def main():
    max_search = 60
    F = 1
    square_method = []
    for n in range(1, max_search + 1):
        F *= n
        m = isqrt(F + 1)
        if m * m == F + 1:
            square_method.append((n, m))
    block_method = []
    for n in range(4, max_search + 1):
        block_method.extend(block_solutions(n))
    require(all(factorial(n) + 1 not in (1, 4, 9) for n in (1, 2, 3)), 'small indices')
    require(square_method == block_method, 'independent Brown scans disagree')
    print('Brown scan 1..60: factorial/isqrt =', square_method)
    print('Brown scan 4..60: complete-block bipartitions =', block_method)

    for n, m in square_method:
        a = (m - 1) // 2
        u = Fraction(a, a + 1)
        N = factorial(n) // 4
        factors = trial_factor(N)
        vals = [(p, val_rational(u, p), val_rational(1-u, p)) for p in sorted(factors)]
        print(f'n={n} a={a} u={u} one_minus={1-u} H={a+1} valuations={vals}')
        for r in (2, 3, 4):
            A, B = kernel(trial_factor(a), r), kernel(trial_factor(a+1), r)
            require(A * B == kernel(factors, r), 'twist product')
            print(f'  r={r} A={A} B={B} product={A*B}')

    # Two independent reconstructions of the full factorial exponents.
    accumulated = {}
    pairs_checked = 0
    previous_kernels = {r: {} for r in range(2, 7)}
    collisions = {r: 0 for r in range(2, 7)}
    primes = sieve(1000)
    for n in range(2, 1001):
        for p, e in trial_factor(n).items():
            accumulated[p] = accumulated.get(p, 0) + e
        if n < 4:
            continue
        fa = {p: legendre(n, p) - (2 if p == 2 else 0) for p in primes if p <= n}
        fb = dict(accumulated)
        fb[2] -= 2
        require(fa == fb, 'factorization reconstructions disagree')
        terminal = [p for p in fa if 2*p > n]
        require(bool(terminal), 'empty terminal prime interval')
        T = prod(terminal)
        for r in range(2, 7):
            Ra, Rb = kernel(fa, r), kernel(fb, r)
            require(Ra == Rb, 'power-free kernels disagree')
            require(Ra % T == 0, 'terminal primes missing from kernel')
            require(all(fa[p] == 1 for p in terminal), 'terminal valuation not one')
            if Ra in previous_kernels[r]:
                old = previous_kernels[r][Ra]
                require(n == old + 1 and all(e % r == 0 for e in trial_factor(n).values()), 'unexpected kernel repetition')
                collisions[r] += 1
            previous_kernels[r][Ra] = n
            pairs_checked += 1
        if n in (4, 5, 7, 10, 20, 50, 100, 1000):
            print('kernel row', n, 'terminal_count', len(terminal),
                  'R2_bits', kernel(fa, 2).bit_length(),
                  'R3_bits', kernel(fa, 3).bit_length(),
                  'R4_bits', kernel(fa, 4).bit_length())
    print('Kernel checks: n=4..1000, r=2..6, pairs=', pairs_checked)
    print('Kernel repetitions by r, all adjacent rth-power steps:', collisions)

    controls = 0
    for a in range(1, 201):
        u = Fraction(a, a+1)
        base_support = support_pair(u)
        images = (u, 1-u, 1/u, 1/(1-u), u/(u-1), (u-1)/u)
        for image in images:
            require(support_pair(image) == base_support, 'S3 support changed')
            controls += 1
        N = a * (a+1)
        for r in (2, 3, 4, 5):
            require(kernel(trial_factor(a), r) * kernel(trial_factor(a+1), r) == kernel(trial_factor(N), r), 'arbitrary-neighbor kernel control')
    print('Arbitrary consecutive controls: a=1..200; S3 support checks=', controls)
    print('Non-Brown neighbor control: a=8, 4*a*(a+1)=288, between 5!=120 and 6!=720')
    require(5*24 < 4*8*9 < 6*120, 'non-Brown control')
    vals = [[val_rational(Fraction((m-1)//2, (m+1)//2), p)
             for n, m in square_method] for p in (2, 5, 7)]
    determinant = (vals[0][0]*(vals[1][1]*vals[2][2]-vals[1][2]*vals[2][1])
                   - vals[0][1]*(vals[1][0]*vals[2][2]-vals[1][2]*vals[2][0])
                   + vals[0][2]*(vals[1][0]*vals[2][1]-vals[1][1]*vals[2][0]))
    require(determinant == 1, 'rank determinant')
    print('Valuation matrix rows 2,5,7:', vals, 'determinant=', determinant)
    # r=2 is a deliberate failure of uniform height at fixed twist.
    pell = [(1, 1), (11, 9), (109, 89)]
    require(all(3*y*y - 2*x*x == 1 for x, y in pell), 'Pell controls')
    print('Fixed quadratic twist 3*y^2-2*x^2=1:', pell)
    a10, t10, N10 = 4096575, 4301, factorial(10)//4
    require(a10*(a10+1) == N10*t10*t10 and gcd(t10, N10) == 1, 'Pell external-cofactor control')
    print('n=10 internal-valuation control: a=4096575, extra square cofactor=4301^2')
    # Polynomial invariant identities, two forms: general Weierstrass and closed form.
    for q in (32, -32, 64, -64, 96, -96):
        a1, a2, a3, a4, a6 = 1, q//4, 0, q//16, 0
        b2 = a1*a1 + 4*a2
        b4 = 2*a4 + a1*a3
        b6 = a3*a3 + 4*a6
        b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
        c4 = b2*b2 - 24*b4
        delta = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
        N = q*(q-1)
        require(c4 == N+1 and delta == N*N//256, 'elliptic identities')
    print('Elliptic invariant controls q=32,-32,64,-64,96,-96: passed')
    print('PASS: all exact checks; no asymptotic or field-discriminant computation claimed')


if __name__ == '__main__':
    main()
```

The exact output was:

```text
Brown scan 1..60: factorial/isqrt = [(4, 5), (5, 11), (7, 71)]
Brown scan 4..60: complete-block bipartitions = [(4, 5), (5, 11), (7, 71)]
n=4 a=2 u=2/3 one_minus=1/3 H=3 valuations=[(2, 1, 0), (3, -1, -1)]
  r=2 A=2 B=3 product=6
  r=3 A=2 B=3 product=6
  r=4 A=2 B=3 product=6
n=5 a=5 u=5/6 one_minus=1/6 H=6 valuations=[(2, -1, -1), (3, -1, -1), (5, 1, 0)]
  r=2 A=5 B=6 product=30
  r=3 A=5 B=6 product=30
  r=4 A=5 B=6 product=30
n=7 a=35 u=35/36 one_minus=1/36 H=36 valuations=[(2, -2, -2), (3, -2, -2), (5, 1, 0), (7, 1, 0)]
  r=2 A=35 B=1 product=35
  r=3 A=35 B=36 product=1260
  r=4 A=35 B=36 product=1260
kernel row 4 terminal_count 1 R2_bits 3 R3_bits 3 R4_bits 3
kernel row 5 terminal_count 2 R2_bits 5 R3_bits 5 R4_bits 5
kernel row 7 terminal_count 2 R2_bits 6 R3_bits 11 R4_bits 11
kernel row 10 terminal_count 1 R2_bits 3 R3_bits 10 R4_bits 10
kernel row 20 terminal_count 4 R2_bits 16 R3_bits 28 R4_bits 22
kernel row 50 terminal_count 6 R2_bits 37 R3_bits 68 R4_bits 73
kernel row 100 terminal_count 10 R2_bits 89 R3_bits 135 R4_bits 161
kernel row 1000 terminal_count 73 R2_bits 974 R3_bits 1510 R4_bits 1916
Kernel checks: n=4..1000, r=2..6, pairs= 4985
Kernel repetitions by r, all adjacent rth-power steps: {2: 29, 3: 9, 4: 4, 5: 2, 6: 2}
Arbitrary consecutive controls: a=1..200; S3 support checks= 1200
Non-Brown neighbor control: a=8, 4*a*(a+1)=288, between 5!=120 and 6!=720
Valuation matrix rows 2,5,7: [[1, -1, -2], [0, 1, 1], [0, 0, 1]] determinant= 1
Fixed quadratic twist 3*y^2-2*x^2=1: [(1, 1), (11, 9), (109, 89)]
n=10 internal-valuation control: a=4096575, extra square cofactor=4301^2
Elliptic invariant controls q=32,-32,64,-64,96,-96: passed
PASS: all exact checks; no asymptotic or field-discriminant computation claimed
```

### 11.2 Supplementary number-field illustrations: one software method

A separate subtask used the already-installed SymPy **1.14.0**, with Python **3.12.16**, on the full set $a\in\{2,5,35,3,10\}$, $r\in\{2,3,4\}$: **15 cases**. The first three $a$'s are the Brown controls; $a=3,10$ are non-Brown controls, since $4a(a+1)=48,440$, respectively. The polynomial $X^r-b$ uses the least nonnegative exponent representatives of the rational class $a/(a+1)$, so its root field is the field under study.

This is **one software method**, SymPy's `round_two` maximal-order algorithm. It checks the exact tame formula and the all-prime discriminant divisor against a computed field discriminant. It is not described as an independently cross-checked finite number-field classification. The theorem rests on the local proof in Section 4, not on these examples. No software was installed for this check.

Save the complete block as `pro08_field_checks.py` and run without optimization flags, so that its assertions remain active:

```bash
python3 pro08_field_checks.py > pro08_field_checks.out
```

The completed run exited with status **0**.

```python
#!/usr/bin/env python3
"""PRO-08 field-discriminant illustration; no search or classification claim.

Run: python3 pro08_field_checks.py > pro08_field_checks.out
Observed environment: Python 3.12.16; SymPy 1.14.0.
Full input set: a in (2, 5, 35, 3, 10), r in (2, 3, 4), 15 pairs.
Brown controls: a=2,5,35. Non-Brown controls: a=3,10.
One software method: SymPy's round_two maximal-order algorithm.
All field-discriminant and divisibility decisions use exact arithmetic.
"""

from math import gcd, prod
from sympy import Poly, symbols, factorint
from sympy.polys.numberfields import round_two

x = symbols('x')
for a in (2, 5, 35, 3, 10):
    fa, fb = factorint(a), factorint(a+1)
    primes = sorted(set(fa) | set(fb))
    e = {int(p): int(fa.get(p, 0) + fb.get(p, 0)) for p in primes}
    for r in (2, 3, 4):
        b = prod(int(p)**((int(fa.get(p,0))-int(fb.get(p,0))) % r) for p in primes)
        poly = Poly(x**r-b, x)
        assert poly.is_irreducible
        ZK, DK = round_two(poly)
        facts = {int(p):int(v) for p,v in factorint(abs(int(DK))).items()}
        tame_pred = {p:r-gcd(r,e[p]) for p in primes if r % p and r-gcd(r,e[p])}
        tame_obs = {p:v for p,v in facts.items() if r % p}
        assert tame_pred == tame_obs, (a,r,tame_pred,tame_obs)
        divisor = prod(p**(r-gcd(r,v)) for p,v in e.items())
        assert abs(int(DK)) % divisor == 0
        print(f'a={a:2d} r={r} b={b} Disc={DK} factors={facts} tame={tame_obs}')
print('all 15 field-discriminant comparisons passed')
```

Exact output:

```text
a= 2 r=2 b=6 Disc=24 factors={2: 3, 3: 1} tame={3: 1}
a= 2 r=3 b=18 Disc=-972 factors={2: 2, 3: 5} tame={2: 2}
a= 2 r=4 b=54 Disc=-55296 factors={2: 11, 3: 3} tame={3: 3}
a= 5 r=2 b=30 Disc=120 factors={2: 3, 3: 1, 5: 1} tame={3: 1, 5: 1}
a= 5 r=3 b=180 Disc=-24300 factors={2: 2, 3: 5, 5: 2} tame={2: 2, 5: 2}
a= 5 r=4 b=1080 Disc=-6912000 factors={2: 11, 3: 3, 5: 3} tame={3: 3, 5: 3}
a=35 r=2 b=35 Disc=140 factors={2: 2, 5: 1, 7: 1} tame={5: 1, 7: 1}
a=35 r=3 b=210 Disc=-1190700 factors={2: 2, 3: 5, 5: 2, 7: 2} tame={2: 2, 5: 2, 7: 2}
a=35 r=4 b=1260 Disc=-24696000 factors={2: 6, 3: 2, 5: 3, 7: 3} tame={3: 2, 5: 3, 7: 3}
a= 3 r=2 b=3 Disc=12 factors={2: 2, 3: 1} tame={3: 1}
a= 3 r=3 b=6 Disc=-972 factors={2: 2, 3: 5} tame={2: 2}
a= 3 r=4 b=12 Disc=-1728 factors={2: 6, 3: 3} tame={3: 3}
a=10 r=2 b=110 Disc=440 factors={2: 3, 5: 1, 11: 1} tame={5: 1, 11: 1}
a=10 r=3 b=1210 Disc=-326700 factors={2: 2, 3: 3, 5: 2, 11: 2} tame={2: 2, 5: 2, 11: 2}
a=10 r=4 b=13310 Disc=-340736000 factors={2: 11, 5: 3, 11: 3} tame={5: 3, 11: 3}
all 15 field-discriminant comparisons passed
```

### 11.3 What was not run

No large Brown search beyond $60$ was run; the $1000$ endpoint is a residual-kernel check, not an additional Brown classification. No bound on a Jacobian rank was computed. No general curve-solving, Selmer-variety, Chabauty, or conductor computation in Sage or PARI was run. No numerical onset was extracted from the prime number theorem or Faltings. The fixed-polynomial cutoff procedure (6.4) was proved to terminate but was not run on a proposed new polynomial relation, since no such relation was found.

## 12. Hostile review, checks, and handoff

### 12.1 Objections that were tested

1. **“The curve is fixed, so Faltings finishes.”** It does not: the point fields vary. Equations (1.5) and (4.6) prove this quantitatively, and (4.8) gives infinitely many bounded-degree points even without factorials.
2. **“The exponent and genus are fixed, so only finitely many twists matter.”** The canonical products grow by (1.1)–(1.2); at even exponents they are injective on Brown indices. An abstract curve-isomorphism assertion would need further proof, which is not substituted for the marked-cover statement.
3. **“A uniform bound on points per curve bounds the number of Brown indices.”** It still permits one point per curve. Equation (9.1) is a real uniform theorem, but has the wrong conclusion for that inference.
4. **“One can compress the units into finite rank.”** The triangular valuation matrix proves rank growth, rather than merely assuming it from the growing ambient group.
5. **“Every nontrivial cover rejects terminal primes.”** The cover (5.2) is a counterexample to that scope. Both relevant cusps must be ramified, or an equivalent hypothesis must be supplied.
6. **“Only finitely many local multiplicity conditions are necessary.”** They may lose external prime exclusion or the exact factorial coefficient; (9.2) is a concrete negative control.
7. **“A fixed formula in $n,m,n!$ creates a positive-genus curve.”** PRO-08-L5 identifies the first gap: it either already proves a nonzero algebraic relation, or the purported positive-genus map is constant.
8. **“The asymptotics give a usable numerical cutoff.”** They do not here. The exact bounds (1.1), (5.1), and (8.1) are effective with supplied finite data; (1.2) and (4.7) are not used to invent a threshold.
9. **“An AI review or a small search formally verifies the result.”** Neither does. The classifications and proofs retain the candidate status stated at the start.

### 12.2 Review and validation actually completed

Three independent mathematical subtasks were used: covers and specialization; uniform Diophantine theorems; and a hostile review of direct rational maps and field discriminants. The discriminant proof was independently checked for composite exponents, negative valuations, non-Galois point fields, all primes above a rational prime, and the contribution of wild primes. The sharper formula (4.4) and the distinction between absolute and root discriminant were separately reviewed. The effective support cutoff was independently recomputed, and its finite checker was inspected and rerun by another AI subtask. These are AI checks, not external certification.

| Check | Actual outcome |
|---|---|
| Two exact Brown methods through $60$ | Agreed; only $(4,5),(5,11),(7,71)$ |
| Two residual-exponent methods, $n=4..1000,r=2..6$ | Agreed on all 4,985 cases |
| Boundary permutations and stated negative controls | Passed in exact arithmetic |
| Supplementary 15 field-discriminant examples | Passed with one SymPy algorithm; not called cross-checked |
| Source blocks extracted from the finished manuscript | Both replayed with exit status 0; outputs matched the embedded output exactly |
| Manuscript structure | No unfilled placeholders or invalid control characters; inline/display delimiters and equation labels checked |
| Referenced repository source and SQL status reads | Completed at the pinned base |
| `python3 -I scripts/check.py` | Not run: the shell clone lacked authentication, so the connected GitHub integration was used; no full checkout with project tooling was available |
| Owner workspace `python3 tools/check.py` | Unavailable: the owner workspace was not present |
| Pinned Lean build and axiom audit | Not run; no pinned Lean checkout/build was available, and `lean`/`lake` were not on the inspected PATH |
| Lean source in this report | None; no formalization or formal verification claimed |
| Remote branch and commit verification | Performed as part of the authorized GitHub delivery; exact observed hashes are recorded in the continuation and final handoff |

### 12.3 Strongest objection left and the next test

The main objection is substantive: these results eliminate only specified reductions. They do not supply a contradiction at an arbitrary large Brown index, and a different arithmetic construction might evade every restriction stated here. In particular, a one-sided cover, a construction using varying factorial subproducts, or a new exact arithmetic relation is outside the strongest no-go assertions. It would be incorrect to conclude that geometry cannot solve Brocard.

The next concrete mathematical test is (H4), preferably first on the canonical factorial twists and with an explicit proposed height bound. A useful counterexample would refute that proposed bound; a proof would give finiteness, and effective constants would produce a finite residual classification problem. The terminal-prime valuation-one obstruction and the exact discriminant formula should be used to audit any alternative fixed-cover proposal before invoking a finiteness theorem.

The intended handoff is solely this manuscript at the path and branch listed in Section 10. No official claim identifier, database row, digest, shared index, or Lean registration is proposed as already integrated. The initial authorized commit preserves the research completed before continuation; verified remote hashes are reported in the continuation and final handoff. The integrator should independently review PRO-08-L1–L6 and the proposed scope of (H4), then decide which pieces merit registration.

## 13. References and access status

References below give the theorem or section actually used. All web access was on 2026-12-12. Short theorem statements and independently reconstructed arguments are used; no long source passages are reproduced.

- **[ES75]** Paul Erdős and John L. Selfridge (1975), *The product of consecutive integers is never a power*, **Illinois Journal of Mathematics 19**, 292–301. [DOI: 10.1215/ijm/1256050816](https://doi.org/10.1215/ijm/1256050816). [Primary PDF](https://users.renyi.hu/~p_erdos/1975-46.pdf), **Theorem 1, p. 292**, opened. Used only for PRO-08-L2; the main ramification obstruction does not require it.
- **[B02]** Kevin A. Broughan (2002), *Asymptotic order of the square-free part of $N!$*, **Integers 2**, Article A10. [Journal PDF](https://math.colgate.edu/~integers/c10/c10.pdf), **Theorem 1, pp. 3–4**, opened. Supplies the published squarefree comparison.
- **[J17]** Rafael Jakimczuk (2017), *On the h-th free part of the factorial*, **International Mathematical Forum 12(13)**, 629–634. [DOI: 10.12988/imf.2017.7542](https://doi.org/10.12988/imf.2017.7542). [Journal PDF](https://www.m-hikari.com/imf/imf-2017/13-16-2017/p/jakimczukIMF13-16-2017-1.pdf), **Theorem 2.1, pp. 630–632**, opened. Fixed-exponent residual-part asymptotic.
- **[DG95]** Henri Darmon and Andrew Granville (1995), *On the equations $z^m=F(x,y)$ and $Ax^p+By^q=Cz^r$*, **Bulletin of the London Mathematical Society 27**, 513–543. [DOI: 10.1112/blms/27.6.513](https://doi.org/10.1112/blms/27.6.513). [Author PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf), **Theorem 2, p. 515; §3, pp. 526–527**, opened. Fixed coefficients, fixed signature, bounded-ramification descent, and the fixed-field use of Faltings.
- **[BS96]** Frits Beukers and Hans Peter Schlickewei (1996), *The equation $x+y=1$ in finitely generated groups*, **Acta Arithmetica 78**, 189–199. [DOI: 10.4064/aa-78-2-189-199](https://doi.org/10.4064/aa-78-2-189-199). [Author PDF](https://webspace.science.uu.nl/~beuke106/s-units.pdf), **Theorem 1.1, first page**, opened. The hosted copy carries a later preparation date; the publication year is 1996.
- **[DGH21]** Vesselin Dimitrov, Ziyang Gao and Philipp Habegger (2021), *Uniformity in Mordell–Lang for curves*, **Annals of Mathematics 194**, 237–298. [DOI: 10.4007/annals.2021.194.1.4](https://doi.org/10.4007/annals.2021.194.1.4). [arXiv:2001.10276](https://arxiv.org/abs/2001.10276), **Theorem 1.1, pp. 1–2 of the author PDF**, opened. Cardinality bound depending on genus, field degree, and Jacobian rank.
- **[St26]** Peter Stevenhagen (2026), *Local Fields*, Leiden course notes, version **23 September 2026**. [Author PDF](https://websites.math.leidenuniv.nl/algebra/localfields.pdf), **Theorem 4.13; Theorem 7.1 and Corollary 7.2**, opened. Local different estimates and local-to-global discriminants. Theorem 4.13 is on printed p. 51, and Corollary 7.2 on printed p. 70 in the accessed version.
- **[Ch09]** Hugo Chapdelaine (2009), *Non-abelian descent and the generalized Fermat equation*, in **Arithmetic Geometry**, Clay Mathematics Proceedings **8**, 55–68. [Publisher-hosted volume](https://www.claymath.org/wp-content/uploads/2022/03/cmip08c.pdf), **Theorem 3.2 and Remark 3.3, p. 67**, opened. Its cited original is Sybilla Beckmann (1991), *On extensions of number fields obtained by specializing branched coverings*, **Journal für die reine und angewandte Mathematik 419**, 27–53, Theorem 1.2. The original article was not separately inspected; the specialization formulation used here was verified in Chapdelaine.
- **[Stacks]** The Stacks Project, *Algebraic Curves*, **Section 53.12, Riemann–Hurwitz**, especially Lemma 53.12.2. [Tag 0C1B](https://stacks.math.columbia.edu/tag/0C1B), opened. Used for the genus and rational-map obstructions.
- **[K05]** Minhyong Kim (2005), *The motivic fundamental group of $\mathbf P^1\setminus\{0,1,\infty\}$ and the theorem of Siegel*, **Inventiones Mathematicae 161**, 629–656. [arXiv:math/0409456](https://arxiv.org/abs/math/0409456), **Introduction, pp. 1–2, and §3 of the author PDF**, opened. Only its fixed-$S$ setup and the need for the stated global-to-local dimension comparison are used.
- **[L02]** Florian Luca (2002), *The Diophantine equation $P(x)=n!$ and a result of M. Overholt*, **Glasnik Matematički 37(57)**, 269–273. [Journal PDF](https://hrcak.srce.hr/file/7833), **Proposition 1 and equation (4), p. 270**, opened. Conditional abc comparison only.
- **[Su25]** Andrew V. Sutherland (2025), *18.783 Elliptic Curves, Lecture 24: Modular forms and L-functions*, MIT, 9 December 2025. [Course PDF](https://math.mit.edu/classes/18.783/2025/LectureNotes24.pdf), **§§24.7–24.8, especially Definition 24.31**, opened. Reduction types and the semistable conductor.
- **[Si09]** Joseph H. Silverman (2009), *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics **106**, Springer. [DOI: 10.1007/978-0-387-09494-6](https://doi.org/10.1007/978-0-387-09494-6), **III §1 and VII §5**. Primary book reference supplied by the examined E3 proof; the book text was not directly opened in this session. The polynomial invariants were reconstructed, and the reduction/conductor discussion was checked in [Su25].
- **Faltings source status.** Gerd Faltings (1983), *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, **Inventiones Mathematicae 73**, 349–366, [DOI: 10.1007/BF01388432](https://doi.org/10.1007/BF01388432). The publisher metadata was opened; the original full proof was not obtained. The precise fixed-number-field finiteness statement used in the audit was checked in [DG95, p. 513] and [DGH21, Introduction]. No effective bound is attributed to it.

The failed access to Tate's original algorithm article in one subtask is not used as verified evidence. No unverified external lead supplies a premise of PRO-08-L1–L6.
