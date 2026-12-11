# A10 effective signed-witness final handoff

Date: 2026-12-11. Work completed on research/side-effective-signed-witness-exception. Parent of final research milestone: 1700bdc90b4e52ae161a7698ce3f7fb41ad279fb. No main modifications or merge.

## Results and evidence levels

- [A10.97--104](../../branches/A-effective-signed-witnesses.md): registered earlier. Reviewed effective witness bound outside one quadratic discriminant; A10.102 leaves at most one fixed prime parameter for actual close lower squares beyond a computable but unevaluated threshold. Prior review evidence is not a new review in this session.
- [Proposed A10.105--111](../../branches/A-exceptional-upper-strip.md): upper-strip norm quotient restrictions, class group obstruction, residual semiprime case, arithmetic census, standalone Lean draft. Still pending registration and independent review. Lee's class-number-two result was inspected in abstract only.
- [Proposed A10.112--117](../../branches/A-exceptional-split-closeout.md): the stated Watkins preprint estimates imply a numerical upper bound p<exp(500)/2<2^721 for any remaining no-split field with at most three companion prime factors (h<=8). In particular this removes the class-number-four obstruction for p>=2^721. Together with the elementary divisor-pair argument, both cubic gap inequalities hold for every hypothetical close lower square with p>=2^721. This result uses neither GRH nor abc, but relies on the stated preprint estimates, whose full proof and numerical inputs have not been independently audited. It is not a bound for all p and does not eliminate the whole exceptional interval.
- The exact inverse-pair residue set has size <=(5q+1)/8 and density about 2.34e-6 over the 18 odd primes through 67. Fixed finite residue restrictions alone do not eliminate every prime.
- Split-prime census: all 7893 eligible p through 10^6, including 810 residual semiprime-shaped parameters, have a certificate <=67; four first-split failures show why testing just that split prime does not suffice. Residue census: all 75958 nonzero residue rows over 167 odd primes through 1000 checked by two methods.
- These new results do not improve the existing finite raw witness range through 10^8. The next open issue is an effective exclusion of the whole remaining exceptional parameter/interval, including the region below the cubic upper strip. For the restricted h=4 family, there is now a stated-preprint-based finite upper bound but it is far too large to exhaust. No new unconditional global bound for Brown indices is obtained.

## Reproduction and content hashes

The two new scripts ran in Python 3.13.5 and their exact JSON output replayed byte-for-byte, twice. Each includes two distinct arithmetic methods (see proof note). SHA-256:

- scripts/arithmetic/exceptional_split_closeout.py: aa676881855f93dddad8622d655d4c1e70567fd626a6c8e84b76688ff9d0d7cd
- docs/data/A10-split-closeout.json: 3192972eabef7eba4a3ceebe48b6306dd48c7d58202f25f77f29d50c13b27fe9
- scripts/arithmetic/exceptional_residue_closeout.py: 3b614cd346968a790c82b3aa88cc1f3551bf8ce4e805e9b91079d11c82a3e90a
- docs/data/A10-residue-closeout.json: e8354be1585c4aab4ce5036c47b04278de873086568fbc4cadb5afe2079db835

Commands in the proof note. This session did not rerun every earlier script or build Lean. No independent new AI or human proof review was available. The scalar identities are draft only.

## Registration and merge preparation

The registry remains at A10.104. The active branch INDEX files were refreshed immediately before this closeout (14 refs); none contained A10.105--117. This is a point-in-time collision check, not an authoritative reservation of IDs. Recheck all heads before registering. The parent workspace and pinned toolchain were not available, so do not edit the generated index by hand. The canonical database is unchanged. The earlier pending-registration note and the following table are the import map. A claim CLI command should add each as heuristic first, then record its actual sources/dependencies, and for computed claims add the two-method record before promotion. Source inspection is limited as above. No claimed new proof should be promoted to derived before an independent hostile referee passes.

| Proposed IDs | Status to register after normal checks | Main dependencies |
|---|---|---|
| A10.105--111 | as in A10-upper-strip-pending-registration.md | previous A10.1,.15,.34,.39,.95 |
| A10.112 | heuristic (preprint source audit pending) | Watkins Theorem 10.3.2 and Proposition 12.3.1 |
| A10.113 | heuristic (written deduction) | A10.105,.106,.107,.112 |
| A10.114 | heuristic (written deduction) | A10.105,.106 |
| A10.115 | computed after evidence record | A10.105,.106 |
| A10.116 | computed after evidence record | A10.114 |
| A10.117 | heuristic, standalone Lean draft | A10.114 |

For normal integration, use the existing claims CLI (add, depend, source, compute, status, index, lean-files; it rewrites claims.sql on mutations). Keep the standalone draft unbuilt/unregistered until the appropriate Lean gate. Check the branch documentation, run the replay and pinned checks, and retain statuses as warranted. The owner decides merging.

This handoff closes the current side research. It does not assert an additional Brocard solution or full exclusion. In particular, "effective" in the original one-exception theorem and "numerical" in the restricted small-class-number cutoff are separate notions.
