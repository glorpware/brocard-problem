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

$$
\operatorname{fr} _ r(z)=\prod_p p^{\thinspace v_p(z)\bmod r},
\qquad D_r(h)=\operatorname{fr} _ r(h(h-1))\quad(h\ge2),
$$

using least nonnegative residues. For a real coefficient C>0, consider

$$
\mathcal H_r(C):\quad
\exists K\in\mathbb R\ \forall h\in\mathbb Z_{\ge2},\qquad
\log h\le C\log(2D_r(h))+K.                         \tag{1}
$$

All logarithms are natural. Constants in asymptotic estimates are
independent of the member of a constructed sequence.

The principal new project deduction is

$$
\boxed{\mathcal H_r(C)\Longrightarrow
 C\ge L_r:=\frac{r(r^2-r+1)}{r(r-1)^2-1}}
 \qquad(r\ge3\text{ odd}).                         \tag{2}
$$

In particular,

$$
\boxed{\mathcal H_3(C)\Longrightarrow C\ge21/11.}   \tag{3}
$$

The integrated E2.12 supplied C>(2r-1)/(2r-2) for odd r.
E2.14, **assuming ordinary abc**, supplies every
C>U_r:=(r-1)/(r-2). The exact difference is

$$
U_r-L_r=\frac1{(r-2)(r(r-1)^2-1)}.                \tag{4}
$$

For r=3 the necessary bound improves from C>5/4 to C>=21/11,
while the conditional sufficient range remains C>2.
Neither endpoint C=21/11 nor C=2 is decided here.
No upper bound with coefficient L_r is proved.

At a Brown index n>=4,

$$
h=(m+1)/2,\qquad h(h-1)=n!/4,\qquad
D_r(h)=R_r(n):=\operatorname{fr} _ r(n!/4).           \tag{5}
$$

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

$$
P(T)(P(T)-1)=W(T)^rF(T).                          \tag{6}
$$

Suppose deg P=d>0, deg F=v>=2, F is squarefree, and P(t)>1, F(t)>0
for all sufficiently large real t. Suppose P(t) is integral at
all integer t in a fixed progression t=a modulo M, where M>=1.
Then there is an unbounded sequence of such t for which

$$
D_r(P(t))\ll t^{v-1}\asymp P(t)^{(v-1)/d}.         \tag{7}
$$

Constants may depend on the fixed polynomials, progression and chosen
prime. No assertion that polynomial values are squarefree is needed.

**Proof.** Choose a prime p not dividing M, the denominators of W,
or the nonzero resultant Res(F,F'), for which F has a root modulo p.
The elementary argument below ensures existence. The root is simple.

If F(b_j)=0 modulo p^j and F'(b_j) is a unit modulo p, exactly one
integer u in [0,p) gives a root b_j+u p^j modulo p^(j+1), since

$$
F(b_j+u p^j)\equiv F(b_j)+u p^jF'(b_j)
 \pmod {p^{j+1}}.
$$

This constructs a root modulo p^(rk) for every k>=1. Use CRT with
t=a modulo M, and select the representative

$$
Mp^{rk}\le t_k<2Mp^{rk}.                          \tag{8}
$$

The intervals are disjoint and t_k tends to infinity. Since
p^(rk)|F(t_k), identity (6) gives

$$
D_r(P(t_k))
=\operatorname{fr} _ r(F(t_k))
=\operatorname{fr} _ r(F(t_k)/p^{rk})
\le F(t_k)/p^{rk}\ll t_k^{v-1}.
$$

Also P(t_k) is comparable to t_k^d. Discard finitely many initial terms
for positivity. □

**Prime existence, with proof.** A nonconstant integer polynomial F has
infinitely many prime divisors of its nonzero integer values. Otherwise
let S contain all of them, let M_0 be their product, and choose a_0 with
c=F(a_0) nonzero. The polynomial

$$
G(X)=F(a_0+cM_0X)/c
$$

belongs to Z[X], is nonconstant, and is congruent to 1 modulo M_0
at every integer input. These facts follow by expanding the difference
from F(a_0). For sufficiently large integer X, |G(X)|>1, so a prime
divisor of G(X) lies outside S yet divides a value of F, a contradiction.
For squarefree F, Res(F,F') is nonzero. Excluding finitely many primes
therefore gives the simple root required above. This is Schur's elementary
argument, reproduced here; no prime search is undertaken.

Substituting (7) into (1) and dividing by log t_k proves

$$
\mathcal H_r(C)\Longrightarrow C\ge d/(v-1).       \tag{9}
$$

This is a weak endpoint inequality, not a strict one.

## 3. Prescribed ramification by polynomial integration (E2.12-W2–W3)

Fix an odd integer r>=3 and set

$$
I_r=\int_0^1(1-u^r)^{r-1}\thinspace du,\qquad
A_r(T)=I_r^{-1}\int_0^T(1-u^r)^{r-1}\thinspace du.          \tag{10}
$$

These are finite polynomial integrations. In particular I_r is a positive
rational number and A_r is a rational polynomial. Explicitly,

$$
I_r=\sum_{j=0}^{r-1}\frac{(-1)^j\binom{r-1}{j}}{rj+1},
\quad
A_r(T)=I_r^{-1}\sum_{j=0}^{r-1}
 \frac{(-1)^j\binom{r-1}{j}}{rj+1}T^{rj+1}.
$$

Positivity of I_r follows from its integral.

### Proposition 3.1: exact residual factor

Put a_r=r(r-1)+1, P_r=A_r^r, and d_r=r(r^2-r+1).
There is a squarefree V_r in Q[T], of degree v_r=r(r-1)^2, with

$$
P_r-1=(T^r-1)^rV_r,\qquad
P_r(P_r-1)=[A_r(T)(T^r-1)]^rV_r.                 \tag{11}
$$

The finite critical values of P_r lie in {0,1}; every finite local degree
is 1 or r.

**Proof.** We have deg A_r=a_r, A_r(1)=1 and

$$
A_r'(T)=I_r^{-1}(1-T^r)^{r-1}.                    \tag{12}
$$

All monomial exponents in A_r are 1 modulo r. Thus for every complex
r-th root of unity zeta,

$$
A_r(\zeta T)=\zeta A_r(T),\qquad A_r(\zeta)=\zeta.
$$

At T=zeta, A_r' has exact zero order r-1; therefore

$$
A_r(T)=\zeta+c_\zeta(T-\zeta)^r+
 O((T-\zeta)^{r+1}),\qquad c_\zeta\ne0.
$$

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

$$
D_r(h)\ll_r h^{(v_r-1)/d_r}.
$$

For each r the prime and progressions are fixed once and their constants
are absorbed here. Equation (9) gives (2), and subtraction gives (4).

This is stronger than the previous odd threshold: since

$$
U_r-\frac{2r-1}{2r-2}=\frac{r}{2(r-1)(r-2)},
$$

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

$$
A(T)=\frac{2T^7-7T^4+14T}{9},
\qquad A'(T)=\frac{14}{9}(T^3-1)^2.
$$

Define

$$
Q(Z)=8Z^4-60Z^3+258Z^2-557Z+729,\qquad F(T)=Q(T^3).
$$

The exact identity is

$$
\boxed{A(T)^3-1=
 \left(\frac{T^3-1}{9}\right)^3Q(T^3).}            \tag{13}
$$

It can be checked directly, without symbolic software, by multiplying

$$
Z(2Z^2-7Z+14)^3-729=(Z-1)^3Q(Z)
$$

and setting Z=T^3. Proposition 3.1 independently proves the multiplicity
and separability of its quotient.

For every integer t=1 modulo 9, both A(t) and (t^3-1)/9 are integers.
For t>1, put h=A(t)^3. Then

$$
h(h-1)=
 \left(A(t)\frac{t^3-1}{9}\right)^3F(t),
\qquad
\boxed{D_3(h)=\operatorname{fr} _ 3(F(t)).}           \tag{14}
$$

The exact equalities F(1)=378 and F'(1)=3Q'(1)=-567 show that
1 is a simple root of F modulo 2. Hensel lifting and CRT give,
for every k>=1, a t_k with

$$
t_k\equiv1\pmod9,\quad 2^{3k}\mid F(t_k),\quad
9\cdot2^{3k}\le t_k<18\cdot2^{3k}.                 \tag{15}
$$

This defines a sequence without evaluating its large members.
The intervals are disjoint, and A is strictly increasing; the h_k
are therefore distinct and unbounded.

For t>=2,

$$
t^7/8\le A(t)\le t^7.
$$

For the first inequality use 7/t^3<=7/8 in the formula for A and
keep its positive last term. For the second,

$$
t^7-A(t)=\frac{7t}{9}(t^3-1)(t^3+2)\ge0.
$$

Also 0<F(t)<=1612t^12 for t>=2, by summing the absolute coefficients
of Q. Equations (14)–(15) imply

$$
D_3(h_k)
\le F(t_k)/2^{3k}
<29016t_k^{11}
\le29016\cdot512^{11/21}h_k^{11/21}
<10^6h_k^{11/21}.                                \tag{16}
$$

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

$$
\frac{v_p(n!)}{\log(n!)}\longrightarrow0
\quad(n\longrightarrow\infty).                   \tag{17}
$$

**Proof.** Legendre's sum gives

$$
v_p(n!)=\sum_{j\ge1}\left\lfloor n/p^j\right\rfloor
\le n/(p-1).
$$

The last floor(n/2) factors of n! are at least n/2.
Thus the ratio in (17) is O_p(1/log n). □

For the sequence in Lemma 2.1, with p avoiding the denominators of W,

$$
v_p(h_k(h_k-1))\ge rk,\qquad
\log(h_k(h_k-1))=2d\thinspace rk\log p+O(1).
$$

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

$$
9p^{3k}\le t_k<18p^{3k},\qquad k\ge1.
$$

Every h_k satisfies (16), and **no** positive integer n satisfies

$$
4h_k(h_k-1)=n!.                                  \tag{18}
$$

**Prime existence.** F is nonconstant and squarefree by Proposition 3.1
and (13). Schur's argument gives infinitely many prime divisors of
its nonzero values; omit primes below 257 and those dividing its
nonzero resultant with F'. This is an existence proof, not a search.

**Exclusion.** If (18) held, (14), p>=257 and the imposed divisibility
would give v_p(n!)>=3k. Legendre's bound forces n>=3k(p-1).
But h_k<=t_k^21, so

$$
n!=4h_k(h_k-1)<4t_k^{42}
<4\cdot18^{42}p^{126k}.                           \tag{19}
$$

Integration of log x gives n!>(n/e)^n>(n/3)^n.
Since n>=3k(p-1),

$$
n!>[k(p-1)]^{3k(p-1)}
\ge(p-1)^{3k(p-1)}
\gt p^{(3/2)k(p-1)}
\ge p^{384k}.
$$

We used p-1>sqrt p and p-1>=256. However,
p^(258k)>4*18^42 for p>=257>18 and k>=1,
contradicting (19). □

The exact factorial equality and the actual large prime power are both
essential here; equality only of power-free parts is insufficient.

### Explicit cutoff for the p=2 sequence

For (15), k>=2^43 precludes a factorial input. Its upper bound is
n!<2^(126k+212), since 18<2^5. The forced valuation implies n>=3k,
whereas

$$
n!\ge(3k)!>(3k/e)^{3k}>k^{3k}\ge2^{129k}.
$$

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

$$
c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}.
$$

Write h-1=A x^r and h=B y^r with A,B r-th-power-free.
Coprimality gives AB=D_r(h)=D. Therefore

$$
\operatorname{rad}(h(h-1))
\le Dxy
=D^{1-1/r}(h(h-1))^{1/r}
<D^{1-1/r}h^{2/r}.
$$

Apply abc to (h-1)+1=h. For 0<epsilon<(r-2)/2,

$$
h<
K_\varepsilon^{\thinspace r/(r-2-2\varepsilon)}
D^{(r-1)(1+\varepsilon)/(r-2-2\varepsilon)}.         \tag{20}
$$

For C>U_r=(r-1)/(r-2), choose

$$
\varepsilon=
\frac{C(r-2)-(r-1)}{2C+r-1}>0.
$$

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

$$
(r-1)\deg W\le d-1,\qquad
\deg V\ge\frac{(r-2)d+r}{r-1}.                    \tag{21}
$$

For our P_r,

$$
P_r'=\frac r{I_r}[A_r(T)(1-T^r)]^{r-1},
$$

so equality holds. After exactly the one-degree saving of Lemma 2.1,
the coefficient furnished by the degree estimate is at most

$$
\frac{(r-1)d}{(r-2)d+1}<\frac{r-1}{r-2}.          \tag{22}
$$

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

$$
UA+VB=c.
$$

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

$$
\exists C_0,K_0>0\ \forall n\ge4\ \forall h\ge2,\quad
D_3(h)=R_3(n)\Longrightarrow \log h\le C_0n+K_0.   \tag{23}
$$

The quantifiers must be uniform in n and h, and the premise retains
zero residual valuations at all primes above n. At a Brown input,
h>sqrt(n!)/2. Consequently (23) would imply finiteness by factorial
growth. Classification would additionally require an effective bound
overlapping a justified initial classification. Neither step is supplied.

Ordinary abc already gives (23) conditionally, using (20) and

$$
R_3(n)\le\left(\prod_{p\le n}p\right)^2,\qquad
\log\prod_{p\le n}p=O(n).
$$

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

$$
G(T)=c\prod_{i=1}^u f_i(T)^{m_i},\qquad
c=a/b\in\mathbb Q^\times,\quad a\ne0,\ b>0,
$$

where the f_i are distinct primitive irreducible integer polynomials and
the m_i are positive integers. Define

$$
S(T)=\prod_{m_i=1}f_i(T).
$$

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

$$
g(Y)=l^{s-1}S(Y/l)
$$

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

$$
4P_r(t)(P_r(t)-1)=n!,\qquad t\in\mathbb Q,
$$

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

$$
E_K(z)=\left(\frac{z}{2\pi}+2\right)\log|\operatorname{disc}K|
       +\left(\frac{z^2}{8\pi}+2\right)D .
$$

Assume GRH for the Dedekind zeta function(s) required by
Grenié–Molteni's Chebotarev theorem in K/Q (in particular, GRH
for zeta_K; the full Dedekind GRH is sufficient). Then at any
solution with n>=2,

$$
\boxed{\frac n2\ \le\space
2\sqrt n\thinspace E_K(\log n)+D\sqrt n\log n+D\log B.}       \tag{24}
$$

**Proof.** Use the unramified prime-power function psi_C of
Grenié–Molteni [S6, p. 2, Theorem 1.1, eq. (1.5)]:

$$
\left|\frac D{|C|}\psi_C(x)-x\right|
 \le \sqrt x\thinspace E_K(\log x)\qquad(x\ge1).
$$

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

$$
\boxed{\log H\ge c_s\thinspace\frac{\sqrt n}{\log n}.}        \tag{25}
$$

The other factors and multiplicities of G need not have bounded
degree or coefficient height. Only its rational constant and simple
part enter this statement.

Here are the uniform field bounds. The coefficients of the monic g
other than its leading coefficient have absolute value at most H^s.
Every root has absolute value at most 1+H^s by the elementary
Cauchy root bound. Thus

$$
\Delta\le (4H^s)^{s(s-1)},\quad
\log B=O_s(\log H),\quad D\le s!.
$$

Furthermore, for a finite Galois field K of degree D ramified only
at primes dividing Delta,

$$
\log|\operatorname{disc}K|
 \le D\bigl(\log\operatorname{rad}(\Delta)+\log D\bigr).
                                                            \tag{26}
$$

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

$$
O_s\bigl(\sqrt n\thinspace\log n\log H+
\sqrt n(\log n)^2+\log H\bigr).
$$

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

$$
A(T)=(2T^7-7T^4+14T)/9,\qquad P_3=A^3.
$$

We prove that, under the Dedekind GRH hypothesis for the fixed field
defined below, no rational t can satisfy

$$
4A(t)^3(A(t)^3-1)=n!\qquad(n\ge 2^{28}).            \tag{27}
$$

This specializes Section 9.1 more efficiently than using the full
degree-12 residual polynomial Q(T^3).

**Algebraic reduction.** Put

$$
J(T)=2T^4+6T^3+12T^2+13T+9.
$$

Direct polynomial division gives

$$
9(A(T)-1)=(T-1)^3J(T).
$$

The only real root of A-1 is 1 and its multiplicity is exactly
three, so J has no real root. It is squarefree by the derivative
calculation for A in Section 3. If (27) holds with rational t,
then (2A(t)^3-1)^2=n!+1. A rational whose square is an integer
is integral. For n>=2 this integer square root is odd; hence
A(t)^3 is an integer, and the rational A(t) is itself an integer.
The rational root theorem applied to
2T^7-7T^4+14T-9A(t) now shows that the denominator of t divides 2.

Let g(Y)=128 J((Y-3)/4), so

$$
g(Y)=Y^4+42Y^2+56Y+525.
$$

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

$$
J'(\alpha)=14(\alpha^2+\alpha+1)^2/(\alpha-1),
$$

obtained by differentiating the factorization of A-1 and using
9A'=14(T^3-1)^2. The products over the four roots are

$$
\prod(\alpha-1)=J(1)/2=21,\quad
\prod(\alpha^2+\alpha+1)=9/4 .
$$

For the second equality use the resultant with T^2+T+1:
J(zeta_3)=-3zeta_3^2 and its conjugate multiply to 9; divide
by the leading coefficient 2 squared. The discriminant formula for
a quartic of leading coefficient 2 gives

$$
\operatorname{disc}J=2^2\prod J'(\alpha)
 =2^2\thinspace3^3\thinspace7^3.
$$

The roots of g are 4alpha+3, so

$$
\operatorname{disc}g=4^{12}\operatorname{disc}J/2^6
=2^{20}3^3 7^3.
$$

Thus K is unramified outside 2,3,7. Apply the proof of (26) directly
with this three-prime set, which also contains the ramification of
Q(zeta_3):

$$
\log|\operatorname{disc}K|
\le D\log(42D)<8D\le384.
$$

The strict inequality uses 42*48=2016<exp(8), for example
exp(1)>8/3 by its positive Taylor series.

**Effective terminal prime under GRH.** Assume GRH for K as in
Section 9.3 and apply [S6, Theorem 1.1, eq. (1.5)] to C.
For n>=2^28 all primes in the interval are above 7.
If there were no class-C prime there, the same difference argument
as in Section 9.3, now with no bad-prime cost in this interval,
would require

$$
\frac{\sqrt n}{2}\le 2E_K(\log n)+48\log n.
$$

Using pi>3, D<=48 and log|disc K|<=384, with z=log n,
the right side is at most

$$
2[384(z/6+2)+48(z^2/24+2)]+48z
=4z^2+176z+1728.
$$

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


---

## 10. Final continuation: mandatory power-free mass on both neighbors

**13 December 2026; GPT-6.2 (commit identifier gpt-6.2-sol-web).**
New written AI deductions pending independent review. No abc, GRH,
numerical experiment, research code, or finite computational premise
is used in Section 10. The fixed-parameter analytic mass law is already
recorded in B8.23 (AI-reviewed, not specialist-reviewed); Section 10.1
rederives its needed special case from the published Heath-Brown
derivative theorem, so the new deductions do not depend on the
unreviewed Ma preprint. We do not claim a new proof of the entire
Brocard conjecture or priority over the polynomial-factorial literature.

### 10.1. Analytic input, independently assembled

Let F=n!, L=log F, e_p=v_p(F). For a fixed integer r>=2 and fixed
0<=alpha<gamma<=1,

$$
\sum_{\substack{n^\alpha<p\le n^\gamma\cr e_p\equiv c\pmod r}}
 e_p\log p=\left(\frac{\gamma-\alpha}{r}+o(1)\right)L.
\tag{28}
$$

Here c is any fixed residue; n tends through all positive integers.
For N=n!/4 (n>=4) the same conclusion holds with L=log N and
e_p=v_p(N): the prime 2 contributes O(n) and the logarithmic
normalization differs by log 4.

This is the d=1 specialization of B8.23, and is the fixed-band
statement of [S8, Theorem 1.1], itself corresponding to
Berend--Harmse [S7, Conjecture 5.1]. For precision we give the
needed independent analytic assembly. The external non-elementary
inputs are the standard prime number theorem, Weyl's equidistribution
criterion, and Heath-Brown's published k-th derivative theorem
[S10, Theorem 1]. No effective rate is extracted.

**Derivative consequence.** Fix positive u,c,C and a scale P tending
to infinity. Suppose M is between constant multiples of P^u and P
(or larger than the first and at most a constant times the second).
On a real interval contained in [M,2M], suppose

$$
|g^{(k)}(x)|\asymp R M^{-k},\qquad P^c\ll R\ll P^C,
$$

with a fixed k>=3 chosen so that ku>C. The implied comparison
constants are fixed. The sign is constant. Write N_0 for the number
of integers in any subinterval. Translation of the subinterval and,
if necessary, conjugation of the exponential sum allow [S10,
Theorem 1] with lambda comparable to R M^{-k}. Its bound is

$$
\ll N_0^{1+\eta}
\left(\lambda^{1/k(k-1)}
+N_0^{-1/k(k-1)}
+N_0^{-2/k(k-1)}\lambda^{-2/k^2(k-1)}\right).
$$

If N_0<=1 use the trivial estimate. Otherwise all powers of N_0
after expansion are positive; replace N_0 by O(M). The bracket
then becomes, after pulling out M^{1+eta},

$$
(RM^{-k})^{1/k(k-1)}
 +M^{-1/k(k-1)}+R^{-2/k^2(k-1)}.
$$

Each term saves a positive fixed power of P. Choose the auxiliary
eta>0 small enough to absorb M^eta. Thus on every subinterval
the sum is O(M P^{-sigma}) for some sigma>0 depending on the
fixed parameters. The first derivative or a linear twist is not
needed. Intervals containing an endpoint integer are handled by
translation or by omitting at most one term.

**Prime phases.** First assume
1/(J+1)<alpha<gamma<1/J with J fixed. For a fixed nonzero
integer vector (u_1,...,u_J), put

$$
f(x)=\frac n r\sum_{j=1}^J u_j x^{-j}.
$$

Let j0 be the least index of a nonzero u_j. On a dyadic interval
(P,2P] meeting this band, put T=nP^{-j0}. Because the endpoints
are strictly inside the band, there are fixed c0,C0>0 such that
P^{c0} << T << P^{C0}. We prove, uniformly for any subinterval
I of this dyadic piece,

$$
\sum_{p\in I}(\log p)\exp(2\pi i f(p))\ll P^{1-\sigma_0}.
\tag{29}
$$

Use the finite Dirichlet convolution identity

$$
\Lambda=\Lambda_{\le V}+\mu_{\le U}\ast\log
 -\mu_{\le U}\ast1\ast\Lambda_{\le V}+\mu_{>U}\ast1\ast\Lambda_{>V},
$$

where U=V=floor(P^{1/4}), log denotes the arithmetic function
log x, and * is Dirichlet convolution. This identity follows
by splitting mu and Lambda into their two truncations and using
Lambda=mu*log and log=1*Lambda. The first term vanishes on I.

For the two Type I terms, group the short factors into q<=UV
and use the bound sum_{b|q} Lambda(b)=log q for the coefficient
in the third term. The inner variable x lies at scale M=P/q
at least P^{1/2}. The k-th derivative of f(qx) has magnitude
comparable to T M^{-k}; its leading j0 term dominates, since the
ratio of any later term to that term is O(P^{-1}) with fixed
frequencies and fixed k. On each subinterval apply the derivative
consequence above. Removing the log weight by partial summation
and summing 1/q costs only fixed powers of log P. This gives a
power-saving bound O(P^{1-sigma_1}).

For the last convolution use coefficients mu(m), m>U, and
b_l=sum_{d|l,d>V}Lambda(d)<=log l, l>V. In each nonempty dyadic
product block, scales M,L_0 satisfy ML_0 asymp P and both
are at least a fixed constant times P^{1/4}. Cauchy--Schwarz
in m, followed by expansion over ordered pairs l1,l2, leads to
unweighted sums of the phase f(ml1)-f(ml2). For a nonzero
separation Delta=|l1-l2| the derivative magnitude on the
intersection of the two product intervals is

$$
\asymp (T\Delta/L_0) M^{-k}.
$$

Indeed the leading reciprocal-power difference is bounded
above and below by constant multiples of Delta L_0^{-j0-1}
by the mean value theorem. For a later index j, its ratio
to the leading term after differentiation is O((ML_0)^{-(j-j0)}).
There is no loss in this comparison even when Delta=1.
The intersection in m is an interval, so the subinterval
version of the derivative estimate applies.

There are O(L_0^2 P^{-c0/2}+L_0) diagonal or close pairs
Delta<=L_0 P^{-c0/2}. Use the trivial O(M) bound for these.
For the remaining pairs R=T Delta/L_0 lies between fixed
multiples of P^{c0/2} and P^{C0}. Choose fixed k sufficiently
large that k/5>C0, and use M>>P^{1/4}, hence M>>P^{1/5}.
The derivative consequence gives O(M P^{-sigma_2}).
The squared block sum is consequently at most

$$
\ll (ML_0\log(2P))^2
       (P^{-c0/2}+L_0^{-1}+P^{-sigma_2}).
$$

After taking square roots and summing O((log P)^2) blocks we
still have a positive power saving. Removing proper prime
powers from the von Mangoldt sum costs O(sqrt(P)(log P)^2).
This proves (29), with fixed parameters; no estimate with
growing J or r is asserted.

**Pass to valuation mass.** Abel summation against 1/p
gives O(P^{-sigma_0}) on each dyadic piece. There are O(log n)
pieces in the fixed band and P>>n^alpha, so every nonzero
frequency sum with weights log p/p is o(1). The total weight
is (gamma-alpha)log n+O(1), by the prime Mertens estimate.
Thus the probability measures on the J-dimensional torus
at the points

$$
(\lbrace n/(rp)\rbrace,\ldots,\lbrace n/(rp^J)\rbrace)
$$

with weights proportional to log p/p converge weakly to
uniform measure: their nontrivial Fourier coefficients tend to
zero. Weyl's criterion, or approximation by continuous
functions and then trigonometric polynomials, yields convergence
on the half-open r-adic boxes, since their boundaries have
Lebesgue measure zero. At all inputs including boundaries,

$$
\lfloor n/p^j\rfloor\bmod r
 =\lfloor r\lbrace n/(r p^j)\rbrace\rfloor .
$$

The valuation is the sum of the J floors. Exactly r^{J-1}
of the r^J boxes have any specified sum residue. This proves
the claimed residue fraction of reciprocal-prime weight.

Uniformly for p<=n, Legendre gives

$$
|e_p-n/p|\le 1+n/(p(p-1)).
$$

Its total weighted error over ANY subset of primes is O(n),
since theta(n)=O(n) and sum_p log p/(p(p-1)) converges.
Stirling or the elementary integral bounds give L=n log n+O(n).
We can therefore replace the reciprocal-prime weights by e_p log p
with normalized error o(1). The same calculation without a residue
condition gives total band mass ((gamma-alpha)+o(1))L, uniformly
for fixed endpoints. For a general fixed band, discard a small
neighborhood of 0 and fixed small neighborhoods of the finitely
many remaining breakpoints 1/j and 1. The retained finite union
lies strictly inside Legendre bands; the discarded total mass
is at most its logarithmic width times L+o(L).
First take n to infinity with this cover fixed, then let
the discarded width tend to zero. This proves (28). □

### 10.2. Mandatory residual support on each Brown neighbor
(E2.12-W13; unconditional asymptotic; also a unitary-split theorem)

Let r>=3 be fixed, put

$$
\beta_r=\frac{r-2}{2(r-1)},\quad
N=n!/4,\quad e_p=v_p(N),\quad L=\log N.
$$

For each fixed 0<alpha<beta_r define

$$
c_{r,\alpha}=(1-1/r)(\beta_r-\alpha)>0.
$$

**Theorem.** For any sequence of unitary splits N=ab,
gcd(a,b)=1, with log a/L and log b/L tending to 1/2
(in particular, every unbounded sequence of Brown indices),
each d in {a,b} satisfies

$$
\begin{aligned}
\sum_{\substack{p\mid d,\ p>n^\alpha\cr r\nmid e_p}}
 e_p\log p&\ge(c_{r,\alpha}-o(1))L,\\
\log\operatorname{fr} _ r(d)
 &\ge(c_{r,\alpha}-o(1))n^\alpha\log n,\\
\operatorname{card}\lbrace p\mid d:p>n^\alpha,\ r\nmid e_p\rbrace
 &\ge(c_{r,\alpha}/\alpha-o(1))n^\alpha .
\end{aligned}                                                    \tag{30}
$$

In the last two estimates the error may depend on r, alpha
and the convergence of the balance. For Brown indices the
balance error is O(1/L), so the statement is uniform over
all sufficiently large hypothetical Brown indices.

**Proof.** Unitarity means v_p(d) is exactly e_p or zero.
The total log mass of all r-divisible blocks is
(1/r+o(1))L by (28). The total log mass of blocks with
nonzero residue at primes p<=n^alpha is
((1-1/r)alpha+o(1))L by the same law.
Even giving ALL these blocks to d leaves at least

$$
\left(\frac12-\frac1r-(1-1/r)\alpha-o(1)\right)L
=(c_{r,\alpha}-o(1))L
$$

to be contributed by nonzero residues at p>n^alpha. This
is the first inequality. Each such prime contributes at least
log p to the logarithm of the r-free part of d. Since
e_p<=n/(p-1)<=n/(n^alpha-1), the second inequality follows
by comparing the first sum with n/(n^alpha-1) times the
logarithm of that r-free part and using L~n log n.
Finally the function log x/(x-1) decreases for x>1:
its derivative has numerator 1-1/x-log x<0. Thus each
prime in the tail contributes at most
n alpha log n/(n^alpha-1). Dividing the first inequality
by this maximum yields the count. All bounds apply separately
to either member. At a Brown index, b-a=1 and ab=N give
log a, log b=L/2+O(1), as required. □

Consequently for every fixed 0<epsilon<beta_r, for all
sufficiently large hypothetical Brown indices,

$$
\boxed{\min(\operatorname{fr} _ r(a),\operatorname{fr} _ r(b))
              \ge\exp(n^{\beta_r-\epsilon}).}                 \tag{31}
$$

Use alpha=beta_r-epsilon in (30); c_{r,alpha}log n tends
to infinity. Similarly each side has at least
n^{beta_r-epsilon} distinct nonzero-residue primes eventually
by using alpha=beta_r-epsilon/2 for the count.
For r=3, beta_r=1/4. No hypothetical large solution
can have a normalized neighbor d=C x^3 with positive
integer C<exp(n^{1/4-epsilon}), since the r-free part of C
equals that of d and is at most C. This conclusion applies
even when C varies with n, and to either side, not merely
to cubes or a prescribed coefficient. For r=4 the exponent
is 1/3; for fixed r increasing, beta_r tends to 1/2.
The statement is not uniform in an extraction degree r
growing with n. It says nothing for r=2, where beta_r=0.
There is no numerical onset.

B8.55--56 concern total support. E2.9 concerns a maximum or
product. Equations (30)--(31) constrain the nonzero-residue
blocks on each side separately, including a tail of primes, at
a fixed degree even with moving coefficients. Compare the
provisional perfect-power exclusions A8.46 (fixed degree) and
A8.49 (uniform in the exponent). E2.17--19 use perfect powers
in a separate isogeny comparison. The present necessary condition
applies to arbitrary hypothetical Brown solutions and gives no
uniform-in-degree threshold.

### 10.3. Sharpness of the exponent in the relaxed partition model
(E2.12-W14; unconditional asymptotic)

For every fixed r>=3 and fixed beta_r<gamma<1, for all large n
there is a unitary split ab=N with

$$
|\log a-L/2|=O(n),\qquad
|\log b-L/2|=O(n),\qquad
\log\operatorname{fr} _ r(a)=O_r(n^\gamma).
\tag{32}
$$

There is no assertion of adjacency.

**Proof.** Put all full blocks with e_p divisible by r into a.
Their log mass is (1/r+o(1))L< L/2. The blocks with nonzero
residue and p<=n^gamma have combined mass
((1-1/r)gamma+o(1))L. By gamma>beta_r this more than supplies
the deficit. Order these blocks by increasing prime and put
successive whole blocks into a until its log first reaches L/2.
This is an existence argument, not an executed search.
The overshoot is at most the largest full block log weight,
bounded by n log 2 using e_p<=n/(p-1) and the monotonicity
in the proof of (30). Put the other blocks into b.
The residual part of a uses only p<=n^gamma and each residue
is at most r-1, so its logarithm is at most
(r-1)theta(n^gamma)=O_r(n^gamma). This proves (32).

In particular the relaxed model with only full factorial prime
blocks, coprimality, and balance log d=L/2+o(L) has optimal
power-scale exponent beta_r for the smaller log residual.
Indeed (30) is a lower bound for every such sequence, whereas
(32) gives a family with exponent at most any gamma>beta_r.
This does not establish any sharpness for consecutive integers.
The split in (32) may have log(b/a) of order n, vastly larger
than the required log(1+1/a)=exp(-L/2+O(1)).
The lost exact shift by one is precisely where a stronger
Brocard argument must enter.

### 10.4. Exceptional-prime cost for varying polynomial models
(E2.12-W15; unconditional asymptotic)

Fix r>=2. Along a sequence of n tending to infinity, allow
a,b,W,V,t to depend on n. Here a/b is a nonzero reduced
rational constant, b>0, W,V are nonzero integer polynomials
coprime over Q[T], t is rational, and

$$
n!=\frac a b\thinspace W(t)^r V(t).
\tag{33}
$$

Use w=deg W, v=deg V and D=rw+v>0.
Let H>=2 bound |a|, b, and the absolute coefficients of W,V.
Assume that for some fixed 0<=beta<1,

$$
D\log(2DH)\le n^{\beta+o(1)}.                              \tag{34}
$$

The degrees may grow with n. The conclusion is

$$
\boxed{
\frac{rw}{D}\le\frac1r+(1-1/r)\beta+o(1).
}                                                         \tag{35}
$$

**Proof of the valuation step (exact inequality).** Write t=u/q
in lowest terms, q>0. Put U=q^w W(u/q) and Z=q^v V(u/q),
nonzero integers. Then

$$
n!=\frac{a}{b q^D}\thinspace U^r Z .
$$

For W or V constant use the ordinary constant-polynomial
resultant convention; coprimality and nonvanishing ensure
R=|Res(W,V)| is a positive integer (if one factor is a
nonzero constant, its appropriate power is the resultant).
Let B=|ab|qR. For p not dividing B, the values U,Z cannot
both be zero modulo p: q is invertible and a common root
would force p|Res(W,V). Therefore if p|U and p does not
divide B, e_p=v_p(n!) is exactly r v_p(U), hence r divides e_p.
For a prime dividing B we have in all cases
r v_p(U)<=e_p+v_p(b q^D), since a and Z are integers.
This also accounts for exterior primes p>n. Consequently

$$
r\log|U|\le\log(b q^D)+
\sum_{\substack{p\le n\cr r\mid e_p}} e_p\log p+
\sum_{\substack{p\le n,\ p\mid B\cr r\nmid e_p}}e_p\log p .
\tag{36}
$$

This inequality does not assume a fixed bad-prime set.

**Uniform size estimates.** The rational root theorem applied
to a W(T)^r V(T)-b n! shows that q divides the nonzero
leading coefficient a lc(W)^r lc(V); in particular
log q<=(r+2)log H. For the resultant, the Sylvester determinant
has order w+v<=D with row Euclidean norms at most sqrt(D+1)H.
Hadamard's inequality (including the constant-factor case) gives

$$
\log R\le D(\log H+\tfrac12\log(D+1)).
$$

Hence

$$
\log B=O_r(D\log(2DH)),\qquad
\log(b q^D)=O_r(D\log(2DH)).
$$

The same bound implies log(b q^D)=o(log(n!)).
In (33) the elementary polynomial upper bound
|W(t)|<=H(w+1) max(1,|t|)^w and its analogue for V give

$$
\log(n!)\le D\log\max(1,|t|)
                +O_r(\log(2DH)).
$$

By (34), D log(2DH)=o(log(n!)), so eventually |t|>2(D+1)H,
uniformly in the changing polynomials. For any nonconstant
integer polynomial f of degree k<=D and coefficient height H,
the leading term dominates the sum of lower terms at such t:
the latter is at most H |t|^k/(|t|-1), whereas the magnitude
of the leading term is at least |t|^k. Thus

$$
\log|f(t)|=k\log|t|+O(\log(2DH)).
$$

The bound holds for a nonzero constant as well. Substituting
in (33), using r fixed, yields

$$
\log(n!)=D\log|t|+O_r(\log(2DH)),
\quad
r\log|W(t)|=\frac{rw}{D}\log(n!)+O_r(\log(2DH)).
$$

Since |U|=q^w|W(t)|>=|W(t)|, (36) also bounds the last
expression on the left. This direction avoids assuming that
rational denominators are negligible individually; the full
denominator term was already paid in (36).

**Cost of the bad set.** For any fixed gamma with beta<gamma<1,
split the last sum in (36) at Y=n^gamma. At p<=Y, discard
the restriction p|B; by (28) the nonzero residues contribute
((1-1/r)gamma+o(1))log(n!). At p>Y use e_p<=n/(Y-1) and
sum_{p|B}log p<=log B. By (34) this tail is at most
n^{1+beta-gamma+o(1)}=o(log(n!)). The first sum in (36)
equals (1/r+o(1))log(n!). Divide by log(n!), take the
upper limit, then let fixed gamma decrease to beta.
This proves (35). All moving data entered only via (34);
the analytic input always had fixed r and fixed endpoints. □

For a fixed polynomial G=cW^r V with coprime factors this
recovers the familiar degree-capacity criterion rw/D<=1/r
for an unbounded factorial family. The fixed-polynomial
version is already in the literature conditional on the
valuation-mass formula [S7, Theorem 5.4(iii), p. 1759;
S8, Theorem 6.1]. The new content is the varying-degree/
coefficient tradeoff with quantitative allowance for moving
exceptional primes and rational inputs. No assumption on
real roots is needed, unlike Section 9.

### 10.5. Consequences for the entire saturated Shabat approach
(E2.12-W16; unconditional asymptotic)

Let P in Q[T] have degree d>1 with all finite critical values
in {0,1} and every finite local degree 1 or r, for fixed
odd r>=3. The factorization into rational roots grouped by
multiplicity can be written

$$
4P(T)(P(T)-1)=c W(T)^r V(T),
\qquad W,V\in Z[T],\quad \gcd_{\mathbb Q[T]}(W,V)=1 ,
$$

with W,V squarefree after multiplication by rational constants.
Take c in lowest terms and H bounding the data of this
particular integer factorization, as in (34).
Because all finite critical points have local degree r,

$$
w=(d-1)/(r-1),\qquad D=2d .
$$

This follows from counting the zeros of P' with multiplicity,
each contributing r-1. It does not assume any of the real-root
restrictions in Section 9. Inserting into (35) proves that
any infinite family of factorial inputs whose complexity
D log(2DH) satisfies (34) must obey

$$
\frac{r(d-1)}{2d(r-1)}
 \le \frac1r+(1-1/r)\beta+o(1).
$$

Equivalently the asymptotic cost is

$$
\beta\ge
\frac{r^2-2r+2}{2(r-1)^2}
-\frac{r^2}{2d(r-1)^2}-o(1).                       \tag{37}
$$

In particular:

* For each fixed nonconstant saturated model (d>1), there
  are only finitely many factorial inputs, including rational
  inputs. Here beta=0, while d>=r implies the right side
  of (37) is at least beta_r>0.
* For cubic saturated models of degree 21, even if their
  rational coefficients vary, the lower complexity exponent
  is 4/7. Thus no infinite sequence with
  D log(2DH)<=n^{4/7-epsilon} is possible for fixed
  epsilon>0. For fixed d this means log H has power-scale
  lower exponent at least 4/7.
* For a family with d tending to infinity, the limiting
  necessary exponent is
  1/2+1/(2(r-1)^2), equal to 5/8 for r=3.
  This statement concerns the factorization height H, not
  just a coefficient height for P without a factor bound.

This concludes the factorial-specific study of the proposed
unbounded-degree saturated-polynomial approach. Even a positive
answer to the purely algebraic existence problem in Section 7.4
would not supply an infinite factorial family with fixed r
and subcritical total factorization complexity.
It remains open whether rational saturated polynomials of
arbitrarily high degree exist with the desired integral
progressions; the broad necessary coefficient L_r in Section 3
is unchanged. No claim is made that (37) holds for all
parametrizations or provides any intrinsic lower bound on n.
The direct Brown restriction in (31) requires no parametrization.

### 10.6. Source checks, self-audit, and closing handoff

**[S10]** D. R. Heath-Brown, *A New k-th Derivative Estimate for
Exponential Sums via Vinogradov's Mean Value*, Proc. Steklov
Inst. Math. 296 (2017), 88--103.
Author version arXiv:1601.04493v3,
https://arxiv.org/html/1601.04493v3 .
Theorem 1 (p. 3 of author manuscript), and the subinterval
transfer in Section 4 were read in the accessible text;
publication metadata checked at
https://ora.ox.ac.uk/objects/uuid%3A18acb1dd-6b8b-43a7-8205-2b97a6da55fb .
The Oxford PDF theorem text was accessible, but the page-image
request failed; the versioned HTML supplies the theorem formula.
We use that theorem as an established input, not a reproof of
Vinogradov's mean value theorem. The fixed-power-band prime
sum and valuation assembly are spelled out in 10.1.

**[S7/S8 recheck].** Berend--Harmse, Theorem 5.4(iii),
printed p. 1759, was read in text and on the rendered page
(https://scispace.com/pdf/on-polynomial-factorial-diophantine-equations-3tdp9mkzz2.pdf#page=19).
It assumes their Conjecture 5.1. Ma's explicitly unreviewed
arXiv:2609.37460v1, Theorems 1.1 and 6.1 and Section 5,
were read in HTML. No result here relies solely on that draft.
The main's B8.23 has a separate fixed-band proof; its statement,
weight reduction and analytic method were reread.
These are the antecedents of 10.1 and the fixed-model capacity
bound, not sources for the new moving-set and two-neighbor
deductions. A8.46, A8.49, E2.9, E2.19 and B8.55--60 were
checked for scope. No claim of worldwide novelty.

**Written self-audit.** The following points are essential:
- (28) is a fixed-parameter result. Neither the bad-prime
  cutoff gamma nor the Fourier dimension or r is allowed
  to grow inside its limit.
- All limits along hypothetical unbounded Brown families
  express necessary conditions; existence is not assumed
  as an established fact.
- The full blocks, not only their residues, give log height.
  Unitarity is needed in (30). Replacing a unitary divisor
  by an arbitrary divisor would invalidate the argument.
- The remainder exponent at each selected prime is at least
  one, even if it is not exactly one; this is sufficient for
  (30). The estimates give a separate lower bound on BOTH
  residual parts, not just their product.
- (32) constructs exact unitary partitions but does not
  satisfy the shift by one. Its sharpness only concerns
  the relaxed logarithmic balance model.
- (36) counts the rational denominator, including primes
  above n; the resultant prevents sharing only outside
  the bad set. The varying-degree step requires the stated
  product D log(2DH), not just log H=o(log(n!)).
- The fixed r assumption is indispensable in the Fourier
  approximation and in the uniform polynomial estimates.
  The logarithmic lower complexity conclusions are about
  the stated factorization, not an arbitrary representation
  of a Brown root.
- Section 10 has no new numerical cutoff. Section 9's
  explicit cubic model exclusion has the stated GRH
  hypothesis and optional inherited P2.1 premise only.
  No finite computation is repeated or extended.
- This turn has no independent referee or kernel check.
  All new deductions are pending review. No previously
  registered claim is upgraded, no priority is asserted.

**Precisely what remains.** Equations (30)--(31) show that
small power-free coefficients cannot carry the required
factorial height, but (32) proves that the partition and
mass constraints alone still permit near-balanced examples
on the relevant scale. Neither this nor the earlier
polynomial obstruction gives a contradiction to every
exactly adjacent pair. A sufficient next lemma is the
factorial-specific height bound (23), or, in the equivalent
unitary split formulation, a lower bound on the nonzero
gap |a-b| excluding 1 for all sufficiently large n.
The new results impose size and residue-support conditions
on each side of that gap but do not control the additive
correlation between the two sides. No proof of the first
missing implication was found. A classification would
further need an effective onset and finite-prefix coverage.

**Closeout inventory.** Sections 2--5 give the improved
odd-degree necessary coefficient and the fixed-prime
construction obstruction (W1--W6); Section 6 is a reproof
of the conditional abc comparison (W7); Section 9 gives
the Galois obstruction, conditional varying-model bound
and cubic cutoff, and real-tree composition barrier
(W8--W12). Section 10 gives the direct two-neighbor
residual support bound (W13), sharpness in the relaxed
partition problem (W14), moving polynomial factorization
capacity (W15), and the saturated-model corollaries (W16).
The coefficient endpoint and unbounded-degree algebraic
existence question remain open. The full conjecture remains
open. This closes the investigation on its reserved topic,
without asserting a solution that has not been proved.

**Coordination.** At entry, live main and all branch tips
were checked against the preceding verified state. Before
the closing write, the A6.109 branch had advanced to
4465ee96332035b334ba238571b9182064fa724e (continued-fraction
period bound), and the Wilson branch to
b343e9abaa7a11ac0b895a21a161ffdc16cebe3b (Wilson gap and
integer rank reduction). Their commit scope and changed
paths were inspected; neither overlaps this manuscript's
power-free residual mass and polynomial-factorial height
question. The main base remains
5cd33a380926705e083a3addbebe7515b05ac389.
Only docs/research/web-E2.12.md is modified; no new branch,
shared registry, main edit, merge, deletion or force push.
Final remote verification accompanies the handoff.
