# Final branch handoff: uniform sparse support and low-height factorial roots

Date: 2026-12-11. Branch research/side-uniform-sparse-support; preserve main.
Original main base 1b9187c444631a7887f18b80a284ffe490832830.
Final continuation parent 8f6a037b40b1e319ceb0c0adefa0d81c9fca5bf6.
No merge or PR requested. This is the final research packet, not a proof of the Brocard conjecture.

## Results and review scope

1. Previously registered W4.2–W4.5 and T1.24–T1.26, tip 0d7cd208be72679fe414c09480f531a65b20905f: the explicit uniform p-adic sparse-support tradeoff for n!+1, elementary prime-power exponent bound, and exact rank-one single-depth smooth-neighbour classification. Published input, reviewed deductions and dual finite census retain their original evidence status. See [initial handoff](side-sparse-support-handoff.md). Those reviews do not cover later claims.

2. W4.6–W4.11 pending registration, previous tip 877f7f34cb8e97536353ffba06607125796996ee: eventual unconditional higher-power multiplier Q>4^n for every k>=3 with x^k-1=Q*n!, strengthened to Q>4^n*sqrt(n!) for k!=4. Exact local signed valuation formulas; each fixed factorial sign allocation occurs at infinitely many primes of unbounded height. Per-profile prime density 2/n! is relative to ALL primes. See [proof](../../branches/W-higher-power-multipliers.md), [previous handoff](side-sparse-support-continuation-handoff.md), [final audit](W4-final-multiplier-audit.md) and [corrected pending registry](W4-continuation-pending-registration.sql). The classical no-higher-perfect-power equality result is not new; no numerical onset or unrestricted prime Brown root exclusion.

3. W4.12–W4.17 pending registration: [final proof and finite scope](../../branches/W-low-height-factorial-packing.md). The exact signed CRT group bound with a strict odd-size integer refinement yields same-index O_C(log n) roots under Q<=exp(Cn), and a precise subexponential count at Q=(n!/4)^theta for fixed 0<theta<1. Each exact-profile root m recurs at no more than two consecutive factorial indices (second prime). This proves unconditional O_C(log^3 X) counts of exact-profile pairs (n,m) with Q<=exp(Cn), and ordinary pairs with Q<=n^C. Distinct-root count holds for the exponential cap without exactness. Growing cap exp(n(log log n+nu log log log n+b)) gives limsup log(1+count)/(log X*(log log X)^(nu-1)) <= (log2)*exp(gamma+b) for exact-profile pairs and unrestricted distinct roots. In particular a density-one lower barrier for the least exact-profile multiplier holds at nu=1 with b< -gamma-log(log2). These are upper counts only; no elimination of an isolated Brown root and no improvement of the Brown-only counting order over the C branches.

The sign packing method is shared with the reviewed C5.20–C5.22 work and is a larger-sieve argument. H5's final moving-prefix gap theorem is structurally related, but counts coprime splits of the exact factorial rather than arbitrary multipliers. See scope discussion in proof. Live branch heads and affected paths were checked; W4.6–W4.17 were unused on all fourteen live refs at the final ID audit (including this branch's W4.2–5). Other agents can advance; recheck before registering. No priority claim.

## Reproduction and provenance

From repository root:
```sh
python3 scripts/arithmetic/higher_power_multiplier.py > /tmp/higher-power-multiplier.json
cmp /tmp/higher-power-multiplier.json docs/data/higher-power-multiplier.json
python3 scripts/arithmetic/low_height_packing.py > /tmp/low-height-packing.json
cmp /tmp/low-height-packing.json docs/data/low-height-packing.json
```

Both scripts actually executed in the container. Previous higher-power source reconstructed byte-for-byte and report reproduced exactly: Git blobs 95e8e9ab975d118be4aeed2ab998bcc5a9a138ad, b7c611dcba477b7201195f7a8f08451ab95bcffd. New script Git blob d948c41379d465a86f37029151c8a02f38d1882e, SHA256 d4d5add450b03078907cdf2ad8dfff5df9bafd2d3e03ee21dd450a424fb0b987. New report Git blob 7c866a37b8f506cc05f412c596835ad4b48ec707, SHA256 306a4888ef521074ae9a87075e65519d29c4d45e71df4701f27aa81d0fa42579. Remote tree hashes match local execution. New results: 182932 canonical roots, 80382 valuation checks, 1038 windows, 4771 eligible prefix checks, 31 nontrivial groups with direct product checks; details and synthetic three-root control in proof/report.

## Registration and limitations

No new independent hostile reviewer or Lean/Lake/elan executable and no workspace-level AGENTS/rules or official claims-index generator available. The standalone new Lean source is an uncompiled scalar draft only; no new formalized theorem or axiom audit is claimed. No new derived status is assigned to written candidates. New dual finite results are registration-ready as computed, not independent proof review. The global claims.sql and generated INDEX.md are unchanged after the earlier reviewed seven-claim publication. Two separate pending SQL files (W4-continuation-pending-registration.sql and W4-final-pending-registration.sql) are supplied, not applied to the full registry. Recheck IDs, review conventions, apply transactionally with the official tool, and regenerate index before integration. Earlier conversational chart errors and density denominator ambiguity are corrected in W4-final-multiplier-audit.md; they do not alter mathematical claims.

Next unresolved target: unconditional least-root lower bound R(n)>sqrt(n!+1) at every n>=8, not just small multiplicity or a density-one exclusion. For actual prime roots, exact valuations alone cannot achieve this because every signed allocation is realized at arbitrarily large prime height. Existing conditional abc finiteness and least-root scale are not unconditional. No new search frontier or complete Brocard solution claimed.
