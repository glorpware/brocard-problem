# Prime-research closeout, 2026-12-10

Branch: research/shifted-factorial-prime-independence.
Base: 560e24a4f789da5a76ce2b73696b039e8d1effcf.
Archive commit: 96b4f027f1f3f0e8111196c2022b4307c1a85fcb.
Main is deliberately unchanged, in accordance with AGENTS.md.

Read AGENTS.md and the main README, claim index, relevant E, A, B,
R and T notes. The parent workspace AGENTS.md and rules/mathematics.md
were not available in the execution container. Lean and lake were not
installed, and the private repository was accessed through the GitHub
connector rather than a local authenticated clone. Consequently no
full repository build, Lean axiom audit, test suite, or project checker
is claimed. No fresh independent hostile referee was available in
closeout. The earlier session's archive says collaborating agents
examined written arguments; this is historical provenance, not a new
referee record or a basis for a status promotion.

## Files

- [Current mathematical synthesis and evidence statuses](../../../branches/W-shifted-factorial-independence.md).
- [Original research note](brocard_prime_research.md), unchanged historical text.
- [Python reproduction](reproduce.py), with [JSON](results/calculations.json),
  [CSV](results/support_capacity.csv), and [source manifest](source_manifest.json).
- [Original C++ triangular scan](prime_valuation_scan.cpp) and [output](scan.txt).
- [New exact regression checks](verify_independence.py) and [output](verification.txt).
- [Standalone Lean draft](../../../lean/ShiftedFactorialIndependenceDraft.lean);
  not imported by the generated Lean root or registered as a built declaration.
- W claims in the central SQL dump and regenerated index (all written new
  results heuristic; finite scan computed; no novelty claim).

The [two-prime depth frontier](results/two_prime_depth_frontier.png) is the original figure supplied with the report. The optional plotting command below reproduces it from the accompanying data. The research branch called its claims V1–V5. In the integrated index they are W1–W5.

The original attachment and verification sources are preserved in [the integration snapshot](https://github.com/glorpware/brocard-problem/tree/8e143cef8fa66c24ce07905392ea7a71094ac636/docs/research/shifted-factorial-primes-2026-12-10). The adjacent scripts are the maintained copies.

The archived report rounds the sufficient threshold for β = 1 down to 0.650213790528. The strict condition is α > (1 − log(3)/2)/log(2). A conservative decimal bound is α > 0.650213790529. The bound assumes abc and applies for sufficiently large n.

## Reproduction (from this directory)

    python reproduce.py --output-dir /tmp/brocard-prime-replay
    diff -u results/calculations.json /tmp/brocard-prime-replay/calculations.json
    diff -u results/support_capacity.csv /tmp/brocard-prime-replay/support_capacity.csv
    g++ -O3 -std=c++17 prime_valuation_scan.cpp -o /tmp/brocard-prime-scan
    /tmp/brocard-prime-scan 50000 10000 > /tmp/brocard-prime-scan.txt
    diff -u scan.txt /tmp/brocard-prime-scan.txt
    python verify_independence.py > /tmp/brocard-prime-verification.txt
    diff -u verification.txt /tmp/brocard-prime-verification.txt

For the optional plot (requires numpy and matplotlib installed in a
suitable environment):

    python reproduce.py --output-dir /tmp/brocard-prime-plot --plot

The Python and C++ replays were executed during closeout and reproduced
the archived text outputs byte for byte. The regression script completed
31,125 pairwise gcd checks, 130 strict overlap certificates in seven
sample windows, 369 higher Wilson quotient identities for odd primes
<1000, 40 distinct reflected identities, and direct valuation-two
checks for all seven large-scan repeated pairs. The two large scan
methods share the sieve and Wilson endpoint; the smaller exact checks
use trial-division primality and full integer factorials. These are
finite checks only. The arithmetic core Lean draft can be attempted
with the pinned toolchain from the lean directory:

    lake env lean ShiftedFactorialIndependenceDraft.lean

## Coordination and limitations

Reviewed the list of 27 remote branches and one open PR at reservation.
Active research/local-square-capacity covers R4.6–R4.9 support capacity
and B1.2 smooth local squareness. Active
research/prime-support-frameworks-2026-12-10 covers U1 reflected
divisibility and larger scans, U2 central polynomial states and U3
correlated witnesses. The N4 factorial-gcd-spectrum branch studies
gcds of coordinates of n!=m²−t² rather than gcds between factorial
successors. The abc-radical-gap-profile and structural-obstruction
branches were also checked by changed paths. The new W group is
reserved for shifted-factorial independence; no other branch was
modified or merged. W3.1–W3.2 intentionally preserve the earlier
session's overlapping results as a documented cross-check.
The registry's W root has position 19 to avoid U's anticipated
position 18. During integration, regenerate the index and reconcile
the SQL dump with other concurrent branches rather than blindly
merging generated files.

All abc-dependent results retain ordinary abc as a hypothesis;
GRH-dependent results retain B3.15. The December 2026 announcement's
stronger statements are not needed. No fourth solution is ruled out
beyond existing certified results. Written asymptotics, the p-adic
logarithm transfer, and the Lean draft require independent review.
