# Structural-obstruction research: final handoff

Date 2026-12-10. Branch research/structural-obstruction-2026-12-10. Parent of the continuation: bda85f61f756a6a65ff4bd1ec20fdb51c723908b. Original main: 560e24a4f789da5a76ce2b73696b039e8d1effcf. No merge or edits to other branches.

## Research disposition

- A10.40–49: exact conditional close-window classification and explicit general lower-offset bound, already pushed in three commits; original scoped Lean compilation evidence remains unchanged. See [proof](../../branches/A-chebotarev-window.md), [general bound](A10-grh-offset-bound.md), and [review](A10-chebotarev-review.md).
- A10.87–96: [unconditional weighted character continuation](../../branches/A-pollack-witnesses.md). Two published analytic inputs (.87,.91), two computed claims (.93,.94), six heuristic records (.88,.89,.90,.92,.95,.96, the last with unbuilt Lean source). The eventual unconditional exclusion follows from a written application of Pollack's theorem; the threshold has not been computed and the exact unconditional close-window classification is open. The companion-squarefree restriction is a written elementary proof, not an independently refereed result.
- The other research branch at ecdaaf2ea73c279bf9c26c02dc36221e978f4535 already addresses upper-square class fields, local frontiers and factorial mass, so the continuation uses claim IDs 87–96, distinct from its 51–86. Shared registry, navigation and evidence-ID edits require reconciliation if the branches are merged later.

## Verified finite work

The continuation's exact artifacts recovered from the prior run and replayed using Python 3.13.5:

| File | Git blob |
| --- | --- |
| scripts/arithmetic/pollack_witness_scan.py | 8bbeaa994cb106eab195527f98848ea799e91fd5 |
| docs/data/a10-pollack-witnesses.json | 849a50cbc5d78e4d207e7b8691efc96280bdc69b |
| scripts/arithmetic/pollack_companion_check.py | 2a60624ab190a4698f204cf84bf58d056ea8eaad |
| docs/data/a10-pollack-companion.json | fd8abe04c2b83d0f96d3c9c2da6827848a849f03 |

Both scripts passed Python bytecode compilation. Both complete reports were freshly regenerated and compared byte-for-byte at closeout. The two large scans cover 2,880,940 prime rows and 19,999,998 signed-offset rows with two distinct arithmetic implementations; the companion calculation covers 1,214 cases and is supplementary evidence. Prefix digest through p=65535 matches the prior A10.42 table.

Reproduce from repository root:

    python3 scripts/arithmetic/pollack_witness_scan.py --prime-limit 100000000 --shift-limit 10000000 --cap 1000 > /tmp/a10-pollack.json
    cmp /tmp/a10-pollack.json docs/data/a10-pollack-witnesses.json
    python3 scripts/arithmetic/pollack_companion_check.py --limit 100000 > /tmp/a10-companion.json
    cmp /tmp/a10-companion.json docs/data/a10-pollack-companion.json

## Verification limitations and next steps

The previous full Python and scoped Lean checks for A10.40–49 do not certify this extension. The full pinned Python project, Ruff/mypy (the two archived exploration scripts have not been through those strict gates), complete Lean build/axiom audit, and fresh independent referee were unavailable in the continuation runtime. Parent workspace instructions and an authenticated direct Git checkout were unavailable; repository reads and writes used the connected GitHub API. The registry retains evidence statuses accordingly. No human review is claimed. Review A10.88–90 and A10.95 first, then assess the Tatuzawa effectivity proposal and track the constants. Run the full repository gates before promoting new claims or merging. The branch is an archive of completed exploration, not a claimed proof of the unrestricted Brocard problem.
