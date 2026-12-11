# Research reservation: uniform sparse-support bounds

Date: 2026-12-10. Base: main 1b9187c444631a7887f18b80a284ffe490832830.

## Exact question and payoff

Let X,Y be positive consecutive n-smooth integers and suppose that, for one fixed prime p, v_p(X) is at least v_p(n!/4). Can the proposed uniform lower bound
[
  omega(Y) >= (1-o(1)) log n / log log n
]
be established unconditionally, with an explicit finite-parameter inequality, no bound on the height or on omega(X), and the one-prime exceptional case treated correctly? In the split 2,3-depth allocation this would force at least (2-o(1)) log n/log log n primes in the union. It would exclude every fixed sparse-support family eventually, but does not classify the unrestricted factorial equation.

The related application is a uniform quantitative tradeoff between omega(n!+1) and its largest prime factor. In particular, if all its primes are at most n^C for fixed C, does the same leading support lower bound follow with all constants and parameter dependencies justified? This applies to a hypothetical Brown root through its identical prime support.

## Closest existing work and distinct deliverable

- T1.23: earlier support-growth result with additional support or abc restrictions.
- T4.13: specialized two-prime height bound.
- docs/research/T4-summed-height-rank-three.md, section 6: unregistered draft of the general-rank summed-height argument; the exact primary Yu estimate was not inspected and a fresh referee was unavailable.
- W4.1 and branches/W-shifted-factorial-independence.md: sparse shifted-factorial support proposal, including an unresolved audit of the variable-rank constant.

This research acknowledges those proposals. The deliverable is a verified theorem or a precise counterexample/failed step, a new explicit usable inequality and rank-one treatment, a primary-source normalization audit, and independent hostile review. It will not silently promote the older draft sections or their unrelated finite sweeps.

## First test and research sequence

1. Check the exact dependence on the number of logarithms in Yu's theorem, as stated by its author/published primary sources and Bugeaud's author notes. A factorial or rank-to-rank constant would change the claimed leading constant.
2. Test each reduction on exact small smooth neighbours, including Y a prime power, both signs, small heights, and the known Brown pairs.
3. Derive the height bound by summing local valuation bounds, then the fixed-prime support bound; try to break the rank-one and moving-rank steps.
4. Derive and certify explicit numerical consequences and the separate n!+1 support/size tradeoff. Preserve any failed stronger statement.
5. Obtain an independent hostile proof review. Register claims only after checking every live branch for ID conflicts. Supply elementary Lean proof source and report the build/axiom status accurately.

## Coordination and environment

Read AGENTS.md, README.md, ai/DIGEST.md, the proof tree, conditional synthesis, relevant T/W notes and registry. The referenced external ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md are absent in this environment; the repository evidence rules apply. Ordinary abc and the announced hypotheses are project assumptions, but the target above is unconditional and will not use them.

The initial live list contained only main, with no open PRs/issues. A refreshed list found research/side-pell-exact-dilation-spectrum at 9408f127e160900f34eba5c8c2eec0252bc7c07d; its exact seed-existence and zero-depth Pell criterion is mathematically separate from this topic. Its plan was read.

An isolated sparse checkout was reconstructed from the exact main commit and all 194 tree objects, checking their hashes. Direct Git authentication is unavailable; the authorized GitHub connector permits publication and branch-head verification. Lean and Lake are absent, so no successful Lean build is assumed. This reservation is the user-requested first commit and contains no established theorem.

## Scope adjustment after the mandatory post-reservation refresh

The refreshed list revealed research/side-moving-prime-smooth-support at 76d4280586a68d0fa9f7f6db9ba477dda162791e. Its plan claims the general summed-height method with a growing prescribed prime, including the fixed-prime case and the same T4 section 6 audit. That mathematical overlap was identified before substantive work here.

This branch therefore narrows its main deliverable to W4: explicit, uniform bounds relating the number and sizes of the prime divisors of n!+1, including an exact product-of-logarithms inequality, a transparent finite-parameter support bound, and a fully treated prime-power case. Its target numbers are n-rough, whereas the other branch concerns n-smooth consecutive members with an arbitrary opposite support. The general smooth-neighbour support-growth theorem and moving-prime extension are left to that branch.

A short elementary rank-one smooth-neighbour lemma may be recorded as complementary evidence for the exceptional case, with no claim to the other branch's main theorem. The accessible primary paper by Berczes, Evertse and Gyory (2013), Proposition 3.10 proof, supplies an explicit rational specialization of Yu with a smaller constant than the older draft. Its statement and hypotheses will be checked directly. This adjustment introduces no conjectural assumption and preserves a distinct deliverable.

## Final identifier coordination

The last live audit detected a concurrent T5 namespace collision with the
moving-prime branch. The final rank-one records on this branch are T1.24,
T1.25, T1.26 under the existing T1 group; provisional T5 registrations were
withdrawn. W4.2--W4.5 are unchanged. The migration preserves the proofs and
all pre-existing main records and is documented in the final handoff.
