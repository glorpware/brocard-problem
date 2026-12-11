# Handoff: uniform sparse support and exact one-depth prime-power neighbours

Date: 2026-12-10. Branch:
[`research/side-uniform-sparse-support`](https://github.com/glorpware/brocard-problem/tree/9b89926fdbd1f2defc42c94fe94d586e651d3b1e).
Base main: `1b9187c444631a7887f18b80a284ffe490832830`.
Research milestone:
[`9b89926fdbd1f2defc42c94fe94d586e651d3b1e`](https://github.com/glorpware/brocard-problem/commit/9b89926fdbd1f2defc42c94fe94d586e651d3b1e).
Later branch commits add this handoff, final integration confirmations,
and a documented collision-free claim-ID migration.
No merge is performed or requested by this deliverable.

## Result and exact scope

The main theorem is an unconditional, explicit tradeoff. For every `n>=4`,
put `r=omega(n!+1)` and let `P` be its largest prime divisor. Then

\[
 r>\frac{\log n-\log\log n-\log2}{\log\log P+13}.
\]

It includes `r=1`, handled by elementary lifting rather than an invalid
application of a multi-logarithm estimate. Consequently, if `P<=n^C` for
a fixed `C>1`, then along any unbounded sequence of such indices,
`r >= (1-o(1)) log n/log log n`. The stronger product-of-logarithms bound
and its exact rank-dependent constant are retained in the proof note.

For `n!+1=q^f`, with `q` prime, the same elementary treatment gives
`q>2^(n-s_2(n))/n-1`, and `f<log_2 n` whenever `n>=128`.

At a hypothetical Brocard solution the prime support of `m` is the same
as that of `n!+1`. These bounds therefore eliminate bounded-support
roots whose prime divisors are all bounded by a fixed power of `n`,
eventually and with an explicit finite-parameter inequality. They do
not eliminate an exponentially large prime root or a root with enough
distinct prime divisors. They do not force an odd prime exponent in
`n!+1`, and do not improve the unrestricted search frontier.

## Complementary sharp theorem using one valuation

For `n>=4`, let positive consecutive `n`-smooth integers `X,Y` have
`Y=q^r`, with `q` prime and `r>=1`. Prescribe only
`v_p(X)>=v_p(n!/4)`. The complete possibilities are:

| Prescribed prime p | All admissible indices | Accepted tuples | Sharp endpoint witness (X,Y) |
| --- | --- | ---: | --- |
| 2 | 4 through 9 | 27 | (2400,2401), n=9 |
| 3 | 4 through 8 | 16 | (126,125), n=8 |
| 5 | 4 through 14 | 43 | (50,49), n=14 |

An elementary argument first proves that if `2<=u<=n`, `r>=1`, and
`u^r+-1` is positive and `n`-smooth, then `r<n^2`, even for composite
`u`. It also proves `p^v_p(u^r+-1)<n^(2p)` at every dividing prime.
Exact endpoint blocks then exclude every index from 24, 48, and 125
respectively. Two complete exact methods classify the remaining bounded
domains. The proof of the infinite tails is separate from the finite
computation.

The witness at n=9 is also a counterexample to simply dropping the
3-adic hypothesis from a two-depth prime-power exclusion starting at 9:
`2400=2^5*3*5^2`, `2401=7^4`, and the required 2-depth is 5, while
`v_3(9!/4)=4` exceeds the available 3-depth. This is a smooth relaxation,
not a Brown solution. The full two-depth theorem T1.6 remains stronger
when both factorial depths are available.

## Claims and verification states

| Claim | State | Evidence |
| --- | --- | --- |
| W4.2 | published | Rational Yu consequence in Berczes--Evertse--Gyory 2013, proof of Proposition3.10, printed pp737--738; opened directly |
| W4.3 | derived | Exact product-log, largest-prime and radical bounds; independent hostile AI review |
| W4.4 | derived | Uniform explicit support bound, including rank one and varying support; independent hostile AI review |
| W4.5 | derived | Elementary prime-power bounds and exponent cutoff n>=128; independent hostile AI review |
| T1.24 | derived | Elementary exponent ceiling and local prime-power bound; independent hostile AI review |
| T1.25 | computed | Two exact finite methods agree on every accepted tuple in the stated domains |
| T1.26 | derived | Complete one-depth classification from the reviewed tail and finite census |

The older W4.1 remains an unchanged historical heuristic; the new precise
records resolve its constant question without promoting unrelated older
claims. All 1,296 pre-existing database records and their evidence rows
are preserved. The new total is 1,303 claims. `INDEX.md` was regenerated
from the database, and the digests identify the added groups.

These are AI-written proofs and AI reviews. No human review is claimed.
The external mathematical input is the displayed published estimate
actually read, not a claim that Yu's original full proof was accessed.
Ordinary abc and the project's announced hypotheses are not used.

## Reproduction

From a complete checkout of this branch:

```sh
python3 scripts/restore_db.py
python3 scripts/arithmetic/sparse_support_rank_one.py --method both > /tmp/sparse-support-rank-one.json
cmp docs/data/sparse-support-rank-one.json /tmp/sparse-support-rank-one.json
```

The expected process exit code is zero, and the JSON reports
`agreement: true`. The source and output hashes are:

| File | SHA-256 |
| --- | --- |
| scripts/arithmetic/sparse_support_rank_one.py | c72074b401351c90eb05d8556fc290f6af5a7c748028bb3c1f938969bd1a0a52 |
| docs/data/sparse-support-rank-one.json | 316b993729a9cd482fbb80738790997ed33410659c051712010091f2bc4a3908 |

The primary method uses a sieve, Legendre valuations, an LTE necessary
exponent filter, and prime-by-prime removal. The reference method uses
trial-division primes, direct factorials, every exponent in a modular
recurrence, and repeated gcd with a primorial. Their exponent visits are
629/264/1455 and 30219/412216/15762262 respectively. Both full methods
were executed by the author and independently rerun by the referee; the
root agent also reproduced the primary output exactly.

The finite acceptance methods share Python's integer arithmetic and a
basic valuation helper. Their pruning, prime generation, target
construction, and smoothness tests differ. No independence of hardware
or interpreter is claimed.

Registry verification checked all 1,303 evidence requirements, the new
branch translations, available digests, SQL roundtrip equality, generated
index equality, and preservation of all original rows. `git diff --check`
and Python compilation of the new script passed. The machine-readable
scope is in [the validation record](side-sparse-support-validation.json).

## Lean and full-project boundary

[`lean/SparseSupportTransfer.lean`](../../lean/SparseSupportTransfer.lean)
contains a complete proposed proof of the elementary finite-product
transfer and an axiom-print command. It is a standalone auxiliary draft.
Lean, Lake and elan were absent; neither compilation nor an axiom audit
was performed. No claim is marked formalized by this branch. To test it
with the repository's pinned environment:

```sh
cd lean
lake env lean SparseSupportTransfer.lean
```

The full project checker and inherited Lean build were not run from this
isolated sparse checkout. The validation above is deliberately scoped
to registry integrity and the new work. The missing external workspace
AGENTS/rules files were recorded in the initial plan; no missing file
was invented or treated as an approval requirement.

## Coordination and publication

The first published commit was the short reservation
`2242226c2a77071c099c1d32946411138a85185f`. The mandatory refresh found
the overlapping moving-prime smooth-support plan. Commit
`a60ebea8e7c1b6d34a16c620b594b56a87add36b` narrowed this branch to the
rough shifted-factorial support tradeoff before substantive research.
The one-depth rank-one result is a complementary exceptional-case
classification; the general moving-prime theorem is left to that branch.

Immediately before registering IDs, every then-current branch's
`claims.sql` had the same blob as main:
`f234a5193ba0be2a768d0b179d78a7f129c86f0a`.
The provisional W4.2--W4.5 and T5/T5.1--T5.3 IDs were unused at that check. The Pell, Padé, moving-prime
and Frey-isogeny plans were read; their targets are distinct from this
deliverable. Initial issue and PR searches returned no open items.

Direct Git transport lacked credentials. The isolated checkout was
reconstructed from main's exact commit and all 194 tree objects with
hash checks. Publication used the authorized GitHub connector. The
research milestone's remote tree was verified equal to the local staged
tree `f5eaf5a517a6ef0971a8b9cf6f9649fba9494d53`; the branch listing then
confirmed head `9b89926fdbd1f2defc42c94fe94d586e651d3b1e`, and a proof
file was read back at that commit. Main remained at the original base.

## Files to review and the next mathematical question

- [Main proof](../../branches/W-uniform-sparse-support.md)
- [Rank-one proof and sharp classification](../../branches/T-prime-power-single-depth.md)
- [Source normalization audit](side-sparse-support-source-audit.md)
- [Main hostile review](side-sparse-support-hostile-review.md)
- [Rank-one hostile review](side-rank-one-hostile-review.md)
- [Complete finite output](../data/sparse-support-rank-one.json)

The most important unresolved step is parity-sensitive: can a further
Brown index be forced to have a prime occurring to odd exponent in
`n!+1`, or can its possible exponentially large prime root be excluded
by information not already encoded in these size bounds? The present
results supply necessary restrictions and sharp one-depth exclusions;
they leave those alternatives open.

## Final claim-ID collision resolution

A final live check found that the moving-prime branch independently registered
T5 through T5.8 at commit `06ce31102971eb1f444c62e9e85d6c02010baf94` after
the earlier checks. This branch withdrew its provisional T5 group and
registered the same three mathematical records as T1.24, T1.25, T1.26,
which were verified unused across all current branches immediately before
registration. T1 is the existing smooth-neighbour group. No other branch
was changed, no pre-existing main ID was reused, and no mathematical statement
or computation changed. See [the migration record](side-sparse-support-id-migration.md).
