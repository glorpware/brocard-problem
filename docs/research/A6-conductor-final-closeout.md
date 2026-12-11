# Final handoff: Pell exact dilations, external conductors and local rank saturation

Status: research task complete; Brocard–Ramanujan conjecture unresolved. Same dedicated branch research/side-pell-exact-dilation-spectrum. No merge to main requested or performed. This closes the sequence initiated from main 1b9187c444631a7887f18b80a284ffe490832830. Previous published tips efdefa4ed31b2f65324732505956802675615c9e and 9bb66d2abdf7efccccdabe74ffc4e4f6a35cdc68 are ancestors; all prior records preserved.

## Findings and files

| Claims | Result | Recorded status |
|---|---|---|
| A6.64–68 | Exact coprime dilation criterion, factorial-prime valuations, terminal-prime completion, n-smooth conductor profile and unique factorial allocation | derived (earlier hostile AI review) |
| A6.69 | Dual exact dilation census through 55 | computed |
| A6.70–73 | External divisor criterion, squareclass bit, separating-character basis (explicit prime window only under Dirichlet GRH), odd-block capacity | heuristic (written deductions) |
| A6.74 | External rank and class-number census through 55 | computed |
| A6.75–76 | Full external towers and mixed-conductor profile; truncated factorization of minimal coefficient | heuristic (written deductions) |
| A6.77–78 | Rank saturation using certified divisor of target exponent; exact local order-set sharpness and h=1 limitation | heuristic (written deductions) |
| A6.79 | Finite replay, torus enumeration, independent class-number controls | computed |

Read the mathematical notes in branches/A-pell-exact-dilation-spectrum.md, branches/A-pell-external-conductors.md and branches/A-pell-conductor-closure.md. The first handoff and earlier referee documents remain in docs/research. The newest programs and data are scripts/arithmetic/pell_conductor_closure/{audit,towers}.py and docs/data/pell-conductor-closure{,-towers}.json. The branch claim registry now has 1312 claims, preserving the 1307 predecessor claim lines and their evidence/dependency rows byte for byte. The generated index and AI digest have been updated consistently with the new claim titles/statuses, and the digest byte limits checked. The index update used exact textual insertions and status-count reconciliation, not the unavailable workspace generator. No full repository gate claimed.

## Strongest usable consequence

Put F=n!=Ds²; beta=epsilon^h=A+B√F is fundamental in Z[√F], h=t_s. Every Brown index has B=1. The previous internal conductor criterion is equivalent to gcd(B,F)=1 (for n>=5 all deeper n-smooth ratios then equal one; at n=4 the known triadic exception applies). For any q>n, the basic test (q-(D/q))/2 dividing a certified positive divisor L of h forces q|B, independently of compatibility. It requires no exact external scalar rank. A squareclass refinement sometimes halves this rank cap, and a negative character gives a 2-adic impossibility test. Products of forced primes bound B from below and the regulator from below. The entire conductor profile, including external powers, has the explicit prime-power/LCM formula in A6.75–76. Deeper external growth alone does not force q|B: at n=4,q=7 the first positive plateau is at depth two but the initial rank is four and B=1.

### Finite evidence

The exact replay agrees at 52/52 indices (n=4..55), using 54,645 modular CF steps. Basic/refined saturation forces respectively 1749/1755 of 8224 external (n,q) profiles through q=1000; direct coefficient divisibility holds at 1926, containing both forced sets. Every one of the 31 compatible nonsolutions has a basic saturation witness <=61. The other 18 nonsolutions were already incompatible; 4,5,7 survive. Local finite enumeration checks 266 norm-one tori. Reduced-form enumeration (no Pell input) and scalar-index calculations agree on seven prime towers to depth three and three mixed tests (30 distinct orders, 8477 reduced states). Both newly retained datasets replayed byte-identically in the container. Their Git blob hashes and the source hashes agree with the locally tested files. The preceding JSON's relevant fields were transcribed from the live blob and independently reconstructed for publication; the replay checks those fields, not every prior A6.74 statistic. Run the exact commands given in branches/A-pell-conductor-closure.md. No extension of the existing Brocard search frontier.

## Stop condition and non-results

The local rank criterion is optimal for the relaxed model using only torus order and the unit's square status. For h=1 and n>=5 it cannot force an outside divisor at any q>n. The finite set of actual external coefficient divisors at a fixed n has prime density zero. Positive-density splitting, even when it recovers the squareclass in a GRH-bounded window, cannot be confused with a positive-density source of these divisors. In the compatible case, an external divisor exists exactly when B>1. A uniform theorem forcing one would be a genuine eventual exclusion; none was proved. The remaining h=1 problem is to rule out the fundamental coefficient y=s, or produce independent global constraints that force a strict height gap or an outside prime factor. Existing ordinary abc finiteness is conditional and not an effective cutoff; this work neither improves it nor provides a new unconditional counting bound. The decision to stop at the exact conductor/local-model boundary avoids a duplicated or unsubstantiated asymptotic claim.

## Coordination and limitations

All fourteen live branch heads were inspected at the registration snapshot; none of their INDEX files used A6.75–79. Other branches continued to advance during the run, so merging agents should recheck identifier collisions, retain every mathematical record/evidence source, and regenerate the index and digests. Changes are confined to this branch. Standard authenticated checkout, parent workspace rule files and pinned Lean/Lake runtime are unavailable in this container; GitHub writes use the authorized connector and expected-head non-force update. No independent hostile-referee/subagent facility was available in this last continuation. New mathematical results remain heuristic under the project's evidence policy; auxiliary Lean file lean/PellConductorClosureDraft.lean is unbuilt and not imported into the generated Lean root. No full Lean audit or full project test gate was run. No human peer review is claimed. Final verification is the live branch reference and readback of committed blob hashes.
