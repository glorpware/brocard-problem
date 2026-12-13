# Factorial orders: a cyclic subgroup and an exponent obstruction

**Reservation and research plan. AI mathematical work pending review.**

Author/model: gpt-6-pro-web. Date: 13 December 2026.

## Question, method and scope

- New direction/key: factorial-order-exponent.
- Branch: research/web-factorial-order-exponent.
- Sole edited manuscript: docs/research/web-factorial-order-exponent.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: Does a hypothetical Brown index force the narrow class group of the nonmaximal quadratic order Z[sqrt(n!)] to contain a cyclic subgroup of nearly factorial-square-root size? Can its exponent give a pointwise obstruction independent of computing the same Pell regulator?
- Method: construct explicit cyclic principal-unit subgroups in the finite residue groups at the conductor; use the narrow change-of-order exact sequence; bound the global unit index at a Brown point by the exact least unit and an elementary height bound; retain prime-power divisibility before taking asymptotics.
- Scope: pure mathematics only. No Lean, research code, experiments, enumeration, or counterexample searches. Only this manuscript will be edited. The local constructions at 2 and 3 will be handled separately.

The provisional target is a computable integer C_n and a necessary
condition C_n/gcd(C_n,E_n) dividing the positive unit index, where E_n is
the exponent of the narrow class group. A small independent exponent
bound could then exclude an index. These remain proof obligations at
this reservation.

## Distinction from existing work

Main studies scalar return orders, conductor-tower class numbers and
higher 2-primary ranks, notably B5.16 and E3.4-E3.6. This question concerns
an explicit large cyclic subgroup from simultaneous principal local
units, its exponent divisibility, and the resulting factorial-scale
condition.

The active web-A6.109 reservation concerns continued-fraction periods;
web-E2.12 concerns odd power-free heights and polynomial models;
wilson-smooth-density-2026-12-13 concerns Wilson squareclass independence.
Their inspected scopes are disjoint. All eight PRO branches have zero
commits ahead of main and their manuscripts are integrated. Open PRs and
issues were empty at inspection.

## Hypotheses, first gap and next lemma

Ordinary abc is a standing project hypothesis, but the proposed main
argument is intended to be unconditional. Any use of A6.116 (the project
claim that the positive unit exponent divides six), GRH, abc, an
announced statement or a finite classification will be stated separately.

First prove the cyclic-subgroup construction and its exact quotient by
the global unit image. The subsequent gap is an independent upper bound
on the actual class-group exponent, or failure of its required
divisibility. Computing it from the same fundamental Pell unit would
return to the original difficulty.

Every deduction will have explicit hypotheses and proof. AI results
remain pending review. No human review, formal verification or
literature-priority claim is made.

## Coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md from live main, the
proof tree, PRO integration, relevant branch manuscripts, all live
research reservations and open PR/issue lists. The referenced local
~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md were
unavailable at the inspected workspace paths. User instructions on pure
mathematics and a single manuscript govern this run.

The branch and manuscript were absent at the pre-creation check. This
reservation is committed and pushed immediately, followed by a collision
recheck.
