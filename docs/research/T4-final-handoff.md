# T4 research handoff — simultaneous smooth depth

Finalization: 10 December 2026. Scope: the branch reserved for simultaneous
binary and ternary valuations on consecutive smooth neighbours. This
handoff closes the present research run, not the underlying mathematical
problem. Do not interpret it as a new proof of Brocard's conjecture.

## 1. Repository and evidence state

The branch was reserved at main commit
560e24a4f789da5a76ce2b73696b039e8d1effcf. Its research history is:

| Commit | Contents |
| --- | --- |
| 4baa5e082812ea8d2f026edf05085d35b6910b19 | T4.1–T4.6: two-place lattice, exact finite sweeps, real and local logarithm bounds |
| 09f2f13d0ddf569ecd132cbcaa7c23378fcca085 | T4.7–T4.13: million-prime sweep, five-prime classification, determinant extensions and height bound |
| 7e6ec6454449c810afbb19e9ffb2f36b023677ff | Summed-height and rank-three draft, original sources, data and unbuilt Lean auxiliary file |
| This handoff commit | Replay wrapper, final replay evidence, links and scope/evidence inventory |

This handoff preceded the [December 10 integration](branch-integration-2026-12-10.md), which merged the T4 branch. The GitHub
tree at the parent of this handoff was compared against the local
summed-height experiment directory: all four original sources and all
six saved result files match the Git blob hashes as well as the ten
SHA-256 hashes in the [original manifest](../data/t4_summed/SHA256SUMS).
The [working manifest](../data/t4_summed/current-SHA256SUMS) pins the maintained programs and the six retained evidence outputs for the current replay. The original manifest identifies the earlier research snapshot.

## 2. Registered mathematical results

See the [branch narrative](../../branches/T-simultaneous-smooth-depth.md)
and [claim index](../../INDEX.md) for precise statements and dependencies.
For consecutive positive n-smooth integers X,Y, require
\(2^{A_n}3^{B_n}\mid XY\), where \(A_n=v_2(n!)-2,\ B_n=v_3(n!)\).
Let \(\omega\) count distinct prime factors. The most useful conclusions
at the existing recorded evidence level are:

| Claims | Outcome |
| --- | --- |
| T4.1–T4.5 | Joint logarithms with sign compatibility; exact lattice index; complete 45,979,255-pair sweep; exponent bounds and analytic cutoff for the mixed same-side arrangement |
| T4.6 | Two-prime-neighbour bounds conditional on the project's E1.43 at j=0, using Chim (2025) |
| T4.7 | Exact binary short-relation certificates for 3,080,771,760 pairs of primes 5 through 1,000,000 |
| T4.8–T4.10 | All configurations with at most five supporting primes classified: the eligible indices are exactly 4,5,6,7,8 |
| T4.11 | Growing required support opposite a pure 2,3-product, including explicit \(\omega(Y)>\log(n)/4\) under the stated height and index hypotheses |
| T4.12 | Both depths on one member and exactly two opposite prime factors imply at least seven supporting primes for n>=304 |
| T4.13 | If \(X=2^i3^j,\ i,j>0,\ Y=X\pm1\) is n-smooth, then \(\limsup(\log X)(\log n)^2/n^2\le40\log2\) along unbounded indices, with no bound on opposite support |

T4.3 and T4.7 are registered as computed; the other eleven numbered
entries are registered as derived,
including the conditional T4.6. No T4 claim is marked formalized.
Earlier fresh AI reviews and builds are described in the original
records; the present finalization did not independently repeat those
older reviews, the 45.98-million or 3.08-billion pair sweeps, or the
historical T1 catalogue computations.

## 3. Further results awaiting review

The complete new arguments are in the [summed-height and rank-three
note](T4-summed-height-rank-three.md). For clarity, the following are
**unregistered draft deductions**, not new entries in the claims
database and not certified theorems:

- For a two-prime member \(Y=u^rv^s\), sum the local estimates over
  all prime divisors of its neighbour. For \(n\ge10000\) this gives
  \(\log Y<2500n^2\log n\), with no support restriction on the other member.
- Opposite just one prescribed depth at 2,3 or 5, a two-prime member
  gives \(n<2\cdot10^8\); opposite both depths, the composite-modulus
  logarithm argument gives \(n<10^6\).
- Combining the height bounds with inherited T1/T4 evidence and new
  exact small-range checks would exclude a two-prime member opposite both depths in the
  same-side case, and either two-prime member in the split-depth case, for all \(n\ge9\).
  The pure deep member \(X=2^i3^j\) would require at least five
  opposite primes. Only the balanced three-versus-three allocation
  could then remain in the six-prime case.
- The rank-three finite certificate would close \(304\le n\le1000\)
  for that balanced case, given the six-prime real logarithm bound.
- Summing Yu's quoted multivariate estimate yields a polynomial-log
  height bound for fixed rank, a proposed \(n<10^{24}\) ceiling for
  three-prime members opposite one prescribed depth at 2,3 or 5,
  and a sidewise lower bound of order \(\log n/\log\log n\).

The last deductions use the theorem as reproduced by Bugeaud, not a
direct reading of Yu's original full paper. For split depths their
asymptotic conclusion is at least \((2-o(1))\log n/\log\log n\)
total supporting primes along any eligible unbounded sequence.

### Final source and logical self-check

During finalization the primary Bugeaud–Laurent (1996) Corollary 1
(author's PDF p.4), Bugeaud (2002) hypotheses H1/H2, Theorems 1–2 and
constant table (printed pp.138–140), and Bugeaud–Mignotte–Siksek (2006)
Theorem 9.4 (printed p.989) were reopened. The rational two-logarithm
constant, the p-unit and height requirements, the normalized exponent
conditions for the modulus 24, and the real height specialization
match the uses described in the draft. The local bounds apply to
nonzero differences of positive rational powers, not to an arbitrary
zero logarithmic form. The modular computations use larger signed
exponent boxes, so their positive-exponent applications are safe.

Relevant sources:

- [Bugeaud–Laurent, JNT 61 (1996), 311–342](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4), DOI 10.1006/jnth.1996.0152.
- [Bugeaud, Compositio Math. 132 (2002), 137–158](https://doi.org/10.1023/A:1015825809661), Theorem 2.
- [Bugeaud–Mignotte–Siksek, Ann. Math. 163 (2006), 969–1018](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21), Theorem 9.4.
- [Bugeaud, Estimates for linear forms in logarithms, Theorem G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6), whose indexed text reproduces the relevant constant. The full PDF was unavailable to the finalization browser.
- [Yu, Forum Math. 19 (2007), 187–280](https://doi.org/10.1515/FORUM.2007.009), especially the bound on p.190; the publisher's article metadata and abstract were accessible, not the original theorem text.

This is a self-check, not an independent hostile referee pass. It
does not certify every inequality in the original T4 determinant
proofs, nor promote the new claims. The full workspace was unavailable
and the pinned Lean toolchain was absent. The unbuilt
[rank-three Lean draft](../../lean/DepthTransferRankThree.lean)
remains explicitly unbuilt. No claim has been promoted to derived
or formalized during finalization. The generated index and database
remain unchanged. A future integrator must follow the project claim
registration and review rules, including project checks, before
promotion.

## 4. Final computational replay

All four complete latest sweeps were rebuilt/replayed against the
previously saved result files. Their exit codes and byte comparisons
all returned zero. The scalar and split computations were also
replayed, and both negative controls returned the expected exit code 1.

| Check | Replayed scope | Result |
| --- | --- | --- |
| Original SHA-256 manifest | 10 files | All match |
| Rational endpoint checks | 38 | Exact output match |
| Split configurations | 48 primes in each of two orientations | Exact output match |
| Pure-member division | 637,320 sign cases | Exact output match; zero eligible |
| Pure-member radical | 637,320 sign cases | Exact output match; zero eligible |
| Rank-three primal | 762,355 triples, including 13,695 containing 3 | Exact output match; zero failed certificates |
| Rank-three dual | Same 762,355 triples | Exact output match; zero failed certificates |
| Rank-three positive controls | 2,024 triples per route | All certified |
| Rank-three negative controls | 4 triples per route at insufficient depth | All four uncertified, as expected |

Compiler: GNU C++ 14.2.0, flags -O3 -std=c++17 -fopenmp -Wall -Wextra
-Werror, GMP 6.3.0. Python 3.13.5. The final replay is not an
independent mathematical review; the two triple routes share a
reducer and executable. Their exact acceptance conditions are
different. Original runs and final replays use the same source
bytes. The final result metadata records both exit and comparison
statuses, not estimated performance.

Reproduce from the repository root with:

    bash scripts/arithmetic/t4_summed/replay.sh --quick
    OMP_NUM_THREADS=4 bash scripts/arithmetic/t4_summed/replay.sh --full

The quick wrapper itself was executed successfully against a
directory containing the committed source and data bytes. The full
mode packages the four separately executed full commands; this
wrapper mode was not itself run again after those complete replays.
It checks SHA-256, compiles the C++ verifier with warnings as errors,
and compares all six regenerated files with the committed outputs.
It also tests positive/negative controls and clears inherited
PYTHONOPTIMIZE. Temporary outputs are deleted on exit.

[Quick replay output](../data/t4_summed/quick-replay.txt) ·
[Final replay record](../data/t4_summed/final-replay.json) ·
[Replay wrapper](../../scripts/arithmetic/t4_summed/replay.sh).

## 5. Remaining obligations, in priority order

1. A fresh independent hostile referee should review the entire summed
   height argument, including the primary statement of Yu's bound,
   and decide which draft claims to register and at what statuses.
   Run the project-wide checks and build/audit the standalone Lean
   implication with the pinned toolchain.
2. Close the small balanced six-prime interval \(101\le n\le303\).
   The historical complete 100-smooth catalogue already covers
   \(9\le n\le100\), and the new rank-three sweep covers the larger
   range \(304\le n\le1000\) under the stated reductions. Do not infer
   anything about the missing interval from the larger-depth sweep.
3. Sharpen the three-logarithm analytic cutoff for the balanced tail.
   The draft ceiling \(10^{24}\) is not computationally practicable;
   a cubic sweep to this ceiling is not a viable research plan.
   Develop simultaneous 2,3-adic bounds for three independent bases,
   or a scalable adaptive-precision rank-three exclusion method.
   Such a method needs a proof of complete coverage of the proposed
   exponent box and handling of nonunit logarithm coefficients.
4. Generalize the support and height restrictions in a way that
   applies to the actual factorial factorization. The exact factorial
   pair has all prime factors through n and hence an unbounded total
   support. The present five-/six-prime classifications do not extend
   the verified search interval for Brocard's equation.

No proof of the full Brocard–Ramanujan conjecture is claimed.
