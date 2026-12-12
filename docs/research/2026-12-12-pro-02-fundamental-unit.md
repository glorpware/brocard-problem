# PRO-02 — Which fundamental units can have the factorial coefficient?

**Date:** 12 December 2026. **Status:** unconditional candidate deductions with written proofs, pending independent mathematical review; finite experiments are identified separately. **Outcome:** the Brocard–Ramanujan classification is not proved, and unconditional finiteness is not proved.

## 1. Strongest results and their scope

Write \(n!=D_n s_n^2\), with \(D_n>1\) squarefree, and let \(\eta_n>1\) generate the totally positive units of the maximal order of \(\mathbb Q(\sqrt{D_n})\). Write \(2\eta_n=x+y\sqrt{D_n}\). A Brown representation means \(n!+1=m^2\), \(m>0\), and then \(m+s_n\sqrt{D_n}=\eta_n^h\) for a unique positive integer \(h\).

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

The SQL dump was loaded into SQLite and relevant statements, statuses, and dependencies were inspected. Digests were not treated as stronger than the underlying records. Existing formalized helper lemmas were not assumed to establish a stronger English claim. The repository's reported finite Brocard searches were not rerun or extended.

**Hypotheses used:** elementary integer and finite-field arithmetic, standard quadratic-order/unit theory, the prime number theorem, Dirichlet for infinitude of fixed residue families, Erdős's published prime interval theorem for §2.4, and Sander for L8. L1's local equivalences and L2's construction do not require Sander. No deduction uses ordinary abc, number-field abc, GRH, announced results, or a numerical abc constant.

## 9. Experiments and interpretation

All decisions use integers, exact rational identities, or finite-field arithmetic. There are no floating-point square tests or regulator comparisons. Appendices A–C contain complete runnable standard-library Python scripts and exact stdout.

| Experiment | Exact input | Independent decision methods | Observed result |
|---|---|---|---|
| A: unit controls | \(n=4,5,6,7\); six valuation constructions; three precision constructions | Continued fractions with exact cubic correction versus exhaustive maximal-order coefficient search | All unit minima and exponents agree. |
| A: dyadic returns | All squarefree \(2\le D\le1000\), \(D\equiv2,3\pmod4\), \(0\le j\le8\) | Closed return formula versus direct unit powers | 3,672 comparisons agree; this range does not test the half-integral return formula. |
| B: quartic Wilson | All 1,227 primes \(5\le p\le10000\), offsets \(1,2,3\) | Direct factorials and exhaustive quartic images versus closed residue/character criteria | Zero mismatches; 624, 149, 304 extra exclusions over the square test at the same prime. |
| C: odd-block certificates | All 997 indices \(4\le n\le1000\) | Incremental factorization/trace recurrence/direct powers versus Legendre sums/trace doubling/integer roots | 783 certify \(h\le2\) if Brown; 214 undecided; maximum \(H=9\). |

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

## 11. Provenance, access, and actual checks

**Assignment:** PRO-02. **Model as exposed by this session:** ChatGPT, GPT-6 Astra Pro. An exact API/model identifier was not exposed; none was guessed. In the continuation, the owner explicitly authorized using `GPT-6 Astra Pro` exactly as exposed for commit attribution.

**Repository:** `glorpware/brocard-problem`. **Pinned base:** `d3214ab3cca2a42008a472f947825ba8df06fa7b`. A read-only fetch of live `main` returned this same full hash, so ancestry was equality at the observation. No newer tip was assumed.

Read-only repository access succeeded. `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`, `claims.sql`, and all four requested starting files were read at the pinned base. The owner files `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent. This standalone workspace was not a full owner checkout. The repository's standing conditional hypotheses were not needed by the main results.

**Delivery history:** the initial standalone manuscript was delivered without remote writes. The owner subsequently authorized committing and pushing this progress, continuing PRO-02, then committing, pushing, and opening a pull request. The authorized branch is `research/pro-02-fundamental-unit`; the only report path is `docs/research/2026-12-12-pro-02-fundamental-unit.md`. The continuation re-read live `main` and the pinned base, which both resolved to `d3214ab3cca2a42008a472f947825ba8df06fa7b`, and verified that the exact branch and report path were absent. Shell Git lacked repository credentials, so delivery uses the authorized GitHub connection. No Git identity setting was changed. Commit/ref readbacks and the continuation results are recorded in the later revision; this paragraph makes no claim that an unverified push succeeded.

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
        while hi ** 3 - 3 * hi < 2 * A:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid ** 3 - 3 * mid < 2 * A:
                lo = mid + 1
            else:
                hi = mid
        x = lo
        den = x * x - 1
        if x ** 3 - 3 * x == 2 * A and 2 * B % den == 0:
            y = 2 * B // den
            if x % 2 == y % 2 == 1 and x * x - D * y * y == 4:
                return x, y
    return 2 * A, 2 * B


def maximal_fundamental_scan(D, last_y):
    """Independent exact enumeration, including strictly half-integral units."""
    for y in range(1, last_y + 1):
        x = isqrt(D * y * y + 4)
        integral = ((D % 4 == 1 and (x - y) % 2 == 0)
                    or (x % 2 == y % 2 == 0))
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
        if ((u[1] % conductor == 0) if D % 4 == 1
                else (u[1] % (2 * conductor) == 0)):
            break
    print(f"control n={n}: D={D} s={s} eta={eta}/2 Brown={is_brown} h={found} order_index={r}")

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
            roots = [k + c * q for c in range(p)
                     if (poly(k + c * q) - D0) % (q * p) == 0]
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
        for k in range(1, predicted + 1):
            aa, bb = aa * a + bb * b * D, aa * b + bb * a
            if bb % (1 << j) == 0:
                break
        assert k == predicted
        checks += 1
assert checks == 3672
print(f"dyadic returns: {checks} comparisons, squarefree D<=1000, D=2,3 mod4, j=0..8: all agree")
print("Unit minima: continued fractions plus exact cube-root correction and independent maximal-coordinate scans agree.")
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
    ordinary = (True, pow(2, (p - 1) // 2, p) == 1,
                pow(2, (p - 1) // 2, p) == 1)
    for d in (1, 2, 3):
        if ordinary[d - 1] and not a[d - 1] and p - d >= 4:
            extra[d].append(p)
# Known factorial case, and nonfactorial controls for arbitrary u.
assert 4 * 6**2 * (6**2 - 1) == factorial(7)
for u in range(2, 101):
    F = 4 * u**2 * (u**2 - 1)
    assert F + 1 == (2 * u**2 - 1)**2
    for p in (5, 7, 17, 31):
        assert F % p in quartic_images(p)
print('prime range: 5..%d; primes: %d; mismatches: 0' % (LIMIT, len(primes)))
for pattern in sorted(counts):
    print('pattern %s: %d' % (''.join('P' if x else 'F' for x in pattern), counts[pattern]))
for d in (1, 2, 3):
    print('offset %d: extra quartic exclusions %d; first primes %s' %
          (d, len(extra[d]), extra[d][:12]))
print('known h=2 control: n=7, u=6, F=5040; passed')
print('nonfactorial controls: u=2..100 at p=5,7,17,31; passed')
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
    o = prod(p ** e for p, e in exponents.items() if p >= 5 and e % 2)
    return d, o


def lower_trace(d):
    # Odd x,y in x^2-Dy^2=4 are possible only for D=5 (mod 8).
    # Otherwise x,y are even and x/2 >= ceil(sqrt(D+1)).
    if d % 8 == 5:
        return isqrt(d + 3) + 1  # ceil(sqrt(D+4))
    return 2 * (isqrt(d) + 1)   # 2 ceil(sqrt(D+1)), since D is nonsquare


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
            assert x ** k <= value < (x + 1) ** k
            return x
        x = y


def admissible_a(f, o, h_bound):
    return [h for h in range(3, h_bound + 1)
            if o ** h <= (4 * h * h) ** h * f]


def admissible_b(f, o, h_bound):
    return [h for h in range(3, h_bound + 1)
            if o <= iroot(f * pow(4 * h * h, h), h)]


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
                assert not ((d % 4 == 1 and a % 2 == b % 2)
                            or a % 2 == b % 2 == 0)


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
    coarse = [n for n, d, o, h, a in rows
              if o ** 3 > 64 * h ** 6 * factorial(n)]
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
    for n, d, x, y, h in [(4, 6, 10, 4, 1), (5, 30, 22, 4, 1),
                           (7, 35, 12, 2, 2)]:
        check_fundamental(d, x, y)
        a, b = unit_power(d, x, y, h)
        assert a % 2 == b % 2 == 0
        t, s = a // 2, b // 2
        f = factorial(n)
        assert f == t * t - 1 == d * s * s
        o = kernel_and_odd_mass(factor_trial(f))[1]
        hmax = bound_a(f, d)
        admitted = h <= hmax and o ** h <= (4 * h * h) ** h * f
        assert admitted
        print(n, d, h, hmax, admitted)

    print("nonfactorial_controls: t F D actual_h H admissible_h_ge_3")
    for d, x, y, powers in [(2, 6, 4, (3, 4, 5, 6)),
                             (3, 4, 2, (3, 4, 5, 6)),
                             (5, 3, 1, (3, 6, 9, 12))]:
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
            assert not o ** 3 > 64 * hmax ** 6 * f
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

## Appendix D — Final manuscript validation record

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

