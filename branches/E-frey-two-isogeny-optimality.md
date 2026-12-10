# The full rational 2-isogeny component of a factorial Frey curve

## Scope and evidence

This note continues E3.2–E3.3. The question is whether another rational
2-isogeny can improve the minimal-discriminant gain in E3.2, while retaining
its conductor. The answer depends exactly on whether the **upper** normalized
factor is a square or a fourth power. There is no further case.

An independent hostile AI review passed the exact scope of E3.20–E3.23;
see [the review record](../docs/reviews/E3-frey-isogeny-hostile-review.md).
E3.20–E3.21 are reviewed deductions, E3.22 is a reviewed conditional
deduction, E3.23 is a finite computation, and E3.24 remains an unbuilt Lean
draft. The formulas themselves are unconditional. Applications to a Szpiro
inequality retain it as an explicit hypothesis. Neither ordinary abc nor an
announced effective theorem is used to classify the component. No new
Brocard index is excluded unconditionally here.

The elementary argument works on the larger family

\[
 a,b\in\mathbb Z_{>0},\qquad b=a+1,\qquad
 F=4ab,\qquad v_2(ab)\ge5. \tag{1}
\]

A solution of \(n!+1=m^2\), with \(n\ge8\) and \(m>0\), supplies (1) by
\(a=(m-1)/2\), \(b=(m+1)/2\), and \(F=n!\). Let \(E\) and \(O\) be the
even and odd members of \(\{a,b\}\). Thus \(32\mid E\), \(|E-O|=1\),
and \(a\ge31\). Choose the even signed root

\[
 A=\begin{cases}a,&a\text{ even},\\-b,&b\text{ even},\end{cases}
 \qquad A(A+1)=ab,
\]

and use the semistable curve of E3.2

\[
 E_A:y^2=x(x-A)(x+1).
\]

All rational curves connected to \(E_A\) by a chain of rational isogenies
of degree two have conductor \(\operatorname{rad}(ab)\). Write
\(\mathcal M_2(a)\) for the maximum of their absolute minimal
discriminants. In the factorial application this common conductor is
\(P_n=\prod_{p\le n}p\).

The restriction to degree-two chains matters. This note does not optimize
over rational isogenies of other degrees, arbitrary elliptic curves with
the same conductor, or arbitrary quadratic twists.

## Registered statements

### E3.20 Exact degree-two discriminant maximum

**Plain statement:** For positive consecutive integers a,b with 32 dividing ab,
the semistable signed Frey curve has the exact maximum (5) over its entire
rational degree-two isogeny component. The maximum is M0, max(M0,M1), or
max(M0,M1,M2), according as b is nonsquare, square but not fourth power, or
fourth power. All component conductors equal rad(ab).

**Proof idea:** Theorem 1 enumerates every rational order-two kernel, computes
minimal discriminants by reduced j-denominators, and stops the only possible
fourth-power continuation with Fermat's descent obstruction. No odd-isogeny
exclusion is included.

### E3.21 Optimal structural exponents

**Plain statement:** In the three respective strata, with F=4ab, the exact
maximum lies strictly between F^alpha/2^c and F^alpha, where
(alpha,c)=(5/2,10),(11/4,21),(23/8,35). The exponent is sharp in the larger
consecutive-factor family, without asserting an infinite factorial family.

**Proof idea:** Theorem 2 bounds the explicit positive polynomial expressions
uniformly in each parity class and supplies unbounded parameter families.

### E3.22 Explicit conditional Szpiro benchmarks

**Plain statement:** Suppose the maximizing curves at hypothetical Brocard
solutions satisfy |Delta_min|<=K P_n^7 uniformly. If the upper factor is a
square and K<=10^800000, or a fourth power and K<=10^875000, no such solution
has n>100000. These numerical Szpiro constants are additional hypotheses.

**Proof idea:** Apply E3.21, n!>(n/3)^n and P_n<=4^n. The exact integer
comparisons and endpoint losses are proved in
[the quantitative and verification note](../docs/research/E3-two-isogeny-verification.md).
Ordinary abc and E1.43 are not used to supply a numerical constant.

### E3.23 Independent finite isogeny enumeration

**Plain statement:** Two exact implementations agree on 3,530 specified
general Frey models: 491 nonsquare, 992 square but not fourth-power, and
2,047 fourth-power upper factors. They agree on all reduced j-invariants,
minimal-discriminant magnitudes, maxima and observed component counts.
These are not 3,530 Brocard indices.

**Proof idea:** A closed-form model catalogue and a separately written
exhaustive rational-kernel queue produce the same canonical-row hash;
[the evidence note](../docs/research/E3-two-isogeny-verification.md) states the
input set, controls, summaries and reproduction commands.

### E3.24 Draft Lean quotient-discriminant identities

**Plain statement:** The four extra raw discriminants factor as in (12) and
(18). These are polynomial identities, before dyadic minimalization.

**Proof idea:** Substitute the explicit quotient coefficients into
16 gamma^2 (beta^2-4 gamma) and expand. This does not establish minimality
or component completeness.

**Lean:** `Brocard.FactorialFrey.twoIsogenyExtraDiscriminants` in
[FreyTwoIsogenyIdentities.lean](../lean/Brocard/Geometry/FreyTwoIsogenyIdentities.lean).
Draft only: the pinned toolchain and axiom audit were not available or run.

## Theorem 1: exact maximum and component closure

Define

\[
 M_0=\frac{E O^4}{16}. \tag{2}
\]

If \(b\) is a square, choose its positive integer square root \(t\), so
\(b=t^2\), and define the additional value

\[
 M_1=\begin{cases}
 \displaystyle\frac{t(t-1)^2(t+1)^8}{4},&t\text{ even},\\[6pt]
 \displaystyle\frac{t E_1^2O_1^8}{16},&t\text{ odd},
 \end{cases} \tag{3}
\]

where \(E_1,O_1\) are the even and odd members of
\(\{(t-1)/2,(t+1)/2\}\). The hypothesis (1) forces \(v_2(t)\ge3\) in
the even case, and \(t\equiv\pm1\pmod {16}\) in the odd case.

If \(b\) is a fourth power, choose its positive integer fourth root \(s\),
so \(b=s^4\), and define

\[
 M_2=\begin{cases}
 \displaystyle\frac{s(s^2+1)(s-1)^4(s+1)^{16}}2,&s\text{ even},\\[6pt]
 \displaystyle\frac{s(s^2+1)E_2^4O_2^{16}}{32},&s\text{ odd},
 \end{cases} \tag{4}
\]

where \(E_2,O_2\) are the even and odd members of
\(\{(s-1)/2,(s+1)/2\}\). Here (1) forces \(v_2(s)\ge2\) or
\(s\equiv\pm1\pmod8\), respectively.

Then

\[
\boxed{
\mathcal M_2(a)=
\begin{cases}
M_0,&b\text{ is not a square},\\
\max(M_0,M_1),&b\text{ is a square but not a fourth power},\\
\max(M_0,M_1,M_2),&b\text{ is a fourth power}.
\end{cases}} \tag{5}
\]

In the last line, evaluate \(M_1\) at \(t=s^2\). For even \(t\), \(M_1\)
strictly exceeds \(M_0\). For even \(s\), \(M_2\) strictly exceeds both
earlier values. For odd parameters an earlier value can remain the maximum,
so the maxima in (5) must be retained.

Every component curve is represented by one of the four initial models,
two additional models when \(b\) is a square, and two additional models
when \(b\) is a fourth power. This exhaustive list, rather than a claim
of pairwise distinctness of its rational isomorphism classes, is what the
maximum formula requires. The closure proof below does not need an assumed
upper bound on the length of a rational isogeny. It explicitly checks every
outgoing degree-two kernel. The model list and maximum are valid
independently of the standard T4/T6/T8 graph nomenclature. Exact graph
cardinalities in a finite computation retain their stated finite scope.

### 1.1 Local invariants and exact denominators

For a curve represented as

\[
 C_{\beta,\gamma}:y^2=x^3+\beta x^2+\gamma x,
\]

put

\[
 c_4=16(\beta^2-3\gamma),\qquad
 \Delta=16\gamma^2(\beta^2-4\gamma),\qquad
 j=c_4^3/\Delta. \tag{6}
\]

The quotient by its rational point \((0,0)\) has the representative

\[
 (\beta,\gamma)\longmapsto
 (-2\beta,\beta^2-4\gamma). \tag{7}
\]

Away from the kernel, a map is
\(x'=x+\beta+\gamma/x\),
\(y'=y(1-\gamma/x^2)\). Substitution proves (7). The other two nonzero
2-torsion points of the quotient are rational exactly when \(\gamma\) is a
rational square: the discriminant of its quadratic factor is
\(16\gamma\). Every rational subgroup of order two is generated by a
rational point of order two, so this test lists all possible continuations.

For a semistable elliptic curve over \(\mathbb Q\),

\[
 |\Delta_{\min}|=\operatorname{den}(j), \tag{8}
\]

where \(\operatorname{den}\) means the positive denominator of a reduced
rational number. Indeed a good prime has discriminant valuation zero and
integral \(j\); at a multiplicative prime the minimal \(c_4\) is a unit,
so \(v_p(j)=-v_p(\Delta_{\min})\). Isogenous elliptic curves have the
same conductor, and semistability is preserved. Thus (8) computes the
minimal discriminant of every curve in this component from any convenient
model for its \(j\)-invariant. It handles the prime two as well as the odd
primes; no unverified integral change of model is implicit.

For the local isogeny statements, see T. and V. Dokchitser, *Local invariants
of isogenous elliptic curves*, Section 1.1, Theorem 5.1(2), and
Theorem 5.4(4) and its proof (conductor invariance and multiplicative
reduction),
[primary paper](https://arxiv.org/abs/1208.5519). The initial semistable
model and conductor were proved in [E3.2](E-factorial-conductors.md).

One may use the positive-root model \(y^2=x(x-a)(x+1)\) in all the
calculations below. If \(a\) is odd, it is related to the signed model
\(E_{-b}\) by a rational translation and a quadratic twist by \(-1\).
Quadratic twisting carries rational degree-two kernels to rational
degree-two kernels and preserves \(j\). The actual component we optimize
is always that of the semistable signed model; (8), not a potentially
nonminimal raw discriminant of the positive-root model, supplies its
discriminants.

### 1.2 The four initial curves and the only possible extension

The three quotients of the positive-root model have pairs

| Kernel root | \(\beta\) of quotient | \(\gamma\) of quotient |
| --- | ---: | ---: |
| \(0\) | \(2(a-1)\) | \(b^2\) |
| \(a\) | \(-2(2a+1)\) | \(1\) |
| \(-1\) | \(2(a+2)\) | \(a^2\) |

Their extra quadratic discriminants are respectively
\(-16a\), \(16ab\), and \(16b\). The first is negative. The product of
two positive consecutive integers is not a square: coprimality would
force both to be squares, and two positive squares cannot differ by one.
Thus **only \(b\) being a square permits an additional kernel**.
This statement is stronger than the factorial observation that \(n!/4\)
is nonsquare; it holds throughout (1).

The four absolute minimal discriminants are

\[
 \frac{(EO)^2}{256},\qquad
 \frac{EO}{16},\qquad
 \frac{EO^4}{16},\qquad
 \frac{E^4O}{65536}. \tag{9}
\]

These can be obtained directly from (6)–(8). For an additional check,
the two quotient formulas absent from E3.2 have minimal integral models,
in the signed even variable \(A\),

\[
 Y^2+XY=X^3-A X^2-\frac A2X-\frac A{16},
\]

with \(c_4=16ab+1\), \(\Delta=ab/16\), and

\[
 Y^2+XY=X^3+\frac A8X^2+\frac{A^2}{256}X,
\]

with \(c_4=A^2/16+A+1\),
\(\Delta=A^4(A+1)/65536\). All their \(c_4\)'s are units at the
primes dividing \(ab\), including two, and no other prime divides the
displayed discriminant. These models are therefore minimal and semistable.

The third value in (9), \(M_0\), is the largest. Its ratio to the fourth is
\(4096(O/E)^3>1\), since \(O/E\ge31/32\). Its ratio to the first is
\(16O^2/E>1\), and its ratio to the second is \(O^3>1\).

If \(b\) is nonsquare, each quotient has just its dual rational kernel,
which returns to the initial curve. This proves closure and (5) in the
first case. It proves that E3.2 already achieves the optimum throughout
that case.

### 1.3 Square upper factor: the two additional quotients

Write \(b=t^2\) with \(t>0\). The one initial quotient that has full rational
2-torsion can be represented by

\[
 Q_t:y^2=x\bigl(x+(t-1)^2\bigr)\bigl(x+(t+1)^2\bigr). \tag{10}
\]

Its kernel at zero is dual to the preceding edge. Translating its two
other roots to zero and using (7) gives

\[
 \begin{array}{c|cc}
 &\beta&\gamma\\\hline
 L_-&2(t^2-6t+1)&(t+1)^4\\
 L_+&2(t^2+6t+1)&(t-1)^4.
 \end{array} \tag{11}
\]

Their raw discriminants are

\[
 \Delta(L_-)=-2^{10}t(t-1)^2(t+1)^8,\qquad
 \Delta(L_+)=2^{10}t(t+1)^2(t-1)^8. \tag{12}
\]

The first has a negative quadratic discriminant, so its only rational
kernel is the dual one. The second has extra rational 2-torsion if and
only if \(t\) is a square. In detail, the translated parent coefficients
\(\gamma\) at the two roots are \(-4t(t-1)^2\) and
\(4t(t+1)^2\), respectively; apply the criterion following (7).

Here is the full dyadic cancellation in (8). At every odd prime dividing
(12), the raw \(c_4\) is a unit. If \(t\) is even, the two raw
\(c_4\)'s have valuation four. Their minimal discriminants are therefore

\[
 \frac{t(t-1)^2(t+1)^8}{4},\qquad
 \frac{t(t+1)^2(t-1)^8}{4}. \tag{13}
\]

If \(t\) is odd, put \(U=2E_1\), \(V=2O_1\); thus \(U\) is the member
of \(\{t-1,t+1\}\) divisible by 16, whereas \(v_2(V)=1\). The two
raw \(c_4\)-valuations are eight and twelve. The corresponding positive
minimal discriminants, as an unordered pair, are

\[
 \frac{tU^2V^8}{2^{14}}
   =\frac{tE_1^2O_1^8}{16},\qquad
 \frac{tU^8V^2}{2^{26}}
   =\frac{tE_1^8O_1^2}{65536}. \tag{14}
\]

For example the first raw \(c_4\) in (11) is
\(16((t+1)^4-64t(t-1)^2)\); its two displayed terms have unequal
valuations in each admissible parity class. This verifies the cancellation
and rules out a hidden equality case at two. The other formula follows
by replacing \(t\) with \(-t\).

The first value in (13) is larger. The first value in (14) is also larger:
their ratio is \(4096(V/U)^6\), and
\(V/U\ge(t-1)/(t+1)\ge14/16\). Thus \(M_1\) is exactly the largest
new value. In the even case

\[
 \frac{M_1}{M_0}
 =\frac{4(t+1)^4}{t(t-1)^2}>1. \tag{15}
\]

If \(t\) is not square, no new kernel remains, proving the second case
of (5). If it is square, only \(L_+\) can continue.

### 1.4 Fourth powers and the terminal obstruction

Write \(t=s^2\) with \(s>0\). A convenient representative for the continuing curve,
up to a quadratic twist, is

\[
 K_s:y^2=x\bigl(x-(s-1)^4\bigr)\bigl(x-(s+1)^4\bigr). \tag{16}
\]

The twist does not affect any \(j\)-invariant or kernel rationality used
here. Put

\[
 B=(s-1)^4,\quad C=(s+1)^4,\quad
 D=C-B=8s(s^2+1).
\]

The kernel at zero is dual. The other two quotients are represented by

\[
 (\beta,\gamma)=(-2(2B-C),C^2),\qquad
 (\beta,\gamma)=(-2(2C-B),B^2). \tag{17}
\]

Their raw discriminants are

\[
 -2^{11}s(s^2+1)(s-1)^4(s+1)^{16},\qquad
 2^{11}s(s^2+1)(s+1)^4(s-1)^{16}. \tag{18}
\]

The translated parent coefficients at \(B,C\) are \(-BD\) and
\(CD\). The first is negative. The second is a square precisely if

\[
 w^2=2s(s^2+1) \tag{19}
\]

has a rational solution \(w\). Since the right-hand side is an integer,
a rational \(w\) would already be integral. For \(s>1\), (19) is
impossible. One completely explicit reduction to Fermat's square-area
theorem is

\[
 X=\frac{s^2+1}{2s},\qquad
 Y=\frac{w(s^2-1)}{4s^2},\qquad Y^2=X^3-X.
\]

Here \(Y\ne0\). The rational sides
\((X^2-1)/Y,\ 2X/Y,\ (X^2+1)/Y\), after taking absolute values, would
form a right triangle of area one. Clearing denominators would give an
integer right triangle with nonzero square area, contradicting Fermat's
infinite-descent theorem. The case \(s=1\) makes the curve singular and is
already excluded by (1). A direct version of the same obstruction is
Keith Conrad, *Proofs by Descent*, Corollary 3.18: the only finite rational
points on \(Y^2=X^3+4X\) are \((0,0),(2,4),(2,-4)\). Equation (19)
would give \((X,Y)=(2s,2w)\), which is outside that list for \(s>1\).
The source supplies the descent proof,
[expository proof](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/descent.pdf).
This use of the classical theorem supplies a proof obstruction; it is not
an appeal to a finite search for solutions of (19).

Consequently every newly reached leaf is terminal. This exhausts **all**
rational degree-two chains, even when \(b\) is an eighth or higher power.

There is no cancellation at an odd prime in (18). If \(p\mid s\), then
\(B\equiv C\equiv1\) and \(D\equiv0\pmod p\), so both raw
\(c_4/16\)'s are units. If \(p\mid s-1\) or \(p\mid s+1\), one
of \(B,C\) is zero and the other is a unit; the two expressions reduce
to a nonzero square or sixteen times a nonzero square. If
\(p\mid s^2+1\), then \(D\equiv0\), \(B\equiv C\ne0\pmod p\),
so again the two expressions are units. These exhaust the odd divisors
of (18).

For completeness, at even \(s\), both raw \(c_4\)'s in (17) have
valuation four. Dividing the raw discriminants by \(2^{12}\) gives the
two values in (18) with the factor \(2^{11}\) replaced by \(1/2\).
The first is larger.

At odd \(s\), let \(U=2E_2\), \(V=2O_2\), so \(8\mid U\),
\(v_2(V)=1\). The raw \(c_4\)'s have valuations twelve and sixteen.
For example, apart from the common factor 16 their expressions are
\(B^2-14BD+D^2\) and \(C^2+14CD+D^2\). If \(v_2(B)\ge12\),
then \(v_2(D)=v_2(C)=4\), and these two expressions have valuations
eight and twelve, respectively. In the latter expression use
\((C-D)^2+16CD=B^2+16CD\) to avoid a mistaken cancellation.
Interchanging the high and low members interchanges the two results.
Equation (8) therefore gives the unordered pair

\[
 \frac{s(s^2+1)U^4V^{16}}{2^{25}}
 =\frac{s(s^2+1)E_2^4O_2^{16}}{32},\qquad
 \frac{s(s^2+1)U^{16}V^4}{2^{37}}
 =\frac{s(s^2+1)E_2^{16}O_2^4}{131072}. \tag{20}
\]

The ratio of the first to the second is \(4096(V/U)^{12}>1\): here
\(s\ge7\), and hence \(V/U\ge6/8\). Thus \(M_2\) is the largest
new value. In the even case, comparison with (13) at \(t=s^2\) gives

\[
 \frac{M_2}{M_1}
 =\frac{2(s-1)^2(s+1)^{14}}{s(s^2+1)^7}>1,
\]

because \((s+1)^2>s^2+1\) and \(2(s-1)^2\ge s\) for \(s\ge2\).
This completes the proof of (5).

## Theorem 2: optimal structural exponents

For (1), let

\[
 \alpha=\begin{cases}
 5/2,&b\text{ nonsquare},\\
 11/4,&b\text{ square but not fourth power},\\
 23/8,&b\text{ fourth power}.
 \end{cases}
\]

Then the explicit bounds

\[
\begin{array}{c|c}
\text{case}&\text{bounds for }\mathcal M_2(a)\\\hline
b\text{ nonsquare}&2^{-10}F^{5/2}<\mathcal M_2(a)<F^{5/2}\\
b\text{ square, not fourth}&2^{-21}F^{11/4}<\mathcal M_2(a)<F^{11/4}\\
b\text{ fourth power}&2^{-35}F^{23/8}<\mathcal M_2(a)<F^{23/8}
\end{array} \tag{21}
\]

hold. The lower bound in the square case remains valid when \(b\) is a
fourth power. These constants are deliberately simple; (5) is the exact
formula for numerical work.

**Proof.** In the first case,

\[
 \frac{M_0}{F^{5/2}}=\frac1{512}(O/E)^{3/2}.
\]

Since \(31/32\le O/E\le33/32\), this lies strictly between
\(2^{-10}\) and \(2^{-8}\).

In the square case \(F=4t^2(t^2-1)<4t^4\), so
\(F^{11/4}<2^6t^{11}\). Odd \(t\) is at least 15. Both possibilities
for \(U,V\) in (14) give \(U^2V^8>t^{10}/2\), since
\(2\cdot14^8>15^8\); therefore \(M_1>t^{11}/2^{15}\).
The even case in (13) has the stronger bound \(M_1>t^{11}/8\).
This proves the lower square bound. For the upper bound, \(t\ge8\), and
every new value is at most
\(t(t+1)^{10}/4\le(9/8)^{10}t^{11}/4<t^{11}<F^{11/4}\).
Here \(9^{10}<4\cdot8^{10}\). The earlier maximum is below
\(F^{5/2}<F^{11/4}\).

In the fourth-power case \(F=4s^4(s^4-1)<4s^8\), so
\(F^{23/8}<2^6s^{23}\). At odd \(s\ge7\), (20) gives
\(U^4V^{16}>s^{20}/16\), since \(16\cdot6^{16}>7^{16}\).
Thus \(M_2>s^{23}/2^{29}\). At even \(s\ge4\), (18) after
minimalization gives the stronger \(M_2>s^{23}/8\). This proves the
lower fourth-power bound.

For its upper bound, each new value is at most

\[
 \frac{s(s^2+1)(s+1)^{20}}2
\]

but a sharper elementary estimate retains the exponent-four factor:
\((s-1)^4\le s^4\), \((s+1)^{16}\le(5/4)^{16}s^{16}<36s^{16}\),
and \(s^2+1\le(17/16)s^2\). The larger raw choice has the
\((s+1)^{16}\) factor, and the other is smaller; all dyadic constants
are at most \(1/2\). Consequently each new value is below
\((153/8)s^{23}<20s^{23}\). On the other hand
\(F>3s^8\) and \(3^{23/8}>20\), the latter following already from
\(3^{11}>20^4\). Hence every new value is below \(F^{23/8}\).
Earlier values are below \(F^{11/4}\). This proves (21).

The word "optimal" here refers to the entire explicit semistable
consecutive-factor family (1). Each stratum has arbitrarily large
parameters satisfying the congruence condition, and (21) shows that its
logarithmic growth exponent is exactly the displayed \(\alpha\). For
example \(a=2^k\) with odd \(k\ge5\) supplies nonsquare \(b\), since
\(2^k+1=z^2\) would give two positive powers of two differing by two
as \(z-1,z+1\), whose only possibility has \(k=3\). For the second
stratum take \(t=2^{2r+1}\), \(r\ge1\), and for the third take
\(s=2^{r+2}\), \(r\ge0\). No assertion that infinitely many of
these values of \(F\) are factorials is made.

In particular, degree-two isogenies alone cannot improve the structural
factorial exponent past \(23/8\). They improve E3.2's \(5/2\) exponent
precisely on the square-upper-factor subclass, with a further improvement
on fourth powers. This says nothing about another arithmetic method that
excludes those subclasses altogether.

## Exact examples and the failed shortcut

The following are controls in the larger family (1), **not** Brocard
solutions.

* At \((a,b)=(63,64)\), \(A=-64\), \(t=8\), and \(F=16128\), the
  initial maximum is \(M_0=63011844\), whereas
  \(M_1=4218578658\). A claim that the E3.2 quotient is always optimal
  throughout the semistable consecutive-factor family is therefore false.
* At \((a,b)=(224,225)\), \(A=224\), \(t=15\), and \(F=201600\),
  \(M_0=35880468750\) but \(M_1=345888060\). The deepest new curve
  does **not** maximize the discriminant. This is why (5) retains maxima
  over all levels in the odd cases.

The known Brown indices \(4,5,7\) are outside the \(n\ge8\) hypothesis;
the specific semistable normalization and dyadic expressions above are
not asserted for them. The square/fourth-power continuation criteria
are general rational algebra, but those small cases require their own
minimal-model calculations.

## Consequence for the original factorial equation

If a hypothetical solution with \(n\ge8\) has square upper factor
\(b=(m+1)/2\), its rational 2-isogeny component contains a semistable
curve of conductor \(P_n\) with

\[
 |\Delta_{\min}|>(n!)^{11/4}/2^{21}.
\]

If \(b\) is a fourth power, a component curve instead satisfies

\[
 |\Delta_{\min}|>(n!)^{23/8}/2^{35}.
\]

Under an explicitly specified uniform inequality
\(|\Delta_{\min}|\le K P_n^\sigma\) for the component curves, these give
the necessary inequalities

\[
 (n!)^{11/4}<2^{21}K P_n^\sigma,
 \qquad
 (n!)^{23/8}<2^{35}K P_n^\sigma,
\]

on the corresponding subclasses. The exponent \(\sigma\), constant
\(K\), and its family of validity must all be supplied. Ordinary Szpiro
does not supply a numerical value of \(K\). The model identities and
optimization above are unconditional; a numerical factorial cutoff is
conditional on the stated quantitative inequality.

The nonsquare-upper-factor case remains exactly at the E3.2 optimum.
The main open question left by this branch is whether arithmetic beyond
the rational 2-isogeny component can force a stronger discriminant or an
extra conductor prime in that case, or exclude the square and fourth-power
subclasses without an additional numerical hypothesis.

## Coordination boundary: odd isogenies

The complementary branch
[`research/side-frey-two-isogeny-envelope`](https://github.com/glorpware/brocard-problem/tree/892c96be5198cd9b472c526a811a43d39dd46caf)
reserved the question of excluding odd-degree rational isogenies and
transferring an envelope from the degree-two component to the entire
rational isogeny class. That theorem is not registered or supplied here.
If its no-odd-isogeny conclusion is established with the stated hypotheses,
the exact maximum (5) transfers immediately to the whole class. Until that
separate result is integrated, this branch's optimization theorem concerns
the rational degree-two component exactly as stated.
