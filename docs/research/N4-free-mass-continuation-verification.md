# N4 free-block mass continuation: verification and handoff

Date: 2026-12-10. Branch: `research/n4-factor-assignment-obstruction`.
Starting head: `0dea7f2164ed2ae3ba08b37838fc51df00f29dc5`. Main was not targeted for writes.

## Evidence and status

- N4.50–N4.55: written unconditional proof candidates, all `heuristic` pending an independent hostile-referee review. No abc, GRH, independence of prime characters, or assumed Brown conjecture. The argument for N4.51 uses the existing B8.23 fixed-band valuation-mass result. Garaev, Luca and Shparlinski's *Character Sums and Congruences with n!* (arXiv:math/0403422) was opened; Theorem 1 and the mixed character-sum bound in its proof were inspected, including the relevant rendered page. Neither the finite audit nor the cited paper directly proves the new density law.
- N4.56: `computed`, exact dual finite checks over all n=4..8000 and k=1..4; only the canonical cores are audited at the expanded range, not all signed cores. The prior full-core scan through 3000 remains the previous evidence.
- N4.57: `heuristic` / Lean `draft`, auxiliary scalar implication only. No Lean compilation or axiom audit was performed.

## Reproduction

From a repository checkout with Node.js:

```sh
node scripts/side/n4_free_mass_audit.mjs 8000 4 docs/computations/character-core-crt.csv > /tmp/n4-free-mass-audit.json
```

See the script and [rebuild guide](../computations/README.md) for the parameters and the expected report hash.
During the research session the complete JavaScript audit function was executed in the available V8 environment in three complete executions, with expanded controls and comparisons to earlier decision rows and summaries. The Node CLI wrapper itself was not executed in this session. Final results: 7997 indices, 4310442 odd-prime cells, 17241768 membership decisions (two methods), 2997 previous CSV rows cross-checked, 662421 shift-identity checks (85214 crossing cases deliberately excluded), 3999 independent canonical-negative classifications, 7878 abstract signed gap/CRT controls. Known Brown pairs checked by integer square root through 50. See the chapter for the full methods and limits.

Exact final artifact Git blob identifiers:

| File | Blob |
| --- | --- |
| Proof manuscript | 85719ac0de657af1d6cef9e154dbad828ef59295 |
| Audit script | fb749eece63d406131137320e3ebbf69e4826410 |
| Audit dataset | 7476a5ec4217d5576033c973ff32397540d6a925 |
| Lean draft | 024333623657576125b8ca3ad0fb82baa6a50585 |
| Claim database | 31d44492b0401bd17316415e748b0235362dc5b1 |
| Generated index | aa2f48368b76404775e9bcd977cf1b5e73be6291 |
| Lean import manifest | 3985bbe8e86bf6499da2f5d0186371043d8374f9 |
| Lean axiom manifest | d9e2085c6f65623d6738602999cbde9202bbec3f |

Claims SQL was parsed and round-tripped for the added records; claim IDs, statuses, and new dependency endpoints were checked. The three generated views were regenerated using the repository renderer's ordering/format rules, after reproducing the three previous views byte for byte. The full SQLite/CLI checker, full pytest suite, Lean build and axiom gate were not run: this continuation used the GitHub connector, without a complete local checkout or pinned Lean toolchain. Workspace-level AGENTS/rules files were unavailable. Independent subagents were unavailable in this continuation, so no self-review was relabelled as independent review.

## Next target

Review the uniform two-prime correlation bound, especially the treatment of p/q crossings, interval endpoint control, and use of B8.23. If it passes review, promote the analytic claims according to the repository evidence rules. Then target noncanonical cores via fixed-side support/mass constraints, and the density-zero exceptional indices. No numerical eventual cutoff or new full-index Brocard exclusion theorem is asserted here.
