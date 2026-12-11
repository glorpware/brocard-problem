# U — Closeout of the prime-support exploration

Date: 2026-12-10. Research branch:
research/prime-support-frameworks-2026-12-10.

This closes the U1–U3 research iteration, not the Brocard–Ramanujan
problem. All results, including the negative results and provisional
proofs, are retained. The [December 10 integration](branch-integration-2026-12-10.md) subsequently brought the reviewed branch into `main`.

## Research record

- [U1: reflected prime divisors and local depth](../../branches/U-external-prime-depth.md):
  initial commit 80dd8a63a0a7cdad8afd57bf97c27a306c7bfce4.
- [U2: central polynomials, moments and unary witnesses](../../branches/U-central-polynomial-states.md):
  continuation e9003164f21e593549bf5d4af86efc0328b772ee.
- [U3: Gaussian squareclasses and correlated witnesses](../../branches/U-correlated-prime-witnesses.md):
  continuation 792dcdb9512f682e1d2914789b5049acc5ee2c39.

At closeout the 42 leaf claims comprised 9 derived, 10 computed, 22
heuristic and 1 conjecture (U3.6). No U claim was registered as formalized.
The original U1 checks compiled the five modules individually. In the
integrated checkout, the pinned project build and axiom audit verified the
registered declarations U1.1, U1.2, U1.9, U1.10 and U1.16. All five retain
their heuristic claim status. The standalone U2 and U3 drafts were outside
that registry audit.

## Main conclusions and their scope

1. **External prime support and depth:** for n>=4 the primes p<=n
   accept local square tests at every precision. For p>n the first
   rejection depth is determined by the valuation and leading unit
   of n!+1. Deeper tests can first help only at singular rows.
   The complementary-tail threshold in U1.5 is a lower bound on
   the distance of possible new witnesses, not a proof of the existence
   of a witness at that scale. Shared local-lifting background is
   credited to the concurrent local-square-capacity branch.

2. **Central polynomial transport:** P_r(X)=product(X+2j-1) encodes
   the reflected factorials at arbitrary p-adic precision. The
   central constants L_r^2±4^r and the harmonic moments control
   singularity, reflection and higher lifts. The all-prime gap
   certificates at r<=26 and r=28,30,32,34,38 exclude simultaneous
   p^2 divisibility of odd reflected successors. They do not exclude
   arbitrary pairs of squares without the initial singularity.
   At radii <=256 and p<=10^6 in the appropriate class, the three
   central square-divisor candidates fail initial signed singularity.

3. **Factorial–harmonic states:** successive reciprocal-power sums
   strengthen resultant divisibility for collisions. The unsigned
   gap-four degeneracy Q_4+1=(X^2+5X+5)^2 is removed by a second
   reciprocal-power moment. The triangular scan through p=200000
   contains 1,709,600,811 prime-index pairs, 62,849 unsigned singular
   radius rows and seven signed double lifts; only two odd negative
   resonances occur, at the midpoint. The unsigned off-midpoint
   conjecture is false at even endpoints (p=61,467).
   The odd off-midpoint resonance question remains open. A single
   Brocard candidate is not required to collide with another state.

4. **Individual prime witnesses:** the possible half-factorial
   signs are eliminated using two Legendre symbols. For p>2r+1,
   p=2h+1, L=(2r-1)!!, t=2^r, and i_p=1 for p=3 mod 4 or
   i_p^2=-1 for p=1 mod 4, reject h-r if both L(L±i_p t) are
   nonresidues, reject h+r if both t(t±i_p L) are nonresidues.
   Neither test needs the actual half-factorial sign. The finite
   classification 4<=n<=1000000 uses these witnesses alone:
   999,994 exclusions, exactly 4,5,7 remaining. The maximum first
   radius is 180, uniquely at n=158315, with p=316991. This is
   not a world-record search range and does not imply a universal
   bound on witness distance.

5. **Distribution:** the written fixed-radius density proofs in
   U2.11/U3.1 use rational and Gaussian squareclasses. The U3.2
   local CRT formula is exact; U3.3 bounds local decorrelation
   at comparable radii without postulating random factorials.
   Its exponential strengthening and U2.6's radical bound
   explicitly assume ordinary abc. U2.12 and U3.5 have distinct
   windows and stated hypotheses: unconditional log-log windows,
   GRH logarithmic windows, and GRH polynomial windows. The
   quarter-density bound is conditional on Dirichlet GRH; the
   all-prime Chebotarev variant also assumes the indicated Dedekind
   GRH. None of these uses the unproved December 2026 announcement
   as a substitute for its precise analytic hypotheses.

6. **Limitations and negative results:** local CRT decorrelation
   is not a theorem about actual prime tuples. U3.6 explicitly
   isolates the additional averaged twisted prime-tuple hypothesis;
   U3.7's density-one and Poisson conclusions require it. No
   claim is made that ordinary abc or GRH implies U3.6. Pairwise
   incompatibility graphs alone have positive-density independent
   progressions and finitely many anchors leave CRT blind
   progressions (U2.14). Arbitrarily large normalized prime gaps
   rule out universal fixed logarithmic midpoint windows (U3.8).
   Even a future density-one result cannot on its own classify
   the sparse exceptions.

## Final computational audit and retained evidence

The earlier scans and factorization certificates, all original research
notes, scripts and JSON summaries remain tracked. The retained raw CSVs
from U2 and U3 have now been losslessly archived in the repository as
canonical unsigned LEB128 streams, split into 100000-byte parts. The
small p<=1000 triangle is a verified prefix, not duplicated.

[Archive manifest](../data/u-final-archives.json) records every part's
size and SHA-256, the entire packed stream and original CSV hashes,
and exact row counts. The three stored streams total 2,740,879 bytes.

| CSV | Data rows | Packed bytes |
|---|---:|---:|
| certificates.csv | 999997 | 1006986 |
| triangle.csv | 62849 | 1158762 |
| signblind.csv | 285334 | 575131 |
| small.csv | 581 | 6676 (prefix of triangle) |

Encoding: concatenate parts in numeric order before decoding.
Unsigned LEB128 uses seven payload bits per byte, low group first,
high bit set on every nonterminal byte. Noncanonical or truncated
integers are rejected. The million-index stream has one value v per
successive n=4,...,1000000: v=0 denotes a missing witness, else
v=2r+s, where s=0 is lower and s=1 is upper. The prime is recovered
as 2(n+r)+1 or 2(n-r)+1, respectively. Triangle records are seven
values (delta p,r,x,y,M,2S,c), with p initially zero. Signblind
records are two values (delta p,2r+s), likewise with p initially
zero. CSV rows retain their original ordering and LF termination.

Reconstruct and check all four exact CSVs from a checkout:

    python3 scripts/modular/u_archive.py --out /tmp/u-archives
    python3 scripts/modular/u_verify_archive.py /tmp/u-archives/certificates.csv
    python3 scripts/modular/u3_verify.py /tmp/u-archives/certificates.csv

The first command verifies every packed part, the concatenated
stream, every output row count, and the original CSV hash. The
second uses an independent Eratosthenes prime table, exact integer
factorial quotients, explicit modular inverses and Euler's criterion
on the two possible factorial residues. Unlike the earlier
squareclass-transport verifier it constructs those residues directly.

Closeout checks actually performed:
- Python 3.13.5 packed the retained CSVs. A separate JavaScript
  regeneration used an independent sieve/radius-first scan for
  U3, unscaled Jacobi character tests for the U2 witness table,
  and a direct factorial scan for U2's triangle, using exact
  integer-valued Number products below 2^53 and BigInt for the
  squared factorial residues. Each complete packed SHA-256 matched
  the Python-packed original. U3's radius-first regeneration also
  matched the chosen witness and tie-breaking at every index;
  the maximum first radius 180 was unchanged. For the triangle,
  the full range of 17,983 primes was regenerated, with exact
  agreement on all stored rows. The p<=1000 prefix matched too.
- Git blob hashes for all archive parts, manifest and both added
  Python scripts agree with locally computed git hash-object
  values. The decoder restored all four CSVs and cmp reported
  exact byte-for-byte agreement with the originals.
- The independent Python verifier accepted every one of the
  999,994 individual exclusions, checked exact coverage and the
  three known squares, and recovered the original CSV hash.
- Recomputed the U2 triangle summaries and checked the unsigned
  endpoint digit equations on every stored row; recomputed the
  seven signblind coverage summaries. All agree with the
  previously committed JSON.
- Recomputed the three U2 bounded-radius candidates' factorial
  residues modulo p^3 and their failed transfer; no new
  all-prime factoring claim.
- Recomputed all 49 U3.4 exact rational local probabilities,
  comparing SymPy factors with GNU factor and enumerating local
  tables directly for q<=1000. The ordered triples (r,s,fraction
  string) agree with the committed table. Canonical compact JSON
  SHA-256: e0435348c97c4cb1943f00afd94390bd10a509eaabaa34bae7f2c017ade5f395.
- Parsed the committed SQL inserts and cross-checked claim IDs,
  parent IDs, sibling positions, evidence requirements, references,
  and uniqueness. All 858 claims and their status counts agree with
  the rendered INDEX.md; the reconstructed Lean root and audit
  lists agree exactly with their committed files. This is a
  connector-based structural check, not execution of the pinned
  Python claims CLI or the full project suite. The top-level AI
  digest was 4137 bytes, exceeding its 4096-byte cap, and was
  shortened; its U1/U2/U3 digest files remain available.

The original exhaustive C++ scans and the standard-library Python
reproduction instructions in U1–U3 are retained. The exact CSV
archive avoids rerunning expensive calculations just to inspect
the certificates. It is not a substitute for checking the
mathematical proof of the witness rule, or for Lean verification.

## Proof status and open questions

This is an AI-generated research branch. No human referee or new
independent hostile-referee agent was available at closeout.
The local environment could not resolve github.com for git transport;
the previous clone/workspace, pinned Lean 4.24.0, Mathlib cache and
the project Python 3.14 environment were unavailable. The connector
was used for exact blobs, tree, commit and a non-force ref update;
main was left untouched. The full Lean build, axiom audit,
project checks, pytest, Ruff and mypy were not rerun here, and
the U2/U3 drafts remain provisional. The full theoretical proof
audit is not complete. No new literature priority is claimed.

The branch closeout called for independent review of U2.11–U2.12 and
U3.1–U3.7, especially their hypotheses and uniformity. The integrated
index records U3.4 as computed and U3.6 as a conjecture. The other seven
claims remain heuristic. The related B7, B3 and local-square-capacity
results are credited in the branch narratives.

The most relevant unsolved analytic target is U3.6 at k=2, with
growing radius windows and character conductors; the most
relevant structural target is to connect prime-desert exceptions
or individual candidates to a genuinely different arithmetic
obstruction. Larger finite scans alone do not address either
issue. This closeout makes no further conjectural claim or
promise of a complete classification.
