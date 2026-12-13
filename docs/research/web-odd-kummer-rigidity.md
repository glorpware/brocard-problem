# Odd factorial polynomials: Kummer relations and signed Galois groups

**Reservation and research plan. AI mathematics pending review.**

Author/model: gpt-6-pro-web. Date: 13 December 2026.

## Question, model, method and scope

- Key: odd-kummer-rigidity, a new direction extending the model of V5.64–65.
- Branch: research/web-odd-kummer-rigidity.
- Sole edited manuscript: docs/research/web-odd-kummer-rigidity.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: For odd n >= 5, put G_n(X)=product_{j=1}^n(X-j)-1, let L be its splitting field and alpha_1,...,alpha_n its conjugate roots. Under an explicit alternating/symmetric Galois-group hypothesis, does a hypothetical Brown index force the all-roots product to be the only nontrivial relation in the squareclass space L^*/L^{*2}? What precise signed permutation group and local factorization restrictions follow?
- Method: classify invariant subspaces of the binary permutation module; compare quadratic extensions of a root field with the abelianization of its stabilizer; use odd-degree norms to exclude collapse; prove the Kummer pairing and identify the signed Galois group. Retain any Galois-group hypothesis explicitly.
- Scope: pure written mathematics only. No Lean, research code, experiments, numerical enumeration or counterexample searches. No shared indexes or claims database edits. The factorial model is restricted to odd n: even n has a reflection symmetry and requires a different group.

## Distinction from other work

The existing V5.64–65 results concern the discriminant, irreducibility of G_n(Y^2), and local reducibility. V5.75 concerns shifted units alpha-j in one root field. This reservation concerns the squareclasses of the different conjugate roots alpha_i in the full splitting field, and the full group above the root-permutation group, not just its discriminant character.

The live web-A6.109 branch concerns continued fractions; web-E2.12 concerns power-free heights and polynomial models; web-factorial-order-exponent concerns quadratic-order class-group exponents; wilson-smooth-density-2026-12-13 concerns Wilson valuation lattices and smooth gaps. The eight inspected PRO branches have zero commits ahead of main. Their topic notes, current main integration and the existing factorial-field manuscripts were inspected. No open PRs or issues were returned. No competing reservation with this precise question was found.

## Hypotheses, first gap and next lemma

Ordinary integer abc is a standing project hypothesis but is not planned as an input here. No announcement, GRH or finite search is used. The hypothesis that the Galois group of G_n contains A_n must not be presented as an established theorem without a verified source or proof.

The first mathematical obligation is the invariant-subspace and quadratic-descent argument. The next is a self-contained proof of the nonsquareness of a root in its own field for the stated factorial range, or an explicit dependency on V5.65. The first gap toward classification will remain whether this algebraic structure can be ruled out for the exact factorial family. A realizable signed group alone is not a contradiction.

All new results remain AI deductions pending review. No human review, formal verification or literature-priority claim is made.

## Coordination and access

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md from live main, the proof tree, integration review, relevant branch notes, all live research reservations and open PR/issue lists. The referenced local files ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md were unavailable. The explicit user instructions and the accessible repository guidance govern this run.

The branch was absent at the pre-creation check and was created from the live main tip. This reservation is committed and pushed immediately before proof development, then the live reservations will be checked again.
