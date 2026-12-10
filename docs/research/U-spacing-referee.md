# Independent AI referee review: resonant spacing and signed reflection

Date: 2026-12-10. Reviewer: ChatGPT subagent assigned to prime-framework
theory, separate from the authors of the two notes reviewed here.
Scope: mathematical arguments in
[the joint residue spacing note](U-resonant-spacing.md) and
[the signed central reflection note](U-central-reflection.md).
This is an informal AI review. It is neither a Lean build nor a human
review, and it does not establish literature priority. The reviewer
authored the separate midpoint and general local-depth notes; those
are outside the scope of this report.

## Joint residue spacing

**Verdict: pass on the written proof, after a logical qualification.**

* The odd reflection signs are correct: with $k=p-1-n$ odd,
  $-k!=1-F_k$ and $T\equiv1-F_k-pH_k\pmod{p^2}$ at a singular pair.
  The factor $T$ multiplying $F_n$ can be replaced by one at that
  precision because $p\mid F_n$. This gives the stated sum of first
  digits. Inverse pairing gives $H_n=H_k$ for odd $p$.
* The implication from two vanishing digits to resonance is valid.
  Originally the text went further than its proof in the other direction.
  The corrected statement says the sum equation alone permits opposite
  nonzero digits algebraically for a distinct pair. This does not assert
  actual occurrence. At a self-reflected row the two digits are equal,
  so a zero sum forces both to vanish.
* The factorial and harmonic equalities imply a common root of $P_d-1$
  and its derivative; no denominator vanishes since $x+d<p$.
  Multiplication by the derivative on the monic quotient gives the
  stated resultant. For even $d$, reflection gives a second common root
  unless $2x+d+1=p$. The positive integer on the left is less than
  $2p$, so equality rather than congruence is justified. Evaluation at
  distinct roots is independent already on $1,X$. A rank deficit of two
  modulo $p$ permits integer row subtractions making at least two rows
  divisible by $p$, which proves the stronger $p^2$ divisibility.
* The critical-point argument counts exactly $d-1$ real roots by Rolle
  and degree. The midpoint lower bound is minimized centrally; the
  minimum at degree five is $(3/4)(15/8)=45/32$. Subsequent central
  minima increase. This rules out the critical value one and proves
  nonvanishing. The critical-value product has the correct positive
  interchange sign $(-1)^{d(d-1)}$. The signed values for degrees
  $1,2,3,4$ are respectively $1,-5,23,-448$. The sign in $P_d-1$
  matters: the corresponding statement for $P_d+1$ fails at degree four.
* The upper bound follows from $|c+j|\le d$ for all critical points.
  Inverting the logarithmic bound with the two cases
  $d>\sqrt{\log p}$ and $d\le\sqrt{\log p}$ gives precisely the printed
  maximum in the denominator and asymptotic constant $\sqrt{2s}$.
  It is a statement on prescribed joint residues, not arbitrary factorial
  solutions or unrestricted gaps.

As an arithmetic spot check, the reviewer built the multiplication matrix
in the monomial basis and evaluated its determinant by fraction-free
elimination for degrees through 31. Direct iteration of the pair
$(x!,H_x)$ for odd primes below 1000 matched the required divisibility in
all 28 repeated pairs with gap at most 31. These exploratory checks are
not used as evidence for any infinite assertion or as a separate
database computation.

## Signed central reflection

**Verdict: pass on the written proof.** Signed values $F_{-1}(0)$ and
$F_{-1}(1)$ are zero; all divisibility statements include zero, and any
valuation language at those endpoints uses $v_p(0)=+\infty$.

* Reflecting the last $a$ factors of $(p-1)!$ gives
  $a!b!\equiv(-1)^{a+1}=e$. Thus the sign on the companion is $es$.
  Pairing the factors around the midpoint gives the exact product in
  the note. Its reduction modulo both $p$ and $p^2$ is valid, but doing
  the same modulo $p^3$ would discard potentially nonzero terms.
* If one endpoint has the required divisibility, the other does exactly
  when $Q\equiv e$ at the same precision. The actual equivalence uses
  that premise: divisibility of the constant alone does not prove a hit.
  In the digit identity, the sign on the right is $-s(-1)^r$ because
  $4^r(e-Q)\equiv-(-1)^r C_{p,r}\pmod{p^2}$.
* At an odd successor pair, resonance fixes the sum of digits to zero,
  and $p^2\mid C_{p,r}$ fixes the difference to zero. Together these are
  necessary and sufficient for both digits to vanish **given singularity**,
  since two is invertible. This is stronger than the sum equation alone.
* For $p\equiv3\pmod4$ the two linear factors have no common odd prime
  divisor, and neither vanishes because $L_r$ is odd. Consequently one
  factor absorbs the full prime power. For $p\equiv1\pmod4$ the bound
  uses the positive sum of squares. The two constants in the logarithmic
  inversion are correct; the $j=2$ conclusion requires divisibility at
  both endpoints. The special value $r=0$ is correctly excluded.
* The reviewer evaluated signed factorials directly modulo $p^2$ and
  checked the transfer and digit formula at both signs and all positive
  allowed radii, for odd primes below 1000. This included zero endpoints.
  The example digits were independently recovered as $(0,2)$ at $71$
  and $(3,38)$ at $61$. These checks supplement the written argument;
  they are not a claim of a new verified search range.

No use of abc, announced hypotheses, or assumptions on the frequency of
Wilson primes enters either proof.
