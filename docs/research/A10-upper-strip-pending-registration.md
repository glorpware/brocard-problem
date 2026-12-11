# Pending registration: exceptional upper strip (2026-12-11)

Existing branch research/side-effective-signed-witness-exception, parent 3da49f41156fa3a09201a879d4dc27ef57d18645. Main unchanged. Compared current other branches against main: their changed research files concern Brown packing, capacity, Frey isogenies, smooth support, Padé and Pell dilation, not these A10 signed-offset deductions. Refreshed all 14 branch INDEX.md files and confirmed A10.105–119 unused at inspection. These proposed IDs are not authoritative reservations in the SQL database; recheck all active heads before actual registration.

| proposed ID | suggested status | dependencies / evidence |
|---|---|---|
| A10.105 | heuristic | A10.1, A10.15, A10.34, A10.39, A10.95; norm quotient and companion divisor-pair proof |
| A10.106 | heuristic | A10.105; prime-quotient injection and two exact cubic inequalities |
| A10.107 | heuristic | A10.106; Minkowski and small principal norm proof; ordinary class group |
| A10.108 | heuristic | A10.105–107; norm-Euclidean argument and Lee 2009 abstract statement; cubic-strip restrictions |
| A10.109 | heuristic | A10.107–108; rational local-global norm obstruction |
| A10.110 | computed candidate | exact finite tests in script and JSON; independent arithmetic methods within a single run, not independently refereed |
| A10.111 | heuristic, Lean draft | standalone algebra identities; unbuilt, not registered in Lean imports |

Do not promote to derived before independent hostile proof review (especially ideal correspondence, all strict inequalities, and local-global norm). Retrieve Lee's full theorem statement before elevating the prime-companion/combined result; the abstract's stated cardinality suffices for the current deduction, but full-text audit was unavailable. The entire result is unconditional relative to published standard theorems, not a conjectural abc/GRH deduction. In the present environment ~/workspace and its rules file are absent; the pinned checkout and Lean executable are absent. GitHub connector read/write is available, but full registry regeneration and full build cannot be run. Keep claims.sql, INDEX.md, lean import list and earlier claims untouched until the normal registry tooling can execute. No new independent AI review, Lean verification, or global classification is claimed.

Reproduction from root:
    python3 scripts/arithmetic/exceptional_upper_strip.py --limit 2000 > /tmp/upper.json
    cmp /tmp/upper.json docs/data/A10-exceptional-upper-strip.json

The local output replayed byte-for-byte; SHA-256 of JSON 607624003350faf51a32c85c94a2c07834514e9bbdccf2a6116e7bcbc83ab2f7.
