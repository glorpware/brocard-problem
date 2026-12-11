# Research reservation: exact internal valuations in Pell square dilations

## Question and payoff

For n >= 4, write n! = D s^2 with D squarefree. Determine necessary and sufficient conditions for positive integers r,t satisfying

    r(r+1) = (n!/4)t^2,  gcd(t,n!) = 1.

Equivalently, determine whether a positive norm-one unit x+y sqrt(D) has y=s t with every prime valuation at p<=n equal to that of s. An incompatibility excludes the original factorial equation at that n. Compatibility should identify an infinite family of exact-valuation dilations; it does not imply t=1.

The intended deliverable is a complete existence criterion, including the primes in (n/2,n] whose target coefficient valuation is zero, together with an exact parametrization of admissible Pell exponents and an independent conductor/class-number formulation. Test whether the positive-depth signature plus a terminal-prime condition is sufficient, and identify the exact point where factorial height remains necessary.

## Closest existing claims

- A6.48: exact Pell coefficient signatures for a selected nonempty set of primes dividing s, with the minimal compatible exponent.
- A6.49: mixed-conductor class-number obstruction for positive target depths.
- R4.12: infinitely many exact-valuation square dilations after a seed has been supplied; includes a nonsolution seed at n=10.
- R4.10–R4.11: the two global sign patterns and whole-block factor capacity.

The new question concerns seed existence and all factorial primes, including zero target depths. It is not a repeat of propagation from a given seed, or of capacity tests on partial sign patterns.

## Intended first test and research sequence

1. Test n=8,9, where D=70 and the fundamental unit is 251+30 sqrt(70): the coefficient has a terminal factor 5, suggesting that every coprime-multiplier dilation is impossible. Replay n=4,5,7 and the known seed at n=10 as positive controls.
2. Derive the full exponent criterion, carefully treating the prime 2, zero depths, nonfundamental units, and the direction of the converse.
3. Check whether H(p s)=H(s) for every p<=n, with H(f)=h^+(4 D f^2), is an equivalent conductor criterion, including p not dividing s but ramified in D.
4. Read the relevant primary literature; compare exact direct Pell recurrences with an independently implemented conductor/rank calculation on a modest stated range.
5. Obtain an independent hostile proof review. Register only claims supported by their recorded evidence. Supply Lean source for a tractable algebraic implication and report compilation/axiom status accurately.

## Coordination and environment

Base: current main 1b9187c444631a7887f18b80a284ffe490832830. Before reservation, the live GitHub branch listing contained only main; no open pull requests or issues were returned. The required repository AGENTS.md, README.md, ai/DIGEST.md, proof tree, relevant A6/R4 notes and claim records were read. The referenced external ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md are not available in this environment; repository evidence conventions remain applicable.

An isolated sparse checkout has been reconstructed from the exact GitHub main commit and tree, checking its object hashes. Ordinary Git transport lacks credentials, while the authorized GitHub connector has read/write access. Commits will be published through that connector and their branch heads verified. Main will remain unchanged.

This first commit is a reservation and test plan, as requested by the owner; it registers no theorem. Refresh active branches and read nearby reservations immediately after publishing and again before assigning claim IDs.
