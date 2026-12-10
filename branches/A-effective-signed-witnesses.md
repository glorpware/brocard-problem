# A10.97–104 — Effective signed witnesses with one exceptional Pell fibre

Research branch: research/side-effective-signed-witness-exception.
Base: 1b9187c444631a7887f18b80a284ffe490832830, 2026-12-10.

This audits A10.92 in [the Pollack branch](A-pollack-witnesses.md) and develops its
exceptional set. No priority claim is made. The conclusions use published
unconditional theorems, not abc, GRH, or the December 2026 announcement.

**Review state:** an independent AI hostile referee passed A10.97–102 and the
replacement proof of A10.92; a second reviewer independently passed A10.100–102.
That second reviewer contributed to the analytic argument, so its analytic
source audit is not counted as independent. The reviewed mathematical text had
SHA-256 `81e787e943e205ebe3fcb497b323a865ce972937d5a8258a2ab622ca4d37beae`;
later changes here describe review status and computational scope only.
See the [verification and handoff](../docs/research/A10-effective-witness-verification.md)
for the exact reports, commands and limitations. These are AI reviews, not human
peer review or a proof-assistant build. The Lean source remains an unbuilt draft.

## Definitions

For a signed integer \(c\), \(|c|\ge2\), put
\[
 a=c-1,\quad b=c+1,\quad
 R=\prod_{\substack{q\mid ab\\q\ {\rm odd\ prime}}}q,\qquad
 S=\prod_{\substack{q\ {\rm odd\ prime}\\v_q(ab)\ {\rm odd}}}q.
\]
A positive shift \(c=u^2\pm1\), \(u\ge1\), is **special**. Negative shifts here are
never special. Let \(d=\operatorname{sf}(c^2-1)>1\) and let \(D(c)\) be the positive
fundamental discriminant of \(\mathbb Q(\sqrt d)\).

For nonsquare signed \(t\), \(\chi_t\) is the primitive quadratic character of
\(\mathbb Q(\sqrt t)\), with positive conductor \(f_t\). At a nonspecial shift set
\[
 \alpha=\chi_a,\quad\beta=\chi_b,\quad\psi=\chi_{ab},\quad
 f=8R,\quad W=f_a f_b,\quad D=D(c).
\]
These three nonprincipal characters are distinct: \(a,b\) are nonsquares, and
\(c^2-1\) lies strictly between \((|c|-1)^2\) and \(|c|^2\).
Their conductors divide \(f\). Character multiplication takes primitive associates;
it agrees with pointwise multiplication on integers coprime to \(f\).

A **raw witness** is an odd prime \(q\nmid ab\) with
\((a/q)=(b/q)=-1\). The nonzero conditions are necessary: a prime dividing a removed
square factor can disappear from a primitive conductor.

A raw witness \(q\le n\) rules out a root of
\[
 Q_{n,c}(w)=(w^2-c)^2-(n!+1)
\]
even modulo \(q\), since such a root requires \(w^2=c-1\) or \(c+1\).
Thus it rules out an actual \(n!+1=m^2,\ w^2=m+c\).
Prime passage means passage at every prime through \(n\); full passage means
passage modulo every positive integer supported on those primes.

### A10.97 All-conductor Tatuzawa input

Plain statement: for each \(\theta>0\), all nonprincipal primitive real characters
of conductor \(D\) satisfy
\[
 L(1,\chi)>\frac{\theta}{10D^\theta}
 \tag{1}
\]
with at most one exception. This is Tatuzawa's Theorem 1, with no conductor
threshold, rather than the thresholded Theorem 2 used in A10.91.

Proof idea: published input. The original printed p.164 states the theorem; its
proof on p.176 handles small conductors. The same paper's inequality (3), p.163,
gives the universal lower bound
\[
 L(1,\chi)\ge 2\log(\varphi)/\sqrt D,\qquad \varphi=(1+\sqrt5)/2.
 \tag{2}
\]
Both signs of fundamental discriminant are allowed. Our \(\psi\) has positive
discriminant, so a possible negative-discriminant exception causes no exception
here. Define \(\mathcal E_\theta\) as the actual positive fundamental discriminants
violating (1). Its cardinality is at most one; it need not be nonempty or
effectively identifiable.

Source: T. Tatuzawa, *On a Theorem of Siegel*, Japanese Journal of Mathematics 21
(1951), 163–178, [original PDF](https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en),
Theorem 1, p.164; proof p.176; equation (3), p.163.
DOI: https://doi.org/10.4099/jjm1924.21.0_163.
The issue is dated 1951; the journal page records publication on 20 March 1952.

### A10.98 Effective no-witness residue bound

Plain statement: fix rational \(0<\varepsilon<1/3\), and set
\[
 \kappa=\varepsilon^2/80,\qquad Y(c)=W^{1/4}(8f)^\varepsilon.
\]
There is an effectively computable \(A_\varepsilon\ge1\), independent of \(c\),
such that for every real \(y\ge Y(c)\), absence of a raw witness \(q\le y\) implies
\[
 0<L(1,\psi)\le A_\varepsilon\tau(f)y^{-\kappa}.
 \tag{3}
\]
This intermediate bound has no exceptional character and uses no ineffective
\(L\)-value lower bound.

Proof idea: retain the absolute character-sum error in Pollack's proof and bound
the special quadratic Euler quotient directly.

**Conductor budget.** Since \(\gcd(a,b)\mid2\), the odd conductor parts have
disjoint support and product \(S\). The dyadic parts are at most 8, whence
\[
 D\le W\le64S\le64R=8f.
 \tag{4}
\]
The detector \(\xi=1+\psi-\alpha-\beta\) has length four, principal coefficient
one, positive weight \(D\), and negative weight \(W\).
The ambient group may contain all primitive associates of quadratic characters
modulo \(f\). Its exponent is two; every additional character has coefficient zero,
so its cardinality does not enter the constants.

Now \(y\ge W^{1/4+\varepsilon}\). In Pollack's Lemma 3.2 use
\(\eta=\varepsilon\), exponent two, and length bound four. Put
\(r=\lceil1/\varepsilon\rceil\) and \(\sigma=1-1/(r+1)\ge2/3\).
The stronger conductor budget avoids replacing \(\eta\) by \(\varepsilon/4\).

**Absolute residue error.** Put \(P_\chi(s)=\sum_{m\le y}\chi(m)m^{-s}\) and
\[
 G(s)=\frac{\zeta(s)L(s,\psi)}{L(s,\alpha)L(s,\beta)}
     =\sum_{m\ge1}g(m)m^{-s}.
\]
The formal coefficient identity and smoothed Perron formula, with smoothing
order six, equate the integrals for \(\zeta(s)P_\psi(s)\) and
\((\sum_{m\le y}g(m)m^{-s})P_\alpha(s)P_\beta(s)\).
Only coefficients through \(\lfloor y\rfloor\) are involved.

Shift the contours to \(\Re s=\sigma\). The first residue is \(yP_\psi(1)\).
The additive estimate in the proof of Pollack's Lemma 3.4, *before* it invokes
Proposition 3.3, gives
\[
 P_\psi(1)=L(1,\psi)+O_{\varepsilon,\mathrm{eff}}(y^{-\varepsilon^2}).
 \tag{5}
\]
It follows from effective Burgess estimates and partial summation, since
\(y\ge D^{1/4+\varepsilon}\). No division by \(L(1,\psi)\) is needed.
Lemma 3.2 bounds the remaining first contour by
\(O_{\varepsilon,\mathrm{eff}}(y^{1-\kappa})\).
The negative-side factors are finite Dirichlet polynomials; zeros of their
\(L\)-functions do not enter the contour argument.

**Auxiliary coefficients.** At \(q\nmid f\), with \(t=q^{-s}\), the local factor is
\[
 \frac{(1-\alpha(q)t)(1-\beta(q)t)}
      {(1-t)(1-\alpha(q)\beta(q)t)}.
 \tag{6}
\]
It is identically 1 for the three sign pairs other than \((-1,-1)\).
Under the no-witness assumption every \(m\le y\) with \(g(m)\ne0\) is therefore
supported on primes dividing \(f\). This strengthens the powerful-support
statement needed in Pollack's general proof.

At any prime, including primes dividing \(f\), comparison of absolute
coefficients with \((1+t)^2/(1-t)^2\) gives \(|g(q^k)|\le4k\) for \(k\ge1\). Hence
\[
 \sum_{m\le y}|g(m)|m^{-\sigma}
 \le\prod_{q\mid f}\left(\frac{1+q^{-\sigma}}{1-q^{-\sigma}}\right)^2
 \le25^6\tau(f).
 \tag{7}
\]
The six primes \(2,3,5,7,11,13\) each contribute less than 25, using
\(2^{-2/3}<2/3\). For \(q\ge17\), \(q^{-\sigma}<1/6\), since \(17^2>6^3\),
so the factor is below \(49/25<2\). Finally \(2^{\omega(f)}\le\tau(f)\).
Applying Lemma 3.2 to \(\alpha+\beta\), followed by (7), bounds the other contour
by \(O_{\varepsilon,\mathrm{eff}}(\tau(f)y^{1-\kappa})\).
Combine the two estimates and (5), then divide by \(y\), to obtain (3).

The Burgess and contour constants are effective but are not numerically evaluated.
No lower bound for \(L(1,\alpha)\) or \(L(1,\beta)\) has been used.

Source: P. Pollack, *Prime splitting in abelian number fields and linear
combinations of Dirichlet characters*, Int. J. Number Theory 10 (2014), 885–903,
[author PDF](https://www.pollack-math.net/generalsplit6.pdf),
Theorem 1.4, Proposition 3.1, Lemmas 3.2, 3.4–3.5, Section 4.
The source's relative-error and general coefficient estimates are replaced as
shown; the effective Burgess input and contour argument are retained.

### A10.99 Effective witnesses outside one discriminant

Plain statement: for each rational \(0<\varepsilon<1/3\), put
\(\theta=\varepsilon^2/640=\kappa/8\).
There is an effectively computable integer \(C_\varepsilon\ge1\), independent of
the possible exceptional discriminant, such that every nonspecial signed \(c\)
with \(D(c)\notin\mathcal E_\theta\) has a raw witness
\[
 q\le C_\varepsilon S(c)^{1/4}R(c)^\varepsilon.
 \tag{8}
\]
This is an unconditional deduction from published theorems. Its constant and
numerical onset have not been evaluated.

Proof idea: use Tatuzawa only at the final comparison, with an explicit divisor
budget and a terminating finite procedure for bounded conductors.

If no witness occurs through \(y=Y(c)\), equations (1), (3), and \(D\le W\le y^4\)
give
\[
 \frac{\theta}{10}y^{-\kappa/2}
 <L(1,\psi)\le A_\varepsilon\tau(f)y^{-\kappa}.
 \tag{9}
\]
For \(f=8R\), \(R\) odd squarefree, and any \(\delta>0\), the explicit bound
\[
 \tau(f)\le B_\delta f^\delta,\qquad
 B_\delta=4\,2^{\lceil2^{1/\delta}\rceil}
 \tag{10}
\]
holds. Indeed \(\tau(f)/f^\delta=(4/8^\delta)\prod_{q\mid R}2/q^\delta\).
Only primes below \(2^{1/\delta}\) contribute factors above one; replace each by
2 and their number by \(\lceil2^{1/\delta}\rceil\).

Take \(\delta=\varepsilon\kappa/4=\varepsilon^3/320\).
As \(y\ge f^\varepsilon\), the right side of (10) is at most
\(B_\delta y^{\kappa/4}\). Equation (9) forces
\[
 y<Y_0(\varepsilon)=
 \left(\frac{10A_\varepsilon B_\delta}{\theta}\right)^{4/\kappa}.
 \tag{11}
\]
This is a computable-constant ledger, not a printed numerical cutoff:
\(A_\varepsilon\) still requires instantiation from the effective analytic bounds.

For \(Y(c)\ge Y_0\), a witness is at most \(Y(c)\).
Otherwise \(f<Y_0^{1/\varepsilon}\).
There are finitely many pairs of independent primitive quadratic characters with
conductors dividing an integer in that bounded range. Enumerate each pair and
search primes coprime to that integer until both values are -1. Independence
makes the sign map onto \(\{\pm1\}^2\), and Dirichlet's theorem proves termination.
Let \(Q_\varepsilon\) be the finite maximum of these first witnesses.
This search includes possible exceptional characters at these small conductors;
it needs no oracle identifying the exceptional set.

Finally
\[
 Y(c)\le64^{1/4+\varepsilon}S^{1/4}R^\varepsilon
 <12S^{1/4}R^\varepsilon.
\]
Choose \(C_\varepsilon=\max(12,Q_\varepsilon)\), with computable integer upper
rounding for the finite bound. This proves (8) and completes the mathematical
effectivity audit proposed in A10.92. It neither computes \(Q_\varepsilon\) nor
makes the resulting finite procedure practical.

### A10.100 Exact Pell fibres and the prime parameter

Plain statement: fix \(D\) and its squarefree \(d>1\). Let
\(\epsilon_d=x_1+y_1\sqrt d>1\) be the fundamental *integer-coordinate norm-one*
unit of \(\mathbb Z[\sqrt d]\), and write \(x_k+y_k\sqrt d=\epsilon_d^k\).
For \(X\ge2\), put
\[
 K_d(X)=\left\lfloor\operatorname{arcosh}X/\log\epsilon_d\right\rfloor.
\]
The offsets \(2\le|c|\le X\) with \(D(c)=D\) are exactly
\(c=\pm x_k,\ 1\le k\le K_d(X)\), hence number \(2K_d(X)\).
After removing positive specials their number is
\[
 N_d(X)=
 \begin{cases}
 K_d,&d=2,\\
 K_d+\lfloor K_d/2\rfloor,
   &d>2,\ x_1-1\text{ or }x_1+1\text{ square},\\
 2K_d,&\text{otherwise}.
 \end{cases}
 \tag{12}
\]
Its exact maximum over all squarefree \(d>1\) is
\[
 \max\{K_3(X)+\lfloor K_3(X)/2\rfloor,\ 2K_{15}(X)\}.
 \tag{13}
\]
The map \(p\mapsto D(-p-1)=4\operatorname{sf}(p(p+2))\) is injective on odd
primes, and such a prime gives the first unit of its fibre.
If additionally \(p+2\) is squarefree, then
\[
 d=p(p+2),\quad D=4p(p+2),\quad
 \epsilon_d=p+1+\sqrt{p(p+2)},
 \tag{14}
\]
and every signed offset of that fibre is nonspecial.

Proof idea: use integer Pell units and parity of their exponents, then use
divisibility in both prime parameters.

The discriminant condition is \(c^2-dv^2=1,\ v>0\).
Positive integer-coordinate norm-one units are powers of the least such unit:
dividing a purported other unit by the largest power below it would otherwise
produce an integer-coordinate unit strictly between 1 and the least unit.
Since \(x_k=\cosh(k\log\epsilon_d)\), the count follows.

For even indices
\[
 x_{2j}-1=2d y_j^2,\qquad x_{2j}+1=2x_j^2.
 \tag{15}
\]
The former is square exactly when \(d=2\); the latter never is.
For odd indices use \(U_{-1}=0,U_0=1,\ U_{j+1}(x)=2xU_j(x)-U_{j-1}(x)\):
\[
 \begin{split}
 x_{2j+1}-1&=(x_1-1)(U_j(x_1)+U_{j-1}(x_1))^2,\\
 x_{2j+1}+1&=(x_1+1)(U_j(x_1)-U_{j-1}(x_1))^2.
 \end{split}
 \tag{16}
\]
Expansion of unit powers proves these identities; the multipliers are positive.
Thus odd-index positive offsets are special precisely when \(x_1\) is special.
For \(d=2\), \(x_1=3\), so all positive offsets are special. Negative offsets
are never special. This proves (12).

The smallest possible \(x_1=2\) forces \(d=3,y_1=1\).
The value \(x_1=3\) forces \(d=2,y_1=2\), whose count is bounded by the \(d=3\)
count. All others have \(x_1\ge4\), so
\(\epsilon_d\ge4+\sqrt{15}\) and \(N_d(X)\le2K_{15}(X)\).
The field \(d=15\), fundamental \(x_1=4\), attains that count because 3 and 5
are not squares; \(d=3\) attains the other term. This proves (13).

If distinct odd primes \(p<r\) had the same squarefree kernel, both would divide
that kernel. Then \(r\mid p(p+2)\), hence \(r\mid p+2\).
Since \(0<p+2<2r\), this forces \(r=p+2\).
In the other direction \(p\mid r(r+2)\), so \(p\mid r+2=p+4\), impossible for
odd \(p\). The kernel is 3 modulo 4, since removing an odd square preserves the
residue of \(p(p+2)\), giving the discriminant formula.

If \(x_k-1=p\) with \(k>1\), (15) is even and composite for even \(k\);
for odd \(k\ge3\), the first multiplier in (16) is at least \(2x_1+1>1\),
giving a nontrivial square factor. Thus the prime parameter is fundamental.
Under squarefreeness of \(p+2\), the coefficient in (14) is one.
Neither \(p\) nor \(p+2\) is square, so (12) gives the last assertion.

General-offset injectivity is false: the fibre \(d=3\) contains
\(c=2,7,26,97,362,\ldots\) and all their negatives.
One exceptional discriminant cannot be replaced by one exceptional offset.

### A10.101 Lower size of an actual exceptional fibre

Plain statement: for \(0<\theta<1/2\), any \(D\in\mathcal E_\theta\) satisfies
\[
 D^{1/2-\theta}>9/\theta,\qquad
 \sqrt D>9/\theta,\qquad \epsilon_d>\sqrt D.
 \tag{17}
\]
Its total signed-offset count through \(X\) is therefore at most
\[
 2\left\lfloor\operatorname{arcosh}X/\log(9/\theta)\right\rfloor.
 \tag{18}
\]
The sharper strict rounding is
\(2\max(0,\lceil\operatorname{arcosh}X/\log(9/\theta)\rceil-1)\).
At \(\varepsilon=1/8\),
\[
 \kappa=1/5120,\quad\theta=1/40960,\quad\delta=1/163840,\quad
 9/\theta=368640,\quad D>135895449600.
 \tag{19}
\]
Every offset in such an actual weak exceptional fibre has \(|c|\ge184321\).
These lower bounds are explicit; the upper threshold of A10.99 is unevaluated.

Proof idea: compare the universal class-number bound (2) with failure of (1).
Since \(\varphi>8/5\) and \(\log(8/5)>2(8/5-1)/(8/5+1)=6/13\),
one has \(2\log\varphi>12/13>9/10\). Thus
\[
 (9/10)D^{-1/2}<L(1,\chi_D)\le(\theta/10)D^{-\theta}.
\]
This proves the first two inequalities in (17).
As \(D=d\) or \(4d\) and \(y_1\ge1\),
\(\epsilon_d=\sqrt{1+dy_1^2}+y_1\sqrt d>2\sqrt d\ge\sqrt D\).
Use the exact Pell count. Also \(|c|\ge\sqrt{d+1}>\sqrt D/2\),
giving the integral bound in (19).
The definition of \(\mathcal E_\theta\) uses the weak \(1/10\) inequality;
these constants are not asserted for every violator of the stronger \(0.655\)
inequality.

### A10.102 Effective signed windows and the remaining prime

Plain statement: for each rational \(0<\lambda<2\), an effectively computable
\(N_\lambda\) and at most one positive fundamental discriminant have the following
property, uniformly for every \(n\ge N_\lambda\):
every nonspecial \(2\le|c|\le n^{2-\lambda}\) passing primes through \(n\) lies
in that exceptional Pell fibre. All specials in the window pass every supported
modulus. The nonspecial survivor count is at most (12), hence at most (18), with
\[
 \varepsilon=\lambda/16,\qquad\theta=\lambda^2/163840.
 \tag{20}
\]
The exceptional set may depend on \(\lambda\), but not on \(n\).
If the window radius \(n^{2-\lambda}\) is below 2, the window is empty;
otherwise the counting formulas apply at that radius.

For actual configurations \(n!+1=m^2,\ m=w^2+s,\ n\ge32,\ 2\le s<n\),
there is an effectively computable \(N_*\) beyond which all possible
configurations use at most one odd prime parameter \(p\), with \(s=p+1\).
If this parameter exists, its indices satisfy
\[
 p+2\le n\le2p-1.
 \tag{21}
\]
This does not bound the unknown prime or assert one exceptional Brocard index.

Proof idea: compare the effective witness estimate with \(n\); use A10.2 for
special-shift lifting and A10.15 plus prime injectivity for the last assertion.

Let \(C=C_{\lambda/16}\). Since \(S,R<|c|^2\), a nonexceptional nonspecial has
\[
 q\le C|c|^{1/2+2\varepsilon}
 \le C n^{1-\rho},\qquad \rho=\lambda/4+\lambda^2/8>0.
\]
If \(n\ge(2C)^{1/\rho}\), then \(q\le n/2\) and prime passage fails.
For a special \(c=u^2\pm1\), one has
\(u^2\le2n^{2-\lambda}\), so \(n^\lambda\ge288\) implies \(12u\le n\).
The already formalized A10.2 supplies roots at every supported prime power;
CRT combines each finite list. Take a computable integer upper bound for
\[
 \max\{8,(2C)^{1/\rho},288^{1/\lambda}\}.
 \tag{22}
\]
Necessity was proved directly here, without using an unreviewed classification.
The usual existence statement for arbitrary real \(\lambda\) follows by taking
a smaller positive rational parameter.

For the actual close window, formalized A10.15 gives
\(s=p+1,\ p>n/2,\ p\equiv5,7\pmod8\).
At \(\varepsilon=1/8\), (8) gives, for \(c=-p-1\),
\[
 q\le C[p(p+2)]^{3/8}\le2C p^{3/4}.
\]
Set \(P=1+\lceil(2C)^4\rceil\), \(N_*=\max(32,2P)\).
For \(n\ge N_*\), \(p>n/2\ge P\), and a nonexceptional \(p\) has \(q<p\le n\),
a contradiction. A10.100 allows at most one prime in the remaining fibre.
The inequalities \(p+1<n\) and \(p>n/2\) give (21).
The squarefree-companion result A10.95, when used, adds (14);
it is not needed for the at-most-one-prime conclusion.

**Scope.** No numerical value of \(C_\varepsilon,N_\lambda,N_*\) has been
evaluated. The exception might be absent, but this proof cannot prove that.
Removing it or excluding its prime parameter is separate work.
A single parameter may yield several indices.
These restrictions on square offsets do not classify all Brocard solutions or
improve the global upper bound on every Brocard index.

### A10.103 Exact elementary audit

Plain statement: the accompanying standard-library checker compares distinct
exact methods for 9,591 odd primes through 100000; all 60 squarefree
\(d\le100\) with \(2\le c\le10000\), giving 93 positive Pell pairs;
1,214 eligible nonsquarefree companions through \(p=100000\); and all
19,998 signed offsets with \(2\le|c|\le10000\) for the conductor budgets.
It tests the nonspecial-fibre maximum at each integer radius through 10000
on that finite discriminant grid, retains false primitive-witness controls,
and checks the displayed rational exponent budgets exactly.
A separately written coordinate-enumeration diagnostic, using neither the
unit recurrence to construct its rows nor imports from the main checker,
confirms the nonspecial count and universal maximum at every integer radius
from 2 through 100000, across all 99,746 nonempty fibres that occur there.
This finite audit does not evaluate an analytic constant or enumerate Brocard roots.

Proof idea: SPF versus full-product trial division; unit recurrence versus exhaustive
integer-square tests; and local nonsquare tests versus direct polynomial root lifting.
The verification note records commands, output hashes and scope.

A necessary control is \(c=-8,q=3\): primitive discriminants \(-4,-7\) give
two values -1 at 3, while the original radicands \(-9,-7\) have symbols \(0,-1\).
Their primitive joint conductor 28 misses 3; \(f=168\) excludes it.
A positive control is \(c=19,q=3\), with radicands 18 and 20.
These demonstrate why replacing \(f\) by only the primitive conductors fails.

### A10.104 Euler numerator identity (Lean draft)

Plain statement: in every commutative ring,
\[
 (1-at)(1-bt)=(1-t)(1-abt)+(1-a)(1-b)t.
 \tag{23}
\]
Thus the numerator-minus-denominator polynomial in (6) is the detector times \(t\).
The analytic application also requires unramified primitive multiplication and
a nonzero denominator.

Proof idea: polynomial expansion.

Lean: lean/Brocard/Arithmetic/SignedWitnessEuler.lean,
declaration Brocard.SignedWitness.euler_numerator_identity.
Lean 4.24.0 and pinned Mathlib are unavailable here. The source is draft;
no build, axiom audit, or formalized status is claimed.

## Source and environment record

Both primary PDFs were downloaded and read. SHA-256:

- Pollack, 15-page author preprint:
  3f42d14d1a994c5089772d9d2d638dc4e6415ae71b9a75581a3f3c6f7c16c305.
- Tatuzawa, 16-page original:
  aa1a28543b33ee6d62962c04f11ede8e5b1142d536cf33becd3494bc13d3a433.

Pollack's statement alone does not establish effectivity. Its Proposition 3.3
lower bound uses Siegel. The source uses that bound for a relative-error conversion
and for the final comparison. The single-residue argument here avoids the former
and replaces only the latter with Tatuzawa. Additional ambient characters never
enter an \(L\)-value product.

The PDFs are research inputs, not copied into the repository. The source, exact
checker, output, and review record are deliverables. The checkout was reconstructed
from exact Git trees and commits; materialized blobs were hash-checked.
Available Python 3.12 runs the tooling; the pinned Python >=3.14 environment and
Lean toolchain are absent. Full-project and Lean validation are not claimed.
