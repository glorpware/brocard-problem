# Logarithmic budgets for smooth integers and Wilson independence

**Precise connection.** Wilson's theorem converts a square test at a prime
above a factorial index into a quadratic sign of a signed factorial row.
Independence controls the patterns occurring as that prime varies; it does
not force a rejecting prime for a prescribed index.

[Complete proofs](../docs/research/2026-12-13-wilson-smooth-density.md) ·
[Independent AI review](../docs/research/2026-12-13-wilson-smooth-density-review.md) ·
[Handoff and reproduction](../docs/research/2026-12-13-wilson-smooth-density-handoff.md)

These are reviewed written deductions and finite scalar checks. No human
review or Lean verification is recorded. The [Lean source](../lean/drafts/WilsonSmoothDensity.lean)
is an uncompiled supporting draft outside the registered import tree.
No numerical onset for an asymptotic statement is supplied.

### B3.73 · A selected-variance certificate with logarithmic prime costs

**Plain statement:** Fix c>1, H=floor(c sqrt(N)) and delta>0. Uniformly on intervals I of M>=delta H integers inside (N,N+H], the small-prime weight U=sum_{p<=sqrt(H), p|n} log(p)/log(H) on an H-smooth selection of density rho+o(1), 1/3<rho<1/2, satisfies the upper bound (11) and lower bound (19) in the source. The upper filter 0<=lambda<1 requires nonconsecutiveness unless lambda=0, and D-(1+lambda)^2 rho>0. For 1/2<b<1, L=log(2b), B=(1+b+L)/2, A=(B-b)^2, 1<B<=5/4 and B^2<2b, the nonnegative cost f(t)=A-(B-t)^2+b max(log(b/t),0) obeys (B-sum t_i)^2>=A-sum f(t_i) for every finite list in [1/2,1]. A positive gap (21) excludes this density. No numerical onset is supplied.

**Proof idea:** Minimize the scaled cyclic covariance residual. The cost inequality for two factors reduces to z-1-log(z)>=0; nonnegativity and B<=5/4 extend it to any number of factors. Prime-power counting and partial summation yield uniform errors.

### B3.74 · A 4247/10000 bound for nonconsecutive smooth integers

**Plain statement:** Fix c>1, delta>0 and H=floor(c sqrt(N)). Every subset of H-smooth integers with no two consecutive members in an interval I of M>=delta H consecutive integers inside (N,N+H] has size at most (4247/10000+o(1))M, uniformly as N tends to infinity. This improves 17/40 in B3.48 and supplies no numerical onset.

**Proof idea:** Use rho=4247/10000, lambda=103/250 and b=171/200 in B3.73. The lower-minus-upper margin exceeds 14/10^6. Thin any larger selected set to this density and obtain a strict asymptotic contradiction.

### B3.75 · A 2211/5000 uniform bound for all smooth integers

**Plain statement:** Fix c>1, delta>0 and H=floor(c sqrt(N)). The total number of H-smooth integers in any interval I of M>=delta H consecutive integers inside (N,N+H] is at most (2211/5000+o(1))M, uniformly as N tends to infinity. No spacing restriction is imposed. This improves the 4/9 bound in B3.50; no numerical onset is given.

**Proof idea:** The zero filter lambda=0 removes the neighbor restriction from the selected-variance upper bound. With rho=2211/5000 and b=413/500, the certified gap exceeds 20/10^6.

### B3.76 · Longer independent full Wilson blocks and their fixed sign law

**Plain statement:** For each fixed 0<c<sqrt(10000/4247), every sufficiently large N has the following property: all rows j!(j!+sigma_j) for N<=j<=N+floor(c sqrt(N)) are independent in Q*/Q*^2 for every choice sigma_j in {-1,1}. Each quadratic sign pattern on a fixed independent block of d rows has relative prime density 2^(-d). The block is fixed before the prime limit. No first-prime bound, effective onset, or individual Brocard exclusion is claimed.

**Proof idea:** B3.43 forces an even relation of 2m rows to satisfy liminf mH/N>=1. Prime-valuation parity produces nonconsecutive smooth representatives for all but o(H) paired runs. B3.74 bounds m by (4247/10000+o(1))H, a contradiction. Fixed-character orthogonality gives the prime sign law as in B3.47.

### B3.77 · The improved full Wilson block under ordinary integer abc

**Plain statement:** Assuming ordinary integer abc exactly as Brocard.AbcBound, for each fixed 0<c<sqrt(20000/4247) and every sufficiently large N, all signed rows j!(j!+sigma_j) for N<=j<=N+floor(c sqrt(N)) are independent modulo rational squares, for every choice of signs. No numerical abc constant, effective strengthening or announced theorem is assumed. The hypothesis habc : Brocard.AbcBound must remain explicit in any formalization; no numerical onset is obtained.

**Proof idea:** B3.74 on subintervals bounds the total distance to a median selected index by (4247/20000+o(1))H^2. The B3.46 ordinary-abc argument gives asymptotically full logarithmic mass of simple prime divisors at that index. The distance budget cannot remove all of that mass, leaving an odd valuation.

### B3.78 · An improved Wilson constant for every fixed minimum spacing

**Plain statement:** For each fixed integer s>=1 and fixed 0<c<sqrt(5000/2211), every sufficiently large N has the following property: every subset of [N,N+floor(c sqrt(sN))] with minimum spacing at least s has independent signed Wilson rows j!(j!+sigma_j) for arbitrary signs. The constant improves 3/2 in B3.50. At s=1 B3.76 is stronger. This fixed-s theorem neither changes B3.54 for growing spacing nor supplies an effective onset.

**Proof idea:** Each paired increment run has length at least s. B3.75 bounds their total length, giving ms<=(2211/5000+o(1))H. Comparison with liminf mH/N>=1 from B3.43 yields the contradiction.

### B3.79 · Exact Wilson density margins by two independent rational methods

**Plain statement:** For (rho,lambda,b)=(4247/10000,103/250,171/200) and (2211/5000,0,413/500), two independent rational-arithmetic programs verify all side conditions of B3.73 and lower-minus-upper margins greater than 14/10^6 and 20/10^6 respectively. Keeping the other parameters fixed and claiming rho=0.424 or rho=0.44 instead gives negative gaps. This is a finite check of two scalar parameter triples and controls, not an index search, an asymptotic onset, or a Lean verification.

**Proof idea:** One method encloses logs by the atanh series and evaluates the reduced gap. The other uses a positive -log(1-z) series, the unsimplified residual and separately integrated costs. Exact rational tails determine every sign. The referee additionally checks positivity by rational midpoint/trapezoid quadrature.

### B3.80 · An equality model for the logarithmic prime-cost lower bound

**Plain statement:** For admissible b in B3.73 put rho=(1/2)log(2/b). In the relaxed model of prime-logarithm configurations with total usage measure at most dt/t on [1/2,1], singletons on [b,1] with measure dt/t and pairs (t,b/(2t)) on [1/2,b] with half-measure dt/(2t) have total configuration mass rho, exhaust the measure, have small-prime first moment 2rho-1/2, and attain equality in the lower second-moment bound (19). This proves sharpness of that lower bound in this resource model, not an integer realization or optimality of the entire method.

**Proof idea:** The pair involution preserves dt/t. Every singleton lies on the single-factor equality case; each pair has product b/2 and zero entropy remainder. Integrating mass and logarithmic size proves the stated equalities.

## Continuation: growing-spacing widths and primitive valuation rank

[Wilson gaps, primitive valuation rank, and growing-spacing widths](../docs/research/2026-12-13-wilson-gap-rank.md) gives seven locally labelled written proof candidates (WG1--WG7), registered provisionally as [B3.81–87](B-wilson-valuation-rank.md). The gap-coordinate reduction works modulo every integer; ordinary abc gives the all-starts growing-spacing constant sqrt(6) with an integer left inverse, and the published Matomaki--Radziwill theorem gives a diverging width multiplier for almost all starts, unconditionally for squares. Earlier B3.73--80 statuses are unchanged. No new claim is formalized.

## Final continuation and handoff

[Uniform gap bounds and exact integral rank reduction](../docs/research/2026-12-13-wilson-final.md) closes this research line with local written deductions WF1--WF5, registered provisionally as [B3.88–92](B-wilson-valuation-rank.md). It gives a direct uniform gap estimate, connects the stronger classical smooth-run bounds, uses Merikoski's published theorem for unconditional primitive rank at spacing at least 4 sqrt(N)(log N)^1.39 and width at most N^(18/19)/2, and identifies the exact old-prime quotient and graph-controlled torsion. The final note audits WG1--WG7 and records the outstanding gaps and integration steps. The earlier claim statuses remain unchanged. Brocard's conjecture remains open.

## Concluding power-rank investigation

[Wilson rows in every power: uniform binomial expansion and exterior-prime obstruction](../docs/research/2026-12-13-wilson-power-rank.md) is the current final handoff. Its local WA1--WA7 are [B3.93–99](B-wilson-valuation-rank.md). They address a uniform prime-modulus expansion, a finite all-moduli augmented-rank criterion, larger unconditional augmented widths, the exact remaining internal-prime generators, actual Wilson-sign primitive rank on full blocks of width N^(1/3-epsilon) for almost all starts, and the typical old-prime rank law. All new statements are unconditional written proof candidates pending independent review. The augmentation is kept explicitly distinct from the actual row lattice. Earlier conditional abc statements and evidence levels are unchanged. No new individual Brown index is excluded.
