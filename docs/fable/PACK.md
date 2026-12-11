# Brown-count research proof map

This scoped pack was created for
`research/chatgpt-brown-packing-20261210-r3`. No PACK.md was present at the
verified base `1b9187c444631a7887f18b80a284ffe490832830`; this file does not
reconstruct the absent checkpoint's full proof map. `claims.sql` and the
individual proof manuscripts are authoritative.

## The theorem

For natural logarithms and real X>=1, unconditionally

\[
B(X)=O((1+\log X)^3),\qquad
B(X)\le \frac{8}{3(\log2+\tfrac12\log3)^2}(\log X)^3+O((\log X)^2).
\]

For each fixed integral P of degree at least two and fixed nonzero integral
s, the number of indices n<=X for P(x)=s n!, x integral, is also
O_{P,s}((1+log X)^3). The results are `derived`, with independent AI
mathematical reviews. Neither uses the repository's conjectural hypotheses.

## Dependencies and verification scope

| Claim | Input or mechanism | Evidence |
|---|---|---|
| C5.40 | Signed quadratic identity; four intersections | Written review; three auxiliary Lean declarations |
| C5.41 | Weighted squared norm; parity | Written review; independent exact finite replay |
| C5.42 | Common N!/4, dyadic orientation, signed heights; C5.41 | Written review |
| C5.43 | C5.42; actual integer blocks and telescoping | Written review |
| C5.44 | Integral p-adic root balls; multiplicities; fixed bad-prime loss | Written review |
| C5.45 | Bertrand prime of factorial valuation one | Written review |
| C5.46 | C5.44/C5.45; Vandermonde; gain in one root class | Written review |
| C5.47 | Two exact independent finite implementations | Computed, explicitly bounded scope |
| C5.48 | C5.41–43; condition on the sign at 3 | Separate written review |
| C5.49 | C5.44 good-prime setup; every multiplicity >=2 | Separate written review |

C5.40 is an independent arithmetic cross-check, not a dependency of the
direct difference-divisibility argument in C5.42. C5.1 and Gallagher's
larger sieve are literature comparisons; the new manuscripts give their
counting deductions directly. The counting estimates are not Lean theorems.

## Boundaries of the result

The signed representatives must be distinct integers; the sign vectors
need not be distinct. Repeated polynomial roots require multiplicity-weighted
depths, not a bound of degree(P) on roots modulo every prime power. Removing
all bad-prime factorial powers loses too much; C5.44 keeps them with a fixed
total logarithmic loss. The one-distinct-root corollary requires degree>=2.

An infinite set can satisfy a polylogarithmic count. A pointwise obstruction,
largest-index bound, or incompatible lower growth theorem is still needed
for finiteness. The isolated Pell coefficient equality remains unresolved.
No finite Brown search was extended. Missing checkpoint claims are listed
in the provenance file and were not imported as verified statements.

## Files

- [Brown proof](../../branches/C-brown-index-count.md)
- [Polynomial proof](../../branches/C-polynomial-factorial-count.md)
- [Refinements](../../branches/C-brown-packing-refinements.md)
- [Finite checks](../../branches/C-brown-packing-checks.md)
- [Verification and provenance](../research/brown-packing-2026-12-10/verification.md)

The verification note records exact commands, manuscript hashes, reviewer
scopes, pinned toolchain and axiom results. It distinguishes finite tests
from all-range written deductions and from the narrower Lean statements.

## Continuation candidates (2026-12-11; not independently reviewed)

[Gap-weighted packing, Chebotarev gain, squarefree-neighbor exclusion and
Pell coefficient detection](../research/brown-packing-continuation-2026-12-11.md)
proposes a Brown coefficient 0.5327927838355... at cubic-logarithmic order,
a logarithmic count for non-split fixed polynomials, and a growing terminal
nonresidue obstruction for isolated Brown solutions. The proof candidates
and finite diagnostics await the project review and verification gates;
the C5.40–49 register and statuses above are unchanged.

## Final closeout candidates (2026-12-11; independent review pending)

[Closeout and verification](../research/brown-packing-closeout-2026-12-11.md):
terminal character constraints leave exponentially many locally admissible
large-squareclass assignments; an external-prime signature system gives an
exact fixed-index criterion and accepting-only contradiction certificates.
The ordinary separating basis spans all squareclasses; its quadratic prime
bound assumes Dirichlet GRH. A one-cofactor CRT recovery gives termination
without a Pell computation. Exact finite replay checks all 294 nonsolutions
through 300; neither the prime cutoff nor search coverage is extended.
The new written candidates and unbuilt auxiliary Lean draft await review.
Existing C5.40–49 registry and verification statuses remain unchanged.
