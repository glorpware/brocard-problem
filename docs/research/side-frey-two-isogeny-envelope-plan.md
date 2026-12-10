# Research reservation: the factorial Frey 2-isogeny envelope

Date: 2026-12-10. Base: main `1b9187c444631a7887f18b80a284ffe490832830`.
Branch: `research/side-frey-two-isogeny-envelope`.

## Exact question and mathematical payoff

For a hypothetical Brocard solution n!+1=m^2 with n>=8, write
a=(m-1)/2, b=a+1, N=n!/4, and choose the even root A of A(A+1)=N.
The Frey curve E: y^2=x(x-A)(x+1) has conductor the primorial P_n.
E3.2 exhibits one rational 2-isogeny raising the factorial exponent in
its minimal discriminant from 2 to 5/2.

Determine the exact rational 2-isogeny component and its minimal
discriminant envelope, initially separating b nonsquare from b=t^2.
Does the nonsquare case stop after the three immediate quotients?
In the square case, can an explicit degree-four quotient reach exponent
11/4, and precisely what arithmetic condition permits further growth?
The exponents are research targets, not established claims.

A proof would settle the scope of iterative 2-isogeny amplification in
this factorial family and strengthen the conductor/discriminant target
in the doubled-Pell subclass. It would not by itself exclude all
factorial solutions or supply a numerical Szpiro constant.

## Closest claims and intended distinction

- E3.1: twist-minimal conductor in the prescribed j-invariant fibre.
- E3.2: one immediate quotient, exact minimal discriminants and Szpiro targets.
- E3.3: Lean polynomial invariant and quotient-map identities.
- A6.8-A6.9: the doubled-Pell square upper neighbour and quartic identity.
- A6.16 and A8.11: prior unreviewed restrictions involving the doubled case;
  their exact scope and primary inputs must be checked before use.

The new deliverable is the complete finite 2-isogeny analysis needed to
decide the amplification route, including signed A, the prime 2,
exceptional square parameters and all directions of the equivalences.
No general isogeny-class assertion will be inferred from a single quotient.

## First decisive test and research sequence

1. Use the explicit quotient of y^2=x^3+B x^2+C x at (0,0).
   A second independent computation translates each of the three roots
   of E and computes invariant polynomials. Test both signs of A and
   the doubled parameters t=8,15,17,24 before proposing dyadic formulas.
2. Check the full-rational-2-torsion criterion for every quotient:
   the candidate square tests are -A, N and A+1. Compare them with
   the positive normalized factors a,b, and exclude N square rigorously.
3. In the b=t^2 case, analyze the curve with candidate roots
   0,(t-1)^2,(t+1)^2 and its quotients. Determine exact dyadic
   minimalization and the criterion for any additional nondual edge.
4. Read the relevant primary isogeny and reduction literature. Seek a
   hostile independent review of the whole graph argument, the local
   models and the resulting factorial inequalities.
5. Preserve failed stronger claims with explicit examples. Register
   claims only after refreshing live branch heads and checking IDs.
   Supply useful Lean source; claim formalization only after an actual
   pinned build and axiom audit.

## Coordination and environment

The live branch list, all four published reservation plans, and the
empty open PR/issue lists were inspected. The moving-prime smooth-support,
sparse-support n!+1, Pell exact-dilation spectrum and Pade triple-cutoff
branches have mathematically distinct deliverables. The Pell branch
concerns exact internal valuations in square dilations, not the Frey
isogeny component. Refresh branches immediately after this reservation
and before substantial research.

Read repository AGENTS.md, README.md, ai/DIGEST.md, the proof tree,
conditional synthesis, and the relevant E3/A6 records. The referenced
external ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md are
absent here. An isolated sparse checkout uses the verified current main
commit and tree; immutable cached objects were checked against that
commit. Command-line Git authentication is unavailable. Authorized
GitHub connector writes will publish commits, followed by head read-back.
Main will remain unchanged. The requested first commit is a reservation,
not a theorem or evidence claim.

## Scope adjustment after the mandatory post-reservation refresh

The refresh found `research/side-frey-two-isogeny-optimality` at
`c550d9e391b166875ad4e4295f4cfa1f9955a0f4`, whose plan was published at
22:13:53 UTC, before this reservation at 22:16:25 UTC. Its exact question
includes the full 2-isogeny component, the square/fourth-power cases and
the optimal discriminants. The mathematics overlaps, despite the
different branch names. That work is therefore left to the earlier branch.

This branch now claims the complementary **odd-prime isogeny obstruction**:
prove or disprove that, for every integer A other than 0 and -1, the curve
E_A: y^2=x(x-A)(x+1) has no rational cyclic isogeny of odd prime degree.
Then determine whether every curve rationally isogenous to E_A is reachable
through rational 2-isogenies. This would make the earlier branch's
2-primary envelope an envelope for the entire rational isogeny class.

The first test is the rational root condition for the 3-division polynomial
3x^4+4(1-A)x^3-6Ax^2-A^2. A rational root has denominator dividing 3.
Treating the expression as a quadratic in A yields the square condition
x(x+1) in Q^2. Check all integral and denominator-three possibilities,
including singular A and negative x. For other odd primes, audit the
primary classification of rational cyclic isogeny degrees and the
claim that full rational 2-torsion plus a rational p-isogeny would imply
a rational cyclic 4p-isogeny on a 2-isogenous curve. The cyclicity and
Galois-stability steps must be proved, not inferred from torsion orders.

No discriminant formulas or 2-isogeny graph optimality from the earlier
branch will be rederived or registered here. The intended final result is
a self-contained no-odd-isogeny theorem, its exact transfer to the full
isogeny class, independent exact arithmetic controls, primary-source
verification and hostile review. The existing branch name is retained
to preserve the one-branch reservation history.
