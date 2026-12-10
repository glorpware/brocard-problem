# I4 research handoff — completed exploration

Finalization: 2026-12-10. Branch: research/I4-random-coprime-split-law.
This closes the research run, not the mathematical conjecture. All results
in this line are unconditional; no abc, RH, GRH or random-residue assumption
is used as a theorem. No novelty or priority is asserted.

## Research progression and evidence

| Stage | Result | Evidence and status |
|---|---|---|
| [Random split law](../branches/I4-random-coprime-splits.md) | Positive analytic non-Gaussian limiting density, exact mean-square coupling asymptotic, initial local law, atom obstruction | I4.4, I4.6, I4.7, I4.9: written proofs with recorded independent AI referee review; I4.5 and I4.8: exact computations |
| [Fine local law](../branches/I4-fine-local-law.md) | Ford-based nonresonance, widths exp(-kappa J_n), sharp arbitrary-prefix threshold exp(gamma-1/2) sqrt(n) | Written-proof continuation, self-checked but not independently refereed |
| [Joint residue law](../branches/I4-joint-residue-law.md) | Joint logarithmic/gap-residue local law, exponentially many congruence-constrained completions, full prime-power nonuniformity | Written-proof continuation, self-checked but not independently refereed |
| [Full-depth support](../branches/I4-full-depth-support.md) | Exact CRT reconstruction at a cube-root prefix, dyadic exponent-box exclusion | Written-proof continuation and exact finite certificates; no global nonexistence proof |

Here J_n = (log n)^(3/2)/sqrt(log log n) and kappa is fixed strictly
between 0 and 1/sqrt(133.66). The limiting density describes uniformly
chosen ordered coprime factorizations, not the probability of a Brown
solution at a fixed index. The previous atom obstruction still applies.
In particular, neither a fine local law nor congruence mixing at smaller
moduli establishes absence of the specific required residue at full
factorial prime powers.

The cube-root prefix result uses the exact product of the tail factors:
if a unitary divisor M of N=n!/4 satisfies M^3>N, each allocation of the
blocks in M permits at most two possible tail completions for a fixed
unit gap residue modulo M. The least prime cutoff has asymptotic
exp(gamma-1/3)n^(1/3). This is a candidate bound, not an eventual
exclusion theorem. Uniform nondivisibility of the reconstructed residues
by the complementary factorial product is the principal remaining
arithmetic obligation.

## Exact finite evidence

All original scripts and certificates from the four research commits
are retained. Their scopes are:

- Initial exact ordered-split counts for 4 <= n <= 64; certified moment
  enclosures with an independent Decimal implementation.
- Prime-prefix mass thresholds at 18 selected indices through 200000.
- Joint terminal-band residue counts at six selected indices through 320,
  plus 2981248 actual split-modulus checks and 17290 abstract CRT-map checks.
- Complete prefix reconstructions for 4 <= n <= 1000, comparing two
  algorithms and direct enumeration through 64. The actual gap-one
  indices are 4, 5, 7; beyond 8 the signed gap-congruence candidate set
  contains only the trivial orientation in this range.
- Twenty-five dyadic divisor-box interval certificates covering 8 <= n <=
  260. For 16 <= n <= 260 the only relaxed nontrivial exception is
  385822490625 at n=25. It is not a unitary divisor. After restoring
  coprimality, the only nontrivial unitary survivor over 8 <= n <= 260
  is the odd factor 63 at n=8 (complement 160, gap 97).

These finite results do not extend the known global Brocard census.

## Finalization checks and complete archive

The exact generated lattice basis archive, originally supplied separately,
is now stored in Git at
[docs/certificates/i4-dyadic-box-bases.json.gz](certificates/i4-dyadic-box-bases.json.gz).
The Git blob hash matches the original supplied bytes
(05decf12b5ec1f88e6a628c1fc0a294c803625f0).
The compressed SHA-256 is
171af2d40797face67532fa64f418682b1f643782d752e2eb04918456dd731df;
the uncompressed SHA-256 is
8b3b2f854e2e98869e85ccf57c6ec5ddeb05b607a7bb5ccb16f244c78a4e0309.
All 25 individual basis digests were checked against the existing certificate.

A new independent computational implementation,
[verify_dyadic_archive.py](../scripts/probability/verify_dyadic_archive.py),
was executed twice (first as a local audit and then with the portable
command-line arguments). It checks lattice membership and covolume,
uses direct Fraction Gram-Schmidt rather than the original fraction-free
elimination, enumerates the exact enclosing balls, and filters the solutions
by divisibility, actual dyadic modulus, and unitary-divisor condition.
Every result row, node count and leaf count matches the original.
The regenerated certificate SHA-256 is
48fbb69d1cf35d3053c96133d39fe8bf0b44244c16d52d70aa2651b6b399e7d6.
Both replays agree byte for byte. The total is 55841 nodes and 47 leaves.
The portable verifier passed Python compilation.
The replay summary is
[i4-dyadic-final-replay.json](certificates/i4-dyadic-final-replay.json).

From the repository root:

~~~sh
python3 scripts/probability/verify_dyadic_archive.py \
    docs/certificates/i4-dyadic-box-bases.json.gz /tmp/i4-final-replay
cmp /tmp/i4-final-replay/replayed.json docs/certificates/i4-dyadic-divisor-box.json
cmp /tmp/i4-final-replay/summary.json docs/certificates/i4-dyadic-final-replay.json
gzip -dc docs/certificates/i4-dyadic-box-bases.json.gz > /tmp/i4-bases.json
python3 scripts/probability/dyadic_divisor_box.py \
    --basis-input /tmp/i4-bases.json --output /tmp/i4-original-replay.json
cmp /tmp/i4-original-replay.json docs/certificates/i4-dyadic-divisor-box.json
~~~

The first three commands were executed with the original archive and
identical local copies of the output files; the latter three describe
the original verifier's saved-basis route. Earlier certificates have their
own reproduction commands in the linked studies. They were not all
rerun in the finalization pass.

The published Ford Theorem 2 and Vaughan's Siegel-Walfisz character
variant and Bombieri-Vinogradov statements were rechecked against the
rendered original documents in the finalization pass. This is a check of
the cited input statements, not an independent referee pass on the proofs.
Sources and their precise applications remain in the continuation notes.

## Version and verification boundaries

The four exploratory commits preceding this handoff are:

- 8d48a17725817c8266d0c225bf225751458cbe76
- 4c3ceb4e60219f6828386c4c9b5526683a3a81d8
- 4a7d405a7986fe7c894add49d95132517f1d2008
- 91d42d4151a9c17f44ba743e4a65f21ac02b887b

All were verified on the remote I4 branch before finalization.
Native Git networking was unavailable in the finalization environment;
GitHub's authenticated Git-data operations were used for publication.
The finalization run preserved `main`. The [December 10 integration](research/branch-integration-2026-12-10.md) later merged the reviewed I4 branch.
The full pinned project suite, lint/type checks and Lean build were not
rerun in the finalization environment. The first commit's reported
71 passing tests and AI referee record apply to that commit, not to the
unreviewed continuations. The auxiliary Lean files remain unbuilt and
outside generated imports. No claim is promoted during this handoff,
and the existing claims database and generated indexes are preserved.
The new independent verifier is a computational replay, not an
independent mathematical referee or kernel-checked proof.

## Conclusion

This branch is complete as a research record. Its main contribution is
the separation of smooth relative balance from full-depth arithmetic
support, followed by an exact reconstruction strategy and reproducible
finite exclusion certificates. The unresolved issue is uniform control
of nontrivial full-depth candidates as n grows. No evidence here
justifies claiming a proof of the Brocard-Ramanujan conjecture.
