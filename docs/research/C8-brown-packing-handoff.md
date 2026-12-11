# Brown index counting: research handoff

## Result and evidence status

For every real \(X\ge1\), the independently AI-reviewed written proof establishes

\[
B(X)=\#\{1\le n\le X:n!+1\text{ is a square}\}
\ll(1+\log X)^3
\]

unconditionally. Its explicit local form is: for integers \(N\ge64\) and
\(0\le H\le N/(10\log(2N))\), the closed interval \([N,N+H]\) contains at most
\(4\log N\) Brown indices. The [complete proof](../../branches/C-brown-index-count-r2.md)
includes an explicit global polynomial in \(\lfloor\log_2 X\rfloor\).
No abc, GRH, announcement, finite-search extension, or unavailable checkpoint
claim is an input.

The separate [polynomial proof](../../branches/C-polynomial-factorial-count-r2.md)
establishes the same order for every fixed integral polynomial \(P\) of
degree at least two and fixed nonzero integral \(s\) in \(P(x)=s n!\),
with integer \(x\). It includes repeated roots, nonmonic polynomials,
exceptional primes, and either sign of \(x\) or \(s\).
A fixed-denominator reduction extends it to fixed rational \(P,s\) and
rational \(x\). All implicit constants depend on the fixed equation.

| Claim | Result | Evidence status |
| --- | --- | --- |
| C8.1 | Complete prime-power intersections and nonzero square-gcd residual | `derived`; independent hostile AI review |
| C8.2 | Sharp weighted sign bound, including odd-cardinality improvement | `derived`; hostile AI review and separate packing derivation |
| C8.3 | Explicit Brown window estimate and cubic logarithmic count | `derived`; independent hostile AI review |
| C8.4 | Infinite cubic-logarithmic set satisfying all scalar window estimates | `derived`; independent hostile AI review |
| C8.5 | Integer square-gcd Lean kernel | `heuristic`, Lean state `draft`; build and audit unavailable |
| C7.1 | Root labels with multiplicities and fixed bad-prime losses | `derived`; independent polynomial referee |
| C7.2 | Fixed integral polynomial-factorial count | `derived`; independent polynomial referee |
| C7.3 | Fixed rational data and rational-variable reduction | `derived`; separate review of the implication from C7.2 |

C8 and C7 are organizing records and retain `heuristic` status.
Here `derived` means a written deduction that passed independent hostile
review under the project's rules. Authors and reviewers are AI agents.
No human review, journal acceptance, comprehensive priority certification,
or new machine-verified theorem is claimed.

## Base, ancestry and provenance

- Repository: `glorpware/brocard-problem`.
- Branch: `research/chatgpt-brown-packing-20261210-r2`.
- Base SHA: `1b9187c444631a7887f18b80a284ffe490832830`.
- Base tree: `28983856e8e79864e2f0d87906ee303d082375ba`.
- Requested checkpoint: `9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495`
  on `research/factorial-pell-surfaces`.

Live GitHub metadata identified `main` as the default branch. Branch
and Git-commit reads returned the selected base and tree; the authorized
local shallow checkout matched both. The checkpoint's ref, commit object,
and comparison with this base returned 404 through GitHub. Its object
was also absent from the inspected authorized local Git checkouts.
**No ancestry from the checkpoint was established.** The research brief's
expressly authorized default-branch fallback was used.

The unsuffixed branch already existed. The `-r2` name was collision-checked
and reserved on GitHub at the base before edits. The fresh checkout
`/workspace/scratch/321bf81ae778/brown-packing` was created using
`git worktree add -b "$branch" "$workdir" "$base_sha"`.
[The provenance JSON](../data/C8-provenance.json) retains the initial and
later live research-ref inventories. Other branches were observed
separately and were not merged into this baseline.

Both attachments were read: `Pasted text.txt`
(`libfile_d7d92c229e848191a453dd27f22909ad`) and `Pasted text(1).txt`
(`libfile_f11e45db813c81918a0bee90ac402fd4`). They supplied identical
research briefs, attributed as conversation input. They suffice to
reconstruct the proposed argument but do not authenticate other claims
from the unavailable checkpoint.

`AGENTS.md`, `README.md`, `ai/DIGEST.md`, `claims.sql` and the relevant
analytic proofs were read. At this base, `docs/fable/PACK.md`, both
candidate counting notes, and all four named analytic Lean modules were
absent. They were not represented as already registered or built.
The provenance JSON lists the missing checkpoint claims, including
C5.10–11, B8.32–33, N4.67–69, later I3/R4 claims, and P2.2.
They were not imported or used without authoritative proofs.
C5.1, C5.6–8 and P2.1 were present.

The base had 1,296 claims and 1,533 edges; the final register has
1,306 claims and 1,538 edges. C8/C7 avoid reusing missing checkpoint
identifiers. Claims, reviews, sources, computations and dependencies
were recorded through the project CLI. `INDEX.md`, `lean/Brocard.lean`
and `lean/Audit.lean` were regenerated, and applicable digests and
overview links updated. No existing compact pack was available to refresh.

## Independent review and strongest objections

The first wave had three workers and one coordinator, all on the same
verified baseline. The arithmetic worker received its isolated brief
without the proposed bound or proof sketch and derived the signed
intersection formulas and square-gcd residual independently.
The packing worker received the weighted-vector problem and conditional
window estimates. The literature/scope worker checked the published
benchmark and polynomial obstructions.

A fresh hostile referee read the integrated Brown manuscript and inputs
before seeing other workers' reports or verdicts. A separate fresh
referee reconstructed the polynomial proof. The rational reduction was
then reviewed separately with C7.2 explicitly assumed.

- [Arithmetic derivation and independent finite replay](C8-independent-arithmetic.md).
- [Brown hostile review and separate C7.3 review](C8-independent-review.md).
- [Polynomial hostile review](C7-independent-review.md).

The referees confirmed these final manuscript SHA-256 hashes:

| Manuscript | SHA-256 |
| --- | --- |
| `branches/C-brown-index-count-r2.md` | `9340e92421626d20dd687be8ad08dc892fe426420c814aab213aaa0c366617d8` |
| `branches/C-polynomial-factorial-count-r2.md` | `f16ebe43a7387b41f3c2b8a005062e3519b213272621392315c1ae5478d3cc78` |

The strongest Brown objection concerned orienting roots while preserving
the pair bound. The proof first chooses the actual signed representative
\(x_i\in\{a_i,-a_i-1\}\) with the entire dyadic power dividing \(x_i\),
then proves the difference estimate for those representatives. It never
flips a previously estimated vector without rechecking the inner products.
The bound \(|x_i|\le2\sqrt{i!/4}\) covers both signs. Distinct indices
have distinct roots, so the divisor-bearing difference is nonzero.
The resulting error is exactly \(H\log(2N)+4\log2\).

Different roots can give identical assignment rows in a wider window:
indices 5 and 7 at core \(5!/4=30\) are an explicit example. The proof
does not assume that encoding is injective. It also avoids the false
dyadic assertion that the original square roots must be \(\pm1\) modulo
the entire factorial power of two. Empty families, singleton windows,
closed endpoints, integer block lengths and final remainders were checked.

For general polynomials, at most \(d\) roots modulo every prime power
would be false: \(x^2\) has a growing number of roots. Discarding exceptional
primes can lose linear-in-\(N\) factorial weight, the same scale as the
needed gain. C7.1 retains actual integral \(p\)-adic roots with multiplicities
and a fixed per-pair loss \(L_p\), whose weighted sum is fixed.
C7.2 groups at one good prime and compares the valuation and archimedean
bounds of an integer Vandermonde product. A polynomial with one distinct
root has zero gain and instead gets a separate Bertrand-prime valuation
contradiction.

## Primary literature and limits of the search

[Bui, Pratt and Zaharescu](https://doi.org/10.1016/j.aim.2023.109021),
*Power savings for counting solutions to polynomial-factorial equations*,
*Advances in Mathematics* 422 (2023), 109021, was checked in the primary
journal manuscript and authors' arXiv version. For fixed integral \(P\)
of degree at least two and fixed nonzero integral \(s\), Theorem 1.1
gives \(O_{P,s}(N^{33/34})\) eligible indices in \([N,2N)\).
Remark 1.4 gives exponent \(12\sqrt2-16+\varepsilon\). Squarefreeness
and irreducibility are not required. The Brown specialization is
\(P(x)=x^2-1,s=1\).

[Gallagher, *A larger sieve*](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf),
*Acta Arithmetica* 18 (1971), 77–81, Theorem 1, already permits prime-power
moduli with von Mangoldt weights. Summing them through \(p^{v_p(T)}\)
gives \(v_p(T)\log p\). The Brown proof is a concrete weighted packing
form of this mechanism; prime-power weighting is not claimed as new.
[Conrad, *Hensel's Lemma*, Theorem 4.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf)
supplies the strict derivative criterion and exact displacement used in C7.1.

Later primary sources checked include
[Novaković, *A note on some polynomial-factorial Diophantine equations*,
Glasnik Matematički 60(80) (2025), 21–38](https://hrcak.srce.hr/file/480955)
and [Naciri, *On the Brocard–Ramanujan equation with 7-free integers and
prime powers*, Integers 25 (2025), A71](https://math.colgate.edu/~integers/z71/z71.pdf).
The first has conditional general finiteness results under abc; the
second treats restrictions on a neighboring factor. These do not supply
an unrestricted unconditional classification. This establishes comparison
with the cited results, not exhaustive priority or a claim that no
stronger result exists.

## Reproducible finite diagnostics

These check implementation and edge cases. They do not prove the infinite
theorems or extend the Brown search range.

| Diagnostic | Range and result |
| --- | --- |
| Complete assignments | Moduli 2–128, signed roots \(-64,\ldots,64\), distinct positive consecutive products: 26,786 pairs, no failures |
| Square-gcd residual | Positive roots 1–200, 651 integral ratios, all four signs: 2,604 pairs, no failures |
| Integer margin reductions | \(64\le N\le100000\): 99,937 cases, no failures |
| Congruence traps | \(x^2\) at \(p=2,3,5,7\), exponents 1–6: 24 cases; \(x^2-1\) at \(2^e\), \(3\le e\le12\): 10 cases |
| Exceptional-prime local sample | \(P=(2x-1)^2(3x+1)\), \(-500\le x\le500\), primes 2,3,5,7: high-valuation counts 8,12,8,286 |
| Synthetic packing | 66,024 subsets; 66 satisfy the strict packing premise; 9 equality examples for \(K=2,\ldots,10\); empty/singleton cases |
| Integer covers | Dyadic exponents 6–24: 19 full and 94 truncated covers; 2,063 and 2,156 block endpoint pairs |

The producer uses direct root-product enumeration and factorization.
Independent replay uses unitary-divisor/CRT lifts and ratio/discriminant
reconstruction, without importing the producer. Both produce assignment
stream hash `149c8e0706522fba74e4f4816d2d1e4a66e0378a9b03019a6dfaedc2ff26e140`.
The packing script uses exact fractions and rational logarithm bounds;
it inspects block endpoints, not every covered integer.
The coordinator replayed the packing script. During final integration,
the independent arithmetic worker ran all three programs and confirmed
their saved JSON outputs byte for byte.

| Program | SHA-256 |
| --- | --- |
| `check_brown_assignments.py` | `652531131456270b1ab4f44570287d640fe6f48c1bdd679bf6c746016936cc37` |
| `replay_brown_assignments.py` | `be94f72b97d6be4547ebcc11112d5f6437197549be89bbc23df5446e1b54ea58` |
| `verify_c8_brown_packing.py` | `e939785359780fd5d8fdbb7d559a61a7117ef2f00f62c4062774ec522b34375b` |

Outputs: [arithmetic](../data/C8-arithmetic-diagnostics.json),
[independent replay](../data/C8-arithmetic-replay.json),
[packing](../data/C8-packing-diagnostics.json).

## Verification environment and checks

The local checkout was initially sparse. Missing tracked sources, tests
and fixtures needed by the checks were restored from the exact base,
with each Git blob hash verified. Unchanged restored files are excluded
from the research diff. An initial full run had 36 failures due to
missing baseline fixtures; all 36 passed after restoration on focused
replay. No existing test or expectation was changed.

- Project checker: `python3 -I scripts/check.py` passed after integration,
  with **0 errors and 0 warnings**.
- Full test suite: **483 passed, 1 deselected, 1 warning in 63.26 seconds**
  after integration. The deselected test requires an external Lean toolchain.
  The warning is an external AnyIO pytest-plugin deprecation, not a test
  failure. Invocation: `PYTHONPATH=/workspace/scratch/321bf81ae778/testdeps:src
  python3 -m pytest -q` (on one shell line).
- Focused claim-tooling tests before integration: 52 passed.
- Research diagnostics: all three JSON outputs independently replayed exactly.
- Runtime: Python 3.12.16. The project requires Python >=3.14; that
  requirement was preserved. These results validate the available runtime,
  not a Python 3.14 environment.
- Lean pin: `leanprover/lean4:v4.24.0`; Mathlib commit
  `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. No Lean/Lake executable
  was available. Both `lake build Brocard` and `lake env lean Audit.lean`
  exited 127 (`lake: command not found`). No pinned build or declaration
  axiom audit succeeded.
  C8.5 remains draft; regenerated imports and audit entries are not
  compilation evidence. Existing formalized claims were not reverified.
- The owner's `~/workspace` instructions and workspace checker were
  unavailable. This is an isolated authorized checkout, not the owner's
  full workspace.

Reproduction from the repository root:

```sh
python3 scripts/restore_db.py
PYTHONPATH=src python3 -m brocard_tools.cli index
PYTHONPATH=src python3 -m brocard_tools.cli lean-files
python3 -I scripts/check.py
python3 scripts/arithmetic/check_brown_assignments.py
python3 scripts/arithmetic/replay_brown_assignments.py
python3 scripts/arithmetic/verify_c8_brown_packing.py
uv run pytest
uv run claims lean-verify
```

Restore the database only in a fresh checkout; do not replace existing
unexported work. The last two commands require the supported Python
environment and pinned Lean installation. In this session pytest 9.2.0
was installed outside the repository, with `PYTHONPATH` including that
location and `src`; its final result and exclusions are recorded above.

## Dependencies and remaining obstruction

| Conclusion | Registered dependencies | Additional mathematical input |
| --- | --- | --- |
| C8.3 | C8.1, C8.2 | Legendre valuations, height estimates, dyadic covering |
| C8.4 | C8.3 | Explicit floor-increment construction; no factorial realization |
| C7.2 | C7.1 | Integer Vandermonde, height bound, weighted Cauchy–Schwarz, Bertrand |
| C7.3 | C7.2 | Rational-root denominator bound and exact integral substitution |

For \(K=1\), Brown packing reduces to \(w_2\le M\), compatible with one
solution at any large scale. C8.4 constructs an infinite set of cubic
logarithmic size satisfying all the scalar window estimates. Those
inequalities alone cannot force finiteness or a smaller logarithmic exponent.

Finishing the conjecture still requires an eventual pointwise obstruction
and an overlapping verified finite range, or a further global theorem
forcing finitely many occupied windows. A Pell route must exclude the
exact prescribed coefficient, beyond a large unit order or sparse family.
None of these further implications is established here. The unavailable
adjacent-pair checkpoint and the interval between \(10^9\) and \(10^{15}\)
have not been silently classified.

## Publication scope

Only the reviewed file set is delivered to the dedicated branch.
The shell origin is the intended repository, but shell transport lacks
credentials. Publication uses the authorized writable GitHub integration:
create blobs and a tree based on the verified base tree, create a commit
with this base as parent, and advance only this branch with an expected-head
check. Delivery requires reading back the live ref and comparing its SHA
with the created commit; a local tracking ref alone is insufficient.

Merging, rewriting another branch, and publishing a paper are outside
the delivery. The verified remote branch and exact commit are returned
in the accompanying delivery message.
