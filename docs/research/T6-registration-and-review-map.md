# Registration and independent review mapping

Date: 2026-12-10. Branch: `research/side-moving-prime-smooth-support`.

## Why the identifiers changed

Immediately before the first registration, T5 was absent from main and every
inspected active branch. The first mathematical milestone was published as
`06ce31102971eb1f444c62e9e85d6c02010baf94`, using T5.1-T5.8.
The final coordination refresh found a concurrent T5 registration on
`research/side-uniform-sparse-support`, at
`9b89926fdbd1f2defc42c94fe94d586e651d3b1e` and its subsequent tip
`94664cf252e0ad7b52e5bd071c3eaa31d5667397`.

To leave distinct IDs for the owner's eventual merge, this branch moved its
organizer T5 to T6 and every child T5.j to T6.j, for j=1,...,8. T6 was checked
against the complete claim registries at every live head immediately before
this migration. The inspected heads and registry blob hashes are preserved in
[`registration-heads.json`](../data/moving-prime-support/registration-heads.json).
Only this branch's new records were renamed; baseline records are preserved.

The mathematical overlap is also recorded: the other branch's T5.3 includes
the same binary prime-power cutoff, together with fixed-prime classifications
for 3 and 5. The present T6.5 is independent supplementary evidence for that
binary case. The main T6.1-T6.3 theorem concerns arbitrary opposite support
and a moving prescribed prime. T6.4 retains a sharper odd-prime inequality
for its moving-prime asymptotic. Neither independent branch's new results
are used as prerequisites of the other here.

## Review targets and immutable reports

Both fresh reviewers inspected the proof bodies and Yu's original statement
before the identifier migration. Their reports are preserved byte for byte,
including the historical T5 labels and exact reviewed-input hashes.

| Report | Reviewer and actual scope | SHA-256 |
| --- | --- | --- |
| [T6-hostile-review.md](../reviews/T6-hostile-review.md) | Independent GPT-6 Astra Pro subagent `/root/hostile_review`: original T5.1-T5.8; full source specialization; all three exact programs; boundary cases; scalar Lean source inspection only. PASS. | `7040c4a3ace5436f3ba2905d156b7705724f18e73f49dfb6784cae2975aaaf8c` |
| [T6-source-referee.md](../reviews/T6-source-referee.md) | Independent GPT-6 Astra Pro subagent `/root/source_referee`: original T5.1-T5.3; primary-source constants, height elimination, parameter uniformity and asymptotics. PASS. | `57b97bbc5e0143d20164a8996e54c22206e8f8965f7c7590958f05f0da34b86f` |

These are independent AI reviews, not human peer review or formal verification.
The reviewers accepted Yu's published theorem as an external input and checked
its specialization; they did not reconstruct the entire 68-page proof.

| Original reviewed claim | Final registration | Evidence state |
| --- | --- | --- |
| T5.1 | T6.1 | derived; two independent written reviews |
| T5.2 | T6.2 | derived; two independent written reviews |
| T5.3 | T6.3 | derived; two independent written reviews |
| T5.4 | T6.4 | derived; full hostile review |
| T5.5 | T6.5 | derived; reviewed tail proof plus T6.6 finite certificate |
| T5.6 | T6.6 | computed; two independent exact programs, rerun by referee |
| T5.7 | T6.7 | derived; full hostile review |
| T5.8 | T6.8 | derived as real algebra; Lean source remains draft and unbuilt |

## Preservation check

The final proof note's complete mathematical section, beginning at T6.1,
is exactly the first mathematical milestone's section beginning at T5.1
after replacing the string `T5` with `T6`. The added introductory material
only records evidence status and concurrent-branch attribution. The source
audit has the same identifier replacement and an updated status line. The
Lean source differs only in claim-number comments. Scripts and stored exact
results are byte-identical to the reviewed milestone.

These equalities are checked against the actual committed blobs in the scoped
validation. The reports' original proof and audit hashes identify those
milestone blobs:

| Original input | SHA-256 |
| --- | --- |
| `branches/T-moving-prime-smooth-support.md` | `6793c9fc97f7e13b74da9eb4ff60433b1f863dea50a9dc8b7d2e1a7aea1acd5f` |
| `docs/research/T5-yu-source-audit.md` | `1520ffc68b53625fc27caa2eb974850d89ed59950d0c55a2079f961d4556f818` |

The old source audit and old proof labels remain available at commit
`06ce31102971eb1f444c62e9e85d6c02010baf94` for exact reproduction of the
review targets. The scalar source is not a formalization of the analytic
theorem, and neither an unavailable Lean build nor a full workspace gate is
reported as passed.
