# Final handoff: Brown packing r4

2026-12-11. Repository glorpware/brocard-problem.
Dedicated ref research/chatgpt-brown-packing-20261210-r4.
Final closeout parent 059e22bc2425b3e0a7e0e3942df4ca973af9d8e1,
verified from the live ref; base of the original investigation
1b9187c444631a7887f18b80a284ffe490832830. No merge requested.

## 1. Results, scope, status

All listed mathematical deductions use unconditional inputs only.
The strongest unrestricted bound defended on this ref remains
B(X)=O((1+log X)^3). This does not imply finiteness and is not
a claim of historical priority or external publication.

| Result | Source | Evidence |
| --- | --- | --- |
| Brown short-window bound <=4 log N for H<=N/(10 log(2N)), N>=64; explicit cubic-log global sum | branches/C-brown-index-count-r4.md | C9.1-C9.3, independently AI-refereed written proofs (derived) |
| Fixed-polynomial O(log^3 X), repeated roots and bad primes retained | branches/C-polynomial-factorial-count-r4.md | C9.4-C9.5, independently AI-refereed written proofs (derived) |
| Auxiliary gcd-square Lean identity | lean/Brocard/Analytic/FactorialPairGcdR4.lean | C9.6 uncompiled draft |
| Fixed-n positive-only external certificate, density 1/8 for each d, <=omega(D)+1 rows, coarse effective horizon | docs/research/brown-positive-external-prime-sieve.md | Author-checked written proof; independent review pending |
| Fixed nonsplit P: O(log X), no simple fixed root in some Frobenius class implies finiteness | docs/research/polynomial-nonsplit-log-count.md | Author-checked; independent review pending |
| Combined internal/external rows: <=k_n+1 external rows, one-row density 2^(-k_n-3) at fixed nonsolution | docs/research/brown-internal-external-character-sieve.md | Author-checked; independent review pending |
| Repeated-root P: O(log^3 X/(log log X)^2); upper-square Brown subclass coefficient 16+o(1) | docs/research/polynomial-repeated-root-loglog-count.md | Author-checked; independent review pending |
| Exact rational local-realizability equivalence, singular external row and denominator barrier | docs/research/brown-local-global-boundary.md | Author-checked; independent review pending |
| Internal nullity census through 10000 and direct modular lifts | docs/data/brown-r4-final-validation.json | Two arithmetic modes and exact finite diagnostics; no new registered computed status |

The original r4 commit 171605174f104ee1765bc6abac8d7850756c720a
contains the independently reviewed C9 claims and its own validation
record (project checker 0 errors/0 warnings; 42 relevant tooling tests;
11,492,328 exact assertions in a separately implemented finite verifier).
The subsequent commit 032e399e208e48affb2fa2dcf7a24856374ce21d contains
external-positive and nonsplit counting extensions. Commit
059e22bc2425b3e0a7e0e3942df4ca973af9d8e1 contains the combined sieve
and repeated-root extension. The final closeout adds only new files.
Do not promote the subsequent written claims on the strength of the
earlier independent review, which covered only the original manuscripts.

The requested initial checkpoint 9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495
was unavailable in the original run; no ancestry to it was claimed.
The default-branch fallback 1b9187c444631a7887f18b80a284ffe490832830
was verified and used. See brown-packing-r4-handoff.md for original
missing-claim and attachment details. No missing reference claim
is silently adopted. Main has not been modified.

## 2. Dependencies and possible integration conflicts

The final live branch inventory was read before edits. In particular:
r2 at fb4cb04c43ca25823d79d5507b01c120f4fb5070 adds projective
count extensions; r3 at 4e4b8d920ebc69671c33008bf418aad49f874723
adds gap-weighted leading-constant and nonsplit count refinements;
review2 at 5c6bbe13bd2a76f18595ad8d374b1b3c29bcd778 adds weighted
sliding windows and stable valuation counts; unsuffixed at
8fd75043e968cec1a9997d425253ea92f82d19dd adds variable-modulus packing.
Pell exact dilation at 9bb66d2abdf7efccccdabe74ffc4e4f6a35cdc68
adds external conductor results. Comparisons of the updated heads
were checked for changed paths. The original C9 work and several
counting extensions overlap mathematically across independent
branches. This handoff is not an integration or conflict-resolution
commit, does not claim that those other proofs have passed review,
and makes no priority claim. An integrator should consolidate
equivalent lemmas before assigning additional shared claim IDs.
The new rational local-realizability result uses neither sibling
proofs nor unregistered claims about class-number distributions.

## 3. Actual verification in the final session

- Two C++ arithmetic modes, 4<=n<=10000, 9997 rows, exact CSV match.
  Nullity histogram {0:9975,1:22}; last nonzero at 474.
- Direct modular lifting at n=8..50 for all 8862 squarefree
  allocations: 113812 internal and 52908 external comparisons pass.
- Exact rational n=8 illustration: norm identity, local precision
  3 at 2,3,5,7, real 0<z-1<10^-6, equal reduced denominators
  and strict denominator lower bound checked.
- The two new program blobs were uploaded with hashes equal to
  the executed local sources. The remote commit is constructed
  from the verified parent tree without changing existing files.
- Previous finite replay records remain available at
  docs/data/brown-positive-prime-sieve-summary.json and
  docs/data/brown-internal-external-summary.json. They are inherited
  receipts from earlier rounds, not re-executed in this final round.

No independent researcher/subagent tool, authenticated full shell
checkout, full owner workspace, Lean or Lake binary is available
in this final continuation. A GitHub writable integration is
available. No full project checker, Python project suite, pinned
Lean build or axiom audit was performed for this final file set.
The registry and generated indexes/imports are deliberately unchanged;
unreviewed results remain research drafts rather than derived or
formalized claims. The standalone auxiliary algebra draft is not
imported into Brocard.lean. These are explicit remaining verification
tasks for integration, not failures of a claimed successful build.

## 4. Strongest remaining obstruction and next research obligation

For a hypothetical Brown solution, put d=sf((m+1)/2). The internal
homogeneous kernel U_n contains its bit vector. If U_n=0 eventually,
all sufficiently large solutions have (m+1)/2 a square; the reviewed
cubic-log result would then combine with the provisional repeated-root
loglog-saving estimate. However, the last nonzero finite case at 474
does not prove eventual vanishing, and even the improved count is
compatible with infinitely many very sparse indices.

The final rational local-global result identifies the exact failure
of an attempted local-only closure: every d surviving the finite
specified local conditions can be realized by rational conic points
with arbitrary internal precision and arbitrarily accurate real
factorial height, while the reduced denominator is forced to grow.
For exact multiplier z=1 the original problem returns. An argument
must exploit the missing global integrality/height condition,
an independent pointwise certificate covering the actual factorial
index, or another implication not contained in finite local
realizability. The fixed-n Chebotarev density is conditional on
nonsquareness of F+1 and cannot prove that premise uniformly.

The final deliverable is the dedicated branch tip (with SHA and
live-ref readback in the conversation). No merge, external paper,
new Brown finite search coverage, proof of unconditional finiteness,
exact classification, or improved unrestricted exponent is claimed.
