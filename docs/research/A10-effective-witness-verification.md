# Effective signed witnesses: verification and handoff

Date: 2026-12-10. Branch: `research/side-effective-signed-witness-exception`.
Base main: `1b9187c444631a7887f18b80a284ffe490832830`.
Pushed reservation: `7d5d36ab889cff7386bb6451ead51a7611a04158`.

## Result and scope

The [proof note](../../branches/A-effective-signed-witnesses.md) completes the
effectivity audit proposed by A10.92. For rational `0<epsilon<1/3`, put
`theta=epsilon^2/640`. Outside the at-most-one positive fundamental discriminant
violating Tatuzawa's weak all-conductor inequality, every nonspecial signed
offset has a raw prime witness

`q <= C_epsilon S(c)^(1/4) R(c)^epsilon`.

Here `R` is the odd radical of `c^2-1` and `S` its odd squarefree kernel.
The constant is effectively computable independently of knowing the exceptional
discriminant. Its numerical value has **not** been evaluated. The proof uses
published unconditional inputs; no abc, GRH or December 2026 announcement is
an additional hypothesis.

The key change to the old sketch is to retain the absolute Burgess tail in the
single positive-character residue. No lower bound for an L-value is used at
that intermediate step. The specialized Euler quotient cancels at every
unramified non-witness prime, and `D<=W<=64S<=8f` permits the improved exponent
budget. Tatuzawa's Theorem 1 is then needed only at the final comparison.
An explicit divisor bound and a terminating finite search handle bounded
conductors without an oracle identifying the exceptional character.

The exceptional offsets form one precisely counted Pell fibre. For actual
`n!+1=m^2`, `m=w^2+s`, `n>=32`, `2<=s<n`, there is an effectively computable
threshold beyond which all configurations must use at most **one odd prime
parameter** `p`, with `s=p+1`. This parameter, if it exists, allows only
`p+2<=n<=2p-1`. One prime parameter is not one factorial index. A10.95 also
requires `p+2` to be squarefree. The proof does not bound the unknown prime.

The primary remaining question is whether the possible weak exceptional
character can occur in this prime family, or whether additional factorial
conditions exclude its parameter. Evaluating a practical numerical analytic
threshold is separate work. No unrestricted Brocard classification is claimed.

## Claims and evidence levels

| Claim | Status | Evidence |
| --- | --- | --- |
| A10.97 | published | Tatuzawa Theorem 1 and equation (3), original pages read |
| A10.98 | derived | Effective no-witness residue estimate; independent AI hostile review |
| A10.99 | derived | One-discriminant effective witness bound; independent AI hostile review |
| A10.100 | derived | Exact Pell counts, sharp maximum and prime injectivity; two independent elementary reviews |
| A10.101 | derived | Lower restrictions on an actual weak exception; two independent elementary reviews |
| A10.102 | derived | Effective offset windows and one possible prime parameter; reviews in the stated scopes |
| A10.103 | computed | Exact finite comparisons with distinct methods and deterministic retained outputs |
| A10.104 | heuristic, Lean draft | Elementary identity inspected; source unbuilt |
| A10.92 | promoted to derived | Complete replacement proof A10.98–100; fresh independent hostile review |
| A10.95 | promoted to derived | Independent review of its original universal proof; additional exact replay |

Only the existing claim rows A10.92 and A10.95 changed. Their original sources
remain recorded. A10.92's superseded dependencies on the old effectivity sketch
were replaced by A10.99 and A10.100. Other unreviewed deductions in A10.87–96
retain their previous status. No claim was promoted to `formalized`.

## Independent review and provenance

- [Full hostile review](A10-effective-witness-hostile-review.md): the
  `prepare_checkout` subagent had not developed the mathematics. It read the
  completed proof, Pollack's relevant sections and Tatuzawa's original page
  images. It passed A10.97–102, the A10.92 replacement, the separate A10.95
  proof and the finite A10.103 audit. It inspected A10.104 algebraically and
  explicitly did not claim a Lean build.
- [Secondary review](A10-effective-witness-secondary-review.md): the
  `map_open_questions` subagent independently reviewed the elementary
  A10.100–102. It requested the empty-window clarification, which was applied
  and checked. That reviewer had contributed to the analytic argument, so its
  A10.97–99 source audit is **not** counted as independent.
- The [exact reviewed snapshot](A10-effective-witness-reviewed-snapshot.md)
  retains the bytes identified by both reviews. It records the pre-review
  editorial state. Its [Pollack reference](../../branches/A-pollack-witnesses.md) is relative to the original branch folder. The canonical branch note subsequently changed only its
  review-status paragraph and finite-audit scope description.

All reviews are AI reviews within this research session, not human peer review
or formal proof-assistant verification. The full reviewer also replayed the
final integrated checker after its conductor and parameter-ledger additions.

## Exact computation

The main checker is standard-library Python. The methods deliberately differ
at the uncertainty being tested:

| Domain | Comparison | Result |
| --- | --- | --- |
| 9,591 odd primes through 100,000 | SPF kernels versus trial division of the full product `p(p+2)` | Matching discriminants and injectivity |
| The same prime parameters | Continued-fraction unit versus exhaustive smaller positive `y` and integer-square tests | Every prime coordinate is fundamental; 7,192 squarefree companions |
| 60 squarefree `d<=100`, coordinates `2..10000` | Unit recurrence versus exhaustive integer-coordinate square tests | 93 matching positive Pell pairs; exact nonspecial counts |
| Every radius `2..10000` on that discriminant grid | Direct maximum versus the `d=3,d=15` formula | All finite comparisons agree |
| 1,214 eligible nonsquarefree companions | Local nonsquare and valuation construction versus direct polynomial root lifting | All excluded: 866 raw-prime and 348 square-factor witnesses; maximum modulus 44,123 |
| 19,998 signed offsets `2<=abs(c)<=10000` | Trial-factor conductor computation versus square-divisor removal and SPF support | `D<=W<=64S<=8f` throughout; all 10,000 even offsets satisfy `W=D` |
| `epsilon=1/8` parameter ledger | Exact rational arithmetic and integer comparisons | Positive exponent margin `1/20480`; displayed exception lower bounds agree |

A separate reviewer-written script enumerates **every** coordinate `2..100000`
without importing the main checker or using the unit recurrence to construct
its rows. Across 99,746 nonempty fibres it verifies the nonspecial count and
universal maximum at all 99,999 radius updates. At radius 100,000 the maximum is
13, attained at `d=3`; the `d=15` count is 10. It also checks all 9,591 odd prime
parameters in that range. These finite diagnostics support the separate
unbounded proofs; they do not prove those theorems by enumeration.

Both retained reports were reproduced byte for byte by the parent agent. The
full hostile reviewer independently replayed the final main script as well.

From the repository root:

```sh
python3 scripts/arithmetic/effective_signed_witness_audit.py > /tmp/A10-effective-signed-witness-audit.json
cmp docs/data/A10-effective-signed-witness-audit.json /tmp/A10-effective-signed-witness-audit.json
python3 scripts/arithmetic/effective_signed_witness_fibres_independent.py --limit 100000 > /tmp/A10-effective-signed-witness-fibres-independent.json
cmp docs/data/A10-effective-signed-witness-fibres-independent.json /tmp/A10-effective-signed-witness-fibres-independent.json
```

The reports preserve row-encoding rules and hashes. The main report includes
its own script's SHA-256. No factorial-root census, exceptional discriminant or
analytic constant was computed. An optional stronger local-margin control in
the script is a finite check, not a newly promoted universal claim.

### Failure controls retained

At `c=-8,q=3`, the primitive discriminants `-4,-7` both give value `-1`, but
the original radicands `-9,-7` give Legendre symbols `0,-1`. The joint primitive
conductor 28 misses the prime 3; the enlarged `f=168` excludes it. A positive
example is `c=19,q=3`, with radicands 18 and 20. Thus replacing the enlarged
support by only the primitive conductors would create false raw witnesses.

One discriminant is also not one general offset: `d=3` contains the coordinates
`2,7,26,97,...` and their negatives. Prime-parameter injectivity is a separate
theorem with an essential primality hypothesis.

## Artifact hashes

SHA-256 values of the retained exact artifacts:

| Artifact | SHA-256 |
| --- | --- |
| Main checker | `9d170744d1e132adc5d9beb9acaaf764d46ec4fa73ce945c0518de40bca0c419` |
| Main JSON | `dc79fc2792d074e925864f1c0a9d3823ee7b406dd9870ca550910db7f2879b51` |
| Independent fibre checker | `2298b31b6267c9241d068f56f18e09d7e4010a0f67dbade9bb52cfb28829bd51` |
| Independent fibre JSON | `f589b42f145d97dcf45f93f8e314711417faea21444f1e4d80b3bb9a89578593` |
| Full hostile review | `bf1405026a7263ff7fd3ce1520f1d903773e10fbe100e473e4756e0a8606f1be` |
| Secondary review | `88bc4601534e1e4d5842e90c6edfe5a2e83eb9760c4ec0058463a51828699f5e` |
| Reviewed proof snapshot | `81e787e943e205ebe3fcb497b323a865ce972937d5a8258a2ab622ca4d37beae` |

The scripts and JSON live in `scripts/arithmetic/` and `docs/data/` under the
names used in the commands above. The review reports preserve their original
scratch provenance; their retained repository copies are linked here.

The primary inputs were read directly: Pollack's author preprint,
SHA-256 `3f42d14d1a994c5089772d9d2d638dc4e6415ae71b9a75581a3f3c6f7c16c305`,
and Tatuzawa's original PDF,
SHA-256 `aa1a28543b33ee6d62962c04f11ede8e5b1142d536cf33becd3494bc13d3a433`.
Their theorem locators and links are in the proof note and claims database.
The PDFs are not redistributed in this branch.

## Repository checks and environment

The isolated sparse checkout was reconstructed from exact authenticated GitHub
trees and commits. Materialized base blobs were hash-checked. The current
registration was checked against **all nine unique live branch heads**
immediately before insertion; A10.97–104 were unused everywhere. The branch
list, heads and check time are retained in
[the coordination record](../data/A10-effective-witness-coordination.json).
The active mathematical plans were distinct from this effectivity question.

Targeted repository checks passed with Python 3.12.16:

- All 1,304 claims meet their recorded status requirements; the dependency
  graph has no cycle or missing claim reference.
- Existing evidence rows were preserved. Exactly eight new claims were added;
  only A10.92 and A10.95 changed among existing claim rows.
- The working database equals `claims.sql`. `INDEX.md`, `lean/Brocard.lean`
  and `lean/Audit.lean` exactly match the repository generators.
- Available digest files satisfy their size limits and status headers, and
  available branch translations satisfy the required statement/proof labels.
- Every registered branch path exists either in the unchanged base Git tree
  or among the materialized new files.
- A10.104's source matches its registered claim/declaration and contains no
  `sorry`; its Lean state remains `draft`.
- All artifact hashes in the table match their retained bytes. The diff has
  no whitespace findings except terminal blank lines preserved in the two exact
  review archives (the full review and reviewed snapshot); their bytes and
  recorded hashes are intentionally unchanged.

The resulting database has 1,304 claims, 1,425 sources, 450 reviews, 199
computations and 1,547 dependency edges. The principal generator checks can
be reproduced without a Lean build:

```sh
PYTHONPATH=src python3 - <<'PY'
from pathlib import Path
from brocard_tools import database as db, check
repo = Path.cwd()
c = db.connect(repo)
findings = []
for claim in db.list_claims(c):
    findings.extend(db.unmet_requirements(c, claim))
for gate in (check.check_generated, check.check_branches, check.check_digests):
    findings.extend(gate(c, repo))
findings.extend(check.check_working_copy(repo))
findings.extend(check._check_lean_claim(db.get_claim(c, 'A10.104'), repo / 'lean'))
assert not findings, findings
print('Targeted metadata and generator checks passed; no Lean build performed.')
PY
```

The pinned Python >=3.14 environment, Lean 4.24.0 and pinned Mathlib were not
available. The sparse checkout also omits unrelated source files. Therefore
no full-project gate, Ruff/mypy run, Lean build or Lean axiom audit is claimed.
The generated Lean import and audit declaration register the draft; generating
them is not compiling it. The external workspace rule files named by AGENTS.md
were absent, as recorded in the initial reservation.

## Integration

Keep this work on its research branch for owner review. Do not merge another
agent's branch or modify main. Concurrent branches also change shared generated
indexes and `claims.sql`; integrate claim/evidence records first and regenerate
the index and Lean root/audit from the combined database rather than replacing
those files wholesale. The unrelated pre-existing T5 registration collision
seen between two other branches is outside this branch's scope.

The earliest useful follow-up is to examine whether a positive fundamental
discriminant `D=4p(p+2)` with the existing close-window prime restrictions can
violate the weak Tatuzawa inequality, or whether the remaining factorial
conditions exclude its finite interval of possible indices. A separate effort
can instantiate the analytic constants and build the small Lean draft with the
pinned toolchain. Neither task has been represented as completed here.
