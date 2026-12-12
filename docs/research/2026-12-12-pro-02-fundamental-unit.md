# PRO-02 — Which fundamental units can have the factorial coefficient?

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> Appendix A now searches for a return independently of the predicted rank. L11 and the small dyadic and offset cases have wording corrections.

**Date:** 12 December 2026. **Status:** unconditional candidate deductions with written proofs, pending independent mathematical review; finite experiments are identified separately. **Outcome:** the Brocard–Ramanujan classification is not proved, and unconditional finiteness is not proved.

## 1. Strongest results and their scope

Write \(n!=D_n s_n^2\), with \(D_n>1\) squarefree, and let \(\eta_n>1\) generate the totally positive units of the maximal order of \(\mathbb Q(\sqrt{D_n})\). Write \(2\eta_n=x+y\sqrt{D_n}\). A Brown representation means \(n!+1=m^2\), \(m>0\), and then \(m+s_n\sqrt{D_n}=\eta_n^h\) for a unique positive integer \(h\).

### Continuation: effective classification of the short-period case

**PRO-02-L10 (§7.4):** for every \(n\ge2\) whose ordinary continued fraction \(\sqrt{D_n}\) has period at most two, \(y=2s_n\) holds exactly at \(n=4,5\), and \(xy=2s_n\) exactly at \(n=7\). The proof gives tail cutoffs 14 and 57 and does not assume the eventual exponent reduction.

L11–L13 strengthen the local limitation by realizing every mixed block assignment and every finite neighborhood of the local Brown roots in modified fields with a rough squarefree multiplier. L14–L16 classify every fixed Wilson offset and its prime-density obstruction. L17–L19 give exact capacity digit formulas and uniform slowly growing-prime estimates, reconstructing known marginal densities without a priority claim. None settles the global pointwise tail.

### PRO-02-L1 — Unconditional restrictions on the doubled-unit case

For every \(n\ge4\), the identity \(xy=2s_n\) implies

\[
n!=4u^2(u^2-1),\qquad m=2u^2-1,\qquad u=x/2\in\mathbb Z_{\ge2}.
\]

It is impossible in either of these situations:

1. \(p=n+1\) is prime and \(p\equiv3,5\pmod8\).
2. \(p=n+3\) is prime and \(p\not\equiv1,15\pmod{16}\).

In the second situation, the classes \(p\equiv7,9\pmod{16}\) are additional obstructions beyond the ordinary square test at that same prime: \(n!+1\) is a square modulo \(p\), but the required quartic has no root. Each of these additional classes gives infinitely many indices, by Dirichlet's theorem. Section 3 proves a complete criterion also for \(p=n+2\).

**What this changes:** it excludes \(h=2\) on explicitly recognizable infinite families. It does not exclude \(h=1\) there, and does not show that only finitely many \(h=2\) cases remain. Neither the supplied eventual exponent reduction nor primitivity of the unit is needed.

### PRO-02-L2 — Exact factorial local data coexist with a least maximal-order unit

For every integer \(N\ge6\), and every positive integer \(M\) whose prime divisors are at most \(N\), there are infinitely many squarefree integers \(Q>1\), all of whose prime divisors exceed \(N\), such that

\[
Q\equiv1\pmod M,\qquad N!Q+1=t^2,
\]

and

\[
\boxed{t+s_N\sqrt{D_NQ}}
\]

is the **least totally positive unit of the maximal order** of \(\mathbb Q(\sqrt{D_NQ})\). These fields have no unit of norm \(-1\). Their ordinary continued fractions have period two. In particular,

\[
v_p(N!Q)=v_p(N!)\quad(p\le N),
\]

and the square-part coefficient is exactly \(s_N\), not merely congruent to it. The arbitrary modulus \(M\) permits any prescribed finite precision at the factorial primes.

There is a corresponding doubled-unit construction for every \(N\ge8\): infinitely many integers \(R>1\), with all prime factors exceeding \(N\) and \(R\equiv1\pmod M\), satisfy \(N!R+1=t^2\), where \(t+\sqrt{N!R}\) is the square of the least totally positive maximal-order unit. Here \(R=Qa^2\), with \(Q\) squarefree and \(\gcd(a,N!)=1\).

**What this changes:** an obstruction based solely on the specified factorial-prime valuations, arbitrary finite congruence precision at those primes, exact square-part coefficient in the first case, absence of negative-norm units, and maximal-order primitivity cannot exclude these generalized representations. Extra prime factors are the missing global datum. This is **not** a counterexample to Brocard or to the actual target at \(D=D_N\): \(Q>1\), or \(R>1\), is essential. The theorem does not reproduce the entire ideal class group or every invariant of the actual field.

The unit family is classical Richaud–Degert type, covered by Yokoi [Y68, Lemma 2, p.142]. No priority is claimed for its formula or minimality. The factorial-profile and arbitrary-precision construction is proved directly, including its squarefree sieve.

### Supplied premise: reconstructed, with no numerical onset

Section 6 reconstructs the maximal-order statement

\[
\exists N_0\ \forall n\ge N_0\ \forall m>0:
\quad n!+1=m^2\Longrightarrow h\in\{1,2\}
\]

from Sander's published distribution theorem. Repository claim A6.28 itself concerns the **integer-coordinate** Pell index. The reconstruction retains the maximal-order factor of \(4\) and treats \(2\) and \(3\) separately. It extracts no value of \(N_0\). Nothing here establishes that a value cannot be extracted from stronger quantitative work.

All new deductions are AI candidates pending independent review. Exact arithmetic and independent algorithms check finite instances; they do not certify every written proof. No new claim is asserted to be Lean-formalized.

## 2. Normalization, norm sign, and the two identities

### 2.1 Definitions and small indices

For \(n\ge2\), \(n!\) is nonsquare: a prime in \((n/2,n]\) has exponent one. Thus \(D_n>1\). The case \(n=1\) is directly not Brown. For \(n\ge4\), \(m\) is odd in a Brown representation.

For squarefree \(D>1\),

\[
\mathcal O_K=
\begin{cases}
\mathbb Z[\sqrt D],&D\equiv2,3\pmod4,\\
\mathbb Z[(1+\sqrt D)/2],&D\equiv1\pmod4.
\end{cases}
\]

Totally positive means positive in **both** real embeddings. If \(\epsilon>1\) generates the units positive in the chosen embedding, then \(\eta=\epsilon\) when \(N(\epsilon)=1\), and \(\eta=\epsilon^2\) when \(N(\epsilon)=-1\). Being greater than one in one embedding is not the same as being totally positive: a negative-norm unit has a negative conjugate.

A Brown unit \(\alpha=m+s\sqrt D\) is totally positive because its conjugate is \(1/\alpha>0\). It is also the least totally positive unit of the binomial order \(\mathbb Z[s\sqrt D]\). Indeed a totally positive unit \(A+B s\sqrt D>1\) in that order has \(B\ge1\), and its size is strictly increasing with \(B\); the Brown unit has \(B=1\). This last primitivity statement does **not** imply maximal-order primitivity.

### 2.2 PRO-02-L3 — Exact coefficient comparison and square criterion

Let \(2\eta=x+y\sqrt D\), \(x,y>0\), \(x^2-Dy^2=4\). Then

\[
\eta^2=\frac{x^2-2}{2}+\frac{xy}{2}\sqrt D.
\]

Consequently

\[
h=1\Rightarrow x=2m,\ y=2s;
\qquad
h=2\Rightarrow m=(x^2-2)/2,\ xy=2s.
\]

Either identity forces \(x,y\) even. In the first case this is immediate. In the second, odd \(x\) requires odd \(y\) by the maximal-order parity conditions, making \(xy\) odd. Once \(x\) is even, squarefreeness of \(D\) in the norm equation forces \(y\) even. Thus write

\[
\eta=a+b\sqrt D,\qquad a^2-Db^2=1,\qquad\gcd(a,b)=1.
\]

Equivalently \(\gcd(x,y)=2\) in these two cases; in general \(\gcd(x,y)\mid2\). The identities become

\[
h=1:\ b=s;
\qquad h=2:\ s=2ab,\quad m=2a^2-1,\quad F=4a^2(a^2-1).
\]

The square criterion is exact without an eventual hypothesis:

\[
\boxed{2\mid h\quad\Longleftrightarrow\quad (m+1)/2\text{ is an integer square}.}
\]

For the forward implication, apply the parity argument to \(\gamma=\eta^{h/2}\), obtaining \(\gamma=a+b\sqrt D\) and \(m=2a^2-1\). Conversely, if \((m+1)/2=a^2\), then

\[
F=4a^2(a^2-1)=Ds^2.
\]

The integer \(a^2-1\) has squarefree part \(D\), so \(a^2-1=Db^2\), \(b>0\), and \(s=2ab\). The totally positive unit \(a+b\sqrt D\) squares to \(\alpha\), so \(h\) is even. Under \(h\le2\), this is precisely the supplied “\(h=2\) if and only if” assertion.

The opposite half-neighbor \((m-1)/2\) concerns a norm-\(-1\) square root. It must not be interchanged with the positive-norm criterion.

### 2.3 Required controls

| \(n\) | \(D_n\) | \(s_n\) | Least totally positive maximal unit \(\eta_n\) | Outcome |
|---|---:|---:|---|---|
| 4 | 6 | 2 | \(5+2\sqrt6\) | \(m=5,\ h=1\) |
| 5 | 30 | 2 | \(11+2\sqrt{30}\) | \(m=11,\ h=1\) |
| 6 | 5 | 12 | \((3+\sqrt5)/2\) | \(721\) is nonsquare |
| 7 | 35 | 12 | \(6+\sqrt{35}\) | \(m=71,\ h=2\) |

In particular,

\[
(6+\sqrt{35})^2=71+12\sqrt{35}=71+\sqrt{7!}.
\]

At \(n=6\), the least unit positive in one embedding is \((1+\sqrt5)/2\), of norm \(-1\); its square is the displayed totally positive unit. The cube of that totally positive unit is \(9+4\sqrt5\), the least integer-coordinate positive-norm unit. The sixth power of the maximal-order totally positive unit is \(161+72\sqrt5=161+6\sqrt{720}\), the least unit of the binomial order. Thus an integer-coordinate return index \(2\) corresponds here to maximal-order return index \(6\), and the binomial coefficient is \(6\), not \(1\).

### 2.4 PRO-02-L6 — Negative-norm units in factorial fields

For every \(n\ge7\), \(\mathbb Q(\sqrt{D_n})\) has no unit of norm \(-1\). The same holds for \(n=3,4,5\).

Erdős [E35, §15, p.491] gives, for every \(n\ge7\), a prime \(p\equiv3\pmod4\) with \(n/2<p\le n\). Its factorial valuation is one, hence \(p\mid D_n\). A maximal-order norm-\(-1\) unit would satisfy \(X^2-D_nY^2=-4\), giving \(X^2\equiv-4\pmod p\), a contradiction. For \(n=3,4,5\), use \(p=3\mid D_n\). At \(n=2,6\), the kernels are \(2,5\), and negative-norm units exist.

This verifies the sign distinction unconditionally and extends the repository's integer-coordinate observation A6.15 to the maximal order. It does not force the positive-norm fundamental coefficient to miss the factorial coefficient.

## 3. Proof of PRO-02-L1: the first three Wilson offsets

Let \(p\ge5\) be prime and \(P(U)=4U^4-4U^2\). For \(d=1,2,3\), let \(T_d(p)\) mean that \(P(u)\equiv(p-d)!\pmod p\) has a root in \(\mathbb F_p\). Wilson's theorem gives

\[
(p-d)!\equiv\frac{(-1)^d}{(d-1)!}\pmod p.
\]

The complete criteria are:

| Offset | Necessary and sufficient local condition |
|---|---|
| \(d=1\) | \(p\equiv1,7\pmod8\) |
| \(d=2,\ p\equiv3,5\pmod8\) | No root |
| \(d=2,\ p\equiv7\pmod8\) | A root always exists |
| \(d=2,\ p\equiv1\pmod8\) | \(2^{(p-1)/4}\equiv(-1)^{(p-1)/8}\pmod p\) |
| \(d=3\) | \(p\equiv1,15\pmod{16}\) |

A root is not sufficient for a factorial solution or for maximal-order primitivity.

**Offset one.** The equation is \(P(u)=-1\), or \((2u^2-1)^2=0\). Thus \(u^2=1/2\), soluble exactly when \((2/p)=1\), equivalently \(p\equiv1,7\pmod8\).

**Offset three.** The equation is \(P(u)=-1/2\). With \(v=2u\), it becomes

\[
v^4-4v^2+2=0.
\]

Choose a root \(z\) of \(Z^2-vZ+1\) in \(\mathbb F_{p^2}\). Then \(z+z^{-1}=v\), and

\[
z^4+z^{-4}=(v^2-2)^2-2=0.
\]

Consequently \(z^8=-1\), so \(z\) has exact order \(16\). Frobenius fixes \(v\), and permutes \(z,z^{-1}\). Hence \(z^p=z\) or \(z^{-1}\), forcing \(p\equiv\pm1\pmod{16}\). Conversely, an element of order \(16\) in \(\mathbb F_p^\times\), or in the cyclic norm-one subgroup of \(\mathbb F_{p^2}^\times\), supplies \(v=z+z^{-1}\in\mathbb F_p\) in the respective classes. Set \(u=v/2\).

**Offset two.** Here \((2u^2-1)^2=2\), so first \((2/p)=1\) is necessary. Choose \(r^2=2\). The possible values of \(u^2\) are

\[
A=(1+r)/2,\qquad B=(1-r)/2,\qquad AB=-1/4.
\]

For \(p\equiv7\pmod8\), \(-1\) is a nonsquare, so exactly one of \(A,B\) is a square. For \(p\equiv1\pmod8\), their quadratic characters agree. Put \(C=(2+r)/4,\ E=(2-r)/4\). Their product \(1/8\) is a square, and \(A=rC\). The offset-three result says \(C,E\) are both squares for \(p\equiv1\pmod{16}\) and both nonsquares for \(p\equiv9\pmod{16}\). Therefore

\[
\left(\frac C p\right)=(-1)^{(p-1)/8},\qquad
\left(\frac r p\right)\equiv2^{(p-1)/4}\pmod p,
\]

which gives the criterion. All these quantities are nonzero for \(p\ge5\).

For actual \(n=p-d\ge4\), L3 makes these obstructions necessary for the \(h=2\) identity. At \(d=3\), the ordinary condition \(m^2\equiv1/2\pmod p\) passes in the classes \(p\equiv7,9\pmod{16}\). Dirichlet [D37] proves infinitude of the indicated classes. The factorial hypothesis is used specifically in Wilson's residue, so the proof does not reject arbitrary \(F=t^2-1\).

For \(p=n+1\), an actual Brown index additionally requires \(p^2\mid n!+1\), since \(p\mid m\). The quartic condition supplements this familiar Wilson-prime restriction.

## 4. Maximal orders, intermediate orders, and local returns

### 4.1 Precisely when the generator is integral

If \(D\not\equiv1\pmod4\), integrality is automatic. If \(D\equiv1\pmod8\), odd \(x,y\) would give \(x^2-Dy^2\equiv0\pmod8\), contradicting \(4\). A strictly half-integral generator can occur only for \(D\equiv5\pmod8\); that residue class is not sufficient.

Let \(\epsilon_0=A+B\sqrt D\) be the least totally positive unit in \(\mathbb Z[\sqrt D]\). The index of that positive unit group in the maximal-order positive unit group is \(1\) or \(3\). In the only nontrivial case, reduction modulo \(2\mathcal O_K\) gives \(\mathbb F_4^\times\), of order \(3\); being in \(\mathbb Z[\sqrt D]=\mathbb Z+2\mathcal O_K\) means scalar reduction. For \(D\equiv1\pmod8\), the quotient ring is \(\mathbb F_2\times\mathbb F_2\), with trivial unit group.

An exact algorithmic criterion follows. The maximal generator is nonintegral if and only if there are positive odd integers \(X,Y\) with

\[
X^2-DY^2=4,\qquad X^3-3X=2A,\qquad Y(X^2-1)=2B.
\]

Then \(\eta=(X+Y\sqrt D)/2\) and \(\eta^3=\epsilon_0\); otherwise \(\eta=\epsilon_0\). The cubic is strictly increasing for \(X\ge2\), so exact integer search decides the alternative. Appendix A uses this criterion and independently checks the answer by exhaustive maximal-order coordinates.

For half-integral \(\eta\), both \(\eta,\eta^2\) are half-integral, whereas

\[
\eta^3=A+B\sqrt D,\qquad
A=\frac{x(x^2-3)}2,\quad B=\frac{y(x^2-1)}2.
\]

Its integer-coordinate powers are exactly the multiples of three. Thus half-integral generators exclude both requested identities directly, and exclude all sufficiently large Brown representations once L8 is applied.

### 4.2 Every suborder inside the maximal order

Every order is \(\mathcal O_f=\mathbb Z+f\mathcal O_K\), of index \(f\) in \(\mathcal O_K\). If \(\eta^k=(x_k+y_k\sqrt D)/2\), then

\[
\eta^k\in\mathcal O_f\Longleftrightarrow
\begin{cases}
f\mid y_k/2,&D\equiv2,3\pmod4,\\
f\mid y_k,&D\equiv1\pmod4.
\end{cases}
\]

In particular the conductor of the binomial order \(\mathbb Z[s\sqrt D]\) is

\[
f_B=s\quad(D\equiv2,3\pmod4),\qquad
f_B=2s\quad(D\equiv1\pmod4).
\]

Let \(r(f)\) be the least positive exponent returning to \(\mathcal O_f\). The returning exponents form a subgroup of \(\mathbb Z\), so

\[
f\mid g\Rightarrow r(f)\mid r(g),\qquad
r(f)=\operatorname{lcm}_{p^j\parallel f}r(p^j).
\]

For a Brown unit, binomial primitivity gives \(r(f_B)=h\). Every intermediate order has conductor \(f\mid f_B\). For \(h=1\), all its return indices are one. For \(h=2\), its index is one precisely when it contains \(\eta\), and otherwise two. In integral coordinates \(\eta=a+b\sqrt D\), the test is \(f\mid b\) or \(f\mid2b\), according to the two cases above. This covers all intermediate orders, including their dyadic conductor changes.

These are **scalar returns**, not necessarily returns to \(1\) in a ray-unit group. In the \(h=2\) case, an odd prime \(p\mid a\) gives
\(\eta^2\equiv-1\pmod{p^{v_p(a)}\mathcal O_K}\).
The scalar return is \(2\), but the order before returning to \(1\) is \(4\). At \(p\mid b\), scalar return is already \(1\), although the residue can be \(-1\). The known solution \(\eta=6+\sqrt{35}\) at \(p=3\) is a control. A ray-class formulation must retain this scalar/sign quotient.

### 4.3 PRO-02-L4 — Exact dyadic return laws

For an integral norm-one unit \(\eta=a+b\sqrt D\), write \(\eta^k=a_k+b_k\sqrt D\). Then

\[
v_2(b_k)=
\begin{cases}
v_2(b)+v_2(k),&a\text{ odd},\\
0,&a\text{ even},\ k\text{ odd},\\
v_2(a)+v_2(k),&a\text{ even},\ k\text{ even}.
\end{cases}
\]

For odd \(k\), \(b_k/b\) is odd by its recurrence with trace \(2a\). If \(a\) is odd, every \(a_k\) is odd and \(b_{2k}=2a_kb_k\) adds exactly one valuation at each doubling. If \(a\) is even, \(b\) is odd; for odd \(k\), the linear term of the Chebyshev polynomial \(a_k=T_k(a)\) is \(\pm ka\) and its remaining terms have degree at least three. Thus \(v_2(a_k)=v_2(a)\). The first doubling adds \(1+v_2(a)\), and subsequent doublings add one.

When \(D\equiv2,3\pmod4\), this gives

\[
r(2^j)=
\begin{cases}
2^{\max(0,j-v_2(b))},&a\text{ odd},\\
1,&a\text{ even},\ j=0,\\
2^{\max(1,j-v_2(a))},&a\text{ even},\ j\ge1.
\end{cases}
\]

For \(D\equiv1\pmod4\) and integral \(\eta\), replace \(j\) in these expressions by \(\max(0,j-1)\), because the maximal-order coefficient is \(y_k=2b_k\).

For half-integral \(\eta\), use its cube \(A+B\sqrt D\) above. Here \(A\) is odd and \(v_2(B)=v_2(x^2-1)-1\ge2\). Thus

\[
r(1)=1,\qquad r(2^j)=3\,2^{\max(0,j-1-v_2(B))}\quad(j\ge1).
\]

There is no uniform ceiling on the initial return depth merely because the unit is primitive. Section 5 produces actual maximal-order primitive units with prescribed large depths.

## 5. Proof of PRO-02-L2: primitive units with factorial local data

### 5.1 PRO-02-L5 — A classical period-two family, with a direct maximal-order proof

Fix \(B\ge1,\ K>1\), and suppose \(D=K(B^2K+1)\) is squarefree. Set

\[
a=2B^2K+1,\qquad b=2B,\qquad\eta=a+b\sqrt D.
\]

Then \(\eta\) is the least totally positive unit of the maximal order, and the field has no norm-\(-1\) unit.

**Norm and integer-coordinate minimality.** Expansion gives \(a^2-Db^2=1\). For every integer \(0<z<2B\),

\[
(BKz)^2<Dz^2+1<(BKz+1)^2.
\]

The first gap is \(Kz^2+1>0\); the second is \(Kz(2B-z)>0\). Thus no integer-coordinate positive-norm unit has a smaller coefficient. Unit size is strictly increasing with its positive coefficient.

The continued fraction is exactly

\[
\sqrt D=[BK;\overline{2B,2BK}].
\]

Its complete-quotient states alternate denominators \(K,1\) with numerator shift \(BK\). Since \(K>1\), the period is two. The first convergent after \(BK\) is \(a/b\). Arbitrarily deep coefficients therefore occur at a period-two first return. The excluded value \(K=1\) has period one and permits a negative-norm root.

**Maximal-order minimality.** If the integer-coordinate generator were not maximal-order primitive, §4.1 gives \(\eta=\xi^3\), where \(\xi=(X+Y\sqrt D)/2\), \(X,Y\) positive odd integers. Coefficient comparison implies

\[
4B=Y(X^2-1),\qquad D=(X^2-4)/Y^2\le4B-3.
\]

But \(K\ge2\) gives \(D\ge4B^2+2>4B-3\), a contradiction. This covers \(D\equiv5\pmod8\); maximal-order primitivity has not been inferred from binomial primitivity.

**Absence of norm \(-1\).** If a negative-norm unit existed, its positive generator would square to \(\eta\). A half-integral norm-\(-1\) unit of odd trace \(X\) has rational coefficient \((X^2+2)/2\) after squaring, which is not an integer. The root must therefore be \(c+d\sqrt D\). Then \(a=2c^2+1\), so \(c^2=B^2K\), impossible because \(K>1\) is squarefree.

This is the specialization \(D=z^2+r,\ z=BK,\ r=K\), of [Y68, Lemma 2]. The elementary proof makes the exact primitivity and norm-sign requirements independently checkable.

### 5.2 The factorial-profile construction, including arbitrary precision

Fix \(N\ge6\), write \(N!=D_Ns_N^2\), and put \(B=s_N/2\). Since \(v_2(N!)\ge4\), \(B\) is even. Define

\[
g(K)=K(B^2K+1),\qquad a(K)=2B^2K+1.
\]

Let \(M\ge1\) have all prime factors at most \(N\), and set

\[
L=\operatorname{lcm}\bigl(\operatorname{rad}(N!)^2,D_NM\bigr).
\]

We construct one residue class modulo \(L\) with \(g(K)\equiv D_N\pmod L\).

For each \(p\le N\), if \(p\mid B\), start with \(K\equiv D_N\pmod p\). Then \(g(K)\equiv K\), and \(g'(K)=1+2B^2K\equiv1\pmod p\). If \(p\nmid B\), then \(p\) is odd and \(v_p(N!)=1\), so \(p\mid D_N\); start with \(K\equiv0\pmod p\), again with derivative one. This includes \(p=2\) in the first case.

The expansion

\[
g(K+cp^j)\equiv g(K)+cp^jg'(K)\pmod{p^{j+1}}
\]

gives a unique lift at each stage. The Chinese remainder theorem combines the lifts into \(K\equiv K_0\pmod L\). Since \(p^2\mid L\) for every \(p\le N\),

\[
v_p(g(K))=v_p(D_N)\in\{0,1\}\quad(p\le N).
\]

The factors \(K\) and \(B^2K+1\) are coprime. Section 5.4 shows that infinitely many \(K>1\) in this progression make both squarefree. Then \(D=g(K)\) is squarefree and \(D=D_NQ\), where \(Q\) is squarefree with no prime factor at most \(N\). Moreover \(D_NM\mid D-D_N\), hence \(Q\equiv1\pmod M\). Arbitrarily large \(K\) ensure \(Q>1\).

By L5, \(\eta=a(K)+2B\sqrt D\) is least maximal totally positive, with no negative-norm unit. Because \(2B=s_N\),

\[
a(K)^2-1=Ds_N^2=N!Q.
\]

This proves the first assertion of L2 with \(t=a(K)\).

### 5.3 The doubled-unit counterpart

For \(N\ge8\), put \(B=s_N/4\), again even, and replace the lifted polynomial by

\[
H_2(K)=g(K)a(K)^2.
\]

At the same initial residues,

\[
H_2'(K)=a(K)\bigl(1+8B^2g(K)\bigr)\equiv1\pmod p,
\qquad a(K)\equiv1\pmod p.
\]

Lift \(H_2(K)\equiv D_N\pmod L\), with the same definition of \(L\). The local valuations of \(g(K)\) still match \(D_N\), and \(\gcd(a(K),N!)=1\). Apply the same sieve to obtain \(D=g(K)=D_NQ\).

The least unit is \(\eta=a+2B\sqrt D\), and

\[
\eta^2=(2a^2-1)+(4Ba)\sqrt D=t+(s_Na)\sqrt D,
\]

so \(t^2-1=N!Qa^2\). Set \(R=Qa^2\). Every prime divisor of \(R\) exceeds \(N\), and \(D_NM\mid H_2(K)-D_N\) gives \(R\equiv1\pmod M\).

This matches every factorial-prime depth, but its global square-part coefficient is \(s_Na\), not \(s_N\), and \(R\) is generally not squarefree. That distinction is essential. For a fixed exact coefficient \(s_N\), \(xy=2s_N\) has only finitely many factor pairs, hence finitely many possible \(D=(x^2-4)/y^2\); an infinite family preserving that numerical coefficient in the second case would be impossible.

### 5.4 Elementary squarefree sieve in the fixed progression

Here \(B,L,K_0\) are fixed; no estimate uniform in \(N,M\) is asserted. Write \(K=K_0+Lj\), \(1\le j\le X\), increasing the starting point if needed. Every \(p\mid L\) is already controlled so \(p^2\nmid g(K)\). If \(p\nmid L\), then \(p>N\), \(p\nmid B\), and exactly two distinct classes \(j\pmod{p^2}\) make one of the two linear factors divisible by \(p^2\).

For fixed \(Y\) containing all primes dividing \(L\), CRT counts the inputs avoiding squares for \(p\le Y\) as

\[
Xc_Y+O_{B,L,Y}(1),\qquad
c_Y=\prod_{\substack{p\le Y\\p\nmid L}}\left(1-\frac2{p^2}\right).
\]

The products decrease to \(c>0\), since \(\sum_p p^{-2}\) converges and no factor vanishes. A bad square with \(p>Y\) divides one of two positive linear functions of \(j\), each \(O_{B,L}(X)\), so \(p=O_{B,L}(\sqrt X)\). At most \(2(X/p^2+1)\) inputs are bad for each such \(p\). The total tail is at most

\[
2X\sum_{r>Y}r^{-2}+O_{B,L}(\sqrt X)
\le\frac{2X}{Y-1}+O_{B,L}(\sqrt X).
\]

Choose fixed \(Y\) with \(2/(Y-1)<c/2\), then let \(X\to\infty\). A positive proportion remains. No theorem about squarefree values of irreducible quadratics or unproved hypothesis is needed.

### 5.5 Concrete controls and exact limitation

At \(N=6\), take \(B=6,\ K=55\). Then

\[
D=108955=5\cdot21791,\qquad3961^2-1=6!\cdot21791,
\]

and \(3961+12\sqrt{108955}\) is least maximal totally positive. The surplus is \(21791=7\cdot11\cdot283\), outside the factorial support.

A precision control uses \(M=21600,\ K=107105\):

\[
D=412973424005\equiv5\pmod8,\qquad
Q=82594684801\equiv1\pmod{21600},
\]

\[
7711561^2-1=6!Q,\qquad \eta=7711561+12\sqrt D.
\]

This generator is integral despite \(D\equiv5\pmod8\). Both exact continued fractions with the maximal-order correction and exhaustive half-integral-coordinate enumeration confirm its minimality.

The global assertion \(Q=1\), equivalently absence of extra primes in \(D\), has not been recovered by these local arguments.

## 6. Reconstructing the eventual maximal-order exponent reduction

### 6.1 PRO-02-L7 — Exact odd-block restriction

Let \(\eta=(x+y\sqrt D)/2>1\) be any totally positive maximal-order unit, not necessarily primitive, and suppose \(\eta^h=m+s\sqrt D\), \(m^2-1=F=n!\). Put

\[
\delta=x^2-4=Dy^2,\quad A=\delta/4\ge5/4,\qquad
U_0=0,\ U_1=1,\ U_{j+2}=xU_{j+1}-U_j.
\]

Coefficient comparison and the geometric sum give

\[
2s=yU_h,\qquad F=AU_h^2,\qquad F\ge A^h.
\]

For the inequality, \(U_h=\eta^{h-1}+\eta^{h-3}+\cdots+\eta^{-(h-1)}\ge\eta^{h-1}\), and \(\eta>\sqrt A\); \(h=1\) is equality.

Define the complete odd-valuation blocks outside \(2,3\):

\[
O_5(n)=\prod_{\substack{p\ge5\\e_p=v_p(n!)\text{ odd}}}p^{e_p}.
\]

If \(e_p\) is odd, then \(p\mid\delta\). For this ramified Lucas sequence,

\[
v_p(U_h)=v_p(h)\qquad(p\ge5,\ p\mid\delta).
\]

This is the specialization \(a=x,b=-1\) of Sanna [S16, Corollary 1.7, p.119]. It also follows directly from

\[
2^{h-1}U_h=\sum_j\binom h{2j+1}x^{h-2j-1}\delta^j.
\]

For \(p\nmid h\), reduction modulo \(p\) is nonzero. For \(h=p\ge5\), the first term has valuation one and all remaining terms have valuation at least two. The identity \(U_{ab}(x)=U_a(\operatorname{Tr}(\eta^b))U_b(x)\), with new discriminant \(\delta U_b(x)^2\), iterates these facts to arbitrary \(h\).

Thus \(e_p=v_p(\delta)+2v_p(h)\), and multiplication of distinct prime-power blocks gives

\[
\boxed{O_5(n)\mid\delta h^2=4Ah^2},\qquad
\boxed{O_5(n)^h\le(4h^2)^hF}. \tag{6.1}
\]

The factor \(4\) matters when \(A\) is not integral. A6.23 uses a different, integer-coordinate normalization; its factor cannot simply be copied.

At \(3\mid\delta\), the exact exception is

\[
v_3(U_h)=
\begin{cases}
0,&3\nmid h,\\
v_3(x^2-1)+v_3(h)-1,&3\mid h.
\end{cases}
\]

The first return \(U_3=x^2-1\) can be unusually deep. For example trace \(x=8\) gives \(U_3=63\), of 3-adic valuation two. Omitting \(3\) from \(O_5\) is substantive. The dyadic cases were treated in §4.3.

### 6.2 PRO-02-L8 — Three fixed prime bands suffice

The published analytic input is Sander [S92, Theorem 3, p.14]. For fixed \(J\), \(0<\sigma_j\le1\), \(2\le P\le X^{1/J}\), it counts primes with \(\{X/p^j\}<\sigma_j\), \(1\le j\le J\), with main term \((\prod_j\sigma_j)\pi(P)\) and error

\[
O\!\left(P^{1-c\Lambda(P,X)}
+P^{(J+2)/2+\varepsilon}X^{-1/2}\right)(\log X)^{4J},
\qquad
\Lambda(P,X)=\left(\frac{\log P}{\log X}\right)^2.
\]

The constants may depend on the fixed parameters. The theorem statement was read in indexed original journal text; direct full-PDF retrieval failed in this session. Its proof is not reproduced here.

Set \(X=n/2\) and use only these three bands:

| \(J\) | Lower exponent \(a\) | Upper exponent \(b\) | Band |
|---:|---:|---:|---|
| 1 | \(51/100\) | \(99/100\) | \(n^{.51}<p\le n^{.99}\) |
| 2 | \(34/100\) | \(49/100\) | \(n^{.34}<p\le n^{.49}\) |
| 3 | \(26/100\) | \(33/100\) | \(n^{.26}<p\le n^{.33}\) |

On each band, \(1/(J+1)<a<b<1/J\), so Legendre's valuation has exactly \(J\) summands. The parity of \(\lfloor n/p^j\rfloor\) equals the indicator of \(\{X/p^j\}\ge1/2\). Exactly half the \(2^J\) half-open boxes give odd total parity. Inclusion-exclusion of Sander's anchored boxes counts that predicate with main term \(\pi(P)/2\).

Both errors save a fixed positive power uniformly for \(n^a\le P\le n^b\). For the second error, the correct relative exponent condition is \(b(J/2+\varepsilon)<1/2\). With \(\varepsilon=1/1000\), the positive margins are respectively \(401/100000,\ 951/100000,\ 467/100000\). The first error saves a power because \(\Lambda(P,n/2)\) is bounded away from zero.

The count below the lower endpoint concerns a truncated \(J\)-term predicate. Subtract that endpoint; do not identify the predicate with the full factorial valuation outside the band. Partial summation with weight \(\log p/p\) and the prime number theorem gives

\[
\sum_{\substack{n^a<p\le n^b\\e_p\text{ odd}}}\frac{\log p}{p}
=\left(\frac{b-a}{2}+o(1)\right)\log n.
\]

A uniform counting error \(O(Pn^{-\rho})\) contributes \(O(n^{-\rho}\log^2n)=o(\log n)\). Replacing \(e_p\) by \(n/p\) costs

\[
O\!\left(n\sum_{p>n^a}\frac{\log p}{p^2}+\theta(n^b)\right)
=O(n^{1-a}\log n+n^b)=o(n\log n).
\]

The total band length is \(7/10\). Since \(\log(n!)\sim n\log n\),

\[
\log O_5(n)\ge\left(\frac7{20}-o(1)\right)\log F. \tag{6.2}
\]

There is no moving dimension or assumed independence here. Only three fixed-dimensional applications of the published theorem are used.

By \(F\ge A^h\) and \(A\ge5/4\), \(h\le\log F/\log(5/4)\). Thus \(\log h=o(\log F)\) uniformly over all candidate Brown representations. Equation (6.1) yields

\[
\log A\ge\log O_5(n)-2\log h-\log4
\ge\left(\frac7{20}-o(1)\right)\log F.
\]

Eventually this exceeds \((1/3)\log F\), contradicting \(F\ge A^h\) whenever \(h\ge3\). This proves the eventual maximal-order reduction as a written unconditional deduction from [S92]. No numerical onset is inferred.

### 6.3 Exact finite certificates

Define

\[
x_0(D)=
\begin{cases}
\lceil\sqrt{D+4}\rceil,&D\equiv5\pmod8,\\
2\lceil\sqrt{D+1}\rceil,&D\not\equiv5\pmod8.
\end{cases}
\]

Every maximal-order totally positive unit \(\eta>1\) has trace at least \(x_0(D)\): in the first case \(y\ge1\), and otherwise both coordinates are even, so \(y\ge2\). Let

\[
C_0=2,\quad C_1=x_0(D),\quad C_{j+1}=x_0(D)C_j-C_{j-1},
\]

and let \(H\) be the largest \(j\ge0\) with \(C_j^2\le4(F+1)\). The trace of the \(j\)-th power is increasing with the positive initial trace, hence every Brown exponent satisfies \(h\le H\). Test each \(3\le h\le H\) against (6.1) using integers only. If none survives, any Brown representation must have \(h\le2\).

A simpler sufficient certificate is

\[
O_5(n)^3>64H^6F,
\]

because an \(h\ge3\) would give \(O_5(n)\le4h^2F^{1/h}\le4H^2F^{1/3}\).

Appendix C certifies the exponent restriction at 783 of the 997 indices \(4\le n\le1000\); 214 are undecided. This is not a classification of Brown indices, not a new exclusion range, and not a numerical onset for L8.

## 7. Direct coefficient routes, estimate directions, and failures

### 7.1 PRO-02-L9 — An unconditional capacity condition for \(h=2\)

Suppose \(F=4a^2(a^2-1)\). If an odd prime \(p\mid a\), then

\[
e_p=v_p(F)\text{ is even},\quad v_p(a)=e_p/2,\quad
\left(\frac{-D_n}{p}\right)=1.
\]

The character condition follows from \(a^2-D_nb^2=1\) and \(p\nmid b\). At \(2\mid a\), \(e_2=2+2v_2(a)\); the compatible kernel residues are \(D_n\equiv3\pmod8\) for \(e_2=4\), and \(D_n\equiv7\pmod8\) for \(e_2\ge6\).

Let \(K_n\) be the product of \(p^{e_p/2}\) over the eligible odd primes, including \(2^{(e_2-2)/2}\) only when \(e_2\) is even and the dyadic condition holds. Every prime factor of \(a\) comes from an eligible complete block, so

\[
a\mid K_n,\qquad
\boxed{4K_n^2(K_n^2-1)\ge n!}. \tag{7.1}
\]

This is necessary, not a construction of \(a\). The parity-only version already occurs in A6.19; related refinements occur in N4.26/N4.28 and the local input of A9.35. No novelty is claimed, and exploratory scans of this route are not used as evidence here.

**First gap:** showing that the eligible product is uniformly too small requires information about \((-D_n/p)\) for a moving factorial kernel. A heuristic that approximately half the eligible primes have either sign is not a pointwise theorem. Exponent-parity half-mass alone sits at the \(h=2\) size boundary and does not determine the needed margin.

### 7.2 Regulator estimates: which direction would suffice?

Set \(R_n^+=\log\eta_n\) and

\[
L_n=\log\bigl(\sqrt{n!+1}+\sqrt{n!}\bigr)
=\tfrac12\log(n!)+\log2+O(1/n!).
\]

For a Brown index, \(hR_n^+=L_n\). Thus the targets are the exact equalities \(R_n^+=L_n\) and \(R_n^+=L_n/2\).

- A proved lower bound \(R_n^+>L_n\) is an overshoot certificate, excluding all positive exponents.
- An explicit totally positive unit \(1<\beta<e^{L_n}\) excludes \(h=1\).
- An explicit totally positive unit \(1<\beta<e^{L_n/2}\) excludes both \(h=1,2\). Combining this with L8 excludes Brown indices only beyond L8's unspecified onset.
- A generic regulator upper bound, or a typical-field lower bound, does not establish an exact coefficient mismatch for every factorial field.

The special discriminants have \(\log D_n\sim n\log2\). To see this, split primes above \(\sqrt n\) into intervals \(n/(k+1)<p\le n/k\), where the exponent is \(k\), and apply the prime number theorem to finitely many odd \(k\). The remainder after truncating at \(k=K\) has logarithmic prime mass \(O(n/K)+O(\sqrt n)\). Letting \(K\to\infty\) gives \(\sum_{k\text{ odd}}(1/k-1/(k+1))=\log2\). This makes the discriminant exponentially large in \(n\), but does not force the regulator to exceed the target of order \(n\log n\).

The pointwise principal-ideal packing argument A9.32 needs a non-conjugation-invariant principal ideal with suitably small norm. A small split prime need not give a principal prime ideal; ramified ideals are conjugation invariant and do not meet that hypothesis. The stronger coefficient-depth conclusions A9.33–35 assume ordinary abc and are not unconditional inputs here.

### 7.3 Why the remaining generic approaches fail

**A universal first-return depth ceiling.** L2 constructs period-two maximal fundamental units with arbitrarily prescribed factorial-prime depths, even with no negative-norm units. Hence a depth ceiling derived from primitivity or continued-fraction period alone is false. A statement using the exact factorial squarefree kernel is not refuted, but that extra hypothesis must do real work.

**Order return replaced by ray return.** The \(n=7,\ p=3\) control has scalar return two and ray order four. Losing the scalar quotient creates a false obstruction.

**Conductor profiles alone.** A6.75–78 show that complete prime-power scalar returns determine the mixed-conductor profile through least common multiples. Recombining those same data does not supply an independent missing condition. L2 supplies actual global primitive units realizing arbitrarily precise internal factorial data, beyond compatible local models.

**Pell geometry without factorial support.** For every integer \(t>1\), \(F=t^2-1\) has the binomial-order fundamental unit \(t+\sqrt F\). The maximal exponent can exceed two: \(F=80,\ t=9,\ D=5\) gives exponent three. For \(t=2u^2-1\), \(F=4u^2(u^2-1)\) realizes the quartic identically. Factorial input enters L1 through Wilson and L8 through exponent distribution; neither input is available for arbitrary \(t\).

**A fixed list of outside primes.** These supply effective individual obstructions, but the infinite families in §3 do not cover every sufficiently large \(n\). A growing-window coverage theorem would be an additional assertion requiring proof.

### 7.4 PRO-02-L10 — Complete classification of the two identities at period at most two

Let \(n\ge2\), write \(n!=D_n s_n^2\), and let \(2\eta_n=x+y\sqrt{D_n}\) be the least totally positive maximal-order unit. Let \(\ell_n\) be the length of the ordinary simple-continued-fraction period of \(\sqrt{D_n}\). If \(\ell_n\le2\), then

\[
y=2s_n\quad\Longleftrightarrow\quad n\in\{4,5\},
\qquad
xy=2s_n\quad\Longleftrightarrow\quad n=7.
\]

These are unconditional equivalences within the specified period class. They do not use the eventual exponent reduction. In particular, an additional Brown representation with \(h=1\) or \(h=2\) must have period greater than two. The assertion does not exclude arbitrary higher powers at every factorial index: no effective onset for the general reduction \(h\le2\) has been supplied.

**Proof of the effective tail.** Put \(a_0=\lfloor\sqrt D\rfloor\), \(r=D-a_0^2\). The first continued-fraction state is \((a_0,r,\lfloor2a_0/r\rfloor)\). Period one means \(r=1\); period two means \(r>1\) and \(r\mid2a_0\). In both cases the least integral-coordinate norm-one unit is

\[
\epsilon_0=a+b\sqrt D,
\qquad b=\frac{2a_0}{r},\quad a=a_0b+1.
\]

For period one this is the square of \(a_0+\sqrt D\). Directly, the displayed pair has norm one; for any integer \(0<v<b\),

\[
(a_0v)^2<Dv^2+1<(a_0v+1)^2,
\]

because \(rv<2a_0\). Thus no smaller positive integral coefficient is possible. In particular,

\[
b<2\sqrt D,\qquad a<2D.
\]

Both target identities force the maximal generator to have integral coordinates by L3, so in these cases it equals \(\epsilon_0\). Therefore

\[
h=1\Longrightarrow n!=Db^2<4D^2,
\qquad
h=2\Longrightarrow n!=4a^2Db^2<64D^4. \tag{7.2}
\]

The actual factorial kernels have the elementary upper bounds

\[
D_{2m}=\operatorname{sf}\binom{2m}{m}\le\binom{2m}{m}<2^{2m},
\]

\[
D_{2m+1}=\operatorname{sf}\left((2m+1)\binom{2m}{m}\right)
\le(2m+1)\binom{2m}{m}<(2m+1)2^{2m},
\]

where \(\operatorname{sf}\) denotes the squarefree kernel. These follow from extracting the square \((m!)^2\) from the factorial. In particular \(D_n<n2^{n-1}\) for \(n\ge2\). Consequently (7.2) requires

\[
h=1:\quad n!<n^2 4^n,
\qquad
h=2:\quad n!<4n^4 16^n. \tag{7.3}
\]

But \(14!=87178291200>52613349376=14^2 4^{14}\), and

\[
\begin{aligned}
57!&=40526919504877216755680601905432322134980384796226602145184481280000000000000,\\
4\cdot57^4\cdot16^{57}&=18213710334616884532681267579238035738274839690334893161670540217237398093824.
\end{aligned}
\]

The first ratio in (7.3) grows by \(n^2/[4(n+1)]>1\) when increasing \(n\) by one, for \(n\ge14\). The second grows by \(n^4/[16(n+1)^3]>1\), for \(n\ge57\). Each factor increases with \(n\); alternatively, \(n+1\le2n\) gives the first inequality on that range, and \(n+1\le(58/57)n\) gives the second. Hence \(h=1\) is excluded for every \(n\ge14\) in this period class, and \(h=2\) for every \(n\ge57\).

**Exact finite completion.** Appendix E independently computes factorial kernels by Legendre valuations and incremental factorization, and checks period at most two by the divisibility criterion and direct continued-fraction states. For all 55 indices \(2\le n\le56\), the period-at-most-two indices are exactly

\[
\{2,3,4,5,6,7,12,18,23,26\}.
\]

At these ten indices, the maximal generator is compared by exact cubic correction and exhaustive maximal-order coefficient search. Direct integer square-root and power checks independently give precisely \((n,h)=(4,1),(5,1),(7,2)\) for the two identities. This finite arithmetic completes the stated equivalences. The full code, exact output, and row hash are included; no floating-point comparison is used.

**Role of the factorial hypothesis.** The period bound alone does not contradict Pell geometry: the negative controls use 100 squarefree values \(D=a_0^2+2\), where the period-two unit is \(a_0^2+1+a_0\sqrt D\). Both \(F_1=Db^2=a^2-1\) and \(F_2=4a^2Db^2=(2a^2-1)^2-1\) satisfy the relevant Pell identities. What excludes the actual large factorial targets is the special relation \(D_n<n2^{n-1}\), compared with factorial growth. The rough-cofactor constructions have no such bound with their fixed \(N\) and increasing \(Q\).

**Comparison and status.** This is an elementary bounded-period consequence of the normalization and classical unit formulas; no priority claim is made. It supplies an effective exclusion of one field class, not an effective cutoff for all fields or all Brown exponents. The written argument was reviewed independently by another AI agent; it is not Lean or human verification.

### 7.5 Arbitrary local root signs and maximal primitivity

#### PRO-02-L11 — when a bounded coefficient automatically gives primitivity

Let D>1 be squarefree and let alpha=a+b sqrt(D)>1 be an integral-coordinate norm-one unit, a,b positive integers. If alpha is not the least totally positive unit of the maximal order, then

    D <= max(b^2/4 - 1, 2b - 3).

Consequently, if

    D > b^2/4 + 1,

then alpha is the least totally positive maximal-order unit and Q(sqrt(D)) has no norm-minus-one unit.

Proof. Let eta=(x+y sqrt(D))/2 be the least totally positive unit and write alpha=eta^h. Here x,y are positive integers and x^2-Dy^2=4; x>=3.

If h is even, gamma=eta^(h/2) has square alpha. A strictly half-integral gamma has odd trace x', and its square has rational coordinate ((x')^2-2)/2, which is not an integer. Thus gamma=c+d sqrt(D) has integer coordinates. The equations b=2cd and c^2-Dd^2=1 give

    D=(c^2-1)/d^2 <= b^2/4 - 1.

If h>=3 is odd, use the integer recurrence U_0=0, U_1=1, U_(j+2)=x U_(j+1)-U_j. Its positive values are increasing for x>=3. Hence

    2b=y U_h >= y U_3=y(x^2-1)=y(Dy^2+3)>=D+3.

This gives D<=2b-3. It proves the first assertion. Both obstructions are at most b^2/4+1, since

    b^2/4+1-(2b-3)=(b-4)^2/4>=0.

Under the stronger bound alpha is therefore primitive. If a norm-minus-one unit exists, the least unit positive in the chosen embedding is a norm-minus-one gamma whose square is alpha. A strictly half-integral such gamma again has a nonintegral rational coordinate after squaring: ((x')^2+2)/2. Thus gamma=c+d sqrt(D) is integral, b=2cd, and

    D=(c^2+1)/d^2 <= b^2/4+1,

a contradiction. This separates total positivity, primitivity, and norm sign.

The two bounds in the first assertion cannot simply be merged into the smaller one. Controls are 7+4 sqrt(3)=(2+sqrt(3))^2, attaining the square bound, and 9+4 sqrt(5)=((3+sqrt(5))/2)^3, attaining the odd-power bound. At b=8 the reverse comparison is strict since 31+8 sqrt(15)=(4+sqrt(15))^2 and 15>2b-3. The stronger strict inequality cannot be replaced by a weak inequality while retaining absence of negative norm: 3+2 sqrt(2) is a primitive totally positive unit at D=b^2/4+1 but 1+sqrt(2) has norm minus one.

This is a lemma about general Pell geometry; it is fully compatible with F=t^2-1. Its implication is that for fixed b and large D, primitivity stops being an obstruction. The actual factorial parameters have b=s_N varying, so this alone does not exclude either target identity.

#### PRO-02-L12 — every complete local sign assignment survives with a rough squarefree cofactor

Fix N>=4 and write F=N!=D_N b^2 with D_N squarefree. Fix any coprime positive integers A,B such that

    A B=F/4.

Thus each full prime-power block in F/4 is assigned to A or B. Also fix M>=1 supported on primes at most N. There are infinitely many squarefree Q>1, all prime factors greater than N, such that Q=1 modulo M and

    F Q+1=m^2,
    (m-1)/2=A r,
    (m+1)/2=B s,
    Q=r s,

where r,s are positive coprime integers coprime to F. Moreover m+b sqrt(D_N Q) is the least totally positive unit of the maximal order, and its field has no norm-minus-one unit.

For every odd p<=N, the selected side carries exactly the whole factorial block:

    p|A => v_p(m-1)=v_p(F),
    p|B => v_p(m+1)=v_p(F).

At 2, the selected even one of A,B has valuation v_2(F)-2; its adjacent unnormalized factor m-1 or m+1 has valuation v_2(F)-1, and the other factor has valuation one. The assignment is therefore the exact one relevant to adjacent factors, including the dyadic correction.

Proof. Choose integers r_0,s_0 satisfying B s_0-A r_0=1 and put

    r(j)=r_0+B j,
    s(j)=s_0+A j,
    Q(j)=r(j)s(j),
    m(j)=2A r(j)+1=2B s(j)-1.

Then gcd(r(j),s(j))=1, m(j)^2-1=F Q(j), and

    Q'(j)=B s(j)+A r(j)=m(j).

Every prime p<=N divides AB, including p=2 because N>=4. Modulo p the polynomial Q is affine with nonzero derivative: Q'=1 if p|A and Q'=-1 if p|B. Thus Q(j)=1 modulo p has one root and it lifts uniquely modulo each power of p. With L=rad(F) M, Hensel lifting and CRT give one class j=j_0 modulo L on which Q(j)=1 modulo L. In particular neither r nor s is divisible by any prime at most N.

Restrict to that progression and take sufficiently large positive j. The two positive linear factors have coprime values. At each prime p not dividing L, both leading coefficients are invertible and the two roots are distinct modulo p^2: their difference is controlled by B s_0-A r_0=1. Exactly two residue classes modulo p^2 make Q divisible by p^2. The elementary squarefree sieve of manuscript Section 5.4 applies verbatim to these two linear factors: the finite-prime density tends to a positive product and the large-prime tail is at most 2X/(Y-1)+O(sqrt(X)), with constants depending on the fixed data. Therefore infinitely many Q(j) are squarefree.

For these j, Q is rough and coprime to D_N, so D=D_N Q is squarefree; the exact coefficient remains b. Also D tends to infinity. Discard finitely many j to ensure D>b^2/4+1, and apply L11. This proves maximal-order primitivity and absence of negative norm. All desired valuations follow because r and s are coprime to F.

This realizes mixed signs, extending the period-two family's preferred local branches. No continued-fraction period is prescribed here. The exact coefficient is preserved, and all constructed units are primitive in the maximal order for an explicit size reason.

#### PRO-02-L13 — arbitrary finite neighborhoods of the local Brown candidates

Fix N>=4. For each p<=N choose a p-adic square root mu_p of 1+N!, and any precision k_p>=1. Such local roots exist: ordinary Hensel lifting applies at odd p; at 2 one uses 1+N!=1 modulo 8. Also fix a small-prime-supported modulus M.

There are infinitely many examples from L12 with

    Q=1 modulo M,
    m=mu_p modulo p^(k_p) for every p<=N,

while retaining the exact coefficient b, maximal primitivity, and absence of negative norm.

To prove this choose A to contain the odd block at p exactly when mu_p=1 modulo p, and B otherwise. Put the dyadic block into A exactly when mu_2=1 modulo 4. Apply L12 with a modulus divisible by M times the product of p^(k_p+2). Then

    (m-mu_p)(m+mu_p)=F(Q-1).

For odd p, the assigned sign makes the other factor a unit. At 2, the same class modulo 4 makes the other factor have valuation exactly one. This proves the claimed approximation. Choosing the square root of Q that is close to 1 also identifies the local quadratic algebras and transports m+b sqrt(D_N Q) into an arbitrarily small neighborhood of mu_p+b sqrt(D_N). The additional powers in the modulus handle 2 explicitly.

Thus finitely many factorial-prime congruences, including mixed root signs, do not restore the missing global condition Q=1. This statement does not reproduce class groups, the archimedean size at the original D_N, or data at new primes dividing Q. It remains a theorem about modified fields.


Appendix F supplies four explicit constructions and six unit controls. A6.78 supplies compatible relaxed local models; L12/L13 realize global primitive units after changing the field by a rough squarefree multiplier. Neither asserts realization in the original field. No priority claim is made.

### 7.6 Every fixed Wilson offset and the exact first-three correlation

The analytic input is unconditional Chebotarev [Se81, §2.1, Theorem 1, p.131]. Bertrand is supplied by [E32]. No quantitative onset or GRH input is used.

#### PRO-02-L14 — Complete fixed-offset Galois classification

Fix an integer offset `d>=1`, put `M=(d-1)!`, `epsilon=(-1)^d`, and `r=epsilon/M`. For primes `p>d`, Wilson gives `(p-d)!=r mod p`. Let `T_d(p)` mean that `4u^4-4u^2=r` has a root modulo `p`, and let `S_d(p)` mean that `z^2=1+r` has a root. These are respectively the doubled-unit quartic condition and the ordinary Brown square condition at the same prime.

For each fixed `d`, densities below mean natural densities *relative to the rational primes*, ignoring finitely many denominator and discriminant primes. They are not densities among all integer indices.

| Offset | Splitting-field Galois group of the quartic's distinct roots | Density of `T_d` | Density of `S_d` | Density of `S_d` and not `T_d` |
|---|---|---:|---:|---:|
| `d=1` | `C_2` (double roots) | `1/2` | `1` | `1/2` |
| `d=3` | `C_4` | `1/4` | `1/2` | `1/4` |
| `d=2` or `d>=4` | `D_4`, of order eight | `3/8` | `1/2` | `1/8` |

For **every fixed offset `d>=4`**, quartic failure excludes `h=2` at infinitely many indices `n=p-d`; its counting function for `n<=X` is asymptotic to `(5/8)X/log X`. Those exclusions passing the ordinary square condition at that same prime have counting function asymptotic to `(1/8)X/log X`. No numerical onset is claimed.

**Proof for all `d>=4`**

Write `m=d-1>=3`, `M=m!`, and

\[
a=1+r=\frac{M+\epsilon}{M},\qquad
b=-r=-\frac{\epsilon}{M}.
\]

The number `M` is not square: Bertrand supplies a prime in `(m/2,m]`, with factorial valuation one (the smallest values may be checked directly). Because the fractions displayed are reduced, `a` could be rational square only if `M` were square. The same applies to positive `b`; negative `b` is automatically nonsquare. Moreover,

\[
ab=\frac{-\epsilon(M+\epsilon)}{M^2}\sim -\epsilon M-1.
\]

If `d` is even, this is `-M-1<0`. If `d` is odd, `m` is even and `m>=4`, so it is `M-1=2 mod3`, also nonsquare. Thus `E=Q(sqrt(a),sqrt(b))` is biquadratic. Set `w=sqrt(a)`, `z=sqrt(b)`, and

\[
\alpha^2=\frac{1+w}{2},\qquad
\beta=\frac{z}{2\alpha},\qquad
\beta^2=\frac{1-w}{2}.
\]

The roots are `alpha,-alpha,beta,-beta`; their splitting field is `L=E(alpha)`.

To show `alpha` is not in `E`, put `K=Q(w)`. If `alpha=A+Bz`, with `A,B` in `K`, then `alpha^2` in `K` implies `AB=0`. Thus either `alpha` is in `K`, or `alpha/z` is in `K`. The first would imply

\[
N_{K/\mathbb Q}(\alpha)^2
=N_{K/\mathbb Q}(\alpha^2)=b/4,
\]

and the second

\[
N_{K/\mathbb Q}(\alpha/z)^2
=N_{K/\mathbb Q}(\alpha^2/b)=1/(4b).
\]

Both contradict the nonsquare rational class of `b`. Hence `[L:Q]=8`. Every automorphism preserves the partition into opposite root pairs. The permutation group preserving that partition has order eight and is `D_4`; the Galois group must equal it.

Four automorphisms exchange the two pairs; none fixes a root. Among the four fixing `w`, the identity fixes all four roots, the two single-pair sign changes each fix two roots, and the simultaneous sign change fixes none. The counts with zero, two, and four fixed roots are therefore `5,2,1`.

At a good prime, a quartic root in `F_p` is equivalent to a Frobenius-fixed root. The ordinary quadratic passes exactly when Frobenius fixes `w`, a subgroup of four elements; precisely one of those four fixes no quartic root. Chebotarev gives densities `3/8`, `1/2`, and `1/8` respectively.

One explicit sufficient exceptional set is the primes dividing `2M(M+epsilon)`. The polynomial `4M U^4-4M U^2-epsilon` has discriminant `-4^7 epsilon M^3(M+epsilon)^2`. Some excluded primes need not ramify in the number field; exclusion only ensures good polynomial reduction.

**Small offsets**

For `d=2`, the same proof applies with `a=2,b=-1`; their squareclasses are independent.

For `d=3`, the roots are

\[
\pm\frac{\sqrt{2+\sqrt2}}2,\qquad
\pm\frac{\sqrt{2-\sqrt2}}2.
\]

Their splitting field is `Q(zeta_16+zeta_16^{-1})`, cyclic of degree four. Only its identity fixes a root; its ordinary quadratic subfield is `Q(sqrt2)`. This gives the table and agrees with `p=+/-1 mod16`.

For `d=1` at an odd prime, the equation is `(2u^2-1)^2=0`, soluble exactly when `(2/p)=1`; the ordinary equation is `z^2=0` and always soluble. The distinct-root field is `Q(sqrt2)`.

**Exact role of factorial structure**

The unit identity supplies the quartic. Wilson supplies `r=epsilon/(d-1)!`. Factorial nonsquareness and `m!-1 mod3` force the uniform `D_4` classification. The theorem does not apply to arbitrary `r` without checking these squareclasses.

Inserting `r=t^2-1` makes `1+r` rational square; choosing `t=2u^2-1` gives an actual rational quartic root. Those Pell controls deliberately fail the nontrivial-squareclass hypothesis. No maximal-order primitivity is used or inferred.

#### PRO-02-L15 — Exact correlation of offsets one, two, and three

For all primes `p>=5`, the only pass/fail patterns `(T_1,T_2,T_3)` and their natural prime densities are:

| Pattern | Density |
|---|---:|
| `FFF` | `1/2` |
| `PFF` | `1/16` |
| `PFP` | `1/16` |
| `PPF` | `3/16` |
| `PPP` | `3/16` |

This concerns **one prime `p` and three neighboring indices `p-1,p-2,p-3`**, not three different witnesses for one index.

**Proof**

Let `L=Q(zeta_16,alpha)`, where `alpha^4=2`. The cyclotomic field `K=Q(zeta_16)` contains `sqrt2`, so `[L:K]<=2`. Equality holds: otherwise `Q(alpha)` would be a subfield of the abelian extension `K/Q`, hence Galois over `Q`; but `X^4-2` is irreducible by Eisenstein and its real root field is not normal, since it omits `i alpha`. Thus `[L:Q]=16`.

The field `L` is Galois, with automorphisms

\[
\sigma_{a,b}(\zeta_{16})=\zeta_{16}^a,\qquad
\sigma_{a,b}(\alpha)=i^b\alpha,
\]

where `a` is odd modulo sixteen, `b` is modulo four, and `(-1)^b=(2/a)`. Multiplication is `(a,b)(c,e)=(ac,b+ae)`, with coordinates reduced modulo sixteen and four.

When `p=1 mod8`, Frobenius has `a=p mod16` in `{1,9}` and `b` even. Reduction at a prime above `p` gives

\[
2^{(p-1)/4}\equiv\alpha^{p-1}=(-1)^{b/2}\pmod p.
\]

These are the signs in the existing offset-two criterion. The four elements with `a in {1,9}`, `b in {0,2}` are central, as direct multiplication verifies. Each has prime density `1/16` by Chebotarev.

At `p=1 mod16`, `T_1,T_3` pass and `T_2` passes iff `b=0`: `PPP` and `PFP` each have density `1/16`. At `p=9 mod16`, `T_1` passes, `T_3` fails, and `T_2` passes iff `b=2`: `PPF` and `PFF` each have density `1/16`.

The classes `p=7 mod16` and `p=15 mod16` always give `PPF` and `PPP`, respectively, each with density `1/8`. Classes `3,5,11,13 mod16` all give `FFF`, with total density `1/2`. Summing proves the table. The other three binary patterns never occur by the existing local criteria.

This turns the finite pattern table already in Appendix B into an exact density result. Marginal pass rates cannot be multiplied: joint passage has density `3/16`, whereas `(1/2)(3/8)(1/4)=3/64`.

#### PRO-02-L16 — Two limitations of fixed offsets

**No fixed finite forward window covers all indices.** For every `H>=1`, every index

\[
n=k(H+1)!+1\qquad(k\ge1)
\]

has `n+1,...,n+H` composite: `n+d` is divisible by `d+1` and exceeds it. Thus any test requiring a prime `p=n+d` with `1<=d<=H` cannot exclude these infinitely many indices, an arithmetic progression of density `1/(H+1)!`. This says neither that they are Brown indices nor that larger witnesses fail.

**Finitely many same-prime quartics can all pass.** Fix `H` and take the compositum of the splitting fields for offsets `1,...,H`. The identity conjugacy class supplies a positive-density set of primes splitting completely; after finite exclusions, all `T_d(p)` pass at all such primes. For `H>=3`, the field in L15 contains the first three splitting fields: those roots lie in `Q(zeta_16,alpha)` because, with `C=(2+sqrt2)/4`, `C` is a square in `Q(zeta_16)` and `(1+sqrt2)/2=sqrt2*C`. Therefore the compositum has degree at most `16*8^(H-3)`, and simultaneous passage has prime lower density at least `1/(16*8^(H-3))`. This bounds a splitting-completely subset; it need not be the exact density. These are neighboring indices `p-d`, not different witnesses for one `n`.

These are coverage limitations for fixed offsets, not a proof that a growing-window or global coefficient method fails.


Appendix G provides the full exact experiment. The closest repository analogue is the cubic correlation in A8.81.

### 7.7 Exact digit dynamics for eligible coefficient blocks

For the digit counts only, set \(0!=1\) and \(D_0=D_1=1\). Positive-valuation eligibility removes these auxiliary indices.

**Comparison first:** the marginal densities below are not new density claims. They are self-contained reconstructions and applications of existing A9.25–27 and consequences of Sobolewski [So18, Theorem 2, p.3]. The explicit capacity application, exact two-character count, and growing-prime range are recorded without a priority claim.

#### PRO-02-L17 — Factorial-digit eligibility

Let `e_p(n)=v_p(n!)`, `W_p(n)=n!/p^{e_p(n)}`, and let `n=sum d_i p^i` be its base-p expansion. For odd prime p,

\[
W_p(n)\equiv (-1)^{e_p(n)}\prod_i d_i!\pmod p. \tag{C1}
\]

Proof: the product of those factors in `n!` not divisible by p is congruent to `(-1)^{floor(n/p)}(n mod p)!` by Wilson's theorem; the factors divisible by p contribute `W_p(floor(n/p))` after stripping all powers of p. Iterate this identity. Wilson's theorem itself follows by pairing inverse units in `F_p^*`, leaving only `1,-1`.

Suppose `n!=D_n s_n^2` and e=e_p(n)>0 is even. Then p does not divide D_n and

\[
W_p(n)=D_n\left(s_n/p^{e/2}\right)^2.
\]

Consequently, the odd-prime block p^{e/2} is eligible for the coefficient a in

\[
n!=4a^2(a^2-1)
\]

if and only if

\[
e_p(n)\equiv0\pmod2,
\qquad
\prod_i\left(\frac{d_i!}{p}\right)=\left(\frac{-1}{p}\right). \tag{C2}
\]

This rewrites the character condition `(-D_n/p)=1` entirely in terms of n's base-p digits. It is an exact equivalence, not a sufficient condition for p to occur in an actual solution, and no global squarefree kernel needs to be computed.

#### PRO-02-L18 — Fixed odd primes, exact counts, and uniform small-prime density

**Candidate digit-density theorem.** For every fixed odd prime p, the set

\[
\mathcal E_p=\{n\ge0:e_p(n)>0\text{ is even and }(-D_n/p)=1\}
\]

has natural density 1/4. The symbol is evaluated only in the even-valuation case, so p does not divide D_n.

Define the bit `f_p(d)` by `(d!/p)=(-1)^{f_p(d)}` for `0<=d<p`. Read digits from most significant to least significant, padding leading zeros if needed. The state

\[
(a,b,c)=\left(n\bmod2,\ e_p(n)\bmod2,\ \sum_i f_p(d_i)\bmod2\right)
\in\mathbb F_2^3
\]

updates on appending d as

\[
T_d(a,b,c)=(a+d,b+a,c+f_p(d)). \tag{C3}
\]

Indeed `e_p(pn+d)=n+e_p(n)`. Each T_d is a permutation of the eight states, so averaging over the p equiprobable digits gives a doubly stochastic transition matrix P. Uniform distribution is stationary.

Since `f_p(0)=f_p(1)=0`, T_1 cycles the four `(a,b)` states at each fixed c. There is some digit d with `f_p(d)=1`: otherwise every d! would be a square, and their successive quotients would make every nonzero residue a square. Thus from any state, first use such a digit if c must change, and then use at most three copies of digit 1 to obtain any desired `(a,b)`. Every state can reach every other in at most four steps. The zero state has the digit-0 self-loop.

For a completely elementary convergence argument, route any state to zero in at most four steps and zero to any target in at most four steps, padding with zero loops to length eight. Therefore every entry of P^8 is at least p^{-8}. Let J have all entries 1/8 and put `delta=8/p^8`. Then

\[
P^8=\delta J+(1-\delta)R
\]

for a doubly stochastic matrix R. Total variation from uniform contracts by at least the factor `1-delta` every eight digits. For every fixed prefix and L uniformly varying suffix digits, the state distribution differs from uniform by at most

\[
\left(1-\frac8{p^8}\right)^{\lfloor L/8\rfloor}. \tag{C4}
\]

Eligibility requires `b=0` and `c=(p-1)/2 mod2`, leaving two of the eight states. This proves the density in intervals `[0,p^L)`, and uniformly in each block `[A p^L,(A+1)p^L)`. For general `[0,X)`, choose `L=floor((log_p X)/2)`, partition into full blocks of length p^L and a remainder, and apply (C4). The remainder has relative length at most p^L/X, which tends to zero. Exponent zero occurs only for n<p and removes finitely many indices. Hence the natural density is 1/4.

**Quantifiers and limitation.** This is a theorem for n tending to infinity with p fixed. It does not give a distribution over p at a fixed n, nor independence between different primes. The bound (C4) is very weak as p grows. In particular it does not prove that the eligible product K_n is eventually too small. It identifies exactly why replacing the moving-kernel character test by a naive half-sign heuristic is insufficient.

**Exact count and a stronger uniform estimate.**

There is a shorter quantitative route. Legendre's digit formula gives

\[
e_p(n)=\sum_i d_i\frac{p^i-1}{p-1}
\equiv\sum_i i d_i\pmod2.
\]

Put

\[
S_p=\sum_{d=0}^{p-1}\left(\frac{d!}{p}\right),\quad
T_p=\sum_{d=0}^{p-1}(-1)^d\left(\frac{d!}{p}\right),\quad
\varepsilon_p=\left(\frac{-1}{p}\right).
\]

For every L>=1, set A=ceil(L/2), B=floor(L/2). The number of eligible indices 0<=n<p^L is exactly

\[
\boxed{\frac{p^L+p^A+\varepsilon_p(S_p^L+S_p^A T_p^B)}4
       -\frac{p+\varepsilon_pS_p}2.} \tag{C7}
\]

To prove this, use the indicator `(1+(-1)^e)(1+epsilon_p*(-1)^c)/4`. Sum over the L independent digits. The four character sums are, respectively, p^L, p^A, S_p^L and S_p^A T_p^B. The last subtraction removes the eligible zero-valuation indices, all of which lie in 0<=n<p. This proves an exact finite identity, not merely a limiting result.

The values 0!,1! have positive quadratic character, and some digit factorial has negative character. Thus |S_p|<=p-2. The first two alternating terms are +1,-1, so |T_p|<=p-2 as well. The same factorization applies on every block `[H p^L,(H+1)p^L)`, with only constant signs on the three nontrivial Fourier terms changed by the prefix. Before removing the finitely many zero-valuation cases, the relative error from 1/4 is at most

\[
E_{p,L}=\frac14\left(p^{-\lfloor L/2\rfloor}
                 +2(1-2/p)^L\right). \tag{C8}
\]

For an arbitrary integer X>=p^2, take `L=floor(log(X)/(2log(p)))`. Splitting `[0,X)` into full blocks and a remainder gives

\[
\left|\frac{\#(\mathcal E_p\cap[0,X))}{X}-\frac14\right|
\le E_{p,L}+\frac{p^L}{X}+\frac pX. \tag{C9}
\]

Consequently the density conclusion is **uniform** for odd primes p<=P(X) whenever `P(X)log(P(X))=o(log X)`. Indeed p^L/X<=X^{-1/2}, the first term in (C8) is at most `P(X)^{3/2}X^{-1/4}`, and `(1-2/p)^L <= exp(2/p-log(X)/(p log(p)))`, all tending uniformly to zero. This supplies a rigorous slowly growing-prime range, but does not approach the primes of polynomial size in n that carry the needed factorial mass. In particular it still does not establish a pointwise capacity bound.

#### PRO-02-L19 — Dyadic eligibility has natural density one eighth

Let `e_2(n)=v_2(n!)` and `W_2(n)=n!/2^{e_2(n)}`. Let O(n) be the product of odd positive integers at most n, taken modulo 8. The product of each full block of odd residues modulo 8 is 1, giving

\[
(O(0),\ldots,O(7))=(1,1,1,3,3,7,7,1),
\]

with O periodic modulo 8. Stripping the even factors gives

\[
W_2(2n+d)\equiv W_2(n)O(2n+d)\pmod8,\qquad d\in\{0,1\}. \tag{C5}
\]

The 32 states

\[
(a,b,w)=(n\bmod4,e_2(n)\bmod2,W_2(n)\bmod8)
\]

have transitions

\[
(a,b,w)\longmapsto
\bigl(2a+d\bmod4,b+a\bmod2,wO(2a+d)\bmod8\bigr). \tag{C6}
\]

Each target has exactly two incoming digit-labelled edges: its low bit fixes d, the old a has two possible values, and b and w are then uniquely determined. Thus the transition matrix is doubly stochastic.

Here is a short written connectivity certificate. At a state with a=0, appending binary words `100`, `1100`, and `10100` acts on `(b,w)` by multiplication/addition of

\[
(1,3),\quad(0,7),\quad(0,5),
\]

respectively. These are obtained directly from n=4,12,20 in (C5), and generate `C_2 x (Z/8Z)^*`. They therefore reach and reset all eight states with a=0. Any state reaches a=0 by appending `00`. Conversely, from a suitable state with a=0, appending two final bits gives any prescribed target a,b,w, because the induced map on b,w is bijective. The zero state `(0,0,1)` has a zero loop. Hence the chain is irreducible and aperiodic.

The same elementary contraction proof applies: the three generator words have total length 12, so every state reaches zero in at most 14 steps and zero reaches every state in at most 14 steps. Padding at zero proves all entries of P^28 are at least 2^{-28}. Uniform distribution follows, first on binary blocks and then on arbitrary initial intervals.

At n=6 and 7 the dyadic exponent is 4. Only 7 has the required kernel residue 3 modulo 8. For n>=8, the dyadic block is eligible exactly when e_2(n) is even and W_2(n)=7 mod8. Indeed an even e_2 makes D_n odd and `W_2(n)=D_n mod8`, since odd squares are 1 mod8; this is precisely the existing dyadic condition for an even coefficient a. Four of the 32 states have b=0,w=7. Therefore this eligibility set has natural density **1/8**. The exceptional e_2=4 case contributes only n=7, with D_7=3 mod8, and does not change the density.

This means that outside a set of density 1/8, any h=2 coefficient a must be odd. It does not exclude h=2 by itself.


Pinned A9.25 gives the stronger dyadic discrepancy bound of 12 sqrt(H) on every translated interval of length H. A9.26 gives fixed-odd-prime squareclass density with explicit power saving. A9.27 already contains the same dyadic vector through 2^20−1. The current finite vector is a replay. The exact two-character formula is another expression of this digit structure; no superior general error bound is claimed. Sobolewski Theorem 2 with base p^2 and one digit implies the odd density; base four and two digits implies the dyadic density. That theorem also covers fixed arithmetic progressions; the proofs above do not invoke that stronger statement.

Appendix H checks all 9,997 capacity rows for 4<=n<=10000 by explicit kernels/Euler characters and independently by Legendre valuations/digit characters. There are 9,985 capacity exclusions and twelve survivors: {7,48,49,78,96,192,480,526,1162,1440,1920,2436}. The Fourier formula supplies a third count check on five prime-power intervals. These are checks of one h=2 filter, not a new general Brocard exclusion range or an eventual onset.

## 8. Comparison with existing work and hypothesis audit

These comparisons concern the pinned base, not an assumed latest unpublished state. Official claim labels below cite existing records; this report introduces only temporary PRO-02 labels.

| Existing work | Observed scope/status | Relationship to this report |
|---|---|---|
| A6.15–18 | Heuristic; negative Pell, half-neighbor square, maximal-order index observations | §§2,4 give explicit maximal-order arguments and controls. |
| A6.19 | Heuristic; parity-block capacity test | (7.1) adds a local character refinement to the parity-only capacity bound. |
| A6.23 / A6.28 | Heuristic; odd-block loss and eventual integer-coordinate index bound | L7/L8 reconstruct the maximal-order normalization; no cutoff imported. |
| A6.31 / A6.35 | Heuristic; numerical integer-coordinate analytic assemblies | Not validated or used as maximal-order thresholds. |
| A6.75–78 | Heuristic; written unconditional conductor and scalar-rank arguments | L2 realizes a global family beyond A6.78's local-model obstruction. |
| A9.32 | Heuristic; unconditional principal-ideal regulator packing | No required small non-invariant principal ideal is produced for every factorial field. |
| A9.33–35 | Heuristic, explicitly assuming ordinary abc | Their mass/depth caps are not unconditional inputs. |
| A9.36 | Computed, \(2\le n\le1000\), threshold scan | Finite evidence; no tail conclusion; generator permits either norm sign. |
| B3 / B3.4 | Ordinary Wilson square test / Wilson quotient condition | L1 restricts the doubled-unit quartic subclass. |
| A8.60, A8.64, A8.70, A8.81 | Related cubic Wilson-offset work | Closest algebraic analogue of the three quartic criteria. |
| N4.26 / N4.28 | Related local digit and capacity conditions | Overlap with §7.1. |
| Yokoi [Y68], Lemma 2 | Published Richaud–Degert formula | The unit family is classical; its local factorial application is explicit here. |
| Sanna [S16], Corollary 1.7 | Published Lucas valuation theorem | Exact ramified-prime law; no priority claimed. |
| Sander [S92], Theorem 3 | Published joint distribution over primes | Analytic input for fixed \(J=1,2,3\). |
| Serre [Se81], §2.1, Theorem 1 | Published unconditional Chebotarev theorem | Fixed-offset prime densities; no moving-field conclusion. |
| A9.25–27 / Sobolewski [So18], Theorem 2 | Existing marginal local squareclass distributions | L17–L19 reconstruct and apply them; no new density claim. |

The SQL dump was loaded into SQLite and relevant statements, statuses, and dependencies were inspected. Digests were not treated as stronger than the underlying records. Existing formalized helper lemmas were not assumed to establish a stronger English claim. The repository's reported finite Brocard searches were not rerun or extended.

**Hypotheses used:** elementary integer and finite-field arithmetic, standard quadratic-order/unit theory, the prime number theorem, Dirichlet for infinitude of fixed residue families, Erdős's published prime interval theorem for §2.4, Sander for L8, and unconditional Chebotarev for L14–L16. L1's local equivalences and L2's construction do not require Sander. No deduction uses ordinary abc, number-field abc, GRH, announced results, or a numerical abc constant.

## 9. Experiments and interpretation

All decisions use integers, exact rational identities, or finite-field arithmetic. There are no floating-point square tests or regulator comparisons. Appendices A–C and E–H contain complete runnable standard-library Python scripts and exact stdout.

| Experiment | Exact input | Independent decision methods | Observed result |
|---|---|---|---|
| A: unit controls | \(n=4,5,6,7\); six valuation constructions; three precision constructions | Continued fractions with exact cubic correction versus exhaustive maximal-order coefficient search | All unit minima and exponents agree. |
| A: dyadic returns | All squarefree \(2\le D\le1000\), \(D\equiv2,3\pmod4\), \(0\le j\le8\) | Closed return formula versus direct unit powers | 3,672 comparisons agree; this range does not test the half-integral return formula. |
| B: quartic Wilson | All 1,227 primes \(5\le p\le10000\), offsets \(1,2,3\) | Direct factorials and exhaustive quartic images versus closed residue/character criteria | Zero mismatches; 624, 149, 304 extra exclusions over the square test at the same prime. |
| C: odd-block certificates | All 997 indices \(4\le n\le1000\) | Incremental factorization/trace recurrence/direct powers versus Legendre sums/trace doubling/integer roots | 783 certify \(h\le2\) if Brown; 214 undecided; maximum \(H=9\). |

Continuation experiments (complete programs and stdout in Appendices E–H):

| Appendix | Exact range | Observed result |
|---|---|---|
| E | All 55 indices 2 through 56, plus proved tails | Only (4,1), (5,1), (7,2) satisfy the identities in the period-at-most-two class; 100 general Pell controls retained. |
| F | Four signed constructions and six unit controls | Two independent maximal-unit, norm-sign, and squarefreeness checks agree. |
| G | Primes through 10000; offsets 1 through 20; n>=4 | All 24,467 pairs agree; 1,159 full-residue controls and 396 general Pell controls pass. |
| H | All 9,997 indices 4 through 10000; stated digit blocks | 9,985 capacity exclusions and twelve survivors; exact rows agree; Fourier supplies a third odd-block count. |

The stdout label “nonfactorial controls” in the quartic programs refers to the unrestricted Pell input family, which can include the known factorial value at n=7. It does not assert that every value in that family is nonfactorial. The period program similarly tests a general Pell family that includes its smallest known factorial instance.

Experiment B's extra counts do not measure additional coverage over the repository's full sieve. Experiment C's 783 certificates do not assert nonsolutions. The three known Brown indices remain correctly admitted.

Negative controls include the half-integral nonsolution \(n=6\), the doubled unit at \(n=7\), 99 identities \(F=4u^2(u^2-1)\) for \(2\le u\le100\), and twelve \(F=t^2-1\) examples with actual maximal exponents at least three. Every latter exponent survives the exact necessary inequalities.

The two methods in each experiment share its mathematical statement. Agreement verifies the finite computation against independent implementations, not an independent proof of the theorem or a tail beyond the range. No unrun exploratory numerical result is used as a conclusion.

## 10. Hostile review, remaining objection, and next lemma

The strongest objection remains: **nothing here forces the surplus factor to be nontrivial in the actual factorial field**. The constructed \(Q>1\) examples expose limits of local information, but do not prove the target \(Q=1\) impossible. A future Brown index could still have a least unit with \(b=s_n\), or satisfy \(4a^2(a^2-1)=n!\).

Specific checks against overclaiming:

1. **Quantifiers:** L2 fixes \(N,M\) before taking an infinite family. It gives no uniform small bound on \(Q\), and never identifies \(N!Q\) with \(N!\).
2. **Primitivity:** period-two minimality first proves the integer-coordinate statement. The separate index-three contradiction proves maximal-order primitivity.
3. **Sign:** no negative-norm unit is a separate conclusion from positivity in the chosen embedding.
4. **Dyadic order:** for \(D\equiv1\pmod4\), binomial conductor is \(2s\). Dropping this factor changes return indices.
5. **Ramified lifting:** primes \(2,3\) cannot be inserted into L7's \(p\ge5\) formula without exceptions.
6. **Uniformity:** L8 uses fixed bands and subtracts lower endpoints. The gap \(7/20>1/3\) is explicit, but the onset is not.
7. **Regulator direction:** an upper bound cannot supply an overshoot; a small unit needs comparison with the appropriate exact threshold.
8. **Finite controls:** computational success does not classify an infinite set. The code includes actual high-exponent Pell controls.
9. **External status:** the unit formula is classical, and each analytic source is identified. No priority claim or human validation is made.
10. **Formal status:** no Lean source, pinned Lean build, or axiom audit is supplied. These are written candidate proofs with exact experiments.

An independent AI hostile review of L2 checked integer minimality, the maximal-order cubic correction, absence of negative norm, every Hensel branch including \(2\), division by \(D_N\) in the congruence, and the squarefree-sieve tail. It found no gap, and specifically required the weaker coefficient preservation in the \(h=2\) analogue. This review is not human or formal verification.

A concrete next sufficient lemma for \(h=2\) is:

> Find an explicit \(N_1\) such that, for every \(n\ge N_1\), the eligible product \(K_n\) of §7.1 satisfies \(4K_n^2(K_n^2-1)<n!\), or exhibit an unbounded family violating this proposed inequality.

This preserves the moving discriminant and prime-power depths. Its first unresolved step is a pointwise character estimate for \((-D_n/p)\) on eligible factorial primes; a typical-field statement is insufficient.

For \(h=1\), the next meaningful target must use the exact global kernel \(D_n\), or equivalently the absence of surplus primes. Rephrasing the same local depths as continued-fraction or scalar-conductor data cannot evade L2.

**Continuation review and remaining gap.** L10 was independently checked by an AI reviewer, including the maximal-order distinction and the binomial kernel bound. Two agents reciprocally reviewed the arbitrary-sign construction and the digit-density arguments. The root independently checked the all-offset squareclasses, the degree-sixteen correlation, and the Fourier formula. These are written mathematical reviews, not human or formal verification.

L10 covers only period at most two and powers one or two. L12/L13 change the exact field. L14 fixes an offset before taking its prime limit; L16 gives an explicit progression missed by every fixed forward window. L18 averages over indices, while the target requires a weighted pointwise statement across primes for one index. No exchange of these quantifiers is justified. The next substantive lemma remains the eventual strict reverse of (7.1), or an unbounded family defeating it. Extending L10 beyond period two is a separate concrete next test.

## 11. Provenance, access, and actual checks

**Assignment:** PRO-02. **Model as exposed by this session:** ChatGPT, GPT-6 Astra Pro. An exact API/model identifier was not exposed; none was guessed. In the continuation, the owner explicitly authorized using `GPT-6 Astra Pro` exactly as exposed for commit attribution.

**Repository:** `glorpware/brocard-problem`. **Pinned base:** `d3214ab3cca2a42008a472f947825ba8df06fa7b`. A read-only fetch of live `main` returned this same full hash, so ancestry was equality at the observation. No newer tip was assumed.

Read-only repository access succeeded. `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`, `claims.sql`, and all four requested starting files were read at the pinned base. The owner files `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent. This standalone workspace was not a full owner checkout. The repository's standing conditional hypotheses were not needed by the main results.

**Delivery history:** the initial standalone manuscript was delivered without remote writes. The owner subsequently authorized committing and pushing this progress, continuing PRO-02, then committing, pushing, and opening a pull request. The authorized branch is `research/pro-02-fundamental-unit`; the only report path is `docs/research/2026-12-12-pro-02-fundamental-unit.md`. The continuation re-read live `main` and the pinned base, which both resolved to `d3214ab3cca2a42008a472f947825ba8df06fa7b`, and verified that the exact branch and report path were absent. Shell Git lacked repository credentials, so delivery uses the authorized GitHub connection. No Git identity setting was changed. The initial checkpoint commit `d80856c3cbcabb5e5349da7d6dcb762d11b80c36` was created on the pinned base and published on the authorized branch; the exact remote ref was read back at that hash. Its tree differs from the base only at the report path. GitHub attributes both the base and checkpoint to the authenticated owner account `glorpware` with the same email. The recorded author names are `glorpy` and `glorpware`; the shell-specific local-name check was not applied to native GitHub delivery. No owner waiver of identity checks is claimed. The final revision is a descendant of this checkpoint, and its immutable hash and pull request are supplied in the delivery handoff after readback.

The nine principal source files were fetched independently at the pinned base and their local Git blob SHA-1 hashes matched connector receipts; AGENTS was also read directly:

| Source | Observed Git blob SHA-1 |
|---|---|
| `AGENTS.md` | `d73a1e4f33f55a822b59a9b8d3edeb8c2e216ccd` |
| `README.md` | `707c2b4d7516c34c2b8d382e3583c11a4e65560a` |
| `ai/DIGEST.md` | `bb3b3a43104fc57547dfe4dd9f83e52828912a5c` |
| `ai/P.md` | `a7c30e96d15d1100d874e4a3deaf920b3e1384c3` |
| `INDEX.md` | `59127b32f4628082842b4471aa9508ce6a3645bf` |
| `claims.sql` | `db4d5a95bac955e77d1da941160eccd55ad90904` |
| `branches/A-arithmetic.md` | `18fe000a414fc1a0ae5dd3fbb229f3c60dff7a0d` |
| `branches/A-regulator-class-relations.md` | `e4a9af6ccf8ac8af4eb639b248543fbbd5f4f765` |
| `branches/A-pell-conductor-closure.md` | `e90a43a9e8fe7145d436cfd09a586fe15d465a6e` |
| `ai/A6.28.md` | `8e76a5a44ffa18069a4be2f021004e8ca617aa0d` |
| `branches/A-local-squareclasses.md` (continuation comparison) | `496bf335a24ea84cb297379b59596123286a5cd0` |

The base source URL prefix is `https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/`.

The three exact experiments were run from the session workspace with:

```sh
python3 pro02_work/unit_orders/unit_order_checks.py
python3 pro02_work/depth_obstructions/wilson_quartic_check.py
python3 pro02_work/sources_premise/odd_block_certificate.py --through 1000
```

All exited zero. Appendix D records validation of the versions embedded in this manuscript. `python3 -I scripts/check.py` and the owner `python3 tools/check.py` were unavailable because their full checkout/workspace was not present. No repository consistency check, pinned Lean build, or axiom audit is claimed. Official claim IDs, database changes, digest/index updates and Lean registration are left to the integrator.

## 12. Primary references and read status

**[D37]** P. G. Lejeune Dirichlet (1837), *Beweis des Satzes, dass jede unbegrenzte arithmetische Progression, deren erstes Glied und Differenz ganze Zahlen ohne gemeinschaftlichen Factor sind, unendlich viele Primzahlen enthält*, Abhandlungen der Königlich Preussischen Akademie der Wissenschaften von 1837, 45–81; reprinted in *Werke*, I, 313–342, theorem stated on p.315. [Primary collected-works scan](https://www.e-rara.ch/download/pdf/5688045.pdf), [archive DOI](https://doi.org/10.3931/e-rara-17606). Statement and bibliographic page opened. Used only for infinitude of fixed reduced residue classes.

**[E35]** Paul Erdős (1935), *Über die Primzahlen gewisser arithmetischer Reihen*, Mathematische Zeitschrift **39**, 473–491, especially §15, p.491, following Satz 9. [Author-archive PDF](https://www.renyi.hu/~p_erdos/1935-10.pdf). Final page rendered and inspected: it gives a prime \(4k+3\) in \((\xi,2\xi]\) for \(\xi\ge3.5\), and deduces the factorial sum-of-two-squares exceptions. Used in §2.4. The paper credits Robert Breusch's earlier work.

**[Y68]** Hideo Yokoi (1968), *On real quadratic fields containing units with norm −1*, Nagoya Mathematical Journal **33**, 139–152, Lemma 2 (Richaud–Degert), p.142. [DOI: 10.1017/S0027763000012939](https://doi.org/10.1017/S0027763000012939). Primary publisher PDF opened, including the lemma and exceptional cases. This is the closest verified published unit-family comparison. The older source Günter Degert (1958), *Über die Bestimmung der Grundeinheit gewisser reell-quadratischer Zahlkörper*, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg **22**, 92–97, [DOI: 10.1007/BF02941943](https://doi.org/10.1007/BF02941943), was verified bibliographically, but its subscription text was not inspected; theorem-level comparison with that original remains unverified.

**[S16]** Carlo Sanna (2016), *The \(p\)-adic valuation of Lucas sequences*, The Fibonacci Quarterly **54**(2), 118–124, Corollary 1.7, p.119; Lemmas 2.2–2.3, p.120. [Primary PDF](https://fq.math.ca/Papers1/54-2/Sanna02242016.pdf), [DOI: 10.1080/00150517.2016.12427821](https://doi.org/10.1080/00150517.2016.12427821). Full PDF opened; the ramified valuation statement was checked.

**[S92]** J. W. Sander (1992), *Prime power divisors of binomial coefficients*, Journal für die reine und angewandte Mathematik **430**, 1–20, Theorem 3, p.14; definition of \(\Lambda\), p.2. [DOI: 10.1515/crll.1992.430.1](https://doi.org/10.1515/crll.1992.430.1), [indexed primary journal PDF, theorem page](https://www.digizeitschriften.de/download/pdf/243919689_0430/log4.pdf#page=15), [alternate archive](https://d-nb.info/1211032906/34). The original theorem page was accessible through indexed primary-source text; direct full-document opens failed. This published theorem is an external input to L8; its application is proved in §6.2.

**[Se81]** Jean-Pierre Serre (1981), *Quelques applications du théorème de densité de Chebotarev*, Publications Mathématiques de l’IHÉS **54**, 123–201, §2.1, Theorem 1, p.131. [DOI: 10.1007/BF02698692](https://doi.org/10.1007/BF02698692), [primary PDF](https://www.numdam.org/item/PMIHES_1981__54__123_0.pdf). Full primary PDF retrieved; the unconditional natural-density statement and its definition were read. No GRH or quantitative onset is imported.

**[E32]** Pál Erdős (1932), *Beweis eines Satzes von Tschebyschef*, Acta Scientiarum Mathematicarum (Szeged) **5**, 194–198, §§4–5. [Primary author-archive PDF](https://www.renyi.hu/~p_erdos/1932-01.pdf). Full primary PDF retrieved. Used for Bertrand’s theorem; separate from [E35].

**[So18]** Bartosz Sobolewski (2018), *On the last nonzero digits of n! in a given base*, [arXiv:1809.06947v1](https://arxiv.org/abs/1809.06947v1), Theorem 2, p.3. [Primary PDF](https://arxiv.org/pdf/1809.06947). Full primary text retrieved; the theorem and its arithmetic-progression qualification were read. It already implies the marginal eligibility densities in L18/L19. The self-contained reconstructions here are included for the capacity application, without a priority claim.

**[Repo]** *Brocard–Ramanujan problem*, [glorpware/brocard-problem at the pinned revision](https://github.com/glorpware/brocard-problem/tree/d3214ab3cca2a42008a472f947825ba8df06fa7b). The paths and hashes in §11 identify inspected versions. Repository claims remain AI research records with their stated statuses.

## Appendix A — Complete unit/order experiment

Save the following block as `unit_order_checks.py` and run `python3 unit_order_checks.py`. No packages need to be installed.

```python
#!/usr/bin/env python3
"""PRO-02 exact unit/order controls. Python 3 standard library only."""

from math import factorial, gcd, isqrt, lcm


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def squarefree(n):
    return all(e == 1 for e in factor(n).values())


def valuation(n, p):
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def factorial_data(n):
    F = factorial(n)
    fs = factor(F)
    D, s, rad = 1, 1, 1
    for p, e in fs.items():
        D *= p ** (e % 2)
        s *= p ** (e // 2)
        rad *= p
    assert F == D * s * s
    return F, fs, D, s, rad


def integral_fundamental_cf(D):
    """First positive solution A^2-D B^2=1 from ordinary convergents."""
    a0 = isqrt(D)
    assert a0 * a0 < D
    m, d, a = 0, 1, a0
    hm2, hm1, km2, km1 = 0, 1, 1, 0
    while True:
        A, B = a * hm1 + hm2, a * km1 + km2
        if A * A - D * B * B == 1:
            return A, B
        hm2, hm1, km2, km1 = hm1, A, km1, B
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d


def maximal_fundamental_cf(D):
    """Return x,y for eta=(x+y sqrt(D))/2; correct the possible index3."""
    A, B = integral_fundamental_cf(D)
    if D % 8 == 5:
        lo, hi = 2, 3
        while hi**3 - 3 * hi < 2 * A:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid**3 - 3 * mid < 2 * A:
                lo = mid + 1
            else:
                hi = mid
        x = lo
        den = x * x - 1
        if x**3 - 3 * x == 2 * A and 2 * B % den == 0:
            y = 2 * B // den
            if x % 2 == y % 2 == 1 and x * x - D * y * y == 4:
                return x, y
    return 2 * A, 2 * B


def maximal_fundamental_scan(D, last_y):
    """Independent exact enumeration, including strictly half-integral units."""
    for y in range(1, last_y + 1):
        x = isqrt(D * y * y + 4)
        integral = (D % 4 == 1 and (x - y) % 2 == 0) or (x % 2 == y % 2 == 0)
        if integral and x * x - D * y * y == 4:
            return x, y
    return None


def multiply(u, v, D):
    x, y = u
    z, w = v
    r, s = x * z + D * y * w, x * w + y * z
    assert r % 2 == s % 2 == 0
    return r // 2, s // 2


def crt_pair(r, H, a, q):
    assert gcd(H, q) == 1
    return (r + H * ((a - r) * pow(H, -1, q) % q)) % (H * q), H * q


def find_squarefree_K(K, step, B):
    while True:
        if K > 1 and squarefree(K) and squarefree(B * B * K + 1):
            return K
        K += step


def check_family_instance(N, h, B, K):
    F, fs, D0, s, _ = factorial_data(N)
    D = K * (B * B * K + 1)
    a, b = 2 * B * B * K + 1, 2 * B
    assert gcd(K, B * B * K + 1) == 1
    assert squarefree(K) and squarefree(B * B * K + 1)
    assert a * a - D * b * b == 1
    eta = (2 * a, 2 * b)
    assert maximal_fundamental_cf(D) == eta
    assert maximal_fundamental_scan(D, 2 * b) == eta
    coeff = b if h == 1 else 2 * a * b
    t = a if h == 1 else 2 * a * a - 1
    Fnew = D * coeff * coeff
    assert Fnew + 1 == t * t
    assert all(valuation(Fnew, p) == e for p, e in fs.items())
    assert Fnew % F == 0 and D % D0 == 0
    Q, R = D // D0, Fnew // F
    assert gcd(R, F) == 1
    assert R == (Q if h == 1 else Q * a * a)
    return D, eta, Q, R, t


# Required Brown/non-Brown controls, including maximal half-integral n=6.
for n in (4, 5, 6, 7):
    F, _, D, s, _ = factorial_data(n)
    eta = maximal_fundamental_cf(D)
    assert maximal_fundamental_scan(D, eta[1]) == eta
    m = isqrt(F + 1)
    is_brown = m * m == F + 1
    u, h, found = (2, 0), 0, None
    while u[1] < 2 * s:
        h += 1
        u = multiply(u, eta, D)
        if u == (2 * m, 2 * s) and is_brown:
            found = h
    assert found == {4: 1, 5: 1, 6: None, 7: 2}[n]
    conductor = 2 * s if D % 4 == 1 else s
    u, r = (2, 0), 0
    while True:
        r += 1
        u = multiply(u, eta, D)
        if (u[1] % conductor == 0) if D % 4 == 1 else (u[1] % (2 * conductor) == 0):
            break
    print(
        f"control n={n}: D={D} s={s} eta={eta}/2 Brown={is_brown} h={found} order_index={r}"
    )

# Six exact valuation examples: no additional precision beyond the local depths.
for N, h in ((6, 1), (7, 1), (8, 1), (8, 2), (9, 2), (10, 2)):
    _, fs, _, s, _ = factorial_data(N)
    B = s // (2 if h == 1 else 4)
    K, step = (2 if fs[2] % 2 else 3), 4
    for p, e in fs.items():
        if p > 2:
            K, step = crt_pair(K, step, p if e % 2 else 1, p * p)
    K = find_squarefree_K(K, step, B)
    D, eta, Q, R, t = check_family_instance(N, h, B, K)
    print(f"family N={N} h={h}: K={K} D={D} eta={eta}/2 R={R}")

# Three arbitrary-precision examples; the first has D=5 mod8.
for N, h, M in ((6, 1, 21600), (7, 1, 5040), (8, 2, 5040)):
    _, _, D0, s, rad = factorial_data(N)
    B = s // (2 if h == 1 else 4)
    L = lcm(rad * rad, D0 * M)

    def poly(k):
        g, a = k * (B * B * k + 1), 2 * B * B * k + 1
        return g if h == 1 else g * a * a

    K, step = 0, 1
    for p, e in factor(L).items():
        k = D0 % p if B % p == 0 else 0
        q = p
        assert (poly(k) - D0) % q == 0
        for _ in range(1, e):
            roots = [
                k + c * q for c in range(p) if (poly(k + c * q) - D0) % (q * p) == 0
            ]
            assert len(roots) == 1
            k, q = roots[0], q * p
        K, step = crt_pair(K, step, k, q)
    assert step == L
    K = find_squarefree_K(K, step, B)
    D, eta, Q, R, t = check_family_instance(N, h, B, K)
    assert (R - 1) % M == 0
    print(f"precision N={N} h={h} M={M}: K={K} D={D} eta={eta}/2 Q={Q} R={R} t={t}")

# Compare exact first 2-primary order returns with direct integer unit powers.
checks = 0
for D in range(2, 1001):
    if D % 4 not in (2, 3) or not squarefree(D):
        continue
    a, b = integral_fundamental_cf(D)
    for j in range(9):
        if a % 2:
            predicted = 1 << max(0, j - valuation(b, 2))
        else:
            predicted = 1 if j == 0 else 1 << max(1, j - valuation(a, 2))
        aa, bb = 1, 0
        # Fix: a loop capped at the prediction accepted too-small ranks on
        # exhaustion. Each squaring adds at least one factor of 2 to the
        # coefficient. Find the first hit independently of the guess.
        for k in range(1, (1 << j) + 1):
            aa, bb = aa * a + bb * b * D, aa * b + bb * a
            if bb % (1 << j) == 0:
                break
        else:
            raise AssertionError((D, j, "no return within the squaring bound"))
        assert k == predicted, (D, j, k, predicted)
        checks += 1
assert checks == 3672
print(
    f"dyadic returns: {checks} comparisons, squarefree D<=1000, D=2,3 mod4, j=0..8: all agree"
)
print(
    "Unit minima: continued fractions plus exact cube-root correction and independent maximal-coordinate scans agree."
)
```

### Exact stdout

```text
control n=4: D=6 s=2 eta=(10, 4)/2 Brown=True h=1 order_index=1
control n=5: D=30 s=2 eta=(22, 4)/2 Brown=True h=1 order_index=1
control n=6: D=5 s=12 eta=(3, 1)/2 Brown=False h=None order_index=6
control n=7: D=35 s=12 eta=(12, 2)/2 Brown=True h=2 order_index=2
family N=6 h=1: K=55 D=108955 eta=(7922, 24)/2 R=21791
family N=7 h=1: K=27055 D=26351055955 eta=(3895922, 24)/2 R=752887313
family N=8 h=1: K=16030 D=37002385630 eta=(9233282, 48)/2 R=528605509
family N=8 h=2: K=16030 D=9250608430 eta=(2308322, 24)/2 R=176037441583374113629
family N=9 h=2: K=16030 D=83255347630 eta=(20774882, 72)/2 R=128330899572198646726429
family N=10 h=2: K=7651 D=1896624760051 eta=(991569602, 720)/2 R=66599319752118761269193407093
precision N=6 h=1 M=21600: K=107105 D=412973424005 eta=(15423122, 24)/2 Q=82594684801 R=82594684801 t=7711561
precision N=7 h=1 M=5040: K=132335 D=630452012435 eta=(19056242, 24)/2 Q=18012914641 R=18012914641 t=9528121
precision N=8 h=2 M=5040: K=176470 D=1121099968870 eta=(25411682, 24)/2 Q=16015713841 R=2585551145554949666386321 t=322876791034561
dyadic returns: 3672 comparisons, squarefree D<=1000, D=2,3 mod4, j=0..8: all agree
Unit minima: continued fractions plus exact cube-root correction and independent maximal-coordinate scans agree.
```

## Appendix B — Complete quartic Wilson experiment

Save the following block as `wilson_quartic_check.py` and run `python3 wilson_quartic_check.py`.

```python
#!/usr/bin/env python3
"""Exact independent tests of the h=2 quartic at Wilson offsets 1,2,3."""

from collections import Counter
from math import isqrt, factorial

LIMIT = 10000


def prime_trial(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def quartic_images(p):
    return {4 * u * u * (u * u - 1) % p for u in range(p)}


def method_a(p):
    # Direct modular factorials, without Wilson's theorem.
    factorials = [1]
    for k in range(1, p):
        factorials.append(factorials[-1] * k % p)
    images = quartic_images(p)
    return tuple(factorials[p - d] in images for d in (1, 2, 3))


def method_b(p):
    # Closed criteria: no factorial evaluation and no quartic enumeration.
    q2 = pow(2, (p - 1) // 2, p) == 1
    one = q2
    if not q2:
        two = False
    elif p % 8 == 7:
        two = True
    else:
        expected = 1 if p % 16 == 1 else p - 1
        two = pow(2, (p - 1) // 4, p) == expected
    three = p % 16 in (1, 15)
    return one, two, three


primes = [p for p in range(5, LIMIT + 1) if prime_trial(p)]
counts = Counter()
extra = {1: [], 2: [], 3: []}
for p in primes:
    a, b = method_a(p), method_b(p)
    assert a == b, (p, a, b)
    counts[a] += 1
    ordinary = (True, pow(2, (p - 1) // 2, p) == 1, pow(2, (p - 1) // 2, p) == 1)
    for d in (1, 2, 3):
        if ordinary[d - 1] and not a[d - 1] and p - d >= 4:
            extra[d].append(p)
# Known factorial case, and nonfactorial controls for arbitrary u.
assert 4 * 6**2 * (6**2 - 1) == factorial(7)
for u in range(2, 101):
    F = 4 * u**2 * (u**2 - 1)
    assert F + 1 == (2 * u**2 - 1) ** 2
    for p in (5, 7, 17, 31):
        assert F % p in quartic_images(p)
print("prime range: 5..%d; primes: %d; mismatches: 0" % (LIMIT, len(primes)))
for pattern in sorted(counts):
    print(
        "pattern %s: %d"
        % ("".join("P" if x else "F" for x in pattern), counts[pattern])
    )
for d in (1, 2, 3):
    print(
        "offset %d: extra quartic exclusions %d; first primes %s"
        % (d, len(extra[d]), extra[d][:12])
    )
print("known h=2 control: n=7, u=6, F=5040; passed")
print("nonfactorial controls: u=2..100 at p=5,7,17,31; passed")
```

### Exact stdout

```text
prime range: 5..10000; primes: 1227; mismatches: 0
pattern FFF: 624
pattern PFF: 74
pattern PFP: 75
pattern PPF: 230
pattern PPP: 224
offset 1: extra quartic exclusions 624; first primes [5, 11, 13, 19, 29, 37, 43, 53, 59, 61, 67, 83]
offset 2: extra quartic exclusions 149; first primes [17, 73, 89, 97, 193, 233, 241, 281, 401, 433, 449, 601]
offset 3: extra quartic exclusions 304; first primes [7, 23, 41, 71, 73, 89, 103, 137, 151, 167, 199, 233]
known h=2 control: n=7, u=6, F=5040; passed
nonfactorial controls: u=2..100 at p=5,7,17,31; passed
```

The three letters refer to offsets \(d=1,2,3\): `P` means a local quartic root exists and `F` means it does not. Extra counts restrict to \(n=p-d\ge4\).

## Appendix C — Complete exact odd-block experiment

Save the following block as `odd_block_certificate.py` and run `python3 odd_block_certificate.py --through 1000`.

```python
#!/usr/bin/env python3
"""Exact necessary tests for maximal-order Brown exponent h >= 3.

No package dependency; no floating-point decisions.  'Certified' means
only that any Brown representation at this n must have h <= 2.
It does NOT mean n is not Brown.
"""

import argparse
import hashlib
import json
from math import factorial, isqrt, prod


def spf_table(n):
    a = list(range(n + 1))
    for p in range(2, isqrt(n) + 1):
        if a[p] == p:
            for k in range(p * p, n + 1, p):
                if a[k] == k:
                    a[k] = p
    return a


def trial_primes(n):
    result = []
    for q in range(2, n + 1):
        if all(q % p for p in result if p * p <= q):
            result.append(q)
    return result


def legendre(n, p):
    result = 0
    while n:
        n //= p
        result += n
    return result


def kernel_and_odd_mass(exponents):
    d = prod(p for p, e in exponents.items() if e % 2)
    o = prod(p**e for p, e in exponents.items() if p >= 5 and e % 2)
    return d, o


def lower_trace(d):
    # Odd x,y in x^2-Dy^2=4 are possible only for D=5 (mod 8).
    # Otherwise x,y are even and x/2 >= ceil(sqrt(D+1)).
    if d % 8 == 5:
        return isqrt(d + 3) + 1  # ceil(sqrt(D+4))
    return 2 * (isqrt(d) + 1)  # 2 ceil(sqrt(D+1)), since D is nonsquare


def bound_a(f, d):
    x0 = lower_trace(d)
    previous, current, h = 2, x0, 0
    while current * current <= 4 * (f + 1):
        h += 1
        previous, current = current, x0 * current - previous
    return h


def trace_pair(x0, h):
    # Returns C_h,C_(h+1) by doubling, independently of bound_a's walk.
    if h == 0:
        return 2, x0
    a, b = trace_pair(x0, h // 2)
    even, odd = a * a - 2, a * b - x0
    return (even, odd) if h % 2 == 0 else (odd, b * b - 2)


def bound_b(f, d):
    # Independently derive the same trace bound from the smallest possible y.
    ymin = 1 if d % 8 == 5 else 2
    x0 = iroot(d * ymin * ymin + 3, 2) + 1
    if ymin == 2 and x0 % 2:
        x0 += 1
    lo, hi = 0, 1
    while trace_pair(x0, hi)[0] ** 2 <= 4 * (f + 1):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if trace_pair(x0, mid)[0] ** 2 <= 4 * (f + 1):
            lo = mid
        else:
            hi = mid
    return lo


def iroot(value, k):
    assert value >= 0 and k >= 1
    if value == 0 or k == 1:
        return value
    x = 1 << ((value.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + value // x ** (k - 1)) // k
        if y >= x:
            assert x**k <= value < (x + 1) ** k
            return x
        x = y


def admissible_a(f, o, h_bound):
    return [h for h in range(3, h_bound + 1) if o**h <= (4 * h * h) ** h * f]


def admissible_b(f, o, h_bound):
    return [h for h in range(3, h_bound + 1) if o <= iroot(f * pow(4 * h * h, h), h)]


def factor_trial(value):
    result = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            result[p] = result.get(p, 0) + 1
            value //= p
        p += 1
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


def check_fundamental(d, x, y):
    assert x * x - d * y * y == 4
    assert (d % 4 == 1 and x % 2 == y % 2) or (x % 2 == y % 2 == 0)
    for a in range(3, x):
        delta = a * a - 4
        if delta > 0 and delta % d == 0:
            b = isqrt(delta // d)
            if b * b == delta // d:
                assert not ((d % 4 == 1 and a % 2 == b % 2) or a % 2 == b % 2 == 0)


def unit_power(d, x, y, h):
    a, b = 2, 0
    for _ in range(h):
        an, bn = a * x + d * b * y, a * y + b * x
        assert an % 2 == bn % 2 == 0
        a, b = an // 2, bn // 2
    assert a * a - d * b * b == 4
    return a, b


def main(through):
    assert 7 <= through <= 1000
    spf = spf_table(through)
    primes_b = trial_primes(through)
    exponents, f = {}, 1
    rows = []
    for n in range(1, through + 1):
        f *= n
        value = n
        while value > 1:
            p = spf[value]
            exponents[p] = exponents.get(p, 0) + 1
            value //= p
        if n < 4:
            continue
        d, o = kernel_and_odd_mass(exponents)
        ha = bound_a(f, d)
        aa = admissible_a(f, o, ha)
        fb = factorial(n)
        eb = {p: legendre(n, p) for p in primes_b if p <= n}
        squarepart_b = prod(pow(p, e // 2) for p, e in eb.items())
        assert fb % (squarepart_b * squarepart_b) == 0
        db = fb // (squarepart_b * squarepart_b)
        ob = 1
        for p, e in eb.items():
            if p > 3 and e - 2 * (e // 2) == 1:
                ob *= pow(p, e)
        hb = bound_b(fb, db)
        ab = admissible_b(fb, ob, hb)
        assert (f, d, o, ha, aa) == (fb, db, ob, hb, ab)
        rows.append([n, d, o, ha, aa])

    certified = [n for n, d, o, h, a in rows if not a]
    automatic = [n for n, d, o, h, a in rows if h <= 2]
    coarse = [n for n, d, o, h, a in rows if o**3 > 64 * h**6 * factorial(n)]
    unresolved = [n for n, d, o, h, a in rows if a]
    payload = json.dumps(rows, separators=(",", ":")).encode()
    print("factorial_range", [4, through], "rows", len(rows))
    print("methods_agree", len(rows), "max_H", max(row[3] for row in rows))
    print("H_at_most_2", len(automatic), automatic)
    print("coarse_certificate", len(coarse))
    print("all_h_certificate", len(certified), "unresolved", len(unresolved))
    print("unresolved", unresolved)
    print("canonical_rows_sha256", hashlib.sha256(payload).hexdigest())

    print("known_Brown_controls: n D h trace_H h_admitted")
    for n, d, x, y, h in [(4, 6, 10, 4, 1), (5, 30, 22, 4, 1), (7, 35, 12, 2, 2)]:
        check_fundamental(d, x, y)
        a, b = unit_power(d, x, y, h)
        assert a % 2 == b % 2 == 0
        t, s = a // 2, b // 2
        f = factorial(n)
        assert f == t * t - 1 == d * s * s
        o = kernel_and_odd_mass(factor_trial(f))[1]
        hmax = bound_a(f, d)
        admitted = h <= hmax and o**h <= (4 * h * h) ** h * f
        assert admitted
        print(n, d, h, hmax, admitted)

    print("nonfactorial_controls: t F D actual_h H admissible_h_ge_3")
    for d, x, y, powers in [
        (2, 6, 4, (3, 4, 5, 6)),
        (3, 4, 2, (3, 4, 5, 6)),
        (5, 3, 1, (3, 6, 9, 12)),
    ]:
        check_fundamental(d, x, y)
        for h in powers:
            a, b = unit_power(d, x, y, h)
            assert a % 2 == b % 2 == 0
            t, s = a // 2, b // 2
            f = t * t - 1
            assert f == d * s * s
            ef = factor_trial(f)
            df, o = kernel_and_odd_mass(ef)
            assert df == d
            # Independently factor the two neighbouring factors.
            e2 = factor_trial(t - 1)
            for p, e in factor_trial(t + 1).items():
                e2[p] = e2.get(p, 0) + e
            assert ef == e2
            assert bound_a(f, d) == bound_b(f, d)
            hmax = bound_a(f, d)
            aa = admissible_a(f, o, hmax)
            ab = admissible_b(f, kernel_and_odd_mass(e2)[1], hmax)
            assert aa == ab and h in aa
            assert not o**3 > 64 * hmax**6 * f
            print(t, f, d, h, hmax, aa)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=1000)
    main(parser.parse_args().through)
```

### Exact stdout

```text
factorial_range [4, 1000] rows 997
methods_agree 997 max_H 9
H_at_most_2 7 [4, 5, 7, 8, 9, 13, 19]
coarse_certificate 775
all_h_certificate 783 unresolved 214
unresolved [6, 10, 11, 12, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 37, 38, 39, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 63, 64, 68, 76, 77, 78, 79, 82, 83, 86, 88, 89, 95, 96, 97, 98, 102, 103, 104, 110, 111, 112, 113, 114, 116, 130, 131, 132, 140, 141, 142, 143, 144, 165, 166, 167, 175, 180, 181, 190, 191, 192, 193, 194, 195, 196, 197, 230, 232, 233, 240, 241, 242, 243, 244, 247, 248, 249, 250, 251, 252, 273, 274, 275, 276, 277, 278, 279, 287, 288, 289, 295, 296, 298, 299, 300, 310, 311, 325, 326, 327, 328, 336, 337, 338, 339, 364, 366, 368, 369, 370, 371, 372, 373, 415, 416, 417, 430, 431, 432, 433, 468, 480, 482, 511, 512, 513, 514, 527, 528, 529, 595, 596, 597, 612, 613, 614, 623, 627, 628, 649, 672, 673, 674, 675, 676, 677, 678, 686, 687, 688, 702, 703, 714, 720, 728, 729, 735, 755, 765, 766, 815, 816, 817, 818, 852, 853, 855, 856, 857, 875, 876, 877, 878, 879, 897, 898, 899, 900, 901, 902, 913, 914, 950, 951, 960, 961, 962, 963, 964, 975, 976, 977, 978, 985]
canonical_rows_sha256 ac7e7fb3fc628587d8fd4d091ede8b219cef8ab57bc94fa03a28131b5a0b3631
known_Brown_controls: n D h trace_H h_admitted
4 6 1 1 True
5 30 1 1 True
7 35 2 2 True
nonfactorial_controls: t F D actual_h H admissible_h_ge_3
99 9800 2 3 4 [3, 4]
577 332928 2 4 5 [3, 4, 5]
3363 11309768 2 5 6 [3, 4, 5, 6]
19601 384199200 2 6 8 [3, 4, 5, 6, 7, 8]
26 675 3 3 3 [3]
97 9408 3 4 4 [3, 4]
362 131043 3 5 5 [3, 4, 5]
1351 1825200 3 6 6 [3, 4, 5, 6]
9 80 5 3 3 [3]
161 25920 5 6 6 [3, 4, 5, 6]
2889 8346320 5 9 9 [3, 4, 5, 6, 7, 8, 9]
51841 2687489280 5 12 12 [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
```

The canonical row hash identifies all 997 finite records, not an infinite proof. The script reconstructs the rows without external files.

## Appendix D — Initial standalone manuscript validation record

Python used: **3.12.16 (main, Oct 26 2026, 14:08:45) [Clang 23.1.3 ]**.

All three Python blocks were extracted from the assembled Markdown into a fresh scratch replay directory and executed with the commands below. Each exited **0**, produced no stderr, and reproduced the stdout embedded above. Their bytes matched the source versions used for the reported experiments.

```sh
python3 unit_order_checks.py
python3 wilson_quartic_check.py
python3 odd_block_certificate.py --through 1000
```

| Embedded script | SHA-256 of extracted UTF-8 bytes, including final newline | Exit |
|---|---|---:|
| unit_order_checks.py | 14b90a2aea06af9033e3d789ebf86af5605ff91a1d865f8f59dfea4d4d5e1e84 | 0 |
| wilson_quartic_check.py | 605f6db47b78f78fde72d32aae2db4859f3d5b23c54ec6703f8f4a2615f19487 | 0 |
| odd_block_certificate.py | 347064ff687c9e3972128ec32bf2d4f18b9c9efb0860ac732a28ab4036c9ddc4 | 0 |

Structural validation checked the three complete Python blocks, balanced fences, absence of unfilled placeholders and control characters, and source-file blob hashes. This verifies document assembly and reproducibility, not a formal mathematical proof. No repository checker, owner-workspace checker, Lean build or axiom audit was available or run.


## Appendix E — Period-at-most-two classification

Save the complete program as `period_two_factorial.py` and run:

```sh
python3 -I period_two_factorial.py
```

```python
#!/usr/bin/env python3
"""Exact PRO-02 period-at-most-two classification; Python standard library."""

from hashlib import sha256
from math import comb, factorial, isqrt
import json


def primes_through(n):
    out = []
    for k in range(2, n + 1):
        if all(k % p for p in out if p * p <= k):
            out.append(k)
    return out


def kernel_legendre(n):
    D, s = 1, 1
    for p in primes_through(n):
        e, q = 0, n
        while q:
            q //= p
            e += q
        D *= p ** (e % 2)
        s *= p ** (e // 2)
    return D, s


def kernel_incremental(n):
    powers = {}
    F = 1
    for k in range(2, n + 1):
        F *= k
        x, p = k, 2
        while p * p <= x:
            while x % p == 0:
                powers[p] = powers.get(p, 0) + 1
                x //= p
            p += 1
        if x > 1:
            powers[x] = powers.get(x, 0) + 1
    s = 1
    for p, e in powers.items():
        s *= p ** (e // 2)
    return F // (s * s), s


def period_formula(D):
    a0 = isqrt(D)
    r = D - a0 * a0
    if r == 1:
        return 1, 2 * a0 * a0 + 1, 2 * a0
    if 2 * a0 % r == 0:
        b = 2 * a0 // r
        return 2, a0 * b + 1, b
    return None


def period_cf(D):
    a0 = isqrt(D)
    m, q, a = 0, 1, a0
    for length in (1, 2):
        m = q * a - m
        q = (D - m * m) // q
        a = (a0 + m) // q
        if (m, q, a) == (a0, 1, 2 * a0):
            return length
    return None


def maximal_by_cube(D, a, b):
    """Integer positive generator is maximal or the cube of a half unit."""
    if D % 8 == 5:
        lo, hi = 3, 2 * a + 1
        while lo < hi:
            x = (lo + hi) // 2
            if x * x * x - 3 * x < 2 * a:
                lo = x + 1
            else:
                hi = x
        x = lo
        if x % 2 and x * x * x - 3 * x == 2 * a:
            y2, rem = divmod(x * x - 4, D)
            y = isqrt(y2)
            if not rem and y % 2 and y * y == y2:
                assert y * (x * x - 1) == 2 * b
                return x, y
    return 2 * a, 2 * b


def maximal_by_scan(D, bound):
    """Independent exhaustive positive-coefficient maximal-order search."""
    for y in range(1, bound + 1):
        x = isqrt(D * y * y + 4)
        if x * x != D * y * y + 4:
            continue
        if D % 4 == 1:
            if (x - y) % 2:
                continue
        elif x % 2 or y % 2:
            continue
        return x, y
    raise AssertionError("known integer unit not reached")


def direct_exponent(D, s, x, y):
    F = D * s * s
    m = isqrt(F + 1)
    if m * m != F + 1:
        return None
    X, Y, h = 2, 0, 0
    while Y < 2 * s:
        X, Y = (X * x + D * Y * y) // 2, (X * y + Y * x) // 2
        h += 1
    assert (X, Y) == (2 * m, 2 * s)
    return h


def main():
    assert factorial(14) >= 14**2 * 4**14
    assert factorial(57) >= 4 * 57**4 * 16**57
    # Monotonicity continues the inequalities: n²>4(n+1) for n>=14,
    # and n⁴>16(n+1)³ for n>=57. Each ratio is increasing in n.
    print("h=1 cutoff 14; h=2 cutoff 57; exact base inequalities passed")
    rows, small, identity_hits = [], [], []
    for n in range(2, 57):
        D, s = kernel_legendre(n)
        assert (D, s) == kernel_incremental(n)
        assert D * s * s == factorial(n)
        m = n // 2
        bound = comb(2 * m, m) * (n if n % 2 else 1)
        assert D <= bound < n * 2 ** (n - 1)
        f, c = period_formula(D), period_cf(D)
        assert (f[0] if f else None) == c
        if f is None:
            rows.append([n, D, s, None, None, None, []])
            continue
        length, a, b = f
        assert a * a - D * b * b == 1
        assert b * b < 4 * D and a < 2 * D
        x, y = maximal_by_cube(D, a, b)
        assert (x, y) == maximal_by_scan(D, 2 * b)
        hits = ([1] if y == 2 * s else []) + ([2] if x * y == 2 * s else [])
        h = direct_exponent(D, s, x, y)
        assert hits == ([h] if h in (1, 2) else [])
        small.append([n, D, length, x, y, h])
        identity_hits.extend([[n, v] for v in hits])
        rows.append([n, D, s, length, x, y, hits])
    print("range 2..56; factorial kernels and period decisions agree: 55")
    print("period<=2 controls [n,D,period,x,y,Brown_h]", small)
    print("coefficient identity hits [n,h]", identity_hits)
    assert identity_hits == [[4, 1], [5, 1], [7, 2]]
    # Negative controls: arbitrarily large nonfactorial period-two units.
    retained = 0
    for a0 in range(2, 1000):
        D, a, b = a0 * a0 + 2, a0 * a0 + 1, a0
        if any(D % (p * p) == 0 for p in primes_through(isqrt(D))):
            continue
        assert a * a - D * b * b == 1
        assert period_cf(D) == 2
        F1 = D * b * b
        F2 = D * (2 * a * b) ** 2
        assert F1 + 1 == a * a
        assert F2 + 1 == (2 * a * a - 1) ** 2
        assert F1 < 4 * D * D and F2 < 64 * D**4
        retained += 1
        if retained == 100:
            break
    assert retained == 100
    print("100 nonfactorial period-two controls retain both Pell identities")
    print(
        "canonical_rows_sha256",
        sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest(),
    )


if __name__ == "__main__":
    main()
```

Actual stdout (exit 0; no stderr):

```text
h=1 cutoff 14; h=2 cutoff 57; exact base inequalities passed
range 2..56; factorial kernels and period decisions agree: 55
period<=2 controls [n,D,period,x,y,Brown_h] [[2, 2, 1, 6, 4, None], [3, 6, 2, 10, 4, None], [4, 6, 2, 10, 4, 1], [5, 30, 2, 22, 4, 1], [6, 5, 1, 3, 1, None], [7, 35, 2, 12, 2, 2], [12, 231, 2, 152, 10, None], [18, 12155, 2, 882, 8, None], [23, 4056234, 2, 426970, 212, None], [26, 104006, 2, 1290, 4, None]]
coefficient identity hits [n,h] [[4, 1], [5, 1], [7, 2]]
100 nonfactorial period-two controls retain both Pell identities
canonical_rows_sha256 56b90bd0f071ca1ee446d404dc34ce9e1455ce582272d7883c6aee39f2fdf342
```

Extracted script SHA-256: `a5d34cedcb91a195df96e34a7de680a2c92808b2cf688813e574e9d231a7f78a`.

## Appendix F — Arbitrary-sign primitive-unit checks

Save the complete program as `signed_family_checks.py` and run:

```sh
python3 -I signed_family_checks.py
```

```python
#!/usr/bin/env python3
"""PRO-02 signed local-profile construction; Python 3 standard library only."""

from math import factorial, gcd, isqrt


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def squarefree_split(r, s):
    # Method 1: factor the coprime linear factors separately.
    assert gcd(r, s) == 1
    return all(e == 1 for e in factor(r).values()) and all(
        e == 1 for e in factor(s).values()
    )


def squarefree_whole(q):
    # Method 2: direct trial square-divisibility, independent of the split.
    d = 2
    while d * d <= q:
        if q % (d * d) == 0:
            return False
        if q % d == 0:
            q //= d
        d += 1
    return True


def norm_one_cf(D):
    a0 = isqrt(D)
    assert a0 * a0 < D
    m, d, a = 0, 1, a0
    hm2, hm1, km2, km1 = 0, 1, 1, 0
    negative = False
    while True:
        A, B = a * hm1 + hm2, a * km1 + km2
        norm = A * A - D * B * B
        negative |= norm == -1
        if norm == 1:
            return A, B, negative
        hm2, hm1, km2, km1 = hm1, A, km1, B
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d


def maximal_cf(D):
    A, B, negative = norm_one_cf(D)
    if D % 8 == 5:
        lo, hi = 2, 3
        while hi**3 - 3 * hi < 2 * A:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid**3 - 3 * mid < 2 * A:
                lo = mid + 1
            else:
                hi = mid
        x = lo
        den = x * x - 1
        if x**3 - 3 * x == 2 * A and 2 * B % den == 0:
            y = 2 * B // den
            if x % 2 == y % 2 == 1 and x * x - D * y * y == 4:
                return (x, y), negative
    return (2 * A, 2 * B), negative


def maximal_scan(D, last_y):
    # Method independent of continued fractions: all possible coefficients.
    positive = None
    negative = False
    for y in range(1, last_y + 1):
        for norm in (1, -1):
            target = D * y * y + 4 * norm
            if target < 0:
                continue
            x = isqrt(target)
            valid = (D % 4 == 1 and (x - y) % 2 == 0) or (x % 2 == y % 2 == 0)
            if x > 0 and valid and x * x == target:
                if norm == 1 and positive is None:
                    positive = (x, y)
                if norm == -1:
                    negative = True
    return positive, negative


def valuation(a, p):
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def construct(N, A, M):
    F = factorial(N)
    fs = factor(F)
    D0, b, rad = 1, 1, 1
    for p, e in fs.items():
        D0 *= p ** (e % 2)
        b *= p ** (e // 2)
        rad *= p
    assert F // 4 % A == 0
    B = F // (4 * A)
    assert gcd(A, B) == 1
    if B == 1:
        r0, s0 = 0, 1
    else:
        r0 = (-pow(A, -1, B)) % B
        s0 = (A * r0 + 1) // B
    assert B * s0 - A * r0 == 1
    poly = lambda j: (r0 + B * j) * (s0 + A * j)
    L = rad * M
    j0, modulus = 0, 1
    for p, e in factor(L).items():
        roots = [r for r in range(p) if (poly(r) - 1) % p == 0]
        assert len(roots) == 1
        r, q = roots[0], p
        for _ in range(1, e):
            roots = [
                r + c * q for c in range(p) if (poly(r + c * q) - 1) % (q * p) == 0
            ]
            assert len(roots) == 1
            r, q = roots[0], q * p
        j0 += modulus * ((r - j0) * pow(modulus, -1, q) % q)
        modulus *= q
        j0 %= modulus
    assert modulus == L
    j, rejected = j0, 0
    while True:
        r, s = r0 + B * j, s0 + A * j
        if r > 0 and s > 0:
            Q, D = r * s, D0 * r * s
            sf = squarefree_split(r, s)
            assert sf == squarefree_whole(Q)
            if sf and Q > 1 and 4 * D > b * b + 4:
                break
        rejected += 1
        j += L
    m = 2 * A * r + 1
    assert m + 1 == 2 * B * s
    assert m * m - 1 == F * Q == D * b * b
    assert Q % M == 1 % M and gcd(Q, F) == 1
    assert all(e == 1 for e in factor(D).values())
    for p, e in fs.items():
        if p == 2:
            side = m - 1 if A % 2 == 0 else m + 1
            assert valuation(side, 2) == e - 1
        else:
            side = m - 1 if A % p == 0 else m + 1
            assert valuation(side, p) == e
    cf = maximal_cf(D)
    scan = maximal_scan(D, 2 * b)
    assert cf == scan == ((2 * m, 2 * b), False)
    return (N, A, B, M, j, rejected, r, s, Q, D, m, b)


def main():
    controls = ((2, 3, 2), (3, 7, 4), (5, 9, 4), (6, 5, 2), (30, 11, 2), (35, 71, 12))
    for D, a, b in controls:
        assert a * a - D * b * b == 1
        cf = maximal_cf(D)
        scan = maximal_scan(D, 2 * b)
        assert cf == scan
        primitive = cf[0] == (2 * a, 2 * b)
        bound = 4 * D > b * b + 4
        assert not bound or (primitive and not cf[1])
        print(
            f"control D={D} a={a} b={b}: "
            f"eta={cf[0]}/2 primitive={primitive} "
            f"negative_norm={cf[1]} strict_bound={bound}"
        )
    for inputs in ((6, 20, 1), (6, 20, 21600), (7, 20, 1), (8, 160, 1)):
        N, A, B, M, j, rejected, r, s, Q, D, m, b = construct(*inputs)
        print(
            f"signed N={N} A={A} B={B} M={M}: j={j} "
            f"rejected={rejected} r={r} s={s} Q={Q} D={D} "
            f"eta={m}+{b}sqrt(D)"
        )
    print(
        "Four signed constructions: squarefreeness, unit minima and "
        "negative-norm decisions agree by two independent methods."
    )


if __name__ == "__main__":
    main()
```

Actual stdout (exit 0; no stderr):

```text
control D=2 a=3 b=2: eta=(6, 4)/2 primitive=True negative_norm=True strict_bound=False
control D=3 a=7 b=4: eta=(4, 2)/2 primitive=False negative_norm=False strict_bound=False
control D=5 a=9 b=4: eta=(3, 1)/2 primitive=False negative_norm=True strict_bound=False
control D=6 a=5 b=2: eta=(10, 4)/2 primitive=True negative_norm=False strict_bound=True
control D=30 a=11 b=2: eta=(22, 4)/2 primitive=True negative_norm=False strict_bound=True
control D=35 a=71 b=12: eta=(12, 2)/2 primitive=False negative_norm=False strict_bound=False
signed N=6 A=20 B=9 M=1: j=35 rejected=1 r=319 s=709 Q=226171 D=1130855 eta=12761+12sqrt(D)
signed N=6 A=20 B=9 M=21600: j=69065 rejected=0 r=621589 s=1381309 Q=858606480001 D=4293032400005 eta=24863561+12sqrt(D)
signed N=7 A=20 B=63 M=1: j=27 rejected=0 r=1723 s=547 Q=942481 D=32986835 eta=68921+12sqrt(D)
signed N=8 A=160 B=63 M=1: j=91 rejected=0 r=5783 s=14687 Q=84934921 D=5945444470 eta=1850561+24sqrt(D)
Four signed constructions: squarefreeness, unit minima and negative-norm decisions agree by two independent methods.
```

Extracted script SHA-256: `e431d5224ec5f678c94db993c5bd76460e992d9752402ec9c9eb1339f9cb54c3`.

## Appendix G — All-offset quartic experiment

Save the complete program as `wilson_all_offsets.py` and run:

```sh
python3 -I wilson_all_offsets.py
```

```python
#!/usr/bin/env python3
"""Exact checks for PRO-02 Wilson quartics; standard library only.

Method A uses direct factorials and exhaustive quartic root counts.
Method B uses Wilson residues, Tonelli--Shanks, and Euler's criterion.
The prime lists are independently obtained by sieve and trial division.
All decisions are integer decisions. Prime frequencies do not prove densities.
"""

from collections import Counter
from hashlib import sha256
from itertools import permutations
from math import factorial, isqrt
import json


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for q in range(2, isqrt(limit) + 1):
        if flags[q]:
            flags[q * q : limit + 1 : q] = b"\x00" * ((limit - q * q) // q + 1)
    return [q for q in range(2, limit + 1) if flags[q]]


def trial_primes(limit):
    return [
        q for q in range(2, limit + 1) if all(q % k for k in range(2, isqrt(q) + 1))
    ]


def legendre(a, p):
    z = pow(a % p, (p - 1) // 2, p)
    return -1 if z == p - 1 else z


def sqrt_mod(a, p):
    a %= p
    if a == 0:
        return 0
    assert legendre(a, p) == 1
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    odd = p - 1
    power = 0
    while odd % 2 == 0:
        odd //= 2
        power += 1
    z = 2
    while legendre(z, p) != -1:
        z += 1
    c, x, t, m = pow(z, odd, p), pow(a, (odd + 1) // 2, p), pow(a, odd, p), power
    while t != 1:
        j, square = 0, t
        while square != 1:
            square = square * square % p
            j += 1
        assert j < m
        b = pow(c, 1 << (m - j - 1), p)
        x = x * b % p
        t = t * b * b % p
        c = b * b % p
        m = j
    assert x * x % p == a
    return x


def roots_b(r, p):
    """Count distinct roots of 4U^4-4U^2=r without enumeration."""
    c = (1 + r) % p
    if legendre(c, p) == -1:
        return 0
    w = sqrt_mod(c, p)
    half = pow(2, -1, p)
    values = {(1 + w) * half % p, (1 - w) * half % p}
    return sum(1 if a == 0 else 2 if legendre(a, p) == 1 else 0 for a in values)


def direct_data(p):
    fac = [1] * p
    for j in range(1, p):
        fac[j] = fac[j - 1] * j % p
    roots = Counter((4 * u * u * (u * u - 1)) % p for u in range(p))
    squares = {u * u % p for u in range(p)}
    return fac, roots, squares


def small_offset_rule(p, d):
    if d == 1:
        return p % 8 in (1, 7)
    if d == 3:
        return p % 16 in (1, 15)
    if p % 8 == 7:
        return True
    if p % 8 != 1:
        return False
    target = 1 if ((p - 1) // 8) % 2 == 0 else p - 1
    return pow(2, (p - 1) // 4, p) == target


def main():
    limit, max_d = 10000, 20
    primes = sieve(limit)
    assert primes == trial_primes(limit)
    rows = []
    hist = {d: Counter() for d in range(1, max_d + 1)}
    small = Counter()
    total = 0
    for p in primes:
        if p < 5:
            continue
        fac, image_counts, squares = direct_data(p)
        pattern = []
        for d in range(1, max_d + 1):
            if p < d + 4:
                continue
            direct = fac[p - d]
            r = (1 if d % 2 == 0 else -1) * pow(factorial(d - 1), -1, p) % p
            assert direct == r
            count_a, count_b = image_counts[direct], roots_b(r, p)
            assert count_a == count_b, (p, d, count_a, count_b)
            ordinary_a = (direct + 1) % p in squares
            ordinary_b = legendre(r + 1, p) >= 0
            assert ordinary_a == ordinary_b
            total += 1
            hist[d]["total"] += 1
            hist[d]["pass"] += count_a > 0
            hist[d]["extra"] += ordinary_a and count_a == 0
            if (r + 1) % p == 0:
                hist[d]["degenerate"] += 1
            else:
                hist[d]["good_roots_" + str(count_a)] += 1
            rows.append([p, d, r, count_a, ordinary_a])
            if d <= 3:
                assert (count_a > 0) == small_offset_rule(p, d)
                pattern.append("P" if count_a else "F")
        if len(pattern) == 3:
            small["".join(pattern)] += 1

    print(
        "prime_bound",
        limit,
        "offset_range",
        [1, max_d],
        "comparisons",
        total,
        "mismatches",
        0,
    )
    for d, h in hist.items():
        print(
            "d",
            d,
            "tested",
            h["total"],
            "pass",
            h["pass"],
            "extra",
            h["extra"],
            "degenerate",
            h["degenerate"],
            "good_roots_0_2_4",
            [h["good_roots_" + str(j)] for j in (0, 2, 4)],
        )
    print("triple_patterns_p_ge_7", dict(sorted(small.items())))

    all_residue_checks = 0
    for p in primes:
        if p < 3 or p > 101:
            continue
        direct = Counter(4 * u * u * (u * u - 1) % p for u in range(p))
        for r in range(p):
            assert direct[r] == roots_b(r, p)
            all_residue_checks += 1
    print("all_residue_controls_odd_primes_through_101", all_residue_checks, "agree")

    controls = 0
    for u in range(2, 101):
        F, t = 4 * u * u * (u * u - 1), 2 * u * u - 1
        assert F + 1 == t * t
        for p in (5, 7, 17, 31):
            assert roots_b(F % p, p) > 0
            controls += 1
    for d in range(1, max_d + 1):
        p = 7 + d
        if p in primes:
            assert roots_b(factorial(7) % p, p) > 0
    print(
        "nonfactorial_t2_minus_1_controls",
        controls,
        "pass; n=7 retained at all tested prime offsets",
    )

    # D4 as the eight permutations preserving opposite root pairs.
    neg = (1, 0, 3, 2)
    group = [
        g
        for g in permutations(range(4))
        if all(g[neg[j]] == neg[g[j]] for j in range(4))
    ]
    assert len(group) == 8
    root_hist = Counter(sum(g[j] == j for j in range(4)) for g in group)
    extra = sum(g[0] in (0, 1) and not any(g[j] == j for j in range(4)) for g in group)
    assert root_hist == {0: 5, 2: 2, 4: 1}
    assert extra == 1
    print(
        "D4_exact_element_counts_roots", dict(sorted(root_hist.items())), "extra", extra
    )

    # Gal(Q(zeta16, fourth_root(2))/Q): sigma=(a,b), zeta->zeta^a, alpha->i^b alpha.
    G = [
        (a, b)
        for a in range(1, 16, 2)
        for b in range(4)
        if b % 2 == (0 if a % 8 in (1, 7) else 1)
    ]

    def multiply(g, h):
        a, b = g
        c, e = h
        return (a * c % 16, (b + a * e) % 4)

    def pattern(g):
        a, b = g
        one = a % 8 in (1, 7)
        two = a % 8 == 7 or (a == 1 and b == 0) or (a == 9 and b == 2)
        three = a in (1, 15)
        return "".join("P" if z else "F" for z in (one, two, three))

    assert len(G) == 16
    for g in G:
        inv = next(h for h in G if multiply(g, h) == (1, 0))
        for h in G:
            assert multiply(g, h) in G
            assert pattern(multiply(multiply(g, h), inv)) == pattern(h)
    exact_patterns = Counter(pattern(g) for g in G)
    assert exact_patterns == {"FFF": 8, "PFF": 1, "PFP": 1, "PPF": 3, "PPP": 3}
    print("degree16_exact_pattern_counts", dict(sorted(exact_patterns.items())))

    # Theorem input controls; these checks do not replace the proof for all d.
    for d in range(4, 101):
        m, M = d - 1, factorial(d - 1)
        assert isqrt(M) ** 2 != M
        if m % 2 == 0:
            assert M % 3 == 0 and (M - 1) % 3 == 2
    print("factorial_squareclass_controls_d4_through_100", "pass")
    encoded = json.dumps(rows, separators=(",", ":"), sort_keys=True).encode()
    print("canonical_rows_sha256", sha256(encoded).hexdigest())


if __name__ == "__main__":
    main()
```

Actual stdout (exit 0; no stderr):

```text
prime_bound 10000 offset_range [1, 20] comparisons 24467 mismatches 0
d 1 tested 1227 pass 603 extra 624 degenerate 1227 good_roots_0_2_4 [0, 0, 0]
d 2 tested 1226 pass 454 extra 149 degenerate 0 good_roots_0_2_4 [772, 308, 146]
d 3 tested 1226 pass 299 extra 304 degenerate 0 good_roots_0_2_4 [927, 0, 299]
d 4 tested 1225 pass 456 extra 151 degenerate 0 good_roots_0_2_4 [769, 308, 148]
d 5 tested 1225 pass 447 extra 152 degenerate 1 good_roots_0_2_4 [778, 304, 142]
d 6 tested 1225 pass 439 extra 164 degenerate 1 good_roots_0_2_4 [785, 305, 134]
d 7 tested 1225 pass 447 extra 145 degenerate 1 good_roots_0_2_4 [778, 308, 138]
d 8 tested 1224 pass 462 extra 155 degenerate 1 good_roots_0_2_4 [762, 314, 147]
d 9 tested 1224 pass 462 extra 131 degenerate 2 good_roots_0_2_4 [762, 311, 149]
d 10 tested 1223 pass 439 extra 166 degenerate 3 good_roots_0_2_4 [782, 302, 136]
d 11 tested 1223 pass 426 extra 155 degenerate 1 good_roots_0_2_4 [796, 291, 135]
d 12 tested 1223 pass 440 extra 150 degenerate 0 good_roots_0_2_4 [783, 300, 140]
d 13 tested 1223 pass 439 extra 157 degenerate 0 good_roots_0_2_4 [784, 309, 130]
d 14 tested 1222 pass 471 extra 155 degenerate 1 good_roots_0_2_4 [750, 316, 155]
d 15 tested 1222 pass 461 extra 146 degenerate 0 good_roots_0_2_4 [761, 314, 147]
d 16 tested 1221 pass 456 extra 176 degenerate 2 good_roots_0_2_4 [764, 312, 143]
d 17 tested 1221 pass 481 extra 162 degenerate 1 good_roots_0_2_4 [740, 329, 151]
d 18 tested 1221 pass 463 extra 137 degenerate 1 good_roots_0_2_4 [757, 302, 161]
d 19 tested 1221 pass 423 extra 160 degenerate 1 good_roots_0_2_4 [797, 294, 129]
d 20 tested 1220 pass 492 extra 163 degenerate 1 good_roots_0_2_4 [728, 342, 149]
triple_patterns_p_ge_7 {'FFF': 623, 'PFF': 74, 'PFP': 75, 'PPF': 230, 'PPP': 224}
all_residue_controls_odd_primes_through_101 1159 agree
nonfactorial_t2_minus_1_controls 396 pass; n=7 retained at all tested prime offsets
D4_exact_element_counts_roots {0: 5, 2: 2, 4: 1} extra 1
degree16_exact_pattern_counts {'FFF': 8, 'PFF': 1, 'PFP': 1, 'PPF': 3, 'PPP': 3}
factorial_squareclass_controls_d4_through_100 pass
canonical_rows_sha256 b3dd4f857003a8a244f16cdd948d5d01b3c0865870985ea4eddb607d673330ed
```

Extracted script SHA-256: `2c0103471f9c2d45b89b1dea6b3f1ca1b404597b5828b0f58d287db1a4ab4908`.

## Appendix H — Capacity and digit-dynamics experiment

Save the complete program as `capacity_digit_check.py` and run:

```sh
python3 -I capacity_digit_check.py
```

```python
#!/usr/bin/env python3
"""Exact independent replays for factorial coefficient capacity and digit laws.

Run with Python 3.12+: python3 -I capacity_digit_check.py
No third-party packages, network requests, or floating-point decisions.
"""

from collections import Counter
from hashlib import sha256
from math import factorial, isqrt


BOUND = 10000
ODD_COUNTS = ((3, 10), (5, 7), (7, 6), (11, 5), (13, 5))
DYADIC_DIGITS = 20
ODD_PARTS = (1, 1, 1, 3, 3, 7, 7, 1)


def smallest_prime_factors(limit):
    result = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if result[p] == p:
            for j in range(p * p, limit + 1, p):
                if result[j] == j:
                    result[j] = p
    return result


def kernel_capacity(exponents, kernel):
    value = 1
    e2 = exponents.get(2, 0)
    if (e2 == 4 and kernel % 8 == 3) or (e2 >= 6 and e2 % 2 == 0 and kernel % 8 == 7):
        value *= 2 ** ((e2 - 2) // 2)
    for p, e in exponents.items():
        if p > 2 and e % 2 == 0 and pow(-kernel % p, (p - 1) // 2, p) == 1:
            value *= p ** (e // 2)
    return value


def capacity_method_a(limit):
    """Incremental factorization; explicit squarefree kernel; Euler symbols."""
    factors = smallest_prime_factors(limit)
    exponents = {}
    kernel = 1
    fact = 1
    result = []
    for n in range(1, limit + 1):
        fact *= n
        remaining = n
        while remaining > 1:
            p = factors[remaining]
            remaining //= p
            exponents[p] = exponents.get(p, 0) + 1
            kernel = kernel // p if kernel % p == 0 else kernel * p
        if n >= 4:
            value = kernel_capacity(exponents, kernel)
            result.append((n, value, 4 * value * value * (value * value - 1) >= fact))
    return result


def trial_primes(limit):
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


def legendre_exponent(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def digit_factorial_bits(p):
    """Nonsquare bits for d!, computed from an explicit quadratic-residue set."""
    residues = {(a * a) % p for a in range(1, p)}
    result = [0] * p
    fact = 1
    for d in range(1, p):
        fact = fact * d % p
        result[d] = int(fact not in residues)
    return result


def odd_factorial_mod_eight(n):
    result = 1
    while n:
        result = result * ODD_PARTS[n % 8] % 8
        n //= 2
    return result


def capacity_method_b(limit):
    """Legendre valuations; base-p digit characters; no squarefree kernel."""
    primes = trial_primes(limit // 2)
    bits = {p: digit_factorial_bits(p) for p in primes if p > 2}
    result = []
    for n in range(4, limit + 1):
        value = 1
        e2 = legendre_exponent(n, 2)
        w2 = odd_factorial_mod_eight(n)
        if (e2 == 4 and w2 == 3) or (e2 >= 6 and e2 % 2 == 0 and w2 == 7):
            value *= 2 ** ((e2 - 2) // 2)
        for p in primes:
            if p == 2:
                continue
            if 2 * p > n:
                break
            e = legendre_exponent(n, p)
            if e % 2:
                continue
            t = n
            character_bit = 0
            while t:
                t, d = divmod(t, p)
                character_bit ^= bits[p][d]
            if character_bit == ((p - 1) // 2) % 2:
                value *= p ** (e // 2)
        # Equivalent square comparison, using an independently computed factorial.
        result.append((n, value, (2 * value * value - 1) ** 2 >= factorial(n) + 1))
    return result


def odd_state_transition(state, d, factorial_bits):
    a, b, c = state
    return ((a + d) % 2, (b + a) % 2, c ^ factorial_bits[d])


def odd_automaton_counts(p, length):
    bits = digit_factorial_bits(p)
    counts = Counter({(0, 0, 0): 1})
    for _ in range(length):
        next_counts = Counter()
        for state, number in counts.items():
            for d in range(p):
                next_counts[odd_state_transition(state, d, bits)] += number
        counts = next_counts
    return counts


def odd_direct_counts(p, length):
    counts = Counter()
    e = 0
    unit = 1
    for n in range(p**length):
        if n:
            part = n
            while part % p == 0:
                part //= p
                e += 1
            unit = unit * part % p
        bit = int(pow(unit, (p - 1) // 2, p) != 1)
        digit_bit = bit ^ (((p - 1) // 2) % 2 * (e % 2))
        counts[(n % 2, e % 2, digit_bit)] += 1
    return counts


def odd_fourier_eligible(p, length):
    characters = [1 - 2 * bit for bit in digit_factorial_bits(p)]
    ordinary_sum = sum(characters)
    alternating_sum = sum((-1) ** d * value for d, value in enumerate(characters))
    sign = (-1) ** ((p - 1) // 2)
    a = (length + 1) // 2
    b = length // 2
    numerator = (
        p**length
        + p**a
        + sign * (ordinary_sum**length + ordinary_sum**a * alternating_sum**b)
    )
    assert numerator % 4 == 0
    zero_exponent = (p + sign * ordinary_sum) // 2
    return numerator // 4 - zero_exponent


def dyadic_transition(state, d):
    a, b, w = state
    return ((2 * a + d) % 4, (b + a) % 2, w * ODD_PARTS[(2 * a + d) % 8] % 8)


def dyadic_automaton_counts(length):
    counts = Counter({(0, 0, 1): 1})
    for _ in range(length):
        next_counts = Counter()
        for state, number in counts.items():
            for d in (0, 1):
                next_counts[dyadic_transition(state, d)] += number
        counts = next_counts
    return counts


def dyadic_direct_counts(length):
    counts = Counter()
    e = 0
    unit = 1
    for n in range(2**length):
        if n:
            part = n
            while part % 2 == 0:
                part //= 2
                e += 1
            unit = unit * part % 8
        counts[(n % 4, e % 2, unit)] += 1
    return counts


def general_factorization(value):
    exponents = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            exponents[p] = exponents.get(p, 0) + 1
            value //= p
        p += 1
    if value > 1:
        exponents[value] = exponents.get(value, 0) + 1
    return exponents


def run():
    rows_a = capacity_method_a(BOUND)
    rows_b = capacity_method_b(BOUND)
    assert rows_a == rows_b
    survivors = [n for n, _, survives in rows_a if survives]
    digest = sha256()
    for n, value, survives in rows_a:
        digest.update(f"{n},{value:x},{int(survives)}\n".encode("ascii"))
    print(f"capacity range 4..{BOUND}; compared rows {len(rows_a)}; mismatches 0")
    print(f"capacity excluded {len(rows_a) - len(survivors)}; survivors {survivors}")
    print(f"capacity canonical rows SHA256 {digest.hexdigest()}")
    states = [(a, b, c) for c in (0, 1) for b in (0, 1) for a in (0, 1)]
    for p, length in ODD_COUNTS:
        counts_a = odd_automaton_counts(p, length)
        counts_b = odd_direct_counts(p, length)
        assert counts_a == counts_b
        sign = ((p - 1) // 2) % 2
        eligible = sum(counts_a[(a, 0, sign)] for a in (0, 1))
        # Exponent zero occurs exactly for n<p and is not an eligible block.
        eligible -= sum(bit == sign for bit in digit_factorial_bits(p))
        assert eligible == odd_fourier_eligible(p, length)
        print(
            f"odd p={p} length={length} range=0..{p**length - 1}: "
            f"states={[counts_a[s] for s in states]} positive_eligible={eligible}"
        )
    print(
        "odd exact Fourier count: agrees with both methods on all five prime-power blocks"
    )
    dyadic_a = dyadic_automaton_counts(DYADIC_DIGITS)
    dyadic_b = dyadic_direct_counts(DYADIC_DIGITS)
    assert dyadic_a == dyadic_b
    grouped = [
        sum(dyadic_a[(a, b, w)] for a in range(4)) for b in (0, 1) for w in (1, 3, 5, 7)
    ]
    generic_eligible = sum(dyadic_a[(a, 0, 7)] for a in range(4))
    print(
        f"dyadic length={DYADIC_DIGITS} range=0..{2**DYADIC_DIGITS - 1}: "
        f"grouped={grouped} generic_eligible={generic_eligible} "
        f"full_block_eligible={generic_eligible + 1}"
    )
    for n, expected in ((4, (0, 1, 3)), (12, (0, 0, 7)), (20, (0, 0, 5))):
        state = (0, 0, 1)
        for digit in bin(n)[2:]:
            state = dyadic_transition(state, int(digit))
        assert state == expected
    print("dyadic generator words 100,1100,10100: increments (1,3),(0,7),(0,5)")
    assert 7 in survivors and all(n not in survivors for n in (4, 5, 6))
    for a in range(2, 101):
        f = 4 * a * a * (a * a - 1)
        exponents = general_factorization(f)
        kernel = 1
        for p, e in exponents.items():
            if e % 2:
                kernel *= p
        value = kernel_capacity(exponents, kernel)
        assert value % a == 0 and 4 * value * value * (value * value - 1) >= f
    print("negative controls F=4a^2(a^2-1), a=2..100: all 99 retained")


if __name__ == "__main__":
    run()
```

Actual stdout (exit 0; no stderr):

```text
capacity range 4..10000; compared rows 9997; mismatches 0
capacity excluded 9985; survivors [7, 48, 49, 78, 96, 192, 480, 526, 1162, 1440, 1920, 2436]
capacity canonical rows SHA256 709c71f0dd39e9b73947227dac024e8858d491e598e27fee1298e5626fc07c04
odd p=3 length=10 range=0..59048: states=[7442, 7381, 7321, 7381, 7442, 7381, 7320, 7381] positive_eligible=14822
odd p=5 length=7 range=0..78124: states=[10126, 10088, 9952, 9990, 9593, 9568, 9392, 9416] positive_eligible=20210
odd p=7 length=6 range=0..117648: states=[14792, 14706, 14621, 14706, 14792, 14706, 14620, 14706] positive_eligible=29495
odd p=11 length=5 range=0..161050: states=[20313, 20282, 19950, 19980, 20313, 20283, 19950, 19980] positive_eligible=40590
odd p=13 length=5 range=0..371292: states=[46298, 47068, 45744, 46536, 47117, 46262, 46488, 45780] positive_eligible=93360
odd exact Fourier count: agrees with both methods on all five prime-power blocks
dyadic length=20 range=0..1048575: grouped=[131072, 131072, 131072, 131072, 130560, 131584, 131072, 131072] generic_eligible=131072 full_block_eligible=131073
dyadic generator words 100,1100,10100: increments (1,3),(0,7),(0,5)
negative controls F=4a^2(a^2-1), a=2..100: all 99 retained
```

Extracted script SHA-256: `fb7bb757d37d6eb5dbd189ed214d4123a9927bd4ba5d7a5ba2b582c9af9bff15`.

## Appendix I — Continuation validation and delivery checkpoint

All seven programs in Appendices A–C and E–H were extracted from this revised manuscript into a fresh directory and run with `python3 -I`; Appendix C additionally used `--through 1000`. Every program exited zero, produced no stderr, and exactly reproduced its embedded stdout. Python runtime: `3.12.16 (main, Oct 26 2026, 14:08:45) [Clang 23.1.3 ]`.

| Appendix | Extracted script SHA-256 | Exit | Stdout match |
|---|---|---:|---|
| A | `14b90a2aea06af9033e3d789ebf86af5605ff91a1d865f8f59dfea4d4d5e1e84` | 0 | exact |
| B | `605f6db47b78f78fde72d32aae2db4859f3d5b23c54ec6703f8f4a2615f19487` | 0 | exact |
| C | `347064ff687c9e3972128ec32bf2d4f18b9c9efb0860ac732a28ab4036c9ddc4` | 0 | exact |
| E | `a5d34cedcb91a195df96e34a7de680a2c92808b2cf688813e574e9d231a7f78a` | 0 | exact |
| F | `e431d5224ec5f678c94db993c5bd76460e992d9752402ec9c9eb1339f9cb54c3` | 0 | exact |
| G | `2c0103471f9c2d45b89b1dea6b3f1ca1b404597b5828b0f58d287db1a4ab4908` | 0 | exact |
| H | `fb7bb757d37d6eb5dbd189ed214d4123a9927bd4ba5d7a5ba2b582c9af9bff15` | 0 | exact |

The written proofs were reviewed as described in §10. No full repository consistency checker, owner-workspace checker, pinned Lean build, or axiom audit was available. The continuation changes only this manuscript; official claim IDs, SQL, digests, indexes, and Lean registration remain for the integrator.
