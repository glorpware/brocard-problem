# R3 research run: factorial root transport

Date: 2026-12-09. Branch: `research/R3-factorial-root-transport`.
Base: `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d` on `main`.

## Outcome

The finite four-step observation in R3.17 is reproducible with the exact
target-size condition and extends through target 137. Its unrestricted
extrapolation is false: the first failing target is 138, with anchor 80 and
first divisibility failure at 85. The explicit witness is separately checked
by Lean; the assertion that 138 is first is supported by two independent exact
computations of the full preceding range.

The research also gives a complete factorial-index lift recurrence, including
the exceptional transition at eight, and a general Lean theorem establishing
the soundness of an empty finite survivor certificate. The criterion keeps
completeness of the supplied candidate list explicit.

No result claims an unrestricted classification of Brocard indices. No
mathematical novelty claim is made. The complete recurrence and finite results
are unconditional; R3.27 alone explicitly assumes ordinary integer abc.

## Branch selection and reservation

The repository was cloned into an independent checkout. Its starting commit
was checked against the GitHub connection's `main` reference. The research
branch was created remotely at exactly that commit, before research files were
written, so the initial branch contained no new commit or file changes.

The review covered `README.md`, `AGENTS.md`, `INDEX.md`, the global and R3
digests, relevant claims and sources, the existing Lean transport statements,
the branch list, and open pull requests. No open pull request was returned.
Named branches already reserve Pell indices, cubic capacity, square cofactors,
exceptional lifting, dyadic correlations, kernel support, interval counts,
explicit abc classification, even products, Wilson windows, random splits,
integer shifts, logarithmic discrepancy, smooth bases, sieves, polynomial
local tests, and cross-field connections.

The broader `research/conditional-brocard-synthesis` branch was inspected
separately. Its R3.19–R3.24 concern prime-prefix roots, their abc scales, and
interval certificates. Accordingly this run concentrates on **factorial-index
transport, target-bounded candidate lifetimes, and the first failure of the
four-step pattern**. Its new claim identifiers start at R3.25. R3.27 is clearly
identified as formalization of an existing supporting abc inequality rather
than a separate analytic discovery.

A second branch check before publication observed the new elliptic-denominator
and gcd-spectrum topics and new commits on the random-split and polynomial-local
branches. Their scopes remain distinct; the R3 transport sections on both
updated branches match the base version byte-for-byte. The reference snapshots
and scope checks are archived in
[`r3-branch-reservation.json`](../evidence/r3-branch-reservation.json).

This was a tractable research choice because the repository already contained
local lift lemmas while the complete finite experiment had lost its scripts.
The investigation could either reproduce a useful finite claim or find a
specific defect or counterexample, with independently checkable outcomes.

The parent workspace files referenced by the repository's `AGENTS.md`,
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`, were not present
at those locations. The repository instructions, research guide, documented
evidence definitions, and claims-tool validation rules were followed. The
requirement for a pinned build and axiom audit before `formalized` status was
retained.

## Research and review roles

Three subagents contributed separate work:

| Role | Contribution |
| --- | --- |
| Mathematical researcher | Complete lift proof, exceptional step eight, survivor equivalence, witness valuation check; subsequently reviewed the independent search algorithms |
| Computational researcher | Two complete path algorithms, exhaustive boundary enumeration, reproducible evidence; independently refereed the written proof |
| Lean researcher | Five formal statements, exact counterexample, pinned targeted builds and transitive axiom audits |

The primary agent selected and reserved the branch, checked overlap, developed
the separate meet-in-the-middle counterexample search, reviewed the proofs and
implementations, integrated the claim registry, and ran the project checks.
The mathematical researcher subsequently carried out the integrated build and
full axiom audit. All these reviews are AI reviews; no human review is claimed.

## Computation scope

For each target, candidates are positive canonical roots at the least factorial
anchor, restricted by the exact product bound. The same candidate can occur at
several targets, so counts are of candidate-target pairs.

- Targets 4–134: two independently constructed complete root lists agree,
  together with every death index, over 8,629,394 candidate-target pairs.
- Targets 135–138: complete meet-in-the-middle minima agree with exhaustive
  Gray enumeration of 16,777,216 CRT assignments at the two needed moduli.
- The witness at 138 is checked directly by factorial divisions independently
  of its discovery algorithm. Its last quotient has remainder 34 modulo 85.
- The original targets 4–110 are a prefix of the archived through-134 evidence.
- The scripts refuse requests beyond their documented memory/enumeration caps;
  they never return a truncated search as a complete result.

The counterexample search uses 6,144 half-table entries to find the least root
at index 84, instead of enumerating all 8,388,608 full CRT assignments. Its
independent verifier does enumerate all those assignments. Integer arithmetic
is used for every acceptance decision.

## Verification record

| Check | Result |
| --- | --- |
| Full Python suite | 79 passed under Python 3.14.6 and pytest 9.2.0 |
| Ruff check | Passed for the whole repository |
| Mypy | Passed for all 72 source files |
| Claim registry and generated files | Project checker reports zero errors and zero warnings |
| New Lean statements | All five compile with the pinned Lean 4.24.0 toolchain |
| Targeted axiom audit | Passed; only standard axioms, with the concrete witness depending only on `propext` |
| Integrated Lean build | Passed: 7,614 build jobs, no warnings or errors |
| Registered-declaration audit | Passed: all 262 expected declarations, only permitted axioms |
| Audit of all project theorems and private helpers | Passed: 1,551 declarations across 263 project modules, including 377 private declarations; no direct project axioms or unexpected transitive axioms |

The finite scans were originally executed with Python 3.12.16, using only
standard-library exact arithmetic. The project's Python 3.14.6 environment was
used for its complete 79-test suite. The new scripts pass the repository's
pinned formatter, linter, and strict type checker.

No `sorry`, new axiom declaration, or `native_decide` was added. The general
survivor theorem assumes candidate-list completeness; it does not turn the
Python evidence into a formal proof of that completeness. The full recurrence
is a reviewed written proof. The first-failing-target computation and the
formal explicit witness have separate claims and evidence statuses.

## Reproduction

Use the environment and pinned Lean setup described in the repository README.
From the repository root:

```sh
python3 scripts/restore_db.py
python scripts/models/root_transport.py --through 134 --output docs/evidence/r3-root-transport-134.json
python scripts/models/root_transport_counterexample.py --output docs/evidence/r3-four-step-boundary.json
python scripts/models/root_transport_boundary.py --output docs/evidence/r3-root-transport-boundary.json
uv run pytest -q
uv run ruff check .
uv run mypy
python3 -I scripts/check.py
```

From `lean/`:

```sh
LEAN_NUM_THREADS=1 lake build
LEAN_NUM_THREADS=1 lake env lean Audit.lean
LEAN_NUM_THREADS=1 lake env lean AuditRootTransport.lean
LEAN_NUM_THREADS=1 lake env lean AuditAll.lean
```

The source, evidence JSON, reviews, and audit records are part of this branch.
The generated claim index and Lean import/audit lists come from `claims.sql`.

## Remaining questions

The data settle the first failure of the constant four. They do not decide
whether actual factorial candidate lifetimes are unbounded, whether another
uniform constant works, or whether every target above seven is excluded. A
future proposed lifetime bound must address the exact target window and the
valuation constraints responsible for late failures. Generic transport
algebra alone permits arbitrarily long paths, as shown in the theory note,
although that supplementary construction does not use factorial moduli.
