# Hostile referee report: J8.3, J8.5 and J8.6

**Date:** 2026-12-09.

**Reviewer:** research-map AI subagent.

**Verdict:** **PASSED** for the mathematical statements and written proofs in
the checked scope. Two presentation corrections were reported to the integrating
agent; neither changes a theorem or its proof.

## Scope and independence

The reviewed documents are
[the consolidated J8 branch](../../branches/J-gcd-gap-frontier.md) and
[the detailed rounding and radical proof](gcd-gap-rounding-proof.md).
The review concentrates on the uniform lattice construction J8.3, the finite
defect identity and limiting radical profiles J8.5, and the minimum under an
exact radical constraint J8.6. It also checks the finite extra-gcd estimate in
the detailed note.

The reviewer did not author these consolidated documents. This reviewer
previously contributed the separate exact-gcd construction J8.4 and a preliminary
observation about radical losses. J8.4 is deliberately **excluded** from this
report and is being checked by other agents. The present report independently
rederives the displayed identities and optimization proof from their definitions.

The report assesses written mathematics under ordinary integer abc. It does not
certify the Lean sources or build, an effective abc constant, the registry,
generated files, or the complete computational dataset. The finite checks below
are supplementary checks of algebra, not evidence for an asymptotic limit.

## 1. J8.3: strict bracketing and uniformity

**Passed.** For every fixed integer \(k\ge2\), \(n\ge2\), and
\(0\le\gamma\le1\), the exponents of

\[
h=\prod_{p\le n}p^{\lfloor\gamma v_p(n!)/k\rfloor}
\]

give \(h^k\mid n!\). If \(Y=n!/h^k\) were a \(k\)-th power, then \(n!\)
would be a \(k\)-th power, contrary to the prime of factorial valuation one.
Thus with \(y=Y^{1/k}\) and \(t=\lfloor y\rfloor\), both inequalities
\(t^k<Y<(t+1)^k\) are strict. A prime in \((n/2,n]\), handling \(n=2,3\)
directly if necessary, has exponent one in \(Y\). Hence \(Y>n/2\), independently
of \(\gamma\), and \(t\ge1\).

The ratios \(t/y\) and \((t+1)/y\) differ from one by at most \(1/y\), which
is at most \((2/n)^{1/k}\). For **fixed** \(k\), this proves unconditional
uniform convergence \(m_\pm^k/n!\to1\) over all \(\gamma\in[0,1]\).
The proof does not extend this estimate to arbitrary growing \(k\), and the
statements explicitly exclude that interpretation.

The finite bounds follow from the difference-of-powers factorization:

\[
0<D_-\le khF^{1-1/k},\qquad
0<D_+\le k2^{k-1}hF^{1-1/k}.
\]

The upper-side constant uses \(t+1\le y+1\le2y\). The valuation floor error
is bounded by \(k\log R_n\), uniformly in \(\gamma\).

For the conditional logarithmic conclusion, write
\(\alpha=k\log h/\log F\), \(\beta=\log g/\log F\). The uniform lower
bound J8.2 and the preceding upper bounds give, with \(c_k=k2^{k-1}\),

\[
0\le\beta-\alpha\le k\eta+\frac{k\log c_k}{\log F}.
\]

For every fixed \(\eta>0\) this holds eventually uniformly in \(\gamma\).
The floor error makes \(\alpha-\gamma\to0\) uniformly. Taking \(n\to\infty\)
first and then \(\eta\downarrow0\) proves the two asserted uniform errors.
This quantifier order permits an arbitrary sequence \(\gamma_n\), even one
without a limit.

**Actual gcd check.** The assertion \(g=h^k\) would be false for this construction:
at \(n=4,k=2,\gamma=1\), one has \(h=2\), \(m_-=4\), \(m_+=6\), and
the actual gcds are \(8\) and \(12\), not \(4\). The documents correctly
retain the actual gcd and claim only its conditional logarithmic limit.

**Extra-gcd bound.** With \(S=h^k\), \(T=F/S\), \(G=g/S\),
\(A=K^aR_n\), combining the finite lower bound with the rounded upper bound
does give

\[
G^{1-a+1/k}\le c_k A T^{1-a}.
\]

The power of \(T\), the positive exponent on \(G\), and the consequent
finite bound in the detailed note are correct. Its use of an unspecified abc
constant is stated explicitly.

## 2. J8.5: finite defect formula and prime multiplicities

**Passed.** Put \(Q_m=r_n(m)\), \(Q_D=r_n(D)\). Since \(g\mid F\), all
prime factors of \(g\) are at most \(n\). Therefore

\[
\ell_n(m)^k\mid X/g,\qquad \ell_n(D)\mid D/g,
\]

which proves that both displayed losses are nonnegative. The normalized abc
triple has radical at most \(R_nQ_mQ_D\), giving

\[
\log(Q_mQ_D)\ge a\log(H/g)-a\log K-\log R_n.
\]

Subtracting this lower bound from the sum of the two capacities gives exactly

\[
\log D+\frac{\log X}{k}
-(1+1/k-a)\log g-a\log H+a\log K+\log R_n.
\]

There is no missing gcd factor or incorrect sign in this identity. Under
\(X/F\to1\), both \(\log X/\log F\) and \(\log H/\log F\) tend to one.
For each fixed \(a<1\), the normalized upper bound tends to

\[
\delta+1/k-(1+1/k-a)\gamma-a.
\]

Letting \(a\uparrow1\) **after** the sequence limit gives the asserted
\(\sigma\). No uniform control of the abc constants as \(a\uparrow1\) is used.

For primes occurring once, the exact inequality is
\(r_n(z)^2\le\ell_n(z)s_n(z)\). If \(C\) is either corresponding capacity,
then \(\ell_n(z)\le C\), so

\[
0\le\log(C/s_n(z))\le2\log(C/r_n(z)).
\]

This proves the factor \(2\sigma\), term by term. Using \(m\) in place of
the large-prime capacity \((X/g)^{1/k}\) here would lose the desired exponent;
the proof uses the correct capacity.

At \(\sigma=0\), the two nonnegative losses both tend to zero after division
by \(\log F\). Each radical attains its own capacity exponent. Squeezing
\(\ell_n\) between its radical and its capacity gives the full multiplicity
profiles, and subtraction from the total logarithmic sizes gives the claimed
small-prime contributions.

The full radical differs from \(r_n\) by a factor at most \(R_n\), whose
normalized logarithm tends to zero. Division by \(\log D/\log F\) is valid:
on the boundary that denominator tends to at least \(1-1/k>0\). This verifies
both ratios in equation (11), including \(\gamma=1\). The text correctly
distinguishes a zero logarithmic exponent from a bounded radical or the absence
of large prime factors.

## 3. J8.6: exact radical constraint, minima and endpoints

**Passed.** Let \(b=a-1/k\), choosing \(a\) so that \(0<b<1\), and
\(A=K^aR_n\). The radical gap bound gives

\[
H^b\le A g^b r_n(D).
\]

The relation \(g\,r_n(D)\mid D\) is valid because these two divisors of \(D\)
are coprime: the first is supported at primes at most \(n\), and the second
above \(n\). Thus

\[
F^b\le H^b\le A D^b\operatorname{rad}(D)^{1-b}.
\]

If \(\operatorname{rad}(D)\le D^\rho\), this gives the stated finite lower
bound with positive denominator \(b+(1-b)\rho\). Crucially, this argument
works for every admissible \(m\), regardless of gap size, and does not assume
that a minimizing sequence is near \(F\). Letting \(n\to\infty\) for each
fixed \(a\), and then \(a\uparrow1\), yields the lower exponent
\((k-1)/(k-1+\rho)\).

For existence and the upper bound, fix \(0<\rho'<\rho\) and use the boundary
construction with

\[
\gamma'=\frac{(k-1)(1-\rho')}{k-1+\rho'}.
\]

Direct substitution gives both

\[
1-1/k+\gamma'/k=\frac{k-1}{k-1+\rho'},\qquad
\frac{(k-1)(1-\gamma')}{k-1+\gamma'}=\rho'.
\]

The gap tends to infinity by its positive logarithmic exponent. Its radical
ratio tends to \(\rho'\), so the **actual finite inequality**
\(\operatorname{rad}(D)<D^\rho\) holds eventually, on each side. The strictly
smaller \(\rho'\) is essential; convergence to \(\rho\) alone would not
guarantee eventual admissibility at the exact boundary.

This also proves that both admissible sets are nonempty for all sufficiently
large indices. Any nonempty subset of positive integers has a minimum, so the
positive-side unbounded search domain presents no existence issue. The
negative-side domain is finite and the constructed point is positive.
Taking the limsup of the minimum and then \(\rho'\uparrow\rho\) proves the
matching upper exponent. The argument correctly includes \(\rho=1\).

At \(\rho=0\), the exact constraint is \(\operatorname{rad}(D)\le1\), hence
\(D=1\). J8.2 with any \(\eta<1-1/k\) excludes this eventually. This is
different from constructing gaps with radical ratio tending to zero. The
excluded endpoint is therefore necessary.

The comparison with powerful shifts is also correct. For example
\(D=48=2^4\cdot3\) satisfies \(\operatorname{rad}(D)^2=36\le48\) but is
not powerful because 3 occurs once. Thus the square-case exponent \(2/3\)
under a radical constraint does not contradict J7.2's exponent one for
powerful shifts.

## 4. Supplementary finite checks

A separate short Python check, not using either of the project's computation
implementations, used trial factorization, bisection for integer roots, and
integer inequalities obtained by raising the real bounds to the \(k\)-th power.

- All 5,508 signed rounded points for \(2\le n\le35\), \(2\le k\le10\),
  and \(\gamma\in\{0,1/8,\ldots,1\}\) passed strict bracketing, factorial
  divisibility, \(2Y>n\), actual-gcd divisibility by \(h^k\), and the finite
  upper gap bounds.
- For 420 triples with \(2\le n\le8\), \(2\le k\le4\), and
  \(1\le m\le20\), direct factorization checked the prime capacities,
  \(r_n(z)^2\le\ell_n(z)s_n(z)\), and \(g\,r_n(D)\mid D\).
- Exact rational arithmetic checked the radical-budget inversion identities
  for \(2\le k\le10\) and all \(\rho=u/v\) with \(1\le u\le v\le9\).

These finite checks supplement the proof inspection; they do not establish any
claim about all indices, abc, or the convergence rate.

## 5. Presentation corrections reported

1. The initial J8.3 display contained an accidental `,+` after
   `\lfloor Y^{1/k}\rfloor`. Remove the stray `+`.
2. In the opening paragraph, call the line the **asymptotic** lower boundary.
   The logarithmic variables are first introduced for a finite index, and the
   exact finite inequality has error terms. For instance the known pair
   \(n=4,m=5,k=2\) has finite \(\gamma=\delta=0\), below the asymptotic line.
   The numbered theorem statements themselves make the limiting interpretation
   correctly.

No change to a mathematical statement, endpoint, hypothesis or proof was
required by this review. No claim is made here about a complete classification
of Brocard solutions or a numerical abc cutoff.

## 6. Addendum: unconditional existence and upper exponent in J8.6

**Verdict: ACCEPTED.** The revised J8.6 correctly removes abc from eventual
nonemptiness and the matching upper exponent. This addendum checks the new
deduction from J8.4, whose construction is independently reviewed elsewhere;
it does not replace that separate review.

For any positive gap, \(D=g(D/g)\) and every prime factor of \(g\) is at most
\(n\). Consequently

\[
\operatorname{rad}(D)
\le\operatorname{rad}(g)\operatorname{rad}(D/g)
\le R_n(D/g).
\]

Fix \(0<\rho'<\rho\) and apply the unconditional exact-gcd construction at

\[
\gamma=\frac{(k-1)(1-\rho')}{k-1+\rho'},\qquad
\delta=\frac{k-1}{k-1+\rho'}.
\]

Its gap and gcd logarithms tend to \(\delta>0\) and \(\gamma\), respectively.
Since \(\log R_n/\log F\to0\), the finite radical inequality gives

\[
\limsup\frac{\log\operatorname{rad}(D)}{\log D}
\le\frac{\delta-\gamma}{\delta}=\rho'.
\]

This upper limit alone, together with \(\rho'<\rho\), suffices for eventual
\(\operatorname{rad}(D)<D^\rho\). Equality of the radical ratio with
\(\rho'\), and hence the conditional rigidity result J8.5, are unnecessary.
The positive and negative J8.4 constructions both exist at every sufficiently
large index, so nonemptiness on both sides is unconditional. Their gap exponent
bounds the corresponding minimum from above; taking \(\rho'\uparrow\rho\)
gives the unconditional upper limit \((k-1)/(k-1+\rho)\). The universal
matching lower bound retains its abc hypothesis.

All limit operations keep \(k,\rho,\rho'\) fixed until the indicated final
limit in \(\rho'\). The argument includes \(\rho=1\) and makes no extension
to \(\rho=0\), where no positive choice \(\rho'<\rho\) exists. No additional
tests were needed for this exact implication.
