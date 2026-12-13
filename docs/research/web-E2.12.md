# E2.12: odd power-free neighbors, Shabat polynomials and factorial valuations

**AI mathematical deductions, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Written proofs and independent AI proof audits;
no human review or formal verification. The Brocard–Ramanujan conjecture
remains open. No new range of Brown indices is excluded here.

## Reservation, question and scope

- Primary claim: **E2.12**, its unresolved odd-degree height question.
- Branch: research/web-E2.12.
- Sole edited file: docs/research/web-E2.12.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Initial reservation:
  [bc883bb71c5a74c3e574ba0cb605a30a27ab6138](https://github.com/glorpware/brocard-problem/commit/bc883bb71c5a74c3e574ba0cb605a30a27ab6138).
- Pure mathematics: no Lean, research code, numerical experiments or
  counterexample searches were performed.
- Ordinary integer abc appears only in the explicitly conditional comparison
  in Section 6. No stronger announced hypothesis, numerical abc constant or
  finite classification result is used.

**Question.** For odd r>=3, how small can the r-th-power-free part of
h(h-1) be? Can ramification narrow the gap between E2.12's constructions
and E2.14's abc upper bound? Which feature of a construction is
incompatible with the exact factorial input?

**Method.** Construct polynomials with finite critical values only 0 and 1;
extract their prescribed r-th powers; use a simple p-adic root to remove
one additional degree from a residual value; compare its fixed-prime
valuation with Legendre's factorial valuation. All steps are proved below.
The polynomial constructions belong to the established
Shabat/Davenport–Zannier framework. No literature-priority claim is made.

## 1. Outcome and precise scope

For a positive integer z define

\[
\operatorname{fr}_r(z)=\prod_p p^{\,v_p(z)\bmod r},
\qquad D_r(h)=\operatorname{fr}_r(h(h-1))\quad(h\ge2),
\]

using least nonnegative residues. For a real coefficient C>0, consider

\[
\mathcal H_r(C):\quad
\exists K\in\mathbb R\ \forall h\in\mathbb Z_{\ge2},\qquad
\log h\le C\log(2D_r(h))+K.                         \tag{1}
\]

All logarithms are natural. Constants in asymptotic estimates are
independent of the member of a constructed sequence.

The principal new project deduction is

\[
\boxed{\mathcal H_r(C)\Longrightarrow
 C\ge L_r:=\frac{r(r^2-r+1)}{r(r-1)^2-1}}
 \qquad(r\ge3\text{ odd}).                         \tag{2}
\]

In particular,

\[
\boxed{\mathcal H_3(C)\Longrightarrow C\ge21/11.}   \tag{3}
\]

The integrated E2.12 supplied C>(2r-1)/(2r-2) for odd r.
E2.14, **assuming ordinary abc**, supplies every
C>U_r:=(r-1)/(r-2). The exact difference is

\[
U_r-L_r=\frac1{(r-2)(r(r-1)^2-1)}.                \tag{4}
\]

For r=3 the necessary bound improves from C>5/4 to C>=21/11,
while the conditional sufficient range remains C>2.
Neither endpoint C=21/11 nor C=2 is decided here.
No upper bound with coefficient L_r is proved.

At a Brown index n>=4,

\[
h=(m+1)/2,\qquad h(h-1)=n!/4,\qquad
D_r(h)=R_r(n):=\operatorname{fr}_r(n!/4).           \tag{5}
\]

Our constructions are not Brown solutions. Their p-adic specialization
puts a positive fraction of logarithmic height at one fixed prime;
factorials have no such concentration. In the cubic case a fixed
auxiliary prime can be chosen so that **every member** of the constructed
sequence misses (5), while still proving (3).

### Local result labels

These labels are local to this manuscript; the claims database is unchanged.

| Label | Statement | Hypotheses / status |
|---|---|---|
| E2.12-W1 | Specialization removes one residual polynomial degree | Unconditional; AI pending review |
| E2.12-W2 | Rational Shabat polynomial of degrees d=r(r^2-r+1), v=r(r-1)^2 | Unconditional; AI pending review |
| E2.12-W3 | Necessary coefficient C>=L_r | Unconditional; AI pending review |
| E2.12-W4 | D_3(h)<10^6 h^(11/21) infinitely often | Unconditional; AI pending review |
| E2.12-W5 | Fixed-prime concentration and a cubic family entirely outside the factorial locus | Unconditional; AI pending review |
| E2.12-W6 | Exact degree limit of the stated specialization argument | Unconditional method limitation |
| E2.12-W7 | Broad upper comparison for C>U_r | Ordinary abc; reproof of E2.14 |

## 2. Elementary specialization lemma (E2.12-W1)

Two positive integers whose ratio is a rational r-th power have identical
r-th-power-free parts: their p-adic valuations differ by multiples of r.
This applies even when a rational polynomial factor is not integral
at an integer argument.

### Lemma 2.1: a simple root saves one degree

Let r>=2, P,W in Q[T], and F in Z[T], with

\[
P(T)(P(T)-1)=W(T)^rF(T).                          \tag{6}
\]

Suppose deg P=d>0, deg F=v>=2, F is squarefree, and P(t)>1, F(t)>0
for all sufficiently large real t. Suppose P(t) is integral at
all integer t in a fixed progression t=a modulo M, where M>=1.
Then there is an unbounded sequence of such t for which

\[
D_r(P(t))\ll t^{v-1}\asymp P(t)^{(v-1)/d}.         \tag{7}
\]

Constants may depend on the fixed polynomials, progression and chosen
prime. No assertion that polynomial values are squarefree is needed.

**Proof.** Choose a prime p not dividing M, the denominators of W,
or the nonzero resultant Res(F,F'), for which F has a root modulo p.
The elementary argument below ensures existence. The root is simple.

If F(b_j)=0 modulo p^j and F'(b_j) is a unit modulo p, exactly one
integer u in [0,p) gives a root b_j+u p^j modulo p^(j+1), since

\[
F(b_j+u p^j)\equiv F(b_j)+u p^jF'(b_j)
 \pmod {p^{j+1}}.
\]

This constructs a root modulo p^(rk) for every k>=1. Use CRT with
t=a modulo M, and select the representative

\[
Mp^{rk}\le t_k<2Mp^{rk}.                          \tag{8}
\]

The intervals are disjoint and t_k tends to infinity. Since
p^(rk)|F(t_k), identity (6) gives

\[
D_r(P(t_k))
=\operatorname{fr}_r(F(t_k))
=\operatorname{fr}_r(F(t_k)/p^{rk})
\le F(t_k)/p^{rk}\ll t_k^{v-1}.
\]

Also P(t_k) is comparable to t_k^d. Discard finitely many initial terms
for positivity. □

**Prime existence, with proof.** A nonconstant integer polynomial F has
infinitely many prime divisors of its nonzero integer values. Otherwise
let S contain all of them, let M_0 be their product, and choose a_0 with
c=F(a_0) nonzero. The polynomial

\[
G(X)=F(a_0+cM_0X)/c
\]

belongs to Z[X], is nonconstant, and is congruent to 1 modulo M_0
at every integer input. These facts follow by expanding the difference
from F(a_0). For sufficiently large integer X, |G(X)|>1, so a prime
divisor of G(X) lies outside S yet divides a value of F, a contradiction.
For squarefree F, Res(F,F') is nonzero. Excluding finitely many primes
therefore gives the simple root required above. This is Schur's elementary
argument, reproduced here; no prime search is undertaken.

Substituting (7) into (1) and dividing by log t_k proves

\[
\mathcal H_r(C)\Longrightarrow C\ge d/(v-1).       \tag{9}
\]

This is a weak endpoint inequality, not a strict one.

## 3. Prescribed ramification by polynomial integration (E2.12-W2–W3)

Fix an odd integer r>=3 and set

\[
I_r=\int_0^1(1-u^r)^{r-1}\,du,\qquad
A_r(T)=I_r^{-1}\int_0^T(1-u^r)^{r-1}\,du.          \tag{10}
\]

These are finite polynomial integrations. In particular I_r is a positive
rational number and A_r is a rational polynomial. Explicitly,

\[
I_r=\sum_{j=0}^{r-1}\frac{(-1)^j\binom{r-1}{j}}{rj+1},
\quad
A_r(T)=I_r^{-1}\sum_{j=0}^{r-1}
 \frac{(-1)^j\binom{r-1}{j}}{rj+1}T^{rj+1}.
\]

Positivity of I_r follows from its integral.

### Proposition 3.1: exact residual factor

Put a_r=r(r-1)+1, P_r=A_r^r, and d_r=r(r^2-r+1).
There is a squarefree V_r in Q[T], of degree v_r=r(r-1)^2, with

\[
P_r-1=(T^r-1)^rV_r,\qquad
P_r(P_r-1)=[A_r(T)(T^r-1)]^rV_r.                 \tag{11}
\]

The finite critical values of P_r lie in {0,1}; every finite local degree
is 1 or r.

**Proof.** We have deg A_r=a_r, A_r(1)=1 and

\[
A_r'(T)=I_r^{-1}(1-T^r)^{r-1}.                    \tag{12}
\]

All monomial exponents in A_r are 1 modulo r. Thus for every complex
r-th root of unity zeta,

\[
A_r(\zeta T)=\zeta A_r(T),\qquad A_r(\zeta)=\zeta.
\]

At T=zeta, A_r' has exact zero order r-1; therefore

\[
A_r(T)=\zeta+c_\zeta(T-\zeta)^r+
 O((T-\zeta)^{r+1}),\qquad c_\zeta\ne0.
\]

It follows that A_r^r-1 has multiplicity exactly r at zeta.
Any other repeated root of A_r^r-1 must be a zero of
r A_r^(r-1)A_r'. It cannot have A_r=0, and all zeros of A_r'
were just accounted for. Division by (T^r-1)^r therefore leaves
a squarefree V_r, coprime to T^r-1. Its degree is
d_r-r^2=r(r-1)^2.

The zeros of A_r are simple: otherwise a zero would also be a root
of A_r', contrary to A_r(zeta)=zeta. At these zeros P_r has local
degree r and value 0. At the roots of unity it has local degree r
and value 1. These are all zeros of P_r'. □

For odd r, A_r' is nonnegative on the real line and has only the isolated
real zero 1, so A_r is strictly increasing. For t>1, A_r(t)>1
and V_r(t)>0.

### Integrality without deleting denominator primes

Choose M clearing the coefficients of A_r. If t=1 modulo M,
then A_r(t)-A_r(1) is integral because each t^j-1 is divisible by M.
Thus P_r(t) is integral on that progression.

Choose a positive integer c such that F_r=c^rV_r belongs to Z[T].
A common denominator of V_r suffices for c. Then (11) becomes (6)
with W_r=A_r(T)(T^r-1)/c. The equality of r-free parts is exact
at every prime, including denominator primes. Lemma 2.1 applies.

### Theorem 3.2: necessary coefficient

There is an unbounded sequence of positive integers h such that

\[
D_r(h)\ll_r h^{(v_r-1)/d_r}.
\]

For each r the prime and progressions are fixed once and their constants
are absorbed here. Equation (9) gives (2), and subtraction gives (4).

This is stronger than the previous odd threshold: since

\[
U_r-\frac{2r-1}{2r-2}=\frac{r}{2(r-1)(r-2)},
\]

and r(r(r-1)^2-1)>2(r-1), the gap (4) is smaller.

### The connection with plane trees

A polynomial with at most two finite critical values is a Shabat
polynomial. Its root multiplicities are vertex degrees of an associated
plane tree. In (11), this ramification pattern identifies the r-th powers
that can be removed. The next step, lifting a simple root of the remaining
factor, is arithmetic and saves one additional degree.

There is also a dynamical connection. The critical points of A_r are
exactly the r-th roots of unity, and A_r(zeta)=zeta fixes each one.
Thus A_r is a *conservative polynomial* in the terminology of [S4].
Taking its r-th power turns those distinct fixed critical values into
the single value 1, while its zeros supply the other critical value 0.
This is precisely why the residual factor in (11) has the required
degree. The critical-point computation proves this directly.

This vocabulary and the polynomial construction methods are established
in [S2, Sections 2.2–2.3 and 3] and [S3, Section 6.7]. Our identities and
specializations were proved directly. Existence of suitable polynomials
over an algebraic number field would not automatically produce the
integer progression needed in Lemma 2.1.

## 4. Completely explicit cubic sequence (E2.12-W4)

For r=3,

\[
A(T)=\frac{2T^7-7T^4+14T}{9},
\qquad A'(T)=\frac{14}{9}(T^3-1)^2.
\]

Define

\[
Q(Z)=8Z^4-60Z^3+258Z^2-557Z+729,\qquad F(T)=Q(T^3).
\]

The exact identity is

\[
\boxed{A(T)^3-1=
 \left(\frac{T^3-1}{9}\right)^3Q(T^3).}            \tag{13}
\]

It can be checked directly, without symbolic software, by multiplying

\[
Z(2Z^2-7Z+14)^3-729=(Z-1)^3Q(Z)
\]

and setting Z=T^3. Proposition 3.1 independently proves the multiplicity
and separability of its quotient.

For every integer t=1 modulo 9, both A(t) and (t^3-1)/9 are integers.
For t>1, put h=A(t)^3. Then

\[
h(h-1)=
 \left(A(t)\frac{t^3-1}{9}\right)^3F(t),
\qquad
\boxed{D_3(h)=\operatorname{fr}_3(F(t)).}           \tag{14}
\]

The exact equalities F(1)=378 and F'(1)=3Q'(1)=-567 show that
1 is a simple root of F modulo 2. Hensel lifting and CRT give,
for every k>=1, a t_k with

\[
t_k\equiv1\pmod9,\quad 2^{3k}\mid F(t_k),\quad
9\cdot2^{3k}\le t_k<18\cdot2^{3k}.                 \tag{15}
\]

This defines a sequence without evaluating its large members.
The intervals are disjoint, and A is strictly increasing; the h_k
are therefore distinct and unbounded.

For t>=2,

\[
t^7/8\le A(t)\le t^7.
\]

For the first inequality use 7/t^3<=7/8 in the formula for A and
keep its positive last term. For the second,

\[
t^7-A(t)=\frac{7t}{9}(t^3-1)(t^3+2)\ge0.
\]

Also 0<F(t)<=1612t^12 for t>=2, by summing the absolute coefficients
of Q. Equations (14)–(15) imply

\[
D_3(h_k)
\le F(t_k)/2^{3k}
<29016t_k^{11}
\le29016\cdot512^{11/21}h_k^{11/21}
<10^6h_k^{11/21}.                                \tag{16}
\]

Here 512^(11/21)=2^(33/7)<32 and 29016*32=928512.
This proves (3) with an explicit construction and bound.

The proof also works at every fixed prime p not dividing 9 at which
F has a simple root, replacing 2^(3k) by p^(3k).
The constant 10^6 is unchanged because the CRT interval is then
[9p^(3k),18p^(3k)).

**Endpoint caution.** Estimate (16) does not show that
D_3(h_k)/h_k^(11/21) tends to zero. It yields C>=21/11 and cannot
be used to assert C>21/11. No distribution of p-adic digits is assumed.

## 5. Factorial valuations and fixed-prime concentration (E2.12-W5)

### Proposition 5.1: factorials have no fixed-prime concentration

For each fixed prime p,

\[
\frac{v_p(n!)}{\log(n!)}\longrightarrow0
\quad(n\longrightarrow\infty).                   \tag{17}
\]

**Proof.** Legendre's sum gives

\[
v_p(n!)=\sum_{j\ge1}\left\lfloor n/p^j\right\rfloor
\le n/(p-1).
\]

The last floor(n/2) factors of n! are at least n/2.
Thus the ratio in (17) is O_p(1/log n). □

For the sequence in Lemma 2.1, with p avoiding the denominators of W,

\[
v_p(h_k(h_k-1))\ge rk,\qquad
\log(h_k(h_k-1))=2d\,rk\log p+O(1).
\]

Its valuation-to-log-height ratio has lower limit at least
1/(2d log p)>0. If h_k(h_k-1)=n_k!/4 infinitely often,
then n_k tends to infinity. The fixed valuation and logarithm
of 4 do not affect the limit, contradicting (17).
Only finitely many members of such a sequence can be factorial inputs.

This conclusion concerns a constructed sequence; it is not a bound
on all Brown indices.

### Proposition 5.2: an entirely disjoint cubic sequence

There is a fixed prime p>=257 at which F(T)=Q(T^3) has a simple root.
Use it in the cubic construction, choosing

\[
9p^{3k}\le t_k<18p^{3k},\qquad k\ge1.
\]

Every h_k satisfies (16), and **no** positive integer n satisfies

\[
4h_k(h_k-1)=n!.                                  \tag{18}
\]

**Prime existence.** F is nonconstant and squarefree by Proposition 3.1
and (13). Schur's argument gives infinitely many prime divisors of
its nonzero values; omit primes below 257 and those dividing its
nonzero resultant with F'. This is an existence proof, not a search.

**Exclusion.** If (18) held, (14), p>=257 and the imposed divisibility
would give v_p(n!)>=3k. Legendre's bound forces n>=3k(p-1).
But h_k<=t_k^21, so

\[
n!=4h_k(h_k-1)<4t_k^{42}
<4\cdot18^{42}p^{126k}.                           \tag{19}
\]

Integration of log x gives n!>(n/e)^n>(n/3)^n.
Since n>=3k(p-1),

\[
n!>[k(p-1)]^{3k(p-1)}
\ge(p-1)^{3k(p-1)}
>p^{(3/2)k(p-1)}
\ge p^{384k}.
\]

We used p-1>sqrt p and p-1>=256. However,
p^(258k)>4*18^42 for p>=257>18 and k>=1,
contradicting (19). □

The exact factorial equality and the actual large prime power are both
essential here; equality only of power-free parts is insufficient.

### Explicit cutoff for the p=2 sequence

For (15), k>=2^43 precludes a factorial input. Its upper bound is
n!<2^(126k+212), since 18<2^5. The forced valuation implies n>=3k,
whereas

\[
n!\ge(3k)!>(3k/e)^{3k}>k^{3k}\ge2^{129k}.
\]

For k>=2^43, 129k>126k+212. This deliberately elementary cutoff
is optional; Proposition 5.2 supplies a sequence with no undecided
initial members.

### Limits of the obstruction

The proof neither identifies a rejecting prime at an arbitrary Brown
candidate nor shows that every nearly extremal height construction must
concentrate at one prime. It leaves open neighbors whose prime support
increases and whose valuations are more dispersed.

Equality D_r(h)=R_r(n) is weaker than (5). It permits additional
r-th powers, including exterior primes. Proposition 5.2 uses (18)
and cannot be transferred silently to that weaker condition.

## 6. The abc comparison (E2.12-W7)

This is a reproof of existing E2.14, not a new unconditional result.

Assume ordinary integer abc: for each epsilon>0 there is
K_epsilon>0 such that positive coprime a+b=c satisfy

\[
c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}.
\]

Write h-1=A x^r and h=B y^r with A,B r-th-power-free.
Coprimality gives AB=D_r(h)=D. Therefore

\[
\operatorname{rad}(h(h-1))
\le Dxy
=D^{1-1/r}(h(h-1))^{1/r}
<D^{1-1/r}h^{2/r}.
\]

Apply abc to (h-1)+1=h. For 0<epsilon<(r-2)/2,

\[
h<
K_\varepsilon^{\,r/(r-2-2\varepsilon)}
D^{(r-1)(1+\varepsilon)/(r-2-2\varepsilon)}.         \tag{20}
\]

For C>U_r=(r-1)/(r-2), choose

\[
\varepsilon=
\frac{C(r-2)-(r-1)}{2C+r-1}>0.
\]

The exponent in (20) is C, proving (1) under abc.
The unknown K_epsilon remains an unknown additive constant.
This supplies no effective threshold in n.

The lower construction does not use abc. Its compatibility with (20),
including the exact gap (4), checks the directions of the inequalities.

## 7. Degree limits, failed shortcuts and next lemmas (E2.12-W6)

### 7.1 The derivative budget is attained

For a nonconstant characteristic-zero polynomial P of degree d,
suppose P(P-1)=W^rV with W,V nonzero polynomials.
At a root of W of multiplicity k, either P or P-1 has multiplicity
at least rk, so P' has multiplicity at least rk-1 >= (r-1)k.
Consequently W^(r-1)|P', and

\[
(r-1)\deg W\le d-1,\qquad
\deg V\ge\frac{(r-2)d+r}{r-1}.                    \tag{21}
\]

For our P_r,

\[
P_r'=\frac r{I_r}[A_r(T)(1-T^r)]^{r-1},
\]

so equality holds. After exactly the one-degree saving of Lemma 2.1,
the coefficient furnished by the degree estimate is at most

\[
\frac{(r-1)d}{(r-2)d+1}<\frac{r-1}{r-2}.          \tag{22}
\]

This is a limit of the stated estimate at a fixed polynomial.
It is not a lower bound on all residual integer values: further
arithmetic power divisibility might supply a stronger saving.

### 7.2 Why naive composition does not preserve equality

P_r fixes 0 and 1 and has local degree r at both. Thus its second
iterate has local degree r^2 at both. One cannot multiply the
polynomial degree repeatedly while continuing to count only
distinct r-fold roots in the same saturated derivative estimate.

A simpler parity obstruction explains the old even-degree iteration.
If H(T)=U(T)^r and both T and T-1 must survive in H(T)-1, then for
odd r a real rational polynomial U must satisfy U(0)=U(1)=1.
A nonconstant such U has degree at least two. For even r,
the values -1 and 1 allow a linear U. This is a restriction on
that scalar-power transport mechanism, not on every construction.
Section 3 goes beyond that restricted mechanism.

### 7.3 Fixed rational maps are not an automatic escape

Let A/B in Q(T) be a rational function with coprime integer
polynomials A,B and deg B>0. Bezout over Q[T], with denominators
cleared, gives U,V in Z[T] and a nonzero integer c such that

\[
UA+VB=c.
\]

If A(t)/B(t) is an integer at an integer t with B(t) nonzero,
then B(t)|A(t), hence B(t)|c. Since B is nonconstant,
|B(t)|<=|c| holds at only finitely many integer t.

Thus one fixed genuinely nonpolynomial rational map cannot provide
an unbounded sequence of integer inputs and integer outputs.
This does not exclude varying maps, rational inputs, or a separate
construction that cancels denominators.

### 7.4 Concrete next algebraic lemma

The following existence statement would improve the broad coefficient;
it is **not proved here**:

> For a fixed odd r, construct rational polynomials P of unbounded
> degree d, with an infinite arithmetic progression of integral
> values P(t)>1, whose finite critical values lie in {0,1} and
> whose finite local degrees are all 1 or r.

Their residual polynomials would be squarefree and attain (21).
Lemma 2.1 would then give necessary coefficients tending to U_r,
proving the unconditional necessary inequality C>=U_r.

For r=3 the first smaller target is one such rational P of
degree d>21, with the required integral progression. It gives
C>=2d/(d+1)>21/11. Existence over C or a varying number field
does not give rational coefficients or integral specializations.
This is the first gap in improving the broad bound by this method.

### 7.5 First gap toward Brocard itself

The results above narrow E2.12. They give neither new Brown-index
coverage nor an unconditional factorial height bound.

A sufficient next arithmetic lemma is

\[
\exists C_0,K_0>0\ \forall n\ge4\ \forall h\ge2,\quad
D_3(h)=R_3(n)\Longrightarrow \log h\le C_0n+K_0.   \tag{23}
\]

The quantifiers must be uniform in n and h, and the premise retains
zero residual valuations at all primes above n. At a Brown input,
h>sqrt(n!)/2. Consequently (23) would imply finiteness by factorial
growth. Classification would additionally require an effective bound
overlapping a justified initial classification. Neither step is supplied.

Ordinary abc already gives (23) conditionally, using (20) and

\[
R_3(n)\le\left(\prod_{p\le n}p\right)^2,\qquad
\log\prod_{p\le n}p=O(n).
\]

The last elementary estimate follows from the divisibility of
the product of primes in (k,2k] into the central binomial coefficient
and its bound 2^(2k), then summing dyadic intervals.
Thus the new difficulty is an **unconditional** estimate retaining
the factorial restriction.

Proposition 5.2 proves that our Hensel family cannot provide exact
factorial examples. It does not prove (23), nor does it decide every
h having the same power-free part as n!/4.

## 8. Proof audit, sources and coordination

Three delegated mathematical reviews checked the ramification,
the progression of integral values, Hensel specialization and the
broad-versus-factorial distinction. Normalized polynomial integration
and a truncated-binomial derivation independently gave the same
coefficient L_r. The root author checked the cubic identity, used
rational power classes to remove denominator ambiguity, and supplied
the all-members exclusion of Proposition 5.2. A final independent
adversarial AI review of the committed proof checked Proposition 5.2
for every k>=1, the general coefficient bound, the exact cubic identity
and its constants, and the endpoint distinction; it found no further
mathematical gap. This is not human or formal verification. All results
remain AI deductions pending review.

### Corrections and limitations retained after review

1. Least Hensel representatives need not visibly tend to infinity.
   Representatives in (8) make growth automatic.
2. Multiplication by an arbitrary integer to clear residual denominators
   changes r-free parts. Clearing by an r-th power preserves them exactly.
3. Squarefree polynomial does not mean squarefree integer values.
4. The height examples prove a closed lower coefficient bound, without
   endpoint strictness or an unproved p-adic digit-distribution premise.
5. The maximum of the two individual power-free parts in [S1] differs
   from their product D_r(h).
6. The factorial obstruction uses full equality h(h-1)=n!/4.
7. Composition changes local multiplicities; the degree count must
   be recalculated.
8. There is no claimed unconditional finiteness, effective abc constant,
   or new finite-range classification.

### Verified sources

**[S1]** B. M. M. de Weger and C. E. van de Woestijne,
*On the power-free parts of consecutive integers*,
Acta Arithmetica 90(4) (1999), 387–395.
[Authors' full text](https://deweger.net/papers/%5B31%5DvdWdW-PowFree-ActaArith%5B1999%5D.pdf).
Read definition (1), Theorems 1.1–1.4 and the polynomial CRT argument
in Section 2. Their lambda is a maximum, not D_r. This is context
and methodological precedent; Sections 2–5 above are self-contained.

**[S2]** F. Pakovich and A. K. Zvonkin,
*Davenport–Zannier polynomials over Q*,
International Journal of Number Theory 14(4) (2018), 925–974.
[DOI](https://doi.org/10.1142/S1793042118500562) ·
[Authors' full text](https://www.math.bgu.ac.il/~pakovich/Publications/der2.pdf).
Read Sections 2.2–2.3 for Belyi maps, trees and rationality, and
Proposition 3.1, p. 935, for binomial truncations.
These provide established context, not an attribution of (2) to the paper.
The publication metadata and the cited passages were inspected.

**[S3]** N. M. Adrianov, F. Pakovich and A. K. Zvonkin,
*Davenport–Zannier Polynomials and Dessins d'Enfants*,
author-hosted monograph.
[Full text](https://www.cs.bgu.ac.il/~pakovich/Publications/book.pdf).
Read Section 6.7, printed pp. 77–79, especially the derivative-integral
construction and Proposition 6.19. It led to an intermediate
degree-15 cubic construction with coefficient 15/8, superseded by
21/11. No claim of novelty across the whole literature is made.

**[S4]** F. Pakovich,
*Conservative polynomials and yet another action of Gal(Qbar/Q) on plane trees*,
Journal de Theorie des Nombres de Bordeaux 20(1) (2008), 205–218.
[Primary full text](https://www.numdam.org/item/10.5802/jtnb.622.pdf).
Read Section 2, p. 207, for the definition by fixed critical points.
Only the terminology is borrowed; the critical-point calculation is
proved in Section 3 above.

**[R1]** Existing project
[E2.12–14](../../branches/E-height-and-radicals.md) and
[their proofs](2026-12-12-quartic-endpoint.md), Sections 1–3,
read at 5cd33a380926705e083a3addbebe7515b05ac389.

**[R2]** Existing
[E2.1 and E2.9](../../branches/E-diagonal-descent.md) and
[PRO integration review](2026-12-12-pro-integration.md).
The new lower bound uses neither their asymptotic formula for R_r(n)
nor their computational inputs.

### Coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md from live main.
The additional local paths named by repository AGENTS.md,
~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md, were absent.
The user's pure-mathematics and sole-manuscript instructions govern this run.

All nine pre-existing research branches were inspected before reservation.
PRO-01,02,03,06,07,08,09,10 were ancestors of main (zero ahead,
81 behind in the observed comparisons). The unmerged Wilson branch
reserved B3.73–80 and was avoided. Open PR and open issue lists were
empty. The branch and manuscript were absent before creation.
The reservation was pushed immediately, its tip verified, and the
post-push recheck found no competing E2.12 branch.
After the main proof commit 40e7efd1dfc2ebb656ab39336644ebaf6f855383,
the live branch/PR recheck still found the same main tip and no competing
E2.12 reservation or open PR. The GitHub comparison showed exactly one
changed path, this manuscript, and a complete read-back matched its
submitted text. Final tip and commit-trailer verification accompany
delivery. No merge, deletion or force-push was performed.
