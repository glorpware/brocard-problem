# Independent hostile review: effective signed witnesses

Reviewer: independent subagent /root/prepare_checkout (GPT-6 Astra Pro).
Date: 2026-12-10.
Role: read-only mathematical referee. I prepared the checkout earlier but did not
develop the mathematical argument or the exact-check programs.

## Verdict and exact scope

**Passed** for the written mathematical statements A10.97–A10.102.
**Passed** for the finite-computation statement A10.103 within its stated ranges,
after inspecting the two-method code and independently replaying it.
**Passed as an elementary mathematical identity** for A10.104; the Lean source
remains unbuilt and this is not a Lean verification.
**Passed** for the substantive effectivity implication proposed in A10.92, as
now established by the complete argument A10.98–A10.99.
**Passed** for the separate universal squarefree-companion statement A10.95.

I found no invalid inference or counterexample in these scopes. This verdict does
not assert a numerical value for an analytic constant, identification or existence
of the exceptional character, classification of Brocard solutions, or any Lean build.

Reviewed candidate:
`branches/A-effective-signed-witnesses.md`, SHA-256
`81e787e943e205ebe3fcb497b323a865ce972937d5a8258a2ab622ca4d37beae`.
The final inspection includes the clarification that radii below 2 give an
empty signed window; the Pell count is applied only at radius at least 2.
Separate prior note:
`branches/A-pollack-witnesses.md`, SHA-256
`72ad8ded1d7d87c978ab3d73251d66bb7e7d643540e9bfd80fc0a21a3a20ef30`.

## Primary-source inspection

I read Pollack's author PDF text for Proposition 3.1, Lemma 3.2, Proposition 3.3,
Lemma 3.4, Lemma 3.5, and all of Section 4, including the actual pre-relative-error
tail calculation and the two contour estimates. Its SHA-256 is
`3f42d14d1a994c5089772d9d2d638dc4e6415ae71b9a75581a3f3c6f7c16c305`.

I inspected page images of Tatuzawa's printed pp.163, 164, and 176, rather than
relying on the corrupted PDF text extraction for its constants. They confirm:

- Theorem 1 is the all-conductor inequality
  L(1,chi) > theta/(10 D^theta), with at most one primitive real character
  exception for each fixed positive theta.
- It applies to both parities of primitive real character; it is not restricted
  to negative fundamental discriminants.
- Equation (3) is L(1,chi) >= 2 log(phi)/sqrt(D).
- The proof on p.176 explicitly disposes of small conductors in Theorem 1.

Tatuzawa PDF SHA-256:
`aa1a28543b33ee6d62962c04f11ede8e5b1142d536cf33becd3494bc13d3a433`.

The source references are:
Pollack, *Prime splitting in abelian number fields and linear combinations of
Dirichlet characters*, author PDF https://www.pollack-math.net/generalsplit6.pdf;
Tatuzawa, *On a Theorem of Siegel*, original PDF
https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en.

## Claim-by-claim hostile checks

### A10.97 — Passed

The replacement of the thresholded 0.655 theorem by the weaker all-conductor
1/10 theorem is supported by the primary source. The definition of the actual
exceptional set as the positive fundamental discriminants violating the strict
inequality means failure is a non-strict upper inequality. The set has size at
most one, may be empty, and need not be identifiable. Restricting to positive
discriminants cannot increase the number of exceptions.

### A10.98 — Passed

I checked the following points, which are material to effectivity.

1. **Independence and conductors.** For a nonspecial signed c, neither c-1 nor
   c+1 is a rational square, and their product c^2-1 is also a nonsquare. Thus
   alpha, beta, and psi are distinct nonprincipal primitive quadratic
   characters. The odd conductor parts have disjoint supports because
   gcd(c-1,c+1) divides 2. Therefore
   D <= W <= 64 S <= 64 R = 8 f.
   This genuinely supplies y >= W^(1/4+epsilon) from the chosen
   Y(c)=W^(1/4)(8f)^epsilon. Setting eta=epsilon in Lemma 3.2 is justified;
   it is not an unjustified removal of Pollack's general length loss.

2. **Where the ineffective input disappears.** Pollack's Lemma 3.4 first proves
   the absolute tail
   P_psi(1)-L(1,psi)=O_eff(y^(-epsilon^2))
   from Burgess and partial summation. The later conversion to relative error
   invokes Proposition 3.3/Siegel. The candidate keeps the former estimate and
   never makes that division. There is only one nonprincipal positive
   character in the residue, so no products of small L-values have been
   silently dropped.

3. **Coefficient identity and contour.** The two truncated Dirichlet products
   agree through floor(y). Smoothed Perron with order six therefore applies.
   The positive side crosses only the pole of zeta at 1, with residue
   y P_psi(1). The negative-side factors are finite Dirichlet polynomials.
   No contour is moved across poles of reciprocals of L-functions. The
   smoothing power is sufficient for the stated |s|-bounds and horizontal
   contour limits. Lemma 3.2 gives the stated exponent kappa=epsilon^2/80.

4. **Unramified Euler cancellation.** On primes outside f, psi(q)=alpha(q)beta(q).
   The quotient is exactly 1 for (++), (+-), and (-+), and can differ only for
   (--). Consequently, under the no-witness hypothesis, every m<=y with
   g(m) nonzero is supported on primes dividing f. This stronger support
   assertion is valid; no squarefull factor outside f remains in this
   quadratic special case.

5. **Ramified factors and the divisor bound.** At every prime, primitive
   character values are in {0,+1,-1}; coefficientwise comparison with
   (1+t)^2/(1-t)^2 gives |g(q^k)|<=4k. For sigma>=2/3, the six primes at
   most 13 contribute below 25 each. For primes at least 17,
   q^(-sigma)<1/6, and the factor is below 49/25<2. Thus the displayed
   25^6 tau(f) bound is valid, including ramified primes and the 2-part.

All remaining constants in this modified argument arise from effective Burgess
bounds, elementary divisor estimates, partial summation, and the contour
estimates. The manuscript appropriately distinguishes an effective but
uninstantiated constant from an explicit numerical one.

### A10.99 and the A10.92 audit — Passed

The exponent ledger is correct:

- theta=kappa/8 and D<=y^4 give the lower bound
  (theta/10)y^(-kappa/2).
- delta=epsilon*kappa/4 and y>=f^epsilon give
  tau(f)<=B_delta y^(kappa/4).
- Comparing with A_epsilon tau(f)y^(-kappa) yields the strict bound
  y<(10 A_epsilon B_delta/theta)^(4/kappa).

For f=8R with R odd squarefree, the explicit B_delta is a valid, very loose
divisor bound. It does not hide an ineffective divisor-function constant.

A bounded f does not need to bound c: the finitely many independent character
pairs with conductors dividing bounded f suffice. Each pair has a simultaneous
-- residue class on the unit group, so an exhaustive prime search terminates
by Dirichlet's theorem. This finite procedure does not need to know which
character, if any, is exceptional. Including exceptional small conductors in
the search is legitimate.

Finally Y(c)<=64^(1/4+epsilon)S^(1/4)R^epsilon<12S^(1/4)R^epsilon for epsilon<1/3.
The finite maximum Q_epsilon can therefore be absorbed exactly as stated.
The constants depend on epsilon, not on the unknown exceptional discriminant.

The substantive proposal A10.92 is established by this argument. The original
outline should be cited as prior work, while the complete replacement proof
and the improved exponent ledger are the present evidence. No practical or
evaluated numerical threshold follows from this review.

### A10.100 — Passed

The proof uses integer-coordinate norm-one units of Z[sqrt(d)], rather than
silently switching to the maximal order or a norm-minus-one generator.
Division of two such units preserves integer coordinates. The Pell
parametrization and cosh count are therefore valid.

I checked the even and odd identities, including their orientation. For j=1,
the first odd identity reads x_3-1=(x_1-1)(2x_1+1)^2, and the second reads
x_3+1=(x_1+1)(2x_1-1)^2; both agree with the Chebyshev expansion.
The multipliers are nonzero and positive. The exceptional d=2 case is handled
correctly; all of its positive offsets are special, while negative offsets
are never special.

The exact maximum over d is justified by the possible fundamental real
coordinates: x_1=2 gives only d=3; x_1=3 gives only d=2; all remaining
x_1>=4 have epsilon_d>=4+sqrt(15). The d=15 family attains the unrestricted
2K_15 count, so this is an attained maximum, not merely an upper estimate.

For odd prime injectivity, the use of r>p really forces r=p+2 from r|p+2,
and then p|p+4 is impossible for odd p. The squarefree kernel is 3 mod 4.
The prime parameter must occur at Pell exponent one: even exponents give an
even composite x_k-1, and odd exponents above one give a nontrivial square
factor. The squarefree-companion strengthening has the correct coefficient
one and correctly excludes all positive special offsets in that fibre.

The manuscript explicitly retains the counterexample to general-offset
injectivity, c=2,7,26,... in d=3. One character is not conflated with one offset.

### A10.101 — Passed

Failure of the weak Tatuzawa bound and the universal class-number lower bound
give D^(1/2-theta)>9/theta. For 0<theta<1/2 this implies sqrt(D)>9/theta.
The elementary bound epsilon_d>2sqrt(d)>=sqrt(D) is correct for either
fundamental-discriminant normalization D=d or D=4d.

Both the weak floor count and the strict ceil-minus-one count have the right
rounding. At epsilon=1/8 the three rational parameters and the integer square
368640^2=135895449600 are correct. Because |c|>sqrt(D)/2>184320, the integer
lower bound is |c|>=184321.

These conclusions concern the actual exceptional set for the weak 1/10
inequality. The note correctly avoids extending them to every violation of
the stronger 0.655 inequality.

### A10.102 — Passed

With epsilon=lambda/16,
(2-lambda)(1/2+2epsilon)
=1-lambda/4-lambda^2/8.
Thus rho has the stated positive value and the cutoff makes q<=n/2.
The exceptional set depends on lambda but is fixed as n varies.

For specials, u^2<=2n^(2-lambda), together with n^lambda>=288, gives
12u<=n. The repository statement of formalized A10.2 matches exactly the
needed smooth-modulus lifting condition. I checked that registered statement;
I did not rebuild its Lean proof.

For the actual close lower-square window, the registered A10.15 statement
supplies p>n/2 and p congruent to 5 or 7 modulo 8. The bound
[p(p+2)]^(3/8)<=2p^(3/4) is valid for odd p>=3. The chosen P and N_* make
the nonexceptional witness strictly smaller than p. Prime injectivity then
leaves at most one prime parameter. The interval p+2<=n<=2p-1 has the
correct integer endpoints. This is not an at-most-one-index theorem,
and the manuscript says so.

The general window conclusion needs no unreviewed prior classification.
The optional squarefree-companion refinement is not used in proving the
at-most-one-prime result.
The final text explicitly handles the empty-window case when lambda is near 2
and n^(2-lambda)<2, so the stated X>=2 domain of the count is respected.

### A10.103 — Passed as the stated finite computation

I read the complete original standard-library checker and independently replayed
it, then inspected all additions in the final integrated checker
`scripts/arithmetic/effective_signed_witness_audit.py` and independently replayed
that final version with its default ranges. The final output was byte-for-byte
identical to `docs/data/A10-effective-signed-witness-audit.json`.

Final replay command, from the repository root:
`python3 scripts/arithmetic/effective_signed_witness_audit.py > /workspace/scratch/dd578eda9d89/final_signed_witness_audit_review_replay.json`

A subsequent `cmp` against the retained final JSON succeeded. Both output SHA-256s:
`dc79fc2792d074e925864f1c0a9d3823ee7b406dd9870ca550910db7f2879b51`.
Final reviewed script SHA-256:
`9d170744d1e132adc5d9beb9acaaf764d46ec4fa73ce945c0518de40bca0c419`.

The replay confirms 9,591 odd primes, 60 squarefree d values, 93 positive Pell
pairs, and 1,214 eligible nonsquarefree companions. Factorization/primality
are compared by SPF and trial division; Pell recurrence is compared with
exhaustive integer-square tests; the local contradiction is compared with
direct polynomial-root lifting. The retained false-witness examples correctly
include zero for the original radicand at the removed square-factor prime.

The final additions also passed review and replay:

- All 19,998 signed offsets with 2<=|c|<=10000, including positive specials,
  have matching conductor data from trial factorization and direct removal of
  square divisors. The odd radical is independently assembled by an SPF sieve
  in the second method. The budget D<=W<=64S<=8f holds on every row; W=D on
  all 10,000 even offsets. The observed equality W/(64S)=1 at c=-7 confirms
  that the general factor 64 is not gratuitous for this particular budget.
- On every integer radius 2<=X<=10000, the maximum nonspecial count among
  the 60 squarefree d<=100 equals max(K_3+floor(K_3/2),2K_15). This finite
  grid is correctly distinguished from the universal proof in A10.100.
- The epsilon=1/8 ledger uses exact Fraction arithmetic. Its remaining
  positive exponent is 1/20480, its contour sigma is 8/9, and its elementary
  Euler-factor and large-exception margins agree with the written argument.
  It expressly does not evaluate the analytic constant or resulting cutoff.

The final script documents ASCII comma-separated decimal rows with an actual
LF byte after every row, including the last; this matches its hash routine.

This is a finite proof audit, not evidence that an exceptional character
exists, not an evaluation of the analytic constant, and not a Brocard search.

### A10.104 — Passed mathematically; Lean not verified

Expanding each side gives 1-(a+b)t+ab t^2, over any commutative ring.
I inspected the Lean source, which states this identity and invokes ring.
There is no inserted sorry or axiom. No Lean compiler was available and no
build was attempted or claimed.

Reviewed Lean source SHA-256:
`bd4734d3b7b5b0546103e1a000762ef8ef11e860447a379cc90171751af32908`.

## Separate review of A10.95 — Passed

I checked the full universal proof independently of the finite scan.

- If p+2=t^2 b_0 with odd t>=3, then d=p b_0 is squarefree and
  sqrt(d)<(p+1)/3. Hence N=d-floor(sqrt(d))^2 satisfies 0<N<p.
- Since d is 3 mod 4, v_2(N) is exactly 0 or 1. For p congruent to
  5 mod 8, the stronger d congruent to 3 mod 8 gives the required
  A congruent to 1 mod 4 in the valuation-one case.
- The Jacobi reciprocity calculation has the right sign in both
  p congruent to 5 and p congruent to 7 modulo 8. Since 0<x<p,
  the reduction modulo p is nonzero. A negative Jacobi symbol supplies
  an odd q<N<p with (-p/q)=-1.
- If r=v_q(p+2) is even, q does not divide b_0, so
  d congruent to x^2 modulo q is a nonzero square, which forces the
  other normalized radicand to be a nonsquare. If r is odd, valuation
  parity alone gives the obstruction.
- The strict margin v_q(n!)>r follows in all three cases r=0, r=1,
  and r>=2 from n>=p+2. No unstable prime at the top of the factorial
  interval is being used.
- The quartic becomes (w^2+p)(w^2+p+2)=0 modulo q^(r+1).
  The first factor is a unit; the second would require a square with
  the forbidden valuation or normalized unit. This is a genuine
  prime-power contradiction.

The proof establishes the claimed squarefree-companion restriction and even
failure of full local passage under its hypotheses. The raw-prime and
prime-power cases are kept separate. The replay in A10.103 independently
checks the finite cases by direct root lifting.

## Remaining limitations

There is no numerical value of A_epsilon, C_epsilon, N_lambda, or N_* in
the reviewed work. Their effective computability follows from the audited
proof; it is not a claim that the proposed exhaustive procedures are usable.

The exceptional discriminant is neither located nor ruled out. Even the
one-prime-parameter conclusion can leave several factorial indices in its
finite interval. None of these results classifies all Brocard solutions.

The review is an independent AI written-proof review. It is not a human
review, a Lean build, an axiom audit, or a reproduction of the pinned project
environment.

