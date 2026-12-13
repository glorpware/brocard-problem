# Even factorial polynomials: reflection and relative norm descent

**AI-authored mathematical research, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Pure written mathematics; no Lean, research code,
experiments, numerical enumeration, or counterexample searches.

## 0. Reservation

- Key: even-reflection-norm-descent (new direction extending the factorial-polynomial model V5.64--65).
- Branch: research/web-even-reflection-norm-descent.
- Sole edited manuscript: docs/research/web-even-reflection-norm-descent.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reserved question: for even n=2k>=6, determine what the reflection
  alpha -> n+1-alpha forces in the degree-k quotient field, and whether
  the Brown norm condition produces a nontrivial relative squareclass,
  ramification, or ideal-class obstruction in this quadratic tower.
- Method: exact reflection quotient, relative norms and discriminants,
  elementary squareclass descent, and local ideal valuations. Distinguish
  unconditional identities from any additional Galois or class-group
  hypotheses. Seek a precise sufficient exclusion criterion or a proved
  structural limitation with the first missing lemma identified.

Put c=2k+1, a_j=j(c-j), and

\[
 G_n(X)=\prod_{j=1}^{2k}(X-j)+1,\qquad
 H_k(Y)=\prod_{j=1}^{k}(Y-a_j)+(-1)^k.
\]

Then G_n(X)=(-1)^k H_k(X(c-X)). For a root alpha of G_n set
beta=alpha(c-alpha), K=Q(alpha), and L=Q(beta). The proposed
descent retains N_{L/Q}(beta)=n!+1; it does not replace that
condition by an unspecified square norm in an arbitrary field.

### Scope boundaries and coordination

All 17 live research branches and their topic notes were inspected,
including the eight PRO branches, eight web branches and the Wilson branch.
The open pull-request and issue lists were empty at reservation.
The closest live manuscript, research/web-odd-kummer-rigidity at
85c0a8f375b8dc2983d483407f83a3327fd5b9d7, explicitly excludes even indices
in Sections 8.3 and 13.7 because their reflection pairs invalidate its
natural alternating/symmetric permutation model. This manuscript studies
that excluded quadratic reflection tower. It does not claim the odd-index
Kummer module, its harmonic exceptional-prime analysis, or its class-group
criteria. Existing all-index irreducibility and dyadic factorization results
in V5.65 and V5.78 are background to be cited or reproved, not new claims.

The other live reservations concern quadratic ranks, fundamental-unit
coefficients, binomial Pell chains, conductor comparisons, factorial digits,
Fermat twists, exact representation and moment structures, exterior-prime
controls, continued-fraction periods, power-free heights, short-root fibers,
character templates, quadratic-order exponents, distance-three collisions,
multi-index determinants, and Wilson power rank. None reserves this
degree-halving relative norm descent.

Ordinary integer abc is a standing project hypothesis but is not needed for
the proposed algebraic identities. Any use of abc or an announced statement
will be stated explicitly. No claim is promoted in the shared database.
The repository AGENTS.md and the three requested orientation files have
been read. The referenced external workspace AGENTS.md and
rules/mathematics.md were not present at the documented local locations;
the user's stricter pure-mathematics and manuscript-only instructions govern.

## 1. Research status at reservation

The Brocard--Ramanujan conjecture remains open. No new index has been
excluded by this reservation. The first task is to prove the degree,
relative norm and discriminant identities self-containedly, then test
whether the Brown hypothesis supplies information beyond those identities.
The first potential gap is passage from a square rational norm to an
arithmetic squareclass obstruction in L or K; this passage will not be
assumed.

## References to be verified and used precisely

- Repository main at the base above: AGENTS.md, README.md, ai/DIGEST.md,
  ai/P.md, branches/V-factorial-field.md, branches/V-regular-and-moment.md,
  docs/research/2026-12-12-field-squares.md, and
  docs/research/2026-12-12-field-supplement.md.
- The live odd-index manuscript identified above supplies the scope
  boundary, not an unproved premise for the even-index argument.
