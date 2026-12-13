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


---

## 9. Continuation: complex conjugation and exact factorial inputs

**13 December 2026; GPT-6.2 (commit model identifier gpt-6.2-sol-web).**
New written AI deductions pending independent review. The original
Sections 1–8 and their provenance are retained. This continuation does
not use Lean, research code, experiments or counterexample searches.
The main new unconditional result is a real-root obstruction, not a
claim of a new general polynomial-factorial theorem. The quantitative
results explicitly assume the stated Dedekind GRH; the final all-index
cubic corollary additionally uses the existing published finite result P2.1.

### 9.1. Simple roots, complex conjugation, and a terminal prime
(local label E2.12-W8; unconditional)

Let G(T) be a nonconstant rational polynomial, factored as
\[
G(T)=c\prod_{i=1}^u f_i(T)^{m_i},\qquad
c=a/b\in\mathbb Q^\times,\quad a\ne0,\ b>0,
\]
where the f_i are distinct primitive irreducible integer polynomials and
the m_i are positive integers. Define
\[
S(T)=\prod_{m_i=1}f_i(T).
\]
Thus the zeros of S are exactly the simple complex zeros of G.
If there are no simple zeros, S=1. All assertions here concern
actual multiplicities over characteristic zero.

**Theorem.** If S has no real zero, there are only finitely many
pairs of integers (n,t) with n positive and G(t)=n!.
In particular, a fixed rational polynomial P(T) for which neither
P(T) nor P(T)-1 has a simple real zero can satisfy
4P(t)(P(t)-1)=n! at only finitely many positive indices n.

**Proof.** At p in (n/2,n], v_p(n!)=1 (for n>=2).
If p does not divide ab, integer t and the exact equation force some
factor f_i(t) of multiplicity one to vanish modulo p. All valuations
of the integer factors are nonnegative, and a contribution from a
factor of multiplicity at least two would already exceed one.
In particular S(t)=0 modulo p. If S=1, Bertrand's postulate
supplies such a prime for all sufficiently large n, a contradiction.

Otherwise write s=deg S and let l be its nonzero leading coefficient.
The monic integer polynomial
\[
g(Y)=l^{s-1}S(Y/l)
\]
is squarefree; its roots are l times the roots of S. Let K be its
splitting field in C, D=[K:Q], and Delta=|disc(g)|>0.
For a prime p not dividing l Delta, a root of S modulo p is equivalent
to a root of g modulo p (change Y=lt). The latter exists exactly if
Frobenius fixes a root of g: the roots reduce distinctly at a place
over p, and the Frobenius acts on the reductions by p-th powers.
The splitting field is unramified outside Delta, since simple roots
of a monic polynomial modulo such a prime lift in a finite unramified
extension. These arguments also follow from [S5], Fact 2.1.

Complex conjugation kappa belongs to Gal(K/Q) and fixes none of the
roots, by the hypothesis that S has no real zeros. Every member
of its conjugacy class C is likewise fixed-point-free on the roots.
By the natural-density Chebotarev theorem [S5, Theorem 3.1], the
primes with that class have counting function asymptotic to
(|C|/D)x/log x. Thus their count in (n/2,n] is asymptotic to
(|C|/D)n/(2 log n), which tends to infinity. After deleting the finitely
many primes dividing ab l Delta, at least one such prime exists for
every sufficiently large n. It has no root of S, contradicting the
valuation-one requirement.

For fixed n a nonconstant polynomial equation has finitely many
integer roots, so the conclusion is finiteness of pairs. For the
specialization G=4P(P-1), the factors P and P-1 are coprime, so its
simple roots are exactly their simple roots. This proves the theorem.

More generally the same proof works if the Galois group of S has
*any* element fixing no root, even when S has real zeros. In particular,
an infinite factorial family requires every element of the Galois
group to fix a simple root. This is a restriction on the simple
part, not merely on the radical of G. A rational simple root makes
this particular obstruction unavailable, but is not sufficient for
the factorial equation. The general Frobenius-root approach to
polynomial-factorial equations has precedent in Berend–Harmse
[existing L13]; no priority claim is made.

For fixed G the integer-input theorem also holds with rational t:
clear the denominators of G to get an integer polynomial F, and
write F(t)=b_0 n! with fixed b_0. The rational root theorem
shows that the reduced denominator of t divides the fixed leading
coefficient of F. Delete those finitely many primes as well; at every
remaining prime t is p-integral, and the preceding proof applies.

### 9.2. Full fixed-model exclusion for the preceding construction
(E2.12-W9; unconditional finiteness)

For every fixed odd r>=3, retain A_r and P_r=A_r^r from Section 3.
The derivative A_r' is nonnegative on R, and is positive except at 1.
Consequently A_r is strictly increasing, A_r(0)=0 and A_r(1)=1.
The only real zero of P_r is 0, with multiplicity r; the only real
zero of P_r-1 is 1, also of multiplicity r. All simple zeros of
P_r(P_r-1) are therefore nonreal (they are the zeros of V_r).
By Section 9.1,
\[
4P_r(t)(P_r(t)-1)=n!,\qquad t\in\mathbb Q,
\]
has only finitely many solutions for each fixed r.
In particular this excludes the entire fixed polynomial model
at all sufficiently large n, **not just the Hensel sequences of
Section 5**. It does not require the weighted equidistribution of
factorial valuations (A7.5/B8.23), nor abc, nor GRH. The onset
from this qualitative argument is not numerical and can depend on r.
It does not exclude every solution with an arbitrary r-th-power
neighbor, let alone all Brown roots.

### 9.3. A quantitative height cost for varying polynomial models
(E2.12-W10; explicitly conditional on Dedekind GRH)

Retain the notation of Section 9.1 with S nonconstant, no real
zeros, and t an integer. Set B=|ab l| Delta and
\[
E_K(z)=\left(\frac{z}{2\pi}+2\right)\log|\operatorname{disc}K|
       +\left(\frac{z^2}{8\pi}+2\right)D .
\]
Assume GRH for the Dedekind zeta function(s) required by
Grenié–Molteni's Chebotarev theorem in K/Q (in particular, GRH
for zeta_K; the full Dedekind GRH is sufficient). Then at any
solution with n>=2,
\[
\boxed{\frac n2\ \le\
2\sqrt n\,E_K(\log n)+D\sqrt n\log n+D\log B.}       \tag{24}
\]

**Proof.** Use the unramified prime-power function psi_C of
Grenié–Molteni [S6, p. 2, Theorem 1.1, eq. (1.5)]:
\[
\left|\frac D{|C|}\psi_C(x)-x\right|
 \le \sqrt x\,E_K(\log x)\qquad(x\ge1).
\]
Subtract the bounds at x=n and x=n/2 and use that E_K(z) is
nondecreasing for z>=0. The normalized difference is at least
n/2-2 sqrt(n) E_K(log n).
If G(t)=n!, every prime in the interval with class C must divide B,
by Section 9.1. Their total logarithmic weight is at most log B.
All contributions of prime powers with exponent >=2, even counting
all such powers <=n rather than just those in the interval,
sum to at most sqrt(n) log n: the bases are at most sqrt(n),
and each contributes at most log n. Multiplication by D/|C|<=D
gives the upper bound on the same difference. Rearrange to get (24).
The subtraction of bad-prime and higher-power contributions is
essential: a bound for psi_C alone is not a prime witness. □

**Uniform version.** Fix s>=2 and allow G and S to vary with n,
still with deg S=s and S without real zeros. Let H>=2 bound
|a|, b and all absolute integer coefficients of S. Under the
same Dedekind GRH hypotheses for the varying K, there are constants
c_s>0 and n_s, depending only on s, such that any solution with
integer t and n>=n_s must satisfy
\[
\boxed{\log H\ge c_s\,\frac{\sqrt n}{\log n}.}        \tag{25}
\]
The other factors and multiplicities of G need not have bounded
degree or coefficient height. Only its rational constant and simple
part enter this statement.

Here are the uniform field bounds. The coefficients of the monic g
other than its leading coefficient have absolute value at most H^s.
Every root has absolute value at most 1+H^s by the elementary
Cauchy root bound. Thus
\[
\Delta\le (4H^s)^{s(s-1)},\quad
\log B=O_s(\log H),\quad D\le s!.
\]
Furthermore, for a finite Galois field K of degree D ramified only
at primes dividing Delta,
\[
\log|\operatorname{disc}K|
 \le D\bigl(\log\operatorname{rad}(\Delta)+\log D\bigr).
                                                            \tag{26}
\]
For completeness, at a ramified p the completion has ramification
index e dividing D. Over its maximal unramified subfield it is
totally ramified, generated by a uniformizer with Eisenstein minimal
polynomial of degree e; its ring of integers is generated by this
uniformizer. The different is generated by the derivative at the
uniformizer. The nonzero derivative terms with indices i=1,...,e
have valuations congruent to i-1 modulo e and hence cannot cancel
at the minimum. The leading term alone gives the upper bound
e-1+e v_p(e) on the different exponent (uniformizer valuation
normalized to one). The standard norm formula for the different,
with D/e multiplying this exponent in a Galois extension, gives
v_p(|disc K|)<=D(1-1/e+v_p(e))<=D(1+v_p(D)).
The unramified part has trivial different. Sum over p|Delta.
This proves (26). It is a coarse bound, and does not require a
computation of the Galois group or of the field discriminant.

It follows that log|disc K|=O_s(log H). On inserting these bounds
in (24), the right side is
\[
O_s\bigl(\sqrt n\,\log n\log H+
\sqrt n(\log n)^2+\log H\bigr).
\]
For large n the middle term is o(n) uniformly at fixed s and
sqrt(n) log n>=1. Absorb the middle term into n/4 and combine
the first and last terms. This proves (25).

Consequently, in bounded simple degree, even polynomial
parametrizations that change with n cannot use subcritical
coefficient heights log H=o(sqrt(n)/log n) and have only nonreal
simple zeros along an unbounded family of factorial solutions.
This is an obstruction to a method of representing the unknown root;
it is not an intrinsic bound on all possible Brown roots, since
G(T)=4T(T-1) itself has real simple roots.

### 9.4. Explicit cubic model: a quartic field suffices
(E2.12-W11; GRH-conditional cutoff, then P2.1-dependent corollary)

Keep
\[
A(T)=(2T^7-7T^4+14T)/9,\qquad P_3=A^3.
\]
We prove that, under the Dedekind GRH hypothesis for the fixed field
defined below, no rational t can satisfy
\[
4A(t)^3(A(t)^3-1)=n!\qquad(n\ge 2^{28}).            \tag{27}
\]
This specializes Section 9.1 more efficiently than using the full
degree-12 residual polynomial Q(T^3).

**Algebraic reduction.** Put
\[
J(T)=2T^4+6T^3+12T^2+13T+9.
\]
Direct polynomial division gives
\[
9(A(T)-1)=(T-1)^3J(T).
\]
The only real root of A-1 is 1 and its multiplicity is exactly
three, so J has no real root. It is squarefree by the derivative
calculation for A in Section 3. If (27) holds with rational t,
then (2A(t)^3-1)^2=n!+1. A rational whose square is an integer
is integral. For n>=2 this integer square root is odd; hence
A(t)^3 is an integer, and the rational A(t) is itself an integer.
The rational root theorem applied to
2T^7-7T^4+14T-9A(t) now shows that the denominator of t divides 2.

Let g(Y)=128 J((Y-3)/4), so
\[
g(Y)=Y^4+42Y^2+56Y+525.
\]
Let K be the compositum of the splitting field of g with
Q(zeta_3). It is Galois over Q, of degree D<=4!*2=48.
For complex conjugation kappa in Gal(K/Q), every member of its class
C acts on the four roots of g without fixed points, and nontrivially
on zeta_3. At every unramified prime p not dividing 2 disc(g) 3,
that class therefore implies p=2 mod 3 and J has no root modulo p.

Such a prime in (n/2,n], p>7, contradicts (27). Indeed A(t) and
t are p-integral. If p|A(t), the valuation on the left is >=3.
Otherwise divisibility of the left requires A(t)^3=1 modulo p,
hence A(t)=1 modulo p since cubing on F_p^* is bijective.
The displayed factorization of A-1, and absence of roots of J,
force t=1 modulo p and valuation of A-1 at least three.
Either case contradicts v_p(n!)=1.

**Discriminant by exact algebra, without computing a splitting field.**
For each root alpha of J we have
\[
J'(\alpha)=14(\alpha^2+\alpha+1)^2/(\alpha-1),
\]
obtained by differentiating the factorization of A-1 and using
9A'=14(T^3-1)^2. The products over the four roots are
\[
\prod(\alpha-1)=J(1)/2=21,\quad
\prod(\alpha^2+\alpha+1)=9/4 .
\]
For the second equality use the resultant with T^2+T+1:
J(zeta_3)=-3zeta_3^2 and its conjugate multiply to 9; divide
by the leading coefficient 2 squared. The discriminant formula for
a quartic of leading coefficient 2 gives
\[
\operatorname{disc}J=2^2\prod J'(\alpha)
 =2^2\,3^3\,7^3.
\]
The roots of g are 4alpha+3, so
\[
\operatorname{disc}g=4^{12}\operatorname{disc}J/2^6
=2^{20}3^3 7^3.
\]
Thus K is unramified outside 2,3,7. Apply the proof of (26) directly
with this three-prime set, which also contains the ramification of
Q(zeta_3):
\[
\log|\operatorname{disc}K|
\le D\log(42D)<8D\le384.
\]
The strict inequality uses 42*48=2016<exp(8), for example
exp(1)>8/3 by its positive Taylor series.

**Effective terminal prime under GRH.** Assume GRH for K as in
Section 9.3 and apply [S6, Theorem 1.1, eq. (1.5)] to C.
For n>=2^28 all primes in the interval are above 7.
If there were no class-C prime there, the same difference argument
as in Section 9.3, now with no bad-prime cost in this interval,
would require
\[
\frac{\sqrt n}{2}\le 2E_K(\log n)+48\log n.
\]
Using pi>3, D<=48 and log|disc K|<=384, with z=log n,
the right side is at most
\[
2[384(z/6+2)+48(z^2/24+2)]+48z
=4z^2+176z+1728.
\]
At n=2^28, z<20 by log 2<7/10, so this is less than 6848,
while sqrt(n)/2=8192. For z>=28 log 2>14 the ratio of this
positive quadratic to exp(z/2) is strictly decreasing:
its logarithmic derivative is at most 2/z-1/2<0.
Hence the inequality fails throughout n>=2^28. The class-C
terminal prime exists, contradicting (27). □

**Corollary (separate finite premise).** Under the preceding
Dedekind GRH and the published initial classification P2.1
(Berndt–Galway, through 10^9), the cubic polynomial image contains
no normalized upper Brown neighbor at any positive index.
Indeed 2^28<10^9; in the remaining finite prefix P2.1 permits
only n=4,5,7 with upper neighbors 3,6,36, none a cube.
A rational cube equal to an integer has integral cube root.
No new finite search has been performed, and this corollary
does not classify arbitrary cubic upper neighbors: A(t)^3 is
a particular subset of cubes. For the assertion h>=2 the
cases n<4 have n!/4<2 and cannot equal h(h-1).
The previous search evidence is not an assumption of GRH.
The mathematical tail theorem (27) uses no finite search premise.

### 9.5. A real-tree barrier to the proposed unbounded-degree lemma
(E2.12-W12; unconditional structural restriction)

For a real nonconstant polynomial P with every finite local degree
odd and all finite critical values in {0,1}, the derivative does
not change sign on the real line. Hence P is strictly monotone
and has odd degree, and both 0 and 1 have a unique real preimage.
If deg P>1, **at least one of these two real preimages is critical.**

Proof. The inverse image of [0,1] is the Shabat tree. Here is also
an elementary justification of the connectedness being used:
over the open interval there are deg P disjoint inverse-image
edges, since no critical value lies inside. Their endpoints are
the distinct zeros of P and P-1. All finite ramification is over
these fibers, so subtracting the sum of local degrees minus one
(=deg P-1, by the degree of P') from 2 deg P gives deg P+1
vertices. The embedded graph has no cycle: a cycle would enclose
a bounded region on whose boundary Im P vanishes; by the maximum
principle Im P would vanish in the region, impossible for a
nonconstant holomorphic polynomial. With deg P edges and
deg P+1 vertices, the resulting forest is connected.
The segment of the real axis between the two unique real
preimages is one entire edge, whose interior contains no vertex.
If both endpoints were regular they would be leaves of the
graph. That edge would then be a connected component by itself,
so the whole graph would have one edge, contrary to deg P>1. □

In particular, composing two real polynomials whose finite
critical values lie in {0,1} and whose local degrees lie in
{1,r}, with odd r>=3, cannot preserve this passport if the inner
polynomial actually has *both* critical values and the outer
degree exceeds one. To preserve local degree r at each critical
point of the inner polynomial, the outer map must be unramified
at both its real input values 0,1 and take both to {0,1}.
Strict monotonicity makes the images distinct. This contradicts
the preceding lemma. The same obstruction holds after real
affine changes of the two distinct inner critical values.
It does not rule out composition with nonreal critical values,
a one-critical-value inner polynomial, or indecomposable maps.
It explains why straightforward real Shabat composition cannot
establish the unbounded-degree conjecture of Section 7.4.
No general bound on the degree of rational dessins is asserted.

### 9.6. Proof audit, references, and next gap

- The prime in (n/2,n] must have factorial valuation one. This
  is an exact pointwise requirement, not a density argument over
  different indices. Natural density plus the prime number theorem
  gives a witness in every sufficiently large dyadic interval
  for a *fixed* field. It alone supplies no numerical onset.
- The GRH calculation keeps the normalization D/|C| and removes
  higher prime powers and bad primes. The explicit bound for the
  cubic field does not require knowing its exact Galois group.
- The fixed-root obstruction only concerns simple factors. At a
  multiple root of G the valuation may be compatible with an
  integer factorial exponent >=2, which is why the terminal
  interval is necessary.
- The cubic proof works for rational t because integrality of
  A(t) forces its denominator to divide 2. The general uniform
  height statement uses integer t; it does not silently allow
  arbitrary rational denominators in a varying family.
- The earlier coefficient 21/11 is unchanged. The result
  advances the factorial-specific obstruction and proves a
  composition limitation, not a stronger broad lower coefficient.
- Existing general multiplicity-capacity results of Berend–Harmse
  (L13, Section 5), and Ma Yicen's research draft (L27, Theorems
  1.1 and 6.1) already study allocation of factorial valuations
  to polynomial factors. They were inspected for overlap; their
  analytic mass laws are not used as hypotheses here.
- The new GRH results use only the fixed-field Chebotarev theorem,
  not the December announcement or ordinary abc. The relevant
  GRH condition is stated explicitly; no proof of it is claimed.
- No independent reviewer or formal checker was available for
  this continuation. The derivations have undergone a written
  self-audit, not the independent AI audits of the earlier turn.

**[S5]** Hendrik Lenstra, *The Chebotarev Density Theorem*, author
lecture notes, Fact 2.1 and Theorem 3.1, p. 3:
https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf .
The relevant text and rendered page were inspected. Used for the
root/Frobenius criterion and natural density (not just infinitude).

**[S6]** Loïc Grenié and Giuseppe Molteni, *An explicit Chebotarev
density theorem under GRH*, J. Number Theory 200 (2019), 441–485,
DOI https://doi.org/10.1016/j.jnt.2018.12.005 .
Author preprint v3 https://arxiv.org/pdf/1709.07609 :
definition of unramified psi_C on p. 1 and Theorem 1.1,
equation (1.5), rendered p. 2 inspected. Used with base Q and
absolute field discriminant, not polynomial discriminant.
The theorem assumes Dedekind GRH. The interval subtractions and
bounds (24), (25), (27) are our deductions.

**[S7]** Daniel Berend and Jørgen E. Harmse, *On polynomial-factorial
diophantine equations*, Trans. AMS 358 (2006), 1741–1779,
https://doi.org/10.1090/S0002-9947-05-03780-3 .
Section 5.4 and Conjecture 5.1 reviewed in the accessible article
text and p. 1758 rendered page; context only.

**[S8]** Ma Yicen, *Weighted equidistribution of factorial prime
valuations in fixed power bands*, arXiv:2609.37460v1,
https://arxiv.org/html/2609.37460v1 . Theorems 1.1 and 6.1
and draft status read; no reliance on its unreviewed proof.

**[S9]** Berndt–Galway, *On the Brocard–Ramanujan Diophantine
equation n!+1=m^2*, Ramanujan J. 4 (2000), 41–42,
https://doi.org/10.1023/A:1009873805276 .
For the optional all-index corollary only, inherit project P2.1
(see ai/P.md, L05 source-read record). This turn checked the
publication metadata and the secondary confirmation in D. Marques,
*The Fibonacci version of the Brocard–Ramanujan Diophantine
equation*, Portugal. Math. 68 (2011), 185–189,
https://doi.org/10.4171/PM/1887 ; the published finite computation
was not reproduced and the original full text not reread this turn.

**Next mathematical lemma toward Brocard.** Find a structural
constraint forcing a hypothetical new upper neighbor into a
polynomial image with no real simple roots, with a bounded
simple degree and controlled coefficient height, or find an
obstruction to the remaining images with real simple roots.
Neither follows from the present results. The broad height question
(23) and the full classification remain open. The trivial
representation P(T)=T illustrates why restricting a chosen
parametrization is not a restriction on all Brown indices.

**Coordination for this continuation.** Rechecked live main, branch
tips, the existing manuscript and open PR/issue lists. At entry,
all prior tips matched the previous verification. Before writing,
the new research/web-A6.109 reservation appeared; its manuscript
concerns continued-fraction periods of sqrt(sf(n!)), explicitly
disjoint from E2.12 and the Wilson branch. The base main remained
5cd33a380926705e083a3addbebe7515b05ac389. Only the existing
web-E2.12 manuscript is edited; no new branch is created. Final
remote tip and changed-path verification accompany delivery.
