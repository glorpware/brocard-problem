# R1 research closeout — 2026-12-09

Branch: research/R1-polynomial-local-blindness.
This closeout covers all four substantive research commits on the reserved
branch. All the R1 results discussed here are unconditional; ordinary abc
remains the project's working hypothesis but is not used by these proofs.
No novelty claim or resolution of the Brocard–Ramanujan conjecture is made.

## History and scope

The initial branch was published at unchanged main commit
0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d before the research changes.

| Commit | Research stage |
| --- | --- |
| [55e49e8](https://github.com/glorpware/brocard-problem/commit/55e49e8347db143f51551d74547a7d47cdb34fc2) | Fixed-polynomial classification and cutoffs |
| [d9902ae](https://github.com/glorpware/brocard-problem/commit/d9902aed8f287facc6158dbacf599b65636e2479) | Varying probes, finite precision, coupled systems |
| [4e27f50](https://github.com/glorpware/brocard-problem/commit/4e27f503644d4a06028c90383067ee83cb625b68) | Global squareclasses and exact-cofactor sharing |
| [a61f44f](https://github.com/glorpware/brocard-problem/commit/a61f44fe2b79818c1eae84baf3e1c163cbc2b48f) | Character cores, cofactor averaging, auxiliary quartic sieve |

The pre-closeout tree is four commits ahead of the reservation and has
40 changed files. Main advanced independently during the research; this
closeout neither merges from nor modifies main. Research sources, scripts,
certificates, review records and draft Lean helpers are already in the
branch history. This final commit adds closeout documentation and digest
maintenance. See [the closeout certificate](certificates/r1-closeout.json).

## Consolidated mathematical results

A congruence candidate is an integer m≥2 with n! dividing m²−1,
and its exact quotient is Q=(m²−1)/n!. Brocard's problem is Q=1.

### 1. Local square classification

[R1.13–R1.17](../branches/R-polynomial-local-blindness.md) classify
the fixed integer polynomials F for which all congruence candidates
eventually give a square F(m) in every Z_p with p≤n. Apart from F=0,
the endpoint vanishing orders at ±1 must be even and their first
nonzero Taylor coefficients must be positive integer squares.
The proof gives effective factorial-valuation cutoffs, a constructive
fixed-prime converse, and sharp primitive affine cutoffs. The original
four-consecutive-factor probe 4m+5 has exact eventual cutoff 9 (R1.9).

### 2. Varying and coupled probes

[R1.18–R1.22](../branches/R-index-dependent-probes.md) extend the
affine cutoff to nonprimitive slopes, give a finite local decision
precision using the square-free part and a Bézout constant, and prove
a lifting criterion for square coupled systems with nonsingular
integral endpoint solutions.

For n≥12, write q_n for the least prime >n/3. Every polynomial with
positive nonzero square endpoint values u²,v² passes the universal
local tests when max(u,v)<q_n, regardless of its degree or dependence
on n. This is a sharp uniform sufficient threshold, not a necessary
condition for an individual polynomial. A detecting affine example
occurs at max(u,v)=q_n, and the least coefficient l1 norm of a failing
polynomial in this class is q_n². In particular the probes
H_a=a²+2am+1 pass for 2≤a≤q_n−2; at a=q_n−1 a congruence candidate
fails. Later isolated passing offsets are not ruled out.

### 3. Global arithmetic of the shifted gaps

[R1.23–R1.28](../branches/R-global-shift-squareclasses.md) show that
for those offsets G_a=gcd(m+a,a²−1) is the complete small-prime
part of m+a, and G_a²=gcd(H_a,n!)=gcd(H_a,m²−1) is the complete
small-prime part of H_a. The rough part H_a/G_a² is greater than 1.
When H_a is an integer square the associated factor pair of Qn!/4
has gcd exactly G_a.

Let I={2,...,q_n−2}, v=|I|, and nu=v−#{sf(a):a∈I}, where sf
is the squarefree part of a positive integer. The height argument
forces at least nu nonsquare probes. Distinct probes can share
at most one rough prime, with each such prime in at most two
probes. The possible sharing graph Γ(n,Q) uses an edge label
p>n satisfying ab=1 mod p and 4Qn!=(a−b)² mod p.
An actual edge must also satisfy the appropriate sign of m.
Its matching number bounds the number of row dependencies.
A fixed-index CRT argument shows density-one full squareclass
rank among sufficiently large lifts in every root class.

### 4. Character cores and the auxiliary quartic sieve

[R1.29–R1.34](../branches/R-shift-core-and-quartic-sieve.md) strengthen
the preceding results. The squarefree parts D_a of H_a are n-rough
local squares. If D_a>1 then D_a>n² by quadratic reciprocity and
pigeonhole. The cubefree-modulus least-nonresidue bound further
gives D_a>n^6 for sufficiently large n. Thus a nonzero relation
among nonsquare probes must be supported in the 2-core of the
sharing graph, eventually in its 4-core. The resulting unconditional
asymptotic lower bound for squareclass rank is

    r ≥ (4(1−6/pi²)/15 − o(1)) n.

Its coefficient is about 0.10455277. The character-incidence matrix
gives an additional kernel test even for graphs containing cycles.

A separate arithmetic averaging theorem over full cofactor periods
gives expected edge count asymptotic to n/(18 log n) and a proportion
of cyclic graphs tending to zero. This does not establish those
properties for the fixed cofactor Q=1.

For a prescribed a, existence of m²=Qn!+1 and H_a=z² is equivalent
to 4t(t+1)(t+a)(t+a+1)=a²Qn! with positive integer t. Modulo odd
primes not dividing a there is the corresponding joint solvability
equivalence. Auxiliary witnesses preserve local solvability of the
base equation but exclude the square probe. Fixed-parameter
Chebotarev gives Dirichlet densities 1/8, 1/4 or 0 according to the
base and positive-root probe square status, with no uniform bound
on the first witness prime.

## Evidence register

The registry adds exactly 22 claims R1.13–R1.34 and promotes the
preexisting R1.9 to derived. Their statuses are preserved:

| Status | Claims | Evidence |
| --- | --- | --- |
| derived | R1.9, R1.13–R1.16 | Written proofs with the first run's independent AI hostile-referee review |
| computed | R1.17, R1.22, R1.27, R1.28, R1.33, R1.34 | Two arithmetic methods over explicit finite domains |
| heuristic | R1.18–R1.21, R1.23–R1.26, R1.29–R1.32 | Written proofs, no independent hostile-referee review yet |
| formalized | none new | All four standalone Lean helper files remain draft |

No status is upgraded in this closeout. A human review is not claimed.

## Finite evidence

| Experiment | Recorded finite result |
| --- | --- |
| Fixed polynomial grid | 16,807 polynomials; 505 accepted nonzero, one zero, 16,301 explicit failures; 47 primitive affine probes |
| General affine grid | 3,549 index/probe pairs, 20,618 prime decisions, 5,269,324 residue evaluations; methods agree |
| Global shifted probes | n=12..30; 26,733 candidates, 195,730 probes, 26,732 full ranks, one square probe |
| Earlier sharing graph replay | n=12..600, 4,009,791 offset pairs, 1,441 edges in total |
| Extended graph/core replay | n=12..1800, 1,789 graphs, 11,276 edges, all forests, trivial character kernels |
| Auxiliary quartic sieve | all 541,918 offset/index pairs at n=12..1800 certified; maximum witness offset 887 within search width 1536 |

For the third experiment the lone square probe has n=13,
m=10119155201, a=3, Q=16444027613. It disproves unrestricted
full rank for every candidate in the stated domain, not a claim
of eventual full rank as n tends to infinity.

Together the last two experiments show conditional full rank
r=q_n−3 for any hypothetical positive Brown root at 12≤n≤1800.
P4 already excludes all those indices, and full rank is not a
contradiction. The sieve intentionally excludes only square
probes at primes where the base root congruence is soluble;
ordinary Brocard exclusion witnesses are not used in that step.

## Reproduction and final validation

From the repository root, with the project's pinned environment
for the initial Python suite:

~~~sh
python3 scripts/restore_db.py
uv sync
uv run --frozen python scripts/unit_shift/polynomial_probe_scan.py \
  --output /tmp/r1-polynomial-replay.json
cmp /tmp/r1-polynomial-replay.json docs/certificates/r1-polynomial-local-blindness.json
uv run --frozen python scripts/unit_shift/polynomial_probe_verify.py \
  docs/certificates/r1-polynomial-local-blindness.json
node scripts/unit_shift/affine_general_scan.mjs > /tmp/r1-affine-replay.json
cmp /tmp/r1-affine-replay.json docs/certificates/r1-affine-general.json
python3 scripts/unit_shift/shift_squareclasses.py > /tmp/r1-squareclasses-replay.json
sha256sum /tmp/r1-squareclasses-replay.json
node scripts/unit_shift/shift_core_scan.mjs > /tmp/r1-core-replay.json
cmp /tmp/r1-core-replay.json docs/certificates/r1-shift-core-scan.json
~~~

The expected SHA-256 for the complete squareclass output is
0d22645fd580710edc5fc3d1940f8eec1a7622937acbae2e39fc8a4c156ea4ae.
The full graph and witness records are also reproducible using
the core scan's --records option; their compact-array digests
are in the committed summary.

The closeout replayed the general affine, global squareclass and
extended core/quartic scripts, using Python 3.13.5 or Node.js
22.16.0 as applicable. All three outputs match their committed
certificates or exact recorded output digest. Their source Git
blob IDs match the committed versions. The retained full core graph
and witness record arrays were rehashed. Both JavaScript scripts
passed node --check and the global squareclass Python source passed
syntax compilation.

The first run's historical validation record (75 Python tests passed,
Ruff and mypy passed, checker zero errors/warnings, and an independent
certificate replay) remains at
[the initial validation certificate](certificates/r1-validation.json).
Those full-suite checks have not been repeated at the final head.

Targeted registry validation checked all 691 claim IDs and parent
references, dependency and evidence references, unique keys, status
evidence requirements, and byte-identical regeneration of the claim
index and registered Lean import/audit lists using the renderer's
logic. The AI digest exceeded the checker cap (4,173 versus 4,096
UTF-8 bytes); the R1 entry was compressed to a reference to its node
digest, with the underlying details retained. The corrected digest
has 4,069 bytes and preserves all required claim/status entries.
The node digest sizes and inspected R1 headers were checked.
This is targeted connector-based validation, not an execution of
the repository's full scripts/check.py.

The four standalone auxiliary Lean files remain drafts. The first
run's pinned build failed because compiled Mathlib modules were
unavailable after cache preparation hit disk capacity. This closeout
did not have the full local checkout, pinned Lean/Mathlib or a separate
subagent facility. No successful new Lean build, axiom audit,
full test suite or independent mathematical review is claimed.
Re-run the project's checker, tests, formatter and type checker
from a full checkout; build and audit with the pinned toolchain
and independently review the written proofs before any promotion.
Large deterministic intermediate outputs are reproducible and
are not separate committed deliverables.

## Conclusion and stopping point

This exploration classifies an obstruction to fixed and small
varying local-square tests, and turns exact shifted-gap prime
support into global rank and finite character constraints.
It does not prove that a new Brown root must have an integer-square
probe or a squareclass relation. A high rank is compatible with
the known necessary conditions; increasing the rank lower bound
alone does not close the conjecture. The fixed-Q=1 graph sparsity
question and a necessary global rank defect remain open.
The ordinary abc hypothesis does not provide a numerical
constant sufficient to bridge this gap.

The research is closed out at this point, with the evidence
levels intact. Future continuation should prioritize independent
review of R1.18–R1.21, R1.23–R1.26 and R1.29–R1.32, formal
verification where feasible, and a genuinely independent global
upper bound on rank under Q=1, rather than treating an averaged
cofactor law or a finite conditional result as a proof of
Brocard's conjecture.

## Detailed run records

- [Fixed-polynomial research record](research-R1-2026-12-09.md)
- [Index-dependent research record](research-R1-continuation-2026-12-09.md)
- [Global squareclass research record](research-R1-squareclasses-2026-12-09.md)
- [Core and quartic research record](research-R1-cores-2026-12-09.md)
- [First independent review](reviews/R1-polynomial-local-blindness.md)
- [Lean verification blocker transcript](reviews/R1-lean-auxiliary-build.txt)
