# Research reservation: optimal discriminants in the rational 2-isogeny component

Date: 2026-12-10. Branch: research/side-frey-two-isogeny-optimality.
Base: main 1b9187c444631a7887f18b80a284ffe490832830.

## Exact question and mathematical payoff

For a hypothetical Brocard solution n!+1=m^2 with n>=8, let a=(m-1)/2, b=a+1, N=ab=n!/4, and choose the even signed root A in {a,-b}. Thus 32 divides A and A(A+1)=N. Starting from the Frey curve E_A: y^2=x(x-A)(x+1), determine the largest absolute global minimal discriminant among all rational curves reachable by a sequence of rational degree-two isogenies.

E3.2 uses one quotient to raise the factorial exponent of the discriminant from 2 to 5/2 without changing the conductor. Can another quotient or longer isogeny chain improve that exponent? The deliverable is an exact all-case formula, or a precise optimality theorem with the remaining exceptional cases isolated. In particular, investigate the distinction between b nonsquare, b square, and b a fourth power. A stronger discriminant strengthens the corresponding explicitly stated Szpiro comparison; a sharp maximum closes the strategy of obtaining an arbitrarily stronger bound by repeated degree-two quotients. No unconditional classification of Brocard indices is expected.

## Closest existing claims

- E3.1: exact least conductor at the factorial j-invariant.
- E3.2: the starting Frey curve and one quotient have conductor primorial(n), with minimal discriminants N^2/256 and -A(A+1)^4/16.
- E3.3: checked polynomial invariant identities for the existing models.
- A6.8, A6.16 and A8 normalized-power restrictions: the upper-factor square case is tied to even Pell index, but cannot simply be discarded.

The new target is the entire rational 2-isogeny component and its optimal discriminant, not a new formulation of the existing one-step quotient.

## First decisive tests and research sequence

1. Derive all three first quotients and independently recompute their invariants. Test both signs with A=32,-32, and square-upper-factor examples A=-64 and A=15^2-1. Verify exactly when a quotient acquires full rational 2-torsion.
2. Follow every nondual rational degree-two edge in the exceptional square and fourth-power cases, including changes of integral model at 2. Test whether the suggested factorial exponents 11/4 and 23/8 survive minimalization; these are provisional targets, not claims.
3. Read primary isogeny-graph and invariant/minimal-reduction sources. Prove completeness of the list, handle possible isomorphic vertices, and distinguish rational isogenies from rational torsion-point orders.
4. Use two independent exact computations on a stated finite range, with nonsingular and dyadic boundary controls. Obtain an independent hostile proof review.
5. Refresh active branch claims immediately before registration. Add proof notes, reproducible scripts, honest evidence records and draft Lean algebraic source. Promote to formalized only after the pinned build and axiom audit actually run.

## Coordination and environment

Inspected AGENTS.md, README.md, ai/DIGEST.md, the proof tree, claim records, and the live plans on research/side-moving-prime-smooth-support, research/side-uniform-sparse-support and research/side-pell-exact-dilation-spectrum. Their targets are respectively moving-prime smooth support, rough shifted-factorial support, and existence of exact-valuation Pell dilations. None claims the isogeny-component problem. No open PRs or issues were returned. Refresh the live list immediately after this reservation.

The external ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md are absent, and no matching accessible workspace repository was found. Follow the available repository guidance. Direct Git transport has no credentials; authenticated GitHub API reads/writes are available. An isolated sparse checkout is reconstructed from exact main Git objects with hashes checked. Publish commits through GitHub and read branch heads back. Do not merge main. This first commit is the user-authorized reservation, not a mathematical result.

## Scope boundary after the later live refresh

The later branch research/side-frey-two-isogeny-envelope published a scope adjustment at 892c96be5198cd9b472c526a811a43d39dd46caf (2026-12-10 22:18:40 UTC). Its plan explicitly acknowledges this earlier reservation and leaves the full degree-two discriminant optimization here. It reserves the complementary theorem excluding odd-prime rational isogenies and the transfer from the degree-two component to the entire rational isogeny class.

Our independent exploration reached the same possible no-three-isogeny argument before seeing that adjustment. To avoid duplicate registration, this branch leaves that theorem, its proof note, and its Lean source to the envelope branch. Our registered statements concern the degree-two component, its optimal discriminants, structural exponents, and explicit Szpiro benchmarks. A completed no-odd-isogeny theorem from the complementary branch would extend the maximum to the entire rational isogeny class; that integration is separate.

The other active plans remain distinct. The exact component formulas and their finite checks are now developed locally, with independent hostile review underway. Lean/Lake remain unavailable, so the algebraic Lean source is explicitly unbuilt draft.
